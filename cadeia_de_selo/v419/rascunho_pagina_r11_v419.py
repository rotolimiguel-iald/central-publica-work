# -*- coding: utf-8 -*-
"""rascunho_pagina_r11_v419.py -- (gerencia c1, 21/12/2026; by hand; molde rascunho_pagina_r10_v419.py) the R11 drafts of the page
O_QUE_FICA_CLARO_v419, from the R10 drafts, for the module APedraDaMaquina with 22 declarations: two theorems renamed (each name
occurs twice per language, counted), two new theorems in the item of section 5, one new reading with its «Ao lado» in section 14 (the
reading that says the sense of the one before it), the sentence of section 1 and one sentence of section 17. Every old text is counted.
The R10 drafts are only read; an existing R11 is never overwritten (temp -> verify -> replace).
usage: python -I -B -X utf8 rascunho_pagina_r11_v419.py [--seco]"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o_que_fica_claro_v419")
SECO = "--seco" in sys.argv

NOMES = [("`o_falso_e_o_identificador`", "`o_falso_e_a_clausula_vazia`"), ("`a_clausula_vazia_se_destaca`", "`o_falso_fica_destacado`")]

TROCAS = {
    "pt": [
        ("mostra também a pedra da máquina: a morte da letra é ao mesmo tempo corte, par e projeção, e a cláusula vazia é a única cláusula "
         "falsa em toda palavra. A seção 6 mostra",
         "mostra também a pedra da máquina: a morte da letra é ao mesmo tempo corte, par e projeção; a cláusula vazia é a única cláusula "
         "falsa em toda palavra; e, posta uma letra, a cláusula vazia fica se e somente se em todo Nome a letra vale o oposto. A seção 6 "
         "mostra"),
        ("total dessa fórmula é exatamente 2ⁿ (`a_sombra_do_gradiente_negativo`) [REAL]. Parede: reler não aumenta a sombra e gasta relógio; o "
         "custo mora na maior sombra, que na casa dos pombos, sem a diagonal, é exponencial no número de buracos (Haken 1985, mais argumento "
         "fora do kernel) [KNOWN]; `AFronteira` segue [OPEN]. Que a máquina seja tripla, que o módulo de leitura seja releitura e que a "
         "cláusula vazia seja a fronteira que testemunha são leituras [INPUT/ONTO] (seção 14).",
         "total dessa fórmula é exatamente 2ⁿ (`a_sombra_do_gradiente_negativo`) [REAL]. Posta a letra i como b (a cláusula de um só "
         "literal, junto da fórmula), a cláusula vazia fica depois das n mortes se e somente se, em todo Nome da fórmula, a letra i vale o "
         "oposto de b (`o_destaque_do_falso_identifica_o_verdadeiro`); na fita, o bit da máquina é falso se e somente se a sombra final é só "
         "a cláusula vazia, e, numa fórmula sobre as m primeiras letras, há Nome se e somente se o verificador aceita a palavra escrita por m "
         "perguntas ao bit da máquina, uma por letra, cada uma sobre a fórmula já fixada com essa letra afirmada "
         "(`o_destaque_do_falso_permite_o_identificador_verdadeiro`) [REAL]. Parede: reler não aumenta a sombra e gasta relógio; o "
         "custo mora na maior sombra, que na casa dos pombos, sem a diagonal, é exponencial no número de buracos (Haken 1985, mais argumento "
         "fora do kernel) [KNOWN]; escrever a palavra são m perguntas ao bit, cada uma uma corrida na fita com o relógio da máquina das "
         "mortes; `AFronteira` segue [OPEN]. Que a "
         "máquina seja tripla, que o módulo de leitura seja releitura e que o destaque do falso permita o identificador verdadeiro são "
         "leituras [INPUT/ONTO] (seção 14)."),
        ("os nomes desses teoremas são a leitura deles; quem fala na leitura é lido como a cláusula vazia.\n\n",
         "os nomes desses teoremas são a leitura deles; a leitura seguinte diz o sentido desta.\n\n"
         "Leitura [INPUT/ONTO]: ele destaca o falso e, portanto, tem-se a identificação do que é verdadeiro; com um apontamento, mas não "
         "que ele seja o falso que habita um conteúdo verdadeiro; é o destaque do falso que permite o identificador verdadeiro.\n\n"
         "Ao lado: `o_destaque_do_falso_identifica_o_verdadeiro`, `o_destaque_do_falso_permite_o_identificador_verdadeiro`; quem destaca o "
         "falso e o apontamento não têm termo neste módulo (`APedraDaMaquina`): o kernel tem as mortes e a sombra final; ler as mortes como "
         "o destaque e o Nome como o identificador verdadeiro é leitura.\n\n"),
        ("nome” dessa leitura tenham termo no módulo `APedraDaMaquina`: são leitura; nem que `a_fronteira_proibitiva` decida "
         "`AFronteira`: ela conta as palavras que uma cláusula proíbe.",
         "nome” dessa leitura tenham termo no módulo `APedraDaMaquina`: são leitura; nem que `a_fronteira_proibitiva` decida "
         "`AFronteira`: ela conta as palavras que uma cláusula proíbe; nem que quem destaca o falso seja o falso; nem que escrever o Nome "
         "pelas perguntas ao bit da máquina seja barato: são m perguntas, cada uma uma corrida na fita, com o relógio da máquina das "
         "mortes."),
    ],
    "en": [
        ("it also shows the stone of the machine: the death of the letter is at once cut, pair and projection, and the empty clause is the "
         "only clause false on every word. Section 6 shows",
         "it also shows the stone of the machine: the death of the letter is at once cut, pair and projection; the empty clause is the only "
         "clause false on every word; and, with a letter posted, the empty clause stays if and only if in every Name the letter has the "
         "opposite value. Section 6 shows"),
        ("shadow is that of the formula that is only the empty clause; the total of that formula is exactly 2ⁿ "
         "(`a_sombra_do_gradiente_negativo`) "
         "[REAL]. Wall: re-reading does not grow the shadow and spends the clock; the cost lives in the largest shadow, which on the "
         "pigeonhole, without the diagonal, is exponential in the number of holes (Haken 1985, plus an argument outside the kernel) [KNOWN]; "
         "`AFronteira` stays [OPEN]. That the machine "
         "is triple, that the reading module is re-reading and that the empty clause is the frontier that testifies are readings [INPUT/ONTO] "
         "(section 14).",
         "shadow is that of the formula that is only the empty clause; the total of that formula is exactly 2ⁿ "
         "(`a_sombra_do_gradiente_negativo`) "
         "[REAL]. With the letter i posted as b (the clause of a single literal, beside the formula), the empty clause stays after the n "
         "deaths if and only if, in every Name of the formula, the letter i has the value opposite to b "
         "(`o_destaque_do_falso_identifica_o_verdadeiro`); on the tape, the bit of the machine is false if and only if the final shadow is "
         "only the empty clause, and, in a formula over the first m letters, there is a Name if and only if the verifier accepts the word "
         "written by m questions to the bit of the machine, one per letter, each on the formula already fixed with that letter affirmed "
         "(`o_destaque_do_falso_permite_o_identificador_verdadeiro`) [REAL]. Wall: re-reading does not grow the shadow and spends the "
         "clock; the cost lives in the largest shadow, which on the pigeonhole, without the diagonal, is exponential in the number of holes "
         "(Haken 1985, plus an argument outside the kernel) [KNOWN]; writing the word takes m questions to the bit, each one a run on the "
         "tape with the clock of the machine of the deaths; `AFronteira` stays [OPEN]. That the machine is triple, that the reading module is re-reading and that the singling out of the "
         "false permits the true identifier are readings [INPUT/ONTO] (section 14)."),
        ("the names of these theorems are their reading; the one who speaks in the reading is read as the empty clause.\n\n",
         "the names of these theorems are their reading; the next reading says the sense of this one.\n\n"
         "Reading [INPUT/ONTO]: he singles out the false and, therefore, one has the identification of what is true; with a pointing, but "
         "not that he is the false that inhabits a true content; it is the singling out of the false that permits the true identifier.\n\n"
         "Beside: `o_destaque_do_falso_identifica_o_verdadeiro`, `o_destaque_do_falso_permite_o_identificador_verdadeiro`; the one who "
         "singles out the false and the pointing have no term in this module (`APedraDaMaquina`): the kernel has the deaths and the final "
         "shadow; reading the deaths as the singling out and the Name as the true identifier is reading.\n\n"),
        ("the clock; nor that the post or “I am not my name” of that reading has a term in the module `APedraDaMaquina`: they are reading; "
         "nor that `a_fronteira_proibitiva` decides `AFronteira`: it counts the words a clause forbids.",
         "the clock; nor that the post or “I am not my name” of that reading has a term in the module `APedraDaMaquina`: they are reading; "
         "nor that `a_fronteira_proibitiva` decides `AFronteira`: it counts the words a clause forbids; nor that the one who singles out "
         "the false is the false; nor that writing the Name by the questions to the bit of the machine is cheap: it takes m questions, each "
         "one a run on the tape, with the clock of the machine of the deaths."),
    ],
}


def main():
    for lang, suf in (("pt", ""), ("en", "_en")):
        src = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R10%s.md" % suf)
        dst = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R11%s.md" % suf)
        assert SECO or not os.path.exists(dst), ("R11 already exists; not overwritten", dst)
        b = open(src, "rb").read()
        assert b"\r" not in b
        t = b.decode("utf-8")
        for de, para in TROCAS[lang]:
            c = t.count(de)
            assert c == 1, ("old text must occur once", lang, de[:70], c)
            t = t.replace(de, para)
        for de, para in NOMES:
            c = t.count(de)
            assert c == 2 and para not in t, ("a renamed theorem must occur twice", lang, de, c)
            t = t.replace(de, para)
        for morto in ("o_falso_e_o_identificador", "a_clausula_vazia_se_destaca", "quem fala na leitura", "who speaks in the reading",
                      "fronteira que testemunha", "frontier that testifies"):
            assert morto not in t, (lang, morto)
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
