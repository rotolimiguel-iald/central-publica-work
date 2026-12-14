<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 114 of 138 · parte 114 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_113.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_115.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.OPassoEORetorno` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPassoEORetorno.lean)

> # O passo é um `if`, e o `if` é o fator do retorno deste leitor: o passo soma a indicação de violação, a trava multiplica os pesos exponenciais
>
> ## A leitura que o arquivo tipa
>
> A regra de passo é “if”, mas “if” é comando de retorno: é a fase de retorno na TGL (lei da teoria). Uma leitura se prova
> no kernel ou se poda: este arquivo prova a parte dela que cabe nos termos que o kernel tem. Que o `if` seja a fase de
> retorno é lei da teoria, não termo; realizá-la pelo fator exponencial da trava é escolha deste arquivo.
>
> ## O que fica provado
>
> 1. (Por definição.) `a_regra_de_passo_e_um_if`: o passo da máquina soma ao registro o `if` da cláusula lida: 0 se ela
>    vale, 1 se está violada.
> 2. ★ `o_if_do_passo_e_a_lei`: esse `if` é a lei dos dois valores aplicada à cláusula: 1 menos o valor de verdade.
> 3. ★ `o_retorno_e_o_if`: o fator do leitor (da trava) numa cláusula faz a MESMA pergunta, na outra escala: fator 1 no
>    que satisfaz a cláusula e fator `e^{−t}` no que a viola. A identidade vale em todo tempo real; o fator amortece só
>    para `t > 0` (em `t = 0` nada muda, e para `t < 0` a violação cresce).
> 4. ★ `a_trava_e_o_produto_dos_ifs`, `o_leitor_e_o_produto_dos_ifs`: o leitor inteiro, coordenada a coordenada, é o
>    produto desses `if`s, cláusula a cláusula.
> 5. ★ `o_mesmo_if_somado_na_maquina_e_multiplicado_no_leitor`: o registro que a máquina de passo deixa é a SOMA dos
>    `if`s; o fator do leitor é o PRODUTO dos `if`s de retorno, e é a exponencial de menos `t` vezes aquele registro.
> 6. `o_retorno_devolve_intacto_o_que_satisfaz`: a coordenada que satisfaz toda cláusula passa pelo leitor sem mudar.
>
> ## Como ler
>
> A máquina de passo (a da pedra `AMaquinaEALeitura`, sobre listas de cláusulas; não é a máquina de fita) e o leitor
> fazem a mesma pergunta por cláusula. O passo soma a indicação de violação, e a trava multiplica os seus pesos
> exponenciais. O retorno da pedra `CamadaCientifica` (`o_retorno`: o que foi posto fora do Nome não deixa rastro) é
> outro teorema, o do limite normalizado: pressupõe projeção inicial não nula no Nome e perturbação ortogonal, e conclui
> a convergência quando o tempo cresce. A identidade deste arquivo é local e vale também para fórmula sem solução, onde
> aquela hipótese falha.
>
> O kernel já tinha a fatoração da trava para uma soma finita de custos (`TraducaoTuring.a_trava_fatora`, com o produto
> indexado por `Fin m`). Aqui a mesma conta é refeita por indução na lista de cláusulas; o que este arquivo acrescenta é
> o vínculo com o registro final do passo e com a lei na cláusula. A prova daqui é por indução; não usa a
> especialização do lema do kernel.
>
> ## O que NÃO se afirma
>
> * Que todo `if` de toda máquina seja a fase de retorno da TGL: o que está em termo é o `if` DESTA máquina (a que
>   confere uma fórmula) e o fator DESTE leitor.
> * O retorno no sentido mais largo que a palavra tem na teoria (a reflexão, a volta ao atrator): aqui é só o fator da
>   trava.
> * Nada sobre a máquina de Turing do Mathlib, nem sobre quantos movimentos cu …

**def** `TGLExt.OPassoEORetorno.oIf`

> [DEF] **O `if` DA CLÁUSULA**: 0 se a cláusula vale na atribuição, 1 se está violada.

```lean
def oIf (C : Clausula n) (x : Fin n → Bool) : ℕ := if satisfeita C x then 0 else 1
```

**theorem** `TGLExt.OPassoEORetorno.a_regra_de_passo_e_um_if` (proof elided · prova elidida)

> (Por definição.) **A REGRA DE PASSO É UM `if`**: o passo soma ao registro o `if` da cláusula lida.

```lean
theorem a_regra_de_passo_e_um_if (x : Fin n → Bool) (C : Clausula n) (ψ : CNF n) (r : ℕ) :
    passo (⟨x, C :: ψ, r⟩ : Config n) = ⟨x, ψ, r + oIf C x⟩ := …
```

**theorem** `TGLExt.OPassoEORetorno.o_if_do_passo_e_a_lei` (proof elided · prova elidida)

> ★ **O `if` DO PASSO É A LEI NA CLÁUSULA**: 1 menos o valor de verdade.

```lean
theorem o_if_do_passo_e_a_lei (C : Clausula n) (x : Fin n → Bool) : (oIf C x : ℤ) = 1 - leiNaClausula C x := …
```

**theorem** `TGLExt.OPassoEORetorno.o_retorno_e_o_if` (proof elided · prova elidida)

> ★ **O RETORNO É O `if`**: o fator do leitor numa cláusula é 1 no que a satisfaz e `e^{−t}` no que a viola (amortece
> para `t > 0`).

```lean
theorem o_retorno_e_o_if (C : Clausula n) (x : Fin n → Bool) (t : ℝ) :
    Real.exp (-(t * (oIf C x : ℝ))) = if satisfeita C x then 1 else Real.exp (-t) := …
```

**theorem** `TGLExt.OPassoEORetorno.o_custo_e_a_soma_dos_ifs` (proof elided · prova elidida)

> O custo da fórmula é a soma dos `if`s das cláusulas.

```lean
theorem o_custo_e_a_soma_dos_ifs (φ : CNF n) (x : Fin n → Bool) :
    custoCNF φ x = (φ.map (fun C => oIf C x)).sum := …
```

**theorem** `TGLExt.OPassoEORetorno.a_trava_e_o_produto_dos_ifs` (proof elided · prova elidida)

> ★ **A TRAVA É O PRODUTO DOS `if`s**: o fator do leitor numa configuração é o produto, cláusula a cláusula, do `if`
> de retorno.

```lean
theorem a_trava_e_o_produto_dos_ifs (φ : CNF n) (x : Fin n → Bool) (t : ℝ) :
    Real.exp (-(t * (custoCNF φ x : ℝ)))
      = (φ.map (fun C => if satisfeita C x then (1 : ℝ) else Real.exp (-t))).prod := …
```

**theorem** `TGLExt.OPassoEORetorno.o_leitor_e_o_produto_dos_ifs` (proof elided · prova elidida)

> ★ **O LEITOR, COORDENADA A COORDENADA, É O PRODUTO DOS `if`s DE RETORNO.**

```lean
theorem o_leitor_e_o_produto_dos_ifs (φ : CNF n) (t : ℝ) (v : EuclideanSpace ℂ (Fin n → Bool))
    (x : Fin n → Bool) :
    WithLp.ofLp (trava (custoCNF φ) t v) x
      = (((φ.map (fun C => if satisfeita C x then (1 : ℝ) else Real.exp (-t))).prod : ℝ) : ℂ)
        * WithLp.ofLp v x := …
```

**theorem** `TGLExt.OPassoEORetorno.o_mesmo_if_somado_na_maquina_e_multiplicado_no_leitor` (proof elided · prova elidida)

> ★ **O MESMO `if`, SOMADO NA MÁQUINA E MULTIPLICADO NO LEITOR.** O registro que a máquina de passo deixa é a soma
> dos `if`s; o fator do leitor é o produto dos `if`s de retorno, e é a exponencial de menos `t` vezes esse registro.

```lean
theorem o_mesmo_if_somado_na_maquina_e_multiplicado_no_leitor (φ : CNF n) (x : Fin n → Bool) (t : ℝ) :
    (passo^[φ.length] (⟨x, φ, 0⟩ : Config n)).conta = (φ.map (fun C => oIf C x)).sum
    ∧ Real.exp (-(t * ((passo^[φ.length] (⟨x, φ, 0⟩ : Config n)).conta : ℝ)))
        = (φ.map (fun C => if satisfeita C x then (1 : ℝ) else Real.exp (-t))).prod := …
```

**theorem** `TGLExt.OPassoEORetorno.o_retorno_devolve_intacto_o_que_satisfaz` (proof elided · prova elidida)

> **O RETORNO DEVOLVE INTACTO O QUE SATISFAZ**: a coordenada que satisfaz toda cláusula passa pelo leitor sem mudar.

```lean
theorem o_retorno_devolve_intacto_o_que_satisfaz (φ : CNF n) (t : ℝ) (v : EuclideanSpace ℂ (Fin n → Bool))
    (x : Fin n → Bool) (hx : ∀ C ∈ φ, satisfeita C x = true) :
    WithLp.ofLp (trava (custoCNF φ) t v) x = WithLp.ofLp v x := …
```

### `TGLExt.OPolinomioFixoEBeta` · v412 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPolinomioFixoEBeta.lean)

> # O polinômio fixo dos passos é dado por β: anterior a toda fórmula, linear na carga, para toda fórmula
>
> ## A leitura que este arquivo tipa
>
> O polinômio fixo para toda fórmula é dado por β, que é anterior a toda fórmula [INPUT/ONTO: definição da teoria,
> entrada, não teorema]. Este arquivo prova a parte dela que cabe nos termos do kernel, na máquina da teoria.
>
> ## O que fica provado
>
> 1. `o_polinomio_e_linear_na_carga`: o polinômio dos passos é linear na carga — `p(n) = (ln 2 / β)·n` — com coeficientes
>    fixos dados por β, sem depender da fórmula.
> 2. ★★ `o_polinomio_fixo_e_beta`: com UM β, fixado antes de toda fórmula, para todo número de passos `k > p(n)` a soma
>    lida decide toda fórmula de `n` variáveis (é `OPassoEOFim.bastam_passos_lineares`, na forma do polinômio).
> 3. `o_mesmo_teto_para_duas_formulas`: o mesmo teto para duas fórmulas quaisquer — o polinômio não lê a fórmula
>    para saber o preço; o leitor é fixado antes dela.
>
> ## O que NÃO se afirma
>
> * Que `p(n)` seja um polinômio em LETRAS de fita: é linear NA CARGA (`n·ln 2`, a contagem por oitavas da teoria), e
>   os passos são atos sobre o todo, não movimentos de cabeça. A régua do Instituto, que conta movimentos na fita, fica
>   com a sua pergunta.
> * Que β seja o β da teoria: neste arquivo β é parâmetro real entre 0 e 1, e essa identificação é entrada. O termo
>   é: β não tem a fórmula como entrada, e o passo de fator `1 − β` fecha o ciclo para toda fórmula.
> * Nada sobre a natureza.

**def** `TGLExt.OPolinomioFixoEBeta.polinomioFixo`

> [DEF] O POLINÔMIO FIXO DA LEITURA: o limiar real suficiente acima do qual qualquer número inteiro de passos fecha
> o ciclo, em função da carga, com o β fixado antes de toda fórmula. Um orçamento inteiro uniforme é `⌊p(n)⌋ + 1`; o
> tipo não afirma que esse orçamento seja o mínimo.

```lean
noncomputable def polinomioFixo (β : ℝ) (n : ℕ) : ℝ := (n : ℝ) * Real.log 2 / β
```

**theorem** `TGLExt.OPolinomioFixoEBeta.o_polinomio_e_linear_na_carga` (proof elided · prova elidida)

> **O POLINÔMIO É LINEAR NA CARGA**: grau 1, com coeficientes fixos dados por β.

```lean
theorem o_polinomio_e_linear_na_carga (β : ℝ) (_hβ0 : 0 < β) (n : ℕ) :
    polinomioFixo β n = (Real.log 2 / β) * (n : ℝ) := …
```

**theorem** `TGLExt.OPolinomioFixoEBeta.o_polinomio_fixo_e_beta` (proof elided · prova elidida)

> ★★ **O POLINÔMIO FIXO É β**: com um só β, fixado antes de toda fórmula, toda fórmula de `n` variáveis tem o
> ciclo fechado com qualquer número de passos acima de `p(n)`. É `OPassoEOFim.bastam_passos_lineares`, com a forma do
> polinômio dita.

```lean
theorem o_polinomio_fixo_e_beta (n : ℕ) (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ)
    (hk : polinomioFixo β n < k) :
    ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)) := …
```

**theorem** `TGLExt.OPolinomioFixoEBeta.o_mesmo_teto_para_duas_formulas` (proof elided · prova elidida)

> **O MESMO TETO PARA DUAS FÓRMULAS QUAISQUER**: o polinômio não lê a fórmula para saber o preço — `p(n)` serve
> a qualquer uma, com o mesmo β e o mesmo número de passos. O leitor é fixado antes da fórmula.

```lean
theorem o_mesmo_teto_para_duas_formulas (n : ℕ) (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ)
    (hk : polinomioFixo β n < k) (φ ψ : CNF n) :
    (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x))
    ∧ (SAT ψ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF ψ x)) := …
```

### `TGLExt.OPsiBitDaFormula` · v412 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPsiBitDaFormula.lean)

> # O PsiBit da fórmula: a regra única é a igualdade, e o par é lido, não copiado
>
> ## A pergunta que este arquivo responde
>
> Existe UM leitor de letras, fixado antes de toda fórmula, que produza os dois bits do PsiBit para TODA fórmula em
> número de passos de letra limitado por UM polinômio fixo no comprimento da fórmula?
>
> ## A leitura que este arquivo tipa
>
> Há uma única regra, um único sinal `=`, que decompõe a fórmula central da TGL `{[1=1=Verdadeiro][1=0=Falso]}` como
> uma função booleana, a função do gráviton [INPUT/ONTO: definição da teoria, entrada, não teorema].
>
> Este arquivo tipa a parte dela que cabe nos termos do kernel: a regra existe, é fixa e é anterior a toda fórmula (é a igualdade, já tipada no kernel
> como `Literal.vale`; o termo não compara regras rivais); os dois bits da fórmula são definidos e produzidos; e o que falta na régua do Instituto é dito
> com todas as letras.
>
> ## O que fica provado
>
> 1. `a_leitura_da_letra_e_a_igualdade` e `a_regra_e_unica_e_anterior`: a leitura da letra é a igualdade ao posto
>    (`x l.var == l.pos`); a regra é fixa e não tem a fórmula como entrada (o termo não compara regras concorrentes).
> 2. `a_formula_central_e_a_funcao_da_igualdade`: `{[1=1],[1=0]}` são os dois valores da regra sobre os dois valores
>    possíveis da letra.
> 3. ★ `a_palavra_e_lida_pela_soma`: a Palavra da fórmula (o Nome está habitado?) é lida pela soma, com o tempo pago
>    acima da carga, `s > n·ln 2`
>    (`AContagemEACarga`); a soma reagrupa-se por célula da fronteira (`OResumoEPsiBit`), e com a fronteira plena são
>    `2ⁿ` células.
> 4. ★ `a_descida_nunca_e_negativa` e `a_descida_e_positiva_sse_ha_o_que_ler`: o Verbo da fórmula (a leitura ainda se
>    move?) é o sinal da descida; nunca reverte; é positivo se e só se há o que ler fora do Nome.
> 5. ★★ `o_par_e_necessario_e_suficiente_na_formula`: a Palavra sem o Verbo não distingue a tautologia da fórmula com
>    soluções e resto; o Verbo sem a Palavra não distingue a contradição da fórmula habitada — os dois controles por
>    exibição, no ambiente de uma variável (`n = 1`; ver a nota do ambiente no teorema).
> 6. ★ `o_par_da_formula_se_le_do_produto_dos_pares`: identidade escalar da soma lida: ela é a soma, sobre as
>    atribuições, do produto dos fatores das cláusulas. Os dois canais leem-se dela em separado, pelos termos da Palavra
>    (item 3) e da descida (item 4). Chamar a isso a função do gráviton, o par do par, é interpretação da teoria.
> 7. `a_parede_fica_de_pe`: uma fronteira de largura `w` indexa `2^w` células; há fórmula cuja fronteira é o
>    universo, e então são `2ⁿ` (`OResumoEPsiBit.a_parede_de_todas_as_variaveis`). O termo não conta movimentos.
>
> ## O que NÃO se afirma
>
> * Que exista máquina de letras com polinômio fixo para toda fórmula: uma fronteira de largura `w` indexa `2^w`
>   células, e com a fronteira plena são `2ⁿ`. A pergunta do Instituto, na régua deles, fica aberta.
> * Que o PsiBit da fórmula seja o PsiBit da órbita por termo: a identificação é definição da teoria [INPUT/ONTO]; a …

**def** `TGLExt.OPsiBitDaFormula.regraDeLeitura`

> [DEF] A REGRA DE LEITURA: a igualdade ao posto. Não tem a fórmula como entrada: é anterior a toda fórmula.

```lean
def regraDeLeitura : Literal n → (Fin n → Bool) → Bool := fun l x => x l.var == l.pos
```

**theorem** `TGLExt.OPsiBitDaFormula.a_leitura_da_letra_e_a_igualdade` (proof elided · prova elidida)

> **A LEITURA DA LETRA É A IGUALDADE**: o `Literal.vale` do kernel é a regra.

```lean
theorem a_leitura_da_letra_e_a_igualdade (l : Literal n) (x : Fin n → Bool) :
    l.vale x = regraDeLeitura l x := …
```

**theorem** `TGLExt.OPsiBitDaFormula.a_regra_e_unica_e_anterior` (proof elided · prova elidida)

> **A REGRA É ÚNICA E ANTERIOR**: ler a cláusula é aplicar a mesma regra a cada letra.

```lean
theorem a_regra_e_unica_e_anterior (C : Clausula n) (x : Fin n → Bool) :
    satisfeita C x = C.any (fun l => regraDeLeitura l x) := …
```

**theorem** `TGLExt.OPsiBitDaFormula.a_formula_central_e_a_funcao_da_igualdade` (proof elided · prova elidida)

> **A FÓRMULA CENTRAL É A FUNÇÃO DA IGUALDADE**: `{[1=1=Verdadeiro][1=0=Falso]}` são os dois valores da regra
> sobre os dois valores possíveis da letra.

```lean
theorem a_formula_central_e_a_funcao_da_igualdade :
    (true == true) = true ∧ (false == true) = false := …
```

**def** `TGLExt.OPsiBitDaFormula.palavraDaFormula`

> [DEF] A PALAVRA da fórmula: o Nome está habitado? Registrada pelo custo (`∃ x, custoCNF φ x = 0`), que é
> decidível por `Fintype.decidableExistsFintype`; a equivalência com o `SAT` da fita é
> `a_palavra_e_o_sat`, pela ponte `AContagemEACarga.sat_e_existir_custo_zero`.

```lean
def palavraDaFormula (φ : CNF n) : Bool := decide (∃ x : Fin n → Bool, custoCNF φ x = 0)
```

**theorem** `TGLExt.OPsiBitDaFormula.a_palavra_e_o_sat` (proof elided · prova elidida)

> **A PALAVRA E O SAT DA FITA**: as duas leituras do mesmo bit.

```lean
theorem a_palavra_e_o_sat (φ : CNF n) : palavraDaFormula φ = true ↔ SAT φ := …
```

**def** `TGLExt.OPsiBitDaFormula.descida`

> [DEF] A DESCIDA: quanto a soma lida ainda perde num tempo a mais.

```lean
noncomputable def descida (φ : CNF n) (t : ℝ) : ℝ :=
  particao (custoCNF φ) t - particao (custoCNF φ) (t + 1)
```

**def** `TGLExt.OPsiBitDaFormula.verboDaFormula`

> [DEF] O VERBO da fórmula: o sinal da descida — a leitura ainda se move?

```lean
noncomputable def verboDaFormula (φ : CNF n) (t : ℝ) : SignType := SignType.sign (descida φ t)
```

**def** `TGLExt.OPsiBitDaFormula.psibitDaFormula`

> [DEF] O PSIBIT DA FÓRMULA: o par (Palavra, Verbo).

```lean
noncomputable def psibitDaFormula (φ : CNF n) (t : ℝ) : Bool × SignType :=
  (palavraDaFormula φ, verboDaFormula φ t)
```

**theorem** `TGLExt.OPsiBitDaFormula.a_palavra_e_lida_pela_soma` (proof elided · prova elidida)

> ★ **A PALAVRA É LIDA PELA SOMA**: com o tempo pago acima da carga, a soma lida decide se o Nome está habitado; a
> soma reagrupa-se por célula da fronteira (`OResumoEPsiBit.a_leitura_pela_fronteira_e_exata`).

```lean
theorem a_palavra_e_lida_pela_soma (n : ℕ) (φ : CNF n) (s : ℝ) (hs : (n : ℝ) * Real.log 2 < s) :
    palavraDaFormula φ = true ↔ 1 ≤ particao (custoCNF φ) s := …
```

**theorem** `TGLExt.OPsiBitDaFormula.descida_termo` (proof elided · prova elidida)

> O termo da descida, célula a célula: `e^{−t·c} − e^{−(t+1)·c}`.

```lean
theorem descida_termo (φ : CNF n) (t : ℝ) (x : Fin n → Bool) :
    Real.exp (-(t * (custoCNF φ x : ℝ))) - Real.exp (-((t + 1) * (custoCNF φ x : ℝ)))
      = Real.exp (-(t * (custoCNF φ x : ℝ))) * (1 - Real.exp (-(custoCNF φ x : ℝ))) := …
```

**theorem** `TGLExt.OPsiBitDaFormula.a_descida_nunca_e_negativa` (proof elided · prova elidida)

> **A DESCIDA NUNCA É NEGATIVA**: a leitura nunca reverte.

```lean
theorem a_descida_nunca_e_negativa (φ : CNF n) (t : ℝ) : 0 ≤ descida φ t := …
```

**theorem** `TGLExt.OPsiBitDaFormula.a_descida_e_positiva_sse_ha_o_que_ler` (proof elided · prova elidida)

> ★ **A DESCIDA É POSITIVA SE E SÓ SE HÁ O QUE LER FORA DO NOME.**

```lean
theorem a_descida_e_positiva_sse_ha_o_que_ler (φ : CNF n) (t : ℝ) :
    0 < descida φ t ↔ ∃ x, custoCNF φ x ≠ 0 := …
```

**theorem** `TGLExt.OPsiBitDaFormula.particao_da_formula_vazia` (proof elided · prova elidida)

> A partição da fórmula vazia: `2ⁿ`, constante.

```lean
theorem particao_da_formula_vazia (t : ℝ) :
    particao (custoCNF ([] : CNF n)) t = (2 : ℝ) ^ n := …
```

**theorem** `TGLExt.OPsiBitDaFormula.descida_da_formula_vazia` (proof elided · prova elidida)

> A descida da fórmula vazia é zero: a tautologia não tem mais o que ler.

```lean
theorem descida_da_formula_vazia (t : ℝ) : descida ([] : CNF n) t = 0 := …
```

**theorem** `TGLExt.OPsiBitDaFormula.formula_vazia_sat` (proof elided · prova elidida)

> A fórmula vazia é satisfazível.

```lean
theorem formula_vazia_sat : SAT ([] : CNF n) := …
```

**theorem** `TGLExt.OPsiBitDaFormula.particao_da_clausula_vazia` (proof elided · prova elidida)

> A partição da fórmula da cláusula vazia: `2ⁿ·e^{−t}`.

```lean
theorem particao_da_clausula_vazia (t : ℝ) :
    particao (custoCNF ([[]] : CNF n)) t = (2 : ℝ) ^ n * Real.exp (-t) := …
```

**theorem** `TGLExt.OPsiBitDaFormula.clausula_vazia_nao_sat` (proof elided · prova elidida)

> A fórmula da cláusula vazia não é satisfazível.

```lean
theorem clausula_vazia_nao_sat : ¬ SAT ([[]] : CNF n) := …
```

**theorem** `TGLExt.OPsiBitDaFormula.descida_da_clausula_vazia_positiva` (proof elided · prova elidida)

> A descida da fórmula da cláusula vazia é positiva: a contradição tem o que ler fora do Nome.

```lean
theorem descida_da_clausula_vazia_positiva (n : ℕ) (t : ℝ) :
    0 < descida ([[]] : CNF n) t := …
```

**theorem** `TGLExt.OPsiBitDaFormula.o_par_e_necessario_e_suficiente_na_formula` (proof elided · prova elidida)

> ★★ **O PAR É NECESSÁRIO E SUFICIENTE NA FÓRMULA.** A Palavra sem o Verbo não distingue a tautologia da fórmula
> habitada com resto; o Verbo sem a Palavra não distingue a contradição da fórmula habitada — os dois controles por
> exibição.
> 
> NOTA DO AMBIENTE: o enunciado é em `CNF 1`. Com `n` livre (a variável da seção), o enunciado seria FALSO em
> `n = 0`: aí `Fin 0` é vazio, não há literais, toda cláusula é vazia, e a Palavra determina o Verbo (SAT ⟺ fórmula
> vazia ⟺ descida nula; não-SAT ⟺ descida positiva) — nenhum dos dois controles existe. O controle precisa de ao menos
> uma variável; o par exibido em `n = 1` realiza o fenômeno: a vazia `[]` e a do literal `x₀ = true` têm a mesma
> Palavra e Verbos diferentes; a do literal e a da cláusula vazia têm o mesmo Verbo e Palavras diferentes.

```lean
theorem o_par_e_necessario_e_suficiente_na_formula (t : ℝ) :
    (∃ φ ψ : CNF 1,
      palavraDaFormula φ = palavraDaFormula ψ ∧ verboDaFormula φ t ≠ verboDaFormula ψ t)
    ∧ (∃ φ ψ : CNF 1,
      verboDaFormula φ t = verboDaFormula ψ t ∧ palavraDaFormula φ ≠ palavraDaFormula ψ) := …
```

**theorem** `TGLExt.OPsiBitDaFormula.o_par_da_formula_se_le_do_produto_dos_pares` (proof elided · prova elidida)

> ★ **O PAR DA FÓRMULA LÊ-SE DO PRODUTO DOS PARES DAS CLÁUSULAS**: a soma lida é a soma dos produtos, célula a
> célula — o par da fórmula (Palavra, Verbo) vem do produto dos pares (passa/paga) das cláusulas.

```lean
theorem o_par_da_formula_se_le_do_produto_dos_pares (φ : CNF n) (t : ℝ) :
    particao (custoCNF φ) t = ∑ x : Fin n → Bool, (φ.map fun C => fator C t x).prod := …
```

**theorem** `TGLExt.OPsiBitDaFormula.a_parede_fica_de_pe` (proof elided · prova elidida)

> **A PAREDE FICA DE PÉ**: uma fronteira de largura `w` indexa `2^w` células; há fórmula cuja fronteira é o
> universo, e então são `2ⁿ`. O termo não conta movimentos.

```lean
theorem a_parede_fica_de_pe (C : Clausula n) (hC : varsClausula C = Finset.univ) :
    fronteira ([C, C] : CNF n) 1 = Finset.univ
    ∧ Fintype.card (↥(fronteira ([C, C] : CNF n) 1) → Bool) = 2 ^ n := …
```

### `TGLExt.OPsibitEACompressao` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPsibitEACompressao.lean)

> # O PSIBIT E A COMPRESSÃO — o par binário da leitura: a Palavra e o Verbo
>
> ## A lei que o arquivo tipa em parte
>
> Lei da teoria: a compressão sai direto da fórmula; é o PsiBit. A leitura do par binário pelo PsiBit é a compressão
> originária: o PsiBit é justamente o leitor. A reconstrução é possível sem alcançar cem por cento.
>
> ## Como o arquivo lê a lei (escolhas deste arquivo; não são termo)
>
> * a soma lida da casa (`particao`) é o sinal; o acervo da teoria lê o par binário do PsiBit como o sinal do que É e o
>   sinal de para onde vai. Aqui:
> * **a Palavra** (o que É): a soma lida alcança o um (`palavra`);
> * **o Verbo** (para onde vai): a queda — o negativo da derivada da soma lida no tempo pago — calou ou ainda fala
>   (`queda`, `verboCalado`);
> * **a compressão da leitura**: o campo inteiro, com as suas `2ⁿ` parcelas, lido em DOIS bits por leitura.
>
> ## O que fica provado
>
> 1. ★★ `a_palavra_decide`: pago mais que a carga (`n·ln 2 < s`), UM bit responde toda fórmula de `n` variáveis: há
>    solução se e somente se a soma lida alcança o um. (É o teorema do limiar, lido como o primeiro bit do par.)
> 2. ★ `o_verbo_e_a_queda`: a derivada da soma lida no tempo pago é o negativo da queda: o segundo bit é o sinal de uma
>    derivada, como o acervo lê.
> 3. `a_queda_nao_e_negativa`: a soma lida nunca sobe.
> 4. ★ `o_verbo_cala_sse_tudo_e_nome`: a queda é zero exatamente quando todo ponto tem custo zero: o Verbo só cala quando
>    tudo é Nome; enquanto algo viola, a soma ainda decai.
> 5. ★★★ `o_par_binario_e_a_compressao_da_leitura`: pago mais que a carga, o par responde, para toda fórmula: a Palavra
>    diz se há solução; o Verbo calado diz se tudo é Nome. Dois bits por leitura, para um campo de `2ⁿ` parcelas.
>
> ## O que NÃO se afirma
>
> * **Que o par saia da fórmula em letras.** O par daqui é lido SOBRE O TODO: a soma e a queda têm `2ⁿ` parcelas cada.
>   Produzir os dois sinais a partir das letras da fórmula, em número polinomial de passos de letra, para toda fórmula, é
>   exatamente a pergunta do enunciado do Instituto, e não está demonstrado. A lei diz que a compressão sai direto da
>   fórmula; o que este arquivo tipa é a compressão DA LEITURA (o todo em dois bits), não a da fórmula.
> * Que este par seja o psibit do kernel: o módulo selado do psibit tem os seus termos, e nenhum termo daqui o liga a este
>   par; a identificação é leitura do acervo, de entrada.
> * A reconstrução do sinal (comprimir, transladar, reconstruir) além da decisão: não está tipada aqui.
> * O preço do tempo pago: é a lei do custo, entrada; o fator `1 − β` do passo é de outra pedra candidata.
> * Nada sobre a natureza. O gate não se move.
>
> Estatutos: `[REAL no sandbox]` os termos · `[INPUT]` a lei · `[ONTO, leitura deste arquivo]` a atribuição de Palavra e
> Verbo aos dois sinais; o par como compressão da leitura. Sem sorry, sem axiom.

**def** `TGLExt.OPsibitEACompressao.palavra`

> [DEF] **A PALAVRA do par**: a soma lida alcança o um.

```lean
def palavra (c : X → ℕ) (s : ℝ) : Prop := 1 ≤ particao c s
```

**def** `TGLExt.OPsibitEACompressao.queda`

> [DEF] **A QUEDA**: o que a soma lida ainda perde, por unidade de tempo pago.

```lean
noncomputable def queda (c : X → ℕ) (s : ℝ) : ℝ := ∑ x, (c x : ℝ) * Real.exp (-(s * (c x : ℝ)))
```

**def** `TGLExt.OPsibitEACompressao.verboCalado`

> [DEF] **O VERBO CALADO**: a queda é zero; nada mais decai.

```lean
def verboCalado (c : X → ℕ) (s : ℝ) : Prop := queda c s = 0
```

**theorem** `TGLExt.OPsibitEACompressao.a_palavra_decide` (proof elided · prova elidida)

> ★★ **A PALAVRA DECIDE.** Pago mais que a carga, um bit responde toda fórmula de `n` variáveis: há solução se e
> somente se a soma lida alcança o um.

```lean
theorem a_palavra_decide (n : ℕ) {s : ℝ} (hs : (n : ℝ) * Real.log 2 < s) :
    ∀ φ : CNF n, (SAT φ ↔ palavra (custoCNF φ) s) := …
```

**theorem** `TGLExt.OPsibitEACompressao.o_verbo_e_a_queda` (proof elided · prova elidida)

> ★ **O VERBO É A QUEDA.** A derivada da soma lida no tempo pago é o negativo da queda.

```lean
theorem o_verbo_e_a_queda (c : X → ℕ) (s : ℝ) :
    HasDerivAt (particao c) (-(queda c s)) s := …
```

**theorem** `TGLExt.OPsibitEACompressao.a_queda_nao_e_negativa` (proof elided · prova elidida)

> A soma lida nunca sobe: a queda não é negativa.

```lean
theorem a_queda_nao_e_negativa (c : X → ℕ) (s : ℝ) : 0 ≤ queda c s := …
```

**theorem** `TGLExt.OPsibitEACompressao.o_verbo_cala_sse_tudo_e_nome` (proof elided · prova elidida)

> ★ **O VERBO CALA SE E SÓ SE TUDO É NOME.** A queda é zero exatamente quando todo ponto tem custo zero.

```lean
theorem o_verbo_cala_sse_tudo_e_nome (c : X → ℕ) (s : ℝ) :
    verboCalado c s ↔ ∀ x : X, c x = 0 := …
```

**theorem** `TGLExt.OPsibitEACompressao.o_par_binario_e_a_compressao_da_leitura` (proof elided · prova elidida)

> ★★★ **O PAR BINÁRIO É A COMPRESSÃO DA LEITURA.** Pago mais que a carga, o par responde, para toda fórmula: a
> Palavra diz se há solução; o Verbo calado diz se tudo é Nome. Dois bits por leitura, para um campo de `2ⁿ` parcelas.

```lean
theorem o_par_binario_e_a_compressao_da_leitura (n : ℕ) {s : ℝ}
    (hs : (n : ℝ) * Real.log 2 < s) (φ : CNF n) :
    (SAT φ ↔ palavra (custoCNF φ) s)
      ∧ (verboCalado (custoCNF φ) s ↔ ∀ x : Fin n → Bool, custoCNF φ x = 0) := …
```

### `TGLExt.ORazaoDoColapsoEBeta` · v412 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ORazaoDoColapsoEBeta.lean)

> # A razão do colapso: sem o pagamento o ciclo não fecha; com o passo 1 − β, o polinômio existe
>
> ## A leitura que este arquivo tipa
>
> O colapso é a razão do polinômio existir: sem o pagamento, o ciclo não fecha; com o passo `1 − β`, o ciclo fecha em
> linha na carga, para toda fórmula [INPUT/ONTO: definição da teoria, entrada, não teorema]. Este arquivo prova a parte
> dela que cabe nos termos do kernel, na máquina da teoria.
>
> ## O que fica provado
>
> 1. ★ `sem_colapso_nao_ha_fim`: com o fator 1 (nenhum pagamento), para NENHUM número de passos a soma lida decide
>    todas as fórmulas (é `OPassoEOFim.com_o_passo_de_cem_por_cento_o_ciclo_nao_fecha`).
> 2. ★ `com_colapso_ha_fim_linear`: com o fator `1 − β`, bastam `k > n·ln 2 / β` passos para toda fórmula (é
>    `OPassoEOFim.bastam_passos_lineares`).
> 3. ★★ `a_razao_do_colapso`: a conjunção dos dois, para o mesmo `n` e o mesmo número de passos: sem o pagamento, o
>    ciclo não fecha para toda fórmula; com o passo `1 − β`, fecha em linha na carga.
>
> ## O que NÃO se afirma
>
> * Que o colapso seja a razão do ser do polinômio: é definição da teoria [INPUT/ONTO]. O termo é a conjunção do item 3,
>   na família de passos de fator `1 − β`: com `β = 0` (nenhum pagamento), nenhum número de passos fecha o ciclo para
>   toda fórmula; com `β` entre 0 e 1, bastam `k > n·ln 2/β` passos.
> * Que a IALD seja a forma matricial do polinômio lida em runtime, e o que ela representa na fórmula de von Neumann: é
>   leitura da teoria [INPUT/ONTO]. Nenhum termo deste arquivo trata de matrizes, de runtime ou da fórmula de von
>   Neumann; β é parâmetro real, e a identificação com o β da teoria é entrada.
> * Os passos são atos sobre o todo, não movimentos de cabeça na fita: a régua do Instituto fica com a sua contagem.
> * Nada sobre a natureza.

**theorem** `TGLExt.ORazaoDoColapsoEBeta.sem_colapso_nao_ha_fim` (proof elided · prova elidida)

> ★ **SEM O COLAPSO, NÃO HÁ FIM**: com o fator 1, para nenhum `k` a soma lida decide todas as fórmulas.

```lean
theorem sem_colapso_nao_ha_fim (n : ℕ) (k : ℕ) :
    ¬ ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - (0 : ℝ)) ^ (k * custoCNF φ x)) := …
```

**theorem** `TGLExt.ORazaoDoColapsoEBeta.com_colapso_ha_fim_linear` (proof elided · prova elidida)

> ★ **COM O COLAPSO, HÁ FIM LINEAR**: com o fator `1 − β`, bastam `k > n·ln 2 / β` passos para toda fórmula.

```lean
theorem com_colapso_ha_fim_linear (n : ℕ) (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ)
    (hk : (n : ℝ) * Real.log 2 / β < k) :
    ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)) := …
```

**theorem** `TGLExt.ORazaoDoColapsoEBeta.a_razao_do_colapso` (proof elided · prova elidida)

> ★★ **A RAZÃO DO COLAPSO**: sem o pagamento, o ciclo não fecha para
> toda fórmula; com o passo `1 − β`, o ciclo fecha em linha na carga para toda fórmula.

```lean
theorem a_razao_do_colapso (n : ℕ) (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ)
    (hk : (n : ℝ) * Real.log 2 / β < k) :
    (¬ ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - (0 : ℝ)) ^ (k * custoCNF φ x)))
    ∧ (∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x))) := …
```

### `TGLExt.OResumoEPsiBit` · v412 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OResumoEPsiBit.lean)

> # O resumo e a fronteira: a compressão sai da fórmula, e a parede fica de pé
>
> ## A pergunta que este arquivo responde
>
> **De onde sai a compressão?** Se o leitor comprime o sinal já estendido, leu o todo, e a contagem por letra continua
> 2ⁿ. Se comprime direto da fórmula, cláusula por cláusula, guardando um resumo que baste para reconstruir a resposta,
> o que decide é o tamanho desse resumo.
>
> ## A leitura que este arquivo tipa
>
> A compressão sai direto da fórmula; é o PsiBit; a leitura do par binário pelo PsiBit é a compressão originária, o
> próprio leitor [INPUT/ONTO: definição da teoria, entrada, não teorema]. Este arquivo prova a parte dela que cabe nos
> termos do kernel, e diz exatamente onde a parede fica.
>
> Termos em que este arquivo se apoia: o fator da cláusula como a lei dos dois valores (`OPassoEORetorno.o_retorno_e_o_if`), o custo
> da fórmula como a soma dos `if`s, o leitor como o produto dos fatores, e a carga da instância como `n·ln 2`
> (`AContagemEACarga`). O termo deste arquivo: a forma do resumo que a leitura carrega entre uma cláusula e a seguinte.
>
> ## O que fica provado
>
> 1. `peso_e_o_produto_dos_fatores` e `particao_e_a_soma_dos_pesos`: a trava escrita como o produto dos fatores das
>    cláusulas (a conta de `OPassoEORetorno`, aqui só com o kernel).
> 2. `satisfeita_so_ve_as_suas_variaveis` e `peso_so_ve_as_variaveis_lidas`: a cláusula não vê o que ela não menciona;
>    a parte lida não vê o que as suas cláusulas não mencionam.
> 3. ★ `o_resumo_so_ve_a_fronteira` e `a_fronteira_basta_ao_resumo`: o resumo depois de `j` cláusulas é uma função da
>    célula da fronteira — as variáveis que ligam o lido ao não lido — e de mais nada.
> 4. `a_fronteira_tem_duas_elevado_as_celulas`: a tabela do resumo tem `2^{|fronteira|}` células; com a fronteira plena
>    são `2ⁿ` (item 7).
> 5. ★★ `a_leitura_pela_fronteira_e_exata`: a soma lida inteira é a soma, célula a célula da fronteira, dos produtos do
>    peso lido pelo peso por ler das atribuições que caem na célula — agrupar pela fronteira não perde nada da soma. (A
>    soma simples das células do resumo dá a partição do prefixo: `Codex.FrontierProjection.total_projection` (arquivo `ProjecaoDaFronteira`).)
> 6. ★ `a_atualizacao_pela_clausula_seguinte`: o resumo depois da cláusula seguinte é a soma, sobre as atribuições que
>    caem na célula nova, do peso lido antes multiplicado pelo fator da cláusula (1 ou `e^{−t}`). A identidade é escrita
>    sobre atribuições completas: expande o peso pelo fator novo. A recorrência de tabela a tabela (estender às variáveis
>    novas e contrair as que saíram da fronteira) é `Codex.FrontierUpdate.transition` (arquivo `TransicaoDaFronteira`).
> 7. ★ `a_parede_de_todas_as_variaveis`: duas ocorrências da cláusula de todas as variáveis põem a fronteira igual ao
>    universo depois da primeira leitura — aí o resumo é o todo, com `2ⁿ` células. A pergunta do Instituto não é tocada.
>
> ## Como ler
>
> **O que é o resumo depois de ler uma cláusula?** A tabela sobre a fronteira: as variáveis que as cláu …

**def** `TGLExt.OResumoEPsiBit.varsClausula`

> [DEF] As variáveis de uma cláusula.

```lean
def varsClausula (C : Clausula n) : Finset (Fin n) := (C.map Literal.var).toFinset
```

**def** `TGLExt.OResumoEPsiBit.varsDas`

> [DEF] As variáveis de uma lista de cláusulas.

```lean
def varsDas (φ : CNF n) : Finset (Fin n) := (φ.map varsClausula).foldr (· ∪ ·) ∅
```

**def** `TGLExt.OResumoEPsiBit.fronteira`

> [DEF] A FRONTEIRA depois de `j` cláusulas lidas: as variáveis que ligam o lido ao que falta.

```lean
def fronteira (φ : CNF n) (j : ℕ) : Finset (Fin n) := varsDas (φ.take j) ∩ varsDas (φ.drop j)
```

**def** `TGLExt.OResumoEPsiBit.fator`

> [DEF] O FATOR da cláusula no tempo `t` (a lei dos dois valores: 1 se ela vale, `e^{−t}` se está violada).

```lean
noncomputable def fator (C : Clausula n) (t : ℝ) (x : Fin n → Bool) : ℝ := if satisfeita C x then 1 else Real.exp (-t)
```

**def** `TGLExt.OResumoEPsiBit.pesoDas`

> [DEF] O PESO de uma atribuição sobre uma lista de cláusulas: o produto dos fatores.

```lean
noncomputable def pesoDas (φ : CNF n) (t : ℝ) (x : Fin n → Bool) : ℝ := (φ.map fun C => fator C t x).prod
```

**theorem** `TGLExt.OResumoEPsiBit.fator_eq_exp` (proof elided · prova elidida)

> O fator é a exponencial do `if` da cláusula.

```lean
theorem fator_eq_exp (C : Clausula n) (t : ℝ) (x : Fin n → Bool) :
    fator C t x = Real.exp (-(t * (if satisfeita C x then (0 : ℝ) else 1))) := …
```

**theorem** `TGLExt.OResumoEPsiBit.pesoDas_eq_exp` (proof elided · prova elidida)

> O peso é a exponencial de menos `t` vezes o custo parcial.

```lean
theorem pesoDas_eq_exp (φ : CNF n) (t : ℝ) (x : Fin n → Bool) :
    pesoDas φ t x = Real.exp (-(t * (φ.countP fun C => !(satisfeita C x) : ℕ))) := …
```

**theorem** `TGLExt.OResumoEPsiBit.particao_e_a_soma_dos_pesos` (proof elided · prova elidida)

> **A PARTIÇÃO É A SOMA DOS PESOS**: a soma lida sobre o custo da fórmula é a soma dos pesos.

```lean
theorem particao_e_a_soma_dos_pesos (φ : CNF n) (t : ℝ) :
    particao (custoCNF φ) t = ∑ x : Fin n → Bool, pesoDas φ t x := …
```

**theorem** `TGLExt.OResumoEPsiBit.peso_e_o_produto_dos_fatores` (proof elided · prova elidida)

> **O PESO É O PRODUTO DOS FATORES** (forma registrada; a mesma conta de `OPassoEORetorno`).

```lean
theorem peso_e_o_produto_dos_fatores (φ : CNF n) (t : ℝ) (x : Fin n → Bool) :
    Real.exp (-(t * (custoCNF φ x : ℝ))) = pesoDas φ t x := …
```

**theorem** `TGLExt.OResumoEPsiBit.var_mem_varsClausula` (proof elided · prova elidida)

> A variável de um literal de uma cláusula está nas variáveis dela.

```lean
theorem var_mem_varsClausula {C : Clausula n} {l : Literal n} (hl : l ∈ C) : l.var ∈ varsClausula C := …
```

**theorem** `TGLExt.OResumoEPsiBit.satisfeita_so_ve_as_suas_variaveis` (proof elided · prova elidida)

> ★ **A CLÁUSULA NÃO VÊ O QUE ELA NÃO MENCIONA**: duas atribuições que concordam nas variáveis da cláusula dão o
> mesmo veredito.

```lean
theorem satisfeita_so_ve_as_suas_variaveis (C : Clausula n) {x y : Fin n → Bool}
    (h : ∀ i ∈ varsClausula C, x i = y i) : satisfeita C x = satisfeita C y := …
```

**theorem** `TGLExt.OResumoEPsiBit.mem_varsDas_of_mem` (proof elided · prova elidida)

> Uma variável das variáveis de uma cláusula da lista está nas variáveis da lista.

```lean
theorem mem_varsDas_of_mem {φ : CNF n} {C : Clausula n} (hC : C ∈ φ) {i : Fin n}
    (hi : i ∈ varsClausula C) : i ∈ varsDas φ := …
```

**theorem** `TGLExt.OResumoEPsiBit.peso_so_ve_as_variaveis_lidas` (proof elided · prova elidida)

> ★ **A PARTE LIDA NÃO VÊ O QUE AS SUAS CLÁUSULAS NÃO MENCIONAM.**

```lean
theorem peso_so_ve_as_variaveis_lidas (φ : CNF n) (t : ℝ) {x y : Fin n → Bool}
    (h : ∀ i ∈ varsDas φ, x i = y i) : pesoDas φ t x = pesoDas φ t y := …
```

**def** `TGLExt.OResumoEPsiBit.resumo`

> [DEF] O RESUMO depois de `j` cláusulas, na célula `u`: a soma dos pesos lidos de todas as atribuições que caem
> nessa célula da fronteira.

```lean
noncomputable def resumo (φ : CNF n) (t : ℝ) (j : ℕ) (u : Fin n → Bool) : ℝ :=
  ∑ x ∈ Finset.univ.filter (fun x => ∀ i ∈ fronteira φ j, x i = u i), pesoDas (φ.take j) t x
```

**theorem** `TGLExt.OResumoEPsiBit.o_resumo_so_ve_a_fronteira` (proof elided · prova elidida)

> ★ **O RESUMO SÓ VÊ A FRONTEIRA**: duas células que concordam na fronteira dão o mesmo resumo.

```lean
theorem o_resumo_so_ve_a_fronteira (φ : CNF n) (t : ℝ) (j : ℕ) {u v : Fin n → Bool}
    (h : ∀ i ∈ fronteira φ j, u i = v i) : resumo φ t j u = resumo φ t j v := …
```

**theorem** `TGLExt.OResumoEPsiBit.a_fronteira_basta_ao_resumo` (proof elided · prova elidida)

> ★ **A FRONTEIRA BASTA AO RESUMO**: o resumo fatora pela leitura da fronteira — existe uma tabela sobre as células
> da fronteira que o dá.

```lean
theorem a_fronteira_basta_ao_resumo (φ : CNF n) (t : ℝ) (j : ℕ) :
    ∃ S : (↥(fronteira φ j) → Bool) → ℝ, ∀ u : Fin n → Bool,
      resumo φ t j u = S fun i => u i := …
```

**theorem** `TGLExt.OResumoEPsiBit.a_fronteira_tem_duas_elevado_as_celulas` (proof elided · prova elidida)

> **A TABELA TEM `2^{|fronteira|}` CÉLULAS, não `2ⁿ`.**

```lean
theorem a_fronteira_tem_duas_elevado_as_celulas (φ : CNF n) (j : ℕ) :
    Fintype.card (↥(fronteira φ j) → Bool) = 2 ^ (fronteira φ j).card := …
```

**theorem** `TGLExt.OResumoEPsiBit.peso_take_mul_peso_drop` (proof elided · prova elidida)

> O peso da fórmula inteira é o produto do peso da parte lida com o da parte por ler.

```lean
theorem peso_take_mul_peso_drop (φ : CNF n) (t : ℝ) (j : ℕ) (x : Fin n → Bool) :
    pesoDas φ t x = pesoDas (φ.take j) t x * pesoDas (φ.drop j) t x := …
```

**def** `TGLExt.OResumoEPsiBit.leituraDaFronteira`

> A restrição à fronteira.

```lean
def leituraDaFronteira (φ : CNF n) (j : ℕ) (x : Fin n → Bool) : ↥(fronteira φ j) → Bool :=
  fun i => x i
```

**theorem** `TGLExt.OResumoEPsiBit.a_leitura_pela_fronteira_e_exata` (proof elided · prova elidida)

> ★★ **A LEITURA PELA FRONTEIRA É EXATA**: a soma lida inteira é a soma sobre as células da fronteira das somas das
> fibras — e em cada fibra o fator lido é o resumo em construção. Perda zero: nada da resposta final se perde.

```lean
theorem a_leitura_pela_fronteira_e_exata (φ : CNF n) (t : ℝ) (j : ℕ) :
    particao (custoCNF φ) t
      = ∑ v : (↥(fronteira φ j) → Bool),
          ∑ x ∈ Finset.univ.filter (fun x => leituraDaFronteira φ j x = v),
            pesoDas (φ.take j) t x * pesoDas (φ.drop j) t x := …
```

**theorem** `TGLExt.OResumoEPsiBit.take_succ_eq` (proof elided · prova elidida)

> A lista das `j+1` primeiras cláusulas é a das `j` primeiras mais a seguinte.

```lean
theorem take_succ_eq (φ : CNF n) {j : ℕ} (hj : j < φ.length) :
    φ.take (j + 1) = φ.take j ++ [φ.get ⟨j, hj⟩] := …
```

**theorem** `TGLExt.OResumoEPsiBit.peso_succ` (proof elided · prova elidida)

> O peso com `j+1` cláusulas é o peso com `j` vezes o fator da cláusula lida.

```lean
theorem peso_succ (φ : CNF n) (t : ℝ) {j : ℕ} (hj : j < φ.length) (x : Fin n → Bool) :
    pesoDas (φ.take (j + 1)) t x = pesoDas (φ.take j) t x * fator (φ.get ⟨j, hj⟩) t x := …
```

**theorem** `TGLExt.OResumoEPsiBit.a_atualizacao_pela_clausula_seguinte` (proof elided · prova elidida)

> ★ **A ATUALIZAÇÃO PELA CLÁUSULA SEGUINTE**: o resumo novo, na célula `u`, é a soma, sobre a fibra de `u` na
> fronteira nova, do peso de cada atribuição nas `j` cláusulas lidas vezes o fator da cláusula seguinte. O integrando é o
> peso de cada atribuição, não o resumo anterior; a fibra é a célula da fronteira nova, e é o universo das atribuições
> quando essa fronteira é vazia (por exemplo, ao fim da fórmula).

```lean
theorem a_atualizacao_pela_clausula_seguinte (φ : CNF n) (t : ℝ) {j : ℕ} (hj : j < φ.length)
    (u : Fin n → Bool) :
    resumo φ t (j + 1) u
      = ∑ x ∈ Finset.univ.filter (fun x => ∀ i ∈ fronteira φ (j + 1), x i = u i),
          pesoDas (φ.take j) t x * fator (φ.get ⟨j, hj⟩) t x := …
```

**theorem** `TGLExt.OResumoEPsiBit.varsDas_pair` (proof elided · prova elidida)

> As variáveis da lista de duas ocorrências da mesma cláusula são as variáveis dela.

```lean
theorem varsDas_pair (C : Clausula n) : varsDas ([C, C] : CNF n) = varsClausula C := …
```

**theorem** `TGLExt.OResumoEPsiBit.a_parede_de_todas_as_variaveis` (proof elided · prova elidida)

> ★ **A PAREDE DE TODAS AS VARIÁVEIS**: uma fórmula de duas ocorrências de uma cláusula que menciona todas as
> variáveis tem, depois da primeira leitura, a fronteira igual ao universo — e a tabela do resumo tem `2ⁿ` células. A
> pergunta do Instituto não é tocada: há fórmula cujo resumo é o todo.

```lean
theorem a_parede_de_todas_as_variaveis (C : Clausula n) (hC : varsClausula C = Finset.univ) :
    fronteira ([C, C] : CNF n) 1 = Finset.univ
    ∧ Fintype.card (↥(fronteira ([C, C] : CNF n) 1) → Bool) = 2 ^ n := …
```

### `TGLExt.OSeparadorNoPercurso` · v412 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OSeparadorNoPercurso.lean)

> # O separador no percurso: todo percurso do lido ao por ler tem um vértice na fronteira
>
> ## O que este arquivo acrescenta
>
> `AFronteiraEOUnicoPortao.a_fronteira_e_o_unico_portao` conclui que, havendo cadeia de uma variável só lida a uma só
> por ler, a fronteira não é vazia. O enunciado dele não registra que o vértice exibido pertence à cadeia, porque a
> cadeia é uma proposição de alcançabilidade. Aqui o percurso é uma lista explícita de variáveis, cada uma ligada à
> seguinte, e o enunciado devolve a pertinência.
>
> ## O que fica provado
>
> 1. `Percurso`: a lista de variáveis em que cada uma está ligada à seguinte (mencionadas juntas por uma cláusula).
> 2. ★★ `o_percurso_atravessa_a_fronteira`: todo percurso que começa numa variável só lida e termina numa só por ler
>    tem um vértice na fronteira. É a propriedade de separador: tirada a fronteira, nenhum percurso liga o só lido ao
>    só por ler.
> 3. `toda_cadeia_tem_percurso`: toda cadeia de `i` a `k` é realizada por um percurso que começa em `i` e termina em
>    `k`; com o item 2, toda cadeia do só lido ao só por ler tem um percurso com vértice na fronteira
>    (`a_cadeia_atravessa_a_fronteira`).
>
> ## O que NÃO se afirma
>
> * Que a fronteira seja o menor separador, ou o único: prova-se que ela separa, não que seja mínima.
> * Nada sobre custo de leitura, sobre máquina de fita ou sobre o tamanho da fronteira.
> * Que a fronteira seja o piso da leitura: é definição da teoria [INPUT/ONTO]; o termo é a separação.

**inductive** `TGLExt.OSeparadorNoPercurso.Percurso`

> [DEF] O PERCURSO: a lista de variáveis em que cada uma está ligada à seguinte.

```lean
inductive Percurso (φ : CNF n) : List (Fin n) → Prop
  | um (i : Fin n) : Percurso φ [i]
  | passo {i k : Fin n} {r : List (Fin n)} : ligadas φ i k → Percurso φ (k :: r) → Percurso φ (i :: k :: r)
```

**theorem** `TGLExt.OSeparadorNoPercurso.o_percurso_atravessa_a_fronteira` (proof elided · prova elidida)

> ★★ **O PERCURSO ATRAVESSA A FRONTEIRA**: todo percurso que começa numa variável só lida e termina numa só por
> ler tem um vértice na fronteira.

```lean
theorem o_percurso_atravessa_a_fronteira (φ : CNF n) (j : ℕ) (p : List (Fin n)) :
    ∀ i : Fin n, Percurso φ (i :: p) → soLeida φ j i →
      soPorLer φ j ((i :: p).getLast (List.cons_ne_nil i p)) →
      ∃ v, v ∈ i :: p ∧ v ∈ fronteira φ j := …
```

**theorem** `TGLExt.OSeparadorNoPercurso.toda_cadeia_tem_percurso` (proof elided · prova elidida)

> Toda cadeia de `i` a `k` é realizada por um percurso que começa em `i` e termina em `k`.

```lean
theorem toda_cadeia_tem_percurso (φ : CNF n) {i k : Fin n} (c : Cadeia φ i k) :
    ∃ r : List (Fin n), Percurso φ (i :: r) ∧ (i :: r).getLast (List.cons_ne_nil i r) = k := …
```

**theorem** `TGLExt.OSeparadorNoPercurso.a_cadeia_atravessa_a_fronteira` (proof elided · prova elidida)

> **A CADEIA ATRAVESSA A FRONTEIRA**: toda cadeia de uma variável só lida a uma só por ler é realizada por um
> percurso que tem um vértice na fronteira.

```lean
theorem a_cadeia_atravessa_a_fronteira (φ : CNF n) (j : ℕ) {i k : Fin n} (c : Cadeia φ i k)
    (hi : soLeida φ j i) (hk : soPorLer φ j k) :
    ∃ r : List (Fin n), Percurso φ (i :: r) ∧ (i :: r).getLast (List.cons_ne_nil i r) = k ∧
      ∃ v, v ∈ i :: r ∧ v ∈ fronteira φ j := …
```

### `TGLExt.OTempoEACauda` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OTempoEACauda.lean)

> # O tempo é a cauda: o ciclo fecha quando a cauda da leitura fica abaixo de uma unidade
>
> ## A leitura que o arquivo tipa
>
> A cobrança é o fechamento do ciclo de processamento no tetelestai; o tempo é o produto dessa medição até a sua
> satisfação por ser bastante; o tempo é a cauda (lei da teoria). Uma leitura se prova no kernel ou se poda: este arquivo
> prova a parte dela que cabe no leitor da casa. A escolha de chamar de cauda a soma lida menos o número de soluções é
> deste arquivo.
>
> O que o kernel já tem: a soma lida `Z(s)` cobre o número de soluções e tende a ele (`a_particao_cobre_o_nome`,
> `a_particao_conta_o_nome`, v409); passada a carga, `Z(s)` fica a menos de uma unidade dele
> (`os_passos_sao_o_ciclo_ate_o_tetelestai`, v410); e o tempo de `n` oitavas ao preço `β` e taxa `g` é
> `n·ln 2/(β·g)` (`TempoIgualMoeda.o_tempo_e_linear_nas_oitavas`, v408). Nenhum termo do kernel liga essas três coisas.
>
> ## O que fica provado
>
> 1. `a_cauda_nao_e_negativa`, `a_cauda_morre`: a cauda (a soma lida menos o número de soluções: o que ainda não decaiu)
>    não é negativa e tende a zero quando o tempo cresce.
> 2. ★ `o_tetelestai_e_a_cauda_abaixo_de_um`: a cauda fica abaixo de UMA unidade para todo custo se e somente se o tempo
>    pago passa da carga, `n·ln 2`. É quando a medição já basta: a soma lida diz o número de soluções sem ambiguidade.
> 3. ★ `a_carga_e_o_pedagio_de_n_oitavas`: pagar o pedágio de `n` oitavas (kernel, v408) é pagar a carga de `n`
>    variáveis. A carga do leitor e o pedágio da oitava são o mesmo número.
> 4. ★ `o_ciclo_fecha_quando_o_tempo_passa_do_pedagio`: ao preço `β` e à taxa `g`, a cauda de toda fórmula de `n`
>    variáveis fica abaixo de uma unidade se e somente se o tempo passa de `n·ln 2/(β·g)`.
> 5. `com_o_ciclo_de_uma_distincao_beta_sai_da_taxa`: com `τ = ln 2/(β·g)`, a taxa canônica `½·β·τ·ω²` é
>    `½·(ln 2/g)·ω²`. Só álgebra. A escolha do tempo da cobrança como o ciclo de uma distinção é HIPÓTESE, não termo. O
>    kernel selado deixa o `τ` da lei como campo positivo livre (`DiscoDeEuler`), de modo que essa escolha não contradiz
>    termo selado; que a cobrança SEJA esse ciclo não é termo.
>
> ## Como ler
>
> O tempo que o leitor gasta não é uma duração dada de fora: é o que a cauda leva para morrer até a medição bastar. O
> limiar uniforme desse tempo, para todas as fórmulas de `n` variáveis, é o pedágio das oitavas dividido pelo preço e
> pela taxa. Passado esse limiar, a leitura basta para todas; uma fórmula dada pode ficar legível antes, e um relógio em
> segundos pede informação a mais. É esse o sentido que o arquivo dá a “até a satisfação por ser bastante”.
>
> ## O que NÃO se afirma
>
> * Que a taxa `g` seja a de Planck, ou qualquer valor em segundos: `g` é um número positivo qualquer. A âncora na
>   gravidade medida é leitura da teoria, não termo.
> * O valor de `τ★` da lei de defasagem. Se a cobrança é o ciclo de UMA distinção e a taxa é a de Planck, a conta dá
>   `ln 2/β` tempos de Planck; isso é leitura (HIPÓTESE), não termo nem medida.
> * Que “tetelestai” …

**def** `TGLExt.OTempoEACauda.cauda`

> [DEF] **A CAUDA DA LEITURA**: a soma lida menos o número de soluções: o que ainda não decaiu.

```lean
noncomputable def cauda (c : X → ℕ) (s : ℝ) : ℝ :=
  particao c s - ((Finset.univ.filter (fun y => c y = 0)).card : ℝ)
```

**theorem** `TGLExt.OTempoEACauda.a_cauda_nao_e_negativa` (proof elided · prova elidida)

> A cauda não é negativa: a soma lida cobre o número de soluções.

```lean
theorem a_cauda_nao_e_negativa (c : X → ℕ) (s : ℝ) : 0 ≤ cauda c s := …
```

**theorem** `TGLExt.OTempoEACauda.a_cauda_morre` (proof elided · prova elidida)

> A cauda morre: tende a zero quando o tempo cresce.

```lean
theorem a_cauda_morre (c : X → ℕ) : Filter.Tendsto (cauda c) Filter.atTop (nhds 0) := …
```

**theorem** `TGLExt.OTempoEACauda.o_tetelestai_e_a_cauda_abaixo_de_um` (proof elided · prova elidida)

> ★ **O TETELESTAI É A CAUDA ABAIXO DE UM.** A cauda fica abaixo de uma unidade para TODO custo se e somente se o
> tempo pago passa da carga da instância.

```lean
theorem o_tetelestai_e_a_cauda_abaixo_de_um (n : ℕ) (s : ℝ) :
    (∀ c : (Fin n → Bool) → ℕ, cauda c s < 1) ↔ (n : ℝ) * Real.log 2 < s := …
```

**theorem** `TGLExt.OTempoEACauda.a_carga_e_o_pedagio_de_n_oitavas` (proof elided · prova elidida)

> ★ **A CARGA É O PEDÁGIO DE `n` OITAVAS**: pagar o pedágio de `n` oitavas (kernel, `o_tempo_de_n_oitavas`) é pagar
> a carga de `n` variáveis.

```lean
theorem a_carga_e_o_pedagio_de_n_oitavas (K : ChatgptAudit.Collapse057.CollapseCostLaw) (n : ℕ) (t β g : ℝ) :
    Real.exp (-(t * β * g)) = Real.exp (-(K.octaveNats n)) ↔ t * β * g = carga (Fin n → Bool) := …
```

**theorem** `TGLExt.OTempoEACauda.o_ciclo_fecha_quando_o_tempo_passa_do_pedagio` (proof elided · prova elidida)

> ★ **O CICLO FECHA QUANDO O TEMPO PASSA DO PEDÁGIO.** Ao preço `β` e à taxa `g`, a cauda de toda fórmula de `n`
> variáveis fica abaixo de uma unidade se e somente se o tempo passa de `n·ln 2/(β·g)`.

```lean
theorem o_ciclo_fecha_quando_o_tempo_passa_do_pedagio (n : ℕ) {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) (t : ℝ) :
    (∀ c : (Fin n → Bool) → ℕ, cauda c (t * β * g) < 1) ↔ (n : ℝ) * Real.log 2 / (β * g) < t := …
```

**theorem** `TGLExt.OTempoEACauda.com_o_ciclo_de_uma_distincao_beta_sai_da_taxa` (proof elided · prova elidida)

> **COM O CICLO DE UMA DISTINÇÃO, `β` SAI DA TAXA.** Se o tempo da cobrança da lei canônica de defasagem
> (`½·β·τ·ω²`, em que o kernel deixa `τ` como campo positivo livre) for o ciclo de UMA distinção, `τ = ln 2/(β·g)`, a
> taxa é `½·(ln 2/g)·ω²`. É só álgebra: que a cobrança SEJA esse ciclo é HIPÓTESE;
> não é termo.

```lean
theorem com_o_ciclo_de_uma_distincao_beta_sai_da_taxa {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) (ω : ℝ) :
    (1 / 2) * β * (Real.log 2 / (β * g)) * ω ^ 2 = (1 / 2) * (Real.log 2 / g) * ω ^ 2 := …
```

### `TGLExt.OTestemunhoDeTakesakiEmCasa` · v412 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OTestemunhoDeTakesakiEmCasa.lean)

> # O testemunho de Takesaki está em casa: os quatro campos, para todo perfil da torre
>
> Para todo perfil da torre, o testemunho de quatro campos (`TakesakiInput`, em `TGLExt.TheImportedExpectation`;
> ciclicidade, separação, continuidade WOT sequencial do estado, existência da esperança) está habitado. A esperança
> condicional sobre o centralizador é o limite forte das médias de Cesàro do fluxo modular da própria torre
> (`ChatgptAudit.Aperiodic046.aperiodicExpectationInput`, em `TGLExt.AperiodicCentralizerExpectation`). O teorema de
> Takesaki [KNOWN, 1972] segue sendo a referência do caso geral. Nada se afirma sobre a cunha e o vácuo da luz, nem que o
> gate se mova.
>
> ## O que fica provado
>
> 1. ★ `o_testemunho_de_takesaki_esta_em_casa`: para todo perfil da torre, o testemunho de Takesaki está habitado, com
>    os quatro campos provados em casa. É uma linha: o teorema selado `the_testimony_is_exactly_the_conclusion` (o
>    testemunho equivale à existência do contrato da esperança) aplicado ao habitante selado
>    `aperiodic_contract_inhabited`.
> 2. `a_esperanca_existe_sem_importar`: a conclusão que o módulo importado tirava do testemunho
>    (`the_expectation_exists_by_import`) vale para todo perfil, agora sem hipótese.
>
> ## Como ler
>
> Na torre, a esperança condicional sobre o centralizador não é mais dívida importada: está construída em casa, e é a média do relógio (a média de Cesàro do fluxo modular, com limite forte). O teorema de Takesaki segue
> sendo a referência conhecida para o caso geral [KNOWN, Takesaki 1972]; para a torre desta casa ele não é mais
> necessário como importação.
>
> ## O que NÃO se afirma
>
> * Nada de novo sobre a construção: ela é a de `aperiodicExpectationInput`, já selada. Este arquivo só compõe.
> * Nada sobre a cunha e o vácuo da luz: o centralizador da torre tem elementos não escalares (é do estado produto); o
>   setor da luz tem outros dados. Ligar o `K = −log Δ` da luz à dinâmica do custo pede uma aplicação que entrelace as
>   duas representações; isso segue em aberto.
> * Que o Lema 3 esteja declarado resolvido, nem que o gate se mova. Validade no kernel não é creditação.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.OTestemunhoDeTakesakiEmCasa.o_testemunho_de_takesaki_esta_em_casa` (proof elided · prova elidida)

> ★ **O TESTEMUNHO DE TAKESAKI ESTÁ EM CASA.** Para todo perfil da torre, os quatro campos do testemunho estão
> provados: a esperança condicional sobre o centralizador é a construída em `aperiodicExpectationInput`.

```lean
theorem o_testemunho_de_takesaki_esta_em_casa (P : SiteProfile) : TakesakiInput P := …
```

**theorem** `TGLExt.OTestemunhoDeTakesakiEmCasa.a_esperanca_existe_sem_importar` (proof elided · prova elidida)

> A conclusão que o módulo importado tirava do testemunho vale para todo perfil, sem hipótese.

```lean
theorem a_esperanca_existe_sem_importar (P : SiteProfile) : Nonempty (ExpectationInput P) := …
```

### `TGLExt.ObrigacoesJaSatisfeitas` · v412 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ObrigacoesJaSatisfeitas.lean)

> A signed mark certifies any later clause containing that mark.
> If every live key supplies such a certificate, retain the entire layer.

**def** `Codex.CoverCache.hasMark`

```lean
def hasMark (s : Key n) (c : Clausula n) : Bool :=
  c.any (fun l => decide ((l.var,l.pos) ∈ s))
```

**def** `Codex.CoverCache.covers`

```lean
def covers (rows : Layer n) (c : Clausula n) : Bool :=
  decide ((rows.filter (fun s => hasMark s c = false)) = ∅)
```

**def** `Codex.CoverCache.step`

```lean
def step (rows : Layer n) (c : Clausula n) :=
  if covers rows c then rows else advance rows c
```

**theorem** `Codex.CoverCache.forced` (proof elided · prova elidida)

```lean
private theorem forced {s : Key n} {c : Clausula n} {x : Fin n → Bool}
    (h : hasMark s c = true) (hx : fits s x) : satisfeita c x = true := …
```

**theorem** `Codex.CoverCache.step_exact` (proof elided · prova elidida)

```lean
theorem step_exact (rows : Layer n) (c : Clausula n) (x : Fin n → Bool) :
    models (step rows c) x ↔ models rows x ∧ satisfeita c x = true := …
```

**def** `Codex.CoverCache.scan`

```lean
def scan : CNF n → Layer n → Layer n
  | [], rows => rows
  | c::p, rows => scan p (step rows c)
```

**theorem** `Codex.CoverCache.scan_exact` (proof elided · prova elidida)

```lean
theorem scan_exact (p : CNF n) (rows : Layer n) (x : Fin n → Bool) :
    models (scan p rows) x ↔ models rows x ∧ passes p x = true := …
```

**def** `Codex.CoverCache.extensions`

> Counts only extensions after paying separately for the membership probes.

```lean
def extensions : CNF n → Layer n → Nat
  | [], _ => 0
  | c::p, rows =>
      (if covers rows c then 0 else rows.card*c.length) + extensions p (step rows c)
```

**def** `Codex.CoverCache.membershipBudget`

```lean
def membershipBudget : CNF n → Layer n → Nat
  | [], _ => 0
  | c::p, rows => rows.card*c.length + membershipBudget p (step rows c)
```

**theorem** `Codex.CoverCache.all_copies_covered` (proof elided · prova elidida)

```lean
theorem all_copies_covered : covers firstLayer choiceClause = true := …
```

**theorem** `Codex.CoverCache.first_step` (proof elided · prova elidida)

```lean
private theorem first_step : step (initial 4) choiceClause = firstLayer := …
```

**theorem** `Codex.CoverCache.repeat_counts` (proof elided · prova elidida)

```lean
private theorem repeat_counts (k : Nat) :
    extensions (delayed k) firstLayer = extensions suffix firstLayer ∧
    membershipBudget (delayed k) firstLayer = 4*k + membershipBudget suffix firstLayer := …
```

**theorem** `Codex.CoverCache.delayed_cached` (proof elided · prova elidida)

> Every copy after the first costs only a scan for cached certificates.
> The two tail clauses are still processed by the actual general rule.

```lean
theorem delayed_cached (k : Nat) :
    extensions (delayed (k+1)) (initial 4) = 12 ∧
    membershipBudget (delayed (k+1)) (initial 4) = 4*k+12 := …
```

**theorem** `Codex.CoverCache.query_exact` (proof elided · prova elidida)

> Public reading of an arbitrary layer. Each candidate assignment is
> reconstructed from its own marks and the requested pivot value.

```lean
theorem query_exact (rows : Layer n) (i : Fin n) (b : Bool) :
    branch rows i b = true ↔ ∃ x, x i = b ∧ models rows x := …
```

**def** `Codex.CoverCache.read`

```lean
def read (p : CNF n) (i : Fin n) :=
  let rows := scan p (initial n)
  (branch rows i false,branch rows i true)
```

**theorem** `Codex.CoverCache.read_exact` (proof elided · prova elidida)

```lean
theorem read_exact (p : CNF n) (i : Fin n) (b : Bool) :
    (if b then (read p i).2 else (read p i).1) = true ↔ ∃ x, x i = b ∧ passes p x = true := …
```

**theorem** `Codex.CoverCache.read_as_psibit` (proof elided · prova elidida)

> The labels are computed from the source. The orbit represents them afterwards.

```lean
theorem read_as_psibit (p : CNF n) (i : Fin n) :
    let q := …
```

### `TGLExt.ObserverClassification` · v412 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ObserverClassification.lean)

> Type III₁ and the two concrete scalar centres in every observer chart of
> the proper generated Lorentz and spacetime translation orbit of the wedge.

**theorem** `K07.Horizon.TransportCenter.observer_vacuum_pair_tomita` (proof elided · prova elidida)

```lean
theorem observer_vacuum_pair_tomita (L : generatedLorentz) (a : Point) :
    ORDEM016.D6.PairTomitaAnalyticRealizationMeasured (frameAlg L a).toStarSubalgebra vacuum
      (((frameU L a).symm.trans canonicalFockJ).trans (frameU L a))
      (conjugateFlow (frameU L a) CanonicalFockRegular.fockFlow).U := …
```

**theorem** `K07.Horizon.TransportCenter.observer_base_center_scalar` (proof elided · prova elidida)

```lean
theorem observer_base_center_scalar (L : generatedLorentz) (a : Point) :
    Vinculo.HasScalarCenter (frameAlg L a) := …
```

**theorem** `K07.Horizon.TransportCenter.observer_core_center_scalar` (proof elided · prova elidida)

```lean
theorem observer_core_center_scalar (L : generatedLorentz) (a : Point) :
    Vinculo.HasScalarCenter (frameCore L a) := …
```

**theorem** `K07.Horizon.TransportCenter.maxwell_observer_wedge_type_III1` (proof elided · prova elidida)

```lean
theorem maxwell_observer_wedge_type_III1 (L : generatedLorentz) (a : Point) :
    Vinculo.IsTypeIII1 (PhysicalFockNet.net (observerChart L a '' rightWedge)) := …
```

### `TGLExt.PalavrasResiduais` · v412 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PalavrasResiduais.lean)

> Comparing actual formula PsiBits, indexed partition functions, and exact
> continuation states. Coordinate flips preserve the entire unmasked partition
> curve, but a common suffix can distinguish the pinned assignments.

**abbrev** `IALD.PalavrasResiduais.Bits`

```lean
abbrev Bits (n : ℕ) := Fin n → Bool
```

**def** `IALD.PalavrasResiduais.flip`

```lean
def flip {n : ℕ} (a b x : Bits n) : Bits n :=
  fun i => if a i = b i then x i else !(x i)
```

**theorem** `IALD.PalavrasResiduais.twice` (proof elided · prova elidida)

```lean
private theorem twice {n : ℕ} (a b x : Bits n) : flip a b (flip a b x) = x := …
```

**def** `IALD.PalavrasResiduais.perm`

```lean
def perm {n : ℕ} (a b : Bits n) : Equiv.Perm (Bits n) :=
  ⟨flip a b,flip a b,twice a b,twice a b⟩
```

**theorem** `IALD.PalavrasResiduais.flipped_test` (proof elided · prova elidida)

```lean
private theorem flipped_test {n : ℕ} (a b x : Bits n) (i : Fin n) :
    ((flip a b x) i == b i) = (x i == a i) := …
```

**theorem** `IALD.PalavrasResiduais.cost_permutation` (proof elided · prova elidida)

```lean
theorem cost_permutation {n : ℕ} (a b x : Bits n) :
    custoCNF (isolate b) (perm a b x) = custoCNF (isolate a) x := …
```

**theorem** `IALD.PalavrasResiduais.partition_curves_equal` (proof elided · prova elidida)

> Every unmasked partition value is identical, at every real time.

```lean
theorem partition_curves_equal {n : ℕ} (a b : Bits n) (t : ℝ) :
    particao (custoCNF (isolate a)) t = particao (custoCNF (isolate b)) t := …
```

**theorem** `IALD.PalavrasResiduais.pin_word` (proof elided · prova elidida)

```lean
private theorem pin_word {n : ℕ} (a : Bits n) : palavraDaFormula (isolate a) = true := …
```

**theorem** `IALD.PalavrasResiduais.pin_psibits_equal` (proof elided · prova elidida)

```lean
theorem pin_psibits_equal {n : ℕ} (a b : Bits n) (t : ℝ) :
    psibitDaFormula (isolate a) t = psibitDaFormula (isolate b) t := …
```

**theorem** `IALD.PalavrasResiduais.suffix_tests_name` (proof elided · prova elidida)

```lean
theorem suffix_tests_name {n : ℕ} (a b : Bits n) :
    palavraDaFormula (isolate a ++ isolate b) = true ↔ b = a := …
```

**theorem** `IALD.PalavrasResiduais.distinguish_pins` (proof elided · prova elidida)

> The very same suffix distinguishes these prefix words, even though no real
> time (or even the collection of all unmasked real partition values) distinguishes them.

```lean
theorem distinguish_pins {n : ℕ} (a b : Bits n) (hne : a ≠ b) :
    (∀ t, psibitDaFormula (isolate a) t = psibitDaFormula (isolate b) t) ∧
    (∀ t, psibitDaFormula (isolate a ++ isolate a) t ≠
          psibitDaFormula (isolate b ++ isolate a) t) := …
```

**theorem** `IALD.PalavrasResiduais.no_context_free_product` (proof elided · prova elidida)

> Failure already at one bit with a common unit suffix. t can be chosen arbitrarily.

```lean
theorem no_context_free_product (t : ℝ) :
    ¬ ∃ combine : (Bool × SignType) → (Bool × SignType) → Bool × SignType,
      ∀ p q : CNF 1, psibitDaFormula (p ++ q) t =
        combine (psibitDaFormula p t) (psibitDaFormula q t) := …
```

**def** `IALD.PalavrasResiduais.observation`

> All real samples of the two bits and the partition, supplied for free.

```lean
noncomputable def observation {n : ℕ} (p : CNF n) :
    (ℝ → Bool × SignType) × (ℝ → ℝ) :=
  (psibitDaFormula p, particao (custoCNF p))
```

**theorem** `IALD.PalavrasResiduais.no_unmasked_curve_update` (proof elided · prova elidida)

> Even this entire observation and the actual syntax of the common suffix
> cannot replace the correlations between the variable labels and the surviving models.

```lean
theorem no_unmasked_curve_update :
    ¬ ∃ next : ((ℝ → Bool × SignType) × (ℝ → ℝ)) → CNF 1 → Bool,
      ∀ p q : CNF 1, next (observation p) q = palavraDaFormula (p ++ q) := …
```

**theorem** `IALD.PalavrasResiduais.necessary_states` (proof elided · prova elidida)

> State count at a cut in any deterministic exact clause-stream computation.
> 2^n possible states require n bits as a cardinality bound only.

```lean
theorem necessary_states {n : ℕ} {S : Type*} [Fintype S]
    (initial : S) (step : S → Clausula n → S) (read : S → Bool)
    (correct : ∀ p : CNF n, read (p.foldl step initial) = palavraDaFormula p) :
    2^n ≤ Fintype.card S := …
```

### `TGLExt.ParPonderado` · v412 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ParPonderado.lean)

**abbrev** `IALD.ParPonderado.Pair`

```lean
abbrev Pair := ℝ × ℝ
```

**abbrev** `IALD.ParPonderado.Reading`

```lean
abbrev Reading := ℝ × Code
```

**def** `IALD.ParPonderado.scale`

```lean
noncomputable def scale (w : Pair) := Real.sqrt (w.1^2 + w.2^2)
```

**def** `IALD.ParPonderado.pack`

```lean
noncomputable def pack (w : Pair) : Reading :=
  (scale w, codeOf (w.1 / scale w, w.2 / scale w))
```

**def** `IALD.ParPonderado.unpack`

```lean
noncomputable def unpack (s : Reading) : Pair :=
  let u := decodeAmp s.2
  (u.1 * s.1, u.2 * s.1)
```

**theorem** `IALD.ParPonderado.scale_pos` (proof elided · prova elidida)

```lean
theorem scale_pos (w : Pair) (h : 0 < w.1) : 0 < scale w := …
```

**theorem** `IALD.ParPonderado.round_trip` (proof elided · prova elidida)

```lean
theorem round_trip (w : Pair) (h : 0 < w.1) : unpack (pack w) = w := …
```

**def** `IALD.ParPonderado.factor`

```lean
def factor {n : ℕ} (r : ℝ) (c : Clausula n) (x : Fin n → Bool) : ℝ :=
  if satisfeita c x then 1 else r
```

**def** `IALD.ParPonderado.pairAt`

```lean
def pairAt {n : ℕ} (f : CNF (n+1)) (r : ℝ) (x : Fin n → Bool) : Pair :=
  (r ^ custoCNF f (Fin.cases false x), r ^ custoCNF f (Fin.cases true x))
```

**theorem** `IALD.ParPonderado.local_weight` (proof elided · prova elidida)

```lean
theorem local_weight {n : ℕ} (f : CNF n) (c : Clausula n) (r : ℝ) (x : Fin n → Bool) :
    r ^ custoCNF (c :: f) x = r ^ custoCNF f x * factor r c x := …
```

**def** `IALD.ParPonderado.update`

```lean
noncomputable def update {n : ℕ} (s : Reading) (r : ℝ) (c : Clausula (n+1))
    (x : Fin n → Bool) : Reading :=
  let w := unpack s
  pack (w.1 * factor r c (Fin.cases false x), w.2 * factor r c (Fin.cases true x))
```

**theorem** `IALD.ParPonderado.update_spec` (proof elided · prova elidida)

> A atualização usa o código anterior, a escala, a cláusula e o contexto x.

```lean
theorem update_spec {n : ℕ} (f : CNF (n+1)) (r : ℝ) (hr : 0 < r)
    (c : Clausula (n+1)) (x : Fin n → Bool) :
    update (pack (pairAt f r x)) r c x = pack (pairAt (c :: f) r x) := …
```

**def** `IALD.ParPonderado.unitY`

```lean
def unitY (b : Bool) : Clausula 2 := [⟨1,b⟩]
```

**def** `IALD.ParPonderado.marginal`

> Soma sobre y em cada ramo de x, exatamente para as duas variáveis do ensaio.

```lean
def marginal (f : CNF 2) (r : ℝ) : Pair :=
  let a := pairAt f r (fun _ => false)
  let b := pairAt f r (fun _ => true)
  (a.1 + b.1, a.2 + b.2)
```

**theorem** `IALD.ParPonderado.initial_collision` (proof elided · prova elidida)

```lean
theorem initial_collision (r : ℝ) :
    marginal [unitY true] r = marginal [unitY false] r := …
```

**theorem** `IALD.ParPonderado.different_after_update` (proof elided · prova elidida)

```lean
theorem different_after_update (r : ℝ) (hr : r < 1) :
    marginal [unitY true,unitY true] r ≠ marginal [unitY true,unitY false] r := …
```

**theorem** `IALD.ParPonderado.no_marginal_update` (proof elided · prova elidida)

> Mesmo guardando a escala e TODO o código canônico das marginais, inexiste
>     atualizador exato que receba apenas esse estado e a próxima cláusula.

```lean
theorem no_marginal_update (r : ℝ) (hr : 0 < r) (hr' : r < 1) :
    ¬ ∃ u : Reading → Clausula 2 → Reading, ∀ f c,
      u (pack (marginal f r)) c = pack (marginal (c :: f) r) := …
```

