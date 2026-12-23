# -*- coding: utf-8 -*-
"""Writes the two lists of exact replacements (for trocar.py) that take the page draft R21 to R22 (PT and EN): the six modules of 22/12
(the chain in the shadow of the deaths, three modules; the deaths that do not keep three sides; the wall of the Names on the tape;
the cost and the order of the deaths).
usage: python -I -B -X utf8 fazer_trocas_pagina_r22.py <output folder>"""
import json
import os
import sys

# ---------------------------------------------------------------- PT
A_PT = ("- **A cadeia na sombra das mortes, até a fita** (módulos `Fronteira418.ChainMortesS`, `Fronteira418.ChainMortesSCanonico`, "
        "`Fronteira418.ChainMortesSNaMaquina`): na cadeia da seção 12 (`chainCNF`), matando os pivôs na ordem `elim`, cada escolha de "
        "lados deixa na sombra a sua cláusula final (`finalS_mem_mortesS_elim`), e escolhas diferentes deixam cláusulas diferentes "
        "(`finalS_injective`): depois dessas n + 1 mortes a sombra tem ao menos 2^n cláusulas (`chain_mortesS_lower`, "
        "`chain_sombra_mortes_lower`); a troca da letra i pela letra dim − 1 − i leva o pivô da etapa t ao índice t (`mirror_X`, "
        "`mirror_elim`), comuta com cada morte (`morteS_shadowMap`, `mortesS_shadowMap`) e guarda o número de cláusulas "
        "(`card_shadowMap`), de modo que a cadeia com as letras assim trocadas (`canonCNF`) tem ao menos 2^n cláusulas na sombra depois "
        "das n + 1 primeiras mortes na ordem das letras (`chain_mortesS_canonico_lower`); essa cadeia é a conversão de uma fórmula crua "
        "(`canonRaw`, `canonCNF_eq_comoCNF`), cujas letras cabem no comprimento da entrada (`dim_le_tapeL`), e as letras que a fita tem a "
        "mais não mudam a conta (`mortesS_padShadow`, `sombra_cnf_canonRaw`): na fórmula que a máquina das mortes lê da fita, a sombra "
        "depois das n + 1 primeiras mortes tem ao menos 2^n cláusulas (`chain_mortesS_naMaquina_lower`), e a lista da máquina depois de "
        "n + 1 rodadas tem ao menos 2^n vetores (`chain_rodada_length_lower`) [REAL]. Limite: é a cota das n + 1 primeiras rodadas desta "
        "máquina, nesta ordem das letras, nesta família; não é cota de tempo para outra máquina.")
B_PT = ("- **O custo e a ordem das mortes** (módulo `Fronteira418.OCustoEAOrdemDasMortes`): a cadeia com a letra i trocada por "
        "dim − 1 − i (`cadeiaEspelhada`) é a fórmula crua do item anterior (`a_espelhada_e_a_forma_crua`); ela tem cláusulas de até três "
        "lados (`a_espelhada_tem_ate_tres_lados`), tem Nome para n > 0 (`a_espelhada_tem_solucao`, `a_espelhada_decide_verdadeiro`), e o "
        "seu comprimento na fita é no máximo 20·(n + 1)² (`o_comprimento_da_espelhada`); as operações da máquina das mortes nela são ao "
        "menos 2^n (`as_operacoes_dobram`), e, no contrato do Mathlib, se a máquina `mortesTM` escreve a saída em m passos, então "
        "2^n ≤ 3·m (`os_passos_da_espelhada`, pela cota das rodadas do item anterior e por `a_rodada_cota_os_passos`); para todo "
        "expoente c há n em que ela não escreve a saída em L^c passos (`os_passos_passam_de_toda_potencia_na_largura_tres`), e não há "
        "polinômio p tal que, em toda fórmula com Nome e de cláusulas de até três lados, a máquina das mortes escreva alguma saída em "
        "p(L) passos (`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. Do outro lado: se a menor letra de uma cláusula nunca é, com "
        "o sinal oposto, a menor letra de outra (`puraNaOrdem`), cada morte na ordem da fita só apaga cláusulas (`a_sombra_so_encolhe`), "
        "nenhuma rodada tem mais vetores que as cláusulas da entrada (`na_ordem_pura_as_rodadas_nao_crescem`), e a máquina escreve a "
        "resposta em 400·(L + 1)⁶ passos (`na_ordem_pura_o_relogio_e_polinomial`); a cadeia, nas letras originais, é assim para n > 0 "
        "(`a_cadeia_e_pura_na_ordem`, `na_ordem_original_a_cadeia_sai_em_tempo_polinomial`), e a cadeia espelhada é a mesma cadeia com "
        "as letras renomeadas por uma involução (`espelhar_duas_vezes`). As duas medidas juntas: para todo expoente c há n em que a "
        "cadeia sai em 400·(L₀ + 1)⁶ passos nas letras originais e, com as letras em ordem invertida, tendo Nome, não sai em L₁^c passos "
        "(`a_ordem_e_o_custo`) [REAL]. Limite: a cota é da máquina das mortes, que mata as letras na ordem da fita; não é cota para outra "
        "máquina, e não diz que toda fórmula tenha uma ordem boa, nem como achá-la: na casa dos pombos as mortes, em qualquer ordem, são "
        "resolução (`as_mortes_sao_resolucao`), e toda refutação por resolução dela tem tamanho exponencial (Haken 1985) [KNOWN], fora "
        "do kernel; `AFronteira` segue [OPEN].")
C_PT = ("- **As mortes não guardam os três lados** (módulo `Fronteira418.MortesEmTresLados`): há duas cláusulas de três lados "
        "(`inicial_tem_ate_tres`) em que a morte da primeira letra produz uma cláusula de quatro lados "
        "(`a_primeira_morte_produz_quatro_lados`); a sombra depois de uma morte não fica nas cláusulas de até três lados "
        "(`a_sombra_nao_permanece_em_tres_lados`) [REAL]: contar as cláusulas de até três lados não cota a sombra.")
D_PT = ("- **A parede dos Nomes na fita** (módulo `Fronteira418.AsSetasComOsNomesNaFita`): na forma com os nomes da fórmula de três "
        "lados do item anterior, que tem Nome, a máquina das setas `setTM` para e escreve que não há Nome, dentro do seu relógio "
        "polinomial (`a_parede_dos_nomes_na_fita`) [REAL]: é a parede do item anterior, lida na corrida da própria máquina na fita, com "
        "a saída e o relógio. Limite: é a parede da máquina das setas; não diz nada de outra máquina.")

PT = [
    # section 6: after the item of the steps, the three new items
    ["que o tempo cota o espaço é [KNOWN]; a cota de Haken (1985) para a resolução em geral é [KNOWN] e não está tipada no kernel; "
     "`AFronteira` segue [OPEN].\n",
     "que o tempo cota o espaço é [KNOWN]; a cota de Haken (1985) para a resolução em geral é [KNOWN] e não está tipada no kernel; "
     "`AFronteira` segue [OPEN].\n" + A_PT + "\n" + B_PT + "\n" + C_PT + "\n"],
    # section 5: after the item of the arrows with the names
    ["não é um ponto aberto ao lado de `AFronteira`: é ela, e ela segue [OPEN].\n",
     "não é um ponto aberto ao lado de `AFronteira`: é ela, e ela segue [OPEN].\n" + D_PT + "\n"],
    # section 1
    ["e a máquina das setas lê dois lados e não lê três. A seção 6 mostra",
     "e a máquina das setas lê dois lados e não lê três, o que se confere também na corrida dela na fita. A seção 6 mostra"],
    ["com 2^(w+1) ≤ L^c. A seção 7 mostra a Lagrangiana",
     "com 2^(w+1) ≤ L^c; e mostra a cadeia na sombra das mortes: com as letras em ordem invertida, a cadeia, que tem Nome e cláusulas "
     "de até três lados, deixa na lista da máquina ao menos 2^n vetores depois de n + 1 rodadas, e a máquina não escreve a saída em "
     "potência alguma do comprimento, enquanto a mesma cadeia, nas letras originais, sai em tempo polinomial: nessa família o custo "
     "desta máquina está na ordem das letras. A seção 7 mostra a Lagrangiana"],
    # section 6, the opening paragraph
    ["os dois últimos dizem que a família tipada traz", "dois deles dizem que a família tipada traz"],
    ["está tipada à parte.\n\n- **A família, o poço e a escrita**",
     "está tipada à parte. Os itens finais medem a máquina das mortes nessa casa dos pombos e na cadeia da seção 12: as listas, os "
     "passos de fita e a ordem das letras.\n\n- **A família, o poço e a escrita**"],
    # section 16
    ["[REAL]; isso não diz como decidir sem guardar.",
     "[REAL]; isso não diz como decidir sem guardar. Na largura três, com Nome: na cadeia com as letras em ordem invertida, a lista da "
     "máquina das mortes tem ao menos 2^n vetores depois de n + 1 rodadas (`chain_rodada_length_lower`), a máquina não escreve a saída "
     "em potência alguma do comprimento (`os_passos_passam_de_toda_potencia_na_largura_tres`), e nenhum polinômio é relógio dela nas "
     "fórmulas com Nome de até três lados (`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]; a mesma cadeia, nas letras originais, "
     "sai em tempo polinomial (`a_ordem_e_o_custo`) [REAL]. Nessa família o custo desta máquina está na ordem das letras; que toda "
     "fórmula tenha uma ordem boa não está tipado, e na casa dos pombos não há ordem boa para a resolução (Haken 1985) [KNOWN]."],
    # section 17
    ["numa família: cota as listas e, por elas, os passos dela (`os_passos_dos_pombos`), e não vale para outra máquina;",
     "em duas famílias, a casa dos pombos e a cadeia com as letras em ordem invertida: cota as listas e, por elas, os passos dela "
     "(`os_passos_dos_pombos`, `os_passos_da_espelhada`), e não vale para outra máquina; na segunda família a mesma fórmula, nas "
     "letras originais, sai em tempo polinomial (`a_ordem_e_o_custo`), e isso não diz que toda fórmula tenha uma ordem boa, nem como "
     "achá-la;"],
]

# ---------------------------------------------------------------- EN
A_EN = ("- **The chain in the shadow of the deaths, down to the tape** (modules `Fronteira418.ChainMortesS`, "
        "`Fronteira418.ChainMortesSCanonico`, `Fronteira418.ChainMortesSNaMaquina`): on the chain of section 12 (`chainCNF`), killing "
        "the pivots in the order `elim`, each choice of sides leaves its final clause in the shadow (`finalS_mem_mortesS_elim`), and "
        "different choices leave different clauses (`finalS_injective`): after those n + 1 deaths the shadow has at least 2^n clauses "
        "(`chain_mortesS_lower`, `chain_sombra_mortes_lower`); the exchange of the letter i for the letter dim − 1 − i takes the pivot "
        "of step t to the index t (`mirror_X`, `mirror_elim`), commutes with each death (`morteS_shadowMap`, `mortesS_shadowMap`) and "
        "keeps the number of clauses (`card_shadowMap`), so that the chain with the letters so exchanged (`canonCNF`) has at least 2^n "
        "clauses in the shadow after the first n + 1 deaths in the order of the letters (`chain_mortesS_canonico_lower`); that chain is "
        "the conversion of a raw formula (`canonRaw`, `canonCNF_eq_comoCNF`), whose letters fit in the length of the input "
        "(`dim_le_tapeL`), and the extra letters the tape has do not change the count (`mortesS_padShadow`, `sombra_cnf_canonRaw`): on "
        "the formula that the machine of the deaths reads from the tape, the shadow after the first n + 1 deaths has at least 2^n "
        "clauses (`chain_mortesS_naMaquina_lower`), and the list of the machine after n + 1 rounds has at least 2^n vectors "
        "(`chain_rodada_length_lower`) [REAL]. Limit: it is the bound of the first n + 1 rounds of this machine, in this order of the "
        "letters, on this family; it is not a time bound for another machine.")
B_EN = ("- **The cost and the order of the deaths** (module `Fronteira418.OCustoEAOrdemDasMortes`): the chain with the letter i "
        "exchanged for dim − 1 − i (`cadeiaEspelhada`) is the raw formula of the previous item (`a_espelhada_e_a_forma_crua`); it has "
        "clauses of at most three sides (`a_espelhada_tem_ate_tres_lados`), it has a Name for n > 0 (`a_espelhada_tem_solucao`, "
        "`a_espelhada_decide_verdadeiro`), and its length on the tape is at most 20·(n + 1)² (`o_comprimento_da_espelhada`); the "
        "operations of the machine of the deaths on it are at least 2^n (`as_operacoes_dobram`), and, in the Mathlib contract, if the "
        "machine `mortesTM` writes the output in m steps, then 2^n ≤ 3·m (`os_passos_da_espelhada`, by the bound of the rounds of the "
        "previous item and by `a_rodada_cota_os_passos`); for every exponent c there is n on which it does not write the output in L^c "
        "steps (`os_passos_passam_de_toda_potencia_na_largura_tres`), and there is no polynomial p such that, on every formula with a "
        "Name and with clauses of at most three sides, the machine of the deaths writes some output in p(L) steps "
        "(`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. On the other side: if the smallest letter of a clause is never, with the "
        "opposite sign, the smallest letter of another (`puraNaOrdem`), each death in the order of the tape only erases clauses "
        "(`a_sombra_so_encolhe`), no round has more vectors than the clauses of the input (`na_ordem_pura_as_rodadas_nao_crescem`), and "
        "the machine writes the answer in 400·(L + 1)⁶ steps (`na_ordem_pura_o_relogio_e_polinomial`); the chain, in its original "
        "letters, is so for n > 0 (`a_cadeia_e_pura_na_ordem`, `na_ordem_original_a_cadeia_sai_em_tempo_polinomial`), and the mirrored "
        "chain is the same chain with the letters renamed by an involution (`espelhar_duas_vezes`). The two measures together: for "
        "every exponent c there is n on which the chain comes out in 400·(L₀ + 1)⁶ steps in its original letters and, with the letters "
        "in inverted order, having a Name, does not come out in L₁^c steps (`a_ordem_e_o_custo`) [REAL]. Limit: the bound is of the "
        "machine of the deaths, which kills the letters in the order of the tape; it is not a bound for another machine, and it does not "
        "say that every formula has a good order, nor how to find one: on the pigeonhole the deaths, in any order, are resolution "
        "(`as_mortes_sao_resolucao`), and every resolution refutation of it has exponential size (Haken 1985) [KNOWN], outside the "
        "kernel; `AFronteira` stays [OPEN].")
C_EN = ("- **The deaths do not keep the three sides** (module `Fronteira418.MortesEmTresLados`): there are two clauses of three sides "
        "(`inicial_tem_ate_tres`) on which the death of the first letter produces a clause of four sides "
        "(`a_primeira_morte_produz_quatro_lados`); the shadow after one death does not stay within the clauses of at most three sides "
        "(`a_sombra_nao_permanece_em_tres_lados`) [REAL]: counting the clauses of at most three sides does not bound the shadow.")
D_EN = ("- **The wall of the Names on the tape** (module `Fronteira418.AsSetasComOsNomesNaFita`): on the form with the names of the "
        "formula of three sides of the previous item, which has a Name, the machine of the arrows `setTM` halts and writes that there "
        "is no Name, within its polynomial clock (`a_parede_dos_nomes_na_fita`) [REAL]: it is the wall of the previous item, read in "
        "the run of the machine itself on the tape, with the output and the clock. Limit: it is the wall of the machine of the arrows; "
        "it says nothing of another machine.")

EN = [
    ["that time bounds space is [KNOWN]; Haken's bound (1985) for resolution in general is [KNOWN] and is not typed in the kernel; "
     "`AFronteira` stays [OPEN].\n",
     "that time bounds space is [KNOWN]; Haken's bound (1985) for resolution in general is [KNOWN] and is not typed in the kernel; "
     "`AFronteira` stays [OPEN].\n" + A_EN + "\n" + B_EN + "\n" + C_EN + "\n"],
    ["is not an open point beside `AFronteira`: it is the frontier itself, which stays [OPEN].\n",
     "is not an open point beside `AFronteira`: it is the frontier itself, which stays [OPEN].\n" + D_EN + "\n"],
    ["reads two sides and does not read three. Section 6 shows the typed pigeonhole family,",
     "reads two sides and does not read three, which is also checked in its run on the tape. Section 6 shows the typed pigeonhole "
     "family,"],
    ["2^(w+1) ≤ L^c. Section 7 shows the ",
     "2^(w+1) ≤ L^c; and it shows the chain in the shadow of the deaths: with the letters in inverted order, the chain, which has a "
     "Name and clauses of at most three sides, leaves in the list of the machine at least 2^n vectors after n + 1 rounds, and the "
     "machine does not write the output in any power of the length, while the same chain, in its original letters, comes out in "
     "polynomial time: on this family the cost of this machine is in the order of the letters. Section 7 shows the "],
    ["the last two say that the typed family also carries", "two of them say that the typed family also carries"],
    ["is typed apart.\n\n- **",
     "is typed apart. The final items measure the machine of the deaths on that pigeonhole and on the chain of section 12: the lists, "
     "the tape steps and the order of the letters.\n\n- **"],
    ["[REAL]; this does not say how to decide without storing.",
     "[REAL]; this does not say how to decide without storing. At width three, with a Name: on the chain with the letters in inverted "
     "order, the list of the machine of the deaths has at least 2^n vectors after n + 1 rounds (`chain_rodada_length_lower`), the "
     "machine does not write the output in any power of the length (`os_passos_passam_de_toda_potencia_na_largura_tres`), and no "
     "polynomial is a clock of it on the formulas with a Name of at most three sides (`nenhum_polinomio_e_relogio_na_largura_tres`) "
     "[REAL]; the same chain, in its original letters, comes out in polynomial time (`a_ordem_e_o_custo`) [REAL]. On this family the "
     "cost of this machine is in the order of the letters; that every formula has a good order is not typed, and on the pigeonhole "
     "there is no good order for resolution (Haken 1985) [KNOWN]."],
    ["on one family: it bounds the lists and, through them, its steps (`os_passos_dos_pombos`), and is not valid for another machine;",
     "on two families, the pigeonhole and the chain with the letters in inverted order: it bounds the lists and, through them, its "
     "steps (`os_passos_dos_pombos`, `os_passos_da_espelhada`), and is not valid for another machine; on the second family the same "
     "formula, in its original letters, comes out in polynomial time (`a_ordem_e_o_custo`), and this does not say that every formula "
     "has a good order, nor how to find one;"],
]


def main():
    out = sys.argv[1]
    for nome, lista in (("trocas_pagina_r22_pt.json", PT), ("trocas_pagina_r22_en.json", EN)):
        b = (json.dumps(lista, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        p = os.path.join(out, nome)
        with open(p + ".tmp", "wb") as fh:
            fh.write(b)
        os.replace(p + ".tmp", p)
        print(nome, len(lista), "trocas", len(b), "B")


if __name__ == "__main__":
    main()
