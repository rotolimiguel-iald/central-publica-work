# -*- coding: utf-8 -*-
"""texto_do_registro_R2_v419.py -- (gerencia c1, 20/12/2026, night; by hand) writes R2 of o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json for
the page R4: the sections that «say» are now 2..13 (the new section 7) and the readings are section 14; the verdict suffix names the spectral
triple, the typed pigeonhole family with its diagonal and the true one typed apart, the Lagrangian as writing and the self-reduction with the
decider as hypothesis; three limits change, three are added, three «não diz» are added. Every code span of the new lines must be a code span
the page R4 already carries (so the register says nothing the page does not). R1 is kept by a byte backup; temp -> read back -> replace.
usage: python -I -B -X utf8 texto_do_registro_R2_v419.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json")
R4 = os.path.join(HERE, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R4.md")
CODE = re.compile(r"`([^`]+)`")

SUFIXO = ("THE_SPEED_OF_LIGHT_AS_THE_IMAGE_OF_THE_WHOLE_CUT_AND_BETA_AS_THE_CUT_OF_THE_RETURN_OF_THE_ECHO__THE_VALUE_OF_C_DOES_NOT_COME_FROM_THE_CUT__"
          "THE_LORENTZ_SIGNATURE_FORCED_BY_THE_THREE_BOOSTS_OF_THE_PAIR_AND_THE_REFLECTION_OF_THE_NAME_AS_THE_METRIC_IN_THE_SPECTRAL_TRIPLE_OF_THE_PAIR_"
          "IN_FINITE_DIMENSION__THE_FORMULA_AS_ITS_OWN_ENCODING_AND_THE_CLOCK_AS_THE_ONLY_REST__THE_MACHINE_OF_THE_DEATHS_DECIDES_EVERY_FORMULA_WITH_A_"
          "CLOCK_POLYNOMIAL_IN_THE_LENGTH_AND_THE_LARGEST_SHADOW__LOGARITHMIC_WIDTH_IN_P__THE_TYPED_PIGEONHOLE_FAMILY_RECOGNIZED_ON_THE_TAPE_WITH_ITS_"
          "DIAGONAL_AND_THE_TRUE_PIGEONHOLE_TYPED_APART__THE_WALL_OF_THE_FAMILIES__THE_LAGRANGIAN_AS_WRITING_AND_THE_GENERATOR_WITH_GAP_BETA__THE_SELF_"
          "REDUCTION_ON_THE_TAPE_WITH_THE_DECIDER_AS_HYPOTHESIS__WALLS_OF_THE_NAMED_RULES__THE_CLASSICAL_FRONTIER_WITHOUT_A_TERM__GATE_UNMOVED")
# limits: (index in R1, the R1 text must start with, the R2 text); then the added ones
TROCA_LIMITE = [
    (0, "[OPEN] a fronteira na língua clássica",
     "[OPEN] a fronteira na língua clássica: computar o leitor, na máquina de fita que recebe só a fórmula, em tempo polinomial (`AFronteira`); pela "
     "parede da cota, é o mesmo que existir uma máquina de fita com relógio polinomial que computa `decideSAT`; um reconhecedor na fita, seguro e "
     "completo, é a própria fronteira (`a_parede_das_familias`); escrever na fita o bit do zero da Lagrangiana, ou o leitor da fórmula, também é ela "
     "(`a_lagrangiana_na_fita_e_a_fronteira`, `o_que_falta_e_escrever_o_leitor`)"),
    (2, "[REAL] a família dos pombos é reconhecida na fita",
     "[REAL] a família tipada dos pombos é reconhecida na fita só na escrita exata, onde o bit é constante; essa família traz o par diagonal de cada "
     "pombo consigo mesmo e não tem Nome para todo número de buracos (`php_sem_nome_para_todo_b`): não é a casa dos pombos de Haken, que está tipada "
     "à parte, sem a diagonal (`phpVerdadeira_sem_nome`, `a_diagonal_muda_o_sentido`); reconhecê-la a menos da ordem das cláusulas e do nome das "
     "variáveis está [OPEN]"),
    (6, "[REAL] a assinatura de Lorentz é forçada",
     "[REAL] a assinatura de Lorentz é forçada pelos três geradores de impulso do par sobre o bloco hermitiano e é a forma do reflexo do Nome nos "
     "vetores reais do espelho (`o_reflexo_do_nome_e_a_metrica`), em dimensão finita; nenhum atlas é reconstruído; [OPEN] métrica curva, atlas e "
     "solução global da lei de campo"),
]
NOVOS_LIMITES = [   # inserted before the last limit (the readings), in this order
    "[REAL] o triplo espectral do par é ímpar, de KO-dimensão 1, e o do sinal é par, de KO-dimensão 0; o módulo força o ½ e o fluxo dá o e, mas o "
    "nat não sai do triplo (`o_nat_nao_sai_do_triplo`): que o gap seja um nat é definição; [OPEN] o coeficiente de Einstein–Hilbert da ação espectral",
    "[REAL] o gerador da TGL na fórmula tem gap β_TGL e apaga o que não é Nome, mas escrever o projetor nos Nomes é ler o Nome "
    "(`o_projetor_le_o_nome`); a Lagrangiana não é convexa nos negativos (`hessiana_nao_e_semidefinida`)",
    "[REAL, dado o decisor completo] a autorredução escreve o Nome consultando o decisor, e o laço tem relógio polinomial (`loopClock_le_bound`); "
    "o decisor completo é hipótese, e a composição que entrega o Nome a partir dele está [OPEN]",
]
NOVOS_NAO_DIZ = [
    "que o laço da autorredução decida SAT sozinho: o decisor completo é hipótese dele",
    "que a família tipada dos pombos seja a casa dos pombos de Haken: ela traz a diagonal",
    "que o triplo espectral do par fixe o nat ou o coeficiente de Einstein–Hilbert",
]

b0 = open(P, "rb").read()
T = json.loads(b0)
assert T["revisao"] == "R1" and T["secoes_diz"] == list(range(2, 13)) and T["secao_das_leituras"] == 13 and len(T["limites"]) == 9, "not the R1 this script reads"
pagina = open(R4, "rb").read().decode("utf-8")
na_pagina = set(CODE.findall(pagina))
secs = re.split(r"(?m)^## ", pagina)
assert len(secs) == 18 and secs[14].startswith("14. ") and secs[7].startswith("7. "), "R4 must have 17 sections, with the readings in 14"
for i, ini, novo in TROCA_LIMITE:
    assert T["limites"][i].startswith(ini), (i, T["limites"][i][:60])
    T["limites"][i] = novo
T["limites"][-1:-1] = NOVOS_LIMITES
T["nao_diz"] += NOVOS_NAO_DIZ
T["secoes_diz"] = list(range(2, 14))
T["secao_das_leituras"] = 14
T["veredito_sufixo"] = SUFIXO
T["revisao"] = "R2"
assert SUFIXO.endswith("__GATE_UNMOVED") and "CONFIRM" not in SUFIXO and "PROVED" not in SUFIXO
novos = [x for _, _, x in TROCA_LIMITE] + NOVOS_LIMITES + NOVOS_NAO_DIZ
fora = sorted({s for x in novos for s in CODE.findall(x)} - na_pagina)
assert not fora, ("the register would name what the page does not", fora)
assert not re.search(r"0[.,]0120313", json.dumps(T, ensure_ascii=False)), "beta literal"
assert not re.search(r"Kimi|Qwen|Codex|gerência|operador (?:disse|pediu|mandou)", json.dumps(T, ensure_ascii=False)), "a word of process"
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("limites %d | nao_diz %d | secoes_diz %s | leituras %d | sufixo %d caracteres | %d -> %d bytes" % (
    len(T["limites"]), len(T["nao_diz"]), T["secoes_diz"], T["secao_das_leituras"], len(SUFIXO), len(b0), len(out)))
if "--seco" in sys.argv:
    sys.exit(0)
bak = P + ".bak_%s_R1" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(b0)
os.replace(tmp, P)
print("gravado", P, "| backup", os.path.basename(bak))
