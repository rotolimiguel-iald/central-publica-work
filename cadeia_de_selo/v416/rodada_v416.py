# -*- coding: utf-8 -*-
"""rodada_v416.py -- the single complete run of v416 (derived from the v415 launcher by gerar_lancador_v416.py).

usage: python -X utf8 rodada_v416.py --revisao REVISAO_APROVADA_v416.json
Refuses without the third-party approval pinned to the candidate's sha256 and to the frozen review manifest, and without the author's word on the
page. Stops the native model server the house way: the scheduled task (its state must read stopped), then one observation of the port owner (PID,
name, executable) validated against the identity observed by THIS execution, then the house stop script, which ends the owner of the port (it takes
no PID; the window between the observation and the script is declared). The marker of an earlier run only says what to restore; it never authorizes
a stop. No sweep by name. Every query distinguishes a failed reading from an empty one. The run's whole process tree lives in a
Windows job object (placed before the One; ended and counted as a whole; killed on close). Called from a session, the launcher first
relaunches itself detached from it (no window, own process group, out of the session's job, its console output to a file)
and the caller exits with 30: the run does not depend on the session. The server is restored at the end whenever the launcher reaches its closing; a
launcher killed from outside does not close (the marker keeps what to restore). The closing guards every step and decides the effective code once; the launcher's line is written first, last in the run's
stdout (LANCADOR_RC=<code> RODADA_ID=<id>), flushed and confirmed by reading it back, and only then the run record
(RODADA_v416_<id>.json). The process exits with that code (os._exit), whatever the console does. Once emitted, the code is
fixed: no error after the emission changes the process's exit code, and an error between the end of the body and the
emission is taken back to the closing (which never runs twice) and to the emission.
"""
import argparse
import ctypes
import re
import datetime
import hashlib
import json
import msvcrt
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from ctypes import wintypes



def console_utf8():
    """Only in the detached launcher (its console is a file) or in a direct call: the caller's inherited console is never touched."""
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


HERE = os.path.dirname(os.path.abspath(__file__))
RUN = r"C:\t\k416\rodada"
CAND = r"C:\t\k416\candidato\um.py"
STOP = r"C:\IALD\projetos_pyhton\IALD\stop_iald_llama.ps1"
TASK = "IALD Llama Server"
MARK = os.path.join(HERE, "SERVIDOR_PARADO_PELA_RODADA_v416.json")
MARK_V414 = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v415\SERVIDOR_PARADO_PELA_RODADA_v415.json"   # the marker of an earlier (v415) run; the name of the variable is the inherited one
LOG = os.path.join(HERE, "rodada_v416_lancador.log")
STALL_S = 9 * 3600             # no new line for longer than the longest silent phase (the build: up to 6 h); the Lean bench now prints per control
CEILING_S = 48 * 3600          # above the summed code budgets (3 x 8 h of kernel, 13 h of Lean bench); only against a hang
PAGE = [os.path.join(HERE, "o_que_fica_claro_v416", n) for n in ("O_QUE_FICA_CLARO_v416.md", "O_QUE_FICA_CLARO_v416_en.md")]
CHAIN = ["CANDIDATO_v416.json", "MANIFESTO_DADO_DA_RODADA_v416.json", "rodada_v416.py", "conferir_pos_rodada_v416.py"]   # revalidated against the frozen review manifest
LAKE_MANIFEST = r"C:\t\k416\final\lake-manifest.json"   # the v416 sandbox kernel, byte-equal to what the candidate embeds
NATIVE = "llama-server"
MARKED = {}
TEX = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto_pt.tex"   # read only: the preamble for the probe
MIN_FREE_VRAM_MIB = 27000
LEAN_JOBS = 16                 # v416: Lean compilers at once in the program's lake builds
MIN_FREE_COMMIT_MIB = LEAN_JOBS * 9216 + 32768   # each compiler commits up to 8.97 GiB (measured 23/11), plus a margin
_SYSROOT = os.environ.get("SystemRoot") or ""
POWERSHELL = (os.path.join(_SYSROOT, "System32", "WindowsPowerShell", "v1.0", "powershell.exe")
              if os.path.isabs(_SYSROOT) else None)   # never resolved by name; no absolute SystemRoot: no PowerShell, every reading fails


def trusted_exe(name):
    """The absolute path of a helper, found only in the absolute PATH directories: never the current folder, the launcher's
    folder, the run folder or a relative PATH entry. The folders are compared by their resolved real paths, so a link or a
    junction that leads to one of them is excluded too, and so is a helper whose resolved file lies in one of them. None
    when absent."""
    def real(p_):
        return os.path.normcase(os.path.realpath(p_))
    skip = {real(p_) for p_ in (os.getcwd(), HERE, RUN)}
    for d in os.environ.get("PATH", "").split(os.pathsep):
        d = d.strip().strip('"')
        if not d or not os.path.isabs(d) or real(d) in skip:
            continue
        p = os.path.join(d, name + ".exe")
        if os.path.isfile(p) and os.path.dirname(real(p)) not in skip:
            return os.path.abspath(p)
    return None


def run_env():
    """The program's environment in the run: the same for the run itself and for the probe of its own pdflatex lookup."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("TGL_")}
    env.update({"TGL_NO_NETWORK": "1", "TGL_VOID_NO_NETWORK": "1"})   # the run reads what the trace read, offline
    env.update({"PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})
    env["LEAN_NUM_THREADS"] = str(LEAN_JOBS)   # v416: at most this many Lean compilers at once (the first v414 run ran out of virtual memory with 48)
    return env


def candidate_tex_exe():
    """The pdflatex the program will pick: its own lookup (shutil.which, in its own process), run by this Python in the run
    folder with the run's environment (isolated from the folder's modules). The absolute path, or None when unreadable."""
    code = ("import os, shutil, sys\ne = shutil.which('pdflatex')\n"
            "sys.stdout.buffer.write((os.path.abspath(e) if e else '').encode('utf-8'))\n")   # -I ignores PYTHONIOENCODING
    try:
        r = subprocess.run([sys.executable, "-I", "-c", code], cwd=RUN, env=run_env(), capture_output=True, timeout=30)
    except (subprocess.TimeoutExpired, OSError):
        return None
    got = r.stdout.decode("utf-8", "replace").strip()
    return got if r.returncode == 0 and got and os.path.isabs(got) else None
PARENT_GRACE_S = 30            # the program exited and its output is still held: after this, the holders are ended (code 23)
HELD_OUTSIDE_QUIET_S = 120     # the program gone, its job empty, the pipe drained and its write end still open this long: held outside (19)
HELD_OUTSIDE_BYTES = 4 * 1024 * 1024   # or this many bytes arriving after its job was empty (a closed pipe holds far less): held outside (19)
POLL_S = 0.05                  # the controller's pause when the program's pipe has nothing to read
END_RETRY_S = 60               # an end of the job that is not confirmed is tried again after this
_LOCK_FH = []                  # the run-folder lock, held until this process exits


def take_lock():
    """Exclusive lock per run folder (a byte-range lock on a sibling file), taken before the preflight and released by the
    OS when this launcher exits; a second launcher on the same folder is refused (code 24)."""
    try:
        fh = open(RUN + ".lancador_v416.lock", "a+b")
        fh.seek(0)
        msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
        _LOCK_FH.append(fh)
        return True
    except OSError:
        return False


SEAL = {}   # the v415 seal as the frozen review manifest pins it ("sha256"), and the base program it must pin ("base")


def pinned_bytes(name):
    """The bytes of a file the v415 seal pins (next to TEX), read once and checked against the pin; None if they differ. The
    seal itself is read once and must be the one the frozen review manifest pins, a v415 seal that pins the reviewed base."""
    try:
        folder = os.path.dirname(TEX)
        sb = rd(os.path.join(folder, "um_absoluto_selo.json"))
        if not SEAL.get("sha256") or hashlib.sha256(sb).hexdigest() != SEAL["sha256"]:
            return None
        seal = json.loads(sb.decode("utf-8"))
        if seal.get("um_version") != "v415" or (seal.get("sha256") or {}).get("um.py") != SEAL.get("base"):
            return None
        pin = seal["sha256"].get(name)
        b = rd(os.path.join(folder, name))
        return b if pin and hashlib.sha256(b).hexdigest() == pin else None
    except Exception:
        return None


FIGS = ("fig_banda_beta.pdf", "fig_cadeia_inscricao.pdf", "fig_escada_qg.pdf", "fig_piso_vazios.pdf")   # the four the PT article includes


LOG_FAILED = []    # a log line that could not be written makes the launcher's exit nonzero (internal failure), never a crash
LOG_FLUSH_S = 60              # before the code is decided, the queued log lines have at most this to be written (else 21)
LOG_RELAUNCH_FLUSH_S = 2      # the caller that relaunches itself waits at most this, once, for its line
LOG_EXIT_FLUSH_S = 10         # after the code is decided, every wait on the way out shares this one bound
_EXIT_FLUSH = {"deadline": None}
_LOGQ = {"items": [], "pending": 0, "cond": threading.Condition(), "thread": None, "owner": None, "io": threading.Lock()}


def _log_writer(token):
    """A writer of the launcher's log and console: one line at a time, whole, in the order queued. Only the registered
    writer takes a line (one that is no longer the registered writer steps aside), and a line is taken and written under one
    lock: two writers can never write out of order."""
    while True:
        with _LOGQ["cond"]:
            while not _LOGQ["items"] and _LOGQ["owner"] is token:
                _LOGQ["cond"].wait()
            if _LOGQ["owner"] is not token:
                return
        with _LOGQ["io"]:
            with _LOGQ["cond"]:
                if _LOGQ["owner"] is not token:
                    return
                if not _LOGQ["items"]:
                    continue
                line, console, to_file = _LOGQ["items"].pop(0)
            try:
                if console:
                    try:
                        print(line, flush=True)
                    except BaseException:
                        pass
                if to_file:
                    with open(LOG, "a", encoding="utf-8") as f:
                        f.write(line + "\n")
            except BaseException as e:      # the writer survives any error of one line
                LOG_FAILED.append(repr(e))
            finally:
                with _LOGQ["cond"]:
                    _LOGQ["pending"] -= 1
                    _LOGQ["cond"].notify_all()


def log(msg, console=True, to_file=True):
    """Queue a line of the launcher's log (and console), with the PID of this process; the writer thread writes it. The
    caller never waits for the write, and never gets an error from it: a line that cannot even be queued (the writer thread
    cannot start, an interruption) is counted as a failure of the log. A writer thread that died is replaced; the new one is
    registered before it is started, so a writer that was born is either the registered one or steps aside. A line is counted
    before it is queued: an interruption between the two leaves the count high, and the wait before the decision then ends
    at its bound, counted as a failure."""
    try:
        line = "%s [%d] %s" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), os.getpid(), msg)
        with _LOGQ["cond"]:
            th = _LOGQ["thread"]
            if th is None or not th.is_alive():
                token = object()
                th = threading.Thread(target=_log_writer, args=(token,), daemon=True)
                _LOGQ["owner"], _LOGQ["thread"] = token, th      # registered before it is started
                th.start()
            _LOGQ["pending"] += 1
            _LOGQ["items"].append((line, console, to_file))
            _LOGQ["cond"].notify_all()
    except BaseException as e:
        try:
            LOG_FAILED.append("a line of the log could not be queued: %r" % (e,))
        except BaseException:
            pass


def log_safe(msg, **k):
    """log() for the closing and for after the pair: whatever happens to the line (even an error of the log function itself),
    the caller goes on; the failure is counted."""
    try:
        log(msg, **k)
    except BaseException as e:
        try:
            LOG_FAILED.append("a line of the log could not be queued: %r" % (e,))
        except BaseException:
            pass


def log_flush(timeout, count=True):
    """Wait at most `timeout` for every queued line to be written; False when they were not (the failure counted, with the
    number of lines and the bound, unless count is False)."""
    deadline = time.monotonic() + timeout
    with _LOGQ["cond"]:
        while _LOGQ["pending"] > 0:
            left = deadline - time.monotonic()
            if left <= 0:
                if count:
                    LOG_FAILED.append("%d line(s) of the log not written within %s s" % (_LOGQ["pending"], timeout))
                return False
            _LOGQ["cond"].wait(min(left, 1.0))
    return True


def exit_flush(budget):
    """One bound for every wait on the way out: the first call fixes the deadline, later calls only use what is left (and a
    wait whose time is already spent counts nothing more)."""
    if _EXIT_FLUSH["deadline"] is None:
        _EXIT_FLUSH["deadline"] = time.monotonic() + budget
    left = _EXIT_FLUSH["deadline"] - time.monotonic()
    return log_flush(max(0.0, left), count=left > 0)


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
    for i in range(40):              # a passing sharing violation (a backup or an antivirus reading the file): up to 10 s
        try:
            os.replace(p + ".tmp", p)
            return
        except PermissionError:
            if i == 39:
                raise
            time.sleep(0.25)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 22), b""):
            h.update(ch)
    return h.hexdigest()


def ps(cmd, timeout=120):
    """One PowerShell call; a timeout or an OS error is a failed reading (rc 1, 'ERRO'), never an exception for the caller."""
    if not (POWERSHELL and os.path.isfile(POWERSHELL)):
        return 1, "ERRO"
    try:
        r = subprocess.run([POWERSHELL, "-NoProfile", "-NonInteractive", "-Command", cmd], capture_output=True, timeout=timeout)
    except (subprocess.TimeoutExpired, OSError):
        return 1, "ERRO"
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
    if not job:
        return False
    try:
        return bool(_k32().AssignProcessToJobObject(job, int(proc._handle)))
    except Exception:
        return False


def job_active(job):
    """Live processes in the job; None when it cannot be read (never zero on error). A null handle would query the caller's
    own job, so it is refused before the call."""
    if not job:
        return None
    try:
        info = _Accounting()
        if not _k32().QueryInformationJobObject(job, 1, ctypes.byref(info), ctypes.sizeof(info), None):   # JobObjectBasicAccountingInformation
            return None
        return int(info.ActiveProcesses)
    except Exception:
        return None


def job_terminate(job):
    if not job:
        return False
    try:
        return bool(_k32().TerminateJobObject(job, 1))
    except Exception:
        return False


def pipe_handle(stream):
    """The OS handle of the read end of the program's output pipe."""
    return msvcrt.get_osfhandle(stream.fileno())


def pipe_peek(handle):
    """(bytes available, write end closed) for the program's anonymous pipe, or None when it cannot be read. Closed means
    drained with every write handle closed (PeekNamedPipe fails with ERROR_BROKEN_PIPE). Never blocks."""
    try:
        k = _k32()
        k.PeekNamedPipe.restype = wintypes.BOOL
        k.PeekNamedPipe.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD, ctypes.c_void_p,
                                    ctypes.POINTER(wintypes.DWORD), ctypes.c_void_p]
        avail = wintypes.DWORD(0)
        if k.PeekNamedPipe(handle, None, 0, None, ctypes.byref(avail), None):
            return int(avail.value), False
        return (0, True) if ctypes.get_last_error() == 109 else None
    except Exception:
        return None


def pipe_read(stream, n):
    """Up to n bytes that a poll showed already in the pipe (so it does not block)."""
    return os.read(stream.fileno(), n)


def job_close(job):
    if not job:
        return False
    try:
        return bool(_k32().CloseHandle(job))
    except Exception:
        return False


_IN_JOB_WRAPPER = ("import subprocess, sys\n"
                   "if sys.stdin.readline() != 'go\\n':\n"      # only the literal release, sent after the job holds it; EOF is not a release
                   "    sys.exit(97)\n"
                   "r = subprocess.run(sys.argv[2:], cwd=sys.argv[1], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n"
                   "sys.exit(r.returncode)\n")


def run_in_job(cmd, cwd, timeout):
    """Run cmd inside a job with the run's limits (no breakaway), entered before the command starts: a small wrapper is
    placed in the job and only then given the literal release; without it (EOF included) the wrapper exits and the command
    never starts. No pipes to the command. The exit code when the command ended in time, nothing of it was left behind (the
    job empties within 10 s of its end) and the job handle closed; None on a timeout (the whole job is ended), on something
    left behind (the whole job is ended), or on any failure. Returns (rc, ended): ended is True only when nothing of the job
    is confirmed alive and its handle closed (or nothing was started); rc is never set without ended. The preflight probes
    (TeX, GPU) and the house stop script run this way."""
    job = job_create()
    if job is None:
        return None, True        # nothing was started
    result, ended, p, assigned = None, False, None, False
    try:
        w = os.path.join(tempfile.mkdtemp(prefix="emjob_v416_"), "w.py")
        with open(w, "w", encoding="utf-8") as f:
            f.write(_IN_JOB_WRAPPER)
        p = subprocess.Popen([sys.executable, w, cwd] + list(cmd), stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        assigned = job_assign(job, p)
        if not assigned:
            p.kill()             # outside the job: it never received the release, so the command never started
            p.wait(timeout=30)
            ended = p.poll() is not None
        else:
            p.stdin.write(b"go\n")
            p.stdin.close()
            try:
                rc, clean = p.wait(timeout=timeout), True
            except subprocess.TimeoutExpired:
                rc, clean = None, False
                job_terminate(job)
            for i in range(40):
                if job_active(job) == 0 and p.poll() is not None:
                    break
                if i == 10 and clean:       # still not empty 10 s after the command ended: something was left behind
                    clean = False
                    job_terminate(job)
                time.sleep(1)
            ended = job_active(job) == 0 and p.poll() is not None
            if clean and rc is not None and ended:
                result = rc
    except Exception:
        result = None
    finally:                        # an interruption (KeyboardInterrupt included) still ends and closes the helper's job
        if p is not None and not assigned:   # never in the job (or interrupted before entering it): no release, ended by its own handle
            try:
                p.stdin.close()
            except BaseException:
                pass
            try:
                p.kill()
                p.wait(timeout=30)
            except BaseException:
                pass
            ended = p.poll() is not None
            result = None
        if not ended:
            job_terminate(job)
        if not job_close(job):
            result, ended = None, False
    return (result if ended else None), ended


UNCONFIRMED_HELPERS = []   # a stop helper whose end could not be confirmed: no restoration of the server while it may live


def run_stop_script():
    """The house stop script, confined to its own job, without pipes, with a 180 s limit: (exit code or None, ended)."""
    if not (POWERSHELL and os.path.isfile(POWERSHELL)):
        log("the house stop script was not started: no PowerShell at the system path")
        return None, True
    return run_in_job([POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", STOP, "-Port", "8081"],
                      os.path.dirname(STOP), 180)


# Every query lists the whole set (all listeners, all processes, all tasks) and filters it, so that "nothing matches" is an
# empty list and never an error; any error at all is 'ERRO' and reads as None (a failed reading), never as free or gone.
_LISTENERS = "@(Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -eq 8081 })"


def listening(timeout=120):
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { '#' + %s.Count } catch { 'ERRO'; exit 1 }" % _LISTENERS, timeout)
    return (o != "#0") if rc == 0 and re.fullmatch(r"#\d+", o) else None


def servers(timeout=120):
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { '#' + @(Get-Process | Where-Object { $_.ProcessName -eq '%s' }).Count } "
               "catch { 'ERRO'; exit 1 }" % NATIVE, timeout)
    return int(o[1:]) if rc == 0 and re.fullmatch(r"#\d+", o) else None


def pid_alive(pid, timeout=120, name=None, path=None):
    """True alive, False gone, None unreadable (which never counts as gone). With a name (and an executable), a process with
    that PID counts as alive only if its name is that one and its executable is that one or unreadable: a PID reused by
    another program is gone."""
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { '#' + ((@(Get-Process | Where-Object { $_.Id -eq %d }) | "
               "ForEach-Object { '{0}*{1}' -f $_.ProcessName, $_.Path }) -join '|') } catch { 'ERRO'; exit 1 }" % int(pid), timeout)
    if rc != 0 or not o.startswith("#"):
        return None
    rows = [(x.split("*", 1) + [""])[:2] for x in o[1:].split("|") if x]
    if not rows:
        return False
    if name is None:
        return True
    return any(n == name and (path is None or not p or p == path) for n, p in rows)


def task_state(timeout=120):
    """The scheduled task's state ('Running', 'Ready', ..., or 'ABSENT'); None when it cannot be read."""
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { $t = @(Get-ScheduledTask | Where-Object { $_.TaskName -eq '%s' }); "
               "if ($t.Count -eq 0) { '#ABSENT' } elseif ($t.Count -eq 1) { '#' + $t[0].State } else { 'ERRO'; exit 1 } } "
               "catch { 'ERRO'; exit 1 }" % TASK, timeout)
    st = o[1:] if rc == 0 and re.fullmatch(r"#[A-Za-z]+", o) else None
    return st if st in TASK_STATES else None     # 'Unknown' or anything else is an inconclusive reading


TASK_STATES = ("Ready", "Running", "Disabled", "Queued", "ABSENT")


def owners(timeout=120):
    """One query: (pid, name, path) of every process listening on 8081; [] when the port has no owner; None when it
    cannot be read. Any error is a failed reading, never an empty one."""
    rc, o = ps("$ErrorActionPreference = 'Stop'; try { $c = %s; "
               "'#' + ((@($c | ForEach-Object { $p = Get-Process -Id $_.OwningProcess; '{0}*{1}*{2}' -f $p.Id, $p.ProcessName, $p.Path }) "
               "| Sort-Object -Unique) -join '|') } catch { 'ERRO'; exit 1 }" % _LISTENERS, timeout)
    if rc != 0 or not o.startswith("#"):
        return None
    rows = []
    for x in o[1:].split("|"):
        if x:
            pid, name, path = (x.split("*") + ["", "", ""])[:3]
            rows.append((pid, name, path))
    return rows


# Another run: um.py as the whole name at the end of an argument of a python command line: after the start, a slash, a
# backslash, a quote, a space or a tab (the two characters that separate arguments), and before a quote, a space, a tab or
# the end. A file whose name only ends in um.py (forum.py; a name with another kind of blank before um.py) is not taken; a
# process that only receives um.py as an argument is taken too (the refusal errs to the safe side). A run started without
# um.py in its command line (python -m um, a renamed copy) is not seen. A command line that is null, empty or blank is
# unreadable.
OTHER_UM_RX = r'(^|[\\/ \t"])u[m]\.py("|[ \t]|$)'
OTHER_UM_PRED = "$_.CommandLine -match '%s'" % OTHER_UM_RX
UNREADABLE_PRED = "[string]::IsNullOrWhiteSpace($_.CommandLine)"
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


def article_compiles(exe):
    """Both passes of the sealed article, as the program compiles it, in a scratch folder (read only on the source)."""
    d = tempfile.mkdtemp(prefix="tex_artigo_v416_")
    for name, dst in [("um_absoluto_pt.tex", "a.tex")] + [(f, f) for f in FIGS]:   # only bytes the v415 seal pins
        b = pinned_bytes(name)
        if b is None:
            return False
        with open(os.path.join(d, dst), "wb") as fh:
            fh.write(b)
    for _ in range(2):
        cmd = tex_cmd("a.tex", exe)
        if cmd is None or run_in_job(cmd, d, 180)[0] != 0:     # inside a job with the run's limits, as the run will compile it
            return False
    return os.path.exists(os.path.join(d, "a.pdf"))


def tex_options(exe):
    """The candidate's own offline options for MiKTeX, identified by the version output of this very executable (the absolute
    path the gate compared); None when the engine cannot be identified (the preflight then fails, as the candidate does)."""
    if not exe:
        return None
    try:
        r = subprocess.run([exe, "--version"], capture_output=True, timeout=15)    # the program's own limit
    except (subprocess.TimeoutExpired, OSError):
        return None
    out = (r.stdout + r.stderr).lower()
    if r.returncode != 0 or not any(x in out for x in (b"miktex", b"tex live", b"pdftex")):
        return None   # an engine that cannot be identified is refused
    return ["--disable-installer", "--disable-write18"] if b"miktex" in out else []


def tex_cmd(name, exe):
    opts = tex_options(exe)
    return None if opts is None else [exe] + opts + ["-interaction=nonstopmode", "-halt-on-error", name]


def tex_works(exe):
    b = pinned_bytes("um_absoluto_pt.tex")      # the preamble from the bytes the v415 seal pins
    if b is None:
        return False
    head = b.decode("utf-8").replace("\r\n", "\n").split("\\begin{document}", 1)[0]
    d = tempfile.mkdtemp(prefix="tex_v416_")
    with open(os.path.join(d, "t.tex"), "w", encoding="utf-8") as f:
        f.write(head + "\\begin{document}ok\\end{document}\n")
    cmd = tex_cmd("t.tex", exe)
    return cmd is not None and run_in_job(cmd, d, 180)[0] == 0


def healthy():
    try:
        import urllib.request
        with urllib.request.urlopen("http://127.0.0.1:8081/health", timeout=10) as r:
            return r.status == 200
    except Exception:
        return False


def remaining(deadline, cap=120):
    """Seconds left before the deadline (a monotonic clock), capped for one call; 0 when it has passed."""
    return max(0, min(cap, int(deadline - time.monotonic())))


def stop_task(deadline):
    """The scheduled task must accept the stop and then read as not running, before the deadline; any failed reading is a refusal."""
    if remaining(deadline) < 1:
        return False
    rc_task, _ = ps("Stop-ScheduledTask -TaskName '%s' -ErrorAction Stop" % TASK, remaining(deadline))
    if rc_task != 0:
        log("stop not sent: the scheduled task could not be stopped")
        return False
    for _ in range(12):
        if remaining(deadline) < 1:
            break
        st = task_state(remaining(deadline))
        if st is None:
            log("stop not sent: the state of the scheduled task could not be read")
            return False
        if st in ("Ready", "Disabled"):     # stopped; 'Running' or 'Queued' keeps waiting
            return True
        time.sleep(min(5, max(0, deadline - time.monotonic())))
    log("stop not sent: the scheduled task does not read as stopped")
    return False


def stop_server(require_pid=True, budget=900):
    """True only when the port ends free and every PID that was stopped is gone. Only the identity observed by THIS
    execution authorizes a stop (an earlier run's marker never does); the first stop also requires the observed PID.
    require_pid=False is for a respawn during the run: the same executable observed at the start, any PID. A free port
    needs no script; a failed reading, another identity or another PID is a refusal. Everything runs within a total budget
    (each query is limited by what is left; the house script needs its 210 s before starting): past it, a refusal."""
    deadline = time.monotonic() + budget
    path, pid = EXPECTED.get("path"), EXPECTED.get("pid")
    if not path or (require_pid and not pid):
        log("stop not sent: no native identity was observed by this execution")
        return False
    if not stop_task(deadline):
        return False
    if remaining(deadline) < 1:
        log("stop not sent: the time budget of the stop ran out")
        return False
    o = owners(remaining(deadline))   # ONE observation, after the task and right before the house script
    if o is None:
        log("stop not sent: the owner of port 8081 could not be read")
        return False
    if not o:
        if time.monotonic() > deadline:
            log("stop failed: the free port was read after the time budget of the stop")
            return False
        return True
    if not native_identity(o, pid if require_pid else None):
        log("stop not sent: the owner of port 8081 is not the native server observed by this execution")
        return False
    if deadline - time.monotonic() < 260:
        log("stop not sent: no time left in the budget for the house script (180 s, its cleanup and the checks after it)")
        return False
    pending = "the house stop script, started at %s, without a confirmed end" % datetime.datetime.now().isoformat(timespec="seconds")
    UNCONFIRMED_HELPERS.append(pending)     # registered before it starts: an interruption leaves it pending, and nothing is restored
    rc_script, ended = run_stop_script()    # confined to its own job, no pipes, 180 s; a timeout ends the script's whole tree
    if not ended:
        log("stop failed: the end of the house stop script could not be confirmed")
        return False
    UNCONFIRMED_HELPERS.remove(pending)
    if rc_script is None:
        log("stop failed: the house stop script did not end in 180 s, or could not be confined to its job")
        return False
    log("stop script rc=%d" % rc_script)
    time.sleep(min(5, max(0, deadline - time.monotonic())))
    if remaining(deadline) < 1:
        log("stop failed: the time budget of the stop ran out")
        return False
    alive = [p for p, _, _ in o if pid_alive(p, remaining(deadline), NATIVE, path) is not False]   # alive, or unreadable: never counted as gone
    after = owners(remaining(deadline)) if remaining(deadline) >= 1 else None
    if alive or after != [] or time.monotonic() > deadline:
        log("stop failed: pid alive or unreadable %s ; port owners after %s ; past the budget: %s" % (alive, after, time.monotonic() > deadline))
        return False
    return True


def start_server():
    """Start the task, and start it again every 60 s while it does not read as running; True only when the port owner is the
    executable to restore (one observation) and answers healthy, within 6 min."""
    path = RESTORE.get("path")
    sent = ps("Start-ScheduledTask -TaskName '%s' -ErrorAction Stop" % TASK)[0] == 0
    for i in range(72):
        o = owners()   # name and path in one observation
        if path and o and all(n == NATIVE and p == path for _, n, p in o) and healthy():
            return True
        if i % 12 == 11 and (not sent or task_state() not in ("Running", "Queued")):
            sent = ps("Start-ScheduledTask -TaskName '%s' -ErrorAction Stop" % TASK)[0] == 0
        time.sleep(5)
    return False


def refuse(code, why):
    log("REFUSED: " + why)
    raise SystemExit(code)


DETACH = True                              # the tests switch this off
DETACH_ENV = "RODADA_V414_DESPRENDIDA"
# By the author's order of 23/11/2026 (his own bytes, kept by the house; their sha256 is pinned here), the manager reviews the
# launch chain until it is right and a third party reviews at the end: the launcher also accepts the manager's own review of
# the frozen revision, only together with those bytes, and the run record says who reviewed.
AUTHOR_ORDER_SHA256 = "e3401fd155c7408f7753bddb8060f4ed3737218cf263cd95e2986762784bc771"
MANAGER_VERDICT = "VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR"
WATCH_JOIN_S = 900             # at the closing, the watch has this long to end (each of its steps is time-bounded)


class _ArgParser(argparse.ArgumentParser):
    """No abbreviation, no help and no printing: an argument that does not parse is an exception, never a line on a console."""

    def error(self, message):
        raise ValueError("arguments: %s" % message)


def parse_args(argv):
    ap = _ArgParser(allow_abbrev=False, add_help=False)
    ap.add_argument("--revisao", required=True)
    return ap.parse_args(argv)


def relaunch_detached():
    """Relaunch this launcher, with the same arguments, out of the calling session: no window (CREATE_NO_WINDOW), its own
    process group, broken away from the caller's job, stdin from nothing and its console output to a file next to the log.
    The caller exits with 30 once Popen returned the detached launcher (not the run's code: that one is the detached
    launcher's, in its record and in the run's stdout); a session that ends, or a background task that is stopped, no longer
    reaches the run. Before the creation, a failure starts nothing (27); a Popen that does not return the process is 27."""
    out = os.path.join(HERE, "rodada_v416_lancador_console_%s.txt" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
    flags = 0x08000000 | 0x00000200 | 0x01000000       # CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP | CREATE_BREAKAWAY_FROM_JOB
    env = dict(os.environ)
    env[DETACH_ENV] = "1"
    try:                                   # the argument as the launcher reads it, made absolute in the caller's directory
        args = ["--revisao", os.path.abspath(parse_args(sys.argv[1:]).revisao)]
    except Exception as e:                 # (the detached launcher then runs in its own folder: nothing is looked up in the caller's)
        try:
            log("the launcher's arguments do not parse (%r): nothing was started" % (e,), console=False)
            exit_flush(LOG_RELAUNCH_FLUSH_S)
        except BaseException:
            pass
        return 27
    try:
        f = open(out, "ab")
    except BaseException as e:
        try:
            log("the detached launcher's console file could not be opened (%r): nothing was started" % (e,), console=False)
            exit_flush(LOG_RELAUNCH_FLUSH_S)
        except BaseException:
            pass
        return 27
    p = None
    try:
        try:
            p = subprocess.Popen([sys.executable, "-X", "utf8", os.path.abspath(__file__)] + args, stdin=subprocess.DEVNULL,
                                 stdout=f, stderr=subprocess.STDOUT, cwd=HERE, env=env, creationflags=flags, close_fds=True)
        finally:
            if p is not None:
                _FIXED["rc"] = 30        # the detached launcher exists: this caller's code is fixed at 30
    except BaseException as e:
        if p is None:                    # Popen did not return the process: 27 (an interruption inside Popen may leave a launcher
            try:                         # this caller cannot see; that launcher's own log would show its start)
                f.close()
            except BaseException:
                pass
            try:
                log("Popen did not return the detached launcher (%r): this caller exits with 27" % (e,), console=False)
                exit_flush(LOG_RELAUNCH_FLUSH_S)
            except BaseException:
                pass
            return 27
    _FIXED["rc"] = 30                    # (again: an error right after Popen returned could have skipped the line above)
    try:                                 # the detached launcher exists: 30, whatever happens from here
        f.close()
    except BaseException:
        pass
    try:
        log("launcher relaunched detached from the calling session: pid %d ; its console in %s ; this caller exits with 30" % (p.pid, out),
            console=False)               # only the log file: the caller's inherited console is never written or flushed
        exit_flush(LOG_RELAUNCH_FLUSH_S)
    except BaseException:
        pass
    return 30


_FIXED = {"rc": None}      # the process's exit code once it is fixed: the code emitted by a run (its pair), or the caller's 30
_FINISH = [None]           # the run's closing and emission (a closure of _main), registered once the marker is written
_LEFT = [21]               # the code main left, for the exit path


def last_resort(e):
    """Something escaped _main after the closing was registered: the closing and the emission are entered from here (nothing
    done is done again), so that the pair exists; the code is the fixed one, or 21 when none could be emitted."""
    try:
        if _FINISH[0] is not None and _FIXED["rc"] is None:
            _FINISH[0]("an error escaped the launcher's body, its closing or its emission: %r" % (e,))
    except BaseException:
        pass
    return _FIXED["rc"] if _FIXED["rc"] is not None else 21


def main():
    """Called from a session, the launcher relaunches itself detached and the caller returns 30 (above). In the detached
    launcher, before the closing is registered (the gates, and the write of the marker): an exception that escapes is an
    internal failure, code 21, with its line in the launcher's log and no run record; a refusal keeps its code. Once the
    closing is registered, whatever escapes _main is taken to the closing and to the emission (last_resort), and the code is
    the fixed one."""
    if DETACH and os.environ.get(DETACH_ENV) != "1":
        return relaunch_detached()
    console_utf8()
    log_safe("launcher started: pid %d (%s)" % (os.getpid(), "detached from the calling session" if os.environ.get(DETACH_ENV) == "1"
                                              else "called directly"))    # the first line this process queues, before the gates
    try:
        return _main()
    except SystemExit as e:
        if _FINISH[0] is None:
            raise                         # a refusal in the gates: its code, no record
        log_safe("an exit escaped the launcher after the closing was registered: %r" % (e.code,))
        return last_resort(e)
    except BaseException as e:
        if _FINISH[0] is None:
            log_safe("launcher failed before the run record: %r" % (e,))
            return 21
        log_safe("an error escaped the launcher after the closing was registered: %r" % (e,))
        return last_resort(e)
    finally:
        try:
            exit_flush(LOG_EXIT_FLUSH_S)  # the lines after the decision (the code is already fixed and recorded): one bound
        except BaseException:
            pass                          # never replaces the code already fixed


def exit_code():
    """The process's exit code: the fixed one (the code emitted by the run, or the caller's 30) when there is one, else the
    code main left; 21 for anything that is not an integer from 0 to 255."""
    c = _FIXED["rc"] if _FIXED["rc"] is not None else _LEFT[0]
    return c if (type(c) is int and 0 <= c <= 255) else 21


def process_exit():
    """What the process does: main(), then the exit through os._exit (the interpreter's own finalization, e.g. a console that
    fails to flush, never replaces the code). An error that escapes main is 21, unless a code was fixed."""
    code = 21
    try:
        code = main()
    except SystemExit as e:
        code = e.code
    except BaseException:
        code = 21
    _LEFT[0] = code
    try:
        exit_flush(LOG_EXIT_FLUSH_S)       # the same deadline as the waits before it: no second bound
    except BaseException:
        pass
    os._exit(exit_code())


INPUTS_PROBE = ("import importlib.util, json, os, sys\n"
                "sys.dont_write_bytecode = True\n"
                "run = sys.argv[1]\n"
                "os.chdir(run)\n"
                "spec = importlib.util.spec_from_file_location('um_sonda_v414', os.path.join(run, 'um.py'))\n"
                "M = importlib.util.module_from_spec(spec)\n"
                "sys.modules['um_sonda_v414'] = M\n"
                "spec.loader.exec_module(M)\n"
                "r = M._v414_inputs_before()\n"
                "print('SONDA ' + json.dumps({'n': r['n'], 'differs': r['differs']}))\n")


def inputs_probe():
    """The program's own check of every pinned input (the same function it runs right after the One), run in a separate
    process on the copy in the run folder, before the server is touched: (n, differs), or None when it cannot be read."""
    try:
        d = tempfile.mkdtemp(prefix="sonda_v416_")
        p = os.path.join(d, "sonda.py")
        with open(p, "w", encoding="utf-8") as f:
            f.write(INPUTS_PROBE)
        env = {k: v for k, v in os.environ.items() if not k.startswith("TGL_")}
        env.update({"TGL_NO_NETWORK": "1", "TGL_VOID_NO_NETWORK": "1", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"})
        r = subprocess.run([sys.executable, "-X", "utf8", p, RUN], cwd=RUN, env=env, capture_output=True, timeout=1800)
        line = [x for x in r.stdout.decode("utf-8", "replace").splitlines() if x.startswith("SONDA ")]
        if r.returncode != 0 or len(line) != 1:
            return None
        o = json.loads(line[0][6:])
        return int(o["n"]), list(o["differs"])
    except Exception:
        return None


def _main():
    a = parse_args(sys.argv[1:])
    if not take_lock():
        refuse(24, "another launcher holds this run folder")
    # every JSON is read once: its hash is the hash of the very bytes that were parsed
    man_sha, man = load_json(os.path.join(HERE, "CANDIDATO_v416.json"))
    data_sha, data = load_json(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v416.json"))
    rev_sha, rev = load_json(a.revisao)
    word0 = rev.get("palavra_do_autor") if isinstance(rev, dict) else None
    for k_, v_ in (("manifesto_rev", rev.get("manifesto_rev") if isinstance(rev, dict) else None),
                   ("parecer", rev.get("parecer") if isinstance(rev, dict) else None),
                   ("palavra_do_autor.recibo", word0.get("recibo") if isinstance(word0, dict) else None)):
        if not (isinstance(v_, str) and os.path.isabs(v_)):
            refuse(6, "the request's path %s is not absolute (%r): every path in the request must be absolute" % (k_, v_))
    order_p = rev.get("ordem_do_autor") if isinstance(rev, dict) else None
    if order_p is not None and not (isinstance(order_p, str) and os.path.isabs(order_p)):
        refuse(6, "the request's path ordem_do_autor is not absolute (%r): every path in the request must be absolute" % (order_p,))
    s = sha(CAND)
    if not (rev.get("aprovado") is True and rev.get("candidato_sha256") == s == man["sha256"]):
        refuse(6, "no approval pinned to this candidate")
    # the frozen review manifest, pinned by the approval, must still pin this candidate and every file of the launch chain
    mp = rev.get("manifesto_rev") or ""
    mrev_sha, mrev = load_json(mp) if os.path.isfile(mp) else (None, {})
    if mrev_sha is None or mrev_sha != rev.get("manifesto_rev_sha256"):
        mrev = {}
    pinned = mrev.get("arquivos") or {}
    now = {"CANDIDATO_v416.json": man_sha, "MANIFESTO_DADO_DA_RODADA_v416.json": data_sha,
           "rodada_v416.py": sha(os.path.join(HERE, "rodada_v416.py")),
           "conferir_pos_rodada_v416.py": sha(os.path.join(HERE, "conferir_pos_rodada_v416.py"))}
    page_sha = [sha(p) for p in PAGE]
    page_frozen = [pinned.get("o_que_fica_claro_v416\\" + os.path.basename(p)) for p in PAGE]
    if mrev.get("candidato_sha256") != s or any(pinned.get(n) != now[n] for n in CHAIN) or page_frozen != page_sha:
        refuse(6, "the frozen review manifest is not pinned by the approval, or the candidate, the launch chain or the page changed after the review")
    # the approval itself, read once and pinned by hash: the third party's own approving parecer of that frozen revision, or,
    # by the author's order of 23/11/2026 (his own bytes, pinned above), the manager's own review of it
    pp = rev.get("parecer") or ""
    par = rd(pp) if os.path.isfile(pp) else b""
    par_lines = par.decode("utf-8", "replace").splitlines()[:2]
    rev_dir = os.path.basename(os.path.dirname(mp)) if mp else ""
    bound = bool(par and hashlib.sha256(par).hexdigest() == rev.get("parecer_sha256") and len(par_lines) == 2
                 and par_lines[1].strip() == "CANDIDATO: %s" % s and os.path.basename(mp) == "MANIFESTO_%s.json" % rev_dir
                 and os.path.getmtime(pp) > os.path.getmtime(mp))
    third = (bound and par_lines[0].strip() in ("VEREDITO: APROVADO", "VEREDITO: APROVADO_COM_RESSALVAS")
             and os.path.basename(pp) == "PARECER_CODEX_%s.md" % rev_dir)
    order = rd(order_p) if (order_p and os.path.isfile(order_p)) else b""
    own = (bound and par_lines[0].strip() == MANAGER_VERDICT and os.path.basename(pp) == "REVISAO_DA_GERENCIA_%s.md" % rev_dir
           and bool(order) and hashlib.sha256(order).hexdigest() == AUTHOR_ORDER_SHA256)
    if not (third or own):
        refuse(6, "the approval is bound neither to the third party's approving parecer of the frozen revision nor to the "
                  "manager's review of it under the author's order of 23/11/2026 (his own bytes)")
    review_by = "terceiro" if third else "gerencia, por ordem do autor de 23/11/2026"
    # the v415 seal whose pins the TeX probe uses: the one the frozen review manifest pins, read once where it is used
    SEAL.update({"sha256": mrev.get("selo_v415_sha256"), "base": man.get("base_sha256")})
    if not (isinstance(SEAL["sha256"], str) and len(SEAL["sha256"]) == 64 and SEAL["base"]):
        refuse(6, "the frozen review manifest does not pin the v415 seal")
    # the author's word: his own bytes in the fixed form «1: concordo», and a receipt that says so, pinned by hash
    word = rev.get("palavra_do_autor") or {}
    rp = word.get("recibo") or ""
    rp_sha, receipt = load_json(rp) if os.path.isfile(rp) else (None, {})
    if rp_sha is None or rp_sha != word.get("recibo_sha256"):
        receipt = {}
    fala_p = receipt.get("fala") or ""
    if receipt and not (isinstance(fala_p, str) and os.path.isabs(fala_p)):
        refuse(6, "the receipt's path fala is not absolute (%r): every path in the receipt must be absolute" % (fala_p,))
    fala = rd(fala_p) if os.path.isfile(fala_p) else b""
    fixed_form = re.fullmatch(rb"1: ?concordo", fala.strip(b"\r\n")) is not None   # the author's bytes as typed; only line ends around them are admitted, and the space after «1:» is optional
    if not (fixed_form and receipt.get("pergunta") == 1 and receipt.get("decisao") == "CONCORDA" and receipt.get("candidato_sha256") == s
            and receipt.get("pagina_sha256") == page_sha and hashlib.sha256(fala).hexdigest() == receipt.get("fala_sha256")):
        refuse(6, "the author's answer to question 1 is not «1: concordo» (with or without the space after «1:»), or its receipt is not pinned to this candidate and this page")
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
    # python.exe and pythonw.exe; a process whose command line cannot be read (null, empty or blank) counts as a failed reading
    rc, n = ps("$ErrorActionPreference = 'Stop'; try { $p = @(Get-CimInstance Win32_Process | Where-Object { $_.Name -in @('python.exe', 'pythonw.exe') }); "
               "'#' + @($p | Where-Object { %s }).Count + '/' + @($p | Where-Object { %s }).Count } catch { 'ERRO'; exit 1 }"
               % (OTHER_UM_PRED, UNREADABLE_PRED))
    if rc != 0 or n != "#0/0":
        refuse(10, "another um.py may be running, or a python command line cannot be read (%r)" % n)
    # the program's own check of all its pinned inputs, on the copy in the run folder, before anything is touched
    shutil.copyfile(CAND, os.path.join(RUN, "um.py"))
    if sha(os.path.join(RUN, "um.py")) != s:
        refuse(9, "the copy of the candidate in the run folder differs")
    want_n = len(data["arquivos"]) + len(data["ao_lado"]) + len(data.get("casa") or [])
    probe = inputs_probe()
    if probe is None or probe[1] or probe[0] < want_n:
        refuse(9, "the program's own check of its pinned inputs does not pass: %r" % (probe if probe is None else (probe[0], probe[1][:10]),))
    tx = trusted_exe("pdflatex")
    if not tx:
        refuse(11, "pdflatex absent from the absolute PATH directories")
    ce = candidate_tex_exe()
    if ce is None or os.path.normcase(ce) != os.path.normcase(tx):
        refuse(11, "the program's own lookup would pick %r, not the pdflatex the preflight checks (%r)" % (ce, tx))
    if not tex_works(tx) or not article_compiles(tx):     # the very path compared above, in the identification and the three passes
        refuse(11, "pdflatex does not compile the article inside a job with the run's limits (preamble, then both passes of the sealed article)")
    if run_in_job([sys.executable, "-c", "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)"], HERE, 300)[0] != 0:
        refuse(12, "this python does not see the GPU (probed inside a job with the run's limits)")
    st = task_state()
    lis, n_srv = listening(), servers()
    if st is None or lis is None or n_srv is None:
        refuse(13, "server state unreadable")
    _o = owners()                 # ONE observation validates and fixes the identity of THIS execution
    if _o is None or not native_identity(_o) or len({p for p, _, _ in _o}) > 1:
        refuse(13, "port 8081 is unreadable, or held by a process that is not the native server")
    if _o:
        EXPECTED.update({"path": _o[0][2], "pid": _o[0][0]})
    if os.path.exists(MARK_V414):
        refuse(14, "a marker left by a v415 run exists (%s): the native server state it records is handled first; nothing was touched" % MARK_V414)
    if os.path.exists(MARK):
        try:
            MARKED.update(load_json(MARK)[1])
        except Exception as e:
            refuse(14, "an earlier run's marker exists but cannot be read (%r); nothing was touched" % (e,))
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
           "python": sys.executable, "servidor_estava_ligado": was_on, "servidor_ligado_agora": on_now, "revisao_sha256": rev_sha,
           "selo_v415_sha256": SEAL.get("sha256"), "revisao_por": review_by,
           "ordem_do_autor_sha256": None if third else AUTHOR_ORDER_SHA256}
    rec_p = os.path.join(HERE, "RODADA_v416_%s.json" % run_id)
    proc, job, out, times, watcher = None, None, None, None, None
    done = threading.Event()
    fatal = {"failed": False, "why": []}
    desc = {"left": None}           # live processes found in the job after the program exited (code 23)
    state = {"eof": False, "eof_at": None, "closing": False}
    ctl = threading.Lock()          # held by the watch during a restop of the server; the closing takes it before restoring
    adm = threading.Lock()          # short: the closing mark, an end request and the admission of a restop are decided under it
    ctrl = {"end_req": None, "end_next": 0.0, "ended": False, "stall": False, "order": [],    # order: decided under adm
            "watch_end": None, "watch_seen_dead": False}     # watch_end: the account the watch leaves on every way out
    internal, refused = [], None
    stdout_p = os.path.join(RUN, "rodada_v416_stdout.txt")

    def terminal(why):
        fatal["failed"] = True
        fatal["why"].append(why)

    def request_end(why):
        """Ask the controller to end the run's job (the controller is the only one that ends it); the first reason stays."""
        with adm:
            if ctrl["end_req"] is None:
                ctrl["end_req"] = why

    ceil = {"t0": None, "marked": False}

    forced = []     # every forced end of the tree, with its reason and whether it was confirmed (the checker requires none)
    rec["encerramentos_forcados"] = forced

    def end_run(why):
        """End this run's whole process tree through its job object: TerminateJobObject; if the end is not confirmed in 60 s,
        the program's own handle and the job again, for another 60 s. True only when the job reads zero live processes and
        the program has exited. Never raises; every call is recorded; a failure is terminal (code 19)."""
        gone = False
        try:
            log(why + ": ending this run's whole process tree through its job object")
            for attempt in range(2):
                sent = job_terminate(job)
                if attempt == 1:
                    try:
                        proc.kill()      # TerminateProcess through this launcher's own handle on its own child
                    except BaseException:
                        pass
                for _ in range(60):
                    if job_active(job) == 0 and proc.poll() is not None:
                        gone = True
                        break
                    time.sleep(1)
                log("job terminate sent: %s ; attempt %d ; whole tree confirmed ended: %s" % (sent, attempt + 1, gone))
                if gone:
                    break
        except BaseException as e:
            gone = False
            try:
                log("end_run: %r" % (e,))
            except BaseException:
                pass
        forced.append({"motivo": why, "confirmado": gone})
        if not gone:
            terminal("the run's process tree could not be confirmed ended (%s)" % why)
        return gone

    fin = {"closing": 0, "ended": False, "restore_failed": False, "tree": None}

    def closing():
        """The run's closing, run once (finish): the closing mark and the signal to the watch; then, inside one safety net,
        every step guarded: the server control, the end of the watch and its account, the run's tree, the files, the job, the
        restoration and the marker. One that does not reach its end is accounted by unfinished_closing."""
        try:
            with adm:                  # under the lock where a restop is admitted: from here none is (nothing written under it)
                state["closing"] = True
                ctrl["order"].append(["fechamento marcado", round(time.monotonic() - ceil["t0"], 3) if ceil["t0"] is not None else None])
        except BaseException as e:
            state["closing"] = True
            internal.append("closing mark: %r" % (e,))
        try:
            done.set()                 # signalled to the watch before any write to the log
        except BaseException as e:
            internal.append("closing signal: %r" % (e,))
            try:
                done.set()             # once more: a watch that is not told goes on until the wait for it ends
            except BaseException as e2:
                internal.append("closing signal, second try: %r" % (e2,))
        got_ctl, watch_alive, tree_unconfirmed = False, False, True
        try:                           # one safety net: an error here leaves the closing without its end
            held = False
            try:
                held = ctl.acquire(timeout=1200)   # waits for a stop in progress (its budget is 600 s); then none can start
                if held:
                    got_ctl = True
                else:
                    terminal("the watch still held the control of the server 1200 s after the run's end")
            except BaseException as e:       # without the control, as with its timeout: terminal, and the server is not restarted
                got_ctl = False
                terminal("the control of the server could not be acquired: %r" % (e,))
            finally:
                if held:                     # taken only to wait: given back whatever happened, so that a watch waiting for it sees the closing
                    try:
                        ctl.release()
                    except BaseException as e:   # counted, and given back once more (a second release of a free lock only raises)
                        internal.append("server control release: %r" % (e,))
                        try:
                            ctl.release()
                        except BaseException:
                            pass
            log_safe("closing: no stop of the server is admitted any more; the server control was %s" % ("obtained" if got_ctl else "not obtained"))
            watch_alive = False
            try:
                if watcher is not None:
                    watcher.join(WATCH_JOIN_S)   # every step of the watch is time-bounded
                    watch_alive = watcher.is_alive()
                    if watch_alive:
                        terminal("the watch did not end within %d s of the run's end" % WATCH_JOIN_S)
                    elif ctrl["watch_end"] is None:
                        terminal("the watch ended without an account of its end")
            except BaseException as e:
                internal.append("watch join: %r" % (e,))
            rec["fim_da_vigilancia"] = "nao iniciada" if watcher is None else "nao terminou" if watch_alive else ctrl["watch_end"]
            tree_unconfirmed = False
            try:
                if proc is not None and (proc.poll() is None or job_active(job) != 0):
                    end_run("the run is being closed")
                tree_unconfirmed = proc is not None and (proc.poll() is None or job_active(job) != 0)
            except BaseException as e:
                tree_unconfirmed = True
                terminal("closing the run tree failed: %r" % (e,))
            if tree_unconfirmed:            # what is left is ended by Windows when this launcher closes the job (KILL_ON_JOB_CLOSE)
                terminal("the run's tree could not be confirmed ended at the closing: the native server is not restarted")
            rec["arvore_confirmada_no_fechamento"] = not tree_unconfirmed
            fin["tree"] = not tree_unconfirmed
            for fh in (out, times):
                try:
                    if fh is not None and not fh.closed:
                        fh.close()
                except BaseException as e:
                    internal.append("closing a file: %r" % (e,))
            try:
                if job is not None and watch_alive:
                    internal.append("the job handle was kept open: the watch is still alive (it closes when this launcher exits)")
                elif job is not None and not job_close(job):
                    internal.append("the job handle could not be closed")
            except BaseException as e:
                internal.append("job close: %r" % (e,))
            if UNCONFIRMED_HELPERS:
                terminal("a helper of the stop may still be alive: %s" % UNCONFIRMED_HELPERS)
            if was_on:
                if not got_ctl or UNCONFIRMED_HELPERS or tree_unconfirmed:   # something could still stop or contend: not restarted
                    ok = False
                    rec["restauracao"] = "nao tentada"
                    log_safe("restore not attempted: the watch or a stop helper could still stop the server, or the run's tree was not confirmed ended")
                else:
                    try:
                        ok = start_server()
                    except BaseException as e:
                        ok = False
                        log_safe("restore failed: %r" % (e,))
                    rec["restauracao"] = "feita" if ok else "tentada e falhou"
                fin["restore_failed"] = not ok
                rec["servidor_religado"] = ok
                log_safe("server restarted: %s" % ok)
            else:
                rec["restauracao"] = "nao devida"
            try:
                if os.path.exists(MARK) and not fin["restore_failed"]:
                    os.remove(MARK)
            except BaseException as e:
                internal.append("marker: %r" % (e,))
            fin["ended"] = True
        except BaseException as e:
            internal.append("closing: %r" % (e,))

    def unfinished_closing():
        """The closing did not reach its end (an error interrupted it): what it did not do is counted as not done. No stop of
        the server is admitted any more. With a program created and its tree not examined by the closing, the failure is
        terminal (19: what is left is ended by Windows when this launcher exits and its job handle closes). If the server
        was on and its restoration was not accounted, it counts as not restarted (18) and the marker stays."""
        state["closing"] = True
        try:
            done.set()
        except BaseException:
            pass
        internal.append("the closing did not reach its end")
        if proc is not None and fin["tree"] is None:
            terminal("the run's tree was not confirmed ended: the closing did not reach that step")
        rec.setdefault("arvore_confirmada_no_fechamento", False)
        rec.setdefault("fim_da_vigilancia", "nao conferido")
        if was_on and "servidor_religado" not in rec:
            fin["restore_failed"] = True
            rec["servidor_religado"] = False
            rec["restauracao"] = "nao concluida"

    def append_line(code):
        """Append the launcher's line to the run's stdout, flushed to disk, and confirm it by reading the file back; True
        with the sha256 of the stdout without that line, or False."""
        line = ("LANCADOR_RC=%d RODADA_ID=%s\n" % (code, run_id)).encode()
        try:
            if not os.path.isfile(stdout_p):
                raise OSError("the run's stdout file is missing")
            with open(stdout_p, "rb") as f:          # only the last byte decides the line end (a log can be large)
                f.seek(0, 2)
                size0 = f.tell()
                if size0:
                    f.seek(-1, 2)
                last0 = f.read(1) if size0 else b""
            lead = b"" if (not size0 or last0 == b"\n") else b"\n"     # a partial last line of the program is closed first
            with open(stdout_p, "ab") as f:
                f.write(lead + line)
                f.flush()
                os.fsync(f.fileno())
            with open(stdout_p, "rb") as f:          # read back only the tail: the line, and the byte before it
                f.seek(0, 2)
                size = f.tell()
                f.seek(max(0, size - len(line) - 1))
                tail = f.read()
            if not (tail.endswith(line) and (size == len(line) or tail[:-len(line)][-1:] == b"\n")):
                raise OSError("the launcher's line is not the last whole line read back")
            h_ = hashlib.sha256()
            with open(stdout_p, "rb") as f:          # the stdout without the launcher's line, streamed
                left_ = size - len(line)
                while left_ > 0:
                    ch = f.read(min(1 << 22, left_))
                    if not ch:
                        raise OSError("the stdout ended before its expected size")
                    h_.update(ch)
                    left_ -= len(ch)
            rec["stdout_sha256_sem_linha_do_lancador"] = h_.hexdigest()
            return True
        except BaseException as e:
            log_safe("the launcher line could not be written and confirmed: %r" % (e,))
            return False

    def decide_and_emit():
        """Decide the effective code from what is known now and emit it: the launcher's line first (the last of the run's
        stdout, confirmed by reading it back), then the run record; then the code is fixed as the process's exit code. Called
        again only after an error (finish), and then it decides again, with that error recorded."""
        log_safe("closing run %s: the effective code is decided now" % run_id)     # the last line of the launcher's log before the decision
        try:
            log_flush(LOG_FLUSH_S)      # the queued lines written, or counted as failed, before the code is decided
        except BaseException as e:
            LOG_FAILED.append("the wait for the log queue failed: %r" % (e,))
        log_failed = list(LOG_FAILED)      # one copy: the summary below and the list in the record have the same cut
        internal_now = list(internal)
        if log_failed:
            internal_now.append("log lines not written: %d failure(s): %s%s" % (len(log_failed), "; ".join(log_failed[:10]),
                                                                              " (the complete list in falhas_do_log)" if len(log_failed) > 10 else ""))
        rec["falhas_do_log"] = log_failed
        # 19 terminal (watch, tree end, limit), 18 the server not restarted, 21 internal failure, 23 descendants alive after the
        # program, else the refusal, else the program's code; 22 (below) only replaces a 0
        prog = rec.get("rc", 1)
        prog_exit = prog if (type(prog) is int and 0 <= prog <= 255) else 26   # e.g. a Windows status 0xC0000005: 26, the original stays in rc
        final = (19 if fatal["failed"] else 18 if fin["restore_failed"] else 21 if internal_now
                 else 23 if (desc["left"] or (forced and refused is None))
                 else refused if refused is not None else prog_exit)
        if type(final) is not int or not 0 <= final <= 255:
            final = 21
        rec["ordem_sob_a_trava_curta"] = ctrl["order"]      # the admissions of a restop and the closing mark, in the order decided
        rec["fechamento_completo"] = fin["ended"]
        rec.update({"rc_final_do_lancador": final, "falha_terminal": fatal["why"], "falha_interna": internal_now, "recusa": refused,
                    "descendentes_vivos_depois_do_programa": desc["left"], "fim": datetime.datetime.now().isoformat(timespec="seconds")})
        started = proc is not None   # the program was created: its stdout file must exist and must take the launcher's line
        # the line first, confirmed; the record that lets the checker accept a success only after it
        if started and not append_line(final):
            rec.pop("stdout_sha256_sem_linha_do_lancador", None)
            if final == 0:
                final = 22
                append_line(final)      # a correction line, so that the last line does not say 0; it may fail too (declared)
            rec["rc_final_do_lancador"] = final
        try:
            write_json_atomic(rec_p, rec)
        except BaseException as e:
            log_safe("the run record could not be written: %r" % (e,))
            if final == 0:
                final = 22
                if started:
                    append_line(final)  # the last line now says 22 (if the file still takes a line)
            rec["rc_final_do_lancador"] = final
            try:                        # once more, with the code the last line says: no record with another code is left if it can be replaced
                write_json_atomic(rec_p, rec)
            except BaseException as e2:
                log_safe("the run record could not be written on the second try either: %r" % (e2,))
        _FIXED["rc"] = final            # from here this is the process's exit code, whatever happens
        log_safe("launcher exit code %d (run %s)" % (final, run_id), to_file=False)   # console only, through the queue
        return final

    def finish(why):
        """The run's closing and the emission of its code. Entered from the end of the body; entered again only after an
        error (from _main's last lines, or from main when something escaped _main), and then nothing done is done again: the
        closing runs once; one that did not reach its end is accounted once; the decision and the emission are tried up to
        three times, every failed try recorded as an internal failure and decided again. Returns the fixed code."""
        if _FIXED["rc"] is not None:
            return _FIXED["rc"]
        if why is not None:
            internal.append(why)
        if fin["closing"] == 0:
            fin["closing"] = 1
            closing()
        if not fin["ended"] and fin["closing"] != 2:
            fin["closing"] = 2
            unfinished_closing()
        for attempt in range(3):
            try:
                if _FIXED["rc"] is None:
                    decide_and_emit()
                return _FIXED["rc"]
            except BaseException as e:
                try:
                    internal.append("the decision or the emission failed (try %d): %r" % (attempt + 1, e))
                except BaseException:
                    pass
        return _FIXED["rc"] if _FIXED["rc"] is not None else 21

    try:    # atomic: a failed write keeps an earlier marker intact, and nothing has been touched yet
        write_json_atomic(MARK, {"quando": rec["inicio"], "restaurar": was_on, "pid_lancador": os.getpid(), "executavel": RESTORE.get("path"),
                                 "para_religar": "Start-ScheduledTask -TaskName '%s'" % TASK})
    except Exception as e:
        refuse(25, "the marker could not be written (%r); nothing was touched" % (e,))
    _FINISH[0] = finish             # from here whatever escapes _main is taken to the closing and to the emission (main)
    try:
        if on_now:
            log("stopping the native model server")
            if not stop_server(require_pid=True):
                refuse(15, "the native server could not be stopped by the identity observed in this execution")
        if listening() is not False or servers() != 0:
            refuse(15, "the server did not stop; nothing is swept by name")
        try:
            nv = trusted_exe("nvidia-smi")
            if nv is None:
                raise OSError("nvidia-smi absent from the absolute PATH directories")
            q = subprocess.run([nv, "--query-gpu=memory.free", "--format=csv,noheader,nounits"], capture_output=True, timeout=60)
            if q.returncode != 0:
                raise OSError("nvidia-smi returned %d" % q.returncode)
            free = int(q.stdout.decode().strip().split("\n")[0])
        except Exception as e:
            refuse(16, "the free VRAM could not be read (%r)" % (e,))
        rec["vram_livre_mib"] = free
        if free < MIN_FREE_VRAM_MIB:
            refuse(16, "only %d MiB of VRAM free" % free)
        rc_m, out_m = ps("$ErrorActionPreference = 'Stop'; try { '#' + [string][int64](Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory } catch { 'ERRO'; exit 1 }")
        if rc_m != 0 or not out_m.startswith("#") or not out_m[1:].isdigit():
            refuse(16, "the free virtual memory could not be read (%r)" % (out_m,))
        free_commit = int(out_m[1:]) // 1024
        rec["memoria_virtual_livre_mib"] = free_commit
        rec["compiladores_lean_em_paralelo"] = LEAN_JOBS
        if free_commit < MIN_FREE_COMMIT_MIB:
            refuse(16, "only %d MiB of virtual memory free; %d Lean compilers at once need %d MiB" % (free_commit, LEAN_JOBS, MIN_FREE_COMMIT_MIB))
        shutil.copyfile(CAND, os.path.join(RUN, "um.py"))
        if sha(os.path.join(RUN, "um.py")) != s:
            refuse(17, "copy differs")
        env = run_env()                 # the run reads what the trace read, offline
        job = job_create()
        if job is None:
            refuse(20, "the job object for the run's process tree could not be created")
        times_p = os.path.join(HERE, "rodada_v416_stdout_tempos.jsonl")
        for p_old in (stdout_p, times_p):          # the output of an earlier attempt is put aside, never truncated
            if os.path.exists(p_old):
                os.rename(p_old, "%s.anterior_%s" % (p_old, run_id))
        out = open(stdout_p, "wb")
        times = open(times_p, "w", encoding="utf-8")
        times.write(json.dumps({"inicio": True, "rodada_id": run_id, "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}) + "\n")
        proc = subprocess.Popen([sys.executable, "um.py"], cwd=RUN, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        rec["pid"] = proc.pid
        if not job_assign(job, proc):
            proc.kill()   # it is still waiting for the One: nothing of the rite ran; ended through its own handle
            refuse(20, "the run's process could not be placed in the job object; it was ended before the One")
        t0 = time.monotonic()           # the run's clock starts before the One is released
        ceil["t0"] = t0
        proc.stdin.write(b"1\n")        # the One, only after the program is inside the job
        proc.stdin.close()
        log("run %s started pid=%d candidate=%s free=%d MiB" % (run_id, proc.pid, s[:16], free))
        last = {"t": t0}

        def watch():
            """Every 60 s (plus the time of its queries), while the output lasts and no end was asked: a conclusive reading of
            the port (three attempts, 5 s apart). The watch decides nothing about the output or the clock: an unreadable port,
            an error or a refused restop are terminal (19), and it asks the controller to end the job. Before every attempt,
            and under the short lock before a failure becomes terminal, it checks that the output lasts, no end was asked and
            the closing has not begun: a late failure is not counted. A server that came back is stopped again only if that
            stop is admitted, under the server control and the short lock (the clock read first, then the state): never after
            the closing began, never once an end was asked or the end of the output was published, never past the ceiling on
            the watch's own clock (the verdict on the ceiling is the controller's). Nothing is written under the short lock.
            Its whole body, the 60 s wait included, runs under one guard: an error of a query is a failed attempt; any other
            error is revalidated like a failed query (always counted once a stop had been admitted in that cycle) and the
            watch then ends. Every way out leaves its account in ctrl["watch_end"]: "normal" (the closing signalled it), "erro
            contado" or "erro tardio, nao contado". A watch thread that ended with no account is terminal: the controller
            checks it during the run and the closing checks it at the end."""
            def over():
                return done.is_set() or state["eof"] or ctrl["end_req"] is not None or state["closing"]
            in_stop = False                 # True once a stop of the server was admitted in the current cycle: its result is kept
            try:
                while not done.wait(60):
                    in_stop = False
                    if over():
                        continue            # the run is being ended, its output is over, or the closing began
                    lis_, skipped = None, False
                    for _ in range(3):
                        with adm:           # each attempt admitted under the short lock (it may begin and end after the end of the output)
                            go = not (state["eof"] or ctrl["end_req"] is not None or state["closing"])
                        if not go or done.is_set():
                            skipped = True
                            break
                        try:
                            lis_ = listening()
                        except BaseException as e:  # any error of the query is a failed attempt, revalidated below like the others
                            lis_ = None
                            log("a reading of port 8081 raised %r" % (e,))
                        if lis_ is not None:
                            break
                        time.sleep(5)
                    if done.is_set():
                        break
                    if skipped:
                        continue
                    if lis_ is None:
                        with adm:           # it counts only if the output still lasts, no end was asked and no closing began
                            counts = not (state["eof"] or ctrl["end_req"] is not None or state["closing"])
                            if counts:
                                terminal("port 8081 unreadable three times during the run")
                                ctrl["end_req"] = "port unreadable during the run"
                        if not counts:
                            log("a reading of port 8081 failed after the output ended, an end was asked or the closing began: not counted")
                    elif lis_:
                        stopped = True
                        with ctl:
                            with adm:
                                if state["closing"]:
                                    break
                                now_w = time.monotonic()      # the clock first, then the state, all under the short lock
                                admit = ctrl["end_req"] is None and not state["eof"] and now_w - t0 <= CEILING_S
                                ctrl["order"].append(["parada admitida" if admit else "parada nao admitida", round(now_w - t0, 3)])
                            log("the server came back during the run: stopping it again (same executable, new pid)" if admit else
                                "the server came back, but no stop is admitted: an end was asked, the output is over, or the ceiling passed")
                            if admit:
                                in_stop = True
                                stopped = stop_server(require_pid=False, budget=600)   # without the observed identity: a refusal
                        if not stopped:     # the result of an admitted stop is kept
                            terminal("restop refused")
                            request_end("restop refused")
                ctrl["watch_end"] = "normal"
            except BaseException as e:      # revalidated like a failed query, unless a stop had been admitted; the watch ends
                counts = True
                try:
                    with adm:
                        counts = in_stop or not (state["eof"] or ctrl["end_req"] is not None or state["closing"])
                        if counts:
                            terminal("watch failed: %r" % (e,))
                            if ctrl["end_req"] is None:
                                ctrl["end_req"] = "watch failed"
                except BaseException as e2:
                    terminal("watch failed: %r ; and its revalidation: %r" % (e, e2))
                ctrl["watch_end"] = "erro contado" if counts else "erro tardio, nao contado"
                if not counts:
                    log_safe("an error of the watch (%r) came after the output ended, an end was asked or the closing began: not counted" % (e,))

        def serve_end():
            """The controller is the only one that ends the job: an end that was asked is carried out; one that is not
            confirmed is tried again END_RETRY_S later (every try is recorded)."""
            if ctrl["end_req"] is not None and not ctrl["ended"] and time.monotonic() >= ctrl["end_next"]:
                if end_run(ctrl["end_req"]):
                    ctrl["ended"] = True
                else:
                    ctrl["end_next"] = time.monotonic() + END_RETRY_S

        def stalled(now_):
            if not ctrl["stall"] and now_ - last["t"] > STALL_S:
                ctrl["stall"] = True
                terminal("no new line of output for %d s" % STALL_S)   # a failure even if the program had exited 0
                request_end("no new line of output for %d s" % STALL_S)

        def watch_check():
            """The watch lasts as long as the run. If its thread ended, the account it left decides: a counted error has
            already asked for the end, a late one counts nothing; with no account at all the failure is terminal."""
            if not ctrl["watch_seen_dead"] and not watcher.is_alive():
                ctrl["watch_seen_dead"] = True
                if ctrl["watch_end"] is None:
                    terminal("the watch ended during the run without an account of its end")
                    request_end("the watch ended during the run without an account of its end")

        watcher = threading.Thread(target=watch, daemon=True)
        watcher.start()
        # The controller: it polls the program's pipe without blocking, reads only the bytes already there, and decides in
        # this one thread the end of the output, the ceiling, the stall and held output. Every "not ended" it acts on was
        # observed by a poll begun after its clock reading, so no decision contradicts an end already returned.
        hp = pipe_handle(proc.stdout)
        h, i, last_byte, pend = hashlib.sha256(), 0, b"\n", b""
        gone_at = held_since = empty_bytes = job_empty_at = None
        n_job, next_job_read, abandoned = None, 0.0, False
        try:
            while True:
                now = time.monotonic()
                pk = pipe_peek(hp)                      # begun after `now`
                avail, broken = (0, False) if pk is None else pk
                if pk is None:
                    terminal("the program's output pipe could not be read")
                    request_end("the program's output pipe could not be read")
                    abandoned = True
                elif not ceil["marked"] and now - t0 > CEILING_S:
                    ceil["marked"] = True
                    terminal("the %d s ceiling was reached before a poll observed the end of the output" % CEILING_S)
                    if not broken:
                        request_end("the %d s ceiling was reached" % CEILING_S)
                if avail:
                    try:
                        data = pipe_read(proc.stdout, min(avail, 1 << 16))
                    except OSError as e:        # bytes a poll showed could not be read: as an unreadable pipe
                        data, avail = b"", 0
                        terminal("the program's output pipe could not be read (%r)" % (e,))
                        request_end("the program's output pipe could not be read")
                        abandoned = True
                    if empty_bytes is not None:
                        empty_bytes += len(data)
                    parts = (pend + data).split(b"\n")
                    pend = parts.pop()
                    for body in parts:
                        line = body + b"\n"
                        i += 1
                        last["t"] = time.monotonic()
                        out.write(line)
                        out.flush()
                        h.update(line)
                        last_byte = b"\n"
                        times.write(json.dumps({"linha": i, "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "bytes": len(line)}) + "\n")
                        times.flush()
                elif broken:
                    with adm:                   # published under the short lock where a restop is admitted
                        state["eof_at"], state["eof"] = now, True     # the end, observed by the poll begun at `now`
                    break
                if not abandoned:
                    stalled(now)
                    if proc.poll() is not None:
                        if gone_at is None:
                            gone_at = now
                        if now >= next_job_read:
                            n_job, next_job_read = job_active(job), now + 1
                            if n_job == 0 and job_empty_at is None:
                                job_empty_at = time.monotonic()     # the job confirmed empty, after this probe
                        if n_job == 0:                  # nothing of the job alive, and the write end of the output still open
                            if empty_bytes is None:
                                empty_bytes = 0
                            # this probe began after the job was confirmed empty and found the pipe drained and still open
                            drained_open = not avail and job_empty_at is not None and now >= job_empty_at
                            if drained_open and held_since is None:
                                held_since = now        # from here every byte comes from outside the job
                            if (drained_open and now - held_since > HELD_OUTSIDE_QUIET_S) or empty_bytes > HELD_OUTSIDE_BYTES:
                                terminal("the program exited and its job is empty, but the write end of its output stayed open "
                                         "(%d bytes arrived after the job was empty): held outside its job (residue b); the output "
                                         "is no longer read" % empty_bytes)
                                abandoned = True
                        elif now - gone_at > PARENT_GRACE_S and ctrl["end_req"] is None:
                            desc["left"] = n_job if n_job is not None else "ilegivel"
                            request_end("the program exited and its output is still held (%r live in the job)" % (n_job,))
                watch_check()
                serve_end()
                if abandoned:
                    break
                if not avail:
                    time.sleep(POLL_S)
        finally:
            if pend:                                # the last output did not end a line: written however the loop ends
                i += 1
                out.write(pend)
                out.flush()
                h.update(pend)
                last_byte = pend[-1:]
                times.write(json.dumps({"linha": i, "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "bytes": len(pend)}) + "\n")
                times.flush()
                pend = b""
        while not abandoned and proc.poll() is None:   # the output is over; the program itself must end too
            stalled(time.monotonic())
            serve_end()
            time.sleep(POLL_S)
        code = proc.wait() if proc.poll() is not None else None
        if code is None:                # absent: written as such, never invented
            terminal("the program could not be confirmed ended: its code is absent")
        left = job_active(job)
        for _ in range(10):       # read again for up to 10 s: an unreadable count, or a console host that ends just after the program
            if left == 0:
                break
            time.sleep(1)
            left = job_active(job)
        rec["processos_vivos_no_job_ao_fim_do_programa"] = left
        if left is None:          # an unreadable job: end the tree; only a confirmed end lets the run go on
            end_run("the program ended and its job could not be read")
        elif left > 0:            # descendants alive after the program ended: a failure of the run (23), ended through the job
            desc["left"] = left
            end_run("the program ended leaving %d live process(es) in its job" % left)
        if last_byte != b"\n":    # the program's last output did not end a line: RITO_RC goes on a line of its own
            out.write(b"\n")
        out.write(("RITO_RC=%s\n" % ("AUSENTE" if code is None else code)).encode())
        out.close()
        times.write(json.dumps({"fim": True, "linhas": i, "sha256_antes_do_trailer": h.hexdigest(),
                                "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}) + "\n")
        times.close()
        rec.update({"rc": code, "segundos": round(time.monotonic() - t0), "linhas": i})
        log("run ended rc=%s in %d s" % (code, rec["segundos"]))
    except SystemExit as e:     # a refusal after the marker keeps its code, unless something terminal or internal happened
        refused = e.code if isinstance(e.code, int) else None
        if refused is None:
            internal.append("refusal without an integer code: %r" % (e.code,))
    except BaseException as e:
        internal.append("launcher body: %r" % (e,))
        log_safe("launcher body failed: %r" % (e,))

    try:
        return finish(None)
    except BaseException as e:      # an error that the closing's and the emission's own guards did not take: entered again
        return finish("the closing or the emission was interrupted: %r" % (e,))


if __name__ == "__main__":
    # the fixed code (after a run, already in the record and in the run's stdout) is the process's exit code: the
    # interpreter's own finalization (a console that fails to flush gives 120) never replaces it
    try:
        process_exit()
    except BaseException:          # an error in the exit path itself
        pass
    os._exit(exit_code())
