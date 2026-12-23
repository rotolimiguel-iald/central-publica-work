# -*- coding: utf-8 -*-
"""rascunho_pagina_r12_v419.py -- (gerencia c1, 21/12/2026; by hand; molde rascunho_pagina_r11_v419.py) the R12 drafts of the page
O_QUE_FICA_CLARO_v419, from the R11 drafts: four wording corrections that an independent reading of R11 returned, each old text
counted once per language. (1) the sentence of section 1 says the posted value, «after the n deaths» and of what the letter is the
opposite; (2) in the item of the stone of the machine, the death does not remove the empty clause IF it is in the formula (the term is
conditional); (3) in the same item, the clause about the clock says what the kernel gives (no bound polynomial in the length alone)
instead of a sentence that could be read as a lower bound; (4) one more «não diz» in section 17: in a formula without a Name the
singling out identifies no value. The R11 drafts are only read; an existing R12 is never overwritten (temp -> verify -> replace).
usage: python -I -B -X utf8 rascunho_pagina_r12_v419.py [--seco]"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o_que_fica_claro_v419")
SECO = "--seco" in sys.argv

TROCAS = {
    "pt": [
        ("e, posta uma letra, a cláusula vazia fica se e somente se em todo Nome a letra vale o oposto. A seção 6 mostra",
         "e, posta a letra i como b, a cláusula vazia fica depois das n mortes se e somente se, em todo Nome da fórmula, a letra i vale "
         "o oposto de b. A seção 6 mostra"),
        ("a cláusula vazia não afirma nem nega letra alguma, e nenhuma morte da lista a tira (`o_falso_fica_destacado`)",
         "a cláusula vazia não afirma nem nega letra alguma, e, se está na fórmula, nenhuma morte da lista a tira "
         "(`o_falso_fica_destacado`)"),
        ("para dentro de um relógio limitado por um polinômio no comprimento da entrada e na maior sombra, o que não é relógio polinomial "
         "no comprimento (`a_maquina_na_fita`) [REAL]",
         "para dentro de um relógio limitado por um polinômio no comprimento da entrada e na maior sombra; cota polinomial só no "
         "comprimento o kernel não dá (`a_maquina_na_fita`) [REAL]"),
        ("pelas perguntas ao bit da máquina seja barato: são m perguntas, cada uma uma corrida na fita, com o relógio da máquina das "
         "mortes.",
         "pelas perguntas ao bit da máquina seja barato: são m perguntas, cada uma uma corrida na fita, com o relógio da máquina das "
         "mortes; nem que o destaque do falso identifique valor algum numa fórmula sem Nome: a condição vale então nas duas faces de toda "
         "letra."),
    ],
    "en": [
        ("and, with a letter posted, the empty clause stays if and only if in every Name the letter has the opposite value. Section 6 shows",
         "and, with the letter i posted as b, the empty clause stays after the n deaths if and only if, in every Name of the formula, the "
         "letter i has the value opposite to b. Section 6 shows"),
        ("the empty clause neither affirms nor denies any letter, and no death of the list removes it (`o_falso_fica_destacado`)",
         "the empty clause neither affirms nor denies any letter, and, if it is in the formula, no death of the list removes it "
         "(`o_falso_fica_destacado`)"),
        ("halts within a clock bounded by a polynomial in the length of the input and in the largest shadow, which is not a clock "
         "polynomial in the length (`a_maquina_na_fita`) [REAL]",
         "halts within a clock bounded by a polynomial in the length of the input and in the largest shadow; a bound polynomial in the "
         "length alone the kernel does not give (`a_maquina_na_fita`) [REAL]"),
        ("nor that writing the Name by the questions to the bit of the machine is cheap: it takes m questions, each one a run on the tape, "
         "with the clock of the machine of the deaths.",
         "nor that writing the Name by the questions to the bit of the machine is cheap: it takes m questions, each one a run on the tape, "
         "with the clock of the machine of the deaths; nor that the singling out of the false identifies any value in a formula without a "
         "Name: the condition then holds on both faces of every letter."),
    ],
}


def main():
    for lang, suf in (("pt", ""), ("en", "_en")):
        src = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R11%s.md" % suf)
        dst = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R12%s.md" % suf)
        assert SECO or not os.path.exists(dst), ("R12 already exists; not overwritten", dst)
        b = open(src, "rb").read()
        assert b"\r" not in b
        t = b.decode("utf-8")
        for de, para in TROCAS[lang]:
            c = t.count(de)
            assert c == 1, ("old text must occur once", lang, de[:70], c)
            t = t.replace(de, para)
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
