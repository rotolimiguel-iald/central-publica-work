<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 59 of 138 · parte 59 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_058.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_060.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V351BaseFunctionalWeightLaws` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351BaseFunctionalWeightLaws.lean)

**theorem** `TGLV351.ennreal_tsum_iSup_directed` (proof elided · prova elidida)

> The net index is arbitrary, not silently replaced by a sequence.

```lean
theorem ennreal_tsum_iSup_directed {ι : Type*}
    [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (f : ι → ℕ → ℝ≥0∞) (hf : ∀ k, Monotone (fun i => f i k)) :
    (∑' k, ⨆ i, f i k) = ⨆ i, ∑' k, f i k := …
```

**theorem** `TGLV351.baseDualEvaluation_input_zero` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_input_zero :
    baseDualEvaluation P (PositiveCoreInput.zero P) ψ = 0 := …
```

**theorem** `TGLV351.baseDualEvaluation_input_add` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_input_add (A B : PositiveCoreInput P) :
    baseDualEvaluation P (A.add B) ψ =
      baseDualEvaluation P A ψ + baseDualEvaluation P B ψ := …
```

**theorem** `TGLV351.baseDualEvaluation_input_scale` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_input_scale (r : ℝ≥0) (A : PositiveCoreInput P) :
    baseDualEvaluation P (A.scale r) ψ = (r : ℝ≥0∞) * baseDualEvaluation P A ψ := …
```

**theorem** `TGLV351.baseDualEvaluation_input_mono` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_input_mono (A B : PositiveCoreInput P) (hAB : A ≤ B) :
    baseDualEvaluation P A ψ ≤ baseDualEvaluation P B ψ := …
```

**theorem** `TGLV351.baseDualEvaluation_input_normal` (proof elided · prova elidida)

> Supremum preservation in the core input for every represented functional.
> The internal supremum is the only limit hypothesis.

```lean
theorem baseDualEvaluation_input_normal {ι : Type*}
    [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    baseDualEvaluation P
        ⟨S.val, S.property, positive_internal_isLUB_nonneg P A S hpos hS⟩ ψ =
      ⨆ i, baseDualEvaluation P ⟨(A i).val, (A i).property, hpos i⟩ ψ := …
```

**theorem** `TGLV351.baseDualEvaluation_eq_dual_integral` (proof elided · prova elidida)

> This is the same dual action and Haar constant. Only the averaged value
> descends from a vector-series representation, including infinite outputs.

```lean
theorem baseDualEvaluation_eq_dual_integral (A : PositiveCoreInput P) :
    baseDualEvaluation P A ψ = ENNReal.ofReal dualHaarFactor *
      ∫⁻ s : ℝ, ∑' k, dualQuadraticIntegrand A.val (testVector (v k)) s := …
```

**theorem** `TGLV351.baseDualEvaluation_bounded_output` (proof elided · prova elidida)

> A bounded output is read as evaluation of that very base operator.

```lean
theorem baseDualEvaluation_bounded_output (A : PositiveCoreInput P)
    (D : (theFactorObject P).toStarSubalgebra) (hD : 0 ≤ D)
    (hbounded : ∀ w, dualQuadraticIntegral A.val w =
      ENNReal.ofReal (inner ℂ w (fibre D.val w)).re) :
    baseDualEvaluation P A ψ = ENNReal.ofReal (ψ D).re := …
```

**theorem** `TGLV351.baseDualEvaluation_bimodule` (proof elided · prova elidida)

> Bimodularity is inherited from the same fixed-base equivalence. The
> second functional is explicitly represented by the transported vectors.

```lean
theorem baseDualEvaluation_bimodule (A : PositiveCoreInput P)
    (B : (theFactorObject P).toStarSubalgebra)
    (χ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ)
    (hχ : ∀ D : (theFactorObject P).toStarSubalgebra,
      HasSum (fun k => inner ℂ (B.val (v k)) (D.val (B.val (v k)))) (χ D)) :
    baseDualEvaluation P (A.conjugate (fixedBaseEquiv P B)) ψ =
      baseDualEvaluation P A χ := …
```

**theorem** `TGLV351.baseDualEvaluation_family_faithful` (proof elided · prova elidida)

> The zero test concerns the whole family of evaluations, not faithfulness
> of each arbitrary positive functional. The vacuum alone already witnesses it.

```lean
theorem baseDualEvaluation_family_faithful (A : PositiveCoreInput P) :
    (∀ w : TowerHilbert P, baseDualEvaluation P A (baseVectorFunctional P w) = 0) ↔
      A = PositiveCoreInput.zero P := …
```

**theorem** `TGLV351.baseDualEvaluation_averageSquare` (proof elided · prova elidida)

> The same finite and infinite controls continue to be actual outputs.

```lean
theorem baseDualEvaluation_averageSquare :
    baseDualEvaluation P (positiveAverageSquare P) (baseVectorFunctional P (hOmega P)) = 1 := …
```

**theorem** `TGLV351.baseDualEvaluation_unit_infinite` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_unit_infinite (w : TowerHilbert P) (hw : w ≠ 0) :
    baseDualEvaluation P (positiveUnit P) (baseVectorFunctional P w) = ⊤ := …
```

### `TGLExt.V351BaseMoreauApproximants` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351BaseMoreauApproximants.lean)

**theorem** `TGLV351.dualResolvent_minimum_energy_value` (proof elided · prova elidida)

> The minimum energy is the bounded quadratic form of I-R.

```lean
theorem dualResolvent_minimum_energy_value
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (v : RegularHilbert H) :
    dualEnergy A v (R v) = ENNReal.ofReal (inner ℂ v ((1-R) v)).re := …
```

**theorem** `TGLV351.exists_base_moreau_approximant` (proof elided · prova elidida)

> A positive bounded operator in the original base represents each Moreau
> minimum of the actual dual form. The minimizing vector remains in the same
> regular Hilbert space. No bounded-output assumption is imposed on q_A.

```lean
theorem exists_base_moreau_approximant (P : SiteProfile) (A : PositiveCoreInput P)
    (c : ℝ) (hc : 0 < c) :
    ∃ D : TowerHilbert P →L[ℂ] TowerHilbert P,
      D ∈ theFactorObject P ∧ 0 ≤ D ∧ D ≤ (c : ℂ) • 1 ∧
      ∀ v : RegularHilbert (TowerHilbert P), ∃ w : RegularHilbert (TowerHilbert P),
        ENNReal.ofReal (inner ℂ v (fibre D v)).re =
          ENNReal.ofReal (c * ‖w-v‖^2) + dualQuadraticIntegral A.val w ∧
        ∀ z : RegularHilbert (TowerHilbert P),
          ENNReal.ofReal (inner ℂ v (fibre D v)).re ≤
            ENNReal.ofReal (c * ‖z-v‖^2) + dualQuadraticIntegral A.val z := …
```

**theorem** `TGLV351.exists_monotone_base_dual_approximation` (proof elided · prova elidida)

> The bounded operators lie in M, increase in its actual operator order,
> and recover the extended dual form on every regular vector, including infinity.

```lean
theorem exists_monotone_base_dual_approximation (P : SiteProfile) (A : PositiveCoreInput P) :
    ∃ D : ℕ → TowerHilbert P →L[ℂ] TowerHilbert P,
      (∀ n, D n ∈ theFactorObject P) ∧ (∀ n, 0 ≤ D n) ∧ Monotone D ∧
      ∀ v : RegularHilbert (TowerHilbert P),
        dualQuadraticIntegral A.val v =
          ⨆ n : ℕ, ENNReal.ofReal (inner ℂ v (fibre (D n) v)).re := …
```

### `TGLExt.V351BaseSeriesNormality` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351BaseSeriesNormality.lean)

**theorem** `TGLV351.positive_base_functional_real_mono` (proof elided · prova elidida)

```lean
theorem positive_base_functional_real_mono (P : SiteProfile)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ)
    (hψ : ∀ D, 0 ≤ D → 0 ≤ ψ D) :
    Monotone (fun D => ENNReal.ofReal (ψ D).re) := …
```

**theorem** `TGLV351.baseSeriesFunctional_positive` (proof elided · prova elidida)

> A represented functional is positive in the complex order, not only in
> the real part. HasSum forbids assigning zero to a divergent series.

```lean
theorem baseSeriesFunctional_positive (P : SiteProfile)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) (v : ℕ → TowerHilbert P)
    (hrep : ∀ D : (theFactorObject P).toStarSubalgebra,
      HasSum (fun k => inner ℂ (v k) (D.val (v k))) (ψ D)) :
    ∀ D, 0 ≤ D → 0 ≤ ψ D := …
```

**theorem** `TGLV351.baseVectorFunctional_normal` (proof elided · prova elidida)

> The normality of a vector evaluation follows from the existing strong
> limit theorem on the same base, for every nonempty directed index type.

```lean
theorem baseVectorFunctional_normal (P : SiteProfile) (v : TowerHilbert P)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (theFactorObject P).toStarSubalgebra)
    (S : (theFactorObject P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    ENNReal.ofReal (inner ℂ v (S.val v)).re =
      ⨆ i, ENNReal.ofReal (inner ℂ v ((A i).val v)).re := …
```

**theorem** `TGLV351.baseSeriesFunctional_normal` (proof elided · prova elidida)

> Normality in the base argument of the functional itself. This is distinct
> from normality of A -> m_A(psi) in the regular core. No converse coverage theorem
> or separability of the Hilbert space is assumed.

```lean
theorem baseSeriesFunctional_normal (P : SiteProfile)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) (v : ℕ → TowerHilbert P)
    (hrep : ∀ D : (theFactorObject P).toStarSubalgebra,
      HasSum (fun k => inner ℂ (v k) (D.val (v k))) (ψ D))
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (theFactorObject P).toStarSubalgebra)
    (S : (theFactorObject P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    ENNReal.ofReal (ψ S).re = ⨆ i, ENNReal.ofReal (ψ (A i)).re := …
```

### `TGLExt.V351CutoffAverageCommutation` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351CutoffAverageCommutation.lean)

**theorem** `TGLV350.Regular.hilbertPositiveSqrt_commutes` (proof elided · prova elidida)

```lean
private theorem hilbertPositiveSqrt_commutes {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A B : H →L[ℂ] H) (h : Commute A B) :
    Commute (hilbertPositiveSqrt A) B := …
```

**theorem** `TGLV350.Regular.regularSpectralResolvent_commutes_regular` (proof elided · prova elidida)

> The resolvent and regular group commute in their original realization.

```lean
theorem regularSpectralResolvent_commutes_regular (P : SiteProfile) (t : ℝ) :
    Commute (regularSpectralResolvent P) (regularUnitary P t) := …
```

**theorem** `TGLV350.Regular.regularInverseCutoffSqrt_commutes_regular` (proof elided · prova elidida)

> The SAME positive square root of the existing cut commutes with the group.

```lean
theorem regularInverseCutoffSqrt_commutes_regular (P : SiteProfile)
    (ε : ℝ) (hε : 0 < ε) (t : ℝ) :
    Commute (hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε))
      (regularUnitary P t) := …
```

**theorem** `TGLV350.Regular.regularInverseCutoffSqrt_commutes_average` (proof elided · prova elidida)

> Integration preserves this proved commutation for every averaging interval.

```lean
theorem regularInverseCutoffSqrt_commutes_average (P : SiteProfile)
    (ε : ℝ) (hε : 0 < ε) (δ : ℝ) :
    Commute (hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε))
      (regularAverage P δ) := …
```

### `TGLExt.V351ExtendedBaseDualWeight` · v357 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ExtendedBaseDualWeight.lean)

**def** `TGLV351.fixedFormOnBase`

> Restrict the actual fixed-algebra form along the existing isometric copy
> of the base Hilbert space. Affiliation is proved using the amplified commutant.
> This definition does not assert a representation-independent cone isomorphism.

```lean
def fixedFormOnBase (P : SiteProfile) (Q : AffiliatedPositiveForm (dualFixedCore P)) :
    AffiliatedPositiveForm (theFactorObject P) where …
```

**def** `TGLV351.baseDualWeight`

> The same dual integral now has a typed extended positive value in the
> original base representation, with no bounded-value hypothesis.

```lean
def baseDualWeight (P : SiteProfile) (A : PositiveCoreInput P) :
    AffiliatedPositiveForm (theFactorObject P) :=
  fixedFormOnBase P (dualFixedWeight P A)
```

**theorem** `TGLV351.baseDualWeight_value` (proof elided · prova elidida)

```lean
theorem baseDualWeight_value (P : SiteProfile) (A : PositiveCoreInput P)
    (v : TowerHilbert P) :
    (baseDualWeight P A).value v = dualQuadraticIntegral A.val (testVector v) := …
```

**theorem** `TGLV351.scalarDualWeight_eq_base_evaluation` (proof elided · prova elidida)

> The equality is in ENNReal, so infinite outputs are retained.

```lean
theorem scalarDualWeight_eq_base_evaluation (P : SiteProfile) (A : PositiveCoreInput P) :
    scalarDualWeight P A = (baseDualWeight P A).value (hOmega P) := …
```

**theorem** `TGLV351.baseDualWeight_zero` (proof elided · prova elidida)

```lean
theorem baseDualWeight_zero (P : SiteProfile) :
    baseDualWeight P (PositiveCoreInput.zero P) =
      AffiliatedPositiveForm.zeroForm (theFactorObject P) := …
```

**theorem** `TGLV351.baseDualWeight_add` (proof elided · prova elidida)

```lean
theorem baseDualWeight_add (P : SiteProfile) (A B : PositiveCoreInput P) :
    baseDualWeight P (A.add B) = (baseDualWeight P A).addForm (baseDualWeight P B) := …
```

**theorem** `TGLV351.baseDualWeight_scale` (proof elided · prova elidida)

```lean
theorem baseDualWeight_scale (P : SiteProfile) (r : ℝ≥0) (A : PositiveCoreInput P) :
    baseDualWeight P (A.scale r) = (baseDualWeight P A).scaleForm r := …
```

**theorem** `TGLV351.baseDualWeight_bimodule` (proof elided · prova elidida)

> The input is conjugated by the actual image under fixedBaseEquiv;
> the output is conjugated by the original base operator.

```lean
theorem baseDualWeight_bimodule (P : SiteProfile) (A : PositiveCoreInput P)
    (B : (theFactorObject P).toStarSubalgebra) :
    baseDualWeight P (A.conjugate (fixedBaseEquiv P B)) =
      (baseDualWeight P A).conjugate B.val B.property := …
```

**theorem** `TGLV351.baseDualWeight_mono` (proof elided · prova elidida)

```lean
theorem baseDualWeight_mono (P : SiteProfile) (A B : PositiveCoreInput P) (hAB : A ≤ B) :
    baseDualWeight P A ≤ baseDualWeight P B := …
```

**theorem** `TGLV351.baseDualWeight_faithful` (proof elided · prova elidida)

```lean
theorem baseDualWeight_faithful (P : SiteProfile) (A : PositiveCoreInput P) :
    baseDualWeight P A = AffiliatedPositiveForm.zeroForm (theFactorObject P) ↔
      A = PositiveCoreInput.zero P := …
```

**theorem** `TGLV351.baseDualWeight_preserves_internal_isLUB` (proof elided · prova elidida)

```lean
theorem baseDualWeight_preserves_internal_isLUB (P : SiteProfile)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    IsLUB (Set.range (fun i => baseDualWeight P ⟨(A i).val, (A i).property, hpos i⟩))
      (baseDualWeight P ⟨S.val, S.property, positive_internal_isLUB_nonneg P A S hpos hS⟩) := …
```

**theorem** `TGLV351.baseDualWeight_bounded_value` (proof elided · prova elidida)

```lean
theorem baseDualWeight_bounded_value (P : SiteProfile) (A : PositiveCoreInput P)
    (D : (theFactorObject P).toStarSubalgebra)
    (hrep : ∀ w, dualQuadraticIntegral A.val w =
      ENNReal.ofReal (inner ℂ w (fibre D.val w)).re) (v : TowerHilbert P) :
    (baseDualWeight P A).value v = ENNReal.ofReal (inner ℂ v (D.val v)).re := …
```

**theorem** `TGLV351.baseDualWeight_unit_infinite` (proof elided · prova elidida)

> An infinite output is an actual case of the base construction, not a
> finite-domain approximation silently converted with toReal.

```lean
theorem baseDualWeight_unit_infinite (P : SiteProfile) (v : TowerHilbert P) (hv : v ≠ 0) :
    (baseDualWeight P (positiveUnit P)).value v = ⊤ := …
```

**theorem** `TGLV351.baseDualWeight_averageSquare` (proof elided · prova elidida)

> The finite control remains the same normalized averaged square.

```lean
theorem baseDualWeight_averageSquare (P : SiteProfile) :
    (baseDualWeight P (positiveAverageSquare P)).value (hOmega P) = 1 := …
```

### `TGLExt.V351FourierTranslation` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351FourierTranslation.lean)

**theorem** `TGLV350.Regular.shift_schwartz_toLp` (proof elided · prova elidida)

> The existing L² translation agrees with translation of a Schwartz function.

```lean
theorem shift_schwartz_toLp (t : ℝ) (f : 𝓢(ℝ, H)) :
    shift t (f.toLp 2) = (f.compSubConstCLM ℂ t).toLp 2 := …
```

**theorem** `TGLV350.Regular.fourier_shift_schwartz` (proof elided · prova elidida)

> Fourier converts translation into the existing negative-sign character multiplier.

```lean
theorem fourier_shift_schwartz (t : ℝ) (f : 𝓢(ℝ, H)) :
    𝓕 (shift t (f.toLp 2)) =
      characterMultiplier (2 * Real.pi * t) (𝓕 (f.toLp 2)) := …
```

**theorem** `TGLV350.Regular.fourier_shift` (proof elided · prova elidida)

> Spectral translation law on all of the same Lebesgue L² space, by Schwartz density.

```lean
theorem fourier_shift (t : ℝ) (f : RegularHilbert H) :
    Lp.fourierTransformₗᵢ ℝ H (shift t f) =
      characterMultiplier (2 * Real.pi * t) (Lp.fourierTransformₗᵢ ℝ H f) := …
```

### `TGLExt.V351ImaginaryPowerScaling` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ImaginaryPowerScaling.lean)

**theorem** `TGLV350.Regular.scaledResolventDamping_denseRange` (proof elided · prova elidida)

```lean
theorem scaledResolventDamping_denseRange (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (hi : Function.Injective T)
    (hj : Function.Injective (1-T : H →L[ℂ] H)) (r : ℝ) (hr : 0<r) :
    DenseRange (resolventDampingOperator (scaledPositiveResolvent T r)) := …
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_scaled_intertwining` (proof elided · prova elidida)

> Scaling of the same imaginary powers, with no inverse assumed for the intertwiner.

```lean
theorem resolventImaginaryPower_scaled_intertwining (T R : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (hi : Function.Injective T)
    (hj : Function.Injective (1-T : H →L[ℂ] H)) (r : ℝ) (hr : 0<r)
    (hR : T*R=R*scaledPositiveResolvent T r) (t : ℝ) (x : H) :
    resolventImaginaryPower T hT h1 hi hj t (R x)=
      modularPhase t (Real.log r) • R (resolventImaginaryPower T hT h1 hi hj t x) := …
```

### `TGLExt.V351InverseCutoffCFC` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351InverseCutoffCFC.lean)

**def** `TGLV350.Regular.inverseCutoffFunction`

> Globally continuous extension of t/(1+(epsilon-1)t) from [0,1].
> The regulator is required positive in the consuming theorems.

```lean
def inverseCutoffFunction (ε : ℝ) (z : ℂ) : ℂ :=
  (z.re / max (min 1 ε) (1+(ε-1)*z.re) : ℝ)
```

**theorem** `TGLV350.Regular.inverseCutoffFunction_continuous` (proof elided · prova elidida)

```lean
theorem inverseCutoffFunction_continuous (ε : ℝ) (hε : 0 < ε) :
    Continuous (inverseCutoffFunction ε) := …
```

**theorem** `TGLV350.Regular.inverseCutoffFunction_sigmoid` (proof elided · prova elidida)

```lean
theorem inverseCutoffFunction_sigmoid (ε a : ℝ) (hε : 0 < ε) :
    inverseCutoffFunction ε (Real.sigmoid a) = ((ε+Real.exp (-a))⁻¹ : ℝ) := …
```

**theorem** `TGLV350.Regular.regularResolvent_cfc_coordinate` (proof elided · prova elidida)

```lean
private theorem regularResolvent_cfc_coordinate (P : SiteProfile)
    (f : ℂ → ℂ) (hf : Continuous f) (x : RegularHilbert (TowerHilbert P)) :
    (regularSpectralCoordinates P).symm (cfc f (regularSpectralResolvent P) x) =ᵐ[volume]
      fun ξ => f (Real.sigmoid (2*Real.pi*ξ)) • ((regularSpectralCoordinates P).symm x) ξ := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_cfc` (proof elided · prova elidida)

> Identify the existing inverse by its already proved graph equation.
> There is no new inverse, generator, or change of representation.

```lean
theorem regularInverseGeneratorCutoff_cfc (P : SiteProfile) (ε : ℝ) (hε : 0 < ε) :
    regularInverseGeneratorCutoff P ε =
      cfc (inverseCutoffFunction ε) (regularSpectralResolvent P) := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_right` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_right (P : SiteProfile) (ε : ℝ) (hε : 0 < ε) :
    (⟨regularInverseGeneratorCutoff P ε,regularInverseGeneratorCutoff_mem P ε⟩ :
      (regularCoreAlgebra P).toStarSubalgebra) ∈ scalarPolarRightAlgebra P := …
```

**theorem** `TGLV350.Regular.hilbertPositiveSqrt_complex_cfc` (proof elided · prova elidida)

> Consume the standard real/complex CFC bridges for the original positive
> square root; no independent root is introduced.

```lean
private theorem hilbertPositiveSqrt_complex_cfc
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (T : H →L[ℂ] H) (h0 : 0 ≤ T) :
    hilbertPositiveSqrt T = cfc (fun z : ℂ => (Real.sqrt z.re : ℂ)) T := …
```

**theorem** `TGLV350.Regular.scalarRightAction_sqrt` (proof elided · prova elidida)

```lean
theorem scalarRightAction_sqrt (P : SiteProfile)
    (b : (regularCoreAlgebra P).toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra P) (h0 : 0 ≤ b.val) :
    ∃ h : hilbertPositiveSqrt b.val ∈ regularCoreAlgebra P,
      (⟨hilbertPositiveSqrt b.val,h⟩ : (regularCoreAlgebra P).toStarSubalgebra) ∈
        scalarPolarRightAlgebra P := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_sqrt_right` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_sqrt_right (P : SiteProfile) (ε : ℝ) (hε : 0 < ε) :
    ∃ h : hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε) ∈ regularCoreAlgebra P,
      (⟨hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε),h⟩ :
        (regularCoreAlgebra P).toStarSubalgebra) ∈ scalarPolarRightAlgebra P := …
```

### `TGLExt.V351InverseGeneratorCutoff` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351InverseGeneratorCutoff.lean)

**def** `TGLV350.Regular.regularInverseGeneratorCutoff`

> B_epsilon=(h+epsilon)^{-1}, obtained from the existing resolvent by the
> dual action. The inverse equation is proved below for epsilon>0.

```lean
def regularInverseGeneratorCutoff (P : SiteProfile) (ε : ℝ) :
    RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P) :=
  (ε⁻¹ : ℂ) • dualAmbient (Real.log ε) (regularSpectralResolvent P)
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_mem` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_mem (P : SiteProfile) (ε : ℝ) :
    regularInverseGeneratorCutoff P ε ∈ regularCoreAlgebra P := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_nonneg` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_nonneg (P : SiteProfile) (ε : ℝ) (hε : 0 < ε) :
    0 ≤ regularInverseGeneratorCutoff P ε := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_le` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_le (P : SiteProfile) (ε : ℝ) (hε : 0 < ε) :
    regularInverseGeneratorCutoff P ε ≤
      (ε⁻¹ : ℂ) • (1 : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_one` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_one (P : SiteProfile) :
    regularInverseGeneratorCutoff P 1 = regularSpectralResolvent P := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_graph` (proof elided · prova elidida)

> The image belongs to the domain of the same h and solves (h+epsilon)y=x.

```lean
theorem regularInverseGeneratorCutoff_graph (P : SiteProfile) (ε : ℝ) (hε : 0 < ε)
    (x : RegularHilbert (TowerHilbert P)) :
    (regularInverseGeneratorCutoff P ε x,
      x-(ε : ℂ) • regularInverseGeneratorCutoff P ε x) ∈
        (regularPositiveGenerator P).graph := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_dual` (proof elided · prova elidida)

> The regulator transforms together with the cutoff. Its sign follows
> from the already proved dual action on the generator.

```lean
theorem regularInverseGeneratorCutoff_dual (P : SiteProfile) (ε : ℝ) (hε : 0 < ε)
    (s : ℝ) :
    dualAmbient s (regularInverseGeneratorCutoff P ε) =
      (Real.exp s : ℂ) • regularInverseGeneratorCutoff P (ε*Real.exp s) := …
```

**theorem** `TGLV350.Regular.regularInverseGeneratorCutoff_graph_iff` (proof elided · prova elidida)

> Both inverse directions on the actual graph; uniqueness uses positivity,
> without a spectral gap for h itself.

```lean
theorem regularInverseGeneratorCutoff_graph_iff (P : SiteProfile) (ε : ℝ) (hε : 0 < ε)
    (x y : RegularHilbert (TowerHilbert P)) :
    (x,y) ∈ (regularPositiveGenerator P).graph ↔
      regularInverseGeneratorCutoff P ε (y+(ε : ℂ) • x) = x := …
```

### `TGLExt.V351InverseLimitFaithful` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351InverseLimitFaithful.lean)

**theorem** `TGLV350.Regular.hilbertPositiveSqrt_conjugation_faithful` (proof elided · prova elidida)

```lean
private theorem hilbertPositiveSqrt_conjugation_faithful {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (R X : H →L[ℂ] H) (hR : 0 ≤ R) (hi : Function.Injective R)
    (hz : star (hilbertPositiveSqrt R) * X * hilbertPositiveSqrt R = 0) : X = 0 := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_one_faithful` (proof elided · prova elidida)

> The one existing resolvent cutoff is already faithful.

```lean
theorem scalarInverseCutoffWeight_one_faithful (P : SiteProfile) (X : PositiveCoreInput P) :
    scalarInverseCutoffWeight P 1 X = 0 ↔ X = PositiveCoreInput.zero P := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_faithful` (proof elided · prova elidida)

> A zero value of the supremum forces its n=0 cutoff to vanish.

```lean
theorem scalarInverseLimitWeight_faithful (P : SiteProfile) (X : PositiveCoreInput P) :
    scalarInverseLimitWeight P X = 0 ↔ X = PositiveCoreInput.zero P := …
```

### `TGLExt.V351InverseLimitFiniteMinorants` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351InverseLimitFiniteMinorants.lean)

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_finite_contractions` (proof elided · prova elidida)

> Actual finite-square contractions in the same core, converging strongly
> to I. This does not assume traciality or create another approximate unit.

```lean
theorem scalarInverseLimitWeight_finite_contractions (P : SiteProfile) :
    ∃ E : ℕ → (regularCoreAlgebra P).toStarSubalgebra,
      (∀ n, ‖(E n).val‖ ≤ 1) ∧
      (∀ n, scalarInverseLimitWeight P (positiveSquare P (E n)) < ⊤) ∧
      (∀ v, Tendsto (fun n => (E n).val v) atTop (𝓝 v)) := …
```

**theorem** `TGLV350.Regular.hilbert_square_norm_bound` (proof elided · prova elidida)

```lean
private theorem hilbert_square_norm_bound {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a : H →L[ℂ] H) : star a*a ≤ (‖a‖^2 : ℝ) • (1 : H →L[ℂ] H) := …
```

**theorem** `TGLV350.Regular.hilbert_compressed_square_bound` (proof elided · prova elidida)

```lean
private theorem hilbert_compressed_square_bound {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a e : H →L[ℂ] H) :
    (e*a)*star (e*a) ≤ (‖a‖^2 : ℝ) • (e*star e) := …
```

**theorem** `TGLV350.Regular.hilbert_smul_one_le_one` (proof elided · prova elidida)

```lean
private theorem hilbert_smul_one_le_one {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (r : ℝ) (hr : r ≤ 1) : r • (1 : H →L[ℂ] H) ≤ 1 := …
```

**theorem** `TGLV350.Regular.hilbert_core_square_source` (proof elided · prova elidida)

```lean
private theorem hilbert_core_square_source {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (M : VonNeumannAlgebra H) (X : M.toStarSubalgebra) (hX : 0 ≤ X.val) :
    ∃ a : M.toStarSubalgebra, star a.val*a.val = X.val := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_finite_minorants` (proof elided · prova elidida)

> The exact finite-positive-minorants field of the trace contract follows
> from the STILL EXPLICIT traciality premise and the already constructed finite
> contractions. It is not asserted for the original nontracial dual weight.

```lean
theorem scalarInverseLimitWeight_finite_minorants (P : SiteProfile)
    (htr : ∀ a : (regularCoreAlgebra P).toStarSubalgebra,
      scalarInverseLimitWeight P (positiveSquare P a) =
        scalarInverseLimitWeight P (positiveSquare P (star a)))
    (X : PositiveCoreInput P) :
    scalarInverseLimitWeight P X =
      ⨆ (Y : PositiveCoreInput P) (_ : Y ≤ X)
        (_ : scalarInverseLimitWeight P Y < ⊤), scalarInverseLimitWeight P Y := …
```

### `TGLExt.V351InverseLimitScaling` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351InverseLimitScaling.lean)

**theorem** `TGLV350.Regular.hilbertPositiveSqrt_transport` (proof elided · prova elidida)

```lean
private theorem hilbertPositiveSqrt_transport {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (f : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (A B : H →L[ℂ] H) (r : ℝ) (hA : 0 ≤ A) (hB : 0 ≤ B)
    (hr : 0 ≤ r) (hf : f A = (r : ℂ) • B) :
    f (hilbertPositiveSqrt A) = (Real.sqrt r : ℂ) • hilbertPositiveSqrt B := …
```

**theorem** `TGLV350.Regular.regularInverseCutoffSqrt_dual` (proof elided · prova elidida)

> The existing positive square root follows the actual dual action on Bε.

```lean
theorem regularInverseCutoffSqrt_dual (P : SiteProfile) (ε : ℝ) (hε : 0 < ε) (s : ℝ) :
    dualAmbient s (hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε)) =
      (Real.sqrt (Real.exp s) : ℂ) •
        hilbertPositiveSqrt (regularInverseGeneratorCutoff P (ε * Real.exp s)) := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_dual` (proof elided · prova elidida)

> Transport the whole sandwich by theta_(-s). The regulator moves with it;
> the original dual weight is invariant, and the resulting scalar has sign -s.

```lean
theorem scalarInverseCutoffWeight_dual (P : SiteProfile) (ε : ℝ) (hε : 0 < ε)
    (s : ℝ) (X : PositiveCoreInput P) :
    scalarInverseCutoffWeight P ε (TGLV351.positiveDual P s X) =
      ENNReal.ofReal (Real.exp (-s)) *
        scalarInverseCutoffWeight P (ε * Real.exp (-s)) X := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_scaled_sequence` (proof elided · prova elidida)

> Any positive rescaling of the regulators gives the same supremum.
> Both comparisons use cofinality and the proved antitonicity, not a bijection.

```lean
theorem scalarInverseLimitWeight_scaled_sequence (P : SiteProfile) (r : ℝ) (hr : 0 < r)
    (X : PositiveCoreInput P) :
    (⨆ n : ℕ, scalarInverseCutoffWeight P (r / ((n : ℝ)+1)) X) =
      scalarInverseLimitWeight P X := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_dual` (proof elided · prova elidida)

> Exact dual scaling of the constructed limit on the original positive core.
> This field does not supply semifiniteness or the tracial law.

```lean
theorem scalarInverseLimitWeight_dual (P : SiteProfile) (s : ℝ) (X : PositiveCoreInput P) :
    scalarInverseLimitWeight P (TGLV351.positiveDual P s X) =
      ENNReal.ofReal (Real.exp (-s)) * scalarInverseLimitWeight P X := …
```

### `TGLExt.V351InverseLimitSemifiniteness` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351InverseLimitSemifiniteness.lean)

**theorem** `TGLV350.Regular.hilbert_sqrt_mul_star` (proof elided · prova elidida)

```lean
private theorem hilbert_sqrt_mul_star {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (B : H →L[ℂ] H) (hB : 0 ≤ B) :
    hilbertPositiveSqrt B * star (hilbertPositiveSqrt B) = B := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_domainCut_bound` (proof elided · prova elidida)

> A finite-domain estimate uniform in the regulator defining the limit.
> The original square-finite domain is used; a is never commuted with a cutoff.

```lean
theorem scalarInverseLimitWeight_domainCut_bound (P : SiteProfile) (δ : ℝ) (hδ : 0 < δ)
    (a : scalarWeightLeftIdeal P) :
    scalarInverseLimitWeight P (TGLV351.positiveSquare P (a.val * regularDomainCut P δ)) ≤
      ENNReal.ofReal (δ⁻¹) * dualQuadraticIntegral (star a.val.val*a.val.val) (regularVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_domainCut_finite` (proof elided · prova elidida)

```lean
theorem scalarInverseLimitWeight_domainCut_finite (P : SiteProfile) (δ : ℝ) (hδ : 0 < δ)
    (a : scalarWeightLeftIdeal P) :
    scalarInverseLimitWeight P (TGLV351.positiveSquare P (a.val * regularDomainCut P δ)) < ⊤ := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_square_finite_wot_closure` (proof elided · prova elidida)

> Usual semifiniteness: square-finite operators are WOT dense in the SAME
> core. This is not yet the finite-positive-minorant field of the trace contract.

```lean
theorem scalarInverseLimitWeight_square_finite_wot_closure (P : SiteProfile) :
    closure {A : RegularHilbert (TowerHilbert P) →WOT[ℂ] RegularHilbert (TowerHilbert P) |
      ∃ h : A.toCLM ∈ regularCoreAlgebra P,
        scalarInverseLimitWeight P (TGLV351.positiveSquare P ⟨A.toCLM,h⟩) < ⊤} =
    {A : RegularHilbert (TowerHilbert P) →WOT[ℂ] RegularHilbert (TowerHilbert P) |
      A.toCLM ∈ regularCoreAlgebra P} := …
```

### `TGLExt.V351InverseLimitTracialExtension` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351InverseLimitTracialExtension.lean)

**theorem** `TGLV350.Regular.dualSquare_le_of_strong` (proof elided · prova elidida)

```lean
private theorem dualSquare_le_of_strong {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : ℕ → RegularHilbert H →L[ℂ] RegularHilbert H)
    (S : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H)
    (hlim : ∀ w, Tendsto (fun n => A n w) atTop (𝓝 (S w)))
    (C : ℝ≥0∞) (hb : ∀ n, dualQuadraticIntegral (star (A n)*A n) v ≤ C) :
    dualQuadraticIntegral (star S*S) v ≤ C := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_square_le_of_strong` (proof elided · prova elidida)

> Strong limits preserve upper bounds on quadratic values of the SAME
> candidate weight. No convergence of adjoints or finite bound is required.

```lean
theorem scalarInverseLimitWeight_square_le_of_strong (P : SiteProfile)
    (A : ℕ → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hlim : ∀ v, Tendsto (fun n => (A n).val v) atTop (𝓝 (S.val v)))
    (C : ℝ≥0∞) (hb : ∀ n, scalarInverseLimitWeight P (positiveSquare P (A n)) ≤ C) :
    scalarInverseLimitWeight P (positiveSquare P S) ≤ C := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_right_average_le` (proof elided · prova elidida)

> Right averaging decreases the candidate weight on squares, by the old
> dual-weight bound and the proved commutation of its cutoff roots.

```lean
theorem scalarInverseLimitWeight_right_average_le (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (δ : ℝ) :
    scalarInverseLimitWeight P (positiveSquare P
      (A * ⟨regularAverage P δ,regularAverage_mem P δ⟩)) ≤
      scalarInverseLimitWeight P (positiveSquare P A) := …
```

**theorem** `TGLV350.Regular.hilbert_contraction_left_square` (proof elided · prova elidida)

```lean
private theorem hilbert_contraction_left_square {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (c a : H →L[ℂ] H) (hc : ‖c‖ ≤ 1) :
    star (c*a)*(c*a) ≤ star a*a := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_sandwich_le` (proof elided · prova elidida)

> The old two-sided regularization decreases both quadratic values.
> This is a weight inequality; no sandwich order in the conjugator is claimed.

```lean
theorem scalarInverseLimitWeight_sandwich_le (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (δ : ℝ) :
    scalarInverseLimitWeight P (positiveSquare P (regularSandwich P A δ)) ≤
      scalarInverseLimitWeight P (positiveSquare P A) := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_tracial_iff_core` (proof elided · prova elidida)

> Exact remaining obligation: traciality on the existing algebraic star
> core is equivalent to traciality on all of N. This does not prove that premise.

```lean
theorem scalarInverseLimitWeight_tracial_iff_core (P : SiteProfile) :
    (∀ A : (regularCoreAlgebra P).toStarSubalgebra,
      scalarInverseLimitWeight P (positiveSquare P A) =
        scalarInverseLimitWeight P (positiveSquare P (star A))) ↔
    (∀ A : (regularCoreAlgebra P).toStarSubalgebra, A ∈ finiteDualStarCore P →
      scalarInverseLimitWeight P (positiveSquare P A) =
        scalarInverseLimitWeight P (positiveSquare P (star A))) := …
```

### `TGLExt.V351InverseLimitWeight` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351InverseLimitWeight.lean)

**def** `TGLV350.Regular.scalarInverseCutoffWeight`

> Evaluate the original dual weight after conjugation by the existing root.
> The regulator is mathematical; no new physical parameter is introduced.

```lean
def scalarInverseCutoffWeight (P : SiteProfile) (ε : ℝ) (X : PositiveCoreInput P) : ℝ≥0∞ :=
  dualQuadraticIntegral
    (star (hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε)) * X.val *
      hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε)) (regularVacuum P)
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_zero` (proof elided · prova elidida)

```lean
theorem scalarInverseCutoffWeight_zero (P : SiteProfile) (ε : ℝ) :
    scalarInverseCutoffWeight P ε (PositiveCoreInput.zero P) = 0 := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_add` (proof elided · prova elidida)

```lean
theorem scalarInverseCutoffWeight_add (P : SiteProfile) (ε : ℝ)
    (X Y : PositiveCoreInput P) :
    scalarInverseCutoffWeight P ε (X.add Y) =
      scalarInverseCutoffWeight P ε X + scalarInverseCutoffWeight P ε Y := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_scale` (proof elided · prova elidida)

```lean
theorem scalarInverseCutoffWeight_scale (P : SiteProfile) (ε : ℝ)
    (r : ℝ≥0) (X : PositiveCoreInput P) :
    scalarInverseCutoffWeight P ε (X.scale r) =
      (r : ℝ≥0∞) * scalarInverseCutoffWeight P ε X := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_mono` (proof elided · prova elidida)

```lean
theorem scalarInverseCutoffWeight_mono (P : SiteProfile) (ε : ℝ)
    (X Y : PositiveCoreInput P) (hXY : X ≤ Y) :
    scalarInverseCutoffWeight P ε X ≤ scalarInverseCutoffWeight P ε Y := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_normal` (proof elided · prova elidida)

> Normality is transported through actual strong limits. No invertibility
> of the bounded conjugator or finite integral value is assumed.

```lean
theorem scalarInverseCutoffWeight_normal (P : SiteProfile) (ε : ℝ)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    scalarInverseCutoffWeight P ε
      ⟨S.val,S.property,positive_internal_isLUB_nonneg P A S hpos hS⟩ =
      ⨆ i, scalarInverseCutoffWeight P ε ⟨(A i).val,(A i).property,hpos i⟩ := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_antitone` (proof elided · prova elidida)

```lean
theorem scalarInverseCutoffWeight_antitone (P : SiteProfile)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) (hεη : ε ≤ η) (X : PositiveCoreInput P) :
    scalarInverseCutoffWeight P η X ≤ scalarInverseCutoffWeight P ε X := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_sequence_mono` (proof elided · prova elidida)

```lean
theorem scalarInverseCutoffWeight_sequence_mono (P : SiteProfile) (X : PositiveCoreInput P) :
    Monotone (fun n : ℕ => scalarInverseCutoffWeight P (1/((n : ℝ)+1)) X) := …
```

**def** `TGLV350.Regular.scalarInverseLimitWeight`

> Candidate inverse-generator perturbation, as a monotone supremum of
> the actual cutoff weights. This definition alone does not assert a trace.

```lean
def scalarInverseLimitWeight (P : SiteProfile) (X : PositiveCoreInput P) : ℝ≥0∞ :=
  ⨆ n : ℕ, scalarInverseCutoffWeight P (1/((n : ℝ)+1)) X
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_zero` (proof elided · prova elidida)

```lean
theorem scalarInverseLimitWeight_zero (P : SiteProfile) :
    scalarInverseLimitWeight P (PositiveCoreInput.zero P) = 0 := …
```

**theorem** `TGLV350.Regular.scalarInverseCutoffWeight_le_limit` (proof elided · prova elidida)

```lean
theorem scalarInverseCutoffWeight_le_limit (P : SiteProfile) (n : ℕ) (X : PositiveCoreInput P) :
    scalarInverseCutoffWeight P (1/((n : ℝ)+1)) X ≤ scalarInverseLimitWeight P X := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_add` (proof elided · prova elidida)

```lean
theorem scalarInverseLimitWeight_add (P : SiteProfile) (X Y : PositiveCoreInput P) :
    scalarInverseLimitWeight P (X.add Y) = scalarInverseLimitWeight P X + scalarInverseLimitWeight P Y := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_scale` (proof elided · prova elidida)

```lean
theorem scalarInverseLimitWeight_scale (P : SiteProfile) (r : ℝ≥0) (X : PositiveCoreInput P) :
    scalarInverseLimitWeight P (X.scale r) = (r : ℝ≥0∞) * scalarInverseLimitWeight P X := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_mono` (proof elided · prova elidida)

```lean
theorem scalarInverseLimitWeight_mono (P : SiteProfile) (X Y : PositiveCoreInput P) (hXY : X ≤ Y) :
    scalarInverseLimitWeight P X ≤ scalarInverseLimitWeight P Y := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_normal` (proof elided · prova elidida)

```lean
theorem scalarInverseLimitWeight_normal (P : SiteProfile)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    scalarInverseLimitWeight P
      ⟨S.val,S.property,positive_internal_isLUB_nonneg P A S hpos hS⟩ =
      ⨆ i, scalarInverseLimitWeight P ⟨(A i).val,(A i).property,hpos i⟩ := …
```

### `TGLExt.V351ModularCutBalance` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ModularCutBalance.lean)

**theorem** `TGLV350.Regular.damped_phase_scalar_balance` (proof elided · prova elidida)

> Endpoint-safe scalar consumer of the previously proved frequency separation.
> This private calculation alone does not assert the original operator balance.

```lean
private theorem damped_phase_scalar_balance (r a b : ℝ)
    (hr : r ∈ Set.Icc 0 1) (ha : a ∈ Set.Icc 0 1) (hb : b ∈ Set.Icc 0 1)
    (hphase : ∀ t : ℝ,
      resolventPhaseFunction t r * (resolventDamping a : ℂ) * (resolventDamping b : ℂ) =
      (resolventDamping r : ℂ) * resolventPhaseFunction t a * resolventPhaseFunction (-t) b) :
    (resolventDamping r * resolventDamping a * resolventDamping b) *
      ((1-r)*a*(1-b)-r*(1-a)*b) = 0 := …
```

**theorem** `TGLV350.Regular.damped_phase_commutative_balance` (proof elided · prova elidida)

```lean
private theorem damped_phase_commutative_balance {C : Type*} [CommCStarAlgebra C]
    [ContinuousFunctionalCalculus ℂ C IsStarNormal]
    [PartialOrder C] [StarOrderedRing C] (T A B : C)
    (hT : T ∈ Set.Icc 0 1) (hA : A ∈ Set.Icc 0 1) (hB : B ∈ Set.Icc 0 1)
    (hphase : ∀ t : ℝ,
      cfc (fun z : ℂ => resolventPhaseFunction t z.re) T * (A*(1-A)) * (B*(1-B)) =
      (T*(1-T)) * cfc (fun z : ℂ => resolventPhaseFunction t z.re) A *
        cfc (fun z : ℂ => resolventPhaseFunction (-t) z.re) B) :
    ((T*(1-T))*(A*(1-A))*(B*(1-B))) * ((1-T)*A*(1-B)-T*(1-A)*B) = 0 := …
```

**theorem** `TGLV350.Regular.damped_phase_operator_balance` (proof elided · prova elidida)

```lean
private theorem damped_phase_operator_balance {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (T A B : H →L[ℂ] H)
    (hT : T ∈ Set.Icc 0 1) (hA : A ∈ Set.Icc 0 1) (hB : B ∈ Set.Icc 0 1)
    (hTA : Commute T A) (hTB : Commute T B) (hAB : Commute A B)
    (hiT : Function.Injective T) (hjT : Function.Injective (1-T : H →L[ℂ] H))
    (hiA : Function.Injective A) (hjA : Function.Injective (1-A : H →L[ℂ] H))
    (hiB : Function.Injective B) (hjB : Function.Injective (1-B : H →L[ℂ] H))
    (hphase : ∀ t : ℝ,
      resolventPhaseOperator T t * resolventDampingOperator A * resolventDampingOperator B =
      resolventDampingOperator T * resolventPhaseOperator A t * resolventPhaseOperator B (-t)) :
    (1-T)*A*(1-B) = T*(1-A)*B := …
```

**theorem** `TGLV350.Regular.scalar_representation_vector_injective` (proof elided · prova elidida)

```lean
private theorem scalar_representation_vector_injective (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra) (ha : Function.Injective a.val) :
    Function.Injective (scalarGNSRepresentation P a) := …
```

**theorem** `TGLV350.Regular.closed_representation_cfc` (proof elided · prova elidida)

```lean
private theorem closed_representation_cfc {H K : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] [NormedAddCommGroup K]
    [InnerProductSpace ℂ K] [CompleteSpace K]
    (N : StarSubalgebra ℂ (H →L[ℂ] H)) [IsClosed (N : Set (H →L[ℂ] H))]
    (π : N →⋆ₐ[ℂ] (K →L[ℂ] K)) (a : N) (ha : IsSelfAdjoint a.val)
    (f : ℂ → ℂ) (hf : Continuous f) :
    ∃ hm : cfc f a.val ∈ N, π ⟨cfc f a.val,hm⟩ = cfc f (π a) ∧
      ∀ T : K →L[ℂ] K, Commute T (π a) → Commute T (π ⟨cfc f a.val,hm⟩) := …
```

**theorem** `TGLV350.Regular.scalar_resolvent_commutes_represented_regular` (proof elided · prova elidida)

```lean
private theorem scalar_resolvent_commutes_represented_regular (P : SiteProfile) :
    Commute (scalarTomitaResolvent P)
      (scalarGNSRepresentation P ⟨regularSpectralResolvent P,regularSpectralResolvent_mem P⟩) := …
```

**theorem** `TGLV350.Regular.scalar_represented_regular_damped_phase` (proof elided · prova elidida)

```lean
private theorem scalar_represented_regular_damped_phase (P : SiteProfile) (t : ℝ) :
    scalarGNSRepresentation P (regularRightCoreElement P t) *
        resolventDampingOperator
          (scalarGNSRepresentation P ⟨regularSpectralResolvent P,regularSpectralResolvent_mem P⟩) =
      resolventPhaseOperator
        (scalarGNSRepresentation P ⟨regularSpectralResolvent P,regularSpectralResolvent_mem P⟩) t := …
```

**theorem** `TGLV350.Regular.scalar_original_resolvent_balance` (proof elided · prova elidida)

```lean
private theorem scalar_original_resolvent_balance (P : SiteProfile) :
    let T := …
```

**theorem** `TGLV350.Regular.cut_balance_after_multiplication` (proof elided · prova elidida)

```lean
private theorem cut_balance_after_multiplication {R : Type*} [Ring R]
    (T A B C D p q : R)
    (hbase : (1-T)*A*(1-B) = T*(1-A)*B)
    (hTA : Commute T A) (hTB : Commute T B)
    (hBC : Commute B C) (hBp : Commute B p)
    (hAp : A*p = (1-A)*C) (hBq : B*q = (1-B)*D) :
    (A*B)*((1-T)*C*q) = (A*B)*(T*p*D) := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_double_cut_balance` (proof elided · prova elidida)

> Balance of the existing two regular cuts against the original Tomita
> resolvent, with the commutations needed by the quadratic-form consumer.
> All commutation and injectivity premises are discharged here.

```lean
theorem scalarTomitaResolvent_double_cut_balance (P : SiteProfile)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) :
    let π := …
```

### `TGLExt.V351ModularFixedVectors` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ModularFixedVectors.lean)

**theorem** `TGLV350.Regular.phase_at_half` (proof elided · prova elidida)

> Read the existing damped functional calculus on a half-eigenvector.
> The rank-one map is only an intertwiner, not a replacement representation.

```lean
private theorem phase_at_half {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (x : H)
    (hx : T x = (1/2 : ℂ) • x) (t : ℝ) :
    resolventPhaseOperator T t x = (1/4 : ℂ) • x := …
```

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_fixed_of_fixed_pair` (proof elided · prova elidida)

> Actual simultaneous fixed vectors of S and F are fixed by the already
> constructed imaginary powers of their composition, with both domains checked.

```lean
theorem scalarTomitaImaginaryPower_fixed_of_fixed_pair (P : SiteProfile)
    (x : ScalarGNSHilbert P)
    (hS : x ∈ scalarClosedTomitaDomain P)
    (hF : x ∈ scalarTomitaAdjointDomain P)
    (hxS : scalarClosedTomita P ⟨x,hS⟩ = x)
    (hxF : scalarTomitaAdjoint P ⟨x,hF⟩ = x) (t : ℝ) :
    scalarTomitaImaginaryPower P t x = x := …
```

**theorem** `TGLV350.Regular.regularAverage_square_modular_fixed` (proof elided · prova elidida)

> The existing squares of one-sided averages give fixed vectors for the
> same modular group. This does not assert cyclicity of any single vector.

```lean
theorem regularAverage_square_modular_fixed (P : SiteProfile) (δ : ℝ) (hδ : 0 < δ) :
    ∃ A : scalarWeightStarCore P,
      A.val.val = star (regularAverage P δ)*regularAverage P δ ∧
      ∀ t : ℝ, scalarTomitaImaginaryPower P t (scalarWeightStarEmbedding P A) =
        scalarWeightStarEmbedding P A := …
```

### `TGLExt.V351ModularImplementation` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351ModularImplementation.lean)

**theorem** `TGLV350.Regular.scalarTomitaImaginaryPower_eq_regular_implementation` (proof elided · prova elidida)

> Equality of the actual implementers, proved using a total family of
> existing average-square vectors. Covariance alone is not used as uniqueness.

```lean
theorem scalarTomitaImaginaryPower_eq_regular_implementation (P : SiteProfile)
    (t : ℝ) (x : ScalarGNSHilbert P) :
    scalarTomitaImaginaryPower P t x =
      scalarGNSRepresentation P (regularRightCoreElement P t) (regularRightGNS P (-t) x) := …
```

### `TGLExt.V351PerturbedWeightNorm` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351PerturbedWeightNorm.lean)

**theorem** `TGLV350.Regular.scalarWeight_right_perturbed_norm` (proof elided · prova elidida)

> Evaluate the existing dual weight on a right perturbation of a square in its
> existing GNS domain, using the same polar antiunitary.

```lean
theorem scalarWeight_right_perturbed_norm (P : SiteProfile)
    (b : (regularCoreAlgebra P).toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra P) (A : scalarWeightLeftIdeal P) :
    dualQuadraticIntegral (star b.val * (star A.val.val * A.val.val) * b.val)
      (regularVacuum P) =
    ENNReal.ofReal (‖scalarGNSRepresentation P (star b)
      ((scalarTomitaPolarFactor P).symm (scalarWeightGNSEmbedding P A))‖^2) := …
```

**theorem** `TGLV350.Regular.scalarWeight_inverseCutoff_perturbed_norm` (proof elided · prova elidida)

> The original inverse-generator cut and its original positive square root
> instantiate the norm identity without a residual right-action hypothesis.

```lean
theorem scalarWeight_inverseCutoff_perturbed_norm (P : SiteProfile)
    (ε : ℝ) (hε : 0 < ε) (A : scalarWeightLeftIdeal P) :
    ∃ hb : hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε) ∈ regularCoreAlgebra P,
      dualQuadraticIntegral
        (star (hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε)) *
          (star A.val.val * A.val.val) *
          hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε)) (regularVacuum P) =
      ENNReal.ofReal (‖scalarGNSRepresentation P
        (star (⟨hilbertPositiveSqrt (regularInverseGeneratorCutoff P ε),hb⟩ :
          (regularCoreAlgebra P).toStarSubalgebra))
        ((scalarTomitaPolarFactor P).symm (scalarWeightGNSEmbedding P A))‖^2) := …
```

### `TGLExt.V351PerturbedWeightOrder` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351PerturbedWeightOrder.lean)

**theorem** `TGLV350.Regular.star_apply_norm_sq_mono` (proof elided · prova elidida)

```lean
private theorem star_apply_norm_sq_mono {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (B C : H →L[ℂ] H) (hbc : B*star B ≤ C*star C) (v : H) :
    ‖star B v‖^2 ≤ ‖star C v‖^2 := …
```

**theorem** `TGLV350.Regular.scalarWeight_right_perturbed_mono` (proof elided · prova elidida)

> Order of right perturbations on the original square-finite domain. The
> hypothesis compares b b* and c c*, not b* b and c* c.

```lean
theorem scalarWeight_right_perturbed_mono (P : SiteProfile)
    (b c : (regularCoreAlgebra P).toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra P) (hc : c ∈ scalarPolarRightAlgebra P)
    (hbc : b * star b ≤ c * star c) (A : scalarWeightLeftIdeal P) :
    dualQuadraticIntegral (star b.val * (star A.val.val*A.val.val) * b.val)
      (regularVacuum P) ≤
    dualQuadraticIntegral (star c.val * (star A.val.val*A.val.val) * c.val)
      (regularVacuum P) := …
```

### `TGLExt.V351QuadraticTrace` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351QuadraticTrace.lean)

**theorem** `TGLV350.Regular.root_quadratic_commutation` (proof elided · prova elidida)

```lean
private theorem root_quadratic_commutation {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (R A : H →L[ℂ] H) (hR : 0 ≤ R) (hc : Commute R A) (u : H) :
    inner ℂ (CFC.sqrt R u) (A (CFC.sqrt R u)) = inner ℂ u ((R*A) u) := …
```

**theorem** `TGLV350.Regular.bounded_root_form_balance` (proof elided · prova elidida)

```lean
private theorem bounded_root_form_balance {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (T U V : H →L[ℂ] H) (hT : 0 ≤ T) (h1 : T ≤ 1)
    (hi : Function.Injective T)
    (hU : Commute T U) (hV : Commute T V)
    (hb : (1-T)*U = T*V) (x : (resolventSquareRoot T hT hi).domain) :
    inner ℂ (resolventSquareRoot T hT hi x) (U (resolventSquareRoot T hT hi x)) =
      inner ℂ (x : H) (V x) := …
```

**theorem** `TGLV350.Regular.double_cut_form_supremum` (proof elided · prova elidida)

> Remove one bounded contraction at a time. The suprema remain in ENNReal;
> neither side is assumed finite and no unbounded product is formed.

```lean
private theorem double_cut_form_supremum {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (C D p q : ℕ → H →L[ℂ] H) (x y : H)
    (hC : ∀ n, 0 ≤ C n) (hD : ∀ n, 0 ≤ D n)
    (hp : ∀ n, 0 ≤ p n ∧ p n ≤ 1) (hq : ∀ n, 0 ≤ q n ∧ q n ≤ 1)
    (hCq : ∀ n m, Commute (C n) (q m))
    (hpD : ∀ n m, Commute (p n) (D m))
    (htp : ∀ v, Tendsto (fun n => p n v) atTop (𝓝 v))
    (htq : ∀ v, Tendsto (fun n => q n v) atTop (𝓝 v))
    (hbalance : ∀ n m, (inner ℂ y ((C n * q m) y)).re =
      (inner ℂ x ((p n * D m) x)).re) :
    (⨆ n, ENNReal.ofReal (inner ℂ y (C n y)).re) =
      ⨆ m, ENNReal.ofReal (inner ℂ x (D m x)).re := …
```

**theorem** `TGLV350.Regular.scalar_root_cut_supremum` (proof elided · prova elidida)

```lean
private theorem scalar_root_cut_supremum (P : SiteProfile)
    (x : (scalarTomitaPositiveRoot P).domain) :
    (⨆ n : ℕ, ENNReal.ofReal (inner ℂ (scalarTomitaPositiveRoot P x)
      (scalarGNSRepresentation P
        ⟨regularInverseGeneratorCutoff P (1/((n : ℝ)+1)),
          regularInverseGeneratorCutoff_mem P (1/((n : ℝ)+1))⟩
        (scalarTomitaPositiveRoot P x))).re) =
    ⨆ n : ℕ, ENNReal.ofReal (inner ℂ (x : ScalarGNSHilbert P)
      (antiunitaryConjugate (scalarTomitaPolarFactor P)
        (scalarGNSRepresentation P
          ⟨regularInverseGeneratorCutoff P (1/((n : ℝ)+1)),
            regularInverseGeneratorCutoff_mem P (1/((n : ℝ)+1))⟩) x)).re := …
```

**theorem** `TGLV350.Regular.represented_positive_root_norm` (proof elided · prova elidida)

```lean
private theorem represented_positive_root_norm {H K : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [NormedAddCommGroup K] [InnerProductSpace ℂ K] [CompleteSpace K]
    (N : StarSubalgebra ℂ (H →L[ℂ] H))
    (π : N →⋆ₐ[ℂ] (K →L[ℂ] K)) (a : N) (ha : 0 ≤ a.val)
    (hm : hilbertPositiveSqrt a.val ∈ N) (v : K) :
    ‖π (star (⟨hilbertPositiveSqrt a.val,hm⟩ : N)) v‖^2 =
      (inner ℂ v (π a v)).re := …
```

**theorem** `TGLV350.Regular.scalar_inverse_cutoff_weight_form` (proof elided · prova elidida)

```lean
private theorem scalar_inverse_cutoff_weight_form (P : SiteProfile)
    (ε : ℝ) (hε : 0 < ε) (A : scalarWeightLeftIdeal P) :
    scalarInverseCutoffWeight P ε (positiveSquare P A.val) =
      ENNReal.ofReal (inner ℂ
        ((scalarTomitaPolarFactor P).symm (scalarWeightGNSEmbedding P A))
        (scalarGNSRepresentation P
          ⟨regularInverseGeneratorCutoff P ε,regularInverseGeneratorCutoff_mem P ε⟩
          ((scalarTomitaPolarFactor P).symm (scalarWeightGNSEmbedding P A)))).re := …
```

**theorem** `TGLV350.Regular.scalarInverseLimitWeight_tracial` (proof elided · prova elidida)

> Traciality of the original inverse-cutoff supremum on the same regular core.
> The finite star-core equality is paid by the original Tomita graph and bounded
> cut balance; the previously proved extension supplies every bounded element.

```lean
theorem scalarInverseLimitWeight_tracial (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    scalarInverseLimitWeight P (positiveSquare P A) =
      scalarInverseLimitWeight P (positiveSquare P (star A)) := …
```

### `TGLExt.V351RegularCoreTraceConstruction` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularCoreTraceConstruction.lean)

**def** `TGLV350.Regular.scalarInverseLimitTraceData`

> The already constructed weight, with the complete contract on its original
> regular core. Every field reuses a proved supplier; no normalization is changed.

```lean
def scalarInverseLimitTraceData (P : SiteProfile) : RegularCoreTraceData.{u} P where
  value := scalarInverseLimitWeight P
  zero := scalarInverseLimitWeight_zero P
  additive := scalarInverseLimitWeight_add P
  homogeneous := scalarInverseLimitWeight_scale P
  monotone := scalarInverseLimitWeight_mono P
  faithful := scalarInverseLimitWeight_faithful P
  normal := scalarInverseLimitWeight_normal P
  semifinite := scalarInverseLimitWeight_finite_minorants P (scalarInverseLimitWeight_tracial P)
  tracial := scalarInverseLimitWeight_tracial P
  dual_scaling := scalarInverseLimitWeight_dual P
```

### `TGLExt.V351RegularCoreTraceContract` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularCoreTraceContract.lean)

**def** `TGLV351.positiveDual`

> The existing positive cone, acted on by the existing regular dual action.

```lean
def positiveDual (P : SiteProfile) (s : ℝ) (A : PositiveCoreInput P) :
    PositiveCoreInput P :=
  ⟨(regularDualAction P s ⟨A.val, A.property.1⟩).val,
    (regularDualAction P s ⟨A.val, A.property.1⟩).property,
    dualAmbient_nonneg s A.val A.property.2⟩
```

**def** `TGLV351.positiveSquare`

```lean
def positiveSquare (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra) : PositiveCoreInput P :=
  ⟨star a.val * a.val, (regularCoreAlgebra P).mul_mem
    ((regularCoreAlgebra P).toStarSubalgebra.star_mem' a.property) a.property,
    star_mul_self_nonneg a.val⟩
```

**def** `TGLV351.positiveUnit`

```lean
def positiveUnit (P : SiteProfile) : PositiveCoreInput P :=
  ⟨1, (regularCoreAlgebra P).one_mem, zero_le_one⟩
```

**theorem** `TGLV351.positiveUnit_ne_zero` (proof elided · prova elidida)

```lean
theorem positiveUnit_ne_zero (P : SiteProfile) :
    positiveUnit P ≠ PositiveCoreInput.zero P := …
```

**structure** `TGLV351.RegularCoreTraceData`

> A strengthened target on the actual regular core. Semifiniteness is expressed
> by finite positive minorants, not by a name or an arbitrary dense subspace.
> This does not assert an inhabitant, a canonical normalization, or a legacy bridge.
> The remaining construction must select the perturbation of scalarDualWeight.

```lean
structure RegularCoreTraceData (P : SiteProfile) where
  value : PositiveCoreInput P → ℝ≥0∞
  zero : value (PositiveCoreInput.zero P) = 0
  additive : ∀ A B, value (A.add B) = value A + value B
  homogeneous : ∀ (r : ℝ≥0) A, value (A.scale r) = (r : ℝ≥0∞) * value A
  monotone : ∀ A B, A ≤ B → value A ≤ value B
  faithful : ∀ A, value A = 0 ↔ A = PositiveCoreInput.zero P
  normal : ∀ {ι : Type u} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (_hmono : Monotone A) (hS : IsLUB (Set.range A) S),
    value ⟨S.val, S.property, positive_internal_isLUB_nonneg P A S hpos hS⟩ =
      ⨆ i, value ⟨(A i).val, (A i).property, hpos i⟩
  semifinite : ∀ A, value A =
    ⨆ (B : PositiveCoreInput P) (_ : B ≤ A) (_ : value B < ⊤), value B
  tracial : ∀ a, value (positiveSquare P a) = value (positiveSquare P (star a))
  dual_scaling : ∀ s A, value (positiveDual P s A) =
    ENNReal.ofReal (Real.exp (-s)) * value A
```

**theorem** `TGLV351.RegularCoreTraceData.not_zero` (proof elided · prova elidida)

```lean
theorem RegularCoreTraceData.not_zero (P : SiteProfile)
    (T : RegularCoreTraceData.{u} P) : T.value ≠ fun _ => 0 := …
```

**theorem** `TGLV351.legacy_zero_trace_cannot_supply` (proof elided · prova elidida)

> Any proposed transport of the legacy zero trace still fails. No identification
> of the legacy algebra with the concrete core is presumed.

```lean
theorem legacy_zero_trace_cannot_supply (P : SiteProfile)
    (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness)
    (D : TGL.ModularRealization.WedgeModularData W)
    (f : PositiveCoreInput P → (TGLV350.ContractAudit.zeroTraceLegacyCore W D).Core) :
    ¬ ∃ T : RegularCoreTraceData.{u} P,
      T.value = (TGLV350.ContractAudit.zeroTraceLegacyCore W D).canonicalTrace ∘ f := …
```

**theorem** `TGLV351.scalarDualWeight_dual_invariant` (proof elided · prova elidida)

> Reuse the dual-weight theorem, applied on the same positive cone.

```lean
theorem scalarDualWeight_dual_invariant (P : SiteProfile) (s : ℝ)
    (A : PositiveCoreInput P) :
    scalarDualWeight P (positiveDual P s A) = scalarDualWeight P A := …
```

**def** `TGLV351.positiveAverageSquare`

```lean
def positiveAverageSquare (P : SiteProfile) : PositiveCoreInput P :=
  positiveSquare P ⟨regularAverage P 1, regularAverage_mem P 1⟩
```

**theorem** `TGLV351.scalarDualWeight_averageSquare` (proof elided · prova elidida)

> An exact finite witness, using the already proved Plancherel calculation.

```lean
theorem scalarDualWeight_averageSquare (P : SiteProfile) :
    scalarDualWeight P (positiveAverageSquare P) = 1 := …
```

**theorem** `TGLV351.scalarDualWeight_not_trace_provider` (proof elided · prova elidida)

> The current dual weight cannot be the trace required in A1. This is a wall
> against renaming an existing provider, not against existence of the canonical trace.

```lean
theorem scalarDualWeight_not_trace_provider (P : SiteProfile) :
    ¬ ∃ T : RegularCoreTraceData.{u} P, T.value = scalarDualWeight P := …
```

### `TGLExt.V351RegularDomainCut` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularDomainCut.lean)

**def** `TGLV350.Regular.regularDomainCut`

> A bounded domain cutoff made from the original inverse generator cutoff.

```lean
def regularDomainCut (P : SiteProfile) (δ : ℝ) : (regularCoreAlgebra P).toStarSubalgebra :=
  1 - (δ : ℂ) • ⟨regularInverseGeneratorCutoff P δ,regularInverseGeneratorCutoff_mem P δ⟩
```

**theorem** `TGLV350.Regular.hilbert_positive_smul` (proof elided · prova elidida)

```lean
private theorem hilbert_positive_smul {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : H →L[ℂ] H) (hA : 0 ≤ A) (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (r : ℂ) • A := …
```

**theorem** `TGLV350.Regular.hilbert_contract_norm` (proof elided · prova elidida)

```lean
private theorem hilbert_contract_norm {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : H →L[ℂ] H) (hA : 0 ≤ A) (h1 : A ≤ 1) : ‖A‖ ≤ 1 := …
```

**theorem** `TGLV350.Regular.hilbert_positive_product` (proof elided · prova elidida)

```lean
private theorem hilbert_positive_product {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A B : H →L[ℂ] H) (hA : 0 ≤ A) (hB : 0 ≤ B) (hc : Commute A B) :
    0 ≤ A*B := …
```

**theorem** `TGLV350.Regular.regularDomainCut_right` (proof elided · prova elidida)

```lean
theorem regularDomainCut_right (P : SiteProfile) (δ : ℝ) (hδ : 0 < δ) :
    regularDomainCut P δ ∈ scalarPolarRightAlgebra P := …
```

**theorem** `TGLV350.Regular.regularDomainCut_bounds` (proof elided · prova elidida)

```lean
theorem regularDomainCut_bounds (P : SiteProfile) (δ : ℝ) (hδ : 0 < δ) :
    0 ≤ (regularDomainCut P δ).val ∧ (regularDomainCut P δ).val ≤ 1 := …
```

**theorem** `TGLV350.Regular.regularDomainCut_commutes` (proof elided · prova elidida)

```lean
theorem regularDomainCut_commutes (P : SiteProfile) (ε δ : ℝ)
    (hε : 0 < ε) (hδ : 0 < δ) :
    Commute (regularInverseGeneratorCutoff P ε) (regularDomainCut P δ).val := …
```

**theorem** `TGLV350.Regular.regularDomainCut_inverse_product` (proof elided · prova elidida)

> Resolvent identity with no division by the difference of regulators.

```lean
theorem regularDomainCut_inverse_product (P : SiteProfile) (ε δ : ℝ)
    (hε : 0 < ε) (hδ : 0 < δ) :
    regularInverseGeneratorCutoff P ε * (regularDomainCut P δ).val =
      regularInverseGeneratorCutoff P δ - (ε : ℂ) •
        (regularInverseGeneratorCutoff P δ * regularInverseGeneratorCutoff P ε) := …
```

**theorem** `TGLV350.Regular.hilbert_commuting_contract_product` (proof elided · prova elidida)

```lean
private theorem hilbert_commuting_contract_product {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (B q : H →L[ℂ] H) (hB : 0 ≤ B) (hq : 0 ≤ q) (h1 : q ≤ 1) (hc : Commute B q) :
    B*q*q ≤ B*q := …
```

**theorem** `TGLV350.Regular.regularDomainCut_product_bound` (proof elided · prova elidida)

> Uniform in epsilon, with a bound depending only on the domain cutoff.

```lean
theorem regularDomainCut_product_bound (P : SiteProfile) (ε δ : ℝ)
    (hε : 0 < ε) (hδ : 0 < δ) :
    regularInverseGeneratorCutoff P ε * (regularDomainCut P δ).val *
      (regularDomainCut P δ).val ≤ (δ⁻¹ : ℂ) • 1 := …
```

**theorem** `TGLV350.Regular.regularDomainCut_tendsto_identity` (proof elided · prova elidida)

> Strong convergence on the SAME Hilbert space. No operator-norm convergence
> or spectral gap is assumed.

```lean
theorem regularDomainCut_tendsto_identity (P : SiteProfile)
    (v : RegularHilbert (TowerHilbert P)) :
    Tendsto (fun n : ℕ => (regularDomainCut P (1/((n : ℝ)+1))).val v) atTop (𝓝 v) := …
```

### `TGLExt.V351RegularFlowAbsorption` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularFlowAbsorption.lean)

**def** `TGLV350.Regular.regularFlowField`

> A bounded operator field from the existing tower flow. The real argument
> a indexes field composition; the absorption unitary below uses a=1.

```lean
def regularFlowField (P : SiteProfile) (a : ℝ) :
    StrongIntegral.Family (H := TowerHilbert P) where
  op x := modularFlowCLM P (a*x)
  continuous_apply v := (modularFlow_strongly_continuous v).comp (continuous_const.mul continuous_id)
  bound := 1
  bound_nonneg := zero_le_one
  norm_bound x := by
    apply ContinuousLinearMap.opNorm_le_bound _ zero_le_one
    intro v
    change ‖(modularFlowIsometry P (a*x)) v‖ ≤ 1*‖v‖
    rw [(modularFlowIsometry P (a*x)).norm_map, one_mul]
```

**theorem** `TGLV350.Regular.regularFlowField_lift_star` (proof elided · prova elidida)

```lean
theorem regularFlowField_lift_star (P : SiteProfile) (a : ℝ) :
    star (operatorFieldLift (regularFlowField P a)) =
      operatorFieldLift (regularFlowField P (-a)) := …
```

**theorem** `TGLV350.Regular.regularFlowField_lift_mul` (proof elided · prova elidida)

```lean
theorem regularFlowField_lift_mul (P : SiteProfile) (a b : ℝ) :
    operatorFieldLift (regularFlowField P a) * operatorFieldLift (regularFlowField P b) =
      operatorFieldLift (regularFlowField P (a+b)) := …
```

**theorem** `TGLV350.Regular.regularFlowField_lift_zero` (proof elided · prova elidida)

```lean
theorem regularFlowField_lift_zero (P : SiteProfile) :
    operatorFieldLift (regularFlowField P 0) = 1 := …
```

**def** `TGLV350.Regular.regularFlowAbsorptionUnitary`

> A concrete unitary on the regular Hilbert space; no membership in the
> regular core is asserted. It is the field x ↦ Delta_base^(ix).

```lean
def regularFlowAbsorptionUnitary (P : SiteProfile) :
    unitary (RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) :=
  ⟨operatorFieldLift (regularFlowField P 1), by
    rw [Unitary.mem_iff]
    constructor <;> simp only [regularFlowField_lift_star, regularFlowField_lift_mul,
      neg_add_cancel, add_neg_cancel, regularFlowField_lift_zero]⟩
```

**theorem** `TGLV350.Regular.regularUnitary_shift_conjugate` (proof elided · prova elidida)

> The whole regular unitary group is conjugate to the actual L² translation
> group. This consumes the existing operator-field lift and the same tower flow.

```lean
theorem regularUnitary_shift_conjugate (P : SiteProfile) (t : ℝ) :
    (regularFlowAbsorptionUnitary P).val * shift t *
        star (regularFlowAbsorptionUnitary P).val = regularUnitary P t := …
```

### `TGLExt.V351RegularGeneratorAffiliation` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularGeneratorAffiliation.lean)

**theorem** `TGLV350.Regular.character_commutation_realScalarMultiplier` (proof elided · prova elidida)

> Reuse pointwise pairing locality; no new simple-function approximation.

```lean
theorem character_commutation_realScalarMultiplier
    (B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hB : ∀ s : ℝ, characterMultiplier s * B = B * characterMultiplier s)
    (g : ℝ → ℝ) (hg : Continuous g) (h0 : ∀ x, 0 ≤ g x) (h1 : ∀ x, g x ≤ 1) :
    realScalarMultiplier g hg h0 h1 * B = B * realScalarMultiplier g hg h0 h1 := …
```

**theorem** `TGLV350.Regular.regularSpectralResolvent_mem` (proof elided · prova elidida)

> The actual bounded resolvent belongs to the actual core.

```lean
theorem regularSpectralResolvent_mem (P : SiteProfile) :
    regularSpectralResolvent P ∈ regularCoreAlgebra P := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_commutant_graph` (proof elided · prova elidida)

> Affiliation expressed directly as graph commutation for every bounded
> operator in N'. Together with the already proved closedness this is the usual
> commutant criterion; no new affiliated-form object replaces the operator.

```lean
theorem regularPositiveGenerator_commutant_graph (P : SiteProfile)
    (B : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hB : B ∈ (regularCoreAlgebra P).commutant)
    (x y : RegularHilbert (TowerHilbert P))
    (hxy : (x,y) ∈ (regularPositiveGenerator P).graph) :
    (B x,B y) ∈ (regularPositiveGenerator P).graph := …
```

### `TGLExt.V351RegularGeneratorDualScaling` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351RegularGeneratorDualScaling.lean)

**theorem** `TGLV350.Regular.fourierInv_shift_schwartz` (proof elided · prova elidida)

```lean
theorem fourierInv_shift_schwartz (t : ℝ) (f : 𝓢(ℝ,H)) :
    𝓕⁻ (shift t (f.toLp 2)) =
      characterMultiplier (-(2*Real.pi*t)) (𝓕⁻ (f.toLp 2)) := …
```

**theorem** `TGLV350.Regular.fourierInv_shift` (proof elided · prova elidida)

```lean
theorem fourierInv_shift (t : ℝ) (f : RegularHilbert H) :
    (Lp.fourierTransformₗᵢ ℝ H).symm (shift t f) =
      characterMultiplier (-(2*Real.pi*t)) ((Lp.fourierTransformₗᵢ ℝ H).symm f) := …
```

**theorem** `TGLV350.Regular.fourier_characterMultiplier` (proof elided · prova elidida)

```lean
theorem fourier_characterMultiplier (s : ℝ) (f : RegularHilbert H) :
    Lp.fourierTransformₗᵢ ℝ H (characterMultiplier s f) =
      shift (-s/(2*Real.pi)) (Lp.fourierTransformₗᵢ ℝ H f) := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_commutes_character` (proof elided · prova elidida)

> Scalar characters commute with the existing pointwise operator-field lift.

```lean
theorem operatorFieldLift_commutes_character (F : StrongIntegral.Family (H := H)) (s : ℝ) :
    operatorFieldLift F * characterMultiplier s = characterMultiplier s * operatorFieldLift F := …
```

**theorem** `TGLV350.Regular.regularSpectralCoordinates_dual` (proof elided · prova elidida)

> The same spectral coordinates turn the actual dual action into translation.

```lean
theorem regularSpectralCoordinates_dual (P : SiteProfile) (s : ℝ)
    (x : RegularHilbert (TowerHilbert P)) :
    (regularSpectralCoordinates P).symm (characterMultiplier s x) =
      shift (-s/(2*Real.pi)) ((regularSpectralCoordinates P).symm x) := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_dual_graph` (proof elided · prova elidida)

> Domain and graph covariance: h C_s = exp(s) C_s h. This is the graph form
> of Ad(C_s) h = exp(-s) h, not a claim based only on imaginary powers.

```lean
theorem regularPositiveGenerator_dual_graph (P : SiteProfile) (s : ℝ)
    (x y : RegularHilbert (TowerHilbert P))
    (hxy : (x,y) ∈ (regularPositiveGenerator P).graph) :
    (characterMultiplier s x,(Real.exp s : ℂ) • characterMultiplier s y) ∈
      (regularPositiveGenerator P).graph := …
```

**theorem** `TGLV350.Regular.regularPositiveGenerator_dual_scaling` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_dual_scaling (P : SiteProfile) (s : ℝ)
    (x y : RegularHilbert (TowerHilbert P)) :
    (x,y) ∈ (regularPositiveGenerator P).graph ↔
      (characterMultiplier s x,(Real.exp s : ℂ) • characterMultiplier s y) ∈
        (regularPositiveGenerator P).graph := …
```

