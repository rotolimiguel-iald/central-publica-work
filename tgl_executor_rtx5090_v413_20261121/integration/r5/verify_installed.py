"""Verify installed GPU3 bytes, loopback HTTP, listener and logon task. GET only."""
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

W = Path(__file__).resolve().parents[2]
EXPERIMENT = "R5_SHARED_DESKTOP_H8"
CELLS = {"n25_unique","n31_unique"}
BENCH = Path("C:/IALD/Bancada_Um")
MANIFEST = BENCH / "canonical_contracts.json"
CONFIG = BENCH / "bancada/sat_cuda/config.json"
PLAN = W / "release/PLAN.json"
DOCS = CONFIG.parent / "tgl_executor_v413"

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


def require(condition, message):
    if not condition:
        raise ValueError(message)


def release_inputs(plan_sha):
    plan = checked_json(PLAN, plan_sha)
    winners = plan["qualified_cells"]
    require(plan.get("experiment") == EXPERIMENT and plan["deployment_id"] == "B21-v413-GPU3"
            and isinstance(winners,list) and len(winners) == 2 and set(winners) == CELLS, "Expected qualified GPU3 R5 plan")
    baseline = checked_json(W/"BASELINE.json", plan["evidence"]["BASELINE.json"])
    require(baseline["deployment_id"] == "B21-v413-GPU2", "Unexpected baseline")
    old = {}
    for row in baseline["files"]:
        path = Path(row["path"])
        require(old.setdefault(path,row) == row, "Divergent duplicate baseline entry")
    rows = {Path(r["destination"]):r for r in plan["files"]}
    wanted = {MANIFEST, BENCH/"um_bancada.py", BENCH/"bancada/sat_exact.py",
              DOCS/"BINDING.json", DOCS/"LEITURA.md", DOCS/"ENERGY_SUMMARY.json"}
    require(set(rows) == wanted and len(wanted) == len(plan["files"]), "Unexpected destination set")
    for path,row in rows.items():
        require(row["before"] == (old[path]["sha256"] if path in old else None), "Wrong baseline link")
    require(old[MANIFEST]["sha256"] == plan["previous_manifest_sha256"], "Wrong previous manifest")
    return plan, old, rows


def evidence_file(plan, relative, expected):
    names = [name for name in plan["evidence"] if name.replace("\\","/") == relative]
    require(len(names) == 1 and plan["evidence"][names[0]] == expected, "Missing or ambiguous plan pin: " + relative)
    path = W / relative
    require(path.resolve(strict=True) == W.resolve() / relative, "Redirected evidence: " + relative)
    return path


def checked_file(path,expected):
    with path.open("rb") as stream:
        require(hashlib.file_digest(stream,"sha256").hexdigest() == expected, "Evidence bytes differ: " + path.name)


def r5_result(plan,summary,extension):
    previous = plan["previous_trial"]
    require(plan["experiment"] == summary["experiment"] == extension["experiment"] == EXPERIMENT
            and previous == summary["previous_trial"] == extension["previous_trial"]
            and previous["experiment"] == "R4" and previous["status"] == "NOT_APPROVED_FOR_ACTIVATION",
            "Experiment or R4 disposition differs")
    require(summary["schema"] == 5 and summary["deployment"] == plan["deployment_id"] and
            summary["horizon"] == 8 and summary["complete_triples_per_cell"] == 20, "Wrong R5 summary")
    require(summary["result_path"] == "energy_control/RESULT.json" and
            summary["raw_evidence"] == "energy_control/TIMINGS.jsonl" and
            previous["observation_path"] == "energy/CONCURRENT_GUI_OBSERVATION.json", "Wrong experiment evidence path")
    result_sha, freeze_sha, raw_sha = (summary[key] for key in ("result_sha256","freeze_sha256","raw_sha256"))
    outcome = checked_json(evidence_file(plan,summary["result_path"],result_sha),result_sha)
    freeze = checked_json(evidence_file(plan,"energy_control/FROZEN.json",freeze_sha),freeze_sha)
    checked_file(evidence_file(plan,summary["raw_evidence"],raw_sha),raw_sha)
    for name,sha in ((previous["observation_path"],previous["observation_sha256"]),
                     ("energy/FROZEN_R4.json",previous["freeze_sha256"])):
        checked_file(evidence_file(plan,name,sha),sha)
    protocol_name = "review/ENERGY_CONTROL_HARNESS_REVIEW_R5.json"
    protocol_sha = plan["evidence"][str(Path(protocol_name))]
    protocol = checked_json(evidence_file(plan,protocol_name,protocol_sha),protocol_sha)
    require(protocol["status"] == "PASS_CPU_R5_PARA_FREEZE" and
            protocol["sha256_freeze_especificado"] == outcome["freeze"] == freeze_sha and
            outcome["schema"] == freeze["schema"] == 5 and outcome["raw"] == raw_sha and freeze["horizon"] == 8 and
            previous["freeze_sha256"] == protocol["r4_freeze_sha256"] == freeze["r4_freeze_sha256"] == summary["r4_freeze_sha256"]
            and protocol["criterio"] == freeze["criterion"] == summary["criterion"], "R5 freeze or raw chain differs")
    require(set(outcome["cells"]) == CELLS and outcome["cells"] == summary["cells"] and
            all(c["exact_completed_triples"]==20 for c in outcome["cells"].values()), "Incomplete R5 cell evidence")
    return outcome,result_sha


def installed_identity(plan, old, rows):
    manifest = checked_json(MANIFEST, rows[MANIFEST]["after"])
    require(manifest["deployment_id"] == plan["deployment_id"] and manifest["canonical"]["version"] == "v413",
            "Installed canonical identity differs")
    for field in ("script","seal"):
        item = manifest["canonical"][field]
        require(old[Path(item["path"])]["sha256"] == item["sha256"], "Science baseline mismatch")
    require(all(json_pin(manifest[k]) == sha for k,sha in SCIENCE.items()), "Scientific sections differ")
    code = {BENCH/entry["path"]:entry for entry in manifest["code"]}
    require(len(code) == len(manifest["code"]), "Duplicate code entry")
    for path,row in rows.items():
        if path != MANIFEST:
            require((code[path]["sha256"],code[path]["bytes"]) == (row["after"],row["bytes"]), "Manifest code differs")
    summary = checked_json(DOCS/"ENERGY_SUMMARY.json",rows[DOCS/"ENERGY_SUMMARY.json"]["after"])
    extension = manifest["extensions"]["tgl_executor_gpu3"]
    outcome,result_sha = r5_result(plan,summary,extension)
    # Promotion criteria belong to the reviewed builder. Verify its decision and installed evidence bytewise.
    winners = sorted(plan["qualified_cells"])
    basis = plan["qualification_basis"]
    require(basis == "eligible_for_runtime_review" and basis == extension["runtime"]["qualification_basis"] and
            winners == sorted(k for k,c in outcome["cells"].items() if c.get(basis) is True),
            "Runtime eligibility differs from the reviewed result")
    reviews = [Path(name).as_posix() for name,sha in plan["evidence"].items()
               if Path(name).parent == Path("review") and sha == summary["review_sha256"]]
    require(len(reviews)==1 and set(winners).issubset(outcome["cells"]), "Unbound approval or missing cell")
    review = checked_json(evidence_file(plan,reviews[0],summary["review_sha256"]),summary["review_sha256"])
    judgement = review.get("status",review.get("parecer",""))
    approved_cells = review.get("qualified_cells")
    require((judgement == "PASS" or judgement.startswith("PASS_")) and review.get("approve_generic_candidate") is True
            and review["result_sha256"] == result_sha and isinstance(approved_cells,list)
            and len(approved_cells) == len(winners) and all(cell in approved_cells for cell in winners),
            "Installed release differs from final result review")
    require(extension["previous_manifest_sha256"] == plan["previous_manifest_sha256"]
            and extension["energy"]["sha256"] == rows[DOCS/"ENERGY_SUMMARY.json"]["after"]
            and extension["energy"]["result_sha256"] == summary["result_sha256"] == result_sha
            and sorted(extension["runtime"]["qualified_cells"]) == sorted(summary["qualified_cells"]) == winners,
            "Installed disposition differs from reviewed plan")
    cfg = checked_json(CONFIG,old[CONFIG]["sha256"])
    policy_path = CONFIG.with_name("expanded_policy.json")
    policy = checked_json(policy_path,old[policy_path]["sha256"])
    require(cfg["calibration"] == {"file":policy_path.name,"sha256":old[policy_path]["sha256"]}
            and cfg["dll_sha256"] == policy["dll_sha256"] and all(
                old[CONFIG.with_name(name)]["sha256"] == sha for name,sha in cfg["dll_sha256"].items()),
            "GPU2 policy or DLL binding differs")
    identity = dict(deployment_id=manifest["deployment_id"],canonical_version=manifest["canonical"]["version"],
                    canonical_manifest_sha256=rows[MANIFEST]["after"],um_py_sha256=manifest["canonical"]["script"]["sha256"],
                    seal_sha256=manifest["canonical"]["seal"]["sha256"])
    return identity, cfg, old[CONFIG]["sha256"], len(policy["rules"])


def contracts(body,identity):
    return (body.get("ok") is True and all(body.get(k)==v for k,v in identity.items())
            and json_pin(body.get("contracts")) == SCIENCE["contracts"])


def check_status(body,state):
    identity,cfg,config_sha,rule_count = state
    return (body.get("ok") is True and contracts(body["canonical_at_delivery"],identity)
            and body["policy_sha256"] == config_sha and body["mode"] == cfg["mode"] == "auto"
            and body["origin"] == cfg["origin"] and body["pci"] == cfg["pci"] and body["dll_sha256"] == cfg["dll_sha256"]
            and body["evidence"] == {**cfg["evidence"],"expanded":cfg["calibration"]}
            and tuple(body["limits"][k] for k in ("n_max","max_formulas","approved_cells")) == (31,1024,rule_count)
            and "host_preparation" not in body)


def verify(report):
    plan,old,rows = release_inputs(report["plan_sha256"])
    checks = report["checks"]
    for path in old.keys() | rows.keys():
        if path in rows:
            row = rows[path]
            checks[str(path)] = file_check(path,row["after"],row["bytes"])
        else:
            checks[str(path)] = file_check(path,old[path]["sha256"],old[path]["bytes"])
    state = installed_identity(plan,old,rows)
    checks["manifest"] = dict(ok=True, identity=state[0], qualified_cells=plan["qualified_cells"])
    first = checks["listener_before"] = windows(PROCESS)
    checks["contracts"] = health(18777,"/api/contratos",lambda b:dict(ok=contracts(b,state[0])))
    checks["sat_status"] = health(18777,"/api/sat/status",lambda b:dict(ok=check_status(b,state)))
    def activities(b):
        active = b["active"]
        return dict(ok=isinstance(active,list) and b["idle"] is (not active) and b["quiescing"] is False,
                    idle=b["idle"],quiescing=b["quiescing"])
    checks["activities"] = health(18777,"/api/atividades",activities)
    last = checks["listener_after"] = windows(PROCESS)
    checks["same_listener"] = dict(ok=first["ok"] and last["ok"] and all(first[k]==last[k] for k in ("pid","created_utc")))
    checks["scheduler"] = windows(SCHEDULER)
    for port,path in ((8082,"/login"),(8081,"/health"),(18081,"/health")):
        checks[str(port)] = health(port,path)
    require(all(check["ok"] is True for check in checks.values()), "Installed verification failed")


def run_cli(action,description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("output",type=Path)
    parser.add_argument("--plan-sha256",required=True)
    args = parser.parse_args()
    path = (W/args.output).resolve()
    if not path.is_relative_to(W) or path.suffix.lower() != ".json":
        parser.error("Expected a new JSON receipt under the mission root")
    report = dict(status="FAIL",started_utc=utc(),plan_sha256=args.plan_sha256,checks={})
    with path.open("x",encoding="utf-8") as receipt:
        try:
            action(report)
            report["status"] = "PASS"
        except Exception as exc:
            report["error"] = str(exc) if isinstance(exc, ValueError) else type(exc).__name__
        finally:
            report["finished_utc"] = utc()
            json.dump(report,receipt,ensure_ascii=False,indent=2,allow_nan=False)
    print(report["status"],path)
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(run_cli(verify,__doc__))


