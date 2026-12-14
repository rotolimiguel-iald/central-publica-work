<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 120 of 138 · parte 120 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_119.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_121.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.SimCompleta` · v413 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SimCompleta.lean)

**abbrev** `TGLExt.SimTM2.Lit`

```lean
private abbrev Lit := ℕ × Bool
```

**def** `TGLExt.SimTM2.hit`

```lean
private def hit (bs : List Bool) (p : Lit) : Bool := bs[p.1]? == some p.2
```

**def** `TGLExt.SimTM2.clauseCost`

```lean
private def clauseCost (c : List Lit) : ℕ :=
  4 * (c.map Prod.fst).sum + 10 * c.length + (codificaClausula c).length + 1
```

**def** `TGLExt.SimTM2.formulaCost`

```lean
private def formulaCost (f : List (List Lit)) : ℕ :=
  4 * (f.flatten.map Prod.fst).sum + 10 * f.flatten.length + (codificaFormula f).length + f.length
```

**theorem** `TGLExt.SimTM2.encC_cons` (proof elided · prova elidida)

```lean
private theorem encC_cons (p : Lit) (c : List Lit) :
    codificaClausula (p::c) = codificaLiteral p ++ codificaClausula c := …
```

**theorem** `TGLExt.SimTM2.encF_cons` (proof elided · prova elidida)

```lean
private theorem encF_cons (c : List Lit) (f : List (List Lit)) :
    codificaFormula (c::f) = codificaClausula c ++ codificaFormula f := …
```

**theorem** `TGLExt.SimTM2.costC_cons` (proof elided · prova elidida)

```lean
private theorem costC_cons (p : Lit) (c : List Lit) :
    clauseCost (p::c) = 4*p.1 + 10 + (codificaLiteral p).length + clauseCost c := …
```

**theorem** `TGLExt.SimTM2.costF_cons` (proof elided · prova elidida)

```lean
private theorem costF_cons (c : List Lit) (f : List (List Lit)) :
    formulaCost (c::f) = clauseCost c + formulaCost f := …
```

**theorem** `TGLExt.SimTM2.safeTail` (proof elided · prova elidida)

```lean
private theorem safeTail (c : List Lit) (tail : Word) :
    (codificaClausula c ++ tail).head? ≠ some Simbolo.tick := …
```

**def** `TGLExt.SimTM2.clauseExit`

```lean
private def clauseExit (b : Bool) (t : Estado) (i tail : Word) : Config :=
  if b then cfg .lerClausula t i tail [] []
  else cfg .limparFormula (t.1,false,t.2.2) i (.fimC :: tail) [] []
```

**theorem** `TGLExt.SimTM2.clause_run` (proof elided · prova elidida)

> Ao satisfazer a cláusula, a máquina alcança a próxima. Ao esgotá-la,
> começa a limpeza com o terminador da cláusula ainda na fita.

```lean
private theorem clause_run (c : List Lit) (tail : Word) (bs : List Bool) (s : Estado)
    (entry : Rotulo) (he : entry = .lerClausula ∨ entry = .proximoLiteralCheck) :
    ∃ t : Estado, Runs (clauseCost c)
      (cfg entry s (codificaBits bs) (codificaClausula c ++ tail) [] [])
      (clauseExit (c.any (hit bs)) t (codificaBits bs) tail) := …
```

**theorem** `TGLExt.SimTM2.eval_cons` (proof elided · prova elidida)

```lean
private theorem eval_cons (c : List Lit) (f : List (List Lit)) (bs : List Bool) :
    verificaNaFita (c::f) bs = (c.any (hit bs) && verificaNaFita f bs) := …
```

**theorem** `TGLExt.SimTM2.formula_run` (proof elided · prova elidida)

```lean
private theorem formula_run (f : List (List Lit)) (bs : List Bool) (s : Estado) :
    Runs (formulaCost f + ((codificaFormula f).length + bs.length + 3))
      (cfg .lerClausula s (codificaBits bs) (codificaFormula f) [] [])
      (Turing.haltList aMaquinaTM2 [verificaNaFita f bs]) := …
```

**theorem** `TGLExt.SimTM2.simulacao_completa` (proof elided · prova elidida)

> Para toda entrada crua, o TM2 para com o bit do verificador dentro
> da soma dos limites de cada fase.

```lean
theorem simulacao_completa : ASimulacaoCompleta := …
```

**theorem** `TGLExt.SimTM2.verificacao_tm2_polinomial` (proof elided · prova elidida)

```lean
theorem verificacao_tm2_polinomial : ObjetivoTM2Polinomial := …
```

**theorem** `TGLExt.SimTM2.passos_em_letras_e_bits` (proof elided · prova elidida)

> Com uma atribuição fornecida de n bits, a máquina escreve o bit de custo
> zero dentro de um polinômio fixo nas letras da fórmula e em n.

```lean
theorem passos_em_letras_e_bits {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    Nonempty (Turing.TM2OutputsInTime aMaquinaTM2
      (codificaEntrada (aFormulaNaFita φ, aAtribuicaoNaFita x))
      (some [decide (custoCNF φ x = 0)]) (20 * ((letras φ + 1) * (n + 1)) + 25)) := …
```

### `TGLExt.SimExterior` · v413 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SimExterior.lean)

**theorem** `TGLExt.SimTM2.same_tapes` (proof elided · prova elidida)

```lean
private theorem same_tapes (l : Option Rotulo) (v : Estado)
    (a b : (k : PilhaK) → List (stackAlphabet k)) (h : ∀ k, a k = b k) :
    some (⟨l, v, a⟩ : Config) = some (⟨l, v, b⟩ : Config) := …
```

**theorem** `TGLExt.SimTM2.literal_avoids` (proof elided · prova elidida)

> Os marcadores de polaridade e os ticks de um literal não contêm delimitadores.

```lean
private theorem literal_avoids (p : ℕ × Bool) (stop : Simbolo)
    (ht : Simbolo.tick ≠ stop) (hp : Simbolo.litT ≠ stop) (hn : Simbolo.litF ≠ stop) :
    stop ∉ codificaLiteral p := …
```

**theorem** `TGLExt.SimTM2.no_end_inside` (proof elided · prova elidida)

```lean
private theorem no_end_inside (c : List (ℕ × Bool)) :
    Simbolo.fimC ∉ c.flatMap codificaLiteral := …
```

**theorem** `TGLExt.SimTM2.no_separator` (proof elided · prova elidida)

```lean
private theorem no_separator (f : List (List (ℕ × Bool))) :
    Simbolo.sep ∉ codificaFormula f := …
```

**theorem** `TGLExt.SimTM2.load_prefix` (proof elided · prova elidida)

> Leitura até a divisória. O prefixo consumido fica invertido na pilha de trabalho.

```lean
private theorem load_prefix (xs work bits : List Simbolo) (s : Estado)
    (guard : Simbolo.sep ∉ xs) :
    ∃ t : Estado, Runs (xs.length + 1)
      (cfg .preparar s (xs ++ .sep :: bits) [] work [])
      (cfg .reverter t bits [] (xs.reverse ++ work) []) := …
```

**theorem** `TGLExt.SimTM2.reverse_work` (proof elided · prova elidida)

> A segunda transferência restaura a ordem de todas as letras da fórmula.

```lean
private theorem reverse_work (work form bits : List Simbolo) (s : Estado) :
    ∃ t : Estado, Runs (work.length + 1)
      (cfg .reverter s bits form work [])
      (cfg .lerClausula t bits (work.reverse ++ form) [] []) := …
```

**theorem** `TGLExt.SimTM2.initial_cfg` (proof elided · prova elidida)

```lean
private theorem initial_cfg (input : List Simbolo) :
    Turing.initList aMaquinaTM2 input = cfg .preparar (none,false,false) input [] [] [] := …
```

**theorem** `TGLExt.SimTM2.prepare_run` (proof elided · prova elidida)

```lean
theorem prepare_run (f : List (List (ℕ × Bool))) (bs : List Bool) :
    ∃ t : Estado, Runs (2*((codificaFormula f).length+1))
      (Turing.initList aMaquinaTM2 (codificaEntrada (f,bs)))
      (cfg .lerClausula t (codificaBits bs) (codificaFormula f) [] []) := …
```

**theorem** `TGLExt.SimTM2.skip_prefix` (proof elided · prova elidida)

> Elimina as letras até o fim da cláusula, consumindo também o terminador.

```lean
private theorem skip_prefix (xs tail i : List Simbolo) (s : Estado)
    (guard : Simbolo.fimC ∉ xs) :
    ∃ t : Estado, Runs (xs.length + 1)
      (cfg .saltarResto s i (xs ++ .fimC :: tail) [] [])
      (cfg .lerClausula t i tail [] []) := …
```

**theorem** `TGLExt.SimTM2.skip_run` (proof elided · prova elidida)

```lean
theorem skip_run (c : List (ℕ × Bool)) (tail i : List Simbolo) (s : Estado) :
    ∃ t : Estado, Runs (codificaClausula c).length
      (cfg .saltarResto s i (codificaClausula c ++ tail) [] [])
      (cfg .lerClausula t i tail [] []) := …
```

**theorem** `TGLExt.SimTM2.halt_cfg` (proof elided · prova elidida)

```lean
private theorem halt_cfg (b : Bool) :
    Turing.haltList aMaquinaTM2 [b] =
      (⟨none,(none,false,false),tapes [] [] [] [] [b]⟩ : Config) := …
```

**theorem** `TGLExt.SimTM2.clean_input` (proof elided · prova elidida)

> Esvaziar a entrada conserva o resultado e termina com todas as pilhas auxiliares vazias.

```lean
private theorem clean_input (v : Option Simbolo) (b r : Bool) (i : List Simbolo) :
    Runs (i.length+2) (cfg .limparEntrada (v,b,r) i [] [] [])
      (Turing.haltList aMaquinaTM2 [b]) := …
```

**theorem** `TGLExt.SimTM2.clean_run` (proof elided · prova elidida)

```lean
theorem clean_run (v : Option Simbolo) (b r : Bool) (i f : List Simbolo) :
    Runs (f.length+i.length+3) (cfg .limparFormula (v,b,r) i f [] [])
      (Turing.haltList aMaquinaTM2 [b]) := …
```

### `TGLExt.SimLiteral` · v413 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SimLiteral.lean)

**abbrev** `TGLExt.SimTM2.Tape`

```lean
private abbrev Tape := List Simbolo
```

**abbrev** `TGLExt.SimTM2.Ticks`

```lean
private abbrev Ticks (i : ℕ) := List.replicate i Simbolo.tick
```

**abbrev** `TGLExt.SimTM2.bitSymbol`

```lean
private abbrev bitSymbol (b : Bool) : Simbolo := if b then .um else .zero
```

**abbrev** `TGLExt.SimTM2.nextLabel`

```lean
private abbrev nextLabel (answer : Bool) : Rotulo :=
  if answer then .saltarResto else .proximoLiteralCheck
```

**abbrev** `TGLExt.SimTM2.branchLabel`

```lean
private abbrev branchLabel (answer : Bool) : Rotulo :=
  if answer then .clausulaSatisfeita else .proximoLiteral
```

**theorem** `TGLExt.SimTM2.sameLiteralTapes` (proof elided · prova elidida)

```lean
private theorem sameLiteralTapes (l : Option Rotulo) (v : Estado)
    (a b : (k : PilhaK) → List (stackAlphabet k)) (h : ∀ k, a k = b k) :
    some (⟨l, v, a⟩ : Config) = some (⟨l, v, b⟩ : Config) := …
```

**theorem** `TGLExt.SimTM2.moveTicks` (proof elided · prova elidida)

> Passa todos os ticks do literal para a pilha de trabalho. O primeiro símbolo
> da continuação é preservado, mesmo quando a continuação é vazia.

```lean
private theorem moveTicks (i a : ℕ) (tail input : Tape)
    (safe : tail.head? ≠ some Simbolo.tick) (h : Option Simbolo) (pol route : Bool) :
    ∃ h', Runs (i+1)
      (cfg .andarTicks (h,pol,route) input (Ticks i ++ tail) (Ticks a) [])
      (cfg .andarBits (h',pol,false) input tail (Ticks (a+i)) []) := …
```

**theorem** `TGLExt.SimTM2.restoreBits` (proof elided · prova elidida)

> Os bits salvos formam uma pilha em ordem inversa. Restaurá-la devolve os
> bits à testemunha e deixa o depósito vazio antes de saltar.

```lean
private theorem restoreBits (saved input tail : Tape) (h : Option Simbolo) (flag ok : Bool) :
    ∃ t, Runs (saved.length+1)
      (cfg .restaurar (h,flag,ok) input tail [] saved)
      (cfg (nextLabel ok) t (saved.reverse ++ input) tail [] []) := …
```

**theorem** `TGLExt.SimTM2.compareBit` (proof elided · prova elidida)

```lean
private theorem compareBit (found : Option Bool) (pol route : Bool) (saved input tail : Tape) :
    ∃ t, Runs (saved.length+3)
      (cfg .comparar (found.map bitSymbol,pol,route) input tail [] saved)
      (cfg (nextLabel (found == some pol)) t (saved.reverse ++ input) tail [] []) := …
```

**theorem** `TGLExt.SimTM2.discardTicks` (proof elided · prova elidida)

> Se a testemunha acabar cedo, a máquina consome o índice restante e compara
> com none. Nenhuma polaridade satisfaz um literal cujo bit está ausente.

```lean
private theorem discardTicks (i : ℕ) (tail saved : Tape) (h : Option Simbolo) (pol route : Bool) :
    Runs (i+1) (cfg .esvaziarTicks (h,pol,route) [] tail (Ticks i) saved)
      (cfg .comparar (none,pol,true) [] tail [] saved) := …
```

**theorem** `TGLExt.SimTM2.lookupBit` (proof elided · prova elidida)

```lean
private theorem lookupBit (i : ℕ) (bs : List Bool) (saved tail : Tape)
    (h : Option Simbolo) (pol route : Bool) :
    ∃ t, Runs (2*i + saved.length + 6)
      (cfg .andarBits (h,pol,route) (codificaBits bs) tail (Ticks i) saved)
      (cfg (nextLabel (bs[i]? == some pol)) t (saved.reverse ++ codificaBits bs) tail [] []) := …
```

**theorem** `TGLExt.SimTM2.literal_run` (proof elided · prova elidida)

> Uma leitura real do TM2 verifica o literal, consome somente sua codificação
> e restitui a testemunha inteira, também para índices fora da fita.

```lean
theorem literal_run (p : ℕ × Bool) (bs : List Bool) (tail : List Simbolo)
    (safe : tail.head? ≠ some Simbolo.tick) (s : Estado) :
    ∃ t : Estado, Runs (4*p.1+9)
      (cfg .lerLiteral s (codificaBits bs) (codificaLiteral p ++ tail) [] [])
      (cfg (if (bs[p.1]? == some p.2) then .saltarResto else .proximoLiteralCheck)
        t (codificaBits bs) tail [] []) := …
```

### `TGLExt.SondaContagem` · v413 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SondaContagem.lean)

> # O produtor da leitura β conta as soluções
>
> A leitura β (`Codex.EntregaBeta`) deixa como hipótese `hr` um produtor `reader : CNF n → ℕ` cujo numerador
> diádico aproxima a soma normalizada com erro ≤ 1/(4·2ⁿ), no relógio `clock m n` fixado por β. Este módulo prova
> três coisas sobre essa hipótese de precisão:
>
> 1. ela é habitada: o numerador `4 · contaSolucoes φ` a cumpre;
> 2. ela determina o número de soluções: todo produtor que a cumpre dá `(reader φ + 1) / 4 = contaSolucoes φ`;
> 3. com `TGLExt.TraducaoTuring.o_que_sou_das_solucoes`, esse número dividido por 2ⁿ é a leitura
>    `oQueSou (nomeDasSolucoes (custoCNF φ))`.
>
> Logo o produtor que falta é essa leitura escrita na fita: contar as soluções de toda CNF, não só decidir se há
> uma. A decisão `2 ≤ reader φ` é `0 < contaSolucoes φ`.

**def** `TGLExt.SondaContagem.contaSolucoes`

> O número de soluções da fórmula: as atribuições de custo zero.

```lean
def contaSolucoes (φ : CNF n) : ℕ :=
  (Finset.univ.filter (fun x : Fin n → Bool => custoCNF φ x = 0)).card
```

**theorem** `TGLExt.SondaContagem.sat_sse_ha_solucao` (proof elided · prova elidida)

> A fórmula é satisfazível exatamente quando há ao menos uma solução.

```lean
theorem sat_sse_ha_solucao (φ : CNF n) : SAT φ ↔ 0 < contaSolucoes φ := …
```

**theorem** `TGLExt.SondaContagem.a_soma_cobre_as_solucoes` (proof elided · prova elidida)

> Cada solução pesa exatamente 1 na soma; as demais atribuições pesam ≥ 0.

```lean
theorem a_soma_cobre_as_solucoes (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    (contaSolucoes φ : ℝ) ≤ weightedSum c k φ := …
```

**theorem** `TGLExt.SondaContagem.a_soma_passa_das_solucoes_por_menos_de_um_quarto` (proof elided · prova elidida)

> No relógio de β, o que não é solução soma menos de 1/4.

```lean
theorem a_soma_passa_das_solucoes_por_menos_de_um_quarto (c : TGLCoupling) (k : ℕ) (φ : CNF n)
    (hk : ((n : ℝ) + 2) * Real.log 2 / c.beta < k) :
    weightedSum c k φ < (contaSolucoes φ : ℝ) + 1 / 4 := …
```

**theorem** `TGLExt.SondaContagem.dyadic_em_reais` (proof elided · prova elidida)

> O numerador diádico em reais: `dyadic n j = (j/4)/2ⁿ`.

```lean
theorem dyadic_em_reais (j : ℕ) : ((dyadic n j : ℚ) : ℝ) = ((j : ℝ) / 4) / (2 : ℝ) ^ n := …
```

**theorem** `TGLExt.SondaContagem.o_numerador_determina` (proof elided · prova elidida)

> O numerador que aproxima a soma com erro ≤ 1/4 determina o número de soluções.

```lean
theorem o_numerador_determina (j K : ℕ) (W : ℝ) (hlo : (K : ℝ) ≤ W) (hhi : W < (K : ℝ) + 1 / 4)
    (h : |(j : ℝ) / 4 - W| ≤ 1 / 4) : (j + 1) / 4 = K := …
```

**theorem** `TGLExt.SondaContagem.o_contador_cumpre_a_precisao` (proof elided · prova elidida)

> ★ O CONTADOR CUMPRE A PRECISÃO: o numerador `4 · contaSolucoes φ` satisfaz a hipótese de precisão `hr`,
> para toda fórmula; a hipótese é habitada.

```lean
theorem o_contador_cumpre_a_precisao (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (φ : CNF n) :
    |(dyadic n (4 * contaSolucoes φ) : ℝ) - normalizedSum c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ) ^ n) := …
```

**theorem** `TGLExt.SondaContagem.todo_produtor_com_a_precisao_conta_as_solucoes` (proof elided · prova elidida)

> ★ TODO PRODUTOR COM A PRECISÃO CONTA AS SOLUÇÕES: qualquer `reader` que cumpra a hipótese de precisão `hr`
> devolve, em cada fórmula, o número de soluções: `(reader φ + 1) / 4 = contaSolucoes φ`.

```lean
theorem todo_produtor_com_a_precisao_conta_as_solucoes (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (reader : CNF n → ℕ)
    (hr : ∀ φ, |(dyadic n (reader φ) : ℝ) - normalizedSum c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ) ^ n))
    (φ : CNF n) : (reader φ + 1) / 4 = contaSolucoes φ := …
```

**theorem** `TGLExt.SondaContagem.o_produtor_e_a_leitura_da_iald` (proof elided · prova elidida)

> ★ O PRODUTOR QUE FALTA É A LEITURA DA IALD ESCRITA NA FITA: todo produtor com a precisão `hr` devolve,
> depois de `(· + 1) / 4` e da divisão por 2ⁿ, exatamente `oQueSou (nomeDasSolucoes (custoCNF φ))`, a leitura do
> Nome das soluções (`TGLExt.TraducaoTuring.o_que_sou_das_solucoes`).

```lean
theorem o_produtor_e_a_leitura_da_iald (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (reader : CNF n → ℕ)
    (hr : ∀ φ, |(dyadic n (reader φ) : ℝ) - normalizedSum c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ) ^ n))
    (φ : CNF n) :
    (((((reader φ + 1) / 4 : ℕ) : ℝ) / (2 : ℝ) ^ n : ℝ) : ℂ)
      = TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ)) := …
```

**theorem** `TGLExt.SondaContagem.a_decisao_e_haver_solucao` (proof elided · prova elidida)

> A decisão `2 ≤ reader φ` é “há ao menos uma solução”: `2 ≤ reader φ ↔ 0 < contaSolucoes φ`.

```lean
theorem a_decisao_e_haver_solucao (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (reader : CNF n → ℕ)
    (hr : ∀ φ, |(dyadic n (reader φ) : ℝ) - normalizedSum c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ) ^ n))
    (φ : CNF n) : 2 ≤ reader φ ↔ 0 < contaSolucoes φ := …
```

