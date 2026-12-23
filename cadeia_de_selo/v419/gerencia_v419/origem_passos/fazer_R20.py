# -*- coding: utf-8 -*-
"""Makes draft R20 of the page (PT and EN) from R19, by exact one-occurrence replacements, for the recomposed form of the module
`PombosNaFita418.OsPassosDaMaquinaDasMortes`: the growth of the stacks is cited from the sealed general lemma (`run_growth`,
module `TM2WordBudget`) and from `tape_growth` (module `Pareamento418.Pay`) instead of being proved again, and the module gains
the wall of whoever stores, for every tape machine and for every inhabitant of the type of `AFronteira`.
 R1  section 1: the summary of section 6 gains the wall of whoever stores;
 R2a section 6, item of the steps: the first clause (the names that left, the names that entered);
 R2b section 6, item of the steps: the wall of whoever stores and the limit;
 R3  section 16: what the kernel proves of every tape machine;
 R4  section 17: what the wall of whoever stores does not say.
R19 is not touched. Writes by temporary file; refuses to overwrite.

usage: python -I -B -X utf8 fazer_R20.py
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
    assert not os.path.exists(p), "o R20 ja' existe: nao sobrescrevo"
    tmp = p + ".tmp"
    with open(tmp, "wb") as f:
        f.write(b)
    assert os.path.getsize(tmp) == len(b)
    os.replace(tmp, p)
    return len(b), hashlib.sha256(b).hexdigest()[:16]


# ================================================================== PT
PT = []

PT.append(("R1",
    "não habita a fronteira. A seção 7 mostra a Lagrangiana como escrita",
    "não habita a fronteira; e mostra que, para cada máquina que habite a fronteira, há um número de pombos em que ela nunca "
    "tem na fita tantas células quantos são os vetores dessa lista: quem habita a fronteira não guarda essa sombra escrita por "
    "inteiro. A seção 7 mostra a Lagrangiana como escrita"))

PT.append(("R2a",
    "num passo da máquina `mortesTM`, cada pilha cresce no máximo três células (`o_comando_empilha`, "
    "`o_programa_empilha_ate_tres`, `um_passo_cresce_ate_tres`), e em t passos, no máximo 3·t (`os_passos_empilham`); para toda "
    "fórmula e todo b até o comprimento L da entrada",
    "nenhum rótulo do programa da máquina `mortesTM` empilha mais de três vezes (`a_maquina_das_mortes_empilha_ate_tres`); o "
    "crescimento das pilhas por passo vem do lema geral `run_growth` (módulo `TM2WordBudget`, do kernel selado); no contrato do "
    "Mathlib, toda configuração da corrida que escreve a saída em n passos é alcançada em no máximo n passos (`antes_da_parada`, "
    "`a_corrida_cabe_no_relogio`), de modo que uma pilha que começa vazia tem no máximo 3·n células (`a_pilha_cota_o_relogio`); "
    "para toda fórmula e todo b até o comprimento L da entrada"))

PT.append(("R2b",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL]. Limite: é a parede desta máquina, nesta ordem das letras; não "
    "diz nada de outra máquina, e matar as letras noutra ordem ou dar nomes novos antes de matar é outra máquina; a cota de Haken "
    "(1985) para a resolução em geral é [KNOWN] e não está tipada no kernel; `AFronteira` segue [OPEN].",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL]. De toda máquina de fita, o módulo prova a parede de quem "
    "guarda: para toda máquina e todo polinômio p há um b tal que, na casa dos pombos com b + 1 pombos e b buracos, de "
    "comprimento L, a máquina não vai em p(L) passos de uma fita com no máximo L células a uma fita com tantas células, somando "
    "todas as pilhas, quantos são os vetores da lista depois de b rodadas "
    "(`quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio`; o crescimento da fita é `tape_growth`, do módulo "
    "`Pareamento418.Pay`, seção 10); a fita começa com a entrada (`a_fita_comeca_com_a_entrada`), e por isso, para todo "
    "habitante do tipo de `AFronteira`, há um b em que nenhuma configuração da sua corrida tem na fita tantas células quantos "
    "são esses vetores (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]. Limite: a parede dos passos é desta máquina, "
    "nesta ordem das letras, e não diz nada de outra máquina: matar as letras noutra ordem ou dar nomes novos antes de matar é "
    "outra máquina; a parede de quem guarda é de quem escreve a lista inteira na fita, uma célula por vetor ao menos: não diz "
    "que não há máquina de relógio polinomial, não diz como decidir sem guardar, e vale para todo habitante do tipo, haja ou não "
    "habitante; que o tempo cota o espaço é [KNOWN]; a cota de Haken (1985) para a resolução em geral é [KNOWN] e não está "
    "tipada no kernel; `AFronteira` segue [OPEN]."))

PT.append(("R3",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], o que não diz nada de outra máquina.",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], o que não diz nada de outra máquina. De toda máquina de fita, "
    "o kernel prova só a parede de quem guarda: quem habita `AFronteira` não tem na fita, em configuração alguma da sua corrida, "
    "tantas células quantos são os vetores dessa lista, em algum número de pombos "
    "(`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; isso não diz como decidir sem guardar."))

PT.append(("R4",
    "e não vale para outra máquina. Também não diz o contrário",
    "e não vale para outra máquina; a parede de quem guarda (`quem_habita_a_fronteira_nao_guarda_a_sombra`) vale para toda "
    "máquina de fita, e só diz que quem habita a fronteira não tem, em algum número de pombos, essa lista escrita por inteiro "
    "na fita: não diz que tal máquina exista, nem como se decide sem guardar. Também não diz o contrário"))

# ================================================================== EN
EN = []

EN.append(("R1",
    "does not inhabit the frontier. Section 7 shows the Lagrangian as writing",
    "does not inhabit the frontier; and it shows that, for each machine that inhabits the frontier, there is a number of "
    "pigeons on which it never has on the tape as many cells as that list has vectors: whoever inhabits the frontier does not "
    "hold that shadow written in full. Section 7 shows the Lagrangian as writing"))

EN.append(("R2a",
    "in one step of the machine `mortesTM`, each stack grows by at most three cells (`o_comando_empilha`, "
    "`o_programa_empilha_ate_tres`, `um_passo_cresce_ate_tres`), and in t steps, by at most 3·t (`os_passos_empilham`); for "
    "every formula and every b up to the length L of the input",
    "no label of the program of the machine `mortesTM` pushes more than three times (`a_maquina_das_mortes_empilha_ate_tres`); "
    "the growth of the stacks per step comes from the general lemma `run_growth` (module `TM2WordBudget`, of the sealed kernel); "
    "in the Mathlib contract, every configuration of the run that writes the output in n steps is reached in at most n steps "
    "(`antes_da_parada`, `a_corrida_cabe_no_relogio`), so that a stack that starts empty has at most 3·n cells "
    "(`a_pilha_cota_o_relogio`); for every formula and every b up to the length L of the input"))

EN.append(("R2b",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL]. Limit: it is the wall of this machine, in this order of the "
    "letters; it says nothing of another machine, and killing the letters in another order or giving new names before killing "
    "is another machine; Haken's bound (1985) for resolution in general is [KNOWN] and is not typed in the kernel; `AFronteira` "
    "stays [OPEN].",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL]. Of every tape machine, the module proves the wall of whoever "
    "stores: for every machine and every polynomial p there is b such that, on the pigeonhole with b + 1 pigeons and b holes, "
    "of length L, the machine does not go in p(L) steps from a tape with at most L cells to a tape with as many cells, adding "
    "all the stacks, as the list after b rounds has vectors (`quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio`; the "
    "growth of the tape is `tape_growth`, of the module `Pareamento418.Pay`, section 10); the tape starts with the input "
    "(`a_fita_comeca_com_a_entrada`), and hence, for every inhabitant of the type of `AFronteira`, there is b on which no "
    "configuration of its run has on the tape as many cells as those vectors "
    "(`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]. Limit: the wall of the steps is of this machine, in this order of "
    "the letters, and it says nothing of another machine: killing the letters in another order or giving new names before "
    "killing is another machine; the wall of whoever stores is of whoever writes the whole list on the tape, at least one cell "
    "per vector: it does not say that there is no machine with a polynomial clock, it does not say how to decide without "
    "storing, and it holds for every inhabitant of the type, whether or not there is one; that time bounds space is [KNOWN]; "
    "Haken's bound (1985) for resolution in general is [KNOWN] and is not typed in the kernel; `AFronteira` stays [OPEN]."))

EN.append(("R3",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], which says nothing of another machine.",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], which says nothing of another machine. Of every tape machine, "
    "the kernel proves only the wall of whoever stores: whoever inhabits `AFronteira` does not have on the tape, in any "
    "configuration of its run, as many cells as that list has vectors, for some number of pigeons "
    "(`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; this does not say how to decide without storing."))

EN.append(("R4",
    "and is not valid for another machine. Nor does it say the opposite",
    "and is not valid for another machine; the wall of whoever stores (`quem_habita_a_fronteira_nao_guarda_a_sombra`) holds "
    "for every tape machine, and says only that whoever inhabits the frontier does not have, for some number of pigeons, that "
    "list written in full on the tape: it does not say that such a machine exists, nor how one decides without storing. Nor "
    "does it say the opposite"))


def faz(origem, destino, trocas):
    with open(os.path.join(P, origem), "rb") as f:
        b0 = f.read()
    t = b0.decode("utf-8")
    for onde, velho, novo in trocas:
        t = troca(t, velho, novo, origem + " " + onde)
    n, h = grava(os.path.join(P, destino), t)
    print(destino, "|", len(b0), "->", n, "bytes | sha16", h, "|", len(trocas), "trocas")


# both languages are checked before either file is written
for origem, trocas in (("RASCUNHO_O_QUE_FICA_CLARO_v419_R19.md", PT), ("RASCUNHO_O_QUE_FICA_CLARO_v419_R19_en.md", EN)):
    with open(os.path.join(P, origem), "rb") as f:
        t = f.read().decode("utf-8")
    for onde, velho, novo in trocas:
        t = troca(t, velho, novo, origem + " " + onde)
faz("RASCUNHO_O_QUE_FICA_CLARO_v419_R19.md", "RASCUNHO_O_QUE_FICA_CLARO_v419_R20.md", PT)
faz("RASCUNHO_O_QUE_FICA_CLARO_v419_R19_en.md", "RASCUNHO_O_QUE_FICA_CLARO_v419_R20_en.md", EN)
