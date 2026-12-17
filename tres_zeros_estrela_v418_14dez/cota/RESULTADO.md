# Cota da bancada para a v418

**[REAL]** Foram conferidas nove mudanças desde o retrato da bancada anterior, em dois lotes do [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1). A última revisão lida foi [4889cd5685b2](https://github.com/rotolimiguel-iald/the_boundary/commit/4889cd5685b268898aff5f4c84212d34612c2732). As duas fontes do PR compiladas como dependências foram OTetoDoCorte e ALenteDeFresnel. A primeira conserva um aviso de estilo. As três candidatas locais somam 45 teoremas com relatório de axiomas conferido, sem sorryAx. Elas ficaram na oficina. Não houve alteração de ramo, kernel publicado ou selo.

**[OPEN] P = NP permanece em aberto nesta entrega.** Há uma cota efetiva para todo input e cotas polinomiais em classes identificáveis. O objeto exigido por AFronteira é uma máquina Turing.FinTM2 que decide a fórmula crua com um único polinômio em seu comprimento. A máquina e esse limite universal continuam pendentes.

## 1. O custo de ocupar o posto

N é o comprimento de codificaSoFormula, m o número de cláusulas e i o índice começando em zero. Cada ocorrência custa i + 1 símbolos. Assim N = 2 + m + Σ(i + 1). A prova de [CorteUnario](CorteUnario.lean) usa que cada letra distinta foi paga ao menos uma vez. Para todo corte k de largura wₖ,

\[
 w_k(w_k+1)+2(m+2)\le 2N,\qquad w_k\le \lfloor\sqrt{2N}\rfloor .
\]

A prova não exige uma ordem ótima. Em [RelogioPago](RelogioPago.lean), solve recebe a fórmula sozinha e usa N camadas. O número N é suficiente para cobrir todos os índices. A leitura de bits adicionais preserva a decisão. Para contar palavras deve-se declarar e conservar o comprimento n desejado.

O contador inclui uma normalização inicial, dois filhos por resíduo, as comparações da remoção de repetições até o primeiro acerto ou o fim e a consulta final pela fórmula vazia. O algoritmo preserva a última ocorrência, como dedup no PR. Para r resíduos, as 2r saídas exigem no máximo (2r)(2r−1)/2 comparações. Cada resíduo gerado ocupa no máximo N + 1 símbolos. Se R é o maior número de resíduos distintos de uma camada, os termos correct, paid, log_width e unary_budget dão

\[
 \operatorname{solve}(f)_1=\operatorname{decideSAT}(f),\qquad
 W\le 1+N(2R+2R^2)+R,\qquad R\le 1+2^{\lfloor\sqrt{2N}\rfloor}.
\]

**Consequência.** Se em cada corte \(2^{w_k}\le(N+1)^c\), para um mesmo c, basta substituir \(R\) por \(1+(N+1)^c\). Para \(c=1\), o teto é \(2N^3+10N^2+13N+3\) operações de registro. Gerar ou comparar registros codificados em unário pode ser implementado por varreduras lineares, com fitas auxiliares para a cláusula em curso. Uma implementação sequencial pode comparar cada filho com os posteriores, rebobinando a fita a cada filho. O trabalho adicional nessas varreduras é polinomial em N e R. O contador Lean não mede os passos de uma FinTM2. O limite geral obtido para W é subexponencial em N **unário** e ainda excede um polinômio.

Na investidura de AMaquinaComPosto, n consultas multiplicam o teto por no máximo n se forem refeitas e as fórmulas não crescerem. Outra opção é conduzir uma testemunha por resíduo, implementada em [SAT.py](SAT.py) na função meter. Os prefixos têm no máximo N bits. Nenhuma resposta de decideSAT é solicitada em tempo de execução. O preço convencionado em AOcupacaoEmRuntime mede outra grandeza.

## 2. A lente de Fresnel com inteiros

Se c(x) é o número de cláusulas violadas, \(0\le c(x)\le m\). Para n letras, tome \(B=2^{n+1}\) e \(s=(n+1)\ln 2\). A carga de OMeioNatPorLetra é superada sem ajustar parâmetros a dados. [LenteInteira](LenteInteira.lean) liga essa abertura ao teorema do PR.

\[
 H=\sum_{x\in\{0,1\}^n} B^{m-c(x)},\qquad
 Z(s)=H/B^m,\qquad H<2^{(n+1)(m+1)}.
\]

**[REAL · Lean]** top_digit prova que a divisão inteira de H por \(B^m\) conta exatamente os Nomes. integer_threshold decide se existe custo zero por \(H\ge B^m\). A representação inteira elimina o problema de precisão. O limite de bits não calcula a soma por si só.

**[DERIVED · algoritmo]** [Fresnel.py](Fresnel.py) começa com peso 1. Cada ramo guarda uma máscara das cláusulas atravessadas que já foram satisfeitas. Ao sair a última letra de uma cláusula, se a cláusula foi satisfeita, desloca-se o inteiro em n + 1 bits. Caso contrário, o seu fator é 1. Uma cláusula vazia sempre contribui fator 1. Apagam-se os bits encerrados. Somam-se inteiros com máscara igual. O invariante é a soma de \(B^{\#\text{cláusulas encerradas satisfeitas}}\) sobre os prefixos dessa máscara. O próximo fator depende apenas da máscara e da letra. common_suffix justifica a distributividade usada na fusão. Ao fim, todas as máscaras estão vazias. O inteiro único é H. Não há transporte entre dígitos, pois cada coeficiente é no máximo \(2^n<B\). O primeiro índice de energia com dígito não nulo dá o chão de OChaoDoEspectro.

Se \(a_k\) cláusulas atravessam o corte, a máscara tem no máximo \(2^{a_k}\) valores. Também é determinada pelos \(w_k\) bits anteriores vivos. Para o pico \(R_F\) desta lente, distinto do pico R de solve,

\[
 R_F\le\max_k 2^{\min(a_k,w_k)},\qquad
 G\le 2nR_F,\qquad D\le 2nR_F^2 .
\]

G conta transições e D comparações de máscaras. Uma varredura por letra dos literais e a montagem das máscaras cabem em \(O((N+1)^3)\) operações de bits por letra, mesmo relendo os campos unários. Chaves ocupam m bits e os valores têm \(O((N+1)^2)\) bits para \(n\le N\). Deslocar, copiar, comparar e somar podem ser feitos por varredura. Com duas listas sequenciais e busca linear, um teto conservador é **\(O((N+1)^4 R_F^2)\)**. Há uma cota polinomial inclusive para a contagem exata se \(\min(a_k,w_k)\le c\log_2(N+1)\) em cada corte, com c fixo. A análise da execução é externa ao Lean. A definição image no Lean é a soma de referência. A equivalência completa do programa por máscaras ainda não foi mecanizada.

## 3. Onde o leitor paga exponencialmente em qualquer ordem

[REAL · Lean] crossing e pays_crossing provam que, se os prefixos \(u_i\) têm o mesmo comprimento e \(f(u_i v_j)=1\) exatamente para i = j, a camada tem ao menos tantos resíduos quanto índices. Se o corte ocorre antes de N, solve paga ao menos duas gerações por índice. A prova cobre a normalização dos estados mortos.

[DERIVED · aplicação] Use \(2t\) letras de vértice e uma letra \(y_{ij}\) por aresta do grafo completo. Quatro cláusulas ternárias por aresta impõem \(y_{ij}=x_i\oplus x_j\). Em qualquer ordem fixa, corte logo após ler t letras de vértice. Emparelhe cada vértice lido com um futuro. Para cada uma das \(2^t\) palavras, dê aos dois vértices de cada par o mesmo bit e preencha as arestas por XOR. Todos os pares emparelhados têm y = 0. Misturar o prefixo de uma palavra com o sufixo de outra diferente viola uma dessas arestas, onde quer que seu y tenha sido lido. Logo R ≥ \(2^t\) em toda ordem. A mesma separação vale para máscaras que preservam as continuações. Há \(O(t^2)\) variáveis e cláusulas e \(N=O(t^4)\) em unário denso. O limite supera todo polinômio em N para esse leitor.

A família é fácil por eliminação linear. O piso mede o mecanismo de listar resíduos e preservá-los por continuação. Uma máquina que só decide a existência pode descartar muito mais informação.

## 4. Uma rota que ultrapassa esse piso

[AFFINE.py](AFFINE.py) reconhece blocos de paridade e unitárias. [SAT.py](SAT.py), função solve, aceita CNF geral. Remove tautologias, extrai equações de unitárias e grupos completos de cláusulas de duas ou três variáveis que excluem uma classe de paridade. Guarda as cláusulas restantes. A eliminação em GF(2) encontra inconsistência ou uma solução particular e uma base do núcleo.

Se V é o suporte da parte restante, projeta-se o núcleo nas coordenadas V. Durante a eliminação dessas projeções, conserva-se também o vetor integral de cada pivô. Seja q o posto da projeção. Os vetores retidos permitem visitar todas as leituras relevantes, mantendo as equações lineares. Duas soluções com a mesma projeção dão os mesmos valores às cláusulas que faltam. Isso prova cobertura e permite devolver testemunha inteira. O cálculo de q e a construção das bases usam trabalho polinomial antes da enumeração. São no máximo \(2^q\) visitas de custo polinomial cada. Portanto a classe de posto projetado logarítmico tem algoritmo polinomial, independentemente da largura da ordem. Uma inconsistência linear encerra antes dessa enumeração.

[OPEN] O próprio híbrido tem pior caso exponencial. Para q ≥ 4, tome todas as cláusulas positivas de dois índices distintos e as implicações em ciclo \(x_i\to x_{i+1}\). Não se extrai bloco completo de paridade. O ciclo exige bits iguais e as cláusulas positivas excluem a palavra nula. A ordem implementada alcança a única solução na visita \(2^q\). Essa família é 2-SAT e admite outros algoritmos. A construção delimita o híbrido, sem estabelecer dificuldade para toda máquina.

## 5. Medições reproduzíveis e fronteira

- [SAT.json](SAT.json) registra 645 casos contra enumeração, 522 SAT e 123 UNSAT. Foram verificadas 40 ordens amostradas do exemplo de cruzamento. No grafo de 64 vértices com 2.080 variáveis e 8.064 cláusulas, q = 0, houve uma visita após a eliminação, ante o piso demonstrado de \(2^{32}\) resíduos do leitor por camadas. O piso não foi enumerado. No ciclo de 16 variáveis, o híbrido visitou 65.536 atribuições.
- [Fresnel.json](Fresnel.json) registra 585 histogramas inteiros conferidos contra enumeração, incluindo 411 UNSAT. Em 12 pares, 4.096 Nomes em ambas as ordens, o pico caiu de 4.096 para 2 e as comparações de 22.369.620 para 48. Uma cláusula sobre 1.024 letras teve largura anterior 1.023, uma cláusula atravessada e pico 2.
- [AFFINE.json](AFFINE.json) registra 420 casos confrontados e 262 rejeições de entradas fora da classe. Não se somam as baterias como casos únicos.
- Para reproduzir, executar python -B AFFINE.py, python -B SAT.py e python -B Fresnel.py nesta pasta. As três saídas foram conferidas novamente contra os JSON. As fontes Lean usam a biblioteca da oficina anterior, OTetoDoCorte e ALenteDeFresnel do PR. Compilar CorteUnario e RelogioPago antes de LenteInteira. O pacote é incremental.
- A conversa do Claude do PR recebeu a pergunta sobre PALAVRA e a cota pelo envio oficial à sessão. O recibo confirma a aceitação da mensagem. Nenhum parecer externo foi atribuído ao Claude.

**O que falta para fechar.** Encontrar uma representação com atualização, decisão e custo total polinomiais para toda CNF, ou outro algoritmo uniforme com essa propriedade, e demonstrar a ponte até a máquina exigida no kernel. A precisão da imagem nesta abertura foi resolvida na representação inteira. Construir a imagem no caso geral continua sendo uma tarefa mais forte que decidir a existência de Nome.