<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 79 of 138 · parte 79 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_078.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_080.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.CanonicalFockDualWeightR3` · v393 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockDualWeightR3.lean)

> The actual dual integral on the positive cone of the newly constructed regular
> core of R(KWR), on L2(R; Fock), evaluated at the SAME concrete Fock vacuum.
> This is a constructed nonzero scalar dual weight, not the exp(-s)-scaling trace.
> Its additivity, nonnegative homogeneity, monotonicity, dual invariance and
> preservation of positive monotone strong limits reuse the generic integral
> lemmas. The unit has infinite weight, so the construction is nonzero.
> No faithfulness, semifiniteness, tracial law, inverse-generator perturbation,
> full modular implementation or Fock-to-tower equivalence is asserted here.

**def** `F1Fecho.CanonicalFockWeight.PositiveInput`

```lean
def PositiveInput :=
  {A : RegularHilbert F →L[ℂ] RegularHilbert F // A ∈ core ∧ 0 ≤ A}
```

**def** `F1Fecho.CanonicalFockWeight.zero`

```lean
def zero : PositiveInput := ⟨0,core.zero_mem,le_rfl⟩
```

**def** `F1Fecho.CanonicalFockWeight.one`

```lean
def one : PositiveInput := ⟨1,core.one_mem,zero_le_one⟩
```

**def** `F1Fecho.CanonicalFockWeight.add`

```lean
def add (A B : PositiveInput) : PositiveInput :=
  ⟨A.val+B.val,core.add_mem A.property.1 B.property.1,
    add_nonneg A.property.2 B.property.2⟩
```

**def** `F1Fecho.CanonicalFockWeight.scale`

```lean
def scale (r : ℝ≥0) (A : PositiveInput) : PositiveInput :=
  ⟨((r : ℝ) : ℂ) • A.val, by
    change ((r : ℝ) : ℂ) • A.val ∈ core
    exact core.toStarSubalgebra.smul_mem A.property.1 _, by
    change 0 ≤ ((r : ℝ) : ℂ) • A.val
    apply (ContinuousLinearMap.nonneg_iff_isPositive _).mpr
    exact ((ContinuousLinearMap.nonneg_iff_isPositive _).mp A.property.2).smul_of_nonneg
      (by exact_mod_cast r.property)⟩
```

**def** `F1Fecho.CanonicalFockWeight.positiveDual`

```lean
def positiveDual (s : ℝ) (A : PositiveInput) : PositiveInput :=
  ⟨(dualAction s ⟨A.val,A.property.1⟩).val,
    (dualAction s ⟨A.val,A.property.1⟩).property,
    dualAmbient_nonneg s A.val A.property.2⟩
```

**def** `F1Fecho.CanonicalFockWeight.regularFockVacuum`

```lean
def regularFockVacuum : RegularHilbert F := testVector vacuum
```

**theorem** `F1Fecho.CanonicalFockWeight.regularFockVacuum_norm` (proof elided · prova elidida)

```lean
theorem regularFockVacuum_norm : ‖regularFockVacuum‖ = 1 := …
```

**theorem** `F1Fecho.CanonicalFockWeight.regularFockVacuum_ne_zero` (proof elided · prova elidida)

```lean
theorem regularFockVacuum_ne_zero : regularFockVacuum ≠ 0 := …
```

**def** `F1Fecho.CanonicalFockWeight.weight`

```lean
def weight (A : PositiveInput) : ℝ≥0∞ :=
  dualQuadraticIntegral A.val regularFockVacuum
```

**theorem** `F1Fecho.CanonicalFockWeight.weight_zero` (proof elided · prova elidida)

```lean
theorem weight_zero : weight zero = 0 := …
```

**theorem** `F1Fecho.CanonicalFockWeight.weight_add` (proof elided · prova elidida)

```lean
theorem weight_add (A B : PositiveInput) : weight (add A B) = weight A + weight B := …
```

**theorem** `F1Fecho.CanonicalFockWeight.weight_scale` (proof elided · prova elidida)

```lean
theorem weight_scale (r : ℝ≥0) (A : PositiveInput) :
    weight (scale r A) = (r : ℝ≥0∞) * weight A := …
```

**theorem** `F1Fecho.CanonicalFockWeight.weight_mono` (proof elided · prova elidida)

```lean
theorem weight_mono (A B : PositiveInput) (h : A.val ≤ B.val) : weight A ≤ weight B := …
```

**theorem** `F1Fecho.CanonicalFockWeight.weight_dual_invariant` (proof elided · prova elidida)

```lean
theorem weight_dual_invariant (s : ℝ) (A : PositiveInput) :
    weight (positiveDual s A) = weight A := …
```

**theorem** `F1Fecho.CanonicalFockWeight.weight_one` (proof elided · prova elidida)

```lean
theorem weight_one : weight one = ⊤ := …
```

**theorem** `F1Fecho.CanonicalFockWeight.weight_nonzero` (proof elided · prova elidida)

```lean
theorem weight_nonzero : weight ≠ fun _ => 0 := …
```

**theorem** `F1Fecho.CanonicalFockWeight.positive_cone_nontrivial` (proof elided · prova elidida)

```lean
theorem positive_cone_nontrivial : one ≠ zero := …
```

**theorem** `F1Fecho.CanonicalFockWeight.weight_monotone_strong_limit` (proof elided · prova elidida)

```lean
theorem weight_monotone_strong_limit
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → PositiveInput) (S : PositiveInput)
    (hmono : Monotone (fun i => (A i).val))
    (hlim : ∀ v, Tendsto (fun i => (A i).val v) atTop (𝓝 (S.val v))) :
    weight S = ⨆ i, weight (A i) := …
```

### `TGLExt.F1Fecho394.CanonicalFockFaithfulWeightR2` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockFaithfulWeightR2.lean)

> Faithfulness of the actual scalar dual weight on the SAME Fock regular
> core. The proof reuses the fixed-core identification and canonical variational
> resolvent, then applies the already derived separating Fock vacuum. No trace,
> semifiniteness or modular-group identification is assumed or concluded.

**theorem** `F1Fecho.CanonicalFockFaithfulWeight.boost_normalizes` (proof elided · prova elidida)

```lean
theorem boost_normalizes (t : ℝ) (A : F →L[ℂ] F) :
    F1Fecho.RegularCovariantCore.automorphism fockFlow t A ∈ M ↔ A ∈ M := …
```

**theorem** `F1Fecho.CanonicalFockFaithfulWeight.fixed_core_is_base` (proof elided · prova elidida)

```lean
theorem fixed_core_is_base (A : RegularHilbert F →L[ℂ] RegularHilbert F) :
    (A ∈ core ∧ ∀ s : ℝ, dualAmbient s A = A) ↔ ∃ C ∈ M, A = fibre C := …
```

**theorem** `F1Fecho.CanonicalFockFaithfulWeight.fixed_core_vacuum_separating` (proof elided · prova elidida)

```lean
theorem fixed_core_vacuum_separating
    (A : RegularHilbert F →L[ℂ] RegularHilbert F)
    (hA : A ∈ core) (hfix : ∀ s : ℝ, dualAmbient s A = A)
    (hz : A regularFockVacuum = 0) : A = 0 := …
```

**theorem** `F1Fecho.CanonicalFockFaithfulWeight.weight_faithful` (proof elided · prova elidida)

```lean
theorem weight_faithful (A : PositiveInput) : weight A = 0 ↔ A.val = 0 := …
```

### `TGLExt.F1Fecho394.CanonicalFockFiniteStarCoreR1` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockFiniteStarCoreR1.lean)

> The finite star core of the concrete regular Fock algebra. The underlying
> weight and algebra are unchanged. Strong-star approximation supplies a domain
> statement; it does not supply a tracial identity or an exponential scaling law.

**abbrev** `F1Fecho.CanonicalFockFiniteStarCore.finiteStarCore`

```lean
abbrev finiteStarCore := F1Fecho.RegularFiniteStarCore.finiteDualStarCore fockFlow M
```

**abbrev** `F1Fecho.CanonicalFockFiniteStarCore.finiteSandwich`

```lean
abbrev finiteSandwich := F1Fecho.RegularFiniteStarCore.regularSandwich fockFlow M
```

**theorem** `F1Fecho.CanonicalFockFiniteStarCore.finiteSandwich_mem` (proof elided · prova elidida)

```lean
theorem finiteSandwich_mem (A : core.toStarSubalgebra) (h : ℝ) (hh : 0 < h) :
    finiteSandwich A h ∈ finiteStarCore := …
```

**theorem** `F1Fecho.CanonicalFockFiniteStarCore.finiteSandwich_norm_le` (proof elided · prova elidida)

```lean
theorem finiteSandwich_norm_le (A : core.toStarSubalgebra) (h : ℝ) :
    ‖(finiteSandwich A h).val‖ ≤ ‖A.val‖ := …
```

**theorem** `F1Fecho.CanonicalFockFiniteStarCore.finiteStarCore_strongStar_approximation` (proof elided · prova elidida)

```lean
theorem finiteStarCore_strongStar_approximation (A : core.toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → finiteSandwich A h ∈ finiteStarCore) ∧
    (∀ h : ℝ, ‖(finiteSandwich A h).val‖ ≤ ‖A.val‖) ∧
    (∀ v, Tendsto (fun h : ℝ => (finiteSandwich A h).val v) (𝓝[>] 0) (𝓝 (A.val v))) ∧
    (∀ v, Tendsto (fun h : ℝ => star (finiteSandwich A h).val v) (𝓝[>] 0)
      (𝓝 (star A.val v))) := …
```

### `TGLExt.F1Fecho394.CanonicalFockFiniteWeightR4` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockFiniteWeightR4.lean)

> Actual Fock weight: order normality, an explicit finite positive element
> of weight one, and a strongly dense finite-square left ideal. These statements
> are on the already constructed core. No trace or modular identification follows
> merely from the terminology of a dual weight.

**theorem** `F1Fecho.CanonicalFockFiniteWeight.weight_internal_normal` (proof elided · prova elidida)

```lean
theorem weight_internal_normal
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → core.toStarSubalgebra) (S : core.toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S)
    (hSpos : 0 ≤ S) :
    weight ⟨S.val,S.property,hSpos⟩ =
      ⨆ i, weight ⟨(A i).val,(A i).property,hpos i⟩ := …
```

**def** `F1Fecho.CanonicalFockFiniteWeight.averageSquare`

```lean
def averageSquare (h : ℝ) : PositiveInput :=
  ⟨star (F1Fecho.RegularCoreAverage.regularAverage fockFlow h) * F1Fecho.RegularCoreAverage.regularAverage fockFlow h,
    core.mul_mem (core.toStarSubalgebra.star_mem' (F1Fecho.RegularCoreAverage.regularAverage_mem fockFlow M h))
      (F1Fecho.RegularCoreAverage.regularAverage_mem fockFlow M h),star_mul_self_nonneg (F1Fecho.RegularCoreAverage.regularAverage fockFlow h)⟩
```

**theorem** `F1Fecho.CanonicalFockFiniteWeight.weight_averageSquare` (proof elided · prova elidida)

```lean
theorem weight_averageSquare (h : ℝ) (hh : 0 < h) :
    weight (averageSquare h) = ENNReal.ofReal h⁻¹ := …
```

**theorem** `F1Fecho.CanonicalFockFiniteWeight.exists_positive_finite_weight` (proof elided · prova elidida)

```lean
theorem exists_positive_finite_weight : ∃ A : PositiveInput, 0 < weight A ∧ weight A < ⊤ := …
```

**theorem** `F1Fecho.CanonicalFockFiniteWeight.finiteSquare_scalar_finite` (proof elided · prova elidida)

```lean
theorem finiteSquare_scalar_finite
    (A : RegularHilbert F →L[ℂ] RegularHilbert F) (hf : HasFiniteDualSquare A) :
    dualQuadraticIntegral (star A * A) regularFockVacuum < ⊤ := …
```

**def** `F1Fecho.CanonicalFockFiniteWeight.finiteLeftIdeal`

```lean
def finiteLeftIdeal : Submodule ℂ core.toStarSubalgebra where
  carrier := {A | HasFiniteDualSquare A.val}
  zero_mem' := HasFiniteDualSquare.zero
  add_mem' := fun hA hB => HasFiniteDualSquare.add _ _ hA hB
  smul_mem' := fun c _ hA => HasFiniteDualSquare.smul c _ hA
```

**theorem** `F1Fecho.CanonicalFockFiniteWeight.finiteLeftIdeal_left_mul` (proof elided · prova elidida)

```lean
theorem finiteLeftIdeal_left_mul (B A : core.toStarSubalgebra)
    (hA : A ∈ finiteLeftIdeal) : B*A ∈ finiteLeftIdeal := …
```

**theorem** `F1Fecho.CanonicalFockFiniteWeight.finite_square_strong_density` (proof elided · prova elidida)

```lean
theorem finite_square_strong_density (A : core.toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → dualQuadraticIntegral
      (star (A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h) * (A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h))
      regularFockVacuum < ⊤) ∧
    (∀ h : ℝ, A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h ∈ core) ∧
    (∀ v, Tendsto (fun h : ℝ => (A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h) v)
      (𝓝[>] 0) (𝓝 (A.val v))) := …
```

### `TGLExt.F1Fecho394.CanonicalFockGNSNormalityR4` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockGNSNormalityR4.lean)

> The faithful actual regular-Fock GNS representation preserves directed
> positive suprema. This is normality on this algebra, not a new modular or
> scaled trace assumption.

**instance** `(instance)`

```lean
local instance : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**theorem** `F1Fecho.CanonicalFockGNSNormality.preserves_positive_isLUB` (proof elided · prova elidida)

```lean
theorem preserves_positive_isLUB
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → core.toStarSubalgebra) (B : core.toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ T i) (hmono : Monotone T) (hB : IsLUB (Set.range T) B) :
    IsLUB (Set.range (fun i => scalarGNSRepresentation (T i))) (scalarGNSRepresentation B) := …
```

**theorem** `F1Fecho.CanonicalFockGNSNormality.preserves_positive_directed_isLUB` (proof elided · prova elidida)

```lean
theorem preserves_positive_directed_isLUB
    (S : Set core.toStarSubalgebra) (B : core.toStarSubalgebra)
    (hne : S.Nonempty) (hdir : DirectedOn (· ≤ ·) S)
    (hpos : ∀ A ∈ S, 0 ≤ A) (hB : IsLUB S B) :
    IsLUB (scalarGNSRepresentation '' S) (scalarGNSRepresentation B) := …
```

### `TGLExt.F1Fecho394.CanonicalFockGNSR5` · v393 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockGNSR5.lean)

> Concrete scalar GNS for the actual Fock core. All properties required by
> the generic context are supplied from the original weight proofs; no GNS
> result is taken as input. The Hilbert completion is the actual orbit closure.

**def** `F1Fecho.CanonicalFockGNS.weightContext`

```lean
def weightContext : F1Fecho.RegularScalarGNS.Context F where
  algebra := core
  vacuum := regularFockVacuum
  faithful := fun A hm hp => F1Fecho.CanonicalFockFaithfulWeight.weight_faithful ⟨A,hm,hp⟩
```

**theorem** `F1Fecho.CanonicalFockGNS.scalarOrbit_memLp` (proof elided · prova elidida)

```lean
theorem scalarOrbit_memLp (A : RegularHilbert F →L[ℂ] RegularHilbert F)
    (hA : HasFiniteDualSquare A) : MemLp (fun s : ℝ => dualAmbient s A regularFockVacuum) 2 := …
```

**abbrev** `F1Fecho.CanonicalFockGNS.scalarGNSOrbit`

```lean
abbrev scalarGNSOrbit : finiteLeftIdeal → RegularHilbert (RegularHilbert F) :=
  F1Fecho.RegularScalarGNS.scalarGNSOrbit weightContext
```

**theorem** `F1Fecho.CanonicalFockGNS.scalarGNSOrbit_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_norm_sq (A : finiteLeftIdeal) :
    ENNReal.ofReal (‖scalarGNSOrbit A‖^2) = dualQuadraticIntegral (star A.val.val*A.val.val) regularFockVacuum := …
```

**theorem** `F1Fecho.CanonicalFockGNS.scalarGNSOrbit_ae` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_ae (A : finiteLeftIdeal) :
    (scalarGNSOrbit A : ℝ → RegularHilbert F) =ᵐ[volume]
      fun s => (Real.sqrt dualHaarFactor : ℝ) • dualAmbient s A.val.val regularFockVacuum := …
```

**theorem** `F1Fecho.CanonicalFockGNS.scalarGNSOrbit_add` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_add (A B : finiteLeftIdeal) :
    scalarGNSOrbit (A+B) = scalarGNSOrbit A + scalarGNSOrbit B := …
```

**theorem** `F1Fecho.CanonicalFockGNS.scalarGNSOrbit_smul` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_smul (c : ℂ) (A : finiteLeftIdeal) :
    scalarGNSOrbit (c • A) = c • scalarGNSOrbit A := …
```

**abbrev** `F1Fecho.CanonicalFockGNS.scalarGNSLinear`

```lean
abbrev scalarGNSLinear : finiteLeftIdeal →ₗ[ℂ] RegularHilbert (RegularHilbert F) :=
  F1Fecho.RegularScalarGNS.scalarGNSLinear weightContext
```

**theorem** `F1Fecho.CanonicalFockGNS.scalarGNSOrbit_zero_iff` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_zero_iff (A : finiteLeftIdeal) : scalarGNSOrbit A=0 ↔ A=0 := …
```

**theorem** `F1Fecho.CanonicalFockGNS.scalarGNSLinear_injective` (proof elided · prova elidida)

```lean
theorem scalarGNSLinear_injective : Function.Injective scalarGNSLinear := …
```

**abbrev** `F1Fecho.CanonicalFockGNS.GNSSubspace`

```lean
abbrev GNSSubspace := F1Fecho.RegularScalarGNS.GNSSubspace weightContext
```

**abbrev** `F1Fecho.CanonicalFockGNS.GNSHilbert`

```lean
abbrev GNSHilbert := GNSSubspace
```

**instance** `F1Fecho.CanonicalFockGNS.gnsCompleteSpace`

```lean
instance gnsCompleteSpace : CompleteSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockGNS.GNSEmbedding`

```lean
abbrev GNSEmbedding : finiteLeftIdeal →ₗ[ℂ] GNSHilbert :=
  F1Fecho.RegularScalarGNS.GNSEmbedding weightContext
```

**theorem** `F1Fecho.CanonicalFockGNS.GNSEmbedding_injective` (proof elided · prova elidida)

```lean
theorem GNSEmbedding_injective : Function.Injective GNSEmbedding := …
```

### `TGLExt.F1Fecho394.CanonicalFockGNSRepresentationR6` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockGNSRepresentationR6.lean)

> The actual regular Fock core acts faithfully on its scalar dual-weight
> GNS space. The representation is constructed from its dual orbit; faithfulness
> uses the actual strongly convergent finite-square averages.

**abbrev** `F1Fecho.CanonicalFockGNSRepresentation.scalarGNSRepresentation`

```lean
abbrev scalarGNSRepresentation :=
  F1Fecho.RegularScalarGNSRepresentation.scalarGNSRepresentation weightContext
```

**theorem** `F1Fecho.CanonicalFockGNSRepresentation.scalarGNSEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem scalarGNSEmbedding_denseRange : DenseRange GNSEmbedding := …
```

**theorem** `F1Fecho.CanonicalFockGNSRepresentation.scalarGNSRepresentation_zero_iff` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_zero_iff (B : core.toStarSubalgebra) :
    scalarGNSRepresentation B = 0 ↔ B = 0 := …
```

**theorem** `F1Fecho.CanonicalFockGNSRepresentation.scalarGNSRepresentation_injective` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_injective : Function.Injective scalarGNSRepresentation := …
```

### `TGLExt.F1Fecho394.CanonicalFockGraphRealizationR3` · v393 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockGraphRealizationR3.lean)

> Analytic modular graph of the actual Weyl/vacuum pair, constructed from its
> positive selfadjoint Fock lift. The spectral readout by the prescribed boost
> flow is NOT assumed or proved in this module.

**instance** `F1Fecho.CanonicalFockPolar.operatorRealModule`

```lean
local instance operatorRealModule : Module ℝ (F →L[ℂ] F) :=
  Module.restrictScalars ℝ ℂ (F →L[ℂ] F)
```

**abbrev** `F1Fecho.CanonicalFockPolar.actualGraph`

```lean
abbrev actualGraph := closure (pairTomitaGraph (algebra KWR) vacuum)
```

**theorem** `F1Fecho.CanonicalFockPolar.actualGraph_eq` (proof elided · prova elidida)

```lean
theorem actualGraph_eq : actualGraph =
    Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x)) := …
```

**theorem** `F1Fecho.CanonicalFockPolar.partialSquare_eq` (proof elided · prova elidida)

```lean
theorem partialSquare_eq : partialOperatorSquare canonicalLift = Delta := …
```

**theorem** `F1Fecho.CanonicalFockPolar.actual_square_relation` (proof elided · prova elidida)

```lean
theorem actual_square_relation : antilinearSquareGraph actualGraph = Delta.graph := …
```

**theorem** `F1Fecho.CanonicalFockPolar.canonicalLift_kernel_zero` (proof elided · prova elidida)

```lean
theorem canonicalLift_kernel_zero (x : canonicalLift.domain) (hx : canonicalLift x=0) : (x:F)=0 := …
```

**def** `F1Fecho.CanonicalFockPolar.modularR`

```lean
def modularR : F →L[ℂ] F := selfadjointSquareResolvent canonicalLift canonicalLift_selfadjoint
```

**theorem** `F1Fecho.CanonicalFockPolar.modularR_nonneg` (proof elided · prova elidida)

```lean
theorem modularR_nonneg : 0 ≤ modularR := …
```

**theorem** `F1Fecho.CanonicalFockPolar.modularR_le_one` (proof elided · prova elidida)

```lean
theorem modularR_le_one : modularR ≤ 1 := …
```

**theorem** `F1Fecho.CanonicalFockPolar.modularR_injective` (proof elided · prova elidida)

```lean
theorem modularR_injective : Function.Injective modularR := …
```

**theorem** `F1Fecho.CanonicalFockPolar.modularR_complement_kernel` (proof elided · prova elidida)

```lean
theorem modularR_complement_kernel (x : F) (hx : (1-modularR : F→L[ℂ]F) x=0) : x=0 := …
```

**theorem** `F1Fecho.CanonicalFockPolar.modularR_complement_injective` (proof elided · prova elidida)

```lean
theorem modularR_complement_injective : Function.Injective (1-modularR : F→L[ℂ]F) := …
```

**theorem** `F1Fecho.CanonicalFockPolar.modularR_mem` (proof elided · prova elidida)

```lean
theorem modularR_mem (x : F) : (modularR x,x-modularR x) ∈ antilinearSquareGraph actualGraph := …
```

**theorem** `F1Fecho.CanonicalFockPolar.modularR_inverse` (proof elided · prova elidida)

```lean
theorem modularR_inverse (x y : F) (h : (x,y) ∈ antilinearSquareGraph actualGraph) : modularR (x+y)=x := …
```

**theorem** `F1Fecho.CanonicalFockPolar.modular_polar_regularized` (proof elided · prova elidida)

```lean
theorem modular_polar_regularized (x : F) :
    (modularR x,JF (CFC.sqrt (resolventDampingOperator modularR) x)) ∈ actualGraph := …
```

**def** `F1Fecho.CanonicalFockPolar.actualGraphRealization`

> Every field is paid by the actual Weyl graph and the constructed Fock root.

```lean
def actualGraphRealization : ModularGraphRealization actualGraph where
  R := modularR
  nonneg := modularR_nonneg
  le_one := modularR_le_one
  injective := modularR_injective
  complement_injective := modularR_complement_injective
  resolvent_mem := modularR_mem
  resolvent_inverse := modularR_inverse
  graph_functional := graph_functional KWR
  J := JF
  polar_regularized := modular_polar_regularized
```

### `TGLExt.F1Fecho394.CanonicalFockModularFlowR2` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockModularFlowR2.lean)

> Actual spectral imaginary powers of the Weyl/vacuum Tomita square.
> The flow is constructed by CFC from that operator, and is not renamed Gamma(B0).
> Equality to the prescribed geometric boost remains a separate obligation.

**def** `F1Fecho.CanonicalFockPolar.actualModularFlow`

```lean
def actualModularFlow : ℝ → F ≃ₗᵢ[ℂ] F :=
  resolventImaginaryPower modularR modularR_nonneg modularR_le_one
    modularR_injective modularR_complement_injective
```

**theorem** `F1Fecho.CanonicalFockPolar.actualModularFlow_zero` (proof elided · prova elidida)

```lean
theorem actualModularFlow_zero (x : F) : actualModularFlow 0 x=x := …
```

**theorem** `F1Fecho.CanonicalFockPolar.actualModularFlow_add` (proof elided · prova elidida)

```lean
theorem actualModularFlow_add (s t : ℝ) (x : F) :
    actualModularFlow s (actualModularFlow t x)=actualModularFlow (s+t) x := …
```

**theorem** `F1Fecho.CanonicalFockPolar.actualModularFlow_continuous` (proof elided · prova elidida)

```lean
theorem actualModularFlow_continuous (x : F) : Continuous (fun t => actualModularFlow t x) := …
```

**theorem** `F1Fecho.CanonicalFockPolar.actualModularFlow_readout` (proof elided · prova elidida)

```lean
theorem actualModularFlow_readout (t : ℝ) (x : F) :
    actualModularFlow t (resolventDampingOperator modularR x)=resolventPhaseOperator modularR t x := …
```

**theorem** `F1Fecho.CanonicalFockPolar.actual_spectral_pair_measured` (proof elided · prova elidida)

> Analytic realization for the constructed spectral flow, not for the target Gamma boost.

```lean
theorem actual_spectral_pair_measured :
    PairTomitaAnalyticRealizationMeasured (algebra KWR) vacuum JF actualModularFlow := …
```

### `TGLExt.F1Fecho394.CanonicalFockPolarR1` · v393 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockPolarR1.lean)

> Concrete positive selfadjoint factor of the ACTUAL Weyl/vacuum Tomita
> operator, on the unchanged Fock. The bounded graph parameters are constructed,
> not fields. The maximal antilinear adjoint and exact S†S graph are identified.
> No spectral imaginary-power identity or new KMS analytic-strip theorem is
> asserted in this module.

**theorem** `F1Fecho.CanonicalFockPolar.canonicalLift_selfadjoint` (proof elided · prova elidida)

```lean
theorem canonicalLift_selfadjoint : IsSelfAdjoint canonicalLift := …
```

**theorem** `F1Fecho.CanonicalFockPolar.actual_tomita_polar` (proof elided · prova elidida)

```lean
theorem actual_tomita_polar (x : domain KWR) :
    S KWR x = JF (canonicalLift ⟨(x:F),tomita_domain_eq ▸ x.property⟩) := …
```

**theorem** `F1Fecho.CanonicalFockPolar.positive_polar_factor` (proof elided · prova elidida)

```lean
theorem positive_polar_factor :
    IsSelfAdjoint canonicalLift ∧
      (∀ x : canonicalLift.domain, 0 ≤ (inner ℂ (x:F) (canonicalLift x)).re) ∧
      (∀ x : domain KWR,
        S KWR x = JF (canonicalLift ⟨(x:F),tomita_domain_eq ▸ x.property⟩)) := …
```

**def** `F1Fecho.CanonicalFockPolar.Sdagger`

```lean
def Sdagger : F →ₛₗ.[starRingEnd ℂ] F := genericTomitaAdjoint canonicalLift JF
```

**theorem** `F1Fecho.CanonicalFockPolar.actual_adjoint_pairing` (proof elided · prova elidida)

```lean
theorem actual_adjoint_pairing (x : domain KWR) (y : Sdagger.domain) :
    inner ℂ (S KWR x) (y:F) = inner ℂ (Sdagger y) (x:F) := …
```

**theorem** `F1Fecho.CanonicalFockPolar.actual_adjoint_maximal` (proof elided · prova elidida)

```lean
theorem actual_adjoint_maximal {y z : F}
    (h : ∀ x : domain KWR, inner ℂ (S KWR x) y = inner ℂ z (x:F)) :
    ∃ hy : y ∈ Sdagger.domain, Sdagger ⟨y,hy⟩ = z := …
```

**theorem** `F1Fecho.CanonicalFockPolar.actual_adjoint_domain_iff` (proof elided · prova elidida)

```lean
theorem actual_adjoint_domain_iff (y : F) :
    y ∈ Sdagger.domain ↔ ∃ z : F,
      ∀ x : domain KWR, inner ℂ (S KWR x) y = inner ℂ z (x:F) := …
```

**def** `F1Fecho.CanonicalFockPolar.Delta`

> S†S, with the exact two-application domain, defined as G squared.

```lean
def Delta : F →ₗ.[ℂ] F := PartialSquare.square canonicalLift
```

**theorem** `F1Fecho.CanonicalFockPolar.delta_graph_iff_tomita_comp` (proof elided · prova elidida)

```lean
theorem delta_graph_iff_tomita_comp (x y : F) :
    (x,y) ∈ Delta.graph ↔
      ∃ hx : x ∈ canonicalLift.domain,
        ∃ hSx : Sexp ⟨x,hx⟩ ∈ Sdagger.domain,
          Sdagger ⟨Sexp ⟨x,hx⟩,hSx⟩ = y := …
```

**theorem** `F1Fecho.CanonicalFockPolar.delta_energy` (proof elided · prova elidida)

```lean
theorem delta_energy (x : Delta.domain) :
    (inner ℂ (x:F) (Delta x)).re = ‖canonicalLift ⟨x,x.property.choose⟩‖^2 := …
```

**theorem** `F1Fecho.CanonicalFockPolar.delta_positive` (proof elided · prova elidida)

```lean
theorem delta_positive (x : Delta.domain) : 0 ≤ (inner ℂ (x:F) (Delta x)).re := …
```

### `TGLExt.F1Fecho394.CanonicalFockRegularCoreR2` · v393 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockRegularCoreR2.lean)

> The represented regular core of the concrete canonical Weyl wedge on the SAME
> bosonic Fock space. The unitary flow is actually constructed as Gamma(B0(-2 pi t)).
> Its restriction to R(KWR) is the already proved CanonicalWedgeFlow.flow. There
> is no hypothetical LightNetData or FockCertificate in these constructions.
> The algebra is the bicommutant generated on L2(R; Fock) by fibre R(KWR) and
> regular unitaries. A faithful embedding, covariance and the dual character
> action are provided. This is not a trace, a proof that the boost flow is the
> vacuum modular group, an equivalence with the V351 tower core, or full duality.

**def** `F1Fecho.CanonicalFockRegular.fockFlow`

```lean
def fockFlow : F1Fecho.RegularCovariantCore.UnitaryFlow F where
  U t := gamma (B0 (-(2*Real.pi*t)))
  zero := by simp only [mul_zero,neg_zero,B0_zero,gamma_refl]
  add s t := by
    rw [show -(2*Real.pi*(s+t)) = -(2*Real.pi*s) + -(2*Real.pi*t) by ring,
      B0_add,gamma_trans]
  strong v := (boosts_strong v).comp (continuous_const.mul continuous_id |>.neg)
```

**theorem** `F1Fecho.CanonicalFockRegular.fockFlow_inhabited` (proof elided · prova elidida)

```lean
theorem fockFlow_inhabited : Nonempty (F1Fecho.RegularCovariantCore.UnitaryFlow F) := …
```

**abbrev** `F1Fecho.CanonicalFockRegular.M`

```lean
abbrev M := F1Fecho.CanonicalWedgeFlow.M
```

**abbrev** `F1Fecho.CanonicalFockRegular.regularUnitary`

```lean
abbrev regularUnitary := F1Fecho.RegularCovariantCore.regularUnitary fockFlow
```

**abbrev** `F1Fecho.CanonicalFockRegular.core`

```lean
abbrev core := F1Fecho.RegularCovariantCore.core fockFlow M
```

**abbrev** `F1Fecho.CanonicalFockRegular.embedding`

```lean
abbrev embedding := F1Fecho.RegularCovariantCore.embedding fockFlow M
```

**abbrev** `F1Fecho.CanonicalFockRegular.dualAction`

```lean
abbrev dualAction := F1Fecho.RegularCovariantCore.dualAction fockFlow M
```

**theorem** `F1Fecho.CanonicalFockRegular.embedding_injective` (proof elided · prova elidida)

```lean
theorem embedding_injective : Function.Injective embedding := …
```

**theorem** `F1Fecho.CanonicalFockRegular.fibre_mem` (proof elided · prova elidida)

```lean
theorem fibre_mem (A : F →L[ℂ] F) (hA : A ∈ M) : fibre A ∈ core := …
```

**theorem** `F1Fecho.CanonicalFockRegular.regular_mem` (proof elided · prova elidida)

```lean
theorem regular_mem (t : ℝ) : regularUnitary t ∈ core := …
```

**theorem** `F1Fecho.CanonicalFockRegular.regular_zero` (proof elided · prova elidida)

```lean
theorem regular_zero : regularUnitary 0 = 1 := …
```

**theorem** `F1Fecho.CanonicalFockRegular.regular_mul` (proof elided · prova elidida)

```lean
theorem regular_mul (s t : ℝ) :
    regularUnitary s * regularUnitary t = regularUnitary (s+t) := …
```

**theorem** `F1Fecho.CanonicalFockRegular.regular_star` (proof elided · prova elidida)

```lean
theorem regular_star (t : ℝ) : star (regularUnitary t) = regularUnitary (-t) := …
```

**theorem** `F1Fecho.CanonicalFockRegular.regular_unitary` (proof elided · prova elidida)

```lean
theorem regular_unitary (t : ℝ) :
    star (regularUnitary t) * regularUnitary t = 1 ∧
    regularUnitary t * star (regularUnitary t) = 1 := …
```

**theorem** `F1Fecho.CanonicalFockRegular.regular_strongly_continuous` (proof elided · prova elidida)

```lean
theorem regular_strongly_continuous (f : RegularHilbert F) :
    Continuous (fun t : ℝ => regularUnitary t f) := …
```

**theorem** `F1Fecho.CanonicalFockRegular.automorphism_is_concrete_boost` (proof elided · prova elidida)

```lean
theorem automorphism_is_concrete_boost (t : ℝ) :
    F1Fecho.RegularCovariantCore.automorphism fockFlow t = F1Fecho.WeylFlow.boostAd t := …
```

**theorem** `F1Fecho.CanonicalFockRegular.regular_covariance` (proof elided · prova elidida)

```lean
theorem regular_covariance (t : ℝ) (A : M.toStarSubalgebra) :
    regularUnitary t * fibre (A : F →L[ℂ] F) * star (regularUnitary t) =
      fibre ((F1Fecho.CanonicalWedgeFlow.flow t A).val) := …
```

**theorem** `F1Fecho.CanonicalFockRegular.core_minimal` (proof elided · prova elidida)

```lean
theorem core_minimal (N : VonNeumannAlgebra (RegularHilbert F))
    (hM : ∀ A ∈ M, fibre A ∈ N) (hU : ∀ t : ℝ, regularUnitary t ∈ N) :
    core ≤ N := …
```

**theorem** `F1Fecho.CanonicalFockRegular.dualAction_zero` (proof elided · prova elidida)

```lean
theorem dualAction_zero : dualAction 0 = StarAlgEquiv.refl := …
```

**theorem** `F1Fecho.CanonicalFockRegular.dualAction_add` (proof elided · prova elidida)

```lean
theorem dualAction_add (s t : ℝ) :
    dualAction (s+t) = (dualAction s).trans (dualAction t) := …
```

**theorem** `F1Fecho.CanonicalFockRegular.dual_fixes_embedding` (proof elided · prova elidida)

```lean
theorem dual_fixes_embedding (s : ℝ) (A : M.toStarSubalgebra) :
    dualAction s (embedding A) = embedding A := …
```

**theorem** `F1Fecho.CanonicalFockRegular.dual_eigencharacter` (proof elided · prova elidida)

```lean
theorem dual_eigencharacter (s t : ℝ) :
    dualAction s ⟨regularUnitary t,regular_mem t⟩ =
      characterPhase s t • (⟨regularUnitary t,regular_mem t⟩ : core.toStarSubalgebra) := …
```

**theorem** `F1Fecho.CanonicalFockRegular.dual_strongly_continuous` (proof elided · prova elidida)

```lean
theorem dual_strongly_continuous (A : core.toStarSubalgebra) (f : RegularHilbert F) :
    Continuous (fun s : ℝ => (dualAction s A).val f) := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightClosedTomitaR2` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightClosedTomitaR2.lean)

> Closed densely defined antilinear involution for the scalar dual weight
> of the same regular Fock core. This is the graph closure of Lambda(A) ->
> Lambda(A*); no equality with the geometric modular group or scaled trace
> is assumed or concluded.

**abbrev** `F1Fecho.CanonicalFockWeightClosedTomita.closedTomitaDomain`

```lean
abbrev closedTomitaDomain := scalarClosedTomitaDomain weightContext
```

**abbrev** `F1Fecho.CanonicalFockWeightClosedTomita.closedTomita`

```lean
abbrev closedTomita := scalarClosedTomita weightContext
```

**theorem** `F1Fecho.CanonicalFockWeightClosedTomita.domain_dense` (proof elided · prova elidida)

```lean
theorem domain_dense : Dense (closedTomitaDomain : Set (F1Fecho.CanonicalFockGNS.GNSHilbert)) := …
```

**theorem** `F1Fecho.CanonicalFockWeightClosedTomita.graph_eq` (proof elided · prova elidida)

```lean
theorem graph_eq :
    Set.range (fun x : closedTomitaDomain =>
      ((x : F1Fecho.CanonicalFockGNS.GNSHilbert),closedTomita x)) =
      closure (scalarTomitaGraph weightContext) := …
```

**theorem** `F1Fecho.CanonicalFockWeightClosedTomita.graph_closed` (proof elided · prova elidida)

```lean
theorem graph_closed : IsClosed (Set.range (fun x : closedTomitaDomain =>
    ((x : F1Fecho.CanonicalFockGNS.GNSHilbert),closedTomita x))) := …
```

**theorem** `F1Fecho.CanonicalFockWeightClosedTomita.maps_domain` (proof elided · prova elidida)

```lean
theorem maps_domain (x : closedTomitaDomain) : closedTomita x ∈ closedTomitaDomain := …
```

**theorem** `F1Fecho.CanonicalFockWeightClosedTomita.involutive` (proof elided · prova elidida)

```lean
theorem involutive (x : closedTomitaDomain) :
    closedTomita ⟨closedTomita x,maps_domain x⟩ = x := …
```

**theorem** `F1Fecho.CanonicalFockWeightClosedTomita.extends_star` (proof elided · prova elidida)

```lean
theorem extends_star (A : finiteStarCore weightContext) :
    closedTomita ⟨scalarGNSStarEmbedding weightContext A,
      scalarStarCore_mem_closedTomitaDomain A⟩ = scalarGNSStarEmbedding weightContext (star A) := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightGraphR3` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightGraphR3.lean)

> The initial adjunction graph of the actual scalar Fock weight is closable
> and is not vacuous. This file does not assert Hilbert-norm density of its star
> domain, identify its modular flow, or construct a scaled trace.

**abbrev** `F1Fecho.CanonicalFockWeightGraph.starDomain`

```lean
abbrev starDomain := finiteStarCore weightContext
```

**abbrev** `F1Fecho.CanonicalFockWeightGraph.initialGraph`

```lean
abbrev initialGraph := scalarTomitaGraph weightContext
```

**theorem** `F1Fecho.CanonicalFockWeightGraph.initialGraph_single_valued` (proof elided · prova elidida)

```lean
theorem initialGraph_single_valued (x y z : GNSHilbert)
    (hy : (x,y) ∈ initialGraph) (hz : (x,z) ∈ initialGraph) : y=z := …
```

**theorem** `F1Fecho.CanonicalFockWeightGraph.initialGraph_swap` (proof elided · prova elidida)

```lean
theorem initialGraph_swap (p : GNSHilbert × GNSHilbert)
    (hp : p ∈ initialGraph) : p.swap ∈ initialGraph := …
```

**theorem** `F1Fecho.CanonicalFockWeightGraph.closure_vertical` (proof elided · prova elidida)

```lean
theorem closure_vertical (y : GNSHilbert) (hy : (0,y) ∈ closure initialGraph) : y=0 := …
```

**theorem** `F1Fecho.CanonicalFockWeightGraph.closure_single_valued` (proof elided · prova elidida)

```lean
theorem closure_single_valued (x y z : GNSHilbert)
    (hy : (x,y) ∈ closure initialGraph) (hz : (x,z) ∈ closure initialGraph) : y=z := …
```

**theorem** `F1Fecho.CanonicalFockWeightGraph.exists_nonzero_graph_input` (proof elided · prova elidida)

```lean
theorem exists_nonzero_graph_input : ∃ x y : GNSHilbert, x≠0 ∧ (x,y) ∈ initialGraph := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightModularFlowR3` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightModularFlowR3.lean)

> Actual CFC imaginary powers of the scalar-weight Tomita square. The input
> closed involution is constructed, not supplied by a modular-flow field.
> The equality with regular conjugation and the trace law remain separate.

**abbrev** `F1Fecho.CanonicalFockWeightModularFlow.scalarTomitaImaginaryPower`

```lean
abbrev scalarTomitaImaginaryPower :=
  F1Fecho.ClosedTomitaFlow.scalarTomitaImaginaryPower actualClosedInput
```

**theorem** `F1Fecho.CanonicalFockWeightModularFlow.scalarTomitaImaginaryPower_damping` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_damping (t : ℝ) (x : GNSHilbert) :
    scalarTomitaImaginaryPower t (resolventDampingOperator (H := GNSHilbert) scalarTomitaResolvent x)=
      resolventPhaseOperator (H := GNSHilbert) scalarTomitaResolvent t x := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularFlow.scalarTomitaImaginaryPower_unique` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_unique (t : ℝ) (U : GNSHilbert →L[ℂ] GNSHilbert)
    (hU : ∀ x, U (resolventDampingOperator (H := GNSHilbert) scalarTomitaResolvent x)=
      resolventPhaseOperator (H := GNSHilbert) scalarTomitaResolvent t x) (x : GNSHilbert) :
    U x=scalarTomitaImaginaryPower t x := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularFlow.scalarTomitaImaginaryPower_zero` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_zero (x : GNSHilbert) :
    scalarTomitaImaginaryPower 0 x=x := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularFlow.scalarTomitaImaginaryPower_add` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_add (s t : ℝ) (x : GNSHilbert) :
    scalarTomitaImaginaryPower s (scalarTomitaImaginaryPower t x)=
      scalarTomitaImaginaryPower (s+t) x := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularFlow.scalarTomitaImaginaryPower_strongly_continuous` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_strongly_continuous (x : GNSHilbert) :
    Continuous (fun t : ℝ => scalarTomitaImaginaryPower t x) := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularFlow.scalarTomitaImaginaryPower_inverse` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_inverse (t : ℝ) (x : GNSHilbert) :
    scalarTomitaImaginaryPower (-t) (scalarTomitaImaginaryPower t x)=x := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightModularOperatorR3` · v393 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightModularOperatorR3.lean)

> Instantiation of the generic closed-involution construction with the already
> constructed Tomita operator of the actual scalar dual-weight GNS space.
> Every input field is paid by the preceding concrete construction.

**instance** `(instance)`

```lean
local instance : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**def** `F1Fecho.CanonicalFockWeightModularOperator.actualClosedInput`

```lean
def actualClosedInput : F1Fecho.ClosedTomitaOperator.Input GNSHilbert where
  domain := closedTomitaDomain
  operator := closedTomita
  dense := domain_dense
  closed := graph_closed
  maps_domain := maps_domain
  involutive := involutive
```

**abbrev** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaAdjoint`

```lean
abbrev scalarTomitaAdjoint := F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint actualClosedInput
```

**abbrev** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaSquare`

```lean
abbrev scalarTomitaSquare := F1Fecho.ClosedTomitaOperator.scalarTomitaSquare actualClosedInput
```

**abbrev** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaResolvent`

```lean
abbrev scalarTomitaResolvent := F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent actualClosedInput
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaSquare_domain_iff` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_domain_iff (x : GNSHilbert) :
    x ∈ scalarTomitaSquare.domain ↔ ∃ hx : x ∈ closedTomitaDomain,
      closedTomita ⟨x,hx⟩ ∈ scalarTomitaAdjoint.domain := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaSquare_pairing` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_pairing (x : scalarTomitaSquare.domain) (y : closedTomitaDomain) :
    inner ℂ (scalarTomitaSquare x) (y : GNSHilbert) =
      inner ℂ (closedTomita y)
        (closedTomita (F1Fecho.ClosedTomitaOperator.scalarTomitaSquareInput actualClosedInput x)) := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaSquare_positive` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_positive (x : scalarTomitaSquare.domain) :
    0 ≤ (inner ℂ (x : GNSHilbert) (scalarTomitaSquare x)).re := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaSquare_domain_dense` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_domain_dense : Dense (scalarTomitaSquare.domain : Set GNSHilbert) := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaSquare_selfadjoint` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_selfadjoint : IsSelfAdjoint scalarTomitaSquare := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaSquare_isClosed` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_isClosed : scalarTomitaSquare.IsClosed := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaSquare_zero_only` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_zero_only (x : scalarTomitaSquare.domain)
    (h : scalarTomitaSquare x = 0) : (x : GNSHilbert) = 0 := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaResolvent_equation` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_equation (z : GNSHilbert) :
    ∃ x : scalarTomitaSquare.domain, (x : GNSHilbert) = scalarTomitaResolvent z ∧
      (x : GNSHilbert)+scalarTomitaSquare x = z := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaResolvent_inverse` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_inverse (x : scalarTomitaSquare.domain) :
    scalarTomitaResolvent ((x : GNSHilbert)+scalarTomitaSquare x) = (x : GNSHilbert) := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaResolvent_injective` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_injective : Function.Injective scalarTomitaResolvent := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_nonneg : 0 ≤ scalarTomitaResolvent := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaResolvent_le_one` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_le_one : scalarTomitaResolvent ≤ 1 := …
```

**theorem** `F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaResolvent_graph` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_graph :
    resolventGraphOperator (H := GNSHilbert) scalarTomitaResolvent scalarTomitaResolvent_injective =
      scalarTomitaSquare := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightStandardSubspaceR2` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightStandardSubspaceR2.lean)

> The standard real subspace associated with the actual scalar dual weight
> of the regular Fock core, constructed from its closed densely defined
> adjunction operator. This subspace belongs to the weight GNS Hilbert space;
> it is not asserted to be the geometric one-particle wedge or the Fock wedge.
> No equality with the geometric modular group or scaled trace is concluded.

**def** `F1Fecho.CanonicalFockWeightStandardSubspace.weightStandardSubspace`

```lean
def weightStandardSubspace : StandardSubspace GNSHilbert :=
  ChatgptAudit.Continuous049.closedAntilinearStandardSubspace
    closedTomitaDomain closedTomita graph_closed maps_domain involutive domain_dense
```

**theorem** `F1Fecho.CanonicalFockWeightStandardSubspace.mem_weightStandardSubspace` (proof elided · prova elidida)

```lean
theorem mem_weightStandardSubspace (x : GNSHilbert) :
    x ∈ weightStandardSubspace.toClosedSubmodule ↔
      ∃ hx : x ∈ closedTomitaDomain, closedTomita ⟨x,hx⟩ = x := …
```

**theorem** `F1Fecho.CanonicalFockWeightStandardSubspace.domain_fixed_sum` (proof elided · prova elidida)

```lean
theorem domain_fixed_sum (x : GNSHilbert) :
    x ∈ closedTomitaDomain ↔
      ∃ h k : GNSHilbert, h ∈ weightStandardSubspace.toClosedSubmodule ∧
        k ∈ weightStandardSubspace.toClosedSubmodule ∧ x = h + Complex.I • k := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightStarDensityR2` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightStarDensityR2.lean)

> Actual finite-square averages supply every approximate-identity hypothesis
> of the generic GNS star-density theorem. No density conclusion is assumed.

**def** `F1Fecho.CanonicalFockWeightStarDensity.averageFamily`

```lean
def averageFamily (h : ℝ) : weightContext.algebra.toStarSubalgebra :=
  ⟨F1Fecho.RegularCoreAverage.regularAverage fockFlow h,
    F1Fecho.RegularCoreAverage.regularAverage_mem fockFlow M h⟩
```

**theorem** `F1Fecho.CanonicalFockWeightStarDensity.averageFamily_finite` (proof elided · prova elidida)

```lean
theorem averageFamily_finite (h : ℝ) (hh : 0<h) : HasFiniteDualSquare (averageFamily h).val := …
```

**theorem** `F1Fecho.CanonicalFockWeightStarDensity.averageFamily_bound` (proof elided · prova elidida)

```lean
theorem averageFamily_bound (h : ℝ) : ‖(averageFamily h).val‖ ≤ 1 := …
```

**theorem** `F1Fecho.CanonicalFockWeightStarDensity.averageFamily_star_strong` (proof elided · prova elidida)

```lean
theorem averageFamily_star_strong (v : RegularHilbert F) :
    Tendsto (fun h : ℝ => star (averageFamily h).val v) (𝓝[>] 0) (𝓝 v) := …
```

**theorem** `F1Fecho.CanonicalFockWeightStarDensity.starEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem starEmbedding_denseRange : DenseRange (scalarGNSStarEmbedding weightContext) := …
```

**theorem** `F1Fecho.CanonicalFockWeightStarDensity.scalarTomitaGraph_domain_dense` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_domain_dense : Dense (Prod.fst '' scalarTomitaGraph weightContext) := …
```

### `TGLExt.F1Fecho394.CanonicalGammaNoFixedR4` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalGammaNoFixedR4.lean)

> The general no-projective-eigenvector hypothesis is propagated through
> the actual completed symmetric tensor sectors. Only the vacuum can remain.

**theorem** `F1Fecho.CanonicalGammaNoFixed.zero_sector_span` (proof elided · prova elidida)

```lean
theorem zero_sector_span (x : Sector 0) : ∃ c : ℂ, c • vacuumSector = x := …
```

**theorem** `F1Fecho.CanonicalGammaNoFixed.positive_sector_fixed_zero` (proof elided · prova elidida)

```lean
theorem positive_sector_fixed_zero
    (u : ℝ → H1 ≃ₗᵢ[ℂ] H1) (h0 : u 0 = LinearIsometryEquiv.refl ℂ H1)
    (hadd : ∀ s t, u (s+t) = (u t).trans (u s))
    (hno : ∀ f : H1, (∀ l : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u l f = c • f) → f = 0)
    (n : ℕ) (x : Sector (n+1)) (hx : ∀ l, gammaSector (u l) (n+1) x = x) : x = 0 := …
```

**theorem** `F1Fecho.CanonicalGammaNoFixed.gamma_no_fixed` (proof elided · prova elidida)

```lean
theorem gamma_no_fixed
    (u : ℝ → H1 ≃ₗᵢ[ℂ] H1) (h0 : u 0 = LinearIsometryEquiv.refl ℂ H1)
    (hadd : ∀ s t, u (s+t) = (u t).trans (u s))
    (_hcontinuous : ∀ ξ, Continuous (fun s => u s ξ))
    (hno : ∀ f : H1, (∀ l : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u l f = c • f) → f = 0)
    (ψ : F) (hψ : ∀ l, gamma (u l) ψ = ψ) : ψ ∈ (ℂ ∙ vacuum) := …
```

### `TGLExt.F1Fecho394.CanonicalGammaPositiveR3` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalGammaPositiveR3.lean)

> Positive energy for the constructed second quantization on the SAME Fock.
> The actual orbital contraction is lifted sectorwise. Coefficients on the
> total exponential family are analytic; uniform norm bounds extend them to
> every vector. No analyticity premise on Fock is assumed.

**def** `F1Fecho.CanonicalGammaPositive.analyticGamma`

```lean
def analyticGamma (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (z : ℂ) : F →L[ℂ] F :=
  BoundedGamma.gamma (V a ha z) (V_norm a ha z)
```

**theorem** `F1Fecho.CanonicalGammaPositive.analyticGamma_norm` (proof elided · prova elidida)

```lean
theorem analyticGamma_norm (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (z : ℂ) :
    ‖analyticGamma a ha z‖ ≤ 1 := …
```

**theorem** `F1Fecho.CanonicalGammaPositive.analyticGamma_exponential` (proof elided · prova elidida)

```lean
theorem analyticGamma_exponential (a : Fin 4 → ℝ) (ha : a ∈ forwardCone)
    (z : ℂ) (f : H1) : analyticGamma a ha z (exponential f) = exponential (V a ha z f) := …
```

**theorem** `F1Fecho.CanonicalGammaPositive.analyticGamma_boundary` (proof elided · prova elidida)

```lean
theorem analyticGamma_boundary (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (t : ℝ) :
    analyticGamma a ha t = (gamma (U1 (t • a))).toContinuousLinearEquiv.toContinuousLinearMap := …
```

**theorem** `F1Fecho.CanonicalGammaPositive.exponential_coefficient` (proof elided · prova elidida)

```lean
theorem exponential_coefficient (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (f g : H1) :
    DiffContOnCl ℂ (fun z => inner ℂ (exponential f) (analyticGamma a ha z (exponential g))) upperHalf := …
```

**theorem** `F1Fecho.CanonicalGammaPositive.coefficient` (proof elided · prova elidida)

```lean
theorem coefficient (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (x y : F) :
    DiffContOnCl ℂ (fun z => inner ℂ x (analyticGamma a ha z y)) upperHalf := …
```

**theorem** `F1Fecho.CanonicalGammaPositive.positive_energy` (proof elided · prova elidida)

```lean
theorem positive_energy (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (ψ : F) :
    ∃ G : ℂ → ℂ, DiffContOnCl ℂ G upperHalf ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖G z‖ ≤ M) ∧
      (∀ t : ℝ, G t = inner ℂ ψ (gamma (U1 (t • a)) ψ)) := …
```

**theorem** `F1Fecho.CanonicalGammaPositive.gamma_positive` (proof elided · prova elidida)

> Direct inhabitant of the old Γ_positive field; its named one-particle
> premise is unnecessary here because the actual orbital multiplier is used.

```lean
theorem gamma_positive : OneParticlePositiveEnergy →
    ∀ a ∈ forwardCone, ∀ ψ : F, ∃ G : ℂ → ℂ, DiffContOnCl ℂ G upperHalf ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖G z‖ ≤ M) ∧
      (∀ t : ℝ, G t = inner ℂ ψ (gamma (U1 (t • a)) ψ)) := …
```

### `TGLExt.F1Fecho394.CanonicalH1StripR3` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalH1StripR3.lean)

> The strip for the actual canonical one-particle multiplier, with the
> existing Fourier convention (sigma=4*pi^2*xi). The half-modular domain and
> real boundary are derived from TW and B0; neither is supplied as an input.

**theorem** `F1Fecho.CanonicalH1Strip.sigma_measurable` (proof elided · prova elidida)

```lean
theorem sigma_measurable : Measurable canonicalSigma := …
```

**theorem** `F1Fecho.CanonicalH1Strip.half_ae` (proof elided · prova elidida)

```lean
theorem half_ae (f : TW.domain) :
    half canonicalSigma (Phi (f:H1)) =ᵐ[volume] (Phi (TW f) : ℝ→TransverseFiber) := …
```

**theorem** `F1Fecho.CanonicalH1Strip.half_memLp` (proof elided · prova elidida)

```lean
theorem half_memLp (f : TW.domain) : MemLp (half canonicalSigma (Phi (f:H1))) 2 volume := …
```

**def** `F1Fecho.CanonicalH1Strip.coefficient`

```lean
def coefficient (f g : H1) : ℂ→ℂ :=
  transform volume (fun ξ => inner ℂ (Phi f ξ) (Phi g ξ)) canonicalSigma
```

**theorem** `F1Fecho.CanonicalH1Strip.coefficient_analytic` (proof elided · prova elidida)

```lean
theorem coefficient_analytic (f g : TW.domain) :
    DiffContOnCl ℂ (coefficient f g) {z : ℂ | 0<z.im ∧ z.im<1} := …
```

**theorem** `F1Fecho.CanonicalH1Strip.coefficient_bounded` (proof elided · prova elidida)

```lean
theorem coefficient_bounded (f g : TW.domain) : ∃ C : ℝ,
    ∀ z : ℂ, 0≤z.im → z.im≤1 → ‖coefficient f g z‖≤C := …
```

**theorem** `F1Fecho.CanonicalH1Strip.coefficient_real` (proof elided · prova elidida)

```lean
theorem coefficient_real (f g : H1) (t : ℝ) :
    coefficient f g t = inner ℂ f (B0 (2*Real.pi*t) g) := …
```

**theorem** `F1Fecho.CanonicalH1Strip.coefficient_top` (proof elided · prova elidida)

```lean
theorem coefficient_top (f g : TW.domain) (t : ℝ) :
    coefficient f g ((t:ℂ)+Complex.I) = inner ℂ (TW f) (B0 (2*Real.pi*t) (TW g)) := …
```

### `TGLExt.F1Fecho394.CanonicalJBoostR3` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalJBoostR3.lean)

> Reflection of spectral rapidity and complex conjugation cancel the two
> sign changes in the real boost character. This is proved on the unchanged
> canonical H1, not assumed from the names of the operators.

**theorem** `F1Fecho.CanonicalJBoost.Js_character` (proof elided · prova elidida)

```lean
theorem Js_character (s : ℝ) (f : RH) :
    Js (characterMultiplier s f) = characterMultiplier s (Js f) := …
```

**theorem** `F1Fecho.CanonicalJBoost.Jcandidate_boost` (proof elided · prova elidida)

```lean
theorem Jcandidate_boost (s : ℝ) (f : H1) :
    Jcandidate (B0 s f) = B0 s (Jcandidate f) := …
```

### `TGLExt.F1Fecho394.CanonicalModularCoreAssemblyR1` · v393 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalModularCoreAssemblyR1.lean)

> Concrete core wiring after construction of canonical KMS and the
> actual Weyl/vacuum Tomita modular-flow equality on the same Fock space.
> The remaining record has 21 explicit trace/PF obligations; global net glue
> remains in CanonicalNetInput. No inhabitant of that joint input is asserted.

**abbrev** `F1Fecho.NetworkModularCore.RepresentedCore`

```lean
abbrev RepresentedCore := F1Fecho.CanonicalFockRegular.core.toStarSubalgebra
```

**theorem** `F1Fecho.NetworkModularCore.wedge_le_canonical` (proof elided · prova elidida)

```lean
theorem wedge_le_canonical (D : CanonicalNetInput) :
    (FieldWeyl.R (D.K rightWedge)).toStarSubalgebra ≤
    F1Fecho.CanonicalFockRegular.M.toStarSubalgebra := …
```

**def** `F1Fecho.NetworkModularCore.coreEmbedding`

```lean
def coreEmbedding (D : CanonicalNetInput) :
    (FieldWeyl.R (D.K rightWedge)).toStarSubalgebra →⋆ₐ[ℂ] RepresentedCore :=
  F1Fecho.CanonicalFockRegular.embedding.comp
    (StarSubalgebra.inclusion (wedge_le_canonical D))
```

**theorem** `F1Fecho.NetworkModularCore.coreEmbedding_injective` (proof elided · prova elidida)

```lean
theorem coreEmbedding_injective (D : CanonicalNetInput) :
    Function.Injective (coreEmbedding D) := …
```

**theorem** `F1Fecho.NetworkModularCore.dual_fixes_coreEmbedding` (proof elided · prova elidida)

```lean
theorem dual_fixes_coreEmbedding (D : CanonicalNetInput) (s : ℝ)
    (A : (FieldWeyl.R (D.K rightWedge)).toStarSubalgebra) :
    F1Fecho.CanonicalFockRegular.dualAction s (coreEmbedding D A) = coreEmbedding D A := …
```

**structure** `F1Fecho.NetworkModularCore.RemainingModularCoreInput`

```lean
structure RemainingModularCoreInput (D : CanonicalNetInput) where
  trace : RepresentedCore → ENNReal
  trace_zero : trace 0 = 0
  trace_tracial : ∀ x y : RepresentedCore, trace (x * y) = trace (y * x)
  trace_star : ∀ x : RepresentedCore, trace (star x) = trace x
  trace_dual_scaling : ∀ (s : ℝ) (x : RepresentedCore),
    trace ((F1Fecho.CanonicalFockRegular.dualAction s) x) = ENNReal.ofReal (Real.exp (-s)) * trace x
  /-- uma projeção finita não nula do núcleo II_∞, partida em duas metades de traço igual [Connes 1973]. -/
  PF : RepresentedCore
  PF_sa : star PF = PF
  PF_idem : PF * PF = PF
  PF_ne : PF ≠ 0
  PF_pos : 0 < trace PF
  PF_fin : trace PF < ⊤
  Pp : RepresentedCore
  Pm : RepresentedCore
  Pp_sa : star Pp = Pp
  Pp_idem : Pp * Pp = Pp
  Pm_sa : star Pm = Pm
  Pm_idem : Pm * Pm = Pm
  split : Pp + Pm = PF
  orth : Pp * Pm = 0
  trace_additive : trace PF = trace Pp + trace Pm
  equal_halves : trace Pp = trace Pm
```

**def** `F1Fecho.NetworkModularCore.RemainingModularCoreInput.toRemainingWeyl`

```lean
def RemainingModularCoreInput.toRemainingWeyl {D : CanonicalNetInput}
    (A : RemainingModularCoreInput D) : RemainingWeylInput D where …
```

**def** `F1Fecho.NetworkModularCore.RemainingModularCoreInput.toCertificate`

```lean
def RemainingModularCoreInput.toCertificate {D : CanonicalNetInput}
    (A : RemainingModularCoreInput D) : FockCertificate D.toLightNetData.toLightOneParticle :=
  A.toRemainingWeyl.toCertificate
```

**theorem** `F1Fecho.NetworkModularCore.assembled_core_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_core_is_concrete {D : CanonicalNetInput} (A : RemainingModularCoreInput D) :
    A.toCertificate.Core = RepresentedCore := …
```

**theorem** `F1Fecho.NetworkModularCore.assembled_embedding_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_embedding_is_concrete {D : CanonicalNetInput} (A : RemainingModularCoreInput D) :
    A.toCertificate.embedding = coreEmbedding D := …
```

**theorem** `F1Fecho.NetworkModularCore.assembled_dual_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_dual_is_concrete {D : CanonicalNetInput} (A : RemainingModularCoreInput D) :
    A.toCertificate.dualAction = F1Fecho.CanonicalFockRegular.dualAction := …
```

### `TGLExt.F1Fecho394.CanonicalOutput` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalOutput.lean)

**theorem** `F1Rede.CanonicalWedge.WT_double_graph_iff` (proof elided · prova elidida)

```lean
theorem WT_double_graph_iff (c : ℝ) (f g : H1) : (f,g) ∈ (WT (2*c)).graph ↔
    ∃ h : H1, (f,h) ∈ (WT c).graph ∧ (h,g) ∈ (WT c).graph := …
```

**def** `F1Rede.CanonicalWedge.DeltaCandidate`

```lean
def DeltaCandidate : H1 →ₗ.[ℂ] H1 := WT (2*rootParameter)
```

**theorem** `F1Rede.CanonicalWedge.delta_multiplier` (proof elided · prova elidida)

```lean
theorem delta_multiplier : IsMultiplierAfter Phi canonicalSigma DeltaCandidate := …
```

**theorem** `F1Rede.CanonicalWedge.delta_is_SdagS` (proof elided · prova elidida)

```lean
theorem delta_is_SdagS : IsTomitaSquare TW Jcandidate DeltaCandidate := …
```

**def** `F1Rede.CanonicalWedge.spectralOutput`

> Concrete inhabitant of the D1a.3 spectral contract on unchanged canonical H1.
> The geometric localization and full Poincare net are separate obligations, not asserted here.
> T is moreover proved POSITIVE below, rather than merely self-adjoint as the old interface requires.

```lean
def spectralOutput : D1a3OutputBGL where
  Fub := canonicalFub
  J := Jcandidate
  J_involutive := Jcandidate_involutive
  T := TW
  T_selfadjoint := TW_selfadjoint
  σ := canonicalSigma
  hclosed := SW_closed
  hmaps := SW_maps
  hinv := SW_involutive
  hdense := WT_dense rootParameter
  Δ := DeltaCandidate
  delta_is_SdagS := delta_is_SdagS
  delta_multiplier := delta_multiplier
  modular_is_boost := canonical_modularGroupIsBoost
```

**theorem** `F1Rede.CanonicalWedge.spectralOutput_positive` (proof elided · prova elidida)

```lean
theorem spectralOutput_positive (f : spectralOutput.T.domain) :
    0 ≤ (inner ℂ (f:H1) (spectralOutput.T f)).re := …
```

**theorem** `F1Rede.CanonicalWedge.spectralOutput_nonzero` (proof elided · prova elidida)

```lean
theorem spectralOutput_nonzero : ∃ f : H1,
    f ∈ spectralOutput.KWR.toClosedSubmodule ∧ f ≠ 0 := …
```

**theorem** `F1Rede.CanonicalWedge.spectralOutput_tomita` (proof elided · prova elidida)

```lean
theorem spectralOutput_tomita (h k : H1)
    (hh : h ∈ spectralOutput.KWR.toClosedSubmodule) (hk : k ∈ spectralOutput.KWR.toClosedSubmodule) :
    ∃ hd : h + Complex.I • k ∈ TW.domain,
      SW TW Jcandidate ⟨h + Complex.I • k,hd⟩ = h - Complex.I • k := …
```

### `TGLExt.F1Fecho394.CanonicalSegalEssentialR6` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalSegalEssentialR6.lean)

> Essential self-adjointness of the actual Segal field on the original
> canonical bosonic Fock. The proof consumes the constructed Weyl group,
> its exact derivative, and its invariant dense exponential domain.
> This is not a Maxwell stress-tensor or spacetime-smearing construction.

**def** `F1Fecho.Creation.segalFlow`

```lean
def segalFlow (f : H1) (t : ℝ) : F →L[ℂ] F := FieldWeyl.W ((t:ℂ) • f)
```

**theorem** `F1Fecho.Creation.segalFlow_zero` (proof elided · prova elidida)

```lean
theorem segalFlow_zero (f : H1) (x : F) : segalFlow f 0 x=x := …
```

**theorem** `F1Fecho.Creation.segalFlow_add` (proof elided · prova elidida)

```lean
theorem segalFlow_add (f : H1) (s t : ℝ) (x : F) :
    segalFlow f (s+t) x=segalFlow f s (segalFlow f t x) := …
```

**theorem** `F1Fecho.Creation.segalFlow_norm` (proof elided · prova elidida)

```lean
theorem segalFlow_norm (f : H1) (t : ℝ) (x : F) : ‖segalFlow f t x‖=‖x‖ := …
```

**theorem** `F1Fecho.Creation.segal_essentially_selfadjoint` (proof elided · prova elidida)

```lean
theorem segal_essentially_selfadjoint (f : H1) : IsSelfAdjoint (segal f).closure := …
```

**theorem** `F1Fecho.Creation.segal_closure_has_exponential_core` (proof elided · prova elidida)

```lean
theorem segal_closure_has_exponential_core (f : H1) :
    (segal f).closure.HasCore domain := …
```

**theorem** `F1Fecho.Creation.segal_closure_isClosed` (proof elided · prova elidida)

```lean
theorem segal_closure_isClosed (f : H1) : (segal f).closure.IsClosed := …
```

### `TGLExt.F1Fecho394.CanonicalTensorBoostR3` · v393 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalTensorBoostR3.lean)

> The already constructed boost on the same symmetric sectors becomes
> multiplication by a phase of the sum of all rapidity Fourier coordinates.
> This proves the unitary-group transport, not yet the unbounded graph identity.

**def** `F1Fecho.TensorCoordinates.rapiditySum`

```lean
def rapiditySum : (n:ℕ)→(data n).Index→ℝ
  | 0 => id
  | n+1 => fun p=>p.2+rapiditySum n p.1
```

**theorem** `F1Fecho.TensorCoordinates.rapiditySum_measurable` (proof elided · prova elidida)

```lean
theorem rapiditySum_measurable (n:ℕ) : Measurable (rapiditySum n) := …
```

**def** `F1Fecho.TensorCoordinates.boostData`

```lean
def boostData (n:ℕ) (s:ℝ) : ScalarL2.Data (data n).measure where
  value x:=characterPhase (2*Real.pi*s) (rapiditySum n x)
  measurable := ((by unfold characterPhase; fun_prop : Continuous (characterPhase (2*Real.pi*s))).measurable.comp
    (rapiditySum_measurable n)).aestronglyMeasurable
  bound:=1
  nonneg:=zero_le_one
  bounded x:=le_of_eq (characterPhase_norm _ _)
```

**def** `F1Fecho.TensorCoordinates.spectralBoost`

```lean
def spectralBoost (n:ℕ) (s:ℝ) : Space n→L[ℂ]Space n := ScalarL2.op _ (boostData n s)
```

**theorem** `F1Fecho.TensorCoordinates.spectralBoost_ae` (proof elided · prova elidida)

```lean
theorem spectralBoost_ae (n:ℕ) (s:ℝ) (u:Space n) :
    spectralBoost n s u=ᵐ[(data n).measure]
      fun p=>characterPhase (2*Real.pi*s) (rapiditySum n p)•u p := …
```

**def** `F1Fecho.TensorCoordinates.profile`

```lean
def profile (n:ℕ) (f:H1) : Space n := coordinates n (pureCompleted (n+1) f)
```

**theorem** `F1Fecho.TensorCoordinates.profile_zero` (proof elided · prova elidida)

```lean
theorem profile_zero (f:H1) : profile 0 f=Phi f := …
```

**theorem** `F1Fecho.TensorCoordinates.profile_succ_ae` (proof elided · prova elidida)

```lean
theorem profile_succ_ae (n:ℕ) (f:H1) : profile (n+1) f=ᵐ[(data (n+1)).measure]
    fun p=>CompletedTensor.pure (Phi f p.2,profile n f p.1) := …
```

**lemma** `F1Fecho.TensorCoordinates.phase_x_add` (proof elided · prova elidida)

```lean
lemma phase_x_add (s x y:ℝ) : characterPhase s (x+y)=characterPhase s x*characterPhase s y := …
```

**lemma** `F1Fecho.TensorCoordinates.pure_smul_pair` (proof elided · prova elidida)

```lean
lemma pure_smul_pair {E F:Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] (a b:ℂ) (x:E) (y:F) :
    CompletedTensor.pure (a•x,b•y)=(a*b)•CompletedTensor.pure (x,y) := …
```

**theorem** `F1Fecho.TensorCoordinates.profile_boost` (proof elided · prova elidida)

```lean
theorem profile_boost (n:ℕ) (s:ℝ) (f:H1) :
    profile n (B0 s f)=spectralBoost n s (profile n f) := …
```

**theorem** `F1Fecho.TensorCoordinates.sector_boost` (proof elided · prova elidida)

```lean
theorem sector_boost (n:ℕ) (s:ℝ) (x:Sector (n+1)) :
    coordinates n (gammaSector (B0 s) (n+1) x : TensorHilbert (n+1))=
      spectralBoost n s (coordinates n (x:TensorHilbert (n+1))) := …
```

### `TGLExt.F1Fecho394.CanonicalTensorCoordinatesR4` · v393 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalTensorCoordinatesR4.lean)

> Constructed product spectral coordinates for the EXISTING tensor powers.
> The symmetric sectors and the Fock direct sum are not replaced. The index n
> here describes the positive particle number n+1; the vacuum is separate.

**instance** `(instance)`

```lean
local instance : SeparableSpace TransverseFiber := by
  letI : Fact ((2:ℝ≥0∞)≠∞) := ⟨by norm_num⟩
  change SeparableSpace (Lp Fib 2 (volume : Measure Transverse))
  infer_instance
```

**def** `F1Fecho.TensorCoordinates.completionCollapse`

```lean
def completionCollapse {E:Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [CompleteSpace E] : Completion E≃ₗᵢ[ℂ]E :=
  (LinearEquiv.refl ℂ E).extendOfIsometry
    (Completion.toComplₗᵢ (𝕜:=ℂ) (E:=E)).toLinearMap (LinearMap.id)
    Completion.denseRange_coe denseRange_id (fun x=>by simp)
```

**theorem** `F1Fecho.TensorCoordinates.completionCollapse_coe` (proof elided · prova elidida)

```lean
theorem completionCollapse_coe {E:Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [CompleteSpace E] (x:E) : completionCollapse (x:Completion E)=x := …
```

**structure** `F1Fecho.TensorCoordinates.SpectralData`

```lean
structure SpectralData where
  Index : Type
  [measurable : MeasurableSpace Index]
  [countable : MeasurableSpace.CountablyGenerated Index]
  measure : Measure Index
  [sfinite : SFinite measure]
  Fiber : Type
  [normed : NormedAddCommGroup Fiber]
  [inner : InnerProductSpace ℂ Fiber]
  [complete : CompleteSpace Fiber]
  [separable : SeparableSpace Fiber]
```

**def** `F1Fecho.TensorCoordinates.data`

```lean
def data : ℕ→SpectralData
  | 0 => { Index:=ℝ,measure:=volume,Fiber:=TransverseFiber }
  | n+1 => {
      Index:=(data n).Index×ℝ
      measure:=(data n).measure.prod volume
      Fiber:=CT TransverseFiber (data n).Fiber
      separable:=TensorL2Product.tensor_separable }
```

**abbrev** `F1Fecho.TensorCoordinates.Space`

```lean
abbrev Space (n:ℕ) := Lp (data n).Fiber 2 (data n).measure
```

**def** `F1Fecho.TensorCoordinates.first`

```lean
def first : TensorHilbert 1≃ₗᵢ[ℂ]Space 0 :=
  (comm (E:=H1) (F:=ℂ)).trans
    ((completionEquiv (TensorProduct.lidIsometry ℂ H1)).trans
      (completionCollapse.trans Phi))
```

**theorem** `F1Fecho.TensorCoordinates.first_pure` (proof elided · prova elidida)

```lean
theorem first_pure (f:H1) : first (pureCompleted 1 f)=Phi f := …
```

**def** `F1Fecho.TensorCoordinates.coordinates`

```lean
def coordinates : (n:ℕ)→TensorHilbert (n+1)≃ₗᵢ[ℂ]Space n
  | 0 => first
  | n+1 => (completeRight (E:=H1) (F:=Algebraic (n+1))).trans
      ((congr Phi (coordinates n)).trans
        (TensorL2Product.unitary (volume:Measure ℝ) (data n).measure))
```

**theorem** `F1Fecho.TensorCoordinates.coordinates_succ_tmul` (proof elided · prova elidida)

```lean
theorem coordinates_succ_tmul (n:ℕ) (f:H1) (v:Algebraic (n+1)) :
    coordinates (n+1) (CompletedTensor.pure (f,v)) =
      TensorL2Product.unitary (volume:Measure ℝ) (data n).measure
        (CompletedTensor.pure (Phi f,coordinates n (v:TensorHilbert (n+1)))) := …
```

**theorem** `F1Fecho.TensorCoordinates.coordinates_succ_ae` (proof elided · prova elidida)

```lean
theorem coordinates_succ_ae (n:ℕ) (f:H1) (v:Algebraic (n+1)) :
    coordinates (n+1) (CompletedTensor.pure (f,v)) =ᵐ[(data (n+1)).measure]
      fun p=>CompletedTensor.pure (Phi f p.2,coordinates n (v:TensorHilbert (n+1)) p.1) := …
```

### `TGLExt.F1Fecho394.CanonicalTensorMultiplierR3` · v393 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalTensorMultiplierR3.lean)

> Concrete scalar multiplication for bounded second quantization on the
> unchanged canonical symmetric sectors. Tensor products, not scalar addition,
> are transported.

**def** `F1Fecho.TensorCoordinates.productWeight`

```lean
def productWeight (w:ℝ→ℂ) : (n:ℕ)→(data n).Index→ℂ
  | 0 => w
  | n+1 => fun p=>w p.2*productWeight w n p.1
```

**theorem** `F1Fecho.TensorCoordinates.productWeight_measurable` (proof elided · prova elidida)

```lean
theorem productWeight_measurable (w:ℝ→ℂ) (hw:Measurable w) (n:ℕ) :
    Measurable (productWeight w n) := …
```

**theorem** `F1Fecho.TensorCoordinates.productWeight_bound` (proof elided · prova elidida)

```lean
theorem productWeight_bound (w:ℝ→ℂ) (hb:∀x,‖w x‖≤1) (n:ℕ) (p:(data n).Index) :
    ‖productWeight w n p‖≤1 := …
```

**def** `F1Fecho.TensorCoordinates.productData`

```lean
def productData (w:ℝ→ℂ) (hw:Measurable w) (hb:∀x,‖w x‖≤1) (n:ℕ) :
    ScalarL2.Data (data n).measure where
  value:=productWeight w n
  measurable:=(productWeight_measurable w hw n).aestronglyMeasurable
  bound:=1
  nonneg:=zero_le_one
  bounded:=productWeight_bound w hb n
```

**def** `F1Fecho.TensorCoordinates.productMultiplier`

```lean
def productMultiplier (w:ℝ→ℂ) (hw:Measurable w) (hb:∀x,‖w x‖≤1) (n:ℕ) :
    Space n→L[ℂ]Space n := ScalarL2.op _ (productData w hw hb n)
```

**theorem** `F1Fecho.TensorCoordinates.productMultiplier_ae` (proof elided · prova elidida)

```lean
theorem productMultiplier_ae (w:ℝ→ℂ) (hw:Measurable w) (hb:∀x,‖w x‖≤1)
    (n:ℕ) (u:Space n) : productMultiplier w hw hb n u=ᵐ[(data n).measure]
      fun p=>productWeight w n p•u p := …
```

**theorem** `F1Fecho.TensorCoordinates.profile_multiplier` (proof elided · prova elidida)

```lean
theorem profile_multiplier (n:ℕ) (f:H1) :
    profile n (A f)=productMultiplier w hw hb n (profile n f) := …
```

**theorem** `F1Fecho.TensorCoordinates.sector_multiplier` (proof elided · prova elidida)

```lean
theorem sector_multiplier (n:ℕ) (x:Sector (n+1)) :
    coordinates n (BoundedGamma.sector A (n+1) x : TensorHilbert (n+1))=
      productMultiplier w hw hb n (coordinates n (x:TensorHilbert (n+1))) := …
```

**def** `F1Fecho.TensorCoordinates.weightA`

```lean
def weightA (c x:ℝ) : ℂ := spectralWeightA c x
```

**def** `F1Fecho.TensorCoordinates.weightB`

```lean
def weightB (c x:ℝ) : ℂ := spectralWeightB c x
```

**lemma** `F1Fecho.TensorCoordinates.weightA_measurable` (proof elided · prova elidida)

```lean
lemma weightA_measurable (c:ℝ) : Measurable (weightA c) := …
```

**lemma** `F1Fecho.TensorCoordinates.weightB_measurable` (proof elided · prova elidida)

```lean
lemma weightB_measurable (c:ℝ) : Measurable (weightB c) := …
```

**lemma** `F1Fecho.TensorCoordinates.weightA_bound` (proof elided · prova elidida)

```lean
lemma weightA_bound (c x:ℝ) : ‖weightA c x‖≤1 := …
```

**lemma** `F1Fecho.TensorCoordinates.weightB_bound` (proof elided · prova elidida)

```lean
lemma weightB_bound (c x:ℝ) : ‖weightB c x‖≤1 := …
```

**theorem** `F1Fecho.TensorCoordinates.sector_WA` (proof elided · prova elidida)

```lean
theorem sector_WA (c:ℝ) (n:ℕ) (x:Sector (n+1)) :
    coordinates n (BoundedGamma.sector (WA c) (n+1) x : TensorHilbert (n+1))=
      productMultiplier (weightA c) (weightA_measurable c) (weightA_bound c) n
        (coordinates n (x:TensorHilbert (n+1))) := …
```

**theorem** `F1Fecho.TensorCoordinates.sector_WB` (proof elided · prova elidida)

```lean
theorem sector_WB (c:ℝ) (n:ℕ) (x:Sector (n+1)) :
    coordinates n (BoundedGamma.sector (WB c) (n+1) x : TensorHilbert (n+1))=
      productMultiplier (weightB c) (weightB_measurable c) (weightB_bound c) n
        (coordinates n (x:TensorHilbert (n+1))) := …
```

### `TGLExt.F1Fecho394.CanonicalTensorResolventEquationR2` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalTensorResolventEquationR2.lean)

> Component equation for the actual resolvent on the unchanged Fock space.
> The component projection is not assumed to commute with the resolvent.

**def** `F1Fecho.TensorCoordinates.Q`

```lean
def Q (n:ℕ) : F→L[ℂ]Space n :=
  (coordinates n).toLinearIsometry.toContinuousLinearMap.comp
    ((symmetricSpace (n+1)).subtypeL.comp (lp.evalCLM ℂ Sectors 2 (n+1)))
```

**lemma** `F1Fecho.TensorCoordinates.Q_apply` (proof elided · prova elidida)

```lean
lemma Q_apply (n:ℕ) (x:F) : Q n x=coordinates n (x (n+1):TensorHilbert (n+1)) := …
```

**def** `F1Fecho.TensorCoordinates.aMultiplier`

```lean
def aMultiplier (n:ℕ) : Space n→L[ℂ]Space n :=
  productMultiplier (weightA rootParameter) (weightA_measurable rootParameter)
    (weightA_bound rootParameter) n
```

**def** `F1Fecho.TensorCoordinates.bMultiplier`

```lean
def bMultiplier (n:ℕ) : Space n→L[ℂ]Space n :=
  productMultiplier (weightB rootParameter) (weightB_measurable rootParameter)
    (weightB_bound rootParameter) n
```

**lemma** `F1Fecho.TensorCoordinates.Q_GA` (proof elided · prova elidida)

```lean
lemma Q_GA (n:ℕ) (x:F) : Q n (GA x)=aMultiplier n (Q n x) := …
```

**lemma** `F1Fecho.TensorCoordinates.Q_GB` (proof elided · prova elidida)

```lean
lemma Q_GB (n:ℕ) (x:F) : Q n (GB x)=bMultiplier n (Q n x) := …
```

**theorem** `F1Fecho.TensorCoordinates.Q_resolvent_equation` (proof elided · prova elidida)

```lean
theorem Q_resolvent_equation (n:ℕ) (x:F) :
    aMultiplier n (aMultiplier n (Q n (modularR x)))+
      bMultiplier n (bMultiplier n (Q n (modularR x)))=
      aMultiplier n (aMultiplier n (Q n x)) := …
```

**theorem** `F1Fecho.TensorCoordinates.Q_resolvent_equation_ae` (proof elided · prova elidida)

```lean
theorem Q_resolvent_equation_ae (n:ℕ) (x:F) :
    (fun p=>(productWeight (weightA rootParameter) n p*productWeight (weightA rootParameter) n p+
      productWeight (weightB rootParameter) n p*productWeight (weightB rootParameter) n p)•
        Q n (modularR x) p)=ᵐ[(data n).measure]
      fun p=>(productWeight (weightA rootParameter) n p*productWeight (weightA rootParameter) n p)•
        Q n x p := …
```

