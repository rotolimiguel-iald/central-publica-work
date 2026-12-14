<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 96 of 138 · parte 96 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_095.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_097.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.MaxwellSmearingLinearR2` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellSmearingLinearR2.lean)

> Linearity of the explicit on-shell tensor-to-H1 map on its stated compact
> regular-chart test domain. Proof witnesses only certify support, not physics.

**theorem** `F1Fecho.MaxwellSmearing.coefficient_add` (proof elided · prova elidida)

```lean
theorem coefficient_add (f g : TestTensor) : coefficient (f+g)=coefficient f+coefficient g := …
```

**theorem** `F1Fecho.MaxwellSmearing.coefficient_smul` (proof elided · prova elidida)

```lean
theorem coefficient_smul (c : ℂ) (f : TestTensor) : coefficient (c • f)=c • coefficient f := …
```

**theorem** `F1Fecho.MaxwellSmearing.smear_add` (proof elided · prova elidida)

```lean
theorem smear_add (f g : TestTensor) (hf : ∀ y∈tsupport f,y.1≠0)
    (hg : ∀ y∈tsupport g,y.1≠0) (hfg : ∀ y∈tsupport (f+g),y.1≠0) :
    smear (f+g) hfg=smear f hf+smear g hg := …
```

**theorem** `F1Fecho.MaxwellSmearing.smear_smul` (proof elided · prova elidida)

```lean
theorem smear_smul (c : ℂ) (f : TestTensor) (hf : ∀ y∈tsupport f,y.1≠0)
    (hcf : ∀ y∈tsupport (c • f),y.1≠0) : smear (c • f) hcf=c • smear f hf := …
```

### `TGLExt.F1Fecho394.MaxwellStripCoefficientR5` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellStripCoefficientR5.lean)

> The strip coefficient uses the actual tensor entries and p-wedge-screen.
> Its real boundary is the existing global coefficient of physicalFourierCLM;
> its reflected lower boundary and analyticity are proved from real support.

**def** `F1Fecho.MaxwellStrip.componentProjection`

```lean
def componentProjection (μ ν : Fin 4) : TensorValue →L[ℂ] ℂ :=
  (ContinuousLinearMap.proj ν : (Fin 4 → ℂ) →L[ℂ] ℂ).comp
    (ContinuousLinearMap.proj μ : TensorValue →L[ℂ] (Fin 4 → ℂ))
```

**def** `F1Fecho.MaxwellStrip.componentTest`

```lean
def componentTest (f : SchwartzTensor) (μ ν : Fin 4) : 𝓢(Spacetime,ℂ) :=
  SchwartzMap.postcompCLM (componentProjection μ ν) f
```

**theorem** `F1Fecho.MaxwellStrip.componentTest_apply` (proof elided · prova elidida)

```lean
theorem componentTest_apply (f : SchwartzTensor) (μ ν : Fin 4) (x : Spacetime) :
    componentTest f μ ν x=f x μ ν := …
```

**theorem** `F1Fecho.MaxwellStrip.componentTest_real` (proof elided · prova elidida)

```lean
theorem componentTest_real (f : SchwartzTensor) (hf : IsRealTest f) (μ ν : Fin 4) :
    ∀ x,(componentTest f μ ν x).im=0 := …
```

**def** `F1Fecho.MaxwellStrip.supportedTensorRight`

```lean
def supportedTensorRight (f : SchwartzTensor) : Prop :=
  ∀ x ∈ Function.support (f : Spacetime → TensorValue), |x 0| < x 1
```

**theorem** `F1Fecho.MaxwellStrip.componentTest_supported` (proof elided · prova elidida)

```lean
theorem componentTest_supported (f : SchwartzTensor) (hf : supportedTensorRight f)
    (μ ν : Fin 4) : supportedRight (componentTest f μ ν) := …
```

**def** `F1Fecho.MaxwellStrip.maxwellLaplace`

```lean
def maxwellLaplace (q : Fin 2 → ℝ) (f : SchwartzTensor) (j : Fin 2) (z : ℂ) : ℂ :=
  (1/2:ℂ)*∑ μ,∑ ν,analyticStrength q j μ ν z *
    scalarLaplace (transverseMass 0 q) (q 0) (q 1) (componentTest f μ ν) z
```

**theorem** `F1Fecho.MaxwellStrip.componentLaplace_real` (proof elided · prova elidida)

```lean
theorem componentLaplace_real (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (f : SchwartzTensor) (μ ν : Fin 4) :
    scalarLaplace (transverseMass 0 y.1) (y.1 0) (y.1 1) (componentTest f μ ν) y.2 =
      physicalFourierCLM f (shellEmbedding (rapidityChart 0 y)) μ ν := …
```

**theorem** `F1Fecho.MaxwellStrip.maxwellLaplace_real` (proof elided · prova elidida)

```lean
theorem maxwellLaplace_real (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (f : SchwartzTensor) (j : Fin 2) :
    maxwellLaplace y.1 f j y.2=globalCoefficient (physicalFourierCLM f) (rapidityChart 0 y) j := …
```

**theorem** `F1Fecho.MaxwellStrip.maxwellLaplace_differentiable` (proof elided · prova elidida)

```lean
theorem maxwellLaplace_differentiable (q : Fin 2 → ℝ) (f : SchwartzTensor)
    (hf : supportedTensorRight f) (j : Fin 2) :
    DifferentiableOn ℂ (maxwellLaplace q f j) lowerOpenStrip := …
```

**theorem** `F1Fecho.MaxwellStrip.maxwellLaplace_continuous` (proof elided · prova elidida)

```lean
theorem maxwellLaplace_continuous (q : Fin 2 → ℝ) (f : SchwartzTensor)
    (hf : supportedTensorRight f) (j : Fin 2) :
    ContinuousOn (maxwellLaplace q f j) lowerClosedStrip := …
```

**theorem** `F1Fecho.MaxwellStrip.maxwellLaplace_lower_real` (proof elided · prova elidida)

```lean
theorem maxwellLaplace_lower_real (q : Fin 2 → ℝ) (hq : q ≠ 0) (f : SchwartzTensor)
    (hf : IsRealTest f) (j : Fin 2) (r : ℝ) :
    maxwellLaplace q f j ((r:ℂ)-Complex.I*Real.pi)=star (maxwellLaplace (-q) f j r) := …
```

### `TGLExt.F1Fecho394.MaxwellVectorBalanceR1` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellVectorBalanceR1.lean)

> The scalar component contour result is assembled into the actual two-screen
> Hilbert fiber. L1 is proved componentwise, not added as a physical hypothesis.

**def** `F1Fecho.MaxwellStrip.regularizedVector`

```lean
def regularizedVector (b : ℝ) (q : Fin 2 → ℝ) (f : SchwartzTensor) (r : ℝ) : Fib :=
  WithLp.toLp 2 (fun j => regularizedMaxwell b q f j r)
```

**theorem** `F1Fecho.MaxwellStrip.regularizedVector_real` (proof elided · prova elidida)

```lean
theorem regularizedVector_real (b : ℝ) (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (f : SchwartzTensor) : regularizedVector b y.1 f y.2=
      lowerGaussian b y.2 • globalCoefficient (physicalFourierCLM f) (rapidityChart 0 y) := …
```

**theorem** `F1Fecho.MaxwellStrip.regularizedVector_integrable` (proof elided · prova elidida)

```lean
theorem regularizedVector_integrable (b : ℝ) (hb : 0 < b)
    (q : Fin 2 → ℝ) (f : SchwartzTensor) (hf : supportedTensorRight f) :
    Integrable (regularizedVector b q f) := …
```

**theorem** `F1Fecho.MaxwellStrip.regularizedVector_fourier_component` (proof elided · prova elidida)

```lean
theorem regularizedVector_fourier_component (b : ℝ) (hb : 0 < b)
    (q : Fin 2 → ℝ) (f : SchwartzTensor) (hf : supportedTensorRight f)
    (j : Fin 2) (p : ℝ) :
    (𝓕 (regularizedVector b q f) p) j=𝓕 (regularizedMaxwell b q f j) p := …
```

**theorem** `F1Fecho.MaxwellStrip.maxwell_vector_fourier_balance` (proof elided · prova elidida)

```lean
theorem maxwell_vector_fourier_balance (b : ℝ) (hb : 0 < b) (q : Fin 2 → ℝ)
    (hq : q ≠ 0) (f : SchwartzTensor) (hf : supportedTensorRight f)
    (hr : IsRealTest f) (p : ℝ) :
    (Real.exp (2*Real.pi^2*p):ℂ) • 𝓕 (regularizedVector b q f) p=
      fiberJ (𝓕 (regularizedVector b (-q) f) (-p)) := …
```

### `TGLExt.F1Fecho394.MinkowskiSchwartzFourierR4` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MinkowskiSchwartzFourierR4.lean)

> Explicit Fourier convention: mathlib uses exp(-2*pi*i*EuclideanInner).
> The spatial metric flip therefore gives exp(-2*pi*i*(p0*x0-p_spatial*x_spatial)).
> No identification of dimensionful momentum with angular frequency is assumed.

**def** `F1Fecho.MaxwellGlobal.metricFlip`

```lean
def metricFlip : Spacetime ≃ₗᵢ[ℝ] Spacetime :=
  LinearIsometryEquiv.piLpCongrRight 2 (fun i : Fin 4 =>
    if i=0 then LinearIsometryEquiv.refl ℝ ℝ else LinearIsometryEquiv.neg ℝ)
```

**theorem** `F1Fecho.MaxwellGlobal.metricFlip_apply` (proof elided · prova elidida)

```lean
theorem metricFlip_apply (p : Spacetime) (i : Fin 4) :
    metricFlip p i=if i=0 then p i else -p i := …
```

**theorem** `F1Fecho.MaxwellGlobal.metricFlip_involutive` (proof elided · prova elidida)

```lean
theorem metricFlip_involutive : Function.Involutive metricFlip := …
```

**theorem** `F1Fecho.MaxwellGlobal.metricFlip_inner` (proof elided · prova elidida)

```lean
theorem metricFlip_inner (p x : Spacetime) :
    inner ℝ (metricFlip p) x=p 0*x 0-p 1*x 1-p 2*x 2-p 3*x 3 := …
```

**def** `F1Fecho.MaxwellGlobal.minkowskiFourier`

```lean
def minkowskiFourier (f : SchwartzTensor) : SchwartzTensor :=
  SchwartzMap.compCLMOfContinuousLinearEquiv ℂ metricFlip.toContinuousLinearEquiv (𝓕 f)
```

**theorem** `F1Fecho.MaxwellGlobal.minkowskiFourier_apply` (proof elided · prova elidida)

```lean
theorem minkowskiFourier_apply (f : SchwartzTensor) (p : Spacetime) :
    minkowskiFourier f p=(𝓕 f) (metricFlip p) := …
```

**theorem** `F1Fecho.MaxwellGlobal.minkowskiFourier_add` (proof elided · prova elidida)

```lean
theorem minkowskiFourier_add (f g : SchwartzTensor) :
    minkowskiFourier (f+g)=minkowskiFourier f+minkowskiFourier g := …
```

**theorem** `F1Fecho.MaxwellGlobal.minkowskiFourier_smul` (proof elided · prova elidida)

```lean
theorem minkowskiFourier_smul (c : ℂ) (f : SchwartzTensor) :
    minkowskiFourier (c•f)=c•minkowskiFourier f := …
```

**theorem** `F1Fecho.MaxwellGlobal.minkowskiFourier_surjective` (proof elided · prova elidida)

```lean
theorem minkowskiFourier_surjective : Function.Surjective minkowskiFourier := …
```

### `TGLExt.F1Fecho394.ModularTransportTargetR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ModularTransportTargetR1.lean)

> Transport identities with a named target operator. Rewriting occurs before
> the concrete Fock representation is substituted, avoiding expansion of its type.
> All graph and resolvent equalities remain explicit premises of these helpers.

**theorem** `F1Fecho.ModularTransportTarget.graph_image` (proof elided · prova elidida)

```lean
theorem graph_image (V : H ≃ₗᵢ[ℂ] E) (S : Set (H × H)) (T : Set (E × E))
    (h : ∀ x y, (V x,V y) ∈ T ↔ (x,y) ∈ S) :
    (V.toHomeomorph.prodCongr V.toHomeomorph) '' S = T := …
```

**theorem** `F1Fecho.ModularTransportTarget.transported_eq` (proof elided · prova elidida)

```lean
theorem transported_eq (V : H ≃ₗᵢ[ℂ] E) (R : H →L[ℂ] H) (T : E →L[ℂ] E)
    (h : ∀ x, V (R x) = T (V x)) : transported V R = T := …
```

**theorem** `F1Fecho.ModularTransportTarget.imaginary_target` (proof elided · prova elidida)

```lean
theorem imaginary_target (V : H ≃ₗᵢ[ℂ] E) (R : H →L[ℂ] H) (T : E →L[ℂ] E)
    (hR : 0 ≤ R) (hR1 : R ≤ 1) (hRi : Function.Injective R)
    (hRj : Function.Injective (1-R : H→L[ℂ]H))
    (hT : 0 ≤ T) (hT1 : T ≤ 1) (hTi : Function.Injective T)
    (hTj : Function.Injective (1-T : E→L[ℂ]E))
    (he : transported V R = T) (t : ℝ) (x : H) :
    V (resolventImaginaryPower R hR hR1 hRi hRj t x) =
      resolventImaginaryPower T hT hT1 hTi hTj t (V x) := …
```

**theorem** `F1Fecho.ModularTransportTarget.root_target` (proof elided · prova elidida)

```lean
theorem root_target (V : H ≃ₗᵢ[ℂ] E) (R : H →L[ℂ] H) (T : E →L[ℂ] E)
    (hR : 0 ≤ R) (hR1 : R ≤ 1) (hRi : Function.Injective R)
    (hT : 0 ≤ T) (hTi : Function.Injective T)
    (he : transported V R = T) (x y : H) :
    (V x,V y) ∈ (resolventSquareRoot T hT hTi).graph ↔
      (x,y) ∈ (resolventSquareRoot R hR hRi).graph := …
```

### `TGLExt.F1Fecho394.NullFrameDetRootR4` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/NullFrameDetRootR4.lean)

> The actual O16 null frame has fixed orientation. This auxiliary lemma
> does not postulate a Lorentz screen orientation.

**def** `F1Fecho.ScreenOrientation.nullFrame`

```lean
def nullFrame (y : MomentumCoordinates) : Matrix (Fin 4) (Fin 4) ℝ :=
  fun i j => ![shellMomentum 0 (rapidityChart 0 y), nullCompanion y,
    screenOne y, screenTwo y] j i
```

**theorem** `F1Fecho.ScreenOrientation.nullFrame_det` (proof elided · prova elidida)

```lean
theorem nullFrame_det (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    (nullFrame y).det = 1 := …
```

### `TGLExt.F1Fecho394.PartialFourierRepresentativeR4` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PartialFourierRepresentativeR4.lean)

> Pointwise representatives of the actual partialTransform L2 Fourier transform.
> The section L1 hypothesis is explicit. L2 and the interchanging of Fubini and
> Fourier are consequences of the already constructed unitary maps.

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ E := InnerProductSpace.complexToReal
```

**def** `F1Fecho.PartialFourierRepresentative.partialTransform`

```lean
def partialTransform (f : Lp E 2 (μ.prod (volume : Measure ℝ))) :
    Lp E 2 (μ.prod (volume : Measure ℝ)) :=
  (F1Rede.fubiniL2Equiv (𝕜:=ℂ)).symm
    (outerFourier μ (F1Rede.fubiniL2Equiv (𝕜:=ℂ) f))
```

**theorem** `F1Fecho.PartialFourierRepresentative.partial_section_fourier_ae` (proof elided · prova elidida)

```lean
theorem partial_section_fourier_ae (f : Lp E 2 (μ.prod (volume : Measure ℝ)))
    (hf : ∀ᵐ x ∂μ, Integrable (fun r : ℝ => f (x,r))) :
    ∀ᵐ x ∂μ, (fun p : ℝ => partialTransform μ f (x,p)) =ᵐ[volume]
      𝓕 (fun r : ℝ => f (x,r)) := …
```

### `TGLExt.F1Fecho394.PartialFourierWeightedGraphR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PartialFourierWeightedGraphR2.lean)

> Transfer of a genuine section Fourier identity to the actual L2 multiplier
> graph. Both vectors are already L2; section integrability is explicit. No
> weighted-domain assertion is assumed in the conclusion.

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ E := InnerProductSpace.complexToReal
```

**theorem** `F1Fecho.PartialFourierRepresentative.curry_weighted_ae` (proof elided · prova elidida)

```lean
theorem curry_weighted_ae (f g : Lp E 2 (μ.prod (volume : Measure ℝ)))
    (w : ℝ → ℂ)
    (hfg : g =ᵐ[μ.prod volume] fun z => w z.2 • f z) :
    (F1Rede.fubiniL2Equiv (𝕜:=ℂ) g : ℝ → Lp E 2 μ) =ᵐ[volume]
      fun p => w p • F1Rede.fubiniL2Equiv (𝕜:=ℂ) f p := …
```

**theorem** `F1Fecho.PartialFourierRepresentative.partial_weighted_graph` (proof elided · prova elidida)

```lean
theorem partial_weighted_graph
    (f g : Lp E 2 (μ.prod (volume : Measure ℝ)))
    (hf : ∀ᵐ x ∂μ, Integrable (fun r : ℝ => f (x,r)))
    (hg : ∀ᵐ x ∂μ, Integrable (fun r : ℝ => g (x,r)))
    (w : ℝ → ℂ) (hw : Continuous w)
    (hbalance : ∀ᵐ x ∂μ, ∀ᵐ p ∂(volume : Measure ℝ),
      𝓕 (fun r : ℝ => g (x,r)) p = w p • 𝓕 (fun r : ℝ => f (x,r)) p) :
    (outerFourier μ (F1Rede.fubiniL2Equiv (𝕜:=ℂ) g) : ℝ → Lp E 2 μ) =ᵐ[volume]
      fun p => w p • outerFourier μ (F1Rede.fubiniL2Equiv (𝕜:=ℂ) f) p := …
```

### `TGLExt.F1Fecho394.PhysicalCanonicalNetCompleteR1` · v406 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalCanonicalNetCompleteR1.lean)

> Additive composition of existing candidates. Fixes namespace and coordinate
> elaboration only; no locality, standardness, or nonzero premise is added.
> This constructs the free Maxwell net in Minkowski spacetime. It does not
> construct a device reduction, curved H3, a trace, or a stress-energy charge.

**theorem** `F1Fecho.MaxwellLocalization.physicalFrameRight_open` (proof elided · prova elidida)

```lean
theorem physicalFrameRight_open (L : generatedLorentz) (a : Spacetime) :
    IsOpen (physicalFrameRegion L a physicalRightWedge) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalFrameLeft_open` (proof elided · prova elidida)

```lean
theorem physicalFrameLeft_open (L : generatedLorentz) (a : Spacetime) :
    IsOpen (physicalFrameRegion L a physicalLeftWedge) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_frame_test_pair_zero` (proof elided · prova elidida)

```lean
theorem physical_frame_test_pair_zero (L : generatedLorentz) (a : Spacetime) :
    TestPairZero physicalTestPairing (physicalFrameRegion L a physicalRightWedge)
      (physicalFrameRegion L a physicalLeftWedge) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_compact_spacelike_zero` (proof elided · prova elidida)

```lean
theorem physical_compact_spacelike_zero (f g : SchwartzTensor)
    (hfr : IsRealTest f) (hgr : IsRealTest g)
    (hfc : HasCompactSupport (f : Spacetime → TensorValue))
    (hgc : HasCompactSupport (g : Spacetime → TensorValue))
    (hsep : ∀ x ∈ tsupport (f : Spacetime → TensorValue),
      ∀ y ∈ tsupport (g : Spacetime → TensorValue),
      minkowskiSq (fun i => x i-y i) < 0) :
    (inner ℂ (circularSmear f) (circularSmear g)).im = 0 := …
```

**def** `F1Fecho.MaxwellLocalization.inwardWedgeShift`

```lean
def inwardWedgeShift (e : ℝ) : Spacetime := coordinateEquiv.symm (fun i => if i=1 then e else 0)
```

**theorem** `F1Fecho.MaxwellLocalization.inwardWedgeShift_apply` (proof elided · prova elidida)

```lean
@[simp] theorem inwardWedgeShift_apply (e : ℝ) (i : Fin 4) :
    inwardWedgeShift e i = if i=1 then e else 0 := …
```

**theorem** `F1Fecho.MaxwellLocalization.inwardWedgeShift_zero` (proof elided · prova elidida)

```lean
theorem inwardWedgeShift_zero : inwardWedgeShift 0=0 := …
```

**theorem** `F1Fecho.MaxwellLocalization.cutoff_wedge_support` (proof elided · prova elidida)

```lean
theorem cutoff_wedge_support (s : ℝ) (f : SchwartzTensor)
    (hs : Function.support (f : Spacetime → TensorValue) ⊆ physicalRightWedge) :
    Function.support (SchwartzCutoff.cutoff s f : Spacetime → TensorValue) ⊆ physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.shifted_compact_wedge_tsupport` (proof elided · prova elidida)

```lean
theorem shifted_compact_wedge_tsupport (e : ℝ) (he : 0<e) (f : SchwartzTensor)
    (hs : Function.support (f : Spacetime → TensorValue) ⊆ physicalRightWedge) :
    tsupport (translateTest (inwardWedgeShift e) f : Spacetime → TensorValue) ⊆ physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.shifted_wedge_smear_mem_compact` (proof elided · prova elidida)

```lean
theorem shifted_wedge_smear_mem_compact (e : ℝ) (he : 0<e) (f : SchwartzTensor)
    (hr : IsRealTest f)
    (hs : Function.support (f : Spacetime → TensorValue) ⊆ physicalRightWedge) :
    U1 (fun i => inwardWedgeShift e i) (circularSmear f) ∈ compactLocalized physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.wedge_smear_mem_compact` (proof elided · prova elidida)

```lean
theorem wedge_smear_mem_compact (f : SchwartzTensor) (hr : IsRealTest f)
    (hs : Function.support (f : Spacetime → TensorValue) ⊆ physicalRightWedge) :
    circularSmear f ∈ compactLocalized physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_rightWedge_eq` (proof elided · prova elidida)

```lean
theorem compactLocalized_rightWedge_eq :
    compactLocalized physicalRightWedge=localized physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_locality` (proof elided · prova elidida)

```lean
theorem compactLocalized_locality (O P : Set Spacetime)
    (hsep : ∀ x ∈ O, ∀ y ∈ P, minkowskiSq (fun i => x i-y i)<0)
    (u v : H1) (hu : u ∈ compactLocalized O) (hv : v ∈ compactLocalized P) :
    (inner ℂ u v).im=0 := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactPhysicalNet_local` (proof elided · prova elidida)

```lean
theorem compactPhysicalNet_local (O P : Set (Fin 4 → ℝ)) (hsep : SpacelikeSep O P) :
    ∀ f ∈ compactPhysicalNet O, ∀ g ∈ compactPhysicalNet P, (inner ℂ f g).im=0 := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactPhysicalNet_wedge_glue` (proof elided · prova elidida)

```lean
theorem compactPhysicalNet_wedge_glue :
    compactPhysicalNet rightWedge=KWR.toClosedSubmodule.toSubmodule := …
```

**def** `F1Fecho.MaxwellLocalization.physicalCanonicalNet`

```lean
def physicalCanonicalNet : CanonicalNetInput where
  toLightNetData :=
    { helicity := 1
      helicity_light := Or.inl rfl
      K := compactPhysicalNet
      K_mono := compactPhysicalNet_mono
      K_local := compactPhysicalNet_local
      K_translate := compactPhysicalNet_translate
      K_boost := compactPhysicalNet_boost }
  wedge_glue := compactPhysicalNet_wedge_glue
```

**theorem** `F1Fecho.MaxwellLocalization.physical_light_net_inhabited` (proof elided · prova elidida)

```lean
theorem physical_light_net_inhabited : Nonempty TGLExt.QGSolution.LightNetData := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_canonical_net_nonzero` (proof elided · prova elidida)

```lean
theorem physical_canonical_net_nonzero :
    ∃ v : H1, v ∈ physicalCanonicalNet.K rightWedge ∧ v≠0 := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_canonical_net_zero_refused` (proof elided · prova elidida)

```lean
theorem physical_canonical_net_zero_refused : physicalCanonicalNet.K rightWedge≠⊥ := …
```

### `TGLExt.F1Fecho394.PhysicalCanonicalWedgeEqualityR3` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalCanonicalWedgeEqualityR3.lean)

> Final physical right-wedge consumer. Global density is supplied by the
> explicit Maxwell dual tensor and compact off-axis profiles, not assumed.
> This identifies the actual supported-test subspace with canonical KWR on
> the same H1. Causal locality for arbitrary regions remains a separate theorem.

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_denseRange` (proof elided · prova elidida)

```lean
theorem circularSmear_denseRange : DenseRange circularSmear := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_right_wedge_complex_dense` (proof elided · prova elidida)

```lean
theorem physical_right_wedge_complex_dense :
    (Submodule.span ℂ (localized physicalRightWedge:Set H1)).topologicalClosure=⊤ := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_right_wedge_eq_KWR` (proof elided · prova elidida)

```lean
theorem physical_right_wedge_eq_KWR :
    localized physicalRightWedge=KWR.toClosedSubmodule.toSubmodule := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalNet_wedge_glue` (proof elided · prova elidida)

```lean
theorem physicalNet_wedge_glue :
    physicalNet TGL.SpecificAQFT.rightWedge=KWR.toClosedSubmodule.toSubmodule := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_right_wedge_nonzero` (proof elided · prova elidida)

```lean
theorem physical_right_wedge_nonzero :
    ∃ v:H1,v∈localized physicalRightWedge ∧ v≠0 := …
```

### `TGLExt.F1Fecho394.PhysicalCircularRapidityR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalCircularRapidityR1.lean)

> Actual almost-everywhere rapidity formula for the physical Maxwell map
> after the fixed circular change of basis.

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_ae` (proof elided · prova elidida)

```lean
theorem circularSmear_ae (f : SchwartzTensor) :
    circularSmear f =ᵐ[orbitalMeasure 0] fun p =>
      circularFiber.symm (globalCoefficient (physicalFourierCLM f) p) := …
```

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_rapidity_ae` (proof elided · prova elidida)

```lean
theorem circularSmear_rapidity_ae (f : SchwartzTensor) :
    toRapidity (circularSmear f) =ᵐ[momentumMeasure] fun y =>
      circularFiber.symm (globalCoefficient (physicalFourierCLM f) (rapidityChart 0 y)) := …
```

### `TGLExt.F1Fecho394.PhysicalCompactNetCovarianceR1` · v406 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalCompactNetCovarianceR1.lean)

> The compact-test Maxwell region net on the SAME H1 and smearing map.
> It is kept distinct from the earlier all-Schwartz-support net. This module
> proves isotony and covariance only. Its right-wedge equality and causal
> locality require their own consumers; neither is supplied as an input here.

**def** `F1Fecho.MaxwellLocalization.compactSupportedGenerators`

```lean
def compactSupportedGenerators (O : Set Spacetime) : Set H1 :=
  {v | ∃ f : SchwartzTensor, IsRealTest f ∧
    HasCompactSupport (f : Spacetime → TensorValue) ∧
    tsupport (f : Spacetime → TensorValue) ⊆ O ∧ circularSmear f=v}
```

**def** `F1Fecho.MaxwellLocalization.compactLocalized`

```lean
def compactLocalized (O : Set Spacetime) : Submodule ℝ H1 :=
  (Submodule.span ℝ (compactSupportedGenerators O)).topologicalClosure
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_closed` (proof elided · prova elidida)

```lean
theorem compactLocalized_closed (O : Set Spacetime) :
    IsClosed (compactLocalized O : Set H1) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_mono` (proof elided · prova elidida)

```lean
theorem compactLocalized_mono {O P : Set Spacetime} (h : O ⊆ P) :
    compactLocalized O ≤ compactLocalized P := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_le_localized` (proof elided · prova elidida)

```lean
theorem compactLocalized_le_localized (O : Set Spacetime) :
    compactLocalized O ≤ localized O := …
```

**def** `F1Fecho.MaxwellLocalization.testSubtractHomeomorph`

```lean
def testSubtractHomeomorph (a : Spacetime) : Spacetime ≃ₜ Spacetime where
  toFun x := x-a
  invFun x := x+a
  left_inv x := sub_add_cancel x a
  right_inv x := add_sub_cancel_right x a
  continuous_toFun := continuous_id.sub continuous_const
  continuous_invFun := continuous_id.add continuous_const
```

**theorem** `F1Fecho.MaxwellLocalization.translateTest_compact` (proof elided · prova elidida)

```lean
theorem translateTest_compact (a : Spacetime) (f : SchwartzTensor)
    (hc : HasCompactSupport (f : Spacetime → TensorValue)) :
    HasCompactSupport (translateTest a f : Spacetime → TensorValue) := …
```

**theorem** `F1Fecho.MaxwellLocalization.translateTest_tsupport` (proof elided · prova elidida)

```lean
theorem translateTest_tsupport (a : Spacetime) (f : SchwartzTensor) :
    tsupport (translateTest a f : Spacetime → TensorValue) =
      translateRegion a (tsupport (f : Spacetime → TensorValue)) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compact_translated_generator` (proof elided · prova elidida)

```lean
theorem compact_translated_generator (a : Spacetime) (O : Set Spacetime) (v : H1)
    (hv : v ∈ compactSupportedGenerators O) :
    U1 (fun i => a i) v ∈ compactSupportedGenerators (translateRegion a O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_translate` (proof elided · prova elidida)

```lean
theorem compactLocalized_translate (a : Spacetime) (O : Set Spacetime) (v : H1)
    (hv : v ∈ compactLocalized O) :
    U1 (fun i => a i) v ∈ compactLocalized (translateRegion a O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_translate_iff` (proof elided · prova elidida)

```lean
theorem compactLocalized_translate_iff (a : Spacetime) (O : Set Spacetime) (v : H1) :
    v ∈ compactLocalized O ↔ U1 (fun i => a i) v ∈ compactLocalized (translateRegion a O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.transform_tsupport` (proof elided · prova elidida)

```lean
theorem transform_tsupport (L : TGLExt.LorentzGrp) (f : SchwartzTensor) :
    tsupport (transform L f : Spacetime → TensorValue) ⊆
      action L '' tsupport (f : Spacetime → TensorValue) := …
```

**theorem** `F1Fecho.MaxwellLocalization.transform_compact` (proof elided · prova elidida)

```lean
theorem transform_compact (L : TGLExt.LorentzGrp) (f : SchwartzTensor)
    (hc : HasCompactSupport (f : Spacetime → TensorValue)) :
    HasCompactSupport (transform L f : Spacetime → TensorValue) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compact_lorentz_generator` (proof elided · prova elidida)

```lean
theorem compact_lorentz_generator (L : generatedLorentz) (O : Set Spacetime) (v : H1)
    (hv : v ∈ compactSupportedGenerators O) :
    helicityUnitary L v ∈ compactSupportedGenerators (lorentzRegion L O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_lorentz` (proof elided · prova elidida)

```lean
theorem compactLocalized_lorentz (L : generatedLorentz) (O : Set Spacetime) (v : H1)
    (hv : v ∈ compactLocalized O) :
    helicityUnitary L v ∈ compactLocalized (lorentzRegion L O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_lorentz_iff` (proof elided · prova elidida)

```lean
theorem compactLocalized_lorentz_iff (L : generatedLorentz) (O : Set Spacetime) (v : H1) :
    v ∈ compactLocalized O ↔ helicityUnitary L v ∈ compactLocalized (lorentzRegion L O) := …
```

### `TGLExt.F1Fecho394.PhysicalCompactNetGeometryR1` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalCompactNetGeometryR1.lean)

> Exact coordinate adapter and boost covariance for the compact-test
> Maxwell net. The existing all-Schwartz coordinate net remains untouched.

**theorem** `F1Fecho.MaxwellLocalization.compactLocalized_boost_iff` (proof elided · prova elidida)

```lean
theorem compactLocalized_boost_iff (s : ℝ) (O : Set Spacetime) (v : H1) :
    v ∈ compactLocalized O ↔ B0 s v ∈ compactLocalized (boostRegion s O) := …
```

**def** `F1Fecho.MaxwellLocalization.compactPhysicalNet`

```lean
def compactPhysicalNet (O : Set (Fin 4 → ℝ)) : Submodule ℝ H1 :=
  compactLocalized (coordinateRegion O)
```

**theorem** `F1Fecho.MaxwellLocalization.compactPhysicalNet_mono` (proof elided · prova elidida)

```lean
theorem compactPhysicalNet_mono (O P : Set (Fin 4 → ℝ)) (h : O ⊆ P) :
    compactPhysicalNet O ≤ compactPhysicalNet P := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactPhysicalNet_translate` (proof elided · prova elidida)

```lean
theorem compactPhysicalNet_translate (a : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) (f : H1) :
    f ∈ compactPhysicalNet O ↔ U1 a f ∈ compactPhysicalNet (TGL.SpecificAQFT.translate a O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactPhysicalNet_boost` (proof elided · prova elidida)

```lean
theorem compactPhysicalNet_boost (s : ℝ) (O : Set (Fin 4 → ℝ)) (f : H1) :
    f ∈ compactPhysicalNet O ↔ B0 s f ∈ compactPhysicalNet (wedgeBoostMap s '' O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.compactPhysicalNet_rightWedge` (proof elided · prova elidida)

```lean
theorem compactPhysicalNet_rightWedge :
    compactPhysicalNet TGL.SpecificAQFT.rightWedge=compactLocalized physicalRightWedge := …
```

### `TGLExt.F1Fecho394.PhysicalCompactPairLocalityR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalCompactPairLocalityR1.lean)

> Local vanishing of a real bilinear pairing extends over two compact
> Maxwell test supports by finite real smooth partitions. Local vanishing is
> an explicit premise here, to be supplied by physical opposite wedges.

**def** `F1Fecho.MaxwellGlobal.TestPairZero`

```lean
def TestPairZero (B : SchwartzTensor →ₗ[ℝ] SchwartzTensor →ₗ[ℝ] ℝ)
    (U V : Set Spacetime) : Prop :=
  ∀ f g, IsRealTest f → IsRealTest g →
    support (f : Spacetime → TensorValue) ⊆ U →
    support (g : Spacetime → TensorValue) ⊆ V → B f g = 0
```

**theorem** `F1Fecho.MaxwellGlobal.compact_pair_zero` (proof elided · prova elidida)

```lean
theorem compact_pair_zero (B : SchwartzTensor →ₗ[ℝ] SchwartzTensor →ₗ[ℝ] ℝ)
    (f g : SchwartzTensor) (hfr : IsRealTest f) (hgr : IsRealTest g)
    (hfc : HasCompactSupport (f : Spacetime → TensorValue))
    (hgc : HasCompactSupport (g : Spacetime → TensorValue))
    (hloc : ∀ (x : tsupport (f : Spacetime → TensorValue))
      (y : tsupport (g : Spacetime → TensorValue)), ∃ U V : Set Spacetime,
      IsOpen U ∧ IsOpen V ∧ x.val ∈ U ∧ y.val ∈ V ∧ TestPairZero B U V) :
    B f g = 0 := …
```

### `TGLExt.F1Fecho394.PhysicalCompactPartitionR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalCompactPartitionR1.lean)

> The finite smooth decomposition preserves the actual real Maxwell test
> condition. No causal commutation or domain equality is assumed.

**theorem** `F1Fecho.MaxwellGlobal.real_compact_partition` (proof elided · prova elidida)

```lean
theorem real_compact_partition (f : SchwartzTensor) (hr : IsRealTest f)
    (hf : HasCompactSupport (f : Spacetime → TensorValue))
    (U : ι → Set Spacetime) (ho : ∀ i, IsOpen (U i))
    (hcover : tsupport (f : Spacetime → TensorValue) ⊆ ⋃ i, U i) :
    ∃ parts : ι → SchwartzTensor, (∑ i, parts i) = f ∧
      ∀ i, IsRealTest (parts i) ∧ HasCompactSupport (parts i : Spacetime → TensorValue) ∧
        support (parts i : Spacetime → TensorValue) ⊆ U i ∩ support (f : Spacetime → TensorValue) := …
```

### `TGLExt.F1Fecho394.PhysicalFockNetRealizationR2` · v406 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalFockNetRealizationR2.lean)

> Actual Weyl field net on the compact Maxwell one-particle net, with the
> same bosonic Fock, vacuum, antiunitary and modular boost. Every field below
> is supplied by an existing construction; no trace/PF premise is used.
> This is the R6 component, not a whole FockCertificate, a device reduction,
> a curved H3 derivation, or a physical confirmation.

**def** `F1Fecho.PhysicalFockNet.net`

```lean
def net (O : Set (Fin 4 → ℝ)) : VonNeumannAlgebra F :=
  FieldWeyl.R (physicalCanonicalNet.K O)
```

**theorem** `F1Fecho.PhysicalFockNet.net_mono` (proof elided · prova elidida)

```lean
theorem net_mono (O P : Set (Fin 4 → ℝ)) (h : O ⊆ P) :
    (net O : Set (F →L[ℂ] F)) ⊆ net P := …
```

**theorem** `F1Fecho.PhysicalFockNet.net_local` (proof elided · prova elidida)

```lean
theorem net_local (O P : Set (Fin 4 → ℝ)) (h : SpacelikeSep O P) :
    ∀ A ∈ net O, ∀ B ∈ net P, Commute A B := …
```

**theorem** `F1Fecho.PhysicalFockNet.net_wedge_eq` (proof elided · prova elidida)

```lean
theorem net_wedge_eq :
    net rightWedge = FieldWeyl.R KWR.toClosedSubmodule.toSubmodule := …
```

**theorem** `F1Fecho.PhysicalFockNet.weyl_ccr` (proof elided · prova elidida)

```lean
theorem weyl_ccr (f g : H1) :
    FieldWeyl.W f * FieldWeyl.W g =
      F1Fecho.WeylCoefficients.phase f g • FieldWeyl.W (f+g) := …
```

**theorem** `F1Fecho.PhysicalFockNet.weyl_generator_mem` (proof elided · prova elidida)

```lean
theorem weyl_generator_mem (O : Set (Fin 4 → ℝ)) (f : H1)
    (hf : f ∈ physicalCanonicalNet.K O) : FieldWeyl.W f ∈ net O := …
```

**theorem** `F1Fecho.PhysicalFockNet.weyl_regular` (proof elided · prova elidida)

```lean
theorem weyl_regular (v : F) : Continuous (fun f : H1 => FieldWeyl.W f v) := …
```

**theorem** `F1Fecho.PhysicalFockNet.net_covariant` (proof elided · prova elidida)

```lean
theorem net_covariant (u : H1 ≃ₗᵢ[ℂ] H1) (O P : Set (Fin 4 → ℝ))
    (h : ∀ f, f ∈ physicalCanonicalNet.K O ↔ u f ∈ physicalCanonicalNet.K P)
    (A : F →L[ℂ] F) :
    A ∈ net O ↔ (gamma u).conjStarAlgEquiv A ∈ net P := …
```

**theorem** `F1Fecho.PhysicalFockNet.vacuum_cyclic` (proof elided · prova elidida)

```lean
theorem vacuum_cyclic :
    Dense ((Submodule.span ℂ
      ((fun A : F →L[ℂ] F => A vacuum) '' (net rightWedge : Set (F →L[ℂ] F))) :
        Submodule ℂ F) : Set F) := …
```

**theorem** `F1Fecho.PhysicalFockNet.vacuum_separating` (proof elided · prova elidida)

```lean
theorem vacuum_separating (A : F →L[ℂ] F) (hA : A ∈ net rightWedge)
    (h0 : A vacuum = 0) : A = 0 := …
```

**theorem** `F1Fecho.PhysicalFockNet.wedge_nonabelian` (proof elided · prova elidida)

```lean
theorem wedge_nonabelian :
    ∃ A ∈ net rightWedge, ∃ B ∈ net rightWedge, A*B ≠ B*A := …
```

**theorem** `F1Fecho.PhysicalFockNet.vacuum_bw_kms` (proof elided · prova elidida)

```lean
theorem vacuum_bw_kms :
    KMSBody (net rightWedge) vacuum (fun t => gamma (B0 (2*Real.pi*t))) 1 := …
```

**theorem** `F1Fecho.PhysicalFockNet.pair_tomita` (proof elided · prova elidida)

```lean
theorem pair_tomita :
    ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
      (net rightWedge).toStarSubalgebra vacuum canonicalFockJ
      (fun t => gamma (B0 (-(2*Real.pi*t)))) := …
```

**theorem** `F1Fecho.PhysicalFockNet.modular_J_same_one_particle` (proof elided · prova elidida)

```lean
theorem modular_J_same_one_particle (x : H1) :
    canonicalFockJ (oneParticle x) = oneParticle (Jcandidate x) := …
```

**theorem** `F1Fecho.PhysicalFockNet.modular_J_involutive` (proof elided · prova elidida)

```lean
theorem modular_J_involutive : Function.Involutive canonicalFockJ := …
```

**theorem** `F1Fecho.PhysicalFockNet.modular_J_vacuum` (proof elided · prova elidida)

```lean
theorem modular_J_vacuum : canonicalFockJ vacuum = vacuum := …
```

### `TGLExt.F1Fecho394.PhysicalFourierDerivativeR4` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalFourierDerivativeR4.lean)

> The angular inverse Fourier derivative identity, with no change of the
> underlying H1 or density. Constant tensor injection commutes with Fourier.

**theorem** `F1Fecho.MaxwellGlobal.schwartz_fourier_postcomp` (proof elided · prova elidida)

```lean
theorem schwartz_fourier_postcomp (L : E →L[ℂ] G) (f : 𝓢(Spacetime,E)) :
    𝓕 (SchwartzMap.postcompCLM L f)=SchwartzMap.postcompCLM L (𝓕 f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.schwartz_fourierInv_postcomp` (proof elided · prova elidida)

```lean
theorem schwartz_fourierInv_postcomp (L : E →L[ℂ] G) (f : 𝓢(Spacetime,E)) :
    𝓕⁻ (SchwartzMap.postcompCLM L f)=SchwartzMap.postcompCLM L (𝓕⁻ f) := …
```

**def** `F1Fecho.MaxwellGlobal.scalarPhysicalFourier`

```lean
def scalarPhysicalFourier (f : 𝓢(Spacetime,ℂ)) : 𝓢(Spacetime,ℂ) :=
  SchwartzMap.compCLMOfContinuousLinearEquiv ℂ physicalFourierArgument (𝓕⁻ f)
```

**theorem** `F1Fecho.MaxwellGlobal.physicalFourier_postcomp` (proof elided · prova elidida)

```lean
theorem physicalFourier_postcomp (L : ℂ →L[ℂ] TensorValue) (b : 𝓢(Spacetime,ℂ)) :
    physicalFourierCLM (SchwartzMap.postcompCLM L b)=
      SchwartzMap.postcompCLM L (scalarPhysicalFourier b) := …
```

**def** `F1Fecho.MaxwellGlobal.spacetimeBasis`

```lean
def spacetimeBasis (μ : Fin 4) : Spacetime := EuclideanSpace.single μ 1
```

**theorem** `F1Fecho.MaxwellGlobal.physicalFourier_derivative` (proof elided · prova elidida)

```lean
theorem physicalFourier_derivative (f : SchwartzTensor) (μ : Fin 4) (p : Spacetime) :
    physicalFourierCLM (∂_{spacetimeBasis μ} f) p =
      (-Complex.I*(metricFlip p μ:ℂ)) • physicalFourierCLM f p := …
```

### `TGLExt.F1Fecho394.PhysicalFourierRealityR4` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalFourierRealityR4.lean)

> Spacetime inversion of real test tensors is complex conjugation of the
> physical positive-angular Fourier transform. No localization consequence is
> assumed in this Fourier identity.

**def** `F1Fecho.MaxwellLocalization.invertTest`

```lean
def invertTest : SchwartzTensor→L[ℂ]SchwartzTensor :=
  SchwartzMap.compCLMOfContinuousLinearEquiv ℂ (ContinuousLinearEquiv.neg ℝ)
```

**theorem** `F1Fecho.MaxwellLocalization.invertTest_apply` (proof elided · prova elidida)

```lean
theorem invertTest_apply (f:SchwartzTensor) (x:Spacetime) : invertTest f x=f (-x) := …
```

**theorem** `F1Fecho.MaxwellLocalization.invertTest_real` (proof elided · prova elidida)

```lean
theorem invertTest_real (f:SchwartzTensor) (hf:IsRealTest f) : IsRealTest (invertTest f) := …
```

**theorem** `F1Fecho.MaxwellLocalization.invertTest_support` (proof elided · prova elidida)

```lean
theorem invertTest_support (f:SchwartzTensor) :
    Function.support (invertTest f:Spacetime→TensorValue)=
      (fun x:Spacetime=>-x) '' Function.support (f:Spacetime→TensorValue) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalFourier_component` (proof elided · prova elidida)

```lean
theorem physicalFourier_component (f:SchwartzTensor) (p:Spacetime) (μ ν:Fin 4) :
    physicalFourierCLM f p μ ν=
      ∫x:Spacetime,exp ((orbitPairing (fun i=>x i) (fun i=>p i):ℂ)*I)*f x μ ν := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalFourier_invert_real` (proof elided · prova elidida)

```lean
theorem physicalFourier_invert_real (f:SchwartzTensor) (hf:IsRealTest f)
    (p:Spacetime) (μ ν:Fin 4) :
    physicalFourierCLM (invertTest f) p μ ν=conj (physicalFourierCLM f p μ ν) := …
```

### `TGLExt.F1Fecho394.PhysicalFourierTranslationR3` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalFourierTranslationR3.lean)

> Translation phases for the actual Fourier conventions. The inverse transform
> at metricFlip(p)/(2*pi) has the positive angular phase used by U1.

**theorem** `F1Fecho.PhysicalFourier.fourier_translate` (proof elided · prova elidida)

```lean
theorem fourier_translate (f : Spacetime → E) (a k : Spacetime) :
    𝓕 (fun x => f (x-a)) k =
      Complex.exp (((-2*Real.pi*inner ℝ a k : ℝ) : ℂ)*Complex.I) • 𝓕 f k := …
```

**theorem** `F1Fecho.PhysicalFourier.fourierInv_translate` (proof elided · prova elidida)

```lean
theorem fourierInv_translate (f : Spacetime → E) (a k : Spacetime) :
    𝓕⁻ (fun x => f (x-a)) k =
      Complex.exp (((2*Real.pi*inner ℝ a k : ℝ) : ℂ)*Complex.I) • 𝓕⁻ f k := …
```

**theorem** `F1Fecho.PhysicalFourier.angular_pairing` (proof elided · prova elidida)

```lean
theorem angular_pairing (a p : Spacetime) :
    2*Real.pi*inner ℝ a ((2*Real.pi)⁻¹ • metricFlip p) =
      orbitPairing (fun i => a i) (fun i => p i) := …
```

**theorem** `F1Fecho.PhysicalFourier.angular_inverse_fourier_translate` (proof elided · prova elidida)

```lean
theorem angular_inverse_fourier_translate (f : Spacetime → E) (a p : Spacetime) :
    𝓕⁻ (fun x => f (x-a)) ((2*Real.pi)⁻¹ • metricFlip p) =
      phase (orbitPairing (fun i => a i) (fun i => p i)) •
        𝓕⁻ f ((2*Real.pi)⁻¹ • metricFlip p) := …
```

**theorem** `F1Fecho.PhysicalFourier.unscaled_forward_fourier_translate` (proof elided · prova elidida)

```lean
theorem unscaled_forward_fourier_translate (f : Spacetime → E) (a p : Spacetime) :
    𝓕 (fun x => f (x-a)) (metricFlip p) =
      phase ((-2*Real.pi)*orbitPairing (fun i => a i) (fun i => p i)) •
        𝓕 f (metricFlip p) := …
```

### `TGLExt.F1Fecho394.PhysicalFrameWedgeLocalityR2` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalFrameWedgeLocalityR2.lean)

> Physical Maxwell subspaces of translated Lorentz-frame wedges commute
> symplectically. The proof transports actual test subspaces by the already
> constructed translation and Lorentz unitaries. It does not assume locality.
> Arbitrary region locality still requires support decomposition.

**def** `F1Fecho.MaxwellLocalization.physicalFrameRegion`

```lean
def physicalFrameRegion (L : generatedLorentz) (a : Spacetime)
    (W : Set Spacetime) : Set Spacetime := {x | action L.val (x-a) ∈ W}
```

**theorem** `F1Fecho.MaxwellLocalization.frame_region_transport` (proof elided · prova elidida)

```lean
theorem frame_region_transport (L : generatedLorentz) (a : Spacetime)
    (W : Set Spacetime) :
    lorentzRegion L (translateRegion (-a) (physicalFrameRegion L a W)) ⊆ W := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_frame_transport` (proof elided · prova elidida)

```lean
theorem localized_frame_transport (L : generatedLorentz) (a : Spacetime)
    (W : Set Spacetime) (v : H1) (hv : v ∈ localized (physicalFrameRegion L a W)) :
    helicityUnitary L (U1 (fun i => (-a) i) v) ∈ localized W := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_frame_opposite_symplectic` (proof elided · prova elidida)

```lean
theorem physical_frame_opposite_symplectic (L : generatedLorentz) (a : Spacetime)
    (f g : H1)
    (hf : f ∈ localized (physicalFrameRegion L a physicalRightWedge))
    (hg : g ∈ localized (physicalFrameRegion L a physicalLeftWedge)) :
    (inner ℂ f g).im = 0 := …
```

### `TGLExt.F1Fecho394.PhysicalLocalizedBoostR2` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalLocalizedBoostR2.lean)

> Boost covariance for every physical region, with the actual supported
> Maxwell tests. No causal locality or wedge equality is assumed.

**def** `F1Fecho.MaxwellLocalization.boostRegion`

```lean
def boostRegion (s:ℝ) (O:Set Spacetime) : Set Spacetime := action (theBoost s) '' O
```

**theorem** `F1Fecho.MaxwellLocalization.boost_action_neg` (proof elided · prova elidida)

```lean
theorem boost_action_neg (s:ℝ) (x:Spacetime) :
    action (theBoost (-s)) (action (theBoost s) x)=x := …
```

**theorem** `F1Fecho.MaxwellLocalization.boostRegion_inverse` (proof elided · prova elidida)

```lean
theorem boostRegion_inverse (s:ℝ) (O:Set Spacetime) :
    boostRegion (-s) (boostRegion s O)=O := …
```

**theorem** `F1Fecho.MaxwellLocalization.boosted_generator` (proof elided · prova elidida)

```lean
theorem boosted_generator (s:ℝ) (O:Set Spacetime) (v:H1)
    (hv:v∈supportedGenerators O) :
    B0 s v∈supportedGenerators (boostRegion s O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_boost` (proof elided · prova elidida)

```lean
theorem localized_boost (s:ℝ) (O:Set Spacetime) (v:H1)
    (hv:v∈localized O) : B0 s v∈localized (boostRegion s O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_boost_iff` (proof elided · prova elidida)

```lean
theorem localized_boost_iff (s:ℝ) (O:Set Spacetime) (v:H1) :
    v∈localized O ↔ B0 s v∈localized (boostRegion s O) := …
```

### `TGLExt.F1Fecho394.PhysicalLocalizedSubspacesR3` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalLocalizedSubspacesR3.lean)

> The actual closed real subspaces generated by supported real Maxwell tests.
> This block proves isotony, translation covariance and global nontriviality.
> Causal locality and equality of its right wedge with canonical KWR are NOT
> fields here and are not asserted by these elementary support statements.

**def** `F1Fecho.MaxwellLocalization.supportedGenerators`

```lean
def supportedGenerators (O : Set Spacetime) : Set H1 :=
  {v | ∃ f : SchwartzTensor, IsRealTest f ∧
    Function.support (f : Spacetime → TensorValue) ⊆ O ∧ circularSmear f=v}
```

**def** `F1Fecho.MaxwellLocalization.localized`

```lean
def localized (O : Set Spacetime) : Submodule ℝ H1 :=
  (Submodule.span ℝ (supportedGenerators O)).topologicalClosure
```

**theorem** `F1Fecho.MaxwellLocalization.localized_closed` (proof elided · prova elidida)

```lean
theorem localized_closed (O : Set Spacetime) : IsClosed (localized O : Set H1) := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_mono` (proof elided · prova elidida)

```lean
theorem localized_mono {O P : Set Spacetime} (h : O ⊆ P) : localized O ≤ localized P := …
```

**def** `F1Fecho.MaxwellLocalization.translateRegion`

```lean
def translateRegion (a : Spacetime) (O : Set Spacetime) : Set Spacetime :=
  {x | x-a ∈ O}
```

**theorem** `F1Fecho.MaxwellLocalization.translated_generator` (proof elided · prova elidida)

```lean
theorem translated_generator (a : Spacetime) (O : Set Spacetime) (v : H1)
    (hv : v ∈ supportedGenerators O) :
    U1 (fun i => a i) v ∈ supportedGenerators (translateRegion a O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_translate` (proof elided · prova elidida)

```lean
theorem localized_translate (a : Spacetime) (O : Set Spacetime) (v : H1)
    (hv : v ∈ localized O) : U1 (fun i => a i) v ∈ localized (translateRegion a O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.translateRegion_inverse` (proof elided · prova elidida)

```lean
theorem translateRegion_inverse (a : Spacetime) (O : Set Spacetime) :
    translateRegion (-a) (translateRegion a O)=O := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_translate_iff` (proof elided · prova elidida)

```lean
theorem localized_translate_iff (a : Spacetime) (O : Set Spacetime) (v : H1) :
    v ∈ localized O ↔ U1 (fun i => a i) v ∈ localized (translateRegion a O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_univ_nonzero` (proof elided · prova elidida)

```lean
theorem localized_univ_nonzero : ∃ v : H1,v ∈ localized Set.univ ∧ v≠0 := …
```

### `TGLExt.F1Fecho394.PhysicalNetGeometryR1` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalNetGeometryR1.lean)

> Coordinate adapter of the actual physical real-test net to LightNetData's
> region type. Isotony and translation/boost covariance are supplied by terms.
> No helicity label, causal locality or right-wedge equality is manufactured.

**def** `F1Fecho.MaxwellLocalization.spacetimeOf`

```lean
def spacetimeOf (a:Fin 4→ℝ) : Spacetime := WithLp.toLp 2 a
```

**def** `F1Fecho.MaxwellLocalization.coordinateRegion`

```lean
def coordinateRegion (O:Set (Fin 4→ℝ)) : Set Spacetime :=
  {x | (fun i=>x i)∈O}
```

**def** `F1Fecho.MaxwellLocalization.physicalNet`

```lean
def physicalNet (O:Set (Fin 4→ℝ)) : Submodule ℝ H1 := localized (coordinateRegion O)
```

**theorem** `F1Fecho.MaxwellLocalization.physicalNet_mono` (proof elided · prova elidida)

```lean
theorem physicalNet_mono (O P:Set (Fin 4→ℝ)) (h:O⊆P) :
    physicalNet O≤physicalNet P := …
```

**theorem** `F1Fecho.MaxwellLocalization.coordinateRegion_translate` (proof elided · prova elidida)

```lean
theorem coordinateRegion_translate (a:Fin 4→ℝ) (O:Set (Fin 4→ℝ)) :
    coordinateRegion (TGL.SpecificAQFT.translate a O)=
      translateRegion (spacetimeOf a) (coordinateRegion O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.coordinateRegion_boost` (proof elided · prova elidida)

```lean
theorem coordinateRegion_boost (s:ℝ) (O:Set (Fin 4→ℝ)) :
    coordinateRegion (wedgeBoostMap s '' O)=boostRegion s (coordinateRegion O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalNet_translate` (proof elided · prova elidida)

```lean
theorem physicalNet_translate (a:Fin 4→ℝ) (O:Set (Fin 4→ℝ)) (f:H1) :
    f∈physicalNet O ↔ U1 a f∈physicalNet (TGL.SpecificAQFT.translate a O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalNet_boost` (proof elided · prova elidida)

```lean
theorem physicalNet_boost (s:ℝ) (O:Set (Fin 4→ℝ)) (f:H1) :
    f∈physicalNet O ↔ B0 s f∈physicalNet (wedgeBoostMap s '' O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalNet_rightWedge` (proof elided · prova elidida)

```lean
theorem physicalNet_rightWedge :
    physicalNet TGL.SpecificAQFT.rightWedge=localized physicalRightWedge := …
```

### `TGLExt.F1Fecho394.PhysicalOppositeWedgeR4` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalOppositeWedgeR4.lean)

> Opposite physical wedge duality on the actual Maxwell test net.
> The proof uses the already constructed test-map inversion, physical Lorentz
> covariance, canonical right-wedge equality and one-particle modular duality.
> No causal-locality or left-wedge equality is supplied as a hypothesis.
> Locality for arbitrary causally disjoint regions is a separate step.

**def** `F1Fecho.MaxwellLocalization.physicalLeftWedge`

```lean
def physicalLeftWedge : Set Spacetime := {x | |x 0| < -x 1}
```

**theorem** `F1Fecho.MaxwellLocalization.halfTurn_action_coordinates` (proof elided · prova elidida)

```lean
theorem halfTurn_action_coordinates (x : Spacetime) :
    (fun i => action halfTurn.val x i) = ![x 0,x 1,-x 2,-x 3] := …
```

**theorem** `F1Fecho.MaxwellLocalization.reflected_right_subset_left` (proof elided · prova elidida)

```lean
theorem reflected_right_subset_left :
    lorentzRegion halfTurn (inverseRegion physicalRightWedge) ⊆ physicalLeftWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.reflected_left_subset_right` (proof elided · prova elidida)

```lean
theorem reflected_left_subset_right :
    lorentzRegion halfTurn (inverseRegion physicalLeftWedge) ⊆ physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.Jcandidate_physical_right_to_left` (proof elided · prova elidida)

```lean
theorem Jcandidate_physical_right_to_left (v : H1) (hv : v ∈ localized physicalRightWedge) :
    Jcandidate v ∈ localized physicalLeftWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.Jcandidate_physical_left_to_right` (proof elided · prova elidida)

```lean
theorem Jcandidate_physical_left_to_right (v : H1) (hv : v ∈ localized physicalLeftWedge) :
    Jcandidate v ∈ localized physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_left_wedge_eq_symplectic` (proof elided · prova elidida)

```lean
theorem physical_left_wedge_eq_symplectic :
    localized physicalLeftWedge = KWR.symplComp.toClosedSubmodule.toSubmodule := …
```

**theorem** `F1Fecho.MaxwellLocalization.physical_opposite_wedge_symplectic` (proof elided · prova elidida)

```lean
theorem physical_opposite_wedge_symplectic (f g : H1)
    (hf : f ∈ localized physicalRightWedge) (hg : g ∈ localized physicalLeftWedge) :
    (inner ℂ f g).im = 0 := …
```

### `TGLExt.F1Fecho394.PhysicalSchwartzMaxwellR1` · v406 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalSchwartzMaxwellR1.lean)

> ADDITIVE PHYSICAL CONVENTION ADAPTER. Existing negative-2pi Fourier maps
> remain intact. Here inverse Fourier evaluated at metricFlip(p)/(2*pi) has
> positive angular phase exp(+i p.x), matching the canonical U1 convention.
> Translation covariance and wedge localization require their own consumers.

**def** `F1Fecho.MaxwellGlobal.angularScale`

```lean
def angularScale : Spacetime ≃L[ℝ] Spacetime :=
  { LinearEquiv.smulOfNeZero ℝ Spacetime ((2*Real.pi)⁻¹)
      (inv_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero)) with
    continuous_toFun := continuous_const_smul _
    continuous_invFun := continuous_const_smul _ }
```

**def** `F1Fecho.MaxwellGlobal.physicalFourierArgument`

```lean
def physicalFourierArgument : Spacetime ≃L[ℝ] Spacetime :=
  metricFlip.toContinuousLinearEquiv.trans angularScale
```

**theorem** `F1Fecho.MaxwellGlobal.physicalFourierArgument_apply` (proof elided · prova elidida)

```lean
theorem physicalFourierArgument_apply (p : Spacetime) :
    physicalFourierArgument p=(2*Real.pi)⁻¹ • metricFlip p := …
```

**def** `F1Fecho.MaxwellGlobal.physicalFourierCLM`

```lean
def physicalFourierCLM : SchwartzTensor →L[ℂ] SchwartzTensor :=
  (SchwartzMap.compCLMOfContinuousLinearEquiv ℂ physicalFourierArgument).comp
    (FourierTransform.fourierInvCLM ℂ SchwartzTensor)
```

**theorem** `F1Fecho.MaxwellGlobal.physicalFourier_apply` (proof elided · prova elidida)

```lean
theorem physicalFourier_apply (f : SchwartzTensor) (p : Spacetime) :
    physicalFourierCLM f p=(𝓕⁻ f) ((2*Real.pi)⁻¹ • metricFlip p) := …
```

**theorem** `F1Fecho.MaxwellGlobal.physicalFourier_surjective` (proof elided · prova elidida)

```lean
theorem physicalFourier_surjective : Function.Surjective physicalFourierCLM := …
```

**def** `F1Fecho.MaxwellGlobal.physicalSmearCLM`

```lean
def physicalSmearCLM : SchwartzTensor →L[ℂ] H1 := momentumSmearCLM.comp physicalFourierCLM
```

**theorem** `F1Fecho.MaxwellGlobal.physicalSmear_ae` (proof elided · prova elidida)

```lean
theorem physicalSmear_ae (f : SchwartzTensor) :
    physicalSmearCLM f =ᵐ[ChatgptAudit.WignerRapidityMeasure016.orbitalMeasure 0]
      globalCoefficient (physicalFourierCLM f) := …
```

**theorem** `F1Fecho.MaxwellGlobal.exists_nonzero_real_physicalSmear` (proof elided · prova elidida)

```lean
theorem exists_nonzero_real_physicalSmear : ∃ f : RealTest,physicalSmearCLM f.val≠0 := …
```

**def** `F1Fecho.MaxwellGlobal.physicalField`

```lean
def physicalField (f : RealTest) : F →ₗ.[ℂ] F := segal (physicalSmearCLM f.val)
```

**theorem** `F1Fecho.MaxwellGlobal.physicalField_essentially_selfadjoint` (proof elided · prova elidida)

```lean
theorem physicalField_essentially_selfadjoint (f : RealTest) :
    IsSelfAdjoint (physicalField f).closure := …
```

**theorem** `F1Fecho.MaxwellGlobal.physicalField_has_exponential_core` (proof elided · prova elidida)

```lean
theorem physicalField_has_exponential_core (f : RealTest) :
    (physicalField f).closure.HasCore domain := …
```

**theorem** `F1Fecho.MaxwellGlobal.physicalField_vacuum` (proof elided · prova elidida)

```lean
theorem physicalField_vacuum (f : RealTest) :
    physicalField f ⟨vacuum,vacuum_mem_domain⟩ =
      ((Real.sqrt 2)⁻¹ : ℂ) • oneParticle (physicalSmearCLM f.val) := …
```

**theorem** `F1Fecho.MaxwellGlobal.exists_nonzero_physicalField_vacuum` (proof elided · prova elidida)

```lean
theorem exists_nonzero_physicalField_vacuum : ∃ f : RealTest,
    physicalField f ⟨vacuum,vacuum_mem_domain⟩≠0 := …
```

### `TGLExt.F1Fecho394.PhysicalSmearBoostR2` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalSmearBoostR2.lean)

> Actual covariance of physical Maxwell smearing under longitudinal boosts.
> This transports real, wedge-supported test tensors to the same H1 and closes
> the corresponding real span. Wedge equality still requires complex density;
> that density is explicitly conditional in the final consumer below.

**theorem** `F1Fecho.MaxwellLocalization.inverse_boost_shell_ae` (proof elided · prova elidida)

```lean
theorem inverse_boost_shell_ae (s:ℝ) :
    ∀ᵐp ∂orbitalMeasure 0,(action (theBoost s)).symm (shellEmbedding p)=
      shellEmbedding (coordinateBoost 0 (-s) p) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalSmear_boost` (proof elided · prova elidida)

```lean
theorem physicalSmear_boost (s:ℝ) (f:SchwartzTensor) :
    physicalSmearCLM (transform (theBoost s) f)=B0 s (physicalSmearCLM f) := …
```

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_boost` (proof elided · prova elidida)

```lean
theorem circularSmear_boost (s:ℝ) (f:SchwartzTensor) :
    circularSmear (transform (theBoost s) f)=B0 s (circularSmear f) := …
```

**theorem** `F1Fecho.MaxwellLocalization.boosted_wedge_generator` (proof elided · prova elidida)

```lean
theorem boosted_wedge_generator (s:ℝ) (v:H1)
    (hv:v∈supportedGenerators physicalRightWedge) :
    B0 s v∈supportedGenerators physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_wedge_boost` (proof elided · prova elidida)

```lean
theorem localized_wedge_boost (s:ℝ) (v:H1)
    (hv:v∈localized physicalRightWedge) : B0 s v∈localized physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_wedge_eq_KWR_of_complex_dense` (proof elided · prova elidida)

```lean
theorem localized_wedge_eq_KWR_of_complex_dense
    (hd:(Submodule.span ℂ (localized physicalRightWedge:Set H1)).topologicalClosure=⊤) :
    localized physicalRightWedge=KWR.toClosedSubmodule.toSubmodule := …
```

### `TGLExt.F1Fecho394.PhysicalSmearDensityR6` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalSmearDensityR6.lean)

> Actual spacetime Schwartz tests recover every compact smooth momentum
> profile avoiding the gauge axis. Density is concluded from the measured-null
> axis cutoff, not assumed as a property of the physical smearing map.

**theorem** `F1Fecho.MaxwellGlobal.axisCompactProfile_mem_range_physicalSmear` (proof elided · prova elidida)

```lean
theorem axisCompactProfile_mem_range_physicalSmear (h : H1)
    (hh : AxisCompactProfile h) : h∈Set.range physicalSmearCLM := …
```

**theorem** `F1Fecho.MaxwellGlobal.physicalSmear_denseRange` (proof elided · prova elidida)

```lean
theorem physicalSmear_denseRange : DenseRange physicalSmearCLM := …
```

### `TGLExt.F1Fecho394.PhysicalSmearLorentzR3` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalSmearLorentzR3.lean)

> Physical covariance of the real-test Maxwell net under the constructed
> Lorentz screen representation. This gives covariance on arbitrary regions;
> causal commutation and standard-wedge equality are not assumed.

**theorem** `F1Fecho.MaxwellLocalization.inverse_lorentz_shell_ae` (proof elided · prova elidida)

```lean
theorem inverse_lorentz_shell_ae (L:generatedLorentz) :
    ∀ᵐp ∂orbitalMeasure 0,(action L.val).symm (shellEmbedding p)=
      shellEmbedding (shellAction L⁻¹.val p) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalSmear_lorentz` (proof elided · prova elidida)

```lean
theorem physicalSmear_lorentz (L:generatedLorentz) (f:SchwartzTensor) :
    physicalSmearCLM (transform L.val f)=transverseUnitary L (physicalSmearCLM f) := …
```

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_lorentz` (proof elided · prova elidida)

```lean
theorem circularSmear_lorentz (L:generatedLorentz) (f:SchwartzTensor) :
    circularSmear (transform L.val f)=helicityUnitary L (circularSmear f) := …
```

**def** `F1Fecho.MaxwellLocalization.lorentzRegion`

```lean
def lorentzRegion (L:generatedLorentz) (O:Set Spacetime) : Set Spacetime := action L.val '' O
```

**theorem** `F1Fecho.MaxwellLocalization.lorentz_generator` (proof elided · prova elidida)

```lean
theorem lorentz_generator (L:generatedLorentz) (O:Set Spacetime) (v:H1)
    (hv:v∈supportedGenerators O) : helicityUnitary L v∈supportedGenerators (lorentzRegion L O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_lorentz` (proof elided · prova elidida)

```lean
theorem localized_lorentz (L:generatedLorentz) (O:Set Spacetime) (v:H1)
    (hv:v∈localized O) : helicityUnitary L v∈localized (lorentzRegion L O) := …
```

**theorem** `F1Fecho.MaxwellLocalization.lorentzRegion_inverse` (proof elided · prova elidida)

```lean
theorem lorentzRegion_inverse (L:generatedLorentz) (O:Set Spacetime) :
    lorentzRegion L⁻¹ (lorentzRegion L O)=O := …
```

**theorem** `F1Fecho.MaxwellLocalization.localized_lorentz_iff` (proof elided · prova elidida)

```lean
theorem localized_lorentz_iff (L:generatedLorentz) (O:Set Spacetime) (v:H1) :
    v∈localized O ↔ helicityUnitary L v∈localized (lorentzRegion L O) := …
```

### `TGLExt.F1Fecho394.PhysicalSmearReflectionR6` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalSmearReflectionR6.lean)

> The helicity-swapping antiunitary Theta acts on real physical Maxwell
> smears by spacetime inversion. This is an actual test-map identity.

**theorem** `F1Fecho.MaxwellLocalization.globalCoefficient_invert_real` (proof elided · prova elidida)

```lean
theorem globalCoefficient_invert_real (f:SchwartzTensor) (hf:IsRealTest f)
    (p:MomentumCoordinates) :
    globalCoefficient (physicalFourierCLM (invertTest f)) p=
      fiberJ (globalCoefficient (physicalFourierCLM f) p) := …
```

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_invert_real` (proof elided · prova elidida)

```lean
theorem circularSmear_invert_real (f:SchwartzTensor) (hf:IsRealTest f) :
    circularSmear (invertTest f)=Theta (circularSmear f) := …
```

**def** `F1Fecho.MaxwellLocalization.inverseRegion`

```lean
def inverseRegion (O:Set Spacetime) : Set Spacetime := (fun x:Spacetime=>-x) '' O
```

**theorem** `F1Fecho.MaxwellLocalization.inverted_generator` (proof elided · prova elidida)

```lean
theorem inverted_generator (O:Set Spacetime) (v:H1) (hv:v∈supportedGenerators O) :
    Theta v∈supportedGenerators (inverseRegion O) := …
```

**def** `F1Fecho.MaxwellLocalization.thetaReal`

```lean
def thetaReal : H1→L[ℝ]H1 where
  toFun := Theta
  map_add' := map_add Theta
  map_smul' r v := by
    change Theta ((r:ℂ) • v)=(r:ℂ) • Theta v
    rw [map_smulₛₗ]
    have h : (starRingEnd ℂ) (r:ℂ) = (r:ℂ) := Complex.conj_ofReal r
    rw [h]
  cont := Theta.continuous
```

**theorem** `F1Fecho.MaxwellLocalization.localized_inversion` (proof elided · prova elidida)

```lean
theorem localized_inversion (O:Set Spacetime) (v:H1) (hv:v∈localized O) :
    Theta v∈localized (inverseRegion O) := …
```

### `TGLExt.F1Fecho394.PhysicalSmearTranslationR2` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalSmearTranslationR2.lean)

> Actual translation covariance of the physical Maxwell test map, including
> the fixed circular-basis transport required by the canonical J and KWR.

**def** `F1Fecho.MaxwellLocalization.translateTest`

```lean
def translateTest (a : Spacetime) (f : SchwartzTensor) : SchwartzTensor :=
  SchwartzMap.compSubConstCLM ℂ a f
```

**theorem** `F1Fecho.MaxwellLocalization.translateTest_apply` (proof elided · prova elidida)

```lean
theorem translateTest_apply (a : Spacetime) (f : SchwartzTensor) (x : Spacetime) :
    translateTest a f x=f (x-a) := …
```

**theorem** `F1Fecho.MaxwellLocalization.translateTest_real` (proof elided · prova elidida)

```lean
theorem translateTest_real (a : Spacetime) (f : SchwartzTensor) (hf : IsRealTest f) :
    IsRealTest (translateTest a f) := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalFourier_translate` (proof elided · prova elidida)

```lean
theorem physicalFourier_translate (a : Spacetime) (f : SchwartzTensor) (p : Spacetime) :
    physicalFourierCLM (translateTest a f) p =
      phase (orbitPairing (fun i => a i) (fun i => p i)) • physicalFourierCLM f p := …
```

**theorem** `F1Fecho.MaxwellLocalization.coefficient_translate` (proof elided · prova elidida)

```lean
theorem coefficient_translate (a : Spacetime) (f : SchwartzTensor) (p : MomentumCoordinates) :
    globalCoefficient (physicalFourierCLM (translateTest a f)) p =
      orbitalPhase 0 (fun i => a i) p • globalCoefficient (physicalFourierCLM f) p := …
```

**theorem** `F1Fecho.MaxwellLocalization.physicalSmear_translate` (proof elided · prova elidida)

```lean
theorem physicalSmear_translate (a : Spacetime) (f : SchwartzTensor) :
    physicalSmearCLM (translateTest a f)=U1 (fun i => a i) (physicalSmearCLM f) := …
```

**def** `F1Fecho.MaxwellLocalization.circularSmear`

```lean
def circularSmear (f : SchwartzTensor) : H1 := circularH1.symm (physicalSmearCLM f)
```

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_translate` (proof elided · prova elidida)

```lean
theorem circularSmear_translate (a : Spacetime) (f : SchwartzTensor) :
    circularSmear (translateTest a f)=U1 (fun i => a i) (circularSmear f) := …
```

**theorem** `F1Fecho.MaxwellLocalization.exists_nonzero_real_circularSmear` (proof elided · prova elidida)

```lean
theorem exists_nonzero_real_circularSmear : ∃ f : RealTest,circularSmear f.val≠0 := …
```

### `TGLExt.F1Fecho394.PhysicalSymplecticPairingR7` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalSymplecticPairingR7.lean)

> The real bilinear symplectic pairing of the actual Maxwell test map.
> No causal locality is assumed or proved by bilinearity alone.

**def** `F1Fecho.MaxwellLocalization.circularSmearCLM`

```lean
def circularSmearCLM : SchwartzTensor →L[ℂ] H1 :=
  circularH1.symm.toLinearIsometry.toContinuousLinearMap.comp physicalSmearCLM
```

**theorem** `F1Fecho.MaxwellLocalization.circularSmearCLM_apply` (proof elided · prova elidida)

```lean
theorem circularSmearCLM_apply (f : SchwartzTensor) :
    circularSmearCLM f = circularSmear f := …
```

**def** `F1Fecho.MaxwellLocalization.physicalTestPairing`

```lean
def physicalTestPairing : SchwartzTensor →ₗ[ℝ] SchwartzTensor →ₗ[ℝ] ℝ :=
  GenericSmearSymplectic.pairing circularSmearCLM.toLinearMap
```

**theorem** `F1Fecho.MaxwellLocalization.physicalTestPairing_apply` (proof elided · prova elidida)

```lean
theorem physicalTestPairing_apply (f g : SchwartzTensor) :
    physicalTestPairing f g = (inner ℂ (circularSmear f) (circularSmear g)).im := …
```

### `TGLExt.F1Fecho394.PhysicalTensorLorentzR7` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalTensorLorentzR7.lean)

> Actual transformed real Schwartz tensors, including all covariant indices.
> Fourier covariance and wedge support are derived from the existing matrix
> Lorentz action; covariance of the H1 smearing is the next separate consumer.

**def** `F1Fecho.PhysicalTensorLorentz.transform`

```lean
def transform (L:LorentzGrp) : SchwartzTensor→L[ℂ]SchwartzTensor :=
  (SchwartzMap.postcompCLM (pull ((L⁻¹).val.map Complex.ofReal))).comp
    (SchwartzMap.compCLMOfContinuousLinearEquiv ℂ (action L).symm)
```

**theorem** `F1Fecho.PhysicalTensorLorentz.transform_apply` (proof elided · prova elidida)

```lean
theorem transform_apply (L:LorentzGrp) (f:SchwartzTensor) (x:Spacetime) :
    transform L f x=pull ((L⁻¹).val.map Complex.ofReal) (f ((action L).symm x)) := …
```

**theorem** `F1Fecho.PhysicalTensorLorentz.transform_real` (proof elided · prova elidida)

```lean
theorem transform_real (L:LorentzGrp) (f:SchwartzTensor) (hf:IsRealTest f) :
    IsRealTest (transform L f) := …
```

**theorem** `F1Fecho.PhysicalTensorLorentz.transform_support` (proof elided · prova elidida)

```lean
theorem transform_support (L:LorentzGrp) (f:SchwartzTensor) :
    Function.support (transform L f :Spacetime→TensorValue) ⊆
      action L '' Function.support (f:Spacetime→TensorValue) := …
```

**theorem** `F1Fecho.PhysicalTensorLorentz.physicalFourier_transform` (proof elided · prova elidida)

```lean
theorem physicalFourier_transform (L:LorentzGrp) (f:SchwartzTensor) (p:Spacetime) :
    physicalFourierCLM (transform L f) p=
      pull ((L⁻¹).val.map Complex.ofReal)
        (physicalFourierCLM f ((action L).symm p)) := …
```

**theorem** `F1Fecho.PhysicalTensorLorentz.boost_wedge` (proof elided · prova elidida)

```lean
theorem boost_wedge (s:ℝ) (x:Spacetime) (hx:x∈physicalRightWedge) :
    action (theBoost s) x∈physicalRightWedge := …
```

**theorem** `F1Fecho.PhysicalTensorLorentz.transform_boost_support` (proof elided · prova elidida)

```lean
theorem transform_boost_support (s:ℝ) (f:SchwartzTensor)
    (hf:Function.support (f:Spacetime→TensorValue)⊆physicalRightWedge) :
    Function.support (transform (theBoost s) f:Spacetime→TensorValue)⊆physicalRightWedge := …
```

### `TGLExt.F1Fecho394.PhysicalWedgeGroupInvariantR3` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalWedgeGroupInvariantR3.lean)

> Actual group invariance of the closed complex span of wedge-localized
> Maxwell tests. The real localized space itself is not claimed invariant under
> outward translations. The two null groups together supply spatial shifts.

**def** `F1Fecho.MaxwellLocalization.complexWedge`

```lean
def complexWedge : Submodule ℂ H1 := complexClosure (supportedGenerators physicalRightWedge)
```

**theorem** `F1Fecho.MaxwellLocalization.generator_regular` (proof elided · prova elidida)

```lean
theorem generator_regular (ψ:H1) (hψ:ψ∈supportedGenerators physicalRightWedge) :
    EnergySquareProfile ψ := …
```

**theorem** `F1Fecho.MaxwellLocalization.complexWedge_nullPlus` (proof elided · prova elidida)

```lean
theorem complexWedge_nullPlus (t:ℝ) (v:H1) (hv:v∈complexWedge) :
    U1 (t • nullPlus) v∈complexWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.complexWedge_nullMinus` (proof elided · prova elidida)

```lean
theorem complexWedge_nullMinus (t:ℝ) (v:H1) (hv:v∈complexWedge) :
    U1 (t • nullMinus) v∈complexWedge := …
```

**def** `F1Fecho.MaxwellLocalization.spatialDirection`

```lean
def spatialDirection : Fin 4→ℝ := ![0,1,0,0]
```

**theorem** `F1Fecho.MaxwellLocalization.spatial_split` (proof elided · prova elidida)

```lean
theorem spatial_split (t:ℝ) : t • spatialDirection=(t/2) • nullPlus+(-t/2) • nullMinus := …
```

**theorem** `F1Fecho.MaxwellLocalization.complexWedge_spatial` (proof elided · prova elidida)

```lean
theorem complexWedge_spatial (t:ℝ) (v:H1) (hv:v∈complexWedge) :
    U1 (t • spatialDirection) v∈complexWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.real_smear_mem_of_bounded_support` (proof elided · prova elidida)

```lean
theorem real_smear_mem_of_bounded_support (f:SchwartzTensor) (hr:IsRealTest f)
    (r:ℝ) (hs:∀x,x∈Function.support (f:Spacetime→TensorValue)→‖x‖≤r) :
    circularSmear f∈complexWedge := …
```

### `TGLExt.F1Fecho394.PhysicalWedgeNullGeometryR3` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PhysicalWedgeNullGeometryR3.lean)

> The two future null directions whose opposite semirays preserve the right
> wedge. These are geometric support facts, not a locality or density assumption.

**def** `F1Fecho.MaxwellLocalization.nullPlus`

```lean
def nullPlus : Fin 4→ℝ := ![1,1,0,0]
```

**def** `F1Fecho.MaxwellLocalization.nullMinus`

```lean
def nullMinus : Fin 4→ℝ := ![1,-1,0,0]
```

**def** `F1Fecho.MaxwellLocalization.nullShift`

```lean
def nullShift (a:Fin 4→ℝ) (t:ℝ) : Spacetime := WithLp.toLp 2 (t • a)
```

**theorem** `F1Fecho.MaxwellLocalization.nullPlus_future` (proof elided · prova elidida)

```lean
theorem nullPlus_future : nullPlus∈forwardCone := …
```

**theorem** `F1Fecho.MaxwellLocalization.nullMinus_future` (proof elided · prova elidida)

```lean
theorem nullMinus_future : nullMinus∈forwardCone := …
```

**theorem** `F1Fecho.MaxwellLocalization.nullPlus_energy_bound` (proof elided · prova elidida)

```lean
theorem nullPlus_energy_bound (y:MomentumCoordinates) :
    orbitPairing nullPlus (shellMomentum 0 y)≤2*shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellLocalization.nullMinus_energy_bound` (proof elided · prova elidida)

```lean
theorem nullMinus_energy_bound (y:MomentumCoordinates) :
    orbitPairing nullMinus (shellMomentum 0 y)≤2*shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellLocalization.nullPlus_wedge` (proof elided · prova elidida)

```lean
theorem nullPlus_wedge (t:ℝ) (ht:0≤t) :
    translateRegion (nullShift nullPlus t) physicalRightWedge⊆physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.nullMinus_wedge` (proof elided · prova elidida)

```lean
theorem nullMinus_wedge (t:ℝ) (ht:t≤0) :
    translateRegion (nullShift nullMinus t) physicalRightWedge⊆physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.nullPlus_generator` (proof elided · prova elidida)

```lean
theorem nullPlus_generator (t:ℝ) (ht:0≤t) (ψ:H1)
    (hψ:ψ∈supportedGenerators physicalRightWedge) :
    U1 (t • nullPlus) ψ∈supportedGenerators physicalRightWedge := …
```

**theorem** `F1Fecho.MaxwellLocalization.nullMinus_generator` (proof elided · prova elidida)

```lean
theorem nullMinus_generator (t:ℝ) (ht:t≤0) (ψ:H1)
    (hψ:ψ∈supportedGenerators physicalRightWedge) :
    U1 (t • nullMinus) ψ∈supportedGenerators physicalRightWedge := …
```

