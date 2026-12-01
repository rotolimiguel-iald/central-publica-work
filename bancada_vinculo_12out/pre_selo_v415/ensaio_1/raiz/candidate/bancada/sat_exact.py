"""Exact v413 model counting for signed-literal CNFs, Windows x64, standard library."""
from __future__ import annotations

import atexit
import ctypes as ct
import hashlib
import json
import math
import os
import threading
import time
from array import array
from collections import OrderedDict, defaultdict
from contextlib import contextmanager
from dataclasses import dataclass, replace
from itertools import chain
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "sat_cuda"
PCI = "0000:81:00.0"
GPU_UUID = b"GPU-b4912ac9-73e7-dd3c-fd69-7684e7f4539f"
RESIDENT_BLOCKS = 170 * 24  # fast01/FROZEN.json; UUID checked before admission.
BUDGET = 512 << 20
RESERVE = 2 << 30
STOP_C = 80
MAX_BODY = 2 << 20
MAX_FORMULAS = 1024
MAX_N = 31
B_MICROBATCH = 64
SORT_FIXED_BYTES = 252  # sizeof(Components) in the n<=31 ABI
REQUEST_SECONDS = 90  # cooperative deadline between synchronous native calls
MAX_B_VISITS = 1 << 32
MAX_C_TERMS = 1 << 25
CAPACITY_REASON = "capacidade exata validada; sem ganho calibrado alegado"
NAMES = {"B": "batch_reader.dll", "C": "frontier_fast.dll"}
PINS = {"batch_reader.dll":"ea0ae173eaaa8ee9a36c864b23f45167e70d294f3714dac9e0299a0d7c057d17","frontier_fast.dll":"d1e1ad2ffa9afb505a6f8c0353c9469ead316d368c8493fd61975779ff9a1be8"}
EVIDENCE = {"file":"rtx5090_lotes_v413_20261121/FAST_RESULT_REVIEW.json","sha256":"8c983b3c0dd35d1b0394b52dc151103323bec557a01f7728162b620d7a3b04ad"}
U32, U64, F32 = ct.c_uint32, ct.c_uint64, ct.c_float
P32, P64, PF = ct.POINTER(U32), ct.POINTER(U64), ct.POINTER(F32)
LOCK = threading.RLock()
PREPARATION_BYTES = 8 << 20
PREPARATION_ENTRIES = 2048


class PreparationScope:
    """Private capability for a trusted local caller. Keep one per workload or tenant."""
    __slots__ = ()

    def close(self):
        with LOCK:
            if _PREPARED.owner is self:
                _PREPARED.clear()


def _wire_digest(wire):
    return hashlib.sha256(wire).digest()


class _Preparation:
    """One process-local store, used only while count holds the reader lock."""
    def __init__(self):
        self.entries = OrderedDict()
        self.clear()

    def clear(self):
        self.entries.clear()
        self.owner = self.binding = None
        self.bytes = 0

    def begin(self, scope, binding):
        if scope is not None and type(scope) is not PreparationScope:
            raise ValueError("Escopo local de preparo inválido")
        if scope is not self.owner or binding != self.binding:
            self.clear()
            self.owner, self.binding = scope, binding
        self.hits = self.misses = self.evictions = 0

    def reserve(self, bound):
        if bound + PREPARATION_BYTES > BUDGET:
            self.clear()
        _READER.reserve_request(bound + (PREPARATION_BYTES if self.owner is not None else 0))

    def lookup(self, digest, wire):
        entry = self.entries.get(digest)
        if entry is None or entry[0] != wire:
            self.misses += 1
            return None
        self.entries.move_to_end(digest)
        self.hits += 1
        return entry

    def store(self, digest, wire, masks, geometry):
        # Include bytes, dataclass, tuple, ints, digest and map/node overhead.
        charge = 1024 + len(wire) + len(masks.positive) + len(masks.negative)
        if digest in self.entries or charge + 4096 > PREPARATION_BYTES:
            return
        while self.bytes + charge + 4096 > PREPARATION_BYTES or len(self.entries) >= PREPARATION_ENTRIES:
            _, evicted = self.entries.popitem(last=False)
            self.bytes -= evicted[-1]
            self.evictions += 1
        self.entries[digest] = (wire, masks, geometry, charge)
        self.bytes += charge


_PREPARED = _Preparation()


def _calibration(binding):
    if binding is None:
        return []
    if not isinstance(binding, dict) or set(binding) != {"file","sha256"} or binding["file"] != "expanded_policy.json":
        raise RuntimeError("Referência de calibração inválida")
    raw = (ROOT / binding["file"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != binding["sha256"]:
        raise RuntimeError("SHA256 da calibração divergente")
    policy = json.loads(raw)
    if (not isinstance(policy, dict) or policy.get("schema") != 1 or policy.get("dll_sha256") != PINS or
            policy.get("pci") != PCI or policy.get("gpu_uuid") != GPU_UUID.decode() or
            not isinstance(policy.get("rules"), list) or len(policy["rules"]) > 256):
        raise RuntimeError("Calibração incompatível com o leitor")
    keys = {"n","batch","min_clauses","max_clauses","max_width","max_domain","max_terms","evidence_sha256"}
    diversity = {"min_unique_formulas", "max_unique_formulas"}
    for rule in policy["rules"]:
        if (not isinstance(rule, dict) or not keys.issubset(rule) or rule.keys() - (keys | diversity | {"strategy"}) or
                any(type(rule[k]) is not int for k in keys - {"evidence_sha256"}) or
                not 0 <= rule["n"] <= MAX_N or not 1 <= rule["batch"] <= MAX_FORMULAS or
                not 1 <= rule["min_clauses"] <= rule["max_clauses"] <= MAX_BODY or
                not 0 <= rule["max_width"] <= min(20,rule["max_domain"]) or
                not 1 <= rule["max_domain"] <= rule["n"] or
                not 1 <= rule["max_terms"] <= MAX_C_TERMS or
                not isinstance(rule["evidence_sha256"], str) or len(rule["evidence_sha256"]) != 64 or
                any(c not in "0123456789abcdef" for c in rule["evidence_sha256"])):
            raise RuntimeError("Célula de calibração inválida")
        strategy = rule.get("strategy", "gain")
        size = rule["batch"]
        lower = rule.get("min_unique_formulas", 1)
        upper = rule.get("max_unique_formulas", size)
        if (strategy not in ("gain", "capacity64") or
                type(lower) is not int or type(upper) is not int or not 1 <= lower <= upper <= size or
                (strategy == "capacity64" and (size != 64 or diversity.intersection(rule))) or
                (size > 64 and not diversity.issubset(rule))):
            raise RuntimeError("Estratégia ou faixa de distintividade inválida")
    return sorted(policy["rules"], key=lambda r: (r.get("strategy") == "capacity64", -r["batch"]))


def _configuration():
    raw = (ROOT / "config.json").read_bytes()
    cfg = json.loads(raw.decode("utf-8-sig"))
    fixed = dict(schema=2, origin="v413", pci=PCI, budget_bytes=BUDGET,
                 min_free_bytes=RESERVE, stop_temperature_c=STOP_C,
                 dll_sha256=PINS, evidence=EVIDENCE)
    if not isinstance(cfg, dict) or any(cfg.get(k) != v for k, v in fixed.items()):
        raise RuntimeError("Configuração incompatível com o release auditado")
    if cfg.get("mode") not in ("auto", "B", "C"):
        raise RuntimeError("Modo persistente inválido")
    if "calibration" not in cfg:
        raise RuntimeError("Configuração sem campo de calibração")
    cfg["rules"] = _calibration(cfg["calibration"])
    if cfg["calibration"] is not None:
        cfg["evidence"] = {**EVIDENCE, "expanded": cfg["calibration"]}
    cfg["policy_sha256"] = hashlib.sha256(raw).hexdigest()
    return cfg


def _limits(cfg):
    return dict(n_min=0, n_max=MAX_N, max_formulas=MAX_FORMULAS, max_json_bytes=MAX_BODY,
                budget_bytes=BUDGET, min_free_bytes=RESERVE, stop_temperature_c=STOP_C,
                max_B_clause_visits=MAX_B_VISITS, max_C_terms=MAX_C_TERMS, frontier_width_cap=20,
                max_B_microbatch=B_MICROBATCH, request_deadline_seconds=REQUEST_SECONDS,
                approved_cells=len(cfg["rules"]))


def status():
    """Read persistent configuration without loading a driver or starting CUDA."""
    cfg = _configuration()
    return dict(ok=True, origin="v413", mode=cfg["mode"], pci=PCI,
                dll_sha256=PINS.copy(), evidence=cfg["evidence"], policy_sha256=cfg["policy_sha256"],
                limits=_limits(cfg),
                policy="C agregado por ganho medido para n, estrutura, tamanho e distintividade do grupo. "
                       "O envelope de capacidade aprovado admite blocos de até 64. A política fast01 cobre até n24.",
                scope="K é a contagem exata por fórmula e j = 4K. "
                      "A calibração vincula cada célula ampliada à evidência de desempenho da carga medida.")


@dataclass(frozen=True, slots=True)
class MaskColumns:
    """Immutable native-endian uint32 columns, owned by this request."""
    positive: bytes
    negative: bytes

    def __len__(self):
        return len(self.positive) // 4

    def __iter__(self):
        return zip(memoryview(self.positive).cast("I"), memoryview(self.negative).cast("I"))


if array("I").itemsize != ct.sizeof(U32):
    raise RuntimeError("ABI requer unsigned int de 32 bits")


@dataclass
class Row:
    index: int
    n: int
    masks: MaskColumns | list
    trivial: int | None
    width: int
    terms: int
    domain: int
    literals: int = 0

    @property
    def visits(self):
        return (1 << self.n) * len(self.masks)


def _geometry(n, masks):
    # Group stable subsequences conceptually. No permutation or sorting in Python.
    parent = list(range(n))
    last = [-1] * n
    def root(v):
        while v != parent[v]:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    scopes = []
    for j, (pos, neg) in enumerate(masks):
        scope = pos | neg
        scopes.append(scope)
        anchor = (scope & -scope).bit_length() - 1
        bits = scope
        while bits:
            bit = bits & -bits
            v = bit.bit_length() - 1
            last[v] = j
            parent[root(v)] = root(anchor)
            bits ^= bit
    ends = [0] * len(masks)
    for v, j in enumerate(last):
        if j >= 0:
            ends[j] |= 1 << v
            parent[v] = root(v)
    live = [0] * n
    width = domain = terms = 0
    for j, scope in enumerate(scopes):
        # The native stable permutation puts empty clauses in their own first bucket.
        if not scope:
            terms += 1
            continue
        component = parent[(scope & -scope).bit_length() - 1]
        before = live[component]
        after = (before | scope) & ~ends[j]
        domain = max(domain, (before | scope).bit_count())
        width = max(width, after.bit_count())
        terms += 1 << (before | after).bit_count()
        live[component] = after
    return width, terms, domain


def _mask_columns(n, signed, clause_cache):
    positive, negative = array("I"), array("I")
    for clause in signed:
        masks = clause_cache.get(clause)
        if masks is None:
            p = q = 0
            for x in clause:
                if x == 0 or not -n <= x <= n:
                    raise ValueError("Literal inválido para n declarado")
                if x > 0:
                    p |= 1 << (x - 1)
                else:
                    q |= 1 << (-x - 1)
            clause_cache[clause] = p, q
        else:
            p, q = masks
            if (p | q) >> n:
                raise ValueError("Literal inválido para n declarado")
        positive.append(p)
        negative.append(q)
    return MaskColumns(positive.tobytes(), negative.tobytes())


def _normalize(payload, mode, *, reserve=None, preparation=None, updates=None):
    if type(payload) is not dict or set(payload) - {"formulas", "mode"}:
        raise ValueError("Esperado objeto formulas, com mode opcional")
    forms = payload.get("formulas")
    if type(forms) is not list or not 1 <= len(forms) <= MAX_FORMULAS:
        raise ValueError(f"Lote deve conter de 1 a {MAX_FORMULAS} fórmulas")
    mode = payload.get("mode", mode)
    if mode not in ("auto", "B", "C"):
        raise ValueError("Modo esperado: auto, B ou C")
    # Validate the dimensions and charge all rows before copying masks or building geometry.
    clause_count = literal_count = 0
    for form in forms:
        if type(form) is not dict or set(form) != {"n", "clauses"}:
            raise ValueError("Cada fórmula requer n e clauses")
        n, clauses = form["n"], form["clauses"]
        if type(n) is not int or not 0 <= n <= MAX_N or type(clauses) is not list:
            raise ValueError(f"n inteiro 0..{MAX_N} e clauses lista são obrigatórios")
        clause_count += len(clauses)
        if clause_count + literal_count > MAX_BODY:
            raise ValueError("Lote excede admissão de entrada")
        if not set(map(type, clauses)).issubset((list,)):
            raise ValueError("Cada cláusula deve ser uma lista de inteiros")
        literal_count += sum(map(len, clauses))
        if clause_count + literal_count > MAX_BODY:
            raise ValueError("Lote excede admissão de entrada")
    bound = _request_bound(len(forms), clause_count, literal_count)
    if bound > BUDGET:
        raise ValueError("Área de preparo do lote excede o orçamento")
    if reserve is not None:
        reserve(bound)
    reuse = preparation is not None and preparation.owner is not None and updates is not None and mode != "B"
    rows = []
    formula_cache, clause_cache = {}, {}
    geometry, pending = {}, []
    encode = json.JSONEncoder(sort_keys=True, separators=(",", ":")).encode
    envelope = {"formulas": []}
    if "mode" in payload:
        envelope["mode"] = mode
    encoded_size = len(encode(envelope))
    input_digest = hashlib.sha256(b"[")
    for i, form in enumerate(forms):
        n, clauses = form["n"], form["clauses"]
        signed = tuple(map(tuple, clauses))
        # Python compares True, 1 and 1.0 equal. Check every occurrence before cache lookup.
        if not set(map(type, chain.from_iterable(signed))).issubset((int,)):
            raise ValueError("Literal inválido para n declarado")
        key = n, signed
        prepared = formula_cache.get(key)
        if prepared is None:
            trivial = 0 if () in signed else (1 << n if not signed else None)
            if reuse and trivial is None:
                if any(x == 0 or not -n <= x <= n for x in chain.from_iterable(signed)):
                    raise ValueError("Literal inválido para n declarado")
                encoded = encode(dict(n=n, clauses=signed)).encode("ascii")
                digest = _wire_digest(encoded)
                entry = preparation.lookup(digest, encoded)
                if entry is None:
                    masks = _mask_columns(n, signed, clause_cache)
                    pending.append((digest, encoded, n, masks))
                else:
                    _, masks, shape, _ = entry
                    geometry[n, masks] = shape
            else:
                masks = _mask_columns(n, signed, clause_cache)
                encoded = encode(dict(n=n, clauses=signed)).encode("ascii")
            prepared = masks, trivial, sum(map(len, signed)), encoded
            formula_cache[key] = prepared
        masks, trivial, literals, encoded = prepared
        encoded_size += len(encoded) + (i != 0)
        if encoded_size > MAX_BODY:
            raise ValueError(f"JSON compacto excede {MAX_BODY} bytes")
        if i:
            input_digest.update(b",")
        input_digest.update(encoded)
        rows.append(Row(i, n, masks, trivial, 0, 0, 0, literals))
    input_digest.update(b"]")
    del formula_cache, clause_cache
    for row in rows:
        if row.trivial is None and mode != "B":
            key = row.n, row.masks
            if key not in geometry:
                geometry[key] = _geometry(row.n, row.masks)
            row.width, row.terms, row.domain = geometry[key]
    for digest, wire, n, masks in pending:
        updates.append((digest, wire, masks, geometry[n, masks]))
    return rows, mode, input_digest.hexdigest()


def _request_bound(forms, clauses, literals):
    # Charge raw/encoded copies, per-row traces, Python masks, lists, geometry,
    # ctypes input/output and local cache alongside native storage (64-bit CPython).
    return 4 * MAX_BODY + 4096 * forms + 512 * clauses + 64 * literals


def _unique_formulas(rows):
    signatures = set()
    for row in rows:
        masks = row.masks
        if not isinstance(masks, MaskColumns):
            masks = MaskColumns(array("I", (p for p, _ in masks)).tobytes(),
                                array("I", (q for _, q in masks)).tobytes())
        signatures.add((row.n, masks))
    return len(signatures)


def _plan(rows, mode, rules=(), request_bytes=0):
    groups = []
    claimed = set()
    if mode == "auto":
        for rule in rules:
            size = rule["batch"]
            capacity = rule.get("strategy") == "capacity64"
            if size == 1 and len(rows) != 1:
                continue
            eligible = [r for r in rows if r.index not in claimed and r.trivial is None
                        and r.n == rule["n"] and rule["min_clauses"] <= len(r.masks) <= rule["max_clauses"]
                        and r.width <= rule["max_width"] and r.domain <= rule["max_domain"]
                        and r.terms <= rule["max_terms"]]
            stop = len(eligible) if capacity else len(eligible) - size + 1
            for start in range(0, stop, size):
                part = eligible[start:start+size]
                reason = CAPACITY_REASON
                if not capacity:
                    reason = "calibração " + rule["evidence_sha256"]
                    if "min_unique_formulas" in rule or "max_unique_formulas" in rule:
                        distinct = _unique_formulas(part)
                        if not rule.get("min_unique_formulas", 1) <= distinct <= rule.get("max_unique_formulas", size):
                            continue
                    try:
                        _allocation("C", part, request_bytes)
                    except ValueError:
                        continue
                groups.append(("C", reason, part))
                claimed.update(r.index for r in part)
    bins = defaultdict(list)
    peaks = {20:52, 22:58, 24:64}
    for row in rows:
        if row.index in claimed:
            continue
        if mode == "auto" and row.n > 24 and row.trivial is None:
            raise ValueError("Estrutura ou lote ampliado sem calibração aprovada")
        calibrated = (row.n in peaks and row.domain <= 3 and
                      row.n//2 <= len(row.masks) <= peaks[row.n])
        bins[row.n, calibrated, row.trivial is not None].append(row)
    for (n, calibrated, trivial), data in bins.items():
        while data:
            size = len(data)
            backend, reason = mode, "manual"
            if trivial:
                backend, reason = "trivial", "CNF vazia ou cláusula vazia"
            elif mode == "auto":
                sizes = (64,) if n == 20 else (64,32,8)
                chosen = next((k for k in sizes if calibrated and k <= size), 0)
                backend, reason = ("C", "fast01: estrutura e lote") if chosen else ("B", "padrão conservador")
                size = chosen or size
            chunk, data = data[:size], data[size:]
            groups.append((backend, reason, chunk))
    b_rows = [r for arm, _, rs in groups if arm == "B" for r in rs]
    c_rows = [r for arm, _, rs in groups if arm == "C" for r in rs]
    visits = sum(r.visits for r in b_rows)
    terms = sum(r.terms for r in c_rows)
    if terms > MAX_C_TERMS or any(r.width > 20 for r in c_rows):
        raise ValueError("Largura ou teto de trabalho C excedido")
    moved = set()
    if visits > MAX_B_VISITS and mode == "auto":
        candidates = sorted((r for r in b_rows if r.width <= 20),
                            key=lambda r: r.visits / r.terms, reverse=True)
        for row in candidates:
            if terms + row.terms <= MAX_C_TERMS:
                moved.add(row.index)
                terms += row.terms
                visits -= row.visits
                if visits <= MAX_B_VISITS:
                    break
    if visits > MAX_B_VISITS:
        raise ValueError("Teto de trabalho B excedido")
    admitted = []
    for arm, reason, rs in groups:
        keep = [r for r in rs if r.index not in moved]
        swap = [r for r in rs if r.index in moved]
        if keep:
            admitted.extend(_split_for_memory(arm, reason, keep, request_bytes))
        if swap:
            for i in range(0, len(swap), 64):
                admitted.extend(_split_for_memory("C","admissão por custo estrutural antes do despacho",
                                                  swap[i:i+64],request_bytes))
    return admitted


class Stats(ct.Structure):
    _fields_ = [(k,U32) for k in ("width","domain_width","active_variables","max_cells")] + [
        (k,U64) for k in ("states","transitions","expanded_terms","table_bytes")]


def _bind(lib, name, args, result=ct.c_int):
    fn = getattr(lib, name)
    fn.argtypes, fn.restype = args, result
    return fn


class Native:
    def __init__(self, mode):
        name = NAMES[mode]
        path = ROOT / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != PINS[name]:
            raise RuntimeError(f"SHA256 divergente: {name}")
        self.lib = ct.CDLL(str(path), winmode=0x800)  # dependencies only from System32
        prefix = "bench" if mode == "B" else "frontier"
        self.init = _bind(self.lib, prefix+"_init", [ct.c_char_p])
        self.close = _bind(self.lib, prefix+"_close", [])
        self.error = _bind(self.lib, prefix+"_error", [], ct.c_char_p)
        if mode == "B":
            self.bytes = _bind(self.lib, "bench_bytes", [], U64)
            self.run = _bind(self.lib, "bench_batch",
                             [ct.c_int]*3+[P32]*3+[ct.c_double,ct.c_int,P64,PF])
        else:
            self.memory = _bind(self.lib, "frontier_memory", [P64])
            self.run = _bind(self.lib, "frontier_components_batch",
                             [ct.c_int]*2+[P32]*3+[ct.c_int,P64,ct.POINTER(Stats),P32,U32,P64,PF])
        self.mode = mode

    def check(self, code):
        if code:
            message = self.error() or b"native error"
            raise RuntimeError(f"{self.mode}: {message.decode('utf-8','replace')}")

    def evaluate(self, rows, beta):
        n, f = rows[0].n, len(rows)
        m = sum(len(row.masks) for row in rows)
        offsets = (U32*(f+1))()
        positive, negative = array("I"), array("I")
        for i,row in enumerate(rows):
            if isinstance(row.masks, MaskColumns):
                positive.frombytes(row.masks.positive)
                negative.frombytes(row.masks.negative)
            else:
                for p, q in row.masks:
                    positive.append(p)
                    negative.append(q)
            offsets[i+1] = len(positive)
        pos = (U32*m).from_buffer(positive)
        neg = (U32*m).from_buffer(negative)
        out = (U64*f)()
        if self.mode == "B":
            times = (F32*5)()
            self.check(self.run(1,n,f,offsets,pos,neg,beta,1,out,times))
            extra = {}
        else:
            times, stats, perm, sort_bytes = (F32*6)(), (Stats*f)(), (U32*m)(), U64()
            self.check(self.run(n,f,offsets,pos,neg,1,out,stats,perm,m,ct.byref(sort_bytes),times))
            if sort_bytes.value != 12*m + SORT_FIXED_BYTES:
                raise RuntimeError("Contabilidade de ordenação divergente")
            for i,row in enumerate(rows):
                indices = perm[offsets[i]:offsets[i+1]]
                count = len(row.masks)
                if max(indices, default=-1) >= count or len(set(indices)) != count:
                    raise RuntimeError("Permutação nativa inválida")
                if (stats[i].width, stats[i].domain_width, stats[i].max_cells, stats[i].transitions) != (
                        row.width, row.domain, 1 << row.width, row.terms):
                    raise RuntimeError("Geometria nativa divergente")
            extra = dict(permutation_sha256=hashlib.sha256(bytes(perm)).hexdigest(),
                         sorting_bytes=sort_bytes.value, max_width=max(s.width for s in stats))
        return list(out), dict(cuda_ms=dict(h2d=times[0],kernel=times[1],d2h=times[2]),
                               native_plan_ms=times[3],native_wait_ms=times[4],**extra)


class Memory(ct.Structure):
    _fields_ = [(k,U64) for k in ("total","free","used")]


class Health:
    def __init__(self):
        path = Path(os.environ["SystemRoot"]) / "System32" / "nvml.dll"
        self.lib = ct.CDLL(str(path), winmode=0x800)
        init = _bind(self.lib, "nvmlInit_v2", [])
        self.shutdown = _bind(self.lib, "nvmlShutdown", [])
        lookup = _bind(self.lib, "nvmlDeviceGetHandleByPciBusId_v2", [ct.c_char_p,ct.POINTER(ct.c_void_p)])
        uuid = _bind(self.lib, "nvmlDeviceGetUUID", [ct.c_void_p,ct.POINTER(ct.c_char),U32])
        self.temp = _bind(self.lib, "nvmlDeviceGetTemperature", [ct.c_void_p,U32,P32])
        self.mem = _bind(self.lib, "nvmlDeviceGetMemoryInfo", [ct.c_void_p,ct.POINTER(Memory)])
        self.handle = ct.c_void_p()
        self.check(init())
        try:
            self.check(lookup(PCI.encode(), ct.byref(self.handle)))
            value = ct.create_string_buffer(96)
            self.check(uuid(self.handle,value,len(value)))
            if value.value != GPU_UUID:
                raise RuntimeError("UUID diverge da placa calibrada no PCI")
        except BaseException:
            self.check(self.shutdown())
            raise

    @staticmethod
    def check(rc):
        if rc:
            raise RuntimeError(f"Telemetria física NVML indisponível, código {rc}")

    def guard(self, required=0):
        temp, mem = U32(), Memory()
        self.check(self.temp(self.handle,0,ct.byref(temp)))
        self.check(self.mem(self.handle,ct.byref(mem)))
        if temp.value >= STOP_C or not 0 < mem.free <= mem.total or mem.free < RESERVE + required:
            raise RuntimeError(f"Guarda física PCI {PCI}: {temp.value} °C, livres {mem.free} bytes")


@dataclass(frozen=True)
class Allocation:
    device: int
    host: int
    shared: int
    request_bytes: int = 0
    native_shared: int | None = None


def _split_for_memory(arm, reason, rows, request_bytes):
    if arm == "trivial":
        yield arm, reason, rows
        return
    start = 0
    while start < len(rows):
        size = min(len(rows)-start, B_MICROBATCH if arm == "B" else MAX_FORMULAS)
        while True:
            part = rows[start:start+size]
            try:
                _allocation(arm, part, request_bytes)
                break
            except ValueError:
                if size == 1:
                    raise
                size //= 2
        yield arm, reason, part
        start += size


def _allocation(mode, rows, request_bytes=0):
    f, n = len(rows), rows[0].n
    m = sum(len(r.masks) for r in rows)
    if mode == "B":
        blocks = ((1<<n)+255)//256
        host = ((4*(f+1)+8*m+7)&~7) + 8*(max(len(r.masks) for r in rows)+1+f)
        device = host+8*f*(blocks+(blocks+255)//256)
        peak_blocks = max(min(4096,blocks)*f, ((blocks+255)//256)*f, f)
        resident = min(peak_blocks, RESIDENT_BLOCKS)
        native_shared = 2048 * resident
        shared = 3072 * resident  # sm_120 resource usage in cuda/BUILD.json
    else:
        packet = ((72*f+44*m+7)&~7)+8*f
        host = packet + 12*m + SORT_FIXED_BYTES
        wide = [r for r in rows if r.width > 11]
        device = packet + sum(16 << r.width for r in wide)
        narrow_dynamic = max((16 << r.width for r in rows if r.width <= 11), default=0)
        narrow_blocks = min(f, RESIDENT_BLOCKS) if narrow_dynamic else 0
        wide_blocks = RESIDENT_BLOCKS if wide else 0
        native_shared = max(narrow_dynamic * narrow_blocks, 1024 * wide_blocks)
        # The two grids run sequentially. Bound each using its own static and dynamic storage.
        shared = max((narrow_dynamic + 1024) * narrow_blocks, 2048 * wide_blocks)
    if device+host+shared+request_bytes > BUDGET:
        raise ValueError("Orçamento acumulado de memória excede 512 MiB")
    return Allocation(device,host,shared,request_bytes,native_shared)


class Reader:
    """One owner in the Bancada PID. The module lock serializes complete requests."""
    def __init__(self):
        self.libs = {}
        self.active = self.health = None
        self.retained = 0
        self.host_bytes = 0
        self.broken = False

    def close(self):
        if self.active is not None:
            lib = self.libs[self.active]
            try:
                lib.check(lib.close())
            except BaseException:
                self.broken = True
                raise
            finally:
                self.active = None
                self.retained = 0
                self.host_bytes = 0

    def reserve_request(self, bound):
        if self.retained + self.host_bytes + bound > BUDGET:
            self.close()

    def evaluate(self, mode, rows, beta, allocation):
        if self.broken:
            raise RuntimeError("Falha anterior ao liberar CUDA: reinício do processo necessário")
        if self.health is None:
            self.health = Health()
        device, host, shared = allocation.device, allocation.host, allocation.shared
        native_shared = shared if allocation.native_shared is None else allocation.native_shared
        if (self.active == mode and
                max(device,self.retained)+max(host,self.host_bytes)+shared+allocation.request_bytes > BUDGET):
            self.close()
        if self.active != mode:
            self.close()
            self.health.guard(device+shared)
            if mode not in self.libs:
                self.libs[mode] = Native(mode)
            self.active = mode
            native = self.libs[mode]
            native.check(native.init(PCI.encode()))
        self.health.guard(max(0,device-self.retained)+shared)
        native = self.libs[mode]
        values, trace = native.evaluate(rows,beta)
        if mode == "B":
            if self.retained < device or self.host_bytes < host:
                self.host_bytes = host
            self.retained = native.bytes()
        else:
            observed = (U64*5)()
            native.check(native.memory(observed))
            self.retained,self.host_bytes = observed[0],observed[1]
            if observed[3] != self.retained+self.host_bytes+native_shared:
                raise RuntimeError("Carga de memória C divergente")
        charge = self.retained + self.host_bytes + shared
        if charge + allocation.request_bytes > BUDGET:
            raise RuntimeError("Pico agregado de memória excedido")
        trace["memory_bytes"] = dict(device=self.retained,host=self.host_bytes,shared=shared,charge=charge,
                                     native_shared=native_shared, compiled_shared_delta=shared-native_shared,
                                     request_bound=allocation.request_bytes, total_bound=charge+allocation.request_bytes)
        self.health.guard()
        return values,trace


_READER = Reader()


def close():
    with LOCK:
        _PREPARED.clear()
        try:
            _READER.close()
        finally:
            if _READER.health is not None:
                health, _READER.health = _READER.health, None
                health.check(health.shutdown())


atexit.register(close)


@contextmanager
def _request_lock():
    if not LOCK.acquire(timeout=REQUEST_SECONDS):
        raise RuntimeError("Prazo de espera pelo leitor SAT excedido")
    try:
        yield
    finally:
        LOCK.release()


def count(payload, *, beta=None, auto_only=False, expected_policy_sha256=None,
          preparation_scope=None, preparation_manifest_sha256=None):
    """Count models; supply beta=canonical_receipt['alpha']*sqrt(e) for B."""
    start = time.perf_counter()
    deadline = start + REQUEST_SECONDS
    def check_time():
        if time.perf_counter() >= deadline:
            raise RuntimeError("Prazo global do pedido SAT excedido")
    with _request_lock():
        selected = time.perf_counter()
        check_time()
        cfg = _configuration()
        if expected_policy_sha256 is not None and expected_policy_sha256 != cfg["policy_sha256"]:
            raise ValueError("Configuração mudou desde o planejamento")
        if auto_only and (cfg["mode"] != "auto" or type(payload) is not dict or "mode" in payload):
            raise ValueError("Entrada pública requer modo automático da configuração")
        if auto_only and preparation_scope is not None:
            if (type(preparation_manifest_sha256) is not str or len(preparation_manifest_sha256) != 64
                    or any(c not in "0123456789abcdef" for c in preparation_manifest_sha256)):
                raise ValueError("Preparo da Bancada requer o manifesto validado pelo serviço")
        _PREPARED.begin(preparation_scope, (cfg["policy_sha256"], preparation_manifest_sha256))
        normalization_start = time.perf_counter()
        updates = []
        rows, mode, input_hash = _normalize(payload, cfg["mode"], reserve=_PREPARED.reserve,
                                            preparation=_PREPARED, updates=updates)
        normalization_ms = (time.perf_counter()-normalization_start)*1000
        request_bytes = _request_bound(len(rows), sum(len(r.masks) for r in rows), sum(r.literals for r in rows))
        groups = _plan(rows,mode,cfg["rules"],request_bytes)
        if any(arm=="B" for arm,_,_ in groups):
            if type(beta) not in (float,int) or not 0 < beta < 1:
                raise ValueError("B requer beta canônico do servidor")
        sizes = [_allocation(arm,rs,request_bytes) if arm != "trivial" else 0 for arm,_,rs in groups]
        if _PREPARED.owner is not None:
            if any(a and a.device+a.host+a.shared+request_bytes+PREPARATION_BYTES > BUDGET for a in sizes):
                _PREPARED.clear()
            else:
                sizes = [replace(a, request_bytes=request_bytes+PREPARATION_BYTES) if a else a for a in sizes]
        selection_ms = (time.perf_counter()-selected)*1000
        results, traces = [None]*len(rows), []
        try:
            for (arm, reason, rs), size in zip(groups,sizes):
                check_time()
                if arm == "trivial":
                    values, trace = [4*r.trivial for r in rs], {}
                else:
                    values, trace = _READER.evaluate(arm,rs,beta,size)
                if len(values) != len(rs):
                    raise RuntimeError("Tamanho da saída divergente")
                for row,j in zip(rs,values):
                    if j & 3 or not 0 <= j <= 4 << row.n:
                        raise RuntimeError("Numerador exato fora do contrato")
                    results[row.index] = dict(K=j//4,j=j,mode=arm)
                traces.append(dict(n=rs[0].n,mode=arm,size=len(rs),indices=[r.index for r in rs],
                                   reason=reason,**trace))
                check_time()
            if _PREPARED.owner is not None:
                for entry in updates:
                    _PREPARED.store(*entry)
                check_time()
        except OSError as exc:
            close()
            raise RuntimeError(f"Driver ou DLL indisponível: {exc}") from exc
        except BaseException:
            close()
            raise
        return dict(ok=True,origin="v413",results=results,groups=traces,limits=_limits(cfg),
                    evidence=cfg["evidence"],dll_sha256=PINS.copy(),
                    input_sha256=input_hash,policy_sha256=cfg["policy_sha256"],
                    host_preparation=dict(enabled=_PREPARED.owner is not None, entries=len(_PREPARED.entries),
                                          charged_bytes=_PREPARED.bytes, hits=_PREPARED.hits,
                                          misses=_PREPARED.misses, evictions=_PREPARED.evictions,
                                          normalization_ms=normalization_ms),
                    timing_ms=dict(request=(time.perf_counter()-start)*1000,selection=selection_ms))
