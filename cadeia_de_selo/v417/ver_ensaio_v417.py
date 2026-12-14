# -*- coding: utf-8 -*-
"""ver_ensaio_v417.py -- (READ-ONLY) the newest dry-rehearsal record: what passed, and for every register of the version that did not
seal, its verdict (the failures are in its name), its failed checks and the phrase-guard violations.
usage: python -I -B -X utf8 ver_ensaio_v417.py [--chaves]"""
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
p = sorted(glob.glob(os.path.join(HERE, "ENSAIO_A_SECO_v417_*.json")))[-1]
E = json.load(open(p, encoding="utf-8"))
print(os.path.basename(p), "| passou:", E.get("passou"), "| candidato", str(E.get("candidato_sha256"))[:16])
if "--chaves" in sys.argv:
    print("chaves:", sorted(E.keys()))


def anda(x, caminho=""):
    if isinstance(x, dict):
        if x.get("all_verified") is False or (isinstance(x.get("verdict"), str) and "NOT_SEALED" in x["verdict"]):
            print("\n== %s\n   veredito: %s" % (caminho, str(x.get("verdict"))[:420]))
            for c in (x.get("checks") or []):
                if isinstance(c, dict) and c.get("ok") is False:
                    print("   check falhou:", json.dumps(c, ensure_ascii=False)[:300])
            for k in ("guarda_p18_violacoes", "falhas", "erro", "error", "kernel"):
                if x.get(k):
                    print("   %s: %s" % (k, json.dumps(x[k], ensure_ascii=False)[:600]))
        for k, v in x.items():
            anda(v, caminho + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            anda(v, caminho + "/%d" % i)


anda(E)
for k in ("registros_v417", "guarda_frases_v417", "motivos", "falhou", "nao_passou_por", "criterios"):
    if k in E:
        print("\n%s: %s" % (k, json.dumps(E[k], ensure_ascii=False)[:1500]))
falsos = [k for k, v in E.items() if v is False]
print("\nchaves de topo com valor False:", falsos)
