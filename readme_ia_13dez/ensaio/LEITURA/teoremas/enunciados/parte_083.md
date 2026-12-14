<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 83 of 138 · parte 83 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_082.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_084.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.RegularCoreFixedR3` · v393 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularCoreFixedR3.lean)

> Generic fixed-core identification using existing V350 analytic lemmas.
> The named normalizer condition is about the supplied actual unitary flow and
> base algebra, not a trace or modular-state identification. Its Fock instance
> is supplied separately by the already constructed wedge-invariant boost.

**theorem** `F1Fecho.RegularCoreFixed.automorphism_symm` (proof elided · prova elidida)

```lean
theorem automorphism_symm (t : ℝ) : (automorphism B t).symm = automorphism B (-t) := …
```

**theorem** `F1Fecho.RegularCoreFixed.boostCLM_apply` (proof elided · prova elidida)

```lean
theorem boostCLM_apply (t : ℝ) (v : H) : boostCLM B t v = boostIso B t v := …
```

**theorem** `F1Fecho.RegularCoreFixed.modularConjugation_preserves_commutant` (proof elided · prova elidida)

```lean
theorem modularConjugation_preserves_commutant (t : ℝ)
    (D : H →L[ℂ] H) (hD : D ∈ (M).commutant) :
    automorphism B t D ∈ (M).commutant := …
```

**theorem** `F1Fecho.RegularCoreFixed.modularFlow_jointly_continuous` (proof elided · prova elidida)

```lean
theorem modularFlow_jointly_continuous :
    Continuous (fun p : H × ℝ => boostIso B p.2 p.1) := …
```

**theorem** `F1Fecho.RegularCoreFixed.modularConjugation_strongly_continuous` (proof elided · prova elidida)

```lean
theorem modularConjugation_strongly_continuous (D : H →L[ℂ] H) (v : H) :
    Continuous (fun x : ℝ => automorphism B x D v) := …
```

**def** `F1Fecho.RegularCoreFixed.twistedCommutantField`

> The continuous field x ↦ Δ^(ix) D Δ^(-ix), using the same tower flow.
> Its bounded lift will lie in the regular commutant when D lies in M'.

```lean
def twistedCommutantField (D : H →L[ℂ] H) :
    StrongIntegral.Family (H := H) where
  op := fun x => automorphism B x D
  continuous_apply := modularConjugation_strongly_continuous B D
  bound := ‖D‖
  bound_nonneg := norm_nonneg D
  norm_bound := fun x => le_of_eq (StarAlgEquiv.norm_map (automorphism B x) D)
```

**theorem** `F1Fecho.RegularCoreFixed.twistedCommutantField_zero` (proof elided · prova elidida)

```lean
theorem twistedCommutantField_zero (D : H →L[ℂ] H) : (twistedCommutantField B D).op 0 = D := …
```

**theorem** `F1Fecho.RegularCoreFixed.twistedCommutantField_intertwines` (proof elided · prova elidida)

```lean
theorem twistedCommutantField_intertwines (D : H →L[ℂ] H) (x t : ℝ) :
    (twistedCommutantField B D).op x * boostCLM B t =
      boostCLM B t * (twistedCommutantField B D).op (x-t) := …
```

**theorem** `F1Fecho.RegularCoreFixed.operatorFieldLift_commutes_regular_of_intertwining` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_commutes_regular_of_intertwining (F : StrongIntegral.Family (H := H))
    (hF : ∀ x t : ℝ, F.op x * boostCLM B t = boostCLM B t * F.op (x-t))
    (t : ℝ) :
    operatorFieldLift F * regularUnitary B t = regularUnitary B t * operatorFieldLift F := …
```

**theorem** `F1Fecho.RegularCoreFixed.mem_regularCommutant_of_generators` (proof elided · prova elidida)

```lean
theorem mem_regularCommutant_of_generators (T : RegularHilbert (H) →L[ℂ] RegularHilbert (H))
    (hM : ∀ A ∈ M, T * fibre A = fibre A * T)
    (hU : ∀ t : ℝ, T * regularUnitary B t = regularUnitary B t * T) :
    T ∈ (core B M).commutant := …
```

**theorem** `F1Fecho.RegularCoreFixed.twistedCommutantLift_mem` (proof elided · prova elidida)

```lean
theorem twistedCommutantLift_mem (D : H →L[ℂ] H)
    (hD : D ∈ (M).commutant) :
    operatorFieldLift (twistedCommutantField B D) ∈ (core B M).commutant := …
```

**theorem** `F1Fecho.RegularCoreFixed.fibre_mem_regularCore_iff` (proof elided · prova elidida)

```lean
theorem fibre_mem_regularCore_iff (C : H →L[ℂ] H) :
    fibre C ∈ core B M ↔ C ∈ M := …
```

**theorem** `F1Fecho.RegularCoreFixed.shift_commutes_regularUnitary` (proof elided · prova elidida)

```lean
theorem shift_commutes_regularUnitary (s t : ℝ) :
    shift s * regularUnitary B t = regularUnitary B t * shift s := …
```

**theorem** `F1Fecho.RegularCoreFixed.regularCore_le_shiftCommutant` (proof elided · prova elidida)

> Every member of N commutes with ordinary translations. This follows from
> its generators and bicommutant closure, not a decomposition theorem.

```lean
theorem regularCore_le_shiftCommutant :
    core B M ≤
      starCommutantAlgebra (Set.range (shift (H := H))) := …
```

**theorem** `F1Fecho.RegularCoreFixed.shift_mem_regularCommutant` (proof elided · prova elidida)

```lean
theorem shift_mem_regularCommutant (s : ℝ) :
    shift s ∈ (core B M).commutant := …
```

**theorem** `F1Fecho.RegularCoreFixed.dualFixed_eq_fibre_candidate` (proof elided · prova elidida)

```lean
theorem dualFixed_eq_fibre_candidate
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : A ∈ core B M) (hfix : ∀ s : ℝ, dualAmbient s A = A) :
    A = fibre (fibreCandidate A) := …
```

**theorem** `F1Fecho.RegularCoreFixed.dualFixed_eq_amplified_base` (proof elided · prova elidida)

```lean
theorem dualFixed_eq_amplified_base
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    (A ∈ core B M ∧ ∀ s : ℝ, dualAmbient s A = A) ↔ ∃ C ∈ M, A = fibre C := …
```

### `TGLExt.F1Fecho394.RegularCoreResolventR2` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularCoreResolventR2.lean)

> Dual cuts and their canonical resolvent stay in the supplied represented
> regular core. The full dual integral and generic variational limit are reused;
> no trace or modular-state hypothesis enters this construction.

**theorem** `F1Fecho.RegularCoreResolvent.dualWeightCut_mem` (proof elided · prova elidida)

```lean
theorem dualWeightCut_mem (R : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : A ∈ core B M) : dualWeightCut R A ∈ core B M := …
```

**theorem** `F1Fecho.RegularCoreResolvent.normalizedDualCut_mem` (proof elided · prova elidida)

```lean
theorem normalizedDualCut_mem (R : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : A ∈ core B M) : normalizedDualCut R A ∈ core B M := …
```

**theorem** `F1Fecho.RegularCoreResolvent.exists_dualResolvent_limit` (proof elided · prova elidida)

```lean
theorem exists_dualResolvent_limit
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hmem : A ∈ core B M) (hA : 0 ≤ A) :
    ∃ R : RegularHilbert H →L[ℂ] RegularHilbert H,
      R ∈ core B M ∧ 0 ≤ R ∧ R ≤ 1 ∧
      (∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) ∧
      IsGLB (Set.range (fun n => dualCutResolvent n A)) R := …
```

**theorem** `F1Fecho.RegularCoreResolvent.exists_dualResolvent_fixed` (proof elided · prova elidida)

```lean
theorem exists_dualResolvent_fixed
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hmem : A ∈ core B M) (hA : 0 ≤ A) :
    ∃ R : RegularHilbert H →L[ℂ] RegularHilbert H,
      R ∈ core B M ∧ 0 ≤ R ∧ R ≤ 1 ∧
      (∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) ∧
      (∀ s : ℝ, dualAmbient s R = R) := …
```

### `TGLExt.F1Fecho394.RegularCovariantCoreR3` · v393 · 35 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularCovariantCoreR3.lean)

> Generic regular covariant representation, faithful generated-algebra embedding
> and dual action for an actual strongly continuous unitary flow. No trace or
> modular-state identification is assumed or asserted. The concrete Fock flow is
> an instance supplied in the separate consumer, not a claimed hypothetical one.

**structure** `F1Fecho.RegularCovariantCore.UnitaryFlow`

```lean
structure UnitaryFlow (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] where
  U : ℝ → H ≃ₗᵢ[ℂ] H
  zero : U 0 = .refl ℂ H
  add : ∀ s t, U (s+t) = (U t).trans (U s)
  strong : ∀ v, Continuous (fun t => U t v)
```

**def** `F1Fecho.RegularCovariantCore.boostIso`

```lean
def boostIso (t : ℝ) : H ≃ₗᵢ[ℂ] H := B.U t
```

**def** `F1Fecho.RegularCovariantCore.boostCLM`

```lean
def boostCLM (t : ℝ) : H →L[ℂ] H := (boostIso B t).toLinearIsometry.toContinuousLinearMap
```

**theorem** `F1Fecho.RegularCovariantCore.boostIso_zero` (proof elided · prova elidida)

```lean
theorem boostIso_zero : boostIso B 0 = .refl ℂ H := …
```

**theorem** `F1Fecho.RegularCovariantCore.boostIso_add` (proof elided · prova elidida)

```lean
theorem boostIso_add (s t : ℝ) : boostIso B (s+t) = (boostIso B t).trans (boostIso B s) := …
```

**theorem** `F1Fecho.RegularCovariantCore.boostIso_neg` (proof elided · prova elidida)

```lean
theorem boostIso_neg (t : ℝ) : boostIso B (-t) = (boostIso B t).symm := …
```

**theorem** `F1Fecho.RegularCovariantCore.boostCLM_zero` (proof elided · prova elidida)

```lean
theorem boostCLM_zero : boostCLM B 0 = 1 := …
```

**theorem** `F1Fecho.RegularCovariantCore.boostCLM_mul` (proof elided · prova elidida)

```lean
theorem boostCLM_mul (s t : ℝ) : boostCLM B s * boostCLM B t = boostCLM B (s+t) := …
```

**theorem** `F1Fecho.RegularCovariantCore.boostCLM_eq_coe` (proof elided · prova elidida)

```lean
theorem boostCLM_eq_coe (t : ℝ) :
    boostCLM B t = (boostIso B t : H →L[ℂ] H) := …
```

**theorem** `F1Fecho.RegularCovariantCore.boostCLM_star` (proof elided · prova elidida)

```lean
theorem boostCLM_star (t : ℝ) : star (boostCLM B t) = boostCLM B (-t) := …
```

**theorem** `F1Fecho.RegularCovariantCore.boostIso_strong` (proof elided · prova elidida)

```lean
theorem boostIso_strong (v : H) : Continuous (fun t : ℝ => boostIso B t v) := …
```

**def** `F1Fecho.RegularCovariantCore.automorphism`

```lean
def automorphism (t : ℝ) : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H) := (boostIso B t).conjStarAlgEquiv
```

**theorem** `F1Fecho.RegularCovariantCore.boostAd_sandwich` (proof elided · prova elidida)

```lean
theorem boostAd_sandwich (t : ℝ) (A : H →L[ℂ] H) :
    automorphism B t A = boostCLM B t * A * star (boostCLM B t) := …
```

**def** `F1Fecho.RegularCovariantCore.regularUnitary`

```lean
def regularUnitary (t : ℝ) : RegularHilbert H →L[ℂ] RegularHilbert H :=
  fibre (boostCLM B t) * shift t
```

**theorem** `F1Fecho.RegularCovariantCore.regular_zero` (proof elided · prova elidida)

```lean
theorem regular_zero : regularUnitary B 0 = 1 := …
```

**theorem** `F1Fecho.RegularCovariantCore.regular_mul` (proof elided · prova elidida)

```lean
theorem regular_mul (s t : ℝ) : regularUnitary B s * regularUnitary B t = regularUnitary B (s+t) := …
```

**theorem** `F1Fecho.RegularCovariantCore.regular_star` (proof elided · prova elidida)

```lean
theorem regular_star (t : ℝ) : star (regularUnitary B t) = regularUnitary B (-t) := …
```

**theorem** `F1Fecho.RegularCovariantCore.regular_unitary` (proof elided · prova elidida)

```lean
theorem regular_unitary (t : ℝ) : star (regularUnitary B t) * regularUnitary B t = 1 ∧
    regularUnitary B t * star (regularUnitary B t) = 1 := …
```

**theorem** `F1Fecho.RegularCovariantCore.regular_covariance` (proof elided · prova elidida)

```lean
theorem regular_covariance (t : ℝ) (A : H →L[ℂ] H) :
    regularUnitary B t * fibre A * star (regularUnitary B t) =
      fibre (automorphism B t A) := …
```

**theorem** `F1Fecho.RegularCovariantCore.regular_strongly_continuous` (proof elided · prova elidida)

```lean
theorem regular_strongly_continuous (f : RegularHilbert H) :
    Continuous (fun t : ℝ => regularUnitary B t f) := …
```

**def** `F1Fecho.RegularCovariantCore.generators`

```lean
def generators (M : VonNeumannAlgebra H) : Set (RegularHilbert H →L[ℂ] RegularHilbert H) :=
  (fibre '' (M : Set (H →L[ℂ] H))) ∪ Set.range (regularUnitary B)
```

**def** `F1Fecho.RegularCovariantCore.core`

```lean
def core (M : VonNeumannAlgebra H) : VonNeumannAlgebra (RegularHilbert H) :=
  generatedAlgebra (generators B M)
```

**theorem** `F1Fecho.RegularCovariantCore.fibre_mem` (proof elided · prova elidida)

```lean
theorem fibre_mem (M : VonNeumannAlgebra H) (A : H →L[ℂ] H) (hA : A ∈ M) : fibre A ∈ core B M := …
```

**theorem** `F1Fecho.RegularCovariantCore.regular_mem` (proof elided · prova elidida)

```lean
theorem regular_mem (M : VonNeumannAlgebra H) (t : ℝ) : regularUnitary B t ∈ core B M := …
```

**def** `F1Fecho.RegularCovariantCore.amplification`

```lean
def amplification (M : VonNeumannAlgebra H) : M.toStarSubalgebra →⋆ₐ[ℂ]
    (RegularHilbert H →L[ℂ] RegularHilbert H) :=
  fibreRepresentation.comp M.toStarSubalgebra.subtype
```

**def** `F1Fecho.RegularCovariantCore.embedding`

```lean
def embedding (M : VonNeumannAlgebra H) : M.toStarSubalgebra →⋆ₐ[ℂ] (core B M).toStarSubalgebra :=
  (amplification M).codRestrict (core B M).toStarSubalgebra (fun A => fibre_mem B M A A.property)
```

**theorem** `F1Fecho.RegularCovariantCore.embedding_injective` (proof elided · prova elidida)

```lean
theorem embedding_injective (M : VonNeumannAlgebra H) : Function.Injective (embedding B M) := …
```

**theorem** `F1Fecho.RegularCovariantCore.core_minimal` (proof elided · prova elidida)

```lean
theorem core_minimal (M : VonNeumannAlgebra H) (N : VonNeumannAlgebra (RegularHilbert H))
    (hM : ∀ A ∈ M, fibre A ∈ N) (hU : ∀ t : ℝ, regularUnitary B t ∈ N) : core B M ≤ N := …
```

**theorem** `F1Fecho.RegularCovariantCore.dual_on_regular` (proof elided · prova elidida)

```lean
theorem dual_on_regular (s t : ℝ) :
    dualAmbient s (regularUnitary B t) = characterPhase s t • regularUnitary B t := …
```

**theorem** `F1Fecho.RegularCovariantCore.dual_preserves_generators` (proof elided · prova elidida)

```lean
theorem dual_preserves_generators (M : VonNeumannAlgebra H) (s : ℝ) :
    ∀ A ∈ generators B M, dualAmbient s A ∈ core B M := …
```

**def** `F1Fecho.RegularCovariantCore.dualAction`

```lean
def dualAction (M : VonNeumannAlgebra H) (s : ℝ) :
    (core B M).toStarSubalgebra ≃⋆ₐ[ℂ] (core B M).toStarSubalgebra :=
  generatedAutomorphism (dualAmbient s) (generators B M) (dual_preserves_generators B M s) (by
    rw [dualAmbient_symm (H := H)]
    exact dual_preserves_generators B M (-s))
```

**theorem** `F1Fecho.RegularCovariantCore.dualAction_zero` (proof elided · prova elidida)

```lean
theorem dualAction_zero (M : VonNeumannAlgebra H) : dualAction B M 0 = StarAlgEquiv.refl := …
```

**theorem** `F1Fecho.RegularCovariantCore.dualAction_add` (proof elided · prova elidida)

```lean
theorem dualAction_add (M : VonNeumannAlgebra H) (s t : ℝ) :
    dualAction B M (s+t) = (dualAction B M s).trans (dualAction B M t) := …
```

**theorem** `F1Fecho.RegularCovariantCore.dual_fixes_embedding` (proof elided · prova elidida)

```lean
theorem dual_fixes_embedding (M : VonNeumannAlgebra H) (s : ℝ) (A : M.toStarSubalgebra) :
    dualAction B M s (embedding B M A) = embedding B M A := …
```

**theorem** `F1Fecho.RegularCovariantCore.dual_strongly_continuous` (proof elided · prova elidida)

```lean
theorem dual_strongly_continuous (M : VonNeumannAlgebra H)
    (A : (core B M).toStarSubalgebra) (f : RegularHilbert H) :
    Continuous (fun s : ℝ => (dualAction B M s A).val f) := …
```

### `TGLExt.F1Fecho394.RegularFiniteStarCoreR2` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularFiniteStarCoreR2.lean)

**theorem** `F1Fecho.RegularFiniteStarCore.regularAverage_star_tendsto_identity` (proof elided · prova elidida)

```lean
theorem regularAverage_star_tendsto_identity (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (v : RegularHilbert H) :
    Tendsto (fun h : ℝ => star (F1Fecho.RegularCoreAverage.regularAverage B h) v) (𝓝[≠] 0) (𝓝 v) := …
```

**def** `F1Fecho.RegularFiniteStarCore.finiteDualStarCore`

> The actual finite-square left ideal intersected with its adjoint.
> No unit is asserted to have finite weight.

```lean
def finiteDualStarCore (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) :
    NonUnitalStarSubalgebra ℂ (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra where …
```

**def** `F1Fecho.RegularFiniteStarCore.regularSandwich`

> A bounded sandwich in the same N, with a finite-square factor on the
> right both before and after taking the adjoint.

```lean
def regularSandwich (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra)
    (h : ℝ) : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra :=
  ⟨star (F1Fecho.RegularCoreAverage.regularAverage B h) * A.val * F1Fecho.RegularCoreAverage.regularAverage B h,
    (F1Fecho.RegularCovariantCore.core B M).mul_mem
      ((F1Fecho.RegularCovariantCore.core B M).mul_mem
        ((F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra.star_mem' (F1Fecho.RegularCoreAverage.regularAverage_mem B M h)) A.property)
      (F1Fecho.RegularCoreAverage.regularAverage_mem B M h)⟩
```

**theorem** `F1Fecho.RegularFiniteStarCore.regularSandwich_star` (proof elided · prova elidida)

```lean
theorem regularSandwich_star (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (h : ℝ) :
    star (regularSandwich B M A h) = regularSandwich B M (star A) h := …
```

**theorem** `F1Fecho.RegularFiniteStarCore.regularSandwich_mem_finiteDualStarCore` (proof elided · prova elidida)

```lean
theorem regularSandwich_mem_finiteDualStarCore (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (h : ℝ) (hh : 0 < h) :
    regularSandwich B M A h ∈ finiteDualStarCore B M := …
```

**theorem** `F1Fecho.RegularFiniteStarCore.regularSandwich_norm_le` (proof elided · prova elidida)

```lean
theorem regularSandwich_norm_le (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (h : ℝ) :
    ‖(regularSandwich B M A h).val‖ ≤ ‖A.val‖ := …
```

**theorem** `F1Fecho.RegularFiniteStarCore.regularSandwich_tendsto` (proof elided · prova elidida)

```lean
theorem regularSandwich_tendsto (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra)
    (v : RegularHilbert (H)) :
    Tendsto (fun h : ℝ => (regularSandwich B M A h).val v) (𝓝[>] 0) (𝓝 (A.val v)) := …
```

**theorem** `F1Fecho.RegularFiniteStarCore.finiteDualStarCore_strongStar_approximation` (proof elided · prova elidida)

> Every core element has uniformly bounded approximants in the algebraic
> star core, converging strongly together with their adjoints.

```lean
theorem finiteDualStarCore_strongStar_approximation (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → regularSandwich B M A h ∈ finiteDualStarCore B M) ∧
    (∀ h : ℝ, ‖(regularSandwich B M A h).val‖ ≤ ‖A.val‖) ∧
    (∀ v, Tendsto (fun h : ℝ => (regularSandwich B M A h).val v) (𝓝[>] 0) (𝓝 (A.val v))) ∧
    (∀ v, Tendsto (fun h : ℝ => star (regularSandwich B M A h).val v) (𝓝[>] 0)
      (𝓝 (star A.val v))) := …
```

### `TGLExt.F1Fecho394.RegularScalarClosedTomitaR1` · v393 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarClosedTomitaR1.lean)

**instance** `F1Fecho.RegularScalarClosedTomita.scalarStarCoreAdd`

```lean
local instance scalarStarCoreAdd : AddCommGroup (finiteStarCore D) :=
  (NonUnitalStarSubalgebra.toNonUnitalRing (finiteStarCore D)).toAddCommGroup
```

**instance** `F1Fecho.RegularScalarClosedTomita.scalarStarCoreSMul`

```lean
local instance scalarStarCoreSMul : SMul ℂ (finiteStarCore D) where
  smul c A := ⟨c • A.val, (finiteStarCore D).smul_mem c A.property⟩
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarGNSStarEmbedding_add` (proof elided · prova elidida)

```lean
theorem scalarGNSStarEmbedding_add (A B : finiteStarCore D) :
    scalarGNSStarEmbedding D (A+B) = scalarGNSStarEmbedding D A + scalarGNSStarEmbedding D B := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarGNSStarEmbedding_smul` (proof elided · prova elidida)

```lean
theorem scalarGNSStarEmbedding_smul (c : ℂ) (A : finiteStarCore D) :
    scalarGNSStarEmbedding D (c • A : finiteStarCore D) = c • scalarGNSStarEmbedding D A := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarTomitaGraph_zero` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_zero : (0,0) ∈ scalarTomitaGraph D := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarTomitaGraph_add` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_add {p q : GNSHilbert D × GNSHilbert D}
    (hp : p ∈ scalarTomitaGraph D) (hq : q ∈ scalarTomitaGraph D) :
    p+q ∈ scalarTomitaGraph D := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarTomitaGraph_conj_smul` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_conj_smul (c : ℂ)
    {p : GNSHilbert D × GNSHilbert D} (hp : p ∈ scalarTomitaGraph D) :
    (c • p.1,(starRingEnd ℂ c) • p.2) ∈ scalarTomitaGraph D := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedGraph_add` (proof elided · prova elidida)

```lean
theorem scalarClosedGraph_add {p q : GNSHilbert D × GNSHilbert D}
    (hp : p ∈ closure (scalarTomitaGraph D)) (hq : q ∈ closure (scalarTomitaGraph D)) :
    p+q ∈ closure (scalarTomitaGraph D) := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedGraph_conj_smul` (proof elided · prova elidida)

```lean
theorem scalarClosedGraph_conj_smul (c : ℂ)
    {p : GNSHilbert D × GNSHilbert D} (hp : p ∈ closure (scalarTomitaGraph D)) :
    (c • p.1,(starRingEnd ℂ c) • p.2) ∈ closure (scalarTomitaGraph D) := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedGraph_swap` (proof elided · prova elidida)

```lean
theorem scalarClosedGraph_swap {p : GNSHilbert D × GNSHilbert D}
    (hp : p ∈ closure (scalarTomitaGraph D)) : p.swap ∈ closure (scalarTomitaGraph D) := …
```

**def** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomitaDomain`

> The actual domain of the closure, not the whole Hilbert space by declaration.

```lean
def scalarClosedTomitaDomain (D : Context H) : Submodule ℂ (GNSHilbert D) where
  carrier := {x | ∃ y, (x,y) ∈ closure (scalarTomitaGraph D)}
  zero_mem' := ⟨0,subset_closure scalarTomitaGraph_zero⟩
  add_mem' := by
    rintro x z ⟨y,hy⟩ ⟨w,hw⟩
    exact ⟨y+w,scalarClosedGraph_add hy hw⟩
  smul_mem' := by
    rintro c x ⟨y,hy⟩
    exact ⟨(starRingEnd ℂ c) • y,scalarClosedGraph_conj_smul c hy⟩
```

**def** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomitaValue`

```lean
def scalarClosedTomitaValue (x : scalarClosedTomitaDomain D) : GNSHilbert D :=
  Classical.choose x.property
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomitaValue_graph` (proof elided · prova elidida)

```lean
theorem scalarClosedTomitaValue_graph (x : scalarClosedTomitaDomain D) :
    ((x : GNSHilbert D),scalarClosedTomitaValue x) ∈ closure (scalarTomitaGraph D) := …
```

**def** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomita`

> The closed antilinear operator associated with the original finite-star-core
> graph. No identification with the maximal scalar-weight domain is asserted.

```lean
def scalarClosedTomita (D : Context H) :
    scalarClosedTomitaDomain D →ₛₗ[starRingEnd ℂ] GNSHilbert D where
  toFun := scalarClosedTomitaValue
  map_add' x z := by
    apply scalarTomitaGraph_closure_single_valued D ((x+z : scalarClosedTomitaDomain D) : GNSHilbert D)
    · exact scalarClosedTomitaValue_graph (x+z)
    · exact scalarClosedGraph_add (scalarClosedTomitaValue_graph x) (scalarClosedTomitaValue_graph z)
  map_smul' c x := by
    apply scalarTomitaGraph_closure_single_valued D ((c • x : scalarClosedTomitaDomain D) : GNSHilbert D)
    · exact scalarClosedTomitaValue_graph (c • x)
    · exact scalarClosedGraph_conj_smul c (scalarClosedTomitaValue_graph x)
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomita_graph` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_graph (x : scalarClosedTomitaDomain D) :
    ((x : GNSHilbert D),scalarClosedTomita D x) ∈ closure (scalarTomitaGraph D) := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomita_graph_eq` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_graph_eq :
    Set.range (fun x : scalarClosedTomitaDomain D =>
      ((x : GNSHilbert D),scalarClosedTomita D x)) = closure (scalarTomitaGraph D) := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomita_is_closed` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_is_closed :
    IsClosed (Set.range (fun x : scalarClosedTomitaDomain D =>
      ((x : GNSHilbert D),scalarClosedTomita D x))) := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomita_maps_domain` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_maps_domain (x : scalarClosedTomitaDomain D) :
    scalarClosedTomita D x ∈ scalarClosedTomitaDomain D := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomita_involutive` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_involutive (x : scalarClosedTomitaDomain D) :
    scalarClosedTomita D ⟨scalarClosedTomita D x,scalarClosedTomita_maps_domain x⟩ = x := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarStarCore_mem_closedTomitaDomain` (proof elided · prova elidida)

```lean
theorem scalarStarCore_mem_closedTomitaDomain (A : finiteStarCore D) :
    scalarGNSStarEmbedding D A ∈ scalarClosedTomitaDomain D := …
```

**theorem** `F1Fecho.RegularScalarClosedTomita.scalarClosedTomita_extends_star` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_extends_star (A : finiteStarCore D) :
    scalarClosedTomita D ⟨scalarGNSStarEmbedding D A,scalarStarCore_mem_closedTomitaDomain A⟩ =
      scalarGNSStarEmbedding D (star A) := …
```

### `TGLExt.F1Fecho394.RegularScalarGNSActionR2` · v393 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGNSActionR2.lean)

> Concrete left GNS action of the SAME Fock core. The ambient multiplier
> is the actual dual orbit. Its restriction is proved to preserve the completion
> of the orbit range, and intertwines actual left multiplication.

**def** `F1Fecho.RegularScalarGNSAction.scalarGNSLeftProduct`

```lean
def scalarGNSLeftProduct 
    (B : D.algebra.toStarSubalgebra) (A : finiteIdeal D) :
    finiteIdeal D :=
  ⟨B * A.val,HasFiniteDualSquare.left_mul B.val A.val.val A.property⟩
```

**def** `F1Fecho.RegularScalarGNSAction.scalarGNSAmbientAction`

> The ambient left action uses the same dual orbit at every coordinate.
> Restriction to the completed GNS range is a separate step.

```lean
def scalarGNSAmbientAction 
    (B : D.algebra.toStarSubalgebra) :
    RegularHilbert (RegularHilbert H) →L[ℂ]
      RegularHilbert (RegularHilbert H) :=
  operatorFieldLift (dualIntegralFamily B.val)
```

**theorem** `F1Fecho.RegularScalarGNSAction.scalarGNSAmbientAction_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGNSAmbientAction_norm_le 
    (B : D.algebra.toStarSubalgebra) :
    ‖scalarGNSAmbientAction D B‖ ≤ ‖B.val‖ := …
```

**theorem** `F1Fecho.RegularScalarGNSAction.scalarGNSAmbientAction_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGNSAmbientAction_intertwines 
    (B : D.algebra.toStarSubalgebra) (A : finiteIdeal D) :
    scalarGNSAmbientAction D B (scalarGNSOrbit D A) =
      scalarGNSOrbit D (scalarGNSLeftProduct D B A) := …
```

**theorem** `F1Fecho.RegularScalarGNSAction.scalarGNSAmbientAction_preserves` (proof elided · prova elidida)

```lean
theorem scalarGNSAmbientAction_preserves 
    (B : D.algebra.toStarSubalgebra) :
    ∀ v ∈ GNSSubspace D, scalarGNSAmbientAction D B v ∈ GNSSubspace D := …
```

**def** `F1Fecho.RegularScalarGNSAction.scalarGNSAction`

```lean
def scalarGNSAction  (B : D.algebra.toStarSubalgebra) :
    GNSHilbert D →L[ℂ] GNSHilbert D :=
  (scalarGNSAmbientAction D B).restrict (scalarGNSAmbientAction_preserves D B)
```

**theorem** `F1Fecho.RegularScalarGNSAction.scalarGNSAction_apply` (proof elided · prova elidida)

```lean
theorem scalarGNSAction_apply 
    (B : D.algebra.toStarSubalgebra) (v : GNSHilbert D) :
    (scalarGNSAction D B v).val = scalarGNSAmbientAction D B v.val := …
```

**theorem** `F1Fecho.RegularScalarGNSAction.scalarGNSAction_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGNSAction_norm_le 
    (B : D.algebra.toStarSubalgebra) : ‖scalarGNSAction D B‖ ≤ ‖B.val‖ := …
```

**theorem** `F1Fecho.RegularScalarGNSAction.scalarGNSAction_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGNSAction_intertwines 
    (B : D.algebra.toStarSubalgebra) (A : finiteIdeal D) :
    scalarGNSAction D B (GNSEmbedding D A) =
      GNSEmbedding D (scalarGNSLeftProduct D B A) := …
```

### `TGLExt.F1Fecho394.RegularScalarGNSNormalityR2` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGNSNormalityR2.lean)

> Normality of the actual scalar GNS representation for a general regular
> core context, porting the existing V350 order proof. No modular identity or
> trace is inserted as an assumption.

**theorem** `F1Fecho.RegularScalarGNSNormality.operator_le_of_sub_nonneg` (proof elided · prova elidida)

```lean
theorem operator_le_of_sub_nonneg {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (A B : H →L[ℂ] H) (h : 0 ≤ B-A) : A ≤ B := …
```

**theorem** `F1Fecho.RegularScalarGNSNormality.dualOrbitRepresentation_nonneg` (proof elided · prova elidida)

```lean
theorem dualOrbitRepresentation_nonneg {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    0 ≤ dualOrbitRepresentation A := …
```

**theorem** `F1Fecho.RegularScalarGNSNormality.scalarGNSRepresentation_nonneg` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_nonneg (D : Context H)
    (B : D.algebra.toStarSubalgebra) (hB : 0 ≤ B) :
    0 ≤ scalarGNSRepresentation D B := …
```

**theorem** `F1Fecho.RegularScalarGNSNormality.scalarGNSRepresentation_monotone` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_monotone (D : Context H) :
    Monotone (scalarGNSRepresentation D) := …
```

**theorem** `F1Fecho.RegularScalarGNSNormality.scalarGNSRepresentation_preserves_positive_isLUB` (proof elided · prova elidida)

> Normality in order of the actual representation on H_I. The strong limit
> is constructed from the internal supremum, rather than supplied as a premise.

```lean
theorem scalarGNSRepresentation_preserves_positive_isLUB (D : Context H)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → D.algebra.toStarSubalgebra)
    (B : D.algebra.toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ T i) (hmono : Monotone T)
    (hB : IsLUB (Set.range T) B) :
    IsLUB (Set.range (fun i => scalarGNSRepresentation D (T i)))
      (scalarGNSRepresentation D B) := …
```

**theorem** `F1Fecho.RegularScalarGNSNormality.scalarGNSRepresentation_preserves_positive_directed_isLUB` (proof elided · prova elidida)

> The same statement for all nonempty directed positive subsets of N.
> This theorem does not identify the maximal scalar GNS domain or prove KMS.

```lean
theorem scalarGNSRepresentation_preserves_positive_directed_isLUB (D : Context H)
    (S : Set D.algebra.toStarSubalgebra)
    (B : D.algebra.toStarSubalgebra)
    (hne : S.Nonempty) (hdir : DirectedOn (· ≤ ·) S)
    (hpos : ∀ A ∈ S, 0 ≤ A) (hB : IsLUB S B) :
    IsLUB (scalarGNSRepresentation D '' S) (scalarGNSRepresentation D B) := …
```

### `TGLExt.F1Fecho394.RegularScalarGNSR3` · v393 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGNSR3.lean)

> Generic construction of the scalar dual-weight GNS orbit and completion.
> Its algebra/vector context requires faithfulness of the original weight.
> The concrete Fock instance supplies that property by its already proved lemma;
> no GNS equality, injectivity, or completion result is assumed.

**structure** `F1Fecho.RegularScalarGNS.Context`

> Algebra/vector inputs. Faithfulness is an already proved property in the
> concrete Fock instance, not a conclusion about GNS inserted as a field.

```lean
structure Context (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] where
  algebra : VonNeumannAlgebra (RegularHilbert H)
  vacuum : RegularHilbert H
  faithful : ∀ (A : RegularHilbert H →L[ℂ] RegularHilbert H), A ∈ algebra → 0 ≤ A →
    (dualQuadraticIntegral A vacuum = 0 ↔ A = 0)
```

**def** `F1Fecho.RegularScalarGNS.finiteIdeal`

```lean
def finiteIdeal : Submodule ℂ D.algebra.toStarSubalgebra where
  carrier := {A | HasFiniteDualSquare A.val}
  zero_mem' := HasFiniteDualSquare.zero
  add_mem' := fun hA hB => HasFiniteDualSquare.add _ _ hA hB
  smul_mem' := fun c _ hA => HasFiniteDualSquare.smul c _ hA
```

**theorem** `F1Fecho.RegularScalarGNS.scalar_finite` (proof elided · prova elidida)

```lean
theorem scalar_finite (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : HasFiniteDualSquare A) : dualQuadraticIntegral (star A*A) D.vacuum < ⊤ := …
```

**theorem** `F1Fecho.RegularScalarGNS.scalarOrbit_memLp` (proof elided · prova elidida)

> Square integrability of the actual dual orbit follows from the finite
> weight, with the fixed positive Haar factor removed explicitly.

```lean
theorem scalarOrbit_memLp 
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : HasFiniteDualSquare A) :
    MemLp (fun s : ℝ => dualAmbient s A D.vacuum) 2 := …
```

**def** `F1Fecho.RegularScalarGNS.scalarGNSOrbit`

> An orbit vector in a concrete Hilbert space. Completion of its range,
> the left representation and the Tomita operator are separate constructions.

```lean
def scalarGNSOrbit  (A : finiteIdeal D) :
    RegularHilbert (RegularHilbert H) :=
  (Real.sqrt dualHaarFactor : ℝ) •
    (scalarOrbit_memLp D A.val.val A.property).toLp
      (fun s : ℝ => dualAmbient s A.val.val D.vacuum)
```

**theorem** `F1Fecho.RegularScalarGNS.scalarGNSOrbit_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_norm_sq  (A : finiteIdeal D) :
    ENNReal.ofReal (‖scalarGNSOrbit D A‖ ^ 2) =
      dualQuadraticIntegral (star A.val.val * A.val.val) D.vacuum := …
```

**theorem** `F1Fecho.RegularScalarGNS.scalarGNSOrbit_ae` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_ae  (A : finiteIdeal D) :
    (scalarGNSOrbit D A : ℝ → RegularHilbert H) =ᵐ[volume]
      fun s => (Real.sqrt dualHaarFactor : ℝ) • dualAmbient s A.val.val D.vacuum := …
```

**theorem** `F1Fecho.RegularScalarGNS.scalarGNSOrbit_add` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_add  (A B : finiteIdeal D) :
    scalarGNSOrbit D (A+B) = scalarGNSOrbit D A + scalarGNSOrbit D B := …
```

**theorem** `F1Fecho.RegularScalarGNS.scalarGNSOrbit_smul` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_smul  (c : ℂ) (A : finiteIdeal D) :
    scalarGNSOrbit D (c • A) = c • scalarGNSOrbit D A := …
```

**def** `F1Fecho.RegularScalarGNS.scalarGNSLinear`

```lean
def scalarGNSLinear  :
    (finiteIdeal D) →ₗ[ℂ] RegularHilbert (RegularHilbert H) where
  toFun := scalarGNSOrbit D
  map_add' := scalarGNSOrbit_add D
  map_smul' := scalarGNSOrbit_smul D
```

**theorem** `F1Fecho.RegularScalarGNS.scalarGNSOrbit_zero_iff` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_zero_iff  (A : finiteIdeal D) :
    scalarGNSOrbit D A = 0 ↔ A = 0 := …
```

**theorem** `F1Fecho.RegularScalarGNS.scalarGNSLinear_injective` (proof elided · prova elidida)

```lean
theorem scalarGNSLinear_injective  :
    Function.Injective (scalarGNSLinear D) := …
```

**def** `F1Fecho.RegularScalarGNS.GNSSubspace`

```lean
def GNSSubspace : Submodule ℂ (RegularHilbert (RegularHilbert H)) :=
  (scalarGNSLinear D).range.topologicalClosure
```

**abbrev** `F1Fecho.RegularScalarGNS.GNSHilbert`

```lean
abbrev GNSHilbert := GNSSubspace D
```

**instance** `F1Fecho.RegularScalarGNS.gnsCompleteSpace`

```lean
instance gnsCompleteSpace : CompleteSpace (GNSHilbert D) :=
  Submodule.topologicalClosure.completeSpace (scalarGNSLinear D).range
```

**def** `F1Fecho.RegularScalarGNS.GNSEmbedding`

```lean
def GNSEmbedding : (finiteIdeal D) →ₗ[ℂ] GNSHilbert D :=
  (scalarGNSLinear D).codRestrict (GNSSubspace D)
    (fun A => (scalarGNSLinear D).range.le_topologicalClosure ⟨A,rfl⟩)
```

**theorem** `F1Fecho.RegularScalarGNS.GNSEmbedding_injective` (proof elided · prova elidida)

```lean
theorem GNSEmbedding_injective : Function.Injective (GNSEmbedding D) := …
```

### `TGLExt.F1Fecho394.RegularScalarGNSRepresentationR2` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGNSRepresentationR2.lean)

> The genuine reducing star representation on the scalar-weight completion.
> Vanishing of the represented operator annihilates the original finite ideal;
> strong density of that ideal will provide faithfulness in the concrete model.

**def** `F1Fecho.RegularScalarGNSRepresentation.scalarGNSRepresentation`

```lean
def scalarGNSRepresentation : D.algebra.toStarSubalgebra →⋆ₐ[ℂ]
    (GNSHilbert D →L[ℂ] GNSHilbert D) :=
  reducingStarRepresentation
    (dualOrbitRepresentation.comp D.algebra.toStarSubalgebra.subtype)
    (GNSSubspace D) (scalarGNSAmbientAction_preserves D)
```

**theorem** `F1Fecho.RegularScalarGNSRepresentation.GNSEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem GNSEmbedding_denseRange : DenseRange (GNSEmbedding D) := …
```

**theorem** `F1Fecho.RegularScalarGNSRepresentation.zero_annihilates_finite` (proof elided · prova elidida)

```lean
theorem zero_annihilates_finite (B : D.algebra.toStarSubalgebra)
    (hB : scalarGNSRepresentation D B = 0) (A : finiteIdeal D) : B.val*A.val.val=0 := …
```

### `TGLExt.F1Fecho394.RegularScalarGNSStrongContinuityR1` · v393 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGNSStrongContinuityR1.lean)

> Bounded strong nets act strongly on the actual scalar dual-weight GNS
> completion. This transports the concrete representation, not a trace law.

**theorem** `F1Fecho.RegularScalarGNSStrongContinuity.scalarGNSRepresentation_tendsto_of_uniformly_bounded` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_tendsto_of_uniformly_bounded (D : Context H)
    {ι : Type*} {l : Filter ι}
    (T : ι → D.algebra.toStarSubalgebra) (B : D.algebra.toStarSubalgebra) (C : ℝ)
    (hbound : ∀ i, ‖(T i).val‖ ≤ C)
    (hT : ∀ v, Tendsto (fun i => (T i).val v) l (𝓝 (B.val v)))
    (v : GNSHilbert D) :
    Tendsto (fun i => scalarGNSRepresentation D (T i) v) l
      (𝓝 (scalarGNSRepresentation D B v)) := …
```

### `TGLExt.F1Fecho394.RegularScalarGaussianGNSR2` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGaussianGNSR2.lean)

**def** `F1Fecho.RegularScalarGaussianGNS.scalarGaussianGNSMap`

> An injective contraction from the original H_I to its existing L² ambient
> space. It does not assert that Gaussian multiplication preserves H_I.

```lean
def scalarGaussianGNSMap (D : Context H) : GNSHilbert D →L[ℂ]
    RegularHilbert (RegularHilbert H) :=
  (realScalarMultiplier gaussianProfile gaussianProfile_continuous
    (fun s => (gaussianProfile_pos s).le) gaussianProfile_le_one).comp
      (GNSSubspace D).subtypeL
```

**theorem** `F1Fecho.RegularScalarGaussianGNS.scalarGaussianGNSMap_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGaussianGNSMap_norm_le (D : Context H) (v : GNSHilbert D) :
    ‖scalarGaussianGNSMap D v‖ ≤ ‖v‖ := …
```

**theorem** `F1Fecho.RegularScalarGaussianGNS.scalarGaussianGNSMap_injective` (proof elided · prova elidida)

```lean
theorem scalarGaussianGNSMap_injective (D : Context H) :
    Function.Injective (scalarGaussianGNSMap D) := …
```

**theorem** `F1Fecho.RegularScalarGaussianGNS.scalarGaussianGNSMap_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGaussianGNSMap_intertwines (D : Context H)
    (B : D.algebra.toStarSubalgebra) (v : GNSHilbert D) :
    scalarGaussianGNSMap D (scalarGNSRepresentation D B v) =
      dualOrbitRepresentation B.val (scalarGaussianGNSMap D v) := …
```

**theorem** `F1Fecho.RegularScalarGaussianGNS.scalarGaussianGNSMap_embedding` (proof elided · prova elidida)

> The transport sends the original finite-ideal GNS vectors to the orbit of
> the auxiliary separating vector, with exactly the same Haar coefficient.

```lean
theorem scalarGaussianGNSMap_embedding (D : Context H) (A : finiteIdeal D) :
    scalarGaussianGNSMap D (GNSEmbedding D A) =
      dualOrbitRepresentation A.val.val (scalarGaussianVacuum D) := …
```

### `TGLExt.F1Fecho394.RegularScalarGaussianR1` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGaussianR1.lean)

**def** `F1Fecho.RegularScalarGaussian.scalarGaussianVacuum`

> An auxiliary vector of the existing orbit representation. It is not used
> to replace the scalar dual weight or to change the physical input.

```lean
def scalarGaussianVacuum  :
    RegularHilbert (RegularHilbert H) :=
  (gaussianProfile_memLp_vector ((Real.sqrt dualHaarFactor : ℂ) • D.vacuum)).toLp
    (fun s : ℝ => (gaussianProfile s : ℂ) •
      ((Real.sqrt dualHaarFactor : ℂ) • D.vacuum))
```

**theorem** `F1Fecho.RegularScalarGaussian.scalarGaussianVacuum_ae` (proof elided · prova elidida)

```lean
theorem scalarGaussianVacuum_ae  :
    (scalarGaussianVacuum D : ℝ → RegularHilbert H) =ᵐ[volume]
      fun s => (gaussianProfile s : ℂ) •
        ((Real.sqrt dualHaarFactor : ℂ) • D.vacuum) := …
```

**theorem** `F1Fecho.RegularScalarGaussian.gaussian_zero_action_orbit_ae` (proof elided · prova elidida)

> A zero Gaussian-weighted orbit has zero unweighted orbit almost everywhere.
> Strict positivity is used before any extended integral is evaluated.

```lean
theorem gaussian_zero_action_orbit_ae 
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hz : dualOrbitRepresentation A (scalarGaussianVacuum D) = 0) :
    (fun s : ℝ => dualAmbient s A (D.vacuum)) =ᵐ[volume] 0 := …
```

**theorem** `F1Fecho.RegularScalarGaussian.scalarGaussianVacuum_separating` (proof elided · prova elidida)

> The Gaussian vector is separating for the concrete image of N, by the
> already established faithfulness of the original scalar dual weight.

```lean
theorem scalarGaussianVacuum_separating 
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : A ∈ D.algebra)
    (hz : dualOrbitRepresentation A (scalarGaussianVacuum D) = 0) : A = 0 := …
```

### `TGLExt.F1Fecho394.RegularScalarStarDensityR1` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarStarDensityR1.lean)

> Density from an actual bounded star-strong approximate identity of finite
> square weight. The supplied hypotheses describe the regularizing operators;
> no GNS density or closability conclusion is accepted as a field.

**def** `F1Fecho.RegularScalarStarDensity.leftRegularization`

```lean
def leftRegularization (A : finiteIdeal D) (h : ℝ) : finiteIdeal D :=
  scalarGNSLeftProduct D (star (b h)) A
```

**theorem** `F1Fecho.RegularScalarStarDensity.leftRegularization_mem_starCore` (proof elided · prova elidida)

```lean
theorem leftRegularization_mem_starCore
    (hb : ∀ h, 0<h → HasFiniteDualSquare (b h).val)
    (A : finiteIdeal D) (h : ℝ) (hh : 0<h) :
    (leftRegularization D b A h).val ∈ finiteStarCore D := …
```

**theorem** `F1Fecho.RegularScalarStarDensity.embedding_leftRegularization_tendsto` (proof elided · prova elidida)

```lean
theorem embedding_leftRegularization_tendsto
    (hbound : ∀ h, ‖(b h).val‖ ≤ 1)
    (hstrong : ∀ v, Tendsto (fun h : ℝ => star (b h).val v) (𝓝[>] 0) (𝓝 v))
    (A : finiteIdeal D) :
    Tendsto (fun h : ℝ => GNSEmbedding D (leftRegularization D b A h))
      (𝓝[>] 0) (𝓝 (GNSEmbedding D A)) := …
```

**theorem** `F1Fecho.RegularScalarStarDensity.starEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem starEmbedding_denseRange
    (hb : ∀ h, 0<h → HasFiniteDualSquare (b h).val)
    (hbound : ∀ h, ‖(b h).val‖ ≤ 1)
    (hstrong : ∀ v, Tendsto (fun h : ℝ => star (b h).val v) (𝓝[>] 0) (𝓝 v)) :
    DenseRange (scalarGNSStarEmbedding D) := …
```

**theorem** `F1Fecho.RegularScalarStarDensity.graph_domain_dense` (proof elided · prova elidida)

```lean
theorem graph_domain_dense
    (hb : ∀ h, 0<h → HasFiniteDualSquare (b h).val)
    (hbound : ∀ h, ‖(b h).val‖ ≤ 1)
    (hstrong : ∀ v, Tendsto (fun h : ℝ => star (b h).val v) (𝓝[>] 0) (𝓝 v)) :
    Dense (Prod.fst '' scalarTomitaGraph D) := …
```

### `TGLExt.F1Fecho394.RegularScalarTomitaClosureR2` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarTomitaClosureR2.lean)

**theorem** `F1Fecho.RegularScalarTomitaClosure.scalarGaussianImage_separating` (proof elided · prova elidida)

```lean
theorem scalarGaussianImage_separating (D : Context H)
    (B : RegularHilbert (RegularHilbert H) →L[ℂ]
      RegularHilbert (RegularHilbert H))
    (hB : B ∈ dualOrbitVonNeumann D.algebra)
    (hz : B (scalarGaussianVacuum D) = 0) : B = 0 := …
```

**theorem** `F1Fecho.RegularScalarTomitaClosure.scalarGaussian_maps_graph` (proof elided · prova elidida)

```lean
theorem scalarGaussian_maps_graph (D : Context H) :
    Set.MapsTo (Prod.map (scalarGaussianGNSMap D) (scalarGaussianGNSMap D))
      (scalarTomitaGraph D)
      (vectorTomitaGraph (dualOrbitVonNeumann D.algebra) (scalarGaussianVacuum D)) := …
```

**theorem** `F1Fecho.RegularScalarTomitaClosure.scalarGaussian_maps_graph_closure` (proof elided · prova elidida)

```lean
theorem scalarGaussian_maps_graph_closure (D : Context H) :
    Set.MapsTo (Prod.map (scalarGaussianGNSMap D) (scalarGaussianGNSMap D))
      (closure (scalarTomitaGraph D))
      (closure (vectorTomitaGraph (dualOrbitVonNeumann D.algebra)
        (scalarGaussianVacuum D))) := …
```

**theorem** `F1Fecho.RegularScalarTomitaClosure.scalarTomitaGraph_closure_vertical` (proof elided · prova elidida)

> The original scalar-weight GNS graph is closable. The auxiliary graph is
> used only through a continuous injective map of the original Hilbert space.

```lean
theorem scalarTomitaGraph_closure_vertical (D : Context H) (y : GNSHilbert D)
    (hy : (0,y) ∈ closure (scalarTomitaGraph D)) : y = 0 := …
```

**theorem** `F1Fecho.RegularScalarTomitaClosure.scalarTomitaGraph_closure_single_valued` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_closure_single_valued (D : Context H)
    (x y z : GNSHilbert D)
    (hy : (x,y) ∈ closure (scalarTomitaGraph D))
    (hz : (x,z) ∈ closure (scalarTomitaGraph D)) : y = z := …
```

### `TGLExt.F1Fecho394.RegularScalarTomitaGraphR1` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarTomitaGraphR1.lean)

> The initial involutive scalar-weight graph, on the actual finite-square
> star domain. Density and closure are distinct conclusions, not fields.

**def** `F1Fecho.RegularScalarTomitaGraph.finiteStarCore`

```lean
def finiteStarCore : NonUnitalStarSubalgebra ℂ D.algebra.toStarSubalgebra where …
```

**def** `F1Fecho.RegularScalarTomitaGraph.scalarGNSStarEmbedding`

```lean
def scalarGNSStarEmbedding (A : finiteStarCore D) : GNSHilbert D :=
  GNSEmbedding D ⟨A.val,A.property.1⟩
```

**theorem** `F1Fecho.RegularScalarTomitaGraph.scalarGNSStarEmbedding_injective` (proof elided · prova elidida)

```lean
theorem scalarGNSStarEmbedding_injective : Function.Injective (scalarGNSStarEmbedding D) := …
```

**def** `F1Fecho.RegularScalarTomitaGraph.scalarTomitaGraph`

```lean
def scalarTomitaGraph : Set (GNSHilbert D × GNSHilbert D) :=
  Set.range (fun A : finiteStarCore D =>
    (scalarGNSStarEmbedding D A, scalarGNSStarEmbedding D (star A)))
```

**theorem** `F1Fecho.RegularScalarTomitaGraph.scalarTomitaGraph_single_valued` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_single_valued (x y z : GNSHilbert D)
    (hy : (x,y) ∈ scalarTomitaGraph D) (hz : (x,z) ∈ scalarTomitaGraph D) : y=z := …
```

**theorem** `F1Fecho.RegularScalarTomitaGraph.scalarTomitaGraph_swap` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_swap (p : GNSHilbert D × GNSHilbert D)
    (hp : p ∈ scalarTomitaGraph D) : p.swap ∈ scalarTomitaGraph D := …
```

### `TGLExt.F1Fecho394.RootRateFrequencyR2` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RootRateFrequencyR2.lean)

> Exact two-level consequence of the already stated root law, on the SAME
> positive energy spectrum and clock. beta is a parameter; no numerical value
> is inserted. A device identification, its measured rates and its energy zero
> are not consequences of this scalar algebra.

**def** `F1Fecho.RootRateFrequency.rootRate`

```lean
noncomputable def rootRate (beta hbar high low : ℝ) : ℝ :=
  beta * (Real.sqrt high-Real.sqrt low)^2 / (2*hbar)
```

**def** `F1Fecho.RootRateFrequency.phaseFrequency`

```lean
noncomputable def phaseFrequency (hbar high low : ℝ) : ℝ := (high-low)/hbar
```

**theorem** `F1Fecho.RootRateFrequency.phase_pos` (proof elided · prova elidida)

```lean
theorem phase_pos (hbar high low : ℝ) (hh : 0<hbar) (he : low<high) :
    0 < phaseFrequency hbar high low := …
```

**theorem** `F1Fecho.RootRateFrequency.ratio_factor` (proof elided · prova elidida)

```lean
theorem ratio_factor (beta hbar high low : ℝ) (hh : 0<hbar)
    (hl : 0≤low) (he : low<high) :
    rootRate beta hbar high low / phaseFrequency hbar high low =
      (beta/2) * ((Real.sqrt high-Real.sqrt low)/(Real.sqrt high+Real.sqrt low)) := …
```

**theorem** `F1Fecho.RootRateFrequency.ratio_bounds` (proof elided · prova elidida)

```lean
theorem ratio_bounds (beta hbar high low : ℝ) (hb : 0<beta) (hh : 0<hbar)
    (hl : 0≤low) (he : low<high) :
    0 < rootRate beta hbar high low / phaseFrequency hbar high low ∧
    rootRate beta hbar high low / phaseFrequency hbar high low ≤ beta/2 := …
```

**theorem** `F1Fecho.RootRateFrequency.upper_bound_iff_ground_zero` (proof elided · prova elidida)

```lean
theorem upper_bound_iff_ground_zero (beta hbar high low : ℝ)
    (hb : 0<beta) (hh : 0<hbar) (hl : 0≤low) (he : low<high) :
    rootRate beta hbar high low / phaseFrequency hbar high low = beta/2 ↔ low=0 := …
```

**theorem** `F1Fecho.RootRateFrequency.ratio_less_than_one` (proof elided · prova elidida)

```lean
theorem ratio_less_than_one (beta hbar high low : ℝ)
    (hb : 0<beta) (hb2 : beta<2) (hh : 0<hbar) (hl : 0≤low) (he : low<high) :
    rootRate beta hbar high low / phaseFrequency hbar high low < 1 := …
```

### `TGLExt.F1Fecho394.ScalarL2CalculusR4` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScalarL2CalculusR4.lean)

> The compact continuous functional calculus acts pointwise on a scalar
> multiplier over any measure space. This specializes the earlier regular-line
> calculus without imposing a new spectral representation as a hypothesis.

**def** `F1Fecho.ScalarL2.compactData`

```lean
def compactData (f:C(unitInterval,ℂ)) : Data μ where
  value x := f (g x)
  measurable := f.continuous.comp_aestronglyMeasurable hg
  bound := ‖f‖
  nonneg := norm_nonneg _
  bounded x := f.norm_coe_le_norm (g x)
```

**def** `F1Fecho.ScalarL2.compactRepresentation`

```lean
def compactRepresentation : C(unitInterval,ℂ)→⋆ₐ[ℂ](Lp E 2 μ→L[ℂ]Lp E 2 μ) where
  toFun f := op μ (compactData μ g hg f)
  map_one' := op_one μ _ (fun x=>rfl)
  map_zero' := by
    ext1 u
    apply Lp.ext
    filter_upwards [op_ae μ (compactData μ g hg 0) u,Lp.coeFn_zero (E:=E) (p:=2) (μ:=μ)] with x hx hz
    change op μ (compactData μ g hg 0) u x=(0:Lp E 2 μ) x
    simpa only [compactData,ContinuousMap.zero_apply,zero_smul,hz,Pi.zero_apply] using hx
  map_add' f k := op_add μ _ _ _ (fun x=>rfl)
  map_mul' f k := op_mul μ _ _ _ (fun x=>rfl)
  commutes' c := by
    ext1 u
    apply Lp.ext
    filter_upwards [op_ae μ (compactData μ g hg (algebraMap ℂ C(unitInterval,ℂ) c)) u,
      Lp.coeFn_smul c u] with x hx hy
    change op μ (compactData μ g hg (algebraMap ℂ C(unitInterval,ℂ) c)) u x=(c•u) x
    rw [hx,hy]
    rfl
  map_star' f := op_star μ _ _ (fun x=>rfl)
```

**theorem** `F1Fecho.ScalarL2.compactRepresentation_ae` (proof elided · prova elidida)

```lean
theorem compactRepresentation_ae (f:C(unitInterval,ℂ)) (u:Lp E 2 μ) :
    compactRepresentation μ g hg f u =ᵐ[μ] fun x=>f (g x)•u x := …
```

**def** `F1Fecho.ScalarL2.coordinate`

```lean
def coordinate : C(unitInterval,ℂ) := ⟨fun x=>((x:ℝ):ℂ),by fun_prop⟩
```

**def** `F1Fecho.ScalarL2.R`

```lean
def R : Lp E 2 μ→L[ℂ]Lp E 2 μ := compactRepresentation μ g hg coordinate
```

**theorem** `F1Fecho.ScalarL2.cfc_ae` (proof elided · prova elidida)

```lean
theorem cfc_ae (f:ℂ→ℂ) (hf:Continuous f) (u:Lp E 2 μ) :
    cfc f (R (E:=E) μ g hg) u =ᵐ[μ] fun x=>f ((g x:ℝ):ℂ)•u x := …
```

### `TGLExt.F1Fecho394.ScalarL2ImaginaryR5` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScalarL2ImaginaryR5.lean)

> Imaginary powers of a scalar resolvent multiplier for an arbitrary
> measurable real spectral coordinate. Endpoint singularities are removed by
> the existing damping/dense-range construction; no logarithm is applied by
> continuous functional calculus directly at the endpoints.

**def** `F1Fecho.ScalarL2Spectral.weight`

```lean
def weight (x:X) : unitInterval :=
  ⟨Real.sigmoid (-h x),Real.sigmoid_nonneg _,Real.sigmoid_le_one _⟩
```

**lemma** `F1Fecho.ScalarL2Spectral.weight_measurable` (proof elided · prova elidida)

```lean
lemma weight_measurable : Measurable (weight h) := …
```

**def** `F1Fecho.ScalarL2Spectral.R`

```lean
def R : Lp E 2 μ→L[ℂ]Lp E 2 μ :=
  ScalarL2.R μ (weight h) (weight_measurable h hh).aestronglyMeasurable
```

**theorem** `F1Fecho.ScalarL2Spectral.R_nonneg` (proof elided · prova elidida)

```lean
theorem R_nonneg : 0≤R (E:=E) μ h hh := …
```

**theorem** `F1Fecho.ScalarL2Spectral.R_le_one` (proof elided · prova elidida)

```lean
theorem R_le_one : R (E:=E) μ h hh≤1 := …
```

**theorem** `F1Fecho.ScalarL2Spectral.R_injective` (proof elided · prova elidida)

```lean
theorem R_injective : Function.Injective (R (E:=E) μ h hh) := …
```

**theorem** `F1Fecho.ScalarL2Spectral.complement_injective` (proof elided · prova elidida)

```lean
theorem complement_injective : Function.Injective (1-R (E:=E) μ h hh : Lp E 2 μ→L[ℂ]Lp E 2 μ) := …
```

**def** `F1Fecho.ScalarL2Spectral.phaseData`

```lean
def phaseData (t:ℝ) : Data μ where
  value x := modularPhase t (h x)
  measurable := (by unfold modularPhase; fun_prop : Continuous (modularPhase t)).measurable.comp hh |>.aestronglyMeasurable
  bound := 1
  nonneg := zero_le_one
  bounded x := le_of_eq (modularPhase_norm t (h x))
```

**def** `F1Fecho.ScalarL2Spectral.phase`

```lean
def phase (t:ℝ) : Lp E 2 μ→L[ℂ]Lp E 2 μ := op μ (phaseData μ h hh t)
```

**theorem** `F1Fecho.ScalarL2Spectral.imaginaryPower_eq_phase` (proof elided · prova elidida)

```lean
theorem imaginaryPower_eq_phase (t:ℝ) (u:Lp E 2 μ) :
    resolventImaginaryPower (R (E:=E) μ h hh) (R_nonneg μ h hh) (R_le_one μ h hh)
      (R_injective μ h hh) (complement_injective μ h hh) t u=phase μ h hh t u := …
```

### `TGLExt.F1Fecho394.ScalarL2MultiplierR3` · v393 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScalarL2MultiplierR3.lean)

> Scalar multipliers on an arbitrary measure space. This is the measure-space
> generalization needed for tensor spectral coordinates; it does not change Fock.

**structure** `F1Fecho.ScalarL2.Data`

```lean
structure Data where
  value : X→ℂ
  measurable : AEStronglyMeasurable value μ
  bound : ℝ
  nonneg : 0≤bound
  bounded : ∀x, ‖value x‖≤bound
```

**theorem** `F1Fecho.ScalarL2.mem` (proof elided · prova elidida)

```lean
theorem mem (f:Lp E 2 μ) : MemLp (fun x=>d.value x • f x) 2 μ := …
```

**def** `F1Fecho.ScalarL2.applyLp`

```lean
def applyLp (f:Lp E 2 μ) : Lp E 2 μ := (mem μ d f).toLp _
```

**theorem** `F1Fecho.ScalarL2.apply_ae` (proof elided · prova elidida)

```lean
theorem apply_ae (f:Lp E 2 μ) : applyLp μ d f =ᵐ[μ] fun x=>d.value x • f x := …
```

**def** `F1Fecho.ScalarL2.linear`

```lean
def linear : Lp E 2 μ→ₗ[ℂ]Lp E 2 μ where
  toFun := applyLp μ d
  map_add' f g := by
    apply Lp.ext
    filter_upwards [apply_ae μ d (f+g),apply_ae μ d f,apply_ae μ d g,
      Lp.coeFn_add f g,Lp.coeFn_add (applyLp μ d f) (applyLp μ d g)] with x h1 h2 h3 h4 h5
    simp only [Pi.add_apply] at h4 h5
    rw [h1,h5,h2,h3,h4,smul_add]
  map_smul' c f := by
    apply Lp.ext
    filter_upwards [apply_ae μ d (c•f),apply_ae μ d f,Lp.coeFn_smul c f,
      Lp.coeFn_smul c (applyLp μ d f)] with x h1 h2 h3 h4
    simp only [Pi.smul_apply] at h3 h4
    simp only [RingHom.id_apply]
    rw [h1,h4,h2,h3,smul_smul,smul_smul,mul_comm]
```

**theorem** `F1Fecho.ScalarL2.norm_apply` (proof elided · prova elidida)

```lean
theorem norm_apply (f:Lp E 2 μ) : ‖applyLp μ d f‖≤d.bound*‖f‖ := …
```

**def** `F1Fecho.ScalarL2.op`

```lean
def op : Lp E 2 μ→L[ℂ]Lp E 2 μ := (linear μ d).mkContinuous d.bound (norm_apply μ d)
```

**theorem** `F1Fecho.ScalarL2.op_ae` (proof elided · prova elidida)

```lean
theorem op_ae (f:Lp E 2 μ) : op μ d f =ᵐ[μ] fun x=>d.value x • f x := …
```

**theorem** `F1Fecho.ScalarL2.norm_op` (proof elided · prova elidida)

```lean
theorem norm_op : ‖op (E:=E) μ d‖≤d.bound := …
```

**theorem** `F1Fecho.ScalarL2.op_eq` (proof elided · prova elidida)

```lean
theorem op_eq (e:Data μ) (h:∀x,d.value x=e.value x) : op (E:=E) μ d=op μ e := …
```

**theorem** `F1Fecho.ScalarL2.op_one` (proof elided · prova elidida)

```lean
theorem op_one (h:∀x,d.value x=1) : op (E:=E) μ d=1 := …
```

**theorem** `F1Fecho.ScalarL2.op_add` (proof elided · prova elidida)

```lean
theorem op_add (e k:Data μ) (h:∀x,k.value x=d.value x+e.value x) :
    op (E:=E) μ k=op μ d+op μ e := …
```

**theorem** `F1Fecho.ScalarL2.op_mul` (proof elided · prova elidida)

```lean
theorem op_mul (e k:Data μ) (h:∀x,k.value x=d.value x*e.value x) :
    op (E:=E) μ k=op μ d*op μ e := …
```

**theorem** `F1Fecho.ScalarL2.op_star` (proof elided · prova elidida)

```lean
theorem op_star (e:Data μ) (h:∀x,e.value x=star (d.value x)) :
    op (E:=E) μ e=star (op (E:=E) μ d) := …
```

**theorem** `F1Fecho.ScalarL2.op_injective` (proof elided · prova elidida)

```lean
theorem op_injective (h:∀x,d.value x≠0) : Function.Injective (op (E:=E) μ d) := …
```

### `TGLExt.F1Fecho394.SectorDirectSum` · v393 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SectorDirectSum.lean)

> The Hilbert sum and diagonal functor of an actual family of complete Hilbert
> sectors. No assertion here supplies the bosonic sectors or Weyl algebras. Those
> must be constructed separately before specializing this reusable operation.

**abbrev** `F1Rede.SectorDirectSum.SumSpace`

```lean
abbrev SumSpace (E : ℕ → Type*) [∀ n, NormedAddCommGroup (E n)] := lp E 2
```

**def** `F1Rede.SectorDirectSum.diagonalFun`

```lean
def diagonalFun (u : ∀ n, E n ≃ₗᵢ[ℂ] E n) (f : SumSpace E) : SumSpace E :=
  ⟨fun n => u n (f n), Memℓp.mono (lp.memℓp f).norm (fun n => by simp)⟩
```

**theorem** `F1Rede.SectorDirectSum.diagonalFun_apply` (proof elided · prova elidida)

```lean
@[simp] theorem diagonalFun_apply (u : ∀ n, E n ≃ₗᵢ[ℂ] E n)
    (f : SumSpace E) (n : ℕ) : diagonalFun u f n = u n (f n) := …
```

**def** `F1Rede.SectorDirectSum.diagonal`

> Componentwise unitary action on the completed Hilbert sum.

```lean
def diagonal (u : ∀ n, E n ≃ₗᵢ[ℂ] E n) : SumSpace E ≃ₗᵢ[ℂ] SumSpace E where
  toFun := diagonalFun u
  invFun := diagonalFun (fun n => (u n).symm)
  left_inv f := by ext n; simp
  right_inv f := by ext n; simp
  map_add' f g := by ext n; simp [diagonalFun]
  map_smul' c f := by ext n; simp [diagonalFun]
  norm_map' f := by
    rw [lp.norm_eq_tsum_rpow (by norm_num : 0 < (2 : ℝ≥0∞).toReal),
      lp.norm_eq_tsum_rpow (by norm_num : 0 < (2 : ℝ≥0∞).toReal)]
    simp
```

**theorem** `F1Rede.SectorDirectSum.diagonal_apply` (proof elided · prova elidida)

```lean
@[simp] theorem diagonal_apply (u : ∀ n, E n ≃ₗᵢ[ℂ] E n)
    (f : SumSpace E) (n : ℕ) : diagonal u f n = u n (f n) := …
```

**theorem** `F1Rede.SectorDirectSum.diagonal_refl` (proof elided · prova elidida)

```lean
theorem diagonal_refl :
    diagonal (fun n => LinearIsometryEquiv.refl ℂ (E n)) =
      LinearIsometryEquiv.refl ℂ (SumSpace E) := …
```

**theorem** `F1Rede.SectorDirectSum.diagonal_trans` (proof elided · prova elidida)

```lean
theorem diagonal_trans (u v : ∀ n, E n ≃ₗᵢ[ℂ] E n) :
    diagonal (fun n => (u n).trans (v n)) = (diagonal u).trans (diagonal v) := …
```

**def** `F1Rede.SectorDirectSum.sectorEmbedding`

> Isometric inclusion of each genuine particle sector.

```lean
def sectorEmbedding (n : ℕ) : E n →ₗᵢ[ℂ] SumSpace E where
  toLinearMap := lp.lsingle 2 n
  norm_map' x := lp.norm_single (by norm_num) n x
```

**theorem** `F1Rede.SectorDirectSum.sectorEmbedding_apply` (proof elided · prova elidida)

```lean
@[simp] theorem sectorEmbedding_apply (n : ℕ) (x : E n) :
    sectorEmbedding n x = lp.single 2 n x := …
```

**theorem** `F1Rede.SectorDirectSum.diagonal_single` (proof elided · prova elidida)

```lean
theorem diagonal_single (u : ∀ n, E n ≃ₗᵢ[ℂ] E n) (n : ℕ) (x : E n) :
    diagonal u (sectorEmbedding n x) = sectorEmbedding n (u n x) := …
```

**theorem** `F1Rede.SectorDirectSum.vacuum_fixed` (proof elided · prova elidida)

```lean
theorem vacuum_fixed (u : ∀ n, E n ≃ₗᵢ[ℂ] E n) (e : E 0)
    (he : u 0 e = e) : diagonal u (sectorEmbedding 0 e) = sectorEmbedding 0 e := …
```

**theorem** `F1Rede.SectorDirectSum.vacuum_norm` (proof elided · prova elidida)

```lean
theorem vacuum_norm (e : E 0) (he : ‖e‖ = 1) : ‖sectorEmbedding 0 e‖ = 1 := …
```

**theorem** `F1Rede.SectorDirectSum.different_sectors_orthogonal` (proof elided · prova elidida)

```lean
theorem different_sectors_orthogonal (n m : ℕ) (hnm : n ≠ m) (x : E n) (y : E m) :
    ⟪sectorEmbedding n x, sectorEmbedding m y⟫_ℂ = 0 := …
```

### `TGLExt.F1Fecho394.SectorInfiniteDimension` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SectorInfiniteDimension.lean)

> A unit vector in each particle sector produces an infinite orthonormal
> family in the Hilbert sum. The application must supply these vectors from
> the actual sectors; non-vacuity is not an assumption about a Fock certificate.

**theorem** `F1Rede.SectorDirectSum.sector_vectors_orthonormal` (proof elided · prova elidida)

```lean
theorem sector_vectors_orthonormal (e : ∀ n, E n) (he : ∀ n, ‖e n‖ = 1) :
    Orthonormal ℂ (fun n => sectorEmbedding n (e n)) := …
```

**theorem** `F1Rede.SectorDirectSum.infinite_dimensional` (proof elided · prova elidida)

```lean
theorem infinite_dimensional (e : ∀ n, E n) (he : ∀ n, ‖e n‖ = 1) :
    ¬ FiniteDimensional ℂ (SumSpace E) := …
```

### `TGLExt.F1Fecho394.SectorStrongContinuity` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SectorStrongContinuity.lean)

> Strong continuity of a diagonal family on the completed Hilbert sum.
> The sectorwise continuity hypothesis is explicit; no uniform continuity in n is assumed.
> The summable dominating sequence is exactly 4 * norm(f n)^2.

**theorem** `F1Rede.SectorStrongContinuity.norm_sq_eq_tsum` (proof elided · prova elidida)

```lean
theorem norm_sq_eq_tsum (f : SumSpace E) : ‖f‖^2 = ∑' n, ‖f n‖^2 := …
```

**theorem** `F1Rede.SectorStrongContinuity.summable_norm_sq` (proof elided · prova elidida)

```lean
theorem summable_norm_sq (f : SumSpace E) : Summable (fun n => ‖f n‖^2) := …
```

**theorem** `F1Rede.SectorStrongContinuity.sector_difference_bound` (proof elided · prova elidida)

```lean
theorem sector_difference_bound (v w : ∀ n, E n ≃ₗᵢ[ℂ] E n) (f : SumSpace E) (n : ℕ) :
    ‖v n (f n) - w n (f n)‖^2 ≤ 4 * ‖f n‖^2 := …
```

**theorem** `F1Rede.SectorStrongContinuity.diagonal_strongly_continuous` (proof elided · prova elidida)

> Strong continuity sector by sector implies strong continuity on the entire Hilbert sum.

```lean
theorem diagonal_strongly_continuous {A : Type*} [TopologicalSpace A]
    (u : A → ∀ n, E n ≃ₗᵢ[ℂ] E n)
    (hu : ∀ n (x : E n), Continuous (fun a => u a n x))
    (f : SumSpace E) : Continuous (fun a => diagonal (u a) f) := …
```

### `TGLExt.F1Fecho394.SpectralConjugation` · v393 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SpectralConjugation.lean)

**abbrev** `F1Rede.SpectralConjugation.LH`

```lean
abbrev LH (H : Type) [NormedAddCommGroup H] := Lp H 2 (volume : Measure ℝ)
```

**def** `F1Rede.SpectralConjugation.reflection`

```lean
def reflection : LH H →ₗᵢ[ℂ] LH H :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun x : ℝ => -x) (Measure.measurePreserving_neg volume)
```

**def** `F1Rede.SpectralConjugation.JMap`

```lean
def JMap : LH H →SL[starRingEnd ℂ] LH H :=
  (jc.toContinuousLinearEquiv.toContinuousLinearMap.compLpL 2 volume).comp reflection.toContinuousLinearMap
```

**theorem** `F1Rede.SpectralConjugation.JMap_ae` (proof elided · prova elidida)

```lean
theorem JMap_ae (f : LH H) : JMap jc f =ᵐ[volume] fun x => jc (f (-x)) := …
```

**theorem** `F1Rede.SpectralConjugation.JMap_involutive` (proof elided · prova elidida)

```lean
theorem JMap_involutive : Function.Involutive (JMap jc) := …
```

**theorem** `F1Rede.SpectralConjugation.JMap_norm` (proof elided · prova elidida)

```lean
theorem JMap_norm (f : LH H) : ‖JMap jc f‖ = ‖f‖ := …
```

**def** `F1Rede.SpectralConjugation.J`

```lean
def J : LH H ≃ₛₗᵢ[starRingEnd ℂ] LH H where
  toLinearEquiv := { (JMap jc).toLinearMap with
    invFun := JMap jc
    left_inv := JMap_involutive jc hJ
    right_inv := JMap_involutive jc hJ }
  norm_map' := JMap_norm jc hJ
```

**theorem** `F1Rede.SpectralConjugation.J_ae` (proof elided · prova elidida)

```lean
theorem J_ae (f : LH H) : J jc hJ f =ᵐ[volume] fun x => jc (f (-x)) := …
```

**theorem** `F1Rede.SpectralConjugation.J_involutive` (proof elided · prova elidida)

```lean
theorem J_involutive : Function.Involutive (J jc hJ) := …
```

### `TGLExt.F1Fecho394.StandardComplexSpanR1` · v393 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/StandardComplexSpanR1.lean)

> The cyclic half of standardness implies density of the complex span.
> Generic Hilbert-space formulation avoids expanding a particular L2 carrier.

**theorem** `F1Fecho.StandardComplexSpan.dense` (proof elided · prova elidida)

```lean
theorem dense (K : StandardSubspace H) :
    (Submodule.span ℂ (K.toClosedSubmodule : Set H)).topologicalClosure = ⊤ := …
```

### `TGLExt.F1Fecho394.StarGraphDensityR3` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/StarGraphDensityR3.lean)

> Real graph closure of an algebra-vector pair from simultaneous two-vector
> approximation. The two-vector premise remains explicit here; a separate
> bicommutant theorem must discharge it. No equality of Tomita operators is
> asserted by this generic module.

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ H := InnerProductSpace.rclikeToReal ℂ H
```

**def** `F1Fecho.StarGraphDensity.starGraph`

```lean
def starGraph (A : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω : H) : Submodule ℝ (H × H) where
  carrier := {p | ∃ b ∈ A, p = (b Ω, (star b) Ω)}
  zero_mem' := by
    refine ⟨0,A.zero_mem,?_⟩
    simp only [star_zero,ContinuousLinearMap.zero_apply]
    rfl
  add_mem' := by
    rintro p q ⟨b,hb,rfl⟩ ⟨c,hc,rfl⟩
    refine ⟨b+c,A.add_mem hb hc,?_⟩
    simp
  smul_mem' := by
    rintro t p ⟨b,hb,rfl⟩
    refine ⟨(t:ℂ) • b,A.smul_mem hb (t:ℂ),?_⟩
    change ((t:ℂ) • b Ω,(t:ℂ) • (star b) Ω) = _
    simp
```

**theorem** `F1Fecho.StarGraphDensity.mem_starGraph` (proof elided · prova elidida)

```lean
theorem mem_starGraph (A : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω : H) (p : H × H) :
    p ∈ starGraph A Ω ↔ ∃ b ∈ A, p = (b Ω,(star b) Ω) := …
```

**theorem** `F1Fecho.StarGraphDensity.mem_closed_of_real_functionals` (proof elided · prova elidida)

```lean
private theorem mem_closed_of_real_functionals {E : Type*}
    [NormedAddCommGroup E] [NormedSpace ℝ E]
    (L : Submodule ℝ E) (hL : IsClosed (L : Set E)) (x : E)
    (hx : ∀ l : E →L[ℝ] ℝ, (∀ y ∈ L, l y = 0) → l x = 0) : x ∈ L := …
```

**theorem** `F1Fecho.StarGraphDensity.real_functional_pair` (proof elided · prova elidida)

```lean
private theorem real_functional_pair (l : (H × H) →L[ℝ] ℝ) :
    ∃ v w : H, ∀ x y : H, l (x,y) = inner ℝ v x + inner ℝ w y := …
```

**theorem** `F1Fecho.StarGraphDensity.real_inner_star_swap` (proof elided · prova elidida)

```lean
theorem real_inner_star_swap (b : H →L[ℂ] H) (Ω w : H) :
    inner ℝ w ((star b) Ω) = inner ℝ Ω (b w) := …
```

**theorem** `F1Fecho.StarGraphDensity.star_pair_mem_real_closure_of_two_vector_density` (proof elided · prova elidida)

> Density is required only for the simultaneous images of two vectors.
> The conclusion is closure in the real graph topology on both coordinates.

```lean
theorem star_pair_mem_real_closure_of_two_vector_density
    (A : StarSubalgebra ℂ (H →L[ℂ] H)) (a : H →L[ℂ] H) (Ω : H)
    (h_two : ∀ x y : H, (a x,a y) ∈
      closure {p : H × H | ∃ b ∈ A, p = (b x,b y)}) :
    (a Ω,(star a) Ω) ∈ (starGraph A Ω).topologicalClosure := …
```

**theorem** `F1Fecho.StarGraphDensity.star_pair_mem_set_closure_of_two_vector_density` (proof elided · prova elidida)

```lean
theorem star_pair_mem_set_closure_of_two_vector_density
    (A : StarSubalgebra ℂ (H →L[ℂ] H)) (a : H →L[ℂ] H) (Ω : H)
    (h_two : ∀ x y : H, (a x,a y) ∈
      closure {p : H × H | ∃ b ∈ A, p = (b x,b y)}) :
    (a Ω,(star a) Ω) ∈ closure {p : H × H | ∃ b ∈ A, p = (b Ω,(star b) Ω)} := …
```

### `TGLExt.F1Fecho394.StripBoundaryLimitR1` · v393 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/StripBoundaryLimitR1.lean)

> Convergence on both real boundary lines determines a bounded analytic
> limit throughout the strip. Used with graph-vector convergence, not with an
> assumed bound on approximating algebra operators.

**theorem** `F1Fecho.StripBoundaryLimit.of_boundary_uniform` (proof elided · prova elidida)

```lean
theorem of_boundary_uniform (F : ℕ→ℂ→ℂ) (L U : ℝ→ℂ)
    (hd : ∀ n, DiffContOnCl ℂ (F n) strip)
    (hb : ∀ n, ∃ M : ℝ, ∀ z∈closedStrip, ‖F n z‖≤M)
    (hL : TendstoUniformlyOn (fun (n : ℕ) (t : ℝ) => F n t) L atTop univ)
    (hU : TendstoUniformlyOn (fun (n : ℕ) (t : ℝ) => F n ((t:ℂ)+Complex.I)) U atTop univ) :
    ∃ f : ℂ→ℂ, DiffContOnCl ℂ f strip ∧
      (∃ M : ℝ, ∀ z∈closedStrip, ‖f z‖≤M) ∧
      (∀ t : ℝ, f t=L t) ∧ (∀ t : ℝ, f ((t:ℂ)+Complex.I)=U t) := …
```

### `TGLExt.F1Fecho394.StripMaximumR2` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/StripMaximumR2.lean)

> A common bound on both horizontal edges controls the whole closed strip.
> The global boundedness premise is essential to the three-lines argument.

**def** `F1Fecho.StripMaximum.strip`

```lean
def strip : Set ℂ := {z | 0<z.im ∧ z.im<1}
```

**def** `F1Fecho.StripMaximum.closedStrip`

```lean
def closedStrip : Set ℂ := {z | 0≤z.im ∧ z.im≤1}
```

**theorem** `F1Fecho.StripMaximum.norm_le_edge_bound` (proof elided · prova elidida)

```lean
theorem norm_le_edge_bound {f : ℂ→ℂ} {C : ℝ} (hC : 0≤C)
    (hd : DiffContOnCl ℂ f strip)
    (hbound : ∃ M : ℝ, ∀ z ∈ closedStrip, ‖f z‖≤M)
    (hleft : ∀ z : ℂ, z.im=0 → ‖f z‖≤C)
    (hright : ∀ z : ℂ, z.im=1 → ‖f z‖≤C)
    {z : ℂ} (hz : z∈closedStrip) : ‖f z‖≤C := …
```

### `TGLExt.F1Fecho394.StripPhaseBoundsR1` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/StripPhaseBoundsR1.lean)

> Scalar estimates for the actual modular strip. The frequency h is signed;
> the exponential moment is exp(h), so no positivity of log(Delta) is assumed.
> This is analytic infrastructure, not a KMS certificate or a new physical input.

**def** `F1Fecho.StripPhase.phase`

```lean
def phase (z : ℂ) (h : ℝ) : ℂ := spectralPhase z (-h)
```

**theorem** `F1Fecho.StripPhase.norm_phase` (proof elided · prova elidida)

```lean
theorem norm_phase (z : ℂ) (h : ℝ) : ‖phase z h‖ = Real.exp (z.im*h) := …
```

**theorem** `F1Fecho.StripPhase.phase_derivative` (proof elided · prova elidida)

```lean
theorem phase_derivative (z : ℂ) (h : ℝ) :
    HasDerivAt (fun w => phase w h) (((-h : ℝ) : ℂ)*Complex.I*phase z h) z := …
```

**theorem** `F1Fecho.StripPhase.phase_bound` (proof elided · prova elidida)

```lean
theorem phase_bound (z : ℂ) (h : ℝ) (hz0 : 0≤z.im) (hz1 : z.im≤1) :
    ‖phase z h‖ ≤ 1+Real.exp h := …
```

**theorem** `F1Fecho.StripPhase.derivative_bound` (proof elided · prova elidida)

```lean
theorem derivative_bound (z : ℂ) (h δ : ℝ) (hd : 0<δ)
    (hz0 : δ≤z.im) (hz1 : z.im≤1-δ) :
    ‖((-h : ℝ) : ℂ)*Complex.I*phase z h‖ ≤ (1/δ)*(1+Real.exp h) := …
```

### `TGLExt.F1Fecho394.StripUniformLimitR2` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/StripUniformLimitR2.lean)

> Boundary Cauchy estimates yield an analytic bounded strip limit. This
> is a closure lemma for later use with actual joint algebra/adjoint vectors.

**theorem** `F1Fecho.StripUniformLimit.closure_strip_subset` (proof elided · prova elidida)

```lean
theorem closure_strip_subset : closure strip ⊆ closedStrip := …
```

**theorem** `F1Fecho.StripUniformLimit.strip_open` (proof elided · prova elidida)

```lean
theorem strip_open : IsOpen strip := …
```

**theorem** `F1Fecho.StripUniformLimit.cauchy_of_edges` (proof elided · prova elidida)

```lean
theorem cauchy_of_edges (F : ℕ→ℂ→ℂ)
    (hd : ∀ n, DiffContOnCl ℂ (F n) strip)
    (hb : ∀ n, ∃ M : ℝ, ∀ z∈closedStrip, ‖F n z‖≤M)
    (hedge : ∀ ε>0, ∃ N : ℕ, ∀ m≥N, ∀ n≥N,
      ∀ z : ℂ, (z.im=0 ∨ z.im=1) → ‖F m z-F n z‖≤ε) :
    UniformCauchySeqOn F atTop closedStrip := …
```

**theorem** `F1Fecho.StripUniformLimit.exists_limit` (proof elided · prova elidida)

```lean
theorem exists_limit (F : ℕ→ℂ→ℂ)
    (hd : ∀ n, DiffContOnCl ℂ (F n) strip)
    (hb : ∀ n, ∃ M : ℝ, ∀ z∈closedStrip, ‖F n z‖≤M)
    (hc : UniformCauchySeqOn F atTop closedStrip) :
    ∃ f : ℂ→ℂ, TendstoUniformlyOn F f atTop closedStrip ∧
      DiffContOnCl ℂ f strip ∧ (∃ M : ℝ, ∀ z∈closedStrip, ‖f z‖≤M) := …
```

