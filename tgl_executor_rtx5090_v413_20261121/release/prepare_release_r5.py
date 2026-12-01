"""Stage a Bancada-only GPU3 plan after a reviewed R5 freeze and final result review."""
import argparse
from copy import deepcopy
import json
from pathlib import Path

from prepare_release import (ASSETS, BANCADA, DOCS, HARNESS_R4_REVIEW_SHA256, HEX, NEW, OLD,
                             RUNTIME_FLAG, UNIT, W, Snapshot, checksum, confined, create_new,
                             digest, encode, require)
from r5_gate import CELLS, check_receipts, eligible, validate_design


EXPERIMENT = "R5_SHARED_DESKTOP_H8"
R5_PROTOCOL_SHA = "96fc9e7c440da5a5fbdf28a5fa3882ab281fd0bdbc59033c04ae201db6a71629"
R4_OBSERVATION_SHA = "2813d527229503e5a5b95cda599b5d664aeca5bc38147a85909ef2b35892e172"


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
    trial = work / "energy_control"
    result_path = trial / "RESULT.json"
    freeze_path = trial / "FROZEN.json"
    raw_path = trial / "TIMINGS.jsonl"
    draft_path = trial / "CPU_REVIEW_INPUT_R5.json"
    protocol_path = work / "review/ENERGY_CONTROL_HARNESS_REVIEW_R5.json"
    snap.expect(protocol_path, R5_PROTOCOL_SHA)
    protocol = snap.json(protocol_path)
    require(protocol["status"] == "PASS_CPU_R5_PARA_FREEZE" and protocol["unidade"] == UNIT,
            "Missing R5 design approval")
    freeze_sha = protocol["sha256_freeze_especificado"]
    snap.expect(draft_path, protocol["cpu_autor_sha256"])
    r4_review_path = work / "review/ENERGY_HARNESS_REVIEW_R4.json"
    snap.expect(r4_review_path, HARNESS_R4_REVIEW_SHA256)
    r4_sha = snap.json(r4_review_path)["sha256_freeze_especificado"]
    r4_observation = energy / "CONCURRENT_GUI_OBSERVATION.json"
    snap.expect(r4_observation, R4_OBSERVATION_SHA)
    predecessor = dict(experiment="R4", status="NOT_APPROVED_FOR_ACTIVATION", freeze_sha256=r4_sha,
                       observation_path="energy/CONCURRENT_GUI_OBSERVATION.json", observation_sha256=R4_OBSERVATION_SHA)
    snap.expect(energy / "FROZEN_R4.json", r4_sha)
    snap.expect(result_path, review["result_sha256"])
    snap.expect(freeze_path, freeze_sha)
    freeze = snap.json(freeze_path)
    result = snap.json(result_path)
    require(freeze["r4_freeze_sha256"] == protocol["r4_freeze_sha256"] == r4_sha
            and freeze["criterion"] == protocol["criterio"] and result["schema"] == 5 and
            result["freeze"] == freeze_sha, "Wrong R5 result or R4 predecessor")
    require(snap.json(draft_path)["design_sha256"] == freeze_sha, "R5 CPU draft differs from approved freeze")
    validate_design(freeze)
    snap.expect(raw_path, result["raw"])
    cells = result["cells"]
    require(set(cells) == CELLS, "R5 result must cover both cells")
    exact_positions = check_receipts(snap.data(raw_path), freeze, freeze_sha, cells)
    winners = sorted(key for key in cells if eligible(cells[key]))
    require(set(winners) == CELLS, "Generic candidate also affects an unqualified R5 cell")
    require(judgement != "PASS_REPLAY_ONLY" and review.get("approve_generic_candidate") is True,
            "Independent review must explicitly approve the generic candidate")
    reviewed_cells = review.get("qualified_cells")
    require(isinstance(reviewed_cells, list) and all(isinstance(key, str) for key in reviewed_cells)
            and sorted(reviewed_cells) == winners, "Independent review must name exactly both qualified R5 cells")
    previous = work.parent / "bancada_gpu_expand_v413_20261121"
    frozen = {Path(k): v for k,v in freeze["pins"].items()}
    for path, sha in frozen.items():
        base = work if path.is_relative_to(work) else previous
        snap.expect(confined(base, path), sha)
    candidate = work / "candidate"
    for path in [candidate / name for name in ("sat_exact.py", "um_bancada.py", *ASSETS)] + [
            trial / "triples.py", trial / "METODO_PROPOSTO.md", trial / "DESIGN_DECISION.json",
            energy / "FROZEN_R4.json", energy / "analysis.py", energy / "paired.py", energy / "NVML_CAPABILITIES.json", work / "BASELINE.json",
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
    summary = dict(schema=5, experiment=EXPERIMENT, previous_trial=predecessor, deployment=NEW,
                   result_path="energy_control/RESULT.json", result_sha256=snap.pins[result_path],
                   review_sha256=review_hash, freeze_sha256=freeze_sha, r4_freeze_sha256=r4_sha,
                   raw_sha256=snap.pins[raw_path], raw_evidence="energy_control/TIMINGS.jsonl",
                   qualified_cells=winners, cells=cells, scope=freeze["timing_unit"],
                   horizon=8, complete_triples_per_cell=20, criterion=freeze["criterion"],
                   measured_warm_oracle_positions_all_three_arms=exact_positions,
                   board_energy=dict(scope=freeze["energy_unit"], exclusive_process_attribution=False,
                                     measured_cells=winners, min_window_s=freeze["warm_energy_window_min_s"]),
                   guards=freeze["guards"], measured_device=board, meter_sha256=snap.pins[meter_path])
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
    extension = dict(experiment=EXPERIMENT, previous_trial=predecessor,
                     previous_deployment=OLD, previous_manifest_sha256=before_manifest,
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
    plan = dict(files=rows, experiment=EXPERIMENT, previous_trial=predecessor,
                deployment_id=NEW, scope="Bancada only", previous_manifest_sha256=before_manifest,
                evidence={str(p.relative_to(work)):snap.pins[p] for p in
                          (work/"BASELINE.json", result_path, freeze_path, protocol_path, r4_review_path,
                           energy/"FROZEN_R4.json", r4_observation, draft_path, raw_path,
                           trial/"DESIGN_DECISION.json", trial/"METODO_PROPOSTO.md", review_path,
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
