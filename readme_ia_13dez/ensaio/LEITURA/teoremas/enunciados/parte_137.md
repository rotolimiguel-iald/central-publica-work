<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 137 of 138 · parte 137 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_136.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_138.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.FamilyDoorAdmissions` · v416 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyDoorAdmissions.lean)

> Exact clean-door lists of the low prefix. The suffix is assumed to be
> propagation-stationary and non-condemning at its empty spectrum. These local
> admission lemmas do not assert a complete execution or a time bound.

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.full_AC_field_stopped` (proof elided · prova elidida)

```lean
theorem full_AC_field_stopped (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) :
    passoDePropagacaoEm (prefixAC hm)
      (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) = none := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.full_BD_field_stopped` (proof elided · prova elidida)

```lean
theorem full_BD_field_stopped (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) :
    passoDePropagacaoEm (prefixBD hm)
      (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) = none := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.full_AC_safe` (proof elided · prova elidida)

```lean
theorem full_AC_safe (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hsafe : campoCondena φ [] = false) :
    campoCondena (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (prefixAC hm) = false := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.full_BD_safe` (proof elided · prova elidida)

```lean
theorem full_BD_safe (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hsafe : campoCondena φ [] = false) :
    campoCondena (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (prefixBD hm) = false := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.closure_A` (proof elided · prova elidida)

```lean
theorem closure_A (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) :
    fechoDoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (m + 2)
      (spectrumA hm) = prefixAC hm := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.closure_B` (proof elided · prova elidida)

```lean
theorem closure_B (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) :
    fechoDoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (m + 2)
      (spectrumB hm) = prefixBD hm := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.door_A_not_condemned` (proof elided · prova elidida)

```lean
theorem door_A_not_condemned (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    condenadaNoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) [] (doorA hm) = false := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.door_B_not_condemned` (proof elided · prova elidida)

```lean
theorem door_B_not_condemned (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    condenadaNoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) [] (doorB hm) = false := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.door_C_not_condemned` (proof elided · prova elidida)

```lean
theorem door_C_not_condemned (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    condenadaNoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (spectrumA hm) (doorC hm) = false := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.door_D_not_condemned` (proof elided · prova elidida)

```lean
theorem door_D_not_condemned (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    condenadaNoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (spectrumB hm) (doorD hm) = false := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.return_nil` (proof elided · prova elidida)

```lean
theorem return_nil (l : Literal m) : retornoUtil [] l = true := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.return_single_other` (proof elided · prova elidida)

```lean
theorem return_single_other (a b : Literal m) (hne : a.var ≠ b.var) :
    retornoUtil [literalEquation a] b = true := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.return_single_same_negative` (proof elided · prova elidida)

```lean
theorem return_single_same_negative (hm : 4 ≤ m) (i : Fin 4) :
    retornoUtil (singleSpectrum hm i) (lowLiteral hm i false) = false := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.clean_doors_zero` (proof elided · prova elidida)

```lean
theorem clean_doors_zero (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    limpasDe (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) []
      [doorA hm, doorB hm] = [doorA hm, doorB hm] := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.clean_doors_A` (proof elided · prova elidida)

```lean
theorem clean_doors_A (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    limpasDe (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (spectrumA hm)
      [lowLiteral hm 0 false, doorC hm] = [doorC hm] := …
```

**theorem** `TGLExt.BootstrapFamilyDoorAdmissions.clean_doors_B` (proof elided · prova elidida)

```lean
theorem clean_doors_B (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    limpasDe (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (spectrumB hm)
      [lowLiteral hm 1 false, doorD hm] = [doorD hm] := …
```

### `TGLExt.FamilyExactTrace` · v416 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyExactTrace.lean)

> The actual first negative signal of the exact bootstrap on the binary
> gadget family. This is an algorithm-specific trace theorem, not a lower
> bound for all SAT decision procedures or for the extensional AFronteira.

**theorem** `TGLExt.BootstrapFamilyExactTrace.family_initial_eq` (proof elided · prova elidida)

```lean
theorem family_initial_eq (k : ℕ) :
    initialConfig (paraCNF (familyRaw k)) = configAt [] [] [] := …
```

**theorem** `TGLExt.BootstrapFamilyExactTrace.family_live_trace` (proof elided · prova elidida)

```lean
theorem family_live_trace (k : ℕ) :
    ∃ B : List (Espectro2 (nomesDaFita (familyRaw k)) × Literal (nomesDaFita (familyRaw k))),
      readRun (paraCNF (familyRaw k)) (configAt [] [] []) (liveCount k) =
        .inl (configAt [] [] B) ∧
      readStep (paraCNF (familyRaw k)) (configAt [] [] B) = .inr false ∧
      2 * B.length = liveCount k := …
```

**theorem** `TGLExt.BootstrapFamilyExactTrace.family_first_signal` (proof elided · prova elidida)

```lean
theorem family_first_signal (k : ℕ) :
    readRun (paraCNF (familyRaw k)) (initialConfig (paraCNF (familyRaw k)))
        (liveCount k + 1) = .inr false ∧
      ∀ i ≤ liveCount k, ∃ c,
        readRun (paraCNF (familyRaw k)) (initialConfig (paraCNF (familyRaw k))) i =
          .inl c := …
```

### `TGLExt.FamilyInitialField` · v416 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyInitialField.lean)

> Every clause in the examined family is binary. Its initial field closure
> therefore records no equation. No transition recurrence or time bound follows
> from this fact alone.

**theorem** `TGLExt.BootstrapFamilyInitialField.bitPivo_literal` (proof elided · prova elidida)

```lean
theorem bitPivo_literal {n : ℕ} (l : Literal n) :
    bitPivo (mascaraDeLiteral l) = some l.var := …
```

**theorem** `TGLExt.BootstrapFamilyInitialField.literalImplicada_nil` (proof elided · prova elidida)

```lean
theorem literalImplicada_nil {n : ℕ} (l : Literal n) :
    literalImplicada [] l = false := …
```

**theorem** `TGLExt.BootstrapFamilyInitialField.literalProibida_nil` (proof elided · prova elidida)

```lean
theorem literalProibida_nil {n : ℕ} (l : Literal n) :
    literalProibida [] l = false := …
```

**theorem** `TGLExt.BootstrapFamilyInitialField.propagation_nil_binary` (proof elided · prova elidida)

```lean
theorem propagation_nil_binary {n : ℕ} (l r : Literal n) :
    passoDePropagacao [] [l, r] = none := …
```

**theorem** `TGLExt.BootstrapFamilyInitialField.propagation_nil_of_clause_length_two` (proof elided · prova elidida)

```lean
theorem propagation_nil_of_clause_length_two {n : ℕ} (C : Clausula n)
    (h : C.length = 2) : passoDePropagacao [] C = none := …
```

**theorem** `TGLExt.BootstrapFamilyInitialField.propagationEm_nil_binary` (proof elided · prova elidida)

```lean
theorem propagationEm_nil_binary {n : ℕ} (φ : CNF n)
    (h : ∀ C ∈ φ, C.length = 2) : passoDePropagacaoEm [] φ = none := …
```

**theorem** `TGLExt.BootstrapFamilyInitialField.familyRaw_binary` (proof elided · prova elidida)

```lean
theorem familyRaw_binary (k : ℕ) :
    ∀ C ∈ familyRaw k, C.length = 2 := …
```

**theorem** `TGLExt.BootstrapFamilyInitialField.familyCNF_binary` (proof elided · prova elidida)

```lean
theorem familyCNF_binary (k : ℕ) :
    ∀ C ∈ paraCNF (familyRaw k), C.length = 2 := …
```

**theorem** `TGLExt.BootstrapFamilyInitialField.family_initial_field` (proof elided · prova elidida)

```lean
theorem family_initial_field (k fuel : ℕ) :
    fechoDoCampo (paraCNF (familyRaw k)) fuel [] = [] := …
```

### `TGLExt.FamilyLength` · v416 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyLength.lean)

**def** `TGLExt.BootstrapFamilyProbe.encodedPayload`

```lean
def encodedPayload (φf : FormulaCrua) : ℕ :=
  (φf.flatten.map Prod.fst).sum + φf.flatten.length + φf.length
```

**theorem** `TGLExt.BootstrapFamilyProbe.encodedPayload_append` (proof elided · prova elidida)

```lean
theorem encodedPayload_append (a b : FormulaCrua) :
    encodedPayload (a ++ b) = encodedPayload a + encodedPayload b := …
```

**theorem** `TGLExt.BootstrapFamilyProbe.encodedPayload_gadget` (proof elided · prova elidida)

```lean
theorem encodedPayload_gadget (i : ℕ) :
    encodedPayload (gadget i) = 24 * i + 16 := …
```

**theorem** `TGLExt.BootstrapFamilyProbe.encodedPayload_core` (proof elided · prova elidida)

```lean
theorem encodedPayload_core (k : ℕ) :
    encodedPayload (condemnedCore k) = 32 * k + 16 := …
```

**theorem** `TGLExt.BootstrapFamilyProbe.encodedPayload_gadgets` (proof elided · prova elidida)

```lean
theorem encodedPayload_gadgets (k : ℕ) :
    encodedPayload ((List.range k).flatMap gadget) = 12 * k * k + 4 * k := …
```

**theorem** `TGLExt.BootstrapFamilyProbe.family_input_length` (proof elided · prova elidida)

> Exact encoded input length of the finite family; this is not a runtime lower bound.

```lean
theorem family_input_length (k : ℕ) :
    nomesDaFita (familyRaw k) = 12 * k * k + 36 * k + 17 := …
```

### `TGLExt.FamilyMergeIdentity` · v416 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyMergeIdentity.lean)

> Exact first elimination of the existing adversarial family, under the actual
> identity-aware merge. These finite equalities compare two implementations;
> they are not a TM2 running-time bound or an asymptotic claim about solveIALD.
> No complete solve is evaluated here.

**instance** `(instance)`

```lean
local instance {n : ℕ} : DecidableEq (Literal n) := fun a b => by
  cases a with | mk i s =>
    cases b with | mk j t =>
      exact decidable_of_iff (i = j ∧ s = t) (by simp)
```

**def** `TGLExt.FamilyMergeIdentity.inputZero`

```lean
def inputZero : CNF 17 := paraCNF (familyRaw 0)
```

**def** `TGLExt.FamilyMergeIdentity.inputOne`

```lean
def inputOne : CNF 65 := paraCNF (familyRaw 1)
```

**def** `TGLExt.FamilyMergeIdentity.zeroBranch`

```lean
def zeroBranch : CNF 16 := [[⟨0, false⟩], [⟨0, true⟩]]
```

**theorem** `TGLExt.FamilyMergeIdentity.zero_summary` (proof elided · prova elidida)

```lean
theorem zero_summary : summarize inputZero = (zeroBranch, zeroBranch) := …
```

**theorem** `TGLExt.FamilyMergeIdentity.zero_identity_selected` (proof elided · prova elidida)

```lean
theorem zero_identity_selected : eliminateIALD inputZero = zeroBranch := …
```

**theorem** `TGLExt.FamilyMergeIdentity.zero_first_size` (proof elided · prova elidida)

```lean
theorem zero_first_size : (eliminateIALD inputZero).length = 2 ∧
    (eliminate inputZero).length = 4 := …
```

**def** `TGLExt.FamilyMergeIdentity.oneCommon`

> All clauses shared by the two branches, in the exact order of summarize.

```lean
def oneCommon : CNF 64 :=
  [[⟨3,false⟩,⟨4,false⟩], [⟨3,false⟩,⟨4,true⟩],
   [⟨3,true⟩,⟨4,false⟩], [⟨3,true⟩,⟨4,true⟩],
   [⟨0,false⟩,⟨2,true⟩]]
```

**def** `TGLExt.FamilyMergeIdentity.oneFalseBranch`

```lean
def oneFalseBranch : CNF 64 := oneCommon ++ [[⟨0,true⟩]]
```

**def** `TGLExt.FamilyMergeIdentity.oneTrueBranch`

```lean
def oneTrueBranch : CNF 64 := oneCommon ++ [[⟨1,true⟩]]
```

**theorem** `TGLExt.FamilyMergeIdentity.one_summary` (proof elided · prova elidida)

```lean
theorem one_summary :
    summarize inputOne = (oneFalseBranch, oneTrueBranch) := …
```

**theorem** `TGLExt.FamilyMergeIdentity.one_branches_distinct` (proof elided · prova elidida)

```lean
theorem one_branches_distinct : oneFalseBranch ≠ oneTrueBranch := …
```

**theorem** `TGLExt.FamilyMergeIdentity.one_cartesian_selected` (proof elided · prova elidida)

```lean
theorem one_cartesian_selected :
    eliminateIALD inputOne = merge (oneFalseBranch, oneTrueBranch) := …
```

**theorem** `TGLExt.FamilyMergeIdentity.one_first_size` (proof elided · prova elidida)

```lean
theorem one_first_size : (summarize inputOne).1.length = 6 ∧
    (summarize inputOne).2.length = 6 ∧ (eliminateIALD inputOne).length = 36 := …
```

**theorem** `TGLExt.FamilyMergeIdentity.extend_preserves_last` (proof elided · prova elidida)

> Summarize can prepend a clause or skip it, never remove the old last clause.

```lean
theorem extend_preserves_last {n : ℕ} (b : Bool) (s : CNF n)
    (c : Clausula (n+1)) (last : Clausula n) (h : s.getLast? = some last) :
    (extendBranch b s c).getLast? = some last := …
```

**theorem** `TGLExt.FamilyMergeIdentity.summary_preserves_last` (proof elided · prova elidida)

```lean
theorem summary_preserves_last {n : ℕ} (f : CNF (n+1)) (s : Summary n)
    (left right : Clausula n) (hl : s.1.getLast? = some left)
    (hr : s.2.getLast? = some right) :
    (f.foldl update s).1.getLast? = some left ∧
      (f.foldl update s).2.getLast? = some right := …
```

**theorem** `TGLExt.FamilyMergeIdentity.distinct_last_prevents_identity` (proof elided · prova elidida)

```lean
theorem distinct_last_prevents_identity {n : ℕ} (f : CNF (n+1)) (s : Summary n)
    (left right : Clausula n) (hl : s.1.getLast? = some left)
    (hr : s.2.getLast? = some right) (hne : left ≠ right) :
    (f.foldl update s).1 ≠ (f.foldl update s).2 := …
```

**theorem** `TGLExt.FamilyMergeIdentity.gadget_prefix_prevents_identity` (proof elided · prova elidida)

> Every suffix after the first two gadget clauses keeps the distinct units.
> This is structural and applies without evaluating the suffix or the solver.

```lean
theorem gadget_prefix_prevents_identity {n : ℕ} (f : CNF (n+3)) :
    let p : CNF (n+3) := …
```

**theorem** `TGLExt.FamilyMergeIdentity.rawLiteralAt_low` (proof elided · prova elidida)

```lean
private theorem rawLiteralAt_low (n i : ℕ) (hi : i < n+3) (b : Bool) :
    rawLiteralAt (n+3) (by omega) (i,b) = ⟨⟨i,hi⟩,b⟩ := …
```

**theorem** `TGLExt.FamilyMergeIdentity.raw_family_summary_distinct` (proof elided · prova elidida)

> The exact existing raw family has the two distinguishing clauses first.

```lean
theorem raw_family_summary_distinct (k n : ℕ) :
    (summarize (rawCNFAt (n+3) (by omega) (familyRaw (k+1)))).1 ≠
      (summarize (rawCNFAt (n+3) (by omega) (familyRaw (k+1)))).2 := …
```

**theorem** `TGLExt.FamilyMergeIdentity.transport_paraCNF` (proof elided · prova elidida)

```lean
private theorem transport_paraCNF (f : FormulaCrua) (N : ℕ) (hN : 0 < N)
    (h : nomesDaFita f = N) :
    (h ▸ paraCNF f) = rawCNFAt N hN f := …
```

**theorem** `TGLExt.FamilyMergeIdentity.family_summary_distinct_at` (proof elided · prova elidida)

> Same statement for paraCNF itself, with its dimension transported explicitly.

```lean
theorem family_summary_distinct_at (k n : ℕ)
    (h : nomesDaFita (familyRaw (k+1)) = n+3) :
    (summarize (h ▸ paraCNF (familyRaw (k+1)))).1 ≠
      (summarize (h ▸ paraCNF (familyRaw (k+1)))).2 := …
```

**theorem** `TGLExt.FamilyMergeIdentity.family_dimension_three` (proof elided · prova elidida)

```lean
theorem family_dimension_three (k : ℕ) :
    nomesDaFita (familyRaw (k+1)) = (nomesDaFita (familyRaw (k+1)) - 3) + 3 := …
```

**theorem** `TGLExt.FamilyMergeIdentity.family_first_guard_distinct` (proof elided · prova elidida)

> Universal corollary on the original paraCNF family, with no hypothesis on k.
> The transport only exposes a successor dimension required by summarize.

```lean
theorem family_first_guard_distinct (k : ℕ) :
    (summarize ((family_dimension_three k) ▸ paraCNF (familyRaw (k+1)))).1 ≠
      (summarize ((family_dimension_three k) ▸ paraCNF (familyRaw (k+1)))).2 := …
```

### `TGLExt.FamilyNegativeVerdict` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyNegativeVerdict.lean)

> The whole test family has a demonstrated negative verdict for every index.
> This does not determine how many transitions the bootstrap visits.

**theorem** `TGLExt.BootstrapFamilyNegativeVerdict.condemnedCore_not_sat` (proof elided · prova elidida)

```lean
theorem condemnedCore_not_sat (k : ℕ) : ¬ SATcru (condemnedCore k) := …
```

**theorem** `TGLExt.BootstrapFamilyNegativeVerdict.familyRaw_not_sat` (proof elided · prova elidida)

```lean
theorem familyRaw_not_sat (k : ℕ) : ¬ SATcru (familyRaw k) := …
```

**theorem** `TGLExt.BootstrapFamilyNegativeVerdict.familyCNF_not_sat` (proof elided · prova elidida)

```lean
theorem familyCNF_not_sat (k : ℕ) : ¬ SAT (paraCNF (familyRaw k)) := …
```

**theorem** `TGLExt.BootstrapFamilyNegativeVerdict.family_bootstrap_negative` (proof elided · prova elidida)

```lean
theorem family_bootstrap_negative (k : ℕ) :
    executeBootstrap (paraCNF (familyRaw k)) = false := …
```

### `TGLExt.FamilyPrefixBook` · v416 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixBook.lean)

> Exact book queries for the two disjoint prefix contexts, including
> arbitrary records for low-coordinate doors. Reachability is not assumed.

**def** `TGLExt.BootstrapFamilyPrefixBook.lowBook`

```lean
def lowBook (B : List (Espectro2 m × Literal m)) : Prop :=
  ∀ r ∈ B, r.2.var.val < 4
```

**theorem** `TGLExt.BootstrapFamilyPrefixBook.lowBook_query_shift_false` (proof elided · prova elidida)

```lean
theorem lowBook_query_shift_false (h : n + 4 ≤ m)
    (B : List (Espectro2 m × Literal m)) (hB : lowBook B)
    (S : Espectro2 m) (l : Literal n) :
    tentadaNoPonto B S (shiftLiteral4 h l) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBook.ac_book_invisible_in_bd` (proof elided · prova elidida)

```lean
theorem ac_book_invisible_in_bd (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (oldBook : List (Espectro2 n × Literal n)) (S : Espectro2 n) (l : Literal n) :
    tentadaNoPonto (liftBook h (prefixAC hm) oldBook)
      (prefixBD hm ++ liftSpectrum h S) (shiftLiteral4 h l) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBook.ac_query_ignores_low_book` (proof elided · prova elidida)

```lean
theorem ac_query_ignores_low_book (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n))
    (low : List (Espectro2 m × Literal m)) (hLow : lowBook low)
    (S : Espectro2 n) (l : Literal n) :
    tentadaNoPonto (liftBook h (prefixAC hm) B ++ low)
      (prefixAC hm ++ liftSpectrum h S) (shiftLiteral4 h l) =
        tentadaNoPonto B S l := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBook.bd_query_ignores_ac_and_low_books` (proof elided · prova elidida)

```lean
theorem bd_query_ignores_ac_and_low_books (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (oldBook newBook : List (Espectro2 n × Literal n))
    (lowBefore lowAfter : List (Espectro2 m × Literal m))
    (hBefore : lowBook lowBefore) (hAfter : lowBook lowAfter)
    (S : Espectro2 n) (l : Literal n) :
    tentadaNoPonto
      (liftBook h (prefixBD hm) newBook ++ lowAfter ++
        liftBook h (prefixAC hm) oldBook ++ lowBefore)
      (prefixBD hm ++ liftSpectrum h S) (shiftLiteral4 h l) =
        tentadaNoPonto newBook S l := …
```

### `TGLExt.FamilyPrefixBookStates` · v416 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixBookStates.lean)

> The concrete low-door entries and book queries used when returning
> from the two suffix visits. These identities alone do not assert reachability.

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.same_point_self` (proof elided · prova elidida)

```lean
@[simp] theorem same_point_self (S : Espectro2 m) : mesmoPonto S S = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.same_low_literal` (proof elided · prova elidida)

```lean
@[simp] theorem same_low_literal (hm : 4 ≤ m) (i j : Fin 4) (p q : Bool) :
    mesmaLiteral (lowLiteral hm i p) (lowLiteral hm j q) =
      (decide (i = j) && (p == q)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.lifted_book_query_low_false` (proof elided · prova elidida)

```lean
theorem lifted_book_query_low_false (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (P : Espectro2 m) (B : List (Espectro2 n × Literal n))
    (S : Espectro2 m) (i : Fin 4) (p : Bool) :
    tentadaNoPonto (liftBook h P B) S (lowLiteral hm i p) = false := …
```

**def** `TGLExt.BootstrapFamilyPrefixBookStates.firstLowBook`

```lean
def firstLowBook (hm : 4 ≤ m) : List (Espectro2 m × Literal m) :=
  [(singleSpectrum hm 0, lowLiteral hm 2 true), ([], lowLiteral hm 0 true)]
```

**def** `TGLExt.BootstrapFamilyPrefixBookStates.secondLowBook`

```lean
def secondLowBook (hm : 4 ≤ m) : List (Espectro2 m × Literal m) :=
  [(singleSpectrum hm 1, lowLiteral hm 3 true), ([], lowLiteral hm 1 true)]
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.firstLowBook_low` (proof elided · prova elidida)

```lean
theorem firstLowBook_low (hm : 4 ≤ m) : lowBook (firstLowBook hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.secondLowBook_low` (proof elided · prova elidida)

```lean
theorem secondLowBook_low (hm : 4 ≤ m) : lowBook (secondLowBook hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.first_book_marks_a` (proof elided · prova elidida)

```lean
theorem first_book_marks_a (hm : 4 ≤ m) :
    tentadaNoPonto (firstLowBook hm) [] (lowLiteral hm 0 true) = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.first_book_marks_c` (proof elided · prova elidida)

```lean
theorem first_book_marks_c (hm : 4 ≤ m) :
    tentadaNoPonto (firstLowBook hm) (singleSpectrum hm 0) (lowLiteral hm 2 true) = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.first_book_does_not_mark_b` (proof elided · prova elidida)

```lean
theorem first_book_does_not_mark_b (hm : 4 ≤ m) (S : Espectro2 m) :
    tentadaNoPonto (firstLowBook hm) S (lowLiteral hm 1 true) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.first_book_does_not_mark_d` (proof elided · prova elidida)

```lean
theorem first_book_does_not_mark_d (hm : 4 ≤ m) (S : Espectro2 m) :
    tentadaNoPonto (firstLowBook hm) S (lowLiteral hm 3 true) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.second_book_marks_b` (proof elided · prova elidida)

```lean
theorem second_book_marks_b (hm : 4 ≤ m) :
    tentadaNoPonto (secondLowBook hm) [] (lowLiteral hm 1 true) = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.second_book_marks_d` (proof elided · prova elidida)

```lean
theorem second_book_marks_d (hm : 4 ≤ m) :
    tentadaNoPonto (secondLowBook hm) (singleSpectrum hm 1) (lowLiteral hm 3 true) = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.after_ac_query_low` (proof elided · prova elidida)

```lean
theorem after_ac_query_low (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n)) (S : Espectro2 m) (i : Fin 4) (p : Bool) :
    tentadaNoPonto (liftBook h (prefixAC hm) B ++ firstLowBook hm) S (lowLiteral hm i p) =
      tentadaNoPonto (firstLowBook hm) S (lowLiteral hm i p) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixBookStates.after_bd_query_low` (proof elided · prova elidida)

```lean
theorem after_bd_query_low (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B C : List (Espectro2 n × Literal n)) (S : Espectro2 m) (i : Fin 4) (p : Bool) :
    tentadaNoPonto
      (liftBook h (prefixBD hm) C ++ secondLowBook hm ++
        liftBook h (prefixAC hm) B ++ firstLowBook hm) S (lowLiteral hm i p) =
      (tentadaNoPonto (secondLowBook hm) S (lowLiteral hm i p) ||
        tentadaNoPonto (firstLowBook hm) S (lowLiteral hm i p)) := …
```

### `TGLExt.FamilyPrefixCNFBridge` · v416 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixCNFBridge.lean)

> The raw first gadget in the exact family decomposition is definitionally
> connected here to the concrete four-coordinate prefix CNF.  The bridge proves
> equality of the complete typed CNFs, not merely equality of names.  It also
> records that the two concrete prefix spectra remain distinct after arbitrary
> shifted suffixes.  No reachability or recurrence is asserted.

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.family_prefix_dimension` (proof elided · prova elidida)

> The actual successor-family dimension has room for the four low prefix
> coordinates.

```lean
theorem family_prefix_dimension (k : ℕ) :
    4 ≤ nomesDaFita (familyRaw (k + 1)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.comoNome_family_prefix_eq_lowIndex` (proof elided · prova elidida)

```lean
theorem comoNome_family_prefix_eq_lowIndex (k : ℕ) (i : Fin 4) :
    comoNome (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) i.val =
      lowIndex (family_prefix_dimension k) i := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.rawLiteralAt_family_prefix_eq_lowLiteral` (proof elided · prova elidida)

```lean
theorem rawLiteralAt_family_prefix_eq_lowLiteral (k : ℕ)
    (i : Fin 4) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (i.val, positive) =
      lowLiteral (family_prefix_dimension k) i positive := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.rawLiteralAt_family_prefix_zero` (proof elided · prova elidida)

```lean
@[simp] theorem rawLiteralAt_family_prefix_zero (k : ℕ) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (0, positive) =
      lowLiteral (family_prefix_dimension k) 0 positive := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.rawLiteralAt_family_prefix_one` (proof elided · prova elidida)

```lean
@[simp] theorem rawLiteralAt_family_prefix_one (k : ℕ) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (1, positive) =
      lowLiteral (family_prefix_dimension k) 1 positive := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.rawLiteralAt_family_prefix_two` (proof elided · prova elidida)

```lean
@[simp] theorem rawLiteralAt_family_prefix_two (k : ℕ) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (2, positive) =
      lowLiteral (family_prefix_dimension k) 2 positive := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.rawLiteralAt_family_prefix_three` (proof elided · prova elidida)

```lean
@[simp] theorem rawLiteralAt_family_prefix_three (k : ℕ) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (3, positive) =
      lowLiteral (family_prefix_dimension k) 3 positive := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.familyPrefixCNF_eq_prefixCNF` (proof elided · prova elidida)

> The exact first block produced by `familyRaw_succ_shift` is the concrete
> three-clause prefix used by the branch invariants.

```lean
theorem familyPrefixCNF_eq_prefixCNF (k : ℕ) :
    familyPrefixCNF k = prefixCNF (family_prefix_dimension k) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.liftedSuffix_avoids_lowIndex_zero` (proof elided · prova elidida)

```lean
theorem liftedSuffix_avoids_lowIndex_zero {n m : ℕ} (h : n + 4 ≤ m)
    (hm : 4 ≤ m) (S : Espectro2 n) :
    avoidsCoordinate (liftSpectrum h S) (lowIndex hm 0) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixCNFBridge.prefixAC_prefixBD_lift_distinct` (proof elided · prova elidida)

> The AC and BD contexts remain different points after arbitrary shifted
> suffixes; the witness is the low coordinate zero.

```lean
theorem prefixAC_prefixBD_lift_distinct {n m : ℕ} (h : n + 4 ≤ m)
    (hm : 4 ≤ m) (S T : Espectro2 n) :
    mesmoPonto (prefixAC hm ++ liftSpectrum h S)
        (prefixBD hm ++ liftSpectrum h T) = false := …
```

### `TGLExt.FamilyPrefixControl` · v416 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixControl.lean)

> Seven concrete prefix control moves around two embedded suffix runs.
> The suffix's empty field must be stopped and non-condemning. No suffix
> running-time hypothesis is introduced by these local equations.

**def** `TGLExt.BootstrapFamilyPrefixControl.afterAC`

```lean
def afterAC (h : n + 4 ≤ m) (hm : 4 ≤ m) (B : List (Espectro2 n × Literal n)) :=
  liftBook h (prefixAC hm) B ++ firstLowBook hm
```

**def** `TGLExt.BootstrapFamilyPrefixControl.afterBD`

```lean
def afterBD (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B C : List (Espectro2 n × Literal n)) :=
  liftBook h (prefixBD hm) C ++ (secondLowBook hm ++ afterAC h hm B)
```

**theorem** `TGLExt.BootstrapFamilyPrefixControl.enter_a` (proof elided · prova elidida)

```lean
theorem enter_a :
    readStep G (configAt [] [] []) =
      .inl (configAt (singleSpectrum hm 0) [[]] [([], lowLiteral hm 0 true)]) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixControl.enter_c` (proof elided · prova elidida)

```lean
theorem enter_c :
    readStep G (configAt (singleSpectrum hm 0) [[]] [([], lowLiteral hm 0 true)]) =
      .inl (configAt (prefixAC hm) [singleSpectrum hm 0, []] (firstLowBook hm)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixControl.return_a` (proof elided · prova elidida)

```lean
theorem return_a (B : List (Espectro2 n × Literal n)) :
    readStep G (configAt (singleSpectrum hm 0) [[]] (afterAC h hm B)) =
      .inl (configAt [] [] (afterAC h hm B)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixControl.enter_b` (proof elided · prova elidida)

```lean
theorem enter_b (B : List (Espectro2 n × Literal n)) :
    readStep G (configAt [] [] (afterAC h hm B)) =
      .inl (configAt (singleSpectrum hm 1) [[]]
        (([], lowLiteral hm 1 true) :: afterAC h hm B)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixControl.enter_d` (proof elided · prova elidida)

```lean
theorem enter_d (B : List (Espectro2 n × Literal n)) :
    readStep G (configAt (singleSpectrum hm 1) [[]]
        (([], lowLiteral hm 1 true) :: afterAC h hm B)) =
      .inl (configAt (prefixBD hm) [singleSpectrum hm 1, []]
        (secondLowBook hm ++ afterAC h hm B)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixControl.return_b` (proof elided · prova elidida)

```lean
theorem return_b (B C : List (Espectro2 n × Literal n)) :
    readStep G (configAt (singleSpectrum hm 1) [[]] (afterBD h hm B C)) =
      .inl (configAt [] [] (afterBD h hm B C)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixControl.final_negative` (proof elided · prova elidida)

```lean
theorem final_negative (B C : List (Espectro2 n × Literal n)) :
    readStep G (configAt [] [] (afterBD h hm B C)) = .inr false := …
```

### `TGLExt.FamilyPrefixDescent` · v416 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixDescent.lean)

> Exact faithful descents before entering either disjoint suffix context.
> The suffix CNF is arbitrary. No bound on complete bootstrap executions is asserted.

**def** `TGLExt.BootstrapFamilyPrefixDescent.singlePoint`

```lean
def singlePoint (hm : 4 ≤ m) (i : Fin 4) : Fin m → Bool :=
  fun j => decide (j = lowIndex hm i)
```

**def** `TGLExt.BootstrapFamilyPrefixDescent.singleSpectrum`

```lean
def singleSpectrum (hm : 4 ≤ m) (i : Fin 4) : Espectro2 m :=
  [literalEquation (lowLiteral hm i true)]
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.resurrection_single` (proof elided · prova elidida)

```lean
theorem resurrection_single (hm : 4 ≤ m) (i : Fin 4) :
    ressurreicaoConstrutiva (singleSpectrum hm i) = singlePoint hm i := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.first_at_zero` (proof elided · prova elidida)

```lean
theorem first_at_zero (hm : 4 ≤ m) (F : CNF m) :
    primeiraSemPar (prefixCNF hm ++ F) (fun _ => false) =
      some [lowLiteral hm 0 true, lowLiteral hm 1 true] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.first_at_a` (proof elided · prova elidida)

```lean
theorem first_at_a (hm : 4 ≤ m) (F : CNF m) :
    primeiraSemPar (prefixCNF hm ++ F) (singlePoint hm 0) =
      some [lowLiteral hm 0 false, lowLiteral hm 2 true] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.first_at_b` (proof elided · prova elidida)

```lean
theorem first_at_b (hm : 4 ≤ m) (F : CNF m) :
    primeiraSemPar (prefixCNF hm ++ F) (singlePoint hm 1) =
      some [lowLiteral hm 1 false, lowLiteral hm 3 true] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.flip_zero_single` (proof elided · prova elidida)

```lean
theorem flip_zero_single (hm : 4 ≤ m) (i : Fin 4) :
    virar (lowIndex hm i) (fun _ => false) = singlePoint hm i := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.flip_single_zero` (proof elided · prova elidida)

```lean
theorem flip_single_zero (hm : 4 ≤ m) (i : Fin 4) :
    virar (lowIndex hm i) (singlePoint hm i) = (fun _ => false) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.zero_does_not_serve_single` (proof elided · prova elidida)

```lean
theorem zero_does_not_serve_single (hm : 4 ≤ m) (i : Fin 4) :
    serveEspectro2 (fun _ => false) (singleSpectrum hm i) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.step_at_a_fixed` (proof elided · prova elidida)

```lean
theorem step_at_a_fixed (hm : 4 ≤ m) (F : CNF m) (L : List (List (Fin m))) :
    passoFiel (prefixCNF hm ++ F) (singleSpectrum hm 0) L (singlePoint hm 0) =
      (L, singlePoint hm 0) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.step_at_b_fixed` (proof elided · prova elidida)

```lean
theorem step_at_b_fixed (hm : 4 ≤ m) (F : CNF m) (L : List (List (Fin m))) :
    passoFiel (prefixCNF hm ++ F) (singleSpectrum hm 1) L (singlePoint hm 1) =
      (L, singlePoint hm 1) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.descent_at_a_fixed` (proof elided · prova elidida)

```lean
theorem descent_at_a_fixed (hm : 4 ≤ m) (F : CNF m) (fuel : ℕ) :
    descerGenerico passoFiel (prefixCNF hm ++ F) (singleSpectrum hm 0)
      fuel ([], singlePoint hm 0) = ([], singlePoint hm 0) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.descent_at_b_fixed` (proof elided · prova elidida)

```lean
theorem descent_at_b_fixed (hm : 4 ≤ m) (F : CNF m) (fuel : ℕ) :
    descerGenerico passoFiel (prefixCNF hm ++ F) (singleSpectrum hm 1)
      fuel ([], singlePoint hm 1) = ([], singlePoint hm 1) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.empty_descent_two` (proof elided · prova elidida)

```lean
theorem empty_descent_two (hm : 4 ≤ m) (F : CNF m) :
    descerGenerico passoFiel (prefixCNF hm ++ F) [] 2 ([], fun _ => false) =
      ([sombraDe [lowLiteral hm 0 false, lowLiteral hm 2 true],
        sombraDe [lowLiteral hm 0 true, lowLiteral hm 1 true]], fun _ => false) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.empty_descent_two_fixed` (proof elided · prova elidida)

```lean
theorem empty_descent_two_fixed (hm : 4 ≤ m) (F : CNF m) :
    passoFiel (prefixCNF hm ++ F) []
      [sombraDe [lowLiteral hm 0 false, lowLiteral hm 2 true],
       sombraDe [lowLiteral hm 0 true, lowLiteral hm 1 true]] (fun _ => false) =
      ([sombraDe [lowLiteral hm 0 false, lowLiteral hm 2 true],
        sombraDe [lowLiteral hm 0 true, lowLiteral hm 1 true]], fun _ => false) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDescent.canonical_empty_descent_point` (proof elided · prova elidida)

```lean
theorem canonical_empty_descent_point (hm : 4 ≤ m) (F : CNF m) :
    (canonicalDescent (prefixCNF hm ++ F) [] (fun _ => false)).2 =
      (fun _ => false) := …
```

### `TGLExt.FamilyPrefixDoorDetector` · v416 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixDoorDetector.lean)

> Concrete propagation at the first two low-coordinate doors, and uniform
> prefix field-inertness/non-condemnation for the AC/BD contexts. Binary CNFs
> are also shown non-condemning at their empty spectrum. Full door admission
> and the family recurrence are not established by these local calculations.

**def** `TGLExt.BootstrapFamilyPrefixDoorDetector.doorA`

```lean
def doorA (hm : 4 ≤ m) : Literal m := lowLiteral hm 0 true
```

**def** `TGLExt.BootstrapFamilyPrefixDoorDetector.doorB`

```lean
def doorB (hm : 4 ≤ m) : Literal m := lowLiteral hm 1 true
```

**def** `TGLExt.BootstrapFamilyPrefixDoorDetector.doorC`

```lean
def doorC (hm : 4 ≤ m) : Literal m := lowLiteral hm 2 true
```

**def** `TGLExt.BootstrapFamilyPrefixDoorDetector.doorD`

```lean
def doorD (hm : 4 ≤ m) : Literal m := lowLiteral hm 3 true
```

**def** `TGLExt.BootstrapFamilyPrefixDoorDetector.spectrumA`

```lean
def spectrumA (hm : 4 ≤ m) : Espectro2 m := [literalEquation (doorA hm)]
```

**def** `TGLExt.BootstrapFamilyPrefixDoorDetector.spectrumB`

```lean
def spectrumB (hm : 4 ≤ m) : Espectro2 m := [literalEquation (doorB hm)]
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.singleton_low` (proof elided · prova elidida)

```lean
theorem singleton_low (hm : 4 ≤ m) (i : Fin 4) (p : Bool) :
    lowSpectrum [literalEquation (lowLiteral hm i p)] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.spectrumA_low` (proof elided · prova elidida)

```lean
theorem spectrumA_low (hm : 4 ≤ m) : lowSpectrum (spectrumA hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.spectrumB_low` (proof elided · prova elidida)

```lean
theorem spectrumB_low (hm : 4 ≤ m) : lowSpectrum (spectrumB hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.prefix_at_A_propagates_C` (proof elided · prova elidida)

```lean
theorem prefix_at_A_propagates_C (hm : 4 ≤ m) :
    passoDePropagacaoEm (spectrumA hm) (prefixCNF hm) = some (doorC hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.prefix_at_B_propagates_D` (proof elided · prova elidida)

```lean
theorem prefix_at_B_propagates_D (hm : 4 ≤ m) :
    passoDePropagacaoEm (spectrumB hm) (prefixCNF hm) = some (doorD hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.passoDePropagacaoEm_append_of_some` (proof elided · prova elidida)

```lean
theorem passoDePropagacaoEm_append_of_some {k : ℕ}
    (Q : Espectro2 k) (G H : CNF k) (l : Literal k)
    (hG : passoDePropagacaoEm Q G = some l) :
    passoDePropagacaoEm Q (G ++ H) = some l := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.campoCondena_lowCNF_lift` (proof elided · prova elidida)

```lean
theorem campoCondena_lowCNF_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (G : CNF m) (hG : lowCNF G) :
    campoCondena G (P ++ liftSpectrum h S) = campoCondena G P := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.campoCondena_nil_of_binary` (proof elided · prova elidida)

```lean
theorem campoCondena_nil_of_binary (phi : CNF n)
    (hbinary : ∀ C ∈ phi, C.length = 2) :
    campoCondena phi [] = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.prefixAC_field_none_over_lift` (proof elided · prova elidida)

```lean
theorem prefixAC_field_none_over_lift (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (S : Espectro2 n) :
    passoDePropagacaoEm (prefixAC hm ++ liftSpectrum h S) (prefixCNF hm) = none := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.prefixBD_field_none_over_lift` (proof elided · prova elidida)

```lean
theorem prefixBD_field_none_over_lift (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (S : Espectro2 n) :
    passoDePropagacaoEm (prefixBD hm ++ liftSpectrum h S) (prefixCNF hm) = none := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.prefixAC_safe_over_lift` (proof elided · prova elidida)

```lean
theorem prefixAC_safe_over_lift (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (S : Espectro2 n) :
    campoCondena (prefixCNF hm) (prefixAC hm ++ liftSpectrum h S) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.prefixBD_safe_over_lift` (proof elided · prova elidida)

```lean
theorem prefixBD_safe_over_lift (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (S : Espectro2 n) :
    campoCondena (prefixCNF hm) (prefixBD hm ++ liftSpectrum h S) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.full_at_A_propagates_C` (proof elided · prova elidida)

```lean
theorem full_at_A_propagates_C (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (phi : CNF n) :
    passoDePropagacaoEm (spectrumA hm)
        (prefixCNF hm ++ renameCNF (shiftFin4 h) phi) = some (doorC hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixDoorDetector.full_at_B_propagates_D` (proof elided · prova elidida)

```lean
theorem full_at_B_propagates_D (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (phi : CNF n) :
    passoDePropagacaoEm (spectrumB hm)
        (prefixCNF hm ++ renameCNF (shiftFin4 h) phi) = some (doorD hm) := …
```

### `TGLExt.FamilyPrefixField` · v416 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixField.lean)

**theorem** `TGLExt.BootstrapFamilyPrefixField.pair_resurrection_serves` (proof elided · prova elidida)

```lean
theorem pair_resurrection_serves (a b : Literal m) (hab : a.var ≠ b.var) :
    serveEspectro2 (ressurreicaoConstrutiva [literalEquation a, literalEquation b])
      [literalEquation a, literalEquation b] = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.prefixAC_serves` (proof elided · prova elidida)

```lean
theorem prefixAC_serves (hm : 4 ≤ m) :
    serveEspectro2 (ressurreicaoConstrutiva (prefixAC hm)) (prefixAC hm) = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.prefixBD_serves` (proof elided · prova elidida)

```lean
theorem prefixBD_serves (hm : 4 ≤ m) :
    serveEspectro2 (ressurreicaoConstrutiva (prefixBD hm)) (prefixBD hm) = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.proibida_pair_second` (proof elided · prova elidida)

```lean
theorem proibida_pair_second (a b : Literal m) (hab : a.var ≠ b.var) :
    literalProibida [literalEquation a, literalEquation b] b = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.prefixAC_free` (proof elided · prova elidida)

```lean
theorem prefixAC_free (hm : 4 ≤ m) (i : Fin 4) (hi0 : i ≠ 0) (hi2 : i ≠ 2)
    (pos : Bool) :
    literalImplicada (prefixAC hm) (lowLiteral hm i pos) = false ∧
      literalProibida (prefixAC hm) (lowLiteral hm i pos) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.prefixBD_free` (proof elided · prova elidida)

```lean
theorem prefixBD_free (hm : 4 ≤ m) (i : Fin 4) (hi1 : i ≠ 1) (hi3 : i ≠ 3)
    (pos : Bool) :
    literalImplicada (prefixBD hm) (lowLiteral hm i pos) = false ∧
      literalProibida (prefixBD hm) (lowLiteral hm i pos) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.prefixAC_field_stopped` (proof elided · prova elidida)

```lean
theorem prefixAC_field_stopped (hm : 4 ≤ m) :
    passoDePropagacaoEm (prefixAC hm) (prefixCNF hm) = none := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.prefixBD_field_stopped` (proof elided · prova elidida)

```lean
theorem prefixBD_field_stopped (hm : 4 ≤ m) :
    passoDePropagacaoEm (prefixBD hm) (prefixCNF hm) = none := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.prefixAC_not_condemned` (proof elided · prova elidida)

```lean
theorem prefixAC_not_condemned (hm : 4 ≤ m) :
    campoCondena (prefixCNF hm) (prefixAC hm) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixField.prefixBD_not_condemned` (proof elided · prova elidida)

```lean
theorem prefixBD_not_condemned (hm : 4 ≤ m) :
    campoCondena (prefixCNF hm) (prefixBD hm) = false := …
```

### `TGLExt.FamilyPrefixInvariants` · v416 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixInvariants.lean)

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.lowIndex_eq_iff` (proof elided · prova elidida)

```lean
@[simp] theorem lowIndex_eq_iff (hm : 4 ≤ m) (i j : Fin 4) :
    lowIndex hm i = lowIndex hm j ↔ i = j := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.reducao_pair_free` (proof elided · prova elidida)

```lean
theorem reducao_pair_free (a b l : Literal m) (hab : a.var ≠ b.var)
    (hla : l.var ≠ a.var) (hlb : l.var ≠ b.var) :
    reducaoLiteral [literalEquation a, literalEquation b] l = literalEquation l := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.reducao_pair_first` (proof elided · prova elidida)

```lean
theorem reducao_pair_first (a b : Literal m) (hab : a.var ≠ b.var) :
    reducaoLiteral [literalEquation a, literalEquation b] a =
      ((fun _ => false), 0) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.reducao_pair_second` (proof elided · prova elidida)

```lean
theorem reducao_pair_second (a b : Literal m) (hab : a.var ≠ b.var) :
    reducaoLiteral [literalEquation a, literalEquation b] b =
      ((fun _ => false), 0) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.implicada_pair_first` (proof elided · prova elidida)

```lean
theorem implicada_pair_first (a b : Literal m) (hab : a.var ≠ b.var) :
    literalImplicada [literalEquation a, literalEquation b] a = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.implicada_pair_second` (proof elided · prova elidida)

```lean
theorem implicada_pair_second (a b : Literal m) (hab : a.var ≠ b.var) :
    literalImplicada [literalEquation a, literalEquation b] b = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.implicada_pair_free` (proof elided · prova elidida)

```lean
theorem implicada_pair_free (a b l : Literal m) (hab : a.var ≠ b.var)
    (hla : l.var ≠ a.var) (hlb : l.var ≠ b.var) :
    literalImplicada [literalEquation a, literalEquation b] l = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.proibida_pair_free` (proof elided · prova elidida)

```lean
theorem proibida_pair_free (a b l : Literal m) (hab : a.var ≠ b.var)
    (hla : l.var ≠ a.var) (hlb : l.var ≠ b.var) :
    literalProibida [literalEquation a, literalEquation b] l = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.lowLiteral_support` (proof elided · prova elidida)

```lean
theorem lowLiteral_support (hm : 4 ≤ m) (i : Fin 4) (p : Bool) :
    lowMask (literalEquation (lowLiteral hm i p)).1 := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.prefixAC_low` (proof elided · prova elidida)

```lean
theorem prefixAC_low (hm : 4 ≤ m) : lowSpectrum (prefixAC hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.prefixBD_low` (proof elided · prova elidida)

```lean
theorem prefixBD_low (hm : 4 ≤ m) : lowSpectrum (prefixBD hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.prefixCNF_low` (proof elided · prova elidida)

```lean
theorem prefixCNF_low (hm : 4 ≤ m) : lowCNF (prefixCNF hm) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.prefixAC_satisfies` (proof elided · prova elidida)

```lean
theorem prefixAC_satisfies (hm : 4 ≤ m) :
    prefixSatisfied (prefixCNF hm) (ressurreicaoConstrutiva (prefixAC hm)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixInvariants.prefixBD_satisfies` (proof elided · prova elidida)

```lean
theorem prefixBD_satisfies (hm : 4 ≤ m) :
    prefixSatisfied (prefixCNF hm) (ressurreicaoConstrutiva (prefixBD hm)) := …
```

### `TGLExt.FamilyPrefixLifted` · v416 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixLifted.lean)

> Satisfaction and prefix service of the actual reconstructed AC/BD
> states for every suffix spectrum, including inconsistent suffixes.

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.clause_low_agreement` (proof elided · prova elidida)

```lean
theorem clause_low_agreement (C : Clausula m) (hC : lowClause C)
    (x y : Fin m → Bool) (hxy : ∀ j : Fin m, j.val < 4 → y j = x j) :
    satisfeita C y = satisfeita C x := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.satisfied_low_agreement` (proof elided · prova elidida)

```lean
theorem satisfied_low_agreement (G : CNF m) (hG : lowCNF G)
    (x y : Fin m → Bool) (hxy : ∀ j : Fin m, j.val < 4 → y j = x j)
    (hs : prefixSatisfied G x) : prefixSatisfied G y := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.parity_low_agreement` (proof elided · prova elidida)

```lean
theorem parity_low_agreement (a : Fin m → Bool) (ha : lowMask a)
    (x y : Fin m → Bool) (hxy : ∀ j : Fin m, j.val < 4 → y j = x j) :
    paridade2 y a = paridade2 x a := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.service_low_agreement` (proof elided · prova elidida)

```lean
theorem service_low_agreement (P : Espectro2 m) (hP : lowSpectrum P)
    (x y : Fin m → Bool) (hxy : ∀ j : Fin m, j.val < 4 → y j = x j) :
    serveEspectro2 y P = serveEspectro2 x P := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.prefixAC_lift_satisfied` (proof elided · prova elidida)

```lean
theorem prefixAC_lift_satisfied (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    prefixSatisfied (prefixCNF hm)
      (ressurreicaoConstrutiva (prefixAC hm ++ liftSpectrum h S)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.prefixBD_lift_satisfied` (proof elided · prova elidida)

```lean
theorem prefixBD_lift_satisfied (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    prefixSatisfied (prefixCNF hm)
      (ressurreicaoConstrutiva (prefixBD hm ++ liftSpectrum h S)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.prefixAC_lift_cost_zero` (proof elided · prova elidida)

```lean
theorem prefixAC_lift_cost_zero (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    custoCNF (prefixCNF hm)
      (ressurreicaoConstrutiva (prefixAC hm ++ liftSpectrum h S)) = 0 := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.prefixBD_lift_cost_zero` (proof elided · prova elidida)

```lean
theorem prefixBD_lift_cost_zero (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    custoCNF (prefixCNF hm)
      (ressurreicaoConstrutiva (prefixBD hm ++ liftSpectrum h S)) = 0 := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.prefixAC_lift_serves` (proof elided · prova elidida)

```lean
theorem prefixAC_lift_serves (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    serveEspectro2 (ressurreicaoConstrutiva (prefixAC hm ++ liftSpectrum h S))
      (prefixAC hm) = true := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixLifted.prefixBD_lift_serves` (proof elided · prova elidida)

```lean
theorem prefixBD_lift_serves (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    serveEspectro2 (ressurreicaoConstrutiva (prefixBD hm ++ liftSpectrum h S))
      (prefixBD hm) = true := …
```

### `TGLExt.FamilyPrefixScores` · v416 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixScores.lean)

> Exact clause scores and first-option tie choice at the first prefix door.
> These scores are not running times. Detector admission is a separate obligation.

**theorem** `TGLExt.BootstrapFamilyPrefixScores.shift_ne_low` (proof elided · prova elidida)

```lean
theorem shift_ne_low (h : n + 4 ≤ m) (hm : 4 ≤ m) (i : Fin n) (j : Fin 4) :
    shiftFin4 h i ≠ lowIndex hm j := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixScores.singlePoint_shift_zero` (proof elided · prova elidida)

```lean
theorem singlePoint_shift_zero (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (j : Fin 4) (i : Fin n) : singlePoint hm j (shiftFin4 h i) = false := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixScores.prefix_score_a` (proof elided · prova elidida)

```lean
theorem prefix_score_a (hm : 4 ≤ m) :
    custoCNF (prefixCNF hm) (singlePoint hm 0) = 1 := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixScores.prefix_score_b` (proof elided · prova elidida)

```lean
theorem prefix_score_b (hm : 4 ≤ m) :
    custoCNF (prefixCNF hm) (singlePoint hm 1) = 1 := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixScores.return_score_a` (proof elided · prova elidida)

```lean
theorem return_score_a (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n) :
    custoDoRetorno (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) []
      (lowLiteral hm 0 true) = 1 + custoCNF φ (fun _ => false) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixScores.return_score_b` (proof elided · prova elidida)

```lean
theorem return_score_b (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n) :
    custoDoRetorno (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) []
      (lowLiteral hm 1 true) = 1 + custoCNF φ (fun _ => false) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixScores.first_door_tie_chooses_a` (proof elided · prova elidida)

```lean
theorem first_door_tie_chooses_a (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n) :
    oMelhorDe (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) []
      [lowLiteral hm 0 true, lowLiteral hm 1 true] = some (lowLiteral hm 0 true) := …
```

### `TGLExt.FamilyPrefixSimulation` · v416 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixSimulation.lean)

> Concrete AC/BD one-step simulations: all prefix satisfaction, reconstruction,
> propagation and safety premises are proved. The current point must be the
> implemented reconstruction; outer-book irrelevance remains explicit here.

**def** `TGLExt.BootstrapFamilyPrefixSimulation.reconstructed`

```lean
def reconstructed (c : Config n) : Prop :=
  c.ponto = ressurreicaoConstrutiva c.esp
```

**theorem** `TGLExt.BootstrapFamilyPrefixSimulation.readStep_next_reconstructed` (proof elided · prova elidida)

```lean
theorem readStep_next_reconstructed (φ : CNF n) (c next : Config n)
    (hs : readStep φ c = .inl next) : reconstructed next := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixSimulation.initial_reconstructed` (proof elided · prova elidida)

```lean
theorem initial_reconstructed (φ : CNF n) : reconstructed (initialConfig φ) := …
```

**def** `TGLExt.BootstrapFamilyPrefixSimulation.outerIrrelevant`

```lean
def outerIrrelevant (h : n + 4 ≤ m) (P : Espectro2 m)
    (B : List (Espectro2 m × Literal m)) : Prop :=
  ∀ (T : Espectro2 n) (r : Espectro2 m × Literal m), r ∈ B →
    ∀ l : Literal n,
      (mesmoPonto r.1 (P ++ liftSpectrum h T) && mesmaLiteral r.2 (shiftLiteral4 h l)) = false
```

**theorem** `TGLExt.BootstrapFamilyPrefixSimulation.low_book_outer_irrelevant` (proof elided · prova elidida)

```lean
theorem low_book_outer_irrelevant (h : n + 4 ≤ m) (P : Espectro2 m)
    (B : List (Espectro2 m × Literal m)) (hB : lowBook B) : outerIrrelevant h P B := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixSimulation.readStep_AC_outer` (proof elided · prova elidida)

```lean
theorem readStep_AC_outer (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m))
    (hb : outerIrrelevant h (prefixAC hm) book) (c : Config n) (hc : reconstructed c) :
    readStep (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (liftConfigOuter h (prefixAC hm) stack book c) =
        liftOuterReadResult h (prefixAC hm) stack book c (readStep φ c) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixSimulation.readStep_BD_outer` (proof elided · prova elidida)

```lean
theorem readStep_BD_outer (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m))
    (hb : outerIrrelevant h (prefixBD hm) book) (c : Config n) (hc : reconstructed c) :
    readStep (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (liftConfigOuter h (prefixBD hm) stack book c) =
        liftOuterReadResult h (prefixBD hm) stack book c (readStep φ c) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixSimulation.ac_inner_negative_returns` (proof elided · prova elidida)

```lean
theorem ac_inner_negative_returns (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (top : Espectro2 m) (rest : List (Espectro2 m))
    (book : List (Espectro2 m × Literal m)) (hb : lowBook book)
    (k : ℕ) (c terminal : Config n) (hc : reconstructed c)
    (hlive : readRun φ c k = .inl terminal)
    (hfalse : readStep φ terminal = .inr false) :
    readRun (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (liftConfigOuter h (prefixAC hm) (top :: rest) book c) (k + 1) =
        .inl ⟨top, ressurreicaoConstrutiva top, rest,
          liftBook h (prefixAC hm) terminal.livro ++ book⟩ := …
```

### `TGLExt.FamilyPrefixStates` · v416 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixStates.lean)

> Concrete low-coordinate spectra used by the two branches of the family.
> These lemmas establish local invariants; reachability and recurrence are not
> asserted by the prefix definitions.

**theorem** `TGLExt.BootstrapFamilyPrefixStates.inserir_literal_nil` (proof elided · prova elidida)

```lean
theorem inserir_literal_nil (l : Literal m) :
    inserirEscalonado (literalEquation l) [] = [literalEquation l] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixStates.reduzir_literal_singleton` (proof elided · prova elidida)

```lean
theorem reduzir_literal_singleton (a b : Literal m) (hne : a.var ≠ b.var) :
    reduzirNova (mascaraDeLiteral b) (valorDeLiteral b) [literalEquation a] =
      literalEquation b := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixStates.inserir_literal_singleton` (proof elided · prova elidida)

```lean
theorem inserir_literal_singleton (a b : Literal m) (hne : a.var ≠ b.var) :
    inserirEscalonado (literalEquation b) [literalEquation a] =
      [literalEquation b, literalEquation a] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixStates.oEscalonado_pair_literals` (proof elided · prova elidida)

```lean
theorem oEscalonado_pair_literals (a b : Literal m) (hne : a.var ≠ b.var) :
    oEscalonado [literalEquation a, literalEquation b] =
      [literalEquation b, literalEquation a] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixStates.resurrection_pair_literals` (proof elided · prova elidida)

```lean
theorem resurrection_pair_literals (a b : Literal m) (hne : a.var ≠ b.var)
    (j : Fin m) :
    ressurreicaoConstrutiva [literalEquation a, literalEquation b] j =
      if j = b.var then b.pos else if j = a.var then a.pos else false := …
```

**def** `TGLExt.BootstrapFamilyPrefixStates.lowIndex`

```lean
def lowIndex (hm : 4 ≤ m) (i : Fin 4) : Fin m :=
  ⟨i.val, Nat.lt_of_lt_of_le i.isLt hm⟩
```

**def** `TGLExt.BootstrapFamilyPrefixStates.lowLiteral`

```lean
def lowLiteral (hm : 4 ≤ m) (i : Fin 4) (positive : Bool) : Literal m :=
  ⟨lowIndex hm i, positive⟩
```

**def** `TGLExt.BootstrapFamilyPrefixStates.prefixCNF`

```lean
def prefixCNF (hm : 4 ≤ m) : CNF m :=
  [[lowLiteral hm 0 true, lowLiteral hm 1 true],
   [lowLiteral hm 0 false, lowLiteral hm 2 true],
   [lowLiteral hm 1 false, lowLiteral hm 3 true]]
```

**def** `TGLExt.BootstrapFamilyPrefixStates.prefixAC`

```lean
def prefixAC (hm : 4 ≤ m) : Espectro2 m :=
  [literalEquation (lowLiteral hm 0 true), literalEquation (lowLiteral hm 2 true)]
```

**def** `TGLExt.BootstrapFamilyPrefixStates.prefixBD`

```lean
def prefixBD (hm : 4 ≤ m) : Espectro2 m :=
  [literalEquation (lowLiteral hm 1 true), literalEquation (lowLiteral hm 3 true)]
```

**theorem** `TGLExt.BootstrapFamilyPrefixStates.lowIndex_ne` (proof elided · prova elidida)

```lean
theorem lowIndex_ne (hm : 4 ≤ m) (i j : Fin 4) (hij : i ≠ j) :
    lowIndex hm i ≠ lowIndex hm j := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixStates.resurrection_AC` (proof elided · prova elidida)

```lean
theorem resurrection_AC (hm : 4 ≤ m) (j : Fin m) :
    ressurreicaoConstrutiva (prefixAC hm) j =
      (decide (j = lowIndex hm 2) || decide (j = lowIndex hm 0)) := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixStates.resurrection_BD` (proof elided · prova elidida)

```lean
theorem resurrection_BD (hm : 4 ≤ m) (j : Fin m) :
    ressurreicaoConstrutiva (prefixBD hm) j =
      (decide (j = lowIndex hm 3) || decide (j = lowIndex hm 1)) := …
```

### `TGLExt.FamilyPrefixTransitions` · v416 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyPrefixTransitions.lean)

> Exact transition normal forms at the three prefix control states.
> The clean-door lists are not assumed to be empty or complete: they remain
> the actual implementation's filters in these equations.

**def** `TGLExt.BootstrapFamilyPrefixTransitions.configAt`

```lean
def configAt (S : Espectro2 m) (stack : List (Espectro2 m))
    (book : List (Espectro2 m × Literal m)) : Config m :=
  ⟨S, ressurreicaoConstrutiva S, stack, book⟩
```

**def** `TGLExt.BootstrapFamilyPrefixTransitions.actAt`

```lean
def actAt (G : CNF m) (S : Espectro2 m) (stack : List (Espectro2 m))
    (book : List (Espectro2 m × Literal m)) (C : Clausula m) : ReadStep m :=
  match limpasNoveisDe G book S C with
  | [] => match stack with
    | [] => .inr false
    | Q :: rest => .inl (configAt Q rest book)
  | novas => match oMelhorDe G S novas with
    | some l => .inl (configAt (S ++ [literalEquation l]) (S :: stack) ((S,l) :: book))
    | none => .inr false
```

**theorem** `TGLExt.BootstrapFamilyPrefixTransitions.zero_cost_positive` (proof elided · prova elidida)

```lean
theorem zero_cost_positive (hm : 4 ≤ m) (F : CNF m) :
    custoCNF (prefixCNF hm ++ F) (fun _ => false) ≠ 0 := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixTransitions.readStep_zero_normal_form` (proof elided · prova elidida)

```lean
theorem readStep_zero_normal_form (hm : 4 ≤ m) (F : CNF m)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m)) :
    readStep (prefixCNF hm ++ F) (configAt [] stack book) =
      actAt (prefixCNF hm ++ F) [] stack book
        [lowLiteral hm 0 true, lowLiteral hm 1 true] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixTransitions.readStep_a_normal_form` (proof elided · prova elidida)

```lean
theorem readStep_a_normal_form (hm : 4 ≤ m) (F : CNF m)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m)) :
    readStep (prefixCNF hm ++ F) (configAt (singleSpectrum hm 0) stack book) =
      actAt (prefixCNF hm ++ F) (singleSpectrum hm 0) stack book
        [lowLiteral hm 0 false, lowLiteral hm 2 true] := …
```

**theorem** `TGLExt.BootstrapFamilyPrefixTransitions.readStep_b_normal_form` (proof elided · prova elidida)

```lean
theorem readStep_b_normal_form (hm : 4 ≤ m) (F : CNF m)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m)) :
    readStep (prefixCNF hm ++ F) (configAt (singleSpectrum hm 1) stack book) =
      actAt (prefixCNF hm ++ F) (singleSpectrum hm 1) stack book
        [lowLiteral hm 1 false, lowLiteral hm 3 true] := …
```

### `TGLExt.FamilyRecurrenceArithmetic` · v416 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyRecurrenceArithmetic.lean)

> Arithmetic only.  No theorem in this file identifies the recurrence with
> the bootstrap, proves a machine simulation, or asserts a lower bound for SAT.
> The actual trace and the machine cost bridge are separate obligations.

**def** `TGLExt.BootstrapFamilyRecurrenceArithmetic.liveCount`

```lean
def liveCount : ℕ → ℕ
  | 0 => 0
  | k + 1 => 2 * liveCount k + 8
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.liveCount_zero` (proof elided · prova elidida)

```lean
@[simp] theorem liveCount_zero : liveCount 0 = 0 := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.liveCount_succ` (proof elided · prova elidida)

```lean
@[simp] theorem liveCount_succ (k : ℕ) :
    liveCount (k + 1) = 2 * liveCount k + 8 := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.liveCount_closed` (proof elided · prova elidida)

```lean
theorem liveCount_closed (k : ℕ) : liveCount k + 8 = 8 * 2 ^ k := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.firstSignal_recurrence` (proof elided · prova elidida)

```lean
theorem firstSignal_recurrence (k : ℕ) :
    liveCount (k + 1) + 1 = 2 * (liveCount k + 1) + 7 := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.firstSignal_closed` (proof elided · prova elidida)

```lean
theorem firstSignal_closed (k : ℕ) : liveCount k + 1 = 8 * 2 ^ k - 7 := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.two_pow_lt_firstSignal` (proof elided · prova elidida)

```lean
theorem two_pow_lt_firstSignal (k : ℕ) (hk : 1 ≤ k) :
    2 ^ k < liveCount k + 1 := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.realPolynomial_littleO` (proof elided · prova elidida)

```lean
theorem realPolynomial_littleO (p : Polynomial ℝ) :
    (fun k : ℕ => p.eval (k : ℝ)) =o[atTop] (fun k : ℕ => (2 : ℝ) ^ k) := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.eval_nat_cast` (proof elided · prova elidida)

```lean
theorem eval_nat_cast (p : Polynomial ℕ) (k : ℕ) :
    (p.map (Nat.castRingHom ℝ)).eval (k : ℝ) = ((p.eval k : ℕ) : ℝ) := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.polynomial_eventually_le_two_pow` (proof elided · prova elidida)

```lean
theorem polynomial_eventually_le_two_pow (p : Polynomial ℕ) :
    ∀ᶠ k : ℕ in atTop, p.eval k ≤ 2 ^ k := …
```

**def** `TGLExt.BootstrapFamilyRecurrenceArithmetic.inputLength`

```lean
def inputLength (k : ℕ) : ℕ := 12 * k * k + 36 * k + 18
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.inputPolynomial_eval` (proof elided · prova elidida)

```lean
@[simp] theorem inputPolynomial_eval (k : ℕ) :
    (Polynomial.C 12 * Polynomial.X ^ 2 + Polynomial.C 36 * Polynomial.X +
      Polynomial.C 18 : Polynomial ℕ).eval k = inputLength k := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.eventually_polynomial_lt_firstSignal` (proof elided · prova elidida)

```lean
theorem eventually_polynomial_lt_firstSignal (p : Polynomial ℕ) :
    ∀ᶠ k : ℕ in atTop, p.eval (inputLength k) < liveCount k + 1 := …
```

**theorem** `TGLExt.BootstrapFamilyRecurrenceArithmetic.no_fixed_polynomial_bound` (proof elided · prova elidida)

```lean
theorem no_fixed_polynomial_bound :
    ¬ ∃ p : Polynomial ℕ, ∀ k : ℕ, liveCount k + 1 ≤ p.eval (inputLength k) := …
```

### `TGLExt.FamilyShiftEmbedding` · v416 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyShiftEmbedding.lean)

> The raw shift and the finite-index embedding used by the proposed recurrence.
> No transition simulation or recurrence is claimed in this file.

**def** `TGLExt.BootstrapFamilyShift.shiftPair4`

```lean
def shiftPair4 (p : ℕ × Bool) : ℕ × Bool := (p.1 + 4, p.2)
```

**def** `TGLExt.BootstrapFamilyShift.shiftClause4`

```lean
def shiftClause4 (C : List (ℕ × Bool)) : List (ℕ × Bool) :=
  C.map shiftPair4
```

**def** `TGLExt.BootstrapFamilyShift.shiftRaw4`

```lean
def shiftRaw4 (φ : FormulaCrua) : FormulaCrua :=
  φ.map shiftClause4
```

**theorem** `TGLExt.BootstrapFamilyShift.shiftRaw4_append` (proof elided · prova elidida)

```lean
theorem shiftRaw4_append (φ ψ : FormulaCrua) :
    shiftRaw4 (φ ++ ψ) = shiftRaw4 φ ++ shiftRaw4 ψ := …
```

**theorem** `TGLExt.BootstrapFamilyShift.shiftRaw4_gadget` (proof elided · prova elidida)

```lean
theorem shiftRaw4_gadget (i : ℕ) :
    shiftRaw4 (gadget i) = gadget (i + 1) := …
```

**theorem** `TGLExt.BootstrapFamilyShift.shiftRaw4_core` (proof elided · prova elidida)

```lean
theorem shiftRaw4_core (k : ℕ) :
    shiftRaw4 (condemnedCore k) = condemnedCore (k + 1) := …
```

**theorem** `TGLExt.BootstrapFamilyShift.shiftRaw4_gadgets` (proof elided · prova elidida)

```lean
theorem shiftRaw4_gadgets (k : ℕ) :
    shiftRaw4 ((List.range k).flatMap gadget) =
      (List.range' 1 k).flatMap gadget := …
```

**theorem** `TGLExt.BootstrapFamilyShift.familyRaw_succ_shift` (proof elided · prova elidida)

> Exact raw decomposition: one gadget followed by a four-coordinate shift of the smaller family.

```lean
theorem familyRaw_succ_shift (k : ℕ) :
    familyRaw (k + 1) = gadget 0 ++ shiftRaw4 (familyRaw k) := …
```

**theorem** `TGLExt.BootstrapFamilyShift.family_dimension_shift_bound` (proof elided · prova elidida)

```lean
theorem family_dimension_shift_bound (k : ℕ) :
    nomesDaFita (familyRaw k) + 4 ≤ nomesDaFita (familyRaw (k + 1)) := …
```

**def** `TGLExt.BootstrapFamilyShift.shiftFin4`

```lean
def shiftFin4 {n m : ℕ} (h : n + 4 ≤ m) (i : Fin n) : Fin m :=
  ⟨i.val + 4, by omega⟩
```

**theorem** `TGLExt.BootstrapFamilyShift.shiftFin4_val` (proof elided · prova elidida)

```lean
@[simp] theorem shiftFin4_val {n m : ℕ} (h : n + 4 ≤ m) (i : Fin n) :
    (shiftFin4 h i).val = i.val + 4 := …
```

**def** `TGLExt.BootstrapFamilyShift.shiftLiteral4`

```lean
def shiftLiteral4 {n m : ℕ} (h : n + 4 ≤ m) (l : Literal n) : Literal m :=
  ⟨shiftFin4 h l.var, l.pos⟩
```

**theorem** `TGLExt.BootstrapFamilyShift.shiftLiteral4_pos` (proof elided · prova elidida)

```lean
@[simp] theorem shiftLiteral4_pos {n m : ℕ} (h : n + 4 ≤ m) (l : Literal n) :
    (shiftLiteral4 h l).pos = l.pos := …
```

**theorem** `TGLExt.BootstrapFamilyShift.shiftLiteral4_var_val` (proof elided · prova elidida)

```lean
@[simp] theorem shiftLiteral4_var_val {n m : ℕ} (h : n + 4 ≤ m) (l : Literal n) :
    (shiftLiteral4 h l).var.val = l.var.val + 4 := …
```

**theorem** `TGLExt.BootstrapFamilyShift.shiftLiteral4_var_ge_four` (proof elided · prova elidida)

```lean
theorem shiftLiteral4_var_ge_four {n m : ℕ} (h : n + 4 ≤ m) (l : Literal n) :
    4 ≤ (shiftLiteral4 h l).var.val := …
```

**theorem** `TGLExt.BootstrapFamilyShift.comoNome_shift4` (proof elided · prova elidida)

```lean
theorem comoNome_shift4 {n m : ℕ} (hn : 0 < n) (hm : 0 < m)
    (h : n + 4 ≤ m) (i : ℕ) (hi : i < n) :
    comoNome m hm (i + 4) = shiftFin4 h (comoNome n hn i) := …
```

### `TGLExt.FamilyTraceAccounting` · v416 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyTraceAccounting.lean)

> Exact bookkeeping for `firstSignalWithin`.
> This is independent of the proposed family recurrence.

**theorem** `TGLExt.BootstrapFamilyTraceAccounting.firstSignalWithin_balance` (proof elided · prova elidida)

> Summing the one-step balance through the first observed terminal.

```lean
theorem firstSignalWithin_balance {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (c : Config n) (steps : ℕ) (b : Bool) (book stack : ℕ),
      firstSignalWithin φ fuel c = some (steps, b, book, stack) →
      2 * book + c.pilha.length + 1 =
        2 * c.livro.length + stack + steps := …
```

**theorem** `TGLExt.BootstrapFamilyTraceAccounting.initial_firstSignal_steps_eq` (proof elided · prova elidida)

> For the standard empty-book, empty-stack start and an empty-stack terminal, steps are exactly
> `2 * terminalBook + 1`.

```lean
theorem initial_firstSignal_steps_eq {n : ℕ} (φ : CNF n)
    (fuel steps : ℕ) (b : Bool) (book : ℕ)
    (h : firstSignalWithin φ fuel (initialConfig φ) =
      some (steps, b, book, 0)) :
    steps = 2 * book + 1 := …
```

### `TGLExt.FamilyTraceDoubling` · v416 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FamilyTraceDoubling.lean)

> Composition of two actual suffix traces through the concrete seven
> prefix control moves. The inner live trace and its final negative read are
> explicit premises, to be discharged by induction for the concrete family.

**theorem** `TGLExt.BootstrapFamilyTraceDoubling.duplicate_suffix_trace` (proof elided · prova elidida)

```lean
theorem duplicate_suffix_trace (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false)
    (k : ℕ) (B : List (Espectro2 n × Literal n))
    (hk : readRun φ (configAt [] [] []) k = .inl (configAt [] [] B))
    (hf : readStep φ (configAt [] [] B) = .inr false) :
    readRun (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
        (configAt [] [] []) (2 * k + 8) =
      .inl (configAt [] [] (afterBD h hm B B)) ∧
    readStep (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
        (configAt [] [] (afterBD h hm B B)) = .inr false := …
```

**theorem** `TGLExt.BootstrapFamilyTraceDoubling.doubled_book_length` (proof elided · prova elidida)

```lean
theorem doubled_book_length (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n)) :
    (afterBD h hm B B).length = 2 * B.length + 4 := …
```

