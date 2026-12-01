# -*- coding: utf-8 -*-
"""c1: the R26 real test from the R25 one: the same real checks (helpers, TeX, inputs, detach with its log line, the closed
console, the real pipe) on the R26 bytes (one bound for the waits on the way out)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R25.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R25 helpers on the real machine', '"""c1: the R26 helpers on the real machine')
once('L = types.ModuleType("lanc_real25")\nL.__file__ = os.path.join(HERE, "lanc_real25.py")',
     'L = types.ModuleType("lanc_real26")\nL.__file__ = os.path.join(HERE, "lanc_real26.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste25_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste26_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida25_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida26_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende25_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende26_", dir=HERE)')
once('pd = tempfile.mkdtemp(prefix="pipe25_", dir=HERE)', 'pd = tempfile.mkdtemp(prefix="pipe26_", dir=HERE)')
open(os.path.join(HERE, "teste_real_R26.py"), "w", encoding="utf-8").write(t)
print("teste real R26 pronto")
