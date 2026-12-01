"""Prepare GPU2 staging plans from independently pinned final inputs.

CLI: prepare_release.py INPUTS.json SHA256_OF_INPUTS
Paths are absolute or relative to the mission root. INPUTS contains
baseline_sha256, result_sha256 and files. Each files key is a destination
basename from TARGETS and its value is {"source": "...", "sha256": "..."}.
The source may have a revision suffix. No runtime module is imported.
Optional result_path is relative to the mission root (default RESULT.json).
FROZEN.json and TIMINGS.jsonl must be siblings of the selected result.
"""
import argparse
import ast
import copy
import hashlib
import json
import math
import os
import random
from pathlib import Path
from statistics import median, quantiles
from tempfile import NamedTemporaryFile

W = Path(__file__).resolve().parents[1]
B = Path(r"C:\IALD\Bancada_Um")
A = Path(r"C:\IALD\projetos_pyhton\IALD")
CUDA = B / "bancada" / "sat_cuda"
MANIFEST = B / "canonical_contracts.json"
TARGETS = (
    B / "um_bancada.py", B / "mcp_um.py", B / "bancada" / "sat_exact.py",
    CUDA / "batch_reader.dll", CUDA / "frontier_fast.dll",
    CUDA / "config.json", CUDA / "expanded_policy.json",
    A / "iald_bench_catalog.py", A / "iald_operator_bench.py",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def staged(value):
    path = (W / value).resolve()
    require(path.is_relative_to(W), f"Input outside mission: {value}")
    return path


def pinned(path, expected):
    raw = path.read_bytes()
    require(digest(raw) == expected, f"SHA-256 mismatch: {path}")
    return raw


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def formula_shape(case):
    """Recompute component-local frontier costs in original clause order."""
    clauses = [set(map(abs, clause)) for clause in case["clauses"]]
    components = []
    for scope in clauses:
        group = scope.copy()
        if group:
            for other in components.copy():
                if group & other:
                    components.remove(other)
                    group.update(other)
            components.append(group)
    width = domain = 0
    terms = clauses.count(set())
    for component in components:
        stream = [scope for scope in clauses if scope & component]
        last = {v: i for i, scope in enumerate(stream) for v in scope}
        live = set()
        for i, scope in enumerate(stream):
            current = live | scope
            following = {v for v in current if last[v] > i}
            domain = max(domain, len(current))
            width = max(width, len(following))
            terms += 1 << len(live | following)
            live = following
    return len(clauses), width, domain, terms


def compact_hash(value):
    return digest(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii"))


def verify_host_matrix(frozen, result, log):
    events = iter(json.loads(line) for line in log.splitlines())
    started = next(events)
    require(started["kind"] == "started" and started["plan"] == result["plan_sha256"], "Wrong timing run")
    criterion = dict(pairs=20, min_median_gain=.10, min_ci95_gain=.10, min_positive_pairs=19, p95_ratio_max=1.05)
    require(result["criterion"] == frozen["criterion"] == criterion, "Criterion changed")
    require(frozen["resamples"] == 10000, "Unexpected bootstrap size")
    controls = positions = 0

    def exact(record, proof, label, chunk):
        require(all(record[k] == proof[k] for k in ("count", "input_sha256", "j_sha256"))
                and record["label"] == label and record["chunk"] == chunk
                and record["calls"] == math.ceil(proof["count"] / chunk), "Wrong arm, partition or exact output")

    corpus = json.loads((W / "corpus/CASES.json").read_bytes())["cases"]
    controls_by_n = {}
    for case in [*corpus, dict(id="n0/empty", n=0, clauses=[], j=4), dict(id="n0/unsat", n=0, clauses=[[]], j=0)]:
        controls_by_n.setdefault(case["n"], []).append(case)
    require(set(frozen["controls"]) == set(map(str,controls_by_n)), "Missing control dimensions")
    for n, cases in sorted(controls_by_n.items()):
        proof = frozen["controls"][str(n)]
        require(proof == dict(count=len(cases), ids_sha256=compact_hash([c["id"] for c in cases]),
                              input_sha256=compact_hash([dict(n=n, clauses=c["clauses"]) for c in cases]),
                              j_sha256=compact_hash([c["j"] for c in cases])), "Control vector differs from CPU reference")
        for label in ("old", "opt"):
            event = next(events)
            require((event["kind"], event["n"], event["label"]) == ("control", n, label), "Missing exact control")
            exact(event["result"], proof, label, 64)
            controls += proof["count"]
    require(controls > 0, "Empty control set")
    for cell in frozen["configs"]:
        stats = result["configs"][cell["key"]]
        contrast = cell["contrast"]
        times_a, times_b = [], []
        require(contrast in ("aggregation","implementation") and len(cell["pairs"]) == criterion["pairs"],
                "Unexpected contrast or pair count")
        for i in range(-1, len(cell["pairs"])):
            event = next(events)
            pair = cell["pairs"][max(0, i)]
            require((event["key"], event["index"]) == (cell["key"], i), "Incomplete or reordered matrix")
            if event["kind"] == "skipped":
                require(stats["status"] == "SKIPPED_SAFETY" and stats["evidence"] == event
                        and stats["completed_pairs"] == max(0, i), "Unbound skip")
                break
            order = "BA" if i < 0 else pair["order"]
            require(event["kind"] == ("warmup" if i < 0 else "pair") and event["order"] == order
                    and "".join(event["arms"]) == order and pair["count"] == cell["batch"], "Wrong timing arm order")
            exact(event["arms"]["A"], pair, "old" if contrast == "implementation" else "opt",
                  cell["batch"] if contrast == "implementation" else 64)
            exact(event["arms"]["B"], pair, "opt", cell["batch"])
            positions += 2 * pair["count"]
            if i >= 0:
                times_a.append(event["arms"]["A"]["request_ms"])
                times_b.append(event["arms"]["B"]["request_ms"])
        else:
            identity = contrast == "aggregation" and cell["batch"] == 64
            gains = [1 - b/a for a,b in zip(times_a,times_b)]
            seed = int(compact_hash([frozen["seed"], "bootstrap", cell["key"]])[:16], 16)
            rng = random.Random(seed)
            bootstrap = [median(rng.choices(gains, k=len(gains))) for _ in range(frozen["resamples"])]
            percentiles = quantiles(bootstrap, n=1000, method="inclusive")
            ci = [percentiles[24], percentiles[974]]
            p95 = [quantiles(t, n=20, method="inclusive")[-1] for t in (times_a, times_b)]
            wins = sum(b < a for a,b in zip(times_a,times_b))
            passed = median(gains) >= .10 and ci[0] >= .10 and wins >= 19 and p95[1] <= 1.05*p95[0]
            require(all(math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12)
                        for a,b in zip([median(gains), *ci, *p95], [stats["gain"], *stats["ci95"], *stats["p95_ms"]], strict=True))
                    and stats["positive_pairs"] == wins, "Statistics differ from the linked timing matrix")
            label = "IDENTITY_CONTROL" if identity else ("GAIN" if passed else "NO_ROBUST_GAIN")
            require(stats["status"] == label
                    and stats["timed_outputs"] == 2 * criterion["pairs"] * cell["batch"], "Unbound cell outcome")
    require(next(events)["kind"] == "finished" and next(events,None) is None, "Truncated or trailing timing data")
    return dict(controls_both_readers=controls, matrix_positions_including_warmup=positions)


def measured_envelopes(frozen, result, frozen_pins, host):
    if host:
        formulas = frozen["formulas"]
    else:
        path = W / "corpus/CASES.json"
        formulas = json.loads(pinned(path, frozen_pins[path]))["cases"]
    by_id = {case["id"]: case for case in formulas}
    require(len(by_id) == len(formulas), "Duplicate frozen formula ID")
    cells = {c["key"]: c for c in frozen["configs"]}
    require(len(cells) == len(frozen["configs"]) and set(cells) == set(result["configs"]), "Cell keys differ")
    shapes = {}
    mask_ids = {}
    bounds = {}
    for key, stats in result["configs"].items():
        cell = cells[key]
        n, batch = cell["n"], cell["batch"]
        contrast = cell["contrast"] if host else cell["comparison"]
        capacity = host and contrast == "aggregation" and batch == 64 and stats["status"] == "IDENTITY_CONTROL"
        if not capacity and stats["status"] != "GAIN":
            continue
        if host:
            require(stats["contrast"] == contrast and stats["stratum"] == cell["stratum"], "Result stratum differs")
        require((stats["n"], stats["batch"]) == (n, batch), f"GAIN cell differs: {key}")
        require(len(cell["pairs"]) == frozen["criterion"]["pairs"], f"Incomplete schedule: {key}")
        seen = set()
        distinct = []
        for pair in cell["pairs"]:
            if host:
                indices = pair["case_indices"]
                require(all(type(i) is int and 0 <= i < len(formulas) for i in indices), "Bad case index")
                ids = [formulas[i]["id"] for i in indices]
                require(compact_hash(ids) == pair["ids_sha256"], f"Scheduled ID digest differs: {key}")
            else:
                ids = pair["ids"]
            require(len(ids) == batch, f"Wrong frozen batch size: {key}")
            seen.update(ids)
            for case_id in set(ids) - mask_ids.keys():
                case = by_id[case_id]
                masks = [[sum(1 << (v-1) for v in set(c) if v > 0),
                          sum(1 << (-v-1) for v in set(c) if v < 0)] for c in case["clauses"]]
                mask_ids[case_id] = compact_hash([case["n"], masks])
                if host:
                    require(mask_ids[case_id] == case["masks_sha256"], "Frozen mask identity differs")
            distinct.append(len({mask_ids[i] for i in ids}))
            if host:
                require(distinct[-1] == pair["unique_counts"]["masks"], "Scheduled mask diversity differs")
        for case_id in seen:
            case = by_id[case_id]
            require(case["n"] == n, f"Wrong dimension: {case_id}")
            if case_id not in shapes:
                m, width, domain, terms = formula_shape(case)
                if host:
                    require(compact_hash(dict(n=n, clauses=case["clauses"])) == case["formula_sha256"]
                            and dict(width=width, domain=domain, terms=terms) == case["geometry"],
                            f"Frozen formula/geometry differs: {case_id}")
                shapes[case_id] = m, width, domain, terms
        clauses, widths, domains, costs = zip(*(shapes[k] for k in seen))
        if host:
            measured = dict(min_unique=min(distinct), max_unique=max(distinct),
                            min_unique_ratio=min(distinct)/batch, max_unique_ratio=max(distinct)/batch)
            require(measured == cell["distinctness"]["masks"] == stats["distinctness"]["masks"],
                    "Measured distinctness.masks differs")
        bounds[key] = dict(n=n, batch=batch, contrast=contrast, stratum=cell.get("stratum","corpus"),
                           status=stats["status"], capacity64=capacity,
                           min_unique_formulas=min(distinct), max_unique_formulas=max(distinct),
                           min_clauses=min(clauses), max_clauses=max(clauses),
                           max_width=max(widths), max_domain=max(domains), max_terms=max(costs))
    return bounds


def validate_rules(rules, bounds, result_sha):
    witnesses = []
    for rule in rules:
        require(rule["evidence_sha256"] == result_sha, "Rule cites a different result")
        caps = ("max_clauses", "max_width", "max_domain", "max_terms")
        require(all(type(rule[k]) is int for k in ("n", "batch", "min_clauses", *caps))
                and 0 < rule["min_clauses"] <= rule["max_clauses"] and rule["max_width"] >= 0
                and rule["max_domain"] > 0 and rule["max_terms"] > 0, "Invalid rule limits")
        strategy = rule.get("strategy", "gain")
        require(strategy in ("gain", "capacity64"), "Unknown rule strategy")
        extra = {"min_unique_formulas", "max_unique_formulas"} & rule.keys()
        if strategy == "capacity64":
            require(rule["batch"] == 64 and not extra, "Invalid capacity64 rule")
        if (strategy == "gain" and rule["batch"] > 64) or extra:
            require(len(extra) == 2 and all(type(rule[k]) is int for k in extra)
                    and 1 <= rule["min_unique_formulas"] <= rule["max_unique_formulas"] <= rule["batch"],
                    "Expected explicit inclusive mask diversity range")
        matches = []
        for key, b in bounds.items():
            if ((rule["n"], rule["batch"]) != (b["n"], b["batch"])
                    or rule["min_clauses"] < b["min_clauses"] or any(rule[k] > b[k] for k in caps)):
                continue
            if strategy == "capacity64" and not b["capacity64"]:
                continue
            if strategy == "gain":
                if b["status"] != "GAIN" or b["contrast"] not in ("aggregation","batch","BC"):
                    continue
                if extra and (rule["min_unique_formulas"] < b["min_unique_formulas"]
                              or rule["max_unique_formulas"] > b["max_unique_formulas"]):
                    continue
            matches.append(key)
        require(matches, "No single measured cell supports this strategy and envelope")
        witnesses.append(dict(strategy=strategy, cells=matches))
    return witnesses


def write_new(path, data):
    if path.exists():
        require(path.read_bytes() == data, f"Existing release differs: {path}")
        return
    stream = NamedTemporaryFile(dir=path.parent, delete=False)
    temp = Path(stream.name)
    try:
        with stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        require(temp.read_bytes() == data, f"Temporary write mismatch: {path}")
        temp.rename(path)  # Windows refuses to overwrite an existing file.
    finally:
        temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs")
    parser.add_argument("sha256")
    args = parser.parse_args()
    input_path = staged(args.inputs)
    inputs = json.loads(pinned(input_path, args.sha256))
    sources = inputs["files"]
    require(set(sources) == {p.name for p in TARGETS}, "Expected all nine final payload pins")
    baseline = json.loads(pinned(W / "BASELINE.json", inputs["baseline_sha256"]))
    result_rel = Path(inputs.get("result_path", "RESULT.json"))
    require(not result_rel.anchor and ".." not in result_rel.parts, "Expected mission-relative result path")
    result_path = staged(result_rel)
    result = json.loads(pinned(result_path, inputs["result_sha256"]))
    run_dir = result_path.parent
    frozen = json.loads(pinned(staged(run_dir / "FROZEN.json"), result["plan_sha256"]))
    require(file_sha(staged(run_dir / "TIMINGS.jsonl")) == result["log_sha256"], "Timing log changed")
    frozen_pins = {}
    for name, expected in frozen["pins"].items():
        path = staged(name)
        require(path not in frozen_pins and file_sha(path) == expected, f"Frozen source changed: {name}")
        frozen_pins[path] = expected
    host = "candidate_module" in frozen
    if host:
        candidate = frozen["candidate_module"]
        measured_module = staged(candidate["path"])
        require(W / "corpus/CASES.json" in frozen_pins and result["status"] == "ANALYZED"
                and candidate["sha256"] == frozen_pins.get(measured_module)
                and measured_module != staged(frozen["baseline_module"]["path"]), "Invalid host experiment binding")
        coverage = verify_host_matrix(frozen, result, pinned(staged(run_dir / "TIMINGS.jsonl"), result["log_sha256"]))
    else:
        require(result_path == W / "RESULT.json" and result["status"] == "MEASURED_EXACT", "Missing candidate binding")
        measured_module = staged(frozen["module"])
        coverage = None
    require(measured_module in frozen_pins, "Missing frozen reader pin")
    require(sources["sat_exact.py"]["sha256"] == frozen_pins[measured_module],
            "Production reader differs from the measured candidate")

    manifest_before = baseline["manifest"]["sha256"]
    require(Path(baseline["manifest"]["path"]) == MANIFEST, "Wrong baseline manifest")
    original = json.loads(pinned(MANIFEST, manifest_before))
    require(original["deployment_id"] == "B21-v413-GPU1", "Expected GPU1 baseline")
    manifest = copy.deepcopy(original)
    code = {Path(r["path"]): r for r in manifest["code"]}
    require(len(code) == len(manifest["code"]), "Duplicate baseline code paths")
    before = {Path(r["path"]): r["sha256"] for r in baseline["files"]}
    startup_sha = file_sha(Path(__file__).with_name("iniciar_persistente.py"))
    require(file_sha(B / "ferramentas" / "iniciar_persistente.py") == startup_sha,
            "Installed startup helper differs from the preserved helper")
    policy_path = CUDA / "expanded_policy.json"
    rows = []
    cuda_inputs = {}
    for dest in TARGETS:
        entry = sources[dest.name]
        src = staged(entry["source"])
        raw = pinned(src, entry["sha256"])
        old = before.get(dest)
        if old is None:
            require(dest == policy_path and not os.path.lexists(dest), f"Unbound destination: {dest}")
        else:
            require(file_sha(dest) == old, f"Installed baseline changed: {dest}")
        if dest.suffix == ".py":
            ast.parse(raw, filename=str(src))
        if dest.parent == CUDA and dest.suffix == ".json":
            cuda_inputs[dest.name] = json.loads(raw)
        rows.append(dict(source=str(src), destination=str(dest), before=old,
                         after=entry["sha256"], bytes=len(raw)))
        if dest.is_relative_to(B):
            rel = dest.relative_to(B)
            if rel not in code:
                require(dest == policy_path and old is None, f"Missing baseline code entry: {dest}")
                code[rel] = {"path": rel.as_posix()}
                manifest["code"].append(code[rel])
            else:
                require(code[rel]["sha256"] == old, f"Inconsistent baseline code entry: {dest}")
            code[rel].update(bytes=len(raw), sha256=entry["sha256"])

    config = cuda_inputs["config.json"]
    policy = cuda_inputs["expanded_policy.json"]
    dlls = {p.name: sources[p.name]["sha256"] for p in TARGETS if p.suffix == ".dll"}
    for name, sha in dlls.items():
        measured = measured_module.parent / "sat_cuda" / name
        require(frozen_pins.get(measured) == sha, f"DLL differs from measured build: {name}")
    require(config["mode"] == "auto" and config["origin"] == "v413", "Expected automatic v413 config")
    require(config["calibration"] == {"file": policy_path.name, "sha256": sources[policy_path.name]["sha256"]},
            "Config is not bound to the final policy")
    require(config["dll_sha256"] == policy["dll_sha256"] == dlls and policy["pci"] == config["pci"],
            "Policy/config hardware or DLL pins differ")
    require(isinstance(policy["rules"], list), "Invalid policy rules")
    bounds = measured_envelopes(frozen, result, frozen_pins, host)
    witnesses = validate_rules(policy["rules"], bounds, inputs["result_sha256"])

    manifest["deployment_id"] = "B21-v413-GPU2"
    manifest["extensions"]["sat_exact"].update(
        input="CNF signed integer literals; expanded admission per calibrated runtime",
        operator_request_sha256=file_sha(W / "ORIGINAL.txt"),
        result_sha256=inputs["result_sha256"], calibration_sha256=sources[policy_path.name]["sha256"])
    for section in ("canonical", "contracts", "sources", "sincronizacao"):
        require(manifest[section] == original[section], f"Protected manifest section changed: {section}")
    out = W / "release"
    manifest_bytes = encode(manifest)
    rows.append(dict(source=str(out / MANIFEST.name), destination=str(MANIFEST),
                     before=manifest_before, after=digest(manifest_bytes), bytes=len(manifest_bytes)))
    plans = {
        MANIFEST.name: manifest_bytes,
        "BANCADA_PLAN.json": encode(dict(files=[r for r in rows if Path(r["destination"]).is_relative_to(B)])),
        "APP_PLAN.json": encode(dict(files=[r for r in rows if Path(r["destination"]).is_relative_to(A)])),
        "PLAN.json": encode(dict(files=rows, science_unchanged=True, builds_required=False,
                                 scope="Bancada and app operator backend", original=file_sha(W / "ORIGINAL.txt"),
                                 inputs=dict(path=str(input_path), sha256=args.sha256),
                                 result_path=result_rel.as_posix(), frozen_sha256=result["plan_sha256"],
                                 timings_sha256=result["log_sha256"], measured_module_sha256=frozen_pins[measured_module],
                                 policy_rule_witnesses=witnesses, measured_envelopes=bounds, host_matrix=coverage,
                                 result_sha256=inputs["result_sha256"], baseline_sha256=inputs["baseline_sha256"],
                                 preserved_startup_sha256=startup_sha)),
    }
    for name, data in plans.items():
        path = out / name
        require(path.resolve() == path, f"Redirected release output: {path}")
        if path.exists():
            require(path.read_bytes() == data, f"Reconcile existing release: {path}")
    out.mkdir(exist_ok=True)
    for name, data in plans.items():
        write_new(out / name, data)
    print("Prepared", len(rows), "destinations,", sum(r["before"] != r["after"] for r in rows),
          "changed. PLAN SHA-256", digest(plans["PLAN.json"]))


if __name__ == "__main__":
    main()
