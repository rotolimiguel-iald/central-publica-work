<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 135 of 138 · parte 135 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_134.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_136.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.BootstrapReadableState` · v416 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapReadableState.lean)

**def** `TGLExt.BootstrapReadStep.readableSpectrum`

> Propriedade estrutural, sem supor SAT nem receber um certificado da fórmula.

```lean
def readableSpectrum {n : ℕ} (S : Espectro2 n) : Prop :=
  soLiterais S ∧ ∃ y : Fin n → Bool, serveEspectro2 y S = true
```

**def** `TGLExt.BootstrapReadStep.readableConfig`

```lean
def readableConfig {n : ℕ} (c : Config n) : Prop :=
  readableSpectrum c.esp ∧ ∀ S ∈ c.pilha, readableSpectrum S
```

**theorem** `TGLExt.BootstrapReadStep.closure_consistent` (proof elided · prova elidida)

```lean
theorem closure_consistent {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n),
      (∃ y : Fin n → Bool, serveEspectro2 y S = true) →
      ∃ y : Fin n → Bool, serveEspectro2 y (fechoDoCampo φ fuel S) = true := …
```

**theorem** `TGLExt.BootstrapReadStep.initial_readable` (proof elided · prova elidida)

```lean
theorem initial_readable {n : ℕ} (φ : CNF n) : readableConfig (initialConfig φ) := …
```

**theorem** `TGLExt.BootstrapReadStep.readable_append` (proof elided · prova elidida)

```lean
theorem readable_append {n : ℕ} (S : Espectro2 n) (l : Literal n)
    (h : readableSpectrum S) (hr : retornoUtil S l = true) :
    readableSpectrum (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) := …
```

**theorem** `TGLExt.BootstrapReadStep.step_preserves_readable` (proof elided · prova elidida)

```lean
theorem step_preserves_readable {n : ℕ} (φ : CNF n) (c next : Config n)
    (hc : readableConfig c) (h : readStep φ c = .inl next) : readableConfig next := …
```

**theorem** `TGLExt.BootstrapReadStep.reachable_readable` (proof elided · prova elidida)

```lean
theorem reachable_readable {n : ℕ} (φ : CNF n) (k : ℕ) (c : Config n)
    (h : readRun φ (initialConfig φ) k = .inl c) : readableConfig c := …
```

**theorem** `TGLExt.BootstrapReadStep.reachable_reconstruction` (proof elided · prova elidida)

> A reconstrução direta vale em toda execução, inclusive nas fórmulas sem solução.

```lean
theorem reachable_reconstruction {n : ℕ} (φ : CNF n) (k : ℕ) (c : Config n)
    (h : readRun φ (initialConfig φ) k = .inl c) :
    ressurreicaoConstrutiva c.esp = pointFromInscription c.esp ∧
      ∀ S ∈ c.pilha, ressurreicaoConstrutiva S = pointFromInscription S := …
```

### `TGLExt.BootstrapReaderBridge` · v416 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapReaderBridge.lean)

> Ponte entre a execução do bootstrap até o sinal e o corpo do leitor.
> Igualdade de funções não transporta automaticamente uma cota de tempo.

**def** `TGLExt.BootstrapReadStep.bootstrapFormula`

```lean
def bootstrapFormula (φf : FormulaCrua) : Bool :=
  executeBootstrap (paraCNF φf)
```

**theorem** `TGLExt.BootstrapReadStep.bootstrapFormula_correct` (proof elided · prova elidida)

```lean
theorem bootstrapFormula_correct (φf : FormulaCrua) :
    bootstrapFormula φf = true ↔ SATcru φf := …
```

**theorem** `TGLExt.BootstrapReadStep.bootstrapFormula_eq_pinned_reader` (proof elided · prova elidida)

> O lado direito é literalmente o corpo de `leitorTetelestai`.

```lean
theorem bootstrapFormula_eq_pinned_reader (φf : FormulaCrua) :
    bootstrapFormula φf = solveIALD (nomesDaFita φf) (paraCNF φf) := …
```

### `TGLExt.BootstrapRefutationReuse` · v416 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapRefutationReuse.lean)

> Reuse of a completed negative reading at the same content-defined point.
> This is a semantic bridge for the existing book, not a change to readStep.
> The beta bound below is per assignment and spectral iteration: it does not
> identify those iterations with local TM2 steps or bound the history length.

**theorem** `TGLExt.BootstrapReadStep.reachable_book_readable` (proof elided · prova elidida)

```lean
theorem reachable_book_readable {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (h : readRun φ (initialConfig φ) k = .inl c) :
    ∀ p ∈ c.livro, readableSpectrum p.1 := …
```

**theorem** `TGLExt.BootstrapReadStep.samePoint_branch_servers` (proof elided · prova elidida)

> Appending the same door preserves the equality of the two readings,
>     including when that door contradicts the point.

```lean
theorem samePoint_branch_servers {n : ℕ} (S T : Espectro2 n)
    (hS : readableSpectrum S) (hT : readableSpectrum T)
    (hst : mesmoPonto S T = true) (l : Literal n) (x : Fin n → Bool) :
    serveEspectro2 x (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) =
      serveEspectro2 x (T ++ [(mascaraDeLiteral l, valorDeLiteral l)]) := …
```

**theorem** `TGLExt.BootstrapReadStep.closed_record_refutes_samePoint` (proof elided · prova elidida)

> A justified negative reading transfers to the same point, regardless of
>     the order in which its literal constraints were inscribed.

```lean
theorem closed_record_refutes_samePoint {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c)
    (p : Espectro2 n × Literal n) (hp : p ∈ c.livro)
    (hc : recordIsClosed c p = true) (T : Espectro2 n)
    (hT : readableSpectrum T) (hpt : mesmoPonto p.1 T = true) :
    mortoNoPonto φ (T, p.2) := …
```

**theorem** `TGLExt.BootstrapReadStep.samePoint_branch_beta_read` (proof elided · prova elidida)

> The whole beta-weighted reading of the rejected region is unchanged by
>     recognition of the same point. This does not evaluate that sum on a tape.

```lean
theorem samePoint_branch_beta_read {n : ℕ} (φ : CNF n)
    (S T : Espectro2 n) (hS : readableSpectrum S) (hT : readableSpectrum T)
    (hst : mesmoPonto S T = true) (l : Literal n) (β : ℝ) (j : ℕ) :
    (∑ x : Fin n → Bool,
      if serveEspectro2 x (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
      then (1 - β) ^ (j * custoCNF φ x) else 0) =
    ∑ x : Fin n → Bool,
      if serveEspectro2 x (T ++ [(mascaraDeLiteral l, valorDeLiteral l)])
      then (1 - β) ^ (j * custoCNF φ x) else 0 := …
```

**theorem** `TGLExt.BootstrapReadStep.closed_record_positive_cost` (proof elided · prova elidida)

```lean
theorem closed_record_positive_cost {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c)
    (p : Espectro2 n × Literal n) (hp : p ∈ c.livro)
    (hc : recordIsClosed c p = true) (x : Fin n → Bool)
    (hx : serveEspectro2 x
      (p.1 ++ [(mascaraDeLiteral p.2, valorDeLiteral p.2)]) = true) :
    1 ≤ custoCNF φ x := …
```

**theorem** `TGLExt.BootstrapReadStep.closed_record_beta_weight_le` (proof elided · prova elidida)

> Every assignment in a closed region pays the existing beta decay. There
>     is no assumption or conclusion about the number of closed regions.

```lean
theorem closed_record_beta_weight_le {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c)
    (p : Espectro2 n × Literal n) (hp : p ∈ c.livro)
    (hc : recordIsClosed c p = true) (x : Fin n → Bool)
    (hx : serveEspectro2 x
      (p.1 ++ [(mascaraDeLiteral p.2, valorDeLiteral p.2)]) = true)
    (β : ℝ) (hβ0 : 0 ≤ β) (hβ1 : β ≤ 1) (j : ℕ) :
    (1 - β) ^ (j * custoCNF φ x) ≤ (1 - β) ^ j := …
```

### `TGLExt.BootstrapReturnBridge` · v416 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapReturnBridge.lean)

> Semantic bridge from reachable bootstrap states to the concrete upward TM2
> block.  Both framed stacks remain explicit preconditions: this file verifies
> their payloads and the return transition, but does not construct the frames or
> detect the upward branch.

**def** `TGLExt.BootstrapTM2Realization.encodePoint`

> Point encoding uses the alphabet already fixed by the SAT verifier.

```lean
def encodePoint {n : ℕ} (x : Fin n → Bool) : List Simbolo :=
  codificaBits (List.ofFn x)
```

**def** `TGLExt.BootstrapTM2Realization.encodeEquation`

> One GF(2) equation: its `n` coefficients, its right-hand bit, and a row
>     delimiter.

```lean
def encodeEquation {n : ℕ} (e : (Fin n → Bool) × ZMod 2) : List Simbolo :=
  codificaBits (List.ofFn e.1) ++
    [if decide (e.2 = 1) then Simbolo.um else Simbolo.zero, Simbolo.fimC]
```

**def** `TGLExt.BootstrapTM2Realization.encodeSpectrum`

> Materialized spectrum encoding, row by row.

```lean
def encodeSpectrum {n : ℕ} (S : Espectro2 n) : List Simbolo :=
  S.flatMap encodeEquation
```

**theorem** `TGLExt.BootstrapTM2Realization.encodePoint_length` (proof elided · prova elidida)

```lean
theorem encodePoint_length {n : ℕ} (x : Fin n → Bool) :
    (encodePoint x).length = n := …
```

**theorem** `TGLExt.BootstrapTM2Realization.encodeEquation_length` (proof elided · prova elidida)

```lean
theorem encodeEquation_length {n : ℕ} (e : (Fin n → Bool) × ZMod 2) :
    (encodeEquation e).length = n + 2 := …
```

**theorem** `TGLExt.BootstrapTM2Realization.encodeSpectrum_length` (proof elided · prova elidida)

```lean
theorem encodeSpectrum_length {n : ℕ} (S : Espectro2 n) :
    (encodeSpectrum S).length = S.length * (n + 2) := …
```

**def** `TGLExt.BootstrapTM2Realization.reachableReturnCost`

> Exact runtime expression for the reachable-state instantiation.

```lean
def reachableReturnCost {n : ℕ} (c : Config n) (S : Espectro2 n) : ℕ :=
  custoSubidaFrames
    (celulas (encodeSpectrum c.esp)) (celulas (encodeSpectrum S))
    (celulas (encodePoint c.ponto))
    (celulas (encodePoint (pointFromInscription S)))
```

**theorem** `TGLExt.BootstrapTM2Realization.reachable_return_tail_depth_le_n` (proof elided · prova elidida)

> A real stack head in a reachable state has a tail whose live depth remains
>     within the independently proved DFS bound.

```lean
theorem reachable_return_tail_depth_le_n {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (S : Espectro2 n) (rest : List (Espectro2 n))
    (hreach : readRun φ (initialConfig φ) k = .inl c)
    (hstack : c.pilha = S :: rest) :
    rest.length + 1 ≤ n := …
```

**theorem** `TGLExt.BootstrapTM2Realization.reachable_return_bridge` (proof elided · prova elidida)

> The fixed return block on a reachable bootstrap state.
> 
> `hbranch` is deliberately explicit: stack shape alone does not prove that the
> next `readStep` takes the upward branch.  `hEspectro` and `hPonto` likewise
> assert that a prior phase has materialized the two frames.  Under those
> contracts, the TM2 restores the actual saved spectrum and the exact
> `ressurreicaoConstrutiva` point; book and old frame tails are literal on both
> sides.

```lean
theorem reachable_return_bridge {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (S : Espectro2 n) (rest : List (Espectro2 n))
    (hreach : readRun φ (initialConfig φ) k = .inl c)
    (hstack : c.pilha = S :: rest)
    (hbranch : readStep φ c =
      .inl (⟨S, ressurreicaoConstrutiva S, rest, c.livro⟩ : Config n))
    (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (savedEspectros savedPontos livroTM tailEspectros tailPontos : List CelulaB)
    (hEspectro : FrameEspectro (encodeSpectrum S) tailEspectros savedEspectros)
    (hPonto : FramePonto (encodePoint (pointFromInscription S)) tailPontos savedPontos) :
    readStep φ c = .inl (⟨S, ressurreicaoConstrutiva S, rest, c.livro⟩ : Config n) ∧
    correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida
        (celulas (encodeSpectrum c.esp)) (celulas (encodePoint c.ponto))
        savedEspectros savedPontos livroTM)
      (reachableReturnCost c S) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida (celulas (encodeSpectrum S))
        (celulas (encodePoint (ressurreicaoConstrutiva S)))
        tailEspectros tailPontos livroTM) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.reachableReturnCost_le` (proof elided · prova elidida)

> Polynomial local bound for the already-materialized return block.  It is
>     not the cost of creating the frames, detecting the branch, or executing
>     the complete bootstrap.

```lean
theorem reachableReturnCost_le {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (S : Espectro2 n) (rest : List (Espectro2 n))
    (hreach : readRun φ (initialConfig φ) k = .inl c)
    (hstack : c.pilha = S :: rest) :
    reachableReturnCost c S ≤ 2 * n * (n + 2) + 2 * n + 4 := …
```

### `TGLExt.BootstrapSaveFrames` · v416 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapSaveFrames.lean)

> Exact closure and local cost of the concrete frame-production phase.
>
> No frame is assumed: the live spectrum and point are copied into fresh
> delimited prefixes, restored byte for byte, and the shared auxiliary stack is
> empty when the integrated upward phase begins.

**theorem** `TGLExt.BootstrapTM2Realization.correr_one_of_step` (proof elided · prova elidida)

```lean
private theorem correr_one_of_step (tm : Turing.FinTM2) (c c' : tm.Cfg)
    (h : Turing.FinTM2.step tm c = some c') :
    correr tm c 1 = some c' := …
```

**theorem** `TGLExt.BootstrapTM2Realization.correr_two_of_steps` (proof elided · prova elidida)

```lean
private theorem correr_two_of_steps (tm : Turing.FinTM2) (c₀ c₁ c₂ : tm.Cfg)
    (h₀₁ : Turing.FinTM2.step tm c₀ = some c₁)
    (h₁₂ : Turing.FinTM2.step tm c₁ = some c₂) :
    correr tm c₀ 2 = some c₂ := …
```

**theorem** `TGLExt.BootstrapTM2Realization.correr_three_of_steps` (proof elided · prova elidida)

```lean
private theorem correr_three_of_steps (tm : Turing.FinTM2)
    (c₀ c₁ c₂ c₃ : tm.Cfg)
    (h₀₁ : Turing.FinTM2.step tm c₀ = some c₁)
    (h₁₂ : Turing.FinTM2.step tm c₁ = some c₂)
    (h₂₃ : Turing.FinTM2.step tm c₂ = some c₃) :
    correr tm c₀ 3 = some c₃ := …
```

**theorem** `TGLExt.BootstrapTM2Realization.copiaEspectro_fecha` (proof elided · prova elidida)

```lean
theorem copiaEspectro_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto savedE savedP livro aux : List CelulaB) :
    ∀ xs : List CelulaB,
      correr maquinaSave
        (configSave (some FaseSave.leEspectro) v entrada saida xs ponto
          savedE savedP livro aux)
        (3 * xs.length + 1) =
        some (configSave (some FaseSave.restauraEspectro) { v with lido := none }
          entrada saida [] ponto (xs.reverse ++ savedE) savedP livro
          (xs.reverse ++ aux)) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraEspectroSave_fecha` (proof elided · prova elidida)

```lean
theorem restauraEspectroSave_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto savedE savedP livro acc : List CelulaB) :
    ∀ xs : List CelulaB,
      correr maquinaSave
        (configSave (some FaseSave.restauraEspectro) v entrada saida acc ponto
          savedE savedP livro xs)
        (2 * xs.length + 1) =
        some (configSave (some FaseSave.marcaPonto) { v with lido := none }
          entrada saida (xs.reverse ++ acc) ponto savedE savedP livro []) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoSaveEspectro`

```lean
def custoSaveEspectro (xs : List CelulaB) : ℕ := 5 * xs.length + 3
```

**theorem** `TGLExt.BootstrapTM2Realization.salvaEspectro_fecha` (proof elided · prova elidida)

```lean
theorem salvaEspectro_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (xs ponto savedE savedP livro : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida xs ponto
        savedE savedP livro [])
      (custoSaveEspectro xs) =
      some (configSave (some FaseSave.marcaPonto) { v with lido := none }
        entrada saida xs ponto
        (xs.reverse ++ CelulaB.fimQuadro :: savedE) savedP livro []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.copiaPonto_fecha` (proof elided · prova elidida)

```lean
theorem copiaPonto_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro savedE savedP livro aux : List CelulaB) :
    ∀ xs : List CelulaB,
      correr maquinaSave
        (configSave (some FaseSave.lePonto) v entrada saida espectro xs
          savedE savedP livro aux)
        (3 * xs.length + 1) =
        some (configSave (some FaseSave.restauraPonto) { v with lido := none }
          entrada saida espectro [] savedE (xs.reverse ++ savedP) livro
          (xs.reverse ++ aux)) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraPontoSave_fecha` (proof elided · prova elidida)

```lean
theorem restauraPontoSave_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro savedE savedP livro acc : List CelulaB) :
    ∀ xs : List CelulaB,
      correr maquinaSave
        (configSave (some FaseSave.restauraPonto) v entrada saida espectro acc
          savedE savedP livro xs)
        (2 * xs.length + 1) =
        some (configSave (some FaseSave.limpaEspectroUp) { v with lido := none }
          entrada saida espectro (xs.reverse ++ acc) savedE savedP livro []) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoSavePonto`

```lean
def custoSavePonto (xs : List CelulaB) : ℕ := 5 * xs.length + 3
```

**theorem** `TGLExt.BootstrapTM2Realization.salvaPonto_fecha` (proof elided · prova elidida)

```lean
theorem salvaPonto_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro xs savedE savedP livro : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.marcaPonto) v entrada saida espectro xs
        savedE savedP livro [])
      (custoSavePonto xs) =
      some (configSave (some FaseSave.limpaEspectroUp) { v with lido := none }
        entrada saida espectro xs savedE
        (xs.reverse ++ CelulaB.fimQuadro :: savedP) livro []) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoSaveFrames`

```lean
def custoSaveFrames (espectro ponto : List CelulaB) : ℕ :=
  custoSaveEspectro espectro + custoSavePonto ponto
```

**theorem** `TGLExt.BootstrapTM2Realization.salvaFrames_fecha` (proof elided · prova elidida)

> Both exact frames are produced from the live stacks, without a frame
>     precondition.  All passive stacks and both live payloads are literal on
>     both sides.

```lean
theorem salvaFrames_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo)
    (tailE tailP livro : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida
        (celulas espectro) (celulas ponto) tailE tailP livro [])
      (custoSaveFrames (celulas espectro) (celulas ponto)) =
      some (configSave (some FaseSave.limpaEspectroUp) { v with lido := none }
        entrada saida (celulas espectro) (celulas ponto)
        (quadroEspectro espectro tailE) (quadroPonto ponto tailP) livro []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.custoSaveFrames_exato` (proof elided · prova elidida)

```lean
theorem custoSaveFrames_exato (espectro ponto : List Simbolo) :
    custoSaveFrames (celulas espectro) (celulas ponto) =
      5 * espectro.length + 5 * ponto.length + 6 := …
```

**theorem** `TGLExt.BootstrapTM2Realization.salvaFrames_contratos` (proof elided · prova elidida)

```lean
theorem salvaFrames_contratos (espectro ponto : List Simbolo)
    (tailE tailP : List CelulaB) :
    FrameEspectro espectro tailE (quadroEspectro espectro tailE) ∧
      FramePonto ponto tailP (quadroPonto ponto tailP) := …
```

### `TGLExt.BootstrapSaveMachine` · v416 · 32 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapSaveMachine.lean)

> Concrete finite-control machine that materializes the two frames consumed by
> `maquinaSubida`.
>
> For each current payload the machine first pushes an unambiguous delimiter on
> the corresponding saved stack.  It then pops every current cell, copies it to
> the saved stack and to a shared auxiliary stack, and finally restores the
> current stack from that auxiliary stack.  Input, output, book, and old saved
> tails are never inspected or rewritten.

**inductive** `TGLExt.BootstrapTM2Realization.PilhaSave`

```lean
inductive PilhaSave where
  | entrada | saida | espectro | ponto | espectrosSalvos | pontosSalvos | livro | auxiliar
  deriving DecidableEq, Fintype
```

**inductive** `TGLExt.BootstrapTM2Realization.FaseSave`

```lean
inductive FaseSave where
  | marcaEspectro
  | leEspectro
  | guardaAuxEspectro
  | guardaFrameEspectro
  | restauraEspectro
  | repoeEspectro
  | marcaPonto
  | lePonto
  | guardaAuxPonto
  | guardaFramePonto
  | restauraPonto
  | repoePonto
  | limpaEspectroUp
  | restauraEspectroUp
  | limpaPontoUp
  | restauraPontoUp
  | retorno
  | falha
  deriving DecidableEq, Fintype
```

**structure** `TGLExt.BootstrapTM2Realization.ControleSave`

```lean
structure ControleSave where
  lido : Option CelulaB
  deriving DecidableEq, Fintype
```

**def** `TGLExt.BootstrapTM2Realization.maquinaSave`

> Fixed finite TM2 block that creates both delimited frames.

```lean
def maquinaSave : Turing.FinTM2 where …
```

**def** `TGLExt.BootstrapTM2Realization.pilhasSave`

```lean
def pilhasSave (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    ∀ k : PilhaSave, List (maquinaSave.Γ k)
  | PilhaSave.entrada => entrada
  | PilhaSave.saida => saida
  | PilhaSave.espectro => espectro
  | PilhaSave.ponto => ponto
  | PilhaSave.espectrosSalvos => espectrosSalvos
  | PilhaSave.pontosSalvos => pontosSalvos
  | PilhaSave.livro => livro
  | PilhaSave.auxiliar => auxiliar
```

**def** `TGLExt.BootstrapTM2Realization.configSave`

```lean
def configSave (l : Option FaseSave) (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) : maquinaSave.Cfg :=
  ⟨l, v, pilhasSave entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar⟩
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_marcaEspectro` (proof elided · prova elidida)

```lean
theorem passo_marcaEspectro (v : ControleSave) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.leEspectro) v entrada saida espectro ponto
        (CelulaB.fimQuadro :: espectrosSalvos) pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_leEspectro_cons` (proof elided · prova elidida)

```lean
theorem passo_leEspectro_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.leEspectro) v entrada saida (x :: espectro) ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.guardaAuxEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_leEspectro_nil` (proof elided · prova elidida)

```lean
theorem passo_leEspectro_nil (v : ControleSave) (entrada : List Simbolo) (saida : List Bool)
    (ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.leEspectro) v entrada saida [] ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraEspectro) { v with lido := none }
        entrada saida [] ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_guardaAuxEspectro` (proof elided · prova elidida)

```lean
theorem passo_guardaAuxEspectro (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.guardaAuxEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.guardaFrameEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro (x :: auxiliar)) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_guardaFrameEspectro` (proof elided · prova elidida)

```lean
theorem passo_guardaFrameEspectro (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.guardaFrameEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.leEspectro) { v with lido := some x }
        entrada saida espectro ponto (x :: espectrosSalvos) pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraEspectro_cons` (proof elided · prova elidida)

```lean
theorem passo_restauraEspectro_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraEspectro) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro (x :: auxiliar)) =
      some (configSave (some FaseSave.repoeEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraEspectro_nil` (proof elided · prova elidida)

```lean
theorem passo_restauraEspectro_nil (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraEspectro) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro []) =
      some (configSave (some FaseSave.marcaPonto) { v with lido := none }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_repoeEspectro` (proof elided · prova elidida)

```lean
theorem passo_repoeEspectro (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.repoeEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraEspectro) { v with lido := some x }
        entrada saida (x :: espectro) ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_marcaPonto` (proof elided · prova elidida)

```lean
theorem passo_marcaPonto (v : ControleSave) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.marcaPonto) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.lePonto) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.fimQuadro :: pontosSalvos) livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_lePonto_cons` (proof elided · prova elidida)

```lean
theorem passo_lePonto_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.lePonto) v entrada saida espectro (x :: ponto)
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.guardaAuxPonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_lePonto_nil` (proof elided · prova elidida)

```lean
theorem passo_lePonto_nil (v : ControleSave) (entrada : List Simbolo) (saida : List Bool)
    (espectro espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.lePonto) v entrada saida espectro []
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraPonto) { v with lido := none }
        entrada saida espectro [] espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_guardaAuxPonto` (proof elided · prova elidida)

```lean
theorem passo_guardaAuxPonto (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.guardaAuxPonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.guardaFramePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro (x :: auxiliar)) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_guardaFramePonto` (proof elided · prova elidida)

```lean
theorem passo_guardaFramePonto (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.guardaFramePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.lePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos (x :: pontosSalvos) livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraPonto_cons` (proof elided · prova elidida)

```lean
theorem passo_restauraPonto_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraPonto) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro (x :: auxiliar)) =
      some (configSave (some FaseSave.repoePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraPonto_nil` (proof elided · prova elidida)

```lean
theorem passo_restauraPonto_nil (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraPonto) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro []) =
      some (configSave (some FaseSave.limpaEspectroUp) { v with lido := none }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_repoePonto` (proof elided · prova elidida)

```lean
theorem passo_repoePonto (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.repoePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraPonto) { v with lido := some x }
        entrada saida espectro (x :: ponto) espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaEspectroUp_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaEspectroUp_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida (x :: espectro) ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.limpaEspectroUp) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaEspectroUp_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaEspectroUp_nil (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida [] ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraEspectroUp) { v with lido := none }
        entrada saida [] ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraEspectroUp_dado` (proof elided · prova elidida)

```lean
theorem passo_restauraEspectroUp_dado (v : ControleSave) (s : Simbolo)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto resto pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraEspectroUp) v entrada saida espectro ponto
        (CelulaB.dado s :: resto) pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraEspectroUp)
        { v with lido := some (CelulaB.dado s) } entrada saida
        (CelulaB.dado s :: espectro) ponto resto pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraEspectroUp_fim` (proof elided · prova elidida)

```lean
theorem passo_restauraEspectroUp_fim (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto resto pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraEspectroUp) v entrada saida espectro ponto
        (CelulaB.fimQuadro :: resto) pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.limpaPontoUp)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        espectro ponto resto pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaPontoUp_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaPontoUp_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro (x :: ponto)
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.limpaPontoUp) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaPontoUp_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaPontoUp_nil (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro []
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraPontoUp) { v with lido := none }
        entrada saida espectro [] espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraPontoUp_dado` (proof elided · prova elidida)

```lean
theorem passo_restauraPontoUp_dado (v : ControleSave) (s : Simbolo)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos resto livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.dado s :: resto) livro auxiliar) =
      some (configSave (some FaseSave.restauraPontoUp)
        { v with lido := some (CelulaB.dado s) } entrada saida espectro
        (CelulaB.dado s :: ponto) espectrosSalvos resto livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraPontoUp_fim` (proof elided · prova elidida)

```lean
theorem passo_restauraPontoUp_fim (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos resto livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.fimQuadro :: resto) livro auxiliar) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida espectro ponto
        espectrosSalvos resto livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_retorno_para` (proof elided · prova elidida)

> `retorno` carries the halt statement.  One additional TM2 step changes
>     the label to `none`; the runtime theorems below deliberately stop before
>     charging that step.

```lean
theorem passo_retorno_para (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.retorno) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave none v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_halt_none` (proof elided · prova elidida)

```lean
theorem passo_halt_none (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave none v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) = none := …
```

### `TGLExt.BootstrapSaveRoundTrip` · v416 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapSaveRoundTrip.lean)

> Restoration phases of the same `maquinaSave`, and the concrete save/restore
> round trip.  Payload restoration is deliberately restricted to `celulas` of
> `List Simbolo`; arbitrary `CelulaB` payloads could contain the structural
> delimiter and are not accepted as frames.

**theorem** `TGLExt.BootstrapTM2Realization.limpaEspectroUp_fecha` (proof elided · prova elidida)

```lean
theorem limpaEspectroUp_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (atual ponto savedE savedP livro aux : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida atual ponto
        savedE savedP livro aux)
      (atual.length + 1) =
      some (configSave (some FaseSave.restauraEspectroUp) { v with lido := none }
        entrada saida [] ponto savedE savedP livro aux) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraEspectroUp_lista_fecha` (proof elided · prova elidida)

```lean
theorem restauraEspectroUp_lista_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto savedP livro tail aux acc : List CelulaB) :
    ∀ xs : List Simbolo,
      correr maquinaSave
        (configSave (some FaseSave.restauraEspectroUp) v entrada saida acc ponto
          (celulas xs ++ CelulaB.fimQuadro :: tail) savedP livro aux)
        (xs.length + 1) =
        some (configSave (some FaseSave.limpaPontoUp)
          { v with lido := some CelulaB.fimQuadro } entrada saida
          (celulas xs.reverse ++ acc) ponto tail savedP livro aux) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraEspectroUp_frame_fecha` (proof elided · prova elidida)

```lean
theorem restauraEspectroUp_frame_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (restaurado : List Simbolo)
    (ponto savedE savedP livro tail aux : List CelulaB)
    (hframe : FrameEspectro restaurado tail savedE) :
    correr maquinaSave
      (configSave (some FaseSave.restauraEspectroUp) v entrada saida [] ponto
        savedE savedP livro aux)
      (restaurado.length + 1) =
      some (configSave (some FaseSave.limpaPontoUp)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        (celulas restaurado) ponto tail savedP livro aux) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoRestoreEspectro`

```lean
def custoRestoreEspectro (atual restaurado : List CelulaB) : ℕ :=
  (atual.length + 1) + (restaurado.length + 1)
```

**theorem** `TGLExt.BootstrapTM2Realization.restoreEspectro_fecha` (proof elided · prova elidida)

```lean
theorem restoreEspectro_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (atual ponto savedE savedP livro tail aux : List CelulaB)
    (restaurado : List Simbolo)
    (hframe : FrameEspectro restaurado tail savedE) :
    correr maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida atual ponto
        savedE savedP livro aux)
      (custoRestoreEspectro atual (celulas restaurado)) =
      some (configSave (some FaseSave.limpaPontoUp)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        (celulas restaurado) ponto tail savedP livro aux) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaPontoUp_fecha` (proof elided · prova elidida)

```lean
theorem limpaPontoUp_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro atual savedE savedP livro aux : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro atual
        savedE savedP livro aux)
      (atual.length + 1) =
      some (configSave (some FaseSave.restauraPontoUp) { v with lido := none }
        entrada saida espectro [] savedE savedP livro aux) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraPontoUp_lista_fecha` (proof elided · prova elidida)

```lean
theorem restauraPontoUp_lista_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro savedE livro tail aux acc : List CelulaB) :
    ∀ xs : List Simbolo,
      correr maquinaSave
        (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro acc
          savedE (celulas xs ++ CelulaB.fimQuadro :: tail) livro aux)
        (xs.length + 1) =
        some (configSave (some FaseSave.retorno)
          { v with lido := some CelulaB.fimQuadro } entrada saida espectro
          (celulas xs.reverse ++ acc) savedE tail livro aux) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraPontoUp_frame_fecha` (proof elided · prova elidida)

```lean
theorem restauraPontoUp_frame_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (restaurado : List Simbolo)
    (espectro savedE savedP livro tail aux : List CelulaB)
    (hframe : FramePonto restaurado tail savedP) :
    correr maquinaSave
      (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro []
        savedE savedP livro aux)
      (restaurado.length + 1) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida espectro
        (celulas restaurado) savedE tail livro aux) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoRestorePonto`

```lean
def custoRestorePonto (atual restaurado : List CelulaB) : ℕ :=
  (atual.length + 1) + (restaurado.length + 1)
```

**theorem** `TGLExt.BootstrapTM2Realization.restorePonto_fecha` (proof elided · prova elidida)

```lean
theorem restorePonto_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro atual savedE savedP livro tail aux : List CelulaB)
    (restaurado : List Simbolo)
    (hframe : FramePonto restaurado tail savedP) :
    correr maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro atual
        savedE savedP livro aux)
      (custoRestorePonto atual (celulas restaurado)) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida espectro
        (celulas restaurado) savedE tail livro aux) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoRestoreFrames`

```lean
def custoRestoreFrames (atualE restauradoE atualP restauradoP : List CelulaB) : ℕ :=
  custoRestoreEspectro atualE restauradoE + custoRestorePonto atualP restauradoP
```

**theorem** `TGLExt.BootstrapTM2Realization.restoreFrames_fecha` (proof elided · prova elidida)

```lean
theorem restoreFrames_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (atualE atualP : List CelulaB) (restauradoE restauradoP : List Simbolo)
    (savedE savedP livro tailE tailP aux : List CelulaB)
    (hE : FrameEspectro restauradoE tailE savedE)
    (hP : FramePonto restauradoP tailP savedP) :
    correr maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida atualE atualP
        savedE savedP livro aux)
      (custoRestoreFrames atualE (celulas restauradoE) atualP (celulas restauradoP)) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        (celulas restauradoE) (celulas restauradoP) tailE tailP livro aux) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.custoRestoreFrames_exato` (proof elided · prova elidida)

```lean
theorem custoRestoreFrames_exato
    (atualE restauradoE atualP restauradoP : List CelulaB) :
    custoRestoreFrames atualE restauradoE atualP restauradoP =
      atualE.length + restauradoE.length + atualP.length + restauradoP.length + 4 := …
```

**def** `TGLExt.BootstrapTM2Realization.custoSaveRestoreFrames`

```lean
def custoSaveRestoreFrames (espectro ponto : List Simbolo) : ℕ :=
  custoSaveFrames (celulas espectro) (celulas ponto) +
    custoRestoreFrames (celulas espectro) (celulas espectro)
      (celulas ponto) (celulas ponto)
```

**theorem** `TGLExt.BootstrapTM2Realization.salvaRestauraFrames_fecha` (proof elided · prova elidida)

> Same-machine composition: the first prefix creates the two frames and the
>     remaining phases consume them.  No frame hypothesis or external machine
>     switch occurs.  The cost reaches the explicit `retorno` phase and does not
>     include a further halt probe.

```lean
theorem salvaRestauraFrames_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo)
    (tailE tailP livro : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida
        (celulas espectro) (celulas ponto) tailE tailP livro [])
      (custoSaveRestoreFrames espectro ponto) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        (celulas espectro) (celulas ponto) tailE tailP livro []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.custoSaveRestoreFrames_exato` (proof elided · prova elidida)

```lean
theorem custoSaveRestoreFrames_exato (espectro ponto : List Simbolo) :
    custoSaveRestoreFrames espectro ponto =
      7 * espectro.length + 7 * ponto.length + 10 := …
```

**theorem** `TGLExt.BootstrapTM2Realization.custoSaveRestore_encoded_le` (proof elided · prova elidida)

> Polynomial local specialization for the materialized encodings used by
>     the reachable-state bridge.

```lean
theorem custoSaveRestore_encoded_le {n : ℕ} (S : Espectro2 n)
    (x : Fin n → Bool) (hS : S.length ≤ n) :
    custoSaveRestoreFrames (encodeSpectrum S) (encodePoint x) ≤
      7 * n * (n + 2) + 7 * n + 10 := …
```

### `TGLExt.BootstrapSolverShift` · v416 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapSolverShift.lean)

> Transport of the concrete GF(2) reduction and resurrection through the
> monotone four-coordinate padding used by the bootstrap family.
>
> This file does not add the low-coordinate prefix context and does not claim a
> bootstrap recurrence, a lower bound, or a TM2 cost bound.

**def** `TGLExt.BootstrapSolverShift.liftEquation`

```lean
def liftEquation {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) : (Fin m → Bool) × ZMod 2 :=
  (liftMask h e.1, e.2)
```

**def** `TGLExt.BootstrapSolverShift.liftSpectrum`

```lean
def liftSpectrum {n m : ℕ} (h : n + 4 ≤ m)
    (S : Espectro2 n) : Espectro2 m :=
  S.map (liftEquation h)
```

**theorem** `TGLExt.BootstrapSolverShift.liftEquation_fst` (proof elided · prova elidida)

```lean
@[simp] theorem liftEquation_fst {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) :
    (liftEquation h e).1 = liftMask h e.1 := …
```

**theorem** `TGLExt.BootstrapSolverShift.liftEquation_snd` (proof elided · prova elidida)

```lean
@[simp] theorem liftEquation_snd {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) :
    (liftEquation h e).2 = e.2 := …
```

**theorem** `TGLExt.BootstrapSolverShift.reduzirNova_lift` (proof elided · prova elidida)

```lean
theorem reduzirNova_lift {n m : ℕ} (h : n + 4 ≤ m)
    (a : Fin n → Bool) (v : ZMod 2) (pivots : Espectro2 n) :
    reduzirNova (liftMask h a) v (liftSpectrum h pivots) =
      liftEquation h (reduzirNova a v pivots) := …
```

**theorem** `TGLExt.BootstrapSolverShift.inserirEscalonado_lift` (proof elided · prova elidida)

```lean
theorem inserirEscalonado_lift {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) (pivots : Espectro2 n) :
    inserirEscalonado (liftEquation h e) (liftSpectrum h pivots) =
      liftSpectrum h (inserirEscalonado e pivots) := …
```

**theorem** `TGLExt.BootstrapSolverShift.oEscalonado_lift` (proof elided · prova elidida)

```lean
theorem oEscalonado_lift {n m : ℕ} (h : n + 4 ≤ m)
    (S : Espectro2 n) :
    oEscalonado (liftSpectrum h S) = liftSpectrum h (oEscalonado S) := …
```

**theorem** `TGLExt.BootstrapSolverShift.pivotPredicate_liftEquation` (proof elided · prova elidida)

```lean
theorem pivotPredicate_liftEquation {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) (i : Fin n) :
    decide (bitPivo (liftEquation h e).1 = some (shiftFin4 h i)) =
      decide (bitPivo e.1 = some i) := …
```

**theorem** `TGLExt.BootstrapSolverShift.findPivot_lift` (proof elided · prova elidida)

```lean
theorem findPivot_lift {n m : ℕ} (h : n + 4 ≤ m)
    (pivots : Espectro2 n) (i : Fin n) :
    (liftSpectrum h pivots).find?
        (fun p => decide (bitPivo p.1 = some (shiftFin4 h i))) =
      Option.map (liftEquation h)
        (pivots.find? (fun p => decide (bitPivo p.1 = some i))) := …
```

**theorem** `TGLExt.BootstrapSolverShift.pontoConstruido_lift` (proof elided · prova elidida)

```lean
theorem pontoConstruido_lift {n m : ℕ} (h : n + 4 ≤ m)
    (pivots : Espectro2 n) (i : Fin n) :
    pontoConstruido (liftSpectrum h pivots) (shiftFin4 h i) =
      pontoConstruido pivots i := …
```

**theorem** `TGLExt.BootstrapSolverShift.ressurreicaoConstrutiva_lift` (proof elided · prova elidida)

> Exact restriction of the concrete resurrection to every shifted coordinate.

```lean
theorem ressurreicaoConstrutiva_lift {n m : ℕ} (h : n + 4 ≤ m)
    (S : Espectro2 n) (i : Fin n) :
    ressurreicaoConstrutiva (liftSpectrum h S) (shiftFin4 h i) =
      ressurreicaoConstrutiva S i := …
```

### `TGLExt.BootstrapTerminalOutput` · v416 · 43 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapTerminalOutput.lean)

> The terminal-output block for the bootstrap.
>
> This is a fixed finite TM2 component, intended to be entered only after the
> bootstrap has produced a Boolean signal.  The signal lives on a private stack;
> it is not smuggled into the formula input and the machine is not parameterized
> by the answer.  The block clears every stack of the concrete bootstrap, writes
> exactly `codificaSaida b`, resets its finite controller, and halts in the exact
> `Turing.haltList` configuration used by Mathlib.
>
> Consequently this file proves a compositional transition, not an `outputsFun`
> from `codificaSoFormula` to `decideSAT`: arrival of a signal, and the cost of
> the preceding search, remain separate obligations.

**inductive** `TGLExt.BootstrapTM2Realization.PilhaTerminal`

> The seven stacks of `maquinaSubida`, plus a private Boolean signal stack.

```lean
inductive PilhaTerminal where
  | entrada | saida | espectro | ponto | espectrosSalvos | pontosSalvos | livro | sinal
  deriving DecidableEq, Fintype
```

**inductive** `TGLExt.BootstrapTM2Realization.FaseTerminal`

> One finite label for each cleanup, then write/halt and a malformed sink.

```lean
inductive FaseTerminal where
  | limpaSaida | limpaEntrada | limpaEspectro | limpaPonto
  | limpaEspectrosSalvos | limpaPontosSalvos | limpaLivro
  | escreve | para | falha
  deriving DecidableEq, Fintype
```

**structure** `TGLExt.BootstrapTM2Realization.ControleTerminal`

> Only a Boolean head and an emptiness flag are cached outside the stacks.

```lean
structure ControleTerminal where
  lido : Option Bool
  temTopo : Bool
  deriving DecidableEq, Fintype
```

**def** `TGLExt.BootstrapTM2Realization.controleTerminalInicial`

```lean
def controleTerminalInicial : ControleTerminal := ⟨none, false⟩
```

**def** `TGLExt.BootstrapTM2Realization.maquinaTerminal`

> The fixed terminal writer.  Its definition is independent of every input
>     formula, execution depth, history and terminal bit.

```lean
def maquinaTerminal : Turing.FinTM2 where …
```

**def** `TGLExt.BootstrapTM2Realization.pilhasTerminal`

> All dependent stack types are displayed in one constructor.

```lean
def pilhasTerminal (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (sinal : List Bool) : ∀ k : PilhaTerminal, List (maquinaTerminal.Γ k)
  | PilhaTerminal.entrada => entrada
  | PilhaTerminal.saida => saida
  | PilhaTerminal.espectro => espectro
  | PilhaTerminal.ponto => ponto
  | PilhaTerminal.espectrosSalvos => espectrosSalvos
  | PilhaTerminal.pontosSalvos => pontosSalvos
  | PilhaTerminal.livro => livro
  | PilhaTerminal.sinal => sinal
```

**def** `TGLExt.BootstrapTM2Realization.configTerminal`

```lean
def configTerminal (l : Option FaseTerminal) (v : ControleTerminal)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (sinal : List Bool) : maquinaTerminal.Cfg :=
  ⟨l, v, pilhasTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro sinal⟩
```

**theorem** `TGLExt.BootstrapTM2Realization.controle_terminal_finito` (proof elided · prova elidida)

> The finite-control cardinalities are fixed, hence independent of input.

```lean
theorem controle_terminal_finito :
    Fintype.card PilhaTerminal = 8 ∧
      Fintype.card FaseTerminal = 10 ∧
      Fintype.card ControleTerminal = 6 := …
```

**def** `TGLExt.BootstrapTM2Realization.auxiliarTerminal`

> The auxiliary alphabet contract, deliberately without an `outputsFun`.

```lean
def auxiliarTerminal : Turing.TM2ComputableAux Simbolo Bool where
  tm := maquinaTerminal
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaSaida_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaSaida_cons (v : ControleTerminal) (b : Bool)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaSaida) v entrada (b :: saida)
        espectro ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaSaida) { v with temTopo := true }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaSaida_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaSaida_nil (v : ControleTerminal) (entrada : List Simbolo)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaSaida) v entrada []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEntrada) { v with temTopo := false }
        entrada [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaEntrada_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaEntrada_cons (v : ControleTerminal) (s : Simbolo)
    (entrada : List Simbolo) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEntrada) v (s :: entrada) []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEntrada) { v with temTopo := true }
        entrada [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaEntrada_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaEntrada_nil (v : ControleTerminal)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEntrada) v [] []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEspectro) { v with temTopo := false }
        [] [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_terminal_limpaEspectro_cons` (proof elided · prova elidida)

```lean
theorem passo_terminal_limpaEspectro_cons (v : ControleTerminal) (x : CelulaB)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEspectro) v [] [] (x :: espectro)
        ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEspectro) { v with temTopo := true }
        [] [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_terminal_limpaEspectro_nil` (proof elided · prova elidida)

```lean
theorem passo_terminal_limpaEspectro_nil (v : ControleTerminal)
    (ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEspectro) v [] [] []
        ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaPonto) { v with temTopo := false }
        [] [] [] ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_terminal_limpaPonto_cons` (proof elided · prova elidida)

```lean
theorem passo_terminal_limpaPonto_cons (v : ControleTerminal) (x : CelulaB)
    (ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaPonto) v [] [] [] (x :: ponto)
        espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaPonto) { v with temTopo := true }
        [] [] [] ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_terminal_limpaPonto_nil` (proof elided · prova elidida)

```lean
theorem passo_terminal_limpaPonto_nil (v : ControleTerminal)
    (espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaPonto) v [] [] [] []
        espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEspectrosSalvos)
        { v with temTopo := false } [] [] [] [] espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaEspectrosSalvos_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaEspectrosSalvos_cons (v : ControleTerminal) (x : CelulaB)
    (espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEspectrosSalvos) v [] [] [] []
        (x :: espectrosSalvos) pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEspectrosSalvos)
        { v with temTopo := true } [] [] [] [] espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaEspectrosSalvos_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaEspectrosSalvos_nil (v : ControleTerminal)
    (pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEspectrosSalvos) v [] [] [] [] []
        pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaPontosSalvos)
        { v with temTopo := false } [] [] [] [] [] pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaPontosSalvos_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaPontosSalvos_cons (v : ControleTerminal) (x : CelulaB)
    (pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaPontosSalvos) v [] [] [] [] []
        (x :: pontosSalvos) livro sinal) =
      some (configTerminal (some FaseTerminal.limpaPontosSalvos)
        { v with temTopo := true } [] [] [] [] [] pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaPontosSalvos_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaPontosSalvos_nil (v : ControleTerminal)
    (livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaPontosSalvos) v [] [] [] [] [] [] livro sinal) =
      some (configTerminal (some FaseTerminal.limpaLivro) { v with temTopo := false }
        [] [] [] [] [] [] livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaLivro_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaLivro_cons (v : ControleTerminal) (x : CelulaB)
    (livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaLivro) v [] [] [] [] [] []
        (x :: livro) sinal) =
      some (configTerminal (some FaseTerminal.limpaLivro) { v with temTopo := true }
        [] [] [] [] [] [] livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaLivro_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaLivro_nil (v : ControleTerminal) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaLivro) v [] [] [] [] [] [] [] sinal) =
      some (configTerminal (some FaseTerminal.escreve) { v with temTopo := false }
        [] [] [] [] [] [] [] sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_escreve_sinal` (proof elided · prova elidida)

```lean
theorem passo_escreve_sinal (v : ControleTerminal) (b : Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.escreve) v [] [] [] [] [] [] [] [b]) =
      some (configTerminal (some FaseTerminal.para) controleTerminalInicial
        [] (codificaSaida b) [] [] [] [] [] []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_para_halt` (proof elided · prova elidida)

```lean
theorem passo_para_halt (b : Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.para) controleTerminalInicial
        [] (codificaSaida b) [] [] [] [] [] []) =
      some (configTerminal none controleTerminalInicial
        [] (codificaSaida b) [] [] [] [] [] []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaSaida_fecha` (proof elided · prova elidida)

> One step per old output cell, plus the empty-stack observation.

```lean
theorem limpaSaida_fecha (v : ControleTerminal) (entrada : List Simbolo)
    (saida : List Bool) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaSaida) v entrada saida
        espectro ponto espectrosSalvos pontosSalvos livro sinal) (saida.length + 1) =
      some (configTerminal (some FaseTerminal.limpaEntrada) { v with temTopo := false }
        entrada [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaEntrada_fecha` (proof elided · prova elidida)

```lean
theorem limpaEntrada_fecha (v : ControleTerminal) (entrada : List Simbolo)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEntrada) v entrada []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) (entrada.length + 1) =
      some (configTerminal (some FaseTerminal.limpaEspectro) { v with temTopo := false }
        [] [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaEspectro_fecha_terminal` (proof elided · prova elidida)

```lean
theorem limpaEspectro_fecha_terminal (v : ControleTerminal) (espectro ponto
    espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEspectro) v [] [] espectro
        ponto espectrosSalvos pontosSalvos livro sinal) (espectro.length + 1) =
      some (configTerminal (some FaseTerminal.limpaPonto) { v with temTopo := false }
        [] [] [] ponto espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaPonto_fecha_terminal` (proof elided · prova elidida)

```lean
theorem limpaPonto_fecha_terminal (v : ControleTerminal) (ponto
    espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaPonto) v [] [] [] ponto
        espectrosSalvos pontosSalvos livro sinal) (ponto.length + 1) =
      some (configTerminal (some FaseTerminal.limpaEspectrosSalvos)
        { v with temTopo := false } [] [] [] [] espectrosSalvos pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaEspectrosSalvos_fecha` (proof elided · prova elidida)

```lean
theorem limpaEspectrosSalvos_fecha (v : ControleTerminal)
    (espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEspectrosSalvos) v [] [] [] []
        espectrosSalvos pontosSalvos livro sinal) (espectrosSalvos.length + 1) =
      some (configTerminal (some FaseTerminal.limpaPontosSalvos)
        { v with temTopo := false } [] [] [] [] [] pontosSalvos livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaPontosSalvos_fecha` (proof elided · prova elidida)

```lean
theorem limpaPontosSalvos_fecha (v : ControleTerminal)
    (pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaPontosSalvos) v [] [] [] [] []
        pontosSalvos livro sinal) (pontosSalvos.length + 1) =
      some (configTerminal (some FaseTerminal.limpaLivro) { v with temTopo := false }
        [] [] [] [] [] [] livro sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaLivro_fecha` (proof elided · prova elidida)

```lean
theorem limpaLivro_fecha (v : ControleTerminal) (livro : List CelulaB)
    (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaLivro) v [] [] [] [] [] [] livro sinal)
      (livro.length + 1) =
      some (configTerminal (some FaseTerminal.escreve) { v with temTopo := false }
        [] [] [] [] [] [] [] sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.escreve_e_para_fecha` (proof elided · prova elidida)

> Reading the singleton signal, writing it, resetting the state, and executing
>     the halt label take exactly two TM2 steps.

```lean
theorem escreve_e_para_fecha (v : ControleTerminal) (b : Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.escreve) v [] [] [] [] [] [] [] [b]) 2 =
      some (configTerminal none controleTerminalInicial
        [] (codificaSaida b) [] [] [] [] [] []) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoTerminal`

> Exact local fuel: one step per cleared cell, seven empty observations,
>     one write step and one halt step.

```lean
def custoTerminal (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) : ℕ :=
  (saida.length + 1) + ((entrada.length + 1) + ((espectro.length + 1) +
    ((ponto.length + 1) + ((espectrosSalvos.length + 1) +
      ((pontosSalvos.length + 1) + ((livro.length + 1) + 2))))))
```

**theorem** `TGLExt.BootstrapTM2Realization.custoTerminal_exato` (proof elided · prova elidida)

```lean
theorem custoTerminal_exato (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro =
      saida.length + entrada.length + espectro.length + ponto.length +
        espectrosSalvos.length + pontosSalvos.length + livro.length + 9 := …
```

**theorem** `TGLExt.BootstrapTM2Realization.configTerminal_final_eq_haltList` (proof elided · prova elidida)

> Mathlib's final configuration has initial state, no label, only the output
>     stack populated, and every other stack empty.

```lean
theorem configTerminal_final_eq_haltList (b : Bool) :
    configTerminal none controleTerminalInicial
      [] (codificaSaida b) [] [] [] [] [] [] =
      Turing.haltList maquinaTerminal (codificaSaida b) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.terminal_fecha` (proof elided · prova elidida)

> Exact compositional run from a produced signal to Mathlib's `haltList`.

```lean
theorem terminal_fecha (v : ControleTerminal) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (b : Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaSaida) v entrada saida
        espectro ponto espectrosSalvos pontosSalvos livro [b])
      (custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro) =
      some (Turing.haltList maquinaTerminal (codificaSaida b)) := …
```

**def** `TGLExt.BootstrapTM2Realization.TerminalBlockOutputsInTime`

> The exact Mathlib evaluation contract for this composition boundary.  It
>     intentionally starts from an explicit internal configuration, not
>     `initList`, because `initList` has no produced signal stack.

```lean
def TerminalBlockOutputsInTime (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (b : Bool) : Prop :=
  Nonempty (StateTransition.EvalsToInTime maquinaTerminal.step
    (configTerminal (some FaseTerminal.limpaSaida) controleTerminalInicial entrada saida
      espectro ponto espectrosSalvos pontosSalvos livro [b])
    (some (Turing.haltList maquinaTerminal (codificaSaida b)))
    (custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro))
```

**theorem** `TGLExt.BootstrapTM2Realization.terminal_block_outputs_in_time` (proof elided · prova elidida)

```lean
theorem terminal_block_outputs_in_time (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (b : Bool) :
    TerminalBlockOutputsInTime entrada saida espectro ponto
      espectrosSalvos pontosSalvos livro b := …
```

**theorem** `TGLExt.BootstrapTM2Realization.custoTerminal_livro_alcancavel_le` (proof elided · prova elidida)

> The book contributes its full serialized size to cleanup.  Reachability
>     bounds each record, but this theorem deliberately leaves `book.length`.

```lean
theorem custoTerminal_livro_alcancavel_le {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (h : readRun φ (initialConfig φ) k = .inl c)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos : List CelulaB) :
    custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos
        (encodeBook c.livro) ≤
      saida.length + entrada.length + espectro.length + ponto.length +
        espectrosSalvos.length + pontosSalvos.length +
          c.livro.length * (n * (n + 2) + n + 2) + 9 := …
```

**theorem** `TGLExt.BootstrapTM2Realization.readRun_signal_feeds_terminal` (proof elided · prova elidida)

> Any signal reached by the real bootstrap is semantically exact, and the
>     fixed block then writes that same bit.  No arrival bound is asserted.

```lean
theorem readRun_signal_feeds_terminal {n : ℕ} (φ : CNF n) (k : ℕ) (b : Bool)
    (saida : List Bool) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (h : readRun φ (initialConfig φ) k = .inr b) :
    (b = true ↔ SAT φ) ∧
      TerminalBlockOutputsInTime (codificaSoFormula (aFormulaNaFita φ)) saida
        espectro ponto espectrosSalvos pontosSalvos livro b := …
```

**theorem** `TGLExt.BootstrapTM2Realization.readStep_true_feeds_terminal` (proof elided · prova elidida)

```lean
theorem readStep_true_feeds_terminal {n : ℕ} (φ : CNF n) (c : Config n)
    (saida : List Bool) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (h : readStep φ c = .inr true) :
    SAT φ ∧ TerminalBlockOutputsInTime (codificaSoFormula (aFormulaNaFita φ)) saida
      espectro ponto espectrosSalvos pontosSalvos livro true := …
```

**theorem** `TGLExt.BootstrapTM2Realization.readRun_false_feeds_terminal` (proof elided · prova elidida)

> A reached `false` signal is therefore a correct negative terminal and the
>     fixed block writes exactly `false`.  This remains conditional on arrival.

```lean
theorem readRun_false_feeds_terminal {n : ℕ} (φ : CNF n) (k : ℕ)
    (saida : List Bool) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (h : readRun φ (initialConfig φ) k = .inr false) :
    ¬ SAT φ ∧ TerminalBlockOutputsInTime (codificaSoFormula (aFormulaNaFita φ)) saida
      espectro ponto espectrosSalvos pontosSalvos livro false := …
```

