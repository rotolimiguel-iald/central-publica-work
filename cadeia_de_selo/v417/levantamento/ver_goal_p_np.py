# -*- coding: utf-8 -*-
"""c1, 01/12/2026: the executor's folder goal_p_np, compact. Reads only. (1) the non-Lean files by name; (2) the Lean files in one line each
(theorems, imports from outside the folder); (3) the newest verification report: its structure and the short fields.
usage: ver_goal_p_np.py"""
import datetime
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
fmt = lambda t: datetime.datetime.fromtimestamp(t).strftime("%d/%m %H:%M")
ents = sorted(os.listdir(G))
print("entradas: %d | pastas: %s" % (len(ents), [e for e in ents if os.path.isdir(os.path.join(G, e))][:20]))
nl = [e for e in ents if not e.endswith(".lean") and os.path.isfile(os.path.join(G, e))]
print("nao-Lean (%d):" % len(nl))
for e in sorted(nl, key=lambda e: -os.path.getmtime(os.path.join(G, e)))[:24]:
    p = os.path.join(G, e)
    print("   %s %8d B  %s" % (fmt(os.path.getmtime(p)), os.path.getsize(p), e[:90]))
leans = sorted((e for e in ents if e.endswith(".lean")), key=lambda e: os.path.getmtime(os.path.join(G, e)))
mods = {e[:-5] for e in leans}
ext = {}
tot = 0
print("Lean (%d), do mais antigo ao mais novo: nome (teoremas)" % len(leans))
row = []
for e in leans:
    t = open(os.path.join(G, e), encoding="utf-8", errors="replace").read()
    n = len(re.findall(r"^\s*(?:theorem|lemma)\s", t, re.M))
    tot += n
    for imp in re.findall(r"^import\s+(\S+)", t, re.M):
        raiz = imp.split(".")[0]
        if imp.split(".")[-1] not in mods:
            ext[raiz] = ext.get(raiz, 0) + 1
    row.append("%s(%d)" % (e[:-5], n))
for i in range(0, len(row), 6):
    print("   " + "  ".join(row[i:i + 6]))
print("teoremas no total: %d | primeiro arquivo %s, ultimo %s" % (tot, fmt(os.path.getmtime(os.path.join(G, leans[0]))), fmt(os.path.getmtime(os.path.join(G, leans[-1])))))
print("imports de fora da pasta, por raiz:", dict(sorted(ext.items(), key=lambda kv: -kv[1])))
vs = sorted(glob.glob(os.path.join(G, "verificacao_*.json")), key=os.path.getmtime)
if vs:
    d = json.load(open(vs[-1], encoding="utf-8"))
    print("\n== %s (%d B) | chaves: %s" % (os.path.basename(vs[-1]), os.path.getsize(vs[-1]), list(d.keys())[:30] if isinstance(d, dict) else type(d).__name__))
    if isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, (str, int, float, bool)) or v is None:
                print("   %s: %s" % (k, str(v)[:330]))
            elif isinstance(v, list):
                print("   %s: lista de %d%s" % (k, len(v), (" | ex.: " + json.dumps(v[0], ensure_ascii=False)[:260]) if v else ""))
            elif isinstance(v, dict):
                print("   %s: dict de %d | chaves %s" % (k, len(v), list(v.keys())[:10]))
