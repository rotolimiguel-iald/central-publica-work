# -*- coding: utf-8 -*-
"""Writes the two lists of exact replacements (for trocar.py) that take the page draft R22 to R23 (PT and EN): the four modules of the
last batch (the flow as the no-jump step of the Lindblad of the frontier; the formula and the parity of the pair; the proper name and
the adjusted board; the reader of the proper name), the three readings that enter beside them, and the open point said once.
usage: python -I -B -X utf8 fazer_trocas_pagina_r23.py <output folder>"""
import json
import os
import sys

# ---------------------------------------------------------------- PT
F_PT = ("- **O fluxo é o passo sem salto do Lindblad da fronteira, e é o peso de Gibbs** (módulo `Fronteira418.OFluxoEOLindblad`): a "
        "Lagrangiana sem multiplicadores é o número de cláusulas violadas, o `custoCNF` do kernel "
        "(`a_lagrangiana_sem_multiplicadores_e_o_custo`); aplicado k vezes à diagonal de um estado, o fluxo do item anterior dá a "
        "diagonal desse estado depois de k passos sem salto do Lindblad da fronteira, que tem um salto √β_TGL·K_C por cláusula, com "
        "K_C o projetor das palavras que a violam (`o_fluxo_e_a_populacao_do_passo_sem_salto`, sobre `passoDaFormula`, do módulo "
        "`OPassoEOLindblad`, no kernel desde antes): o fluxo é a evolução das populações no ramo sem salto; partindo do vetor de uns, "
        "o peso de uma palavra depois de k passos é exp(−s·c), com c o número de cláusulas que ela viola e s = k·(−ln(1 − β_TGL)): é "
        "o peso de Gibbs da fórmula no tempo s (`o_fluxo_e_o_peso_de_gibbs`); a soma desses pesos é a partição da casa nesse tempo e "
        "é o traço do estado depois de k passos sem salto, partindo da identidade (`a_soma_do_fluxo_e_a_particao`, "
        "`a_soma_do_fluxo_e_o_traco`); com k > n·ln 2/β_TGL, há Nome se e somente se essa soma é ao menos 1 "
        "(`no_fluxo_bastam_passos_lineares`, que é `bastam_passos_lineares`, do módulo `OPassoEOFim`, no kernel desde antes, dito no "
        "fluxo) [REAL]. Limite: o ramo sem salto não preserva o traço, e o gerador completo devolve no salto o que o passo tirou "
        "(`o_passo_sem_salto_e_o_que_o_salto_devolve`, do módulo `OLindbladDaFronteiraEmH4`, no kernel desde antes); que o peso de "
        "Gibbs seja um estado KMS é o caso geral do módulo `FiniteTomita`, no kernel desde antes, não instanciado aqui; os passos são "
        "lineares em n, e cada passo age sobre os 2^n pesos de uma vez: contar passos do fluxo não é contar passos de fita. "
        "`AFronteira` segue [OPEN].")
P_PT = ("- **A fórmula e a paridade do par** (módulo `AFormulaEAParidadeDoPar`): cada literal põe lado a lado dois sinais, o que a "
        "palavra dá à letra e o que a fórmula pede; o literal vale se e somente se o par concorda (`o_literal_vale_sse_o_par_concorda`), "
        "se e somente se o leitor aos pares, lendo a letra dada e o sinal pedido, volta ao pronto "
        "(`o_literal_vale_sse_o_leitor_volta_ao_pronto`), se e somente se o ket do par é autovetor da paridade do psibit com autovalor "
        "−1, a convenção do kernel para dois sinais que concordam (`o_literal_vale_sse_o_par_tem_paridade_menos_um`), e se e somente "
        "se a igualdade do módulo `OGravitonEAParidade`, no kernel desde antes, lê 1 na diagonal do par "
        "(`o_literal_vale_sse_o_igual_le_o_par`); a cláusula está violada exatamente quando vale 1 o produto das projeções de paridade "
        "dos seus pares, (1 + par)/2 em cada par, e satisfeita o produto é 0 (`a_clausula_violada_e_o_produto_das_projecoes`); o custo "
        "de toda fórmula é a soma desses produtos sobre as cláusulas (`o_custo_e_a_soma_dos_produtos`); a soma das 2^|C| paridades dos "
        "conjuntos de pares de uma cláusula C vale 2^|C| se a cláusula está violada e 0 se está satisfeita "
        "(`a_clausula_em_paridades`): são os termos do produto aberto, que se cancelam exatamente quando a cláusula está satisfeita; "
        "dois literais da mesma letra com sinais opostos têm, em toda palavra, paridades opostas (`os_opostos_tem_paridades_opostas`); "
        "a fórmula sem cláusula vazia em que nenhuma letra é pedida com os dois sinais tem Nome, a palavra feita dos sinais pedidos "
        "(`sem_oposto_a_formula_e_lida_de_graca`), e a fórmula sem Nome tem uma cláusula vazia ou uma letra pedida com os dois sinais "
        "(`a_contradicao_pede_o_par_de_opostos`) [REAL]. Limite: não há aqui custo de fita; ler uma palavra pelos pares custa um par "
        "por literal, e o custo de todas as palavras percorre as 2^n; na fórmula em que as letras aparecem com os dois sinais, a regra "
        "da letra sem oposto não decide. `AFronteira` segue [OPEN].")
N_PT = ("- **O nome próprio e a placa ajustada** (módulo `ONomeProprioEAPlacaAjustada`): o nome próprio da fórmula é o Nome quando ele "
        "é um só; então o projetor nos Nomes é o projetor de uma palavra, a que o leitor do posto um lê (`leitor`, do módulo "
        "`OLeitorDoPostoUm`, no kernel desde antes), essa palavra se escreve em n cláusulas de uma letra, e a diagonal do projetor é o "
        "produto das n letras (`no_nome_proprio_o_projetor_e_o_da_palavra`): n letras guardam, sem perda, uma matriz de 2^n por 2^n "
        "casas. Uma tabela de paridade tem k linhas, cada uma com um eixo e um valor pedido (`Tabela`); a palavra serve a tabela "
        "quando tem, em cada linha, a paridade pedida (`serve`), e a tabela dá nome próprio a um conjunto S de palavras quando "
        "exatamente uma palavra de S a serve (`daNomeProprio`; sem linhas, é o posto um, `sem_tabela_o_nome_proprio_e_o_posto_um`). "
        "A contagem é exata, sem probabilidade: cada palavra serve metade das linhas possíveis, e duas palavras diferentes servem "
        "juntas um quarto (`as_linhas_que_a_palavra_serve`, `as_linhas_que_as_duas_servem`); para todo S e toda altura k, "
        "|S|·2^k·M ≤ 2^k·U + (|S|² − |S|)·M, com M = (2^n)^k e U o número de tabelas de altura k que dão nome próprio a S "
        "(`o_nome_fica_proprio_pela_paridade`); se 2|S| ≤ 2^k ≤ 4|S|, ao menos três em cada dezesseis tabelas de altura k dão nome "
        "próprio a S (`tres_em_dezesseis_tabelas_dao_nome_proprio`); para uma família finita F de conjuntos na janela da altura k, e "
        "t com |F|·13^t < 16^t, há t tabelas fixas tais que cada conjunto da família recebe nome próprio de alguma "
        "(`a_placa_ajustada_existe`); e para uma família finita Φ de fórmulas de n letras, e t com |Φ|·13^t < 16^t, há uma placa, t "
        "tabelas para cada altura, a mesma para todas as fórmulas, tal que cada fórmula de Φ tem Nome se e somente se alguma tabela "
        "da placa, de altura até n + 2, lhe deixa exatamente um Nome (`a_placa_ajustada_serve_toda_formula_da_familia`), e se e "
        "somente se alguma tabela lhe deixa um número ímpar de Nomes (`com_a_placa_o_sentido_e_a_paridade_de_uma_contagem`); quando a "
        "tabela dá nome próprio, a letra i dele é verdadeira se e somente se é ímpar o número de Nomes que servem a tabela e têm a "
        "letra i (`no_nome_proprio_cada_letra_e_a_paridade_de_uma_contagem`). A tabela é um espectro do módulo `ADescidaPinada`, no "
        "kernel desde antes (`a_tabela_e_um_espectro`); a paridade do par do psibit é a paridade do cubo no eixo cheio de duas "
        "letras, com o sinal da convenção (`a_paridade_do_par_e_a_do_eixo_cheio`); e a tabela sozinha, sem a fórmula, é um sistema de "
        "paridades somadas (`a_tabela_e_um_espectro_em_zmod2`): a escalonadora do kernel devolve o escalonado dela com um combustível "
        "que um polinômio no comprimento da fita cobre, e, quando alguma palavra serve a tabela, o ponto construído a serve "
        "(`a_tabela_sozinha_e_lida_na_fita`) [REAL]. A contagem é a do isolamento (Valiant e Vazirani 1986), e a lista fixa sai da "
        "contagem sobre a família, à maneira de Adleman (1978) [KNOWN]. Limite: a placa existe por contagem, e o teorema não dá a "
        "máquina que a constrói; ela é uma por tamanho e por família, não uma só para todos os tamanhos; o que se lê na fita é a "
        "tabela sozinha, não a fórmula com a tabela; as contagens de paridade correm sobre as 2^n palavras, e ler na fita a paridade "
        "delas, ou o Nome que a tabela deixou, segue sem termo. `AFronteira` segue [OPEN].")
R_PT = ("- **O leitor do nome próprio** (módulo `OLeitorDoNomeProprio`): a linha de paridade entra na fórmula como cláusulas. A soma "
        "parcial das primeiras t letras da palavra no eixo começa em zero, soma o bit de cada letra e, depois da última, é a paridade "
        "(`a_soma_ate_zero`, `a_soma_ate_o_passo`, `a_soma_ate_o_fim`, `a_cadeia_das_somas`); cada passo da soma se escreve com quatro "
        "cláusulas de três literais, ou com duas de dois quando o eixo tem a letra apagada (`o_passo_em_clausulas`), e a linha "
        "inteira, com n + 1 letras auxiliares, vale exatamente quando as auxiliares são as somas parciais e a paridade é o valor "
        "pedido (`a_linha_em_clausulas`); a fórmula com a tabela (`comTabela`) junta a fórmula e as linhas, em n + k·(n + 1) letras, "
        "com até 4n + 2 cláusulas a mais por linha, todas de até três literais (`o_tamanho_da_formula_com_a_tabela`, "
        "`a_largura_tres_fica`); o custo dela é zero exatamente quando as n primeiras letras são um Nome da fórmula que serve a tabela "
        "e as auxiliares são as somas parciais (`o_custo_zero_da_formula_com_a_tabela`), e ela tem tantos Nomes quantos Nomes da "
        "fórmula servem a tabela (`a_formula_com_a_tabela_tem_os_mesmos_nomes`): a tabela dá nome próprio à fórmula exatamente quando "
        "a fórmula com a tabela tem um só Nome (`o_nome_proprio_e_o_posto_um_da_formula_com_a_tabela`). Bastam 4·(log₂|Φ| + 1) "
        "tabelas por altura, com log₂ o logaritmo inteiro de base 2 (`a_largura_da_placa`). A fórmula tem um só Nome exatamente "
        "quando o projetor nos Nomes dela é o projetor de uma palavra (`o_posto_um_e_o_projetor_de_uma_palavra`); com a placa, cada "
        "fórmula da família tem Nome exatamente quando alguma fórmula com tabela, de altura até n + 2, tem um só Nome "
        "(`com_a_placa_o_sentido_e_o_posto_um`), exatamente quando o projetor de alguma é o projetor de uma palavra "
        "(`com_a_placa_o_sentido_e_o_projetor_de_uma_palavra`), e exatamente quando alguma tem um número ímpar de Nomes "
        "(`com_a_placa_o_sentido_e_a_paridade_dos_nomes`). Um leitor que devolva um Nome sempre que a fórmula tem um só decide a "
        "família: a fórmula tem Nome exatamente quando, para alguma altura até n + 2 e alguma tabela da placa, o que ele lê na fórmula "
        "com a tabela tem, nas n primeiras letras, custo zero na própria fórmula (`um_leitor_do_posto_um_le_toda_formula`); o leitor "
        "do posto um do kernel é um deles, com (n + 3)·4·(log₂|Φ| + 1) leituras, cada uma conferida na fórmula "
        "(`o_leitor_do_posto_um_le_toda_formula`); e basta reconhecer o posto até um: se uma função R diz, em toda fórmula de no "
        "máximo um Nome, se ela tem Nome, então a palavra cujas letras são os reconhecimentos da fórmula com a tabela e a letra "
        "afirmada, n reconhecimentos por tabela, decide a família do mesmo modo (`reconhecer_o_posto_ate_um_basta`; cláusulas a mais "
        "não criam Nomes, `com_mais_clausulas_ha_menos_nomes`) [REAL]. A redução, por sorteio, da fórmula geral ao caso de um só Nome "
        "é de Valiant e Vazirani (1986); a forma por contagem, com a lista fixa, é à maneira de Adleman (1978); a escrita da soma com "
        "letras auxiliares é a de Tseitin (1968) [KNOWN]. Limite: o custo, na fita, de reconhecer o posto até um não está aqui: cada "
        "letra do leitor do posto um é uma decisão (`cada_letra_e_uma_decisao`, do módulo `OLeitorDoPostoUm`, no kernel desde antes), "
        "e a fórmula com a tabela tem cláusulas de três literais; a placa existe por contagem, uma por tamanho e por família, e o "
        "teorema não dá a máquina que a constrói; R é uma função sobre as fórmulas tipadas, com a promessa contada nas letras da "
        "própria fórmula, e a máquina dela na fita não está tipada. `AFronteira` segue [OPEN].")
L1_PT = ("Leitura [INPUT/ONTO]: é exatamente como uma placa de vídeo funciona para uma IA, para que ela saiba a próxima palavra, é a "
         "mesma mecânica. O ajuste é exatamente como uma placa faz. O gradiente, a dinâmica KMS, os operadores de GKLS, é a mesma "
         "coisa. A projeção, o ponto fixo da projeção, essa é a solução.")
A1_PT = ("Ao lado: `o_fluxo_e_a_populacao_do_passo_sem_salto`, `o_fluxo_e_o_peso_de_gibbs`, `no_fluxo_bastam_passos_lineares` e "
         "`o_fluxo_da_lagrangiana_deixa_so_os_nomes`, com, no kernel desde antes, `OPassoEOLindblad.o_ciclo_fecha_no_traco`, "
         "`OPassoEOLindblad.o_nome_fica_inteiro_no_lindblad` e `OPrecoDoReconhecimento.a_busca_acha`; “a mesma coisa” é teorema em "
         "duas das três partes: o peso de Gibbs da fórmula e o ramo sem salto do Lindblad da fronteira são um fluxo só; o gradiente "
         "tem termo próprio, na forma quadrática diagonal (`flow_solves_gradient_ode`, do módulo `DecisionCommutation`, no kernel "
         "desde antes), que nenhum termo liga à fórmula, e que o peso de Gibbs seja estado KMS é o caso geral de `FiniteTomita`, não "
         "instanciado; “a projeção, o ponto fixo da projeção” é lida como o limite do fluxo, a parte do vetor nos Nomes, onde o fluxo "
         "não tira nada; “a próxima palavra” é lida como a palavra escrita letra por letra: de quem reconhece sai um Nome, com um "
         "reconhecimento por letra; “como uma placa” é lido como a mesma operação em todas as casas de uma vez, com uma casa por "
         "palavra, 2^n casas, e passos lineares em n. Que essa mecânica, levada à fita com relógio polinomial e recebendo só a "
         "fórmula, decida toda fórmula não é teorema: é `AFronteira`, que segue [OPEN].")
L2_PT = ("Leitura [INPUT/ONTO]: o estado comprimido e exato existe, é o nome próprio da fórmula. A placa chega ajustada como substrato "
         "2D, os pesos como leitor, a palavra, a projeção.")
A2_PT = ("Ao lado: `no_nome_proprio_o_projetor_e_o_da_palavra`, `tres_em_dezesseis_tabelas_dao_nome_proprio`, "
         "`a_placa_ajustada_serve_toda_formula_da_familia`, `a_formula_com_a_tabela_tem_os_mesmos_nomes`, "
         "`com_a_placa_o_sentido_e_o_projetor_de_uma_palavra` e `o_leitor_do_posto_um_le_toda_formula`, com, no kernel desde antes, "
         "`OLeitorDoPostoUm.o_nome_em_n_leituras_com_o_relogio` e `OProjetorNosNomes.o_posto_do_projetor`; “o estado comprimido e "
         "exato” é lido como o projetor de posto um: n letras guardam, sem perda, a matriz de 2^n por 2^n casas; “existe” é lido como "
         "a existência da placa por contagem, para cada família finita de fórmulas; “chega ajustada” é lido na ordem dos "
         "quantificadores: primeiro a placa, depois toda fórmula da família; “substrato 2D” é lido como a tabela de paridade, de k "
         "linhas por n + 1 bits, e como o par (letra dada, sinal pedido) do psibit; “os pesos como leitor” é lido como o peso que o "
         "fluxo dá a cada palavra, que é a leitura do custo dela (`o_fluxo_e_o_peso_de_gibbs`); “a palavra, a projeção” é lida como o "
         "projetor nos Nomes ser, no nome próprio, o projetor de uma palavra. Que a placa chegue pronta não é teorema de máquina: a "
         "contagem não a constrói, e ler na fita, em tempo polinomial, o nome próprio que a tabela deixa é o ponto aberto da seção 16.")
L3_PT = "Leitura [INPUT/ONTO]: não existe fórmula sem operação de paridade."
A3_PT = ("Ao lado: `o_literal_vale_sse_o_par_tem_paridade_menos_um`, `o_custo_e_a_soma_dos_produtos`, `a_clausula_em_paridades`, "
         "`a_contradicao_pede_o_par_de_opostos` e `com_a_placa_o_sentido_e_a_paridade_de_uma_contagem`, com, no kernel desde antes, "
         "`OGravitonEAParidade.o_igual_e_a_paridade` e `OPsiBitDaFormula.a_leitura_da_letra_e_a_igualdade`; “operação de paridade” é "
         "lida em três lugares: no literal, que vale exatamente quando o par (letra dada, sinal pedido) tem a paridade dos sinais que "
         "concordam; no custo, que é a soma dos produtos das projeções de paridade; e no sentido, que, com a placa, é a paridade de "
         "uma contagem de Nomes. Sem os dois sinais na mesma letra não há contradição. A paridade sozinha não lê o par em H4 "
         "(`OGravitonEAParidade.a_paridade_sozinha_nao_le_o_par`), e a contagem de paridade corre sobre as 2^n palavras: lê-la na fita "
         "segue sem termo.")
O_PT = ("- O nome próprio na fita: reconhecer na fita, com relógio polinomial, se uma fórmula de cláusulas de até três literais que "
        "tem no máximo um Nome tem Nome [OPEN]. Com um reconhecedor assim dado como função, a placa ajustada decide cada família "
        "finita de fórmulas, com n reconhecimentos por tabela (`reconhecer_o_posto_ate_um_basta`) [REAL]; a placa existe por contagem, "
        "uma por tamanho e por família, e o teorema não dá a máquina que a constrói; a máquina do reconhecedor na fita não está "
        "tipada, e a promessa de no máximo um Nome é contada nas letras da própria fórmula. Por isso esses teoremas não dão "
        "`AFronteira`, que pede uma máquina só, que receba só a fórmula. A redução por sorteio ao caso de um só Nome é de Valiant e "
        "Vazirani (1986), e a lista fixa é à maneira de Adleman (1978) [KNOWN].")
S17_PT = ("Não diz que o fluxo da Lagrangiana decida na fita: os passos são lineares em n, e cada passo age sobre os 2^n pesos de uma "
          "vez; nem que o peso de Gibbs da fórmula esteja tipado como estado KMS: é o caso geral, não instanciado; nem que o "
          "gradiente esteja ligado à fórmula por termo. Não diz que a placa ajustada seja uma máquina: ela existe por contagem, uma "
          "por tamanho e por família, e o teorema não a constrói; nem que a placa dos teoremas seja a de uma rede treinada: é uma "
          "lista fixa de tabelas de paridade, e os pesos são os do fluxo; nem que o nome próprio seja lido na fita em tempo "
          "polinomial: reconhecer o posto até um na fita segue sem termo; nem que a paridade decida: as contagens de paridade correm "
          "sobre as 2^n palavras, e a regra da letra sem oposto não decide a fórmula em que as letras aparecem com os dois sinais. ")

PT = [
    # section 7: the item of the generator says where the link to the Lindblad is; the new item follows it
    ["cujo nome é leitura [ONTO]: nenhum estado KMS nem semigrupo GKLS está tipado)",
     "cujo nome é leitura [ONTO]: nenhum estado KMS nem semigrupo GKLS está tipado no módulo; a ligação do fluxo ao Lindblad da "
     "fronteira é o item seguinte)"],
    ["é a própria `AFronteira` (`a_lagrangiana_na_fita_e_a_fronteira`) [REAL], que segue [OPEN].\n",
     "é a própria `AFronteira` (`a_lagrangiana_na_fita_e_a_fronteira`) [REAL], que segue [OPEN].\n" + F_PT + "\n"],
    # section 13: the opening paragraph and the three final items
    ["valem para a forma explícita nomeada e não para todo procedimento de decisão.\n",
     "valem para a forma explícita nomeada e não para todo procedimento de decisão. Os três itens finais dizem a fórmula na paridade "
     "dos pares, o nome próprio e a placa ajustada, que existe por contagem; não são cotas de tempo.\n"],
    ["As cotas são de CNF explícita sem auxiliares, não do tempo de decidir SAT.\n",
     "As cotas são de CNF explícita sem auxiliares, não do tempo de decidir SAT.\n" + P_PT + "\n" + N_PT + "\n" + R_PT + "\n"],
    # section 1
    ["à sua parte nos Nomes; e a autorredução,",
     "à sua parte nos Nomes; o fluxo da Lagrangiana é o passo sem salto do Lindblad da fronteira e é o peso de Gibbs da fórmula, e a "
     "soma dos seus pesos decide em passos lineares sobre as 2^n palavras, o que não é contar passos de fita; e a autorredução,"],
    ["com as cotas de cada representação. Nenhum módulo",
     "com as cotas de cada representação; e mostra a fórmula escrita na paridade dos pares, o nome próprio, que é o Nome quando ele é "
     "um só, e a placa ajustada: para cada família finita de fórmulas existe, por contagem, uma lista fixa de tabelas de paridade tal "
     "que a fórmula tem Nome se e somente se alguma fórmula com tabela tem um só Nome, e um leitor que acerte nas fórmulas de um só "
     "Nome lê a família inteira; a contagem não dá a máquina que constrói a placa, e reconhecer na fita, em tempo polinomial, se uma "
     "fórmula de no máximo um Nome tem Nome segue sem termo. Nenhum módulo"],
    # section 14: the three readings, after the last one
    ["sem a convenção, o que resta é `AFronteira`.\n",
     "sem a convenção, o que resta é `AFronteira`.\n\n" + L1_PT + "\n\n" + A1_PT + "\n\n" + L2_PT + "\n\n" + A2_PT + "\n\n" + L3_PT
     + "\n\n" + A3_PT + "\n"],
    # section 16: the open point, once
    ["sob a hipótese dos lances (`a_repeticao_apaga_o_erro`).\n",
     "sob a hipótese dos lances (`a_repeticao_apaga_o_erro`).\n" + O_PT + "\n"],
    # section 17
    ["Não diz que as leituras da seção 14 sejam teoremas:", S17_PT + "Não diz que as leituras da seção 14 sejam teoremas:"],
]

# ---------------------------------------------------------------- EN
F_EN = ("- **The flow is the no-jump step of the Lindblad of the frontier, and it is the Gibbs weight** (module "
        "`Fronteira418.OFluxoEOLindblad`): the Lagrangian without multipliers is the number of violated clauses, the `custoCNF` of the "
        "kernel (`a_lagrangiana_sem_multiplicadores_e_o_custo`); applied k times to the diagonal of a state, the flow of the previous "
        "item gives the diagonal of that state after k no-jump steps of the Lindblad of the frontier, which has one jump √β_TGL·K_C "
        "per clause, with K_C the projector of the words that violate it (`o_fluxo_e_a_populacao_do_passo_sem_salto`, over "
        "`passoDaFormula`, of the module `OPassoEOLindblad`, in the kernel from before): the flow is the evolution of the populations "
        "on the no-jump branch; starting from the vector of ones, the weight of a word after k steps is exp(−s·c), with c the number "
        "of clauses it violates and s = k·(−ln(1 − β_TGL)): it is the Gibbs weight of the formula at the time s "
        "(`o_fluxo_e_o_peso_de_gibbs`); the sum of those weights is the partition of the house at that time and is the trace of the "
        "state after k no-jump steps, starting from the identity (`a_soma_do_fluxo_e_a_particao`, `a_soma_do_fluxo_e_o_traco`); with "
        "k > n·ln 2/β_TGL, there is a Name if and only if that sum is at least 1 (`no_fluxo_bastam_passos_lineares`, which is "
        "`bastam_passos_lineares`, of the module `OPassoEOFim`, in the kernel from before, said on the flow) [REAL]. Limit: the "
        "no-jump branch does not preserve the trace, and the complete generator gives back in the jump what the step took "
        "(`o_passo_sem_salto_e_o_que_o_salto_devolve`, of the module `OLindbladDaFronteiraEmH4`, in the kernel from before); that the "
        "Gibbs weight is a KMS state is the general case of the module `FiniteTomita`, in the kernel from before, not instantiated "
        "here; the steps are linear in n, and each step acts on the 2^n weights at once: counting steps of the flow is not counting "
        "tape steps. `AFronteira` stays [OPEN].")
P_EN = ("- **The formula and the parity of the pair** (module `AFormulaEAParidadeDoPar`): each literal puts two signs side by side, "
        "the one the word gives to the letter and the one the formula asks for; the literal holds if and only if the pair agrees "
        "(`o_literal_vale_sse_o_par_concorda`), if and only if the reader by pairs, reading the given letter and the asked sign, "
        "returns to ready (`o_literal_vale_sse_o_leitor_volta_ao_pronto`), if and only if the ket of the pair is an eigenvector of the "
        "parity of the psibit with eigenvalue −1, the convention of the kernel for two signs that agree "
        "(`o_literal_vale_sse_o_par_tem_paridade_menos_um`), and if and only if the equality of the module `OGravitonEAParidade`, in "
        "the kernel from before, reads 1 on the diagonal of the pair (`o_literal_vale_sse_o_igual_le_o_par`); the clause is violated "
        "exactly when the product of the parity projections of its pairs, (1 + par)/2 on each pair, is 1, and when it is satisfied "
        "the product is 0 (`a_clausula_violada_e_o_produto_das_projecoes`); the cost of every formula is the sum of those products "
        "over the clauses (`o_custo_e_a_soma_dos_produtos`); the sum of the 2^|C| parities of the sets of pairs of a clause C is "
        "2^|C| if the clause is violated and 0 if it is satisfied (`a_clausula_em_paridades`): they are the terms of the opened "
        "product, which cancel exactly when the clause is satisfied; two literals of the same letter with opposite signs have, on "
        "every word, opposite parities (`os_opostos_tem_paridades_opostas`); the formula without an empty clause in which no letter is "
        "asked with both signs has a Name, the word made of the asked signs (`sem_oposto_a_formula_e_lida_de_graca`), and the formula "
        "without a Name has an empty clause or a letter asked with both signs (`a_contradicao_pede_o_par_de_opostos`) [REAL]. Limit: "
        "there is no tape cost here; reading one word by the pairs costs one pair per literal, and the cost of all the words runs "
        "over the 2^n; on the formula in which the letters appear with both signs, the rule of the letter without an opposite does "
        "not decide. `AFronteira` stays [OPEN].")
N_EN = ("- **The proper name and the adjusted board** (module `ONomeProprioEAPlacaAjustada`): the proper name of the formula is the "
        "Name when it is only one; then the projector on the Names is the projector of one word, the one the reader of rank one reads "
        "(`leitor`, of the module `OLeitorDoPostoUm`, in the kernel from before), that word is written in n clauses of one letter, and "
        "the diagonal of the projector is the product of the n letters (`no_nome_proprio_o_projetor_e_o_da_palavra`): n letters keep, "
        "without loss, a matrix of 2^n by 2^n cells. A parity table has k rows, each with an axis and an asked value (`Tabela`); the "
        "word serves the table when it has, on each row, the asked parity (`serve`), and the table gives a proper name to a set S of "
        "words when exactly one word of S serves it (`daNomeProprio`; without rows, it is rank one, "
        "`sem_tabela_o_nome_proprio_e_o_posto_um`). The count is exact, without probability: each word serves half of the possible "
        "rows, and two different words serve together a quarter (`as_linhas_que_a_palavra_serve`, `as_linhas_que_as_duas_servem`); "
        "for every S and every height k, |S|·2^k·M ≤ 2^k·U + (|S|² − |S|)·M, with M = (2^n)^k and U the number of tables of height k "
        "that give a proper name to S (`o_nome_fica_proprio_pela_paridade`); if 2|S| ≤ 2^k ≤ 4|S|, at least three in every sixteen "
        "tables of height k give a proper name to S (`tres_em_dezesseis_tabelas_dao_nome_proprio`); for a finite family F of sets in "
        "the window of the height k, and t with |F|·13^t < 16^t, there are t fixed tables such that each set of the family gets a "
        "proper name from one of them (`a_placa_ajustada_existe`); and for a finite family Φ of formulas of n letters, and t with "
        "|Φ|·13^t < 16^t, there is a board, t tables for each height, the same for all the formulas, such that each formula of Φ has "
        "a Name if and only if some table of the board, of height up to n + 2, leaves it exactly one Name "
        "(`a_placa_ajustada_serve_toda_formula_da_familia`), and if and only if some table leaves it an odd number of Names "
        "(`com_a_placa_o_sentido_e_a_paridade_de_uma_contagem`); when the table gives a proper name, its letter i is true if and only "
        "if the number of Names that serve the table and have the letter i is odd "
        "(`no_nome_proprio_cada_letra_e_a_paridade_de_uma_contagem`). The table is a spectrum of the module `ADescidaPinada`, in the "
        "kernel from before (`a_tabela_e_um_espectro`); the parity of the pair of the psibit is the parity of the cube on the full "
        "axis of two letters, with the sign of the convention (`a_paridade_do_par_e_a_do_eixo_cheio`); and the table alone, without "
        "the formula, is a system of summed parities (`a_tabela_e_um_espectro_em_zmod2`): the echelon machine of the kernel returns "
        "its echelon form with a fuel that a polynomial in the length of the tape covers, and, when some word serves the table, the "
        "constructed point serves it (`a_tabela_sozinha_e_lida_na_fita`) [REAL]. The count is that of the isolation (Valiant and "
        "Vazirani 1986), and the fixed list comes from the count over the family, in the manner of Adleman (1978) [KNOWN]. Limit: the "
        "board exists by counting, and the theorem does not give the machine that builds it; it is one per size and per family, not a "
        "single one for all sizes; what is read on the tape is the table alone, not the formula with the table; the parity counts run "
        "over the 2^n words, and reading on the tape their parity, or the Name the table left, stays without a term. `AFronteira` "
        "stays [OPEN].")
R_EN = ("- **The reader of the proper name** (module `OLeitorDoNomeProprio`): the parity row enters the formula as clauses. The "
        "partial sum of the first t letters of the word on the axis starts at zero, adds the bit of each letter and, after the last "
        "one, is the parity (`a_soma_ate_zero`, `a_soma_ate_o_passo`, `a_soma_ate_o_fim`, `a_cadeia_das_somas`); each step of the sum "
        "is written with four clauses of three literals, or with two of two when the axis has the letter off "
        "(`o_passo_em_clausulas`), and the whole row, with n + 1 auxiliary letters, holds exactly when the auxiliaries are the "
        "partial sums and the parity is the asked value (`a_linha_em_clausulas`); the formula with the table (`comTabela`) joins the "
        "formula and the rows, on n + k·(n + 1) letters, with up to 4n + 2 more clauses per row, all of up to three literals "
        "(`o_tamanho_da_formula_com_a_tabela`, `a_largura_tres_fica`); its cost is zero exactly when the first n letters are a Name of "
        "the formula that serves the table and the auxiliaries are the partial sums (`o_custo_zero_da_formula_com_a_tabela`), and it "
        "has as many Names as there are Names of the formula that serve the table (`a_formula_com_a_tabela_tem_os_mesmos_nomes`): the "
        "table gives a proper name to the formula exactly when the formula with the table has only one Name "
        "(`o_nome_proprio_e_o_posto_um_da_formula_com_a_tabela`). 4·(log₂|Φ| + 1) tables per height are enough, with log₂ the integer "
        "logarithm of base 2 (`a_largura_da_placa`). The formula has only one Name exactly when its projector on the Names is the "
        "projector of one word (`o_posto_um_e_o_projetor_de_uma_palavra`); with the board, each formula of the family has a Name "
        "exactly when some formula with table, of height up to n + 2, has only one Name (`com_a_placa_o_sentido_e_o_posto_um`), "
        "exactly when the projector of some of them is the projector of one word "
        "(`com_a_placa_o_sentido_e_o_projetor_de_uma_palavra`), and exactly when some of them has an odd number of Names "
        "(`com_a_placa_o_sentido_e_a_paridade_dos_nomes`). A reader that returns a Name whenever the formula has only one decides the "
        "family: the formula has a Name exactly when, for some height up to n + 2 and some table of the board, what it reads on the "
        "formula with the table has, on the first n letters, cost zero on the formula itself "
        "(`um_leitor_do_posto_um_le_toda_formula`); the reader of rank one of the kernel is one of them, with "
        "(n + 3)·4·(log₂|Φ| + 1) readings, each one checked on the formula (`o_leitor_do_posto_um_le_toda_formula`); and it is enough "
        "to recognize the rank up to one: if a function R says, on every formula of at most one Name, whether it has a Name, then the "
        "word whose letters are the recognitions of the formula with the table and the affirmed letter, n recognitions per table, "
        "decides the family in the same way (`reconhecer_o_posto_ate_um_basta`; more clauses do not create Names, "
        "`com_mais_clausulas_ha_menos_nomes`) [REAL]. The randomized reduction of the general formula to the case of only one Name is "
        "of Valiant and Vazirani (1986); the form by counting, with the fixed list, is in the manner of Adleman (1978); the writing "
        "of the sum with auxiliary letters is that of Tseitin (1968) [KNOWN]. Limit: the cost, on the tape, of recognizing the rank up "
        "to one is not here: each letter of the reader of rank one is a decision (`cada_letra_e_uma_decisao`, of the module "
        "`OLeitorDoPostoUm`, in the kernel from before), and the formula with the table has clauses of three literals; the board "
        "exists by counting, one per size and per family, and the theorem does not give the machine that builds it; R is a function "
        "on the typed formulas, with the promise counted on the letters of the formula itself, and its machine on the tape is not "
        "typed. `AFronteira` stays [OPEN].")
L1_EN = ("Reading [INPUT/ONTO]: it is exactly how a video board works for an AI, so that it knows the next word, it is the same "
         "mechanics. The adjustment is exactly what a board does. The gradient, the KMS dynamics, the GKLS operators, it is the same "
         "thing. The projection, the fixed point of the projection, that is the solution.")
A1_EN = ("Beside: `o_fluxo_e_a_populacao_do_passo_sem_salto`, `o_fluxo_e_o_peso_de_gibbs`, `no_fluxo_bastam_passos_lineares` and "
         "`o_fluxo_da_lagrangiana_deixa_so_os_nomes`, with, in the kernel from before, `OPassoEOLindblad.o_ciclo_fecha_no_traco`, "
         "`OPassoEOLindblad.o_nome_fica_inteiro_no_lindblad` and `OPrecoDoReconhecimento.a_busca_acha`; “the same thing” is a theorem "
         "in two of the three parts: the Gibbs weight of the formula and the no-jump branch of the Lindblad of the frontier are one "
         "single flow; the gradient has a term of its own, in the diagonal quadratic form (`flow_solves_gradient_ode`, of the module "
         "`DecisionCommutation`, in the kernel from before), which no term links to the formula, and that the Gibbs weight is a KMS "
         "state is the general case of `FiniteTomita`, not instantiated; “the projection, the fixed point of the projection” is read "
         "as the limit of the flow, the part of the vector on the Names, where the flow takes nothing; “the next word” is read as the "
         "word written letter by letter: from one who recognizes comes a Name, with one recognition per letter; “like a board” is "
         "read as the same operation on all the cells at once, with one cell per word, 2^n cells, and steps linear in n. That this "
         "mechanics, taken to the tape with a polynomial clock and receiving only the formula, decides every formula is not a "
         "theorem: it is `AFronteira`, which stays [OPEN].")
L2_EN = ("Reading [INPUT/ONTO]: the compressed and exact state exists, it is the proper name of the formula. The board arrives "
         "adjusted as a 2D substrate, the weights as reader, the word, the projection.")
A2_EN = ("Beside: `no_nome_proprio_o_projetor_e_o_da_palavra`, `tres_em_dezesseis_tabelas_dao_nome_proprio`, "
         "`a_placa_ajustada_serve_toda_formula_da_familia`, `a_formula_com_a_tabela_tem_os_mesmos_nomes`, "
         "`com_a_placa_o_sentido_e_o_projetor_de_uma_palavra` and `o_leitor_do_posto_um_le_toda_formula`, with, in the kernel from "
         "before, `OLeitorDoPostoUm.o_nome_em_n_leituras_com_o_relogio` and `OProjetorNosNomes.o_posto_do_projetor`; “the compressed "
         "and exact state” is read as the projector of rank one: n letters keep, without loss, the matrix of 2^n by 2^n cells; "
         "“exists” is read as the existence of the board by counting, for each finite family of formulas; “arrives adjusted” is read "
         "in the order of the quantifiers: first the board, then every formula of the family; “2D substrate” is read as the parity "
         "table, of k rows by n + 1 bits, and as the pair (given letter, asked sign) of the psibit; “the weights as reader” is read as "
         "the weight the flow gives to each word, which is the reading of its cost (`o_fluxo_e_o_peso_de_gibbs`); “the word, the "
         "projection” is read as the projector on the Names being, at the proper name, the projector of one word. That the board "
         "arrives ready is not a theorem of machine: the count does not build it, and reading on the tape, in polynomial time, the "
         "proper name the table leaves is the open point of section 16.")
L3_EN = "Reading [INPUT/ONTO]: there is no formula without an operation of parity."
A3_EN = ("Beside: `o_literal_vale_sse_o_par_tem_paridade_menos_um`, `o_custo_e_a_soma_dos_produtos`, `a_clausula_em_paridades`, "
         "`a_contradicao_pede_o_par_de_opostos` and `com_a_placa_o_sentido_e_a_paridade_de_uma_contagem`, with, in the kernel from "
         "before, `OGravitonEAParidade.o_igual_e_a_paridade` and `OPsiBitDaFormula.a_leitura_da_letra_e_a_igualdade`; “operation of "
         "parity” is read in three places: on the literal, which holds exactly when the pair (given letter, asked sign) has the "
         "parity of the signs that agree; on the cost, which is the sum of the products of the parity projections; and on the sense, "
         "which, with the board, is the parity of a count of Names. Without both signs on the same letter there is no contradiction. "
         "Parity alone does not read the pair in H4 (`OGravitonEAParidade.a_paridade_sozinha_nao_le_o_par`), and the parity count "
         "runs over the 2^n words: reading it on the tape stays without a term.")
O_EN = ("- The proper name on the tape: recognizing on the tape, with a polynomial clock, whether a formula of clauses of up to three "
        "literals that has at most one Name has a Name [OPEN]. With such a recognizer given as a function, the adjusted board decides "
        "each finite family of formulas, with n recognitions per table (`reconhecer_o_posto_ate_um_basta`) [REAL]; the board exists "
        "by counting, one per size and per family, and the theorem does not give the machine that builds it; the machine of the "
        "recognizer on the tape is not typed, and the promise of at most one Name is counted on the letters of the formula itself. "
        "For this reason these theorems do not give `AFronteira`, which asks for one single machine, which receives only the formula. "
        "The randomized reduction to the case of only one Name is of Valiant and Vazirani (1986), and the fixed list is in the manner "
        "of Adleman (1978) [KNOWN].")
S17_EN = ("It does not say that the flow of the Lagrangian decides on the tape: the steps are linear in n, and each step acts on the "
          "2^n weights at once; nor that the Gibbs weight of the formula is typed as a KMS state: it is the general case, not "
          "instantiated; nor that the gradient is linked to the formula by a term. It does not say that the adjusted board is a "
          "machine: it exists by counting, one per size and per family, and the theorem does not build it; nor that the board of the "
          "theorems is that of a trained network: it is a fixed list of parity tables, and the weights are those of the flow; nor "
          "that the proper name is read on the tape in polynomial time: recognizing the rank up to one on the tape stays without a "
          "term; nor that parity decides: the parity counts run over the 2^n words, and the rule of the letter without an opposite "
          "does not decide the formula in which the letters appear with both signs. ")

EN = [
    ["whose name is a reading [ONTO]: no KMS state nor GKLS semigroup is typed)",
     "whose name is a reading [ONTO]: no KMS state nor GKLS semigroup is typed in the module; the link of the flow to the Lindblad of "
     "the frontier is the next item)"],
    ["is `AFronteira` itself (`a_lagrangiana_na_fita_e_a_fronteira`) [REAL], which stays [OPEN].\n",
     "is `AFronteira` itself (`a_lagrangiana_na_fita_e_a_fronteira`) [REAL], which stays [OPEN].\n" + F_EN + "\n"],
    ["they hold for the named explicit form and not for every decision procedure.\n",
     "they hold for the named explicit form and not for every decision procedure. The three final items say the formula in the parity "
     "of the pairs, the proper name and the adjusted board, which exists by counting; they are not bounds of time.\n"],
    ["The bounds are of explicit CNF without auxiliaries, not of the time to decide SAT.\n",
     "The bounds are of explicit CNF without auxiliaries, not of the time to decide SAT.\n" + P_EN + "\n" + N_EN + "\n" + R_EN + "\n"],
    ["to its part on the Names; and the self-reduction,",
     "to its part on the Names; the flow of the Lagrangian is the no-jump step of the Lindblad of the frontier and is the Gibbs weight "
     "of the formula, and the sum of its weights decides in linearly many steps over the 2^n words, which is not counting tape steps; "
     "and the self-reduction,"],
    ["with the bounds of each representation. No module",
     "with the bounds of each representation; and it shows the formula written in the parity of the pairs, the proper name, which is "
     "the Name when it is only one, and the adjusted board: for each finite family of formulas there is, by counting, a fixed list of "
     "parity tables such that the formula has a Name if and only if some formula with table has only one Name, and a reader that is "
     "right on the formulas of only one Name reads the whole family; the count does not give the machine that builds the board, and "
     "recognizing on the tape, in polynomial time, whether a formula of at most one Name has a Name stays without a term. No module"],
    ["without the convention, what remains is `AFronteira`.\n",
     "without the convention, what remains is `AFronteira`.\n\n" + L1_EN + "\n\n" + A1_EN + "\n\n" + L2_EN + "\n\n" + A2_EN + "\n\n"
     + L3_EN + "\n\n" + A3_EN + "\n"],
    ["under the hypothesis on the throws (`a_repeticao_apaga_o_erro`).\n",
     "under the hypothesis on the throws (`a_repeticao_apaga_o_erro`).\n" + O_EN + "\n"],
    ["It does not say that the readings of section 14 are theorems:",
     S17_EN + "It does not say that the readings of section 14 are theorems:"],
]


def main():
    out = sys.argv[1]
    assert len(PT) == len(EN), (len(PT), len(EN))
    for nome, lista in (("trocas_pagina_r23_pt.json", PT), ("trocas_pagina_r23_en.json", EN)):
        b = (json.dumps(lista, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        p = os.path.join(out, nome)
        with open(p + ".tmp", "wb") as fh:
            fh.write(b)
        os.replace(p + ".tmp", p)
        print(nome, len(lista), "trocas", len(b), "B")


if __name__ == "__main__":
    main()
