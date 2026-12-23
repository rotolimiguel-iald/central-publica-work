# -*- coding: utf-8 -*-
"""ver_diferencas_v419.py -- (gerencia c1) READ-ONLY. Prints, side by side, the two texts of each colliding name that DIFFERS
(comparar_retratos_v419.py), split into statement (up to ':=' or 'where' at depth 0) and the rest, so one can see if only the proof differs.
usage: python -B -I -X utf8 ver_diferencas_v419.py [Modulo ...]"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
import io, contextlib   # noqa: E401,E402
with contextlib.redirect_stdout(io.TextIOWrapper(io.BytesIO(), encoding="utf-8")):
    import comparar_retratos_v419 as C   # noqa: E402


def enunciado(t):
    d = 0
    for i, ch in enumerate(t):
        if ch in "([{⟨":
            d += 1
        elif ch in ")]}⟩":
            d -= 1
        elif d == 0 and t.startswith(":=", i):
            return t[:i].strip(), t[i:].strip()
        elif d == 0 and t.startswith(" where ", i):
            return t[:i].strip(), t[i:].strip()
    return t.strip(), ""


alvo = set(sys.argv[1:])
so_prova, def_dif = 0, 0
for rel, r in sorted(C.res.items()):
    if not r["diferentes"] or (alvo and rel[7:-5] not in alvo):
        continue
    bl = C.txt_novo[rel]
    for nm, t in bl.items():
        alvos = ([("selado:" + C.txt_selado[nm][0], C.txt_selado[nm][1])] if nm in C.txt_selado else []) + \
                [("novo:" + o[7:-5], C.txt_novo[o][nm]) for o in C.dono_novo[nm] if o != rel and not o.endswith("Convergence.lean")]
        if not alvos or any(t == ta for _q, ta in alvos):
            continue
        q, ta = alvos[0]
        e1, p1 = enunciado(t)
        e2, p2 = enunciado(ta)
        tipo = "SO_A_PROVA_DIFERE" if e1 == e2 else "ENUNCIADO_DIFERE"
        so_prova += tipo == "SO_A_PROVA_DIFERE"
        def_dif += tipo != "SO_A_PROVA_DIFERE"
        print("\n### %s :: %s  vs %s  -> %s" % (rel[7:-5], nm, q, tipo))
        if tipo != "SO_A_PROVA_DIFERE":
            print("  AQUI : " + e1[:420])
            print("  LA   : " + e2[:420])
print("\nso a prova difere: %d | o enunciado difere: %d" % (so_prova, def_dif))
