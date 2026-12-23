# -*- coding: utf-8 -*-
"""ver_ultimos_nomes_v419.py -- (gerencia c1) READ-ONLY. The flag key of bandeiras_vNNN.py is ext_<LAST name component>_<tag>_<NNNN>:
two v419 modules with the same last component would collide, and so would a v419 module whose last component is the last component of a
module of the sealed kernel already flagged (the flag keys of the base are read from the Nos core). Prints the collisions.
usage: python -I -B -X utf8 ver_ultimos_nomes_v419.py"""
import collections
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, "PEDRAS_PRS_v419.json"), encoding="utf-8"))
mods = [p["modulo"] for p in P["pedras"]]
c = collections.Counter(m.split(".")[-1] for m in mods)
dup = {k: [m for m in mods if m.split(".")[-1] == k] for k, v in c.items() if v > 1}
print("modulos v419: %d | ultimos nomes repetidos entre eles: %d %s" % (len(mods), len(dup), dup))
core = json.load(open(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json", encoding="utf-8"))["core"]
flags = set()
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(k, str) and k.startswith("ext_"):
                flags.add(k)
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
walk(core)
pref = collections.Counter(re.match(r"ext_(.+?)_\d{3}_\d{4}$", f).group(1) for f in flags if re.match(r"ext_(.+?)_\d{3}_\d{4}$", f))
choque = sorted(k for k in c if k.lower() in pref)
print("chaves ext_ no core do Nos: %d | prefixos: %d | ultimos nomes v419 que ja sao prefixo de bandeira da base: %d %s" % (len(flags), len(pref), len(choque), choque[:20]))
