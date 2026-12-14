<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 125 of 138 · parte 125 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_124.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_126.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.AMedidaDaHipoteseDaMontagem` · v415 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMedidaDaHipoteseDaMontagem.lean)

> # A medida da hipótese da montagem
>
> ## O que é
>
> A hipótese nomeada dos dois teoremas da montagem (`AMontagemFinal.o_processo_da_tensao_ecoa` e
> `AMontagemFinal.o_processo_completo_ecoa`), escrita como proposição (`HipoteseDaMontagem`) e medida numa fórmula pequena
> e satisfazível.
>
> ## O que fica provado [REAL]
>
> 1. `HipoteseDaMontagem` [DEF]: para todo espectro S, todo ponto w que o serve, toda cláusula C da fórmula que w falha e toda
>    literal l de C que é retorno útil e que o campo não condena, existe uma solução que serve S e a equação de l. É a
>    hipótese dos dois teoremas da montagem, palavra por palavra.
> 2. `phiMontagem` [DEF]: a fórmula de quatro variáveis (x₀ ∨ x₁) ∧ (¬x₀ ∨ x₂ ∨ x₃) ∧ (¬x₀ ∨ x₂ ∨ ¬x₃) ∧ (¬x₀ ∨ ¬x₂ ∨ x₃) ∧
>    (¬x₀ ∨ ¬x₂ ∨ ¬x₃).
> 3. `phiMontagem_satisfazivel`: ela tem solução (x₀ falso, x₁ verdadeiro).
> 4. `a_literal_x0_nao_e_condenada`: no espectro vazio, o campo não condena a literal x₀ da primeira cláusula; registrar x₀ e
>    fazer a propagação não deixa cláusula com uma literal só nem cláusula toda proibida.
> 5. `nenhuma_solucao_tem_x0`: nenhuma solução de `phiMontagem` tem x₀ verdadeiro.
> 6. ★★ `a_hipotese_da_montagem_falha`: `HipoteseDaMontagem phiMontagem` é falsa; para essa fórmula satisfazível, os dois
>    teoremas da montagem valem no vazio.
> 7. ★★ `o_processo_da_tensao_cala_na_formula_da_medida` e `o_processo_da_tensao_cala_com_mais_combustivel`: partindo do
>    ponto com todas as variáveis falsas, o processo da tensão responde com silêncio nessa fórmula satisfazível, com o
>    combustível n + 1 dos teoremas da montagem e com combustível 50.
> 8. ★★ `phiMontagem3_satisfazivel` e `o_processo_da_tensao_cala_em_tres_variaveis`: a variante de três variáveis,
>    (x₀ ∨ x₁) e as quatro cláusulas (¬x₀ ∨ ±x₁ ∨ ±x₂), tem solução, e nela o processo da tensão responde com silêncio, com o
>    combustível n + 1.
>
> ## O que NÃO se afirma
>
> * Nada sobre fórmulas em geral, nem sobre a máquina de Turing.
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AMedidaDaHipoteseDaMontagem.HipoteseDaMontagem`

> [DEF] A hipótese nomeada dos dois teoremas da montagem, como proposição.

```lean
def HipoteseDaMontagem {n : ℕ} (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
    serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
    retornoUtil S l = true → condenadaNoCampo φ S l = false →
    ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧
      serveEq y (mascaraDeLiteral l, valorDeLiteral l)
```

**def** `TGLExt.AMedidaDaHipoteseDaMontagem.phiMontagem`

> [DEF] A fórmula da medida: (x₀ ∨ x₁) e as quatro cláusulas (¬x₀ ∨ ±x₂ ∨ ±x₃), que juntas impedem x₀ sem que nenhuma fique
> com uma literal só.

```lean
def phiMontagem : CNF 4 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨2, true⟩, ⟨3, true⟩],
   [⟨0, false⟩, ⟨2, true⟩, ⟨3, false⟩],
   [⟨0, false⟩, ⟨2, false⟩, ⟨3, true⟩],
   [⟨0, false⟩, ⟨2, false⟩, ⟨3, false⟩]]
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.phiMontagem_satisfazivel` (proof elided · prova elidida)

> A fórmula da medida tem solução: x₀ falso, x₁ verdadeiro.

```lean
theorem phiMontagem_satisfazivel : ∃ y : Fin 4 → Bool, custoCNF phiMontagem y = 0 := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.a_literal_x0_nao_e_condenada` (proof elided · prova elidida)

> No espectro vazio, o campo não condena a literal x₀.

```lean
theorem a_literal_x0_nao_e_condenada : condenadaNoCampo phiMontagem [] ⟨0, true⟩ = false := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.a_literal_x0_e_retorno_util` (proof elided · prova elidida)

> No espectro vazio, a literal x₀ é retorno útil.

```lean
theorem a_literal_x0_e_retorno_util : retornoUtil ([] : Espectro2 4) ⟨0, true⟩ = true := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.nenhuma_solucao_tem_x0` (proof elided · prova elidida)

> Nenhuma solução da fórmula da medida tem x₀ verdadeiro.

```lean
theorem nenhuma_solucao_tem_x0 : ∀ y : Fin 4 → Bool, custoCNF phiMontagem y = 0 → y 0 = false := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.a_hipotese_da_montagem_falha` (proof elided · prova elidida)

> ★★ A hipótese da montagem é falsa para a fórmula da medida, que é satisfazível.

```lean
theorem a_hipotese_da_montagem_falha : ¬ HipoteseDaMontagem phiMontagem := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.o_processo_da_tensao_cala_na_formula_da_medida` (proof elided · prova elidida)

> ★★ Partindo do ponto com todas as variáveis falsas, o processo da tensão responde com silêncio na fórmula da medida, com o
> combustível n + 1 = 5 dos teoremas da montagem.

```lean
theorem o_processo_da_tensao_cala_na_formula_da_medida :
    (processoDaTensao phiMontagem 5 (fun _ => false)).1.isSome = false := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.o_processo_da_tensao_cala_com_mais_combustivel` (proof elided · prova elidida)

> ★★ O mesmo silêncio com combustível 50.

```lean
theorem o_processo_da_tensao_cala_com_mais_combustivel :
    (processoDaTensao phiMontagem 50 (fun _ => false)).1.isSome = false := …
```

**def** `TGLExt.AMedidaDaHipoteseDaMontagem.phiMontagem3`

> [DEF] A variante de três variáveis: (x₀ ∨ x₁) e as quatro cláusulas (¬x₀ ∨ ±x₁ ∨ ±x₂).

```lean
def phiMontagem3 : CNF 3 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩]]
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.phiMontagem3_satisfazivel` (proof elided · prova elidida)

> A variante de três variáveis tem solução: x₀ falso, x₁ verdadeiro, x₂ falso.

```lean
theorem phiMontagem3_satisfazivel : ∃ y : Fin 3 → Bool, custoCNF phiMontagem3 y = 0 := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDaMontagem.o_processo_da_tensao_cala_em_tres_variaveis` (proof elided · prova elidida)

> ★★ Em três variáveis, partindo do ponto com todas as variáveis falsas, o processo da tensão responde com silêncio na
> variante, com o combustível n + 1 = 4 dos teoremas da montagem.

```lean
theorem o_processo_da_tensao_cala_em_tres_variaveis :
    (processoDaTensao phiMontagem3 4 (fun _ => false)).1.isSome = false := …
```

### `TGLExt.AMedidaDaHipoteseDoLaco` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMedidaDaHipoteseDoLaco.lean)

> # As hipóteses nomeadas do laço final, medidas
>
> ## O que é
>
> Os teoremas do laço final dizem algo sobre uma fórmula só quando a hipótese nomeada que tomam vale para ela. Este módulo
> mede as duas formas dessa hipótese: a da morte sadia (`hgates` em `ACompletude.o_laco_preserva_a_luz`,
> `AFechamentoFinal.o_fechamento` e `ACompletudeFinal.a_completude_final`) e a da morte útil (`hgates` em
> `OFechoDoArco.o_laco_preserva_a_luz_util` e `OFechoDoArco.o_fecho_do_arco`).
>
> ## O que fica provado [REAL]
>
> 1. `phiUm_satisfazivel`: a fórmula `x₀ ∨ x₁` (`AMorteUtil.phiUm`) tem um ponto de custo zero.
> 2. ★ `a_hipotese_do_laco_falha_em_uma_clausula`: a hipótese da morte sadia é falsa para `x₀ ∨ x₁`. No ponto (F, F) a
>    única cláusula está sem par; o eixo da morte é o das duas variáveis, fora do span da lista vazia; e a morte com a
>    paridade oposta à do ponto não é sadia, porque (V, F) e (V, V) são soluções de paridades diferentes nesse eixo.
> 3. ★ `a_hipotese_util_do_laco_e_insatisfazivel`: a hipótese da morte útil é falsa para toda fórmula que tenha um ponto
>    de custo não nulo cujo eixo de morte não é o eixo apagado. Ela quantifica sobre todo espectro, inclusive o de uma
>    equação de eixo apagado e valor 1, que nenhum ponto serve; o eixo da morte não está no span desse espectro, e a morte
>    útil pede um ponto que o sirva.
> 4. `a_hipotese_util_falha_em_uma_clausula`: em particular, para `x₀ ∨ x₁`.
>
> ## O que NÃO se afirma
>
> * Nada aqui falsifica o laço final: os teoremas que tomam essas hipóteses continuam válidos; para as fórmulas acima eles
>   valem no vazio.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AMedidaDaHipoteseDoLaco.phiUm_satisfazivel` (proof elided · prova elidida)

> A fórmula `x₀ ∨ x₁` tem um ponto de custo zero.

```lean
theorem phiUm_satisfazivel : ∃ x : Fin 2 → Bool, custoCNF phiUm x = 0 := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDoLaco.a_hipotese_do_laco_falha_em_uma_clausula` (proof elided · prova elidida)

> ★ A hipótese da morte sadia, com o enunciado de `ACompletude.o_laco_preserva_a_luz`, é falsa para a fórmula
> `x₀ ∨ x₁`.

```lean
theorem a_hipotese_do_laco_falha_em_uma_clausula :
    ¬ (∀ (S : Espectro2 2) (w : Fin 2 → Bool),
        custoCNF phiUm w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe phiUm w) = true) →
        morteSadia phiUm S (eixoDaMorteDe phiUm w) (paridade2 w (eixoDaMorteDe phiUm w) + 1)) := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDoLaco.xorComb_de_apagados` (proof elided · prova elidida)

> O xor de uma lista de eixos apagados é o eixo apagado.

```lean
theorem xorComb_de_apagados {n : ℕ} :
    ∀ sub : List (Fin n → Bool), (∀ x ∈ sub, x = fun _ => false) → xorComb sub = fun _ => false := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDoLaco.a_hipotese_util_do_laco_e_insatisfazivel` (proof elided · prova elidida)

> ★ A hipótese da morte útil, com o enunciado de `OFechoDoArco.o_fecho_do_arco`, é falsa para toda fórmula que tenha
> um ponto de custo não nulo cujo eixo de morte não é o eixo apagado.

```lean
theorem a_hipotese_util_do_laco_e_insatisfazivel {n : ℕ} (φ : CNF n) (w₀ : Fin n → Bool)
    (hw₀ : custoCNF φ w₀ ≠ 0) (ha : eixoDaMorteDe φ w₀ ≠ fun _ => false) :
    ¬ (∀ (S : Espectro2 n) (w : Fin n → Bool),
        custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
        morteUtil φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1)) := …
```

**theorem** `TGLExt.AMedidaDaHipoteseDoLaco.a_hipotese_util_falha_em_uma_clausula` (proof elided · prova elidida)

> Em particular, a hipótese da morte útil é falsa para `x₀ ∨ x₁`.

```lean
theorem a_hipotese_util_falha_em_uma_clausula :
    ¬ (∀ (S : Espectro2 2) (w : Fin 2 → Bool),
        custoCNF phiUm w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe phiUm w) = true) →
        morteUtil phiUm S (eixoDaMorteDe phiUm w) (paridade2 w (eixoDaMorteDe phiUm w) + 1)) := …
```

### `TGLExt.AMedidaDaPonteDoDecisor` · v415 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMedidaDaPonteDoDecisor.lean)

> # A medida da hipótese da ponte do decisor
>
> ## O que é
>
> A ponte do decisor (`APonteDoDecisor.o_processo_e_o_alvo_se_correspondem`) e a montagem do laço da tensão mínima
> (`AContagemDaTensaoMinima.o_processo_minimo_completo_ecoa`) têm a mesma hipótese nomeada `hgate`. Esta pedra mostra que essa
> hipótese é exatamente `HipoteseDaMontagem` (a de `AMontagemFinal`), sem conversão, e a mede em duas fórmulas satisfazíveis: a
> de três variáveis do contraexemplo (`ATensaoMinima.phiCE`) e a da armadilha do empate (`OMapaDosMuros.phiTrap`).
>
> ## O que fica provado [REAL]
>
> 1. ★ `a_ponte_vale_sob_a_hipotese_da_montagem` e `a_montagem_minima_vale_sob_a_hipotese_da_montagem`: os dois teoremas
>    aplicam-se a toda fórmula que satisfaz `HipoteseDaMontagem`; a hipótese deles é essa proposição, por definição.
> 2. ★★ `a_hipotese_falha_no_contraexemplo`: a hipótese é falsa em `phiCE`, que tem solução. A literal x₀ da cláusula
>    (x₀ ∨ x₁) é retornável e não é condenada pelo campo no espectro vazio, e nenhuma solução tem x₀ verdadeiro.
> 3. ★★ `a_regra_minima_ecoa_onde_a_hipotese_falha`: em `phiCE` o processo da tensão mínima responde com a solução, e a
>    hipótese é falsa. A hipótese não descreve a regra da tensão mínima: ela pede que toda literal limpa leve a uma solução,
>    qualquer que seja a regra de escolha.
> 4. ★★ `a_hipotese_falha_na_armadilha`: a hipótese é falsa em `phiTrap`, que tem solução; nela o processo da tensão mínima
>    responde com silêncio (`OMapaDosMuros.a_medida_a_tensao_minima_e_refutada_pela_armadilha`).
>
> ## O que NÃO se afirma
>
> * Que a ponte do decisor ou a montagem estejam erradas: são implicações corretas; a hipótese delas é que é falsa nas
>   fórmulas medidas.
> * Nada sobre o laço com a poda (`APodaFechaOContorno`), que não usa esta hipótese.
> * Que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AMedidaDaPonteDoDecisor.a_ponte_vale_sob_a_hipotese_da_montagem` (proof elided · prova elidida)

> ★ A ponte do decisor vale sob a hipótese da montagem: a hipótese dela é `HipoteseDaMontagem`, por definição.

```lean
theorem a_ponte_vale_sob_a_hipotese_da_montagem {n : ℕ} (φ : CNF n) (h : HipoteseDaMontagem φ) :
    (processoDaTensaoMinima φ (n + 1) (fun _ => false)).1.isSome = true ↔ satNaFitaLocal (aFormulaNaFita φ) := …
```

**theorem** `TGLExt.AMedidaDaPonteDoDecisor.a_montagem_minima_vale_sob_a_hipotese_da_montagem` (proof elided · prova elidida)

> ★ A montagem do laço da tensão mínima vale sob a mesma hipótese.

```lean
theorem a_montagem_minima_vale_sob_a_hipotese_da_montagem {n : ℕ} (φ : CNF n) (h : HipoteseDaMontagem φ)
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0) :
    (processoDaTensaoMinima φ (n + 1) (fun _ => false)).1.isSome = true := …
```

**theorem** `TGLExt.AMedidaDaPonteDoDecisor.nenhuma_solucao_do_contraexemplo_tem_x0` (proof elided · prova elidida)

> Nenhuma solução de `phiCE` tem x₀ verdadeiro.

```lean
theorem nenhuma_solucao_do_contraexemplo_tem_x0 : ∀ y : Fin 3 → Bool, custoCNF phiCE y = 0 → y 0 = false := …
```

**theorem** `TGLExt.AMedidaDaPonteDoDecisor.a_hipotese_falha_no_contraexemplo` (proof elided · prova elidida)

> ★★ A hipótese da montagem é falsa em `phiCE`, que tem solução.

```lean
theorem a_hipotese_falha_no_contraexemplo : ¬ HipoteseDaMontagem phiCE := …
```

**theorem** `TGLExt.AMedidaDaPonteDoDecisor.a_regra_minima_ecoa_onde_a_hipotese_falha` (proof elided · prova elidida)

> ★★ Em `phiCE` o processo da tensão mínima responde com a solução (falso, verdadeiro, falso), e a hipótese da montagem
> é falsa.

```lean
theorem a_regra_minima_ecoa_onde_a_hipotese_falha :
    (processoDaTensaoMinima phiCE 5 (fun _ => false)).1 = some (fun i => decide (i = 1))
    ∧ ¬ HipoteseDaMontagem phiCE := …
```

**theorem** `TGLExt.AMedidaDaPonteDoDecisor.nenhuma_solucao_da_armadilha_tem_x0` (proof elided · prova elidida)

> Nenhuma solução de `phiTrap` tem x₀ verdadeiro.

```lean
theorem nenhuma_solucao_da_armadilha_tem_x0 : ∀ y : Fin 4 → Bool, custoCNF phiTrap y = 0 → y 0 = false := …
```

**theorem** `TGLExt.AMedidaDaPonteDoDecisor.a_hipotese_falha_na_armadilha` (proof elided · prova elidida)

> ★★ A hipótese da montagem é falsa em `phiTrap`, que tem solução.

```lean
theorem a_hipotese_falha_na_armadilha : ¬ HipoteseDaMontagem phiTrap := …
```

### `TGLExt.AMontagemFinal` · v415 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMontagemFinal.lean)

> # A montagem final: a completude condicional do processo da tensão
>
> ## O que é
>
> A montagem dos teoremas das pedras anteriores (o retorno limpo, o posto do escalonado e a contagem da tensão) numa
> completude condicional: sob uma hipótese nomeada (`hgate`), o laço da tensão e o processo da tensão respondem com eco.
>
> ## O que fica provado [REAL]
>
> 1. `encontra_mem`: o elemento que `find?` devolve é membro da lista e satisfaz o predicado.
> 2. ★ `todos_bits_sao_pivos`: com o posto completo (n), todo bit é pivô da base.
> 3. ★ `eixo_de_pivo_unitario`: com o posto completo, todo eixo da base é a máscara unitária do seu pivô.
> 4. ★★ `servidor_unico_com_base_completa`: com o posto completo, dois pontos que servem o espectro coincidem.
> 5. ★★ `a_base_completa_fixa_o_ponto`: com o posto completo, um ponto que serve o espectro tem custo zero quando alguma
>    solução também o serve.
> 6. `lacoDaTensao_passo_completo`: um passo do laço responde com um ponto de custo zero, ou cala, ou registra a literal do
>    retorno limpo e segue.
> 7. ★★ `o_processo_da_tensao_ecoa`: sob a hipótese nomeada `hgate` (para todo espectro, toda literal de retorno útil que o
>    campo não condena, numa cláusula que um ponto servidor falha, deixa alguma solução que serve o espectro e a equação
>    dela), havendo solução que serve o espectro e combustível que cubra o que falta de posto mais um, o laço responde com
>    eco.
> 8. ★★ `o_processo_completo_ecoa`: sob a mesma hipótese, havendo solução, o processo da tensão responde com eco.
>
> ## O que NÃO se afirma
>
> * Que a hipótese `hgate` valha: na fórmula satisfazível de quatro variáveis da pedra `AMedidaDaHipoteseDaMontagem` ela é
>   falsa, e ali o processo da tensão responde com silêncio; para essa fórmula, os dois teoremas valem no vazio.
> * Que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AMontagemFinal.encontra_mem` (proof elided · prova elidida)

> O `find?` é membro e satisfaz o predicado.

```lean
theorem encontra_mem {α : Type} (p : α → Bool) :
    ∀ (l : List α) (a : α), l.find? p = some a → a ∈ l ∧ p a = true := …
```

**theorem** `TGLExt.AMontagemFinal.todos_bits_sao_pivos` (proof elided · prova elidida)

> ★ Com o posto completo, todo bit é pivô da base.

```lean
theorem todos_bits_sao_pivos {n : ℕ} (S : Espectro2 n)
    (hfull : (oEscalonado S).length = n) (j : Fin n) :
    ∃ p ∈ oEscalonado S, bitPivo p.1 = some j := …
```

**theorem** `TGLExt.AMontagemFinal.eixo_de_pivo_unitario` (proof elided · prova elidida)

> ★ Com o posto completo, todo eixo da base é a máscara unitária do seu pivô.

```lean
theorem eixo_de_pivo_unitario {n : ℕ} (S : Espectro2 n)
    (hfull : (oEscalonado S).length = n)
    (p : (Fin n → Bool) × ZMod 2) (hp : p ∈ oEscalonado S) (j : Fin n) (hj : bitPivo p.1 = some j) :
    p.1 = fun i => decide (i = j) := …
```

**theorem** `TGLExt.AMontagemFinal.servidor_unico_com_base_completa` (proof elided · prova elidida)

> ★★ **A BASE COMPLETA FIXA O PONTO**: com o posto completo, dois servidores do espectro coincidem —
> o resíduo é um ponto só.

```lean
theorem servidor_unico_com_base_completa {n : ℕ} (S : Espectro2 n)
    (hfull : (oEscalonado S).length = n)
    (y z : Fin n → Bool)
    (hy : serveEspectro2 y S = true) (hz : serveEspectro2 z S = true) :
    y = z := …
```

**theorem** `TGLExt.AMontagemFinal.a_base_completa_fixa_o_ponto` (proof elided · prova elidida)

> ★★ Com o posto completo, um ponto que serve o espectro tem custo zero quando alguma solução também o serve (os dois
> coincidem).

```lean
theorem a_base_completa_fixa_o_ponto {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w y : Fin n → Bool)
    (hfull : (oEscalonado S).length = n)
    (hpoco : serveEspectro2 w S = true)
    (hy : custoCNF φ y = 0) (hys : serveEspectro2 y S = true) :
    custoCNF φ w = 0 := …
```

**theorem** `TGLExt.AMontagemFinal.lacoDaTensao_passo_completo` (proof elided · prova elidida)

> A tricotomia do passo do laço, no nível do par.

```lean
theorem lacoDaTensao_passo_completo {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool) :
    (∃ w : Fin n → Bool, custoCNF φ w = 0 ∧ lacoDaTensao φ (fuel + 1) S x = (some w, S)) ∨
    (lacoDaTensao φ (fuel + 1) S x = (none, S)) ∨
    (∃ (l : Literal n) (C : Clausula n),
      primeiraSemPar φ (descerGenerico passoFiel φ S φ.length ([], x)).2 = some C ∧
      literalDoRetornoLimpo φ S C = some l ∧
      lacoDaTensao φ (fuel + 1) S x =
        lacoDaTensao φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
          (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))) := …
```

**theorem** `TGLExt.AMontagemFinal.o_processo_da_tensao_ecoa` (proof elided · prova elidida)

> ★★ **A MONTAGEM FINAL** — a completude condicional do laço da tensão: sob a hipótese nomeada `hgate` (toda literal de
> retorno útil que o campo não condena, numa cláusula que um ponto servidor falha, deixa alguma solução que serve o espectro e a
> equação dela), havendo solução que serve o espectro e combustível que cubra o que falta de posto mais um, o laço responde
> com eco. A hipótese é falsa numa fórmula satisfazível de quatro variáveis (`AMedidaDaHipoteseDaMontagem`).

```lean
theorem o_processo_da_tensao_ecoa {n : ℕ} (φ : CNF n)
    (hgate : ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
      serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
      retornoUtil S l = true → condenadaNoCampo φ S l = false →
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧
        serveEq y (mascaraDeLiteral l, valorDeLiteral l)) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      serveEspectro2 x S = true →
      (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
      (oEscalonado S).length + fuel ≥ n + 1 →
      (lacoDaTensao φ fuel S x).1.isSome = true := …
```

**theorem** `TGLExt.AMontagemFinal.o_processo_completo_ecoa` (proof elided · prova elidida)

> ★★ O corolário no processo inteiro (o fecho do campo primeiro, depois o laço da tensão): sob a hipótese nomeada `hgate`,
> havendo solução, o processo da tensão responde com eco.

```lean
theorem o_processo_completo_ecoa {n : ℕ} (φ : CNF n)
    (hgate : ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
      serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
      retornoUtil S l = true → condenadaNoCampo φ S l = false →
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧
        serveEq y (mascaraDeLiteral l, valorDeLiteral l))
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0) :
    (processoDaTensao φ (n + 1) (fun _ => false)).1.isSome = true := …
```

### `TGLExt.AMorteEARessurreicao` · v415 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMorteEARessurreicao.lean)

> # A morte e a ressurreição: a homogeneidade espectral e a partição do resíduo
>
> ## O que é
>
> A leitura espectral de um ponto do cubo `Fin n → Bool` é a lista das suas paridades em `ZMod 2` num conjunto de
> eixos. A paridade é um homomorfismo do cubo (o xor); por isso todas as fibras não vazias da leitura têm o mesmo
> tamanho; e, quando uma paridade nova toma os dois valores dentro de uma fibra, os pontos da fibra em que ela vale 1
> são exatamente metade da fibra (o teorema enuncia só o lado do valor 1).
>
> Leitura do autor [ONTO]: o bit pago na morte é o próprio acoplamento não mínimo; o ponto do outro lado não é ponto,
> é o espectro da projeção sendo lida; o ângulo lê o ponto de morte e o projeta no lado oposto.
>
> ## O que fica provado [REAL]
>
> 1. `paridade2_add`: a paridade é aditiva sob o xor do cubo, `paridade2 (xorPonto x d) a = paridade2 x a +
>    paridade2 d a`.
> 2. `leitura2_xor`: a leitura do ponto traduzido é a soma, termo a termo, das leituras. `zipAdd_cancel` e
>    `zipAdd_cancel_esq`: o cancelamento em `ZMod 2` de listas do mesmo comprimento.
> 3. `fibras_iguais`: dois valores atingidos pela leitura do mesmo conjunto de eixos têm fibras do mesmo cardinal
>    (a translação pelo xor é a bijeção).
> 4. `zmod2_exaustivo`: todo elemento de `ZMod 2` é 0 ou 1.
> 5. `a_morte_parte_o_residuo`: se a paridade nova `a` toma os valores 0 e 1 dentro da fibra de `vals`, então
>    `2 * card (fibra de vals ++ [1]) = card (fibra de vals)`. `a_morte_parte_o_residuo_espectral`: o mesmo na forma
>    espectral, para a equação nova `(a, 1)`. O enunciado é para o valor 1; o lado do valor 0 segue pela mesma conta,
>    mas não é enunciado.
> 6. As definições `eixoDaMorteDe`, `aMorte`, `DinamicaDaMorte` e o contrato `GatesDaMorte`, com os campos `fiel`
>    (G1, a ressurreição fiel) e `divide` (G2, a leitura divide), que são hipóteses nomeadas, não teoremas.
>
> ## O que NÃO se afirma
>
> * O contrato `GatesDaMorte`, como está escrito, não é cumprido por nenhuma dinâmica:
>   `TGLExt.AVacuidadeDosContratos.gatesDaMorte_insatisfazivel` [REAL]. O campo `divide` é exigido para todo
>   espectro, inclusive um contraditório (a equação de eixo vazio com valor 1), que nenhum ponto serve
>   (`TGLExt.AVacuidadeDosContratos.ninguem_serve2`). Um teorema que tome
>   `GatesDaMorte` como hipótese vale no vazio: não diz nada sobre fórmula alguma.
> * A equação `aMorte φ w` pode ter valor 0; o teorema da partição está enunciado para a equação nova de valor 1.
> * Esta pedra não conta o número de mortes nem dá um limite para ele: dá a razão da partição de uma fibra quando a
>   paridade nova toma os dois valores.
> * Nada aqui diz que algum procedimento ou a máquina de Turing decida SAT, em tempo algum. Decidir SAT sem
>   testemunha, em tempo polinomial, na máquina de fita segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AMorteEARessurreicao.xorPonto`

> [INPUT] O xor de dois pontos (a translação do cubo).

```lean
def xorPonto {n : ℕ} (x y : Fin n → Bool) : Fin n → Bool := fun i => (x i != y i)
```

**theorem** `TGLExt.AMorteEARessurreicao.xorPonto_invol` (proof elided · prova elidida)

> [REAL] O xor é involução no segundo argumento. (Auxiliar da bijeção das fibras.)

```lean
theorem xorPonto_invol {n : ℕ} (x d : Fin n → Bool) : xorPonto (xorPonto x d) d = x := …
```

**def** `TGLExt.AMorteEARessurreicao.paridade2`

> [INPUT] A paridade em `ZMod 2`: a soma dos bits onde o eixo está aceso.

```lean
def paridade2 {n : ℕ} (x : Fin n → Bool) (a : Fin n → Bool) : ZMod 2 :=
  ∑ i : Fin n, (if a i && x i then (1 : ZMod 2) else 0)
```

**theorem** `TGLExt.AMorteEARessurreicao.paridade2_add` (proof elided · prova elidida)

> [REAL] A paridade é aditiva sob o xor: a leitura é um homomorfismo do cubo.

```lean
theorem paridade2_add {n : ℕ} (x d a : Fin n → Bool) :
    paridade2 (xorPonto x d) a = paridade2 x a + paridade2 d a := …
```

**def** `TGLExt.AMorteEARessurreicao.leitura2`

> [INPUT] A leitura espectral: as paridades do ponto nos eixos.

```lean
def leitura2 {n : ℕ} (axes : List (Fin n → Bool)) (x : Fin n → Bool) : List (ZMod 2) :=
  axes.map fun a => paridade2 x a
```

**theorem** `TGLExt.AMorteEARessurreicao.leitura2_xor` (proof elided · prova elidida)

> [REAL] A leitura do ponto traduzido é a soma das leituras. (Auxiliar da homogeneidade.)

```lean
theorem leitura2_xor {n : ℕ} (axes : List (Fin n → Bool)) (x d : Fin n → Bool) :
    leitura2 axes (xorPonto x d)
      = List.zipWith (· + ·) (leitura2 axes x) (leitura2 axes d) := …
```

**theorem** `TGLExt.AMorteEARessurreicao.zipAdd_cancel` (proof elided · prova elidida)

> [REAL] O cancelamento, à esquerda: `v₁ ⊞ (v₁ ⊞ v₂) = v₂`, com as duas listas do mesmo comprimento.
> (Auxiliar da homogeneidade.)

```lean
theorem zipAdd_cancel : ∀ (v₁ v₂ : List (ZMod 2)), v₁.length = v₂.length →
    List.zipWith (· + ·) v₁ (List.zipWith (· + ·) v₁ v₂) = v₂ := …
```

**theorem** `TGLExt.AMorteEARessurreicao.zipAdd_cancel_esq` (proof elided · prova elidida)

> [REAL] O cancelamento, cruzado: `v₂ ⊞ (v₁ ⊞ v₂) = v₁`, com as duas listas do mesmo comprimento.
> (Auxiliar da homogeneidade.)

```lean
theorem zipAdd_cancel_esq : ∀ (v₁ v₂ : List (ZMod 2)), v₁.length = v₂.length →
    List.zipWith (· + ·) v₂ (List.zipWith (· + ·) v₁ v₂) = v₁ := …
```

**theorem** `TGLExt.AMorteEARessurreicao.fibras_iguais` (proof elided · prova elidida)

> [REAL] **A homogeneidade espectral**: dois valores atingidos pela leitura do mesmo conjunto de eixos têm
> fibras do mesmo cardinal; a translação pelo xor é a bijeção. Leitura [ONTO]: o espectro não privilegia sombra.

```lean
theorem fibras_iguais {n : ℕ} (axes : List (Fin n → Bool)) (v₁ v₂ : List (ZMod 2))
    (x₁ : Fin n → Bool) (h1 : leitura2 axes x₁ = v₁)
    (x₂ : Fin n → Bool) (h2 : leitura2 axes x₂ = v₂) :
    (Finset.univ.filter fun x => leitura2 axes x = v₁).card
      = (Finset.univ.filter fun x => leitura2 axes x = v₂).card := …
```

**theorem** `TGLExt.AMorteEARessurreicao.leitura2_snoc` (proof elided · prova elidida)

> [REAL] A leitura com um eixo a mais é a leitura com a paridade nova no fim. (Auxiliar da partição.)

```lean
theorem leitura2_snoc {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool) (x : Fin n → Bool) :
    leitura2 (axes ++ [a]) x = leitura2 axes x ++ [paridade2 x a] := …
```

**theorem** `TGLExt.AMorteEARessurreicao.append_snod_inj` (proof elided · prova elidida)

> [REAL] A igualdade de cauda única: `L ++ [b] = M ++ [c]` dá `L = M` e `b = c`. (Auxiliar da partição.)

```lean
theorem append_snod_inj {α : Type} {L M : List α} {b c : α} (h : L ++ [b] = M ++ [c]) :
    L = M ∧ b = c := …
```

**theorem** `TGLExt.AMorteEARessurreicao.zmod2_exaustivo` (proof elided · prova elidida)

> [REAL] Todo elemento de `ZMod 2` é 0 ou 1. (Auxiliar da partição.)

```lean
theorem zmod2_exaustivo (z : ZMod 2) : z = 0 ∨ z = 1 := …
```

**theorem** `TGLExt.AMorteEARessurreicao.a_morte_parte_o_residuo` (proof elided · prova elidida)

> [REAL] **A partição do resíduo**: se a paridade nova `a` toma os valores 0 e 1 dentro da fibra de `vals`, a
> fibra de `vals ++ [1]` tem exatamente metade dos pontos da fibra de `vals` (`2 * card = card`). O enunciado é para o
> valor 1; o lado do valor 0 segue pela mesma conta, mas não é enunciado. Leitura [ONTO]: uma leitura que divide
> custa um bit (o fator 2 da conta, isto é ln 2 nat).

```lean
theorem a_morte_parte_o_residuo {n : ℕ} (axes : List (Fin n → Bool)) (vals : List (ZMod 2))
    (a : Fin n → Bool)
    (h0 : ∃ x : Fin n → Bool, leitura2 axes x = vals ∧ paridade2 x a = 0)
    (h1 : ∃ x : Fin n → Bool, leitura2 axes x = vals ∧ paridade2 x a = 1) :
    2 * (Finset.univ.filter fun x => leitura2 (axes ++ [a]) x = vals ++ [1]).card
      = (Finset.univ.filter fun x => leitura2 axes x = vals).card := …
```

**abbrev** `TGLExt.AMorteEARessurreicao.Espectro2`

> [INPUT] O espectro com valores em `ZMod 2`: a lista das equações lidas (eixo, valor).

```lean
abbrev Espectro2 (n : ℕ) := List ((Fin n → Bool) × ZMod 2)
```

**def** `TGLExt.AMorteEARessurreicao.serveEspectro2`

> [INPUT] O ponto serve o espectro: cada equação lida vale nele.

```lean
def serveEspectro2 {n : ℕ} (x : Fin n → Bool) (S : Espectro2 n) : Bool :=
  S.all fun e => paridade2 x e.1 == e.2
```

**theorem** `TGLExt.AMorteEARessurreicao.serveEspectro2_leitura2` (proof elided · prova elidida)

> [REAL] Servir o espectro é a leitura dos eixos bater os valores. (Auxiliar da forma espectral.)

```lean
theorem serveEspectro2_leitura2 {n : ℕ} (x : Fin n → Bool) (S : Espectro2 n) :
    serveEspectro2 x S = true ↔ leitura2 (S.map Prod.fst) x = S.map Prod.snd := …
```

**theorem** `TGLExt.AMorteEARessurreicao.a_morte_parte_o_residuo_espectral` (proof elided · prova elidida)

> [REAL] A partição do resíduo, na forma espectral: se a paridade em `a` toma os valores 0 e 1 entre os pontos
> que servem `S`, os pontos que servem `S ++ [(a, 1)]` são exatamente metade dos que servem `S`. O enunciado é para a
> equação nova de valor 1.

```lean
theorem a_morte_parte_o_residuo_espectral {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool)
    (h0 : ∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 0)
    (h1 : ∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 1) :
    2 * (Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, 1)]) = true).card
      = (Finset.univ.filter fun x => serveEspectro2 x S = true).card := …
```

**def** `TGLExt.AMorteEARessurreicao.eixoDaMorteDe`

> [INPUT] O eixo da morte: a máscara das variáveis da primeira cláusula sem par no ponto `w` (`primeiraSemPar φ w`);
> quando não há cláusula sem par, a máscara vazia (todo eixo apagado). Nada exige que `w` seja um poço. Leitura
> [ONTO]: `w` lido como o poço; o eixo fixado pelo ponto morto, lido e não escolhido.

```lean
def eixoDaMorteDe {n : ℕ} (φ : CNF n) (w : Fin n → Bool) : Fin n → Bool :=
  match primeiraSemPar φ w with
  | none => fun _ => false
  | some C => fun i => decide (i ∈ sombraDe C)
```

**def** `TGLExt.AMorteEARessurreicao.aMorte`

> [INPUT] A equação que a morte lê no ponto `w`: o eixo da morte e a paridade de `w` nele. O valor pode ser 0
> ou 1. Leitura [ONTO]: `w` lido como o poço; o bit pago.

```lean
def aMorte {n : ℕ} (φ : CNF n) (w : Fin n → Bool) : (Fin n → Bool) × ZMod 2 :=
  (eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))
```

**structure** `TGLExt.AMorteEARessurreicao.DinamicaDaMorte`

> [INPUT] A dinâmica da morte: uma ressurreição, que devolve um ponto a partir da fórmula e do espectro
> acumulado. Leitura [ONTO]: o ponto do outro lado, lido do espectro.

```lean
structure DinamicaDaMorte (n : ℕ) where
  ressurreicao : CNF n → Espectro2 n → (Fin n → Bool)
```

**structure** `TGLExt.AMorteEARessurreicao.GatesDaMorte`

> [INPUT] **O contrato `GatesDaMorte`**, hipótese nomeada, não teorema.
> 
> - **G1 (`fiel`, a ressurreição fiel):** para toda fórmula `φ`, todo espectro `S` e todo ponto `w`, o ponto
>   ressurgido serve `S ++ [aMorte φ w]`.
> - **G2 (`divide`, a leitura divide):** para toda fórmula `φ`, todo espectro `S` e todo ponto `w`, entre os pontos
>   que servem `S` a paridade no eixo da morte toma o valor 0 e o valor 1.
> 
> Como está escrito, nenhuma dinâmica cumpre este contrato:
> `TGLExt.AVacuidadeDosContratos.gatesDaMorte_insatisfazivel` [REAL]. O campo `divide` pede um ponto que sirva um
> espectro contraditório (a equação de eixo vazio com valor 1), e nenhum ponto o serve. Um teorema que tome
> `GatesDaMorte` como hipótese vale no vazio e não diz nada sobre fórmula alguma.

```lean
structure GatesDaMorte {n : ℕ} (d : DinamicaDaMorte n) : Prop where
  fiel : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    serveEspectro2 (d.ressurreicao φ S) (S ++ [aMorte φ w]) = true
  divide : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (eixoDaMorteDe φ w) = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (eixoDaMorteDe φ w) = 1)
```

### `TGLExt.AMorteUtil` · v415 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMorteUtil.lean)

> # A morte útil: o lado guardado guarda alguma solução
>
> ## O que é
>
> A condição por morte da pedra `AVvem` (`morteSadia`) pede que o lado guardado guarde toda solução que serve o espectro.
> A morte útil (`morteUtil`) pede menos: que o lado guardado guarde alguma. Esta pedra define a morte útil, liga as duas e
> mede ambas em duas fórmulas de duas variáveis.
>
> ## O que fica provado [REAL]
>
> 1. `morteUtil` [DEF]: o lado guardado (a paridade `v` no eixo `a`) guarda alguma solução que serve o espectro.
> 2. `a_morte_sadia_e_util`: havendo solução que serve o espectro, a morte sadia é útil.
>    `a_morte_util_guarda_alguma_luz`: com a morte útil, alguma solução serve o espectro acrescido da equação lida.
> 3. ★ As medidas, por `decide`: na fórmula «x₀ ou x₁» e «não x₀ ou não x₁» (`phiMedida`), no eixo das duas variáveis, a
>    paridade 0 (a do canto) é inútil e a paridade 1 é útil; na fórmula «x₀ ou x₁» (`phiUm`), as duas paridades são úteis e
>    nenhuma é sadia (`a_medida_uma_clausula_nenhum_lado_e_sadio`).
>
> ## O que NÃO se afirma
>
> * Que a morte útil em cada morte baste para que o eco venha: nenhum teorema aqui o diz; segue [OPEN].
> * Uma regra que escolha o lado útil para toda fórmula não é dada.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AMorteUtil.morteUtil`

> [DEF] **A morte útil**: o lado guardado (a paridade `v` no eixo `a`) guarda ALGUMA solução da fórmula que
> serve o espectro. Mais fraca que a sadia.

```lean
def morteUtil {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) : Prop :=
  ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧ paridade2 y a = v
```

**theorem** `TGLExt.AMorteUtil.a_morte_sadia_e_util` (proof elided · prova elidida)

> A sadia implica a útil, quando há luz servindo o espectro. (Auxiliar da ponte.)

```lean
theorem a_morte_sadia_e_util {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (hsadia : morteSadia φ S a v)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    morteUtil φ S a v := …
```

**theorem** `TGLExt.AMorteUtil.a_morte_util_guarda_alguma_luz` (proof elided · prova elidida)

> A morte útil guarda a luz (a forma fraca da preservação). (Auxiliar do laço.)

```lean
theorem a_morte_util_guarda_alguma_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (hutil : morteUtil φ S a v) :
    ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y (S ++ [(a, v)]) = true := …
```

**def** `TGLExt.AMorteUtil.phiUm`

> A fórmula de uma cláusula: `x₀ ∨ x₁`.

```lean
def phiUm : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩]]
```

**def** `TGLExt.AMorteUtil.eixoUm`

> O eixo das duas variáveis.

```lean
def eixoUm : Fin 2 → Bool := fun _ => true
```

**theorem** `TGLExt.AMorteUtil.a_medida_o_lado_do_poco_e_inutil` (proof elided · prova elidida)

> ★ Medida 1: na fórmula da medida (duas cláusulas), o lado do poço é INÚTIL.

```lean
theorem a_medida_o_lado_do_poco_e_inutil :
    ¬ morteUtil phiMedida [] eixoMedida 0 := …
```

**theorem** `TGLExt.AMorteUtil.a_medida_o_lado_oposto_e_util` (proof elided · prova elidida)

> ★ Medida 2: na fórmula da medida, o lado oposto é ÚTIL.

```lean
theorem a_medida_o_lado_oposto_e_util :
    morteUtil phiMedida [] eixoMedida 1 := …
```

**theorem** `TGLExt.AMorteUtil.a_medida_uma_clausula_o_lado_do_canto_e_util` (proof elided · prova elidida)

> ★ Medida 3: na fórmula de uma cláusula, o lado do canto (paridade 0) é ÚTIL (o `(V,V)` serve).

```lean
theorem a_medida_uma_clausula_o_lado_do_canto_e_util :
    morteUtil phiUm [] eixoUm 0 := …
```

**theorem** `TGLExt.AMorteUtil.a_medida_uma_clausula_o_lado_oposto_e_util` (proof elided · prova elidida)

> ★ Medida 4: na fórmula de uma cláusula, o lado oposto também é ÚTIL.

```lean
theorem a_medida_uma_clausula_o_lado_oposto_e_util :
    morteUtil phiUm [] eixoUm 1 := …
```

**theorem** `TGLExt.AMorteUtil.a_medida_uma_clausula_nenhum_lado_e_sadio` (proof elided · prova elidida)

> ★ Medida 5: na fórmula de uma cláusula, NENHUM dos lados é sadio (a `(V,V)` e o canto têm paridades
> opostas) — a sadiê é mais forte que o processo pede.

```lean
theorem a_medida_uma_clausula_nenhum_lado_e_sadio :
    ¬ morteSadia phiUm [] eixoUm 0 ∧ ¬ morteSadia phiUm [] eixoUm 1 := …
```

### `TGLExt.ANormalDaTelaDeLuz` · v415 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ANormalDaTelaDeLuz.lean)

> # A NORMAL DA TELA DE LUZ (tipagem por definição)
>
> O QUE É. A tipagem, por definição [INPUT], de uma cadeia de três elos:
> * o traço da torção tracial do kernel em quatro dimensões é 3·A (`torsion_trace`, com n − 1 = 3);
> * a FASE é DEFINIDA aqui como esse traço lido no referente e multiplicado pela escala do observador:
>   `faseDaTorcao lam ell = 3·lam·ell`; `a_fase_e_o_traco_da_torcao_lido_no_referente` mostra que ela é
>   o covetor do traço aplicado ao vetor `ell • n`, para qualquer referente n que normaliza a direção;
> * com a amplitude da Ponte (thetaMiguel β / (3·ell)) a fase é thetaMiguel β; ela é a mesma para toda
>   reescala s ≠ 0; para 0 ≤ β ≤ 1 o peso sen² dessa fase é β e o peso cos² é 1 − β.
>  A ligação com o kernel fica provada: a matriz S do kernel (`Smat`) avaliada na
> fase é a matriz S no ângulo de Miguel, e o peso sen² da fase é o peso REFLETIDO dela (`normSq_reflection`);
> com o acoplamento do kernel (`TGLCoupling`) é o `reflection_weight` dele.
>
> É VERDADEIRA POR DEFINIÇÃO. A fase vale thetaMiguel β porque a amplitude da Ponte é definida como
> thetaMiguel β / (3·ell); e sen²(thetaMiguel β) = β porque thetaMiguel β é definido como arcsin √β
> (`sin_thetaMiguel`, no kernel). Nada aqui deriva β, nem a amplitude, nem a escala. O 3 da amplitude
> é o n − 1 do cabeçalho de `TracialDissipativeTorsion.lean`, que o kernel marca como entrada; ele cancela
> com o 3 da definição da fase, e qualquer constante no lugar dele daria as mesmas identidades. O conteúdo
> que vem do kernel é o traço (N1, N2) e a matriz S (N9 a N12); N3 a N8 são identidades depois da definição.
>
> O QUE NÃO É.
> * Não prova que o peso sen² da fase seja a normal geométrica de uma tela: normal, tela e luz são leitura da
>   teoria [INPUT/ONTO]; nenhum objeto deste arquivo é tela, luz ou normal. O que o arquivo tipa é o
>   peso da fase, que é o peso refletido da matriz S do kernel.
> * Os nomes não tipam observador físico. O que aqui se chama
>   reescala é só a dilatação s ≠ 0 (inclui s negativo), e a lei amplitude ↦ amplitude/s é POSTA (é a
>   reescala da direção), não derivada.
> * Não liga a escala do observador a nenhuma grandeza medida; não define o Hamiltoniano oculto.
> * Não é o teorema de área, não é `NamedAtlasH3`, não deriva a seta `hH3`.
> * Validade no kernel não é creditação.

**theorem** `TGLExt.ANormalDaTelaDeLuz.o_traco_da_torcao_em_quatro_dimensoes` (proof elided · prova elidida)

> N1. Em quatro dimensões o traço da torção tracial do kernel é `3·A` (é
>     `TGLExt.TracialTorsion.torsion_trace` com `n − 1 = 3`).

```lean
theorem o_traco_da_torcao_em_quatro_dimensoes (A : Fin 4 → ℝ) (c : Fin 4) :
    ∑ a, TGLExt.TracialTorsion.torsion A a a c = 3 * A c := …
```

**def** `TGLExt.ANormalDaTelaDeLuz.faseDaTorcao`

> N2 (DEFINIÇÃO). A fase da torção para a amplitude `lam` e a escala `ell`:
>     `3·lam·ell`. O 3 é o `n − 1` do traço (N1), amarrado pelo lema seguinte.

```lean
def faseDaTorcao (lam ell : ℝ) : ℝ := 3 * lam * ell
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.a_fase_e_o_traco_da_torcao_lido_no_referente` (proof elided · prova elidida)

> N2. A fase é o covetor do traço da torção de `A = lam • w` aplicado ao vetor `ell • n`,
>     para qualquer referente `n` que normaliza a direção (`w·n = 1`). Não pede direção nula; não
>     mostra que `n` seja observador físico.

```lean
theorem a_fase_e_o_traco_da_torcao_lido_no_referente (lam ell : ℝ) (w n : Fin 4 → ℝ)
    (hn : w ⬝ᵥ n = 1) :
    (fun c => ∑ a, TGLExt.TracialTorsion.torsion (fun d => lam * w d) a a c) ⬝ᵥ (ell • n) =
      faseDaTorcao lam ell := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.a_fase_com_a_amplitude_da_ponte` (proof elided · prova elidida)

> N3. Com a amplitude da Ponte, `thetaMiguel β / (3·ell)`, a fase é `thetaMiguel β`.
>     Vale por DEFINIÇÃO da amplitude.

```lean
theorem a_fase_com_a_amplitude_da_ponte (β ell : ℝ) (hell : ell ≠ 0) :
    faseDaTorcao (thetaMiguel β / (3 * ell)) ell = thetaMiguel β := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.a_fase_e_a_mesma_para_toda_reescala` (proof elided · prova elidida)

> N4. A fase é a mesma para toda reescala: com `s ≠ 0`, a amplitude `lam/s` e a escala
>     `s·ell` dão a mesma fase. Identidade de corpo; a lei da reescala é posta, não derivada.

```lean
theorem a_fase_e_a_mesma_para_toda_reescala (lam s ell : ℝ) (hs : s ≠ 0) :
    faseDaTorcao (lam / s) (s * ell) = faseDaTorcao lam ell := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.o_peso_da_fase_e_beta` (proof elided · prova elidida)

> N5. O peso sen² da fase, com a amplitude da Ponte, é β. Vale por definição: a fase é
>     `thetaMiguel β` (N3) e `sen(thetaMiguel β) = √β` (`sin_thetaMiguel`, no kernel).
>     O TIPO é só `sen²(fase) = β`; não há tela, luz nem normal geométrica no enunciado.

```lean
theorem o_peso_da_fase_e_beta (β ell : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1) (hell : ell ≠ 0) :
    Real.sin (faseDaTorcao (thetaMiguel β / (3 * ell)) ell) ^ 2 = β := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.o_peso_da_fase_e_beta_para_toda_reescala` (proof elided · prova elidida)

> N6. O peso sen² da fase é β para TODA reescala: com a amplitude dividida por `s` e a
>     escala multiplicada por `s`, o peso é o mesmo.

```lean
theorem o_peso_da_fase_e_beta_para_toda_reescala (β s ell : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1)
    (hs : s ≠ 0) (hell : ell ≠ 0) :
    Real.sin (faseDaTorcao (thetaMiguel β / (3 * ell) / s) (s * ell)) ^ 2 = β := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.o_peso_complementar_da_fase_e_um_menos_beta` (proof elided · prova elidida)

> N7. O peso cos² da mesma fase é `1 − β`.

```lean
theorem o_peso_complementar_da_fase_e_um_menos_beta (β ell : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1)
    (hell : ell ≠ 0) :
    Real.cos (faseDaTorcao (thetaMiguel β / (3 * ell)) ell) ^ 2 = 1 - β := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.a_fase_fica_antes_do_angulo_reto` (proof elided · prova elidida)

> N8. Para `0 < β < 1` a fase é positiva e fica estritamente antes do ângulo reto.

```lean
theorem a_fase_fica_antes_do_angulo_reto (β ell : ℝ) (h0 : 0 < β) (h1 : β < 1) (hell : ell ≠ 0) :
    0 < faseDaTorcao (thetaMiguel β / (3 * ell)) ell ∧
      faseDaTorcao (thetaMiguel β / (3 * ell)) ell < Real.pi / 2 := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.a_matriz_s_na_fase_e_a_do_angulo_de_miguel` (proof elided · prova elidida)

> N9. A matriz S do kernel avaliada na fase é a matriz S no ângulo de Miguel.

```lean
theorem a_matriz_s_na_fase_e_a_do_angulo_de_miguel (β ell : ℝ) (hell : ell ≠ 0) :
    Smat (faseDaTorcao (thetaMiguel β / (3 * ell)) ell) = Smat (thetaMiguel β) := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.o_peso_da_fase_e_o_peso_refletido_da_matriz_s` (proof elided · prova elidida)

> N10. O peso sen² da fase é o peso REFLETIDO da matriz S do kernel
>     (`normSq_reflection`): com a amplitude da Ponte, vale β.

```lean
theorem o_peso_da_fase_e_o_peso_refletido_da_matriz_s (β ell : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1)
    (hell : ell ≠ 0) :
    Complex.normSq ((Smat (faseDaTorcao (thetaMiguel β / (3 * ell)) ell)).mulVec e1 1) = β := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.o_peso_complementar_e_o_peso_transmitido_da_matriz_s` (proof elided · prova elidida)

> N11. O peso cos² da fase é o peso TRANSMITIDO da matriz S do kernel
>     (`normSq_transmission`): com a amplitude da Ponte, vale `1 − β`.

```lean
theorem o_peso_complementar_e_o_peso_transmitido_da_matriz_s (β ell : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1)
    (hell : ell ≠ 0) :
    Complex.normSq ((Smat (faseDaTorcao (thetaMiguel β / (3 * ell)) ell)).mulVec e1 0) = 1 - β := …
```

**theorem** `TGLExt.ANormalDaTelaDeLuz.o_peso_refletido_no_acoplamento_para_toda_reescala` (proof elided · prova elidida)

> N12. Com o acoplamento do kernel (`TGLCoupling`, o β único da casa), o peso refletido
>     da matriz S na fase é `c.beta`, para toda reescala `s ≠ 0`: é o `reflection_weight` do kernel.

```lean
theorem o_peso_refletido_no_acoplamento_para_toda_reescala (c : TGLCoupling) (s ell : ℝ)
    (hs : s ≠ 0) (hell : ell ≠ 0) :
    Complex.normSq
      ((Smat (faseDaTorcao (thetaMiguel c.beta / (3 * ell) / s) (s * ell))).mulVec e1 1) = c.beta := …
```

### `TGLExt.AOQueSouEAContagem` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AOQueSouEAContagem.lean)

> # O que sou é a contagem normalizada: a densidade do Nome das soluções
>
> ## O que é
>
> No referencial absoluto, o estado é a densidade maximamente misturada (`absoluteRho`), cuja expectativa é o traço normalizado. Lido
> sobre o Nome das soluções de uma fórmula, ele dá o número de soluções dividido por 2ⁿ: «o que sou» da fórmula é a sua densidade de
> soluções.
>
> ## O que fica provado [REAL]
>
> 1. ★★ `o_card_do_cubo`: as atribuições de n variáveis são 2ⁿ.
> 2. ★★ `o_que_sou_da_formula_e_a_contagem`: «o que sou» do Nome das soluções de uma CNF é o número de soluções dividido por 2ⁿ.
> 3. ★★ `a_expectativa_do_absoluto_e_a_contagem`: a leitura do estado absoluto sobre o Nome das soluções é essa contagem normalizada.
> 4. ★★★ `a_densidade_decide`: a fórmula tem solução se e só se a contagem normalizada é diferente de zero.
> 5. ★★★ `a_maquina_le_a_densidade`: com combustível de pelo menos `2·aCotaDoLivro n + 1`, a busca com o livro responde com ponto se e
>    só se a contagem normalizada é diferente de zero.
>
> ## O que NÃO se afirma
>
> * Que a contagem se calcule em tempo polinomial: contar soluções é problema da classe #P [KNOWN]; nada aqui conta passos.
> * Que combustível polinomial baste para a busca do item 5: a cota é exponencial; a polinomial segue [OPEN].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AOQueSouEAContagem.o_card_do_cubo` (proof elided · prova elidida)

> ★★ **O CARDINAL DO CUBO**: as atribuições de n variáveis são 2ⁿ.

```lean
theorem o_card_do_cubo (n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n := …
```

**theorem** `TGLExt.AOQueSouEAContagem.o_que_sou_da_formula_e_a_contagem` (proof elided · prova elidida)

> ★★ **O QUE SOU DA FÓRMULA É A CONTAGEM NORMALIZADA**: no referencial absoluto, o peso do Nome das
> soluções de uma CNF é o número de soluções dividido por 2ⁿ.

```lean
theorem o_que_sou_da_formula_e_a_contagem {n : ℕ} (φ : CNF n) :
    TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ))
      = ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) := …
```

**theorem** `TGLExt.AOQueSouEAContagem.a_densidade_decide` (proof elided · prova elidida)

> ★★★ **A DENSIDADE DECIDE**: a fórmula tem solução ⟺ a contagem normalizada é diferente de zero.

```lean
theorem a_densidade_decide {n : ℕ} (φ : CNF n) :
    SAT φ ↔
      ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) ≠ 0 := …
```

**theorem** `TGLExt.AOQueSouEAContagem.a_expectativa_do_absoluto_e_a_contagem` (proof elided · prova elidida)

> ★★ **A EXPECTATIVA DO ABSOLUTO É A CONTAGEM**: a leitura do estado absoluto (ρ_Ψ = I/n) sobre o
> Nome das soluções é o número de soluções dividido por 2ⁿ — o traço normalizado em ação.

```lean
theorem a_expectativa_do_absoluto_e_a_contagem {n : ℕ} (φ : CNF n) :
    TGLExt.gibbs (absoluteRho (Fin n → Bool)) (nomeDasSolucoes (custoCNF φ)).P
      = ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) := …
```

**theorem** `TGLExt.AOQueSouEAContagem.a_maquina_le_a_densidade` (proof elided · prova elidida)

> ★★★ **A MÁQUINA LÊ A DENSIDADE**: com o combustível da luz, a máquina do livro ecoa exatamente
> quando a contagem normalizada é diferente de zero — o algoritmo lê o «o que sou» da fórmula. (O fecho
> do circuito: o estado absoluto mede, a máquina decide.)

```lean
theorem a_maquina_le_a_densidade {n : ℕ} (φ : CNF n) (fuel : ℕ)
    (hcomb : 2 * aCotaDoLivro n + 1 ≤ fuel) :
    (processoComLivro φ fuel (fun _ => false)).1.isSome = true ↔
      ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) ≠ 0 := …
```

### `TGLExt.AParedeDoLadoOposto` · v415 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AParedeDoLadoOposto.lean)

> # A parede do lado oposto: o laço final cala numa fórmula satisfazível
>
> ## O que é
>
> O laço final registra, em cada ponto que não satisfaz, a máscara da primeira cláusula sem par com a paridade oposta à do
> ponto. Esta pedra mede, por `decide`, uma fórmula de duas variáveis em que essa regra perde a solução.
>
> ## O que fica provado [REAL]
>
> 1. `phiFofa` [DEF]: «x₀ ou x₁», «x₀ ou não x₁» e «não x₀ ou x₁», cuja única solução é (V, V). `a_luz_existe_na_fofa`: (V, V)
>    tem custo zero. `o_canto_nao_e_luz`: o canto (F, F) falha uma cláusula. `o_eixo_da_morte_no_canto`: o eixo da morte no
>    canto é a máscara das duas variáveis.
> 2. ★ `a_luz_toda_do_lado_do_canto`: toda solução tem, nesse eixo, a paridade do canto (0). ★ `a_morte_oposta_no_canto_mata_a_luz`:
>    a morte com a paridade 1 nesse eixo não é útil.
> 3. ★★ `a_medida_o_laco_cala_com_luz`: a partir do canto, com combustível 3, o laço final responde em silêncio, embora a fórmula
>    tenha solução.
> 4. ★★ `a_parede_do_lado_oposto`: existe fórmula com solução, e um ponto de custo não nulo com eixo de morte fora do span,
>    em que a morte com a paridade oposta não é útil.
>
> ## O que NÃO se afirma
>
> * Nada aqui mede outra regra de registro além da que o laço final usa.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AParedeDoLadoOposto.phiFofa`

> [MEDIDA] A fórmula-fofa: três cláusulas de duas variáveis cuja única solução é o ponto todo aceso.
> (A luz existe e é única — qualquer corte transversal que a erre mata TODA a luz.)

```lean
def phiFofa : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩], [⟨0, true⟩, ⟨1, false⟩], [⟨0, false⟩, ⟨1, true⟩]]
```

**theorem** `TGLExt.AParedeDoLadoOposto.a_luz_existe_na_fofa` (proof elided · prova elidida)

> A luz existe: o ponto todo aceso satisfaz a fofa.

```lean
theorem a_luz_existe_na_fofa : custoCNF phiFofa (fun _ => true) = 0 := …
```

**theorem** `TGLExt.AParedeDoLadoOposto.o_canto_nao_e_luz` (proof elided · prova elidida)

> O canto não é luz: falha exatamente uma cláusula.

```lean
theorem o_canto_nao_e_luz : custoCNF phiFofa (fun _ => false) = 1 := …
```

**theorem** `TGLExt.AParedeDoLadoOposto.o_eixo_da_morte_no_canto` (proof elided · prova elidida)

> O eixo lido no canto é a máscara cheia das duas variáveis.

```lean
theorem o_eixo_da_morte_no_canto :
    eixoDaMorteDe phiFofa (fun _ => false) = (fun _ => true) := …
```

**theorem** `TGLExt.AParedeDoLadoOposto.a_luz_toda_do_lado_do_canto` (proof elided · prova elidida)

> ★ **TODA A LUZ DO LADO DO CANTO**: qualquer solução da fofa tem, no eixo da morte do canto, a mesma
> paridade do canto — o lado oposto está vazio de luz.

```lean
theorem a_luz_toda_do_lado_do_canto :
    ∀ y : Fin 2 → Bool, custoCNF phiFofa y = 0 → paridade2 y (fun _ => true) = 0 := …
```

**theorem** `TGLExt.AParedeDoLadoOposto.a_morte_oposta_no_canto_mata_a_luz` (proof elided · prova elidida)

> ★ **A MORTE OPOSTA MATA A LUZ**: no canto da fofa, a equação que a regra registra (a máscara cheia,
> o lado oposto) não guarda solução nenhuma — a morte útil é impossível naquele lado.

```lean
theorem a_morte_oposta_no_canto_mata_a_luz :
    ¬ morteUtil phiFofa [] (fun _ => true) (1 : ZMod 2) := …
```

**theorem** `TGLExt.AParedeDoLadoOposto.a_medida_o_laco_cala_com_luz` (proof elided · prova elidida)

> ★★ **A MEDIDA DO PROCESSO**: na fórmula-fofa, partindo do canto com fuel de sobra, o laço final
> responde SILÊNCIO — com a luz existente. A primeira morte mata a luz; a segunda cai no span e o processo
> cala para sempre.

```lean
theorem a_medida_o_laco_cala_com_luz :
    (lacoFinal phiFofa 3 [] (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.AParedeDoLadoOposto.a_parede_do_lado_oposto` (proof elided · prova elidida)

> ★★ **A PAREDE DO LADO OPOSTO**: existe configuração — poço sem par, eixo transversal ao espectro,
> luz existente — em que a morte no lado oposto não guarda luz nenhuma. O gate `hgates` do fecho do arco
> não é realizado pela regra da máscara + lado oposto: a regra da morte útil pede OUTRA leitura.

```lean
theorem a_parede_do_lado_oposto :
    ∃ (φ : CNF 2) (w : Fin 2 → Bool),
      custoCNF φ w ≠ 0
      ∧ ¬ eixoNoSpanB (([] : Espectro2 2).map Prod.fst) (eixoDaMorteDe φ w) = true
      ∧ ¬ morteUtil φ [] (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1)
      ∧ (∃ y : Fin 2 → Bool, custoCNF φ y = 0) := …
```

### `TGLExt.AParedeDoPassoIngenuo` · v415 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AParedeDoPassoIngenuo.lean)

> # A parede do passo ingênuo (camada ii: a parede medida)
>
> ## O que a pedra trata
>
> A camada (i) (`ADescidaPinada`) nomeia os gates D, G, T do contrato `GatesDaDescida` como hipóteses. Esta
> pedra define a dinâmica mais ingênua do escriba — parar na paz; senão virar o bit do primeiro literal da
> primeira cláusula sem par — e mede, em contraexemplos concretos de duas variáveis, que ela não satisfaz o
> gate D na forma estrita.
>
> ## O que fica provado
>
> 1. `parede_d_estrito_medida` [REAL] — por `decide`: na fórmula `phiEx` (duas variáveis), o ponto
>    `(falso, falso)` tem altura 1 e o passo ingênuo o leva a um ponto de altura 2 (nem estaciona nem reduz:
>    aumenta).
> 2. `parede_do_ciclo_medida` [REAL] — por cálculo (`decide`, com `funext`/`fin_cases` nos pontos): na
>    fórmula insatisfazível `phiCiclo` (`x₀` e `¬x₀`), o passo ingênuo leva `(falso, falso)` a
>    `(verdadeiro, falso)` e `(verdadeiro, falso)` a `(falso, falso)`, os dois com altura 1. Um ciclo de dois
>    pontos distintos: a iteração do passo ingênuo a partir deles não estaciona [DERIVED da troca; não há
>    teorema separado de não terminação].
> 3. ★ `o_gate_D_estrito_e_falso_para_o_passo_ingenuo` [REAL] — com `n = 2`, é falso que, para toda fórmula e
>    todo ponto de altura não nula, o passo ingênuo estacione ou reduza estritamente a altura (a forma do
>    campo `progresso` de `GatesDaDescida`, aplicada ao passo ingênuo).
> 4. A forma corrigida, só nomeada (definições, sem teorema): `DinamicaComEspectro` (o passo recebe o
>    espectro) e `gateDlinha` (D′: o gate D com o espectro no laço).
>
> ## Leitura
>
> A parede não falsifica a descida pinada: mostra que ESTE passo, o ingênuo, não satisfaz o gate D estrito com
> `n = 2`. Não mostra que todo passo sem memória falhe, e o gate D sozinho é satisfeito por um passo que fica
> sempre parado: o valor da parede está em reprovar este passo.
> Leitura [INPUT/ONTO]: o rastro da imagem é o neutrino, o gradiente; nos contraexemplos medidos, o passo
> ingênuo sobe ou cicla; a morte paga um bit e o espectro cresce; o estado da descida é o espectro, não o ponto.
>
> ## O que NÃO se afirma
>
> * Nada aqui prova os gates D′, G, T: são hipóteses nomeadas; a prova de D′ para uma dinâmica concreta não
>   está nesta pedra.
> * Nada aqui decide SAT nem afirma que algum procedimento o decide em tempo polinomial. O gate do Instituto
>   segue de pé e nomeado.
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo. Validade no kernel não é creditação.

**def** `TGLExt.AparedeDoPassoIngenuo.primeiraSemPar`

> [DEF] A primeira cláusula sem par (o escriba lê na ordem).

```lean
def primeiraSemPar {n : ℕ} (φ : CNF n) (x : Fin n → Bool) : Option (Clausula n) :=
  φ.find? fun C => ! satisfeita C x
```

**def** `TGLExt.AparedeDoPassoIngenuo.passoIngenuo`

> [DEF] O passo ingênuo: para na paz (nenhuma cláusula sem par); na cláusula vazia, estaciona (poço
> imediato — a cláusula vazia não tem quem a sirva); senão vira o bit do primeiro literal da primeira
> cláusula sem par.

```lean
def passoIngenuo {n : ℕ} (φ : CNF n) (x : Fin n → Bool) : Fin n → Bool :=
  match primeiraSemPar φ x with
  | none => x
  | some [] => x
  | some (l :: _) => virar l.var x
```

**def** `TGLExt.AparedeDoPassoIngenuo.pt`

> O ponto de dois bits.

```lean
def pt (b0 b1 : Bool) : Fin 2 → Bool := fun i => if i = 0 then b0 else b1
```

**def** `TGLExt.AparedeDoPassoIngenuo.phiEx`

> A fórmula do contraexemplo do gate estrito: `x₀`; `¬x₀ ∨ x₁`; `¬x₀`.

```lean
def phiEx : CNF 2 := [[⟨0, true⟩], [⟨0, false⟩, ⟨1, true⟩], [⟨0, false⟩]]
```

**theorem** `TGLExt.AparedeDoPassoIngenuo.parede_d_estrito_medida` (proof elided · prova elidida)

> ★ A PAREDE DO GATE ESTRITO, MEDIDA: o ponto `(falso, falso)` tem altura 1; o passo ingênuo o leva à
> altura 2 — nem estaciona nem reduz: aumenta.

```lean
theorem parede_d_estrito_medida :
    custoCNF phiEx (pt false false) = 1
      ∧ custoCNF phiEx (passoIngenuo phiEx (pt false false)) = 2 := …
```

**def** `TGLExt.AparedeDoPassoIngenuo.phiCiclo`

> A fórmula do ciclo: `x₀` e `¬x₀` — insatisfazível.

```lean
def phiCiclo : CNF 2 := [[⟨0, true⟩], [⟨0, false⟩]]
```

**theorem** `TGLExt.AparedeDoPassoIngenuo.parede_do_ciclo_medida` (proof elided · prova elidida)

> ★ A PAREDE DO CICLO, MEDIDA: o passo ingênuo troca `(falso, falso)` com `(verdadeiro, falso)`, os dois
> com altura 1 — um ciclo de dois pontos, sem estacionamento nesses pontos.

```lean
theorem parede_do_ciclo_medida :
    passoIngenuo phiCiclo (pt false false) = pt true false
      ∧ passoIngenuo phiCiclo (pt true false) = pt false false
      ∧ custoCNF phiCiclo (pt false false) = 1
      ∧ custoCNF phiCiclo (pt true false) = 1 := …
```

**theorem** `TGLExt.AparedeDoPassoIngenuo.o_gate_D_estrito_e_falso_para_o_passo_ingenuo` (proof elided · prova elidida)

> ★★ **O GATE D ESTRITO É FALSO PARA O PASSO INGÊNUO** (com `n = 2`): há fórmula e ponto, fora do
> veredito, em que o passo nem estaciona nem reduz a altura.

```lean
theorem o_gate_D_estrito_e_falso_para_o_passo_ingenuo :
    ¬ (∀ (φ : CNF 2) (x : Fin 2 → Bool), custoCNF φ x ≠ 0 →
        passoIngenuo φ x = x ∨ custoCNF φ (passoIngenuo φ x) < custoCNF φ x) := …
```

**structure** `TGLExt.AparedeDoPassoIngenuo.DinamicaComEspectro`

> [DEF] A dinâmica com o espectro no laço: o passo recebe o espectro, o que já foi lido. Só os campos
> são nomeados; nenhuma propriedade é provada sobre esta estrutura aqui. Leitura [INPUT/ONTO]: o estado da
> descida é o espectro, não o ponto — a leitura nunca desmente a leitura.

```lean
structure DinamicaComEspectro (n : ℕ) where
  passo : CNF n → Espectro n → (Fin n → Bool) → Fin n → Bool
  eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)
  ressurreicao : CNF n → Espectro n → (Fin n → Bool)
```

**def** `TGLExt.AparedeDoPassoIngenuo.gateDlinha`

> [DEF] O gate D na forma corrigida (D′), uma proposição nomeada, não um teorema: com o espectro no
> laço, fora do veredito o passo ou está pinado ou reduz a altura. Leitura [INPUT/OPEN]: que os poços não
> se repitam dependeria de o espectro crescer a cada poço; isso não está no tipo do gate G nem é provado
> aqui.

```lean
def gateDlinha {n : ℕ} (d : DinamicaComEspectro n) : Prop :=
  ∀ (φ : CNF n) (S : Espectro n) (x : Fin n → Bool),
    custoCNF φ x ≠ 0 → d.passo φ S x = x ∨ custoCNF φ (d.passo φ S x) < custoCNF φ x
```

### `TGLExt.AParedeDoSpan` · v415 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AParedeDoSpan.lean)

> # A parede do span: um eixo pode estar no span dos eixos lidos sem estar na lista deles
>
> ## O que é
>
> O span dos eixos lidos, por xor (a soma em GF(2) de uma sub-lista), e um contraexemplo de duas variáveis: um eixo
> fora da lista dos eixos lidos, mas no span deles, não divide o resíduo. Logo checar a pertença à lista não basta
> para garantir que a leitura de um eixo novo divida o resíduo; a checagem que serve a esse fim é a pertença ao span.
>
> ## O que fica provado [REAL]
>
> 1. `xorComb` e `eixoNoSpan` [INPUT, definições]: a combinação por xor de uma lista de eixos e a pertença de um eixo
>    ao span de uma lista de eixos (existe uma sub-lista cuja combinação por xor é o eixo).
> 2. ★ `a_parede_do_eixo_no_span`: com o espectro `S2 = [(eixo0, 1), (eixo1, 0)]` em duas variáveis, todo ponto que
>    serve `S2` tem paridade 1 no eixo `eixo01 = {x₀, x₁}`: dentro do resíduo a paridade nesse eixo é constante, e a
>    leitura desse eixo não divide o resíduo. Prova por `decide`.
> 3. `o_eixo01_esta_no_span`: `eixo01` está no span de `[eixo0, eixo1]` (é o xor dos dois).
> 4. ★ `o_eixo_no_span_nao_esta_na_lista`: `eixo01` não está na lista `[eixo0, eixo1]`. Prova por `decide`.
> 5. `gateG2linha` [INPUT, definição; contrato nomeado, não teorema]: para uma função `eixoDaMorte`, toda fórmula, todo
>    espectro e todo ponto que o serve, o eixo `eixoDaMorte φ w` está fora do span dos eixos do espectro.
>
> ## O que NÃO se afirma
>
> * O contraexemplo é um espectro e um eixo explícitos em duas variáveis; não é o eixo da morte de uma fórmula.
>   Nada aqui diz, para fórmula alguma, que o eixo da morte (`eixoDaMorteDe`) caia no span.
> * A hipótese `hdiv` dos teoremas do laço de `OProcessoDaLuz` checa a pertença à lista (`∉ S.map Prod.fst`), não ao
>   span. Medido em `TGLExt.AVacuidadeDosContratos`: `hdiv` e `hpoco` não valem juntas para nenhum `n` e nenhuma
>   fórmula (`gates_do_processo_insatisfaziveis`; `hpoco_falso`: a descida do laço não recebe o espectro). Um teorema
>   que toma as duas como hipótese vale no vazio e não diz nada sobre fórmula alguma. Esta pedra não toma nenhuma das
>   duas como hipótese.
> * `gateG2linha` é só definição: este módulo não prova que alguma função `eixoDaMorte` o cumpra, nem que um eixo fora
>   do span tome os dois valores dentro do resíduo (resíduo não vazio) [OPEN]. A pista desse lema é a dualidade em
>   GF(2): o anulador do núcleo é o span das linhas [KNOWN, álgebra linear; não está neste módulo].
> * A refutação de `gateG2linha` como está escrito é esperada, e não é medida no kernel [DERIVED, argumento por cálculo
>   fora do kernel; não há teorema `gateG2linha_insatisfazivel`]: para todo `w`, o espectro dos `n` eixos unitários,
>   com os valores lidos no próprio `w`, é servido por `w`, e os seus eixos geram todo o cubo; logo `eixoDaMorte φ w`
>   está no span, para toda função `eixoDaMorte` e todo `n`, desde que `CNF n` tenha habitante (com `n = 0`, até o
>   espectro vazio basta). Se a refutação vale, um teorema que tome `gateG2linha` como hipótese vale no vazio e não …

**def** `TGLExt.AparedeDoSpan.xorComb`

> [INPUT, definição] A combinação por xor de uma lista de eixos (a soma em GF(2) da lista).

```lean
def xorComb {n : ℕ} (l : List (Fin n → Bool)) : Fin n → Bool := l.foldl xorPonto (fun _ => false)
```

**def** `TGLExt.AparedeDoSpan.eixoNoSpan`

> [INPUT, definição] O eixo no span do espectro: é a combinação por xor de uma sub-lista dos eixos lidos.

```lean
def eixoNoSpan {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool) : Prop :=
  ∃ sub : List (Fin n → Bool), sub ⊆ axes ∧ xorComb sub = a
```

**def** `TGLExt.AparedeDoSpan.eixo0`

> O eixo da variável 0.

```lean
def eixo0 : Fin 2 → Bool := fun i => if i = 0 then true else false
```

**def** `TGLExt.AparedeDoSpan.eixo1`

> O eixo da variável 1.

```lean
def eixo1 : Fin 2 → Bool := fun i => if i = 0 then false else true
```

**def** `TGLExt.AparedeDoSpan.eixo01`

> O eixo das duas variáveis: o xor dos dois.

```lean
def eixo01 : Fin 2 → Bool := fun _ => true
```

**def** `TGLExt.AparedeDoSpan.S2`

> O espectro do contraexemplo: `x₀ ↦ 1`, `x₁ ↦ 0`. O resíduo é o ponto único (verdadeiro, falso) [DERIVED, por
> cálculo; não é teorema deste módulo, que prova só a paridade constante em `eixo01`].

```lean
def S2 : Espectro2 2 := [(eixo0, 1), (eixo1, 0)]
```

**theorem** `TGLExt.AparedeDoSpan.a_parede_do_eixo_no_span` (proof elided · prova elidida)

> ★ **A PAREDE DO EIXO NO SPAN** [REAL]: dentro do resíduo de `S2`, a paridade no eixo `{x₀, x₁}` é constante
> `1`; a leitura desse eixo não divide o resíduo. Vale para este espectro e este eixo explícitos, não para o eixo da
> morte de uma fórmula. Prova por `decide`.

```lean
theorem a_parede_do_eixo_no_span :
    ∀ x : Fin 2 → Bool, serveEspectro2 x S2 = true → paridade2 x eixo01 = 1 := …
```

**theorem** `TGLExt.AparedeDoSpan.o_eixo01_esta_no_span` (proof elided · prova elidida)

> [REAL] O eixo das duas variáveis está no span dos dois eixos unitários: `eixo01 = eixo0 ⊞ eixo1`.

```lean
theorem o_eixo01_esta_no_span : eixoNoSpan [eixo0, eixo1] eixo01 := …
```

**theorem** `TGLExt.AparedeDoSpan.o_eixo_no_span_nao_esta_na_lista` (proof elided · prova elidida)

> ★ **A CHECAGEM PELA LISTA NÃO BASTA** [REAL]: o eixo no span não está na lista dos eixos lidos; uma checagem por
> pertença à lista o deixaria passar como eixo novo, embora a sua leitura não divida o resíduo. Prova por `decide`.

```lean
theorem o_eixo_no_span_nao_esta_na_lista : eixo01 ∉ [eixo0, eixo1] := …
```

**def** `TGLExt.AparedeDoSpan.gateG2linha`

> [INPUT, definição; contrato nomeado] **G2′**: o eixo lido pela morte é transversal, fora do span dos eixos do
> espectro, para toda fórmula, todo espectro e todo ponto que o serve. É hipótese, não teorema: este módulo não prova
> que alguma função o cumpra, nem que um eixo fora do span tome os dois valores dentro do resíduo [OPEN]. A refutação
> como está escrito é esperada (os eixos unitários lidos no próprio ponto geram todo o cubo), mas não é medida no kernel
> [DERIVED, fora do kernel].

```lean
def gateG2linha {n : ℕ} (eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)) : Prop :=
  ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    serveEspectro2 w S = true → ¬ eixoNoSpan (S.map Prod.fst) (eixoDaMorte φ w)
```

### `TGLExt.APodaFechaOContorno` · v415 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/APodaFechaOContorno.lean)

> # A busca com a poda
>
> ## O que é
>
> A busca com volta atrás sobre as portas limpas. Na cláusula sem par, o laço registra a melhor porta limpa (a de tensão mínima)
> e guarda o ponto de escolha (o espectro de antes e as portas restantes). Quando nenhuma porta limpa resta, volta ao ponto mais
> recente com portas e tenta a próxima; o ponto esgotado sai da pilha; a pilha vazia é o silêncio.
>
> ## O que fica provado [REAL]
>
> 1. `oMelhorDe`, `limpasDe`, `mesmaLiteral`, `lacoComPoda`, `processoComPoda` [DEF]: a busca.
> 2. ★★ `o_eco_da_poda_e_fiel`: a busca só responde com ponto de custo zero.
> 3. ★★ `a_medida_a_poda_atravessa_os_tres_muros`: a busca responde com eco em `phiTrap`, `phiCE` e `phiFofa2` (por `decide`).
> 4. ★★ `a_medida_a_poda_e_honesta`: a busca responde com silêncio numa fórmula sem solução e com eco nas fórmulas pequenas das
>    pedras anteriores (por `decide`).
>
> ## O que NÃO se afirma
>
> * Que a busca responda com eco em toda fórmula que tem solução (que a pilha esgotada só venha quando não há solução): segue
>   [OPEN].
> * Uma cota polinomial para o número de passos: o número de revisões pode crescer com a fórmula, e a cota segue [OPEN].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.APodaFechaOContorno.oMelhorDe`

> [DEF] O melhor de uma lista de literais pelo custo do retorno (o primeiro no empate).

```lean
def oMelhorDe {n : ℕ} (φ : CNF n) (S : Espectro2 n) : List (Literal n) → Option (Literal n) :=
  fun ls => ls.foldl (fun acc l => match acc with
    | none => some l
    | some m => if custoDoRetorno φ S l < custoDoRetorno φ S m then some l else some m) none
```

**def** `TGLExt.APodaFechaOContorno.limpasDe`

> [DEF] As portas limpas de uma cláusula morta: retornáveis e não-condenadas pelo campo.

```lean
def limpasDe {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) : List (Literal n) :=
  C.filter (fun l => retornoUtil S l && !condenadaNoCampo φ S l)
```

**def** `TGLExt.APodaFechaOContorno.mesmaLiteral`

> [DEF] A mesma literal (por campos: a estrutura não tem BEq).

```lean
def mesmaLiteral {n : ℕ} (q r : Literal n) : Bool := (q.var == r.var) && (q.pos == r.pos)
```

**def** `TGLExt.APodaFechaOContorno.lacoComPoda`

> [DEF] **O LAÇO COM A PODA**: a morte registra a melhor porta limpa e empilha o ponto de escolha (o
> espectro de antes, as portas restantes); quando nenhuma porta limpa resta — o detector do
> retorno-silêncio, provado correto —, o processo revisa: volta ao ponto mais recente com portas e tenta a
> próxima; o ponto esgotado sobe; a pilha vazia é o silêncio honesto.

```lean
def lacoComPoda {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) →
      (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x, _ => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x, pilha =>
    let w := …
```

**def** `TGLExt.APodaFechaOContorno.processoComPoda`

> [DEF] O processo com a poda: o campo fala o fecho; o laço com a poda corre da pilha vazia.

```lean
def processoComPoda {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComPoda φ fuel S₀ (ressurreicaoConstrutiva S₀) []
```

**theorem** `TGLExt.APodaFechaOContorno.o_eco_da_poda_e_fiel` (proof elided · prova elidida)

> ★★ **O ECO DA PODA É FIEL**: o laço com a poda só responde com ponto de custo zero — nunca inventa
> luz, revise o que revisar.

```lean
theorem o_eco_da_poda_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (pilha : List (Espectro2 n × List (Literal n)))
      (S' : Espectro2 n),
      lacoComPoda φ fuel S x pilha = (some w, S') → custoCNF φ w = 0 := …
```

**theorem** `TGLExt.APodaFechaOContorno.a_medida_a_poda_atravessa_os_tres_muros` (proof elided · prova elidida)

> ★★ O laço com a poda responde com eco na armadilha do empate, em `phiCE` e na fórmula de paridade par; em cada uma
> delas uma das regras locais responde com silêncio.

```lean
theorem a_medida_a_poda_atravessa_os_tres_muros :
    (processoComPoda phiTrap 10 (fun _ => false)).1.isSome = true
    ∧ (processoComPoda phiCE 10 (fun _ => false)).1.isSome = true
    ∧ (processoComPoda phiFofa2 10 (fun _ => false)).1.isSome = true := …
```

**theorem** `TGLExt.APodaFechaOContorno.a_medida_a_poda_e_honesta` (proof elided · prova elidida)

> ★★ **A PODA É HONESTA E SÃ**: a insatisfazível cala (a pilha esgota — o campo inteiro varrido), e a
> sanidade segue (a fofa, a cadeia, a phiMedida).

```lean
theorem a_medida_a_poda_e_honesta :
    (processoComPoda ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 10 (fun _ => false)).1 = none
    ∧ (processoComPoda phiFofa 10 (fun _ => false)).1.isSome = true
    ∧ (processoComPoda phiCadeia 10 (fun _ => false)).1.isSome = true := …
```

