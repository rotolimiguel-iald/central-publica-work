"""Paired GPU2 energy experiment. freeze is CPU-only. Only parent runs run, after review."""
import argparse
import ast
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import random
import sys
import time
import urllib.request

from board_meter import BoardMeter, board_interval, DLL
from watchdog import supervise
from process_meter import query as process_snapshot, utc_us, window_activity

HERE = Path(__file__).resolve().parent
W = HERE.parent
OLD = W.parent / "bancada_gpu_expand_v413_20261121"
PLAN = HERE / "FROZEN.json"
RAW = HERE / "TIMINGS.jsonl"
ARM = {"A": W / "baseline", "B": W / "candidate"}
SEED = 413509021
MIN_SECONDS, TARGET_SECONDS = 3.0, 4.0
MAX_MARK_OVERHEAD_NS = 10_000_000
MAX_READ_NS = 5_000_000
MAX_MARK_FRACTION = 0.0025
ASSETS = ("sat_exact.py", "sat_cuda/batch_reader.dll", "sat_cuda/frontier_fast.dll",
          "sat_cuda/config.json", "sat_cuda/expanded_policy.json")


def require(test, message):
    if not test:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_bytes())


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii")


def digest(value):
    return hashlib.sha256(encoded(value)).hexdigest()


def sha(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def create(path, data):
    raw = encoded(data)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("xb") as out:
        out.write(raw)
        out.flush()
        os.fsync(out.fileno())
    require(tmp.read_bytes() == raw, "Receipt bytes changed")
    tmp.rename(path)  # Windows rename refuses overwrite


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def pins():
    baseline = read(W / "BASELINE.json")
    sources = {Path(p["path"]).name: p for p in baseline["files"]}
    files = [W / "BASELINE.json", HERE / "board_meter.py", HERE / "watchdog.py",
             Path(__file__), HERE / "analysis.py", HERE / "NVML_CAPABILITIES.json",
             OLD / "host_test/experiment.py", OLD / "experiment.py",
             OLD / "corpus/CASES.json", OLD / "corpus/oracle.py", OLD / "host_test/FROZEN.json"]
    previous = read(OLD / "host_test/FROZEN.json")["pins"]
    for p in files[-5:-1]:
        require(sha(p) == previous[str(p)], "GPU2 source/corpus pin changed: " + str(p))
    files.append(HERE / "process_meter.py")
    for root in ARM.values():
        files += [root / rel for rel in ASSETS]
    for rel in ASSETS:
        base = ARM["A"] / rel
        require(sha(base) == sources[base.name]["sha256"], "GPU2 baseline bytes changed")
        if rel != "sat_exact.py":
            require(sha(base) == sha(ARM["B"] / rel), "Unmatched configuration or DLL")
    cap = read(HERE / "NVML_CAPABILITIES.json")
    require(cap["source"]["sha256"] == sha(HERE / "board_meter.py")
            and cap["nvml"]["sha256"] == sha(DLL), "Measured meter or NVML DLL changed")
    return {str(p):sha(p) for p in files}


def verify_candidate():
    folder = ARM["B"]
    service = folder / "um_bancada.py"
    source = (folder / "sat_exact.py").read_text(encoding="utf-8-sig")
    require("public_preparation.json" not in source and not (folder / "sat_cuda/public_preparation.json").exists(),
            "Fixture-specific preparation asset still present")
    tree = ast.parse(service.read_bytes())
    names = {getattr(node,"attr",None) or getattr(node,"id",None) for node in ast.walk(tree)}
    require("PreparationScope" in names and any(isinstance(node,ast.keyword) and
            node.arg == "preparation_scope" for node in ast.walk(tree)), "Generic service scope not wired")
    receipt = read(folder / "CANDIDATE_R1.json")
    require(receipt["baseline_sha256"] == sha(W / "BASELINE.json") and
            set(receipt["staged_sha256"]) == {*ASSETS,"um_bancada.py"} and
            all(sha(folder/rel) == digest for rel,digest in receipt["staged_sha256"].items()),
            "Candidate receipt does not bind the staged bytes")
    return service


def pool_data():
    old = load("energy_previous_harness", OLD / "host_test/experiment.py")
    catalog = old.Catalog()  # Recomputes every expected count with the independent CPU oracle.
    pools = {}
    for n in (25, 31):
        for stratum in ("corpus", "unique"):
            keys = catalog.pools[n, stratum]
            pool = [dict(form=json.loads(catalog.wire[k]), j=catalog.j[k]) for k in keys]
            distinct = len({encoded(row["form"]) for row in pool})
            require(distinct == (22 if stratum == "corpus" else 1024), "Unexpected diversity")
            pools[f"n{n}_{stratum}"] = pool
    return pools


def packet(pool, seed):
    rng = random.Random(seed)
    indices = list(range(len(pool)))
    rng.shuffle(indices)
    ids = (indices * math.ceil(1024 / len(indices)))[:1024]
    rng.shuffle(ids)
    # Decode fresh, independent nested lists even when a formula repeats.
    forms = json.loads(encoded([pool[i]["form"] for i in ids]))
    expected = [pool[i]["j"] for i in ids]
    return forms, expected, dict(input=digest(forms), oracle=digest(expected))


def make_plan():
    pinned = final_pins()
    pools = pool_data()
    rng = random.Random(SEED)
    keys = sorted(pools)
    rng.shuffle(keys)
    cells = []
    for key in keys:
        order = ["AB", "BA"] * 10
        rng.shuffle(order)
        schedule = []
        for side in ["AB", *order]:
            seed = rng.randrange(1 << 60)
            _, _, proof = packet(pools[key], seed)
            schedule.append(dict(order=side, seed=seed, **proof))
        cells.append(dict(key=key, pilot=schedule[0], pairs=schedule[1:]))
    require(pinned == final_pins(), "Sources changed during freeze")
    return dict(schema=1, seed=SEED, pins=pinned, pools=pools, cells=cells,
                arms={"A":"B21-v413-GPU2", "B":"candidate/PreparationScope"},
                min_window_s=MIN_SECONDS, target_window_s=TARGET_SECONDS, max_mark_overhead_ns=MAX_MARK_OVERHEAD_NS,
                max_read_ns=MAX_READ_NS, max_mark_fraction=MAX_MARK_FRACTION,
                sizing="Excluded three warm requests per arm. ceil(target/min(mean full-block seconds per request A,B)); same fixed repetitions throughout the cell.",
                guards=dict(max_kernel_ms=500, max_arm_seconds=90, global_seconds=1800,
                            temperature_c=80, min_free_bytes=2<<30, budget_bytes=512<<20, fixed_limit_mw=575000),
                criterion=dict(pairs=20, positives=19, min_energy_ci95_lower_fraction=.10,
                               max_latency_ci95_upper_ratio=1.0, max_latency_p95_ratio=1.05,
                               speedup_max_latency_ci95_ratio=.95,
                               cold_max_latency_ci95_ratio=1.05,
                               resamples=50000, seed=SEED, unit="paired arm window"))


def final_pins():
    service = verify_candidate()
    extras = (service, ARM["B"] / "CANDIDATE_R1.json", W / "math/BINDING.json")
    return {**pins(), **{str(path):sha(path) for path in extras}}


def local_get(route):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open("http://127.0.0.1:18777/api/" + route, timeout=2) as response:
        return json.load(response)


def idle():
    status = local_get("atividades")
    require(status.get("idle") is True and not status.get("quiescing"), "Bancada active or quiescing")


def window_reason(first, last, wall_ns):
    require(last["before_ns"]-first["after_ns"] >= wall_ns > 0, "Invalid nested clocks")
    if wall_ns < MIN_SECONDS * 1e9:
        return "JANELA_CURTA"
    read_ns = [m["after_ns"]-m["before_ns"] for m in (first,last)]
    require(min(read_ns)>=0, "Invalid read timestamps")
    excess = last["after_ns"] - first["before_ns"] - wall_ns
    if max(read_ns)>MAX_READ_NS or excess>min(MAX_MARK_OVERHEAD_NS, MAX_MARK_FRACTION*wall_ns):
        return "MARGEM_DOS_MARCADORES"
    return None


def do_worker(task):
    require(sha(PLAN) == task["freeze"], "Plan digest changed")
    plan = read(PLAN)
    cell = plan["cells"][task["cell"]]
    pair = cell["pilot"] if task["pair"] == -1 else cell["pairs"][task["pair"]]
    root = ARM[task["arm"]]
    for rel in ASSETS:
        path = root / rel
        require(plan["pins"][str(path)] == sha(path), "Staged runtime changed")
    forms, expected, proof = packet(plan["pools"][cell["key"]], pair["seed"])
    require(all(pair[k] == v for k,v in proof.items()), "Packet/oracle pin changed")
    mod = load("energy_reader", root / "sat_exact.py")
    require((mod.BUDGET,mod.RESERVE,mod.STOP_C) == (512<<20,2<<30,80), "Runtime guard mismatch")
    limits_hash = plan["pins"][str(root / "sat_cuda/config.json")]
    payload = dict(formulas=forms)
    scope = mod.PreparationScope() if task["arm"] == "B" else None
    kwargs = dict(beta=task["beta"], expected_policy_sha256=limits_hash, auto_only=True)
    native = mod._READER.evaluate
    covered = []
    peak = largest = 0
    def evaluate(mode, rows, beta, allocation):
        nonlocal peak, largest
        values, trace = native(mode, rows, beta, allocation)
        ids = [r.index for r in rows]
        require(len(values) == len(ids) and all(type(v) is int and v == expected[i]
                for v,i in zip(values,ids)), "Native/oracle mismatch")
        covered.extend(ids)
        kernel = trace["cuda_ms"]["kernel"]
        bound = trace["memory_bytes"]["total_bound"]
        require(math.isfinite(kernel) and 0 <= kernel <= 500 and 0 < bound <= mod.BUDGET,
                "Kernel time/memory stop before next dispatch")
        largest, peak = max(largest,kernel), max(peak,bound)
        return values, trace
    mod._READER.evaluate = evaluate
    all_indices = list(range(len(forms)))
    def request(prepared):
        covered.clear()
        opts = dict(kwargs)
        if prepared and scope is not None:
            opts["preparation_scope"] = scope
            opts["preparation_manifest_sha256"] = task["manifest"]
        start = time.perf_counter_ns()
        answer = mod.count(payload, **opts)
        elapsed = time.perf_counter_ns() - start
        require(answer["ok"] is True and answer["input_sha256"] == proof["input"]
                and answer["policy_sha256"] == limits_hash, "Runtime binding mismatch")
        results = answer["results"]
        require(len(results) == len(expected) and sorted(covered) == all_indices
                and all(type(r["j"]) is int and type(r["K"]) is int and
                        r["j"] == j == 4*r["K"] for r,j in zip(results,expected)),
                "Returned count mismatch or missing native recomputation")
        ctl = answer.get("host_preparation", {})
        shape = [(g["mode"], g["indices"], g.get("permutation_sha256")) for g in answer["groups"]]
        return elapsed, ctl, digest(shape)
    cap = read(HERE / "NVML_CAPABILITIES.json")["device"]
    try:
        with BoardMeter(expected_uuid=cap["uuid"]) as meter:
            def check_cap():
                require(meter.configured_limit_mw() == meter.enforced_limit_mw() == 575000, "Power limit changed")
            def health():
                h = mod._READER.health
                temp, memory = mod.U32(), mod.Memory()
                import ctypes
                h.check(h.temp(h.handle,0,ctypes.byref(temp)))
                h.check(h.mem(h.handle,ctypes.byref(memory)))
                require(temp.value < mod.STOP_C and mod.RESERVE <= memory.free <= memory.total, "Physical guard")
                return dict(temperature_c=temp.value, free_bytes=memory.free)
            require(meter._string("nvmlSystemGetDriverVersion") == cap["driver"], "NVML driver changed")
            check_cap()
            _, _, layout = request(False)  # Initialize the native reader identically for both arms.
            cold_ns, cold, cold_layout = request(True)  # First use of the fresh host preparation scope.
            require(cold_layout == layout and not cold.get("hits",0), "Cold control mismatch")
            if scope is not None:
                require(cold.get("enabled") is True, "Candidate preparation scope inactive")
            payload["formulas"] = json.loads(encoded(forms))  # Independent equivalent objects after cold use.
            require(payload["formulas"] is not forms and digest(payload["formulas"]) == proof["input"], "Reload mismatch")
            before_health = health()
            before_processes = process_snapshot(meter)
            times, hits, misses = [], [], []
            repeats = task["repeats"]
            require(type(repeats) is int and 1 <= repeats <= 1024, "Repetition guard")
            first = meter.energy_mark()
            start_us = utc_us()
            t0 = time.perf_counter_ns()
            for _ in range(repeats):
                ns, telemetry, current_layout = request(True)
                require(layout == current_layout, "Dispatch layout changed within arm")
                times.append(ns)
                hits.append(telemetry.get("hits",0))
                misses.append(telemetry.get("misses",0))
            t1 = time.perf_counter_ns()
            end_us = utc_us()
            last = meter.energy_mark()
            after_health = health()
            after_processes = process_snapshot(meter)
            activity = window_activity(meter,start_us,end_us)
            check_cap()
            length = (t1 - t0)/1e9
            energy = None
            reason = window_reason(first,last,t1-t0) if task["pair"] >= 0 else "PILOTO"
            if reason is None:
                energy = board_interval(first,last,1024*repeats)
                energy["board_j_per_task"] = energy["board_j"] / repeats
            require(last["energy_mj"] >= first["energy_mj"], "Counter reset")
            return dict(**proof, arm=task["arm"], repeats=repeats, cold_ns=cold_ns,
                        cold_preparation=cold, layout=layout, request_ns=times,
                        prep_hits=hits, prep_misses=misses, marks=[first,last],
                        compute_processes=[before_processes,after_processes], process_activity=activity,
                        wall_ns=t1-t0, energy=energy, energy_exclusion=reason, formulas=1024*repeats, health=[before_health,after_health],
                        formulas_per_s=1024*repeats/length, peak_bytes=peak, max_kernel_ms=largest)
    finally:
        mod.close()


def run():
    require(not RAW.exists(), "Preserve prior or incomplete trial")
    full = read(PLAN)
    identity = sha(PLAN)
    require(full["pins"] == final_pins(), "Frozen files changed")
    service = local_get("contratos")
    baseline = read(W / "BASELINE.json")
    canon = baseline["canonical"]
    manifest = next(r["sha256"] for r in baseline["files"] if Path(r["path"]).name == "canonical_contracts.json")
    require(service.get("ok") and service.get("deployment_id") == "B21-v413-GPU2"
            and service.get("canonical_version") == canon["version"]
            and service.get("um_py_sha256") == canon["script"]["sha256"]
            and service.get("seal_sha256") == canon["seal"]["sha256"]
            and service.get("canonical_manifest_sha256") == manifest, "Live baseline identity")
    beta = service["alpha"] * math.sqrt(math.e)
    require(math.isfinite(beta) and 0 < beta < 1, "Invalid canonical alpha")
    deadline = time.monotonic()+1800
    idle()
    with RAW.open("xb") as sink:
        def emit(kind, **fields):
            sink.write(encoded(dict(kind=kind, **fields)) + b"\n")
            sink.flush()
            os.fsync(sink.fileno())
        emit("start", freeze=identity, deployment=service["deployment_id"])
        try:
            for c, cell in enumerate(full["cells"]):
                repeats = 3
                for i,pair in enumerate([cell["pilot"], *cell["pairs"]], -1):
                    arms = {}
                    for arm in pair["order"]:
                        require(time.monotonic() < deadline, "Global deadline")
                        task = dict(freeze=identity, cell=c, pair=i, arm=arm, beta=beta, manifest=manifest, repeats=repeats)
                        arms[arm] = supervise(Path(__file__), task, deadline, idle)
                        emit("arm", cell=c, pair=i, arm=arm, result=arms[arm])
                    require(arms["A"]["layout"] == arms["B"]["layout"], "Unmatched native routes")
                    if i == -1:
                        fastest = min(r["wall_ns"]/3e9 for r in arms.values())
                        repeats = math.ceil(TARGET_SECONDS / fastest)
                        require(1 <= repeats <= 1024, "Pilot outside bounded work envelope")
                        emit("repetitions", cell=c, repeats=repeats)
                    else:
                        print(f"{cell['key']} par {i+1:02d}/20  A {arms['A']['wall_ns']/1e9:.3f}s  "
                              f"B {arms['B']['wall_ns']/1e9:.3f}s", flush=True)
            require(final_pins()==full["pins"] and sha(PLAN)==identity, "Pins changed during trial")
            emit("finish", freeze=identity)
        except BaseException as exc:
            emit("failed", error=str(exc), error_type=type(exc).__name__)
            raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["freeze","run","_worker","analyze"])
    op = parser.parse_args().operation
    if op == "freeze":
        create(PLAN, make_plan())
        print(sha(PLAN))
    elif op == "run":
        run()
    elif op == "_worker":
        print(json.dumps(do_worker(json.load(sys.stdin)), allow_nan=False))
    else:
        from analysis import analyze
        create(HERE / "RESULT.json", analyze())
