# Caminhos de resolução com pivôs opostos

**[REAL · Lean local]** [Chain.lean](Chain.lean) importa [ReadDeadline.lean](ReadDeadline.lean), cópia por bytes da consolidação dos seis módulos do PR em [pr](../pr/PR.json). A construção usa a definição concreta de `resolventes` com os dois sinais do pivô. Para n ≥ 1, ela produz uma 3-CNF satisfazível, isto é, uma CNF cujas cláusulas têm no máximo três literais. A fórmula contém x₀, ¬xₙ e, para 0 ≤ i < n,

    ¬xᵢ ∨ aᵢ ∨ xᵢ₊₁
    ¬xᵢ ∨ bᵢ ∨ xᵢ₊₁

Os índices Lean são 0 a n para os x, seguidos de a₀,b₀,a₁,b₁,... O teste Python soma uma unidade a cada índice para representar o sinal em um inteiro. Há 3n+1 letras, 2n+2 cláusulas e 6n+2 ocorrências. **[DERIVED]** O tamanho na fita unária é 6n²+10n+6 símbolos, somando 2, uma unidade por cláusula e o índice de base um de cada ocorrência.

## O que a prova estabelece

**[REAL · Lean local]** A cada i escolha yᵢ entre aᵢ e bᵢ. Depois de t passos o caminho iniciado em x₀ alcança xₜ ∨ y₀ ∨ ... ∨ yₜ₋₁. O último pivô usa ¬xₙ e deixa apenas as n letras positivas escolhidas. Os lemas `resolve_at`, `path` e `final_row` colocam essa cláusula na rodada n+1 de `sucK` com largura 2(3n+1), usando a garantia `a_largura_dois_n_nao_corta` do PR. Os pais contêm sinais opostos do pivô em cada aplicação da regra.

**[REAL · Lean local]** A testemunha de `cut_model` para a posição k dá valor verdadeiro apenas a x₀,...,xₖ e ao par aₖ,bₖ. Essa atribuição satisfaz a fórmula, mas na cláusula do caminho só a letra escolhida do par k é verdadeira. Se ela for retirada, ainda que se retirem outras, sobra uma cláusula falsa nessa testemunha. O lema `prime_minimal` prova que qualquer subcláusula que continue sendo consequência tem exatamente o mesmo suporte. O lema `all_positive` exclui tautologias.

**[REAL · Lean local]** `actual_round` prova que a rodada n+1 tem pelo menos 2^n cláusulas distintas depois de remover cópias de linhas. `exponential` prova mais. Considere qualquer lista que, para cada cláusula dessa rodada, contém uma subcláusula implicada pela entrada. Uma injeção associa a cada uma das 2^n escolhas uma cláusula mínima positiva distinta da lista. É uma cota para representações explícitas que cobrem essa rodada por subsunção.

## Versão portátil

**[REAL · Lean Std]** [ChainCore.lean](ChainCore.lean) é uma segunda compilação do mesmo argumento. O gerador [standalone.py](standalone.py) confere os hashes do PR, reutiliza a regra e os lemas relevantes com uma deduplicação explícita que retém a última cópia, e adapta o argumento de largura ao comprimento dos próprios pais. `actual_family` constrói a injeção do cubo booleano. É uma prova de controle, sem somar duas vezes o conteúdo da versão completa.

## Conferência independente

**[REAL · Python]** [check.py](check.py) usa multiplicidades inteiras por tupla ordenada, conservando a ordem interna e a última cópia de cada literal. Cada pivô é aplicado apenas a pais de sinais opostos. Os produtos das multiplicidades contam a lista sem expandi-la. [check.json](check.json) registra nove tamanhos entre n=1 e n=12, com tabelas-verdade completas para n≤5. Com n=12 a entrada tem 26 linhas e 990 símbolos. A rodada 13 contém 36.834 cláusulas ordenadas distintas, entre elas 4.096 cláusulas de escolha. As 49.152 deleções individuais falharam sob suas testemunhas. A contagem bruta da rodada 13 foi 127.076.511.207.336.938 linhas com repetições. O conjunto de linhas já parara de crescer após a rodada 4 nesse exemplo.

**[OPEN]** As letras aᵢ e bᵢ são puras. Atribuir-lhes valor verdadeiro elimina as triplas. A decisão desta família é fácil. A cota 2^n excede qualquer polinômio no tamanho da fita, mas limita somente a escrita explícita da família de implicados. O resultado não exige que um decisor SAT percorra essas rodadas nem exclui eliminação de letras, representação fatorada ou outra regra.

## Reprodução

Na instalação Lean da bancada, execute nesta pasta, sem desabilitar as asserções de Python,

```text
python -B build.py ReadDeadline
python -B build.py Chain
python -B standalone.py
python -B build.py ChainCore
python -B check.py
```

O [recibo](verification.json) identifica os arquivos e os logs usados. A contagem de teoremas locais de `Chain` não inclui os teoremas importados do PR.
