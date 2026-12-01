# -*- coding: utf-8 -*-
"""c1: the R25 real test from the R24 one: the same real checks (helpers, TeX, inputs, detach with its log line, the closed
console, the real pipe) on the R25 bytes, whose log is written by its own thread from a queue."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R24.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R24 helpers on the real machine', '"""c1: the R25 helpers on the real machine')
once('L = types.ModuleType("lanc_real24")\nL.__file__ = os.path.join(HERE, "lanc_real24.py")',
     'L = types.ModuleType("lanc_real25")\nL.__file__ = os.path.join(HERE, "lanc_real25.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste24_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste25_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida24_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida25_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende24_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende25_", dir=HERE)')
once('pd = tempfile.mkdtemp(prefix="pipe24_", dir=HERE)', 'pd = tempfile.mkdtemp(prefix="pipe25_", dir=HERE)')
open(os.path.join(HERE, "teste_real_R25.py"), "w", encoding="utf-8").write(t)
print("teste real R25 pronto")
