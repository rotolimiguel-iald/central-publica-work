# -*- coding: utf-8 -*-
"""c1: the R21 real test from the R20 one: the same real checks on the R21 bytes (the helpers' folders compared by resolved
real paths, the end-of-output stamp under the ceiling lock)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R20.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R20 helpers on the real machine', '"""c1: the R21 helpers on the real machine')
once('L = types.ModuleType("lanc_real20")\nL.__file__ = os.path.join(HERE, "lanc_real20.py")',
     'L = types.ModuleType("lanc_real21")\nL.__file__ = os.path.join(HERE, "lanc_real21.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste20_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste21_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida20_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida21_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende20_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende21_", dir=HERE)')
open(os.path.join(HERE, "teste_real_R21.py"), "w", encoding="utf-8").write(t)
print("teste real R21 pronto")
