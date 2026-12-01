# -*- coding: utf-8 -*-
"""c1: the R16 helpers on the real machine, with processes this test creates: run_in_job (exit code, timeout, a grandchild
left behind, and the wrapper that does not start the command on EOF), the TeX probe through the pinned v413 seal, the GPU
probe, the program's own input check on the real run folder, and the launcher's exit code preserved when its console is
gone (a copy of the launcher whose run folder and log point to a scratch folder). Nothing outside this test is stopped."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import types

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414"
SRCP = os.path.join(V, "rodada_v414.py")
SRC = open(SRCP, encoding="utf-8").read()
print("fonte testada:", SRCP, "sha256", hashlib.sha256(open(SRCP, "rb").read()).hexdigest())
L = types.ModuleType("lanc_real16")
L.__file__ = os.path.join(HERE, "lanc_real16.py")
exec(compile(SRC, "lancador", "exec"), L.__dict__)
bad = 0


def ok(name, cond, detail=""):
    global bad
    bad += not cond
    print("OK   " if cond else "FALHA", name, detail, flush=True)


d = tempfile.mkdtemp(prefix="emjob_teste16_", dir=HERE)
sai3 = os.path.join(d, "sai3.py")
open(sai3, "w").write("import sys\nsys.exit(3)\n")
dorme = os.path.join(d, "dorme.py")
open(dorme, "w").write("import os, sys, time\nopen(sys.argv[1], 'w').write(str(os.getpid()))\ntime.sleep(30)\n")
deixa = os.path.join(d, "deixa_neto.py")
open(deixa, "w").write("import subprocess, sys\nsubprocess.Popen([sys.executable, %r, sys.argv[1]])\nsys.exit(0)\n" % dorme)


def alive(pid):
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                        "$ErrorActionPreference = 'Stop'; try { '#' + @(Get-Process | Where-Object { $_.Id -eq %d }).Count } catch { 'ERRO' }" % pid],
                       capture_output=True, timeout=60)
    return r.stdout.decode().strip()
marca = os.path.join(d, "marca.txt")
escreve = os.path.join(d, "escreve.py")
open(escreve, "w").write("open(%r, 'w').write('rodou')\n" % marca)
ok("run_in_job devolve o codigo de saida do comando, com o fim confirmado", L.run_in_job([sys.executable, sai3], d, 60) == (3, True))
t = time.time()
pf1 = os.path.join(d, "pid_dorme.txt")
r = L.run_in_job([sys.executable, dorme, pf1], d, 3)
p1 = int(open(pf1).read())
ok("run_in_job com prazo estourado: sem codigo, fim confirmado, e o processo do comando saiu", r == (None, True) and alive(p1) == "#0",
   (r, round(time.time() - t, 1), alive(p1)))
t = time.time()
pf2 = os.path.join(d, "pid_neto.txt")
r = L.run_in_job([sys.executable, deixa, pf2], d, 60)
for _ in range(20):
    if os.path.exists(pf2) and open(pf2).read():
        break
    time.sleep(0.5)
p2 = int(open(pf2).read())
ok("run_in_job com neto que sobra: sem codigo, fim confirmado, e o neto saiu", r == (None, True) and alive(p2) == "#0",
   (r, round(time.time() - t, 1), alive(p2)))
# the wrapper on EOF: started by hand exactly as run_in_job starts it, given EOF instead of the release
w = os.path.join(d, "w.py")
open(w, "w", encoding="utf-8").write(L._IN_JOB_WRAPPER)
p = subprocess.Popen([sys.executable, w, d, sys.executable, escreve], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
p.stdin.close()
rc = p.wait(timeout=60)
ok("o auxiliar nao inicia o comando com EOF (sem a liberacao literal)", rc == 97 and not os.path.exists(marca), (rc, os.path.exists(marca)))
r = L.run_in_job([sys.executable, escreve], d, 60)
ok("com a liberacao, o comando roda dentro do job", r == (0, True) and os.path.exists(marca), r)
# the TeX probe through the v413 seal pinned as the frozen manifest pins it, and the reviewed base
NOS_SEAL = os.path.join(os.path.dirname(L.TEX), "um_absoluto_selo.json")
man = json.load(open(os.path.join(V, "CANDIDATO_v414.json"), encoding="utf-8"))
L.SEAL.update({"sha256": hashlib.sha256(open(NOS_SEAL, "rb").read()).hexdigest(), "base": man["base_sha256"]})
ok("pdflatex identificado", L.tex_options() is not None, L.tex_options())
ok("teste previo do TeX dentro do job, pelo selo pinado (preambulo)", L.tex_works() is True)
ok("teste previo do TeX dentro do job, pelo selo pinado (artigo, dois passes)", L.article_compiles() is True)
L.SEAL["sha256"] = "0" * 64
ok("com o selo fora do pino, o teste previo do TeX recusa", L.tex_works() is False and L.article_compiles() is False)
ok("sonda da GPU dentro do job", L.run_in_job([sys.executable, "-c", "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)"], HERE, 300) == (0, True))
# the program's own check of its 941 pinned inputs, on the real run folder
cand = man["candidato"]
dst = os.path.join(L.RUN, "um.py")
s = man["sha256"]
if not (os.path.exists(dst) and hashlib.sha256(open(dst, "rb").read()).hexdigest() == s):
    shutil.copyfile(cand, dst)
ok("copia do candidato na pasta da rodada", hashlib.sha256(open(dst, "rb").read()).hexdigest() == s, s[:16])
t = time.time()
probe = L.inputs_probe()
ok("sonda das entradas na pasta da rodada: 941 conferidas, nenhuma diferente", probe is not None and probe[0] == 941 and probe[1] == [],
   (probe if probe is None else (probe[0], probe[1][:5]), round(time.time() - t, 1)))
ok("a pasta da rodada continua sem selo e sem build", not os.path.exists(os.path.join(L.RUN, "um_absoluto_selo.json"))
   and not os.path.exists(os.path.join(L.RUN, "tgl_kernel", ".lake", "build")))
# the exit code with the console gone: a copy whose run folder points to scratch, run with a missing request (code 21)
c = tempfile.mkdtemp(prefix="saida16_", dir=HERE)
src2 = SRC.replace('RUN = r"C:\\t\\k414c\\rodada"', 'RUN = r"%s"' % os.path.join(c, "rodada"))
assert src2 != SRC
shutil.copyfile(os.path.join(V, "CANDIDATO_v414.json"), os.path.join(c, "CANDIDATO_v414.json"))
shutil.copyfile(os.path.join(V, "MANIFESTO_DADO_DA_RODADA_v414.json"), os.path.join(c, "MANIFESTO_DADO_DA_RODADA_v414.json"))
open(os.path.join(c, "rodada_v414.py"), "w", encoding="utf-8").write(src2)
ENV_D = dict(os.environ, RODADA_V414_DESPRENDIDA="1")       # the detached launcher itself
q = subprocess.Popen([sys.executable, "-X", "utf8", os.path.join(c, "rodada_v414.py"), "--revisao", os.path.join(c, "nao_existe.json")],
                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=c, env=ENV_D)
q.stdout.close()
q.stderr.close()
rc = q.wait(timeout=300)
ok("com o console fechado, a saida e' o codigo decidido (21), nunca o 120 da finalizacao", rc == 21, rc)
q = subprocess.run([sys.executable, "-X", "utf8", os.path.join(c, "rodada_v414.py"), "--revisao", os.path.join(c, "nao_existe.json")],
                   capture_output=True, cwd=c, timeout=300, env=ENV_D)
ok("com o console aberto, a mesma saida 21 e a linha no log do lancador", q.returncode == 21
   and "launcher failed before the run record" in open(os.path.join(c, "rodada_v414_lancador.log"), encoding="utf-8").read(), q.returncode)
# F1: called as from a session, the launcher relaunches itself detached and the caller exits with 30 at once
e2 = tempfile.mkdtemp(prefix="desprende16_", dir=HERE)
for n in ("CANDIDATO_v414.json", "MANIFESTO_DADO_DA_RODADA_v414.json"):
    shutil.copyfile(os.path.join(V, n), os.path.join(e2, n))
open(os.path.join(e2, "rodada_v414.py"), "w", encoding="utf-8").write(SRC.replace('RUN = r"C:\\t\\k414c\\rodada"', 'RUN = r"%s"' % os.path.join(e2, "rodada")))
env_s = {k: v for k, v in os.environ.items() if k != "RODADA_V414_DESPRENDIDA"}
t0 = time.time()
q = subprocess.run([sys.executable, "-X", "utf8", os.path.join(e2, "rodada_v414.py"), "--revisao", os.path.join(e2, "nao_existe.json")],
                   capture_output=True, cwd=e2, timeout=120, env=env_s)
dt = time.time() - t0
logp = os.path.join(e2, "rodada_v414_lancador.log")
seen = ""
for _ in range(60):
    seen = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
    if "launcher failed before the run record" in seen:
        break
    time.sleep(1)
cons = [f for f in os.listdir(e2) if f.startswith("rodada_v414_lancador_console_")]
ok("chamado da sessao, o lancador se relanca desprendido e o chamador sai na hora com 30", q.returncode == 30 and dt < 30
   and "relaunched detached" in seen, (q.returncode, round(dt, 1)))
ok("o lancador desprendido segue sozinho: a sua propria linha no log e o seu console em arquivo",
   "launcher failed before the run record" in seen and len(cons) == 1, cons)
# F2: pid_alive with a name and an executable, on this test's own process
me = os.getpid()
ok("pid_alive com o nome e o executavel deste processo: vivo", L.pid_alive(me, 60, "python", sys.executable) is True)
ok("pid_alive com outro nome: o mesmo PID conta como saido (PID reaproveitado)", L.pid_alive(me, 60, "llama-server", sys.executable) is False)
print("falhas:", bad)
