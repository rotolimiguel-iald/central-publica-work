# A cadeia de escolhas com o pivô máximo em ambos os pais

**[REAL · Lean local]** [Chain.lean](Chain.lean) importa [ReadDeadline](../head/ReadDeadline.lean), da [nova revisão do PR](../head/sources.json). Os dois pais de cada resolvente precisam conter o pivô em sinais opostos e não podem conter letras de índice superior ao pivô. O exemplo antigo das unitárias positivas não satisfaz essas condições para gerar linhas novas.

Com n ≥ 1 pares, a entrada é uma 3-CNF com unidades x₀ e ¬xₙ e, para 0 ≤ i < n,

    ¬xᵢ ∨ aᵢ ∨ xᵢ₊₁
    ¬xᵢ ∨ bᵢ ∨ xᵢ₊₁

**[DERIVED]** São 3n+1 variáveis, 2n+2 cláusulas e 6n+2 ocorrências. Na ordem anterior os x ocupam 0,...,n, seguidos de a₀,b₀,... . Cada tripla tem como letra máxima uma letra pura do par. As duas unidades estão em variáveis distintas, logo a regra do PR novo não gera resolventes. Aplicamos a todos os índices, sem exceção e sem alterar a ordem interna dos literais, a permutação j ↦ 3n−j. A entrada passa a ter xᵢ de índice 3n−i, aᵢ de índice 3n−(n+1+2i) e bᵢ de índice 3n−(n+2+2i). O comprimento unário muda de 6n²+10n+6 para **12n²+12n+6**. Cada ocorrência custa o índice mais um e a soma dos custos de uma ocorrência antes e depois é 3n+2.

## O que o Lean prova

Para cada i escolha yᵢ entre aᵢ e bᵢ. O lema `path` obtém xₜ ∨ y₀ ∨ ... ∨ yₜ₋₁ na rodada t para 0 ≤ t ≤ n. `path_max` e `edge_max` provam que o pivô xₜ é máximo nessa linha e na tripla seguinte. O último passo usa ¬xₙ e deixa apenas as letras positivas escolhidas. `resolve_at` e `final_row` usam o operador concreto `sucK` com a largura 2(3n+1) do PR.

A testemunha de `cut_model` para k < n dá valor verdadeiro apenas a x₀,...,xₖ, aₖ e bₖ. Ela satisfaz a fórmula e torna verdadeira apenas a letra escolhida do par k na cláusula final. Se essa letra for retirada, ainda que se retirem outras, a testemunha falsifica a linha encurtada. `prime_minimal` prova que qualquer subcláusula que continue sendo consequência da entrada tem exatamente o mesmo suporte. `all_positive` exclui tautologias.

`actual_round` prova pelo menos 2^n linhas distintas na rodada n+1, depois de remover cópias de cláusulas. `exponential` constrói uma injeção do cubo booleano de dimensão n em implicados mínimos positivos de qualquer lista que cubra cada cláusula dessa rodada por uma subcláusula implicada pela entrada. A cota resiste à subsunção.

**[REAL · Lean Std]** [ChainCore.lean](ChainCore.lean) verifica a mesma injeção independentemente usando somente Std. O [gerador](standalone.py) lê os módulos do PR por hash e conserva a regra de pivô máximo com deduplicação explícita de última ocorrência. A prova usa as larguras dos pais. É um controle sobreposto, sem somar duas vezes os teoremas.

## Contagens adicionais

**[DERIVED]** Em cada comprimento i entre 1 e n há 2^i caminhos com xᵢ. Os únicos pivôs possíveis são os x. O pai negativo de xᵢ é sempre uma tripla original ou a unidade final. Um caminho gera exatamente duas continuações, salvo em xₙ, onde há uma única continuação por escolha. Assim, na rodada n+1, há 2n+2 linhas de entrada, 2^(n+1)−2 linhas intermediárias e 2^n finais. O total é **3·2^n+2n** suportes distintos.

Para a lista com repetições, o número de cópias de cada caminho de comprimento i na rodada t é C(t,i). Cada cópia anterior permanece e cada cópia do caminho pai acrescenta uma linha. Cada pai negativo original ocorre uma vez. A unidade x₀ também permanece em uma cópia. Na rodada n+1, a soma da multiplicidade das entradas, das linhas intermediárias e das finais vale **3^(n+1)−2^n+2n+1**. As duas fórmulas exatas são derivações em texto. A prova Lean estabelece a cota inferior.

**[REAL · Python]** [check.py](check.py) usa um contador inteiro por tupla ordenada e aplica os produtos de multiplicidades sem expandir a lista. [check.json](check.json) registra dez tamanhos de n=1 até n=14, com enumeração exaustiva das atribuições para n≤5. A ordem anterior ficou fixa para o novo operador. Na ordem inversa os controles incluem a verificação das duas contagens acima.

| n | Símbolos | Cláusulas de entrada | Distintas na rodada n+1 | Com repetições | Escolhas mínimas | Deleções verificadas |
|---:|---:|---:|---:|---:|---:|---:|
| 12 | 1.878 | 26 | 12.312 | 1.590.252 | 4.096 | 49.152 |
| 14 | 2.526 | 30 | 49.180 | 14.332.552 | 16.384 | 229.376 |

**[OPEN]** A cota 2^n excede qualquer polinômio no comprimento dessa entrada. Limita a escrita explícita dos implicados sob a ordem inversa. A família admite solução imediata ao fixar todas as letras puras em verdadeiro, x₀ em verdadeiro e xₙ em falso. Não há aqui limite inferior para SAT geral, para outra ordem ou para algoritmos que descartam variáveis e preservam apenas existência.

## Reprodução

Use o ambiente local da bancada com o módulo `ReadDeadline.olean` da pasta `../head`. O [recibo](verification.json) identifica as versões e logs finais.

```text
python -B build.py Chain
python -B standalone.py
python -B build.py ChainCore
python -B check.py
```
