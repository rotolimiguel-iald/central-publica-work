<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 65 of 138 · parte 65 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_064.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_066.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.O16.ExistingKillingCalibration` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ExistingKillingCalibration.lean)

**def** `ChatgptAudit.WignerGeometry016.ExistingCalibration.refRadius`

```lean
def refRadius (N : KillingNormalization) : ℝ := Real.sqrt (N.point 1 ^ 2 - N.point 0 ^ 2)
```

**theorem** `ChatgptAudit.WignerGeometry016.ExistingCalibration.refRadius_pos` (proof elided · prova elidida)

```lean
theorem refRadius_pos (N : KillingNormalization) : 0 < refRadius N := …
```

**theorem** `ChatgptAudit.WignerGeometry016.ExistingCalibration.observer_unit_of_index` (proof elided · prova elidida)

```lean
theorem observer_unit_of_index (N' : KillingNormalization) :
    minkowskiSq (killingField (1 / refRadius N') N'.point) = 1 := …
```

**theorem** `ChatgptAudit.WignerGeometry016.ExistingCalibration.geometric_fields_reused` (proof elided · prova elidida)

> The geometric fields are assembled from existing suppliers for any supplied N.

```lean
theorem geometric_fields_reused (N : KillingNormalization) :
    0 < 1 / refRadius N ∧
    minkowskiSq (killingField (1 / refRadius N) N.point) = 1 ∧
    (∀ i j : Fin 4, ContDiffOn ℝ (⊤ : ℕ∞) (fun x => wedgeFrame x i j) rightWedge) ∧
    (∀ x ∈ rightWedge, IsUnit (wedgeFrame x).det) ∧
    (∀ s x, x ∈ rightWedge →
      wedgeFrame (wedgeBoostMap s x) = boostMat s * wedgeFrame x) ∧
    (∀ x ∈ rightWedge, ∃ c : ℝ, 0 < c ∧
      (fun i => wedgeFrame x i 0) = c • killingField (1 / refRadius N) x) := …
```

### `TGLExt.O16.ExistingTomitaAudit` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ExistingTomitaAudit.lean)

### `TGLExt.O16.ExistingTraceCompletionAudit_v2` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ExistingTraceCompletionAudit_v2.lean)

### `TGLExt.O16.FiniteCenterFlow_v2` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/FiniteCenterFlow_v2.lean)

**theorem** `ORDEM016.D3prime.angular_flow_inverse` (proof elided · prova elidida)

```lean
theorem angular_flow_inverse (θ : ℝ) : angFamily θ*angFamily (-θ)=1 := …
```

**theorem** `ORDEM016.D3prime.finite_center_angular_fixed` (proof elided · prova elidida)

```lean
theorem finite_center_angular_fixed (θ : ℝ) :
    angFamily θ*finiteCenter*angFamily (-θ)=finiteCenter := …
```

**theorem** `ORDEM016.D3prime.phase_flow_adjoint` (proof elided · prova elidida)

> The counterexample flow is unitary, not an arbitrary invertible matrix.

```lean
theorem phase_flow_adjoint (t : ℝ) : (phaseFlow t).conjTranspose=phaseFlow (-t) := …
```

**theorem** `ORDEM016.D3prime.phase_flow_unitary` (proof elided · prova elidida)

```lean
theorem phase_flow_unitary (t : ℝ) : phaseFlow t*(phaseFlow t).conjTranspose=1 := …
```

### `TGLExt.O16.FiniteGapRate_v2` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/FiniteGapRate_v2.lean)

**theorem** `ORDEM016.EquationOfTruth.diagonal_norm_bound` (proof elided · prova elidida)

```lean
theorem diagonal_norm_bound {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι 𝕜 E)
    (L : E →L[𝕜] E) (a : ι → 𝕜) (ha : ∀ i, L (b i) = a i • b i)
    (r : ℝ) (hr : 0 ≤ r) (hab : ∀ i, ‖a i‖ ≤ r) (x : E) : ‖L x‖ ≤ r*‖x‖ := …
```

**theorem** `ORDEM016.EquationOfTruth.reading_eigen_zero` (proof elided · prova elidida)

```lean
theorem reading_eigen_zero (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    (v : E) (ev : ℝ) (hv : H v = (ev:𝕜) • v) (hev : ev ≠ 0) : reading H v = 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.finite_gap_norm_rate` (proof elided · prova elidida)

> The gap refers to precisely the eigenvalues of the self-adjoint operator H.

```lean
theorem finite_gap_norm_rate (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    (γ : ℝ) (hγ : 0 < γ)
    (hgap : ∀ i, hH.isSymmetric.eigenvalues (rfl : Module.finrank 𝕜 E = Module.finrank 𝕜 E) i = 0 ∨
      γ ≤ hH.isSymmetric.eigenvalues (rfl : Module.finrank 𝕜 E = Module.finrank 𝕜 E) i)
    (s : ℝ) (hs : 0 ≤ s) (x : E) :
    ‖T H s x - reading H x‖ ≤ Real.exp (-(s*γ))*‖x-reading H x‖ := …
```

### `TGLExt.O16.FiniteKMSStrip_v4` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/FiniteKMSStrip_v4.lean)

**def** `ChatgptAudit.FiniteKMS016.phase`

```lean
def phase (a : ℝ) (z : ℂ) : ℂ := exp (I * z * (a : ℂ))
```

**theorem** `ChatgptAudit.FiniteKMS016.phase_entire` (proof elided · prova elidida)

```lean
theorem phase_entire (a : ℝ) : Differentiable ℂ (phase a) := …
```

**theorem** `ChatgptAudit.FiniteKMS016.phase_upper` (proof elided · prova elidida)

```lean
theorem phase_upper (a t : ℝ) :
    phase a ((t : ℂ)+I) = phase a t * (Real.exp (-a) : ℂ) := …
```

**theorem** `ChatgptAudit.FiniteKMS016.phase_strip_bound` (proof elided · prova elidida)

```lean
theorem phase_strip_bound (a : ℝ) (z : ℂ) (h0 : 0 ≤ z.im) (h1 : z.im ≤ 1) :
    ‖phase a z‖ ≤ Real.exp |a| := …
```

**def** `ChatgptAudit.FiniteKMS016.kmsFunction`

```lean
def kmsFunction (A B : Matrix (Fin 2) (Fin 2) ℂ) (z : ℂ) : ℂ :=
  A 0 0 * B 0 0 / 3 + 2 * A 1 1 * B 1 1 / 3 +
    A 0 1 * B 1 0 / 3 * phase (-Real.log 2) z +
    2 * A 1 0 * B 0 1 / 3 * phase (Real.log 2) z
```

**theorem** `ChatgptAudit.FiniteKMS016.kmsFunction_entire` (proof elided · prova elidida)

```lean
theorem kmsFunction_entire (A B : Matrix (Fin 2) (Fin 2) ℂ) :
    Differentiable ℂ (kmsFunction A B) := …
```

**theorem** `ChatgptAudit.FiniteKMS016.phase_log2_upper` (proof elided · prova elidida)

```lean
theorem phase_log2_upper (t : ℝ) :
    phase (Real.log 2) ((t : ℂ)+I) = phase (Real.log 2) t / 2 := …
```

**theorem** `ChatgptAudit.FiniteKMS016.phase_neglog2_upper` (proof elided · prova elidida)

```lean
theorem phase_neglog2_upper (t : ℝ) :
    phase (-Real.log 2) ((t : ℂ)+I) = 2 * phase (-Real.log 2) t := …
```

**theorem** `ChatgptAudit.FiniteKMS016.phase_neg_parameter` (proof elided · prova elidida)

```lean
theorem phase_neg_parameter (a t : ℝ) : phase a (-t : ℝ) = phase (-a) t := …
```

**theorem** `ChatgptAudit.FiniteKMS016.kmsFunction_upper_swaps_order` (proof elided · prova elidida)

```lean
theorem kmsFunction_upper_swaps_order (A B : Matrix (Fin 2) (Fin 2) ℂ) (t : ℝ) :
    kmsFunction A B ((t : ℂ)+I) = kmsFunction B A (-t : ℝ) := …
```

**theorem** `ChatgptAudit.FiniteKMS016.kmsFunction_strip_bound` (proof elided · prova elidida)

```lean
theorem kmsFunction_strip_bound (A B : Matrix (Fin 2) (Fin 2) ℂ) :
    ∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → z.im ≤ 1 → ‖kmsFunction A B z‖ ≤ M := …
```

**theorem** `ChatgptAudit.FiniteKMS016.phase_log2_nontrivial` (proof elided · prova elidida)

```lean
theorem phase_log2_nontrivial : phase (Real.log 2) (Real.pi / Real.log 2 : ℝ) = -1 := …
```

### `TGLExt.O16.FourierLightRayBridge` · v375 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/FourierLightRayBridge.lean)

> A2.2: explicit Fourier bridge to the existing continuous modular graph.
> No physical identification, half-sided isotony, or uniqueness of 2*pi is assumed proved.

**abbrev** `ChatgptAudit.FourierBridge016.fourierUnitary`

```lean
abbrev fourierUnitary : L2R ≃ₗᵢ[ℂ] L2R := Lp.fourierTransformₗᵢ ℝ ℂ
```

**theorem** `ChatgptAudit.FourierBridge016.dilation_eq_shift` (proof elided · prova elidida)

```lean
theorem dilation_eq_shift (s : ℝ) (f : L2R) : D s f = shift s f := …
```

**theorem** `ChatgptAudit.FourierBridge016.fourier_dilation` (proof elided · prova elidida)

```lean
theorem fourier_dilation (s : ℝ) (f : L2R) :
    fourierUnitary (D s f) = characterMultiplier (2 * Real.pi * s) (fourierUnitary f) := …
```

**def** `ChatgptAudit.FourierBridge016.c0`

```lean
def c0 : ℝ := 2 * Real.pi ^ 2
```

**theorem** `ChatgptAudit.FourierBridge016.c0_pos` (proof elided · prova elidida)

```lean
theorem c0_pos : 0 < c0 := …
```

**theorem** `ChatgptAudit.FourierBridge016.fourier_bw_candidate` (proof elided · prova elidida)

```lean
theorem fourier_bw_candidate (t : ℝ) (f : L2R) :
    fourierUnitary (D (2 * Real.pi * t) f) =
      characterMultiplier (2 * c0 * t) (fourierUnitary f) := …
```

**def** `ChatgptAudit.FourierBridge016.deltaSymbol`

```lean
def deltaSymbol (c x : ℝ) : ℝ := Real.exp (-(2 * c) * x)
```

**theorem** `ChatgptAudit.FourierBridge016.deltaSymbol_pos` (proof elided · prova elidida)

```lean
theorem deltaSymbol_pos (c x : ℝ) : 0 < deltaSymbol c x := …
```

**theorem** `ChatgptAudit.FourierBridge016.phase_eq_log_delta` (proof elided · prova elidida)

```lean
theorem phase_eq_log_delta (c t x : ℝ) :
    characterPhase (2 * c * t) x =
      Complex.exp ((t : ℂ) * Complex.I * (Real.log (deltaSymbol c x) : ℂ)) := …
```

**theorem** `ChatgptAudit.FourierBridge016.delta_graph_symbol` (proof elided · prova elidida)

```lean
theorem delta_graph_symbol (c : ℝ) (f g : SpectralHilbert) :
    (f, g) ∈ (continuousModularDelta c).graph ↔
      g =ᵐ[volume] fun x => (deltaSymbol c x : ℂ) * f x := …
```

**theorem** `ChatgptAudit.FourierBridge016.delta_domain_symbol` (proof elided · prova elidida)

```lean
theorem delta_domain_symbol (c : ℝ) (f : SpectralHilbert) :
    f ∈ (continuousModularDelta c).domain ↔
      MemLp (fun x => (deltaSymbol c x : ℂ) * f x) 2 (volume : Measure ℝ) := …
```

**theorem** `ChatgptAudit.FourierBridge016.fourier_bw_log_phase` (proof elided · prova elidida)

```lean
theorem fourier_bw_log_phase (t : ℝ) (f : L2R) :
    fourierUnitary (D (2 * Real.pi * t) f) =ᵐ[volume]
      fun x => Complex.exp ((t : ℂ) * Complex.I *
        (Real.log (deltaSymbol c0 x) : ℂ)) * fourierUnitary f x := …
```

**theorem** `ChatgptAudit.FourierBridge016.c0_unique_coefficient` (proof elided · prova elidida)

```lean
theorem c0_unique_coefficient (c : ℝ) (h : 2 * c = 4 * Real.pi ^ 2) : c = c0 := …
```

**theorem** `ChatgptAudit.FourierBridge016.standard_membership_fourier` (proof elided · prova elidida)

```lean
theorem standard_membership_fourier (c : ℝ) (f : L2R) :
    fourierUnitary f ∈ (continuousStandardSubspace c).toClosedSubmodule ↔
      ∃ hf : fourierUnitary f ∈ (continuousModularOperator c).domain,
        continuousModularTomita c ⟨fourierUnitary f, hf⟩ = fourierUnitary f := …
```

### `TGLExt.O16.FourierStandardTransport_v3` · v375 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/FourierStandardTransport_v3.lean)

**instance** `ChatgptAudit.FourierBridge016.instLocalFourierStandardTransportv31`

```lean
local instance instLocalFourierStandardTransportv31 : Module ℝ SpectralHilbert := NormedSpace.complexToReal.toModule
```

**instance** `ChatgptAudit.FourierBridge016.instLocalFourierStandardTransportv32`

```lean
local instance instLocalFourierStandardTransportv32 : NormedSpace ℝ SpectralHilbert := NormedSpace.complexToReal
```

**abbrev** `ChatgptAudit.FourierBridge016.inverseFourierReal`

```lean
abbrev inverseFourierReal : SpectralHilbert ≃L[ℝ] SpectralHilbert :=
  fourierUnitary.symm.toContinuousLinearEquiv.restrictScalars ℝ
```

**theorem** `ChatgptAudit.FourierBridge016.inverseFourier_mulI` (proof elided · prova elidida)

```lean
theorem inverseFourier_mulI (S : ClosedSubmodule ℝ SpectralHilbert) :
    S.mulI.mapEquiv inverseFourierReal = (S.mapEquiv inverseFourierReal).mulI := …
```

**def** `ChatgptAudit.FourierBridge016.rapidityStandardSubspace`

```lean
def rapidityStandardSubspace (c : ℝ) : StandardSubspace SpectralHilbert where
  toClosedSubmodule := (continuousStandardSubspace c).toClosedSubmodule.mapEquiv inverseFourierReal
  IsSeparating := by
    rw [← inverseFourier_mulI, ← ClosedSubmodule.mapEquiv_inf_eq,
      (continuousStandardSubspace c).IsSeparating, ClosedSubmodule.mapEquiv_bot_eq_bot]
  IsCyclic := by
    rw [← inverseFourier_mulI, ← ClosedSubmodule.mapEquiv_sup_eq,
      (continuousStandardSubspace c).IsCyclic, ClosedSubmodule.mapEquiv_top_eq_top]
```

**theorem** `ChatgptAudit.FourierBridge016.rapidity_standard_mem` (proof elided · prova elidida)

```lean
theorem rapidity_standard_mem (c : ℝ) (f : SpectralHilbert) :
    f ∈ (rapidityStandardSubspace c).toClosedSubmodule ↔
      fourierUnitary f ∈ (continuousStandardSubspace c).toClosedSubmodule := …
```

**theorem** `ChatgptAudit.FourierBridge016.rapidity_standard_fixed` (proof elided · prova elidida)

```lean
theorem rapidity_standard_fixed (c : ℝ) (f : SpectralHilbert) :
    f ∈ (rapidityStandardSubspace c).toClosedSubmodule ↔
      ∃ hf : fourierUnitary f ∈ (continuousModularOperator c).domain,
        continuousModularTomita c ⟨fourierUnitary f, hf⟩ = fourierUnitary f := …
```

**def** `ChatgptAudit.FourierBridge016.rapidityDeltaGraph`

> Full unbounded graph transported by the actual Fourier equivalence.

```lean
def rapidityDeltaGraph (c : ℝ) : Set (SpectralHilbert × SpectralHilbert) :=
  {fg | (fourierUnitary fg.1, fourierUnitary fg.2) ∈ (continuousModularDelta c).graph}
```

**theorem** `ChatgptAudit.FourierBridge016.rapidity_delta_graph` (proof elided · prova elidida)

```lean
theorem rapidity_delta_graph (c : ℝ) (f g : SpectralHilbert) :
    (f, g) ∈ rapidityDeltaGraph c ↔
      fourierUnitary g =ᵐ[volume]
        fun x => (deltaSymbol c x : ℂ) * fourierUnitary f x := …
```

**theorem** `ChatgptAudit.FourierBridge016.rapidity_delta_domain` (proof elided · prova elidida)

```lean
theorem rapidity_delta_domain (c : ℝ) (f : SpectralHilbert) :
    (∃ g, (f, g) ∈ rapidityDeltaGraph c) ↔
      fourierUnitary f ∈ (continuousModularDelta c).domain := …
```

### `TGLExt.O16.GudermannSpectral` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/GudermannSpectral.lean)

**def** `ChatgptAudit.Gudermann016.gd`

> Spectral, dimensionless coordinate; not surface gravity.

```lean
def gd (x : ℝ) : ℝ := Real.arcsin (Real.tanh x)
```

**theorem** `ChatgptAudit.Gudermann016.gd_mem_principal` (proof elided · prova elidida)

```lean
theorem gd_mem_principal (x : ℝ) :
    gd x ∈ Set.Icc (-(Real.pi/2)) (Real.pi/2) := …
```

**theorem** `ChatgptAudit.Gudermann016.sin_gd` (proof elided · prova elidida)

```lean
theorem sin_gd (x : ℝ) : Real.sin (gd x) = Real.tanh x := …
```

**theorem** `ChatgptAudit.Gudermann016.spectral_q_is_sine` (proof elided · prova elidida)

```lean
theorem spectral_q_is_sine (kappa : ℝ) :
    TGLExt.qKappa kappa = Real.sin (gd (kappa/2)) := …
```

**theorem** `ChatgptAudit.Gudermann016.spectral_q_iff_principal` (proof elided · prova elidida)

```lean
theorem spectral_q_iff_principal (kappa theta : ℝ)
    (hl : -(Real.pi/2) ≤ theta) (hu : theta ≤ Real.pi/2) :
    TGLExt.qKappa kappa = Real.sin theta ↔ theta = gd (kappa/2) := …
```

**theorem** `ChatgptAudit.Gudermann016.spectral_alpha_is_cosine` (proof elided · prova elidida)

```lean
theorem spectral_alpha_is_cosine (kappa : ℝ) :
    TGLExt.alphaKappa kappa = Real.cos (gd (kappa/2)) := …
```

**theorem** `ChatgptAudit.Gudermann016.unrestricted_branch_counterexample` (proof elided · prova elidida)

> The unrestricted equivalence is false: the sine does not select a branch.

```lean
theorem unrestricted_branch_counterexample :
    TGLExt.qKappa 0 = Real.sin (2*Real.pi) ∧ 2*Real.pi ≠ gd (0/2) := …
```

### `TGLExt.O16.HorizonDataReuse_Integration_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/HorizonDataReuse_Integration_v2.lean)

**theorem** `TGLExt.ContratoQGv31.ContratoH3.data_fields_same_horizon` (proof elided · prova elidida)

> The exported data uses exactly this H3 contract's H2 horizon.

```lean
theorem data_fields_same_horizon (C : ContratoH3 W R N T)
    {psi : W.H} (hpsi : psi ∈ C.admissible) (x : Fin 4 → ℝ)
    (c d : ℝ) (htheta : C.theta psi (x+d • nullDir)=0) :
    (C.toHorizonData hpsi x c d htheta).kappa=C.H2.kappa ∧
    (C.toHorizonData hpsi x c d htheta).G=C.G ∧
    (C.toHorizonData hpsi x c d htheta).dS=2*Real.pi*windowCharge T psi x c d := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.data_temperature_from_same_period` (proof elided · prova elidida)

```lean
theorem data_temperature_from_same_period (C : ContratoH3 W R N T)
    {psi : W.H} (hpsi : psi ∈ C.admissible) (x : Fin 4 → ℝ)
    (c d period : ℝ) (htheta : C.theta psi (x+d • nullDir)=0)
    (hp : 0 < period)
    (hperiod : ChatgptAudit.PolarPeriod016.AngularQuotientFaithful C.H2.kappa period) :
    (C.toHorizonData hpsi x c d htheta).kappa/(2*Real.pi)=1/period := …
```

### `TGLExt.O16.IdempotentDephasing_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/IdempotentDephasing_v2.lean)

**theorem** `ORDEM016.EquationOfTruth.IdempotentDephasing.exp_mul_of_eigenfactor` (proof elided · prova elidida)

> Series proof: multiplication by an exponential on a right eigenfactor.

```lean
theorem exp_mul_of_eigenfactor (a b : A) (u : ℝ) (h : a*b = u • b) :
    NormedSpace.exp a * b = Real.exp u • b := …
```

**theorem** `ORDEM016.EquationOfTruth.IdempotentDephasing.exp_complement_idempotent` (proof elided · prova elidida)

> Complementary idempotents split the entire Banach-algebra exponential.

```lean
theorem exp_complement_idempotent (e : A) (he : e*e=e) (s : ℝ) :
    NormedSpace.exp ((-s) • (1-e)) = e + Real.exp (-s) • (1-e) := …
```

### `TGLExt.O16.InfiniteLimitUniformControl_v2` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/InfiniteLimitUniformControl_v2.lean)

**def** `ORDEM016.EquationOfTruth.InfiniteLimitControl.spectralLimit`

```lean
def spectralLimit (u : ℝ) : ℝ := if u=0 then 1 else 0
```

**theorem** `ORDEM016.EquationOfTruth.InfiniteLimitControl.scalar_pointwise_limit` (proof elided · prova elidida)

> Pointwise scalar convergence is valid, including the zero mode.

```lean
theorem scalar_pointwise_limit (u : ℝ) (hu : 0 ≤ u) :
    Tendsto (fun s : ℝ => Real.exp (-(s*u))) atTop (𝓝 (spectralLimit u)) := …
```

**theorem** `ORDEM016.EquationOfTruth.InfiniteLimitControl.uniform_error_lower_bound` (proof elided · prova elidida)

> At every nonnegative time a positive spectral value retains error above exp(-1).

```lean
theorem uniform_error_lower_bound (s : ℝ) (hs : 0 ≤ s) :
    ∃ u ∈ Ioc (0:ℝ) 1, Real.exp (-1) < |Real.exp (-(s*u))-spectralLimit u| := …
```

**theorem** `ORDEM016.EquationOfTruth.InfiniteLimitControl.no_uniform_small_error` (proof elided · prova elidida)

> Thus even a fixed positive uniform tolerance cannot be achieved on [0,1].

```lean
theorem no_uniform_small_error :
    ¬ ∃ s : ℝ, 0 ≤ s ∧ ∀ u ∈ Icc (0:ℝ) 1,
      |Real.exp (-(s*u))-spectralLimit u| < Real.exp (-1) := …
```

### `TGLExt.O16.InscriptionBridge_Integration_v2` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/InscriptionBridge_Integration_v2.lean)

**def** `ORDEM016.EquationOfTruth.inscriptionForm`

> INPUT/ONTO compatibility: content is x; the selected form is equality of readings.
> The v368 nome is content, not the v336 NameInstrument.read.

```lean
def inscriptionForm (H : E →L[𝕜] E) [H.ker.HasOrthogonalProjection]
    (r x : E) : Prop := reading H x = reading H r
```

**theorem** `ORDEM016.EquationOfTruth.flow_preserves_inscription_form` (proof elided · prova elidida)

```lean
theorem flow_preserves_inscription_form (H : E →L[𝕜] E)
    [H.ker.HasOrthogonalProjection] (hH : IsSelfAdjoint H) (r : E) (s : ℝ) :
    ∀ x, inscriptionForm H r x → inscriptionForm H r (T H s x) := …
```

**def** `ORDEM016.EquationOfTruth.transportedInscription`

```lean
def transportedInscription (H : E →L[𝕜] E) [H.ker.HasOrthogonalProjection]
    (hH : IsSelfAdjoint H) (r : E) (s : ℝ) :
    TGLExt.NameIsTheContent.Inscricao E (inscriptionForm H r) :=
  TGLExt.NameIsTheContent.travessia (T H s) (flow_preserves_inscription_form H hH r s) ⟨r,rfl⟩
```

**theorem** `ORDEM016.EquationOfTruth.inscription_form_survives` (proof elided · prova elidida)

```lean
theorem inscription_form_survives (H : E →L[𝕜] E)
    [H.ker.HasOrthogonalProjection] (hH : IsSelfAdjoint H) (r : E) (s : ℝ) :
    TGLExt.NameIsTheContent.identidade E (inscriptionForm H r)
      (transportedInscription H hH r s).conteudo := …
```

**theorem** `ORDEM016.EquationOfTruth.transported_name_eq_flow` (proof elided · prova elidida)

```lean
theorem transported_name_eq_flow (H : E →L[𝕜] E)
    [H.ker.HasOrthogonalProjection] (hH : IsSelfAdjoint H) (r : E) (s : ℝ) :
    TGLExt.NameIsTheContent.nome (transportedInscription H hH r s) = T H s r := …
```

**theorem** `ORDEM016.EquationOfTruth.positive_time_changes_nonfixed_content` (proof elided · prova elidida)

```lean
theorem positive_time_changes_nonfixed_content [FiniteDimensional 𝕜 E]
    (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    (hpos : ∀ x, 0 ≤ RCLike.re ⟪x,H x⟫_𝕜) (r : E) (hr : r ∉ H.ker) :
    ∃ s : ℝ, 0 < s ∧ T H s r ≠ r := …
```

**theorem** `ORDEM016.EquationOfTruth.same_form_changed_name` (proof elided · prova elidida)

```lean
theorem same_form_changed_name [FiniteDimensional 𝕜 E]
    (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    (hpos : ∀ x, 0 ≤ RCLike.re ⟪x,H x⟫_𝕜) (r : E) (hr : r ∉ H.ker) :
    ∃ s : ℝ, 0 < s ∧
      inscriptionForm H r (transportedInscription H hH r s).conteudo ∧
      TGLExt.NameIsTheContent.nome (transportedInscription H hH r s) ≠ r := …
```

### `TGLExt.O16.IntegrationAudit_Integration_v2` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/IntegrationAudit_Integration_v2.lean)

### `TGLExt.O16.IsometricCocycleSpectrum_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/IsometricCocycleSpectrum_v2.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.isometric_fiber_shift_no_eigen` (proof elided · prova elidida)

> Norm preservation suffices; no trivialization of a helicity cocycle is assumed.
> The hypothesis specifies a candidate eigenvector through its almost-everywhere action.
> It does not construct the physical helicity representation or its measurability.

```lean
theorem isometric_fiber_shift_no_eigen
    (C : ℝ → MomentumCoordinates → (E →ₗᵢ[ℂ] E))
    (f : Lp E 2 momentumMeasure)
    (h : ∀ s : ℝ, ∃ c : ℂ, ‖c‖=1 ∧
      (fun y => C s y (f (coordinateShift (-s) y))) =ᵐ[momentumMeasure]
        (fun y => c • f y)) : f=0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.integer_isometric_fiber_shift_no_eigen` (proof elided · prova elidida)

> Integer shifts alone already rule out a nonzero finite-norm eigenvector.

```lean
theorem integer_isometric_fiber_shift_no_eigen
    (C : ℤ → MomentumCoordinates → (E →ₗᵢ[ℂ] E))
    (f : Lp E 2 momentumMeasure)
    (h : ∀ n : ℤ, ∃ c : ℂ, ‖c‖=1 ∧
      (fun y => C n y (f (y.1,y.2+n))) =ᵐ[momentumMeasure]
        (fun y => c • f y)) : f=0 := …
```

### `TGLExt.O16.KMSStripConditional` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/KMSStripConditional.lean)

**theorem** `ChatgptAudit.KMSStrip016.kms_rescale_existing` (proof elided · prova elidida)

```lean
theorem kms_rescale_existing {W : TGLSpecificAQFTWitness} {α : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)} {β : ℝ}
    (h : KMSAt W α β) {c : ℝ} (hc : 0 < c) :
    KMSAt W (fun τ => α (c * τ)) (β / c) := …
```

**theorem** `ChatgptAudit.KMSStrip016.boost_rapidity_kms_from_modular` (proof elided · prova elidida)

> Conditional bridge: the regional modular strip and the BW identification
> are explicit hypotheses. The periodic circle alone supplies neither.

```lean
theorem boost_rapidity_kms_from_modular {W : TGLSpecificAQFTWitness}
    (D B : ℝ → (W.H ≃ₗᵢ[ℂ] W.H))
    (H_regional_modular_strip : KMSAt W (fun t => D (-t)) 1)
    (H_modular_equals_geometric : ∀ t, D t = B (-(2*Real.pi*t))) :
    KMSAt W B (2*Real.pi) := …
```

**theorem** `ChatgptAudit.KMSStrip016.killing_kms_from_modular` (proof elided · prova elidida)

```lean
theorem killing_kms_from_modular {W : TGLSpecificAQFTWitness}
    (D B : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)) (kappa : ℝ) (hk : 0 < kappa)
    (H_regional_modular_strip : KMSAt W (fun t => D (-t)) 1)
    (H_modular_equals_geometric : ∀ t, D t = B (-(2*Real.pi*t))) :
    KMSAt W (fun tau => B (kappa*tau)) (2*Real.pi/kappa) := …
```

### `TGLExt.O16.LightRayAnalyticCore_v3` · v375 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayAnalyticCore_v3.lean)

> A2.3.a: analytic ingredients only. Density and closure in K remain separate obligations.

**def** `ChatgptAudit.LightRayCore016.multiplier`

```lean
def multiplier (a : ℝ) (z : ℂ) : ℂ := Complex.exp (Complex.I * (a : ℂ) * Complex.exp z)
```

**def** `ChatgptAudit.LightRayCore016.twistedGaussian`

```lean
def twistedGaussian (b r : ℝ) (z : ℂ) : ℂ :=
  Complex.exp (-(b : ℂ) * (z - (r : ℂ) - Complex.I * ((Real.pi / 2 : ℝ) : ℂ)) ^ 2)
```

**theorem** `ChatgptAudit.LightRayCore016.multiplier_entire` (proof elided · prova elidida)

```lean
theorem multiplier_entire (a : ℝ) : Differentiable ℂ (multiplier a) := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_entire` (proof elided · prova elidida)

```lean
theorem gaussian_entire (b r : ℝ) : Differentiable ℂ (twistedGaussian b r) := …
```

**theorem** `ChatgptAudit.LightRayCore016.multiplier_strip_norm` (proof elided · prova elidida)

```lean
theorem multiplier_strip_norm (a x y : ℝ) :
    ‖multiplier a ((x : ℂ) + Complex.I * (y : ℂ))‖ =
      Real.exp (-a * Real.exp x * Real.sin y) := …
```

**theorem** `ChatgptAudit.LightRayCore016.multiplier_strip_contraction` (proof elided · prova elidida)

```lean
theorem multiplier_strip_contraction (a x y : ℝ)
    (ha : 0 ≤ a) (hy0 : 0 ≤ y) (hypi : y ≤ Real.pi) :
    ‖multiplier a ((x : ℂ) + Complex.I * (y : ℂ))‖ ≤ 1 := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_twist` (proof elided · prova elidida)

```lean
theorem gaussian_twist (b r x : ℝ) :
    twistedGaussian b r ((x : ℂ) + Complex.I * (Real.pi : ℂ)) =
      star (twistedGaussian b r (x : ℂ)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.multiplier_twist` (proof elided · prova elidida)

```lean
theorem multiplier_twist (a x : ℝ) :
    multiplier a ((x : ℂ) + Complex.I * (Real.pi : ℂ)) =
      star (multiplier a (x : ℂ)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.product_twist` (proof elided · prova elidida)

```lean
theorem product_twist (a b r x : ℝ) :
    multiplier a ((x : ℂ) + Complex.I * (Real.pi : ℂ)) *
      twistedGaussian b r ((x : ℂ) + Complex.I * (Real.pi : ℂ)) =
      star (multiplier a (x : ℂ) * twistedGaussian b r (x : ℂ)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_real_norm` (proof elided · prova elidida)

```lean
theorem gaussian_real_norm (b r x : ℝ) :
    ‖twistedGaussian b r (x : ℂ)‖ =
      Real.exp (-b * (x-r)^2 + b * (Real.pi/2)^2) := …
```

### `TGLExt.O16.LightRayBoundaryBalance_v3` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayBoundaryBalance_v3.lean)

**theorem** `ChatgptAudit.LightRayCore016.spectral_slice_integrable` (proof elided · prova elidida)

```lean
theorem spectral_slice_integrable (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b)
    (r p y : ℝ) (hy0 : 0 ≤ y) (hy : y ≤ Real.pi) :
    Integrable (fun x : ℝ => spectralIntegrand a b r p ((x : ℂ) + (y : ℂ)*I)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.spectral_contour_shift` (proof elided · prova elidida)

```lean
theorem spectral_contour_shift (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (r p : ℝ) :
    (∫ x : ℝ, spectralIntegrand a b r p ((x : ℂ) + (Real.pi : ℂ)*I)) =
      ∫ x : ℝ, spectralIntegrand a b r p (x : ℂ) := …
```

**theorem** `ChatgptAudit.LightRayCore016.spectral_top_factor` (proof elided · prova elidida)

```lean
theorem spectral_top_factor (a b r p x : ℝ) :
    spectralIntegrand a b r p ((x : ℂ) + (Real.pi : ℂ)*I) =
      (Real.exp (2*Real.pi^2*p) : ℂ) *
        (exp (-2*(Real.pi : ℂ)*I*(p : ℂ)*(x : ℂ)) *
          star (multiplier a (x : ℂ) * twistedGaussian b r (x : ℂ))) := …
```

**theorem** `ChatgptAudit.LightRayCore016.spectral_boundary_balance` (proof elided · prova elidida)

```lean
theorem spectral_boundary_balance (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (r p : ℝ) :
    (∫ x : ℝ, exp (-2*(Real.pi : ℂ)*I*(p : ℂ)*(x : ℂ)) *
      (multiplier a (x : ℂ) * twistedGaussian b r (x : ℂ))) =
    (Real.exp (2*Real.pi^2*p) : ℂ) *
      (∫ x : ℝ, exp (-2*(Real.pi : ℂ)*I*(p : ℂ)*(x : ℂ)) *
        star (multiplier a (x : ℂ) * twistedGaussian b r (x : ℂ))) := …
```

### `TGLExt.O16.LightRayContourTransport_v2` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayContourTransport_v2.lean)

**def** `ChatgptAudit.LightRayCore016.verticalDifference`

```lean
def verticalDifference (F : ℂ → ℂ) (w T : ℝ) : ℂ :=
  I * (∫ y : ℝ in (0:ℝ)..w, F ((T : ℂ) + (y : ℂ) * I)) -
  I * (∫ y : ℝ in (0:ℝ)..w, F ((-T : ℝ) + (y : ℂ) * I))
```

**theorem** `ChatgptAudit.LightRayCore016.rectangle_identity` (proof elided · prova elidida)

```lean
theorem rectangle_identity (F : ℂ → ℂ) (hF : Differentiable ℂ F) (w T : ℝ) :
    (∫ x : ℝ in -T..T, F (x : ℂ)) -
      (∫ x : ℝ in -T..T, F ((x : ℂ) + (w : ℂ) * I)) +
      verticalDifference F w T = 0 := …
```

**theorem** `ChatgptAudit.LightRayCore016.horizontal_integral_eq_of_vertical_limit` (proof elided · prova elidida)

> No Hardy theorem is assumed: this is exactly Cauchy plus three explicit limits.

```lean
theorem horizontal_integral_eq_of_vertical_limit
    (F : ℂ → ℂ) (hF : Differentiable ℂ F) (w : ℝ)
    (h0 : Integrable (fun x : ℝ => F (x : ℂ)))
    (hw : Integrable (fun x : ℝ => F ((x : ℂ) + (w : ℂ) * I)))
    (hv : Tendsto (verticalDifference F w) atTop (𝓝 0)) :
    (∫ x : ℝ, F ((x : ℂ) + (w : ℂ) * I)) = ∫ x : ℝ, F (x : ℂ) := …
```

### `TGLExt.O16.LightRayCoreExtension_v2` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayCoreExtension_v2.lean)

**instance** `ChatgptAudit.LightRayCore016.instModuleRealSHCoreExt`

```lean
local instance instModuleRealSHCoreExt : Module ℝ SpectralHilbert := NormedSpace.complexToReal.toModule
```

**instance** `ChatgptAudit.LightRayCore016.instNormedSpaceRealSHCoreExt`

```lean
local instance instNormedSpaceRealSHCoreExt : NormedSpace ℝ SpectralHilbert := NormedSpace.complexToReal
```

**theorem** `ChatgptAudit.LightRayCore016.product_core_ae` (proof elided · prova elidida)

```lean
theorem product_core_ae (a b r : ℝ) (ha : 0 ≤ a) (hb : 0 < b) :
    productCore a b r ha hb =ᵐ[volume]
      fun x : ℝ => multiplier a (x : ℂ) * twistedGaussian b r (x : ℂ) := …
```

**theorem** `ChatgptAudit.LightRayCore016.multiplier_eq_transSymbol` (proof elided · prova elidida)

```lean
theorem multiplier_eq_transSymbol (a x : ℝ) : multiplier a (x : ℂ) = transSymbol a x := …
```

**theorem** `ChatgptAudit.LightRayCore016.U_gaussian_core` (proof elided · prova elidida)

```lean
theorem U_gaussian_core (a b r : ℝ) (ha : 0 ≤ a) (hb : 0 < b) :
    U a (productCore 0 b r le_rfl hb) = productCore a b r ha hb := …
```

**theorem** `ChatgptAudit.LightRayCore016.halfline_isotony_of_gaussian_density` (proof elided · prova elidida)

> Only density is assumed here; the core action, weighted domain and closed extension are proved.

```lean
theorem halfline_isotony_of_gaussian_density (b : ℝ) (hb : 0 < b)
    (hdensity : ((rapidityStandardSubspace (2*Real.pi^2)).toClosedSubmodule : Set SpectralHilbert) ⊆
      closure ((Submodule.span ℝ (Set.range (fun r : ℝ => productCore 0 b r le_rfl hb))) : Set SpectralHilbert))
    (a : ℝ) (ha : 0 ≤ a) (f : SpectralHilbert)
    (hf : f ∈ (rapidityStandardSubspace (2*Real.pi^2)).toClosedSubmodule) :
    U a f ∈ (rapidityStandardSubspace (2*Real.pi^2)).toClosedSubmodule := …
```

### `TGLExt.O16.LightRayCoreMembership` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayCoreMembership.lean)

**instance** `ChatgptAudit.LightRayCore016.instLocalLightRayCoreMembership1`

```lean
local instance instLocalLightRayCoreMembership1 : Module ℝ SpectralHilbert := NormedSpace.complexToReal.toModule
```

**instance** `ChatgptAudit.LightRayCore016.instLocalLightRayCoreMembership2`

```lean
local instance instLocalLightRayCoreMembership2 : NormedSpace ℝ SpectralHilbert := NormedSpace.complexToReal
```

**theorem** `ChatgptAudit.LightRayCore016.spectral_balance_mem_standard` (proof elided · prova elidida)

> The pointwise balance pays the actual weighted domain obligation, using Jf as witness.

```lean
theorem spectral_balance_mem_standard (c : ℝ) (f : SpectralHilbert)
    (h : f =ᵐ[volume] fun x => (Real.exp (c*x) : ℂ) * star (f (-x))) :
    f ∈ (continuousStandardSubspace c).toClosedSubmodule := …
```

**def** `ChatgptAudit.LightRayCore016.productCore`

```lean
def productCore (a b r : ℝ) (ha : 0 ≤ a) (hb : 0 < b) : SpectralHilbert :=
  (show MemLp (fun x : ℝ => multiplier a (x : ℂ) * twistedGaussian b r (x : ℂ))
    2 (volume : Measure ℝ) from by
      simpa using product_slice_memLp a b ha hb r 0 le_rfl Real.pi_pos.le).toLp _
```

**theorem** `ChatgptAudit.LightRayCore016.product_core_fourier_balance` (proof elided · prova elidida)

```lean
theorem product_core_fourier_balance (a b r : ℝ) (ha : 0 ≤ a) (hb : 0 < b) :
    fourierUnitary (productCore a b r ha hb) =ᵐ[volume]
      fun x => (Real.exp ((2*Real.pi^2)*x) : ℂ) *
        star (fourierUnitary (productCore a b r ha hb) (-x)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.product_core_mem_rapidity_standard` (proof elided · prova elidida)

```lean
theorem product_core_mem_rapidity_standard (a b r : ℝ) (ha : 0 ≤ a) (hb : 0 < b) :
    productCore a b r ha hb ∈ (rapidityStandardSubspace (2*Real.pi^2)).toClosedSubmodule := …
```

### `TGLExt.O16.LightRayDensitySeparation_v2` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayDensitySeparation_v2.lean)

**instance** `ChatgptAudit.LightRayCore016.instModuleRealSHDensSep`

```lean
local instance instModuleRealSHDensSep : Module ℝ SpectralHilbert := NormedSpace.complexToReal.toModule
```

**instance** `ChatgptAudit.LightRayCore016.instNormedSpaceRealSHDensSep`

```lean
local instance instNormedSpaceRealSHDensSep : NormedSpace ℝ SpectralHilbert := NormedSpace.complexToReal
```

**theorem** `ChatgptAudit.LightRayCore016.continuous_standard_balance` (proof elided · prova elidida)

```lean
theorem continuous_standard_balance (c : ℝ) (H : SpectralHilbert)
    (hH : H ∈ (continuousStandardSubspace c).toClosedSubmodule) :
    H =ᵐ[volume] fun p => (Real.exp (c*p) : ℂ) * star (H (-p)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.reflected_conjugate_integrable` (proof elided · prova elidida)

```lean
theorem reflected_conjugate_integrable (q : ℝ → ℂ) (hq : Integrable q) :
    Integrable (reflectedConjugate q) := …
```

**theorem** `ChatgptAudit.LightRayCore016.spectral_weighted_product_reflection` (proof elided · prova elidida)

```lean
theorem spectral_weighted_product_reflection (c : ℝ) (H : SpectralHilbert) (g : ℝ → ℝ)
    (hH : H ∈ (continuousStandardSubspace c).toClosedSubmodule)
    (hg : ∀ p, g (-p) = Real.exp (-c*p)*g p) :
    reflectedConjugate (fun p => star (H p) * (g p : ℂ)) =ᵐ[volume]
      fun p => (Real.exp (-2*c*p) : ℂ) * (star (H p) * (g p : ℂ)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.weighted_real_fourier_separates_standard` (proof elided · prova elidida)

> The positive weight separates K using only real Fourier data; its hypotheses are explicit.

```lean
theorem weighted_real_fourier_separates_standard (c : ℝ) (H : SpectralHilbert) (g : ℝ → ℝ)
    (hH : H ∈ (continuousStandardSubspace c).toClosedSubmodule)
    (hg2 : MemLp (fun p => (g p : ℂ)) 2 (volume : Measure ℝ))
    (hgpos : ∀ᵐ p : ℝ ∂volume, 0 < g p)
    (hgref : ∀ p, g (-p) = Real.exp (-c*p)*g p)
    (hreal : ∀ r, (𝓕 (fun p => star (H p) * (g p : ℂ)) r).re = 0) : H = 0 := …
```

### `TGLExt.O16.LightRayFourierBoundary_v2` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayFourierBoundary_v2.lean)

**theorem** `ChatgptAudit.LightRayCore016.fourier_explicit` (proof elided · prova elidida)

```lean
theorem fourier_explicit (f : ℝ → ℂ) (p : ℝ) :
    𝓕 f p = ∫ x : ℝ, exp (-2*(Real.pi : ℂ)*I*(p : ℂ)*(x : ℂ)) * f x := …
```

**theorem** `ChatgptAudit.LightRayCore016.fourier_star_reverse` (proof elided · prova elidida)

```lean
theorem fourier_star_reverse (f : ℝ → ℂ) (p : ℝ) :
    𝓕 (fun x => star (f x)) p = star (𝓕 f (-p)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.product_fourier_modular_balance` (proof elided · prova elidida)

```lean
theorem product_fourier_modular_balance (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (r p : ℝ) :
    𝓕 (fun x : ℝ => multiplier a (x : ℂ) * twistedGaussian b r (x : ℂ)) p =
      (Real.exp ((2*Real.pi^2)*p) : ℂ) *
        star (𝓕 (fun x : ℝ => multiplier a (x : ℂ) * twistedGaussian b r (x : ℂ)) (-p)) := …
```

### `TGLExt.O16.LightRayGaussianDensity_v2` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayGaussianDensity_v2.lean)

**instance** `ChatgptAudit.LightRayCore016.instLocalLightRayGaussianDensityv21`

```lean
local instance instLocalLightRayGaussianDensityv21 : Module ℝ SpectralHilbert := NormedSpace.complexToReal.toModule
```

**instance** `ChatgptAudit.LightRayCore016.instLocalLightRayGaussianDensityv22`

```lean
local instance instLocalLightRayGaussianDensityv22 : NormedSpace ℝ SpectralHilbert := NormedSpace.complexToReal
```

**instance** `ChatgptAudit.LightRayCore016.instLocalLightRayGaussianDensityv23`

```lean
local instance instLocalLightRayGaussianDensityv23 : InnerProductSpace ℝ SpectralHilbert := InnerProductSpace.complexToReal
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_core_real_dense` (proof elided · prova elidida)

> Density in the real standard subspace, not merely complex totality.

```lean
theorem gaussian_core_real_dense (b : ℝ) (hb : 0 < b) :
    ((rapidityStandardSubspace (2*Real.pi^2)).toClosedSubmodule : Set SpectralHilbert) ⊆
      closure ((Submodule.span ℝ (Set.range (fun r : ℝ => productCore 0 b r le_rfl hb))) : Set SpectralHilbert) := …
```

**theorem** `ChatgptAudit.LightRayCore016.halfline_isotony` (proof elided · prova elidida)

> Half-sided isotony for the actual U and actual Fourier-transported standard subspace.

```lean
theorem halfline_isotony (a : ℝ) (ha : 0 ≤ a) (f : SpectralHilbert)
    (hf : f ∈ (rapidityStandardSubspace (2*Real.pi^2)).toClosedSubmodule) :
    U a f ∈ (rapidityStandardSubspace (2*Real.pi^2)).toClosedSubmodule := …
```

### `TGLExt.O16.LightRayGaussianL1` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayGaussianL1.lean)

**theorem** `ChatgptAudit.LightRayCore016.gaussian_slice_integrable` (proof elided · prova elidida)

```lean
theorem gaussian_slice_integrable (b : ℝ) (hb : 0 < b) (r y : ℝ) :
    Integrable (fun x : ℝ => twistedGaussian b r ((x : ℂ) + Complex.I * (y : ℂ))) := …
```

**theorem** `ChatgptAudit.LightRayCore016.product_slice_integrable` (proof elided · prova elidida)

```lean
theorem product_slice_integrable (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (r y : ℝ)
    (hy0 : 0 ≤ y) (hypi : y ≤ Real.pi) :
    Integrable (fun x : ℝ => multiplier a ((x : ℂ) + Complex.I * (y : ℂ)) *
      twistedGaussian b r ((x : ℂ) + Complex.I * (y : ℂ))) := …
```

**theorem** `ChatgptAudit.LightRayCore016.product_uniform_strip_bound` (proof elided · prova elidida)

```lean
theorem product_uniform_strip_bound (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (r x y : ℝ)
    (hy0 : 0 ≤ y) (hypi : y ≤ Real.pi) :
    ‖multiplier a ((x : ℂ) + Complex.I * (y : ℂ)) *
      twistedGaussian b r ((x : ℂ) + Complex.I * (y : ℂ))‖ ≤
      ‖twistedGaussian b r (x : ℂ)‖ := …
```

### `TGLExt.O16.LightRayGaussianL2_v4` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayGaussianL2_v4.lean)

**theorem** `ChatgptAudit.LightRayCore016.gaussian_slice_norm` (proof elided · prova elidida)

```lean
theorem gaussian_slice_norm (b r x y : ℝ) :
    ‖twistedGaussian b r ((x : ℂ) + Complex.I * (y : ℂ))‖ =
      Real.exp (-b * (x-r)^2 + b * (y-Real.pi/2)^2) := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_slice_memLp` (proof elided · prova elidida)

```lean
theorem gaussian_slice_memLp (b : ℝ) (hb : 0 < b) (r y : ℝ) :
    MemLp (fun x : ℝ => twistedGaussian b r ((x : ℂ) + Complex.I * (y : ℂ)))
      2 (volume : Measure ℝ) := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_strip_bound` (proof elided · prova elidida)

```lean
theorem gaussian_strip_bound (b : ℝ) (hb : 0 < b) (r x y : ℝ)
    (hy0 : 0 ≤ y) (hypi : y ≤ Real.pi) :
    ‖twistedGaussian b r ((x : ℂ) + Complex.I * (y : ℂ))‖ ≤
      ‖twistedGaussian b r (x : ℂ)‖ := …
```

**theorem** `ChatgptAudit.LightRayCore016.product_slice_memLp` (proof elided · prova elidida)

```lean
theorem product_slice_memLp (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (r y : ℝ)
    (hy0 : 0 ≤ y) (hypi : y ≤ Real.pi) :
    MemLp (fun x : ℝ => multiplier a ((x : ℂ) + Complex.I * (y : ℂ)) *
      twistedGaussian b r ((x : ℂ) + Complex.I * (y : ℂ))) 2 (volume : Measure ℝ) := …
```

### `TGLExt.O16.LightRayGaussianOrthogonality_v2` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayGaussianOrthogonality_v2.lean)

**instance** `ChatgptAudit.LightRayCore016.instLocalLightRayGaussianOrthogonalityv21`

```lean
local instance instLocalLightRayGaussianOrthogonalityv21 : Module ℝ SpectralHilbert := NormedSpace.complexToReal.toModule
```

**instance** `ChatgptAudit.LightRayCore016.instLocalLightRayGaussianOrthogonalityv22`

```lean
local instance instLocalLightRayGaussianOrthogonalityv22 : NormedSpace ℝ SpectralHilbert := NormedSpace.complexToReal
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_core_fourier_ae` (proof elided · prova elidida)

```lean
theorem gaussian_core_fourier_ae (b : ℝ) (hb : 0 < b) (r : ℝ) :
    fourierUnitary (productCore 0 b r le_rfl hb) =ᵐ[volume]
      fun p => (gaussianSpectralWeight b p : ℂ) *
        exp (-2*(Real.pi : ℂ)*I*(r : ℂ)*(p : ℂ)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_core_inner_fourier` (proof elided · prova elidida)

```lean
theorem gaussian_core_inner_fourier (b : ℝ) (hb : 0 < b) (r : ℝ) (h : SpectralHilbert) :
    inner ℂ h (productCore 0 b r le_rfl hb) =
      𝓕 (fun p => star (fourierUnitary h p) * (gaussianSpectralWeight b p : ℂ)) r := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_core_real_orthogonal_separates` (proof elided · prova elidida)

```lean
theorem gaussian_core_real_orthogonal_separates (b : ℝ) (hb : 0 < b) (h : SpectralHilbert)
    (hK : h ∈ (rapidityStandardSubspace (2*Real.pi^2)).toClosedSubmodule)
    (horth : ∀ r : ℝ, (inner ℂ h (productCore 0 b r le_rfl hb)).re = 0) : h = 0 := …
```

### `TGLExt.O16.LightRayGaussianTransform_v5` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayGaussianTransform_v5.lean)

**def** `ChatgptAudit.LightRayCore016.gaussianSpectralWeight`

```lean
def gaussianSpectralWeight (b p : ℝ) : ℝ :=
  Real.sqrt (Real.pi/b) * Real.exp (-Real.pi^2*p^2/b + Real.pi^2*p)
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_spectral_positive` (proof elided · prova elidida)

```lean
theorem gaussian_spectral_positive (b : ℝ) (hb : 0 < b) (p : ℝ) :
    0 < gaussianSpectralWeight b p := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_spectral_reflection` (proof elided · prova elidida)

```lean
theorem gaussian_spectral_reflection (b p : ℝ) :
    gaussianSpectralWeight b (-p) =
      Real.exp (-(2*Real.pi^2)*p) * gaussianSpectralWeight b p := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_spectral_memLp` (proof elided · prova elidida)

```lean
theorem gaussian_spectral_memLp (b : ℝ) (hb : 0 < b) :
    MemLp (fun p => (gaussianSpectralWeight b p : ℂ)) 2 (volume : Measure ℝ) := …
```

**theorem** `ChatgptAudit.LightRayCore016.twisted_gaussian_fourier` (proof elided · prova elidida)

> The complex contour justification is supplied by the proved quadratic Gaussian integral.

```lean
theorem twisted_gaussian_fourier (b : ℝ) (hb : 0 < b) (r p : ℝ) :
    𝓕 (fun x : ℝ => twistedGaussian b r (x : ℂ)) p =
      (gaussianSpectralWeight b p : ℂ) *
        exp (-2*(Real.pi : ℂ)*I*(r : ℂ)*(p : ℂ)) := …
```

### `TGLExt.O16.LightRayRealFourierUniqueness_v2` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayRealFourierUniqueness_v2.lean)

**def** `ChatgptAudit.LightRayCore016.reflectedConjugate`

```lean
def reflectedConjugate (q : ℝ → ℂ) (p : ℝ) : ℂ := star (q (-p))
```

**theorem** `ChatgptAudit.LightRayCore016.fourier_reflected_conjugate` (proof elided · prova elidida)

```lean
theorem fourier_reflected_conjugate (q : ℝ → ℂ) (r : ℝ) :
    𝓕 (reflectedConjugate q) r = star (𝓕 q r) := …
```

**theorem** `ChatgptAudit.LightRayCore016.fourier_sum_apply` (proof elided · prova elidida)

```lean
theorem fourier_sum_apply (q s : ℝ → ℂ) (hq : Integrable q) (hs : Integrable s) (r : ℝ) :
    𝓕 (q+s) r = 𝓕 q r + 𝓕 s r := …
```

**theorem** `ChatgptAudit.LightRayCore016.real_fourier_zero_implies_antisymmetry` (proof elided · prova elidida)

```lean
theorem real_fourier_zero_implies_antisymmetry (q : ℝ → ℂ)
    (hq : Integrable q) (hs : Integrable (reflectedConjugate q))
    (hreal : ∀ r : ℝ, (𝓕 q r).re = 0) :
    (fun p => q p + reflectedConjugate q p) =ᵐ[volume] (0 : ℝ → ℂ) := …
```

**theorem** `ChatgptAudit.LightRayCore016.positive_reflection_real_fourier_unique` (proof elided · prova elidida)

```lean
theorem positive_reflection_real_fourier_unique (q : ℝ → ℂ) (w : ℝ → ℝ)
    (hq : Integrable q) (hs : Integrable (reflectedConjugate q))
    (hw : ∀ᵐ p : ℝ ∂volume, 0 ≤ w p)
    (hreflection : reflectedConjugate q =ᵐ[volume] fun p => (w p : ℂ) * q p)
    (hreal : ∀ r : ℝ, (𝓕 q r).re = 0) : q =ᵐ[volume] (0 : ℝ → ℂ) := …
```

### `TGLExt.O16.LightRayTwistWidth_v3` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayTwistWidth_v3.lean)

**theorem** `ChatgptAudit.LightRayCore016.multiplier_real_norm_one` (proof elided · prova elidida)

```lean
theorem multiplier_real_norm_one (a x : ℝ) : ‖multiplier a (x : ℂ)‖ = 1 := …
```

**theorem** `ChatgptAudit.LightRayCore016.sine_zero_unique_in_first_period` (proof elided · prova elidida)

```lean
theorem sine_zero_unique_in_first_period (w : ℝ) (hw0 : 0 < w)
    (hw2 : w < 2*Real.pi) (hsin : Real.sin w = 0) : w = Real.pi := …
```

**theorem** `ChatgptAudit.LightRayCore016.twist_at_zero_forces_width` (proof elided · prova elidida)

> Even one boundary point's norm forces the width within the first open period.

```lean
theorem twist_at_zero_forces_width (a w : ℝ) (ha : 0 < a)
    (hw0 : 0 < w) (hw2 : w < 2*Real.pi)
    (ht : multiplier a ((0 : ℂ)+I*(w : ℂ)) = star (multiplier a (0 : ℂ))) :
    w = Real.pi := …
```

**theorem** `ChatgptAudit.LightRayCore016.twist_preserved_iff` (proof elided · prova elidida)

```lean
theorem twist_preserved_iff (a w : ℝ) (ha : 0 < a) (hw0 : 0 < w)
    (hw2 : w < 2*Real.pi) :
    (∀ x : ℝ, multiplier a ((x : ℂ)+I*(w : ℂ)) = star (multiplier a (x : ℂ))) ↔
      w = Real.pi := …
```

**theorem** `ChatgptAudit.LightRayCore016.twist_fails_at_half_width` (proof elided · prova elidida)

```lean
theorem twist_fails_at_half_width (a : ℝ) (ha : 0 < a) :
    multiplier a ((0 : ℂ)+I*(Real.pi/2 : ℝ)) ≠ star (multiplier a (0 : ℂ)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.twist_fails_at_three_half_width` (proof elided · prova elidida)

```lean
theorem twist_fails_at_three_half_width (a : ℝ) (ha : 0 < a) :
    multiplier a ((0 : ℂ)+I*(3*Real.pi/2 : ℝ)) ≠ star (multiplier a (0 : ℂ)) := …
```

**theorem** `ChatgptAudit.LightRayCore016.negative_translation_breaks_strip_contraction` (proof elided · prova elidida)

> A concrete failure of contraction for negative a, not a claim of failed isotony.

```lean
theorem negative_translation_breaks_strip_contraction (a : ℝ) (ha : a < 0) :
    1 < ‖multiplier a ((0 : ℂ)+I*(Real.pi/2 : ℝ))‖ := …
```

**theorem** `ChatgptAudit.LightRayCore016.zero_translation_twist_all_widths` (proof elided · prova elidida)

```lean
theorem zero_translation_twist_all_widths (w x : ℝ) :
    multiplier 0 ((x : ℂ)+I*(w : ℂ)) = star (multiplier 0 (x : ℂ)) := …
```

### `TGLExt.O16.LightRayVerticalDecay_v4` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/LightRayVerticalDecay_v4.lean)

**def** `ChatgptAudit.LightRayCore016.spectralIntegrand`

```lean
def spectralIntegrand (a b r p : ℝ) (z : ℂ) : ℂ :=
  exp (-2 * (Real.pi : ℂ) * I * (p : ℂ) * z) *
    (multiplier a z * twistedGaussian b r z)
```

**theorem** `ChatgptAudit.LightRayCore016.spectralIntegrand_entire` (proof elided · prova elidida)

```lean
theorem spectralIntegrand_entire (a b r p : ℝ) :
    Differentiable ℂ (spectralIntegrand a b r p) := …
```

**theorem** `ChatgptAudit.LightRayCore016.spectralIntegrand_strip_bound` (proof elided · prova elidida)

```lean
theorem spectralIntegrand_strip_bound (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b)
    (r p x y : ℝ) (hy0 : 0 ≤ y) (hy : y ≤ Real.pi) :
    ‖spectralIntegrand a b r p ((x : ℂ) + (y : ℂ) * I)‖ ≤
      Real.exp (2 * Real.pi * |p| * Real.pi) * ‖twistedGaussian b r (x : ℂ)‖ := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_norm_atTop` (proof elided · prova elidida)

```lean
theorem gaussian_norm_atTop (b : ℝ) (hb : 0 < b) (r : ℝ) :
    Tendsto (fun x : ℝ => ‖twistedGaussian b r (x : ℂ)‖) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.LightRayCore016.gaussian_norm_neg_atTop` (proof elided · prova elidida)

```lean
theorem gaussian_norm_neg_atTop (b : ℝ) (hb : 0 < b) (r : ℝ) :
    Tendsto (fun x : ℝ => ‖twistedGaussian b r ((-x : ℝ) : ℂ)‖) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.LightRayCore016.spectral_vertical_integral_bound` (proof elided · prova elidida)

```lean
theorem spectral_vertical_integral_bound (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b)
    (r p x : ℝ) :
    ‖∫ y : ℝ in (0:ℝ)..Real.pi,
      spectralIntegrand a b r p ((x : ℂ) + (y : ℂ) * I)‖ ≤
      (Real.exp (2*Real.pi*|p| *Real.pi) * ‖twistedGaussian b r (x : ℂ)‖) * Real.pi := …
```

**theorem** `ChatgptAudit.LightRayCore016.spectral_vertical_limit` (proof elided · prova elidida)

```lean
theorem spectral_vertical_limit (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (r p : ℝ) :
    Tendsto (verticalDifference (spectralIntegrand a b r p) Real.pi) atTop (𝓝 0) := …
```

### `TGLExt.O16.MaxwellPolynomial_v2` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/MaxwellPolynomial_v2.lean)

**def** `ORDEM016.D2prime.energy`

> Covariant Maxwell tensor in a Minkowski frame (+---), classical fields.
> This polynomial is not an operator-valued Wick distribution.

```lean
def energy (E B : Fin 3 → ℝ) : ℝ :=
  (E 0^2+E 1^2+E 2^2+B 0^2+B 1^2+B 2^2)/2
```

**def** `ORDEM016.D2prime.flux`

```lean
def flux (E B : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![E 1*B 2-E 2*B 1,E 2*B 0-E 0*B 2,E 0*B 1-E 1*B 0]
```

**def** `ORDEM016.D2prime.maxwellTensor`

```lean
def maxwellTensor (E B : Fin 3 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![energy E B, -flux E B 0, -flux E B 1, -flux E B 2;
     -flux E B 0, energy E B-E 0^2-B 0^2, -E 0*E 1-B 0*B 1, -E 0*E 2-B 0*B 2;
     -flux E B 1, -E 0*E 1-B 0*B 1, energy E B-E 1^2-B 1^2, -E 1*E 2-B 1*B 2;
     -flux E B 2, -E 0*E 2-B 0*B 2, -E 1*E 2-B 1*B 2, energy E B-E 2^2-B 2^2]
```

**theorem** `ORDEM016.D2prime.maxwell_symmetric` (proof elided · prova elidida)

```lean
theorem maxwell_symmetric (E B : Fin 3 → ℝ) :
    (maxwellTensor E B).transpose=maxwellTensor E B := …
```

**theorem** `ORDEM016.D2prime.maxwell_trace_zero` (proof elided · prova elidida)

```lean
theorem maxwell_trace_zero (E B : Fin 3 → ℝ) :
    (∑ i : Fin 4, ChatgptAudit.LocalStress.metricSign i * maxwellTensor E B i i)=0 := …
```

**theorem** `ORDEM016.D2prime.maxwell_null_flux` (proof elided · prova elidida)

> Classical pointwise identity only; no positivity assertion for renormalized
> quantum stress expectations is made or used.

```lean
theorem maxwell_null_flux (E B : Fin 3 → ℝ) :
    pairing (maxwellTensor E B) nullDir nullDir = (E 1-B 2)^2+(E 2+B 1)^2 := …
```

**theorem** `ORDEM016.D2prime.maxwell_null_flux_nonnegative` (proof elided · prova elidida)

```lean
theorem maxwell_null_flux_nonnegative (E B : Fin 3 → ℝ) :
    0 ≤ pairing (maxwellTensor E B) nullDir nullDir := …
```

**theorem** `ORDEM016.D2prime.maxwell_zero` (proof elided · prova elidida)

```lean
theorem maxwell_zero : maxwellTensor 0 0=0 := …
```

### `TGLExt.O16.ModularBoostEnergyReuse_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ModularBoostEnergyReuse_v2.lean)

**theorem** `ChatgptAudit.ModularCharge016.modularEnergy_of_boostEnergy` (proof elided · prova elidida)

```lean
theorem modularEnergy_of_boostEnergy (C : ContratoH2 W R N) {ψ : W.H} {b : ℝ}
    (h : HasBoostEnergy C.boost.V ψ b) : HasModularEnergy C.Δit ψ (2 * Real.pi * b) := …
```

**theorem** `ChatgptAudit.ModularCharge016.modularEnergy_unique` (proof elided · prova elidida)

```lean
theorem modularEnergy_unique {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    {D : ℝ → (H ≃ₗᵢ[ℂ] H)} {ψ : H} {k k' : ℝ}
    (h : HasModularEnergy D ψ k) (h' : HasModularEnergy D ψ k') : k = k' := …
```

### `TGLExt.O16.ModularChargeLink` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ModularChargeLink.lean)

**def** `ChatgptAudit.ModularCharge016.ModularChargeLink`

> The exact unresolved contract field, explicitly named, not discharged by naming it.

```lean
def ModularChargeLink (C : ContratoH2 W R N) (T : StressTensorData W) (A : Set W.H) : Prop :=
  ∀ ψ ∈ A, ∀ k : ℝ, HasModularEnergy C.Δit ψ k →
    k = 2 * Real.pi * nullPlaneCharge T ψ
```

**theorem** `ChatgptAudit.ModularCharge016.modular_charge_of_boost_charge` (proof elided · prova elidida)

> A sufficient link from the chosen stress tensor to the actual boost expectation.
> The hypothesis includes existence of this derivative for every admissible state.

```lean
theorem modular_charge_of_boost_charge (C : ContratoH2 W R N)
    (T : StressTensorData W) (A : Set W.H)
    (hboost : ∀ ψ ∈ A, HasBoostEnergy C.boost.V ψ (nullPlaneCharge T ψ)) :
    ModularChargeLink C T A := …
```

**def** `ChatgptAudit.ModularCharge016.zeroTensor`

> This tensor meets only the weak vacuum/covariance type, not physical stress claims.

```lean
def zeroTensor (W : TGLSpecificAQFTWitness) : StressTensorData W where
  T := fun _ _ => 0
  T_vac := fun _ => rfl
  T_covariant := fun _ _ _ => rfl
```

**theorem** `ChatgptAudit.ModularCharge016.zero_tensor_charge` (proof elided · prova elidida)

```lean
theorem zero_tensor_charge (ψ : W.H) : nullPlaneCharge (zeroTensor W) ψ = 0 := …
```

**theorem** `ChatgptAudit.ModularCharge016.zero_tensor_rejects_nonzero_modular_energy` (proof elided · prova elidida)

> Thus H2 together with the weak tensor type does not supply the link
> for arbitrary tensors on a class with a nonzero modular energy witness.

```lean
theorem zero_tensor_rejects_nonzero_modular_energy (C : ContratoH2 W R N) (A : Set W.H)
    (hn : ∃ ψ ∈ A, ∃ k : ℝ, HasModularEnergy C.Δit ψ k ∧ k ≠ 0) :
    ¬ ModularChargeLink C (zeroTensor W) A := …
```

### `TGLExt.O16.ModularGeneratorControl` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ModularGeneratorControl.lean)

**theorem** `ORDEM016.EquationOfTruth.ModularGeneratorControl.modularGen_zero_iff_commute` (proof elided · prova elidida)

> Vanishing of the generator on y is commutation with rho for a positive definite rho.

```lean
theorem modularGen_zero_iff_commute (ρ y : Matrix n n ℂ) (hρ : ρ.PosDef) :
    TGLExt.modularGen ρ y = 0 ↔ Commute ρ y := …
```

**theorem** `ORDEM016.EquationOfTruth.ModularGeneratorControl.scalar_modularGen_zero` (proof elided · prova elidida)

```lean
theorem scalar_modularGen_zero (c : ℂ) (y : Matrix n n ℂ) :
    TGLExt.modularGen (c • (1:Matrix n n ℂ)) y = 0 := …
```

**def** `ORDEM016.EquationOfTruth.ModularGeneratorControl.rhoExample`

```lean
def rhoExample : Matrix (Fin 2) (Fin 2) ℂ := diagonal ![1/3,2/3]
```

**def** `ORDEM016.EquationOfTruth.ModularGeneratorControl.matrixUnit`

```lean
def matrixUnit : Matrix (Fin 2) (Fin 2) ℂ := !![0,1;0,0]
```

**theorem** `ORDEM016.EquationOfTruth.ModularGeneratorControl.rhoExample_posDef` (proof elided · prova elidida)

```lean
theorem rhoExample_posDef : rhoExample.PosDef := …
```

**theorem** `ORDEM016.EquationOfTruth.ModularGeneratorControl.rhoExample_trace` (proof elided · prova elidida)

```lean
theorem rhoExample_trace : Matrix.trace rhoExample = 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.ModularGeneratorControl.example_generator_nonzero` (proof elided · prova elidida)

```lean
theorem example_generator_nonzero : TGLExt.modularGen rhoExample matrixUnit ≠ 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.ModularGeneratorControl.exists_normalized_nonzero_generator` (proof elided · prova elidida)

```lean
theorem exists_normalized_nonzero_generator :
    ∃ ρ : Matrix (Fin 2) (Fin 2) ℂ, ρ.PosDef ∧ Matrix.trace ρ=1 ∧ TGLExt.modularGen ρ ≠ 0 := …
```

### `TGLExt.O16.NegativeControlsCompleteness_v2_Integration_v2` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/NegativeControlsCompleteness_v2_Integration_v2.lean)

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.constant_reader_always_conserved` (proof elided · prova elidida)

```lean
theorem constant_reader_always_conserved
    (F : ℝ → (Fin 2 → ℝ) → (Fin 2 → ℝ)) (s : ℝ) (x : Fin 2 → ℝ) :
    (fun _ : Fin 2 → ℝ => (1:ℝ)) (F s x) = (fun _ : Fin 2 → ℝ => (1:ℝ)) x := …
```

**def** `ORDEM016.EquationOfTruth.NegativeControls.invalidDensity`

```lean
def invalidDensity : Matrix (Fin 2) (Fin 2) ℂ := !![1/2,3/5;3/5,1/2]
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.invalidDensity_trace_one` (proof elided · prova elidida)

```lean
theorem invalidDensity_trace_one : Matrix.trace invalidDensity=1 := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.invalidDensity_determinant` (proof elided · prova elidida)

```lean
theorem invalidDensity_determinant : Matrix.det invalidDensity = -(11/100:ℂ) := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.invalidDensity_not_positive` (proof elided · prova elidida)

```lean
theorem invalidDensity_not_positive : ¬ invalidDensity.PosSemidef := …
```

### `TGLExt.O16.NormalizedFirstOrder_v3` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/NormalizedFirstOrder_v3.lean)

**def** `ChatgptAudit.NormalizedFirstOrder016.reading`

```lean
def reading (a b c r ε : ℝ) : ℝ := (a + 2*b*ε + c*ε^2)/(1+r*ε^2)
```

**theorem** `ChatgptAudit.NormalizedFirstOrder016.reading_hasDerivAt` (proof elided · prova elidida)

```lean
theorem reading_hasDerivAt (a b c r : ℝ) :
    HasDerivAt (reading a b c r) (2*b) 0 := …
```

**theorem** `ChatgptAudit.NormalizedFirstOrder016.reading_deriv` (proof elided · prova elidida)

```lean
theorem reading_deriv (a b c r : ℝ) : deriv (reading a b c r) 0 = 2*b := …
```

**theorem** `ChatgptAudit.NormalizedFirstOrder016.no_linear_term_iff` (proof elided · prova elidida)

```lean
theorem no_linear_term_iff (a b c r : ℝ) :
    deriv (reading a b c r) 0 = 0 ↔ b = 0 := …
```

**theorem** `ChatgptAudit.NormalizedFirstOrder016.normalized_bilateral_hasDerivAt` (proof elided · prova elidida)

```lean
theorem normalized_bilateral_hasDerivAt (k r : ℝ) :
    HasDerivAt (fun ε : ℝ => k*ε^2/(1+r*ε^2)) 0 0 := …
```

**theorem** `ChatgptAudit.NormalizedFirstOrder016.pair_example_derivative` (proof elided · prova elidida)

```lean
theorem pair_example_derivative :
    deriv (reading 0 (-(Real.sqrt 2)/3) 4 1) 0 = -(2*Real.sqrt 2)/3 := …
```

**theorem** `ChatgptAudit.NormalizedFirstOrder016.pair_example_derivative_ne_zero` (proof elided · prova elidida)

```lean
theorem pair_example_derivative_ne_zero :
    deriv (reading 0 (-(Real.sqrt 2)/3) 4 1) 0 ≠ 0 := …
```

### `TGLExt.O16.NormalizedGraphContract_v2` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/NormalizedGraphContract_v2.lean)

**structure** `ChatgptAudit.UnboundedTransform016.NormalizedGraphWitness`

> Geometric graph data, without assuming any kernel or gap conclusion.

```lean
structure NormalizedGraphWitness (D : H →ₗ.[ℂ] H) where
  A : H →L[ℂ] H
  B : H →L[ℂ] H
  positiveA : 0 ≤ A
  selfadjointB : IsSelfAdjoint B
  injectiveA : Function.Injective A
  commute : A*B=B*A
  squares : A*A+B*B=1
  represents : D=boundedGraphOperator A B injectiveA
```

**def** `ChatgptAudit.UnboundedTransform016.BoundedTransformPreservesKernelAndGap`

> The named analytic conclusion; existence for an arbitrary prescribed D is not assumed.

```lean
def BoundedTransformPreservesKernelAndGap
    (D : H →ₗ.[ℂ] H) (b : H →L[ℂ] H) : Prop :=
  ambientKernel D=b.ker ∧ (∀ x, ‖b x‖ ≤ ‖x‖) ∧
  ∀ γ : ℝ, 0 ≤ γ →
    (∀ u : D.domain, (u : H) ∈ (ambientKernel D)ᗮ → γ*‖(u : H)‖ ≤ ‖D u‖) →
    ∀ x ∈ b.kerᗮ, (γ/Real.sqrt (1+γ^2))*‖x‖ ≤ ‖b x‖
```

**theorem** `ChatgptAudit.UnboundedTransform016.normalized_graph_pays_contract` (proof elided · prova elidida)

```lean
theorem normalized_graph_pays_contract (D : H →ₗ.[ℂ] H)
    (w : NormalizedGraphWitness D) : BoundedTransformPreservesKernelAndGap D w.B := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.normalized_graph_inverse_one_add_square` (proof elided · prova elidida)

```lean
theorem normalized_graph_inverse_one_add_square (D : H →ₗ.[ℂ] H)
    (w : NormalizedGraphWitness D) (z : H) :
    ∃ u : (partialOperatorSquare D).domain,
      (u : H)=(w.A*w.A) z ∧ (u : H)+partialOperatorSquare D u=z := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.normalized_graph_normalizer_is_sqrt` (proof elided · prova elidida)

```lean
theorem normalized_graph_normalizer_is_sqrt (D : H →ₗ.[ℂ] H)
    (w : NormalizedGraphWitness D) : CFC.sqrt (w.A*w.A)=w.A := …
```

### `TGLExt.O16.NullFrameDecomposition_v2` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/NullFrameDecomposition_v2.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.nullCompanion`

```lean
def nullCompanion (y : MomentumCoordinates) : Fin 4 → ℝ :=
  ![Real.cosh y.2 / (2 * transverseMass 0 y.1),
    Real.sinh y.2 / (2 * transverseMass 0 y.1),
    -y.1 0 / (2 * transverseMass 0 y.1 ^ 2),
    -y.1 1 / (2 * transverseMass 0 y.1 ^ 2)]
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitPairing_symm` (proof elided · prova elidida)

```lean
theorem orbitPairing_symm (v w : Fin 4 → ℝ) :
    orbitPairing v w = orbitPairing w v := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.null_frame_decomposition` (proof elided · prova elidida)

```lean
theorem null_frame_decomposition (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (v : Fin 4 → ℝ) :
    v = orbitPairing v (nullCompanion y) • shellMomentum 0 (rapidityChart 0 y) +
      orbitPairing v (shellMomentum 0 (rapidityChart 0 y)) • nullCompanion y -
      orbitPairing v (screenOne y) • screenOne y -
      orbitPairing v (screenTwo y) • screenTwo y := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.transverse_decomposition` (proof elided · prova elidida)

```lean
theorem transverse_decomposition (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (v : Fin 4 → ℝ)
    (hv : orbitPairing v (shellMomentum 0 (rapidityChart 0 y)) = 0) :
    v = orbitPairing v (nullCompanion y) • shellMomentum 0 (rapidityChart 0 y) -
      orbitPairing v (screenOne y) • screenOne y -
      orbitPairing v (screenTwo y) • screenTwo y := …
```

### `TGLExt.O16.NullRayResponse_v2` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/NullRayResponse_v2.lean)

**def** `ChatgptAudit.NullRay016.area`

```lean
def area (n : V) (c : ℝ) (f : V → ℝ) (x : V) : ℝ :=
  -c*(∫ u : ℝ in Ioi 0, u*f (x+u • n))
```

**def** `ChatgptAudit.NullRay016.expansion`

```lean
def expansion (n : V) (c : ℝ) (f : V → ℝ) (x : V) : ℝ :=
  c*(∫ u : ℝ in Ioi 0, f (x+u • n))
```

**theorem** `ChatgptAudit.NullRay016.area_along` (proof elided · prova elidida)

```lean
theorem area_along (n : V) (c : ℝ) (f : V → ℝ) (x : V) (l : ℝ) :
    area n c f (x+l • n) = -c*weightedTail (fun u => f (x+u • n)) l := …
```

**theorem** `ChatgptAudit.NullRay016.expansion_along` (proof elided · prova elidida)

```lean
theorem expansion_along (n : V) (c : ℝ) (f : V → ℝ) (x : V) (l : ℝ) :
    expansion n c f (x+l • n) = c*tail (fun u => f (x+u • n)) l := …
```

**theorem** `ChatgptAudit.NullRay016.area_zero` (proof elided · prova elidida)

```lean
theorem area_zero (n : V) (c : ℝ) : area n c (fun _ => 0)=0 := …
```

**theorem** `ChatgptAudit.NullRay016.area_covariant` (proof elided · prova elidida)

```lean
theorem area_covariant (n : V) (c : ℝ) (f : V → ℝ) (b : V) :
    area n c (fun x => f (x-b))=fun x => area n c f (x-b) := …
```

**theorem** `ChatgptAudit.NullRay016.local_ray_equations` (proof elided · prova elidida)

```lean
theorem local_ray_equations (n : V) (c : ℝ) (f : V → ℝ) (x : V)
    (hf : Continuous (fun u : ℝ => f (x+u • n)))
    (hi : ∀ l, IntegrableOn (fun u : ℝ => f (x+u • n)) (Ioi l))
    (hm : ∀ l, IntegrableOn (fun u : ℝ => u*f (x+u • n)) (Ioi l)) (l : ℝ) :
    HasDerivAt (fun u : ℝ => area n c f (x+u • n))
      (expansion n c f (x+l • n)) l ∧
    HasDerivAt (fun u : ℝ => expansion n c f (x+u • n))
      (-c*f (x+l • n)) l := …
```

**theorem** `ChatgptAudit.NullRay016.ray_boundary_zero` (proof elided · prova elidida)

```lean
theorem ray_boundary_zero (n : V) (c : ℝ) (f : V → ℝ) (x : V)
    (hi : ∀ l, IntegrableOn (fun u : ℝ => f (x+u • n)) (Ioi l))
    (hm : ∀ l, IntegrableOn (fun u : ℝ => u*f (x+u • n)) (Ioi l)) :
    Tendsto (fun l : ℝ => area n c f (x+l • n)) atTop (𝓝 0) ∧
    Tendsto (fun l : ℝ => expansion n c f (x+l • n)) atTop (𝓝 0) := …
```

### `TGLExt.O16.NullScreenFrame_v2` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/NullScreenFrame_v2.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.screenOne`

> A concrete transverse frame; no global helicity representation is assumed.

```lean
def screenOne (y : MomentumCoordinates) : Fin 4 → ℝ :=
  ![Real.sinh y.2, Real.cosh y.2, 0, 0]
```

**def** `ChatgptAudit.WignerRapidityMeasure016.screenTwo`

```lean
def screenTwo (y : MomentumCoordinates) : Fin 4 → ℝ :=
  ![0, 0, -y.1 1 / transverseMass 0 y.1, y.1 0 / transverseMass 0 y.1]
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenOne_unit` (proof elided · prova elidida)

```lean
theorem screenOne_unit (y : MomentumCoordinates) :
    orbitPairing (screenOne y) (screenOne y) = -1 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenTwo_unit` (proof elided · prova elidida)

```lean
theorem screenTwo_unit (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    orbitPairing (screenTwo y) (screenTwo y) = -1 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screens_orthogonal` (proof elided · prova elidida)

```lean
theorem screens_orthogonal (y : MomentumCoordinates) :
    orbitPairing (screenOne y) (screenTwo y) = 0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenOne_transverse` (proof elided · prova elidida)

```lean
theorem screenOne_transverse (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    orbitPairing (shellMomentum 0 (rapidityChart 0 y)) (screenOne y) = 0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenTwo_transverse` (proof elided · prova elidida)

```lean
theorem screenTwo_transverse (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    orbitPairing (shellMomentum 0 (rapidityChart 0 y)) (screenTwo y) = 0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenOne_boost` (proof elided · prova elidida)

> Uses the very wedgeBoostMap of the contract, not a homonymous matrix.

```lean
theorem screenOne_boost (s : ℝ) (y : MomentumCoordinates) :
    wedgeBoostMap s (screenOne y) = screenOne (coordinateShift s y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenTwo_boost` (proof elided · prova elidida)

```lean
theorem screenTwo_boost (s : ℝ) (y : MomentumCoordinates) :
    wedgeBoostMap s (screenTwo y) = screenTwo (coordinateShift s y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenOne_measurable` (proof elided · prova elidida)

```lean
theorem screenOne_measurable : Measurable screenOne := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenTwo_measurable` (proof elided · prova elidida)

```lean
theorem screenTwo_measurable : Measurable screenTwo := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.boost_screen_coefficients` (proof elided · prova elidida)

> The chosen real basis has identity boost coefficients off the null axis.

```lean
theorem boost_screen_coefficients (s : ℝ) (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    -orbitPairing (screenOne (coordinateShift s y)) (wedgeBoostMap s (screenOne y)) = 1 ∧
    -orbitPairing (screenTwo (coordinateShift s y)) (wedgeBoostMap s (screenTwo y)) = 1 ∧
    -orbitPairing (screenOne (coordinateShift s y)) (wedgeBoostMap s (screenTwo y)) = 0 := …
```

### `TGLExt.O16.NullSolutionConsumerReuse` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/NullSolutionConsumerReuse.lean)

**def** `TGLExt.ContratoQGv31.ProbeResidual.responseOf`

```lean
def responseOf (a : Source → (Fin 4 → ℝ) → ℝ) : Source → (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ :=
  fun f x => Matrix.diagonal ![0, 0, -(a f x), -(a f x)]
```

**theorem** `TGLExt.ContratoQGv31.ProbeResidual.areaDensity_responseOf` (proof elided · prova elidida)

```lean
theorem areaDensity_responseOf (a : Source → (Fin 4 → ℝ) → ℝ) (f : Source) :
    areaDensity (responseOf a f) = a f := …
```

**def** `TGLExt.ContratoQGv31.ProbeResidual.H3_of_null_solution`

> ★ (⟸) UMA SOLUÇÃO nn COVARIANTE HABITA H3 v3.1 (com o H2, o T, a classe e o elo dados).

```lean
def H3_of_null_solution (C2 : ContratoH2 W R N) (T : StressTensorData W) (G : ℝ) (hG : 0 < G)
    (A : Set W.H) (hAu : ∀ ψ ∈ A, ‖ψ‖ = 1) (hAv : W.vac ∈ A)
    (hAt : ∀ (b : Fin 4 → ℝ) (ψ : W.H), ψ ∈ A → W.U b ψ ∈ A)
    (hmc : ∀ ψ ∈ A, ∀ k : ℝ, HasModularEnergy C2.Δit ψ k → k = 2 * Real.pi * nullPlaneCharge T ψ)
    (hAn : ∃ ψ ∈ A, ∃ k : ℝ, HasModularEnergy C2.Δit ψ k ∧ k ≠ 0)
    (hcont : ∀ ψ ∈ A, ∀ x : Fin 4 → ℝ, Continuous (fun l : ℝ => nullEnergy T ψ (x + l • nullDir)))
    (hflat : ∀ x ∈ rightWedge, screenBlockV31 (solderMetric4 (C2.E x)⁻¹) = -1)
    (S : NullSolution W T G A) : ContratoH3 W R N T where …
```

### `TGLExt.O16.OperatorContourBridge_v2_Integration_v2` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OperatorContourBridge_v2_Integration_v2.lean)

**theorem** `ORDEM016.EquationOfTruth.equation_of_truth_is_not_static` (proof elided · prova elidida)

> Operator face, compatible with but not identical to the integer-valued contour.

```lean
theorem equation_of_truth_is_not_static (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    (hpos : ∀ x, 0 ≤ RCLike.re ⟪x,H x⟫_𝕜) (hne : H ≠ 0) :
    ∃ s : ℝ, 0 < s ∧ (∃ x, T H s x ≠ x) ∧ ∀ y, reading H (T H s y) = reading H y := …
```

**theorem** `ORDEM016.EquationOfTruth.zero_operator_reading_real` (proof elided · prova elidida)

```lean
theorem zero_operator_reading_real (x : ℝ) : reading (0 : ℝ →L[ℝ] ℝ) x = x := …
```

**theorem** `ORDEM016.EquationOfTruth.unit_operator_flow_real` (proof elided · prova elidida)

```lean
theorem unit_operator_flow_real (s x : ℝ) :
    T (1 : ℝ →L[ℝ] ℝ) s x = Real.exp (-s) * x := …
```

**theorem** `ORDEM016.EquationOfTruth.equation_criterion_can_fail` (proof elided · prova elidida)

```lean
theorem equation_criterion_can_fail (s x : ℝ) (hs : 0 < s) (hx : x ≠ 0) :
    reading (0 : ℝ →L[ℝ] ℝ) (T (1 : ℝ →L[ℝ] ℝ) s x) ≠ reading (0 : ℝ →L[ℝ] ℝ) x := …
```

