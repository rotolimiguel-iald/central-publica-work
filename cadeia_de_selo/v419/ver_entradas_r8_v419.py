# -*- coding: utf-8 -*-
"""ver_entradas_r8_v419.py -- (gerencia c1, 21/12/2026, 02h4x; by hand; READ ONLY) prints the proposed replacements of a drafter as a
word-level difference, so that the manager reviews what changes and not the whole sentence: for the page, PT and EN of each entry; for the
modules, each header and comment entry. Writes nothing.
usage: python -I -B -X utf8 ver_entradas_r8_v419.py pagina|modulos <file.json> [first] [last]"""
import difflib
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")


def dif(a, b):
    wa, wb = re.findall(r"\S+|\s+", a), re.findall(r"\S+|\s+", b)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if op == "equal":
            seg = "".join(wa[i1:i2])
            out.append(seg if len(seg) <= 70 else seg[:30] + " … " + seg[-30:])
        else:
            if i2 > i1:
                out.append("[-" + "".join(wa[i1:i2]) + "-]")
            if j2 > j1:
                out.append("{+" + "".join(wb[j1:j2]) + "+}")
    return "".join(out).replace("\n", " ⏎ ")


modo, arq = sys.argv[1], sys.argv[2]
E = json.loads(open(arq, "rb").read().decode("utf-8"))
a = int(sys.argv[3]) if len(sys.argv) > 3 else 0
z = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 6
if modo == "pagina_cheia":
    for i, e in enumerate(E["trocas"]):
        if a <= i <= z:
            print("#%d PT_PARA: %s\n#%d EN_PARA: %s" % (i, e["pt_para"], i, e["en_para"]))
elif modo == "pagina":
    for i, e in enumerate(E["trocas"]):
        if a <= i <= z:
            print("#%d %s" % (i, e.get("achado", "")[:160]))
            print("  PT: " + dif(e["pt_de"], e["pt_para"]))
            print("  EN: " + dif(e["en_de"], e["en_para"]))
else:
    for k in ("cabecalhos", "trocas"):
        for i, e in enumerate(E.get(k, [])):
            if a <= i <= z:
                print("#%s%d %s | %s" % (k[0], i, e["modulo"], e.get("achado", "")[:120]))
                print("  " + dif(e["de"], e["para"]))
