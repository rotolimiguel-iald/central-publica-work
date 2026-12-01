# -*- coding: utf-8 -*-
"""c1: the R29 helpers on the real machine, with processes this test creates: run_in_job (exit code, timeout, a grandchild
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
L = types.ModuleType("lanc_real29")
L.__file__ = os.path.join(HERE, "lanc_real29.py")
exec(compile(SRC, "lancador", "exec"), L.__dict__)
bad = 0


def ok(name, cond, detail=""):
    global bad
    bad += not cond
    print("OK   " if cond else "FALHA", name, detail, flush=True)


d = tempfile.mkdtemp(prefix="emjob_teste29_", dir=HERE)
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
TX = L.trusted_exe("pdflatex")
ok("pdflatex identificado, pelo caminho absoluto comparado", L.tex_options(TX) is not None, (TX, L.tex_options(TX)))
ok("teste previo do TeX dentro do job, pelo selo pinado (preambulo)", L.tex_works(TX) is True)
ok("teste previo do TeX dentro do job, pelo selo pinado (artigo, dois passes)", L.article_compiles(TX) is True)
L.SEAL["sha256"] = "0" * 64
ok("com o selo fora do pino, o teste previo do TeX recusa", L.tex_works(TX) is False and L.article_compiles(TX) is False)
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
c = tempfile.mkdtemp(prefix="saida29_", dir=HERE)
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
e2 = tempfile.mkdtemp(prefix="desprende29_", dir=HERE)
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
# Z49: interrupted between the helper's creation and its entry into the job
marca2 = os.path.join(d, "marca2.txt")
escreve2 = os.path.join(d, "escreve2.py")
open(escreve2, "w").write("open(%r, 'w').write('rodou')\n" % marca2)
made = []
real_popen = L.subprocess.Popen
def popen_capture(*a, **k):
    p_ = real_popen(*a, **k)
    made.append(p_)
    return p_
def assign_interrupted(job, proc):
    raise KeyboardInterrupt("simulado entre a criacao e a entrada no job")
L.subprocess = types.SimpleNamespace(**{k: getattr(subprocess, k) for k in dir(subprocess) if not k.startswith("_")})
L.subprocess.Popen = popen_capture
real_assign = L.job_assign
L.job_assign = assign_interrupted
raised = False
try:
    L.run_in_job([sys.executable, escreve2], d, 60)
except KeyboardInterrupt:
    raised = True
finally:
    L.job_assign, L.subprocess = real_assign, subprocess
time.sleep(1)
ok("interrompido antes de entrar no job: a interrupcao segue, o auxiliar saiu pelo proprio handle e o comando nao rodou",
   raised and len(made) == 1 and made[0].poll() is not None and not os.path.exists(marca2),
   (raised, made[0].poll() if made else None, os.path.exists(marca2)))
# Z47: a relative request path from another directory, looked up by the detached launcher in the caller's directory
sub = os.path.join(e2, "outra_pasta")
os.makedirs(sub, exist_ok=True)
open(os.path.join(sub, "pedido_relativo.json"), "w").write("{")   # malformed: found in the caller's directory -> a JSON error, not a missing file
q = subprocess.run([sys.executable, "-X", "utf8", os.path.join(e2, "rodada_v414.py"), "--revisao", "pedido_relativo.json"],
                   capture_output=True, cwd=sub, timeout=120, env=env_s)
want = os.path.join(sub, "pedido_relativo.json")
seen2 = ""
for _ in range(60):
    seen2 = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
    if seen2.count("launcher failed before the run record") >= 2:
        break
    time.sleep(1)
last_fail = [x for x in seen2.splitlines() if "launcher failed before the run record" in x][-1:]
ok("pedido relativo de outra pasta: o lancador desprendido, na sua propria pasta, le o pedido pelo caminho absoluto",
   q.returncode == 30 and bool(last_fail) and "JSONDecodeError" in last_fail[0], (q.returncode, last_fail[0][-160:] if last_fail else None))
# Z54: the caller with no console at all (pythonw.exe: sys.stdout is None)
PYW = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
n_cons = len([f for f in os.listdir(e2) if f.startswith("rodada_v414_lancador_console_")])
q = subprocess.run([PYW, "-X", "utf8", os.path.join(e2, "rodada_v414.py"), "--revisao", "pedido_relativo.json"],
                   capture_output=True, cwd=sub, timeout=120, env=env_s)
seen3 = ""
for _ in range(60):
    seen3 = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
    if seen3.count("launcher failed before the run record") >= 3:
        break
    time.sleep(1)
last3 = [x for x in seen3.splitlines() if "launcher failed before the run record" in x][-1:]
cons3 = [f for f in os.listdir(e2) if f.startswith("rodada_v414_lancador_console_")]
ok("sem console nenhum (pythonw): o chamador se relanca desprendido e sai com 30; o desprendido le o pedido e grava no log",
   q.returncode == 30 and seen3.count("relaunched detached") >= 3 and bool(last3) and "JSONDecodeError" in last3[0]
   and len(cons3) == n_cons + 1 and q.stdout == b"" and q.stderr == b"",
   (q.returncode, seen3.count("relaunched detached"), last3[0][-120:] if last3 else None, len(cons3), n_cons, q.stderr[:200]))
# Z55 on the real machine: the helpers by absolute path from the absolute PATH directories, and no homonym in the run folder
tx, nv = L.trusted_exe("pdflatex"), L.trusted_exe("nvidia-smi")
ok("auxiliares por caminho absoluto: pdflatex e nvidia-smi achados so' em diretorios absolutos do PATH",
   bool(tx) and bool(nv) and os.path.isabs(tx) and os.path.isabs(nv) and os.path.isfile(tx) and os.path.isfile(nv)
   and L.tex_cmd("t.tex", tx)[0] == tx, (tx, nv))
ce = L.candidate_tex_exe()
ok("na pasta real da rodada, a busca do proprio programa acha o mesmo pdflatex do teste previo",
   ce is not None and os.path.normcase(ce) == os.path.normcase(tx), (L.RUN, ce, tx))
ok("o PowerShell e' o do sistema, por caminho absoluto", bool(L.POWERSHELL) and os.path.isabs(L.POWERSHELL) and os.path.isfile(L.POWERSHELL),
   L.POWERSHELL)
# R22: the real pipe the controller polls
pd = tempfile.mkdtemp(prefix="pipe29_", dir=HERE)
filho = os.path.join(pd, "filho.py")
open(filho, "w").write("import sys, time\nsys.stdout.write('um\\ndois\\n'); sys.stdout.flush()\ntime.sleep(1.5)\n")
p = subprocess.Popen([sys.executable, filho], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
hp = L.pipe_handle(p.stdout)
seen_p, got_b = [], b""
t_end = time.monotonic() + 20
while time.monotonic() < t_end:
    pk = L.pipe_peek(hp)
    seen_p.append(None if pk is None else (pk[0] > 0, pk[1]))
    if pk is None or pk[1]:
        break
    if pk[0]:
        got_b += L.pipe_read(p.stdout, pk[0])
    else:
        time.sleep(0.05)
p.wait()
kinds = [x for i_, x in enumerate(seen_p) if i_ == 0 or x != seen_p[i_ - 1]]
ok("pipe real: os bytes, depois vazio e aberto enquanto o filho vive, e fechado so' quando ele sai",
   got_b.replace(b"\r\n", b"\n") == b"um\ndois\n" and kinds[-1] == (False, True) and (False, False) in kinds and None not in seen_p,
   (got_b, kinds))
neto = os.path.join(pd, "neto.py")
open(neto, "w").write("import time\ntime.sleep(3)\n")
pai = os.path.join(pd, "pai.py")
open(pai, "w").write("import subprocess, sys\nsubprocess.Popen([sys.executable, %r])\nprint('pai sai')\n" % neto)
p = subprocess.Popen([sys.executable, pai], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
hp = L.pipe_handle(p.stdout)
open_after_parent, closed_at, got_b = None, None, b""
t0_ = time.monotonic()
while time.monotonic() - t0_ < 20:
    pk = L.pipe_peek(hp)
    if pk is None:
        break
    if pk[0]:
        got_b += L.pipe_read(p.stdout, pk[0])
        continue
    if pk[1]:
        closed_at = time.monotonic() - t0_
        break
    if p.poll() is not None and open_after_parent is None:
        open_after_parent = time.monotonic() - t0_
    time.sleep(0.05)
ok("pipe real: o neto que herdou a ponta de escrita a mantem aberta depois que o pai saiu; fecha quando o neto sai",
   b"pai sai" in got_b and open_after_parent is not None and closed_at is not None and closed_at - open_after_parent > 1.5,
   (got_b, open_after_parent, closed_at))
# Z93: the gate's predicate for an unreadable command line, on the real PowerShell
PRED = "[string]::IsNullOrWhiteSpace($_.CommandLine)"
rc93, n93 = L.ps("$p = @([pscustomobject]@{CommandLine=$null}, [pscustomobject]@{CommandLine=''}, [pscustomobject]@{CommandLine='   '}, "
                 "[pscustomobject]@{CommandLine='python.exe x.py'}); '#' + @($p | Where-Object { %s }).Count" % PRED)
ok("Z93: a consulta do portao usa o predicado, e o PowerShell real conta nula, vazia e em branco como ilegiveis (e a normal nao)",
   PRED in SRC and rc93 == 0 and n93 == "#3", (rc93, n93))
# Z96: the gate's own expression for another run, on the real PowerShell
rc96, n96 = L.ps("$t = [char]9; $p = @([pscustomobject]@{CommandLine='python.exe um.py'}, [pscustomobject]@{CommandLine=('python.exe' + $t + 'um.py')}, "
                 "[pscustomobject]@{CommandLine='python.exe C:/x/um.py'}, [pscustomobject]@{CommandLine=('python.exe um.py' + $t + 'arg')}, "
                 "[pscustomobject]@{CommandLine='python.exe forum.py'}, [pscustomobject]@{CommandLine='python.exe um.pyc'}, "
                 "[pscustomobject]@{CommandLine='python.exe C:/x/sum.py'}); '#' + @($p | Where-Object { %s }).Count + '/' + "
                 "@($p | Where-Object { %s }).Count" % (L.OTHER_UM_PRED, L.UNREADABLE_PRED))
ok("Z96: a expressao do portao, no PowerShell real, acha um.py depois e antes de tabulacao e nao acha forum.py, um.pyc nem sum.py",
   rc96 == 0 and n96 == "#4/0" and "% (OTHER_UM_PRED, UNREADABLE_PRED))" in SRC, (rc96, n96, L.OTHER_UM_PRED))   # the gate's query is built from these very constants
# Z101: the gate's own expression on the real PowerShell: a no-break space is part of a name, a tab separates arguments
rc101, n101 = L.ps("$t = [char]9; $n = [char]160; $p = @([pscustomobject]@{CommandLine='python.exe um.py'}, "
                   "[pscustomobject]@{CommandLine=('python.exe' + $t + 'um.py')}, "
                   "[pscustomobject]@{CommandLine=('python.exe C:/x/foo' + $n + 'um.py')}, "
                   "[pscustomobject]@{CommandLine=('python.exe' + $n + 'um.py')}, "
                   "[pscustomobject]@{CommandLine=('python.exe tarefa.py' + $t + 'um.py')}, "
                   "[pscustomobject]@{CommandLine='python.exe forum.py'}); '#' + @($p | Where-Object { %s }).Count + '/' + "
                   "@($p | Where-Object { %s }).Count" % (L.OTHER_UM_PRED, L.UNREADABLE_PRED))
ok("Z101: no PowerShell real, um nome com espaco inseparavel antes de um.py nao e' tomado; um.py depois de tabulacao e' (tambem como argumento)",
   rc101 == 0 and n101 == "#3/0", (rc101, n101, L.OTHER_UM_PRED))
# Z97 + Z102: every line of the log carries the PID of its process; the first line of each detached launcher is its own start
import re as _re
lines97 = (open(logp, encoding="utf-8").read() if os.path.exists(logp) else "").splitlines()
tag97 = [_re.match(r"^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d \[(\d+)\] ", x) for x in lines97]
starts97 = [(i_, int(tag97[i_].group(1))) for i_, x in enumerate(lines97) if tag97[i_] and "launcher started: pid" in x]
first_of = {}
for i_, m_ in enumerate(tag97):
    if m_ and int(m_.group(1)) not in first_of:
        first_of[int(m_.group(1))] = i_
detached97 = sorted({pid_ for _, pid_ in starts97})
ok("Z97/Z102: toda linha do log leva o PID de quem a escreveu, e a primeira linha de cada lancador desprendido e' o seu proprio inicio",
   all(tag97) and len(starts97) >= 3 and len(detached97) >= 3
   and all("detached from the calling session" in lines97[i_] and ("launcher started: pid %d " % pid_) in lines97[i_] for i_, pid_ in starts97)
   and all("launcher started: pid %d " % pid_ in lines97[first_of[pid_]] for pid_ in detached97),
   (len(lines97), len(starts97), [lines97[first_of[pid_]][20:70] for pid_ in detached97][:3]))
print("falhas:", bad)
