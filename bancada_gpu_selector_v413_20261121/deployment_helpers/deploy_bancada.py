"""Apply or recover one hash-reviewed Bancada-only plan under the startup lock."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import stat
import sys
import time
from tempfile import NamedTemporaryFile
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parent))
import iniciar_persistente as rt

WORK = Path(r"C:\IALD\Central de Patentes\work\bancada_gpu_selector_v413_20261121")
HEX = re.compile(r"[0-9a-f]{64}")
BACKUP_PREFIX = ".bak_gpu1_"

def confined(base, value):
    raw = Path(value)
    path = raw if raw.is_absolute() else base / raw
    relative = path.relative_to(base)
    rt.require(relative.parts and all(part not in (".", "..") and ":" not in part
               and not part.endswith((".", " ")) and not os.path.isreserved(part) for part in relative.parts),
               "Unsafe path component")
    current = base
    for part in ("", *relative.parts):
        current = current / part
        if os.path.lexists(current):
            attrs = current.lstat().st_file_attributes
            rt.require(not attrs & stat.FILE_ATTRIBUTE_REPARSE_POINT, "Reparse point in path")
    rt.require(path.resolve() == path and path.resolve().is_relative_to(base.resolve()), "Path escaped root")
    return path

def pin(path):
    return rt.hash_bytes(path.read_bytes()) if path.exists() else None

def publish(path, data, *, replace, before_check=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        tmp = Path(handle.name)
        try:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        except BaseException:
            handle.close()
            tmp.unlink(missing_ok=True)
            raise
    try:
        rt.require(tmp.read_bytes() == data, "Temporary write mismatch")
        if before_check is not None:
            before_check()
        if replace:
            tmp.replace(path)
        else:
            tmp.rename(path)  # Windows refuses an existing destination
    finally:
        tmp.unlink(missing_ok=True)

def journal(state, *, first=False):
    data = json.dumps(state, ensure_ascii=False, indent=2).encode("utf8")
    publish(rt.PENDING, data, replace=not first)

def read_plan(path, expected, *, recovery=False):
    data = path.read_bytes()
    rt.require(HEX.fullmatch(expected) and rt.hash_bytes(data) == expected, "Reviewed plan hash mismatch")
    rows = []
    seen = set()
    for row in json.loads(data)["files"]:
        dest = confined(rt.ROOT, row["destination"])
        src = confined(WORK, row["source"])
        before, after = row["before"], row["after"]
        rt.require(dest not in seen and dest.relative_to(rt.ROOT).parts[0].lower() != "estado"
                   and dest.suffix.lower() in (".dll",".py",".json",".md",".txt"), "Duplicate or unsupported target")
        rt.require(HEX.fullmatch(after) and (before is None or HEX.fullmatch(before)), "Invalid file pin")
        if not recovery:
            rt.require(pin(src) == after and src.is_file(), "Staged file changed")
        seen.add(dest)
        rows.append((dest, src, before, after))
    rt.require(rt.MANIFEST in seen, "Missing canonical manifest")
    rows.sort(key=lambda row: row[0] == rt.MANIFEST)
    return rows

def file_cas(dest, expected, data):
    # Recheck the baseline adjacent to publish; all participating writers share the lock.
    rt.require(pin(dest) == expected, "Concurrent target change: " + dest.name)
    def recheck():
        confined(rt.ROOT, dest)
        rt.require(pin(dest) == expected, "Concurrent replacement: " + dest.name)
    publish(dest, data, replace=expected is not None, before_check=recheck)
    rt.require(pin(dest) == rt.hash_bytes(data), "Destination verification failed")

def backup(dest, state):
    return dest.with_name(dest.name + BACKUP_PREFIX + state["id"])

def launch_recorded(state, role):
    # Win32 creation time is returned by CIM at microsecond resolution.
    attempt = dict(token=uuid.uuid4().hex, earliest_ticks=(time.time_ns() // 1000) * 10 + 621355968000000000)
    state.setdefault("attempts", {})[role] = attempt
    journal(state)
    child = rt.launch(attempt["token"])
    for _ in range(8):
        current = rt.process()
        rt.require(child.poll() is None, "Child exited during launch")
        if current["state"] != "absent":
            rt.require(current["pid"] == child.pid and matches_attempt(current, attempt),
                       "Child identity changed during launch")
            state[role] = current
            journal(state)
            return child
        time.sleep(0.5)
    raise RuntimeError("Windows could not identify the child")

def matches_attempt(owner, attempt):
    return (owner.get("attempt") == attempt["token"]
            and int(owner["created"]) >= attempt["earliest_ticks"])

def identify(rows, state, owner):
    for role in ("old", "candidate"):
        if rt.same_process(owner, state.get(role, {})):
            return role
        attempt = state.get("attempts", {}).get(role)
        if not attempt or not matches_attempt(owner, attempt):
            continue
        expected = state["old_contract" if role == "old" else "new_contract"]
        column = 2 if role == "old" else 3
        rt.require(all(pin(row[0]) == row[column] for row in rows), "Attempt disagrees with installed files")
        deadline = time.monotonic() + 180
        while time.monotonic() < deadline:
            latest = rt.process()
            rt.require(rt.same_process(owner, latest) and matches_attempt(latest, attempt), "Attempt changed")
            if latest["state"] == "listening":
                rt.check_contract(expected)
                state[role] = latest
                journal(state)
                return role
            time.sleep(1)
        raise TimeoutError("Launch attempt has not acquired the listener")
    raise RuntimeError("Unrecognized process; maintenance retained")

def archive(state, outcome):
    state.update(outcome=outcome, finished_utc=datetime.now(timezone.utc).isoformat())
    journal(state)
    rt.PENDING.rename(rt.STATE / ("sat_instalacao_" + state["id"] + "_" + outcome + ".json"))

def finish_recorded_outcome(rows, state):
    outcome = state["outcome"]
    rt.require(outcome in ("verified", "restored"), "Unrecognized recorded outcome")
    role, column, contract = (("candidate", 3, "new_contract") if outcome == "verified"
                              else ("old", 2, "old_contract"))
    rt.require(all(pin(row[0]) == row[column] for row in rows), "Durable outcome disagrees with files")
    current = rt.process()
    if current["state"] == "absent":
        rt.verify_listener(state[contract], child=launch_recorded(state, role))
    else:
        rt.require(identify(rows, state, current) == role, "Durable outcome disagrees with process")
        rt.verify_listener(state[contract], owner=current)
    archive(state, outcome)

def restore(rows, state, child=None):
    current = rt.process()
    if child is not None and child.poll() is None:
        rt.require(current.get("pid") == child.pid, "Live child has not been identified; maintenance retained")
    if current["state"] != "absent":
        role = identify(rows, state, current)
        current = rt.process()
        rt.require(rt.same_process(current, state[role]), "Recovered process changed")
        if role == "old":
            rt.require(all(pin(d) == before for d, _, before, _ in rows), "Original process with changed files")
            rt.check_contract(state["old_contract"])
            admission = rt.api("atividades").get("quiescing")
            rt.require(type(admission) is bool, "Unknown baseline admission; maintenance retained")
            if not admission:
                rt.verify_listener(state["old_contract"], owner=current)
                archive(state, "restored")
                return
        if current["state"] == "listening":
            rt.drain_and_stop(current, already_quiescing=(role == "old"))
        elif role == "candidate":
            # A slow start may still bind the listener. Never terminate an
            # unattested listener or interrupt admitted work on a racing bind.
            deadline = time.monotonic() + 180
            while time.monotonic() < deadline:
                pending = rt.process()
                if pending["state"] == "absent":
                    break
                rt.require(rt.same_process(current,pending), "Starting candidate changed")
                if pending["state"] == "listening":
                    rt.require(rt.same_process(current, pending), "Startup identity changed")
                    rt.drain_and_stop(pending)
                    break
                time.sleep(1)
        else:
            raise RuntimeError("Unbound process requires reconciliation; maintenance retained")
    rt.require(rt.process()["state"] == "absent", "Cannot restore while a server exists")
    for dest, _, before, after in reversed(rows):
        actual = pin(dest)
        if actual == before:
            continue
        rt.require(actual == after, "Unrecognized target during rollback: " + dest.name)
        if before is None:
            dest.unlink()
        else:
            bak = backup(dest, state)
            saved = bak.read_bytes()
            rt.require(rt.hash_bytes(saved) == before, "Corrupt backup")
            file_cas(dest, after, saved)
    rt.require(all(pin(d) == before for d, _, before, _ in rows), "Rollback pins differ")
    old_child = launch_recorded(state, "old")
    rt.verify_listener(state["old_contract"], child=old_child)
    archive(state, "restored")

def apply(plan_path, plan_hash, rows):
    rt.require(not rt.PENDING.exists(), "A previous transaction needs recovery")
    rt.require(all(pin(d) == before for d, _, before, _ in rows), "Baseline changed")
    manifest_source = rows[-1][1]
    old_contract = rt.identity(rt.MANIFEST.read_bytes())
    new_contract = rt.identity(manifest_source.read_bytes())
    rt.require(old_contract["deployment_id"] == "B21-v413-20261121-R1"
               and new_contract["deployment_id"] == "B21-v413-GPU1"
               and new_contract["canonical_version"] == old_contract["canonical_version"] == "v413",
               "Wrong deployment identity")
    for field in ("um_py_sha256", "seal_sha256"):
        rt.require(old_contract[field] == new_contract[field], "Scientific identity changed")
    owner = rt.process()
    rt.require(owner["state"] == "listening", "Verified original listener required")
    rt.check_contract(old_contract)
    activity = rt.api("atividades")
    rt.require(activity.get("idle") is True and activity.get("active") == []
               and activity.get("quiescing") is False, "Original admission not open and idle")
    state = dict(id=uuid.uuid4().hex, plan=str(plan_path), plan_sha256=plan_hash,
                 old=owner, old_contract=old_contract, new_contract=new_contract)
    for dest, _, before, after in rows:
        if before is not None and before != after:
            saved = dest.read_bytes()
            rt.require(rt.hash_bytes(saved) == before, "Changed before backup")
            publish(backup(dest,state), saved, replace=False)
    journal(state, first=True)
    committed = False
    child = None
    try:
        rt.drain_and_stop(owner)
        for dest, src, before, after in rows:
            if before != after:
                data = src.read_bytes()
                rt.require(rt.hash_bytes(data) == after, "Staged file changed after review")
                file_cas(dest, before, data)
        rt.require(all(pin(d) == after for d, _, _, after in rows), "Installed pins differ")
        child = launch_recorded(state, "candidate")
        rt.verify_listener(new_contract, child=child)
        archive(state, "verified")
        committed = True
    finally:
        if not committed and rt.PENDING.exists():
            durable = json.loads(rt.PENDING.read_bytes())
            if "outcome" in durable:
                finish_recorded_outcome(rows, durable)
            else:
                restore(rows, durable, child)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["apply","recover"])
    parser.add_argument("plan", type=Path)
    parser.add_argument("reviewed_plan_sha256")
    args = parser.parse_args()
    path = confined(WORK, args.plan)
    with rt.start_lock():
        rows = read_plan(path, args.reviewed_plan_sha256, recovery=args.operation == "recover")
        if args.operation == "apply":
            apply(path, args.reviewed_plan_sha256, rows)
        else:
            state = json.loads(rt.PENDING.read_bytes())
            rt.require(state["plan"] == str(path) and state["plan_sha256"] == args.reviewed_plan_sha256
                       and re.fullmatch("[0-9a-f]{32}", state["id"]), "Wrong recovery transaction")
            if "outcome" in state:
                finish_recorded_outcome(rows, state)
            else:
                restore(rows, state)

if __name__ == "__main__":
    main()
