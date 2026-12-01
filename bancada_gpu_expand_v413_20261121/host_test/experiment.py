"""Second host experiment. dry and freeze use CPU only; run is the operator entry point."""
from __future__ import annotations

import argparse
import contextlib
import ctypes
import hashlib
import importlib.util
import json
import math
import os
import random
import statistics
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
W = HERE.parent
SEED = 41320261122
SIZES = (64, 128, 256, 512, 1024)
DIMS = (24, 25, 26, 28, 30, 31)
ARMS = ("A", "B")
MODULES = {"old": W / "runtime/sat_exact.py", "opt": W / "optimized/sat_exact.py"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


r1 = load("host_test_r1", W / "experiment.py")
read, pin, write = r1.read, r1.pin, r1.write


def encoded(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def sequence_hash(seed_key):
    return int.from_bytes(hashlib.sha256(encoded([SEED, *seed_key])).digest()[:8], "big")


def files():
    originals = read(W / "FROZEN.json")
    review = read(W / "review/PRE_RUN_REVIEW_R2.json")
    require(pin(W / "FROZEN.json") == review["freeze"]["sha256"], "R1 freeze identity")
    for path, digest in originals["pins"].items():
        require(pin(path) == digest, f"R1 pin changed: {path}")
    paths = [Path(p) for p in originals["pins"]]
    paths += [Path(__file__), W / "FROZEN.json", W / "review/PRE_RUN_REVIEW_R2.json",
              W / "review/RESULT_REVIEW_R1.json", W / "CUDA_REVIEW.json"]
    for module in MODULES.values():
        paths += [module, *(module.parent / "sat_cuda" / f for f in
                  ("config.json", "batch_reader.dll", "frontier_fast.dll"))]
    return {str(p.resolve()): pin(p) for p in paths}


def modules():
    mods = {k: load("host_test_" + k, path) for k, path in MODULES.items()}
    for mod in mods.values():
        require(mod.BUDGET == 512 << 20 and mod.STOP_C == 80 and mod.RESERVE == 2 << 30,
                "Runtime limits changed")
    for name in ("batch_reader.dll", "frontier_fast.dll"):
        a, b = (mod.ROOT / name for mod in mods.values())
        require(not a.samefile(b) and pin(a) == pin(b) == mods["old"].PINS[name]
                == mods["opt"].PINS[name], "Expected distinct copies of the same native binary")
    return mods


class Catalog:
    def __init__(self):
        self.cases = r1.cases()
        self.controls = defaultdict(list)
        self.pools = defaultdict(list)
        for key, case in self.cases.items():
            self.controls[case["n"]].append(key)
            if case.get("timed"):
                self.pools[case["n"], "corpus"].append(key)
        require(sum(map(len, self.controls.values())) == 378, "R1 control IDs")
        oracle = load("host_test_cpu_oracle", W / "corpus/oracle.py")
        for n in (25, 31):
            rng = random.Random(sequence_hash(["sign-chain", n]))
            masks = rng.sample(range(1 << n), 1024)
            for mask in masks:
                variables = [-j if (mask >> (j - 1)) & 1 else j for j in range(1, n + 1)]
                clauses = [[-a, b] for a, b in zip(variables, variables[1:])]
                key = f"unique/n{n}/{mask:08x}"
                self.cases[key] = dict(n=n, clauses=clauses, j=4*(n+1), K=n+1)
                self.pools[n, "unique"].append(key)
        self.wire = {}
        self.j = {}
        self.dimensions = {}
        self.mask_hash = {}
        self.indices = {key:i for i,key in enumerate(self.cases)}
        for key, case in self.cases.items():
            n, clauses = case["n"], case["clauses"]
            require(case["K"] == oracle.count(n, clauses) and case["j"] == 4*case["K"], key)
            self.wire[key] = encoded(dict(n=n, clauses=clauses))
            self.j[key] = case["j"]
            self.dimensions[key] = (len(clauses), sum(map(len, clauses)))
            masks = [(sum(1 << (v-1) for v in set(c) if v > 0),
                      sum(1 << (-v-1) for v in set(c) if v < 0)) for c in clauses]
            self.mask_hash[key] = sha(encoded([n, masks]))
        for n in (25, 31):
            require(len({self.wire[k] for k in self.pools[n, "unique"]}) == 1024,
                    "Distinct signed chains required")

    def sample(self, cell, seed):
        pool = self.pools[cell["n"], cell["stratum"]].copy()
        rng = random.Random(seed)
        rng.shuffle(pool)
        size = cell["batch"]
        ids = (pool * math.ceil(size / len(pool)))[:size]
        rng.shuffle(ids)
        return ids

    def packet(self, ids):
        # Decoding creates distinct nested objects for repeated formulas, as at JSON ingress.
        wire = b"[" + b",".join(self.wire[k] for k in ids) + b"]"
        values = [self.j[k] for k in ids]
        proof = dict(ids_sha256=sha(encoded(ids)), input_sha256=sha(wire),
                     j_sha256=sha(encoded(values)), count=len(ids))
        return wire, values, proof

    def unique_counts(self, ids):
        return dict(wire=len({self.wire[i] for i in ids}), masks=len({self.mask_hash[i] for i in ids}))


def normalize(mod, forms):
    rows, _, digest = mod._normalize(dict(formulas=forms), "C")
    for row in rows:
        if row.trivial is not None:
            used = [pair for pair in row.masks if pair != (0, 0)]
            row.width, row.terms, row.domain = mod._geometry(row.n, used)
            row.terms += len(row.masks) - len(used)
    require(max(row.width for row in rows) <= 20 and
            max(len(rows), sum(row.terms for row in rows)) <= mod.MAX_C_TERMS,
            "Logical request exceeds frontier limits")
    return rows, digest


def compiled_extra(allocation):
    # R1 excludes the cubin overhead from shared; R2 already includes it.
    if getattr(allocation, "native_shared", None) is None:
        return r1.COMPILED_SHARED_RESERVE
    return 0


def arms(cell):
    return {"A": ("old", cell["batch"]) if cell["contrast"] == "implementation" else ("opt", 64),
            "B": ("opt", cell["batch"])}


def cells(catalog):
    plans = []
    for n in DIMS:
        for size in SIZES:
            strata = ["corpus", "unique"] if n in (25, 31) and size == 1024 else ["corpus"]
            for stratum in strata:
                for contrast in ("implementation", "aggregation"):
                    key = f"{contrast}/{stratum}/n{n}/{size}"
                    cell = dict(key=key, n=n, batch=size, stratum=stratum, contrast=contrast)
                    order = ["AB", "BA"] * 10
                    random.Random(sequence_hash(["order", key])).shuffle(order)
                    pairs = []
                    for idx, sequence in enumerate(order):
                        # Both contrasts receive the same per-pair input sequence, including multiplicity.
                        seed = sequence_hash(["inputs", n, size, stratum, idx])
                        ids = catalog.sample(cell, seed)
                        pairs.append(dict(seed=seed, order=sequence, unique_counts=catalog.unique_counts(ids),
                                          case_indices=[catalog.indices[i] for i in ids],
                                          **catalog.packet(ids)[2]))
                    distinctness = {}
                    for metric in ("wire", "masks"):
                        counts = [p["unique_counts"][metric] for p in pairs]
                        distinctness[metric] = dict(min_unique=min(counts), max_unique=max(counts),
                                                   min_unique_ratio=min(counts)/size, max_unique_ratio=max(counts)/size)
                    plans.append(dict(**cell, pairs=pairs, distinctness=distinctness))
    random.Random(sequence_hash(["cells"])).shuffle(plans)
    return plans


def preflight(mods, catalog, cell_list):
    prepared = {}
    for label, mod in mods.items():
        prepared[label] = {key: normalize(mod, [json.loads(wire)])[0][0]
                           for key, wire in catalog.wire.items()}
    def bound_batch(ids, layout, peaks):
        clauses = sum(catalog.dimensions[i][0] for i in ids)
        literals = sum(catalog.dimensions[i][1] for i in ids)
        body = len(b'{"formulas":[]}') + sum(len(catalog.wire[i]) for i in ids) + len(ids)-1
        request_max = 0
        for label, chunk in set(layout):
            mod = mods[label]
            require(body <= mod.MAX_BODY and len(ids) <= mod.MAX_FORMULAS, "JSON admission")
            rows = [prepared[label][i] for i in ids]
            require(max(len(rows), sum(r.terms for r in rows)) <= mod.MAX_C_TERMS, "Work admission")
            request = mod._request_bound(len(ids), clauses, literals)
            request_max = max(request_max, request)
            for at in range(0, len(rows), chunk):
                alloc = mod._allocation("C", rows[at:at+chunk], request)
                peak = peaks[label]
                for k, value in (("host", alloc.host), ("device", alloc.device),
                                 ("shared", alloc.shared + compiled_extra(alloc))):
                    peak[k] = max(peak[k], value)
        return request_max

    bounds = {}
    for cell in cell_list:
        peaks = defaultdict(Counter)
        request = max(bound_batch(catalog.sample(cell, pair["seed"]), arms(cell).values(), peaks)
                      for pair in cell["pairs"])
        total = request + sum(p["host"]+p["device"] for p in peaks.values()) + max(p["shared"] for p in peaks.values())
        require(total <= mods["old"].BUDGET, "Combined retained arenas exceed budget")
        bounds[cell["key"]] = dict(bound=total, request=request, peaks=dict(peaks))
    formulas = []
    for key, case in catalog.cases.items():
        def geometry(label):
            row = prepared[label][key]
            return dict(width=row.width, domain=row.domain, terms=row.terms)
        require(geometry("old") == geometry("opt"), "CPU geometry disagreement: " + key)
        formulas.append(dict(id=key, n=case["n"], clauses=case["clauses"], K=case["K"], j=case["j"],
                             formula_sha256=sha(catalog.wire[key]), masks_sha256=catalog.mask_hash[key],
                             geometry=geometry("old")))
    return bounds, formulas


def plan():
    pins = files()
    mods, catalog = modules(), Catalog()
    configs = cells(catalog)
    bounds, formulas = preflight(mods, catalog, configs)
    require(pins == files(), "Sources changed during preflight")
    first = read(W / "FROZEN.json")
    return dict(schema=1, seed=SEED, pins=pins, criterion=first["criterion"], guards=first["guards"],
                resamples=10000, configs=configs, bounds=bounds, formulas=formulas,
                baseline_module=dict(path=str(MODULES["old"]), sha256=pins[str(MODULES["old"])]),
                candidate_module=dict(path=str(MODULES["opt"]), sha256=pins[str(MODULES["opt"])]),
                controls={str(n):catalog.packet(ids)[2] for n, ids in catalog.controls.items()},
                unique={str(n):catalog.packet(catalog.pools[n,"unique"])[2] for n in (25,31)},
                source_r1=pin(W / "FROZEN.json"), baseline="runtime/sat_exact.py from R1",
                primary="Old C full versus optimized C full", secondary="Optimized C split64 versus optimized C full",
                population="22 timed IDs per n, repeated. Separate 1024 sign-flipped chains at n25 and n31; variable complementation is bijective, K=n+1.",
                distinctness="wire counts distinct canonical signed formula JSON; masks counts distinct (n, ordered per-clause positive/negative masks). Both counts cover the entire scheduled logical batch.",
                promotion="Aggregation above 64 requires aggregation GAIN in its own measured stratum, exact n, batch, geometry and distinctness envelope. Otherwise retain C64. Primary GAIN alone addresses the host implementation. Size 64 aggregation is an identity control.",
                metric="Warm host request from decoded, unaliased RAM input through normalize, allocation, guards, packing, GPU, synchronization and validated return. Excludes JSON transport, DLL initialization and LLM.",
                scope="Exact finite counting. A slowdown or safety refusal bounds this implementation on the measured workload.")


def current_plan():
    p = read(HERE / "FROZEN.json")
    require(p["schema"] == 1 and p["seed"] == SEED and p["pins"] == files(), "Freeze identity")
    original = read(W / "FROZEN.json")
    require(p["criterion"] == original["criterion"] and p["guards"] == original["guards"]
            and p["resamples"] == 10000, "Frozen R1 criterion and guards required")
    for label, field in (("old", "baseline_module"), ("opt", "candidate_module")):
        path = str(MODULES[label])
        require(p[field] == dict(path=path, sha256=p["pins"][path]), "Module identity: " + field)
    return p


def scheduled(catalog, frozen, cell, pair):
    ids = catalog.sample(cell, pair["seed"])
    require(ids == [frozen["formulas"][i]["id"] for i in pair["case_indices"]]
            and catalog.unique_counts(ids) == pair["unique_counts"], "Frozen ID sequence or distinctness")
    return ids


def verify_catalog(catalog, frozen):
    require(len(frozen["formulas"]) == len(catalog.cases), "Frozen catalog length")
    for item, (key, case) in zip(frozen["formulas"], catalog.cases.items()):
        require(item["id"] == key and item["formula_sha256"] == sha(catalog.wire[key])
                and item["masks_sha256"] == catalog.mask_hash[key]
                and all(item[k] == case[k] for k in ("n","clauses","K","j")), "Frozen formula: " + key)
    for n, proof in frozen["unique"].items():
        require(catalog.packet(catalog.pools[int(n),"unique"])[2] == proof, "Unique pool identity")


def native_bindings(mods):
    api = ctypes.WinDLL("kernel32", use_last_error=True).GetModuleFileNameW
    api.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_wchar), ctypes.c_uint32]
    api.restype = ctypes.c_uint32
    natives, records = {}, {}
    for label, mod in mods.items():
        native = mod.Native("C")
        handle = native.lib._handle
        buf = ctypes.create_unicode_buffer(32768)
        length = api(handle, buf, len(buf))
        path = mod.ROOT / mod.NAMES["C"]
        require(0 < length < len(buf) and Path(buf.value).samefile(path), "Wrong loaded DLL path")
        natives[label] = native  # retain both references while comparing actual OS module handles
        records[label] = dict(handle=handle, path=str(path), sha256=pin(path))
    require(records["old"]["handle"] != records["opt"]["handle"], "Windows reused the native context")
    return natives, records


def release(readers):
    with contextlib.ExitStack() as cleanup:
        for reader in readers.values():
            if reader.health is not None:
                health, reader.health = reader.health, None
                cleanup.callback(lambda h: h.check(h.shutdown()), health)
            cleanup.callback(reader.close)


class SafetyStop(Exception):
    def __init__(self, detail):
        super().__init__("Completed dispatch exceeded the kernel time threshold")
        self.detail = detail


def request(label, chunk, packet, readers, mods, beta, deadline, guards):
    mod = mods[label]
    wire, expected, proof = packet
    forms = json.loads(wire)
    begin = time.perf_counter()
    limit = min(deadline, begin + guards["max_call_seconds"])
    def check_time():
        if time.perf_counter() >= limit:
            raise TimeoutError("Cooperative deadline exceeded")
    check_time()
    rows, digest = normalize(mod, forms)
    require(digest == proof["input_sha256"] and len(rows) == len(expected), "Normalized input identity")
    bound = r1.request_bound(mod, forms)
    reader = readers[label]
    kernel_ms = max_kernel = peak = 0
    values = []
    for at in range(0, len(rows), chunk):
        check_time()
        group = rows[at:at+chunk]
        alloc = mod._allocation("C", group, bound)
        other = sum(r.retained + r.host_bytes for k,r in readers.items() if k != label)
        total = (max(reader.retained, alloc.device) + max(reader.host_bytes, alloc.host)
                 + other + alloc.shared + compiled_extra(alloc) + bound)
        require(total <= mod.BUDGET, "Retained arenas, shared and request exceed combined budget")
        got, trace = reader.evaluate("C", group, beta, alloc)
        require(got == expected[at:at+len(group)] and all(type(j) is int and not j & 3 for j in got),
                f"Native result/oracle mismatch in {label} at {at}")
        values.extend(got)
        charge = other + trace["memory_bytes"]["charge"] + compiled_extra(alloc) + bound
        require(charge <= mod.BUDGET, "Measured aggregate charge exceeds budget")
        device_time = trace["cuda_ms"]["kernel"]
        require(math.isfinite(device_time) and device_time >= 0, "Invalid CUDA time")
        if device_time > guards["max_kernel_ms"]:
            raise SafetyStop(dict(label=label, chunk=chunk, offset=at, count=len(got), kernel_ms=device_time,
                                  j_sha256=sha(encoded(got)), input_sha256=digest))
        check_time()
        kernel_ms += device_time
        max_kernel = max(max_kernel, device_time)
        peak = max(peak, charge)
    elapsed = (time.perf_counter()-begin)*1000
    observed = sha(encoded(values))
    require(observed == proof["j_sha256"], "Complete vector identity")
    return dict(label=label, chunk=chunk, count=len(values), input_sha256=digest, j_sha256=observed,
                request_ms=elapsed, kernel_ms=kernel_ms, largest_kernel_ms=max_kernel,
                calls=math.ceil(len(values)/chunk), combined_peak_bound=peak)


def idle():
    activity = r1.http("atividades")
    require(activity.get("idle") is True and not activity.get("quiescing"), "Bancada busy or quiescing")


def run():
    require(not (HERE / "TIMINGS.jsonl").exists(), "TIMINGS already exists; preserve the recorded run")
    frozen = current_plan()
    catalog, mods = Catalog(), modules()
    verify_catalog(catalog, frozen)
    canonical = r1.http("contratos")
    original = read(W / "FROZEN.json")["canonical"]
    for field in ("deployment_id","canonical_version","um_py_sha256","seal_sha256","canonical_manifest_sha256","alpha"):
        require(canonical.get("ok") and canonical[field] == original[field], "Canonical receipt changed")
    idle()
    guards = frozen["guards"]
    beta = canonical["alpha"] * math.sqrt(math.e)
    deadline = time.perf_counter() + guards["max_total_seconds"]
    natives, bindings = native_bindings(mods)
    readers = {k:mod.Reader() for k,mod in mods.items()}
    for label, reader in readers.items():
        reader.libs["C"] = natives[label]
    def call(label, chunk, packet):
        return request(label, chunk, packet, readers, mods, beta, deadline, guards)

    with (HERE / "TIMINGS.jsonl").open("x", encoding="utf8") as sink:
        def emit(kind, **fields):
            sink.write(json.dumps(dict(kind=kind, **fields), separators=(",",":"), allow_nan=False)+"\n")
            sink.flush()
            os.fsync(sink.fileno())
        try:
            emit("started", plan=pin(HERE/"FROZEN.json"), bindings=bindings, utc=datetime.now(timezone.utc).isoformat())
            for n, ids in sorted(catalog.controls.items()):
                packet = catalog.packet(ids)
                require(packet[2] == frozen["controls"][str(n)], "Control identity")
                for label in mods:
                    emit("control", n=n, label=label, result=call(label, 64, packet))
            release(readers)
            for cell in frozen["configs"]:
                idle()
                key, layout = cell["key"], arms(cell)
                try:
                    for index in range(-1, len(cell["pairs"])):
                        pair = cell["pairs"][max(index, 0)]
                        ids = scheduled(catalog, frozen, cell, pair)
                        packet = catalog.packet(ids)
                        require(all(pair[k] == v for k,v in packet[2].items()), "Frozen inputs or oracle changed")
                        order = "BA" if index == -1 else pair["order"]
                        results = {}
                        for arm in order:
                            label, chunk = layout[arm]
                            results[arm] = call(label, chunk, packet)
                        emit("warmup" if index == -1 else "pair", key=key, index=index, order=order, arms=results)
                except SafetyStop as exc:
                    emit("skipped", key=key, index=index, arm=arm, detail=exc.detail)
                finally:
                    release(readers)
            emit("finished", utc=datetime.now(timezone.utc).isoformat())
        except BaseException as exc:
            emit("failed", error_type=type(exc).__name__, error=str(exc))
            raise
        finally:
            release(readers)

def validate_result(record, proof, label, chunk, guards):
    for key in ("count","input_sha256","j_sha256"):
        require(record[key] == proof[key], "Input or oracle mismatch: " + key)
    require(record["label"] == label and record["chunk"] == chunk and
            record["calls"] == math.ceil(proof["count"]/chunk), "Wrong comparator or split")
    require(0 < record["request_ms"] <= guards["max_call_seconds"]*1000 and
            0 <= record["largest_kernel_ms"] <= guards["max_kernel_ms"] and
            record["largest_kernel_ms"] <= record["kernel_ms"] <= record["calls"]*guards["max_kernel_ms"]
            and 0 < record["combined_peak_bound"] <= guards["own_combined_bytes"], "Invalid measured bounds")


def outcome(a, b, frozen, key):
    criterion = frozen["criterion"]
    gains = [1-y/x for x,y in zip(a,b)]
    require(len(gains) == criterion["pairs"], "Incomplete pairs")
    rng = random.Random(sequence_hash(["bootstrap",key]))
    boots = [statistics.median(rng.choices(gains, k=len(gains))) for _ in range(frozen["resamples"])]
    median = statistics.median(gains)
    interval = [r1.percentile(boots, q) for q in (.025,.975)]
    p95 = [r1.percentile(v,.95) for v in (a,b)]
    positive = sum(g > 0 for g in gains)
    passed = (median >= criterion["min_median_gain"] and interval[0] >= criterion["min_ci95_gain"]
              and positive >= criterion["min_positive_pairs"] and p95[1] <= criterion["p95_ratio_max"]*p95[0])
    return dict(status="GAIN" if passed else "NO_ROBUST_GAIN", gain=median, ci95=interval,
                positive_pairs=positive, p95_ms=p95, median_ms=[statistics.median(v) for v in (a,b)])


def analyze():
    frozen, catalog = current_plan(), Catalog()
    verify_catalog(catalog, frozen)
    guards = frozen["guards"]
    source = HERE / "TIMINGS.jsonl"
    log = source.read_bytes()
    events = iter(map(json.loads, log.splitlines()))

    def take(kind):
        event = next(events, None)
        require(event and event["kind"] == kind, "Expected event " + kind)
        return event

    started = take("started")
    require(started["plan"] == pin(HERE/"FROZEN.json"), "Unbound timings")
    bindings = started["bindings"]
    require(bindings["old"]["handle"] != bindings["opt"]["handle"], "Shared DLL handle")
    for label, module in MODULES.items():
        dll = module.parent / "sat_cuda/frontier_fast.dll"
        b = bindings[label]
        require(int(b["handle"]) > 0 and Path(b["path"]) == dll and
                b["sha256"] == frozen["pins"][str(dll)], "DLL evidence mismatch")
    for n, ids in sorted(catalog.controls.items()):
        proof = catalog.packet(ids)[2]
        require(proof == frozen["controls"][str(n)], "Unbound controls")
        for label in MODULES:
            event = take("control")
            require(event["n"] == n and event["label"] == label, "Missing or reordered controls")
            validate_result(event["result"], proof, label, 64, guards)
    results = {}
    for cell in frozen["configs"]:
        a, b = [], []
        key, layout = cell["key"], arms(cell)
        for idx in range(-1,len(cell["pairs"])):
            pair = cell["pairs"][max(0,idx)]
            ids = scheduled(catalog, frozen, cell, pair)
            proof = catalog.packet(ids)[2]
            require(all(v == pair[k] for k,v in proof.items()), "Invalid frozen sequence")
            event = next(events,None)
            require(event and event.get("key") == key and event.get("index") == idx, "Unexpected event or index")
            if event["kind"] == "skipped":
                detail = event["detail"]
                label, chunk = layout[event["arm"]]
                at = detail["offset"]
                require(label == detail["label"] and chunk == detail["chunk"] and
                        0 <= at < len(ids) and at % chunk == 0 and
                        detail["count"] == len(ids[at:at+chunk]) and
                        math.isfinite(detail["kernel_ms"]) and detail["kernel_ms"] > guards["max_kernel_ms"] and
                        detail["input_sha256"] == proof["input_sha256"] and
                        detail["j_sha256"] == sha(encoded([catalog.j[k] for k in ids[at:at+chunk]])),
                        "Invalid safety stop")
                results[key] = dict(status="SKIPPED_SAFETY", completed_pairs=len(a), evidence=event)
                break
            order = "BA" if idx == -1 else pair["order"]
            require(event["kind"] == ("warmup" if idx == -1 else "pair") and event["order"] == order
                    and list(event["arms"]) == list(order), "Wrong order")
            for arm in ARMS:
                validate_result(event["arms"][arm], proof, *layout[arm], guards)
            if idx >= 0:
                a.append(event["arms"]["A"]["request_ms"])
                b.append(event["arms"]["B"]["request_ms"])
        else:
            require(Counter(p["order"] for p in cell["pairs"]) == {"AB":10,"BA":10}, "Unbalanced cell")
            stats = outcome(a,b,frozen,key)
            if cell["contrast"] == "aggregation" and cell["batch"] == 64:
                stats["status"] = "IDENTITY_CONTROL"
            results[key] = dict(**stats, stratum=cell["stratum"], contrast=cell["contrast"], distinctness=cell["distinctness"],
                                n=cell["n"], batch=cell["batch"], timed_outputs=2*len(a)*cell["batch"])
    finished = take("finished")
    require(next(events,None) is None, "Unexpected trailing records")
    delta = datetime.fromisoformat(finished["utc"])-datetime.fromisoformat(started["utc"])
    require(0 <= delta.total_seconds() <= guards["max_total_seconds"]+guards["max_call_seconds"],
            "Global time inconsistent with cooperative deadline")
    write(HERE/"RESULT.json", dict(status="ANALYZED", configs=results, criterion=frozen["criterion"],
                                  plan_sha256=started["plan"], log_sha256=sha(log),
                                  scope="Measured hot host path. Unique and repeated strata are reported separately."))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("dry","freeze","run","analyze"))
    action = parser.parse_args().operation
    if action in ("dry","freeze"):
        prepared = plan()
        if action == "freeze":
            write(HERE/"FROZEN.json",prepared)
        print(json.dumps(dict(operation=action, cells=len(prepared["configs"]),
                              peak_bytes=max(b["bound"] for b in prepared["bounds"].values()),
                              controls=sum(x["count"] for x in prepared["controls"].values()),
                              unique={n:x["count"] for n,x in prepared["unique"].items()})))
    elif action == "run":
        run()
    else:
        analyze()


if __name__ == "__main__":
    main()
