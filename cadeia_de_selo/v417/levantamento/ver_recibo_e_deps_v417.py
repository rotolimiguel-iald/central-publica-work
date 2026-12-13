# -*- coding: utf-8 -*-
"""ver_recibo_e_deps_v417.py -- (READ-ONLY) the shape of the executor's newest receipts in goal_p_np (keys, counts, commands, paths) and the
layout of goal_p_np_deps (where the sources and the compiled objects of the public library live).
usage: python -I -B -X utf8 ver_recibo_e_deps_v417.py"""
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
D = r"C:\IALD\Artigo\.iald_session\goal_p_np_deps"


def forma(v, nivel=0):
    if isinstance(v, dict):
        return "{%d: %s}" % (len(v), ", ".join(list(v)[:8])) if nivel else {k: forma(x, 1) for k, x in v.items()}
    if isinstance(v, list):
        return "[%d] %s" % (len(v), (str(v[0])[:160] if v else ""))
    return str(v)[:300]


for p in sorted(glob.glob(os.path.join(G, "verificacao_*.json")), key=os.path.getmtime)[-3:]:
    d = json.load(open(p, encoding="utf-8"))
    print("==", os.path.basename(p), os.path.getsize(p), "B")
    for k, v in forma(d).items():
        print("   %-28s %s" % (k, v))
print()
for sub in sorted(os.listdir(D)):
    r = os.path.join(D, sub)
    n_lean = n_olean = 0
    tops = sorted(os.listdir(r))[:12]
    for dp, ds, fs in os.walk(r):
        if ".git" in dp.split(os.sep):
            continue
        n_lean += sum(1 for f in fs if f.endswith(".lean"))
        n_olean += sum(1 for f in fs if f.endswith(".olean"))
    print("== deps\\%s | .lean %d | .olean %d | topo: %s" % (sub, n_lean, n_olean, tops))
for nm in (".clocked_upstream",):
    r = os.path.join(G, nm)
    if os.path.isdir(r):
        print("== goal_p_np\\%s: %s" % (nm, sorted(os.listdir(r))[:20]))
