<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 45 of 138 · parte 45 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_044.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_046.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.JointCurvatureVariation` · v350 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/JointCurvatureVariation.lean)

**abbrev** `ChatgptAudit.JointCurvature.ParameterSpace`

```lean
abbrev ParameterSpace := ℝ × Coordinate4
```

**def** `ChatgptAudit.JointCurvature.jointPartial`

```lean
def jointPartial (F : ParameterSpace → ℝ) (v : ParameterSpace) (z : ParameterSpace) : ℝ :=
  fderiv ℝ F z v
```

**def** `ChatgptAudit.JointCurvature.JointSmoothConnectionOn`

```lean
def JointSmoothConnectionOn (W : Set ParameterSpace) (Gamma : ℝ → ConnectionField4) : Prop :=
  ∀ i a b, ContDiffOn ℝ ∞ (fun z : ParameterSpace => Gamma z.1 z.2 i a b) W
```

**def** `ChatgptAudit.JointCurvature.connectionTimeDerivative`

```lean
def connectionTimeDerivative (Gamma : ℝ → ConnectionField4) (t : ℝ) : ConnectionField4 :=
  fun x i a b => jointPartial (fun z => Gamma z.1 z.2 i a b) (1,0) (t,x)
```

**theorem** `ChatgptAudit.JointCurvature.joint_partial_smooth` (proof elided · prova elidida)

```lean
theorem joint_partial_smooth (W : Set ParameterSpace) (hW : IsOpen W)
    (F : ParameterSpace → ℝ) (hF : ContDiffOn ℝ ∞ F W) (v : ParameterSpace) :
    ContDiffOn ℝ ∞ (jointPartial F v) W := …
```

**theorem** `ChatgptAudit.JointCurvature.joint_partial_second` (proof elided · prova elidida)

```lean
theorem joint_partial_second (F : ParameterSpace → ℝ) (z : ParameterSpace)
    (hF : ContDiffAt ℝ ∞ F z) (v w : ParameterSpace) :
    jointPartial (jointPartial F v) w z = fderiv ℝ (fderiv ℝ F) z w v := …
```

**theorem** `ChatgptAudit.JointCurvature.joint_partials_commute` (proof elided · prova elidida)

```lean
theorem joint_partials_commute (F : ParameterSpace → ℝ) (z : ParameterSpace)
    (hF : ContDiffAt ℝ ∞ F z) (v w : ParameterSpace) :
    jointPartial (jointPartial F v) w z = jointPartial (jointPartial F w) v z := …
```

**theorem** `ChatgptAudit.JointCurvature.time_slice_derivative` (proof elided · prova elidida)

```lean
theorem time_slice_derivative (F : ParameterSpace → ℝ) (t : ℝ) (x : Coordinate4)
    (hF : DifferentiableAt ℝ F (t,x)) :
    HasDerivAt (fun s => F (s,x)) (jointPartial F (1,0) (t,x)) t := …
```

**theorem** `ChatgptAudit.JointCurvature.space_slice_partial` (proof elided · prova elidida)

```lean
theorem space_slice_partial (F : ParameterSpace → ℝ) (t : ℝ) (x : Coordinate4)
    (hF : DifferentiableAt ℝ F (t,x)) (i : Fin 4) :
    coordinatePartial (fun y => F (t,y)) x i =
      jointPartial F (0,Pi.single i 1) (t,x) := …
```

**theorem** `ChatgptAudit.JointCurvature.time_derivative_of_space_partial` (proof elided · prova elidida)

```lean
theorem time_derivative_of_space_partial
    (W : Set ParameterSpace) (hW : IsOpen W) (F : ParameterSpace → ℝ)
    (hF : ContDiffOn ℝ ∞ F W) (t : ℝ) (x : Coordinate4) (hz : (t,x)∈W) (i : Fin 4) :
    HasDerivAt (fun s => coordinatePartial (fun y => F (s,y)) x i)
      (coordinatePartial (fun y => jointPartial F (1,0) (t,y)) x i) t := …
```

**theorem** `ChatgptAudit.JointCurvature.connection_parameter_derivative` (proof elided · prova elidida)

```lean
theorem connection_parameter_derivative
    (W : Set ParameterSpace) (hW : IsOpen W) (Gamma : ℝ → ConnectionField4)
    (hG : JointSmoothConnectionOn W Gamma) (t : ℝ) (x : Coordinate4)
    (hz : (t,x)∈W) (i a b : Fin 4) :
    HasDerivAt (fun s => Gamma s x i a b) (connectionTimeDerivative Gamma t x i a b) t := …
```

**theorem** `ChatgptAudit.JointCurvature.connection_first_jet_parameter_derivative` (proof elided · prova elidida)

```lean
theorem connection_first_jet_parameter_derivative
    (W : Set ParameterSpace) (hW : IsOpen W) (Gamma : ℝ → ConnectionField4)
    (hG : JointSmoothConnectionOn W Gamma) (t : ℝ) (x : Coordinate4)
    (hz : (t,x)∈W) (i j a b : Fin 4) :
    HasDerivAt (fun s => connectionFirstJet (Gamma s) x i j a b)
      (connectionFirstJet (connectionTimeDerivative Gamma t) x i j a b) t := …
```

**theorem** `ChatgptAudit.JointCurvature.curvature_of_joint_family_derivative` (proof elided · prova elidida)

```lean
theorem curvature_of_joint_family_derivative
    (W : Set ParameterSpace) (hW : IsOpen W) (Gamma : ℝ → ConnectionField4)
    (hG : JointSmoothConnectionOn W Gamma) (t : ℝ) (x : Coordinate4)
    (hz : (t,x)∈W) (i j a b : Fin 4) :
    HasDerivAt (fun s => coordinateCurvature (Gamma s) x i j a b)
      (curvatureVariation (Gamma t) (connectionTimeDerivative Gamma t) x i j a b) t := …
```

**theorem** `ChatgptAudit.JointCurvature.ricci_of_joint_family_derivative` (proof elided · prova elidida)

```lean
theorem ricci_of_joint_family_derivative
    (W : Set ParameterSpace) (hW : IsOpen W) (Gamma : ℝ → ConnectionField4)
    (hG : JointSmoothConnectionOn W Gamma) (t : ℝ) (x : Coordinate4)
    (hz : (t,x)∈W) (b j : Fin 4) :
    HasDerivAt (fun s => coordinateRicci (Gamma s) x b j)
      (ricciVariation (Gamma t) (connectionTimeDerivative Gamma t) x b j) t := …
```

### `TGLExt.JointPreparationCovariance` · v350 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/JointPreparationCovariance.lean)

**def** `ChatgptAudit.JointCovariance.frameMetric`

```lean
def frameMetric (E g : Tensor4) : Tensor4 := Eᵀ*g*E
```

**def** `ChatgptAudit.JointCovariance.frameInverse`

```lean
def frameInverse (D gi : Tensor4) : Tensor4 := D*gi*Dᵀ
```

**def** `ChatgptAudit.JointCovariance.frameCovectors`

```lean
def frameCovectors {ι : Type} (E : Tensor4) (w : ι → Coordinate4) : ι → Coordinate4 :=
  fun j => Eᵀ *ᵥ w j
```

**theorem** `ChatgptAudit.JointCovariance.frame_covectors_identity` (proof elided · prova elidida)

```lean
theorem frame_covectors_identity {ι : Type} (w : ι → Coordinate4) :
    frameCovectors 1 w=w := …
```

**theorem** `ChatgptAudit.JointCovariance.frame_covectors_composition` (proof elided · prova elidida)

```lean
theorem frame_covectors_composition {ι : Type} (E F : Tensor4) (w : ι → Coordinate4) :
    frameCovectors F (frameCovectors E w)=frameCovectors (E*F) w := …
```

**theorem** `ChatgptAudit.JointCovariance.frame_covectors_recovered` (proof elided · prova elidida)

```lean
theorem frame_covectors_recovered {ι : Type} (E D : Tensor4) (hED : E*D=1)
    (w : ι → Coordinate4) : frameCovectors D (frameCovectors E w)=w := …
```

**theorem** `ChatgptAudit.JointCovariance.transported_frequency` (proof elided · prova elidida)

```lean
theorem transported_frequency {ι : Type} (E : Tensor4) (w : ι → Coordinate4)
    (d : Coordinate4) (j : ι) :
    covectorRead (frameCovectors E w j) d=covectorRead (w j) (E *ᵥ d) := …
```

**theorem** `ChatgptAudit.JointCovariance.transported_null_direction` (proof elided · prova elidida)

```lean
theorem transported_null_direction (E g : Tensor4) (d : Coordinate4) :
    tensorQuad (frameMetric E g) d=0 ↔ tensorQuad g (E *ᵥ d)=0 := …
```

**theorem** `ChatgptAudit.JointCovariance.transported_inverse_is_inverse` (proof elided · prova elidida)

```lean
theorem transported_inverse_is_inverse (E D g gi : Tensor4)
    (hED : E*D=1) (hDE : D*E=1) (hgi : gi*g=1) :
    frameInverse D gi * frameMetric E g=1 := …
```

**theorem** `ChatgptAudit.JointCovariance.transported_inverse_quad` (proof elided · prova elidida)

```lean
theorem transported_inverse_quad (E D gi : Tensor4) (hED : E*D=1) (w : Coordinate4) :
    tensorQuad (frameInverse D gi) (Eᵀ *ᵥ w)=tensorQuad gi w := …
```

**theorem** `ChatgptAudit.JointCovariance.transported_covector_stress` (proof elided · prova elidida)

```lean
theorem transported_covector_stress (E D g gi : Tensor4) (hED : E*D=1)
    (w : Coordinate4) (coupling : ℝ) :
    covectorStress (frameMetric E g) (frameInverse D gi) (Eᵀ *ᵥ w) coupling =
      Eᵀ * covectorStress g gi w coupling * E := …
```

**theorem** `ChatgptAudit.JointCovariance.transported_finite_source` (proof elided · prova elidida)

```lean
theorem transported_finite_source (E D g gi : Tensor4) (hED : E*D=1)
    (w : ι → Coordinate4) (weight coupling : ι → ℝ) :
    (∑ j, weight j • covectorStress (frameMetric E g) (frameInverse D gi)
      (frameCovectors E w j) (coupling j)) =
      Eᵀ * (∑ j, weight j • covectorStress g gi (w j) (coupling j)) * E := …
```

**theorem** `ChatgptAudit.JointCovariance.joint_curve_frame_covariance` (proof elided · prova elidida)

```lean
theorem joint_curve_frame_covariance (C : UnitaryLabelData ι) (E : Tensor4)
    (w : ι → Coordinate4) (d : Coordinate4) :
    jointCovectorCurve C (frameCovectors E w) d=jointCovectorCurve C w (E *ᵥ d) := …
```

**theorem** `ChatgptAudit.JointCovariance.joint_weights_frame_covariance` (proof elided · prova elidida)

```lean
theorem joint_weights_frame_covariance (C : UnitaryLabelData ι) (E : Tensor4)
    (w : ι → Coordinate4) (d : Coordinate4) (t : ℝ) :
    (jointCovectorCurve C (frameCovectors E w) d).weights t =
      (jointCovectorCurve C w (E *ᵥ d)).weights t := …
```

**theorem** `ChatgptAudit.JointCovariance.joint_response_frame_covariance` (proof elided · prova elidida)

```lean
theorem joint_response_frame_covariance (C : UnitaryLabelData ι) (E : Tensor4)
    (w : ι → Coordinate4) (d : Coordinate4) :
    jointResponse C (fun j => covectorRead (frameCovectors E w j) d) =
      jointResponse C (fun j => covectorRead (w j) (E *ᵥ d)) := …
```

**theorem** `ChatgptAudit.JointCovariance.joint_flow_frame_covariance` (proof elided · prova elidida)

```lean
theorem joint_flow_frame_covariance [DecidableEq ι] (C : UnitaryLabelData ι)
    (E : Tensor4) (w : ι → Coordinate4) (d : Coordinate4) (t : ℝ) :
    jointBlockFlow C (fun j => covectorRead (frameCovectors E w j) d) t =
      jointBlockFlow C (fun j => covectorRead (w j) (E *ᵥ d)) t := …
```

**theorem** `ChatgptAudit.JointCovariance.joint_amplitude_frame_covariance` (proof elided · prova elidida)

```lean
theorem joint_amplitude_frame_covariance (C : UnitaryLabelData ι)
    (E : Tensor4) (w : ι → Coordinate4) (d : Coordinate4) (t : ℝ) :
    jointBlockAmplitude C (fun j => covectorRead (frameCovectors E w j) d) t =
      jointBlockAmplitude C (fun j => covectorRead (w j) (E *ᵥ d)) t := …
```

### `TGLExt.JointUnitaryPreparation` · v350 · 32 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/JointUnitaryPreparation.lean)

**structure** `ChatgptAudit.JointUnitary.UnitaryLabelData`

```lean
structure UnitaryLabelData (ι : Type) [Fintype ι] where
  weight : ι → ℝ
  weight_pos : ∀ j, 0 < weight j
  weight_sum : ∑ j, weight j = 1
  axisA : ι → ℝ
  axisB : ι → ℝ
  initialU : ι → ℝ
  initialV : ι → ℝ
  axis_normalized : ∀ j, (axisA j)^2 + (axisB j)^2 = 1
  initial_normalized : ∀ j, (initialU j)^2 + (initialV j)^2 = 1
  positive_u : ∀ j, 0 < initialU j
  positive_v : ∀ j, 0 < initialV j
```

**def** `ChatgptAudit.JointUnitary.labelledWeights`

```lean
def labelledWeights (weight : ι → ℝ) (p : ι → Fin 2 → ℝ) :
    ι × Fin 2 → ℝ := fun k => weight k.1 * p k.1 k.2
```

**def** `ChatgptAudit.JointUnitary.jointBase`

```lean
def jointBase (C : UnitaryLabelData ι) : ι × Fin 2 → ℝ :=
  labelledWeights C.weight (fun j => baseWeights (C.initialU j) (C.initialV j))
```

**def** `ChatgptAudit.JointUnitary.jointWeights`

```lean
def jointWeights (C : UnitaryLabelData ι) (frequency : ι → ℝ) (t : ℝ) :
    ι × Fin 2 → ℝ :=
  labelledWeights C.weight (fun j => pairWeights (C.axisA j) (C.axisB j)
    (frequency j) (C.initialU j) (C.initialV j) t)
```

**theorem** `ChatgptAudit.JointUnitary.joint_weights_normalized` (proof elided · prova elidida)

```lean
theorem joint_weights_normalized (C : UnitaryLabelData ι)
    (frequency : ι → ℝ) (t : ℝ) : ∑ k, jointWeights C frequency t k = 1 := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_weights_nonnegative` (proof elided · prova elidida)

```lean
theorem joint_weights_nonnegative (C : UnitaryLabelData ι)
    (frequency : ι → ℝ) (t : ℝ) : ∀ k, 0 ≤ jointWeights C frequency t k := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_base_positive` (proof elided · prova elidida)

```lean
theorem joint_base_positive (C : UnitaryLabelData ι) : ∀ k, 0 < jointBase C k := …
```

**def** `ChatgptAudit.JointUnitary.jointUnitaryCurve`

```lean
def jointUnitaryCurve (C : UnitaryLabelData ι) (frequency : ι → ℝ) :
    DiagonalStateCurve (jointBase C) where …
```

**theorem** `ChatgptAudit.JointUnitary.joint_curve_tangent_zero` (proof elided · prova elidida)

```lean
theorem joint_curve_tangent_zero (C : UnitaryLabelData ι) (frequency : ι → ℝ) :
    (jointUnitaryCurve C frequency).tangent 0 = 0 := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_weights_positive_near` (proof elided · prova elidida)

```lean
theorem joint_weights_positive_near (C : UnitaryLabelData ι) (frequency : ι → ℝ) :
    ∀ᶠ t in 𝓝 (0 : ℝ), ∀ k, 0 < jointWeights C frequency t k := …
```

**theorem** `ChatgptAudit.JointUnitary.entropy_atom_scaled` (proof elided · prova elidida)

```lean
theorem entropy_atom_scaled (weight q : ℝ) :
    entropyAtom (weight*q) = weight * entropyAtom q - weight*q*Real.log weight := …
```

**theorem** `ChatgptAudit.JointUnitary.entropy_labelled_decomposition` (proof elided · prova elidida)

```lean
theorem entropy_labelled_decomposition (weight : ι → ℝ) (p : ι → Fin 2 → ℝ)
    (hn : ∀ j, ∑ b, p j b = 1) :
    finiteEntropy (labelledWeights weight p) =
      finiteEntropy weight + ∑ j, weight j * finiteEntropy (p j) := …
```

**theorem** `ChatgptAudit.JointUnitary.modular_labelled_decomposition` (proof elided · prova elidida)

```lean
theorem modular_labelled_decomposition (weight : ι → ℝ)
    (hw : ∀ j, 0 < weight j) (p r : ι → Fin 2 → ℝ)
    (hp : ∀ j b, 0 < p j b) (hnp : ∀ j, ∑ b, p j b = 1)
    (hnr : ∀ j, ∑ b, r j b = 1) :
    modularIncrement (labelledWeights weight p) (labelledWeights weight r) =
      ∑ j, weight j * modularIncrement (p j) (r j) := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_entropy_decomposition` (proof elided · prova elidida)

```lean
theorem joint_entropy_decomposition (C : UnitaryLabelData ι)
    (frequency : ι → ℝ) (t : ℝ) :
    finiteEntropy (jointWeights C frequency t) = finiteEntropy C.weight +
      ∑ j, C.weight j * finiteEntropy
        (pairWeights (C.axisA j) (C.axisB j) (frequency j) (C.initialU j) (C.initialV j) t) := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_base_entropy_decomposition` (proof elided · prova elidida)

```lean
theorem joint_base_entropy_decomposition (C : UnitaryLabelData ι) :
    finiteEntropy (jointBase C) = finiteEntropy C.weight +
      ∑ j, C.weight j * finiteEntropy (baseWeights (C.initialU j) (C.initialV j)) := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_entropy_increment` (proof elided · prova elidida)

```lean
theorem joint_entropy_increment (C : UnitaryLabelData ι)
    (frequency : ι → ℝ) (t : ℝ) :
    finiteEntropy (jointWeights C frequency t) - finiteEntropy (jointBase C) =
      ∑ j, C.weight j * (finiteEntropy
        (pairWeights (C.axisA j) (C.axisB j) (frequency j) (C.initialU j) (C.initialV j) t) -
          finiteEntropy (baseWeights (C.initialU j) (C.initialV j))) := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_modular_increment` (proof elided · prova elidida)

```lean
theorem joint_modular_increment (C : UnitaryLabelData ι)
    (frequency : ι → ℝ) (t : ℝ) :
    modularIncrement (jointBase C) (jointWeights C frequency t) =
      ∑ j, C.weight j * modularIncrement (baseWeights (C.initialU j) (C.initialV j))
        (pairWeights (C.axisA j) (C.axisB j) (frequency j) (C.initialU j) (C.initialV j) t) := …
```

**def** `ChatgptAudit.JointUnitary.jointResponse`

```lean
def jointResponse (C : UnitaryLabelData ι) (frequency : ι → ℝ) : ℝ :=
  ∑ j, C.weight j * unitaryResponse (C.axisA j) (C.axisB j)
    (frequency j) (C.initialU j) (C.initialV j)
```

**theorem** `ChatgptAudit.JointUnitary.joint_modular_quadratic_limit` (proof elided · prova elidida)

```lean
theorem joint_modular_quadratic_limit (C : UnitaryLabelData ι) (frequency : ι → ℝ) :
    Tendsto (fun t => modularIncrement (jointBase C) (jointWeights C frequency t) / t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (jointResponse C frequency)) := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem joint_entropy_quadratic_limit (C : UnitaryLabelData ι) (frequency : ι → ℝ) :
    Tendsto (fun t => (finiteEntropy (jointWeights C frequency t) - finiteEntropy (jointBase C)) / t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (jointResponse C frequency)) := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_relative_entropy_quadratic_zero` (proof elided · prova elidida)

```lean
theorem joint_relative_entropy_quadratic_zero (C : UnitaryLabelData ι) (frequency : ι → ℝ) :
    Tendsto (fun t => diagonalRelativeEntropy (jointWeights C frequency t) (jointBase C) / t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 0) := …
```

**def** `ChatgptAudit.JointUnitary.jointCovectorCurve`

```lean
def jointCovectorCurve (C : UnitaryLabelData ι) (w : ι → Coordinate4) (direction : Coordinate4) :
    DiagonalStateCurve (jointBase C) :=
  jointUnitaryCurve C (fun j => covectorRead (w j) direction)
```

**theorem** `ChatgptAudit.JointUnitary.joint_covector_response` (proof elided · prova elidida)

```lean
theorem joint_covector_response (C : UnitaryLabelData ι)
    (w : ι → Coordinate4) (direction : Coordinate4) :
    jointResponse C (fun j => covectorRead (w j) direction) =
      ∑ j, C.weight j * unitaryResponse (C.axisA j) (C.axisB j)
        1 (C.initialU j) (C.initialV j) * (covectorRead (w j) direction)^2 := …
```

**def** `ChatgptAudit.JointUnitary.jointBlockFlow`

> Matrix.blockDiagonal uses (branch,label); probabilities explicitly use (label,branch).

```lean
def jointBlockFlow [DecidableEq ι] (C : UnitaryLabelData ι) (frequency : ι → ℝ) (t : ℝ) :
    Matrix (Fin 2 × ι) (Fin 2 × ι) ℂ :=
  Matrix.blockDiagonal (fun j => pairFlow (C.axisA j) (C.axisB j) (frequency j) t)
```

**theorem** `ChatgptAudit.JointUnitary.joint_block_flow_unitary` (proof elided · prova elidida)

```lean
theorem joint_block_flow_unitary [DecidableEq ι] (C : UnitaryLabelData ι)
    (frequency : ι → ℝ) (t : ℝ) :
    (jointBlockFlow C frequency t)ᴴ * jointBlockFlow C frequency t = 1 ∧
      jointBlockFlow C frequency t * (jointBlockFlow C frequency t)ᴴ = 1 := …
```

**def** `ChatgptAudit.JointUnitary.jointInitialAmplitude`

```lean
def jointInitialAmplitude (C : UnitaryLabelData ι) (k : Fin 2 × ι) : ℂ :=
  (Real.sqrt (C.weight k.2) : ℂ) * initialPair (C.initialU k.2) (C.initialV k.2) k.1
```

**def** `ChatgptAudit.JointUnitary.jointBlockAmplitude`

```lean
def jointBlockAmplitude (C : UnitaryLabelData ι) (frequency : ι → ℝ) (t : ℝ)
    (k : Fin 2 × ι) : ℂ :=
  (Real.sqrt (C.weight k.2) : ℂ) * evolvedPair (C.axisA k.2) (C.axisB k.2)
    (frequency k.2) (C.initialU k.2) (C.initialV k.2) t k.1
```

**theorem** `ChatgptAudit.JointUnitary.joint_block_amplitude_weights` (proof elided · prova elidida)

```lean
theorem joint_block_amplitude_weights (C : UnitaryLabelData ι)
    (frequency : ι → ℝ) (t : ℝ) (k : Fin 2 × ι) :
    jointBlockAmplitude C frequency t k * star (jointBlockAmplitude C frequency t k) =
      (jointWeights C frequency t (k.2,k.1) : ℂ) := …
```

**theorem** `ChatgptAudit.JointUnitary.joint_block_flow_prepares_amplitude` (proof elided · prova elidida)

```lean
theorem joint_block_flow_prepares_amplitude [DecidableEq ι]
    (C : UnitaryLabelData ι) (frequency : ι → ℝ) (t : ℝ) :
    jointBlockFlow C frequency t *ᵥ jointInitialAmplitude C = jointBlockAmplitude C frequency t := …
```

**def** `ChatgptAudit.JointUnitary.twoLabelData`

> A concrete two-label preparation with faithful diagonal base.

```lean
def twoLabelData : UnitaryLabelData (Fin 2) where
  weight := fun _ => 1/2
  weight_pos := by intro j; norm_num
  weight_sum := by norm_num [Fin.sum_univ_two]
  axisA := fun _ => 0
  axisB := fun _ => 1
  initialU := fun _ => 3/5
  initialV := fun _ => 4/5
  axis_normalized := by intro j; norm_num
  initial_normalized := by intro j; norm_num
  positive_u := by intro j; norm_num
  positive_v := by intro j; norm_num
```

**theorem** `ChatgptAudit.JointUnitary.two_label_positive_response` (proof elided · prova elidida)

```lean
theorem two_label_positive_response : 0 < jointResponse twoLabelData (fun _ => 1) := …
```

**theorem** `ChatgptAudit.JointUnitary.two_label_zero_tangent_positive_response` (proof elided · prova elidida)

```lean
theorem two_label_zero_tangent_positive_response :
    (jointUnitaryCurve twoLabelData (fun _ => 1)).tangent 0 = 0 ∧
      0 < jointResponse twoLabelData (fun _ => 1) := …
```

### `TGLExt.LeviCivitaLieVariation` · v350 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeviCivitaLieVariation.lean)

**def** `ChatgptAudit.MetricLieConnection.coordinateConnectionLie`

```lean
def coordinateConnectionLie (Gamma : ConnectionField4) (V : VectorField4) :
    ConnectionField4 := fun x i =>
  matrixTransport V (fun y => Gamma y i) x +
    (∑ k : Fin 4, vectorJacobian V x k i • Gamma x k) +
    Gamma x i*vectorJacobian V x - vectorJacobian V x*Gamma x i +
    tensorFieldJet (vectorJacobian V) x i
```

**theorem** `ChatgptAudit.MetricLieConnection.smooth_matrix_inverse` (proof elided · prova elidida)

```lean
theorem smooth_matrix_inverse (U : Set Coordinate4) (g : TensorField4)
    (hg : SmoothMatrixOn U g) (hi : ∀ x∈U, IsUnit (g x)) :
    SmoothMatrixOn U (fun x => (g x)⁻¹) := …
```

**theorem** `ChatgptAudit.MetricLieConnection.actual_inverse_left` (proof elided · prova elidida)

```lean
theorem actual_inverse_left (g : Tensor4) (hi : IsUnit g) : g⁻¹*g=1 := …
```

**theorem** `ChatgptAudit.MetricLieConnection.actual_inverse_right` (proof elided · prova elidida)

```lean
theorem actual_inverse_right (g : Tensor4) (hi : IsUnit g) : g*g⁻¹=1 := …
```

**theorem** `ChatgptAudit.MetricLieConnection.matrix_inverse_spatial_jet` (proof elided · prova elidida)

```lean
theorem matrix_inverse_spatial_jet (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hg : SmoothMatrixOn U g) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    tensorFieldJet (fun y => (g y)⁻¹) x i =
      -(g x)⁻¹*tensorFieldJet g x i*(g x)⁻¹ := …
```

**theorem** `ChatgptAudit.MetricLieConnection.lower_metric_spatial_jet` (proof elided · prova elidida)

```lean
theorem lower_metric_spatial_jet (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hg : SmoothMatrixOn U g)
    (x : Coordinate4) (hx : x∈U) (r i : Fin 4) :
    tensorFieldJet (fun y => lowerChristoffelJet (tensorFieldJet g y) i) x r =
      lowerChristoffelJet (fun k => tensorFieldJet (fun y => tensorFieldJet g y k) x r) i := …
```

**theorem** `ChatgptAudit.MetricLieConnection.levi_civita_spatial_jet` (proof elided · prova elidida)

```lean
theorem levi_civita_spatial_jet (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hg : SmoothMatrixOn U g) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) (r i : Fin 4) :
    connectionFirstJet (leviCivitaField g (fun y => (g y)⁻¹)) x r i =
      (-(g x)⁻¹*tensorFieldJet g x r*(g x)⁻¹)*
        lowerChristoffelJet (tensorFieldJet g x) i +
      (g x)⁻¹*lowerChristoffelJet
        (fun k => tensorFieldJet (fun y => tensorFieldJet g y k) x r) i := …
```

**theorem** `ChatgptAudit.MetricLieConnection.metric_jet_symmetric` (proof elided · prova elidida)

```lean
theorem metric_jet_symmetric (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hs : ∀ x∈U, (g x)ᵀ=g x)
    (x : Coordinate4) (hx : x∈U) (i a b : Fin 4) :
    tensorFieldJet g x i a b=tensorFieldJet g x i b a := …
```

**theorem** `ChatgptAudit.MetricLieConnection.metric_lie_connection_variation` (proof elided · prova elidida)

```lean
theorem metric_lie_connection_variation (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    metricConnectionVariation g (coordinateMetricLie g V) x i =
      coordinateConnectionLie (leviCivitaField g (fun y => (g y)⁻¹)) V x i := …
```

**theorem** `ChatgptAudit.MetricLieConnection.metric_lie_connection_first_derivative` (proof elided · prova elidida)

```lean
theorem metric_lie_connection_first_derivative
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    HasDerivAt (fun t => perturbedLeviCivita g (coordinateMetricLie g V) t x i)
      (coordinateConnectionLie (leviCivitaField g (fun y => (g y)⁻¹)) V x i) 0 := …
```

**theorem** `ChatgptAudit.MetricLieConnection.metric_lie_ricci_reduced_to_connection` (proof elided · prova elidida)

```lean
theorem metric_lie_ricci_reduced_to_connection
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hs : ∀ x∈U, (g x)ᵀ=g x) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) (b j : Fin 4) :
    HasDerivAt (fun t => coordinateRicci
      (perturbedLeviCivita g (coordinateMetricLie g V) t) x b j)
      (ricciVariation (leviCivitaField g (fun y => (g y)⁻¹))
        (coordinateConnectionLie (leviCivitaField g (fun y => (g y)⁻¹)) V) x b j) 0 := …
```

### `TGLExt.LeviCivitaMetricVariation` · v350 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeviCivitaMetricVariation.lean)

**def** `ChatgptAudit.MetricVariation.metricPerturbation`

```lean
def metricPerturbation (g h : TensorField4) (t : ℝ) : TensorField4 :=
  fun x => g x + t • h x
```

**def** `ChatgptAudit.MetricVariation.perturbedMetricInverse`

```lean
def perturbedMetricInverse (g h : TensorField4) (t : ℝ) : TensorField4 :=
  fun x => (metricPerturbation g h t x)⁻¹
```

**def** `ChatgptAudit.MetricVariation.perturbedLeviCivita`

```lean
def perturbedLeviCivita (g h : TensorField4) (t : ℝ) :=
  leviCivitaField (metricPerturbation g h t) (perturbedMetricInverse g h t)
```

**def** `ChatgptAudit.MetricVariation.metricConnectionVariation`

```lean
def metricConnectionVariation (g h : TensorField4) (x : Coordinate4) (i : Fin 4) : Tensor4 :=
  (-((g x)⁻¹ * h x * (g x)⁻¹)) * lowerChristoffelJet (tensorFieldJet g x) i +
    (g x)⁻¹ * lowerChristoffelJet (tensorFieldJet h x) i
```

**theorem** `ChatgptAudit.MetricVariation.matrix_affine_derivative` (proof elided · prova elidida)

```lean
theorem matrix_affine_derivative (g h : Tensor4) :
    HasDerivAt (fun t : ℝ => g+t • h) h 0 := …
```

**theorem** `ChatgptAudit.MetricVariation.matrix_inverse_first_variation` (proof elided · prova elidida)

```lean
theorem matrix_inverse_first_variation (g h : Tensor4) (hg : IsUnit g) :
    HasDerivAt (fun t : ℝ => (g+t • h)⁻¹) (-(g⁻¹*h*g⁻¹)) 0 := …
```

**theorem** `ChatgptAudit.MetricVariation.lower_christoffel_add` (proof elided · prova elidida)

```lean
theorem lower_christoffel_add (dg dh : Fin 4 → Tensor4) (i : Fin 4) :
    lowerChristoffelJet (dg+dh) i = lowerChristoffelJet dg i + lowerChristoffelJet dh i := …
```

**theorem** `ChatgptAudit.MetricVariation.lower_christoffel_smul` (proof elided · prova elidida)

```lean
theorem lower_christoffel_smul (t : ℝ) (dh : Fin 4 → Tensor4) (i : Fin 4) :
    lowerChristoffelJet (t • dh) i = t • lowerChristoffelJet dh i := …
```

**theorem** `ChatgptAudit.MetricVariation.metric_perturbation_jet` (proof elided · prova elidida)

```lean
theorem metric_perturbation_jet (U : Set Coordinate4) (hU : IsOpen U)
    (g h : TensorField4) (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h)
    (x : Coordinate4) (hx : x∈U) (t : ℝ) :
    tensorFieldJet (metricPerturbation g h t) x =
      tensorFieldJet g x + t • tensorFieldJet h x := …
```

**theorem** `ChatgptAudit.MetricVariation.perturbed_levi_civita_jet_formula` (proof elided · prova elidida)

```lean
theorem perturbed_levi_civita_jet_formula (U : Set Coordinate4) (hU : IsOpen U)
    (g h : TensorField4) (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h)
    (x : Coordinate4) (hx : x∈U) (t : ℝ) (i : Fin 4) :
    perturbedLeviCivita g h t x i =
      (g x+t • h x)⁻¹ *
        (lowerChristoffelJet (tensorFieldJet g x) i +
          t • lowerChristoffelJet (tensorFieldJet h x) i) := …
```

**theorem** `ChatgptAudit.MetricVariation.levi_civita_metric_first_variation` (proof elided · prova elidida)

```lean
theorem levi_civita_metric_first_variation (U : Set Coordinate4) (hU : IsOpen U)
    (g h : TensorField4) (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h)
    (x : Coordinate4) (hx : x∈U) (hunit : IsUnit (g x)) (i : Fin 4) :
    HasDerivAt (fun t : ℝ => perturbedLeviCivita g h t x i)
      (metricConnectionVariation g h x i) 0 := …
```

**theorem** `ChatgptAudit.MetricVariation.metric_connection_variation_formula` (proof elided · prova elidida)

```lean
theorem metric_connection_variation_formula (g h : TensorField4)
    (x : Coordinate4) (i : Fin 4) :
    metricConnectionVariation g h x i =
      -(g x)⁻¹ * h x * leviCivitaField g (fun y => (g y)⁻¹) x i +
        (g x)⁻¹ * lowerChristoffelJet (tensorFieldJet h x) i := …
```

**theorem** `ChatgptAudit.MetricVariation.metric_perturbation_symmetric` (proof elided · prova elidida)

```lean
theorem metric_perturbation_symmetric (g h : TensorField4) (t : ℝ)
    (x : Coordinate4) (hg : (g x)ᵀ=g x) (hh : (h x)ᵀ=h x) :
    (metricPerturbation g h t x)ᵀ=metricPerturbation g h t x := …
```

**theorem** `ChatgptAudit.MetricVariation.matrix_perturbation_eventually_invertible` (proof elided · prova elidida)

```lean
theorem matrix_perturbation_eventually_invertible (g h : Tensor4) (hg : IsUnit g) :
    ∀ᶠ t : ℝ in 𝓝 0, IsUnit (g+t • h) := …
```

**theorem** `ChatgptAudit.MetricVariation.perturbed_levi_civita_torsion_free` (proof elided · prova elidida)

```lean
theorem perturbed_levi_civita_torsion_free (U : Set Coordinate4) (hU : IsOpen U)
    (g h : TensorField4) (hg : ∀ x∈U, (g x)ᵀ=g x) (hh : ∀ x∈U, (h x)ᵀ=h x)
    (t : ℝ) :
    ∀ x∈U, ∀ i j a, perturbedLeviCivita g h t x i a j =
      perturbedLeviCivita g h t x j a i := …
```

**theorem** `ChatgptAudit.MetricVariation.perturbed_levi_civita_metric_compatible` (proof elided · prova elidida)

```lean
theorem perturbed_levi_civita_metric_compatible (U : Set Coordinate4) (hU : IsOpen U)
    (g h : TensorField4) (hg : ∀ x∈U, (g x)ᵀ=g x) (hh : ∀ x∈U, (h x)ᵀ=h x)
    (t : ℝ) (hi : ∀ x∈U, IsUnit (metricPerturbation g h t x)) :
    ∀ x∈U, ∀ i, covariantTensorJet (metricPerturbation g h t x)
      (tensorFieldJet (metricPerturbation g h t) x) (perturbedLeviCivita g h t x) i=0 := …
```

**theorem** `ChatgptAudit.MetricVariation.constant_metric_jet` (proof elided · prova elidida)

```lean
theorem constant_metric_jet (G : Tensor4) (x : Coordinate4) :
    tensorFieldJet (fun _ => G) x=0 := …
```

**theorem** `ChatgptAudit.MetricVariation.constant_background_metric_variation` (proof elided · prova elidida)

```lean
theorem constant_background_metric_variation (G : Tensor4) (h : TensorField4)
    (x : Coordinate4) (i : Fin 4) :
    metricConnectionVariation (fun _ => G) h x i =
      G⁻¹ * lowerChristoffelJet (tensorFieldJet h x) i := …
```

### `TGLExt.LieMetricJets` · v350 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LieMetricJets.lean)

**def** `ChatgptAudit.MetricLie.vectorJacobian`

```lean
def vectorJacobian (V : VectorField4) : TensorField4 :=
  fun x a b => vectorPartial V x b a
```

**def** `ChatgptAudit.MetricLie.matrixTransport`

```lean
def matrixTransport (V : VectorField4) (g : TensorField4) : TensorField4 :=
  fun x => ∑ k : Fin 4, V x k • tensorFieldJet g x k
```

**def** `ChatgptAudit.MetricLie.lieMetricJetDerivative`

```lean
def lieMetricJetDerivative (g : Tensor4) (dg : Fin 4 → Tensor4)
    (ddg : Fin 4 → Fin 4 → Tensor4) (v : Coordinate4)
    (P : Tensor4) (H : Fin 4 → Tensor4) (i : Fin 4) : Tensor4 :=
  (∑ k : Fin 4, P k i • dg k) + (∑ k : Fin 4, v k • ddg i k) +
    (H i)ᵀ*g + Pᵀ*dg i + dg i*P + g*H i
```

**theorem** `ChatgptAudit.MetricLie.vector_jacobian_smooth` (proof elided · prova elidida)

```lean
theorem vector_jacobian_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (hV : SmoothVectorOn U V) :
    SmoothMatrixOn U (vectorJacobian V) := …
```

**theorem** `ChatgptAudit.MetricLie.vector_jacobian_hessian_symmetry` (proof elided · prova elidida)

```lean
theorem vector_jacobian_hessian_symmetry (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (hV : SmoothVectorOn U V) (x : Coordinate4) (hx : x∈U)
    (i a b : Fin 4) :
    tensorFieldJet (vectorJacobian V) x i a b =
      tensorFieldJet (vectorJacobian V) x b a i := …
```

**theorem** `ChatgptAudit.MetricLie.matrix_transport_smooth` (proof elided · prova elidida)

```lean
theorem matrix_transport_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (g : TensorField4)
    (hV : SmoothVectorOn U V) (hg : SmoothMatrixOn U g) :
    SmoothMatrixOn U (matrixTransport V g) := …
```

**theorem** `ChatgptAudit.MetricLie.coordinate_metric_lie_matrix_formula` (proof elided · prova elidida)

```lean
theorem coordinate_metric_lie_matrix_formula (g : TensorField4) (V : VectorField4)
    (x : Coordinate4) :
    coordinateMetricLie g V x = matrixTransport V g x +
      (vectorJacobian V x)ᵀ*g x + g x*vectorJacobian V x := …
```

**theorem** `ChatgptAudit.MetricLie.coordinate_metric_lie_smooth` (proof elided · prova elidida)

```lean
theorem coordinate_metric_lie_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (g : TensorField4)
    (hV : SmoothVectorOn U V) (hg : SmoothMatrixOn U g) :
    SmoothMatrixOn U (coordinateMetricLie g V) := …
```

**theorem** `ChatgptAudit.MetricLie.tensor_jet_sum` (proof elided · prova elidida)

```lean
theorem tensor_jet_sum (U : Set Coordinate4) (hU : IsOpen U)
    (A : Fin 4 → TensorField4) (hA : ∀ k, SmoothMatrixOn U (A k))
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    tensorFieldJet (fun y => ∑ k : Fin 4, A k y) x i =
      ∑ k : Fin 4, tensorFieldJet (A k) x i := …
```

**theorem** `ChatgptAudit.MetricLie.tensor_jet_scalar_product` (proof elided · prova elidida)

```lean
theorem tensor_jet_scalar_product (U : Set Coordinate4) (hU : IsOpen U)
    (f : Coordinate4 → ℝ) (A : TensorField4)
    (hf : ContDiffOn ℝ ∞ f U) (hA : SmoothMatrixOn U A)
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    tensorFieldJet (fun y => f y • A y) x i =
      coordinatePartial f x i • A x + f x • tensorFieldJet A x i := …
```

**theorem** `ChatgptAudit.MetricLie.matrix_transport_jet` (proof elided · prova elidida)

```lean
theorem matrix_transport_jet (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (g : TensorField4)
    (hV : SmoothVectorOn U V) (hg : SmoothMatrixOn U g)
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    tensorFieldJet (matrixTransport V g) x i =
      (∑ k : Fin 4, vectorJacobian V x k i • tensorFieldJet g x k) +
      ∑ k : Fin 4, V x k • tensorFieldJet (fun y => tensorFieldJet g y k) x i := …
```

**theorem** `ChatgptAudit.MetricLie.coordinate_metric_lie_jet` (proof elided · prova elidida)

```lean
theorem coordinate_metric_lie_jet (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (g : TensorField4)
    (hV : SmoothVectorOn U V) (hg : SmoothMatrixOn U g)
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    tensorFieldJet (coordinateMetricLie g V) x i =
      lieMetricJetDerivative (g x) (tensorFieldJet g x)
        (fun i k => tensorFieldJet (fun y => tensorFieldJet g y k) x i)
        (V x) (vectorJacobian V x) (tensorFieldJet (vectorJacobian V) x) i := …
```

**theorem** `ChatgptAudit.MetricLie.lower_lie_jet_identity` (proof elided · prova elidida)

```lean
theorem lower_lie_jet_identity (g : Tensor4) (dg : Fin 4 → Tensor4)
    (ddg : Fin 4 → Fin 4 → Tensor4) (v : Coordinate4)
    (P : Tensor4) (H : Fin 4 → Tensor4)
    (hg : ∀ a b, g a b=g b a)
    (hdg : ∀ i a b, dg i a b=dg i b a)
    (hddg : ∀ i k, ddg i k=ddg k i)
    (hH : ∀ i a b, H i a b=H b a i) (i : Fin 4) :
    lowerChristoffelJet (lieMetricJetDerivative g dg ddg v P H) i =
      (∑ k : Fin 4, v k • lowerChristoffelJet (ddg k) i) +
      (∑ k : Fin 4, P k i • lowerChristoffelJet dg k) +
      Pᵀ*lowerChristoffelJet dg i + lowerChristoffelJet dg i*P + g*H i := …
```

### `TGLExt.LocalInteractionCocycle` · v350 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalInteractionCocycle.lean)

**def** `ChatgptAudit.LocalCocycle.localCutoffCocycle`

```lean
def localCutoffCocycle (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) (t : ℝ) :
    Operator P := boundedCocycle (finiteModularHamiltonian P N) (localPrefix P c N) t
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_zero` (proof elided · prova elidida)

```lean
theorem local_cutoff_zero (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) :
    localCutoffCocycle P c N 0 = 1 := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_unitary` (proof elided · prova elidida)

```lean
theorem local_cutoff_unitary (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) (t : ℝ) :
    localCutoffCocycle P c N t ∈ unitary _ := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_continuous` (proof elided · prova elidida)

```lean
theorem local_cutoff_continuous (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) :
    Continuous (localCutoffCocycle P c N) := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_mem_level` (proof elided · prova elidida)

```lean
theorem local_cutoff_mem_level (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) (t : ℝ) :
    localCutoffCocycle P c N t ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_mem_factor` (proof elided · prova elidida)

```lean
theorem local_cutoff_mem_factor (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) (t : ℝ) :
    localCutoffCocycle P c N t ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.LocalCocycle.finite_inner_action_is_canonical` (proof elided · prova elidida)

```lean
theorem finite_inner_action_is_canonical (P : SiteProfile) (N : ℕ) (t : ℝ)
    (A : Operator P) (hA : A ∈ levelOperatorAlgebra P N) :
    innerAction (finiteModularHamiltonian P N) t A = modularConjugation P t A := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_twisted` (proof elided · prova elidida)

> The finite certificate uses the canonical modular action, not a substituted action.

```lean
theorem local_cutoff_twisted (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) (s t : ℝ) :
    localCutoffCocycle P c N (s+t) =
      localCutoffCocycle P c N s * modularConjugation P s (localCutoffCocycle P c N t) := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_derivative` (proof elided · prova elidida)

```lean
theorem local_cutoff_derivative (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) (t : ℝ) :
    HasDerivAt (localCutoffCocycle P c N)
      (localCutoffCocycle P c N t *
        modularConjugation P t (Complex.I • localPrefix P c N)) t := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_generator` (proof elided · prova elidida)

```lean
theorem local_cutoff_generator (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) :
    HasDerivAt (localCutoffCocycle P c N) (Complex.I • localPrefix P c N) 0 := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_ordered_bound` (proof elided · prova elidida)

```lean
theorem local_cutoff_ordered_bound (P : SiteProfile) (c : LocalInteractionData P)
    (N M : ℕ) (hNM : N ≤ M) (t : ℝ) :
    ‖localCutoffCocycle P c N t - localCutoffCocycle P c M t‖ ≤
      (2 * normTail P c N) * |t| := …
```

**def** `ChatgptAudit.LocalCocycle.localCutoffError`

```lean
def localCutoffError (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) : ℝ := 2 * normTail P c N
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_error_nonnegative` (proof elided · prova elidida)

```lean
theorem local_cutoff_error_nonnegative (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) :
    0 ≤ localCutoffError P c N := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_error_tendsto` (proof elided · prova elidida)

```lean
theorem local_cutoff_error_tendsto (P : SiteProfile) (c : LocalInteractionData P) :
    Tendsto (localCutoffError P c) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_difference_bound` (proof elided · prova elidida)

```lean
theorem local_cutoff_difference_bound (P : SiteProfile) (c : LocalInteractionData P)
    (N M : ℕ) (t : ℝ) :
    ‖localCutoffCocycle P c N t - localCutoffCocycle P c M t‖ ≤
      |t| * localCutoffError P c (min N M) := …
```

**def** `ChatgptAudit.LocalCocycle.localApproximation`

> Every finite hypothesis is discharged by the general local self-adjoint norm-summable construction.

```lean
def localApproximation (P : SiteProfile) (c : LocalInteractionData P) : CocycleApproximation P where
  cutoff := localCutoffCocycle P c
  error := localCutoffError P c
  error_nonnegative := local_cutoff_error_nonnegative P c
  error_tendsto := local_cutoff_error_tendsto P c
  difference_bound := local_cutoff_difference_bound P c
  cutoff_continuous := local_cutoff_continuous P c
  cutoff_unitary := local_cutoff_unitary P c
  cutoff_factor := local_cutoff_mem_factor P c
  cutoff_twisted := local_cutoff_twisted P c
```

**def** `ChatgptAudit.LocalCocycle.localCocycle`

```lean
def localCocycle (P : SiteProfile) (c : LocalInteractionData P) : ℝ → Operator P :=
  limitCocycle (localApproximation P c)
```

**theorem** `ChatgptAudit.LocalCocycle.local_cocycle_zero` (proof elided · prova elidida)

```lean
theorem local_cocycle_zero (P : SiteProfile) (c : LocalInteractionData P) :
    localCocycle P c 0 = 1 := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cocycle_unitary` (proof elided · prova elidida)

```lean
theorem local_cocycle_unitary (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ) :
    localCocycle P c t ∈ unitary _ := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cocycle_mem_factor` (proof elided · prova elidida)

```lean
theorem local_cocycle_mem_factor (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ) :
    localCocycle P c t ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cocycle_continuous` (proof elided · prova elidida)

```lean
theorem local_cocycle_continuous (P : SiteProfile) (c : LocalInteractionData P) :
    Continuous (localCocycle P c) := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cocycle_twisted` (proof elided · prova elidida)

```lean
theorem local_cocycle_twisted (P : SiteProfile) (c : LocalInteractionData P) (s t : ℝ) :
    localCocycle P c (s+t) = localCocycle P c s * modularConjugation P s (localCocycle P c t) := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_tendsto` (proof elided · prova elidida)

```lean
theorem local_cutoff_tendsto (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ) :
    Tendsto (fun N => localCutoffCocycle P c N t) atTop (𝓝 (localCocycle P c t)) := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cutoff_uniform_on_compact` (proof elided · prova elidida)

```lean
theorem local_cutoff_uniform_on_compact (P : SiteProfile) (c : LocalInteractionData P)
    (K : Set ℝ) (hK : IsCompact K) :
    TendstoUniformlyOn (localCutoffCocycle P c) (localCocycle P c) atTop K := …
```

**theorem** `ChatgptAudit.LocalCocycle.local_cocycle_cutoff_bound` (proof elided · prova elidida)

```lean
theorem local_cocycle_cutoff_bound (P : SiteProfile) (c : LocalInteractionData P) (N : ℕ) (t : ℝ) :
    ‖localCocycle P c t - localCutoffCocycle P c N t‖ ≤ |t| * localCutoffError P c N := …
```

### `TGLExt.LocalInteractionData` · v350 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalInteractionData.lean)

**structure** `ChatgptAudit.LocalInteraction.LocalInteractionData`

> Absolute norm summability and finite support, with no pairwise commutation requirement.

```lean
structure LocalInteractionData (P : SiteProfile) where
  term : ℕ → (TowerHilbert P →L[ℂ] TowerHilbert P)
  selfadjoint : ∀ j, IsSelfAdjoint (term j)
  support : ∀ j, term j ∈ levelOperatorAlgebra P (j+1)
  norm_summable : Summable (fun j => ‖term j‖)
```

**def** `ChatgptAudit.LocalInteraction.localPrefix`

```lean
def localPrefix (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    InteractionOperator P := ∑ j ∈ Finset.range N, D.term j
```

**def** `ChatgptAudit.LocalInteraction.localPotential`

```lean
def localPotential (P : SiteProfile) (D : LocalInteractionData P) : InteractionOperator P :=
  ∑' j, D.term j
```

**def** `ChatgptAudit.LocalInteraction.normTail`

```lean
def normTail (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) : ℝ :=
  ∑' j, ‖D.term (j+N)‖
```

**theorem** `ChatgptAudit.LocalInteraction.local_term_summable` (proof elided · prova elidida)

```lean
theorem local_term_summable (P : SiteProfile) (D : LocalInteractionData P) :
    Summable D.term := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_prefix_mem_level` (proof elided · prova elidida)

```lean
theorem local_prefix_mem_level (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    localPrefix P D N ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_prefix_selfadjoint` (proof elided · prova elidida)

```lean
theorem local_prefix_selfadjoint (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    IsSelfAdjoint (localPrefix P D N) := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_term_mem_factor` (proof elided · prova elidida)

```lean
theorem local_term_mem_factor (P : SiteProfile) (D : LocalInteractionData P) (j : ℕ) :
    D.term j ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_prefix_mem_factor` (proof elided · prova elidida)

```lean
theorem local_prefix_mem_factor (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    localPrefix P D N ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_prefix_tendsto` (proof elided · prova elidida)

```lean
theorem local_prefix_tendsto (P : SiteProfile) (D : LocalInteractionData P) :
    Tendsto (localPrefix P D) atTop (𝓝 (localPotential P D)) := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_potential_selfadjoint` (proof elided · prova elidida)

```lean
theorem local_potential_selfadjoint (P : SiteProfile) (D : LocalInteractionData P) :
    IsSelfAdjoint (localPotential P D) := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_potential_mem_factor` (proof elided · prova elidida)

```lean
theorem local_potential_mem_factor (P : SiteProfile) (D : LocalInteractionData P) :
    localPotential P D ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_potential_norm_bound` (proof elided · prova elidida)

```lean
theorem local_potential_norm_bound (P : SiteProfile) (D : LocalInteractionData P) :
    ‖localPotential P D‖ ≤ ∑' j, ‖D.term j‖ := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_prefix_uniform_bound` (proof elided · prova elidida)

```lean
theorem local_prefix_uniform_bound (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    ‖localPrefix P D N‖ ≤ ∑' j, ‖D.term j‖ := …
```

**theorem** `ChatgptAudit.LocalInteraction.norm_tail_nonnegative` (proof elided · prova elidida)

```lean
theorem norm_tail_nonnegative (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    0 ≤ normTail P D N := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_prefix_add_tail` (proof elided · prova elidida)

```lean
theorem local_prefix_add_tail (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    localPrefix P D N + (∑' j, D.term (j+N)) = localPotential P D := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_potential_sub_prefix` (proof elided · prova elidida)

```lean
theorem local_potential_sub_prefix (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    localPotential P D - localPrefix P D N = ∑' j, D.term (j+N) := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_cutoff_error` (proof elided · prova elidida)

```lean
theorem local_cutoff_error (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    ‖localPotential P D - localPrefix P D N‖ ≤ normTail P D N := …
```

**theorem** `ChatgptAudit.LocalInteraction.norm_tail_as_remainder` (proof elided · prova elidida)

```lean
theorem norm_tail_as_remainder (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    normTail P D N = (∑' j, ‖D.term j‖) - ∑ j ∈ Finset.range N, ‖D.term j‖ := …
```

**theorem** `ChatgptAudit.LocalInteraction.norm_tail_antitone` (proof elided · prova elidida)

```lean
theorem norm_tail_antitone (P : SiteProfile) (D : LocalInteractionData P) :
    Antitone (normTail P D) := …
```

**theorem** `ChatgptAudit.LocalInteraction.norm_tail_tendsto` (proof elided · prova elidida)

```lean
theorem norm_tail_tendsto (P : SiteProfile) (D : LocalInteractionData P) :
    Tendsto (normTail P D) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_prefix_difference` (proof elided · prova elidida)

```lean
theorem local_prefix_difference (P : SiteProfile) (D : LocalInteractionData P)
    (N M : ℕ) (hNM : N ≤ M) :
    ‖localPrefix P D N - localPrefix P D M‖ ≤ 2 * normTail P D N := …
```

**def** `ChatgptAudit.LocalInteraction.localOrbit`

```lean
def localOrbit (P : SiteProfile) (D : LocalInteractionData P) (t : ℝ) :
    InteractionOperator P := modularConjugation P t (localPotential P D)
```

**def** `ChatgptAudit.LocalInteraction.localPrefixOrbit`

```lean
def localPrefixOrbit (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) (t : ℝ) :
    InteractionOperator P := modularConjugation P t (localPrefix P D N)
```

**theorem** `ChatgptAudit.LocalInteraction.local_prefix_orbit_continuous` (proof elided · prova elidida)

```lean
theorem local_prefix_orbit_continuous (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) :
    Continuous (localPrefixOrbit P D N) := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_orbit_cutoff_error` (proof elided · prova elidida)

```lean
theorem local_orbit_cutoff_error (P : SiteProfile) (D : LocalInteractionData P) (N : ℕ) (t : ℝ) :
    ‖localOrbit P D t - localPrefixOrbit P D N t‖ ≤ normTail P D N := …
```

**theorem** `ChatgptAudit.LocalInteraction.local_orbit_continuous` (proof elided · prova elidida)

```lean
theorem local_orbit_continuous (P : SiteProfile) (D : LocalInteractionData P) :
    Continuous (localOrbit P D) := …
```

### `TGLExt.LocalInteractionDynamics` · v350 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalInteractionDynamics.lean)

**def** `ChatgptAudit.LocalDynamics.localCocycleUnitary`

```lean
def localCocycleUnitary (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ) :
    unitary (Operator P) := ⟨localCocycle P c t,local_cocycle_unitary P c t⟩
```

**def** `ChatgptAudit.LocalDynamics.localDynamics`

```lean
def localDynamics (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ) :
    Operator P ≃⋆ₐ[ℂ] Operator P :=
  (modularConjugation P t).trans
    (Unitary.conjStarAlgAut ℂ (Operator P) (localCocycleUnitary P c t))
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_formula` (proof elided · prova elidida)

```lean
theorem local_dynamics_formula (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ)
    (A : Operator P) :
    localDynamics P c t A =
      localCocycle P c t * modularConjugation P t A * star (localCocycle P c t) := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_zero` (proof elided · prova elidida)

```lean
theorem local_dynamics_zero (P : SiteProfile) (c : LocalInteractionData P) (A : Operator P) :
    localDynamics P c 0 A=A := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_zero_equiv` (proof elided · prova elidida)

```lean
theorem local_dynamics_zero_equiv (P : SiteProfile) (c : LocalInteractionData P) :
    localDynamics P c 0=(StarAlgEquiv.refl : Operator P ≃⋆ₐ[ℂ] Operator P) := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_group` (proof elided · prova elidida)

```lean
theorem local_dynamics_group (P : SiteProfile) (c : LocalInteractionData P) (s t : ℝ)
    (A : Operator P) :
    localDynamics P c s (localDynamics P c t A)=localDynamics P c (s+t) A := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_inverse_left` (proof elided · prova elidida)

```lean
theorem local_dynamics_inverse_left (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ)
    (A : Operator P) :
    localDynamics P c (-t) (localDynamics P c t A)=A := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_inverse_right` (proof elided · prova elidida)

```lean
theorem local_dynamics_inverse_right (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ)
    (A : Operator P) :
    localDynamics P c t (localDynamics P c (-t) A)=A := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_symm` (proof elided · prova elidida)

```lean
theorem local_dynamics_symm (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ) :
    (localDynamics P c t).symm=localDynamics P c (-t) := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_mul` (proof elided · prova elidida)

```lean
theorem local_dynamics_mul (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ)
    (A B : Operator P) :
    localDynamics P c t (A*B)=localDynamics P c t A*localDynamics P c t B := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_star` (proof elided · prova elidida)

```lean
theorem local_dynamics_star (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ)
    (A : Operator P) :
    localDynamics P c t (star A)=star (localDynamics P c t A) := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_mem_factor` (proof elided · prova elidida)

```lean
theorem local_dynamics_mem_factor (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ)
    (A : Operator P) (hA : A∈theFactorObject P) :
    localDynamics P c t A∈theFactorObject P := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_factor_iff` (proof elided · prova elidida)

```lean
theorem local_dynamics_factor_iff (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ)
    (A : Operator P) :
    A∈theFactorObject P ↔ localDynamics P c t A∈theFactorObject P := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_norm` (proof elided · prova elidida)

```lean
theorem local_dynamics_norm (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ)
    (A : Operator P) :
    ‖localDynamics P c t A‖=‖A‖ := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_isometry` (proof elided · prova elidida)

```lean
theorem local_dynamics_isometry (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ) :
    Isometry (localDynamics P c t) := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_operator_continuous` (proof elided · prova elidida)

```lean
theorem local_dynamics_operator_continuous (P : SiteProfile) (c : LocalInteractionData P)
    (t : ℝ) : Continuous (localDynamics P c t) := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_orbit_continuous` (proof elided · prova elidida)

```lean
theorem local_dynamics_orbit_continuous (P : SiteProfile) (c : LocalInteractionData P)
    (A : Operator P) (hA : Continuous (fun t : ℝ => modularConjugation P t A)) :
    Continuous (fun t : ℝ => localDynamics P c t A) := …
```

**theorem** `ChatgptAudit.LocalDynamics.local_dynamics_potential_orbit_continuous` (proof elided · prova elidida)

```lean
theorem local_dynamics_potential_orbit_continuous (P : SiteProfile) (c : LocalInteractionData P) :
    Continuous (fun t : ℝ => localDynamics P c t (localPotential P c)) := …
```

### `TGLExt.LocalInteractionGenerator` · v350 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalInteractionGenerator.lean)

**theorem** `ChatgptAudit.LocalGenerator.local_cutoff_generators_tendsto` (proof elided · prova elidida)

```lean
theorem local_cutoff_generators_tendsto (P : SiteProfile) (c : LocalInteractionData P) :
    Tendsto (fun N => Complex.I • localPrefix P c N) atTop
      (𝓝 (Complex.I • localPotential P c)) := …
```

**theorem** `ChatgptAudit.LocalGenerator.local_cocycle_generator_zero` (proof elided · prova elidida)

> The derivative of the infinite cocycle is derived from its linear cutoff error.

```lean
theorem local_cocycle_generator_zero (P : SiteProfile) (c : LocalInteractionData P) :
    HasDerivAt (localCocycle P c) (Complex.I • localPotential P c) 0 := …
```

**theorem** `ChatgptAudit.LocalGenerator.local_cocycle_generator_equation` (proof elided · prova elidida)

```lean
theorem local_cocycle_generator_equation (P : SiteProfile) (c : LocalInteractionData P) (t : ℝ) :
    HasDerivAt (localCocycle P c)
      (localCocycle P c t * (Complex.I • modularConjugation P t (localPotential P c))) t := …
```

**theorem** `ChatgptAudit.LocalGenerator.local_cocycle_differentiable` (proof elided · prova elidida)

```lean
theorem local_cocycle_differentiable (P : SiteProfile) (c : LocalInteractionData P) :
    Differentiable ℝ (localCocycle P c) := …
```

**theorem** `ChatgptAudit.LocalGenerator.constant_local_cocycle_forces_zero_potential` (proof elided · prova elidida)

```lean
theorem constant_local_cocycle_forces_zero_potential (P : SiteProfile) (c : LocalInteractionData P)
    (h : ∀ t, localCocycle P c t = 1) : localPotential P c = 0 := …
```

**theorem** `ChatgptAudit.LocalGenerator.nonzero_local_potential_has_nontrivial_cocycle` (proof elided · prova elidida)

```lean
theorem nonzero_local_potential_has_nontrivial_cocycle (P : SiteProfile) (c : LocalInteractionData P)
    (h : localPotential P c ≠ 0) : ¬ ∀ t : ℝ, localCocycle P c t = 1 := …
```

### `TGLExt.LocalInteractionUniqueness` · v350 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalInteractionUniqueness.lean)

**theorem** `ChatgptAudit.LocalUniqueness.local_cocycle_unique` (proof elided · prova elidida)

```lean
theorem local_cocycle_unique (P : SiteProfile) (c : LocalInteractionData P)
    (u : ℝ → Operator P)
    (hc : ∀ s t, u (s+t) = u s * modularConjugation P s (u t))
    (hd : HasDerivAt u (Complex.I • localPotential P c) 0)
    (h0 : u 0 = 1) : u = localCocycle P c := …
```

**theorem** `ChatgptAudit.LocalUniqueness.same_potential_same_cocycle` (proof elided · prova elidida)

```lean
theorem same_potential_same_cocycle (P : SiteProfile) (c d : LocalInteractionData P)
    (h : localPotential P c = localPotential P d) :
    localCocycle P c = localCocycle P d := …
```

**theorem** `ChatgptAudit.LocalUniqueness.same_potential_same_dynamics` (proof elided · prova elidida)

```lean
theorem same_potential_same_dynamics (P : SiteProfile) (c d : LocalInteractionData P)
    (h : localPotential P c = localPotential P d) (t : ℝ) (A : Operator P) :
    localDynamics P c t A = localDynamics P d t A := …
```

**theorem** `ChatgptAudit.LocalUniqueness.same_cocycle_same_potential` (proof elided · prova elidida)

```lean
theorem same_cocycle_same_potential (P : SiteProfile) (c d : LocalInteractionData P)
    (h : localCocycle P c = localCocycle P d) :
    localPotential P c = localPotential P d := …
```

**theorem** `ChatgptAudit.LocalUniqueness.potential_eq_iff_cocycle_eq` (proof elided · prova elidida)

```lean
theorem potential_eq_iff_cocycle_eq (P : SiteProfile) (c d : LocalInteractionData P) :
    localPotential P c = localPotential P d ↔ localCocycle P c = localCocycle P d := …
```

### `TGLExt.MetricEinsteinVariation` · v350 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MetricEinsteinVariation.lean)

**def** `ChatgptAudit.MetricEinsteinVariation.scalarMetricVariation`

```lean
def scalarMetricVariation (g h : TensorField4) (x : Coordinate4) : ℝ :=
  ∑ i : Fin 4, ∑ j : Fin 4, (
    (-(g x)⁻¹*h x*(g x)⁻¹) i j *
      coordinateRicci (leviCivitaField g (fun y => (g y)⁻¹)) x i j +
    (g x)⁻¹ i j * ricciVariation (leviCivitaField g (fun y => (g y)⁻¹))
      (metricConnectionVariation g h) x i j)
```

**def** `ChatgptAudit.MetricEinsteinVariation.einsteinMetricVariation`

```lean
def einsteinMetricVariation (g h : TensorField4) (x : Coordinate4) : Tensor4 :=
  ricciVariation (leviCivitaField g (fun y => (g y)⁻¹))
    (metricConnectionVariation g h) x -
  (scalarMetricVariation g h x / 2) • g x -
  (coordinateScalarCurvature (fun y => (g y)⁻¹)
    (leviCivitaField g (fun y => (g y)⁻¹)) x / 2) • h x
```

**theorem** `ChatgptAudit.MetricEinsteinVariation.metric_scalar_first_variation` (proof elided · prova elidida)

```lean
theorem metric_scalar_first_variation
    (U : Set Coordinate4) (hU : IsOpen U) (g h : TensorField4)
    (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h)
    (hi : ∀ x ∈ U, IsUnit (g x)) (x : Coordinate4) (hx : x ∈ U) :
    HasDerivAt (fun t => coordinateScalarCurvature
      (perturbedMetricInverse g h t) (perturbedLeviCivita g h t) x)
      (scalarMetricVariation g h x) 0 := …
```

**theorem** `ChatgptAudit.MetricEinsteinVariation.metric_einstein_first_variation_component` (proof elided · prova elidida)

```lean
theorem metric_einstein_first_variation_component
    (U : Set Coordinate4) (hU : IsOpen U) (g h : TensorField4)
    (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h)
    (hi : ∀ x ∈ U, IsUnit (g x)) (x : Coordinate4) (hx : x ∈ U) (i j : Fin 4) :
    HasDerivAt (fun t => geometricEinsteinTensor (metricPerturbation g h t)
      (perturbedMetricInverse g h t) (perturbedLeviCivita g h t) x i j)
      (einsteinMetricVariation g h x i j) 0 := …
```

**theorem** `ChatgptAudit.MetricEinsteinVariation.metric_einstein_first_variation` (proof elided · prova elidida)

```lean
theorem metric_einstein_first_variation
    (U : Set Coordinate4) (hU : IsOpen U) (g h : TensorField4)
    (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h)
    (hi : ∀ x ∈ U, IsUnit (g x)) (x : Coordinate4) (hx : x ∈ U) :
    HasDerivAt (fun t => geometricEinsteinTensor (metricPerturbation g h t)
      (perturbedMetricInverse g h t) (perturbedLeviCivita g h t) x)
      (einsteinMetricVariation g h x) 0 := …
```

### `TGLExt.MetricRicciVariation` · v350 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MetricRicciVariation.lean)

**def** `ChatgptAudit.MetricRicci.JointSmoothMatrixOn`

```lean
def JointSmoothMatrixOn (W : Set ParameterSpace) (A : ParameterSpace → Tensor4) : Prop :=
  ∀ i j, ContDiffOn ℝ ∞ (fun z => A z i j) W
```

**def** `ChatgptAudit.MetricRicci.metricJointField`

```lean
def metricJointField (g h : TensorField4) (z : ParameterSpace) : Tensor4 :=
  g z.2 + z.1 • h z.2
```

**def** `ChatgptAudit.MetricRicci.metricNonsingularDomain`

```lean
def metricNonsingularDomain (U : Set Coordinate4) (g h : TensorField4) : Set ParameterSpace :=
  {z | z.2∈U ∧ (metricJointField g h z).det≠0}
```

**theorem** `ChatgptAudit.MetricRicci.joint_matrix_determinant_smooth` (proof elided · prova elidida)

```lean
theorem joint_matrix_determinant_smooth
    (W : Set ParameterSpace) (A : ParameterSpace → Tensor4) (hA : JointSmoothMatrixOn W A) :
    ContDiffOn ℝ ∞ (fun z => (A z).det) W := …
```

**theorem** `ChatgptAudit.MetricRicci.joint_matrix_adjugate_smooth` (proof elided · prova elidida)

```lean
theorem joint_matrix_adjugate_smooth
    (W : Set ParameterSpace) (A : ParameterSpace → Tensor4) (hA : JointSmoothMatrixOn W A) :
    JointSmoothMatrixOn W (fun z => (A z).adjugate) := …
```

**theorem** `ChatgptAudit.MetricRicci.joint_matrix_inverse_smooth` (proof elided · prova elidida)

```lean
theorem joint_matrix_inverse_smooth
    (W : Set ParameterSpace) (A : ParameterSpace → Tensor4) (hA : JointSmoothMatrixOn W A)
    (hdet : ∀ z∈W, (A z).det≠0) :
    JointSmoothMatrixOn W (fun z => (A z)⁻¹) := …
```

**theorem** `ChatgptAudit.MetricRicci.metric_joint_field_smooth` (proof elided · prova elidida)

```lean
theorem metric_joint_field_smooth (U : Set Coordinate4) (g h : TensorField4)
    (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h) :
    JointSmoothMatrixOn {z : ParameterSpace | z.2∈U} (metricJointField g h) := …
```

**theorem** `ChatgptAudit.MetricRicci.metric_nonsingular_domain_open` (proof elided · prova elidida)

```lean
theorem metric_nonsingular_domain_open (U : Set Coordinate4) (hU : IsOpen U)
    (g h : TensorField4) (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h) :
    IsOpen (metricNonsingularDomain U g h) := …
```

**theorem** `ChatgptAudit.MetricRicci.metric_zero_in_domain` (proof elided · prova elidida)

```lean
theorem metric_zero_in_domain (U : Set Coordinate4) (g h : TensorField4)
    (x : Coordinate4) (hx : x∈U) (hi : IsUnit (g x)) :
    (0,x)∈metricNonsingularDomain U g h := …
```

**theorem** `ChatgptAudit.MetricRicci.lower_metric_jet_smooth` (proof elided · prova elidida)

```lean
theorem lower_metric_jet_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hg : SmoothMatrixOn U g) (i a b : Fin 4) :
    ContDiffOn ℝ ∞ (fun x => lowerChristoffelJet (tensorFieldJet g x) i a b) U := …
```

**theorem** `ChatgptAudit.MetricRicci.perturbed_levi_civita_joint_smooth` (proof elided · prova elidida)

```lean
theorem perturbed_levi_civita_joint_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (g h : TensorField4) (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h) :
    JointSmoothConnectionOn (metricNonsingularDomain U g h) (perturbedLeviCivita g h) := …
```

**theorem** `ChatgptAudit.MetricRicci.perturbed_levi_civita_at_zero` (proof elided · prova elidida)

```lean
theorem perturbed_levi_civita_at_zero (g h : TensorField4) :
    perturbedLeviCivita g h 0 = leviCivitaField g (fun x => (g x)⁻¹) := …
```

**theorem** `ChatgptAudit.MetricRicci.metric_time_derivative_eq_on` (proof elided · prova elidida)

```lean
theorem metric_time_derivative_eq_on (U : Set Coordinate4) (hU : IsOpen U)
    (g h : TensorField4) (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h)
    (hi : ∀ x∈U, IsUnit (g x)) :
    EqOn (connectionTimeDerivative (perturbedLeviCivita g h) 0)
      (metricConnectionVariation g h) U := …
```

**theorem** `ChatgptAudit.MetricRicci.ricci_variation_congr_on` (proof elided · prova elidida)

```lean
theorem ricci_variation_congr_on (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma C D : ConnectionField4) (hCD : EqOn C D U) (x : Coordinate4) (hx : x∈U) :
    ricciVariation Gamma C x=ricciVariation Gamma D x := …
```

**theorem** `ChatgptAudit.MetricRicci.metric_ricci_first_variation` (proof elided · prova elidida)

> The derivative is of the actual metric-induced Levi-Civita family, with no jet hypothesis.

```lean
theorem metric_ricci_first_variation
    (U : Set Coordinate4) (hU : IsOpen U) (g h : TensorField4)
    (hg : SmoothMatrixOn U g) (hh : SmoothMatrixOn U h) (hi : ∀ x∈U, IsUnit (g x))
    (x : Coordinate4) (hx : x∈U) (b j : Fin 4) :
    HasDerivAt (fun t => coordinateRicci (perturbedLeviCivita g h t) x b j)
      (ricciVariation (leviCivitaField g (fun y => (g y)⁻¹))
        (metricConnectionVariation g h) x b j) 0 := …
```

### `TGLExt.MixedGibbsFiniteAccuracy` · v350 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MixedGibbsFiniteAccuracy.lean)

**theorem** `ChatgptAudit.GibbsAccuracy.mixed_entropy_smooth` (proof elided · prova elidida)

```lean
theorem mixed_entropy_smooth {k : ℝ} (hk : 0 < k) :
    ContDiff ℝ ∞ (fun s => finiteEntropy (mixedWeights k s)) := …
```

**theorem** `ChatgptAudit.GibbsAccuracy.first_order_taylor_interval_bound` (proof elided · prova elidida)

```lean
theorem first_order_taylor_interval_bound (f : ℝ → ℝ) (a : ℝ)
    (hf : ContDiff ℝ ∞ f) (hderiv : HasDerivAt f a 0) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ s ∈ Icc (0 : ℝ) 1, |f s-f 0-a*s| ≤ C*s^2 := …
```

**theorem** `ChatgptAudit.GibbsAccuracy.mixed_entropy_parameter_remainder` (proof elided · prova elidida)

```lean
theorem mixed_entropy_parameter_remainder {k : ℝ} (hk : 0 < k) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ s ∈ Icc (0 : ℝ) 1,
      |finiteEntropy (mixedWeights k s)-finiteEntropy (mixedBase k)-
        (-k/Real.cosh k^2)*s| ≤ C*s^2 := …
```

**theorem** `ChatgptAudit.GibbsAccuracy.quadratic_entropy_remainder` (proof elided · prova elidida)

```lean
theorem quadratic_entropy_remainder {k : ℝ} (hk : 0 < k) (velocity : ℝ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ t : ℝ, velocity^2*t^2 ≤ 1 →
      |finiteEntropy (quadraticWeights k velocity t)-finiteEntropy (mixedBase k)-
        (-k/Real.cosh k^2*velocity^2)*t^2| ≤ C*t^4 := …
```

**theorem** `ChatgptAudit.GibbsAccuracy.finite_gibbs_entropy_remainder` (proof elided · prova elidida)

```lean
theorem finite_gibbs_entropy_remainder (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → Coordinate4) (d : Coordinate4) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ t : ℝ, (∀ j, (covectorRead (w j) d)^2*t^2 ≤ 1) →
      |gibbsEntropyIncrement k w d t-
        probeEntropyResponse (fun j => gibbsSlope (k j)) w d*t^2| ≤ C*t^4 := …
```

**def** `ChatgptAudit.GibbsAccuracy.ProbeClockWindow`

```lean
def ProbeClockWindow (w : J → Coordinate4) (t : ℝ) : Prop :=
  ∀ i : Fin 10, ∀ j, (covectorRead (w j) (probeDirections i))^2*t^2 ≤ 1
```

**theorem** `ChatgptAudit.GibbsAccuracy.ten_probe_gibbs_remainder` (proof elided · prova elidida)

```lean
theorem ten_probe_gibbs_remainder (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → Coordinate4) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ t : ℝ, ProbeClockWindow w t → ∀ i : Fin 10,
      |gibbsEntropyIncrement k w (probeDirections i) t-
        sampleResponse (probeEntropyResponse (fun j => gibbsSlope (k j)) w) i*t^2| ≤ C*t^4 := …
```

**theorem** `ChatgptAudit.GibbsAccuracy.gibbs_measured_source_error` (proof elided · prova elidida)

> The quartic truncation error is derived for the actual Gibbs protocol; noise is an input bound.

```lean
theorem gibbs_measured_source_error (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → Coordinate4) (g gi : Tensor4) {B G : ℝ} (hB : 0≤B)
    (hg : ∀ i j, |g i j|≤G) (hgi : ∀ i j, |gi i j|≤B) :
    ∃ C : ℝ, 0≤C ∧ ∀ (t noise : ℝ) (observed : ResponseSamples),
      t≠0 → 0≤noise → ProbeClockWindow w t →
      (∀ i, |observed i-gibbsEntropyIncrement k w (probeDirections i) t|≤noise) →
      TensorErrorBound ((1+8*G*B)*(3*(noise/t^2+C*t^2)/(2*Real.pi)))
        (decodeSource g gi (fun i => observed i/t^2))
        (decodeSource g gi (sampleResponse (probeEntropyResponse (fun j => gibbsSlope (k j)) w))) := …
```

