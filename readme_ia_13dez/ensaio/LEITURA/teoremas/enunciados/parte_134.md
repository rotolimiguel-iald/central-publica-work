<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 134 of 138 · parte 134 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_133.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_135.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.BootstrapDescentShift` · v416 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapDescentShift.lean)

> Transport of `passoFiel` and its finite iteration through the monotone
> four-coordinate embedding, under explicit local hypotheses:
>
> * every prefix clause uses only coordinates below four;
> * the current point satisfies that prefix;
> * every prefix spectrum row uses only coordinates below four;
> * the current point serves that prefix spectrum.
>
> No global SAT hypothesis, field closure, book transition, recurrence, or cost
> bound is introduced here.

**def** `TGLExt.BootstrapDescentShift.lowClause`

```lean
def lowClause {m : ℕ} (C : Clausula m) : Prop :=
  ∀ l ∈ C, l.var.val < 4
```

**def** `TGLExt.BootstrapDescentShift.lowCNF`

```lean
def lowCNF {m : ℕ} (Ψ : CNF m) : Prop :=
  ∀ C ∈ Ψ, lowClause C
```

**def** `TGLExt.BootstrapDescentShift.prefixSatisfied`

```lean
def prefixSatisfied {m : ℕ} (Ψ : CNF m) (y : Fin m → Bool) : Prop :=
  ∀ C ∈ Ψ, satisfeita C y = true
```

**def** `TGLExt.BootstrapDescentShift.liftShadow`

```lean
def liftShadow {n m : ℕ} (h : n + 4 ≤ m) (s : List (Fin n)) : List (Fin m) :=
  s.map (shiftFin4 h)
```

**def** `TGLExt.BootstrapDescentShift.liftRead`

```lean
def liftRead {n m : ℕ} (h : n + 4 ≤ m)
    (leu : List (List (Fin n))) : List (List (Fin m)) :=
  leu.map (liftShadow h)
```

**theorem** `TGLExt.BootstrapDescentShift.liftShadow_injective` (proof elided · prova elidida)

```lean
theorem liftShadow_injective {n m : ℕ} (h : n + 4 ≤ m) :
    Function.Injective (liftShadow h) := …
```

**theorem** `TGLExt.BootstrapDescentShift.mem_liftRead_iff` (proof elided · prova elidida)

```lean
theorem mem_liftRead_iff {n m : ℕ} (h : n + 4 ≤ m)
    (s : List (Fin n)) (leu : List (List (Fin n))) :
    liftShadow h s ∈ liftRead h leu ↔ s ∈ leu := …
```

**theorem** `TGLExt.BootstrapDescentShift.sombraDe_renameClause` (proof elided · prova elidida)

```lean
theorem sombraDe_renameClause {n m : ℕ} (h : n + 4 ≤ m)
    (C : Clausula n) :
    sombraDe (renameClause (shiftFin4 h) C) = liftShadow h (sombraDe C) := …
```

**theorem** `TGLExt.BootstrapDescentShift.virar_shift_compatible` (proof elided · prova elidida)

```lean
theorem virar_shift_compatible {n m : ℕ} (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool) (i : Fin n)
    (hxy : ∀ j, y (shiftFin4 h j) = x j) :
    ∀ j, virar (shiftFin4 h i) y (shiftFin4 h j) = virar i x j := …
```

**theorem** `TGLExt.BootstrapDescentShift.literal_vale_virar_shift_of_low` (proof elided · prova elidida)

```lean
theorem literal_vale_virar_shift_of_low {n m : ℕ} (h : n + 4 ≤ m)
    (l : Literal m) (y : Fin m → Bool) (i : Fin n)
    (hl : l.var.val < 4) :
    l.vale (virar (shiftFin4 h i) y) = l.vale y := …
```

**theorem** `TGLExt.BootstrapDescentShift.satisfeita_virar_shift_of_low` (proof elided · prova elidida)

```lean
theorem satisfeita_virar_shift_of_low {n m : ℕ} (h : n + 4 ≤ m)
    (C : Clausula m) (y : Fin m → Bool) (i : Fin n) (hC : lowClause C) :
    satisfeita C (virar (shiftFin4 h i) y) = satisfeita C y := …
```

**theorem** `TGLExt.BootstrapDescentShift.prefixSatisfied_virar_shift` (proof elided · prova elidida)

```lean
theorem prefixSatisfied_virar_shift {n m : ℕ} (h : n + 4 ≤ m)
    (Ψ : CNF m) (y : Fin m → Bool) (i : Fin n)
    (hLow : lowCNF Ψ) (hSat : prefixSatisfied Ψ y) :
    prefixSatisfied Ψ (virar (shiftFin4 h i) y) := …
```

**theorem** `TGLExt.BootstrapDescentShift.primeiraSemPar_append_of_prefixSatisfied` (proof elided · prova elidida)

```lean
theorem primeiraSemPar_append_of_prefixSatisfied {m : ℕ}
    (Ψ φ : CNF m) (y : Fin m → Bool) (hSat : prefixSatisfied Ψ y) :
    primeiraSemPar (Ψ ++ φ) y = primeiraSemPar φ y := …
```

**theorem** `TGLExt.BootstrapDescentShift.primeiraSemPar_prefix_rename` (proof elided · prova elidida)

```lean
theorem primeiraSemPar_prefix_rename {n m : ℕ} (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (x : Fin n → Bool) (y : Fin m → Bool)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) (hSat : prefixSatisfied Ψ y) :
    primeiraSemPar (Ψ ++ renameCNF (shiftFin4 h) φ) y =
      (primeiraSemPar φ x).map (renameClause (shiftFin4 h)) := …
```

**theorem** `TGLExt.BootstrapDescentShift.paridade2_virar_of_mask_false` (proof elided · prova elidida)

```lean
theorem paridade2_virar_of_mask_false {m : ℕ}
    (y a : Fin m → Bool) (j : Fin m) (hj : a j = false) :
    paridade2 (virar j y) a = paridade2 y a := …
```

**theorem** `TGLExt.BootstrapDescentShift.serveEspectro2_virar_shift_low` (proof elided · prova elidida)

```lean
theorem serveEspectro2_virar_shift_low {n m : ℕ} (h : n + 4 ≤ m)
    (y : Fin m → Bool) (i : Fin n) (P : Espectro2 m) (hP : lowSpectrum P) :
    serveEspectro2 (virar (shiftFin4 h i) y) P = serveEspectro2 y P := …
```

**theorem** `TGLExt.BootstrapDescentShift.serve_flip_prefix_lift` (proof elided · prova elidida)

```lean
theorem serve_flip_prefix_lift {n m : ℕ} (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool) (i : Fin n)
    (S : Espectro2 n) (P : Espectro2 m)
    (hxy : ∀ j, y (shiftFin4 h j) = x j)
    (hP : lowSpectrum P) (hyP : serveEspectro2 y P = true) :
    serveEspectro2 (virar (shiftFin4 h i) y) (P ++ liftSpectrum h S) =
      serveEspectro2 (virar i x) S := …
```

**theorem** `TGLExt.BootstrapDescentShift.passoFiel_prefix_shift` (proof elided · prova elidida)

> One exact faithful step transports through the disjoint prefix/suffix split.

```lean
theorem passoFiel_prefix_shift {n m : ℕ} (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (leu : List (List (Fin n))) (x : Fin n → Bool) (y : Fin m → Bool)
    (hLowCNF : lowCNF Ψ) (hSat : prefixSatisfied Ψ y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    let small := …
```

**theorem** `TGLExt.BootstrapDescentShift.descerGenerico_prefix_shift` (proof elided · prova elidida)

> Iterating the faithful step for the same fuel preserves the exact read-log map
> and the assignment relation, while retaining both low-prefix invariants.

```lean
theorem descerGenerico_prefix_shift {n m : ℕ} (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (hLowCNF : lowCNF Ψ) (hLowP : lowSpectrum P) :
    ∀ (fuel : ℕ) (leu : List (List (Fin n)))
      (x : Fin n → Bool) (y : Fin m → Bool),
      prefixSatisfied Ψ y → serveEspectro2 y P = true →
      (∀ i, y (shiftFin4 h i) = x i) →
      let small := …
```

### `TGLExt.BootstrapDetectorBookExtra` · v416 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapDetectorBookExtra.lean)

> Additional book records may be ignored only when their concrete query is
> proved equal to the query against the lifted book. The stronger corollary
> derives that equality from record-by-record irrelevance. No global book or
> detector invariant is inferred.

**theorem** `TGLExt.BootstrapDetectorBookExtra.limpasNoveisDe_liftBook_append_of_query_eq` (proof elided · prova elidida)

```lean
theorem limpasNoveisDe_liftBook_append_of_query_eq (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (B : List (Espectro2 n × Literal n))
    (extra : List (Espectro2 m × Literal m))
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (C : Clausula n)
    (hquery : ∀ l ∈ limpasDe phi S C,
      tentadaNoPonto (liftBook h P B ++ extra) (P ++ liftSpectrum h S)
          (shiftLiteral4 h l) =
        tentadaNoPonto (liftBook h P B) (P ++ liftSpectrum h S)
          (shiftLiteral4 h l)) :
    limpasNoveisDe (G ++ renameCNF (shiftFin4 h) phi)
        (liftBook h P B ++ extra) (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      (limpasNoveisDe phi B S C).map (shiftLiteral4 h) := …
```

**theorem** `TGLExt.BootstrapDetectorBookExtra.limpasNoveisDe_liftBook_append_irrelevant` (proof elided · prova elidida)

```lean
theorem limpasNoveisDe_liftBook_append_irrelevant (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (B : List (Espectro2 n × Literal n))
    (extra : List (Espectro2 m × Literal m))
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (C : Clausula n)
    (hirrelevant : ∀ r ∈ extra, ∀ l ∈ limpasDe phi S C,
      (mesmoPonto r.1 (P ++ liftSpectrum h S) &&
        mesmaLiteral r.2 (shiftLiteral4 h l)) = false) :
    limpasNoveisDe (G ++ renameCNF (shiftFin4 h) phi)
        (liftBook h P B ++ extra) (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      (limpasNoveisDe phi B S C).map (shiftLiteral4 h) := …
```

### `TGLExt.BootstrapDetectorShift` · v416 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapDetectorShift.lean)

> Conditional transport of the concrete field detector and its clean-door lists.
> The low prefix is required to remain propagation-inert and non-condemning at
> every embedded state. Filtering and mapping orders are preserved exactly.
> This file does not claim detector completeness, SAT correctness, or a runtime
> bound.

**theorem** `TGLExt.BootstrapDetectorShift.clausulaCondenada_rename` (proof elided · prova elidida)

```lean
theorem clausulaCondenada_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula n) :
    clausulaCondenada (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      clausulaCondenada S C := …
```

**theorem** `TGLExt.BootstrapDetectorShift.campoCondena_rename` (proof elided · prova elidida)

```lean
theorem campoCondena_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (phi : CNF n) :
    campoCondena (renameCNF (shiftFin4 h) phi)
        (P ++ liftSpectrum h S) =
      campoCondena phi S := …
```

**theorem** `TGLExt.BootstrapDetectorShift.campoCondena_append` (proof elided · prova elidida)

```lean
theorem campoCondena_append {k : ℕ}
    (G phi : CNF k) (S : Espectro2 k) :
    campoCondena (G ++ phi) S =
      (campoCondena G S || campoCondena phi S) := …
```

**theorem** `TGLExt.BootstrapDetectorShift.campoCondena_prefix_rename` (proof elided · prova elidida)

```lean
theorem campoCondena_prefix_rename (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (hP : lowSpectrum P)
    (hGsafe : campoCondena G (P ++ liftSpectrum h S) = false) :
    campoCondena (G ++ renameCNF (shiftFin4 h) phi)
        (P ++ liftSpectrum h S) =
      campoCondena phi S := …
```

**theorem** `TGLExt.BootstrapDetectorShift.condenadaNoCampo_prefix_rename` (proof elided · prova elidida)

```lean
theorem condenadaNoCampo_prefix_rename (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (l : Literal n) :
    condenadaNoCampo (G ++ renameCNF (shiftFin4 h) phi)
        (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      condenadaNoCampo phi S l := …
```

**theorem** `TGLExt.BootstrapDetectorShift.limpasDe_prefix_rename` (proof elided · prova elidida)

```lean
theorem limpasDe_prefix_rename (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (C : Clausula n) :
    limpasDe (G ++ renameCNF (shiftFin4 h) phi)
        (P ++ liftSpectrum h S) (renameClause (shiftFin4 h) C) =
      (limpasDe phi S C).map (shiftLiteral4 h) := …
```

**theorem** `TGLExt.BootstrapDetectorShift.limpasNoveisDe_liftBook` (proof elided · prova elidida)

```lean
theorem limpasNoveisDe_liftBook (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (B : List (Espectro2 n × Literal n))
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (C : Clausula n) :
    limpasNoveisDe (G ++ renameCNF (shiftFin4 h) phi)
        (liftBook h P B) (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      (limpasNoveisDe phi B S C).map (shiftLiteral4 h) := …
```

### `TGLExt.BootstrapEnergyScan` · v416 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapEnergyScan.lean)

> Finite diagnostic only.  Printed traces are used to locate a small reachable
> counterexample to strict decrease of the local penalty/cost.  Absence from
> these samples would not establish monotonicity.

**def** `TGLExt.BootstrapReadStep.readCost`

```lean
def readCost {n : ℕ} (φ : CNF n) (c : Config n) : ℕ :=
  custoCNF φ (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2
```

**def** `TGLExt.BootstrapReadStep.costTrace`

```lean
def costTrace {n : ℕ} (φ : CNF n) : ℕ → Config n → List (ℕ × ℕ × ℕ)
  | 0, c => [(readCost φ c, c.pilha.length, c.livro.length)]
  | fuel + 1, c =>
      (readCost φ c, c.pilha.length, c.livro.length) ::
        match readStep φ c with
        | .inl next => costTrace φ fuel next
        | .inr _ => []
```

**def** `TGLExt.BootstrapReadStep.trapStateOne`

```lean
def trapStateOne : Config 4 :=
  match readRun phiTrap (initialConfig phiTrap) 1 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap
```

**def** `TGLExt.BootstrapReadStep.trapStateTwo`

```lean
def trapStateTwo : Config 4 :=
  match readRun phiTrap (initialConfig phiTrap) 2 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap
```

**theorem** `TGLExt.BootstrapReadStep.phiTrap_reachable_penalty_increases` (proof elided · prova elidida)

> Reachable counterexample to strict decrease of the local penalty: after a
>     dead child is popped, the visited cost rises from one to two.

```lean
theorem phiTrap_reachable_penalty_increases :
    readRun phiTrap (initialConfig phiTrap) 1 = .inl trapStateOne ∧
    readRun phiTrap (initialConfig phiTrap) 2 = .inl trapStateTwo ∧
    readStep phiTrap trapStateOne = .inl trapStateTwo ∧
    readCost phiTrap trapStateOne < readCost phiTrap trapStateTwo := …
```

**def** `TGLExt.BootstrapReadStep.trap2StateOne`

```lean
def trap2StateOne : Config 6 :=
  match readRun phiTrap2 (initialConfig phiTrap2) 1 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap2
```

**def** `TGLExt.BootstrapReadStep.trap2StateTwo`

```lean
def trap2StateTwo : Config 6 :=
  match readRun phiTrap2 (initialConfig phiTrap2) 2 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap2
```

**theorem** `TGLExt.BootstrapReadStep.phiTrap2_reachable_penalty_increases` (proof elided · prova elidida)

```lean
theorem phiTrap2_reachable_penalty_increases :
    readRun phiTrap2 (initialConfig phiTrap2) 1 = .inl trap2StateOne ∧
    readRun phiTrap2 (initialConfig phiTrap2) 2 = .inl trap2StateTwo ∧
    readStep phiTrap2 trap2StateOne = .inl trap2StateTwo ∧
    readCost phiTrap2 trap2StateOne < readCost phiTrap2 trap2StateTwo := …
```

**def** `TGLExt.BootstrapReadStep.trap3StateOne`

```lean
def trap3StateOne : Config 8 :=
  match readRun phiTrap3 (initialConfig phiTrap3) 1 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap3
```

**def** `TGLExt.BootstrapReadStep.trap3StateTwo`

```lean
def trap3StateTwo : Config 8 :=
  match readRun phiTrap3 (initialConfig phiTrap3) 2 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap3
```

**theorem** `TGLExt.BootstrapReadStep.phiTrap3_reachable_penalty_increases` (proof elided · prova elidida)

```lean
theorem phiTrap3_reachable_penalty_increases :
    readRun phiTrap3 (initialConfig phiTrap3) 1 = .inl trap3StateOne ∧
    readRun phiTrap3 (initialConfig phiTrap3) 2 = .inl trap3StateTwo ∧
    readStep phiTrap3 trap3StateOne = .inl trap3StateTwo ∧
    readCost phiTrap3 trap3StateOne < readCost phiTrap3 trap3StateTwo := …
```

### `TGLExt.BootstrapFieldShift` · v416 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapFieldShift.lean)

> Transport of concrete field propagation through the four-coordinate embedding,
> in the presence of a disjoint low-coordinate prefix spectrum.  The additional
> prefix CNF is required explicitly to be propagation-inert at every reachable
> embedded spectrum.  This is a conditional operational statement: it does not
> derive that premise from satisfiability, consistency, or a complexity bound.

**theorem** `TGLExt.BootstrapFieldShift.renameLiteral_shiftFin4` (proof elided · prova elidida)

```lean
@[simp] theorem renameLiteral_shiftFin4 (h : n + 4 ≤ m) (l : Literal n) :
    renameLiteral (shiftFin4 h) l = shiftLiteral4 h l := …
```

**theorem** `TGLExt.BootstrapFieldShift.any_literalImplicada_rename` (proof elided · prova elidida)

```lean
theorem any_literalImplicada_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula n) :
    (renameClause (shiftFin4 h) C).any
        (fun l => literalImplicada (P ++ liftSpectrum h S) l) =
      C.any (fun l => literalImplicada S l) := …
```

**theorem** `TGLExt.BootstrapFieldShift.filter_literalProibida_rename` (proof elided · prova elidida)

```lean
theorem filter_literalProibida_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula n) :
    (renameClause (shiftFin4 h) C).filter
        (fun l => !literalProibida (P ++ liftSpectrum h S) l) =
      (C.filter (fun l => !literalProibida S l)).map (shiftLiteral4 h) := …
```

**theorem** `TGLExt.BootstrapFieldShift.passoDePropagacao_shift` (proof elided · prova elidida)

```lean
theorem passoDePropagacao_shift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula n) :
    passoDePropagacao (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      Option.map (shiftLiteral4 h) (passoDePropagacao S C) := …
```

**theorem** `TGLExt.BootstrapFieldShift.passoDePropagacaoEm_rename` (proof elided · prova elidida)

```lean
theorem passoDePropagacaoEm_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (φ : CNF n) :
    passoDePropagacaoEm (P ++ liftSpectrum h S)
        (renameCNF (shiftFin4 h) φ) =
      Option.map (shiftLiteral4 h) (passoDePropagacaoEm S φ) := …
```

**theorem** `TGLExt.BootstrapFieldShift.passoDePropagacaoEm_append_of_none` (proof elided · prova elidida)

```lean
theorem passoDePropagacaoEm_append_of_none {k : ℕ}
    (Q : Espectro2 k) (G Cs : CNF k)
    (hG : passoDePropagacaoEm Q G = none) :
    passoDePropagacaoEm Q (G ++ Cs) = passoDePropagacaoEm Q Cs := …
```

**theorem** `TGLExt.BootstrapFieldShift.passoDePropagacaoEm_prefix_rename` (proof elided · prova elidida)

```lean
theorem passoDePropagacaoEm_prefix_rename (h : n + 4 ≤ m)
    (G : CNF m) (P : Espectro2 m) (S : Espectro2 n)
    (hP : lowSpectrum P)
    (hG : passoDePropagacaoEm (P ++ liftSpectrum h S) G = none)
    (φ : CNF n) :
    passoDePropagacaoEm (P ++ liftSpectrum h S)
        (G ++ renameCNF (shiftFin4 h) φ) =
      Option.map (shiftLiteral4 h) (passoDePropagacaoEm S φ) := …
```

**theorem** `TGLExt.BootstrapFieldShift.liftSpectrum_append` (proof elided · prova elidida)

```lean
@[simp] theorem liftSpectrum_append (h : n + 4 ≤ m)
    (S T : Espectro2 n) :
    liftSpectrum h (S ++ T) = liftSpectrum h S ++ liftSpectrum h T := …
```

**theorem** `TGLExt.BootstrapFieldShift.append_literalEquation_shift` (proof elided · prova elidida)

```lean
theorem append_literalEquation_shift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (l : Literal n) :
    (P ++ liftSpectrum h S) ++
        [(mascaraDeLiteral (shiftLiteral4 h l),
          valorDeLiteral (shiftLiteral4 h l))] =
      P ++ liftSpectrum h
        (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) := …
```

**theorem** `TGLExt.BootstrapFieldShift.fechoDoCampo_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem fechoDoCampo_lowPrefix_lift (h : n + 4 ≤ m)
    (G : CNF m) (φ : CNF n) (P : Espectro2 m)
    (hP : lowSpectrum P)
    (hG : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (fuel : ℕ) (S : Espectro2 n) :
    fechoDoCampo (G ++ renameCNF (shiftFin4 h) φ) fuel
        (P ++ liftSpectrum h S) =
      P ++ liftSpectrum h (fechoDoCampo φ fuel S) := …
```

**theorem** `TGLExt.BootstrapFieldShift.fechoDoCampo_ambient_budget` (proof elided · prova elidida)

> A larger ambient dimension may use its own `m + 2` fuel while the embedded
> field is normalized to the smaller stationary budget `n + 2`.

```lean
theorem fechoDoCampo_ambient_budget (h : n + 4 ≤ m)
    (G : CNF m) (φ : CNF n) (P : Espectro2 m)
    (hP : lowSpectrum P)
    (hG : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (S : Espectro2 n) :
    fechoDoCampo (G ++ renameCNF (shiftFin4 h) φ) (m + 2)
        (P ++ liftSpectrum h S) =
      P ++ liftSpectrum h (fechoDoCampo φ (n + 2) S) := …
```

### `TGLExt.BootstrapFieldStationarity` · v416 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapFieldStationarity.lean)

> The concrete field propagation stops after at most the remaining pivot rank.
> This counts propagation iterations, not the TM2 instructions implementing them.
> The proof reuses the existing new-pivot theorem and requires no solution.

**theorem** `TGLExt.BootstrapFieldStationarity.field_step_increases_rank` (proof elided · prova elidida)

```lean
theorem field_step_increases_rank (φ : CNF n) (S : Espectro2 n) (l : Literal n)
    (hs : passoDePropagacaoEm S φ = some l) :
    (oEscalonado (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])).length =
      (oEscalonado S).length + 1 := …
```

**theorem** `TGLExt.BootstrapFieldStationarity.fecho_of_stopped` (proof elided · prova elidida)

```lean
theorem fecho_of_stopped (φ : CNF n) (S : Espectro2 n)
    (hs : passoDePropagacaoEm S φ = none) (fuel : ℕ) :
    fechoDoCampo φ fuel S = S := …
```

**theorem** `TGLExt.BootstrapFieldStationarity.field_stopped_after_rank_budget` (proof elided · prova elidida)

```lean
theorem field_stopped_after_rank_budget (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n),
      n ≤ (oEscalonado S).length + fuel →
      passoDePropagacaoEm (fechoDoCampo φ fuel S) φ = none := …
```

**theorem** `TGLExt.BootstrapFieldStationarity.field_stopped_after_n` (proof elided · prova elidida)

```lean
theorem field_stopped_after_n (φ : CNF n) (S : Espectro2 n) :
    passoDePropagacaoEm (fechoDoCampo φ n S) φ = none := …
```

**theorem** `TGLExt.BootstrapFieldStationarity.fecho_add` (proof elided · prova elidida)

```lean
theorem fecho_add (φ : CNF n) (first extra : ℕ) (S : Espectro2 n) :
    fechoDoCampo φ (first + extra) S =
      fechoDoCampo φ extra (fechoDoCampo φ first S) := …
```

**theorem** `TGLExt.BootstrapFieldStationarity.fecho_after_n_stable` (proof elided · prova elidida)

> Extra fuel does not change the propagated spectrum after `n` iterations.

```lean
theorem fecho_after_n_stable (φ : CNF n) (S : Espectro2 n) (extra : ℕ) :
    fechoDoCampo φ (n + extra) S = fechoDoCampo φ n S := …
```

### `TGLExt.BootstrapInputPreparation` · v416 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapInputPreparation.lean)

> Actual initial input scan. The encoding has a trailing separator which is not
> one of nomesDaFita: it must not produce an extra point bit. Every symbol is
> copied and restored; only non-separators produce zero cells. The endpoint is
> the pre-closure workspace, not initialConfig after fechoDoCampo or a SAT answer.

**inductive** `TGLExt.BootstrapTM2Realization.InputStack`

```lean
inductive InputStack where
  | input | output | scratch | point
  deriving DecidableEq, Fintype
```

**inductive** `TGLExt.BootstrapTM2Realization.InputPhase`

```lean
inductive InputPhase where
  | scan | restore | ready
  deriving DecidableEq, Fintype
```

**def** `TGLExt.BootstrapTM2Realization.inputPreparation`

```lean
def inputPreparation : Turing.FinTM2 where …
```

**def** `TGLExt.BootstrapTM2Realization.inputStacks`

```lean
def inputStacks (input scratch : List Simbolo) (output : List Bool)
    (point : List CelulaB) : ∀ k : InputStack, List (inputPreparation.Γ k)
  | .input => input
  | .output => output
  | .scratch => scratch
  | .point => point
```

**def** `TGLExt.BootstrapTM2Realization.inputConfig`

```lean
def inputConfig (phase : Option InputPhase) (state : Option Simbolo)
    (input scratch : List Simbolo) (output : List Bool) (point : List CelulaB) :
    inputPreparation.Cfg := ⟨phase, state, inputStacks input scratch output point⟩
```

**def** `TGLExt.BootstrapTM2Realization.dataSymbols`

```lean
def dataSymbols (xs : List Simbolo) : ℕ :=
  xs.countP fun s => decide (s ≠ Simbolo.sep)
```

**def** `TGLExt.BootstrapTM2Realization.zeroCells`

```lean
def zeroCells (n : ℕ) : List CelulaB :=
  List.replicate n (CelulaB.dado Simbolo.zero)
```

**theorem** `TGLExt.BootstrapTM2Realization.dataSymbols_append` (proof elided · prova elidida)

```lean
theorem dataSymbols_append (xs ys : List Simbolo) :
    dataSymbols (xs ++ ys) = dataSymbols xs + dataSymbols ys := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_scan_cons` (proof elided · prova elidida)

```lean
theorem input_scan_cons (v : Option Simbolo) (s : Simbolo)
    (xs scratch : List Simbolo) (output : List Bool) (point : List CelulaB) :
    inputPreparation.step (inputConfig (some .scan) v (s :: xs) scratch output point) =
      some (inputConfig (some .scan) (some s) xs (s :: scratch) output
        (if s = Simbolo.sep then point else CelulaB.dado Simbolo.zero :: point)) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_scan_nil` (proof elided · prova elidida)

```lean
theorem input_scan_nil (v : Option Simbolo) (scratch : List Simbolo)
    (output : List Bool) (point : List CelulaB) :
    inputPreparation.step (inputConfig (some .scan) v [] scratch output point) =
      some (inputConfig (some .restore) none [] scratch output point) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_restore_cons` (proof elided · prova elidida)

```lean
theorem input_restore_cons (v : Option Simbolo) (s : Simbolo)
    (xs input : List Simbolo) (output : List Bool) (point : List CelulaB) :
    inputPreparation.step (inputConfig (some .restore) v input (s :: xs) output point) =
      some (inputConfig (some .restore) (some s) (s :: input) xs output point) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_restore_nil` (proof elided · prova elidida)

```lean
theorem input_restore_nil (v : Option Simbolo) (input : List Simbolo)
    (output : List Bool) (point : List CelulaB) :
    inputPreparation.step (inputConfig (some .restore) v input [] output point) =
      some (inputConfig (some .ready) none input [] output point) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_scan_run` (proof elided · prova elidida)

```lean
theorem input_scan_run (v : Option Simbolo) (scratch : List Simbolo)
    (output : List Bool) (point : List CelulaB) (xs : List Simbolo) :
    correr inputPreparation (inputConfig (some .scan) v xs scratch output point)
      (xs.length + 1) =
      some (inputConfig (some .restore) none [] (xs.reverse ++ scratch) output
        (zeroCells (dataSymbols xs) ++ point)) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_restore_run` (proof elided · prova elidida)

```lean
theorem input_restore_run (v : Option Simbolo) (input : List Simbolo)
    (output : List Bool) (point : List CelulaB) (xs : List Simbolo) :
    correr inputPreparation (inputConfig (some .restore) v input xs output point)
      (xs.length + 1) =
      some (inputConfig (some .ready) none (xs.reverse ++ input) [] output point) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_preparation_run` (proof elided · prova elidida)

```lean
theorem input_preparation_run (xs : List Simbolo) :
    correr inputPreparation (inputConfig (some .scan) none xs [] [] [])
      (2 * xs.length + 2) =
      some (inputConfig (some .ready) none xs [] [] (zeroCells (dataSymbols xs))) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_config_eq_init` (proof elided · prova elidida)

```lean
theorem input_config_eq_init (xs : List Simbolo) :
    inputConfig (some .scan) none xs [] [] [] = Turing.initList inputPreparation xs := …
```

**theorem** `TGLExt.BootstrapTM2Realization.dataSymbols_literal` (proof elided · prova elidida)

```lean
theorem dataSymbols_literal (p : ℕ × Bool) :
    dataSymbols (codificaLiteral p) = (codificaLiteral p).length := …
```

**theorem** `TGLExt.BootstrapTM2Realization.dataSymbols_clause` (proof elided · prova elidida)

```lean
theorem dataSymbols_clause (C : List (ℕ × Bool)) :
    dataSymbols (codificaClausula C) = (codificaClausula C).length := …
```

**theorem** `TGLExt.BootstrapTM2Realization.dataSymbols_formula` (proof elided · prova elidida)

```lean
theorem dataSymbols_formula (φ : FormulaCrua) :
    dataSymbols (codificaFormula φ) = nomesDaFita φ := …
```

**theorem** `TGLExt.BootstrapTM2Realization.dataSymbols_formula_input` (proof elided · prova elidida)

```lean
theorem dataSymbols_formula_input (φ : FormulaCrua) :
    dataSymbols (codificaSoFormula φ) = nomesDaFita φ := …
```

**theorem** `TGLExt.BootstrapTM2Realization.formula_input_length` (proof elided · prova elidida)

```lean
theorem formula_input_length (φ : FormulaCrua) :
    (codificaSoFormula φ).length = nomesDaFita φ + 1 := …
```

**theorem** `TGLExt.BootstrapTM2Realization.prepare_formula_from_init` (proof elided · prova elidida)

> Literal initList, unchanged formula, exactly N zero cells, counted scan and
>     restoration. Closure and the bootstrap loop remain to be implemented.

```lean
theorem prepare_formula_from_init (φ : FormulaCrua) :
    correr inputPreparation (Turing.initList inputPreparation (codificaSoFormula φ))
      (2 * (codificaSoFormula φ).length + 2) =
      some (inputConfig (some .ready) none (codificaSoFormula φ) [] []
        (zeroCells (nomesDaFita φ))) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.zeroCells_encodePoint` (proof elided · prova elidida)

```lean
theorem zeroCells_encodePoint (n : ℕ) :
    zeroCells n = celulas (encodePoint (fun _ : Fin n => false)) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.input_control_finite` (proof elided · prova elidida)

```lean
theorem input_control_finite :
    Fintype.card InputStack = 4 ∧ Fintype.card InputPhase = 3 ∧
      Fintype.card (Option Simbolo) = 9 := …
```

### `TGLExt.BootstrapLiteralShift` · v416 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapLiteralShift.lean)

> Transport of the literal equation and the three local literal predicates through
> the four-coordinate shift, in the presence of an arbitrary low-coordinate
> prefix spectrum.  No closure, descent, or recurrence is asserted here.

**theorem** `TGLExt.BootstrapLiteralShift.mascaraDeLiteral_shiftLiteral4` (proof elided · prova elidida)

```lean
theorem mascaraDeLiteral_shiftLiteral4 (h : n + 4 ≤ m) (l : Literal n) :
    mascaraDeLiteral (shiftLiteral4 h l) =
      liftMask h (mascaraDeLiteral l) := …
```

**theorem** `TGLExt.BootstrapLiteralShift.valorDeLiteral_shiftLiteral4` (proof elided · prova elidida)

```lean
@[simp] theorem valorDeLiteral_shiftLiteral4 (h : n + 4 ≤ m) (l : Literal n) :
    valorDeLiteral (shiftLiteral4 h l) = valorDeLiteral l := …
```

**theorem** `TGLExt.BootstrapLiteralShift.literalEquation_shiftLiteral4` (proof elided · prova elidida)

```lean
theorem literalEquation_shiftLiteral4 (h : n + 4 ≤ m) (l : Literal n) :
    literalEquation (shiftLiteral4 h l) =
      liftEquation h (literalEquation l) := …
```

**theorem** `TGLExt.BootstrapLiteralShift.reducaoLiteral_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem reducaoLiteral_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal n) :
    reducaoLiteral (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      liftEquation h (reducaoLiteral S l) := …
```

**theorem** `TGLExt.BootstrapLiteralShift.literalImplicada_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem literalImplicada_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal n) :
    literalImplicada (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      literalImplicada S l := …
```

**theorem** `TGLExt.BootstrapLiteralShift.literalProibida_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem literalProibida_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal n) :
    literalProibida (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      literalProibida S l := …
```

**theorem** `TGLExt.BootstrapLiteralShift.retornoUtil_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem retornoUtil_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal n) :
    retornoUtil (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      retornoUtil S l := …
```

### `TGLExt.BootstrapLowLiteralShift` · v416 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapLowLiteralShift.lean)

> Low-coordinate literals are unaffected by the four-place lifted block.  The
> result is operational: reduction, the two field predicates, return usefulness,
> and one propagation scan are transported exactly.  No satisfiability,
> recurrence, or total runtime claim is made.

**def** `TGLExt.BootstrapLowLiteralShift.lowClause`

```lean
def lowClause (C : Clausula m) : Prop :=
  ∀ l ∈ C, l.var.val < 4
```

**def** `TGLExt.BootstrapLowLiteralShift.lowCNF`

```lean
def lowCNF (G : CNF m) : Prop :=
  ∀ C ∈ G, lowClause C
```

**theorem** `TGLExt.BootstrapLowLiteralShift.mascaraDeLiteral_lowMask` (proof elided · prova elidida)

```lean
theorem mascaraDeLiteral_lowMask (l : Literal m) (hl : l.var.val < 4) :
    lowMask (mascaraDeLiteral l) := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.reduzirNova_low_against_lift` (proof elided · prova elidida)

> A low-supported equation never fires on a pivot created by the shifted
>     block, because every such pivot has coordinate at least four.

```lean
theorem reduzirNova_low_against_lift (h : n + 4 ≤ m)
    (a : Fin m → Bool) (v : ZMod 2) (S : Espectro2 n)
    (ha : lowMask a) :
    reduzirNova a v (liftSpectrum h S) = (a, v) := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.reducaoLiteral_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem reducaoLiteral_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal m) (hl : l.var.val < 4) :
    reducaoLiteral (P ++ liftSpectrum h S) l = reducaoLiteral P l := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.literalImplicada_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem literalImplicada_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal m) (hl : l.var.val < 4) :
    literalImplicada (P ++ liftSpectrum h S) l = literalImplicada P l := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.literalProibida_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem literalProibida_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal m) (hl : l.var.val < 4) :
    literalProibida (P ++ liftSpectrum h S) l = literalProibida P l := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.retornoUtil_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem retornoUtil_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal m) (hl : l.var.val < 4) :
    retornoUtil (P ++ liftSpectrum h S) l = retornoUtil P l := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.any_literalImplicada_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem any_literalImplicada_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula m) (hC : lowClause C) :
    C.any (fun l => literalImplicada (P ++ liftSpectrum h S) l) =
      C.any (fun l => literalImplicada P l) := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.filter_literalProibida_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem filter_literalProibida_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula m) (hC : lowClause C) :
    C.filter (fun l => !literalProibida (P ++ liftSpectrum h S) l) =
      C.filter (fun l => !literalProibida P l) := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.passoDePropagacao_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem passoDePropagacao_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula m) (hC : lowClause C) :
    passoDePropagacao (P ++ liftSpectrum h S) C = passoDePropagacao P C := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.passoDePropagacaoEm_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem passoDePropagacaoEm_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (G : CNF m) (hG : lowCNF G) :
    passoDePropagacaoEm (P ++ liftSpectrum h S) G =
      passoDePropagacaoEm P G := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.passoDePropagacaoEm_lowPrefix_lift_none` (proof elided · prova elidida)

```lean
theorem passoDePropagacaoEm_lowPrefix_lift_none (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (G : CNF m) (hG : lowCNF G)
    (hnone : passoDePropagacaoEm P G = none) :
    passoDePropagacaoEm (P ++ liftSpectrum h S) G = none := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.findPivot_lift_low_none` (proof elided · prova elidida)

```lean
theorem findPivot_lift_low_none (h : n + 4 ≤ m)
    (S : Espectro2 n) (j : Fin m) (hj : j.val < 4) :
    (liftSpectrum h S).find?
        (fun p => decide (bitPivo p.1 = some j)) = none := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.pontoConstruido_lift_low` (proof elided · prova elidida)

```lean
theorem pontoConstruido_lift_low (h : n + 4 ≤ m)
    (S : Espectro2 n) (P : Espectro2 m)
    (j : Fin m) (hj : j.val < 4) :
    pontoConstruido (liftSpectrum h S ++ P) j = pontoConstruido P j := …
```

**theorem** `TGLExt.BootstrapLowLiteralShift.ressurreicaoConstrutiva_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem ressurreicaoConstrutiva_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (j : Fin m) (hj : j.val < 4) :
    ressurreicaoConstrutiva (P ++ liftSpectrum h S) j =
      ressurreicaoConstrutiva P j := …
```

### `TGLExt.BootstrapLowPrefixShift` · v416 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapLowPrefixShift.lean)

> Factorization of the concrete GF(2) solver across two disjoint coordinate
> blocks: an arbitrary (possibly inconsistent, possibly containing zero rows)
> prefix supported below coordinate four, followed by a monotone four-place
> lift of a smaller spectrum.
>
> No consistency hypothesis is needed because the result is an identity of the
> implemented row operations.  This file does not transport `passoFiel`, field
> closure, the book, or the bootstrap transition.

**def** `TGLExt.BootstrapLowPrefixShift.lowMask`

> A mask supported entirely in coordinates `0,1,2,3`.

```lean
def lowMask {m : ℕ} (a : Fin m → Bool) : Prop :=
  ∀ j : Fin m, 4 ≤ j.val → a j = false
```

**def** `TGLExt.BootstrapLowPrefixShift.lowSpectrum`

> Every equation of the spectrum is supported below coordinate four.

```lean
def lowSpectrum {m : ℕ} (P : Espectro2 m) : Prop :=
  ∀ e ∈ P, lowMask e.1
```

**theorem** `TGLExt.BootstrapLowPrefixShift.lowMask_xor` (proof elided · prova elidida)

```lean
theorem lowMask_xor {m : ℕ} (a b : Fin m → Bool)
    (ha : lowMask a) (hb : lowMask b) :
    lowMask (xorPonto a b) := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.lowSpectrum_tail` (proof elided · prova elidida)

```lean
theorem lowSpectrum_tail {m : ℕ} (e : (Fin m → Bool) × ZMod 2)
    (P : Espectro2 m) (h : lowSpectrum (e :: P)) :
    lowSpectrum P := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.reduzirNova_preserves_low` (proof elided · prova elidida)

> Reduction preserves low support, with no consistency or echelon hypothesis.

```lean
theorem reduzirNova_preserves_low {m : ℕ} (a : Fin m → Bool) (v : ZMod 2)
    (P : Espectro2 m) (ha : lowMask a) (hP : lowSpectrum P) :
    lowMask (reduzirNova a v P).1 := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.inserirEscalonado_preserves_low` (proof elided · prova elidida)

```lean
theorem inserirEscalonado_preserves_low {m : ℕ}
    (e : (Fin m → Bool) × ZMod 2) (P : Espectro2 m)
    (he : lowMask e.1) (hP : lowSpectrum P) :
    lowSpectrum (inserirEscalonado e P) := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.oEscalonado_low` (proof elided · prova elidida)

```lean
theorem oEscalonado_low {m : ℕ} (P : Espectro2 m) (hP : lowSpectrum P) :
    lowSpectrum (oEscalonado P) := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.reduzirNova_lift_against_low` (proof elided · prova elidida)

> A lifted mask is unchanged by reduction against exclusively low pivots.

```lean
theorem reduzirNova_lift_against_low {n m : ℕ} (h : n + 4 ≤ m)
    (a : Fin n → Bool) (v : ZMod 2) (P : Espectro2 m)
    (hP : lowSpectrum P) :
    reduzirNova (liftMask h a) v P = (liftMask h a, v) := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.reduzirNova_append` (proof elided · prova elidida)

```lean
theorem reduzirNova_append {m : ℕ} (a : Fin m → Bool) (v : ZMod 2)
    (P Q : Espectro2 m) :
    reduzirNova a v (P ++ Q) =
      let r := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.reduzirNova_lift_with_low` (proof elided · prova elidida)

> Reduction factors through lifted pivots and then ignores all low pivots.

```lean
theorem reduzirNova_lift_with_low {n m : ℕ} (h : n + 4 ≤ m)
    (a : Fin n → Bool) (v : ZMod 2) (S : Espectro2 n) (P : Espectro2 m)
    (hP : lowSpectrum P) :
    reduzirNova (liftMask h a) v (liftSpectrum h S ++ P) =
      liftEquation h (reduzirNova a v S) := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.map_lift_pivot_update` (proof elided · prova elidida)

```lean
theorem map_lift_pivot_update {n m : ℕ} (h : n + 4 ≤ m)
    (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) (q : Fin n) :
    (liftSpectrum h S).map
        (fun p => if p.1 (shiftFin4 h q) = true then
          (xorPonto p.1 (liftMask h a), p.2 + v) else p) =
      liftSpectrum h
        (S.map (fun p => if p.1 q = true then
          (xorPonto p.1 a, p.2 + v) else p)) := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.map_low_pivot_update` (proof elided · prova elidida)

```lean
theorem map_low_pivot_update {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (hP : lowSpectrum P)
    (a : Fin n → Bool) (v : ZMod 2) (q : Fin n) :
    P.map (fun p => if p.1 (shiftFin4 h q) = true then
      (xorPonto p.1 (liftMask h a), p.2 + v) else p) = P := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.inserirEscalonado_lift_with_low` (proof elided · prova elidida)

> One lifted insertion factors over an arbitrary low prefix accumulator.

```lean
theorem inserirEscalonado_lift_with_low {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) (S : Espectro2 n) (P : Espectro2 m)
    (hP : lowSpectrum P) :
    inserirEscalonado (liftEquation h e) (liftSpectrum h S ++ P) =
      liftSpectrum h (inserirEscalonado e S) ++ P := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.oEscalonado_append` (proof elided · prova elidida)

```lean
theorem oEscalonado_append {m : ℕ} (P Q : Espectro2 m) :
    oEscalonado (P ++ Q) =
      List.foldl (fun ps e => inserirEscalonado e ps) (oEscalonado P) Q := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.oEscalonado_lowPrefix_lift` (proof elided · prova elidida)

> Exact block factorization.  Prefix inconsistency and zero equations are allowed.

```lean
theorem oEscalonado_lowPrefix_lift {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P) :
    oEscalonado (P ++ liftSpectrum h S) =
      liftSpectrum h (oEscalonado S) ++ oEscalonado P := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.findPivot_low_none` (proof elided · prova elidida)

```lean
theorem findPivot_low_none {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (hP : lowSpectrum P) (i : Fin n) :
    P.find? (fun p => decide (bitPivo p.1 = some (shiftFin4 h i))) = none := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.pontoConstruido_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem pontoConstruido_lowPrefix_lift {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P) (i : Fin n) :
    pontoConstruido (liftSpectrum h S ++ P) (shiftFin4 h i) =
      pontoConstruido S i := …
```

**theorem** `TGLExt.BootstrapLowPrefixShift.ressurreicaoConstrutiva_lowPrefix_lift` (proof elided · prova elidida)

> Resurrection in the shifted block is independent of every low prefix row.

```lean
theorem ressurreicaoConstrutiva_lowPrefix_lift {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P) (i : Fin n) :
    ressurreicaoConstrutiva (P ++ liftSpectrum h S) (shiftFin4 h i) =
      ressurreicaoConstrutiva S i := …
```

### `TGLExt.BootstrapNegativeIdentity` · v416 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapNegativeIdentity.lean)

> An effective distinction between a recorded attempt and a closed refutation.
> The test inspects the current spectrum and pending stack, not SAT. Its
> soundness is proved for records of the exact reachable bootstrap history.
> No bound on the number of closed records is assumed or concluded.

**def** `TGLExt.BootstrapReadStep.recordIsInside`

```lean
def recordIsInside {n : ℕ} (S : Espectro2 n) (p : Espectro2 n × Literal n) : Bool :=
  decide ((p.1 ++ [(mascaraDeLiteral p.2, valorDeLiteral p.2)]) <+: S)
```

**theorem** `TGLExt.BootstrapReadStep.recordIsInside_spec` (proof elided · prova elidida)

```lean
theorem recordIsInside_spec {n : ℕ} (S : Espectro2 n)
    (p : Espectro2 n × Literal n) :
    recordIsInside S p = true ↔ dentroDoPonto S p := …
```

**def** `TGLExt.BootstrapReadStep.recordIsClosed`

> A closed record is outside both the current branch and every pending one.

```lean
def recordIsClosed {n : ℕ} (c : Config n) (p : Espectro2 n × Literal n) : Bool :=
  !recordIsInside c.esp p && !(c.pilha.any (fun S => recordIsInside S p))
```

**theorem** `TGLExt.BootstrapReadStep.recordIsClosed_spec` (proof elided · prova elidida)

```lean
theorem recordIsClosed_spec {n : ℕ} (c : Config n)
    (p : Espectro2 n × Literal n) :
    recordIsClosed c p = true ↔
      ¬ dentroDoPonto c.esp p ∧ ∀ S ∈ c.pilha, ¬ dentroDoPonto S p := …
```

**theorem** `TGLExt.BootstrapReadStep.reachable_book_is_sound` (proof elided · prova elidida)

> The historical soundness condition holds on every reached state, including
> negative instances. The classical case split is proof-side, not a test in code.

```lean
theorem reachable_book_is_sound {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c) :
    livroSadio φ c.esp c.pilha c.livro := …
```

**theorem** `TGLExt.BootstrapReadStep.closed_record_refutes_branch` (proof elided · prova elidida)

> A completed entry certifies exclusion of its branch. An entry which is
> only attempted or pending cannot pass this test.

```lean
theorem closed_record_refutes_branch {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c)
    (p : Espectro2 n × Literal n) (hp : p ∈ c.livro)
    (hc : recordIsClosed c p = true) : mortoNoPonto φ p := …
```

**def** `TGLExt.BootstrapReadStep.closedRecords`

```lean
def closedRecords {n : ℕ} (c : Config n) : List (Espectro2 n × Literal n) :=
  c.livro.filter (recordIsClosed c)
```

**theorem** `TGLExt.BootstrapReadStep.closedRecords_are_refutations` (proof elided · prova elidida)

```lean
theorem closedRecords_are_refutations {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c) :
    ∀ p ∈ closedRecords c, mortoNoPonto φ p := …
```

### `TGLExt.BootstrapNegativeTime` · v416 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapNegativeTime.lean)

> Exact outer-transition accounting for a demonstrated negative answer.
> This is not a polynomial bound and does not identify an outer transition with
> one finite TM2 instruction. It exposes the reachable book length to be bounded.

**theorem** `TGLExt.BootstrapNegativeTime.readStep_false_stack_nil` (proof elided · prova elidida)

```lean
theorem readStep_false_stack_nil {n : ℕ} (φ : CNF n) (c : Config n)
    (h : readStep φ c = .inr false) : c.pilha = [] := …
```

**theorem** `TGLExt.BootstrapNegativeTime.firstSignalWithin_false_stack_zero` (proof elided · prova elidida)

```lean
theorem firstSignalWithin_false_stack_zero {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (c : Config n) (steps book stack : ℕ),
      firstSignalWithin φ fuel c = some (steps, false, book, stack) → stack = 0 := …
```

**theorem** `TGLExt.BootstrapNegativeTime.negative_signal_steps_eq` (proof elided · prova elidida)

> Exact cost in outer bootstrap transitions, including the terminal read.
> The size of the visited book has not been replaced by a polynomial hypothesis.

```lean
theorem negative_signal_steps_eq {n : ℕ} (φ : CNF n)
    (fuel steps book stack : ℕ)
    (h : firstSignalWithin φ fuel (initialConfig φ) =
      some (steps, false, book, stack)) :
    steps = 2 * book + 1 := …
```

### `TGLExt.BootstrapParityShift` · v416 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapParityShift.lean)

> Parity and spectrum satisfaction commute with the monotone four-coordinate
> zero extension.  The larger assignment is constrained only on the image of
> `shiftFin4`; no satisfiability hypothesis is used.

**def** `TGLExt.BootstrapParityShift.parityTerm`

```lean
private def parityTerm {k : ℕ} (x a : Fin k → Bool) (i : Fin k) : ZMod 2 :=
  if a i && x i then 1 else 0
```

**theorem** `TGLExt.BootstrapParityShift.liftMask_eq_false_of_not_mem_image` (proof elided · prova elidida)

```lean
theorem liftMask_eq_false_of_not_mem_image (h : n + 4 ≤ m)
    (a : Fin n → Bool) (j : Fin m)
    (hj : j ∉ Finset.image (shiftFin4 h) Finset.univ) :
    liftMask h a j = false := …
```

**theorem** `TGLExt.BootstrapParityShift.paridade2_liftMask` (proof elided · prova elidida)

```lean
theorem paridade2_liftMask (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool) (a : Fin n → Bool)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    paridade2 y (liftMask h a) = paridade2 x a := …
```

**theorem** `TGLExt.BootstrapParityShift.serveEq_liftEquation` (proof elided · prova elidida)

```lean
theorem serveEq_liftEquation (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (e : (Fin n → Bool) × ZMod 2)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    serveEq y (liftEquation h e) ↔ serveEq x e := …
```

**theorem** `TGLExt.BootstrapParityShift.serveEspectro2_liftSpectrum` (proof elided · prova elidida)

```lean
theorem serveEspectro2_liftSpectrum (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool) (S : Espectro2 n)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    serveEspectro2 y (liftSpectrum h S) = serveEspectro2 x S := …
```

### `TGLExt.BootstrapPenaltyBridge` · v416 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapPenaltyBridge.lean)

> O código operacional continua lendo `custoCNF`; a prova identifica essa leitura com a energia da penalidade
> no vetor de base correspondente ao ponto efetivamente visitado. Não constrói
> a matriz de dimensão 2^n nem atribui à leitura um custo TM2 não demonstrado.

**theorem** `TGLExt.BootstrapReadStep.penalty_read_on_basis` (proof elided · prova elidida)

> A representação esparsa do ponto tem energia exatamente igual ao custo inteiro lido.

```lean
theorem penalty_read_on_basis {n : ℕ} (φ : CNF n) (w : Fin n → Bool) :
    ⟪EuclideanSpace.single w (1 : ℂ),
      penalty (fun j : Fin φ.length => opDaInstancia (custoDaOcorrencia φ j))
        (EuclideanSpace.single w (1 : ℂ))⟫_ℂ = (custoCNF φ w : ℂ) := …
```

**theorem** `TGLExt.BootstrapReadStep.readStep_true_iff_penalty_zero` (proof elided · prova elidida)

> O teste efetivo do bootstrap é o teste de energia zero no ponto após a descida.

```lean
theorem readStep_true_iff_penalty_zero {n : ℕ} (φ : CNF n) (c : Config n) :
    let w := …
```

**theorem** `TGLExt.BootstrapReadStep.readStep_true_iff_in_name` (proof elided · prova elidida)

> O mesmo teste chega ao Nome pelos núcleos dos vínculos já tipados no kernel.

```lean
theorem readStep_true_iff_in_name {n : ℕ} (φ : CNF n) (c : Config n) :
    let w := …
```

### `TGLExt.BootstrapPivotShift` · v416 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapPivotShift.lean)

> The least active GF(2) coordinate commutes with the concrete four-coordinate shift.
> The lifted mask is zero outside the image of `shiftFin4`; this file does not yet
> transport equations, spectra, reduction, or row-echelon insertion.

**theorem** `TGLExt.BootstrapPivotShift.shiftFin4_injective` (proof elided · prova elidida)

```lean
theorem shiftFin4_injective (h : n + 4 ≤ m) :
    Function.Injective (shiftFin4 h) := …
```

**def** `TGLExt.BootstrapPivotShift.liftMask`

> A mask shifted by four coordinates and extended by zero away from that image.

```lean
def liftMask (h : n + 4 ≤ m) (a : Fin n → Bool) (j : Fin m) : Bool :=
  if hj : 4 ≤ j.val ∧ j.val < n + 4 then
    a ⟨j.val - 4, by omega⟩
  else
    false
```

**theorem** `TGLExt.BootstrapPivotShift.liftMask_shiftFin4` (proof elided · prova elidida)

```lean
@[simp] theorem liftMask_shiftFin4 (h : n + 4 ≤ m) (a : Fin n → Bool)
    (i : Fin n) :
    liftMask h a (shiftFin4 h i) = a i := …
```

**theorem** `TGLExt.BootstrapPivotShift.liftMask_outside` (proof elided · prova elidida)

```lean
theorem liftMask_outside (h : n + 4 ≤ m) (a : Fin n → Bool) (j : Fin m)
    (hj : j.val < 4 ∨ n + 4 ≤ j.val) :
    liftMask h a j = false := …
```

**theorem** `TGLExt.BootstrapPivotShift.liftMask_eq_true_iff` (proof elided · prova elidida)

```lean
theorem liftMask_eq_true_iff (h : n + 4 ≤ m) (a : Fin n → Bool) (j : Fin m) :
    liftMask h a j = true ↔
      ∃ i : Fin n, j = shiftFin4 h i ∧ a i = true := …
```

**theorem** `TGLExt.BootstrapPivotShift.liftMask_xor` (proof elided · prova elidida)

```lean
theorem liftMask_xor (h : n + 4 ≤ m) (a b : Fin n → Bool) :
    liftMask h (xorPonto a b) = xorPonto (liftMask h a) (liftMask h b) := …
```

**theorem** `TGLExt.BootstrapPivotShift.bitPivo_liftMask` (proof elided · prova elidida)

> `bitPivo` chooses the same least active bit after the monotone four-place shift.

```lean
theorem bitPivo_liftMask (h : n + 4 ≤ m) (a : Fin n → Bool) :
    bitPivo (liftMask h a) = Option.map (shiftFin4 h) (bitPivo a) := …
```

### `TGLExt.BootstrapPointRead` · v416 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapPointRead.lean)

> Reconstrução exata por inscrições para os espectros de literais consistentes.
> O resultado simplifica uma operação do bootstrap; não fornece a máquina nem sua cota.

**theorem** `TGLExt.BootstrapReadStep.reduce_preserves_absent` (proof elided · prova elidida)

```lean
theorem reduce_preserves_absent {n : ℕ} (j : Fin n) (ps : Espectro2 n)
    (a : Fin n → Bool) (v : ZMod 2)
    (hp : ∀ e ∈ ps, e.1 j = false) (ha : a j = false) :
    (reduzirNova a v ps).1 j = false := …
```

**theorem** `TGLExt.BootstrapReadStep.insert_preserves_absent` (proof elided · prova elidida)

```lean
theorem insert_preserves_absent {n : ℕ} (j : Fin n) (ps : Espectro2 n)
    (e : (Fin n → Bool) × ZMod 2)
    (hp : ∀ p ∈ ps, p.1 j = false) (he : e.1 j = false) :
    ∀ p ∈ inserirEscalonado e ps, p.1 j = false := …
```

**theorem** `TGLExt.BootstrapReadStep.echelon_preserves_absent` (proof elided · prova elidida)

```lean
theorem echelon_preserves_absent {n : ℕ} (j : Fin n) (S : Espectro2 n)
    (hs : ∀ e ∈ S, e.1 j = false) :
    ∀ e ∈ oEscalonado S, e.1 j = false := …
```

**theorem** `TGLExt.BootstrapReadStep.reconstruction_absent_bit` (proof elided · prova elidida)

```lean
theorem reconstruction_absent_bit {n : ℕ} (S : Espectro2 n) (j : Fin n)
    (h : conteudoDe S j = none) : ressurreicaoConstrutiva S j = false := …
```

**def** `TGLExt.BootstrapReadStep.pointFromInscription`

> O posto ausente lê falso; o posto inscrito lê o seu valor. Nenhuma escolha.

```lean
def pointFromInscription {n : ℕ} (S : Espectro2 n) (j : Fin n) : Bool :=
  match conteudoDe S j with
  | none => false
  | some v => decide (v = 1)
```

**theorem** `TGLExt.BootstrapReadStep.reconstruction_eq_inscription` (proof elided · prova elidida)

```lean
theorem reconstruction_eq_inscription {n : ℕ} (S : Espectro2 n)
    (hlit : soLiterais S)
    (hc : ∃ y : Fin n → Bool, serveEspectro2 y S = true) :
    ressurreicaoConstrutiva S = pointFromInscription S := …
```

### `TGLExt.BootstrapReachableDepth` · v416 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapReachableDepth.lean)

> Reachable-depth invariant of the bootstrap.
>
> The stack is a single live DFS path. Its depth is bounded by the rank of the
> current literal spectrum, hence by the number of variables. This does not
> bound the accumulated consulted book: completed sibling subtrees remain there.

**def** `TGLExt.BootstrapReadStep.rankedStack`

> The stack contains the previous ranks, newest first.

```lean
def rankedStack {n : ℕ} (baseRank : ℕ) : List (Espectro2 n) → Prop
  | [] => True
  | S :: rest => (oEscalonado S).length = baseRank + rest.length ∧
      rankedStack baseRank rest
```

**def** `TGLExt.BootstrapReadStep.depthShape`

> Rank of the current branch equals base rank plus live DFS depth.

```lean
def depthShape {n : ℕ} (baseRank : ℕ) (c : Config n) : Prop :=
  (oEscalonado c.esp).length = baseRank + c.pilha.length ∧
    rankedStack baseRank c.pilha
```

**theorem** `TGLExt.BootstrapReadStep.readStep_preserves_depthShape` (proof elided · prova elidida)

```lean
theorem readStep_preserves_depthShape {n : ℕ} (φ : CNF n) (baseRank : ℕ)
    (c next : Config n) (hs : depthShape baseRank c)
    (h : readStep φ c = .inl next) : depthShape baseRank next := …
```

**theorem** `TGLExt.BootstrapReadStep.readRun_preserves_depthShape` (proof elided · prova elidida)

```lean
theorem readRun_preserves_depthShape {n : ℕ} (φ : CNF n) (baseRank : ℕ)
    (c next : Config n) (k : ℕ) (hs : depthShape baseRank c)
    (h : readRun φ c k = .inl next) : depthShape baseRank next := …
```

**theorem** `TGLExt.BootstrapReadStep.reachable_stack_depth_le_n` (proof elided · prova elidida)

> Every reachable live stack has at most `n` frames.

```lean
theorem reachable_stack_depth_le_n {n : ℕ} (φ : CNF n) (next : Config n) (k : ℕ)
    (h : readRun φ (initialConfig φ) k = .inl next) : next.pilha.length ≤ n := …
```

### `TGLExt.BootstrapReachableSpectrumSize` · v416 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapReachableSpectrumSize.lean)

> Size of materialized spectra on reachable bootstrap states.  This is a space
> bound on the current branch and every live frame; it does not bound the number
> of historical entries accumulated in the consulted book.

**theorem** `TGLExt.BootstrapReadStep.fecho_rank_eq_length` (proof elided · prova elidida)

> Unit propagation from a reduced literal spectrum keeps list length equal
>     to row-echelon rank.

```lean
theorem fecho_rank_eq_length {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n),
      (oEscalonado S).length = S.length →
      (oEscalonado (fechoDoCampo φ fuel S)).length = (fechoDoCampo φ fuel S).length := …
```

**def** `TGLExt.BootstrapReadStep.reducedStack`

```lean
def reducedStack {n : ℕ} : List (Espectro2 n) → Prop
  | [] => True
  | S :: rest => (oEscalonado S).length = S.length ∧ reducedStack rest
```

**def** `TGLExt.BootstrapReadStep.reducedState`

```lean
def reducedState {n : ℕ} (c : Config n) : Prop :=
  (oEscalonado c.esp).length = c.esp.length ∧ reducedStack c.pilha
```

**theorem** `TGLExt.BootstrapReadStep.readStep_preserves_reducedState` (proof elided · prova elidida)

```lean
theorem readStep_preserves_reducedState {n : ℕ} (φ : CNF n) (c next : Config n)
    (hs : reducedState c) (h : readStep φ c = .inl next) : reducedState next := …
```

**theorem** `TGLExt.BootstrapReadStep.readRun_preserves_reducedState` (proof elided · prova elidida)

```lean
theorem readRun_preserves_reducedState {n : ℕ} (φ : CNF n) (c next : Config n) (k : ℕ)
    (hs : reducedState c) (h : readRun φ c k = .inl next) : reducedState next := …
```

**theorem** `TGLExt.BootstrapReadStep.reducedStack_mem` (proof elided · prova elidida)

```lean
theorem reducedStack_mem {n : ℕ} (stack : List (Espectro2 n)) (S : Espectro2 n)
    (hs : reducedStack stack) (hS : S ∈ stack) : (oEscalonado S).length = S.length := …
```

**theorem** `TGLExt.BootstrapReadStep.reachable_spectrum_length_le_n` (proof elided · prova elidida)

```lean
theorem reachable_spectrum_length_le_n {n : ℕ} (φ : CNF n) (next : Config n) (k : ℕ)
    (h : readRun φ (initialConfig φ) k = .inl next) : next.esp.length ≤ n := …
```

**theorem** `TGLExt.BootstrapReadStep.reachable_stack_frame_length_le_n` (proof elided · prova elidida)

```lean
theorem reachable_stack_frame_length_le_n {n : ℕ} (φ : CNF n) (next : Config n) (k : ℕ)
    (h : readRun φ (initialConfig φ) k = .inl next)
    (S : Espectro2 n) (hS : S ∈ next.pilha) : S.length ≤ n := …
```

### `TGLExt.BootstrapReadStep` · v416 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapReadStep.lean)

> A leitura e a transição são uma única operação. Refinamento semântico do bootstrap, sem realização nem cota na máquina de várias pilhas.

**abbrev** `TGLExt.BootstrapReadStep.ReadStep`

> Um resultado terminal ou o próximo estado. Os dados variáveis permanecem no estado.

```lean
abbrev ReadStep (n : ℕ) := Sum (Config n) Bool
```

**def** `TGLExt.BootstrapReadStep.readStep`

> A mesma descida é lida uma vez; o terminal guarda a resposta que `passoMaquina` apaga.

```lean
def readStep {n : ℕ} (φ : CNF n) (c : Config n) : ReadStep n :=
  let w := (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2
  if custoCNF φ w = 0 then .inr true
  else
    match primeiraSemPar φ w with
    | none => .inr false
    | some C =>
      match limpasNoveisDe φ c.livro c.esp C with
      | [] =>
        match c.pilha with
        | [] => .inr false
        | S₁ :: pilha₁ => .inl ⟨S₁, ressurreicaoConstrutiva S₁, pilha₁, c.livro⟩
      | novas =>
        match oMelhorDe φ c.esp novas with
        | some l => .inl ⟨c.esp ++ [(mascaraDeLiteral l, valorDeLiteral l)],
            ressurreicaoConstrutiva (c.esp ++ [(mascaraDeLiteral l, valorDeLiteral l)]),
            c.esp :: c.pilha, (c.esp, l) :: c.livro⟩
        | none => .inr false
```

**def** `TGLExt.BootstrapReadStep.eraseResult`

> Esquecer a resposta terminal recupera exatamente o passo já selado.

```lean
def eraseResult {n : ℕ} : ReadStep n → Option (Config n)
  | .inl c => some c
  | .inr _ => none
```

**theorem** `TGLExt.BootstrapReadStep.readStep_erases_to_bootstrap` (proof elided · prova elidida)

```lean
theorem readStep_erases_to_bootstrap {n : ℕ} (φ : CNF n) (c : Config n) :
    eraseResult (readStep φ c) = passoMaquina φ c := …
```

**theorem** `TGLExt.BootstrapReadStep.readStep_next_iff` (proof elided · prova elidida)

```lean
theorem readStep_next_iff {n : ℕ} (φ : CNF n) (c c' : Config n) :
    readStep φ c = .inl c' ↔ passoMaquina φ c = some c' := …
```

**theorem** `TGLExt.BootstrapReadStep.readStep_preserves_light` (proof elided · prova elidida)

```lean
theorem readStep_preserves_light {n : ℕ} (φ : CNF n) (c c' : Config n)
    (hI : EstadoDaLuzComLivro φ c) (h : readStep φ c = .inl c') :
    EstadoDaLuzComLivro φ c' := …
```

**theorem** `TGLExt.BootstrapReadStep.readStep_true_iff_zero` (proof elided · prova elidida)

```lean
theorem readStep_true_iff_zero {n : ℕ} (φ : CNF n) (c : Config n) :
    readStep φ c = .inr true ↔
      custoCNF φ (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2 = 0 := …
```

**theorem** `TGLExt.BootstrapReadStep.readStep_true_is_sound` (proof elided · prova elidida)

```lean
theorem readStep_true_is_sound {n : ℕ} (φ : CNF n) (c : Config n)
    (h : readStep φ c = .inr true) : SAT φ := …
```

**theorem** `TGLExt.BootstrapReadStep.readStep_false_excludes_light` (proof elided · prova elidida)

> O terminal negativo é impossível sob o invariante da luz; falta de combustível não é usada.

```lean
theorem readStep_false_excludes_light {n : ℕ} (φ : CNF n) (c : Config n)
    (hI : EstadoDaLuzComLivro φ c) (h : readStep φ c = .inr false) : False := …
```

**def** `TGLExt.BootstrapReadStep.initialConfig`

> A inscrição da fórmula permanece fora dos dados transitórios da busca.

```lean
def initialConfig {n : ℕ} (φ : CNF n) : Config n :=
  let S := fechoDoCampo φ (n + 2) []
  ⟨S, ressurreicaoConstrutiva S, [], []⟩
```

**def** `TGLExt.BootstrapReadStep.advanceRead`

> Estado terminal absorvente: o sinal lido não provoca outra avaliação do bootstrap.

```lean
def advanceRead {n : ℕ} (φ : CNF n) : ReadStep n → ReadStep n
  | .inl c => readStep φ c
  | .inr b => .inr b
```

**def** `TGLExt.BootstrapReadStep.readRun`

```lean
def readRun {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ) : ReadStep n :=
  (advanceRead φ)^[k] (.inl c)
```

**theorem** `TGLExt.BootstrapReadStep.readRun_zero` (proof elided · prova elidida)

```lean
theorem readRun_zero {n : ℕ} (φ : CNF n) (c : Config n) :
    readRun φ c 0 = .inl c := …
```

**theorem** `TGLExt.BootstrapReadStep.readRun_succ` (proof elided · prova elidida)

```lean
theorem readRun_succ {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ) :
    readRun φ c (k + 1) = advanceRead φ (readRun φ c k) := …
```

**theorem** `TGLExt.BootstrapReadStep.readRun_erases_to_original_run` (proof elided · prova elidida)

```lean
theorem readRun_erases_to_original_run {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ) :
    eraseResult (readRun φ c k) = aCorrida φ c k := …
```

**theorem** `TGLExt.BootstrapReadStep.terminal_signal_is_stable` (proof elided · prova elidida)

```lean
theorem terminal_signal_is_stable {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ) (b : Bool)
    (h : readRun φ c k = .inr b) (later : ℕ) :
    readRun φ c (k + later) = .inr b := …
```

**theorem** `TGLExt.BootstrapReadStep.readRun_invariant` (proof elided · prova elidida)

```lean
theorem readRun_invariant {n : ℕ} (φ : CNF n) (c : Config n)
    (hI : EstadoDaLuzComLivro φ c) (k : ℕ) :
    match readRun φ c k with
    | .inl next => EstadoDaLuzComLivro φ next
    | .inr b => b = true := …
```

**theorem** `TGLExt.BootstrapReadStep.readRun_true_is_sound` (proof elided · prova elidida)

```lean
theorem readRun_true_is_sound {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ)
    (h : readRun φ c k = .inr true) : SAT φ := …
```

**theorem** `TGLExt.BootstrapReadStep.first_signal_is_exact` (proof elided · prova elidida)

> Quando a leitura chega a um sinal, esse sinal decide SAT. Não afirma um prazo de chegada.

```lean
theorem first_signal_is_exact {n : ℕ} (φ : CNF n) (k : ℕ) (b : Bool)
    (h : readRun φ (initialConfig φ) k = .inr b) :
    b = true ↔ SAT φ := …
```

### `TGLExt.BootstrapReadStepOuterShift` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapReadStepOuterShift.lean)

> One-step transport with an outer stack and an extra, proved-irrelevant book.
> Unlike the pure lifting theorem, an inner negative terminal is interpreted
> correctly: with an outer frame present the large transition pops that frame;
> it does not emit a global negative signal.
>
> The theorem is still conditional and local.  It does not prove that the
> family reaches the state, that the extra book is irrelevant, or that a whole
> inner trace terminates.

**def** `TGLExt.BootstrapReadStepOuterShift.liftConfigOuterAt`

```lean
def liftConfigOuterAt (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (y : Fin m → Bool) (c : Config n) : Config m :=
  ⟨P ++ liftSpectrum h c.esp, y,
    liftStack h P c.pilha ++ outerStack,
    liftBook h P c.livro ++ outerBook⟩
```

**def** `TGLExt.BootstrapReadStepOuterShift.liftConfigOuter`

```lean
def liftConfigOuter (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (c : Config n) : Config m :=
  let Q := P ++ liftSpectrum h c.esp
  liftConfigOuterAt h P outerStack outerBook (ressurreicaoConstrutiva Q) c
```

**def** `TGLExt.BootstrapReadStepOuterShift.liftOuterReadResult`

> `false` is lifted as a pop when an outer frame remains.  The book at that
> pop is the book of the input state, since the exhausted-door branch does not
> write a record.

```lean
def liftOuterReadResult (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (input : Config n) : ReadStep n → ReadStep m
  | .inl next => .inl (liftConfigOuter h P outerStack outerBook next)
  | .inr true => .inr true
  | .inr false =>
      match outerStack with
      | [] => .inr false
      | Q :: rest => .inl ⟨Q, ressurreicaoConstrutiva Q, rest,
          liftBook h P input.livro ++ outerBook⟩
```

**theorem** `TGLExt.BootstrapReadStepOuterShift.readStep_prefix_shift_with_outer` (proof elided · prova elidida)

```lean
theorem readStep_prefix_shift_with_outer (h : n + 4 ≤ m)
    (G : CNF m) (φ : CNF n) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (c : Config n) (y : Fin m → Bool)
    (hLowCNF : lowCNF G) (hSat : prefixSatisfied G y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = c.ponto i)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (hGcost : ∀ T : Espectro2 n,
      custoCNF G (ressurreicaoConstrutiva (P ++ liftSpectrum h T)) = 0)
    (hOuterIrrelevant : ∀ (T : Espectro2 n) (C : Clausula n)
      (r : Espectro2 m × Literal m), r ∈ outerBook →
      ∀ l ∈ limpasDe φ T C,
        (mesmoPonto r.1 (P ++ liftSpectrum h T) &&
          mesmaLiteral r.2 (shiftLiteral4 h l)) = false) :
    readStep (G ++ renameCNF (shiftFin4 h) φ)
        (liftConfigOuterAt h P outerStack outerBook y c) =
      liftOuterReadResult h P outerStack outerBook c (readStep φ c) := …
```

### `TGLExt.BootstrapReadStepShift` · v416 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapReadStepShift.lean)

> Conditional transport of the complete semantic `readStep` through a disjoint
> four-coordinate prefix.  Every premise used by the transition remains
> explicit: prefix satisfaction, service of the prefix spectrum, inert field,
> non-condemning prefix, and zero prefix clause score at reconstructed points.
>
> This is a one-step simulation theorem.  It does not prove that a concrete
> family reaches the premises, that two branches are visited, a recurrence, or
> any machine-time bound.

**def** `TGLExt.BootstrapReadStepShift.liftStack`

```lean
def liftStack (h : n + 4 ≤ m) (P : Espectro2 m)
    (stack : List (Espectro2 n)) : List (Espectro2 m) :=
  stack.map (fun S => P ++ liftSpectrum h S)
```

**def** `TGLExt.BootstrapReadStepShift.liftConfigAt`

```lean
def liftConfigAt (h : n + 4 ≤ m) (P : Espectro2 m)
    (y : Fin m → Bool) (c : Config n) : Config m :=
  ⟨P ++ liftSpectrum h c.esp, y, liftStack h P c.pilha,
    liftBook h P c.livro⟩
```

**def** `TGLExt.BootstrapReadStepShift.liftConfig`

```lean
def liftConfig (h : n + 4 ≤ m) (P : Espectro2 m)
    (c : Config n) : Config m :=
  let Q := P ++ liftSpectrum h c.esp
  liftConfigAt h P (ressurreicaoConstrutiva Q) c
```

**def** `TGLExt.BootstrapReadStepShift.liftReadResult`

```lean
def liftReadResult (h : n + 4 ≤ m) (P : Espectro2 m) :
    ReadStep n → ReadStep m
  | .inl c => .inl (liftConfig h P c)
  | .inr b => .inr b
```

**theorem** `TGLExt.BootstrapReadStepShift.readStep_prefix_shift` (proof elided · prova elidida)

> One whole `readStep` commutes with the prefix embedding under the exact
> semantic premises used by the detector and return-score layers.

```lean
theorem readStep_prefix_shift (h : n + 4 ≤ m)
    (G : CNF m) (φ : CNF n) (P : Espectro2 m)
    (c : Config n) (y : Fin m → Bool)
    (hLowCNF : lowCNF G) (hSat : prefixSatisfied G y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = c.ponto i)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (hGcost : ∀ T : Espectro2 n,
      custoCNF G (ressurreicaoConstrutiva (P ++ liftSpectrum h T)) = 0) :
    readStep (G ++ renameCNF (shiftFin4 h) φ) (liftConfigAt h P y c) =
      liftReadResult h P (readStep φ c) := …
```

