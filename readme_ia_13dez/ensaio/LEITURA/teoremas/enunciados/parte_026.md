<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 26 of 138 · parte 26 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_025.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_027.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.GeometricEinsteinReconstruction` · v320 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeometricEinsteinReconstruction.lean)

**theorem** `ChatgptAudit.inverse_metric_derivative` (proof elided · prova elidida)

```lean
theorem inverse_metric_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv)
    (hm : MetricCompatibleOn U g Gamma)
    (hl : ∀ x∈U, gInv x*g x=1) (hr : ∀ x∈U, g x*gInv x=1)
    (x : Coordinate4) (hx : x∈U) (k : Fin 4) :
    tensorFieldJet gInv x k= -Gamma x k*gInv x-gInv x*(Gamma x k)ᵀ := …
```

**theorem** `ChatgptAudit.coordinatePartial_trace` (proof elided · prova elidida)

```lean
theorem coordinatePartial_trace (A : TensorField4) (x : Coordinate4)
    (hA : ∀ i j, DifferentiableAt ℝ (fun y => A y i j) x) (k : Fin 4) :
    coordinatePartial (fun y => Matrix.trace (A y)) x k=Matrix.trace (tensorFieldJet A x k) := …
```

**theorem** `ChatgptAudit.matrix_contraction_eq_trace` (proof elided · prova elidida)

```lean
theorem matrix_contraction_eq_trace (A B : Matrix (Fin 4) (Fin 4) ℝ) (hA : Aᵀ=A) :
    (∑ i, ∑ j, A i j*B i j)=Matrix.trace (A*B) := …
```

**theorem** `ChatgptAudit.scalar_curvature_smooth` (proof elided · prova elidida)

```lean
theorem scalar_curvature_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (gInv : TensorField4) (Gamma : ConnectionField4)
    (hgi : SmoothMatrixOn U gInv) (hG : SmoothConnectionOn U Gamma) :
    ContDiffOn ℝ ∞ (coordinateScalarCurvature gInv Gamma) U := …
```

**theorem** `ChatgptAudit.scalar_curvature_derivative` (proof elided · prova elidida)

```lean
theorem scalar_curvature_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (hs : ∀ x∈U, (g x)ᵀ=g x)
    (hl : ∀ x∈U, gInv x*g x=1) (hr : ∀ x∈U, g x*gInv x=1)
    (x : Coordinate4) (hx : x∈U) (k : Fin 4) :
    coordinatePartial (coordinateScalarCurvature gInv Gamma) x k =
      Matrix.trace (gInv x*covariantTensorJet (coordinateRicci Gamma x)
        (tensorFieldJet (coordinateRicci Gamma) x) (Gamma x) k) := …
```

**theorem** `ChatgptAudit.geometric_contracted_bianchi` (proof elided · prova elidida)

```lean
theorem geometric_contracted_bianchi (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (hs : ∀ x∈U, (g x)ᵀ=g x)
    (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (hl : ∀ x∈U, gInv x*g x=1) (hr : ∀ x∈U, g x*gInv x=1)
    (x : Coordinate4) (hx : x∈U) (j : Fin 4) :
    2*tensorFieldDivergence gInv Gamma (coordinateRicci Gamma) x j=
      coordinatePartial (coordinateScalarCurvature gInv Gamma) x j := …
```

**theorem** `ChatgptAudit.geometric_einstein_smooth` (proof elided · prova elidida)

```lean
theorem geometric_einstein_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv) (hG : SmoothConnectionOn U Gamma) :
    SmoothMatrixOn U (geometricEinsteinTensor g gInv Gamma) := …
```

**theorem** `ChatgptAudit.geometric_einstein_conserved` (proof elided · prova elidida)

```lean
theorem geometric_einstein_conserved (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (hs : ∀ x∈U, (g x)ᵀ=g x)
    (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (hl : ∀ x∈U, gInv x*g x=1) (hr : ∀ x∈U, g x*gInv x=1)
    (x : Coordinate4) (hx : x∈U) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (geometricEinsteinTensor g gInv Gamma) x j=0 := …
```

**def** `ChatgptAudit.frameLeviCivita`

```lean
def frameLeviCivita (E D : TensorField4) : ConnectionField4 :=
  leviCivitaField (frameMetricField E) (inverseFrameMetricField D)
```

**def** `ChatgptAudit.frameEinsteinTensor`

```lean
def frameEinsteinTensor (E D : TensorField4) : TensorField4 :=
  geometricEinsteinTensor (frameMetricField E) (inverseFrameMetricField D) (frameLeviCivita E D)
```

**theorem** `ChatgptAudit.frame_metric_smooth` (proof elided · prova elidida)

```lean
theorem frame_metric_smooth (U : Set Coordinate4) (E : TensorField4) (hE : SmoothMatrixOn U E) :
    SmoothMatrixOn U (frameMetricField E) := …
```

**theorem** `ChatgptAudit.inverse_frame_metric_smooth` (proof elided · prova elidida)

```lean
theorem inverse_frame_metric_smooth (U : Set Coordinate4) (D : TensorField4) (hD : SmoothMatrixOn U D) :
    SmoothMatrixOn U (inverseFrameMetricField D) := …
```

**theorem** `ChatgptAudit.levi_civita_field_smooth` (proof elided · prova elidida)

```lean
theorem levi_civita_field_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv) :
    SmoothConnectionOn U (leviCivitaField g gInv) := …
```

**theorem** `ChatgptAudit.tensorQuad_sub_smul` (proof elided · prova elidida)

```lean
theorem tensorQuad_sub_smul (A B : Tensor4) (c : ℝ) (v : SpacetimeVector) :
    tensorQuad (A-c • B) v=tensorQuad A v-c*tensorQuad B v := …
```

**theorem** `ChatgptAudit.geometric_einstein_equation_from_ricci_null_balance` (proof elided · prova elidida)

```lean
theorem geometric_einstein_equation_from_ricci_null_balance
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (E D T : TensorField4) (coupling : ℝ)
    (hED : ∀ x∈U, E x*D x=1) (hDE : ∀ x∈U, D x*E x=1)
    (hE : SmoothMatrixOn U E) (hD : SmoothMatrixOn U D)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ=T x)
    (hn : ∀ x∈U, ∀ v, tensorQuad (frameMetricField E x) v=0 →
      tensorQuad (coordinateRicci (frameLeviCivita E D) x-coupling • T x) v=0)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField D)
      (frameLeviCivita E D) T x j=0) :
    ∃ cosmological : ℝ, ∀ x∈U,
      frameEinsteinTensor E D x+cosmological • frameMetricField E x=coupling • T x := …
```

### `TGLExt.GeometricScreenControls` · v320 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeometricScreenControls.lean)

**def** `ChatgptAudit.flatNullFrame`

```lean
def flatNullFrame : Tensor4 := !![1,-1/2,0,0;1,1/2,0,0;0,0,1,0;0,0,0,1]
```

**def** `ChatgptAudit.flatNullInverse`

```lean
def flatNullInverse : Tensor4 := !![1/2,1/2,0,0;-1,1,0,0;0,0,1,0;0,0,0,1]
```

**def** `ChatgptAudit.flatScreenVectors`

```lean
def flatScreenVectors : ScreenVectors := screenColumns flatNullFrame
```

**def** `ChatgptAudit.stretchedScreen`

```lean
def stretchedScreen (t : ℝ) : ScreenVectors := (1+t) • flatScreenVectors
```

**theorem** `ChatgptAudit.flat_null_inverse` (proof elided · prova elidida)

```lean
theorem flat_null_inverse : flatNullFrame*flatNullInverse=1 := …
```

**theorem** `ChatgptAudit.flat_null_gram` (proof elided · prova elidida)

```lean
theorem flat_null_gram : flatNullFrameᵀ*eta4*flatNullFrame=nullScreenGram (-1) := …
```

**theorem** `ChatgptAudit.flat_screen_metric` (proof elided · prova elidida)

```lean
theorem flat_screen_metric : screenGram eta4 flatScreenVectors= -1 := …
```

**theorem** `ChatgptAudit.flat_screen_area` (proof elided · prova elidida)

```lean
theorem flat_screen_area : screenArea (screenGram eta4 flatScreenVectors)=1 := …
```

**theorem** `ChatgptAudit.flat_induced_area` (proof elided · prova elidida)

```lean
theorem flat_induced_area (curve : ℝ → Coordinate4) (t : ℝ) :
    inducedArea (fun _ => eta4) curve (fun _ => flatScreenVectors) t=1 := …
```

**def** `ChatgptAudit.flatScreenWitness`

```lean
def flatScreenWitness : NullScreenAt eta4 0 horizonControlDirection flatScreenVectors where
  frame := flatNullFrame
  inverse := flatNullInverse
  metric := -1
  right_inverse := flat_null_inverse
  gram := flat_null_gram
  first_column := by
    intro a
    fin_cases a <;> rfl
  columns := rfl
  first_screen_negative := by norm_num
  determinant_positive := by norm_num [Matrix.det_neg]
  preserves_null_pairing := by simp
```

**def** `ChatgptAudit.flatGeometricScreen`

```lean
def flatGeometricScreen :
    GeometricScreenAlong (fun _ => eta4) (fun _ _ => 0)
      (fun _ => horizonControlDirection) (fun t => t • horizonControlDirection) where
  vectors := fun _ => flatScreenVectors
  continuous_zero := fun _ _ => continuousAt_const
  curve_tangent := by
    filter_upwards [] with t
    simpa using (hasDerivAt_id t).smul_const horizonControlDirection
  frames := by
    filter_upwards [] with t
    rw [flat_constant_gradient]
    exact ⟨flatScreenWitness⟩
  transport := by
    filter_upwards [] with t
    rw [flat_constant_gradient]
    intro a i
    simpa [connectionAlong] using hasDerivAt_const t (flatScreenVectors a i)
```

**def** `ChatgptAudit.flatGeometricHorizon`

```lean
def flatGeometricHorizon (eta : ℝ) :
    GeometricHorizonPencil Set.univ (fun _ => eta4) (fun _ _ => 0) (fun _ => 0)
      eta 0 horizonControlDirection where …
```

**theorem** `ChatgptAudit.flat_geometric_nonzero_inhabitant` (proof elided · prova elidida)

```lean
theorem flat_geometric_nonzero_inhabitant (eta : ℝ) :
    horizonControlDirection≠0 ∧
    Nonempty (GeometricHorizonPencil Set.univ (fun _ => eta4) (fun _ _ => 0)
      (fun _ => 0) eta 0 horizonControlDirection) := …
```

**theorem** `ChatgptAudit.screen_area_signature_flip` (proof elided · prova elidida)

```lean
theorem screen_area_signature_flip (h : ScreenMatrix) : screenArea (-h)=screenArea h := …
```

**theorem** `ChatgptAudit.screen_gram_rescale` (proof elided · prova elidida)

```lean
theorem screen_gram_rescale (g : Tensor4) (S : ScreenVectors) (r : ℝ) :
    screenGram g (r • S)=r^2 • screenGram g S := …
```

**theorem** `ChatgptAudit.stretched_screen_area` (proof elided · prova elidida)

```lean
theorem stretched_screen_area (t : ℝ) :
    screenArea (screenGram eta4 (stretchedScreen t))=(1+t)^2 := …
```

**theorem** `ChatgptAudit.stretched_screen_area_rate` (proof elided · prova elidida)

```lean
theorem stretched_screen_area_rate :
    HasDerivAt (fun t => screenArea (screenGram eta4 (stretchedScreen t))) 2 0 := …
```

**theorem** `ChatgptAudit.stretched_cut_refuses_fixed_entropy` (proof elided · prova elidida)

```lean
theorem stretched_cut_refuses_fixed_entropy (P : SiteProfile) (N : ℕ)
    (eta : ℝ) (heta : eta≠0) :
    ¬ (reducedDiagonalEntropy (towerCutDensity P N)=eta ∧
      ∀ᶠ t in 𝓝[<] (0:ℝ), reducedDiagonalEntropy (towerCutDensity P N)=
        eta*screenArea (screenGram eta4 (stretchedScreen t))) := …
```

### `TGLExt.GeometricScreenTransport` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeometricScreenTransport.lean)

**def** `ChatgptAudit.connectionAlong`

```lean
def connectionAlong (Gamma : ConnectionField4) (x v : Coordinate4) : Tensor4 :=
  ∑ i, v i • Gamma x i
```

**theorem** `ChatgptAudit.connection_metric_sum` (proof elided · prova elidida)

```lean
theorem connection_metric_sum (Gamma : ConnectionField4) (x v : Coordinate4) (g : Tensor4) :
    (∑ i, v i • ((Gamma x i)ᵀ*g+g*Gamma x i))=
      (connectionAlong Gamma x v)ᵀ*g+g*connectionAlong Gamma x v := …
```

**theorem** `ChatgptAudit.metric_along_curve_derivative` (proof elided · prova elidida)

```lean
theorem metric_along_curve_derivative (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (hm : MetricCompatibleOn U g Gamma)
    (x v : Coordinate4) (hx : x∈U)
    (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x)
    (curve : ℝ → Coordinate4) (t : ℝ) (hc : HasDerivAt curve v t) (hec : curve t=x) :
    HasMatrixDerivAt (fun s => g (curve s))
      ((connectionAlong Gamma x v)ᵀ*g x+g x*connectionAlong Gamma x v) t := …
```

**theorem** `ChatgptAudit.lie_screen_gram_derivative` (proof elided · prova elidida)

```lean
theorem lie_screen_gram_derivative (g : ℝ → Tensor4) (S : ℝ → ScreenVectors)
    (L B : Tensor4) (t : ℝ)
    (hg : HasMatrixDerivAt g (Lᵀ*g t+g t*L) t)
    (hS : HasMatrixDerivAt S ((B-L)*S t) t) :
    HasMatrixDerivAt (fun s => screenGram (g s) (S s))
      ((S t)ᵀ*(Bᵀ*g t+g t*B)*S t) t := …
```

**theorem** `ChatgptAudit.geometric_screen_area_derivative` (proof elided · prova elidida)

```lean
theorem geometric_screen_area_derivative (g : ℝ → Tensor4) (S : ℝ → ScreenVectors)
    (D B F L : Tensor4) (h : ScreenMatrix) (t : ℝ)
    (hFD : F*D=1) (hgram : Fᵀ*g t*F=nullScreenGram h)
    (hcols : S t=screenColumns F) (hp : 0<h.det)
    (hk : ∀ a, (B*F) a 0=0) (hn : (Fᵀ*g t*B*F) 0 1=0)
    (hg : HasMatrixDerivAt g (Lᵀ*g t+g t*L) t)
    (hS : HasMatrixDerivAt S ((B-L)*S t) t) :
    HasDerivAt (fun s => screenArea (screenGram (g s) (S s)))
      (Matrix.trace B*screenArea (screenGram (g t) (S t))) t := …
```

**theorem** `ChatgptAudit.coordinate_screen_area_derivative` (proof elided · prova elidida)

```lean
theorem coordinate_screen_area_derivative (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U)
    (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x)
    (curve : ℝ → Coordinate4) (t : ℝ) (hc : HasDerivAt curve (V x) t) (hec : curve t=x)
    (S : ℝ → ScreenVectors) (D F : Tensor4) (h : ScreenMatrix)
    (hFD : F*D=1) (hgram : Fᵀ*g x*F=nullScreenGram h)
    (hcols : S t=screenColumns F) (hp : 0<h.det)
    (hk : ∀ a, (covariantVectorGradient Gamma V x*F) a 0=0)
    (hn : (Fᵀ*g x*covariantVectorGradient Gamma V x*F) 0 1=0)
    (hS : HasMatrixDerivAt S
      ((covariantVectorGradient Gamma V x-connectionAlong Gamma x (V x))*S t) t) :
    HasDerivAt (fun s => screenArea (screenGram (g (curve s)) (S s)))
      (vectorExpansion Gamma V x*screenArea (screenGram (g x) (S t))) t := …
```

### `TGLExt.GibbsAffinity` · v320 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GibbsAffinity.lean)

**def** `ChatgptAudit.Thermal025.diagonalAffinity`

```lean
def diagonalAffinity (p q : ι → ℝ) : ℝ := ∑ i, Real.sqrt (p i)*Real.sqrt (q i)
```

**def** `ChatgptAudit.Thermal025.gibbsAffinity`

```lean
def gibbsAffinity (p : ι → ℝ) (s : ℝ) : ℝ := diagonalAffinity p (gibbsWeights p s)
```

**theorem** `ChatgptAudit.Thermal025.diagonal_affinity_self` (proof elided · prova elidida)

```lean
theorem diagonal_affinity_self (p : ι → ℝ) (hp : ∀ i, 0≤p i) (hs : ∑ i, p i=1) :
    diagonalAffinity p p=1 := …
```

**theorem** `ChatgptAudit.Thermal025.hellinger_sum_identity` (proof elided · prova elidida)

```lean
theorem hellinger_sum_identity (p q : ι → ℝ) (hp : ∀ i, 0≤p i) (hq : ∀ i, 0≤q i)
    (hs : ∑ i, p i=1) (ht : ∑ i, q i=1) :
    (∑ i, (Real.sqrt (p i)-Real.sqrt (q i))^2)=2-2*diagonalAffinity p q := …
```

**theorem** `ChatgptAudit.Thermal025.diagonal_affinity_le_one` (proof elided · prova elidida)

```lean
theorem diagonal_affinity_le_one (p q : ι → ℝ) (hp : ∀ i, 0≤p i) (hq : ∀ i, 0≤q i)
    (hs : ∑ i, p i=1) (ht : ∑ i, q i=1) : diagonalAffinity p q≤1 := …
```

**theorem** `ChatgptAudit.Thermal025.diagonal_affinity_eq_one_iff` (proof elided · prova elidida)

```lean
theorem diagonal_affinity_eq_one_iff (p q : ι → ℝ) (hp : ∀ i, 0≤p i) (hq : ∀ i, 0≤q i)
    (hs : ∑ i, p i=1) (ht : ∑ i, q i=1) : diagonalAffinity p q=1 ↔ p=q := …
```

**theorem** `ChatgptAudit.Thermal025.diagonal_affinity_product` (proof elided · prova elidida)

```lean
theorem diagonal_affinity_product (p r : ι → ℝ) (q z : κ → ℝ)
    (hp : ∀ i, 0≤p i) (hr : ∀ i, 0≤r i) :
    diagonalAffinity (productWeights p q) (productWeights r z)=diagonalAffinity p r*diagonalAffinity q z := …
```

**theorem** `ChatgptAudit.Thermal025.weighted_sqrt_ratio` (proof elided · prova elidida)

```lean
theorem weighted_sqrt_ratio (p r : ℝ) (hp : 0<p) (hr : 0≤r) :
    p*Real.sqrt (r/p)=Real.sqrt p*Real.sqrt r := …
```

**theorem** `ChatgptAudit.Thermal025.diagonal_affinity_positive` (proof elided · prova elidida)

```lean
theorem diagonal_affinity_positive (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∀ i, 0<q i) :
    0<diagonalAffinity p q := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_fixed_iff_tracial` (proof elided · prova elidida)

```lean
theorem gibbs_fixed_iff_tracial (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1)
    (s : ℝ) (hS : s≠0) : gibbsWeights p s=p ↔ ∀ i j, p i=p j := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_affinity_positive` (proof elided · prova elidida)

```lean
theorem gibbs_affinity_positive (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) :
    0<gibbsAffinity p s := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_affinity_lt_one` (proof elided · prova elidida)

```lean
theorem gibbs_affinity_lt_one (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1)
    (s : ℝ) (hS : s≠0) (hn : ∃ i j, p i≠p j) : gibbsAffinity p s<1 := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_filter_affinity` (proof elided · prova elidida)

```lean
theorem gibbs_filter_affinity (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) :
    (∑ i, p i*Real.sqrt (gibbsWeights p s i/p i))=gibbsAffinity p s := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_affinity_product` (proof elided · prova elidida)

```lean
theorem gibbs_affinity_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (s : ℝ) :
    gibbsAffinity (productWeights p q) s=gibbsAffinity p s*gibbsAffinity q s := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_amplitude_product` (proof elided · prova elidida)

```lean
theorem gibbs_amplitude_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (s : ℝ) (i : ι) (j : κ) :
    Real.sqrt (gibbsWeights (productWeights p q) s (i,j)/productWeights p q (i,j))=
      Real.sqrt (gibbsWeights p s i/p i)*Real.sqrt (gibbsWeights q s j/q j) := …
```

### `TGLExt.GibbsGravityControls` · v320 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GibbsGravityControls.lean)

**theorem** `ChatgptAudit.Thermal024.gibbs_weights_tracial` (proof elided · prova elidida)

```lean
theorem gibbs_weights_tracial (p : ι → ℝ) (hs : ∑ i, p i=1)
    (ht : ∀ i j, p i=p j) (s : ℝ) (i : ι) : gibbsWeights p s i=p i := …
```

**theorem** `ChatgptAudit.Thermal024.binary_gibbs_variance_positive` (proof elided · prova elidida)

```lean
theorem binary_gibbs_variance_positive (q : ℝ) (h0 : 0<q) (h1 : q<1) (hne : q≠1/2) :
    0 < modularVariance (siteW q) := …
```

**theorem** `ChatgptAudit.Thermal024.tower_first_site_variance_positive` (proof elided · prova elidida)

```lean
theorem tower_first_site_variance_positive (P : SiteProfile) (hne : P.w 0≠1/2) :
    0 < modularVariance (towerW P 0) := …
```

**def** `ChatgptAudit.Thermal024.towerGibbsReadWeights`

```lean
def towerGibbsReadWeights (P : SiteProfile) (N : ℕ) (s : ℝ) (i : chainIdx N) : ℝ :=
  (towerGibbsState P N s (towerPi P (Matrix.diagonal (Pi.single i (1:ℂ))))).re
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_read_weights` (proof elided · prova elidida)

```lean
theorem tower_gibbs_read_weights (P : SiteProfile) (N : ℕ) (s : ℝ) :
    towerGibbsReadWeights P N s=gibbsWeights (towerW P N) s := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_entropy_quadratic` (proof elided · prova elidida)

```lean
theorem tower_gibbs_entropy_quadratic (P : SiteProfile) (N : ℕ) (frequency : ℝ) :
    Tendsto (fun t => (finiteEntropy (towerGibbsReadWeights P N ((frequency*t)^2))-
      finiteEntropy (towerGibbsReadWeights P N 0))/t^2) (𝓝[<] 0)
      (𝓝 (-frequency^2*modularVariance (towerW P N))) := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_modular_quadratic` (proof elided · prova elidida)

```lean
theorem tower_gibbs_modular_quadratic (P : SiteProfile) (N : ℕ) (frequency : ℝ) :
    Tendsto (fun t =>
      ((towerGibbsState P N ((frequency*t)^2) (towerPi P (diagonalModularGenerator (towerW P N)))).re-
       (towerGibbsState P N 0 (towerPi P (diagonalModularGenerator (towerW P N)))).re)/t^2)
      (𝓝[<] 0) (𝓝 (-frequency^2*modularVariance (towerW P N))) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_weights_not_modular_orbit` (proof elided · prova elidida)

```lean
theorem gibbs_weights_not_modular_orbit (P : SiteProfile) (N : ℕ) (frequency : ℝ)
    (hf : frequency≠0) (hv : 0 < modularVariance (towerW P N)) :
    ¬∀ t, quadraticGibbsWeights (towerW P N) frequency t=modularLocalWeights P N t := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_not_modular_orbit` (proof elided · prova elidida)

```lean
theorem tower_gibbs_not_modular_orbit (P : SiteProfile) (N : ℕ) (frequency : ℝ)
    (hf : frequency≠0) (hv : 0 < modularVariance (towerW P N)) :
    ¬∀ t (a : Matrix (chainIdx N) (chainIdx N) ℂ),
      towerGibbsState P N ((frequency*t)^2) (towerPi P a)=modularLocalState P N t a := …
```

**def** `ChatgptAudit.Thermal024.gibbsFlatMatter`

```lean
def gibbsFlatMatter (p : ι → ℝ) : TensorField4 :=
  frameCovectorStress flatSolder flatSolder constantTimeCovector (gibbsCoupling p)
```

**theorem** `ChatgptAudit.Thermal024.gibbs_flat_matter_smooth` (proof elided · prova elidida)

```lean
theorem gibbs_flat_matter_smooth (p : ι → ℝ) : SmoothMatrixOn univ (gibbsFlatMatter p) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_flat_matter_conserved` (proof elided · prova elidida)

```lean
theorem gibbs_flat_matter_conserved (p : ι → ℝ) : ∀ x∈(univ : Set Coordinate4), ∀ j,
    tensorFieldDivergence (inverseFrameMetricField flatSolder) (frameLeviCivita flatSolder flatSolder)
      (gibbsFlatMatter p) x j=0 := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_flat_null_value` (proof elided · prova elidida)

```lean
theorem gibbs_flat_null_value (p : ι → ℝ) :
    tensorQuad (gibbsFlatMatter p 0) horizonControlDirection=gibbsCoupling p := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_flat_heat_matching` (proof elided · prova elidida)

```lean
theorem gibbs_flat_heat_matching (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) :
    Tendsto (fun t => microscopicHeatError
      (quadraticGibbsCurve p hp hs (covectorRead (constantTimeCovector 0) horizonControlDirection))
      1 (constructedHeat flatConstructedScreen (gibbsFlatMatter p) 1 isOpen_univ
        (frame_metric_smooth univ flatSolder flat_solder_smooth)
        (fun i j => (gibbs_flat_matter_smooth p i j).differentiableOn (by simp))) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_flat_area_not_matching` (proof elided · prova elidida)

```lean
theorem gibbs_flat_area_not_matching (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1)
    (hv : 0 < modularVariance p) (eta : ℝ) :
    ¬Tendsto (fun t => microscopicAreaError
      (quadraticGibbsCurve p hp hs (covectorRead (constantTimeCovector 0) horizonControlDirection))
      eta (inducedArea (frameMetricField flatSolder) flatConstructedScreen.curve
        flatConstructedScreen.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

### `TGLExt.GibbsMatterBridge` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GibbsMatterBridge.lean)

**def** `ChatgptAudit.Thermal024.gibbsCoupling`

```lean
def gibbsCoupling (p : ι → ℝ) : ℝ := modularVariance p/Real.pi
```

**def** `ChatgptAudit.Thermal024.gibbsResponse`

```lean
def gibbsResponse (p : ι → ℝ) (frequency : ℝ) : ℝ := -frequency^2*modularVariance p
```

**theorem** `ChatgptAudit.Thermal024.gibbs_coupling_nonnegative` (proof elided · prova elidida)

```lean
theorem gibbs_coupling_nonnegative (p : ι → ℝ) (hp : ∀ i, 0<p i) : 0 ≤ gibbsCoupling p := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_response_null_stress` (proof elided · prova elidida)

```lean
theorem gibbs_response_null_stress (p : ι → ℝ) (g gInv : Tensor4) (w d : Coordinate4)
    (hn : tensorQuad g d=0) :
    gibbsResponse p (covectorRead w d)= -Real.pi*tensorQuad (covectorStress g gInv w (gibbsCoupling p)) d := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_heat_error_limit` (proof elided · prova elidida)

```lean
theorem gibbs_heat_error_limit (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1)
    (frequency rate : ℝ) (heat : ℝ → ℝ) (coefficient : ℝ)
    (hq : Tendsto (fun t => heat t/t^2) (𝓝[<] 0) (𝓝 coefficient)) :
    Tendsto (fun t => microscopicHeatError (quadraticGibbsCurve p hp hs frequency) rate heat t/t^2)
      (𝓝[<] 0) (𝓝 (coefficient-rate/(2*Real.pi)*gibbsResponse p frequency)) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_heat_matching` (proof elided · prova elidida)

```lean
theorem gibbs_heat_matching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x d) (gInv : TensorField4) (w : CovectorField4)
    (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) (rate : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => covectorStressField g gInv w (gibbsCoupling p) y i j) U)
    (hn : tensorQuad (g x) d=0) :
    Tendsto (fun t => microscopicHeatError (quadraticGibbsCurve p hp hs (covectorRead (w x) d)) rate
      (constructedHeat P (covectorStressField g gInv w (gibbsCoupling p)) rate hU hg hT) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_area_error_limit` (proof elided · prova elidida)

```lean
theorem gibbs_area_error_limit
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x d) (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1)
    (frequency eta : ℝ) (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j=Gamma x j k i) :
    Tendsto (fun t => microscopicAreaError (quadraticGibbsCurve p hp hs frequency) eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0)
      (𝓝 (gibbsResponse p frequency+eta*tensorQuad (coordinateRicci Gamma x) d/2)) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_area_matching_iff_ricci` (proof elided · prova elidida)

```lean
theorem gibbs_area_matching_iff_ricci
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x d) (gInv : TensorField4) (w : CovectorField4)
    (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) (eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j=Gamma x j k i) (hn : tensorQuad (g x) d=0) :
    Tendsto (fun t => microscopicAreaError (quadraticGibbsCurve p hp hs (covectorRead (w x) d)) eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) ↔
      eta*tensorQuad (coordinateRicci Gamma x) d=
        2*Real.pi*tensorQuad (covectorStressField g gInv w (gibbsCoupling p) x) d := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_matching_produces_clausius` (proof elided · prova elidida)

```lean
theorem gibbs_matching_produces_clausius
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x d) (gInv : TensorField4) (w : CovectorField4)
    (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) (rate eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => covectorStressField g gInv w (gibbsCoupling p) y i j) U)
    (hn : tensorQuad (g x) d=0)
    (harea : Tendsto (fun t => microscopicAreaError (quadraticGibbsCurve p hp hs (covectorRead (w x) d)) eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta (inducedArea g P.curve P.screen.vectors)
      (constructedHeat P (covectorStressField g gInv w (gibbsCoupling p)) rate hU hg hT) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal024.einstein_from_gibbs_area_matching` (proof elided · prova elidida)

```lean
theorem einstein_from_gibbs_area_matching
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (A B : TensorField4) (w : CovectorField4) (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1)
    (rate eta : ℝ) (hrate : rate≠0) (heta : eta≠0)
    (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) (hw : SmoothVectorOn U w)
    (hclosed : ClosedCovectorOn U w)
    (hwave : CovectorWaveOn U (inverseFrameMetricField B) (frameLeviCivita A B) w)
    (harea : ∀ x (hx : x∈U) d (hd : d≠0) (hn : tensorQuad (frameMetricField A x) d=0),
      let P := localEquilibriumScreen U hU A B hAB hBA hA hB x d hx hd hn
      Tendsto (fun t => microscopicAreaError (quadraticGibbsCurve p hp hs (covectorRead (w x) d)) eta
        (inducedArea (frameMetricField A) P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x∈U, frameEinsteinTensor A B x+cosmological • frameMetricField A x=
      (2*Real.pi/eta) • frameCovectorStress A B w (gibbsCoupling p) x := …
```

### `TGLExt.GibbsProductLaw` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GibbsProductLaw.lean)

**theorem** `ChatgptAudit.Thermal025.modular_score_product` (proof elided · prova elidida)

```lean
theorem modular_score_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (i : ι) (j : κ) :
    modularScore (productWeights p q) (i,j)=modularScore p i+modularScore q j := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_atom_product` (proof elided · prova elidida)

```lean
theorem gibbs_atom_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (s : ℝ) (i : ι) (j : κ) :
    gibbsAtom (productWeights p q) s (i,j)=gibbsAtom p s i*gibbsAtom q s j := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_partition_product` (proof elided · prova elidida)

```lean
theorem gibbs_partition_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (s : ℝ) :
    gibbsPartition (productWeights p q) s=gibbsPartition p s*gibbsPartition q s := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_weights_product` (proof elided · prova elidida)

```lean
theorem gibbs_weights_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (s : ℝ) :
    gibbsWeights (productWeights p q) s=productWeights (gibbsWeights p s) (gibbsWeights q s) := …
```

**theorem** `ChatgptAudit.Thermal025.product_expectation_add` (proof elided · prova elidida)

```lean
theorem product_expectation_add (p : ι → ℝ) (q : κ → ℝ) (f : ι → ℝ) (g : κ → ℝ)
    (hp : ∑ i, p i=1) (hq : ∑ j, q j=1) :
    (∑ x, productWeights p q x*(f x.1+g x.2))=(∑ i, p i*f i)+(∑ j, q j*g j) := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_product_entropy` (proof elided · prova elidida)

```lean
theorem gibbs_product_entropy (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (s : ℝ) :
    finiteEntropy (gibbsWeights (productWeights p q) s)=
      finiteEntropy (gibbsWeights p s)+finiteEntropy (gibbsWeights q s) := …
```

**theorem** `ChatgptAudit.Thermal025.gibbs_mean_product` (proof elided · prova elidida)

```lean
theorem gibbs_mean_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (s : ℝ) :
    gibbsMean (productWeights p q) s=gibbsMean p s+gibbsMean q s := …
```

### `TGLExt.GibbsProductVariance` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GibbsProductVariance.lean)

**theorem** `ChatgptAudit.Thermal025.modular_mean_product` (proof elided · prova elidida)

```lean
theorem modular_mean_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (hs : ∑ i, p i=1) (ht : ∑ j, q j=1) :
    modularMean (productWeights p q)=modularMean p+modularMean q := …
```

**theorem** `ChatgptAudit.Thermal025.product_second_moment` (proof elided · prova elidida)

```lean
theorem product_second_moment (p : ι → ℝ) (q : κ → ℝ) (f : ι → ℝ) (g : κ → ℝ)
    (hp : ∑ i, p i=1) (hq : ∑ j, q j=1) :
    (∑ x, productWeights p q x*(f x.1+g x.2)^2)=
      (∑ i, p i*(f i)^2)+(∑ j, q j*(g j)^2)+2*(∑ i, p i*f i)*(∑ j, q j*g j) := …
```

**theorem** `ChatgptAudit.Thermal025.modular_variance_product` (proof elided · prova elidida)

```lean
theorem modular_variance_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j) (hs : ∑ i, p i=1) (ht : ∑ j, q j=1) :
    modularVariance (productWeights p q)=modularVariance p+modularVariance q := …
```

**theorem** `ChatgptAudit.Thermal025.tower_variance_zero` (proof elided · prova elidida)

```lean
theorem tower_variance_zero (P : SiteProfile) :
    modularVariance (towerW P 0)=modularVariance (siteW (P.w 0)) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_variance_succ` (proof elided · prova elidida)

```lean
theorem tower_variance_succ (P : SiteProfile) (N : ℕ) :
    modularVariance (towerW P (N+1))=
      modularVariance (towerW P N)+modularVariance (siteW (P.w (N+1))) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_variance_sum` (proof elided · prova elidida)

```lean
theorem tower_variance_sum (P : SiteProfile) (N : ℕ) :
    modularVariance (towerW P N)=∑ n∈Finset.range (N+1), modularVariance (siteW (P.w n)) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_variance_uniform` (proof elided · prova elidida)

```lean
theorem tower_variance_uniform (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (N : ℕ) :
    modularVariance (towerW P N)=((N:ℝ)+1)*modularVariance (siteW q) := …
```

### `TGLExt.GibbsTilt` · v320 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GibbsTilt.lean)

**def** `ChatgptAudit.Thermal024.modularScore`

```lean
def modularScore (p : ι → ℝ) (i : ι) : ℝ := -Real.log (p i)
```

**def** `ChatgptAudit.Thermal024.gibbsAtom`

```lean
def gibbsAtom (p : ι → ℝ) (s : ℝ) (i : ι) : ℝ := p i*Real.exp (-s*modularScore p i)
```

**def** `ChatgptAudit.Thermal024.gibbsPartition`

```lean
def gibbsPartition (p : ι → ℝ) (s : ℝ) : ℝ := ∑ i, gibbsAtom p s i
```

**def** `ChatgptAudit.Thermal024.gibbsWeights`

```lean
def gibbsWeights (p : ι → ℝ) (s : ℝ) (i : ι) : ℝ := gibbsAtom p s i/gibbsPartition p s
```

**def** `ChatgptAudit.Thermal024.gibbsMean`

```lean
def gibbsMean (p : ι → ℝ) (s : ℝ) : ℝ := ∑ i, gibbsWeights p s i*modularScore p i
```

**def** `ChatgptAudit.Thermal024.gibbsTangent`

```lean
def gibbsTangent (p : ι → ℝ) (s : ℝ) (i : ι) : ℝ :=
  gibbsWeights p s i*(gibbsMean p s-modularScore p i)
```

**theorem** `ChatgptAudit.Thermal024.gibbs_atom_positive` (proof elided · prova elidida)

```lean
theorem gibbs_atom_positive (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) (i : ι) :
    0<gibbsAtom p s i := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_partition_positive` (proof elided · prova elidida)

```lean
theorem gibbs_partition_positive (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) :
    0<gibbsPartition p s := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_weights_positive` (proof elided · prova elidida)

```lean
theorem gibbs_weights_positive (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) (i : ι) :
    0<gibbsWeights p s i := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_weights_normalized` (proof elided · prova elidida)

```lean
theorem gibbs_weights_normalized (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) :
    ∑ i, gibbsWeights p s i=1 := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_partition_zero` (proof elided · prova elidida)

```lean
theorem gibbs_partition_zero (p : ι → ℝ) (hs : ∑ i, p i=1) : gibbsPartition p 0=1 := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_weights_zero` (proof elided · prova elidida)

```lean
theorem gibbs_weights_zero (p : ι → ℝ) (hs : ∑ i, p i=1) (i : ι) :
    gibbsWeights p 0 i=p i := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_atom_derivative` (proof elided · prova elidida)

```lean
theorem gibbs_atom_derivative (p : ι → ℝ) (s : ℝ) (i : ι) :
    HasDerivAt (fun t => gibbsAtom p t i) (-modularScore p i*gibbsAtom p s i) s := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_partition_derivative` (proof elided · prova elidida)

```lean
theorem gibbs_partition_derivative (p : ι → ℝ) (s : ℝ) :
    HasDerivAt (gibbsPartition p) (∑ i, -modularScore p i*gibbsAtom p s i) s := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_partition_rate` (proof elided · prova elidida)

```lean
theorem gibbs_partition_rate (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) :
    (∑ i, -modularScore p i*gibbsAtom p s i)= -gibbsPartition p s*gibbsMean p s := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_weights_derivative` (proof elided · prova elidida)

```lean
theorem gibbs_weights_derivative (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) (i : ι) :
    HasDerivAt (fun t => gibbsWeights p t i) (gibbsTangent p s i) s := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_weights_continuous` (proof elided · prova elidida)

```lean
theorem gibbs_weights_continuous (p : ι → ℝ) (hp : ∀ i, 0<p i) (i : ι) :
    Continuous (fun s => gibbsWeights p s i) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_mean_continuous` (proof elided · prova elidida)

```lean
theorem gibbs_mean_continuous (p : ι → ℝ) (hp : ∀ i, 0<p i) :
    Continuous (gibbsMean p) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_tangent_continuous` (proof elided · prova elidida)

```lean
theorem gibbs_tangent_continuous (p : ι → ℝ) (hp : ∀ i, 0<p i) (i : ι) :
    Continuous (fun s => gibbsTangent p s i) := …
```

**def** `ChatgptAudit.Thermal024.gibbsStateCurve`

```lean
def gibbsStateCurve (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) : DiagonalStateCurve p where
  weights := gibbsWeights p
  tangent := gibbsTangent p
  at_zero := gibbs_weights_zero p hs
  trace_one := gibbs_weights_normalized p hp
  derivative_zero := gibbs_weights_derivative p hp 0
  derivative_past := by
    filter_upwards [] with s
    exact gibbs_weights_derivative p hp s
  tangent_continuous := fun i => (gibbs_tangent_continuous p hp i).continuousAt
```

**theorem** `ChatgptAudit.Thermal024.gibbs_log_weights` (proof elided · prova elidida)

```lean
theorem gibbs_log_weights (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) (i : ι) :
    Real.log (gibbsWeights p s i)= -(1+s)*modularScore p i-Real.log (gibbsPartition p s) := …
```

### `TGLExt.GibbsVarianceResponse` · v320 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GibbsVarianceResponse.lean)

**def** `ChatgptAudit.Thermal024.modularMean`

```lean
def modularMean (p : ι → ℝ) : ℝ := ∑ i, p i*modularScore p i
```

**def** `ChatgptAudit.Thermal024.modularVariance`

```lean
def modularVariance (p : ι → ℝ) : ℝ := ∑ i, p i*(modularScore p i-modularMean p)^2
```

**theorem** `ChatgptAudit.Thermal024.gibbs_mean_zero` (proof elided · prova elidida)

```lean
theorem gibbs_mean_zero (p : ι → ℝ) (hs : ∑ i, p i=1) :
    gibbsMean p 0=modularMean p := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_tangent_zero` (proof elided · prova elidida)

```lean
theorem gibbs_tangent_zero (p : ι → ℝ) (hs : ∑ i, p i=1) (i : ι) :
    gibbsTangent p 0 i=p i*(modularMean p-modularScore p i) := …
```

**theorem** `ChatgptAudit.Thermal024.modular_variance_nonnegative` (proof elided · prova elidida)

```lean
theorem modular_variance_nonnegative (p : ι → ℝ) (hp : ∀ i, 0<p i) :
    0 ≤ modularVariance p := …
```

**theorem** `ChatgptAudit.Thermal024.modular_variance_second_moment` (proof elided · prova elidida)

```lean
theorem modular_variance_second_moment (p : ι → ℝ) (hs : ∑ i, p i=1) :
    modularVariance p=(∑ i, p i*(modularScore p i)^2)-(modularMean p)^2 := …
```

**theorem** `ChatgptAudit.Thermal024.modular_variance_zero_iff_centered` (proof elided · prova elidida)

```lean
theorem modular_variance_zero_iff_centered (p : ι → ℝ) (hp : ∀ i, 0<p i) :
    modularVariance p=0 ↔ ∀ i, modularScore p i=modularMean p := …
```

**theorem** `ChatgptAudit.Thermal024.modular_variance_zero_iff_tracial` (proof elided · prova elidida)

```lean
theorem modular_variance_zero_iff_tracial (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) :
    modularVariance p=0 ↔ ∀ i j, p i=p j := …
```

**theorem** `ChatgptAudit.Thermal024.modular_variance_positive` (proof elided · prova elidida)

```lean
theorem modular_variance_positive (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1)
    (hn : ∃ i j, p i≠p j) : 0 < modularVariance p := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_tangent_modular_coefficient` (proof elided · prova elidida)

```lean
theorem gibbs_tangent_modular_coefficient (p : ι → ℝ) (hs : ∑ i, p i=1) :
    (∑ i, gibbsTangent p 0 i*modularScore p i)= -modularVariance p := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_modular_increment_derivative_zero` (proof elided · prova elidida)

```lean
theorem gibbs_modular_increment_derivative_zero (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) :
    HasDerivAt (fun s => modularIncrement p (gibbsWeights p s)) (-modularVariance p) 0 := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_entropy_derivative_zero` (proof elided · prova elidida)

```lean
theorem gibbs_entropy_derivative_zero (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) :
    HasDerivAt (fun s => finiteEntropy (gibbsWeights p s)) (-modularVariance p) 0 := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_fisher_is_modular_variance` (proof elided · prova elidida)

```lean
theorem gibbs_fisher_is_modular_variance (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) :
    diagonalFisher p (gibbsTangent p 0)=modularVariance p := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_relative_entropy_quadratic` (proof elided · prova elidida)

```lean
theorem gibbs_relative_entropy_quadratic (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) :
    Tendsto (fun s => diagonalRelativeEntropy (gibbsWeights p s) p/s^2)
      (𝓝[<] 0) (𝓝 (modularVariance p/2)) := …
```

### `TGLExt.GlobalProfileControls` · v320 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalProfileControls.lean)

**theorem** `ChatgptAudit.Profile026.global_profile_vector_cyclic` (proof elided · prova elidida)

```lean
theorem global_profile_vector_cyclic (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Dense ((fun A : TowerHilbert P →L[ℂ] TowerHilbert P => A (globalProfileVector P Q hpos)) ''
      (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P))) := …
```

**def** `ChatgptAudit.Profile026.gradualProfile`

```lean
def gradualProfile : SiteProfile where
  w n := 1/3+1/(12*((n:ℝ)+1))
  pos n := by positivity
  lt_one n := by
    have hn : (1:ℝ)≤(n:ℝ)+1 := le_add_of_nonneg_left (Nat.cast_nonneg n)
    have hd : (0:ℝ)<12*((n:ℝ)+1) := by positivity
    have hb : 1/(12*((n:ℝ)+1))≤(1/12:ℝ) := by
      apply (div_le_iff₀ hd).mpr
      nlinarith
    linarith
```

**theorem** `ChatgptAudit.Profile026.gradual_profile_diff` (proof elided · prova elidida)

```lean
theorem gradual_profile_diff (n : ℕ) :
    gradualProfile.w n-thirdThermalReference.w n=1/(12*((n:ℝ)+1)) := …
```

**theorem** `ChatgptAudit.Profile026.gradual_profile_changes_every_site` (proof elided · prova elidida)

```lean
theorem gradual_profile_changes_every_site (n : ℕ) :
    gradualProfile.w n≠thirdThermalReference.w n := …
```

**theorem** `ChatgptAudit.Profile026.gradual_profile_square_summable` (proof elided · prova elidida)

```lean
theorem gradual_profile_square_summable :
    Summable (fun n => (thirdThermalReference.w n-gradualProfile.w n)^2) := …
```

**theorem** `ChatgptAudit.Profile026.gradual_profile_diff_not_summable` (proof elided · prova elidida)

```lean
theorem gradual_profile_diff_not_summable :
    ¬Summable (fun n => gradualProfile.w n-thirdThermalReference.w n) := …
```

**theorem** `ChatgptAudit.Profile026.gradual_profile_affinity_positive` (proof elided · prova elidida)

```lean
theorem gradual_profile_affinity_positive :
    0<profileAffinityLimit thirdThermalReference gradualProfile := …
```

**def** `ChatgptAudit.Profile026.gradualState`

```lean
def gradualState : (TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference) → ℂ :=
  globalProfileState thirdThermalReference gradualProfile gradual_profile_affinity_positive
```

**theorem** `ChatgptAudit.Profile026.gradual_state_local` (proof elided · prova elidida)

```lean
theorem gradual_state_local (L : ℕ) (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    gradualState (towerPi thirdThermalReference a)=tState gradualProfile L a := …
```

**theorem** `ChatgptAudit.Profile026.gradual_state_faithful` (proof elided · prova elidida)

```lean
theorem gradual_state_faithful
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A∈theFactorObject thirdThermalReference) (hz : gradualState (star A*A)=0) : A=0 := …
```

**theorem** `ChatgptAudit.Profile026.gradual_state_not_reference` (proof elided · prova elidida)

```lean
theorem gradual_state_not_reference : gradualState≠omegaState thirdThermalReference := …
```

**theorem** `ChatgptAudit.Profile026.profile_thermal_preparation` (proof elided · prova elidida)

```lean
theorem profile_thermal_preparation (P : SiteProfile) (s : ℝ) (N : ℕ) :
    profileVector P (thermalProfile P s) N=towerGibbsVector P N s := …
```

**theorem** `ChatgptAudit.Profile026.thermal_preparation_limit_iff` (proof elided · prova elidida)

```lean
theorem thermal_preparation_limit_iff (P : SiteProfile) (s : ℝ) :
    (∃ v : TowerHilbert P, Tendsto (fun N => towerGibbsVector P N s) atTop (𝓝 v)) ↔
      0<profileAffinityLimit P (thermalProfile P s) := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_self` (proof elided · prova elidida)

```lean
theorem profile_affinity_self (P : SiteProfile) (N : ℕ) : profileAffinity P P N=1 := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_limit_self` (proof elided · prova elidida)

```lean
theorem profile_affinity_limit_self (P : SiteProfile) : profileAffinityLimit P P=1 := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_stationary` (proof elided · prova elidida)

```lean
theorem profile_affinity_stationary (P Q : SiteProfile) (p q : ℝ)
    (hP : ∀ n, P.w n=p) (hQ : ∀ n, Q.w n=q) (N : ℕ) :
    profileAffinity P Q N=(diagonalAffinity (siteW p) (siteW q))^(N+1) := …
```

**theorem** `ChatgptAudit.Profile026.third_half_site_affinity_lt_one` (proof elided · prova elidida)

```lean
theorem third_half_site_affinity_lt_one :
    diagonalAffinity (siteW (1/3)) (siteW (1/2))<1 := …
```

**theorem** `ChatgptAudit.Profile026.stationary_changed_affinity_zero` (proof elided · prova elidida)

```lean
theorem stationary_changed_affinity_zero :
    profileAffinityLimit thirdThermalReference halfThermalReference=0 := …
```

**theorem** `ChatgptAudit.Profile026.stationary_changed_no_preparation_limit` (proof elided · prova elidida)

```lean
theorem stationary_changed_no_preparation_limit (v : TowerHilbert thirdThermalReference) :
    ¬Tendsto (profileVector thirdThermalReference halfThermalReference) atTop (𝓝 v) := …
```

### `TGLExt.GlobalProfileFaithfulness` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalProfileFaithfulness.lean)

**theorem** `ChatgptAudit.Profile026.push_diagonal_exists` (proof elided · prova elidida)

```lean
theorem push_diagonal_exists {L N : ℕ} (hLN : L≤N) (f : chainIdx L → ℂ) :
    ∃ g : chainIdx N → ℂ, tPush hLN (Matrix.diagonal f)=Matrix.diagonal g := …
```

**theorem** `ChatgptAudit.Profile026.pushed_relative_commute` (proof elided · prova elidida)

```lean
theorem pushed_relative_commute (P Q : SiteProfile) {L N : ℕ} (hLN : L≤N) :
    tPush hLN (relativeFilter (towerW Q L) (towerW P L))*
      relativeFilter (towerW P N) (towerW Q N)=
    relativeFilter (towerW P N) (towerW Q N)*
      tPush hLN (relativeFilter (towerW Q L) (towerW P L)) := …
```

**theorem** `ChatgptAudit.Profile026.profile_relative_right_left` (proof elided · prova elidida)

```lean
theorem profile_relative_right_left (P Q : SiteProfile) {L N : ℕ} (hLN : L≤N) :
    rTowerPi P (relativeFilter (towerW Q L) (towerW P L)) (profileVector P Q N)=
      towerPi P (relativeFilter (towerW Q L) (towerW P L)) (profileVector P Q N) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_right_left` (proof elided · prova elidida)

```lean
theorem global_profile_right_left (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) (L : ℕ) :
    rTowerPi P (relativeFilter (towerW Q L) (towerW P L)) (globalProfileVector P Q hpos)=
      towerPi P (relativeFilter (towerW Q L) (towerW P L)) (globalProfileVector P Q hpos) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_inverse_overlap` (proof elided · prova elidida)

```lean
theorem global_profile_inverse_overlap (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) (L : ℕ) :
    inner ℂ (hOmega P)
      (towerPi P (relativeFilter (towerW Q L) (towerW P L)) (globalProfileVector P Q hpos))=
        ((profileAffinityLimit P Q/profileAffinity P Q L:ℝ):ℂ) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_inverse_distance` (proof elided · prova elidida)

```lean
theorem global_profile_inverse_distance (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) (L : ℕ) :
    ‖hOmega P-towerPi P (relativeFilter (towerW Q L) (towerW P L))
      (globalProfileVector P Q hpos)‖^2=2-2*(profileAffinityLimit P Q/profileAffinity P Q L) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_inverse_tendsto` (proof elided · prova elidida)

```lean
theorem global_profile_inverse_tendsto (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Tendsto (fun L => towerPi P (relativeFilter (towerW Q L) (towerW P L))
      (globalProfileVector P Q hpos)) atTop (𝓝 (hOmega P)) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_vector_separating` (proof elided · prova elidida)

```lean
theorem global_profile_vector_separating (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P)
    (hz : A (globalProfileVector P Q hpos)=0) : A=0 := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_state_faithful` (proof elided · prova elidida)

```lean
theorem global_profile_state_faithful (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P)
    (hz : globalProfileState P Q hpos (star A*A)=0) : A=0 := …
```

### `TGLExt.GlobalProfileState` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalProfileState.lean)

**def** `ChatgptAudit.Profile026.globalProfileVector`

```lean
def globalProfileVector (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) : TowerHilbert P :=
  Classical.choose ((profile_vectors_limit_iff P Q).mpr hpos)
```

**def** `ChatgptAudit.Profile026.globalProfileState`

```lean
def globalProfileState (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) : ℂ :=
  inner ℂ (globalProfileVector P Q hpos) (A (globalProfileVector P Q hpos))
```

**theorem** `ChatgptAudit.Profile026.global_profile_vector_tendsto` (proof elided · prova elidida)

```lean
theorem global_profile_vector_tendsto (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Tendsto (profileVector P Q) atTop (𝓝 (globalProfileVector P Q hpos)) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_vector_norm` (proof elided · prova elidida)

```lean
theorem global_profile_vector_norm (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    ‖globalProfileVector P Q hpos‖=1 := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_state_limit` (proof elided · prova elidida)

```lean
theorem global_profile_state_limit (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    Tendsto (fun N => profileState P Q N A) atTop (𝓝 (globalProfileState P Q hpos A)) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_state_local` (proof elided · prova elidida)

```lean
theorem global_profile_state_local (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (L : ℕ) (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    globalProfileState P Q hpos (towerPi P a)=tState Q L a := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_state_one` (proof elided · prova elidida)

```lean
theorem global_profile_state_one (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    globalProfileState P Q hpos 1=1 := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_state_add` (proof elided · prova elidida)

```lean
theorem global_profile_state_add (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    globalProfileState P Q hpos (A+B)=
      globalProfileState P Q hpos A+globalProfileState P Q hpos B := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_state_smul` (proof elided · prova elidida)

```lean
theorem global_profile_state_smul (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (c : ℂ) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    globalProfileState P Q hpos (c • A)=c*globalProfileState P Q hpos A := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_square_value` (proof elided · prova elidida)

```lean
theorem global_profile_square_value (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    globalProfileState P Q hpos (star A*A)=
      inner ℂ (A (globalProfileVector P Q hpos)) (A (globalProfileVector P Q hpos)) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_state_positive` (proof elided · prova elidida)

```lean
theorem global_profile_state_positive (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    0≤globalProfileState P Q hpos (star A*A) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_state_seqWOT` (proof elided · prova elidida)

```lean
theorem global_profile_state_seqWOT (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    SeqWOTContinuous (theFactorObject P) (globalProfileState P Q hpos) := …
```

**theorem** `ChatgptAudit.Profile026.global_profile_inverse_norm` (proof elided · prova elidida)

```lean
theorem global_profile_inverse_norm (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (L : ℕ) :
    ‖towerPi P (relativeFilter (towerW Q L) (towerW P L)) (globalProfileVector P Q hpos)‖=1 := …
```

### `TGLExt.HarmonicEnergyObstruction` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HarmonicEnergyObstruction.lean)

**theorem** `ChatgptAudit.Response028.harmonic_shift_square_summable` (proof elided · prova elidida)

```lean
theorem harmonic_shift_square_summable :
    Summable (fun n => (gradualProfile.w n-1/3)^2) := …
```

**theorem** `ChatgptAudit.Response028.harmonic_relative_summable` (proof elided · prova elidida)

```lean
theorem harmonic_relative_summable :
    Summable (siteRelativeEntropy thirdThermalReference gradualProfile) := …
```

**theorem** `ChatgptAudit.Response028.harmonic_relative_limit` (proof elided · prova elidida)

```lean
theorem harmonic_relative_limit :
    Tendsto (prefixRelativeEntropy thirdThermalReference gradualProfile) atTop
      (𝓝 (profileRelativeTotal thirdThermalReference gradualProfile)) := …
```

**theorem** `ChatgptAudit.Response028.harmonic_shift_diverges` (proof elided · prova elidida)

```lean
theorem harmonic_shift_diverges :
    Tendsto (fun N => ∑ n∈Finset.range (N+1), (gradualProfile.w n-1/3)) atTop atTop := …
```

**theorem** `ChatgptAudit.Response028.harmonic_modular_diverges` (proof elided · prova elidida)

```lean
theorem harmonic_modular_diverges :
    Tendsto (prefixModularIncrement thirdThermalReference gradualProfile) atTop atTop := …
```

**theorem** `ChatgptAudit.Response028.harmonic_entropy_diverges` (proof elided · prova elidida)

```lean
theorem harmonic_entropy_diverges :
    Tendsto (prefixEntropyIncrement thirdThermalReference gradualProfile) atTop atTop := …
```

**theorem** `ChatgptAudit.Response028.harmonic_modular_no_finite_limit` (proof elided · prova elidida)

```lean
theorem harmonic_modular_no_finite_limit (K : ℝ) :
    ¬Tendsto (prefixModularIncrement thirdThermalReference gradualProfile) atTop (𝓝 K) := …
```

**theorem** `ChatgptAudit.Response028.harmonic_entropy_no_finite_limit` (proof elided · prova elidida)

```lean
theorem harmonic_entropy_no_finite_limit (S : ℝ) :
    ¬Tendsto (prefixEntropyIncrement thirdThermalReference gradualProfile) atTop (𝓝 S) := …
```

**theorem** `ChatgptAudit.Response028.positive_affinity_not_finite_modular` (proof elided · prova elidida)

```lean
theorem positive_affinity_not_finite_modular :
    ¬(∀ Q : SiteProfile, 0<profileAffinityLimit thirdThermalReference Q →
      ∃ K : ℝ, Tendsto (prefixModularIncrement thirdThermalReference Q) atTop (𝓝 K)) := …
```

**theorem** `ChatgptAudit.Response028.finite_relative_not_finite_entropy` (proof elided · prova elidida)

```lean
theorem finite_relative_not_finite_entropy :
    ∃ Q : SiteProfile, 0<profileAffinityLimit thirdThermalReference Q ∧
      Summable (siteRelativeEntropy thirdThermalReference Q) ∧
      (∀ S : ℝ, ¬Tendsto (prefixEntropyIncrement thirdThermalReference Q) atTop (𝓝 S)) := …
```

### `TGLExt.HermitianTwoLevelFlow` · v320 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HermitianTwoLevelFlow.lean)

**abbrev** `ChatgptAudit.Unitary022.PairMatrix`

```lean
abbrev PairMatrix := Matrix (Fin 2) (Fin 2) ℂ
```

**def** `ChatgptAudit.Unitary022.axisHamiltonian`

```lean
def axisHamiltonian (a b : ℝ) : PairMatrix := !![(a:ℂ),(b:ℂ);(b:ℂ),(-a:ℂ)]
```

**def** `ChatgptAudit.Unitary022.pairHamiltonian`

```lean
def pairHamiltonian (a b frequency : ℝ) : PairMatrix := (frequency:ℂ) • axisHamiltonian a b
```

**def** `ChatgptAudit.Unitary022.pairFlow`

```lean
def pairFlow (a b frequency t : ℝ) : PairMatrix :=
  (Real.cos (frequency*t):ℂ) • 1+
    (-Complex.I*(Real.sin (frequency*t):ℂ)) • axisHamiltonian a b
```

**theorem** `ChatgptAudit.Unitary022.axis_hermitian` (proof elided · prova elidida)

```lean
theorem axis_hermitian (a b : ℝ) : (axisHamiltonian a b)ᴴ=axisHamiltonian a b := …
```

**theorem** `ChatgptAudit.Unitary022.axis_square` (proof elided · prova elidida)

```lean
theorem axis_square (a b : ℝ) (h : a^2+b^2=1) :
    axisHamiltonian a b*axisHamiltonian a b=1 := …
```

**theorem** `ChatgptAudit.Unitary022.pair_hamiltonian_hermitian` (proof elided · prova elidida)

```lean
theorem pair_hamiltonian_hermitian (a b frequency : ℝ) :
    (pairHamiltonian a b frequency)ᴴ=pairHamiltonian a b frequency := …
```

**theorem** `ChatgptAudit.Unitary022.axis_polynomial_product` (proof elided · prova elidida)

```lean
theorem axis_polynomial_product (A : PairMatrix) (hA : A*A=1) (x y z w : ℂ) :
    (x • (1:PairMatrix)+y • A)*(z • (1:PairMatrix)+w • A)=
      (x*z+y*w) • (1:PairMatrix)+(x*w+y*z) • A := …
```

**theorem** `ChatgptAudit.Unitary022.pair_flow_zero` (proof elided · prova elidida)

```lean
theorem pair_flow_zero (a b frequency : ℝ) : pairFlow a b frequency 0=1 := …
```

**theorem** `ChatgptAudit.Unitary022.pair_flow_group` (proof elided · prova elidida)

```lean
theorem pair_flow_group (a b frequency s t : ℝ) (h : a^2+b^2=1) :
    pairFlow a b frequency s*pairFlow a b frequency t=pairFlow a b frequency (s+t) := …
```

**theorem** `ChatgptAudit.Unitary022.pair_flow_adjoint` (proof elided · prova elidida)

```lean
theorem pair_flow_adjoint (a b frequency t : ℝ) :
    (pairFlow a b frequency t)ᴴ=pairFlow a b frequency (-t) := …
```

**theorem** `ChatgptAudit.Unitary022.pair_flow_adjoint_mul` (proof elided · prova elidida)

```lean
theorem pair_flow_adjoint_mul (a b frequency t : ℝ) (h : a^2+b^2=1) :
    (pairFlow a b frequency t)ᴴ*pairFlow a b frequency t=1 := …
```

**theorem** `ChatgptAudit.Unitary022.pair_flow_mul_adjoint` (proof elided · prova elidida)

```lean
theorem pair_flow_mul_adjoint (a b frequency t : ℝ) (h : a^2+b^2=1) :
    pairFlow a b frequency t*(pairFlow a b frequency t)ᴴ=1 := …
```

**theorem** `ChatgptAudit.Unitary022.pair_hamiltonian_commutes` (proof elided · prova elidida)

```lean
theorem pair_hamiltonian_commutes (a b frequency t : ℝ) :
    pairHamiltonian a b frequency*pairFlow a b frequency t=
      pairFlow a b frequency t*pairHamiltonian a b frequency := …
```

**theorem** `ChatgptAudit.Unitary022.pair_energy_conserved` (proof elided · prova elidida)

```lean
theorem pair_energy_conserved (a b frequency t : ℝ) (h : a^2+b^2=1) :
    (pairFlow a b frequency t)ᴴ*pairHamiltonian a b frequency*pairFlow a b frequency t=
      pairHamiltonian a b frequency := …
```

### `TGLExt.HorizonBalanceControls` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HorizonBalanceControls.lean)

**def** `ChatgptAudit.horizonControlDirection`

```lean
def horizonControlDirection : Coordinate4 := ![1,1,0,0]
```

**def** `ChatgptAudit.horizonControlArea`

```lean
def horizonControlArea (t : ℝ) : ℝ := Real.exp (-(t^2)/2)
```

**theorem** `ChatgptAudit.balanced_flux_control` (proof elided · prova elidida)

```lean
theorem balanced_flux_control (t : ℝ) :
    horizonFluxResidual 1 (2*Real.pi) (fun s => -s) horizonControlArea (fun _ => 1) t=0 := …
```

**theorem** `ChatgptAudit.balanced_local_control` (proof elided · prova elidida)

```lean
theorem balanced_local_control :
    LocalClausiusPast 1 (2*Real.pi) (fun s => -s) horizonControlArea (fun _ => 1) := …
```

**theorem** `ChatgptAudit.curved_control_direction_null` (proof elided · prova elidida)

```lean
theorem curved_control_direction_null :
    tensorQuad (controlConformalMetric (0:Coordinate4)) horizonControlDirection=0 := …
```

**theorem** `ChatgptAudit.curved_control_no_vacuum_pencil` (proof elided · prova elidida)

```lean
theorem curved_control_no_vacuum_pencil (eta : ℝ) (heta : eta≠0) :
    ¬ Nonempty (LocalHorizonPencil Set.univ controlConformalMetric
      (leviCivitaField controlConformalMetric controlConformalInverse) (fun _ => 0)
      eta (0:Coordinate4) horizonControlDirection) := …
```

**theorem** `ChatgptAudit.kms_with_incompatible_geometric_data` (proof elided · prova elidida)

```lean
theorem kms_with_incompatible_geometric_data (l : ℝ) (hl : 0<l) (N : ℕ) (eta : ℝ) (heta : eta≠0) :
    ((towerEquilibriumInput l hl N).flow 1=1) ∧
    (∀ a b : Matrix (chainIdx N) (chainIdx N) ℂ,
      (towerEquilibriumInput l hl N).state (a*b)=
        (towerEquilibriumInput l hl N).state (b*(towerEquilibriumInput l hl N).flow a)) ∧
    ¬ Nonempty (LocalHorizonPencil Set.univ controlConformalMetric
      (leviCivitaField controlConformalMetric controlConformalInverse) (fun _ => 0)
      eta (0:Coordinate4) horizonControlDirection) := …
```

**theorem** `ChatgptAudit.flat_constant_gradient` (proof elided · prova elidida)

```lean
theorem flat_constant_gradient (v y : Coordinate4) :
    covariantVectorGradient (fun _ _ => 0) (fun _ => v) y=0 := …
```

**theorem** `ChatgptAudit.flat_constant_expansion` (proof elided · prova elidida)

```lean
theorem flat_constant_expansion (v y : Coordinate4) :
    vectorExpansion (fun _ _ => 0) (fun _ => v) y=0 := …
```

**def** `ChatgptAudit.flatHorizonPencil`

```lean
def flatHorizonPencil (eta : ℝ) (v : Coordinate4) (hv : tensorQuad eta4 v=0) :
    LocalHorizonPencil Set.univ (fun _ => eta4) (fun _ _ => 0) (fun _ => 0) eta 0 v where …
```

**theorem** `ChatgptAudit.flat_nonzero_pencil_exists` (proof elided · prova elidida)

```lean
theorem flat_nonzero_pencil_exists (eta : ℝ) :
    horizonControlDirection≠0 ∧
    Nonempty (LocalHorizonPencil Set.univ (fun _ => eta4) (fun _ _ => 0)
      (fun _ => 0) eta 0 horizonControlDirection) := …
```

### `TGLExt.HorizonEinsteinReconstruction` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HorizonEinsteinReconstruction.lean)

**structure** `ChatgptAudit.LocalHorizonPencil`

> Explicit local geometric and thermodynamic inputs. Existence is not asserted here.

```lean
structure LocalHorizonPencil (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (T : TensorField4) (eta : ℝ) (x v : Coordinate4) where
  neighborhood : Set Coordinate4
  neighborhood_open : IsOpen neighborhood
  neighborhood_subset : neighborhood ⊆ U
  point_mem : x∈neighborhood
  velocity : VectorField4
  velocity_smooth : SmoothVectorOn neighborhood velocity
  velocity_at_point : velocity x=v
  velocity_null : ∀ y∈neighborhood, tensorQuad (g y) (velocity y)=0
  geodesic : Set.EqOn (vectorAcceleration Gamma velocity) (fun _ => 0) neighborhood
  equilibrium_gradient : covariantVectorGradient Gamma velocity x=0
  curve : ℝ → Coordinate4
  curve_zero : curve 0=x
  curve_tangent : HasDerivAt curve v 0
  rate : ℝ
  rate_nonzero : rate≠0
  area : ℝ → ℝ
  area_continuous : ContinuousAt area 0
  area_nonzero : area 0≠0
  heat : ℝ → ℝ
  heat_continuous : ContinuousAt heat 0
  heat_zero : heat 0=0
  area_rate : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt area
    (vectorExpansion Gamma velocity (curve t)*area t) t
  heat_rate : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt heat
    (-rate*t*tensorQuad (T (curve t)) (velocity (curve t))*area t) t
  clausius_to_second_order : Tendsto
    (fun t => horizonBalancePrimitive rate eta area heat t/t^2) (𝓝[<] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.tensor_quad_field_continuous` (proof elided · prova elidida)

```lean
theorem tensor_quad_field_continuous (T : TensorField4) (V : VectorField4) (x : Coordinate4)
    (hT : ∀ a b, ContinuousAt (fun y => T y a b) x)
    (hV : ∀ a, ContinuousAt (fun y => V y a) x) :
    ContinuousAt (fun y => tensorQuad (T y) (V y)) x := …
```

**theorem** `ChatgptAudit.pencil_ricci_balance` (proof elided · prova elidida)

```lean
theorem pencil_ricci_balance (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (T : TensorField4) (eta : ℝ) (heta : eta≠0)
    (hG : SmoothConnectionOn U Gamma)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (x v : Coordinate4) (ht : ∀ i j a, Gamma x i a j=Gamma x j a i)
    (P : LocalHorizonPencil U g Gamma T eta x v) :
    tensorQuad (coordinateRicci Gamma x) v=(2*Real.pi/eta)*tensorQuad (T x) v := …
```

**theorem** `ChatgptAudit.horizon_einstein_reconstruction` (proof elided · prova elidida)

```lean
theorem horizon_einstein_reconstruction (U : Set Coordinate4) (hU : IsOpen U)
    (hconn : IsPreconnected U) (E D T : TensorField4) (eta : ℝ) (heta : eta≠0)
    (hED : ∀ x∈U, E x*D x=1) (hDE : ∀ x∈U, D x*E x=1)
    (hE : SmoothMatrixOn U E) (hD : SmoothMatrixOn U D)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ=T x)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField D)
      (frameLeviCivita E D) T x j=0)
    (pencils : ∀ x∈U, ∀ v, tensorQuad (frameMetricField E x) v=0 →
      Nonempty (LocalHorizonPencil U (frameMetricField E) (frameLeviCivita E D) T eta x v)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      frameEinsteinTensor E D x+cosmological • frameMetricField E x=(2*Real.pi/eta) • T x := …
```

**theorem** `ChatgptAudit.entropy_density_einstein_coefficient` (proof elided · prova elidida)

```lean
theorem entropy_density_einstein_coefficient (newton : ℝ) (hG : newton≠0) :
    2*Real.pi/((4*newton)⁻¹)=8*Real.pi*newton := …
```

### `TGLExt.LevelExpectationFamily` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LevelExpectationFamily.lean)

**structure** `ChatgptAudit.LevelExpectationFamily`

> Contrato específico dos andares; não é o contrato do centralizador.

```lean
structure LevelExpectationFamily (P : SiteProfile) where
  E : ℕ → (TowerHilbert P →L[ℂ] TowerHilbert P) →L[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P)
  into : ∀ N x, ∃ a : Matrix (chainIdx N) (chainIdx N) ℂ, E N x = towerPi P a
  fixes : ∀ N (a : Matrix (chainIdx N) (chainIdx N) ℂ), E N (towerPi P a) = towerPi P a
  idempotent : ∀ N x, E N (E N x) = E N x
  preserves : ∀ N x, omegaState P (E N x) = omegaState P x
  bimodular : ∀ N (a b : Matrix (chainIdx N) (chainIdx N) ℂ) x,
    x ∈ theFactorObject P → E N (towerPi P a * x * towerPi P b) = towerPi P a * E N x * towerPi P b
  positive : ∀ N x, x ∈ theFactorObject P → 0 ≤ x → 0 ≤ E N x
  modular : ∀ t N x, modularConjugation P t (E N x) = E N (modularConjugation P t x)
  tower : ∀ M N x, E M (E N x) = E (min M N) x
```

**def** `ChatgptAudit.constructedLevelExpectations`

> Todos os campos são preenchidos por provas construídas; nenhum é hipótese importada.

```lean
def constructedLevelExpectations (P : SiteProfile) : LevelExpectationFamily P where
  E := expectationCLM P
  into := expectation_into
  fixes := expectation_fixes
  idempotent := expectation_idempotent
  preserves := expectation_preserves_state
  bimodular := expectation_bimodular
  positive := expectation_positive
  modular := expectation_flow_commutes
  tower := expectation_tower
```

**theorem** `ChatgptAudit.level_expectation_family_exists` (proof elided · prova elidida)

```lean
theorem level_expectation_family_exists (P : SiteProfile) : Nonempty (LevelExpectationFamily P) := …
```

### `TGLExt.LocalCentralizerExpectation` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalCentralizerExpectation.lean)

**theorem** `ChatgptAudit.expectationMatrix_pi` (proof elided · prova elidida)

```lean
theorem expectationMatrix_pi (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    expectationMatrix P N (towerPi P a) = a := …
```

**theorem** `ChatgptAudit.expectationMatrix_star` (proof elided · prova elidida)

```lean
theorem expectationMatrix_star (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) :
    expectationMatrix P N (star x) = (expectationMatrix P N x)ᴴ := …
```

**theorem** `ChatgptAudit.pinching_global_ortho` (proof elided · prova elidida)

```lean
theorem pinching_global_ortho (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (b : TowerHilbert P →L[ℂ] TowerHilbert P) (hb : b ∈ omegaCentralizer P) :
    omegaState P (star b * (towerPi P a - towerPi P (specExpect (towerW P N) a))) = 0 := …
```

**structure** `ChatgptAudit.LocalCentralizerInput`

```lean
structure LocalCentralizerInput (P : SiteProfile) (N : ℕ) where
  E : Matrix (chainIdx N) (chainIdx N) ℂ → (TowerHilbert P →L[ℂ] TowerHilbert P)
  into : ∀ a, E a ∈ omegaCentralizer P
  fixes : ∀ a, towerPi P a ∈ omegaCentralizer P → E a = towerPi P a
  ortho : ∀ a, ∀ b ∈ omegaCentralizer P, omegaState P (star b*(towerPi P a-E a)) = 0
```

**def** `ChatgptAudit.localCentralizerInput`

```lean
def localCentralizerInput (P : SiteProfile) (N : ℕ) : LocalCentralizerInput P N where
  E := fun a => towerPi P (specExpect (towerW P N) a)
  into := pinching_into_global_centralizer N
  fixes := fun a ha => by rw [pinching_fixes_global_local N a ha]
  ortho := pinching_global_ortho N
```

**theorem** `ChatgptAudit.local_input_is_spectral` (proof elided · prova elidida)

```lean
theorem local_input_is_spectral (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (localCentralizerInput P N).E a = towerPi P (specExpect (towerW P N) a) := …
```

**theorem** `ChatgptAudit.local_input_unique` (proof elided · prova elidida)

```lean
theorem local_input_unique (N : ℕ) (F : LocalCentralizerInput P N)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : F.E a = (localCentralizerInput P N).E a := …
```

### `TGLExt.LocalGeodesicFlow` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalGeodesicFlow.lean)

**structure** `ChatgptAudit.Screen015.LocalPhaseFlow`

```lean
structure LocalPhaseFlow (f : Phase4 → Phase4) (Q : Set Phase4) (p : Phase4) where
  radius : ℝ
  radius_positive : 0 < radius
  flow : Phase4 × ℝ → Phase4
  initial : ∀ q∈Metric.ball p radius, flow (q,0)=q
  derivative : ∀ q∈Metric.ball p radius, ∀ t∈Ioo (-radius) radius,
    HasDerivAt (fun s => flow (q,s)) (f (flow (q,t))) t
  stays : ∀ q∈Metric.ball p radius, ∀ t∈Ioo (-radius) radius, flow (q,t)∈Q
  continuous : ContinuousOn flow (Metric.ball p radius ×ˢ Ioo (-radius) radius)
```

**def** `ChatgptAudit.Screen015.localPhaseFlow`

```lean
def localPhaseFlow (Q : Set Phase4) (hQ : IsOpen Q) (f : Phase4 → Phase4)
    (p : Phase4) (hp : p∈Q) (hf : ContDiffAt ℝ 1 f p) : LocalPhaseFlow f Q p := …
```

**def** `ChatgptAudit.Screen015.regularPhaseDomain`

```lean
def regularPhaseDomain (U : Set Coordinate4) : Set Phase4 :=
  phaseDomain U ∩ {p | p.2≠0}
```

**theorem** `ChatgptAudit.Screen015.regular_phase_domain_open` (proof elided · prova elidida)

```lean
theorem regular_phase_domain_open (U : Set Coordinate4) (hU : IsOpen U) :
    IsOpen (regularPhaseDomain U) := …
```

**def** `ChatgptAudit.Screen015.localGeodesicFlow`

```lean
def localGeodesicFlow (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) (x,v) :=
  localPhaseFlow (regularPhaseDomain U) (regular_phase_domain_open U hU)
    (geodesicSpray Gamma) (x,v) ⟨hx,hv⟩ (geodesic_spray_c1 U hU Gamma hG x v hx)
```

**theorem** `ChatgptAudit.Screen015.geodesic_flow_position_derivative` (proof elided · prova elidida)

```lean
theorem geodesic_flow_position_derivative (U : Set Coordinate4) (Gamma : ConnectionField4)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    HasDerivAt (fun s => (F.flow (q,s)).1) (F.flow (q,t)).2 t := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_flow_velocity_derivative` (proof elided · prova elidida)

```lean
theorem geodesic_flow_velocity_derivative (U : Set Coordinate4) (Gamma : ConnectionField4)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    HasDerivAt (fun s => (F.flow (q,s)).2)
      (sprayAcceleration Gamma (F.flow (q,t)).1 (F.flow (q,t)).2) t := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_flow_regular` (proof elided · prova elidida)

```lean
theorem geodesic_flow_regular (U : Set Coordinate4) (Gamma : ConnectionField4)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    (F.flow (q,t)).1∈U ∧ (F.flow (q,t)).2≠0 := …
```

