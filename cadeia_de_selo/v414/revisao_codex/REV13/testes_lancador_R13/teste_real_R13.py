# -*- coding: utf-8 -*-
"""c1: the R13 helpers on the real machine, with processes this test creates: run_in_job (exit code, timeout, a grandchild
left behind), the house of the probes; and the program's own input check on the real run folder (the candidate is copied
there, as the launcher's preflight does). Nothing outside this test is stopped; the native server is not touched."""
import hashlib
import os
import shutil
import sys
import tempfile
import time
import types

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414"
SRCP = os.path.join(V, "rodada_v414.py")
print("fonte testada:", SRCP, "sha256", hashlib.sha256(open(SRCP, "rb").read()).hexdigest())
L = types.ModuleType("lanc_real13")
L.__file__ = os.path.join(HERE, "lanc_real13.py")
exec(compile(open(SRCP, encoding="utf-8").read(), "lancador", "exec"), L.__dict__)
bad = 0


def ok(name, cond, detail=""):
    global bad
    bad += not cond
    print("OK   " if cond else "FALHA", name, detail, flush=True)


d = tempfile.mkdtemp(prefix="emjob_teste_", dir=HERE)
sai3 = os.path.join(d, "sai3.py")
open(sai3, "w").write("import sys\nsys.exit(3)\n")
dorme = os.path.join(d, "dorme.py")
open(dorme, "w").write("import time\ntime.sleep(30)\n")
deixa = os.path.join(d, "deixa_neto.py")
open(deixa, "w").write("import subprocess, sys, os\nsubprocess.Popen([sys.executable, %r])\nsys.exit(0)\n" % dorme)
t = time.time()
ok("run_in_job devolve o codigo de saida do comando", L.run_in_job([sys.executable, sai3], d, 60) == 3)
t = time.time()
r = L.run_in_job([sys.executable, dorme], d, 3)
ok("run_in_job com prazo estourado devolve None e encerra o job", r is None and time.time() - t < 20, (r, round(time.time() - t, 1)))
t = time.time()
r = L.run_in_job([sys.executable, deixa], d, 60)
ok("run_in_job com neto que sobra devolve None (o job nao esvazia)", r is None, (r, round(time.time() - t, 1)))
ok("pdflatex identificado", L.tex_options() is not None, L.tex_options())
ok("teste previo do TeX dentro do job, pelos bytes pinados (preambulo)", L.tex_works() is True)
ok("teste previo do TeX dentro do job, pelos bytes pinados (artigo, dois passes)", L.article_compiles() is True)
ok("sonda da GPU dentro do job", L.run_in_job([sys.executable, "-c", "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)"], HERE, 300) == 0)
# the program's own check of its 941 pinned inputs, on the real run folder
cand = r"C:\t\k414c\candidato_r10\um.py"
dst = os.path.join(L.RUN, "um.py")
s = hashlib.sha256(open(cand, "rb").read()).hexdigest()
if not (os.path.exists(dst) and hashlib.sha256(open(dst, "rb").read()).hexdigest() == s):
    shutil.copyfile(cand, dst)
ok("copia do candidato na pasta da rodada", hashlib.sha256(open(dst, "rb").read()).hexdigest() == s, s[:16])
t = time.time()
probe = L.inputs_probe()
ok("sonda das entradas na pasta da rodada: 941 conferidas, nenhuma diferente", probe is not None and probe[0] == 941 and probe[1] == [],
   (probe if probe is None else (probe[0], probe[1][:5]), round(time.time() - t, 1)))
ok("a pasta da rodada continua sem selo e sem build", not os.path.exists(os.path.join(L.RUN, "um_absoluto_selo.json"))
   and not os.path.exists(os.path.join(L.RUN, "tgl_kernel", ".lake", "build")))
print("falhas:", bad)
