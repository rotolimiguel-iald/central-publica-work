# -*- coding: utf-8 -*-
"""nota_do_rascunho_v417.py -- (READ-ONLY) the Portuguese lines of the note section that the branch's draft um.py emits (_v417_secao_tex),
whole, one per paragraph, read from the source by ast (the function is NOT executed: only its string literals are collected, in order,
up to the first return). Writes NOTA_DO_RASCUNHO_v417_pt.txt. usage: python -I -B -X utf8 nota_do_rascunho_v417.py"""
import ast
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(r"C:\t\v417_pr\um_staging.py", "rb").read().decode("utf-8").replace("\r\n", "\n")
tree = ast.parse(t)
fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "_v417_secao_tex")
ret = next(n for n in ast.walk(fn) if isinstance(n, ast.Return) and isinstance(n.value, ast.List))   # the first list returned: the pt one
out = []
for e in ret.value.elts:
    parts = [c.value for c in ast.walk(e) if isinstance(c, ast.Constant) and isinstance(c.value, str)]
    out.append(" ⟨…⟩ ".join(parts) if not isinstance(e, ast.Constant) else e.value)
p = os.path.join(HERE, "NOTA_DO_RASCUNHO_v417_pt.txt")
open(p, "w", encoding="utf-8").write("\n\n".join(out))
print("paragrafos: %d | %d B" % (len(out), os.path.getsize(p)))
