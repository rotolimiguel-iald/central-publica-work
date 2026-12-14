<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 98 of 138 · parte 98 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_097.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_099.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.RegularSpectralCoreRangeR3` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularSpectralCoreRangeR3.lean)

> The actual spectral-code range is reducing for the complete represented
> regular core, using star-bicommutant transport rather than an assumed density result.

**theorem** `F1Fecho.RegularSpectralCoreRange.dualOrbit_fibre` (proof elided · prova elidida)

```lean
theorem dualOrbit_fibre (A : H →L[ℂ] H) :
    dualOrbitRepresentation (fibre A)=fibre (fibre A) := …
```

**theorem** `F1Fecho.RegularSpectralCoreRange.dualOrbit_regular` (proof elided · prova elidida)

```lean
theorem dualOrbit_regular (B : UnitaryFlow H) (t : ℝ) :
    dualOrbitRepresentation (regularUnitary B t) =
      characterMultiplier t * fibre (regularUnitary B t) := …
```

**theorem** `F1Fecho.RegularSpectralCoreRange.spectralCode_regular` (proof elided · prova elidida)

```lean
theorem spectralCode_regular (B : UnitaryFlow H) (t : ℝ) (f : RegularHilbert H) :
    spectralCode (regularUnitary B t f) = dualOrbitRepresentation (regularUnitary B t) (spectralCode f) := …
```

**def** `F1Fecho.RegularSpectralCoreRange.codeProjection`

```lean
def codeProjection : RegularHilbert (RegularHilbert H) →L[ℂ] RegularHilbert (RegularHilbert H) :=
  IsometricReducingRange.projection spectralCode
```

**theorem** `F1Fecho.RegularSpectralCoreRange.projection_commutes_fibre` (proof elided · prova elidida)

```lean
theorem projection_commutes_fibre (A : H →L[ℂ] H) :
    dualOrbitRepresentation (fibre A) * codeProjection =
      codeProjection * dualOrbitRepresentation (fibre A) := …
```

**theorem** `F1Fecho.RegularSpectralCoreRange.projection_commutes_regular` (proof elided · prova elidida)

```lean
theorem projection_commutes_regular (B : UnitaryFlow H) (t : ℝ) :
    dualOrbitRepresentation (regularUnitary B t) * codeProjection =
      codeProjection * dualOrbitRepresentation (regularUnitary B t) := …
```

**theorem** `F1Fecho.RegularSpectralCoreRange.projection_commutes_core` (proof elided · prova elidida)

```lean
theorem projection_commutes_core (B : UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : A ∈ core B M) :
    dualOrbitRepresentation A * codeProjection=codeProjection * dualOrbitRepresentation A := …
```

**theorem** `F1Fecho.RegularSpectralCoreRange.spectralCode_range_preserved` (proof elided · prova elidida)

```lean
theorem spectralCode_range_preserved (B : UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : A ∈ core B M) :
    Set.MapsTo (dualOrbitRepresentation A) (Set.range (spectralCode (H:=H)))
      (Set.range (spectralCode (H:=H))) := …
```

### `TGLExt.F1Fecho394.RegularSpectralTranslationR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularSpectralTranslationR2.lean)

> Exact translation/character covariance of the normalized coefficient code.

**theorem** `F1Fecho.RegularSpectralTranslation.phase_rescale` (proof elided · prova elidida)

```lean
theorem phase_rescale (c t s : ℝ) (hc : c ≠ 0) :
    characterPhase (c*t) (s/c) = characterPhase t s := …
```

**theorem** `F1Fecho.RegularSpectralTranslation.rescale_character` (proof elided · prova elidida)

```lean
theorem rescale_character (c : ℝ) (hc : 0<c) (t : ℝ) (f : RegularHilbert H) :
    RegularL2Rescale.rescale c hc (characterMultiplier (c*t) f) =
      characterMultiplier t (RegularL2Rescale.rescale c hc f) := …
```

**theorem** `F1Fecho.RegularSpectralTranslation.normalizedFourier_shift` (proof elided · prova elidida)

```lean
theorem normalizedFourier_shift (t : ℝ) (f : RegularHilbert H) :
    normalizedFourier (shift t f) = characterMultiplier t (normalizedFourier f) := …
```

**theorem** `F1Fecho.RegularSpectralTranslation.code_shift` (proof elided · prova elidida)

```lean
theorem code_shift (t : ℝ) (f : RegularHilbert H) :
    RegularSpectralCode.code (shift t f) =
      fibre (shift t) (shift t (RegularSpectralCode.code f)) := …
```

**theorem** `F1Fecho.RegularSpectralTranslation.spectralCode_shift` (proof elided · prova elidida)

```lean
theorem spectralCode_shift (t : ℝ) (f : RegularHilbert H) :
    spectralCode (shift t f) =
      characterMultiplier t (fibre (shift t) (spectralCode f)) := …
```

### `TGLExt.F1Fecho394.RegularTranslatedAverageR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularTranslatedAverageR2.lean)

> Translated finite adjunction pairs for arbitrary coefficient intervals.

**theorem** `F1Fecho.RegularTranslatedAverage.average_commutes` (proof elided · prova elidida)

```lean
theorem average_commutes (B:UnitaryFlow H) (a h:ℝ) :
    RegularCoreAverage.regularAverage B h*regularUnitary B a=
      regularUnitary B a*RegularCoreAverage.regularAverage B h := …
```

**theorem** `F1Fecho.RegularTranslatedAverage.translated_star` (proof elided · prova elidida)

```lean
theorem translated_star (B:UnitaryFlow H) (A:H→L[ℂ]H) (a h:ℝ) :
    star (fibre A*(regularUnitary B a*RegularCoreAverage.regularAverage B h))=
      regularUnitary B (-(a+h))*(RegularCoreAverage.regularAverage B h*fibre (star A)) := …
```

**theorem** `F1Fecho.RegularTranslatedAverage.translated_finite` (proof elided · prova elidida)

```lean
theorem translated_finite (B:UnitaryFlow H) (A:H→L[ℂ]H) (a h:ℝ) (hh:0<h) :
    HasFiniteDualSquare (fibre A*(regularUnitary B a*RegularCoreAverage.regularAverage B h)) ∧
    HasFiniteDualSquare (star (fibre A*(regularUnitary B a*RegularCoreAverage.regularAverage B h))) := …
```

### `TGLExt.F1Fecho394.RegularTranslatedReflectionR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularTranslatedReflectionR1.lean)

> Exact reflected interval coefficient of the adjoint regular average.
> Only null endpoints are discarded in Lebesgue L2.

**theorem** `F1Fecho.RegularTranslatedReflection.regular_boosted_reflection` (proof elided · prova elidida)

```lean
theorem regular_boosted_reflection (B:UnitaryFlow H) (a b:ℝ) (v:H) :
    F1Fecho.RegularCovariantCore.regularUnitary B (-b) (boostedCoefficient B (b-a) v)=
      CoefficientConjugation.reflection
        (CoefficientBoost.multiplier B (-1) (LpIntervalTotality.intervalVector a b v)) := …
```

### `TGLExt.F1Fecho394.RegularTranslatedSpectralAdjunctionR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularTranslatedSpectralAdjunctionR2.lean)

> Both Fourier coefficients of a translated finite star pair, for every
> nonempty interval. The source is the same regular core representation.

**theorem** `F1Fecho.RegularTranslatedSpectralAdjunction.translated_coefficient` (proof elided · prova elidida)

```lean
theorem translated_coefficient (B:UnitaryFlow H) (Ω:H) (hΩ:∀t,B.U t Ω=Ω)
    (A:H→L[ℂ]H) (a b:ℝ) (hab:a<b) :
    spectralCode (((b-a)⁻¹:ℝ) • intervalVector a b (A Ω)) =ᵐ[volume] fun s=>
      (Real.sqrt dualHaarFactor:ℝ) • dualAmbient s
        (fibre A*(regularUnitary B a*RegularCoreAverage.regularAverage B (b-a))) (testVector Ω) := …
```

**theorem** `F1Fecho.RegularTranslatedSpectralAdjunction.translated_star_coefficient` (proof elided · prova elidida)

```lean
theorem translated_star_coefficient (B:UnitaryFlow H) (Ω:H) (A:H→L[ℂ]H)
    (a b:ℝ) (hab:a<b) :
    spectralCode (((b-a)⁻¹:ℝ) • CoefficientConjugation.reflection
      (CoefficientBoost.multiplier B (-1) (intervalVector a b (star A Ω)))) =ᵐ[volume] fun s=>
      (Real.sqrt dualHaarFactor:ℝ) • dualAmbient s
        (star (fibre A*(regularUnitary B a*RegularCoreAverage.regularAverage B (b-a)))) (testVector Ω) := …
```

### `TGLExt.F1Fecho394.RegularizedContourSpaceR4` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularizedContourSpaceR4.lean)

> Contour integrability and equality form a genuine linear subspace.
> The bounded scalar theorem extends to finite exponential coefficients by
> linear induction, with integrability tracked at both boundaries.

**def** `F1Fecho.WedgeLaplace.regSlice`

```lean
def regSlice (b p y : ℝ) (F : ℂ → ℂ) (x : ℝ) : ℂ :=
  regularized b 0 p F ((x:ℂ)+(y:ℂ)*I)
```

**theorem** `F1Fecho.WedgeLaplace.regSlice_add` (proof elided · prova elidida)

```lean
theorem regSlice_add (b p y : ℝ) (F G : ℂ → ℂ) :
    regSlice b p y (F+G)=regSlice b p y F+regSlice b p y G := …
```

**theorem** `F1Fecho.WedgeLaplace.regSlice_smul` (proof elided · prova elidida)

```lean
theorem regSlice_smul (b p y : ℝ) (c : ℂ) (F : ℂ → ℂ) :
    regSlice b p y (c • F)=c • regSlice b p y F := …
```

**def** `F1Fecho.WedgeLaplace.contourSpace`

```lean
def contourSpace (b p : ℝ) : Submodule ℂ (ℂ → ℂ) where …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_mode_mul` (proof elided · prova elidida)

```lean
theorem regularized_mode_mul (b p k : ℝ) (F : ℂ → ℂ) (z : ℂ) :
    regularized b 0 p (F1Fecho.RapidityPolynomial.mode k*F) z=regularized b k p F z := …
```

**theorem** `F1Fecho.WedgeLaplace.mode_mul_mem_contourSpace` (proof elided · prova elidida)

```lean
theorem mode_mul_mem_contourSpace (b : ℝ) (hb : 0 < b) (p k C : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hc : ContinuousOn F lowerClosedStrip)
    (hd : DifferentiableOn ℂ F lowerOpenStrip)
    (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C) :
    F1Fecho.RapidityPolynomial.mode k*F ∈ contourSpace b p := …
```

**theorem** `F1Fecho.WedgeLaplace.polynomial_mul_mem_contourSpace` (proof elided · prova elidida)

```lean
theorem polynomial_mul_mem_contourSpace (b : ℝ) (hb : 0 < b) (p C : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hc : ContinuousOn F lowerClosedStrip)
    (hd : DifferentiableOn ℂ F lowerOpenStrip)
    (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C)
    (P : ℂ → ℂ) (hP : P ∈ F1Fecho.RapidityPolynomial.span) :
    P*F ∈ contourSpace b p := …
```

### `TGLExt.F1Fecho394.ResolventPhaseIntegralR2` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ResolventPhaseIntegralR2.lean)

> Strong group averages on the dense damping range are the integral of
> its bounded continuous phase calculus. No spectral smoothing is assumed.

**instance** `(instance)`

```lean
local instance : Module ℝ (H →L[ℂ] H) := Module.restrictScalars ℝ ℂ _
```

**theorem** `F1Fecho.ResolventPhaseIntegral.phase_bound` (proof elided · prova elidida)

```lean
theorem phase_bound (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (t:ℝ) (z:ℂ) (hz:z∈spectrum ℂ R) : ‖resolventPhaseFunction t z.re‖≤1 := …
```

**theorem** `F1Fecho.ResolventPhaseIntegral.weighted_phase_integrable` (proof elided · prova elidida)

```lean
theorem weighted_phase_integrable (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (w:ℝ→ℝ) (hw:Continuous w) (hi:Integrable w volume) :
    Integrable (fun t:ℝ=>(w t:ℂ) • resolventPhaseOperator R t) volume := …
```

**theorem** `F1Fecho.ResolventPhaseIntegral.weighted_phase_integral` (proof elided · prova elidida)

```lean
theorem weighted_phase_integral (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (w:ℝ→ℝ) (hw:Continuous w) (hi:Integrable w volume) :
    cfc (fun z:ℂ=>∫t:ℝ,(w t:ℂ)*resolventPhaseFunction t z.re) R=
      ∫t:ℝ,(w t:ℂ) • resolventPhaseOperator R t := …
```

### `TGLExt.F1Fecho394.ResolventRootIdentificationR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ResolventRootIdentificationR2.lean)

> The positive resolvent root equals the original positive self-adjoint
> operator: regularized graph density and maximality prove domain equality.

**theorem** `F1Fecho.ResolventRootIdentification.root_graph_core` (proof elided · prova elidida)

```lean
theorem root_graph_core (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (hi:Function.Injective R) :
    closure (Set.range (fun x:H => (R x,CFC.sqrt (resolventDampingOperator R) x)))=
      (resolventSquareRoot R hR hi).graph := …
```

**theorem** `F1Fecho.ResolventRootIdentification.selfadjoint_eq_of_graph_subset` (proof elided · prova elidida)

```lean
theorem selfadjoint_eq_of_graph_subset (T D:H→ₗ.[ℂ]H)
    (hT:IsSelfAdjoint T) (hD:IsSelfAdjoint D) (hs:T.graph≤D.graph) : T=D := …
```

**theorem** `F1Fecho.ResolventRootIdentification.root_eq_positive` (proof elided · prova elidida)

```lean
theorem root_eq_positive (D:H→ₗ.[ℂ]H) (hs:IsSelfAdjoint D)
    (hp:∀x:D.domain,0≤(inner ℂ (x:H) (D x)).re) :
    resolventSquareRoot (selfadjointSquareResolvent D hs)
      (selfadjoint_square_resolvent_nonneg D hs)
      (selfadjoint_square_resolvent_injective D hs)=D := …
```

### `TGLExt.F1Fecho394.ResolventScaledPhaseIntegralR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ResolventScaledPhaseIntegralR1.lean)

**instance** `(instance)`

```lean
local instance : Module ℝ (H →L[ℂ] H) := Module.restrictScalars ℝ ℂ _
```

**theorem** `F1Fecho.ResolventScaledPhaseIntegral.weighted_phase_integrable` (proof elided · prova elidida)

```lean
theorem weighted_phase_integrable (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (c:ℝ) (w:ℝ→ℝ) (hw:Continuous w) (hi:Integrable w volume) :
    Integrable (fun t:ℝ=>(w t:ℂ) • resolventPhaseOperator R (c*t)) volume := …
```

**theorem** `F1Fecho.ResolventScaledPhaseIntegral.weighted_phase_integral` (proof elided · prova elidida)

```lean
theorem weighted_phase_integral (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (c:ℝ) (w:ℝ→ℝ) (hw:Continuous w) (hi:Integrable w volume) :
    cfc (fun z:ℂ=>∫t:ℝ,(w t:ℂ)*resolventPhaseFunction (c*t) z.re) R=
      ∫t:ℝ,(w t:ℂ) • resolventPhaseOperator R (c*t) := …
```

### `TGLExt.F1Fecho394.SchwartzCompactDensityR3` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzCompactDensityR3.lean)

> Every Schwartz test is the limit, in its own Schwartz topology, of
> smooth compactly supported tests obtained with a fixed real cutoff.

**theorem** `F1Fecho.SchwartzCutoff.cutoff_compact` (proof elided · prova elidida)

```lean
theorem cutoff_compact (s:ℝ) (hs:0<s) (f:SchwartzMap E F) :
    HasCompactSupport (cutoff s f:E→F) := …
```

**def** `F1Fecho.SchwartzCutoff.cutoffSequence`

```lean
def cutoffSequence (f:SchwartzMap E F) (n:ℕ) : SchwartzMap E F :=
  cutoff (1/((n:ℝ)+1)) f
```

**theorem** `F1Fecho.SchwartzCutoff.cutoffSequence_tendsto` (proof elided · prova elidida)

```lean
theorem cutoffSequence_tendsto (f:SchwartzMap E F) :
    Tendsto (cutoffSequence f) atTop (𝓝 f) := …
```

**theorem** `F1Fecho.SchwartzCutoff.compact_tests_dense` (proof elided · prova elidida)

```lean
theorem compact_tests_dense :
    Dense {f:SchwartzMap E F|HasCompactSupport (f:E→F)} := …
```

### `TGLExt.F1Fecho394.SchwartzCutoffDerivativeR4` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzCutoffDerivativeR4.lean)

> Uniform derivative control of a fixed smooth compact cutoff under dilations.
> This is the first estimate for compact approximation in Schwartz topology.

**abbrev** `F1Fecho.SchwartzCutoff.E`

```lean
abbrev E := EuclideanSpace ℝ (Fin 4)
```

**def** `F1Fecho.SchwartzCutoff.bump`

```lean
def bump : ContDiffBump (0:E) := ⟨1,2,by norm_num,by norm_num⟩
```

**def** `F1Fecho.SchwartzCutoff.bumpSchwartz`

```lean
def bumpSchwartz : SchwartzMap E ℝ := bump.hasCompactSupport.toSchwartzMap bump.contDiff
```

**def** `F1Fecho.SchwartzCutoff.residual`

```lean
def residual (s:ℝ) (x:E) : ℝ := 1-bump (s • x)
```

**def** `F1Fecho.SchwartzCutoff.bound`

```lean
def bound (n:ℕ) : ℝ := 1+SchwartzMap.seminorm ℝ 0 n bumpSchwartz
```

**theorem** `F1Fecho.SchwartzCutoff.residual_smooth` (proof elided · prova elidida)

```lean
theorem residual_smooth (s:ℝ) : ContDiff ℝ ∞ (residual s) := …
```

**theorem** `F1Fecho.SchwartzCutoff.derivative_scaled` (proof elided · prova elidida)

```lean
theorem derivative_scaled (s:ℝ) (hs:0≤s) (hs1:s≤1) (n:ℕ) (x:E) :
    ‖iteratedFDeriv ℝ n (fun y:E=>bump (s • y)) x‖≤
      SchwartzMap.seminorm ℝ 0 n bumpSchwartz := …
```

**theorem** `F1Fecho.SchwartzCutoff.residual_derivative_bound` (proof elided · prova elidida)

```lean
theorem residual_derivative_bound (s:ℝ) (hs:0≤s) (hs1:s≤1) (n:ℕ) (x:E) :
    ‖iteratedFDeriv ℝ n (residual s) x‖≤bound n := …
```

**theorem** `F1Fecho.SchwartzCutoff.residual_eventually_zero` (proof elided · prova elidida)

```lean
theorem residual_eventually_zero (s:ℝ) (x:E) (hx:‖s • x‖<1) :
    residual s =ᶠ[𝓝 x] 0 := …
```

**theorem** `F1Fecho.SchwartzCutoff.residual_product_derivative_zero` (proof elided · prova elidida)

```lean
theorem residual_product_derivative_zero {F:Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (s:ℝ) (f:E→F) (n:ℕ) (x:E) (hx:‖s • x‖<1) :
    iteratedFDeriv ℝ n (fun y=>residual s y • f y) x=0 := …
```

### `TGLExt.F1Fecho394.SchwartzCutoffEstimateR5` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzCutoffEstimateR5.lean)

> Quantitative compact-cutoff approximation in every Schwartz seminorm.
> The rate is obtained from one extra spatial weight of the given test.

**def** `F1Fecho.SchwartzCutoff.cutoff`

```lean
def cutoff (s:ℝ) (f:SchwartzMap E F) : SchwartzMap E F :=
  SchwartzMap.smulLeftCLM F (fun x:E=>bump (s • x)) f
```

**theorem** `F1Fecho.SchwartzCutoff.scaled_temperate` (proof elided · prova elidida)

```lean
theorem scaled_temperate (s:ℝ) : (fun x:E=>bump (s • x)).HasTemperateGrowth := …
```

**theorem** `F1Fecho.SchwartzCutoff.cutoff_apply` (proof elided · prova elidida)

```lean
theorem cutoff_apply (s:ℝ) (f:SchwartzMap E F) (x:E) :
    cutoff s f x=bump (s • x) • f x := …
```

**theorem** `F1Fecho.SchwartzCutoff.error_apply` (proof elided · prova elidida)

```lean
theorem error_apply (s:ℝ) (f:SchwartzMap E F) :
    ((f-cutoff s f:SchwartzMap E F):E→F)=(fun x=>residual s x • f x) := …
```

**def** `F1Fecho.SchwartzCutoff.errorBound`

```lean
def errorBound (k n:ℕ) (f:SchwartzMap E F) : ℝ :=
  ∑i∈Finset.range (n+1),(n.choose i:ℝ)*bound i*SchwartzMap.seminorm ℝ (k+1) (n-i) f
```

**theorem** `F1Fecho.SchwartzCutoff.bound_nonneg` (proof elided · prova elidida)

```lean
theorem bound_nonneg (i:ℕ) : 0≤bound i := …
```

**theorem** `F1Fecho.SchwartzCutoff.errorBound_nonneg` (proof elided · prova elidida)

```lean
theorem errorBound_nonneg (k n:ℕ) (f:SchwartzMap E F) : 0≤errorBound k n f := …
```

**theorem** `F1Fecho.SchwartzCutoff.weighted_tail_bound` (proof elided · prova elidida)

```lean
theorem weighted_tail_bound (s:ℝ) (hs:0≤s) (f:SchwartzMap E F) (k n:ℕ) (x:E)
    (hx:1≤s*‖x‖) :
    ‖x‖^k*‖iteratedFDeriv ℝ n f x‖≤s*SchwartzMap.seminorm ℝ (k+1) n f := …
```

**theorem** `F1Fecho.SchwartzCutoff.error_pointwise_bound` (proof elided · prova elidida)

```lean
theorem error_pointwise_bound (s:ℝ) (hs:0≤s) (hs1:s≤1)
    (f:SchwartzMap E F) (k n:ℕ) (x:E) :
    ‖x‖^k*‖iteratedFDeriv ℝ n (f-cutoff s f) x‖≤s*errorBound k n f := …
```

**theorem** `F1Fecho.SchwartzCutoff.error_seminorm_bound` (proof elided · prova elidida)

```lean
theorem error_seminorm_bound (s:ℝ) (hs:0≤s) (hs1:s≤1)
    (f:SchwartzMap E F) (k n:ℕ) :
    SchwartzMap.seminorm ℝ k n (f-cutoff s f)≤s*errorBound k n f := …
```

### `TGLExt.F1Fecho394.SchwartzMaxwellCoefficientR5` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzMaxwellCoefficientR5.lean)

> A Schwartz tensor restricted to the concrete mass shell gives a globally
> measurable photon coefficient with an energy-square bound.

**abbrev** `F1Fecho.MaxwellGlobal.TensorValue`

```lean
abbrev TensorValue := Fin 4 → Fin 4 → ℂ
```

**abbrev** `F1Fecho.MaxwellGlobal.SchwartzTensor`

```lean
abbrev SchwartzTensor := 𝓢(Spacetime,TensorValue)
```

**def** `F1Fecho.MaxwellGlobal.globalCoefficient`

```lean
def globalCoefficient (f : SchwartzTensor) (y : MomentumCoordinates) : Fib :=
  WithLp.toLp 2 (fun j => (1/2:ℂ)*∑ μ,∑ ν,
    (cartesianStrength y j μ ν:ℂ)*f (shellEmbedding y) μ ν)
```

**theorem** `F1Fecho.MaxwellGlobal.globalCoefficient_measurable` (proof elided · prova elidida)

```lean
theorem globalCoefficient_measurable (f : SchwartzTensor) : Measurable (globalCoefficient f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.globalCoefficient_component_bound` (proof elided · prova elidida)

```lean
theorem globalCoefficient_component_bound (f : SchwartzTensor) (y : MomentumCoordinates) (j : Fin 2) :
    ‖globalCoefficient f y j‖ ≤ 8*shellEnergy y*‖f (shellEmbedding y)‖ := …
```

**theorem** `F1Fecho.MaxwellGlobal.globalCoefficient_sq_bound` (proof elided · prova elidida)

```lean
theorem globalCoefficient_sq_bound (f : SchwartzTensor) (y : MomentumCoordinates) :
    ‖globalCoefficient f y‖^2 ≤ 128*shellEnergy y^2*‖f (shellEmbedding y)‖^2 := …
```

### `TGLExt.F1Fecho394.SchwartzMaxwellContinuousR3` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzMaxwellContinuousR3.lean)

> Quantitative control by finitely many Schwartz seminorms and continuity
> of the actual mass-shell restriction into the original H1.

**instance** `(instance)`

```lean
local instance : momentumMeasure.IsAddHaarMeasure := by unfold momentumMeasure; infer_instance
```

**def** `F1Fecho.MaxwellGlobal.restrictionMajorant`

```lean
def restrictionMajorant (f : SchwartzTensor) : ℝ :=
  128 * (2 ^ momentumMeasure.integrablePower *
    (∫ y : MomentumCoordinates,(1+‖y‖)^(-(momentumMeasure.integrablePower:ℝ)) ∂momentumMeasure) *
    (2*SchwartzMap.seminorm ℝ 1 0 f*SchwartzMap.seminorm ℝ 0 0 f+
      2*SchwartzMap.seminorm ℝ (momentumMeasure.integrablePower+1) 0 f*SchwartzMap.seminorm ℝ 0 0 f))
```

**theorem** `F1Fecho.MaxwellGlobal.restrictionMajorant_continuous` (proof elided · prova elidida)

```lean
theorem restrictionMajorant_continuous : Continuous restrictionMajorant := …
```

**theorem** `F1Fecho.MaxwellGlobal.restrictionMajorant_zero` (proof elided · prova elidida)

```lean
theorem restrictionMajorant_zero : restrictionMajorant 0=0 := …
```

**theorem** `F1Fecho.MaxwellGlobal.shell_weighted_square_integral_bound` (proof elided · prova elidida)

```lean
theorem shell_weighted_square_integral_bound (f : SchwartzTensor) :
    128*(∫ y,shellEnergy y*‖f (shellEmbedding y)‖^2 ∂momentumMeasure) ≤ restrictionMajorant f := …
```

**theorem** `F1Fecho.MaxwellGlobal.h1_norm_sq_integral` (proof elided · prova elidida)

```lean
theorem h1_norm_sq_integral (x : H1) : ‖x‖^2=∫ y,‖x y‖^2 ∂orbitalMeasure 0 := …
```

**theorem** `F1Fecho.MaxwellGlobal.momentumSmear_sq_bound` (proof elided · prova elidida)

```lean
theorem momentumSmear_sq_bound (f : SchwartzTensor) :
    ‖momentumSmear f‖^2 ≤ restrictionMajorant f := …
```

**theorem** `F1Fecho.MaxwellGlobal.momentumSmear_continuous` (proof elided · prova elidida)

```lean
theorem momentumSmear_continuous : Continuous momentumSmear := …
```

**def** `F1Fecho.MaxwellGlobal.momentumSmearCLM`

```lean
def momentumSmearCLM : SchwartzTensor →L[ℂ] H1 :=
  ⟨momentumSmearLinear,momentumSmear_continuous⟩
```

**def** `F1Fecho.MaxwellGlobal.spacetimeSmearCLM`

```lean
def spacetimeSmearCLM : SchwartzTensor →L[ℂ] H1 :=
  momentumSmearCLM.comp ((SchwartzMap.compCLMOfContinuousLinearEquiv ℂ
    metricFlip.toContinuousLinearEquiv).comp (SchwartzMap.fourierTransformCLM ℂ))
```

**theorem** `F1Fecho.MaxwellGlobal.spacetimeSmearCLM_apply` (proof elided · prova elidida)

```lean
theorem spacetimeSmearCLM_apply (f : SchwartzTensor) : spacetimeSmearCLM f=spacetimeSmear f := …
```

### `TGLExt.F1Fecho394.SchwartzMaxwellDivergenceR2` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzMaxwellDivergenceR2.lean)

> The source-free on-shell identity is consumed on the entire Schwartz
> momentum test domain. The exceptional chart axis is removed by its proved
> orbital nullity. This is the Fourier-symbol equation; the differential
> spacetime identity requires the explicit Fourier-derivative consumer.

**theorem** `F1Fecho.MaxwellGlobal.cartesian_divergence_regular` (proof elided · prova elidida)

```lean
theorem cartesian_divergence_regular (y : MomentumCoordinates) (hy : y.1≠0)
    (j : Fin 2) (ν : Fin 4) :
    ∑ μ,(metricFlip (shellEmbedding y) μ:ℂ)*(cartesianStrength y j μ ν:ℂ)=0 := …
```

**def** `F1Fecho.MaxwellGlobal.lowerColumn`

```lean
def lowerColumn (ν : Fin 4) : Spacetime →L[ℝ] TensorValue :=
  ContinuousLinearMap.pi (fun μ => ContinuousLinearMap.pi (fun ρ =>
    if ρ=ν then Complex.ofRealCLM.comp ((PiLp.proj 2 (fun _:Fin 4=>ℝ) μ).comp
      metricFlip.toContinuousLinearMap) else 0))
```

**def** `F1Fecho.MaxwellGlobal.divergenceTensor`

```lean
def divergenceTensor (b : 𝓢(Spacetime,ℂ)) (ν : Fin 4) : SchwartzTensor :=
  SchwartzMap.bilinLeftCLM (ContinuousLinearMap.lsmul ℂ ℂ) (lowerColumn ν).hasTemperateGrowth b
```

**theorem** `F1Fecho.MaxwellGlobal.divergenceTensor_apply` (proof elided · prova elidida)

```lean
theorem divergenceTensor_apply (b : 𝓢(Spacetime,ℂ)) (ν : Fin 4) (p : Spacetime) (μ ρ : Fin 4) :
    divergenceTensor b ν p μ ρ = b p * (if ρ=ν then (metricFlip p μ:ℂ) else 0) := …
```

**theorem** `F1Fecho.MaxwellGlobal.coefficient_divergenceTensor_regular` (proof elided · prova elidida)

```lean
theorem coefficient_divergenceTensor_regular (b : 𝓢(Spacetime,ℂ)) (ν : Fin 4)
    (y : MomentumCoordinates) (hy : y.1≠0) : globalCoefficient (divergenceTensor b ν) y=0 := …
```

**theorem** `F1Fecho.MaxwellGlobal.momentumSmear_divergence_zero` (proof elided · prova elidida)

```lean
theorem momentumSmear_divergence_zero (b : 𝓢(Spacetime,ℂ)) (ν : Fin 4) :
    momentumSmear (divergenceTensor b ν)=0 := …
```

### `TGLExt.F1Fecho394.SchwartzMaxwellLinearR3` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzMaxwellLinearR3.lean)

> Complex linearity of the global Schwartz-to-H1 map. The later Segal map
> is real-linear; no complex-linearity assertion about the self-adjoint field.

**theorem** `F1Fecho.MaxwellGlobal.globalCoefficient_add` (proof elided · prova elidida)

```lean
theorem globalCoefficient_add (f g : SchwartzTensor) :
    globalCoefficient (f+g)=globalCoefficient f+globalCoefficient g := …
```

**theorem** `F1Fecho.MaxwellGlobal.globalCoefficient_smul` (proof elided · prova elidida)

```lean
theorem globalCoefficient_smul (c : ℂ) (f : SchwartzTensor) :
    globalCoefficient (c•f)=c•globalCoefficient f := …
```

**theorem** `F1Fecho.MaxwellGlobal.momentumSmear_add` (proof elided · prova elidida)

```lean
theorem momentumSmear_add (f g : SchwartzTensor) :
    momentumSmear (f+g)=momentumSmear f+momentumSmear g := …
```

**theorem** `F1Fecho.MaxwellGlobal.momentumSmear_smul` (proof elided · prova elidida)

```lean
theorem momentumSmear_smul (c : ℂ) (f : SchwartzTensor) :
    momentumSmear (c•f)=c•momentumSmear f := …
```

**def** `F1Fecho.MaxwellGlobal.momentumSmearLinear`

```lean
def momentumSmearLinear : SchwartzTensor →ₗ[ℂ] H1 where
  toFun := momentumSmear
  map_add' := momentumSmear_add
  map_smul' c f := by simpa using momentumSmear_smul c f
```

**def** `F1Fecho.MaxwellGlobal.spacetimeSmearLinear`

```lean
def spacetimeSmearLinear : SchwartzTensor →ₗ[ℂ] H1 where
  toFun := spacetimeSmear
  map_add' f g := by simp only [spacetimeSmear,minkowskiFourier_add,momentumSmear_add]
  map_smul' c f := by simp only [spacetimeSmear,minkowskiFourier_smul,momentumSmear_smul,RingHom.id_apply]
```

### `TGLExt.F1Fecho394.SchwartzMaxwellNonzeroR6` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzMaxwellNonzeroR6.lean)

> A genuine spacetime Schwartz test with nonzero H1 image. The witness is
> obtained by inverse Minkowski Fourier from a compact smooth momentum bump.
> It does not claim compact spacetime support or spacetime locality.

**def** `F1Fecho.MaxwellGlobal.tensorUnit01`

```lean
def tensorUnit01 : TensorValue :=
  fun μ ν => if μ=0 ∧ ν=1 then 1 else if μ=1 ∧ ν=0 then -1 else 0
```

**theorem** `F1Fecho.MaxwellGlobal.tensor01_coefficient` (proof elided · prova elidida)

```lean
theorem tensor01_coefficient (f : SchwartzTensor) (b : Spacetime→ℂ)
    (hf : ∀ p,f p=b p•tensorUnit01) (y : MomentumCoordinates) :
    globalCoefficient f y 0=b (shellEmbedding y)*(transverseMass 0 y.1:ℂ) := …
```

**theorem** `F1Fecho.MaxwellGlobal.momentumSmear_nonzero_tensor01` (proof elided · prova elidida)

```lean
theorem momentumSmear_nonzero_tensor01 (f : SchwartzTensor) (b : Spacetime→ℂ)
    (hb : Continuous b) (hf : ∀ p,f p=b p•tensorUnit01)
    (y : MomentumCoordinates) (hy : b (shellEmbedding y)*(transverseMass 0 y.1:ℂ)≠0) :
    momentumSmear f≠0 := …
```

**theorem** `F1Fecho.MaxwellGlobal.exists_nonzero_momentumSmear` (proof elided · prova elidida)

```lean
theorem exists_nonzero_momentumSmear : ∃ f : SchwartzTensor,momentumSmear f≠0 := …
```

**theorem** `F1Fecho.MaxwellGlobal.exists_nonzero_spacetimeSmear` (proof elided · prova elidida)

```lean
theorem exists_nonzero_spacetimeSmear : ∃ f : SchwartzTensor,spacetimeSmear f≠0 := …
```

### `TGLExt.F1Fecho394.SchwartzMaxwellSmearingR4` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzMaxwellSmearingR4.lean)

> Actual spacetime Schwartz tests, Fourier transformed and restricted to the
> physical mass shell, are mapped into the original H1. Integrability is proved
> from energy cancellation and Schwartz decay, not supplied as a field.

**theorem** `F1Fecho.MaxwellGlobal.shell_weighted_square_integrable` (proof elided · prova elidida)

```lean
theorem shell_weighted_square_integrable (f : SchwartzTensor) :
    Integrable (fun y => shellEnergy y*‖f (shellEmbedding y)‖^2) momentumMeasure := …
```

**theorem** `F1Fecho.MaxwellGlobal.density_normsq_bound` (proof elided · prova elidida)

```lean
theorem density_normsq_bound (f : SchwartzTensor) (y : MomentumCoordinates) :
    ‖(orbitalWeight 0 y).toReal • ‖globalCoefficient f y‖^2‖ ≤
      128*(shellEnergy y*‖f (shellEmbedding y)‖^2) := …
```

**theorem** `F1Fecho.MaxwellGlobal.globalCoefficient_memLp` (proof elided · prova elidida)

```lean
theorem globalCoefficient_memLp (f : SchwartzTensor) :
    MemLp (globalCoefficient f) 2 (orbitalMeasure 0) := …
```

**def** `F1Fecho.MaxwellGlobal.momentumSmear`

```lean
def momentumSmear (f : SchwartzTensor) : H1 :=
  (globalCoefficient_memLp f).toLp (globalCoefficient f)
```

**def** `F1Fecho.MaxwellGlobal.spacetimeSmear`

```lean
def spacetimeSmear (f : SchwartzTensor) : H1 := momentumSmear (minkowskiFourier f)
```

**theorem** `F1Fecho.MaxwellGlobal.spacetimeSmear_ae` (proof elided · prova elidida)

```lean
theorem spacetimeSmear_ae (f : SchwartzTensor) :
    spacetimeSmear f =ᵐ[orbitalMeasure 0] globalCoefficient (minkowskiFourier f) := …
```

### `TGLExt.F1Fecho394.SchwartzRestrictionEstimateR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzRestrictionEstimateR2.lean)

> A proper measurable restriction of a Schwartz function has an integrable
> energy-weighted square when the energy grows at most linearly. The hypotheses
> are geometric estimates on the restriction, not an integrability assumption.

**theorem** `F1Fecho.SchwartzRestriction.weighted_restriction_decay` (proof elided · prova elidida)

```lean
theorem weighted_restriction_decay (f : 𝓢(E,V)) (j : X→E) (w : X→ℝ)
    {C : ℝ} (hC : 0≤C) (hj : ∀ x,‖x‖≤‖j x‖) (hw : ∀ x,w x≤C*‖x‖)
    (n : ℕ) (x : X) :
    ‖x‖^n*(w x*‖f (j x)‖^2) ≤
      C*(SchwartzMap.seminorm ℝ (n+1) 0 f)*(SchwartzMap.seminorm ℝ 0 0 f) := …
```

**theorem** `F1Fecho.SchwartzRestriction.energy_weighted_square_integrable` (proof elided · prova elidida)

```lean
theorem energy_weighted_square_integrable (f : 𝓢(E,V)) (j : X→E) (w : X→ℝ)
    {C : ℝ} (hC : 0≤C) (hj : ∀ x,‖x‖≤‖j x‖) (hw : ∀ x,w x≤C*‖x‖)
    (hwp : ∀ x,0≤w x) (hjm : Measurable j) (hwm : Measurable w) :
    Integrable (fun x => w x*‖f (j x)‖^2) μ := …
```

### `TGLExt.F1Fecho394.SchwartzRestrictionMomentsR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzRestrictionMomentsR1.lean)

> Every nonnegative integer energy moment of a proper Schwartz restriction is
> integrable. This supplies a regular, concrete domain for pointwise wave kernels.

**theorem** `F1Fecho.SchwartzRestriction.weighted_restriction_moment_decay` (proof elided · prova elidida)

```lean
theorem weighted_restriction_moment_decay (f : 𝓢(E,V)) (j : X→E) (w : X→ℝ)
    {C : ℝ} (hC : 0≤C) (hj : ∀ x,‖x‖≤‖j x‖) (hw : ∀ x,w x≤C*‖x‖)
    (hwp : ∀ x,0≤w x) (m n : ℕ) (x : X) :
    ‖x‖^n*(w x^m*‖f (j x)‖) ≤ C^m*SchwartzMap.seminorm ℝ (n+m) 0 f := …
```

**theorem** `F1Fecho.SchwartzRestriction.energy_moment_restriction_integrable` (proof elided · prova elidida)

```lean
theorem energy_moment_restriction_integrable (f : 𝓢(E,V)) (j : X→E) (w : X→ℝ)
    {C : ℝ} (hC : 0≤C) (hj : ∀ x,‖x‖≤‖j x‖) (hw : ∀ x,w x≤C*‖x‖)
    (hwp : ∀ x,0≤w x) (hjm : Measurable j) (hwm : Measurable w) (m : ℕ) :
    Integrable (fun x=>w x^m*‖f (j x)‖) μ := …
```

### `TGLExt.F1Fecho394.SchwartzRestrictionSquareMomentsR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SchwartzRestrictionSquareMomentsR1.lean)

> All quadratic energy moments of the same Schwartz restriction. L1 moments
> alone give pointwise waves; these L2 moments also control finite kinetic energy.

**theorem** `F1Fecho.SchwartzRestriction.weighted_restriction_square_moment_decay` (proof elided · prova elidida)

```lean
theorem weighted_restriction_square_moment_decay (f : 𝓢(E,V)) (j : X→E) (w : X→ℝ)
    {C : ℝ} (hC : 0≤C) (hj : ∀ x,‖x‖≤‖j x‖) (hw : ∀ x,w x≤C*‖x‖)
    (hwp : ∀ x,0≤w x) (m n : ℕ) (x : X) :
    ‖x‖^n*(w x^m*‖f (j x)‖^2) ≤
      C^m*SchwartzMap.seminorm ℝ (n+m) 0 f*SchwartzMap.seminorm ℝ 0 0 f := …
```

**theorem** `F1Fecho.SchwartzRestriction.energy_moment_square_restriction_integrable` (proof elided · prova elidida)

```lean
theorem energy_moment_square_restriction_integrable (f : 𝓢(E,V)) (j : X→E) (w : X→ℝ)
    {C : ℝ} (hC : 0≤C) (hj : ∀ x,‖x‖≤‖j x‖) (hw : ∀ x,w x≤C*‖x‖)
    (hwp : ∀ x,0≤w x) (hjm : Measurable j) (hwm : Measurable w) (m : ℕ) :
    Integrable (fun x=>w x^m*‖f (j x)‖^2) μ := …
```

### `TGLExt.F1Fecho394.ScreenChargeConjugationR2` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenChargeConjugationR2.lean)

> The existing helicity-exchanging fiber conjugation acts on canonical H1.
> Its Lorentz commutation is proved from the actual circular phase formula.

**def** `F1Fecho.OrbitalScreen.thetaMap`

```lean
def thetaMap : H1 →SL[starRingEnd ℂ] H1 :=
  fiberSwappedJ.toContinuousLinearEquiv.toContinuousLinearMap.compLpL 2 (orbitalMeasure 0)
```

**theorem** `F1Fecho.OrbitalScreen.thetaMap_ae` (proof elided · prova elidida)

```lean
theorem thetaMap_ae (f : H1) : thetaMap f=ᵐ[orbitalMeasure 0] fun p => fiberSwappedJ (f p) := …
```

**theorem** `F1Fecho.OrbitalScreen.thetaMap_involutive` (proof elided · prova elidida)

```lean
theorem thetaMap_involutive : Function.Involutive thetaMap := …
```

**theorem** `F1Fecho.OrbitalScreen.thetaMap_norm` (proof elided · prova elidida)

```lean
theorem thetaMap_norm (f : H1) : ‖thetaMap f‖=‖f‖ := …
```

**def** `F1Fecho.OrbitalScreen.Theta`

```lean
def Theta : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1 where
  toLinearEquiv := {thetaMap.toLinearMap with
    invFun := thetaMap
    left_inv := thetaMap_involutive
    right_inv := thetaMap_involutive}
  norm_map' := thetaMap_norm
```

**theorem** `F1Fecho.OrbitalScreen.Theta_ae` (proof elided · prova elidida)

```lean
theorem Theta_ae (f : H1) : Theta f=ᵐ[orbitalMeasure 0] fun p => fiberSwappedJ (f p) := …
```

**theorem** `F1Fecho.OrbitalScreen.Theta_involutive` (proof elided · prova elidida)

```lean
theorem Theta_involutive : Function.Involutive Theta := …
```

**theorem** `F1Fecho.OrbitalScreen.phaseMatrix_swappedJ` (proof elided · prova elidida)

```lean
theorem phaseMatrix_swappedJ (z : ℂ) (v : Fiber) :
    fiberSwappedJ (matrixFiberOperator (phaseMatrix z) v)=
      matrixFiberOperator (phaseMatrix z) (fiberSwappedJ v) := …
```

**theorem** `F1Fecho.OrbitalScreen.Theta_helicity` (proof elided · prova elidida)

```lean
theorem Theta_helicity (L : generatedLorentz) (hd : L.val.val.det=1) (f : H1) :
    Theta (helicityUnitary L f)=helicityUnitary L (Theta f) := …
```

**theorem** `F1Fecho.OrbitalScreen.orbitalPhase_negation` (proof elided · prova elidida)

```lean
theorem orbitalPhase_negation (a : Fin 4 → ℝ) (p : MomentumCoordinates) :
    star (orbitalPhase 0 a p)=orbitalPhase 0 (-a) p := …
```

**theorem** `F1Fecho.OrbitalScreen.Theta_U1` (proof elided · prova elidida)

```lean
theorem Theta_U1 (a : Fin 4 → ℝ) (f : H1) : Theta (U1 a f)=U1 (-a) (Theta f) := …
```

### `TGLExt.F1Fecho394.ScreenCircularBasisR2` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenCircularBasisR2.lean)

> The fixed unitary change from helicity coordinates to the real transverse
> screen basis, lifted to the unchanged canonical H1.

**def** `F1Fecho.OrbitalScreen.circularMatrix`

```lean
def circularMatrix : Matrix (Fin 2) (Fin 2) ℂ :=
  ((Real.sqrt 2 : ℂ)⁻¹) • !![1,1;I,-I]
```

**theorem** `F1Fecho.OrbitalScreen.circularMatrix_unitary` (proof elided · prova elidida)

```lean
theorem circularMatrix_unitary : circularMatrix ∈ Matrix.unitaryGroup (Fin 2) ℂ := …
```

**def** `F1Fecho.OrbitalScreen.circularFiber`

```lean
def circularFiber : Fiber ≃ₗᵢ[ℂ] Fiber :=
  Unitary.linearIsometryEquiv
    ⟨matrixFiberOperator circularMatrix,
      Unitary.map_mem (Matrix.toEuclideanCLM (𝕜:=ℂ) (n:=Fin 2)) circularMatrix_unitary⟩
```

**def** `F1Fecho.OrbitalScreen.fiberLiftMap`

```lean
def fiberLiftMap (e : Fiber ≃ₗᵢ[ℂ] Fiber) : H1 →L[ℂ] H1 :=
  e.toLinearIsometry.toContinuousLinearMap.compLpL 2 (orbitalMeasure 0)
```

**theorem** `F1Fecho.OrbitalScreen.fiberLiftMap_ae` (proof elided · prova elidida)

```lean
theorem fiberLiftMap_ae (e : Fiber ≃ₗᵢ[ℂ] Fiber) (f : H1) :
    fiberLiftMap e f=ᵐ[orbitalMeasure 0] fun p => e (f p) := …
```

**theorem** `F1Fecho.OrbitalScreen.fiberLiftMap_norm` (proof elided · prova elidida)

```lean
theorem fiberLiftMap_norm (e : Fiber ≃ₗᵢ[ℂ] Fiber) (f : H1) : ‖fiberLiftMap e f‖=‖f‖ := …
```

**theorem** `F1Fecho.OrbitalScreen.fiberLiftMap_inverse` (proof elided · prova elidida)

```lean
theorem fiberLiftMap_inverse (e : Fiber ≃ₗᵢ[ℂ] Fiber) (f : H1) :
    fiberLiftMap e (fiberLiftMap e.symm f)=f := …
```

**def** `F1Fecho.OrbitalScreen.fiberLiftIsometry`

```lean
def fiberLiftIsometry (e : Fiber ≃ₗᵢ[ℂ] Fiber) : H1 →ₗᵢ[ℂ] H1 where
  toLinearMap := (fiberLiftMap e).toLinearMap
  norm_map' := fiberLiftMap_norm e
```

**def** `F1Fecho.OrbitalScreen.fiberLift`

```lean
def fiberLift (e : Fiber ≃ₗᵢ[ℂ] Fiber) : H1 ≃ₗᵢ[ℂ] H1 :=
  LinearIsometryEquiv.ofLinearIsometry (fiberLiftIsometry e) (fiberLiftMap e.symm).toLinearMap
    (by apply LinearMap.ext; intro f; exact fiberLiftMap_inverse e f)
    (by
      apply LinearMap.ext
      intro f
      change fiberLiftMap e.symm (fiberLiftMap e f)=f
      simpa only [LinearIsometryEquiv.symm_symm] using fiberLiftMap_inverse e.symm f)
```

**def** `F1Fecho.OrbitalScreen.circularH1`

```lean
def circularH1 : H1 ≃ₗᵢ[ℂ] H1 := fiberLift circularFiber
```

**theorem** `F1Fecho.OrbitalScreen.fiberLift_U1` (proof elided · prova elidida)

```lean
theorem fiberLift_U1 (e : Fiber ≃ₗᵢ[ℂ] Fiber) (a : Fin 4 → ℝ) (f : H1) :
    fiberLift e (U1 a f)=U1 a (fiberLift e f) := …
```

**theorem** `F1Fecho.OrbitalScreen.fiberLift_B0` (proof elided · prova elidida)

```lean
theorem fiberLift_B0 (e : Fiber ≃ₗᵢ[ℂ] Fiber) (s : ℝ) (f : H1) :
    fiberLift e (B0 s f)=B0 s (fiberLift e f) := …
```

### `TGLExt.F1Fecho394.ScreenCircularCoefficientsR1` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenCircularCoefficientsR1.lean)

> The existing circular screen polarizations are explicit eigenvectors of
> the orientation-preserving transverse cocycle. Orientation is not erased.

**def** `F1Fecho.OrbitalScreen.circularCoefficients`

```lean
def circularCoefficients (h : ℝ) : Fin 2 → ℂ := ![1,(h : ℂ)*I]
```

**def** `F1Fecho.OrbitalScreen.screenReconstruction`

```lean
def screenReconstruction (x : MomentumCoordinates) (v : Fin 2 → ℂ) : Fin 4 → ℂ :=
  fun i => v 0*(screenOne x i : ℂ)+v 1*(screenTwo x i : ℂ)
```

**theorem** `F1Fecho.OrbitalScreen.circularCoefficients_reconstruct` (proof elided · prova elidida)

```lean
theorem circularCoefficients_reconstruct (h : ℝ) (x : MomentumCoordinates) :
    screenReconstruction x (circularCoefficients h)=circularScreen h x := …
```

**theorem** `F1Fecho.OrbitalScreen.circularCoefficient_plus` (proof elided · prova elidida)

```lean
theorem circularCoefficient_plus (g : Vec4 →ₗ[ℝ] Vec4)
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (hp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (hm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b)
    (ho : ScreenOrientationMeasured g x y) :
    (coefficientMatrix g x y).mulVec (circularCoefficients 1)=
      screenPhase g x y • circularCoefficients 1 := …
```

**theorem** `F1Fecho.OrbitalScreen.circularCoefficient_minus` (proof elided · prova elidida)

```lean
theorem circularCoefficient_minus (g : Vec4 →ₗ[ℝ] Vec4)
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (hp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (hm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b)
    (ho : ScreenOrientationMeasured g x y) :
    (coefficientMatrix g x y).mulVec (circularCoefficients (-1))=
      star (screenPhase g x y) • circularCoefficients (-1) := …
```

### `TGLExt.F1Fecho394.ScreenCocycleMatrixR4` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenCocycleMatrixR4.lean)

> Complexification of the existing real transverse O(2) cocycle.
> No determinant-one, global photon representation, or net hypothesis is inferred.
> The fiber is the existing two-dimensional complex Euclidean fiber.

**abbrev** `F1Fecho.OrbitalScreen.Vec4`

```lean
abbrev Vec4 := Fin 4 → ℝ
```

**abbrev** `F1Fecho.OrbitalScreen.Fiber`

```lean
abbrev Fiber := EuclideanSpace ℂ (Fin 2)
```

**def** `F1Fecho.OrbitalScreen.coefficientMatrix`

```lean
def coefficientMatrix (g : Vec4 →ₗ[ℝ] Vec4) (x y : MomentumCoordinates) :
    Matrix (Fin 2) (Fin 2) ℂ := fun i j => (screenCoefficient g x y i j : ℂ)
```

**theorem** `F1Fecho.OrbitalScreen.coefficientMatrix_unitary` (proof elided · prova elidida)

```lean
theorem coefficientMatrix_unitary (g : Vec4 →ₗ[ℝ] Vec4)
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (hp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (hm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b) :
    coefficientMatrix g x y ∈ Matrix.unitaryGroup (Fin 2) ℂ := …
```

**theorem** `F1Fecho.OrbitalScreen.coefficientMatrix_comp` (proof elided · prova elidida)

```lean
theorem coefficientMatrix_comp (g h : Vec4 →ₗ[ℝ] Vec4)
    (x y z : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0) (hz : z.1 ≠ 0)
    (hp : h (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (gp : g (shellMomentum 0 (rapidityChart 0 y))=shellMomentum 0 (rapidityChart 0 z))
    (hm : ∀ a b,orbitPairing (h a) (h b)=orbitPairing a b) :
    coefficientMatrix (g.comp h) x z=coefficientMatrix g y z*coefficientMatrix h x y := …
```

**theorem** `F1Fecho.OrbitalScreen.coefficientMatrix_id` (proof elided · prova elidida)

```lean
theorem coefficientMatrix_id (x : MomentumCoordinates) (hx : x.1 ≠ 0) :
    coefficientMatrix (LinearMap.id : Vec4 →ₗ[ℝ] Vec4) x x=1 := …
```

**def** `F1Fecho.OrbitalScreen.screenFiberUnitary`

```lean
def screenFiberUnitary (g : Vec4 →ₗ[ℝ] Vec4)
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (hp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (hm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b) : Fiber ≃ₗᵢ[ℂ] Fiber :=
  Unitary.linearIsometryEquiv
    ⟨(Matrix.toEuclideanCLM (𝕜:=ℂ) (n:=Fin 2)) (coefficientMatrix g x y),
      Unitary.map_mem (Matrix.toEuclideanCLM (𝕜:=ℂ) (n:=Fin 2))
        (coefficientMatrix_unitary g x y hx hy hp hm)⟩
```

**theorem** `F1Fecho.OrbitalScreen.screenFiberUnitary_apply` (proof elided · prova elidida)

```lean
theorem screenFiberUnitary_apply (g : Vec4 →ₗ[ℝ] Vec4)
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (hp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (hm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b) (v : Fiber) :
    screenFiberUnitary g x y hx hy hp hm v= (Matrix.toEuclideanCLM (𝕜:=ℂ) (n:=Fin 2)) (coefficientMatrix g x y) v := …
```

### `TGLExt.F1Fecho394.ScreenFutureHelicityR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenFutureHelicityR2.lean)

> The concrete helicity action covers every Lorentz matrix with future time
> column. Properness is the explicit determinant-one condition for the diagonal
> positive and negative helicity phase formula. No localized net is inferred from this representation.

**def** `F1Fecho.OrbitalScreen.futureHelicityUnitary`

```lean
def futureHelicityUnitary (L : FutureLorentz) : H1 ≃ₗᵢ[ℂ] H1 :=
  helicityUnitary (futureToGenerated L)
```

**theorem** `F1Fecho.OrbitalScreen.futureHelicityUnitary_strongly_continuous` (proof elided · prova elidida)

```lean
theorem futureHelicityUnitary_strongly_continuous (f : H1) :
    Continuous (fun L : FutureLorentz => futureHelicityUnitary L f) := …
```

**theorem** `F1Fecho.OrbitalScreen.futureHelicityUnitary_U1` (proof elided · prova elidida)

```lean
theorem futureHelicityUnitary_U1 (L : FutureLorentz) (a : Fin 4 → ℝ) (f : H1) :
    futureHelicityUnitary L (U1 a f)=U1 (L.val.val.mulVec a) (futureHelicityUnitary L f) := …
```

**theorem** `F1Fecho.OrbitalScreen.futureHelicityUnitary_mul` (proof elided · prova elidida)

```lean
theorem futureHelicityUnitary_mul (L M : LorentzGrp)
    (hL : 0<lorentzLinear L timeBasis 0) (hM : 0<lorentzLinear M timeBasis 0)
    (hLM : 0<lorentzLinear (L*M) timeBasis 0) (f : H1) :
    futureHelicityUnitary ⟨L*M,hLM⟩ f=
      futureHelicityUnitary ⟨L,hL⟩ (futureHelicityUnitary ⟨M,hM⟩ f) := …
```

**theorem** `F1Fecho.OrbitalScreen.futureHelicityUnitary_diagonal_ae` (proof elided · prova elidida)

```lean
theorem futureHelicityUnitary_diagonal_ae (L : FutureLorentz) (hd : L.val.val.det=1) (f : H1) :
    futureHelicityUnitary L f=ᵐ[orbitalMeasure 0] fun p =>
      matrixFiberOperator (phaseMatrix (transportPhase (futureToGenerated L) p))
        (f (shellAction (L.val⁻¹) p)) := …
```

### `TGLExt.F1Fecho394.ScreenGeometricReflectionR4` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenGeometricReflectionR4.lean)

> Connect the existing spectral/geometric J to the concrete helicity action.
> Fourier conjugation and the canonical J formula are imported, not reconstructed.

**theorem** `F1Fecho.OrbitalScreen.helicityUnitary_halfTurn_ae` (proof elided · prova elidida)

```lean
theorem helicityUnitary_halfTurn_ae (f : H1) :
    helicityUnitary halfTurn f=ᵐ[orbitalMeasure 0] fun p => f (reflectTransverse p) := …
```

**theorem** `F1Fecho.OrbitalScreen.rapidityChart_reflect` (proof elided · prova elidida)

```lean
theorem rapidityChart_reflect (p : MomentumCoordinates) :
    rapidityChart 0 (reflectTransverse p)=reflectTransverse (rapidityChart 0 p) := …
```

**theorem** `F1Fecho.OrbitalScreen.Jcandidate_eq_helicity_halfTurn_Theta` (proof elided · prova elidida)

```lean
theorem Jcandidate_eq_helicity_halfTurn_Theta (f : H1) :
    Jcandidate f=helicityUnitary halfTurn (Theta f) := …
```

**theorem** `F1Fecho.OrbitalScreen.Jcandidate_helicity_intertwines` (proof elided · prova elidida)

```lean
theorem Jcandidate_helicity_intertwines (L : generatedLorentz) (hd : L.val.val.det=1) (f : H1) :
    Jcandidate (helicityUnitary L f)=helicityUnitary (halfTurn*L*halfTurn) (Jcandidate f) := …
```

**theorem** `F1Fecho.OrbitalScreen.Jcandidate_conjugates_helicity` (proof elided · prova elidida)

```lean
theorem Jcandidate_conjugates_helicity (L : generatedLorentz) (hd : L.val.val.det=1) (f : H1) :
    Jcandidate (helicityUnitary L (Jcandidate f))=helicityUnitary (halfTurn*L*halfTurn) f := …
```

### `TGLExt.F1Fecho394.ScreenHalfTurnR3` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenHalfTurnR3.lean)

> The actual rotation by pi around the longitudinal spatial axis. Its screen
> cocycle is the identity, so its action is the existing transverse reflection.

**def** `F1Fecho.OrbitalScreen.transverseHalfTurn`

```lean
def transverseHalfTurn : Spatial ≃ₗᵢ[ℝ] Spatial where
  toFun x := WithLp.toLp 2 (-x.fst,x.snd)
  invFun x := WithLp.toLp 2 (-x.fst,x.snd)
  left_inv x := by apply WithLp.ofLp_injective; simp; rfl
  right_inv x := by apply WithLp.ofLp_injective; simp; rfl
  map_add' x y := by apply WithLp.ofLp_injective; simp [add_comm]
  map_smul' c x := by apply WithLp.ofLp_injective; simp
  norm_map' x := by
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    simp only [WithLp.prod_norm_sq_eq_of_L2]
    change ‖-x.fst‖^2+‖x.snd‖^2=‖x.fst‖^2+‖x.snd‖^2
    rw [norm_neg]
```

**def** `F1Fecho.OrbitalScreen.halfTurn`

```lean
def halfTurn : generatedLorentz :=
  generatedSpatial (Unitary.linearIsometryEquiv.symm transverseHalfTurn)
```

**theorem** `F1Fecho.OrbitalScreen.lorentzLinear_halfTurn` (proof elided · prova elidida)

```lean
theorem lorentzLinear_halfTurn (v : Fin 4 → ℝ) :
    lorentzLinear halfTurn.val v=![v 0,v 1,-v 2,-v 3] := …
```

**theorem** `F1Fecho.OrbitalScreen.halfTurn_sq` (proof elided · prova elidida)

```lean
theorem halfTurn_sq : halfTurn*halfTurn=1 := …
```

**theorem** `F1Fecho.OrbitalScreen.halfTurn_inv` (proof elided · prova elidida)

```lean
theorem halfTurn_inv : halfTurn⁻¹=halfTurn := …
```

**theorem** `F1Fecho.OrbitalScreen.shellAction_halfTurn` (proof elided · prova elidida)

```lean
theorem shellAction_halfTurn (p : MomentumCoordinates) :
    shellAction halfTurn.val p=reflectTransverse p := …
```

**theorem** `F1Fecho.OrbitalScreen.inverseChart_reflect` (proof elided · prova elidida)

```lean
theorem inverseChart_reflect (p : MomentumCoordinates) :
    inverseRapidityChart 0 (reflectTransverse p)=reflectTransverse (inverseRapidityChart 0 p) := …
```

**theorem** `F1Fecho.OrbitalScreen.screen_halfTurn` (proof elided · prova elidida)

```lean
theorem screen_halfTurn (y : MomentumCoordinates) (j : Fin 2) :
    lorentzLinear halfTurn.val (screen y j)=screen (reflectTransverse y) j := …
```

**theorem** `F1Fecho.OrbitalScreen.coefficientMatrix_halfTurn` (proof elided · prova elidida)

```lean
theorem coefficientMatrix_halfTurn (y : MomentumCoordinates) (hy : y.1≠0) :
    coefficientMatrix (lorentzLinear halfTurn.val) y (reflectTransverse y)=1 := …
```

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_halfTurn_ae` (proof elided · prova elidida)

```lean
theorem transportMatrix_halfTurn_ae : transportMatrix halfTurn=ᵐ[orbitalMeasure 0] fun _ => 1 := …
```

**theorem** `F1Fecho.OrbitalScreen.transverseUnitary_halfTurn_ae` (proof elided · prova elidida)

```lean
theorem transverseUnitary_halfTurn_ae (f : H1) :
    transverseUnitary halfTurn f=ᵐ[orbitalMeasure 0] fun p => f (reflectTransverse p) := …
```

### `TGLExt.F1Fecho394.ScreenHelicityDiagonalR3` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenHelicityDiagonalR3.lean)

> Diagonal helicity positive and negative helicity action, derived from the real transverse cocycle
> and the fixed normalized circular basis.

**def** `F1Fecho.OrbitalScreen.phaseMatrix`

```lean
def phaseMatrix (z : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![z,star z]
```

**theorem** `F1Fecho.OrbitalScreen.circularMatrix_intertwines` (proof elided · prova elidida)

```lean
theorem circularMatrix_intertwines (B : Matrix (Fin 2) (Fin 2) ℂ) (z : ℂ)
    (hp : B.mulVec (circularCoefficients 1)=z • circularCoefficients 1)
    (hm : B.mulVec (circularCoefficients (-1))=star z • circularCoefficients (-1)) :
    B*circularMatrix=circularMatrix*phaseMatrix z := …
```

**theorem** `F1Fecho.OrbitalScreen.circularFiber_intertwines` (proof elided · prova elidida)

```lean
theorem circularFiber_intertwines (B : Matrix (Fin 2) (Fin 2) ℂ) (z : ℂ)
    (hp : B.mulVec (circularCoefficients 1)=z • circularCoefficients 1)
    (hm : B.mulVec (circularCoefficients (-1))=star z • circularCoefficients (-1))
    (v : Fiber) :
    matrixFiberOperator B (circularFiber v)=circularFiber (matrixFiberOperator (phaseMatrix z) v) := …
```

**theorem** `F1Fecho.OrbitalScreen.helicityUnitary_diagonal_ae` (proof elided · prova elidida)

```lean
theorem helicityUnitary_diagonal_ae (L : generatedLorentz) (hd : L.val.val.det=1) (f : H1) :
    helicityUnitary L f=ᵐ[orbitalMeasure 0] fun p =>
      matrixFiberOperator (phaseMatrix (transportPhase L p)) (f (shellAction (L⁻¹).val p)) := …
```

### `TGLExt.F1Fecho394.ScreenHelicityRepresentationR3` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenHelicityRepresentationR3.lean)

> The physical screen action in circular helicity coordinates on the same H1.
> This is a fixed unitary conjugation, not the scalar orbital representation.
> Localization of real standard subspaces is a separate obligation.

**def** `F1Fecho.OrbitalScreen.helicityUnitary`

```lean
def helicityUnitary (L : generatedLorentz) : H1 ≃ₗᵢ[ℂ] H1 :=
  circularH1.trans ((transverseUnitary L).trans circularH1.symm)
```

**theorem** `F1Fecho.OrbitalScreen.helicityUnitary_apply` (proof elided · prova elidida)

```lean
theorem helicityUnitary_apply (L : generatedLorentz) (f : H1) :
    helicityUnitary L f=circularH1.symm (transverseUnitary L (circularH1 f)) := …
```

**theorem** `F1Fecho.OrbitalScreen.helicityUnitary_one` (proof elided · prova elidida)

```lean
theorem helicityUnitary_one (f : H1) : helicityUnitary 1 f=f := …
```

**theorem** `F1Fecho.OrbitalScreen.helicityUnitary_mul` (proof elided · prova elidida)

```lean
theorem helicityUnitary_mul (L M : generatedLorentz) (f : H1) :
    helicityUnitary (L*M) f=helicityUnitary L (helicityUnitary M f) := …
```

**def** `F1Fecho.OrbitalScreen.helicityUnitaryHom`

```lean
def helicityUnitaryHom : generatedLorentz →* (H1 ≃ₗᵢ[ℂ] H1) where
  toFun := helicityUnitary
  map_one' := by apply LinearIsometryEquiv.ext; intro f; exact helicityUnitary_one f
  map_mul' L M := by apply LinearIsometryEquiv.ext; intro f; exact helicityUnitary_mul L M f
```

**theorem** `F1Fecho.OrbitalScreen.helicityUnitary_strongly_continuous` (proof elided · prova elidida)

```lean
theorem helicityUnitary_strongly_continuous (f : H1) :
    Continuous (fun L : generatedLorentz => helicityUnitary L f) := …
```

**theorem** `F1Fecho.OrbitalScreen.circularH1_symm_U1` (proof elided · prova elidida)

```lean
theorem circularH1_symm_U1 (a : Fin 4 → ℝ) (f : H1) :
    circularH1.symm (U1 a f)=U1 a (circularH1.symm f) := …
```

**theorem** `F1Fecho.OrbitalScreen.helicityUnitary_U1` (proof elided · prova elidida)

```lean
theorem helicityUnitary_U1 (L : generatedLorentz) (a : Fin 4 → ℝ) (f : H1) :
    helicityUnitary L (U1 a f)=U1 (L.val.val.mulVec a) (helicityUnitary L f) := …
```

**theorem** `F1Fecho.OrbitalScreen.helicityUnitary_boost` (proof elided · prova elidida)

```lean
theorem helicityUnitary_boost (s : ℝ) (f : H1) :
    helicityUnitary (generatedBoost s) f=B0 s f := …
```

**def** `F1Fecho.OrbitalScreen.helicityPoincareH1`

```lean
def helicityPoincareH1 (a : Fin 4 → ℝ) (L : generatedLorentz) : H1 ≃ₗᵢ[ℂ] H1 :=
  (helicityUnitary L).trans (U1 a)
```

**theorem** `F1Fecho.OrbitalScreen.helicityPoincareH1_mul` (proof elided · prova elidida)

```lean
theorem helicityPoincareH1_mul (a b : Fin 4 → ℝ) (L M : generatedLorentz) (f : H1) :
    helicityPoincareH1 a L (helicityPoincareH1 b M f)=
      helicityPoincareH1 (a+L.val.val.mulVec b) (L*M) f := …
```

### `TGLExt.F1Fecho394.ScreenLorentzCocycleR3` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenLorentzCocycleR3.lean)

> Actual measurable Lorentz screen cocycle, with the chart axes handled a.e.

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_mul_ae` (proof elided · prova elidida)

```lean
theorem transportMatrix_mul_ae (L M : generatedLorentz) :
    transportMatrix (L*M)=ᵐ[orbitalMeasure 0]
      fun p => transportMatrix L p*transportMatrix M (shellAction (L⁻¹).val p) := …
```

### `TGLExt.F1Fecho394.ScreenLorentzRepresentationR3` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenLorentzRepresentationR3.lean)

> The actual transverse Lorentz representation on the canonical H1.
> The screen cocycle and measure-preserving pullback provide all unitary/group
> laws. Strong continuity and circular helicity identification are separate.

**theorem** `F1Fecho.OrbitalScreen.matrixFiberOperator_one` (proof elided · prova elidida)

```lean
theorem matrixFiberOperator_one (v : Fiber) : matrixFiberOperator 1 v=v := …
```

**theorem** `F1Fecho.OrbitalScreen.matrixFiberOperator_mul` (proof elided · prova elidida)

```lean
theorem matrixFiberOperator_mul (A B : Matrix (Fin 2) (Fin 2) ℂ) (v : Fiber) :
    matrixFiberOperator (A*B) v=matrixFiberOperator A (matrixFiberOperator B v) := …
```

**def** `F1Fecho.OrbitalScreen.transverseAction`

```lean
def transverseAction (L : generatedLorentz) : H1 →L[ℂ] H1 :=
  (matrixMultiplier (transportMatrix L) (transportMatrix_measurable L)
    (transportMatrix_unitary_ae L)).comp (generatedUnitary L).toLinearIsometry.toContinuousLinearMap
```

**theorem** `F1Fecho.OrbitalScreen.transverseAction_ae` (proof elided · prova elidida)

```lean
theorem transverseAction_ae (L : generatedLorentz) (f : H1) :
    transverseAction L f=ᵐ[orbitalMeasure 0] fun p =>
      matrixFiberOperator (transportMatrix L p) (f (shellAction (L⁻¹).val p)) := …
```

**theorem** `F1Fecho.OrbitalScreen.transverseAction_norm` (proof elided · prova elidida)

```lean
theorem transverseAction_norm (L : generatedLorentz) (f : H1) : ‖transverseAction L f‖=‖f‖ := …
```

**theorem** `F1Fecho.OrbitalScreen.transverseAction_one` (proof elided · prova elidida)

```lean
theorem transverseAction_one (f : H1) : transverseAction 1 f=f := …
```

**theorem** `F1Fecho.OrbitalScreen.transverseAction_mul` (proof elided · prova elidida)

```lean
theorem transverseAction_mul (L M : generatedLorentz) (f : H1) :
    transverseAction (L*M) f=transverseAction L (transverseAction M f) := …
```

**theorem** `F1Fecho.OrbitalScreen.transverseAction_inverse` (proof elided · prova elidida)

```lean
theorem transverseAction_inverse (L : generatedLorentz) (f : H1) :
    transverseAction L (transverseAction L⁻¹ f)=f := …
```

**def** `F1Fecho.OrbitalScreen.transverseIsometry`

```lean
def transverseIsometry (L : generatedLorentz) : H1 →ₗᵢ[ℂ] H1 where
  toLinearMap := (transverseAction L).toLinearMap
  norm_map' := transverseAction_norm L
```

**def** `F1Fecho.OrbitalScreen.transverseUnitary`

```lean
def transverseUnitary (L : generatedLorentz) : H1 ≃ₗᵢ[ℂ] H1 :=
  LinearIsometryEquiv.ofLinearIsometry (transverseIsometry L)
    (transverseAction L⁻¹).toLinearMap
    (by apply LinearMap.ext; intro f; exact transverseAction_inverse L f)
    (by
      apply LinearMap.ext
      intro f
      change transverseAction L⁻¹ (transverseAction L f)=f
      simpa only [inv_inv] using transverseAction_inverse L⁻¹ f)
```

**def** `F1Fecho.OrbitalScreen.transverseUnitaryHom`

```lean
def transverseUnitaryHom : generatedLorentz →* (H1 ≃ₗᵢ[ℂ] H1) where
  toFun := transverseUnitary
  map_one' := by apply LinearIsometryEquiv.ext; intro f; exact transverseAction_one f
  map_mul' L M := by apply LinearIsometryEquiv.ext; intro f; exact transverseAction_mul L M f
```

### `TGLExt.F1Fecho394.ScreenLorentzTransportR7` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenLorentzTransportR7.lean)

> The existing transverse cocycle evaluated at the actual Lorentz
> mass-shell transport. Null chart axes are excluded only almost everywhere.

**instance** `F1Fecho.OrbitalScreen.screenMatrixMeasurable`

```lean
instance screenMatrixMeasurable : MeasurableSpace (Matrix (Fin 2) (Fin 2) ℂ) := by
  unfold Matrix
  infer_instance
```

**instance** `F1Fecho.OrbitalScreen.screenMatrixBorel`

```lean
instance screenMatrixBorel : BorelSpace (Matrix (Fin 2) (Fin 2) ℂ) := by
  change @BorelSpace (Fin 2 → Fin 2 → ℂ) Pi.topologicalSpace MeasurableSpace.pi
  infer_instance
```

**theorem** `F1Fecho.OrbitalScreen.regular_orbital_ae` (proof elided · prova elidida)

```lean
theorem regular_orbital_ae : ∀ᵐ p ∂orbitalMeasure 0, p.1 ≠ (0 : Transverse) := …
```

**theorem** `F1Fecho.OrbitalScreen.screen_measurable` (proof elided · prova elidida)

```lean
theorem screen_measurable (i : Fin 2) : Measurable (fun x => screen x i) := …
```

**theorem** `F1Fecho.OrbitalScreen.coefficientMatrix_measurable` (proof elided · prova elidida)

```lean
theorem coefficientMatrix_measurable (g : Vec4 →ₗ[ℝ] Vec4) :
    Measurable (fun p : MomentumCoordinates × MomentumCoordinates => coefficientMatrix g p.1 p.2) := …
```

**def** `F1Fecho.OrbitalScreen.transportMatrix`

```lean
def transportMatrix (L : generatedLorentz) (p : MomentumCoordinates) : Matrix (Fin 2) (Fin 2) ℂ :=
  coefficientMatrix (lorentzLinear L.val)
    (inverseRapidityChart 0 (shellAction (L⁻¹).val p)) (inverseRapidityChart 0 p)
```

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_measurable` (proof elided · prova elidida)

```lean
theorem transportMatrix_measurable (L : generatedLorentz) : Measurable (transportMatrix L) := …
```

**theorem** `F1Fecho.OrbitalScreen.inverse_shell_transport_ae` (proof elided · prova elidida)

```lean
theorem inverse_shell_transport_ae (L : generatedLorentz) :
    ∀ᵐ p ∂orbitalMeasure 0,
      lorentzLinear L.val (shellMomentum 0 (shellAction (L⁻¹).val p))=shellMomentum 0 p := …
```

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_unitary_ae` (proof elided · prova elidida)

```lean
theorem transportMatrix_unitary_ae (L : generatedLorentz) :
    ∀ᵐ p ∂orbitalMeasure 0, transportMatrix L p ∈ Matrix.unitaryGroup (Fin 2) ℂ := …
```

**theorem** `F1Fecho.OrbitalScreen.lorentzLinear_one` (proof elided · prova elidida)

```lean
theorem lorentzLinear_one : lorentzLinear (1 : LorentzGrp)=LinearMap.id := …
```

**theorem** `F1Fecho.OrbitalScreen.lorentzLinear_mul` (proof elided · prova elidida)

```lean
theorem lorentzLinear_mul (L M : LorentzGrp) :
    lorentzLinear (L*M)=(lorentzLinear L).comp (lorentzLinear M) := …
```

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_one_ae` (proof elided · prova elidida)

```lean
theorem transportMatrix_one_ae : transportMatrix 1=ᵐ[orbitalMeasure 0] fun _ => 1 := …
```

### `TGLExt.F1Fecho394.ScreenMatrixMultiplierR4` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenMatrixMultiplierR4.lean)

> An a.e.-unitary matrix multiplier on the unchanged canonical H1.
> No operator or isometry is assumed as a field: Holder multiplication constructs it.

**abbrev** `F1Fecho.OrbitalScreen.FiberOperator`

```lean
abbrev FiberOperator := Fiber →L[ℂ] Fiber
```

**def** `F1Fecho.OrbitalScreen.matrixFiberOperator`

```lean
def matrixFiberOperator (A : Matrix (Fin 2) (Fin 2) ℂ) : FiberOperator :=
  (Matrix.toEuclideanCLM (𝕜:=ℂ) (n:=Fin 2)) A
```

**theorem** `F1Fecho.OrbitalScreen.matrixFiberOperator_continuous` (proof elided · prova elidida)

```lean
theorem matrixFiberOperator_continuous : Continuous matrixFiberOperator := …
```

**theorem** `F1Fecho.OrbitalScreen.matrixFiberOperator_norm` (proof elided · prova elidida)

```lean
theorem matrixFiberOperator_norm (A : Matrix (Fin 2) (Fin 2) ℂ)
    (hA : A ∈ Matrix.unitaryGroup (Fin 2) ℂ) (v : Fiber) :
    ‖matrixFiberOperator A v‖=‖v‖ := …
```

**theorem** `F1Fecho.OrbitalScreen.matrixFiberOperator_bound` (proof elided · prova elidida)

```lean
theorem matrixFiberOperator_bound (A : Matrix (Fin 2) (Fin 2) ℂ)
    (hA : A ∈ Matrix.unitaryGroup (Fin 2) ℂ) : ‖matrixFiberOperator A‖≤1 := …
```

**def** `F1Fecho.OrbitalScreen.matrixWeight`

```lean
def matrixWeight (A : MomentumCoordinates → Matrix (Fin 2) (Fin 2) ℂ)
    (hA : Measurable A) (hu : ∀ᵐ p ∂orbitalMeasure 0, A p ∈ Matrix.unitaryGroup (Fin 2) ℂ) :
    Lp FiberOperator ∞ (orbitalMeasure 0) :=
  (memLp_top_of_bound (matrixFiberOperator_continuous.measurable.comp hA).aestronglyMeasurable 1
    (hu.mono fun p hp => matrixFiberOperator_bound (A p) hp)).toLp (matrixFiberOperator ∘ A)
```

**theorem** `F1Fecho.OrbitalScreen.matrixWeight_ae` (proof elided · prova elidida)

```lean
theorem matrixWeight_ae (A : MomentumCoordinates → Matrix (Fin 2) (Fin 2) ℂ)
    (hA : Measurable A) (hu : ∀ᵐ p ∂orbitalMeasure 0, A p ∈ Matrix.unitaryGroup (Fin 2) ℂ) :
    matrixWeight A hA hu=ᵐ[orbitalMeasure 0] matrixFiberOperator ∘ A := …
```

**def** `F1Fecho.OrbitalScreen.matrixMultiplier`

```lean
def matrixMultiplier (A : MomentumCoordinates → Matrix (Fin 2) (Fin 2) ℂ)
    (hA : Measurable A) (hu : ∀ᵐ p ∂orbitalMeasure 0, A p ∈ Matrix.unitaryGroup (Fin 2) ℂ) :
    TGLExt.ImportedSQ.H1 →L[ℂ] TGLExt.ImportedSQ.H1 :=
  (ContinuousLinearMap.id ℂ FiberOperator).holderL (orbitalMeasure 0) ∞ 2 2 (matrixWeight A hA hu)
```

**theorem** `F1Fecho.OrbitalScreen.matrixMultiplier_ae` (proof elided · prova elidida)

```lean
theorem matrixMultiplier_ae (A : MomentumCoordinates → Matrix (Fin 2) (Fin 2) ℂ)
    (hA : Measurable A) (hu : ∀ᵐ p ∂orbitalMeasure 0, A p ∈ Matrix.unitaryGroup (Fin 2) ℂ)
    (f : TGLExt.ImportedSQ.H1) :
    matrixMultiplier A hA hu f=ᵐ[orbitalMeasure 0] fun p => matrixFiberOperator (A p) (f p) := …
```

**theorem** `F1Fecho.OrbitalScreen.matrixMultiplier_norm` (proof elided · prova elidida)

```lean
theorem matrixMultiplier_norm (A : MomentumCoordinates → Matrix (Fin 2) (Fin 2) ℂ)
    (hA : Measurable A) (hu : ∀ᵐ p ∂orbitalMeasure 0, A p ∈ Matrix.unitaryGroup (Fin 2) ℂ)
    (f : TGLExt.ImportedSQ.H1) : ‖matrixMultiplier A hA hu f‖=‖f‖ := …
```

### `TGLExt.F1Fecho394.ScreenMultiplierContinuityR3` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenMultiplierContinuityR3.lean)

> Dominated convergence for the constructed unitary screen multipliers.

**theorem** `F1Fecho.OrbitalScreen.H1_integral_norm_sq` (proof elided · prova elidida)

```lean
theorem H1_integral_norm_sq (f : H1) :
    (∫ p, ‖f p‖^2 ∂orbitalMeasure 0)=‖f‖^2 := …
```

**theorem** `F1Fecho.OrbitalScreen.matrixMultiplier_continuousAt` (proof elided · prova elidida)

```lean
theorem matrixMultiplier_continuousAt {X : Type*} [TopologicalSpace X] [FirstCountableTopology X]
    (A : X → MomentumCoordinates → Matrix (Fin 2) (Fin 2) ℂ)
    (hm : ∀ x, Measurable (A x))
    (hu : ∀ x, ∀ᵐ p ∂orbitalMeasure 0, A x p ∈ Matrix.unitaryGroup (Fin 2) ℂ)
    (x : X) (hc : ∀ᵐ p ∂orbitalMeasure 0, ContinuousAt (fun y => A y p) x) (f : H1) :
    ContinuousAt (fun y => matrixMultiplier (A y) (hm y) (hu y) f) x := …
```

### `TGLExt.F1Fecho394.ScreenOrientationDetRootR3` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenOrientationDetRootR3.lean)

> Proper metric-preserving momentum transport induces an oriented screen.
> The determinant hypothesis is on the actual four-dimensional linear map;
> the two-dimensional orientation is a consequence, not an extra input.

**def** `F1Fecho.ScreenOrientation.nullCoordinates`

```lean
def nullCoordinates (y : MomentumCoordinates) (v : Fin 4 → ℝ) : Fin 4 → ℝ :=
  ![orbitPairing v (nullCompanion y),
    orbitPairing v (shellMomentum 0 (rapidityChart 0 y)),
    -orbitPairing v (screenOne y), -orbitPairing v (screenTwo y)]
```

**theorem** `F1Fecho.ScreenOrientation.nullFrame_coordinates` (proof elided · prova elidida)

```lean
theorem nullFrame_coordinates (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (v : Fin 4 → ℝ) : nullFrame y *ᵥ nullCoordinates y v = v := …
```

**theorem** `F1Fecho.ScreenOrientation.nullCoordinates_momentum` (proof elided · prova elidida)

```lean
theorem nullCoordinates_momentum (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    nullCoordinates y (shellMomentum 0 (rapidityChart 0 y)) = ![1,0,0,0] := …
```

**theorem** `F1Fecho.ScreenOrientation.momentum_pairing_frame` (proof elided · prova elidida)

```lean
theorem momentum_pairing_frame (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (j : Fin 4) :
    orbitPairing (fun i => nullFrame y i j)
      (shellMomentum 0 (rapidityChart 0 y)) = (![0,1,0,0] : Fin 4 → ℝ) j := …
```

**def** `F1Fecho.ScreenOrientation.frameTransport`

```lean
def frameTransport (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) : Matrix (Fin 4) (Fin 4) ℝ :=
  fun i j => nullCoordinates y (g (fun k => nullFrame x k j)) i
```

**theorem** `F1Fecho.ScreenOrientation.frameTransport_factorization` (proof elided · prova elidida)

```lean
theorem frameTransport_factorization (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    LinearMap.toMatrix' g * nullFrame x = nullFrame y * frameTransport g x y := …
```

**theorem** `F1Fecho.ScreenOrientation.screen_orientation_of_proper_transport` (proof elided · prova elidida)

```lean
theorem screen_orientation_of_proper_transport
    (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (gp : g (shellMomentum 0 (rapidityChart 0 x)) = shellMomentum 0 (rapidityChart 0 y))
    (gm : ∀ a b, orbitPairing (g a) (g b) = orbitPairing a b)
    (gd : (LinearMap.toMatrix' g).det = 1) :
    ORDEM016.D1prime.ScreenOrientationMeasured g x y := …
```

### `TGLExt.F1Fecho394.ScreenPhysicalHelicityR2` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenPhysicalHelicityR2.lean)

> The proper Lorentz helicity phase is derived from its geometric screen
> transport; no independent screen orientation hypothesis is added.

**theorem** `F1Fecho.OrbitalScreen.lorentzLinear_toMatrix` (proof elided · prova elidida)

```lean
theorem lorentzLinear_toMatrix (L : LorentzGrp) : LinearMap.toMatrix' (lorentzLinear L)=L.val := …
```

**theorem** `F1Fecho.OrbitalScreen.transport_orientation_ae` (proof elided · prova elidida)

```lean
theorem transport_orientation_ae (L : generatedLorentz) (hd : L.val.val.det=1) :
    ∀ᵐ p ∂orbitalMeasure 0, ScreenOrientationMeasured (lorentzLinear L.val)
      (inverseRapidityChart 0 (shellAction (L⁻¹).val p)) (inverseRapidityChart 0 p) := …
```

**def** `F1Fecho.OrbitalScreen.transportPhase`

```lean
def transportPhase (L : generatedLorentz) (p : MomentumCoordinates) : ℂ :=
  screenPhase (lorentzLinear L.val)
    (inverseRapidityChart 0 (shellAction (L⁻¹).val p)) (inverseRapidityChart 0 p)
```

**theorem** `F1Fecho.OrbitalScreen.transportPhase_unit_ae` (proof elided · prova elidida)

```lean
theorem transportPhase_unit_ae (L : generatedLorentz) (hd : L.val.val.det=1) :
    ∀ᵐ p ∂orbitalMeasure 0, Complex.normSq (transportPhase L p)=1 := …
```

**theorem** `F1Fecho.OrbitalScreen.transportPhase_mul_ae` (proof elided · prova elidida)

```lean
theorem transportPhase_mul_ae (L M : generatedLorentz) (hd : M.val.val.det=1) :
    transportPhase (L*M)=ᵐ[orbitalMeasure 0]
      fun p => transportPhase L p*transportPhase M (shellAction (L⁻¹).val p) := …
```

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_circular_ae` (proof elided · prova elidida)

```lean
theorem transportMatrix_circular_ae (L : generatedLorentz) (hd : L.val.val.det=1) :
    ∀ᵐ p ∂orbitalMeasure 0,
      (transportMatrix L p).mulVec (circularCoefficients 1)=transportPhase L p • circularCoefficients 1 ∧
      (transportMatrix L p).mulVec (circularCoefficients (-1))=
        star (transportPhase L p) • circularCoefficients (-1) := …
```

