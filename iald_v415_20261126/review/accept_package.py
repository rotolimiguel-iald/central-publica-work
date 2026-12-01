"""Aceite do requisito package na missão v415 após auditoria independente."""
from pathlib import Path
import sys
from audit_package_sources import audit as sources, candidate, B
from audit_custody import ACTOR, REVIEW, VAULT, m, require

def verify_plan(c, identity):
    pkg = c / "package"
    plan = m.read(c / "install_plan.json")
    active = m.R / "iald_nucleo_fixo.json"
    target = m.R / "canonical_releases" / ("v415_" + identity["manifest_sha256"][:16])
    assert not target.exists() and plan["target_name"] == target.name
    assert plan["mutable_pointer"] == str(active) and plan["identity"] == identity
    assert not plan["runtime_updates"] and plan["historical_catalog_retained"] is True
    previous = c / "historical_catalog.json"
    assert previous.read_bytes() == active.read_bytes()
    assert m.read(previous)["selected_science_identity"]["release"] == "v413"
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
    assert m.sha(pkg / release["jev_file"]) == identity["jev_sha256"] and m.read(pkg / release["jev_file"])["release"] == "v415"
    for row in m.read(m.W / "PRESERVATION_BASELINE.json"):
        assert m.sha(row["path"]) == row["sha256"], row["path"]
    return len(planned)

def pending():
    p = m.project()
    task, = [t for t in p["projection"]["active"] if t["id"] == "package"]
    require(task["status"] == "review_pending" and task.get("submitted_by") and
            task["submitted_by"] != ACTOR and not p["projection"]["hold"], "Submissão vigente")
    return p, task


def check_pins(rows):
    for row in rows:
        require(row["sha256"] == m.sha(row["path"]), row["path"])


def accept():
    p, task = pending()
    subfile = m.W / "PACKAGE_SUBMISSION.json"
    sub = m.read(subfile)
    require(sub["receipt"]["context_id"] == p["receipt"]["context_id"], "Contexto da submissão")
    for k in ("id","epoch","submitted_by","evidence"):
        require(sub["task"][k] == task[k], k)
    c = candidate()
    ref = m.read(m.W / "CANDIDATE_REFERENCE.json")
    alias = c / "SESSION_REFERENCE.json"
    req = m.read(c / "REVIEW_REQUEST.json")
    pins = req["final_pins"]
    require(Path(ref["directory"]).resolve() == Path(req["candidate"]).resolve() == c and
            req["requirement"] == "package" and req["status"] == "REVIEW_PENDING", "Origem do pedido")
    require(ref["original_order"] == m.evidence(m.W / "ORIGINAL.txt") and
            ref["session_reference"] == req["canonical_reference"] == m.evidence(m.REF) and
            alias.read_bytes() == m.REF.read_bytes() and Path(req["reference"]) == alias, "Referência ACOM")
    require(all(Path(r["path"]).resolve().is_relative_to(c) for r in pins), "Limite dos pinos finais")
    check_pins(task["evidence"] + pins)
    expected = {c / n for n in ("package/release.json","install_plan.json","next_catalog.json","expected_active.json",
                                "SESSION_REFERENCE.json","source/source_manifest.json","candidate.json")}
    require(expected <= {Path(r["path"]).resolve() for r in pins}, "Pinos mínimos")
    require(all(r in task["evidence"] for r in pins), "Submissão incompleta")
    public = m.read(REVIEW / "PUBLIC_SOURCE_REVIEW.json")
    require(sources() == public, "Mudança desde a revisão das fontes")
    identity = public["identity"]
    require(req["identity"] == identity and ref["manifest"] == m.evidence(c / "package/release.json"), "Manifesto")
    reports = [REVIEW / n for n in ("CUSTODY_AND_ERRATA.json","PUBLIC_SOURCE_REVIEW.json",
                                     "ADMISSION_REVIEW.json","ACTIVATION_AND_RUNTIME_REVIEW.json")]
    admission = m.read(reports[2])
    require(admission["identity"] == identity and ref["commit"] == identity["commit"], "Admissões")
    check_pins(admission["source_receipts"])
    activation = m.read(reports[3])
    check_pins([activation[k] for k in ("wrapper","updater","maintenance","adapter","runtime_guard","r2_pins")])
    facts = m.read(m.W / "CUSTODIA_CONFERIDA.json")
    custody = m.read(reports[0])
    require(facts["manifest"] == custody["custody_manifest"] and facts["ok"] == facts["total"] ==
            len(facts["files"]) == len(custody["custody_artifacts"]), "Custódia")
    for row in facts["files"]:
        require(row["sha256"] == custody["custody_artifacts"][Path(row["path"]).relative_to(VAULT).as_posix()], row["path"])
    check_pins(facts["files"] + [facts["manifest"]])
    files = verify_plan(c, identity)
    require(m.read(m.W / "CANDIDATE_VALIDATION.json")["identity"] == identity, "Validação do candidato")
    review_inputs = m.read(c / "REVIEW_INPUTS_R4.json")
    require(review_inputs["identity"] == identity, "Identidade dos insumos")
    check_pins(review_inputs["candidate_files"] + review_inputs["builder_inputs"] + [review_inputs["coordination"]])
    require(review_inputs["coordination"] == m.evidence(m.W / "CANDIDATE_REFERENCE.json") and
            all(r in pins for r in review_inputs["candidate_files"]), "Vínculo do índice aos pinos finais")
    delivery = m.read(B / "BUILDER_DELIVERY_R4.json")
    require(delivery["identity"] == identity and delivery["review_request"] == m.evidence(c / "REVIEW_REQUEST.json")
            and delivery["files"] == files and delivery["activated"] is False and delivery["generation_calls"] == 0,
            "Entrega do builder")
    for row in delivery["counts"]:
        match, = [r for r in admission["counts"] if r["request_sha256"] == row["request_sha256"]]
        require((row["model"],row["phase"],row["tokens"]) ==
                (match["model"],match["phase"],match["input_tokens"]), "Contagem")
        check_pins([row["receipt"]])
    require(len(delivery["counts"]) == len({r["request_sha256"] for r in delivery["counts"]}) == 4, "Quatro pedidos COUNT")
    check_pins(delivery["receipts"])
    scope = ("Aceite do pacote documental v415. Admissão aferida no turno sintético por perfil. "
             "Nativa v4 com margem restrita. OpenAI gratuito recusado nas duas versões. "
             "R2 PUB011 com a guarda instalada da v413 recusa v415. "
             "A instalação e o uso autenticado têm verificações próprias.")
    report = REVIEW / "PARECER_PACKAGE.json"
    m.write_new(report,dict(status="PASS_WITH_ROUTE_LIMITS",scope=scope,reviewer=ACTOR,identity=identity,
              files=files,source_reports=[m.evidence(f) for f in reports],submission=m.evidence(subfile),
              checked_inputs=m.evidence(c / "REVIEW_INPUTS_R4.json"),builder=m.evidence(B / "BUILDER_DELIVERY_R4.json"),
              submitted_evidence=task["evidence"]))
    p, current = pending()
    require(current == task, "Submissão alterada")
    check_pins(current["evidence"] + pins)
    binding = c / "REVIEW_BINDING.json"
    m.write_new(binding,dict(manifest_sha256=identity["manifest_sha256"],reference=str(alias),
                            requirement="package",final_pins=pins))
    evidence = [m.evidence(f) for f in (report,binding)]
    receipt = m.call(dict(operation="accept",reference=str(m.REF),actor=dict(kind="agent",id=ACTOR),
                          expected_revision=p["receipt"]["revision"],projection_sha256=p["projection_sha256"],
                          event_id="v415-package-independent-review-accept",task_id="package",
                          review_evidence=evidence,note=scope))
    m.write_new(REVIEW / "PACKAGE_ACCEPT.json",receipt)
    settled, = [t for t in m.project()["projection"]["settled"] if t["id"] == "package"]
    require(settled["status"] == "satisfied" and settled["reviewed_by"] == ACTOR
            and settled["review_evidence"] == evidence, "Aceite não observado")
    updater = m.R / "canonical_releases/v410_608b7108977e/continuous_update"
    sys.path.insert(0,str(updater))
    from continuous_update_adapter import Adapter
    require(Adapter(updater / "config.json").review(c,identity["manifest_sha256"]), "Adapter.review")
    print("ACOM satisfied; Adapter.review=True",receipt["receipt"]["revision"],files)

if __name__ == "__main__":
    if not __debug__:
        sys.exit("Verificação exige asserts habilitados")
    accept()
