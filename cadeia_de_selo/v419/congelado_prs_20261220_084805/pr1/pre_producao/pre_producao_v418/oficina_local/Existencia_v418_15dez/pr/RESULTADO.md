# Prazo, multiplicidade e custo por rodada

**[REAL · Lean local]** Os seis fontes de [PR.json](PR.json) foram conferidos pelos hashes do registro e combinados em [ReadDeadline.lean](ReadDeadline.lean) com os imports externos no início, mantendo a ordem de dependências. Foram auditados 60 teoremas na primeira compilação e os mesmos 60 mais 20 teoremas locais em [AuditPaid.lean](AuditPaid.lean). O segundo agregado inclui o corpo de [Multiplicity.lean](Multiplicity.lean) sem o import local já satisfeito. Os dois totais se sobrepõem. Os logs [original](ReadDeadline_1.log) e [estendido](AuditPaid_1.log) registram apenas propext, Classical.choice e Quot.sound, com avisos de estilo.

## Uma entrada sem tautologias

Considere F = (y ∨ ¬x) ∧ (¬y ∨ x), com índices x = 0 e y = 1. A atribuição 00 é testemunha. O PR exige pivotamento sobre literais opostos. Resolver as duas cláusulas em y produz a tautologia ordenada S = [¬x,x]. Resolver S com S no pivô x produz S novamente. Para m cópias de S, o operador retém as m anteriores e cria pelo menos m² cópias. Ele elimina literais repetidos dentro de cada resolvente e acumula todas as linhas repetidas da lista.

**[REAL · Lean local]** Para todo t ≥ 0, `Deadline418.raw_length` prova que a rodada t+2 tem comprimento de lista ≥ 2^(2^t). Já `support_and_list` garante que o número de cláusulas ordenadas distintas fica ≤ 27. Com n = 2 e largura 2, o prazo do PR vale 28. Em `at_deadline`, a estabilização por pertinência ocorre dentro do prazo e a lista bruta na rodada 28 tem pelo menos 2^(2^26) entradas. A prova não materializa essa lista. Ela tampouco obriga um programa a seguir até a rodada 28 quando puder parar mais cedo.

**[REAL · Python]** [counts.py](counts.py) calcula multiplicidades por convolução dos pares de linhas, preservando a ordem dos literais e a última ocorrência de cada um. [counts.json](counts.json) inclui as rodadas de 0 a 10. As cinco linhas da segunda rodada continuam presentes nas seguintes. A igualdade entre os suportes de duas rodadas consecutivas basta para a estabilização pelo lema do PR.

| Rodada | Linhas distintas | Comprimento bruto |
|---:|---:|---:|
| 0 | 2 | 2 |
| 1 | 4 | 4 |
| 2 | 5 | 12 |
| 3 | 5 | 84 |
| 4 | 5 | 3.612 |
| 5 | 5 | 6.526.884 |
| 6 | 5 | 21.300.113.901.612 |

## Reparação e alcance

**[REAL · Lean local]** `uniqueRun` aplica dedup à lista inteira inicialmente e após cada rodada. Pela monotonicidade de `passoK` do PR, `same_rows` conserva exatamente a pertinência de cada cláusula para toda entrada, largura e rodada. Com índices abaixo de n e Q = |F| + (2n+1)^k, `unique_bound` dá ≤ Q linhas retidas e `one_round_bound` dá ≤ nQ² resolventes candidatos por rodada, incluindo os descartados por largura. `unique_binary` transfere a decisão completa de largura 2 para a nova implementação quando todas as cláusulas iniciais têm no máximo dois literais.

**[DERIVED]** Nas Q+1 rodadas do prazo, o volume total de resolventes candidatos fica ≤ (Q+1)nQ². É polinomial para k fixo. Para k = 2n esta expressão não é uma cota polinomial em n. A família de duas letras mostra crescimento em função da rodada, sem afirmar um limite inferior assintótico para todo decisor em função da entrada.

**[OPEN]** A contagem de candidatos não mede o tempo TM2, o custo de percorrer os filtros, construir, comparar e deduplicar listas nem a completude universal em largura fixa.

## Reprodução

Nesta pasta da bancada, `python -B combine.py` verifica os seis pinos e o primeiro agregado. `python -B build.py ReadDeadline` e `python -B build.py AuditPaid` usam a instalação anterior da bancada. `python -B counts.py` imprime os controles. O [recibo](dependencies.json) identifica os arquivos conferidos. As fontes originais do PR e seu registro permaneceram intactos.
