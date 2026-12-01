# -*- coding: utf-8 -*-
"""c1: the R24 real test from the R23 one: the same real checks (helpers, TeX, inputs, detach, the real pipe) on the R24 bytes."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R23.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R23 helpers on the real machine', '"""c1: the R24 helpers on the real machine')
once('L = types.ModuleType("lanc_real23")\nL.__file__ = os.path.join(HERE, "lanc_real23.py")',
     'L = types.ModuleType("lanc_real24")\nL.__file__ = os.path.join(HERE, "lanc_real24.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste23_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste24_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida23_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida24_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende23_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende24_", dir=HERE)')
once('pd = tempfile.mkdtemp(prefix="pipe23_", dir=HERE)', 'pd = tempfile.mkdtemp(prefix="pipe24_", dir=HERE)')
open(os.path.join(HERE, "teste_real_R24.py"), "w", encoding="utf-8").write(t)
print("teste real R24 pronto")
