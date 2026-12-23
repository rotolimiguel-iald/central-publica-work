# Pivô máximo, custo por rodada e janela

**[REAL · Lean local]** [Multiplicity.lean](Multiplicity.lean) importa o agregado [ReadDeadline](../head/ReadDeadline.lean) deste recorte do PR. As definições usam pivôs opostos cujo índice é máximo em ambas as linhas. As provas não modificam as definições do PR.

## A lista e o conjunto de linhas

Sejam x e y as letras de índices 0 e 1. A entrada (y ∨ ¬x) ∧ (¬y ∨ x) não contém tautologias nem repetições. É satisfazível pela leitura 00. O pivô máximo y produz a tautologia ordenada S = [¬x,x]. O pivô x é máximo em S e resolver S consigo mesma devolve S. Com m cópias de S, a próxima rodada preserva essas m e cria pelo menos m².

**[REAL · Lean local]** `first_stable` prova estabilização por pertinência já na rodada 1. Pelo lema do PR, as próximas rodadas não introduzem nenhuma linha distinta. Entretanto, `support_and_list` limita o conjunto a três linhas distintas e prova comprimento bruto ≥ 2^(2^t) na rodada t+2. Em `at_deadline`, o prazo da entrada é 28 e o comprimento bruto nessa rodada é ≥ 2^(2^26). Uma implementação que detecta a parada pelo conjunto pode parar muito antes. O exemplo separa as duas contagens e não constitui um limite inferior de tempo para todo leitor de SAT.

[Contagem independente](counts.json) com [programa de controle](counts.py). Cada linha ordenada recebe uma multiplicidade. Para cada pivô máximo, a quantidade de resolventes gerados pelo par de pais é o produto das multiplicidades. A última ocorrência de cada literal sobrevive.

| Rodada | Distintas | Comprimento bruto |
|---:|---:|---:|
| 0 | 2 | 2 |
| 1 | 3 | 3 |
| 2 | 3 | 5 |
| 3 | 3 | 15 |
| 4 | 3 | 185 |
| 5 | 3 | 33.675 |
| 6 | 3 | 1.133.904.605 |

## Uma cota mais estreita para janela

**[REAL · Lean local]** `uniqueRun` elimina linhas repetidas inicialmente e entre rodadas. Mantém a ordem interna dos literais. `same_rows` preserva a pertinência de toda cláusula para toda largura e fórmula. `unique_binary` transfere a resposta do PR para entradas de até dois literais por cláusula. Para largura k, n letras e m cláusulas de entrada, a cota de linhas gerais é m+(2n+1)^k.

Agora suponha que cada par de índices de uma cláusula difira em menos de w, como em `janelaC`. O próprio PR conserva essa propriedade. Em uma resolução de pivô máximo i, todo índice j restante obedece a j ≤ i e i < j+w. Há no máximo w índices possíveis, com dois sinais por índice. A eliminação de duplicatas dentro do resolvente permite limitar sua largura a **2w**. Cláusulas iniciais com repetições podem ser mais compridas e recebem uma reserva separada.

Para cada um dos n pivôs, o catálogo de linhas de até 2w posições sobre 2w literais tem no máximo (2w+1)^(2w) entradas. A união dos catálogos junto às linhas iniciais dá a cota

> Q = m + n(2w+1)^(2w).

- `tight_width` prova que k=2w conserva todo resolvente produzido.
- `window_round` prova no máximo Q linhas retidas e nQ² candidatos por rodada, antes do filtro de largura.
- `early_stability` estabelece parada por pertinência em até Q+1 rodadas.
- `window_decision` prova que a vazia pertence à versão deduplicada em Q+1 se, e somente se, a fórmula é insatisfazível. Valem as hipóteses de janela e índices abaixo de n.

**[DERIVED]** A quantidade total de candidatos em Q+1 rodadas é limitada por (Q+1)nQ². A cota é polinomial para w fixo e também quando w varia com n de modo que 2w log(2w+1) = O(log(n+1)). A escolha da ordem de variáveis não está incluída nessa contagem.

**[OPEN]** O custo contabilizado é de linhas, candidatos e rodadas, sem medição de transições TM2, custos internos de cada operação nem prova de cota polinomial para toda CNF. Uma largura w sem restrição pode tornar Q superpolinomial.

## Reprodução

Na instalação local, com `head/ReadDeadline.olean` compilado, execute `python -B build.py Multiplicity`. O comando `python -B counts.py` reproduz os controles. O [recibo](dependencies.json) identifica as fontes e os logs finais.
