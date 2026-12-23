# -*- coding: utf-8 -*-
"""fazer_trocas_pnp_r23.py -- writes the exact replacements that bring into the two P = nP pages of the v419 the four modules of the
last batch (the flow as the no-jump step of the Lindblad of the frontier and the Gibbs weight; the formula and the parity of the pair;
the proper name and the adjusted board; the reader of the proper name): sentences in the item of the v419 in the arc, one sentence in
the first item of the open list and one sentence in what the section does not say. Each old text must occur exactly once in the page.
usage: python -I -B -X utf8 fazer_trocas_pnp_r23.py <P_IGUAL_NP pt.md> <P_IGUAL_NP en.md> <pasta de saida>"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
pt_p, en_p, out_d = sys.argv[1:4]

PT = [
    ["(`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. Nenhuma destas pedras é termo da fronteira [OPEN].",
     "(`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. O fluxo da Lagrangiana é o passo sem salto do Lindblad da fronteira e o "
     "peso de Gibbs da fórmula, e com mais de n·ln 2/β_TGL passos a soma dos seus pesos é ao menos 1 se e só se há Nome "
     "(`no_fluxo_bastam_passos_lineares`, na pedra OFluxoEOLindblad) [REAL]; os passos são lineares em n, e cada passo age sobre os "
     "2ⁿ pesos de uma vez. O custo de toda fórmula é a soma, sobre as cláusulas, do produto das projeções de paridade dos pares, a "
     "letra dada e o sinal pedido (`o_custo_e_a_soma_dos_produtos`, na pedra AFormulaEAParidadeDoPar) [REAL]. O nome próprio da "
     "fórmula é o Nome quando ele é um só; para toda família finita Φ de fórmulas há uma placa fixa de tabelas de paridade, "
     "4·(log₂|Φ| + 1) por altura, tal que cada fórmula da família tem Nome se e só se alguma fórmula com tabela, de altura até "
     "n + 2 e cláusulas de até três literais, tem um só Nome (`com_a_placa_o_sentido_e_o_posto_um`, na pedra OLeitorDoNomeProprio, "
     "sobre a contagem da pedra ONomeProprioEAPlacaAjustada, `tres_em_dezesseis_tabelas_dao_nome_proprio`) [REAL]; e basta "
     "reconhecer o posto até um: uma função que diga, em toda fórmula de no máximo um Nome, se ela tem Nome decide a família com a "
     "placa (`reconhecer_o_posto_ate_um_basta`) [REAL]. A contagem é a do isolamento (Valiant e Vazirani, 1986), e a lista fixa é à "
     "maneira de Adleman (1978) [KNOWN]. A placa existe por contagem, uma por tamanho e por família, e o teorema não dá a máquina "
     "que a constrói. Nenhuma destas pedras é termo da fronteira [OPEN]."],
    ["a máquina de relógio polinomial no comprimento não está construída e não está refutada [OPEN].",
     "a máquina de relógio polinomial no comprimento não está construída e não está refutada [OPEN]. Desde a v419, o kernel traz "
     "ainda que basta reconhecer o posto até um: com a placa ajustada de cada família finita de fórmulas, uma função que diga, em "
     "toda fórmula de no máximo um Nome, se ela tem Nome decide a família (`reconhecer_o_posto_ate_um_basta`) [REAL]; reconhecer "
     "isso na fita, com relógio polinomial, numa fórmula de cláusulas de até três literais, segue sem termo [OPEN], e a placa existe "
     "por contagem, sem a máquina que a constrói."],
    ["e não diz que toda fórmula tenha uma ordem boa, nem como achá-la. Validade no kernel não é creditação.",
     "e não diz que toda fórmula tenha uma ordem boa, nem como achá-la; nem que o fluxo da Lagrangiana, as contagens de paridade ou "
     "a placa ajustada decidam na fita: cada passo do fluxo age sobre os 2ⁿ pesos de uma vez, as contagens correm sobre as 2ⁿ "
     "palavras, e a placa existe por contagem, uma por tamanho e por família, sem a máquina que a constrói; reconhecer na fita o "
     "posto até um segue sem termo. Validade no kernel não é creditação."],
]

EN = [
    ["(`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. None of these stones is a term of the frontier [OPEN].",
     "(`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. The flow of the Lagrangian is the no-jump step of the Lindblad of the "
     "frontier and the Gibbs weight of the formula, and with more than n·ln 2/β_TGL steps the sum of its weights is at least 1 if "
     "and only if there is a Name (`no_fluxo_bastam_passos_lineares`, in the stone OFluxoEOLindblad) [REAL]; the steps are linear in "
     "n, and each step acts on the 2ⁿ weights at once. The cost of every formula is the sum, over the clauses, of the product of the "
     "parity projections of the pairs, the given letter and the asked sign (`o_custo_e_a_soma_dos_produtos`, in the stone "
     "AFormulaEAParidadeDoPar) [REAL]. The proper name of the formula is the Name when it is only one; for every finite family Φ of "
     "formulas there is a fixed board of parity tables, 4·(log₂|Φ| + 1) per height, such that each formula of the family has a Name "
     "if and only if some formula with a table, of height up to n + 2 and clauses of up to three literals, has only one Name "
     "(`com_a_placa_o_sentido_e_o_posto_um`, in the stone OLeitorDoNomeProprio, on the counting of the stone "
     "ONomeProprioEAPlacaAjustada, `tres_em_dezesseis_tabelas_dao_nome_proprio`) [REAL]; and it is enough to recognize the rank up "
     "to one: a function that says, on every formula of at most one Name, whether it has a Name decides the family with the board "
     "(`reconhecer_o_posto_ate_um_basta`) [REAL]. The counting is that of isolation (Valiant and Vazirani, 1986), and the fixed list "
     "is in the manner of Adleman (1978) [KNOWN]. The board exists by counting, one per size and per family, and the theorem does "
     "not give the machine that builds it. None of these stones is a term of the frontier [OPEN]."],
    ["the machine with a clock polynomial in the length is not built and is not refuted [OPEN].",
     "the machine with a clock polynomial in the length is not built and is not refuted [OPEN]. Since v419, the kernel also carries "
     "that it is enough to recognize the rank up to one: with the adjusted board of each finite family of formulas, a function that "
     "says, on every formula of at most one Name, whether it has a Name decides the family (`reconhecer_o_posto_ate_um_basta`) "
     "[REAL]; recognizing that on the tape, with a polynomial clock, on a formula of clauses of up to three literals, stays without "
     "a term [OPEN], and the board exists by counting, without the machine that builds it."],
    ["and it does not say that every formula has a good order, nor how to find one. Validity in the kernel is not creditation.",
     "and it does not say that every formula has a good order, nor how to find one; nor that the flow of the Lagrangian, the parity "
     "counts or the adjusted board decide on the tape: each step of the flow acts on the 2ⁿ weights at once, the counts run over the "
     "2ⁿ words, and the board exists by counting, one per size and per family, without the machine that builds it; recognizing the "
     "rank up to one on the tape stays without a term. Validity in the kernel is not creditation."],
]


def confere(nome, caminho, trocas):
    txt = open(caminho, "rb").read().decode("utf-8")
    ruins = [(k, txt.count(v), v[:90]) for k, (v, _) in enumerate(trocas) if txt.count(v) != 1]
    for r in ruins:
        print("  %s: troca %d ocorre %d vez(es): %s" % (nome, r[0], r[1], r[2]))
    return not ruins


ok = confere("PT", pt_p, PT) and confere("EN", en_p, EN)
assert len(PT) == len(EN)
if not ok:
    sys.exit(2)
for nome, trocas in (("troca_pnp_pt_R23.json", PT), ("troca_pnp_en_R23.json", EN)):
    b = (json.dumps(trocas, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    p = os.path.join(out_d, nome)
    with open(p + ".tmp", "wb") as f:
        f.write(b)
    os.replace(p + ".tmp", p)
    print(nome, len(trocas), "trocas", len(b), "B")
