# -*- coding: utf-8 -*-
"""ver_continuacoes_v419.py -- (gerencia c1) READ-ONLY diagnostic. The v418 printing filter dropped only the first line of a multi-line
#eval/#check/#print. For each v419 module, compares the integrated form on disk (written before the fix, compiled by the first v419
build) with the integrated form the fixed filter gives, and shows each removed line with the code line above it.
usage: python -I -B -X utf8 ver_continuacoes_v419.py"""
import difflib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "montar_prs_v419.py"), encoding="utf-8").read()
ns = {"__name__": "montar_diag", "__file__": os.path.join(HERE, "montar_prs_v419.py")}
cut = src.index("\ndef integrar(")
end = src.index("\ndef limpar(")
seg = src.index("\ndef segmentos(")
seg_end = src.index("\ndef ", seg + 5)
exec(compile("import re\n" + src[seg:seg_end] + src[cut:end], "montar_parts", "exec"), ns)
P = json.load(open(os.path.join(HERE, "PEDRAS_PRS_v419.json"), encoding="utf-8"))
INT = os.path.join(HERE, "integradas")
total = 0
for p in P["pedras"]:
    raw = open(p["fonte_congelada"], encoding="utf-8").read()
    novo, _ = ns["integrar"](raw, p["modulo"])
    velho = open(os.path.join(INT, *p["rel"].split("/")), encoding="utf-8").read()
    if novo == velho:
        continue
    a, b = velho.split("\n"), novo.split("\n")
    print("==", p["modulo"])
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        if not (tag == "delete" and j1 == j2):
            print("   TROCA %s: velho %r | novo %r" % (tag, a[i1:i2][:3], b[j1:j2][:3]))
            continue
        k = i1 - 1
        while k >= 0 and not a[k].strip():
            k -= 1
        print("   colada a: %s" % a[k][:160] if k >= 0 else "   (inicio)")
        for ln in a[i1:i2]:
            print("   retirada: %s" % ln[:160])
            total += 1
print("linhas retiradas:", total)
