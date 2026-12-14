<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 47 of 138 · parte 47 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_046.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_048.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.RelativePhaseCharacter` · v350 · 32 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativePhaseCharacter.lean)

**def** `ChatgptAudit.RelativePhase.referenceState`

```lean
def referenceState : ellTwo :=
  (halfRoot : ℂ) • firstInscription + (halfRoot : ℂ) • secondInscription
```

**def** `ChatgptAudit.RelativePhase.quadratureReference`

```lean
def quadratureReference : ellTwo :=
  (halfRoot : ℂ) • firstInscription - (Complex.I * (halfRoot : ℂ)) • secondInscription
```

**def** `ChatgptAudit.RelativePhase.relativePhaseState`

```lean
def relativePhaseState (theta : ℝ) : ellTwo := selectorAngularFlow theta referenceState
```

**def** `ChatgptAudit.RelativePhase.crossReadout`

```lean
def crossReadout (x : ellTwo) : ℂ := 2 * x 0 * star (x 1)
```

**def** `ChatgptAudit.RelativePhase.interferenceX`

```lean
def interferenceX (theta : ℝ) : ℝ :=
  Complex.normSq (inner ℂ referenceState (relativePhaseState theta))
```

**def** `ChatgptAudit.RelativePhase.interferenceY`

```lean
def interferenceY (theta : ℝ) : ℝ :=
  Complex.normSq (inner ℂ quadratureReference (relativePhaseState theta))
```

**def** `ChatgptAudit.RelativePhase.reconstructedPhase`

```lean
def reconstructedPhase (theta : ℝ) : ℂ :=
  ((2 * interferenceX theta - 1 : ℝ) : ℂ) +
    ((2 * interferenceY theta - 1 : ℝ) : ℂ) * Complex.I
```

**def** `ChatgptAudit.RelativePhase.characterReadout`

```lean
def characterReadout {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (R : GravitationalResponseRecord U) (s : ℝ) : ℂ :=
  reconstructedPhase (s * recordCharacter t R / 2)
```

**theorem** `ChatgptAudit.RelativePhase.two_atom_inner` (proof elided · prova elidida)

```lean
theorem two_atom_inner (a b c d : ℂ) :
    inner ℂ (a • firstInscription + b • secondInscription)
      (c • firstInscription + d • secondInscription) = star a * c + star b * d := …
```

**theorem** `ChatgptAudit.RelativePhase.angular_embedding_inner` (proof elided · prova elidida)

```lean
theorem angular_embedding_inner (v w : Fin 2 → ℂ) :
    inner ℂ (angularEmbedding v) (angularEmbedding w) =
      star (v 0) * w 0 + star (v 1) * w 1 := …
```

**theorem** `ChatgptAudit.RelativePhase.reference_state_normalized` (proof elided · prova elidida)

```lean
theorem reference_state_normalized : ‖referenceState‖ = 1 := …
```

**theorem** `ChatgptAudit.RelativePhase.quadrature_reference_normalized` (proof elided · prova elidida)

```lean
theorem quadrature_reference_normalized : ‖quadratureReference‖ = 1 := …
```

**theorem** `ChatgptAudit.RelativePhase.relative_phase_state_expansion` (proof elided · prova elidida)

```lean
theorem relative_phase_state_expansion (theta : ℝ) :
    relativePhaseState theta =
      (angularPhase theta * (halfRoot : ℂ)) • firstInscription +
      (angularPhase (-theta) * (halfRoot : ℂ)) • secondInscription := …
```

**theorem** `ChatgptAudit.RelativePhase.relative_phase_coordinates` (proof elided · prova elidida)

```lean
theorem relative_phase_coordinates (theta : ℝ) :
    relativePhaseState theta 0 = angularPhase theta * (halfRoot : ℂ) ∧
    relativePhaseState theta 1 = angularPhase (-theta) * (halfRoot : ℂ) := …
```

**theorem** `ChatgptAudit.RelativePhase.angular_phase_unitary` (proof elided · prova elidida)

```lean
theorem angular_phase_unitary (theta : ℝ) : angularPhase theta ∈ unitary ℂ := …
```

**theorem** `ChatgptAudit.RelativePhase.relative_phase_state_normalized` (proof elided · prova elidida)

```lean
theorem relative_phase_state_normalized (theta : ℝ) : ‖relativePhaseState theta‖ = 1 := …
```

**theorem** `ChatgptAudit.RelativePhase.cross_readout_relative_phase` (proof elided · prova elidida)

```lean
theorem cross_readout_relative_phase (theta : ℝ) :
    crossReadout (relativePhaseState theta) = angularPhase (2 * theta) := …
```

**theorem** `ChatgptAudit.RelativePhase.cross_readout_global_phase_invariant` (proof elided · prova elidida)

```lean
theorem cross_readout_global_phase_invariant (z : ℂ) (hz : z ∈ unitary ℂ) (x : ellTwo) :
    crossReadout (z • x) = crossReadout x := …
```

**theorem** `ChatgptAudit.RelativePhase.selected_ray_density_unchanged` (proof elided · prova elidida)

```lean
theorem selected_ray_density_unchanged (theta : ℝ) (i j : ℕ) :
    (selectorAngularFlow theta firstInscription) i *
      star ((selectorAngularFlow theta firstInscription) j) =
      firstInscription i * star (firstInscription j) := …
```

**theorem** `ChatgptAudit.RelativePhase.angular_phase_euler` (proof elided · prova elidida)

```lean
theorem angular_phase_euler (theta : ℝ) :
    angularPhase theta = (Real.cos theta : ℂ) + (Real.sin theta : ℂ) * I := …
```

**theorem** `ChatgptAudit.RelativePhase.reference_amplitude` (proof elided · prova elidida)

```lean
theorem reference_amplitude (theta : ℝ) :
    inner ℂ referenceState (relativePhaseState theta) = (Real.cos theta : ℂ) := …
```

**theorem** `ChatgptAudit.RelativePhase.quadrature_amplitude` (proof elided · prova elidida)

```lean
theorem quadrature_amplitude (theta : ℝ) :
    inner ℂ quadratureReference (relativePhaseState theta) =
      (((Real.cos theta + Real.sin theta) / 2 : ℝ) : ℂ) * (1 + I) := …
```

**theorem** `ChatgptAudit.RelativePhase.interference_x_formula` (proof elided · prova elidida)

```lean
theorem interference_x_formula (theta : ℝ) :
    interferenceX theta = Real.cos theta ^ 2 := …
```

**theorem** `ChatgptAudit.RelativePhase.interference_y_formula` (proof elided · prova elidida)

```lean
theorem interference_y_formula (theta : ℝ) :
    interferenceY theta = (1 + Real.sin (2 * theta)) / 2 := …
```

**theorem** `ChatgptAudit.RelativePhase.reconstructed_phase_formula` (proof elided · prova elidida)

```lean
theorem reconstructed_phase_formula (theta : ℝ) :
    reconstructedPhase theta = angularPhase (2 * theta) := …
```

**theorem** `ChatgptAudit.RelativePhase.phase_family_derivative` (proof elided · prova elidida)

```lean
theorem phase_family_derivative (a : ℝ) :
    HasDerivAt (fun s : ℝ => angularPhase (s*a)) ((a : ℂ)*I) 0 := …
```

**theorem** `ChatgptAudit.RelativePhase.phase_family_injective` (proof elided · prova elidida)

```lean
theorem phase_family_injective (a b : ℝ)
    (h : ∀ s : ℝ, angularPhase (s*a) = angularPhase (s*b)) : a = b := …
```

**theorem** `ChatgptAudit.RelativePhase.character_readout_formula` (proof elided · prova elidida)

```lean
theorem character_readout_formula {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (R : GravitationalResponseRecord U) (s : ℝ) :
    characterReadout t R s = angularPhase (s * recordCharacter t R) := …
```

**theorem** `ChatgptAudit.RelativePhase.character_readouts_same_iff` (proof elided · prova elidida)

```lean
theorem character_readouts_same_iff {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (ht : t ≠ 0) (R S : GravitationalResponseRecord U) :
    (∀ s, characterReadout t R s = characterReadout t S s) ↔
      classOfRecord R = classOfRecord S := …
```

**theorem** `ChatgptAudit.RelativePhase.character_readouts_reconstruct_fields` (proof elided · prova elidida)

```lean
theorem character_readouts_reconstruct_fields {U : Set Coordinate4} [Nonempty U]
    (t : ℝ) (ht : t ≠ 0) (R S : GravitationalResponseRecord U)
    (h : ∀ s, characterReadout t R s = characterReadout t S s) :
    EqOn (recordMetric R) (recordMetric S) U ∧ EqOn (recordSource R) (recordSource S) U := …
```

**theorem** `ChatgptAudit.RelativePhase.matrix_selected_entry_reads_phase` (proof elided · prova elidida)

```lean
theorem matrix_selected_entry_reads_phase (theta : ℝ) :
    2 * (projPlus * angFamily theta) 0 0 = angularPhase theta := …
```

**theorem** `ChatgptAudit.RelativePhase.matrix_selected_trace_reads_phase` (proof elided · prova elidida)

```lean
theorem matrix_selected_trace_reads_phase (theta : ℝ) :
    Matrix.trace (projPlus * angFamily theta) = angularPhase theta := …
```

### `TGLExt.RenormalizedNegativeExpectation` · v350 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RenormalizedNegativeExpectation.lean)

**def** `ChatgptAudit.RenormalizedExpectation.oscillatorAmplitudes`

```lean
def oscillatorAmplitudes : Fin 2 → ℝ := ![2*Real.sqrt 2/3,-1/3]
```

**def** `ChatgptAudit.RenormalizedExpectation.oscillatorVector`

```lean
def oscillatorVector : EuclideanSpace ℂ (Fin 2) :=
  WithLp.toLp 2 (fun i => (oscillatorAmplitudes i : ℂ))
```

**def** `ChatgptAudit.RenormalizedExpectation.oscillatorDensity`

```lean
def oscillatorDensity : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.vecMulVec (fun i => (oscillatorAmplitudes i : ℂ))
    (star (fun i => (oscillatorAmplitudes i : ℂ)))
```

**def** `ChatgptAudit.RenormalizedExpectation.normalOrderedSquare`

```lean
def normalOrderedSquare : Matrix (Fin 2) (Fin 2) ℂ :=
  !![0,(Real.sqrt 2 : ℂ);(Real.sqrt 2 : ℂ),4]
```

**def** `ChatgptAudit.RenormalizedExpectation.shiftedSquareFactor`

```lean
def shiftedSquareFactor : Matrix (Fin 2) (Fin 2) ℂ :=
  !![1,(Real.sqrt 2 : ℂ);0,(Real.sqrt 3 : ℂ)]
```

**theorem** `ChatgptAudit.RenormalizedExpectation.amplitudes_square_sum` (proof elided · prova elidida)

```lean
theorem amplitudes_square_sum : ∑ i, (oscillatorAmplitudes i)^2=1 := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.oscillator_vector_normalized` (proof elided · prova elidida)

```lean
theorem oscillator_vector_normalized : ‖oscillatorVector‖=1 := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.oscillator_density_positive` (proof elided · prova elidida)

```lean
theorem oscillator_density_positive : oscillatorDensity.PosSemidef := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.oscillator_density_entries` (proof elided · prova elidida)

```lean
theorem oscillator_density_entries :
    oscillatorDensity=!![(8/9:ℂ),-(2*(Real.sqrt 2:ℂ))/9;
      -(2*(Real.sqrt 2:ℂ))/9,(1/9:ℂ)] := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.oscillator_density_trace` (proof elided · prova elidida)

```lean
theorem oscillator_density_trace : Matrix.trace oscillatorDensity=1 := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.oscillator_diagonal_probabilities` (proof elided · prova elidida)

```lean
theorem oscillator_diagonal_probabilities :
    (oscillatorDensity 0 0).re=8/9 ∧ (oscillatorDensity 1 1).re=1/9 := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.negative_normal_ordered_expectation` (proof elided · prova elidida)

```lean
theorem negative_normal_ordered_expectation :
    Matrix.trace (oscillatorDensity*normalOrderedSquare)=(-4/9:ℂ) := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.positive_shifted_expectation` (proof elided · prova elidida)

```lean
theorem positive_shifted_expectation :
    Matrix.trace (oscillatorDensity*(normalOrderedSquare+1))=(5/9:ℂ) := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.shifted_square_gram` (proof elided · prova elidida)

```lean
theorem shifted_square_gram :
    normalOrderedSquare+1=shiftedSquareFactor.conjTranspose*shiftedSquareFactor := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.shifted_square_positive` (proof elided · prova elidida)

```lean
theorem shifted_square_positive : (normalOrderedSquare+1).PosSemidef := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.normal_ordered_square_hermitian` (proof elided · prova elidida)

```lean
theorem normal_ordered_square_hermitian : normalOrderedSquare.IsHermitian := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.negative_expectation_real` (proof elided · prova elidida)

```lean
theorem negative_expectation_real :
    (Matrix.trace (oscillatorDensity*normalOrderedSquare)).re=(-4/9:ℝ) := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.unsigned_gibbs_null_nonnegative` (proof elided · prova elidida)

> Nonnegative weights and positive Gibbs parameters force nonnegative null source.

```lean
theorem unsigned_gibbs_null_nonnegative (g gi : TensorField4) (w : J → CovectorField4)
    (weight k : J → ℝ) (hweight : ∀ j, 0≤weight j) (hk : ∀ j, 0<k j)
    (x v : Coordinate4) (hn : tensorQuad (g x) v=0) :
    0≤tensorQuad (finiteCovectorStressField g gi w weight
      (fun j => k j/(Real.pi*Real.cosh (k j)^2)) x) v := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.unsigned_gibbs_excludes_negative_value` (proof elided · prova elidida)

```lean
theorem unsigned_gibbs_excludes_negative_value (g gi : TensorField4) (w : J → CovectorField4)
    (weight k : J → ℝ) (hweight : ∀ j, 0≤weight j) (hk : ∀ j, 0<k j)
    (x v : Coordinate4) (hn : tensorQuad (g x) v=0) :
    tensorQuad (finiteCovectorStressField g gi w weight
      (fun j => k j/(Real.pi*Real.cosh (k j)^2)) x) v ≠ (-4/9:ℝ) := …
```

**theorem** `ChatgptAudit.RenormalizedExpectation.unsigned_gibbs_record_null_nonnegative` (proof elided · prova elidida)

```lean
theorem unsigned_gibbs_record_null_nonnegative {U : Set Coordinate4}
    (metric : LorentzProbabilityRecord U) (k : J → ℝ) (hk : ∀ j, 0<k j)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j))
    (x v : Coordinate4) (hn : tensorQuad (decodeRecord metric.data x) v=0) :
    0≤tensorQuad (recordSource (gibbsRecord metric k w hw) x) v := …
```

### `TGLExt.RicciLieNaturality` · v350 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RicciLieNaturality.lean)

**def** `ChatgptAudit.RicciLie.baseConnectionLie`

```lean
def baseConnectionLie (Gamma : ConnectionField4) (V : VectorField4) :
    ConnectionField4 := fun x i =>
  matrixTransport V (fun y => Gamma y i) x +
    ∑ k : Fin 4, vectorJacobian V x k i • Gamma x k
```

**theorem** `ChatgptAudit.RicciLie.base_connection_lie_smooth` (proof elided · prova elidida)

```lean
theorem base_connection_lie_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V) :
    SmoothConnectionOn U (baseConnectionLie Gamma V) := …
```

**theorem** `ChatgptAudit.RicciLie.connection_lie_split` (proof elided · prova elidida)

```lean
theorem connection_lie_split (Gamma : ConnectionField4) (V : VectorField4) :
    coordinateConnectionLie Gamma V = fun x i =>
      baseConnectionLie Gamma V x i + connectionGaugeDirection Gamma (vectorJacobian V) x i := …
```

**theorem** `ChatgptAudit.RicciLie.connection_lie_smooth` (proof elided · prova elidida)

```lean
theorem connection_lie_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V) :
    SmoothConnectionOn U (coordinateConnectionLie Gamma V) := …
```

**theorem** `ChatgptAudit.RicciLie.curvature_variation_add` (proof elided · prova elidida)

```lean
theorem curvature_variation_add (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C D : ConnectionField4)
    (hC : SmoothConnectionOn U C) (hD : SmoothConnectionOn U D)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    curvatureVariation Gamma (fun y k => C y k+D y k) x i j =
      curvatureVariation Gamma C x i j + curvatureVariation Gamma D x i j := …
```

**theorem** `ChatgptAudit.RicciLie.base_connection_lie_jet` (proof elided · prova elidida)

```lean
theorem base_connection_lie_jet (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    connectionFirstJet (baseConnectionLie Gamma V) x i j =
      (∑ k : Fin 4, vectorJacobian V x k i • connectionFirstJet Gamma x k j) +
      (∑ k : Fin 4, V x k • connectionSecondJet Gamma x i k j) +
      (∑ k : Fin 4, tensorFieldJet (vectorJacobian V) x i k j • Gamma x k) +
      ∑ k : Fin 4, vectorJacobian V x k j • connectionFirstJet Gamma x i k := …
```

**theorem** `ChatgptAudit.RicciLie.base_curvature_lie_variation` (proof elided · prova elidida)

```lean
theorem base_curvature_lie_variation (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    curvatureVariation Gamma (baseConnectionLie Gamma V) x i j =
      matrixTransport V (fun y => coordinateCurvature Gamma y i j) x +
      (∑ k : Fin 4, vectorJacobian V x k i • coordinateCurvature Gamma x k j) +
      ∑ k : Fin 4, vectorJacobian V x k j • coordinateCurvature Gamma x i k := …
```

**theorem** `ChatgptAudit.RicciLie.curvature_connection_lie_variation` (proof elided · prova elidida)

```lean
theorem curvature_connection_lie_variation (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    curvatureVariation Gamma (coordinateConnectionLie Gamma V) x i j =
      matrixTransport V (fun y => coordinateCurvature Gamma y i j) x +
      (∑ k : Fin 4, vectorJacobian V x k i • coordinateCurvature Gamma x k j) +
      (∑ k : Fin 4, vectorJacobian V x k j • coordinateCurvature Gamma x i k) +
      coordinateCurvature Gamma x i j*vectorJacobian V x -
      vectorJacobian V x*coordinateCurvature Gamma x i j := …
```

**theorem** `ChatgptAudit.RicciLie.ricci_connection_lie_variation` (proof elided · prova elidida)

```lean
theorem ricci_connection_lie_variation (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) :
    ricciVariation Gamma (coordinateConnectionLie Gamma V) x =
      coordinateMetricLie (coordinateRicci Gamma) V x := …
```

**theorem** `ChatgptAudit.RicciLie.actual_levi_civita_smooth` (proof elided · prova elidida)

```lean
theorem actual_levi_civita_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hg : SmoothMatrixOn U g)
    (hi : ∀ x∈U, IsUnit (g x)) :
    SmoothConnectionOn U (leviCivitaField g (fun y => (g y)⁻¹)) := …
```

**theorem** `ChatgptAudit.RicciLie.metric_lie_ricci_naturality` (proof elided · prova elidida)

> Infinitesimal naturality for the real metric-induced Ricci, on an arbitrary curved chart.

```lean
theorem metric_lie_ricci_naturality
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) (b j : Fin 4) :
    HasDerivAt (fun t => coordinateRicci
      (perturbedLeviCivita g (coordinateMetricLie g V) t) x b j)
      (coordinateMetricLie
        (coordinateRicci (leviCivitaField g (fun y => (g y)⁻¹))) V x b j) 0 := …
```

### `TGLExt.ScalarEinsteinLieNaturality` · v350 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScalarEinsteinLieNaturality.lean)

**def** `ChatgptAudit.EinsteinLie.tensorPair`

```lean
def tensorPair (A B : Tensor4) : ℝ := ∑ i : Fin 4, ∑ j : Fin 4, A i j*B i j
```

**theorem** `ChatgptAudit.EinsteinLie.tensor_pair_add_left` (proof elided · prova elidida)

```lean
theorem tensor_pair_add_left (A B C : Tensor4) :
    tensorPair (A+B) C=tensorPair A C+tensorPair B C := …
```

**theorem** `ChatgptAudit.EinsteinLie.tensor_pair_add_right` (proof elided · prova elidida)

```lean
theorem tensor_pair_add_right (A B C : Tensor4) :
    tensorPair A (B+C)=tensorPair A B+tensorPair A C := …
```

**theorem** `ChatgptAudit.EinsteinLie.tensor_pair_sub_left` (proof elided · prova elidida)

```lean
theorem tensor_pair_sub_left (A B C : Tensor4) :
    tensorPair (A-B) C=tensorPair A C-tensorPair B C := …
```

**theorem** `ChatgptAudit.EinsteinLie.tensor_pair_transpose_left` (proof elided · prova elidida)

```lean
theorem tensor_pair_transpose_left (A P R : Tensor4) :
    tensorPair A (Pᵀ*R)=tensorPair (P*A) R := …
```

**theorem** `ChatgptAudit.EinsteinLie.tensor_pair_transpose_right` (proof elided · prova elidida)

```lean
theorem tensor_pair_transpose_right (A P R : Tensor4) :
    tensorPair A (R*P)=tensorPair (A*Pᵀ) R := …
```

**theorem** `ChatgptAudit.EinsteinLie.tensor_pair_scalar_transport` (proof elided · prova elidida)

```lean
theorem tensor_pair_scalar_transport (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (V : VectorField4)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (x : Coordinate4) (hx : x∈U) :
    scalarAlong V (fun y => tensorPair (A y) (B y)) x =
      tensorPair (matrixTransport V A x) (B x) +
      tensorPair (A x) (matrixTransport V B x) := …
```

**theorem** `ChatgptAudit.EinsteinLie.inverse_metric_lie_variation` (proof elided · prova elidida)

```lean
theorem inverse_metric_lie_variation (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (V : VectorField4) (hg : SmoothMatrixOn U g)
    (hi : ∀ x∈U, IsUnit (g x)) (x : Coordinate4) (hx : x∈U) :
    -(g x)⁻¹*coordinateMetricLie g V x*(g x)⁻¹ =
      matrixTransport V (fun y => (g y)⁻¹) x -
        vectorJacobian V x*(g x)⁻¹ - (g x)⁻¹*(vectorJacobian V x)ᵀ := …
```

**theorem** `ChatgptAudit.EinsteinLie.metric_lie_ricci_operator` (proof elided · prova elidida)

```lean
theorem metric_lie_ricci_operator (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) :
    ricciVariation (leviCivitaField g (fun y => (g y)⁻¹))
      (metricConnectionVariation g (coordinateMetricLie g V)) x =
      coordinateMetricLie (coordinateRicci (leviCivitaField g (fun y => (g y)⁻¹))) V x := …
```

**theorem** `ChatgptAudit.EinsteinLie.metric_lie_scalar_operator` (proof elided · prova elidida)

```lean
theorem metric_lie_scalar_operator (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) :
    scalarMetricVariation g (coordinateMetricLie g V) x =
      scalarAlong V (coordinateScalarCurvature (fun y => (g y)⁻¹)
        (leviCivitaField g (fun y => (g y)⁻¹))) x := …
```

**theorem** `ChatgptAudit.EinsteinLie.metric_lie_scalar_naturality` (proof elided · prova elidida)

```lean
theorem metric_lie_scalar_naturality (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) :
    HasDerivAt (fun t => coordinateScalarCurvature
      (perturbedMetricInverse g (coordinateMetricLie g V) t)
      (perturbedLeviCivita g (coordinateMetricLie g V) t) x)
      (scalarAlong V (coordinateScalarCurvature (fun y => (g y)⁻¹)
        (leviCivitaField g (fun y => (g y)⁻¹))) x) 0 := …
```

**theorem** `ChatgptAudit.EinsteinLie.scalar_along_div_two` (proof elided · prova elidida)

```lean
theorem scalar_along_div_two (U : Set Coordinate4) (hU : IsOpen U)
    (f : Coordinate4 → ℝ) (V : VectorField4) (hf : ContDiffOn ℝ ∞ f U)
    (x : Coordinate4) (hx : x∈U) :
    scalarAlong V (fun y => f y/2) x=scalarAlong V f x/2 := …
```

**theorem** `ChatgptAudit.EinsteinLie.coordinate_metric_lie_subtract` (proof elided · prova elidida)

```lean
theorem coordinate_metric_lie_subtract (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (V : VectorField4)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (x : Coordinate4) (hx : x∈U) :
    coordinateMetricLie (fun y => A y-B y) V x=
      coordinateMetricLie A V x-coordinateMetricLie B V x := …
```

**theorem** `ChatgptAudit.EinsteinLie.coordinate_metric_lie_scalar_product` (proof elided · prova elidida)

```lean
theorem coordinate_metric_lie_scalar_product (U : Set Coordinate4) (hU : IsOpen U)
    (f : Coordinate4 → ℝ) (A : TensorField4) (V : VectorField4)
    (hf : ContDiffOn ℝ ∞ f U) (hA : SmoothMatrixOn U A)
    (x : Coordinate4) (hx : x∈U) :
    coordinateMetricLie (fun y => f y • A y) V x=
      scalarAlong V f x • A x+f x • coordinateMetricLie A V x := …
```

**theorem** `ChatgptAudit.EinsteinLie.metric_lie_einstein_operator` (proof elided · prova elidida)

```lean
theorem metric_lie_einstein_operator (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) :
    einsteinMetricVariation g (coordinateMetricLie g V) x =
      coordinateMetricLie (geometricEinsteinTensor g (fun y => (g y)⁻¹)
        (leviCivitaField g (fun y => (g y)⁻¹))) V x := …
```

**theorem** `ChatgptAudit.EinsteinLie.metric_lie_einstein_naturality` (proof elided · prova elidida)

```lean
theorem metric_lie_einstein_naturality (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) :
    HasDerivAt (fun t => geometricEinsteinTensor
      (metricPerturbation g (coordinateMetricLie g V) t)
      (perturbedMetricInverse g (coordinateMetricLie g V) t)
      (perturbedLeviCivita g (coordinateMetricLie g V) t) x)
      (coordinateMetricLie (geometricEinsteinTensor g (fun y => (g y)⁻¹)
        (leviCivitaField g (fun y => (g y)⁻¹))) V x) 0 := …
```

### `TGLExt.ScalarMatterDensityVariation` · v350 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScalarMatterDensityVariation.lean)

**def** `ChatgptAudit.ScalarMatterVariation.determinantMultilinear`

```lean
def determinantMultilinear : ContinuousMultilinearMap ℝ (fun _ : Fin 4 => Fin 4 → ℝ) ℝ :=
  { Matrix.detRowAlternating.toMultilinearMap with cont := continuous_id.matrix_det }
```

**theorem** `ChatgptAudit.ScalarMatterVariation.determinant_row_first_variation` (proof elided · prova elidida)

```lean
theorem determinant_row_first_variation (g h : Tensor4) :
    HasDerivAt (fun t : ℝ => (g+t • h).det)
      (∑ i : Fin 4, (Matrix.updateRow g i (h i)).det) 0 := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.determinant_row_replacement` (proof elided · prova elidida)

```lean
theorem determinant_row_replacement (g h : Tensor4) (hg : IsUnit g) (i : Fin 4) :
    (Matrix.updateRow g i (h i)).det = (h*g⁻¹) i i * g.det := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.determinant_first_variation` (proof elided · prova elidida)

```lean
theorem determinant_first_variation (g h : Tensor4) (hg : IsUnit g) :
    HasDerivAt (fun t : ℝ => (g+t • h).det) (g.det*(h*g⁻¹).trace) 0 := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.absolute_determinant_first_variation` (proof elided · prova elidida)

```lean
theorem absolute_determinant_first_variation (g h : Tensor4) (hg : IsUnit g) :
    HasDerivAt (fun t : ℝ => |(g+t • h).det|) (|g.det| * (h*g⁻¹).trace) 0 := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.metric_volume_first_variation` (proof elided · prova elidida)

```lean
theorem metric_volume_first_variation (g h : Tensor4) (hg : IsUnit g) :
    HasDerivAt (fun t : ℝ => metricVolumeDensity (g+t • h))
      (metricVolumeDensity g/2*(h*g⁻¹).trace) 0 := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.quadratic_inverse_first_variation` (proof elided · prova elidida)

```lean
theorem quadratic_inverse_first_variation (g h : Tensor4) (w : Coordinate4) (hg : IsUnit g) :
    HasDerivAt (fun t : ℝ => tensorQuad (g+t • h)⁻¹ w)
      (-tensorQuad (g⁻¹*h*g⁻¹) w) 0 := …
```

**def** `ChatgptAudit.ScalarMatterVariation.scalarMatterDensity`

```lean
def scalarMatterDensity {J : Type} [Fintype J] (g : Tensor4) (w : J → Coordinate4) (c : J → ℝ) : ℝ :=
  metricVolumeDensity g/2 * ∑ j, c j * tensorQuad g⁻¹ (w j)
```

**theorem** `ChatgptAudit.ScalarMatterVariation.scalar_density_raw_first_variation` (proof elided · prova elidida)

```lean
theorem scalar_density_raw_first_variation {J : Type} [Fintype J]
    (g h : Tensor4) (w : J → Coordinate4) (c : J → ℝ) (hg : IsUnit g) :
    HasDerivAt (fun t : ℝ => scalarMatterDensity (g+t • h) w c)
      (metricVolumeDensity g/2*((h*g⁻¹).trace/2*∑ j, c j*tensorQuad g⁻¹ (w j))-
        metricVolumeDensity g/2*∑ j, c j*tensorQuad (g⁻¹*h*g⁻¹) (w j)) 0 := …
```

**def** `ChatgptAudit.ScalarMatterVariation.scalarMatterStress`

```lean
def scalarMatterStress {J : Type} [Fintype J] (g : Tensor4) (w : J → Coordinate4) (c : J → ℝ) : Tensor4 :=
  finiteCovectorStressField (fun _ => g) (fun _ => g⁻¹) (fun j _ => w j) (fun _ => 1) c 0
```

**theorem** `ChatgptAudit.ScalarMatterVariation.scalar_matter_stress_formula` (proof elided · prova elidida)

```lean
theorem scalar_matter_stress_formula {J : Type} [Fintype J]
    (g : Tensor4) (w : J → Coordinate4) (c : J → ℝ) :
    scalarMatterStress g w c =
      ∑ j, c j • (Matrix.vecMulVec (w j) (w j)-(tensorQuad g⁻¹ (w j)/2) • g) := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.quadratic_trace_outer` (proof elided · prova elidida)

```lean
theorem quadratic_trace_outer (A : Tensor4) (w : Coordinate4) :
    (A*Matrix.vecMulVec w w).trace=tensorQuad A w := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.stress_trace_variation` (proof elided · prova elidida)

```lean
theorem stress_trace_variation {J : Type} [Fintype J]
    (g h : Tensor4) (w : J → Coordinate4) (c : J → ℝ) (hg : IsUnit g) :
    ((g⁻¹*h*g⁻¹)*scalarMatterStress g w c).trace =
      (∑ j, c j*tensorQuad (g⁻¹*h*g⁻¹) (w j))-
        (h*g⁻¹).trace/2*(∑ j, c j*tensorQuad g⁻¹ (w j)) := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.scalar_matter_density_first_variation` (proof elided · prova elidida)

```lean
theorem scalar_matter_density_first_variation {J : Type} [Fintype J]
    (g h : Tensor4) (w : J → Coordinate4) (c : J → ℝ) (hg : IsUnit g) :
    HasDerivAt (fun t : ℝ => scalarMatterDensity (g+t • h) w c)
      (-metricVolumeDensity g/2*((g⁻¹*h*g⁻¹)*scalarMatterStress g w c).trace) 0 := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.scalar_matter_density_raised_trace` (proof elided · prova elidida)

```lean
theorem scalar_matter_density_raised_trace {J : Type} [Fintype J]
    (g h : Tensor4) (w : J → Coordinate4) (c : J → ℝ) (hg : IsUnit g) :
    HasDerivAt (fun t : ℝ => scalarMatterDensity (g+t • h) w c)
      (-metricVolumeDensity g/2*(h*(g⁻¹*scalarMatterStress g w c*g⁻¹)).trace) 0 := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.symmetric_trace_pairing` (proof elided · prova elidida)

```lean
theorem symmetric_trace_pairing (h R : Tensor4) (hh : hᵀ=h) :
    (h*R).trace=∑ i : Fin 4, ∑ j : Fin 4, R i j*h i j := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.scalar_matter_density_covariant_variation` (proof elided · prova elidida)

```lean
theorem scalar_matter_density_covariant_variation {J : Type} [Fintype J]
    (g h : Tensor4) (w : J → Coordinate4) (c : J → ℝ) (hg : IsUnit g) (hh : hᵀ=h) :
    HasDerivAt (fun t : ℝ => scalarMatterDensity (g+t • h) w c)
      (-metricVolumeDensity g/2*(∑ a : Fin 4, ∑ b : Fin 4,
        (g⁻¹*scalarMatterStress g w c*g⁻¹) a b*h a b)) 0 := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.scalar_stress_equals_finite_field` (proof elided · prova elidida)

```lean
theorem scalar_stress_equals_finite_field {J : Type} [Fintype J]
    (g : TensorField4) (w : J → CovectorField4) (c : J → ℝ) (x : Coordinate4) :
    scalarMatterStress (g x) (fun j => w j x) c=
      finiteCovectorStressField g (fun y => (g y)⁻¹) w (fun _ => 1) c x := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.gibbs_scalar_coupling_positive` (proof elided · prova elidida)

```lean
theorem gibbs_scalar_coupling_positive (k : ℝ) (hk : 0<k) :
    0<k/(Real.pi*Real.cosh k^2) := …
```

**theorem** `ChatgptAudit.ScalarMatterVariation.gibbs_scalar_matter_density_first_variation` (proof elided · prova elidida)

```lean
theorem gibbs_scalar_matter_density_first_variation {J : Type} [Fintype J]
    (g h : TensorField4) (w : J → CovectorField4) (k : J → ℝ)
    (x : Coordinate4) (hg : IsUnit (g x)) (hh : (h x)ᵀ=h x) :
    HasDerivAt (fun t : ℝ => scalarMatterDensity (g x+t • h x) (fun j => w j x)
      (fun j => k j/(Real.pi*Real.cosh (k j)^2)))
      (-metricVolumeDensity (g x)/2*(∑ a : Fin 4, ∑ b : Fin 4,
        ((g x)⁻¹*(finiteCovectorStressField g (fun y => (g y)⁻¹) w (fun _ => 1)
          (fun j => k j/(Real.pi*Real.cosh (k j)^2)) x)*(g x)⁻¹) a b*h x a b)) 0 := …
```

### `TGLExt.ScatteringOutcomeRecord` · v350 · 31 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScatteringOutcomeRecord.lean)

**def** `ChatgptAudit.ScatteringRecord.outgoingColumn`

> The outgoing column of the canonical S matrix for the incident channel e1.

```lean
def outgoingColumn (θ : ℝ) : Matrix (Fin 2) (Fin 1) ℂ :=
  fun i _ => (Smat θ).mulVec e1 i
```

**theorem** `ChatgptAudit.ScatteringRecord.canonical_density_is_outgoing_outer_product` (proof elided · prova elidida)

```lean
theorem canonical_density_is_outgoing_outer_product (θ : ℝ) :
    rhoOut θ = outgoingColumn θ * (outgoingColumn θ)ᴴ := …
```

**theorem** `ChatgptAudit.ScatteringRecord.canonical_scattering_density_positive` (proof elided · prova elidida)

```lean
theorem canonical_scattering_density_positive (θ : ℝ) :
    (rhoOut θ).PosSemidef := …
```

**def** `ChatgptAudit.ScatteringRecord.scatteringDensity`

> A genuine member of the canonical positive trace-one state type.

```lean
def scatteringDensity (θ : ℝ) : QubitDensity :=
  ⟨rhoOut θ, canonical_scattering_density_positive θ, rhoOut_trace θ⟩
```

**def** `ChatgptAudit.ScatteringRecord.selectedProbability`

> The selected probability is transmission for label 0, reflection for label 1.

```lean
def selectedProbability (p : ℝ) (outcome : Fin 2) : ℝ :=
  if outcome = 0 then 1 - p else p
```

**def** `ChatgptAudit.ScatteringRecord.scatteringRecord`

```lean
def scatteringRecord (p : ℝ) (outcome : Fin 2) : WeightedPhaseRecord :=
  ⟨selectedProbability p outcome, phaseReading (Smat (selectionAngle p)), outcome⟩
```

**def** `ChatgptAudit.ScatteringRecord.recoveredReflectionWeight`

> Reflection weight can be recovered from a branch weight only with its label.

```lean
def recoveredReflectionWeight (r : WeightedPhaseRecord) : ℝ :=
  if r.outcome = 0 then 1 - r.weight else r.weight
```

**theorem** `ChatgptAudit.ScatteringRecord.selected_probabilities_normalized` (proof elided · prova elidida)

```lean
theorem selected_probabilities_normalized (p : ℝ) :
    selectedProbability p 0 + selectedProbability p 1 = 1 := …
```

**theorem** `ChatgptAudit.ScatteringRecord.selected_probability_range` (proof elided · prova elidida)

```lean
theorem selected_probability_range {p : ℝ} (h0 : 0 ≤ p) (h1 : p ≤ 1)
    (outcome : Fin 2) :
    0 ≤ selectedProbability p outcome ∧ selectedProbability p outcome ≤ 1 := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_recovers_reflection_weight` (proof elided · prova elidida)

```lean
theorem scattering_record_recovers_reflection_weight (p : ℝ) (outcome : Fin 2) :
    recoveredReflectionWeight (scatteringRecord p outcome) = p := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_decodes_form_and_label` (proof elided · prova elidida)

```lean
theorem scattering_record_decodes_form_and_label (p : ℝ) (outcome : Fin 2) :
    decodeRecord (scatteringRecord p outcome) = (Smat (selectionAngle p), outcome) := …
```

**theorem** `ChatgptAudit.ScatteringRecord.canonical_branch_weight_is_selected_probability` (proof elided · prova elidida)

```lean
theorem canonical_branch_weight_is_selected_probability {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2) :
    branchWeight (rhoOut (selectionAngle p)) outcome =
      (selectedProbability p outcome : ℂ) := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_matches_canonical_branch` (proof elided · prova elidida)

```lean
theorem scattering_record_matches_canonical_branch {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2) :
    recordMatchesBranch (scatteringDensity (selectionAngle p)).val
      (scatteringRecord p outcome) := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_reconstructs_branch` (proof elided · prova elidida)

```lean
theorem scattering_record_reconstructs_branch {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2) :
    ((scatteringRecord p outcome).weight : ℂ) • recordReadout (scatteringRecord p outcome) =
      unnormalizedBranch (rhoOut (selectionAngle p)) outcome := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_normalizes_nonzero_branch` (proof elided · prova elidida)

```lean
theorem scattering_record_normalizes_nonzero_branch {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2)
    (hp : selectedProbability p outcome ≠ 0) :
    (branchWeight (rhoOut (selectionAngle p)) outcome)⁻¹ •
      unnormalizedBranch (rhoOut (selectionAngle p)) outcome =
        recordReadout (scatteringRecord p outcome) := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_zero_weight_zero_branch` (proof elided · prova elidida)

```lean
theorem scattering_record_zero_weight_zero_branch {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2)
    (hp : selectedProbability p outcome = 0) :
    unnormalizedBranch (rhoOut (selectionAngle p)) outcome = 0 := …
```

**theorem** `ChatgptAudit.ScatteringRecord.fair_scattering_records_equal_fair_records` (proof elided · prova elidida)

```lean
theorem fair_scattering_records_equal_fair_records (outcome : Fin 2) :
    scatteringRecord (1 / 2) outcome = fairRecord outcome := …
```

**theorem** `ChatgptAudit.ScatteringRecord.fair_scattering_labels_remain_distinct` (proof elided · prova elidida)

```lean
theorem fair_scattering_labels_remain_distinct :
    scatteringRecord (1 / 2) 0 ≠ scatteringRecord (1 / 2) 1 := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_parameters_are_recovered` (proof elided · prova elidida)

```lean
theorem scattering_record_parameters_are_recovered (p : ℝ) (outcome : Fin 2) :
    (recoveredReflectionWeight (scatteringRecord p outcome),
      (scatteringRecord p outcome).outcome) = (p, outcome) := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_separates_parameters` (proof elided · prova elidida)

```lean
theorem scattering_record_separates_parameters {p q : ℝ} {i j : Fin 2}
    (h : scatteringRecord p i = scatteringRecord q j) : p = q ∧ i = j := …
```

**def** `ChatgptAudit.ScatteringRecord.readScatteringRecord`

> Scattering convention: weight is the selected channel probability, not always reflection.

```lean
def readScatteringRecord (A : QubitMatrix) (outcome : Fin 2) : WeightedPhaseRecord :=
  ⟨selectedProbability (reflectionWeight A) outcome, phaseReading A, outcome⟩
```

**def** `ChatgptAudit.ScatteringRecord.encodeScatteringOccurrence`

```lean
def encodeScatteringOccurrence (x : AngularOccurrence) : WeightedPhaseRecord :=
  readScatteringRecord x.1.val x.2
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_decode_encode_occurrence` (proof elided · prova elidida)

```lean
theorem scattering_decode_encode_occurrence (x : AngularOccurrence) :
    decodeRecord (encodeScatteringOccurrence x) = (x.1.val, x.2) := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_encode_injective` (proof elided · prova elidida)

```lean
theorem scattering_encode_injective : Function.Injective encodeScatteringOccurrence := …
```

**theorem** `ChatgptAudit.ScatteringRecord.read_scattering_record_on_boundary` (proof elided · prova elidida)

```lean
theorem read_scattering_record_on_boundary {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2) :
    readScatteringRecord (Smat (selectionAngle p)) outcome = scatteringRecord p outcome := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_round_trip` (proof elided · prova elidida)

```lean
theorem scattering_record_round_trip {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2) :
    readScatteringRecord (decodeRecord (scatteringRecord p outcome)).1
      (decodeRecord (scatteringRecord p outcome)).2 = scatteringRecord p outcome := …
```

**theorem** `ChatgptAudit.ScatteringRecord.scattering_record_round_trip_on_admissible_image` (proof elided · prova elidida)

```lean
theorem scattering_record_round_trip_on_admissible_image (r : WeightedPhaseRecord)
    (h : ∃ x : AngularOccurrence, encodeScatteringOccurrence x = r) :
    readScatteringRecord (decodeRecord r).1 (decodeRecord r).2 = r := …
```

**theorem** `ChatgptAudit.ScatteringRecord.weight_conventions_differ_at_pure_transmission` (proof elided · prova elidida)

```lean
theorem weight_conventions_differ_at_pure_transmission :
    selectionRecord 0 0 ≠ scatteringRecord 0 0 := …
```

**def** `ChatgptAudit.ScatteringRecord.decodePrincipalScattering`

> On the prepared principal family, selected weight and label already determine the form.

```lean
def decodePrincipalScattering (r : WeightedPhaseRecord) : QubitMatrix × Fin 2 :=
  (Smat (selectionAngle (recoveredReflectionWeight r)), r.outcome)
```

**theorem** `ChatgptAudit.ScatteringRecord.selected_weight_and_label_reconstruct_principal_form` (proof elided · prova elidida)

```lean
theorem selected_weight_and_label_reconstruct_principal_form (p : ℝ) (outcome : Fin 2) :
    decodePrincipalScattering (scatteringRecord p outcome) =
      (Smat (selectionAngle p), outcome) := …
```

**theorem** `ChatgptAudit.ScatteringRecord.phase_and_weight_decoders_agree_on_principal_record` (proof elided · prova elidida)

```lean
theorem phase_and_weight_decoders_agree_on_principal_record (p : ℝ) (outcome : Fin 2) :
    decodeRecord (scatteringRecord p outcome) =
      decodePrincipalScattering (scatteringRecord p outcome) := …
```

### `TGLExt.SelectedAmplitudeGeometry` · v350 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectedAmplitudeGeometry.lean)

**def** `ChatgptAudit.SelectedGeometry.selectedSiteProbability`

> Probability read on the common reference Hilbert space.

```lean
def selectedSiteProbability (b : SummableAmplitude) (t : ℝ) (n : ℕ) : ℝ :=
  (amplitudeState b t (siteMark thirdThermalReference n)).re
```

**theorem** `ChatgptAudit.SelectedGeometry.selected_site_probability_formula` (proof elided · prova elidida)

```lean
theorem selected_site_probability_formula (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    selectedSiteProbability b t n = 1/3-b.value n*regularParameter t := …
```

**theorem** `ChatgptAudit.SelectedGeometry.selected_site_probability_bounds` (proof elided · prova elidida)

```lean
theorem selected_site_probability_bounds (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    0 < selectedSiteProbability b t n ∧ selectedSiteProbability b t n < 1 := …
```

**def** `ChatgptAudit.SelectedGeometry.selectedSiteAngle`

```lean
def selectedSiteAngle (b : SummableAmplitude) (t : ℝ) (n : ℕ) : ℝ :=
  selectionAngle (selectedSiteProbability b t n)
```

**theorem** `ChatgptAudit.SelectedGeometry.selected_angle_recovers_probability` (proof elided · prova elidida)

```lean
theorem selected_angle_recovers_probability (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    Real.sin (selectedSiteAngle b t n)^2 = selectedSiteProbability b t n := …
```

**def** `ChatgptAudit.SelectedGeometry.recoveredSiteAmplitude`

```lean
def recoveredSiteAmplitude (t : ℝ) (angles : ℕ → ℝ) (n : ℕ) : ℝ :=
  (1/3-Real.sin (angles n)^2)/regularParameter t
```

**theorem** `ChatgptAudit.SelectedGeometry.selected_angle_recovers_amplitude` (proof elided · prova elidida)

```lean
theorem selected_angle_recovers_amplitude (b : SummableAmplitude) (t : ℝ) (ht : t ≠ 0)
    (n : ℕ) : recoveredSiteAmplitude t (selectedSiteAngle b t) n = b.value n := …
```

**structure** `ChatgptAudit.SelectedGeometry.AngularAmplitudeRecord`

> Admissibility concerns the decoded amplitude, not a gravitational equation.

```lean
structure AngularAmplitudeRecord where
  preparation : ℝ
  preparation_ne_zero : preparation ≠ 0
  angles : ℕ → ℝ
  nonnegative : ∀ n, 0 ≤ recoveredSiteAmplitude preparation angles n
  bounded : ∀ n, recoveredSiteAmplitude preparation angles n ≤ 1/12
  summable : Summable (recoveredSiteAmplitude preparation angles)
```

**def** `ChatgptAudit.SelectedGeometry.decodeAmplitude`

```lean
def decodeAmplitude (R : AngularAmplitudeRecord) : SummableAmplitude where
  value := recoveredSiteAmplitude R.preparation R.angles
  nonnegative := R.nonnegative
  bound := R.bounded
  summable := R.summable
```

**def** `ChatgptAudit.SelectedGeometry.encodeAmplitude`

```lean
def encodeAmplitude (b : SummableAmplitude) (t : ℝ) (ht : t ≠ 0) : AngularAmplitudeRecord where
  preparation := t
  preparation_ne_zero := ht
  angles := selectedSiteAngle b t
  nonnegative := by
    intro n
    rw [selected_angle_recovers_amplitude b t ht]
    exact b.nonnegative n
  bounded := by
    intro n
    rw [selected_angle_recovers_amplitude b t ht]
    exact b.bound n
  summable := by
    have h : recoveredSiteAmplitude t (selectedSiteAngle b t) = b.value := by
      funext n
      exact selected_angle_recovers_amplitude b t ht n
    rw [h]
    exact b.summable
```

**theorem** `ChatgptAudit.SelectedGeometry.decoded_amplitude_round_trip` (proof elided · prova elidida)

```lean
theorem decoded_amplitude_round_trip (b : SummableAmplitude) (t : ℝ) (ht : t ≠ 0) :
    decodeAmplitude (encodeAmplitude b t ht) = b := …
```

**theorem** `ChatgptAudit.SelectedGeometry.decoded_probability_realizes_record` (proof elided · prova elidida)

> Every admissible record is realized at the probability level, without fixing an angle branch.

```lean
theorem decoded_probability_realizes_record (R : AngularAmplitudeRecord) (n : ℕ) :
    selectedSiteProbability (decodeAmplitude R) R.preparation n = Real.sin (R.angles n)^2 := …
```

**def** `ChatgptAudit.SelectedGeometry.recoveredMass`

```lean
def recoveredMass (R : AngularAmplitudeRecord) : ℝ :=
  ∑' n, recoveredSiteAmplitude R.preparation R.angles n
```

**theorem** `ChatgptAudit.SelectedGeometry.recovered_mass_is_amplitude_mass` (proof elided · prova elidida)

```lean
theorem recovered_mass_is_amplitude_mass (R : AngularAmplitudeRecord) :
    recoveredMass R = amplitudeMass (decodeAmplitude R) := …
```

**theorem** `ChatgptAudit.SelectedGeometry.recovered_mass_round_trip` (proof elided · prova elidida)

```lean
theorem recovered_mass_round_trip (b : SummableAmplitude) (t : ℝ) (ht : t ≠ 0) :
    recoveredMass (encodeAmplitude b t ht) = amplitudeMass b := …
```

**theorem** `ChatgptAudit.SelectedGeometry.recovered_mass_prefix_converges` (proof elided · prova elidida)

```lean
theorem recovered_mass_prefix_converges (R : AngularAmplitudeRecord) :
    Tendsto (fun N => ∑ n ∈ Finset.range (N+1), recoveredSiteAmplitude R.preparation R.angles n)
      atTop (𝓝 (recoveredMass R)) := …
```

**def** `ChatgptAudit.SelectedGeometry.selectedWaveSolder`

> eta and shear are explicit additional data in the fixed chart and frame.

```lean
def selectedWaveSolder (R : AngularAmplitudeRecord) (eta shear : ℝ) : TensorField4 :=
  matchedSolder (decodeAmplitude R) eta shear
```

**def** `ChatgptAudit.SelectedGeometry.selectedWaveInverse`

```lean
def selectedWaveInverse (R : AngularAmplitudeRecord) (eta shear : ℝ) : TensorField4 :=
  matchedInverseSolder (decodeAmplitude R) eta shear
```

**def** `ChatgptAudit.SelectedGeometry.selectedWaveMatter`

```lean
def selectedWaveMatter (R : AngularAmplitudeRecord) (eta shear : ℝ) : TensorField4 :=
  frameCovectorStress (selectedWaveSolder R eta shear) (selectedWaveInverse R eta shear)
    waveCovectorField (amplitudeCoupling (decodeAmplitude R))
```

**theorem** `ChatgptAudit.SelectedGeometry.selected_source_is_read_mass` (proof elided · prova elidida)

```lean
theorem selected_source_is_read_mass (R : AngularAmplitudeRecord) :
    amplitudeCoupling (decodeAmplitude R) = Real.log 2*recoveredMass R/Real.pi := …
```

**theorem** `ChatgptAudit.SelectedGeometry.selected_wave_reconstruction` (proof elided · prova elidida)

```lean
theorem selected_wave_reconstruction (b : SummableAmplitude) (t : ℝ) (ht : t ≠ 0)
    (eta shear : ℝ) :
    selectedWaveSolder (encodeAmplitude b t ht) eta shear = matchedSolder b eta shear ∧
    selectedWaveInverse (encodeAmplitude b t ht) eta shear = matchedInverseSolder b eta shear := …
```

**theorem** `ChatgptAudit.SelectedGeometry.selected_wave_einstein` (proof elided · prova elidida)

```lean
theorem selected_wave_einstein (R : AngularAmplitudeRecord) (eta shear : ℝ) (heta : eta ≠ 0) :
    ∃ cosmological : ℝ, ∀ x ∈ (univ : Set Coordinate4),
      frameEinsteinTensor (selectedWaveSolder R eta shear) (selectedWaveInverse R eta shear) x +
        cosmological • frameMetricField (selectedWaveSolder R eta shear) x =
        (2*Real.pi/eta) • selectedWaveMatter R eta shear x := …
```

**theorem** `ChatgptAudit.SelectedGeometry.selected_wave_area_matching` (proof elided · prova elidida)

```lean
theorem selected_wave_area_matching (R : AngularAmplitudeRecord) (eta shear : ℝ)
    (heta : eta ≠ 0) (x d : Coordinate4) (hd : d ≠ 0)
    (hn : tensorQuad (frameMetricField (selectedWaveSolder R eta shear) x) d = 0) :
    let P := …
```

**theorem** `ChatgptAudit.SelectedGeometry.equal_read_mass_same_solder` (proof elided · prova elidida)

```lean
theorem equal_read_mass_same_solder (R Q : AngularAmplitudeRecord) (eta shear : ℝ)
    (hm : recoveredMass R = recoveredMass Q) :
    selectedWaveSolder R eta shear = selectedWaveSolder Q eta shear := …
```

**theorem** `ChatgptAudit.SelectedGeometry.omitted_shear_changes_curvature` (proof elided · prova elidida)

```lean
theorem omitted_shear_changes_curvature (R : AngularAmplitudeRecord) (eta s s' : ℝ)
    (hs : s ≠ s') (x : Coordinate4) :
    coordinateCurvature (frameLeviCivita (selectedWaveSolder R eta s)
      (selectedWaveInverse R eta s)) x 1 0 1 0 ≠
    coordinateCurvature (frameLeviCivita (selectedWaveSolder R eta s')
      (selectedWaveInverse R eta s')) x 1 0 1 0 := …
```

**theorem** `ChatgptAudit.SelectedGeometry.geometry_decoder_exists_iff` (proof elided · prova elidida)

> General criterion: only the target geometry, not the whole state, must descend.

```lean
theorem geometry_decoder_exists_iff {S R G : Type} (read : S → R) (geom : S → G) :
    (∃ decode : Set.range read → G,
      ∀ x, decode ⟨read x, ⟨x, rfl⟩⟩ = geom x) ↔
    (∀ x y, read x = read y → geom x = geom y) := …
```

**theorem** `ChatgptAudit.SelectedGeometry.geometry_decoder_unique` (proof elided · prova elidida)

> The decoder is unique on the image, with no assertion of effective or stable computation.

```lean
theorem geometry_decoder_unique {S R G : Type} (read : S → R) (geom : S → G)
    (d e : Set.range read → G)
    (hd : ∀ x, d ⟨read x, ⟨x, rfl⟩⟩ = geom x)
    (he : ∀ x, e ⟨read x, ⟨x, rfl⟩⟩ = geom x) : d = e := …
```

### `TGLExt.SelectedAtlasGluing` · v350 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectedAtlasGluing.lean)

**def** `ChatgptAudit.SelectedAtlasGluing.decodedFromCharacter`

```lean
def decodedFromCharacter {U : Set Coordinate4} [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) : GravitationalResponseRecord U :=
  reconstructedRecord (⟨classCharacter t (classOfRecord R),
    ⟨classOfRecord R, rfl⟩⟩ : CharacterImage U t)
```

**theorem** `ChatgptAudit.SelectedAtlasGluing.selected_equation_iff` (proof elided · prova elidida)

```lean
theorem selected_equation_iff {U : Set Coordinate4} [Nonempty U]
    (hU : IsOpen U) (t : ℝ) (ht : t ≠ 0) (R : GravitationalResponseRecord U)
    (a k : ℝ) (x : Coordinate4) (hx : x ∈ U) :
    (recordEinstein (decodedFromCharacter t R) x +
      a • recordMetric (decodedFromCharacter t R) x =
      k • recordSource (decodedFromCharacter t R) x) ↔
    (recordEinstein R x + a • recordMetric R x = k • recordSource R x) := …
```

**theorem** `ChatgptAudit.SelectedAtlasGluing.selected_connected_atlas_einstein` (proof elided · prova elidida)

> The exact character of each chart reconstructs the same global equations.
> The area/conservation laws are required only on the original records.

```lean
theorem selected_connected_atlas_einstein {X ι : Type}
    [TopologicalSpace X] [PreconnectedSpace X]
    (eta : ℝ) (heta : eta ≠ 0) (C : ι → AreaChart eta)
    [∀ i, Nonempty (C i).domain]
    (t : ℝ) (ht : t ≠ 0) (anchor : ι)
    (S : ι → Set X) (hopen : ∀ i, IsOpen (S i))
    (hcover : ∀ x, ∃ i, x ∈ S i) (hne : ∀ i, (S i).Nonempty)
    (chart : ∀ i, S i ≃ₜ (C i).domain)
    (hmatch : ∀ i j p (hi : p ∈ S i) (hj : p ∈ S j), ∃ F : Tensor4,
      F.det ≠ 0 ∧
      recordMetric (C j).record (chart j ⟨p, hj⟩) =
        frameMetric F (recordMetric (C i).record (chart i ⟨p, hi⟩)) ∧
      recordSource (C j).record (chart j ⟨p, hj⟩) =
        frameMetric F (recordSource (C i).record (chart i ⟨p, hi⟩)) ∧
      recordEinstein (C j).record (chart j ⟨p, hj⟩) =
        frameMetric F (recordEinstein (C i).record (chart i ⟨p, hi⟩))) :
    ∃! a : ℝ, ∀ i x, x ∈ (C i).domain →
      recordEinstein (decodedFromCharacter t (C i).record) x +
        a • recordMetric (decodedFromCharacter t (C i).record) x =
        (2*Real.pi/eta) • recordSource (decodedFromCharacter t (C i).record) x := …
```

### `TGLExt.SelectedFisherGibbsBridge` · v350 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectedFisherGibbsBridge.lean)

**def** `ChatgptAudit.SelectedFisherGibbs.probabilityCovectors`

> The source covectors are derivatives of the same input probability observations.

```lean
def probabilityCovectors (P : SelectedProbabilityData ι U) : ι → CovectorField4 :=
  fun i => potentialCovector (fun x => P.probabilities x i)
```

**theorem** `ChatgptAudit.SelectedFisherGibbs.probability_covectors_smooth` (proof elided · prova elidida)

```lean
theorem probability_covectors_smooth (P : SelectedProbabilityData ι U) (hU : IsOpen U)
    (i : ι) : SmoothVectorOn U (probabilityCovectors P i) := …
```

**theorem** `ChatgptAudit.SelectedFisherGibbs.probability_covectors_closed` (proof elided · prova elidida)

```lean
theorem probability_covectors_closed (P : SelectedProbabilityData ι U) (hU : IsOpen U)
    (i : ι) : ClosedCovectorOn U (probabilityCovectors P i) := …
```

**def** `ChatgptAudit.SelectedFisherGibbs.selectedGibbsRecord`

> Both metric and source probes are constructed from P before any balance law is imposed.

```lean
def selectedGibbsRecord (P : SelectedProbabilityData ι U) (hU : IsOpen U) (k : ι → ℝ) :
    GravitationalResponseRecord U :=
  gibbsRecord (selectedLorentzRecord P hU) k (probabilityCovectors P)
    (probability_covectors_smooth P hU)
```

**theorem** `ChatgptAudit.SelectedFisherGibbs.selected_gibbs_metric` (proof elided · prova elidida)

```lean
theorem selected_gibbs_metric (P : SelectedProbabilityData ι U) (hU : IsOpen U) (k : ι → ℝ) :
    recordMetric (selectedGibbsRecord P hU k)=selectedMetric P := …
```

**theorem** `ChatgptAudit.SelectedFisherGibbs.selected_gibbs_source` (proof elided · prova elidida)

```lean
theorem selected_gibbs_source (P : SelectedProbabilityData ι U) (hU : IsOpen U)
    (k : ι → ℝ) (hk : ∀ i, 0<k i) :
    recordSource (selectedGibbsRecord P hU k)=
      finiteCovectorStressField (selectedMetric P) (metricInverse (selectedMetric P))
        (probabilityCovectors P) (fun _ => 1) (fun i => k i/(Real.pi*Real.cosh (k i)^2)) := …
```

**theorem** `ChatgptAudit.SelectedFisherGibbs.selected_gibbs_entropy_null_limit` (proof elided · prova elidida)

```lean
theorem selected_gibbs_entropy_null_limit (P : SelectedProbabilityData ι U) (hU : IsOpen U)
    (k : ι → ℝ) (hk : ∀ i, 0<k i) (x v : Coordinate4)
    (hn : tensorQuad (selectedMetric P x) v=0) :
    Tendsto (fun t => gibbsEntropyIncrement k (fun i => probabilityCovectors P i x) v t/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (-Real.pi*tensorQuad (recordSource (selectedGibbsRecord P hU k) x) v)) := …
```

**theorem** `ChatgptAudit.SelectedFisherGibbs.selected_gibbs_modular_null_limit` (proof elided · prova elidida)

```lean
theorem selected_gibbs_modular_null_limit (P : SelectedProbabilityData ι U) (hU : IsOpen U)
    (k : ι → ℝ) (hk : ∀ i, 0<k i) (x v : Coordinate4)
    (hn : tensorQuad (selectedMetric P x) v=0) :
    Tendsto (fun t => gibbsModularIncrement k (fun i => probabilityCovectors P i x) v t/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (-Real.pi*tensorQuad (recordSource (selectedGibbsRecord P hU k) x) v)) := …
```

**theorem** `ChatgptAudit.SelectedFisherGibbs.selected_gibbs_source_conserved` (proof elided · prova elidida)

> Smooth gradients are closed automatically; their wave equations are additional conditions.

```lean
theorem selected_gibbs_source_conserved (P : SelectedProbabilityData ι U) (hU : IsOpen U)
    (k : ι → ℝ)
    (hwave : ∀ i, CovectorWaveOn U (metricInverse (selectedMetric P))
      (leviCivitaField (selectedMetric P) (metricInverse (selectedMetric P))) (probabilityCovectors P i)) :
    ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse (recordMetric (selectedGibbsRecord P hU k)))
      (leviCivitaField (recordMetric (selectedGibbsRecord P hU k))
        (metricInverse (recordMetric (selectedGibbsRecord P hU k))))
      (recordSource (selectedGibbsRecord P hU k)) x j=0 := …
```

**theorem** `ChatgptAudit.SelectedFisherGibbs.selected_gibbs_einstein_from_wave_area` (proof elided · prova elidida)

> Conditional Einstein equation for data P. This is not variation of an action in P.

```lean
theorem selected_gibbs_einstein_from_wave_area
    (P : SelectedProbabilityData ι U) (hU : IsOpen U) (hconn : IsPreconnected U)
    (k : ι → ℝ) (hk : ∀ i, 0<k i)
    (hwave : ∀ i, CovectorWaveOn U (metricInverse (selectedMetric P))
      (leviCivitaField (selectedMetric P) (metricInverse (selectedMetric P))) (probabilityCovectors P i))
    (screens : MetricScreenFamily U (recordMetric (selectedGibbsRecord P hU k)))
    (eta : ℝ) (heta : eta≠0)
    (harea : ∀ x (hx : x∈U) v (hv : v≠0)
      (hn : tensorQuad (recordMetric (selectedGibbsRecord P hU k) x) v=0),
      Tendsto (fun t => (gibbsEntropyIncrement k (fun i => probabilityCovectors P i x) v t-eta*
        (inducedArea (recordMetric (selectedGibbsRecord P hU k)) (screens x hx v hv hn).curve
          (screens x hx v hv hn).screen.vectors t-
         inducedArea (recordMetric (selectedGibbsRecord P hU k)) (screens x hx v hv hn).curve
          (screens x hx v hv hn).screen.vectors 0))/t^2) (𝓝[<] (0:ℝ)) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor (recordMetric (selectedGibbsRecord P hU k))
        (metricInverse (recordMetric (selectedGibbsRecord P hU k)))
        (leviCivitaField (recordMetric (selectedGibbsRecord P hU k))
          (metricInverse (recordMetric (selectedGibbsRecord P hU k)))) x +
        cosmological • recordMetric (selectedGibbsRecord P hU k) x =
          (2*Real.pi/eta) • recordSource (selectedGibbsRecord P hU k) x := …
```

### `TGLExt.SelectedFisherLorentzMetric` · v350 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectedFisherLorentzMetric.lean)

**def** `ChatgptAudit.SelectedFisher.reflectedMetric`

> A signed reading of a positive information tensor, with a selected covector.

```lean
def reflectedMetric (F : Tensor4) (c : Coordinate4) : Tensor4 :=
  (2 / tensorQuad F⁻¹ c) • vecMulVec c c - F
```

**def** `ChatgptAudit.SelectedFisher.reflectedInverse`

```lean
def reflectedInverse (F : Tensor4) (c : Coordinate4) : Tensor4 :=
  (2 / tensorQuad F⁻¹ c) • vecMulVec (F⁻¹ *ᵥ c) (F⁻¹ *ᵥ c) - F⁻¹
```

**theorem** `ChatgptAudit.SelectedFisher.positive_gram_factor` (proof elided · prova elidida)

```lean
theorem positive_gram_factor (F : Tensor4) (hF : F.PosDef) :
    ∃ B : Tensor4, IsUnit B.det ∧ Bᵀ * B = F := …
```

**theorem** `ChatgptAudit.SelectedFisher.unit_vector_frame` (proof elided · prova elidida)

> An explicit orthogonal reflection whose first row is a prescribed unit vector.

```lean
theorem unit_vector_frame (z : Coordinate4) (hz : z ⬝ᵥ z = 1) :
    ∃ Q : Tensor4, Qᵀ * Q = 1 ∧ Q 0 = z := …
```

**theorem** `ChatgptAudit.SelectedFisher.eta_congruence_by_first_row` (proof elided · prova elidida)

```lean
theorem eta_congruence_by_first_row (E : Tensor4) :
    Eᵀ * eta4 * E = (2:ℝ) • vecMulVec (E 0) (E 0) - Eᵀ*E := …
```

**theorem** `ChatgptAudit.SelectedFisher.reflected_metric_symmetric` (proof elided · prova elidida)

```lean
theorem reflected_metric_symmetric (F : Tensor4) (c : Coordinate4) (hF : Fᵀ=F) :
    (reflectedMetric F c)ᵀ=reflectedMetric F c := …
```

**theorem** `ChatgptAudit.SelectedFisher.clock_norm_positive` (proof elided · prova elidida)

```lean
theorem clock_norm_positive (F : Tensor4) (hF : F.PosDef)
    (c : Coordinate4) (hc : c≠0) : 0<tensorQuad F⁻¹ c := …
```

**theorem** `ChatgptAudit.SelectedFisher.reflected_metric_lorentz` (proof elided · prova elidida)

```lean
theorem reflected_metric_lorentz (F : Tensor4) (hF : F.PosDef)
    (c : Coordinate4) (hc : c≠0) : LorentzByCongruence (reflectedMetric F c) := …
```

**theorem** `ChatgptAudit.SelectedFisher.reflected_inverse_right` (proof elided · prova elidida)

```lean
theorem reflected_inverse_right (F : Tensor4) (hF : F.PosDef)
    (c : Coordinate4) (hc : c≠0) : reflectedMetric F c * reflectedInverse F c = 1 := …
```

**theorem** `ChatgptAudit.SelectedFisher.reflected_inverse_eq` (proof elided · prova elidida)

```lean
theorem reflected_inverse_eq (F : Tensor4) (hF : F.PosDef)
    (c : Coordinate4) (hc : c≠0) : reflectedInverse F c=(reflectedMetric F c)⁻¹ := …
```

**theorem** `ChatgptAudit.SelectedFisher.reflected_inverse_left` (proof elided · prova elidida)

```lean
theorem reflected_inverse_left (F : Tensor4) (hF : F.PosDef)
    (c : Coordinate4) (hc : c≠0) : reflectedInverse F c*reflectedMetric F c=1 := …
```

**theorem** `ChatgptAudit.SelectedFisher.smooth_positive_inverse` (proof elided · prova elidida)

```lean
theorem smooth_positive_inverse (U : Set Coordinate4) (F : TensorField4)
    (hF : SmoothMatrixOn U F) (hp : ∀ x∈U, (F x).PosDef) :
    SmoothMatrixOn U (fun x => (F x)⁻¹) := …
```

**theorem** `ChatgptAudit.SelectedFisher.smooth_clock_square` (proof elided · prova elidida)

```lean
theorem smooth_clock_square (U : Set Coordinate4) (F : TensorField4) (c : CovectorField4)
    (hF : SmoothMatrixOn U F) (hc : SmoothVectorOn U c) :
    ContDiffOn ℝ ∞ (fun x => tensorQuad (F x) (c x)) U := …
```

**theorem** `ChatgptAudit.SelectedFisher.reflected_metric_smooth` (proof elided · prova elidida)

```lean
theorem reflected_metric_smooth (U : Set Coordinate4) (F : TensorField4) (c : CovectorField4)
    (hF : SmoothMatrixOn U F) (hc : SmoothVectorOn U c)
    (hp : ∀ x∈U, (F x).PosDef) (hn : ∀ x∈U, c x≠0) :
    SmoothMatrixOn U (fun x => reflectedMetric (F x) (c x)) := …
```

**structure** `ChatgptAudit.SelectedFisher.SelectedProbabilityData`

> Probability observations and their rank/clock certificates. No metric is stored.

```lean
structure SelectedProbabilityData (ι : Type) [Fintype ι] (U : Set Coordinate4) where
  probabilities : Coordinate4 → ι → ℝ
  normalized : ∀ x, ∑ i, probabilities x i=1
  positive : ∀ x∈U, ∀ i, 0<probabilities x i
  smooth : ∀ i, ContDiffOn ℝ ∞ (fun x => probabilities x i) U
  differential_injective : ∀ x∈U, Function.Injective (directionalVariation probabilities x)
  selected : ι
  clock_nonzero : ∀ x∈U, probabilityDifferential probabilities x selected≠0
```

**def** `ChatgptAudit.SelectedFisher.selectedFisher`

```lean
def selectedFisher (P : SelectedProbabilityData ι U) : TensorField4 :=
  fisherTensorField P.probabilities
```

**def** `ChatgptAudit.SelectedFisher.selectedClock`

```lean
def selectedClock (P : SelectedProbabilityData ι U) : CovectorField4 :=
  fun x => probabilityDifferential P.probabilities x P.selected
```

**def** `ChatgptAudit.SelectedFisher.selectedMetric`

```lean
def selectedMetric (P : SelectedProbabilityData ι U) : TensorField4 :=
  fun x => reflectedMetric (selectedFisher P x) (selectedClock P x)
```

**theorem** `ChatgptAudit.SelectedFisher.selected_fisher_positive` (proof elided · prova elidida)

```lean
theorem selected_fisher_positive (P : SelectedProbabilityData ι U) (x : Coordinate4) (hx : x∈U) :
    (selectedFisher P x).PosDef := …
```

**theorem** `ChatgptAudit.SelectedFisher.selected_metric_lorentz` (proof elided · prova elidida)

```lean
theorem selected_metric_lorentz (P : SelectedProbabilityData ι U) (x : Coordinate4) (hx : x∈U) :
    LorentzByCongruence (selectedMetric P x) := …
```

**theorem** `ChatgptAudit.SelectedFisher.selected_clock_smooth` (proof elided · prova elidida)

```lean
theorem selected_clock_smooth (P : SelectedProbabilityData ι U) (hU : IsOpen U) :
    SmoothVectorOn U (selectedClock P) := …
```

**theorem** `ChatgptAudit.SelectedFisher.selected_metric_smooth` (proof elided · prova elidida)

```lean
theorem selected_metric_smooth (P : SelectedProbabilityData ι U) (hU : IsOpen U) :
    SmoothMatrixOn U (selectedMetric P) := …
```

**theorem** `ChatgptAudit.SelectedFisher.selected_metric_inverse` (proof elided · prova elidida)

```lean
theorem selected_metric_inverse (P : SelectedProbabilityData ι U) (x : Coordinate4) (hx : x∈U) :
    (selectedMetric P x)⁻¹=reflectedInverse (selectedFisher P x) (selectedClock P x) := …
```

**theorem** `ChatgptAudit.SelectedFisher.selected_metric_inverse_smooth` (proof elided · prova elidida)

```lean
theorem selected_metric_inverse_smooth (P : SelectedProbabilityData ι U) (hU : IsOpen U) :
    SmoothMatrixOn U (metricInverse (selectedMetric P)) := …
```

**def** `ChatgptAudit.SelectedFisher.selectedLorentzRecord`

> The existing codec is only an output adapter for the metric already derived from P.

```lean
def selectedLorentzRecord (P : SelectedProbabilityData ι U) (hU : IsOpen U) :
    LorentzProbabilityRecord U :=
  encodeLorentzRecord U (selectedMetric P) (selected_metric_smooth P hU) (selected_metric_lorentz P)
```

**theorem** `ChatgptAudit.SelectedFisher.selected_record_decodes_derived_metric` (proof elided · prova elidida)

```lean
theorem selected_record_decodes_derived_metric (P : SelectedProbabilityData ι U) (hU : IsOpen U) :
    decodeRecord (selectedLorentzRecord P hU).data=selectedMetric P := …
```

**theorem** `ChatgptAudit.SelectedFisher.selected_probability_curve_fisher` (proof elided · prova elidida)

> The same observations have a normalized actual diagonal curve along each coordinate line.

```lean
theorem selected_probability_curve_fisher (P : SelectedProbabilityData ι U) (hU : IsOpen U)
    (x v : Coordinate4) (hx : x∈U) :
    diagonalFisher (P.probabilities x)
      ((probabilityFieldCurve U hU P.probabilities P.smooth P.normalized x v hx).tangent 0) =
      tensorQuad (selectedFisher P x) v := …
```

**theorem** `ChatgptAudit.SelectedFisher.zero_clock_control` (proof elided · prova elidida)

```lean
theorem zero_clock_control (F : Tensor4) : reflectedMetric F 0 = -F := …
```

