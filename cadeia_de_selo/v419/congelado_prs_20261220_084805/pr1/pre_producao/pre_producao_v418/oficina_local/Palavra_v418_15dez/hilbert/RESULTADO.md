# O par reversível em H₄ e a leitura da estrela

[REAL] O arquivo `OPsibitEmH4.lean` foi copiado byte a byte da captura do PR 1. A identidade com o blob Git foi conferida pelo conteúdo. Os quatro teoremas da fonte foram recompilados e auditados em `UnitaryPair.lean`. Os dois módulos novos ficam separados da fonte.

## O que a mudança de coordenadas conserva

[REAL] Para a e b já conhecidos, tome δ = a XOR b. A permutação U leva |a,b⟩ a |a,δ⟩. Reaplicar U recupera o vetor original. A extensão linear complexa é uma isometria sobrejetiva de H₄, preserva todos os produtos internos e tem matriz unitária em qualquer base ortonormal. Em `UnitaryPair.lean` veja `on_kets`, `restores`, `preserves_inner` e `unitary_matrix`.

| a,b | a,δ | Marca conjunta | a OU b |
|---|---|---|---|
| 00 | 00 | 0 | 0 |
| 01 | 01 | 0 | 1 |
| 10 | 11 | 0 | 1 |
| 11 | 10 | 1 | 1 |

Apenas δ confunde 00 e 11, embora os dois vetores transformados sejam ortogonais. O bit a preservado como referência permite recuperar b e ler a resposta existencial como a OU δ.

## Duas aplicações da mesma identidade

[REAL] Em `StarBridge.lean`, `cofactor_bridge` usa `Basin418.face` do módulo `ClockStar`, primeiro com a variável fixada em falso e depois em verdadeiro. O resultado `readName f` coincide com a marca conjunta precisamente quando δ = 0. Sob o teste sintático `matchPair`, `matched_state` fornece o ket |readName f,0⟩. Mesmo entre fórmulas reais, a fórmula sem cláusulas e a fórmula com uma única cláusula vazia têm a mesma diferença e respostas opostas. O teorema `difference_no_reader` exclui um leitor universal que receba somente δ.

[REAL] Para a estrela aplicada à fórmula e avaliada numa fita, os dois bits vêm do verificador sobre a fita e sua complementar. O teorema `star_as_inner` prova que o resultado, escrito em ℂ como 0 ou 1, coincide exatamente com o produto interno do ket transformado com |1,0⟩. A marca 11 passou à coordenada 10. Esta igualdade vale nos kets de entrada descritos, sem identificar avaliação de fitas complementares com decisão de dois cofatores.

[OPEN] Esta ponte assume os bits de entrada. Continuam abertos o custo de produzi-los em geral e uma possível dinâmica física. A unitariedade não fornece uma cota polinomial para decidir toda CNF.

## Reprodução

Nesta pasta execute `C:/Python314/python.exe -B -X utf8 build.py OPsibitEmH4`, depois `C:/Python314/python.exe -B -X utf8 build.py UnitaryPair` e por fim `C:/Python314/python.exe -B -X utf8 build_star.py StarBridge`. O recibo `validation.json` identifica fontes, dependências locais reutilizadas, compilações finais e axiomas por teorema. O módulo de estrela reutiliza a bancada anterior. A compilação desta rodada abrange o arquivo novo do PR e as duas extensões.
