# O peso, o traço e o Um de ω

15/12/2026 · Física / TGL · candidata local para a v418

[INPUT] “peso como derivada do traço é a identidade de ômega quando um absoluto”

**[DERIVED] Se “absoluto” significa permanecer um diante de toda variação independente dos pesos das faces, a proposição vale para a carga diagonal.** A leitura uniforme dá a média. A permanência de um em todas as leituras força a carga a ser a própria identidade. Nesse caso cada palavra está proibida exatamente uma vez. Uma palavra livre aparece como custo zero.

## 1. Qual é o traço e qual é o objeto

Seja \(X=\{0,1\}^n\), \(N=2^n\), \(Q_i\) o projetor diagonal das palavras que violam a ocorrência \(i\) de uma cláusula, \(K=\sum_i Q_i\) e \(k(x)=K_{xx}\). Uma cláusula tautológica tem projetor zero. Literais repetidos dentro de uma cláusula contam uma vez. Duas ocorrências da mesma cláusula geram duas contribuições à carga. A cláusula vazia cobre o cubo. Nome significa \(x\in X\) com \(k(x)=0\).

[REAL · Lean local] A função escalar usada em `Unit.lean` é a média do polinômio do bloqueio.
\[
F(t)=\frac1N\operatorname{Tr}((1-t)^K)=\frac1N\sum_x(1-t)^{k(x)},\qquad
F(0)=1,\qquad W=-F'(0)=\frac1N\sum_x k(x).
\]
A derivada é em \(t=0\) e o sinal de menos mede a perda. Para \(e^{-sK}\) a segunda derivada em zero seria a média de \(k^2\). A parametrização polinomial dá a média de \(k(k-1)\).

[REAL · Lean local] `TGLExt.omega_of_one` dá \(\omega_P(I)=1\) para cada perfil admitido, pela normalização do vetor \(\Omega\). `TGLExt.omegaState_pi` permite ler a matriz local no estado da torre. O nível \(m\) tem \(m+1\) letras. Para qualquer bijeção \(e\) de seus índices com as palavras, `gradient_is_omega` prova
\[
-F'(0)=\omega_{1/2}\big(\pi_{1/2}(\operatorname{diag}(k\circ e))\big)
\]
com o lado esquerdo incluído em \(\mathbb C\). O perfil equilibrado é a escolha que dá o traço normalizado. A normalização de \(\Omega\) por si só não exige esse perfil. Em outro perfil \(P\), lê-se a média ponderada. A ponte com a torre pressupõe \(n\ge1\). As provas do cubo finito incluem \(n=0\).

[DERIVED] Para cada perfil, defina \(F_P(t)=\sum_x p_P(x)(1-t)^{k(x)}\), com \(p_P(x)\) o peso da palavra. Pela derivação da soma finita, \(-F'_P(0)=\omega_P(\pi_P(K_e))\). Já \(F_P(1)=\omega_P(\pi_P(\mathbf1_{K_e=0}))\) lê o peso das palavras livres, usando \(0^0=1\) no polinômio. Essa distinção separa a normalização, a carga e a existência.

## 2. O que significa “absoluto” nesta prova

[ONTO] A interpretação de absoluto como invariância da leitura sob todos os perfis-produto estritamente positivos é uma escolha explícita de formalização. Ela permite perguntar se uma igualdade numérica se mantém quando se muda o referencial de leitura.

[REAL · Lean local] `absolute_reading` vale para toda diagonal real em nível finito. `every_reading` a especializa à CNF e liga o resultado ao operador de `TraducaoTuring`.
\[
\left(\forall P,\ \omega_P(\pi_P(K_e))=\omega_P(I)\right)
\quad\Longleftrightarrow\quad \forall x,\ k(x)=1
\quad\Longleftrightarrow\quad \operatorname{opDaInstancia}(k)=I.
\]
Fixe a leitura das outras letras. Se \(a,b\) são as médias nas duas faces da última, a leitura é \(ta+(1-t)b\). Em \(t=1/3\) e \(t=2/3\), a igualdade a um dá \(a+2b=3\) e \(2a+b=3\). Logo \(a=b=1\). A indução retira uma letra de cada vez. A bijeção \(e\) permanece a mesma para todos os perfis. Nenhuma das duas probabilidades é um parâmetro da teoria física. A prova usa a família de perfis como separadora de diagonais reais. Não se conclui separação de operadores gerais com entradas fora da diagonal.

## 3. Um teste da identidade sem percorrer os perfis

[REAL · Lean local] `mean_square` e `absolute_test` dão, para qualquer peso,
\[
D=1+F'(0)+F''(0)=\frac1N\sum_x(k(x)-1)^2,\qquad
D=0\ \Longleftrightarrow\ K=I.
\]

[DERIVED] Como os \(Q_i\) são projetores diagonais, \(K^2-K=2\sum_{i<j}Q_iQ_j\). Cada par compatível fixa os bits que violam as duas cláusulas. Se são \(d\) letras distintas, sua massa é \(2^{-d}\). Se algum bit é exigido nos dois valores, a massa é zero. Assim,
\[
D=1-W+2\sum_{i<j}\frac{\operatorname{Tr}(Q_i Q_j)}{N}.
\]
O fator dois conta as duas ordens de cada par distinto. Não há hipótese física adicional nessa contagem. O cálculo requer \(m\) leituras de cláusulas e \(\binom m2\) leituras de pares para \(m\) ocorrências. Usando máscara e valor por bloco e o denominador \(2^n\), o numerador tem tamanho \(O(n+\log(m+1))\) bits. Basta considerar as letras que aparecem na fórmula, pois as demais cancelam na média. Este é um teste polinomial da identidade diagonal para qualquer CNF.

[REAL · Lean local] **No limiar \(W=1\)**, \(D=F''(0)\). Sem palavra livre, \(k(x)\ge1\) sempre. Média um força \(k(x)=1\) sempre. Por isso,
\[
\begin{aligned}
F''(0)=0 &\Longleftrightarrow K=I\Longleftrightarrow \neg\mathrm{SAT},\\
F''(0)>0 &\Longleftrightarrow \exists i<j,\ Q_iQ_j\ne0\Longleftrightarrow \mathrm{SAT}.
\end{aligned}
\]
A etapa anterior já provou em `Exclusion418.read_overlap` que o traço do produto é a cardinalidade da interseção. A prova de `curvature_pair` usa a não disjunção dos conjuntos proibidos. `curvature_witness` liga a curvatura positiva ao percurso construtivo da etapa anterior. Descontar de uma cláusula a parte já proibida pela outra conserva a união e reduz a soma dos pesos abaixo da capacidade. A escolha sucessiva das faces produz uma palavra admissível. O teste aritmético de pares e sua cota de custo são derivações separadas da prova de existência do percurso.

### Controles calculados com aritmética exata

[REAL · Python] Em 29744 entradas pequenas, 3525 tinham W=1. A curvatura separou todas as 105 partições exatas dos 3420 casos com Nome. Em cada caso positivo, um par compatível permitiu exibir também um perfil de média superior a um. É uma testemunha de que a leitura depende do perfil. O sinal de existência de Nome nessa classe é a curvatura positiva.

| Exemplo | W | F″(0) | P(0)=2/3 em cada letra, carga média | Palavras livres |
|---|---|---|---|---|
| Partição | 1 | 0 | 1 | nenhuma |
| Uma cláusula trocada | 1 | 1/4 | 34/27 | 1110, 1111 |

Nos dois exemplos há quatro letras. A partição tem todas as oito cláusulas de três literais com todos os sinais nas três primeiras letras. No segundo exemplo a última cláusula, de três sinais negativos, é trocada pela cláusula positiva nas letras 1, 2 e 4. As palavras 0000, 0010 sofrem dois bloqueios cada. A quarta letra é livre na primeira fórmula. Os perfis enviesados aqui seguem a identificação natural dos bits.

**[REAL] Fora do limiar os dois escalares podem coincidir com respostas contrárias.** Para três bits, imponha as três igualdades dois a dois, ou as três diferenças dois a dois. Cada vínculo é expresso por duas cláusulas de dois literais. A igualdade admite 000, 111. A diferença não admite nenhuma palavra. Em ambas, W=3/2, F″(0)=3/2 e D=1. A terceira derivada vale 0 e -3/2, respectivamente. O exemplo separa o alcance dos dois escalares do de outros dados da fórmula.

## 4. Como o Nome se traduz em uma leitura de ω para qualquer peso

[REAL · Lean local] `name_iff_below` prova para a codificação fixa \(e\) e pelo menos uma letra
\[
\mathrm{SAT}(\varphi)\quad\Longleftrightarrow\quad
\exists P,\ \Re\,\omega_P(\pi_P(K_e)) < \Re\,\omega_P(I)=1 .
\]
Se toda carga é pelo menos um, toda média ponderada também o é. Se há uma carga menor que um, uma leitura estritamente positiva pode concentrar peso suficiente nessa palavra. A prova por indução não requer colocar probabilidade zero em nenhuma face.

[DERIVED · grade racional] Para o cálculo direto das cláusulas toma-se a identificação natural das letras com os sítios. Descarte tautologias, retire repetições internas e sejam \(m\) as ocorrências restantes. Para cada palavra \(y\), escolha as letras independentemente, com probabilidade \(1-\varepsilon\) de coincidir com \(y_i\) e \(\varepsilon=1/[2(n+m+1)]\) de contrariá-la. O valor \(W_y\) é a soma, sobre cláusulas, dos produtos das probabilidades que falsificam seus literais.
- Se \(y\) satisfaz a CNF, cada bloqueio exige ao menos uma contrariedade. Logo \(W_y\le m\varepsilon<1/2\).
- Se \(y\) viola uma cláusula, a própria palavra já pesa \((1-\varepsilon)^n\ge1-n\varepsilon>1/2\). Logo \(W_y>1/2\).

[DERIVED] Um perfil racional dado com média abaixo de um permite construir um Nome sem busca exaustiva. Condicione cada letra em uma das faces cuja média não excede a anterior. Uma existe pela média ponderada. Fixadas todas as letras, a carga é um inteiro menor que um e portanto zero. As leituras condicionais usam os mesmos produtos, com bits fixados. Isso não fornece a escolha inicial de um perfil favorável.

[OPEN] A grade racional tem um centro por palavra. Testar um centro e decidir se algum centro favorável existe são problemas distintos. Continua faltando selecionar um perfil ou certificar que nenhum serve em tempo polinomial para toda CNF, com a cota da máquina TM2. O resultado desta etapa não estabelece P=NP.

## 5. Evidência e reprodução

[REAL] 35 teoremas novos nos cinco módulos Unit, Tower, Absolute, OmegaBridge e Focus. Lean (version 4.31.0, x86_64-w64-windows-gnu, commit 68218e876d2a38b1985b8590fff244a83c321783, Release). As cinco compilações finais terminaram com código zero e sem avisos. A auditoria de #print axioms aceitou apenas Classical.choice, Quot.sound, propext, sem sorryAx. Seis dependências locais de etapas anteriores foram verificadas por hash e reaproveitadas. Seis fontes de referência TGLExt foram comparadas byte a byte com a base de compilação k417. O recibo guarda os hashes dos fontes e dos objetos compilados. A versão alvo é uma candidata v418.

[REAL] Os dois programas de controle foram repetidos e seus resultados integrais coincidiram. Foram verificadas 285556 combinações de fórmula e centro nos mesmos 29744 controles, com 60305 leituras abaixo de meio. O teste inclui cláusulas vazias, repetições, tautologias, enumerações pequenas e instâncias pseudoaleatórias de semente 418. As entradas podem incluir repetições e permutações. A enumeração foi usada para conferir os controles. Não fornece uma cota de busca.

[DERIVED] Revisão matemática independente do argumento de separação, do limiar e da grade racional, sem segunda compilação pelo revisor. A formalização da cota de tempo continua pendente.

Para reproduzir os controles use `python moments.py` e `python bias_grid.py` na pasta entregue. Para recompilar os onze módulos, use `lake env python <caminho>/REPRODUZIR.py` no ambiente do kernel TGLExt com as dependências já compiladas e a mesma versão do Lean. O roteiro em lote foi preparado, sem nova execução integral dos onze módulos. O arquivo audit.py é o auditor local da entrega e usa as pastas de bancada desta máquina. Os arquivos RECIBO.json, MOMENTOS_R2.json e GRADE.json guardam as medições.

[REAL] Arquivos locais de bancada. Nenhuma alteração no kernel canônico, selo, gate ou PR. O operador do custo é o de `TraducaoTuring`. A ligação com a identidade do Nome permanece uma interpretação do autor no alcance indicado acima.
