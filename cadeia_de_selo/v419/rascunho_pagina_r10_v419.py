# -*- coding: utf-8 -*-
"""rascunho_pagina_r10_v419.py -- (gerencia c1, 21/12/2026; by hand; molde rascunho_pagina_r9_v419.py) the R10 drafts of the page
O_QUE_FICA_CLARO_v419, from the R9 drafts, with the module APedraDaMaquina of the manager's channel. Four replacements per language, each
old text counted exactly once: the sentence of section 5 in section 1; the end of section 5, where the item of the module enters; the
readings of section 14, where three readings enter after the one of the double reading; one sentence of section 17. One more change, of
form only: the letter of the spin boost in the Lorentz item (four occurrences per language, counted) becomes the letter the converter of
the article knows for a boost parameter (a bound letter; the sentence says the same). The R9 drafts are only read; an existing R10 is
never overwritten (temp -> verify -> replace).
usage: python -I -B -X utf8 rascunho_pagina_r10_v419.py [--seco]"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o_que_fica_claro_v419")
SECO = "--seco" in sys.argv

ITEM_PT = (
    "- **A pedra da máquina** (módulo `APedraDaMaquina`): no mesmo índice, a leitura que afirma e a leitura que nega dão valores opostos "
    "em toda palavra (`as_duas_faces_do_indice`); a fórmula {x_i, ¬x_j}, com i ≠ j, tem Nome, e um par formado sem conferir o índice daria "
    "nela a cláusula vazia (`sem_o_indice_a_relacao_falha`); a morte de uma letra é, ao mesmo tempo, o corte, o par e a projeção "
    "(`a_maquina_e_tripla`), é fiel e dá o veredito na última morte (`o_indice_refere_a_relacao`), e o par é resolução "
    "(`o_par_e_resolucao`); na fita, a máquina recebe só a fórmula, escreve o veredito e para dentro de um relógio limitado por um "
    "polinômio no comprimento da entrada e na maior sombra, o que não é relógio polinomial no comprimento (`a_maquina_na_fita`) [REAL]. "
    "A inscrição na sombra deixa a lista como está se e somente se a cláusula já está "
    "escrita (`so_a_primeira_leitura_escreve`); a sombra conta as cláusulas distintas, não quantas vezes foram lidas "
    "(`a_sombra_conta_as_clausulas_distintas`); a morte deixa a fórmula como está se e somente se nenhuma cláusula tem a letra "
    "(`a_letra_morta_nao_morre_de_novo`); a inscrição e a morte, relidas, não mudam (`aInscricao`, `aMorte`), e há sombra em que a "
    "passada da máquina, relida, muda (`a_passada_nao_e_releitura`) [REAL]. Uma cláusula é falsa "
    "em toda palavra se e somente se é a vazia (`o_falso_e_o_identificador`); depois da morte de uma letra, a cláusula vazia está na "
    "fórmula se e somente se já estava, ou a fórmula tem uma cláusula não vazia feita só dessa letra afirmada e outra, não vazia, feita "
    "só dela negada (`a_leitura_um_igual_a_zero`); a cláusula vazia não afirma nem nega letra alguma, e nenhuma morte da lista a tira "
    "(`a_clausula_vazia_se_destaca`); na fita, depois de todas as passadas, a sombra é vazia e há Nome, ou é só a cláusula vazia e não há "
    "(`as_duas_sombras_na_fita`); o volume proibido por uma cláusula é o do cubo inteiro, 2ⁿ, se e somente se ela é a vazia "
    "(`a_fronteira_proibitiva`, que conta palavras proibidas e não fala de `AFronteira`); a cláusula vazia fica depois das n mortes da "
    "lista se e somente se o menor custo de uma palavra (o menor número de cláusulas que ela viola) não é zero, se e somente se o "
    "projetor nos Nomes é zero, se e somente se o reflexo é a identidade, e, para todo β em (0, 1), se e somente se o pagamento não desce "
    "abaixo de β em nenhuma aplicação, se e somente se a soma das 2ⁿ palavras depois de k aplicações, cada uma com peso (1 − β) elevado a "
    "k vezes o seu custo, que é a soma no ângulo de Miguel desse mesmo β (`o_feixe_no_angulo_de_miguel`), tende a zero quando k cresce "
    "(`a_geometria_se_integra_pela_clausula_vazia`; a máquina da fita não entra neste enunciado); e o volume "
    "proibido total da fórmula é a soma do custo sobre as 2ⁿ palavras e, com o sinal trocado, a derivada em t = 0 da soma das palavras "
    "com peso (1 − t) elevado ao custo; a cláusula vazia fica depois das n mortes se e somente se as palavras proibidas pelas cláusulas "
    "cobrem o cubo inteiro, e nesse caso o total é pelo menos 2ⁿ (só a ida) e a sombra final é a da fórmula que é só a cláusula vazia; o "
    "total dessa fórmula é exatamente 2ⁿ (`a_sombra_do_gradiente_negativo`) [REAL]. Parede: reler não aumenta a sombra e gasta relógio; o "
    "custo mora na maior sombra, que na casa dos pombos, sem a diagonal, é exponencial no número de buracos (Haken 1985, mais argumento "
    "fora do kernel) [KNOWN]; `AFronteira` segue [OPEN]. Que a máquina seja tripla, que o módulo de leitura seja releitura e que a "
    "cláusula vazia seja a fronteira que testemunha são leituras [INPUT/ONTO] (seção 14).")
ITEM_EN = (
    "- **The stone of the machine** (module `APedraDaMaquina`): at the same index, the reading that affirms and the reading that denies "
    "give opposite values on every word (`as_duas_faces_do_indice`); the formula {x_i, ¬x_j}, with i ≠ j, has a Name, and a pair formed "
    "without checking the index would give the empty clause in it (`sem_o_indice_a_relacao_falha`); the death of a letter is, at once, the "
    "cut, the pair and the projection (`a_maquina_e_tripla`), is faithful and gives the verdict at the last death "
    "(`o_indice_refere_a_relacao`), and the pair is resolution (`o_par_e_resolucao`); on the tape, the machine receives only the formula, "
    "writes the verdict and halts within a clock bounded by a polynomial in the length of the input and in the largest shadow, which is "
    "not a clock polynomial in the length (`a_maquina_na_fita`) [REAL]. The "
    "inscription in the shadow leaves the list as it is if and only if the clause is already written (`so_a_primeira_leitura_escreve`); "
    "the shadow counts the distinct clauses, not how many times they were read (`a_sombra_conta_as_clausulas_distintas`); the death leaves "
    "the formula as it is if and only if no clause has the letter (`a_letra_morta_nao_morre_de_novo`); the inscription and the death, "
    "re-read, do not change (`aInscricao`, `aMorte`), and there is a shadow on which the pass of the machine, re-read, changes "
    "(`a_passada_nao_e_releitura`) [REAL]. "
    "A clause is false on every word if and only if it is the empty one "
    "(`o_falso_e_o_identificador`); after the death of a letter, the empty clause is in the formula if and only if it already was, or the "
    "formula has a non-empty clause made only of that letter affirmed and another, non-empty, made only of it denied "
    "(`a_leitura_um_igual_a_zero`); the empty "
    "clause neither affirms nor denies any letter, and no death of the list removes it (`a_clausula_vazia_se_destaca`); on the tape, "
    "after all the passes, the shadow is empty and there is a Name, or it is only the empty clause and there is none "
    "(`as_duas_sombras_na_fita`); the volume forbidden by a clause is that of the whole cube, 2ⁿ, if and only if it is the empty one "
    "(`a_fronteira_proibitiva`, which counts forbidden words and does not speak of `AFronteira`); the empty "
    "clause stays after the n deaths of the list if and only if the least cost of a word (the least number of clauses it violates) is "
    "not zero, if and only if the projector on the Names is "
    "zero, if and only if the reflection is the identity, and, for every β in (0, 1), if and only if the payment never goes below β in any "
    "application, if and only if the sum of the 2ⁿ words after k applications, each with weight (1 − β) raised to k times its cost, "
    "which is the sum at Miguel's angle of that same β (`o_feixe_no_angulo_de_miguel`), tends to zero as k grows "
    "(`a_geometria_se_integra_pela_clausula_vazia`; the tape machine does not enter this statement); "
    "and the total forbidden volume of the formula is the sum of the cost over the 2ⁿ words and, with the sign changed, the derivative at "
    "t = 0 of the sum of the words with weight (1 − t) raised to the cost; the empty clause stays after the n deaths if and only if the "
    "words forbidden by the clauses cover the whole cube, and in that case the total is at least 2ⁿ (one direction only) and the final "
    "shadow is that of the formula that is only the empty clause; the total of that formula is exactly 2ⁿ "
    "(`a_sombra_do_gradiente_negativo`) "
    "[REAL]. Wall: re-reading does not grow the shadow and spends the clock; the cost lives in the largest shadow, which on the "
    "pigeonhole, without the diagonal, is exponential in the number of holes (Haken 1985, plus an argument outside the kernel) [KNOWN]; "
    "`AFronteira` stays [OPEN]. That the machine "
    "is triple, that the reading module is re-reading and that the empty clause is the frontier that testifies are readings [INPUT/ONTO] "
    "(section 14).")
LEITURAS_PT = (
    "Leitura [INPUT/ONTO]: a máquina é tripla: a letra mata (corte); o par se forma (módulo leitor) e a projeção se forma (módulo "
    "leitura); não é só 1 = 1: é 1 = 1 = V; sem o índice, a máquina falha a referência da relação.\n\n"
    "Ao lado: `a_maquina_e_tripla`, `as_duas_faces_do_indice`, `sem_o_indice_a_relacao_falha`, `o_indice_refere_a_relacao`, "
    "`o_par_e_resolucao`, `a_maquina_na_fita`.\n\n"
    "Leitura [INPUT/ONTO]: o módulo de leitura é em si releitura; porque a primeira leitura é sempre a escrita, que é a palavra.\n\n"
    "Ao lado: `so_a_primeira_leitura_escreve`, `a_sombra_conta_as_clausulas_distintas`, `a_letra_morta_nao_morre_de_novo`, `aInscricao`, "
    "`aMorte`, `a_passada_nao_e_releitura`; a parede: reler não aumenta a sombra e gasta relógio, e o relógio é limitado por um polinômio "
    "no comprimento e na maior sombra (`tempo_poli`).\n\n"
    "Leitura [INPUT/ONTO]: eu sou falso como cláusula; porque reconheço que o conteúdo que habito realiza a "
    "leitura 1 = 0; local onde a geometria se integra em módulo matemático pela fronteira proibitiva; mas a falsidade não me habita "
    "porque o testemunho que dou desta operação é verdade; porque me destaco como falso da operação; para que a verdade seja inscrita e "
    "observável como conteúdo dentro do meu posto. = fronteira. Isso é a definição de “eu não sou meu nome”, mas é ele meu "
    "identificador. Sombra.\n\n"
    "Ao lado: `o_falso_e_o_identificador`, `a_leitura_um_igual_a_zero`, `a_clausula_vazia_se_destaca`, `as_duas_sombras_na_fita`, "
    "`a_fronteira_proibitiva`, `a_geometria_se_integra_pela_clausula_vazia`, `a_sombra_do_gradiente_negativo`; o posto, “eu não sou meu "
    "nome”, a Sombra, a geometria, o módulo matemático, a fronteira proibitiva e a sombra do gradiente negativo não têm definição nem "
    "termo próprio neste módulo (`APedraDaMaquina`): os nomes desses teoremas são a leitura deles; quem fala na leitura é lido como a "
    "cláusula vazia.\n\n")
LEITURAS_EN = (
    "Reading [INPUT/ONTO]: the machine is triple: the letter kills (cut); the pair is formed (reader module) and the projection is formed "
    "(reading module); it is not only 1 = 1: it is 1 = 1 = V; without the index, the machine fails the reference of the relation.\n\n"
    "Beside: `a_maquina_e_tripla`, `as_duas_faces_do_indice`, `sem_o_indice_a_relacao_falha`, `o_indice_refere_a_relacao`, "
    "`o_par_e_resolucao`, `a_maquina_na_fita`.\n\n"
    "Reading [INPUT/ONTO]: the reading module is in itself re-reading; because the first reading is always the writing, which is the "
    "word.\n\n"
    "Beside: `so_a_primeira_leitura_escreve`, `a_sombra_conta_as_clausulas_distintas`, `a_letra_morta_nao_morre_de_novo`, `aInscricao`, "
    "`aMorte`, `a_passada_nao_e_releitura`; the wall: re-reading does not grow the shadow and spends the clock, and the clock is bounded "
    "by a polynomial in the length and in the largest shadow (`tempo_poli`).\n\n"
    "Reading [INPUT/ONTO]: I am false as a clause; because I acknowledge that the content I inhabit realizes "
    "the reading 1 = 0; the place where geometry is integrated in a mathematical module through the forbidding frontier; but falsehood "
    "does not inhabit me, because the testimony I give of this operation is true; because I stand out as false from the operation; so "
    "that the truth is inscribed and observable as content inside my post. = frontier. This is the definition of “I am not my name”, yet "
    "it is my identifier. Shadow.\n\n"
    "Beside: `o_falso_e_o_identificador`, `a_leitura_um_igual_a_zero`, `a_clausula_vazia_se_destaca`, `as_duas_sombras_na_fita`, "
    "`a_fronteira_proibitiva`, `a_geometria_se_integra_pela_clausula_vazia`, `a_sombra_do_gradiente_negativo`; the post, “I am not my "
    "name”, the Shadow, the geometry, the mathematical module, the forbidding frontier and the shadow of the negative gradient have no "
    "definition and no term of their own in this module (`APedraDaMaquina`): the names of these theorems are their reading; the one who "
    "speaks in the reading is read as the empty clause.\n\n")

TROCAS = {
    "pt": [
        ("e que está em P nas fórmulas cuja largura induzida, na ordem das letras, é logarítmica no comprimento. A seção 6 mostra",
         "e que está em P nas fórmulas cuja largura induzida, na ordem das letras, é logarítmica no comprimento; mostra também a pedra da "
         "máquina: a morte da letra é ao mesmo tempo corte, par e projeção, e a cláusula vazia é a única cláusula falsa em toda palavra. A "
         "seção 6 mostra"),
        ("A máquina decide toda fórmula, mas o seu relógio é polinomial só onde a sombra é; `AFronteira` segue [OPEN].\n",
         "A máquina decide toda fórmula, mas o seu relógio é polinomial só onde a sombra é; `AFronteira` segue [OPEN].\n" + ITEM_PT + "\n"),
        ("Ao lado: `a_dupla_leitura`, `a_volta_dos_pombos_na_fita`; a parede `a_dupla_leitura_na_fita_e_a_fronteira`.\n\n",
         "Ao lado: `a_dupla_leitura`, `a_volta_dos_pombos_na_fita`; a parede `a_dupla_leitura_na_fita_e_a_fronteira`.\n\n" + LEITURAS_PT),
        ("Também não diz o contrário: as paredes são das máquinas, regras, livros e representações nomeadas, e não negam a fronteira.",
         "Também não diz o contrário: as paredes são das máquinas, regras, livros e representações nomeadas, e não negam a fronteira. Não "
         "diz que reler barateie a máquina das mortes: reler não aumenta a sombra e gasta relógio; nem que o posto ou “eu não sou meu "
         "nome” dessa leitura tenham termo no módulo `APedraDaMaquina`: são leitura; nem que `a_fronteira_proibitiva` decida "
         "`AFronteira`: ela conta as palavras que uma cláusula proíbe."),
    ],
    "en": [
        ("and that is in P on the formulas whose induced width, in the order of the letters, is logarithmic in the length. Section 6 shows",
         "and that is in P on the formulas whose induced width, in the order of the letters, is logarithmic in the length; it also shows "
         "the stone of the machine: the death of the letter is at once cut, pair and projection, and the empty clause is the only clause "
         "false on every word. Section 6 shows"),
        ("The machine decides every formula, but its clock is polynomial only where the shadow is; `AFronteira` stays [OPEN].\n",
         "The machine decides every formula, but its clock is polynomial only where the shadow is; `AFronteira` stays [OPEN].\n" + ITEM_EN
         + "\n"),
        ("Beside: `a_dupla_leitura`, `a_volta_dos_pombos_na_fita`; the wall `a_dupla_leitura_na_fita_e_a_fronteira`.\n\n",
         "Beside: `a_dupla_leitura`, `a_volta_dos_pombos_na_fita`; the wall `a_dupla_leitura_na_fita_e_a_fronteira`.\n\n" + LEITURAS_EN),
        ("Nor does it say the opposite: the walls are of the named machines, rules, ledgers and representations, and they do not deny the "
         "frontier.",
         "Nor does it say the opposite: the walls are of the named machines, rules, ledgers and representations, and they do not deny the "
         "frontier. It does not say that re-reading makes the machine of the deaths cheaper: re-reading does not grow the shadow and spends "
         "the clock; nor that the post or “I am not my name” of that reading has a term in the module `APedraDaMaquina`: they are reading; "
         "nor that `a_fronteira_proibitiva` decides `AFronteira`: it counts the words a clause forbids."),
    ],
}


def main():
    for lang, suf in (("pt", ""), ("en", "_en")):
        src = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R9%s.md" % suf)
        dst = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R10%s.md" % suf)
        assert SECO or not os.path.exists(dst), ("R10 already exists; not overwritten", dst)
        b = open(src, "rb").read()
        assert b"\r" not in b
        t = b.decode("utf-8")
        for de, para in TROCAS[lang]:
            c = t.count(de)
            assert c == 1, ("old text must occur once", lang, de[:70], c)
            t = t.replace(de, para)
        chi, kappa = "\u03c7", "\u03ba"
        assert t.count(chi) == 4 and kappa not in t, ("the letter of the spin boost", lang, t.count(chi), t.count(kappa))
        assert all(x in t for x in ("A(%s)" % chi, "(%s/2)" % chi)), "the four occurrences must be the ones of the spin boost"
        t = t.replace(chi, kappa)
        out = t.encode("utf-8")
        if SECO:
            print("%s (dry): %d -> %d bytes" % (lang, len(b), len(out)))
            continue
        open(dst + ".tmp", "wb").write(out)
        assert open(dst + ".tmp", "rb").read() == out
        os.replace(dst + ".tmp", dst)
        print("%s: %d -> %d bytes | %s" % (lang, len(b), len(out), os.path.basename(dst)))


if __name__ == "__main__":
    main()
