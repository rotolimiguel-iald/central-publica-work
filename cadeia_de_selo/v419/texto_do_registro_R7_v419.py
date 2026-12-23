# -*- coding: utf-8 -*-
"""texto_do_registro_R7_v419.py -- (gerencia c1, 21/12/2026; by hand; molde texto_do_registro_R6_v419.py) writes R7 of
o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json for the page R10: the module APedraDaMaquina of the manager's channel (answer of the
operator of 21/12: it is the stone of the machine). Three changes, each counted: one limit enters right after the limit of the machine of
the deaths (12 -> 13); three entries enter at the end of the «não diz» list (10 -> 13); one stretch of the verdict suffix is extended where
it occurs once. The sections do not change. Every code span of the register must be a code span of the page R10 (the register says nothing
the page does not). R6 is kept by a byte backup; temp -> read back -> replace.
usage: python -I -B -X utf8 texto_do_registro_R7_v419.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json")
R10 = os.path.join(HERE, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R10.md")
CODE = re.compile(r"`([^`]+)`")

L_MORTES_COMECA = "[REAL] a máquina das mortes decide toda fórmula com relógio polinomial no comprimento e na maior sombra"
L_PEDRA = (
    "[REAL] a pedra da máquina: a morte de uma letra é, ao mesmo tempo, o corte, o par e a projeção (`a_maquina_e_tripla`), e um par "
    "formado sem conferir o índice pode dar a cláusula vazia numa fórmula que tem Nome (`sem_o_indice_a_relacao_falha`); a inscrição na "
    "sombra deixa a lista como está se e somente se a cláusula já está escrita (`so_a_primeira_leitura_escreve`) e a sombra conta as "
    "cláusulas distintas (`a_sombra_conta_as_clausulas_distintas`), logo reler não aumenta a sombra; que reler gaste relógio e que o "
    "custo more na maior sombra é argumento fora do kernel; uma cláusula é falsa em toda palavra se e somente se é a vazia "
    "(`o_falso_e_o_identificador`), nenhuma morte da lista tira a "
    "cláusula vazia (`a_clausula_vazia_se_destaca`), só ela proíbe o cubo inteiro (`a_fronteira_proibitiva`, que não fala de "
    "`AFronteira`), ela fica depois das n mortes da lista se e somente se o projetor nos Nomes é zero e, para todo β em (0, 1), se e "
    "somente se a soma das 2ⁿ palavras depois de k aplicações, cada uma com peso (1 − β) elevado a k vezes o seu custo, que é a soma no "
    "ângulo de Miguel desse mesmo β (`o_feixe_no_angulo_de_miguel`), tende a zero quando k cresce "
    "(`a_geometria_se_integra_pela_clausula_vazia`), e nesse caso o volume proibido total da fórmula é pelo menos 2ⁿ, só a ida "
    "(`a_sombra_do_gradiente_negativo`); [INPUT/ONTO] que a máquina seja tripla, que o módulo de leitura seja releitura e que a cláusula "
    "vazia seja a fronteira que testemunha são leituras; o posto, “eu não sou meu nome” e a sombra do gradiente negativo não têm "
    "definição nem termo próprio no módulo `APedraDaMaquina`")
N_NOVOS = [
    "que reler barateie a máquina das mortes: reler não aumenta a sombra e gasta relógio",
    "que o posto ou “eu não sou meu nome” dessa leitura tenham termo no módulo `APedraDaMaquina`: são leitura",
    "que `a_fronteira_proibitiva` decida `AFronteira`: ela conta as palavras que uma cláusula proíbe",
]
SUF_DE = "__LOGARITHMIC_WIDTH_IN_P__"
SUF_PARA = ("__LOGARITHMIC_WIDTH_IN_P__THE_STONE_OF_THE_MACHINE_THE_DEATH_OF_THE_LETTER_AS_CUT_PAIR_AND_PROJECTION_AND_THE_EMPTY_CLAUSE_AS_"
            "THE_ONLY_CLAUSE_FALSE_ON_EVERY_WORD__")

b0 = open(P, "rb").read()
T = json.loads(b0)
assert T["revisao"] == "R6" and T["secoes_diz"] == list(range(2, 14)) and T["secao_das_leituras"] == 14 and len(T["limites"]) == 12 \
    and len(T["nao_diz"]) == 10, "not the R6 this script reads"
secs0 = list(T["secoes_diz"])
pagina = open(R10, "rb").read().decode("utf-8")
na_pagina = set(CODE.findall(pagina))
secs = re.split(r"(?m)^## ", pagina)
assert len(secs) == 18 and secs[14].startswith("14. ") and secs[5].startswith("5. "), "R10 must have 17 sections, with the readings in 14"
assert "`APedraDaMaquina`" in secs[5], "the item of the stone must be in section 5 of the page R10"
idx = [i for i, x in enumerate(T["limites"]) if x.startswith(L_MORTES_COMECA)]
assert len(idx) == 1, idx
assert not any(x.startswith("[REAL] a pedra da máquina") for x in T["limites"])
T["limites"].insert(idx[0] + 1, L_PEDRA)
for x in N_NOVOS:
    assert x not in T["nao_diz"]
    T["nao_diz"].append(x)
suf0 = T["veredito_sufixo"]
assert suf0.count(SUF_DE) == 1 and re.fullmatch(r"[A-Z0-9_]+", SUF_PARA)
T["veredito_sufixo"] = suf0.replace(SUF_DE, SUF_PARA)
assert re.fullmatch(r"[A-Z0-9_]+", T["veredito_sufixo"]) and "___" not in T["veredito_sufixo"]
T["revisao"] = "R7"
assert T["secoes_diz"] == secs0 and len(T["limites"]) == 13 and len(T["nao_diz"]) == 13
todos = sorted({s for x in T["limites"] + T["nao_diz"] for s in CODE.findall(x)} - na_pagina)
assert not todos, ("a line of the register names what the page R10 does not", todos)
assert not re.search(r"0[.,]0120313", json.dumps(T, ensure_ascii=False)), "beta literal"
assert not re.search(r"Kimi|Qwen|Codex|gerência|operador (?:disse|pediu|mandou)", json.dumps(T, ensure_ascii=False)), "a word of process"
assert not re.search(r"«|»", json.dumps(T["limites"], ensure_ascii=False)), "angular quotes in a limit"
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("limite da pedra em L%d | nao_diz %d -> %d | sufixo %d -> %d caracteres | %d -> %d bytes" % (
    idx[0] + 1, len(T["nao_diz"]) - len(N_NOVOS), len(T["nao_diz"]), len(suf0), len(T["veredito_sufixo"]), len(b0), len(out)))
if "--seco" in sys.argv:
    sys.exit(0)
bak = P + ".bak_%s_R6" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T
os.replace(tmp, P)
print("gravado", P, "| backup", os.path.basename(bak))
