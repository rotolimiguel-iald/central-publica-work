# Paridades locais na grade quadrada

**[DERIVED]** Em qualquer ordem de contração deste experimento, uma grade de lado r ≥ 2 produz um fator com pelo menos r arestas de fronteira. A expansão exata desse fator isolado em CNF, apenas nas variáveis da fronteira, exige pelo menos 2^(r−1) cláusulas. A máscara de paridade cresce com o número de arestas da grade. O resultado depende da representação usada e do procedimento que conserva os fatores locais.

## O que foi contado

Há V = r² vértices, E = 2r(r−1) arestas e um bit por aresta. Cada vértice impõe que o XOR das incidentes seja a carga daquele vértice. Para cada padrão de paridade errada, uma cláusula proíbe exatamente esse padrão. O grau é no máximo quatro, com até oito cláusulas por vértice.

O fator de uma componente conexa C é a paridade sobre as arestas com exatamente uma ponta em C. Sua carga é o XOR das cargas em C. Para cada palavra de fronteira aceita, há 2^f atribuições às arestas internas, onde f = |E(C)| − |C| + 1. Uma folha tem f=0.

Ao contrair componentes A e B com k ≥ 1 arestas comuns, o XOR das duas equações cancela as k variáveis compartilhadas. Fixada uma palavra aceita na nova fronteira, k−1 bits comuns são livres e a primeira equação determina o último. A segunda fica satisfeita pela equação fundida. Portanto o novo expoente é f_A+f_B+k−1. As arestas internas esquecidas são contabilizadas nessa fusão e ignoradas quando reaparecem na ordem. A rotina visita toda a ordem mesmo se a carga total for ímpar. Nenhuma equação inicial sai por redundância global.

Na raiz, a máscara é vazia. Carga zero dá 2^((r−1)²) soluções e carga um dá zero. Para SAT, as arestas aceitas formam uma árvore. Fixamos as demais em zero, resolvemos a árvore das folhas até a raiz e verificamos a testemunha na CNF original.

## Fronteira em qualquer ordem

A primeira componente com pelo menos V/3 vértices surge pela união de duas componentes menores que V/3. Assim seu tamanho fica abaixo de 2V/3. Se h linhas e c colunas contêm vértices das duas cores, cada uma contribui uma aresta de fronteira diferente. Logo a largura w satisfaz w ≥ h+c.

Se h=r ou c=r, já temos w ≥ r. Caso contrário, existem linha e coluna monocromáticas. Por interseção, todas as linhas e colunas monocromáticas têm a mesma cor. A outra cor ocupa pelo menos V/3 células dentro das h linhas e c colunas mistas. Segue hc ≥ r²/3 e h+c ≥ 2r/√3 > r.

Para w ≥ 1, uma cláusula válida para paridade e não tautológica deve mencionar todas as w variáveis. Se omitisse alguma, qualquer padrão que a violasse teria extensão de paridade correta, contradição. Cada cláusula elimina no máximo uma palavra, e há 2^(w−1) palavras proibidas. A expansão canônica atinge essa cota. Na fronteira vazia, a constante verdadeira requer zero cláusulas e a falsa uma cláusula vazia.

## Medições

**[REAL]** O recibo registra 49 pares de ensaios, cobrindo sete lados entre 2 e 64 e sete ordens por lado. Cada par tem uma carga total par e outra ímpar. Os picos e somas de larguras coincidem. A soma das cláusulas implícitas cresce em uma unidade na instância ímpar pela cláusula vazia final.

Em r=64, há 31.752 cláusulas iniciais, 8.064 arestas visitadas, 4.095 fusões e 3.969 arestas esquecidas. Para uma equação em formato fixo, bastam 8.064 bits de máscara e um de carga. Isso exclui o expoente da multiplicidade, os identificadores das componentes, a instrumentação e o custo do interpretador.

| Ordem | Pico w | Soma das larguras | Cláusulas no maior fator isolado |
|---|---:|---:|---:|
| Varredura | 65 | 276.377 | 2^64 |
| Horizontais primeiro | 128 | 286.018 | 2^127 |
| Serpentina | 65 | 278.206 | 2^64 |
| Pente | 4.001 | 8.119.005 | 2^4000 |
| Permutação 418 | 1.078 | 286.327 | 2^1077 |
| Permutação 1412 | 1.116 | 325.151 | 2^1115 |
| Permutação 2026 | 1.309 | 380.931 | 2^1308 |

Os volumes somam cada fator uma vez, incluindo folhas e raiz. O JSON distingue soma de larguras, células de tabela, cláusulas implícitas, literais implícitos e pico de cláusulas vivas após substituição dos dois filhos. Só as CNFs dos vértices foram construídas. A expansão dos fatores fundidos foi calculada por fórmula.

**[REAL]** A verificação independente nas grades de lado até 3 confrontou 450 projeções distintas com 200.962 atribuições incidentes e 4.872 palavras de fronteira, em 428 contrações pequenas, incluindo todas as ordens e cargas da grade de lado 2. Para r=2,3,4, a enumeração dos 52.192 subconjuntos equilibrados, inclusive desconexos, encontrou larguras mínimas 2,3,4.

**[OPEN]** A prova não estabelece ordem ótima de contração, limite inferior para SAT geral ou custo de uma decisão que detectasse a paridade ímpar no início. Permitir variáveis auxiliares, manter equações de paridade ou explorar a redundância global muda o problema de representação.

Reprodução local com Python 3.10 ou superior, executando `python -B check.py` nesta pasta. O recibo `check.json` guarda os hashes dos dois programas, as ordens por semente e hash, as testemunhas SAT e os certificados de corte.
