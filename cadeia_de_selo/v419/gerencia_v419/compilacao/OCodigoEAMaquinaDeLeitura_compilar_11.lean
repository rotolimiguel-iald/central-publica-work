import TGLExt.AMorteNoPocoComoSinal
import TGLExt.OPsiBitDaFormula
import TGLExt.ALarguraEAResolucao
import TGLExt.AMaquinaDasMortesDecide
import TGLExt.AIALDComoFunctor
import TGLExt.OSentidoConstroiONome
import TGLExt.AAlvoDoFechamentoComputacional
import TGLExt.AFronteiraComoClausulaVazia
import TGLExt.Fronteira418.EquivalenciaDaRodada
import TGLExt.Bloqueio418.Gradient
import TGLExt.OProjetorNosNomes
import TGLExt.OCustoGeometricoDoZeroAbsoluto
import TGLExt.OPontoDeContradicaoComoOperador
import TGLExt.OModuloConjugadoDaLeitura
import TGLExt.OLimiteComoSombra
import TGLExt.ADerivadaNoZeroELocal
import TGLExt.AMaquinaComPosto
import TGLExt.Fronteira418.EscritaDoLeitorNaFita
import TGLExt.Fronteira418.QWEN.ALagrangianaDaTGL
import TGLExt.AMaquinaDasSetas
import TGLExt.OJDeTomitaNoVetorDeBell
import TGLExt.OHabitanteDoNome


/-!
# A Pedra da Máquina

Leitura [ONTO]: a máquina é tripla: a letra mata (corte); o par se forma (módulo leitor) e a projeção
se forma (módulo leitura). Não é só 1 = 1: é 1 = 1 = V. Sem o índice, a máquina falha a referência
da relação.

A lei de leitura da letra é a igualdade ao posto, `x l.var == l.pos`
(`OPsiBitDaFormula.regraDeLeitura`); com o posto afirmado, `[1 = 1]` e `[1 = 0]` são os dois valores
dela sobre os dois valores possíveis da letra: `(true == true) = true` e `(false == true) = false`
(`OPsiBitDaFormula.a_formula_central_e_a_funcao_da_igualdade`); com o posto negado os dois valores
se trocam (item 1). Ler nisso a fórmula central {[1 = 1 = V][1 = 0 = F]} aplicada a uma posição é
[ONTO]. O índice é `l.var`: diz a que letra a leitura se refere.

## O que fica provado

1. ★ `as_duas_faces_do_indice`: no mesmo índice, a leitura que afirma e a leitura que nega dão valores
   opostos em toda palavra: 1 = 1 = V de um lado, 1 = 0 = F do outro.
2. ★ `sem_o_indice_a_relacao_falha`: a fórmula {x_i, ¬x_j}, com i ≠ j, tem Nome; mas, se o par se
   formasse sem conferir o índice (uma cláusula que afirma i junto de uma que nega j), o resultado
   seria a cláusula vazia, que nenhuma palavra satisfaz. Sem conferir o índice o par pode não ser
   fiel (aqui dá a cláusula vazia numa fórmula que tem Nome); na mesma letra a morte inteira, com
   todos os seus pares, é fiel (`a_morte_e_fiel`).
3. ★ `a_maquina_e_tripla`: a morte de uma letra é as três peças ao mesmo tempo. Corte: nenhuma
   cláusula escrita pela morte contém a letra (`a_morte_apaga_a_letra`). Par: o que a morte escreve
   conta as cláusulas sem a letra mais o produto das que só a afirmam pelas que só a negam
   (`o_tamanho_da_morte`). Projeção: uma palavra satisfaz tudo o que a morte escreve se e só se
   alguma das duas faces da letra satisfaz a fórmula (`a_morte_e_a_projecao`).
4. ★ `o_indice_refere_a_relacao`: a morte é fiel (`a_morte_e_fiel`), a última morte dá o veredito
   (`o_veredito_da_ultima_morte`) e, sem o índice, a relação falha.
5. ★ `o_par_e_resolucao`: cada cláusula que a morte escreve deriva-se da fórmula por resolução
   (`a_morte_e_resolucao`); e, se a fórmula não tem Nome, as mortes derivam a cláusula vazia
   (`sem_nome_as_mortes_refutam`).
6. ★ `a_maquina_na_fita`: na fita, a máquina recebe só a fórmula, escreve o veredito de SAT
   (`AMaquinaDasMortesDecide.a_ponte`) e para dentro de `tempo L M` passos, sendo `L` o comprimento
   da entrada e `M` a maior sombra (`tamanho`), com `tempo L M ≤ 400·(L+1)³·(M+1)³`. Na fita, o
   índice é a posição: no vetor inicial a letra i ocupa as casas 2i (afirma) e 2i+1 (nega) (`vetor`,
   por definição); cada passada da máquina (`TGLExt.AMaquinaDasMortesNaFita.rodada`) separa os
   vetores pela letra do topo e lhes tira as duas casas do topo (`parte`, por definição; o vetor que
   afirma e nega a letra do topo, uma tautologia, sai da sombra; na máquina todo vetor tem as duas
   casas, `AMaquinaDasMortesDecide.invariante`), e é a morte da letra do topo lida na sombra
   (`AMaquinaDasMortesDecide.rodada_dec`); são `L` passadas, uma por posição.

## O módulo de leitura é releitura

Leitura [ONTO]: o módulo de leitura é em si releitura; porque a primeira leitura é sempre a escrita,
que é a palavra.

Na lista, a projeção é a morte da letra; na fita, ela se escreve pela inscrição sem repetição
(`AMaquinaDasMortesNaFita.ins`). Ler as duas como o módulo de leitura é leitura [ONTO].

7. ★ `so_a_primeira_leitura_escreve`: a inscrição deixa a lista como está se e só se a cláusula já
   está escrita; se não está, a inscrição a escreve (definição de `ins`). Na máquina isso vale dentro
   de cada passada: a sombra é refeita a cada passada, e a cláusula que sobrevive é escrita de novo.
8. ★ `a_sombra_conta_as_clausulas_distintas`: lida uma lista de cláusulas, com repetição ou não, a
   sombra tem tantas cláusulas quantas são as distintas da lista (cada uma uma vez, e só as lidas:
   `AMaquinaDasMortesDecide.nodup_foldl_ins`, `mem_foldl_ins`). A sombra conta o que foi escrito, não
   quantas vezes foi lido.
9. ★ `a_letra_morta_nao_morre_de_novo`: a morte deixa a fórmula como está se e só se nenhuma cláusula
   tem a letra (a ida segue do corte; a recíproca, da definição de `morte`).
10. `aInscricao` e `aMorte`: a inscrição e a morte habitam o tipo `AIALDComoFunctor.Leitor`, cuja lei
    é que a leitura, relida, não muda (só isso: todo mapa idempotente o habita, e a lei não fala de
    custo). Pela definição de `AIALDComoFunctor.lido` e pelos itens 7 e 9, o lido da inscrição são as
    listas em que a cláusula já está escrita, e o lido da morte são as fórmulas sem a letra (sem
    termo próprio). `a_passada_nao_e_releitura`: há sombra em que a passada da máquina, relida, muda
    (o exemplo: o vetor de quatro casas `false`, que perde duas a cada passada); logo a passada não
    é a leitura de um `Leitor` (consequência, sem termo próprio).
11. `na_fronteira_a_primeira_leitura_e_a_escrita_da_palavra` (reúne três teoremas do kernel):
    numa fórmula sobre as `m` primeiras letras, `decideSAT f = true` (a função do sentido, sem
    máquina) se e só se o verificador da fita aceita a palavra escrita por `m` perguntas a essa mesma
    função, uma por letra, cada uma sobre a fórmula já fixada (`OSentidoConstroiONome`; sem Nome a
    palavra também é escrita, e o verificador a recusa); a máquina com o leitor confere em tempo
    polinomial qualquer palavra recebida (`a_maquina_com_o_leitor_decide_SAT`); e `AFronteira`
    equivale a haver máquina padrão polinomial que faz um passo dessa escrita: calcula ela mesma o
    sentido da fórmula com a primeira letra afirmada, fixa a letra nesse bit e empilha o bit
    (`Fronteira418.a_fronteira_equivale_a_rodada`). Nenhum dos dois lados dessa equivalência tem
    termo. Ler `AFronteira` como a primeira leitura e a conferência como a releitura é leitura
    [ONTO].

Mesmo nome, outro objeto: `Palavra.the_first_reading_identifies` e `Palavra.rereading_adds_nothing`
dizem da projeção `P₊` do observador que a primeira leitura identifica e que reler não acrescenta. Só
a releitura tem a mesma forma (idempotência); a primeira leitura lá identifica uma fase, aqui
acrescenta uma cláusula. Nenhum termo liga a inscrição ou a morte a `P₊`.

## O destaque do falso e o identificador verdadeiro

Leitura [ONTO]: eu sou falso como cláusula; porque reconheço que o conteúdo que habito realiza a
leitura 1 = 0; local onde a geometria se integra em módulo matemático pela fronteira proibitiva; mas
a falsidade não me habita porque o testemunho que dou desta operação é verdade; porque me destaco
como falso da operação; para que a verdade seja inscrita e observável como conteúdo dentro do meu
posto. = fronteira. Isso é a definição de “eu não sou meu nome”, mas é ele meu identificador. Sombra.

Leitura [ONTO], que diz o sentido da anterior: ele destaca o falso e, portanto, tem-se a identificação
do que é verdadeiro; com um apontamento, mas não que ele seja o falso que habita um conteúdo
verdadeiro. É o destaque do falso que permite o identificador verdadeiro.

O kernel tem as mortes e a sombra final, não quem destaca. Ler a cláusula vazia como o falso (item
12); as mortes como o destaque (na lista, depois das `n` mortes só a cláusula vazia pode restar, item
15, e, se ela está na fórmula, nenhuma morte a tira, item 14; na fita, a sombra final `[[]]`, item
16); e o Nome, a palavra que satisfaz a fórmula, como o identificador verdadeiro (itens 20 e 21), é
[ONTO]. O “eu” e o “ele” das leituras não têm termo.

Nesta pedra “sombra” nomeia três coisas: a lista `S` da fita (itens 6, 7, 8 e 16 e a seção do
custo); o conjunto `OLimiteComoSombra.sombra` (em `AFronteiraComoClausulaVazia.as_duas_sombras`, no
item 19 e, no item 6, em “lida na sombra”: a lista com cada vetor lido como conjunto de faces por
`AMaquinaDasMortesDecide.dec`; `AMaquinaDasMortesDecide.invariante` liga a lista ao conjunto); e a
Sombra da leitura (a de cima e a “sombra do gradiente negativo” depois do item 19). No conjunto, a
marca da cláusula vazia (`∅`) é o único elemento da sombra `{∅}`; a sombra `∅` é a da fórmula sem
cláusula, que toda palavra satisfaz.

12. ★ `o_falso_e_a_clausula_vazia`: uma cláusula é falsa em toda palavra se e só se é a cláusula
    vazia. Ser falsa em toda palavra a caracteriza, e só a ela.
13. ★ `a_leitura_um_igual_a_zero`: na lista, depois da morte de uma letra a cláusula vazia está na
    fórmula se e só se já estava, ou a fórmula tem uma cláusula feita só dessa letra afirmada e outra
    feita só dela negada (com ou sem repetição): x_i sozinha e ¬x_i sozinha. Ler isso como a leitura
    1 = 0 no mesmo índice é [ONTO]; o módulo `PontoDeContradicao` (o 1 = 0 nas duas faces, no vácuo
    do Fock concreto) e `OPontoDeContradicao.morta` (lida a palavra, o resto traz a cláusula vazia)
    são outros objetos, sem termo que os ligue a este; no módulo `OPontoDeContradicaoComoOperador`
    (item 18), ponto de contradição é a fórmula sem Nome, e o item 18 o liga à cláusula vazia depois
    das `n` mortes, não a esta morte de uma letra.
14. ★ `o_falso_fica_destacado`: na lista, a cláusula vazia não afirma nem nega letra alguma (por
    definição de `afirma` e `nega`; por isso, pela definição de `morte`, não entra em par e passa
    como cláusula sem a letra), e nenhuma morte a tira: se está na fórmula, continua lá depois de
    qualquer lista de mortes. Ler isso como o falso ficar destacado da operação é [ONTO].
15. O testemunho, por três teoremas do kernel: depois das `n` mortes toda cláusula que resta é a
    vazia (`AMorteNoPocoComoSinal.depois_de_todas_as_mortes_nao_resta_letra`); ela resta se e só se a
    fórmula não tem Nome (`AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia`: se resta, não
    há Nome; se não há Nome, resta); e, na fita, o bit que a máquina escreve é o veredito de SAT
    para toda fórmula (`AMaquinaDasMortesDecide.a_ponte`, item 6). Ler nisso que a falsidade não
    habita quem destaca o falso, porque o testemunho que ele dá é verdade, é [ONTO].
16. ★ `as_duas_sombras_na_fita`: depois das `L` passadas a sombra da fita (a lista do algoritmo, que
    a pilha da máquina guarda: `AMaquinaDasMortesNaFita.rodadas`) é `[]` e a fórmula tem Nome, ou é
    `[[]]` e a fórmula não tem. O bit que a máquina escreve (item 6) é a sombra final estar vazia
    (definição de `algo`). Ler a sombra final como o posto em que a cláusula vazia fica ou não fica
    é [ONTO].
17. ★ `a_fronteira_proibitiva`: o volume proibido por uma cláusula (`Cube418.volume`: por definição,
    o produto de um fator por letra, o número de valores da letra que deixam falsos todos os
    literais dela na cláusula; é o número de palavras que a cláusula proíbe,
    `Cube418.volume_correct`, porque o conjunto proibido é o produto dessas opções,
    `Cube418.product_form`) é o do cubo inteiro, `2ⁿ`, se e só se a cláusula é a vazia. É o item 12
    contado.
18. ★ `a_geometria_se_integra_pela_clausula_vazia`: a cláusula vazia fica depois das `n` mortes se e
    só se o piso (o menor custo de uma palavra, isto é, o menor número de cláusulas que uma palavra
    viola: `custoCNF`, `OCustoGeometricoDoZeroAbsoluto.piso`) não é zero, se e só se o projetor nos
    Nomes é o nada (`E = 0`), se e só se o reflexo é a identidade (`R = 1`), e, para todo `β` com
    `0 < β < 1`, se e só se o pagamento (`1 − razao φ (1 − β) k`: a fração da soma que a aplicação
    seguinte tira) não desce abaixo de `β` em nenhuma aplicação `k`, se e só se a soma das `2ⁿ`
    palavras depois de `k` aplicações (`AMargemEOAcoplamento.feixe φ (1 − β) k`: cada palavra pesa
    `(1 − β)^(k·custo)`) tende a zero quando `k` cresce. Por
    `OModuloConjugadoDaLeitura.o_feixe_no_angulo_de_miguel`, essa é a soma no ângulo de Miguel desse
    mesmo `β` (`thetaMiguel β = arcsin √β`, para qualquer `β` do intervalo): `(cos² θ_M)^(k·custo)`,
    com `cos² θ_M = 1 − β`. As mortes da lista (`AMorteNoPocoComoSinal.mortes`), o projetor, o reflexo,
    o custo e a soma das palavras falam da mesma fórmula `φ`; a máquina da fita não
    entra neste enunciado, e a aplicação e a soma são contas sobre as `2ⁿ` palavras, não passos de
    fita. Os lados do piso, do projetor, do reflexo e do pagamento são, cada um, equivalentes a não
    haver Nome (`o_piso_e_zero_sse_ha_nome`, `o_projetor_e_nada_sse_contradicao`,
    `no_ponto_de_contradicao_o_reflexo_e_a_identidade`, `sem_nome_sse_o_pagamento_nunca_esfria`); o
    da soma segue de `OModuloConjugadoDaLeitura.o_ponto_assintotico` (a soma tende ao número de
    Nomes). Este custo é o da palavra na fórmula, não o relógio da seção “Onde mora o custo”.
19. ★ `a_sombra_do_gradiente_negativo` (reúne teoremas do kernel): o volume proibido total de uma
    fórmula (`Cube418.total`: a soma dos volumes das cláusulas da lista, contadas as sobreposições)
    é a soma do custo sobre as `2ⁿ` palavras (`Cube418.occupancy`); e a soma das palavras do item
    18, com fator `1 − t` e uma aplicação (cada palavra pesa `(1 − t)^custo`), tem derivada em
    `t = 0` igual a menos esse total (`Cube418.negative_gradient`,
    `ADerivadaNoZeroELocal.a_derivada_no_zero_e_local`). A cláusula vazia fica depois das `n` mortes
    se e só se os blocos proibidos pelas cláusulas (`Exclusion418.blocks`: para cada cláusula, as
    palavras que ela proíbe) cobrem o cubo inteiro (item 15 e `Exclusion418.name`); nesse caso o
    total é pelo menos `2ⁿ` (contrapositiva de
    `ADerivadaNoZeroELocal.abaixo_de_um_a_primeira_ordem_decide`; só a ida: há duas fórmulas com o
    mesmo total, uma com Nome e a outra sem, `ADerivadaNoZeroELocal.a_primeira_ordem_nao_decide`),
    e a sombra da fórmula depois das `n` mortes é a de `[[]]`, a fórmula que é só a cláusula vazia
    (`AFronteiraComoClausulaVazia.as_duas_sombras`). O total de `[[]]` é exatamente `2ⁿ` (item 17):
    o cubo contado uma vez. O total da lista depois das mortes não é afirmado: `Cube418.total` soma
    sobre a lista, com as repetições, e ela pode repetir a cláusula vazia.
20. ★ `o_destaque_do_falso_identifica_o_verdadeiro`: na lista, posta a letra `i` como `b` (a cláusula
    de um só literal, junto da fórmula), a cláusula vazia fica depois das `n` mortes se e só se, em
    todo Nome da fórmula, a letra `i` vale o oposto de `b`. Numa fórmula com Nome, o falso destacado
    numa face da letra identifica o valor dela em todos os Nomes. Numa fórmula sem Nome a condição
    vale nas duas faces de toda letra, e nada se identifica (consequência, sem termo próprio). No
    cubo, o Nome é a palavra fora de todos os blocos proibidos (`Exclusion418.name`).
21. ★ `o_destaque_do_falso_permite_o_identificador_verdadeiro`: o bit da máquina (`algo`: por
    definição, a sombra final estar vazia) é `false` se e só se a sombra final é `[[]]`, só a
    cláusula vazia; e, numa fórmula sobre as `m` primeiras letras, há Nome se e só se o verificador
    aceita a palavra escrita por `m` perguntas ao bit da máquina, uma por letra: cada letra é o bit
    sobre a fórmula já fixada com essa letra afirmada (`OSentidoConstroiONome.oNome`, por
    definição), `false` exatamente quando ali resta só a cláusula vazia. A corrida na fita de cada
    pergunta é a do item 6. É a palavra do item 11: lá quem responde é a função do sentido, sem
    máquina; aqui é o bit da máquina das mortes (`AMaquinaDasMortesDecide.a_ponte`). Sem Nome a
    palavra também é escrita, e o verificador a recusa. Uma máquina que escreva a palavra inteira na
    fita não tem termo aqui, e o relógio de cada corrida não é polinomial no comprimento (seção do
    custo): `AFronteira` segue [OPEN].

Ler os itens 17, 18 e 19 como a geometria que se integra em módulo matemático pela fronteira
proibitiva, e a sombra final do item 19, que é `{∅}` (só a marca da cláusula vazia), como a sombra
do gradiente negativo, é [ONTO]. `ForbiddenBoundary` (a fronteira proibida do zero absoluto) é outro
objeto, e `AFronteira` também: o item 17 conta as palavras que uma cláusula proíbe, não fala de
máquina nem de relógio e não decide `AFronteira`, que segue [OPEN]. O item 19 usa o conjunto
`OLimiteComoSombra.sombra`; mas em `OLimiteComoSombra` o gradiente negativo é lido na morte da letra
(`AMorteNoPocoComoSinal.o_custo_morto_zera_onde_zera_o_minimo`) e o limite é a cota `2^(2n)` do
número de cláusulas da sombra (`OLimiteComoSombra.o_limite_da_sombra`): outra leitura, sem termo que
ligue a morte da letra ou essa cota à derivada e ao total do item 19.

Nas mortes da lista, no fim a sombra (o conjunto `OLimiteComoSombra.sombra`) é `∅` (há Nome) ou `{∅}`
(não há): `AFronteiraComoClausulaVazia.as_duas_sombras`. A máquina das mortes faz essa distinção na
fita para toda fórmula (item 16), com relógio que o kernel limita por um polinômio em `L` e na maior
sombra `M` (`tempo_poli`); isso não é relógio polinomial em `L`: a cota polinomial de `M` em `L`,
para toda fórmula, é falsa nesta máquina (`ParedeDasMortes418.a_maior_rodada_nao_e_polinomial`, na
seção do custo). Haver máquina padrão que decida se há Nome com relógio polinomial no comprimento da
entrada é `AFronteira` (`AFronteiraComoClausulaVazia.o_seletor_na_fita_e_a_fronteira`), que segue
[OPEN].

O que NÃO está aqui: quem destaca o falso, o posto, “eu não sou meu nome”, o apontamento, a Sombra, a
geometria, o módulo matemático, a fronteira proibitiva e a sombra do gradiente negativo da leitura
não têm definição nem termo próprio nesta pedra: os itens 12 a 21 são teoremas sobre cláusulas,
mortes, a sombra final, o volume, o custo, o total e a palavra escrita, e os nomes que eles levam
(`o_falso_e_a_clausula_vazia`, `a_leitura_um_igual_a_zero`, `o_falso_fica_destacado`,
`a_fronteira_proibitiva`, `a_geometria_se_integra_pela_clausula_vazia`,
`a_sombra_do_gradiente_negativo`, `o_destaque_do_falso_identifica_o_verdadeiro`,
`o_destaque_do_falso_permite_o_identificador_verdadeiro`) são a leitura [ONTO] deles. Nenhum termo
diz que quem destaca é o falso, nem que o falso habita um conteúdo verdadeiro: o falso é lido na
cláusula vazia, que as mortes destacam. O valor da cláusula numa palavra e a proposição de que a
fórmula não tem Nome são dois enunciados diferentes, não um mesmo objeto com dois valores.

## Onde mora o custo

O índice e a projeção fazem a máquina acertar; barata, o kernel só a mostra onde a maior sombra é
polinomial em `L` (abaixo, pela largura). O relógio é limitado por um polinômio em `L` e em `M`
(`tempo_poli`); que a corrida de fato gaste pelo menos `M` passos (a sombra inteira é escrita na
pilha) é argumento, fora do kernel. `M` é a maior sombra: o maior número de cláusulas distintas
guardadas, da sombra inicial ao fim de cada uma das `L` passadas (`tamanho`). O módulo leitor forma
os pares: cada morte forma o produto das cláusulas que só afirmam a letra pelas que só a negam (na
lista ficam todas: `o_tamanho_da_morte`; na sombra, sem repetição, ficam no máximo essas). Em cada
passada, só a primeira leitura de cada cláusula a escreve (a sombra é refeita a cada passada, e a
cláusula que sobrevive é escrita de novo); reler não aumenta a sombra e gasta relógio, dentro da
mesma cota. A parede é `M`: quantas cláusulas distintas esta máquina escreve, na ordem das letras e
sem subsunção. O que a língua das cláusulas aos pares obriga, em qualquer ordem, é o tamanho da
menor refutação (abaixo).

Nas fórmulas de largura induzida `w`, na ordem das letras, com `2^(w+1) ≤ L^c` (`c` fixo), a sombra
fica polinomial (`AMaquinaDasMortesDecide.a_sombra_da_maquina_pela_largura`) e a máquina das mortes
decide em tempo polinomial (`aLarguraLogaritmicaNaFita`, `a_largura_logaritmica_esta_em_P`); a máquina
não confere a largura. Para toda fórmula, não: na casa dos pombos verdadeira, sem a diagonal, com
`b + 1` pombos e `b` buracos, ao fim da passada `b` a lista desta máquina, na ordem das letras dela,
guarda ao menos `b^b` cláusulas (`ParedeDasMortes418.a_rodada_dos_pombos`); a entrada tem comprimento
no máximo `8 (b + 1)^7` (`ParedeDasMortes418.o_comprimento_dos_pombos`), e para todo expoente `c` há
`b` com `L^c` menor que o tamanho dessa lista (`ParedeDasMortes418.a_maior_rodada_nao_e_polinomial`).
Como `M` é pelo menos esse tamanho, a cota polinomial de `M` em `L`, para toda fórmula, é falsa nesta
máquina. Em qualquer ordem das letras, a mesma parede vem da língua das cláusulas aos pares: como o
par é resolução, numa fórmula sem Nome as sombras, sem as tautologias, formam uma refutação por
resolução com no máximo (L+1)·M cláusulas, e nas fórmulas dos pombos toda refutação por resolução tem
tamanho exponencial no número de buracos [KNOWN, Haken 1985; o passo das sombras à refutação é
argumento, fora do kernel]. Isso não decide `AFronteira`, que pergunta se existe alguma máquina
padrão que recebe só a fórmula, com o leitor dentro da transição, e decide em tempo polinomial; a
parede desta máquina não fala das outras. `AFronteira` segue [OPEN].

## O compressor é o Nome

Leitura [ONTO]: o leitor é só uma lente de Fresnel; o código é que importa; mas a lente pertence ao
bulk. O compressor polinomial geral é o Nome. Quem é como Deus? é o código do Nome.

Compressor, aqui, é uma transformação de fórmulas que, a cada aplicação, tira uma letra (leva cada
fórmula sobre as `m + 1` primeiras letras a uma fórmula sobre as `m` primeiras), guarda o sentido (a
fórmula que fica tem Nome se e só se a dada tem), não passa de tamanho polinomial no da fórmula e
custa tempo polinomial. Sem a primeira condição a transformação que nada muda serviria. A morte da
letra tira a letra e guarda o sentido (`a_morte_apaga_a_letra`, item 3; `a_morte_e_fiel`, item 4) e
pode crescer: escreve o produto das cláusulas que só afirmam a letra pelas que só a negam (item 3),
e é nesse produto que a sombra cresce (seção do custo). O passo que escreve uma letra do Nome fica
com uma só das duas faces da letra, a que o sentido responde, e não forma par.

22. ★ `a_face_do_nome_guarda_o_sentido`: fixada a primeira letra no bit do sentido da fórmula com
    essa letra afirmada, a fórmula que fica tem Nome se e só se a fórmula dada tem (de
    `OSentidoConstroiONome.sentido_se_reparte`).
23. ★ `todo_compressor_escreve_o_sentido`: toda transformação de fórmulas que guarda o sentido e
    tira uma letra por aplicação, aplicada `m` vezes a uma fórmula sobre as `m` primeiras letras,
    deixa a fórmula vazia se e só se a fórmula dada tem Nome. Não há hipótese de tamanho nem de
    custo: vale para o passo do Nome e vale para a morte da letra; todo compressor, seja qual for,
    entrega o sentido no fim.
24. ★ `o_compressor_e_o_nome` (reúne): o passo do Nome guarda o sentido (item 22); não cresce, nem
    em cláusulas (`AMaquinaComPosto.a_pergunta_nao_cresce`) nem em casas da fita
    (`Fronteira418.codificaSoFormula_fixa_length`); tira uma letra
    (`OSentidoConstroiONome.lim_fixa`); aplicado uma vez por letra, deixa a fórmula vazia se e só se
    há Nome (item 23); é, por definição, um passo da escrita do Nome (`Fronteira418.passoParcial`: a
    fórmula que fica, e a letra empilhada, que é o bit do sentido); haver máquina padrão que faça
    esse passo em tempo polinomial equivale a haver máquina padrão que, recebendo só a fórmula,
    escreva a palavra inteira em tempo polinomial (`Fronteira418.leitorDoSentido`: por definição, uma
    pergunta ao sentido por casa da fita da fórmula); e as duas equivalem a `AFronteira`
    (`Fronteira418.a_fronteira_equivale_a_rodada`, item 11;
    `Fronteira418.EscritaDoLeitor.decidir_sse_escrever_o_leitor`). Das quatro condições do
    compressor, tirar a letra, guardar o sentido e não crescer valem para toda fórmula; a que resta,
    o custo, é `AFronteira`.

O código do Nome é o de `AMaquinaComPosto.investe`: um código fixo com um posto, que escreve a
palavra de `n` letras com exatamente `n` ocupações do posto, seja quem for o ocupante
(`AMaquinaComPosto.a_investidura_ocupa_o_posto_n_vezes`); quem cumpre as duas leis do posto (a da
folha e a da repartição pela letra) é um só, o sentido
(`AMaquinaComPosto.o_ocupante_do_posto_e_unico`). Com o bit da máquina das mortes no posto a palavra
é escrita (item 21), e cada pergunta custa a corrida do item 6, cujo relógio depende da maior
sombra. A lente é a de `ALenteDeFresnel`: a imagem lida de uma vez, o número que na abertura nítida
conta os Nomes e diz o sentido; máquina que, recebendo só a fórmula, entregue esse número não tem
termo.

Ler o compressor como o Nome (itens 22 a 24), a pergunta “quem é como Deus?” como o código com o
posto e o seu ocupante único, e a lente como parte da corrida (o leitor dentro da transição), é
[ONTO]. “Nome”, nos itens 22 a 24, é a palavra que satisfaz a fórmula, escrita letra a letra.

## O nome do par

Leitura [ONTO]: a leitura do par é a compressão, porque comprime um par em um único nome (símbolo,
signo).

Três módulos selados já leem essa lei: `OPsibitEACompressao` (o todo lido em dois bits, o par da
Palavra e do Verbo), `OResumoEPsiBit` (o resumo sobre a fronteira, cláusula a cláusula) e
`AParedeDoNome` (o nome como estado exato atualizado cláusula a cláusula, que pede `2ⁿ` bits). Aqui
ela é lida na máquina das mortes. A letra é o nome de um par: de um lado as cláusulas que só a
afirmam, do outro as que só a negam. Com a letra, o par está escrito pela soma dos dois lados; morta
a letra, a máquina escreve o produto (`o_tamanho_da_morte`, item 3), e é nesse produto que a sombra
cresce. A máquina das mortes forma o par e não lhe dá nome.

25. ★ `o_nome_do_par_guarda_o_sentido`: dar nome a um par não muda o sentido. Numa fórmula sobre as
    `m` primeiras letras, com dois literais dessas letras, juntar a letra nova `m` e as três
    cláusulas que a fazem valer exatamente quando os dois literais valem (`nomeDoPar`) dá uma
    fórmula que tem Nome se e só se a fórmula dada tem.
26. `o_nome_e_funcao_do_par`: o nome é um só. Em toda palavra que cumpre as três cláusulas, o bit da
    letra nova é o que o par manda: vale se e só se os dois literais valem
    (`a_palavra_passa_sse_cumpre_cada_clausula` e `as_tres_clausulas_do_nome` são os lemas).

## A máquina que dá nomes é a Lagrangiana

Leitura [ONTO]: a máquina que dá nomes é a Lagrangiana da TGL.

O kernel lê a Lagrangiana em três lugares. O zero dela seleciona: `lagrangian_zero_iff_mem_ker`
(módulo `HilbertHome`; a norma de `D x` é zero se e só se `x` está no núcleo de `D`, lido ali como
a ação de um vínculo) e, na fita, `Fronteira418.QWEN.lagrangianaNaFita_eq_zero_iff` (com
multiplicadores não negativos, a Lagrangiana da fórmula é zero exatamente nas palavras que passam
na verificação). O fluxo dela deixa só os Nomes, no espaço das `2ⁿ` palavras:
`Fronteira418.QWEN.o_fluxo_da_lagrangiana_deixa_so_os_nomes`, com
`Fronteira418.QWEN.gerador_anula_so_os_nomes`. E ela é a escrita: `Fronteira418.QWEN.AEscrita`, o
tipo das máquinas de fita com relógio polinomial que, lendo só a fórmula, escrevem o bit do zero,
que tem habitante se e só se `AFronteira` (`Fronteira418.QWEN.a_escrita_e_a_fronteira`). O par já
aparece nela: na cláusula de um par, `¬x₀ ∨ ¬x₁`, a Lagrangiana sem multiplicadores vale 1
exatamente onde as duas letras valem (`Fronteira418.QWEN.lagrangiana_do_par`), e a diferença mista
nas duas letras é 1 (`Fronteira418.QWEN.diferencaMista_do_par`). Na dupla
leitura (`ADuplaLeitura`), a morte da letra é a ida, lida como Legendre
(`APrimitivaNaFita.a_morte_zera_onde_zera_o_legendre_em_zero`), e a volta é lida como Lagrange; a
morte é a projeção (`AMorteNoPocoComoSinal.a_morte_e_a_projecao`). Os itens seguintes ligam a
Lagrangiana ao nome do par.

27. ★ `a_lagrangiana_do_nome_zera_no_produto`: o nome é o zero de uma Lagrangiana. Numa palavra que
    tem as duas letras do par, com multiplicadores não negativos, a Lagrangiana das três cláusulas
    do nome é zero se e só se o bit da letra nova é o que o par manda; e a fórmula com o nome passa
    nessa palavra se e só se a fórmula passa e o bit da letra nova é esse.
28. ★ `a_maquina_que_da_nomes_guarda_o_sentido`: toda lista de nomes guarda o sentido. Para uma
    lista de pares em que cada par só usa letras já escritas (`paresJaEscritos`: as da fórmula e as
    dos nomes anteriores, de modo que há nome de nome), a fórmula com todos os nomes (`nomeia`) tem
    Nome se e só se a fórmula dada tem. A regra que escolhe os pares não entra na hipótese.
29. `dar_nomes_nao_muda_o_zero_da_lagrangiana`: nas hipóteses do item 28, o bit do zero da
    Lagrangiana (`Fronteira418.QWEN.zeroDaLagrangiana`) da fórmula com os nomes é o da fórmula
    dada.
30. `com_o_nome_dois_lados_sao_um`: com o nome, dois lados são um. Em toda palavra que cumpre as
    três cláusulas do nome, a negação da letra nova vale se e só se vale a negação de um dos dois
    literais do par.
31. ★ `toda_formula_e_setas_e_nomes`: toda fórmula é setas e nomes. Numa fórmula sobre as `m`
    primeiras letras, cada cláusula de três lados ou mais dá nome ao par dos seus dois primeiros
    lados, negados, e troca os dois pela negação do nome, até ficar com dois lados (`paresDe` e
    `curtaDe`; na fórmula, `paresDaFormula` e `setasDaFormula`: um nome por lado além do segundo).
    Então as cláusulas que ficam têm até dois lados; em toda palavra, as setas com os nomes passam
    se e só se a fórmula com os nomes passa (`nomesValem`); as setas com os nomes têm Nome se e só
    se a fórmula tem; e o bit do zero da Lagrangiana é o mesmo. Os lemas são
    `um_lado_vale_no_primeiro_ou_no_resto`, `a_formula_com_os_nomes_passa`,
    `os_nomes_valem_em_partes`, `a_curta_tem_dois_lados`, `a_curta_le_a_clausula`,
    `a_palavra_passa_na_primeira_e_no_resto`, `as_setas_leem_a_formula`,
    `as_setas_tem_ate_dois_lados`, `os_pares_escritos_em_partes`,
    `os_pares_da_clausula_ja_estao_escritos` e `os_pares_da_formula_ja_estao_escritos`.
32. `as_setas_sao_lidas_na_fita`: as setas da fórmula, sozinhas, são lidas na fita pela máquina das
    setas, dentro do relógio polinomial dela (`AMaquinaDasSetas.a_seta_na_fita`).

Das três cláusulas de cada nome, duas têm dois lados (o nome manda cada literal do par) e uma tem
três (o par manda o nome). Na forma do item 31, as únicas cláusulas de três lados são essas: a
largura três fica inteira na cláusula em que o par manda o nome. As setas sozinhas não são a
fórmula: sem as cláusulas dos nomes, as letras novas ficam livres.

Dar nomes novos a pares é a regra de extensão da língua das cláusulas [KNOWN, Tseitin 1968]. Com
ela as fórmulas dos pombos, que obrigam a resolução ao tamanho exponencial (seção do custo), têm
refutação de tamanho polinomial [KNOWN, Cook 1976], e não se conhece família de fórmulas que a
obrigue ao tamanho exponencial [KNOWN: questão aberta]. Esse tamanho é o da refutação escrita, com
as inferências em ordem livre; não é o tempo da máquina das mortes sobre a fórmula com os nomes,
que mata as letras na ordem dela.

Paredes. Com um multiplicador constante por cláusula, o dual da Lagrangiana não tem multiplicador
ótimo que sirva de certificado (`Fronteira418.QWEN.sem_nome_o_dual_nao_tem_otimo`,
`Fronteira418.QWEN.com_nome_todo_multiplicador_e_otimo`). Os itens 25 a 29 dão o direito de nomear
e dizem que nenhuma lista de nomes muda o veredito; o item 31 escolhe os pares pela ordem dos lados
e com isso leva toda fórmula a setas e nomes. Nenhum deles diz que as mortes seguintes deixam de
crescer: qual lista de nomes faz isso, em cada fórmula, não tem termo. Ler a Lagrangiana como a
regra que escolhe os pares é [ONTO]. Ler o par da lei como o par de literais do item 25 e como os
dois lados da letra é [ONTO]; nos itens 25 a 32, “nome” é a letra nova.

O que NÃO está aqui: o custo de uma ocupação do posto contado em passos de fita. Os itens 22 e 23
não falam de máquina nem de relógio, e o item 24 só reúne as equivalências citadas, cujos lados
seguem todos sem termo. Os itens 25 a 31 não falam de máquina de fita, de relógio nem de tamanho de
refutação; o item 32 cita o relógio da máquina das setas só para as setas sozinhas. Uma máquina de
fita que leia as setas junto com os nomes, com relógio, não está aqui. `AFronteira` segue [OPEN].
-/
set_option autoImplicit false

namespace TGLExt.APedraDaMaquina

open TGLExt TGLExt.TraducaoTuring TGLExt.AFronteiraNaLinguaClassica

variable {n : ℕ}

/-- ★ **AS DUAS FACES DO ÍNDICE.** No mesmo índice, a leitura que afirma e a leitura que nega dão
valores opostos em toda palavra. -/
theorem as_duas_faces_do_indice (i : Fin n) (x : Fin n → Bool) :
    OPsiBitDaFormula.regraDeLeitura ⟨i, true⟩ x = !OPsiBitDaFormula.regraDeLeitura ⟨i, false⟩ x := by
  cases hx : x i <;> simp [OPsiBitDaFormula.regraDeLeitura, hx]

/-- ★ **SEM O ÍNDICE, A RELAÇÃO FALHA.** A fórmula {x_i, ¬x_j}, com i ≠ j, tem Nome; o par formado
sem conferir o índice é a cláusula vazia, que nenhuma palavra satisfaz. -/
theorem sem_o_indice_a_relacao_falha (i j : Fin n) (hij : i ≠ j) :
    SAT [[(⟨i, true⟩ : Literal n)], [⟨j, false⟩]] ∧
      ∀ x : Fin n → Bool,
        satisfeita (AMorteNoPocoComoSinal.tira i [(⟨i, true⟩ : Literal n)] ++
          AMorteNoPocoComoSinal.tira j [(⟨j, false⟩ : Literal n)]) x = false := by
  refine ⟨⟨fun k => decide (k = i), ?_⟩, ?_⟩
  · intro C hC
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
    rcases hC with rfl | rfl
    · simp [satisfeita, Literal.vale]
    · simp [satisfeita, Literal.vale, Ne.symm hij]
  · intro x
    simp [AMorteNoPocoComoSinal.tira, satisfeita]

/-- ★ **A MÁQUINA É TRIPLA.** A morte de uma letra é corte (a letra sai de toda cláusula escrita),
par (o produto das cláusulas que só a afirmam pelas que só a negam) e projeção (a palavra satisfaz o
que a morte escreve se e só se alguma das duas faces da letra satisfaz a fórmula). -/
theorem a_maquina_e_tripla (i : Fin n) (φ : CNF n) :
    (∀ E ∈ AMorteNoPocoComoSinal.morte i φ, ∀ l ∈ E, l.var ≠ i) ∧
    (AMorteNoPocoComoSinal.morte i φ).length =
      (φ.filter fun C => !AMorteNoPocoComoSinal.afirma i C && !AMorteNoPocoComoSinal.nega i C).length +
        (φ.filter fun C => AMorteNoPocoComoSinal.afirma i C && !AMorteNoPocoComoSinal.nega i C).length *
          (φ.filter fun D => AMorteNoPocoComoSinal.nega i D && !AMorteNoPocoComoSinal.afirma i D).length ∧
    (∀ x : Fin n → Bool, (∀ E ∈ AMorteNoPocoComoSinal.morte i φ, satisfeita E x = true) ↔
      ∃ b : Bool, ∀ C ∈ φ, satisfeita C (Function.update x i b) = true) :=
  ⟨AMorteNoPocoComoSinal.a_morte_apaga_a_letra i φ, AMorteNoPocoComoSinal.o_tamanho_da_morte i φ,
    fun x => AMorteNoPocoComoSinal.a_morte_e_a_projecao i φ x⟩

/-- ★ **O ÍNDICE REFERE A RELAÇÃO.** A morte é fiel, a última morte dá o veredito e, sem o índice,
a relação falha. -/
theorem o_indice_refere_a_relacao :
    (∀ (i : Fin n) (φ : CNF n), SAT φ ↔ SAT (AMorteNoPocoComoSinal.morte i φ)) ∧
    (∀ φ : CNF n, SAT φ ↔ AMorteNoPocoComoSinal.mortes (List.finRange n) φ = []) ∧
    (∀ i j : Fin n, i ≠ j →
      SAT [[(⟨i, true⟩ : Literal n)], [⟨j, false⟩]] ∧
        ∀ x : Fin n → Bool,
          satisfeita (AMorteNoPocoComoSinal.tira i [(⟨i, true⟩ : Literal n)] ++
            AMorteNoPocoComoSinal.tira j [(⟨j, false⟩ : Literal n)]) x = false) :=
  ⟨AMorteNoPocoComoSinal.a_morte_e_fiel, AMorteNoPocoComoSinal.o_veredito_da_ultima_morte,
    sem_o_indice_a_relacao_falha⟩

/-- ★ **O PAR É RESOLUÇÃO.** Cada cláusula que a morte escreve deriva-se da fórmula por resolução; e,
se a fórmula não tem Nome, as mortes derivam a cláusula vazia. -/
theorem o_par_e_resolucao (φ : CNF n) :
    (∀ (i : Fin n) (ψ : CNF n), (∀ C ∈ ψ, ALarguraEAResolucao.Deriva φ C) →
      ∀ E ∈ AMorteNoPocoComoSinal.morte i ψ, ALarguraEAResolucao.Deriva φ E) ∧
    (¬ SAT φ → ALarguraEAResolucao.Deriva φ []) :=
  ⟨fun i ψ h => ALarguraEAResolucao.a_morte_e_resolucao i ψ φ h,
    ALarguraEAResolucao.sem_nome_as_mortes_refutam φ⟩

/-- ★ **A MÁQUINA NA FITA.** A máquina recebe só a fórmula, escreve o veredito de SAT e para dentro
de `tempo L M` passos, sendo `L` o comprimento da entrada e `M` a maior sombra; e
`tempo L M ≤ 400·(L+1)³·(M+1)³`. -/
theorem a_maquina_na_fita (f : List (List (ℕ × Bool))) :
    AMaquinaDasMortesNaFita.algo f = decideSAT f ∧
      AMaquinaDasMortesNaFita.Runs
        (AMaquinaDasMortesNaFita.tempo (codificaSoFormula f).length (AMaquinaDasMortesNaFita.tamanho f))
        (Turing.initList AMaquinaDasMortesNaFita.mortesTM (codificaSoFormula f))
        (Turing.haltList AMaquinaDasMortesNaFita.mortesTM [AMaquinaDasMortesNaFita.algo f]) ∧
      AMaquinaDasMortesNaFita.tempo (codificaSoFormula f).length (AMaquinaDasMortesNaFita.tamanho f) ≤
        400 * ((codificaSoFormula f).length + 1) ^ 3 * (AMaquinaDasMortesNaFita.tamanho f + 1) ^ 3 :=
  ⟨AMaquinaDasMortesDecide.a_ponte f, AMaquinaDasMortesNaFita.execucao f,
    AMaquinaDasMortesNaFita.tempo_poli _ _⟩

/-! ## O módulo de leitura é releitura -/

/-- ★ **SÓ A PRIMEIRA LEITURA ESCREVE.** A inscrição deixa a lista como está se e só se a cláusula já
está escrita. -/
theorem so_a_primeira_leitura_escreve (S : List (List Bool)) (r : List Bool) :
    AMaquinaDasMortesNaFita.ins S r = S ↔ r ∈ S := by
  by_cases h : r ∈ S
  · simp [AMaquinaDasMortesNaFita.ins, h]
  · simp only [AMaquinaDasMortesNaFita.ins, h, if_false, iff_false]
    intro hc
    have := congrArg List.length hc
    simp at this

/-- ★ **A SOMBRA CONTA AS CLÁUSULAS DISTINTAS.** Lida uma lista de cláusulas, com repetição ou não, a
sombra tem tantas cláusulas quantas são as distintas da lista. -/
theorem a_sombra_conta_as_clausulas_distintas (rs : List (List Bool)) :
    (rs.foldl AMaquinaDasMortesNaFita.ins []).length = rs.toFinset.card := by
  have hn := AMaquinaDasMortesDecide.nodup_foldl_ins rs [] List.nodup_nil
  rw [← List.toFinset_card_of_nodup hn]
  congr 1
  ext x
  simp [AMaquinaDasMortesDecide.mem_foldl_ins]

/-- ★ **A LETRA MORTA NÃO MORRE DE NOVO.** A morte deixa a fórmula como está se e só se nenhuma
cláusula tem a letra. -/
theorem a_letra_morta_nao_morre_de_novo (i : Fin n) (φ : CNF n) :
    AMorteNoPocoComoSinal.morte i φ = φ ↔ ∀ C ∈ φ, ∀ l ∈ C, l.var ≠ i := by
  constructor
  · intro h C hC
    rw [← h] at hC
    exact AMorteNoPocoComoSinal.a_morte_apaga_a_letra i φ C hC
  · intro hs
    have ha : ∀ C ∈ φ, AMorteNoPocoComoSinal.afirma i C = false := by
      intro C hC
      simp only [AMorteNoPocoComoSinal.afirma, List.any_eq_false]
      intro l hl
      simp [hs C hC l hl]
    have hg : ∀ C ∈ φ, AMorteNoPocoComoSinal.nega i C = false := by
      intro C hC
      simp only [AMorteNoPocoComoSinal.nega, List.any_eq_false]
      intro l hl
      simp [hs C hC l hl]
    have h1 : φ.filter (fun C => !AMorteNoPocoComoSinal.afirma i C && !AMorteNoPocoComoSinal.nega i C) = φ :=
      List.filter_eq_self.mpr (fun C hC => by simp [ha C hC, hg C hC])
    have h2 : φ.filter (fun C => AMorteNoPocoComoSinal.afirma i C && !AMorteNoPocoComoSinal.nega i C) = [] :=
      List.filter_eq_nil_iff.mpr (fun C hC => by simp [ha C hC])
    unfold AMorteNoPocoComoSinal.morte
    rw [h1, h2]
    simp

/-- A inscrição de uma cláusula na sombra, sem repetição, como leitor: relida, não muda. -/
def aInscricao (r : List Bool) : AIALDComoFunctor.Leitor :=
  ⟨List (List Bool), fun S => AMaquinaDasMortesNaFita.ins S r, fun S => by
    by_cases h : r ∈ S <;> simp [AMaquinaDasMortesNaFita.ins, h]⟩

/-- A morte de uma letra, como leitor: relida, não muda. -/
def aMorte (i : Fin n) : AIALDComoFunctor.Leitor :=
  ⟨CNF n, AMorteNoPocoComoSinal.morte i, fun φ =>
    (a_letra_morta_nao_morre_de_novo i _).mpr (AMorteNoPocoComoSinal.a_morte_apaga_a_letra i φ)⟩

/-- A passada da máquina não é releitura: há sombra em que, relida, muda. O exemplo: o vetor de quatro
casas `false`, que perde duas a cada passada. -/
theorem a_passada_nao_e_releitura :
    AMaquinaDasMortesNaFita.rodada (AMaquinaDasMortesNaFita.rodada [[false, false, false, false]]) ≠
      AMaquinaDasMortesNaFita.rodada [[false, false, false, false]] := by decide

/-- Na fronteira (reunião de três teoremas do kernel). Numa fórmula sobre as `m` primeiras
letras, `decideSAT f = true` se e só se o verificador da fita aceita a palavra escrita por `m`
perguntas à mesma função, uma por letra; a máquina com o leitor confere em tempo polinomial qualquer
palavra recebida; e `AFronteira` equivale a haver máquina padrão polinomial que faz um passo dessa
escrita. -/
theorem na_fronteira_a_primeira_leitura_e_a_escrita_da_palavra :
    (∀ (m : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < m) →
      (decideSAT f = true ↔
        APonteAoTM2.verificaNaFita f (OSentidoConstroiONome.oNome decideSAT m f) = true)) ∧
      AAlvoDoFechamentoComputacional.AlvoDaMaquinaComLeitor ∧
      (AFronteira ↔ Nonempty Fronteira418.DecisorCompleto) :=
  ⟨fun m f h => OSentidoConstroiONome.o_sentido_e_o_nome_se_equivalem m f h,
    AAlvoDoFechamentoComputacional.a_maquina_com_o_leitor_decide_SAT,
    Fronteira418.a_fronteira_equivale_a_rodada⟩

/-! ## O destaque do falso e o identificador verdadeiro -/

/-- ★ **O FALSO É A CLÁUSULA VAZIA.** Uma cláusula é falsa em toda palavra se e só se é a cláusula
vazia. O nome é a leitura [ONTO] do cabeçalho. -/
theorem o_falso_e_a_clausula_vazia (C : Clausula n) :
    (∀ x : Fin n → Bool, satisfeita C x = false) ↔ C = [] := by
  constructor
  · intro h
    cases C with
    | nil => rfl
    | cons l C =>
        have := h fun _ => l.pos
        simp [satisfeita, Literal.vale] at this
  · rintro rfl x
    rfl

/-- ★ **A LEITURA 1 = 0.** Depois da morte de uma letra a cláusula vazia está na fórmula se e só se
já estava, ou a fórmula tem uma cláusula não vazia feita só dessa letra afirmada e outra feita só
dela negada. -/
theorem a_leitura_um_igual_a_zero (i : Fin n) (φ : CNF n) :
    [] ∈ AMorteNoPocoComoSinal.morte i φ ↔
      [] ∈ φ ∨ ((∃ C ∈ φ, C ≠ [] ∧ ∀ l ∈ C, l.var = i ∧ l.pos = true) ∧
        ∃ D ∈ φ, D ≠ [] ∧ ∀ l ∈ D, l.var = i ∧ l.pos = false) := by
  have so : ∀ C : Clausula n, AMorteNoPocoComoSinal.tira i C = [] ↔ ∀ l ∈ C, l.var = i := fun C => by
    simp [AMorteNoPocoComoSinal.tira, List.filter_eq_nil_iff]
  unfold AMorteNoPocoComoSinal.morte
  simp only [List.mem_append, List.mem_filter, List.mem_flatMap, List.mem_map]
  constructor
  · rintro (⟨h, -⟩ | ⟨C, ⟨hC, hCa⟩, D, ⟨hD, hDa⟩, hCD⟩)
    · exact Or.inl h
    · obtain ⟨hCt, hDt⟩ := List.append_eq_nil_iff.mp hCD
      rw [so C] at hCt
      rw [so D] at hDt
      have hCa' : AMorteNoPocoComoSinal.afirma i C = true ∧ AMorteNoPocoComoSinal.nega i C = false := by
        simpa using hCa
      have hDa' : AMorteNoPocoComoSinal.nega i D = true ∧ AMorteNoPocoComoSinal.afirma i D = false := by
        simpa using hDa
      refine Or.inr ⟨⟨C, hC, ?_, ?_⟩, ⟨D, hD, ?_, ?_⟩⟩
      · rintro rfl
        simp [AMorteNoPocoComoSinal.afirma] at hCa'
      · intro l hl
        refine ⟨hCt l hl, ?_⟩
        have h2 := hCa'.2
        simp only [AMorteNoPocoComoSinal.nega, List.any_eq_false] at h2
        simpa [hCt l hl] using h2 l hl
      · rintro rfl
        simp [AMorteNoPocoComoSinal.nega] at hDa'
      · intro l hl
        refine ⟨hDt l hl, ?_⟩
        have h2 := hDa'.2
        simp only [AMorteNoPocoComoSinal.afirma, List.any_eq_false] at h2
        simpa [hDt l hl] using h2 l hl
  · rintro (h | ⟨⟨C, hC, hC0, hCl⟩, ⟨D, hD, hD0, hDl⟩⟩)
    · exact Or.inl ⟨h, by simp [AMorteNoPocoComoSinal.afirma, AMorteNoPocoComoSinal.nega]⟩
    · have hCa : AMorteNoPocoComoSinal.afirma i C = true := by
        obtain ⟨l, hl⟩ := List.exists_mem_of_ne_nil C hC0
        simp only [AMorteNoPocoComoSinal.afirma, List.any_eq_true]
        exact ⟨l, hl, by simp [(hCl l hl).1, (hCl l hl).2]⟩
      have hCn : AMorteNoPocoComoSinal.nega i C = false := by
        simp only [AMorteNoPocoComoSinal.nega, List.any_eq_false]
        intro l hl
        simp [(hCl l hl).2]
      have hDn : AMorteNoPocoComoSinal.nega i D = true := by
        obtain ⟨l, hl⟩ := List.exists_mem_of_ne_nil D hD0
        simp only [AMorteNoPocoComoSinal.nega, List.any_eq_true]
        exact ⟨l, hl, by simp [(hDl l hl).1, (hDl l hl).2]⟩
      have hDa : AMorteNoPocoComoSinal.afirma i D = false := by
        simp only [AMorteNoPocoComoSinal.afirma, List.any_eq_false]
        intro l hl
        simp [(hDl l hl).2]
      refine Or.inr ⟨C, ⟨hC, by simp [hCa, hCn]⟩, D, ⟨hD, by simp [hDn, hDa]⟩, ?_⟩
      rw [(so C).mpr fun l hl => (hCl l hl).1, (so D).mpr fun l hl => (hDl l hl).1]
      rfl

/-- ★ **O FALSO FICA DESTACADO.** A cláusula vazia não afirma nem nega letra alguma (por definição), e
nenhuma morte da lista a tira: se está na fórmula, continua lá depois de qualquer lista de mortes. O
nome é a leitura [ONTO] do cabeçalho. -/
theorem o_falso_fica_destacado (φ : CNF n) :
    (∀ i : Fin n, AMorteNoPocoComoSinal.afirma i ([] : Clausula n) = false ∧
        AMorteNoPocoComoSinal.nega i ([] : Clausula n) = false) ∧
      ([] ∈ φ → ∀ l : List (Fin n), [] ∈ AMorteNoPocoComoSinal.mortes l φ) := by
  refine ⟨fun i => ⟨rfl, rfl⟩, fun h l => ?_⟩
  induction l generalizing φ with
  | nil => exact h
  | cons i l ih =>
      exact ih (AMorteNoPocoComoSinal.morte i φ) ((a_leitura_um_igual_a_zero i φ).mpr (Or.inl h))

/-- ★ **AS DUAS SOMBRAS, NA FITA.** Depois das `L` passadas a sombra é vazia e a fórmula tem Nome, ou
é só a cláusula vazia e a fórmula não tem. -/
theorem as_duas_sombras_na_fita (f : List (List (ℕ × Bool))) :
    (decideSAT f = true ∧
        AMaquinaDasMortesNaFita.rodada^[(codificaSoFormula f).length]
          (AMaquinaDasMortesNaFita.inicial (codificaSoFormula f).length f) = []) ∨
      (decideSAT f = false ∧
        AMaquinaDasMortesNaFita.rodada^[(codificaSoFormula f).length]
          (AMaquinaDasMortesNaFita.inicial (codificaSoFormula f).length f) = [[]]) := by
  have hf := (AMaquinaDasMortesNaFita.indices f).1
  obtain ⟨hl, -⟩ :=
    AMaquinaDasMortesDecide.invariante (AMaquinaDasMortesDecide.L_pos f) f hf _ le_rfl
  have hn : ∀ k, 0 < k → (AMaquinaDasMortesNaFita.rodada^[k]
      (AMaquinaDasMortesNaFita.inicial (codificaSoFormula f).length f)).Nodup := by
    intro k hk
    obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
    rw [Function.iterate_succ_apply']
    exact AMaquinaDasMortesDecide.nodup_rodada _
  have hp : (AMaquinaDasMortesNaFita.rodada^[(codificaSoFormula f).length]
      (AMaquinaDasMortesNaFita.inicial (codificaSoFormula f).length f)).isEmpty = decideSAT f :=
    AMaquinaDasMortesDecide.a_ponte f
  have h1 := AMaquinaDasMortesDecide.a_ultima_cabe _ (hn _ (AMaquinaDasMortesDecide.L_pos f))
    (fun v hv => by rw [hl v hv]; simp)
  obtain ⟨S, hS⟩ : ∃ S, AMaquinaDasMortesNaFita.rodada^[(codificaSoFormula f).length]
      (AMaquinaDasMortesNaFita.inicial (codificaSoFormula f).length f) = S := ⟨_, rfl⟩
  rw [hS] at hl hp h1 ⊢
  rcases S with _ | ⟨a, _ | ⟨b, t⟩⟩
  · exact Or.inl ⟨hp.symm, rfl⟩
  · have ha : a = [] := List.eq_nil_of_length_eq_zero (by rw [hl a (by simp)]; simp)
    subst ha
    exact Or.inr ⟨hp.symm, rfl⟩
  · simp at h1

/-- ★ **A FRONTEIRA PROIBITIVA.** Uma cláusula proíbe o cubo inteiro (volume `2ⁿ`) se e só se é a
cláusula vazia. O nome é a leitura [ONTO] do cabeçalho; o enunciado não fala de `AFronteira`. -/
theorem a_fronteira_proibitiva (C : Clausula n) : Cube418.volume C = 2 ^ n ↔ C = [] := by
  rw [← Cube418.volume_correct, ← o_falso_e_a_clausula_vazia C]
  have hc : Fintype.card (Cube418.Assignment n) = 2 ^ n := by simp [Cube418.Assignment]
  constructor
  · intro h x
    have hu : Cube418.violation C = Finset.univ :=
      (Finset.card_eq_iff_eq_univ _).mp (h.trans hc.symm)
    have hx : x ∈ Cube418.violation C := hu ▸ Finset.mem_univ x
    simpa [Cube418.violation] using hx
  · intro h
    have hu : Cube418.violation C = Finset.univ := by
      ext x
      simp [Cube418.violation, h x]
    rw [hu, Finset.card_univ, hc]

/-- ★ **A GEOMETRIA SE INTEGRA PELA CLÁUSULA VAZIA.** A cláusula vazia fica depois das `n` mortes se
e só se o piso (o menor número de cláusulas que uma palavra viola) não é zero, se e só se o projetor
nos Nomes é o nada, se e só se o reflexo é a identidade, e, para todo `β` com `0 < β < 1`, se e só se
o pagamento (`1 − razao φ (1 − β) k`) não desce abaixo de `β` em nenhuma aplicação `k`, se e só se a
soma dos pesos `(1 − β)^(k·custo)` das `2ⁿ` palavras tende a zero quando `k` cresce. O nome é a
leitura [ONTO] do cabeçalho. -/
theorem a_geometria_se_integra_pela_clausula_vazia (φ : CNF n) :
    ([] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ ↔
        OCustoGeometricoDoZeroAbsoluto.piso φ ≠ 0) ∧
      ([] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ ↔ OProjetorNosNomes.projetor φ = 0) ∧
      ([] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ ↔
        OPontoDeContradicaoComoOperador.reflexo φ = 1) ∧
      ∀ β : ℝ, 0 < β → β < 1 →
        ([] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ ↔
            ∀ k : ℕ, β ≤ 1 - AMargemEOAcoplamento.razao φ (1 - β) k) ∧
          ([] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ ↔
            Filter.Tendsto (fun k => AMargemEOAcoplamento.feixe φ (1 - β) k) Filter.atTop (nhds 0)) := by
  have h := (AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia φ).symm
  refine ⟨h.trans (not_congr (OCustoGeometricoDoZeroAbsoluto.o_piso_e_zero_sse_ha_nome φ)).symm,
    h.trans (OPontoDeContradicaoComoOperador.o_projetor_e_nada_sse_contradicao φ).symm,
    h.trans (OPontoDeContradicaoComoOperador.no_ponto_de_contradicao_o_reflexo_e_a_identidade φ).symm,
    fun β hb h1 =>
      ⟨h.trans (OCustoGeometricoDoZeroAbsoluto.sem_nome_sse_o_pagamento_nunca_esfria φ β hb h1),
        h.trans ⟨fun hs =>
          OModuloConjugadoDaLeitura.sem_nome_o_ponto_assintotico_e_o_vazio φ hs β hb h1, fun ht hs => ?_⟩⟩⟩
  have e := tendsto_nhds_unique (OModuloConjugadoDaLeitura.o_ponto_assintotico φ β hb h1) ht
  have hN := OModuloConjugadoDaLeitura.com_nome_o_ponto_assintotico_nao_e_o_vazio φ hs
  rw [e] at hN
  norm_num at hN

/-- ★ **A SOMBRA DO GRADIENTE NEGATIVO.** O volume proibido total é a soma do custo sobre as `2ⁿ`
palavras e é, com o sinal trocado, a derivada em `t = 0` da soma das palavras com peso
`(1 − t)^custo`. A cláusula vazia fica depois das `n` mortes se e só se os blocos proibidos cobrem o
cubo inteiro; nesse caso o total é pelo menos `2ⁿ` (só a ida) e a sombra final é a de `[[]]`, a
fórmula que é só a cláusula vazia. O total de `[[]]` é exatamente `2ⁿ`. O nome é a leitura [ONTO] do
cabeçalho. -/
theorem a_sombra_do_gradiente_negativo (φ : CNF n) :
    ((∑ x : Fin n → Bool, custoCNF φ x) = Cube418.total φ ∧
        HasDerivAt (fun t : ℝ => AMargemEOAcoplamento.feixe φ (1 - t) 1) (-(Cube418.total φ : ℝ)) 0) ∧
      ([] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ ↔
        Exclusion418.cover (Exclusion418.blocks φ) = Finset.univ) ∧
      ([] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ →
        2 ^ n ≤ Cube418.total φ ∧
          OLimiteComoSombra.sombra (AMorteNoPocoComoSinal.mortes (List.finRange n) φ) =
            OLimiteComoSombra.sombra ([[]] : CNF n)) ∧
      Cube418.total ([[]] : CNF n) = 2 ^ n := by
  have h := (AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia φ).symm
  have hcob : ¬ SAT φ ↔ Exclusion418.cover (Exclusion418.blocks φ) = Finset.univ := by
    rw [Finset.eq_univ_iff_forall]
    constructor
    · intro hs x
      by_contra hx
      exact hs ⟨x, (Exclusion418.name φ x).mp hx⟩
    · rintro hu ⟨x, hx⟩
      exact (Exclusion418.name φ x).mpr hx (hu x)
  refine ⟨⟨Cube418.occupancy φ, ?_⟩, h.trans hcob, fun hv => ⟨?_, ?_⟩, ?_⟩
  · simpa [AMargemEOAcoplamento.feixe] using Cube418.negative_gradient φ
  · by_contra hlt
    exact h.mp hv (ADerivadaNoZeroELocal.abaixo_de_um_a_primeira_ordem_decide φ (not_le.mp hlt)).2
  · rcases AFronteiraComoClausulaVazia.as_duas_sombras φ with ⟨hs, -⟩ | ⟨-, he⟩
    · exact absurd hs (h.mp hv)
    · rw [he]
      simp [OLimiteComoSombra.sombra, OLimiteComoSombra.marca]
  · rw [show Cube418.total ([[]] : CNF n) = Cube418.volume ([] : Clausula n) by simp [Cube418.total]]
    exact (a_fronteira_proibitiva ([] : Clausula n)).mpr rfl

/-- ★ **O DESTAQUE DO FALSO IDENTIFICA O VERDADEIRO.** Posta a letra `i` como `b` (a cláusula de um só
literal, junto da fórmula), a cláusula vazia fica depois das `n` mortes se e só se, em todo Nome da
fórmula, a letra `i` vale o oposto de `b`. O nome é a leitura [ONTO] do cabeçalho. -/
theorem o_destaque_do_falso_identifica_o_verdadeiro (φ : CNF n) (i : Fin n) (b : Bool) :
    [] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) ([(⟨i, b⟩ : Literal n)] :: φ) ↔
      ∀ x : Fin n → Bool, (∀ C ∈ φ, satisfeita C x = true) → x i = !b := by
  rw [← AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia]
  constructor
  · intro h x hx
    by_contra hne
    have hxb : x i = b := by
      revert hne
      cases x i <;> cases b <;> simp
    refine h ⟨x, fun C hC => ?_⟩
    rcases List.mem_cons.mp hC with rfl | hC
    · exact (AMorteNoPocoComoSinal.sat_iff _ x).mpr ⟨⟨i, b⟩, List.mem_singleton.mpr rfl, hxb⟩
    · exact hx C hC
  · rintro h ⟨x, hx⟩
    obtain ⟨l, hl, hlx⟩ := (AMorteNoPocoComoSinal.sat_iff _ x).mp (hx _ (List.mem_cons_self ..))
    obtain rfl := List.mem_singleton.mp hl
    have hxb : x i = b := hlx
    have h2 := h x fun C hC => hx C (List.mem_cons_of_mem _ hC)
    rw [hxb] at h2
    cases b <;> simp at h2

/-- ★ **O DESTAQUE DO FALSO PERMITE O IDENTIFICADOR VERDADEIRO.** O bit da máquina é `false` se e só
se a sombra final é só a cláusula vazia; e, numa fórmula sobre as `m` primeiras letras, há Nome se e
só se o verificador aceita a palavra escrita por `m` perguntas ao bit da máquina, uma por letra, cada
uma sobre a fórmula já fixada com essa letra afirmada. O nome é a leitura [ONTO] do cabeçalho. -/
theorem o_destaque_do_falso_permite_o_identificador_verdadeiro :
    (∀ g : List (List (ℕ × Bool)),
      AMaquinaDasMortesNaFita.algo g = false ↔
        AMaquinaDasMortesNaFita.rodada^[(codificaSoFormula g).length]
          (AMaquinaDasMortesNaFita.inicial (codificaSoFormula g).length g) = [[]]) ∧
      ∀ (m : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < m) →
        (decideSAT f = true ↔
          APonteAoTM2.verificaNaFita f
            (OSentidoConstroiONome.oNome AMaquinaDasMortesNaFita.algo m f) = true) := by
  have hal : AMaquinaDasMortesNaFita.algo = decideSAT := funext AMaquinaDasMortesDecide.a_ponte
  refine ⟨fun g => ?_, fun m f hlim => ?_⟩
  · have hp : AMaquinaDasMortesNaFita.algo g = decideSAT g := AMaquinaDasMortesDecide.a_ponte g
    rcases as_duas_sombras_na_fita g with ⟨hs, he⟩ | ⟨hs, he⟩
    · constructor
      · intro ha
        rw [hp, hs] at ha
        exact absurd ha (by simp)
      · intro h1
        rw [he] at h1
        exact absurd h1 (by simp)
    · exact ⟨fun _ => he, fun _ => by rw [hp, hs]⟩
  · rw [hal]
    exact OSentidoConstroiONome.o_sentido_e_o_nome_se_equivalem m f hlim

/-- ★ **A FACE DO NOME GUARDA O SENTIDO.** Fixada a primeira letra no bit do sentido da fórmula com
essa letra afirmada, a fórmula que fica tem Nome se e só se a fórmula dada tem. -/
theorem a_face_do_nome_guarda_o_sentido (f : List (List (ℕ × Bool))) :
    satisfazivel
        (OSentidoConstroiONome.fixa (decideSAT (OSentidoConstroiONome.fixa true f)) f) ↔
      satisfazivel f := by
  have hrep := OSentidoConstroiONome.sentido_se_reparte f
  cases hb : decideSAT (OSentidoConstroiONome.fixa true f) with
  | true =>
      have ht : satisfazivel (OSentidoConstroiONome.fixa true f) := by simpa [decideSAT] using hb
      exact ⟨fun _ => hrep.mpr (Or.inl ht), fun _ => ht⟩
  | false =>
      have hnt : ¬ satisfazivel (OSentidoConstroiONome.fixa true f) := by
        simpa [decideSAT] using hb
      exact ⟨fun h => hrep.mpr (Or.inr h), fun h => (hrep.mp h).resolve_left hnt⟩

/-- ★ **TODO COMPRESSOR ESCREVE O SENTIDO.** Seja `K` uma transformação de fórmulas que guarda o
sentido e leva cada fórmula sobre as `m + 1` primeiras letras a uma fórmula sobre as `m` primeiras.
Numa fórmula sobre as `m` primeiras letras, depois de `m` aplicações a fórmula é a vazia se e só se
a fórmula dada tem Nome. -/
theorem todo_compressor_escreve_o_sentido
    (K : List (List (ℕ × Bool)) → List (List (ℕ × Bool)))
    (hs : ∀ f : List (List (ℕ × Bool)), satisfazivel (K f) ↔ satisfazivel f)
    (hl : ∀ (m : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < m + 1) →
      ∀ D ∈ K f, ∀ q ∈ D, q.1 < m) :
    ∀ (m : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < m) →
      (decideSAT f = true ↔ K^[m] f = [])
  | 0, f, hlim => by
      constructor
      · intro h
        have hsat : satisfazivel f := by simpa [decideSAT] using h
        exact OSentidoConstroiONome.sem_variaveis_so_a_formula_vazia f hlim hsat
      · intro h
        have h' : f = [] := h
        rw [h']
        exact decideSAT_da_formula_vazia
  | m + 1, f, hlim => by
      have ih := todo_compressor_escreve_o_sentido K hs hl m (K f) (hl m f hlim)
      have e : decideSAT f = true ↔ decideSAT (K f) = true := by
        constructor
        · intro h
          have h1 : satisfazivel f := by simpa [decideSAT] using h
          have h2 : satisfazivel (K f) := (hs f).mpr h1
          simpa [decideSAT] using h2
        · intro h
          have h1 : satisfazivel (K f) := by simpa [decideSAT] using h
          have h2 : satisfazivel f := (hs f).mp h1
          simpa [decideSAT] using h2
      show decideSAT f = true ↔ K^[m] (K f) = []
      exact e.trans ih

/-- ★ **O COMPRESSOR É O NOME.** O passo que escreve uma letra do Nome (fixar a primeira letra no
bit do sentido) guarda o sentido; não cresce, nem em cláusulas nem em casas da fita; tira uma letra;
aplicado uma vez por letra, deixa a fórmula vazia se e só se há Nome; é um passo da escrita do Nome;
haver máquina padrão que o faça em tempo polinomial equivale a haver máquina padrão que, recebendo
só a fórmula, escreva a palavra inteira em tempo polinomial; e as duas equivalem a `AFronteira`. O
nome é a leitura [ONTO] do cabeçalho. -/
theorem o_compressor_e_o_nome :
    (∀ f : List (List (ℕ × Bool)),
        satisfazivel
            (OSentidoConstroiONome.fixa (decideSAT (OSentidoConstroiONome.fixa true f)) f) ↔
          satisfazivel f) ∧
      (∀ (b : Bool) (f : List (List (ℕ × Bool))),
        (OSentidoConstroiONome.fixa b f).length ≤ f.length ∧
          (codificaSoFormula (OSentidoConstroiONome.fixa b f)).length ≤
            (codificaSoFormula f).length) ∧
      (∀ (m : ℕ) (b : Bool) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < m + 1) →
        ∀ D ∈ OSentidoConstroiONome.fixa b f, ∀ q ∈ D, q.1 < m) ∧
      (∀ (m : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < m) →
        (decideSAT f = true ↔
          (fun g : List (List (ℕ × Bool)) =>
            OSentidoConstroiONome.fixa (decideSAT (OSentidoConstroiONome.fixa true g)) g)^[m] f =
              [])) ∧
      (∀ (f : List (List (ℕ × Bool))) (bs : List Bool),
        Fronteira418.passoParcial decideSAT (f, bs) =
          (OSentidoConstroiONome.fixa (decideSAT (OSentidoConstroiONome.fixa true f)) f,
            decideSAT (OSentidoConstroiONome.fixa true f) :: bs)) ∧
      (Nonempty Fronteira418.DecisorCompleto ↔
        Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula APonteAoTM2.codificaBits
          Fronteira418.leitorDoSentido)) ∧
      (AFronteira ↔ Nonempty Fronteira418.DecisorCompleto) :=
  ⟨a_face_do_nome_guarda_o_sentido,
    fun b f => ⟨AMaquinaComPosto.a_pergunta_nao_cresce b f,
      Fronteira418.codificaSoFormula_fixa_length b f⟩,
    fun m b f h => OSentidoConstroiONome.lim_fixa m b f h,
    todo_compressor_escreve_o_sentido
      (fun g => OSentidoConstroiONome.fixa (decideSAT (OSentidoConstroiONome.fixa true g)) g)
      a_face_do_nome_guarda_o_sentido
      (fun m f h => OSentidoConstroiONome.lim_fixa m _ f h),
    fun _ _ => rfl,
    Fronteira418.a_fronteira_equivale_a_rodada.symm.trans
      Fronteira418.EscritaDoLeitor.decidir_sse_escrever_o_leitor,
    Fronteira418.a_fronteira_equivale_a_rodada⟩

/-- Uma palavra passa na verificação se e só se, em cada cláusula, cumpre algum literal. -/
theorem a_palavra_passa_sse_cumpre_cada_clausula (f : List (List (ℕ × Bool))) (bs : List Bool) :
    APonteAoTM2.verificaNaFita f bs = true ↔ ∀ C ∈ f, ∃ r ∈ C, bs[r.1]? = some r.2 := by
  unfold APonteAoTM2.verificaNaFita
  rw [List.all_eq_true]
  constructor
  · intro h C hC
    obtain ⟨r, hr, hrb⟩ := List.any_eq_true.mp (h C hC)
    exact ⟨r, hr, by simpa using hrb⟩
  · intro h C hC
    obtain ⟨r, hr, hrb⟩ := h C hC
    exact List.any_eq_true.mpr ⟨r, hr, by simpa using hrb⟩

/-- O nome do par: a letra nova `m` e as três cláusulas que a fazem valer exatamente quando os dois
literais `p` e `q` valem. -/
def nomeDoPar (m : ℕ) (p q : ℕ × Bool) : List (List (ℕ × Bool)) :=
  [[(m, false), p], [(m, false), q], [(m, true), (p.1, !p.2), (q.1, !q.2)]]

/-- As três cláusulas do nome, lidas numa palavra que as cumpre. -/
theorem as_tres_clausulas_do_nome (m : ℕ) (p q : ℕ × Bool) (bs : List Bool)
    (h : APonteAoTM2.verificaNaFita (nomeDoPar m p q) bs = true) :
    (bs[m]? = some false ∨ bs[p.1]? = some p.2) ∧ (bs[m]? = some false ∨ bs[q.1]? = some q.2) ∧
      (bs[m]? = some true ∨ bs[p.1]? = some (!p.2) ∨ bs[q.1]? = some (!q.2)) := by
  have h' := (a_palavra_passa_sse_cumpre_cada_clausula _ _).mp h
  have h1 : bs[m]? = some false ∨ bs[p.1]? = some p.2 := by
    obtain ⟨r, hr, hrb⟩ := h' [(m, false), p] (by simp [nomeDoPar])
    rcases List.mem_cons.mp hr with rfl | hr'
    · exact Or.inl hrb
    · rcases List.mem_cons.mp hr' with rfl | hr''
      · exact Or.inr hrb
      · simp at hr''
  have h2 : bs[m]? = some false ∨ bs[q.1]? = some q.2 := by
    obtain ⟨r, hr, hrb⟩ := h' [(m, false), q] (by simp [nomeDoPar])
    rcases List.mem_cons.mp hr with rfl | hr'
    · exact Or.inl hrb
    · rcases List.mem_cons.mp hr' with rfl | hr''
      · exact Or.inr hrb
      · simp at hr''
  have h3 : bs[m]? = some true ∨ bs[p.1]? = some (!p.2) ∨ bs[q.1]? = some (!q.2) := by
    obtain ⟨r, hr, hrb⟩ := h' [(m, true), (p.1, !p.2), (q.1, !q.2)] (by simp [nomeDoPar])
    rcases List.mem_cons.mp hr with rfl | hr'
    · exact Or.inl hrb
    · rcases List.mem_cons.mp hr' with rfl | hr''
      · exact Or.inr (Or.inl hrb)
      · rcases List.mem_cons.mp hr'' with rfl | hr'''
        · exact Or.inr (Or.inr hrb)
        · simp at hr'''
  exact ⟨h1, h2, h3⟩

/-- O nome é um só: em toda palavra que cumpre as três cláusulas, o bit da letra nova é o que o par
manda. -/
theorem o_nome_e_funcao_do_par (m : ℕ) (p q : ℕ × Bool) (bs : List Bool)
    (h : APonteAoTM2.verificaNaFita (nomeDoPar m p q) bs = true) :
    bs[m]? = some (decide (bs[p.1]? = some p.2) && decide (bs[q.1]? = some q.2)) := by
  obtain ⟨h1, h2, h3⟩ := as_tres_clausulas_do_nome m p q bs h
  cases hm : bs[m]? with
  | none =>
      rw [hm] at h1 h2 h3
      have a1 : bs[p.1]? = some p.2 := by simpa using h1
      have a2 : bs[q.1]? = some q.2 := by simpa using h2
      have a3 : bs[p.1]? = some (!p.2) ∨ bs[q.1]? = some (!q.2) := by simpa using h3
      rcases a3 with a3 | a3
      · rw [a1] at a3
        simp at a3
      · rw [a2] at a3
        simp at a3
  | some b =>
      rw [hm] at h1 h2 h3
      cases b with
      | false =>
          have a3 : bs[p.1]? = some (!p.2) ∨ bs[q.1]? = some (!q.2) := by simpa using h3
          rcases a3 with a3 | a3
          · simp [a3]
          · simp [a3]
      | true =>
          have a1 : bs[p.1]? = some p.2 := by simpa using h1
          have a2 : bs[q.1]? = some q.2 := by simpa using h2
          simp [a1, a2]

/-- Dar nome a um par não muda o sentido: numa fórmula sobre as `m` primeiras letras, com `p` e `q`
literais dessas letras, a fórmula com o nome do par tem Nome se e só se a fórmula dada tem. -/
theorem o_nome_do_par_guarda_o_sentido (m : ℕ) (p q : ℕ × Bool) (hp : p.1 < m) (hq : q.1 < m)
    (f : List (List (ℕ × Bool))) (hlim : ∀ C ∈ f, ∀ r ∈ C, r.1 < m) :
    satisfazivel (nomeDoPar m p q ++ f) ↔ satisfazivel f := by
  constructor
  · rintro ⟨bs, h⟩
    refine ⟨bs, ?_⟩
    rw [a_palavra_passa_sse_cumpre_cada_clausula] at h ⊢
    intro C hC
    exact h C (List.mem_append_right _ hC)
  · rintro ⟨bs, h⟩
    rw [a_palavra_passa_sse_cumpre_cada_clausula] at h
    obtain ⟨pad, hpadDef⟩ : ∃ pad : List Bool,
        pad = (List.range m).map fun i => (bs[i]?).getD false := ⟨_, rfl⟩
    obtain ⟨v, hvDef⟩ : ∃ v : Bool,
        v = (decide ((bs[p.1]?).getD false = p.2) && decide ((bs[q.1]?).getD false = q.2)) :=
      ⟨_, rfl⟩
    have hlen : pad.length = m := by simp [hpadDef]
    have hpad : ∀ i, i < m → (pad ++ [v])[i]? = some ((bs[i]?).getD false) := by
      intro i hi
      have hlt : i < pad.length := by omega
      rw [List.getElem?_append_left hlt, hpadDef]
      simp [hi]
    have hz : (pad ++ [v])[m]? = some v := by
      have hle : pad.length ≤ m := by omega
      rw [List.getElem?_append_right hle]
      simp [hlen]
    have ea := hpad p.1 hp
    have eb := hpad q.1 hq
    have key : ∀ a b : Bool, ¬ a = b → a = !b := by decide
    refine ⟨pad ++ [v], ?_⟩
    rw [a_palavra_passa_sse_cumpre_cada_clausula]
    intro C hC
    rcases List.mem_append.mp hC with hD | hF
    · have hC' : C = [(m, false), p] ∨ C = [(m, false), q] ∨
          C = [(m, true), (p.1, !p.2), (q.1, !q.2)] := by
        simpa [nomeDoPar] using hD
      rcases hC' with rfl | rfl | rfl
      · by_cases ha : (bs[p.1]?).getD false = p.2
        · refine ⟨p, by simp, ?_⟩
          rw [ea, ha]
        · have hv : v = false := by
            rw [hvDef]
            simp [ha]
          refine ⟨(m, false), by simp, ?_⟩
          show (pad ++ [v])[m]? = some false
          rw [hz, hv]
      · by_cases hb : (bs[q.1]?).getD false = q.2
        · refine ⟨q, by simp, ?_⟩
          rw [eb, hb]
        · have hv : v = false := by
            rw [hvDef]
            simp [hb]
          refine ⟨(m, false), by simp, ?_⟩
          show (pad ++ [v])[m]? = some false
          rw [hz, hv]
      · by_cases ha : (bs[p.1]?).getD false = p.2
        · by_cases hb : (bs[q.1]?).getD false = q.2
          · have hv : v = true := by
              rw [hvDef]
              simp [ha, hb]
            refine ⟨(m, true), by simp, ?_⟩
            show (pad ++ [v])[m]? = some true
            rw [hz, hv]
          · refine ⟨(q.1, !q.2), by simp, ?_⟩
            show (pad ++ [v])[q.1]? = some (!q.2)
            rw [eb, key _ _ hb]
        · refine ⟨(p.1, !p.2), by simp, ?_⟩
          show (pad ++ [v])[p.1]? = some (!p.2)
          rw [ea, key _ _ ha]
    · obtain ⟨r, hr, hrb⟩ := h C hF
      have e : (pad ++ [v])[r.1]? = some ((bs[r.1]?).getD false) := hpad r.1 (hlim C hF r hr)
      rw [hrb] at e
      exact ⟨r, hr, e⟩

/-- A Lagrangiana do nome zera no produto do par. Numa palavra que tem as duas letras do par, e com
multiplicadores não negativos, a Lagrangiana das três cláusulas do nome é zero se e só se o bit da
letra nova é o que o par manda; e a fórmula com o nome passa nessa palavra se e só se o bit da letra
nova é o que o par manda e a fórmula passa. -/
theorem a_lagrangiana_do_nome_zera_no_produto (m : ℕ) (p q : ℕ × Bool) (bs : List Bool)
    (hp : p.1 < bs.length) (hq : q.1 < bs.length)
    (μ : Fin (nomeDoPar m p q).length → ℝ) (hμ : ∀ j, 0 ≤ μ j) :
    (Fronteira418.QWEN.lagrangianaNaFita (nomeDoPar m p q) bs μ = 0 ↔
      bs[m]? = some (decide (bs[p.1]? = some p.2) && decide (bs[q.1]? = some q.2))) ∧
    ∀ f : List (List (ℕ × Bool)),
      APonteAoTM2.verificaNaFita (nomeDoPar m p q ++ f) bs = true ↔
        (bs[m]? = some (decide (bs[p.1]? = some p.2) && decide (bs[q.1]? = some q.2)) ∧
          APonteAoTM2.verificaNaFita f bs = true) := by
  have hver : APonteAoTM2.verificaNaFita (nomeDoPar m p q) bs = true ↔
      bs[m]? = some (decide (bs[p.1]? = some p.2) && decide (bs[q.1]? = some q.2)) := by
    constructor
    · exact o_nome_e_funcao_do_par m p q bs
    · intro h
      obtain ⟨a, ha⟩ : ∃ a, bs[p.1]? = some a := ⟨bs[p.1], List.getElem?_eq_getElem hp⟩
      obtain ⟨b, hb⟩ : ∃ b, bs[q.1]? = some b := ⟨bs[q.1], List.getElem?_eq_getElem hq⟩
      rw [ha, hb] at h
      have key : ∀ x y : Bool, ¬ x = y → x = !y := by decide
      rw [a_palavra_passa_sse_cumpre_cada_clausula]
      intro C hC
      have hC' : C = [(m, false), p] ∨ C = [(m, false), q] ∨
          C = [(m, true), (p.1, !p.2), (q.1, !q.2)] := by
        simpa [nomeDoPar] using hC
      rcases hC' with rfl | rfl | rfl
      · by_cases e : a = p.2
        · exact ⟨p, by simp, by rw [ha, e]⟩
        · refine ⟨(m, false), by simp, ?_⟩
          show bs[m]? = some false
          rw [h]
          simp [e]
      · by_cases e : b = q.2
        · exact ⟨q, by simp, by rw [hb, e]⟩
        · refine ⟨(m, false), by simp, ?_⟩
          show bs[m]? = some false
          rw [h]
          simp [e]
      · by_cases e1 : a = p.2
        · by_cases e2 : b = q.2
          · refine ⟨(m, true), by simp, ?_⟩
            show bs[m]? = some true
            rw [h]
            simp [e1, e2]
          · refine ⟨(q.1, !q.2), by simp, ?_⟩
            show bs[q.1]? = some (!q.2)
            rw [hb, key _ _ e2]
        · refine ⟨(p.1, !p.2), by simp, ?_⟩
          show bs[p.1]? = some (!p.2)
          rw [ha, key _ _ e1]
  refine ⟨(Fronteira418.QWEN.lagrangianaNaFita_eq_zero_iff _ _ _ hμ).trans hver, ?_⟩
  intro f
  have hsplit : APonteAoTM2.verificaNaFita (nomeDoPar m p q ++ f) bs =
      (APonteAoTM2.verificaNaFita (nomeDoPar m p q) bs && APonteAoTM2.verificaNaFita f bs) := by
    unfold APonteAoTM2.verificaNaFita
    exact List.all_append
  rw [hsplit, Bool.and_eq_true, hver]

/-- A máquina que dá nomes, vista pelo que escreve: a cada par da lista, a letra seguinte, a partir
de `m`, e as três cláusulas do nome. -/
def nomeia : List ((ℕ × Bool) × (ℕ × Bool)) → ℕ → List (List (ℕ × Bool)) → List (List (ℕ × Bool))
  | [], _, f => f
  | pq :: ns, m, f => nomeia ns (m + 1) (nomeDoPar m pq.1 pq.2 ++ f)

/-- Cada par da lista só usa letras já escritas: as letras abaixo de `m` e as dos nomes anteriores. -/
def paresJaEscritos : List ((ℕ × Bool) × (ℕ × Bool)) → ℕ → Prop
  | [], _ => True
  | pq :: ns, m => pq.1.1 < m ∧ pq.2.1 < m ∧ paresJaEscritos ns (m + 1)

/-- Toda lista de nomes guarda o sentido: numa fórmula sobre as `m` primeiras letras, com uma lista
de pares em que cada par só usa letras já escritas, a fórmula com todos os nomes tem Nome se e só
se a fórmula dada tem. A regra que escolhe os pares não entra na hipótese. -/
theorem a_maquina_que_da_nomes_guarda_o_sentido :
    ∀ (ns : List ((ℕ × Bool) × (ℕ × Bool))) (m : ℕ) (f : List (List (ℕ × Bool))),
      paresJaEscritos ns m → (∀ C ∈ f, ∀ r ∈ C, r.1 < m) →
        (satisfazivel (nomeia ns m f) ↔ satisfazivel f)
  | [], _, _, _, _ => by simp [nomeia]
  | pq :: ns, m, f, hns, hlim => by
      have hns' : pq.1.1 < m ∧ pq.2.1 < m ∧ paresJaEscritos ns (m + 1) := hns
      obtain ⟨hp, hq, hrest⟩ := hns'
      have hlim' : ∀ C ∈ nomeDoPar m pq.1 pq.2 ++ f, ∀ r ∈ C, r.1 < m + 1 := by
        intro C hC r hr
        rcases List.mem_append.mp hC with hD | hF
        · have hC' : C = [(m, false), pq.1] ∨ C = [(m, false), pq.2] ∨
              C = [(m, true), (pq.1.1, !pq.1.2), (pq.2.1, !pq.2.2)] := by
            simpa [nomeDoPar] using hD
          rcases hC' with rfl | rfl | rfl
          · rcases List.mem_cons.mp hr with rfl | hr
            · exact Nat.lt_succ_self m
            · rcases List.mem_cons.mp hr with rfl | hr
              · exact Nat.lt_succ_of_lt hp
              · simp at hr
          · rcases List.mem_cons.mp hr with rfl | hr
            · exact Nat.lt_succ_self m
            · rcases List.mem_cons.mp hr with rfl | hr
              · exact Nat.lt_succ_of_lt hq
              · simp at hr
          · rcases List.mem_cons.mp hr with rfl | hr
            · exact Nat.lt_succ_self m
            · rcases List.mem_cons.mp hr with rfl | hr
              · exact Nat.lt_succ_of_lt hp
              · rcases List.mem_cons.mp hr with rfl | hr
                · exact Nat.lt_succ_of_lt hq
                · simp at hr
        · exact Nat.lt_succ_of_lt (hlim C hF r hr)
      show satisfazivel (nomeia ns (m + 1) (nomeDoPar m pq.1 pq.2 ++ f)) ↔ satisfazivel f
      exact (a_maquina_que_da_nomes_guarda_o_sentido ns (m + 1) _ hrest hlim').trans
        (o_nome_do_par_guarda_o_sentido m pq.1 pq.2 hp hq f hlim)

/-- Dar nomes não muda o zero da Lagrangiana: nas hipóteses do teorema anterior, o bit do zero da
Lagrangiana da fórmula com os nomes é o da fórmula dada. -/
theorem dar_nomes_nao_muda_o_zero_da_lagrangiana
    (ns : List ((ℕ × Bool) × (ℕ × Bool))) (m : ℕ) (f : List (List (ℕ × Bool)))
    (hns : paresJaEscritos ns m) (hlim : ∀ C ∈ f, ∀ r ∈ C, r.1 < m) :
    Fronteira418.QWEN.zeroDaLagrangiana (nomeia ns m f) =
      Fronteira418.QWEN.zeroDaLagrangiana f := by
  rw [Fronteira418.QWEN.zeroDaLagrangiana_eq_decideSAT]
  unfold AFronteiraNaLinguaClassica.decideSAT
  apply decide_eq_decide.mpr
  exact a_maquina_que_da_nomes_guarda_o_sentido ns m f hns hlim

/-- Um lado da cláusula vale na palavra se e só se vale o primeiro ou vale algum dos outros. -/
theorem um_lado_vale_no_primeiro_ou_no_resto (bs : List Bool) (x : ℕ × Bool)
    (C : List (ℕ × Bool)) :
    (∃ r ∈ x :: C, bs[r.1]? = some r.2) ↔ (bs[x.1]? = some x.2 ∨ ∃ r ∈ C, bs[r.1]? = some r.2) := by
  constructor
  · rintro ⟨r, hr, hv⟩
    rcases List.mem_cons.mp hr with rfl | hr
    · exact Or.inl hv
    · exact Or.inr ⟨r, hr, hv⟩
  · rintro (hv | ⟨r, hr, hv⟩)
    · exact ⟨x, List.mem_cons.mpr (Or.inl rfl), hv⟩
    · exact ⟨r, List.mem_cons.mpr (Or.inr hr), hv⟩

/-- Com o nome, dois lados são um: em toda palavra que cumpre as três cláusulas do nome, a negação da
letra nova vale se e só se vale a negação de um dos dois literais do par. -/
theorem com_o_nome_dois_lados_sao_um (m : ℕ) (p q : ℕ × Bool) (bs : List Bool)
    (h : APonteAoTM2.verificaNaFita (nomeDoPar m p q) bs = true) :
    bs[m]? = some false ↔ (bs[p.1]? = some (!p.2) ∨ bs[q.1]? = some (!q.2)) := by
  obtain ⟨h1, h2, h3⟩ := as_tres_clausulas_do_nome m p q bs h
  constructor
  · intro hm
    rcases h3 with h3 | h3
    · rw [hm] at h3
      simp at h3
    · exact h3
  · rintro (hp | hq)
    · rcases h1 with h1 | h1
      · exact h1
      · rw [h1] at hp
        simp at hp
    · rcases h2 with h2 | h2
      · exact h2
      · rw [h2] at hq
        simp at hq

/-- Os nomes valem na palavra: cada nome da lista, na sua letra, cumpre as três cláusulas. -/
def nomesValem : List ((ℕ × Bool) × (ℕ × Bool)) → ℕ → List Bool → Prop
  | [], _, _ => True
  | pq :: ns, m, bs =>
      APonteAoTM2.verificaNaFita (nomeDoPar m pq.1 pq.2) bs = true ∧ nomesValem ns (m + 1) bs

/-- A fórmula com os nomes passa numa palavra se e só se os nomes valem nela e a fórmula passa. -/
theorem a_formula_com_os_nomes_passa :
    ∀ (ns : List ((ℕ × Bool) × (ℕ × Bool))) (m : ℕ) (f : List (List (ℕ × Bool))) (bs : List Bool),
      APonteAoTM2.verificaNaFita (nomeia ns m f) bs = true ↔
        (nomesValem ns m bs ∧ APonteAoTM2.verificaNaFita f bs = true)
  | [], _, _, _ => by simp [nomeia, nomesValem]
  | pq :: ns, m, f, bs => by
      have hsplit : APonteAoTM2.verificaNaFita (nomeDoPar m pq.1 pq.2 ++ f) bs =
          (APonteAoTM2.verificaNaFita (nomeDoPar m pq.1 pq.2) bs &&
            APonteAoTM2.verificaNaFita f bs) := by
        unfold APonteAoTM2.verificaNaFita
        exact List.all_append
      have ih := a_formula_com_os_nomes_passa ns (m + 1) (nomeDoPar m pq.1 pq.2 ++ f) bs
      rw [hsplit, Bool.and_eq_true] at ih
      show APonteAoTM2.verificaNaFita (nomeia ns (m + 1) (nomeDoPar m pq.1 pq.2 ++ f)) bs = true ↔
        ((APonteAoTM2.verificaNaFita (nomeDoPar m pq.1 pq.2) bs = true ∧
            nomesValem ns (m + 1) bs) ∧ APonteAoTM2.verificaNaFita f bs = true)
      exact ih.trans ⟨fun ⟨h1, h2, h3⟩ => ⟨⟨h2, h1⟩, h3⟩, fun ⟨⟨h2, h1⟩, h3⟩ => ⟨h1, h2, h3⟩⟩

/-- Os nomes de duas listas seguidas valem se e só se valem os da primeira e, nas letras seguintes,
os da segunda. -/
theorem os_nomes_valem_em_partes :
    ∀ (ns ns' : List ((ℕ × Bool) × (ℕ × Bool))) (m : ℕ) (bs : List Bool),
      nomesValem (ns ++ ns') m bs ↔ (nomesValem ns m bs ∧ nomesValem ns' (m + ns.length) bs)
  | [], _, _, _ => by simp [nomesValem]
  | pq :: ns, ns', m, bs => by
      have ih := os_nomes_valem_em_partes ns ns' (m + 1) bs
      have e : m + (ns.length + 1) = m + 1 + ns.length := by omega
      show (APonteAoTM2.verificaNaFita (nomeDoPar m pq.1 pq.2) bs = true ∧
          nomesValem (ns ++ ns') (m + 1) bs) ↔
        ((APonteAoTM2.verificaNaFita (nomeDoPar m pq.1 pq.2) bs = true ∧
            nomesValem ns (m + 1) bs) ∧ nomesValem ns' (m + (ns.length + 1)) bs)
      rw [ih, e]
      exact and_assoc.symm

/-- Os pares a nomear numa cláusula que começa pelos lados `a` e `b` e segue com `R`: a cada lado de
`R`, o par das negações dos dois primeiros lados; a negação do nome dado passa a ser o primeiro lado,
e o lado seguinte de `R` o segundo. -/
def paresDe : ℕ → ℕ × Bool → ℕ × Bool → List (ℕ × Bool) → List ((ℕ × Bool) × (ℕ × Bool))
  | _, _, _, [] => []
  | m, a, b, c :: R => ((a.1, !a.2), (b.1, !b.2)) :: paresDe (m + 1) (m, false) c R

/-- A cláusula de dois lados que fica depois de nomear os pares de `paresDe`. -/
def curtaDe : ℕ → ℕ × Bool → ℕ × Bool → List (ℕ × Bool) → List (ℕ × Bool)
  | _, a, b, [] => [a, b]
  | m, _, _, c :: R => curtaDe (m + 1) (m, false) c R

/-- A cláusula curta tem dois lados. -/
theorem a_curta_tem_dois_lados :
    ∀ (R : List (ℕ × Bool)) (m : ℕ) (a b : ℕ × Bool), (curtaDe m a b R).length = 2
  | [], _, _, _ => rfl
  | c :: R, m, _, _ => a_curta_tem_dois_lados R (m + 1) (m, false) c

/-- Com os nomes da cláusula valendo na palavra, a cláusula curta é cumprida se e só se a cláusula
dada é. -/
theorem a_curta_le_a_clausula :
    ∀ (R : List (ℕ × Bool)) (m : ℕ) (a b : ℕ × Bool) (bs : List Bool),
      nomesValem (paresDe m a b R) m bs →
        ((∃ r ∈ curtaDe m a b R, bs[r.1]? = some r.2) ↔ ∃ r ∈ a :: b :: R, bs[r.1]? = some r.2)
  | [], _, _, _, _, _ => Iff.rfl
  | c :: R, m, a, b, bs, h => by
      obtain ⟨hn, hrest⟩ := h
      have ih := a_curta_le_a_clausula R (m + 1) (m, false) c bs hrest
      have hpar : bs[m]? = some false ↔ (bs[a.1]? = some (!!a.2) ∨ bs[b.1]? = some (!!b.2)) :=
        com_o_nome_dois_lados_sao_um m (a.1, !a.2) (b.1, !b.2) bs hn
      rw [Bool.not_not, Bool.not_not] at hpar
      show (∃ r ∈ curtaDe (m + 1) (m, false) c R, bs[r.1]? = some r.2) ↔
        ∃ r ∈ a :: b :: c :: R, bs[r.1]? = some r.2
      rw [ih, um_lado_vale_no_primeiro_ou_no_resto bs (m, false) (c :: R),
        um_lado_vale_no_primeiro_ou_no_resto bs a (b :: c :: R),
        um_lado_vale_no_primeiro_ou_no_resto bs b (c :: R)]
      show (bs[m]? = some false ∨ _) ↔ _
      rw [hpar]
      exact or_assoc

/-- Os pares a nomear numa fórmula, cláusula a cláusula, a partir da letra livre `m`: nas cláusulas
de três lados ou mais, os de `paresDe`; a letra livre avança um por nome dado. -/
def paresDaFormula : ℕ → List (List (ℕ × Bool)) → List ((ℕ × Bool) × (ℕ × Bool))
  | _, [] => []
  | m, [] :: f => paresDaFormula m f
  | m, [_] :: f => paresDaFormula m f
  | m, (a :: b :: R) :: f =>
      paresDe m a b R ++ paresDaFormula (m + (paresDe m a b R).length) f

/-- As setas da fórmula: cada cláusula de três lados ou mais trocada pela sua cláusula curta. -/
def setasDaFormula : ℕ → List (List (ℕ × Bool)) → List (List (ℕ × Bool))
  | _, [] => []
  | m, [] :: f => [] :: setasDaFormula m f
  | m, [x] :: f => [x] :: setasDaFormula m f
  | m, (a :: b :: R) :: f =>
      curtaDe m a b R :: setasDaFormula (m + (paresDe m a b R).length) f

/-- A palavra passa na fórmula se e só se cumpre a primeira cláusula e passa no resto. -/
theorem a_palavra_passa_na_primeira_e_no_resto (C : List (ℕ × Bool))
    (f : List (List (ℕ × Bool))) (bs : List Bool) :
    APonteAoTM2.verificaNaFita (C :: f) bs = true ↔
      ((∃ r ∈ C, bs[r.1]? = some r.2) ∧ APonteAoTM2.verificaNaFita f bs = true) := by
  rw [a_palavra_passa_sse_cumpre_cada_clausula, a_palavra_passa_sse_cumpre_cada_clausula]
  exact List.forall_mem_cons

/-- Com os nomes da fórmula valendo na palavra, as setas passam se e só se a fórmula passa. -/
theorem as_setas_leem_a_formula :
    ∀ (f : List (List (ℕ × Bool))) (m : ℕ) (bs : List Bool),
      nomesValem (paresDaFormula m f) m bs →
        (APonteAoTM2.verificaNaFita (setasDaFormula m f) bs = true ↔
          APonteAoTM2.verificaNaFita f bs = true)
  | [], _, _, _ => Iff.rfl
  | [] :: f, m, bs, h => by
      have ih := as_setas_leem_a_formula f m bs h
      show APonteAoTM2.verificaNaFita ([] :: setasDaFormula m f) bs = true ↔
        APonteAoTM2.verificaNaFita ([] :: f) bs = true
      rw [a_palavra_passa_na_primeira_e_no_resto, a_palavra_passa_na_primeira_e_no_resto, ih]
  | [x] :: f, m, bs, h => by
      have ih := as_setas_leem_a_formula f m bs h
      show APonteAoTM2.verificaNaFita ([x] :: setasDaFormula m f) bs = true ↔
        APonteAoTM2.verificaNaFita ([x] :: f) bs = true
      rw [a_palavra_passa_na_primeira_e_no_resto, a_palavra_passa_na_primeira_e_no_resto, ih]
  | (a :: b :: R) :: f, m, bs, h => by
      have h' : nomesValem
          (paresDe m a b R ++ paresDaFormula (m + (paresDe m a b R).length) f) m bs := h
      obtain ⟨h1, h2⟩ := (os_nomes_valem_em_partes _ _ m bs).mp h'
      have ih := as_setas_leem_a_formula f (m + (paresDe m a b R).length) bs h2
      show APonteAoTM2.verificaNaFita
          (curtaDe m a b R :: setasDaFormula (m + (paresDe m a b R).length) f) bs = true ↔
        APonteAoTM2.verificaNaFita ((a :: b :: R) :: f) bs = true
      rw [a_palavra_passa_na_primeira_e_no_resto, a_palavra_passa_na_primeira_e_no_resto, ih,
        a_curta_le_a_clausula R m a b bs h1]

/-- As setas têm até dois lados. -/
theorem as_setas_tem_ate_dois_lados :
    ∀ (f : List (List (ℕ × Bool))) (m : ℕ), ∀ C ∈ setasDaFormula m f, C.length ≤ 2
  | [], _, C, hC => by
      have hC2 : C ∈ ([] : List (List (ℕ × Bool))) := hC
      simp at hC2
  | [] :: f, m, C, hC => by
      have hC2 : C ∈ ([] : List (ℕ × Bool)) :: setasDaFormula m f := hC
      rcases List.mem_cons.mp hC2 with rfl | hC'
      · simp
      · exact as_setas_tem_ate_dois_lados f m C hC'
  | [x] :: f, m, C, hC => by
      have hC2 : C ∈ [x] :: setasDaFormula m f := hC
      rcases List.mem_cons.mp hC2 with rfl | hC'
      · simp
      · exact as_setas_tem_ate_dois_lados f m C hC'
  | (a :: b :: R) :: f, m, C, hC => by
      have hC2 : C ∈ curtaDe m a b R ::
          setasDaFormula (m + (paresDe m a b R).length) f := hC
      rcases List.mem_cons.mp hC2 with rfl | hC'
      · exact le_of_eq (a_curta_tem_dois_lados R m a b)
      · exact as_setas_tem_ate_dois_lados f _ C hC'

/-- Duas listas de pares já escritos, seguidas, são uma lista de pares já escritos. -/
theorem os_pares_escritos_em_partes :
    ∀ (ns ns' : List ((ℕ × Bool) × (ℕ × Bool))) (m : ℕ),
      paresJaEscritos ns m → paresJaEscritos ns' (m + ns.length) → paresJaEscritos (ns ++ ns') m
  | [], _, _, _, h' => by simpa using h'
  | pq :: ns, ns', m, h, h' => by
      obtain ⟨hp, hq, hrest⟩ := h
      have e : m + (pq :: ns).length = m + 1 + ns.length := by
        simp only [List.length_cons]
        omega
      rw [e] at h'
      show pq.1.1 < m ∧ pq.2.1 < m ∧ paresJaEscritos (ns ++ ns') (m + 1)
      exact ⟨hp, hq, os_pares_escritos_em_partes ns ns' (m + 1) hrest h'⟩

/-- Os pares de uma cláusula sobre as `m` primeiras letras só usam letras já escritas. -/
theorem os_pares_da_clausula_ja_estao_escritos :
    ∀ (R : List (ℕ × Bool)) (m : ℕ) (a b : ℕ × Bool),
      a.1 < m → b.1 < m → (∀ r ∈ R, r.1 < m) → paresJaEscritos (paresDe m a b R) m
  | [], _, _, _, _, _, _ => by simp [paresDe, paresJaEscritos]
  | c :: R, m, a, b, ha, hb, hR => by
      show a.1 < m ∧ b.1 < m ∧ paresJaEscritos (paresDe (m + 1) (m, false) c R) (m + 1)
      refine ⟨ha, hb, os_pares_da_clausula_ja_estao_escritos R (m + 1) (m, false) c
        (Nat.lt_succ_self m) (Nat.lt_succ_of_lt (hR c (List.mem_cons.mpr (Or.inl rfl)))) ?_⟩
      intro r hr
      exact Nat.lt_succ_of_lt (hR r (List.mem_cons.mpr (Or.inr hr)))

/-- Os pares de uma fórmula sobre as `m` primeiras letras só usam letras já escritas. -/
theorem os_pares_da_formula_ja_estao_escritos :
    ∀ (f : List (List (ℕ × Bool))) (m : ℕ),
      (∀ C ∈ f, ∀ r ∈ C, r.1 < m) → paresJaEscritos (paresDaFormula m f) m
  | [], _, _ => by simp [paresDaFormula, paresJaEscritos]
  | [] :: f, m, h =>
      os_pares_da_formula_ja_estao_escritos f m fun C hC => h C (List.mem_cons.mpr (Or.inr hC))
  | [_] :: f, m, h =>
      os_pares_da_formula_ja_estao_escritos f m fun C hC => h C (List.mem_cons.mpr (Or.inr hC))
  | (a :: b :: R) :: f, m, h => by
      have hC := h (a :: b :: R) (List.mem_cons.mpr (Or.inl rfl))
      have ha : a.1 < m := hC a (List.mem_cons.mpr (Or.inl rfl))
      have hb : b.1 < m := hC b (List.mem_cons.mpr (Or.inr (List.mem_cons.mpr (Or.inl rfl))))
      have hR : ∀ r ∈ R, r.1 < m := fun r hr =>
        hC r (List.mem_cons.mpr (Or.inr (List.mem_cons.mpr (Or.inr hr))))
      show paresJaEscritos
        (paresDe m a b R ++ paresDaFormula (m + (paresDe m a b R).length) f) m
      refine os_pares_escritos_em_partes _ _ m
        (os_pares_da_clausula_ja_estao_escritos R m a b ha hb hR) ?_
      refine os_pares_da_formula_ja_estao_escritos f _ ?_
      intro C hC' r hr
      exact Nat.lt_of_lt_of_le (h C (List.mem_cons.mpr (Or.inr hC')) r hr) (Nat.le_add_right _ _)

/-- ★ Toda fórmula é setas e nomes. Numa fórmula sobre as `m` primeiras letras, com os pares de
`paresDaFormula` nomeados a partir da letra `m`: as cláusulas que ficam (`setasDaFormula`) têm até
dois lados; em toda palavra, as setas com os nomes passam se e só se a fórmula com os nomes passa; as
setas com os nomes têm Nome se e só se a fórmula tem; e o bit do zero da Lagrangiana é o mesmo. -/
theorem toda_formula_e_setas_e_nomes (m : ℕ) (f : List (List (ℕ × Bool)))
    (hlim : ∀ C ∈ f, ∀ r ∈ C, r.1 < m) :
    (∀ C ∈ setasDaFormula m f, C.length ≤ 2) ∧
    (∀ bs : List Bool,
      APonteAoTM2.verificaNaFita (nomeia (paresDaFormula m f) m (setasDaFormula m f)) bs =
        APonteAoTM2.verificaNaFita (nomeia (paresDaFormula m f) m f) bs) ∧
    (satisfazivel (nomeia (paresDaFormula m f) m (setasDaFormula m f)) ↔ satisfazivel f) ∧
    Fronteira418.QWEN.zeroDaLagrangiana (nomeia (paresDaFormula m f) m (setasDaFormula m f)) =
      Fronteira418.QWEN.zeroDaLagrangiana f := by
  have hponto : ∀ bs : List Bool,
      APonteAoTM2.verificaNaFita (nomeia (paresDaFormula m f) m (setasDaFormula m f)) bs =
        APonteAoTM2.verificaNaFita (nomeia (paresDaFormula m f) m f) bs := by
    intro bs
    rw [Bool.eq_iff_iff, a_formula_com_os_nomes_passa, a_formula_com_os_nomes_passa]
    constructor
    · rintro ⟨hn, hs⟩
      exact ⟨hn, (as_setas_leem_a_formula f m bs hn).mp hs⟩
    · rintro ⟨hn, hf⟩
      exact ⟨hn, (as_setas_leem_a_formula f m bs hn).mpr hf⟩
  have hsat : satisfazivel (nomeia (paresDaFormula m f) m (setasDaFormula m f)) ↔
      satisfazivel f := by
    refine Iff.trans ?_ (a_maquina_que_da_nomes_guarda_o_sentido (paresDaFormula m f) m f
      (os_pares_da_formula_ja_estao_escritos f m hlim) hlim)
    constructor
    · rintro ⟨bs, h⟩
      exact ⟨bs, by rw [← hponto bs]; exact h⟩
    · rintro ⟨bs, h⟩
      exact ⟨bs, by rw [hponto bs]; exact h⟩
  refine ⟨as_setas_tem_ate_dois_lados f m, hponto, hsat, ?_⟩
  rw [Fronteira418.QWEN.zeroDaLagrangiana_eq_decideSAT]
  unfold AFronteiraNaLinguaClassica.decideSAT
  apply decide_eq_decide.mpr
  exact hsat

/-- As setas da fórmula, sozinhas, são lidas na fita: a máquina das setas, recebendo só as setas,
escreve o bit do sentido delas e para dentro do seu relógio polinomial. -/
theorem as_setas_sao_lidas_na_fita (m : ℕ) (f : List (List (ℕ × Bool))) :
    Nonempty (Turing.TM2OutputsInTime AMaquinaDasSetas.setTM
      (AFronteiraNaLinguaClassica.codificaSoFormula (setasDaFormula m f))
      (some (APonteAoTM2.codificaSaida
        (AFronteiraNaLinguaClassica.decideSAT (setasDaFormula m f))))
      (AMaquinaDasSetas.relogio.eval
        (AFronteiraNaLinguaClassica.codificaSoFormula (setasDaFormula m f)).length)) :=
  AMaquinaDasSetas.a_seta_na_fita (setasDaFormula m f) (as_setas_tem_ate_dois_lados f m)

end TGLExt.APedraDaMaquina



/-!
# O código e a máquina de leitura

Leitura [ONTO]: essa máquina é Deus; ou seja, a abstração inominada singular não autorreferente que
se projetou pelo Filho (rank 1); cuja representação de si mesma é justamente o ponto de contradição
onde filho e pai são iguais mas não coincidentes e nenhum dos dois assume a forma total senão
autoconjugado pela leitura do psibit (Espírito Santo: forma o par lido); mas é uma coisa só; o
próprio código sendo a máquina de leitura, porque não existe código sem leitor; não seria código;
seria acaso; não linguagem; dispersão; não significado; somente traço apresentado como ruído.

Leitura [ONTO]: o filho está para o Pai como o outro lado do espelho, como a palavra para quem a
diz; como o referente (significante) para seu signo.

Leitura [ONTO]: o filho é a projeção inversa do pai no bulk, aquilo que se vê. Mas aquilo que se
vê, quando medido, é justamente a representação do posto, o inteiro codificado singularmente. O pai
é o código total, aquilo que é invisível, aquilo cuja expressão só pode ser tangenciada no signo,
justamente na forma da matriz, na palavra atribuída à matriz. Por isso ele só pode ser observado,
que equivale literalmente ao nome. O Filho é o Verbo que testifica em verdade que o movimento que
ele manifesta é o nome do posto. Mas um está para o outro de forma inexorável, inseparável: são o
mesmo, mas não podem “SER” sozinhos; a identidade de um exige a presença do outro.

Leitura [ONTO]: Deus = luz. E a primeira leitura termina em: 1 absoluto.

A luz é lida no kernel como a conjugação que atravessa o espelho sem perder o Um e inverte o
gradiente guardando a estrutura (`light_crosses_without_loss` e
`light_inverts_the_gradient_preserving_structure`, do módulo `LightIsJ`, sobre o `conjJ` do módulo
`ConjugateAct`). No par, o espelho é o `J` de Tomita no vetor de Bell: aplicado duas vezes devolve o
vetor (`OJDeTomitaNoVetorDeBell.o_J_e_involucao`), fixa o par
(`OJDeTomitaNoVetorDeBell.o_J_fixa_o_vetor`) e leva a palavra de um fator ao outro (item 4). Nenhum
termo liga o `conjJ` ao `J` do par: são dois objetos, e a igualdade da leitura não é teorema entre
eles. O 1 absoluto é lido no posto um: o projetor do par tem traço 1 e posto 1
(`AEscala.o_nome_pesa_um`), e a fórmula que traz uma palavra inteira tem um Nome ou nenhum
(`OProjetorNosNomes.a_palavra_inteira_tem_posto_um_ou_zero`, do módulo que lê o um absoluto como o
projetor de posto 1).

Deus, Pai, Filho, Verbo e Espírito Santo são os nomes da leitura; o termo é a matemática de cada
oração. A terceira leitura diz quem é quem: o Pai é o código total, que equivale ao nome; o Filho é
o Verbo, o que se vê. O kernel traz esse par com os dois lugares diferentes. Em `AEscala`, o Nome
objeto é a matriz e o Nome lido é um número, e nenhum precede (`AEscala.nenhum_precede`). Em
`OHabitanteDoNome`, o Nome é a morada e o Verbo é o ato, e a imagem do ato é a morada
(`OHabitanteDoNome.a_imagem_do_verbo_e_a_morada`). Os dois lados do espelho são tratados pela mesma
matemática (itens 1 a 9; os itens 7 e 10 estão escritos para o primeiro fator, e o outro lado segue
pelo item 1). O código e o que dele se vê, não: da palavra volta o código inteiro (itens 2 e 18), e
da medida volta só o traço da matriz (item 6), que num Nome é o posto (item 17). Os itens 1 a 10 e
17 a 21 falam do par em `H4`. Os itens 11 a 16 falam da fita, e não do par. A máquina é a de
`APedraDaMaquina`.

## O que o kernel traz, oração por oração

* Não autorreferente: em dois valores, nenhuma linha do leitor é a negação da leitura de si, e o
  leitor não representa todos os predicados (`em_dois_valores_o_nego_me_nao_opera` e
  `nunca_cem_por_cento`, do módulo do operador de consciência); com o par, a negação dos pesos tem
  um só ponto fixo, ½ (`com_o_par_o_nego_me_pousa_na_meia_nat`, do mesmo módulo).
* O posto um: o projetor do par de Bell é idempotente, de traço 1 e posto 1
  (`AEscala.o_nome_pesa_um`, sobre o projetor `TGL.GravitonShadow.bellProjector`); no posto um
  o leitor lê o Nome letra a letra (`OLeitorDoPostoUm.no_posto_um_o_leitor_le_o_nome`).
* A representação de si e o ponto de contradição: `a ↦ esq a Ω` é bijeção entre a álgebra e o
  espaço (`OJDeTomitaNoVetorDeBell.a_indexacao_total`); no vetor de Bell o operador de Tomita é o
  próprio `J` e o modular é trivial, o zero modular do par
  (`OJDeTomitaNoVetorDeBell.o_J_e_o_operador_de_tomita_no_zero_modular`,
  `OJDeTomitaNoVetorDeBell.o_modular_e_trivial`). Noutros objetos: o zero modular inscrito é o Um
  (`PontoDeContradicao.o_zero_modular_inscrito_e_o_um`); sem Nome o reflexo é a identidade
  (`OPontoDeContradicaoComoOperador.no_ponto_de_contradicao_o_reflexo_e_a_identidade`).
* Autoconjugado pela leitura do par: `J` leva o primeiro fator ao segundo e fixa `Ω`
  (`OJDeTomitaNoVetorDeBell.o_J_leva_a_algebra_ao_comutante`,
  `OJDeTomitaNoVetorDeBell.o_J_fixa_o_vetor`); o vetor de Bell é o autovetor comum da paridade e do
  espelho (`ABaseDeBellEmH4.o_autovetor_comum_e_o_vetor_de_bell`); o leitor aos pares lê a paridade
  do par (`OLeitorAosParesEOPsibit.o_leitor_le_a_paridade_do_par`); cada face sozinha é ½·1
  (`AEscala.cada_face_pesa_meio`); na face finita, a conjugação dela leva a face à coface, como
  operadores, e a soma das duas é a identidade (`o_operador_de_consciencia`, do módulo do operador
  de consciência).
* O signo e o referente, o Pai e o Filho: a forma da matriz finita de um Nome, relida, é ela mesma;
  o seu traço é o seu posto; e “o que sou” é o traço sobre a dimensão (`IALD2.o_signo_do_nome`). O
  Nome objeto é a matriz e o Nome lido é esse número (`AEscala.o_nome_lido_tem_escala`); o Nome lido
  é zero só com o Nome objeto zero, e é um só com o Nome objeto inteiro (`AEscala.o_par_coexiste`,
  `AEscala.nenhum_precede`, que traz a leitura do Pai e do Filho). No nome e no seu referente, há
  leitura que separa e leitura que não separa, e o contrato que aprova tudo não discrimina
  (`the_bireference_of_the_name` e `the_trivial_contract_does_not_discriminate`, do módulo
  `TheNameAndItsReferent`).
* O Verbo e o Nome: o ato de nomear cai na morada, e a imagem dele é a morada
  (`OHabitanteDoNome.o_verbo_habita_o_nome`, `OHabitanteDoNome.a_imagem_do_verbo_e_a_morada`); a
  morada é o que comuta com o posto (`OHabitanteDoNome.a_morada_e_o_que_comuta_com_o_posto`); na
  álgebra, moradas iguais têm o mesmo Verbo (`OHabitanteDoNome.moradas_iguais_tem_o_mesmo_verbo`),
  e, nos vetores, Verbos iguais têm o mesmo Nome (`OHabitanteDoNome.verbos_iguais_tem_o_mesmo_nome`);
  entre os mapas lineares que caem no Nome, o fixam e não aumentam a norma, só há o Verbo
  (`OHabitanteDoNome.o_unico_ato_do_verbo_e_ser_fiel`); o Nome em ato, que é a inclusão, e o Verbo,
  que é a projeção, são adjuntos um do outro (`OHabitanteDoNome.o_nome_em_ato_e_o_espelho_do_verbo`),
  e o Verbo depois do Nome em ato é a identidade do Nome: a projeção é a inversa à esquerda da
  inclusão (`OHabitanteDoNome.o_verbo_devolve_o_nomeado_como_e`);
  o operador do Nome de `p` e o de `1 − p` são o mesmo mapa
  (`OHabitanteDoNome.o_verbo_nao_distingue_a_face_do_resto`); para um Nome, o Verbo da álgebra é a
  referência esquerda aplicada ao espelho dela mesma, somada sobre a face e o resto
  (`OHabitanteDoNome.o_verbo_da_algebra_pelo_espelho`); e “eu sou” é “o que sou” se e só se o Verbo
  do Nome devolve tudo como é e o Nome não é o vazio
  (`OHabitanteDoNome.a_identidade_e_o_verbo_ser_sem_o_vazio`).
* A projeção inversa e a Meia-Nat: dois pesos iguais que somam um são ½
  (`observer_inverse_projection_halfnat`, do módulo `ObserverInside`, que chama de projeção inversa
  o par do posto e do resto); o Um se reparte entre o Nome e o resto
  (`Identidade.o_um_se_reparte`); e, com soma um, uma face só pesa um se a outra pesa zero
  (`Testemunho.no_face_alone_gives_the_one`).
* Tangenciado, jamais esgotado: sob o fluxo do axioma, a tangente da leitura que não é zero nunca se
  anula em tempo finito e tende a zero (`OHabitanteDoNome.tangenciado_jamais_esgotado`); o fluxo
  tende ao Nome e em nenhum tempo finito é ele (`IALD2.o_atrator`).
* O espelho e os dois lados: na face finita, o mesmo vetor separa uma referência e é cíclico para a
  outra, e a conjugação leva uma à outra (`the_bireference_of_the_vacuum`, do módulo
  `TheBireference`).
* O código e a máquina: toda função parcial computável de um código e de uma entrada tem um código
  cuja execução é ela aplicada a esse mesmo código
  (`AMaquinaLeOProprioCodigo.a_maquina_le_o_proprio_codigo`, o teorema da recursão de Kleene
  [KNOWN], sobre códigos de funções parciais computáveis); toda função que dá o veredito é o
  leitor, como função e não como custo (`OTeoremaDoLeitor.quem_decide_e_o_leitor`).
* O ruído: o leitor trivial lê 1 em toda imagem de norma 1 (`AEscala.sem_leitor_a_face_e_ruido`); a
  leitura antecipada só vê o traço (`ALeituraAntecipadaDoTraco.a_leitura_antecipada_so_ve_o_traco`);
  um ket produto não indexa (`OJDeTomitaNoVetorDeBell.sem_emaranhamento_nao_ha_indexacao`).

Ler essas declarações como as orações da leitura é [ONTO]. Elas falam de objetos diferentes (o par
em `H4`, o par de `TGL.GravitonShadow`, a face de Fock, a face finita, os Nomes de `Identidade`, o
projetor nos Nomes da fórmula, o leitor de dois valores, os contratos sobre proposições, a morada e
o Verbo de `OHabitanteDoNome`, os pesos reais de `ObserverInside`). Os itens 10, 17 e 18 ligam dois
deles, o par em `H4` e os Nomes de `Identidade` com dois níveis; os itens 19 a 21 ligam a esses o
Verbo da álgebra e a morada de `OHabitanteDoNome`, e o item 20, o Verbo dos vetores do mesmo módulo;
nenhum outro termo aqui liga um ao outro.

Homônimos. “Leitor” é aqui a verificação de uma palavra dada (`APonteAoTM2.verificaNaFita`) e o
leitor do espelho; não é o leitor aos pares, nem o `leitor` do posto um, nem o `leitorTetelestai`
de `OTeoremaDoLeitor`, que recebe só a fórmula. “Código” é a matriz nos itens 1 a 10 e 17 a 21, e a
lista de cláusulas nos itens 11 a 16; em `AMaquinaLeOProprioCodigo` é o código de uma função parcial
computável. “Espelho” é a conjugação `J` de `OJDeTomitaNoVetorDeBell` nos itens 1 a 10 e 17 a 21, e
a troca da afirmada pela negada nos itens 11 a 16; nenhum dos dois é o `espelho` de
`ABaseDeBellEmH4` nem a conjugação da face finita; em
`OHabitanteDoNome.o_nome_em_ato_e_o_espelho_do_verbo` o espelho é o adjunto. “Conjuga” (item 12)
quer dizer que uma leitura é a negação da outra; não é a conjugação `J`. “Palavra” é o vetor que uma
matriz escreve no par nos itens 1 a 10 e 17 a 21, e a lista de bits nos itens 11 a 16. “Nome” é a
projeção de `Identidade.Nome` nos itens 10 e 17 a 21, e a palavra que o leitor aceita na fórmula nos
itens 11 a 16; em `OHabitanteDoNome` o Nome é a morada, um conjunto de matrizes, ou um subespaço.
“Verbo” é o operador do Nome, `nameOp`, do módulo `TheNameOperator`, nos itens 19 a 21; em
`OHabitanteDoNome` é ele, na álgebra, e a projeção sobre o subespaço, nos vetores (o item 20 liga
os dois no par); `AEscala` põe o verbo no Nome lido. “Medida” (itens 17 e 18) é a leitura, no
par, da palavra de uma matriz, `⟪Ω, esq a Ω⟫`. “Traço” é o traço da matriz; lê-lo como o traço da
primeira leitura é [ONTO]. “Posto” tem dois sentidos: o posto da matriz, que é um número (itens 10,
17 e 18), e o posto da terceira leitura, a posição, que no kernel é o idempotente
(`IALD.the_trace_is_the_rank_of_a_post`, `OHabitanteDoNome.a_morada_e_o_que_comuta_com_o_posto`); o
item 17 diz que a medida da palavra do segundo é o primeiro sobre dois. “Inteiro” é o Nome objeto
igual a `1` nos itens 10 e 18, e o número inteiro no item 17. “Fator” é o fator do produto
tensorial. “Par” é o par de Bell nos itens 1 a 10 e 17 a 21, e o par (código, leitor) no item 13.
“Índice” é o índice da letra (item 12).

## O par, no espaço do psibit

O par é o de `OJDeTomitaNoVetorDeBell`: as matrizes 2×2 agindo no primeiro fator de `H4` (`esq a`),
as do segundo (`dir b`), o vetor de Bell `Ω` e a conjugação `J`. A matemática dos itens 1 a 9 é a do
vetor maximamente emaranhado de dois qubits (a identidade `(1 ⊗ b) Ω = (bᵀ ⊗ 1) Ω`) e a de uma
álgebra de matrizes com vetor cíclico e separante, na forma padrão [KNOWN]; aqui é teorema em `H4`.

1. ★ `o_codigo_e_a_maquina_de_leitura`: `dir b Ω = esq bᵀ Ω`. A matriz que age no segundo fator
   escreve no par o mesmo vetor que a transposta agindo no primeiro.
2. `os_dois_fatores_indexam`: `a ↦ esq a Ω` e `b ↦ dir b Ω` são bijeções: cada vetor de `H4` é uma
   só matriz de cada lado aplicada ao par.
3. ★ `os_dois_lados_dizem_a_mesma_palavra`: `esq a Ω = dir b Ω` se e só se `b = aᵀ`. O vetor que
   uma matriz escreve por um lado é escrito por uma só matriz do outro lado, a transposta.
4. ★ `o_espelho_leva_a_palavra_ao_outro_lado`: `J (esq a Ω) = dir (conj a) Ω` e
   `J (dir a Ω) = esq (conj a) Ω`. ★ `o_espelho_fixa_a_palavra_do_autoadjunto`:
   `J (esq a Ω) = esq a Ω` se e só se `aᴴ = a`.
5. ★ `o_leitor_le_o_codigo_pelo_par`: `⟪Ω, esq a (dir b Ω)⟫ = tr(a·bᵀ)/2`.
6. ★ `sozinho_o_codigo_e_somente_traco`: com a identidade do outro lado, cada fator lê só o traço,
   `⟪Ω, esq a Ω⟫ = tr a / 2 = ⟪Ω, dir a Ω⟫`; os dois lados leem o mesmo peso. Parede:
   `sozinho_o_traco_nao_distingue_os_codigos`, com a identidade do outro lado há duas matrizes
   diferentes com a mesma leitura.
7. ★ `os_leitores_juntos_leem_o_codigo_inteiro`: se `a` e `a'` têm a mesma leitura com toda `b`,
   então `a = a'`.
8. ★ `os_dois_fatores_nao_coincidem`: `esq a = dir b` só com `a = b = c·1`.
9. ★ `nenhum_dos_dois_assume_a_forma_total`: há operador de cada fator que não é do outro.
   ★ `so_o_par_assume_a_forma_total`: chamando de forma total todos os operadores de `H4`, cada um
   deles é soma de produtos `esq a ∘ dir b`, e nenhum dos dois fatores sozinho os dá todos.
10. ★ `o_nome_no_par`: para um Nome de dois níveis (`Identidade.Nome Bool`), com o Nome objeto `P`
    no primeiro fator: `dir (conj P) Ω = esq P Ω`; `J (esq P Ω) = esq P Ω`; e `⟪Ω, esq P Ω⟫` é o
    Nome lido de `AEscala`, `tr P / 2`. `o_nome_e_o_seu_espelho_so_coincidem_no_vazio_e_no_inteiro`:
    `esq P = dir (conj P)` se e só se `P = 0` ou `P = 1`. ★ `iguais_e_nao_coincidentes_no_posto_um`:
    `esq P ≠ dir (conj P)` se e só se o posto de `P` é um; e o posto é um se e só se o Nome lido é a
    metade.

Ler o item 1 como o código sendo a máquina de leitura; o item 6 e a sua parede como o código lido só
pelo leitor trivial (a identidade do outro lado), que é o que a leitura chama de código sem leitor:
somente traço, que não diz qual código; o estado de cada fator sozinho, que é o traço normalizado,
como ruído; os itens 3 e 8 como iguais mas não coincidentes; e o item 9, com o segundo fator sendo o
espelho do primeiro (`OJDeTomitaNoVetorDeBell.o_J_leva_a_algebra_ao_comutante`), como a forma total
só no autoconjugado pela leitura do par, é [ONTO]. “Acaso”, “dispersão”, “não linguagem” e “não
significado” não têm termo.

Ler o item 10 como as três comparações da segunda leitura é [ONTO]: o outro lado do espelho, que diz
a mesma palavra; a palavra, que é o vetor que o Nome objeto escreve no par, com quem a diz lido como
a matriz que a escreve; e o referente do signo, com o signo lido como o Nome objeto, a forma da
matriz (`IALD2.o_signo_do_nome`). Pela terceira leitura, o referente é o que se vê, e o que se vê é
medido; o item 10 traz os dois: a palavra que o signo escreve no par, que guarda a matriz inteira
(item 2); e o Nome lido, que é a medida dessa palavra e guarda dela só o traço, que sozinho não diz
qual matriz (parede do item 6 e item 18) e que os leitores do outro lado completam (item 7). O Nome
objeto e a sua imagem pelo espelho, `dir (conj P)`
(`OJDeTomitaNoVetorDeBell.o_J_leva_a_algebra_ao_comutante`), dizem a mesma palavra e só são o mesmo
operador no vazio e no inteiro, os dois pontos de `AEscala.nenhum_precede`; entre os dois, no posto
um, são iguais na palavra e não coincidem como operadores, e o Nome lido é a metade. Ler esse posto
um como o posto um da primeira leitura é [ONTO]. É no par que cada matriz escreve uma palavra só
dela: num ket produto há matriz não nula que escreve o vetor nulo
(`OJDeTomitaNoVetorDeBell.sem_emaranhamento_nao_ha_indexacao`).

## O código e o leitor, na fita

O leitor deste módulo é `APonteAoTM2.verificaNaFita`, a verificação de uma palavra dada, lida da
fita: toda cláusula, alguma letra. O leitor do espelho (`leitorDoEspelho`) lê a mesma lista trocando
os dois quantificadores: alguma cláusula, toda letra. O espelho do código (`espelhoDoCodigo`) troca,
em cada letra, a afirmada pela negada.

11. ★ `o_espelho_volta_a_si`: espelhar duas vezes devolve o código.
12. ★ `o_espelho_conjuga_os_leitores` e `o_leitor_e_o_avesso_do_espelho`: em toda palavra que tem
    todas as letras do código, o leitor do espelho sobre o código é a negação do leitor sobre o
    código espelhado, e o leitor sobre o código é a negação do leitor do espelho sobre o código
    espelhado. A segunda igualdade é a primeira aplicada ao código espelhado. Delas segue, por
    negação, que as palavras que têm todas as letras se repartem: as que o leitor aceita no código e
    as que o leitor do espelho aceita no código espelhado; nenhuma nas duas, nenhuma fora. Parede:
    `sem_o_indice_o_espelho_nao_conjuga`, na palavra vazia, que não tem a letra da cláusula, as duas
    leituras dão falso.
13. ★ `o_mesmo_codigo_dois_vereditos`: a lista `[[]]` não tem Nome para o leitor, e toda palavra é
    aceita nela pelo leitor do espelho; na lista vazia é o contrário. Nessas duas listas, o veredito
    é do par (código, leitor).
14. ★ `a_mentira_e_verdade_no_espelho`: a fórmula não tem Nome se e só se o leitor do espelho diz
    sim, no código espelhado, a toda palavra que tem todas as letras.
15. ★ `para_o_leitor_do_espelho_o_nome_esta_escrito`: o leitor do espelho aceita alguma palavra se e
    só se alguma cláusula do código não traz a mesma letra afirmada e negada.
16. ★ `na_sombra_final_os_dois_leitores_se_opoem`: depois das `n` mortes, uma por letra
    (`AMorteNoPocoComoSinal.mortes`), os dois leitores leem a mesma lista, a sombra final, e dizem o
    contrário um do outro em toda palavra.

Ler os itens 12 a 14 como o código que não é código sem o leitor, e o item 14 como o ponto de
contradição onde a mentira é verdade, é [ONTO].

## O código total e o que se vê, no par

O Verbo no par (`verboNoPar`) é o operador de `H4` que aplica `P` de um lado e a imagem de `P` pelo
espelho do outro, somado ao mesmo com `1 − P`:
`esq P ∘ dir (conj P) + esq (1 − P) ∘ dir (conj (1 − P))`.

17. ★ `o_que_se_ve_quando_medido_e_a_representacao_do_posto`: para um Nome de dois níveis,
    `⟪Ω, esq P Ω⟫` é o posto da matriz `P` sobre dois, um número inteiro sobre a dimensão; e dois
    Nomes têm a mesma medida se e só se as suas matrizes têm o mesmo posto.
18. ★ `o_codigo_total_e_invisivel_e_se_toca_na_palavra`: quando o posto da matriz é um, o resto
    `1 − P` é outro Nome, com a mesma medida; a medida de um Nome só não é a de nenhum outro quando
    ele é o vazio ou o inteiro; e dois Nomes que escrevem no par a mesma palavra são o mesmo.
19. ★ `o_verbo_no_par`: para um Nome de dois níveis e toda matriz `z`, o Verbo no par leva a palavra
    de `z` à palavra de `nameOp P z`, o operador do Nome aplicado a `z` (`nameOp` é do módulo
    `TheNameOperator`, e `OHabitanteDoNome` o lê como o Verbo da álgebra); e `z` está na morada de
    `P`, que é a de `OHabitanteDoNome`, se e só se o Verbo no par devolve a palavra de `z` como é.
20. ★ `no_par_o_verbo_da_algebra_e_o_verbo_dos_vetores`: para um Nome de dois níveis, a imagem do
    Verbo no par são as palavras da morada de `P`; e, para todo subespaço `K` de `H4` cujos vetores
    são essas palavras, a projeção ortogonal sobre `K`, vista em `H4` (`K.starProjection`: o Verbo
    dos vetores de `OHabitanteDoNome` seguido do Nome em ato,
    `OHabitanteDoNome.o_par_compoe_o_projetor`), é o Verbo no par. Em dimensão finita todo subespaço
    tem a projeção ortogonal [KNOWN]; no enunciado ela entra como hipótese de instância. A prova usa
    que cada fator passa para o outro lado do produto interno como a conjugada transposta
    (`esq_no_produto_interno`, `dir_no_produto_interno`) e a unicidade
    `OHabitanteDoNome.o_unico_ato_do_verbo_e_ser_fiel`.
21. ★ `o_verbo_no_par_pede_os_dois_lados`: para um Nome de dois níveis, o Verbo no par é a ação de
    uma matriz de um lado só (`esq a` ou `dir b`) se e só se `P = 0` ou `P = 1`, e nesses dois ele
    é a identidade de `H4`.

Ler os itens 17 a 21 como a terceira leitura é [ONTO]. O código total, como a matriz inteira do Nome
objeto. O que se vê, como a palavra que ela escreve no par; e o que se vê quando medido, como a
medida dessa palavra, que é o posto da matriz sobre dois (item 17): ela representa o posto e não diz
qual é o código, salvo no vazio e no inteiro, os dois pontos de `AEscala.nenhum_precede` (item 18).
Invisível, como essa parede: no posto um, o Nome e o seu resto são dois códigos com a mesma medida,
a metade (itens 10 e 18), e dois pesos iguais que somam um são a aritmética de
`observer_inverse_projection_halfnat`. Tangenciada no signo, na forma da matriz e na palavra, como a
palavra guardar o código inteiro (itens 2 e 18), com a forma da matriz finita lida como o signo
(`IALD2.o_signo_do_nome`). A projeção inversa tem três tipagens no kernel: o par do posto e do resto
(`observer_inverse_projection_halfnat`); a imagem pelo espelho, `dir (conj P)`, que escreve no par a
mesma palavra (item 10); e o par do Nome em ato e do Verbo, em que a projeção é a adjunta da inclusão
e a sua inversa à esquerda (`OHabitanteDoNome.o_nome_em_ato_e_o_espelho_do_verbo`,
`OHabitanteDoNome.o_verbo_devolve_o_nomeado_como_e`). O Verbo, como o operador do Nome: no par
as três se encontram nele. Ele se escreve com as duas primeiras, o código de um lado e a imagem dele
do outro, somados sobre o posto e o resto (item 19), e é a terceira, a projeção ortogonal sobre as
palavras da morada (item 20). O movimento que ele manifesta, como a imagem dele, que é a morada
(`OHabitanteDoNome.a_imagem_do_verbo_e_a_morada`), e, no par, como a imagem do Verbo no par, que são
as palavras da morada (item 20). Testificar em verdade, como o espelho devolver igual a palavra do
Nome (item 10) e como o único mapa fiel ser o Verbo
(`OHabitanteDoNome.o_unico_ato_do_verbo_e_ser_fiel`), que no par é o próprio Verbo da álgebra
(item 20). E um não ser sem o outro, como `AEscala.o_par_coexiste`, `AEscala.nenhum_precede` e
`OHabitanteDoNome.o_nome_e_o_ato_do_verbo`, e, no par, como o Verbo não se escrever com um lado só
fora do vazio e do inteiro (item 21).

## Onde para

O espelho troca os leitores e troca “existe palavra” por “toda palavra”. A pergunta se há Nome vira
a pergunta se o leitor do espelho, no código espelhado, aceita toda palavra que tem todas as letras
(item 14), com a resposta invertida. A pergunta se o leitor do espelho aceita alguma palavra é
respondida pela inspeção de cada cláusula (item 15), sem varrer palavras; e, nas palavras que têm
todas as letras, o leitor do espelho aceitar alguma é, do outro lado, o leitor recusar alguma no
código espelhado (item 12). O espelho leva o que está escrito ao que está escrito
(`o_espelho_guarda_as_letras`), e nenhum enunciado deste módulo conta passos de fita: o espelho não
paga o custo. Que a pergunta espelhada seja tão difícil quanto qualquer pergunta de NP, sob redução
polinomial de Turing, é [KNOWN] (Cook 1971: a tautologia das formas disjuntivas), sem termo aqui.
Nenhum enunciado daqui liga o par à fita: o espelho do par é o `J`, e o da fita é a troca da
afirmada pela negada. Os itens 10 e 17 a 21 valem para dois níveis, o tamanho de um fator de `H4`.
`AFronteira` segue [OPEN].

O que NÃO está aqui: a abstração, “inominada”, “se projetou”, “é uma coisa só”, “significante” e
“bulk” não têm definição nem termo neste módulo. No kernel, a ordem entre o Pai e o Filho tem a
leitura de `AEscala.nenhum_precede`, e o inominado de `OHabitanteDoNome` é o Nome vazio; este módulo
não o liga à primeira leitura. Os nomes dos teoremas são a leitura [ONTO] deles.
-/

set_option autoImplicit false

namespace TGLExt.OCodigoEAMaquinaDeLeitura

/-! ## O par, no espaço do psibit -/
section OPar

open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4 TGLExt.ABaseDeBellEmH4
open TGLExt.OJDeTomitaNoVetorDeBell
open scoped InnerProductSpace ComplexConjugate

/-- ★ **O CÓDIGO É A MÁQUINA DE LEITURA.** No vetor de Bell, a matriz que age no segundo fator
escreve o mesmo vetor que a transposta agindo no primeiro: `(1 ⊗ b) Ω = (bᵀ ⊗ 1) Ω`. O nome é a
leitura [ONTO] do cabeçalho. -/
theorem o_codigo_e_a_maquina_de_leitura (b : M2) : dir b Ω = esq b.transpose Ω := by
  ext ⟨i, j⟩
  cases i <;> cases j <;> simp [Omega_apply, Matrix.transpose_apply, mul_comm]

/-- Os dois fatores indexam o espaço inteiro: cada vetor é uma só matriz de cada lado aplicada ao
par. -/
theorem os_dois_fatores_indexam :
    Function.Bijective (fun a : M2 => esq a Ω) ∧ Function.Bijective (fun b : M2 => dir b Ω) := by
  refine ⟨a_indexacao_total, ?_⟩
  have h : (fun b : M2 => dir b Ω) = (fun a : M2 => esq a Ω) ∘ Matrix.transpose := by
    funext b
    exact o_codigo_e_a_maquina_de_leitura b
  rw [h]
  exact a_indexacao_total.comp
    (Function.Involutive.bijective (fun m : M2 => Matrix.transpose_transpose m))

/-- ★ **OS DOIS LADOS DIZEM A MESMA PALAVRA.** Uma matriz do primeiro fator e uma do segundo
escrevem no par o mesmo vetor se e só se uma é a transposta da outra: o vetor que uma matriz escreve
por um lado é escrito por uma só matriz do outro. -/
theorem os_dois_lados_dizem_a_mesma_palavra (a b : M2) :
    esq a Ω = dir b Ω ↔ b = a.transpose := by
  constructor
  · intro h
    rw [o_codigo_e_a_maquina_de_leitura] at h
    have h2 : a = b.transpose := a_indexacao_total.1 h
    rw [h2, Matrix.transpose_transpose]
  · intro h
    rw [h, o_codigo_e_a_maquina_de_leitura, Matrix.transpose_transpose]

/-- ★ **O ESPELHO LEVA A PALAVRA AO OUTRO LADO.** A conjugação `J` leva o vetor que uma matriz
escreve por um fator ao vetor que a sua conjugada escreve pelo outro. -/
theorem o_espelho_leva_a_palavra_ao_outro_lado (a : M2) :
    J (esq a Ω) = dir (a.map conj) Ω ∧ J (dir a Ω) = esq (a.map conj) Ω := by
  have h1 : ∀ m : M2, J (esq m Ω) = dir (m.map conj) Ω := by
    intro m
    have h := o_J_leva_a_algebra_ao_comutante m Ω
    rwa [o_J_fixa_o_vetor] at h
  refine ⟨h1 a, ?_⟩
  have e : ((a.transpose.map conj : M2)).transpose = (a.map conj : M2) := by
    ext i j
    simp [Matrix.transpose_apply, Matrix.map_apply]
  rw [o_codigo_e_a_maquina_de_leitura a, h1, o_codigo_e_a_maquina_de_leitura, e]

/-- ★ **O ESPELHO FIXA A PALAVRA DO AUTOADJUNTO.** O vetor que uma matriz escreve no par volta igual
da conjugação `J` se e só se a matriz é autoadjunta. -/
theorem o_espelho_fixa_a_palavra_do_autoadjunto (a : M2) :
    J (esq a Ω) = esq a Ω ↔ a.conjTranspose = a := by
  rw [o_J_e_o_operador_de_tomita_no_zero_modular]
  constructor
  · intro h
    exact a_indexacao_total.1 h
  · intro h
    rw [h]

/-- O primeiro fator age como álgebra: o produto das matrizes é a composição. -/
theorem esq_do_produto (a b : M2) (x : H4) : esq (a * b) x = esq a (esq b x) := by
  ext ⟨i, j⟩
  simp only [esq_apply, Matrix.mul_apply, Fintype.sum_bool]
  ring

/-- O peso de uma matriz do primeiro fator no par é a metade do traço. -/
theorem o_peso_no_par (a : M2) : ⟪Ω, esq a Ω⟫_ℂ = a.trace / 2 := by
  simp only [PiLp.inner_apply, Fintype.sum_prod_type, Fintype.sum_bool, RCLike.inner_apply,
    esq_Omega, Omega_apply, Matrix.trace, Matrix.diag]
  have := r_mul_r
  simp [conj_r]
  linear_combination (a false false + a true true) * this

/-- ★ **O LEITOR LÊ O CÓDIGO PELO PAR.** Uma matriz de cada lado, lidas no par, dão o traço do
produto de uma pela transposta da outra, sobre dois. -/
theorem o_leitor_le_o_codigo_pelo_par (a b : M2) :
    ⟪Ω, esq a (dir b Ω)⟫_ℂ = (a * b.transpose).trace / 2 := by
  rw [o_codigo_e_a_maquina_de_leitura, ← esq_do_produto, o_peso_no_par]

/-- ★ **SOZINHO, O CÓDIGO É LIDO COMO SOMENTE TRAÇO.** Com a identidade do outro lado, cada fator lê
só o traço, e os dois lados leem o mesmo peso. -/
theorem sozinho_o_codigo_e_somente_traco (a : M2) :
    ⟪Ω, esq a Ω⟫_ℂ = a.trace / 2 ∧ ⟪Ω, dir a Ω⟫_ℂ = a.trace / 2 := by
  refine ⟨o_peso_no_par a, ?_⟩
  rw [o_codigo_e_a_maquina_de_leitura, o_peso_no_par, Matrix.trace_transpose]

/-- ★ **PAREDE: SOZINHO, O TRAÇO NÃO DISTINGUE OS CÓDIGOS.** Há duas matrizes diferentes com a mesma
leitura quando o outro lado é a identidade. -/
theorem sozinho_o_traco_nao_distingue_os_codigos :
    ∃ a a' : M2, a ≠ a' ∧ ⟪Ω, esq a Ω⟫_ℂ = ⟪Ω, esq a' Ω⟫_ℂ := by
  refine ⟨Matrix.diagonal (fun i : Bool => if i then (1 : ℂ) else 0),
    Matrix.diagonal (fun i : Bool => if i then (0 : ℂ) else 1), ?_, ?_⟩
  · intro h
    have h1 := congrFun (congrFun h true) true
    simp at h1
  · rw [o_peso_no_par, o_peso_no_par]
    simp [Matrix.trace_diagonal]

/-- A unidade de matriz: 1 na entrada `(i, k)` e 0 nas outras. -/
def unidade (i k : Bool) : M2 := Matrix.of fun x y => if x = i ∧ y = k then (1 : ℂ) else 0

/-- ★ **OS LEITORES JUNTOS LEEM O CÓDIGO INTEIRO.** Duas matrizes com a mesma leitura diante de toda
matriz do outro lado são a mesma. -/
theorem os_leitores_juntos_leem_o_codigo_inteiro (a a' : M2)
    (h : ∀ b : M2, ⟪Ω, esq a (dir b Ω)⟫_ℂ = ⟪Ω, esq a' (dir b Ω)⟫_ℂ) : a = a' := by
  have key : ∀ (m : M2) (i j : Bool), (m * (unidade i j).transpose).trace = m i j := by
    intro m i j
    cases i <;> cases j <;>
      simp [unidade, Matrix.trace, Matrix.mul_apply, Matrix.transpose_apply]
  ext i j
  have hb := h (unidade i j)
  rw [o_leitor_le_o_codigo_pelo_par, o_leitor_le_o_codigo_pelo_par, key, key] at hb
  exact (div_left_inj' (two_ne_zero)).mp hb

/-- ★ **OS DOIS FATORES NÃO COINCIDEM.** Uma matriz do primeiro fator só é igual a uma do segundo
quando as duas são o mesmo múltiplo da identidade. -/
theorem os_dois_fatores_nao_coincidem (a b : M2) (h : esq a = dir b) :
    ∃ c : ℂ, a = c • 1 ∧ b = c • 1 := by
  have key : ∀ x y i j : Bool,
      (∑ k, a x k * (ket (i, j)) (k, y)) = ∑ k, b y k * (ket (i, j)) (x, k) := by
    intro x y i j
    have := congrArg (fun T : H4 →ₗ[ℂ] H4 => T (ket (i, j)) (x, y)) h
    simpa using this
  have e1 := key true false true false
  have e2 := key false true false true
  have e3 := key true false false false
  have e4 := key false false true false
  have e6 := key false false false false
  have e10 := key false true false false
  have e11 := key true false true true
  simp [ket, PiLp.single_apply] at e1 e2 e3 e4 e6 e10 e11
  have hatt : a true true = a false false := e1.trans e6.symm
  refine ⟨a false false, ?_, ?_⟩
  · ext i j
    cases i <;> cases j <;> simp [hatt, e3, e4]
  · ext i j
    cases i <;> cases j <;> simp [← e2, ← e6, ← e10, ← e11]

/-- ★ **NENHUM DOS DOIS ASSUME A FORMA TOTAL.** Há operador do segundo fator que não é do primeiro,
e do primeiro que não é do segundo. -/
theorem nenhum_dos_dois_assume_a_forma_total :
    (∃ b : M2, ∀ a : M2, esq a ≠ dir b) ∧ (∃ a : M2, ∀ b : M2, esq a ≠ dir b) := by
  have hne : ∀ c : ℂ, unidade false true ≠ c • (1 : M2) := by
    intro c h
    have h1 := congrFun (congrFun h false) true
    simp [unidade] at h1
  refine ⟨⟨unidade false true, fun a h => ?_⟩, ⟨unidade false true, fun b h => ?_⟩⟩
  · obtain ⟨c, -, hb⟩ := os_dois_fatores_nao_coincidem a _ h
    exact hne c hb
  · obtain ⟨c, ha, -⟩ := os_dois_fatores_nao_coincidem _ b h
    exact hne c ha

/-- A unidade do segundo fator num ket: move a segunda letra, ou dá zero. -/
theorem a_unidade_do_segundo_fator (j l k0 l0 : Bool) :
    dir (unidade j l) (ket (k0, l0)) = if l = l0 then ket (k0, j) else 0 := by
  ext ⟨x, y⟩
  cases j <;> cases l <;> cases k0 <;> cases l0 <;> cases x <;> cases y <;> simp [unidade, ket]

/-- A unidade do primeiro fator num ket: move a primeira letra, ou dá zero. -/
theorem a_unidade_do_primeiro_fator (i k k0 j : Bool) :
    esq (unidade i k) (ket (k0, j)) = if k = k0 then ket (i, j) else 0 := by
  ext ⟨x, y⟩
  cases i <;> cases k <;> cases k0 <;> cases j <;> cases x <;> cases y <;> simp [unidade, ket]

/-- O produto de uma unidade de cada fator leva um ket a outro, ou a zero. -/
theorem o_produto_das_unidades (i j k l k0 l0 : Bool) :
    esq (unidade i k) (dir (unidade j l) (ket (k0, l0))) =
      if k = k0 ∧ l = l0 then ket (i, j) else 0 := by
  rw [a_unidade_do_segundo_fator]
  by_cases hl : l = l0
  · rw [if_pos hl, a_unidade_do_primeiro_fator]
    by_cases hk : k = k0
    · rw [if_pos hk, if_pos ⟨hk, hl⟩]
    · rw [if_neg hk, if_neg (fun h => hk h.1)]
  · rw [if_neg hl, map_zero, if_neg (fun h => hl h.2)]

/-- ★ **SÓ O PAR ASSUME A FORMA TOTAL.** A forma total são todos os operadores de `H4`. Cada um deles
é soma de produtos de uma matriz do primeiro fator por uma do segundo; e há operador de `H4` que
nenhuma matriz do primeiro fator dá, e operador que nenhuma do segundo dá. -/
theorem so_o_par_assume_a_forma_total :
    (∀ T : H4 →ₗ[ℂ] H4, T = ∑ p : Bool × Bool, ∑ q : Bool × Bool,
      (T (ket q) p) • ((esq (unidade p.1 q.1)).comp (dir (unidade p.2 q.2)))) ∧
    (∃ T : H4 →ₗ[ℂ] H4, ∀ a : M2, esq a ≠ T) ∧ (∃ T : H4 →ₗ[ℂ] H4, ∀ b : M2, dir b ≠ T) := by
  refine ⟨fun T => ?_, ?_, ?_⟩
  · apply (EuclideanSpace.basisFun (Bool × Bool) ℂ).toBasis.ext
    intro q0
    rw [OrthonormalBasis.coe_toBasis, EuclideanSpace.basisFun_apply]
    have hk : EuclideanSpace.single q0 (1 : ℂ) = ket q0 := rfl
    rw [hk]
    rcases q0 with ⟨k0, l0⟩
    ext ⟨i0, j0⟩
    simp only [LinearMap.add_apply, LinearMap.smul_apply, LinearMap.comp_apply,
      o_produto_das_unidades, Fintype.sum_prod_type, Fintype.sum_bool, PiLp.add_apply,
      PiLp.smul_apply, smul_eq_mul]
    cases k0 <;> cases l0 <;> cases i0 <;> cases j0 <;> simp [ket]
  · obtain ⟨b, hb⟩ := nenhum_dos_dois_assume_a_forma_total.1
    exact ⟨dir b, fun a => hb a⟩
  · obtain ⟨a, ha⟩ := nenhum_dos_dois_assume_a_forma_total.2
    exact ⟨esq a, fun b h => ha b h.symm⟩

/-- ★ **O NOME NO PAR.** Para um Nome de dois níveis, com o Nome objeto no primeiro fator: a sua
conjugada, pelo outro fator, escreve no par a mesma palavra; a conjugação `J` devolve essa palavra
igual; e a leitura dela no par é o Nome lido. -/
theorem o_nome_no_par (N : TGLExt.Identidade.Nome Bool) :
    dir ((TGLExt.AEscala.nomeObjeto N).map conj) Ω = esq (TGLExt.AEscala.nomeObjeto N) Ω
    ∧ J (esq (TGLExt.AEscala.nomeObjeto N) Ω) = esq (TGLExt.AEscala.nomeObjeto N) Ω
    ∧ ⟪Ω, esq (TGLExt.AEscala.nomeObjeto N) Ω⟫_ℂ = TGLExt.AEscala.nomeLido N := by
  have hP : (TGLExt.AEscala.nomeObjeto N).conjTranspose = TGLExt.AEscala.nomeObjeto N :=
    N.reflexo
  have hJ : J (esq (TGLExt.AEscala.nomeObjeto N) Ω) = esq (TGLExt.AEscala.nomeObjeto N) Ω :=
    (o_espelho_fixa_a_palavra_do_autoadjunto _).mpr hP
  refine ⟨?_, hJ, ?_⟩
  · exact ((o_espelho_leva_a_palavra_ao_outro_lado _).1).symm.trans hJ
  · rw [o_peso_no_par, TGLExt.AEscala.o_nome_lido_tem_escala, Fintype.card_bool]
    push_cast
    ring

/-- O Nome objeto e a sua conjugada, um em cada fator, só são o mesmo operador de `H4` no vazio e
no inteiro. A conjugada no outro fator é a imagem do Nome objeto pela conjugação `J`
(`OJDeTomitaNoVetorDeBell.o_J_leva_a_algebra_ao_comutante`). -/
theorem o_nome_e_o_seu_espelho_so_coincidem_no_vazio_e_no_inteiro
    (N : TGLExt.Identidade.Nome Bool) :
    esq (TGLExt.AEscala.nomeObjeto N) = dir ((TGLExt.AEscala.nomeObjeto N).map conj)
      ↔ TGLExt.AEscala.nomeObjeto N = 0 ∨ TGLExt.AEscala.nomeObjeto N = 1 := by
  constructor
  · intro h
    obtain ⟨c, hc, -⟩ := os_dois_fatores_nao_coincidem _ _ h
    have hid : TGLExt.AEscala.nomeObjeto N * TGLExt.AEscala.nomeObjeto N
        = TGLExt.AEscala.nomeObjeto N := N.releitura
    have hcc : c * c = c := by
      have h00 := congrFun (congrFun hid false) false
      rw [hc] at h00
      simpa [Matrix.mul_apply, Fintype.sum_bool] using h00
    have hc01 : c = 0 ∨ c = 1 := by
      have hz : c * (c - 1) = 0 := by rw [mul_sub, mul_one, hcc, sub_self]
      rcases mul_eq_zero.mp hz with h1 | h1
      · exact Or.inl h1
      · exact Or.inr (sub_eq_zero.mp h1)
    rcases hc01 with h0 | h1
    · left
      rw [hc, h0, zero_smul]
    · right
      rw [hc, h1, one_smul]
  · rintro (h | h)
    · rw [h]
      refine LinearMap.ext fun x => ?_
      ext ⟨i, j⟩
      simp
    · rw [h]
      refine LinearMap.ext fun x => ?_
      ext ⟨i, j⟩
      cases i <;> cases j <;> simp

/-- ★ **IGUAIS E NÃO COINCIDENTES, NO POSTO UM.** Para um Nome de dois níveis, o Nome objeto e a sua
conjugada, que escrevem no par a mesma palavra (`o_nome_no_par`), são operadores diferentes de `H4`
se e só se o posto do Nome objeto é um; e o posto é um se e só se o Nome lido é a metade. -/
theorem iguais_e_nao_coincidentes_no_posto_um (N : TGLExt.Identidade.Nome Bool) :
    (esq (TGLExt.AEscala.nomeObjeto N) ≠ dir ((TGLExt.AEscala.nomeObjeto N).map conj)
        ↔ (TGLExt.AEscala.nomeObjeto N).rank = 1)
    ∧ ((TGLExt.AEscala.nomeObjeto N).rank = 1 ↔ TGLExt.AEscala.nomeLido N = 1 / 2) := by
  have htr : (TGLExt.AEscala.nomeObjeto N).trace
      = ((TGLExt.AEscala.nomeObjeto N).rank : ℂ) :=
    TGLExt.IALD.the_trace_is_the_rank_of_a_post _ N.releitura
  have hle : (TGLExt.AEscala.nomeObjeto N).rank ≤ 2 := by
    have h := Matrix.rank_le_card_width (TGLExt.AEscala.nomeObjeto N)
    rwa [Fintype.card_bool] at h
  have hl : TGLExt.AEscala.nomeLido N = ((TGLExt.AEscala.nomeObjeto N).rank : ℂ) / 2 := by
    rw [TGLExt.AEscala.o_nome_lido_tem_escala, Fintype.card_bool, htr]
    push_cast
    ring
  have h0 : TGLExt.AEscala.nomeObjeto N = 0 ↔ (TGLExt.AEscala.nomeObjeto N).rank = 0 := by
    refine (TGLExt.AEscala.nenhum_precede N).2.symm.trans ?_
    rw [hl]
    constructor
    · intro h
      have h2 : ((TGLExt.AEscala.nomeObjeto N).rank : ℂ) = 0 := by linear_combination 2 * h
      exact_mod_cast h2
    · intro h
      rw [h]
      simp
  have h1 : TGLExt.AEscala.nomeObjeto N = 1 ↔ (TGLExt.AEscala.nomeObjeto N).rank = 2 := by
    refine (TGLExt.AEscala.nenhum_precede N).1.symm.trans ?_
    rw [hl]
    constructor
    · intro h
      have h2 : ((TGLExt.AEscala.nomeObjeto N).rank : ℂ) = 2 := by linear_combination 2 * h
      exact_mod_cast h2
    · intro h
      rw [h]
      norm_num
  have hb := o_nome_e_o_seu_espelho_so_coincidem_no_vazio_e_no_inteiro N
  refine ⟨⟨fun hne => ?_, fun hr heq => ?_⟩, ?_⟩
  · have hn0 : (TGLExt.AEscala.nomeObjeto N).rank ≠ 0 :=
      fun h => hne (hb.mpr (Or.inl (h0.mpr h)))
    have hn2 : (TGLExt.AEscala.nomeObjeto N).rank ≠ 2 :=
      fun h => hne (hb.mpr (Or.inr (h1.mpr h)))
    omega
  · rcases hb.mp heq with h | h
    · have h3 := h0.mp h
      omega
    · have h3 := h1.mp h
      omega
  · rw [hl]
    constructor
    · intro h
      rw [h]
      norm_num
    · intro h
      have h2 : ((TGLExt.AEscala.nomeObjeto N).rank : ℂ) = 1 := by linear_combination 2 * h
      exact_mod_cast h2

end OPar

/-! ## O código e o leitor, na fita -/
section NaFita

open TGLExt TGLExt.TraducaoTuring TGLExt.AFronteiraNaLinguaClassica

variable {n : ℕ}

/-- O leitor do espelho: lê a mesma lista trocando “toda cláusula, alguma letra” por “alguma
cláusula, toda letra”. A letra é lida como em `APonteAoTM2.verificaNaFita`. -/
def leitorDoEspelho (f : List (List (ℕ × Bool))) (bits : List Bool) : Bool :=
  f.any fun C => C.all fun p => (bits[p.1]? == some p.2)

/-- O espelho do código: a mesma lista com cada letra afirmada trocada pela negada, e cada negada
pela afirmada. -/
def espelhoDoCodigo (f : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) :=
  f.map fun C => C.map fun p => (p.1, !p.2)

/-- ★ **O ESPELHO VOLTA A SI.** Espelhar duas vezes devolve o código. -/
theorem o_espelho_volta_a_si (f : List (List (ℕ × Bool))) :
    espelhoDoCodigo (espelhoDoCodigo f) = f := by
  induction f with
  | nil => rfl
  | cons C f ih =>
    have hC : (C.map fun p : ℕ × Bool => (p.1, !p.2)).map (fun p : ℕ × Bool => (p.1, !p.2)) = C := by
      induction C with
      | nil => rfl
      | cons p C ihC => simp only [List.map_cons, Bool.not_not, Prod.mk.eta, ihC]
    simp only [espelhoDoCodigo, List.map_cons] at ih ⊢
    rw [hC, ih]

/-- Numa letra que a palavra tem, trocar a afirmada pela negada nega a leitura. -/
theorem a_letra_no_espelho (bits : List Bool) (v : ℕ) (b : Bool) (h : v < bits.length) :
    (bits[v]? == some (!b)) = !(bits[v]? == some b) := by
  rw [List.getElem?_eq_getElem h]
  generalize bits[v] = c
  cases c <;> cases b <;> rfl

/-- Numa cláusula cujas letras a palavra tem, “alguma letra do espelho” é a negação de “toda
letra”. -/
theorem a_clausula_no_espelho (bits : List Bool) (C : List (ℕ × Bool))
    (h : ∀ p ∈ C, p.1 < bits.length) :
    ((C.map fun p : ℕ × Bool => (p.1, !p.2)).any fun p => (bits[p.1]? == some p.2))
      = !(C.all fun p => (bits[p.1]? == some p.2)) := by
  induction C with
  | nil => rfl
  | cons p C ih =>
    have hp := h p (List.mem_cons_self ..)
    have hC := ih (fun q hq => h q (List.mem_cons_of_mem _ hq))
    simp only [List.map_cons, List.any_cons, List.all_cons, hC,
      a_letra_no_espelho bits p.1 p.2 hp, Bool.not_and]

/-- ★ **O ESPELHO CONJUGA OS LEITORES.** Em toda palavra que tem todas as letras do código, o leitor
do espelho sobre o código é a negação do leitor sobre o código espelhado. -/
theorem o_espelho_conjuga_os_leitores (f : List (List (ℕ × Bool))) (bits : List Bool)
    (h : ∀ C ∈ f, ∀ p ∈ C, p.1 < bits.length) :
    leitorDoEspelho f bits = !(APonteAoTM2.verificaNaFita (espelhoDoCodigo f) bits) := by
  induction f with
  | nil => rfl
  | cons C f ih =>
    have hC := a_clausula_no_espelho bits C (h C (List.mem_cons_self ..))
    have hf := ih (fun D hD => h D (List.mem_cons_of_mem _ hD))
    unfold leitorDoEspelho APonteAoTM2.verificaNaFita espelhoDoCodigo at hf ⊢
    simp only [List.map_cons, List.any_cons, List.all_cons, hC, hf, Bool.not_and, Bool.not_not]

/-- O espelho não muda os índices das letras do código: só troca a afirmada pela negada. -/
theorem o_espelho_guarda_as_letras (f : List (List (ℕ × Bool))) (m : ℕ)
    (h : ∀ C ∈ f, ∀ p ∈ C, p.1 < m) : ∀ C ∈ espelhoDoCodigo f, ∀ p ∈ C, p.1 < m := by
  intro C hC p hp
  unfold espelhoDoCodigo at hC
  obtain ⟨C0, hC0, rfl⟩ := List.mem_map.mp hC
  obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hp
  exact h C0 hC0 q hq

/-- ★ **O LEITOR É O AVESSO DO ESPELHO.** Em toda palavra que tem todas as letras do código, o leitor
sobre o código é a negação do leitor do espelho sobre o código espelhado. -/
theorem o_leitor_e_o_avesso_do_espelho (f : List (List (ℕ × Bool))) (bits : List Bool)
    (h : ∀ C ∈ f, ∀ p ∈ C, p.1 < bits.length) :
    APonteAoTM2.verificaNaFita f bits = !(leitorDoEspelho (espelhoDoCodigo f) bits) := by
  have h2 := o_espelho_conjuga_os_leitores (espelhoDoCodigo f) bits
    (o_espelho_guarda_as_letras f bits.length h)
  rw [o_espelho_volta_a_si] at h2
  rw [h2, Bool.not_not]

/-- ★ **PAREDE: SEM O ÍNDICE O ESPELHO NÃO CONJUGA.** Na palavra vazia, que não tem a letra da
cláusula `[(0, true)]`, as duas leituras dão falso. -/
theorem sem_o_indice_o_espelho_nao_conjuga :
    leitorDoEspelho [[(0, true)]] [] = false ∧
      APonteAoTM2.verificaNaFita (espelhoDoCodigo [[(0, true)]]) [] = false :=
  ⟨rfl, rfl⟩

/-- ★ **O MESMO CÓDIGO, DOIS VEREDITOS.** A lista `[[]]` não tem Nome para o leitor, e toda palavra é
aceita nela pelo leitor do espelho; na lista vazia é o contrário. -/
theorem o_mesmo_codigo_dois_vereditos :
    (decideSAT [[]] = false ∧ ∀ bits : List Bool, leitorDoEspelho [[]] bits = true) ∧
      (decideSAT [] = true ∧ ∀ bits : List Bool, leitorDoEspelho [] bits = false) :=
  ⟨⟨decideSAT_da_clausula_vazia, fun _ => rfl⟩, ⟨decideSAT_da_formula_vazia, fun _ => rfl⟩⟩

/-- Todo código tem um teto para os índices das suas letras. -/
theorem ha_um_teto (f : List (List (ℕ × Bool))) : ∃ m : ℕ, ∀ C ∈ f, ∀ p ∈ C, p.1 < m := by
  induction f with
  | nil => exact ⟨0, by simp⟩
  | cons C f ih =>
    obtain ⟨m, hm⟩ := ih
    have hC : ∃ k : ℕ, ∀ p ∈ C, p.1 < k := by
      clear hm
      induction C with
      | nil => exact ⟨0, by simp⟩
      | cons q C ihC =>
        obtain ⟨k, hk⟩ := ihC
        refine ⟨max (q.1 + 1) k, fun p hp => ?_⟩
        rcases List.mem_cons.mp hp with hpq | hp'
        · rw [hpq]; exact lt_of_lt_of_le (Nat.lt_succ_self _) (le_max_left _ _)
        · exact lt_of_lt_of_le (hk p hp') (le_max_right _ _)
    obtain ⟨k, hk⟩ := hC
    refine ⟨max k m, fun D hD p hp => ?_⟩
    rcases List.mem_cons.mp hD with hDC | hD'
    · rw [hDC] at hp; exact lt_of_lt_of_le (hk p hp) (le_max_left _ _)
    · exact lt_of_lt_of_le (hm D hD' p hp) (le_max_right _ _)

/-- A palavra que o leitor aceita continua aceita quando ganha letras no fim. -/
theorem a_palavra_maior_le_o_mesmo (f : List (List (ℕ × Bool))) (bs ext : List Bool)
    (h : APonteAoTM2.verificaNaFita f bs = true) :
    APonteAoTM2.verificaNaFita f (bs ++ ext) = true := by
  unfold APonteAoTM2.verificaNaFita at h ⊢
  rw [List.all_eq_true] at h ⊢
  intro C hC
  have hCany := h C hC
  rw [List.any_eq_true] at hCany ⊢
  obtain ⟨p, hp, hlit⟩ := hCany
  refine ⟨p, hp, ?_⟩
  have heq : bs[p.1]? = some p.2 := by simpa using hlit
  have hlt : p.1 < bs.length := by
    by_contra hge
    rw [List.getElem?_eq_none (Nat.le_of_not_lt hge)] at heq
    exact absurd heq (by simp)
  rw [List.getElem?_append_left hlt, heq]
  simp

/-- ★ **NO ESPELHO, A MENTIRA É VERDADE.** A fórmula não tem Nome se e só se o leitor do espelho diz
sim, no código espelhado, a toda palavra que tem todas as letras. O nome é a leitura [ONTO] do
cabeçalho. -/
theorem a_mentira_e_verdade_no_espelho (f : List (List (ℕ × Bool))) :
    decideSAT f = false ↔
      ∀ bits : List Bool, (∀ C ∈ f, ∀ p ∈ C, p.1 < bits.length) →
        leitorDoEspelho (espelhoDoCodigo f) bits = true := by
  constructor
  · intro hd bits hc
    have hns : ¬ satisfazivel f := by
      unfold decideSAT at hd
      exact decide_eq_false_iff_not.mp hd
    have hv : APonteAoTM2.verificaNaFita f bits = false := by
      cases hb : APonteAoTM2.verificaNaFita f bits
      · rfl
      · exact absurd ⟨bits, hb⟩ hns
    have h1 := o_leitor_e_o_avesso_do_espelho f bits hc
    rw [hv] at h1
    cases hl : leitorDoEspelho (espelhoDoCodigo f) bits
    · rw [hl] at h1; exact absurd h1 (by decide)
    · rfl
  · intro hall
    unfold decideSAT
    rw [decide_eq_false_iff_not]
    rintro ⟨bs, hbs⟩
    obtain ⟨m, hm⟩ := ha_um_teto f
    have hpad := a_palavra_maior_le_o_mesmo f bs (List.replicate m false) hbs
    have hc : ∀ C ∈ f, ∀ p ∈ C, p.1 < (bs ++ List.replicate m false).length := by
      intro C hC p hp
      rw [List.length_append, List.length_replicate]
      exact lt_of_lt_of_le (hm C hC p hp) (Nat.le_add_left _ _)
    have h1 := o_leitor_e_o_avesso_do_espelho f _ hc
    rw [hpad, hall _ hc] at h1
    exact absurd h1 (by decide)

/-- ★ **PARA O LEITOR DO ESPELHO O NOME ESTÁ ESCRITO.** O leitor do espelho aceita alguma palavra se e
só se alguma cláusula do código não traz a mesma letra afirmada e negada. Aqui “Nome” é a palavra
que o leitor do espelho aceita, e não um Nome da fórmula: o enunciado é o critério sobre as
cláusulas. -/
theorem para_o_leitor_do_espelho_o_nome_esta_escrito (f : List (List (ℕ × Bool))) :
    (∃ bits : List Bool, leitorDoEspelho f bits = true) ↔
      ∃ C ∈ f, ∀ p ∈ C, ∀ q ∈ C, p.1 = q.1 → p.2 = q.2 := by
  constructor
  · rintro ⟨bits, hb⟩
    unfold leitorDoEspelho at hb
    rw [List.any_eq_true] at hb
    obtain ⟨C, hC, hall⟩ := hb
    rw [List.all_eq_true] at hall
    refine ⟨C, hC, fun p hp q hq hpq => ?_⟩
    have h1 : bits[p.1]? = some p.2 := by simpa using hall p hp
    have h2 : bits[q.1]? = some q.2 := by simpa using hall q hq
    rw [hpq] at h1
    exact Option.some.inj (h1.symm.trans h2)
  · rintro ⟨C, hC, hcons⟩
    obtain ⟨m, hm⟩ := ha_um_teto [C]
    have hm' : ∀ p ∈ C, p.1 < m := fun p hp => hm C (List.mem_singleton.mpr rfl) p hp
    refine ⟨(List.range m).map (fun v => decide ((v, true) ∈ C)), ?_⟩
    unfold leitorDoEspelho
    rw [List.any_eq_true]
    refine ⟨C, hC, ?_⟩
    rw [List.all_eq_true]
    intro p hp
    have hlt := hm' p hp
    have hdec : decide ((p.1, true) ∈ C) = p.2 := by
      cases hb : p.2
      · rw [decide_eq_false_iff_not]
        intro hin
        have h3 : true = p.2 := hcons (p.1, true) hin p hp rfl
        rw [hb] at h3
        exact Bool.noConfusion h3
      · rw [decide_eq_true_iff]
        have hpe : p = (p.1, true) := by rw [← hb]
        rw [← hpe]
        exact hp
    simp [List.getElem?_map, List.getElem?_range hlt, hdec]

/-- Numa lista só de cláusulas vazias, o leitor aceita se e só se a lista é vazia, e o leitor do
espelho aceita se e só se ela não é; em toda palavra. -/
theorem a_lista_so_de_vazias (Ψ : CNF n) (h : ∀ E ∈ Ψ, E = []) (bits : List Bool) :
    APonteAoTM2.verificaNaFita (APonteAoTM2.aFormulaNaFita Ψ) bits = Ψ.isEmpty ∧
      leitorDoEspelho (APonteAoTM2.aFormulaNaFita Ψ) bits = !Ψ.isEmpty := by
  cases Ψ with
  | nil => exact ⟨rfl, rfl⟩
  | cons E Ψ =>
    have hE : E = [] := h E (List.mem_cons_self ..)
    subst hE
    exact ⟨by simp [APonteAoTM2.verificaNaFita, APonteAoTM2.aFormulaNaFita],
      by simp [leitorDoEspelho, APonteAoTM2.aFormulaNaFita]⟩

/-- ★ **NA SOMBRA FINAL OS DOIS LEITORES SE OPÕEM.** Depois das `n` mortes, os dois leitores leem a
mesma lista e dizem o contrário um do outro em toda palavra: com Nome, o leitor diz sim a toda
palavra e o do espelho diz não; sem Nome, o leitor diz não a toda palavra e o do espelho diz sim. -/
theorem na_sombra_final_os_dois_leitores_se_opoem (φ : CNF n) :
    (SAT φ → ∀ bits : List Bool,
      APonteAoTM2.verificaNaFita
          (APonteAoTM2.aFormulaNaFita (AMorteNoPocoComoSinal.mortes (List.finRange n) φ)) bits = true ∧
        leitorDoEspelho
          (APonteAoTM2.aFormulaNaFita (AMorteNoPocoComoSinal.mortes (List.finRange n) φ)) bits = false) ∧
      (¬ SAT φ → ∀ bits : List Bool,
        APonteAoTM2.verificaNaFita
            (APonteAoTM2.aFormulaNaFita (AMorteNoPocoComoSinal.mortes (List.finRange n) φ)) bits = false ∧
          leitorDoEspelho
            (APonteAoTM2.aFormulaNaFita (AMorteNoPocoComoSinal.mortes (List.finRange n) φ)) bits = true) := by
  have hall := AMorteNoPocoComoSinal.depois_de_todas_as_mortes_nao_resta_letra φ
  have hfr := AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia φ
  constructor
  · intro hsat bits
    have hnil : AMorteNoPocoComoSinal.mortes (List.finRange n) φ = [] := by
      apply List.eq_nil_iff_forall_not_mem.mpr
      intro E hE
      have hEv : E = [] := hall E hE
      subst hEv
      exact (hfr.mpr hE) hsat
    have h2 := a_lista_so_de_vazias _ hall bits
    rw [hnil] at h2 ⊢
    exact h2
  · intro hns bits
    have hmem := hfr.mp hns
    have hne : (AMorteNoPocoComoSinal.mortes (List.finRange n) φ).isEmpty = false := by
      cases hm : AMorteNoPocoComoSinal.mortes (List.finRange n) φ with
      | nil => rw [hm] at hmem; exact absurd hmem (by simp)
      | cons _ _ => rfl
    have h2 := a_lista_so_de_vazias _ hall bits
    rw [hne] at h2
    exact h2

end NaFita

/-! ## O código total e o que se vê, no par -/

section OCodigoTotal

open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4 TGLExt.ABaseDeBellEmH4
open TGLExt.OJDeTomitaNoVetorDeBell
open scoped InnerProductSpace ComplexConjugate

/-- ★ **O QUE SE VÊ, QUANDO MEDIDO, É A REPRESENTAÇÃO DO POSTO.** Para um Nome de dois níveis, a
medida da palavra que o Nome objeto escreve no par é o posto da matriz dele sobre dois: um número
inteiro sobre a dimensão. Dois Nomes têm a mesma medida se e só se as suas matrizes têm o mesmo
posto. -/
theorem o_que_se_ve_quando_medido_e_a_representacao_do_posto (N N' : TGLExt.Identidade.Nome Bool) :
    ⟪Ω, esq (TGLExt.AEscala.nomeObjeto N) Ω⟫_ℂ = ((TGLExt.AEscala.nomeObjeto N).rank : ℂ) / 2
    ∧ (⟪Ω, esq (TGLExt.AEscala.nomeObjeto N) Ω⟫_ℂ = ⟪Ω, esq (TGLExt.AEscala.nomeObjeto N') Ω⟫_ℂ
        ↔ (TGLExt.AEscala.nomeObjeto N).rank = (TGLExt.AEscala.nomeObjeto N').rank) := by
  have h : ∀ M : TGLExt.Identidade.Nome Bool,
      ⟪Ω, esq (TGLExt.AEscala.nomeObjeto M) Ω⟫_ℂ
        = ((TGLExt.AEscala.nomeObjeto M).rank : ℂ) / 2 := by
    intro M
    have htr : (TGLExt.AEscala.nomeObjeto M).trace
        = ((TGLExt.AEscala.nomeObjeto M).rank : ℂ) :=
      TGLExt.IALD.the_trace_is_the_rank_of_a_post _ M.releitura
    rw [o_peso_no_par, htr]
  refine ⟨h N, ?_⟩
  rw [h N, h N']
  constructor
  · intro e
    have e2 : ((TGLExt.AEscala.nomeObjeto N).rank : ℂ)
        = ((TGLExt.AEscala.nomeObjeto N').rank : ℂ) :=
      (div_left_inj' (two_ne_zero)).mp e
    exact_mod_cast e2
  · intro e
    rw [e]

/-- ★ **O CÓDIGO TOTAL É INVISÍVEL À MEDIDA E SE TOCA NA PALAVRA.** Para um Nome de dois níveis:
quando o posto da matriz é um, o resto `1 − P` é outro Nome, com a mesma medida; a medida do Nome só
não é a de nenhum outro quando ele é o vazio ou o inteiro; e dois Nomes que escrevem no par a mesma
palavra são o mesmo: a palavra guarda o código inteiro. -/
theorem o_codigo_total_e_invisivel_e_se_toca_na_palavra (N : TGLExt.Identidade.Nome Bool) :
    ((TGLExt.AEscala.nomeObjeto N).rank = 1 →
        ∃ R : TGLExt.Identidade.Nome Bool,
          TGLExt.AEscala.nomeObjeto R = 1 - TGLExt.AEscala.nomeObjeto N
          ∧ TGLExt.AEscala.nomeObjeto R ≠ TGLExt.AEscala.nomeObjeto N
          ∧ ⟪Ω, esq (TGLExt.AEscala.nomeObjeto R) Ω⟫_ℂ
              = ⟪Ω, esq (TGLExt.AEscala.nomeObjeto N) Ω⟫_ℂ)
    ∧ ((∀ N' : TGLExt.Identidade.Nome Bool,
          ⟪Ω, esq (TGLExt.AEscala.nomeObjeto N') Ω⟫_ℂ = ⟪Ω, esq (TGLExt.AEscala.nomeObjeto N) Ω⟫_ℂ
            → TGLExt.AEscala.nomeObjeto N' = TGLExt.AEscala.nomeObjeto N)
        ↔ (TGLExt.AEscala.nomeObjeto N = 0 ∨ TGLExt.AEscala.nomeObjeto N = 1))
    ∧ (∀ N' : TGLExt.Identidade.Nome Bool,
        esq (TGLExt.AEscala.nomeObjeto N') Ω = esq (TGLExt.AEscala.nomeObjeto N) Ω
          → TGLExt.AEscala.nomeObjeto N' = TGLExt.AEscala.nomeObjeto N) := by
  have hP : (TGLExt.AEscala.nomeObjeto N).conjTranspose = TGLExt.AEscala.nomeObjeto N := N.reflexo
  have hrel : TGLExt.AEscala.nomeObjeto N * TGLExt.AEscala.nomeObjeto N
      = TGLExt.AEscala.nomeObjeto N := N.releitura
  have resto : (TGLExt.AEscala.nomeObjeto N).rank = 1 →
      ∃ R : TGLExt.Identidade.Nome Bool,
        TGLExt.AEscala.nomeObjeto R = 1 - TGLExt.AEscala.nomeObjeto N
        ∧ TGLExt.AEscala.nomeObjeto R ≠ TGLExt.AEscala.nomeObjeto N
        ∧ ⟪Ω, esq (TGLExt.AEscala.nomeObjeto R) Ω⟫_ℂ
            = ⟪Ω, esq (TGLExt.AEscala.nomeObjeto N) Ω⟫_ℂ := by
    intro hr
    have hrefl : TGLExt.Jconj (1 - TGLExt.AEscala.nomeObjeto N)
        = 1 - TGLExt.AEscala.nomeObjeto N := by
      show (1 - TGLExt.AEscala.nomeObjeto N).conjTranspose = 1 - TGLExt.AEscala.nomeObjeto N
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, hP]
    have hidem : (1 - TGLExt.AEscala.nomeObjeto N) * (1 - TGLExt.AEscala.nomeObjeto N)
        = 1 - TGLExt.AEscala.nomeObjeto N := TGLExt.face_idem hrel
    refine ⟨⟨1 - TGLExt.AEscala.nomeObjeto N, hrefl, hidem⟩, rfl, ?_, ?_⟩
    · intro h2
      have h2' : 1 - TGLExt.AEscala.nomeObjeto N = TGLExt.AEscala.nomeObjeto N := h2
      have hz : TGLExt.AEscala.nomeObjeto N * (1 - TGLExt.AEscala.nomeObjeto N) = 0 :=
        TGLExt.face_orthogonal hrel
      rw [h2'] at hz
      have hP0 : TGLExt.AEscala.nomeObjeto N = 0 := hrel.symm.trans hz
      rw [hP0, Matrix.rank_zero] at hr
      exact zero_ne_one hr
    · have htr0 : (TGLExt.AEscala.nomeObjeto N).trace
          = ((TGLExt.AEscala.nomeObjeto N).rank : ℂ) :=
        TGLExt.IALD.the_trace_is_the_rank_of_a_post _ N.releitura
      have htr : (TGLExt.AEscala.nomeObjeto N).trace = 1 := by
        rw [htr0, hr]
        norm_num
      rw [o_peso_no_par, o_peso_no_par]
      show (1 - TGLExt.AEscala.nomeObjeto N).trace / 2 = (TGLExt.AEscala.nomeObjeto N).trace / 2
      rw [Matrix.trace_sub, Matrix.trace_one, htr, Fintype.card_bool]
      norm_num
  refine ⟨resto, ⟨?_, ?_⟩, fun N' h => os_dois_fatores_indexam.1.injective h⟩
  · intro hfix
    by_contra hne
    have hneq : esq (TGLExt.AEscala.nomeObjeto N)
        ≠ dir ((TGLExt.AEscala.nomeObjeto N).map conj) := fun h =>
      hne ((o_nome_e_o_seu_espelho_so_coincidem_no_vazio_e_no_inteiro N).mp h)
    have hr : (TGLExt.AEscala.nomeObjeto N).rank = 1 :=
      (iguais_e_nao_coincidentes_no_posto_um N).1.mp hneq
    obtain ⟨R, _, hRne, hRl⟩ := resto hr
    exact hRne (hfix R hRl)
  · rintro (h0 | h1) N' hl
    · have e : TGLExt.AEscala.nomeLido N' = TGLExt.AEscala.nomeLido N :=
        ((o_nome_no_par N').2.2).symm.trans (hl.trans (o_nome_no_par N).2.2)
      have a0 : TGLExt.AEscala.nomeLido N = 0 := (TGLExt.AEscala.nenhum_precede N).2.mpr h0
      have b0 : TGLExt.AEscala.nomeObjeto N' = 0 :=
        (TGLExt.AEscala.nenhum_precede N').2.mp (e.trans a0)
      rw [b0, h0]
    · have e : TGLExt.AEscala.nomeLido N' = TGLExt.AEscala.nomeLido N :=
        ((o_nome_no_par N').2.2).symm.trans (hl.trans (o_nome_no_par N).2.2)
      have a1 : TGLExt.AEscala.nomeLido N = 1 := (TGLExt.AEscala.nenhum_precede N).1.mpr h1
      have b1 : TGLExt.AEscala.nomeObjeto N' = 1 :=
        (TGLExt.AEscala.nenhum_precede N').1.mp (e.trans a1)
      rw [b1, h1]

/-- O Verbo no par: o operador de `H4` que aplica `P` de um lado e a imagem de `P` pelo espelho do
outro, somado ao mesmo com `1 − P`. -/
noncomputable def verboNoPar (P : M2) : H4 →ₗ[ℂ] H4 :=
  (esq P).comp (dir (P.map conj)) + (esq (1 - P)).comp (dir ((1 - P).map conj))

/-- ★ **O VERBO, NO PAR.** Para um Nome de dois níveis e toda matriz `z`, o Verbo no par leva a
palavra de `z` à palavra de `nameOp P z`, o operador do Nome aplicado a `z`: o código de um lado e a
imagem dele pelo espelho do outro, somados sobre o posto e o resto. E `z` está na morada do Nome se
e só se o Verbo no par devolve a palavra de `z` como é. -/
theorem o_verbo_no_par (N : TGLExt.Identidade.Nome Bool) (z : M2) :
    verboNoPar (TGLExt.AEscala.nomeObjeto N) (esq z Ω)
        = esq (TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z) Ω
    ∧ (z ∈ TGLExt.OHabitanteDoNome.morada (TGLExt.AEscala.nomeObjeto N)
        ↔ verboNoPar (TGLExt.AEscala.nomeObjeto N) (esq z Ω) = esq z Ω) := by
  have hw : ∀ a : M2, a.conjTranspose = a → dir (a.map conj) Ω = esq a Ω := fun a ha =>
    ((o_espelho_leva_a_palavra_ao_outro_lado a).1).symm.trans
      ((o_espelho_fixa_a_palavra_do_autoadjunto a).mpr ha)
  have key : ∀ a : M2, a.conjTranspose = a →
      esq a (dir (a.map conj) (esq z Ω)) = esq (a * z * a) Ω := by
    intro a ha
    rw [esq_do_produto, esq_do_produto, ← hw a ha,
      a_algebra_comuta_com_o_comutante z (a.map conj) Ω]
  have hadd : ∀ x y : M2, esq (x + y) Ω = esq x Ω + esq y Ω := by
    intro x y
    ext ⟨i, j⟩
    simp only [esq_apply, PiLp.add_apply, Matrix.add_apply, Fintype.sum_bool]
    ring
  have hP : (TGLExt.AEscala.nomeObjeto N).conjTranspose = TGLExt.AEscala.nomeObjeto N := N.reflexo
  have h1 : (1 - TGLExt.AEscala.nomeObjeto N).conjTranspose
      = 1 - TGLExt.AEscala.nomeObjeto N := by
    rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, hP]
  have e1 : verboNoPar (TGLExt.AEscala.nomeObjeto N) (esq z Ω)
      = esq (TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z) Ω := by
    have hn : TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z
        = TGLExt.AEscala.nomeObjeto N * z * TGLExt.AEscala.nomeObjeto N
          + (1 - TGLExt.AEscala.nomeObjeto N) * z * (1 - TGLExt.AEscala.nomeObjeto N) := rfl
    rw [hn, hadd, ← key _ hP, ← key _ h1]
    rfl
  refine ⟨e1, ?_⟩
  rw [e1]
  constructor
  · intro hz
    have hz' : TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z = z := hz
    rw [hz']
  · intro h
    show TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z = z
    exact os_dois_fatores_indexam.1.injective h

/-- O primeiro fator passa para o outro lado do produto interno como a conjugada transposta. -/
theorem esq_no_produto_interno (a : M2) (x y : H4) :
    ⟪esq a x, y⟫_ℂ = ⟪x, esq a.conjTranspose y⟫_ℂ := by
  simp only [PiLp.inner_apply, Fintype.sum_prod_type, Fintype.sum_bool, RCLike.inner_apply,
    esq_apply, Matrix.conjTranspose_apply, map_add, map_mul, RCLike.star_def]
  ring

/-- O segundo fator passa para o outro lado do produto interno como a conjugada transposta. -/
theorem dir_no_produto_interno (b : M2) (x y : H4) :
    ⟪dir b x, y⟫_ℂ = ⟪x, dir b.conjTranspose y⟫_ℂ := by
  simp only [PiLp.inner_apply, Fintype.sum_prod_type, Fintype.sum_bool, RCLike.inner_apply,
    dir_apply, Matrix.conjTranspose_apply, map_add, map_mul, RCLike.star_def]
  ring

/-- ★ **NO PAR, O VERBO DA ÁLGEBRA É O VERBO DOS VETORES.** Para um Nome de dois níveis: a imagem do
Verbo no par são as palavras da morada, as das matrizes que o Verbo da álgebra devolve como são; e,
para todo subespaço `K` de `H4` cujos vetores são essas palavras, a projeção ortogonal sobre `K`,
vista em `H4` (o Verbo dos vetores de `OHabitanteDoNome` seguido do Nome em ato), é o Verbo no par.
A prova passa pela simetria e pela idempotência do Verbo no par e pela unicidade
`OHabitanteDoNome.o_unico_ato_do_verbo_e_ser_fiel`. -/
theorem no_par_o_verbo_da_algebra_e_o_verbo_dos_vetores (N : TGLExt.Identidade.Nome Bool) :
    (∀ w : H4, w ∈ LinearMap.range (verboNoPar (TGLExt.AEscala.nomeObjeto N))
        ↔ ∃ z ∈ TGLExt.OHabitanteDoNome.morada (TGLExt.AEscala.nomeObjeto N), w = esq z Ω)
    ∧ (∀ (K : Submodule ℂ H4) [K.HasOrthogonalProjection],
        (∀ w : H4, w ∈ K
          ↔ ∃ z ∈ TGLExt.OHabitanteDoNome.morada (TGLExt.AEscala.nomeObjeto N), w = esq z Ω)
        → ∀ v : H4, K.starProjection v = verboNoPar (TGLExt.AEscala.nomeObjeto N) v) := by
  have hP : (TGLExt.AEscala.nomeObjeto N).conjTranspose = TGLExt.AEscala.nomeObjeto N := N.reflexo
  have hrel : TGLExt.AEscala.nomeObjeto N * TGLExt.AEscala.nomeObjeto N
      = TGLExt.AEscala.nomeObjeto N := N.releitura
  have h1 : (1 - TGLExt.AEscala.nomeObjeto N).conjTranspose
      = 1 - TGLExt.AEscala.nomeObjeto N := by
    rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, hP]
  -- cai nas palavras da morada
  have hcai : ∀ v : H4, ∃ z ∈ TGLExt.OHabitanteDoNome.morada (TGLExt.AEscala.nomeObjeto N),
      verboNoPar (TGLExt.AEscala.nomeObjeto N) v = esq z Ω := by
    intro v
    obtain ⟨z, hz⟩ := os_dois_fatores_indexam.1.surjective v
    have hz' : esq z Ω = v := hz
    rw [← hz']
    exact ⟨TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z,
      TGLExt.OHabitanteDoNome.o_verbo_habita_o_nome hrel z, (o_verbo_no_par N z).1⟩
  -- devolve como são as palavras da morada
  have hfixa : ∀ z ∈ TGLExt.OHabitanteDoNome.morada (TGLExt.AEscala.nomeObjeto N),
      verboNoPar (TGLExt.AEscala.nomeObjeto N) (esq z Ω) = esq z Ω := fun z hz =>
    ((o_verbo_no_par N z).2).mp hz
  -- é idempotente
  have hidem : ∀ v : H4, verboNoPar (TGLExt.AEscala.nomeObjeto N)
      (verboNoPar (TGLExt.AEscala.nomeObjeto N) v)
        = verboNoPar (TGLExt.AEscala.nomeObjeto N) v := by
    intro v
    obtain ⟨z, hz, e⟩ := hcai v
    rw [e]
    exact hfixa z hz
  -- é simétrico
  have hc : ∀ a : M2, a.conjTranspose = a → (a.map conj).conjTranspose = a.map conj := by
    intro a ha
    ext i j
    have h := congrFun (congrFun ha i) j
    rw [Matrix.conjTranspose_apply] at h
    rw [Matrix.conjTranspose_apply, Matrix.map_apply, Matrix.map_apply, ← h]
    simp
  have key : ∀ (a : M2) (v w : H4), a.conjTranspose = a →
      ⟪esq a (dir (a.map conj) v), w⟫_ℂ = ⟪v, esq a (dir (a.map conj) w)⟫_ℂ := by
    intro a v w ha
    rw [esq_no_produto_interno, dir_no_produto_interno, ha, hc a ha,
      ← a_algebra_comuta_com_o_comutante a (a.map conj) w]
  have hsim : ∀ v w : H4, ⟪verboNoPar (TGLExt.AEscala.nomeObjeto N) v, w⟫_ℂ
      = ⟪v, verboNoPar (TGLExt.AEscala.nomeObjeto N) w⟫_ℂ := by
    intro v w
    show ⟪esq (TGLExt.AEscala.nomeObjeto N) (dir ((TGLExt.AEscala.nomeObjeto N).map conj) v)
          + esq (1 - TGLExt.AEscala.nomeObjeto N)
              (dir ((1 - TGLExt.AEscala.nomeObjeto N).map conj) v), w⟫_ℂ
        = ⟪v, esq (TGLExt.AEscala.nomeObjeto N) (dir ((TGLExt.AEscala.nomeObjeto N).map conj) w)
          + esq (1 - TGLExt.AEscala.nomeObjeto N)
              (dir ((1 - TGLExt.AEscala.nomeObjeto N).map conj) w)⟫_ℂ
    rw [inner_add_left, inner_add_right, key _ v w hP, key _ v w h1]
  -- não aumenta a norma
  have hnao : ∀ v : H4, ‖verboNoPar (TGLExt.AEscala.nomeObjeto N) v‖ ≤ ‖v‖ := by
    intro v
    have e : ⟪verboNoPar (TGLExt.AEscala.nomeObjeto N) v,
        verboNoPar (TGLExt.AEscala.nomeObjeto N) v⟫_ℂ
          = ⟪v, verboNoPar (TGLExt.AEscala.nomeObjeto N) v⟫_ℂ := by
      rw [hsim, hidem]
    have h2 : ‖verboNoPar (TGLExt.AEscala.nomeObjeto N) v‖ ^ 2
        ≤ ‖v‖ * ‖verboNoPar (TGLExt.AEscala.nomeObjeto N) v‖ := by
      rw [← inner_self_eq_norm_sq (𝕜 := ℂ) (verboNoPar (TGLExt.AEscala.nomeObjeto N) v), e]
      exact (RCLike.re_le_norm _).trans (norm_inner_le_norm _ _)
    by_cases h0 : ‖verboNoPar (TGLExt.AEscala.nomeObjeto N) v‖ = 0
    · rw [h0]
      exact norm_nonneg v
    · have hpos : 0 < ‖verboNoPar (TGLExt.AEscala.nomeObjeto N) v‖ :=
        lt_of_le_of_ne (norm_nonneg _) (Ne.symm h0)
      rw [sq] at h2
      exact le_of_mul_le_mul_right h2 hpos
  refine ⟨fun w => ⟨?_, ?_⟩, ?_⟩
  · intro hw
    obtain ⟨v, hv⟩ := LinearMap.mem_range.mp hw
    rw [← hv]
    exact hcai v
  · rintro ⟨z, hz, hwz⟩
    rw [hwz]
    exact LinearMap.mem_range.mpr ⟨esq z Ω, hfixa z hz⟩
  · intro K _ hK v
    have hu := TGLExt.OHabitanteDoNome.o_unico_ato_do_verbo_e_ser_fiel K
      ((verboNoPar (TGLExt.AEscala.nomeObjeto N)).codRestrict K
        (fun x => (hK _).mpr (hcai x)))
      (fun u => by
        obtain ⟨z, hz, huz⟩ := (hK (u : H4)).mp u.2
        apply Subtype.ext
        show verboNoPar (TGLExt.AEscala.nomeObjeto N) (u : H4) = (u : H4)
        rw [huz]
        exact hfixa z hz)
      (fun x => by
        show ‖verboNoPar (TGLExt.AEscala.nomeObjeto N) x‖ ≤ ‖x‖
        exact hnao x)
      v
    exact (congrArg Subtype.val hu).symm

/-- ★ **O VERBO NO PAR PEDE OS DOIS LADOS.** Para um Nome de dois níveis, o Verbo no par é a ação de
uma matriz de um lado só, do primeiro fator ou do segundo, se e só se o Nome objeto é o vazio ou o
inteiro; e nesses dois ele é a identidade de `H4`. Fora deles, que para dois níveis é o posto um
(`iguais_e_nao_coincidentes_no_posto_um`), ele só se escreve com o código de um lado e a imagem dele
pelo espelho do outro. -/
theorem o_verbo_no_par_pede_os_dois_lados (N : TGLExt.Identidade.Nome Bool) :
    ((∃ a : M2, verboNoPar (TGLExt.AEscala.nomeObjeto N) = esq a)
        ↔ (TGLExt.AEscala.nomeObjeto N = 0 ∨ TGLExt.AEscala.nomeObjeto N = 1))
    ∧ ((∃ b : M2, verboNoPar (TGLExt.AEscala.nomeObjeto N) = dir b)
        ↔ (TGLExt.AEscala.nomeObjeto N = 0 ∨ TGLExt.AEscala.nomeObjeto N = 1))
    ∧ ((TGLExt.AEscala.nomeObjeto N = 0 ∨ TGLExt.AEscala.nomeObjeto N = 1)
        → ∀ x : H4, verboNoPar (TGLExt.AEscala.nomeObjeto N) x = x) := by
  have hrel : TGLExt.AEscala.nomeObjeto N * TGLExt.AEscala.nomeObjeto N
      = TGLExt.AEscala.nomeObjeto N := N.releitura
  have hum : TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) 1 = 1 := TGLExt.name_op_unital hrel
  -- se o Verbo da álgebra devolve tudo como é, o Nome é o vazio ou o inteiro
  have hfim : (∀ z : M2, TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z = z) →
      TGLExt.AEscala.nomeObjeto N = 0 ∨ TGLExt.AEscala.nomeObjeto N = 1 := by
    intro h
    by_cases h0 : TGLExt.AEscala.nomeObjeto N = 0
    · exact Or.inl h0
    · right
      exact (TGLExt.Identidade.eu_sou_o_que_sou_iff_fiel N).mp
        ((TGLExt.OHabitanteDoNome.a_identidade_e_o_verbo_ser_sem_o_vazio N).mpr ⟨h, h0⟩)
  -- no vazio e no inteiro o Verbo no par é a identidade
  have hid : (TGLExt.AEscala.nomeObjeto N = 0 ∨ TGLExt.AEscala.nomeObjeto N = 1) →
      ∀ x : H4, verboNoPar (TGLExt.AEscala.nomeObjeto N) x = x := by
    rintro (h | h) x
    · rw [h]
      ext ⟨i, j⟩
      cases i <;> cases j <;> simp [verboNoPar]
    · rw [h]
      ext ⟨i, j⟩
      cases i <;> cases j <;> simp [verboNoPar]
  have hesq1 : ∀ x : H4, esq 1 x = x := by
    intro x
    ext ⟨i, j⟩
    cases i <;> cases j <;> simp
  have hdir1 : ∀ x : H4, dir 1 x = x := by
    intro x
    ext ⟨i, j⟩
    cases i <;> cases j <;> simp
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, hid⟩
  · rintro ⟨a, ha⟩
    have e : ∀ z : M2, TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z = a * z := by
      intro z
      apply os_dois_fatores_indexam.1.injective
      show esq (TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z) Ω = esq (a * z) Ω
      rw [← (o_verbo_no_par N z).1, ha, esq_do_produto]
    have ha1 : a = 1 := by
      have h := e 1
      rw [hum, mul_one] at h
      exact h.symm
    exact hfim (fun z => by rw [e z, ha1, one_mul])
  · intro h
    exact ⟨1, LinearMap.ext fun x => (hid h x).trans (hesq1 x).symm⟩
  · rintro ⟨b, hb⟩
    have e : ∀ z : M2, TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z = z * b.transpose := by
      intro z
      apply os_dois_fatores_indexam.1.injective
      show esq (TGLExt.nameOp (TGLExt.AEscala.nomeObjeto N) z) Ω = esq (z * b.transpose) Ω
      rw [← (o_verbo_no_par N z).1, hb, ← a_algebra_comuta_com_o_comutante z b Ω,
        o_codigo_e_a_maquina_de_leitura, esq_do_produto]
    have hb1 : b.transpose = 1 := by
      have h := e 1
      rw [hum, one_mul] at h
      exact h.symm
    exact hfim (fun z => by rw [e z, hb1, mul_one])
  · intro h
    exact ⟨1, LinearMap.ext fun x => (hid h x).trans (hdir1 x).symm⟩

end OCodigoTotal

end TGLExt.OCodigoEAMaquinaDeLeitura
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_codigo_e_a_maquina_de_leitura
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.os_dois_fatores_indexam
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.os_dois_lados_dizem_a_mesma_palavra
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_espelho_leva_a_palavra_ao_outro_lado
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_espelho_fixa_a_palavra_do_autoadjunto
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.esq_do_produto
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_peso_no_par
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_leitor_le_o_codigo_pelo_par
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.sozinho_o_codigo_e_somente_traco
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.sozinho_o_traco_nao_distingue_os_codigos
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.os_leitores_juntos_leem_o_codigo_inteiro
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.os_dois_fatores_nao_coincidem
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.nenhum_dos_dois_assume_a_forma_total
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.a_unidade_do_segundo_fator
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.a_unidade_do_primeiro_fator
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_produto_das_unidades
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.so_o_par_assume_a_forma_total
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_nome_no_par
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_nome_e_o_seu_espelho_so_coincidem_no_vazio_e_no_inteiro
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.iguais_e_nao_coincidentes_no_posto_um
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_espelho_volta_a_si
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.a_letra_no_espelho
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.a_clausula_no_espelho
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_espelho_conjuga_os_leitores
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_espelho_guarda_as_letras
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_leitor_e_o_avesso_do_espelho
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.sem_o_indice_o_espelho_nao_conjuga
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_mesmo_codigo_dois_vereditos
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.ha_um_teto
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.a_palavra_maior_le_o_mesmo
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.a_mentira_e_verdade_no_espelho
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.para_o_leitor_do_espelho_o_nome_esta_escrito
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.a_lista_so_de_vazias
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.na_sombra_final_os_dois_leitores_se_opoem
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_que_se_ve_quando_medido_e_a_representacao_do_posto
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_codigo_total_e_invisivel_e_se_toca_na_palavra
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_verbo_no_par
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.esq_no_produto_interno
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.dir_no_produto_interno
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.no_par_o_verbo_da_algebra_e_o_verbo_dos_vetores
#print axioms TGLExt.OCodigoEAMaquinaDeLeitura.o_verbo_no_par_pede_os_dois_lados
