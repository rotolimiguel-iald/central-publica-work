# -*- coding: utf-8 -*-
"""ver_extrato_novos_v419.py -- (gerencia c1) READ-ONLY: prints, for the modules of _extrato.json that are not in the extract of the morning
(_extrato.json.bak_20261220_antes_do_pr14), the header, the starred docstrings and the theorem and definition names, for the writing of the page.
usage: python -I -B -X utf8 ver_extrato_novos_v419.py > EXTRATO_DOS_NOVOS_v419.txt"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o_que_fica_claro_v419")
novo = json.load(open(os.path.join(D, "_extrato.json"), encoding="utf-8"))
velho = {x["modulo"] for x in json.load(open(os.path.join(D, "_extrato.json.bak_20261220_antes_do_pr14"), encoding="utf-8"))}
n = 0
for x in novo:
    if x["modulo"] in velho:
        continue
    n += 1
    print("=" * 100)
    print("%s  (%s, %d B, %d teoremas, %d definicoes)" % (x["modulo"], x["origem"], x["size"], len(x["thms"]), len(x["defs"])))
    print(x["header"])
    for s in x["estrelas"]:
        print("  ★DOC " + " ".join(s.split()))
    print("  TEOREMAS: " + ", ".join(t.split(".")[-1] for t in x["thms"]))
    print("  DEFINICOES: " + ", ".join(t.split(".")[-1] for t in x["defs"]))
print("novos: %d" % n, file=sys.stderr)
