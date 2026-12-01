"""Stage the measured GPU2 reader and its external policy under production/gpu2."""
import argparse
import json
import runpy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prepare_release as release

W = release.W
CAPS = ("n", "batch", "min_clauses", "max_clauses", "max_width", "max_domain", "max_terms")


def policy_rules(bounds, result_sha):
    rules, cells = [], []
    for key, bound in sorted(bounds.items()):
        if bound["contrast"] != "aggregation":
            continue
        if bound["status"] == "IDENTITY_CONTROL" and bound["capacity64"] and bound["batch"] == 64:
            strategy = "capacity64"
        elif bound["status"] == "GAIN" and bound["batch"] > 64:
            strategy = "gain"
        else:
            continue
        rule = {field: bound[field] for field in CAPS}
        rule.update(strategy=strategy, evidence_sha256=result_sha)
        if strategy == "gain":
            rule.update(min_unique_formulas=bound["min_unique_formulas"], max_unique_formulas=bound["max_unique_formulas"])
        rules.append(rule)
        cells.append(dict(rule_index=len(rules)-1, key=key, stratum=bound["stratum"], status=bound["status"]))
    witnesses = release.validate_rules(rules, bounds, result_sha)
    for cell, witness in zip(cells, witnesses, strict=True):
        release.require(cell["key"] in witness["cells"], "Rule is not supported by its own cell")
    return rules, cells


def materialize(payload, output, rules):
    # Publish the directory only after validating the complete staged reader/config.
    with TemporaryDirectory(dir=output.parent) as temporary:
        stage = Path(temporary) / output.name
        (stage / "sat_cuda").mkdir(parents=True)
        for name, raw in payload.items():
            release.write_new(stage / name, raw)
        loaded = runpy.run_path(str(stage / "sat_exact.py"))["_configuration"]()
        release.require(loaded["mode"] == "auto" and loaded["rules"] == sorted(rules,
                        key=lambda r: (r["strategy"] == "capacity64", -r["batch"])), "Reader policy mismatch")
        try:
            stage.rename(output)  # Windows refuses to replace an existing directory.
        except FileExistsError:
            pass
        release.require({p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()} == set(payload),
                        "Unexpected files in existing stage")
        for name, raw in payload.items():
            release.require((output / name).read_bytes() == raw, f"Existing stage differs: {name}")


def generate(freeze_sha, result_sha):
    run = W / "host_test"
    frozen = json.loads(release.pinned(run / "FROZEN.json", freeze_sha))
    result = json.loads(release.pinned(run / "RESULT.json", result_sha))
    release.require(result["status"] == "ANALYZED" and result["plan_sha256"] == freeze_sha, "Result/freeze mismatch")
    log = release.pinned(run / "TIMINGS.jsonl", result["log_sha256"])
    pins = {release.staged(p): sha for p, sha in frozen["pins"].items()}
    release.require(len(pins) == len(frozen["pins"]), "Duplicate source path")
    for path, sha in pins.items():
        release.require(release.file_sha(path) == sha, f"Frozen source changed: {path}")
    for label, folder in (("baseline_module","runtime"), ("candidate_module","optimized")):
        path = W / folder / "sat_exact.py"
        release.require(frozen[label] == dict(path=str(path), sha256=pins[path]), f"Wrong {label}")
    coverage = release.verify_host_matrix(frozen, result, log)
    bounds = release.measured_envelopes(frozen, result, pins, host=True)
    rules, cells = policy_rules(bounds, result_sha)

    candidate = W / "optimized" / "sat_exact.py"
    cuda = candidate.parent / "sat_cuda"
    code = release.pinned(candidate, pins[candidate])
    config = json.loads(release.pinned(cuda / "config.json", pins[cuda / "config.json"]))
    release.require(config["mode"] == "auto" and config["calibration"] is None, "Unexpected source configuration")
    measured = runpy.run_path(str(candidate))
    release.require(measured["PINS"] == config["dll_sha256"] and measured["PCI"] == config["pci"],
                    "Measured reader/config mismatch")
    provenance = dict(result_sha256=result_sha, freeze_sha256=freeze_sha, log_sha256=result["log_sha256"],
                      candidate_sha256=pins[candidate], cells=cells)
    policy = release.encode(dict(schema=1, pci=config["pci"], gpu_uuid=measured["GPU_UUID"].decode("ascii"),
                                 dll_sha256=config["dll_sha256"], provenance=provenance, rules=rules))
    config["calibration"] = dict(file="expanded_policy.json", sha256=release.digest(policy))
    payload = {"sat_exact.py": code, "sat_cuda/config.json": release.encode(config), "sat_cuda/expanded_policy.json": policy}
    for name in ("batch_reader.dll", "frontier_fast.dll"):
        release.require(config["dll_sha256"][name] == pins[cuda / name], f"Wrong measured DLL: {name}")
        payload["sat_cuda/" + name] = release.pinned(cuda / name, pins[cuda / name])
    receipt = dict(status="STAGED", provenance=provenance, coverage=coverage,
                   source_config_sha256=pins[cuda / "config.json"],
                   files={name:release.digest(raw) for name,raw in payload.items()},
                   rules=len(rules), capacity64=sum(rule["strategy"] == "capacity64" for rule in rules))
    payload["POLICY_GENERATION.json"] = release.encode(receipt)
    output = W / "production" / "gpu2"
    materialize(payload, output, rules)
    return output / "POLICY_GENERATION.json"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--freeze-sha256", required=True)
    parser.add_argument("--result-sha256", required=True)
    args = parser.parse_args()
    print(generate(args.freeze_sha256, args.result_sha256))
