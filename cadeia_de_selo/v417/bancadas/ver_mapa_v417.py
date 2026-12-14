# -*- coding: utf-8 -*-
"""ver_mapa_v417.py -- (READ-ONLY) the map of the bench numbers (written by a delegated reader: DECLARED until checked here): per id, the
file, the path and the value; marks the derived ones (a path with "*" or none) and the ones that do not confer.
usage: python -I -B -X utf8 ver_mapa_v417.py [--so-problemas] [--prefixo B10]"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, "MAPA_DOS_NUMEROS_v417.json"), encoding="utf-8"))
so = "--so-problemas" in sys.argv
pre = sys.argv[sys.argv.index("--prefixo") + 1] if "--prefixo" in sys.argv else ""
arqs = {}
for e in M:
    cam = e.get("caminho")
    deriv = cam is None or any(x == "*" for x in (cam or []))
    arqs[e.get("arquivo")] = arqs.get(e.get("arquivo"), 0) + 1
    if not e["id"].startswith(pre):
        continue
    if so and e.get("confere") and not deriv:
        continue
    print("%-34s %s%s | %s | %s | afirmado %s achado %s%s" % (
        e["id"], "" if e.get("confere") else "NAO_CONFERE ", "DERIVADO" if deriv else "direto", e.get("arquivo"), json.dumps(cam, ensure_ascii=False),
        json.dumps(e.get("afirmado"), ensure_ascii=False)[:60], json.dumps(e.get("valor_achado"), ensure_ascii=False)[:60],
        (" | " + e["nota"][:150]) if e.get("nota") else ""))
print("\nobjetos: %d | diretos que conferem: %d | arquivos citados: %d" % (
    len(M), sum(1 for e in M if e.get("confere") and e.get("caminho") and "*" not in e["caminho"]), len([a for a in arqs if a])))
for a, n in sorted(arqs.items(), key=lambda kv: -kv[1]):
    print("   %3d  %s" % (n, a))
