<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 97 of 138 · parte 97 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_096.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_098.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.PhysicalWedgeSchwartzClosureR3` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalWedgeSchwartzClosureR3.lean)

> Passage from compact real tests to arbitrary real and complex Schwartz
> tests inside the closed complex span of the physical right-wedge subspace.
> Global totality of Maxwell smearing is an additional, separate obligation.

**theorem** `F1Fecho.MaxwellLocalization.real_smear_mem_of_compact_support` (proof elided · prova elidida)

```lean
theorem real_smear_mem_of_compact_support (f:SchwartzTensor) (hr:IsRealTest f)
    (hc:HasCompactSupport (f:Spacetime→TensorValue)) : circularSmear f∈complexWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.cutoff_real` (proof elided · prova elidida)

```lean
theorem cutoff_real (s:ℝ) (f:SchwartzTensor) (hr:IsRealTest f) :
    IsRealTest (SchwartzCutoff.cutoff s f) := …
```

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_continuous` (proof elided · prova elidida)

```lean
theorem circularSmear_continuous : Continuous circularSmear := …
```

**theorem** `F1Fecho.MaxwellLocalization.all_real_smears_mem_complexWedge` (proof elided · prova elidida)

```lean
theorem all_real_smears_mem_complexWedge (f:SchwartzTensor) (hr:IsRealTest f) :
    circularSmear f∈complexWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.all_smears_mem_complexWedge` (proof elided · prova elidida)

```lean
theorem all_smears_mem_complexWedge (f:SchwartzTensor) : circularSmear f∈complexWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.complexWedge_eq_top_of_global_density` (proof elided · prova elidida)

```lean
theorem complexWedge_eq_top_of_global_density
    (hd:DenseRange circularSmear) : complexWedge=⊤ := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_complex_dense_of_global_density` (proof elided · prova elidida)

```lean
theorem localized_complex_dense_of_global_density
    (hd:DenseRange circularSmear) :
    (Submodule.span ℂ (localized physicalRightWedge:Set H1)).topologicalClosure=⊤ := …
```

### `TGLExt.F1Fecho394.PositiveCoefficientBothR4` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PositiveCoefficientBothR4.lean)

> The negative real ray gives the same uniqueness result, by conjugating
> the scalar density while keeping the nonnegative frequency unchanged.

**theorem** `F1Fecho.PositiveCoefficientBoundary.coefficient_conjugate_real` (proof elided · prova elidida)

```lean
theorem coefficient_conjugate_real (μ : Measure X) (p : X→ℝ) (h : X→ℂ) (t : ℝ) :
    coefficient μ p (fun x=>conj (h x)) t=conj (coefficient μ p h (-t)) := …
```

**theorem** `F1Fecho.PositiveCoefficientBoundary.vanishes_from_negative_ray` (proof elided · prova elidida)

```lean
theorem vanishes_from_negative_ray (μ : Measure X) (p : X→ℝ)
    (hp : Measurable p) (hpos : ∀x,0≤p x) (h : X→ℂ) (hh : Integrable h μ)
    (hm : Integrable (fun x=>p x*‖h x‖) μ)
    (hz : ∀ t:ℝ,t<0→coefficient μ p h t=0) :
    ∀t:ℝ,coefficient μ p h t=0 := …
```

### `TGLExt.F1Fecho394.PositiveCoefficientBoundaryR4` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PositiveCoefficientBoundaryR4.lean)

> Positive-frequency coefficients with an integrable first moment have
> derivatives up to the boundary. Vanishing on the positive real ray then
> forces vanishing on the entire closed upper half-plane.

**theorem** `F1Fecho.PositiveCoefficientBoundary.phase_derivative_bound` (proof elided · prova elidida)

```lean
theorem phase_derivative_bound (r : ℝ) (hr : 0≤r) (z : ℂ) (hz : z∈upper) :
    ‖((r:ℂ)*Complex.I)*spectralPhase z r‖≤r := …
```

**theorem** `F1Fecho.PositiveCoefficientBoundary.phase_lipschitz` (proof elided · prova elidida)

```lean
theorem phase_lipschitz (r : ℝ) (hr : 0≤r) (z w : ℂ) (hz : z∈upper) (hw : w∈upper) :
    ‖spectralPhase w r-spectralPhase z r‖≤r*‖w-z‖ := …
```

**def** `F1Fecho.PositiveCoefficientBoundary.coefficient`

```lean
def coefficient (z : ℂ) : ℂ := ∫ x,spectralPhase z (p x)*h x ∂μ
```

**theorem** `F1Fecho.PositiveCoefficientBoundary.integrable_coefficient` (proof elided · prova elidida)

```lean
theorem integrable_coefficient (z : ℂ) (hz : z∈upper) :
    Integrable (fun x=>spectralPhase z (p x)*h x) μ := …
```

**theorem** `F1Fecho.PositiveCoefficientBoundary.coefficient_derivative` (proof elided · prova elidida)

```lean
theorem coefficient_derivative (z : ℂ) (hz : z∈upper) :
    HasDerivWithinAt (coefficient μ p h)
      (∫x,((p x:ℂ)*Complex.I)*spectralPhase z (p x)*h x ∂μ) upper z := …
```

**theorem** `F1Fecho.PositiveCoefficientBoundary.vanishes_from_positive_ray` (proof elided · prova elidida)

```lean
theorem vanishes_from_positive_ray
    (hz : ∀ t:ℝ,0<t→coefficient μ p h t=0) :
    ∀ z∈upper,coefficient μ p h z=0 := …
```

### `TGLExt.F1Fecho394.R7SineWindowClosureProbeR5` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/R7SineWindowClosureProbeR5.lean)

> Bounded synchronous diagnostic: first resolvent only, with direct file markers.
> Alternative to R10: do not import both modules with duplicate declaration names.
> Explicit ambient CFC carrier and arguments; remove GNS instances only from CFC block.
> Mathematical statement text and the two GNS consumer proof bodies are preserved.

**def** `F1Fecho.CanonicalFockPolarRight.regularSineWindowCore`

> An explicit bounded combination of the original regular translations.

```lean
def regularSineWindowCore (m : ℝ) :
    (core).toStarSubalgebra :=
  (1/2 : ℂ) • 1 + (1/(4*Complex.I) : ℂ) •
    (regularRightCoreElement (-1/m) - regularRightCoreElement (1/m))
```

**theorem** `F1Fecho.CanonicalFockPolarRight.regularSineWindowCore_right` (proof elided · prova elidida)

```lean
theorem regularSineWindowCore_right (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (hreg : ∀t, regularRightCoreElement t ∈ scalarPolarRightAlgebra J) (m : ℝ) :
    regularSineWindowCore m ∈ scalarPolarRightAlgebra J := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.regularSineWindow_val` (proof elided · prova elidida)

```lean
theorem regularSineWindow_val (m : ℝ) :
    (regularSineWindowCore m).val=regularSineWindow fockFlow m := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.regularSineWindow_cfc_right` (proof elided · prova elidida)

```lean
theorem regularSineWindow_cfc_right (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (hreg : ∀t,regularRightCoreElement t∈scalarPolarRightAlgebra J) (m : ℝ) :
    ∃ hf : cfc (fun z : ℂ=>(Real.sigmoid (m*(2*z.re-1)):ℂ))
        (regularSineWindowCore m).val∈core.toStarSubalgebra,
      (⟨cfc (fun z : ℂ=>(Real.sigmoid (m*(2*z.re-1)):ℂ))
        (regularSineWindowCore m).val,hf⟩ : core.toStarSubalgebra)∈scalarPolarRightAlgebra J := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.hilbert_cfc_operator_congr` (proof elided · prova elidida)

> Equality transport before specializing the concrete Fock carrier.

```lean
private theorem hilbert_cfc_operator_congr
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (f : ℂ → ℂ) {x y : H →L[ℂ] H} (h : x = y) : cfc f x = cfc f y := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.regularSineResolvent_eq_window_cfc` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_eq_window_cfc (m : ℝ) :
    regularSineResolvent fockFlow m=
      cfc (fun z : ℂ=>(Real.sigmoid (m*(2*z.re-1)):ℂ)) (regularSineWindowCore m).val := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.lift_predicate_eq` (proof elided · prova elidida)

```lean
theorem lift_predicate_eq {X : Type*} (P : X→Prop) (Q : Subtype P→Prop)
    {x y : X} (hxy : x=y) (hy : ∃h : P y,Q ⟨y,h⟩) : ∃h : P x,Q ⟨x,h⟩ := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.regularSineResolvent_right` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_right (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (hreg : ∀t,regularRightCoreElement t∈scalarPolarRightAlgebra J) (m : ℝ) :
    ∃ h : regularSineResolvent fockFlow m∈core,
      (⟨regularSineResolvent fockFlow m,h⟩ : core.toStarSubalgebra)∈scalarPolarRightAlgebra J := …
```

### `TGLExt.F1Fecho394.RapidityExponentialSpanR2` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RapidityExponentialSpanR2.lean)

> Finite linear combinations of real exponential modes form an algebra.
> This pays the finite hyperbolic coefficient decomposition used by Maxwell.

**def** `F1Fecho.RapidityPolynomial.mode`

```lean
def mode (k : ℝ) (z : ℂ) : ℂ := Complex.exp ((k:ℂ)*z)
```

**def** `F1Fecho.RapidityPolynomial.span`

```lean
def span : Submodule ℂ (ℂ → ℂ) := Submodule.span ℂ (Set.range mode)
```

**theorem** `F1Fecho.RapidityPolynomial.mode_mem` (proof elided · prova elidida)

```lean
theorem mode_mem (k : ℝ) : mode k ∈ span := …
```

**theorem** `F1Fecho.RapidityPolynomial.mode_mul` (proof elided · prova elidida)

```lean
theorem mode_mul (k l : ℝ) : mode k * mode l = mode (k+l) := …
```

**theorem** `F1Fecho.RapidityPolynomial.one_mem` (proof elided · prova elidida)

```lean
theorem one_mem : (1 : ℂ → ℂ) ∈ span := …
```

**theorem** `F1Fecho.RapidityPolynomial.const_mem` (proof elided · prova elidida)

```lean
theorem const_mem (c : ℂ) : (fun _ : ℂ => c) ∈ span := …
```

**theorem** `F1Fecho.RapidityPolynomial.mode_mul_mem` (proof elided · prova elidida)

```lean
theorem mode_mul_mem (k : ℝ) (g : ℂ → ℂ) (hg : g ∈ span) : mode k*g ∈ span := …
```

**theorem** `F1Fecho.RapidityPolynomial.mul_mem` (proof elided · prova elidida)

```lean
theorem mul_mem (f g : ℂ → ℂ) (hf : f ∈ span) (hg : g ∈ span) : f*g ∈ span := …
```

**theorem** `F1Fecho.RapidityPolynomial.cosh_mem` (proof elided · prova elidida)

```lean
theorem cosh_mem : Complex.cosh ∈ span := …
```

**theorem** `F1Fecho.RapidityPolynomial.sinh_mem` (proof elided · prova elidida)

```lean
theorem sinh_mem : Complex.sinh ∈ span := …
```

### `TGLExt.F1Fecho394.RapidityGaussianR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RapidityGaussianR1.lean)

> The bounded Gaussian acts in the actual rapidity coordinate and converges
> strongly on the unchanged H1.

**def** `F1Fecho.RapidityGaussian.regularize`

```lean
def regularize (n : ℕ) (f : H1) : H1 :=
  curriedRapidity.symm (GaussianL2Removal.regularize n (curriedRapidity f))
```

**theorem** `F1Fecho.RapidityGaussian.regularize_tendsto` (proof elided · prova elidida)

```lean
theorem regularize_tendsto (f : H1) : Tendsto (fun n => regularize n f) atTop (𝓝 f) := …
```

**theorem** `F1Fecho.RapidityGaussian.regularize_rapidity_ae` (proof elided · prova elidida)

```lean
theorem regularize_rapidity_ae (n : ℕ) (f : H1) :
    toRapidity (regularize n f) =ᵐ[momentumMeasure]
      fun z => lowerGaussian (width n) z.2 • toRapidity f z := …
```

### `TGLExt.F1Fecho394.RealLpGraphCoreR3` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RealLpGraphCoreR3.lean)

> Real Hilbert-valued interval totality, for the real graph Hilbert space
> of an antilinear Tomita operator. The total family is named explicitly;
> its actual Weyl-graph consumer must supply totality by closure.

**def** `F1Fecho.RealLpGraphCore.intervalVector`

```lean
def intervalVector (a b:ℝ) (v:E) : Lp E 2 (volume:Measure ℝ) :=
  indicatorConstLp (s:=Set.Ioc a b) 2 measurableSet_Ioc (by simp [Real.volume_Ioc]) v
```

**theorem** `F1Fecho.RealLpGraphCore.interval_inner` (proof elided · prova elidida)

```lean
theorem interval_inner (a b:ℝ) (v:E) (f:Lp E 2 (volume:Measure ℝ)) :
    inner ℝ (intervalVector a b v) f=inner ℝ v (∫ t in Set.Ioc a b,f t) := …
```

**theorem** `F1Fecho.RealLpGraphCore.closed_submodule_eq_top` (proof elided · prova elidida)

```lean
theorem closed_submodule_eq_top
    (S:Submodule ℝ (Lp E 2 (volume:Measure ℝ)))
    (hs:IsClosed (S:Set (Lp E 2 (volume:Measure ℝ))))
    (hi:∀ a b v,intervalVector a b v∈S) : S=⊤ := …
```

**theorem** `F1Fecho.RealLpGraphCore.intervalVector_continuous` (proof elided · prova elidida)

```lean
theorem intervalVector_continuous (a b:ℝ) : Continuous (intervalVector (E:=E) a b) := …
```

**theorem** `F1Fecho.RealLpGraphCore.interval_family_total` (proof elided · prova elidida)

```lean
theorem interval_family_total (D:Set E) (hD:Dense D)
    (S:Submodule ℝ (Lp E 2 (volume:Measure ℝ)))
    (hs:IsClosed (S:Set (Lp E 2 (volume:Measure ℝ))))
    (hi:∀ a b v,v∈D→intervalVector a b v∈S) : S=⊤ := …
```

### `TGLExt.F1Fecho394.RealSchwartzTestsR1` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RealSchwartzTestsR1.lean)

> Real test tensors are a real subspace of the complex Schwartz test space.
> Real/imaginary projections and decomposition are explicit; no wedge-support
> or causal-locality conclusion follows from these algebraic identities.

**def** `F1Fecho.MaxwellGlobal.tensorComponent`

```lean
def tensorComponent (μ ν : Fin 4) : TensorValue →L[ℝ] ℂ :=
  (ContinuousLinearMap.proj ν : (Fin 4→ℂ) →L[ℝ] ℂ).comp
    (ContinuousLinearMap.proj μ)
```

**def** `F1Fecho.MaxwellGlobal.tensorRealPart`

```lean
def tensorRealPart : TensorValue →L[ℝ] TensorValue :=
  ContinuousLinearMap.pi (fun μ => ContinuousLinearMap.pi (fun ν =>
    (Complex.ofRealCLM.comp Complex.reCLM).comp (tensorComponent μ ν)))
```

**def** `F1Fecho.MaxwellGlobal.tensorImagPart`

```lean
def tensorImagPart : TensorValue →L[ℝ] TensorValue :=
  ContinuousLinearMap.pi (fun μ => ContinuousLinearMap.pi (fun ν =>
    (Complex.ofRealCLM.comp Complex.imCLM).comp (tensorComponent μ ν)))
```

**def** `F1Fecho.MaxwellGlobal.realPart`

```lean
def realPart (f : SchwartzTensor) : SchwartzTensor := SchwartzMap.postcompCLM tensorRealPart f
```

**def** `F1Fecho.MaxwellGlobal.imagPart`

```lean
def imagPart (f : SchwartzTensor) : SchwartzTensor := SchwartzMap.postcompCLM tensorImagPart f
```

**def** `F1Fecho.MaxwellGlobal.IsRealTest`

```lean
def IsRealTest (f : SchwartzTensor) : Prop := ∀ p μ ν,(f p μ ν).im=0
```

**theorem** `F1Fecho.MaxwellGlobal.realPart_apply` (proof elided · prova elidida)

```lean
theorem realPart_apply (f : SchwartzTensor) (p : Spacetime) (μ ν : Fin 4) :
    realPart f p μ ν=((f p μ ν).re:ℂ) := …
```

**theorem** `F1Fecho.MaxwellGlobal.imagPart_apply` (proof elided · prova elidida)

```lean
theorem imagPart_apply (f : SchwartzTensor) (p : Spacetime) (μ ν : Fin 4) :
    imagPart f p μ ν=((f p μ ν).im:ℂ) := …
```

**theorem** `F1Fecho.MaxwellGlobal.realPart_real` (proof elided · prova elidida)

```lean
theorem realPart_real (f : SchwartzTensor) : IsRealTest (realPart f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.imagPart_real` (proof elided · prova elidida)

```lean
theorem imagPart_real (f : SchwartzTensor) : IsRealTest (imagPart f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.real_imag_decomposition` (proof elided · prova elidida)

```lean
theorem real_imag_decomposition (f : SchwartzTensor) : f=realPart f+Complex.I•imagPart f := …
```

### `TGLExt.F1Fecho394.RealSubspaceRegularizerUniquenessR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RealSubspaceRegularizerUniquenessR2.lean)

> A closed real subspace is determined by a dense complex span and genuine
> bounded regularizers of its antilinear fixed-point equation. Ordinary complex
> density alone is not used to infer equality. All regularizer obligations are
> explicit; physical localization must supply them by separate terms.

**theorem** `F1Fecho.RealSubspaceRegularizerUniqueness.symmetrized_range_mem` (proof elided · prova elidida)

```lean
theorem symmetrized_range_mem
    (M : Submodule ℝ H) (hM : IsClosed (M : Set H))
    (hd : (Submodule.span ℂ (M : Set H)).topologicalClosure=⊤)
    (R : H →L[ℂ] H) (B : H →SL[starRingEnd ℂ] H)
    (hR : ∀x∈M,R x∈M) (hB : ∀x∈M,B x=R x) (x : H) :
    R x+B x∈M := …
```

**theorem** `F1Fecho.RealSubspaceRegularizerUniqueness.eq_of_regularizers` (proof elided · prova elidida)

```lean
theorem eq_of_regularizers
    (M K : Submodule ℝ H) (hM : IsClosed (M : Set H)) (hMK : M≤K)
    (hd : (Submodule.span ℂ (M : Set H)).topologicalClosure=⊤)
    (R : ℕ → H →L[ℂ] H) (B : ℕ → H →SL[starRingEnd ℂ] H)
    (hR : ∀n x,x∈M→R n x∈M)
    (hB : ∀n x,x∈K→B n x=R n x)
    (hlim : ∀x,Tendsto (fun n=>R n x) atTop (𝓝 x)) : M=K := …
```

### `TGLExt.F1Fecho394.RealTomitaGraphDenseR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RealTomitaGraphDenseR1.lean)

> Transport of an existing pair-graph core into the actual real Hilbert graph.
> The old graph closure is reused, without a new density hypothesis on vectors.

**theorem** `F1Fecho.RealTomitaGraph.dense_pair_graph` (proof elided · prova elidida)

```lean
theorem dense_pair_graph (T:H→ₗ.[ℂ]H) (J:H≃ₛₗᵢ[starRingEnd ℂ]H)
    (D:Set (H×H)) (hD:closure D=CoefficientTomitaSquare.graph T J) :
    closure ((WithLp.ofLp : PairH H→H×H) ⁻¹' D)=(graph T J:Set (PairH H)) := …
```

### `TGLExt.F1Fecho394.RealTomitaGraphR3` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RealTomitaGraphR3.lean)

> The closed antilinear Tomita graph as an actual real Hilbert subspace.
> The L2 graph core can therefore use orthogonal projection without declaring
> an antilinear graph to be a complex subspace.

**abbrev** `F1Fecho.RealTomitaGraph.PairH`

```lean
abbrev PairH (H:Type) := WithLp 2 (H×H)
```

**def** `F1Fecho.RealTomitaGraph.realJ`

```lean
def realJ (J:H≃ₛₗᵢ[starRingEnd ℂ]H) : H→L[ℝ]H where
  toFun:=J
  map_add':=J.map_add
  map_smul' c x:=by
    change J ((c:ℂ) • x)=(c:ℂ) • J x
    rw [J.map_smulₛₗ]
    simp
  cont:=J.continuous
```

**def** `F1Fecho.RealTomitaGraph.graphMap`

```lean
def graphMap (T:H→ₗ.[ℂ]H) (J:H≃ₛₗᵢ[starRingEnd ℂ]H) : T.domain→ₗ[ℝ]PairH H :=
  (WithLp.linearEquiv 2 ℝ (H×H)).symm.toLinearMap.comp
    ((T.domain.subtype.restrictScalars ℝ).prod
      ((realJ J).toLinearMap.comp (T.toFun.restrictScalars ℝ)))
```

**def** `F1Fecho.RealTomitaGraph.graph`

```lean
def graph (T:H→ₗ.[ℂ]H) (J:H≃ₛₗᵢ[starRingEnd ℂ]H) : Submodule ℝ (PairH H) :=
  LinearMap.range (graphMap T J)
```

**theorem** `F1Fecho.RealTomitaGraph.mem_graph` (proof elided · prova elidida)

```lean
theorem mem_graph (T:H→ₗ.[ℂ]H) (J:H≃ₛₗᵢ[starRingEnd ℂ]H) (p:PairH H) :
    p∈graph T J ↔ WithLp.ofLp p∈CoefficientTomitaSquare.graph T J := …
```

**theorem** `F1Fecho.RealTomitaGraph.graph_closed` (proof elided · prova elidida)

```lean
theorem graph_closed (T:H→ₗ.[ℂ]H) (hT:T.IsClosed)
    (J:H≃ₛₗᵢ[starRingEnd ℂ]H) (hJ:Function.Involutive J) :
    IsClosed (graph T J:Set (PairH H)) := …
```

### `TGLExt.F1Fecho394.RegularAverageAdjointR4` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularAverageAdjointR4.lean)

> The adjoint of the same regular average is a translated average.
> This uses strong vector integrals, never operator-norm integrability.

**def** `F1Fecho.RegularAverageAdjoint.reverseFamily`

```lean
def reverseFamily (B : UnitaryFlow H) : StrongIntegral.Family (H:=RegularHilbert H) where
  op t := regularUnitary B (-t)
  continuous_apply v := (regular_strongly_continuous B v).comp continuous_neg
  bound := 1
  bound_nonneg := zero_le_one
  norm_bound t := (regularIntegralFamily B).norm_bound (-t)
```

**theorem** `F1Fecho.RegularAverageAdjoint.integral_star` (proof elided · prova elidida)

```lean
theorem integral_star (B : UnitaryFlow H) (a b : ℝ) :
    star (StrongIntegral.operatorIntegral (regularIntegralFamily B) a b)=
      StrongIntegral.operatorIntegral (reverseFamily B) a b := …
```

**theorem** `F1Fecho.RegularAverageAdjoint.reverse_integral` (proof elided · prova elidida)

```lean
theorem reverse_integral (B : UnitaryFlow H) (h : ℝ) :
    StrongIntegral.operatorIntegral (reverseFamily B) 0 h=
      regularUnitary B (-h)*StrongIntegral.operatorIntegral (regularIntegralFamily B) 0 h := …
```

**theorem** `F1Fecho.RegularAverageAdjoint.regularAverage_star` (proof elided · prova elidida)

```lean
theorem regularAverage_star (B : UnitaryFlow H) (h : ℝ) :
    star (F1Fecho.RegularCoreAverage.regularAverage B h)=regularUnitary B (-h)*F1Fecho.RegularCoreAverage.regularAverage B h := …
```

### `TGLExt.F1Fecho394.RegularBoostedReflectionR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularBoostedReflectionR1.lean)

> Exact reflected interval coefficient of the adjoint regular average.
> Only null endpoints are discarded in Lebesgue L2.

**theorem** `F1Fecho.RegularBoostedReflection.regular_boosted_reflection` (proof elided · prova elidida)

```lean
theorem regular_boosted_reflection (B:UnitaryFlow H) (h:ℝ) (v:H) :
    F1Fecho.RegularCovariantCore.regularUnitary B (-h) (boostedCoefficient B h v)=
      CoefficientConjugation.reflection
        (CoefficientBoost.multiplier B (-1) (coefficient h v)) := …
```

### `TGLExt.F1Fecho394.RegularCoefficientBoundaryR3` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularCoefficientBoundaryR3.lean)

> Finite first moments for all matrix coefficients whose second vector is
> an actual Maxwell Schwartz smearing. Circular basis transport preserves the
> pointwise norm. This supplies the regularity needed by boundary uniqueness.

**theorem** `F1Fecho.RegularCoefficient.circularSmear_energySquare` (proof elided · prova elidida)

```lean
theorem circularSmear_energySquare (f : SchwartzTensor) :
    EnergySquareProfile (circularSmear f) := …
```

**theorem** `F1Fecho.RegularCoefficient.coefficient_first_moment` (proof elided · prova elidida)

```lean
theorem coefficient_first_moment (p : MomentumCoordinates→ℝ) (hp : Measurable p)
    (hn : ∀y,0≤p y) (hb : ∀y,p y≤2*shellEnergy y)
    (ξ ψ : H1) (hψ : EnergySquareProfile ψ) :
    Integrable (fun y=>p y*‖inner ℂ (ξ y) (ψ y)‖) (orbitalMeasure 0) := …
```

**theorem** `F1Fecho.RegularCoefficient.coefficient_eq_inner_V` (proof elided · prova elidida)

```lean
theorem coefficient_eq_inner_V (a : Fin 4→ℝ)
    (ha : a∈TGLExt.ContratoQGv31.forwardCone) (ξ ψ : H1) (z : ℂ) (hz : 0≤z.im) :
    PositiveCoefficientBoundary.coefficient (orbitalMeasure 0)
      (fun y=>ChatgptAudit.WignerOrbit016.orbitPairing a (shellMomentum 0 y))
      (fun y=>inner ℂ (ξ y) (ψ y)) z =inner ℂ ξ (OrbitalContraction.V a ha z ψ) := …
```

**theorem** `F1Fecho.RegularCoefficient.positive_ray_implies_all_times` (proof elided · prova elidida)

```lean
theorem positive_ray_implies_all_times (a : Fin 4→ℝ)
    (ha : a∈TGLExt.ContratoQGv31.forwardCone)
    (hb : ∀y,ChatgptAudit.WignerOrbit016.orbitPairing a (shellMomentum 0 y)≤2*shellEnergy y)
    (ξ ψ : H1) (hψ : EnergySquareProfile ψ)
    (hz : ∀t:ℝ,0<t→inner ℂ ξ (U1 (t • a) ψ)=0) :
    ∀t:ℝ,inner ℂ ξ (U1 (t • a) ψ)=0 := …
```

### `TGLExt.F1Fecho394.RegularConjugationAmbientR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularConjugationAmbientR2.lean)

> The actual regular-conjugation candidate reduces to the base unitary
> flow on the physical fibre. This is an algebraic identity, not yet its
> identification with the modular imaginary powers of the weight.

**theorem** `F1Fecho.RegularConjugationAmbient.phase_comm` (proof elided · prova elidida)

```lean
theorem phase_comm (s t : ℝ) : characterPhase s t=characterPhase t s := …
```

**theorem** `F1Fecho.RegularConjugationAmbient.dualOrbit_regular` (proof elided · prova elidida)

```lean
theorem dualOrbit_regular (t : ℝ) :
    dualOrbitRepresentation (regularUnitary B t) =
      characterMultiplier t * fibre (regularUnitary B t) := …
```

**theorem** `F1Fecho.RegularConjugationAmbient.regular_conjugation_is_base_fibre` (proof elided · prova elidida)

```lean
theorem regular_conjugation_is_base_fibre (t : ℝ) :
    dualOrbitRepresentation (regularUnitary B t) *
      F1Fecho.RegularRightAction.ambient (H:=H) (-t) =
        fibre (fibre (boostCLM B t)) := …
```

### `TGLExt.F1Fecho394.RegularConjugationContinuityR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularConjugationContinuityR1.lean)

**theorem** `F1Fecho.RegularConjugationAmbient.base_fibre_strongly_continuous` (proof elided · prova elidida)

```lean
theorem base_fibre_strongly_continuous (B : UnitaryFlow H)
    (z : RegularHilbert (RegularHilbert H)) :
    Continuous (fun t : ℝ => fibre (fibre (boostCLM B t)) z) := …
```

### `TGLExt.F1Fecho394.RegularCoreConjugationR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularCoreConjugationR1.lean)

**theorem** `F1Fecho.RegularCoreConjugation.regular_conjugation_eq_fibre` (proof elided · prova elidida)

```lean
theorem regular_conjugation_eq_fibre (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (t : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : A ∈ F1Fecho.RegularCovariantCore.core B M) :
    star (F1Fecho.RegularCovariantCore.regularUnitary B t) * A * F1Fecho.RegularCovariantCore.regularUnitary B t =
      star (fibre (F1Fecho.RegularCovariantCore.boostCLM B t)) * A *
      fibre (F1Fecho.RegularCovariantCore.boostCLM B t) := …
```

### `TGLExt.F1Fecho394.RegularDualGNSActionR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularDualGNSActionR1.lean)

> A definitional bridge between the existing two names for the same
> ambient dual representation, before specializing the large concrete Fock.

**theorem** `F1Fecho.RegularDualGNSAction.ambient_eq` (proof elided · prova elidida)

```lean
theorem ambient_eq (D : Context H) (A : D.algebra.toStarSubalgebra) :
    scalarGNSAmbientAction D A=dualOrbitRepresentation A.val := …
```

**theorem** `F1Fecho.RegularDualGNSAction.dual_preserves` (proof elided · prova elidida)

```lean
theorem dual_preserves (D : Context H)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : A∈D.algebra)
    (v : RegularHilbert (RegularHilbert H)) (hv : v∈GNSSubspace D) :
    dualOrbitRepresentation A v∈GNSSubspace D := …
```

### `TGLExt.F1Fecho394.RegularDualOrbitGeneratedR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularDualOrbitGeneratedR2.lean)

> Star-bicommutant transport for the already concrete dual-orbit representation.

**theorem** `F1Fecho.RegularDualOrbitGenerated.dualOrbit_generated_mem` (proof elided · prova elidida)

```lean
theorem dualOrbit_generated_mem (S : Set (RegularHilbert H →L[ℂ] RegularHilbert H))
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : A ∈ generatedAlgebra S) :
    dualOrbitRepresentation A ∈ generatedAlgebra ((dualOrbitRepresentation (H:=H)) '' S) := …
```

**theorem** `F1Fecho.RegularDualOrbitGenerated.dualOrbit_commutes_of_generators` (proof elided · prova elidida)

```lean
theorem dualOrbit_commutes_of_generators
    (S : Set (RegularHilbert H →L[ℂ] RegularHilbert H))
    (Q : RegularHilbert (RegularHilbert H) →L[ℂ] RegularHilbert (RegularHilbert H))
    (hQ : Q ∈ StarSubalgebra.centralizer ℂ ((dualOrbitRepresentation (H:=H)) '' S))
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : A ∈ generatedAlgebra S) :
    dualOrbitRepresentation A * Q = Q * dualOrbitRepresentation A := …
```

### `TGLExt.F1Fecho394.RegularFibreAverageStarR3` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularFibreAverageStarR3.lean)

> Finite adjunction pairs with base coefficients in the same regular core.
> Their existence will supply the interval graph core; no modular identity is assumed.

**theorem** `F1Fecho.RegularFibreAverageStar.fibre_average_star` (proof elided · prova elidida)

```lean
theorem fibre_average_star (B : UnitaryFlow H) (A : H→L[ℂ]H) (h : ℝ) :
    star (fibre A*RegularCoreAverage.regularAverage B h)=
      regularUnitary B (-h)*(RegularCoreAverage.regularAverage B h*fibre (star A)) := …
```

**theorem** `F1Fecho.RegularFibreAverageStar.fibre_average_finite` (proof elided · prova elidida)

```lean
theorem fibre_average_finite (B : UnitaryFlow H) (A : H→L[ℂ]H)
    (h : ℝ) (hh : 0<h) :
    HasFiniteDualSquare (fibre A*RegularCoreAverage.regularAverage B h) ∧
      HasFiniteDualSquare (star (fibre A*RegularCoreAverage.regularAverage B h)) := …
```

**theorem** `F1Fecho.RegularFibreAverageStar.fibre_average_mem` (proof elided · prova elidida)

```lean
theorem fibre_average_mem (B : UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : H→L[ℂ]H) (hA : A∈M) (h : ℝ) :
    fibre A*RegularCoreAverage.regularAverage B h∈core B M := …
```

### `TGLExt.F1Fecho394.RegularFiniteFibreRightR3` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularFiniteFibreRightR3.lean)

> Right multiplication by a base fibre preserves the existing uniform
> finite-square ideal. Arbitrary right multiplication is not asserted.

**theorem** `F1Fecho.RegularFiniteFibreRight.right_fibre` (proof elided · prova elidida)

```lean
theorem right_fibre (A : RegularHilbert H→L[ℂ]RegularHilbert H)
    (hA : HasFiniteDualSquare A) (B : H→L[ℂ]H) :
    HasFiniteDualSquare (A*fibre B) := …
```

### `TGLExt.F1Fecho394.RegularFourierFibreR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularFourierFibreR1.lean)

> Naturality of the existing vector-valued Fourier L2 equivalence under
> bounded complex-linear fibre maps. No Fourier integral is assigned to arbitrary L2 vectors.

**theorem** `F1Fecho.RegularFourierFibre.fourier_integral` (proof elided · prova elidida)

```lean
theorem fourier_integral (C : H →L[ℂ] H) (f : ℝ → H) (hf : Integrable f) (ξ : ℝ) :
    𝓕 (fun r => C (f r)) ξ = C (𝓕 f ξ) := …
```

**theorem** `F1Fecho.RegularFourierFibre.fibre_schwartz` (proof elided · prova elidida)

```lean
theorem fibre_schwartz (C : H →L[ℂ] H) (f : 𝓢(ℝ,H)) :
    fibre C (f.toLp 2) = (f.postcompCLM (C.restrictScalars ℝ)).toLp 2 := …
```

**theorem** `F1Fecho.RegularFourierFibre.fourier_fibre_schwartz` (proof elided · prova elidida)

```lean
theorem fourier_fibre_schwartz (C : H →L[ℂ] H) (f : 𝓢(ℝ,H)) :
    𝓕 (fibre C (f.toLp 2)) = fibre C (𝓕 (f.toLp 2)) := …
```

**theorem** `F1Fecho.RegularFourierFibre.fourier_fibre` (proof elided · prova elidida)

```lean
theorem fourier_fibre (C : H →L[ℂ] H) (f : RegularHilbert H) :
    Lp.fourierTransformₗᵢ ℝ H (fibre C f) =
      fibre C (Lp.fourierTransformₗᵢ ℝ H f) := …
```

### `TGLExt.F1Fecho394.RegularIntervalVectorsR2` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularIntervalVectorsR2.lean)

> Elementary interval vectors for the already constructed regular
> representation. These identities supply concrete coefficient generators.

**theorem** `F1Fecho.RegularIntervalVectors.intervalVector_ae` (proof elided · prova elidida)

```lean
theorem intervalVector_ae (a b : ℝ) (v : H) :
    intervalVector a b v =ᵐ[volume] (Set.Ioc a b).indicator (fun _ : ℝ => v) := …
```

**theorem** `F1Fecho.RegularIntervalVectors.coefficient_interval` (proof elided · prova elidida)

```lean
theorem coefficient_interval (h : ℝ) (v : H) : coefficient h v=intervalVector 0 h v := …
```

**theorem** `F1Fecho.RegularIntervalVectors.fibre_interval` (proof elided · prova elidida)

```lean
theorem fibre_interval (A : H →L[ℂ] H) (a b : ℝ) (v : H) :
    fibre A (intervalVector a b v)=intervalVector a b (A v) := …
```

**theorem** `F1Fecho.RegularIntervalVectors.shift_coefficient` (proof elided · prova elidida)

```lean
theorem shift_coefficient (a b : ℝ) (v : H) :
    shift a (coefficient (b-a) v)=intervalVector a b v := …
```

**theorem** `F1Fecho.RegularIntervalVectors.regular_coefficient` (proof elided · prova elidida)

```lean
theorem regular_coefficient (B : UnitaryFlow H) (v : H) (hv : ∀ t, B.U t v=v)
    (a b : ℝ) : RegularCovariantCore.regularUnitary B a (coefficient (b-a) v)=
      intervalVector a b v := …
```

**theorem** `F1Fecho.RegularIntervalVectors.intervalVector_of_ge` (proof elided · prova elidida)

```lean
theorem intervalVector_of_ge (a b : ℝ) (v : H) (hab : b≤a) : intervalVector a b v=0 := …
```

### `TGLExt.F1Fecho394.RegularL2RescaleR4` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularL2RescaleR4.lean)

**abbrev** `F1Fecho.RegularL2Rescale.LH`

```lean
abbrev LH := Lp (α := ℝ) H 2 volume
```

**theorem** `F1Fecho.RegularL2Rescale.div_qmp` (proof elided · prova elidida)

```lean
theorem div_qmp (c : ℝ) (hc : 0 < c) :
    Measure.QuasiMeasurePreserving (fun x : ℝ => x / c) volume volume := …
```

**theorem** `F1Fecho.RegularL2Rescale.rescale_memLp` (proof elided · prova elidida)

```lean
theorem rescale_memLp (c : ℝ) (hc : 0 < c) (f : LH (H:=H)) :
    MemLp (fun x : ℝ => ((Real.sqrt c)⁻¹ : ℝ) • f (x/c)) 2 volume := …
```

**def** `F1Fecho.RegularL2Rescale.rescale`

```lean
def rescale (c : ℝ) (hc : 0 < c) (f : LH (H:=H)) : LH (H:=H) :=
  (rescale_memLp c hc f).toLp (fun x : ℝ => ((Real.sqrt c)⁻¹ : ℝ) • f (x/c))
```

**theorem** `F1Fecho.RegularL2Rescale.rescale_ae` (proof elided · prova elidida)

```lean
theorem rescale_ae (c : ℝ) (hc : 0 < c) (f : LH (H:=H)) :
    rescale c hc f =ᵐ[volume] fun x : ℝ => ((Real.sqrt c)⁻¹ : ℝ) • f (x/c) := …
```

**theorem** `F1Fecho.RegularL2Rescale.rescale_norm_sq` (proof elided · prova elidida)

```lean
theorem rescale_norm_sq (c : ℝ) (hc : 0 < c) (f : LH (H:=H)) :
    ‖rescale c hc f‖^2 = ‖f‖^2 := …
```

**theorem** `F1Fecho.RegularL2Rescale.rescale_norm` (proof elided · prova elidida)

```lean
theorem rescale_norm (c : ℝ) (hc : 0 < c) (f : LH (H:=H)) :
    ‖rescale c hc f‖ = ‖f‖ := …
```

**def** `F1Fecho.RegularL2Rescale.rescaleIsometry`

```lean
def rescaleIsometry (c : ℝ) (hc : 0 < c) : LH (H:=H) →ₗᵢ[ℂ] LH (H:=H) where
  toFun := rescale c hc
  map_add' f g := by
    apply Lp.ext
    filter_upwards [rescale_ae c hc (f+g),rescale_ae c hc f,rescale_ae c hc g,
      Lp.coeFn_add (rescale c hc f) (rescale c hc g),
      (div_qmp c hc).ae (Lp.coeFn_add f g)] with x h1 h2 h3 h4 h5
    simp only [Pi.add_apply] at h4 h5
    rw [h1,h4,h2,h3,h5,smul_add]
  map_smul' z f := by
    apply Lp.ext
    filter_upwards [rescale_ae c hc (z • f),rescale_ae c hc f,
      Lp.coeFn_smul z (rescale c hc f),(div_qmp c hc).ae (Lp.coeFn_smul z f)] with x h1 h2 h3 h4
    simp only [Pi.smul_apply] at h3 h4
    simp only [RingHom.id_apply]
    rw [h1,h3,h2,h4,smul_comm]
  norm_map' := rescale_norm c hc
```

**theorem** `F1Fecho.RegularL2Rescale.rescale_inverse` (proof elided · prova elidida)

```lean
theorem rescale_inverse (c : ℝ) (hc : 0 < c) (f : LH (H:=H)) :
    rescale c hc (rescale c⁻¹ (inv_pos.2 hc) f) = f := …
```

**def** `F1Fecho.RegularL2Rescale.rescaleEquiv`

```lean
def rescaleEquiv (c : ℝ) (hc : 0 < c) : LH (H:=H) ≃ₗᵢ[ℂ] LH (H:=H) where
  toFun := rescale c hc
  map_add' := (rescaleIsometry c hc).map_add
  map_smul' := (rescaleIsometry c hc).map_smul
  norm_map' := rescale_norm c hc
  invFun := rescale c⁻¹ (inv_pos.2 hc)
  left_inv f := by
    simpa only [inv_inv] using rescale_inverse c⁻¹ (inv_pos.2 hc) f
  right_inv := rescale_inverse c hc
```

### `TGLExt.F1Fecho394.RegularMaxwellEnergyR2` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularMaxwellEnergyR2.lean)

> A concrete common regular domain with both L1 and quadratic L2 energy
> moments. These are proved for the actual Schwartz-to-photon map. This supplies
> finite one-particle kinetic energy, not a Maxwell stress/charge identity.

**def** `F1Fecho.MaxwellGlobal.EnergySquareProfile`

```lean
def EnergySquareProfile (h : H1) : Prop :=
  ∀ m : ℕ,Integrable (fun y=>shellEnergy y^m*‖h y‖^2) (orbitalMeasure 0)
```

**def** `F1Fecho.MaxwellGlobal.StrongRegularProfile`

```lean
def StrongRegularProfile (h : H1) : Prop := RegularProfile h ∧ EnergySquareProfile h
```

**theorem** `F1Fecho.MaxwellGlobal.shell_square_moment_integrable` (proof elided · prova elidida)

```lean
theorem shell_square_moment_integrable (f : SchwartzTensor) (m : ℕ) :
    Integrable (fun y=>shellEnergy y^m*‖f (shellEmbedding y)‖^2) momentumMeasure := …
```

**theorem** `F1Fecho.MaxwellGlobal.coefficient_square_moment_density_bound` (proof elided · prova elidida)

```lean
theorem coefficient_square_moment_density_bound (f : SchwartzTensor) (m : ℕ)
    (y : MomentumCoordinates) :
    ‖(orbitalWeight 0 y).toReal • (shellEnergy y^m*‖globalCoefficient f y‖^2)‖≤
      128*(shellEnergy y^(m+1)*‖f (shellEmbedding y)‖^2) := …
```

**theorem** `F1Fecho.MaxwellGlobal.momentumSmear_energySquare` (proof elided · prova elidida)

```lean
theorem momentumSmear_energySquare (f : SchwartzTensor) :
    EnergySquareProfile (momentumSmearCLM f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.physicalSmear_strongRegular` (proof elided · prova elidida)

```lean
theorem physicalSmear_strongRegular (f : SchwartzTensor) :
    StrongRegularProfile (physicalSmearCLM f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.energySquareProfile_zero` (proof elided · prova elidida)

```lean
theorem energySquareProfile_zero : EnergySquareProfile (0:H1) := …
```

**theorem** `F1Fecho.MaxwellGlobal.strongRegularProfile_zero` (proof elided · prova elidida)

```lean
theorem strongRegularProfile_zero : StrongRegularProfile (0:H1) := …
```

**theorem** `F1Fecho.MaxwellGlobal.exists_nonzero_strongRegularProfile` (proof elided · prova elidida)

```lean
theorem exists_nonzero_strongRegularProfile : ∃ h : H1,StrongRegularProfile h ∧ h≠0 := …
```

**theorem** `F1Fecho.MaxwellGlobal.strongRegular_finite_energy` (proof elided · prova elidida)

```lean
theorem strongRegular_finite_energy (h : H1) (hh : StrongRegularProfile h) :
    Integrable (fun y=>shellEnergy y*‖h y‖^2) (orbitalMeasure 0) := …
```

### `TGLExt.F1Fecho394.RegularMaxwellProfilesR3` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularMaxwellProfilesR3.lean)

> A concrete regular one-particle domain, defined by all energy moments in
> L1 of the original mass-shell measure. Schwartz photon profiles are proved
> members. No regularity field is supplied to a Maxwell certificate.

**def** `F1Fecho.MaxwellGlobal.RegularProfile`

```lean
def RegularProfile (h : H1) : Prop :=
  ∀ m : ℕ,Integrable (fun y=>shellEnergy y^m*‖h y‖) (orbitalMeasure 0)
```

**theorem** `F1Fecho.MaxwellGlobal.globalCoefficient_norm_bound` (proof elided · prova elidida)

```lean
theorem globalCoefficient_norm_bound (f : SchwartzTensor) (y : MomentumCoordinates) :
    ‖globalCoefficient f y‖≤16*shellEnergy y*‖f (shellEmbedding y)‖ := …
```

**theorem** `F1Fecho.MaxwellGlobal.coefficient_moment_density_bound` (proof elided · prova elidida)

```lean
theorem coefficient_moment_density_bound (f : SchwartzTensor) (m : ℕ) (y : MomentumCoordinates) :
    ‖(orbitalWeight 0 y).toReal • (shellEnergy y^m*‖globalCoefficient f y‖)‖≤
      16*(shellEnergy y^m*‖f (shellEmbedding y)‖) := …
```

**theorem** `F1Fecho.MaxwellGlobal.momentumSmear_regular` (proof elided · prova elidida)

```lean
theorem momentumSmear_regular (f : SchwartzTensor) : RegularProfile (momentumSmearCLM f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.physicalSmear_regular` (proof elided · prova elidida)

```lean
theorem physicalSmear_regular (f : SchwartzTensor) : RegularProfile (physicalSmearCLM f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.regularProfile_zero` (proof elided · prova elidida)

```lean
theorem regularProfile_zero : RegularProfile (0:H1) := …
```

**theorem** `F1Fecho.MaxwellGlobal.exists_nonzero_regularProfile` (proof elided · prova elidida)

```lean
theorem exists_nonzero_regularProfile : ∃ h : H1,RegularProfile h ∧ h≠0 := …
```

### `TGLExt.F1Fecho394.RegularMaxwellWaveDensityR3` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularMaxwellWaveDensityR3.lean)

> Actual regular on-shell wave density from a Schwartz profile. All energy
> moments are integrable, establishing the pointwise domain before local Wick
> stress is attempted. No covariance or coincident-point operator is assumed.

**def** `F1Fecho.MaxwellGlobal.waveDensity`

```lean
def waveDensity (f : SchwartzTensor) (μ ν : Fin 4) (y : MomentumCoordinates) : ℂ :=
  ∑ j : Fin 2,(cartesianStrength y j μ ν:ℂ)*globalCoefficient f y j
```

**theorem** `F1Fecho.MaxwellGlobal.waveDensity_measurable` (proof elided · prova elidida)

```lean
theorem waveDensity_measurable (f : SchwartzTensor) (μ ν : Fin 4) :
    Measurable (waveDensity f μ ν) := …
```

**theorem** `F1Fecho.MaxwellGlobal.waveDensity_bound` (proof elided · prova elidida)

```lean
theorem waveDensity_bound (f : SchwartzTensor) (μ ν : Fin 4) (y : MomentumCoordinates) :
    ‖waveDensity f μ ν y‖≤16*shellEnergy y^2*‖f (shellEmbedding y)‖ := …
```

**theorem** `F1Fecho.MaxwellGlobal.shell_moment_integrable` (proof elided · prova elidida)

```lean
theorem shell_moment_integrable (f : SchwartzTensor) (m : ℕ) :
    Integrable (fun y=>shellEnergy y^m*‖f (shellEmbedding y)‖) momentumMeasure := …
```

**theorem** `F1Fecho.MaxwellGlobal.waveDensity_weighted_bound` (proof elided · prova elidida)

```lean
theorem waveDensity_weighted_bound (f : SchwartzTensor) (μ ν : Fin 4)
    (m : ℕ) (y : MomentumCoordinates) :
    ‖(orbitalWeight 0 y).toReal • (shellEnergy y^m*‖waveDensity f μ ν y‖)‖≤
      16*(shellEnergy y^(m+1)*‖f (shellEmbedding y)‖) := …
```

**theorem** `F1Fecho.MaxwellGlobal.waveDensity_moment_integrable` (proof elided · prova elidida)

```lean
theorem waveDensity_moment_integrable (f : SchwartzTensor) (μ ν : Fin 4) (m : ℕ) :
    Integrable (fun y=>shellEnergy y^m*‖waveDensity f μ ν y‖) (orbitalMeasure 0) := …
```

**theorem** `F1Fecho.MaxwellGlobal.waveDensity_integrable` (proof elided · prova elidida)

```lean
theorem waveDensity_integrable (f : SchwartzTensor) (μ ν : Fin 4) :
    Integrable (waveDensity f μ ν) (orbitalMeasure 0) := …
```

### `TGLExt.F1Fecho394.RegularNormalizedFourierR2` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularNormalizedFourierR2.lean)

> The actual normalized Fourier isometry and regular coefficient code.
> The range is closed and bounded fibre operators intertwine. Identification
> with the dual-weight GNS range is a separate obligation, not an input here.

**theorem** `F1Fecho.RegularNormalizedFourier.rescale_fibre` (proof elided · prova elidida)

```lean
theorem rescale_fibre (c : ℝ) (hc : 0 < c) (C : H →L[ℂ] H) (f : RegularHilbert H) :
    RegularL2Rescale.rescale c hc (fibre C f) =
      fibre C (RegularL2Rescale.rescale c hc f) := …
```

**def** `F1Fecho.RegularNormalizedFourier.normalizedFourier`

```lean
def normalizedFourier : RegularHilbert H ≃ₗᵢ[ℂ] RegularHilbert H :=
  (Lp.fourierTransformₗᵢ ℝ H).trans
    (RegularL2Rescale.rescaleEquiv (2*Real.pi) (by positivity))
```

**theorem** `F1Fecho.RegularNormalizedFourier.normalizedFourier_ae` (proof elided · prova elidida)

```lean
theorem normalizedFourier_ae (f : RegularHilbert H) :
    normalizedFourier f =ᵐ[volume] fun s : ℝ =>
      ((Real.sqrt (2*Real.pi))⁻¹ : ℝ) • (Lp.fourierTransformₗᵢ ℝ H f) (s/(2*Real.pi)) := …
```

**theorem** `F1Fecho.RegularNormalizedFourier.normalizedFourier_fibre` (proof elided · prova elidida)

```lean
theorem normalizedFourier_fibre (C : H →L[ℂ] H) (f : RegularHilbert H) :
    normalizedFourier (fibre C f) = fibre C (normalizedFourier f) := …
```

**def** `F1Fecho.RegularNormalizedFourier.spectralCode`

```lean
def spectralCode : RegularHilbert H →ₗᵢ[ℂ] RegularHilbert (RegularHilbert H) :=
  normalizedFourier.toLinearIsometry.comp RegularSpectralCode.codeIsometry
```

**theorem** `F1Fecho.RegularNormalizedFourier.spectralCode_fibre` (proof elided · prova elidida)

```lean
theorem spectralCode_fibre (C : H →L[ℂ] H) (f : RegularHilbert H) :
    spectralCode (fibre C f) = fibre (fibre C) (spectralCode f) := …
```

**theorem** `F1Fecho.RegularNormalizedFourier.spectralCode_injective` (proof elided · prova elidida)

```lean
theorem spectralCode_injective : Function.Injective (spectralCode (H:=H)) := …
```

**theorem** `F1Fecho.RegularNormalizedFourier.spectralCode_closedRange` (proof elided · prova elidida)

```lean
theorem spectralCode_closedRange : IsClosed (Set.range (spectralCode (H:=H))) := …
```

### `TGLExt.F1Fecho394.RegularOrbitMultiplicationR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularOrbitMultiplicationR1.lean)

**theorem** `F1Fecho.RegularOrbitMultiplication.apply_orbit` (proof elided · prova elidida)

```lean
theorem apply_orbit
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H)
    (c : ℝ) (f g : RegularHilbert (RegularHilbert H))
    (hf : (f : ℝ → RegularHilbert H) =ᵐ[volume] fun s => c • dualAmbient s A v)
    (hg : (g : ℝ → RegularHilbert H) =ᵐ[volume] fun s => c • dualAmbient s (B*A) v) :
    dualOrbitRepresentation B f = g := …
```

### `TGLExt.F1Fecho394.RegularOrbitMultiplicationR2` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularOrbitMultiplicationR2.lean)

**theorem** `F1Fecho.RegularOrbitMultiplication.apply_orbit_ae` (proof elided · prova elidida)

```lean
theorem apply_orbit_ae (A B:RegularHilbert H→L[ℂ]RegularHilbert H)
    (v:RegularHilbert H) (c:ℝ) (f:RegularHilbert (RegularHilbert H))
    (hf:f=ᵐ[volume] fun s=>c • dualAmbient s A v) :
    dualOrbitRepresentation B f=ᵐ[volume] fun s=>c • dualAmbient s (B*A) v := …
```

### `TGLExt.F1Fecho394.RegularRightActionR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularRightActionR2.lean)

**def** `F1Fecho.RegularRightAction.ambient`

```lean
def ambient (t : ℝ) : RegularHilbert (RegularHilbert H) →L[ℂ] RegularHilbert (RegularHilbert H) :=
  characterMultiplier t * fibre (shift t)
```

**theorem** `F1Fecho.RegularRightAction.ambient_zero` (proof elided · prova elidida)

```lean
theorem ambient_zero : ambient (H:=H) 0 = 1 := …
```

**theorem** `F1Fecho.RegularRightAction.ambient_mul` (proof elided · prova elidida)

```lean
theorem ambient_mul (s t : ℝ) : ambient (H:=H) s * ambient t = ambient (s+t) := …
```

**theorem** `F1Fecho.RegularRightAction.ambient_star` (proof elided · prova elidida)

```lean
theorem ambient_star (t : ℝ) : star (ambient (H:=H) t) = ambient (-t) := …
```

**theorem** `F1Fecho.RegularRightAction.weight_right_regular` (proof elided · prova elidida)

```lean
 theorem weight_right_regular (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H)
    (v : RegularHilbert H) (hv : ∀ t : ℝ, fibre (F1Fecho.RegularCovariantCore.boostCLM B t) v=v)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (t : ℝ) :
    dualQuadraticIntegral (star (A.val * F1Fecho.RegularCovariantCore.regularUnitary B t) *
      (A.val * F1Fecho.RegularCovariantCore.regularUnitary B t)) v =
      dualQuadraticIntegral (star A.val * A.val) v := …
```

### `TGLExt.F1Fecho394.RegularRightAverageR3` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularRightAverageR3.lean)

**theorem** `F1Fecho.RegularRightAverage.regularUnitary_vacuum_is_shift` (proof elided · prova elidida)

```lean
theorem regularUnitary_vacuum_is_shift (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (v : RegularHilbert H) (hv : ∀ t : ℝ, fibre (F1Fecho.RegularCovariantCore.boostCLM B t) v = v) (t : ℝ) :
    F1Fecho.RegularCovariantCore.regularUnitary B t v = shift t v := …
```

**theorem** `F1Fecho.RegularRightAverage.scalarOrbit_right_regular` (proof elided · prova elidida)

> Right multiplication on an orbit is a phase and ordinary translation.
> No KMS identity or modular identification is assumed.

```lean
theorem scalarOrbit_right_regular (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (v : RegularHilbert H) (hv : ∀ t : ℝ, fibre (F1Fecho.RegularCovariantCore.boostCLM B t) v = v)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (s t : ℝ) :
    dualAmbient s (A.val * F1Fecho.RegularCovariantCore.regularUnitary B t) v =
      characterPhase s t • shift t (dualAmbient s A.val v) := …
```

**theorem** `F1Fecho.RegularRightAverage.scalarOrbit_right_average` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (v : RegularHilbert H) (hv : ∀ t : ℝ, fibre (F1Fecho.RegularCovariantCore.boostCLM B t) v = v)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (s h : ℝ) :
    dualAmbient s (A.val * F1Fecho.RegularCoreAverage.regularAverage B h) v =
      shiftCharacterAverage s h (dualAmbient s A.val v) := …
```

**theorem** `F1Fecho.RegularRightAverage.scalarOrbit_right_average_norm_le` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average_norm_le (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (v : RegularHilbert H) (hv : ∀ t : ℝ, fibre (F1Fecho.RegularCovariantCore.boostCLM B t) v = v)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (s h : ℝ) :
    ‖dualAmbient s (A.val * F1Fecho.RegularCoreAverage.regularAverage B h) v‖ ≤
      ‖dualAmbient s A.val v‖ := …
```

**theorem** `F1Fecho.RegularRightAverage.scalarOrbit_right_average_tendsto` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average_tendsto (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (v : RegularHilbert H) (hv : ∀ t : ℝ, fibre (F1Fecho.RegularCovariantCore.boostCLM B t) v = v)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (s : ℝ) :
    Tendsto (fun h : ℝ => dualAmbient s (A.val * F1Fecho.RegularCoreAverage.regularAverage B h) v)
      (𝓝[≠] 0) (𝓝 (dualAmbient s A.val v)) := …
```

**theorem** `F1Fecho.RegularRightAverage.scalarWeight_right_average_le` (proof elided · prova elidida)

```lean
theorem scalarWeight_right_average_le (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (v : RegularHilbert H) (hv : ∀ t : ℝ, fibre (F1Fecho.RegularCovariantCore.boostCLM B t) v = v)
    (A : (F1Fecho.RegularCovariantCore.core B M).toStarSubalgebra) (h : ℝ) :
    dualQuadraticIntegral (star (A.val * F1Fecho.RegularCoreAverage.regularAverage B h) * (A.val * F1Fecho.RegularCoreAverage.regularAverage B h))
      v ≤ dualQuadraticIntegral (star A.val * A.val) v := …
```

### `TGLExt.F1Fecho394.RegularRightContinuityR2` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularRightContinuityR2.lean)

**theorem** `F1Fecho.RegularRightContinuity.rightAmbient_strongly_continuous` (proof elided · prova elidida)

```lean
theorem rightAmbient_strongly_continuous (z : RegularHilbert (RegularHilbert H)) :
    Continuous (fun t : ℝ => (characterMultiplier (H := RegularHilbert H) t * fibre (H := RegularHilbert H) (shift (H := H) t)) z) := …
```

### `TGLExt.F1Fecho394.RegularRightOrbitPointwiseR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularRightOrbitPointwiseR1.lean)

**theorem** `F1Fecho.RegularRightAction.ambient_ae` (proof elided · prova elidida)

```lean
theorem ambient_ae (t : ℝ) (f : RegularHilbert (RegularHilbert H)) :
    ambient t f =ᵐ[volume] fun s => characterPhase t s • shift t (f s) := …
```

**theorem** `F1Fecho.RegularRightAction.phase_symmetric` (proof elided · prova elidida)

```lean
theorem phase_symmetric (s t : ℝ) : characterPhase s t=characterPhase t s := …
```

**theorem** `F1Fecho.RegularRightAction.ambient_orbit_pointwise` (proof elided · prova elidida)

```lean
theorem ambient_orbit_pointwise (t s : ℝ) (c : ℝ) (x y : RegularHilbert H)
    (h : y = characterPhase s t • shift t x) :
    characterPhase t s • shift t (c • x) = c • y := …
```

### `TGLExt.F1Fecho394.RegularScalarGNSContinuityR2` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGNSContinuityR2.lean)

> Norm continuity on the original scalar GNS, proved before specializing
> its Hilbert carrier. Norm closedness of the concrete double commutant is a
> separate general lemma. No completeness of an algebra subtype is assumed.

**theorem** `F1Fecho.RegularScalarGNSContinuity.representation_norm_le` (proof elided · prova elidida)

```lean
theorem representation_norm_le (D : Context H) (B : D.algebra.toStarSubalgebra) :
    ‖scalarGNSRepresentation D B‖ ≤ ‖B‖ := …
```

**theorem** `F1Fecho.RegularScalarGNSContinuity.representation_continuous` (proof elided · prova elidida)

```lean
theorem representation_continuous (D : Context H) : Continuous (scalarGNSRepresentation D) := …
```

**theorem** `F1Fecho.RegularScalarGNSContinuity.dual_representation_continuous` (proof elided · prova elidida)

```lean
theorem dual_representation_continuous : Continuous (dualOrbitRepresentation (H := H)) := …
```

**theorem** `F1Fecho.RegularScalarGNSContinuity.algebra_norm_closed` (proof elided · prova elidida)

```lean
theorem algebra_norm_closed (M : VonNeumannAlgebra H) : IsClosed (M : Set (H →L[ℂ] H)) := …
```

### `TGLExt.F1Fecho394.RegularScalarGNSJointContinuityR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarGNSJointContinuityR1.lean)

**theorem** `F1Fecho.RegularScalarGNSJointContinuity.representation_norm_le` (proof elided · prova elidida)

```lean
theorem representation_norm_le (B : D.algebra.toStarSubalgebra) :
    ‖scalarGNSRepresentation D B‖ ≤ ‖B.val‖ := …
```

**theorem** `F1Fecho.RegularScalarGNSJointContinuity.representation_joint_tendsto` (proof elided · prova elidida)

```lean
theorem representation_joint_tendsto {ι : Type*} {l : Filter ι}
    (T : ι → D.algebra.toStarSubalgebra) (C : ℝ)
    (hb : ∀ i, ‖(T i).val‖ ≤ C)
    (hT : ∀ v, Tendsto (fun i => (T i).val v) l (𝓝 v))
    (v : ι → GNSHilbert D) (w : GNSHilbert D)
    (hv : Tendsto v l (𝓝 w)) :
    Tendsto (fun i => scalarGNSRepresentation D (T i) (v i)) l (𝓝 w) := …
```

### `TGLExt.F1Fecho394.RegularScalarRealGraphR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarRealGraphR2.lean)

> The actual closed GNS adjunction graph is a closed REAL linear subspace.
> No complex linearity of its antilinear operator is imposed.

**def** `F1Fecho.RegularScalarRealGraph.closedGraph`

```lean
def closedGraph : Submodule ℝ (GNSHilbert D×GNSHilbert D) where
  carrier:=closure (scalarTomitaGraph D)
  zero_mem':=subset_closure scalarTomitaGraph_zero
  add_mem':=fun hx hy=>scalarClosedGraph_add hx hy
  smul_mem':=by
    intro c p hp
    have he:=scalarClosedGraph_conj_smul (c:ℂ) hp
    change ((c:ℂ) • p.1,(c:ℂ) • p.2)∈closure (scalarTomitaGraph D)
    have hc : starRingEnd ℂ (c:ℂ)=(c:ℂ) := Complex.conj_ofReal c
    rw [hc] at he
    exact he
```

**theorem** `F1Fecho.RegularScalarRealGraph.closedGraph_closed` (proof elided · prova elidida)

```lean
theorem closedGraph_closed : IsClosed (closedGraph D:Set (GNSHilbert D×GNSHilbert D)) := …
```

**theorem** `F1Fecho.RegularScalarRealGraph.closedGraph_mem` (proof elided · prova elidida)

```lean
theorem closedGraph_mem (x y:GNSHilbert D) :
    (x,y)∈closedGraph D ↔ ∃z:scalarClosedTomitaDomain D,(z:GNSHilbert D)=x ∧ scalarClosedTomita D z=y := …
```

### `TGLExt.F1Fecho394.RegularScalarWeightDomainR1` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarWeightDomainR1.lean)

**def** `F1Fecho.RegularScalarWeightDomain.HasFiniteScalarSquare`

> Finiteness of the scalar weight, without a uniform bound on every vector.

```lean
def HasFiniteScalarSquare 
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) : Prop :=
  dualQuadraticIntegral (star A * A) D.vacuum < ⊤
```

**theorem** `F1Fecho.RegularScalarWeightDomain.HasFiniteScalarSquare.zero` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.zero  :
    HasFiniteScalarSquare D 0 := …
```

**theorem** `F1Fecho.RegularScalarWeightDomain.HasFiniteScalarSquare.left_mul` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.left_mul 
    (B A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : HasFiniteScalarSquare D A) : HasFiniteScalarSquare D (B*A) := …
```

**theorem** `F1Fecho.RegularScalarWeightDomain.HasFiniteScalarSquare.add` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.add 
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : HasFiniteScalarSquare D A) (hB : HasFiniteScalarSquare D B) :
    HasFiniteScalarSquare D (A+B) := …
```

**theorem** `F1Fecho.RegularScalarWeightDomain.HasFiniteScalarSquare.smul` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.smul  (c : ℂ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : HasFiniteScalarSquare D A) : HasFiniteScalarSquare D (c • A) := …
```

**def** `F1Fecho.RegularScalarWeightDomain.scalarWeightLeftIdeal`

> The actual n_ν domain inside the same regular core.

```lean
def scalarWeightLeftIdeal  :
    Submodule ℂ D.algebra.toStarSubalgebra where
  carrier := {A | HasFiniteScalarSquare D A.val}
  zero_mem' := HasFiniteScalarSquare.zero D 
  add_mem' := fun hA hB => HasFiniteScalarSquare.add D _ _ hA hB
  smul_mem' := fun c _ hA => HasFiniteScalarSquare.smul D c _ hA
```

**theorem** `F1Fecho.RegularScalarWeightDomain.finiteDualLeftIdeal_le_scalarWeight` (proof elided · prova elidida)

```lean
theorem finiteDualLeftIdeal_le_scalarWeight  :
    finiteIdeal D ≤ scalarWeightLeftIdeal D := …
```

**theorem** `F1Fecho.RegularScalarWeightDomain.scalarWeightLeftIdeal_left_mul` (proof elided · prova elidida)

```lean
theorem scalarWeightLeftIdeal_left_mul 
    (B A : D.algebra.toStarSubalgebra) (hA : A ∈ scalarWeightLeftIdeal D ) :
    B*A ∈ scalarWeightLeftIdeal D := …
```

### `TGLExt.F1Fecho394.RegularScalarWeightOrbitR1` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarWeightOrbitR1.lean)

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit_memLp` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_memLp 
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : HasFiniteScalarSquare D A) :
    MemLp (fun s : ℝ => dualAmbient s A D.vacuum) 2 := …
```

**def** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit`

> An orbit vector in a concrete Hilbert space. Completion of its range,
> the left representation and the Tomita operator are separate constructions.

```lean
def scalarWeightOrbit  (A : scalarWeightLeftIdeal D ) :
    RegularHilbert (RegularHilbert H) :=
  (Real.sqrt dualHaarFactor : ℝ) •
    (scalarWeightOrbit_memLp D A.val.val A.property).toLp
      (fun s : ℝ => dualAmbient s A.val.val D.vacuum)
```

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_norm_sq  (A : scalarWeightLeftIdeal D ) :
    ENNReal.ofReal (‖scalarWeightOrbit D A‖ ^ 2) =
      dualQuadraticIntegral (star A.val.val * A.val.val) D.vacuum := …
```

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit_ae` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_ae  (A : scalarWeightLeftIdeal D ) :
    (scalarWeightOrbit D A : ℝ → RegularHilbert H) =ᵐ[volume]
      fun s => (Real.sqrt dualHaarFactor : ℝ) • dualAmbient s A.val.val D.vacuum := …
```

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit_add` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_add  (A B : scalarWeightLeftIdeal D ) :
    scalarWeightOrbit D (A+B) = scalarWeightOrbit D A + scalarWeightOrbit D B := …
```

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit_smul` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_smul  (c : ℂ) (A : scalarWeightLeftIdeal D ) :
    scalarWeightOrbit D (c • A) = c • scalarWeightOrbit D A := …
```

**def** `F1Fecho.RegularScalarWeightOrbit.scalarWeightLinear`

```lean
def scalarWeightLinear  :
    scalarWeightLeftIdeal D →ₗ[ℂ] RegularHilbert (RegularHilbert H) where
  toFun := scalarWeightOrbit D 
  map_add' := scalarWeightOrbit_add D 
  map_smul' := scalarWeightOrbit_smul D
```

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit_zero_iff` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_zero_iff  (A : scalarWeightLeftIdeal D ) :
    scalarWeightOrbit D A = 0 ↔ A = 0 := …
```

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightLinear_injective` (proof elided · prova elidida)

```lean
theorem scalarWeightLinear_injective  :
    Function.Injective (scalarWeightLinear D ) := …
```

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_uniform  (A : finiteIdeal D) :
    scalarWeightOrbit D (Submodule.inclusion (finiteDualLeftIdeal_le_scalarWeight D ) A) =
      scalarGNSOrbit D A := …
```

**theorem** `F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit_norm_sq_real` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_norm_sq_real  (A : scalarWeightLeftIdeal D ) :
    ‖scalarWeightOrbit D A‖ ^ 2 = dualHaarFactor *
      ∫ s : ℝ, ‖dualAmbient s A.val.val D.vacuum‖ ^ 2 := …
```

### `TGLExt.F1Fecho394.RegularScalarWeightStarAlgebraR2` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularScalarWeightStarAlgebraR2.lean)

> The full finite-weight star algebra on an arbitrary regular scalar-weight context.
> The concrete Fock context is applied by the separate consumer.

**def** `F1Fecho.RegularScalarWeightStarAlgebra.scalarWeightStarCore`

> The algebraic full scalar-weight star core, n_ν ∩ n_ν*.

```lean
def scalarWeightStarCore  :
    NonUnitalStarSubalgebra ℂ D.algebra.toStarSubalgebra where …
```

### `TGLExt.F1Fecho394.RegularSemigroupClosureR3` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularSemigroupClosureR3.lean)

> A positive-energy one-parameter semigroup on a generating set determines
> its entire group on the closed complex span. Only the generators require a
> finite energy moment; continuity then supplies every vector in the closure.

**theorem** `F1Fecho.RegularCoefficient.negative_ray_implies_all_times` (proof elided · prova elidida)

```lean
theorem negative_ray_implies_all_times (a : Fin 4→ℝ)
    (ha : a∈forwardCone)
    (hb : ∀y,orbitPairing a (shellMomentum 0 y)≤2*shellEnergy y)
    (ξ ψ : H1) (hψ : EnergySquareProfile ψ)
    (hz : ∀t:ℝ,t<0→inner ℂ ξ (U1 (t • a) ψ)=0) :
    ∀t:ℝ,inner ℂ ξ (U1 (t • a) ψ)=0 := …
```

**def** `F1Fecho.RegularCoefficient.complexClosure`

```lean
def complexClosure (G:Set H1) : Submodule ℂ H1 := (Submodule.span ℂ G).topologicalClosure
```

**theorem** `F1Fecho.RegularCoefficient.group_mem_of_semiray` (proof elided · prova elidida)

```lean
theorem group_mem_of_semiray (G:Set H1) (a:Fin 4→ℝ) (ha:a∈forwardCone)
    (hb:∀y,orbitPairing a (shellMomentum 0 y)≤2*shellEnergy y)
    (hregular:∀ψ∈G,EnergySquareProfile ψ) (side:Bool)
    (hsemi:∀ψ∈G,∀t:ℝ,(if side then 0<t else t<0)→U1 (t • a) ψ∈complexClosure G)
    (t:ℝ) (v:H1) (hv:v∈complexClosure G) : U1 (t • a) v∈complexClosure G := …
```

### `TGLExt.F1Fecho394.RegularSpectralAdjunctionR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularSpectralAdjunctionR1.lean)

> Actual Fourier coefficients of finite adjunction pairs, in the existing
> regular representation. Both sides retain the base vacuum and its modular flow.

**theorem** `F1Fecho.RegularSpectralAdjunction.fibre_coefficient` (proof elided · prova elidida)

```lean
theorem fibre_coefficient (A:H→L[ℂ]H) (h:ℝ) (v:H) :
    fibre A (coefficient h v)=coefficient h (A v) := …
```

**theorem** `F1Fecho.RegularSpectralAdjunction.left_average_coefficient` (proof elided · prova elidida)

```lean
theorem left_average_coefficient (B:UnitaryFlow H) (Ω:H) (hΩ:∀t,B.U t Ω=Ω)
    (A:H→L[ℂ]H) (h:ℝ) (hh:0<h) :
    spectralCode ((h⁻¹:ℝ) • coefficient h (A Ω)) =ᵐ[volume] fun s=>
      (Real.sqrt dualHaarFactor:ℝ) • dualAmbient s
        (fibre A*RegularCoreAverage.regularAverage B h) (testVector Ω) := …
```

**theorem** `F1Fecho.RegularSpectralAdjunction.right_average_coefficient` (proof elided · prova elidida)

```lean
theorem right_average_coefficient (B:UnitaryFlow H) (Ω:H) (A:H→L[ℂ]H)
    (h:ℝ) (hh:0<h) :
    spectralCode ((h⁻¹:ℝ) • boostedCoefficient B h (A Ω)) =ᵐ[volume] fun s=>
      (Real.sqrt dualHaarFactor:ℝ) • dualAmbient s
        (RegularCoreAverage.regularAverage B h*fibre A) (testVector Ω) := …
```

**theorem** `F1Fecho.RegularSpectralAdjunction.adjoint_average_coefficient` (proof elided · prova elidida)

```lean
theorem adjoint_average_coefficient (B:UnitaryFlow H) (Ω:H) (A:H→L[ℂ]H)
    (h:ℝ) (hh:0<h) :
    spectralCode ((h⁻¹:ℝ) • CoefficientConjugation.reflection
      (CoefficientBoost.multiplier B (-1) (coefficient h (star A Ω)))) =ᵐ[volume]
      fun s=>(Real.sqrt dualHaarFactor:ℝ) • dualAmbient s
        (star (fibre A*RegularCoreAverage.regularAverage B h)) (testVector Ω) := …
```

### `TGLExt.F1Fecho394.RegularSpectralAverageR6` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularSpectralAverageR6.lean)

> Exact coefficient formula for finite regular averages. This discharges the
> Haar normalization by the existing vector-valued L1/L2 Fourier theorem.

**theorem** `F1Fecho.RegularSpectralAverage.normalizedFourier_toLp_ae` (proof elided · prova elidida)

```lean
theorem normalizedFourier_toLp_ae (f : ℝ → H) (hf1 : Integrable f) (hf2 : MemLp f 2) :
    normalizedFourier (hf2.toLp f) =ᵐ[volume] fun s : ℝ =>
      ((Real.sqrt (2*Real.pi))⁻¹ : ℝ) • (𝓕 f) (s/(2*Real.pi)) := …
```

**def** `F1Fecho.RegularSpectralAverage.coefficientMemLp`

```lean
def coefficientMemLp (h : ℝ) (Ω : H) :
    MemLp ((Set.Ioc 0 h).indicator (fun _ : ℝ => Ω)) 2 volume :=
  memLp_indicator_const 2 measurableSet_Ioc Ω (Or.inr (by simp [Real.volume_Ioc]))
```

**def** `F1Fecho.RegularSpectralAverage.coefficient`

```lean
def coefficient (h : ℝ) (Ω : H) : RegularHilbert H :=
  (coefficientMemLp h Ω).toLp ((Set.Ioc 0 h).indicator (fun _ : ℝ => Ω))
```

**theorem** `F1Fecho.RegularSpectralAverage.coefficient_ae` (proof elided · prova elidida)

```lean
theorem coefficient_ae (h : ℝ) (Ω : H) :
    coefficient h Ω =ᵐ[volume] (Set.Ioc 0 h).indicator (fun _ : ℝ => Ω) := …
```

**theorem** `F1Fecho.RegularSpectralAverage.regularUnitary_testVector` (proof elided · prova elidida)

```lean
theorem regularUnitary_testVector (B : UnitaryFlow H) (Ω : H)
    (hΩ : ∀ t, B.U t Ω=Ω) (t : ℝ) :
    F1Fecho.RegularCovariantCore.regularUnitary B t (testVector Ω) = shift t (testVector Ω) := …
```

**theorem** `F1Fecho.RegularSpectralAverage.code_coefficient` (proof elided · prova elidida)

```lean
theorem code_coefficient (B : UnitaryFlow H) (Ω : H)
    (hΩ : ∀ t, B.U t Ω=Ω) (h : ℝ) :
    RegularSpectralCode.code (coefficient h Ω) =
      (RegularCoreFiniteWeight.regularOrbitCut_memLp B h (testVector Ω) 2).toLp
        (RegularCoreFiniteWeight.regularOrbitCut B h (testVector Ω)) := …
```

**theorem** `F1Fecho.RegularSpectralAverage.spectralCode_average_ae` (proof elided · prova elidida)

```lean
theorem spectralCode_average_ae (B : UnitaryFlow H) (Ω : H)
    (hΩ : ∀ t, B.U t Ω=Ω) (h : ℝ) (hh : 0<h) :
    spectralCode ((h⁻¹ : ℝ) • coefficient h Ω) =ᵐ[volume] fun s : ℝ =>
      (Real.sqrt dualHaarFactor : ℝ) • dualAmbient s (RegularCoreAverage.regularAverage B h)
        (testVector Ω) := …
```

### `TGLExt.F1Fecho394.RegularSpectralBoostedAverageR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularSpectralBoostedAverageR2.lean)

> The Fourier coefficient of a regular average on an arbitrary base vector.
> The boost is retained pointwise; invariance of that vector is not assumed.

**def** `F1Fecho.RegularSpectralBoostedAverage.boostedCoefficient`

```lean
def boostedCoefficient (B : UnitaryFlow H) (h : ℝ) (v : H) : RegularHilbert H :=
  CoefficientBoost.unitary B 1 (coefficient h v)
```

**theorem** `F1Fecho.RegularSpectralBoostedAverage.boostedCoefficient_ae` (proof elided · prova elidida)

```lean
theorem boostedCoefficient_ae (B : UnitaryFlow H) (h : ℝ) (v : H) :
    boostedCoefficient B h v =ᵐ[volume] fun t =>
      (Set.Ioc 0 h).indicator (fun t => B.U t v) t := …
```

**theorem** `F1Fecho.RegularSpectralBoostedAverage.regularUnitary_testVector` (proof elided · prova elidida)

```lean
theorem regularUnitary_testVector (B : UnitaryFlow H) (v : H) (t : ℝ) :
    F1Fecho.RegularCovariantCore.regularUnitary B t (testVector v) =
      shift t (testVector (B.U t v)) := …
```

**theorem** `F1Fecho.RegularSpectralBoostedAverage.code_boostedCoefficient` (proof elided · prova elidida)

```lean
theorem code_boostedCoefficient (B : UnitaryFlow H) (h : ℝ) (v : H) :
    RegularSpectralCode.code (boostedCoefficient B h v) =
      (RegularCoreFiniteWeight.regularOrbitCut_memLp B h (testVector v) 2).toLp
        (RegularCoreFiniteWeight.regularOrbitCut B h (testVector v)) := …
```

**theorem** `F1Fecho.RegularSpectralBoostedAverage.spectralCode_boostedAverage_ae` (proof elided · prova elidida)

```lean
theorem spectralCode_boostedAverage_ae (B : UnitaryFlow H) (v : H)
    (h : ℝ) (hh : 0<h) :
    spectralCode ((h⁻¹ : ℝ) • boostedCoefficient B h v) =ᵐ[volume] fun s : ℝ =>
      (Real.sqrt dualHaarFactor : ℝ) • dualAmbient s
        (RegularCoreAverage.regularAverage B h) (testVector v) := …
```

### `TGLExt.F1Fecho394.RegularSpectralCodeR2` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularSpectralCodeR2.lean)

> Concrete norm-preserving regular spectral code. The range is not yet
> identified with the weight GNS completion, and no modular identification is assumed.

**def** `F1Fecho.RegularSpectralCode.testLp`

```lean
def testLp : RegularHilbert H →L[ℂ] RegularHilbert (RegularHilbert H) :=
  (testEmbeddingCLM (H := H)).compLpL 2 volume
```

**theorem** `F1Fecho.RegularSpectralCode.testLp_ae` (proof elided · prova elidida)

```lean
theorem testLp_ae (f : RegularHilbert H) :
    testLp f =ᵐ[volume] fun a : ℝ => testVector (f a) := …
```

**theorem** `F1Fecho.RegularSpectralCode.testLp_norm` (proof elided · prova elidida)

```lean
theorem testLp_norm (f : RegularHilbert H) : ‖testLp f‖ = ‖f‖ := …
```

**def** `F1Fecho.RegularSpectralCode.code`

```lean
def code : RegularHilbert H →L[ℂ] RegularHilbert (RegularHilbert H) :=
  (operatorFieldLift (shiftIntegralFamily (H := H))).comp testLp
```

**theorem** `F1Fecho.RegularSpectralCode.code_ae` (proof elided · prova elidida)

```lean
theorem code_ae (f : RegularHilbert H) :
    code f =ᵐ[volume] fun a : ℝ => shift a (testVector (f a)) := …
```

**theorem** `F1Fecho.RegularSpectralCode.code_norm` (proof elided · prova elidida)

```lean
theorem code_norm (f : RegularHilbert H) : ‖code f‖ = ‖f‖ := …
```

**def** `F1Fecho.RegularSpectralCode.codeIsometry`

```lean
def codeIsometry : RegularHilbert H →ₗᵢ[ℂ] RegularHilbert (RegularHilbert H) where
  toLinearMap := code.toLinearMap
  norm_map' := code_norm
```

**theorem** `F1Fecho.RegularSpectralCode.code_injective` (proof elided · prova elidida)

```lean
theorem code_injective : Function.Injective (code (H := H)) := …
```

**theorem** `F1Fecho.RegularSpectralCode.code_fibre` (proof elided · prova elidida)

```lean
theorem code_fibre (C : H →L[ℂ] H) (f : RegularHilbert H) :
    code (fibre C f) = fibre (fibre C) (code f) := …
```

