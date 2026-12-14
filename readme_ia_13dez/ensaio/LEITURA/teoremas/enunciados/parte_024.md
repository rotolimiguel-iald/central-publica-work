<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 24 of 138 · parte 24 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_023.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_025.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ConstructedClausiusControls` · v320 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConstructedClausiusControls.lean)

**def** `ChatgptAudit.Flow020.flatSolder`

```lean
def flatSolder (_x : Coordinate4) : Tensor4 := 1
```

**theorem** `ChatgptAudit.Flow020.flat_solder_inverse` (proof elided · prova elidida)

```lean
theorem flat_solder_inverse : ∀ x∈(univ : Set Coordinate4), flatSolder x*flatSolder x=1 := …
```

**theorem** `ChatgptAudit.Flow020.flat_solder_smooth` (proof elided · prova elidida)

```lean
theorem flat_solder_smooth : SmoothMatrixOn univ flatSolder := …
```

**theorem** `ChatgptAudit.Flow020.flat_control_null` (proof elided · prova elidida)

```lean
theorem flat_control_null :
    tensorQuad (frameMetricField flatSolder 0) horizonControlDirection=0 := …
```

**theorem** `ChatgptAudit.Flow020.flat_connection_zero` (proof elided · prova elidida)

```lean
theorem flat_connection_zero :
    frameLeviCivita flatSolder flatSolder=(fun _ _ => 0) := …
```

**theorem** `ChatgptAudit.Flow020.flat_ricci_zero` (proof elided · prova elidida)

```lean
theorem flat_ricci_zero (x : Coordinate4) :
    coordinateRicci (frameLeviCivita flatSolder flatSolder) x=0 := …
```

**def** `ChatgptAudit.Flow020.flatConstructedScreen`

```lean
def flatConstructedScreen :
    EquilibriumScreenData univ (frameMetricField flatSolder)
      (frameLeviCivita flatSolder flatSolder) 0 horizonControlDirection :=
  localEquilibriumScreen univ isOpen_univ flatSolder flatSolder
    flat_solder_inverse flat_solder_inverse flat_solder_smooth flat_solder_smooth
    0 horizonControlDirection (mem_univ _) control_direction_nonzero flat_control_null
```

**def** `ChatgptAudit.Flow020.controlMatter`

```lean
def controlMatter (_x : Coordinate4) : Tensor4 := Matrix.diagonal ![1,0,0,0]
```

**theorem** `ChatgptAudit.Flow020.control_matter_differentiable` (proof elided · prova elidida)

```lean
theorem control_matter_differentiable :
    ∀ a b, DifferentiableOn ℝ (fun x => controlMatter x a b) univ := …
```

**theorem** `ChatgptAudit.Flow020.control_matter_symmetric` (proof elided · prova elidida)

```lean
theorem control_matter_symmetric : ∀ x∈(univ : Set Coordinate4), (controlMatter x)ᵀ=controlMatter x := …
```

**theorem** `ChatgptAudit.Flow020.control_matter_conserved` (proof elided · prova elidida)

```lean
theorem control_matter_conserved : ∀ x∈(univ : Set Coordinate4), ∀ j,
    tensorFieldDivergence (inverseFrameMetricField flatSolder)
      (frameLeviCivita flatSolder flatSolder) controlMatter x j=0 := …
```

**theorem** `ChatgptAudit.Flow020.control_matter_null_value` (proof elided · prova elidida)

```lean
theorem control_matter_null_value :
    tensorQuad (controlMatter 0) horizonControlDirection=1 := …
```

**def** `ChatgptAudit.Flow020.flatConstructedResidual`

```lean
def flatConstructedResidual (T : TensorField4)
    (hT : ∀ a b, DifferentiableOn ℝ (fun x => T x a b) univ) : ℝ → ℝ :=
  horizonBalancePrimitive 1 (2*Real.pi)
    (inducedArea (frameMetricField flatSolder) flatConstructedScreen.curve flatConstructedScreen.screen.vectors)
    (constructedHeat flatConstructedScreen T 1 isOpen_univ
      (frame_metric_smooth univ flatSolder flat_solder_smooth) hT)
```

**theorem** `ChatgptAudit.Flow020.flat_constructed_residual_coefficient` (proof elided · prova elidida)

```lean
theorem flat_constructed_residual_coefficient (T : TensorField4)
    (hT : ∀ a b, DifferentiableOn ℝ (fun x => T x a b) univ) :
    Tendsto (fun t => flatConstructedResidual T hT t/t^2) (𝓝[<] 0)
      (𝓝 (-tensorQuad (T 0) horizonControlDirection/2)) := …
```

**theorem** `ChatgptAudit.Flow020.flat_nonzero_matter_residual` (proof elided · prova elidida)

```lean
theorem flat_nonzero_matter_residual :
    Tendsto (fun t => flatConstructedResidual controlMatter control_matter_differentiable t/t^2)
      (𝓝[<] 0) (𝓝 (-(1:ℝ)/2)) := …
```

**theorem** `ChatgptAudit.Flow020.flat_nonzero_matter_not_clausius` (proof elided · prova elidida)

```lean
theorem flat_nonzero_matter_not_clausius :
    ¬ Tendsto (fun t => flatConstructedResidual controlMatter control_matter_differentiable t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Flow020.flat_vacuum_clausius` (proof elided · prova elidida)

```lean
theorem flat_vacuum_clausius :
    Tendsto (fun t => flatConstructedResidual (fun _ => 0)
      (fun _ _ => differentiableOn_const _) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Flow020.conserved_matter_does_not_force_constructed_clausius` (proof elided · prova elidida)

```lean
theorem conserved_matter_does_not_force_constructed_clausius :
    (∀ x∈(univ : Set Coordinate4), (controlMatter x)ᵀ=controlMatter x) ∧
    (∀ x∈(univ : Set Coordinate4), ∀ j, tensorFieldDivergence (inverseFrameMetricField flatSolder)
      (frameLeviCivita flatSolder flatSolder) controlMatter x j=0) ∧
    ¬ ConstructedClausiusAt univ isOpen_univ flatSolder flatSolder
      flat_solder_inverse flat_solder_inverse flat_solder_smooth flat_solder_smooth
      controlMatter control_matter_differentiable 1 (2*Real.pi)
      0 horizonControlDirection (mem_univ _) control_direction_nonzero flat_control_null := …
```

### `TGLExt.ConstructedEinsteinReconstruction` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConstructedEinsteinReconstruction.lean)

**def** `ChatgptAudit.Flow020.ConstructedClausiusAt`

```lean
def ConstructedClausiusAt (p v : Coordinate4) (hp : p∈U) (hv : v≠0)
    (hn : tensorQuad (frameMetricField A p) v=0) : Prop :=
  let P := localEquilibriumScreen U hU A B hAB hBA hA hB p v hp hv hn
  let hg := frame_metric_smooth U A hA
  Tendsto (fun t => horizonBalancePrimitive rate eta
    (inducedArea (frameMetricField A) P.curve P.screen.vectors)
    (constructedHeat P T rate hU hg hT) t/t^2) (𝓝[<] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.Flow020.constructed_clausius_at_iff` (proof elided · prova elidida)

```lean
theorem constructed_clausius_at_iff (hrate : rate≠0) (heta : eta≠0)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0)
    (hn : tensorQuad (frameMetricField A p) v=0) :
    ConstructedClausiusAt U hU A B hAB hBA hA hB T hT rate eta p v hp hv hn ↔
      tensorQuad (coordinateRicci (frameLeviCivita A B) p) v=
        (2*Real.pi/eta)*tensorQuad (T p) v := …
```

**theorem** `ChatgptAudit.Flow020.einstein_from_constructed_clausius` (proof elided · prova elidida)

```lean
theorem einstein_from_constructed_clausius (hconn : IsPreconnected U)
    (hrate : rate≠0) (heta : eta≠0)
    (hsT : ∀ x∈U, (T x)ᵀ=T x)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField B)
      (frameLeviCivita A B) T x j=0)
    (hbalance : ∀ p (hp : p∈U) v (hv : v≠0) (hn : tensorQuad (frameMetricField A p) v=0),
      ConstructedClausiusAt U hU A B hAB hBA hA hB T hT rate eta p v hp hv hn) :
    ∃ cosmological : ℝ, ∀ x∈U,
      frameEinsteinTensor A B x+cosmological • frameMetricField A x=(2*Real.pi/eta) • T x := …
```

### `TGLExt.ConstructedHeatPrimitive` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConstructedHeatPrimitive.lean)

**def** `ChatgptAudit.Flow020.screenHeatFlux`

```lean
def screenHeatFlux (t : ℝ) : ℝ :=
  -rate*t*tensorQuad (T (P.curve t)) (P.velocity (P.curve t))*
    inducedArea g P.curve P.screen.vectors t
```

**theorem** `ChatgptAudit.Flow020.screen_heat_flux_zero` (proof elided · prova elidida)

```lean
theorem screen_heat_flux_zero : screenHeatFlux P T rate 0=0 := …
```

**theorem** `ChatgptAudit.Flow020.screen_heat_flux_continuous_zero` (proof elided · prova elidida)

```lean
theorem screen_heat_flux_continuous_zero (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) :
    ContinuousAt (screenHeatFlux P T rate) 0 := …
```

**theorem** `ChatgptAudit.Flow020.screen_heat_flux_continuous_past` (proof elided · prova elidida)

```lean
theorem screen_heat_flux_continuous_past (hU : IsOpen U)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) :
    ∀ᶠ t in 𝓝[<] (0:ℝ), ContinuousAt (screenHeatFlux P T rate) t := …
```

**def** `ChatgptAudit.Flow020.screenHeatExtension`

```lean
def screenHeatExtension (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) :
    PastContinuousExtension (screenHeatFlux P T rate) :=
  pastContinuousExtension (screenHeatFlux P T rate)
    (screen_heat_flux_continuous_zero P T rate hU hg hT)
    (screen_heat_flux_continuous_past P T rate hU hT)
```

**def** `ChatgptAudit.Flow020.constructedHeat`

```lean
def constructedHeat (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) : ℝ → ℝ :=
  pastIntegral (screenHeatExtension P T rate hU hg hT)
```

**theorem** `ChatgptAudit.Flow020.constructed_heat_continuous` (proof elided · prova elidida)

```lean
theorem constructed_heat_continuous (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) :
    Continuous (constructedHeat P T rate hU hg hT) := …
```

**theorem** `ChatgptAudit.Flow020.constructed_heat_zero` (proof elided · prova elidida)

```lean
theorem constructed_heat_zero (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) :
    constructedHeat P T rate hU hg hT 0=0 := …
```

**theorem** `ChatgptAudit.Flow020.constructed_heat_rate` (proof elided · prova elidida)

```lean
theorem constructed_heat_rate (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) :
    ∀ᶠ t in 𝓝[<] (0:ℝ),
      HasDerivAt (constructedHeat P T rate hU hg hT) (screenHeatFlux P T rate t) t := …
```

**theorem** `ChatgptAudit.Flow020.screen_heat_flux_linear_limit` (proof elided · prova elidida)

```lean
theorem screen_heat_flux_linear_limit (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) :
    Tendsto (fun t => screenHeatFlux P T rate t/t) (𝓝[<] 0)
      (𝓝 (-rate*tensorQuad (T p) v)) := …
```

**theorem** `ChatgptAudit.Flow020.screen_heat_quadratic_limit` (proof elided · prova elidida)

```lean
theorem screen_heat_quadratic_limit (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (E : PastContinuousExtension (screenHeatFlux P T rate)) :
    Tendsto (fun t => pastIntegral E t/t^2) (𝓝[<] 0)
      (𝓝 (-rate*tensorQuad (T p) v/2)) := …
```

**theorem** `ChatgptAudit.Flow020.constructed_heat_quadratic_limit` (proof elided · prova elidida)

```lean
theorem constructed_heat_quadratic_limit (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U) :
    Tendsto (fun t => constructedHeat P T rate hU hg hT t/t^2) (𝓝[<] 0)
      (𝓝 (-rate*tensorQuad (T p) v/2)) := …
```

**theorem** `ChatgptAudit.Flow020.heat_extension_difference_quadratic_zero` (proof elided · prova elidida)

```lean
theorem heat_extension_difference_quadratic_zero (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (E F : PastContinuousExtension (screenHeatFlux P T rate)) :
    Tendsto (fun t => (pastIntegral E t-pastIntegral F t)/t^2) (𝓝[<] 0) (𝓝 0) := …
```

### `TGLExt.ConstructedHorizonPencil` · v320 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConstructedHorizonPencil.lean)

**def** `ChatgptAudit.Flow020.horizonPencilFromScreen`

```lean
def horizonPencilFromScreen (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (hrate : rate≠0)
    (hbalance : Tendsto (fun t => horizonBalancePrimitive rate eta
        (inducedArea g P.curve P.screen.vectors) (constructedHeat P T rate hU hg hT) t/t^2)
      (𝓝[<] 0) (𝓝 0)) :
    GeometricHorizonPencil U g Gamma T eta p v where …
```

**theorem** `ChatgptAudit.Flow020.null_balance_produces_pencil` (proof elided · prova elidida)

```lean
theorem null_balance_produces_pencil (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hG : SmoothConnectionOn U Gamma)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (ht : ∀ i j a, Gamma p i a j=Gamma p j a i)
    (hrate : rate≠0) (heta : eta≠0)
    (hbalance : tensorQuad (coordinateRicci Gamma p) v=(2*Real.pi/eta)*tensorQuad (T p) v) :
    Nonempty (GeometricHorizonPencil U g Gamma T eta p v) := …
```

### `TGLExt.ConstructedNullCongruence` · v320 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConstructedNullCongruence.lean)

**theorem** `ChatgptAudit.Flow018.local_null_congruence_from_seed` (proof elided · prova elidida)

```lean
theorem local_null_congruence_from_seed (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (hg : SmoothMatrixOn U g)
    (hG : SmoothConnectionOn U Gamma) (hm : MetricCompatibleOn U g Gamma)
    (W : VectorField4) (hW : ContDiffOn ℝ ∞ W U)
    (hn : ∀ x∈U, tensorQuad (g x) (W x)=0)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0) (hWp : W p=v) :
    ∃ N : Set Coordinate4, IsOpen N ∧ N⊆U ∧ p∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V p=v ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad (g x) (V x)=0) ∧
        EqOn (vectorAcceleration Gamma V) (fun _ => 0) N := …
```

**theorem** `ChatgptAudit.Flow018.local_levi_civita_null_congruence` (proof elided · prova elidida)

```lean
theorem local_levi_civita_null_congruence (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0)
    (hn : tensorQuad (frameMetricField A p) v=0) :
    ∃ N : Set Coordinate4, IsOpen N ∧ N⊆U ∧ p∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V p=v ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad (frameMetricField A x) (V x)=0) ∧
        EqOn (vectorAcceleration (frameLeviCivita A B) V) (fun _ => 0) N := …
```

### `TGLExt.ContractedBianchi` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContractedBianchi.lean)

**def** `ChatgptAudit.ricciDerivativeContraction`

```lean
def ricciDerivativeContraction (gInv : Matrix (Fin 4) (Fin 4) ℝ)
    (Q : Fin 4 → Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (k b j : Fin 4) : ℝ :=
  ∑ a, ∑ c, gInv a c*Q k c b a j
```

**theorem** `ChatgptAudit.sum_four_exchange_pairs` (proof elided · prova elidida)

```lean
theorem sum_four_exchange_pairs (f : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) :
    (∑ i, ∑ j, ∑ k, ∑ l, f i j k l)=∑ k, ∑ l, ∑ i, ∑ j, f i j k l := …
```

**theorem** `ChatgptAudit.contracted_bianchi_algebra` (proof elided · prova elidida)

```lean
theorem contracted_bianchi_algebra (gInv : Matrix (Fin 4) (Fin 4) ℝ)
    (Q : Fin 4 → Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hfirst : ∀ k a b i j, Q k a b i j= -Q k b a i j)
    (hlast : ∀ k a b i j, Q k a b i j= -Q k a b j i)
    (hcyclic : ∀ a b i j k, Q i a b j k+Q j a b k i+Q k a b i j=0) (j : Fin 4) :
    2*(∑ i, ∑ k, gInv i k*ricciDerivativeContraction gInv Q i k j)=
      ∑ i, ∑ k, gInv i k*ricciDerivativeContraction gInv Q j k i := …
```

**theorem** `ChatgptAudit.coordinate_ricci_smooth` (proof elided · prova elidida)

```lean
theorem coordinate_ricci_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma) :
    SmoothMatrixOn U (coordinateRicci Gamma) := …
```

**theorem** `ChatgptAudit.ricci_derivative_trace` (proof elided · prova elidida)

```lean
theorem ricci_derivative_trace (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x : Coordinate4) (hx : x∈U) (k b j : Fin 4) :
    tensorFieldJet (coordinateRicci Gamma) x k b j=
      ∑ a, tensorFieldJet (fun y => coordinateCurvature Gamma y a j) x k a b := …
```

**theorem** `ChatgptAudit.covariant_ricci_contraction` (proof elided · prova elidida)

```lean
theorem covariant_ricci_contraction (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x : Coordinate4) (hx : x∈U) (k b j : Fin 4) :
    (∑ a, covariantCurvatureDerivative Gamma x k a j a b)=
      covariantTensorJet (coordinateRicci Gamma x) (tensorFieldJet (coordinateRicci Gamma) x) (Gamma x) k b j := …
```

**theorem** `ChatgptAudit.lower_covariant_ricci_contraction` (proof elided · prova elidida)

```lean
theorem lower_covariant_ricci_contraction (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x : Coordinate4) (hx : x∈U) (hinv : gInv x*g x=1) (k b j : Fin 4) :
    covariantTensorJet (coordinateRicci Gamma x) (tensorFieldJet (coordinateRicci Gamma) x) (Gamma x) k b j=
      ricciDerivativeContraction (gInv x) (lowerCovariantCurvatureDerivative g Gamma x) k b j := …
```

### `TGLExt.CoordinateCurvature` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CoordinateCurvature.lean)

**abbrev** `ChatgptAudit.ConnectionField4`

```lean
abbrev ConnectionField4 := Coordinate4 → ConnectionMatrix4
```

**def** `ChatgptAudit.SmoothConnectionOn`

```lean
def SmoothConnectionOn (U : Set Coordinate4) (Gamma : ConnectionField4) : Prop :=
  ∀ i, SmoothMatrixOn U (fun x => Gamma x i)
```

**def** `ChatgptAudit.connectionFirstJet`

```lean
def connectionFirstJet (Gamma : ConnectionField4) (x : Coordinate4) : ConnectionDerivative4 :=
  fun i j => tensorFieldJet (fun y => Gamma y j) x i
```

**def** `ChatgptAudit.connectionSecondJet`

```lean
def connectionSecondJet (Gamma : ConnectionField4) (x : Coordinate4) : ConnectionSecondDerivative4 :=
  fun k i j => tensorFieldJet (fun y => connectionFirstJet Gamma y i j) x k
```

**def** `ChatgptAudit.coordinateCurvature`

```lean
def coordinateCurvature (Gamma : ConnectionField4) (x : Coordinate4) (i j : Fin 4) :
    Matrix (Fin 4) (Fin 4) ℝ := connectionCurvatureJet (Gamma x) (connectionFirstJet Gamma x) i j
```

**def** `ChatgptAudit.exteriorCovariantCurvatureDerivative`

```lean
def exteriorCovariantCurvatureDerivative (Gamma : ConnectionField4) (x : Coordinate4)
    (k i j : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  tensorFieldJet (fun y => coordinateCurvature Gamma y i j) x k+
    Gamma x k*coordinateCurvature Gamma x i j-coordinateCurvature Gamma x i j*Gamma x k
```

**theorem** `ChatgptAudit.coordinate_curvature_antisymmetric` (proof elided · prova elidida)

```lean
theorem coordinate_curvature_antisymmetric (Gamma : ConnectionField4) (x : Coordinate4) (i j : Fin 4) :
    coordinateCurvature Gamma x i j= -coordinateCurvature Gamma x j i := …
```

**theorem** `ChatgptAudit.connection_first_jet_smooth` (proof elided · prova elidida)

```lean
theorem connection_first_jet_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma) (i j : Fin 4) :
    SmoothMatrixOn U (fun x => connectionFirstJet Gamma x i j) := …
```

**theorem** `ChatgptAudit.coordinate_curvature_smooth` (proof elided · prova elidida)

```lean
theorem coordinate_curvature_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma) (i j : Fin 4) :
    SmoothMatrixOn U (fun x => coordinateCurvature Gamma x i j) := …
```

**theorem** `ChatgptAudit.coordinate_curvature_derivative` (proof elided · prova elidida)

```lean
theorem coordinate_curvature_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x : Coordinate4) (hx : x∈U) (k i j : Fin 4) :
    tensorFieldJet (fun y => coordinateCurvature Gamma y i j) x k =
      curvatureDerivativeJet (Gamma x) (connectionFirstJet Gamma x) (connectionSecondJet Gamma x) k i j := …
```

**theorem** `ChatgptAudit.coordinate_exterior_bianchi` (proof elided · prova elidida)

```lean
theorem coordinate_exterior_bianchi (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x : Coordinate4) (hx : x∈U) (i j k : Fin 4) :
    exteriorCovariantCurvatureDerivative Gamma x i j k+
    exteriorCovariantCurvatureDerivative Gamma x j k i+
    exteriorCovariantCurvatureDerivative Gamma x k i j=0 := …
```

**theorem** `ChatgptAudit.torsion_free_first_jet` (proof elided · prova elidida)

```lean
theorem torsion_free_first_jet (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (x : Coordinate4) (hx : x∈U) (k i j l : Fin 4) :
    connectionFirstJet Gamma x k i l j=connectionFirstJet Gamma x k j l i := …
```

**theorem** `ChatgptAudit.coordinate_first_bianchi` (proof elided · prova elidida)

```lean
theorem coordinate_first_bianchi (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (x : Coordinate4) (hx : x∈U) (i j k a : Fin 4) :
    coordinateCurvature Gamma x i j a k+
    coordinateCurvature Gamma x j k a i+
    coordinateCurvature Gamma x k i a j=0 := …
```

### `TGLExt.CoordinateRaychaudhuri` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CoordinateRaychaudhuri.lean)

**theorem** `ChatgptAudit.sum_three_reverse` (proof elided · prova elidida)

```lean
theorem sum_three_reverse (f : Fin 4 → Fin 4 → Fin 4 → ℝ) :
    (∑ a, ∑ i, ∑ b, f a i b)=∑ b, ∑ i, ∑ a, f a i b := …
```

**theorem** `ChatgptAudit.curvature_vector_contraction` (proof elided · prova elidida)

```lean
theorem curvature_vector_contraction (Gamma : ConnectionField4) (x : Coordinate4)
    (v : Coordinate4) (C : Fin 4 → Tensor4)
    (hC : ∀ i j a, C i a j-C j a i=(coordinateCurvature Gamma x i j).mulVec v a) :
    (∑ a, ∑ i, C a a i*v i)-(∑ i, v i*Matrix.trace (C i))=
      tensorQuad (coordinateRicci Gamma x) v := …
```

**theorem** `ChatgptAudit.expansion_of_acceleration` (proof elided · prova elidida)

```lean
theorem expansion_of_acceleration (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) :
    vectorExpansion Gamma (vectorAcceleration Gamma V) x=
      (∑ a, ∑ i, mixedCovariantDerivative Gamma (covariantVectorGradient Gamma V) x a a i*V x i)+
      Matrix.trace (covariantVectorGradient Gamma V x*covariantVectorGradient Gamma V x) := …
```

**theorem** `ChatgptAudit.along_expansion_eq_mixed_trace` (proof elided · prova elidida)

```lean
theorem along_expansion_eq_mixed_trace (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) :
    scalarAlong V (vectorExpansion Gamma V) x=
      ∑ i, V x i*Matrix.trace (mixedCovariantDerivative Gamma (covariantVectorGradient Gamma V) x i) := …
```

**theorem** `ChatgptAudit.coordinate_raychaudhuri` (proof elided · prova elidida)

```lean
theorem coordinate_raychaudhuri (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) (ht : ∀ i j a, Gamma x i a j=Gamma x j a i) :
    scalarAlong V (vectorExpansion Gamma V) x=
      vectorExpansion Gamma (vectorAcceleration Gamma V) x-
      Matrix.trace (covariantVectorGradient Gamma V x*covariantVectorGradient Gamma V x)-
      tensorQuad (coordinateRicci Gamma x) (V x) := …
```

**theorem** `ChatgptAudit.vector_expansion_zero_on` (proof elided · prova elidida)

```lean
theorem vector_expansion_zero_on (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hz : Set.EqOn V (fun _ => 0) U) (x : Coordinate4) (hx : x∈U) :
    vectorExpansion Gamma V x=0 := …
```

**theorem** `ChatgptAudit.equilibrium_ricci_focusing` (proof elided · prova elidida)

```lean
theorem equilibrium_ricci_focusing (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (ha : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (x : Coordinate4) (hx : x∈U) (ht : ∀ i j a, Gamma x i a j=Gamma x j a i)
    (hB : covariantVectorGradient Gamma V x=0) :
    scalarAlong V (vectorExpansion Gamma V) x= -tensorQuad (coordinateRicci Gamma x) (V x) := …
```

### `TGLExt.CorrelatedUnitaryState` · v320 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CorrelatedUnitaryState.lean)

**def** `ChatgptAudit.Unitary022.baseWeights`

```lean
def baseWeights (u v : ℝ) : Fin 2 → ℝ := ![u^2,v^2]
```

**def** `ChatgptAudit.Unitary022.transferCoefficient`

```lean
def transferCoefficient (a b u v : ℝ) : ℝ := (a*u+b*v)^2-u^2
```

**def** `ChatgptAudit.Unitary022.pairWeights`

```lean
def pairWeights (a b frequency u v t : ℝ) : Fin 2 → ℝ :=
  ![u^2+transferCoefficient a b u v*Real.sin (frequency*t)^2,
    v^2-transferCoefficient a b u v*Real.sin (frequency*t)^2]
```

**theorem** `ChatgptAudit.Unitary022.cartesian_amplitude_square` (proof elided · prova elidida)

```lean
theorem cartesian_amplitude_square (x y : ℝ) :
    ((x:ℂ)-Complex.I*(y:ℂ))*star ((x:ℂ)-Complex.I*(y:ℂ))=(x^2+y^2:ℝ) := …
```

**theorem** `ChatgptAudit.Unitary022.first_weight_square` (proof elided · prova elidida)

```lean
theorem first_weight_square (a b frequency u v t : ℝ) :
    (u*Real.cos (frequency*t))^2+((a*u+b*v)*Real.sin (frequency*t))^2=
      pairWeights a b frequency u v t 0 := …
```

**theorem** `ChatgptAudit.Unitary022.second_weight_square` (proof elided · prova elidida)

```lean
theorem second_weight_square (a b frequency u v t : ℝ) (h : a^2+b^2=1) :
    (v*Real.cos (frequency*t))^2+((b*u-a*v)*Real.sin (frequency*t))^2=
      pairWeights a b frequency u v t 1 := …
```

**theorem** `ChatgptAudit.Unitary022.pair_amplitude_weights` (proof elided · prova elidida)

```lean
theorem pair_amplitude_weights (a b frequency u v t : ℝ) (h : a^2+b^2=1) (i : Fin 2) :
    evolvedPair a b frequency u v t i*star (evolvedPair a b frequency u v t i)=
      (pairWeights a b frequency u v t i:ℂ) := …
```

**theorem** `ChatgptAudit.Unitary022.pair_weights_nonnegative` (proof elided · prova elidida)

```lean
theorem pair_weights_nonnegative (a b frequency u v t : ℝ) (h : a^2+b^2=1) :
    ∀ i, 0≤pairWeights a b frequency u v t i := …
```

**theorem** `ChatgptAudit.Unitary022.pair_weights_normalized` (proof elided · prova elidida)

```lean
theorem pair_weights_normalized (a b frequency u v t : ℝ) (hs : u^2+v^2=1) :
    ∑ i, pairWeights a b frequency u v t i=1 := …
```

**def** `ChatgptAudit.Unitary022.correlatedAmplitude`

```lean
def correlatedAmplitude (z : Fin 2 → ℂ) : Fin 2 × Fin 2 → ℂ :=
  fun x => if x.1=x.2 then z x.1 else 0
```

**def** `ChatgptAudit.Unitary022.correlatedDensity`

```lean
def correlatedDensity (z : Fin 2 → ℂ) : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  Matrix.vecMulVec (correlatedAmplitude z) (star (correlatedAmplitude z))
```

**def** `ChatgptAudit.Unitary022.correlatedExtension`

```lean
def correlatedExtension (A : PairMatrix) : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  fun x y => if x.1=x.2 then (if y.1=y.2 then A x.1 y.1 else 0)
    else if x=y then 1 else 0
```

**theorem** `ChatgptAudit.Unitary022.correlated_extension_one` (proof elided · prova elidida)

```lean
theorem correlated_extension_one : correlatedExtension 1=1 := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_extension_product` (proof elided · prova elidida)

```lean
theorem correlated_extension_product (A B : PairMatrix) :
    correlatedExtension A*correlatedExtension B=correlatedExtension (A*B) := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_extension_adjoint` (proof elided · prova elidida)

```lean
theorem correlated_extension_adjoint (A : PairMatrix) :
    (correlatedExtension A)ᴴ=correlatedExtension Aᴴ := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_flow_unitary` (proof elided · prova elidida)

```lean
theorem correlated_flow_unitary (a b frequency t : ℝ) (h : a^2+b^2=1) :
    (correlatedExtension (pairFlow a b frequency t))ᴴ*
      correlatedExtension (pairFlow a b frequency t)=1 ∧
    correlatedExtension (pairFlow a b frequency t)*
      (correlatedExtension (pairFlow a b frequency t))ᴴ=1 := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_extension_action` (proof elided · prova elidida)

```lean
theorem correlated_extension_action (A : PairMatrix) (z : Fin 2 → ℂ) :
    correlatedExtension A *ᵥ correlatedAmplitude z=correlatedAmplitude (A *ᵥ z) := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_state_is_evolved` (proof elided · prova elidida)

```lean
theorem correlated_state_is_evolved (a b frequency u v t : ℝ) :
    correlatedAmplitude (evolvedPair a b frequency u v t)=
      correlatedExtension (pairFlow a b frequency t) *ᵥ correlatedAmplitude (initialPair u v) := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_density_positive` (proof elided · prova elidida)

```lean
theorem correlated_density_positive (z : Fin 2 → ℂ) : (correlatedDensity z).PosSemidef := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_amplitude_normalized` (proof elided · prova elidida)

```lean
theorem correlated_amplitude_normalized (z : Fin 2 → ℂ) (r : Fin 2 → ℝ)
    (hz : ∀ i, z i*star (z i)=(r i:ℂ)) (hs : ∑ i, r i=1) :
    ∑ x, correlatedAmplitude z x*star (correlatedAmplitude z x)=1 := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_density_trace` (proof elided · prova elidida)

```lean
theorem correlated_density_trace (z : Fin 2 → ℂ) (r : Fin 2 → ℝ)
    (hz : ∀ i, z i*star (z i)=(r i:ℂ)) (hs : ∑ i, r i=1) :
    Matrix.trace (correlatedDensity z)=1 := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_density_idempotent` (proof elided · prova elidida)

```lean
theorem correlated_density_idempotent (z : Fin 2 → ℂ) (r : Fin 2 → ℝ)
    (hz : ∀ i, z i*star (z i)=(r i:ℂ)) (hs : ∑ i, r i=1) :
    correlatedDensity z*correlatedDensity z=correlatedDensity z := …
```

**theorem** `ChatgptAudit.Unitary022.correlated_right_reduction` (proof elided · prova elidida)

```lean
theorem correlated_right_reduction (z : Fin 2 → ℂ) (r : Fin 2 → ℝ)
    (hz : ∀ i, z i*star (z i)=(r i:ℂ)) :
    partialTraceRight (correlatedDensity z)=Matrix.diagonal (fun i => (r i:ℂ)) := …
```

**theorem** `ChatgptAudit.Unitary022.evolved_state_valid` (proof elided · prova elidida)

```lean
theorem evolved_state_valid (a b frequency u v t : ℝ) (h : a^2+b^2=1) (hs : u^2+v^2=1) :
    let z := …
```

### `TGLExt.CovariantCurvatureBianchi` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CovariantCurvatureBianchi.lean)

**def** `ChatgptAudit.covariantCurvatureDerivative`

```lean
def covariantCurvatureDerivative (Gamma : ConnectionField4) (x : Coordinate4) (k i j : Fin 4) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  exteriorCovariantCurvatureDerivative Gamma x k i j-
    ∑ l, Gamma x k l i • coordinateCurvature Gamma x l j-
    ∑ l, Gamma x k l j • coordinateCurvature Gamma x i l
```

**def** `ChatgptAudit.lowerCovariantCurvatureDerivative`

```lean
def lowerCovariantCurvatureDerivative (g : TensorField4) (Gamma : ConnectionField4)
    (x : Coordinate4) (k a b i j : Fin 4) : ℝ :=
  (g x*covariantCurvatureDerivative Gamma x k i j) a b
```

**theorem** `ChatgptAudit.tensorFieldJet_neg` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_neg (A : TensorField4) (x : Coordinate4) (i : Fin 4) :
    tensorFieldJet (fun y => -A y) x i= -tensorFieldJet A x i := …
```

**theorem** `ChatgptAudit.covariant_tensor_skew` (proof elided · prova elidida)

```lean
theorem covariant_tensor_skew (U : Set Coordinate4) (hU : IsOpen U)
    (A : TensorField4) (Gamma : ConnectionField4) (hA : ∀ x∈U, (A x)ᵀ= -A x)
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    (covariantTensorJet (A x) (tensorFieldJet A x) (Gamma x) i)ᵀ=
      -covariantTensorJet (A x) (tensorFieldJet A x) (Gamma x) i := …
```

**theorem** `ChatgptAudit.coordinate_second_bianchi` (proof elided · prova elidida)

```lean
theorem coordinate_second_bianchi (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (x : Coordinate4) (hx : x∈U) (i j k : Fin 4) :
    covariantCurvatureDerivative Gamma x i j k+covariantCurvatureDerivative Gamma x j k i+
      covariantCurvatureDerivative Gamma x k i j=0 := …
```

**theorem** `ChatgptAudit.lower_second_bianchi` (proof elided · prova elidida)

```lean
theorem lower_second_bianchi (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ x∈U, ∀ i j l, Gamma x i l j=Gamma x j l i)
    (x : Coordinate4) (hx : x∈U) (a b i j k : Fin 4) :
    lowerCovariantCurvatureDerivative g Gamma x i a b j k+
    lowerCovariantCurvatureDerivative g Gamma x j a b k i+
    lowerCovariantCurvatureDerivative g Gamma x k a b i j=0 := …
```

**theorem** `ChatgptAudit.lower_exterior_derivative_formula` (proof elided · prova elidida)

```lean
theorem lower_exterior_derivative_formula (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U) (k i j : Fin 4) :
    covariantTensorJet (g x*coordinateCurvature Gamma x i j)
      (tensorFieldJet (fun y => g y*coordinateCurvature Gamma y i j) x) (Gamma x) k =
        g x*exteriorCovariantCurvatureDerivative Gamma x k i j := …
```

**theorem** `ChatgptAudit.lower_covariant_derivative_formula` (proof elided · prova elidida)

```lean
theorem lower_covariant_derivative_formula (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U) (k i j : Fin 4) :
    g x*covariantCurvatureDerivative Gamma x k i j =
      covariantTensorJet (g x*coordinateCurvature Gamma x i j)
        (tensorFieldJet (fun y => g y*coordinateCurvature Gamma y i j) x) (Gamma x) k-
      ∑ l, Gamma x k l i • (g x*coordinateCurvature Gamma x l j)-
      ∑ l, Gamma x k l j • (g x*coordinateCurvature Gamma x i l) := …
```

**theorem** `ChatgptAudit.lower_covariant_first_skew` (proof elided · prova elidida)

```lean
theorem lower_covariant_first_skew (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hm : MetricCompatibleOn U g Gamma) (hgs : ∀ x∈U, (g x)ᵀ=g x)
    (x : Coordinate4) (hx : x∈U) (k a b i j : Fin 4) :
    lowerCovariantCurvatureDerivative g Gamma x k a b i j=
      -lowerCovariantCurvatureDerivative g Gamma x k b a i j := …
```

**theorem** `ChatgptAudit.exterior_derivative_last_skew` (proof elided · prova elidida)

```lean
theorem exterior_derivative_last_skew (Gamma : ConnectionField4) (x : Coordinate4) (k i j : Fin 4) :
    exteriorCovariantCurvatureDerivative Gamma x k i j=
      -exteriorCovariantCurvatureDerivative Gamma x k j i := …
```

**theorem** `ChatgptAudit.covariant_derivative_last_skew` (proof elided · prova elidida)

```lean
theorem covariant_derivative_last_skew (Gamma : ConnectionField4) (x : Coordinate4) (k i j : Fin 4) :
    covariantCurvatureDerivative Gamma x k i j= -covariantCurvatureDerivative Gamma x k j i := …
```

**theorem** `ChatgptAudit.lower_covariant_last_skew` (proof elided · prova elidida)

```lean
theorem lower_covariant_last_skew (g : TensorField4) (Gamma : ConnectionField4)
    (x : Coordinate4) (k a b i j : Fin 4) :
    lowerCovariantCurvatureDerivative g Gamma x k a b i j=
      -lowerCovariantCurvatureDerivative g Gamma x k a b j i := …
```

### `TGLExt.CovariantNullPreservation` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CovariantNullPreservation.lean)

**def** `ChatgptAudit.tensorPair`

```lean
def tensorPair (g : Tensor4) (u v : Coordinate4) : ℝ := u ⬝ᵥ (g *ᵥ v)
```

**theorem** `ChatgptAudit.tensor_pair_symmetric` (proof elided · prova elidida)

```lean
theorem tensor_pair_symmetric (g : Tensor4) (hs : gᵀ=g) (u v : Coordinate4) :
    tensorPair g u v=tensorPair g v u := …
```

**theorem** `ChatgptAudit.frame_pair_entry` (proof elided · prova elidida)

```lean
theorem frame_pair_entry (g F : Tensor4) (i j : Fin 4) :
    (Fᵀ*g*F) i j=tensorPair g (fun a => F a i) (fun a => F a j) := …
```

**theorem** `ChatgptAudit.mixed_frame_pair_entry` (proof elided · prova elidida)

```lean
theorem mixed_frame_pair_entry (g B F : Tensor4) (i j : Fin 4) :
    (Fᵀ*g*B*F) i j=tensorPair g (fun a => F a i) (B.mulVec (fun a => F a j)) := …
```

**theorem** `ChatgptAudit.quad_coordinate_derivative` (proof elided · prova elidida)

```lean
theorem quad_coordinate_derivative (g : TensorField4) (V : VectorField4) (x : Coordinate4)
    (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x) (i : Fin 4) :
    coordinatePartial (fun y => tensorQuad (g y) (V y)) x i =
      tensorPair (g x) (vectorPartial V x i) (V x)+
      tensorPair (tensorFieldJet g x i) (V x) (V x)+
      tensorPair (g x) (V x) (vectorPartial V x i) := …
```

**theorem** `ChatgptAudit.metric_compatible_quad_derivative` (proof elided · prova elidida)

```lean
theorem metric_compatible_quad_derivative (U : Set Coordinate4) (g : TensorField4)
    (Gamma : ConnectionField4) (V : VectorField4) (hm : MetricCompatibleOn U g Gamma)
    (x : Coordinate4) (hx : x∈U) (hs : (g x)ᵀ=g x)
    (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x) (i : Fin 4) :
    coordinatePartial (fun y => tensorQuad (g y) (V y)) x i=
      2*tensorPair (g x) (V x) (covariantVectorDerivative Gamma V x i) := …
```

**theorem** `ChatgptAudit.null_field_covariant_pairing` (proof elided · prova elidida)

```lean
theorem null_field_covariant_pairing (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U)
    (hs : (g x)ᵀ=g x)
    (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x)
    (hn : ∀ y∈U, tensorQuad (g y) (V y)=0) (i : Fin 4) :
    tensorPair (g x) (V x) (covariantVectorDerivative Gamma V x i)=0 := …
```

**theorem** `ChatgptAudit.null_field_direction_pairing` (proof elided · prova elidida)

```lean
theorem null_field_direction_pairing (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U)
    (hs : (g x)ᵀ=g x)
    (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x)
    (hn : ∀ y∈U, tensorQuad (g y) (V y)=0) (w : Coordinate4) :
    tensorPair (g x) (V x) ((covariantVectorGradient Gamma V x).mulVec w)=0 := …
```

**theorem** `ChatgptAudit.null_field_preserves_frame_pairing` (proof elided · prova elidida)

```lean
theorem null_field_preserves_frame_pairing (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (x : Coordinate4) (hx : x∈U)
    (hs : (g x)ᵀ=g x)
    (hg : ∀ a b, DifferentiableAt ℝ (fun y => g y a b) x)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x)
    (hn : ∀ y∈U, tensorQuad (g y) (V y)=0)
    (F : Tensor4) (hF : ∀ a, F a 0=V x a) :
    (Fᵀ*g x*covariantVectorGradient Gamma V x*F) 0 1=0 := …
```

### `TGLExt.CovariantScalarConservation` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CovariantScalarConservation.lean)

**abbrev** `ChatgptAudit.Coordinate4`

```lean
abbrev Coordinate4 := Fin 4 → ℝ
```

**abbrev** `ChatgptAudit.TensorField4`

```lean
abbrev TensorField4 := Coordinate4 → Matrix (Fin 4) (Fin 4) ℝ
```

**def** `ChatgptAudit.coordinatePartial`

```lean
def coordinatePartial (f : Coordinate4 → ℝ) (x : Coordinate4) (i : Fin 4) : ℝ :=
  fderiv ℝ f x (Pi.single i 1)
```

**def** `ChatgptAudit.tensorFieldJet`

```lean
def tensorFieldJet (A : TensorField4) (x : Coordinate4) (i : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  fun j k => coordinatePartial (fun y => A y j k) x i
```

**def** `ChatgptAudit.tensorFieldDivergence`

```lean
def tensorFieldDivergence (gInv : TensorField4)
    (Gamma : Coordinate4 → Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (A : TensorField4) (x : Coordinate4) (j : Fin 4) : ℝ :=
  tensorJetDivergence (gInv x) (A x) (tensorFieldJet A x) (Gamma x) j
```

**theorem** `ChatgptAudit.coordinatePartial_mul` (proof elided · prova elidida)

```lean
theorem coordinatePartial_mul (f g : Coordinate4 → ℝ) (x : Coordinate4)
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) (i : Fin 4) :
    coordinatePartial (fun y => f y*g y) x i = coordinatePartial f x i*g x+f x*coordinatePartial g x i := …
```

**theorem** `ChatgptAudit.tensorFieldJet_smul` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_smul (f : Coordinate4 → ℝ) (g : TensorField4) (x : Coordinate4)
    (hf : DifferentiableAt ℝ f x) (hg : ∀ j k, DifferentiableAt ℝ (fun y => g y j k) x) :
    tensorFieldJet (fun y => f y • g y) x =
      fun i => coordinatePartial f x i • g x+f x • tensorFieldJet g x i := …
```

**theorem** `ChatgptAudit.tensorFieldJet_congr_on` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_congr_on (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : Set.EqOn A B U) (x : Coordinate4) (hx : x∈U) :
    tensorFieldJet A x=tensorFieldJet B x := …
```

**theorem** `ChatgptAudit.tensorFieldDivergence_congr_on` (proof elided · prova elidida)

```lean
theorem tensorFieldDivergence_congr_on (U : Set Coordinate4) (hU : IsOpen U)
    (gInv : TensorField4) (Gamma : Coordinate4 → Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (A B : TensorField4) (hAB : Set.EqOn A B U) (x : Coordinate4) (hx : x∈U) :
    tensorFieldDivergence gInv Gamma A x=tensorFieldDivergence gInv Gamma B x := …
```

**theorem** `ChatgptAudit.tensorFieldJet_symmetric_on` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_symmetric_on (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hg : ∀ x∈U, (g x)ᵀ=g x) (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    (tensorFieldJet g x i)ᵀ=tensorFieldJet g x i := …
```

**theorem** `ChatgptAudit.partials_zero_implies_fderiv_zero` (proof elided · prova elidida)

```lean
theorem partials_zero_implies_fderiv_zero (f : Coordinate4 → ℝ) (x : Coordinate4)
    (hz : ∀ i, coordinatePartial f x i=0) : fderiv ℝ f x=0 := …
```

**theorem** `ChatgptAudit.pure_trace_field_divergence` (proof elided · prova elidida)

```lean
theorem pure_trace_field_divergence (g gInv : TensorField4)
    (Gamma : Coordinate4 → Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (f : Coordinate4 → ℝ) (x : Coordinate4)
    (hf : DifferentiableAt ℝ f x) (hg : ∀ j k, DifferentiableAt ℝ (fun y => g y j k) x)
    (hInv : gInv x*g x=1)
    (hmetric : ∀ i, covariantTensorJet (g x) (tensorFieldJet g x) (Gamma x) i=0) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (fun y => f y • g y) x j=coordinatePartial f x j := …
```

**theorem** `ChatgptAudit.conserved_pure_trace_is_constant` (proof elided · prova elidida)

```lean
theorem conserved_pure_trace_is_constant (U : Set Coordinate4) (hU : IsOpen U)
    (hconn : IsPreconnected U) (g gInv : TensorField4)
    (Gamma : Coordinate4 → Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (f : Coordinate4 → ℝ) (hf : DifferentiableOn ℝ f U)
    (hg : ∀ j k, DifferentiableOn ℝ (fun y => g y j k) U)
    (hInv : ∀ x∈U, gInv x*g x=1)
    (hmetric : ∀ x∈U, ∀ i, covariantTensorJet (g x) (tensorFieldJet g x) (Gamma x) i=0)
    (hdiv : ∀ x∈U, ∀ j, tensorFieldDivergence gInv Gamma (fun y => f y • g y) x j=0) :
    ∃ c : ℝ, ∀ x∈U, f x=c := …
```

### `TGLExt.CovariantVectorCalculus` · v320 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CovariantVectorCalculus.lean)

**abbrev** `ChatgptAudit.VectorField4`

```lean
abbrev VectorField4 := Coordinate4 → Coordinate4
```

**def** `ChatgptAudit.SmoothVectorOn`

```lean
def SmoothVectorOn (U : Set Coordinate4) (V : VectorField4) : Prop :=
  ∀ a, ContDiffOn ℝ ∞ (fun x => V x a) U
```

**def** `ChatgptAudit.vectorPartial`

```lean
def vectorPartial (V : VectorField4) (x : Coordinate4) (i : Fin 4) : Coordinate4 :=
  fun a => coordinatePartial (fun y => V y a) x i
```

**def** `ChatgptAudit.covariantVectorDerivative`

```lean
def covariantVectorDerivative (Gamma : ConnectionField4) (V : VectorField4)
    (x : Coordinate4) (i : Fin 4) : Coordinate4 :=
  vectorPartial V x i+(Gamma x i).mulVec (V x)
```

**def** `ChatgptAudit.covariantVectorGradient`

```lean
def covariantVectorGradient (Gamma : ConnectionField4) (V : VectorField4)
    (x : Coordinate4) : Tensor4 :=
  fun a i => covariantVectorDerivative Gamma V x i a
```

**def** `ChatgptAudit.mixedCovariantDerivative`

```lean
def mixedCovariantDerivative (Gamma : ConnectionField4) (B : TensorField4)
    (x : Coordinate4) (i : Fin 4) : Tensor4 :=
  tensorFieldJet B x i+Gamma x i*B x-B x*Gamma x i
```

**def** `ChatgptAudit.vectorExpansion`

```lean
def vectorExpansion (Gamma : ConnectionField4) (V : VectorField4) (x : Coordinate4) : ℝ :=
  Matrix.trace (covariantVectorGradient Gamma V x)
```

**def** `ChatgptAudit.vectorAcceleration`

```lean
def vectorAcceleration (Gamma : ConnectionField4) (V : VectorField4) (x : Coordinate4) : Coordinate4 :=
  (covariantVectorGradient Gamma V x).mulVec (V x)
```

**def** `ChatgptAudit.scalarAlong`

```lean
def scalarAlong (V : VectorField4) (f : Coordinate4 → ℝ) (x : Coordinate4) : ℝ :=
  ∑ i, V x i*coordinatePartial f x i
```

**theorem** `ChatgptAudit.smooth_vector_differentiableAt` (proof elided · prova elidida)

```lean
theorem smooth_vector_differentiableAt (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (hV : SmoothVectorOn U V) (x : Coordinate4) (hx : x∈U) :
    ∀ a, DifferentiableAt ℝ (fun y => V y a) x := …
```

**theorem** `ChatgptAudit.vectorPartial_smooth` (proof elided · prova elidida)

```lean
theorem vectorPartial_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (hV : SmoothVectorOn U V) (i : Fin 4) :
    SmoothVectorOn U (fun x => vectorPartial V x i) := …
```

**theorem** `ChatgptAudit.vectorPartial_add` (proof elided · prova elidida)

```lean
theorem vectorPartial_add (V W : VectorField4) (x : Coordinate4)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x)
    (hW : ∀ a, DifferentiableAt ℝ (fun y => W y a) x) (i : Fin 4) :
    vectorPartial (fun y => V y+W y) x i=vectorPartial V x i+vectorPartial W x i := …
```

**theorem** `ChatgptAudit.vectorPartial_mulVec` (proof elided · prova elidida)

```lean
theorem vectorPartial_mulVec (A : TensorField4) (V : VectorField4) (x : Coordinate4)
    (hA : ∀ a b, DifferentiableAt ℝ (fun y => A y a b) x)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x) (i : Fin 4) :
    vectorPartial (fun y => (A y).mulVec (V y)) x i=
      (tensorFieldJet A x i).mulVec (V x)+(A x).mulVec (vectorPartial V x i) := …
```

**theorem** `ChatgptAudit.matrix_mulVec_smooth` (proof elided · prova elidida)

```lean
theorem matrix_mulVec_smooth (U : Set Coordinate4) (A : TensorField4) (V : VectorField4)
    (hA : SmoothMatrixOn U A) (hV : SmoothVectorOn U V) :
    SmoothVectorOn U (fun x => (A x).mulVec (V x)) := …
```

**theorem** `ChatgptAudit.covariantVectorDerivative_smooth` (proof elided · prova elidida)

```lean
theorem covariantVectorDerivative_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V) (i : Fin 4) :
    SmoothVectorOn U (fun x => covariantVectorDerivative Gamma V x i) := …
```

**theorem** `ChatgptAudit.covariantVectorGradient_smooth` (proof elided · prova elidida)

```lean
theorem covariantVectorGradient_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V) :
    SmoothMatrixOn U (covariantVectorGradient Gamma V) := …
```

**theorem** `ChatgptAudit.vectorPartial_commute` (proof elided · prova elidida)

```lean
theorem vectorPartial_commute (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (hV : SmoothVectorOn U V) (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    vectorPartial (fun y => vectorPartial V y j) x i=
      vectorPartial (fun y => vectorPartial V y i) x j := …
```

**theorem** `ChatgptAudit.scalarAlong_eq_fderiv` (proof elided · prova elidida)

```lean
theorem scalarAlong_eq_fderiv (V : VectorField4) (f : Coordinate4 → ℝ) (x : Coordinate4) :
    scalarAlong V f x=fderiv ℝ f x (V x) := …
```

**theorem** `ChatgptAudit.vectorPartial_congr_on` (proof elided · prova elidida)

```lean
theorem vectorPartial_congr_on (U : Set Coordinate4) (hU : IsOpen U)
    (V W : VectorField4) (hVW : Set.EqOn V W U) (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    vectorPartial V x i=vectorPartial W x i := …
```

### `TGLExt.CovectorStressCalculus` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CovectorStressCalculus.lean)

**def** `ChatgptAudit.Coherent023.covectorDerivative`

```lean
def covectorDerivative (Gamma : ConnectionField4) (w : CovectorField4)
    (x : Coordinate4) (i : Fin 4) : Coordinate4 :=
  vectorPartial w x i-(Gamma x i)ᵀ *ᵥ w x
```

**def** `ChatgptAudit.Coherent023.covectorDivergence`

```lean
def covectorDivergence (gInv : TensorField4) (Gamma : ConnectionField4)
    (w : CovectorField4) (x : Coordinate4) : ℝ :=
  ∑ i, ∑ k, gInv x i k*covectorDerivative Gamma w x i k
```

**theorem** `ChatgptAudit.Coherent023.outer_field_jet` (proof elided · prova elidida)

```lean
theorem outer_field_jet (w : CovectorField4) (x : Coordinate4)
    (hw : ∀ j, DifferentiableAt ℝ (fun y => w y j) x) (i : Fin 4) :
    tensorFieldJet (fun y => Matrix.vecMulVec (w y) (w y)) x i=
      Matrix.vecMulVec (vectorPartial w x i) (w x)+
        Matrix.vecMulVec (w x) (vectorPartial w x i) := …
```

**theorem** `ChatgptAudit.Coherent023.outer_field_covariant` (proof elided · prova elidida)

```lean
theorem outer_field_covariant (Gamma : ConnectionField4) (w : CovectorField4) (x : Coordinate4)
    (hw : ∀ j, DifferentiableAt ℝ (fun y => w y j) x) (i : Fin 4) :
    covariantTensorJet (Matrix.vecMulVec (w x) (w x))
      (tensorFieldJet (fun y => Matrix.vecMulVec (w y) (w y)) x) (Gamma x) i=
      Matrix.vecMulVec (covectorDerivative Gamma w x i) (w x)+
        Matrix.vecMulVec (w x) (covectorDerivative Gamma w x i) := …
```

**theorem** `ChatgptAudit.Coherent023.outer_field_divergence` (proof elided · prova elidida)

```lean
theorem outer_field_divergence (gInv : TensorField4) (Gamma : ConnectionField4)
    (w : CovectorField4) (x : Coordinate4)
    (hw : ∀ j, DifferentiableAt ℝ (fun y => w y j) x) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (fun y => Matrix.vecMulVec (w y) (w y)) x j=
      covectorDivergence gInv Gamma w x*w x j+
        ∑ i, ∑ k, gInv x i k*w x k*covectorDerivative Gamma w x i j := …
```

**theorem** `ChatgptAudit.Coherent023.covector_squared_differentiable` (proof elided · prova elidida)

```lean
theorem covector_squared_differentiable (gInv : TensorField4) (w : CovectorField4) (x : Coordinate4)
    (hgi : ∀ i j, DifferentiableAt ℝ (fun y => gInv y i j) x)
    (hw : ∀ j, DifferentiableAt ℝ (fun y => w y j) x) :
    DifferentiableAt ℝ (fun y => tensorQuad (gInv y) (w y)) x := …
```

**theorem** `ChatgptAudit.Coherent023.covector_squared_derivative` (proof elided · prova elidida)

```lean
theorem covector_squared_derivative (gInv : TensorField4) (Gamma : ConnectionField4)
    (w : CovectorField4) (x : Coordinate4)
    (hgi : ∀ i j, DifferentiableAt ℝ (fun y => gInv y i j) x)
    (hw : ∀ j, DifferentiableAt ℝ (fun y => w y j) x)
    (hs : (gInv x)ᵀ=gInv x) (i : Fin 4)
    (hd : tensorFieldJet gInv x i= -Gamma x i*gInv x-gInv x*(Gamma x i)ᵀ) :
    coordinatePartial (fun y => tensorQuad (gInv y) (w y)) x i=
      2*(∑ j, ∑ k, gInv x j k*w x k*covectorDerivative Gamma w x i j) := …
```

**theorem** `ChatgptAudit.Coherent023.coordinate_partial_half` (proof elided · prova elidida)

```lean
theorem coordinate_partial_half (f : Coordinate4 → ℝ) (x : Coordinate4)
    (hf : DifferentiableAt ℝ f x) (i : Fin 4) :
    coordinatePartial (fun y => f y/2) x i=coordinatePartial f x i/2 := …
```

### `TGLExt.CurvatureControls` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CurvatureControls.lean)

**def** `ChatgptAudit.controlConformalFactor`

```lean
def controlConformalFactor (x : Coordinate4) : ℝ := Real.exp (2*x 0)
```

**def** `ChatgptAudit.controlConformalMetric`

```lean
def controlConformalMetric (x : Coordinate4) : Tensor4 := controlConformalFactor x • eta4
```

**def** `ChatgptAudit.controlConformalInverse`

```lean
def controlConformalInverse (x : Coordinate4) : Tensor4 := (controlConformalFactor x)⁻¹ • eta4
```

**def** `ChatgptAudit.controlConformalConnection`

```lean
def controlConformalConnection (_x : Coordinate4) : ConnectionMatrix4 :=
  fun i a b => if i=0 then (if a=b then 1 else 0)
    else if (a=0 ∧ b=i) ∨ (a=i ∧ b=0) then 1 else 0
```

**theorem** `ChatgptAudit.control_factor_partial` (proof elided · prova elidida)

```lean
theorem control_factor_partial (x : Coordinate4) (i : Fin 4) :
    coordinatePartial controlConformalFactor x i=
      2*controlConformalFactor x*(Pi.single i (1:ℝ) : Coordinate4) 0 := …
```

**theorem** `ChatgptAudit.control_conformal_metric_jet` (proof elided · prova elidida)

```lean
theorem control_conformal_metric_jet (x : Coordinate4) (i : Fin 4) :
    tensorFieldJet controlConformalMetric x i=
      (2*controlConformalFactor x*(Pi.single i (1:ℝ) : Coordinate4) 0) • eta4 := …
```

**theorem** `ChatgptAudit.control_conformal_levi_civita` (proof elided · prova elidida)

```lean
theorem control_conformal_levi_civita (x : Coordinate4) :
    leviCivitaField controlConformalMetric controlConformalInverse x=controlConformalConnection x := …
```

**theorem** `ChatgptAudit.control_conformal_curvature_nonzero` (proof elided · prova elidida)

```lean
theorem control_conformal_curvature_nonzero (x : Coordinate4) :
    coordinateCurvature (leviCivitaField controlConformalMetric controlConformalInverse) x 1 2 1 2=1 := …
```

**theorem** `ChatgptAudit.control_conformal_ricci` (proof elided · prova elidida)

```lean
theorem control_conformal_ricci (x : Coordinate4) :
    coordinateRicci (leviCivitaField controlConformalMetric controlConformalInverse) x=
      Matrix.diagonal ![0,2,2,2] := …
```

**theorem** `ChatgptAudit.control_conformal_einstein` (proof elided · prova elidida)

```lean
theorem control_conformal_einstein (x : Coordinate4) :
    geometricEinsteinTensor controlConformalMetric controlConformalInverse
      (leviCivitaField controlConformalMetric controlConformalInverse) x=Matrix.diagonal ![3,-1,-1,-1] := …
```

**theorem** `ChatgptAudit.control_conformal_not_pure_trace` (proof elided · prova elidida)

```lean
theorem control_conformal_not_pure_trace (x : Coordinate4) :
    ¬ ∃ c : ℝ, geometricEinsteinTensor controlConformalMetric controlConformalInverse
      (leviCivitaField controlConformalMetric controlConformalInverse) x=c • controlConformalMetric x := …
```

### `TGLExt.CurvatureJetAlgebra` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CurvatureJetAlgebra.lean)

**abbrev** `ChatgptAudit.ConnectionMatrix4`

```lean
abbrev ConnectionMatrix4 := Fin 4 → Matrix (Fin 4) (Fin 4) ℝ
```

**abbrev** `ChatgptAudit.ConnectionDerivative4`

```lean
abbrev ConnectionDerivative4 := Fin 4 → ConnectionMatrix4
```

**abbrev** `ChatgptAudit.ConnectionSecondDerivative4`

```lean
abbrev ConnectionSecondDerivative4 := Fin 4 → ConnectionDerivative4
```

**def** `ChatgptAudit.connectionCurvatureJet`

```lean
def connectionCurvatureJet (Gamma : ConnectionMatrix4) (dGamma : ConnectionDerivative4)
    (i j : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  dGamma i j-dGamma j i+Gamma i*Gamma j-Gamma j*Gamma i
```

**def** `ChatgptAudit.curvatureDerivativeJet`

```lean
def curvatureDerivativeJet (Gamma : ConnectionMatrix4) (dGamma : ConnectionDerivative4)
    (ddGamma : ConnectionSecondDerivative4) (k i j : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  ddGamma k i j-ddGamma k j i+dGamma k i*Gamma j+Gamma i*dGamma k j-
    dGamma k j*Gamma i-Gamma j*dGamma k i
```

**def** `ChatgptAudit.exteriorCurvatureDerivativeJet`

```lean
def exteriorCurvatureDerivativeJet (Gamma : ConnectionMatrix4) (dGamma : ConnectionDerivative4)
    (ddGamma : ConnectionSecondDerivative4) (k i j : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  curvatureDerivativeJet Gamma dGamma ddGamma k i j+
    Gamma k*connectionCurvatureJet Gamma dGamma i j-
    connectionCurvatureJet Gamma dGamma i j*Gamma k
```

**theorem** `ChatgptAudit.curvature_jet_antisymmetric` (proof elided · prova elidida)

```lean
theorem curvature_jet_antisymmetric (Gamma : ConnectionMatrix4) (dGamma : ConnectionDerivative4)
    (i j : Fin 4) : connectionCurvatureJet Gamma dGamma i j = -connectionCurvatureJet Gamma dGamma j i := …
```

**theorem** `ChatgptAudit.exterior_bianchi_jet` (proof elided · prova elidida)

```lean
theorem exterior_bianchi_jet (Gamma : ConnectionMatrix4) (dGamma : ConnectionDerivative4)
    (ddGamma : ConnectionSecondDerivative4) (hs : ∀ i j k, ddGamma i j k=ddGamma j i k)
    (i j k : Fin 4) :
    exteriorCurvatureDerivativeJet Gamma dGamma ddGamma i j k+
    exteriorCurvatureDerivativeJet Gamma dGamma ddGamma j k i+
    exteriorCurvatureDerivativeJet Gamma dGamma ddGamma k i j=0 := …
```

**theorem** `ChatgptAudit.first_bianchi_jet` (proof elided · prova elidida)

```lean
theorem first_bianchi_jet (Gamma : ConnectionMatrix4) (dGamma : ConnectionDerivative4)
    (ht : ∀ i j l, Gamma i l j=Gamma j l i)
    (hdt : ∀ k i j l, dGamma k i l j=dGamma k j l i) (i j k a : Fin 4) :
    connectionCurvatureJet Gamma dGamma i j a k+
    connectionCurvatureJet Gamma dGamma j k a i+
    connectionCurvatureJet Gamma dGamma k i a j=0 := …
```

**theorem** `ChatgptAudit.curvature_jet_metric_skew` (proof elided · prova elidida)

```lean
theorem curvature_jet_metric_skew
    (g : Matrix (Fin 4) (Fin 4) ℝ) (dg : ConnectionMatrix4)
    (ddg : ConnectionDerivative4) (Gamma : ConnectionMatrix4) (dGamma : ConnectionDerivative4)
    (hm : ∀ i, dg i=(Gamma i)ᵀ*g+g*Gamma i)
    (hdm : ∀ k i, ddg k i=(dGamma k i)ᵀ*g+(Gamma i)ᵀ*dg k+dg k*Gamma i+g*dGamma k i)
    (hdd : ∀ i j, ddg i j=ddg j i) (i j : Fin 4) :
    (connectionCurvatureJet Gamma dGamma i j)ᵀ*g+g*connectionCurvatureJet Gamma dGamma i j=0 := …
```

**theorem** `ChatgptAudit.curvature_pair_symmetry_from_identities` (proof elided · prova elidida)

```lean
theorem curvature_pair_symmetry_from_identities (R : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hfirst : ∀ a b c d, R a b c d= -R b a c d)
    (hlast : ∀ a b c d, R a b c d= -R a b d c)
    (hcyclic : ∀ a b c d, R a b c d+R a c d b+R a d b c=0)
    (a b c d : Fin 4) : R a b c d=R c d a b := …
```

### `TGLExt.CyclicExpectationObstruction` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CyclicExpectationObstruction.lean)

**structure** `ChatgptAudit.SubalgebraExpectationInput`

```lean
structure SubalgebraExpectationInput (P : SiteProfile)
    (N : StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P)) where
  E : (TowerHilbert P →L[ℂ] TowerHilbert P) → (TowerHilbert P →L[ℂ] TowerHilbert P)
  into : ∀ x ∈ theFactorObject P, E x ∈ N
  fixes : ∀ x ∈ N, E x=x
  ortho : ∀ x ∈ theFactorObject P, ∀ b ∈ N, omegaState P (star b*(x-E x))=0
```

**theorem** `ChatgptAudit.cyclic_expectation_forces_identity` (proof elided · prova elidida)

```lean
theorem cyclic_expectation_forces_identity
    (N : StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hNM : ∀ x ∈ N, x ∈ theFactorObject P) (F : SubalgebraExpectationInput P N)
    (hcyclic : Dense ((fun x : TowerHilbert P →L[ℂ] TowerHilbert P => x (hOmega P)) '' (N : Set _)))
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P) : F.E x=x := …
```

**theorem** `ChatgptAudit.cyclic_expectation_forces_full_algebra` (proof elided · prova elidida)

```lean
theorem cyclic_expectation_forces_full_algebra
    (N : StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hNM : ∀ x ∈ N, x ∈ theFactorObject P) (F : SubalgebraExpectationInput P N)
    (hcyclic : Dense ((fun x : TowerHilbert P →L[ℂ] TowerHilbert P => x (hOmega P)) '' (N : Set _))) :
    ∀ x, x ∈ N ↔ x ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.proper_expected_subalgebra_not_cyclic` (proof elided · prova elidida)

```lean
theorem proper_expected_subalgebra_not_cyclic
    (N : StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hNM : ∀ x ∈ N, x ∈ theFactorObject P) (F : SubalgebraExpectationInput P N)
    (hproper : ∃ x ∈ theFactorObject P, x ∉ N) :
    ¬ Dense ((fun x : TowerHilbert P →L[ℂ] TowerHilbert P => x (hOmega P)) '' (N : Set _)) := …
```

### `TGLExt.DiagonalOperator` · v320 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DiagonalOperator.lean)

**def** `ChatgptAudit.diagonalSeq`

```lean
def diagonalSeq (d : ℕ → ℝ) (x : ellTwo) : ℕ → ℂ := fun n => (d n : ℂ) * x n
```

**def** `ChatgptAudit.diagonalDomain`

```lean
def diagonalDomain (d : ℕ → ℝ) : Submodule ℂ ellTwo where
  carrier := {x | Memℓp (diagonalSeq d x) 2}
  zero_mem' := by
    have h : diagonalSeq d (0 : ellTwo) = 0 := by
      funext n
      simp [diagonalSeq]
    show Memℓp (diagonalSeq d 0) 2
    rw [h]
    exact zero_memℓp
  add_mem' := by
    intro a b ha hb
    have h : diagonalSeq d (a + b) = diagonalSeq d a + diagonalSeq d b := by
      funext n
      simp [diagonalSeq, mul_add]
    show Memℓp (diagonalSeq d (a + b)) 2
    rw [h]
    exact (ha : Memℓp (diagonalSeq d a) 2).add hb
  smul_mem' := by
    intro c x hx
    have h : diagonalSeq d (c • x) = c • diagonalSeq d x := by
      funext n
      simp only [diagonalSeq, lp.coeFn_smul, Pi.smul_apply, smul_eq_mul]
      ring
    show Memℓp (diagonalSeq d (c • x)) 2
    rw [h]
    exact (hx : Memℓp (diagonalSeq d x) 2).const_smul c
```

**def** `ChatgptAudit.diagonalOp`

```lean
def diagonalOp (d : ℕ → ℝ) : ellTwo →ₗ.[ℂ] ellTwo where
  domain := diagonalDomain d
  toFun :=
    { toFun := fun x => (⟨diagonalSeq d (x : ellTwo), x.property⟩ : ellTwo)
      map_add' := fun x y => by
        apply Subtype.ext
        funext n
        show (d n : ℂ) * ((x : ellTwo) + (y : ellTwo)) n =
          (d n : ℂ) * (x : ellTwo) n + (d n : ℂ) * (y : ellTwo) n
        rw [lp.coeFn_add]
        simp [mul_add]
      map_smul' := fun c x => by
        apply Subtype.ext
        funext n
        show (d n : ℂ) * (c • (x : ellTwo)) n = c • ((d n : ℂ) * (x : ellTwo) n)
        rw [lp.coeFn_smul]
        simp only [Pi.smul_apply, smul_eq_mul]
        ring }
```

**theorem** `ChatgptAudit.diagonalOp_apply` (proof elided · prova elidida)

```lean
theorem diagonalOp_apply (d : ℕ → ℝ) (x : (diagonalOp d).domain) (n : ℕ) :
    (diagonalOp d x : ellTwo) n = (d n : ℂ) * (x : ellTwo) n := …
```

**theorem** `ChatgptAudit.diagonalOp_symmetric` (proof elided · prova elidida)

```lean
theorem diagonalOp_symmetric (d : ℕ → ℝ) :
    (diagonalOp d).IsFormalAdjoint (diagonalOp d) := …
```

**theorem** `ChatgptAudit.single_mem_diagonalDomain` (proof elided · prova elidida)

```lean
theorem single_mem_diagonalDomain (d : ℕ → ℝ) (k : ℕ) :
    inscriptions k ∈ diagonalDomain d := …
```

**theorem** `ChatgptAudit.diagonalOp_single` (proof elided · prova elidida)

```lean
theorem diagonalOp_single (d : ℕ → ℝ) (m : ℕ) :
    diagonalOp d ⟨inscriptions m, single_mem_diagonalDomain d m⟩ =
      (d m : ℂ) • inscriptions m := …
```

**theorem** `ChatgptAudit.diagonalDomain_dense` (proof elided · prova elidida)

```lean
theorem diagonalDomain_dense (d : ℕ → ℝ) : Dense (diagonalDomain d : Set ellTwo) := …
```

**theorem** `ChatgptAudit.diagonalAdjoint_coordinates` (proof elided · prova elidida)

> O domínio do adjunto é identificado por testes nas coordenadas, sem estimativa omitida.

```lean
theorem diagonalAdjoint_coordinates (d : ℕ → ℝ)
    (y : (LinearPMap.adjoint (diagonalOp d)).domain) (n : ℕ) :
    (LinearPMap.adjoint (diagonalOp d) y : ellTwo) n =
      (d n : ℂ) * (y : ellTwo) n := …
```

**theorem** `ChatgptAudit.diagonalAdjoint_domain_le` (proof elided · prova elidida)

```lean
theorem diagonalAdjoint_domain_le (d : ℕ → ℝ) :
    (LinearPMap.adjoint (diagonalOp d)).domain ≤ (diagonalOp d).domain := …
```

**theorem** `ChatgptAudit.diagonalOp_selfadjoint` (proof elided · prova elidida)

```lean
theorem diagonalOp_selfadjoint (d : ℕ → ℝ) : IsSelfAdjoint (diagonalOp d) := …
```

**theorem** `ChatgptAudit.diagonalOp_positive` (proof elided · prova elidida)

```lean
theorem diagonalOp_positive (d : ℕ → ℝ) (hd : ∀ n, 0 ≤ d n)
    (x : (diagonalOp d).domain) :
    0 ≤ (inner ℂ (x : ellTwo) (diagonalOp d x)).re := …
```

**theorem** `ChatgptAudit.diagonal_square_selfadjoint` (proof elided · prova elidida)

```lean
theorem diagonal_square_selfadjoint (d : ℕ → ℝ) :
    IsSelfAdjoint (diagonalOp (fun n => (d n) ^ 2)) := …
```

**theorem** `ChatgptAudit.diagonal_square_positive` (proof elided · prova elidida)

```lean
theorem diagonal_square_positive (d : ℕ → ℝ)
    (x : (diagonalOp (fun n => (d n) ^ 2)).domain) :
    0 ≤ (inner ℂ (x : ellTwo) (diagonalOp (fun n => (d n) ^ 2) x)).re := …
```

### `TGLExt.DiagonalRelativeEntropy` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DiagonalRelativeEntropy.lean)

**def** `ChatgptAudit.Micro021.diagonalRelativeEntropy`

```lean
def diagonalRelativeEntropy (r p : ι → ℝ) : ℝ :=
  ∑ i, r i*(Real.log (r i)-Real.log (p i))
```

**def** `ChatgptAudit.Micro021.modularIncrement`

```lean
def modularIncrement (p r : ι → ℝ) : ℝ :=
  ∑ i, (r i-p i)*(-Real.log (p i))
```

**def** `ChatgptAudit.Micro021.diagonalFisher`

```lean
def diagonalFisher (p q : ι → ℝ) : ℝ := ∑ i, q i^2/p i
```

**theorem** `ChatgptAudit.Micro021.relative_entropy_identity` (proof elided · prova elidida)

```lean
theorem relative_entropy_identity (r p : ι → ℝ) :
    diagonalRelativeEntropy r p=modularIncrement p r-(finiteEntropy r-finiteEntropy p) := …
```

**theorem** `ChatgptAudit.Micro021.relative_entropy_self` (proof elided · prova elidida)

```lean
theorem relative_entropy_self (p : ι → ℝ) : diagonalRelativeEntropy p p=0 := …
```

**theorem** `ChatgptAudit.Micro021.modular_increment_self` (proof elided · prova elidida)

```lean
theorem modular_increment_self (p : ι → ℝ) : modularIncrement p p=0 := …
```

**theorem** `ChatgptAudit.Micro021.diagonal_fisher_nonneg` (proof elided · prova elidida)

```lean
theorem diagonal_fisher_nonneg (p q : ι → ℝ) (hp : ∀ i, 0<p i) :
    0≤diagonalFisher p q := …
```

**theorem** `ChatgptAudit.Micro021.diagonal_fisher_zero_iff` (proof elided · prova elidida)

```lean
theorem diagonal_fisher_zero_iff (p q : ι → ℝ) (hp : ∀ i, 0<p i) :
    diagonalFisher p q=0 ↔ q=0 := …
```

**theorem** `ChatgptAudit.Micro021.diagonal_fisher_pos_iff` (proof elided · prova elidida)

```lean
theorem diagonal_fisher_pos_iff (p q : ι → ℝ) (hp : ∀ i, 0<p i) :
    0<diagonalFisher p q ↔ q≠0 := …
```

### `TGLExt.DiagonalStateCurve` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DiagonalStateCurve.lean)

**structure** `ChatgptAudit.Micro021.DiagonalStateCurve`

```lean
structure DiagonalStateCurve (p : ι → ℝ) where
  weights : ℝ → ι → ℝ
  tangent : ℝ → ι → ℝ
  at_zero : ∀ i, weights 0 i=p i
  trace_one : ∀ t, ∑ i, weights t i=1
  derivative_zero : ∀ i, HasDerivAt (fun t => weights t i) (tangent 0 i) 0
  derivative_past : ∀ᶠ t in 𝓝[<] (0:ℝ), ∀ i,
    HasDerivAt (fun s => weights s i) (tangent t i) t
  tangent_continuous : ∀ i, ContinuousAt (fun t => tangent t i) 0
```

**def** `ChatgptAudit.Micro021.relativeEntropyRate`

```lean
def relativeEntropyRate (t : ℝ) : ℝ :=
  ∑ i, X.tangent t i*(Real.log (X.weights t i)-Real.log (p i))
```

**theorem** `ChatgptAudit.Micro021.state_curve_base_normalized` (proof elided · prova elidida)

```lean
theorem state_curve_base_normalized : ∑ i, p i=1 := …
```

**theorem** `ChatgptAudit.Micro021.state_curve_positive_near` (proof elided · prova elidida)

```lean
theorem state_curve_positive_near (hp : ∀ i, 0<p i) :
    ∀ᶠ t in 𝓝 (0:ℝ), ∀ i, 0<X.weights t i := …
```

**theorem** `ChatgptAudit.Micro021.state_curve_tangent_trace` (proof elided · prova elidida)

```lean
theorem state_curve_tangent_trace (t : ℝ)
    (hd : ∀ i, HasDerivAt (fun s => X.weights s i) (X.tangent t i) t) :
    ∑ i, X.tangent t i=0 := …
```

**theorem** `ChatgptAudit.Micro021.relative_curve_derivative` (proof elided · prova elidida)

```lean
theorem relative_curve_derivative (t : ℝ) (hw : ∀ i, 0<X.weights t i)
    (hd : ∀ i, HasDerivAt (fun s => X.weights s i) (X.tangent t i) t) :
    HasDerivAt (fun s => diagonalRelativeEntropy (X.weights s) p) (relativeEntropyRate X t) t := …
```

**theorem** `ChatgptAudit.Micro021.relative_curve_derivative_zero` (proof elided · prova elidida)

```lean
theorem relative_curve_derivative_zero (hp : ∀ i, 0<p i) :
    HasDerivAt (fun t => diagonalRelativeEntropy (X.weights t) p) 0 0 := …
```

**theorem** `ChatgptAudit.Micro021.relative_curve_continuous_zero` (proof elided · prova elidida)

```lean
theorem relative_curve_continuous_zero (hp : ∀ i, 0<p i) :
    ContinuousAt (fun t => diagonalRelativeEntropy (X.weights t) p) 0 := …
```

**theorem** `ChatgptAudit.Micro021.relative_curve_derivative_past` (proof elided · prova elidida)

```lean
theorem relative_curve_derivative_past (hp : ∀ i, 0<p i) :
    ∀ᶠ t in 𝓝[<] (0:ℝ),
      HasDerivAt (fun s => diagonalRelativeEntropy (X.weights s) p) (relativeEntropyRate X t) t := …
```

### `TGLExt.DifferentialFlowExistence` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DifferentialFlowExistence.lean)

**theorem** `ChatgptAudit.Flow016.eventually_flow_rectangle` (proof elided · prova elidida)

```lean
theorem eventually_flow_rectangle (p : E) (P : E × ℝ → Prop)
    (hP : ∀ᶠ z in 𝓝 (p,(0:ℝ)), P z) :
    ∃ radius > (0:ℝ), ∀ q∈Metric.ball p radius, ∀ t∈Ioo (-radius) radius, P (q,t) := …
```

**structure** `ChatgptAudit.Flow016.LipschitzLocalFlow`

```lean
structure LipschitzLocalFlow (f : E → E) (Q : Set E) (p : E) where
  radius : ℝ
  radius_positive : 0 < radius
  constant : NNReal
  flow : E × ℝ → E
  initial : ∀ q∈Metric.ball p radius, flow (q,0)=q
  derivative : ∀ q∈Metric.ball p radius, ∀ t∈Ioo (-radius) radius,
    HasDerivAt (fun s => flow (q,s)) (f (flow (q,t))) t
  stays : ∀ q∈Metric.ball p radius, ∀ t∈Ioo (-radius) radius, flow (q,t)∈Q
  continuous : ContinuousOn flow (Metric.ball p radius ×ˢ Ioo (-radius) radius)
  lipschitz : ∀ t∈Ioo (-radius) radius,
    LipschitzOnWith constant (fun q => flow (q,t)) (Metric.ball p radius)
```

**def** `ChatgptAudit.Flow016.lipschitzLocalFlow`

```lean
def lipschitzLocalFlow (Q : Set E) (hQ : IsOpen Q) (f : E → E)
    (p : E) (hp : p∈Q) (hf : ContDiffAt ℝ 1 f p) : LipschitzLocalFlow f Q p := …
```

**theorem** `ChatgptAudit.Flow016.flow_initial_distance_bound` (proof elided · prova elidida)

```lean
theorem flow_initial_distance_bound (f : E → E) (Q : Set E) (p : E)
    (F : LipschitzLocalFlow f Q p) (q r : E)
    (hq : q∈Metric.ball p F.radius) (hr : r∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    ‖F.flow (q,t)-F.flow (r,t)‖ ≤ F.constant*‖q-r‖ := …
```

**theorem** `ChatgptAudit.Flow016.flow_joint_continuous_at` (proof elided · prova elidida)

```lean
theorem flow_joint_continuous_at (f : E → E) (Q : Set E) (p : E)
    (F : LipschitzLocalFlow f Q p) (q : E) (hq : q∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) : ContinuousAt F.flow (q,t) := …
```

