# -*- coding: utf-8 -*-
"""rodada_v414.py -- the single complete run of v414 (contract R1, section 4.2).

usage: python -X utf8 rodada_v414.py --revisao REVISAO_APROVADA_v414.json
Refuses without the third-party approval pinned to the candidate's sha256 and to the frozen review manifest, and without the author's word on the
page. Stops the native model server the house way: the scheduled task (its state must read stopped), then one observation of the port owner (PID,
name, executable) validated against the identity observed by THIS execution, then the house stop script, which ends the owner of the port (it takes
no PID; the window between the observation and the script is declared). The marker of an earlier run only says what to restore; it never authorizes
a stop. No sweep by name. Every query distinguishes a failed reading from an empty one. The run's whole process tree lives in a
Windows job object (placed before the One; ended and counted as a whole; killed on close). The server is restored at the end whatever
happens. The closing guards every step and decides the effective code once; the run record (RODADA_v414_<id>.json) is written first,
then the launcher's line, last in the run's stdout: LANCADOR_RC=<code> RODADA_ID=<id>.
"""
import argparse
import ctypes
import re
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from ctypes import wintypes

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = r"C:\t\k414c\rodada"
CAND = r"C:\t\k414c\candidato_r10\um.py"      # R11 changed only the launch chain; the program is the R10 bytes
STOP = r"C:\IALD\projetos_pyhton\IALD\stop_iald_llama.ps1"
TASK = "IALD Llama Server"
MARK = os.path.join(HERE, "SERVIDOR_PARADO_PELA_RODADA_v414.json")
LOG = os.path.join(HERE, "rodada_v414_lancador.log")
STALL_S = 9 * 3600             # no new line for longer than the longest silent phase (the build: up to 6 h); the Lean bench now prints per control
CEILING_S = 48 * 3600          # above the summed code budgets (3 x 8 h of kernel, 13 h of Lean bench); only against a hang
PAGE = [os.path.join(HERE, "o_que_fica_claro_v414", n) for n in ("O_QUE_FICA_CLARO_v414_R10.md", "O_QUE_FICA_CLARO_v414_R10_en.md")]
CHAIN = ["CANDIDATO_v414.json", "MANIFESTO_DADO_DA_RODADA_v414.json", "rodada_v414.py", "conferir_pos_rodada_v414.py"]   # revalidated against the frozen review manifest
LAKE_MANIFEST = r"C:\t\k414c\final\lake-manifest.json"   # the sandbox kernel, byte-equal to what the candidate embeds
NATIVE = "llama-server"
MARKED = {}
TEX = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto_pt.tex"   # read only: the preamble for the probe
MIN_FREE_VRAM_MIB = 27000


LOG_FAILED = []    # a log line that could not be written makes the launcher's exit nonzero (internal failure), never a crash


def log(msg):
    line = "%s %s" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg)
    try:
        print(line, flush=True)
    except Exception:
        pass
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception as e:
        LOG_FAILED.append(repr(e))


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def load_json(p):
    """Read once: the hash and the parsed object come from the very same bytes."""
    b = rd(p)
    return hashlib.sha256(b).hexdigest(), json.loads(b.decode("utf-8"))


def write_json_atomic(p, obj):
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(p + ".tmp", p)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 22), b""):
            h.update(ch)
    return h.hexdigest()


def ps(cmd, timeout=120):
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", cmd], capture_output=True, timeout=timeout)
    return r.returncode, r.stdout.decode("utf-8", "replace").strip()


# The run's whole process tree lives in a Windows job object: the program is placed in it before it receives the One (it
# reads the One before it creates any process), every descendant inherits it, TerminateJobObject ends all of them (even a
# grandchild whose parent already exited), and the job counts the live ones. KILL_ON_JOB_CLOSE: nothing of the run outlives
# the launcher. No sweep by name; no taskkill.
class _IoCounters(ctypes.Structure):
    _fields_ = [(n, ctypes.c_ulonglong) for n in ("ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
                                                    "ReadTransferCount", "WriteTransferCount", "OtherTransferCount")]


class _BasicLimit(ctypes.Structure):
    _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong), ("PerJobUserTimeLimit", ctypes.c_longlong), ("LimitFlags", wintypes.DWORD),
                ("MinimumWorkingSetSize", ctypes.c_size_t), ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD), ("SchedulingClass", wintypes.DWORD)]


class _ExtendedLimit(ctypes.Structure):
    _fields_ = [("BasicLimitInformation", _BasicLimit), ("IoInfo", _IoCounters), ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t), ("PeakJobMemoryUsed", ctypes.c_size_t)]


class _Accounting(ctypes.Structure):
    _fields_ = [("TotalUserTime", ctypes.c_longlong), ("TotalKernelTime", ctypes.c_longlong), ("ThisPeriodTotalUserTime", ctypes.c_longlong),
                ("ThisPeriodTotalKernelTime", ctypes.c_longlong), ("TotalPageFaultCount", wintypes.DWORD), ("TotalProcesses", wintypes.DWORD),
                ("ActiveProcesses", wintypes.DWORD), ("TotalTerminatedProcesses", wintypes.DWORD)]


def _k32():
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateJobObjectW.restype, k.CreateJobObjectW.argtypes = wintypes.HANDLE, [ctypes.c_void_p, ctypes.c_wchar_p]
    k.SetInformationJobObject.restype = wintypes.BOOL
    k.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
    k.AssignProcessToJobObject.restype, k.AssignProcessToJobObject.argtypes = wintypes.BOOL, [wintypes.HANDLE, wintypes.HANDLE]
    k.TerminateJobObject.restype, k.TerminateJobObject.argtypes = wintypes.BOOL, [wintypes.HANDLE, wintypes.UINT]
    k.QueryInformationJobObject.restype = wintypes.BOOL
    k.QueryInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD, ctypes.c_void_p]
    k.CloseHandle.restype, k.CloseHandle.argtypes = wintypes.BOOL, [wintypes.HANDLE]
    return k


def job_create():
    """A job object for the run's tree, with KILL_ON_JOB_CLOSE; None on any failure (the launcher then refuses, code 20)."""
    try:
        k = _k32()
        h = k.CreateJobObjectW(None, None)
        if not h:
            return None
        info = _ExtendedLimit()
        info.BasicLimitInformation.LimitFlags = 0x2000          # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        if not k.SetInformationJobObject(h, 9, ctypes.byref(info), ctypes.sizeof(info)):   # JobObjectExtendedLimitInformation
            k.CloseHandle(h)
            return None
        return h
    except Exception:
        return None


def job_assign(job, proc):
    try:
        return bool(_k32().AssignProcessToJobObject(job, int(proc._handle)))
    except Exception:
        return False


def job_active(job):
    """Live processes in the job; None when it cannot be read (never zero on error)."""
    try:
        info = _Accounting()
        if not _k32().QueryInformationJobObject(job, 1, ctypes.byref(info), ctypes.sizeof(info), None):   # JobObjectBasicAccountingInformation
            return None
        return int(info.ActiveProcesses)
    except Exception:
        return None


def job_terminate(job):
    try:
        return bool(_k32().TerminateJobObject(job, 1))
    except Exception:
        return False


def job_close(job):
    try:
        return bool(_k32().CloseHandle(job))
    except Exception:
        return False


# Every query lists the whole set (all listeners, all processes, all tasks) and filters it, so that "nothing matches" is an
# empty list and never an error; any error at all is 'ERRO' and reads as None (a failed reading), never as free or gone.
_LISTENERS = "@(Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -eq 8081 })"


def listening():
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { '#' + %s.Count } catch { 'ERRO'; exit 1 }" % _LISTENERS)
    return (o != "#0") if rc == 0 and re.fullmatch(r"#\d+", o) else None


def servers():
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { '#' + @(Get-Process | Where-Object { $_.ProcessName -eq '%s' }).Count } "
               "catch { 'ERRO'; exit 1 }" % NATIVE)
    return int(o[1:]) if rc == 0 and re.fullmatch(r"#\d+", o) else None


def pid_alive(pid):
    """True alive, False gone, None unreadable (which never counts as gone)."""
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { '#' + @(Get-Process | Where-Object { $_.Id -eq %d }).Count } catch { 'ERRO'; exit 1 }"
               % int(pid))
    return {"#0": False, "#1": True}.get(o) if rc == 0 else None


def task_state():
    """The scheduled task's state ('Running', 'Ready', ..., or 'ABSENT'); None when it cannot be read."""
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { $t = @(Get-ScheduledTask | Where-Object { $_.TaskName -eq '%s' }); "
               "if ($t.Count -eq 0) { '#ABSENT' } elseif ($t.Count -eq 1) { '#' + $t[0].State } else { 'ERRO'; exit 1 } } "
               "catch { 'ERRO'; exit 1 }" % TASK)
    st = o[1:] if rc == 0 and re.fullmatch(r"#[A-Za-z]+", o) else None
    return st if st in TASK_STATES else None     # 'Unknown' or anything else is an inconclusive reading


TASK_STATES = ("Ready", "Running", "Disabled", "Queued", "ABSENT")


def owners():
    """One query: (pid, name, path) of every process listening on 8081; [] when the port has no owner; None when it
    cannot be read. Any error is a failed reading, never an empty one."""
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { $c = %s; "
               "'#' + ((@($c | ForEach-Object { $p = Get-Process -Id $_.OwningProcess; '{0}*{1}*{2}' -f $p.Id, $p.ProcessName, $p.Path }) "
               "| Sort-Object -Unique) -join '|') } catch { 'ERRO'; exit 1 }" % _LISTENERS)
    if rc != 0 or not o.startswith("#"):
        return None
    rows = []
    for x in o[1:].split("|"):
        if x:
            pid, name, path = (x.split("*") + ["", "", ""])[:3]
            rows.append((pid, name, path))
    return rows


EXPECTED = {}   # the identity observed by THIS execution at the port: the only thing that authorizes a stop
RESTORE = {}    # what to restart at the end: the observed executable, or the one an earlier run's marker names (restoration only)


def native_identity(o, pid=None):
    """Pure check of ONE observation: every owner is the native executable (the one observed by this execution, once known)
    and, if asked, the observed PID."""
    if o is None:
        return False
    if not all(name == NATIVE and path and path.lower().endswith(NATIVE + ".exe") for _, name, path in o):
        return False
    if EXPECTED.get("path") and {path for _, _, path in o} != {EXPECTED["path"]}:
        return False
    return pid is None or {p for p, _, _ in o} == {pid}


def article_compiles():
    """Both passes of the sealed article, as the program compiles it, in a scratch folder (read only on the source)."""
    d = tempfile.mkdtemp(prefix="tex_artigo_v414_")
    src = os.path.dirname(TEX)
    shutil.copyfile(TEX, os.path.join(d, "a.tex"))
    for f in os.listdir(src):
        if f.startswith("fig_") and f.endswith((".pdf", ".png")):
            shutil.copyfile(os.path.join(src, f), os.path.join(d, f))
    for _ in range(2):
        cmd = tex_cmd("a.tex")
        if cmd is None:
            return False
        r = subprocess.run(cmd, cwd=d, capture_output=True, timeout=180)
        if r.returncode != 0:
            return False
    return os.path.exists(os.path.join(d, "a.pdf"))


def tex_options():
    """The candidate's own offline options for MiKTeX, identified by the engine's version output; None when the engine
    cannot be identified (the preflight then fails, as the candidate does offline)."""
    r = subprocess.run(["pdflatex", "--version"], capture_output=True, timeout=30)
    out = (r.stdout + r.stderr).lower()
    if r.returncode != 0 or not any(x in out for x in (b"miktex", b"tex live", b"pdftex")):
        return None   # an engine that cannot be identified is refused
    return ["--disable-installer", "--disable-write18"] if b"miktex" in out else []


def tex_cmd(name):
    opts = tex_options()
    return None if opts is None else ["pdflatex"] + opts + ["-interaction=nonstopmode", "-halt-on-error", name]


def tex_works():
    with open(TEX, "r", encoding="utf-8") as f:
        head = f.read().split("\\begin{document}", 1)[0]
    d = tempfile.mkdtemp(prefix="tex_v414_")
    with open(os.path.join(d, "t.tex"), "w", encoding="utf-8") as f:
        f.write(head + "\\begin{document}ok\\end{document}\n")
    cmd = tex_cmd("t.tex")
    if cmd is None:
        return False
    r = subprocess.run(cmd, cwd=d, capture_output=True, timeout=180)
    return r.returncode == 0


def healthy():
    try:
        import urllib.request
        with urllib.request.urlopen("http://127.0.0.1:8081/health", timeout=10) as r:
            return r.status == 200
    except Exception:
        return False


def stop_task():
    """The scheduled task must accept the stop and then read as not running; any failed reading is a refusal."""
    rc_task, _ = ps("Stop-ScheduledTask -TaskName '%s' -ErrorAction Stop" % TASK)
    if rc_task != 0:
        log("stop not sent: the scheduled task could not be stopped")
        return False
    for _ in range(12):
        st = task_state()
        if st is None:
            log("stop not sent: the state of the scheduled task could not be read")
            return False
        if st in ("Ready", "Disabled"):     # stopped; 'Running' or 'Queued' keeps waiting
            return True
        time.sleep(5)
    log("stop not sent: the scheduled task does not read as stopped")
    return False


def stop_server(require_pid=True):
    """True only when the port ends free and every PID that was stopped is gone. Only the identity observed by THIS
    execution authorizes a stop (an earlier run's marker never does); the first stop also requires the observed PID.
    require_pid=False is for a respawn during the run: the same executable observed at the start, any PID. A free port
    needs no script; a failed reading, another identity or another PID is a refusal."""
    path, pid = EXPECTED.get("path"), EXPECTED.get("pid")
    if not path or (require_pid and not pid):
        log("stop not sent: no native identity was observed by this execution")
        return False
    if not stop_task():
        return False
    o = owners()                  # ONE observation, after the task and right before the house script
    if o is None:
        log("stop not sent: the owner of port 8081 could not be read")
        return False
    if not o:
        return True
    if not native_identity(o, pid if require_pid else None):
        log("stop not sent: the owner of port 8081 is not the native server observed by this execution")
        return False
    try:
        r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", STOP, "-Port", "8081"],
                           capture_output=True, timeout=180)
    except subprocess.TimeoutExpired:
        log("stop failed: the house stop script did not end in 180 s")
        return False
    log("stop script rc=%d" % r.returncode)
    time.sleep(5)
    alive = [p for p, _, _ in o if pid_alive(p) is not False]   # alive, or unreadable: never counted as gone
    after = owners()
    if alive or after != []:
        log("stop failed: pid alive or unreadable %s ; port owners after %s" % (alive, after))
        return False
    return True


def start_server():
    path = RESTORE.get("path")
    ps("Start-ScheduledTask -TaskName '%s'" % TASK)
    for _ in range(72):
        o = owners()   # name and path in one observation
        if path and o and all(n == NATIVE and p == path for _, n, p in o) and healthy():
            return True
        time.sleep(5)
    return False


def refuse(code, why):
    log("REFUSED: " + why)
    raise SystemExit(code)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--revisao", required=True)
    a = ap.parse_args()
    # every JSON is read once: its hash is the hash of the very bytes that were parsed
    man_sha, man = load_json(os.path.join(HERE, "CANDIDATO_v414.json"))
    data_sha, data = load_json(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json"))
    rev_sha, rev = load_json(a.revisao)
    s = sha(CAND)
    if not (rev.get("aprovado") is True and rev.get("candidato_sha256") == s == man["sha256"]):
        refuse(6, "no approval pinned to this candidate")
    # the frozen review manifest, pinned by the approval, must still pin this candidate and every file of the launch chain
    mp = rev.get("manifesto_rev") or ""
    mrev_sha, mrev = load_json(mp) if os.path.isfile(mp) else (None, {})
    if mrev_sha is None or mrev_sha != rev.get("manifesto_rev_sha256"):
        mrev = {}
    pinned = mrev.get("arquivos") or {}
    now = {"CANDIDATO_v414.json": man_sha, "MANIFESTO_DADO_DA_RODADA_v414.json": data_sha,
           "rodada_v414.py": sha(os.path.join(HERE, "rodada_v414.py")),
           "conferir_pos_rodada_v414.py": sha(os.path.join(HERE, "conferir_pos_rodada_v414.py"))}
    if mrev.get("candidato_sha256") != s or any(pinned.get(n) != now[n] for n in CHAIN):
        refuse(6, "the frozen review manifest is not pinned by the approval, or the candidate or the launch chain changed after the review")
    # the author's word: his own bytes in the fixed form «10: concordo», and a receipt that says so, pinned by hash
    word = rev.get("palavra_do_autor") or {}
    rp = word.get("recibo") or ""
    rp_sha, receipt = load_json(rp) if os.path.isfile(rp) else (None, {})
    if rp_sha is None or rp_sha != word.get("recibo_sha256"):
        receipt = {}
    fala_p = receipt.get("fala") or ""
    fala = rd(fala_p) if os.path.isfile(fala_p) else b""
    fixed_form = fala.strip(b"\r\n") == "10: concordo".encode("utf-8")   # the exact bytes; only line ends around it are admitted
    if not (fixed_form and receipt.get("pergunta") == 10 and receipt.get("decisao") == "CONCORDA" and receipt.get("candidato_sha256") == s
            and receipt.get("pagina_sha256") == [sha(p) for p in PAGE] and hashlib.sha256(fala).hexdigest() == receipt.get("fala_sha256")):
        refuse(6, "the author's answer to question 10 is not exactly «10: concordo», or its receipt is not pinned to this candidate and this page")
    pk = os.path.join(RUN, "tgl_kernel", ".lake", "packages")
    need = ("mathlib", "plausible", "LeanSearchClient", "importGraph", "proofwidgets", "aesop", "Qq", "batteries", "Cli")
    lake_sha, lake = load_json(LAKE_MANIFEST)
    if lake_sha != man.get("lake_manifest_sha256"):
        refuse(7, "the Lean manifest used to check the packages is not the one the candidate embeds")
    revs = {p["name"]: p["rev"] for p in lake["packages"]}
    def head(n):
        g = os.path.join(pk, n, ".git")
        try:
            h = open(os.path.join(g, "HEAD"), encoding="ascii").read().strip()
            if h.startswith("ref: "):   # a symbolic head is resolved, loose or packed
                ref = h[5:]
                if os.path.isfile(os.path.join(g, *ref.split("/"))):
                    return open(os.path.join(g, *ref.split("/")), encoding="ascii").read().strip()
                for ln in open(os.path.join(g, "packed-refs"), encoding="ascii"):
                    if ln.strip().endswith(" " + ref):
                        return ln.split()[0]
                return None
            return h
        except OSError:
            return None
    lib = os.path.join(pk, "mathlib", ".lake", "build", "lib", "lean")
    olean = os.path.join(lib, "Mathlib.olean")
    built = os.path.isfile(olean) and os.path.getsize(olean) > 64 * 1024 and sum(
        1 for _dp, _dn, fn in os.walk(os.path.join(lib, "Mathlib")) for f in fn if f.endswith(".olean")) >= 1000
    if sorted(revs) != sorted(need) or any(head(n) != revs[n] for n in need) or not built:
        refuse(7, "the Lean packages in the run folder are not the pinned revisions, or the library is not built (the build would try to fetch)")
    if not data.get("pronto") or not data.get("ao_lado"):
        refuse(7, "run folder not ready")
    if os.path.exists(os.path.join(RUN, "um_absoluto_selo.json")) or os.path.exists(os.path.join(RUN, "tgl_kernel", ".lake", "build")):
        refuse(8, "the run folder is not empty of a previous run")
    for root, rows in ((os.path.join(RUN, "cache"), data["arquivos"]), (RUN, data["ao_lado"])):
        for r in rows:
            p = os.path.join(root, *r["rel"].split("/"))
            if not os.path.exists(p) or os.path.getsize(p) != r["bytes"] or sha(p) != r["sha256"]:
                refuse(9, "external input changed: " + r["rel"])
    rc, n = ps("$ErrorActionPreference = 'Stop'; try { '#' + @(Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | "
               "Where-Object { $_.CommandLine -match '(^|[\\\\/ \"])u[m]\\.py(\"| |$)' }).Count } catch { 'ERRO'; exit 1 }")
    if rc != 0 or n != "#0":     # a failed reading is never «no other run»
        refuse(10, "another um.py may be running (count=%r)" % n)
    if not shutil.which("pdflatex"):
        refuse(11, "pdflatex absent")
    if not tex_works() or not article_compiles():
        refuse(11, "pdflatex does not compile the article (preamble, then both passes of the sealed article)")
    if subprocess.run([sys.executable, "-c", "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)"],
                      capture_output=True, timeout=180).returncode != 0:
        refuse(12, "this python does not see the GPU")
    st = task_state()
    lis, n_srv = listening(), servers()
    if st is None or lis is None or n_srv is None:
        refuse(13, "server state unreadable")
    _o = owners()                 # ONE observation validates and fixes the identity of THIS execution
    if _o is None or not native_identity(_o) or len({p for p, _, _ in _o}) > 1:
        refuse(13, "port 8081 is unreadable, or held by a process that is not the native server")
    if _o:
        EXPECTED.update({"path": _o[0][2], "pid": _o[0][0]})
    if os.path.exists(MARK):
        MARKED.update(load_json(MARK)[1])
    RESTORE["path"] = EXPECTED.get("path") or MARKED.get("executavel")   # the marker only says what to restore
    on_now = bool(lis or n_srv or st in ("Running", "Queued"))
    if on_now and not (EXPECTED.get("path") and EXPECTED.get("pid")):
        refuse(14, "the native server is on, but this execution could not observe its identity at the port (a marker never authorizes a stop)")
    was_on = on_now or bool(MARKED.get("restaurar"))
    if was_on and not RESTORE.get("path"):
        refuse(14, "the native server must be restored, but its executable is known neither by the port nor by the marker")
    if was_on and st in ("ABSENT", "Disabled"):
        refuse(14, "server on, and the task could not restart it")

    run_id = uuid.uuid4().hex     # binds this run's record, its stdout and the launcher's line (the checker selects by it)
    rec = {"rodada_id": run_id, "inicio": datetime.datetime.now().isoformat(timespec="seconds"), "candidato_sha256": s,
           "python": sys.executable, "servidor_estava_ligado": was_on, "servidor_ligado_agora": on_now, "revisao_sha256": rev_sha}
    rec_p = os.path.join(HERE, "RODADA_v414_%s.json" % run_id)
    with open(MARK, "w", encoding="utf-8") as f:
        json.dump({"quando": rec["inicio"], "restaurar": was_on, "pid_lancador": os.getpid(), "executavel": RESTORE.get("path"),
                   "para_religar": "Start-ScheduledTask -TaskName '%s'" % TASK}, f)
    proc, job, out, times, watcher, restore_failed = None, None, None, None, None, False
    done = threading.Event()
    fatal = {"failed": False, "why": []}
    internal, refused = [], None
    stdout_p = os.path.join(RUN, "rodada_v414_stdout.txt")

    def terminal(why):
        fatal["failed"] = True
        fatal["why"].append(why)

    def end_run(why):
        """End this run's whole process tree through its job object. True only when the job reads zero live processes and
        the run process has exited. Never raises; a failure is terminal (code 19)."""
        gone = False
        try:
            log(why + ": ending this run's whole process tree through its job object")
            sent = job_terminate(job)
            for _ in range(60):
                if job_active(job) == 0 and proc.poll() is not None:
                    gone = True
                    break
                time.sleep(1)
            log("job terminate sent: %s ; whole tree confirmed ended: %s" % (sent, gone))
        except BaseException as e:
            gone = False
            try:
                log("end_run: %r" % (e,))
            except BaseException:
                pass
        if not gone:
            terminal("the run's process tree could not be confirmed ended (%s)" % why)
        return gone

    try:
        if on_now:
            log("stopping the native model server")
            if not stop_server(require_pid=True):
                refuse(15, "the native server could not be stopped by the identity observed in this execution")
        if listening() is not False or servers() != 0:
            refuse(15, "the server did not stop; nothing is swept by name")
        q = subprocess.run(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"], capture_output=True, timeout=60)
        free = int(q.stdout.decode().strip().split("\n")[0])
        rec["vram_livre_mib"] = free
        if free < MIN_FREE_VRAM_MIB:
            refuse(16, "only %d MiB of VRAM free" % free)
        shutil.copyfile(CAND, os.path.join(RUN, "um.py"))
        if sha(os.path.join(RUN, "um.py")) != s:
            refuse(17, "copy differs")
        env = {k: v for k, v in os.environ.items() if not k.startswith("TGL_")}
        env.update({"TGL_NO_NETWORK": "1", "TGL_VOID_NO_NETWORK": "1"})   # the run reads what the trace read, offline
        env.update({"PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})
        job = job_create()
        if job is None:
            refuse(20, "the job object for the run's process tree could not be created")
        out = open(stdout_p, "wb")
        times = open(os.path.join(HERE, "rodada_v414_stdout_tempos.jsonl"), "w", encoding="utf-8")
        times.write(json.dumps({"inicio": True, "rodada_id": run_id, "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}) + "\n")
        proc = subprocess.Popen([sys.executable, "um.py"], cwd=RUN, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        rec["pid"] = proc.pid
        if not job_assign(job, proc):
            proc.kill()   # it is still waiting for the One: nothing of the rite ran; ended through its own handle
            refuse(20, "the run's process could not be placed in the job object; it was ended before the One")
        proc.stdin.write(b"1\n")        # the One, only after the program is inside the job
        proc.stdin.close()
        log("run %s started pid=%d candidate=%s free=%d MiB" % (run_id, proc.pid, s[:16], free))
        t0 = time.time()
        last = {"t": t0}

        def watch():
            """Every 60 s: a conclusive reading of the port (three attempts, 5 s apart). An unreadable port, an exception, or
            a refused restop is terminal: the whole tree is ended through the job and the launcher exits 19. No progress or
            the ceiling also end the tree; the exit is then the program's code (nonzero), or 19 if the end is not confirmed."""
            try:
                while not done.wait(60):
                    lis_ = None
                    for _ in range(3):
                        lis_ = listening()
                        if lis_ is not None:
                            break
                        time.sleep(5)
                    if done.is_set():
                        return
                    if lis_ is None:
                        terminal("port 8081 unreadable three times during the run")
                        end_run("port unreadable during the run")
                        return
                    if lis_:
                        log("the server came back during the run: stopping it again (same executable, new pid)")
                        if not stop_server(require_pid=False):   # without the observed identity this is a refusal, never a stop by name
                            terminal("restop refused")
                            end_run("restop refused")
                            return
                    if time.time() - last["t"] > STALL_S or time.time() - t0 > CEILING_S:
                        end_run("no progress or ceiling reached")
                        return
            except BaseException as e:
                terminal("watch failed: %r" % (e,))
                end_run("watch failed")

        watcher = threading.Thread(target=watch, daemon=True)
        watcher.start()
        h, i = hashlib.sha256(), 0
        for line in iter(proc.stdout.readline, b""):
            i += 1
            last["t"] = time.time()
            out.write(line)
            out.flush()
            h.update(line)
            times.write(json.dumps({"linha": i, "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "bytes": len(line)}) + "\n")
            times.flush()
        code = proc.wait()
        left = job_active(job)
        rec["processos_vivos_no_job_ao_fim_do_programa"] = left
        if left != 0:     # descendants alive after the program ended, or an unreadable job: end the tree, confirmed
            end_run("the program ended but its job is not empty (%r)" % (left,))
        out.write(("RITO_RC=%d\n" % code).encode())
        out.close()
        times.write(json.dumps({"fim": True, "linhas": i, "sha256_antes_do_trailer": h.hexdigest(),
                                "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}) + "\n")
        times.close()
        rec.update({"rc": code, "segundos": round(time.time() - t0), "linhas": i})
        log("run ended rc=%d in %d s" % (code, rec["segundos"]))
    except SystemExit as e:     # a refusal after the marker keeps its code, unless something terminal or internal happened
        refused = e.code if isinstance(e.code, int) else None
        if refused is None:
            internal.append("refusal without an integer code: %r" % (e.code,))
    except BaseException as e:
        internal.append("launcher body: %r" % (e,))
        log("launcher body failed: %r" % (e,))

    # closing: every step guarded; the effective code is decided once, after all of them, and success is written last
    done.set()
    try:
        if watcher is not None:
            watcher.join()      # a stop in progress ends before the restart
    except BaseException as e:
        internal.append("watch join: %r" % (e,))
    try:
        if proc is not None and (proc.poll() is None or job_active(job) != 0):
            end_run("the run is being closed")
    except BaseException as e:
        terminal("closing the run tree failed: %r" % (e,))
    for fh in (out, times):
        try:
            if fh is not None and not fh.closed:
                fh.close()
        except BaseException as e:
            internal.append("closing a file: %r" % (e,))
    try:
        if job is not None and not job_close(job):
            internal.append("the job handle could not be closed")
    except BaseException as e:
        internal.append("job close: %r" % (e,))
    if was_on:
        try:
            ok = start_server()
        except BaseException as e:
            ok = False
            log("restore failed: %r" % (e,))
        restore_failed = not ok
        rec["servidor_religado"] = ok
        log("server restarted: %s" % ok)
    try:
        if os.path.exists(MARK) and not restore_failed:
            os.remove(MARK)
    except BaseException as e:
        internal.append("marker: %r" % (e,))
    if LOG_FAILED:
        internal.append("log lines not written: %d" % len(LOG_FAILED))
    # 19 terminal (watch or tree end), 18 restoration failed, 21 internal failure, else the refusal, else the program's code
    final = (19 if fatal["failed"] else 18 if restore_failed else 21 if internal
             else refused if refused is not None else rec.get("rc", 1))
    if not isinstance(final, int) or isinstance(final, bool):
        final = 21
    rec.update({"rc_final_do_lancador": final, "falha_terminal": fatal["why"], "falha_interna": internal, "recusa": refused,
                "fim": datetime.datetime.now().isoformat(timespec="seconds")})
    started = proc is not None and os.path.exists(stdout_p)
    try:
        if started:
            rec["stdout_sha256_sem_linha_do_lancador"] = sha(stdout_p)
        write_json_atomic(rec_p, rec)
    except BaseException as e:
        log("the run record could not be written: %r" % (e,))
        final = final or 22
    if started:
        try:
            with open(stdout_p, "ab") as f:
                f.write(("LANCADOR_RC=%d RODADA_ID=%s\n" % (final, run_id)).encode())
        except BaseException as e:
            log("the launcher line could not be appended: %r" % (e,))
            if final == 0:
                final = 22
                try:
                    rec["rc_final_do_lancador"] = final
                    write_json_atomic(rec_p, rec)
                except BaseException:
                    pass
    log("launcher exit code %d (run %s)" % (final, run_id))
    return final


if __name__ == "__main__":
    sys.exit(main())
