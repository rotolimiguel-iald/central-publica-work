"""Revisão independente da entrega composta v415. Única transição: accept(deploy)."""
import http.client
import json
import sys
from pathlib import Path
import psutil
from audit_custody import ACTOR, REVIEW, m, require


def pin(row):
    p = Path(row["path"]).resolve(strict=True)
    require(m.sha(p) == row["sha256"], str(p))
    if "bytes" in row:
        require(p.stat().st_size == row["bytes"], str(p))
    return p


def local_get(port, route, as_json=True):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=8)
    try:
        conn.request("GET", route)
        res = conn.getresponse()
        raw = res.read(2_000_001)
        require(res.status == 200 and len(raw) <= 2_000_000, route)
        if as_json:
            return json.loads(raw)
        require(b"<html" in raw.lower(), "Página de entrada")
        return res.status
    finally:
        conn.close()


def queue(identity, final):
    q = m.W.parent / "scientific_memory_sync_20261126_v415"
    audit = m.read(REVIEW / "QUEUE_ACTIVE.json")
    for k in ("active","activation","final_check","delivery"):
        pin(audit[k])
    active = m.read(audit["active"]["path"])
    delivery = m.read(q / "DELIVERY_R1.json")
    mf_file = pin(delivery["manifest"])
    require(pin(delivery["active_pointer"]) == Path(audit["active"]["path"]), "Ponteiro da fila")
    manifest = m.read(mf_file)
    received = m.read(q / "RECEIVED_GENERATION.json")
    current = m.read(q / "FINAL_CHECK.json")
    reconstruction = m.read(REVIEW / "QUEUE_RECONSTRUCTION.json")
    indexed = m.read(REVIEW / "QUEUE_FINAL_PATHS.json")
    require(all(r["generation"] == active["generation"] for r in
                (manifest, received, audit, delivery, reconstruction, indexed)), "Geração")
    require(current["status"] == "CURRENT" and current["active"] == active and
            active["release"] == delivery["release"] == identity["release"] and
            delivery["provider_calls"] == 0 and delivery["tetelestai"] and delivery["unresolved_handles"] == 0, "Fila")
    require(manifest["index_sha256"] == reconstruction["index_sha256"] == m.sha(mf_file.parent / "index.sqlite3") and
            active["manifest_sha256"] == m.sha(mf_file) == indexed["manifest_sha256"], "Índice ou manifesto da fila")
    for doc in manifest["documents"]:
        require(Path(doc["path"]).resolve().is_relative_to(mf_file.parent), "Fonte fora da geração")
        pin(doc)
    program, = [d for d in manifest["documents"] if d["name"] == "um.py"]
    require(program["sha256"] == identity["source_sha256"], "um.py da fila")
    require(received["status"] == "PASS" and received["new_process"] is True and
            set(received["retrieval"]) == {"standard","maximum","deepseek_maximum"} and
            all(r["generation"] == active["generation"] for r in received["retrieval"].values()), "Recuperação")
    require(final == dict(documents=len(manifest["documents"]),chunks=manifest["chunks"],epoch=active["epoch"]) and
            final["chunks"] == reconstruction["chunks_verified"] == delivery["chunks"] and
            final["documents"] == reconstruction["complete_documents"] == delivery["documents"], "Cobertura da fila")
    return dict(**final,generation=active["generation"],active=m.evidence(Path(audit["active"]["path"])),
                delivery=m.evidence(q/"DELIVERY_R1.json"),received=m.evidence(q/"RECEIVED_GENERATION.json"))


def runtime(identity, final, science):
    r2 = m.W / "r2"
    plan = m.read(r2 / "PLAN.json")
    install = m.read(r2 / "INSTALL_BYTES.json")
    review = m.read(r2 / "REVIEW.json")
    require(plan["identity"] == identity and review["status"] == "PASS" and
            review["plan_sha256"] == install["plan_sha256"] == m.sha(r2/"PLAN.json"), "Plano e revisão R2")
    files = {Path(row["path"]).resolve():row for row in plan["files"]}
    expected = {m.R / n for n in ("iald_r2_chat.py","iald_r2_pins.json","iald_motores.py")}
    require(len(plan["files"]) == 3 and set(files) == expected, "Destinos R2")
    for dest,row in files.items():
        require(Path(row["source"]).resolve() == r2 / "files" / dest.name and
                m.sha(dest) == row["after"] == m.sha(row["source"]) and
                m.sha(dest.with_name(dest.name + ".bak_" + install["stamp"])) == row["before"], dest.name)
    baseline = m.read(m.W / "PRESERVATION_BASELINE.json")
    preserved = 0
    for row in baseline:
        path = Path(row["path"]).resolve()
        if path in files:
            require(row["sha256"] == files[path]["before"], "Preimagem")
        else:
            pin(row)
            preserved += 1
    require(final["source_files_preserved"] == preserved, "Superfícies preservadas")
    pins = m.read(m.R/"iald_r2_pins.json")
    require(pins["science_identity"] == identity and pins["science_units"] == plan["roles"], "Vínculos R2")
    status = m.read(r2/"ADMISSION.json")
    unit_review = m.read(pin(review["independent_test"]))
    require(unit_review["identity"] == identity and unit_review["units"] == pins["science_units"] and
            unit_review["consent_versions"]["nativa-r2-pub011"] == final["native_test"]["consent_version"] == 2 and
            final["native_test"]["selection"] == "owner_manual", "Escopo e consentimento")
    require(status["status"] == "PASS" and status["plan_sha256"] == review["plan_sha256"] and
            status["cases"]["Compare H0DN e BG1."]["v415"]["status"] == "OVER_WINDOW" and
            status["cases"]["Quanto é 7 vezes 8?"]["v415"]["status"] == "ADMITTED", "Admissão R2")
    props = local_get(18081,"/props")
    require(all(props.get(k) == v for k,v in pins["runtime"].items()) and props["model_alias"] == final["native_test"]["server"]
            and props["default_generation_settings"]["n_ctx"] == final["native_test"]["window"] == 4096, "R2 servida")
    restart = m.read(r2/"RESTART.json")
    require(restart["status"] == "PASS" and restart["http_status"] == 200 and restart["old_web_pid"] == science["live_pid"] and
            restart["new_web_pid"] == final["pid"] != restart["old_web_pid"], "Sucessão dos processos web")
    listeners = {s.pid for s in psutil.net_connections(kind="tcp") if s.status == psutil.CONN_LISTEN and s.laddr.port == 8082}
    child = psutil.Process(final["pid"])
    require(listeners == {child.pid} and child.ppid() == science["supervisor"] == restart["supervisor_pid"] and
            child.parent().create_time() == restart["supervisor_created"] and
            any(Path(a).resolve() == m.R / "iald_web_server.py" for a in child.cmdline()[1:] if a and not a.startswith("-")), "Processo web")
    live = local_get(8082,"/login",False)
    require(final["availability"]["web"] == {"127.0.0.1":live,"demo.iald.ia.br":200}, "Disponibilidade web")
    for row in final["boot"]:
        log = m.R / "logs" / row["file"]
        require(log.resolve().parent == m.R / "logs" and log.stat().st_mtime >= child.create_time()-2, "Origem do boot")
        line = f"release={row['release']} source_sha256={row['source_pin']} lean_files={row['lean_files']}"
        require(row["release"] == identity["release"] and identity["source_sha256"].startswith(row["source_pin"]) and
                row["lean_files"] == final["lean_files"] and line.encode() in log.read_bytes(), "Identidade de boot")
    require(final["boot"], "Boot ausente")
    return dict(files={p.name:r["after"] for p,r in files.items()},model=props["model_alias"],window=4096,consent_version=2,
                startup=final["boot"],web_pid=child.pid,supervisor=child.ppid(),local_http=live,preserved=preserved)


def run():
    def pending():
        p = m.project()
        t, = [t for t in p["projection"]["active"] if t["id"] == "deploy"]
        require(t["status"] == "review_pending" and t["submitted_by"] != ACTOR and not p["projection"]["hold"], "Estado ACOM")
        return p,t
    p,task = pending()
    delivery = m.W/"FINAL_DELIVERY.json"
    submission = m.W/"DEPLOY_SUBMISSION.json"
    initial = m.evidence(delivery)
    final = m.read(delivery)
    s = m.read(submission)
    require(s["receipt"]["context_id"] == p["receipt"]["context_id"] and
            all(s["task"][k] == task[k] for k in ("id","epoch","submitted_by","evidence")) and
            initial in task["evidence"], "Submissão")
    for row in task["evidence"] + final["sources"]:
        pin(row)
    c = Path(m.read(m.W/"CANDIDATE_REFERENCE.json")["directory"])
    plan = m.read(c/"install_plan.json")
    science = m.read(REVIEW/"INSTALLED_SCIENCE_REVIEW.json")
    identity = science["identity"]
    active = m.R/"iald_nucleo_fixo.json"
    require(final["status"] == "INSTALLED_VERIFIED" and final["identity"] == plan["identity"] == identity ==
            m.read(active)["selected_science_identity"] and active.read_bytes() == (c/"next_catalog.json").read_bytes(), "Ciência ativa")
    require(final["scientific_files"] == len(plan["files"]) == science["files"] and final["documents"] == science["documents"] and
            final["units"] == science["units"] and final["formal_records"] == science["formal_files"] and
            final["lean_files"] == science["lean_sources"], "Resumo da ciência")
    for row in plan["files"]:
        pin(dict(path=row["destination"],sha256=row["sha256"],bytes=row["bytes"]))
    runtime_result = runtime(identity,final,science)
    queue_result = queue(identity,final["queue"])
    bench = local_get(18777,"/api/contratos")
    br = m.read(m.W/"BANCADA_VERIFICADA.json")
    source = m.read(pin(br["receipt"]))["contracts"]
    seal = m.read(REVIEW/"CUSTODY_AND_ERRATA.json")["science"]["um_absoluto_selo.json"]["sha256"]
    require(br["status"] == "PASS" and bench["ok"] and bench["deployment_id"] == final["bench"] == br["matched"]["para"]
            and bench["canonical_version"] == identity["release"] and bench["um_py_sha256"] == identity["source_sha256"] and
            bench["seal_sha256"] == seal and bench["canonical_manifest_sha256"] == source["canonical_manifest_sha256"] ==
            br["matched"]["manifesto_novo_sha256"], "Bancada")
    correction = m.read(m.W/"BOARD_ID_ERRATA.json")
    require(correction["event"]["ok"] and correction["event"]["evento"] == 1752 and correction["details"]["versao_da_entrega"] == "v415"
            and final["board_unit"] == m.read(m.W/"UNIT.json")[0]["id"], "Errata do quadro")
    for row in (correction["details"]["pedido"],correction["details"]["parecer"]):
        pin(row)
    report = REVIEW/"FINAL_DEPLOY_REVIEW.json"
    m.write_new(report, dict(status="PASS_WITH_DOCUMENTED_LIMITS",reviewer=ACTOR,criterion=task["criterion"],final_delivery=initial,
                submission=m.evidence(submission),submitted_evidence=task["evidence"],identity=identity,science_review=m.evidence(REVIEW/"INSTALLED_SCIENCE_REVIEW.json"),
                runtime=runtime_result,queue=queue_result,bench={k:bench[k] for k in ("deployment_id","canonical_version","canonical_manifest_sha256","seal_sha256","um_py_sha256")},
                board_erratum=m.evidence(m.W/"BOARD_ID_ERRATA.json"),limitations=final["limitations"],
                scope="Releitura dos arquivos instalados e backups R2, listener, boot, HTTP local, metadados R2 e contrato B22. HTTPS público pelo recibo do integrador. Hashes da fila, manifesto, documentos, índice e geração recebida. Sem geração de modelo."))
    p, now = pending()
    require(now == task and m.evidence(delivery) == initial, "Submissão alterada")
    for row in task["evidence"] + final["sources"]:
        pin(row)
    evidence = [m.evidence(report)]
    accepted = m.call(dict(operation="accept",reference=str(m.REF),actor=dict(kind="agent",id=ACTOR),expected_revision=p["receipt"]["revision"],
                    projection_sha256=p["projection_sha256"],event_id="v415-deploy-review-"+initial["sha256"][:16],
                    task_id="deploy",review_evidence=evidence,note="Implantação de ciência, patch R2, web, fila e B22 verificados no alcance do parecer independente."))
    m.write_new(REVIEW/"DEPLOY_ACCEPT.json",accepted)
    p = m.project()
    t, = [r for r in p["projection"]["settled"] if r["id"] == "deploy"]
    require(t["status"] == "satisfied" and t["reviewed_by"] == ACTOR and t["review_evidence"] == evidence, "Aceite não observado")
    print("settled",t["status"],p["receipt"]["revision"],"tetelestai",p["projection"].get("tetelestai"))


if __name__ == "__main__":
    run()
