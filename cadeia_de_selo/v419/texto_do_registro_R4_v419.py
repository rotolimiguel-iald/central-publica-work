# -*- coding: utf-8 -*-
"""texto_do_registro_R4_v419.py -- (gerencia c1, 21/12/2026, 01h0x; by hand) writes R4 of o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json
for the page R7. The independent reading of 20/12 confirmed limits of the register that said more than the types; six limits change:
  1  the frontier: the zero of the Lagrangian and the reader of the sense ARE it (equivalences); the formula with a right reader GIVES it
     (one direction, `o_que_falta_e_escrever_o_leitor`);
  2  the largest shadow: exponential on the pigeonhole [KNOWN, Haken], hence no polynomial bound for every formula [KNOWN]; the lower bound
     of Haken is not typed [OPEN] (R3 said «not shown», which the line itself refuted);
  3  the typed pigeonhole family has no Name for any number of holes WITH AT LEAST ONE PIGEON (the hypothesis 1 ≤ p of the theorem);
  5  the act convention: each occupation costs a GIVEN positive real, read as β_TGL [ONTO];
  10 the generator: the gap is β_TGL by definition and the statement of the polynomial gap is its positivity (`gapEspectralPolinomial_iff`);
     the theorem of the Hessian is the quadratic form −2, and the non convexity is the calculus step [KNOWN];
  11 the self-reduction: the clock bound asks fuel of at most the length of the encoded input; the equivalence with the frontier is a
     theorem, and the complete decider stays a hypothesis [OPEN].
The verdict suffix, the «não diz» list and the sections do not change. Every code span of the register must be a code span of the page R7
(the register says nothing the page does not). R3 is kept by a byte backup; temp -> read back -> replace.
usage: python -I -B -X utf8 texto_do_registro_R4_v419.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json")
R7 = os.path.join(HERE, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R7.md")
CODE = re.compile(r"`([^`]+)`")

# limits: (the R3 text must start with, the R4 text)
TROCA_LIMITE = [
    ("[OPEN] a fronteira na língua clássica",
     "[OPEN] a fronteira na língua clássica: computar o leitor, na máquina de fita que recebe só a fórmula, em tempo polinomial (`AFronteira`); pela "
     "parede da cota, é o mesmo que existir uma máquina de fita com relógio polinomial que computa `decideSAT`; um reconhecedor na fita, seguro e "
     "completo, é a própria fronteira (`a_parede_das_familias`); escrever na fita o bit do zero da Lagrangiana também é ela "
     "(`a_lagrangiana_na_fita_e_a_fronteira`), e escrever o leitor do sentido também (`decidir_sse_escrever_o_leitor`); escrever a fórmula com um "
     "leitor certo a dá (`o_que_falta_e_escrever_o_leitor`); e ter o decisor completo da rodada da autorredução também é ela "
     "(`a_fronteira_equivale_a_rodada`)"),
    ("[REAL] a máquina das mortes decide toda fórmula",
     "[REAL] a máquina das mortes decide toda fórmula com relógio polinomial no comprimento e na maior sombra; a maior sombra é polinomial na "
     "largura induzida logarítmica e exponencial na casa dos pombos [KNOWN, Haken], logo não há cota polinomial da maior sombra para toda fórmula "
     "[KNOWN]; [OPEN] a cota inferior de Haken tipada no kernel"),
    ("[REAL] a convenção do ato (`ConvencaoDoAto`)",
     "[REAL] a convenção do ato (`ConvencaoDoAto`), em que cada ocupação do posto custa um real positivo dado (o campo da convenção, que se lê "
     "como β_TGL [ONTO]), é hipótese de contagem, não teorema"),
    ("[REAL] o gerador da TGL na fórmula",
     "[REAL] o gerador da TGL na fórmula anula os Nomes e vale −β_TGL no complemento; o gap é β_TGL por definição, e o enunciado do gap "
     "polinomial é só a positividade dele (`gapEspectralPolinomial_iff`); o gerador apaga o que não é Nome, mas escrever o projetor nos Nomes é "
     "ler o Nome (`o_projetor_le_o_nome`); na cláusula ¬x₀ ∨ ¬x₁ a forma quadrática da Hessiana nos negativos vale −2 "
     "(`hessiana_nao_e_semidefinida`), e que a Lagrangiana, por isso, não é convexa nos negativos é o passo de cálculo [KNOWN]"),
    ("[REAL] a autorredução está composta na fita",
     "[REAL] a autorredução está composta na fita: dado o decisor completo, com combustível de no máximo o comprimento da entrada codificada, o "
     "laço tem relógio polinomial (`loopClock_le_bound`) e uma máquina de fita com relógio polinomial escreve o leitor, lendo só a fórmula "
     "(`o_escritor_do_leitor`); decidir é escrever o leitor (`decidir_sse_escrever_o_leitor`); existir um decisor completo é a própria fronteira "
     "(`a_fronteira_equivale_a_rodada`); [OPEN] o decisor completo, que segue hipótese"),
]
# a change inside a limit: (the R3 limit starts with, old text, new text)
TROCA_DENTRO = [
    ("[REAL] a família tipada dos pombos",
     "e não tem Nome para todo número de buracos (`php_sem_nome_para_todo_b`)",
     "e, com pelo menos um pombo, não tem Nome para nenhum número de buracos (`php_sem_nome_para_todo_b`)"),
]

b0 = open(P, "rb").read()
T = json.loads(b0)
assert T["revisao"] == "R3" and T["secoes_diz"] == list(range(2, 14)) and T["secao_das_leituras"] == 14 and len(T["limites"]) == 12, \
    "not the R3 this script reads"
suf0, nao0, secs0 = T["veredito_sufixo"], list(T["nao_diz"]), list(T["secoes_diz"])
pagina = open(R7, "rb").read().decode("utf-8")
na_pagina = set(CODE.findall(pagina))
secs = re.split(r"(?m)^## ", pagina)
assert len(secs) == 18 and secs[14].startswith("14. ") and secs[7].startswith("7. "), "R7 must have 17 sections, with the readings in 14"
for ini, novo in TROCA_LIMITE:
    idx = [i for i, x in enumerate(T["limites"]) if x.startswith(ini)]
    assert len(idx) == 1, (ini, idx)
    T["limites"][idx[0]] = novo
for ini, velho, novo in TROCA_DENTRO:
    idx = [i for i, x in enumerate(T["limites"]) if x.startswith(ini)]
    assert len(idx) == 1 and T["limites"][idx[0]].count(velho) == 1, (ini, idx)
    T["limites"][idx[0]] = T["limites"][idx[0]].replace(velho, novo)
T["revisao"] = "R4"
assert T["veredito_sufixo"] == suf0 and T["nao_diz"] == nao0 and T["secoes_diz"] == secs0 and len(T["limites"]) == 12
for refutada in ("cada ocupação do posto custa β_TGL", "não está mostrada", "tem gap β_TGL e apaga", "a Lagrangiana não é convexa nos negativos (",
                 "não tem Nome para todo número de buracos", "existir um é a própria fronteira (`a_fronteira_equivale_a_rodada`) [OPEN]"):
    assert not any(refutada in x for x in T["limites"]), ("a refuted sentence is still in the limits", refutada)
novos = [x for _, x in TROCA_LIMITE] + [x for _, _, x in TROCA_DENTRO]
fora = sorted({s for x in novos for s in CODE.findall(x)} - na_pagina)
assert not fora, ("the register would name what the page does not", fora)
todos = sorted({s for x in T["limites"] + T["nao_diz"] for s in CODE.findall(x)} - na_pagina)
assert not todos, ("a line of the register names what the page R7 does not", todos)
assert not re.search(r"0[.,]0120313", json.dumps(T, ensure_ascii=False)), "beta literal"
assert not re.search(r"Kimi|Qwen|Codex|gerência|operador (?:disse|pediu|mandou)", json.dumps(T, ensure_ascii=False)), "a word of process"
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("limites %d | nao_diz %d | secoes_diz %s | leituras %d | sufixo igual | %d -> %d bytes" % (
    len(T["limites"]), len(T["nao_diz"]), T["secoes_diz"], T["secao_das_leituras"], len(b0), len(out)))
if "--seco" in sys.argv:
    sys.exit(0)
bak = P + ".bak_%s_R3" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(b0)
os.replace(tmp, P)
print("gravado", P, "| backup", os.path.basename(bak))
