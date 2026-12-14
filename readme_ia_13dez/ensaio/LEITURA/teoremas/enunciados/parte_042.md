<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 42 of 138 · parte 42 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_041.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_043.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.AngularSelectorIntertwining` · v350 · 31 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AngularSelectorIntertwining.lean)

**def** `ChatgptAudit.AngularSelector.halfRoot`

```lean
def halfRoot : ℝ := Real.sqrt (1 / 2)
```

**def** `ChatgptAudit.AngularSelector.secondInscription`

```lean
def secondInscription : ellTwo := inscriptions 1
```

**def** `ChatgptAudit.AngularSelector.angularEmbedding`

```lean
def angularEmbedding : (Fin 2 → ℂ) →ₗ[ℂ] ellTwo where
  toFun v := ((halfRoot : ℂ) * (v 0 - Complex.I * v 1)) • firstInscription +
    ((halfRoot : ℂ) * (v 0 + Complex.I * v 1)) • secondInscription
  map_add' v w := by
    dsimp
    module
  map_smul' c v := by
    dsimp
    module
```

**def** `ChatgptAudit.AngularSelector.angularCoordinates`

```lean
def angularCoordinates (x : ellTwo) : Fin 2 → ℂ :=
  ![(halfRoot : ℂ) * (x 0 + x 1), Complex.I * (halfRoot : ℂ) * (x 0 - x 1)]
```

**def** `ChatgptAudit.AngularSelector.selectorComplement`

```lean
def selectorComplement : ellTwo →L[ℂ] ellTwo := 1 - ialdSelector
```

**def** `ChatgptAudit.AngularSelector.angularPhase`

```lean
def angularPhase (theta : ℝ) : ℂ := Complex.exp ((theta : ℂ) * Complex.I)
```

**def** `ChatgptAudit.AngularSelector.selectorAngularFlow`

```lean
def selectorAngularFlow (theta : ℝ) : ellTwo →L[ℂ] ellTwo :=
  angularPhase theta • ialdSelector + angularPhase (-theta) • selectorComplement
```

**theorem** `ChatgptAudit.AngularSelector.half_root_square` (proof elided · prova elidida)

```lean
theorem half_root_square : halfRoot ^ 2 = 1 / 2 := …
```

**theorem** `ChatgptAudit.AngularSelector.half_root_square_complex` (proof elided · prova elidida)

```lean
theorem half_root_square_complex : (halfRoot : ℂ)^2 = 1 / 2 := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_first` (proof elided · prova elidida)

```lean
theorem selector_first : ialdSelector firstInscription = firstInscription := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_second` (proof elided · prova elidida)

```lean
theorem selector_second : ialdSelector secondInscription = 0 := …
```

**theorem** `ChatgptAudit.AngularSelector.first_inscription_coordinate` (proof elided · prova elidida)

```lean
theorem first_inscription_coordinate (n : ℕ) :
    firstInscription n = if n = 0 then 1 else 0 := …
```

**theorem** `ChatgptAudit.AngularSelector.second_inscription_coordinate` (proof elided · prova elidida)

```lean
theorem second_inscription_coordinate (n : ℕ) :
    secondInscription n = if n = 1 then 1 else 0 := …
```

**theorem** `ChatgptAudit.AngularSelector.angular_embedding_coordinates` (proof elided · prova elidida)

```lean
theorem angular_embedding_coordinates (v : Fin 2 → ℂ) :
    angularCoordinates (angularEmbedding v) = v := …
```

**theorem** `ChatgptAudit.AngularSelector.angular_embedding_injective` (proof elided · prova elidida)

```lean
theorem angular_embedding_injective : Function.Injective angularEmbedding := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_intertwines_plus` (proof elided · prova elidida)

```lean
theorem selector_intertwines_plus (v : Fin 2 → ℂ) :
    ialdSelector (angularEmbedding v) = angularEmbedding (projPlus.mulVec v) := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_intertwines_minus` (proof elided · prova elidida)

```lean
theorem selector_intertwines_minus (v : Fin 2 → ℂ) :
    selectorComplement (angularEmbedding v) = angularEmbedding (projMinus.mulVec v) := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_square` (proof elided · prova elidida)

```lean
theorem selector_square : ialdSelector * ialdSelector = ialdSelector := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_complement_square` (proof elided · prova elidida)

```lean
theorem selector_complement_square :
    selectorComplement * selectorComplement = selectorComplement := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_complement_orthogonal` (proof elided · prova elidida)

```lean
theorem selector_complement_orthogonal :
    ialdSelector * selectorComplement = 0 ∧ selectorComplement * ialdSelector = 0 := …
```

**theorem** `ChatgptAudit.AngularSelector.angular_phase_zero` (proof elided · prova elidida)

```lean
theorem angular_phase_zero : angularPhase 0 = 1 := …
```

**theorem** `ChatgptAudit.AngularSelector.angular_phase_add` (proof elided · prova elidida)

```lean
theorem angular_phase_add (a b : ℝ) :
    angularPhase (a + b) = angularPhase a * angularPhase b := …
```

**theorem** `ChatgptAudit.AngularSelector.angular_phase_star` (proof elided · prova elidida)

```lean
theorem angular_phase_star (theta : ℝ) :
    star (angularPhase theta) = angularPhase (-theta) := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_flow_zero` (proof elided · prova elidida)

```lean
theorem selector_flow_zero : selectorAngularFlow 0 = 1 := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_flow_add` (proof elided · prova elidida)

```lean
theorem selector_flow_add (a b : ℝ) :
    selectorAngularFlow a * selectorAngularFlow b = selectorAngularFlow (a + b) := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_flow_star` (proof elided · prova elidida)

```lean
theorem selector_flow_star (theta : ℝ) :
    star (selectorAngularFlow theta) = selectorAngularFlow (-theta) := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_flow_unitary` (proof elided · prova elidida)

```lean
theorem selector_flow_unitary (theta : ℝ) :
    selectorAngularFlow theta ∈ unitary (ellTwo →L[ℂ] ellTwo) := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_flow_intertwines` (proof elided · prova elidida)

```lean
theorem selector_flow_intertwines (theta : ℝ) (v : Fin 2 → ℂ) :
    selectorAngularFlow theta (angularEmbedding v) =
      angularEmbedding ((angFamily theta).mulVec v) := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_flow_first` (proof elided · prova elidida)

```lean
theorem selector_flow_first (theta : ℝ) :
    selectorAngularFlow theta firstInscription = angularPhase theta • firstInscription := …
```

**theorem** `ChatgptAudit.AngularSelector.selector_flow_second` (proof elided · prova elidida)

```lean
theorem selector_flow_second (theta : ℝ) :
    selectorAngularFlow theta secondInscription = angularPhase (-theta) • secondInscription := …
```

**theorem** `ChatgptAudit.AngularSelector.selected_flow_reads_phase` (proof elided · prova elidida)

```lean
theorem selected_flow_reads_phase (theta : ℝ) (x : ellTwo) :
    ialdSelector (selectorAngularFlow theta x) = angularPhase theta • ialdSelector x := …
```

### `TGLExt.BondLocalityEstimates` · v350 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BondLocalityEstimates.lean)

**abbrev** `ChatgptAudit.BondLocality.BondOperator`

```lean
abbrev BondOperator (P : SiteProfile) := TowerHilbert P →L[ℂ] TowerHilbert P
```

**structure** `ChatgptAudit.BondLocality.BondInteractionData`

```lean
structure BondInteractionData (P : SiteProfile) where
  term : ℕ → BondOperator P
  selfadjoint : ∀ j, IsSelfAdjoint (term j)
  support : ∀ j, term j ∈ chainLocalAlgebra P ({j, j + 1} : Set ℕ)
  bound : ℝ
  bound_nonnegative : 0 ≤ bound
  norm_bound : ∀ j, ‖term j‖ ≤ bound
```

**def** `ChatgptAudit.BondLocality.operatorBracket`

```lean
def operatorBracket {P : SiteProfile} (A B : BondOperator P) : BondOperator P :=
  A * B - B * A
```

**theorem** `ChatgptAudit.BondLocality.operator_bracket_norm` (proof elided · prova elidida)

```lean
theorem operator_bracket_norm {P : SiteProfile} (A B : BondOperator P) :
    ‖operatorBracket A B‖ ≤ 2 * ‖A‖ * ‖B‖ := …
```

**theorem** `ChatgptAudit.BondLocality.operator_bracket_mem_union` (proof elided · prova elidida)

```lean
theorem operator_bracket_mem_union {P : SiteProfile} {X Y : Set ℕ}
    {A B : BondOperator P}
    (hA : A ∈ chainLocalAlgebra P X) (hB : B ∈ chainLocalAlgebra P Y) :
    operatorBracket A B ∈ chainLocalAlgebra P (X ∪ Y) := …
```

**theorem** `ChatgptAudit.BondLocality.operator_bracket_eq_zero_of_disjoint` (proof elided · prova elidida)

```lean
theorem operator_bracket_eq_zero_of_disjoint {P : SiteProfile} {X Y : Set ℕ}
    {A B : BondOperator P} (hXY : Disjoint X Y)
    (hA : A ∈ chainLocalAlgebra P X) (hB : B ∈ chainLocalAlgebra P Y) :
    operatorBracket A B = 0 := …
```

**theorem** `ChatgptAudit.BondLocality.distant_bond_bracket_zero` (proof elided · prova elidida)

```lean
theorem distant_bond_bracket_zero {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R j : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (hj : R < j) :
    operatorBracket (D.term j) A = 0 := …
```

**theorem** `ChatgptAudit.BondLocality.bond_bracket_mem_expanded_prefix` (proof elided · prova elidida)

```lean
theorem bond_bracket_mem_expanded_prefix {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (j : ℕ) :
    operatorBracket (D.term j) A ∈ chainLocalAlgebra P (Set.Iic (R + 1)) := …
```

**def** `ChatgptAudit.BondLocality.cutoffBracket`

```lean
def cutoffBracket {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) : BondOperator P :=
  ∑ j ∈ Finset.range N, operatorBracket (D.term j) A
```

**def** `ChatgptAudit.BondLocality.cutoffHamiltonian`

```lean
def cutoffHamiltonian {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) : BondOperator P :=
  ∑ j ∈ Finset.range N, D.term j
```

**theorem** `ChatgptAudit.BondLocality.cutoff_hamiltonian_selfadjoint` (proof elided · prova elidida)

```lean
theorem cutoff_hamiltonian_selfadjoint {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) : IsSelfAdjoint (cutoffHamiltonian D N) := …
```

**theorem** `ChatgptAudit.BondLocality.cutoff_hamiltonian_mem_prefix` (proof elided · prova elidida)

```lean
theorem cutoff_hamiltonian_mem_prefix {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) : cutoffHamiltonian D N ∈ chainLocalAlgebra P (Set.Iic N) := …
```

**theorem** `ChatgptAudit.BondLocality.cutoff_hamiltonian_bracket` (proof elided · prova elidida)

```lean
theorem cutoff_hamiltonian_bracket {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) :
    operatorBracket (cutoffHamiltonian D N) A = cutoffBracket D N A := …
```

**theorem** `ChatgptAudit.BondLocality.cutoff_bracket_mem_expanded_prefix` (proof elided · prova elidida)

```lean
theorem cutoff_bracket_mem_expanded_prefix {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (N : ℕ) :
    cutoffBracket D N A ∈ chainLocalAlgebra P (Set.Iic (R + 1)) := …
```

**theorem** `ChatgptAudit.BondLocality.cutoff_bracket_stabilizes` (proof elided · prova elidida)

```lean
theorem cutoff_bracket_stabilizes {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R N : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (hN : R + 1 ≤ N) :
    cutoffBracket D N A = cutoffBracket D (R + 1) A := …
```

**theorem** `ChatgptAudit.BondLocality.cutoff_bracket_norm` (proof elided · prova elidida)

```lean
theorem cutoff_bracket_norm {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) :
    ‖cutoffBracket D N A‖ ≤ (N : ℝ) * (2 * D.bound * ‖A‖) := …
```

**theorem** `ChatgptAudit.BondLocality.stabilized_bracket_norm` (proof elided · prova elidida)

```lean
theorem stabilized_bracket_norm {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R N : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (hN : R + 1 ≤ N) :
    ‖cutoffBracket D N A‖ ≤ ((R + 1 : ℕ) : ℝ) * (2 * D.bound * ‖A‖) := …
```

**theorem** `ChatgptAudit.BondLocality.local_bracket_norm` (proof elided · prova elidida)

```lean
theorem local_bracket_norm {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (N : ℕ) :
    ‖cutoffBracket D N A‖ ≤ ((R + 1 : ℕ) : ℝ) * (2 * D.bound * ‖A‖) := …
```

**def** `ChatgptAudit.BondLocality.iteratedCutoffBracket`

```lean
def iteratedCutoffBracket {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) : ℕ → BondOperator P
  | 0 => A
  | k + 1 => cutoffBracket D N (iteratedCutoffBracket D N A k)
```

**theorem** `ChatgptAudit.BondLocality.iterated_bracket_mem_prefix` (proof elided · prova elidida)

```lean
theorem iterated_bracket_mem_prefix {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (N k : ℕ) :
    iteratedCutoffBracket D N A k ∈ chainLocalAlgebra P (Set.Iic (R + k)) := …
```

**theorem** `ChatgptAudit.BondLocality.iterated_bracket_cutoff_independent` (proof elided · prova elidida)

```lean
theorem iterated_bracket_cutoff_independent {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (k N M : ℕ)
    (hN : R + k ≤ N) (hM : R + k ≤ M) :
    iteratedCutoffBracket D N A k = iteratedCutoffBracket D M A k := …
```

**def** `ChatgptAudit.BondLocality.commutatorGrowth`

```lean
def commutatorGrowth (J : ℝ) (R k : ℕ) : ℝ :=
  (2 * J) ^ k * ∏ r ∈ Finset.range k, ((R + r + 1 : ℕ) : ℝ)
```

**theorem** `ChatgptAudit.BondLocality.commutator_growth_zero` (proof elided · prova elidida)

```lean
theorem commutator_growth_zero (J : ℝ) (R : ℕ) :
    commutatorGrowth J R 0 = 1 := …
```

**theorem** `ChatgptAudit.BondLocality.commutator_growth_succ` (proof elided · prova elidida)

```lean
theorem commutator_growth_succ (J : ℝ) (R k : ℕ) :
    commutatorGrowth J R (k + 1) =
      (2 * J * ((R + k + 1 : ℕ) : ℝ)) * commutatorGrowth J R k := …
```

**theorem** `ChatgptAudit.BondLocality.iterated_bracket_uniform_bound` (proof elided · prova elidida)

```lean
theorem iterated_bracket_uniform_bound {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (N k : ℕ) :
    ‖iteratedCutoffBracket D N A k‖ ≤ commutatorGrowth D.bound R k * ‖A‖ := …
```

### `TGLExt.BoundedPerturbationCocycle` · v350 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoundedPerturbationCocycle.lean)

**def** `ChatgptAudit.BoundedPerturbation.innerAction`

```lean
def innerAction {P : SiteProfile} (H : Operator P) (t : ℝ) (A : Operator P) : Operator P :=
  evolution H t * A * evolution H (-t)
```

**def** `ChatgptAudit.BoundedPerturbation.boundedCocycle`

```lean
def boundedCocycle {P : SiteProfile} (H V : Operator P) (t : ℝ) : Operator P :=
  evolution (H+V) t * evolution H (-t)
```

**theorem** `ChatgptAudit.BoundedPerturbation.inner_action_zero` (proof elided · prova elidida)

```lean
theorem inner_action_zero {P : SiteProfile} (H A : Operator P) :
    innerAction H 0 A = A := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.inner_action_group` (proof elided · prova elidida)

```lean
theorem inner_action_group {P : SiteProfile} (H A : Operator P) (s t : ℝ) :
    innerAction H s (innerAction H t A) = innerAction H (s+t) A := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.inner_action_norm` (proof elided · prova elidida)

```lean
theorem inner_action_norm {P : SiteProfile} (H A : Operator P)
    (hH : IsSelfAdjoint H) (t : ℝ) : ‖innerAction H t A‖ = ‖A‖ := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_zero` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_zero {P : SiteProfile} (H V : Operator P) :
    boundedCocycle H V 0 = 1 := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_no_perturbation` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_no_perturbation {P : SiteProfile} (H : Operator P) (t : ℝ) :
    boundedCocycle H 0 t = 1 := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_unitary` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_unitary {P : SiteProfile} (H V : Operator P)
    (hH : IsSelfAdjoint H) (hV : IsSelfAdjoint V) (t : ℝ) :
    boundedCocycle H V t ∈ unitary _ := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_continuous` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_continuous {P : SiteProfile} (H V : Operator P) :
    Continuous (boundedCocycle H V) := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_twisted` (proof elided · prova elidida)

> The genuine twisted law; no modular-fixed or commutation premise.

```lean
theorem bounded_cocycle_twisted {P : SiteProfile} (H V : Operator P) (s t : ℝ) :
    boundedCocycle H V (s+t) =
      boundedCocycle H V s * innerAction H s (boundedCocycle H V t) := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_derivative_explicit` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_derivative_explicit {P : SiteProfile}
    (H V : Operator P) (t : ℝ) :
    HasDerivAt (boundedCocycle H V)
      (evolution (H+V) t * (Complex.I • V) * evolution H (-t)) t := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_derivative_right` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_derivative_right {P : SiteProfile}
    (H V : Operator P) (t : ℝ) :
    HasDerivAt (boundedCocycle H V)
      (boundedCocycle H V t * innerAction H t (Complex.I • V)) t := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_generator` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_generator {P : SiteProfile} (H V : Operator P) :
    HasDerivAt (boundedCocycle H V) (Complex.I • V) 0 := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_perturbation_bound` (proof elided · prova elidida)

> Background-independent continuity with respect to a noncommuting potential.

```lean
theorem bounded_cocycle_perturbation_bound {P : SiteProfile} (H V W : Operator P)
    (hH : IsSelfAdjoint H) (hV : IsSelfAdjoint V) (hW : IsSelfAdjoint W) (t : ℝ) :
    ‖boundedCocycle H V t - boundedCocycle H W t‖ ≤ ‖V-W‖ * |t| := …
```

**theorem** `ChatgptAudit.BoundedPerturbation.bounded_cocycle_distance_from_one` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_distance_from_one {P : SiteProfile} (H V : Operator P)
    (hH : IsSelfAdjoint H) (hV : IsSelfAdjoint V) (t : ℝ) :
    ‖boundedCocycle H V t - 1‖ ≤ ‖V‖ * |t| := …
```

### `TGLExt.CanonicalCocycleDerivative` · v350 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CanonicalCocycleDerivative.lean)

**def** `ChatgptAudit.CocycleDerivative.canonicalConjugationRealLinear`

```lean
def canonicalConjugationRealLinear (P : SiteProfile) (t : ℝ) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) →L[ℝ]
      (TowerHilbert P →L[ℂ] TowerHilbert P) where
  toLinearMap := (modularConjugation P t).toAlgEquiv.toLinearMap.restrictScalars ℝ
  cont := modular_conjugation_continuous P t
```

**theorem** `ChatgptAudit.CocycleDerivative.canonical_conjugation_derivative` (proof elided · prova elidida)

```lean
theorem canonical_conjugation_derivative (P : SiteProfile) (t : ℝ)
    (u : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (d : TowerHilbert P →L[ℂ] TowerHilbert P) (h0 : HasDerivAt u d 0) :
    HasDerivAt (fun r => modularConjugation P t (u r))
      (modularConjugation P t d) 0 := …
```

**theorem** `ChatgptAudit.CocycleDerivative.canonical_cocycle_hasDerivAt` (proof elided · prova elidida)

```lean
theorem canonical_cocycle_hasDerivAt (P : SiteProfile)
    (u : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (d : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hc : ∀ s t : ℝ, u (s+t)=u s*modularConjugation P s (u t))
    (h0 : HasDerivAt u d 0) (t : ℝ) :
    HasDerivAt u (u t*modularConjugation P t d) t := …
```

**theorem** `ChatgptAudit.CocycleDerivative.canonical_cocycle_generator_equation` (proof elided · prova elidida)

```lean
theorem canonical_cocycle_generator_equation (P : SiteProfile)
    (u : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (V : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hc : ∀ s t : ℝ, u (s+t)=u s*modularConjugation P s (u t))
    (h0 : HasDerivAt u (Complex.I • V) 0) (t : ℝ) :
    HasDerivAt u (u t*(Complex.I • modularConjugation P t V)) t := …
```

**theorem** `ChatgptAudit.CocycleDerivative.canonical_cocycle_differentiable` (proof elided · prova elidida)

```lean
theorem canonical_cocycle_differentiable (P : SiteProfile)
    (u : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (d : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hc : ∀ s t : ℝ, u (s+t)=u s*modularConjugation P s (u t))
    (h0 : HasDerivAt u d 0) :
    Differentiable ℝ u := …
```

### `TGLExt.CanonicalSelectorBorn` · v350 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CanonicalSelectorBorn.lean)

**theorem** `ChatgptAudit.SelectorBorn.inscription_inner` (proof elided · prova elidida)

```lean
theorem inscription_inner (m n : ℕ) :
    inner ℂ (inscriptions m) (inscriptions n) = if m=n then 1 else 0 := …
```

**theorem** `ChatgptAudit.SelectorBorn.inscription_norm` (proof elided · prova elidida)

```lean
theorem inscription_norm (n : ℕ) : ‖inscriptions n‖ = 1 := …
```

**theorem** `ChatgptAudit.SelectorBorn.selector_first_inscription` (proof elided · prova elidida)

```lean
theorem selector_first_inscription : ialdSelector (inscriptions 0) = inscriptions 0 := …
```

**theorem** `ChatgptAudit.SelectorBorn.selector_second_inscription` (proof elided · prova elidida)

```lean
theorem selector_second_inscription : ialdSelector (inscriptions 1) = 0 := …
```

**def** `ChatgptAudit.SelectorBorn.scalarPreparation`

```lean
def scalarPreparation (a : ℝ) : ellTwo :=
  (Real.sin (encodeAngle a) : ℂ) • inscriptions 0 +
    (Real.cos (encodeAngle a) : ℂ) • inscriptions 1
```

**def** `ChatgptAudit.SelectorBorn.bornWeight`

```lean
def bornWeight (x : ellTwo) : ℝ := ‖ialdSelector x‖^2
```

**def** `ChatgptAudit.SelectorBorn.normalizedSelected`

```lean
def normalizedSelected (x : ellTwo) : ellTwo :=
  (‖ialdSelector x‖ : ℂ)⁻¹ • ialdSelector x
```

**theorem** `ChatgptAudit.SelectorBorn.scalar_preparation_selected` (proof elided · prova elidida)

```lean
theorem scalar_preparation_selected (a : ℝ) :
    ialdSelector (scalarPreparation a) =
      (Real.sin (encodeAngle a) : ℂ) • inscriptions 0 := …
```

**theorem** `ChatgptAudit.SelectorBorn.encoded_sine_positive` (proof elided · prova elidida)

```lean
theorem encoded_sine_positive (a : ℝ) : 0 < Real.sin (encodeAngle a) := …
```

**theorem** `ChatgptAudit.SelectorBorn.scalar_preparation_norm_sq` (proof elided · prova elidida)

```lean
theorem scalar_preparation_norm_sq (a : ℝ) : ‖scalarPreparation a‖^2=1 := …
```

**theorem** `ChatgptAudit.SelectorBorn.scalar_preparation_normalized` (proof elided · prova elidida)

```lean
theorem scalar_preparation_normalized (a : ℝ) : ‖scalarPreparation a‖=1 := …
```

**theorem** `ChatgptAudit.SelectorBorn.selected_scalar_norm` (proof elided · prova elidida)

```lean
theorem selected_scalar_norm (a : ℝ) :
    ‖ialdSelector (scalarPreparation a)‖=Real.sin (encodeAngle a) := …
```

**theorem** `ChatgptAudit.SelectorBorn.born_weight_encodes_scalar` (proof elided · prova elidida)

```lean
theorem born_weight_encodes_scalar (a : ℝ) :
    bornWeight (scalarPreparation a)=encodeScalar a := …
```

**theorem** `ChatgptAudit.SelectorBorn.born_weight_interior` (proof elided · prova elidida)

```lean
theorem born_weight_interior (a : ℝ) :
    0 < bornWeight (scalarPreparation a) ∧ bornWeight (scalarPreparation a) < 1 := …
```

**theorem** `ChatgptAudit.SelectorBorn.born_weight_decodes_scalar` (proof elided · prova elidida)

```lean
theorem born_weight_decodes_scalar (a : ℝ) :
    decodeScalar (bornWeight (scalarPreparation a))=a := …
```

**theorem** `ChatgptAudit.SelectorBorn.born_weight_characterizes_scalar` (proof elided · prova elidida)

```lean
theorem born_weight_characterizes_scalar (a b : ℝ) :
    bornWeight (scalarPreparation a)=bornWeight (scalarPreparation b) ↔ a=b := …
```

**theorem** `ChatgptAudit.SelectorBorn.normalized_selected_scalar_is_fixed` (proof elided · prova elidida)

```lean
theorem normalized_selected_scalar_is_fixed (a : ℝ) :
    normalizedSelected (scalarPreparation a)=inscriptions 0 := …
```

**theorem** `ChatgptAudit.SelectorBorn.normalized_selected_scalar_forgets_input` (proof elided · prova elidida)

```lean
theorem normalized_selected_scalar_forgets_input (a b : ℝ) :
    normalizedSelected (scalarPreparation a)=normalizedSelected (scalarPreparation b) := …
```

### `TGLExt.CentralScalarPhase` · v350 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CentralScalarPhase.lean)

**def** `ChatgptAudit.CentralPhase.scalarPhase`

```lean
def scalarPhase (a t : ℝ) : ℂ := Complex.exp (((-t*a : ℝ) : ℂ)*Complex.I)
```

**def** `ChatgptAudit.CentralPhase.shifted`

```lean
def shifted {P : SiteProfile} (u : ℝ → Operator P) (a t : ℝ) : Operator P :=
  scalarPhase a t • u t
```

**def** `ChatgptAudit.CentralPhase.normalizedShift`

```lean
def normalizedShift {P : SiteProfile} (u : ℝ → Operator P) (Z t : ℝ) : Operator P :=
  shifted u (Real.log Z) t
```

**theorem** `ChatgptAudit.CentralPhase.scalar_phase_zero` (proof elided · prova elidida)

```lean
theorem scalar_phase_zero (a : ℝ) : scalarPhase a 0 = 1 := …
```

**theorem** `ChatgptAudit.CentralPhase.scalar_phase_add` (proof elided · prova elidida)

```lean
theorem scalar_phase_add (a s t : ℝ) :
    scalarPhase a (s+t) = scalarPhase a s * scalarPhase a t := …
```

**theorem** `ChatgptAudit.CentralPhase.scalar_phase_star` (proof elided · prova elidida)

```lean
theorem scalar_phase_star (a t : ℝ) :
    star (scalarPhase a t) = scalarPhase a (-t) := …
```

**theorem** `ChatgptAudit.CentralPhase.scalar_phase_unitary` (proof elided · prova elidida)

```lean
theorem scalar_phase_unitary (a t : ℝ) : scalarPhase a t ∈ unitary ℂ := …
```

**theorem** `ChatgptAudit.CentralPhase.scalar_phase_continuous` (proof elided · prova elidida)

```lean
theorem scalar_phase_continuous (a : ℝ) : Continuous (scalarPhase a) := …
```

**theorem** `ChatgptAudit.CentralPhase.scalar_phase_derivative` (proof elided · prova elidida)

```lean
theorem scalar_phase_derivative (a t : ℝ) :
    HasDerivAt (scalarPhase a)
      (scalarPhase a t * (-(a : ℂ)*Complex.I)) t := …
```

**theorem** `ChatgptAudit.CentralPhase.shifted_zero` (proof elided · prova elidida)

```lean
theorem shifted_zero {P : SiteProfile} (u : ℝ → Operator P) (a : ℝ)
    (h0 : u 0 = 1) : shifted u a 0 = 1 := …
```

**theorem** `ChatgptAudit.CentralPhase.shifted_unitary` (proof elided · prova elidida)

```lean
theorem shifted_unitary {P : SiteProfile} (u : ℝ → Operator P) (a t : ℝ)
    (hu : u t ∈ unitary _) : shifted u a t ∈ unitary _ := …
```

**theorem** `ChatgptAudit.CentralPhase.shifted_continuous` (proof elided · prova elidida)

```lean
theorem shifted_continuous {P : SiteProfile} (u : ℝ → Operator P) (a : ℝ)
    (hu : Continuous u) : Continuous (shifted u a) := …
```

**theorem** `ChatgptAudit.CentralPhase.shifted_twisted` (proof elided · prova elidida)

```lean
theorem shifted_twisted (P : SiteProfile) (u : ℝ → Operator P) (a : ℝ)
    (hu : ∀ s t : ℝ, u (s+t) = u s * modularConjugation P s (u t)) (s t : ℝ) :
    shifted u a (s+t) =
      shifted u a s * modularConjugation P s (shifted u a t) := …
```

**theorem** `ChatgptAudit.CentralPhase.shifted_adjoint_action` (proof elided · prova elidida)

```lean
theorem shifted_adjoint_action {P : SiteProfile} (u : ℝ → Operator P) (a t : ℝ)
    (A : Operator P) :
    shifted u a t * A * star (shifted u a t) = u t * A * star (u t) := …
```

**theorem** `ChatgptAudit.CentralPhase.shifted_modular_action` (proof elided · prova elidida)

```lean
theorem shifted_modular_action (P : SiteProfile) (u : ℝ → Operator P)
    (a t : ℝ) (A : Operator P) :
    shifted u a t * modularConjugation P t A * star (shifted u a t) =
      u t * modularConjugation P t A * star (u t) := …
```

**theorem** `ChatgptAudit.CentralPhase.shifted_generator` (proof elided · prova elidida)

```lean
theorem shifted_generator {P : SiteProfile} (u : ℝ → Operator P)
    (V : Operator P) (a : ℝ) (h0 : u 0 = 1)
    (hd : HasDerivAt u (Complex.I • V) 0) :
    HasDerivAt (shifted u a) (Complex.I • (V-(a : ℂ) • 1)) 0 := …
```

**theorem** `ChatgptAudit.CentralPhase.shifted_generator_equation` (proof elided · prova elidida)

```lean
theorem shifted_generator_equation (P : SiteProfile) (u : ℝ → Operator P)
    (V : Operator P) (a : ℝ) (h0 : u 0 = 1)
    (hu : ∀ s t : ℝ, u (s+t) = u s * modularConjugation P s (u t))
    (hd : HasDerivAt u (Complex.I • V) 0) (t : ℝ) :
    HasDerivAt (shifted u a)
      (shifted u a t * (Complex.I • modularConjugation P t (V-(a : ℂ) • 1))) t := …
```

**theorem** `ChatgptAudit.CentralPhase.scalar_phase_log_cpow` (proof elided · prova elidida)

```lean
theorem scalar_phase_log_cpow (Z : ℝ) (hZ : 0 < Z) (t : ℝ) :
    scalarPhase (Real.log Z) t = (Z : ℂ)^(-(t : ℂ)*Complex.I) := …
```

**theorem** `ChatgptAudit.CentralPhase.normalized_shift_formula` (proof elided · prova elidida)

```lean
theorem normalized_shift_formula {P : SiteProfile} (u : ℝ → Operator P)
    (Z : ℝ) (hZ : 0 < Z) (t : ℝ) :
    normalizedShift u Z t = (Z : ℂ)^(-(t : ℂ)*Complex.I) • u t := …
```

**theorem** `ChatgptAudit.CentralPhase.normalized_shift_generator` (proof elided · prova elidida)

```lean
theorem normalized_shift_generator {P : SiteProfile} (u : ℝ → Operator P)
    (V : Operator P) (Z : ℝ) (h0 : u 0 = 1)
    (hd : HasDerivAt u (Complex.I • V) 0) :
    HasDerivAt (normalizedShift u Z)
      (Complex.I • (V-(Real.log Z : ℂ) • 1)) 0 := …
```

**theorem** `ChatgptAudit.CentralPhase.normalized_shift_modular_action` (proof elided · prova elidida)

```lean
theorem normalized_shift_modular_action (P : SiteProfile) (u : ℝ → Operator P)
    (Z t : ℝ) (A : Operator P) :
    normalizedShift u Z t * modularConjugation P t A * star (normalizedShift u Z t) =
      u t * modularConjugation P t A * star (u t) := …
```

### `TGLExt.CharacterPrefixStability` · v350 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CharacterPrefixStability.lean)

**def** `ChatgptAudit.CharacterPrecision.SamePrefix`

> Agreement of the first N encoded bits. No field topology is implied.

```lean
def SamePrefix (u v : ℕ → Bool) (N : ℕ) : Prop := ∀ n, n < N → u n = v n
```

**def** `ChatgptAudit.CharacterPrecision.siteGap`

> The strict gap between a digit and all subsequent digits.

```lean
def siteGap (t : ℝ) (n : ℕ) : ℝ :=
  geometricContrast t n - ∑' k, geometricContrast t (n + 1 + k)
```

**def** `ChatgptAudit.CharacterPrecision.prefixGap`

> For N >= 1, the minimum of the first N digit gaps; N=0 uses the first gap.

```lean
def prefixGap (t : ℝ) : ℕ → ℝ
  | 0 => siteGap t 0
  | N + 1 => min (prefixGap t N) (siteGap t N)
```

**theorem** `ChatgptAudit.CharacterPrecision.site_gap_positive` (proof elided · prova elidida)

```lean
theorem site_gap_positive {t : ℝ} (ht : t ≠ 0) (n : ℕ) :
    0 < siteGap t n := …
```

**theorem** `ChatgptAudit.CharacterPrecision.prefix_gap_positive` (proof elided · prova elidida)

```lean
theorem prefix_gap_positive {t : ℝ} (ht : t ≠ 0) (N : ℕ) :
    0 < prefixGap t N := …
```

**theorem** `ChatgptAudit.CharacterPrecision.prefix_gap_le_site_gap` (proof elided · prova elidida)

```lean
theorem prefix_gap_le_site_gap (t : ℝ) (N n : ℕ) (hn : n < N) :
    prefixGap t N ≤ siteGap t n := …
```

**theorem** `ChatgptAudit.CharacterPrecision.binary_code_split_before` (proof elided · prova elidida)

```lean
theorem binary_code_split_before {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (hs : Summable a) (u : ℕ → Bool) (N : ℕ) :
    binaryCode a u = (∑ n ∈ Finset.range N, digitTerm a u n) +
      ∑' k, digitTerm a u (N + k) := …
```

**theorem** `ChatgptAudit.CharacterPrecision.binary_code_prefix_error` (proof elided · prova elidida)

```lean
theorem binary_code_prefix_error {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (hs : Summable a) (u v : ℕ → Bool) (N : ℕ) (hp : SamePrefix u v N) :
    |binaryCode a u - binaryCode a v| ≤ ∑' k, a (N + k) := …
```

**theorem** `ChatgptAudit.CharacterPrecision.reading_difference_eq_code_difference` (proof elided · prova elidida)

```lean
theorem reading_difference_eq_code_difference (t : ℝ) (u v : ℕ → Bool) :
    |geometricLogReading t u - geometricLogReading t v| =
      |binaryCode (geometricContrast t) u - binaryCode (geometricContrast t) v| := …
```

**theorem** `ChatgptAudit.CharacterPrecision.contrast_tail_explicit_bound` (proof elided · prova elidida)

```lean
theorem contrast_tail_explicit_bound (t : ℝ) (N : ℕ) :
    (∑' k, geometricContrast t (N + k)) ≤ regularParameter t / 2 * (1 / 2 : ℝ) ^ N := …
```

**theorem** `ChatgptAudit.CharacterPrecision.geometric_reading_prefix_error_bound` (proof elided · prova elidida)

```lean
theorem geometric_reading_prefix_error_bound (t : ℝ) (u v : ℕ → Bool)
    (N : ℕ) (hp : SamePrefix u v N) :
    |geometricLogReading t u - geometricLogReading t v| ≤
      regularParameter t / 2 * (1 / 2 : ℝ) ^ N := …
```

**theorem** `ChatgptAudit.CharacterPrecision.oriented_first_difference_gap` (proof elided · prova elidida)

```lean
theorem oriented_first_difference_gap (t : ℝ) (u v : ℕ → Bool) (n : ℕ)
    (hp : SamePrefix u v n) (hu : u n = false) (hv : v n = true) :
    siteGap t n ≤ binaryCode (geometricContrast t) v - binaryCode (geometricContrast t) u := …
```

**theorem** `ChatgptAudit.CharacterPrecision.first_difference_reading_gap` (proof elided · prova elidida)

```lean
theorem first_difference_reading_gap (t : ℝ) (u v : ℕ → Bool) (n : ℕ)
    (hp : SamePrefix u v n) (hne : u n ≠ v n) :
    siteGap t n ≤ |geometricLogReading t u - geometricLogReading t v| := …
```

**theorem** `ChatgptAudit.CharacterPrecision.near_readings_have_same_prefix` (proof elided · prova elidida)

```lean
theorem near_readings_have_same_prefix (t : ℝ) (u v : ℕ → Bool) (N : ℕ)
    (hclose : |geometricLogReading t u - geometricLogReading t v| < prefixGap t N) :
    SamePrefix u v N := …
```

**theorem** `ChatgptAudit.CharacterPrecision.noisy_candidates_have_same_prefix` (proof elided · prova elidida)

```lean
theorem noisy_candidates_have_same_prefix (t z error : ℝ) (u v : ℕ → Bool) (N : ℕ)
    (hu : |geometricLogReading t u - z| ≤ error)
    (hv : |geometricLogReading t v - z| ≤ error)
    (hresolution : 2 * error < prefixGap t N) : SamePrefix u v N := …
```

**theorem** `ChatgptAudit.CharacterPrecision.record_character_prefix_error_bound` (proof elided · prova elidida)

```lean
theorem record_character_prefix_error_bound {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (R S : GravitationalResponseRecord U) (N : ℕ)
    (hp : SamePrefix (recordBits R) (recordBits S) N) :
    |recordCharacter t R - recordCharacter t S| ≤
      regularParameter t / 2 * (1 / 2 : ℝ) ^ N := …
```

**theorem** `ChatgptAudit.CharacterPrecision.near_record_characters_have_same_prefix` (proof elided · prova elidida)

```lean
theorem near_record_characters_have_same_prefix {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (R S : GravitationalResponseRecord U) (N : ℕ)
    (hclose : |recordCharacter t R - recordCharacter t S| < prefixGap t N) :
    SamePrefix (recordBits R) (recordBits S) N := …
```

**theorem** `ChatgptAudit.CharacterPrecision.near_record_characters_same_rational_cut` (proof elided · prova elidida)

```lean
theorem near_record_characters_same_rational_cut {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (R S : GravitationalResponseRecord U) (N n : ℕ) (k : RecordComponent) (q : ℚ)
    (hindex : Encodable.encode (n, k, q) < N)
    (hclose : |recordCharacter t R - recordCharacter t S| < prefixGap t N) :
    (recordValue R (TopologicalSpace.denseSeq U n) k < (q : ℝ) ↔
      recordValue S (TopologicalSpace.denseSeq U n) k < (q : ℝ)) := …
```

### `TGLExt.CocycleNormLimit` · v350 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CocycleNormLimit.lean)

**structure** `ChatgptAudit.CocycleLimit.CocycleApproximation`

> Finite certificates are input; a limiting cocycle is not a field of this record.

```lean
structure CocycleApproximation (P : SiteProfile) where
  cutoff : ℕ → ℝ → InteractionOperator P
  error : ℕ → ℝ
  error_nonnegative : ∀ N, 0≤error N
  error_tendsto : Tendsto error atTop (𝓝 0)
  difference_bound : ∀ N M t, ‖cutoff N t-cutoff M t‖≤|t| *error (min N M)
  cutoff_continuous : ∀ N, Continuous (cutoff N)
  cutoff_unitary : ∀ N t, cutoff N t∈unitary _
  cutoff_factor : ∀ N t, cutoff N t∈theFactorObject P
  cutoff_twisted : ∀ N s t,
    cutoff N (s+t)=cutoff N s*modularConjugation P s (cutoff N t)
```

**theorem** `ChatgptAudit.CocycleLimit.cutoff_cauchy` (proof elided · prova elidida)

```lean
theorem cutoff_cauchy {P : SiteProfile} (D : CocycleApproximation P) (t : ℝ) :
    CauchySeq (fun N => D.cutoff N t) := …
```

**theorem** `ChatgptAudit.CocycleLimit.cutoff_limit_exists` (proof elided · prova elidida)

```lean
theorem cutoff_limit_exists {P : SiteProfile} (D : CocycleApproximation P) (t : ℝ) :
    ∃ A : InteractionOperator P, Tendsto (fun N => D.cutoff N t) atTop (𝓝 A) := …
```

**def** `ChatgptAudit.CocycleLimit.limitCocycle`

```lean
def limitCocycle {P : SiteProfile} (D : CocycleApproximation P) (t : ℝ) :
    InteractionOperator P := Classical.choose (cutoff_limit_exists D t)
```

**theorem** `ChatgptAudit.CocycleLimit.cutoff_tendsto_limit` (proof elided · prova elidida)

```lean
theorem cutoff_tendsto_limit {P : SiteProfile} (D : CocycleApproximation P) (t : ℝ) :
    Tendsto (fun N => D.cutoff N t) atTop (𝓝 (limitCocycle D t)) := …
```

**theorem** `ChatgptAudit.CocycleLimit.limit_cocycle_unique` (proof elided · prova elidida)

```lean
theorem limit_cocycle_unique {P : SiteProfile} (D : CocycleApproximation P)
    (v : ℝ → InteractionOperator P)
    (hv : ∀ t, Tendsto (fun N => D.cutoff N t) atTop (𝓝 (v t))) :
    v=limitCocycle D := …
```

**theorem** `ChatgptAudit.CocycleLimit.limit_cutoff_bound` (proof elided · prova elidida)

```lean
theorem limit_cutoff_bound {P : SiteProfile} (D : CocycleApproximation P) (N : ℕ) (t : ℝ) :
    ‖limitCocycle D t-D.cutoff N t‖≤|t| *D.error N := …
```

**theorem** `ChatgptAudit.CocycleLimit.limit_uniform_error` (proof elided · prova elidida)

```lean
theorem limit_uniform_error {P : SiteProfile} (D : CocycleApproximation P)
    (T : ℝ) (hT : 0≤T) (ε : ℝ) (hε : 0<ε) :
    ∃ N : ℕ, ∀ n≥N, ∀ t : ℝ, |t|≤T →
      ‖limitCocycle D t-D.cutoff n t‖<ε := …
```

**theorem** `ChatgptAudit.CocycleLimit.cutoff_uniform_on_bounded` (proof elided · prova elidida)

```lean
theorem cutoff_uniform_on_bounded {P : SiteProfile} (D : CocycleApproximation P)
    (K : Set ℝ) (T : ℝ) (hT : 0≤T) (hK : ∀ t∈K, |t|≤T) :
    TendstoUniformlyOn D.cutoff (limitCocycle D) atTop K := …
```

**theorem** `ChatgptAudit.CocycleLimit.cutoff_uniform_on_compact` (proof elided · prova elidida)

```lean
theorem cutoff_uniform_on_compact {P : SiteProfile} (D : CocycleApproximation P)
    (K : Set ℝ) (hK : IsCompact K) :
    TendstoUniformlyOn D.cutoff (limitCocycle D) atTop K := …
```

**theorem** `ChatgptAudit.CocycleLimit.cutoff_locally_uniform` (proof elided · prova elidida)

```lean
theorem cutoff_locally_uniform {P : SiteProfile} (D : CocycleApproximation P) :
    TendstoLocallyUniformly D.cutoff (limitCocycle D) atTop := …
```

**theorem** `ChatgptAudit.CocycleLimit.limit_cocycle_continuous` (proof elided · prova elidida)

```lean
theorem limit_cocycle_continuous {P : SiteProfile} (D : CocycleApproximation P) :
    Continuous (limitCocycle D) := …
```

**theorem** `ChatgptAudit.CocycleLimit.limit_cocycle_unitary` (proof elided · prova elidida)

```lean
theorem limit_cocycle_unitary {P : SiteProfile} (D : CocycleApproximation P) (t : ℝ) :
    limitCocycle D t∈unitary _ := …
```

**theorem** `ChatgptAudit.CocycleLimit.limit_cocycle_factor` (proof elided · prova elidida)

```lean
theorem limit_cocycle_factor {P : SiteProfile} (D : CocycleApproximation P) (t : ℝ) :
    limitCocycle D t∈theFactorObject P := …
```

**theorem** `ChatgptAudit.CocycleLimit.limit_cocycle_twisted` (proof elided · prova elidida)

```lean
theorem limit_cocycle_twisted {P : SiteProfile} (D : CocycleApproximation P) (s t : ℝ) :
    limitCocycle D (s+t)=
      limitCocycle D s*modularConjugation P s (limitCocycle D t) := …
```

**theorem** `ChatgptAudit.CocycleLimit.finite_cocycle_zero` (proof elided · prova elidida)

```lean
theorem finite_cocycle_zero {P : SiteProfile} (D : CocycleApproximation P) (N : ℕ) :
    D.cutoff N 0=1 := …
```

**theorem** `ChatgptAudit.CocycleLimit.limit_cocycle_zero` (proof elided · prova elidida)

```lean
theorem limit_cocycle_zero {P : SiteProfile} (D : CocycleApproximation P) :
    limitCocycle D 0=1 := …
```

### `TGLExt.ConeVolumeReconstruction` · v350 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConeVolumeReconstruction.lean)

**def** `ChatgptAudit.ConeVolume.metricVolumeDensity`

> Coordinate volume density; its change of chart is not asserted here.

```lean
def metricVolumeDensity (g : Tensor4) : ℝ := Real.sqrt |g.det|
```

**theorem** `ChatgptAudit.ConeVolume.tensor_quad_smul` (proof elided · prova elidida)

```lean
theorem tensor_quad_smul (c : ℝ) (g : Tensor4) (v : SpacetimeVector) :
    tensorQuad (c • g) v = c * tensorQuad g v := …
```

**theorem** `ChatgptAudit.ConeVolume.positive_fourth_power_one` (proof elided · prova elidida)

```lean
theorem positive_fourth_power_one (c : ℝ) (hc : 0 < c) (hp : c^4 = 1) : c = 1 := …
```

**theorem** `ChatgptAudit.ConeVolume.common_positive_null_cone_proportional` (proof elided · prova elidida)

> Null directions first force conformality; a common positive direction fixes its sign.

```lean
theorem common_positive_null_cone_proportional
    (A g : Tensor4) (hA : Aᵀ = A) (hg : LorentzByCongruence g)
    (hcone : ∀ v, tensorQuad g v = 0 → tensorQuad A v = 0)
    (u : SpacetimeVector) (hgu : 0 < tensorQuad g u) (hAu : 0 < tensorQuad A u) :
    ∃ c : ℝ, 0 < c ∧ A = c • g := …
```

**theorem** `ChatgptAudit.ConeVolume.same_null_cone_determinant_and_sign` (proof elided · prova elidida)

> Equality of the signed determinant is a useful intermediate normalization.

```lean
theorem same_null_cone_determinant_and_sign
    (A g : Tensor4) (hA : Aᵀ = A) (hg : LorentzByCongruence g)
    (hcone : ∀ v, tensorQuad g v = 0 → tensorQuad A v = 0)
    (hdet : A.det = g.det) (hne : g.det ≠ 0)
    (u : SpacetimeVector) (hgu : 0 < tensorQuad g u) (hAu : 0 < tensorQuad A u) :
    A = g := …
```

**theorem** `ChatgptAudit.ConeVolume.equal_volume_density_absolute_determinant` (proof elided · prova elidida)

> Equal nonnegative volume densities determine equal absolute determinants.

```lean
theorem equal_volume_density_absolute_determinant (A g : Tensor4)
    (hv : metricVolumeDensity A = metricVolumeDensity g) : |A.det| = |g.det| := …
```

**theorem** `ChatgptAudit.ConeVolume.same_null_cone_volume_and_sign` (proof elided · prova elidida)

> Pointwise uniqueness for arbitrary Lorentzian metrics, without a metric ansatz.
> The causal origin of the cone and the origin of the volume reading remain inputs.

```lean
theorem same_null_cone_volume_and_sign
    (A g : Tensor4) (hA : Aᵀ = A) (hg : LorentzByCongruence g)
    (hcone : ∀ v, tensorQuad g v = 0 → tensorQuad A v = 0)
    (hvolume : metricVolumeDensity A = metricVolumeDensity g) (hne : g.det ≠ 0)
    (u : SpacetimeVector) (hgu : 0 < tensorQuad g u) (hAu : 0 < tensorQuad A u) :
    A = g := …
```

**structure** `ChatgptAudit.ConeVolume.ConeVolumeRecord`

> A mathematical record schema, not a construction of physical observables.

```lean
structure ConeVolumeRecord where
  nullDirections : Set SpacetimeVector
  density : ℝ
  positiveDirection : SpacetimeVector
```

**def** `ChatgptAudit.ConeVolume.RealizesConeVolume`

> A candidate metric realizes the recorded cone, volume and sign convention.

```lean
def RealizesConeVolume (R : ConeVolumeRecord) (g : Tensor4) : Prop :=
  gᵀ = g ∧ LorentzByCongruence g ∧ g.det ≠ 0 ∧
  (∀ v, v ∈ R.nullDirections ↔ tensorQuad g v = 0) ∧
  metricVolumeDensity g = R.density ∧ 0 < tensorQuad g R.positiveDirection
```

**theorem** `ChatgptAudit.ConeVolume.cone_volume_record_unique` (proof elided · prova elidida)

> At most one metric realizes a record; existence is a separate obligation.

```lean
theorem cone_volume_record_unique (R : ConeVolumeRecord) (A g : Tensor4)
    (hA : RealizesConeVolume R A) (hg : RealizesConeVolume R g) : A = g := …
```

**theorem** `ChatgptAudit.ConeVolume.cone_volume_field_unique` (proof elided · prova elidida)

> Field uniqueness is pointwise on any coordinate domain; no constant factor is assumed.

```lean
theorem cone_volume_field_unique {X : Type} (R : X → ConeVolumeRecord)
    (A g : X → Tensor4)
    (hA : ∀ x, RealizesConeVolume (R x) (A x))
    (hg : ∀ x, RealizesConeVolume (R x) (g x)) : A = g := …
```

**theorem** `ChatgptAudit.ConeVolume.nonzero_rescaling_preserves_null_cone` (proof elided · prova elidida)

> Rescaling preserves all null directions if its factor is nonzero.

```lean
theorem nonzero_rescaling_preserves_null_cone (g : Tensor4) (c : ℝ) (hc : c ≠ 0)
    (v : SpacetimeVector) : tensorQuad (c • g) v = 0 ↔ tensorQuad g v = 0 := …
```

**theorem** `ChatgptAudit.ConeVolume.volume_omission_control` (proof elided · prova elidida)

> Without volume normalization, a positive rescaling preserves the cone and sign.

```lean
theorem volume_omission_control :
    (∀ v, tensorQuad ((2:ℝ) • eta4) v = 0 ↔ tensorQuad eta4 v = 0) ∧
    0 < tensorQuad eta4 (![1,0,0,0] : SpacetimeVector) ∧
    0 < tensorQuad ((2:ℝ) • eta4) (![1,0,0,0] : SpacetimeVector) ∧
    (2:ℝ) • eta4 ≠ eta4 := …
```

**theorem** `ChatgptAudit.ConeVolume.sign_reversal_volume` (proof elided · prova elidida)

> Reversing the metric sign preserves the volume in dimension four.

```lean
theorem sign_reversal_volume (g : Tensor4) :
    metricVolumeDensity ((-1:ℝ) • g) = metricVolumeDensity g := …
```

**theorem** `ChatgptAudit.ConeVolume.sign_omission_control` (proof elided · prova elidida)

> Without a sign convention, cone and volume cannot distinguish g from -g.

```lean
theorem sign_omission_control :
    (∀ v, tensorQuad ((-1:ℝ) • eta4) v = 0 ↔ tensorQuad eta4 v = 0) ∧
    metricVolumeDensity ((-1:ℝ) • eta4) = metricVolumeDensity eta4 ∧
    (-1:ℝ) • eta4 ≠ eta4 := …
```

### `TGLExt.CurvatureNonlinearVariation` · v350 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CurvatureNonlinearVariation.lean)

**def** `ChatgptAudit.CurvedConnection.affineConnection`

```lean
def affineConnection (Gamma C : ConnectionField4) (t : ℝ) : ConnectionField4 :=
  fun x i => Gamma x i + t • C x i
```

**def** `ChatgptAudit.CurvedConnection.curvatureVariation`

```lean
def curvatureVariation (Gamma C : ConnectionField4) (x : Coordinate4)
    (i j : Fin 4) : Tensor4 :=
  connectionFirstJet C x i j - connectionFirstJet C x j i +
    Gamma x i * C x j + C x i * Gamma x j -
    Gamma x j * C x i - C x j * Gamma x i
```

**def** `ChatgptAudit.CurvedConnection.curvatureQuadratic`

```lean
def curvatureQuadratic (C : ConnectionField4) (x : Coordinate4)
    (i j : Fin 4) : Tensor4 := C x i * C x j - C x j * C x i
```

**def** `ChatgptAudit.CurvedConnection.ricciVariation`

```lean
def ricciVariation (Gamma C : ConnectionField4) (x : Coordinate4) : Tensor4 :=
  fun b j => ∑ a, curvatureVariation Gamma C x a j a b
```

**def** `ChatgptAudit.CurvedConnection.ricciQuadratic`

```lean
def ricciQuadratic (C : ConnectionField4) (x : Coordinate4) : Tensor4 :=
  fun b j => ∑ a, curvatureQuadratic C x a j a b
```

**def** `ChatgptAudit.CurvedConnection.connectionGaugeDirection`

```lean
def connectionGaugeDirection (Gamma : ConnectionField4) (B : TensorField4) :
    ConnectionField4 := fun x i => mixedCovariantDerivative Gamma B x i
```

**theorem** `ChatgptAudit.CurvedConnection.affine_connection_smooth` (proof elided · prova elidida)

```lean
theorem affine_connection_smooth (U : Set Coordinate4) (Gamma C : ConnectionField4)
    (hG : SmoothConnectionOn U Gamma) (hC : SmoothConnectionOn U C) (t : ℝ) :
    SmoothConnectionOn U (affineConnection Gamma C t) := …
```

**theorem** `ChatgptAudit.CurvedConnection.affine_connection_first_jet` (proof elided · prova elidida)

```lean
theorem affine_connection_first_jet (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (hC : SmoothConnectionOn U C) (x : Coordinate4) (hx : x∈U)
    (t : ℝ) (i j : Fin 4) :
    connectionFirstJet (affineConnection Gamma C t) x i j =
      connectionFirstJet Gamma x i j + t • connectionFirstJet C x i j := …
```

**theorem** `ChatgptAudit.CurvedConnection.curvature_exact_expansion` (proof elided · prova elidida)

```lean
theorem curvature_exact_expansion (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (hC : SmoothConnectionOn U C) (x : Coordinate4) (hx : x∈U)
    (t : ℝ) (i j : Fin 4) :
    coordinateCurvature (affineConnection Gamma C t) x i j =
      coordinateCurvature Gamma x i j +
        t • curvatureVariation Gamma C x i j + t^2 • curvatureQuadratic C x i j := …
```

**theorem** `ChatgptAudit.CurvedConnection.curvature_exact_remainder` (proof elided · prova elidida)

```lean
theorem curvature_exact_remainder (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (hC : SmoothConnectionOn U C) (x : Coordinate4) (hx : x∈U)
    (t : ℝ) (i j : Fin 4) :
    coordinateCurvature (affineConnection Gamma C t) x i j -
      coordinateCurvature Gamma x i j - t • curvatureVariation Gamma C x i j =
        t^2 • curvatureQuadratic C x i j := …
```

**theorem** `ChatgptAudit.CurvedConnection.curvature_parameter_derivative` (proof elided · prova elidida)

```lean
theorem curvature_parameter_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (hC : SmoothConnectionOn U C) (x : Coordinate4) (hx : x∈U)
    (t : ℝ) (i j a b : Fin 4) :
    HasDerivAt (fun s => coordinateCurvature (affineConnection Gamma C s) x i j a b)
      (curvatureVariation Gamma C x i j a b +
        2*t*curvatureQuadratic C x i j a b) t := …
```

**theorem** `ChatgptAudit.CurvedConnection.curvature_first_variation` (proof elided · prova elidida)

```lean
theorem curvature_first_variation (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (hC : SmoothConnectionOn U C) (x : Coordinate4) (hx : x∈U)
    (i j a b : Fin 4) :
    HasDerivAt (fun s => coordinateCurvature (affineConnection Gamma C s) x i j a b)
      (curvatureVariation Gamma C x i j a b) 0 := …
```

**theorem** `ChatgptAudit.CurvedConnection.ricci_exact_expansion` (proof elided · prova elidida)

```lean
theorem ricci_exact_expansion (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (hC : SmoothConnectionOn U C) (x : Coordinate4) (hx : x∈U) (t : ℝ) :
    coordinateRicci (affineConnection Gamma C t) x =
      coordinateRicci Gamma x + t • ricciVariation Gamma C x + t^2 • ricciQuadratic C x := …
```

**theorem** `ChatgptAudit.CurvedConnection.ricci_first_variation` (proof elided · prova elidida)

```lean
theorem ricci_first_variation (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (hC : SmoothConnectionOn U C) (x : Coordinate4) (hx : x∈U) (b j : Fin 4) :
    HasDerivAt (fun t => coordinateRicci (affineConnection Gamma C t) x b j)
      (ricciVariation Gamma C x b j) 0 := …
```

**theorem** `ChatgptAudit.CurvedConnection.gauge_direction_smooth` (proof elided · prova elidida)

```lean
theorem gauge_direction_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (B : TensorField4)
    (hG : SmoothConnectionOn U Gamma) (hB : SmoothMatrixOn U B) :
    SmoothConnectionOn U (connectionGaugeDirection Gamma B) := …
```

**theorem** `ChatgptAudit.CurvedConnection.gauge_direction_first_jet` (proof elided · prova elidida)

```lean
theorem gauge_direction_first_jet (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (B : TensorField4)
    (hG : SmoothConnectionOn U Gamma) (hB : SmoothMatrixOn U B)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    connectionFirstJet (connectionGaugeDirection Gamma B) x i j =
      tensorFieldJet (fun y => tensorFieldJet B y j) x i +
        connectionFirstJet Gamma x i j * B x + Gamma x j * tensorFieldJet B x i -
        tensorFieldJet B x i * Gamma x j - B x * connectionFirstJet Gamma x i j := …
```

**theorem** `ChatgptAudit.CurvedConnection.curvature_gauge_variation` (proof elided · prova elidida)

```lean
theorem curvature_gauge_variation (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (B : TensorField4)
    (hG : SmoothConnectionOn U Gamma) (hB : SmoothMatrixOn U B)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    curvatureVariation Gamma (connectionGaugeDirection Gamma B) x i j =
      coordinateCurvature Gamma x i j * B x - B x * coordinateCurvature Gamma x i j := …
```

**theorem** `ChatgptAudit.CurvedConnection.curvature_gauge_derivative` (proof elided · prova elidida)

```lean
theorem curvature_gauge_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (B : TensorField4)
    (hG : SmoothConnectionOn U Gamma) (hB : SmoothMatrixOn U B)
    (x : Coordinate4) (hx : x∈U) (i j a b : Fin 4) :
    HasDerivAt
      (fun t => coordinateCurvature (affineConnection Gamma (connectionGaugeDirection Gamma B) t) x i j a b)
      ((coordinateCurvature Gamma x i j * B x - B x * coordinateCurvature Gamma x i j) a b) 0 := …
```

**theorem** `ChatgptAudit.CurvedConnection.curvature_gauge_trace_zero` (proof elided · prova elidida)

```lean
theorem curvature_gauge_trace_zero (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (B : TensorField4)
    (hG : SmoothConnectionOn U Gamma) (hB : SmoothMatrixOn U B)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    Matrix.trace (curvatureVariation Gamma (connectionGaugeDirection Gamma B) x i j) = 0 := …
```

**theorem** `ChatgptAudit.CurvedConnection.flat_curvature_gauge_variation_zero` (proof elided · prova elidida)

```lean
theorem flat_curvature_gauge_variation_zero (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (B : TensorField4)
    (hG : SmoothConnectionOn U Gamma) (hB : SmoothMatrixOn U B)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4)
    (hflat : coordinateCurvature Gamma x i j = 0) :
    curvatureVariation Gamma (connectionGaugeDirection Gamma B) x i j = 0 := …
```

**theorem** `ChatgptAudit.CurvedConnection.constant_connection_curvature` (proof elided · prova elidida)

> Constant matrix connections can have nonzero curvature through their commutator.

```lean
theorem constant_connection_curvature (G : ConnectionMatrix4) (x : Coordinate4) (i j : Fin 4) :
    coordinateCurvature (fun _ => G) x i j = G i * G j - G j * G i := …
```

**theorem** `ChatgptAudit.CurvedConnection.nonzero_quadratic_control` (proof elided · prova elidida)

> The quadratic term is nonzero for an explicit connection direction.

```lean
theorem nonzero_quadratic_control :
    curvatureQuadratic
      (fun _ i => if i=0 then Matrix.single 0 1 (1:ℝ) else Matrix.single 1 0 (1:ℝ))
      0 0 1 0 0 = 1 := …
```

**theorem** `ChatgptAudit.CurvedConnection.nonzero_curved_gauge_control` (proof elided · prova elidida)

> Even a constant curved background need not have zero infinitesimal gauge variation.

```lean
theorem nonzero_curved_gauge_control :
    ∃ (Gamma : ConnectionField4) (B : TensorField4),
      SmoothConnectionOn univ Gamma ∧ SmoothMatrixOn univ B ∧
        curvatureVariation Gamma (connectionGaugeDirection Gamma B) 0 0 1 0 1 = -1 := …
```

**theorem** `ChatgptAudit.CurvedConnection.curvature_variation_covariant_exterior` (proof elided · prova elidida)

> The first variation is the covariant exterior derivative of the connection direction.

```lean
theorem curvature_variation_covariant_exterior (Gamma C : ConnectionField4)
    (x : Coordinate4) (i j : Fin 4) :
    curvatureVariation Gamma C x i j =
      mixedCovariantDerivative Gamma (fun y => C y j) x i -
        mixedCovariantDerivative Gamma (fun y => C y i) x j := …
```

**theorem** `ChatgptAudit.CurvedConnection.ricci_gauge_variation` (proof elided · prova elidida)

> Ricci contracts a base and a vector index; it is not the matrix trace used above.

```lean
theorem ricci_gauge_variation (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (B : TensorField4)
    (hG : SmoothConnectionOn U Gamma) (hB : SmoothMatrixOn U B)
    (x : Coordinate4) (hx : x∈U) (b j : Fin 4) :
    ricciVariation Gamma (connectionGaugeDirection Gamma B) x b j =
      ∑ a, (coordinateCurvature Gamma x a j * B x -
        B x * coordinateCurvature Gamma x a j) a b := …
```

### `TGLExt.DerivativeFromLinearCutoffError` · v350 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DerivativeFromLinearCutoffError.lean)

**theorem** `ChatgptAudit.CutoffDerivative.slope_norm_error_le` (proof elided · prova elidida)

```lean
theorem slope_norm_error_le (f g : ℝ → E) (e : ℝ) (he : 0 ≤ e)
    (hzero : g 0 = f 0) (hbound : ∀ t : ℝ, ‖f t-g t‖ ≤ |t| * e) (t : ℝ) :
    ‖slope f 0 t-slope g 0 t‖ ≤ e := …
```

**theorem** `ChatgptAudit.CutoffDerivative.hasDerivAt_of_linear_cutoff_error` (proof elided · prova elidida)

```lean
theorem hasDerivAt_of_linear_cutoff_error
    (f : ℝ → E) (fN : ℕ → ℝ → E) (dN : ℕ → E) (d : E) (e : ℕ → ℝ)
    (hzero : ∀ N, fN N 0=f 0)
    (hderiv : ∀ N, HasDerivAt (fN N) (dN N) 0)
    (hd : Tendsto dN atTop (𝓝 d))
    (he : ∀ N, 0≤e N) (he0 : Tendsto e atTop (𝓝 0))
    (hbound : ∀ N t, ‖f t-fN N t‖≤ |t| * e N) :
    HasDerivAt f d 0 := …
```

**theorem** `ChatgptAudit.CutoffDerivative.cutoff_base_value_eq` (proof elided · prova elidida)

```lean
theorem cutoff_base_value_eq (f : ℝ → E) (fN : ℕ → ℝ → E) (e : ℕ → ℝ)
    (hbound : ∀ N t, ‖f t-fN N t‖≤ |t| * e N) (N : ℕ) :
    fN N 0=f 0 := …
```

**theorem** `ChatgptAudit.CutoffDerivative.hasDerivAt_of_linear_cutoff_error_auto_base` (proof elided · prova elidida)

```lean
theorem hasDerivAt_of_linear_cutoff_error_auto_base
    (f : ℝ → E) (fN : ℕ → ℝ → E) (dN : ℕ → E) (d : E) (e : ℕ → ℝ)
    (hderiv : ∀ N, HasDerivAt (fN N) (dN N) 0)
    (hd : Tendsto dN atTop (𝓝 d))
    (he : ∀ N, 0≤e N) (he0 : Tendsto e atTop (𝓝 0))
    (hbound : ∀ N t, ‖f t-fN N t‖≤ |t| * e N) :
    HasDerivAt f d 0 := …
```

### `TGLExt.EulerMetricPullback` · v350 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EulerMetricPullback.lean)

**def** `ChatgptAudit.EulerPullback.eulerMap`

```lean
def eulerMap (V : VectorField4) (t : ℝ) (x : Coordinate4) : Coordinate4 :=
  x + t • V x
```

**def** `ChatgptAudit.EulerPullback.eulerJacobian`

```lean
def eulerJacobian (V : VectorField4) (t : ℝ) (x : Coordinate4) : Tensor4 :=
  1 + t • vectorJacobian V x
```

**def** `ChatgptAudit.EulerPullback.eulerMetricPullback`

```lean
def eulerMetricPullback (g : TensorField4) (V : VectorField4) (t : ℝ)
    (x : Coordinate4) : Tensor4 :=
  (eulerJacobian V t x)ᵀ * g (eulerMap V t x) * eulerJacobian V t x
```

**theorem** `ChatgptAudit.EulerPullback.euler_map_zero` (proof elided · prova elidida)

```lean
theorem euler_map_zero (V : VectorField4) (x : Coordinate4) : eulerMap V 0 x = x := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_jacobian_zero` (proof elided · prova elidida)

```lean
theorem euler_jacobian_zero (V : VectorField4) (x : Coordinate4) :
    eulerJacobian V 0 x = 1 := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_pullback_zero` (proof elided · prova elidida)

```lean
theorem euler_pullback_zero (g : TensorField4) (V : VectorField4) (x : Coordinate4) :
    eulerMetricPullback g V 0 x = g x := …
```

**theorem** `ChatgptAudit.EulerPullback.vector_fderiv_is_jacobian` (proof elided · prova elidida)

```lean
theorem vector_fderiv_is_jacobian (V : VectorField4) (x : Coordinate4)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x) :
    fderiv ℝ V x = boostMatrixAction (vectorJacobian V x) := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_map_hasFDerivAt` (proof elided · prova elidida)

```lean
theorem euler_map_hasFDerivAt (V : VectorField4) (x : Coordinate4) (t : ℝ)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x) :
    HasFDerivAt (eulerMap V t) (boostMatrixAction (eulerJacobian V t x)) x := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_jacobian_is_spatial_derivative` (proof elided · prova elidida)

```lean
theorem euler_jacobian_is_spatial_derivative (V : VectorField4) (x : Coordinate4)
    (t : ℝ) (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x) :
    vectorJacobian (eulerMap V t) x = eulerJacobian V t x := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_map_hasDerivAt` (proof elided · prova elidida)

```lean
theorem euler_map_hasDerivAt (V : VectorField4) (x : Coordinate4) (t : ℝ) :
    HasDerivAt (fun s => eulerMap V s x) (V x) t := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_jacobian_hasDerivAt` (proof elided · prova elidida)

```lean
theorem euler_jacobian_hasDerivAt (V : VectorField4) (x : Coordinate4) (t : ℝ) :
    HasDerivAt (fun s => eulerJacobian V s x) (vectorJacobian V x) t := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_metric_transport_derivative` (proof elided · prova elidida)

```lean
theorem euler_metric_transport_derivative (g : TensorField4) (V : VectorField4)
    (x : Coordinate4) (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x) :
    HasMatrixDerivAt (fun t => g (eulerMap V t x)) (matrixTransport V g x) 0 := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_metric_pullback_matrix_derivative` (proof elided · prova elidida)

```lean
theorem euler_metric_pullback_matrix_derivative (g : TensorField4) (V : VectorField4)
    (x : Coordinate4) (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x) :
    HasMatrixDerivAt (fun t => eulerMetricPullback g V t x)
      (coordinateMetricLie g V x) 0 := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_metric_pullback_hasDerivAt` (proof elided · prova elidida)

```lean
theorem euler_metric_pullback_hasDerivAt (g : TensorField4) (V : VectorField4)
    (x : Coordinate4) (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x) :
    HasDerivAt (fun t => eulerMetricPullback g V t x) (coordinateMetricLie g V x) 0 := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_jacobian_det_positive_near` (proof elided · prova elidida)

```lean
theorem euler_jacobian_det_positive_near (V : VectorField4) (x : Coordinate4) :
    ∀ᶠ t in 𝓝 (0 : ℝ), 0 < (eulerJacobian V t x).det := …
```

**theorem** `ChatgptAudit.EulerPullback.euler_map_mem_near` (proof elided · prova elidida)

```lean
theorem euler_map_mem_near (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (x : Coordinate4) (hx : x ∈ U) :
    ∀ᶠ t in 𝓝 (0 : ℝ), eulerMap V t x ∈ U := …
```

**theorem** `ChatgptAudit.EulerPullback.smooth_euler_pullback_realizes_lie` (proof elided · prova elidida)

```lean
theorem smooth_euler_pullback_realizes_lie (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x ∈ U) :
    (∀ t, HasFDerivAt (eulerMap V t) (boostMatrixAction (eulerJacobian V t x)) x) ∧
      HasDerivAt (fun t => eulerMetricPullback g V t x) (coordinateMetricLie g V x) 0 := …
```

**theorem** `ChatgptAudit.EulerPullback.smooth_euler_local_certificate` (proof elided · prova elidida)

```lean
theorem smooth_euler_local_certificate (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (hV : SmoothVectorOn U V) (x : Coordinate4) (hx : x ∈ U) :
    ∀ᶠ t in 𝓝 (0 : ℝ), eulerMap V t x ∈ U ∧
      0 < (eulerJacobian V t x).det ∧
      HasFDerivAt (eulerMap V t) (boostMatrixAction (eulerJacobian V t x)) x := …
```

### `TGLExt.FiniteCharacterResolution` · v350 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteCharacterResolution.lean)

**def** `ChatgptAudit.FiniteCharacterPrecision.finiteSiteResolution`

> A finite expression below the gap to the entire infinite tail.

```lean
def finiteSiteResolution (t : ℝ) (n : ℕ) : ℝ :=
  geometricContrast t n - 2 * geometricContrast t (n + 1)
```

**def** `ChatgptAudit.FiniteCharacterPrecision.finitePrefixResolution`

> A finite minimum, using no infinite sum; the zero-prefix convention uses site zero.

```lean
def finitePrefixResolution (t : ℝ) : ℕ → ℝ
  | 0 => finiteSiteResolution t 0
  | N + 1 => min (finitePrefixResolution t N) (finiteSiteResolution t N)
```

**theorem** `ChatgptAudit.FiniteCharacterPrecision.finite_site_resolution_positive` (proof elided · prova elidida)

```lean
theorem finite_site_resolution_positive {t : ℝ} (ht : t ≠ 0) (n : ℕ) :
    0 < finiteSiteResolution t n := …
```

**theorem** `ChatgptAudit.FiniteCharacterPrecision.finite_site_resolution_le_gap` (proof elided · prova elidida)

```lean
theorem finite_site_resolution_le_gap (t : ℝ) (n : ℕ) :
    finiteSiteResolution t n ≤ siteGap t n := …
```

**theorem** `ChatgptAudit.FiniteCharacterPrecision.finite_prefix_resolution_positive` (proof elided · prova elidida)

```lean
theorem finite_prefix_resolution_positive {t : ℝ} (ht : t ≠ 0) (N : ℕ) :
    0 < finitePrefixResolution t N := …
```

**theorem** `ChatgptAudit.FiniteCharacterPrecision.finite_prefix_resolution_le_gap` (proof elided · prova elidida)

```lean
theorem finite_prefix_resolution_le_gap (t : ℝ) (N : ℕ) :
    finitePrefixResolution t N ≤ prefixGap t N := …
```

**theorem** `ChatgptAudit.FiniteCharacterPrecision.finite_threshold_resolves_prefix` (proof elided · prova elidida)

```lean
theorem finite_threshold_resolves_prefix (t : ℝ) (u v : ℕ → Bool) (N : ℕ)
    (hclose : |geometricLogReading t u - geometricLogReading t v| < finitePrefixResolution t N) :
    SamePrefix u v N := …
```

**theorem** `ChatgptAudit.FiniteCharacterPrecision.finite_threshold_resolves_noisy_candidates` (proof elided · prova elidida)

```lean
theorem finite_threshold_resolves_noisy_candidates (t z error : ℝ)
    (u v : ℕ → Bool) (N : ℕ)
    (hu : |geometricLogReading t u - z| ≤ error)
    (hv : |geometricLogReading t v - z| ≤ error)
    (hresolution : 2 * error < finitePrefixResolution t N) : SamePrefix u v N := …
```

**theorem** `ChatgptAudit.FiniteCharacterPrecision.finite_threshold_resolves_record_prefix` (proof elided · prova elidida)

```lean
theorem finite_threshold_resolves_record_prefix {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (R S : GravitationalResponseRecord U) (N : ℕ)
    (hclose : |recordCharacter t R - recordCharacter t S| < finitePrefixResolution t N) :
    SamePrefix (recordBits R) (recordBits S) N := …
```

**theorem** `ChatgptAudit.FiniteCharacterPrecision.finite_threshold_resolves_record_cut` (proof elided · prova elidida)

```lean
theorem finite_threshold_resolves_record_cut {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (R S : GravitationalResponseRecord U) (N n : ℕ) (k : RecordComponent) (q : ℚ)
    (hindex : Encodable.encode (n, k, q) < N)
    (hclose : |recordCharacter t R - recordCharacter t S| < finitePrefixResolution t N) :
    (recordValue R (TopologicalSpace.denseSeq U n) k < (q : ℝ) ↔
      recordValue S (TopologicalSpace.denseSeq U n) k < (q : ℝ)) := …
```

