# -*- coding: utf-8 -*-
"""despejar_do_um.py -- (READ-ONLY) writes to a text file, for reading: the source of the named top-level defs / assignments of a um.py
(long lines cut), and, with --diff, the unified diff of each named top-level item against the sealed v416 of Nos (only the changed lines,
cut). Nothing is executed. usage: python -B -X utf8 despejar_do_um.py <um.py> <out.txt> [--diff] [--cap N] <name> [<name> ...]"""
import ast
import difflib
import sys

sys.stdout.reconfigure(encoding="utf-8")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py"
args = sys.argv[1:]
DIFF = "--diff" in args
cap = int(args[args.index("--cap") + 1]) if "--cap" in args else 320
pos = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] != "--cap")]
src, out, names = pos[0], pos[1], pos[2:]


def segs(p):
    t = open(p, "rb").read().decode("utf-8").replace("\r\n", "\n")
    tree = ast.parse(t)
    lines = t.split("\n")
    d = {}
    for n in tree.body:
        k = getattr(n, "name", None)
        if k is None and isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            k = n.targets[0].id
        if k in names:
            d.setdefault(k, []).append((n.lineno, n.end_lineno, lines[n.lineno - 1:n.end_lineno]))
    return d


cut = lambda s: s if len(s) <= cap else s[:cap] + " …[+%d]" % (len(s) - cap)
X = segs(src)
B = segs(NOS) if DIFF else {}
res = []
for k in names:
    for a, b, ls in X.get(k, []):
        print("%-40s l.%d-%d (%d linhas)" % (k, a, b, b - a + 1))
        if DIFF and k in B:
            base = B[k][0][2]
            d = [cut(x) for x in difflib.unified_diff(base, ls, lineterm="", n=1) if not x.startswith(("---", "+++"))]
            res.append("##### DIFF %s  [l.%d-%d] (%d linhas de diff)\n%s\n" % (k, a, b, len(d), "\n".join(d)))
        else:
            res.append("##### %s  [l.%d-%d]\n%s\n" % (k, a, b, "\n".join(cut(x) for x in ls)))
    if k not in X:
        print("%-40s AUSENTE" % k)
open(out, "w", encoding="utf-8").write("\n".join(res))
