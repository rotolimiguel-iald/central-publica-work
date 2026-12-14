<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 25 of 138 · parte 25 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_024.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_026.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.DirectionalUnitaryFamily` · v320 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DirectionalUnitaryFamily.lean)

**abbrev** `ChatgptAudit.Coherent023.CovectorField4`

```lean
abbrev CovectorField4 := Coordinate4 → Coordinate4
```

**def** `ChatgptAudit.Coherent023.covectorRead`

```lean
def covectorRead (w direction : Coordinate4) : ℝ := w ⬝ᵥ direction
```

**def** `ChatgptAudit.Coherent023.directionalHamiltonian`

```lean
def directionalHamiltonian (a b : ℝ) (w direction : Coordinate4) : PairMatrix :=
  pairHamiltonian a b (covectorRead w direction)
```

**def** `ChatgptAudit.Coherent023.directionalFlow`

```lean
def directionalFlow (a b : ℝ) (w direction : Coordinate4) (t : ℝ) : PairMatrix :=
  pairFlow a b (covectorRead w direction) t
```

**def** `ChatgptAudit.Coherent023.responseTensor`

```lean
def responseTensor (a b u v : ℝ) (w : Coordinate4) : Tensor4 :=
  unitaryResponse a b 1 u v • Matrix.vecMulVec w w
```

**theorem** `ChatgptAudit.Coherent023.covector_read_add` (proof elided · prova elidida)

```lean
theorem covector_read_add (w direction other : Coordinate4) :
    covectorRead w (direction+other)=covectorRead w direction+covectorRead w other := …
```

**theorem** `ChatgptAudit.Coherent023.covector_read_smul` (proof elided · prova elidida)

```lean
theorem covector_read_smul (w direction : Coordinate4) (c : ℝ) :
    covectorRead w (c • direction)=c*covectorRead w direction := …
```

**theorem** `ChatgptAudit.Coherent023.directional_hamiltonian_add` (proof elided · prova elidida)

```lean
theorem directional_hamiltonian_add (a b : ℝ) (w direction other : Coordinate4) :
    directionalHamiltonian a b w (direction+other)=
      directionalHamiltonian a b w direction+directionalHamiltonian a b w other := …
```

**theorem** `ChatgptAudit.Coherent023.pair_flow_reparameterized` (proof elided · prova elidida)

```lean
theorem pair_flow_reparameterized (a b frequency t : ℝ) :
    pairFlow a b frequency t=pairFlow a b 1 (frequency*t) := …
```

**theorem** `ChatgptAudit.Coherent023.directional_flow_add` (proof elided · prova elidida)

```lean
theorem directional_flow_add (a b : ℝ) (h : a^2+b^2=1)
    (w direction other : Coordinate4) (t : ℝ) :
    directionalFlow a b w (direction+other) t=
      directionalFlow a b w direction t*directionalFlow a b w other t := …
```

**theorem** `ChatgptAudit.Coherent023.directional_flow_unitary` (proof elided · prova elidida)

```lean
theorem directional_flow_unitary (a b : ℝ) (h : a^2+b^2=1)
    (w direction : Coordinate4) (t : ℝ) :
    (directionalFlow a b w direction t)ᴴ*directionalFlow a b w direction t=1 := …
```

**theorem** `ChatgptAudit.Coherent023.directional_kernel_trivial_flow` (proof elided · prova elidida)

```lean
theorem directional_kernel_trivial_flow (a b : ℝ) (w direction : Coordinate4) (t : ℝ)
    (h : covectorRead w direction=0) : directionalFlow a b w direction t=1 := …
```

**theorem** `ChatgptAudit.Coherent023.unitary_response_frequency_square` (proof elided · prova elidida)

```lean
theorem unitary_response_frequency_square (a b frequency u v : ℝ) :
    unitaryResponse a b frequency u v=frequency^2*unitaryResponse a b 1 u v := …
```

**theorem** `ChatgptAudit.Coherent023.outer_tensor_symmetric` (proof elided · prova elidida)

```lean
theorem outer_tensor_symmetric (w : Coordinate4) : (Matrix.vecMulVec w w)ᵀ=Matrix.vecMulVec w w := …
```

**theorem** `ChatgptAudit.Coherent023.outer_tensor_quad` (proof elided · prova elidida)

```lean
theorem outer_tensor_quad (w direction : Coordinate4) :
    tensorQuad (Matrix.vecMulVec w w) direction=(covectorRead w direction)^2 := …
```

**theorem** `ChatgptAudit.Coherent023.response_tensor_symmetric` (proof elided · prova elidida)

```lean
theorem response_tensor_symmetric (a b u v : ℝ) (w : Coordinate4) :
    (responseTensor a b u v w)ᵀ=responseTensor a b u v w := …
```

**theorem** `ChatgptAudit.Coherent023.response_tensor_quad` (proof elided · prova elidida)

```lean
theorem response_tensor_quad (a b u v : ℝ) (w direction : Coordinate4) :
    tensorQuad (responseTensor a b u v w) direction=
      unitaryResponse a b (covectorRead w direction) u v := …
```

**theorem** `ChatgptAudit.Coherent023.covector_read_change_basis` (proof elided · prova elidida)

```lean
theorem covector_read_change_basis (E : Tensor4) (w direction : Coordinate4) :
    covectorRead (Eᵀ *ᵥ w) direction=covectorRead w (E *ᵥ direction) := …
```

**theorem** `ChatgptAudit.Coherent023.outer_tensor_change_basis` (proof elided · prova elidida)

```lean
theorem outer_tensor_change_basis (E : Tensor4) (w : Coordinate4) :
    Matrix.vecMulVec (Eᵀ *ᵥ w) (Eᵀ *ᵥ w)=Eᵀ*Matrix.vecMulVec w w*E := …
```

### `TGLExt.EntropyGeometryControls` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EntropyGeometryControls.lean)

**theorem** `ChatgptAudit.pure_cut_coherence_entry` (proof elided · prova elidida)

```lean
theorem pure_cut_coherence_entry (p : ι → ℝ) (i j : ι) :
    pureCutDensity p (i,i) (j,j)=(Real.sqrt (p i):ℂ)*(Real.sqrt (p j):ℂ) := …
```

**theorem** `ChatgptAudit.pure_cut_not_product` (proof elided · prova elidida)

```lean
theorem pure_cut_not_product (p : ι → ℝ) (i j : ι) (hij : i≠j)
    (hi : 0<p i) (hj : 0<p j) :
    pureCutDensity p≠
      (Matrix.diagonal (fun k => (p k:ℂ)) ⊗ₖ Matrix.diagonal (fun k => (p k:ℂ))) := …
```

**theorem** `ChatgptAudit.half_cut_positive_normalized_pure` (proof elided · prova elidida)

```lean
theorem half_cut_positive_normalized_pure :
    (pureCutDensity (siteW (1/2))).PosSemidef ∧
    Matrix.trace (pureCutDensity (siteW (1/2)))=1 ∧
    pureCutDensity (siteW (1/2))*pureCutDensity (siteW (1/2))=
      pureCutDensity (siteW (1/2)) := …
```

**theorem** `ChatgptAudit.half_cut_entropy` (proof elided · prova elidida)

```lean
theorem half_cut_entropy :
    reducedDiagonalEntropy (pureCutDensity (siteW (1/2)))=Real.log 2 := …
```

**theorem** `ChatgptAudit.half_cut_not_product` (proof elided · prova elidida)

```lean
theorem half_cut_not_product :
    pureCutDensity (siteW (1/2))≠
      (Matrix.diagonal (fun k => (siteW (1/2) k:ℂ)) ⊗ₖ
       Matrix.diagonal (fun k => (siteW (1/2) k:ℂ))) := …
```

**theorem** `ChatgptAudit.product_control_information` (proof elided · prova elidida)

```lean
theorem product_control_information :
    diagonalMutualInformation (productWeights (siteW (1/2)) (siteW (1/2)))=0 := …
```

**theorem** `ChatgptAudit.complement_entropy_invariance` (proof elided · prova elidida)

```lean
theorem complement_entropy_invariance (p : ℝ) :
    finiteEntropy (siteW (1-p))=finiteEntropy (siteW p) := …
```

**theorem** `ChatgptAudit.two_area_calibrations` (proof elided · prova elidida)

```lean
theorem two_area_calibrations (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p) (N : ℕ) :
    reducedDiagonalEntropy (towerCutDensity P N)=Real.binEntropy p*countArea 1 N ∧
    reducedDiagonalEntropy (towerCutDensity P N)=(Real.binEntropy p/2)*countArea 2 N ∧
    countArea 1 N≠countArea 2 N := …
```

**theorem** `ChatgptAudit.chosen_area_rescales_einstein_coefficient` (proof elided · prova elidida)

```lean
theorem chosen_area_rescales_einstein_coefficient (p areaUnit scale : ℝ) :
    2*Real.pi/(Real.binEntropy p/(scale*areaUnit))=
      scale*(2*Real.pi/(Real.binEntropy p/areaUnit)) := …
```

### `TGLExt.EquilibriumAreaExpansion` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EquilibriumAreaExpansion.lean)

**theorem** `ChatgptAudit.Flow020.screen_area_continuous_zero` (proof elided · prova elidida)

```lean
theorem screen_area_continuous_zero (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (hg : SmoothMatrixOn U g)
    (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v) :
    ContinuousAt (inducedArea g P.curve P.screen.vectors) 0 := …
```

**theorem** `ChatgptAudit.Flow020.screen_curve_eventually_neighborhood` (proof elided · prova elidida)

```lean
theorem screen_curve_eventually_neighborhood (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v) :
    ∀ᶠ t in 𝓝[<] (0:ℝ), P.curve t∈P.neighborhood := …
```

**theorem** `ChatgptAudit.Flow020.screen_matter_continuous_at` (proof elided · prova elidida)

```lean
theorem screen_matter_continuous_at (U : Set Coordinate4) (hU : IsOpen U)
    (g T : TensorField4) (Gamma : ConnectionField4)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v)
    (t : ℝ) (ht : P.curve t∈P.neighborhood) (hc : ContinuousAt P.curve t) :
    ContinuousAt (fun s => tensorQuad (T (P.curve s)) (P.velocity (P.curve s))) t := …
```

**theorem** `ChatgptAudit.Flow020.screen_matter_continuous_zero` (proof elided · prova elidida)

```lean
theorem screen_matter_continuous_zero (U : Set Coordinate4) (hU : IsOpen U)
    (g T : TensorField4) (Gamma : ConnectionField4)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v) :
    ContinuousAt (fun s => tensorQuad (T (P.curve s)) (P.velocity (P.curve s))) 0 := …
```

**theorem** `ChatgptAudit.Flow020.screen_matter_continuous_past` (proof elided · prova elidida)

```lean
theorem screen_matter_continuous_past (U : Set Coordinate4) (hU : IsOpen U)
    (g T : TensorField4) (Gamma : ConnectionField4)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v) :
    ∀ᶠ t in 𝓝[<] (0:ℝ),
      ContinuousAt (fun s => tensorQuad (T (P.curve s)) (P.velocity (P.curve s))) t := …
```

**theorem** `ChatgptAudit.Flow020.area_quadratic_limit` (proof elided · prova elidida)

```lean
theorem area_quadratic_limit (theta area : ℝ → ℝ) (thetaPrime : ℝ)
    (htheta : HasDerivAt theta thetaPrime 0) (htheta0 : theta 0=0)
    (harea : ContinuousAt area 0)
    (hrate : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt area (theta t*area t) t) :
    Tendsto (fun t => (area t-area 0)/t^2) (𝓝[<] 0) (𝓝 (thetaPrime*area 0/2)) := …
```

**theorem** `ChatgptAudit.Flow020.screen_area_quadratic_limit` (proof elided · prova elidida)

```lean
theorem screen_area_quadratic_limit (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (hg : SmoothMatrixOn U g)
    (hG : SmoothConnectionOn U Gamma) (p v : Coordinate4)
    (P : EquilibriumScreenData U g Gamma p v)
    (ht : ∀ i j a, Gamma p i a j=Gamma p j a i) :
    Tendsto (fun t => (inducedArea g P.curve P.screen.vectors t-1)/t^2)
      (𝓝[<] 0) (𝓝 (-tensorQuad (coordinateRicci Gamma p) v/2)) := …
```

### `TGLExt.EquilibriumCongruenceControls` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EquilibriumCongruenceControls.lean)

**def** `ChatgptAudit.Flow019.controlNullCompanion`

```lean
def controlNullCompanion : Coordinate4 := ![-(1/2:ℝ),(1/2:ℝ),0,0]
```

**theorem** `ChatgptAudit.Flow019.control_companion_null` (proof elided · prova elidida)

```lean
theorem control_companion_null (x : Coordinate4) :
    tensorQuad (controlConformalMetric x) controlNullCompanion=0 := …
```

**theorem** `ChatgptAudit.Flow019.control_companion_pair` (proof elided · prova elidida)

```lean
theorem control_companion_pair :
    tensorPair (controlConformalMetric 0) horizonControlDirection controlNullCompanion= -1 := …
```

**theorem** `ChatgptAudit.Flow019.zero_gradient_differs_from_expanding_field` (proof elided · prova elidida)

```lean
theorem zero_gradient_differs_from_expanding_field (V : VectorField4)
    (hV : covariantVectorGradient controlConformalConnection V 0=0) :
    V≠expandingNullVelocity := …
```

**theorem** `ChatgptAudit.Flow019.flat_equilibrium_congruence_control` (proof elided · prova elidida)

```lean
theorem flat_equilibrium_congruence_control :
    ∃ N : Set Coordinate4, IsOpen N ∧ (0:Coordinate4)∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V 0=horizonControlDirection ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad eta4 (V x)=0) ∧
        EqOn (vectorAcceleration (frameLeviCivita (fun _ => 1) (fun _ => 1)) V)
          (fun _ => 0) N ∧
        covariantVectorGradient (frameLeviCivita (fun _ => 1) (fun _ => 1)) V 0=0 := …
```

**theorem** `ChatgptAudit.Flow019.curved_equilibrium_congruence_control` (proof elided · prova elidida)

```lean
theorem curved_equilibrium_congruence_control :
    (∃ N : Set Coordinate4, IsOpen N ∧ (0:Coordinate4)∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V 0=horizonControlDirection ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad (controlConformalMetric x) (V x)=0) ∧
        EqOn (vectorAcceleration controlConformalConnection V) (fun _ => 0) N ∧
        covariantVectorGradient controlConformalConnection V 0=0 ∧
        V≠expandingNullVelocity) ∧
    coordinateCurvature controlConformalConnection (0:Coordinate4) 1 2 1 2=1 := …
```

### `TGLExt.EquilibriumNullCongruence` · v320 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EquilibriumNullCongruence.lean)

**theorem** `ChatgptAudit.Flow019.local_equilibrium_congruence_from_seed` (proof elided · prova elidida)

```lean
theorem local_equilibrium_congruence_from_seed (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (hg : SmoothMatrixOn U g)
    (hG : SmoothConnectionOn U Gamma) (hm : MetricCompatibleOn U g Gamma)
    (W : VectorField4) (hW : ContDiffOn ℝ ∞ W U)
    (hn : ∀ x∈U, tensorQuad (g x) (W x)=0)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0) (hWp : W p=v)
    (hJ : HasFDerivAt W (connectionInitialJet Gamma p v) p) :
    ∃ N : Set Coordinate4, IsOpen N ∧ N⊆U ∧ p∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V p=v ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad (g x) (V x)=0) ∧
        EqOn (vectorAcceleration Gamma V) (fun _ => 0) N ∧
        covariantVectorGradient Gamma V p=0 := …
```

**theorem** `ChatgptAudit.Flow019.local_levi_civita_equilibrium_congruence` (proof elided · prova elidida)

```lean
theorem local_levi_civita_equilibrium_congruence (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0)
    (hn : tensorQuad (frameMetricField A p) v=0) :
    ∃ N : Set Coordinate4, IsOpen N ∧ N⊆U ∧ p∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V p=v ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad (frameMetricField A x) (V x)=0) ∧
        EqOn (vectorAcceleration (frameLeviCivita A B) V) (fun _ => 0) N ∧
        covariantVectorGradient (frameLeviCivita A B) V p=0 := …
```

### `TGLExt.EquilibriumScreenIntegration` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EquilibriumScreenIntegration.lean)

**structure** `ChatgptAudit.Flow019.EquilibriumScreenData`

```lean
structure EquilibriumScreenData (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (p v : Coordinate4) where
  neighborhood : Set Coordinate4
  neighborhood_open : IsOpen neighborhood
  neighborhood_subset : neighborhood⊆U
  point_mem : p∈neighborhood
  velocity : VectorField4
  velocity_smooth : SmoothVectorOn neighborhood velocity
  velocity_at_point : velocity p=v
  velocity_nonzero : ∀ x∈neighborhood, velocity x≠0
  velocity_null : ∀ x∈neighborhood, tensorQuad (g x) (velocity x)=0
  geodesic : EqOn (vectorAcceleration Gamma velocity) (fun _ => 0) neighborhood
  equilibrium_gradient : covariantVectorGradient Gamma velocity p=0
  curve : ℝ → Coordinate4
  curve_zero : curve 0=p
  curve_tangent : HasDerivAt curve v 0
  screen : GeometricScreenAlong g Gamma velocity curve
  screen_gram_zero : screenGram (g p) (screen.vectors 0)= -1
  area_rate : ∀ᶠ t in 𝓝[<] (0:ℝ),
    HasDerivAt (inducedArea g curve screen.vectors)
      (vectorExpansion Gamma velocity (curve t)*inducedArea g curve screen.vectors t) t
```

**def** `ChatgptAudit.Flow019.localEquilibriumScreen`

```lean
def localEquilibriumScreen (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0)
    (hn : tensorQuad (frameMetricField A p) v=0) :
    EquilibriumScreenData U (frameMetricField A) (frameLeviCivita A B) p v := …
```

**theorem** `ChatgptAudit.Flow019.equilibrium_screen_expansion_zero` (proof elided · prova elidida)

```lean
theorem equilibrium_screen_expansion_zero (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v) :
    vectorExpansion Gamma P.velocity p=0 := …
```

**theorem** `ChatgptAudit.Flow019.equilibrium_screen_optical_form_zero` (proof elided · prova elidida)

```lean
theorem equilibrium_screen_optical_form_zero (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v) :
    (P.screen.vectors 0)ᵀ*g p*covariantVectorGradient Gamma P.velocity p*P.screen.vectors 0=0 := …
```

**theorem** `ChatgptAudit.Flow019.equilibrium_screen_area_initial` (proof elided · prova elidida)

```lean
theorem equilibrium_screen_area_initial (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v) :
    inducedArea g P.curve P.screen.vectors 0=1 := …
```

**theorem** `ChatgptAudit.Flow019.equilibrium_screen_focusing` (proof elided · prova elidida)

```lean
theorem equilibrium_screen_focusing (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (p v : Coordinate4) (P : EquilibriumScreenData U g Gamma p v)
    (ht : ∀ i j a, Gamma p i a j=Gamma p j a i) :
    HasDerivAt (fun t => vectorExpansion Gamma P.velocity (P.curve t))
      (-tensorQuad (coordinateRicci Gamma p) v) 0 := …
```

**theorem** `ChatgptAudit.Flow019.local_equilibrium_screen_with_focusing` (proof elided · prova elidida)

```lean
theorem local_equilibrium_screen_with_focusing (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0)
    (hn : tensorQuad (frameMetricField A p) v=0) :
    ∃ P : EquilibriumScreenData U (frameMetricField A) (frameLeviCivita A B) p v,
      vectorExpansion (frameLeviCivita A B) P.velocity p=0 ∧
      inducedArea (frameMetricField A) P.curve P.screen.vectors 0=1 ∧
      HasDerivAt (fun t => vectorExpansion (frameLeviCivita A B) P.velocity (P.curve t))
        (-tensorQuad (coordinateRicci (frameLeviCivita A B) p) v) 0 := …
```

### `TGLExt.ExpectationBimodule` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationBimodule.lean)

**theorem** `ChatgptAudit.left_preserves_level` (proof elided · prova elidida)

```lean
theorem left_preserves_level {N : ℕ} (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    {v : TowerHilbert P} (hv : v ∈ levelSpace P N) :
    towerPi P a v ∈ levelSpace P N := …
```

**theorem** `ChatgptAudit.right_preserves_level` (proof elided · prova elidida)

```lean
theorem right_preserves_level {N : ℕ} (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    {v : TowerHilbert P} (hv : v ∈ levelSpace P N) :
    rTowerPi P a v ∈ levelSpace P N := …
```

**theorem** `ChatgptAudit.project_commutes_reducing` (proof elided · prova elidida)

```lean
theorem project_commutes_reducing (N : ℕ)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hT : ∀ v ∈ levelSpace P N, T v ∈ levelSpace P N)
    (hstar : ∀ v ∈ levelSpace P N, T.adjoint v ∈ levelSpace P N)
    (x : TowerHilbert P) : levelProject P N (T x) = T (levelProject P N x) := …
```

**theorem** `ChatgptAudit.project_left` (proof elided · prova elidida)

```lean
theorem project_left (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (x : TowerHilbert P) : levelProject P N (towerPi P a x) =
      towerPi P a (levelProject P N x) := …
```

**theorem** `ChatgptAudit.project_right` (proof elided · prova elidida)

```lean
theorem project_right (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (x : TowerHilbert P) : levelProject P N (rTowerPi P a x) =
      rTowerPi P a (levelProject P N x) := …
```

**theorem** `ChatgptAudit.factor_right_apply` (proof elided · prova elidida)

```lean
theorem factor_right_apply {x : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hx : x ∈ theFactorObject P) {N : ℕ}
    (b : Matrix (chainIdx N) (chainIdx N) ℂ) (v : TowerHilbert P) :
    x (rTowerPi P b v) = rTowerPi P b (x v) := …
```

**theorem** `ChatgptAudit.expectation_compression` (proof elided · prova elidida)

```lean
theorem expectation_compression (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) {v : TowerHilbert P} (hv : v ∈ levelSpace P N) :
    towerExpectation P N x v = levelProject P N (x v) := …
```

**theorem** `ChatgptAudit.expectation_bimodular` (proof elided · prova elidida)

```lean
theorem expectation_bimodular (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P) :
    towerExpectation P N (towerPi P a * x * towerPi P b) =
      towerPi P a * towerExpectation P N x * towerPi P b := …
```

### `TGLExt.ExpectationBounded` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationBounded.lean)

**def** `ChatgptAudit.levelRepresent`

```lean
def levelRepresent (P : SiteProfile) (N : ℕ) :
    levelSpace P N →ₗ[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) where …
```

**def** `ChatgptAudit.expectationCLM`

```lean
def expectationCLM (P : SiteProfile) (N : ℕ) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) →L[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) where
  toLinearMap := expectationLinear P N
  cont := by
    have heval : Continuous (fun x : TowerHilbert P →L[ℂ] TowerHilbert P => x (hOmega P)) := by
      fun_prop
    exact (levelRepresent P N).continuous_of_finiteDimensional.comp
      ((levelSpace P N).orthogonalProjectionOnto.continuous.comp heval)
```

**theorem** `ChatgptAudit.expectation_bounded` (proof elided · prova elidida)

```lean
theorem expectation_bounded (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    ‖towerExpectation P N x‖ ≤ ‖expectationCLM P N‖ * ‖x‖ := …
```

### `TGLExt.ExpectationContractGap` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationContractGap.lean)

**theorem** `ChatgptAudit.offdiagonal_not_centralizer` (proof elided · prova elidida)

```lean
theorem offdiagonal_not_centralizer (h : P.w 0 ≠ 1/2) :
    towerPi P (N := 0) (Matrix.single (0 : Fin 2) 1 (1 : ℂ)) ∉ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.expectation_not_imported_into` (proof elided · prova elidida)

```lean
theorem expectation_not_imported_into (h : P.w 0 ≠ 1/2) (N : ℕ) :
    ¬ (∀ x ∈ theFactorObject P, towerExpectation P N x ∈ omegaCentralizer P) := …
```

**theorem** `ChatgptAudit.expectation_not_imported_contract` (proof elided · prova elidida)

```lean
theorem expectation_not_imported_contract (h : P.w 0 ≠ 1/2) (N : ℕ) :
    ¬ ∃ I : ExpectationInput P, ∀ x ∈ theFactorObject P, I.E x = towerExpectation P N x := …
```

### `TGLExt.ExpectationPositive` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationPositive.lean)

**theorem** `ChatgptAudit.towerPi_injective` (proof elided · prova elidida)

```lean
theorem towerPi_injective (P : SiteProfile) (N : ℕ) :
    Function.Injective (fun a : Matrix (chainIdx N) (chainIdx N) ℂ => towerPi P a) := …
```

**theorem** `ChatgptAudit.expectation_star` (proof elided · prova elidida)

```lean
theorem expectation_star (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) :
    towerExpectation P N (star x) = star (towerExpectation P N x) := …
```

**theorem** `ChatgptAudit.expectationMatrix_hermitian` (proof elided · prova elidida)

```lean
theorem expectationMatrix_hermitian (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) (hsa : IsSelfAdjoint x) :
    (expectationMatrix P N x).IsHermitian := …
```

**theorem** `ChatgptAudit.expectation_local_nonneg` (proof elided · prova elidida)

```lean
theorem expectation_local_nonneg (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) (hpos : x.IsPositive)
    (b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    0 ≤ tInner P N b (expectationMatrix P N x * b) := …
```

**def** `ChatgptAudit.repeatedColumn`

```lean
def repeatedColumn (N : ℕ) (v : chainIdx N → ℂ) : Matrix (chainIdx N) (chainIdx N) ℂ :=
  fun i _ => v i
```

**theorem** `ChatgptAudit.repeated_column_inner` (proof elided · prova elidida)

```lean
theorem repeated_column_inner (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (v : chainIdx N → ℂ) :
    tInner P N (repeatedColumn N v) (a * repeatedColumn N v) = star v ⬝ᵥ (a *ᵥ v) := …
```

**theorem** `ChatgptAudit.expectationMatrix_positive` (proof elided · prova elidida)

```lean
theorem expectationMatrix_positive (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) (hpos : x.IsPositive) :
    (expectationMatrix P N x).PosSemidef := …
```

**theorem** `ChatgptAudit.expectation_positive` (proof elided · prova elidida)

```lean
theorem expectation_positive (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) (hpos : 0 ≤ x) : 0 ≤ towerExpectation P N x := …
```

### `TGLExt.ExpectationProjection` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationProjection.lean)

**theorem** `ChatgptAudit.level_inner_ext` (proof elided · prova elidida)

```lean
theorem level_inner_ext {N : ℕ} {x y : TowerHilbert P}
    (hx : x ∈ levelSpace P N) (hy : y ∈ levelSpace P N)
    (h : ∀ b ∈ levelSpace P N, inner ℂ b x = inner ℂ b y) : x = y := …
```

**theorem** `ChatgptAudit.project_nested` (proof elided · prova elidida)

```lean
theorem project_nested (M N : ℕ) (x : TowerHilbert P) :
    levelProject P M (levelProject P N x) = levelProject P (min M N) x := …
```

**theorem** `ChatgptAudit.expectation_tower` (proof elided · prova elidida)

```lean
theorem expectation_tower (M N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P M (towerExpectation P N x) = towerExpectation P (min M N) x := …
```

**theorem** `ChatgptAudit.flow_preserves_level` (proof elided · prova elidida)

```lean
theorem flow_preserves_level (t : ℝ) {N : ℕ} {v : TowerHilbert P}
    (hv : v ∈ levelSpace P N) : modularFlow P t v ∈ levelSpace P N := …
```

**theorem** `ChatgptAudit.flow_inner_transport` (proof elided · prova elidida)

```lean
theorem flow_inner_transport (t : ℝ) (b x : TowerHilbert P) :
    inner ℂ b (modularFlow P t x) = inner ℂ (modularFlow P (-t) b) x := …
```

**theorem** `ChatgptAudit.project_flow_commutes` (proof elided · prova elidida)

```lean
theorem project_flow_commutes (t : ℝ) (N : ℕ) (x : TowerHilbert P) :
    levelProject P N (modularFlow P t x) = modularFlow P t (levelProject P N x) := …
```

**theorem** `ChatgptAudit.expectation_flow_commutes` (proof elided · prova elidida)

```lean
theorem expectation_flow_commutes (t : ℝ) (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    modularConjugation P t (towerExpectation P N x) =
      towerExpectation P N (modularConjugation P t x) := …
```

**theorem** `ChatgptAudit.expectation_omega_limit` (proof elided · prova elidida)

```lean
theorem expectation_omega_limit (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    Filter.Tendsto (fun N => towerExpectation P N x (hOmega P)) Filter.atTop
      (nhds (x (hOmega P))) := …
```

### `TGLExt.ExpectationSlice` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationSlice.lean)

**def** `ChatgptAudit.weightedStepSlice`

```lean
def weightedStepSlice (P : SiteProfile) (N : ℕ)
    (x : Matrix (chainIdx (N+1)) (chainIdx (N+1)) ℂ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  fun i j => ∑ r : Fin 2, (siteW (P.w (N+1)) r : ℂ) * x (i,r) (j,r)
```

**theorem** `ChatgptAudit.weightedStepSlice_pairing` (proof elided · prova elidida)

```lean
theorem weightedStepSlice_pairing (N : ℕ)
    (b : Matrix (chainIdx N) (chainIdx N) ℂ)
    (x : Matrix (chainIdx (N+1)) (chainIdx (N+1)) ℂ) :
    tInner P (N+1) (towerStep b) x = tInner P N b (weightedStepSlice P N x) := …
```

**theorem** `ChatgptAudit.expectation_step_slice` (proof elided · prova elidida)

```lean
theorem expectation_step_slice (N : ℕ)
    (x : Matrix (chainIdx (N+1)) (chainIdx (N+1)) ℂ) :
    towerExpectation P N (towerPi P x) = towerPi P (weightedStepSlice P N x) := …
```

### `TGLExt.FiniteEntropyAlgebra` · v320 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteEntropyAlgebra.lean)

**def** `ChatgptAudit.entropyAtom`

```lean
def entropyAtom (x : ℝ) : ℝ := -(x*Real.log x)
```

**def** `ChatgptAudit.finiteEntropy`

```lean
def finiteEntropy (p : ι → ℝ) : ℝ := ∑ i, entropyAtom (p i)
```

**def** `ChatgptAudit.productWeights`

```lean
def productWeights (p : ι → ℝ) (q : κ → ℝ) : ι × κ → ℝ := fun x => p x.1*q x.2
```

**def** `ChatgptAudit.leftMarginal`

```lean
def leftMarginal (w : ι × κ → ℝ) : ι → ℝ := fun i => ∑ j, w (i,j)
```

**def** `ChatgptAudit.rightMarginal`

```lean
def rightMarginal (w : ι × κ → ℝ) : κ → ℝ := fun j => ∑ i, w (i,j)
```

**def** `ChatgptAudit.diagonalMutualInformation`

```lean
def diagonalMutualInformation (w : ι × κ → ℝ) : ℝ :=
  finiteEntropy (leftMarginal w)+finiteEntropy (rightMarginal w)-finiteEntropy w
```

**def** `ChatgptAudit.diagonalModularGenerator`

```lean
def diagonalModularGenerator [DecidableEq ι] (p : ι → ℝ) : Matrix ι ι ℂ :=
  Matrix.diagonal (fun i => ((-Real.log (p i) : ℝ) : ℂ))
```

**theorem** `ChatgptAudit.entropyAtom_zero` (proof elided · prova elidida)

```lean
theorem entropyAtom_zero : entropyAtom 0=0 := …
```

**theorem** `ChatgptAudit.entropyAtom_one` (proof elided · prova elidida)

```lean
theorem entropyAtom_one : entropyAtom 1=0 := …
```

**theorem** `ChatgptAudit.entropyAtom_mul` (proof elided · prova elidida)

```lean
theorem entropyAtom_mul (x y : ℝ) :
    entropyAtom (x*y)=y*entropyAtom x+x*entropyAtom y := …
```

**theorem** `ChatgptAudit.finiteEntropy_neg_sum` (proof elided · prova elidida)

```lean
theorem finiteEntropy_neg_sum (p : ι → ℝ) :
    finiteEntropy p= -(∑ i, p i*Real.log (p i)) := …
```

**theorem** `ChatgptAudit.product_weights_sum` (proof elided · prova elidida)

```lean
theorem product_weights_sum (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∑ i, p i=1) (hq : ∑ j, q j=1) :
    ∑ x, productWeights p q x=1 := …
```

**theorem** `ChatgptAudit.finiteEntropy_product` (proof elided · prova elidida)

```lean
theorem finiteEntropy_product (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∑ i, p i=1) (hq : ∑ j, q j=1) :
    finiteEntropy (productWeights p q)=finiteEntropy p+finiteEntropy q := …
```

**theorem** `ChatgptAudit.product_left_marginal` (proof elided · prova elidida)

```lean
theorem product_left_marginal (p : ι → ℝ) (q : κ → ℝ) (hq : ∑ j, q j=1) :
    leftMarginal (productWeights p q)=p := …
```

**theorem** `ChatgptAudit.product_right_marginal` (proof elided · prova elidida)

```lean
theorem product_right_marginal (p : ι → ℝ) (q : κ → ℝ) (hp : ∑ i, p i=1) :
    rightMarginal (productWeights p q)=q := …
```

**theorem** `ChatgptAudit.product_mutual_information_zero` (proof elided · prova elidida)

```lean
theorem product_mutual_information_zero (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∑ i, p i=1) (hq : ∑ j, q j=1) :
    diagonalMutualInformation (productWeights p q)=0 := …
```

**theorem** `ChatgptAudit.site_entropy_binary` (proof elided · prova elidida)

```lean
theorem site_entropy_binary (p : ℝ) :
    finiteEntropy (siteW p)=Real.binEntropy p := …
```

**theorem** `ChatgptAudit.entropy_diagonal_modular_expectation` (proof elided · prova elidida)

```lean
theorem entropy_diagonal_modular_expectation [DecidableEq ι] (p : ι → ℝ) :
    (finiteEntropy p : ℂ)=∑ i, (p i : ℂ)*diagonalModularGenerator p i i := …
```

**theorem** `ChatgptAudit.finite_entropy_first_law` (proof elided · prova elidida)

```lean
theorem finite_entropy_first_law (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∑ i, q i=0) :
    HasDerivAt (fun e : ℝ => finiteEntropy (fun i => p i+e*q i))
      (∑ i, q i*(-Real.log (p i))) 0 := …
```

### `TGLExt.FlowDifferentiability` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FlowDifferentiability.lean)

**theorem** `ChatgptAudit.Flow016.taylor_remainder_eventually` (proof elided · prova elidida)

```lean
theorem taylor_remainder_eventually (f : E → E) (x : E)
    (hf : ContDiffAt ℝ ∞ f x) (epsilon : ℝ) (hepsilon : 0 < epsilon) :
    ∀ᶠ z : E × E in 𝓝 (x,x),
      ‖firstOrderRemainder f z.2 z.1‖ ≤ epsilon*‖z.1-z.2‖ := …
```

**theorem** `ChatgptAudit.Flow016.flow_taylor_uniform` (proof elided · prova elidida)

```lean
theorem flow_taylor_uniform (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (r : E) (hr : r∈Metric.ball p F.radius) (a b : ℝ)
    (hab : Icc a b ⊆ Ioo (-F.radius) F.radius) (epsilon : ℝ) (hepsilon : 0 < epsilon) :
    ∀ᶠ q in 𝓝 r, ∀ s∈Icc a b,
      ‖firstOrderRemainder f (flowSolution F r s) (flowSolution F q s)‖ ≤
        epsilon*‖flowSolution F q s-flowSolution F r s‖ := …
```

**theorem** `ChatgptAudit.Flow016.flow_derivative_norm_bounded` (proof elided · prova elidida)

```lean
theorem flow_derivative_norm_bounded (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (r : E) (hr : r∈Metric.ball p F.radius) (a b : ℝ)
    (hab : Icc a b ⊆ Ioo (-F.radius) F.radius) :
    ∃ M : ℝ, ∀ s∈Icc a b, ‖fderiv ℝ f (flowSolution F r s)‖ ≤ M := …
```

**theorem** `ChatgptAudit.Flow016.flow_initial_hasFDerivAt_nonnegative` (proof elided · prova elidida)

```lean
theorem flow_initial_hasFDerivAt_nonnegative (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (r : E) (hr : r∈Metric.ball p F.radius) (T : ℝ) (hT : 0 ≤ T) (hTr : T < F.radius) :
    HasFDerivAt (fun q => flowSolution F q T) (flowVariation F r T) r := …
```

**theorem** `ChatgptAudit.Flow016.flow_remainder_normalized_bound_nonpositive` (proof elided · prova elidida)

```lean
theorem flow_remainder_normalized_bound_nonpositive (q r : E)
    (hq : q∈Metric.ball p F.radius) (hr : r∈Metric.ball p F.radius)
    (T M epsilon : ℝ) (hT : T ≤ 0) (hTl : -F.radius < T) (hepsilon : 0 ≤ epsilon)
    (hM : ∀ s∈Icc T 0, ‖fderiv ℝ f (flowSolution F r s)‖ ≤ M)
    (hTaylor : ∀ s∈Icc T 0,
      ‖firstOrderRemainder f (flowSolution F r s) (flowSolution F q s)‖ ≤
        epsilon*‖flowSolution F q s-flowSolution F r s‖) :
    ‖flowRemainder F q r T‖ ≤ epsilon*(F.constant*gronwallBound 0 M 1 (-T))*‖q-r‖ := …
```

**theorem** `ChatgptAudit.Flow016.flow_initial_hasFDerivAt_nonpositive` (proof elided · prova elidida)

```lean
theorem flow_initial_hasFDerivAt_nonpositive (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (r : E) (hr : r∈Metric.ball p F.radius) (T : ℝ) (hT : T ≤ 0) (hTl : -F.radius < T) :
    HasFDerivAt (fun q => flowSolution F q T) (flowVariation F r T) r := …
```

**theorem** `ChatgptAudit.Flow016.flow_initial_hasFDerivAt` (proof elided · prova elidida)

```lean
theorem flow_initial_hasFDerivAt (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (r : E) (hr : r∈Metric.ball p F.radius) (T : ℝ) (hT : T∈Ioo (-F.radius) F.radius) :
    HasFDerivAt (fun q => flowSolution F q T) (flowVariation F r T) r := …
```

### `TGLExt.FlowDifferentiabilityControls` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FlowDifferentiabilityControls.lean)

**theorem** `ChatgptAudit.Flow016.linear_taylor_remainder_zero` (proof elided · prova elidida)

```lean
theorem linear_taylor_remainder_zero (L : E →L[ℝ] E) (x y : E) :
    firstOrderRemainder (L : E → E) x y=0 := …
```

**theorem** `ChatgptAudit.Flow016.zero_field_flow_constant` (proof elided · prova elidida)

```lean
theorem zero_field_flow_constant {p : E}
    (V : LipschitzLocalFlow (variationalField (fun _ : E => 0)) (variationalDomain univ)
      (p,ContinuousLinearMap.id ℝ E))
    (q : E) (hq : q∈Metric.ball p V.radius) (t : ℝ) (ht : t∈Ioo (-V.radius) V.radius) :
    flowSolution V q t=q := …
```

**theorem** `ChatgptAudit.Flow016.zero_field_variation_identity` (proof elided · prova elidida)

```lean
theorem zero_field_variation_identity {p : E}
    (V : LipschitzLocalFlow (variationalField (fun _ : E => 0)) (variationalDomain univ)
      (p,ContinuousLinearMap.id ℝ E))
    (q : E) (hq : q∈Metric.ball p V.radius) (t : ℝ) (ht : t∈Ioo (-V.radius) V.radius) :
    flowVariation V q t=ContinuousLinearMap.id ℝ E := …
```

**def** `ChatgptAudit.Flow016.flatPhaseDerivative`

```lean
def flatPhaseDerivative (t : ℝ) : Phase4 →L[ℝ] Phase4 :=
  ((ContinuousLinearMap.fst ℝ Coordinate4 Coordinate4)+
      t • (ContinuousLinearMap.snd ℝ Coordinate4 Coordinate4)).prod
    (ContinuousLinearMap.snd ℝ Coordinate4 Coordinate4)
```

**theorem** `ChatgptAudit.Flow016.flat_geodesic_initial_derivative` (proof elided · prova elidida)

```lean
theorem flat_geodesic_initial_derivative (p : Phase4)
    (V : LocalPhaseFlow (geodesicSpray (fun _ => 0)) (regularPhaseDomain univ) p)
    (q : Phase4) (hq : q∈Metric.ball p V.radius) (t : ℝ) (ht : t∈Ioo (-V.radius) V.radius) :
    HasFDerivAt (fun r => V.flow (r,t)) (flatPhaseDerivative t) q := …
```

**theorem** `ChatgptAudit.Flow016.flat_variation_block` (proof elided · prova elidida)

```lean
theorem flat_variation_block (p : Phase4)
    (V : LipschitzLocalFlow (variationalField (geodesicSpray (fun _ => 0)))
      (variationalDomain (regularPhaseDomain univ)) (p,ContinuousLinearMap.id ℝ Phase4))
    (q : Phase4) (hq : q∈Metric.ball p V.radius) (t : ℝ) (ht : t∈Ioo (-V.radius) V.radius) :
    flowVariation V q t=flatPhaseDerivative t := …
```

**theorem** `ChatgptAudit.Flow016.flat_variation_on_perturbation` (proof elided · prova elidida)

```lean
theorem flat_variation_on_perturbation (p : Phase4)
    (V : LipschitzLocalFlow (variationalField (geodesicSpray (fun _ => 0)))
      (variationalDomain (regularPhaseDomain univ)) (p,ContinuousLinearMap.id ℝ Phase4))
    (q : Phase4) (hq : q∈Metric.ball p V.radius) (t : ℝ) (ht : t∈Ioo (-V.radius) V.radius)
    (h : Phase4) :
    flowVariation V q t h=(h.1+t • h.2,h.2) := …
```

**theorem** `ChatgptAudit.Flow016.curved_c1_null_flow_control` (proof elided · prova elidida)

```lean
theorem curved_c1_null_flow_control :
    ∃ V : LocalPhaseFlow (geodesicSpray controlConformalConnection) (regularPhaseDomain univ)
      (0,horizonControlDirection),
      ContDiffOn ℝ 1 V.flow
        (Metric.ball (0,horizonControlDirection) V.radius ×ˢ Ioo (-V.radius) V.radius) ∧
      (∀ t∈Ioo (-V.radius) V.radius,
        tensorQuad (controlConformalMetric (V.flow ((0,horizonControlDirection),t)).1)
          (V.flow ((0,horizonControlDirection),t)).2=0) ∧
      HasDerivAt (fun t => (V.flow ((0,horizonControlDirection),t)).2)
        ((-2:ℝ) • horizonControlDirection) 0 := …
```

### `TGLExt.FlowGermUniqueness` · v320 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FlowGermUniqueness.lean)

**theorem** `ChatgptAudit.Flow017.flow_germ_eq_at_initial` (proof elided · prova elidida)

```lean
theorem flow_germ_eq_at_initial
    (F : LipschitzLocalFlow f Q p) (G : LipschitzLocalFlow f R r)
    (q : E) (hqF : q∈Metric.ball p F.radius) (hqG : q∈Metric.ball r G.radius)
    (hf : ContDiffAt ℝ 1 f q) :
    F.flow =ᶠ[𝓝 (q,(0:ℝ))] G.flow := …
```

### `TGLExt.FlowLinearizationError` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FlowLinearizationError.lean)

**def** `ChatgptAudit.Flow016.firstOrderRemainder`

```lean
def firstOrderRemainder (f : E → E) (x y : E) : E :=
  f y-f x-fderiv ℝ f x (y-x)
```

**def** `ChatgptAudit.Flow016.flowRemainder`

```lean
def flowRemainder {f : E → E} {Q : Set E} {p : E}
    (F : LipschitzLocalFlow (variationalField f) (variationalDomain Q) (p,ContinuousLinearMap.id ℝ E))
    (q r : E) (t : ℝ) : E :=
  flowSolution F q t-flowSolution F r t-flowVariation F r t (q-r)
```

**theorem** `ChatgptAudit.Flow016.flow_remainder_initial` (proof elided · prova elidida)

```lean
theorem flow_remainder_initial (q r : E)
    (hq : q∈Metric.ball p F.radius) (hr : r∈Metric.ball p F.radius) :
    flowRemainder F q r 0=0 := …
```

**theorem** `ChatgptAudit.Flow016.flow_remainder_derivative` (proof elided · prova elidida)

```lean
theorem flow_remainder_derivative (q r : E)
    (hq : q∈Metric.ball p F.radius) (hr : r∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    HasDerivAt (flowRemainder F q r)
      (fderiv ℝ f (flowSolution F r t) (flowRemainder F q r t)+
        firstOrderRemainder f (flowSolution F r t) (flowSolution F q t)) t := …
```

**theorem** `ChatgptAudit.Flow016.flow_remainder_gronwall` (proof elided · prova elidida)

```lean
theorem flow_remainder_gronwall (q r : E)
    (hq : q∈Metric.ball p F.radius) (hr : r∈Metric.ball p F.radius)
    (T M epsilon : ℝ) (hT : 0 ≤ T) (hTr : T < F.radius) (hepsilon : 0 ≤ epsilon)
    (hM : ∀ s∈Icc 0 T, ‖fderiv ℝ f (flowSolution F r s)‖ ≤ M)
    (hTaylor : ∀ s∈Icc 0 T,
      ‖firstOrderRemainder f (flowSolution F r s) (flowSolution F q s)‖ ≤
        epsilon*‖flowSolution F q s-flowSolution F r s‖) :
    ∀ t∈Icc 0 T, ‖flowRemainder F q r t‖ ≤
      gronwallBound 0 M (epsilon*F.constant*‖q-r‖) t := …
```

**theorem** `ChatgptAudit.Flow016.gronwall_zero_scaling` (proof elided · prova elidida)

```lean
theorem gronwall_zero_scaling (M a b t : ℝ) :
    gronwallBound 0 M (a*b) t=a*gronwallBound 0 M b t := …
```

**theorem** `ChatgptAudit.Flow016.flow_remainder_normalized_bound` (proof elided · prova elidida)

```lean
theorem flow_remainder_normalized_bound (q r : E)
    (hq : q∈Metric.ball p F.radius) (hr : r∈Metric.ball p F.radius)
    (T M epsilon : ℝ) (hT : 0 ≤ T) (hTr : T < F.radius) (hepsilon : 0 ≤ epsilon)
    (hM : ∀ s∈Icc 0 T, ‖fderiv ℝ f (flowSolution F r s)‖ ≤ M)
    (hTaylor : ∀ s∈Icc 0 T,
      ‖firstOrderRemainder f (flowSolution F r s) (flowSolution F q s)‖ ≤
        epsilon*‖flowSolution F q s-flowSolution F r s‖) :
    ∀ t∈Icc 0 T, ‖flowRemainder F q r t‖ ≤
      epsilon*(F.constant*gronwallBound 0 M 1 t)*‖q-r‖ := …
```

### `TGLExt.FlowRegularityInduction` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FlowRegularityInduction.lean)

**def** `ChatgptAudit.Flow017.projectedVariationalFlow`

```lean
def projectedVariationalFlow
    (V : LipschitzLocalFlow (variationalField f) (variationalDomain Q)
      (p,ContinuousLinearMap.id ℝ E)) : LipschitzLocalFlow f Q p where
  radius := V.radius
  radius_positive := V.radius_positive
  constant := V.constant
  flow := fun z => flowSolution V z.1 z.2
  initial := flow_solution_initial V
  derivative := flow_solution_derivative V
  stays := flow_solution_stays V
  continuous := fun z hz =>
    (solution_and_variation_continuous V z.1 hz.1 z.2 hz.2).fst.continuousWithinAt
  lipschitz := by
    intro t ht
    apply LipschitzOnWith.of_dist_le_mul
    intro q hq r hr
    simpa only [dist_eq_norm] using flow_solution_distance_bound V q r hq hr t ht
```

**theorem** `ChatgptAudit.Flow017.variational_projection_contDiffAt` (proof elided · prova elidida)

```lean
theorem variational_projection_contDiffAt
    (V : LipschitzLocalFlow (variationalField f) (variationalDomain Q)
      (p,ContinuousLinearMap.id ℝ E)) (n : ℕ)
    (hV : ContDiffAt ℝ n V.flow ((p,ContinuousLinearMap.id ℝ E),(0:ℝ))) :
    ContDiffAt ℝ n (fun z : E × ℝ => flowSolution V z.1 z.2) (p,(0:ℝ)) ∧
    ContDiffAt ℝ n (fun z : E × ℝ => flowVariation V z.1 z.2) (p,(0:ℝ)) := …
```

**theorem** `ChatgptAudit.Flow017.variational_regular_flow_successor` (proof elided · prova elidida)

```lean
theorem variational_regular_flow_successor
    (V : LipschitzLocalFlow (variationalField f) (variationalDomain Q)
      (p,ContinuousLinearMap.id ℝ E)) (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (hp : p∈Q) (n : ℕ)
    (hV : ContDiffAt ℝ n V.flow ((p,ContinuousLinearMap.id ℝ E),(0:ℝ))) :
    ContDiffAt ℝ (n+1) (projectedVariationalFlow V).flow (p,(0:ℝ)) := …
```

**theorem** `ChatgptAudit.Flow017.exists_finite_regular_flow` (proof elided · prova elidida)

```lean
theorem exists_finite_regular_flow (n : ℕ) :
    ∀ (E : Type u) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E],
      ∀ (Q : Set E) (_ : IsOpen Q) (f : E → E) (_ : ContDiffOn ℝ ∞ f Q)
        (p : E), p∈Q →
        ∃ F : LipschitzLocalFlow f Q p, ContDiffAt ℝ n F.flow (p,(0:ℝ)) := …
```

### `TGLExt.FlowSmoothGerm` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FlowSmoothGerm.lean)

**theorem** `ChatgptAudit.Flow017.flow_finite_regular_at_initial` (proof elided · prova elidida)

```lean
theorem flow_finite_regular_at_initial (F : LipschitzLocalFlow f Q p)
    (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (q : E) (hq : q∈Metric.ball p F.radius) (n : ℕ) :
    ContDiffAt ℝ n F.flow (q,(0:ℝ)) := …
```

**theorem** `ChatgptAudit.Flow017.flow_smooth_at_initial` (proof elided · prova elidida)

```lean
theorem flow_smooth_at_initial (F : LipschitzLocalFlow f Q p)
    (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (q : E) (hq : q∈Metric.ball p F.radius) :
    ContDiffAt ℝ ∞ F.flow (q,(0:ℝ)) := …
```

**theorem** `ChatgptAudit.Flow017.flow_finite_regular_times_open` (proof elided · prova elidida)

```lean
theorem flow_finite_regular_times_open (F : E × ℝ → E) (q : E) (n : ℕ) :
    IsOpen {t : ℝ | ContDiffAt ℝ n F (q,t)} := …
```

### `TGLExt.FlowTimePropagation` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FlowTimePropagation.lean)

**theorem** `ChatgptAudit.Flow017.eventually_flow_time_box` (proof elided · prova elidida)

```lean
theorem eventually_flow_time_box (q : E) (T : ℝ) (P : E → ℝ → ℝ → Prop)
    (hP : ∀ᶠ z : (E × ℝ) × ℝ in 𝓝 ((q,T),T), P z.1.1 z.1.2 z.2) :
    ∃ radius > (0:ℝ), ∀ a∈Metric.ball q radius,
      ∀ b∈Ioo (T-radius) (T+radius), ∀ c∈Ioo (T-radius) (T+radius), P a b c := …
```

**theorem** `ChatgptAudit.Flow017.flow_finite_regular_nearby_transfer` (proof elided · prova elidida)

```lean
theorem flow_finite_regular_nearby_transfer (F : LipschitzLocalFlow f Q p)
    (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (q : E) (hq : q∈Metric.ball p F.radius) (T : ℝ) (hT : T∈Ioo (-F.radius) F.radius) (n : ℕ) :
    ∃ radius > (0:ℝ), ∀ t₀∈Ioo (T-radius) (T+radius),
      ContDiffAt ℝ n F.flow (q,t₀) → ContDiffAt ℝ n F.flow (q,T) := …
```

**theorem** `ChatgptAudit.Flow017.flow_finite_regular_on_domain` (proof elided · prova elidida)

```lean
theorem flow_finite_regular_on_domain (F : LipschitzLocalFlow f Q p)
    (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q) (n : ℕ) :
    ContDiffOn ℝ n F.flow (Metric.ball p F.radius ×ˢ Ioo (-F.radius) F.radius) := …
```

**theorem** `ChatgptAudit.Flow017.flow_smooth_on_domain` (proof elided · prova elidida)

```lean
theorem flow_smooth_on_domain (F : LipschitzLocalFlow f Q p)
    (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q) :
    ContDiffOn ℝ ∞ F.flow (Metric.ball p F.radius ×ˢ Ioo (-F.radius) F.radius) := …
```

### `TGLExt.GeneralNullCone` · v320 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralNullCone.lean)

**def** `ChatgptAudit.symmetricForm4`

> Dez componentes independentes de um tensor simétrico num referencial lorentziano.
>     A dimensão e a assinatura são hipóteses explícitas, não reconstruídas aqui.

```lean
def symmetricForm4 (a b c d e f g h i j t x y z : ℝ) : ℝ :=
  a*t^2 + b*x^2 + c*y^2 + d*z^2 +
    2*(e*t*x + f*t*y + g*t*z + h*x*y + i*x*z + j*y*z)
```

**theorem** `ChatgptAudit.general_null_cone_rigidity` (proof elided · prova elidida)

> Anular o cone nulo inteiro força proporcionalidade à forma de Minkowski,
>     sem restringir as componentes a um ansatz de métrica.

```lean
theorem general_null_cone_rigidity (a b c d e f g h i j : ℝ)
    (hc : ∀ t x y z : ℝ, t^2 = x^2 + y^2 + z^2 →
      symmetricForm4 a b c d e f g h i j t x y z = 0) :
    ∀ t x y z : ℝ,
      symmetricForm4 a b c d e f g h i j t x y z =
        a * (t^2 - x^2 - y^2 - z^2) := …
```

### `TGLExt.GeneralTensorReconstruction` · v320 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralTensorReconstruction.lean)

**theorem** `ChatgptAudit.conserved_null_tensor_is_constant_metric_multiple` (proof elided · prova elidida)

```lean
theorem conserved_null_tensor_is_constant_metric_multiple
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (E D A : TensorField4)
    (hED : ∀ x∈U, E x*D x=1) (hDE : ∀ x∈U, D x*E x=1)
    (hE : ∀ i j, DifferentiableOn ℝ (fun x => E x i j) U)
    (hD : ∀ i j, DifferentiableOn ℝ (fun x => D x i j) U)
    (hA : ∀ i j, DifferentiableOn ℝ (fun x => A x i j) U)
    (hs : ∀ x∈U, (A x)ᵀ=A x)
    (hn : ∀ x∈U, ∀ v, tensorQuad (frameMetricField E x) v=0 → tensorQuad (A x) v=0)
    (hd : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField D)
      (leviCivitaField (frameMetricField E) (inverseFrameMetricField D)) A x j=0) :
    ∃ c : ℝ, ∀ x∈U, A x=c • frameMetricField E x := …
```

**theorem** `ChatgptAudit.conserved_null_balance_has_constant_term` (proof elided · prova elidida)

```lean
theorem conserved_null_balance_has_constant_term
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (E D G T : TensorField4) (coupling : ℝ)
    (hED : ∀ x∈U, E x*D x=1) (hDE : ∀ x∈U, D x*E x=1)
    (hE : ∀ i j, DifferentiableOn ℝ (fun x => E x i j) U)
    (hD : ∀ i j, DifferentiableOn ℝ (fun x => D x i j) U)
    (hG : ∀ i j, DifferentiableOn ℝ (fun x => G x i j) U)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsG : ∀ x∈U, (G x)ᵀ=G x) (hsT : ∀ x∈U, (T x)ᵀ=T x)
    (hn : ∀ x∈U, ∀ v, tensorQuad (frameMetricField E x) v=0 →
      tensorQuad (G x-coupling • T x) v=0)
    (hdG : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField D)
      (leviCivitaField (frameMetricField E) (inverseFrameMetricField D)) G x j=0)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField D)
      (leviCivitaField (frameMetricField E) (inverseFrameMetricField D)) T x j=0) :
    ∃ cosmological : ℝ, ∀ x∈U, G x+cosmological • frameMetricField E x=coupling • T x := …
```

### `TGLExt.GeodesicFlowControls` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeodesicFlowControls.lean)

**theorem** `ChatgptAudit.Screen015.zero_connection_velocity_constant` (proof elided · prova elidida)

```lean
theorem zero_connection_velocity_constant (p : Phase4)
    (F : LocalPhaseFlow (geodesicSpray (fun _ => 0)) (regularPhaseDomain univ) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    (F.flow (q,t)).2=q.2 := …
```

**theorem** `ChatgptAudit.Screen015.zero_connection_position_affine` (proof elided · prova elidida)

```lean
theorem zero_connection_position_affine (p : Phase4)
    (F : LocalPhaseFlow (geodesicSpray (fun _ => 0)) (regularPhaseDomain univ) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    (F.flow (q,t)).1=q.1+t • q.2 := …
```

**theorem** `ChatgptAudit.Screen015.flat_geodesic_flow_control` (proof elided · prova elidida)

```lean
theorem flat_geodesic_flow_control (x v : Coordinate4) (hv : v≠0) :
    ∃ F : LocalPhaseFlow (geodesicSpray (fun _ => 0)) (regularPhaseDomain univ) (x,v),
      ∀ q∈Metric.ball (x,v) F.radius, ∀ t∈Ioo (-F.radius) F.radius,
        F.flow (q,t)=(q.1+t • q.2,q.2) := …
```

**theorem** `ChatgptAudit.Screen015.phase_flow_cannot_assign_one_field` (proof elided · prova elidida)

```lean
theorem phase_flow_cannot_assign_one_field (f : Phase4 → Phase4) (Q : Set Phase4)
    (p : Phase4) (F : LocalPhaseFlow f Q p) :
    ¬ ∃ V : VectorField4, ∀ q∈Metric.ball p F.radius,
      V (F.flow (q,0)).1=(F.flow (q,0)).2 := …
```

**theorem** `ChatgptAudit.Screen015.conformal_spray_acceleration_zero` (proof elided · prova elidida)

```lean
theorem conformal_spray_acceleration_zero :
    sprayAcceleration controlConformalConnection 0 horizonControlDirection=
      (-2:ℝ) • horizonControlDirection := …
```

**theorem** `ChatgptAudit.Screen015.conformal_spray_acceleration_nonzero` (proof elided · prova elidida)

```lean
theorem conformal_spray_acceleration_nonzero :
    sprayAcceleration controlConformalConnection 0 horizonControlDirection≠0 := …
```

**theorem** `ChatgptAudit.Screen015.curved_null_geodesic_flow_control` (proof elided · prova elidida)

```lean
theorem curved_null_geodesic_flow_control :
    ∃ F : LocalPhaseFlow (geodesicSpray controlConformalConnection) (regularPhaseDomain univ)
      (0,horizonControlDirection),
      (∀ t∈Ioo (-F.radius) F.radius,
        tensorQuad (controlConformalMetric (F.flow ((0,horizonControlDirection),t)).1)
          (F.flow ((0,horizonControlDirection),t)).2=0) ∧
      HasDerivAt (fun t => (F.flow ((0,horizonControlDirection),t)).2)
        ((-2:ℝ) • horizonControlDirection) 0 := …
```

**theorem** `ChatgptAudit.Screen015.curved_flow_background_nonzero` (proof elided · prova elidida)

```lean
theorem curved_flow_background_nonzero :
    coordinateCurvature controlConformalConnection (0:Coordinate4) 1 2 1 2=1 := …
```

### `TGLExt.GeodesicFlowRegularity` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeodesicFlowRegularity.lean)

**theorem** `ChatgptAudit.Screen015.geodesic_flow_smooth_Icc` (proof elided · prova elidida)

```lean
theorem geodesic_flow_smooth_Icc (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) (a b : ℝ)
    (hab : Icc a b ⊆ Ioo (-F.radius) F.radius) :
    ContDiffOn ℝ ∞ (fun t => F.flow (q,t)) (Icc a b) := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_flow_smooth_time` (proof elided · prova elidida)

```lean
theorem geodesic_flow_smooth_time (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) :
    ContDiffOn ℝ ∞ (fun t => F.flow (q,t)) (Ioo (-F.radius) F.radius) := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_flow_position_smooth` (proof elided · prova elidida)

```lean
theorem geodesic_flow_position_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) :
    ContDiffOn ℝ ∞ (fun t => (F.flow (q,t)).1) (Ioo (-F.radius) F.radius) := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_flow_velocity_smooth` (proof elided · prova elidida)

```lean
theorem geodesic_flow_velocity_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (p : Phase4) (F : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) p)
    (q : Phase4) (hq : q∈Metric.ball p F.radius) :
    ContDiffOn ℝ ∞ (fun t => (F.flow (q,t)).2) (Ioo (-F.radius) F.radius) := …
```

**theorem** `ChatgptAudit.Screen015.phase_flow_jointly_continuous_at` (proof elided · prova elidida)

```lean
theorem phase_flow_jointly_continuous_at (f : Phase4 → Phase4) (Q : Set Phase4)
    (p : Phase4) (F : LocalPhaseFlow f Q p) (q : Phase4)
    (hq : q∈Metric.ball p F.radius) (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    ContinuousAt F.flow (q,t) := …
```

**theorem** `ChatgptAudit.Screen015.phase_initial_data_obstruction` (proof elided · prova elidida)

```lean
theorem phase_initial_data_obstruction (f : Phase4 → Phase4) (Q : Set Phase4)
    (p : Phase4) (F : LocalPhaseFlow f Q p) (q r : Phase4)
    (hq : q∈Metric.ball p F.radius) (hr : r∈Metric.ball p F.radius)
    (hposition : q.1=r.1) (hvelocity : q.2≠r.2) :
    ¬ ∃ V : VectorField4,
      V (F.flow (q,0)).1=(F.flow (q,0)).2 ∧
      V (F.flow (r,0)).1=(F.flow (r,0)).2 := …
```

### `TGLExt.GeodesicInitialRegularity` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeodesicInitialRegularity.lean)

**def** `ChatgptAudit.Flow016.flowJointDerivative`

```lean
def flowJointDerivative (q : E) (t : ℝ) : E × ℝ →L[ℝ] E :=
  (flowVariation F q t).coprod ((ContinuousLinearMap.id ℝ ℝ).smulRight (f (flowSolution F q t)))
```

**theorem** `ChatgptAudit.Flow016.flow_time_derivative_continuous` (proof elided · prova elidida)

```lean
theorem flow_time_derivative_continuous (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (r : E) (hr : r∈Metric.ball p F.radius) (T : ℝ) (hT : T∈Ioo (-F.radius) F.radius) :
    ContinuousAt (fun z : E × ℝ =>
      (ContinuousLinearMap.id ℝ ℝ).smulRight (f (flowSolution F z.1 z.2))) (r,T) := …
```

**theorem** `ChatgptAudit.Flow016.flow_joint_hasStrictFDerivAt` (proof elided · prova elidida)

```lean
theorem flow_joint_hasStrictFDerivAt (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (r : E) (hr : r∈Metric.ball p F.radius) (T : ℝ) (hT : T∈Ioo (-F.radius) F.radius) :
    HasStrictFDerivAt (fun z : E × ℝ => flowSolution F z.1 z.2) (flowJointDerivative F r T) (r,T) := …
```

**theorem** `ChatgptAudit.Flow016.flow_joint_derivative_continuous` (proof elided · prova elidida)

```lean
theorem flow_joint_derivative_continuous (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q)
    (r : E) (hr : r∈Metric.ball p F.radius) (T : ℝ) (hT : T∈Ioo (-F.radius) F.radius) :
    ContinuousAt (fun z : E × ℝ => flowJointDerivative F z.1 z.2) (r,T) := …
```

**theorem** `ChatgptAudit.Flow016.flow_joint_c1` (proof elided · prova elidida)

```lean
theorem flow_joint_c1 (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q) :
    ContDiffOn ℝ 1 (fun z : E × ℝ => flowSolution F z.1 z.2)
      (Metric.ball p F.radius ×ˢ Ioo (-F.radius) F.radius) := …
```

**def** `ChatgptAudit.Flow016.phaseFlowOfVariational`

```lean
def phaseFlowOfVariational {f : Phase4 → Phase4} {Q : Set Phase4} {p : Phase4}
    (V : LipschitzLocalFlow (variationalField f) (variationalDomain Q)
      (p,ContinuousLinearMap.id ℝ Phase4)) : LocalPhaseFlow f Q p where
  radius := V.radius
  radius_positive := V.radius_positive
  flow := fun z => flowSolution V z.1 z.2
  initial := flow_solution_initial V
  derivative := flow_solution_derivative V
  stays := flow_solution_stays V
  continuous := fun z hz =>
    (solution_and_variation_continuous V z.1 hz.1 z.2 hz.2).fst.continuousWithinAt
```

**theorem** `ChatgptAudit.Flow016.phase_flow_of_variational_c1` (proof elided · prova elidida)

```lean
theorem phase_flow_of_variational_c1 {f : Phase4 → Phase4} {Q : Set Phase4} {p : Phase4}
    (V : LipschitzLocalFlow (variationalField f) (variationalDomain Q)
      (p,ContinuousLinearMap.id ℝ Phase4)) (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q) :
    ContDiffOn ℝ 1 (phaseFlowOfVariational V).flow
      (Metric.ball p (phaseFlowOfVariational V).radius ×ˢ
        Ioo (-(phaseFlowOfVariational V).radius) (phaseFlowOfVariational V).radius) := …
```

**def** `ChatgptAudit.Flow016.c1GeodesicFlow`

```lean
def c1GeodesicFlow (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) (x,v) :=
  phaseFlowOfVariational (variationalLocalFlow (regularPhaseDomain U)
    (regular_phase_domain_open U hU) (geodesicSpray Gamma)
    ((geodesic_spray_smooth U hU Gamma hG).mono (fun _ hz => hz.1)) (x,v) ⟨hx,hv⟩)
```

**theorem** `ChatgptAudit.Flow016.c1_geodesic_flow_joint_c1` (proof elided · prova elidida)

```lean
theorem c1_geodesic_flow_joint_c1 (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    let V := …
```

**theorem** `ChatgptAudit.Flow016.local_c1_metric_null_geodesics` (proof elided · prova elidida)

```lean
theorem local_c1_metric_null_geodesics (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma) (hm : MetricCompatibleOn U g Gamma)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    ∃ V : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) (x,v),
      ContDiffOn ℝ 1 V.flow (Metric.ball (x,v) V.radius ×ˢ Ioo (-V.radius) V.radius) ∧
      ∀ q∈Metric.ball (x,v) V.radius, tensorQuad (g q.1) q.2=0 →
        ∀ t∈Ioo (-V.radius) V.radius, tensorQuad (g (V.flow (q,t)).1) (V.flow (q,t)).2=0 := …
```

**theorem** `ChatgptAudit.Flow016.local_c1_levi_civita_null_geodesics` (proof elided · prova elidida)

```lean
theorem local_c1_levi_civita_null_geodesics (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : ∀ y∈U, A y*B y=1) (hBA : ∀ y∈U, B y*A y=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    ∃ V : LocalPhaseFlow (geodesicSpray (frameLeviCivita A B)) (regularPhaseDomain U) (x,v),
      ContDiffOn ℝ 1 V.flow (Metric.ball (x,v) V.radius ×ˢ Ioo (-V.radius) V.radius) ∧
      ∀ q∈Metric.ball (x,v) V.radius, tensorQuad (frameMetricField A q.1) q.2=0 →
        ∀ t∈Ioo (-V.radius) V.radius,
          tensorQuad (frameMetricField A (V.flow (q,t)).1) (V.flow (q,t)).2=0 := …
```

### `TGLExt.GeodesicShooting` · v320 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeodesicShooting.lean)

**def** `ChatgptAudit.Flow018.shootingInput`

```lean
def shootingInput (p v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ) (W : VectorField4)
    (z : Coordinate4) : Phase4 × ℝ :=
  ((initialPosition p v ell z,W (initialPosition p v ell z)),ell z)
```

**def** `ChatgptAudit.Flow018.shootingPhase`

```lean
def shootingPhase (z : Coordinate4) : Phase4 :=
  flowSolution F (shootingInput p v ell W z).1 (shootingInput p v ell W z).2
```

**def** `ChatgptAudit.Flow018.shootingPosition`

```lean
def shootingPosition (z : Coordinate4) : Coordinate4 := (shootingPhase F ell W z).1
```

**def** `ChatgptAudit.Flow018.shootingVelocity`

```lean
def shootingVelocity (z : Coordinate4) : Coordinate4 := (shootingPhase F ell W z).2
```

**def** `ChatgptAudit.Flow018.shootingDomain`

```lean
def shootingDomain : Set Coordinate4 :=
  interior {z | initialPosition p v ell z∈U ∧
    shootingInput p v ell W z∈Metric.ball (p,v) F.radius ×ˢ Ioo (-F.radius) F.radius}
```

**theorem** `ChatgptAudit.Flow018.shooting_input_zero` (proof elided · prova elidida)

```lean
theorem shooting_input_zero (p v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ)
    (W : VectorField4) (hWp : W p=v) :
    shootingInput p v ell W 0=((p,v),(0:ℝ)) := …
```

**theorem** `ChatgptAudit.Flow018.shooting_phase_zero` (proof elided · prova elidida)

```lean
theorem shooting_phase_zero (hWp : W p=v) : shootingPhase F ell W 0=(p,v) := …
```

**theorem** `ChatgptAudit.Flow018.shooting_domain_open` (proof elided · prova elidida)

```lean
theorem shooting_domain_open : IsOpen (shootingDomain F ell W) := …
```

**theorem** `ChatgptAudit.Flow018.shooting_domain_zero` (proof elided · prova elidida)

```lean
theorem shooting_domain_zero (hU : IsOpen U) (hW : ContDiffOn ℝ ∞ W U)
    (hp : p∈U) (hWp : W p=v) : (0:Coordinate4)∈shootingDomain F ell W := …
```

**theorem** `ChatgptAudit.Flow018.shooting_input_smooth` (proof elided · prova elidida)

```lean
theorem shooting_input_smooth (hW : ContDiffOn ℝ ∞ W U) :
    ContDiffOn ℝ ∞ (shootingInput p v ell W) (shootingDomain F ell W) := …
```

**theorem** `ChatgptAudit.Flow018.shooting_phase_smooth` (proof elided · prova elidida)

```lean
theorem shooting_phase_smooth (hU : IsOpen U) (hG : SmoothConnectionOn U Gamma)
    (hW : ContDiffOn ℝ ∞ W U) :
    ContDiffOn ℝ ∞ (shootingPhase F ell W) (shootingDomain F ell W) := …
```

**theorem** `ChatgptAudit.Flow018.shooting_regular` (proof elided · prova elidida)

```lean
theorem shooting_regular (z : Coordinate4) (hz : z∈shootingDomain F ell W) :
    shootingPosition F ell W z∈U ∧ shootingVelocity F ell W z≠0 := …
```

**theorem** `ChatgptAudit.Flow018.shooting_null` (proof elided · prova elidida)

```lean
theorem shooting_null (g : TensorField4) (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hm : MetricCompatibleOn U g Gamma)
    (hn : ∀ x∈U, tensorQuad (g x) (W x)=0)
    (z : Coordinate4) (hz : z∈shootingDomain F ell W) :
    tensorQuad (g (shootingPosition F ell W z)) (shootingVelocity F ell W z)=0 := …
```

**theorem** `ChatgptAudit.Flow018.shooting_position_derivative_zero` (proof elided · prova elidida)

```lean
theorem shooting_position_derivative_zero (hU : IsOpen U) (hG : SmoothConnectionOn U Gamma)
    (hW : ContDiffOn ℝ ∞ W U) (hp : p∈U) (hWp : W p=v) :
    HasFDerivAt (shootingPosition F ell W) (ContinuousLinearMap.id ℝ Coordinate4) 0 := …
```

**theorem** `ChatgptAudit.Flow018.shooting_position_along_time` (proof elided · prova elidida)

```lean
theorem shooting_position_along_time (hell : ell v=1)
    (z : Coordinate4) (hz : z∈shootingDomain F ell W) :
    HasDerivAt (fun s : ℝ => shootingPosition F ell W (z+s • v))
      (shootingVelocity F ell W z) 0 := …
```

**theorem** `ChatgptAudit.Flow018.shooting_velocity_along_time` (proof elided · prova elidida)

```lean
theorem shooting_velocity_along_time (hell : ell v=1)
    (z : Coordinate4) (hz : z∈shootingDomain F ell W) :
    HasDerivAt (fun s : ℝ => shootingVelocity F ell W (z+s • v))
      (sprayAcceleration Gamma (shootingPosition F ell W z) (shootingVelocity F ell W z)) 0 := …
```

### `TGLExt.GeodesicSpray` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeodesicSpray.lean)

**abbrev** `ChatgptAudit.Screen015.Phase4`

```lean
abbrev Phase4 := Coordinate4 × Coordinate4
```

**def** `ChatgptAudit.Screen015.phaseDomain`

```lean
def phaseDomain (U : Set Coordinate4) : Set Phase4 := {p | p.1∈U}
```

**def** `ChatgptAudit.Screen015.sprayAcceleration`

```lean
def sprayAcceleration (Gamma : ConnectionField4) (x v : Coordinate4) : Coordinate4 :=
  -((connectionAlong Gamma x v).mulVec v)
```

**def** `ChatgptAudit.Screen015.geodesicSpray`

```lean
def geodesicSpray (Gamma : ConnectionField4) (p : Phase4) : Phase4 :=
  (p.2,sprayAcceleration Gamma p.1 p.2)
```

**theorem** `ChatgptAudit.Screen015.phase_domain_open` (proof elided · prova elidida)

```lean
theorem phase_domain_open (U : Set Coordinate4) (hU : IsOpen U) :
    IsOpen (phaseDomain U) := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_spray_smooth` (proof elided · prova elidida)

```lean
theorem geodesic_spray_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma) :
    ContDiffOn ℝ ∞ (geodesicSpray Gamma) (phaseDomain U) := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_spray_c1` (proof elided · prova elidida)

```lean
theorem geodesic_spray_c1 (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x v : Coordinate4) (hx : x∈U) :
    ContDiffAt ℝ 1 (geodesicSpray Gamma) (x,v) := …
```

**theorem** `ChatgptAudit.Screen015.spray_position_component` (proof elided · prova elidida)

```lean
theorem spray_position_component (Gamma : ConnectionField4) (p : Phase4) :
    (geodesicSpray Gamma p).1=p.2 := …
```

**theorem** `ChatgptAudit.Screen015.spray_zero_velocity` (proof elided · prova elidida)

```lean
theorem spray_zero_velocity (Gamma : ConnectionField4) (x : Coordinate4) :
    geodesicSpray Gamma (x,0)=0 := …
```

**theorem** `ChatgptAudit.Screen015.geodesic_energy_algebra` (proof elided · prova elidida)

```lean
theorem geodesic_energy_algebra (g L : Tensor4) (v : Coordinate4) :
    tensorPair g (-(L.mulVec v)) v+tensorPair (Lᵀ*g+g*L) v v+
      tensorPair g v (-(L.mulVec v))=0 := …
```

**theorem** `ChatgptAudit.Screen015.eventually_phase_rectangle` (proof elided · prova elidida)

```lean
theorem eventually_phase_rectangle (p : Phase4) (P : Phase4 × ℝ → Prop)
    (hP : ∀ᶠ z in 𝓝 (p,(0:ℝ)), P z) :
    ∃ radius > (0:ℝ), ∀ q∈Metric.ball p radius, ∀ t∈Ioo (-radius) radius, P (q,t) := …
```

### `TGLExt.GeometricAreaHorizon` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeometricAreaHorizon.lean)

**def** `ChatgptAudit.inducedArea`

```lean
def inducedArea (g : TensorField4) (curve : ℝ → Coordinate4) (S : ℝ → ScreenVectors) : ℝ → ℝ :=
  fun t => screenArea (screenGram (g (curve t)) (S t))
```

**structure** `ChatgptAudit.NullScreenAt`

```lean
structure NullScreenAt (g B : Tensor4) (v : Coordinate4) (S : ScreenVectors) where
  frame : Tensor4
  inverse : Tensor4
  metric : ScreenMatrix
  right_inverse : frame*inverse=1
  gram : frameᵀ*g*frame=nullScreenGram metric
  first_column : ∀ a, frame a 0=v a
  columns : S=screenColumns frame
  first_screen_negative : metric 0 0 < 0
  determinant_positive : 0 < metric.det
  preserves_null_pairing : (frameᵀ*g*B*frame) 0 1=0
```

**structure** `ChatgptAudit.GeometricScreenAlong`

```lean
structure GeometricScreenAlong (g : TensorField4) (Gamma : ConnectionField4)
    (V : VectorField4) (curve : ℝ → Coordinate4) where
  vectors : ℝ → ScreenVectors
  continuous_zero : ∀ a i, ContinuousAt (fun t => vectors t a i) 0
  curve_tangent : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt curve (V (curve t)) t
  frames : ∀ᶠ t in 𝓝[<] (0:ℝ), Nonempty
    (NullScreenAt (g (curve t)) (covariantVectorGradient Gamma V (curve t))
      (V (curve t)) (vectors t))
  transport : ∀ᶠ t in 𝓝[<] (0:ℝ), HasMatrixDerivAt vectors
    ((covariantVectorGradient Gamma V (curve t)-connectionAlong Gamma (curve t) (V (curve t)))*vectors t) t
```

**structure** `ChatgptAudit.GeometricHorizonPencil`

```lean
structure GeometricHorizonPencil (U : Set Coordinate4) (g : TensorField4)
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
  screen : GeometricScreenAlong g Gamma velocity curve
  area_positive_zero : 0<(screenGram (g x) (screen.vectors 0)).det
  heat : ℝ → ℝ
  heat_continuous : ContinuousAt heat 0
  heat_zero : heat 0=0
  heat_rate : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt heat
    (-rate*t*tensorQuad (T (curve t)) (velocity (curve t))*inducedArea g curve screen.vectors t) t
  clausius_to_second_order : Tendsto
    (fun t => horizonBalancePrimitive rate eta (inducedArea g curve screen.vectors) heat t/t^2)
      (𝓝[<] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.null_screen_geodesic_column` (proof elided · prova elidida)

```lean
theorem null_screen_geodesic_column (g B : Tensor4) (v : Coordinate4) (S : ScreenVectors)
    (F : NullScreenAt g B v S) (ha : B.mulVec v=0) :
    ∀ a, (B*F.frame) a 0=0 := …
```

**theorem** `ChatgptAudit.induced_area_continuous` (proof elided · prova elidida)

```lean
theorem induced_area_continuous (g : TensorField4) (curve : ℝ → Coordinate4)
    (S : ℝ → ScreenVectors) (t : ℝ)
    (hg : ∀ a b, ContinuousAt (fun s => g (curve s) a b) t)
    (hS : ∀ a i, ContinuousAt (fun s => S s a i) t) :
    ContinuousAt (inducedArea g curve S) t := …
```

**theorem** `ChatgptAudit.geometric_pencil_area_continuous` (proof elided · prova elidida)

```lean
theorem geometric_pencil_area_continuous (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (T : TensorField4) (eta : ℝ)
    (hg : SmoothMatrixOn U g) (x v : Coordinate4)
    (P : GeometricHorizonPencil U g Gamma T eta x v) :
    ContinuousAt (inducedArea g P.curve P.screen.vectors) 0 := …
```

**theorem** `ChatgptAudit.geometric_pencil_area_rate` (proof elided · prova elidida)

```lean
theorem geometric_pencil_area_rate (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (T : TensorField4) (eta : ℝ)
    (hg : SmoothMatrixOn U g) (hm : MetricCompatibleOn U g Gamma) (x v : Coordinate4)
    (P : GeometricHorizonPencil U g Gamma T eta x v) :
    ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt (inducedArea g P.curve P.screen.vectors)
      (vectorExpansion Gamma P.velocity (P.curve t)*inducedArea g P.curve P.screen.vectors t) t := …
```

**def** `ChatgptAudit.geometricHorizonToLocal`

```lean
def geometricHorizonToLocal (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (T : TensorField4) (eta : ℝ)
    (hg : SmoothMatrixOn U g) (hm : MetricCompatibleOn U g Gamma) (x v : Coordinate4)
    (P : GeometricHorizonPencil U g Gamma T eta x v) :
    LocalHorizonPencil U g Gamma T eta x v where …
```

**theorem** `ChatgptAudit.geometric_area_einstein_reconstruction` (proof elided · prova elidida)

```lean
theorem geometric_area_einstein_reconstruction (U : Set Coordinate4) (hU : IsOpen U)
    (hconn : IsPreconnected U) (E D T : TensorField4) (eta : ℝ) (heta : eta≠0)
    (hED : ∀ x∈U, E x*D x=1) (hDE : ∀ x∈U, D x*E x=1)
    (hE : SmoothMatrixOn U E) (hD : SmoothMatrixOn U D)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ=T x)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField D)
      (frameLeviCivita E D) T x j=0)
    (pencils : ∀ x∈U, ∀ v, v≠0 → tensorQuad (frameMetricField E x) v=0 →
      Nonempty (GeometricHorizonPencil U (frameMetricField E) (frameLeviCivita E D) T eta x v)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      frameEinsteinTensor E D x+cosmological • frameMetricField E x=(2*Real.pi/eta) • T x := …
```

