# Transições reais do decisor exaustivo

[REAL] Lean verificou `ActualSteps.lean` com os módulos locais identificados em `dependencies.json`. Para a `decTM` do PR e toda CNF insatisfatível F, com L = comprimento de `codificaSoFormula F`, há uma execução que termina com a resposta correta e satisfaz

    2^L ≤ passos ≤ 2^L · (6L + 4) + 7L + 8.

A cota inferior vale para toda execução que chega a `haltList`, qualquer que seja a palavra devolvida. São transições do modelo TM2 do Mathlib. L conta símbolos de entrada, incluindo o separador final. Um índice de variável é codificado em unário.

## Como a cobrança entra na prova

- `charge` e `long_search` usam o fato de que cada rejeição atravessa o controle de `dec` para `inc`. Zero transições manteriam a configuração intacta. Para as tentativas seguintes, `inc_laco`, `vol2_laco` e `rodada` reconduzem a máquina à decisão seguinte e `val_inc` prova o avanço de uma unidade no contador.
- `exponential_prefix` parte do contador com L zeros. O verificador falha em todos os 2^L vetores. A prova inclui a rejeição do último, sem cobrar a limpeza.
- `prefix_le_halt` exclui uma parada antecipada. A iteração determinística, após o passo que sai do estado terminal, permanece em `none`. Assim, um prefixo real que ainda termina numa configuração viva não pode passar da parada. `actual_lower` aplica isso ao número efetivo de passos. `actual_sandwich` incorpora a execução e o teto provados no PR por `execucao`.

## Relógio e alcance

[REAL] A família (xᵢ) ∧ (¬xᵢ) tem comprimento 2i + 6. Os comprimentos crescem sem limite. Todo polinômio de coeficientes naturais fica estritamente abaixo de 2^L para L suficientemente grande. Assim `no_polynomial_clock` exclui qualquer relógio desse tipo para a máquina com essa codificação. `distinct_presentation` mostra diretamente no tipo do Mathlib que um eventual decisor polinomial terá de mudar a máquina ou as identificações de alfabeto.

[OPEN] Continua aberta nesta bancada a existência de outra realização polinomial para toda CNF. O resultado é específico à busca exaustiva. A prova deixa P versus NP em aberto.

## Reprodução

Execute `C:/Python314/python.exe -B -X utf8 build.py ActualSteps` nesta pasta com as dependências locais do recibo. A compilação usa os arquivos .olean existentes. A comparação por SHA-256 liga as três fontes principais ao recorte do PR e os três .olean aos artefatos do kernel local em `C:/t/k417`. Esta etapa recompilou somente a extensão. Os ensaios anteriores permanecem ao lado. Vale o log identificado em `dependencies.json`.
