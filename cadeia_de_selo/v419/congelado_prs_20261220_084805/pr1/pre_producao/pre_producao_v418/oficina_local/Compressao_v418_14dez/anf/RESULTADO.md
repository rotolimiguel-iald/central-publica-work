# Compressão por consequências booleanas de grau 3

**[REAL]** A rotina local decidiu os 36 ensaios da família de estresse, inclusive as variantes com contradição. Nos controles gerais, preservou o conjunto de soluções em 975 comparações exaustivas. Devolveu SAT em 272, UNSAT em 519 e OPEN em 184. Entre os casos abertos, 183 tinham solução e um era insatisfatível. O recibo registra 3.078 modelos conferidos ao todo.

**[OPEN]** A compressão sempre termina em tempo polinomial. A decisão por esse método fica incompleta. Há famílias de 3-CNF com posto afim extraído zero e todas as variáveis ainda visíveis. A rotina principal não enumera o resíduo.

## Regra e alcance

**[DERIVED]** Trabalhamos em GF(2) com x² = x. Cada cláusula vira uma equação que anula o produto dos indicadores de falsidade de seus literais. O fator é 1+x para um literal positivo e x para um negativo. Cláusula vazia gera 1 = 0. Tautologias somem. Em uma cláusula de largura w > 3, cada produto inicial de dois fatores recebe uma variável auxiliar e sua equação de definição até restarem três fatores. Isso acrescenta w−3 variáveis, com extensão única de cada atribuição original. A transformação preserva inclusive a contagem.

As colunas da matriz são os monômios quadrado-livres em ordem crescente de grau. A eliminação usa o maior pivô disponível. Cada pivô novo de grau até dois entra uma vez na fila para multiplicação por todas as variáveis ativas. Uma linha com pivô de grau três jamais se combina com outras linhas de pivôs distintos para resultar em grau inferior se ela for a linha de maior pivô da combinação. Assim as linhas de pivô baixo geram toda a parte de grau até dois do espaço de linhas.

Ao final, esse espaço V contém as equações de entrada e é fechado sob a operação de multiplicar qualquer de suas linhas de grau até dois por uma variável. O fecho aqui usa exatamente essa regra. Não se formam produtos intermediários de grau quatro para depois cancelá-los. Se surgir a linha constante 1, nenhuma atribuição satisfaz a entrada. Caso contrário, resolvemos todas as linhas afins por substituição triangular e as aplicamos nas equações originais. Se todas desaparecem, escolhemos zero para as coordenadas livres, reconstruímos as eliminadas e conferimos a testemunha na fórmula original. Se restarem restrições, devolvemos o sistema reduzido, as expressões de reconstrução e OPEN.

## Por que duas rodadas bastam para esta regra

**[DERIVED]** Para uma linha afim a = y+h em V, com h independente de y, temos aq em V para qualquer q de grau até dois. Basta expandir q em monômios e aplicar o fecho no máximo duas vezes a a. Escreva p = p₀ + yp₁ com p₀ e p₁ independentes de y. Como o grau de p é no máximo três, p₁ tem grau até dois. Substituir y por h altera p por (y+h)p₁, que pertence a V. Cada substituição conserva o grau máximo três.

Logo, cada equação substituída pertence a V e o novo fecho também está contido em V. Uma linha afim não nula que usasse somente coordenadas livres teria pivô livre ou seria a constante 1. Nenhuma dessas opções é possível na base anterior saturada e consistente. A segunda passagem, se necessária, apenas verifica a ausência de progresso. O argumento vale para a fila saturada implementada. Uma eliminação que omitisse produtos das novas linhas de grau baixo teria outro alcance.

## Conta do trabalho

Com d variáveis ativas e M equações, sejam L = 1+d+C(d,2) e W = L+C(d,3). Os valores d e M após introdução das auxiliares são lineares no tamanho da entrada com separadores.

* Cada rodada gera no máximo A = M+dL linhas, pois existem no máximo L pivôs baixos.
* Cada XOR baixa o pivô. A rodada usa no máximo AW XORs de linhas de W bits. O custo dos XORs em representação densa fica em O(AW²) operações de bit. A tabela de pivôs guarda no máximo W linhas.
* Cada produto da fila visita no máximo L termos. A primeira substituição parte de equações com até oito termos cada, e cada monômio expande em até (d+1)³ produtos de termos afins. Nenhum polinômio mantém mais de W termos. Os índices de variáveis são densificados antes de montar máscaras. Mesmo buscas lineares nas tabelas finitas preservariam custo polinomial.

Os contadores separam linhas, XORs, inspeções de pivô, produtos e dimensões. As medidas são algébricas. Não há uma contagem de passos TM2 nem certificação Lean desta rotina. O número de variáveis visíveis no resíduo mede suporte, não a dimensão geométrica do conjunto não linear de soluções.

## Famílias e controles

**[DERIVED]** Na família stress(k), para cada aresta dirigida do ciclo aparecem as equações (1+xᵢ)(1+xⱼ) = 0 e xᵢ(1+xⱼ) = 0. A soma dá 1+xⱼ = 0. Portanto todas as k variáveis valem um. Na versão de três literais com um mesmo z, as duas linhas de cada cláusula têm a forma p(1+z) e pz. A soma recupera p. A variável z permanece livre. A cláusula adicional (¬x₁ ∨ ¬x₂) dá a variante contraditória. No caso k = 32 desdobrado e satisfatível, foram 1.056 cláusulas, 6.018 colunas, 19.536 linhas processadas e 35.408 XORs. Restaram zero equações.

Um teste que exige a multiplicação é (x ∨ y) ∧ (x ∨ z) ∧ (¬y ∨ ¬z). Os três termos quadráticos distintos impedem obter a relação afim só por soma das linhas iniciais. O fecho obtém x = 1 e resta yz = 0. As três soluções reaparecem pelo levantamento.

**[DERIVED/REAL]** Uma 3-CNF com uma cláusula por tripla distinta tem termos cúbicos exclusivos. Toda combinação não vazia tem grau três. A fila começa vazia e o posto afim extraído é zero. Nos dois controles de nove variáveis e 84 triplas, o caso positivo tem 1+9+36 = 46 soluções e o outro teve zero nas 512 atribuições verificadas. Ambos ficam OPEN. Para ampliar a família, conserve as primeiras nove variáveis e acrescente todas as triplas inéditas com sinais positivos. A impossibilidade anterior persiste e a família positiva continua satisfatível. Em ambas, o suporte residual é d para todo d ≥ 9. Isso limita esta regra de compressão e não dá uma cota inferior para outros algoritmos SAT.

## Reprodução

Com Python 3.10 ou superior, execute `python -B check.py` nesta pasta para obter o JSON em saída padrão. Os testes exaustivos vivem somente em `check.py`. O recibo `check.json` inclui os hashes dos dois fontes e as cláusulas dos controles de 9 variáveis. A função `compress(formula)` aceita listas ou tuplas com inteiros literais assinados, indexados a partir de 1. O resultado contém os rótulos externos e os índices internos densos iniciados em 0. Em OPEN, `lift(resultado, palavra_livre)` recebe uma máscara nessas posições internas e valida o resíduo antes de reconstruir o modelo.
