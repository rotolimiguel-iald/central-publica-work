# -*- coding: utf-8 -*-
"""c1, read-only: every path the candidate builds relative to itself, and every pinned source that lives in the live tree."""
import ast
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
CAND = r"C:\t\k414c\candidato\um.py"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
RUN = r"C:\t\k414c\rodada"
with open(CAND, "rb") as f:
    src = f.read().decode("utf-8")
tree = ast.parse(src)
roots = ("BASE", "OUT", "COMA_DIR")
sites = {}
for top in tree.body:
    if getattr(getattr(top, "targets", [None])[0] if isinstance(top, ast.Assign) else None, "id", "") == "_EMBEDDED_KERNEL_FILES":
        continue
    for n in ast.walk(top):
        if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "join"
                and isinstance(n.func.value, ast.Attribute) and n.func.value.attr == "path" and n.args):
            continue
        first = ast.get_source_segment(src, n.args[0]) if n.args[0].end_lineno - n.args[0].lineno < 3 else ""
        if not first:
            continue
        if first.strip() in roots or "__file__" in first or re.search(r"dirname\(\s*(BASE|OUT)\s*\)", first):
            rest = []
            for a in n.args[1:]:
                rest.append(a.value if isinstance(a, ast.Constant) and isinstance(a.value, str) else "<*>")
            base = "UP" if "dirname(BASE)" in first or "dirname(OUT)" in first else "BASE" if "__file__" in first else first.strip()
            key = base + "/" + "/".join(rest)
            sites.setdefault(key, []).append((getattr(top, "name", "<topo>"), n.lineno))
print("== caminhos relativos ao programa, distintos:", len(sites))
for k, v in sorted(sites.items()):
    base, _, rest = k.partition("/")
    state = "?"
    if "<*>" not in rest and base in ("BASE", "OUT", "UP"):
        parts = [p for p in rest.split("/") if p]
        rn = os.path.dirname(NOS) if base == "UP" else NOS
        rr = os.path.dirname(RUN) if base == "UP" else RUN
        a = os.path.exists(os.path.normpath(os.path.join(rn, *parts)))
        b = os.path.exists(os.path.normpath(os.path.join(rr, *parts)))
        state = "FALTA" if a and not b else "na pasta" if b else "nem no Nos"
    print("  %-10s %-75s %s:%d x%d" % (state, k[:75], v[0][0][:45], v[0][1], len(v)))

print("== fontes pinadas que moram na arvore viva")
rows = []
for top in tree.body:
    for n in ast.walk(top) if isinstance(top, ast.Assign) and re.match(r"_V\d+_FONTES", getattr(top.targets[0], "id", "")) else ():
        if not isinstance(n, ast.Dict):
            continue
        d = {k.value: v.value for k, v in zip(n.keys, n.values)
             if isinstance(k, ast.Constant) and isinstance(v, ast.Constant)}
        p = d.get("arquivo")
        if isinstance(p, str) and "Haja_Luz" in p and "sha256" in d:
            try:
                with open(p, "rb") as f:
                    now = hashlib.sha256(f.read()).hexdigest()
            except OSError as e:
                now = type(e).__name__
            rel = re.split(r"tgl_kernel[\\/]", p)[-1].replace("\\", "/")
            ours = r"C:\t\k414c\final\%s" % rel
            changes = None
            if "tgl_kernel" in p and os.path.exists(ours):
                with open(ours, "rb") as f:
                    changes = hashlib.sha256(f.read()).hexdigest() != d["sha256"]
            print("  %s %-60s linha %d pino_bate=%s muda_ao_instalar=%s" % (top.targets[0].id, rel[-60:], n.lineno, now == d["sha256"], changes))
