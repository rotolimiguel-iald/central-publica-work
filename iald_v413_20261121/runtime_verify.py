"""Read-only verification of the deployed models, catalog, account policy and restart."""
import http.client
import json
import re
import sys
from pathlib import Path

import psutil
import mission as m

sys.path.insert(0, str(m.R))
import iald_auto_router as router
import iald_r2_chat as r2


def response(port, path, *, parse=False):
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        connection.request("GET", path)
        reply = connection.getresponse()
        body = reply.read()
        return json.loads(body) if parse and reply.status == 200 else reply.status
    finally:
        connection.close()


def main():
    m.check("deploy")
    work = m.W / "runtime"
    plan = m.read(work / "PLAN.json")
    assert all(m.sha(row["path"]) == row["after"] for row in plan["files"])
    installed = m.read(m.W / "INSTALLED_VERIFICATION.json")["identity"]
    pointer = m.read(m.R / "iald_nucleo_fixo.json")
    assert pointer["selected_science_identity"]["release"] == installed["release"] == "v413"
    assert m.sha(pointer["science_snapshot"]["path"]) == installed["manifest_sha256"]
    assert m.sha(pointer["jev_control"]["path"]) == installed["jev_sha256"]
    assert installed["manifest_sha256"] == r2.PINS["science_manifest_sha256"]
    r2.verify_runtime()
    models = response(18081, "/v1/models", parse=True)
    assert r2.MODEL_ID in [row["id"] for row in models["data"]]
    restart = m.read(work / "RESTART.json")
    listening = [c for c in psutil.net_connections(kind="tcp") if c.status == psutil.CONN_LISTEN and c.laddr.port == 8082]
    assert len(listening) == 1 and listening[0].pid == restart["new_web_pid"]
    proc = psutil.Process(listening[0].pid)
    assert proc.ppid() == restart["supervisor_pid"]
    boot = []
    for log in sorted((m.R / "logs").glob("web-server_*.log"), key=lambda p:p.stat().st_mtime, reverse=True)[:3]:
        if log.stat().st_mtime < proc.create_time() - 2:
            continue
        with log.open("rb") as stream:
            for line in stream:
                hit = re.search(rb"release=(v\d+) source_sha256=([a-f0-9]{16,64}) lean_files=(\d+)", line)
                if hit and hit[1] == b"v413" and installed["source_sha256"].startswith(hit[2].decode()):
                    boot.append(log.name)
    assert boot
    users = m.read(m.R / "iald_users.json")
    owner = users["luiz"]
    assert router.manual_allowed(owner, "luiz")
    assert all(not router.manual_allowed(record, name) for name, record in users.items() if name != "luiz")
    assert response(8082, "/login") == 200 and response(18081, "/health") == 200
    bench_pin = m.read(m.W.parent / "iald_v412_20261119/bench/PINO_RECIBOS_B21_v413.json")
    for row in bench_pin["recibos"].values():
        assert m.sha(row["path"]) == row["sha256"]
    bench_release = bench_pin["salto"]["para"]
    try:
        bench = response(18777, "/api/contratos", parse=True)
        bench_status = "HTTP200_VERSION_MATCH" if bench_release in json.dumps(bench) else "UNEXPECTED_RESPONSE"
    except OSError as exc:
        bench_status = type(exc).__name__
    receipt = {"status":"PASS", "live_web_pid":proc.pid, "boot_v413":boot,
               "science":installed, "jev":pointer["jev_control"]["release"],
               "manual_owner_only":True, "owner_selection":"automatico" if router.default_for(owner,"luiz") else owner.get("motor"),
               "r2_model":r2.MODEL_ID, "r2_window":r2.WINDOW, "bench":bench_release, "bench_probe":bench_status,
               "runtime_files_verified":len(plan["files"]), "remote_generation":0}
    m.write_new(work / "LIVE_VERIFIED.json",receipt)
    print(receipt["status"], receipt["owner_selection"],receipt["r2_model"],receipt["bench"])


if __name__ == "__main__":
    main()
