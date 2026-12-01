# -*- coding: utf-8 -*-
"""rodada_v414.py -- the single complete run of v414 (contract R1, section 4.2).

usage: python -X utf8 rodada_v414.py --revisao REVISAO_APROVADA_v414.json
Refuses without the third-party approval pinned to the candidate's sha256 and to the frozen review manifest, and without the author's word on the
page. Stops the native model server the house way: the scheduled task (its state must read stopped), then one observation of the port owner (PID,
name, executable) validated against the identity observed by THIS execution, then the house stop script, which ends the owner of the port (it takes
no PID; the window between the observation and the script is declared). The marker of an earlier run only says what to restore; it never authorizes
a stop. No sweep by name. Every query distinguishes a failed reading from an empty one. The server is restored at the end whatever happens, and the
launcher's effective exit code is written last in the run's stdout (LANCADOR_RC), after the watch and the restoration.
"""
import argparse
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


def log(msg):
    line = "%s %s" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 22), b""):
            h.update(ch)
    return h.hexdigest()


def ps(cmd, timeout=120):
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", cmd], capture_output=True, timeout=timeout)
    return r.returncode, r.stdout.decode("utf-8", "replace").strip()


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
    return o[1:] if rc == 0 and re.fullmatch(r"#[A-Za-z]+", o) else None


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
        if st != "Running":
            return True
        time.sleep(5)
    log("stop not sent: the scheduled task still reads Running")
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
    man = json.load(open(os.path.join(HERE, "CANDIDATO_v414.json"), encoding="utf-8"))
    data = json.load(open(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json"), encoding="utf-8"))
    rev = json.load(open(a.revisao, encoding="utf-8"))
    s = sha(CAND)
    if not (rev.get("aprovado") is True and rev.get("candidato_sha256") == s == man["sha256"]):
        refuse(6, "no approval pinned to this candidate")
    # the frozen review manifest, pinned by the approval, must still pin this candidate and every file of the launch chain
    mp = rev.get("manifesto_rev") or ""
    mrev = json.load(open(mp, encoding="utf-8")) if os.path.isfile(mp) and sha(mp) == rev.get("manifesto_rev_sha256") else {}
    pinned = mrev.get("arquivos") or {}
    if mrev.get("candidato_sha256") != s or any(pinned.get(n) != sha(os.path.join(HERE, n)) for n in CHAIN):
        refuse(6, "the frozen review manifest is not pinned by the approval, or the candidate or the launch chain changed after the review")
    # the author's word: his own bytes in the fixed form «10: concordo», and a receipt that says so, pinned by hash
    word = rev.get("palavra_do_autor") or {}
    rp = word.get("recibo") or ""
    receipt = json.load(open(rp, encoding="utf-8")) if os.path.isfile(rp) and sha(rp) == word.get("recibo_sha256") else {}
    fala_p = receipt.get("fala") or ""
    fala = open(fala_p, "rb").read() if os.path.isfile(fala_p) else b""
    fixed_form = fala.strip(b"\r\n") == "10: concordo".encode("utf-8")   # the exact bytes; only line ends around it are admitted
    if not (fixed_form and receipt.get("pergunta") == 10 and receipt.get("decisao") == "CONCORDA" and receipt.get("candidato_sha256") == s
            and receipt.get("pagina_sha256") == [sha(p) for p in PAGE] and sha(fala_p) == receipt.get("fala_sha256")):
        refuse(6, "the author's answer to question 10 is not exactly «10: concordo», or its receipt is not pinned to this candidate and this page")
    pk = os.path.join(RUN, "tgl_kernel", ".lake", "packages")
    need = ("mathlib", "plausible", "LeanSearchClient", "importGraph", "proofwidgets", "aesop", "Qq", "batteries", "Cli")
    if sha(LAKE_MANIFEST) != man.get("lake_manifest_sha256"):
        refuse(7, "the Lean manifest used to check the packages is not the one the candidate embeds")
    revs = {p["name"]: p["rev"] for p in json.load(open(LAKE_MANIFEST, encoding="utf-8"))["packages"]}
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
        MARKED.update(json.load(open(MARK, encoding="utf-8")))
    RESTORE["path"] = EXPECTED.get("path") or MARKED.get("executavel")   # the marker only says what to restore
    on_now = bool(lis or n_srv or st == "Running")
    if on_now and not (EXPECTED.get("path") and EXPECTED.get("pid")):
        refuse(14, "the native server is on, but this execution could not observe its identity at the port (a marker never authorizes a stop)")
    was_on = on_now or bool(MARKED.get("restaurar"))
    if was_on and not RESTORE.get("path"):
        refuse(14, "the native server must be restored, but its executable is known neither by the port nor by the marker")
    if was_on and st in ("ABSENT", "Disabled"):
        refuse(14, "server on, and the task could not restart it")

    rec = {"inicio": datetime.datetime.now().isoformat(timespec="seconds"), "candidato_sha256": s, "python": sys.executable,
           "servidor_estava_ligado": was_on, "servidor_ligado_agora": on_now, "revisao_sha256": sha(a.revisao)}
    with open(MARK, "w", encoding="utf-8") as f:
        json.dump({"quando": rec["inicio"], "restaurar": was_on, "pid_lancador": os.getpid(), "executavel": RESTORE.get("path"),
                   "para_religar": "Start-ScheduledTask -TaskName '%s'" % TASK}, f)
    proc, done, watcher, restore_failed = None, threading.Event(), None, False
    fatal = {"failed": False, "why": []}
    refused = None
    stdout_p = os.path.join(RUN, "rodada_v414_stdout.txt")

    def end_run(why):
        """End this run's own process tree by its PID; True only when the run process is confirmed gone and taskkill did
        not fail on a live process. A failure is terminal (code 19); the process is then ended through its own handle."""
        log(why + ": ending this run's own process tree by pid")
        was_alive = proc.poll() is None
        r = subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        for _ in range(60):
            if proc.poll() is not None:
                break
            time.sleep(1)
        gone = proc.poll() is not None
        ok = gone and (r.returncode == 0 or not was_alive)
        log("taskkill rc=%d; run process gone: %s" % (r.returncode, gone))
        if not gone:
            proc.kill()   # TerminateProcess through the handle of this launcher's own child
        if not ok:
            fatal["failed"] = True
            fatal["why"].append("the run's process tree could not be confirmed ended (%s)" % why)
        return ok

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
        out = open(stdout_p, "wb")
        times = open(os.path.join(HERE, "rodada_v414_stdout_tempos.jsonl"), "w", encoding="utf-8")
        times.write(json.dumps({"inicio": True, "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}) + "\n")
        proc = subprocess.Popen([sys.executable, "um.py"], cwd=RUN, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        proc.stdin.write(b"1\n")
        proc.stdin.close()
        rec["pid"] = proc.pid
        log("run started pid=%d candidate=%s free=%d MiB" % (proc.pid, s[:16], free))
        t0 = time.time()
        last = {"t": t0}

        def watch():
            """Every 60 s: a conclusive reading of the port (three attempts, 5 s apart). An unreadable port, an exception,
            or a refused restop is terminal: the run's own tree is ended and the launcher exits 19."""
            while not done.wait(60):
                try:
                    lis_ = None
                    for _ in range(3):
                        lis_ = listening()
                        if lis_ is not None:
                            break
                        time.sleep(5)
                    if done.is_set():
                        return
                    if lis_ is None:
                        fatal["failed"] = True
                        fatal["why"].append("port 8081 unreadable three times during the run")
                        end_run("port unreadable during the run")
                        return
                    if lis_:
                        log("the server came back during the run: stopping it again (same executable, new pid)")
                        if not stop_server(require_pid=False):   # without the observed identity this is a refusal, never a stop by name
                            fatal["failed"] = True
                            fatal["why"].append("restop refused")
                            end_run("restop refused")
                            return
                except Exception as e:
                    log("watch: %r" % (e,))
                    fatal["failed"] = True
                    fatal["why"].append("watch failed: %r" % (e,))
                    try:
                        end_run("watch failed")
                    except Exception as e2:
                        log("end_run: %r" % (e2,))
                    return
                if time.time() - last["t"] > STALL_S or time.time() - t0 > CEILING_S:
                    end_run("no progress or ceiling reached")   # the child's code is then nonzero; a failed kill is terminal
                    return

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
        out.write(("RITO_RC=%d\n" % code).encode())
        out.close()
        times.write(json.dumps({"fim": True, "linhas": i, "sha256_antes_do_trailer": h.hexdigest(),
                                "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}) + "\n")
        times.close()
        rec.update({"rc": code, "segundos": round(time.time() - t0), "linhas": i})
        log("run ended rc=%d in %d s" % (code, rec["segundos"]))
    except SystemExit as e:     # a refusal after the marker keeps its code, unless the watch or the restoration failed
        refused = e.code
    finally:
        done.set()
        if watcher is not None:
            watcher.join()      # a stop in progress ends before the restart
        if proc is not None and proc.poll() is None:
            end_run("the run is being closed")
        if was_on:
            ok = start_server()
            restore_failed = not ok
            rec["servidor_religado"] = ok
            log("server restarted: %s" % ok)
            if ok and os.path.exists(MARK):
                os.remove(MARK)
        elif os.path.exists(MARK):
            os.remove(MARK)
        # the effective code, after the watch and the restoration: 19 terminal watch/stop failure, 18 restoration failed, else the child's
        final = 19 if fatal["failed"] else 18 if restore_failed else refused if refused is not None else rec.get("rc", 1)
        rec.update({"rc_final_do_lancador": final, "falha_terminal": fatal["why"]})
        if proc is not None and os.path.exists(stdout_p):
            with open(stdout_p, "ab") as f:
                f.write(("LANCADOR_RC=%d\n" % final).encode())
        log("launcher exit code %d" % final)
        rec["fim"] = datetime.datetime.now().isoformat(timespec="seconds")
        with open(os.path.join(HERE, "RODADA_v414_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
    return final


if __name__ == "__main__":
    sys.exit(main())
