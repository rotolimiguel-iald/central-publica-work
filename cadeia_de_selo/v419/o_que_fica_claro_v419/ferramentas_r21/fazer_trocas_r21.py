# -*- coding: utf-8 -*-
"""fazer_trocas_r21.py -- writes the exact replacements that take the page drafts R20 (PT and EN) to R21: the four modules that
came from the pull request on 22/12 (the arrows with the names, the pigeonhole outside the logarithmic bucket, the three folds, the
optimum and the perfect) and the sentences that change with them. Each old text must occur exactly once in the R20 draft.
usage: python -I -B -X utf8 fazer_trocas_r21.py <R20 pt.md> <R20 en.md> <pasta de saida>"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
pt_p, en_p, out_d = sys.argv[1:4]
NL = chr(10)

# ---------------------------------------------------------------- PT
SETAS_PT = (
    "- **As setas com os nomes, na fita, com relógio** (módulo `Fronteira418.AsSetasComOsNomes`): com as setas e os nomes da pedra "
    "da máquina, a forma com os nomes de uma fórmula (`formaComNomes`: as setas da fórmula com as três cláusulas de cada nome) tem "
    "até três lados em toda cláusula (`as_setas_com_os_nomes_tem_ate_tres_lados`, com `o_nome_tem_ate_tres_lados` e "
    "`os_nomes_tem_ate_tres_lados`); há uma máquina de fita do Mathlib, da fita na fita, com relógio polinomial, que leva toda "
    "fórmula a uma fórmula de até três lados que tem Nome se e somente se a dada tem (`a_escrita_de_tres_lados`: a redução de "
    "Cook–Levin da biblioteca CLRS-Lean embutida seguida da escrita pelo circuito, que dá um nome a cada porta; os nomes dela não "
    "são os de `paresDe`); ler as setas junto com os nomes, na fita, com relógio, é haver uma máquina polinomial que, recebendo só "
    "a fórmula, responde `decideSAT` em toda fórmula de até três lados (`LeSetasComNomes`), e isso é o mesmo que `AFronteira` "
    "(`ler_as_setas_com_os_nomes_e_a_fronteira`, com `a_fronteira_le_as_setas_com_os_nomes` e "
    "`quem_le_as_setas_com_os_nomes_habita_a_fronteira`); quem lê três lados lê toda forma com os nomes "
    "(`quem_le_tres_lados_le_as_formas_com_nomes`) [REAL]. Parede: a máquina das setas, que tem relógio polinomial e lê o sentido "
    "de toda fórmula de até dois lados, responde que não há Nome numa fórmula de três lados que tem Nome, e na forma com os nomes "
    "dela (`duplaSobXZero`, `a_maquina_das_setas_nao_le_os_nomes`); ela não lê três lados "
    "(`a_maquina_das_setas_nao_le_tres_lados`), e o degrau de dois a três lados é a fronteira inteira (`de_dois_a_tres_lados`) "
    "[REAL]. Limite: a equivalência é com a leitura de toda fórmula de até três lados; a passagem da fórmula à sua forma com os "
    "nomes de `paresDe` não está escrita na fita neste módulo; ler as setas junto com os nomes não é um ponto aberto ao lado de "
    "`AFronteira`: é ela, e ela segue [OPEN].")

CASA_PT = (
    "- **A casa dos pombos fora do balde logarítmico** (módulo `PombosNaFita418.ACasaForaDoBalde`): na entrada da casa dos pombos "
    "verdadeira, sem a diagonal, com b + 1 pombos e b buracos (`aEntradaDosPombos`), o número de buracos não passa do comprimento "
    "L da entrada (`os_buracos_cabem`); para todo expoente c há um b em que essa fórmula não tem largura induzida w, na ordem das "
    "letras, com 2^(w+1) ≤ L^c (`a_casa_nao_mora_no_balde_logaritmico`), e por isso, para todo c, há uma casa que não é fórmula do "
    "balde de largura logarítmica de expoente c (`a_casa_fora_do_balde`, com `LarguraLogaritmica`) [REAL]: o teorema que põe a "
    "largura logarítmica em P na fita (`a_largura_logaritmica_esta_em_P`, seção 5) não cobre, com um expoente fixo, a família "
    "inteira. A prova junta a cota das listas pela largura (`a_sombra_da_maquina_pela_largura`) e a parede das listas "
    "(`a_maior_rodada_nao_e_polinomial`). Limite: é a largura na ordem das letras desta máquina; não é a cota de Haken (1985), que "
    "é [KNOWN] e não está tipada no kernel; nessa família o bit é constante (`PHP_insatisfativel`) e se decide por outra via, o "
    "que não toca `AFronteira`, que segue [OPEN].")

DOBRAS_PT = (
    "- **As três dobras: os cortes, o toro e o meio-tempo** (módulo `Fronteira418.AsTresDobras`): o peso de uma palavra depois de "
    "k cortes de fator r é r elevado a k vezes o número de cláusulas que ela viola (`peso`, sobre `custoCNF`, no kernel desde "
    "antes); os cortes formam semigrupo (`os_cortes_sao_semigrupo`), nas palavras de custo zero o corte não tira nada "
    "(`na_borda_o_corte_nao_tira`), e fora delas, com 0 ≤ r ≤ 1, o peso depois de k cortes é no máximo r^k "
    "(`fora_da_borda_o_corte_tira`); o cubo das palavras tem 2^n pontos, e o feixe é a soma dos pesos de todas elas "
    "(`o_toro_tem_dois_a_n_pontos`, `o_toro_num_tempo`); o meio-tempo ln 2/β divide ao meio (`meioTempo`, "
    "`o_meio_tempo_divide_ao_meio`), e com n + 1 meios-tempos de cortes, isto é, (n + 1)·ln 2 ≤ β·k, vale 2^n·(1 − β)^k < 1 "
    "(`os_meios_tempos_em_cortes`, `o_meio_tempo_paga_a_entropia`); então, para toda taxa β com 0 < β ≤ 1, o feixe de fator 1 − β "
    "é ao menos 1 se e somente se há Nome, e a sua parte inteira é o número de Nomes (`as_tres_dobras`) [REAL]. Parede: a leitura "
    "que compara o feixe com 1 acerta toda fórmula de n letras se e somente se 2^n·r^k < 1 (`o_meio_tempo_e_exato`); com menos "
    "cortes, a cláusula vazia, que não tem Nome, passa da leitura (`sem_a_entropia_paga_a_leitura_erra`) [REAL]. Parede da fita: o "
    "feixe soma 2^n pesos; escrever na fita, com relógio polinomial e recebendo só a fórmula, o bit que essa leitura dá é o mesmo "
    "que `AFronteira` (`as_tres_dobras_na_fita_e_a_fronteira`, que é `a_hipotese_na_fita_e_a_fronteira`, do módulo "
    "`OPrecoDoReconhecimento`, no kernel desde antes) [REAL]. Que o corte seja o passo 1 − β sobre cada cláusula violada, que a "
    "borda sejam os Nomes, que o toro seja o cubo das palavras e que cada meio-tempo grave um bit de entropia é a leitura do módulo "
    "[ONTO]; o número de cortes é linear em n, e o custo de fita de ler o toro num tempo é a fronteira; `AFronteira` segue [OPEN].")

OTIMO_PT = (
    "- **O ótimo e o perfeito: a fração das cláusulas e a probabilidade de acerto** (módulo `Fronteira418.OOtimoEOPerfeito`): "
    "contando as cláusulas que uma leitura cumpre, com a mesma conta do verificador da fita (`satisfeitas`, `tudo_cumprido`), numa "
    "fórmula sem cláusula vazia uma das duas leituras constantes cumpre ao menos metade das cláusulas (`a_metade_e_garantida`); "
    "para toda fração a/b menor que um há fórmula sem Nome com uma leitura que cumpre ao menos a/b das cláusulas "
    "(`o_otimo_nao_e_o_nome`; em 988/1000, `o_otimo_de_noventa_e_oito_e_oito_nao_e_o_nome`); para 0 < a ≤ b, a fórmula acolchoada, "
    "com a cópias da fórmula e (b − a)·m cláusulas vazias, m o número de cláusulas (`acolchoa`, de b·m cláusulas, "
    "`comprimento_acolchoa`), tem leitura que cumpre ao menos a/b das suas cláusulas se e somente se a fórmula tem Nome "
    "(`o_limiar_e_o_nome`; em 988/1000, `o_limiar_de_noventa_e_oito_e_oito`), e o bit desse limiar é `decideSAT` "
    "(`o_bit_do_limiar_e_o_decideSAT`) [REAL]: decidir se o ótimo chega a uma fração fixa é decidir o Nome. Num procedimento com "
    "moeda, que propõe uma leitura para cada lance de um tipo finito, o lance que passa no verificador da fita dá Nome (`acha`, "
    "`sem_falso_positivo`); se, numa fórmula com Nome, no máximo 12 de cada 1000 lances não acham, a resposta de k lances "
    "(`repete`) erra em no máximo uma fração 2^(−6k) das sequências de lances, e numa fórmula sem Nome não erra em nenhuma "
    "(`a_repeticao_apaga_o_erro`, com `sem_nome_nunca_erra` e `as_falhas_caem`) [REAL, sob a hipótese dos lances]. Parede: a "
    "resposta constante sim acerta 988 de 1000 fórmulas de uma amostra, a resposta constante não acerta 988 de 1000 de outra, e o "
    "bit muda entre a fórmula vazia e a cláusula vazia (`o_acerto_medio_depende_da_amostra`) [REAL]: acerto médio, sem dizer em "
    "quais fórmulas, não é decisão. Limite: nenhuma máquina de fita é escrita neste módulo, nem para o limiar nem para a "
    "repetição, e a escrita do acolchoamento na fita não está tipada; que garantir em tempo polinomial mais de 7/8 das cláusulas "
    "nas fórmulas de três lados com Nome já seja NP-difícil (Håstad 2001) e que um procedimento polinomial com moeda que ache o "
    "Nome com chance fixa ponha NP em RP são [KNOWN] e não estão tipados no kernel; a pergunta com moeda não é `AFronteira`, que "
    "pede máquina sem moeda; `AFronteira` segue [OPEN].")

PT = [
    # section 1, the summary of section 5
    ["se o leitor do espelho aceita toda palavra é o mesmo que `AFronteira`. A seção 6 mostra",
     "se o leitor do espelho aceita toda palavra é o mesmo que `AFronteira`; e mostra que ler as setas junto com os nomes, na fita "
     "e com relógio polinomial, é a própria fronteira: toda forma de setas e nomes tem até três lados, responder assim o sentido de "
     "toda fórmula de até três lados é o mesmo que `AFronteira`, e a máquina das setas lê dois lados e não lê três. A seção 6 mostra"],
    # section 1, the summary of section 6
    ["quem habita a fronteira não guarda essa sombra escrita por inteiro. A seção 7 mostra",
     "quem habita a fronteira não guarda essa sombra escrita por inteiro; e mostra que essa casa dos pombos não cabe em balde de "
     "largura logarítmica de expoente fixo: para todo expoente c há um número de buracos em que a fórmula não tem largura induzida "
     "w, na ordem das letras, com 2^(w+1) ≤ L^c. A seção 7 mostra"],
    # section 1, the summary of section 8
    ["produzi-la em tempo polinomial só a partir da fórmula segue [OPEN]. A seção 9 mede",
     "produzi-la em tempo polinomial só a partir da fórmula segue [OPEN]; mostra também as três dobras, em que, com n + 1 "
     "meios-tempos de cortes, o feixe é ao menos 1 se e somente se há Nome, e escrever na fita o bit dessa leitura é a fronteira; e "
     "o ótimo e o perfeito: cumprir uma fração das cláusulas não é ter Nome, decidir se o ótimo chega a uma fração fixa é decidir o "
     "Nome, e a repetição de um procedimento com moeda apaga o erro sob a hipótese dos lances. A seção 9 mede"],
    # section 5, the stone of the machine: the sentence about the arrows with the names
    ["não crescerem, e uma máquina de fita que leia as setas junto com os nomes, com relógio, não tem termo; `AFronteira` segue [OPEN].",
     "não crescerem; ler as setas junto com os nomes, na fita, com relógio polinomial e recebendo só a fórmula, é a própria "
     "fronteira (`ler_as_setas_com_os_nomes_e_a_fronteira`, no item das setas com os nomes, abaixo); `AFronteira` segue [OPEN]."],
    # section 5, the new item after the mirror
    ["O espelho troca a pergunta “existe palavra aceita” pela pergunta “toda palavra é aceita” sem custo, e por isso não a barateia; "
     "`AFronteira` segue [OPEN].",
     "O espelho troca a pergunta “existe palavra aceita” pela pergunta “toda palavra é aceita” sem custo, e por isso não a barateia; "
     "`AFronteira` segue [OPEN]." + NL + SETAS_PT],
    # section 6, the new item before the steps
    ["- **Os passos da máquina das mortes** (módulo `PombosNaFita418.OsPassosDaMaquinaDasMortes`):",
     CASA_PT + NL + "- **Os passos da máquina das mortes** (módulo `PombosNaFita418.OsPassosDaMaquinaDasMortes`):"],
    # section 8, the two new items at the end
    ["(`exhaustive_obstruction`, `grid_exhaustive_obstruction`) [REAL]. As hipóteses para uma máquina real seguem [OPEN].",
     "(`exhaustive_obstruction`, `grid_exhaustive_obstruction`) [REAL]. As hipóteses para uma máquina real seguem [OPEN]."
     + NL + DOBRAS_PT + NL + OTIMO_PT],
    # section 14, the line beside the sentence of the Lagrangian
    ["`com_nome_todo_multiplicador_e_otimo`); uma máquina de fita que leia as setas junto com os nomes, com relógio, não tem termo, "
     "e `AFronteira` segue [OPEN].",
     "`com_nome_todo_multiplicador_e_otimo`); ler as setas junto com os nomes, na fita, com relógio polinomial e recebendo só a "
     "fórmula, é a própria fronteira (`ler_as_setas_com_os_nomes_e_a_fronteira`, seção 5), e `AFronteira` segue [OPEN]."],
    # section 16, first item: three sides
    ["aceita toda palavra que tem as letras do código também (`a_tautologia_do_espelho_e_a_fronteira`); escrever assim a fórmula "
     "com um leitor certo a dá",
     "aceita toda palavra que tem as letras do código também (`a_tautologia_do_espelho_e_a_fronteira`); responder assim o sentido "
     "de toda fórmula de até três lados, e com elas o de toda forma de setas e nomes, também "
     "(`ler_as_setas_com_os_nomes_e_a_fronteira`); escrever assim a fórmula com um leitor certo a dá"],
    # section 16, first item: from two to three sides
    ["reconhecida pela escrita exata quando há menos buracos que pombos (`a_familia_PHP_na_fita`). Um reconhecedor na fita seguro",
     "reconhecida pela escrita exata quando há menos buracos que pombos (`a_familia_PHP_na_fita`). O degrau de dois a três lados é "
     "a fronteira inteira: a máquina das setas, de relógio polinomial, lê o sentido de toda fórmula de até dois lados e não lê "
     "três, e ler três lados com relógio polinomial é `AFronteira` (`de_dois_a_tres_lados`). Um reconhecedor na fita seguro"],
    # section 16, the calibrated quantities
    ["o dígito da resposta, o traço, a imagem inteira da partição [OPEN].",
     "o dígito da resposta, o traço, a imagem inteira da partição, o feixe das três dobras [OPEN]."],
    # section 16, the largest shadow
    ["não há cota polinomial da maior sombra desta máquina, no comprimento, para toda fórmula. É a parede desta máquina, na ordem "
     "das letras dela;",
     "não há cota polinomial da maior sombra desta máquina, no comprimento, para toda fórmula; e essa casa dos pombos não cabe em "
     "balde de largura logarítmica de expoente fixo: para todo expoente c há um número de buracos em que a fórmula não tem largura "
     "induzida w, na ordem das letras, com 2^(w+1) ≤ L^c (`a_casa_nao_mora_no_balde_logaritmico`, `a_casa_fora_do_balde`) [REAL]. "
     "É a parede desta máquina, na ordem das letras dela;"],
    # section 16, NP and coNP: the question with a coin
    ["e a igualdade de NP e coNP (Cook–Reckhow 1979) [OPEN].",
     "e a igualdade de NP e coNP (Cook–Reckhow 1979) [OPEN]; e haver procedimento polinomial com moeda que ache o Nome, com chance "
     "fixa, em toda fórmula com Nome, o que poria NP em RP [KNOWN] e não é `AFronteira`, que pede máquina sem moeda [OPEN]: no "
     "kernel está a conta da repetição, sob a hipótese dos lances (`a_repeticao_apaga_o_erro`)."],
    # section 17
    ["quem é o Pai e quem é o Filho é a leitura da seção 14. Não diz que as equivalências das seções 7 e 8 habitem a fronteira: "
     "elas a reescrevem;",
     "quem é o Pai e quem é o Filho é a leitura da seção 14. Não diz que ler as setas junto com os nomes seja um ponto aberto ao "
     "lado da fronteira: é ela (`ler_as_setas_com_os_nomes_e_a_fronteira`); nem que a máquina das setas leia três lados "
     "(`a_maquina_das_setas_nao_le_tres_lados`); nem que a passagem da fórmula à sua forma de setas e nomes esteja escrita na fita: "
     "a escrita de três lados com relógio é a de Cook–Levin seguida da escrita pelo circuito (`a_escrita_de_tres_lados`). Não diz "
     "que as três dobras decidam na fita: o feixe soma 2^n pesos, e escrever na fita, com relógio polinomial e recebendo só a "
     "fórmula, o bit que essa leitura dá é a mesma fronteira (`as_tres_dobras_na_fita_e_a_fronteira`); nem que a identificação do "
     "corte com o passo 1 − β, da borda com os Nomes e do toro com o cubo das palavras seja teorema: é a leitura do módulo [ONTO]. "
     "Não diz que cumprir uma fração das cláusulas decida: o ótimo não é o Nome (`o_otimo_nao_e_o_nome`), e decidir se o ótimo chega "
     "a uma fração fixa é decidir o Nome (`o_limiar_e_o_nome`); nem que haja procedimento polinomial com moeda que ache o Nome: a "
     "conta da repetição supõe os lances (`a_repeticao_apaga_o_erro`); nem que acerto médio numa amostra seja decisão "
     "(`o_acerto_medio_depende_da_amostra`). Não diz que as equivalências das seções 5 a 8 habitem a fronteira: elas a reescrevem;"],
]

# ---------------------------------------------------------------- EN
SETAS_EN = (
    "- **The arrows with the names, on the tape, with a clock** (module `Fronteira418.AsSetasComOsNomes`): with the arrows and the "
    "names of the stone of the machine, the form with the names of a formula (`formaComNomes`: the arrows of the formula with the "
    "three clauses of each name) has at most three sides in every clause (`as_setas_com_os_nomes_tem_ate_tres_lados`, with "
    "`o_nome_tem_ate_tres_lados` and `os_nomes_tem_ate_tres_lados`); there is a Mathlib tape machine, from the tape to the tape, "
    "with a polynomial clock, that takes every formula to a formula of at most three sides that has a Name if and only if the "
    "given one has (`a_escrita_de_tres_lados`: the Cook–Levin reduction of the embedded CLRS-Lean library followed by the writing "
    "through the circuit, which gives a name to each gate; its names are not those of `paresDe`); reading the arrows together with "
    "the names, on the tape, with a clock, is there being a polynomial machine that, receiving only the formula, answers "
    "`decideSAT` on every formula of at most three sides (`LeSetasComNomes`), and that is the same as `AFronteira` "
    "(`ler_as_setas_com_os_nomes_e_a_fronteira`, with `a_fronteira_le_as_setas_com_os_nomes` and "
    "`quem_le_as_setas_com_os_nomes_habita_a_fronteira`); whoever reads three sides reads every form with the names "
    "(`quem_le_tres_lados_le_as_formas_com_nomes`) [REAL]. Wall: the machine of the arrows, which has a polynomial clock and reads "
    "the sense of every formula of at most two sides, answers that there is no Name on a formula of three sides that has a Name, "
    "and on its form with the names (`duplaSobXZero`, `a_maquina_das_setas_nao_le_os_nomes`); it does not read three sides "
    "(`a_maquina_das_setas_nao_le_tres_lados`), and the step from two to three sides is the whole frontier "
    "(`de_dois_a_tres_lados`) [REAL]. Limit: the equivalence is with the reading of every formula of at most three sides; the "
    "passage from the formula to its form with the names of `paresDe` is not written on the tape in this module; reading the "
    "arrows together with the names is not an open point beside `AFronteira`: it is `AFronteira`, which stays [OPEN].")

CASA_EN = (
    "- **The pigeonhole outside the logarithmic bucket** (module `PombosNaFita418.ACasaForaDoBalde`): on the input of the true "
    "pigeonhole, without the diagonal, with b + 1 pigeons and b holes (`aEntradaDosPombos`), the number of holes does not exceed "
    "the length L of the input (`os_buracos_cabem`); for every exponent c there is a b on which that formula has no induced width "
    "w, in the order of the letters, with 2^(w+1) ≤ L^c (`a_casa_nao_mora_no_balde_logaritmico`), and so, for every c, there is a "
    "pigeonhole that is not a formula of the bucket of logarithmic width of exponent c (`a_casa_fora_do_balde`, with "
    "`LarguraLogaritmica`) [REAL]: the theorem that puts logarithmic width in P on the tape (`a_largura_logaritmica_esta_em_P`, "
    "section 5) does not cover, with one fixed exponent, the whole family. The proof joins the bound on the lists by the width "
    "(`a_sombra_da_maquina_pela_largura`) and the wall of the lists (`a_maior_rodada_nao_e_polinomial`). Limit: it is the width in "
    "the order of the letters of this machine; it is not Haken's bound (1985), which is [KNOWN] and is not typed in the kernel; on "
    "that family the bit is constant (`PHP_insatisfativel`) and is decided by another route, which does not touch `AFronteira`, "
    "which stays [OPEN].")

DOBRAS_EN = (
    "- **The three folds: the cuts, the torus and the half-time** (module `Fronteira418.AsTresDobras`): the weight of a word after "
    "k cuts of factor r is r raised to k times the number of clauses it violates (`peso`, over `custoCNF`, in the kernel from "
    "before); the cuts form a semigroup (`os_cortes_sao_semigrupo`), on the words of cost zero the cut removes nothing "
    "(`na_borda_o_corte_nao_tira`), and outside them, with 0 ≤ r ≤ 1, the weight after k cuts is at most r^k "
    "(`fora_da_borda_o_corte_tira`); the cube of the words has 2^n points, and the beam is the sum of the weights of all of them "
    "(`o_toro_tem_dois_a_n_pontos`, `o_toro_num_tempo`); the half-time ln 2/β halves (`meioTempo`, `o_meio_tempo_divide_ao_meio`), "
    "and with n + 1 half-times of cuts, that is, (n + 1)·ln 2 ≤ β·k, one has 2^n·(1 − β)^k < 1 (`os_meios_tempos_em_cortes`, "
    "`o_meio_tempo_paga_a_entropia`); then, for every rate β with 0 < β ≤ 1, the beam of factor 1 − β is at least 1 if and only if "
    "there is a Name, and its integer part is the number of Names (`as_tres_dobras`) [REAL]. Wall: the reading that compares the "
    "beam with 1 is right on every formula of n letters if and only if 2^n·r^k < 1 (`o_meio_tempo_e_exato`); with fewer cuts, the "
    "empty clause, which has no Name, passes the reading (`sem_a_entropia_paga_a_leitura_erra`) [REAL]. Wall of the tape: the beam "
    "sums 2^n weights; writing on the tape, with a polynomial clock and receiving only the formula, the bit that this reading "
    "gives is the same as `AFronteira` (`as_tres_dobras_na_fita_e_a_fronteira`, which is `a_hipotese_na_fita_e_a_fronteira`, of the "
    "module `OPrecoDoReconhecimento`, in the kernel from before) [REAL]. That the cut is the step 1 − β on each violated clause, "
    "that the edge is the Names, that the torus is the cube of the words and that each half-time records one bit of entropy is the "
    "reading of the module [ONTO]; the number of cuts is linear in n, and the tape cost of reading the torus in one time is the "
    "frontier; `AFronteira` stays [OPEN].")

OTIMO_EN = (
    "- **The optimum and the perfect: the fraction of the clauses and the probability of success** (module "
    "`Fronteira418.OOtimoEOPerfeito`): counting the clauses that a reading fulfils, with the same count as the verifier of the tape "
    "(`satisfeitas`, `tudo_cumprido`), on a formula without an empty clause one of the two constant readings fulfils at least half "
    "of the clauses (`a_metade_e_garantida`); for every fraction a/b smaller than one there is a formula without a Name with a "
    "reading that fulfils at least a/b of the clauses (`o_otimo_nao_e_o_nome`; at 988/1000, "
    "`o_otimo_de_noventa_e_oito_e_oito_nao_e_o_nome`); for 0 < a ≤ b, the padded formula, with a copies of the formula and "
    "(b − a)·m empty clauses, m being the number of clauses (`acolchoa`, of b·m clauses, `comprimento_acolchoa`), has a reading "
    "that fulfils at least a/b of its clauses if and only if the formula has a Name (`o_limiar_e_o_nome`; at 988/1000, "
    "`o_limiar_de_noventa_e_oito_e_oito`), and the bit of that threshold is `decideSAT` (`o_bit_do_limiar_e_o_decideSAT`) [REAL]: "
    "deciding whether the optimum reaches a fixed fraction is deciding the Name. In a procedure with a coin, which proposes a "
    "reading for each throw of a finite type, the throw that passes the verifier of the tape gives a Name (`acha`, "
    "`sem_falso_positivo`); if, on a formula with a Name, at most 12 of every 1000 throws do not find, the answer of k throws "
    "(`repete`) is wrong on at most a fraction 2^(−6k) of the sequences of throws, and on a formula without a Name it is wrong on "
    "none (`a_repeticao_apaga_o_erro`, with `sem_nome_nunca_erra` and `as_falhas_caem`) [REAL, under the hypothesis on the "
    "throws]. Wall: the constant answer yes is right on 988 of 1000 formulas of one sample, the constant answer no is right on 988 "
    "of 1000 of another, and the bit changes between the empty formula and the empty clause (`o_acerto_medio_depende_da_amostra`) "
    "[REAL]: average success, without saying on which formulas, is not decision. Limit: no tape machine is written in this module, "
    "neither for the threshold nor for the repetition, and the writing of the padding on the tape is not typed; that guaranteeing "
    "in polynomial time more than 7/8 of the clauses on the formulas of three sides with a Name is already NP-hard (Håstad 2001) "
    "and that a polynomial procedure with a coin that finds the Name with a fixed chance puts NP in RP are [KNOWN] and are not "
    "typed in the kernel; the question with a coin is not `AFronteira`, which asks for a machine without a coin; `AFronteira` "
    "stays [OPEN].")

EN = [
    ["whether the reader of the mirror accepts every word is the same as `AFronteira`. Section 6 shows",
     "whether the reader of the mirror accepts every word is the same as `AFronteira`; and it shows that reading the arrows "
     "together with the names, on the tape and with a polynomial clock, is the frontier itself: every form of arrows and names has "
     "at most three sides, answering in that way the sense of every formula of at most three sides is the same as `AFronteira`, "
     "and the machine of the arrows reads two sides and does not read three. Section 6 shows"],
    ["whoever inhabits the frontier does not hold that shadow written in full. Section 7 shows",
     "whoever inhabits the frontier does not hold that shadow written in full; and it shows that this pigeonhole does not fit in a "
     "bucket of logarithmic width with a fixed exponent: for every exponent c there is a number of holes on which the formula has "
     "no induced width w, in the order of the letters, with 2^(w+1) ≤ L^c. Section 7 shows"],
    ["producing it in polynomial time from the formula alone stays [OPEN]. Section 9 measures",
     "producing it in polynomial time from the formula alone stays [OPEN]; it also shows the three folds, in which, with n + 1 "
     "half-times of cuts, the beam is at least 1 if and only if there is a Name, and writing on the tape the bit of that reading is "
     "the frontier; and the optimum and the perfect: fulfilling a fraction of the clauses is not having a Name, deciding whether "
     "the optimum reaches a fixed fraction is deciding the Name, and the repetition of a procedure with a coin erases the error "
     "under the hypothesis on the throws. Section 9 measures"],
    ["no statement says which list of names keeps the following deaths from growing, and a tape machine that reads the arrows "
     "together with the names, with a clock, has no term; `AFronteira` stays [OPEN].",
     "no statement says which list of names keeps the following deaths from growing; reading the arrows together with the names, "
     "on the tape, with a polynomial clock and receiving only the formula, is the frontier itself "
     "(`ler_as_setas_com_os_nomes_e_a_fronteira`, in the item of the arrows with the names, below); `AFronteira` stays [OPEN]."],
    ["The mirror swaps the question “there is an accepted word” for the question “every word is accepted” at no cost, and for that "
     "reason does not make it cheaper; `AFronteira` stays [OPEN].",
     "The mirror swaps the question “there is an accepted word” for the question “every word is accepted” at no cost, and for that "
     "reason does not make it cheaper; `AFronteira` stays [OPEN]." + NL + SETAS_EN],
    ["- **The steps of the machine of the deaths** (module `PombosNaFita418.OsPassosDaMaquinaDasMortes`):",
     CASA_EN + NL + "- **The steps of the machine of the deaths** (module `PombosNaFita418.OsPassosDaMaquinaDasMortes`):"],
    ["(`exhaustive_obstruction`, `grid_exhaustive_obstruction`) [REAL]. The hypotheses for a real machine stay [OPEN].",
     "(`exhaustive_obstruction`, `grid_exhaustive_obstruction`) [REAL]. The hypotheses for a real machine stay [OPEN]."
     + NL + DOBRAS_EN + NL + OTIMO_EN],
    ["`com_nome_todo_multiplicador_e_otimo`); a tape machine that reads the arrows together with the names, with a clock, has no "
     "term, and `AFronteira` stays [OPEN].",
     "`com_nome_todo_multiplicador_e_otimo`); reading the arrows together with the names, on the tape, with a polynomial clock and "
     "receiving only the formula, is the frontier itself (`ler_as_setas_com_os_nomes_e_a_fronteira`, section 5), and `AFronteira` "
     "stays [OPEN]."],
    ["accepts every word that has the letters of the code (`a_tautologia_do_espelho_e_a_fronteira`); writing in that way the "
     "formula with a right reader gives it",
     "accepts every word that has the letters of the code (`a_tautologia_do_espelho_e_a_fronteira`); so is answering in that way "
     "the sense of every formula of at most three sides, and with them that of every form of arrows and names "
     "(`ler_as_setas_com_os_nomes_e_a_fronteira`); writing in that way the formula with a right reader gives it"],
    ["recognized by its exact writing when there are fewer holes than pigeons (`a_familia_PHP_na_fita`). A recognizer on the tape "
     "that is safe",
     "recognized by its exact writing when there are fewer holes than pigeons (`a_familia_PHP_na_fita`). The step from two to "
     "three sides is the whole frontier: the machine of the arrows, with a polynomial clock, reads the sense of every formula of "
     "at most two sides and does not read three, and reading three sides with a polynomial clock is `AFronteira` "
     "(`de_dois_a_tres_lados`). A recognizer on the tape that is safe"],
    ["the digit of the response, the trace, the integer image of the partition [OPEN].",
     "the digit of the response, the trace, the integer image of the partition, the beam of the three folds [OPEN]."],
    ["there is no polynomial bound on the largest shadow of this machine, in the length, for every formula. It is the wall of this "
     "machine, in its order of the letters;",
     "there is no polynomial bound on the largest shadow of this machine, in the length, for every formula; and this pigeonhole "
     "does not fit in a bucket of logarithmic width with a fixed exponent: for every exponent c there is a number of holes on "
     "which the formula has no induced width w, in the order of the letters, with 2^(w+1) ≤ L^c "
     "(`a_casa_nao_mora_no_balde_logaritmico`, `a_casa_fora_do_balde`) [REAL]. It is the wall of this machine, in its order of the "
     "letters;"],
    ["and the equality of NP and coNP (Cook–Reckhow 1979) [OPEN].",
     "and the equality of NP and coNP (Cook–Reckhow 1979) [OPEN]; and there being a polynomial procedure with a coin that finds "
     "the Name, with a fixed chance, on every formula with a Name, which would put NP in RP [KNOWN] and is not `AFronteira`, which "
     "asks for a machine without a coin [OPEN]: in the kernel there is the count of the repetition, under the hypothesis on the "
     "throws (`a_repeticao_apaga_o_erro`)."],
    ["who is the Father and who is the Son is the reading of section 14. It does not say that the equivalences of sections 7 and 8 "
     "inhabit the frontier: they rewrite it;",
     "who is the Father and who is the Son is the reading of section 14. It does not say that reading the arrows together with the "
     "names is an open point beside the frontier: it is the frontier (`ler_as_setas_com_os_nomes_e_a_fronteira`); nor that the "
     "machine of the arrows reads three sides (`a_maquina_das_setas_nao_le_tres_lados`); nor that the passage from the formula to "
     "its form of arrows and names is written on the tape: the writing of three sides with a clock is that of Cook–Levin followed "
     "by the writing through the circuit (`a_escrita_de_tres_lados`). It does not say that the three folds decide on the tape: the "
     "beam sums 2^n weights, and writing on the tape, with a polynomial clock and receiving only the formula, the bit that this "
     "reading gives is the same frontier (`as_tres_dobras_na_fita_e_a_fronteira`); nor that the identification of the cut with the "
     "step 1 − β, of the edge with the Names and of the torus with the cube of the words is a theorem: it is the reading of the "
     "module [ONTO]. It does not say that fulfilling a fraction of the clauses decides: the optimum is not the Name "
     "(`o_otimo_nao_e_o_nome`), and deciding whether the optimum reaches a fixed fraction is deciding the Name "
     "(`o_limiar_e_o_nome`); nor that there is a polynomial procedure with a coin that finds the Name: the count of the repetition "
     "supposes the throws (`a_repeticao_apaga_o_erro`); nor that average success on a sample is decision "
     "(`o_acerto_medio_depende_da_amostra`). It does not say that the equivalences of sections 5 to 8 inhabit the frontier: they "
     "rewrite it;"],
]


def confere(nome, caminho, trocas):
    txt = open(caminho, "rb").read().decode("utf-8")
    ruins = []
    for k, (velho, novo) in enumerate(trocas):
        c = txt.count(velho)
        if c != 1:
            ruins.append((k, c, velho[:90]))
        assert velho != novo and "\u00ab" not in novo and "\u00bb" not in novo, k
    for r in ruins:
        print("  %s: troca %d ocorre %d vez(es): %s" % (nome, r[0], r[1], r[2]))
    return not ruins


ok_pt = confere("PT", pt_p, PT)
ok_en = confere("EN", en_p, EN)
assert len(PT) == len(EN)
if not (ok_pt and ok_en):
    sys.exit(2)
os.makedirs(out_d, exist_ok=True)
for nome, trocas in (("troca_pagina_pt_R21.json", PT), ("troca_pagina_en_R21.json", EN)):
    p = os.path.join(out_d, nome)
    assert not os.path.exists(p), p
    open(p, "wb").write((json.dumps(trocas, ensure_ascii=False, indent=1) + NL).encode("utf-8"))
    print("%s: %d trocas, %d B" % (nome, len(trocas), os.path.getsize(p)))
