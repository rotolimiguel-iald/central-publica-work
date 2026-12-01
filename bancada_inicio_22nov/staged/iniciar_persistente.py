"""Guarded Bancada startup for rotol. Also imported by the offline deployment tool."""
import contextlib
import ctypes
import hashlib
import json
import msvcrt
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(r"C:\IALD\Bancada_Um")
STATE = ROOT / "estado"
SERVER = ROOT / "um_bancada.py"
PYW = Path(r"C:\Python314\pythonw.exe")
MANIFEST = ROOT / "canonical_contracts.json"
PENDING = STATE / "sat_instalacao_pendente.json"
PS = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"

# Only the fixed server may be stopped. Hold its kernel handle across the final
# CIM/listener check. No command lines or other processes are returned.
INSPECT = r"""
$ErrorActionPreference='Stop'
function Snapshot {
    $listeners=@(Get-NetTCPConnection -State Listen | Where-Object LocalPort -eq 18777)
    $rows=@(Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='pythonw.exe'" |
        Where-Object { $_.CommandLine -match '(?i)(?:^|[\\/"\s])um_bancada\.py(?:"|\s|$)' })
    if (!$listeners.Count -and !$rows.Count) {return @{state='absent'}}
    if ($listeners.Count -gt 1 -or $rows.Count -ne 1) {throw 'Ambiguous listener or server'}
    $p=$rows[0]
    $exe='C:\Python314\pythonw.exe'
    $script='C:\IALD\Bancada_Um\um_bancada.py'
    $allowed='(?i)^\s*"?'+[regex]::Escape($exe)+'"?\s+-X\s+utf8(?:\s+-X\s+bancada_launch=([0-9a-f]{32}))?\s+"?'+[regex]::Escape($script)+'"?\s*$'
    $match=[regex]::Match($p.CommandLine,$allowed)
    if ($p.ExecutablePath -ine $exe -or !$match.Success) {throw 'Foreign server identity'}
    $owner=(Invoke-CimMethod -InputObject $p -MethodName GetOwnerSid)
    if ($owner.ReturnValue -ne 0 -or $owner.Sid -ne [Security.Principal.WindowsIdentity]::GetCurrent().User.Value) {throw 'Foreign process owner'}
    $status='starting'
    if ($listeners.Count) {
        if ($listeners[0].LocalAddress -ne '127.0.0.1' -or $listeners[0].OwningProcess -ne $p.ProcessId) {throw 'Foreign listener'}
        $status='listening'
    }
    return @{state=$status;pid=[int]$p.ProcessId;created=$p.CreationDate.ToUniversalTime().Ticks.ToString();attempt=$match.Groups[1].Value}
}
$r=Snapshot
if ($env:BANCADA_HELPER_ACTION -eq 'stop') {
    if ($r.state -ne 'listening' -or $r.pid -ne [int]$env:BANCADA_HELPER_PID -or $r.created -ne $env:BANCADA_HELPER_CREATED) {throw 'Server changed'}
    $bound=[Diagnostics.Process]::GetProcessById($r.pid)
    try {
        $null=$bound.Handle
        $again=Snapshot
        if ($again.state -ne 'listening' -or $again.pid -ne $r.pid -or $again.created -ne $r.created -or $bound.HasExited) {throw 'Stale process handle'}
        $bound.Kill()
        if (!$bound.WaitForExit(15000)) {throw 'Server did not exit'}
    } finally {$bound.Dispose()}
}
$r | ConvertTo-Json -Compress
"""

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


@contextlib.contextmanager
def startup_step(name):
    try:
        yield
    except Exception as exc:
        if not hasattr(exc, "bancada_step"):
            exc.bancada_step = name
        raise

class JobBasicLimits(ctypes.Structure):
    _fields_ = [("process_time", ctypes.c_longlong), ("job_time", ctypes.c_longlong),
                ("flags", ctypes.c_ulong), ("min_ws", ctypes.c_size_t),
                ("max_ws", ctypes.c_size_t), ("active", ctypes.c_ulong),
                ("affinity", ctypes.c_size_t), ("priority", ctypes.c_ulong),
                ("scheduling", ctypes.c_ulong)]

class JobExtendedLimits(ctypes.Structure):
    _fields_ = [("basic", JobBasicLimits), ("io", ctypes.c_ulonglong * 6),
                ("process_memory", ctypes.c_size_t), ("job_memory", ctypes.c_size_t),
                ("peak_process_memory", ctypes.c_size_t), ("peak_job_memory", ctypes.c_size_t)]

@startup_step("launch.job_policy")
def launch_flags():
    flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    in_job = ctypes.c_int()
    if not k32.IsProcessInJob(ctypes.c_void_p(-1), None, ctypes.byref(in_job)):
        raise ctypes.WinError(ctypes.get_last_error())
    if in_job.value:
        limits = JobExtendedLimits()
        if not k32.QueryInformationJobObject(None, 9, ctypes.byref(limits), ctypes.sizeof(limits), None):
            raise ctypes.WinError(ctypes.get_last_error())
        policy = limits.basic.flags
        if policy & 0x1000:  # SILENT_BREAKAWAY_OK: Windows detaches automatically.
            return flags
        if policy & 0x0800:  # BREAKAWAY_OK: requesting it is permitted.
            return flags | subprocess.CREATE_BREAKAWAY_FROM_JOB
        # The measured Scheduler job has flags=0 and its child survives task exit.
        # Do not claim survival for a job explicitly configured to kill on close.
        require(not policy & 0x2000, "Job kills children on close and forbids breakaway")
    return flags

@contextlib.contextmanager
def start_lock():
    # Persistent lock file, process-owned byte lock released by Windows on exit.
    with (STATE / "bancada_inicio.lock").open("a+b") as handle:
        handle.seek(0)
        msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        try:
            yield
        finally:
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)

@startup_step("process.inspect")
def process(stop=None):
    env = dict(os.environ, BANCADA_HELPER_ACTION="inspect")
    if stop:
        env.update(BANCADA_HELPER_ACTION="stop", BANCADA_HELPER_PID=str(stop["pid"]),
                   BANCADA_HELPER_CREATED=stop["created"])
    result = subprocess.run([str(PS), "-NoProfile", "-NonInteractive", "-Command", INSPECT],
                            env=env, capture_output=True, timeout=50, creationflags=subprocess.CREATE_NO_WINDOW)
    require(result.returncode == 0, "Windows could not verify exclusive process and listener")
    return json.loads(result.stdout)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def api(route, *, post=False):
    req = urllib.request.Request("http://127.0.0.1:18777/api/" + route,
                                 data=b"{}" if post else None,
                                 headers={"Content-Type": "application/json"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(req, timeout=10) as reply:
        require(reply.status == 200, "Unexpected HTTP status")
        return json.load(reply)

def identity(data):
    manifest = json.loads(data)
    canonical = manifest["canonical"]
    return dict(canonical_version=canonical["version"], deployment_id=manifest["deployment_id"],
                canonical_manifest_sha256=hash_bytes(data), um_py_sha256=canonical["script"]["sha256"],
                seal_sha256=canonical["seal"]["sha256"])

@startup_step("verify.contract")
def check_contract(expected):
    response = api("contratos")
    require(response.get("ok") is True and all(response.get(k) == v for k,v in expected.items()),
            "Served contract mismatch")

def same_process(first, second):
    return all(first.get(k) == second.get(k) for k in ("pid", "created")) and "pid" in first

def drain_and_stop(owner, *, already_quiescing=False):
    current = process()
    require(current["state"] == "listening" and same_process(current, owner), "Changed before quiesce")
    # Treat a lost POST response as uncertain. Only a subsequent idle and
    # quiescing read under the original identity allows stopping the process.
    if not already_quiescing:
        api("maintenance/quiesce", post=True)
    deadline = time.monotonic() + 180
    while time.monotonic() < deadline:
        state = api("atividades")
        require(state.get("quiescing") is True, "Admission is open")
        if state.get("idle") is True and state.get("active") == []:
            process(stop=owner)
            require(process()["state"] == "absent", "Server or listener survived stop")
            return
        time.sleep(1)
    raise TimeoutError("Timed out draining; retain maintenance record and reconcile")

@startup_step("launch.prepare")
def launch(attempt=None):
    require(process()["state"] == "absent", "Server already present")
    env = {k:v for k,v in os.environ.items() if not k.upper().startswith("PYTHON")
           and k.upper() != "CUDA_VISIBLE_DEVICES"}
    # A new release uses its own bytecode location even for same-size replacements.
    env["PYTHONPYCACHEPREFIX"] = str(STATE / "pycache_persistente" / hash_bytes(MANIFEST.read_bytes()))
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    flags = launch_flags()
    args = [str(PYW), "-X", "utf8"]
    if attempt is not None:
        require(re.fullmatch("[0-9a-f]{32}", attempt), "Invalid launch attempt")
        args.extend(["-X", "bancada_launch=" + attempt])
    with startup_step("launch.logs"), (STATE/"servidor.log").open("ab") as out, (STATE/"servidor_erros.log").open("ab") as err:
        with startup_step("launch.create_process"):
            return subprocess.Popen([*args, str(SERVER)], cwd=ROOT, env=env,
                                    stdin=subprocess.DEVNULL, stdout=out, stderr=err, creationflags=flags)

@startup_step("verify.listener")
def verify_listener(expected, *, child=None, owner=None, check_admission=True):
    deadline = time.monotonic() + 180
    observed = owner
    while time.monotonic() < deadline:
        if child is not None:
            require(child.poll() is None, "Launched server exited")
        current = process()
        if child is not None and current["state"] == "absent":
            time.sleep(1)
            continue
        require(current["state"] != "absent", "Expected process is absent")
        if child is not None:
            require(current["pid"] == child.pid, "Listener is not the launched process")
        if observed is None:
            observed = current
        require(same_process(observed, current), "PID or creation time changed")
        if current["state"] == "listening":
            check_contract(expected)
            if check_admission:  # Deployment guard; logon health uses contratos only.
                require(api("atividades").get("quiescing") is False, "Admission remains closed")
            again = process()
            require(again["state"] == "listening" and same_process(current, again), "Listener changed during health check")
            return again
        time.sleep(1)
    raise TimeoutError("Server has not bound its listener")

def ensure():
    with startup_step("startup.lock"), start_lock():
        with startup_step("startup.manifest"):
            require(not PENDING.exists(), "Maintenance pending")
            expected = identity(MANIFEST.read_bytes())
        current = process()
        if current["state"] == "absent":
            verify_listener(expected, child=launch(), check_admission=False)
        else:
            verify_listener(expected, owner=current, check_admission=False)
        with startup_step("startup.maintenance"):
            require(not PENDING.exists(), "Maintenance appeared during startup")

if __name__ == "__main__":
    try:
        ensure()
    except Exception as exc:
        with (STATE/"servidor_erros.log").open("a", encoding="utf8") as f:
            print(time.strftime("%Y-%m-%d %H:%M:%S"), "iniciar_persistente:", "step=" + getattr(exc, "bancada_step", "startup"),
                  type(exc).__name__, "winerror=" + str(getattr(exc, "winerror", None)), str(exc)[:180], file=f)
        sys.exit(1)
