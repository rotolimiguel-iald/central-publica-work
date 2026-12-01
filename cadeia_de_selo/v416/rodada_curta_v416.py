# -*- coding: utf-8 -*-
"""rodada_curta_v416.py -- the launcher of the SHORT run of the v416 candidate (operator's order of 26/11/2026: after a refused run,
fix and run the short version first; the complete run only after the short one passes).

The short run is the candidate run for real, from the One to the seal, in C:\\t\\k416\\curta, with three reuses: the kernel compiled
by a complete run (the donor), the heavy rites and the quantum pillar read from checkpoints (TGL_RITE_CHECKPOINT=1), and the
fail-closed self-test skipped (TGL_SKIP_SELFTEST=1). The program itself then withholds the seal and ends with code 5: a short run
never yields an exposed seal, and nothing of it is installed. After the run, the short checker (derived from the frozen checker by
gerar_rodada_curta_v416.py; the differences are in RODADA_CURTA_v416_DIFERENCAS.json) is run.

It does not stop the native model server and does not use the GPU (the pillar is reused by its key); it refuses to start while a
sealed launcher is alive.

usage: python -X utf8 rodada_curta_v416.py --doador <folder of a complete run> [--kernel <folder of a compiled kernel>] [--recopiar-kernel] [--aceitar-recompilacao] [--so-preparar]
exit: 0 the short checker says TUDO_BATE; 2 it says NAO_BATE; 21..29 a refusal before the run; 1 the run was ended by the ceiling."""
import argparse
import datetime
import hashlib
import json
import msvcrt
import os
import shutil
import subprocess
import sys
import threading
import time
import uuid

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = r"C:\t\k416\curta"
SEALED = r"C:\t\k416\rodada"
CAND = r"C:\t\k416\candidato\um.py"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
LEAN_JOBS = 16                 # the same as the sealed launcher
CEILING_S = 6 * 3600           # only against a hang: a short run takes about one hour
_LOCK = []


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 22), b""):
            h.update(ch)
    return h.hexdigest()


def now():
    return datetime.datetime.now().strftime("%H:%M:%S")


def say(msg):
    print("[%s] %s" % (now(), msg), flush=True)


def refuse(code, why):
    print("RECUSADO (%d): %s" % (code, why), flush=True)
    sys.exit(code)


def sealed_launcher_alive():
    """True when a sealed launcher holds its byte-range lock (or the lock cannot be read: fail-closed)."""
    p = SEALED + ".lancador_v416.lock"
    if not os.path.exists(p):
        return False
    try:
        fh = open(p, "r+b")
    except OSError:
        return True
    try:
        fh.seek(0)
        msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        fh.close()
        return True
    fh.seek(0)
    msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
    fh.close()
    return False


def take_lock():
    try:
        os.makedirs(os.path.dirname(RUN), exist_ok=True)
        fh = open(RUN + ".curta_v416.lock", "a+b")
        fh.seek(0)
        msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
        _LOCK.append(fh)
        return True
    except OSError:
        return False


def run_env():
    """The sealed launcher's environment plus the two switches of the short run."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("TGL_")}
    env.update({"TGL_NO_NETWORK": "1", "TGL_VOID_NO_NETWORK": "1", "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1",
                "LEAN_NUM_THREADS": str(LEAN_JOBS), "TGL_RITE_CHECKPOINT": "1", "TGL_SKIP_SELFTEST": "1"})
    return env


def robocopy(src, dst, *extra):
    r = subprocess.run(["robocopy", src, dst, "/E", "/COPY:DAT", "/DCOPY:T", "/MT:16", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP", *extra],
                       capture_output=True)
    return r.returncode


def write_json_atomic(p, obj):
    b = (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    with open(p + ".tmp", "wb") as fh:
        fh.write(b)
    os.replace(p + ".tmp", p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doador", required=True, help="folder of a complete run: its pillar result by key is reused, and its compiled kernel "
                                                    "(tgl_kernel\\.lake\\build) unless --kernel is given")
    ap.add_argument("--kernel", help="folder of a compiled kernel (with .lake\\build) to reuse instead of the donor's: the sandbox of this version")
    ap.add_argument("--recopiar-kernel", action="store_true", help="copy the donor's kernel again over the short folder's")
    ap.add_argument("--aceitar-recompilacao", action="store_true", help="go on even if lake says the copied kernel is not up to date")
    ap.add_argument("--so-preparar", action="store_true", help="prepare the folder and check the kernel replay; do not run")
    a = ap.parse_args()
    donor = os.path.abspath(a.doador)
    t_all = time.monotonic()
    if sealed_launcher_alive():
        refuse(21, "a sealed launcher is alive on %s: the short run does not share the machine with it" % SEALED)
    if not take_lock():
        refuse(22, "another short run holds the lock of %s" % RUN)
    can = json.loads(open(os.path.join(HERE, "CANDIDATO_v416.json"), "rb").read())
    s = sha_file(CAND)
    if s != can["sha256"]:
        refuse(23, "the candidate on disk is not the one of CANDIDATO_v416.json")
    dk = os.path.abspath(a.kernel) if a.kernel else os.path.join(donor, "tgl_kernel")
    if not os.path.isdir(os.path.join(dk, ".lake", "build")) or os.path.normcase(donor) == os.path.normcase(RUN):
        refuse(24, "no compiled kernel (.lake\\build) in %s, or the donor is the short folder itself" % dk)

    # 1. the short tools are derived again from the frozen ones, and the folder is prepared in place (pinned inputs by hash)
    for tool in ("gerar_rodada_curta_v416.py", "preparar_rodada_curta_v416.py"):
        say("ferramenta: " + tool)
        r = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", os.path.join(HERE, tool)], cwd=HERE)
        if r.returncode != 0:
            refuse(25, "%s ended with %d" % (tool, r.returncode))

    # 2. the donor's compiled kernel (once) and its pillar result (by key)
    kdst = os.path.join(RUN, "tgl_kernel")
    copied = False
    if a.recopiar_kernel or not os.path.isdir(os.path.join(kdst, ".lake", "build")):
        say("copiando o kernel compilado do doador (sem os pacotes)")
        rc1 = robocopy(dk, kdst, "/XD", os.path.join(dk, ".lake", "packages"))
        if rc1 >= 8:
            refuse(26, "the copy of the donor's kernel ended with robocopy code %d" % rc1)
        copied = True
    qsrc, qdst = os.path.join(donor, "cache", "checkpoints", "quantum_pillar"), os.path.join(RUN, "cache", "checkpoints", "quantum_pillar")
    if os.path.isdir(qsrc) and robocopy(qsrc, qdst) >= 8:
        refuse(26, "the copy of the donor's pillar result failed")
    keys = sorted(d for d in (os.listdir(qdst) if os.path.isdir(qdst) else [])
                  if os.path.isfile(os.path.join(qdst, d, "result.json")) and os.path.isfile(os.path.join(qdst, d, "result.json.sha256")))
    if not keys:
        refuse(26, "no pillar result by key in the short folder: the pillar would need the GPU, which the short run does not take")

    # 3. lake must say the copied kernel is up to date (else the short run would compile for hours)
    env = run_env()
    lake = shutil.which("lake") or os.path.join(os.path.expanduser("~"), ".elan", "bin", "lake.exe")
    t0 = time.monotonic()
    chk = subprocess.run([lake, "build", "--no-build"], cwd=kdst, env=env, capture_output=True, timeout=3600)
    replay = {"rc": chk.returncode, "segundos": round(time.monotonic() - t0, 1),
              "fim_da_saida": (chk.stdout + chk.stderr).decode("utf-8", "replace")[-400:]}
    say("lake build --no-build: rc=%d em %.0f s" % (replay["rc"], replay["segundos"]))
    if chk.returncode != 0 and not a.aceitar_recompilacao:
        refuse(27, "lake says the copied kernel is not up to date (rc %d): the short run would compile; --aceitar-recompilacao goes on anyway\n%s"
               % (chk.returncode, replay["fim_da_saida"]))
    if a.so_preparar:
        say("PREPARADA: %s (kernel copiado agora: %s; chaves do pilar: %s)" % (RUN, copied, ", ".join(keys)))
        return 0

    # 4. the run
    run_id = uuid.uuid4().hex
    shutil.copyfile(CAND, os.path.join(RUN, "um.py"))
    if sha_file(os.path.join(RUN, "um.py")) != s:
        refuse(28, "the copy of the candidate differs")
    seal0 = sha_file(os.path.join(NOS, "um_absoluto_selo.json"))
    stdout_p = os.path.join(RUN, "rodada_v416_stdout.txt")
    if os.path.exists(stdout_p):
        os.rename(stdout_p, "%s.anterior_%s" % (stdout_p, run_id))
    times_p = os.path.join(HERE, "RODADA_CURTA_v416_tempos_%s.jsonl" % run_id)
    utc = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
    rec = {"modo": "CURTA", "rodada_id": run_id, "candidato_sha256": s, "selo_v415_sha256": seal0, "pasta": RUN, "doador": donor, "kernel_de": dk,
           "kernel_copiado_nesta_execucao": copied, "chaves_do_pilar": keys, "lake_no_build": replay,
           "ambiente": {k: env[k] for k in ("TGL_RITE_CHECKPOINT", "TGL_SKIP_SELFTEST", "TGL_NO_NETWORK", "TGL_VOID_NO_NETWORK", "LEAN_NUM_THREADS")},
           "inicio": datetime.datetime.now().isoformat(timespec="seconds"), "falha_terminal": [], "falha_interna": [],
           "encerramentos_forcados": [], "descendentes_vivos_depois_do_programa": None}
    forced = []
    with open(stdout_p, "wb") as out, open(times_p, "w", encoding="utf-8") as times:
        times.write(json.dumps({"inicio": True, "rodada_id": run_id, "hora_utc": utc()}) + "\n")
        proc = subprocess.Popen([sys.executable, "um.py"], cwd=RUN, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        rec["pid"] = proc.pid
        say("rodada curta %s iniciada pid=%d candidato=%s" % (run_id, proc.pid, s[:16]))

        def ceiling():
            if proc.poll() is None:
                forced.append("teto de %d s" % CEILING_S)
                proc.kill()

        timer = threading.Timer(CEILING_S, ceiling)
        timer.daemon = True
        timer.start()
        t0 = time.monotonic()
        proc.stdin.write(b"1\n")        # the One
        proc.stdin.close()
        n, last = 0, b"\n"
        for line in iter(proc.stdout.readline, b""):
            n += 1
            out.write(line)
            out.flush()
            last = line[-1:]
            times.write(json.dumps({"linha": n, "hora_utc": utc(), "bytes": len(line)}) + "\n")
            times.flush()
        rc = proc.wait()
        timer.cancel()
        if last != b"\n":
            out.write(b"\n")
        out.write(("RITO_RC=%s\n" % rc).encode())
        out.flush()
        os.fsync(out.fileno())
        body_sha = sha_file(stdout_p)
        code = 1 if forced else 0
        out.write(("LANCADOR_RC=%d RODADA_ID=%s\n" % (code, run_id)).encode())
        out.flush()
        os.fsync(out.fileno())
        times.write(json.dumps({"fim": True, "linhas": n, "sha256_antes_do_trailer": body_sha, "hora_utc": utc()}) + "\n")
    rec.update({"rc": rc, "rc_final_do_lancador": code, "encerramentos_forcados": forced, "stdout_sha256_sem_linha_do_lancador": body_sha,
                "linhas": n, "fim": datetime.datetime.now().isoformat(timespec="seconds"), "duracao_do_programa_s": round(time.monotonic() - t0, 1)})
    write_json_atomic(os.path.join(HERE, "RODADA_CURTA_v416_%s.json" % run_id), rec)
    say("o programa terminou com rc=%s em %.0f min (%d linhas); registro RODADA_CURTA_v416_%s.json" % (rc, rec["duracao_do_programa_s"] / 60, n, run_id))
    if forced:
        return 1

    # 5. the short checker
    say("conferidor da rodada curta")
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(HERE, "conferir_rodada_curta_v416.py")], cwd=HERE,
                       stdin=subprocess.DEVNULL, capture_output=True)
    txt = (r.stdout + r.stderr).decode("utf-8", "replace")
    print(txt[-6000:], flush=True)
    say("total: %.0f min" % ((time.monotonic() - t_all) / 60))
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
