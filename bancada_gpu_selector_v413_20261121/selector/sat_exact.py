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
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "sat_cuda"
PCI = "0000:81:00.0"
GPU_UUID = b"GPU-b4912ac9-73e7-dd3c-fd69-7684e7f4539f"
RESIDENT_BLOCKS = 170 * 24  # fast01/FROZEN.json; UUID checked before admission.
BUDGET = 512 << 20
RESERVE = 2 << 30
STOP_C = 80
MAX_BODY = 65536
MAX_FORMULAS = 64
MAX_B_VISITS = 1 << 32
MAX_C_TERMS = 1 << 25
NAMES = {"B": "batch_reader.dll", "C": "frontier_fast.dll"}
PINS = {"batch_reader.dll":"8e1f86d5af1ba2bf327a66ae63f8409b5bceb8d4983b5fe46f66bb4acc48d07e","frontier_fast.dll":"651ee5592cf534884e4800dadafa5bd4c1c00deacdfd6f6fc4e2a14102479d4a"}
EVIDENCE = {"file":"rtx5090_lotes_v413_20261121/FAST_RESULT_REVIEW.json","sha256":"8c983b3c0dd35d1b0394b52dc151103323bec557a01f7728162b620d7a3b04ad"}
U32, U64, F32 = ct.c_uint32, ct.c_uint64, ct.c_float
P32, P64, PF = ct.POINTER(U32), ct.POINTER(U64), ct.POINTER(F32)
LOCK = threading.RLock()


def _configuration():
    raw = (ROOT / "config.json").read_bytes()
    cfg = json.loads(raw.decode("utf-8-sig"))
    fixed = dict(schema=1, origin="v413", pci=PCI, budget_bytes=BUDGET,
                 min_free_bytes=RESERVE, stop_temperature_c=STOP_C,
                 dll_sha256=PINS, evidence=EVIDENCE)
    if not isinstance(cfg, dict) or any(cfg.get(k) != v for k, v in fixed.items()):
        raise RuntimeError("Configuração incompatível com o release auditado")
    if cfg.get("mode") not in ("auto", "B", "C"):
        raise RuntimeError("Modo persistente inválido")
    cfg["policy_sha256"] = hashlib.sha256(raw).hexdigest()
    return cfg


def status():
    """Read persistent configuration without loading a driver or starting CUDA."""
    cfg = _configuration()
    return dict(ok=True, origin="v413", mode=cfg["mode"], pci=PCI,
                dll_sha256=PINS.copy(), evidence=EVIDENCE.copy(), policy_sha256=cfg["policy_sha256"],
                limits=dict(n_min=0, n_max=24, max_formulas=MAX_FORMULAS,
                            max_json_bytes=MAX_BODY, budget_bytes=BUDGET,
                            min_free_bytes=RESERVE, stop_temperature_c=STOP_C,
                            max_B_clause_visits=MAX_B_VISITS, max_C_terms=MAX_C_TERMS,
                            frontier_width_cap=20),
                policy="Heurística conservadora fast01: C em largura até 3 e faixa de cláusulas calibrada, "
                       "n20/lote64 ou n22,24/lotes8,32,64. B nas demais cargas admitidas. "
                       "C pode admitir carga acima do teto de enumeração por seu próprio limite de trabalho.",
                scope="J=4K por fórmula. Sete de nove configurações atingiram o critério experimental. "
                      "Os tempos da API dependem da carga e do preparo.")


@dataclass
class Row:
    index: int
    n: int
    masks: list
    trivial: int | None
    width: int
    terms: int
    domain: int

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
        component = parent[(scope & -scope).bit_length() - 1]
        before = live[component]
        after = (before | scope) & ~ends[j]
        domain = max(domain, (before | scope).bit_count())
        width = max(width, after.bit_count())
        terms += 1 << (before | after).bit_count()
        live[component] = after
    return width, terms, domain


def _normalize(payload, mode):
    if type(payload) is not dict or set(payload) - {"formulas", "mode"}:
        raise ValueError("Esperado objeto formulas, com mode opcional")
    forms = payload.get("formulas")
    if type(forms) is not list or not 1 <= len(forms) <= MAX_FORMULAS:
        raise ValueError("Lote deve conter de 1 a 64 fórmulas")
    mode = payload.get("mode", mode)
    if mode not in ("auto", "B", "C"):
        raise ValueError("Modo esperado: auto, B ou C")
    rows, snapshot = [], []
    items = 0
    for i, form in enumerate(forms):
        if type(form) is not dict or set(form) != {"n", "clauses"}:
            raise ValueError("Cada fórmula requer n e clauses")
        n, clauses = form["n"], form["clauses"]
        if type(n) is not int or not 0 <= n <= 24 or type(clauses) is not list:
            raise ValueError("n inteiro 0..24 e clauses lista são obrigatórios")
        items += len(clauses)
        masks, signed = [], []
        empty = False
        if items > MAX_BODY:
            raise ValueError("Lote excede admissão de entrada")
        for clause in clauses:
            if type(clause) is not list:
                raise ValueError("Cada cláusula deve ser uma lista de inteiros")
            items += len(clause)
            if items > MAX_BODY:
                raise ValueError("Lote excede admissão de entrada")
            clause = clause.copy()
            p = q = 0
            for x in clause:
                if type(x) is not int or not 1 <= abs(x) <= n:
                    raise ValueError("Literal inválido para n declarado")
                if x > 0:
                    p |= 1 << (x-1)
                else:
                    q |= 1 << (-x-1)
            masks.append((p,q))
            signed.append(clause)
            empty |= not clause
        snapshot.append(dict(n=n,clauses=signed))
        trivial = 0 if empty else (1 << n if not masks else None)
        rows.append(Row(i, n, masks, trivial, 0, 0, 0))
    encoded = json.dumps(snapshot,sort_keys=True,separators=(",", ":")).encode("ascii")
    envelope = {"formulas":[]}
    if "mode" in payload:
        envelope["mode"] = mode
    if len(encoded)+len(json.dumps(envelope,separators=(",",":")))-2 > MAX_BODY:
        raise ValueError("JSON compacto excede 65536 bytes")
    geometry = {}  # Request-local: one validated config; key equality checks every mask.
    for row in rows:
        if row.trivial is None and mode != "B":
            key = (row.n, tuple(row.masks))
            if key not in geometry:
                geometry[key] = _geometry(row.n, row.masks)
            row.width, row.terms, row.domain = geometry[key]
    return rows, mode, hashlib.sha256(encoded).hexdigest()


def _plan(rows, mode):
    bins = defaultdict(list)
    peaks = {20:52, 22:58, 24:64}
    for row in rows:
        calibrated = (row.n in peaks and row.domain <= 3 and
                      row.n//2 <= len(row.masks) <= peaks[row.n])
        bins[row.n, calibrated, row.trivial is not None].append(row)
    groups = []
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
    if visits <= MAX_B_VISITS:
        return groups
    moved = set()
    if mode == "auto":
        # At most 64 rows. Prefer the most enumeration work saved per C term.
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
            admitted.append((arm,reason,keep))
        if swap:
            admitted.append(("C","admissão por custo estrutural antes do despacho",swap))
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
        offsets, pos, neg = (U32*(f+1))(), (U32*m)(), (U32*m)()
        cursor = 0
        for i,row in enumerate(rows):
            for p,q in row.masks:
                pos[cursor], neg[cursor] = p,q
                cursor += 1
            offsets[i+1] = cursor
        out = (U64*f)()
        if self.mode == "B":
            times = (F32*5)()
            self.check(self.run(1,n,f,offsets,pos,neg,beta,1,out,times))
            extra = {}
        else:
            times, stats, perm, sort_bytes = (F32*6)(), (Stats*f)(), (U32*m)(), U64()
            self.check(self.run(n,f,offsets,pos,neg,1,out,stats,perm,m,ct.byref(sort_bytes),times))
            if sort_bytes.value != 12*m+196:
                raise RuntimeError("Contabilidade de ordenação divergente")
            for i,row in enumerate(rows):
                seen = bytearray(len(row.masks))
                for j in range(offsets[i], offsets[i+1]):
                    k = perm[j]
                    if k >= len(seen) or seen[k]:
                        raise RuntimeError("Permutação nativa inválida")
                    seen[k] = 1
                if (stats[i].width, stats[i].transitions) != (row.width, row.terms):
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


def _allocation(mode, rows):
    f, n = len(rows), rows[0].n
    m = sum(len(r.masks) for r in rows)
    if mode == "B":
        blocks = ((1<<n)+255)//256
        host = ((4*(f+1)+8*m+7)&~7) + 8*(max(len(r.masks) for r in rows)+1+f)
        device = host+8*f*(blocks+(blocks+255)//256)
        peak_blocks = max(min(4096,blocks)*f, ((blocks+255)//256)*f, f)
        shared = 2048 * min(peak_blocks, RESIDENT_BLOCKS)
    else:
        packet = ((72*f+44*m+7)&~7)+8*f
        host = packet + 12*m+196
        wide = [r for r in rows if r.width > 11]
        device = packet + sum(16 << r.width for r in wide)
        narrow = min(f,RESIDENT_BLOCKS) * max((16 << r.width for r in rows if r.width <= 11), default=0)
        shared = max(narrow, 1024*RESIDENT_BLOCKS if wide else 0)
    if device+host+shared > BUDGET:
        raise ValueError("Orçamento acumulado de memória excede 512 MiB")
    return Allocation(device,host,shared)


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

    def evaluate(self, mode, rows, beta, allocation):
        if self.broken:
            raise RuntimeError("Falha anterior ao liberar CUDA: reinício do processo necessário")
        if self.health is None:
            self.health = Health()
        device, host, shared = allocation.device, allocation.host, allocation.shared
        if (self.active == mode and
                max(device,self.retained)+max(host,self.host_bytes)+shared > BUDGET):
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
            if observed[3] != self.retained+self.host_bytes+shared:
                raise RuntimeError("Carga de memória C divergente")
        charge = self.retained + self.host_bytes + shared
        if charge > BUDGET:
            raise RuntimeError("Pico agregado de memória excedido")
        trace["memory_bytes"] = dict(device=self.retained,host=self.host_bytes,shared=shared,charge=charge)
        self.health.guard()
        return values,trace


_READER = Reader()


def close():
    with LOCK:
        try:
            _READER.close()
        finally:
            if _READER.health is not None:
                health, _READER.health = _READER.health, None
                health.check(health.shutdown())


atexit.register(close)


def count(payload, *, beta=None, auto_only=False, expected_policy_sha256=None):
    """Count models; supply beta=canonical_receipt['alpha']*sqrt(e) for B."""
    start = time.perf_counter()
    with LOCK:
        selected = time.perf_counter()
        cfg = _configuration()
        if expected_policy_sha256 is not None and expected_policy_sha256 != cfg["policy_sha256"]:
            raise ValueError("Configuração mudou desde o planejamento")
        if auto_only and (cfg["mode"] != "auto" or type(payload) is not dict or "mode" in payload):
            raise ValueError("Entrada pública requer modo automático da configuração")
        rows, mode, input_hash = _normalize(payload,cfg["mode"])
        groups = _plan(rows,mode)
        if any(arm=="B" for arm,_,_ in groups):
            if type(beta) not in (float,int) or not 0 < beta < 1:
                raise ValueError("B requer beta canônico do servidor")
        sizes = [_allocation(arm,rs) if arm != "trivial" else 0 for arm,_,rs in groups]
        selection_ms = (time.perf_counter()-selected)*1000
        results, traces = [None]*len(rows), []
        try:
            for (arm, reason, rs), size in zip(groups,sizes):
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
        except OSError as exc:
            close()
            raise RuntimeError(f"Driver ou DLL indisponível: {exc}") from exc
        except BaseException:
            close()
            raise
        return dict(ok=True,origin="v413",results=results,groups=traces,
                    evidence=EVIDENCE.copy(),dll_sha256=PINS.copy(),
                    input_sha256=input_hash,policy_sha256=cfg["policy_sha256"],
                    timing_ms=dict(request=(time.perf_counter()-start)*1000,selection=selection_ms))
