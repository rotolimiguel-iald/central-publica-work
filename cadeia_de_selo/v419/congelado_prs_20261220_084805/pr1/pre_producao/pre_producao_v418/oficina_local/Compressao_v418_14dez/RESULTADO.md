# Compressão do posto residual da CNF na bancada da v418

**Resultado de 14/12/2026 · [OPEN] P = NP.** A enumeração das \(2^q\) palavras foi eliminada em dois cálculos úteis. O primeiro extrai relações afins de equações não lineares. O segundo certifica respostas usando interseções calculadas sem enumerar palavras. Os dois podem ficar inconclusivos. A limitação abaixo alcança até a busca de um único certificado positivo explícito pela segunda regra.

**[REAL]** Oficina isolada em Artigo/Chatgpt. A base é a candidata [RelogioPago.lean](C:/IALD/Central%20de%20Patentes/work/tres_zeros_estrela_v418_14dez/cota/RelogioPago.lean), da rodada anterior, com os nomes e a fita de TGLExt. A consulta ao Nós Vivo por unidade nova ainda não encontrou nó. A rota anterior e as fontes foram lidas diretamente. Não houve publicação, modificação de um.py, mudança de gate ou incorporação ao kernel selado. Os testes são sintéticos e exatos.

## 1. Do posto linear ao posto extraído da parte não linear

Seja \(N=2+m+\sum_{\ell}|\ell|\) o número de símbolos da fita unária da rodada anterior. Cada literal assinado \(±j\) representa o índice Lean \(j-1\). Em GF(2) com \(x_i^2=x_i\), cada cláusula é a equação \(v_C=0\), onde \(v_C\) é o produto dos fatores de falsidade \(1+x_i\) ou \(x_i\). Para cláusulas largas a rotina usa produtos auxiliares com extensão única.

**[DERIVED]** Em \(n\) variáveis após a extensão, o fecho de grau 3 tem no máximo \(W_3=\sum_{j=0}^3\binom nj\) pivôs. Cada pivô de grau até 2 entra uma vez na fila para multiplicação pelas \(n\) variáveis. Para \(M\) equações, entram até \(M+nW_2\) linhas por rodada, com até \(W_3\) eliminações por linha sobre palavras de \(W_3\) bits. A substituição das afins extraídas conserva o grau e pertence ao espaço já saturado. Duas passagens bastam. A demonstração e as ressalvas estão em [anf/RESULTADO.md](anf/RESULTADO.md). Essa é uma análise da implementação Python.

**[REAL]** O [teste de grau 3](anf/check.json) preservou os 3.078 modelos de 975 casos pequenos. Deu 272 SAT, 519 UNSAT e 184 OPEN. Na série separada de 36 fórmulas de estresse, decidiu as 36. Na família anterior, com pares positivos e implicações cíclicas, o leitor de posto projetado chegava a \(2^{16}\) visitas com 16 letras. Agora, com 32 letras, obteve 32 relações afins, 17.424 linhas tratadas e 31.776 operações XOR de linhas. Na variante com uma letra comum que desdobra cada cláusula em duas de largura 3, extraiu as mesmas 32 e deixou a letra comum livre. As medidas têm unidades diferentes.

**[REAL · grau 4]** Nos mesmos 84 suportes triplos entre nove variáveis, uma fórmula tem 46 modelos e a outra nenhum. A unicidade do monômio cúbico em cada linha impede a primeira redução. A matriz com os produtos por uma variável tem 256 colunas e até 840 linhas. Na instância impossível, a linha 271 deu a contradição, com posto 199. [degree4.json](degree4.json) contém os 20 termos, provenientes de 14 cláusulas distintas. O verificador reexpande suas polaridades independentemente da eliminação. No controle positivo, a testemunha de uns foi conferida diretamente. Em mais 200 controles, a regra de grau 4 com as duas testemunhas constantes deixou 53 casos abertos.

**[REAL · Lean]** [Refutation.lean](Refutation.lean) usa uma identidade inteira
\[
  \sum_{j=1}^{20} m_j(x)v_{C_j}(x)=1+2H(x),\qquad m_j\in\{1,x_i\}.
\]
O lado esquerdo seria zero se a fórmula fosse satisfeita. O direito é ímpar. A identidade foi gerada a partir do certificado e a meta final usa o próprio `decideSAT control = false`. A busca da prova em Python não é uma hipótese do enunciado.

## 2. Uma cota polinomial por teste para toda CNF

Escreva \(v_i\in\{0,1\}\) para a violação da cláusula \(i\), \(E=\sum_i v_i\) e \(Z=\#\{x:E(x)=0\}\). Considere polinômios racionais \(R=1+\sum_{1\le |S|\le d}c_S\prod_{i\in S}v_i\). Em toda solução \(R=1\). Com coeficientes possivelmente diferentes nos dois lados,

\[
    L(B)=\sum_x(1-E(x))B(x)^2 \ \le Z \le\
    U(A)=\sum_x A(x)^2.
\]

**[REAL · Lean]** [Residual.lean](Residual.lean) prova o intervalo, o teste \(L>0\Rightarrow\mathrm{SAT}\), o teste \(U<1\Rightarrow\mathrm{UNSAT}\) e a ligação à fita da fórmula crua. Para \(L\le0\) e \(U\ge1\), o teste retorna OPEN. As palavras do teorema têm comprimento \(N\), enquanto Python conta as atribuições às variáveis originais efetivamente mencionadas. Acrescentar bits ignorados multiplica as somas pela mesma potência de dois. A satisfatibilidade é preservada. O limiar estrito \(U<1\) pode perder poder ao duplicar palavras, por isso os valores numéricos não foram transferidos entre domínios.

**[REAL · Lean]** Após expansão das duas formas quadráticas, cada entrada é uma interseção de no máximo \(2d+1\) violações. Em [Factor.lean](Factor.lean), `factorization` substitui a soma sobre palavras pelo produto, coordenada a coordenada, do número de bits permitidos. Uma cláusula violada obriga cada um de seus literais a ser falso. Conflito dá fator zero, bit fixado dá um e bit livre dá dois. O caso de cláusulas vazias, repetições e tautologias está incluído. O esquema com índices ordenados e posições vazias tem
\[
  (m+1)^{2d+1}\le(N+1)^{2d+1}
\]
entradas e até \(2N(2d+1)(N+1)^{2d+1}\) consultas a máscaras locais. Cada consulta pode percorrer a cláusula. `compressed_verdict` prova as duas implicações para quaisquer coeficientes com termo constante unitário. O Lean conta os índices das consultas. O tempo de uma máquina de Turing inclui ainda a manipulação da fita, das matrizes e dos bits racionais.

**[DERIVED · custo adicional]** [gram.py](gram.py) remove produtos repetidos. Após as eliminações, projeta a envoltória afim de volta às variáveis originais e usa \(q\) direções independentes. Todas as soluções permanecem nessa imagem. Ela pode conter não soluções, por isso as cláusulas originais são reaplicadas. Na base projetada a interseção vira um sistema linear binário. Vale zero se inconsistente e \(2^{q-r}\) para posto \(r\) se consistente. O cálculo por posto nessa base é a implementação Python. A fatoração Lean atua nas coordenadas originais.

Para \(K=\sum_{j=0}^{\min(d,m)}\binom mj\), a raiz pede \((m+1)K(K+1)/2\) contagens de interseção. A eliminação binária por contagem usa entradas de comprimento \(q+1\) e até \((2d+1)N+q\) equações. As matrizes inteiras para os coeficientes têm entradas em módulo até \((m+1)2^q\). A minimização de \(U\) é de mínimos quadrados. Para maximizar \(L\), nos pontos com \(E\ge1\) minimiza-se a perda com pesos \(E-1\). Nas soluções o termo é constante. Logo ambos os sistemas normais são consistentes mesmo com dependências. Colunas sem pivô recebem zero.

A eliminação racional precisa de \(O(K^3)\) atualizações. Por expansão dos determinantes, menores de ordem \(j\) têm módulo até \(j!((m+1)2^q)^j\). Os coeficientes reduzidos nos passos de Gauss são razões de menores da matriz aumentada, por resolver o bloco dos pivôs e tomar seu complemento de Schur. Isso limita o número de bits por \(O(K(q+\log(m+1)+\log(K+1)))\), com custo polinomial também para as somas finais. Em SAT, a soma assinada sobre os filhos de um prefixo é a soma no pai. Manter um filho positivo recupera uma testemunha com até \(q\) reavaliações usando os mesmos coeficientes. O algoritmo verifica a testemunha original. Toda essa conta é polinomial para **d fixo**.

Os [216 controles](checks.json) foram comparados com enumeração independente nos graus 0, 1 e 2, com e sem o fecho. Nos 103 casos com até quatro cláusulas, usar \(d=m\) recuperou o número exato dos modelos pelos dois lados. Isso é esperado porque \(\prod_i(1-v_i)\) está no espaço completo, cuja expansão pode ser exponencial. O controle exaustivo fica fora da rotina de decisão.

## 3. Onde o grau cresce, inclusive para decidir

**[DERIVED · passagem da CNF para o modelo]** Para \(t\ge2\), com \(y_{t+1}=y_1\), considere
\[
 F_t=\bigwedge_{i=1}^t(x_i\vee y_i\vee z)
     \land\bigwedge_{i=1}^t(\neg x_i\vee\neg y_{i+1}\vee\neg z).
\]
São \(2t\) cláusulas de três literais, com suporte conectado, ambos os sinais e triplas distintas. Nenhuma linha cúbica inicial pode perder seu termo líder por combinação com as outras. O fecho de grau 3 fica com \(q=2t+1\). Com \(z=0\), só o primeiro grupo pode falhar. Com \(z=1\), só o segundo. Em cada caso os pares ativos são disjuntos. Cada indicador de violação \(b_i\) vale 1 em uma das quatro configurações. Sob medida uniforme, os \(t\) indicadores ativos são independentes com probabilidade \(1/4\). Há \(2\cdot3^t\) soluções, inclusive \(x_i=1,y_i=0\) para todo i.

**[REAL · Lean no modelo dos indicadores]** [Bernoulli.lean](lower/Bernoulli.lean), [Expand.lean](Expand.lean), [Basis.lean](Basis.lean) e [Obstruction.lean](Obstruction.lean) estabelecem, para quaisquer coeficientes racionais, sem supor simetria entre índices,
\[
 t\ge4(d+1)\quad\Longrightarrow\quad
 \mathbb E\!\left[(1-\textstyle\sum_i b_i)R(b)^2\right]\le0
 \qquad (\deg R\le d).
\]
A média dos dois blocos também é não positiva. A passagem da distribuição de cada bloco para as palavras da CNF está justificada no parágrafo anterior. A multiplicação pelo tamanho do espaço preserva o sinal. Como há soluções, \(U\ge1\). Portanto o teste duplo de grau fixo fica inconclusivo nessa família, mesmo otimizado.

A prova usa \(\phi_S=\prod_{i\in S}(4b_i-1)\), com \(\|\phi_S\|^2=3^{|S|}\). Na forma quadrática de \(4(\sum b_i-1)\), cada nível \(j\) tem diagonal \(3^j(t+2j-4)\). O acoplamento entre um conjunto e cada filho de tamanho \(j+1\) dá \(6\cdot3^j u_Su_T\). Ponha \(a_j=(t-4j-4)/(t-4j)\). Cada aresta com \(j<d\) contribui
\[
  3^j\left(a_j u_S^2+6u_Su_T+\frac{9}{a_j}u_T^2\right)\ge0 .
\]
Somar as arestas recupera a diagonal e deixa no topo o resto não negativo \(3^d(t-d)a_d u_S^2\) por vértice. [WeightedLayers.lean](lower/WeightedLayers.lean) prova os quadrados e [SubsetLayers.lean](lower/SubsetLayers.lean) conta as incidências. A função `nonpositive_score` já incorpora o cálculo da matriz e a mudança de base. No limiar, a igualdade é possível. Trocar a desigualdade estrita do teste por uma não estrita seria incorreto.

### Mesmo uma lista esparsa de interseções tem custo nesta regra

**[DERIVED]** Tome \(t=8k\), \(k\ge1\), e qualquer certificado global \(R\) com \(L>0\), termo constante 1 e \(s\) termos não constantes, produtos explícitos de violações. Um dos dois valores de \(z\) tem soma positiva. Nesse bloco, restrinja a zero todos os indicadores fora de qualquer conjunto de \(4k\) índices. Na soma ponderada, o termo positivo em \(b=0\) permanece e só são retirados termos não positivos. A renormalização tem fator positivo. O polinômio restrito deve ter grau pelo menos \(k\), pois com \(d=k-1\) o teorema o impediria.

Particione os \(8k\) índices em \(4k\) pares e escolha um de cada par. Cada uma das \(2^{4k}\) escolhas tem de conter o suporte de algum termo de tamanho pelo menos \(k\). Um termo assim atende no máximo \(2^{3k}\) escolhas. Logo
\[
     s\ge 2^k.
\]
**[REAL · Lean]** [Sparse.lean](Sparse.lean) prova a contagem de cobertura a partir dessa hipótese sobre os suportes. O argumento de restrição e sua ligação com os suportes do polinômio são a parte em texto. Contar todos os conjuntos de tamanho \(4k\) dá ainda \(s\ge\binom{8k}{k}/\binom{4k}{k}\). Isso vale mesmo escolhendo adaptativamente os termos de um único certificado global. A cota é exponencial em \(t\) e superpolinomial em \(N=8t^2+6t+2\) nessa numeração.

**Alcance.** Uma representação por produto, uma expressão simétrica em \(\sum b_i\), certificados distintos por ramo, mudança da lista de violações ou outro decisor podem escapar da cota. O piso não se estende a todo algoritmo de SAT. Separadamente, [ExplicitIntersections.lean](lower/ExplicitIntersections.lean) e [ExplicitSignedCNF.lean](lower/ExplicitSignedCNF.lean) tratam a variante sem deslocamento de y. Na fatia \(y_i=z=0\), a expansão exata de todas as soluções por interseções exige \(2^t\) termos, incluindo o constante. Esse último resultado trata da representação integral.

### Controle positivo e conferência da fronteira

**[REAL]** [cycle.py](cycle.py) mede o ciclo deslocado. As matrizes completas batem com a redução simétrica nas 12 comparações. A simetrização por permutações de índices conserva o valor do polinômio na origem e diminui o quadrado médio em cada camada. Por isso só melhora ou preserva os dois limites. A redução usa a base \(\binom{\sum b_i}{j}\) até grau d. É própria dessa distribuição. Foram conferidos também os três tamanhos vizinhos à fronteira para os graus de 0 a 12, com frações exatas.

| Grau | Último tamanho testado antes da fronteira | L | Na fronteira | L | Imediatamente depois | L |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 3 | 32 | 4 | 0 | 5 | −512 |
| 1 | 7 | 24576/13 | 8 | 0 | 9 | −131072/5 |
| 2 | 11 | 4718592/37 | 12 | 0 | 13 | −100663296/61 |

Com uma variável de máxima ocorrência fixada, a rotina `split_count` verifica se as cláusulas restantes têm suportes disjuntos em ambos os ramos. Nesse caso multiplica os totais locais, soma os dois ramos e confere uma testemunha quando há solução. Falta de disjunção devolve OPEN. O [controle positivo](cycle.json) chegou a \(t=1.024\), \(N=8.394.754\), com \(2\cdot3^{1024}\) soluções. Não houve expansão de \(2^{128}\) termos. Esse número é o piso deduzido para o certificado global explícito.

## 4. O que fica para a v418

**[OPEN]** O que falta é um algoritmo uniforme que, ao receber apenas a CNF, produza uma resposta em todos os casos, com construção, eventuais subdivisões, tamanhos intermediários e operações de bits pagos por um único polinômio em N. O limiar de grau impede fechar essa obrigação usando só o teste global aqui estudado. A fatoração resolve o ciclo. Ainda falta limitar a soma dos custos quando a fixação de uma variável não separa a fórmula. O alvo formal continua sendo `AFronteira` em TGLExt.AFronteiraNaLinguaClassica, com uma FinTM2. Nenhuma dessas provas preenche esse tipo.

## Reprodução e proveniência

Os programas usam Python padrão. Na pasta desta entrega, execute os comandos abaixo. Os quatro primeiros devolvem os objetos JSON de teste. O quinto regenera o corpo da prova de refutação antes das consultas de axiomas.

```text
python -B anf/check.py
python -B checks.py
python -B cycle.py
python -B degree4.py
python -B certificate.py
```

O [recibo](RECIBO.json) aponta para os fontes, logs finais e dependências locais. O código Lean foi conferido no ambiente da rodada anterior. Para recompilar, extraia a cópia sem objetos compilados nesta máquina, mantendo disponível a instalação anterior. Use `python -B build.py NOME` para cada nome do campo build_order. A prova de cada arquivo é local. Os logs finais usam apenas os axiomas indicados no recibo. Os diagnósticos de desenvolvimento anteriores permanecem na oficina e não contam como resultados finais.
