# -*- coding: utf-8 -*-
"""Read-only: every code span of the register (limits and what it does not say) must be a code span of the page R23 (PT and EN).
usage: python -I -B -X utf8 conferir_registro_contra_pagina_r23.py"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
D = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\o_que_fica_claro_v419"
CODE = re.compile(r"`([^`]+)`")
T = json.loads(open(os.path.join(D, "TEXTO_DO_REGISTRO_v419.json"), "rb").read())
spans = sorted({s for x in T["limites"] + T["nao_diz"] for s in CODE.findall(x)})
ok = True
for suf in ("", "_en"):
    p = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R23%s.md" % suf)
    b = open(p, "rb").read()
    na = set(CODE.findall(b.decode("utf-8")))
    falta = [s for s in spans if s not in na]
    ok = ok and not falta
    print("%s | sha16 %s | %d B | trechos de codigo do registro %d | fora da pagina: %s" % (
        os.path.basename(p), hashlib.sha256(b).hexdigest()[:16], len(b), len(spans), falta or "-"))
print("registro: revisao %s | limites %d | nao_diz %d | sufixo %d caracteres" % (
    T["revisao"], len(T["limites"]), len(T["nao_diz"]), len(T["veredito_sufixo"])))
sys.exit(0 if ok else 1)
