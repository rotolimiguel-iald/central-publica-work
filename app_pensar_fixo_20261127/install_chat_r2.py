"""Install the verified chat policy and common web assets as one release."""
import ast
import hashlib
import json
from pathlib import Path
import sys

import mission as m
W = m.W
sys.path.insert(0, str(W.parent / "iald_v415_20261126" / "r2"))
import install as tx
sys.path.insert(0, str(tx.UPDATE))
from continuous_update_adapter import Adapter
from maintenance import assert_quiesced, await_restart, stopped_web


def main():
    m.check("chat")
    plan_path = W / "PLAN_R2.json"
    plan_raw = plan_path.read_bytes()
    review = m.read(W / "REVIEW_R2.json")
    if review["verdict"] != "PASS" or review["plan_sha256"] != hashlib.sha256(plan_raw).hexdigest():
        raise ValueError("Review differs from plan")
    targets = []
    plan = json.loads(plan_raw)
    if m.sha(Path(__file__)) != plan["installer"]:
        raise ValueError("Installer differs from plan")
    for row in plan["rows"]:
        dest, source = (Path(row[k]).resolve(strict=True) for k in ("target", "source"))
        web = dest.parent == m.R / "app" and dest.name in {"iald.js", "iald.css", "index.html"}
        backend = dest.parent == m.R and dest.name in {"iald_web_server.py", "iald_r2_chat.py", "iald_motores.py"}
        if not (web or backend) or not source.is_relative_to(W) or source.name != dest.name:
            raise ValueError("Unexpected product file")
        if m.sha(dest) != row["before"] or m.sha(source) != row["after"]:
            raise ValueError(f"Changed file {dest.name}")
        if backend:
            ast.parse(source.read_text("utf-8-sig"))
        targets.append((dest, source, row["before"], row["after"]))
    if len(targets) != 6 or len({row[0] for row in targets}) != len(targets):
        raise ValueError("Invalid deployment file list")
    adapter = Adapter(tx.UPDATE / "config.json")

    def verify_science():
        tx.check_science({"identity": plan["science"]})
        if m.sha(m.R/"iald_nucleo_fixo.json") != plan["science_pointer"]:
            raise ValueError("Scientific configuration changed")

    def idle():
        if not adapter.quiet():
            raise RuntimeError("Conversas em andamento")
        verify_science()

    idle()
    if (W/"INSTALLED.json").exists() or (W/"INSTALL_INTENT.json").exists():
        raise RuntimeError("Reconcile prior deployment")
    tag = tx.stamp()
    backups = tx.backups_for(targets, tag)
    with stopped_web(idle) as owner:
        try:
            tx.record(W/"INSTALL_INTENT.json", dict(review=m.evidence(W/"REVIEW_R2.json"), tag=tag, backups=[str(x) for x in backups.values()]))
            tx.apply_frozen(targets, backups, tag, assert_quiesced)
            verify_science()
            owner["resume_allowed"] = True
        except BaseException:
            tx.restore(targets, backups, assert_quiesced)
            owner["resume_allowed"] = tx.coherent(targets, 2)
            raise
    try:
        receipt = await_restart(owner)
    except Exception:
        tx.record(W/"UNVERIFIED_STARTUP.json", owner)
        import psutil
        def rollback_idle():
            idle()
            parent = psutil.Process(owner["supervisor_pid"])
            assert parent.create_time() == owner["supervisor_created"]
            assert tx.coherent(targets, 3)
            listeners = [c for c in psutil.net_connections(kind="tcp") if c.status == psutil.CONN_LISTEN and c.laddr.port == 8082]
            assert len(listeners) == 1 and psutil.Process(listeners[0].pid).ppid() == parent.pid
        with stopped_web(rollback_idle) as recovery:
            tx.restore(targets, backups, assert_quiesced)
            recovery["resume_allowed"] = tx.coherent(targets, 2)
        tx.record(W/"STARTUP_ROLLBACK.json", await_restart(recovery))
        raise
    if not tx.coherent(targets, 3):
        raise RuntimeError("Post-install verification failed")
    verify_science()
    tx.record(W/"INSTALLED.json", dict(restart=receipt, science=plan["science"]["release"], files=[m.evidence(t[0]) for t in targets]))
    print(receipt["status"], len(targets))


if __name__ == "__main__":
    main()
