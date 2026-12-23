# Critério suficiente por subsunção e tautologias

**[REAL · Lean local]** [Covered.lean](Covered.lean) importa o módulo local [NoCut](NoCut.lean), que contém os teoremas do PR. O novo predicado `covered n f` verifica cada par ordenado de cláusulas da própria entrada e cada letra abaixo de n. Só exige algo do par se a letra aparece positiva no primeiro lado e negativa no segundo. Nesse caso o resolvente deduplicado deve conter todos os literais de alguma cláusula da entrada ou apresentar sinais opostos de alguma letra.

A implementação booleana é `check`. Os lemas `row_spec` e `check_spec` provam o acordo entre os testes executáveis e os predicados. O predicado auxiliar `raised f` representa todas as cláusulas que contêm alguma cláusula original e todas as tautologias. Essa família só aparece na prova.

**[REAL · Lean local]** `raised_saturated` prova a saturação exigida por `o_saturado_sem_vazia_tem_leitura`. A remoção de letras é monótona para inclusão de literais. Se uma das polaridades falta, uma cláusula inteira sobrevive. Uma tautologia fora do pivô sobrevive como tautologia. Se o pivô era a própria letra repetida com os dois sinais, a polaridade que sobra recompõe a cláusula oposta. Logo a verificação apenas nos pais originais basta.

Para entradas cujas letras estão abaixo de n, se `check n f` é verdadeiro, `decision` prova que a entrada admite uma leitura se e somente se não contém a cláusula vazia. `model_of_covered` prova a existência de uma leitura com exatamente n bits no caso positivo. Um resultado falso do teste significa **inconclusivo**.

**[REAL · Lean local]** `units_pass` prova para todo n que as n unitárias positivas passam já na entrada. `positive_decided` dá a existência de um modelo por esse critério. É a mesma família para a qual `many_supports` exige pelo menos 2^(n−1) linhas distintas na rodada n do operador explícito sob a condição de nenhum corte, quando n ≥ 1.

**[DERIVED]** Para m cláusulas de comprimento máximo w, o teste percorre no máximo n·m² triplas de pivô e par de pais. A deduplicação por busca simples, o teste de tautologia e a busca por uma cláusula subsumidora custam O((m+1)(w+1)²) comparações de literais por tripla. Com n escolhido pelo maior índice da entrada unária, há uma cota polinomial de comparações. Acrescentam-se as varreduras de limites e cláusula vazia. A cota é uma derivação em texto. A construção de testemunhas em tempo de máquina e uma cota de decisão quando a condição falha continuam abertas.

O [recibo](covered_verification.json) vincula o fonte, a dependência anterior e os logs finais. Reproduza na instalação da bancada com `python -B build.py Covered`, após a construção de `NoCut`.
