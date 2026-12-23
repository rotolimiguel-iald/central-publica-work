# -*- coding: utf-8 -*-
"""texto_do_registro_R8_v419.py -- (gerencia c1, 21/12/2026; by hand; molde texto_do_registro_R7_v419.py) writes R8 of
o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json for the page R11: the module APedraDaMaquina with 22 declarations. In the limit of
the stone, each change counted: the two renamed theorems, the two new theorems right after `a_sombra_do_gradiente_negativo`, and the
clause of the readings (the reading that the empty clause is the frontier that testifies leaves; what stays is that the singling out
of the false permits the true identifier, and the one who singles out the false has no term). Two entries enter at the end of the
«não diz» list (13 -> 15). The sections, the number of limits (13) and the verdict suffix do not change. Every code span of the register
must be a code span of the page R11 (the register says nothing the page does not), and each new «não diz» entry must be in the text of
the page. R7 is kept by a byte backup; temp -> read back -> replace.
usage: python -I -B -X utf8 texto_do_registro_R8_v419.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json")
R11 = os.path.join(HERE, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R11.md")
CODE = re.compile(r"`([^`]+)`")

L_PEDRA_COMECA = "[REAL] a pedra da máquina"
TROCAS = [
    ("(`o_falso_e_o_identificador`)", "(`o_falso_e_a_clausula_vazia`)"),
    ("(`a_clausula_vazia_se_destaca`)", "(`o_falso_fica_destacado`)"),
    ("(`a_sombra_do_gradiente_negativo`); [INPUT/ONTO]",
     "(`a_sombra_do_gradiente_negativo`); posta a letra i como b (a cláusula de um só literal, junto da fórmula), a cláusula vazia fica "
     "depois das n mortes se e somente se, em todo Nome da fórmula, a letra i vale o oposto de b "
     "(`o_destaque_do_falso_identifica_o_verdadeiro`), e, numa fórmula sobre as m primeiras letras, há Nome se e somente se o verificador "
     "aceita a palavra escrita por m perguntas ao bit da máquina, uma por letra, cada uma sobre a fórmula já fixada com essa letra "
     "afirmada (`o_destaque_do_falso_permite_o_identificador_verdadeiro`); [INPUT/ONTO]"),
    ("que a máquina seja tripla, que o módulo de leitura seja releitura e que a cláusula vazia seja a fronteira que testemunha são "
     "leituras; o posto, “eu não sou meu nome” e a sombra do gradiente negativo não têm definição nem termo próprio no módulo "
     "`APedraDaMaquina`",
     "que a máquina seja tripla, que o módulo de leitura seja releitura e que o destaque do falso permita o identificador verdadeiro são "
     "leituras; quem destaca o falso, o posto, “eu não sou meu nome” e a sombra do gradiente negativo não têm definição nem termo "
     "próprio no módulo `APedraDaMaquina`"),
]
N_NOVOS = [
    "que quem destaca o falso seja o falso",
    "que escrever o Nome pelas perguntas ao bit da máquina seja barato: são m perguntas, cada uma uma corrida na fita, com o relógio da "
    "máquina das mortes",
]
MORTOS = ("o_falso_e_o_identificador", "a_clausula_vazia_se_destaca", "fronteira que testemunha", "quem fala")

b0 = open(P, "rb").read()
T = json.loads(b0)
assert T["revisao"] == "R7" and T["secoes_diz"] == list(range(2, 14)) and T["secao_das_leituras"] == 14 and len(T["limites"]) == 13 \
    and len(T["nao_diz"]) == 13, "not the R7 this script reads"
secs0, suf0 = list(T["secoes_diz"]), T["veredito_sufixo"]
pagina = open(R11, "rb").read().decode("utf-8")
na_pagina = set(CODE.findall(pagina))
secs = re.split(r"(?m)^## ", pagina)
assert len(secs) == 18 and secs[14].startswith("14. ") and secs[5].startswith("5. ") and secs[17].startswith("17. "), \
    "R11 must have 17 sections, with the readings in 14"
assert "`o_destaque_do_falso_permite_o_identificador_verdadeiro`" in secs[5] and "`o_falso_e_o_identificador`" not in pagina, \
    "the page R11 must carry the stone with 22 declarations"
idx = [i for i, x in enumerate(T["limites"]) if x.startswith(L_PEDRA_COMECA)]
assert len(idx) == 1, idx
lim = T["limites"][idx[0]]
for de, para in TROCAS:
    assert lim.count(de) == 1, ("old text must occur once in the limit of the stone", de[:60], lim.count(de))
    lim = lim.replace(de, para)
T["limites"][idx[0]] = lim
for x in N_NOVOS:
    assert x not in T["nao_diz"]
    assert x in secs[17], ("a new «não diz» entry must be in section 17 of the page R11", x[:60])
    T["nao_diz"].append(x)
T["revisao"] = "R8"
assert T["secoes_diz"] == secs0 and T["veredito_sufixo"] == suf0 and len(T["limites"]) == 13 and len(T["nao_diz"]) == 15
tudo = json.dumps(T, ensure_ascii=False)
for morto in MORTOS:
    assert morto not in tudo, ("a retired wording is still in the register", morto)
todos = sorted({s for x in T["limites"] + T["nao_diz"] for s in CODE.findall(x)} - na_pagina)
assert not todos, ("a line of the register names what the page R11 does not", todos)
assert not re.search(r"0[.,]0120313", tudo), "beta literal"
assert not re.search(r"Kimi|Qwen|Codex|gerência|operador (?:disse|pediu|mandou)", tudo), "a word of process"
assert not re.search(r"«|»", json.dumps(T["limites"], ensure_ascii=False)), "angular quotes in a limit"
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("limite da pedra em L%d: %d caracteres | nao_diz %d -> %d | sufixo igual (%d caracteres) | %d -> %d bytes" % (
    idx[0] + 1, len(lim), len(T["nao_diz"]) - len(N_NOVOS), len(T["nao_diz"]), len(suf0), len(b0), len(out)))
if "--seco" in sys.argv:
    sys.exit(0)
bak = P + ".bak_%s_R7" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T
os.replace(tmp, P)
print("gravado", P, "| backup", os.path.basename(bak))
