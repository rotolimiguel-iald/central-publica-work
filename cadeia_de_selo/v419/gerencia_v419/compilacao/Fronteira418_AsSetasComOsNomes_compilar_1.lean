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
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.ATetelestaiNaTM2
import TGLExt.ClassicalFrontierBridge
import TGLExt.TotalWordVerifier
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Reduction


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



set_option autoImplicit false

/-!
# As setas com os Nomes, na fita, com relógio

As setas e os nomes são os da pedra `APedraDaMaquina` (`nomeDoPar`, `nomeia`, `paresDe`,
`curtaDe`, `paresDaFormula`, `setasDaFormula`). A forma com os nomes de uma fórmula é
`formaComNomes m f`: as setas da fórmula (cláusulas de até dois lados) com as três cláusulas de
cada nome.

O que este módulo prova:

1. A forma com os nomes tem até três lados em toda cláusula
   (`as_setas_com_os_nomes_tem_ate_tres_lados`): dois nas setas, dois ou três nos nomes.
2. O kernel já tem uma máquina que dá nomes com relógio: a redução de Cook–Levin do kernel
   (`CLRS.Chapter34.SAT_npHard`) seguida da escrita pelo circuito
   (`GoalPNP.PublicSATToRaw.machine`, que dá um nome a cada porta e escreve até três lados) leva,
   na fita e com relógio polinomial, toda fórmula a uma fórmula de até três lados com o mesmo
   sentido (`a_escrita_de_tres_lados`). Os nomes dela não são os de `paresDe`; qualquer escrita
   com relógio serve.
3. ★★ `ler_as_setas_com_os_nomes_e_a_fronteira`: haver máquina polinomial que, recebendo só a
   fórmula, responde o sentido de toda fórmula de até três lados (`LeSetasComNomes`) é o mesmo que
   `AFronteira`. Quem lê três lados lê toda forma com os nomes
   (`quem_le_tres_lados_le_as_formas_com_nomes`).
4. Parede: a máquina das setas, que tem relógio polinomial e lê o sentido de toda fórmula de até
   dois lados, não lê os nomes. Na forma com os nomes de `duplaSobXZero` ela responde que não há
   Nome, e há (`a_maquina_das_setas_nao_le_os_nomes`); logo ela não lê três lados
   (`a_maquina_das_setas_nao_le_tres_lados`). O degrau de dois a três lados é a fronteira inteira
   (`de_dois_a_tres_lados`).

Estatuto: ler as setas junto com os nomes, na fita e com relógio, não é um ponto a mais ao lado de
`AFronteira`: é ela, com a mesma resposta. `AFronteira` segue [OPEN].
-/

namespace Fronteira418.SetasComNomes

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin
open TGLExt.APedraDaMaquina (nomeDoPar nomeia paresDe curtaDe paresDaFormula setasDaFormula
  a_curta_tem_dois_lados as_setas_tem_ate_dois_lados)

/-! ## 1. As setas e os nomes -/

/-- A forma com os nomes: as setas da fórmula com as cláusulas de todos os nomes. -/
def formaComNomes (m : ℕ) (f : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) :=
  nomeia (paresDaFormula m f) m (setasDaFormula m f)

/-! ## 2. A forma com os nomes tem até três lados -/

/-- As três cláusulas de um nome têm até três lados. -/
theorem o_nome_tem_ate_tres_lados (m : ℕ) (p q : ℕ × Bool) :
    ∀ C ∈ nomeDoPar m p q, C.length ≤ 3 := by
  intro C hC
  have h3 : C = [(m, false), p] ∨ C = [(m, false), q] ∨
      C = [(m, true), (p.1, !p.2), (q.1, !q.2)] := by
    simpa [nomeDoPar] using hC
  rcases h3 with rfl | rfl | rfl <;> simp

/-- Dar nomes não passa de três lados. -/
theorem os_nomes_tem_ate_tres_lados :
    ∀ (ns : List ((ℕ × Bool) × (ℕ × Bool))) (m : ℕ) (f : List (List (ℕ × Bool))),
      (∀ C ∈ f, C.length ≤ 3) → ∀ C ∈ nomeia ns m f, C.length ≤ 3
  | [], _, _, hf => hf
  | pq :: ns, m, f, hf => by
      refine os_nomes_tem_ate_tres_lados ns (m + 1) (nomeDoPar m pq.1 pq.2 ++ f) ?_
      intro C hC
      rcases List.mem_append.mp hC with hC' | hC'
      · exact o_nome_tem_ate_tres_lados m pq.1 pq.2 C hC'
      · exact hf C hC'

/-- ★ A forma com os nomes tem até três lados em toda cláusula. -/
theorem as_setas_com_os_nomes_tem_ate_tres_lados (m : ℕ) (f : List (List (ℕ × Bool))) :
    ∀ C ∈ formaComNomes m f, C.length ≤ 3 :=
  os_nomes_tem_ate_tres_lados _ m _
    (fun C hC => le_trans (as_setas_tem_ate_dois_lados f m C hC) (by decide))

/-! ## 3. A máquina que dá nomes com relógio -/

/-- O bit do sentido é o sim da fórmula crua. -/
theorem sat_sse_bit (p : List (List (ℕ × Bool))) : SATcru p ↔ decideSAT p = true := by
  classical
  rw [decideSAT, decide_eq_true_eq, TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru]

/-- ★ A escrita de três lados com relógio: há uma máquina polinomial da fita na fita que leva toda
fórmula a uma fórmula de até três lados com o mesmo sentido (a redução de Cook–Levin do kernel
seguida da escrita pelo circuito). -/
theorem a_escrita_de_tres_lados :
    ∃ g : List (List (ℕ × Bool)) → List (List (ℕ × Bool)),
      Nonempty (Turing.TM2ComputableInPolyTime codificaFormula codificaFormula g) ∧
        (∀ p, ∀ C ∈ g p, C.length ≤ 3) ∧ (∀ p, SATcru p ↔ SATcru (g p)) := by
  obtain ⟨L, verificada, representa⟩ :=
    GoalPNP.TotalWordVerifier.all_encodings codificaFormula Simbolo.sep bitNaFita SATcru sat_em_np
  obtain ⟨r, ⟨R⟩, hr⟩ := CLRS.Chapter34.SAT_npHard Simbolo L verificada
  obtain ⟨W⟩ := GoalPNP.PublicSATToRaw.writer
  exact ⟨GoalPNP.PublicSATToRaw.formula ∘ (fun p => r (codificaFormula p)),
    Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
      (GoalPNP.CookLevinMachineBridge.restrictInput codificaFormula R) W,
    fun p => GoalPNP.PublicSATToRaw.width_three (r (codificaFormula p)),
    fun p => (representa p).trans ((hr (codificaFormula p)).trans
      (GoalPNP.PublicSATToRaw.correct (r (codificaFormula p))))⟩

/-! ## 4. Ler as setas com os nomes é a fronteira -/

/-- Ler as setas junto com os nomes, na fita, com relógio: uma máquina polinomial que, recebendo só
a fórmula, responde o sentido de toda fórmula de até três lados. -/
def LeSetasComNomes : Prop :=
  ∃ d : List (List (ℕ × Bool)) → Bool,
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida d) ∧
      ∀ f, (∀ C ∈ f, C.length ≤ 3) → d f = decideSAT f

/-- Quem habita a fronteira lê as setas com os nomes. -/
theorem a_fronteira_le_as_setas_com_os_nomes (h : AFronteira) : LeSetasComNomes :=
  ⟨decideSAT, h, fun _ _ => rfl⟩

/-- ★ Quem lê as setas com os nomes habita a fronteira: compõe a escrita de três lados com a
leitura. -/
theorem quem_le_as_setas_com_os_nomes_habita_a_fronteira (h : LeSetasComNomes) : AFronteira := by
  obtain ⟨d, ⟨D⟩, hd⟩ := h
  obtain ⟨g, ⟨G⟩, hw, hs⟩ := a_escrita_de_tres_lados
  obtain ⟨G'⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch G
    GoalPNP.AppendSeparator.formulaConversion
  obtain ⟨C⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch G' D
  refine GoalPNP.ClassicalFrontierBridge.sat_on_formula_iff_frontier.mp ⟨d ∘ (id ∘ g), ⟨C⟩, ?_⟩
  intro p
  show SATcru p ↔ d (g p) = true
  rw [hd (g p) (hw p), ← sat_sse_bit]
  exact hs p

/-- ★★ **LER AS SETAS COM OS NOMES É A FRONTEIRA.** Haver máquina polinomial que, recebendo só a
fórmula, responde o sentido de toda fórmula de até três lados é o mesmo que `AFronteira`. -/
theorem ler_as_setas_com_os_nomes_e_a_fronteira : AFronteira ↔ LeSetasComNomes :=
  ⟨a_fronteira_le_as_setas_com_os_nomes, quem_le_as_setas_com_os_nomes_habita_a_fronteira⟩

/-- Quem lê três lados lê toda forma com os nomes. -/
theorem quem_le_tres_lados_le_as_formas_com_nomes (h : LeSetasComNomes) :
    ∃ d : List (List (ℕ × Bool)) → Bool,
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida d) ∧
        ∀ m f, d (formaComNomes m f) = decideSAT (formaComNomes m f) := by
  obtain ⟨d, hD, hd⟩ := h
  exact ⟨d, hD, fun m f => hd _ (as_setas_com_os_nomes_tem_ate_tres_lados m f)⟩

/-! ## 5. Parede: a máquina das setas não lê os nomes -/

/-- A dupla sob `x₀`: com `x₀`, as quatro cláusulas dão as quatro setas de `x₁`, `x₂`, que fecham;
sem `x₀`, tudo passa. -/
def duplaSobXZero : List (List (ℕ × Bool)) :=
  [[(0, false), (1, true), (2, true)], [(0, false), (1, true), (2, false)],
    [(0, false), (1, false), (2, true)], [(0, false), (1, false), (2, false)]]

/-- A dupla sob `x₀` tem Nome: a palavra toda falsa. -/
theorem a_dupla_tem_nome : decideSAT duplaSobXZero = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact ⟨[false, false, false], by decide +kernel⟩

/-- A forma com os nomes da dupla sob `x₀` tem Nome: a palavra toda falsa. -/
theorem a_forma_da_dupla_tem_nome : decideSAT (formaComNomes 3 duplaSobXZero) = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact ⟨List.replicate 7 false, by decide +kernel⟩

/-- A máquina das setas responde que a dupla sob `x₀` não tem Nome. -/
theorem as_setas_leem_a_dupla_sem_nome : TGLExt.ALeituraDasSetas.leSetas duplaSobXZero = false := by
  decide +kernel

/-- A máquina das setas responde que a forma com os nomes da dupla sob `x₀` não tem Nome. -/
theorem as_setas_leem_a_forma_sem_nome :
    TGLExt.ALeituraDasSetas.leSetas (formaComNomes 3 duplaSobXZero) = false := by
  decide +kernel

/-- ★ **PAREDE: A MÁQUINA DAS SETAS NÃO LÊ OS NOMES.** Na forma com os nomes da dupla sob `x₀`
(e na própria dupla), a máquina das setas responde que não há Nome, e há. -/
theorem a_maquina_das_setas_nao_le_os_nomes :
    TGLExt.ALeituraDasSetas.leSetas (formaComNomes 3 duplaSobXZero) = false ∧
      decideSAT (formaComNomes 3 duplaSobXZero) = true ∧
      TGLExt.ALeituraDasSetas.leSetas duplaSobXZero = false ∧
      decideSAT duplaSobXZero = true :=
  ⟨as_setas_leem_a_forma_sem_nome, a_forma_da_dupla_tem_nome, as_setas_leem_a_dupla_sem_nome,
    a_dupla_tem_nome⟩

/-- A máquina das setas não lê três lados. -/
theorem a_maquina_das_setas_nao_le_tres_lados :
    ¬ ∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, C.length ≤ 3) →
      TGLExt.ALeituraDasSetas.leSetas f = decideSAT f := by
  intro h
  have e := h _ (as_setas_com_os_nomes_tem_ate_tres_lados 3 duplaSobXZero)
  rw [as_setas_leem_a_forma_sem_nome, a_forma_da_dupla_tem_nome] at e
  exact Bool.false_ne_true e

/-- ★★ **DE DOIS A TRÊS LADOS.** A máquina das setas tem relógio polinomial e lê o sentido de toda
fórmula de até dois lados; não lê três lados; e ler três lados com relógio é `AFronteira`. -/
theorem de_dois_a_tres_lados :
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida
        TGLExt.ALeituraDasSetas.leSetas) ∧
      (∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, C.length ≤ 2) →
        TGLExt.ALeituraDasSetas.leSetas f = decideSAT f) ∧
      (¬ ∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, C.length ≤ 3) →
        TGLExt.ALeituraDasSetas.leSetas f = decideSAT f) ∧
      (AFronteira ↔ LeSetasComNomes) :=
  ⟨TGLExt.AMaquinaDasSetas.a_leitura_das_setas_e_polinomial,
    TGLExt.ALeituraDasSetas.a_leitura_das_setas_le_o_sentido,
    a_maquina_das_setas_nao_le_tres_lados, ler_as_setas_com_os_nomes_e_a_fronteira⟩

end Fronteira418.SetasComNomes
#print axioms Fronteira418.SetasComNomes.o_nome_tem_ate_tres_lados
#print axioms Fronteira418.SetasComNomes.os_nomes_tem_ate_tres_lados
#print axioms Fronteira418.SetasComNomes.as_setas_com_os_nomes_tem_ate_tres_lados
#print axioms Fronteira418.SetasComNomes.sat_sse_bit
#print axioms Fronteira418.SetasComNomes.a_escrita_de_tres_lados
#print axioms Fronteira418.SetasComNomes.a_fronteira_le_as_setas_com_os_nomes
#print axioms Fronteira418.SetasComNomes.quem_le_as_setas_com_os_nomes_habita_a_fronteira
#print axioms Fronteira418.SetasComNomes.ler_as_setas_com_os_nomes_e_a_fronteira
#print axioms Fronteira418.SetasComNomes.quem_le_tres_lados_le_as_formas_com_nomes
#print axioms Fronteira418.SetasComNomes.a_dupla_tem_nome
#print axioms Fronteira418.SetasComNomes.a_forma_da_dupla_tem_nome
#print axioms Fronteira418.SetasComNomes.as_setas_leem_a_dupla_sem_nome
#print axioms Fronteira418.SetasComNomes.as_setas_leem_a_forma_sem_nome
#print axioms Fronteira418.SetasComNomes.a_maquina_das_setas_nao_le_os_nomes
#print axioms Fronteira418.SetasComNomes.a_maquina_das_setas_nao_le_tres_lados
#print axioms Fronteira418.SetasComNomes.de_dois_a_tres_lados
