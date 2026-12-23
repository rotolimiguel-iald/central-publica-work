# -*- coding: utf-8 -*-
"""Takes TEXTO_DO_REGISTRO_v419.json from R19 to R20: the four modules of the last batch (the flow as the no-jump step of the Lindblad
of the frontier and the Gibbs weight; the formula and the parity of the pair; the proper name and the adjusted board; the reader of
the proper name). Byte backup of R19; temporary file; same file form (indent 1, accents not escaped).

usage: python -I -B -X utf8 fazer_registro_R20.py
"""
import datetime
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\o_que_fica_claro_v419\TEXTO_DO_REGISTRO_v419.json"
b = open(P, "rb").read()
r = json.loads(b.decode("utf-8"))
if r["revisao"] != "R19":
    print("RECUSA: esperava R19, achei", r["revisao"])
    sys.exit(1)
assert (json.dumps(r, ensure_ascii=False, indent=1)).encode("utf-8") == b.rstrip(b"\n"), "a forma do arquivo nao e' indent 1"
termina_com_nl = b.endswith(b"\n")
assert len(r["limites"]) == 17 and len(r["nao_diz"]) == 28


def troca(texto, velho, novo, onde):
    n = texto.count(velho)
    if n != 1:
        print("RECUSA em", onde, ": esperava 1 ocorrencia, achei", n)
        sys.exit(1)
    return texto.replace(velho, novo)


def um_so(lista, trecho, onde):
    ks = [k for k, x in enumerate(lista) if trecho in x]
    assert len(ks) == 1, (onde, ks)
    return ks[0]


L, N = r["limites"], r["nao_diz"]

# limits [the generator on the formula]: the flow is the no-jump step of the Lindblad of the frontier and the Gibbs weight
k = um_so(L, "[REAL] o gerador da TGL na fórmula anula os Nomes", "limite do gerador")
FIM = "não é convexa nos negativos é o passo de cálculo [KNOWN]"
assert L[k].endswith(FIM), L[k][-120:]
L[k] = L[k] + ("; [REAL] o fluxo da Lagrangiana é o passo sem salto do Lindblad da fronteira, com um salto por cláusula, e é o peso de "
               "Gibbs da fórmula (`o_fluxo_e_a_populacao_do_passo_sem_salto`, `o_fluxo_e_o_peso_de_gibbs`); com mais de n·ln 2/β_TGL "
               "passos, a soma dos seus pesos é ao menos 1 se e somente se há Nome (`no_fluxo_bastam_passos_lineares`), e cada passo "
               "age sobre os 2^n pesos de uma vez: contar passos do fluxo não é contar passos de fita; o ramo sem salto não preserva "
               "o traço, e que o peso de Gibbs seja estado KMS é o caso geral, não instanciado")

# limits: a new entry, the proper name and the adjusted board, before the entry of the readings
k = um_so(L, "[INPUT/ONTO] as leituras entram como definição", "limite das leituras")
assert k == len(L) - 1, k
L[k:k] = [
    "[REAL] o nome próprio e a placa ajustada: o literal vale exatamente quando o par (letra dada, sinal pedido) tem a paridade dos "
    "sinais que concordam (`o_literal_vale_sse_o_par_tem_paridade_menos_um`), e o custo de toda fórmula é a soma, sobre as cláusulas, "
    "do produto das projeções de paridade dos pares (`o_custo_e_a_soma_dos_produtos`); o nome próprio é o Nome quando ele é um só, e "
    "então o projetor nos Nomes é o projetor de uma palavra, escrita em n cláusulas de uma letra "
    "(`no_nome_proprio_o_projetor_e_o_da_palavra`); se 2|S| ≤ 2^k ≤ 4|S|, ao menos três em cada dezesseis tabelas de paridade de "
    "altura k deixam exatamente uma palavra de S (`tres_em_dezesseis_tabelas_dao_nome_proprio`), e para toda família finita Φ de "
    "fórmulas há uma placa fixa de tabelas, 4·(log₂|Φ| + 1) por altura, tal que cada fórmula de Φ tem Nome se e somente se alguma "
    "fórmula com tabela, de altura até n + 2, tem um só Nome (`a_placa_ajustada_serve_toda_formula_da_familia`, "
    "`com_a_placa_o_sentido_e_o_posto_um`, `a_largura_da_placa`); a fórmula com a tabela tem cláusulas de até três literais e tantos "
    "Nomes quantos Nomes da fórmula servem a tabela (`a_largura_tres_fica`, `a_formula_com_a_tabela_tem_os_mesmos_nomes`); o leitor "
    "do posto um lê a família inteira (`o_leitor_do_posto_um_le_toda_formula`), e basta reconhecer o posto até um "
    "(`reconhecer_o_posto_ate_um_basta`); a contagem é a do isolamento (Valiant e Vazirani 1986), e a lista fixa é à maneira de "
    "Adleman (1978) [KNOWN]; a placa existe por contagem, uma por tamanho e por família, e o teorema não dá a máquina que a constrói; "
    "o reconhecedor é uma função sobre as fórmulas tipadas, e a máquina dele na fita não está tipada; [OPEN] reconhecer na fita, com "
    "relógio polinomial, se uma fórmula de cláusulas de até três literais que tem no máximo um Nome tem Nome",
]

# what the register does not say: three entries, after the one of the coin
k = um_so(N, "que haja procedimento polinomial com moeda que ache o Nome", "nao diz da moeda")
N[k + 1:k + 1] = [
    "que o fluxo da Lagrangiana decida na fita: os passos são lineares em n, e cada passo age sobre os 2^n pesos de uma vez; nem que "
    "o peso de Gibbs da fórmula esteja tipado como estado KMS, nem que o gradiente esteja ligado à fórmula por termo",
    "que a placa ajustada seja uma máquina: ela existe por contagem, uma por tamanho e por família, e o teorema não a constrói; nem "
    "que a placa dos teoremas seja a de uma rede treinada: é uma lista fixa de tabelas de paridade",
    "que o nome próprio seja lido na fita em tempo polinomial, nem que a paridade decida: reconhecer o posto até um na fita segue sem "
    "termo, e as contagens de paridade correm sobre as 2^n palavras",
]

# the verdict suffix: two places
s = r["veredito_sufixo"]
s = troca(s, "__THE_LAGRANGIAN_AS_WRITING_AND_THE_GENERATOR_WITH_GAP_BETA_BY_DEFINITION__",
          "__THE_LAGRANGIAN_AS_WRITING_AND_THE_GENERATOR_WITH_GAP_BETA_BY_DEFINITION__"
          "THE_FLOW_OF_THE_LAGRANGIAN_AS_THE_NO_JUMP_STEP_OF_THE_LINDBLAD_OF_THE_FRONTIER_AND_THE_GIBBS_WEIGHT_OF_THE_FORMULA__",
          "o sufixo, o fluxo")
s = troca(s, "__THE_OPTIMUM_IS_NOT_THE_NAME_AND_DECIDING_ITS_THRESHOLD_IS_DECIDING_THE_NAME__",
          "__THE_OPTIMUM_IS_NOT_THE_NAME_AND_DECIDING_ITS_THRESHOLD_IS_DECIDING_THE_NAME__"
          "THE_PROPER_NAME_BY_PARITY_AND_A_FIXED_BOARD_BY_COUNTING_FOR_EACH_FINITE_FAMILY__"
          "RECOGNIZING_ON_THE_TAPE_THE_RANK_UP_TO_ONE_WITHOUT_A_TERM__",
          "o sufixo, o nome proprio")
assert all(ch.isupper() or ch.isdigit() or ch == "_" for ch in s), "o sufixo so' tem maiusculas, digitos e sublinhado"
assert "___" not in s and not s.startswith("_") and not s.endswith("_")
r["veredito_sufixo"] = s
r["revisao"] = "R20"
assert len(r["limites"]) == 18 and len(r["nao_diz"]) == 31
for x in r["limites"] + r["nao_diz"]:
    assert "\u00ab" not in x and "\u00bb" not in x

novo = json.dumps(r, ensure_ascii=False, indent=1).encode("utf-8") + (b"\n" if termina_com_nl else b"")
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
with open(P + ".bak_" + ts + "_R19", "wb") as f:
    f.write(b)
assert os.path.getsize(P + ".bak_" + ts + "_R19") == len(b)
tmp = P + ".tmp"
with open(tmp, "wb") as f:
    f.write(novo)
assert os.path.getsize(tmp) == len(novo)
os.replace(tmp, P)
print("registro R19 -> R20 |", len(b), "->", len(novo), "bytes | limites", len(r["limites"]), "| nao_diz", len(r["nao_diz"]),
      "| sufixo", len(r["veredito_sufixo"]), "caracteres | backup", ts)
