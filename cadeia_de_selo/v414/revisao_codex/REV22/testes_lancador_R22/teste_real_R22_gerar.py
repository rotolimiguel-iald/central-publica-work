# -*- coding: utf-8 -*-
"""c1: the R22 real test from the R21 one, plus the real pipe the controller polls: PeekNamedPipe on a real child's pipe shows
the bytes, then "drained and open" while a writer lives, then "closed" only when every write handle is gone; a grandchild that
inherited the write end keeps it open after its parent exited (the basis of the held-outside rule)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R21.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R21 helpers on the real machine', '"""c1: the R22 helpers on the real machine')
once('L = types.ModuleType("lanc_real21")\nL.__file__ = os.path.join(HERE, "lanc_real21.py")',
     'L = types.ModuleType("lanc_real22")\nL.__file__ = os.path.join(HERE, "lanc_real22.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste21_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste22_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida21_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida22_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende21_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende22_", dir=HERE)')
once('''print("falhas:", bad)''', '''# R22: the real pipe the controller polls
pd = tempfile.mkdtemp(prefix="pipe22_", dir=HERE)
filho = os.path.join(pd, "filho.py")
open(filho, "w").write("import sys, time\\nsys.stdout.write('um\\\\ndois\\\\n'); sys.stdout.flush()\\ntime.sleep(1.5)\\n")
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
   got_b.replace(b"\\r\\n", b"\\n") == b"um\\ndois\\n" and kinds[-1] == (False, True) and (False, False) in kinds and None not in seen_p,
   (got_b, kinds))
neto = os.path.join(pd, "neto.py")
open(neto, "w").write("import time\\ntime.sleep(3)\\n")
pai = os.path.join(pd, "pai.py")
open(pai, "w").write("import subprocess, sys\\nsubprocess.Popen([sys.executable, %r])\\nprint('pai sai')\\n" % neto)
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
print("falhas:", bad)''')
open(os.path.join(HERE, "teste_real_R22.py"), "w", encoding="utf-8").write(t)
print("teste real R22 pronto")
