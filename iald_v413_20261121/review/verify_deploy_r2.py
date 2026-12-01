"""Independent v413 deployment checks. Default mode only reads the evidence.

--science-queue can run before runtime deployment. For final acceptance read the
actual FINAL_DELIVERY first and pass its inspected SHA via --accept-final-sha.
The reviewer runs that mode only after reviewing the submitted scope and limits.
"""
import argparse
import http.client
import json
import sys
from pathlib import Path

REVIEW = Path(__file__).resolve().parent
sys.path.insert(0, str(REVIEW.parent))
import mission as m

RT = m.W / "runtime"
Q = m.W.parent / "scientific_memory_sync_20261121_v413"
FINAL = m.W / "FINAL_DELIVERY.json"
SUBMISSION = m.W / "DEPLOY_SUBMISSION.json"
ACTOR = "codex-revisor-independente-package-v413"
NAMES = {"iald_r2_chat.py", "iald_r2_pins.json", "iald_web_server.py",
         "iald_motores.py", "iald_chat_jobs.py", "iald_wallet_routes.py"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pin(row, expected=None):
    path = Path(row["path"]).resolve(strict=True)
    if expected is not None:
        require(path == Path(expected).resolve(strict=True), f"Unexpected evidence path: {path}")
    require(m.sha(path) == row["sha256"], f"Changed evidence: {path}")
    if "bytes" in row:
        require(path.stat().st_size == row["bytes"], f"Changed length: {path}")
    return path


def science(proj):
    c = Path(m.read(m.W / "CANDIDATE_REFERENCE.json")["directory"]).resolve()
    package, = [t for t in proj["projection"]["settled"] if t["id"] == "package"]
    binding = c / "REVIEW_BINDING.json"
    require(package["status"] == "satisfied" and package["submitted_by"] != package["reviewed_by"]
            and m.evidence(binding) in package["review_evidence"], "Package acceptance or binding changed")
    for row in m.read(binding)["final_pins"]:
        pin(row)
    plan = m.read(c / "install_plan.json")
    ident = plan["identity"]
    require(ident == m.read(REVIEW / "PUBLIC_SOURCE_REVIEW.json")["identity"], "Public source identity changed")
    require(ident == m.read(REVIEW / "ADMISSION_REVIEW.json")["identity"], "Admission identity changed")
    for row in plan["files"]:
        pin(dict(path=row["destination"], sha256=row["sha256"], bytes=row["bytes"]))
    require((c / "previous_catalog.json").read_bytes() == (c / "historical_catalog.json").read_bytes(), "Previous catalog differs")
    catalog = m.read(m.R / "iald_nucleo_fixo.json")
    require(ident == catalog["selected_science_identity"] and ident["release"] == "v413", "Wrong active catalog")
    require(m.sha(catalog["science_snapshot"]["path"]) == ident["manifest_sha256"] and
            m.sha(catalog["jev_control"]["path"]) == ident["jev_sha256"] and
            catalog["jev_control"]["release"] == catalog["operational_core"]["current_release"] == ident["release"], "JEV or manifest differs")
    txn = m.read(c / "transaction.json")
    require(txn["phase"] == "ACTIVE" and txn["manifest_sha256"] == ident["manifest_sha256"], "Science transaction incomplete")
    loaded = m.read(c / "loaded_verification.json")
    require(loaded["verified"] is True and loaded["identity"] == ident, "Fresh science loader failed")
    installed = m.read(m.W / "INSTALLED_VERIFICATION.json")
    require(installed["status"] == "PASS" and installed["identity"] == ident and
            installed["files"] == len(plan["files"]), "Installed verification differs")
    live = m.read(m.W / "LIVE_BACKEND.json")
    restart = m.read(c / "restart.json")
    require(restart["status"] == live["status"] == "PASS" and restart["http_status"] == 200
            and live["pid"] == restart["new_web_pid"] and live["supervisor"] == restart["supervisor_pid"]
            and restart["old_web_pid"] != restart["new_web_pid"], "Science child or restart mismatch")
    require({r["host"] for r in live["http"] if r["status"] == 200} >= {"127.0.0.1","demo.iald.ia.br"}, "Missing HTTP evidence")
    require(any(u["release"] == ident["release"] and u["source_pin"] and ident["source_sha256"].startswith(u["source_pin"])
                for u in live["startup"]), "Science startup pin missing")
    return dict(identity=ident, installed_files=len(plan["files"]), admitted_documents=len(installed["documents_recovered"]),
                previous_catalog_exact=True, science_restart=m.evidence(c / "restart.json"), http=m.evidence(m.W / "LIVE_BACKEND.json"))


def queue(ident):
    active = m.read(REVIEW / "QUEUE_ACTIVE.json")
    paths = m.read(REVIEW / "QUEUE_FINAL_PATHS.json")
    reconstruction = m.read(REVIEW / "QUEUE_RECONSTRUCTION.json")
    for key in ("active","activation","final_check","delivery"):
        pin(active[key])
    pointer = m.read(active["active"]["path"])
    final = m.read(Q / "FINAL_CHECK.json")
    received = m.read(Q / "RECEIVED_GENERATION.json")
    tech = m.read(Q / "DELIVERY_TECHNICAL_R1.json")
    require(active["status"] == paths["status"] == reconstruction["status"] == received["status"] == "PASS", "Queue review failed")
    require(final["status"] == "CURRENT" and final["active"] == pointer and pointer["release"] == ident["release"], "Queue pointer mismatch")
    gen = pointer["generation"]
    for row in (received, tech, active, paths, reconstruction):
        require(row["generation"] == gen, "Queue generation changed")
    require(received["new_process"] is True and set(received["retrieval"]) == {"standard","maximum","deepseek_maximum"}
            and all(r["generation"] == gen for r in received["retrieval"].values()), "Queue receipt incomplete")
    dest = Path(m.read(Q / "PROMOTION_PLAN.json")["destination"])
    require(m.sha(dest / "manifest.json") == pointer["manifest_sha256"] == paths["manifest_sha256"], "Queue manifest changed")
    require(m.sha(dest / "index.sqlite3") == reconstruction["index_sha256"], "Queue index changed")
    require(tech["provider_calls"] == 0 and tech["source_execution"] is False, "Queue scope changed")
    require(final["documents"] == tech["documents"] == reconstruction["complete_documents"] and
            tech["chunks"] == reconstruction["chunks_verified"], "Queue coverage differs")
    app_pin = ident["source_sha256"]
    refs = [r for mode in received["retrieval"].values() for r in mode["sources"] if r["file"] == "um.py"]
    require(refs and all(r["sha256"] == app_pin for r in refs), "Queue and app differ on um.py")
    return dict(generation=gen, documents=tech["documents"], chunks=tech["chunks"], active=active["active"],
                received=m.evidence(Q / "RECEIVED_GENERATION.json"))


def local_json(port,path):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=6)
    try:
        conn.request("GET",path)
        reply = conn.getresponse()
        require(reply.status == 200, f"HTTP {reply.status} on port {port}")
        body = reply.read(2_000_001)
        require(len(body) <= 2_000_000, "Unexpected response length")
        return json.loads(body)
    finally:
        conn.close()


def runtime(ident):
    import psutil
    plan = m.read(RT / "PLAN.json")
    approval = m.read(RT / "REVIEW.json")
    installed = m.read(RT / "INSTALLED.json")
    tests = m.read(RT / "TESTS.json")
    require(approval["status"] == "PASS" and approval["plan_sha256"] == m.sha(RT / "PLAN.json"), "Runtime review mismatch")
    pin(installed["plan"],RT / "PLAN.json")
    rows = {Path(r["path"]).name:r for r in plan["files"]}
    require(set(rows) == NAMES and len(rows) == len(plan["files"]), "Unexpected runtime scope")
    require(tests["status"] == "PASS" and tests["plan_sha256"] == m.sha(RT / "PLAN.json")
            and tests["sources"] == {k:r["after"] for k,r in rows.items()}, "Integrated tests differ from installed files")
    expected_options = {"automatico","nativa","nativa-r2-pub011","openai","claude-haiku","claude-sonnet","kimi","deepseek","mimo"}
    require(set(tests["options"]) == expected_options and len(tests["options"]) == len(expected_options)
            and bool(tests["role_matrix"]), "Integrated selector coverage differs")
    for name,row in rows.items():
        path = m.R / name
        require(Path(row["path"]).resolve() == path.resolve() and Path(row["source"]).resolve().is_relative_to(RT.resolve()), "Wrong runtime destination")
        require(m.sha(path) == row["after"] == m.sha(row["source"]), f"Installed runtime differs: {name}")
        if row["before"] is not None:
            backup = Path(installed["backups"][name])
            require(backup.parent == path.parent and backup.name.startswith(name + ".bak_")
                    and m.sha(backup) == row["before"], f"Backup differs: {name}")
    for row in m.read(m.W / "PRESERVATION_BASELINE.json"):
        path = Path(row["path"])
        patch = rows.get(path.name)
        if patch and Path(patch["path"]) == path:
            require(row["sha256"] == patch["before"], "Runtime preimage differs")
        else:
            pin(row)
    live = m.read(RT / "LIVE_VERIFIED.json")
    restart = m.read(RT / "RESTART.json")
    require(live["status"] == restart["status"] == "PASS" and live["science"] == ident and live["jev"] == ident["release"]
            and live["runtime_files_verified"] == len(rows) and live["manual_owner_only"] is True, "Runtime verification failed")
    require(live["boot_v413"] and restart["resume_allowed"] is True and restart["http_status"] == 200
            and restart["new_web_pid"] != restart["old_web_pid"], "Runtime restart incomplete")
    listeners = {s.pid for s in psutil.net_connections(kind="tcp") if s.laddr.port == 8082 and s.status == psutil.CONN_LISTEN}
    pid = live["live_web_pid"]
    require(listeners == {pid} and pid == restart["new_web_pid"], "Listener changed")
    child = psutil.Process(pid)
    parent = child.parent()
    require(parent and parent.pid == restart["supervisor_pid"] and parent.create_time() == restart["supervisor_created"], "Supervisor changed")
    require(any(Path(arg).name.lower() == "iald_web_server.py" for arg in child.cmdline()), "Unexpected web process")
    pins = m.read(m.R / "iald_r2_pins.json")
    props = local_json(18081,"/props")
    require(pins["science_manifest_sha256"] == ident["manifest_sha256"] and
            all(props.get(k) == v for k,v in pins["runtime"].items()), "R2 checkpoint or science differs")
    require(props["model_alias"] == live["r2_model"] == pins["runtime"]["model"] and
            live["r2_model"] in {r["id"] for r in local_json(18081,"/v1/models")["data"]}, "R2 model differs")
    require(props["default_generation_settings"]["n_ctx"] == live["r2_window"] == 4096 and
            props["tools"] is False and props["modalities"] == {"vision":False,"audio":False}, "R2 capacity differs")
    sys.path.insert(0,str(m.R))
    import iald_r2_chat as r2
    require(Path(r2.__file__).resolve() == (m.R / "iald_r2_chat.py").resolve() and r2.OUTPUT == 256
            and r2.KEY == "nativa-r2-pub011" and r2.WINDOW == live["r2_window"], "R2 loader differs")
    selector = m.read(m.W / "selector/SELECTOR_DELIVERY.json")
    for name,sha in selector["artefatos"].items():
        require(m.sha(m.W / "selector" / name) == sha, "Selector evidence changed")
    component = m.read(m.W / "native/COMPONENT_TEST.json")
    require(component["candidate_identity"] == ident and component["status"] == "PASS_STAGING" and
            component["composed_selector_sha256"] == selector["artefatos"]["selector.patch"], "Staging test identity differs")
    require({"owner_only","JEV_default","auto_excludes_R2","versioned_consent","revocable",
             "image","document","wallet_no_fallback"}.issubset(component["controls"]), "Staging coverage differs")
    # The bench has its own deployment. Its release and its last observed availability
    # have separate evidence. This app review does not require a live bench.
    bench_file = m.W.parent / "iald_v412_20261119/bench/PINO_RECIBOS_B21_v413.json"
    bench_receipt = m.read(bench_file)
    require(bench_receipt["salto"]["para"] == live["bench"], "Bench release receipt differs")
    require(isinstance(live["bench_probe"],str) and live["bench_probe"], "Missing recorded bench observation")
    connection = http.client.HTTPConnection("127.0.0.1",8082,timeout=6)
    try:
        connection.request("GET","/login")
        response = connection.getresponse()
        require(response.status == 200 and b"<html" in response.read(10000).lower(), "App login probe failed")
    finally:
        connection.close()
    return dict(runtime_files=len(rows), runtime_plan=m.evidence(RT / "PLAN.json"), review=m.evidence(RT / "REVIEW.json"),
                receipt=m.evidence(RT / "LIVE_VERIFIED.json"), pid=pid, supervisor=parent.pid,
                owner_selection=live["owner_selection"], r2_model=live["r2_model"], input_window=r2.WINDOW,
                output_cap=r2.OUTPUT, app_login_http=200, bench_release=live["bench"], bench_version_receipt=m.evidence(bench_file),
                bench_probe=live["bench_probe"], bench_probe_scope="Observação final do integrador na porta 18777.")


def submitted(proj):
    sub = m.read(SUBMISSION)
    task, = [r for r in proj["projection"]["active"] if r["id"] == "deploy"]
    require(not proj["projection"]["hold"] and task["status"] == "review_pending" and
            task["submitted_by"] and task["submitted_by"] != ACTOR, "Distinct deployment submission required")
    require(sub["receipt"]["context_id"] == proj["receipt"]["context_id"] and sub["task"]["id"] == "deploy"
            and all(sub["task"][k] == task[k] for k in ("status","epoch","submitted_by","evidence")), "ACOM submission mismatch")
    require(m.evidence(FINAL) in task["evidence"], "Final delivery missing from submitted evidence")
    for row in task["evidence"]:
        pin(row)
    return task


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--science-queue",action="store_true")
    mode.add_argument("--accept-final-sha",metavar="REVIEWED_SHA256")
    args = parser.parse_args()
    proj = m.project()
    if not args.science_queue:
        task = submitted(proj)
        final = m.read(FINAL)
        require(isinstance(final,dict) and final, "Invalid final delivery")
    data = science(proj)
    active = queue(data["identity"])
    if args.science_queue:
        print(json.dumps(dict(science=data,queue=active),ensure_ascii=False))
        return
    result = runtime(data["identity"])
    require(final["status"] == "INSTALLED_VERIFIED" and final["identity"] == data["identity"]
            and final["scientific_files"] == data["installed_files"] and final["documents"] == data["admitted_documents"]
            and final["units"] == m.read(m.W / "INSTALLED_VERIFICATION.json")["units"], "Final science summary differs")
    require(final["queue"] == dict(generation=active["generation"],documents=active["documents"],passages=active["chunks"]),
            "Final queue summary differs")
    require(final["runtime_files"] == result["runtime_files"] and final["native_r2"] == result["r2_model"]
            and final["manual_owner_only"] is True and final["holder_selection"] == result["owner_selection"]
            and final["bench"] == result["bench_release"] and final["bench_probe"] == result["bench_probe"], "Final runtime summary differs")
    for source in final["sources"]:
        pin(source)
    for source in m.read(RT / "REVIEW.json")["evidence"]:
        pin(source)
    final_pin = m.evidence(FINAL)
    report = dict(science=data,queue=active,runtime=result,submission=m.evidence(SUBMISSION),
                  final=final_pin,submitted_evidence=task["evidence"],
                  criterion=task["criterion"], installer=m.evidence(m.W / "runtime_install.py"),
                  rollback="Revisão estática do instalador posterior. Se await_restart falhar, tenta uma segunda manutenção com supervisor identificado, filho atendendo na porta do app, fila ociosa e hashes instalados íntegros. Confere o baseline e aguarda novo reinício após restaurá-lo. Ausência de filho ou falha de restauração ainda requer reconciliação. Nesta instalação, RESTART registrou PASS direto.",
                  installer_executed_by_reviewer=False, final_limits=final["limits"],
                  limits="GET público comprova a entrada web no instante do recibo. Limites de janela e seleção são específicos do pedido. A revisão de implantação não mede acurácia, instalação física ou eficácia de rollback em produção.")
    if args.accept_final_sha is None:
        print(json.dumps(report,ensure_ascii=False))
        return
    require(args.accept_final_sha == final_pin["sha256"], "Final delivery differs from the reviewed bytes")
    proj = m.project()
    require(submitted(proj) == task and m.evidence(FINAL) == final_pin, "Submission changed during review")
    out = REVIEW / ("DEPLOY_REVIEW_" + final_pin["sha256"][:16] + ".json")
    m.write_new(out,dict(status="PASS_WITH_DOCUMENTED_SCOPE",reviewer=ACTOR,**report))
    accepted = m.call(dict(operation="accept",reference=str(m.REF),actor=dict(kind="agent",id=ACTOR),
                           expected_revision=proj["receipt"]["revision"],projection_sha256=proj["projection_sha256"],
                           event_id="v413-deploy-review-" + final_pin["sha256"][:16],task_id="deploy",
                           review_evidence=[m.evidence(out)],note="Entrega final e limites revisados. Conferidos ciência, fila, runtime, seletor e R2."))
    m.write_new(REVIEW / ("DEPLOY_ACCEPT_" + final_pin["sha256"][:16] + ".json"),accepted)
    settled, = [r for r in m.project()["projection"]["settled"] if r["id"] == "deploy"]
    require(settled["status"] == "satisfied" and settled["reviewed_by"] == ACTOR
            and m.evidence(out) in settled["review_evidence"], "Acceptance not observed")
    print("satisfied",accepted["receipt"]["revision"],out)


if __name__ == "__main__":
    main()
