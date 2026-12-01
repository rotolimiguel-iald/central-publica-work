# -*- coding: utf-8 -*-
"""c1: the launcher's own job-object helpers on real processes this test creates (a child that reads the One, then
spawns a grandchild that holds the stdout pipe). Nothing outside this test is touched; nothing is stopped by name."""
import os
import subprocess
import sys
import threading
import time
import types

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414"
import hashlib
print("fonte testada:", os.path.join(V, "rodada_v414.py"), "sha256", hashlib.sha256(open(os.path.join(V, "rodada_v414.py"), "rb").read()).hexdigest(), flush=True)
L = types.ModuleType("lanc_job")
L.__file__ = os.path.join(HERE, "lanc_job.py")
exec(compile(open(os.path.join(V, "rodada_v414.py"), encoding="utf-8").read(), "lancador", "exec"), L.__dict__)
FILHO = os.path.join(HERE, "job_real", "filho_job.py")
bad = 0


def ok(name, cond, detail=""):
    global bad
    bad += not cond
    print("OK   " if cond else "FALHA", name, detail, flush=True)


def wait_until(f, s=15):
    t = time.time()
    while time.time() - t < s:
        if f():
            return True
        time.sleep(0.2)
    return False


def alive(pid):
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                        "$ErrorActionPreference = 'Stop'; try { '#' + @(Get-Process | Where-Object { $_.Id -eq %d }).Count } catch { 'ERRO' }" % pid],
                       capture_output=True, timeout=60)
    return r.stdout.decode().strip()


def start(extra=()):
    job = L.job_create()
    p = subprocess.Popen([sys.executable, FILHO, *extra], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    a = L.job_assign(job, p)
    p.stdin.write(b"1\n")
    p.stdin.close()
    first = p.stdout.readline().decode().split()
    return job, p, a, int(first[1]) if len(first) == 2 and first[0] == "pronto" else None


# 1. the whole tree is counted and ended through the job
job, p, a, neto = start()
ok("1 job criado e filho preso antes do Um", job is not None and a, (job is not None, a))
ok("1 o job conta filho e neto vivos", L.job_active(job) == 2, L.job_active(job))
ok("1 terminate enviado", L.job_terminate(job))
ok("1 arvore inteira encerrada e contada em zero", wait_until(lambda: L.job_active(job) == 0 and p.poll() is not None),
   (L.job_active(job), p.poll()))
ok("1 a leitura da saida termina (o pipe fechou)", p.stdout.readline() == b"")
ok("1 o neto saiu (consulta conclusiva)", alive(neto) == "#0", alive(neto))
L.job_close(job)

# 2. the parent exits, the grandchild holds the pipe: the read blocks until the job ends the grandchild
job, p, a, neto = start(("sai",))
ok("2 o pai saiu com 0", wait_until(lambda: p.poll() is not None) and p.returncode == 0, p.poll())
ok("2 o job ainda conta o neto, orfao", L.job_active(job) == 1, L.job_active(job))
got = {}
th = threading.Thread(target=lambda: got.update(r=p.stdout.readline()), daemon=True)
th.start()
th.join(2)
ok("2 a leitura fica presa enquanto o neto vive", th.is_alive())
ok("2 terminate enviado", L.job_terminate(job))
th.join(15)
ok("2 a leitura termina quando o job encerra o neto", not th.is_alive() and got.get("r") == b"", got)
ok("2 job em zero e neto saiu", L.job_active(job) == 0 and alive(neto) == "#0", (L.job_active(job), alive(neto)))
L.job_close(job)

# 3. closing the job (the launcher's death) ends what is left: KILL_ON_JOB_CLOSE
job, p, a, neto = start()
ok("3 dois vivos antes de fechar", L.job_active(job) == 2, L.job_active(job))
ok("3 job fechado", L.job_close(job))
ok("3 fechar o job encerra filho e neto", wait_until(lambda: p.poll() is not None) and wait_until(lambda: alive(neto) == "#0"),
   (p.poll(), alive(neto)))

# 4. failed readings are never zero
ok("4 job invalido le None, nunca zero", L.job_active(0) is None, L.job_active(0))
ok("4 terminate em job invalido devolve False", L.job_terminate(0) is False)
print("falhas:", bad)
