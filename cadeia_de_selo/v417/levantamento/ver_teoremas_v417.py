# -*- coding: utf-8 -*-
"""ver_teoremas_v417.py -- (READ-ONLY) prints, from CATALOGO_v417.json, the docstring and the statement of the named theorems.
usage: python -I -B -X utf8 ver_teoremas_v417.py [--cap N] <Module>[:name,name...] [<Module>[:...] ...]   (no names = all of the module)"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
cat = {c["modulo"]: c for c in json.load(open(os.path.join(HERE, "CATALOGO_v417.json"), encoding="utf-8"))}
cap = int(sys.argv[sys.argv.index("--cap") + 1]) if "--cap" in sys.argv else 520
args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--cap"]
for a in args:
    mod, _, nomes = a.partition(":")
    c = cat.get(mod)
    if not c:
        print("== %s: AUSENTE" % mod)
        continue
    quer = set(x for x in nomes.split(",") if x)
    print("== %s (%d B; imports: %s)" % (mod, c["bytes"], ", ".join(i.replace("TGLExt.", "") for i in c["imports"])[:300]))
    for t in c["teoremas"]:
        if quer and t["nome"] not in quer:
            continue
        if t["doc"]:
            print("   /-- %s -/" % t["doc"][:cap])
        print("   %s" % (t["enunciado"][:cap] + (" …" if len(t["enunciado"]) > cap else "")))
