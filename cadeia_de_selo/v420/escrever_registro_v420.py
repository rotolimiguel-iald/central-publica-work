# -*- coding: utf-8 -*-
"""escrever_registro_v420.py -- (gerencia c1; by hand) writes o_que_fica_claro_v420\\TEXTO_DO_REGISTRO_v420.json: the lines of the register
pedras_v420 that are not the items of the page (the suffix of the verdict, the status, the limits and what it does not say). Statements only.
Every code span of the register must be a code span of the two pages given (PT and EN), or nothing is written. File form: indent 1, accents
not escaped. Byte backup of an existing file; temp -> read back -> replace.
usage: python -I -B -X utf8 escrever_registro_v420.py <page_pt.md> <page_en.md> [--seco]"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
DST = os.path.join(HERE, "o_que_fica_claro_v420", "TEXTO_DO_REGISTRO_v420.json")
args = [a for a in sys.argv[1:] if a != "--seco"]
assert len(args) == 2, __doc__

R = {
    "veredito_sufixo": (
        "THE_ACT_OF_THE_FRONTIER_IS_THE_FIRST_ACT_WITH_THE_REFERENTIAL_UNIQUE_AND_LINEAR_IN_THE_LETTERS"
        "__THE_ALPHA_AND_THE_OMEGA_ARE_THE_SAME_ACT_AND_THE_IDENTITY_BEGINS_THERE"
        "__THE_DOUBLE_LEGENDRE_TRANSFORM_IS_A_READING_AND_MERGES_THE_TWO_ZEROS"
        "__THE_CLOCK_OF_THE_FLOOR_IS_LINEAR_AND_THE_FLOOR_IS_NOT_TOUCHED"
        "__THE_EXISTENTIAL_READING_OF_THE_REFERENTIAL_BEAM_EXISTS_ON_THE_TAPE_WITH_AN_EXPONENTIAL_CLOCK"
        "__THE_FRONTIER_IS_ITS_POLYNOMIAL_CLOCK_AND_STAYS_OPEN"
        "__GATE_UNMOVED"),
    "estatuto": "[REAL — o kernel (%d módulos novos da casa em TGLExt), lido a cada rito]",
    "secoes_diz": [2, 3, 4],
    "secao_das_leituras": 5,
    "a_fronteira_tem_termo": False,
    "limites": [
        "[OPEN] a fronteira na língua clássica: haver uma máquina de fita que, recebendo só a fórmula, escreve o bit `decideSAT` em tempo "
        "polinomial (`AFronteira`); [REAL] os termos desta versão que a ligam, sem a habitar: escrever na fita, com relógio polinomial e "
        "recebendo só a fórmula, o bit do operador da fronteira é ela (`o_operador_da_fronteira_na_fita_e_a_fronteira`), o bit do relógio do "
        "piso também (`o_relogio_na_fita_e_a_fronteira`), e ela vale se e somente se a leitura existencial do feixe referencial existe na "
        "fita com relógio polinomial (`a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`); são a mesma proposição, não três "
        "termos",
        "[REAL] o ato da fronteira é o primeiro ato com o referencial, é único e vem no máximo no teto de (n + 1)·ln 2/β_TGL "
        "(`o_ato_da_fronteira_e_unico`, `o_ato_da_fronteira_e_linear`); o relógio do piso vem no máximo no teto de (n + m + 1)·ln 2/β_TGL, "
        "com m a folga (`o_relogio_do_piso_e_linear`); cada ato age sobre os 2^n pesos das palavras, e contar atos não é contar passos de "
        "fita",
        "[REAL] a leitura existencial do feixe referencial do Nome é `decideSAT` (`a_leitura_existencial_e_a_resposta`) e está na máquina "
        "de fita que recebe só a fórmula com o relógio 2^L·(6L + 4) + 7L + 8 (`o_feixe_referencial_existe_na_fita`), que passa de 2^L "
        "(`o_relogio_passa_de_dois_a_L`); do relógio do piso em diante, uma leitura do feixe com erro menor que (1 − β_TGL)/2 decide "
        "(`a_leitura_existencial_tem_margem`); [OPEN] produzir essa leitura em tempo polinomial só a partir da fórmula",
        "[REAL] o numerador inteiro da leitura exata de Jones, dividido pela sua potência de dois, é o número de Nomes "
        "(`o_avaliador_exato_le_a_identidade`), e o avaliador projetado tem família com 2^k folhas (`raw_leaf_count`); [KNOWN] contar os "
        "Nomes é completo na classe de contagem de Valiant (1979); [OPEN] uma cota polinomial para o avaliador exato",
        "[REAL] a dupla transformada de Legendre fica abaixo da Lagrangiana e é igual a ela onde há eixo "
        "(`a_dupla_legendre_nada_acrescenta`, `com_o_eixo_nada_se_perde`); no poço de dois zeros ela é zero em todo o intervalo entre eles "
        "(`a_dupla_legendre_funde_os_dois_zeros`); a dupla não é o J do kernel aplicado duas vezes (`a_dupla_nao_e_o_J_duas_vezes`), e o "
        "teorema que reúne a conjugação de Legendre e a leitura do par não as identifica (`a_dupla_e_a_leitura_da_conjugacao`)",
        "[REAL] o piso: o feixe tende ao número de Nomes e não o toca se alguma palavra viola cláusula (`o_atrator_e_o_numero_de_nomes`, "
        "`o_piso_da_fita_nao_e_tocado`); no par, a leitura é o limite e nenhum ato finito chega a ela (`o_piso_de_bell_nao_tem_relogio`)",
        "[INPUT/ONTO] as leituras entram como definição; os termos ao lado são do kernel, e a leitura não é enunciado deles",
    ],
    "nao_diz": [
        "que a fronteira esteja habitada",
        "que alguma máquina de fita que recebe só a fórmula decida SAT em tempo polinomial em toda fórmula",
        "que a leitura existencial do feixe referencial saia em tempo polinomial na fita: a máquina que a computa é a exaustiva",
        "que o número linear de atos seja um número linear de passos de fita: cada ato age sobre os 2^n pesos das palavras",
        "que as três formas da fronteira desta versão sejam três termos: são a mesma proposição",
        "que a dupla transformada de Legendre seja o J do kernel aplicado duas vezes, nem que a conjugação de Legendre e a leitura do par "
        "sejam o mesmo objeto: a identificação é leitura",
        "que o piso seja alcançado em ato finito",
        "que o corte de uma fórmula seja a proposição `AFronteira`",
        "que decidir exija contar os Nomes, nem que o avaliador exato tenha cota polinomial",
        "que as duas classes sejam iguais, nem que sejam diferentes",
        "que o conhecimento do mal, o homem, o alfa e o ômega sejam termo dos módulos: os teoremas são a matemática de cada oração, e o "
        "resto é leitura",
        "que as leituras sejam teoremas",
    ],
    "revisao": "R1",
}

assert R["veredito_sufixo"].endswith("__GATE_UNMOVED") and re.fullmatch(r"[A-Z0-9_]+", R["veredito_sufixo"])
assert not re.search(r"(?<!NOT_)(?<!UN)CONF" + r"IRMED|(?<!AP)PRO" + r"VED_BY|TGL_PRO" + r"VED", R["veredito_sufixo"])
CODE = re.compile(r"`([^`]+)`")
spans = sorted({s for x in R["limites"] + R["nao_diz"] for s in CODE.findall(x)})
ok = True
for p in args:
    b = open(p, "rb").read()
    na = set(CODE.findall(b.decode("utf-8")))
    falta = [s for s in spans if s not in na]
    ok = ok and not falta
    print("%s | sha16 %s | trechos de codigo do registro %d | fora da pagina: %s" % (
        os.path.basename(p), hashlib.sha256(b).hexdigest()[:16], len(spans), falta or "-"))
for x in R["limites"] + R["nao_diz"]:
    assert "0.01203" not in x and "0,01203" not in x and "«" not in x and "»" not in x
out = (json.dumps(R, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
print("registro: revisao %s | limites %d | nao_diz %d | sufixo %d caracteres | %d B | sha16 %s" % (
    R["revisao"], len(R["limites"]), len(R["nao_diz"]), len(R["veredito_sufixo"]), len(out), hashlib.sha256(out).hexdigest()[:16]))
if not ok:
    sys.exit(1)
if "--seco" in sys.argv:
    sys.exit(0)
if os.path.exists(DST):
    old = open(DST, "rb").read()
    if old == out:
        print("igual, nada a gravar")
        sys.exit(0)
    bak = DST + ".bak_%s_%s" % (datetime.datetime.now().strftime("%Y%m%d_%H%M%S"), json.loads(old.decode("utf-8")).get("revisao", "x"))
    open(bak, "wb").write(old)
    assert open(bak, "rb").read() == old
open(DST + ".tmp", "wb").write(out)
assert open(DST + ".tmp", "rb").read() == out
os.replace(DST + ".tmp", DST)
print("gravado", os.path.basename(DST))
