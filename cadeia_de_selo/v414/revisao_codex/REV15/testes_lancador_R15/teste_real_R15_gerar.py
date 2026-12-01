# -*- coding: utf-8 -*-
"""c1: the R15 real test from the R14 one: run_in_job returns (rc, ended), and the timeout and left-behind cases check that the
processes they started are gone (by their PIDs, written by themselves)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R14.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R14 helpers on the real machine', '"""c1: the R15 helpers on the real machine')
once('L = types.ModuleType("lanc_real14")\nL.__file__ = os.path.join(HERE, "lanc_real14.py")',
     'L = types.ModuleType("lanc_real15")\nL.__file__ = os.path.join(HERE, "lanc_real15.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste14_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste15_", dir=HERE)')
once('''open(dorme, "w").write("import time\\ntime.sleep(30)\\n")''',
     '''open(dorme, "w").write("import os, sys, time\\nopen(sys.argv[1], 'w').write(str(os.getpid()))\\ntime.sleep(30)\\n")''')
once('''open(deixa, "w").write("import subprocess, sys\\nsubprocess.Popen([sys.executable, %r])\\nsys.exit(0)\\n" % dorme)''',
     '''open(deixa, "w").write("import subprocess, sys\\nsubprocess.Popen([sys.executable, %r, sys.argv[1]])\\nsys.exit(0)\\n" % dorme)


def alive(pid):
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                        "$ErrorActionPreference = 'Stop'; try { '#' + @(Get-Process | Where-Object { $_.Id -eq %d }).Count } catch { 'ERRO' }" % pid],
                       capture_output=True, timeout=60)
    return r.stdout.decode().strip()''')
once('''ok("run_in_job devolve o codigo de saida do comando", L.run_in_job([sys.executable, sai3], d, 60) == 3)
t = time.time()
r = L.run_in_job([sys.executable, dorme], d, 3)
ok("run_in_job com prazo estourado devolve None e encerra o job", r is None and time.time() - t < 25, (r, round(time.time() - t, 1)))
t = time.time()
r = L.run_in_job([sys.executable, deixa], d, 60)
ok("run_in_job com neto que sobra devolve None e encerra o job", r is None, (r, round(time.time() - t, 1)))''',
     '''ok("run_in_job devolve o codigo de saida do comando, com o fim confirmado", L.run_in_job([sys.executable, sai3], d, 60) == (3, True))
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
   (r, round(time.time() - t, 1), alive(p2)))''')
once('''r = L.run_in_job([sys.executable, escreve], d, 60)
ok("com a liberacao, o comando roda dentro do job", r == 0 and os.path.exists(marca), r)''',
     '''r = L.run_in_job([sys.executable, escreve], d, 60)
ok("com a liberacao, o comando roda dentro do job", r == (0, True) and os.path.exists(marca), r)''')
once('''ok("sonda da GPU dentro do job", L.run_in_job([sys.executable, "-c", "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)"], HERE, 300) == 0)''',
     '''ok("sonda da GPU dentro do job", L.run_in_job([sys.executable, "-c", "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)"], HERE, 300) == (0, True))''')
once('c = tempfile.mkdtemp(prefix="saida14_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida15_", dir=HERE)')
open(os.path.join(HERE, "teste_real_R15.py"), "w", encoding="utf-8").write(t)
print("teste real R15 pronto")
