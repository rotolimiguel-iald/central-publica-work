# -*- coding: utf-8 -*-
"""ver_registro_da_curta_v417.py -- (READ-ONLY) one register of the core written by the rehearsal run (C:\\t\\k417\\curta\\um_absoluto.json)
beside the same register of the sealed base (Nos): verdict, all_verified, and every check or field that differs (cut).
usage: python -I -B -X utf8 ver_registro_da_curta_v417.py <register name> [--pasta <run folder>]"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
nome = sys.argv[1]
pasta = sys.argv[sys.argv.index("--pasta") + 1] if "--pasta" in sys.argv else r"C:\t\k417\curta"
A = json.load(open(os.path.join(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós", "um_absoluto.json"), encoding="utf-8"))["core"].get(nome)
B = json.load(open(os.path.join(pasta, "um_absoluto.json"), encoding="utf-8"))["core"].get(nome)
for rot, x in (("BASE", A), ("CURTA", B)):
    print("== %s: all_verified %s | verdict %s" % (rot, (x or {}).get("all_verified"), str((x or {}).get("verdict"))[:300]))


def dif(a, b, caminho=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            dif(a.get(k), b.get(k), caminho + "/" + str(k))
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            dif(x, y, caminho + "/%d" % i)
    elif a != b:
        print("  DIFERE %s\n     base : %s\n     curta: %s" % (caminho, json.dumps(a, ensure_ascii=False)[:420], json.dumps(b, ensure_ascii=False)[:420]))


dif(A, B)
