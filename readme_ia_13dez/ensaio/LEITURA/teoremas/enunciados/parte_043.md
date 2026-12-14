<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 43 of 138 · parte 43 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_042.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_044.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.FiniteCoherentSources` · v350 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteCoherentSources.lean)

**theorem** `ChatgptAudit.FiniteCoherentSource.tensor_field_jet_finite_sum` (proof elided · prova elidida)

```lean
theorem tensor_field_jet_finite_sum (A : J → TensorField4) (x : Coordinate4)
    (hA : ∀ q a b, DifferentiableAt ℝ (fun y => A q y a b) x) :
    tensorFieldJet (fun y => ∑ q, A q y) x = ∑ q, tensorFieldJet (A q) x := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.covariant_tensor_jet_finite_sum` (proof elided · prova elidida)

```lean
theorem covariant_tensor_jet_finite_sum (A : J → Tensor4)
    (dA : J → Fin 4 → Tensor4) (Gamma : Fin 4 → Tensor4) (i : Fin 4) :
    covariantTensorJet (∑ q, A q) (∑ q, dA q) Gamma i =
      ∑ q, covariantTensorJet (A q) (dA q) Gamma i := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.tensor_field_divergence_finite_sum` (proof elided · prova elidida)

```lean
theorem tensor_field_divergence_finite_sum (gInv : TensorField4) (Gamma : ConnectionField4)
    (A : J → TensorField4) (x : Coordinate4)
    (hA : ∀ q a b, DifferentiableAt ℝ (fun y => A q y a b) x) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (fun y => ∑ q, A q y) x j =
      ∑ q, tensorFieldDivergence gInv Gamma (A q) x j := …
```

**def** `ChatgptAudit.FiniteCoherentSource.finiteCovectorStressField`

> Constant weights: spatially varying weights would contribute derivative terms.

```lean
def finiteCovectorStressField (g gInv : TensorField4) (w : J → CovectorField4)
    (weight coupling : J → ℝ) : TensorField4 :=
  fun x => ∑ q, weight q • covectorStressField g gInv (w q) (coupling q) x
```

**def** `ChatgptAudit.FiniteCoherentSource.finiteCoherentStressField`

```lean
def finiteCoherentStressField (g gInv : TensorField4) (w : J → CovectorField4)
    (weight a b u v : J → ℝ) : TensorField4 :=
  finiteCovectorStressField g gInv w weight (fun q => coherentCoupling (a q) (b q) (u q) (v q))
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_covector_stress_symmetric` (proof elided · prova elidida)

```lean
theorem finite_covector_stress_symmetric (g gInv : TensorField4)
    (w : J → CovectorField4) (weight coupling : J → ℝ) (x : Coordinate4)
    (hg : (g x)ᵀ = g x) :
    (finiteCovectorStressField g gInv w weight coupling x)ᵀ =
      finiteCovectorStressField g gInv w weight coupling x := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_covector_stress_quad` (proof elided · prova elidida)

```lean
theorem finite_covector_stress_quad (g gInv : TensorField4) (w : J → CovectorField4)
    (weight coupling : J → ℝ) (x d : Coordinate4) :
    tensorQuad (finiteCovectorStressField g gInv w weight coupling x) d =
      ∑ q, weight q * coupling q *
        ((covectorRead (w q x) d)^2 -
          (tensorQuad (gInv x) (w q x)/2)*tensorQuad (g x) d) := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_covector_stress_null` (proof elided · prova elidida)

```lean
theorem finite_covector_stress_null (g gInv : TensorField4) (w : J → CovectorField4)
    (weight coupling : J → ℝ) (x d : Coordinate4)
    (hn : tensorQuad (g x) d = 0) :
    tensorQuad (finiteCovectorStressField g gInv w weight coupling x) d =
      ∑ q, weight q * coupling q * (covectorRead (w q x) d)^2 := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_covector_stress_null_nonnegative` (proof elided · prova elidida)

```lean
theorem finite_covector_stress_null_nonnegative (g gInv : TensorField4)
    (w : J → CovectorField4) (weight coupling : J → ℝ) (x d : Coordinate4)
    (hn : tensorQuad (g x) d = 0) (hcoef : ∀ q, 0 ≤ weight q * coupling q) :
    0 ≤ tensorQuad (finiteCovectorStressField g gInv w weight coupling x) d := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_covector_stress_smooth` (proof elided · prova elidida)

```lean
theorem finite_covector_stress_smooth (U : Set Coordinate4) (g gInv : TensorField4)
    (w : J → CovectorField4) (weight coupling : J → ℝ)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv)
    (hw : ∀ q, SmoothVectorOn U (w q)) :
    SmoothMatrixOn U (finiteCovectorStressField g gInv w weight coupling) := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_covector_stress_divergence` (proof elided · prova elidida)

```lean
theorem finite_covector_stress_divergence (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4) (w : J → CovectorField4)
    (weight coupling : J → ℝ) (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv)
    (hw : ∀ q, SmoothVectorOn U (w q)) (x : Coordinate4) (hx : x ∈ U) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (finiteCovectorStressField g gInv w weight coupling) x j =
      ∑ q, weight q * tensorFieldDivergence gInv Gamma
        (covectorStressField g gInv (w q) (coupling q)) x j := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_covector_stress_conserved` (proof elided · prova elidida)

> Closedness and the covector wave equation are sufficient for each sector's conservation.

```lean
theorem finite_covector_stress_conserved (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4) (w : J → CovectorField4)
    (weight coupling : J → ℝ) (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv)
    (hw : ∀ q, SmoothVectorOn U (w q))
    (hm : MetricCompatibleOn U g Gamma) (hs : ∀ x ∈ U, (g x)ᵀ = g x)
    (hl : ∀ x ∈ U, gInv x * g x = 1) (hr : ∀ x ∈ U, g x * gInv x = 1)
    (ht : ∀ x ∈ U, ∀ i j k, Gamma x i k j = Gamma x j k i)
    (hclosed : ∀ q, ClosedCovectorOn U (w q))
    (hwave : ∀ q, CovectorWaveOn U gInv Gamma (w q)) :
    ∀ x ∈ U, ∀ j, tensorFieldDivergence gInv Gamma
      (finiteCovectorStressField g gInv w weight coupling) x j = 0 := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_coherent_stress_null` (proof elided · prova elidida)

```lean
theorem finite_coherent_stress_null (g gInv : TensorField4) (w : J → CovectorField4)
    (weight a b u v : J → ℝ) (x d : Coordinate4) (hn : tensorQuad (g x) d = 0) :
    tensorQuad (finiteCoherentStressField g gInv w weight a b u v x) d =
      ∑ q, weight q * coherentCoupling (a q) (b q) (u q) (v q) *
        (covectorRead (w q x) d)^2 := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_response_matches_null_source` (proof elided · prova elidida)

```lean
theorem finite_response_matches_null_source (g gInv : TensorField4) (w : J → CovectorField4)
    (weight a b u v : J → ℝ) (x d : Coordinate4) (hn : tensorQuad (g x) d = 0) :
    (∑ q, weight q * unitaryResponse (a q) (b q) (covectorRead (w q x) d) (u q) (v q)) =
      -Real.pi * tensorQuad (finiteCoherentStressField g gInv w weight a b u v x) d := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_coherent_stress_symmetric` (proof elided · prova elidida)

```lean
theorem finite_coherent_stress_symmetric (g gInv : TensorField4)
    (w : J → CovectorField4) (weight a b u v : J → ℝ) (x : Coordinate4)
    (hg : (g x)ᵀ = g x) :
    (finiteCoherentStressField g gInv w weight a b u v x)ᵀ =
      finiteCoherentStressField g gInv w weight a b u v x := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_coherent_stress_smooth` (proof elided · prova elidida)

```lean
theorem finite_coherent_stress_smooth (U : Set Coordinate4) (g gInv : TensorField4)
    (w : J → CovectorField4) (weight a b u v : J → ℝ)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv)
    (hw : ∀ q, SmoothVectorOn U (w q)) :
    SmoothMatrixOn U (finiteCoherentStressField g gInv w weight a b u v) := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_coherent_stress_conserved` (proof elided · prova elidida)

```lean
theorem finite_coherent_stress_conserved (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4) (w : J → CovectorField4)
    (weight a b u v : J → ℝ) (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv)
    (hw : ∀ q, SmoothVectorOn U (w q))
    (hm : MetricCompatibleOn U g Gamma) (hs : ∀ x ∈ U, (g x)ᵀ = g x)
    (hl : ∀ x ∈ U, gInv x * g x = 1) (hr : ∀ x ∈ U, g x * gInv x = 1)
    (ht : ∀ x ∈ U, ∀ i j k, Gamma x i k j = Gamma x j k i)
    (hclosed : ∀ q, ClosedCovectorOn U (w q))
    (hwave : ∀ q, CovectorWaveOn U gInv Gamma (w q)) :
    ∀ x ∈ U, ∀ j, tensorFieldDivergence gInv Gamma
      (finiteCoherentStressField g gInv w weight a b u v) x j = 0 := …
```

**def** `ChatgptAudit.FiniteCoherentSource.finiteDirectionalFrequencies`

> A vector of directional frequencies remains linear; the responses are summed after squaring.

```lean
def finiteDirectionalFrequencies (w : J → CovectorField4) (x d : Coordinate4) : J → ℝ :=
  fun q => covectorRead (w q x) d
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_directional_frequencies_add` (proof elided · prova elidida)

```lean
theorem finite_directional_frequencies_add (w : J → CovectorField4) (x d e : Coordinate4) :
    finiteDirectionalFrequencies w x (d+e) =
      finiteDirectionalFrequencies w x d + finiteDirectionalFrequencies w x e := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_directional_frequencies_smul` (proof elided · prova elidida)

```lean
theorem finite_directional_frequencies_smul (w : J → CovectorField4) (x d : Coordinate4) (c : ℝ) :
    finiteDirectionalFrequencies w x (c • d) = c • finiteDirectionalFrequencies w x d := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.two_covector_squares_not_one` (proof elided · prova elidida)

> Two independent squares cannot be replaced by one covector square.

```lean
theorem two_covector_squares_not_one :
    ¬ ∃ w : Coordinate4, ∀ d : Coordinate4,
      d 0 ^ 2 + d 1 ^ 2 = (covectorRead w d)^2 := …
```

**theorem** `ChatgptAudit.FiniteCoherentSource.finite_constant_covectors_flat_conserved` (proof elided · prova elidida)

> A concrete inhabited family: arbitrary constant covectors on the flat metric.

```lean
theorem finite_constant_covectors_flat_conserved (w : J → Coordinate4)
    (weight coupling : J → ℝ) (x : Coordinate4) (j : Fin 4) :
    tensorFieldDivergence (fun _ => TGLExt.eta4) (fun _ => 0)
      (finiteCovectorStressField (fun _ => TGLExt.eta4) (fun _ => TGLExt.eta4)
        (fun q _ => w q) weight coupling) x j = 0 := …
```

### `TGLExt.FiniteCommutatorEvolution` · v350 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteCommutatorEvolution.lean)

**instance** `ChatgptAudit.FiniteCommutatorSeries.operatorRationalAlgebra`

```lean
local instance operatorRationalAlgebra (P : SiteProfile) : NormedAlgebra ℚ (BondOperator P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `ChatgptAudit.FiniteCommutatorSeries.operatorRationalTower`

```lean
local instance operatorRationalTower (P : SiteProfile) : IsScalarTower ℚ ℂ (BondOperator P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**abbrev** `ChatgptAudit.FiniteCommutatorSeries.SuperOperator`

```lean
abbrev SuperOperator (P : SiteProfile) := BondOperator P →L[ℂ] BondOperator P
```

**instance** `ChatgptAudit.FiniteCommutatorSeries.superRationalAlgebra`

```lean
local instance superRationalAlgebra (P : SiteProfile) : NormedAlgebra ℚ (SuperOperator P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `ChatgptAudit.FiniteCommutatorSeries.superRationalTower`

```lean
local instance superRationalTower (P : SiteProfile) : IsScalarTower ℚ ℂ (SuperOperator P) where
  smul_assoc r z F := by
    apply ContinuousLinearMap.ext
    intro A
    exact smul_assoc r z (F A)
```

**instance** `ChatgptAudit.FiniteCommutatorSeries.superTopologicalRing`

```lean
local instance superTopologicalRing (P : SiteProfile) : IsTopologicalRing (SuperOperator P) :=
  @NonUnitalSeminormedRing.toIsTopologicalRing (SuperOperator P) inferInstance
```

**def** `ChatgptAudit.FiniteCommutatorSeries.leftMultiplier`

```lean
def leftMultiplier {P : SiteProfile} (H : BondOperator P) : SuperOperator P :=
  ContinuousLinearMap.mul ℂ (BondOperator P) H
```

**def** `ChatgptAudit.FiniteCommutatorSeries.rightMultiplier`

```lean
def rightMultiplier {P : SiteProfile} (H : BondOperator P) : SuperOperator P :=
  (ContinuousLinearMap.mul ℂ (BondOperator P)).flip H
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.left_multiplier_apply` (proof elided · prova elidida)

```lean
theorem left_multiplier_apply {P : SiteProfile} (H A : BondOperator P) :
    leftMultiplier H A = H * A := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.right_multiplier_apply` (proof elided · prova elidida)

```lean
theorem right_multiplier_apply {P : SiteProfile} (H A : BondOperator P) :
    rightMultiplier H A = A * H := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.left_multiplier_power_apply` (proof elided · prova elidida)

```lean
theorem left_multiplier_power_apply {P : SiteProfile} (H A : BondOperator P) (k : ℕ) :
    (leftMultiplier H ^ k) A = H ^ k * A := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.right_multiplier_power_apply` (proof elided · prova elidida)

```lean
theorem right_multiplier_power_apply {P : SiteProfile} (H A : BondOperator P) (k : ℕ) :
    (rightMultiplier H ^ k) A = A * H ^ k := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.multipliers_commute` (proof elided · prova elidida)

```lean
theorem multipliers_commute {P : SiteProfile} (H K : BondOperator P) :
    Commute (leftMultiplier H) (rightMultiplier K) := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.exp_left_multiplier_apply` (proof elided · prova elidida)

```lean
theorem exp_left_multiplier_apply {P : SiteProfile} (H A : BondOperator P) :
    (NormedSpace.exp (leftMultiplier H)) A = NormedSpace.exp H * A := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.exp_right_multiplier_apply` (proof elided · prova elidida)

```lean
theorem exp_right_multiplier_apply {P : SiteProfile} (H A : BondOperator P) :
    (NormedSpace.exp (rightMultiplier H)) A = A * NormedSpace.exp H := …
```

**def** `ChatgptAudit.FiniteCommutatorSeries.bracketOperator`

```lean
def bracketOperator {P : SiteProfile} (H : BondOperator P) : SuperOperator P :=
  leftMultiplier H - rightMultiplier H
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.bracket_operator_apply` (proof elided · prova elidida)

```lean
theorem bracket_operator_apply {P : SiteProfile} (H A : BondOperator P) :
    bracketOperator H A = operatorBracket H A := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.scaled_bracket_split` (proof elided · prova elidida)

```lean
theorem scaled_bracket_split {P : SiteProfile} (H : BondOperator P) (z : ℂ) :
    z • bracketOperator H = leftMultiplier (z • H) + rightMultiplier ((-z) • H) := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.exp_scaled_bracket_apply` (proof elided · prova elidida)

```lean
theorem exp_scaled_bracket_apply {P : SiteProfile} (H A : BondOperator P) (z : ℂ) :
    (NormedSpace.exp (z • bracketOperator H)) A =
      NormedSpace.exp (z • H) * A * NormedSpace.exp ((-z) • H) := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.cutoff_scaled_bracket_power` (proof elided · prova elidida)

```lean
theorem cutoff_scaled_bracket_power {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) (z : ℂ) (k : ℕ) :
    ((z • bracketOperator (cutoffHamiltonian D N)) ^ k) A =
      z ^ k • iteratedCutoffBracket D N A k := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.cutoff_conjugation_hasSum` (proof elided · prova elidida)

```lean
theorem cutoff_conjugation_hasSum {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) (z : ℂ) :
    HasSum (fun k => (z ^ k / (k.factorial : ℂ)) • iteratedCutoffBracket D N A k)
      (NormedSpace.exp (z • cutoffHamiltonian D N) * A *
        NormedSpace.exp ((-z) • cutoffHamiltonian D N)) := …
```

**def** `ChatgptAudit.FiniteCommutatorSeries.finiteEvolution`

```lean
def finiteEvolution {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (t : ℝ) (A : BondOperator P) : BondOperator P :=
  evolution (cutoffHamiltonian D N) t * A * evolution (cutoffHamiltonian D N) (-t)
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.finite_evolution_hasSum` (proof elided · prova elidida)

```lean
theorem finite_evolution_hasSum {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) (t : ℝ) :
    HasSum (fun k => (((t : ℂ) * Complex.I) ^ k / (k.factorial : ℂ)) •
      iteratedCutoffBracket D N A k) (finiteEvolution D N t A) := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.finite_evolution_eq_tsum` (proof elided · prova elidida)

```lean
theorem finite_evolution_eq_tsum {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) (t : ℝ) :
    finiteEvolution D N t A =
      ∑' k, (((t : ℂ) * Complex.I) ^ k / (k.factorial : ℂ)) •
        iteratedCutoffBracket D N A k := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.finite_evolution_series_summable` (proof elided · prova elidida)

```lean
theorem finite_evolution_series_summable {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) (t : ℝ) :
    Summable (fun k => (((t : ℂ) * Complex.I) ^ k / (k.factorial : ℂ)) •
      iteratedCutoffBracket D N A k) := …
```

**theorem** `ChatgptAudit.FiniteCommutatorSeries.finite_evolution_isometry` (proof elided · prova elidida)

```lean
theorem finite_evolution_isometry {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (t : ℝ) (A : BondOperator P) :
    ‖finiteEvolution D N t A‖ = ‖A‖ := …
```

### `TGLExt.FiniteCoordinateCurvature` · v350 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteCoordinateCurvature.lean)

**def** `ChatgptAudit.FiniteCoordinateCurvature.coordinateConnection`

```lean
def coordinateConnection (C : SmoothCoordinateChange U W) (Gamma : ConnectionField4) :
    ConnectionField4 :=
  fun x => coordinateConnectionJet (changeJacobian C x) (Gamma (C.forward x))
```

**theorem** `ChatgptAudit.FiniteCoordinateCurvature.inverse_change_jacobian_jet` (proof elided · prova elidida)

```lean
theorem inverse_change_jacobian_jet (C : SmoothCoordinateChange U W)
    (x : Coordinate4) (hx : x ∈ U) (i : Fin 4) :
    tensorFieldJet (inverseChangeJacobian C) x i =
      -inverseChangeJacobian C x * tensorFieldJet (changeJacobian C) x i *
        inverseChangeJacobian C x := …
```

**theorem** `ChatgptAudit.FiniteCoordinateCurvature.coordinate_connection_smooth` (proof elided · prova elidida)

```lean
theorem coordinate_connection_smooth (C : SmoothCoordinateChange U W)
    (Gamma : ConnectionField4) (hGamma : SmoothConnectionOn W Gamma) :
    SmoothConnectionOn U (coordinateConnection C Gamma) := …
```

**theorem** `ChatgptAudit.FiniteCoordinateCurvature.coordinate_connection_first_jet` (proof elided · prova elidida)

```lean
theorem coordinate_connection_first_jet (C : SmoothCoordinateChange U W)
    (Gamma : ConnectionField4) (hGamma : SmoothConnectionOn W Gamma)
    (x : Coordinate4) (hx : x ∈ U) (i j : Fin 4) :
    connectionFirstJet (coordinateConnection C Gamma) x i j =
      coordinateConnectionDerivative (changeJacobian C x)
        (tensorFieldJet (changeJacobian C) x) (Gamma (C.forward x))
        (connectionFirstJet Gamma (C.forward x)) i j := …
```

**theorem** `ChatgptAudit.FiniteCoordinateCurvature.pullback_connection_smooth` (proof elided · prova elidida)

```lean
theorem pullback_connection_smooth (C : SmoothCoordinateChange U W)
    (Gamma : ConnectionField4) (hGamma : SmoothConnectionOn W Gamma) :
    SmoothConnectionOn U (pullbackConnection C Gamma) := …
```

**theorem** `ChatgptAudit.FiniteCoordinateCurvature.pullback_connection_first_jet` (proof elided · prova elidida)

```lean
theorem pullback_connection_first_jet (C : SmoothCoordinateChange U W)
    (Gamma : ConnectionField4) (hGamma : SmoothConnectionOn W Gamma)
    (x : Coordinate4) (hx : x ∈ U) (i j : Fin 4) :
    connectionFirstJet (pullbackConnection C Gamma) x i j =
      gaugeConnectionDerivative (changeJacobian C x) (inverseChangeJacobian C x)
        (coordinateConnection C Gamma x) (tensorFieldJet (changeJacobian C) x)
        (connectionFirstJet (coordinateConnection C Gamma) x)
        (connectionFirstJet (fun y => tensorFieldJet (changeJacobian C) y) x) i j := …
```

**theorem** `ChatgptAudit.FiniteCoordinateCurvature.coordinate_curvature_finite_transformation` (proof elided · prova elidida)

```lean
theorem coordinate_curvature_finite_transformation (C : SmoothCoordinateChange U W)
    (Gamma : ConnectionField4) (hGamma : SmoothConnectionOn W Gamma)
    (x : Coordinate4) (hx : x ∈ U) (i j : Fin 4) :
    coordinateCurvature (pullbackConnection C Gamma) x i j =
      inverseChangeJacobian C x *
        pulledCurvatureJet (changeJacobian C x) (coordinateCurvature Gamma (C.forward x)) i j *
          changeJacobian C x := …
```

### `TGLExt.FiniteCoordinateMap` · v350 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteCoordinateMap.lean)

**structure** `ChatgptAudit.FiniteCoordinates.SmoothCoordinateChange`

```lean
structure SmoothCoordinateChange (U W : Set Coordinate4) where
  forward : VectorField4
  inverse : VectorField4
  source_open : IsOpen U
  target_open : IsOpen W
  forward_maps : MapsTo forward U W
  inverse_maps : MapsTo inverse W U
  left_inverse : ∀ x ∈ U, inverse (forward x) = x
  right_inverse : ∀ y ∈ W, forward (inverse y) = y
  forward_smooth : SmoothVectorOn U forward
  inverse_smooth : SmoothVectorOn W inverse
```

**def** `ChatgptAudit.FiniteCoordinates.changeJacobian`

```lean
def changeJacobian (C : SmoothCoordinateChange U W) : TensorField4 :=
  vectorJacobian C.forward
```

**def** `ChatgptAudit.FiniteCoordinates.inverseChangeJacobian`

```lean
def inverseChangeJacobian (C : SmoothCoordinateChange U W) : TensorField4 :=
  fun x => vectorJacobian C.inverse (C.forward x)
```

**def** `ChatgptAudit.FiniteCoordinates.pullbackMetric`

```lean
def pullbackMetric (C : SmoothCoordinateChange U W) (g : TensorField4) : TensorField4 :=
  fun x => (changeJacobian C x)ᵀ * g (C.forward x) * changeJacobian C x
```

**def** `ChatgptAudit.FiniteCoordinates.pullbackInverse`

```lean
def pullbackInverse (C : SmoothCoordinateChange U W) (g : TensorField4) : TensorField4 :=
  fun x => inverseChangeJacobian C x * metricInverse g (C.forward x) *
    (inverseChangeJacobian C x)ᵀ
```

**theorem** `ChatgptAudit.FiniteCoordinates.matrix_action_mul` (proof elided · prova elidida)

```lean
theorem matrix_action_mul (A B : Tensor4) :
    boostMatrixAction (A*B) = (boostMatrixAction A).comp (boostMatrixAction B) := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.coordinate_jacobian_comp` (proof elided · prova elidida)

```lean
theorem coordinate_jacobian_comp (f h : VectorField4) (x : Coordinate4)
    (hf : ∀ a, DifferentiableAt ℝ (fun y => f y a) (h x))
    (hh : ∀ a, DifferentiableAt ℝ (fun y => h y a) x) :
    vectorJacobian (fun y => f (h y)) x = vectorJacobian f (h x) * vectorJacobian h x := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.coordinate_jacobian_congr_on` (proof elided · prova elidida)

```lean
theorem coordinate_jacobian_congr_on (S : Set Coordinate4) (hS : IsOpen S)
    (f h : VectorField4) (he : EqOn f h S) (x : Coordinate4) (hx : x ∈ S) :
    vectorJacobian f x = vectorJacobian h x := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.coordinate_jacobian_identity` (proof elided · prova elidida)

```lean
theorem coordinate_jacobian_identity (x : Coordinate4) :
    vectorJacobian (fun y : Coordinate4 => y) x = 1 := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.change_hasFDerivAt` (proof elided · prova elidida)

```lean
theorem change_hasFDerivAt (C : SmoothCoordinateChange U W) (x : Coordinate4)
    (hx : x ∈ U) :
    HasFDerivAt C.forward (boostMatrixAction (changeJacobian C x)) x := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.inverse_change_hasFDerivAt` (proof elided · prova elidida)

```lean
theorem inverse_change_hasFDerivAt (C : SmoothCoordinateChange U W) (x : Coordinate4)
    (hx : x ∈ U) :
    HasFDerivAt C.inverse (boostMatrixAction (inverseChangeJacobian C x)) (C.forward x) := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.inverse_jacobian_mul_jacobian` (proof elided · prova elidida)

```lean
theorem inverse_jacobian_mul_jacobian (C : SmoothCoordinateChange U W)
    (x : Coordinate4) (hx : x ∈ U) :
    inverseChangeJacobian C x * changeJacobian C x = 1 := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.jacobian_mul_inverse_jacobian` (proof elided · prova elidida)

```lean
theorem jacobian_mul_inverse_jacobian (C : SmoothCoordinateChange U W)
    (x : Coordinate4) (hx : x ∈ U) :
    changeJacobian C x * inverseChangeJacobian C x = 1 := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.change_jacobian_det_ne_zero` (proof elided · prova elidida)

```lean
theorem change_jacobian_det_ne_zero (C : SmoothCoordinateChange U W)
    (x : Coordinate4) (hx : x ∈ U) : (changeJacobian C x).det ≠ 0 := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.inverse_change_jacobian_eq_matrix_inverse` (proof elided · prova elidida)

```lean
theorem inverse_change_jacobian_eq_matrix_inverse (C : SmoothCoordinateChange U W)
    (x : Coordinate4) (hx : x ∈ U) :
    inverseChangeJacobian C x = (changeJacobian C x)⁻¹ := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.change_jacobian_smooth` (proof elided · prova elidida)

```lean
theorem change_jacobian_smooth (C : SmoothCoordinateChange U W) :
    SmoothMatrixOn U (changeJacobian C) := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.matrix_composition_smooth` (proof elided · prova elidida)

```lean
theorem matrix_composition_smooth (C : SmoothCoordinateChange U W) (g : TensorField4)
    (hg : SmoothMatrixOn W g) : SmoothMatrixOn U (fun x => g (C.forward x)) := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.inverse_change_jacobian_smooth` (proof elided · prova elidida)

```lean
theorem inverse_change_jacobian_smooth (C : SmoothCoordinateChange U W) :
    SmoothMatrixOn U (inverseChangeJacobian C) := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.pullback_metric_smooth` (proof elided · prova elidida)

```lean
theorem pullback_metric_smooth (C : SmoothCoordinateChange U W) (g : TensorField4)
    (hg : SmoothMatrixOn W g) : SmoothMatrixOn U (pullbackMetric C g) := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.pullback_metric_symmetric` (proof elided · prova elidida)

```lean
theorem pullback_metric_symmetric (C : SmoothCoordinateChange U W) (g : TensorField4)
    (x : Coordinate4) (hg : (g (C.forward x))ᵀ = g (C.forward x)) :
    (pullbackMetric C g x)ᵀ = pullbackMetric C g x := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.pullback_metric_lorentz` (proof elided · prova elidida)

```lean
theorem pullback_metric_lorentz (C : SmoothCoordinateChange U W) (g : TensorField4)
    (x : Coordinate4) (hx : x ∈ U) (hg : LorentzByCongruence (g (C.forward x))) :
    LorentzByCongruence (pullbackMetric C g x) := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.pullback_inverse_left` (proof elided · prova elidida)

```lean
theorem pullback_inverse_left (C : SmoothCoordinateChange U W) (g : TensorField4)
    (x : Coordinate4) (hx : x ∈ U) (hg : LorentzByCongruence (g (C.forward x))) :
    pullbackInverse C g x * pullbackMetric C g x = 1 := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.constructed_pullback_inverse` (proof elided · prova elidida)

```lean
theorem constructed_pullback_inverse (C : SmoothCoordinateChange U W) (g : TensorField4)
    (x : Coordinate4) (hx : x ∈ U) (hg : LorentzByCongruence (g (C.forward x))) :
    metricInverse (pullbackMetric C g) x = pullbackInverse C g x := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.pullback_inverse_smooth` (proof elided · prova elidida)

```lean
theorem pullback_inverse_smooth (C : SmoothCoordinateChange U W) (g : TensorField4)
    (hg : SmoothMatrixOn W g) (hl : ∀ y ∈ W, LorentzByCongruence (g y)) :
    SmoothMatrixOn U (pullbackInverse C g) := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.coordinate_partial_comp` (proof elided · prova elidida)

```lean
theorem coordinate_partial_comp (f : Coordinate4 → ℝ) (h : VectorField4)
    (x : Coordinate4) (hf : DifferentiableAt ℝ f (h x))
    (hh : ∀ a, DifferentiableAt ℝ (fun y => h y a) x) (i : Fin 4) :
    coordinatePartial (fun y => f (h y)) x i =
      ∑ a : Fin 4, vectorJacobian h x a i * coordinatePartial f (h x) a := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.tensor_jet_composition` (proof elided · prova elidida)

```lean
theorem tensor_jet_composition (C : SmoothCoordinateChange U W) (g : TensorField4)
    (hg : SmoothMatrixOn W g) (x : Coordinate4) (hx : x ∈ U) (i : Fin 4) :
    tensorFieldJet (fun y => g (C.forward y)) x i =
      ∑ a : Fin 4, changeJacobian C x a i • tensorFieldJet g (C.forward x) a := …
```

**theorem** `ChatgptAudit.FiniteCoordinates.change_jacobian_hessian_symmetry` (proof elided · prova elidida)

```lean
theorem change_jacobian_hessian_symmetry (C : SmoothCoordinateChange U W)
    (x : Coordinate4) (hx : x ∈ U) (i a b : Fin 4) :
    tensorFieldJet (changeJacobian C) x i a b = tensorFieldJet (changeJacobian C) x b a i := …
```

### `TGLExt.FiniteCurvatureAlgebra` · v350 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteCurvatureAlgebra.lean)

**def** `ChatgptAudit.FiniteCurvatureAlgebra.coordinateConnectionJet`

```lean
def coordinateConnectionJet (J : Tensor4) (Gamma : ConnectionMatrix4)
    (i : Fin 4) : Tensor4 := ∑ a : Fin 4, J a i • Gamma a
```

**def** `ChatgptAudit.FiniteCurvatureAlgebra.coordinateConnectionDerivative`

```lean
def coordinateConnectionDerivative (J : Tensor4) (H Gamma : ConnectionMatrix4)
    (dGamma : ConnectionDerivative4) (i j : Fin 4) : Tensor4 :=
  (∑ a : Fin 4, H i a j • Gamma a) +
    ∑ a : Fin 4, ∑ b : Fin 4, (J a j * J b i) • dGamma b a
```

**def** `ChatgptAudit.FiniteCurvatureAlgebra.gaugeConnectionJet`

```lean
def gaugeConnectionJet (J D : Tensor4) (A H : ConnectionMatrix4)
    (i : Fin 4) : Tensor4 := D*(A i*J+H i)
```

**def** `ChatgptAudit.FiniteCurvatureAlgebra.gaugeConnectionDerivative`

```lean
def gaugeConnectionDerivative (J D : Tensor4) (A H : ConnectionMatrix4)
    (dA dH : ConnectionDerivative4) (i j : Fin 4) : Tensor4 :=
  (-D*H i*D)*(A j*J+H j) + D*(dA i j*J+A j*H i+dH i j)
```

**def** `ChatgptAudit.FiniteCurvatureAlgebra.pulledCurvatureJet`

```lean
def pulledCurvatureJet (J : Tensor4) (R : Fin 4 → Fin 4 → Tensor4)
    (i j : Fin 4) : Tensor4 :=
  ∑ a : Fin 4, ∑ b : Fin 4, (J a i * J b j) • R a b
```

**theorem** `ChatgptAudit.FiniteCurvatureAlgebra.swapped_weighted_sum` (proof elided · prova elidida)

```lean
theorem swapped_weighted_sum (J : Tensor4) (F : Fin 4 → Fin 4 → Tensor4)
    (i j : Fin 4) :
    (∑ a : Fin 4, ∑ b : Fin 4, (J a j*J b i) • F b a) =
      ∑ a : Fin 4, ∑ b : Fin 4, (J a i*J b j) • F a b := …
```

**theorem** `ChatgptAudit.FiniteCurvatureAlgebra.coordinate_connection_product` (proof elided · prova elidida)

```lean
theorem coordinate_connection_product (J : Tensor4) (Gamma : ConnectionMatrix4)
    (i j : Fin 4) :
    coordinateConnectionJet J Gamma i * coordinateConnectionJet J Gamma j =
      ∑ a : Fin 4, ∑ b : Fin 4, (J a i*J b j) • (Gamma a*Gamma b) := …
```

**theorem** `ChatgptAudit.FiniteCurvatureAlgebra.coordinate_curvature_jet_pullback` (proof elided · prova elidida)

```lean
theorem coordinate_curvature_jet_pullback (J : Tensor4) (H Gamma : ConnectionMatrix4)
    (dGamma : ConnectionDerivative4) (hH : ∀ i a j, H i a j = H j a i)
    (i j : Fin 4) :
    connectionCurvatureJet (coordinateConnectionJet J Gamma)
      (coordinateConnectionDerivative J H Gamma dGamma) i j =
      pulledCurvatureJet J (connectionCurvatureJet Gamma dGamma) i j := …
```

**theorem** `ChatgptAudit.FiniteCurvatureAlgebra.gauge_curvature_jet_identity` (proof elided · prova elidida)

```lean
theorem gauge_curvature_jet_identity (J D : Tensor4) (A H : ConnectionMatrix4)
    (dA dH : ConnectionDerivative4) (hJD : J*D = 1)
    (hH : ∀ i j, dH i j = dH j i) (i j : Fin 4) :
    connectionCurvatureJet (gaugeConnectionJet J D A H)
      (gaugeConnectionDerivative J D A H dA dH) i j =
      D*connectionCurvatureJet A dA i j*J := …
```

**theorem** `ChatgptAudit.FiniteCurvatureAlgebra.finite_curvature_jet_identity` (proof elided · prova elidida)

```lean
theorem finite_curvature_jet_identity (J D : Tensor4) (H Gamma : ConnectionMatrix4)
    (dGamma dH : ConnectionDerivative4) (hJD : J*D = 1)
    (hH : ∀ i a j, H i a j = H j a i)
    (hdH : ∀ i j, dH i j = dH j i) (i j : Fin 4) :
    connectionCurvatureJet
      (gaugeConnectionJet J D (coordinateConnectionJet J Gamma) H)
      (gaugeConnectionDerivative J D (coordinateConnectionJet J Gamma) H
        (coordinateConnectionDerivative J H Gamma dGamma) dH) i j =
      D*pulledCurvatureJet J (connectionCurvatureJet Gamma dGamma) i j*J := …
```

### `TGLExt.FiniteEinsteinNaturality` · v350 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteEinsteinNaturality.lean)

**theorem** `ChatgptAudit.FiniteEinsteinNaturality.ricci_finite_coordinate_transformation` (proof elided · prova elidida)

```lean
theorem ricci_finite_coordinate_transformation (C : SmoothCoordinateChange U W)
    (Gamma : ConnectionField4) (hGamma : SmoothConnectionOn W Gamma)
    (x : Coordinate4) (hx : x ∈ U) :
    coordinateRicci (pullbackConnection C Gamma) x =
      (changeJacobian C x)ᵀ * coordinateRicci Gamma (C.forward x) * changeJacobian C x := …
```

**theorem** `ChatgptAudit.FiniteEinsteinNaturality.levi_civita_ricci_finite_transformation` (proof elided · prova elidida)

```lean
theorem levi_civita_ricci_finite_transformation (C : SmoothCoordinateChange U W)
    (g : TensorField4) (hg : SmoothMatrixOn W g)
    (hl : ∀ y ∈ W, LorentzByCongruence (g y))
    (x : Coordinate4) (hx : x ∈ U) :
    coordinateRicci (leviCivitaField (pullbackMetric C g)
      (metricInverse (pullbackMetric C g))) x =
        (changeJacobian C x)ᵀ *
          coordinateRicci (leviCivitaField g (metricInverse g)) (C.forward x) *
            changeJacobian C x := …
```

**theorem** `ChatgptAudit.FiniteEinsteinNaturality.scalar_curvature_finite_coordinate_transformation` (proof elided · prova elidida)

```lean
theorem scalar_curvature_finite_coordinate_transformation (C : SmoothCoordinateChange U W)
    (g : TensorField4) (hg : SmoothMatrixOn W g)
    (hl : ∀ y ∈ W, LorentzByCongruence (g y))
    (x : Coordinate4) (hx : x ∈ U) :
    coordinateScalarCurvature (metricInverse (pullbackMetric C g))
      (leviCivitaField (pullbackMetric C g) (metricInverse (pullbackMetric C g))) x =
        coordinateScalarCurvature (metricInverse g)
          (leviCivitaField g (metricInverse g)) (C.forward x) := …
```

**theorem** `ChatgptAudit.FiniteEinsteinNaturality.einstein_finite_coordinate_transformation` (proof elided · prova elidida)

```lean
theorem einstein_finite_coordinate_transformation (C : SmoothCoordinateChange U W)
    (g : TensorField4) (hg : SmoothMatrixOn W g)
    (hl : ∀ y ∈ W, LorentzByCongruence (g y))
    (x : Coordinate4) (hx : x ∈ U) :
    geometricEinsteinTensor (pullbackMetric C g) (metricInverse (pullbackMetric C g))
      (leviCivitaField (pullbackMetric C g) (metricInverse (pullbackMetric C g))) x =
        (changeJacobian C x)ᵀ *
          geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g))
            (C.forward x) * changeJacobian C x := …
```

**theorem** `ChatgptAudit.FiniteEinsteinNaturality.einstein_finite_overlap_transformation` (proof elided · prova elidida)

> Agreement on the open source, rather than agreement at a single point,
> is what identifies all the derivatives entering the Einstein tensor.

```lean
theorem einstein_finite_overlap_transformation (C : SmoothCoordinateChange U W)
    (g h : TensorField4) (hg : SmoothMatrixOn W g)
    (hl : ∀ y ∈ W, LorentzByCongruence (g y))
    (hmetric : EqOn h (pullbackMetric C g) U)
    (x : Coordinate4) (hx : x ∈ U) :
    geometricEinsteinTensor h (metricInverse h) (leviCivitaField h (metricInverse h)) x =
      (changeJacobian C x)ᵀ *
        geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g))
          (C.forward x) * changeJacobian C x := …
```

### `TGLExt.FiniteLevelExponentials` · v350 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteLevelExponentials.lean)

**instance** `ChatgptAudit.FiniteLevel.finiteLevelNormedAlgebraRat`

```lean
local instance finiteLevelNormedAlgebraRat (P : SiteProfile) :
    NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**theorem** `ChatgptAudit.FiniteLevel.finite_level_norm_closed` (proof elided · prova elidida)

```lean
theorem finite_level_norm_closed (P : SiteProfile) (N : ℕ) :
    IsClosed (levelOperatorAlgebra P N : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.FiniteLevel.finite_level_exp_mem` (proof elided · prova elidida)

```lean
theorem finite_level_exp_mem (P : SiteProfile) (N : ℕ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ levelOperatorAlgebra P N) :
    NormedSpace.exp A ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.FiniteLevel.finite_level_exp_smul_mem` (proof elided · prova elidida)

```lean
theorem finite_level_exp_smul_mem (P : SiteProfile) (N : ℕ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ levelOperatorAlgebra P N) (c : ℂ) :
    NormedSpace.exp (c • A) ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.FiniteLevel.finite_level_cocycle_mem` (proof elided · prova elidida)

```lean
theorem finite_level_cocycle_mem (P : SiteProfile) (N : ℕ)
    (H V : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hH : H ∈ levelOperatorAlgebra P N) (hV : V ∈ levelOperatorAlgebra P N) (t : ℝ) :
    NormedSpace.exp (((t : ℂ)*Complex.I) • (H+V)) *
        NormedSpace.exp (((-t : ℂ)*Complex.I) • H) ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.FiniteLevel.finite_level_mono` (proof elided · prova elidida)

```lean
theorem finite_level_mono (P : SiteProfile) {N M : ℕ} (h : N ≤ M) :
    levelOperatorAlgebra P N ≤ levelOperatorAlgebra P M := …
```

### `TGLExt.FiniteLeviCivita` · v350 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteLeviCivita.lean)

**def** `ChatgptAudit.FiniteLeviCivita.connectionPullbackJet`

```lean
def connectionPullbackJet (J D : Tensor4) (H Gamma : ConnectionMatrix4)
    (i : Fin 4) : Tensor4 :=
  D * ((∑ a : Fin 4, J a i • Gamma a) * J + H i)
```

**def** `ChatgptAudit.FiniteLeviCivita.pullbackConnection`

```lean
def pullbackConnection (C : SmoothCoordinateChange U W) (Gamma : ConnectionField4) :
    ConnectionField4 :=
  fun x => connectionPullbackJet (changeJacobian C x) (inverseChangeJacobian C x)
    (tensorFieldJet (changeJacobian C) x) (Gamma (C.forward x))
```

**theorem** `ChatgptAudit.FiniteLeviCivita.metric_torsion_free_connection_unique` (proof elided · prova elidida)

```lean
theorem metric_torsion_free_connection_unique (g gi : Tensor4)
    (dg Gamma : ConnectionMatrix4) (hg : gᵀ = g) (hi : gi*g = 1)
    (hm : ∀ i, dg i = (Gamma i)ᵀ*g + g*Gamma i)
    (ht : ∀ i j a, Gamma i a j = Gamma j a i) :
    Gamma = leviCivitaJet gi dg := …
```

**theorem** `ChatgptAudit.FiniteLeviCivita.connection_pullback_torsion_free` (proof elided · prova elidida)

```lean
theorem connection_pullback_torsion_free (J D : Tensor4) (H Gamma : ConnectionMatrix4)
    (hH : ∀ i a j, H i a j = H j a i)
    (hG : ∀ i j a, Gamma i a j = Gamma j a i) :
    ∀ i j a, connectionPullbackJet J D H Gamma i a j =
      connectionPullbackJet J D H Gamma j a i := …
```

**theorem** `ChatgptAudit.FiniteLeviCivita.connection_pullback_metric_identity` (proof elided · prova elidida)

```lean
theorem connection_pullback_metric_identity (g J D : Tensor4)
    (dg H Gamma : ConnectionMatrix4) (hJD : J*D = 1)
    (hm : ∀ a, dg a = (Gamma a)ᵀ*g + g*Gamma a) (i : Fin 4) :
    (H i)ᵀ*g*J + Jᵀ*(∑ a : Fin 4, J a i • dg a)*J + Jᵀ*g*H i =
      (connectionPullbackJet J D H Gamma i)ᵀ*(Jᵀ*g*J) +
        (Jᵀ*g*J)*connectionPullbackJet J D H Gamma i := …
```

**theorem** `ChatgptAudit.FiniteLeviCivita.pullback_metric_jet` (proof elided · prova elidida)

```lean
theorem pullback_metric_jet (C : SmoothCoordinateChange U W) (g : TensorField4)
    (hg : SmoothMatrixOn W g) (x : Coordinate4) (hx : x ∈ U) (i : Fin 4) :
    tensorFieldJet (pullbackMetric C g) x i =
      (tensorFieldJet (changeJacobian C) x i)ᵀ * g (C.forward x) * changeJacobian C x +
        (changeJacobian C x)ᵀ * (∑ a : Fin 4,
          changeJacobian C x a i • tensorFieldJet g (C.forward x) a) * changeJacobian C x +
        (changeJacobian C x)ᵀ * g (C.forward x) * tensorFieldJet (changeJacobian C) x i := …
```

**theorem** `ChatgptAudit.FiniteLeviCivita.pullback_connection_metric_formula` (proof elided · prova elidida)

```lean
theorem pullback_connection_metric_formula (C : SmoothCoordinateChange U W)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn W g) (hm : MetricCompatibleOn W g Gamma)
    (x : Coordinate4) (hx : x ∈ U) (i : Fin 4) :
    tensorFieldJet (pullbackMetric C g) x i =
      (pullbackConnection C Gamma x i)ᵀ * pullbackMetric C g x +
        pullbackMetric C g x * pullbackConnection C Gamma x i := …
```

**theorem** `ChatgptAudit.FiniteLeviCivita.pullback_connection_metric_compatible` (proof elided · prova elidida)

```lean
theorem pullback_connection_metric_compatible (C : SmoothCoordinateChange U W)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn W g) (hm : MetricCompatibleOn W g Gamma) :
    MetricCompatibleOn U (pullbackMetric C g) (pullbackConnection C Gamma) := …
```

**theorem** `ChatgptAudit.FiniteLeviCivita.pullback_connection_torsion_free` (proof elided · prova elidida)

```lean
theorem pullback_connection_torsion_free (C : SmoothCoordinateChange U W)
    (Gamma : ConnectionField4)
    (ht : ∀ y ∈ W, ∀ i j a, Gamma y i a j = Gamma y j a i)
    (x : Coordinate4) (hx : x ∈ U) :
    ∀ i j a, pullbackConnection C Gamma x i a j = pullbackConnection C Gamma x j a i := …
```

**theorem** `ChatgptAudit.FiniteLeviCivita.levi_civita_finite_coordinate_transformation` (proof elided · prova elidida)

```lean
theorem levi_civita_finite_coordinate_transformation (C : SmoothCoordinateChange U W)
    (g : TensorField4) (hg : SmoothMatrixOn W g)
    (hl : ∀ y ∈ W, LorentzByCongruence (g y))
    (x : Coordinate4) (hx : x ∈ U) :
    leviCivitaField (pullbackMetric C g) (metricInverse (pullbackMetric C g)) x =
      pullbackConnection C (leviCivitaField g (metricInverse g)) x := …
```

### `TGLExt.FiniteModularHamiltonian` · v350 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteModularHamiltonian.lean)

**instance** `ChatgptAudit.FiniteModular.finiteModularNormedAlgebraRat`

```lean
local instance finiteModularNormedAlgebraRat (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `ChatgptAudit.FiniteModular.finiteModularScalarTowerRatComplex`

```lean
local instance finiteModularScalarTowerRatComplex (P : SiteProfile) : IsScalarTower ℚ ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**def** `ChatgptAudit.FiniteModular.levelLogHamiltonian`

```lean
def levelLogHamiltonian (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  Matrix.diagonal (fun i => (Real.log (towerW P N i) : ℂ))
```

**def** `ChatgptAudit.FiniteModular.levelModularUnitary`

```lean
def levelModularUnitary (P : SiteProfile) (N : ℕ) (t : ℝ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  Matrix.diagonal (fun i => modularPhase t (Real.log (towerW P N i)))
```

**def** `ChatgptAudit.FiniteModular.finiteModularHamiltonian`

```lean
def finiteModularHamiltonian (P : SiteProfile) (N : ℕ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  towerPi P (levelLogHamiltonian P N)
```

**def** `ChatgptAudit.FiniteModular.finiteModularUnitary`

```lean
def finiteModularUnitary (P : SiteProfile) (N : ℕ) (t : ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  NormedSpace.exp (((t : ℂ)*Complex.I) • finiteModularHamiltonian P N)
```

**def** `ChatgptAudit.FiniteModular.levelHamiltonianCommutator`

```lean
def levelHamiltonianCommutator (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :=
  levelLogHamiltonian P N * a - a * levelLogHamiltonian P N
```

**theorem** `ChatgptAudit.FiniteModular.level_hamiltonian_selfadjoint` (proof elided · prova elidida)

```lean
theorem level_hamiltonian_selfadjoint (P : SiteProfile) (N : ℕ) :
    (levelLogHamiltonian P N)ᴴ = levelLogHamiltonian P N := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_hamiltonian_selfadjoint` (proof elided · prova elidida)

```lean
theorem finite_hamiltonian_selfadjoint (P : SiteProfile) (N : ℕ) :
    IsSelfAdjoint (finiteModularHamiltonian P N) := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_hamiltonian_mem_level` (proof elided · prova elidida)

```lean
theorem finite_hamiltonian_mem_level (P : SiteProfile) (N : ℕ) :
    finiteModularHamiltonian P N ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_hamiltonian_mem_factor` (proof elided · prova elidida)

```lean
theorem finite_hamiltonian_mem_factor (P : SiteProfile) (N : ℕ) :
    finiteModularHamiltonian P N ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.FiniteModular.level_hamiltonian_exp` (proof elided · prova elidida)

```lean
theorem level_hamiltonian_exp (P : SiteProfile) (N : ℕ) (t : ℝ) :
    NormedSpace.exp (((t : ℂ)*Complex.I) • levelLogHamiltonian P N) =
      levelModularUnitary P N t := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_modular_unitary_eq_towerPi` (proof elided · prova elidida)

```lean
theorem finite_modular_unitary_eq_towerPi (P : SiteProfile) (N : ℕ) (t : ℝ) :
    finiteModularUnitary P N t = towerPi P (levelModularUnitary P N t) := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_modular_unitary_unitary` (proof elided · prova elidida)

```lean
theorem finite_modular_unitary_unitary (P : SiteProfile) (N : ℕ) (t : ℝ) :
    finiteModularUnitary P N t ∈ unitary (TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

**theorem** `ChatgptAudit.FiniteModular.modular_phase_difference` (proof elided · prova elidida)

```lean
theorem modular_phase_difference (t a b : ℝ) :
    modularPhase t a * modularPhase (-t) b = modularPhase t (a-b) := …
```

**theorem** `ChatgptAudit.FiniteModular.level_modular_action` (proof elided · prova elidida)

```lean
theorem level_modular_action (P : SiteProfile) (N : ℕ) (t : ℝ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    levelModularUnitary P N t * a * levelModularUnitary P N (-t) =
      flowLevel P t N a := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_modular_action_towerPi` (proof elided · prova elidida)

```lean
theorem finite_modular_action_towerPi (P : SiteProfile) (N : ℕ) (t : ℝ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    finiteModularUnitary P N t * towerPi P a * finiteModularUnitary P N (-t) =
      towerPi P (flowLevel P t N a) := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_modular_action_eq_canonical` (proof elided · prova elidida)

```lean
theorem finite_modular_action_eq_canonical (P : SiteProfile) (N : ℕ) (t : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ levelOperatorAlgebra P N) :
    finiteModularUnitary P N t * A * finiteModularUnitary P N (-t) =
      modularConjugation P t A := …
```

**theorem** `ChatgptAudit.FiniteModular.level_commutator_apply` (proof elided · prova elidida)

```lean
theorem level_commutator_apply (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (i j : chainIdx N) :
    levelHamiltonianCommutator P N a i j =
      ((Real.log (towerW P N i) - Real.log (towerW P N j) : ℝ) : ℂ) * a i j := …
```

**theorem** `ChatgptAudit.FiniteModular.level_commutator_step` (proof elided · prova elidida)

```lean
theorem level_commutator_step (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    levelHamiltonianCommutator P (N+1) (towerStep a) =
      towerStep (levelHamiltonianCommutator P N a) := …
```

**theorem** `ChatgptAudit.FiniteModular.level_commutator_push` (proof elided · prova elidida)

```lean
theorem level_commutator_push (P : SiteProfile) :
    ∀ {N M : ℕ} (h : N ≤ M) (a : Matrix (chainIdx N) (chainIdx N) ℂ),
      levelHamiltonianCommutator P M (tPush h a) =
        tPush h (levelHamiltonianCommutator P N a) := …
```

**theorem** `ChatgptAudit.FiniteModular.tower_pi_sub` (proof elided · prova elidida)

```lean
theorem tower_pi_sub (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P (a-b) = towerPi P a - towerPi P b := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_commutator_local` (proof elided · prova elidida)

```lean
theorem finite_commutator_local (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    finiteModularHamiltonian P N * towerPi P a -
        towerPi P a * finiteModularHamiltonian P N =
      towerPi P (levelHamiltonianCommutator P N a) := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_commutator_extension` (proof elided · prova elidida)

```lean
theorem finite_commutator_extension (P : SiteProfile) {N M : ℕ} (h : N ≤ M)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    finiteModularHamiltonian P M * towerPi P a -
        towerPi P a * finiteModularHamiltonian P M =
      finiteModularHamiltonian P N * towerPi P a -
        towerPi P a * finiteModularHamiltonian P N := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_spectator_commutes` (proof elided · prova elidida)

```lean
theorem finite_spectator_commutes (P : SiteProfile) {N M : ℕ} (h : N ≤ M)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ levelOperatorAlgebra P N) :
    Commute (finiteModularHamiltonian P M - finiteModularHamiltonian P N) A := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_spectator_commutes_base` (proof elided · prova elidida)

```lean
theorem finite_spectator_commutes_base (P : SiteProfile) {N M : ℕ} (h : N ≤ M) :
    Commute (finiteModularHamiltonian P M - finiteModularHamiltonian P N)
      (finiteModularHamiltonian P N) := …
```

**theorem** `ChatgptAudit.FiniteModular.finite_spectator_selfadjoint` (proof elided · prova elidida)

```lean
theorem finite_spectator_selfadjoint (P : SiteProfile) (N M : ℕ) :
    IsSelfAdjoint (finiteModularHamiltonian P M - finiteModularHamiltonian P N) := …
```

### `TGLExt.FiniteResponseErrorBounds` · v350 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteResponseErrorBounds.lean)

**def** `ChatgptAudit.ResponseError.SampleErrorBound`

```lean
def SampleErrorBound (delta : ℝ) (s r : ResponseSamples) : Prop :=
  ∀ i, |s i-r i| ≤ delta
```

**def** `ChatgptAudit.ResponseError.TensorErrorBound`

```lean
def TensorErrorBound (delta : ℝ) (A B : Tensor4) : Prop :=
  ∀ i j, |A i j-B i j| ≤ delta
```

**theorem** `ChatgptAudit.ResponseError.three_term_error` (proof elided · prova elidida)

```lean
theorem three_term_error {a b c x y z delta : ℝ}
    (ha : |a-x|≤delta) (hb : |b-y|≤delta) (hc : |c-z|≤delta) :
    |(a-b-c)/2-(x-y-z)/2|≤3*delta/2 := …
```

**theorem** `ChatgptAudit.ResponseError.decoded_response_error` (proof elided · prova elidida)

```lean
theorem decoded_response_error {delta : ℝ} (hd : 0≤delta) (s r : ResponseSamples)
    (hs : SampleErrorBound delta s r) :
    TensorErrorBound (3*delta/2) (decodeResponse s) (decodeResponse r) := …
```

**theorem** `ChatgptAudit.ResponseError.normalized_samples_error` (proof elided · prova elidida)

```lean
theorem normalized_samples_error {delta : ℝ} (s r : ResponseSamples)
    (hs : SampleErrorBound delta s r) :
    SampleErrorBound (delta/Real.pi) (normalizedSamples s) (normalizedSamples r) := …
```

**theorem** `ChatgptAudit.ResponseError.trace_product_error` (proof elided · prova elidida)

```lean
theorem trace_product_error {B epsilon : ℝ} (hB : 0≤B)
    (gi A C : Tensor4) (hgi : ∀ i j, |gi i j|≤B)
    (hAC : TensorErrorBound epsilon A C) :
    |Matrix.trace (gi*A)-Matrix.trace (gi*C)|≤16*B*epsilon := …
```

**theorem** `ChatgptAudit.ResponseError.trace_reverse_error` (proof elided · prova elidida)

```lean
theorem trace_reverse_error {B G epsilon : ℝ} (hB : 0≤B)
    (g gi A C : Tensor4) (hg : ∀ i j, |g i j|≤G) (hgi : ∀ i j, |gi i j|≤B)
    (hAC : TensorErrorBound epsilon A C) :
    TensorErrorBound ((1+8*G*B)*epsilon) (traceReverse g gi A) (traceReverse g gi C) := …
```

**theorem** `ChatgptAudit.ResponseError.decoded_source_error` (proof elided · prova elidida)

> The metric and its inverse are fixed here. This is not a stability claim for curvature.

```lean
theorem decoded_source_error {delta B G : ℝ} (hd : 0≤delta) (hB : 0≤B)
    (g gi : Tensor4) (hg : ∀ i j, |g i j|≤G) (hgi : ∀ i j, |gi i j|≤B)
    (s r : ResponseSamples) (hs : SampleErrorBound delta s r) :
    TensorErrorBound ((1+8*G*B)*(3*delta/(2*Real.pi)))
      (decodeSource g gi s) (decodeSource g gi r) := …
```

**theorem** `ChatgptAudit.ResponseError.finite_difference_response_error` (proof elided · prova elidida)

```lean
theorem finite_difference_response_error {observed exact response t noise remainder : ℝ}
    (ht : t≠0) (hnoise : |observed-exact|≤noise)
    (hremainder : |exact-response*t^2|≤remainder*t^4) :
    |observed/t^2-response|≤noise/t^2+remainder*t^2 := …
```

**theorem** `ChatgptAudit.ResponseError.measured_samples_error` (proof elided · prova elidida)

```lean
theorem measured_samples_error {t noise remainder : ℝ} (ht : t≠0)
    (observed exact response : ResponseSamples)
    (hn : ∀ i, |observed i-exact i|≤noise)
    (hr : ∀ i, |exact i-response i*t^2|≤remainder*t^4) :
    SampleErrorBound (noise/t^2+remainder*t^2) (fun i => observed i/t^2) response := …
```

**theorem** `ChatgptAudit.ResponseError.measured_source_error` (proof elided · prova elidida)

```lean
theorem measured_source_error {t noise remainder B G : ℝ} (ht : t≠0)
    (hn0 : 0≤noise) (hr0 : 0≤remainder) (hB : 0≤B)
    (g gi : Tensor4) (hg : ∀ i j, |g i j|≤G) (hgi : ∀ i j, |gi i j|≤B)
    (observed exact response : ResponseSamples)
    (hn : ∀ i, |observed i-exact i|≤noise)
    (hr : ∀ i, |exact i-response i*t^2|≤remainder*t^4) :
    TensorErrorBound ((1+8*G*B)*(3*(noise/t^2+remainder*t^2)/(2*Real.pi)))
      (decodeSource g gi (fun i => observed i/t^2)) (decodeSource g gi response) := …
```

### `TGLExt.FiniteResponseReconstruction` · v350 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteResponseReconstruction.lean)

**abbrev** `ChatgptAudit.FiniteResponseRecord.ResponseSamples`

```lean
abbrev ResponseSamples := Fin 10 → ℝ
```

**def** `ChatgptAudit.FiniteResponseRecord.probeDirections`

```lean
def probeDirections : Fin 10 → Coordinate4 :=
  ![![1,0,0,0], ![0,1,0,0], ![0,0,1,0], ![0,0,0,1],
    ![1,1,0,0], ![1,0,1,0], ![1,0,0,1],
    ![0,1,1,0], ![0,1,0,1], ![0,0,1,1]]
```

**def** `ChatgptAudit.FiniteResponseRecord.sampleResponse`

```lean
def sampleResponse (q : Coordinate4 → ℝ) : ResponseSamples :=
  fun i => q (probeDirections i)
```

**def** `ChatgptAudit.FiniteResponseRecord.decodeResponse`

```lean
def decodeResponse (s : ResponseSamples) : Tensor4 :=
  !![s 0, (s 4-s 0-s 1)/2, (s 5-s 0-s 2)/2, (s 6-s 0-s 3)/2;
     (s 4-s 0-s 1)/2, s 1, (s 7-s 1-s 2)/2, (s 8-s 1-s 3)/2;
     (s 5-s 0-s 2)/2, (s 7-s 1-s 2)/2, s 2, (s 9-s 2-s 3)/2;
     (s 6-s 0-s 3)/2, (s 8-s 1-s 3)/2, (s 9-s 2-s 3)/2, s 3]
```

**theorem** `ChatgptAudit.FiniteResponseRecord.ten_probe_directions` (proof elided · prova elidida)

```lean
theorem ten_probe_directions : Fintype.card (Fin 10)=10 := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.decoded_response_symmetric` (proof elided · prova elidida)

```lean
theorem decoded_response_symmetric (s : ResponseSamples) :
    (decodeResponse s)ᵀ=decodeResponse s := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.quadratic_response_samples` (proof elided · prova elidida)

```lean
theorem quadratic_response_samples (A : Tensor4) (hs : Aᵀ=A) :
    sampleResponse (tensorQuad A) =
      ![A 0 0, A 1 1, A 2 2, A 3 3,
        A 0 0+A 1 1+2*A 0 1, A 0 0+A 2 2+2*A 0 2, A 0 0+A 3 3+2*A 0 3,
        A 1 1+A 2 2+2*A 1 2, A 1 1+A 3 3+2*A 1 3, A 2 2+A 3 3+2*A 2 3] := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.decode_quadratic_response` (proof elided · prova elidida)

```lean
theorem decode_quadratic_response (A : Tensor4) (hs : Aᵀ=A) :
    decodeResponse (sampleResponse (tensorQuad A))=A := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.sample_decoded_response` (proof elided · prova elidida)

```lean
theorem sample_decoded_response (s : ResponseSamples) :
    sampleResponse (tensorQuad (decodeResponse s))=s := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.response_samples_determine_symmetric_tensor` (proof elided · prova elidida)

```lean
theorem response_samples_determine_symmetric_tensor (A B : Tensor4)
    (hA : Aᵀ=A) (hB : Bᵀ=B)
    (hs : sampleResponse (tensorQuad A)=sampleResponse (tensorQuad B)) : A=B := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.decoded_response_injective` (proof elided · prova elidida)

```lean
theorem decoded_response_injective : Function.Injective decodeResponse := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.response_samples_equality_iff` (proof elided · prova elidida)

```lean
theorem response_samples_equality_iff (A B : Tensor4) (hA : Aᵀ=A) (hB : Bᵀ=B) :
    sampleResponse (tensorQuad A)=sampleResponse (tensorQuad B) ↔ A=B := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.finite_response_reconstructs_given_tensor` (proof elided · prova elidida)

> A response law is a substantive hypothesis; it is not inferred from ten arbitrary numbers.

```lean
theorem finite_response_reconstructs_given_tensor (q : Coordinate4 → ℝ) (A : Tensor4)
    (hA : Aᵀ=A) (hq : ∀ d, q d=tensorQuad A d) :
    decodeResponse (sampleResponse q)=A := …
```

**theorem** `ChatgptAudit.FiniteResponseRecord.reconstructed_quadratic_matches_all_directions` (proof elided · prova elidida)

```lean
theorem reconstructed_quadratic_matches_all_directions (q : Coordinate4 → ℝ)
    (A : Tensor4) (hA : Aᵀ=A) (hq : ∀ d, q d=tensorQuad A d) :
    ∀ d, tensorQuad (decodeResponse (sampleResponse q)) d=q d := …
```

### `TGLExt.FiniteRicciContraction` · v350 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteRicciContraction.lean)

**theorem** `ChatgptAudit.FiniteRicciContraction.weighted_diagonal_contraction` (proof elided · prova elidida)

```lean
theorem weighted_diagonal_contraction (J D : Tensor4) (B : Fin 4 → Tensor4)
    (hJD : J*D = 1) (b : Fin 4) :
    (∑ a : Fin 4, (D*(∑ p : Fin 4, J p a • B p)) a b) =
      ∑ p : Fin 4, B p p b := …
```

**theorem** `ChatgptAudit.FiniteRicciContraction.finite_ricci_contraction` (proof elided · prova elidida)

```lean
theorem finite_ricci_contraction (J D : Tensor4) (R : Fin 4 → Fin 4 → Tensor4)
    (hJD : J*D = 1) :
    Matrix.of (fun b j => ∑ a : Fin 4, (D*pulledCurvatureJet J R a j*J) a b) =
      Jᵀ * Matrix.of (fun b j => ∑ a : Fin 4, R a j a b) * J := …
```

**theorem** `ChatgptAudit.FiniteRicciContraction.finite_scalar_contraction` (proof elided · prova elidida)

```lean
theorem finite_scalar_contraction (J D gi R : Tensor4)
    (hJD : J*D = 1) (hs : giᵀ = gi) :
    (∑ i : Fin 4, ∑ j : Fin 4, (D*gi*Dᵀ) i j * (Jᵀ*R*J) i j) =
      ∑ i : Fin 4, ∑ j : Fin 4, gi i j * R i j := …
```

**theorem** `ChatgptAudit.FiniteRicciContraction.finite_einstein_congruence` (proof elided · prova elidida)

```lean
theorem finite_einstein_congruence (J g R : Tensor4) (s : ℝ) :
    Jᵀ*R*J - (s/2) • (Jᵀ*g*J) =
      Jᵀ*(R-(s/2) • g)*J := …
```

### `TGLExt.FisherCorrectedEinstein` · v350 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FisherCorrectedEinstein.lean)

**def** `ChatgptAudit.FisherEinstein.informationStress`

```lean
def informationStress (g F : TensorField4) : TensorField4 :=
  fun x => F x - (Matrix.trace (metricInverse g x * F x) / 2) • g x
```

**def** `ChatgptAudit.FisherEinstein.correctedStress`

```lean
def correctedStress (g T F : TensorField4) : TensorField4 :=
  fun x => T x + (1 / (2*Real.pi)) • informationStress g F x
```

**theorem** `ChatgptAudit.FisherEinstein.tensor_quad_add` (proof elided · prova elidida)

```lean
theorem tensor_quad_add (A B : Tensor4) (v : Coordinate4) :
    tensorQuad (A+B) v = tensorQuad A v + tensorQuad B v := …
```

**theorem** `ChatgptAudit.FisherEinstein.tensor_quad_smul` (proof elided · prova elidida)

```lean
theorem tensor_quad_smul (A : Tensor4) (c : ℝ) (v : Coordinate4) :
    tensorQuad (c • A) v = c * tensorQuad A v := …
```

**theorem** `ChatgptAudit.FisherEinstein.information_stress_null_contraction` (proof elided · prova elidida)

```lean
theorem information_stress_null_contraction (g F : TensorField4) (x v : Coordinate4)
    (hn : tensorQuad (g x) v = 0) :
    tensorQuad (informationStress g F x) v = tensorQuad (F x) v := …
```

**theorem** `ChatgptAudit.FisherEinstein.corrected_stress_null_contraction` (proof elided · prova elidida)

```lean
theorem corrected_stress_null_contraction (g T F : TensorField4) (x v : Coordinate4)
    (hn : tensorQuad (g x) v = 0) :
    tensorQuad (correctedStress g T F x) v =
      tensorQuad (T x) v + tensorQuad (F x) v / (2*Real.pi) := …
```

**theorem** `ChatgptAudit.FisherEinstein.information_stress_symmetric` (proof elided · prova elidida)

```lean
theorem information_stress_symmetric (g F : TensorField4) (x : Coordinate4)
    (hg : (g x)ᵀ = g x) (hF : (F x)ᵀ = F x) :
    (informationStress g F x)ᵀ = informationStress g F x := …
```

**theorem** `ChatgptAudit.FisherEinstein.corrected_stress_symmetric` (proof elided · prova elidida)

```lean
theorem corrected_stress_symmetric (g T F : TensorField4) (x : Coordinate4)
    (hg : (g x)ᵀ = g x) (hT : (T x)ᵀ = T x) (hF : (F x)ᵀ = F x) :
    (correctedStress g T F x)ᵀ = correctedStress g T F x := …
```

**theorem** `ChatgptAudit.FisherEinstein.information_stress_smooth` (proof elided · prova elidida)

```lean
theorem information_stress_smooth (U : Set Coordinate4) (g F : TensorField4)
    (hg : SmoothMatrixOn U g) (hF : SmoothMatrixOn U F)
    (hLor : ∀ x∈U, LorentzByCongruence (g x)) :
    SmoothMatrixOn U (informationStress g F) := …
```

**theorem** `ChatgptAudit.FisherEinstein.corrected_stress_differentiable` (proof elided · prova elidida)

```lean
theorem corrected_stress_differentiable (U : Set Coordinate4) (g T F : TensorField4)
    (hg : SmoothMatrixOn U g) (hF : SmoothMatrixOn U F)
    (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U) :
    ∀ i j, DifferentiableOn ℝ (fun x => correctedStress g T F x i j) U := …
```

**theorem** `ChatgptAudit.FisherEinstein.metric_einstein_from_information_balance` (proof elided · prova elidida)

```lean
theorem metric_einstein_from_information_balance
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g T F : TensorField4)
    (hg : SmoothMatrixOn U g) (hF : SmoothMatrixOn U F)
    (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ = T x) (hsF : ∀ x∈U, (F x)ᵀ = F x)
    (eta : ℝ) (heta : eta ≠ 0)
    (hd : ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) (correctedStress g T F) x j = 0)
    (hb : ∀ x∈U, ∀ v, tensorQuad (g x) v = 0 →
      eta * tensorQuad (coordinateRicci (leviCivitaField g (metricInverse g)) x) v =
        2*Real.pi*tensorQuad (T x) v + tensorQuad (F x) v) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)) x +
        cosmological • g x = (2*Real.pi/eta) • correctedStress g T F x := …
```

**theorem** `ChatgptAudit.FisherEinstein.metric_einstein_from_microscopic_information` (proof elided · prova elidida)

```lean
theorem metric_einstein_from_microscopic_information
    {ι : Type} [Fintype ι]
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g T F : TensorField4) (prob : Coordinate4 → ι → ℝ)
    (hg : SmoothMatrixOn U g) (hF : SmoothMatrixOn U F)
    (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ = T x) (hsF : ∀ x∈U, (F x)ᵀ = F x)
    (hpos : ∀ x∈U, ∀ i, 0 < prob x i)
    (screens : MetricScreenFamily U g)
    (curves : ∀ x (_hx : x∈U) v (_hv : v ≠ 0) (_hn : tensorQuad (g x) v = 0),
      DiagonalStateCurve (prob x))
    (hFisher : ∀ x (hx : x∈U) v (hv : v ≠ 0) (hn : tensorQuad (g x) v = 0),
      diagonalFisher (prob x) ((curves x hx v hv hn).tangent 0) = tensorQuad (F x) v)
    (rate eta : ℝ) (hrate : rate ≠ 0) (heta : eta ≠ 0)
    (hheat : ∀ x (hx : x∈U) v (hv : v ≠ 0) (hn : tensorQuad (g x) v = 0),
      Tendsto (fun t => microscopicHeatError (curves x hx v hv hn) rate
        (constructedHeat (screens x hx v hv hn) T rate hU hg hT) t / t^2)
        (𝓝[<] 0) (𝓝 0))
    (harea : ∀ x (hx : x∈U) v (hv : v ≠ 0) (hn : tensorQuad (g x) v = 0),
      Tendsto (fun t => microscopicAreaError (curves x hx v hv hn) eta
        (inducedArea g (screens x hx v hv hn).curve (screens x hx v hv hn).screen.vectors) t / t^2)
        (𝓝[<] 0) (𝓝 0))
    (hd : ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) (correctedStress g T F) x j = 0) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)) x +
        cosmological • g x = (2*Real.pi/eta) • correctedStress g T F x := …
```

**theorem** `ChatgptAudit.FisherEinstein.zero_information_recovers_original_source` (proof elided · prova elidida)

```lean
theorem zero_information_recovers_original_source (g T : TensorField4) :
    correctedStress g T (fun _ => 0) = T := …
```

### `TGLExt.FisherInformationTensor` · v350 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FisherInformationTensor.lean)

**def** `ChatgptAudit.FisherField.fisherTensorAt`

> Information tensor; no Lorentzian metric is asserted.

```lean
def fisherTensorAt (p : ι → ℝ) (dp : ι → Coordinate4) : Tensor4 :=
  ∑ i, (p i)⁻¹ • Matrix.vecMulVec (dp i) (dp i)
```

**def** `ChatgptAudit.FisherField.probabilityDifferential`

> Actual coordinate differential of the probability field.

```lean
def probabilityDifferential (P : Coordinate4 → ι → ℝ) (x : Coordinate4) (i : ι) : Coordinate4 :=
  potentialCovector (fun y => P y i) x
```

**def** `ChatgptAudit.FisherField.directionalVariation`

```lean
def directionalVariation (P : Coordinate4 → ι → ℝ) (x v : Coordinate4) : ι → ℝ :=
  fun i => covectorRead (probabilityDifferential P x i) v
```

**def** `ChatgptAudit.FisherField.fisherTensorField`

```lean
def fisherTensorField (P : Coordinate4 → ι → ℝ) : TensorField4 :=
  fun x => fisherTensorAt (P x) (probabilityDifferential P x)
```

**theorem** `ChatgptAudit.FisherField.fisher_tensor_entries` (proof elided · prova elidida)

```lean
theorem fisher_tensor_entries (p : ι → ℝ) (dp : ι → Coordinate4) (a b : Fin 4) :
    fisherTensorAt p dp a b = ∑ i, dp i a * dp i b / p i := …
```

**theorem** `ChatgptAudit.FisherField.fisher_tensor_symmetric` (proof elided · prova elidida)

```lean
theorem fisher_tensor_symmetric (p : ι → ℝ) (dp : ι → Coordinate4) :
    (fisherTensorAt p dp)ᵀ = fisherTensorAt p dp := …
```

**theorem** `ChatgptAudit.FisherField.fisher_tensor_directional` (proof elided · prova elidida)

```lean
theorem fisher_tensor_directional (p : ι → ℝ) (dp : ι → Coordinate4) (v : Coordinate4) :
    tensorQuad (fisherTensorAt p dp) v =
      diagonalFisher p (fun i => covectorRead (dp i) v) := …
```

**theorem** `ChatgptAudit.FisherField.fisher_tensor_nonnegative` (proof elided · prova elidida)

```lean
theorem fisher_tensor_nonnegative (p : ι → ℝ) (dp : ι → Coordinate4)
    (hp : ∀ i, 0 < p i) (v : Coordinate4) :
    0 ≤ tensorQuad (fisherTensorAt p dp) v := …
```

**theorem** `ChatgptAudit.FisherField.fisher_tensor_null_iff` (proof elided · prova elidida)

```lean
theorem fisher_tensor_null_iff (p : ι → ℝ) (dp : ι → Coordinate4)
    (hp : ∀ i, 0 < p i) (v : Coordinate4) :
    tensorQuad (fisherTensorAt p dp) v = 0 ↔
      (fun i => covectorRead (dp i) v) = 0 := …
```

**theorem** `ChatgptAudit.FisherField.fisher_tensor_positive_iff` (proof elided · prova elidida)

```lean
theorem fisher_tensor_positive_iff (p : ι → ℝ) (dp : ι → Coordinate4)
    (hp : ∀ i, 0 < p i) (v : Coordinate4) :
    0 < tensorQuad (fisherTensorAt p dp) v ↔
      (fun i => covectorRead (dp i) v) ≠ 0 := …
```

**theorem** `ChatgptAudit.FisherField.fisher_field_entries` (proof elided · prova elidida)

```lean
theorem fisher_field_entries (P : Coordinate4 → ι → ℝ) (x : Coordinate4) (a b : Fin 4) :
    fisherTensorField P x a b =
      ∑ i, coordinatePartial (fun y => P y i) x a *
        coordinatePartial (fun y => P y i) x b / P x i := …
```

**theorem** `ChatgptAudit.FisherField.fisher_field_symmetric` (proof elided · prova elidida)

```lean
theorem fisher_field_symmetric (P : Coordinate4 → ι → ℝ) (x : Coordinate4) :
    (fisherTensorField P x)ᵀ = fisherTensorField P x := …
```

**theorem** `ChatgptAudit.FisherField.fisher_field_directional` (proof elided · prova elidida)

```lean
theorem fisher_field_directional (P : Coordinate4 → ι → ℝ) (x v : Coordinate4) :
    tensorQuad (fisherTensorField P x) v =
      diagonalFisher (P x) (directionalVariation P x v) := …
```

**theorem** `ChatgptAudit.FisherField.fisher_field_nonnegative` (proof elided · prova elidida)

```lean
theorem fisher_field_nonnegative (P : Coordinate4 → ι → ℝ) (x : Coordinate4)
    (hp : ∀ i, 0 < P x i) (v : Coordinate4) :
    0 ≤ tensorQuad (fisherTensorField P x) v := …
```

**theorem** `ChatgptAudit.FisherField.directional_variation_fderiv` (proof elided · prova elidida)

```lean
theorem directional_variation_fderiv (P : Coordinate4 → ι → ℝ)
    (x v : Coordinate4) (i : ι) :
    directionalVariation P x v i = fderiv ℝ (fun y => P y i) x v := …
```

**theorem** `ChatgptAudit.FisherField.fisher_field_smooth` (proof elided · prova elidida)

```lean
theorem fisher_field_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (hp : ∀ x ∈ U, ∀ i, 0 < P x i) :
    SmoothMatrixOn U (fisherTensorField P) := …
```

**theorem** `ChatgptAudit.FisherField.probability_line_derivative` (proof elided · prova elidida)

```lean
theorem probability_line_derivative (x v : Coordinate4) (t : ℝ) :
    HasDerivAt (fun s : ℝ => x + s • v) v t := …
```

**theorem** `ChatgptAudit.FisherField.probability_line_eventually` (proof elided · prova elidida)

```lean
theorem probability_line_eventually (U : Set Coordinate4) (hU : IsOpen U)
    (x v : Coordinate4) (hx : x ∈ U) :
    ∀ᶠ t in 𝓝 (0 : ℝ), x + t • v ∈ U := …
```

**theorem** `ChatgptAudit.FisherField.probability_weights_derivative` (proof elided · prova elidida)

```lean
theorem probability_weights_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (x v : Coordinate4) (t : ℝ) (ht : x + t • v ∈ U) (i : ι) :
    HasDerivAt (fun s => P (x + s • v) i) (directionalVariation P (x + t • v) v i) t := …
```

**theorem** `ChatgptAudit.FisherField.directional_variation_continuous` (proof elided · prova elidida)

```lean
theorem directional_variation_continuous (U : Set Coordinate4) (hU : IsOpen U)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (x v : Coordinate4) (hx : x ∈ U) (i : ι) :
    ContinuousAt (fun t : ℝ => directionalVariation P (x + t • v) v i) 0 := …
```

**def** `ChatgptAudit.FisherField.probabilityFieldCurve`

> Affine spacetime sampling of P; no modular-flow identification.

```lean
def probabilityFieldCurve (U : Set Coordinate4) (hU : IsOpen U)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1) (x v : Coordinate4) (hx : x ∈ U) :
    DiagonalStateCurve (P x) where
  weights := fun t => P (x + t • v)
  tangent := fun t => directionalVariation P (x + t • v) v
  at_zero := by intro i; simp
  trace_one := fun t => htrace _
  derivative_zero := by
    intro i
    simpa using probability_weights_derivative U hU P hP x v 0 (by simpa using hx) i
  derivative_past := by
    filter_upwards [(probability_line_eventually U hU x v hx).filter_mono nhdsWithin_le_nhds]
      with t ht
    exact probability_weights_derivative U hU P hP x v t ht
  tangent_continuous := directional_variation_continuous U hU P hP x v hx
```

**theorem** `ChatgptAudit.FisherField.probability_field_curve_tangent` (proof elided · prova elidida)

```lean
theorem probability_field_curve_tangent (U : Set Coordinate4) (hU : IsOpen U)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1) (x v : Coordinate4) (hx : x ∈ U) :
    (probabilityFieldCurve U hU P hP htrace x v hx).tangent 0 =
      directionalVariation P x v := …
```

**theorem** `ChatgptAudit.FisherField.probability_field_curve_fisher` (proof elided · prova elidida)

```lean
theorem probability_field_curve_fisher (U : Set Coordinate4) (hU : IsOpen U)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1) (x v : Coordinate4) (hx : x ∈ U) :
    diagonalFisher (P x) ((probabilityFieldCurve U hU P hP htrace x v hx).tangent 0) =
      tensorQuad (fisherTensorField P x) v := …
```

**theorem** `ChatgptAudit.FisherField.bernoulli_tensor` (proof elided · prova elidida)

> The derivative data of a Bernoulli field at a point.

```lean
theorem bernoulli_tensor (p : ℝ) (w : Coordinate4) (hp : p ≠ 0) (hq : 1 - p ≠ 0) :
    fisherTensorAt ![1-p, p] ![-w, w] =
      (p*(1-p))⁻¹ • Matrix.vecMulVec w w := …
```

**theorem** `ChatgptAudit.FisherField.angular_bernoulli_tensor` (proof elided · prova elidida)

> The pullback coefficient for p=sin²(theta), away from the zero-probability endpoints.

```lean
theorem angular_bernoulli_tensor (theta : ℝ) (w : Coordinate4)
    (hs : Real.sin theta ≠ 0) (hc : Real.cos theta ≠ 0) :
    fisherTensorAt ![(Real.cos theta)^2, (Real.sin theta)^2]
      ![-((2*Real.sin theta*Real.cos theta) • w),
        (2*Real.sin theta*Real.cos theta) • w] =
      (4 : ℝ) • Matrix.vecMulVec w w := …
```

**theorem** `ChatgptAudit.FisherField.angular_bernoulli_directional` (proof elided · prova elidida)

```lean
theorem angular_bernoulli_directional (theta : ℝ) (w v : Coordinate4)
    (hs : Real.sin theta ≠ 0) (hc : Real.cos theta ≠ 0) :
    tensorQuad (fisherTensorAt ![(Real.cos theta)^2, (Real.sin theta)^2]
      ![-((2*Real.sin theta*Real.cos theta) • w),
        (2*Real.sin theta*Real.cos theta) • w]) v =
      4*(covectorRead w v)^2 := …
```

**theorem** `ChatgptAudit.FisherField.probability_field_geometric_compatibility` (proof elided · prova elidida)

> Microscopic matching retains a field-derived Fisher tensor, without zero tangent.

```lean
theorem probability_field_geometric_compatibility
    (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (T : TensorField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1)
    (x v : Coordinate4) (hx : x ∈ U)
    (screen : ChatgptAudit.Flow019.EquilibriumScreenData U g Gamma x v)
    (ht : ∀ i j a, Gamma x i a j = Gamma x j a i)
    (hp : ∀ i, 0 < P x i) (rate eta : ℝ) (hrate : rate ≠ 0)
    (hheat : Tendsto (fun t => microscopicHeatError
      (probabilityFieldCurve U hU P hP htrace x v hx) rate
      (ChatgptAudit.Flow020.constructedHeat screen T rate hU hg hT) t / t^2)
      (𝓝[<] 0) (𝓝 0))
    (harea : Tendsto (fun t => microscopicAreaError
      (probabilityFieldCurve U hU P hP htrace x v hx) eta
      (inducedArea g screen.curve screen.screen.vectors) t / t^2)
      (𝓝[<] 0) (𝓝 0)) :
    eta * tensorQuad (coordinateRicci Gamma x) v =
      2*Real.pi*tensorQuad (T x) v + tensorQuad (fisherTensorField P x) v := …
```

