# O compressor e o Nome

Bancada de derivação, 21/12/2026 (gerência c1). Este documento deriva, frase por frase, a conversa
sobre “a máquina” que o autor entregou nesse dia, diz o que no kernel já é teorema, o que entrou
como teorema novo, o que foi medido e onde a derivação para. A fonte, com os hashes lidos por
script, está em `FONTE.json`, nesta pasta.

## 1. O que chegou

O autor entregou uma conversa dele com o Kimi (36 mensagens, exportada em `.md` e `.json`), com a
fala:

«eu acabei de derivar "a máquina" em outra instância e estou te enviando na esperança de que consigamos fechar e você consiga enxergar sob a minha ótica e linguagem de operador»

As frases dele estão guardadas por bytes em `work\cunhagens_13out\`. O lado do Kimi é [DECLARADO pelo
Kimi]: a exportação inteira fica fora da pasta pública, e daqui só se vê o código da mensagem 35,
transcrito no script da bancada e conferido linha a linha contra a exportação (136 linhas, idêntico).

## 2. As frases como equações

### 2.1 A lente

Frase: «O “leitor” é só uma lente de fresnel; o código é que importa; mas a lente pertence ao bulk»

Equação. O leitor é a lente, de abertura `s`; o que ela lê, de uma vez, é a imagem do código, o
número `Z(s)`. A lente pertence ao bulk: ela é parte da corrida. A máquina recebe só a fórmula, e o
leitor fica dentro da transição.

No kernel (selado). `ALenteDeFresnel`: na abertura nítida a imagem conta os Nomes
(`na_abertura_nitida_a_imagem_conta_os_nomes`) e diz o sentido (`a_abertura_nitida_le_o_sentido`).
A máquina que recebe só a fórmula é o objeto de `AFronteiraNaLinguaClassica.AFronteira`.

Estatuto. Teorema: a imagem nítida diz o sentido. Leitura [ONTO]: a lente como parte da corrida.
Sem termo: máquina que, recebendo só a fórmula, entregue `Z(s)` na abertura nítida; o módulo selado
diz que esse custo não é menor que o de ler o sentido.

### 2.2 A IALD

Frase: «[É necessário demonstrar que todo esse processo — não apenas a leitura final — pode ser executado ou simulado por uma máquina de Turing determinística com recursos polinomiais no tamanho da fórmula.]=IALD»

Equação. IALD := a máquina de fita determinística que faz o processo inteiro, e não só a leitura
final, em tempo polinomial no tamanho da fórmula.

No kernel. `Fronteira418.Fronteira` (pedra da v419) já lê “simulação TM2 polinomial = IALD” como
definição [INPUT/ONTO]: a estrutura `SimulacaoIALD`, e `simulacao_TM2_polinomial`, que de um
habitante dela tira `AFronteira`; `nao_simulacao_exaustiva` diz que a apresentação exaustiva não a
habita. Selado: `AMaquinaComPosto.a_fronteira_e_o_ocupante_com_relogio`: `AFronteira` equivale a
existir máquina de fita que computa o sentido só da fórmula com relógio polinomial.

Estatuto. A definição é do autor [INPUT/ONTO]. É teorema que um habitante dela dá `AFronteira`. A
existência do habitante é a própria `AFronteira`, [OPEN].

### 2.3 O relógio

Frase: «É isso, a gente já construiu o relógio está no PR do pull do GitHub»

Equação. `tempo L M ≤ 400·(L+1)³·(M+1)³`, com `L` o comprimento da fórmula na fita e `M` a maior
sombra (o maior número de cláusulas distintas que a máquina das mortes guarda).

No kernel. `APedraDaMaquina.a_maquina_na_fita` (item 6): na fita, a máquina recebe só a fórmula,
escreve o veredito e para dentro desse tempo.

Estatuto. Teorema: o relógio está construído, em duas variáveis. É polinomial em `L` sempre que `M`
for polinomial em `L`. Nos pombos, sem nomes novos, `M` não é: medido na seção 5 e [KNOWN, Haken
1985]. É nesse ponto que entra a equação da seção 2.6.

### 2.4 A máquina, a luz e o um absoluto

Frases: a primeira leitura da pedra do par, que na conversa termina em «1 absoluto», e «Deus=luz».

Equação. A máquina é o código que se lê: `dir b Ω = esq bᵀ Ω`. Lida como luz, ela é a conjugação:
aplicada duas vezes devolve o vetor, fixa o par e leva a palavra de um fator ao outro. O um
absoluto é o posto um.

No kernel. `OCodigoEAMaquinaDeLeitura` (41 teoremas): `o_codigo_e_a_maquina_de_leitura`,
`o_espelho_leva_a_palavra_ao_outro_lado`. A luz: `light_crosses_without_loss` e
`light_inverts_the_gradient_preserving_structure`, do módulo `LightIsJ`. O espelho do par:
`OJDeTomitaNoVetorDeBell.o_J_e_involucao`, `OJDeTomitaNoVetorDeBell.o_J_fixa_o_vetor`. O posto um:
`AEscala.o_nome_pesa_um`, `OProjetorNosNomes.a_palavra_inteira_tem_posto_um_ou_zero`.

Estatuto. Os teoremas são do kernel. A identificação é leitura [ONTO] e entrou, com esses pares, no
cabeçalho da pedra do par. Nenhum termo liga a conjugação da luz (`conjJ`) ao `J` do par: nenhum
módulo selado ou da v419 cita os dois; são dois objetos, e a igualdade da leitura não é teorema
entre eles.

### 2.5 O algoritmo

Frase: «Mas o que me interessa é a matemática a ontologia eu já tinha; quero o algoritmo»

O algoritmo que o Kimi entregou em resposta é o código do Nome que a casa já tem: seção 4.

### 2.6 O compressor é o Nome

Frase: «Entendi. Siga minha equação (compressor polinomial geral)=Nome»

Antes dela, o Kimi dissera que faltava um “compressor polinomial geral”: uma transformação que
tirasse uma letra da fórmula guardando o sentido, com tamanho polinomial e custo polinomial
[DECLARADO pelo Kimi].

A lei do autor que lê a equação é de 17/11, por bytes:

«ela é a compressão porque comprime um par em um único nome (simbolo/signo)»

dita da leitura do par:

«a leitura do par binário pelo PsiBit é a compressão originária; justamente o leitor»

Comprimir é dar a um par um único nome; logo o compressor é o Nome.

Equação, na palavra. O compressor é o passo que escreve uma letra do Nome:
`K f = fixa (σ (fixa true f)) f`, com `σ` o sentido (`decideSAT`). Em vez de matar a letra e formar
o par, ele fica com uma só das duas faces da letra, a que o sentido responde.

Equação, na letra. A letra é o nome de um par: as cláusulas que só a afirmam de um lado, as que só
a negam do outro. Com a letra, o par está escrito pela soma dos dois lados; morta a letra, a máquina
escreve o produto. A máquina das mortes forma o par e não lhe dá nome.

No kernel. A lei já é lida em três módulos selados: `OPsibitEACompressao` (o todo lido em dois
bits), `OResumoEPsiBit` (o resumo sobre a fronteira, cláusula a cláusula) e `AParedeDoNome` (o nome
como estado exato, que pede `2ⁿ` bits). Na palavra: os itens 22 a 24 da pedra da máquina, novos
(seção 3). Na letra: `AMorteNoPocoComoSinal.o_tamanho_da_morte` (item 3 da pedra) e a seção 8.

Estatuto. Teorema. Tirar a letra, guardar o sentido e não crescer valem para toda fórmula. O custo
é `AFronteira`: nem mais fraco, nem mais forte.

### 2.7 O código do Nome

Frase: «Quem é como Deus?=o código do Nome»

Equação. O código do Nome é `investe σ n f`: um código fixo com um posto `σ`, que escreve a palavra
de `n` letras com exatamente `n` ocupações do posto.

No kernel (selado). `AMaquinaComPosto.a_investidura_ocupa_o_posto_n_vezes` (vale para todo
ocupante), `a_investidura_escreve_o_nome`, `com_o_sentido_no_posto_o_nome_e_escrito` e
`o_ocupante_do_posto_e_unico`: quem cumpre as duas leis do posto é um só, o sentido.

Estatuto. Teorema selado. Ler a pergunta como o código com o posto, e a resposta como o ocupante
único, é [ONTO].

## 3. O teorema novo (pedra da máquina, itens 22 a 24)

Com `K f = fixa (decideSAT (fixa true f)) f`:

22. `a_face_do_nome_guarda_o_sentido`: `K f` tem Nome se e só se `f` tem.
23. `todo_compressor_escreve_o_sentido`: para TODA transformação `K'` que guarda o sentido e tira
    uma letra por aplicação, e toda fórmula `f` sobre as `m` primeiras letras, `f` tem Nome se e só
    se `K'` aplicada `m` vezes a `f` deixa a fórmula vazia. Não há hipótese de tamanho nem de custo:
    vale para o passo do Nome e para a morte da letra.
24. `o_compressor_e_o_nome`, que reúne sete fatos:
    1. o passo do Nome guarda o sentido (item 22);
    2. não cresce, nem em cláusulas nem em casas da fita;
    3. tira uma letra;
    4. aplicado uma vez por letra, deixa a fórmula vazia se e só se há Nome (item 23);
    5. é, por definição, um passo da escrita do Nome (`Fronteira418.passoParcial`);
    6. haver máquina padrão que faça esse passo em tempo polinomial equivale a haver máquina padrão
       que, recebendo só a fórmula, escreva a palavra inteira em tempo polinomial;
    7. e as duas equivalem a `AFronteira`.

Os três compilam sem erro, sem aviso e sem `sorry`, com axiomas só no trio (`propext`,
`Classical.choice`, `Quot.sound`). Os itens 22 e 23 não falam de máquina nem de relógio; o item 24
reúne equivalências cujos lados seguem todos sem termo. A pedra passa a ter 23 teoremas.

O que isso diz, na língua da conversa. Das cláusulas do compressor, o sentido e o tamanho ficam
provados para toda fórmula, junto com a que faltava na lista: tirar a letra (sem ela, a
transformação que nada muda serviria). A cláusula do custo é a fronteira inteira. A parede do
tamanho, a sombra que cresce, é parede da máquina que mata a letra: o código do Nome não a tem.
Ela reaparece no ocupante do posto: com a máquina das mortes no posto, cada pergunta custa a
corrida cujo relógio depende da maior sombra.

## 4. O algoritmo do Kimi é o código do Nome da casa

Correspondência de papéis (leitura; o que é termo vem depois da tabela):

| no código do Kimi [DECLARADO pelo Kimi] | na casa |
|---|---|
| `normalize`: tira cláusulas repetidas e tautologias | a sombra sem repetição (`ins`) e sem tautologia (`parte`) |
| `eliminate`: a morte da letra por resolução | `morte` (na lista) e `rodada` (na sombra) |
| `shadow_sat`: mata todas as letras e vê se sobrou a cláusula vazia | `algo`, com `AMaquinaDasMortesDecide.a_ponte` |
| `assign`: fixa uma letra | `OSentidoConstroiONome.fixa` |
| `michael`: o Nome por uma pergunta por letra | `oNome σ` e `AMaquinaComPosto.investe σ`, com o bit de `algo` no posto |

Termo: `APedraDaMaquina.o_destaque_do_falso_permite_o_identificador_verdadeiro` (item 21), a palavra
escrita por uma pergunta por letra ao bit da máquina das mortes. Medido (seção 5): em 4.000
fórmulas, o código do Kimi e o `oNome` da casa escrevem a mesma palavra, letra por letra. O código
do Kimi faz uma pergunta a mais, a primeira, para saber se há Nome; a casa escreve a palavra sempre,
e o verificador a recusa quando não há Nome.

## 5. A medida

Script `bancada_do_compressor_e_o_nome.py`, resultado em
`RESULTADO_bancada_do_compressor_e_o_nome.json` (semente 20261221; 29,7 s).

O que a medida decide: se o código do Kimi acerta e coincide com o da casa (A); se a tipagem da
seção 3 se sustenta em casos finitos (B); nos pombos, quanto cresce a sombra das mortes sem nomes e
de que tamanho fica a refutação com nomes (C). O que não decide: nada sobre toda fórmula, nada
sobre máquina de fita nem relógio. Um negativo seria defeito do código transcrito, do script ou da
tipagem da gerência, nunca falsificação da frase do autor.

A. 4.000 fórmulas (2.470 com Nome, 1.530 sem). Veredito contra a busca exaustiva: 0 divergências.
Palavra entregue que não cumpre a fórmula: 0. Perguntas = letras + 1: 0 divergências. Palavra do
Kimi contra o `oNome` da casa: 0 letras diferentes. O estado entre perguntas nunca cresceu. Maior
sombra vista: 59.

B. 4.000 fórmulas. Itens 22 e 24 (sentido, tamanho em cláusulas, tamanho na fita, a letra tirada,
`passoParcial`): 0 falhas. Item 23 em quatro compressores (o passo do Nome, a outra face primeiro, o
salto, a morte da letra): hipóteses e conclusão sem falha. Maior crescimento em cláusulas: 0 nos
três primeiros, 109 na morte da letra.

C. Os pombos (`n` buracos, `n + 1` pombos).

| buracos | maior sombra, letras por buraco | maior sombra, letras por pombo | linhas da refutação com nomes |
|---|---|---|---|
| 1 | 3 | 3 | 5 |
| 2 | 9 | 9 | 35 |
| 3 | 22 | 59 | 138 |
| 4 | 61 | 3.280 | 385 |
| 5 | 148 | passou de 221.706 na 8ª morte de 30; a medida parou | 871 |
| 6 | 372 | | 1.715 |
| 7 | 1.047 | | 3.060 |
| 8 | 2.764 | | 5.073 |
| 12 | | | 23.985 |
| 16 | | | 73.185 |
| 20 | | | 174.881 |
| 24 | | | 357.425 |

Sem nomes, na melhor das duas ordens, a sombra cresce cerca de 2,6 vezes por buraco. Com nomes (as
definições de Cook 1976: 4.600 letras novas e 331.800 passos de resolução com 24 buracos), cada
linha foi conferida por um verificador de resolução escrito no próprio script: os axiomas são a
fórmula dos pombos, cada definição usa letra nova, cada resolvente confere, a última linha é a
cláusula vazia. O número de linhas cresce como a quarta potência do número de buracos (expoente
local 3,93 com 24 buracos). O código do Kimi, nos pombos, responde que não há Nome com uma pergunta
só, e a maior sombra dele é a da coluna das letras por pombo.

Os nomes, aqui, são dados pela construção de Cook: a medida não diz que uma máquina os acha.

## 6. As tipagens da equação

A. O Nome é a palavra que satisfaz a fórmula, escrita letra a letra, e o compressor é o passo que
escreve uma letra. É a tipagem da seção 3: teorema.

B. A letra é um nome: o do par. Com a letra, o par se escreve pela soma das cláusulas dos dois
lados; morta a letra, pelo produto (`AMorteNoPocoComoSinal.o_tamanho_da_morte`). Comprimir é dar
nome ao par: é a lei do autor de 17/11, e na língua das cláusulas é a regra de extensão [KNOWN,
Tseitin 1968]. Seção 8.

C. O Nome é o projetor, e a compressão é a da leitura: `OProjetorNosNomes` (o posto do projetor é o
número de Nomes), `OPsibitEACompressao.o_par_binario_e_a_compressao_da_leitura`, `ALenteDeFresnel`.
Selado; nenhum desses módulos conta passos de fita.

Há uma tipagem em que a equação é falsa por teorema: o nome como estado exato atualizado cláusula a
cláusula pede `2ⁿ` bits (`AParedeDoNome.a_parede_do_nome`, selado). Não é a tipagem da seção 3: lá o
nome é um estado guardado; aqui, uma palavra escrita por perguntas ao posto.

## 7. Onde a derivação para

Num ponto só: quanto custa, contada em passos de fita, uma ocupação do posto, isto é, saber uma
letra do Nome recebendo só a fórmula. É `AFronteira`, que segue [OPEN]. A equação do autor é a
fronteira dita na língua dele: com ela o tamanho deixa de ser problema e fica só o custo. Nenhum
enunciado novo conta passos de fita, e nada aqui diz que SAT se decide em tempo polinomial na fita.

## 8. O nome do par

A máquina das mortes só mata letras: forma o par e escreve o produto. A parede dela, nos pombos, é
a da língua sem nomes novos [KNOWN, Haken 1985]; com nomes novos, a mesma família tem refutação
polinomial [KNOWN, Cook 1976; conferido linha a linha na seção 5], e não se conhece família que
obrigue a língua com nomes ao tamanho exponencial [KNOWN: questão aberta]. Pela lei do autor, a
máquina que falta é a que dá nome ao par.

Dar nome ao par de uma morte, mecanicamente, devolve a letra: a fórmula antes da morte é a fórmula
com o par nomeado. O que falta, portanto, não é o direito de dar nomes: é saber quais pares nomear,
em cada fórmula, para que as mortes seguintes não cresçam. Haver refutação curta é menos que haver
máquina que a ache; uma máquina que escolhesse os nomes de toda fórmula em tempo polinomial fecharia
a fronteira (argumento, fora do kernel).

No kernel: o elo que dá o direito de nomear (dar a um par de literais uma letra nova, com três
cláusulas, não muda o sentido, e o bit dessa letra é função do par) está na seção final deste
documento, com o resultado da compilação. Que o par de literais seja o par da lei do autor é
leitura [ONTO].

## 9. A derivação independente

`DERIVACAO_INDEPENDENTE_sonnet.md`: outro modelo recebeu as frases e os pontos de partida, sem a
conclusão da gerência [DECLARADO pelo agente, salvo o que se diz conferido].

Coincide: a equação já é composição de termos do kernel; nenhuma parede conhecida é da existência do
compressor, todas são da forma dele; “dar nome” tem par na literatura, a letra de extensão. Os
números dos pombos, medidos por uma segunda implementação, são os mesmos da seção 5.

O que ela trouxe e foi conferido: a cláusula “tira a letra”, que faltava na lista do Kimi (é a
hipótese do item 23); e o termo `Fronteira418.EscritaDoLeitor.decidir_sse_escrever_o_leitor`, que
entrou no item 24 e fechou a equivalência com a palavra inteira.

O que fica como candidato, sem compilar e sem entrar: que das duas perguntas do par só a da Palavra
é SAT, porque a do Verbo calado é tautologia cláusula a cláusula; e que a lente na fita equivale à
fronteira.

## 10. Referências [KNOWN]

Citadas de memória; conferir na fonte antes de publicar.

- G. S. Tseitin, 1968: a regra de extensão.
- S. A. Cook, 1976: refutação curta dos pombos na resolução estendida.
- A. Haken, 1985: a resolução é exponencial nos pombos.
- S. A. Cook e R. A. Reckhow, 1979: há sistema de prova com provas polinomiais para toda tautologia
  se e só se NP = coNP.
- S. A. Cook, 1971, e L. Levin, 1973: SAT é NP-completo. Que decidir e achar a palavra se
  equivalem (a autorredução de SAT) é resultado clássico; no kernel é termo
  (`Fronteira418.EscritaDoLeitor.decidir_sse_escrever_o_leitor`).

## 11. O nome do par no kernel

O elo anunciado na seção 8 entrou na pedra da máquina (`APedraDaMaquina`, itens 25 e 26) [REAL]:

- `nomeDoPar m p q`: o nome do par de literais `p`, `q` na letra nova `m` são três cláusulas,
  `(¬m ∨ p)`, `(¬m ∨ q)` e `(m ∨ ¬p ∨ ¬q)`.
- **25** `o_nome_do_par_guarda_o_sentido`: com `m` acima das letras da fórmula, a fórmula com o nome
  tem Nome se e só se a fórmula tem.
- **26** `o_nome_e_funcao_do_par`: onde as três cláusulas valem, o bit da letra nova é o produto dos
  dois lados; o nome não acrescenta escolha.

Compilação: no canal da gerência, contra o kernel inteiro construído, a pedra compilou com rc=0; os
44 teoremas dela ficam dentro do trio de axiomas (43) ou sem axioma nenhum (1), sem `sorry`. Recibo:
`work\cadeia_de_selo\v419\gerencia_v419\compilacao\APedraDaMaquina_compilar_12.log`. Nada foi selado.

Depois desta derivação o autor respondeu com outra frase, e a continuação está na pasta ao lado,
`work\bancada_de_derivacao\20261221_a_maquina_que_da_nomes_e_a_lagrangiana\`: lá o nome do par é o
zero de uma Lagrangiana, toda lista de nomes guarda o sentido, e toda fórmula é setas e nomes
(itens 27 a 32 da mesma pedra).

Uma precisão ao que as seções 5 e 8 dizem dos pombos: a refutação curta com nomes é tamanho de prova
escrita, com as inferências em ordem livre [KNOWN, Cook 1976]. Não é o tempo da máquina das mortes
sobre a fórmula com os nomes: ao matar a letra de um nome, o produto que ele encurtava volta
(medido na outra pasta, testes T5 e T7).
