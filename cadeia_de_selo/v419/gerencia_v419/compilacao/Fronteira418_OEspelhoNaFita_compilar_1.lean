import TGLExt.APedraDaMaquina
import TGLExt.OJDeTomitaNoVetorDeBell
import TGLExt.OHabitanteDoNome
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Macros
import TGLExt.CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition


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



set_option autoImplicit false

/-!
# O espelho na fita: a mesma fronteira, do outro lado

O leitor do espelho e o espelho do código são os de `TGLExt.OCodigoEAMaquinaDeLeitura`
(`leitorDoEspelho`, `espelhoDoCodigo`): o leitor do espelho lê a lista como “alguma cláusula, toda
letra”; o espelho troca, em cada letra, a afirmada pela negada.

O que este módulo prova:

1. A pergunta do outro lado, “o leitor do espelho aceita toda palavra que tem as letras do código”
   (`aceitaTodaPalavra`), é o avesso da fronteira no código espelhado (`toda_palavra_sse_sem_nome`,
   `a_tautologia_do_espelho`, `o_outro_lado_e_o_avesso`).
2. O espelho é uma máquina polinomial da fita na fita: troca `litT` por `litF` símbolo a símbolo
   (`o_espelho_na_fita`, `espelhoNaFita`).
3. ★★ `a_tautologia_do_espelho_e_a_fronteira`: decidir na fita, com relógio polinomial, se o
   leitor do espelho aceita toda palavra é o mesmo que `AFronteira`.
4. Parede: o critério para “alguma palavra é aceita pelo leitor do espelho” é escrito cláusula a
   cláusula (`o_criterio_e_alguma_palavra_aceita`, por
   `para_o_leitor_do_espelho_o_nome_esta_escrito`), mas a resposta dele não decide a fronteira:
   há duas fórmulas com o critério verdadeiro no código espelhado e respostas opostas
   (`o_criterio_nao_decide`).

Estatuto: o espelho troca a pergunta “existe palavra aceita” pela pergunta “toda palavra é
aceita” sem pagar nada, e por isso também não a barateia. `AFronteira` segue [OPEN].
-/

namespace Fronteira418.OEspelho

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OCodigoEAMaquinaDeLeitura (leitorDoEspelho espelhoDoCodigo o_espelho_volta_a_si
  o_espelho_guarda_as_letras a_mentira_e_verdade_no_espelho
  para_o_leitor_do_espelho_o_nome_esta_escrito)
open CLRS.Chapter34.Turing.PolyBuilder

/-! ## 1. A pergunta do outro lado -/

open Classical in
/-- A pergunta do outro lado: o leitor do espelho aceita toda palavra que tem as letras do
código. -/
noncomputable def aceitaTodaPalavra (g : List (List (ℕ × Bool))) : Bool :=
  decide (∀ bits : List Bool, (∀ C ∈ g, ∀ p ∈ C, p.1 < bits.length) →
    leitorDoEspelho g bits = true)

/-- O espelho não muda os índices das letras, nos dois sentidos. -/
theorem as_letras_do_espelho (f : List (List (ℕ × Bool))) (m : ℕ) :
    (∀ C ∈ espelhoDoCodigo f, ∀ p ∈ C, p.1 < m) ↔ (∀ C ∈ f, ∀ p ∈ C, p.1 < m) := by
  constructor
  · intro h
    have h2 := o_espelho_guarda_as_letras (espelhoDoCodigo f) m h
    rwa [o_espelho_volta_a_si] at h2
  · exact o_espelho_guarda_as_letras f m

/-- ★ A fórmula não tem Nome se e só se, no código espelhado, o leitor do espelho aceita toda
palavra que tem as letras. -/
theorem toda_palavra_sse_sem_nome (f : List (List (ℕ × Bool))) :
    (∀ bits : List Bool, (∀ C ∈ espelhoDoCodigo f, ∀ p ∈ C, p.1 < bits.length) →
        leitorDoEspelho (espelhoDoCodigo f) bits = true) ↔ decideSAT f = false := by
  refine Iff.trans ?_ (a_mentira_e_verdade_no_espelho f).symm
  constructor
  · intro h bits hc
    exact h bits ((as_letras_do_espelho f bits.length).mpr hc)
  · intro h bits hc
    exact h bits ((as_letras_do_espelho f bits.length).mp hc)

/-- ★ **A TAUTOLOGIA DO ESPELHO.** No código espelhado, a pergunta do outro lado é o avesso da
fronteira. -/
theorem a_tautologia_do_espelho (f : List (List (ℕ × Bool))) :
    aceitaTodaPalavra (espelhoDoCodigo f) = !decideSAT f := by
  classical
  cases h : decideSAT f
  · rw [Bool.not_false]
    unfold aceitaTodaPalavra
    exact decide_eq_true_iff.mpr ((toda_palavra_sse_sem_nome f).mpr h)
  · rw [Bool.not_true]
    unfold aceitaTodaPalavra
    exact decide_eq_false_iff_not.mpr (fun hall =>
      absurd (h.symm.trans ((toda_palavra_sse_sem_nome f).mp hall)) (by decide))

/-- Em todo código, a pergunta do outro lado é o avesso da fronteira no código espelhado. -/
theorem o_outro_lado_e_o_avesso (g : List (List (ℕ × Bool))) :
    aceitaTodaPalavra g = !decideSAT (espelhoDoCodigo g) := by
  have h := a_tautologia_do_espelho (espelhoDoCodigo g)
  rw [o_espelho_volta_a_si] at h
  exact h

/-! ## 2. O espelho na fita é polinomial -/

/-- O espelho de um símbolo: troca a letra afirmada pela negada e deixa os outros. -/
def trocaSinal : Simbolo → Simbolo
  | .tick => .tick
  | .litT => .litF
  | .litF => .litT
  | .fimC => .fimC
  | .fimF => .fimF
  | .sep => .sep
  | .um => .um
  | .zero => .zero

theorem o_literal_no_espelho (p : ℕ × Bool) :
    codificaLiteral (p.1, !p.2) = (codificaLiteral p).map trocaSinal := by
  obtain ⟨i, b⟩ := p
  cases b <;> simp [codificaLiteral, trocaSinal, List.map_replicate]

theorem as_letras_no_espelho (C : List (ℕ × Bool)) :
    (C.map fun p : ℕ × Bool => (p.1, !p.2)).flatMap codificaLiteral =
      (C.flatMap codificaLiteral).map trocaSinal := by
  induction C with
  | nil => rfl
  | cons p C ih =>
    rw [List.map_cons, List.flatMap_cons, List.flatMap_cons, List.map_append, ih,
      o_literal_no_espelho p]

theorem a_clausula_na_fita_do_espelho (C : List (ℕ × Bool)) :
    codificaClausula (C.map fun p : ℕ × Bool => (p.1, !p.2)) =
      (codificaClausula C).map trocaSinal := by
  unfold codificaClausula
  rw [List.map_append, as_letras_no_espelho]
  rfl

theorem as_clausulas_no_espelho (f : List (List (ℕ × Bool))) :
    (espelhoDoCodigo f).flatMap codificaClausula = (f.flatMap codificaClausula).map trocaSinal := by
  induction f with
  | nil => rfl
  | cons C f ih =>
    unfold espelhoDoCodigo at ih ⊢
    rw [List.map_cons, List.flatMap_cons, List.flatMap_cons, List.map_append, ih,
      a_clausula_na_fita_do_espelho C]

/-- ★ O espelho na fita é a troca do sinal, símbolo a símbolo. -/
theorem o_espelho_na_fita (f : List (List (ℕ × Bool))) :
    codificaSoFormula (espelhoDoCodigo f) = (codificaSoFormula f).map trocaSinal := by
  unfold codificaSoFormula codificaEntrada codificaFormula
  rw [List.map_append, List.map_append, List.map_append, as_clausulas_no_espelho]
  rfl

/-- O corpo do laço do espelho: um símbolo por símbolo. -/
def corpoEspelho : LoopBody Simbolo Simbolo where
  emit s := [trocaSinal s]
  cost _ := 1
  emit_length_le_cost := by
    intro s
    simp

theorem o_corpo_e_a_troca (l : List Simbolo) :
    l.flatMap corpoEspelho.emit = l.map trocaSinal := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    rw [List.flatMap_cons, List.map_cons, ih]
    rfl

/-- Troca a codificação da saída quando as palavras coincidem. -/
noncomputable def trocaSaida {α β β' Γ Δ : Type} {ea : α → List Γ} {eb : β → List Δ}
    {eb' : β' → List Δ} {f : α → β} {f' : α → β'}
    (C : Turing.TM2ComputableInPolyTime ea eb f) (h : ∀ a, eb (f a) = eb' (f' a)) :
    Turing.TM2ComputableInPolyTime ea eb' f' where
  tm := C.tm
  inputAlphabet := C.inputAlphabet
  outputAlphabet := C.outputAlphabet
  time := C.time
  outputsFun a := by
    rw [← h a]
    exact C.outputsFun a

/-- O laço do espelho, lido sobre a fórmula. -/
noncomputable def espelhoCru :
    Turing.TM2ComputableInPolyTime codificaSoFormula
      (fun f => (codificaSoFormula f).flatMap corpoEspelho.emit) id :=
  let B := boundedLoop_computableInPolyTime corpoEspelho
  { tm := B.tm
    inputAlphabet := B.inputAlphabet
    outputAlphabet := B.outputAlphabet
    time := B.time
    outputsFun := fun f => B.outputsFun (codificaSoFormula f) }

/-- ★ O espelho é uma máquina polinomial da fita na fita. -/
noncomputable def espelhoNaFita :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula espelhoDoCodigo :=
  trocaSaida espelhoCru (fun f => by
    show (codificaSoFormula f).flatMap corpoEspelho.emit = codificaSoFormula (espelhoDoCodigo f)
    rw [o_corpo_e_a_troca, o_espelho_na_fita])

/-! ## 3. A pergunta do outro lado é a fronteira -/

/-- ★ Do decisor polinomial sai a máquina polinomial da pergunta do outro lado. -/
theorem o_decisor_responde_o_outro_lado
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida aceitaTodaPalavra) := by
  let D' : Turing.TM2ComputableInPolyTime codificaSoFormula Turing.TM2Comp.boolEncoding decideSAT :=
    trocaSaida D (fun _ => rfl)
  obtain ⟨C₁⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch espelhoNaFita D'
  obtain ⟨C₂⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch C₁
    Turing.TM2Comp.notComputableInPolyTime
  exact ⟨trocaSaida C₂ (fun g => by
    show [!(decideSAT (espelhoDoCodigo g))] = [aceitaTodaPalavra g]
    rw [o_outro_lado_e_o_avesso])⟩

/-- ★ Da máquina polinomial da pergunta do outro lado sai o decisor polinomial. -/
theorem o_outro_lado_decide
    (T : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida aceitaTodaPalavra) :
    AFronteira := by
  let T' : Turing.TM2ComputableInPolyTime codificaSoFormula Turing.TM2Comp.boolEncoding
      aceitaTodaPalavra :=
    trocaSaida T (fun _ => rfl)
  obtain ⟨C₁⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch espelhoNaFita T'
  obtain ⟨C₂⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch C₁
    Turing.TM2Comp.notComputableInPolyTime
  exact ⟨trocaSaida C₂ (fun f => by
    show [!(aceitaTodaPalavra (espelhoDoCodigo f))] = [decideSAT f]
    rw [a_tautologia_do_espelho, Bool.not_not])⟩

/-- ★★ **A TAUTOLOGIA DO ESPELHO É A FRONTEIRA.** Decidir na fita, com relógio polinomial, se o
leitor do espelho aceita toda palavra é o mesmo que `AFronteira`. -/
theorem a_tautologia_do_espelho_e_a_fronteira :
    AFronteira ↔
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida aceitaTodaPalavra) :=
  ⟨fun h => Nonempty.elim h o_decisor_responde_o_outro_lado,
    fun h => Nonempty.elim h o_outro_lado_decide⟩

/-! ## 4. Parede: o critério do espelho não decide -/

/-- O critério para “alguma palavra é aceita pelo leitor do espelho”: alguma cláusula sem a
mesma letra afirmada e negada. -/
def criterioDoEspelho (g : List (List (ℕ × Bool))) : Prop :=
  ∃ C ∈ g, ∀ p ∈ C, ∀ q ∈ C, p.1 = q.1 → p.2 = q.2

/-- O critério vale se e só se o leitor do espelho aceita alguma palavra. -/
theorem o_criterio_e_alguma_palavra_aceita (g : List (List (ℕ × Bool))) :
    criterioDoEspelho g ↔ ∃ bits : List Bool, leitorDoEspelho g bits = true :=
  (para_o_leitor_do_espelho_o_nome_esta_escrito g).symm

/-- A fórmula `x₀ ∧ ¬x₀` não tem Nome. -/
theorem a_contradicao_nao_tem_nome : decideSAT [[(0, true)], [(0, false)]] = false := by
  unfold decideSAT
  rw [decide_eq_false_iff_not]
  rintro ⟨bs, h⟩
  cases bs with
  | nil => simp [verificaNaFita] at h
  | cons b bs => cases b <;> simp [verificaNaFita] at h

/-- A fórmula `x₀` tem Nome. -/
theorem a_letra_tem_nome : decideSAT [[(0, true)]] = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact ⟨[true], rfl⟩

/-- ★ **PAREDE: O CRITÉRIO DO ESPELHO NÃO DECIDE.** O critério vale no código espelhado de `x₀`
e no de `x₀ ∧ ¬x₀`, que têm respostas opostas; nenhuma leitura do critério dá a fronteira. -/
theorem o_criterio_nao_decide :
    criterioDoEspelho (espelhoDoCodigo [[(0, true)], [(0, false)]]) ∧
      criterioDoEspelho (espelhoDoCodigo [[(0, true)]]) ∧
      decideSAT [[(0, true)], [(0, false)]] ≠ decideSAT [[(0, true)]] ∧
      ¬ ∃ r : Prop → Bool, ∀ f, decideSAT f = r (criterioDoEspelho (espelhoDoCodigo f)) := by
  have h1 : criterioDoEspelho (espelhoDoCodigo [[(0, true)], [(0, false)]]) :=
    ⟨[(0, false)], by simp [espelhoDoCodigo], by simp⟩
  have h2 : criterioDoEspelho (espelhoDoCodigo [[(0, true)]]) :=
    ⟨[(0, false)], by simp [espelhoDoCodigo], by simp⟩
  have hne : decideSAT [[(0, true)], [(0, false)]] ≠ decideSAT [[(0, true)]] := by
    rw [a_contradicao_nao_tem_nome, a_letra_tem_nome]
    decide
  refine ⟨h1, h2, hne, ?_⟩
  rintro ⟨r, hr⟩
  have he : criterioDoEspelho (espelhoDoCodigo [[(0, true)], [(0, false)]]) =
      criterioDoEspelho (espelhoDoCodigo [[(0, true)]]) :=
    propext (iff_of_true h1 h2)
  exact hne (by rw [hr, hr [[(0, true)]], he])

end Fronteira418.OEspelho
#print axioms Fronteira418.OEspelho.as_letras_do_espelho
#print axioms Fronteira418.OEspelho.toda_palavra_sse_sem_nome
#print axioms Fronteira418.OEspelho.a_tautologia_do_espelho
#print axioms Fronteira418.OEspelho.o_outro_lado_e_o_avesso
#print axioms Fronteira418.OEspelho.o_literal_no_espelho
#print axioms Fronteira418.OEspelho.as_letras_no_espelho
#print axioms Fronteira418.OEspelho.a_clausula_na_fita_do_espelho
#print axioms Fronteira418.OEspelho.as_clausulas_no_espelho
#print axioms Fronteira418.OEspelho.o_espelho_na_fita
#print axioms Fronteira418.OEspelho.o_corpo_e_a_troca
#print axioms Fronteira418.OEspelho.o_decisor_responde_o_outro_lado
#print axioms Fronteira418.OEspelho.o_outro_lado_decide
#print axioms Fronteira418.OEspelho.a_tautologia_do_espelho_e_a_fronteira
#print axioms Fronteira418.OEspelho.o_criterio_e_alguma_palavra_aceita
#print axioms Fronteira418.OEspelho.a_contradicao_nao_tem_nome
#print axioms Fronteira418.OEspelho.a_letra_tem_nome
#print axioms Fronteira418.OEspelho.o_criterio_nao_decide
