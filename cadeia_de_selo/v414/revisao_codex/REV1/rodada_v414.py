# -*- coding: utf-8 -*-
"""rodada_v414.py -- the single complete run of v414 (contract R1, section 4.2).

usage: python -X utf8 rodada_v414.py --revisao REVISAO_APROVADA_v414.json
Refuses without the third-party approval pinned to the candidate's sha256. Stops the native model server the house way
(scheduled task, then stop script by PID; no sweep by process name), restores it at the end whatever happens.
"""
import argparse
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = r"C:\t\k414c\rodada"
CAND = r"C:\t\k414c\candidato\um.py"
STOP = r"C:\IALD\projetos_pyhton\IALD\stop_iald_llama.ps1"
TASK = "IALD Llama Server"
MARK = os.path.join(HERE, "SERVIDOR_PARADO_PELA_RODADA_v414.json")
LOG = os.path.join(HERE, "rodada_v414_lancador.log")
CEILING_S = 12 * 3600          # only against a hang; never a time target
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


def listening():
    rc, o = ps("if (Get-NetTCPConnection -State Listen -LocalPort 8081 -ErrorAction SilentlyContinue) { '1' } else { '0' }")
    return o == "1" if rc == 0 and o in ("0", "1") else None


def servers():
    rc, o = ps("@(Get-Process llama-server -ErrorAction SilentlyContinue).Count")
    return int(o) if rc == 0 and o.isdigit() else None


def stop_server():
    ps("Stop-ScheduledTask -TaskName '%s'" % TASK)
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", STOP],
                       capture_output=True, timeout=180)
    log("stop script rc=%d" % r.returncode)
    time.sleep(5)


def start_server():
    ps("Start-ScheduledTask -TaskName '%s'" % TASK)
    for _ in range(72):
        if listening() is True:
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
    if not data.get("pronto"):
        refuse(7, "run folder not ready")
    if os.path.exists(os.path.join(RUN, "um_absoluto_selo.json")) or os.path.exists(os.path.join(RUN, "tgl_kernel", ".lake", "build")):
        refuse(8, "the run folder is not empty of a previous run")
    for r in data["arquivos"]:
        p = os.path.join(RUN, "cache", *r["rel"].split("/"))
        if not os.path.exists(p) or os.path.getsize(p) != r["bytes"]:
            refuse(9, "external input changed: " + r["rel"])
    rc, n = ps("@(Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -match '(^|[\\\\/ \"])u[m]\\.py(\"| |$)' }).Count")
    if rc != 0 or n != "0":
        refuse(10, "another um.py may be running (count=%r)" % n)
    if not shutil.which("pdflatex"):
        refuse(11, "pdflatex absent")
    if subprocess.run([sys.executable, "-c", "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)"],
                      capture_output=True, timeout=180).returncode != 0:
        refuse(12, "this python does not see the GPU")
    rc, st = ps("$t = Get-ScheduledTask -TaskName '%s' -ErrorAction SilentlyContinue; if ($t) { $t.State.ToString() } else { 'ABSENT' }" % TASK)
    lis, n_srv = listening(), servers()
    if rc != 0 or lis is None or n_srv is None:
        refuse(13, "server state unreadable")
    was_on = bool(lis or n_srv or st == "Running")
    if os.path.exists(MARK):
        was_on = was_on or bool(json.load(open(MARK, encoding="utf-8")).get("restaurar"))
    if was_on and st in ("ABSENT", "Disabled"):
        refuse(14, "server on, and the task could not restart it")

    rec = {"inicio": datetime.datetime.now().isoformat(timespec="seconds"), "candidato_sha256": s, "python": sys.executable,
           "servidor_estava_ligado": was_on, "revisao_sha256": sha(a.revisao)}
    with open(MARK, "w", encoding="utf-8") as f:
        json.dump({"quando": rec["inicio"], "restaurar": was_on, "pid_lancador": os.getpid(),
                   "para_religar": "Start-ScheduledTask -TaskName '%s'" % TASK}, f)
    proc, done = None, threading.Event()
    try:
        if was_on:
            log("stopping the native model server")
            stop_server()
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
        env.update({"PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})
        out = open(os.path.join(RUN, "rodada_v414_stdout.txt"), "wb")
        times = open(os.path.join(HERE, "rodada_v414_stdout_tempos.jsonl"), "w", encoding="utf-8")
        times.write(json.dumps({"inicio": True, "hora_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}) + "\n")
        proc = subprocess.Popen([sys.executable, "um.py"], cwd=RUN, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        proc.stdin.write(b"1\n")
        proc.stdin.close()
        rec["pid"] = proc.pid
        log("run started pid=%d candidate=%s free=%d MiB" % (proc.pid, s[:16], free))
        t0 = time.time()

        def watch():
            while not done.wait(60):
                try:
                    if listening() is True:
                        log("the server came back during the run: stopping it again")
                        stop_server()
                except Exception as e:
                    log("watch: %r" % (e,))
                if time.time() - t0 > CEILING_S:
                    log("ceiling reached: ending this run's own process tree by pid")
                    subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
                    return

        threading.Thread(target=watch, daemon=True).start()
        h, i = hashlib.sha256(), 0
        for line in iter(proc.stdout.readline, b""):
            i += 1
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
    finally:
        done.set()
        if proc is not None and proc.poll() is None:
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        if was_on:
            ok = start_server()
            rec["servidor_religado"] = ok
            log("server restarted: %s" % ok)
            if ok and os.path.exists(MARK):
                os.remove(MARK)
        elif os.path.exists(MARK):
            os.remove(MARK)
        rec["fim"] = datetime.datetime.now().isoformat(timespec="seconds")
        with open(os.path.join(HERE, "RODADA_v414_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
    return rec.get("rc", 1)


if __name__ == "__main__":
    sys.exit(main())
