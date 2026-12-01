"""Deploy the six reviewed chat files under the existing web supervisor."""
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import mission as m

UPDATE = m.R / "canonical_releases/v410_608b7108977e/continuous_update"
sys.path.insert(0, str(UPDATE))
from continuous_update_adapter import Adapter
from maintenance import assert_quiesced, await_restart, stopped_web

WORK = m.W / "runtime"
NAMES = {"iald_r2_pins.json", "iald_r2_chat.py", "iald_web_server.py",
         "iald_chat_jobs.py", "iald_motores.py", "iald_wallet_routes.py"}


def pin(path):
    return m.sha(path) if path.is_file() else None


def check(value, reason):
    if not value:
        raise RuntimeError(reason)


def copy_new(source, dest, expected):
    with dest.open("xb") as out:
        out.write(source.read_bytes())
        out.flush()
        os.fsync(out.fileno())
    check(m.sha(dest) == expected, "Copy failed integrity verification")


def run():
    m.check("deploy")
    plan_file = WORK / "PLAN.json"
    rows = m.read(plan_file)["files"]
    review = m.read(WORK / "REVIEW.json")
    check(review["status"] == "PASS" and review["plan_sha256"] == m.sha(plan_file),
          "Reviewed plan required")
    check(len(rows) == len(NAMES) and {Path(row["path"]).name for row in rows} == NAMES,
          "Unexpected runtime files")
    targets = []
    for row in rows:
        dest, source = Path(row["path"]), Path(row["source"]).resolve(strict=True)
        check(dest.parent == m.R and dest.resolve().parent == m.R.resolve() and
              not dest.is_symlink() and source.is_relative_to(WORK.resolve()), "Path changed")
        check(pin(dest) == row["before"] and m.sha(source) == row["after"], "Baseline changed")
        if dest.suffix == ".py":
            compile(source.read_bytes(), str(dest), "exec")
        targets.append((dest, source, row["before"], row["after"]))
    adapter = Adapter(UPDATE / "config.json")
    check(adapter.active()["release"] == "v413", "Await science deployment")

    def quiet():
        check(adapter.quiet(), "Wait for active conversations")

    quiet()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
    check(not (WORK / "INSTALL_INTENT.json").exists(), "Reconcile previous attempt first")
    m.write_new(WORK / "INSTALL_INTENT.json", {"plan": m.evidence(plan_file), "stamp": stamp})
    backups = {}
    with stopped_web(quiet) as identity:
        try:
            check(adapter.active()["release"] == "v413", "Active science changed")
            for dest, source, before, after in targets:
                assert_quiesced()
                check(pin(dest) == before, "Concurrent change")
                if before is not None:
                    bak = dest.with_name(dest.name + ".bak_" + stamp)
                    copy_new(dest, bak, before)
                    backups[dest.name] = str(bak)
            for dest, source, before, after in targets:
                assert_quiesced()
                temp = dest.with_name(dest.name + ".tmp_" + stamp)
                copy_new(source, temp, after)
                check(pin(dest) == before, "Concurrent replacement")
                os.replace(temp, dest)
            check(all(pin(d) == after for d, _, _, after in targets), "Post-install mismatch")
            m.write_new(WORK / "INSTALLED.json", {"plan": m.evidence(plan_file), "backups": backups})
            identity["resume_allowed"] = True
        except BaseException:
            for dest, _, before, after in reversed(targets):
                if pin(dest) != after or before == after:
                    continue
                assert_quiesced()
                if before is None:
                    dest.unlink()
                else:
                    temp = dest.with_name(dest.name + ".restore_" + stamp)
                    copy_new(Path(backups[dest.name]), temp, before)
                    os.replace(temp, dest)
            identity["resume_allowed"] = all(pin(d) == before for d, _, before, _ in targets)
            m.write_new(WORK / "ROLLBACK.json", {"restored": identity["resume_allowed"], "backups": backups})
            raise
    try:
        result = await_restart(identity)
    except Exception as startup_error:
        # A slow or failed health probe can leave a new child alive. Recover
        # only if its supervisor and all installed bytes are still ours.
        m.write_new(WORK / "STARTUP_FAILURE.json", {"supervisor_pid":identity["supervisor_pid"],
                    "error_type":type(startup_error).__name__, "plan":m.evidence(plan_file)})
        def rollback_quiet():
            import psutil
            parent = psutil.Process(identity["supervisor_pid"])
            check(parent.create_time() == identity["supervisor_created"], "Supervisor changed")
            children = [c for c in psutil.net_connections(kind="tcp") if c.status == psutil.CONN_LISTEN
                        and c.laddr.port == 8082]
            check(len(children) == 1 and psutil.Process(children[0].pid).ppid() == parent.pid,
                  "Unexpected web child during recovery")
            quiet()
            check(all(pin(d) == after for d, _, _, after in targets), "Files changed after restart")
        with stopped_web(rollback_quiet) as recovery:
            for dest, _, before, _ in reversed(targets):
                assert_quiesced()
                if before is None:
                    dest.unlink()
                else:
                    temp = dest.with_name(dest.name + ".recovery_" + stamp)
                    copy_new(Path(backups[dest.name]), temp, before)
                    os.replace(temp, dest)
            check(all(pin(d) == before for d, _, before, _ in targets), "Rollback incomplete")
            recovery["resume_allowed"] = True
        m.write_new(WORK / "STARTUP_ROLLBACK.json", await_restart(recovery))
        raise
    check(all(pin(d) == after for d, _, _, after in targets), "Runtime changed after restart")
    m.write_new(WORK / "RESTART.json", result)
    print(result["status"], result["http_status"], len(targets))


if __name__ == "__main__":
    run()
