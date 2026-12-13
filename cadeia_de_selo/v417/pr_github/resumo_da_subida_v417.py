# -*- coding: utf-8 -*-
"""resumo_da_subida_v417.py -- (READ-ONLY) reads CONFERENCIA_DA_SUBIDA_v417.json and prints: the state per delivery (top folder) and per
kind of file; and what the local um.py of the delivery is (its sha256 against the sealed versions the house keeps: Nos and the vaults).
usage: python -I -B -X utf8 resumo_da_subida_v417.py"""
import collections
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "CONFERENCIA_DA_SUBIDA_v417.json"), encoding="utf-8"))
ext = [r for r in d["arquivos"] if "/" in r["rel"]]
for topo in sorted({r["rel"].split("/")[0] for r in ext}):
    rs = [r for r in ext if r["rel"].split("/")[0] == topo]
    c = collections.Counter(r["estado"]["pr3"] for r in rs)
    k = collections.Counter((os.path.splitext(r["rel"])[1] or "(sem)", r["estado"]["pr3"]) for r in rs)
    print("%s: %d arquivos | %s" % (topo, len(rs), dict(c)))
    print("   por tipo:", {"%s %s" % a: n for a, n in sorted(k.items())})
    onde = collections.Counter(os.path.dirname(p) for r in rs if r["estado"]["pr3"] == "IGUAL" for p in r["onde"]["pr3"][:1])
    print("   onde os iguais estao na branch:", dict(onde.most_common(8)))
um = [r for r in ext if r["rel"].endswith("/um.py")]
if um:
    u = um[0]
    print("um.py local: %d B sha256 %s" % (u["bytes"], u["sha256"]))
    cands = {"Nos": r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py"}
    for p in glob.glob(r"C:\IALD\Artigo\the_boundary_BACKUPS\um_v41*\um.py") + glob.glob(r"C:\IALD\Artigo\the_boundary_BACKUPS\um_v41*\*\um.py"):
        cands[os.path.basename(os.path.dirname(p))] = p
    for nome, p in cands.items():
        if os.path.isfile(p):
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            print("   %-28s %d B sha16 %s %s" % (nome, os.path.getsize(p), h[:16], "<== IGUAL" if h == u["sha256"] else ""))
    t = open(os.path.join(d["raiz"], *u["rel"].split("/")), "rb").read(20000).decode("utf-8", "replace")
    m = re.search(r'UM_VERSION = "([^"]+)"', t)
    print("   UM_VERSION no um.py local:", m.group(1) if m else "nao achado nos primeiros 20000 bytes")
