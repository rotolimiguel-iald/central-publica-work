<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 27 of 138 · parte 27 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_026.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_028.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.LocalHorizonBalance` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalHorizonBalance.lean)

**def** `ChatgptAudit.horizonFluxResidual`

```lean
def horizonFluxResidual (rate eta : ℝ) (theta area matter : ℝ → ℝ) (t : ℝ) : ℝ :=
  -rate*t*matter t*area t-(rate/(2*Real.pi))*eta*theta t*area t
```

**def** `ChatgptAudit.LocalClausiusPast`

```lean
def LocalClausiusPast (rate eta : ℝ) (theta area matter : ℝ → ℝ) : Prop :=
  Tendsto (fun t => horizonFluxResidual rate eta theta area matter t/t) (𝓝[<] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.curve_expansion_focusing` (proof elided · prova elidida)

```lean
theorem curve_expansion_focusing (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (ha : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (x : Coordinate4) (hx : x∈U) (ht : ∀ i j a, Gamma x i a j=Gamma x j a i)
    (hB : covariantVectorGradient Gamma V x=0)
    (curve : ℝ → Coordinate4) (hc : curve 0=x) (hv : HasDerivAt curve (V x) 0) :
    HasDerivAt (fun t => vectorExpansion Gamma V (curve t))
      (-tensorQuad (coordinateRicci Gamma x) (V x)) 0 := …
```

**theorem** `ChatgptAudit.horizon_flux_residual_limit` (proof elided · prova elidida)

```lean
theorem horizon_flux_residual_limit (rate eta thetaPrime : ℝ) (theta area matter : ℝ → ℝ)
    (htheta : HasDerivAt theta thetaPrime 0) (htheta0 : theta 0=0)
    (harea : ContinuousAt area 0) (hmatter : ContinuousAt matter 0) :
    Tendsto (fun t => horizonFluxResidual rate eta theta area matter t/t) (𝓝[<] 0)
      (𝓝 (-rate*matter 0*area 0-(rate/(2*Real.pi))*eta*thetaPrime*area 0)) := …
```

**theorem** `ChatgptAudit.local_clausius_forces_ricci` (proof elided · prova elidida)

```lean
theorem local_clausius_forces_ricci (rate eta ricci : ℝ) (theta area matter : ℝ → ℝ)
    (hrate : rate≠0) (heta : eta≠0) (hA0 : area 0≠0)
    (htheta : HasDerivAt theta (-ricci) 0) (htheta0 : theta 0=0)
    (harea : ContinuousAt area 0) (hmatter : ContinuousAt matter 0)
    (hbalance : LocalClausiusPast rate eta theta area matter) :
    ricci=(2*Real.pi/eta)*matter 0 := …
```

**theorem** `ChatgptAudit.primitive_quadratic_limit` (proof elided · prova elidida)

```lean
theorem primitive_quadratic_limit (flux primitive : ℝ → ℝ) (coefficient : ℝ)
    (hderiv : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt primitive (flux t) t)
    (hcontinuous : ContinuousAt primitive 0) (hzero : primitive 0=0)
    (hflux : Tendsto (fun t => flux t/t) (𝓝[<] 0) (𝓝 coefficient)) :
    Tendsto (fun t => primitive t/t^2) (𝓝[<] 0) (𝓝 (coefficient/2)) := …
```

**theorem** `ChatgptAudit.integrated_clausius_implies_local` (proof elided · prova elidida)

```lean
theorem integrated_clausius_implies_local (rate eta thetaPrime : ℝ) (theta area matter primitive : ℝ → ℝ)
    (htheta : HasDerivAt theta thetaPrime 0) (htheta0 : theta 0=0)
    (harea : ContinuousAt area 0) (hmatter : ContinuousAt matter 0)
    (hderiv : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt primitive (horizonFluxResidual rate eta theta area matter t) t)
    (hcontinuous : ContinuousAt primitive 0) (hzero : primitive 0=0)
    (hbalance : Tendsto (fun t => primitive t/t^2) (𝓝[<] 0) (𝓝 0)) :
    LocalClausiusPast rate eta theta area matter := …
```

**def** `ChatgptAudit.horizonBalancePrimitive`

```lean
def horizonBalancePrimitive (rate eta : ℝ) (area heat : ℝ → ℝ) (t : ℝ) : ℝ :=
  heat t-((rate/(2*Real.pi))*eta)*(area t-area 0)
```

**theorem** `ChatgptAudit.horizon_primitive_flux` (proof elided · prova elidida)

```lean
theorem horizon_primitive_flux (rate eta t : ℝ) (theta area matter heat : ℝ → ℝ)
    (harea : HasDerivAt area (theta t*area t) t)
    (hheat : HasDerivAt heat (-rate*t*matter t*area t) t) :
    HasDerivAt (horizonBalancePrimitive rate eta area heat)
      (horizonFluxResidual rate eta theta area matter t) t := …
```

**theorem** `ChatgptAudit.horizon_primitive_zero` (proof elided · prova elidida)

```lean
theorem horizon_primitive_zero (rate eta : ℝ) (area heat : ℝ → ℝ) (hheat : heat 0=0) :
    horizonBalancePrimitive rate eta area heat 0=0 := …
```

**theorem** `ChatgptAudit.heat_area_clausius_implies_local` (proof elided · prova elidida)

```lean
theorem heat_area_clausius_implies_local (rate eta thetaPrime : ℝ) (theta area matter heat : ℝ → ℝ)
    (htheta : HasDerivAt theta thetaPrime 0) (htheta0 : theta 0=0)
    (harea : ContinuousAt area 0) (hmatter : ContinuousAt matter 0)
    (hheat : ContinuousAt heat 0) (hheat0 : heat 0=0)
    (harea_rate : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt area (theta t*area t) t)
    (hheat_rate : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt heat (-rate*t*matter t*area t) t)
    (hbalance : Tendsto (fun t => horizonBalancePrimitive rate eta area heat t/t^2)
      (𝓝[<] 0) (𝓝 0)) :
    LocalClausiusPast rate eta theta area matter := …
```

### `TGLExt.LocalTowerProjections` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalTowerProjections.lean)

**def** `ChatgptAudit.levelEmbedding`

```lean
def levelEmbedding (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ →ₗ[ℂ] TowerHilbert P where
  toFun := fun a => ((tof P N a : TowerPre P) : TowerHilbert P)
  map_add' := by intro a b; rw [← tof_add_same, UniformSpace.Completion.coe_add]
  map_smul' := by intro c a; rw [← tof_smul, UniformSpace.Completion.coe_smul]; rfl
```

**def** `ChatgptAudit.levelSpace`

```lean
def levelSpace (P : SiteProfile) (N : ℕ) : Submodule ℂ (TowerHilbert P) :=
  LinearMap.range (levelEmbedding P N)
```

**instance** `ChatgptAudit.levelSpace_finite`

```lean
instance levelSpace_finite (P : SiteProfile) (N : ℕ) :
    FiniteDimensional ℂ (levelSpace P N) := by
  unfold levelSpace
  infer_instance
```

**instance** `ChatgptAudit.levelSpace_complete`

```lean
instance levelSpace_complete (P : SiteProfile) (N : ℕ) :
    CompleteSpace (levelSpace P N) := FiniteDimensional.complete ℂ _
```

**theorem** `ChatgptAudit.levelSpace_mono` (proof elided · prova elidida)

```lean
theorem levelSpace_mono : Monotone (levelSpace P) := …
```

**def** `ChatgptAudit.levelProject`

```lean
def levelProject (P : SiteProfile) (N : ℕ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  (levelSpace P N).starProjection
```

**theorem** `ChatgptAudit.levelProject_mem` (proof elided · prova elidida)

```lean
theorem levelProject_mem (N : ℕ) (x : TowerHilbert P) :
    levelProject P N x ∈ levelSpace P N := …
```

**theorem** `ChatgptAudit.levelProject_fixed` (proof elided · prova elidida)

```lean
theorem levelProject_fixed {N : ℕ} {x : TowerHilbert P} (hx : x ∈ levelSpace P N) :
    levelProject P N x = x := …
```

**theorem** `ChatgptAudit.levelProject_inner` (proof elided · prova elidida)

```lean
theorem levelProject_inner {N : ℕ} {b : TowerHilbert P}
    (hb : b ∈ levelSpace P N) (x : TowerHilbert P) :
    inner ℂ b (levelProject P N x) = inner ℂ b x := …
```

**theorem** `ChatgptAudit.levelProject_tendsto` (proof elided · prova elidida)

```lean
theorem levelProject_tendsto (x : TowerHilbert P) :
    Tendsto (fun N => levelProject P N x) atTop (𝓝 x) := …
```

**theorem** `ChatgptAudit.levelSpace_mem_domain` (proof elided · prova elidida)

```lean
theorem levelSpace_mem_domain {N : ℕ} {x : TowerHilbert P} (hx : x ∈ levelSpace P N) :
    x ∈ closedTomitaDomain P := …
```

**theorem** `ChatgptAudit.modulator_preserves_level` (proof elided · prova elidida)

```lean
theorem modulator_preserves_level {N : ℕ} (x : closedTomitaDomain P)
    (hx : (x : TowerHilbert P) ∈ levelSpace P N) :
    closedModulatorCandidate P x ∈ levelSpace P N := …
```

**theorem** `ChatgptAudit.modulator_pairing_level` (proof elided · prova elidida)

```lean
theorem modulator_pairing_level (x : closedTomitaDomain P) {N : ℕ}
    (b : levelSpace P N) :
    inner ℂ (b : TowerHilbert P) (closedModulatorCandidate P x) =
      inner ℂ (closedModulatorCandidate P ⟨b, levelSpace_mem_domain b.property⟩)
        (x : TowerHilbert P) := …
```

### `TGLExt.LorentzMetricField` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LorentzMetricField.lean)

**def** `ChatgptAudit.frameMetricField`

```lean
def frameMetricField (E : TensorField4) (x : Coordinate4) : Tensor4 :=
  (E x)ᵀ*eta4*E x
```

**def** `ChatgptAudit.inverseFrameMetricField`

```lean
def inverseFrameMetricField (D : TensorField4) (x : Coordinate4) : Tensor4 :=
  D x*eta4*(D x)ᵀ
```

**def** `ChatgptAudit.frameScalar`

```lean
def frameScalar (D A : TensorField4) (x : Coordinate4) : ℝ :=
  ((D x)ᵀ*A x*D x) 0 0
```

**theorem** `ChatgptAudit.frame_metric_symmetric` (proof elided · prova elidida)

```lean
theorem frame_metric_symmetric (E : TensorField4) (x : Coordinate4) :
    (frameMetricField E x)ᵀ=frameMetricField E x := …
```

**theorem** `ChatgptAudit.inverse_frame_metric_left` (proof elided · prova elidida)

```lean
theorem inverse_frame_metric_left (E D : TensorField4) (x : Coordinate4)
    (hED : E x*D x=1) (hDE : D x*E x=1) :
    inverseFrameMetricField D x*frameMetricField E x=1 := …
```

**theorem** `ChatgptAudit.inverse_frame_metric_right` (proof elided · prova elidida)

```lean
theorem inverse_frame_metric_right (E D : TensorField4) (x : Coordinate4)
    (hED : E x*D x=1) (hDE : D x*E x=1) :
    frameMetricField E x*inverseFrameMetricField D x=1 := …
```

**theorem** `ChatgptAudit.frame_metric_differentiableOn` (proof elided · prova elidida)

```lean
theorem frame_metric_differentiableOn (U : Set Coordinate4) (E : TensorField4)
    (hE : ∀ i j, DifferentiableOn ℝ (fun x => E x i j) U) (j k : Fin 4) :
    DifferentiableOn ℝ (fun x => frameMetricField E x j k) U := …
```

**theorem** `ChatgptAudit.frame_scalar_differentiableOn` (proof elided · prova elidida)

```lean
theorem frame_scalar_differentiableOn (U : Set Coordinate4) (D A : TensorField4)
    (hD : ∀ i j, DifferentiableOn ℝ (fun x => D x i j) U)
    (hA : ∀ i j, DifferentiableOn ℝ (fun x => A x i j) U) :
    DifferentiableOn ℝ (frameScalar D A) U := …
```

**theorem** `ChatgptAudit.null_tensor_eq_frame_scalar` (proof elided · prova elidida)

```lean
theorem null_tensor_eq_frame_scalar (E D A : TensorField4) (x : Coordinate4)
    (hED : E x*D x=1) (hDE : D x*E x=1) (hs : (A x)ᵀ=A x)
    (hn : ∀ v, tensorQuad (frameMetricField E x) v=0 → tensorQuad (A x) v=0) :
    A x=frameScalar D A x • frameMetricField E x := …
```

### `TGLExt.MetricCompatibleJet` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MetricCompatibleJet.lean)

**def** `ChatgptAudit.covariantTensorJet`

```lean
def covariantTensorJet (A : Matrix (Fin 4) (Fin 4) ℝ)
    (dA Gamma : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) (i : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  dA i - (Gamma i)ᵀ*A - A*Gamma i
```

**def** `ChatgptAudit.tensorJetDivergence`

```lean
def tensorJetDivergence (gInv A : Matrix (Fin 4) (Fin 4) ℝ)
    (dA Gamma : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) (j : Fin 4) : ℝ :=
  ∑ i, ∑ k, gInv i k * covariantTensorJet A dA Gamma i k j
```

**def** `ChatgptAudit.lowerChristoffelJet`

```lean
def lowerChristoffelJet (dg : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) (i : Fin 4) :
    Matrix (Fin 4) (Fin 4) ℝ := fun j k => (dg i j k + dg k i j - dg j i k)/2
```

**def** `ChatgptAudit.leviCivitaJet`

```lean
def leviCivitaJet (gInv : Matrix (Fin 4) (Fin 4) ℝ)
    (dg : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) (i : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  gInv * lowerChristoffelJet dg i
```

**theorem** `ChatgptAudit.lower_christoffel_metric_identity` (proof elided · prova elidida)

```lean
theorem lower_christoffel_metric_identity (dg : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (hs : ∀ i, (dg i)ᵀ=dg i) (i : Fin 4) :
    (lowerChristoffelJet dg i)ᵀ + lowerChristoffelJet dg i = dg i := …
```

**theorem** `ChatgptAudit.levi_civita_jet_metric_compatible` (proof elided · prova elidida)

```lean
theorem levi_civita_jet_metric_compatible
    (g gInv : Matrix (Fin 4) (Fin 4) ℝ) (hgInv : gInvᵀ=gInv)
    (hleft : gInv*g=1) (hright : g*gInv=1)
    (dg : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) (hs : ∀ i, (dg i)ᵀ=dg i) :
    ∀ i, covariantTensorJet g dg (leviCivitaJet gInv dg) i=0 := …
```

**theorem** `ChatgptAudit.levi_civita_jet_torsion_free` (proof elided · prova elidida)

```lean
theorem levi_civita_jet_torsion_free (gInv : Matrix (Fin 4) (Fin 4) ℝ)
    (dg : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) (hs : ∀ i, (dg i)ᵀ=dg i)
    (i j l : Fin 4) : leviCivitaJet gInv dg i l j=leviCivitaJet gInv dg j l i := …
```

**theorem** `ChatgptAudit.covariant_pure_trace_jet` (proof elided · prova elidida)

```lean
theorem covariant_pure_trace_jet
    (g : Matrix (Fin 4) (Fin 4) ℝ) (dg Gamma : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (hc : ∀ i, covariantTensorJet g dg Gamma i=0) (c : ℝ) (dc : Fin 4 → ℝ) (i : Fin 4) :
    covariantTensorJet (c • g) (fun i => dc i • g+c • dg i) Gamma i=dc i • g := …
```

**theorem** `ChatgptAudit.divergence_pure_trace_jet` (proof elided · prova elidida)

```lean
theorem divergence_pure_trace_jet
    (g gInv : Matrix (Fin 4) (Fin 4) ℝ) (hInv : gInv*g=1)
    (dg Gamma : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (hc : ∀ i, covariantTensorJet g dg Gamma i=0) (c : ℝ) (dc : Fin 4 → ℝ) (j : Fin 4) :
    tensorJetDivergence gInv (c • g) (fun i => dc i • g+c • dg i) Gamma j=dc j := …
```

### `TGLExt.MetricCurvatureSymmetries` · v320 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MetricCurvatureSymmetries.lean)

**def** `ChatgptAudit.MetricCompatibleOn`

```lean
def MetricCompatibleOn (U : Set Coordinate4) (g : TensorField4) (Gamma : ConnectionField4) : Prop :=
  ∀ x∈U, ∀ i, covariantTensorJet (g x) (tensorFieldJet g x) (Gamma x) i=0
```

**def** `ChatgptAudit.lowerCoordinateCurvature`

```lean
def lowerCoordinateCurvature (g : TensorField4) (Gamma : ConnectionField4)
    (x : Coordinate4) (a b i j : Fin 4) : ℝ := (g x*coordinateCurvature Gamma x i j) a b
```

**def** `ChatgptAudit.coordinateRicci`

```lean
def coordinateRicci (Gamma : ConnectionField4) (x : Coordinate4) : Matrix (Fin 4) (Fin 4) ℝ :=
  fun b j => ∑ a, coordinateCurvature Gamma x a j a b
```

**def** `ChatgptAudit.coordinateScalarCurvature`

```lean
def coordinateScalarCurvature (gInv : TensorField4) (Gamma : ConnectionField4) (x : Coordinate4) : ℝ :=
  ∑ i, ∑ j, gInv x i j*coordinateRicci Gamma x i j
```

**def** `ChatgptAudit.geometricEinsteinTensor`

```lean
def geometricEinsteinTensor (g gInv : TensorField4) (Gamma : ConnectionField4) (x : Coordinate4) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  coordinateRicci Gamma x-(coordinateScalarCurvature gInv Gamma x/2) • g x
```

**theorem** `ChatgptAudit.metric_compatibility_formula` (proof elided · prova elidida)

```lean
theorem metric_compatibility_formula (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (hm : MetricCompatibleOn U g Gamma)
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    tensorFieldJet g x i=(Gamma x i)ᵀ*g x+g x*Gamma x i := …
```

**theorem** `ChatgptAudit.metric_compatibility_derivative` (proof elided · prova elidida)

```lean
theorem metric_compatibility_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U) (k i : Fin 4) :
    tensorFieldJet (fun y => tensorFieldJet g y i) x k=
      (connectionFirstJet Gamma x k i)ᵀ*g x+(Gamma x i)ᵀ*tensorFieldJet g x k+
        tensorFieldJet g x k*Gamma x i+g x*connectionFirstJet Gamma x k i := …
```

**theorem** `ChatgptAudit.coordinate_curvature_metric_skew` (proof elided · prova elidida)

```lean
theorem coordinate_curvature_metric_skew (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    (coordinateCurvature Gamma x i j)ᵀ*g x+g x*coordinateCurvature Gamma x i j=0 := …
```

**theorem** `ChatgptAudit.lower_curvature_first_skew` (proof elided · prova elidida)

```lean
theorem lower_curvature_first_skew (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U) (hgs : (g x)ᵀ=g x)
    (a b i j : Fin 4) : lowerCoordinateCurvature g Gamma x a b i j= -lowerCoordinateCurvature g Gamma x b a i j := …
```

**theorem** `ChatgptAudit.lower_curvature_last_skew` (proof elided · prova elidida)

```lean
theorem lower_curvature_last_skew (g : TensorField4) (Gamma : ConnectionField4)
    (x : Coordinate4) (a b i j : Fin 4) :
    lowerCoordinateCurvature g Gamma x a b i j= -lowerCoordinateCurvature g Gamma x a b j i := …
```

**theorem** `ChatgptAudit.lower_curvature_first_bianchi` (proof elided · prova elidida)

```lean
theorem lower_curvature_first_bianchi (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (x : Coordinate4) (hx : x∈U) (a b i j : Fin 4) :
    lowerCoordinateCurvature g Gamma x a b i j+lowerCoordinateCurvature g Gamma x a i j b+
      lowerCoordinateCurvature g Gamma x a j b i=0 := …
```

**theorem** `ChatgptAudit.lower_curvature_pair_symmetry` (proof elided · prova elidida)

```lean
theorem lower_curvature_pair_symmetry (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma)
    (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (x : Coordinate4) (hx : x∈U) (hgs : (g x)ᵀ=g x) (a b i j : Fin 4) :
    lowerCoordinateCurvature g Gamma x a b i j=lowerCoordinateCurvature g Gamma x i j a b := …
```

**theorem** `ChatgptAudit.ricci_lower_expression` (proof elided · prova elidida)

```lean
theorem ricci_lower_expression (g gInv : TensorField4) (Gamma : ConnectionField4)
    (x : Coordinate4) (hinv : gInv x*g x=1) (b j : Fin 4) :
    coordinateRicci Gamma x b j=∑ a, ∑ c, gInv x a c*lowerCoordinateCurvature g Gamma x c b a j := …
```

**theorem** `ChatgptAudit.coordinate_ricci_symmetric` (proof elided · prova elidida)

```lean
theorem coordinate_ricci_symmetric (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma)
    (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (x : Coordinate4) (hx : x∈U) (hgs : (g x)ᵀ=g x) (hinv : gInv x*g x=1) :
    (coordinateRicci Gamma x)ᵀ=coordinateRicci Gamma x := …
```

**theorem** `ChatgptAudit.geometric_einstein_symmetric` (proof elided · prova elidida)

```lean
theorem geometric_einstein_symmetric (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma)
    (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (x : Coordinate4) (hx : x∈U) (hgs : (g x)ᵀ=g x) (hinv : gInv x*g x=1) :
    (geometricEinsteinTensor g gInv Gamma x)ᵀ=geometricEinsteinTensor g gInv Gamma x := …
```

### `TGLExt.MetricFieldConnection` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MetricFieldConnection.lean)

**def** `ChatgptAudit.leviCivitaField`

```lean
def leviCivitaField (g gInv : TensorField4) (x : Coordinate4) :
    Fin 4 → Matrix (Fin 4) (Fin 4) ℝ :=
  leviCivitaJet (gInv x) (tensorFieldJet g x)
```

**theorem** `ChatgptAudit.inverse_symmetric_of_symmetric` (proof elided · prova elidida)

```lean
theorem inverse_symmetric_of_symmetric
    (g gInv : Matrix (Fin 4) (Fin 4) ℝ) (hg : gᵀ=g) (hleft : gInv*g=1) : gInvᵀ=gInv := …
```

**theorem** `ChatgptAudit.levi_civita_field_metric_compatible` (proof elided · prova elidida)

```lean
theorem levi_civita_field_metric_compatible (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (hs : ∀ x∈U, (g x)ᵀ=g x)
    (hleft : ∀ x∈U, gInv x*g x=1) (hright : ∀ x∈U, g x*gInv x=1) :
    ∀ x∈U, ∀ i, covariantTensorJet (g x) (tensorFieldJet g x) (leviCivitaField g gInv x) i=0 := …
```

**theorem** `ChatgptAudit.levi_civita_field_torsion_free` (proof elided · prova elidida)

```lean
theorem levi_civita_field_torsion_free (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (hs : ∀ x∈U, (g x)ᵀ=g x) :
    ∀ x∈U, ∀ i j l, leviCivitaField g gInv x i l j=leviCivitaField g gInv x j l i := …
```

**theorem** `ChatgptAudit.levi_civita_conserved_scalar_is_constant` (proof elided · prova elidida)

```lean
theorem levi_civita_conserved_scalar_is_constant (U : Set Coordinate4) (hU : IsOpen U)
    (hconn : IsPreconnected U) (g gInv : TensorField4)
    (hs : ∀ x∈U, (g x)ᵀ=g x)
    (hleft : ∀ x∈U, gInv x*g x=1) (hright : ∀ x∈U, g x*gInv x=1)
    (f : Coordinate4 → ℝ) (hf : DifferentiableOn ℝ f U)
    (hg : ∀ j k, DifferentiableOn ℝ (fun y => g y j k) U)
    (hdiv : ∀ x∈U, ∀ j, tensorFieldDivergence gInv (leviCivitaField g gInv)
      (fun y => f y • g y) x j=0) : ∃ c : ℝ, ∀ x∈U, f x=c := …
```

### `TGLExt.MicroscopicClausiusBridge` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MicroscopicClausiusBridge.lean)

**def** `ChatgptAudit.Micro021.microscopicAreaError`

```lean
def microscopicAreaError (eta : ℝ) (area : ℝ → ℝ) (t : ℝ) : ℝ :=
  (finiteEntropy (X.weights t)-finiteEntropy p)-eta*(area t-area 0)
```

**def** `ChatgptAudit.Micro021.microscopicHeatError`

```lean
def microscopicHeatError (rate : ℝ) (heat : ℝ → ℝ) (t : ℝ) : ℝ :=
  heat t-rate/(2*Real.pi)*modularIncrement p (X.weights t)
```

**theorem** `ChatgptAudit.Micro021.residual_entropy_decomposition` (proof elided · prova elidida)

```lean
theorem residual_entropy_decomposition (rate eta : ℝ) (area heat : ℝ → ℝ) (t : ℝ) :
    horizonBalancePrimitive rate eta area heat t=
      microscopicHeatError X rate heat t+
        rate/(2*Real.pi)*diagonalRelativeEntropy (X.weights t) p+
        rate/(2*Real.pi)*microscopicAreaError X eta area t := …
```

**theorem** `ChatgptAudit.Micro021.microscopic_residual_coefficient` (proof elided · prova elidida)

```lean
theorem microscopic_residual_coefficient (hp : ∀ i, 0<p i) (rate eta : ℝ) (area heat : ℝ → ℝ)
    (hheat : Tendsto (fun t => microscopicHeatError X rate heat t/t^2) (𝓝[<] 0) (𝓝 0))
    (harea : Tendsto (fun t => microscopicAreaError X eta area t/t^2) (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta area heat t/t^2) (𝓝[<] 0)
      (𝓝 (rate/(2*Real.pi)*(diagonalFisher p (X.tangent 0)/2))) := …
```

**theorem** `ChatgptAudit.Micro021.microscopic_clausius_iff_zero_tangent` (proof elided · prova elidida)

```lean
theorem microscopic_clausius_iff_zero_tangent (hp : ∀ i, 0<p i) (rate eta : ℝ) (hrate : rate≠0)
    (area heat : ℝ → ℝ)
    (hheat : Tendsto (fun t => microscopicHeatError X rate heat t/t^2) (𝓝[<] 0) (𝓝 0))
    (harea : Tendsto (fun t => microscopicAreaError X eta area t/t^2) (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta area heat t/t^2) (𝓝[<] 0) (𝓝 0) ↔
      X.tangent 0=0 := …
```

**theorem** `ChatgptAudit.Micro021.quadratic_matching_gives_clausius` (proof elided · prova elidida)

```lean
theorem quadratic_matching_gives_clausius (p q : ι → ℝ)
    (hs : ∑ i, p i=1) (hq : ∑ i, q i=0) (hp : ∀ i, 0<p i)
    (rate eta : ℝ) (area heat : ℝ → ℝ)
    (hheat : Tendsto (fun t => microscopicHeatError (quadraticStateCurve p q hs hq) rate heat t/t^2)
      (𝓝[<] 0) (𝓝 0))
    (harea : Tendsto (fun t => microscopicAreaError (quadraticStateCurve p q hs hq) eta area t/t^2)
      (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta area heat t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Micro021.geometric_microscopic_compatibility` (proof elided · prova elidida)

```lean
theorem geometric_microscopic_compatibility
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (Gamma : ConnectionField4)
    (T : TensorField4) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (x v : Coordinate4) (P : EquilibriumScreenData U g Gamma x v)
    (ht : ∀ i j a, Gamma x i a j=Gamma x j a i)
    (hp : ∀ i, 0<p i) (rate eta : ℝ) (hrate : rate≠0)
    (hheat : Tendsto (fun t => microscopicHeatError X rate
      (constructedHeat P T rate hU hg hT) t/t^2) (𝓝[<] 0) (𝓝 0))
    (harea : Tendsto (fun t => microscopicAreaError X eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    eta*tensorQuad (coordinateRicci Gamma x) v=
      2*Real.pi*tensorQuad (T x) v+diagonalFisher p (X.tangent 0) := …
```

### `TGLExt.MicroscopicEinsteinBridge` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MicroscopicEinsteinBridge.lean)

**structure** `ChatgptAudit.Micro021.QuadraticScreenMatching`

```lean
structure QuadraticScreenMatching (ι : Type) [Fintype ι]
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x v : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x v) (T : TensorField4) (rate eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) where
  reference : ι → ℝ
  response : ι → ℝ
  positive : ∀ i, 0<reference i
  normalized : ∑ i, reference i=1
  trace_response : ∑ i, response i=0
  heat_matching : Tendsto (fun t => microscopicHeatError
      (quadraticStateCurve reference response normalized trace_response) rate
      (constructedHeat P T rate hU hg hT) t/t^2) (𝓝[<] 0) (𝓝 0)
  area_matching : Tendsto (fun t => microscopicAreaError
      (quadraticStateCurve reference response normalized trace_response) eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.Micro021.matching_produces_clausius` (proof elided · prova elidida)

```lean
theorem matching_produces_clausius {ι : Type} [Fintype ι]
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x v : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x v) (T : TensorField4) (rate eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (M : QuadraticScreenMatching ι P T rate eta hU hg hT) :
    Tendsto (fun t => horizonBalancePrimitive rate eta
      (inducedArea g P.curve P.screen.vectors) (constructedHeat P T rate hU hg hT) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Micro021.einstein_from_quadratic_microscopic_matching` (proof elided · prova elidida)

```lean
theorem einstein_from_quadratic_microscopic_matching (ι : Type) [Fintype ι]
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (A B T : TensorField4) (rate eta : ℝ) (hrate : rate≠0) (heta : eta≠0)
    (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (hsT : ∀ x∈U, (T x)ᵀ=T x)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField B)
      (frameLeviCivita A B) T x j=0)
    (hmatch : ∀ x (hx : x∈U) v (hv : v≠0) (hn : tensorQuad (frameMetricField A x) v=0),
      Nonempty (QuadraticScreenMatching ι
        (localEquilibriumScreen U hU A B hAB hBA hA hB x v hx hv hn)
        T rate eta hU (frame_metric_smooth U A hA) hT)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      frameEinsteinTensor A B x+cosmological • frameMetricField A x=(2*Real.pi/eta) • T x := …
```

### `TGLExt.ModularFlowAlgebra` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularFlowAlgebra.lean)

**theorem** `ChatgptAudit.modularPhase_cocycle` (proof elided · prova elidida)

```lean
theorem modularPhase_cocycle (t a b c : ℝ) :
    modularPhase t (a-b) * modularPhase t (b-c) = modularPhase t (a-c) := …
```

**theorem** `ChatgptAudit.flowLevel_mul` (proof elided · prova elidida)

```lean
theorem flowLevel_mul (t : ℝ) (N : ℕ) (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowLevel P t N (a*b) = flowLevel P t N a * flowLevel P t N b := …
```

**theorem** `ChatgptAudit.flowPre_lmul` (proof elided · prova elidida)

```lean
theorem flowPre_lmul (t : ℝ) {N : ℕ} (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (v : TowerPre P) : flowPre P t (lmulPre P a v) =
      lmulPre P (flowLevel P t N a) (flowPre P t v) := …
```

**theorem** `ChatgptAudit.modularFlow_intertwines` (proof elided · prova elidida)

```lean
theorem modularFlow_intertwines (t : ℝ) {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (x : TowerHilbert P) :
    modularFlow P t (towerPi P a x) = towerPi P (flowLevel P t N a) (modularFlow P t x) := …
```

**def** `ChatgptAudit.modularConjugation`

```lean
def modularConjugation (P : SiteProfile) (t : ℝ) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) ≃⋆ₐ[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  (modularFlowUnitary P t).conjStarAlgEquiv
```

**theorem** `ChatgptAudit.modularConjugation_local` (proof elided · prova elidida)

```lean
theorem modularConjugation_local (t : ℝ) {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    modularConjugation P t (towerPi P a) = towerPi P (flowLevel P t N a) := …
```

**theorem** `ChatgptAudit.modularConjugation_towerImage` (proof elided · prova elidida)

```lean
theorem modularConjugation_towerImage (t : ℝ)
    (a : TowerHilbert P →L[ℂ] TowerHilbert P) :
    a ∈ towerImage P ↔ modularConjugation P t a ∈ towerImage P := …
```

**theorem** `ChatgptAudit.centralizer_transport` (proof elided · prova elidida)

```lean
theorem centralizer_transport
    (e : (TowerHilbert P →L[ℂ] TowerHilbert P) ≃⋆ₐ[ℂ]
      (TowerHilbert P →L[ℂ] TowerHilbert P))
    (s : Set (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hs : ∀ a, a ∈ s ↔ e a ∈ s)
    (a : TowerHilbert P →L[ℂ] TowerHilbert P) :
    a ∈ StarSubalgebra.centralizer ℂ s ↔ e a ∈ StarSubalgebra.centralizer ℂ s := …
```

**theorem** `ChatgptAudit.modularConjugation_preserves_factor` (proof elided · prova elidida)

> A invariância modular é construída sobre o bicomutante efetivo da torre.

```lean
theorem modularConjugation_preserves_factor (P : SiteProfile) (t : ℝ)
    (a : TowerHilbert P →L[ℂ] TowerHilbert P) :
    a ∈ theFactorObject P ↔ modularConjugation P t a ∈ theFactorObject P := …
```

### `TGLExt.ModularFlowHilbert` · v320 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularFlowHilbert.lean)

**def** `ChatgptAudit.modularFlow`

```lean
def modularFlow (P : SiteProfile) (t : ℝ) : TowerHilbert P → TowerHilbert P :=
  Completion.map (flowPre P t)
```

**theorem** `ChatgptAudit.modularFlow_continuous` (proof elided · prova elidida)

```lean
theorem modularFlow_continuous (t : ℝ) : Continuous (modularFlow P t) := …
```

**theorem** `ChatgptAudit.modularFlow_coe` (proof elided · prova elidida)

```lean
theorem modularFlow_coe (t : ℝ) (x : TowerPre P) :
    modularFlow P t (x : TowerHilbert P) = ((flowPre P t x : TowerPre P) : TowerHilbert P) := …
```

**theorem** `ChatgptAudit.modularFlow_group` (proof elided · prova elidida)

```lean
theorem modularFlow_group (s t : ℝ) (x : TowerHilbert P) :
    modularFlow P s (modularFlow P t x) = modularFlow P (s+t) x := …
```

**theorem** `ChatgptAudit.modularFlow_zero_time` (proof elided · prova elidida)

```lean
theorem modularFlow_zero_time (x : TowerHilbert P) : modularFlow P 0 x = x := …
```

**theorem** `ChatgptAudit.modularFlow_norm` (proof elided · prova elidida)

```lean
theorem modularFlow_norm (t : ℝ) (x : TowerHilbert P) : ‖modularFlow P t x‖ = ‖x‖ := …
```

**theorem** `ChatgptAudit.modularFlow_add` (proof elided · prova elidida)

```lean
theorem modularFlow_add (t : ℝ) (x y : TowerHilbert P) :
    modularFlow P t (x+y) = modularFlow P t x + modularFlow P t y := …
```

**theorem** `ChatgptAudit.modularFlow_smul` (proof elided · prova elidida)

```lean
theorem modularFlow_smul (t : ℝ) (c : ℂ) (x : TowerHilbert P) :
    modularFlow P t (c • x) = c • modularFlow P t x := …
```

**def** `ChatgptAudit.modularFlowLinear`

```lean
def modularFlowLinear (P : SiteProfile) (t : ℝ) : TowerHilbert P →ₗ[ℂ] TowerHilbert P where
  toFun := modularFlow P t
  map_add' := modularFlow_add t
  map_smul' := by intro c x; exact modularFlow_smul t c x
```

**def** `ChatgptAudit.modularFlowIsometry`

```lean
def modularFlowIsometry (P : SiteProfile) (t : ℝ) : TowerHilbert P →ₗᵢ[ℂ] TowerHilbert P where
  toLinearMap := modularFlowLinear P t
  norm_map' := modularFlow_norm t
```

**theorem** `ChatgptAudit.modularFlow_inverse` (proof elided · prova elidida)

```lean
theorem modularFlow_inverse (t : ℝ) (x : TowerHilbert P) :
    modularFlow P (-t) (modularFlow P t x) = x := …
```

**def** `ChatgptAudit.modularFlowUnitary`

```lean
def modularFlowUnitary (P : SiteProfile) (t : ℝ) : TowerHilbert P ≃ₗᵢ[ℂ] TowerHilbert P :=
  { modularFlowIsometry P t with
    invFun := modularFlow P (-t)
    left_inv := modularFlow_inverse t
    right_inv := by
      intro x
      change modularFlow P t (modularFlow P (-t) x) = x
      rw [modularFlow_group, add_neg_cancel, modularFlow_zero_time] }
```

**theorem** `ChatgptAudit.modularFlow_local_continuous` (proof elided · prova elidida)

```lean
theorem modularFlow_local_continuous (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Continuous (fun t : ℝ => modularFlow P t ((tof P N a : TowerPre P) : TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.modularFlow_strongly_continuous` (proof elided · prova elidida)

> Continuidade forte por aproximação local uniforme em t, usando norma unitária.

```lean
theorem modularFlow_strongly_continuous (x : TowerHilbert P) :
    Continuous (fun t : ℝ => modularFlow P t x) := …
```

### `TGLExt.ModularFlowLevel` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularFlowLevel.lean)

**def** `ChatgptAudit.modularPhase`

```lean
def modularPhase (t r : ℝ) : ℂ := Complex.exp ((t * r : ℝ) * Complex.I)
```

**theorem** `ChatgptAudit.modularPhase_add` (proof elided · prova elidida)

```lean
theorem modularPhase_add (s t r : ℝ) :
    modularPhase (s+t) r = modularPhase s r * modularPhase t r := …
```

**theorem** `ChatgptAudit.modularPhase_norm` (proof elided · prova elidida)

```lean
theorem modularPhase_norm (t r : ℝ) : ‖modularPhase t r‖ = 1 := …
```

**def** `ChatgptAudit.flowLevel`

```lean
def flowLevel (P : SiteProfile) (t : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : Matrix (chainIdx N) (chainIdx N) ℂ :=
  fun i j => modularPhase t (Real.log (towerW P N i) - Real.log (towerW P N j)) * a i j
```

**theorem** `ChatgptAudit.flowLevel_add` (proof elided · prova elidida)

```lean
theorem flowLevel_add (t : ℝ) (N : ℕ) (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowLevel P t N (a+b) = flowLevel P t N a + flowLevel P t N b := …
```

**theorem** `ChatgptAudit.flowLevel_smul` (proof elided · prova elidida)

```lean
theorem flowLevel_smul (t : ℝ) (N : ℕ) (c : ℂ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowLevel P t N (c • a) = c • flowLevel P t N a := …
```

**theorem** `ChatgptAudit.flowLevel_zero_time` (proof elided · prova elidida)

```lean
theorem flowLevel_zero_time (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowLevel P 0 N a = a := …
```

**theorem** `ChatgptAudit.flowLevel_group` (proof elided · prova elidida)

```lean
theorem flowLevel_group (s t : ℝ) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowLevel P s N (flowLevel P t N a) = flowLevel P (s+t) N a := …
```

**theorem** `ChatgptAudit.flowLevel_normSq` (proof elided · prova elidida)

```lean
theorem flowLevel_normSq (t : ℝ) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (i j : chainIdx N) : Complex.normSq (flowLevel P t N a i j) = Complex.normSq (a i j) := …
```

**theorem** `ChatgptAudit.flowLevel_inner_self` (proof elided · prova elidida)

```lean
theorem flowLevel_inner_self (t : ℝ) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (flowLevel P t N a) (flowLevel P t N a) = tInner P N a a := …
```

**theorem** `ChatgptAudit.flowLevel_step` (proof elided · prova elidida)

```lean
theorem flowLevel_step (t : ℝ) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowLevel P t (N+1) (towerStep a) = towerStep (flowLevel P t N a) := …
```

**theorem** `ChatgptAudit.flowLevel_push` (proof elided · prova elidida)

```lean
theorem flowLevel_push (P : SiteProfile) (t : ℝ) :
    ∀ {N M : ℕ} (h : N ≤ M) (a : Matrix (chainIdx N) (chainIdx N) ℂ),
      flowLevel P t M (tPush h a) = tPush h (flowLevel P t N a) := …
```

**theorem** `ChatgptAudit.flowLevel_continuous` (proof elided · prova elidida)

```lean
theorem flowLevel_continuous (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Continuous (fun t : ℝ => flowLevel P t N a) := …
```

### `TGLExt.ModularFlowPre` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularFlowPre.lean)

**def** `ChatgptAudit.flowPre`

```lean
def flowPre (P : SiteProfile) (t : ℝ) : TowerPre P → TowerPre P :=
  Quotient.map (fun x : TowerPt => (⟨x.1, flowLevel P t x.1 x.2⟩ : TowerPt)) (by
    rintro x y ⟨K, hx, hy, heq⟩
    refine ⟨K, hx, hy, ?_⟩
    show tPush hx (flowLevel P t x.1 x.2) = tPush hy (flowLevel P t y.1 y.2)
    rw [← flowLevel_push, ← flowLevel_push, heq])
```

**theorem** `ChatgptAudit.flowPre_tof` (proof elided · prova elidida)

```lean
theorem flowPre_tof (t : ℝ) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowPre P t (tof P N a) = tof P N (flowLevel P t N a) := …
```

**theorem** `ChatgptAudit.flowPre_add` (proof elided · prova elidida)

```lean
theorem flowPre_add (t : ℝ) (x y : TowerPre P) :
    flowPre P t (x+y) = flowPre P t x + flowPre P t y := …
```

**theorem** `ChatgptAudit.flowPre_smul` (proof elided · prova elidida)

```lean
theorem flowPre_smul (t : ℝ) (c : ℂ) (x : TowerPre P) :
    flowPre P t (c • x) = c • flowPre P t x := …
```

**theorem** `ChatgptAudit.flowPre_zero` (proof elided · prova elidida)

```lean
theorem flowPre_zero (t : ℝ) : flowPre P t 0 = 0 := …
```

**theorem** `ChatgptAudit.flowPre_norm` (proof elided · prova elidida)

```lean
theorem flowPre_norm (t : ℝ) (x : TowerPre P) : ‖flowPre P t x‖ = ‖x‖ := …
```

**def** `ChatgptAudit.flowPreLinear`

```lean
def flowPreLinear (P : SiteProfile) (t : ℝ) : TowerPre P →ₗ[ℂ] TowerPre P where
  toFun := flowPre P t
  map_add' := flowPre_add t
  map_smul' := by intro c x; exact flowPre_smul t c x
```

**theorem** `ChatgptAudit.flowPre_isometry` (proof elided · prova elidida)

```lean
theorem flowPre_isometry (t : ℝ) : Isometry (flowPre P t) := …
```

**theorem** `ChatgptAudit.flowPre_group` (proof elided · prova elidida)

```lean
theorem flowPre_group (s t : ℝ) (x : TowerPre P) :
    flowPre P s (flowPre P t x) = flowPre P (s+t) x := …
```

**theorem** `ChatgptAudit.flowPre_zero_time` (proof elided · prova elidida)

```lean
theorem flowPre_zero_time (x : TowerPre P) : flowPre P 0 x = x := …
```

### `TGLExt.ModularFlowSpectrum` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularFlowSpectrum.lean)

**def** `ChatgptAudit.localEigenvalue`

```lean
def localEigenvalue (P : SiteProfile) (N : ℕ) (i j : chainIdx N) : ℝ :=
  towerW P N i / towerW P N j
```

**theorem** `ChatgptAudit.localEigenvalue_pos` (proof elided · prova elidida)

```lean
theorem localEigenvalue_pos (N : ℕ) (i j : chainIdx N) : 0 < localEigenvalue P N i j := …
```

**theorem** `ChatgptAudit.deltaLevel_entry` (proof elided · prova elidida)

```lean
theorem deltaLevel_entry (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) (i j : chainIdx N) :
    towerDeltaLevel P N a i j = (localEigenvalue P N i j : ℂ) * a i j := …
```

**theorem** `ChatgptAudit.deltaLevel_single` (proof elided · prova elidida)

```lean
theorem deltaLevel_single (N : ℕ) (i j : chainIdx N) :
    towerDeltaLevel P N (Matrix.single i j 1) =
      (localEigenvalue P N i j : ℂ) • Matrix.single i j 1 := …
```

**theorem** `ChatgptAudit.flowLevel_single` (proof elided · prova elidida)

```lean
theorem flowLevel_single (t : ℝ) (N : ℕ) (i j : chainIdx N) :
    flowLevel P t N (Matrix.single i j 1) =
      modularPhase t (Real.log (localEigenvalue P N i j)) • Matrix.single i j 1 := …
```

**def** `ChatgptAudit.localEigenvector`

```lean
def localEigenvector (P : SiteProfile) (N : ℕ) (i j : chainIdx N) : TowerHilbert P :=
  ((tof P N (Matrix.single i j 1) : TowerPre P) : TowerHilbert P)
```

**theorem** `ChatgptAudit.localEigenvector_mem` (proof elided · prova elidida)

```lean
theorem localEigenvector_mem (N : ℕ) (i j : chainIdx N) :
    localEigenvector P N i j ∈ modularSquareDomain P := …
```

**theorem** `ChatgptAudit.delta_eigenvector` (proof elided · prova elidida)

```lean
theorem delta_eigenvector (N : ℕ) (i j : chainIdx N) :
    towerDeltaClosed P ⟨localEigenvector P N i j, localEigenvector_mem N i j⟩ =
      (localEigenvalue P N i j : ℂ) • localEigenvector P N i j := …
```

**theorem** `ChatgptAudit.modularFlow_eigenvector` (proof elided · prova elidida)

```lean
theorem modularFlow_eigenvector (t : ℝ) (N : ℕ) (i j : chainIdx N) :
    modularFlow P t (localEigenvector P N i j) =
      modularPhase t (Real.log (localEigenvalue P N i j)) • localEigenvector P N i j := …
```

**def** `ChatgptAudit.localEigenvectors`

```lean
def localEigenvectors (P : SiteProfile) : Set (TowerHilbert P) :=
  {x | ∃ (N : ℕ) (i j : chainIdx N), x = localEigenvector P N i j}
```

**theorem** `ChatgptAudit.level_mem_eigenspan` (proof elided · prova elidida)

```lean
theorem level_mem_eigenspan (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    levelEmbedding P N a ∈ Submodule.span ℂ (localEigenvectors P) := …
```

**theorem** `ChatgptAudit.localEigenvectors_total` (proof elided · prova elidida)

```lean
theorem localEigenvectors_total :
    Dense (Submodule.span ℂ (localEigenvectors P) : Set (TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.modularFlow_spectral_unique` (proof elided · prova elidida)

> Unicidade do multiplicador espectral limitado na família total de autovetores de Δ.

```lean
theorem modularFlow_spectral_unique (t : ℝ)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hT : ∀ (N : ℕ) (i j : chainIdx N), T (localEigenvector P N i j) =
      modularPhase t (Real.log (localEigenvalue P N i j)) • localEigenvector P N i j) :
    ∀ x : TowerHilbert P, T x = modularFlow P t x := …
```

### `TGLExt.ModularInverse` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularInverse.lean)

**theorem** `ChatgptAudit.modulator_reciprocal` (proof elided · prova elidida)

> A relação JAJ=A⁻¹ é expressa no gráfico, sem estender o domínio por decreto.

```lean
theorem modulator_reciprocal (x : closedTomitaDomain P) :
    ∃ hy : towerJ P (closedModulatorCandidate P x) ∈ closedTomitaDomain P,
      closedModulatorCandidate P ⟨towerJ P (closedModulatorCandidate P x), hy⟩ =
        towerJ P (x : TowerHilbert P) := …
```

**theorem** `ChatgptAudit.delta_reciprocal` (proof elided · prova elidida)

```lean
theorem delta_reciprocal (x : modularSquareDomain P) :
    ∃ hy : towerJ P (towerDeltaClosed P x) ∈ modularSquareDomain P,
      towerDeltaClosed P ⟨towerJ P (towerDeltaClosed P x), hy⟩ =
        towerJ P (x : TowerHilbert P) := …
```

**theorem** `ChatgptAudit.delta_graph_J_swap` (proof elided · prova elidida)

> Forma completa de JΔJ=Δ⁻¹, como equivalência de gráficos.

```lean
theorem delta_graph_J_swap (x y : TowerHilbert P) :
    (x, y) ∈ (towerDeltaClosed P).graph ↔
      (towerJ P y, towerJ P x) ∈ (towerDeltaClosed P).graph := …
```

**theorem** `ChatgptAudit.delta_injective` (proof elided · prova elidida)

```lean
theorem delta_injective :
    Function.Injective (fun x : modularSquareDomain P => towerDeltaClosed P x) := …
```

**theorem** `ChatgptAudit.delta_positive_selfadjoint` (proof elided · prova elidida)

```lean
theorem delta_positive_selfadjoint (P : SiteProfile) :
    IsSelfAdjoint (towerDeltaClosed P) ∧
      ∀ x : modularSquareDomain P,
        0 ≤ (inner ℂ (x : TowerHilbert P) (towerDeltaClosed P x)).re := …
```

### `TGLExt.ModularPower` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularPower.lean)

**abbrev** `ChatgptAudit.deltaImaginaryPower`

> Potência imaginária construída pelo multiplicador espectral λ ↦ exp(it log λ).
>     A caracterização na família total de autovetores foi provada em ModularFlowSpectrum.

```lean
abbrev deltaImaginaryPower (P : SiteProfile) (t : ℝ) := modularFlowUnitary P t
```

**theorem** `ChatgptAudit.deltaImaginaryPower_spectral` (proof elided · prova elidida)

```lean
theorem deltaImaginaryPower_spectral (P : SiteProfile) (t : ℝ) :
    (∀ (N : ℕ) (i j : chainIdx N),
      deltaImaginaryPower P t (localEigenvector P N i j) =
        modularPhase t (Real.log (localEigenvalue P N i j)) • localEigenvector P N i j) ∧
    (∀ T : TowerHilbert P →L[ℂ] TowerHilbert P,
      (∀ (N : ℕ) (i j : chainIdx N), T (localEigenvector P N i j) =
        modularPhase t (Real.log (localEigenvalue P N i j)) • localEigenvector P N i j) →
      ∀ x, T x = deltaImaginaryPower P t x) := …
```

**theorem** `ChatgptAudit.flowLevel_one` (proof elided · prova elidida)

```lean
theorem flowLevel_one (t : ℝ) (N : ℕ) :
    flowLevel P t N (1 : Matrix (chainIdx N) (chainIdx N) ℂ) = 1 := …
```

**theorem** `ChatgptAudit.modularFlow_fixes_omega` (proof elided · prova elidida)

```lean
theorem modularFlow_fixes_omega (t : ℝ) : modularFlow P t (hOmega P) = hOmega P := …
```

**theorem** `ChatgptAudit.modularConjugation_preserves_state` (proof elided · prova elidida)

```lean
theorem modularConjugation_preserves_state (t : ℝ)
    (a : TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaState P (modularConjugation P t a) = omegaState P a := …
```

**theorem** `ChatgptAudit.modular_power_group_and_continuity` (proof elided · prova elidida)

```lean
theorem modular_power_group_and_continuity (P : SiteProfile) :
    (∀ (s t : ℝ) (x : TowerHilbert P),
      deltaImaginaryPower P s (deltaImaginaryPower P t x) = deltaImaginaryPower P (s+t) x) ∧
    (∀ x : TowerHilbert P, Continuous (fun t : ℝ => deltaImaginaryPower P t x)) ∧
    (∀ (t : ℝ) (a : TowerHilbert P →L[ℂ] TowerHilbert P),
      a ∈ theFactorObject P ↔ modularConjugation P t a ∈ theFactorObject P) := …
```

### `TGLExt.ModularProbe` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularProbe.lean)

**theorem** `ChatgptAudit.root_mul_density_inverse` (proof elided · prova elidida)

```lean
theorem root_mul_density_inverse (P : SiteProfile) (N : ℕ) :
    profileRoot P N * rhoMatInv P N = profileRootInv P N := …
```

**theorem** `ChatgptAudit.modular_twist_of_J` (proof elided · prova elidida)

```lean
theorem modular_twist_of_J (P : SiteProfile) (N : ℕ)
    (b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    modTwist P (profileJlevel P N b) = towerDeltaHalfLevel P N b := …
```

**theorem** `ChatgptAudit.towerJ_inner_flip` (proof elided · prova elidida)

```lean
theorem towerJ_inner_flip (u v : TowerHilbert P) :
    inner ℂ u (towerJ P v) = inner ℂ v (towerJ P u) := …
```

**theorem** `ChatgptAudit.modulator_pairing_local` (proof elided · prova elidida)

> Identidade no domínio COMPLETO de JS, testada por qualquer vetor local.

```lean
theorem modulator_pairing_local (x : closedTomitaDomain P) {N : ℕ}
    (b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    inner ℂ ((tof P N b : TowerPre P) : TowerHilbert P) (closedModulatorCandidate P x) =
      inner ℂ ((tof P N (towerDeltaHalfLevel P N b) : TowerPre P) : TowerHilbert P)
        (x : TowerHilbert P) := …
```

### `TGLExt.ModularSignatureObstruction` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularSignatureObstruction.lean)

**def** `ChatgptAudit.boost4`

```lean
def boost4 (s : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![Real.cosh s,Real.sinh s,0,0; Real.sinh s,Real.cosh s,0,0; 0,0,1,0; 0,0,0,1]
```

**def** `ChatgptAudit.splitMetric4`

```lean
def splitMetric4 : Matrix (Fin 4) (Fin 4) ℝ := Matrix.diagonal ![1,-1,1,-1]
```

**theorem** `ChatgptAudit.boost4_preserves_eta` (proof elided · prova elidida)

```lean
theorem boost4_preserves_eta (s : ℝ) : (boost4 s)ᵀ*eta4*boost4 s=eta4 := …
```

**theorem** `ChatgptAudit.boost4_preserves_split` (proof elided · prova elidida)

```lean
theorem boost4_preserves_split (s : ℝ) : (boost4 s)ᵀ*splitMetric4*boost4 s=splitMetric4 := …
```

**theorem** `ChatgptAudit.boost4_not_euclidean` (proof elided · prova elidida)

```lean
theorem boost4_not_euclidean {s : ℝ} (hs : s≠0) : (boost4 s)ᵀ*boost4 s ≠ 1 := …
```

**theorem** `ChatgptAudit.lorentz_solder_boost_invariant` (proof elided · prova elidida)

```lean
theorem lorentz_solder_boost_invariant (s : ℝ) (E : Matrix (Fin 4) (Fin 4) ℝ) :
    solderMetric4 (boost4 s*E)=solderMetric4 E := …
```

**theorem** `ChatgptAudit.euclidean_solder_not_boost_invariant` (proof elided · prova elidida)

```lean
theorem euclidean_solder_not_boost_invariant {s : ℝ} (hs : s≠0)
    (E : Matrix (Fin 4) (Fin 4) ℝ) (hE : IsUnit E.det) :
    (boost4 s*E)ᵀ*(boost4 s*E) ≠ Eᵀ*E := …
```

**theorem** `ChatgptAudit.real_gram_cannot_equal_eta` (proof elided · prova elidida)

```lean
theorem real_gram_cannot_equal_eta (E : Matrix (Fin 4) (Fin 4) ℝ) : Eᵀ*E ≠ eta4 := …
```

**theorem** `ChatgptAudit.single_boost_has_two_signatures` (proof elided · prova elidida)

```lean
theorem single_boost_has_two_signatures (s : ℝ) :
    ((boost4 s)ᵀ*eta4*boost4 s=eta4) ∧
    ((boost4 s)ᵀ*splitMetric4*boost4 s=splitMetric4) ∧
    splitMetric4 ≠ eta4 := …
```

**theorem** `ChatgptAudit.positive_norm_isometry_no_exp_eigenvector` (proof elided · prova elidida)

```lean
theorem positive_norm_isometry_no_exp_eigenvector {H : Type*}
    [NormedAddCommGroup H] [NormedSpace ℝ H] (U : H →ₗᵢ[ℝ] H)
    {v : H} (hv : v≠0) {s : ℝ} (he : U v=Real.exp s • v) : s=0 := …
```

**theorem** `ChatgptAudit.boost4_null_expand` (proof elided · prova elidida)

```lean
theorem boost4_null_expand (s : ℝ) :
    (boost4 s).mulVec ![1,1,0,0] = Real.exp s • ![1,1,0,0] := …
```

**theorem** `ChatgptAudit.no_injective_isometric_boost_intertwiner` (proof elided · prova elidida)

```lean
theorem no_injective_isometric_boost_intertwiner {H : Type*}
    [NormedAddCommGroup H] [NormedSpace ℝ H] (U : H →ₗᵢ[ℝ] H)
    (F : (Fin 4 → ℝ) →ₗ[ℝ] H) (hF : Function.Injective F) {s : ℝ}
    (hintertwine : ∀ v, U (F v)=F ((boost4 s).mulVec v)) : s=0 := …
```

**theorem** `ChatgptAudit.concrete_frame_euclidean_not_invariant` (proof elided · prova elidida)

```lean
theorem concrete_frame_euclidean_not_invariant {s : ℝ} (hs : s≠0) :
    (boost4 s*modularFrame)ᵀ*(boost4 s*modularFrame) ≠ modularFrameᵀ*modularFrame := …
```

### `TGLExt.ModularSquare` · v320 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularSquare.lean)

**def** `ChatgptAudit.modularSquareDomain`

> Domínio do quadrado: x pertence ao domínio de A e Ax também.

```lean
def modularSquareDomain (P : SiteProfile) : Submodule ℂ (TowerHilbert P) :=
  ((closedModulatorCandidate P).domain.comap (closedModulatorCandidate P).toFun).map
    (closedModulatorCandidate P).domain.subtype
```

**theorem** `ChatgptAudit.squareDomain_le` (proof elided · prova elidida)

```lean
theorem squareDomain_le : modularSquareDomain P ≤ (closedModulatorCandidate P).domain := …
```

**def** `ChatgptAudit.squareInput`

```lean
def squareInput (P : SiteProfile) : modularSquareDomain P →ₗ[ℂ] (closedModulatorCandidate P).domain :=
  Submodule.inclusion squareDomain_le
```

**theorem** `ChatgptAudit.squareInput_image_mem` (proof elided · prova elidida)

```lean
theorem squareInput_image_mem (x : modularSquareDomain P) :
    closedModulatorCandidate P (squareInput P x) ∈ (closedModulatorCandidate P).domain := …
```

**def** `ChatgptAudit.squareMid`

```lean
def squareMid (P : SiteProfile) : modularSquareDomain P →ₗ[ℂ] (closedModulatorCandidate P).domain :=
  ((closedModulatorCandidate P).toFun.comp (squareInput P)).codRestrict
    (closedModulatorCandidate P).domain squareInput_image_mem
```

**def** `ChatgptAudit.towerDeltaClosed`

```lean
def towerDeltaClosed (P : SiteProfile) : TowerHilbert P →ₗ.[ℂ] TowerHilbert P where
  domain := modularSquareDomain P
  toFun := (closedModulatorCandidate P).toFun.comp (squareMid P)
```

**theorem** `ChatgptAudit.squareInput_coe` (proof elided · prova elidida)

```lean
theorem squareInput_coe (x : modularSquareDomain P) :
    (squareInput P x : TowerHilbert P) = (x : TowerHilbert P) := …
```

**theorem** `ChatgptAudit.squareMid_coe` (proof elided · prova elidida)

```lean
theorem squareMid_coe (x : modularSquareDomain P) :
    (squareMid P x : TowerHilbert P) = closedModulatorCandidate P (squareInput P x) := …
```

**theorem** `ChatgptAudit.delta_apply` (proof elided · prova elidida)

```lean
theorem delta_apply (x : modularSquareDomain P) :
    towerDeltaClosed P x = closedModulatorCandidate P (squareMid P x) := …
```

**theorem** `ChatgptAudit.squareDomain_iff` (proof elided · prova elidida)

```lean
theorem squareDomain_iff (x : TowerHilbert P) :
    x ∈ modularSquareDomain P ↔
      ∃ hx : x ∈ (closedModulatorCandidate P).domain,
        closedModulatorCandidate P ⟨x, hx⟩ ∈ (closedModulatorCandidate P).domain := …
```

**theorem** `ChatgptAudit.delta_is_symmetric` (proof elided · prova elidida)

```lean
theorem delta_is_symmetric : (towerDeltaClosed P).IsFormalAdjoint (towerDeltaClosed P) := …
```

**theorem** `ChatgptAudit.delta_quadratic` (proof elided · prova elidida)

```lean
theorem delta_quadratic (x : modularSquareDomain P) :
    inner ℂ (x : TowerHilbert P) (towerDeltaClosed P x) =
      inner ℂ (closedModulatorCandidate P (squareInput P x))
        (closedModulatorCandidate P (squareInput P x)) := …
```

**theorem** `ChatgptAudit.delta_positive` (proof elided · prova elidida)

```lean
theorem delta_positive (x : modularSquareDomain P) :
    0 ≤ (inner ℂ (x : TowerHilbert P) (towerDeltaClosed P x)).re := …
```

**theorem** `ChatgptAudit.levelSpace_mem_squareDomain` (proof elided · prova elidida)

```lean
theorem levelSpace_mem_squareDomain {N : ℕ} {x : TowerHilbert P}
    (hx : x ∈ levelSpace P N) : x ∈ modularSquareDomain P := …
```

**theorem** `ChatgptAudit.squareDomain_dense` (proof elided · prova elidida)

```lean
theorem squareDomain_dense : Dense (modularSquareDomain P : Set (TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.square_local` (proof elided · prova elidida)

```lean
theorem square_local (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerDeltaClosed P ⟨((tof P N a : TowerPre P) : TowerHilbert P),
      levelSpace_mem_squareDomain (N := N) ⟨a, rfl⟩⟩ =
        ((tof P N (towerDeltaLevel P N a) : TowerPre P) : TowerHilbert P) := …
```

### `TGLExt.ModularSquareAdjoint` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularSquareAdjoint.lean)

**theorem** `ChatgptAudit.delta_preserves_level` (proof elided · prova elidida)

```lean
theorem delta_preserves_level {N : ℕ} (x : modularSquareDomain P)
    (hx : (x : TowerHilbert P) ∈ levelSpace P N) :
    towerDeltaClosed P x ∈ levelSpace P N := …
```

**def** `ChatgptAudit.WeakDeltaPair`

```lean
def WeakDeltaPair (P : SiteProfile) (x y : TowerHilbert P) : Prop :=
  ∀ (N : ℕ) (b : levelSpace P N), inner ℂ (b : TowerHilbert P) y =
    inner ℂ (towerDeltaClosed P ⟨b, levelSpace_mem_squareDomain b.property⟩) x
```

**theorem** `ChatgptAudit.delta_weak_pair` (proof elided · prova elidida)

```lean
theorem delta_weak_pair (x : modularSquareDomain P) :
    WeakDeltaPair P x (towerDeltaClosed P x) := …
```

**theorem** `ChatgptAudit.weak_delta_projects` (proof elided · prova elidida)

```lean
theorem weak_delta_projects {x y : TowerHilbert P} (h : WeakDeltaPair P x y) (N : ℕ) :
    towerDeltaClosed P ⟨levelProject P N x,
      levelSpace_mem_squareDomain (levelProject_mem N x)⟩ = levelProject P N y := …
```

**theorem** `ChatgptAudit.weak_delta_energy_bound` (proof elided · prova elidida)

> A estimativa de energia controla a primeira potência antes de afirmar domínio.

```lean
theorem weak_delta_energy_bound {x y : TowerHilbert P} (h : WeakDeltaPair P x y) (N : ℕ) :
    ‖closedModulatorCandidate P ⟨levelProject P N x,
      levelSpace_mem_domain (levelProject_mem N x)⟩‖ ≤ ‖x‖ + ‖y‖ + 1 := …
```

**theorem** `ChatgptAudit.weak_delta_functional_bound` (proof elided · prova elidida)

```lean
theorem weak_delta_functional_bound {x y : TowerHilbert P} (h : WeakDeltaPair P x y)
    (b : (closedModulatorCandidate P).domain) :
    ‖inner ℂ x (closedModulatorCandidate P b)‖ ≤ (‖x‖ + ‖y‖ + 1) * ‖(b : TowerHilbert P)‖ := …
```

**theorem** `ChatgptAudit.weak_delta_first_domain` (proof elided · prova elidida)

```lean
theorem weak_delta_first_domain {x y : TowerHilbert P} (h : WeakDeltaPair P x y) :
    x ∈ (closedModulatorCandidate P).domain := …
```

**theorem** `ChatgptAudit.weak_delta_second_graph` (proof elided · prova elidida)

> A segunda condição de domínio segue da caracterização fraca já provada de A.

```lean
theorem weak_delta_second_graph {x y : TowerHilbert P} (h : WeakDeltaPair P x y) :
    (closedModulatorCandidate P ⟨x, weak_delta_first_domain h⟩, y) ∈
      (closedModulatorCandidate P).graph := …
```

**theorem** `ChatgptAudit.weak_delta_mem_graph` (proof elided · prova elidida)

```lean
theorem weak_delta_mem_graph {x y : TowerHilbert P} (h : WeakDeltaPair P x y) :
    (x, y) ∈ (towerDeltaClosed P).graph := …
```

**theorem** `ChatgptAudit.delta_adjoint_le` (proof elided · prova elidida)

```lean
theorem delta_adjoint_le : LinearPMap.adjoint (towerDeltaClosed P) ≤ towerDeltaClosed P := …
```

**theorem** `ChatgptAudit.delta_selfadjoint` (proof elided · prova elidida)

```lean
theorem delta_selfadjoint : IsSelfAdjoint (towerDeltaClosed P) := …
```

**theorem** `ChatgptAudit.delta_closed` (proof elided · prova elidida)

```lean
theorem delta_closed : (towerDeltaClosed P).IsClosed := …
```

### `TGLExt.ModulatorPolar` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModulatorPolar.lean)

**theorem** `ChatgptAudit.closedTomita_injective` (proof elided · prova elidida)

```lean
theorem closedTomita_injective : Function.Injective (closedTomita P) := …
```

**theorem** `ChatgptAudit.modulatorCandidate_injective` (proof elided · prova elidida)

```lean
theorem modulatorCandidate_injective :
    Function.Injective (fun x : closedTomitaDomain P => closedModulatorCandidate P x) := …
```

**theorem** `ChatgptAudit.modulatorCandidate_denseRange` (proof elided · prova elidida)

```lean
theorem modulatorCandidate_denseRange :
    DenseRange (fun x : closedTomitaDomain P => closedModulatorCandidate P x) := …
```

**abbrev** `ChatgptAudit.towerDeltaHalfClosed`

> A parte positiva fechada da fatoração polar, agora com positividade e adjunto provados.
>     A construção tipada do quadrado Δ e do cálculo espectral é uma obrigação separada.

```lean
abbrev towerDeltaHalfClosed (P : SiteProfile) := closedModulatorCandidate P
```

**theorem** `ChatgptAudit.tower_polar_decomposition` (proof elided · prova elidida)

```lean
theorem tower_polar_decomposition (P : SiteProfile) :
    IsSelfAdjoint (towerDeltaHalfClosed P) ∧
    (∀ x : closedTomitaDomain P,
      0 ≤ (inner ℂ (x : TowerHilbert P) (towerDeltaHalfClosed P x)).re) ∧
    Function.Injective (fun x : closedTomitaDomain P => towerDeltaHalfClosed P x) ∧
    DenseRange (fun x : closedTomitaDomain P => towerDeltaHalfClosed P x) ∧
    (∀ x : closedTomitaDomain P,
      closedTomita P x = towerJ P (towerDeltaHalfClosed P x)) := …
```

### `TGLExt.ModulatorPositive` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModulatorPositive.lean)

**theorem** `ChatgptAudit.half_level_entry` (proof elided · prova elidida)

```lean
theorem half_level_entry (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (i j : chainIdx N) :
    towerDeltaHalfLevel P N a i j =
      ((Real.sqrt (towerW P N i) / Real.sqrt (towerW P N j) : ℝ) : ℂ) * a i j := …
```

**theorem** `ChatgptAudit.half_level_quadratic` (proof elided · prova elidida)

```lean
theorem half_level_quadratic (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N a (towerDeltaHalfLevel P N a) =
      ((∑ k, towerW P N k * ∑ j,
        (Real.sqrt (towerW P N j) / Real.sqrt (towerW P N k)) *
          Complex.normSq (a j k) : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.half_level_positive` (proof elided · prova elidida)

```lean
theorem half_level_positive (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    0 ≤ (tInner P N a (towerDeltaHalfLevel P N a)).re := …
```

**theorem** `ChatgptAudit.modulator_local_positive` (proof elided · prova elidida)

```lean
theorem modulator_local_positive (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    0 ≤ (inner ℂ ((tof P N a : TowerPre P) : TowerHilbert P)
      (closedModulatorCandidate P ⟨((tof P N a : TowerPre P) : TowerHilbert P),
        local_vector_mem_domain a⟩)).re := …
```

**theorem** `ChatgptAudit.modulator_level_positive` (proof elided · prova elidida)

```lean
theorem modulator_level_positive {N : ℕ} (x : closedTomitaDomain P)
    (hx : (x : TowerHilbert P) ∈ levelSpace P N) :
    0 ≤ (inner ℂ (x : TowerHilbert P) (closedModulatorCandidate P x)).re := …
```

**theorem** `ChatgptAudit.modulatorCandidate_positive` (proof elided · prova elidida)

> Positividade no domínio completo, passada pelo limite em norma de gráfico.

```lean
theorem modulatorCandidate_positive (x : closedTomitaDomain P) :
    0 ≤ (inner ℂ (x : TowerHilbert P) (closedModulatorCandidate P x)).re := …
```

**theorem** `ChatgptAudit.JS_positive_selfadjoint` (proof elided · prova elidida)

```lean
theorem JS_positive_selfadjoint (P : SiteProfile) :
    IsSelfAdjoint (closedModulatorCandidate P) ∧
      ∀ x : closedTomitaDomain P,
        0 ≤ (inner ℂ (x : TowerHilbert P) (closedModulatorCandidate P x)).re := …
```

### `TGLExt.ModulatorSelfAdjoint` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModulatorSelfAdjoint.lean)

**def** `ChatgptAudit.WeakModulatorPair`

> A condição fraca usa apenas os andares, mas testa x e y em todo H.

```lean
def WeakModulatorPair (P : SiteProfile) (x y : TowerHilbert P) : Prop :=
  ∀ (N : ℕ) (b : levelSpace P N),
    inner ℂ (b : TowerHilbert P) y =
      inner ℂ (closedModulatorCandidate P ⟨b, levelSpace_mem_domain b.property⟩) x
```

**theorem** `ChatgptAudit.modulator_weak_pair` (proof elided · prova elidida)

```lean
theorem modulator_weak_pair (x : closedTomitaDomain P) :
    WeakModulatorPair P x (closedModulatorCandidate P x) := …
```

**theorem** `ChatgptAudit.weak_pair_projects` (proof elided · prova elidida)

```lean
theorem weak_pair_projects {x y : TowerHilbert P} (h : WeakModulatorPair P x y) (N : ℕ) :
    closedModulatorCandidate P ⟨levelProject P N x,
      levelSpace_mem_domain (levelProject_mem N x)⟩ = levelProject P N y := …
```

**theorem** `ChatgptAudit.weak_pair_mem_graph` (proof elided · prova elidida)

```lean
theorem weak_pair_mem_graph {x y : TowerHilbert P} (h : WeakModulatorPair P x y) :
    (x, y) ∈ (closedModulatorCandidate P).graph := …
```

**theorem** `ChatgptAudit.modulator_graph_iff_weak` (proof elided · prova elidida)

```lean
theorem modulator_graph_iff_weak (x y : TowerHilbert P) :
    (x, y) ∈ (closedModulatorCandidate P).graph ↔ WeakModulatorPair P x y := …
```

**theorem** `ChatgptAudit.modulator_projection_commutes` (proof elided · prova elidida)

```lean
theorem modulator_projection_commutes (x : closedTomitaDomain P) (N : ℕ) :
    closedModulatorCandidate P ⟨levelProject P N x,
      levelSpace_mem_domain (levelProject_mem N (x : TowerHilbert P))⟩ =
        levelProject P N (closedModulatorCandidate P x) := …
```

**theorem** `ChatgptAudit.modulator_is_symmetric` (proof elided · prova elidida)

```lean
theorem modulator_is_symmetric :
    (closedModulatorCandidate P).IsFormalAdjoint (closedModulatorCandidate P) := …
```

**theorem** `ChatgptAudit.modulator_adjoint_le` (proof elided · prova elidida)

> O adjunto inteiro satisfaz os testes locais e, portanto, pertence ao gráfico de JS.

```lean
theorem modulator_adjoint_le :
    LinearPMap.adjoint (closedModulatorCandidate P) ≤ closedModulatorCandidate P := …
```

**theorem** `ChatgptAudit.modulatorCandidate_selfadjoint` (proof elided · prova elidida)

> JS da torre é auto-adjunto, sem hipótese de auto-adjunticidade ou base importada.

```lean
theorem modulatorCandidate_selfadjoint : IsSelfAdjoint (closedModulatorCandidate P) := …
```

### `TGLExt.NullCongruenceControls` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NullCongruenceControls.lean)

**theorem** `ChatgptAudit.Flow018.control_direction_nonzero` (proof elided · prova elidida)

```lean
theorem control_direction_nonzero : horizonControlDirection≠0 := …
```

**theorem** `ChatgptAudit.Flow018.flat_constructed_congruence_control` (proof elided · prova elidida)

```lean
theorem flat_constructed_congruence_control :
    ∃ N : Set Coordinate4, IsOpen N ∧ (0:Coordinate4)∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V 0=horizonControlDirection ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad eta4 (V x)=0) ∧
        EqOn (vectorAcceleration (frameLeviCivita (fun _ => 1) (fun _ => 1)) V)
          (fun _ => 0) N := …
```

**theorem** `ChatgptAudit.Flow018.curved_constructed_congruence_control` (proof elided · prova elidida)

```lean
theorem curved_constructed_congruence_control :
    (∃ N : Set Coordinate4, IsOpen N ∧ (0:Coordinate4)∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V 0=horizonControlDirection ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad (controlConformalMetric x) (V x)=0) ∧
        EqOn (vectorAcceleration controlConformalConnection V) (fun _ => 0) N) ∧
    coordinateCurvature controlConformalConnection (0:Coordinate4) 1 2 1 2=1 := …
```

**theorem** `ChatgptAudit.Flow018.geodesic_nullity_does_not_force_zero_expansion` (proof elided · prova elidida)

```lean
theorem geodesic_nullity_does_not_force_zero_expansion :
    SmoothVectorOn univ expandingNullVelocity ∧
    (∀ x, expandingNullVelocity x≠0) ∧
    (∀ x, tensorQuad (controlConformalMetric x) (expandingNullVelocity x)=0) ∧
    (∀ x, vectorAcceleration controlConformalConnection expandingNullVelocity x=0) ∧
    vectorExpansion controlConformalConnection expandingNullVelocity 0=2 := …
```

### `TGLExt.NullCongruenceField` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NullCongruenceField.lean)

**def** `ChatgptAudit.Flow018.shootingCongruence`

```lean
def shootingCongruence (x : Coordinate4) : Coordinate4 :=
  shootingVelocity F ell W (C.chart.symm x)
```

**theorem** `ChatgptAudit.Flow018.chart_position_inverse` (proof elided · prova elidida)

```lean
theorem chart_position_inverse (x : Coordinate4) (hx : x∈C.chart.target) :
    shootingPosition F ell W (C.chart.symm x)=x := …
```

**theorem** `ChatgptAudit.Flow018.congruence_smooth` (proof elided · prova elidida)

```lean
theorem congruence_smooth (hU : IsOpen U) (hG : SmoothConnectionOn U Gamma)
    (hW : ContDiffOn ℝ ∞ W U) :
    SmoothVectorOn C.chart.target (shootingCongruence F ell W C) := …
```

**theorem** `ChatgptAudit.Flow018.congruence_target_subset` (proof elided · prova elidida)

```lean
theorem congruence_target_subset : C.chart.target ⊆ U := …
```

**theorem** `ChatgptAudit.Flow018.congruence_nonzero` (proof elided · prova elidida)

```lean
theorem congruence_nonzero (x : Coordinate4) (hx : x∈C.chart.target) :
    shootingCongruence F ell W C x≠0 := …
```

**theorem** `ChatgptAudit.Flow018.congruence_base_mem` (proof elided · prova elidida)

```lean
theorem congruence_base_mem (hWp : W p=v) : p∈C.chart.target := …
```

**theorem** `ChatgptAudit.Flow018.congruence_base_value` (proof elided · prova elidida)

```lean
theorem congruence_base_value (hWp : W p=v) :
    shootingCongruence F ell W C p=v := …
```

**theorem** `ChatgptAudit.Flow018.congruence_null` (proof elided · prova elidida)

```lean
theorem congruence_null (g : TensorField4) (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hm : MetricCompatibleOn U g Gamma) (hn : ∀ x∈U, tensorQuad (g x) (W x)=0)
    (x : Coordinate4) (hx : x∈C.chart.target) :
    tensorQuad (g x) (shootingCongruence F ell W C x)=0 := …
```

**theorem** `ChatgptAudit.Flow018.congruence_geodesic` (proof elided · prova elidida)

```lean
theorem congruence_geodesic (hell : ell v=1) (hU : IsOpen U)
    (hG : SmoothConnectionOn U Gamma) (hW : ContDiffOn ℝ ∞ W U) :
    EqOn (vectorAcceleration Gamma (shootingCongruence F ell W C)) (fun _ => 0)
      C.chart.target := …
```

### `TGLExt.NullGeodesicConservation` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NullGeodesicConservation.lean)

**theorem** `ChatgptAudit.Screen015.geodesic_energy_derivative` (proof elided · prova elidida)

```lean
theorem geodesic_energy_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hm : MetricCompatibleOn U g Gamma)
    (curve velocity : ℝ → Coordinate4) (t : ℝ) (ht : curve t∈U)
    (hc : HasDerivAt curve (velocity t) t)
    (hv : HasDerivAt velocity (sprayAcceleration Gamma (curve t) (velocity t)) t) :
    HasDerivAt (fun s => tensorQuad (g (curve s)) (velocity s)) 0 t := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_flow_energy_conserved` (proof elided · prova elidida)

```lean
theorem geodesic_flow_energy_conserved (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hm : MetricCompatibleOn U g Gamma)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    tensorQuad (g (F.flow (q,t)).1) (F.flow (q,t)).2=tensorQuad (g q.1) q.2 := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_flow_null_preserved` (proof elided · prova elidida)

```lean
theorem geodesic_flow_null_preserved (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hm : MetricCompatibleOn U g Gamma)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) (hn : tensorQuad (g q.1) q.2=0)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    tensorQuad (g (F.flow (q,t)).1) (F.flow (q,t)).2=0 := …
```

**def** `ChatgptAudit.Screen015.leviCivitaGeodesicFlow`

```lean
def leviCivitaGeodesicFlow (U : Set Coordinate4) (hU : IsOpen U)
    (E D : TensorField4) (hE : SmoothMatrixOn U E) (hD : SmoothMatrixOn U D)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    LocalPhaseFlow (geodesicSpray (frameLeviCivita E D)) (regularPhaseDomain U) (x,v) :=
  localGeodesicFlow U hU (frameLeviCivita E D)
    (levi_civita_field_smooth U hU (frameMetricField E) (inverseFrameMetricField D)
      (frame_metric_smooth U E hE) (inverse_frame_metric_smooth U D hD)) x v hx hv
```

**theorem** `ChatgptAudit.Screen015.local_levi_civita_null_geodesics` (proof elided · prova elidida)

```lean
theorem local_levi_civita_null_geodesics (U : Set Coordinate4) (hU : IsOpen U)
    (E D : TensorField4) (hED : ∀ y∈U, E y*D y=1) (hDE : ∀ y∈U, D y*E y=1)
    (hE : SmoothMatrixOn U E) (hD : SmoothMatrixOn U D)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    ∃ F : LocalPhaseFlow (geodesicSpray (frameLeviCivita E D)) (regularPhaseDomain U) (x,v),
      ∀ q∈Metric.ball (x,v) F.radius, tensorQuad (frameMetricField E q.1) q.2=0 →
        ∀ t∈Ioo (-F.radius) F.radius,
          tensorQuad (frameMetricField E (F.flow (q,t)).1) (F.flow (q,t)).2=0 := …
```

### `TGLExt.NullJetAlgebra` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NullJetAlgebra.lean)

**def** `ChatgptAudit.Flow019.nullCorrection`

```lean
def nullCorrection (g : Tensor4) (u n : Coordinate4) : Coordinate4 :=
  u-(tensorQuad g u/(2*tensorPair g u n)) • n
```

**theorem** `ChatgptAudit.Flow019.quadratic_sub_null_direction` (proof elided · prova elidida)

```lean
theorem quadratic_sub_null_direction (g : Tensor4) (u n : Coordinate4) (c : ℝ) :
    tensorQuad g (u-c • n)=tensorQuad g u-
      c*(tensorPair g u n+tensorPair g n u)+c^2*tensorQuad g n := …
```

**theorem** `ChatgptAudit.Flow019.null_correction_null` (proof elided · prova elidida)

```lean
theorem null_correction_null (g : Tensor4) (u n : Coordinate4) (hg : gᵀ=g)
    (hn : tensorQuad g n=0) (hd : tensorPair g u n≠0) :
    tensorQuad g (nullCorrection g u n)=0 := …
```

**theorem** `ChatgptAudit.Flow019.null_correction_fixes_null` (proof elided · prova elidida)

```lean
theorem null_correction_fixes_null (g : Tensor4) (u n : Coordinate4)
    (hu : tensorQuad g u=0) : nullCorrection g u n=u := …
```

**theorem** `ChatgptAudit.Flow019.tensor_pair_smooth` (proof elided · prova elidida)

```lean
theorem tensor_pair_smooth (U : Set Coordinate4) (g : TensorField4) (V W : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V) (hW : SmoothVectorOn U W) :
    ContDiffOn ℝ ∞ (fun x => tensorPair (g x) (V x) (W x)) U := …
```

**theorem** `ChatgptAudit.Flow019.null_correction_smooth` (proof elided · prova elidida)

```lean
theorem null_correction_smooth (U : Set Coordinate4) (g : TensorField4) (V W : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V) (hW : SmoothVectorOn U W)
    (hd : ∀ x∈U, tensorPair (g x) (V x) (W x)≠0) :
    SmoothVectorOn U (fun x => nullCorrection (g x) (V x) (W x)) := …
```

**theorem** `ChatgptAudit.Flow019.scalar_derivative_zero_from_partials` (proof elided · prova elidida)

```lean
theorem scalar_derivative_zero_from_partials (f : Coordinate4 → ℝ) (p : Coordinate4)
    (hf : DifferentiableAt ℝ f p) (hp : ∀ i, coordinatePartial f p i=0) :
    HasFDerivAt f (0 : Coordinate4 →L[ℝ] ℝ) p := …
```

**theorem** `ChatgptAudit.Flow019.zero_jet_quotient` (proof elided · prova elidida)

```lean
theorem zero_jet_quotient (f d : Coordinate4 → ℝ) (p : Coordinate4)
    (hf : HasFDerivAt f (0 : Coordinate4 →L[ℝ] ℝ) p) (hf0 : f p=0) (hd : DifferentiableAt ℝ d p) (hd0 : d p≠0) :
    HasFDerivAt (fun x => f x/d x) (0 : Coordinate4 →L[ℝ] ℝ) p := …
```

**theorem** `ChatgptAudit.Flow019.null_correction_preserves_derivative` (proof elided · prova elidida)

```lean
theorem null_correction_preserves_derivative (g : TensorField4) (V W : VectorField4)
    (p : Coordinate4) (L : Coordinate4 →L[ℝ] Coordinate4) (hV : HasFDerivAt V L p)
    (hW : DifferentiableAt ℝ W p)
    (hq : HasFDerivAt (fun x => tensorQuad (g x) (V x)) (0 : Coordinate4 →L[ℝ] ℝ) p)
    (hq0 : tensorQuad (g p) (V p)=0)
    (hb : DifferentiableAt ℝ (fun x => 2*tensorPair (g x) (V x) (W x)) p)
    (hb0 : 2*tensorPair (g p) (V p) (W p)≠0) :
    HasFDerivAt (fun x => nullCorrection (g x) (V x) (W x)) L p := …
```

