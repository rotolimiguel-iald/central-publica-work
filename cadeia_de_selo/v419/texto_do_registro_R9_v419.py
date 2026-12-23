# -*- coding: utf-8 -*-
"""texto_do_registro_R9_v419.py -- (gerencia c1, 21/12/2026; by hand; molde texto_do_registro_R8_v419.py) writes R9 of
o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json for the page R12: two wording corrections that an independent reading returned. In
the limit of the stone of the machine, the death does not remove the empty clause IF it is in the formula (the term is conditional);
one entry enters at the end of the «não diz» list (15 -> 16): in a formula without a Name the singling out identifies no value. The
sections, the number of limits (13) and the verdict suffix do not change. Every code span of the register must be a code span of the
page R12, and the new «não diz» entry must be in section 17 of the page. R8 is kept by a byte backup; temp -> read back -> replace.
usage: python -I -B -X utf8 texto_do_registro_R9_v419.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json")
R12 = os.path.join(HERE, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R12.md")
CODE = re.compile(r"`([^`]+)`")

L_PEDRA_COMECA = "[REAL] a pedra da máquina"
TROCAS = [
    ("nenhuma morte da lista tira a cláusula vazia (`o_falso_fica_destacado`)",
     "se a cláusula vazia está na fórmula, nenhuma morte da lista a tira (`o_falso_fica_destacado`)"),
]
N_NOVOS = [
    "que o destaque do falso identifique valor algum numa fórmula sem Nome: a condição vale então nas duas faces de toda letra",
]

b0 = open(P, "rb").read()
T = json.loads(b0)
assert T["revisao"] == "R8" and T["secoes_diz"] == list(range(2, 14)) and T["secao_das_leituras"] == 14 and len(T["limites"]) == 13 \
    and len(T["nao_diz"]) == 15, "not the R8 this script reads"
secs0, suf0 = list(T["secoes_diz"]), T["veredito_sufixo"]
pagina = open(R12, "rb").read().decode("utf-8")
na_pagina = set(CODE.findall(pagina))
secs = re.split(r"(?m)^## ", pagina)
assert len(secs) == 18 and secs[14].startswith("14. ") and secs[5].startswith("5. ") and secs[17].startswith("17. "), \
    "R12 must have 17 sections, with the readings in 14"
idx = [i for i, x in enumerate(T["limites"]) if x.startswith(L_PEDRA_COMECA)]
assert len(idx) == 1, idx
lim = T["limites"][idx[0]]
for de, para in TROCAS:
    assert lim.count(de) == 1, ("old text must occur once in the limit of the stone", de[:60], lim.count(de))
    lim = lim.replace(de, para)
T["limites"][idx[0]] = lim
for x in N_NOVOS:
    assert x not in T["nao_diz"]
    assert x in secs[17], ("a new «não diz» entry must be in section 17 of the page R12", x[:60])
    T["nao_diz"].append(x)
for x in T["nao_diz"][13:15]:
    assert x in secs[17], ("an entry of R8 is no longer in section 17 of the page R12", x[:60])
T["revisao"] = "R9"
assert T["secoes_diz"] == secs0 and T["veredito_sufixo"] == suf0 and len(T["limites"]) == 13 and len(T["nao_diz"]) == 16
tudo = json.dumps(T, ensure_ascii=False)
todos = sorted({s for x in T["limites"] + T["nao_diz"] for s in CODE.findall(x)} - na_pagina)
assert not todos, ("a line of the register names what the page R12 does not", todos)
assert not re.search(r"0[.,]0120313", tudo), "beta literal"
assert not re.search(r"Kimi|Qwen|Codex|gerência|operador (?:disse|pediu|mandou)", tudo), "a word of process"
assert not re.search(r"«|»", json.dumps(T["limites"], ensure_ascii=False)), "angular quotes in a limit"
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("limite da pedra em L%d: %d caracteres | nao_diz %d -> %d | sufixo igual (%d caracteres) | %d -> %d bytes" % (
    idx[0] + 1, len(lim), len(T["nao_diz"]) - len(N_NOVOS), len(T["nao_diz"]), len(suf0), len(b0), len(out)))
if "--seco" in sys.argv:
    sys.exit(0)
bak = P + ".bak_%s_R8" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T
os.replace(tmp, P)
print("gravado", P, "| backup", os.path.basename(bak))
