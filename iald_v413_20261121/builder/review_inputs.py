"""Bind the measured source scope and the review inputs for the v413 package."""
import json
import sys
from pathlib import Path

from build import TOOLS, WORK, cfg, digest, dump, evidence, immutable, out, package, pedido, read

session = WORK.parent
review_dir = session / "review"


def measure_scope():
    sys.path.insert(0, str(review_dir))
    from audit_sources import audit

    measured = audit()  # Read-only function, without the reviewer's receipt writer.
    previous = read(review_dir / "PUBLIC_SOURCE_REVIEW.json")
    assert measured == previous
    vault = Path(read(out / "candidate.json")["vault"])
    custody = read(vault / "CUSTODY_MANIFEST.json")
    for item in custody["artifacts"]:
        path = (vault / item["file"]).resolve(strict=True)
        assert path.is_relative_to(vault) and evidence(path)["sha256"] == item["sha256"], path
    result = vault / "um_absoluto.json"
    prior = vault.parent / "um_unificado_v412" / result.name
    sealed = read(result)["core"]
    old = read(prior)["core"]
    stages = read(WORK / "NOVIDADES.json")["records"]
    source = pedido.parent.parent
    delta = source / "medicao_v413_contra_v412.json"
    scope_file = source / "textos_blocos_novos.json"
    scopes = read(scope_file)
    guard = "guarda_frases_v413"
    assert set(sealed) - set(old) == set(stages) | {guard}
    assert set(stages) == set(scopes) == set(sealed[guard]) == set(read(delta)["blocos_novos_desde_v412"]["nomes"])
    assert not set(old) - set(sealed)
    units = {u["id"]: u for u in read(package / "units.json")}
    guard_unit, = [u for u in units.values() if u.get("label") == guard]
    assert json.loads(guard_unit["text"])["core"][guard] == sealed[guard]
    confirmed = {}
    for key, info in stages.items():
        unit = units[info["unit_id"]]
        assert digest(unit["text"].encode()) == info["sha256"] == measured["complete_records"][key]
        assert json.loads(unit["text"])["core"][key] == sealed[key]
        for field, row in scopes[key].items():
            assert row["valor"] == sealed[key][field], (key, field)
        confirmed[key] = {"unit":info, "scope":{field:row["valor"] for field,row in scopes[key].items()}}
    originals = []
    for name in ("ALCANCE_VERIFICADO.json", "check_inputs.py"):
        path = WORK / name
        raw = path.read_bytes()
        originals.append({"path":str(path),"bytes_read":len(raw),"nul_bytes_read":raw.count(bytes(1)),"observed_sha256":digest(raw)})
    paths = [result, prior, delta, scope_file, vault / "CUSTODY_MANIFEST.json", pedido, package / "release.json", out / "source/source_manifest.json"]
    receipt = {"identity":measured["identity"],"status":"VERIFICADO_PELO_CONSTRUTOR","sources":[evidence(p) for p in paths],
               "existing_files_read_on_host":originals,"custody_files_checked":len(custody["artifacts"]),
               "source_artifact_paths":measured["source_artifact_paths"],"package_artifacts":measured["package_artifacts"],
               "public_git_blobs":len(measured["public_blob_sha256"]),"formal_files":measured["formal_package_files"],
               "records":confirmed,"phrase_guard":{"key":guard,"unit":guard_unit["id"],"sha256":guard_unit["sha256"],"value":sealed[guard]},
               "qualifiers":measured["qualifiers"],"public_source_review":evidence(review_dir / "PUBLIC_SOURCE_REVIEW.json")}
    path = WORK / "ALCANCE_VERIFICADO_R2.json"
    immutable(path, dump(receipt))
    assert read(path) == receipt
    return path


def review_inputs(candidate_files):
    scope_path = measure_scope()
    reference = read(session / "CANDIDATE_REFERENCE.json")
    assert Path(reference["directory"]).resolve() == out.resolve()
    assert all(reference[k] == evidence(Path(reference[k]["path"])) for k in ("manifest","session_reference","candidate_session_reference","original_order"))
    assert (session / "SESSION_REFERENCE.json").read_bytes() == (out / "SESSION_REFERENCE.json").read_bytes()
    assert (package / "jev.json").read_bytes() == (package / "jev_control_v413.json").read_bytes()
    pins = set(candidate_files)
    pins.update([scope_path, out / "historical_catalog.json", session / "CANDIDATE_REFERENCE.json", session / "SESSION_REFERENCE.json",
                 session / "ORIGINAL.txt", session / "PRESERVATION_BASELINE.json", session / "UNIT.json", session / "verify_candidate.py",
                 review_dir / "audit_sources.py", review_dir / "audit_admission.py", review_dir / "PUBLIC_SOURCE_REVIEW.json",
                 session / "mission.py", TOOLS / "config.json", TOOLS / "continuous_update_plan.py", TOOLS / "continuous_source_prepare.py"])
    for name in ("build.py","preflight.py","finish.py","review_inputs.py","openai_admission.py","PUBLIC_REMOTE.txt",
                 "NOVIDADES.json","QUALIFIERS.json","SOURCE_VERIFICATION.json","NATIVE_ADMISSION.json","SHARED_ADMISSION.json",
                 "OPENAI_ADMISSION.json","COUNT_NECESSITY.json","RECOVERY.json"):
        pins.add(WORK / name)
    for key in ("prepare", "count"):
        tool = cfg["tools"][key]
        path = Path(tool["path"])
        assert evidence(path)["sha256"] == tool["sha256"]
        pins.add(path)
    for folder in (package / "native",review_dir / "COUNT_REPLAY_R1"):
        pins.update(path for path in folder.rglob("*") if path.is_file())
    sources = read(WORK / "SOURCE_VERIFICATION.json")
    for row in [*read(scope_path)["sources"], *read(review_dir / "PUBLIC_SOURCE_REVIEW.json")["custody_receipts"],
                *read(WORK / "QUALIFIERS.json")["references"],*[sources[k] for k in ("descriptor","custody","pedido","original_candidate","baseline")],
                read(WORK / "OPENAI_ADMISSION.json")["source"]]:
        path = Path(row["path"])
        assert evidence(path)["sha256"] == row["sha256"], path
        pins.add(path)
    index = {"identity":read(scope_path)["identity"],"candidate":str(out),"inputs":[evidence(path) for path in sorted(pins)],
             "package_inventory":evidence(package / "release.json"),"source_inventory":evidence(out / "source/source_manifest.json"),
             "install_inventory":evidence(out / "install_plan.json")}
    index_path = out / "REVIEW_INPUTS_R4.json"
    immutable(index_path,dump(index))
    assert read(index_path) == index
    return index_path
