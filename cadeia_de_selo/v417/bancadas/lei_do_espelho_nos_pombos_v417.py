# -*- coding: utf-8 -*-
"""lei_do_espelho_nos_pombos_v417.py -- (READ-ONLY) the steps of the conditional mirror on the shuffled pigeons, every row of the
committed result file (EspelhoPR_reexecucao_oficina.json, read by bytes, its git blob checked), against a closed form found by exact
differences on five of the rows: steps(h) = 1^2 + 2^2 + ... + h^2 - h - 11 = (2h^3 + 3h^2 - 5h - 66) / 6. Prints row by row; says in how
many rows the form is exact. Also the conflicts of the search without the mirror, with the ratio between consecutive rows. Nothing of
the bench is executed. usage: python -I -B -X utf8 lei_do_espelho_nos_pombos_v417.py"""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(HERE)
PRE = r"C:\t\v417_pr\pre\Um (absoluto) — Grande Atrator\pre_producao_v417"
RAIZ = "Um (absoluto) — Grande Atrator/pre_producao_v417/"
ARQ = "EspelhoPR_reexecucao_oficina.json"
b = open(os.path.join(PRE, ARQ), "rb").read()
TREE = {e["path"]: e["sha"] for e in json.load(open(os.path.join(V, "pr_github", "ARVORE_pr3.json"), encoding="utf-8"))["tree"] if e["type"] == "blob"}
assert TREE[RAIZ + ARQ] == hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest(), "the file is not the one of the commit"
J = json.loads(b.decode("utf-8"))
forma = lambda h: (2 * h ** 3 + 3 * h ** 2 - 5 * h - 66) // 6
assert all((2 * h ** 3 + 3 * h ** 2 - 5 * h - 66) % 6 == 0 for h in range(1, 60))
linhas = {}
for chave in ("extensao_php_embaralhado_motor_cego_vs_cdcl", "extensao_php_embaralhado_motor_cego"):
    for r in J[chave]:
        if "h" in r and "passos_pr" in r:
            linhas.setdefault(r["h"], {}).setdefault("passos", set()).add(r["passos_pr"])
            if "cdcl_conflitos" in r:
                linhas[r["h"]]["cdcl"] = r["cdcl_conflitos"]
            linhas[r["h"]]["n"] = r.get("n")
exatas, ant = 0, None
for h in sorted(linhas):
    ps = sorted(linhas[h]["passos"])
    ok = ps == [forma(h)]
    exatas += ok
    c = linhas[h].get("cdcl")
    print("h=%2d  n=%4s  passos do espelho %s | forma fechada %5d | %s | busca sem o espelho: %s%s" % (
        h, linhas[h]["n"], ps, forma(h), "EXATO" if ok else "DIFERE", c if c is not None else "-",
        (" (x%.1f)" % (c / ant)) if (c is not None and ant) else ""))
    ant = c if c is not None else None
print("\nlinhas: %d | a forma fechada e' exata em %d | de h=%d a h=%d | arquivo sha16 %s" % (
    len(linhas), exatas, min(linhas), max(linhas), hashlib.sha256(b).hexdigest()[:16]))
print("chaves de uma linha:", sorted(J["extensao_php_embaralhado_motor_cego"][0].keys()))
