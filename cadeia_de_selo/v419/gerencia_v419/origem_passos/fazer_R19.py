# -*- coding: utf-8 -*-
"""Makes draft R19 of the page (PT and EN) from R18, by exact one-occurrence replacements, for the module that entered:
`PombosNaFita418.OsPassosDaMaquinaDasMortes` (the wall of the machine of the deaths taken from the lists to the steps of the tape
machine: a kernel theorem for this machine, in its order of the letters).
 R1  section 1: the summary of section 6;
 R2  section 5, machine of the deaths: the limit, with the clock between a third of the largest shadow and the upper bound;
 R3  section 5, machine stone: the wall, with the steps;
 R4  section 6, wall item: the limit sentence, and the new item of the steps right after it;
 R5  section 16: the largest shadow of the machine of the deaths, with the steps as theorem;
 R6  section 17: what the text does not say about the wall (two places).
R18 is not touched. Writes by temporary file; refuses to overwrite.

usage: python -I -B -X utf8 fazer_R19.py
"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\o_que_fica_claro_v419"


def troca(texto, velho, novo, onde):
    n = texto.count(velho)
    if n != 1:
        print("RECUSA em", onde, ": esperava 1 ocorrencia, achei", n)
        sys.exit(1)
    return texto.replace(velho, novo)


def grava(p, t):
    b = t.encode("utf-8")
    assert b"\r" not in b
    assert not os.path.exists(p), "o R19 ja' existe: nao sobrescrevo"
    tmp = p + ".tmp"
    with open(tmp, "wb") as f:
        f.write(b)
    assert os.path.getsize(tmp) == len(b)
    os.replace(tmp, p)
    return len(b), hashlib.sha256(b).hexdigest()[:16]


# ================================================================== PT
PT = []

PT.append(("R1",
    "a lista da máquina das mortes depois das n primeiras mortes tem ao menos n^n vetores: nenhuma potência do comprimento da "
    "entrada cota essas listas. A seção 7",
    "a lista da máquina das mortes depois das n primeiras mortes tem ao menos n^n vetores: nenhuma potência do comprimento da "
    "entrada cota essas listas; mostra ainda que o relógio da máquina das mortes, em passos de fita, é ao menos um terço da sua "
    "maior sombra, de modo que nenhum polinômio no comprimento é relógio dela em toda fórmula: a máquina das mortes, na ordem das "
    "letras dela, não habita a fronteira. A seção 7"))

PT.append(("R2",
    "A máquina decide toda fórmula, mas o seu relógio é polinomial só onde a sombra é; `AFronteira` segue [OPEN].",
    "A máquina decide toda fórmula, e o seu relógio fica entre um terço da maior sombra e 400·(L + 1)³·(M + 1)³ passos "
    "(`o_relogio_e_a_maior_sombra`, seção 6): é polinomial no comprimento só onde a maior sombra é; não há polinômio no comprimento "
    "que seja relógio dela em toda fórmula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`, seção 6) [REAL]; `AFronteira` segue "
    "[OPEN]."))

PT.append(("R3",
    "o custo mora na maior sombra, que na casa dos pombos verdadeira, sem a diagonal, nenhuma potência do comprimento cota "
    "(`a_maior_rodada_nao_e_polinomial`, seção 6) [REAL], e que em qualquer ordem das letras",
    "o custo mora na maior sombra, da qual o relógio é ao menos um terço (`a_maior_sombra_cota_os_passos`, seção 6) e que na casa "
    "dos pombos verdadeira, sem a diagonal, nenhuma potência do comprimento cota (`a_maior_rodada_nao_e_polinomial`, seção 6) "
    "[REAL], e que em qualquer ordem das letras"))

PT.append(("R4",
    "o teorema mede as listas, não os passos, e não diz nada de outra máquina; a cota de Haken (1985) para a resolução em geral é "
    "[KNOWN] e não está tipada no kernel; `AFronteira` segue [OPEN].\n",
    "este módulo mede as listas, e os passos estão no item seguinte; não diz nada de outra máquina; a cota de Haken (1985) para a "
    "resolução em geral é [KNOWN] e não está tipada no kernel; `AFronteira` segue [OPEN].\n"
    "- **Os passos da máquina das mortes** (módulo `PombosNaFita418.OsPassosDaMaquinaDasMortes`): num passo da máquina `mortesTM`, "
    "cada pilha cresce no máximo três células (`o_comando_empilha`, `o_programa_empilha_ate_tres`, `um_passo_cresce_ate_tres`), e "
    "em t passos, no máximo 3·t (`os_passos_empilham`); para toda fórmula e todo b até o comprimento L da entrada, a corrida passa "
    "pela configuração em que a pilha S guarda a lista depois de b rodadas (`a_rodada_e_alcancada`); por isso, se a máquina escreve "
    "a saída em n passos, essa lista tem no máximo 3·n vetores (`a_rodada_cota_os_passos`), e a maior sombra M é no máximo 3·n "
    "(`a_maior_sombra_cota_os_passos`); com a cota de cima, o relógio da máquina fica entre M/3 e 400·(L + 1)³·(M + 1)³ passos "
    "(`o_relogio_e_a_maior_sombra`); na casa dos pombos verdadeira, sem a diagonal, com b + 1 pombos e b buracos, se a máquina "
    "escreve a saída em n passos, então b^b ≤ 3·n (`os_passos_dos_pombos`); para todo expoente c há b em que a máquina não escreve "
    "a saída em L^c passos (`os_passos_passam_de_toda_potencia`); nenhum polinômio no comprimento é relógio da máquina das mortes: "
    "não há polinômio p tal que, em toda fórmula, ela escreva alguma saída em p(L) passos "
    "(`nenhum_polinomio_e_relogio_da_maquina_das_mortes`); e nenhum habitante do tipo de `AFronteira` é a máquina das mortes com os "
    "alfabetos da identidade (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL]. Limite: é a parede desta máquina, nesta "
    "ordem das letras; não diz nada de outra máquina, e matar as letras noutra ordem ou dar nomes novos antes de matar é outra "
    "máquina; a cota de Haken (1985) para a resolução em geral é [KNOWN] e não está tipada no kernel; `AFronteira` segue [OPEN].\n"))

PT.append(("R5",
    "Que a corrida gaste ao menos tantos passos quantos vetores escreve é argumento, fora do kernel: o teorema mede as listas, não "
    "os passos.",
    "O relógio da máquina é ao menos um terço da maior sombra (`a_maior_sombra_cota_os_passos`), e nenhum polinômio no comprimento "
    "é relógio desta máquina em toda fórmula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]: a máquina das mortes, na "
    "ordem das letras dela, não habita `AFronteira` (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], o que não diz nada "
    "de outra máquina."))

PT.append(("R6a",
    "nenhuma potência do comprimento cota a maior sombra dela (`a_maior_rodada_nao_e_polinomial`) [REAL];",
    "nenhuma potência do comprimento cota a maior sombra dela (`a_maior_rodada_nao_e_polinomial`), de modo que nenhum polinômio no "
    "comprimento é relógio dela (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL];"))

PT.append(("R6b",
    "a parede da máquina das mortes mede as listas desta máquina, na ordem das letras dela, numa família, e não é cota inferior de "
    "passos nem vale para outra máquina.",
    "a parede da máquina das mortes é desta máquina, na ordem das letras dela, numa família: cota as listas e, por elas, os passos "
    "dela (`os_passos_dos_pombos`), e não vale para outra máquina."))

# ================================================================== EN
EN = []

EN.append(("R1",
    "the list of the machine of the deaths after the first n deaths has at least n^n vectors: no power of the length of the input "
    "bounds those lists. Section 7",
    "the list of the machine of the deaths after the first n deaths has at least n^n vectors: no power of the length of the input "
    "bounds those lists; it also shows that the clock of the machine of the deaths, in tape steps, is at least a third of its "
    "largest shadow, so that no polynomial in the length is a clock of it on every formula: the machine of the deaths, in its order "
    "of the letters, does not inhabit the frontier. Section 7"))

EN.append(("R2",
    "The machine decides every formula, but its clock is polynomial only where the shadow is; `AFronteira` stays [OPEN].",
    "The machine decides every formula, and its clock lies between a third of the largest shadow and 400·(L + 1)³·(M + 1)³ steps "
    "(`o_relogio_e_a_maior_sombra`, section 6): it is polynomial in the length only where the largest shadow is; there is no "
    "polynomial in the length that is a clock of it on every formula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`, section "
    "6) [REAL]; `AFronteira` stays [OPEN]."))

EN.append(("R3",
    "the cost lives in the largest shadow, which on the true pigeonhole, without the diagonal, no power of the length bounds "
    "(`a_maior_rodada_nao_e_polinomial`, section 6) [REAL], and which in any order of the letters",
    "the cost lives in the largest shadow, of which the clock is at least a third (`a_maior_sombra_cota_os_passos`, section 6) and "
    "which on the true pigeonhole, without the diagonal, no power of the length bounds (`a_maior_rodada_nao_e_polinomial`, section "
    "6) [REAL], and which in any order of the letters"))

EN.append(("R4",
    "the theorem measures the lists, not the steps, and says nothing of another machine; Haken's bound (1985) for resolution in "
    "general is [KNOWN] and is not typed in the kernel; `AFronteira` stays [OPEN].\n",
    "this module measures the lists, and the steps are in the next item; it says nothing of another machine; Haken's bound (1985) "
    "for resolution in general is [KNOWN] and is not typed in the kernel; `AFronteira` stays [OPEN].\n"
    "- **The steps of the machine of the deaths** (module `PombosNaFita418.OsPassosDaMaquinaDasMortes`): in one step of the machine "
    "`mortesTM`, each stack grows by at most three cells (`o_comando_empilha`, `o_programa_empilha_ate_tres`, "
    "`um_passo_cresce_ate_tres`), and in t steps, by at most 3·t (`os_passos_empilham`); for every formula and every b up to the "
    "length L of the input, the run passes through the configuration in which the stack S holds the list after b rounds "
    "(`a_rodada_e_alcancada`); hence, if the machine writes the output in n steps, that list has at most 3·n vectors "
    "(`a_rodada_cota_os_passos`), and the largest shadow M is at most 3·n (`a_maior_sombra_cota_os_passos`); with the upper bound, "
    "the clock of the machine lies between M/3 and 400·(L + 1)³·(M + 1)³ steps (`o_relogio_e_a_maior_sombra`); on the true "
    "pigeonhole, without the diagonal, with b + 1 pigeons and b holes, if the machine writes the output in n steps, then b^b ≤ 3·n "
    "(`os_passos_dos_pombos`); for every exponent c there is b on which the machine does not write the output in L^c steps "
    "(`os_passos_passam_de_toda_potencia`); no polynomial in the length is a clock of the machine of the deaths: there is no "
    "polynomial p such that, on every formula, it writes some output in p(L) steps "
    "(`nenhum_polinomio_e_relogio_da_maquina_das_mortes`); and no inhabitant of the type of `AFronteira` is the machine of the "
    "deaths with the identity alphabets (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL]. Limit: it is the wall of this "
    "machine, in this order of the letters; it says nothing of another machine, and killing the letters in another order or giving "
    "new names before killing is another machine; Haken's bound (1985) for resolution in general is [KNOWN] and is not typed in the "
    "kernel; `AFronteira` stays [OPEN].\n"))

EN.append(("R5",
    "That the run spends at least as many steps as the vectors it writes is an argument, outside the kernel: the theorem measures "
    "the lists, not the steps.",
    "The clock of the machine is at least a third of the largest shadow (`a_maior_sombra_cota_os_passos`), and no polynomial in "
    "the length is a clock of this machine on every formula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]: the "
    "machine of the deaths, in its order of the letters, does not inhabit `AFronteira` "
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], which says nothing of another machine."))

EN.append(("R6a",
    "no power of the length bounds its largest shadow (`a_maior_rodada_nao_e_polinomial`) [REAL];",
    "no power of the length bounds its largest shadow (`a_maior_rodada_nao_e_polinomial`), so that no polynomial in the length is "
    "a clock of it (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL];"))

EN.append(("R6b",
    "the wall of the machine of the deaths measures the lists of this machine, in its order of the letters, on one family, and is "
    "neither a lower bound on steps nor valid for another machine.",
    "the wall of the machine of the deaths is of this machine, in its order of the letters, on one family: it bounds the lists "
    "and, through them, its steps (`os_passos_dos_pombos`), and is not valid for another machine."))

assert [x[0] for x in PT] == [x[0] for x in EN]
pt = open(os.path.join(P, "RASCUNHO_O_QUE_FICA_CLARO_v419_R18.md"), "rb").read().decode("utf-8")
en = open(os.path.join(P, "RASCUNHO_O_QUE_FICA_CLARO_v419_R18_en.md"), "rb").read().decode("utf-8")
n0, m0 = len(pt.encode("utf-8")), len(en.encode("utf-8"))
for rot, velho, novo in PT:
    pt = troca(pt, velho, novo, "PT " + rot)
for rot, velho, novo in EN:
    en = troca(en, velho, novo, "EN " + rot)
a, ha = grava(os.path.join(P, "RASCUNHO_O_QUE_FICA_CLARO_v419_R19.md"), pt)
b, hb = grava(os.path.join(P, "RASCUNHO_O_QUE_FICA_CLARO_v419_R19_en.md"), en)
print("PT: R18", n0, "B -> R19", a, "B, sha16", ha)
print("EN: R18", m0, "B -> R19", b, "B, sha16", hb)
