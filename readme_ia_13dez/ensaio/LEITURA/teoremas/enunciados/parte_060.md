<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 60 of 138 · parte 60 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_059.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_061.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V351RegularImaginaryPowers` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularImaginaryPowers.lean)

**theorem** `TGLV350.Regular.resolventPhaseFunction_sigmoid` (proof elided · prova elidida)

```lean
theorem resolventPhaseFunction_sigmoid (t a : ℝ) :
    resolventPhaseFunction t (Real.sigmoid a) =
      (resolventDamping (Real.sigmoid a) : ℂ) * modularPhase t (-a) := …
```

**theorem** `TGLV350.Regular.sigmoidMultiplier_imaginaryPower` (proof elided · prova elidida)

> Identification of the existing imaginary-power construction, not a newly
> defined group. The scalar multiplier identity is discharged by rfl at its caller.

```lean
theorem sigmoidMultiplier_imaginaryPower
    (T : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hT : T = realScalarMultiplier (fun ξ => Real.sigmoid (2*Real.pi*ξ)) (by fun_prop)
      (fun ξ => Real.sigmoid_nonneg _) (fun ξ => Real.sigmoid_le_one _))
    (h0 : 0 ≤ T) (h1 : T ≤ 1) (hi : Function.Injective T)
    (hj : Function.Injective (1-T : RegularHilbert H →L[ℂ] RegularHilbert H))
    (t : ℝ) (u : RegularHilbert H) :
    resolventImaginaryPower T h0 h1 hi hj t u = characterMultiplier (2*Real.pi*t) u := …
```

**theorem** `TGLV350.Regular.regularSpectralCoordinates_character` (proof elided · prova elidida)

```lean
theorem regularSpectralCoordinates_character (P : SiteProfile) (t : ℝ)
    (u : RegularHilbert (TowerHilbert P)) :
    regularSpectralCoordinates P (characterMultiplier (2*Real.pi*t) u) =
      regularUnitary P t (regularSpectralCoordinates P u) := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_imaginaryPower` (proof elided · prova elidida)

> The powers of the already constructed positive graph equal the whole
> regular group. Affiliation and dual scaling are separate obligations.

```lean
theorem regularPositiveGenerator_imaginaryPower (P : SiteProfile) (t : ℝ)
    (u : RegularHilbert (TowerHilbert P)) :
    resolventImaginaryPower (regularSpectralResolvent P)
      (regularSpectralResolvent_nonneg P) (regularSpectralResolvent_le_one P)
      (regularSpectralResolvent_injective P) (regularSpectralResolvent_complement_injective P)
      t u = regularUnitary P t u := …
```

### `TGLExt.V351RegularPositiveGraph` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularPositiveGraph.lean)

**theorem** `TGLV350.Regular.realScalarMultiplier_nonneg` (proof elided · prova elidida)

> Positivity for the existing vector-valued scalar multiplier. The scalar
> SpectralHilbert result in ContinuousModularResolvent cannot be instantiated at H.

```lean
theorem realScalarMultiplier_nonneg (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1) :
    0 ≤ realScalarMultiplier (H := H) g hg h0 h1 := …
```

**theorem** `TGLV350.Regular.realScalarMultiplier_complement` (proof elided · prova elidida)

```lean
theorem realScalarMultiplier_complement (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1) :
    1 - realScalarMultiplier (H := H) g hg h0 h1 =
      realScalarMultiplier (fun x => 1-g x) (continuous_const.sub hg)
        (fun x => sub_nonneg.mpr (h1 x)) (fun x => sub_le_self 1 (h0 x)) := …
```

**theorem** `TGLV350.Regular.realScalarMultiplier_le_one` (proof elided · prova elidida)

```lean
theorem realScalarMultiplier_le_one (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1) :
    realScalarMultiplier (H := H) g hg h0 h1 ≤ 1 := …
```

**def** `TGLV350.Regular.regularSpectralCoordinates`

> From the spectral L² coordinate to the original regular representation.

```lean
def regularSpectralCoordinates (P : SiteProfile) :
    RegularHilbert (TowerHilbert P) ≃ₗᵢ[ℂ] RegularHilbert (TowerHilbert P) :=
  (Lp.fourierTransformₗᵢ ℝ (TowerHilbert P)).symm.trans
    (Unitary.linearIsometryEquiv (regularFlowAbsorptionUnitary P))
```

**def** `TGLV350.Regular.regularSpectralResolvent`

> The candidate (1+h)^{-1}, with the spectral function already in mathlib.

```lean
def regularSpectralResolvent (P : SiteProfile) :
    RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P) :=
  (regularSpectralCoordinates P).conjStarAlgEquiv
    (realScalarMultiplier (fun x => Real.sigmoid (2*Real.pi*x)) (by fun_prop)
      (fun x => Real.sigmoid_nonneg _) (fun x => Real.sigmoid_le_one _))
```

**theorem** `TGLV350.Regular.regularSpectralResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_nonneg (P : SiteProfile) :
    0 ≤ regularSpectralResolvent P := …
```

**theorem** `TGLV350.Regular.regularSpectralResolvent_le_one` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_le_one (P : SiteProfile) :
    regularSpectralResolvent P ≤ 1 := …
```

**theorem** `TGLV350.Regular.regularSpectralResolvent_injective` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_injective (P : SiteProfile) :
    Function.Injective (regularSpectralResolvent P) := …
```

**theorem** `TGLV350.Regular.regularSpectralResolvent_complement_injective` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_complement_injective (P : SiteProfile) :
    Function.Injective (1-regularSpectralResolvent P :
      RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) := …
```

**def** `TGLV350.Regular.regularPositiveGenerator`

> A positive graph on the same regular Hilbert space. Its imaginary powers,
> affiliation and dual scaling are subsequent obligations, not fields assumed here.

```lean
def regularPositiveGenerator (P : SiteProfile) :
    RegularHilbert (TowerHilbert P) →ₗ.[ℂ] RegularHilbert (TowerHilbert P) :=
  resolventGraphOperator (regularSpectralResolvent P) (regularSpectralResolvent_injective P)
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_closed` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_closed (P : SiteProfile) :
    (regularPositiveGenerator P).IsClosed := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_domain_dense` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_domain_dense (P : SiteProfile) :
    Dense ((regularPositiveGenerator P).domain : Set (RegularHilbert (TowerHilbert P))) := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_selfadjoint` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_selfadjoint (P : SiteProfile) :
    IsSelfAdjoint (regularPositiveGenerator P) := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_positive` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_positive (P : SiteProfile)
    (x : (regularPositiveGenerator P).domain) :
    0 ≤ (inner ℂ (x : RegularHilbert (TowerHilbert P)) (regularPositiveGenerator P x)).re := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_zero_kernel` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_zero_kernel (P : SiteProfile)
    (x : (regularPositiveGenerator P).domain) (hx : regularPositiveGenerator P x = 0) :
    (x : RegularHilbert (TowerHilbert P)) = 0 := …
```

### `TGLExt.V351RegularSpectralGraph` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularSpectralGraph.lean)

**theorem** `TGLV350.Regular.sigmoid_resolvent_equation_iff` (proof elided · prova elidida)

```lean
theorem sigmoid_resolvent_equation_iff (a : ℝ) (u v : H) :
    ((1 - Real.sigmoid a : ℝ) : ℂ) • u = (Real.sigmoid a : ℂ) • v ↔
      v = (Real.exp (-a) : ℂ) • u := …
```

**theorem** `TGLV350.Regular.regularSpectralResolvent_coordinate` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_coordinate (P : SiteProfile)
    (x : RegularHilbert (TowerHilbert P)) :
    (regularSpectralCoordinates P).symm (regularSpectralResolvent P x) =
      realScalarMultiplier (fun ξ => Real.sigmoid (2*Real.pi*ξ)) (by fun_prop)
        (fun ξ => Real.sigmoid_nonneg _) (fun ξ => Real.sigmoid_le_one _)
        ((regularSpectralCoordinates P).symm x) := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_graph_iff` (proof elided · prova elidida)

> Exact graph identification on the existing regular Hilbert space. The
> exponential is unbounded; the condition uses L² representatives almost everywhere.

```lean
theorem regularPositiveGenerator_graph_iff (P : SiteProfile)
    (x y : RegularHilbert (TowerHilbert P)) :
    (x,y) ∈ (regularPositiveGenerator P).graph ↔
      ∀ᵐ ξ ∂volume, ((regularSpectralCoordinates P).symm y) ξ =
        (Real.exp (-(2*Real.pi*ξ)) : ℂ) •
          ((regularSpectralCoordinates P).symm x) ξ := …
```

### `TGLExt.V351RegulatorWeightOrder` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegulatorWeightOrder.lean)

**theorem** `TGLV350.Regular.hilbert_commuting_positive_product` (proof elided · prova elidida)

```lean
private theorem hilbert_commuting_positive_product {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A B : H →L[ℂ] H) (hA : 0 ≤ A) (hB : 0 ≤ B) (hc : Commute A B) :
    0 ≤ A*B := …
```

**theorem** `TGLV350.Regular.hilbertPositiveSqrt_mul_star` (proof elided · prova elidida)

```lean
private theorem hilbertPositiveSqrt_mul_star {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : H →L[ℂ] H) (hA : 0 ≤ A) :
    hilbertPositiveSqrt A * star (hilbertPositiveSqrt A) = A := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_commutes` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_commutes (P : SiteProfile)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) :
    Commute (regularInverseGeneratorCutoff P ε) (regularInverseGeneratorCutoff P η) := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_resolvent_identity` (proof elided · prova elidida)

> The inverse identity is obtained on the graph of the same unbounded h.

```lean
theorem regularInverseGeneratorCutoff_resolvent_identity (P : SiteProfile)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) :
    regularInverseGeneratorCutoff P ε - regularInverseGeneratorCutoff P η =
      ((η-ε : ℝ) : ℂ) • (regularInverseGeneratorCutoff P η * regularInverseGeneratorCutoff P ε) := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_antitone` (proof elided · prova elidida)

> Decreasing a positive regulator increases the actual inverse cutoff.

```lean
theorem regularInverseGeneratorCutoff_antitone (P : SiteProfile)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) (hεη : ε ≤ η) :
    regularInverseGeneratorCutoff P η ≤ regularInverseGeneratorCutoff P ε := …
```

**theorem** `TGLV350.Regular.scalarWeight_inverseCutoff_antitone` (proof elided · prova elidida)

> All-positive perturbed-weight order; no GNS-domain or commutation premise
> remains for these original cutoffs. Values may be infinite.

```lean
theorem scalarWeight_inverseCutoff_antitone (P : SiteProfile)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) (hεη : ε ≤ η)
    (X : PositiveCoreInput P) :
    dualQuadraticIntegral
      (star (hilbertPositiveSqrt (regularInverseGeneratorCutoff P η)) * X.val *
        hilbertPositiveSqrt (regularInverseGeneratorCutoff P η)) (regularVacuum P) ≤
    dualQuadraticIntegral
      (star (hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε)) * X.val *
        hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε)) (regularVacuum P) := …
```

### `TGLExt.V351ResolventImaginaryContinuity` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ResolventImaginaryContinuity.lean)

**theorem** `TGLV350.Regular.resolventPhaseOperator_continuous` (proof elided · prova elidida)

> The damped family is norm continuous; the undamped group need not be.

```lean
theorem resolventPhaseOperator_continuous (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) :
    Continuous (resolventPhaseOperator T) := …
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_joint_continuous` (proof elided · prova elidida)

```lean
theorem resolventImaginaryPower_joint_continuous (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (hi : Function.Injective T)
    (hj : Function.Injective (1-T : H →L[ℂ] H)) :
    Continuous (fun p : H × ℝ => resolventImaginaryPower T hT h1 hi hj p.2 p.1) := …
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_strongly_continuous` (proof elided · prova elidida)

```lean
theorem resolventImaginaryPower_strongly_continuous (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (hi : Function.Injective T)
    (hj : Function.Injective (1-T : H →L[ℂ] H)) (x : H) :
    Continuous (fun t : ℝ => resolventImaginaryPower T hT h1 hi hj t x) := …
```

### `TGLExt.V351ResolventImaginaryIntertwining` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ResolventImaginaryIntertwining.lean)

**theorem** `TGLV350.Regular.complex_cfc_selfadjoint_intertwines` (proof elided · prova elidida)

> Complex continuous functions of two selfadjoint operators transport a bounded intertwiner.

```lean
theorem complex_cfc_selfadjoint_intertwines (A B R : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) (h : A*R=R*B)
    (f : ℂ → ℂ) (hf : Continuous f) : cfc f A * R = R * cfc f B := …
```

**theorem** `TGLV350.Regular.resolventDampingOperator_intertwines` (proof elided · prova elidida)

```lean
theorem resolventDampingOperator_intertwines (T Q R : H →L[ℂ] H)
    (h : T*R=R*Q) : resolventDampingOperator T * R = R * resolventDampingOperator Q := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_intertwines` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_intertwines (T Q R : H →L[ℂ] H)
    (hT : IsSelfAdjoint T) (hQ : IsSelfAdjoint Q) (h : T*R=R*Q) (t : ℝ) :
    resolventPhaseOperator T t * R = R * resolventPhaseOperator Q t := …
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_intertwines` (proof elided · prova elidida)

```lean
theorem resolventImaginaryPower_intertwines (T Q R : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1T : T ≤ 1) (hiT : Function.Injective T)
    (hjT : Function.Injective (1-T : H →L[ℂ] H))
    (hQ : 0 ≤ Q) (h1Q : Q ≤ 1) (hiQ : Function.Injective Q)
    (hjQ : Function.Injective (1-Q : H →L[ℂ] H)) (h : T*R=R*Q)
    (t : ℝ) (x : H) :
    resolventImaginaryPower T hT h1T hiT hjT t (R x) =
      R (resolventImaginaryPower Q hQ h1Q hiQ hjQ t x) := …
```

### `TGLExt.V351ResolventImaginaryPowers` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ResolventImaginaryPowers.lean)

**theorem** `TGLV350.Regular.resolventDampingOperator_injective` (proof elided · prova elidida)

```lean
theorem resolventDampingOperator_injective : Function.Injective (resolventDampingOperator T) := …
```

**theorem** `TGLV350.Regular.resolventDampingOperator_denseRange` (proof elided · prova elidida)

```lean
theorem resolventDampingOperator_denseRange : DenseRange (resolventDampingOperator T) := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_denseRange` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_denseRange (t : ℝ) : DenseRange (resolventPhaseOperator T t) := …
```

**def** `TGLV350.Regular.resolventImaginaryPower`

> The unitary determined by continuous calculus on a dense damped range.
> It represents the imaginary power of the positive graph operator `(1-T)/T`.

```lean
def resolventImaginaryPower (t : ℝ) : H ≃ₗᵢ[ℂ] H :=
  denseLinearEquiv (resolventPhaseOperator T t).toLinearMap
    (resolventDampingOperator T).toLinearMap
    (resolventDampingOperator_denseRange T hT h1 hi hj)
    (resolventPhaseOperator_norm T hT h1 t)
    (resolventPhaseOperator_denseRange T hT h1 hi hj t)
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_damping` (proof elided · prova elidida)

```lean
theorem resolventImaginaryPower_damping (t : ℝ) (x : H) :
    resolventImaginaryPower T hT h1 hi hj t (resolventDampingOperator T x)=
      resolventPhaseOperator T t x := …
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_zero` (proof elided · prova elidida)

```lean
theorem resolventImaginaryPower_zero (x : H) :
    resolventImaginaryPower T hT h1 hi hj 0 x = x := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_commutes_damping` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_commutes_damping (t : ℝ) :
    Commute (resolventPhaseOperator T t) (resolventDampingOperator T) := …
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_commutes_damping` (proof elided · prova elidida)

```lean
theorem resolventImaginaryPower_commutes_damping (t : ℝ) (x : H) :
    resolventImaginaryPower T hT h1 hi hj t (resolventDampingOperator T x) =
      resolventDampingOperator T (resolventImaginaryPower T hT h1 hi hj t x) := …
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_add` (proof elided · prova elidida)

```lean
theorem resolventImaginaryPower_add (s t : ℝ) (x : H) :
    resolventImaginaryPower T hT h1 hi hj s
        (resolventImaginaryPower T hT h1 hi hj t x) =
      resolventImaginaryPower T hT h1 hi hj (s+t) x := …
```

### `TGLExt.V351ResolventPhaseCalculus` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ResolventPhaseCalculus.lean)

**def** `TGLV350.Regular.resolventDampingOperator`

```lean
def resolventDampingOperator (T : H →L[ℂ] H) : H →L[ℂ] H := T*(1-T)
```

**def** `TGLV350.Regular.resolventPhaseOperator`

```lean
def resolventPhaseOperator (T : H →L[ℂ] H) (t : ℝ) : H →L[ℂ] H :=
  cfc (fun z : ℂ => resolventPhaseFunction t z.re) T
```

**theorem** `TGLV350.Regular.resolventDampingOperator_cfc` (proof elided · prova elidida)

```lean
theorem resolventDampingOperator_cfc (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) :
    cfc (fun z : ℂ => (resolventDamping z.re : ℂ)) T = resolventDampingOperator T := …
```

**theorem** `TGLV350.Regular.resolventDampingOperator_nonneg` (proof elided · prova elidida)

```lean
theorem resolventDampingOperator_nonneg (T : H →L[ℂ] H) (hT : 0 ≤ T) (h1 : T ≤ 1) :
    0 ≤ resolventDampingOperator T := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_zero` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_zero (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) :
    resolventPhaseOperator T 0 = resolventDampingOperator T := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_star` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_star (T : H →L[ℂ] H) (t : ℝ) :
    star (resolventPhaseOperator T t) = resolventPhaseOperator T (-t) := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_mul` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_mul (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (s t : ℝ) :
    resolventPhaseOperator T s * resolventPhaseOperator T t =
      resolventDampingOperator T * resolventPhaseOperator T (s+t) := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_gram` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_gram (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (t : ℝ) :
    star (resolventPhaseOperator T t) * resolventPhaseOperator T t =
      resolventDampingOperator T * resolventDampingOperator T := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_modulus` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_modulus (T : H →L[ℂ] H) (hT : 0 ≤ T) (h1 : T ≤ 1) (t : ℝ) :
    boundedMapModulus (resolventPhaseOperator T t) = resolventDampingOperator T := …
```

**theorem** `TGLV350.Regular.resolventPhaseOperator_norm` (proof elided · prova elidida)

```lean
theorem resolventPhaseOperator_norm (T : H →L[ℂ] H) (hT : 0 ≤ T) (h1 : T ≤ 1)
    (t : ℝ) (x : H) : ‖resolventPhaseOperator T t x‖ = ‖resolventDampingOperator T x‖ := …
```

### `TGLExt.V351ResolventPhaseFunctions` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ResolventPhaseFunctions.lean)

**def** `TGLV350.Regular.resolventDamping`

> Endpoint damping for the imaginary powers of `(1-T)/T`.

```lean
def resolventDamping (x : ℝ) : ℝ := x * (1-x)
```

**def** `TGLV350.Regular.resolventPhaseFunction`

> Only this damped function is fed to bounded continuous functional calculus.

```lean
def resolventPhaseFunction (t x : ℝ) : ℂ :=
  (resolventDamping x : ℂ) * modularPhase t (Real.log ((1-x)/x))
```

**theorem** `TGLV350.Regular.resolventPhaseFunction_norm` (proof elided · prova elidida)

```lean
theorem resolventPhaseFunction_norm (t x : ℝ) :
    ‖resolventPhaseFunction t x‖ = ‖resolventDamping x‖ := …
```

**theorem** `TGLV350.Regular.resolventPhaseFunction_zero_time` (proof elided · prova elidida)

```lean
theorem resolventPhaseFunction_zero_time (x : ℝ) :
    resolventPhaseFunction 0 x = (resolventDamping x : ℂ) := …
```

**theorem** `TGLV350.Regular.resolventPhaseFunction_add` (proof elided · prova elidida)

```lean
theorem resolventPhaseFunction_add (s t x : ℝ) :
    resolventPhaseFunction s x * resolventPhaseFunction t x =
      (resolventDamping x : ℂ) * resolventPhaseFunction (s+t) x := …
```

**theorem** `TGLV350.Regular.resolventPhaseFunction_star` (proof elided · prova elidida)

```lean
theorem resolventPhaseFunction_star (t x : ℝ) :
    star (resolventPhaseFunction t x) = resolventPhaseFunction (-t) x := …
```

**theorem** `TGLV350.Regular.resolventPhaseFunction_gram` (proof elided · prova elidida)

```lean
theorem resolventPhaseFunction_gram (t x : ℝ) :
    star (resolventPhaseFunction t x) * resolventPhaseFunction t x =
      ((resolventDamping x)^2 : ℝ) := …
```

**theorem** `TGLV350.Regular.resolventPhaseFunction_joint_continuous` (proof elided · prova elidida)

> Joint continuity survives the logarithmic singularities at both endpoints.

```lean
theorem resolventPhaseFunction_joint_continuous :
    Continuous (fun p : ℝ × ℝ => resolventPhaseFunction p.1 p.2) := …
```

**theorem** `TGLV350.Regular.resolventPhaseFunction_continuous` (proof elided · prova elidida)

```lean
theorem resolventPhaseFunction_continuous (t : ℝ) : Continuous (resolventPhaseFunction t) := …
```

### `TGLExt.V351ScalarGNSClosedness` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarGNSClosedness.lean)

**theorem** `TGLV350.Regular.scalarGNSCutMap_weight_embedding` (proof elided · prova elidida)

> Extend the existing cut identity from the uniform finite ideal to all n_nu.

```lean
theorem scalarGNSCutMap_weight_embedding (P : SiteProfile) (r : ℝ)
    (A : scalarWeightLeftIdeal P) :
    scalarGNSCutMap P r (scalarWeightGNSEmbedding P A) =
      dualOrbitRepresentation A.val.val (scalarCutVacuum P r) := …
```

**theorem** `TGLV350.Regular.scalarWeightGNSEmbedding_of_cut_actions` (proof elided · prova elidida)

> Countably many existing cuts identify a full weight vector; no finite
> minorant formula for the nontracial weight is used.

```lean
theorem scalarWeightGNSEmbedding_of_cut_actions (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (v : ScalarGNSHilbert P)
    (hcut : ∀ n : ℕ, scalarGNSCutMap P (n : ℝ) v =
      dualOrbitRepresentation A.val (scalarCutVacuum P (n : ℝ))) :
    ∃ hA : A ∈ scalarWeightLeftIdeal P, scalarWeightGNSEmbedding P ⟨A,hA⟩ = v := …
```

**theorem** `TGLV350.Regular.scalarWeightGNSEmbedding_closed_of_bounded_strong` (proof elided · prova elidida)

> The two required convergences close the same GNS inscription. Strong
> operator convergence alone is not asserted to imply convergence in GNS norm.

```lean
theorem scalarWeightGNSEmbedding_closed_of_bounded_strong (P : SiteProfile)
    {ι : Type*} {l : Filter ι} [NeBot l]
    (T : ι → scalarWeightLeftIdeal P)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (v : ScalarGNSHilbert P) (C : ℝ)
    (hbound : ∀ i, ‖(T i).val.val‖ ≤ C)
    (hstrong : ∀ x, Tendsto (fun i => (T i).val.val x) l (𝓝 (A.val x)))
    (hgns : Tendsto (fun i => scalarWeightGNSEmbedding P (T i)) l (𝓝 v)) :
    ∃ hA : A ∈ scalarWeightLeftIdeal P, scalarWeightGNSEmbedding P ⟨A,hA⟩ = v := …
```

### `TGLExt.V351ScalarImaginaryCoreAction` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarImaginaryCoreAction.lean)

**theorem** `TGLV350.Regular.matrixUnit_regular_core_conjugation` (proof elided · prova elidida)

> The regular unitaries act on the existing matrix-unit core element with
> the phase of the original tower flow.

```lean
theorem matrixUnit_regular_core_conjugation (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) (t : ℝ) :
    regularRightCoreElement P t * localBaseCore P N (Matrix.single i j 1) *
        star (regularRightCoreElement P t) =
      modularPhase t (Real.log (localEigenvalue P N i j)) •
        localBaseCore P N (Matrix.single i j 1) := …
```

**theorem** `TGLV350.Regular.matrixUnit_imaginaryPower_base_scaling` (proof elided · prova elidida)

> Reversing the matrix-unit indices converts the proved adjoint action to
> the ordinary left generator; the conjugated phase changes with those indices.

```lean
theorem matrixUnit_imaginaryPower_base_scaling (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) (t : ℝ) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P t
        (scalarGNSRepresentation P (localBaseCore P N (Matrix.single i j 1)) x) =
      modularPhase t (Real.log (localEigenvalue P N i j)) •
        scalarGNSRepresentation P (localBaseCore P N (Matrix.single i j 1))
          (scalarTomitaImaginaryPower P t x) := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_core_conjugation` (proof elided · prova elidida)

> The original Tomita imaginary powers implement Ad(lambda_t) on every
> element of the actual regular core, in its existing scalar GNS representation.
> No separate normality, density, or covariance premise is introduced.

```lean
theorem scalarTomitaImaginaryPower_core_conjugation (P : SiteProfile) (t : ℝ)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P t (scalarGNSRepresentation P A x) =
      scalarGNSRepresentation P
        (regularRightCoreElement P t * A * star (regularRightCoreElement P t))
          (scalarTomitaImaginaryPower P t x) := …
```

### `TGLExt.V351ScalarImaginaryLeftTransport` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarImaginaryLeftTransport.lean)

**theorem** `TGLV350.Regular.matrixUnit_imaginaryPower_left_scaling` (proof elided · prova elidida)

> The same polar antiunitary transports right scaling to the left adjoint
> generator. Its antilinearity conjugates the scalar phase.

```lean
theorem matrixUnit_imaginaryPower_left_scaling (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) (t : ℝ) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P t
        (scalarGNSRepresentation P
          (star (homogeneousRightCoreElement (matrixUnitRightData P N i j))) x) =
      star (modularPhase t (Real.log (localEigenvalue P N i j))) •
        scalarGNSRepresentation P
          (star (homogeneousRightCoreElement (matrixUnitRightData P N i j)))
          (scalarTomitaImaginaryPower P t x) := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_regular_left_commutes` (proof elided · prova elidida)

> The left regular generator commutes with the original imaginary powers,
> using the already constructed right transport and the same J.

```lean
theorem scalarTomitaImaginaryPower_regular_left_commutes (P : SiteProfile)
    (s t : ℝ) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P t
        (scalarGNSRepresentation P (star (regularRightCoreElement P s)) x) =
      scalarGNSRepresentation P (star (regularRightCoreElement P s))
        (scalarTomitaImaginaryPower P t x) := …
```

### `TGLExt.V351ScalarImaginaryRightTransport` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarImaginaryRightTransport.lean)

**theorem** `TGLV350.Regular.matrixUnit_imaginaryPower_right_scaling` (proof elided · prova elidida)

> The modular frequency is transported to the actual imaginary powers of S†S.

```lean
theorem matrixUnit_imaginaryPower_right_scaling (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) (t : ℝ) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P t (homogeneousRightGNS (matrixUnitRightData P N i j) x)=
      modularPhase t (Real.log (localEigenvalue P N i j)) •
        homogeneousRightGNS (matrixUnitRightData P N i j) (scalarTomitaImaginaryPower P t x) := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_regular_right_commutes` (proof elided · prova elidida)

> The right regular group commutes with these same imaginary powers.

```lean
theorem scalarTomitaImaginaryPower_regular_right_commutes (P : SiteProfile) (s t : ℝ)
    (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P t (regularRightGNS P s x)=
      regularRightGNS P s (scalarTomitaImaginaryPower P t x) := …
```

### `TGLExt.V351ScalarMultiplierCalculus` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarMultiplierCalculus.lean)

**def** `TGLV350.Regular.compactScalarField`

> Bounded scalar data for the existing spatial field lift.

```lean
def compactScalarField (g : ℝ → unitInterval) (hg : Continuous g)
    (f : C(unitInterval, ℂ)) : StrongIntegral.Family (H := H) where
  op x := f (g x) • (1 : H →L[ℂ] H)
  continuous_apply v := (f.continuous.comp hg).smul continuous_const
  bound := ‖f‖
  bound_nonneg := norm_nonneg f
  norm_bound x := ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg f) (fun v => by
    change ‖f (g x) • v‖ ≤ ‖f‖ * ‖v‖
    rw [norm_smul]
    exact mul_le_mul_of_nonneg_right (f.norm_coe_le_norm (g x)) (norm_nonneg v))
```

**def** `TGLV350.Regular.compactScalarRepresentation`

> The existing lift, bundled to consume mathlib's naturality of CFC.

```lean
def compactScalarRepresentation (g : ℝ → unitInterval) (hg : Continuous g) :
    C(unitInterval, ℂ) →⋆ₐ[ℂ] (RegularHilbert H →L[ℂ] RegularHilbert H) where …
```

**theorem** `TGLV350.Regular.compactScalarRepresentation_ae` (proof elided · prova elidida)

```lean
theorem compactScalarRepresentation_ae (g : ℝ → unitInterval) (hg : Continuous g)
    (f : C(unitInterval, ℂ)) (u : RegularHilbert H) :
    compactScalarRepresentation g hg f u =ᵐ[volume] fun x => f (g x) • u x := …
```

**theorem** `TGLV350.Regular.compactScalarRepresentation_coordinate` (proof elided · prova elidida)

```lean
theorem compactScalarRepresentation_coordinate (g : ℝ → unitInterval) (hg : Continuous g) :
    compactScalarRepresentation (H := H) g hg
      (⟨fun a => ((a : ℝ) : ℂ), by fun_prop⟩ : C(unitInterval, ℂ)) =
      realScalarMultiplier (fun x => (g x : ℝ)) (continuous_subtype_val.comp hg)
        (fun x => (g x).property.1) (fun x => (g x).property.2) := …
```

**theorem** `TGLV350.Regular.realScalarMultiplier_cfc_ae` (proof elided · prova elidida)

> Continuous functional calculus of the existing positive scalar multiplier
> acts pointwise on L² classes. The global continuity assumption covers the
> resolventPhaseFunction used by the constructed imaginary powers.

```lean
theorem realScalarMultiplier_cfc_ae (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ x, 0 ≤ g x) (h1 : ∀ x, g x ≤ 1)
    (f : ℂ → ℂ) (hf : Continuous f) (u : RegularHilbert H) :
    cfc f (realScalarMultiplier g hg h0 h1) u =ᵐ[volume]
      fun x => f (g x : ℂ) • u x := …
```

### `TGLExt.V351ScalarRightActionAlgebra` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarRightActionAlgebra.lean)

**def** `TGLV350.Regular.ScalarPolarRight`

> The actual polar right identity on the existing full weight domain.

```lean
def ScalarPolarRight (P : SiteProfile) (b : (regularCoreAlgebra P).toStarSubalgebra) : Prop :=
  ∀ A : scalarWeightLeftIdeal P, ∃ h : A.val*b ∈ scalarWeightLeftIdeal P,
    scalarWeightGNSEmbedding P ⟨A.val*b,h⟩ =
      antiunitaryConjugate (scalarTomitaPolarFactor P)
        (scalarGNSRepresentation P (star b)) (scalarWeightGNSEmbedding P A)
```

**theorem** `TGLV350.Regular.scalarPolarRight_iff_cuts` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_iff_cuts (P : SiteProfile)
    (b : (regularCoreAlgebra P).toStarSubalgebra) :
    ScalarPolarRight P b ↔ ∀ A : scalarWeightLeftIdeal P, ∀ n : ℕ,
      scalarGNSCutMap P (n : ℝ)
        (antiunitaryConjugate (scalarTomitaPolarFactor P)
          (scalarGNSRepresentation P (star b)) (scalarWeightGNSEmbedding P A)) =
        dualOrbitRepresentation (A.val.val*b.val) (scalarCutVacuum P (n : ℝ)) := …
```

**theorem** `TGLV350.Regular.scalarPolarRight_zero` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_zero (P : SiteProfile) : ScalarPolarRight P 0 := …
```

**theorem** `TGLV350.Regular.scalarPolarRight_one` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_one (P : SiteProfile) : ScalarPolarRight P 1 := …
```

**theorem** `TGLV350.Regular.scalarPolarRight_add` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_add (P : SiteProfile)
    (b c : (regularCoreAlgebra P).toStarSubalgebra)
    (hb : ScalarPolarRight P b) (hc : ScalarPolarRight P c) : ScalarPolarRight P (b+c) := …
```

**theorem** `TGLV350.Regular.scalarPolarRight_smul` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_smul (P : SiteProfile)
    (b : (regularCoreAlgebra P).toStarSubalgebra) (hb : ScalarPolarRight P b) (c : ℂ) :
    ScalarPolarRight P (c • b) := …
```

**theorem** `TGLV350.Regular.scalarPolarRight_mul` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_mul (P : SiteProfile)
    (b c : (regularCoreAlgebra P).toStarSubalgebra)
    (hb : ScalarPolarRight P b) (hc : ScalarPolarRight P c) : ScalarPolarRight P (b*c) := …
```

**def** `TGLV350.Regular.scalarPolarRightAlgebra`

> The two-sided star condition is explicit; it is not silently inferred
> from a right-boundedness condition on b alone.

```lean
def scalarPolarRightAlgebra (P : SiteProfile) :
    StarSubalgebra ℂ (regularCoreAlgebra P).toStarSubalgebra where …
```

**theorem** `TGLV350.Regular.scalarPolarRight_isClosed` (proof elided · prova elidida)

> Closedness uses bounded cut identities, not a false finite-minorant
> characterization of the nontracial weight.

```lean
theorem scalarPolarRight_isClosed (P : SiteProfile) :
    IsClosed {b : (regularCoreAlgebra P).toStarSubalgebra | ScalarPolarRight P b} := …
```

**theorem** `TGLV350.Regular.scalarPolarRightAlgebra_isClosed` (proof elided · prova elidida)

```lean
theorem scalarPolarRightAlgebra_isClosed (P : SiteProfile) :
    IsClosed (scalarPolarRightAlgebra P : Set (regularCoreAlgebra P).toStarSubalgebra) := …
```

**theorem** `TGLV350.Regular.scalarPolarRightAlgebra_regular_mem` (proof elided · prova elidida)

```lean
theorem scalarPolarRightAlgebra_regular_mem (P : SiteProfile) (t : ℝ) :
    regularRightCoreElement P t ∈ scalarPolarRightAlgebra P := …
```

**theorem** `TGLV350.Regular.scalarRightAction_cfc` (proof elided · prova elidida)

> Consume the ambient CFC, using a norm-closed image of the actual
> right-identity algebra. No CFC or completeness of the core subtype is assumed.

```lean
theorem scalarRightAction_cfc (P : SiteProfile)
    (b : (regularCoreAlgebra P).toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra P) (f : ℂ → ℂ) :
    ∃ hf : cfc f b.val ∈ regularCoreAlgebra P,
      (⟨cfc f b.val,hf⟩ : (regularCoreAlgebra P).toStarSubalgebra) ∈
        scalarPolarRightAlgebra P := …
```

### `TGLExt.V351ScalarRightActionLimits` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarRightActionLimits.lean)

**theorem** `TGLV350.Regular.scalarRightAction_regular` (proof elided · prova elidida)

> The previously constructed right translation is the original polar right
> action on every vector in the full scalar-weight ideal.

```lean
theorem scalarRightAction_regular (P : SiteProfile) (t : ℝ)
    (A : scalarWeightLeftIdeal P) :
    scalarWeightGNSEmbedding P (scalarRegularRightProduct P t A) =
      antiunitaryConjugate (scalarTomitaPolarFactor P)
        (scalarGNSRepresentation P (star (regularRightCoreElement P t)))
          (scalarWeightGNSEmbedding P A) := …
```

**theorem** `TGLV350.Regular.scalarRightAction_closed_of_bounded_strongStar` (proof elided · prova elidida)

> Pass a proved right identity to an actual bounded strong-star limit.
> The approximating family is an input, not asserted to exist by this theorem.

```lean
theorem scalarRightAction_closed_of_bounded_strongStar (P : SiteProfile)
    {ι : Type*} {l : Filter ι} [NeBot l]
    (b : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (C : ℝ)
    (hbound : ∀ i, ‖(b i).val‖ ≤ C)
    (hstrong : ∀ x, Tendsto (fun i => (b i).val x) l (𝓝 (B.val x)))
    (hadjoint : ∀ x, Tendsto (fun i => (star (b i)).val x) l (𝓝 ((star B).val x)))
    (A : scalarWeightLeftIdeal P)
    (hact : ∀ i, ∃ hi : A.val * b i ∈ scalarWeightLeftIdeal P,
      scalarWeightGNSEmbedding P ⟨A.val*b i,hi⟩ =
        antiunitaryConjugate (scalarTomitaPolarFactor P)
          (scalarGNSRepresentation P (star (b i))) (scalarWeightGNSEmbedding P A)) :
    ∃ hAB : A.val * B ∈ scalarWeightLeftIdeal P,
      scalarWeightGNSEmbedding P ⟨A.val*B,hAB⟩ =
        antiunitaryConjugate (scalarTomitaPolarFactor P)
          (scalarGNSRepresentation P (star B)) (scalarWeightGNSEmbedding P A) := …
```

### `TGLExt.V351ScalarTomitaImaginaryConjugation` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarTomitaImaginaryConjugation.lean)

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_polar_commutes` (proof elided · prova elidida)

> The original polar antiunitary commutes with the original resolvent phase group.
> This is not yet identification of the modular action with regular conjugation.

```lean
theorem scalarTomitaImaginaryPower_polar_commutes (P : SiteProfile) (t : ℝ)
    (x : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P (scalarTomitaImaginaryPower P t x) =
      scalarTomitaImaginaryPower P t (scalarTomitaPolarFactor P x) := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_polar_conjugate` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_polar_conjugate (P : SiteProfile) (t : ℝ)
    (x : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P
      (scalarTomitaImaginaryPower P t ((scalarTomitaPolarFactor P).symm x)) =
        scalarTomitaImaginaryPower P t x := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_polar_operator` (proof elided · prova elidida)

> Equality of bounded complex-linear operators, not just a formal pairing.

```lean
theorem scalarTomitaImaginaryPower_polar_operator (P : SiteProfile) (t : ℝ) :
    antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarTomitaImaginaryPower P t).toLinearIsometry.toContinuousLinearMap =
        (scalarTomitaImaginaryPower P t).toLinearIsometry.toContinuousLinearMap := …
```

### `TGLExt.V351ScalarTomitaImaginaryPowers` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarTomitaImaginaryPowers.lean)

**theorem** `TGLV350.Regular.scalarTomitaResolvent_complement_injective` (proof elided · prova elidida)

> The second endpoint has no kernel, by the actual antiunitary resolvent flip.

```lean
theorem scalarTomitaResolvent_complement_injective :
    Function.Injective (1-scalarTomitaResolvent P : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) := …
```

**def** `TGLV350.Regular.scalarTomitaImaginaryPower`

> Imaginary powers of the same S†S, defined by its already identified resolvent.
> No identification with the regular modular automorphism is claimed here.

```lean
def scalarTomitaImaginaryPower (t : ℝ) : ScalarGNSHilbert P ≃ₗᵢ[ℂ] ScalarGNSHilbert P :=
  resolventImaginaryPower (scalarTomitaResolvent P) (scalarTomitaResolvent_nonneg P)
    (scalarTomitaResolvent_le_one P) (scalarTomitaResolvent_injective P)
    (scalarTomitaResolvent_complement_injective P) t
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_damping` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_damping (t : ℝ) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P t (resolventDampingOperator (scalarTomitaResolvent P) x)=
      resolventPhaseOperator (scalarTomitaResolvent P) t x := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_unique` (proof elided · prova elidida)

> The dense-range identity uniquely specifies this operator among bounded maps.

```lean
theorem scalarTomitaImaginaryPower_unique (t : ℝ)
    (U : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hU : ∀ x, U (resolventDampingOperator (scalarTomitaResolvent P) x)=
      resolventPhaseOperator (scalarTomitaResolvent P) t x) (x : ScalarGNSHilbert P) :
    U x=scalarTomitaImaginaryPower P t x := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_zero` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_zero (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P 0 x=x := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_add` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_add (s t : ℝ) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P s (scalarTomitaImaginaryPower P t x)=
      scalarTomitaImaginaryPower P (s+t) x := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_strongly_continuous` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_strongly_continuous (x : ScalarGNSHilbert P) :
    Continuous (fun t : ℝ => scalarTomitaImaginaryPower P t x) := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_inverse` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_inverse (t : ℝ) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P (-t) (scalarTomitaImaginaryPower P t x)=x := …
```

### `TGLExt.V351ScalarWeightSemifiniteness` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScalarWeightSemifiniteness.lean)

**theorem** `TGLV351.scalarWeight_square_finite_wot_closure` (proof elided · prova elidida)

> The square-finite domain of the actual scalar weight is WOT dense in
> the same regular core. This is the usual semifiniteness criterion for a
> normal weight; it is not a claim about finite positive minorants of each input.

```lean
theorem scalarWeight_square_finite_wot_closure (P : SiteProfile) :
    closure {A : RegularHilbert (TowerHilbert P) →WOT[ℂ]
        RegularHilbert (TowerHilbert P) |
      A.toCLM ∈ regularCoreAlgebra P ∧ HasFiniteScalarSquare P A.toCLM} =
    {A : RegularHilbert (TowerHilbert P) →WOT[ℂ]
        RegularHilbert (TowerHilbert P) | A.toCLM ∈ regularCoreAlgebra P} := …
```

**theorem** `TGLV351.scalarWeight_unit_not_square_finite` (proof elided · prova elidida)

> Semifiniteness does not mean that the unit itself has finite weight.

```lean
theorem scalarWeight_unit_not_square_finite (P : SiteProfile) :
    ¬ HasFiniteScalarSquare P
      (1 : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) := …
```

### `TGLExt.V351ScaledResolventCalculus` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScaledResolventCalculus.lean)

**theorem** `TGLV350.Regular.positive_contraction_spectrum_bounds` (proof elided · prova elidida)

```lean
theorem positive_contraction_spectrum_bounds (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) {x : ℝ} (hx : x ∈ spectrum ℝ T) :
    x ∈ Set.Icc (0 : ℝ) 1 := …
```

**theorem** `TGLV350.Regular.scaledResolventDenominator_real_cfc` (proof elided · prova elidida)

```lean
theorem scaledResolventDenominator_real_cfc (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (r : ℝ) :
    cfc (fun x : ℝ => r+(1-r)*x) T = scaledResolventDenominator T r := …
```

**theorem** `TGLV350.Regular.scaledResolventCoordinate_cfc` (proof elided · prova elidida)

```lean
theorem scaledResolventCoordinate_cfc (T : H →L[ℂ] H) (hT : 0 ≤ T) (h1 : T ≤ 1)
    (r : ℝ) (hr : 0<r) :
    cfc (fun z : ℂ => (scaledResolventCoordinate r z.re : ℂ)) T = scaledPositiveResolvent T r := …
```

**theorem** `TGLV350.Regular.scaledResolventCoordinate_continuousOn_spectrum` (proof elided · prova elidida)

```lean
theorem scaledResolventCoordinate_continuousOn_spectrum (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0<r) :
    ContinuousOn (fun z : ℂ => (scaledResolventCoordinate r z.re : ℂ)) (spectrum ℂ T) := …
```

**theorem** `TGLV350.Regular.scaledResolventDampingFactor_continuousOn_spectrum` (proof elided · prova elidida)

```lean
theorem scaledResolventDampingFactor_continuousOn_spectrum (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0<r) :
    ContinuousOn (fun z : ℂ => (scaledResolventDampingFactor r z.re : ℂ)) (spectrum ℂ T) := …
```

**def** `TGLV350.Regular.scaledResolventDampingOperator`

> The invertible bounded correction to the damping under positive scaling.

```lean
def scaledResolventDampingOperator (T : H →L[ℂ] H) (r : ℝ) : H →L[ℂ] H :=
  cfc (fun z : ℂ => (scaledResolventDampingFactor r z.re : ℂ)) T
```

**theorem** `TGLV350.Regular.scaledResolventDampingOperator_isUnit` (proof elided · prova elidida)

```lean
theorem scaledResolventDampingOperator_isUnit (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0<r) :
    IsUnit (scaledResolventDampingOperator T r) := …
```

**theorem** `TGLV350.Regular.scaledPositiveResolvent_damping` (proof elided · prova elidida)

```lean
theorem scaledPositiveResolvent_damping (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0<r) :
    resolventDampingOperator (scaledPositiveResolvent T r) =
      resolventDampingOperator T * scaledResolventDampingOperator T r := …
```

**theorem** `TGLV350.Regular.scaledPositiveResolvent_phase` (proof elided · prova elidida)

```lean
theorem scaledPositiveResolvent_phase (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0<r) (t : ℝ) :
    resolventPhaseOperator (scaledPositiveResolvent T r) t =
      modularPhase t (Real.log r) • (resolventPhaseOperator T t * scaledResolventDampingOperator T r) := …
```

### `TGLExt.V351ScaledResolventFunctions` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ScaledResolventFunctions.lean)

**def** `TGLV350.Regular.scaledResolventCoordinate`

```lean
def scaledResolventCoordinate (r x : ℝ) : ℝ := x/(r+(1-r)*x)
```

**def** `TGLV350.Regular.scaledResolventDampingFactor`

```lean
def scaledResolventDampingFactor (r x : ℝ) : ℝ := r/(r+(1-r)*x)^2
```

**theorem** `TGLV350.Regular.scaledResolventDenominator_scalar_pos` (proof elided · prova elidida)

```lean
theorem scaledResolventDenominator_scalar_pos (r : ℝ) (hr : 0<r) (x : ℝ)
    (hx : x ∈ Set.Icc (0 : ℝ) 1) : 0<r+(1-r)*x := …
```

**theorem** `TGLV350.Regular.scaledResolventCoordinate_complement` (proof elided · prova elidida)

```lean
theorem scaledResolventCoordinate_complement (r x : ℝ) (hd : r+(1-r)*x ≠ 0) :
    1-scaledResolventCoordinate r x = r*(1-x)/(r+(1-r)*x) := …
```

**theorem** `TGLV350.Regular.scaledResolventCoordinate_ratio` (proof elided · prova elidida)

```lean
theorem scaledResolventCoordinate_ratio (r x : ℝ) (hx : x≠0) (hd : r+(1-r)*x ≠ 0) :
    (1-scaledResolventCoordinate r x)/scaledResolventCoordinate r x = r*((1-x)/x) := …
```

**theorem** `TGLV350.Regular.scaledResolventCoordinate_damping` (proof elided · prova elidida)

```lean
theorem scaledResolventCoordinate_damping (r x : ℝ) (hd : r+(1-r)*x ≠ 0) :
    resolventDamping (scaledResolventCoordinate r x)=
      resolventDamping x * scaledResolventDampingFactor r x := …
```

**theorem** `TGLV350.Regular.scaledResolventCoordinate_phase` (proof elided · prova elidida)

```lean
theorem scaledResolventCoordinate_phase (r : ℝ) (hr : 0<r) (t x : ℝ)
    (hd : r+(1-r)*x ≠ 0) :
    resolventPhaseFunction t (scaledResolventCoordinate r x)=
      modularPhase t (Real.log r) * resolventPhaseFunction t x *
        (scaledResolventDampingFactor r x : ℂ) := …
```

### `TGLExt.V351SineResolventApprox` · v357 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351SineResolventApprox.lean)

**def** `TGLV350.Regular.sineWindow`

```lean
private def sineWindow (m x : ℝ) : ℝ := (1+Real.sin (2*Real.pi*x/m))/2
```

**theorem** `TGLV350.Regular.sineWindow_continuous` (proof elided · prova elidida)

```lean
private theorem sineWindow_continuous (m : ℝ) : Continuous (sineWindow m) := …
```

**theorem** `TGLV350.Regular.sineWindow_nonneg` (proof elided · prova elidida)

```lean
private theorem sineWindow_nonneg (m x : ℝ) : 0 ≤ sineWindow m x := …
```

**theorem** `TGLV350.Regular.sineWindow_le_one` (proof elided · prova elidida)

```lean
private theorem sineWindow_le_one (m x : ℝ) : sineWindow m x ≤ 1 := …
```

**def** `TGLV350.Regular.regularSineWindowCore`

> An explicit bounded combination of the original regular translations.

```lean
def regularSineWindowCore (P : SiteProfile) (m : ℝ) :
    (regularCoreAlgebra P).toStarSubalgebra :=
  (1/2 : ℂ) • 1 + (1/(4*Complex.I) : ℂ) •
    (regularRightCoreElement P (-1/m) - regularRightCoreElement P (1/m))
```

**theorem** `TGLV350.Regular.regularSineWindowCore_right` (proof elided · prova elidida)

```lean
theorem regularSineWindowCore_right (P : SiteProfile) (m : ℝ) :
    regularSineWindowCore P m ∈ scalarPolarRightAlgebra P := …
```

**theorem** `TGLV350.Regular.sineWindow_character` (proof elided · prova elidida)

```lean
private theorem sineWindow_character (m x : ℝ) :
    (1/2 : ℂ) + (1/(4*Complex.I) : ℂ) *
      (characterPhase (2*Real.pi*(-1/m)) x - characterPhase (2*Real.pi*(1/m)) x) =
      (sineWindow m x : ℂ) := …
```

**theorem** `TGLV350.Regular.sineWindow_multiplier` (proof elided · prova elidida)

```lean
private theorem sineWindow_multiplier
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (m : ℝ) :
    realScalarMultiplier (H := H) (sineWindow m) (sineWindow_continuous m)
      (sineWindow_nonneg m) (sineWindow_le_one m) =
    (1/2 : ℂ) • 1 + (1/(4*Complex.I) : ℂ) •
      (characterMultiplier (2*Real.pi*(-1/m)) - characterMultiplier (2*Real.pi*(1/m))) := …
```

**theorem** `TGLV350.Regular.regularSineWindowCore_spectral` (proof elided · prova elidida)

```lean
theorem regularSineWindowCore_spectral (P : SiteProfile) (m : ℝ) :
    (regularSineWindowCore P m).val =
      (regularSpectralCoordinates P).conjStarAlgEquiv
        (realScalarMultiplier (sineWindow m) (sineWindow_continuous m)
          (sineWindow_nonneg m) (sineWindow_le_one m)) := …
```

**def** `TGLV350.Regular.regularSineResolvent`

> Spectral approximants, subsequently identified with CFC of the actual
> regular translation combinations. No new logarithm or unbounded operator.

```lean
def regularSineResolvent (P : SiteProfile) (m : ℝ) :
    RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P) :=
  (regularSpectralCoordinates P).conjStarAlgEquiv
    (realScalarMultiplier (fun x => Real.sigmoid (m*Real.sin (2*Real.pi*x/m)))
      (by fun_prop) (fun x => Real.sigmoid_nonneg _) (fun x => Real.sigmoid_le_one _))
```

**theorem** `TGLV350.Regular.regularSineResolvent_cfc` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_cfc (P : SiteProfile) (m : ℝ) :
    regularSineResolvent P m =
      cfc (fun z : ℂ => (Real.sigmoid (m*(2*z.re-1)) : ℂ))
        (regularSineWindowCore P m).val := …
```

**theorem** `TGLV350.Regular.regularSineResolvent_right` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_right (P : SiteProfile) (m : ℝ) :
    ∃ h : regularSineResolvent P m ∈ regularCoreAlgebra P,
      (⟨regularSineResolvent P m,h⟩ : (regularCoreAlgebra P).toStarSubalgebra) ∈
        scalarPolarRightAlgebra P := …
```

**theorem** `TGLV350.Regular.sine_rescaled_tendsto` (proof elided · prova elidida)

```lean
theorem sine_rescaled_tendsto (x : ℝ) :
    Tendsto (fun n : ℕ => ((n : ℝ)+1)*Real.sin (x/((n : ℝ)+1))) atTop (𝓝 x) := …
```

**theorem** `TGLV350.Regular.scalarMultiplier_sequence_tendsto` (proof elided · prova elidida)

```lean
private theorem scalarMultiplier_sequence_tendsto
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (g : ℕ → ℝ → ℝ) (g0 : ℝ → ℝ) (hg : ∀ n, Continuous (g n)) (hg0 : Continuous g0)
    (hlo : ∀ n x, 0 ≤ g n x) (hhi : ∀ n x, g n x ≤ 1)
    (hlo0 : ∀ x, 0 ≤ g0 x) (hhi0 : ∀ x, g0 x ≤ 1)
    (ht : ∀ x, Tendsto (fun n => g n x) atTop (𝓝 (g0 x))) (u : RegularHilbert H) :
    Tendsto (fun n => realScalarMultiplier (g n) (hg n) (hlo n) (hhi n) u) atTop
      (𝓝 (realScalarMultiplier g0 hg0 hlo0 hhi0 u)) := …
```

**theorem** `TGLV350.Regular.regularSineResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_nonneg (P : SiteProfile) (m : ℝ) :
    0 ≤ regularSineResolvent P m := …
```

**theorem** `TGLV350.Regular.regularSineResolvent_norm_le` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_norm_le (P : SiteProfile) (m : ℝ) :
    ‖regularSineResolvent P m‖ ≤ 1 := …
```

**theorem** `TGLV350.Regular.regularSineResolvent_tendsto` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_tendsto (P : SiteProfile) (u : RegularHilbert (TowerHilbert P)) :
    Tendsto (fun n : ℕ => regularSineResolvent P ((n : ℝ)+1) u) atTop
      (𝓝 (regularSpectralResolvent P u)) := …
```

**theorem** `TGLV350.Regular.regularSpectralResolvent_right` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_right (P : SiteProfile) :
    (⟨regularSpectralResolvent P,regularSpectralResolvent_mem P⟩ :
      (regularCoreAlgebra P).toStarSubalgebra) ∈ scalarPolarRightAlgebra P := …
```

### `TGLExt.V351WeightAverageRecovery` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351WeightAverageRecovery.lean)

**theorem** `TGLV350.Regular.scalarWeight_square_eq_iSup_averages` (proof elided · prova elidida)

> The existing averages recover every square value, including infinity.
> The sequence of regularized squares is not asserted to be monotone or below
> the original square in operator order.

```lean
theorem scalarWeight_square_eq_iSup_averages (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    dualQuadraticIntegral (star A.val*A.val) (regularVacuum P) =
      ⨆ n : ℕ, dualQuadraticIntegral
        (star (A.val*regularAverage P (1/((n : ℝ)+1))) *
          (A.val*regularAverage P (1/((n : ℝ)+1)))) (regularVacuum P) := …
```

### `TGLExt.V354BoundedPolar` · v357 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354BoundedPolar.lean)

**def** `TGLV354.closedRangeMap`

```lean
private def closedRangeMap (a : H →L[ℂ] H) : H →ₗ[ℂ] a.range.topologicalClosure :=
  a.toLinearMap.codRestrict a.range.topologicalClosure
    (fun x => a.range.le_topologicalClosure ⟨x,rfl⟩)
```

**theorem** `TGLV354.closedRangeMap_dense` (proof elided · prova elidida)

```lean
private theorem closedRangeMap_dense (a : H →L[ℂ] H) : DenseRange (closedRangeMap a) := …
```

**def** `TGLV354.rangeFactor`

> Extend the factor on the closure of the range and set it to zero on the orthogonal complement.

```lean
private def rangeFactor (T a : H →L[ℂ] H) : H →L[ℂ] H :=
  (T.toLinearMap.extendOfNorm (closedRangeMap a)).comp
    a.range.topologicalClosure.orthogonalProjectionOnto
```

**theorem** `TGLV354.rangeFactor_apply` (proof elided · prova elidida)

```lean
private theorem rangeFactor_apply (T a : H →L[ℂ] H)
    (hn : ∀ x, ‖T x‖ = ‖a x‖) (x : H) : rangeFactor T a (a x) = T x := …
```

**theorem** `TGLV354.rangeFactor_norm` (proof elided · prova elidida)

```lean
private theorem rangeFactor_norm (T a : H →L[ℂ] H)
    (hn : ∀ x, ‖T x‖ = ‖a x‖) (x : H) :
    ‖rangeFactor T a x‖ = ‖a.range.topologicalClosure.starProjection x‖ := …
```

**theorem** `TGLV354.boundedAbsolute_norm` (proof elided · prova elidida)

> The absolute value of a bounded operator preserves its image norms.

```lean
theorem boundedAbsolute_norm (T : H →L[ℂ] H) (x : H) :
    ‖CFC.sqrt (star T*T) x‖ = ‖T x‖ := …
```

**def** `TGLV354.boundedPolar`

> The polar factor is constructed by extension, with no partial-isometry premise.

```lean
def boundedPolar (T : H →L[ℂ] H) : H →L[ℂ] H :=
  rangeFactor T (CFC.sqrt (star T*T))
```

**theorem** `TGLV354.boundedPolar_mul_absolute` (proof elided · prova elidida)

```lean
theorem boundedPolar_mul_absolute (T : H →L[ℂ] H) :
    boundedPolar T * CFC.sqrt (star T*T) = T := …
```

**theorem** `TGLV354.boundedAbsolute_ker` (proof elided · prova elidida)

```lean
private theorem boundedAbsolute_ker (T : H →L[ℂ] H) :
    (CFC.sqrt (star T*T)).ker = T.ker := …
```

**theorem** `TGLV354.boundedAbsolute_range` (proof elided · prova elidida)

```lean
theorem boundedAbsolute_range (T : H →L[ℂ] H) :
    (CFC.sqrt (star T*T)).range.topologicalClosure = T.kerᗮ := …
```

**theorem** `TGLV354.boundedPolar_norm` (proof elided · prova elidida)

```lean
theorem boundedPolar_norm (T : H →L[ℂ] H) (x : H) :
    ‖boundedPolar T x‖ = ‖T.kerᗮ.starProjection x‖ := …
```

**theorem** `TGLV354.boundedPolar_apply_eq_zero_iff` (proof elided · prova elidida)

```lean
theorem boundedPolar_apply_eq_zero_iff (T : H →L[ℂ] H) (x : H) :
    boundedPolar T x = 0 ↔ T x = 0 := …
```

**theorem** `TGLV354.boundedPolar_star_mul` (proof elided · prova elidida)

```lean
theorem boundedPolar_star_mul (T : H →L[ℂ] H) :
    star (boundedPolar T)*boundedPolar T = T.kerᗮ.starProjection := …
```

**theorem** `TGLV354.boundedPolar_initial_support` (proof elided · prova elidida)

```lean
theorem boundedPolar_initial_support (T : H →L[ℂ] H) :
    boundedPolar T * T.kerᗮ.starProjection = boundedPolar T := …
```

**theorem** `TGLV354.boundedPolar_range_le` (proof elided · prova elidida)

```lean
private theorem boundedPolar_range_le (T : H →L[ℂ] H) :
    (boundedPolar T).range ≤ T.range.topologicalClosure := …
```

**theorem** `TGLV354.boundedPolar_mul_star` (proof elided · prova elidida)

> Both support projections are computed from the actual operator.

```lean
theorem boundedPolar_mul_star (T : H →L[ℂ] H) :
    boundedPolar T * star (boundedPolar T) = T.range.topologicalClosure.starProjection := …
```

**theorem** `TGLV354.boundedPolar_commutes` (proof elided · prova elidida)

> Commutation is transported through the constructed polar factor.

```lean
theorem boundedPolar_commutes (T B : H →L[ℂ] H)
    (hT : Commute T B) (hstar : Commute (star T) B) :
    Commute (boundedPolar T) B := …
```

**theorem** `TGLV354.boundedPolar_mem` (proof elided · prova elidida)

> A bounded operator in N has its constructed polar factor in the same N.

```lean
theorem boundedPolar_mem (N : VonNeumannAlgebra H) (T : H →L[ℂ] H) (hT : T ∈ N) :
    boundedPolar T ∈ N := …
```

### `TGLExt.V354CoreProjectionLattice` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354CoreProjectionLattice.lean)

**def** `TGLV354.coreProjectionSpaces`

> All closed subspaces whose orthogonal projections belong to N.

```lean
def coreProjectionSpaces (N : VonNeumannAlgebra H) : Sublattice (ClosedSubmodule ℂ H) where
  carrier := {S | ∀ B ∈ N.commutant, S ≤ S.comap B}
  supClosed' := by
    intro S hS T hT B hB
    apply sup_le
    · intro x hx
      exact (le_sup_left : S ≤ S ⊔ T) (hS B hB hx)
    · intro x hx
      exact (le_sup_right : T ≤ S ⊔ T) (hT B hB hx)
  infClosed' := by
    intro S hS T hT B hB x hx
    exact ⟨hS B hB hx.1, hT B hB hx.2⟩
```

**abbrev** `TGLV354.CoreProjection`

```lean
abbrev CoreProjection (N : VonNeumannAlgebra H) : Type := coreProjectionSpaces N
```

**instance** `(instance)`

```lean
instance (N : VonNeumannAlgebra H) : BoundedOrder (CoreProjection N) where
  top := ⟨⊤, by intro B hB; exact le_top⟩
  bot := ⟨⊥, by intro B hB; exact bot_le⟩
  le_top _ := le_top (α := ClosedSubmodule ℂ H)
  bot_le _ := bot_le (α := ClosedSubmodule ℂ H)
```

**def** `TGLV354.CoreProjection.operator`

> The concrete orthogonal projection, not a numeric stand-in.

```lean
def CoreProjection.operator {N : VonNeumannAlgebra H} (p : CoreProjection N) : H →L[ℂ] H :=
  p.val.toSubmodule.starProjection
```

**theorem** `TGLV354.CoreProjection.operator_mem` (proof elided · prova elidida)

```lean
theorem CoreProjection.operator_mem {N : VonNeumannAlgebra H} (p : CoreProjection N) :
    p.operator ∈ N := …
```

**theorem** `TGLV354.CoreProjection.operator_le_iff` (proof elided · prova elidida)

```lean
theorem CoreProjection.operator_le_iff {N : VonNeumannAlgebra H} (p q : CoreProjection N) :
    p.operator ≤ q.operator ↔ p ≤ q := …
```

**def** `TGLV354.CoreProjection.ofOperator`

> Every actual projection in N is represented, so the lattice is the full projection lattice.

```lean
def CoreProjection.ofOperator (N : VonNeumannAlgebra H) (e : H →L[ℂ] H)
    (he : IsStarProjection e) (hm : e ∈ N) : CoreProjection N :=
  ⟨⟨e.range,ContinuousLinearMap.IsIdempotentElem.isClosed_range he.isIdempotentElem⟩,
    (VonNeumannAlgebra.IsStarProjection.mem_iff he N).mp hm⟩
```

**theorem** `TGLV354.CoreProjection.operator_ofOperator` (proof elided · prova elidida)

```lean
theorem CoreProjection.operator_ofOperator (N : VonNeumannAlgebra H) (e : H →L[ℂ] H)
    (he : IsStarProjection e) (hm : e ∈ N) :
    (CoreProjection.ofOperator N e he hm).operator = e := …
```

**theorem** `TGLV354.CoreProjection.operator_bot` (proof elided · prova elidida)

```lean
@[simp] theorem CoreProjection.operator_bot (N : VonNeumannAlgebra H) :
    (⊥ : CoreProjection N).operator=0 := …
```

**theorem** `TGLV354.CoreProjection.sup_apply_eq_zero` (proof elided · prova elidida)

```lean
theorem CoreProjection.sup_apply_eq_zero {N : VonNeumannAlgebra H}
    (p q : CoreProjection N) (x : H) (hp : p.operator x=0) (hq : q.operator x=0) :
    (p ⊔ q).operator x=0 := …
```

**def** `TGLV354.CoreProjection.positive`

```lean
def CoreProjection.positive (P : SiteProfile) (p : CoreProjection (regularCoreAlgebra P)) :
    PositiveCoreInput P := ⟨p.operator,p.operator_mem,
      (show IsStarProjection p.operator from isStarProjection_starProjection).nonneg⟩
```

**def** `TGLV354.coreProjectionTrace`

> A1 restricted to every actual projection of the same regular core.

```lean
def coreProjectionTrace (P : SiteProfile) :
    SemifiniteTraceData (CoreProjection (regularCoreAlgebra P)) where
  tau p := scalarInverseLimitWeight P (p.positive P)
  mono := fun {p q} h => scalarInverseLimitWeight_mono P _ _
    ((CoreProjection.operator_le_iff p q).mpr h)
  faithful := by
    intro p hp
    have hz := congrArg Subtype.val ((scalarInverseLimitWeight_faithful P _).mp hp)
    change p.operator = 0 at hz
    apply bot_unique
    intro x hx
    have hh : p.operator x = x := Submodule.starProjection_eq_self_iff.mpr hx
    rw [hz, ContinuousLinearMap.zero_apply] at hh
    exact hh.symm
```

### `TGLExt.V354CyclicTraceCompletion` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354CyclicTraceCompletion.lean)

**def** `TGLV354.TraceCompletion.asCore`

```lean
private def asCore {P : SiteProfile} (p : PositiveCoreInput P) :
    (regularCoreAlgebra P).toStarSubalgebra := ⟨p.val, p.property.1⟩
```

**def** `TGLV354.TraceCompletion.cyclicTraceCandidate`

> A cyclic candidate, defined on the actual regular core. Agreement with A1
> on the positive cone is a separate analytic obligation, not part of this definition.

```lean
def cyclicTraceCandidate (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra) : ENNReal :=
  ⨆ (p : PositiveCoreInput P) (_ : ShiftRelated (asCore p) a),
    scalarInverseLimitWeight P p
```

**theorem** `TGLV354.TraceCompletion.positiveTrace_le_cyclicTraceCandidate` (proof elided · prova elidida)

```lean
theorem positiveTrace_le_cyclicTraceCandidate (P : SiteProfile) (p : PositiveCoreInput P) :
    scalarInverseLimitWeight P p ≤ cyclicTraceCandidate P (asCore p) := …
```

**theorem** `TGLV354.TraceCompletion.cyclicTraceCandidate_related` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_related (P : SiteProfile)
    {a b : (regularCoreAlgebra P).toStarSubalgebra} (h : ShiftRelated a b) :
    cyclicTraceCandidate P a = cyclicTraceCandidate P b := …
```

**theorem** `TGLV354.TraceCompletion.cyclicTraceCandidate_cyclic` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_cyclic (P : SiteProfile)
    (x y : (regularCoreAlgebra P).toStarSubalgebra) :
    cyclicTraceCandidate P (x*y) = cyclicTraceCandidate P (y*x) := …
```

**theorem** `TGLV354.TraceCompletion.star_asCore` (proof elided · prova elidida)

```lean
private theorem star_asCore {P : SiteProfile} (p : PositiveCoreInput P) :
    star (asCore p) = asCore p := …
```

**theorem** `TGLV354.TraceCompletion.candidate_star_le` (proof elided · prova elidida)

```lean
private theorem candidate_star_le (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra) :
    cyclicTraceCandidate P (star a) ≤ cyclicTraceCandidate P a := …
```

**theorem** `TGLV354.TraceCompletion.cyclicTraceCandidate_star` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_star (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra) :
    cyclicTraceCandidate P (star a) = cyclicTraceCandidate P a := …
```

**theorem** `TGLV354.TraceCompletion.dual_cancel` (proof elided · prova elidida)

```lean
private theorem dual_cancel (P : SiteProfile) (s : ℝ)
    (a : (regularCoreAlgebra P).toStarSubalgebra) :
    regularDualAction P s (regularDualAction P (-s) a) = a := …
```

**theorem** `TGLV354.TraceCompletion.positive_dual_cancel` (proof elided · prova elidida)

```lean
private theorem positive_dual_cancel (P : SiteProfile) (s : ℝ)
    (p : PositiveCoreInput P) : positiveDual P s (positiveDual P (-s) p) = p := …
```

**theorem** `TGLV354.TraceCompletion.cyclicTraceCandidate_dual` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_dual (P : SiteProfile) (s : ℝ)
    (a : (regularCoreAlgebra P).toStarSubalgebra) :
    cyclicTraceCandidate P (regularDualAction P s a) =
      ENNReal.ofReal (Real.exp (-s)) * cyclicTraceCandidate P a := …
```

**theorem** `TGLV354.TraceCompletion.selfAdjoint_related_zero` (proof elided · prova elidida)

```lean
private theorem selfAdjoint_related_zero {A : Type*}
    [NormedRing A] [StarRing A] [CStarRing A]
    {a : A} (ha : IsSelfAdjoint a) (h : ShiftRelated a 0) : a = 0 := …
```

**theorem** `TGLV354.TraceCompletion.cyclicTraceCandidate_zero` (proof elided · prova elidida)

> Zero is fixed without assuming the still-open positive compatibility law:
> a positive operator shift-related to zero is nilpotent and hence zero.

```lean
theorem cyclicTraceCandidate_zero (P : SiteProfile) :
    cyclicTraceCandidate P 0 = 0 := …
```

**theorem** `TGLV354.TraceCompletion.cyclicTraceCandidate_positive_faithful` (proof elided · prova elidida)

> The candidate cannot turn a nonzero positive operator into zero. This is
> weaker than agreement with A1; it supplies no upper bound on positive readings.

```lean
theorem cyclicTraceCandidate_positive_faithful (P : SiteProfile) (p : PositiveCoreInput P) :
    cyclicTraceCandidate P (asCore p) = 0 ↔ p = PositiveCoreInput.zero P := …
```

**theorem** `TGLV354.TraceCompletion.cyclicTraceCandidate_positive_of_compatibility` (proof elided · prova elidida)

> Exact remaining analytic obligation. This implication does not construct
> its premise and does not instantiate ContinuousCoreData or move a gate.

```lean
theorem cyclicTraceCandidate_positive_of_compatibility (P : SiteProfile)
    (compatible : ∀ p q : PositiveCoreInput P,
      ShiftRelated (asCore p) (asCore q) →
      scalarInverseLimitWeight P p = scalarInverseLimitWeight P q)
    (p : PositiveCoreInput P) :
    cyclicTraceCandidate P (asCore p) = scalarInverseLimitWeight P p := …
```

### `TGLExt.V354FiniteEqualSplit` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354FiniteEqualSplit.lean)

**theorem** `TGLV350.Regular.scalarTrace_finite_equal_split` (proof elided · prova elidida)

> Two orthogonal finite projections, with equal positive A1 trace, constructed
> inside the regular core. The equality is A1 quadratic traciality applied to vq.

```lean
theorem scalarTrace_finite_equal_split (P : SiteProfile) :
    ∃ q r : PositiveCoreInput P,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val * r.val = 0 ∧
      scalarInverseLimitWeight P q = scalarInverseLimitWeight P r ∧
      0 < scalarInverseLimitWeight P q ∧ scalarInverseLimitWeight P q < ⊤ := …
```

**theorem** `TGLV350.Regular.scalarTrace_finite_split_support` (proof elided · prova elidida)

> The sum is a nonzero finite projection with two equal positive faces.

```lean
theorem scalarTrace_finite_split_support (P : SiteProfile) :
    ∃ q r : PositiveCoreInput P,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      IsStarProjection (q.add r).val ∧
      0 < scalarInverseLimitWeight P (q.add r) ∧
      scalarInverseLimitWeight P (q.add r) < ⊤ ∧
      scalarInverseLimitWeight P q = scalarInverseLimitWeight P r ∧
      0 < scalarInverseLimitWeight P q := …
```

### `TGLExt.V354FiniteTraceSupport` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354FiniteTraceSupport.lean)

**theorem** `TGLV350.Regular.regularTrace_finite_positive_below` (proof elided · prova elidida)

> The finite minorant is produced from the existing trace, not assumed.

```lean
theorem regularTrace_finite_positive_below (P : SiteProfile)
    (T : RegularCoreTraceData P) (X : PositiveCoreInput P)
    (hX : X ≠ PositiveCoreInput.zero P) :
    ∃ Y : PositiveCoreInput P, Y ≤ X ∧ 0 < T.value Y ∧ T.value Y < ⊤ := …
```

**theorem** `TGLV350.Regular.kernel_projection_mem_vonNeumann` (proof elided · prova elidida)

> Kernel projections stay in the same von Neumann algebra. This uses the
> range-invariance criterion, without assuming a polynomial approximation.

```lean
theorem kernel_projection_mem_vonNeumann {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (M : VonNeumannAlgebra H) (A : H →L[ℂ] H) (hA : A ∈ M) :
    A.ker.starProjection ∈ M := …
```

### `TGLExt.V354NormalizedSplit` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354NormalizedSplit.lean)

**theorem** `TGLV350.Regular.scalarTrace_dual_calibration` (proof elided · prova elidida)

> The scalar calculation of VerbInhabitant.dual_calibration_exists, now
> applied to A1's positive trace. The legacy theorem already requires complete
> ThreeLocks, so applying it here would make the construction circular.

```lean
theorem scalarTrace_dual_calibration (P : SiteProfile) (X : PositiveCoreInput P)
    (hpos : 0 < scalarInverseLimitWeight P X)
    (hfin : scalarInverseLimitWeight P X < ⊤) :
    scalarInverseLimitWeight P
      (positiveDual P (Real.log (scalarInverseLimitWeight P X).toReal) X) = 1 := …
```

**theorem** `TGLV350.Regular.scalarTrace_normalized_split_exists` (proof elided · prova elidida)

> The total support is calibrated by the ACTUAL dual action; the two faces
> are transported together. Its trace is one, not its Hilbert dimension.

```lean
theorem scalarTrace_normalized_split_exists (P : SiteProfile) :
    ∃ q r : PositiveCoreInput P,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      scalarInverseLimitWeight P (q.add r) = 1 ∧
      scalarInverseLimitWeight P q = scalarInverseLimitWeight P r := …
```

### `TGLExt.V354PolarIntertwining` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354PolarIntertwining.lean)

**theorem** `TGLV354.TraceCompletion.boundedPolar_intertwines` (proof elided · prova elidida)

> Transport through the constructed polar uses density on the initial
> support, not an inverse of the possibly singular absolute value.

```lean
theorem boundedPolar_intertwines (A B r : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (hr : A*r=r*B) (hkr : r.ker ≤ B.ker) :
    A*boundedPolar r=boundedPolar r*B := …
```

**theorem** `TGLV354.TraceCompletion.boundedPolar_transports_shift_factors` (proof elided · prova elidida)

> The actual polar provides the two support equations needed to consume
> the positive trace. Equality of the full polar supports is not assumed.

```lean
theorem boundedPolar_transports_shift_factors (A B r s : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (n : ℕ) (hn : 0 < n) (hr : A*r=r*B)
    (hArs : A ^ n=r*s) (hBsr : B ^ n=s*r) :
    A=boundedPolar r*B*star (boundedPolar r) ∧
      (star (boundedPolar r)*boundedPolar r)*B=B := …
```

### `TGLExt.V354PositiveShiftCompatibility` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354PositiveShiftCompatibility.lean)

**theorem** `TGLV354.TraceCompletion.positiveShift_trace_compatible` (proof elided · prova elidida)

> Positive compatibility is discharged by the constructed polar in N and
> the existing A1 quadratic trace. No cyclic total trace is assumed.

```lean
theorem positiveShift_trace_compatible (P : SiteProfile) (p q : PositiveCoreInput P)
    (h : ShiftRelated (⟨p.val,p.property.1⟩ : (regularCoreAlgebra P).toStarSubalgebra)
      ⟨q.val,q.property.1⟩) :
    scalarInverseLimitWeight P p = scalarInverseLimitWeight P q := …
```

**theorem** `TGLV354.TraceCompletion.cyclicTraceCandidate_positive` (proof elided · prova elidida)

> The completion reads the exact A1 value on every positive operator.
> This includes infinite values; no finite-dimensional approximation is used.

```lean
theorem cyclicTraceCandidate_positive (P : SiteProfile) (p : PositiveCoreInput P) :
    cyclicTraceCandidate P ⟨p.val,p.property.1⟩ = scalarInverseLimitWeight P p := …
```

