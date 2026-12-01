"""Read-only post-install verification. Usage: python -B verify_installed.py OUTPUT.json"""
import argparse
from datetime import datetime, timezone
import hashlib
import http.client
import json
import math
import os
from pathlib import Path
import subprocess
import sys

W = Path(__file__).resolve().parents[1]
BENCH = Path("C:/IALD/Bancada_Um")
MANIFEST = BENCH / "canonical_contracts.json"
CONFIG = BENCH / "bancada/sat_cuda/config.json"
PLAN = W / "release/R2/PLAN.json"
PLAN_SHA = "ea40aa6c49fd8d45a46e3798d719f8221f403a49f273d2d419aa76a3f1c5d6ca"
BASE_SHA = "7902edcc29ecdb21934b1d6fe1196fcda74a2ae1a92b47c3fd417173224c11f6"
# Digests of the original B21 manifest sections, measured before replacement.
SCIENCE = {
    "canonical": "3171ddace71686e89f65e300ce2d84483654651562b5cd1abb2ef68b6924e697",
    "contracts": "b3db854a09b4f211df92530fcdb5f763b5f920256673881817a19c1254d178fa",
    "sources": "5ac09c081c23856fbf737ddd1a3ea0dfcaa929f1da232f1281edbde7c8dbbbc8",
    "sincronizacao": "6fda16984b716a4c7e6324ee3dd9550548e44225026aa3922bf8face4ba3444e"
}

PROCESS = r'''
$connections = @(Get-NetTCPConnection -State Listen -LocalPort 18777)
if ($connections.Count -ne 1) { throw 'listener count' }
$c = $connections[0]
$p = Get-CimInstance Win32_Process -Filter ("ProcessId=" + [int]$c.OwningProcess)
$owner = Invoke-CimMethod -InputObject $p -MethodName GetOwnerSid
$exe = 'C:\Python314\pythonw.exe'
$script = 'C:\IALD\Bancada_Um\um_bancada.py'
$pattern = '^\s*"?'+[regex]::Escape($exe)+'"?\s+-X\s+utf8(?:\s+-X\s+bancada_launch=[0-9a-f]{32})?\s+"?'+[regex]::Escape($script)+'"?\s*$'
$ok = ($c.LocalAddress -eq '127.0.0.1' -and $p.ExecutablePath -ieq $exe -and
       $p.CommandLine -imatch $pattern -and $owner.ReturnValue -eq 0 -and $owner.Sid -eq $sid)
[ordered]@{ok=$ok; pid=[int]$p.ProcessId; parent_pid=[int]$p.ParentProcessId;
    created_utc=$p.CreationDate.ToUniversalTime().ToString('o'); loopback=($c.LocalAddress -eq '127.0.0.1');
    expected_executable=($p.ExecutablePath -ieq $exe); expected_script=($p.CommandLine -imatch $pattern);
    owner_rotol=($owner.Sid -eq $sid)} | ConvertTo-Json -Compress
'''

SCHEDULER = r'''
function IsRotol([string]$id) {
    if (!$id) { return $false }
    if ($id -match '^S-\d+-') { return $id -eq $sid }
    return ([Security.Principal.NTAccount]::new($id)).Translate([Security.Principal.SecurityIdentifier]).Value -eq $sid
}
$svc = New-Object -ComObject 'Schedule.Service'
$svc.Connect()
$t = $svc.GetFolder('\').GetTask('IALD Bancada Um')
$d = $t.Definition
$trigger = $d.Triggers.Item(1)
$action = $d.Actions.Item(1)
$checks = [ordered]@{
    enabled=[bool]$t.Enabled
    principal_rotol=(IsRotol $d.Principal.UserId)
    interactive_token=($d.Principal.LogonType -eq 3)
    limited=($d.Principal.RunLevel -eq 0)
    single_rotol_logon=($d.Triggers.Count -eq 1 -and $trigger.Type -eq 9 -and $trigger.Enabled -and (IsRotol $trigger.UserId))
    single_expected_action=($d.Actions.Count -eq 1 -and $action.Type -eq 0 -and
        $action.Path -ieq 'C:\Python314\pythonw.exe' -and $action.WorkingDirectory -ieq 'C:\IALD\Bancada_Um' -and
        $action.Arguments -ceq '-I -B -X utf8 "C:\IALD\Bancada_Um\ferramentas\iniciar_persistente.py"')
    ignore_new=($d.Settings.MultipleInstances -eq 2)
}
[ordered]@{ok=($checks.Values -notcontains $false); task='IALD Bancada Um'; checks=$checks} | ConvertTo-Json -Depth 3 -Compress
'''


def utc():
    return datetime.now(timezone.utc).isoformat()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_pin(obj):
    return digest(json.dumps(obj, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":")).encode())


def checked_json(path, pin):
    raw = path.read_bytes()
    if digest(raw) != pin:
        raise ValueError("pin mismatch")
    return json.loads(raw)


def file_check(path, expected, size):
    with path.open("rb") as f:
        actual = hashlib.file_digest(f, "sha256").hexdigest()
        length = os.fstat(f.fileno()).st_size
    return dict(ok=actual == expected and length == size, expected=expected, actual=actual, bytes=length)


def windows(query):
    prefix = """$ErrorActionPreference='Stop'
$sid=([Security.Principal.NTAccount]::new($env:COMPUTERNAME,'rotol')).Translate([Security.Principal.SecurityIdentifier]).Value
"""
    ps = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
    result = subprocess.run([str(ps), "-NoProfile", "-NonInteractive", "-Command", prefix + query],
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=35, check=True,
                            creationflags=subprocess.CREATE_NO_WINDOW)
    return json.loads(result.stdout)


def finite(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("nonfinite health response")
    return number


def health(port, path, validate=None):
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        connection.request("GET", path)
        response = connection.getresponse()
        result = dict(ok=response.status == 200, http=response.status)
        if result["ok"] and validate:
            raw = response.read(1024 * 1024 + 1)
            if len(raw) > 1024 * 1024:
                raise ValueError("oversize health response")
            value = json.loads(raw, parse_float=finite, parse_constant=finite)
            result.update(validate(value))
        return result
    finally:
        connection.close()


def verify(report):
    checks = report["checks"]

    def observe(name, fn, *args):
        try:
            checks[name] = fn(*args)
        except Exception as exc:
            checks[name] = dict(ok=False, error=type(exc).__name__)
        return checks[name]

    plan = checked_json(PLAN, PLAN_SHA)
    baseline = checked_json(W / "BASELINE.json", BASE_SHA)
    files = {Path(row["destination"]): row for row in plan["files"]}
    if len(files) != 10 or len(plan["files"]) != 10:
        raise ValueError("R2 destination count")
    observe("baseline_manifest_link", lambda: {"ok": files[MANIFEST]["before"] == baseline["manifest"]["sha256"]})
    for path, row in files.items():
        observe("installed/" + str(path), file_check, path, row["after"], row["bytes"])
    for row in baseline["files"]:
        path = Path(row["path"])
        if path in files:
            observe("baseline_link/" + str(path), lambda: {"ok": files[path]["before"] == row["sha256"]})
        else:
            observe("preserved/" + str(path), file_check, path, row["sha256"], row["bytes"])

    # Read the expected configuration from pinned staging even if an installed file failed.
    expected = checked_json(Path(files[MANIFEST]["source"]), files[MANIFEST]["after"])
    config = checked_json(Path(files[CONFIG]["source"]), files[CONFIG]["after"])
    def preserved_sections():
        installed = json.loads(MANIFEST.read_bytes())
        pins = {key: json_pin(installed[key]) for key in SCIENCE}
        return dict(ok=pins == SCIENCE, observed=pins, expected=SCIENCE)
    observe("preserved_manifest_sections", preserved_sections)

    identity = dict(canonical_version=expected["canonical"]["version"], deployment_id=expected["deployment_id"],
                    canonical_manifest_sha256=files[MANIFEST]["after"], um_py_sha256=expected["canonical"]["script"]["sha256"],
                    seal_sha256=expected["canonical"]["seal"]["sha256"])
    def contracts(body):
        actual = {k: body.get(k) for k in identity}
        contracts_sha = json_pin(body.get("contracts"))
        return dict(ok=body.get("ok") is True and actual == identity and contracts_sha == SCIENCE["contracts"],
                    identity=actual, contracts_sha256=contracts_sha)
    def status(body):
        delivered = contracts(body["canonical_at_delivery"])
        stable = {k: body.get(k) for k in ("mode", "origin", "pci", "policy_sha256", "dll_sha256", "evidence")}
        expected_policy = {k: config[k] for k in ("mode", "origin", "pci", "dll_sha256", "evidence")}
        expected_policy["policy_sha256"] = files[CONFIG]["after"]
        return dict(ok=body.get("ok") is True and delivered["ok"] and stable == expected_policy,
                    delivered=delivered, policy_matches=stable == expected_policy, policy_sha256=body.get("policy_sha256"))
    def activities(body):
        active = body.get("active")
        # A busy, consistent snapshot is valid for this passive health check.
        valid = isinstance(active, list) and body.get("idle") is (not active) and body.get("quiescing") is False
        return dict(ok=valid, idle=body.get("idle"), quiescing=body.get("quiescing"),
                    active_count=len(active) if isinstance(active, list) else None)

    first = observe("process_before", windows, PROCESS)
    for path, validator in (("/api/contratos", contracts), ("/api/sat/status", status), ("/api/atividades", activities)):
        observe("18777" + path, health, 18777, path, validator)
    last = observe("process_after", windows, PROCESS)
    checks["same_listener_process"] = dict(ok=first["ok"] and last["ok"] and all(
        first[k] == last[k] for k in ("pid", "created_utc")))
    for port, path in ((8082, "/login"), (8081, "/health"), (18081, "/health")):
        observe(f"{port}{path}", health, port, path)
    observe("scheduler", windows, SCHEDULER)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New JSON receipt in the mission workspace")
    path = (W / parser.parse_args().output).resolve()
    if not path.is_relative_to(W) or path.suffix.lower() != ".json":
        parser.error("Use a new JSON output file inside the mission workspace")
    report = dict(status="FAIL", started_utc=utc(), plan="release/R2/PLAN.json", plan_sha256=PLAN_SHA,
                  baseline_sha256=BASE_SHA, checks={},
                  scope="Installed bytes, passive HTTP, listener identity and logon registration. No reboot test.")
    with path.open("x", encoding="utf-8") as out:
        try:
            verify(report)
            if report["checks"] and all(r["ok"] is True for r in report["checks"].values()):
                report["status"] = "PASS"
        except Exception as exc:
            report["error"] = type(exc).__name__
        finally:
            report["finished_utc"] = utc()
            json.dump(report, out, ensure_ascii=False, indent=2, allow_nan=False)
    print(report["status"], path)
    sys.exit(0 if report["status"] == "PASS" else 1)
