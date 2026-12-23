# O leitor fiel sem silêncio em n rodadas

[REAL] O adaptador `Reader.lean` preserva o corpo de `OLeitorFiel.lean` do PR. Os dois imports apontam para `ReadDeadline` e `Updated` da bancada. A cópia binária do original é `OLeitorFiel.lean.source`. O módulo novo é `BoundedReader.lean`.

## Prazo e largura

[REAL] Se todos os índices de F são menores que n e n ≤ k+1, então

    [] ∈ sucK k n n F  ↔  ¬ satisfazivel F.

Em particular, basta largura k = max(n−1, 0) para os resolventes novos. A lista inicial é preservada integralmente pela definição de `passoK`. O caso n = 0 já se decide na entrada.

[REAL] O lema `dead_prefix` dá a versão local. Fixado u, se r posições ainda livres não admitem extensão e |u| + r = n, após r rodadas há uma cláusula inteiramente falsa em u. Uma folha é uma cláusula da entrada. Na etapa indutiva, cada filho devolve uma cláusula. Se uma delas já é falsa no pai, ela permanece. Caso contrário, os dois filhos contêm sinais opostos do último índice fixado, que é máximo nas duas cláusulas. O resolvente é falso no pai. Depois da deduplicação pode conter só um literal falso por posição do pai, logo tem comprimento no máximo |u| ≤ n−1. Na raiz, a única cláusula assim é a vazia.

[DERIVED] A largura é ótima como limite uniforme dependente apenas de n. Para n ≥ 2, tome todas as 2ⁿ cláusulas com exatamente um literal por índice, incluindo todas as combinações de sinais. Cada atribuição falsifica pelo menos uma delas. Todo primeiro resolvente preserva ao menos um literal de cada um dos n−1 índices restantes. Se k < n−1, nenhum primeiro resolvente entra e a lista fica imóvel sem a vazia. Este argumento de otimalidade é matemático e está fora dos teoremas compilados.

## Proponente e veredito

[REAL] `propose` usa o emissor executável `encodePR` e o decodificador `openZero` da rodada Palavra. Envia ao verificador a palavra decodificada, ou [] na ausência de palavra. Em fórmulas satisfatíveis o teorema `all_pr` garante a palavra válida. O proponente nunca declara a falsidade por conta própria.

[REAL] `complete_reader` usa n = `unary F`, com `bound_index` e o resultado acima. O leitor devolve `verdade` exatamente em SAT e `mentira` exatamente em UNSAT. A saída `naoLido` fica excluída nesses parâmetros. `width_three_still_silent` mantém um controle negativo, pois com k = 3 e n = 6 o tetraedro insatisfatível não revela a vazia em rodada alguma.

[OPEN] Limitar as rodadas não limita a quantidade de operações por rodada. O leitor usa largura crescente, com produtos de cláusulas e repetições em `sucK`. O proponente também constrói projeções explícitas em `traceZero`. A igualdade `encoding_size` em `Link` dá comprimento codificado `unary F + 2`. Falta limitar o custo total de uma máquina uniforme em tempo polinomial. O resultado acima preserva P versus NP em aberto.

## Reprodução

Execute nesta pasta `C:/Python314/python.exe -B -X utf8 build.py Reader`, depois `C:/Python314/python.exe -B -X utf8 build.py BoundedReader`. O recibo `validation.json` registra o blob do PR, os SHA-256, os módulos locais reutilizados e os axiomas. Os logs anteriores foram preservados. A recompilação desta etapa cobre apenas os dois módulos desta pasta.
