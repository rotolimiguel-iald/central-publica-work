"""Build the staged GPU3 Bancada PLAN.json. No installation, service imports or GPU calls.

Usage: python -B release/prepare_release.py --review review/ENERGY_RESULT_REVIEW.json --review-sha256 SHA
A final independent review must carry status/parecer PASS and result_sha256. A mixed run also needs
its explicit decision approve_generic_candidate=true for these bytes, with qualified_cells naming
exactly the runtime-eligible strata. Board energy is reported separately. Paths are relative to W.
"""
import argparse
from copy import deepcopy
import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
from tempfile import NamedTemporaryFile

W = Path(__file__).resolve().parents[1]
BANCADA = Path("C:/IALD/Bancada_Um")
OLD = "B21-v413-GPU2"
NEW = "B21-v413-GPU3"
UNIT = "F9.TGL_EXECUTOR_RTX5090_V413"
RUNTIME_FLAG = "eligible_for_runtime_review"
HARNESS_R4_REVIEW_SHA256 = "22787f6c23b59cc3720c65bf89d328fd6676c9384d4a0f506829c03f0e25d92a"
HEX = re.compile("[0-9a-f]{64}")
ASSETS = ("sat_cuda/batch_reader.dll", "sat_cuda/frontier_fast.dll",
          "sat_cuda/config.json", "sat_cuda/expanded_policy.json")
DOCS = "bancada/sat_cuda/tgl_executor_v413"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checksum(path):
    if not path.exists():
        return None
    with path.open("rb") as fp:
        return hashlib.file_digest(fp, "sha256").hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2) + "\n").encode("utf-8")


def confined(root, path):
    path = root / path
    rel = path.relative_to(root)
    require(rel.parts and all(p not in (".", "..") and ":" not in p and not p.endswith((".", " "))
                              and not os.path.isreserved(p) for p in rel.parts), f"Unsafe path {path}")
    current = root
    for part in ("", *rel.parts):
        current = current / part
        if os.path.lexists(current):
            st = current.lstat()
            require(not getattr(st, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
                    and not current.is_symlink(), f"Redirected path {current}")
    return path


class Snapshot:
    def __init__(self):
        self.pins = {}

    def record(self, path, actual):
        require(self.pins.setdefault(path, actual) == actual, f"Concurrent change: {path}")
        return actual

    def data(self, path):
        raw = path.read_bytes()
        self.record(path, digest(raw))
        return raw

    def json(self, path):
        return json.loads(self.data(path))

    def expect(self, path, expected):
        require(isinstance(expected, str) and HEX.fullmatch(expected), f"Invalid SHA-256: {path}")
        require(self.record(path, checksum(path)) == expected, f"Pin mismatch: {path}")

    def absent(self, path):
        require(not os.path.lexists(path), f"New destination already exists: {path}")
        self.record(path, None)

    def recheck(self):
        for path, before in self.pins.items():
            require(checksum(path) == before, f"Input changed before PLAN: {path}")


def qualified(result, freeze, review):
    cells = result["cells"]
    schedule = [row["key"] for row in freeze["cells"]]
    require(schedule and len(schedule) == len(set(schedule)) and set(cells) == set(schedule),
            "Result does not cover the frozen cells exactly")
    rule = freeze["criterion"]
    thresholds = (rule["speedup_max_latency_ci95_ratio"], rule["max_latency_p95_ratio"],
                  rule["cold_max_latency_ci95_ratio"])
    require(thresholds == (.95, 1.05, 1.05), "Unexpected R4 runtime thresholds")
    winners = []
    for key in schedule:
        cell = cells[key]
        require(type(cell.get(RUNTIME_FLAG)) is bool, f"Missing boolean {RUNTIME_FLAG}: {key}")
        upper = []
        for interval in (cell["latency_ratio_ci95"], cell["cold_control"]["ratio_ci95"]):
            require(isinstance(interval, list) and len(interval) == 2 and
                    all(type(x) in (int, float) and math.isfinite(x) for x in interval)
                    and 0 < interval[0] <= interval[1], f"Invalid runtime confidence interval: {key}")
            upper.append(interval[1])
        p95 = cell["p95_request_ratio"]
        foreign = cell["process_visibility"]["windows_with_foreign_activity"]
        require(type(p95) in (int, float) and math.isfinite(p95) and p95 > 0
                and type(foreign) is int and foreign >= 0, f"Invalid runtime controls: {key}")
        warm_pass = upper[0] <= thresholds[0] and p95 <= thresholds[1]
        cold_pass = upper[1] <= thresholds[2]
        eligible = warm_pass and cold_pass and foreign == 0
        require(cell["robust_latency_gain_at_least_5pct"] is warm_pass
                and cell["cold_nonregression"] is cold_pass and cell[RUNTIME_FLAG] is eligible,
                f"Runtime flag contradicts measured controls: {key}")
        if eligible:
            winners.append(key)
    require(winners, "No stratum qualifies for runtime review")
    require(review.get("approve_generic_candidate", True) is True, "Independent review vetoed release")
    if len(winners) != len(cells):
        require(review.get("approve_generic_candidate") is True and
                sorted(review.get("qualified_cells", [])) == sorted(winners),
                "Mixed result requires explicit independent disposition of the generic candidate")
    return sorted(winners)


def check_oracle_receipts(raw, freeze, freeze_hash):
    """Check the completed arms against the oracle digests fixed before the run.

    The pinned worker checks each returned K and j before emitting its arm receipt.
    """
    events = (json.loads(line) for line in raw.splitlines())

    def take(kind):
        row = next(events, None)
        require(isinstance(row, dict) and row.get("kind") == kind, f"Missing or unexpected event: {kind}")
        return row

    require(take("start")["freeze"] == freeze_hash, "Wrong initial freeze")
    positions = 0
    for ci, cell in enumerate(freeze["cells"]):
        require(len(cell["pairs"]) == freeze["criterion"]["pairs"], "Incomplete frozen pairs")
        repeats = 3
        for i, pair in enumerate([cell["pilot"], *cell["pairs"]], -1):
            require(pair["order"] in ("AB", "BA") and all(HEX.fullmatch(pair[k]) for k in ("input", "oracle")),
                    "Invalid paired input or oracle pin")
            for arm in pair["order"]:
                row = take("arm")
                r = row["result"]
                require((row["cell"], row["pair"], row["arm"], r["arm"]) == (ci, i, arm, arm)
                        and (r["input"], r["oracle"]) == (pair["input"], pair["oracle"])
                        and r["repeats"] == repeats and len(r["request_ns"]) == repeats
                        and r["formulas"] == 1024 * repeats, f"Missing oracle coverage: {cell['key']}/{i}/{arm}")
                if i >= 0:
                    positions += r["formulas"]
            if i == -1:
                sized = take("repetitions")
                repeats = sized["repeats"]
                require(sized["cell"] == ci and type(repeats) is int and repeats > 0, "Invalid paired work")
    require(take("finish")["freeze"] == freeze_hash and next(events, None) is None, "Unfinished or trailing run")
    return positions


def create_new(path, raw):
    """Publish verified bytes without replacing another publisher's file. Identical retry is harmless."""
    if path.exists():
        require(path.read_bytes() == raw, f"Different immutable file already exists: {path}")
        return
    with NamedTemporaryFile(dir=path.parent, delete=False) as fp:
        temp = Path(fp.name)
        try:
            fp.write(raw)
            fp.flush()
            os.fsync(fp.fileno())
        except BaseException:
            fp.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        require(temp.read_bytes() == raw, "Short staged write")
        try:
            os.link(temp, path)
        except FileExistsError:
            require(path.read_bytes() == raw, f"Concurrent publication: {path}")
    finally:
        temp.unlink(missing_ok=True)


def prepare(work, root, review_name, review_hash):
    release = confined(work, "release")
    snap = Snapshot()
    review_path = confined(work / "review", work / review_name)
    require(HEX.fullmatch(review_hash) is not None, "Expected SHA-256 of independent final energy review")
    snap.expect(review_path, review_hash)
    review = snap.json(review_path)
    judgement = review.get("status", review.get("parecer"))
    require(isinstance(judgement, str) and (judgement == "PASS" or judgement.startswith("PASS_")),
            "Independent energy review must PASS")
    energy = work / "energy"
    result_path = energy / "RESULT.json"
    snap.expect(result_path, review["result_sha256"])
    result = snap.json(result_path)
    freeze_path = energy / "FROZEN.json"
    protocol_review_path = work / "review/ENERGY_HARNESS_REVIEW_R4.json"
    snap.expect(protocol_review_path, HARNESS_R4_REVIEW_SHA256)
    protocol_review = snap.json(protocol_review_path)
    freeze_sha = protocol_review["sha256_freeze_especificado"]
    require(result["freeze"] == freeze_sha, "RESULT must reference the reviewed R4 freeze")
    snap.expect(freeze_path, freeze_sha)
    snap.expect(energy / "TIMINGS.jsonl", result["raw"])
    freeze = snap.json(freeze_path)
    require(freeze["criterion"] == protocol_review["criterio_R4"], "Criterion differs from the reviewed R4 freeze")
    require(freeze["schema"] == result["schema"] == 1, "Unsupported energy schema")
    winners = qualified(result, freeze, review)
    exact_positions = check_oracle_receipts(snap.data(energy/"TIMINGS.jsonl"), freeze, result["freeze"])
    previous = work.parent / "bancada_gpu_expand_v413_20261121"
    frozen = {Path(k): v for k,v in freeze["pins"].items()}
    for path, sha in frozen.items():
        base = work if path.is_relative_to(work) else previous
        snap.expect(confined(base, path), sha)
    candidate = work / "candidate"
    for path in [candidate / name for name in ("sat_exact.py", "um_bancada.py", *ASSETS)] + [
            energy / "analysis.py", energy / "paired.py", energy / "NVML_CAPABILITIES.json", work / "BASELINE.json",
            candidate / "CANDIDATE_R1.json", work / "math/BINDING.json"]:
        require(path in frozen, f"Missing frozen pin: {path}")

    baseline = snap.json(work / "BASELINE.json")
    baseline_pins = {}
    for entry in baseline["files"]:
        path = Path(entry["path"])
        if path.is_relative_to(root):
            sha = entry["sha256"]
            require(baseline_pins.setdefault(path, sha) == sha, "Conflicting baseline entries")
            snap.expect(confined(root, path), sha)
    for rel in ASSETS:
        require(frozen[candidate/rel] == baseline_pins[root/"bancada"/rel], f"Unmeasured native change: {rel}")
    manifest_path = confined(root, "canonical_contracts.json")
    manifest = snap.json(manifest_path)
    require(baseline["deployment_id"] == manifest["deployment_id"] == OLD and
            baseline["canonical"] == manifest["canonical"] and manifest["canonical"]["version"] == "v413",
            "Expected canonical GPU2 baseline")
    before_manifest = baseline_pins[manifest_path]
    math_review_path = work/"review/MATH_DEPLOY_R2_REVIEW.json"
    math_review = snap.json(math_review_path)
    require(math_review["parecer"] == "PASS_VINCULO_MATEMATICO_E_DELTA_INSTALADOR_R2"
            and math_review["unidade"] == UNIT, "Missing independent math/installer approval")
    for name, field in [("deploy_bancada.py", "deploy_sha256"), ("iniciar_persistente.py", "startup_sha256")]:
        snap.expect(work/"install"/name, math_review["instalador"][field])
    snap.expect(root/"ferramentas/iniciar_persistente.py", math_review["instalador"]["startup_sha256"])
    binding_path = work/"math/BINDING.json"
    reading = work/"math/LEITURA.md"
    snap.expect(binding_path, math_review["binding_sha256"])
    binding_raw = snap.data(binding_path)
    binding = json.loads(binding_raw)
    require(binding["unit"] == UNIT and binding["lean"]["program_sha256"] == manifest["canonical"]["script"]["sha256"],
            "Math binding does not match canonical program")
    snap.expect(reading, binding["source_sha256"][reading.as_posix()])

    # Keep all cell outcomes and units as produced by the reviewed analysis.
    meter_path = energy/"NVML_CAPABILITIES.json"
    device = snap.json(meter_path)["device"]
    board = {key:device[key] for key in ("model", "pci", "uuid", "driver", "configured_limit_mw", "enforced_limit_mw")}
    require(board["configured_limit_mw"] == board["enforced_limit_mw"] == freeze["guards"]["fixed_limit_mw"],
            "Captured power limit differs from the frozen trial")
    summary = dict(schema=1, deployment=NEW, result_sha256=snap.pins[result_path],
                   review_sha256=review_hash, freeze_sha256=result["freeze"], raw_sha256=result["raw"],
                   qualified_cells=winners, cells=result["cells"], scope=result["scope"],
                   qualification_basis=RUNTIME_FLAG, measured_warm_oracle_positions_both_arms=exact_positions,
                   board_energy=dict(scope="Gross board energy in the measured warm windows at the captured limit",
                                     exclusive_process_attribution=False,
                                     measured_cells=sorted(k for k,c in result["cells"].items() if c.get("energy_ci95") is not None)),
                   criterion=freeze["criterion"], guards=freeze["guards"], measured_device=board, meter_sha256=snap.pins[meter_path],
                   min_window_s=freeze["min_window_s"], target_window_s=freeze["target_window_s"],
                   max_mark_overhead_ns=freeze["max_mark_overhead_ns"])
    payload = {"um_bancada.py": snap.data(candidate/"um_bancada.py"),
               "bancada/sat_exact.py": snap.data(candidate/"sat_exact.py"),
               DOCS+"/BINDING.json": binding_raw, DOCS+"/LEITURA.md": snap.data(reading),
               DOCS+"/ENERGY_SUMMARY.json": encode(summary)}
    next_manifest = deepcopy(manifest)
    code = {Path(e["path"]): e for e in next_manifest["code"]}
    require(len(code) == len(next_manifest["code"]), "Duplicate baseline code names")
    for rel, raw in payload.items():
        dest = confined(root, rel)
        if rel.startswith(DOCS+"/"):
            require(Path(rel) not in code and dest not in baseline_pins, f"Unexpected existing evidence entry {rel}")
            snap.absent(dest)
            entry = {"path": rel}
            next_manifest["code"].append(entry)
        else:
            entry = code[Path(rel)]
            require(entry["sha256"] == baseline_pins[dest], f"Old manifest code pin mismatch: {rel}")
        entry.update(sha256=digest(raw), bytes=len(raw))
    extension = dict(previous_deployment=OLD, previous_manifest_sha256=before_manifest,
                     runtime={"qualification_basis":RUNTIME_FLAG, "qualified_cells":winners},
                     binding={"path":DOCS+"/BINDING.json", "sha256":digest(binding_raw)},
                     reading={"path":DOCS+"/LEITURA.md", "sha256":snap.pins[reading]},
                     energy={"path":DOCS+"/ENERGY_SUMMARY.json", "sha256":digest(payload[DOCS+"/ENERGY_SUMMARY.json"]),
                             "result_sha256":summary["result_sha256"], "scope":summary["scope"],
                             "board_energy":summary["board_energy"], "guards":summary["guards"], "measured_device":board})
    require("tgl_executor_gpu3" not in next_manifest["extensions"], "GPU3 extension already present")
    next_manifest["extensions"]["tgl_executor_gpu3"] = extension
    next_manifest["deployment_id"] = NEW
    payload["canonical_contracts.json"] = encode(next_manifest)
    rows = []
    objects = {}
    for rel, raw in payload.items():
        sha = digest(raw)
        dest = confined(root, rel)
        obj = confined(release, Path("objects")/(sha+"_"+dest.name))
        objects[obj] = raw
        rows.append(dict(source=str(obj), destination=str(dest), before=snap.pins[dest], after=sha, bytes=len(raw)))
    plan = dict(files=rows, deployment_id=NEW, scope="Bancada only", previous_manifest_sha256=before_manifest,
                evidence={str(p.relative_to(work)):snap.pins[p] for p in
                          (work/"BASELINE.json", result_path, freeze_path, protocol_review_path, energy/"TIMINGS.jsonl", review_path,
                           math_review_path, binding_path, reading, candidate/"sat_exact.py", candidate/"um_bancada.py",
                           work/"install/deploy_bancada.py", work/"install/iniciar_persistente.py")},
                qualification_basis=RUNTIME_FLAG, qualified_cells=winners)
    plan_path = confined(release, "PLAN.json")
    serialized = encode(plan)
    if plan_path.exists():
        require(plan_path.read_bytes() == serialized, "A different release plan already exists")
    snap.recheck()
    confined(release, "objects").mkdir(exist_ok=True)
    for obj, raw in objects.items():
        create_new(obj, raw)
    snap.recheck()
    for row in rows:
        require(checksum(Path(row["source"])) == row["after"], "Staged payload drift")
    create_new(plan_path, serialized)
    return plan_path, digest(serialized)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review", required=True, help="Final independent energy review JSON under W/review/")
    parser.add_argument("--review-sha256", required=True)
    args = parser.parse_args()
    path, sha = prepare(W, BANCADA, args.review, args.review_sha256)
    print(f"{path}  {sha}")
