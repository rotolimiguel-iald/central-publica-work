# -*- coding: utf-8 -*-
"""conferir_chaves_das_bandeiras_v419.py -- (gerencia c1) READ-ONLY. The sealed program counts some groups of flags by the beginning of the
key (k.startswith("ext_ee_"), "ext_tm2_", ...). A new flag key of the v419 must not fall in any of those groups, or an old register would
count a new flag as its own. Reads every literal prefix of the form startswith("ext_..._") from the sealed v418 um.py of Nos and the keys of
kernel\\FLAGS_v419.json; prints the keys that a prefix captures; exit 1 if any.
usage: python -I -B -X utf8 conferir_chaves_das_bandeiras_v419.py"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
UM = open(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py", encoding="utf-8").read()
TODAS = set(re.findall(r"""startswith\(\s*["'](ext_[A-Za-z0-9_]*?_?)["']""", UM))
# the bare "ext_" is the count of every external flag (the article prints the T/F totals); every new flag must fall in it, so it is not a group
assert "ext_" in TODAS, "the sealed program no longer counts the external flags by the bare prefix: read it before going on"
pref = sorted(TODAS - {"ext_"})
F = json.load(open(os.path.join(HERE, "kernel", "FLAGS_v419.json"), encoding="utf-8"))
keys = [f[0] for f in F["flags"]]
cap = sorted({(k, p) for k in keys for p in pref if k.startswith(p)})
print("prefixos do programa: %d | chaves novas: %d | capturadas: %d %s" % (len(pref), len(keys), len(cap), cap[:10]))
sys.exit(1 if cap or not pref else 0)
