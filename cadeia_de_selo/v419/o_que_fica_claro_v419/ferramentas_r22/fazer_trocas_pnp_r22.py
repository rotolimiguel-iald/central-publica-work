# -*- coding: utf-8 -*-
"""fazer_trocas_pnp_r22.py -- writes the exact replacements that bring into the two P = nP pages of the v419 the modules of 22/12
on the chain in the shadow of the deaths and on the cost and the order of the deaths: one sentence in the item of the v419 in the
arc and one sentence in what the section does not say. Each old text must occur exactly once in the page.
usage: python -I -B -X utf8 fazer_trocas_pnp_r22.py <P_IGUAL_NP pt.md> <P_IGUAL_NP en.md> <pasta de saida>"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
pt_p, en_p, out_d = sys.argv[1:4]

PT = [
    ["ter Nome (`o_otimo_nao_e_o_nome`) [REAL]. Nenhuma destas pedras é termo da fronteira [OPEN].",
     "ter Nome (`o_otimo_nao_e_o_nome`) [REAL]. Na largura três, o custo da máquina das mortes está na ordem das letras: para todo "
     "expoente c há uma cadeia, com Nome e cláusulas de até três lados, que a máquina responde em 400·(L + 1)⁶ passos nas letras "
     "originais e não responde em L^c passos com as letras em ordem invertida (`a_ordem_e_o_custo`, na pedra "
     "OCustoEAOrdemDasMortes, sobre a cota das rodadas da pedra ChainMortesSNaMaquina, `chain_rodada_length_lower`) [REAL]; por "
     "isso nenhum polinômio no comprimento é relógio dela nem nas fórmulas com Nome de até três lados "
     "(`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. Nenhuma destas pedras é termo da fronteira [OPEN]."],
    ["e decidir o limiar é decidir o Nome. Validade no kernel não é creditação.",
     "e decidir o limiar é decidir o Nome; nem que a ordem das letras decida a fronteira: a cota da cadeia é da máquina das mortes, "
     "que mata as letras na ordem da fita, nessa família, e não diz que toda fórmula tenha uma ordem boa, nem como achá-la. "
     "Validade no kernel não é creditação."],
]

EN = [
    ["having a Name (`o_otimo_nao_e_o_nome`) [REAL]. None of these stones is a term of the frontier [OPEN].",
     "having a Name (`o_otimo_nao_e_o_nome`) [REAL]. At width three, the cost of the machine of the deaths is in the order of the "
     "letters: for every exponent c there is a chain, with a Name and clauses of at most three sides, that the machine answers in "
     "400·(L + 1)⁶ steps in its original letters and does not answer in L^c steps with the letters in inverted order "
     "(`a_ordem_e_o_custo`, in the stone OCustoEAOrdemDasMortes, on the bound of the rounds of the stone ChainMortesSNaMaquina, "
     "`chain_rodada_length_lower`) [REAL]; hence no polynomial in the length is a clock of it even on the formulas with a Name of "
     "at most three sides (`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. None of these stones is a term of the frontier "
     "[OPEN]."],
    ["and deciding the threshold is deciding the Name. Validity in the kernel is not creditation.",
     "and deciding the threshold is deciding the Name; nor that the order of the letters decides the frontier: the bound of the "
     "chain is of the machine of the deaths, which kills the letters in the order of the tape, on that family, and it does not say "
     "that every formula has a good order, nor how to find one. Validity in the kernel is not creditation."],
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
for nome, trocas in (("troca_pnp_pt_R22.json", PT), ("troca_pnp_en_R22.json", EN)):
    b = (json.dumps(trocas, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    p = os.path.join(out_d, nome)
    with open(p + ".tmp", "wb") as f:
        f.write(b)
    os.replace(p + ".tmp", p)
    print(nome, len(trocas), "trocas", len(b), "B")
