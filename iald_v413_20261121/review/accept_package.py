"""Review and accept a submitted v413 package using the v412 ACOM protocol."""
import sys
from pathlib import Path

from audit_sources import B, REVIEW, audit as audit_sources, m

ACTOR = "codex-revisor-independente-package-v413"


def verify_plan(c, identity):
    pkg = c / "package"
    plan = m.read(c / "install_plan.json")
    active = m.R / "iald_nucleo_fixo.json"
    target = m.R / "canonical_releases" / ("v413_" + identity["manifest_sha256"][:16])
    assert not target.exists() and plan["target_name"] == target.name
    assert plan["mutable_pointer"] == str(active) and plan["identity"] == identity
    assert not plan["runtime_updates"] and plan["historical_catalog_retained"] is True
    previous = c / "historical_catalog.json"
    assert previous.read_bytes() == active.read_bytes()
    assert m.read(previous)["selected_science_identity"]["release"] == "v412"
    planned = set()
    for row in plan["files"]:
        src = Path(row["source"]).resolve(strict=True)
        dst = Path(row["destination"]).resolve()
        if src == previous:
            expected = target / previous.name
        elif src == c / "next_catalog.json":
            expected = active
        else:
            expected = target / src.relative_to(pkg)
        assert expected == dst and dst not in planned
        assert src.stat().st_size == row["bytes"] and m.sha(src) == row["sha256"], src
        assert row["baseline"] == (m.sha(active) if dst == active else None)
        planned.add(dst)
    release = m.read(pkg / "release.json")
    required = {target / row["path"] for row in release["artifacts"]}
    required.update([target / "release.json", target / previous.name, active])
    for name in ("haiku55","sonnet"):
        required.update(target / f.relative_to(pkg) for f in (pkg / "native" / name).iterdir() if f.is_file())
    assert required == planned, (required - planned, planned - required)
    catalog = m.read(c / "next_catalog.json")
    assert catalog["selected_science_identity"] == identity
    assert catalog["science_snapshot"]["path"] == str(target / "release.json")
    assert catalog["science_snapshot"]["sha256"] == identity["manifest_sha256"]
    assert catalog["jev_control"]["path"] == str(target / release["jev_file"])
    assert m.sha(pkg / release["jev_file"]) == identity["jev_sha256"] and m.read(pkg / release["jev_file"])["release"] == "v413"
    for row in m.read(m.W / "PRESERVATION_BASELINE.json"):
        assert m.sha(row["path"]) == row["sha256"], row["path"]
    return len(planned)


def accept():
    sub_path = m.W / "PACKAGE_SUBMISSION.json"
    submitted = m.read(sub_path)
    proj = m.project()
    task, = [t for t in proj["projection"]["active"] if t["id"] == "package"]
    assert task["status"] == "review_pending" and task["submitted_by"] and task["submitted_by"] != ACTOR
    assert not proj["projection"]["hold"] and submitted["receipt"]["context_id"] == proj["receipt"]["context_id"]
    assert submitted["task"]["id"] == task["id"] and submitted["task"]["epoch"] == task["epoch"]
    assert submitted["task"]["evidence"] == task["evidence"] and submitted["task"]["submitted_by"] == task["submitted_by"]
    ref = m.read(m.W / "CANDIDATE_REFERENCE.json")
    c = Path(ref["directory"]).resolve()
    public = audit_sources()
    assert public == m.read(REVIEW / "PUBLIC_SOURCE_REVIEW.json") and Path(public["candidate"]) == c
    identity = public["identity"]
    inputs = m.read(c / "REVIEW_INPUTS_R4.json")
    r2_path = B / "ALCANCE_VERIFICADO_R2.json"
    assert inputs["identity"] == identity and m.evidence(r2_path) in inputs["inputs"]
    r2 = m.read(r2_path)
    assert r2["identity"] == identity and r2["public_source_review"] == m.evidence(REVIEW / "PUBLIC_SOURCE_REVIEW.json")
    assert r2["qualifiers"] == public["qualifiers"] and r2["public_git_blobs"] == len(public["public_blob_sha256"])
    assert r2["package_artifacts"] == public["package_artifacts"] and r2["formal_files"] == public["formal_package_files"]
    core = m.read(c / "package/documents/resultado_publicado_integral.json")["core"]
    assert set(r2["records"]) == set(core["guarda_frases_v413"])
    assert r2["phrase_guard"]["value"] == core["guarda_frases_v413"]
    for label, record in r2["records"].items():
        assert record["unit"]["sha256"] == public["complete_records"][label]
        assert all(core[label][k] == value for k,value in record["scope"].items())
    for row in inputs["inputs"] + r2["sources"]:
        assert m.sha(row["path"]) == row["sha256"], row["path"]
    assert ref["commit"] == identity["commit"] and ref["original_order"] == m.evidence(m.W / "ORIGINAL.txt")
    alias = c / "SESSION_REFERENCE.json"
    assert alias.read_bytes() == m.REF.read_bytes()
    admission = m.read(REVIEW / "ADMISSION_REVIEW.json")
    assert admission["identity"] == identity
    for pin in admission["source_receipts"]:
        assert pin == m.evidence(pin["path"])
    receipt = m.read(B / "BUILDER_DELIVERY_R4.json")
    request = m.read(c / "REVIEW_REQUEST.json")
    assert request["identity"] == receipt["identity"] == identity
    assert request["canonical_reference"] == m.evidence(m.REF) and Path(request["reference"]) == alias
    assert request["requirement"] == "package" and request["status"] == "REVIEW_PENDING"
    assert receipt["review_request"] == m.evidence(c / "REVIEW_REQUEST.json")
    assert receipt["generation_calls"] == 0 and receipt["activated"] is False
    assert receipt["counts"] and len(receipt["counts"]) == len(admission["counts"])
    for row in receipt["counts"]:
        assert row["receipt"] == m.evidence(row["receipt"]["path"])
        matched, = [r for r in admission["counts"] if r["request_sha256"] == row["request_sha256"]]
        assert (row["model"],row["phase"],row["tokens"]) == (matched["model"],matched["phase"],matched["input_tokens"])
    for pin in receipt["receipts"] + request["final_pins"] + task["evidence"]:
        assert m.sha(pin["path"]) == pin["sha256"], pin["path"]
    expected_pins = [m.evidence(c / p) for p in ("package/release.json","install_plan.json","next_catalog.json")]
    assert all(pin in task["evidence"] and pin in request["final_pins"] for pin in expected_pins)
    count = verify_plan(c,identity)
    assert count == receipt["files"] and identity == m.read(B / "RECOVERY.json")["identity"]
    notes = dict(status="PASS_WITH_LEGACY_FREE_OPENAI_REFUSAL", reviewer=ACTOR, requirement="package",
                 files=count, identity=identity, submission=m.evidence(sub_path), submitted_evidence=task["evidence"],
                 source_review=m.evidence(REVIEW / "PUBLIC_SOURCE_REVIEW.json"),
                 reviewed_r2=m.evidence(r2_path), preserved_baseline=len(m.read(m.W / "PRESERVATION_BASELINE.json")),
                 admission_review=m.evidence(REVIEW / "ADMISSION_REVIEW.json"), builder=m.evidence(B / "BUILDER_DELIVERY_R4.json"),
                 scope="Aceite do pacote documental e das admissões sintéticas. A rota gratuita OpenAI recusou o pedido nas duas versões. O teste de instalação e eventuais patches de runtime têm critérios próprios.")
    report = REVIEW / "PARECER_PACKAGE.json"
    m.write_new(report, notes)
    pins = request["final_pins"]
    assert all(Path(pin["path"]).resolve().is_relative_to(c) for pin in pins)
    bind = c / "REVIEW_BINDING.json"
    binding = dict(manifest_sha256=identity["manifest_sha256"], reference=str(alias), requirement="package", final_pins=pins)
    # Refresh CAS after the filesystem audit. A changed submission must go through review again.
    proj = m.project()
    current, = [t for t in proj["projection"]["active"] if t["id"] == "package"]
    assert current == task and not proj["projection"]["hold"]
    for pin in task["evidence"] + pins:
        assert pin["sha256"] == m.sha(pin["path"])
    m.write_new(bind,binding)
    evidence = [m.evidence(p) for p in (report,bind)]
    result = m.call(dict(operation="accept", reference=str(m.REF), actor=dict(kind="agent",id=ACTOR),
                         expected_revision=proj["receipt"]["revision"], projection_sha256=proj["projection_sha256"],
                         event_id="v413-package-independent-review-accept", task_id="package", review_evidence=evidence,
                         note=notes["scope"]))
    m.write_new(REVIEW / "PACKAGE_ACCEPT.json",result)
    task, = [t for t in m.project()["projection"]["settled"] if t["id"] == "package"]
    assert task["status"] == "satisfied" and task["reviewed_by"] == ACTOR and task["review_evidence"] == evidence
    print(task["status"], result["receipt"]["revision"], bind)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions must be enabled")
    accept()
