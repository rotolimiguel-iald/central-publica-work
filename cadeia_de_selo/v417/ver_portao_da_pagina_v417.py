# -*- coding: utf-8 -*-
"""ver_portao_da_pagina_v417.py -- (READ-ONLY) the page of the v417, section by section, through the checks the composer of the handoff
applies to every public block BEFORE the run that seals (a refusal there would ask for another page, and so another candidate): the
text gate of the custody (custodia_g1.textos.portao), the H0DN block check (custodia_g1.h0dn.conferir_bloco, against the register of
the sealed base in Nos), the rule of history, the old language of the reader, the reserved word, and unfilled page markers.
usage: python -B -X utf8 ver_portao_da_pagina_v417.py"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes"); sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import h0dn as H0, textos as TX  # noqa: E402
V = Path(__file__).resolve().parent
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex", re.I)
PH = re.compile(r"\{[A-Z][A-Z0-9_:a-z]*\}")
core = json.loads((NOS / "um_absoluto.json").read_text(encoding="utf-8"))["core"]
ab = H0.registro_aberto(core); Vh = H0.valores(ab[1]); Ah = H0.acervo(core)
viol = []
for lg in ("pt", "en"):
    t = (V / "o_que_fica_claro_v417" / ("O_QUE_FICA_CLARO_v417%s.md" % ("" if lg == "pt" else "_en"))).read_bytes().decode("utf-8").replace("\r\n", "\n")
    conh = set(re.findall(r"(?<![0-9a-fA-F])[0-9a-f]{16}(?![0-9a-fA-F])", t))
    secs = list(re.finditer(r"^## (\d+)\. ([^\n]*)\n(.*?)(?=^## \d+\. |\Z)", t, re.M | re.S))
    print("%s: %d secoes, %d B" % (lg, len(secs), len(t.encode("utf-8"))))
    for m in secs:
        ident, bl = "%s_%s" % (lg.upper(), m.group(1)), m.group(0).strip()
        v = list(TX.portao(bl, conh, rotulo=ident)) + list(H0.conferir_bloco(bl, Vh, ident, acervo=Ah))
        if PH.search(bl):
            v.append("%s: marcador de pagina nao preenchido %s" % (ident, sorted(set(PH.findall(bl)))[:4]))
        if HISTORY.search(bl):
            v.append("%s: historia (%r)" % (ident, HISTORY.search(bl).group(0)))
        if re.search(r"sem o leitor|without the reader", bl):
            v.append("%s: a lingua antiga do leitor" % ident)
        if re.search(r"\b(provada|proved)\b", bl, re.I):
            v.append("%s: palavra reservada" % ident)
        viol += v
print("violacoes:", len(viol))
for x in viol:
    print("  -", str(x)[:420])
