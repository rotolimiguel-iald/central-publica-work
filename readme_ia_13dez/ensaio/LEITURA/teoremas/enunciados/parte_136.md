<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 136 of 138 · parte 136 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_135.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_137.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.BootstrapTermination` · v416 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapTermination.lean)

> Executar até o sinal, sem usar
> esgotamento de combustível como resposta. Usa a cota finita já existente
> do livro; não afirma tempo polinomial nem realização em TM2.

**theorem** `TGLExt.BootstrapReadStep.step_book_matches_existing_loop` (proof elided · prova elidida)

> A chamada de um passo ao laço conserva exatamente o livro do sucessor.

```lean
theorem step_book_matches_existing_loop {n : ℕ} (φ : CNF n) (c next : Config n)
    (h : passoMaquina φ c = some next) :
    (lacoComLivro φ 1 c.esp c.ponto c.pilha c.livro).2.2 = next.livro := …
```

**theorem** `TGLExt.BootstrapReadStep.step_preserves_distinct_book` (proof elided · prova elidida)

> Reutiliza a prova de não repetição; não assume uma nova política de poda.

```lean
theorem step_preserves_distinct_book {n : ℕ} (φ : CNF n) (c next : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup)
    (h : readStep φ c = .inl next) : (next.livro.map imagemDoLivro).Nodup := …
```

**theorem** `TGLExt.BootstrapReadStep.distinct_book_bound` (proof elided · prova elidida)

```lean
theorem distinct_book_bound {n : ℕ} (c : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup) : c.livro.length ≤ aCotaDoLivro n := …
```

**theorem** `TGLExt.BootstrapReadStep.step_book_stack_balance` (proof elided · prova elidida)

> A igualdade exata por transição: registro de uma porta ou consumo de um ponto da pilha.

```lean
theorem step_book_stack_balance {n : ℕ} (φ : CNF n) (c next : Config n)
    (h : readStep φ c = .inl next) :
    2 * next.livro.length + c.pilha.length =
      2 * c.livro.length + next.pilha.length + 1 := …
```

**def** `TGLExt.BootstrapReadStep.remainingRank`

> Esta medida é finita, mas sua cota conhecida é exponencial em n.

```lean
def remainingRank {n : ℕ} (c : Config n) : ℕ :=
  2 * (aCotaDoLivro n - c.livro.length) + c.pilha.length
```

**theorem** `TGLExt.BootstrapReadStep.step_decreases_rank` (proof elided · prova elidida)

```lean
theorem step_decreases_rank {n : ℕ} (φ : CNF n) (c next : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup)
    (h : readStep φ c = .inl next) : remainingRank next < remainingRank c := …
```

**def** `TGLExt.BootstrapReadStep.executeRead`

> Execução efetiva de alto nível. O parâmetro proposicional e a prova de terminação são apagados.
>     O corpo lê o bootstrap e recorre apenas quando há sucessor; não recebe combustível.

```lean
def executeRead {n : ℕ} (φ : CNF n) (c : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup) : Bool :=
  match h : readStep φ c with
  | .inr b => b
  | .inl next => executeRead φ next (step_preserves_distinct_book φ c next hnd h)
```

**theorem** `TGLExt.BootstrapReadStep.executeRead_reaches_signal` (proof elided · prova elidida)

> A execução chega a um sinal em uma quantidade finita de leituras, com a medida existente.

```lean
theorem executeRead_reaches_signal {n : ℕ} (φ : CNF n) (c : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup) :
    ∃ k, k ≤ remainingRank c + 1 ∧ readRun φ c k = .inr (executeRead φ c hnd) := …
```

**def** `TGLExt.BootstrapReadStep.executeBootstrap`

> O estado inicial tem livro vazio; a execução só devolve o sinal lido.

```lean
def executeBootstrap {n : ℕ} (φ : CNF n) : Bool :=
  executeRead φ (initialConfig φ) (by simp [initialConfig])
```

**theorem** `TGLExt.BootstrapReadStep.executeBootstrap_correct` (proof elided · prova elidida)

```lean
theorem executeBootstrap_correct {n : ℕ} (φ : CNF n) :
    executeBootstrap φ = true ↔ SAT φ := …
```

**theorem** `TGLExt.BootstrapReadStep.executeBootstrap_reaches_signal` (proof elided · prova elidida)

```lean
theorem executeBootstrap_reaches_signal {n : ℕ} (φ : CNF n) :
    ∃ k, k ≤ 2 * aCotaDoLivro n + 1 ∧
      readRun φ (initialConfig φ) k = .inr (executeBootstrap φ) := …
```

### `TGLExt.BootstrapTraceConcat` · v416 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapTraceConcat.lean)

> Exact composition and first-signal facts for the implemented bootstrap.
> These lemmas concatenate actual traces; they impose no time bound or
> assumption about termination, satisfiability, or polynomial growth.

**theorem** `TGLExt.BootstrapTraceConcat.readRun_one` (proof elided · prova elidida)

```lean
theorem readRun_one (φ : CNF n) (c : Config n) :
    readRun φ c 1 = readStep φ c := …
```

**theorem** `TGLExt.BootstrapTraceConcat.readRun_add_live` (proof elided · prova elidida)

```lean
theorem readRun_add_live (φ : CNF n) (c d : Config n) (a b : ℕ)
    (ha : readRun φ c a = .inl d) :
    readRun φ c (a + b) = readRun φ d b := …
```

**theorem** `TGLExt.BootstrapTraceConcat.readRun_concat` (proof elided · prova elidida)

```lean
theorem readRun_concat (φ : CNF n) (c d e : Config n) (a b : ℕ)
    (ha : readRun φ c a = .inl d) (hb : readRun φ d b = .inl e) :
    readRun φ c (a + b) = .inl e := …
```

**theorem** `TGLExt.BootstrapTraceConcat.readRun_live_prefix` (proof elided · prova elidida)

```lean
theorem readRun_live_prefix (φ : CNF n) (c d : Config n) (k : ℕ)
    (hk : readRun φ c k = .inl d) (i : ℕ) (hi : i ≤ k) :
    ∃ e : Config n, readRun φ c i = .inl e := …
```

**theorem** `TGLExt.BootstrapTraceConcat.readRun_first_signal` (proof elided · prova elidida)

```lean
theorem readRun_first_signal (φ : CNF n) (c d : Config n) (k : ℕ) (b : Bool)
    (hk : readRun φ c k = .inl d) (hs : readStep φ d = .inr b) :
    readRun φ c (k + 1) = .inr b ∧
      ∀ i ≤ k, ∃ e : Config n, readRun φ c i = .inl e := …
```

### `TGLExt.BootstrapTraceToReturn` · v416 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapTraceToReturn.lean)

> Structural composition of the outer-frame one-step simulation.  The semantic
> content needed at each inner state is represented by an explicit invariant;
> no reachability, family recurrence, or cost claim is hidden in the theorem.

**theorem** `TGLExt.BootstrapTraceToReturn.readRun_first_step` (proof elided · prova elidida)

> `readRun` can be unfolded from its first transition as well as from its
> last transition.

```lean
theorem readRun_first_step (φ : CNF n) (c : Config n) (k : ℕ) :
    readRun φ c (k + 1) =
      match readStep φ c with
      | .inl next => readRun φ next k
      | .inr b => .inr b := …
```

**theorem** `TGLExt.BootstrapTraceToReturn.readRun_live_transport` (proof elided · prova elidida)

> A live inner trace transports step-for-step while an explicit invariant
> supplies the semantic premises of the one-step simulation.

```lean
theorem readRun_live_transport
    (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (φ : CNF n) (Φ : CNF m) (I : Config n → Prop)
    (hPreserve : ∀ c next, I c → readStep φ c = .inl next → I next)
    (hSim : ∀ c, I c →
      readStep Φ (liftConfigOuter h P outerStack outerBook c) =
        liftOuterReadResult h P outerStack outerBook c (readStep φ c)) :
    ∀ (k : ℕ) (c terminal : Config n), I c →
      readRun φ c k = .inl terminal →
      I terminal ∧
        readRun Φ (liftConfigOuter h P outerStack outerBook c) k =
          .inl (liftConfigOuter h P outerStack outerBook terminal) := …
```

**theorem** `TGLExt.BootstrapTraceToReturn.traceToReturn` (proof elided · prova elidida)

> If the inner trace is live for `k` transitions and its next step is the
> negative terminal, the large trace with an outer frame returns to that frame
> on transition `k+1`.  It does not emit `false`.

```lean
theorem traceToReturn
    (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerTop : Espectro2 m) (outerRest : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (φ : CNF n) (Φ : CNF m) (I : Config n → Prop)
    (hPreserve : ∀ c next, I c → readStep φ c = .inl next → I next)
    (hSim : ∀ c, I c →
      readStep Φ
          (liftConfigOuter h P (outerTop :: outerRest) outerBook c) =
        liftOuterReadResult h P (outerTop :: outerRest) outerBook c
          (readStep φ c))
    (k : ℕ) (c terminal : Config n) (hI : I c)
    (hLive : readRun φ c k = .inl terminal)
    (hFalse : readStep φ terminal = .inr false) :
    readRun Φ (liftConfigOuter h P (outerTop :: outerRest) outerBook c)
        (k + 1) =
      .inl ⟨outerTop, ressurreicaoConstrutiva outerTop, outerRest,
        liftBook h P terminal.livro ++ outerBook⟩ := …
```

### `TGLExt.BootstrapUnifiedComposition` · v416 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUnifiedComposition.lean)

> Concrete composition theorem for the fixed nine-stack machine. It starts with
> a Boolean signal already present, executes the proved save/restore block,
> crosses the unique phase bridge, and reaches the exact `haltList` through the
> proved terminal writer. It does not construct the signal or claim a complete
> SAT machine or a total polynomial bound.

**theorem** `TGLExt.BootstrapTM2Realization.finTM2_step_eq_none_iff_label_none_unified` (proof elided · prova elidida)

```lean
theorem finTM2_step_eq_none_iff_label_none_unified
    (tm : Turing.FinTM2) (c : tm.Cfg) :
    tm.step c = none ↔ c.l = none := …
```

**theorem** `TGLExt.BootstrapTM2Realization.correr_label_none_unified` (proof elided · prova elidida)

```lean
theorem correr_label_none_unified (tm : Turing.FinTM2) (c : tm.Cfg)
    (h : c.l = none) (n : ℕ) :
    correr tm c n = some c := …
```

**theorem** `TGLExt.BootstrapTM2Realization.step_embedSave_nonreturn` (proof elided · prova elidida)

```lean
theorem step_embedSave_nonreturn
    (c : maquinaSave.Cfg) (sinal : List Bool)
    (h : c.l ≠ some FaseSave.retorno) :
    maquinaUnified.step (embedSaveCfg c sinal) =
      (maquinaSave.step c).map (fun d => embedSaveCfg d sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.save_step_from_retorno_label_none` (proof elided · prova elidida)

```lean
theorem save_step_from_retorno_label_none
    (c c' : maquinaSave.Cfg)
    (hc : c.l = some FaseSave.retorno)
    (hs : maquinaSave.step c = some c') :
    c'.l = none := …
```

**theorem** `TGLExt.BootstrapTM2Realization.correr_embedSave_to_retorno` (proof elided · prova elidida)

```lean
theorem correr_embedSave_to_retorno
    (c d : maquinaSave.Cfg) (sinal : List Bool) (n : ℕ)
    (hd : d.l = some FaseSave.retorno)
    (hrun : correr maquinaSave c n = some d) :
    correr maquinaUnified (embedSaveCfg c sinal) n =
      some (embedSaveCfg d sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.step_embedTerminal` (proof elided · prova elidida)

```lean
theorem step_embedTerminal
    (c : maquinaTerminal.Cfg) (auxiliar : List CelulaB) :
    maquinaUnified.step (embedTerminalCfg c auxiliar) =
      (maquinaTerminal.step c).map (fun d => embedTerminalCfg d auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.correr_embedTerminal` (proof elided · prova elidida)

```lean
theorem correr_embedTerminal
    (c : maquinaTerminal.Cfg) (auxiliar : List CelulaB) (n : ℕ) :
    correr maquinaUnified (embedTerminalCfg c auxiliar) n =
      (correr maquinaTerminal c n).map (fun d => embedTerminalCfg d auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.ponte_retorno_terminal` (proof elided · prova elidida)

```lean
theorem ponte_retorno_terminal
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (b : Bool) :
    maquinaUnified.step
      (embedSaveCfg
        (configSave (some FaseSave.retorno) controleSaveRetorno entrada saida
          espectro ponto espectrosSalvos pontosSalvos livro []) [b]) =
      some (embedTerminalCfg
        (configTerminal (some FaseTerminal.limpaSaida) controleTerminalInicial
          entrada saida espectro ponto espectrosSalvos pontosSalvos livro [b]) []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.embedTerminal_haltList` (proof elided · prova elidida)

```lean
theorem embedTerminal_haltList (b : Bool) :
    embedTerminalCfg (Turing.haltList maquinaTerminal (codificaSaida b)) [] =
      Turing.haltList maquinaUnified (codificaSaida b) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoUnifiedComposition`

```lean
def custoUnifiedComposition (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB) : ℕ :=
  custoSaveRestoreFrames espectro ponto + 1 +
    custoTerminal entrada saida (celulas espectro) (celulas ponto) tailE tailP livro
```

**theorem** `TGLExt.BootstrapTM2Realization.custoUnifiedComposition_exato` (proof elided · prova elidida)

```lean
theorem custoUnifiedComposition_exato
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB) :
    custoUnifiedComposition entrada saida espectro ponto tailE tailP livro =
      (7 * espectro.length + 7 * ponto.length + 10) + 1 +
        (saida.length + entrada.length + espectro.length + ponto.length +
          tailE.length + tailP.length + livro.length + 9) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.unified_save_restore_terminal_halt` (proof elided · prova elidida)

```lean
theorem unified_save_restore_terminal_halt
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB)
    (b : Bool) :
    correr maquinaUnified
      (embedSaveCfg
        (configSave (some FaseSave.marcaEspectro) controleSaveRetorno entrada saida
          (celulas espectro) (celulas ponto) tailE tailP livro []) [b])
      (custoUnifiedComposition entrada saida espectro ponto tailE tailP livro) =
      some (Turing.haltList maquinaUnified (codificaSaida b)) := …
```

### `TGLExt.BootstrapUnifiedLiftRootProbe` · v416 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUnifiedLiftRootProbe.lean)

**theorem** `TGLExt.BootstrapTM2Realization.liftSaveStmt_stepAux_root` (proof elided · prova elidida)

```lean
theorem liftSaveStmt_stepAux_root
    (q : Turing.TM2.Stmt maquinaSave.Γ FaseSave ControleSave)
    (v : ControleSave) (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    Turing.TM2.stepAux (liftSaveStmt q)
        (⟨v, controleTerminalInicial⟩ : ControleUnified) (embedSaveStacks S sinal) =
      embedSaveCfg (Turing.TM2.stepAux q v S) sinal := …
```

### `TGLExt.BootstrapUnifiedMachine` · v416 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUnifiedMachine.lean)

> A single fixed `FinTM2` containing the proved save/restore block and the proved
> terminal writer.  The union has both private stacks: `auxiliar` is used only by
> the save/restore phase and `sinal` is preserved until the terminal phase.
>
> This is an internal composition boundary.  It does not start at `initList`,
> does not construct the Boolean signal, and is not a complete SAT machine.

**inductive** `TGLExt.BootstrapTM2Realization.PilhaUnified`

```lean
inductive PilhaUnified where
  | entrada | saida | espectro | ponto | espectrosSalvos | pontosSalvos
  | livro | auxiliar | sinal
  deriving DecidableEq, Fintype
```

**def** `TGLExt.BootstrapTM2Realization.alfabetoUnified`

```lean
@[reducible] def alfabetoUnified : PilhaUnified → Type
  | .entrada => Simbolo
  | .saida => Bool
  | .sinal => Bool
  | _ => CelulaB
```

**inductive** `TGLExt.BootstrapTM2Realization.FaseUnified`

```lean
inductive FaseUnified where
  | save : FaseSave → FaseUnified
  | terminal : FaseTerminal → FaseUnified
  deriving DecidableEq, Fintype
```

**structure** `TGLExt.BootstrapTM2Realization.ControleUnified`

```lean
structure ControleUnified where
  save : ControleSave
  terminal : ControleTerminal
  deriving DecidableEq, Fintype
```

**def** `TGLExt.BootstrapTM2Realization.controleSaveRetorno`

```lean
def controleSaveRetorno : ControleSave := ⟨some CelulaB.fimQuadro⟩
```

**def** `TGLExt.BootstrapTM2Realization.controleUnifiedInicial`

```lean
def controleUnifiedInicial : ControleUnified :=
  ⟨controleSaveRetorno, controleTerminalInicial⟩
```

**def** `TGLExt.BootstrapTM2Realization.injSaveStack`

```lean
def injSaveStack : PilhaSave → PilhaUnified
  | .entrada => .entrada
  | .saida => .saida
  | .espectro => .espectro
  | .ponto => .ponto
  | .espectrosSalvos => .espectrosSalvos
  | .pontosSalvos => .pontosSalvos
  | .livro => .livro
  | .auxiliar => .auxiliar
```

**def** `TGLExt.BootstrapTM2Realization.injTerminalStack`

```lean
def injTerminalStack : PilhaTerminal → PilhaUnified
  | .entrada => .entrada
  | .saida => .saida
  | .espectro => .espectro
  | .ponto => .ponto
  | .espectrosSalvos => .espectrosSalvos
  | .pontosSalvos => .pontosSalvos
  | .livro => .livro
  | .sinal => .sinal
```

**def** `TGLExt.BootstrapTM2Realization.equivSaveCell`

```lean
@[reducible] def equivSaveCell (k : PilhaSave) :
    maquinaSave.Γ k ≃ alfabetoUnified (injSaveStack k) := by
  cases k <;> exact Equiv.refl _
```

**def** `TGLExt.BootstrapTM2Realization.equivTerminalCell`

```lean
@[reducible] def equivTerminalCell (k : PilhaTerminal) :
    maquinaTerminal.Γ k ≃ alfabetoUnified (injTerminalStack k) := by
  cases k <;> exact Equiv.refl _
```

**def** `TGLExt.BootstrapTM2Realization.liftSaveStmt`

```lean
def liftSaveStmt :
    Turing.TM2.Stmt maquinaSave.Γ FaseSave ControleSave →
      Turing.TM2.Stmt alfabetoUnified FaseUnified ControleUnified
  | .push k f q =>
      match k with
      | .entrada => push .entrada (fun u => f u.save) (liftSaveStmt q)
      | .saida => push .saida (fun u => f u.save) (liftSaveStmt q)
      | .espectro => push .espectro (fun u => f u.save) (liftSaveStmt q)
      | .ponto => push .ponto (fun u => f u.save) (liftSaveStmt q)
      | .espectrosSalvos =>
          push .espectrosSalvos (fun u => f u.save) (liftSaveStmt q)
      | .pontosSalvos => push .pontosSalvos (fun u => f u.save) (liftSaveStmt q)
      | .livro => push .livro (fun u => f u.save) (liftSaveStmt q)
      | .auxiliar => push .auxiliar (fun u => f u.save) (liftSaveStmt q)
  | .peek k f q =>
      match k with
      | .entrada => peek .entrada (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .saida => peek .saida (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .espectro =>
          peek .espectro (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .ponto => peek .ponto (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .espectrosSalvos =>
          peek .espectrosSalvos (fun u x => { u with save := f u.save x })
            (liftSaveStmt q)
      | .pontosSalvos =>
          peek .pontosSalvos (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .livro => peek .livro (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .auxiliar =>
          peek .auxiliar (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
  | .pop k f q =>
      match k with
      | .entrada => pop .entrada (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .saida => pop .saida (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .espectro => pop .espectro (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .ponto => pop .ponto (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .espectrosSalvos =>
          pop .espectrosSalvos (fun u x => { u with save := f u.save x })
            (liftSaveStmt q)
      | .pontosSalvos =>
          pop .pontosSalvos (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .livro => pop .livro (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .auxiliar => pop .auxiliar (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
  | .load f q =>
      load (fun u => { u with save := f u.save }) (liftSaveStmt q)
  | .branch f q₁ q₂ =>
      branch (fun u => f u.save) (liftSaveStmt q₁) (liftSaveStmt q₂)
  | .goto f => goto (fun u => .save (f u.save))
  | .halt => halt
```

**def** `TGLExt.BootstrapTM2Realization.liftTerminalStmt`

```lean
def liftTerminalStmt :
    Turing.TM2.Stmt maquinaTerminal.Γ FaseTerminal ControleTerminal →
      Turing.TM2.Stmt alfabetoUnified FaseUnified ControleUnified
  | .push k f q =>
      match k with
      | .entrada => push .entrada (fun u => f u.terminal) (liftTerminalStmt q)
      | .saida => push .saida (fun u => f u.terminal) (liftTerminalStmt q)
      | .espectro => push .espectro (fun u => f u.terminal) (liftTerminalStmt q)
      | .ponto => push .ponto (fun u => f u.terminal) (liftTerminalStmt q)
      | .espectrosSalvos =>
          push .espectrosSalvos (fun u => f u.terminal) (liftTerminalStmt q)
      | .pontosSalvos =>
          push .pontosSalvos (fun u => f u.terminal) (liftTerminalStmt q)
      | .livro => push .livro (fun u => f u.terminal) (liftTerminalStmt q)
      | .sinal => push .sinal (fun u => f u.terminal) (liftTerminalStmt q)
  | .peek k f q =>
      match k with
      | .entrada =>
          peek .entrada (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .saida =>
          peek .saida (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .espectro =>
          peek .espectro (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .ponto =>
          peek .ponto (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .espectrosSalvos =>
          peek .espectrosSalvos (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .pontosSalvos =>
          peek .pontosSalvos (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .livro =>
          peek .livro (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .sinal =>
          peek .sinal (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
  | .pop k f q =>
      match k with
      | .entrada =>
          pop .entrada (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .saida =>
          pop .saida (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .espectro =>
          pop .espectro (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .ponto => pop .ponto (fun u x => { u with terminal := f u.terminal x })
          (liftTerminalStmt q)
      | .espectrosSalvos =>
          pop .espectrosSalvos (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .pontosSalvos =>
          pop .pontosSalvos (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .livro =>
          pop .livro (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .sinal =>
          pop .sinal (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
  | .load f q =>
      load (fun u => { u with terminal := f u.terminal }) (liftTerminalStmt q)
  | .branch f q₁ q₂ =>
      branch (fun u => f u.terminal) (liftTerminalStmt q₁) (liftTerminalStmt q₂)
  | .goto f => goto (fun u => .terminal (f u.terminal))
  | .halt => halt
```

**def** `TGLExt.BootstrapTM2Realization.maquinaUnified`

> One fixed transition table.  `save retorno` is the sole bridge between
>     the two already proved components.

```lean
@[reducible] def maquinaUnified : Turing.FinTM2 where
  K := PilhaUnified
  k₀ := .entrada
  k₁ := .saida
  Γ := alfabetoUnified
  Λ := FaseUnified
  main := .save .marcaEspectro
  σ := ControleUnified
  initialState := controleUnifiedInicial
  m := fun l =>
    match l with
    | .save .retorno => goto (fun _ => .terminal .limpaSaida)
    | .save l => liftSaveStmt (maquinaSave.m l)
    | .terminal l => liftTerminalStmt (maquinaTerminal.m l)
```

**def** `TGLExt.BootstrapTM2Realization.pilhasUnified`

```lean
def pilhasUnified (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB)
    (sinal : List Bool) : ∀ k : PilhaUnified, List (maquinaUnified.Γ k)
  | .entrada => entrada
  | .saida => saida
  | .espectro => espectro
  | .ponto => ponto
  | .espectrosSalvos => espectrosSalvos
  | .pontosSalvos => pontosSalvos
  | .livro => livro
  | .auxiliar => auxiliar
  | .sinal => sinal
```

**def** `TGLExt.BootstrapTM2Realization.configUnified`

```lean
def configUnified (l : Option FaseUnified) (v : ControleUnified)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB)
    (sinal : List Bool) : maquinaUnified.Cfg :=
  ⟨l, v, pilhasUnified entrada saida espectro ponto espectrosSalvos
    pontosSalvos livro auxiliar sinal⟩
```

**def** `TGLExt.BootstrapTM2Realization.embedSaveStacks`

```lean
@[reducible] def embedSaveStacks (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    ∀ k, List (maquinaUnified.Γ k)
  | .entrada => S .entrada
  | .saida => S .saida
  | .espectro => S .espectro
  | .ponto => S .ponto
  | .espectrosSalvos => S .espectrosSalvos
  | .pontosSalvos => S .pontosSalvos
  | .livro => S .livro
  | .auxiliar => S .auxiliar
  | .sinal => sinal
```

**def** `TGLExt.BootstrapTM2Realization.embedSaveCfg`

```lean
@[reducible] def embedSaveCfg (c : maquinaSave.Cfg) (sinal : List Bool) : maquinaUnified.Cfg :=
  ⟨c.l.map .save, ⟨c.var, controleTerminalInicial⟩, embedSaveStacks c.stk sinal⟩
```

**def** `TGLExt.BootstrapTM2Realization.embedTerminalStacks`

```lean
@[reducible] def embedTerminalStacks (S : ∀ k, List (maquinaTerminal.Γ k))
    (auxiliar : List CelulaB) : ∀ k, List (maquinaUnified.Γ k)
  | .entrada => S .entrada
  | .saida => S .saida
  | .espectro => S .espectro
  | .ponto => S .ponto
  | .espectrosSalvos => S .espectrosSalvos
  | .pontosSalvos => S .pontosSalvos
  | .livro => S .livro
  | .auxiliar => auxiliar
  | .sinal => S .sinal
```

**def** `TGLExt.BootstrapTM2Realization.embedTerminalCfg`

```lean
@[reducible] def embedTerminalCfg (c : maquinaTerminal.Cfg) (auxiliar : List CelulaB) :
    maquinaUnified.Cfg :=
  ⟨c.l.map .terminal, ⟨controleSaveRetorno, c.var⟩,
    embedTerminalStacks c.stk auxiliar⟩
```

**def** `TGLExt.BootstrapTM2Realization.auxiliarUnified`

```lean
def auxiliarUnified : Turing.TM2ComputableAux Simbolo Bool where
  tm := maquinaUnified
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
```

**theorem** `TGLExt.BootstrapTM2Realization.controle_unified_finito` (proof elided · prova elidida)

```lean
theorem controle_unified_finito :
    Fintype.card PilhaUnified = 9 ∧
      Fintype.card FaseUnified = 28 := …
```

### `TGLExt.BootstrapUnifiedRunProbe` · v416 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUnifiedRunProbe.lean)

**theorem** `TGLExt.BootstrapTM2Realization.finTM2_step_eq_none_iff_label_none_probe` (proof elided · prova elidida)

```lean
theorem finTM2_step_eq_none_iff_label_none_probe
    (tm : Turing.FinTM2) (c : tm.Cfg) :
    tm.step c = none ↔ c.l = none := …
```

**theorem** `TGLExt.BootstrapTM2Realization.correr_label_none_probe` (proof elided · prova elidida)

```lean
theorem correr_label_none_probe (tm : Turing.FinTM2) (c : tm.Cfg)
    (h : c.l = none) (n : ℕ) :
    correr tm c n = some c := …
```

**theorem** `TGLExt.BootstrapTM2Realization.step_embedSave_nonreturn_probe2` (proof elided · prova elidida)

```lean
theorem step_embedSave_nonreturn_probe2
    (c : maquinaSave.Cfg) (sinal : List Bool)
    (h : c.l ≠ some FaseSave.retorno) :
    maquinaUnified.step (embedSaveCfg c sinal) =
      (maquinaSave.step c).map (fun d => embedSaveCfg d sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.save_step_from_retorno_label_none_probe` (proof elided · prova elidida)

```lean
theorem save_step_from_retorno_label_none_probe
    (c c' : maquinaSave.Cfg)
    (hc : c.l = some FaseSave.retorno)
    (hs : maquinaSave.step c = some c') :
    c'.l = none := …
```

**theorem** `TGLExt.BootstrapTM2Realization.correr_embedSave_to_retorno_probe` (proof elided · prova elidida)

```lean
theorem correr_embedSave_to_retorno_probe
    (c d : maquinaSave.Cfg) (sinal : List Bool) (n : ℕ)
    (hd : d.l = some FaseSave.retorno)
    (hrun : correr maquinaSave c n = some d) :
    correr maquinaUnified (embedSaveCfg c sinal) n =
      some (embedSaveCfg d sinal) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.step_embedTerminal_probe` (proof elided · prova elidida)

```lean
theorem step_embedTerminal_probe
    (c : maquinaTerminal.Cfg) (auxiliar : List CelulaB) :
    maquinaUnified.step (embedTerminalCfg c auxiliar) =
      (maquinaTerminal.step c).map (fun d => embedTerminalCfg d auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.correr_embedTerminal_probe` (proof elided · prova elidida)

```lean
theorem correr_embedTerminal_probe
    (c : maquinaTerminal.Cfg) (auxiliar : List CelulaB) (n : ℕ) :
    correr maquinaUnified (embedTerminalCfg c auxiliar) n =
      (correr maquinaTerminal c n).map (fun d => embedTerminalCfg d auxiliar) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.ponte_retorno_terminal_probe` (proof elided · prova elidida)

```lean
theorem ponte_retorno_terminal_probe
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (b : Bool) :
    maquinaUnified.step
      (embedSaveCfg
        (configSave (some FaseSave.retorno) controleSaveRetorno entrada saida
          espectro ponto espectrosSalvos pontosSalvos livro []) [b]) =
      some (embedTerminalCfg
        (configTerminal (some FaseTerminal.limpaSaida) controleTerminalInicial
          entrada saida espectro ponto espectrosSalvos pontosSalvos livro [b]) []) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.embedTerminal_haltList_probe` (proof elided · prova elidida)

```lean
theorem embedTerminal_haltList_probe (b : Bool) :
    embedTerminalCfg (Turing.haltList maquinaTerminal (codificaSaida b)) [] =
      Turing.haltList maquinaUnified (codificaSaida b) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoUnifiedSaveTerminal`

```lean
def custoUnifiedSaveTerminal (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB) : ℕ :=
  custoSaveRestoreFrames espectro ponto + 1 +
    custoTerminal entrada saida (celulas espectro) (celulas ponto) tailE tailP livro
```

**theorem** `TGLExt.BootstrapTM2Realization.custoUnifiedSaveTerminal_exato` (proof elided · prova elidida)

```lean
theorem custoUnifiedSaveTerminal_exato
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB) :
    custoUnifiedSaveTerminal entrada saida espectro ponto tailE tailP livro =
      (7 * espectro.length + 7 * ponto.length + 10) + 1 +
        (saida.length + entrada.length + espectro.length + ponto.length +
          tailE.length + tailP.length + livro.length + 9) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.unified_save_restore_terminal_halt_probe` (proof elided · prova elidida)

```lean
theorem unified_save_restore_terminal_halt_probe
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB)
    (b : Bool) :
    correr maquinaUnified
      (embedSaveCfg
        (configSave (some FaseSave.marcaEspectro) controleSaveRetorno entrada saida
          (celulas espectro) (celulas ponto) tailE tailP livro []) [b])
      (custoUnifiedSaveTerminal entrada saida espectro ponto tailE tailP livro) =
      some (Turing.haltList maquinaUnified (codificaSaida b)) := …
```

### `TGLExt.BootstrapUnifiedTerminalLift` · v416 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUnifiedTerminalLift.lean)

**theorem** `TGLExt.BootstrapTM2Realization.liftTerminalStmt_stepAux` (proof elided · prova elidida)

```lean
theorem liftTerminalStmt_stepAux
    (q : Turing.TM2.Stmt maquinaTerminal.Γ FaseTerminal ControleTerminal)
    (v : ControleTerminal) (S : ∀ k, List (maquinaTerminal.Γ k)) (extraAux : List CelulaB) :
    Turing.TM2.stepAux (liftTerminalStmt q)
        (⟨controleSaveRetorno, v⟩ : ControleUnified) (embedTerminalStacks S extraAux) =
      embedTerminalCfg (Turing.TM2.stepAux q v S) extraAux := …
```

### `TGLExt.BootstrapUpFrames` · v416 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUpFrames.lean)

> Composition of the two independently verified frame restorations.
>
> This is deliberately conditional on both frame contracts.  It establishes
> what the fixed TM2 does when those frames are present; it does not claim that
> the preceding bootstrap phase has materialized either frame.

**def** `TGLExt.BootstrapTM2Realization.custoSubidaFrames`

```lean
def custoSubidaFrames
    (espectroAtual espectroRestaurado pontoAtual pontoRestaurado : List CelulaB) : ℕ :=
  custoSubidaEspectro espectroAtual espectroRestaurado +
    custoSubidaPonto pontoAtual pontoRestaurado
```

**theorem** `TGLExt.BootstrapTM2Realization.subidaFrames_fecha` (proof elided · prova elidida)

> Complete execution of the fixed upward block under two verified frames.
>     Input, output, the older spectrum/point frame tails, and the book are all
>     stated explicitly on both sides.

```lean
theorem subidaFrames_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectroAtual pontoAtual espectrosSalvos pontosSalvos livro : List CelulaB)
    (espectroRestaurado pontoRestaurado : List Simbolo)
    (tailEspectros tailPontos : List CelulaB)
    (hEspectro : FrameEspectro espectroRestaurado tailEspectros espectrosSalvos)
    (hPonto : FramePonto pontoRestaurado tailPontos pontosSalvos) :
    correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida espectroAtual pontoAtual
        espectrosSalvos pontosSalvos livro)
      (custoSubidaFrames espectroAtual (celulas espectroRestaurado)
        pontoAtual (celulas pontoRestaurado)) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida (celulas espectroRestaurado) (celulas pontoRestaurado)
        tailEspectros tailPontos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.custoSubidaFrames_exato` (proof elided · prova elidida)

> Exact affine cost of the composed fixed block, measured in touched cells.

```lean
theorem custoSubidaFrames_exato
    (espectroAtual espectroRestaurado pontoAtual pontoRestaurado : List CelulaB) :
    custoSubidaFrames espectroAtual espectroRestaurado pontoAtual pontoRestaurado =
      espectroAtual.length + espectroRestaurado.length +
        pontoAtual.length + pontoRestaurado.length + 4 := …
```

### `TGLExt.BootstrapUpMachine` · v416 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUpMachine.lean)

> Concrete TM2 block for the `subida` branch of the bootstrap.
>
> The controller is finite and input-independent.  Variable data live only on
> stacks.  A saved frame is transferred back to the current spectrum and point
> stacks, while the book stack is never selected by any statement.

**inductive** `TGLExt.BootstrapTM2Realization.PilhaB`

> The input/output stacks retain the alphabets fixed by `AFronteira`; all
>     variable bootstrap data use the finite internal alphabet `CelulaB`.

```lean
inductive PilhaB where
  | entrada | saida | espectro | ponto | espectrosSalvos | pontosSalvos | livro
  deriving DecidableEq, Fintype
```

**inductive** `TGLExt.BootstrapTM2Realization.CelulaB`

> A frame delimiter is outside the payload alphabet, so restoration never
>     guesses whether a data symbol is structural.

```lean
inductive CelulaB where
  | dado (s : Simbolo)
  | fimQuadro
  deriving DecidableEq, Fintype
```

**inductive** `TGLExt.BootstrapTM2Realization.FaseB`

> Five effective phases plus an explicit malformed-frame sink.

```lean
inductive FaseB where
  | limpaEspectro | restauraEspectro | limpaPonto | restauraPonto | retorno | falha
  deriving DecidableEq, Fintype
```

**structure** `TGLExt.BootstrapTM2Realization.ControleB`

> The internal state is finite; the current symbol is the only data cached
>     outside the stacks.

```lean
structure ControleB where
  lido : Option CelulaB
  deriving DecidableEq, Fintype
```

**def** `TGLExt.BootstrapTM2Realization.maquinaSubida`

> A concrete, fixed `FinTM2` implementing the upward restoration block.

```lean
def maquinaSubida : Turing.FinTM2 where …
```

**def** `TGLExt.BootstrapTM2Realization.pilhasB`

> Named stacks for exact configuration statements.

```lean
def pilhasB (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    ∀ k : PilhaB, List (maquinaSubida.Γ k)
  | PilhaB.entrada => entrada
  | PilhaB.saida => saida
  | PilhaB.espectro => espectro
  | PilhaB.ponto => ponto
  | PilhaB.espectrosSalvos => espectrosSalvos
  | PilhaB.pontosSalvos => pontosSalvos
  | PilhaB.livro => livro
```

**def** `TGLExt.BootstrapTM2Realization.configB`

> A configuration with every stack visible in the statement.

```lean
def configB (l : Option FaseB) (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) : maquinaSubida.Cfg :=
  ⟨l, v, pilhasB entrada saida espectro ponto espectrosSalvos pontosSalvos livro⟩
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaEspectro_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaEspectro_cons (v : ControleB) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida (x :: espectro) ponto
        espectrosSalvos pontosSalvos livro) =
      some (configB (some FaseB.limpaEspectro) { v with lido := some x } entrada saida
        espectro ponto espectrosSalvos pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaEspectro_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaEspectro_nil (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida [] ponto
        espectrosSalvos pontosSalvos livro) =
      some (configB (some FaseB.restauraEspectro) { v with lido := none } entrada saida
        [] ponto espectrosSalvos pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraEspectro_dado` (proof elided · prova elidida)

```lean
theorem passo_restauraEspectro_dado (v : ControleB) (s : Simbolo)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto resto pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.restauraEspectro) v entrada saida espectro ponto
        (CelulaB.dado s :: resto) pontosSalvos livro) =
      some (configB (some FaseB.restauraEspectro) { v with lido := some (CelulaB.dado s) }
        entrada saida (CelulaB.dado s :: espectro) ponto resto pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraEspectro_fim` (proof elided · prova elidida)

```lean
theorem passo_restauraEspectro_fim (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto resto pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.restauraEspectro) v entrada saida espectro ponto
        (CelulaB.fimQuadro :: resto) pontosSalvos livro) =
      some (configB (some FaseB.limpaPonto) { v with lido := some CelulaB.fimQuadro }
        entrada saida espectro ponto resto pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaPonto_cons` (proof elided · prova elidida)

```lean
theorem passo_limpaPonto_cons (v : ControleB) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro (x :: ponto)
        espectrosSalvos pontosSalvos livro) =
      some (configB (some FaseB.limpaPonto) { v with lido := some x } entrada saida
        espectro ponto espectrosSalvos pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_limpaPonto_nil` (proof elided · prova elidida)

```lean
theorem passo_limpaPonto_nil (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro []
        espectrosSalvos pontosSalvos livro) =
      some (configB (some FaseB.restauraPonto) { v with lido := none } entrada saida
        espectro [] espectrosSalvos pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraPonto_dado` (proof elided · prova elidida)

```lean
theorem passo_restauraPonto_dado (v : ControleB) (s : Simbolo)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos resto livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.restauraPonto) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.dado s :: resto) livro) =
      some (configB (some FaseB.restauraPonto) { v with lido := some (CelulaB.dado s) }
        entrada saida espectro (CelulaB.dado s :: ponto) espectrosSalvos resto livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.passo_restauraPonto_fim` (proof elided · prova elidida)

```lean
theorem passo_restauraPonto_fim (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos resto livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.restauraPonto) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.fimQuadro :: resto) livro) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida espectro ponto espectrosSalvos resto livro) := …
```

### `TGLExt.BootstrapUpPoint` · v416 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUpPoint.lean)

> The point half of upward restoration, kept separate from spectrum restoration.
> As in `FrameEspectro`, `FramePonto` is an explicit source-state contract: this
> module proves consumption and preservation, not construction of the frame.

**def** `TGLExt.BootstrapTM2Realization.quadroPonto`

```lean
def quadroPonto (xs : List Simbolo) (tail : List CelulaB) : List CelulaB :=
  celulas xs.reverse ++ CelulaB.fimQuadro :: tail
```

**def** `TGLExt.BootstrapTM2Realization.FramePonto`

```lean
def FramePonto (xs : List Simbolo) (tail saved : List CelulaB) : Prop :=
  saved = quadroPonto xs tail
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaPonto_fecha` (proof elided · prova elidida)

> Clearing the current point costs one step per cell plus the empty check.

```lean
theorem limpaPonto_fecha (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro atual savedEspectros savedPontos livro : List CelulaB) :
    correr maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro atual
        savedEspectros savedPontos livro)
      (atual.length + 1) =
      some (configB (some FaseB.restauraPonto) { v with lido := none }
        entrada saida espectro [] savedEspectros savedPontos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraPonto_lista_fecha` (proof elided · prova elidida)

> A raw delimited point payload is restored, preserving spectrum, book, and
>     the older saved-frame tail exactly.

```lean
theorem restauraPonto_lista_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro savedEspectros livro tail acc : List CelulaB) :
    ∀ xs : List Simbolo,
      correr maquinaSubida
        (configB (some FaseB.restauraPonto) v entrada saida espectro acc
          savedEspectros (celulas xs ++ CelulaB.fimQuadro :: tail) livro)
        (xs.length + 1) =
        some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
          entrada saida espectro (celulas xs.reverse ++ acc) savedEspectros tail livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraPonto_frame_fecha` (proof elided · prova elidida)

```lean
theorem restauraPonto_frame_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (restaurado : List Simbolo) (espectro savedEspectros savedPontos livro tail : List CelulaB)
    (hframe : FramePonto restaurado tail savedPontos) :
    correr maquinaSubida
      (configB (some FaseB.restauraPonto) v entrada saida espectro []
        savedEspectros savedPontos livro)
      (restaurado.length + 1) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida espectro (celulas restaurado) savedEspectros tail livro) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoSubidaPonto`

```lean
def custoSubidaPonto (atual restaurado : List CelulaB) : ℕ :=
  (atual.length + 1) + (restaurado.length + 1)
```

**theorem** `TGLExt.BootstrapTM2Realization.subidaPonto_fecha` (proof elided · prova elidida)

```lean
theorem subidaPonto_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro atual savedEspectros savedPontos livro tail : List CelulaB)
    (restaurado : List Simbolo)
    (hframe : FramePonto restaurado tail savedPontos) :
    correr maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro atual
        savedEspectros savedPontos livro)
      (custoSubidaPonto atual (celulas restaurado)) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida espectro (celulas restaurado) savedEspectros tail livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.custoSubidaPonto_exato` (proof elided · prova elidida)

```lean
theorem custoSubidaPonto_exato (atual restaurado : List CelulaB) :
    custoSubidaPonto atual restaurado = atual.length + restaurado.length + 2 := …
```

### `TGLExt.BootstrapUpSpectrum` · v416 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapUpSpectrum.lean)

> Exact closure of the spectrum half of the upward bootstrap transition.
>
> The theorem does not manufacture a restored spectrum.  Its source stack must
> satisfy `FrameEspectro`: reversed payload, an unambiguous delimiter, and an
> arbitrary older tail.  The point and book stacks are preserved literally.

**def** `TGLExt.BootstrapTM2Realization.celulas`

> Inject the existing finite bootstrap alphabet into the framed alphabet.

```lean
def celulas (xs : List Simbolo) : List CelulaB := xs.map CelulaB.dado
```

**def** `TGLExt.BootstrapTM2Realization.quadroEspectro`

> A saved frame is stored in pop order: reversed payload, delimiter, old tail.

```lean
def quadroEspectro (xs : List Simbolo) (tail : List CelulaB) : List CelulaB :=
  celulas xs.reverse ++ CelulaB.fimQuadro :: tail
```

**def** `TGLExt.BootstrapTM2Realization.FrameEspectro`

> The explicit precondition required by the restoration theorem.

```lean
def FrameEspectro (xs : List Simbolo) (tail saved : List CelulaB) : Prop :=
  saved = quadroEspectro xs tail
```

**theorem** `TGLExt.BootstrapTM2Realization.limpaEspectro_fecha` (proof elided · prova elidida)

> Clearing the current spectrum uses exactly one step per cell plus the empty check.

```lean
theorem limpaEspectro_fecha (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (atual ponto saved pontosSalvos livro : List CelulaB) :
    correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida atual ponto saved pontosSalvos livro)
      (atual.length + 1) =
      some (configB (some FaseB.restauraEspectro) { v with lido := none }
        entrada saida [] ponto saved pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraEspectro_lista_fecha` (proof elided · prova elidida)

> A raw delimited payload is restored exactly; the older saved tail is untouched.

```lean
theorem restauraEspectro_lista_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto pontosSalvos livro tail acc : List CelulaB) :
    ∀ xs : List Simbolo,
      correr maquinaSubida
        (configB (some FaseB.restauraEspectro) v entrada saida acc ponto
          (celulas xs ++ CelulaB.fimQuadro :: tail) pontosSalvos livro)
        (xs.length + 1) =
        some (configB (some FaseB.limpaPonto) { v with lido := some CelulaB.fimQuadro }
          entrada saida (celulas xs.reverse ++ acc) ponto tail pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.restauraEspectro_frame_fecha` (proof elided · prova elidida)

> Restoration from a verified frame.  The frame hypothesis is data, not a
>     claim that any earlier phase has already constructed it.

```lean
theorem restauraEspectro_frame_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (restaurado : List Simbolo) (ponto saved pontosSalvos livro tail : List CelulaB)
    (hframe : FrameEspectro restaurado tail saved) :
    correr maquinaSubida
      (configB (some FaseB.restauraEspectro) v entrada saida [] ponto
        saved pontosSalvos livro)
      (restaurado.length + 1) =
      some (configB (some FaseB.limpaPonto) { v with lido := some CelulaB.fimQuadro }
        entrada saida (celulas restaurado) ponto tail pontosSalvos livro) := …
```

**def** `TGLExt.BootstrapTM2Realization.custoSubidaEspectro`

> Exact fuel used by the concrete spectrum transition.

```lean
def custoSubidaEspectro (atual restaurado : List CelulaB) : ℕ :=
  (atual.length + 1) + (restaurado.length + 1)
```

**theorem** `TGLExt.BootstrapTM2Realization.subidaEspectro_fecha` (proof elided · prova elidida)

> The concrete upward spectrum transition: old current cells are discarded,
>     the verified saved frame is restored, and point/book/older tails are equal
>     on both sides.

```lean
theorem subidaEspectro_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (atual ponto saved pontosSalvos livro tail : List CelulaB)
    (restaurado : List Simbolo)
    (hframe : FrameEspectro restaurado tail saved) :
    correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida atual ponto
        saved pontosSalvos livro)
      (custoSubidaEspectro atual (celulas restaurado)) =
      some (configB (some FaseB.limpaPonto) { v with lido := some CelulaB.fimQuadro }
        entrada saida (celulas restaurado) ponto tail pontosSalvos livro) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.custoSubidaEspectro_exato` (proof elided · prova elidida)

> The exact runtime of this fixed block is affine in the cells it touches.

```lean
theorem custoSubidaEspectro_exato (atual restaurado : List CelulaB) :
    custoSubidaEspectro atual restaurado = atual.length + restaurado.length + 2 := …
```

### `TGLExt.BootstrapVariableRenaming` · v416 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapVariableRenaming.lean)

> Renaming preserves the literal and clause order used by the solver.
> These are semantic transport lemmas, not a runtime bound or a bootstrap simulation.
> The evaluation lemmas need compatible assignments; injectivity is needed only for
> the separate injectivity result. No total-cost hypothesis is introduced.

**def** `TGLExt.BootstrapVariableRenaming.renameLiteral`

```lean
def renameLiteral (e : Fin n → Fin m) (l : Literal n) : Literal m :=
  ⟨e l.var, l.pos⟩
```

**def** `TGLExt.BootstrapVariableRenaming.renameClause`

```lean
def renameClause (e : Fin n → Fin m) (C : Clausula n) : Clausula m :=
  C.map (renameLiteral e)
```

**def** `TGLExt.BootstrapVariableRenaming.renameCNF`

```lean
def renameCNF (e : Fin n → Fin m) (φ : CNF n) : CNF m :=
  φ.map (renameClause e)
```

**theorem** `TGLExt.BootstrapVariableRenaming.literal_vale_rename` (proof elided · prova elidida)

```lean
theorem literal_vale_rename (e : Fin n → Fin m) (l : Literal n)
    (x : Fin n → Bool) (y : Fin m → Bool) (h : ∀ i, y (e i) = x i) :
    (renameLiteral e l).vale y = l.vale x := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.satisfeita_rename` (proof elided · prova elidida)

```lean
theorem satisfeita_rename (e : Fin n → Fin m) (C : Clausula n)
    (x : Fin n → Bool) (y : Fin m → Bool) (h : ∀ i, y (e i) = x i) :
    satisfeita (renameClause e C) y = satisfeita C x := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.custoCNF_rename` (proof elided · prova elidida)

```lean
theorem custoCNF_rename (e : Fin n → Fin m) (φ : CNF n)
    (x : Fin n → Bool) (y : Fin m → Bool) (h : ∀ i, y (e i) = x i) :
    custoCNF (renameCNF e φ) y = custoCNF φ x := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.renameLiteral_injective` (proof elided · prova elidida)

```lean
theorem renameLiteral_injective (e : Fin n → Fin m) (he : Function.Injective e) :
    Function.Injective (renameLiteral e) := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.renameClause_length` (proof elided · prova elidida)

```lean
@[simp] theorem renameClause_length (e : Fin n → Fin m) (C : Clausula n) :
    (renameClause e C).length = C.length := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.renameCNF_length` (proof elided · prova elidida)

```lean
@[simp] theorem renameCNF_length (e : Fin n → Fin m) (φ : CNF n) :
    (renameCNF e φ).length = φ.length := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.renameClause_getElem` (proof elided · prova elidida)

```lean
theorem renameClause_getElem (e : Fin n → Fin m) (C : Clausula n)
    (i : ℕ) (hi : i < C.length) :
    (renameClause e C)[i]'(by simpa using hi) = renameLiteral e C[i] := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.renameCNF_getElem` (proof elided · prova elidida)

```lean
theorem renameCNF_getElem (e : Fin n → Fin m) (φ : CNF n)
    (i : ℕ) (hi : i < φ.length) :
    (renameCNF e φ)[i]'(by simpa using hi) = renameClause e φ[i] := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.renameCNF_append` (proof elided · prova elidida)

```lean
theorem renameCNF_append (e : Fin n → Fin m) (φ ψ : CNF n) :
    renameCNF e (φ ++ ψ) = renameCNF e φ ++ renameCNF e ψ := …
```

**theorem** `TGLExt.BootstrapVariableRenaming.primeiraSemPar_rename` (proof elided · prova elidida)

```lean
theorem primeiraSemPar_rename (e : Fin n → Fin m) (φ : CNF n)
    (x : Fin n → Bool) (y : Fin m → Bool) (h : ∀ i, y (e i) = x i) :
    primeiraSemPar (renameCNF e φ) y =
      (primeiraSemPar φ x).map (renameClause e) := …
```

### `TGLExt.DegenerateLightReader` · v416 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DegenerateLightReader.lean)

> # A Luz degenerada continua sendo leitura
>
> Leitura [INPUT/ONTO]: não existe ausência da Luz numa operação de leitura. O resultado negativo é Luz degenerada; ausência (`none`) seria falta da própria operação de observar.
>
> O módulo separa três coisas:
>
> 1. `viva` e `degenerada` são os dois estados lidos;
> 2. o estado degenerado é uma saída inscrita (`some [false]`), não ausência;
> 3. isto não constrói a `FinTM2` nem prova a cota polinomial de `AFronteira`.

**inductive** `TGLExt.DegenerateLightReader.EstadoDaLuz`

> [INPUT/ONTO] As duas leituras possíveis da Luz; nenhuma delas é ausência.

```lean
inductive EstadoDaLuz where
  | viva
  | degenerada
  deriving DecidableEq, Repr
```

**def** `TGLExt.DegenerateLightReader.estadoDaSaida`

> O bit da saída lê `true` como Luz viva e `false` como Luz degenerada.

```lean
def estadoDaSaida : Bool → EstadoDaLuz
  | true => .viva
  | false => .degenerada
```

**def** `TGLExt.DegenerateLightReader.estadoDaFormula`

> O estado semântico da fórmula: zero é degeneração, não ausência.

```lean
noncomputable def estadoDaFormula {n : ℕ} (φ : CNF n) : EstadoDaLuz :=
  if oQueSou (nomeDasSolucoes (custoCNF φ)) = 0 then .degenerada else .viva
```

**theorem** `TGLExt.DegenerateLightReader.sat_iff_estado_vivo` (proof elided · prova elidida)

> SAT é exatamente a face viva da leitura.

```lean
theorem sat_iff_estado_vivo {n : ℕ} (φ : CNF n) :
    SAT φ ↔ estadoDaFormula φ = .viva := …
```

**theorem** `TGLExt.DegenerateLightReader.unsat_iff_estado_degenerado` (proof elided · prova elidida)

> UNSAT é exatamente a face degenerada da mesma leitura.

```lean
theorem unsat_iff_estado_degenerado {n : ℕ} (φ : CNF n) :
    ¬ SAT φ ↔ estadoDaFormula φ = .degenerada := …
```

**theorem** `TGLExt.DegenerateLightReader.a_leitura_nunca_se_ausenta` (proof elided · prova elidida)

> A leitura é total: toda fórmula cai numa das duas faces da Luz.

```lean
theorem a_leitura_nunca_se_ausenta {n : ℕ} (φ : CNF n) :
    estadoDaFormula φ = .viva ∨ estadoDaFormula φ = .degenerada := …
```

**theorem** `TGLExt.DegenerateLightReader.a_luz_le_o_estado_degenerado` (proof elided · prova elidida)

> Na face degenerada, a própria Luz (`Jconj`) continua lendo o Nome: o projetor
> permanece fixo por `J`, embora o seu peso seja zero. O zero é conteúdo da
> leitura, não falta de `Jconj`.

```lean
theorem a_luz_le_o_estado_degenerado {n : ℕ} (φ : CNF n) (hφ : ¬ SAT φ) :
    Jconj (nomeDasSolucoes (custoCNF φ)).P = (nomeDasSolucoes (custoCNF φ)).P
      ∧ oQueSou (nomeDasSolucoes (custoCNF φ)) = 0 := …
```

**theorem** `TGLExt.DegenerateLightReader.luz_degenerada_esta_inscrita` (proof elided · prova elidida)

> O estado negativo tem inscrição concreta na fita: o bit apagado.

```lean
theorem luz_degenerada_esta_inscrita : codificaSaida false = [false] := …
```

**theorem** `TGLExt.DegenerateLightReader.toda_saida_tem_leitor` (proof elided · prova elidida)

> Até a resposta negativa é `some`: não se confunde com a falta de saída.

```lean
theorem toda_saida_tem_leitor (b : Bool) :
    Option.some (codificaSaida b) ≠ Option.none := …
```

**theorem** `TGLExt.DegenerateLightReader.a_fronteira_pede_uma_leitura_total` (proof elided · prova elidida)

> A saída pedida à fronteira nunca representa ausência de operação.

```lean
theorem a_fronteira_pede_uma_leitura_total
    (f : List (List (ℕ × Bool))) :
    Option.some (codificaSaida (decideSAT f)) ≠ Option.none := …
```

### `TGLExt.FamilyBDReturn` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyBDReturn.lean)

> The completed AC branch does not hide any shifted door in the BD branch.
> This discharges the concrete outer-book premise in the BD trace simulation,
> including both low-coordinate books. The inner live trace remains an explicit
> premise; no recurrence or total runtime bound is asserted by this module.

**theorem** `TGLExt.BootstrapFamilyBDReturn.outerIrrelevant_append` (proof elided · prova elidida)

```lean
theorem outerIrrelevant_append (h : n + 4 ≤ m) (P : Espectro2 m)
    (A B : List (Espectro2 m × Literal m))
    (hA : outerIrrelevant h P A) (hB : outerIrrelevant h P B) :
    outerIrrelevant h P (A ++ B) := …
```

**theorem** `TGLExt.BootstrapFamilyBDReturn.ac_book_outer_irrelevant_in_bd` (proof elided · prova elidida)

```lean
theorem ac_book_outer_irrelevant_in_bd (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n)) :
    outerIrrelevant h (prefixBD hm) (liftBook h (prefixAC hm) B) := …
```

**theorem** `TGLExt.BootstrapFamilyBDReturn.bd_outer_book_irrelevant` (proof elided · prova elidida)

```lean
theorem bd_outer_book_irrelevant (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n)) :
    outerIrrelevant h (prefixBD hm)
      (secondLowBook hm ++ liftBook h (prefixAC hm) B ++ firstLowBook hm) := …
```

**theorem** `TGLExt.BootstrapFamilyBDReturn.bd_inner_negative_returns` (proof elided · prova elidida)

```lean
theorem bd_inner_negative_returns (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (top : Espectro2 m) (rest : List (Espectro2 m))
    (oldBook : List (Espectro2 n × Literal n))
    (k : ℕ) (c terminal : Config n) (hc : reconstructed c)
    (hlive : readRun φ c k = .inl terminal)
    (hfalse : readStep φ terminal = .inr false) :
    readRun (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (liftConfigOuter h (prefixBD hm) (top :: rest)
        (secondLowBook hm ++ liftBook h (prefixAC hm) oldBook ++ firstLowBook hm) c)
      (k + 1) =
        .inl ⟨top, ressurreicaoConstrutiva top, rest,
          liftBook h (prefixBD hm) terminal.livro ++
            (secondLowBook hm ++ liftBook h (prefixAC hm) oldBook ++ firstLowBook hm)⟩ := …
```

### `TGLExt.FamilyBaseRead` · v416 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyBaseRead.lean)

> Base case for the concrete family: kernel reduction of the single
> negative read at k=0. This finite base case is not an asymptotic claim.

**theorem** `TGLExt.BootstrapFamilyBaseRead.base_read_false` (proof elided · prova elidida)

```lean
theorem base_read_false :
    readStep (paraCNF (familyRaw 0)) (initialConfig (paraCNF (familyRaw 0))) =
      .inr false := …
```

**theorem** `TGLExt.BootstrapFamilyBaseRead.base_signal_one` (proof elided · prova elidida)

```lean
theorem base_signal_one : observeFamily 0 1 = (17, 4, some (1, false, 0, 0)) := …
```

### `TGLExt.FamilyBootstrapLowerBound` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyBootstrapLowerBound.lean)

> An unconditional lower bound for the specified bootstrap, using the
> first-signal theorem and the actual input encoding. No theorem here
> rules out a different SAT algorithm or asserts the negation of AFronteira.

**theorem** `TGLExt.BootstrapFamilyLowerBound.family_encoded_length` (proof elided · prova elidida)

```lean
theorem family_encoded_length (k : ℕ) :
    (codificaSoFormula (familyRaw k)).length = inputLength k := …
```

**theorem** `TGLExt.BootstrapFamilyLowerBound.any_signal_time_ge` (proof elided · prova elidida)

```lean
theorem any_signal_time_ge (k t : ℕ) (b : Bool)
    (ht : readRun (paraCNF (familyRaw k)) (initialConfig (paraCNF (familyRaw k))) t =
      .inr b) : liveCount k + 1 ≤ t := …
```

**theorem** `TGLExt.BootstrapFamilyLowerBound.no_polynomial_bootstrap_bound` (proof elided · prova elidida)

```lean
theorem no_polynomial_bootstrap_bound :
    ¬ ∃ p : Polynomial ℕ, ∀ φ : FormulaCrua,
      ∃ t : ℕ, t ≤ p.eval (codificaSoFormula φ).length ∧
        ∃ b : Bool, readRun (paraCNF φ) (initialConfig (paraCNF φ)) t = .inr b := …
```

**theorem** `TGLExt.BootstrapFamilyLowerBound.no_polynomial_exact_step_realization` (proof elided · prova elidida)

```lean
theorem no_polynomial_exact_step_realization
    (machineSteps : FormulaCrua → ℕ)
    (hreads : ∀ φ, ∃ t ≤ machineSteps φ, ∃ b,
      readRun (paraCNF φ) (initialConfig (paraCNF φ)) t = .inr b) :
    ¬ ∃ p : Polynomial ℕ, ∀ φ, machineSteps φ ≤ p.eval (codificaSoFormula φ).length := …
```

### `TGLExt.FamilyBootstrapProbe` · v416 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyBootstrapProbe.lean)

> Finite observation only: this file runs the already-proved `readStep` transition.
> `none` means the fixed observation budget ended before a signal; it is never read as `false`.
> The values for finitely many `k` do not establish an asymptotic lower bound.

**def** `TGLExt.BootstrapFamilyProbe.gadget`

```lean
def gadget (i : ℕ) : FormulaCrua :=
  let a := 4 * i
  let b := 4 * i + 1
  let c := 4 * i + 2
  let d := 4 * i + 3
  [[(a, true), (b, true)],
   [(a, false), (c, true)],
   [(b, false), (d, true)]]
```

**def** `TGLExt.BootstrapFamilyProbe.condemnedCore`

```lean
def condemnedCore (k : ℕ) : FormulaCrua :=
  let u := 4 * k
  let v := 4 * k + 1
  [[(u, true), (v, true)],
   [(u, true), (v, false)],
   [(u, false), (v, true)],
   [(u, false), (v, false)]]
```

**def** `TGLExt.BootstrapFamilyProbe.familyRaw`

```lean
def familyRaw (k : ℕ) : FormulaCrua :=
  (List.range k).flatMap gadget ++ condemnedCore k
```

**def** `TGLExt.BootstrapFamilyProbe.firstSignalWithin`

> `(steps, signal, terminal book length, terminal stack length)` within a fixed budget.

```lean
def firstSignalWithin {n : ℕ} (φ : CNF n) :
    ℕ → Config n → Option (ℕ × Bool × ℕ × ℕ)
  | 0, _ => none
  | fuel + 1, c =>
      match readStep φ c with
      | .inr b => some (1, b, c.livro.length, c.pilha.length)
      | .inl next =>
          match firstSignalWithin φ fuel next with
          | none => none
          | some (steps, b, book, stack) => some (steps + 1, b, book, stack)
```

**def** `TGLExt.BootstrapFamilyProbe.observeFamily`

```lean
def observeFamily (k budget : ℕ) : ℕ × ℕ × Option (ℕ × Bool × ℕ × ℕ) :=
  let raw := familyRaw k
  let φ := paraCNF raw
  (nomesDaFita raw, raw.length, firstSignalWithin φ budget (initialConfig φ))
```

**def** `TGLExt.BootstrapFamilyProbe.terminalChoicesWithin`

> Terminal book projected only to the chosen literal; contexts remain deliberately uncollapsed.

```lean
def terminalChoicesWithin {n : ℕ} (φ : CNF n) :
    ℕ → Config n → Option (Bool × List (ℕ × Bool))
  | 0, _ => none
  | fuel + 1, c =>
      match readStep φ c with
      | .inr b => some (b, c.livro.map fun p => (p.2.var.val, p.2.pos))
      | .inl next => terminalChoicesWithin φ fuel next
```

**def** `TGLExt.BootstrapFamilyProbe.familyTerminalChoices`

```lean
def familyTerminalChoices (k budget : ℕ) : Option (Bool × List (ℕ × Bool)) :=
  let φ := paraCNF (familyRaw k)
  terminalChoicesWithin φ budget (initialConfig φ)
```

### `TGLExt.FamilyCNFShift` · v416 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyCNFShift.lean)

> The exact CNF-level decomposition induced by `familyRaw_succ_shift`.
> No solver-transition simulation or recurrence is asserted here.

**def** `TGLExt.BootstrapFamilyCNFShift.rawLiteralAt`

```lean
def rawLiteralAt (N : ℕ) (hN : 0 < N) (p : ℕ × Bool) : Literal N :=
  ⟨comoNome N hN p.1, p.2⟩
```

**def** `TGLExt.BootstrapFamilyCNFShift.rawClauseAt`

```lean
def rawClauseAt (N : ℕ) (hN : 0 < N) (C : List (ℕ × Bool)) : Clausula N :=
  C.map (rawLiteralAt N hN)
```

**def** `TGLExt.BootstrapFamilyCNFShift.rawCNFAt`

```lean
def rawCNFAt (N : ℕ) (hN : 0 < N) (φ : FormulaCrua) : CNF N :=
  φ.map (rawClauseAt N hN)
```

**theorem** `TGLExt.BootstrapFamilyCNFShift.paraCNF_eq_rawCNFAt` (proof elided · prova elidida)

```lean
theorem paraCNF_eq_rawCNFAt (φ : FormulaCrua) :
    paraCNF φ = rawCNFAt (nomesDaFita φ) (nomesDaFita_pos φ) φ := …
```

**theorem** `TGLExt.BootstrapFamilyCNFShift.rawLiteralAt_shiftPair4` (proof elided · prova elidida)

```lean
theorem rawLiteralAt_shiftPair4 (φ : FormulaCrua) (C : List (ℕ × Bool))
    (hC : C ∈ φ) (p : ℕ × Bool) (hp : p ∈ C)
    (M : ℕ) (hM : 0 < M) (hshift : nomesDaFita φ + 4 ≤ M) :
    rawLiteralAt M hM (shiftPair4 p) =
      renameLiteral (shiftFin4 hshift)
        (rawLiteralAt (nomesDaFita φ) (nomesDaFita_pos φ) p) := …
```

**theorem** `TGLExt.BootstrapFamilyCNFShift.rawClauseAt_shiftClause4` (proof elided · prova elidida)

```lean
theorem rawClauseAt_shiftClause4 (φ : FormulaCrua) (C : List (ℕ × Bool))
    (hC : C ∈ φ) (M : ℕ) (hM : 0 < M)
    (hshift : nomesDaFita φ + 4 ≤ M) :
    rawClauseAt M hM (shiftClause4 C) =
      renameClause (shiftFin4 hshift)
        (rawClauseAt (nomesDaFita φ) (nomesDaFita_pos φ) C) := …
```

**theorem** `TGLExt.BootstrapFamilyCNFShift.rawCNFAt_shiftRaw4` (proof elided · prova elidida)

```lean
theorem rawCNFAt_shiftRaw4 (φ : FormulaCrua) (M : ℕ) (hM : 0 < M)
    (hshift : nomesDaFita φ + 4 ≤ M) :
    rawCNFAt M hM (shiftRaw4 φ) =
      renameCNF (shiftFin4 hshift) (paraCNF φ) := …
```

**def** `TGLExt.BootstrapFamilyCNFShift.familyShift`

```lean
def familyShift (k : ℕ) :
    Fin (nomesDaFita (familyRaw k)) → Fin (nomesDaFita (familyRaw (k + 1))) :=
  shiftFin4 (family_dimension_shift_bound k)
```

**def** `TGLExt.BootstrapFamilyCNFShift.familyPrefixCNF`

```lean
def familyPrefixCNF (k : ℕ) : CNF (nomesDaFita (familyRaw (k + 1))) :=
  rawCNFAt (nomesDaFita (familyRaw (k + 1)))
    (nomesDaFita_pos (familyRaw (k + 1))) (gadget 0)
```

**theorem** `TGLExt.BootstrapFamilyCNFShift.rawCNFAt_family_succ_decomp` (proof elided · prova elidida)

```lean
theorem rawCNFAt_family_succ_decomp (k N : ℕ) (hN : 0 < N)
    (hshift : nomesDaFita (familyRaw k) + 4 ≤ N) :
    rawCNFAt N hN (familyRaw (k + 1)) =
      rawCNFAt N hN (gadget 0) ++
        renameCNF (shiftFin4 hshift) (paraCNF (familyRaw k)) := …
```

**theorem** `TGLExt.BootstrapFamilyCNFShift.paraCNF_family_succ_decomp` (proof elided · prova elidida)

> Exact CNF decomposition, including the type-changing four-coordinate embedding.

```lean
theorem paraCNF_family_succ_decomp (k : ℕ) :
    paraCNF (familyRaw (k + 1)) =
      familyPrefixCNF k ++ renameCNF (familyShift k) (paraCNF (familyRaw k)) := …
```

### `TGLExt.FamilyContextSeparation` · v416 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyContextSeparation.lean)

> Local structural lemmas for the family recurrence.
>
> This file proves only context separation.  It does not prove the recurrence,
> an asymptotic lower bound, a TM2 cost bound, or any complexity-class result.

**def** `TGLExt.BootstrapFamilyContext.literalEquation`

> The equation recorded by one literal.

```lean
def literalEquation {n : ℕ} (l : Literal n) : (Fin n → Bool) × ZMod 2 :=
  (mascaraDeLiteral l, valorDeLiteral l)
```

**def** `TGLExt.BootstrapFamilyContext.avoidsCoordinate`

> A spectrum avoids a coordinate when every equation has a zero coefficient there.

```lean
def avoidsCoordinate {n : ℕ} (S : Espectro2 n) (j : Fin n) : Prop :=
  ∀ e ∈ S, e.1 j = false
```

**theorem** `TGLExt.BootstrapFamilyContext.conteudoDe_none_of_avoids` (proof elided · prova elidida)

```lean
theorem conteudoDe_none_of_avoids {n : ℕ} (S : Espectro2 n) (j : Fin n)
    (h : avoidsCoordinate S j) :
    conteudoDe S j = none := …
```

**theorem** `TGLExt.BootstrapFamilyContext.literalEquation_avoids` (proof elided · prova elidida)

```lean
theorem literalEquation_avoids {n : ℕ} (l : Literal n) (j : Fin n)
    (h : j ≠ l.var) :
    (literalEquation l).1 j = false := …
```

**theorem** `TGLExt.BootstrapFamilyContext.avoidsCoordinate_cons_literal` (proof elided · prova elidida)

```lean
theorem avoidsCoordinate_cons_literal {n : ℕ} (l : Literal n) (S : Espectro2 n)
    (j : Fin n) (hl : j ≠ l.var) (hS : avoidsCoordinate S j) :
    avoidsCoordinate (literalEquation l :: S) j := …
```

**theorem** `TGLExt.BootstrapFamilyContext.conteudoDe_cons_literal_self` (proof elided · prova elidida)

> The first recorded equation fixes its own variable in `conteudoDe`.

```lean
theorem conteudoDe_cons_literal_self {n : ℕ} (l : Literal n) (S : Espectro2 n) :
    conteudoDe (literalEquation l :: S) l.var = some (valorDeLiteral l) := …
```

**theorem** `TGLExt.BootstrapFamilyContext.mesmoPonto_false_of_conteudo_ne` (proof elided · prova elidida)

```lean
theorem mesmoPonto_false_of_conteudo_ne {n : ℕ} (S₁ S₂ : Espectro2 n) (j : Fin n)
    (h : conteudoDe S₁ j ≠ conteudoDe S₂ j) :
    mesmoPonto S₁ S₂ = false := …
```

**theorem** `TGLExt.BootstrapFamilyContext.ac_bd_contexts_are_distinct` (proof elided · prova elidida)

> AC and BD contexts cannot be the same point when the suffix avoids `a`.

```lean
theorem ac_bd_contexts_are_distinct {n : ℕ}
    (a b c d : Literal n) (tailAC tailBD : Espectro2 n)
    (hab : a.var ≠ b.var) (had : a.var ≠ d.var)
    (hTail : avoidsCoordinate tailBD a.var) :
    mesmoPonto
        (literalEquation a :: literalEquation c :: tailAC)
        (literalEquation b :: literalEquation d :: tailBD) = false := …
```

**theorem** `TGLExt.BootstrapFamilyContext.mesmaLiteral_false_of_var_ne` (proof elided · prova elidida)

```lean
theorem mesmaLiteral_false_of_var_ne {n : ℕ} (l r : Literal n)
    (h : l.var ≠ r.var) :
    mesmaLiteral l r = false := …
```

**theorem** `TGLExt.BootstrapFamilyContext.prefix_literal_does_not_match_shifted` (proof elided · prova elidida)

```lean
theorem prefix_literal_does_not_match_shifted {n : ℕ} (pfx shifted : Literal n)
    (hprefix : pfx.var.val < 4) (hshifted : 4 ≤ shifted.var.val) :
    mesmaLiteral pfx shifted = false := …
```

### `TGLExt.FamilyCoreShortcut` · v416 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyCoreShortcut.lean)

> # Certified contradictory-core shortcut
>
> The detector reads binary clause descriptions and searches for four exact
> lists. It does not exclude any formula from the decision problem. A missed
> core falls back to the existing solver. The scan budget below charges four
> full clause-list scans per visited candidate; it is not a TM2 step bound and
> does not include the bit cost of natural-number/list equality.

**def** `TGLExt.FamilyCoreShortcut.coreCheck`

```lean
def coreCheck (φ : FormulaCrua) (u v : ℕ) : Bool :=
  φ.contains [(u, true), (v, true)] &&
  φ.contains [(u, true), (v, false)] &&
  φ.contains [(u, false), (v, true)] &&
  φ.contains [(u, false), (v, false)]
```

**def** `TGLExt.FamilyCoreShortcut.candidateCheck`

```lean
def candidateCheck (φ : FormulaCrua) : List (ℕ × Bool) → Bool
  | [a, b] => coreCheck φ a.1 b.1
  | _ => false
```

**def** `TGLExt.FamilyCoreShortcut.detectCore`

```lean
def detectCore (φ : FormulaCrua) : Bool := φ.any (candidateCheck φ)
```

**theorem** `TGLExt.FamilyCoreShortcut.coreCheck_sound` (proof elided · prova elidida)

```lean
theorem coreCheck_sound (φ : FormulaCrua) (u v : ℕ)
    (h : coreCheck φ u v = true) : ¬ SATcru φ := …
```

**theorem** `TGLExt.FamilyCoreShortcut.candidateCheck_sound` (proof elided · prova elidida)

```lean
theorem candidateCheck_sound (φ : FormulaCrua) (C : List (ℕ × Bool))
    (h : candidateCheck φ C = true) : ¬ SATcru φ := …
```

**theorem** `TGLExt.FamilyCoreShortcut.detectCore_sound` (proof elided · prova elidida)

```lean
theorem detectCore_sound (φ : FormulaCrua) (h : detectCore φ = true) :
    ¬ SATcru φ := …
```

**theorem** `TGLExt.FamilyCoreShortcut.detectCore_family` (proof elided · prova elidida)

```lean
theorem detectCore_family (k : ℕ) : detectCore (familyRaw k) = true := …
```

**def** `TGLExt.FamilyCoreShortcut.shortcut`

> An actual branch before the fallback, leaving all inputs admitted.

```lean
def shortcut (φ : FormulaCrua) : Bool :=
  if detectCore φ then false else solveIALD (nomesDaFita φ) (paraCNF φ)
```

**theorem** `TGLExt.FamilyCoreShortcut.shortcut_eq_solveIALD` (proof elided · prova elidida)

```lean
theorem shortcut_eq_solveIALD (φ : FormulaCrua) :
    shortcut φ = solveIALD (nomesDaFita φ) (paraCNF φ) := …
```

**theorem** `TGLExt.FamilyCoreShortcut.shortcut_correct` (proof elided · prova elidida)

```lean
theorem shortcut_correct (φ : FormulaCrua) : shortcut φ = true ↔ SATcru φ := …
```

**theorem** `TGLExt.FamilyCoreShortcut.shortcut_family` (proof elided · prova elidida)

```lean
theorem shortcut_family (k : ℕ) : shortcut (familyRaw k) = false := …
```

**def** `TGLExt.FamilyCoreShortcut.scanBudget`

> Conservative scan accounting with the detector's stopping condition.
> Each visited candidate is charged four complete membership scans, even when
> its shape or an earlier missing clause would stop sooner.

```lean
def scanBudget (φ : FormulaCrua) : FormulaCrua → ℕ
  | [] => 0
  | C :: Cs => if candidateCheck φ C then 4 else 4 + scanBudget φ Cs
```

**theorem** `TGLExt.FamilyCoreShortcut.scanBudget_le` (proof elided · prova elidida)

```lean
theorem scanBudget_le (φ Cs : FormulaCrua) : scanBudget φ Cs ≤ 4 * Cs.length := …
```

**theorem** `TGLExt.FamilyCoreShortcut.full_scan_budget` (proof elided · prova elidida)

```lean
theorem full_scan_budget (φ : FormulaCrua) : scanBudget φ φ ≤ 4 * φ.length := …
```

**theorem** `TGLExt.FamilyCoreShortcut.clause_comparison_budget` (proof elided · prova elidida)

> At most |φ| clause-equality attempts per charged full scan. This numerical
> budget still excludes the implementation cost of each equality attempt.

```lean
theorem clause_comparison_budget (φ : FormulaCrua) :
    scanBudget φ φ * φ.length ≤ 4 * φ.length ^ 2 := …
```

