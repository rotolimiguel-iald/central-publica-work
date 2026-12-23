# Uma cauda, três árvores de leitura

[REAL] No PR #1, revisão `6ec3359c0d22df8ffb8e797d1a6998f816d1e573`, a recursão `podada` tenta a variável de índice zero e renumera as demais. A presença de cláusula vazia interrompe a procura. O contador t mede nós da árvore de chamadas e z mede folhas falsas após a poda.

Para n ≥ 0, use m = n + 1 variáveis, de x₀ até xₙ. Escreva Tᵢ para a cláusula tautológica xᵢ ∨ ¬xᵢ. Acrescente a cada linha abaixo a mesma lista Tₙ, …, T₀. As vírgulas separam cláusulas.

| Família | Três cláusulas iniciais | Resposta | Nós t | Folhas z |
|---|---|---|---:|---:|
| imediata | ∅, T₀, Tₙ | falsa | 1 | 1 |
| precoce | x₀, ¬x₀, Tₙ | falsa | 3 | 2 |
| tardia | xₙ, ¬xₙ, T₀ | falsa | 2^(n+2) − 1 | 2^(n+1) |

[REAL] `clocks` e `run_depth` demonstram as contagens por indução. A cada variável anterior ao conflito o leitor visita duas subárvores. O conflito em x₀ só produz uma cláusula vazia depois de uma atribuição. O par precoce e tardio dispensa a vazia inicial e conserva até as larguras das cláusulas. O caso n = 0 une essas duas linhas.

[REAL] `sizes` usa a codificação unária de `codificaSoFormula` e prova M = n² + 6n + 12 para as três entradas. `costs` e `identical_cost` provam que qualquer palavra booleana completa viola exatamente uma cláusula por fórmula. A definição local de custo conta cláusulas violadas pela avaliação literal de `verificaNaFita`. `spectra` liga esse custo a `particao` e `cauda` do acervo. `constant_spectrum` dá, para todo s real, Z(s) = cauda(s) = 2^(n+1) exp(−s). O teorema `residual_not_determined` exclui uma função que recupere z para toda fórmula apenas de M e da função de custo completa, mesmo com n fixado.

[REAL] `controls.py` usa atribuições parciais sem renumeração. Para n de 0 a 12 conferiu a igualdade de multiplicidades de cada literal, a extensão, os custos em todas as palavras e as três árvores. Com 13 variáveis, 16 cláusulas e 228 símbolos, a linha tardia exigiu 16.383 nós e 8.192 folhas. As outras duas exigiram um e três nós.

[DERIVED] O número de folhas da linha tardia cresce exponencialmente em m e como 2^Θ(√M) em símbolos. A cauda pondera as atribuições completas. Uma folha falsa precoce representa de uma só vez todas as extensões daquele prefixo. Por isso a mesma cauda admite contagens distintas de folhas.

[OPEN] O resultado delimita a leitura com ordem fixa, sem pré-processamento. Uma varredura em busca de unidades opostas decide as duas últimas linhas. A prova preserva a desigualdade do PR entre t e z e deixa aberta a cota de outro decisor para CNF geral, inclusive o custo em transições de máquina.

## Reprodução local

[REAL] `OResiduoEORelogio.lean` é uma cópia byte a byte da fonte capturada em `../pr`. Foi compilada na própria pasta com as dependências locais de `../build.py`. O módulo `TGLExt.OTempoEACauda` foi importado da compilação local. O recibo não atesta a reconstrução de todas as dependências do repositório. `Quick.lean` foi apenas o ensaio auxiliar em Std com definições extraídas e um alfabeto local. O resultado final usa `Tail.lean`. Ver `verification.json`, os registros de compilação e `controls.json`.

```powershell
C:/Python314/python.exe -X utf8 build.py OResiduoEORelogio
C:/Python314/python.exe -X utf8 build.py Tail
C:/Python314/python.exe -X utf8 controls.py
```

[REAL] A compilação final verificou 23 teoremas do módulo com `#print axioms`. O único aviso foi o argumento redundante `Fintype.card_fun` em `simp`. Os axiomas reportados foram Classical.choice, Quot.sound, propext.
