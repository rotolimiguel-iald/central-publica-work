# -*- coding: utf-8 -*-
"""Writes the body of TEXTO_DO_REGISTRO_v419.json (limits, what it does not say, the verdict suffix) as one line per entry, so that the
phrase guard of the page (conferir_guarda_pagina_v419.py, unit by unit) can read it before the candidate is generated.
usage: python -I -B -X utf8 registro_em_linhas.py <TEXTO_DO_REGISTRO_v419.json> <output.md>"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
r = json.loads(open(sys.argv[1], "rb").read().decode("utf-8"))
linhas = list(r["limites"]) + ["não diz " + x for x in r["nao_diz"]] + [r["veredito_sufixo"], r["estatuto"]]
assert all("\n" not in x for x in linhas)
b = ("\n".join(linhas) + "\n").encode("utf-8")
out = sys.argv[2]
with open(out + ".tmp", "wb") as fh:
    fh.write(b)
os.replace(out + ".tmp", out)
print("registro %s em %d linhas, %d B -> %s" % (r["revisao"], len(linhas), len(b), os.path.basename(out)))
