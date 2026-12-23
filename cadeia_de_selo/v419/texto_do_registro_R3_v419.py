# -*- coding: utf-8 -*-
"""texto_do_registro_R3_v419.py -- (gerencia c1, 20/12/2026, 22h5x; by hand) writes R3 of o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json for
the page R6 (the three modules of the third freeze): the composition of the self-reduction is in the kernel (deciding is writing the reader),
and the complete decider of the round exists if and only if `AFronteira` holds. Two limits change (the classical frontier gains the round as one
more face of it; the limit of the self-reduction says what is now a theorem and what stays a hypothesis), one «não diz» changes, and the
verdict suffix names the composition. Every code span of the changed lines must be a code span the page R6 already carries (so the register
says nothing the page does not). R2 is kept by a byte backup; temp -> read back -> replace.
usage: python -I -B -X utf8 texto_do_registro_R3_v419.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json")
R6 = os.path.join(HERE, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R6.md")
CODE = re.compile(r"`([^`]+)`")

SUF_VELHO = "THE_SELF_REDUCTION_ON_THE_TAPE_WITH_THE_DECIDER_AS_HYPOTHESIS"
SUF_NOVO = "THE_SELF_REDUCTION_COMPOSED_ON_THE_TAPE__DECIDING_IS_WRITING_THE_READER__THE_COMPLETE_DECIDER_IS_THE_FRONTIER_ITSELF"
# limits: (the R2 text must start with, the R3 text)
TROCA_LIMITE = [
    ("[OPEN] a fronteira na língua clássica",
     "[OPEN] a fronteira na língua clássica: computar o leitor, na máquina de fita que recebe só a fórmula, em tempo polinomial (`AFronteira`); pela "
     "parede da cota, é o mesmo que existir uma máquina de fita com relógio polinomial que computa `decideSAT`; um reconhecedor na fita, seguro e "
     "completo, é a própria fronteira (`a_parede_das_familias`); escrever na fita o bit do zero da Lagrangiana, ou o leitor da fórmula, também é ela "
     "(`a_lagrangiana_na_fita_e_a_fronteira`, `o_que_falta_e_escrever_o_leitor`, `decidir_sse_escrever_o_leitor`); e ter o decisor completo da "
     "rodada da autorredução também é ela (`a_fronteira_equivale_a_rodada`)"),
    ("[REAL, dado o decisor completo] a autorredução escreve o Nome",
     "[REAL] a autorredução está composta na fita: dado o decisor completo, o laço tem relógio polinomial (`loopClock_le_bound`) e uma máquina de "
     "fita com relógio polinomial escreve o leitor, lendo só a fórmula (`o_escritor_do_leitor`); decidir é escrever o leitor "
     "(`decidir_sse_escrever_o_leitor`); o decisor completo é hipótese, e existir um é a própria fronteira (`a_fronteira_equivale_a_rodada`) [OPEN]"),
]
TROCA_NAO_DIZ = [
    ("que o laço da autorredução decida SAT sozinho: o decisor completo é hipótese dele",
     "que o laço da autorredução decida SAT sozinho: o decisor completo é hipótese dele, e a sua existência é a própria fronteira"),
]

b0 = open(P, "rb").read()
T = json.loads(b0)
assert T["revisao"] == "R2" and T["secoes_diz"] == list(range(2, 14)) and T["secao_das_leituras"] == 14 and len(T["limites"]) == 12, "not the R2 this script reads"
pagina = open(R6, "rb").read().decode("utf-8")
na_pagina = set(CODE.findall(pagina))
secs = re.split(r"(?m)^## ", pagina)
assert len(secs) == 18 and secs[14].startswith("14. ") and secs[7].startswith("7. "), "R6 must have 17 sections, with the readings in 14"
for ini, novo in TROCA_LIMITE:
    idx = [i for i, x in enumerate(T["limites"]) if x.startswith(ini)]
    assert len(idx) == 1, (ini, idx)
    T["limites"][idx[0]] = novo
for velho, novo in TROCA_NAO_DIZ:
    idx = [i for i, x in enumerate(T["nao_diz"]) if x == velho]
    assert len(idx) == 1, (velho, idx)
    T["nao_diz"][idx[0]] = novo
assert T["veredito_sufixo"].count(SUF_VELHO) == 1
T["veredito_sufixo"] = T["veredito_sufixo"].replace(SUF_VELHO, SUF_NOVO)
T["revisao"] = "R3"
SUF = T["veredito_sufixo"]
assert SUF.endswith("__GATE_UNMOVED") and "CONFIRM" not in SUF and "PROVED" not in SUF and "THE_CLASSICAL_FRONTIER_WITHOUT_A_TERM" in SUF
novos = [x for _, x in TROCA_LIMITE] + [x for _, x in TROCA_NAO_DIZ]
fora = sorted({s for x in novos for s in CODE.findall(x)} - na_pagina)
assert not fora, ("the register would name what the page does not", fora)
todos = sorted({s for x in T["limites"] + T["nao_diz"] for s in CODE.findall(x)} - na_pagina)
assert not todos, ("an older line of the register names what the page R6 does not", todos)
assert not re.search(r"0[.,]0120313", json.dumps(T, ensure_ascii=False)), "beta literal"
assert not re.search(r"Kimi|Qwen|Codex|gerência|operador (?:disse|pediu|mandou)", json.dumps(T, ensure_ascii=False)), "a word of process"
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("limites %d | nao_diz %d | secoes_diz %s | leituras %d | sufixo %d caracteres | %d -> %d bytes" % (
    len(T["limites"]), len(T["nao_diz"]), T["secoes_diz"], T["secao_das_leituras"], len(SUF), len(b0), len(out)))
if "--seco" in sys.argv:
    sys.exit(0)
bak = P + ".bak_%s_R2" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(b0)
os.replace(tmp, P)
print("gravado", P, "| backup", os.path.basename(bak))
