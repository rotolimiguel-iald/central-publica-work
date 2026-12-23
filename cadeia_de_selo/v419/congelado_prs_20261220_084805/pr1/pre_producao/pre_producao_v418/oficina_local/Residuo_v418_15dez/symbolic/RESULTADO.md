# Existência por eliminação simbólica de cláusulas

**[REAL · Python]** [symbolic.py](symbolic.py) usa dois conjuntos de índices por cláusula, representados por máscaras de bits para os sinais positivo e negativo. Não cria tabelas das atribuições de fronteira. Normaliza as letras, remove tautologias, funde duplicatas e elimina uma cláusula D se outra C está contida nela. Essa inclusão é testada nos dois sinais. Uma linha vazia refuta a entrada. Uma fórmula sem linhas admite modelo.

## Por que a existência se conserva

**[DERIVED]** Escreva o estado como U ∧ ∧ᵢ(x ∨ Aᵢ) ∧ ∧ⱼ(¬x ∨ Bⱼ), com U independente de x e as caudas livres de x. Depois de quantificar x existencialmente, resta exatamente

> U ∧ ∧ᵢⱼ(Aᵢ ∨ Bⱼ).

De fato, a leitura dos pares só falha quando alguma cauda Aᵢ e alguma Bⱼ são simultaneamente falsas. Nesse caso os dois sinais do pivô seriam impostos. Se todos os pares passam, escolha x verdadeiro se uma cauda positiva falhar, e falso nos demais casos. Pode-se sempre escolher verdadeiro na ausência de caudas negativas. Guardar as caudas positivas necessárias basta para reconstituir uma testemunha em ordem inversa. O leitor confere essa testemunha em todas as cláusulas originais.

## Custos e escolha do pivô

**[DERIVED]** Dados p e q, as contagens de ocorrências dos dois sinais, a rotina minimiza o produto pq. Desempata por menor volume bruto de literais nos pares, depois por maior total de linhas tocadas e por menor identificador. Os custos de todos os candidatos vêm de uma varredura das linhas em cada etapa, sem produzir os pares de cada candidato. A ordem descendente paga a mesma auditoria para comparação.

Para u linhas intocadas, o volume bruto é u + pq. Os pares são gerados um por vez. Depois de eliminar repetições e tautologias, há D linhas distintas. As comparações de inclusão usam apenas comprimentos menores e são limitadas por D². Os picos de cada coluna são máximos independentes sobre as etapas. A coluna bruta é volume lógico, sem guardar todas essas linhas simultaneamente. A entrada inicial está separada no recibo. As caudas retidas para reconstrução são contadas à parte.

Se B limita o pico de linhas normalizadas entre etapas, incluindo a entrada normalizada, há até nB² pares ao longo de n pivôs. Mesmo as comparações brutas antes da redução por inclusão admitem a cota n(B+B²)². As máscaras têm tamanho O(n) bits. As buscas, comparações, cópias e testes de máscaras acrescentam custos polinomiais em n e B, além da leitura inicial. Para largura de eliminação W, cada etapa introduz no máximo 3^W cláusulas distintas não tautológicas na vizinhança do pivô. Assim B ≤ m + n·3^W, com m cláusulas iniciais. Essa cota é suficiente para W logarítmica, embora possa ser muito folgada. São contagens de operações e derivações em texto. Não foram medidos passos de máquina.

## Resultados

**[REAL]** [check.py](check.py) verifica as duas ordens em 1.002 fórmulas, com 464 SAT e 538 UNSAT. A enumeração completa conferiu 15.858 palavras de entrada e 46.128 fibras de projeção em 2.778 etapas, inclusive índices esparsos, cláusulas vazias, tautologias e duplicatas. Fontes anteriores e núcleos estão vinculados em [inputs.json](inputs.json). Os testes de perfil são adicionais.

| Instância | Entrada em linhas | Literais lidos na escolha | Pares totais | Pico bruto | Pico distinto | Pico após inclusão |
|---|---:|---:|---:|---:|---:|---:|
| Three, n=128 mais o marcador, SAT | 16.256 | 96.774 | 16.129 | 32.131 | 16.002 | 16.002 |
| Cadeia invertida de 14 elos, econômica, SAT | 30 | 744 | 0 | 29 | 29 | 29 |
| Mesma cadeia, descendente | 30 | 803.462 | 49.150 | 16.385 | 16.385 | 16.385 |
| Triplas sem letra pura, 18 variáveis, UNSAT | 44 | 1.365 | 84 | 43 | 43 | 42 |
| Cinco letras por linha, 18 variáveis, UNSAT | 69 | 3.996 | 1.019 | 298 | 68 | 67 |
| Triplas distintas de grafo completo, 18 variáveis, UNSAT | 146 | 3.838 | 633 | 194 | 148 | 148 |

**[DERIVED]** Na família de `Three.lean`, cada arco de i para j traz ¬xᵢ, xⱼ e um marcador positivo se i=0, negativo caso contrário. Para n≥3, a escolha econômica toma x₀ primeiro. Todos os (n−1)² pares contêm os dois sinais do marcador e saem como tautologias. Nas (n−1)(n−2) linhas restantes o marcador é puro e elimina tudo na segunda etapa. O custo de tabelas explícitas sobre a clique não se transfere a esta representação.

**[DERIVED]** Na cadeia renumerada j ↦ 3n−j, cada lateral aparece apenas positivamente. Enquanto existirem elos há uma letra pura. A ordem econômica produz zero pares, mas continua pagando as varreduras. A ordem descendente elimina os postos de ligação primeiro. Cada passo duplica os prefixos, conservando uma escolha lateral por elo. As cláusulas diferentes não se incluem mutuamente. Ao final a unidade negativa fecha mais 2^n pares. O total é 3·2^n−2, embora a fórmula seja SAT.

**[OPEN]** Na grade de paridade ímpar, o próprio critério econômico processou 13, 281, 3.401 e 108.825 pares para lados 2, 3, 4 e 5. No último caso as 128 linhas de entrada produziram pico bruto de 16.704 e pico reduzido de 672. É uma medição de crescimento, sem conclusão assintótica. A ordem adversa na cadeia limita aquela política. A cota universal de B para a escolha econômica segue em aberto nesta bancada.

Reprodução do [recibo](check.json) com `python -B check.py`, asserções habilitadas e biblioteca padrão. A enumeração de controle ocorre apenas nos testes pequenos, fora do decisor medido.
