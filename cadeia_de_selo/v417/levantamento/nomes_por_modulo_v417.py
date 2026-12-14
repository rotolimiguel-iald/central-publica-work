# -*- coding: utf-8 -*-
"""nomes_por_modulo_v417.py -- (READ-ONLY) from CATALOGO_v417.json: for the named modules (or, with --ramo, every module that came from
the branch), one line per module with the names of its theorems, in order; with --doc, the first sentences of the module docstring.
usage: python -I -B -X utf8 nomes_por_modulo_v417.py [--ramo] [--doc N] [<Module> ...]"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(HERE)
cat = {c["modulo"]: c for c in json.load(open(os.path.join(HERE, "CATALOGO_v417.json"), encoding="utf-8"))}
P = json.load(open(os.path.join(V, "PEDRAS_v417.json"), encoding="utf-8"))
doc = int(sys.argv[sys.argv.index("--doc") + 1]) if "--doc" in sys.argv else 0
args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--doc"]
mods = [s["modulo"] for s in P["pedras"] if s.get("origem") == "ramo"] if "--ramo" in sys.argv else args
for m in mods:
    c = cat[m]
    ks = [k for k in c if k not in ("modulo",)]
    nomes = [t.get("nome") or t.get("n") for t in (c.get("teoremas") or c.get("itens") or [])]
    print("== %s (%s teoremas): %s" % (m, len(nomes), ", ".join(nomes)))
    if doc:
        print("   doc: %s" % (c.get("doc") or "")[:doc])
if not mods:
    print("chaves de uma entrada:", list(next(iter(cat.values())).keys()))
