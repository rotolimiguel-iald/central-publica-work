# -*- coding: utf-8 -*-
"""fazer_trocas_pnp_r21.py -- writes the exact replacements that bring into the two P = nP pages of the v419 the four modules that
came on 22/12: the item of the v419 in the arc, the first item of the open list and one sentence in what the section does not say.
Each old text must occur exactly once in the page.
usage: python -I -B -X utf8 fazer_trocas_pnp_r21.py <P_IGUAL_NP pt.md> <P_IGUAL_NP en.md> <pasta de saida>"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
pt_p, en_p, out_d = sys.argv[1:4]
NL = chr(10)

PT = [
    ["é a própria fronteira (`a_fronteira_equivale_a_rodada`) [REAL]. Nenhuma destas pedras é termo da fronteira [OPEN].",
     "é a própria fronteira (`a_fronteira_equivale_a_rodada`) [REAL]. Ler as setas junto com os nomes, na fita e com relógio, é a "
     "própria fronteira: toda forma de setas e nomes tem até três lados, e haver máquina polinomial que, recebendo só a fórmula, "
     "responde `decideSAT` em toda fórmula de até três lados é o mesmo que a fronteira (`ler_as_setas_com_os_nomes_e_a_fronteira`, "
     "na pedra AsSetasComOsNomes); a máquina das setas lê dois lados e não lê três (`a_maquina_das_setas_nao_le_tres_lados`) "
     "[REAL]. A casa dos pombos verdadeira não cabe em balde de largura logarítmica de expoente fixo "
     "(`a_casa_nao_mora_no_balde_logaritmico`, na pedra ACasaForaDoBalde) [REAL]. Com n + 1 meios-tempos de cortes de fator 1 − β, "
     "o feixe é ao menos 1 se e só se há Nome, e a sua parte inteira é o número de Nomes (`as_tres_dobras`, na pedra AsTresDobras) "
     "[REAL]; o feixe é uma soma sobre as 2ⁿ palavras, e escrever o seu bit na fita, com relógio polinomial e recebendo só a "
     "fórmula, é a fronteira (`as_tres_dobras_na_fita_e_a_fronteira`) [REAL]. Decidir se alguma leitura cumpre uma fração fixa das "
     "cláusulas da fórmula acolchoada é decidir o Nome (`o_limiar_e_o_nome`, na pedra OOtimoEOPerfeito), e cumprir a fração não é "
     "ter Nome (`o_otimo_nao_e_o_nome`) [REAL]. Nenhuma destas pedras é termo da fronteira [OPEN]."],
    ["aceita toda palavra que tem as letras da fórmula (`a_tautologia_do_espelho_e_a_fronteira`) [REAL]. Para as fórmulas de três "
     "lados em geral, a máquina de relógio polinomial no comprimento não está construída e não está refutada [OPEN].",
     "aceita toda palavra que tem as letras da fórmula (`a_tautologia_do_espelho_e_a_fronteira`) [REAL]; e a haver máquina "
     "polinomial que, recebendo só a fórmula, responde `decideSAT` em toda fórmula de até três lados "
     "(`ler_as_setas_com_os_nomes_e_a_fronteira`) [REAL]: o degrau de dois a três lados é a fronteira inteira "
     "(`de_dois_a_tres_lados`). Para as fórmulas de três lados em geral, a máquina de relógio polinomial no comprimento não está "
     "construída e não está refutada [OPEN]."],
    ["essa lista escrita por inteiro na fita. Validade no kernel não é creditação.",
     "essa lista escrita por inteiro na fita. Também não diz que ler as setas junto com os nomes seja um ponto aberto ao lado da "
     "fronteira: é ela; nem que o feixe das três dobras ou o limiar da fração das cláusulas decidam na fita: o feixe soma 2ⁿ pesos, "
     "e decidir o limiar é decidir o Nome. Validade no kernel não é creditação."],
]

EN = [
    ["is the frontier itself (`a_fronteira_equivale_a_rodada`) [REAL]. None of these stones is a term of the frontier [OPEN].",
     "is the frontier itself (`a_fronteira_equivale_a_rodada`) [REAL]. Reading the arrows together with the names, on the tape and "
     "with a clock, is the frontier itself: every form of arrows and names has at most three sides, and there being a polynomial "
     "machine that, receiving only the formula, answers `decideSAT` on every formula of at most three sides is the same as the "
     "frontier (`ler_as_setas_com_os_nomes_e_a_fronteira`, in the stone AsSetasComOsNomes); the machine of the arrows reads two "
     "sides and does not read three (`a_maquina_das_setas_nao_le_tres_lados`) [REAL]. The true pigeonhole does not fit in a bucket "
     "of logarithmic width with a fixed exponent (`a_casa_nao_mora_no_balde_logaritmico`, in the stone ACasaForaDoBalde) [REAL]. "
     "With n + 1 half-times of cuts of factor 1 − β, the beam is at least 1 if and only if there is a Name, and its integer part is "
     "the number of Names (`as_tres_dobras`, in the stone AsTresDobras) [REAL]; the beam is a sum over the 2ⁿ words, and writing "
     "its bit on the tape, with a polynomial clock and receiving only the formula, is the frontier "
     "(`as_tres_dobras_na_fita_e_a_fronteira`) [REAL]. Deciding whether some reading fulfils a fixed fraction of the clauses of the "
     "padded formula is deciding the Name (`o_limiar_e_o_nome`, in the stone OOtimoEOPerfeito), and fulfilling the fraction is not "
     "having a Name (`o_otimo_nao_e_o_nome`) [REAL]. None of these stones is a term of the frontier [OPEN]."],
    ["accepts every word that has the letters of the formula (`a_tautologia_do_espelho_e_a_fronteira`) [REAL]. For formulas of "
     "three sides in general, the machine with a clock polynomial in the length is not built and is not refuted [OPEN].",
     "accepts every word that has the letters of the formula (`a_tautologia_do_espelho_e_a_fronteira`) [REAL]; and to there being "
     "a polynomial machine that, receiving only the formula, answers `decideSAT` on every formula of at most three sides "
     "(`ler_as_setas_com_os_nomes_e_a_fronteira`) [REAL]: the step from two to three sides is the whole frontier "
     "(`de_dois_a_tres_lados`). For formulas of three sides in general, the machine with a clock polynomial in the length is not "
     "built and is not refuted [OPEN]."],
    ["that list written in full on the tape. Validity in the kernel is not creditation.",
     "that list written in full on the tape. Nor does it say that reading the arrows together with the names is an open point "
     "beside the frontier: it is the frontier; nor that the beam of the three folds or the threshold of the fraction of the clauses "
     "decide on the tape: the beam sums 2ⁿ weights, and deciding the threshold is deciding the Name. Validity in the kernel is not "
     "creditation."],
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
os.makedirs(out_d, exist_ok=True)
for nome, trocas in (("troca_pnp_pt_R21.json", PT), ("troca_pnp_en_R21.json", EN)):
    p = os.path.join(out_d, nome)
    assert not os.path.exists(p), p
    open(p, "wb").write((json.dumps(trocas, ensure_ascii=False, indent=1) + NL).encode("utf-8"))
    print("%s: %d trocas, %d B" % (nome, len(trocas), os.path.getsize(p)))
