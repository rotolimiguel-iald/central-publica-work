"""Revisão pós-instalação de ciência e JEV, por leitura local em processo novo."""
import hashlib
import sys
from pathlib import Path
from audit_custody import ACTOR, REVIEW, m, require

sys.path.insert(0,str(m.R))
from iald_science_snapshot import ScienceSnapshot
from claude_profiles import HAIKU, SONNET
from claude_memory_package import load_package


def audit():
    ref = m.read(m.W / "CANDIDATE_REFERENCE.json")
    c = Path(ref["directory"]).resolve(strict=True)
    plan = m.read(c / "install_plan.json")
    require(not plan["runtime_updates"], "Plano com alteração de runtime")
    loader = m.R / "iald_nucleo_fixo.json"
    snap = ScienceSnapshot.capture(loader)
    identity = snap.check()
    require(identity == plan["identity"] == m.read(REVIEW / "PUBLIC_SOURCE_REVIEW.json")["identity"], "Identidade instalada")
    proj = m.project()["projection"]
    task, = [t for t in proj["settled"] if t["id"] == "package"]
    require(task["status"] == "satisfied" and task["reviewed_by"] == ACTOR and
            m.evidence(c / "REVIEW_BINDING.json") in task["review_evidence"], "Aceite independente")
    for pin in m.read(c / "REVIEW_BINDING.json")["final_pins"]:
        require(m.sha(pin["path"]) == pin["sha256"], pin["path"])
    for row in plan["files"]:
        dst = Path(row["destination"])
        require(dst.stat().st_size == row["bytes"] and m.sha(dst) == row["sha256"], str(dst))
    require(loader.read_bytes() == (c / "next_catalog.json").read_bytes() and
            (c / "previous_catalog.json").read_bytes() == (c / "historical_catalog.json").read_bytes(), "Catálogo ou backup")
    catalog = m.read(loader)
    require(catalog["operational_core"]["current_release"] == catalog["jev_control"]["release"] == identity["release"] and
            catalog["operational_core"]["release_source_sha256"] == identity["source_sha256"] and
            m.sha(catalog["jev_control"]["path"]) == identity["jev_sha256"], "JEV ou núcleo")
    _, route = snap.routing_memory()
    require(route["science_identity"] == identity, "Roteamento")
    for name, profile in [("haiku55",HAIKU),("sonnet",SONNET)]:
        load_package(snap.package_path(name),science_snapshot=snap,expected_model=profile.model)
    for doc_id,row in snap._documents.items():
        h = hashlib.sha256()
        offset = 0
        while offset is not None:
            page = snap.fetch(doc_id,offset,50000)
            h.update(page["text"].encode())
            offset = page["next_offset"]
        require(h.hexdigest() == row["sha256"],doc_id)
    j = m.read(c / "transaction.json")
    restart = m.read(c / "restart.json")
    loaded = m.read(c / "loaded_verification.json")
    require(j["phase"] == "ACTIVE" and j["manifest_sha256"] == identity["manifest_sha256"] and
            restart["status"] == "PASS" and restart["old_web_pid"] != restart["new_web_pid"] and restart["http_status"] == 200 and
            loaded["verified"] and loaded["identity"] == identity, "Diário, reinício ou loader")
    live = m.read(m.W / "LIVE_BACKEND.json")
    require(live["status"] == "PASS" and live["pid"] == restart["new_web_pid"] and
            live["supervisor"] == restart["supervisor_pid"] and live["generation_calls"] == 0 and
            any(r["release"] == identity["release"] and identity["source_sha256"].startswith(r["source_pin"])
                for r in live["startup"]), "Vínculo do recibo de inicialização")
    require(live["http"] and all(row["status"] == 200 for row in live["http"]), "HTTP de entrada")
    import psutil
    listeners = [p for p in psutil.net_connections(kind="tcp") if p.status == psutil.CONN_LISTEN and p.laddr.port == 8082]
    require(len(listeners) == 1 and listeners[0].pid == live["pid"], "PID do listener 8082")
    web = psutil.Process(live["pid"])
    require(web.ppid() == live["supervisor"] and any(Path(a).name == "iald_web_server.py" for a in web.cmdline()[1:]),
            "Identidade do processo web")
    baseline = m.read(m.W / "PRESERVATION_BASELINE.json")
    for row in baseline:
        require(m.sha(row["path"]) == row["sha256"], "Baseline pós-ciência: " + row["path"])
    reported = m.read(m.W / "INSTALLED_VERIFICATION.json")
    require(reported["identity"] == identity and reported["status"] == "PASS" and reported["units"] == len(snap._units) and
            reported["files"] == len(plan["files"]) and reported["preserved_runtime_and_client_files"] == len(baseline), "Recibo do parent")
    lean = {name for name in snap.catalog.records if name.endswith(".lean")}
    auxiliary = sorted(set(snap.catalog.records) - lean)
    boot = [row for row in live["startup"] if row["release"] == identity["release"] and identity["source_sha256"].startswith(row["source_pin"])]
    require(boot and all(row["kernel_files"] == len(lean) for row in boot), "Contagem de Lean no boot")
    return dict(status="PASS_INSTALLED_APP_SCIENCE", reviewer=ACTOR,identity=identity,plan=m.evidence(c / "install_plan.json"),
                live_pid=web.pid, supervisor=web.ppid(), preserved_files=len(baseline),
                lean_sources=len(lean), auxiliary_files=auxiliary, boot_lean_files=boot[0]["kernel_files"],
                files=len(plan["files"]), documents=len(snap._documents),units=len(snap._units),formal_files=len(snap.catalog.records),
                evidence=[m.evidence(path) for path in (c / "transaction.json", c / "restart.json", c / "loaded_verification.json",
                            m.W / "LIVE_BACKEND.json",m.W / "INSTALLED_VERIFICATION.json",m.W / "deployment.json")],
                scope="Ciência e JEV verificados em processo novo contra o catálogo instalado. Inicialização da web pelo recibo do integrador. O patch R2 e a fila têm responsáveis e evidências próprios.")


if __name__ == "__main__":
    result = audit()
    m.write_new(REVIEW / "INSTALLED_SCIENCE_REVIEW.json", result)
    print(result["status"], result["files"], result["identity"]["release"])
