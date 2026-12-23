# A máquina que dá nomes é a Lagrangiana

Derivação da frase do autor de 21/12/2026 (20h33), feita pela gerência c1 pela regra de derivar
primeiro. Estatutos: [REAL] é teorema do kernel compilado aqui; [KNOWN] é literatura, citada de
memória; [ONTO] é leitura; [OPEN] é aberto. Nada aqui decide `AFronteira`, que segue [OPEN].

## 1. O que chegou

A frase, por bytes: «A máquina que dá nomes é a lagrangeana da TGL»
(`work\cunhagens_13out\OPERADOR_21dez_a_maquina_que_da_nomes_e_a_lagrangeana_da_tgl_verbatim.txt`;
o sha256 está no `FONTE.json` desta pasta). Ela responde ao relatório das 20h30, que terminava em
“a máquina que falta é a que dá nome ao par”.

Duas falas anteriores do autor entram na leitura:

- a lei de 17/11: «ela é a compressão porque comprime um par em um único nome (simbolo/signo)»;
- a leitura de 18/12, como está no handoff da v419: «a fronteira é a dupla leitura (Legendre/Lagrange), ida e volta».

## 2. A frase como equação: as tipagens

“Dá nomes” e “Lagrangiana” têm mais de um par no kernel. Cada linha toma a frase inteira.

| | “dá nomes” | “Lagrangiana” | estatuto |
|---|---|---|---|
| A | selecionar o Nome (a palavra que passa) | o zero da Lagrangiana | [REAL], já selado e na v419 |
| B | deixar só os Nomes | o fluxo da Lagrangiana | [REAL], v419 |
| C | escrever o Nome na fita | a Lagrangiana como escrita | [REAL]: equivale a `AFronteira` |
| D | dar uma letra nova a um par (lei de 17/11) | o vínculo de uma Lagrangiana | [REAL] novo, seção 4 |
| E | encurtar a volta (o certificado) | a volta, lida como Lagrange | [KNOWN] + leitura [ONTO] |
| F | o multiplicador como nome da cláusula | o dual com multiplicadores | recusada pelo kernel |
| G | o projetor de posto 1 | a forma de Lagrange `1 = q² + α²` | [REAL], mas é outro assunto |

A linha F é vazia por teorema: com um multiplicador constante por cláusula, havendo Nome todo
multiplicador é ótimo, e sem Nome o dual não tem ótimo
(`Fronteira418.QWEN.com_nome_todo_multiplicador_e_otimo`,
`Fronteira418.QWEN.sem_nome_o_dual_nao_tem_otimo`). O multiplicador constante só carrega o bit.

A linha G é o regime da leitura angular (`Verdade.q_sq_add`); não toca a fórmula. A Lagrangiana
radicalizada de 2025 não tem termo, e para o bit do zero é invisível: toda função que zera só no
zero dá o mesmo bit.

## 3. O que já era teorema

- **A.** `lagrangian_zero_iff_mem_ker` (módulo `HilbertHome`): `‖D x‖ = 0 ⟺ x ∈ ker D`. Na fita,
  `Fronteira418.QWEN.lagrangianaNaFita_eq_zero_iff`: com multiplicadores não negativos,
  `L(f, w, μ) = 0 ⟺ w` passa na verificação de `f`. E
  `Fronteira418.QWEN.zeroDaLagrangiana_eq_decideSAT`: o bit “a Lagrangiana tem zero” é o sentido.
- **B.** `Fronteira418.QWEN.o_fluxo_da_lagrangiana_deixa_so_os_nomes`, com
  `Fronteira418.QWEN.gerador_anula_so_os_nomes`: o fluxo `v(x) ↦ (1 − β_TGL)^{L(x,0)} v(x)`, repetido,
  tende à projeção sobre os Nomes.
- **C.** `Fronteira418.QWEN.a_escrita_e_a_fronteira`: há máquina de fita com relógio polinomial que
  escreve o bit do zero lendo só a fórmula se e só se `AFronteira`.
- **O par já estava na Lagrangiana.** `Fronteira418.QWEN.lagrangiana_do_par`: na cláusula de um
  par, `¬x₀ ∨ ¬x₁`, `L = x₀·x₁`. `Fronteira418.QWEN.diferencaMista_do_par`: a diferença mista é 1.
- **A morte é Legendre.** `APrimitivaNaFita.a_morte_zera_onde_zera_o_legendre_em_zero` e
  `AMorteNoPocoComoSinal.a_morte_e_a_projecao`: matar a letra é projetar; os zeros são os do mínimo
  nas duas faces da letra.
- **A letra é o nome de um par.** `o_tamanho_da_morte` (pedra da máquina, item 3): com a letra, a
  soma dos dois lados; morta a letra, o produto.

## 4. O que entrou como teorema (pedra da máquina, itens 25 a 32)

O nome do par de literais `p`, `q`, na letra nova `m`, são três cláusulas:

    (¬m ∨ p)    (¬m ∨ q)    (m ∨ ¬p ∨ ¬q)

As duas primeiras dizem “o nome manda cada literal do par”; a terceira, “o par manda o nome”.

- **25** `o_nome_do_par_guarda_o_sentido`: `SAT(nome ∧ f) ⟺ SAT(f)`, com `m` acima das letras de `f`.
- **26** `o_nome_e_funcao_do_par`: onde as três valem, `m = p·q`.
- **27** `a_lagrangiana_do_nome_zera_no_produto`: `L(nome, w, μ) = 0 ⟺ w_m = p(w)·q(w)`; e
  `nome ∧ f` passa em `w` se e só se `f` passa em `w` e `w_m = p(w)·q(w)`.
  Em polinômio, sem multiplicadores: `L = m(1 − p) + m(1 − q) + (1 − m)·p·q`, que é zero só em
  `m = p·q` (conta da gerência; o conjunto dos zeros está conferido na bancada, T1).
- **28** `a_maquina_que_da_nomes_guarda_o_sentido`: toda lista de nomes, com nome de nome, guarda o
  sentido. A regra que escolhe os pares não entra na hipótese.
- **29** `dar_nomes_nao_muda_o_zero_da_lagrangiana`: o bit do zero é o mesmo.
- **30** `com_o_nome_dois_lados_sao_um`: onde o nome vale, `¬m ⟺ (¬p ∨ ¬q)`. É a lei de 17/11 na
  letra: o par de lados lido como um só nome.
- **31** `toda_formula_e_setas_e_nomes`: cada cláusula de três lados ou mais dá nome ao par dos seus
  dois primeiros lados (negados) e troca os dois pela negação do nome, até ficar com dois lados.
  Então: as cláusulas que ficam têm até dois lados (as setas); em toda palavra, setas com nomes
  passam se e só se a fórmula com os nomes passa; `SAT(setas ∧ nomes) ⟺ SAT(f)`; e o bit do zero da
  Lagrangiana é o mesmo. Um nome por lado além do segundo.
- **32** `as_setas_sao_lidas_na_fita`: as setas, sozinhas, são lidas na fita pela máquina das setas
  dentro do relógio polinomial dela (`AMaquinaDasSetas.a_seta_na_fita`, selado).

## 5. A forma de Lagrange da frase

Pelo item 31 com o item 27, e com `lagrangianaNaFita_eq_zero_iff`:

    L(f) tem zero  ⟺  L(setas) + Σ_k L(nome_k) tem zero
                   ⟺  há palavra em que as setas passam e cada w_{m_k} = p_k(w)·q_k(w)

É a forma de um problema com vínculos: a parte livre são as setas, que a fita já lê em tempo
polinomial; os vínculos são os nomes, `m_k = p_k·q_k`, e cada um é o zero do seu termo. Das três
cláusulas de um nome, duas são setas; só a terceira tem três lados. A largura três, onde o kernel
localiza a fronteira desde a v412, fica inteira na cláusula em que o par manda o nome.

O que é teorema: a igualdade dos zeros e a forma. O que é leitura [ONTO]: que a máquina que dá
nomes **seja** a Lagrangiana. O nome difere do multiplicador constante da linha F num ponto exato:
o bit do nome é função da palavra (item 26), e é por isso que ele carrega mais que o bit.

Na dupla leitura da casa (`ADuplaLeitura`), a ida é a palavra de custo zero, e as mortes a leem;
a volta é o certificado de que toda palavra paga. Os nomes servem a volta: com letras novas, os
pombos têm certificado de tamanho polinomial [KNOWN, Cook 1976], onde sem elas ele é exponencial
[KNOWN, Haken 1985]. Ler a máquina que dá nomes como o lado de Lagrange dessa dupla leitura é [ONTO].

## 6. A medida

`bancada_da_maquina_que_da_nomes.py`, com a partitura escrita dentro e lida ao autor antes de rodar.
Decide se as contas acima estão exatas em fórmulas pequenas; não decide nada sobre a fronteira; um
negativo seria erro de enunciado de quem escreveu. Resultado em
`RESULTADO_bancada_da_maquina_que_da_nomes.json`: nenhuma violação.

| teste | pontos | violações | o que mediu |
|---|---|---|---|
| T1 o nome é o produto; a Lagrangiana do nome zera nele | 576 | 0 | itens 26 e 27 |
| T2 com o nome, dois lados são um | 288 | 0 | item 30 |
| T3 toda lista de nomes guarda os Nomes | 400 | 0 | itens 28 e 29 |
| T4 toda fórmula é setas e nomes | 500 | 0 | item 31: 1524 nomes para 1524 lados além do segundo; 1524 cláusulas de três lados, nenhuma fora dos nomes |
| T5 mortas as letras dos nomes, volta a fórmula | 300 | 0 | os Nomes são os mesmos; as cláusulas passam de 611 para 1359 |
| T6 a conta de uma morte | 13956 | 0 | a morte custa `resto + α·δ`; o mínimo nas duas faces custa `resto + min(α, δ)`; em 616 pontos a morte custa mais |
| T7 o nome troca o produto pela soma | 400 | 0 | 2013 cláusulas na soma, 2542 no produto; morto o nome, volta o produto, cláusula a cláusula |

T5 e T7 dizem a mesma coisa pelos dois lados: o nome encurta, e a morte do nome devolve o que ele
encurtava. Dar nomes e depois matar todas as letras não ganha nada.

## 7. A derivação independente

`DERIVACAO_INDEPENDENTE_sonnet.md`: outro modelo recebeu a frase e os pontos de partida, sem a
conclusão da gerência [DECLARADO pelo agente, salvo o que se diz conferido].

Coincide: as tipagens A, B, C e D; a linha F vazia por teorema do kernel; o ponto onde para.

O que ela trouxe e foi acatado:

- **Tamanho de prova não é tempo de máquina.** A refutação curta dos pombos com nomes é tamanho de
  prova escrita, com as inferências em ordem livre. A máquina das mortes mata as letras na ordem
  dela, e o relógio dela depende da maior sombra; o kernel só dá cota inferior da sombra pela
  refutação, nunca o contrário. Isso precisa a frase da gerência das 20h30 “a máquina que dá nome
  ao par”: o exato é “a prova escrita com nomes”. Está dito no cabeçalho da pedra.
- **Ao matar a letra do nome, o produto volta.** Conferido aqui em T5 e T7.
- **A conta de uma morte** (`resto + α·δ` contra `resto + min(α, δ)`): conferida aqui em T6, por
  outra implementação. No kernel estão os zeros (`o_custo_morto_zera_onde_zera_o_minimo`), não os
  valores.

O que fica como candidato, sem compilar e sem entrar: os valores da conta de uma morte como teorema;
e a equivalência entre `AFronteira` e uma regra de nomear que deixe a sombra polinomial. Esta última
é mais uma forma da mesma parede, e uma das direções pede compor máquinas de fita sob promessa.

## 8. Onde a derivação para

Ler os nomes junto com as setas, na fita, com relógio: isso não tem termo. A máquina das setas lê as
setas; a cláusula em que o par manda o nome tem três lados, e para ela não há leitura polinomial
provada. `AFronteira` segue [OPEN].

Qual par nomear deixou de ser a pergunta da largura: a ordem dos lados basta (item 31). Fica a
pergunta do tamanho: qual lista de nomes faz as mortes seguintes não crescerem, em cada fórmula.

## 9. Compilação e arquivos

- A pedra: `work\cadeia_de_selo\v419\gerencia_v419\TGLExt\APedraDaMaquina.lean`, 44 teoremas e 10
  definições. No rascunho compilou de primeira: 43 teoremas dentro do trio de axiomas e 1 sem axioma
  nenhum, sem erro, sem aviso, sem `sorry`.
- No canal da gerência, contra o kernel inteiro construído, compilou com rc=0 em 27 s: os mesmos 43
  teoremas dentro do trio e 1 sem axioma nenhum (`a_curta_tem_dois_lados`), sem erro, sem aviso,
  sem `sorry`. O recibo é
  `work\cadeia_de_selo\v419\gerencia_v419\compilacao\APedraDaMaquina_compilar_12.log`.
- Na montagem das 293 pedras da v419 a guarda do texto não recusou nada; o extrato passou a 2970
  teoremas e 1680 definições.
- Nada foi selado. A caixa do kernel inteiro, com a auditoria dos axiomas, e a rodada curta vêm
  depois; o que se diz aqui é da pedra, não do selo.

## 10. Referências [KNOWN]

Citadas de memória; conferir na fonte antes de publicar.

- G. S. Tseitin, 1968: a regra de extensão (dar nome a uma subfórmula).
- S. A. Cook, 1976: refutação curta dos pombos na resolução estendida.
- A. Haken, 1985: a resolução é exponencial nos pombos.
- S. A. Cook e R. A. Reckhow, 1979: sistemas de prova e NP = coNP.
- M. Davis e H. Putnam, 1960: a eliminação de variável por resolução (a morte da letra).
- I. G. Rosenberg, 1975, e G. P. McCormick, 1976: uma variável nova para o produto de duas, com
  penalidade ou com três desigualdades.
- N. Manthey, M. Heule e A. Biere, 2012: acrescentar uma variável para trocar um produto de
  cláusulas por uma soma (o inverso da eliminação).
- R. T. Rockafellar, 1970: Legendre–Fenchel e a dualidade de Lagrange.
