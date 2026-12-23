# -*- coding: utf-8 -*-
"""One-off (22/12, 00h35): makes the wording of the wall of whoever stores exact in the scripts of the manager, before their
outputs are used: the kernel theorem gives, for each inhabitant, SOME number of pigeons; the short phrasings said it without
the quantifier. Edits the three scratch scripts in place (byte backup beside each), by exact one-occurrence replacements.
usage: python -I -B -X utf8 corrige_textos_22dez_0035.py"""
import datetime
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
TS = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
TROCAS = {
    "fazer_R20.py": [
        ("máquina de fita, e só diz que quem habita a fronteira não tem essa lista escrita por inteiro na fita: não diz que tal \"\n"
         "    \"máquina exista, nem como se decide sem guardar. Também não diz o contrário\"))",
         "máquina de fita, e só diz que quem habita a fronteira não tem, em algum número de pombos, essa lista escrita por inteiro \"\n"
         "    \"na fita: não diz que tal máquina exista, nem como se decide sem guardar. Também não diz o contrário\"))"),
        ("for every tape machine, and says only that whoever inhabits the frontier does not have that list written in full on the \"\n"
         "    \"tape: it does not say that such a machine exists, nor how one decides without storing. Nor does it say the opposite\"))",
         "for every tape machine, and says only that whoever inhabits the frontier does not have, for some number of pigeons, that \"\n"
         "    \"list written in full on the tape: it does not say that such a machine exists, nor how one decides without storing. Nor \"\n"
         "    \"does it say the opposite\"))"),
    ],
    "fazer_proposta_readme_R9.py": [
        ("whoever inhabits `AFronteira` never has on its tape, \"\n"
         "    \"written in full, the list of the pigeons (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; this does not say how to \"\n"
         "    \"decide without storing.\"",
         "for whoever inhabits `AFronteira` there is a number of pigeons on \"\n"
         "    \"which it never has on its tape, written in full, the list of the pigeons \"\n"
         "    \"(`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; this does not say how to decide without storing.\""),
        ("quem habita `AFronteira` nunca tem na fita, escrita por \"\n"
         "    \"inteiro, a lista dos pombos (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; isso não diz como decidir sem guardar.\"",
         "para quem habita `AFronteira` há um número de pombos em \"\n"
         "    \"que nunca tem na fita, escrita por inteiro, a lista dos pombos (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; \"\n"
         "    \"isso não diz como decidir sem guardar.\""),
    ],
}
for nome, trocas in TROCAS.items():
    p = os.path.join(AQUI, nome)
    b = open(p, "rb").read()
    t = b.decode("utf-8")
    for velho, novo in trocas:
        assert t.count(velho) == 1, (nome, t.count(velho), velho[:60])
        t = t.replace(velho, novo)
    with open(p + ".bak_" + TS, "wb") as f:
        f.write(b)
    nb = t.encode("utf-8")
    with open(p + ".tmp", "wb") as f:
        f.write(nb)
    assert os.path.getsize(p + ".tmp") == len(nb)
    os.replace(p + ".tmp", p)
    print(nome, "|", len(trocas), "trocas |", len(b), "->", len(nb), "B")
