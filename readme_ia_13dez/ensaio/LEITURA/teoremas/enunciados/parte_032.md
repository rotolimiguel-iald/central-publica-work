<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 32 of 138 · parte 32 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_031.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_033.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.VectorCurvatureCommutator` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/VectorCurvatureCommutator.lean)

**theorem** `ChatgptAudit.covariant_vector_commutator` (proof elided · prova elidida)

```lean
theorem covariant_vector_commutator (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    covariantVectorDerivative Gamma (fun y => covariantVectorDerivative Gamma V y j) x i-
      covariantVectorDerivative Gamma (fun y => covariantVectorDerivative Gamma V y i) x j=
      (coordinateCurvature Gamma x i j).mulVec (V x) := …
```

**theorem** `ChatgptAudit.mixed_gradient_component` (proof elided · prova elidida)

```lean
theorem mixed_gradient_component (Gamma : ConnectionField4) (V : VectorField4)
    (x : Coordinate4) (i j a : Fin 4) :
    mixedCovariantDerivative Gamma (covariantVectorGradient Gamma V) x i a j=
      covariantVectorDerivative Gamma (fun y => covariantVectorDerivative Gamma V y j) x i a-
        ∑ l, Gamma x i l j*covariantVectorDerivative Gamma V x l a := …
```

**theorem** `ChatgptAudit.mixed_gradient_commutator` (proof elided · prova elidida)

```lean
theorem mixed_gradient_commutator (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U)
    (ht : ∀ i j a, Gamma x i a j=Gamma x j a i) (i j a : Fin 4) :
    mixedCovariantDerivative Gamma (covariantVectorGradient Gamma V) x i a j-
      mixedCovariantDerivative Gamma (covariantVectorGradient Gamma V) x j a i=
      (coordinateCurvature Gamma x i j).mulVec (V x) a := …
```

**theorem** `ChatgptAudit.covariant_vector_matrix_product` (proof elided · prova elidida)

```lean
theorem covariant_vector_matrix_product (Gamma : ConnectionField4)
    (A : TensorField4) (V : VectorField4) (x : Coordinate4)
    (hA : ∀ a b, DifferentiableAt ℝ (fun y => A y a b) x)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x) (i : Fin 4) :
    covariantVectorDerivative Gamma (fun y => (A y).mulVec (V y)) x i=
      (mixedCovariantDerivative Gamma A x i).mulVec (V x)+
        (A x).mulVec (covariantVectorDerivative Gamma V x i) := …
```

**theorem** `ChatgptAudit.mixed_covariant_trace` (proof elided · prova elidida)

```lean
theorem mixed_covariant_trace (Gamma : ConnectionField4) (A : TensorField4)
    (x : Coordinate4) (hA : ∀ a b, DifferentiableAt ℝ (fun y => A y a b) x) (i : Fin 4) :
    Matrix.trace (mixedCovariantDerivative Gamma A x i)=
      coordinatePartial (fun y => Matrix.trace (A y)) x i := …
```

### `TGLExt.AffineClockAndRegion` · v330 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AffineClockAndRegion.lean)

**theorem** `ChatgptAudit.Clock040.central_spray_scaled_zero` (proof elided · prova elidida)

> The actual Levi-Civita spray vanishes at every point of the central ray,
> including when its velocity is rescaled.

```lean
theorem central_spray_scaled_zero (a c u v : ℝ) :
    sprayAcceleration (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
      (centralNullCurve u) (v • centralNullDirection) = 0 := …
```

**theorem** `ChatgptAudit.Clock040.reparametrized_null_position_derivative` (proof elided · prova elidida)

```lean
theorem reparametrized_null_position_derivative (tau v : ℝ → ℝ)
    (h : ∀ t, HasDerivAt tau (v t) t) (t : ℝ) :
    HasDerivAt (fun u => centralNullCurve (tau u)) (v t • centralNullDirection) t := …
```

**theorem** `ChatgptAudit.Clock040.reparametrized_null_covariant_acceleration` (proof elided · prova elidida)

> With an actual derivative of the rescaled velocity, this is its covariant
> acceleration in the connection used in 036.

```lean
theorem reparametrized_null_covariant_acceleration (a c : ℝ) (tau v dv : ℝ → ℝ)
    (t : ℝ) :
    dv t • centralNullDirection +
      (connectionAlong (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (centralNullCurve (tau t)) (v t • centralNullDirection)).mulVec
          (v t • centralNullDirection) = dv t • centralNullDirection := …
```

**theorem** `ChatgptAudit.Clock040.affine_null_clock_acceleration_zero` (proof elided · prova elidida)

> Affineness is imposed on the same ray with its actual velocity derivative.
> It is not an identification of a state parameter with an optical parameter.

```lean
theorem affine_null_clock_acceleration_zero (a c : ℝ) (tau v dv : ℝ → ℝ)
    (hv : ∀ t, HasDerivAt v (dv t) t)
    (hgeo : ∀ t, HasDerivAt (fun u => v u • centralNullDirection)
      (sprayAcceleration (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (centralNullCurve (tau t)) (v t • centralNullDirection)) t) (t : ℝ) :
    dv t = 0 := …
```

**theorem** `ChatgptAudit.Clock040.normalized_affine_null_clock` (proof elided · prova elidida)

> Global regular contract: both parameters describe the same affine ray for
> all real parameters. Origin and initial velocity then determine the clock.

```lean
theorem normalized_affine_null_clock (a c : ℝ) (tau v dv : ℝ → ℝ)
    (htau : ∀ t, HasDerivAt tau (v t) t)
    (hv : ∀ t, HasDerivAt v (dv t) t)
    (hgeo : ∀ t, HasDerivAt (fun u => v u • centralNullDirection)
      (sprayAcceleration (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (centralNullCurve (tau t)) (v t • centralNullDirection)) t)
    (hzero : tau 0 = 0) (hone : v 0 = 1) (t : ℝ) : tau t = t := …
```

**theorem** `ChatgptAudit.Clock040.normalized_affine_null_clock_on` (proof elided · prova elidida)

> Local version on any open connected parameter interval containing zero.
> Affineness is a condition throughout the interval, not merely an initial jet.

```lean
theorem normalized_affine_null_clock_on (a c : ℝ) (I : Set ℝ)
    (hI : IsOpen I) (hconn : IsPreconnected I) (hmem : (0 : ℝ) ∈ I)
    (tau v dv : ℝ → ℝ)
    (htau : ∀ t ∈ I, HasDerivAt tau (v t) t)
    (hv : ∀ t ∈ I, HasDerivAt v (dv t) t)
    (hgeo : ∀ t ∈ I, HasDerivAt (fun u => v u • centralNullDirection)
      (sprayAcceleration (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (centralNullCurve (tau t)) (v t • centralNullDirection)) t)
    (hzero : tau 0 = 0) (hone : v 0 = 1) : Set.EqOn tau (fun t => t) I := …
```

**theorem** `ChatgptAudit.Clock040.normalized_affine_cubic_clock_coefficient` (proof elided · prova elidida)

> The cubic coefficient is zero under the preceding global affine contract.
> The two initial conditions alone would not imply this conclusion.

```lean
theorem normalized_affine_cubic_clock_coefficient (a c lam : ℝ) (v dv : ℝ → ℝ)
    (htau : ∀ t, HasDerivAt (cubicClock lam) (v t) t)
    (hv : ∀ t, HasDerivAt v (dv t) t)
    (hgeo : ∀ t, HasDerivAt (fun u => v u • centralNullDirection)
      (sprayAcceleration (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (centralNullCurve (cubicClock lam t)) (v t • centralNullDirection)) t) :
    lam = 0 := …
```

**def** `ChatgptAudit.Clock040.generatorPairAlgebra`

> Algebra generated by the specified pair, without a spacetime interpretation.

```lean
def generatorPairAlgebra (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  StarAlgebra.adjoin ℂ ({A, B} : Set (TowerHilbert P →L[ℂ] TowerHilbert P))
```

**theorem** `ChatgptAudit.Clock040.generator_pair_double_first` (proof elided · prova elidida)

```lean
theorem generator_pair_double_first (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    generatorPairAlgebra P ((2 : ℂ) • A) B = generatorPairAlgebra P A B := …
```

**theorem** `ChatgptAudit.Clock040.phase_generator_pair_local` (proof elided · prova elidida)

```lean
theorem phase_generator_pair_local (P : SiteProfile) (n m : ℕ) :
    generatorPairAlgebra P (siteZeroProjection P n) (siteZeroProjection P m) ≤
      chainLocalAlgebra P ({n, m} : Set ℕ) := …
```

**theorem** `ChatgptAudit.Clock040.region_last_site_matrix_injective` (proof elided · prova elidida)

```lean
theorem region_last_site_matrix_injective (n : ℕ) : Function.Injective (lastSiteMatrix n) := …
```

**theorem** `ChatgptAudit.Clock040.region_site_operator_injective` (proof elided · prova elidida)

```lean
theorem region_site_operator_injective (n : ℕ) : Function.Injective (siteOperator P n) := …
```

**theorem** `ChatgptAudit.Clock040.region_site_noncommutation` (proof elided · prova elidida)

```lean
theorem region_site_noncommutation (n : ℕ) :
    siteOperator P n (Matrix.single 0 0 1) * siteOperator P n (Matrix.single 0 1 1) ≠
    siteOperator P n (Matrix.single 0 1 1) * siteOperator P n (Matrix.single 0 0 1) := …
```

**theorem** `ChatgptAudit.Clock040.region_site_offdiagonal_not_local` (proof elided · prova elidida)

```lean
theorem region_site_offdiagonal_not_local {J : Set ℕ} {n : ℕ} (hn : n ∉ J) :
    siteOperator P n (Matrix.single 0 1 1) ∉ chainLocalAlgebra P J := …
```

**theorem** `ChatgptAudit.Clock040.region_chain_order_faithful` (proof elided · prova elidida)

```lean
theorem region_chain_order_faithful {I J : Set ℕ} :
    chainLocalAlgebra P I ≤ chainLocalAlgebra P J ↔ I ⊆ J := …
```

**theorem** `ChatgptAudit.Clock040.region_chain_localization_injective` (proof elided · prova elidida)

```lean
theorem region_chain_localization_injective : Function.Injective (chainLocalAlgebra P) := …
```

**theorem** `ChatgptAudit.Clock040.discrete_region_inclusion_iff` (proof elided · prova elidida)

> The existing discrete net already reflects inclusion; this adds no physical region.

```lean
theorem discrete_region_inclusion_iff (P : SiteProfile) (I J : Set ℕ) :
    chainLocalAlgebra P I ≤ chainLocalAlgebra P J ↔ I ⊆ J := …
```

**theorem** `ChatgptAudit.Clock040.bounded_phase_double_generator` (proof elided · prova elidida)

```lean
theorem bounded_phase_double_generator (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (s : ℝ) :
    boundedPhase P ((2 : ℂ) • A) s = boundedPhase P A (2 * s) := …
```

**def** `ChatgptAudit.Clock040.doubledPhaseVector`

> The actual vector orbit with its first generator doubled.

```lean
def doubledPhaseVector (P : SiteProfile) (n m : ℕ) (s t : ℝ) : TowerHilbert P :=
  (boundedPhase P ((2 : ℂ) • siteZeroProjection P n) s *
    boundedPhase P (siteZeroProjection P m) t) (hOmega P)
```

**theorem** `ChatgptAudit.Clock040.doubled_phase_vector_eq` (proof elided · prova elidida)

```lean
theorem doubled_phase_vector_eq (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    doubledPhaseVector P n m s t = twoPhaseVector P n m (2 * s) t := …
```

**def** `ChatgptAudit.Clock040.doubledPhaseRestrictedState`

```lean
def doubledPhaseRestrictedState (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    (theFactorObject P) → ℂ :=
  fun A => inner ℂ (doubledPhaseVector P n m s t)
    ((A : TowerHilbert P →L[ℂ] TowerHilbert P) (doubledPhaseVector P n m s t))
```

**theorem** `ChatgptAudit.Clock040.doubled_phase_restricted_state_eq` (proof elided · prova elidida)

> Equality holds on the entire factor, hence also on the shared local algebra.

```lean
theorem doubled_phase_restricted_state_eq (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    doubledPhaseRestrictedState P n m s t = phaseRestrictedState P n m s t := …
```

**theorem** `ChatgptAudit.Clock040.horizontal_component_complex_smul` (proof elided · prova elidida)

```lean
theorem horizontal_component_complex_smul (P : SiteProfile) (z : ℂ) (v : TowerHilbert P) :
    horizontalComponent P (z • v) = z • horizontalComponent P v := …
```

**def** `ChatgptAudit.Clock040.doubledFirstHorizontal`

```lean
def doubledFirstHorizontal (P : SiteProfile) (n m : ℕ) : TowerHilbert P :=
  horizontalComponent P (deriv (fun s : ℝ => doubledPhaseVector P n m s 0) 0)
```

**def** `ChatgptAudit.Clock040.doubledSecondHorizontal`

```lean
def doubledSecondHorizontal (P : SiteProfile) (n m : ℕ) : TowerHilbert P :=
  horizontalComponent P (deriv (fun t : ℝ => doubledPhaseVector P n m 0 t) 0)
```

**theorem** `ChatgptAudit.Clock040.doubled_first_horizontal` (proof elided · prova elidida)

```lean
theorem doubled_first_horizontal (P : SiteProfile) (n m : ℕ) :
    doubledFirstHorizontal P n m = (2 : ℂ) • phaseSiteVector P n := …
```

**theorem** `ChatgptAudit.Clock040.doubled_second_horizontal` (proof elided · prova elidida)

```lean
theorem doubled_second_horizontal (P : SiteProfile) (n m : ℕ) :
    doubledSecondHorizontal P n m = phaseSiteVector P m := …
```

**def** `ChatgptAudit.Clock040.vectorPairGram`

```lean
def vectorPairGram (P : SiteProfile) (v w : TowerHilbert P) : ScreenMatrix :=
  !![(inner ℂ v v).re, (inner ℂ v w).re;
     (inner ℂ w v).re, (inner ℂ w w).re]
```

**theorem** `ChatgptAudit.Clock040.real_inner_double_left` (proof elided · prova elidida)

```lean
theorem real_inner_double_left (P : SiteProfile) (v w : TowerHilbert P) :
    (inner ℂ ((2 : ℂ) • v) w).re = 2 * (inner ℂ v w).re := …
```

**theorem** `ChatgptAudit.Clock040.real_inner_double_right` (proof elided · prova elidida)

```lean
theorem real_inner_double_right (P : SiteProfile) (v w : TowerHilbert P) :
    (inner ℂ v ((2 : ℂ) • w)).re = 2 * (inner ℂ v w).re := …
```

**theorem** `ChatgptAudit.Clock040.vector_pair_gram_double_determinant` (proof elided · prova elidida)

```lean
theorem vector_pair_gram_double_determinant (P : SiteProfile) (v w : TowerHilbert P) :
    (vectorPairGram P ((2 : ℂ) • v) w).det = 4 * (vectorPairGram P v w).det := …
```

**def** `ChatgptAudit.Clock040.doubledPhaseGram`

> Gram and area of the actual horizontal derivatives of the doubled orbit.

```lean
def doubledPhaseGram (P : SiteProfile) (n m : ℕ) : ScreenMatrix :=
  vectorPairGram P (doubledFirstHorizontal P n m) (doubledSecondHorizontal P n m)
```

**def** `ChatgptAudit.Clock040.doubledPhaseArea`

```lean
def doubledPhaseArea (P : SiteProfile) (n m : ℕ) : ℝ :=
  screenArea (doubledPhaseGram P n m)
```

**theorem** `ChatgptAudit.Clock040.doubled_phase_gram_determinant` (proof elided · prova elidida)

```lean
theorem doubled_phase_gram_determinant (P : SiteProfile) (n m : ℕ) :
    (doubledPhaseGram P n m).det = 4 * (angularScreenGram P n m).det := …
```

**theorem** `ChatgptAudit.Clock040.doubled_phase_area` (proof elided · prova elidida)

```lean
theorem doubled_phase_area (P : SiteProfile) (n m : ℕ) :
    doubledPhaseArea P n m = 2 * angularScreenArea P n m := …
```

**theorem** `ChatgptAudit.Clock040.doubled_phase_area_ne` (proof elided · prova elidida)

```lean
theorem doubled_phase_area_ne (P : SiteProfile) {n m : ℕ} (h : n ≠ m) :
    doubledPhaseArea P n m ≠ angularScreenArea P n m := …
```

**theorem** `ChatgptAudit.Clock040.no_area_rule_for_both_generator_protocols` (proof elided · prova elidida)

> No scalar rule of just the algebra and restricted state can reproduce BOTH
> of these protocols. This does not deny an area form with specified tangent vectors.

```lean
theorem no_area_rule_for_both_generator_protocols (P : SiteProfile) {n m : ℕ} (h : n ≠ m) :
    ¬ ∃ F : StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) →
        ((theFactorObject P) → ℂ) → ℝ,
      F (generatorPairAlgebra P (siteZeroProjection P n) (siteZeroProjection P m))
        (phaseRestrictedState P n m 0 0) = angularScreenArea P n m ∧
      F (generatorPairAlgebra P ((2 : ℂ) • siteZeroProjection P n) (siteZeroProjection P m))
        (doubledPhaseRestrictedState P n m 0 0) = doubledPhaseArea P n m := …
```

**theorem** `ChatgptAudit.Clock040.reference_doubled_phase_area` (proof elided · prova elidida)

```lean
theorem reference_doubled_phase_area : doubledPhaseArea thirdThermalReference 0 1 = 4 / 9 := …
```

### `TGLExt.AngularAreaObservability` · v330 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AngularAreaObservability.lean)

**theorem** `ChatgptAudit.Angular034.first_horizontal_tangent` (proof elided · prova elidida)

```lean
theorem first_horizontal_tangent (P : SiteProfile) (n m : ℕ) :
    horizontalComponent P (deriv (fun s : ℝ => twoPhaseVector P n m s 0) 0)=
      phaseSiteVector P n := …
```

**theorem** `ChatgptAudit.Angular034.second_horizontal_tangent` (proof elided · prova elidida)

```lean
theorem second_horizontal_tangent (P : SiteProfile) (n m : ℕ) :
    horizontalComponent P (deriv (fun t : ℝ => twoPhaseVector P n m 0 t) 0)=
      phaseSiteVector P m := …
```

**theorem** `ChatgptAudit.Angular034.phase_vector_state_form` (proof elided · prova elidida)

```lean
theorem phase_vector_state_form (P : SiteProfile) (n m : ℕ) (s t : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    inner ℂ (twoPhaseVector P n m s t) (A (twoPhaseVector P n m s t))=
      omegaState P (star (twoPhaseOrbit P n m s t)*A*twoPhaseOrbit P n m s t) := …
```

**def** `ChatgptAudit.Angular034.phaseRestrictedState`

```lean
def phaseRestrictedState (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    (theFactorObject P) → ℂ :=
  fun A => inner ℂ (twoPhaseVector P n m s t) ((A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (twoPhaseVector P n m s t))
```

**theorem** `ChatgptAudit.Angular034.phase_restricted_state_eq` (proof elided · prova elidida)

```lean
theorem phase_restricted_state_eq (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    phaseRestrictedState P n m s t=
      (fun A : theFactorObject P => omegaState P (A : TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

**def** `ChatgptAudit.Angular034.phaseReading`

```lean
def phaseReading (P : SiteProfile) (n m : ℕ) (A : theFactorObject P) (s t : ℝ) : ℝ :=
  (phaseRestrictedState P n m s t A).re
```

**theorem** `ChatgptAudit.Angular034.phase_reading_constant` (proof elided · prova elidida)

```lean
theorem phase_reading_constant (P : SiteProfile) (n m : ℕ) (A : theFactorObject P) (s t : ℝ) :
    phaseReading P n m A s t=(omegaState P A.val).re := …
```

**theorem** `ChatgptAudit.Angular034.phase_reading_first_derivative` (proof elided · prova elidida)

```lean
theorem phase_reading_first_derivative (P : SiteProfile) (n m : ℕ)
    (A : theFactorObject P) (s t : ℝ) :
    HasDerivAt (fun r : ℝ => phaseReading P n m A r t) 0 s := …
```

**theorem** `ChatgptAudit.Angular034.phase_reading_second_derivative` (proof elided · prova elidida)

```lean
theorem phase_reading_second_derivative (P : SiteProfile) (n m : ℕ)
    (A : theFactorObject P) (s t : ℝ) :
    HasDerivAt (fun r : ℝ => phaseReading P n m A s r) 0 t := …
```

**def** `ChatgptAudit.Angular034.observablePhaseJacobian`

```lean
def observablePhaseJacobian (P : SiteProfile) (n m : ℕ) {k : ℕ}
    (A : Fin k → theFactorObject P) (s t : ℝ) : Matrix (Fin k) (Fin 2) ℝ :=
  fun i j => if j=0 then deriv (fun r : ℝ => phaseReading P n m (A i) r t) s
    else deriv (fun r : ℝ => phaseReading P n m (A i) s r) t
```

**theorem** `ChatgptAudit.Angular034.observable_phase_jacobian_zero` (proof elided · prova elidida)

```lean
theorem observable_phase_jacobian_zero (P : SiteProfile) (n m : ℕ) {k : ℕ}
    (A : Fin k → theFactorObject P) (s t : ℝ) :
    observablePhaseJacobian P n m A s t=0 := …
```

**def** `ChatgptAudit.Angular034.observablePhaseGram`

```lean
def observablePhaseGram (P : SiteProfile) (n m : ℕ) {k : ℕ}
    (A : Fin k → theFactorObject P) (G : Matrix (Fin k) (Fin k) ℝ) (s t : ℝ) : ScreenMatrix :=
  (observablePhaseJacobian P n m A s t)ᵀ*G*observablePhaseJacobian P n m A s t
```

**theorem** `ChatgptAudit.Angular034.observable_phase_gram_zero` (proof elided · prova elidida)

```lean
theorem observable_phase_gram_zero (P : SiteProfile) (n m : ℕ) {k : ℕ}
    (A : Fin k → theFactorObject P) (G : Matrix (Fin k) (Fin k) ℝ) (s t : ℝ) :
    observablePhaseGram P n m A G s t=0 := …
```

**theorem** `ChatgptAudit.Angular034.observable_phase_area_zero` (proof elided · prova elidida)

```lean
theorem observable_phase_area_zero (P : SiteProfile) (n m : ℕ) {k : ℕ}
    (A : Fin k → theFactorObject P) (G : Matrix (Fin k) (Fin k) ℝ) (s t : ℝ) :
    screenArea (observablePhaseGram P n m A G s t)=0 := …
```

**theorem** `ChatgptAudit.Angular034.observable_phase_area_not_angular` (proof elided · prova elidida)

```lean
theorem observable_phase_area_not_angular (P : SiteProfile) {n m : ℕ} (h : n≠m) {k : ℕ}
    (A : Fin k → theFactorObject P) (G : Matrix (Fin k) (Fin k) ℝ) :
    screenArea (observablePhaseGram P n m A G 0 0)≠angularScreenArea P n m := …
```

**theorem** `ChatgptAudit.Angular034.observable_phase_gram_not_angular` (proof elided · prova elidida)

```lean
theorem observable_phase_gram_not_angular (P : SiteProfile) {n m : ℕ} (h : n≠m) {k : ℕ}
    (A : Fin k → theFactorObject P) (G : Matrix (Fin k) (Fin k) ℝ) :
    observablePhaseGram P n m A G 0 0≠angularScreenGram P n m := …
```

**theorem** `ChatgptAudit.Angular034.reference_phase_area_split` (proof elided · prova elidida)

```lean
theorem reference_phase_area_split {k : ℕ} (A : Fin k → theFactorObject thirdThermalReference)
    (G : Matrix (Fin k) (Fin k) ℝ) :
    angularScreenArea thirdThermalReference 0 1=2/9 ∧
    angularScreenArea thirdThermalReference 0 0=0 ∧
    screenArea (observablePhaseGram thirdThermalReference 0 1 A G 0 0)=0 := …
```

### `TGLExt.AngularScreenMetric` · v330 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AngularScreenMetric.lean)

**def** `ChatgptAudit.Angular034.phaseSiteVector`

> The centered phase direction in the GNS Hilbert space.

```lean
def phaseSiteVector (P : SiteProfile) (n : ℕ) : TowerHilbert P :=
  Complex.I • centeredSiteVector P n
```

**def** `ChatgptAudit.Angular034.angularScreenGram`

> Real Gram matrix of two centered phase directions; no spacetime identification.

```lean
def angularScreenGram (P : SiteProfile) (n m : ℕ) : ScreenMatrix :=
  !![(inner ℂ (phaseSiteVector P n) (phaseSiteVector P n)).re,
      (inner ℂ (phaseSiteVector P n) (phaseSiteVector P m)).re;
     (inner ℂ (phaseSiteVector P m) (phaseSiteVector P n)).re,
      (inner ℂ (phaseSiteVector P m) (phaseSiteVector P m)).re]
```

**def** `ChatgptAudit.Angular034.angularScreenArea`

> The area density of the specified pair of GNS phase directions.

```lean
def angularScreenArea (P : SiteProfile) (n m : ℕ) : ℝ :=
  screenArea (angularScreenGram P n m)
```

**theorem** `ChatgptAudit.Angular034.phase_site_inner` (proof elided · prova elidida)

```lean
theorem phase_site_inner (P : SiteProfile) (n m : ℕ) :
    inner ℂ (phaseSiteVector P n) (phaseSiteVector P m)=
      inner ℂ (centeredSiteVector P n) (centeredSiteVector P m) := …
```

**theorem** `ChatgptAudit.Angular034.phase_site_omega_inner` (proof elided · prova elidida)

```lean
theorem phase_site_omega_inner (P : SiteProfile) (n : ℕ) :
    inner ℂ (hOmega P) (phaseSiteVector P n)=0 := …
```

**theorem** `ChatgptAudit.Angular034.angular_screen_gram_distinct` (proof elided · prova elidida)

```lean
theorem angular_screen_gram_distinct (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    angularScreenGram P n m=
      !![P.w n*(1-P.w n),0;0,P.w m*(1-P.w m)] := …
```

**theorem** `ChatgptAudit.Angular034.angular_screen_determinant` (proof elided · prova elidida)

```lean
theorem angular_screen_determinant (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    (angularScreenGram P n m).det=
      (P.w n*(1-P.w n))*(P.w m*(1-P.w m)) := …
```

**theorem** `ChatgptAudit.Angular034.angular_screen_determinant_positive` (proof elided · prova elidida)

```lean
theorem angular_screen_determinant_positive (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    0<(angularScreenGram P n m).det := …
```

**theorem** `ChatgptAudit.Angular034.angular_screen_area_positive` (proof elided · prova elidida)

```lean
theorem angular_screen_area_positive (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    0<angularScreenArea P n m := …
```

**theorem** `ChatgptAudit.Angular034.angular_screen_gram_repeated` (proof elided · prova elidida)

```lean
theorem angular_screen_gram_repeated (P : SiteProfile) (n : ℕ) :
    angularScreenGram P n n=
      !![P.w n*(1-P.w n),P.w n*(1-P.w n);
         P.w n*(1-P.w n),P.w n*(1-P.w n)] := …
```

**theorem** `ChatgptAudit.Angular034.angular_screen_determinant_repeated` (proof elided · prova elidida)

```lean
theorem angular_screen_determinant_repeated (P : SiteProfile) (n : ℕ) :
    (angularScreenGram P n n).det=0 := …
```

**theorem** `ChatgptAudit.Angular034.angular_screen_area_repeated` (proof elided · prova elidida)

```lean
theorem angular_screen_area_repeated (P : SiteProfile) (n : ℕ) :
    angularScreenArea P n n=0 := …
```

**theorem** `ChatgptAudit.Angular034.reference_angular_screen_area` (proof elided · prova elidida)

```lean
theorem reference_angular_screen_area :
    angularScreenArea thirdThermalReference 0 1=2/9 := …
```

**theorem** `ChatgptAudit.Angular034.reference_repeated_angular_screen_area` (proof elided · prova elidida)

```lean
theorem reference_repeated_angular_screen_area :
    angularScreenArea thirdThermalReference 0 0=0 := …
```

### `TGLExt.ApproximateBoostFlow` · v330 · 47 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ApproximateBoostFlow.lean)

**def** `ChatgptAudit.Boost044.boostField`

> The affine boost field in the original plane-wave coordinates.

```lean
def boostField (rate : ℝ) (x : Coordinate4) : Coordinate4 :=
  ![-rate * x 3, 0, 0, -rate * x 0]
```

**def** `ChatgptAudit.Boost044.boostGenerator`

```lean
def boostGenerator (rate : ℝ) : Tensor4 :=
  !![0,0,0,-rate; 0,0,0,0; 0,0,0,0; -rate,0,0,0]
```

**def** `ChatgptAudit.Boost044.boostEven`

```lean
def boostEven (rate s : ℝ) : ℝ :=
  (Real.exp (-rate*s) + Real.exp (rate*s))/2
```

**def** `ChatgptAudit.Boost044.boostOdd`

```lean
def boostOdd (rate s : ℝ) : ℝ :=
  (Real.exp (-rate*s) - Real.exp (rate*s))/2
```

**def** `ChatgptAudit.Boost044.boostMatrix`

> The actual differential of the finite boost map.

```lean
def boostMatrix (rate s : ℝ) : Tensor4 :=
  !![boostEven rate s,0,0,boostOdd rate s;
    0,1,0,0; 0,0,1,0;
    boostOdd rate s,0,0,boostEven rate s]
```

**def** `ChatgptAudit.Boost044.boostFlow`

```lean
def boostFlow (rate s : ℝ) (x : Coordinate4) : Coordinate4 :=
  (boostMatrix rate s).mulVec x
```

**def** `ChatgptAudit.Boost044.boostMatrixAction`

> Matrix action as a continuous linear map on the same coordinate space.

```lean
def boostMatrixAction (M : Tensor4) : Coordinate4 →L[ℝ] Coordinate4 :=
  ContinuousLinearMap.pi (fun i =>
    ∑ j : Fin 4, M i j •
      (ContinuousLinearMap.proj j : Coordinate4 →L[ℝ] ℝ))
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_action_apply` (proof elided · prova elidida)

```lean
theorem boost_matrix_action_apply (M : Tensor4) (x : Coordinate4) :
    boostMatrixAction M x = M.mulVec x := …
```

**theorem** `ChatgptAudit.Boost044.boost_even_add_odd` (proof elided · prova elidida)

```lean
theorem boost_even_add_odd (rate s : ℝ) :
    boostEven rate s + boostOdd rate s = Real.exp (-rate*s) := …
```

**theorem** `ChatgptAudit.Boost044.boost_even_sub_odd` (proof elided · prova elidida)

```lean
theorem boost_even_sub_odd (rate s : ℝ) :
    boostEven rate s - boostOdd rate s = Real.exp (rate*s) := …
```

**theorem** `ChatgptAudit.Boost044.boost_exponential_product` (proof elided · prova elidida)

```lean
theorem boost_exponential_product (rate s : ℝ) :
    Real.exp (-rate*s) * Real.exp (rate*s) = 1 := …
```

**theorem** `ChatgptAudit.Boost044.boost_coeff_hyperbolic` (proof elided · prova elidida)

```lean
theorem boost_coeff_hyperbolic (rate s : ℝ) :
    boostEven rate s ^ 2 - boostOdd rate s ^ 2 = 1 := …
```

**theorem** `ChatgptAudit.Boost044.boost_even_add` (proof elided · prova elidida)

```lean
theorem boost_even_add (rate s t : ℝ) :
    boostEven rate (s+t) =
      boostEven rate s * boostEven rate t + boostOdd rate s * boostOdd rate t := …
```

**theorem** `ChatgptAudit.Boost044.boost_odd_add` (proof elided · prova elidida)

```lean
theorem boost_odd_add (rate s t : ℝ) :
    boostOdd rate (s+t) =
      boostEven rate s * boostOdd rate t + boostOdd rate s * boostEven rate t := …
```

**theorem** `ChatgptAudit.Boost044.boost_even_hasDerivAt` (proof elided · prova elidida)

```lean
theorem boost_even_hasDerivAt (rate s : ℝ) :
    HasDerivAt (boostEven rate) (-rate * boostOdd rate s) s := …
```

**theorem** `ChatgptAudit.Boost044.boost_odd_hasDerivAt` (proof elided · prova elidida)

```lean
theorem boost_odd_hasDerivAt (rate s : ℝ) :
    HasDerivAt (boostOdd rate) (-rate * boostEven rate s) s := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_smooth` (proof elided · prova elidida)

```lean
theorem boost_field_smooth (rate : ℝ) :
    SmoothVectorOn Set.univ (boostField rate) := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_origin` (proof elided · prova elidida)

```lean
theorem boost_field_origin (rate : ℝ) : boostField rate 0 = 0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_central` (proof elided · prova elidida)

```lean
theorem boost_field_central (rate t : ℝ) :
    boostField rate (centralNullCurve t) = (-rate*t) • centralNullDirection := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_future_central` (proof elided · prova elidida)

```lean
theorem boost_field_future_central (rate t : ℝ) (hrate : 0 < rate) (ht : t < 0) :
    0 < boostField rate (centralNullCurve t) 0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_frequency` (proof elided · prova elidida)

```lean
theorem boost_field_frequency (rate : ℝ) (x : Coordinate4) :
    dotProduct waveCovector (boostField rate x) = -rate * opticalPhaseCoordinate x := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_as_linear` (proof elided · prova elidida)

```lean
theorem boost_field_as_linear (rate : ℝ) :
    boostField rate = (boostMatrixAction (boostGenerator rate) : Coordinate4 → Coordinate4) := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_hasFDerivAt` (proof elided · prova elidida)

```lean
theorem boost_field_hasFDerivAt (rate : ℝ) (x : Coordinate4) :
    HasFDerivAt (boostField rate) (boostMatrixAction (boostGenerator rate)) x := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_partial` (proof elided · prova elidida)

```lean
theorem boost_field_partial (rate : ℝ) (x : Coordinate4) (i : Fin 4) :
    vectorPartial (boostField rate) x i = (fun j => boostGenerator rate j i) := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_zero` (proof elided · prova elidida)

```lean
theorem boost_matrix_zero (rate : ℝ) : boostMatrix rate 0 = 1 := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_add` (proof elided · prova elidida)

```lean
theorem boost_matrix_add (rate s t : ℝ) :
    boostMatrix rate (s+t) = boostMatrix rate s * boostMatrix rate t := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_mul_neg` (proof elided · prova elidida)

```lean
theorem boost_matrix_mul_neg (rate s : ℝ) :
    boostMatrix rate s * boostMatrix rate (-s) = 1 := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_neg_mul` (proof elided · prova elidida)

```lean
theorem boost_matrix_neg_mul (rate s : ℝ) :
    boostMatrix rate (-s) * boostMatrix rate s = 1 := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_hasDerivAt` (proof elided · prova elidida)

```lean
theorem boost_matrix_hasDerivAt (rate s : ℝ) :
    HasDerivAt (boostMatrix rate) (boostGenerator rate * boostMatrix rate s) s := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_hasDerivAt_zero` (proof elided · prova elidida)

```lean
theorem boost_matrix_hasDerivAt_zero (rate : ℝ) :
    HasDerivAt (boostMatrix rate) (boostGenerator rate) 0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_coordinates` (proof elided · prova elidida)

```lean
theorem boost_flow_coordinates (rate s : ℝ) (x : Coordinate4) :
    boostFlow rate s x =
      ![boostEven rate s * x 0 + boostOdd rate s * x 3,
        x 1, x 2, boostOdd rate s * x 0 + boostEven rate s * x 3] := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_zero` (proof elided · prova elidida)

```lean
theorem boost_flow_zero (rate : ℝ) (x : Coordinate4) : boostFlow rate 0 x = x := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_add` (proof elided · prova elidida)

```lean
theorem boost_flow_add (rate s t : ℝ) (x : Coordinate4) :
    boostFlow rate (s+t) x = boostFlow rate s (boostFlow rate t x) := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_neg_left` (proof elided · prova elidida)

```lean
theorem boost_flow_neg_left (rate s : ℝ) (x : Coordinate4) :
    boostFlow rate (-s) (boostFlow rate s x) = x := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_neg_right` (proof elided · prova elidida)

```lean
theorem boost_flow_neg_right (rate s : ℝ) (x : Coordinate4) :
    boostFlow rate s (boostFlow rate (-s) x) = x := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_hasDerivAt` (proof elided · prova elidida)

```lean
theorem boost_flow_hasDerivAt (rate s : ℝ) (x : Coordinate4) :
    HasDerivAt (fun q => boostFlow rate q x)
      (boostField rate (boostFlow rate s x)) s := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_hasFDerivAt` (proof elided · prova elidida)

```lean
theorem boost_flow_hasFDerivAt (rate s : ℝ) (x : Coordinate4) :
    HasFDerivAt (boostFlow rate s) (boostMatrixAction (boostMatrix rate s)) x := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_fderiv` (proof elided · prova elidida)

> The spatial Jacobian is certified independently of the time derivative.

```lean
theorem boost_flow_fderiv (rate s : ℝ) (x : Coordinate4) :
    fderiv ℝ (boostFlow rate s) x = boostMatrixAction (boostMatrix rate s) := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_one` (proof elided · prova elidida)

```lean
theorem boost_flow_one (rate s : ℝ) (x : Coordinate4) :
    boostFlow rate s x 1 = x 1 := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_two` (proof elided · prova elidida)

```lean
theorem boost_flow_two (rate s : ℝ) (x : Coordinate4) :
    boostFlow rate s x 2 = x 2 := …
```

**theorem** `ChatgptAudit.Boost044.boost_phase_coordinate` (proof elided · prova elidida)

```lean
theorem boost_phase_coordinate (rate s : ℝ) (x : Coordinate4) :
    opticalPhaseCoordinate (boostFlow rate s x) =
      Real.exp (-rate*s) * opticalPhaseCoordinate x := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_central` (proof elided · prova elidida)

```lean
theorem boost_flow_central (rate s t : ℝ) :
    boostFlow rate s (centralNullCurve t) =
      centralNullCurve (Real.exp (-rate*s)*t) := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_covector` (proof elided · prova elidida)

```lean
theorem boost_matrix_covector (rate s : ℝ) :
    (boostMatrix rate s)ᵀ.mulVec waveCovector =
      Real.exp (-rate*s) • waveCovector := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_flat_preserving` (proof elided · prova elidida)

> Exact preservation of the flat metric; no claim of exact plane-wave symmetry.

```lean
theorem boost_matrix_flat_preserving (rate s : ℝ) :
    (boostMatrix rate s)ᵀ * eta4 * boostMatrix rate s = eta4 := …
```

**theorem** `ChatgptAudit.Boost044.boost_field_rate_zero` (proof elided · prova elidida)

```lean
theorem boost_field_rate_zero (x : Coordinate4) : boostField 0 x = 0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_matrix_rate_zero` (proof elided · prova elidida)

```lean
theorem boost_matrix_rate_zero (s : ℝ) : boostMatrix 0 s = 1 := …
```

**theorem** `ChatgptAudit.Boost044.boost_flow_rate_zero` (proof elided · prova elidida)

```lean
theorem boost_flow_rate_zero (s : ℝ) (x : Coordinate4) : boostFlow 0 s x = x := …
```

### `TGLExt.BinaryRelativeQuartic` · v330 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BinaryRelativeQuartic.lean)

**theorem** `ChatgptAudit.Quartic037.binary_affine_derivative` (proof elided · prova elidida)

```lean
theorem binary_affine_derivative (k y : ℝ) (i : Fin 2) :
    HasDerivAt (fun z : ℝ => siteW (1 / 3 + k * z) i)
      (if i = 0 then k else -k) y := …
```

**def** `ChatgptAudit.Quartic037.binaryAffineCurve`

```lean
def binaryAffineCurve (k : ℝ) : DiagonalStateCurve (siteW (1 / 3)) where
  weights y := siteW (1 / 3 + k * y)
  tangent _ i := if i = 0 then k else -k
  at_zero i := by simp only [mul_zero, add_zero]
  trace_one y := siteW_sum _
  derivative_zero i := binary_affine_derivative k 0 i
  derivative_past := Filter.Eventually.of_forall (fun y i => binary_affine_derivative k y i)
  tangent_continuous i := continuousAt_const
```

**theorem** `ChatgptAudit.Quartic037.binary_affine_relative_quadratic_limit` (proof elided · prova elidida)

```lean
theorem binary_affine_relative_quadratic_limit (k : ℝ) :
    Tendsto
      (fun y : ℝ => diagonalRelativeEntropy (siteW (1 / 3 + k * y))
        (siteW (1 / 3)) / y ^ 2)
      (𝓝[<] 0) (𝓝 ((9 / 4) * k ^ 2)) := …
```

**def** `ChatgptAudit.Quartic037.binaryRelativeAt`

```lean
def binaryRelativeAt (k t : ℝ) : ℝ :=
  diagonalRelativeEntropy (siteW (1 / 3 - k * regularParameter t)) (siteW (1 / 3))
```

**theorem** `ChatgptAudit.Quartic037.quartic_punctured_time_nonzero` (proof elided · prova elidida)

```lean
theorem quartic_punctured_time_nonzero : ∀ᶠ t : ℝ in 𝓝[≠] 0, t ≠ 0 := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_time_tendsto_zero` (proof elided · prova elidida)

```lean
theorem quartic_time_tendsto_zero :
    Tendsto (fun t : ℝ => t) (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_regular_parameter_tendsto_zero` (proof elided · prova elidida)

```lean
theorem quartic_regular_parameter_tendsto_zero :
    Tendsto regularParameter (𝓝[≠] (0 : ℝ)) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_negative_regular_parameter_tendsto` (proof elided · prova elidida)

```lean
theorem quartic_negative_regular_parameter_tendsto :
    Tendsto (fun t : ℝ => -regularParameter t) (𝓝[≠] 0) (𝓝[<] 0) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_regular_parameter_ratio` (proof elided · prova elidida)

```lean
theorem quartic_regular_parameter_ratio :
    Tendsto (fun t : ℝ => regularParameter t / t ^ 2) (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Quartic037.binary_relative_quartic_identity` (proof elided · prova elidida)

```lean
theorem binary_relative_quartic_identity (k t : ℝ) (ht : t ≠ 0) :
    binaryRelativeAt k t / t ^ 4 =
      (diagonalRelativeEntropy (siteW (1 / 3 + k * (-regularParameter t)))
        (siteW (1 / 3)) / (-regularParameter t) ^ 2) *
      (regularParameter t / t ^ 2) ^ 2 := …
```

**theorem** `ChatgptAudit.Quartic037.binary_relative_quartic_limit` (proof elided · prova elidida)

```lean
theorem binary_relative_quartic_limit (k : ℝ) :
    Tendsto (fun t : ℝ => binaryRelativeAt k t / t ^ 4)
      (𝓝[≠] 0) (𝓝 ((9 / 4) * k ^ 2)) := …
```

**theorem** `ChatgptAudit.Quartic037.binary_relative_admissible` (proof elided · prova elidida)

```lean
theorem binary_relative_admissible (k t : ℝ) (hk : 0 ≤ k) (hb : k ≤ 1 / 12) :
    0 < 1 / 3 - k * regularParameter t ∧ 1 / 3 - k * regularParameter t < 1 := …
```

**theorem** `ChatgptAudit.Quartic037.binary_relative_nonnegative` (proof elided · prova elidida)

```lean
theorem binary_relative_nonnegative (k t : ℝ) (hk : 0 ≤ k) (hb : k ≤ 1 / 12) :
    0 ≤ binaryRelativeAt k t := …
```

**theorem** `ChatgptAudit.Quartic037.binary_relative_quartic_bound` (proof elided · prova elidida)

```lean
theorem binary_relative_quartic_bound (k : ℝ) (hk : 0 ≤ k) (hb : k ≤ 1 / 12)
    (t : ℝ) :
    0 ≤ binaryRelativeAt k t / t ^ 4 ∧
      binaryRelativeAt k t / t ^ 4 ≤ (9 / 2) * k ^ 2 := …
```

### `TGLExt.BoostHeatConstruction` · v330 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoostHeatConstruction.lean)

**def** `ChatgptAudit.Boost044.boostEnergyFlux`

> Boost energy flux on the literal central Jacobi pencil.

```lean
def boostEnergyFlux (a c rate : ℝ) (T : TensorField4) (t : ℝ) : ℝ :=
  tensorPair (T (centralNullCurve t)) (boostField rate (centralNullCurve t))
    centralNullDirection * geometricJacobiArea a c t
```

**theorem** `ChatgptAudit.Boost044.boost_energy_contraction` (proof elided · prova elidida)

```lean
theorem boost_energy_contraction (rate t : ℝ) (A : Tensor4) :
    tensorPair A (boostField rate (centralNullCurve t)) centralNullDirection =
      (-rate*t)*tensorQuad A centralNullDirection := …
```

**theorem** `ChatgptAudit.Boost044.boost_energy_flux_formula` (proof elided · prova elidida)

```lean
theorem boost_energy_flux_formula (a c rate : ℝ) (T : TensorField4) (t : ℝ) :
    boostEnergyFlux a c rate T t =
      -rate*t*tensorQuad (T (centralNullCurve t)) centralNullDirection *
        geometricJacobiArea a c t := …
```

**theorem** `ChatgptAudit.Boost044.boost_energy_flux_constructed` (proof elided · prova elidida)

> The current agrees with the existing screen flux for every tensor field.

```lean
theorem boost_energy_flux_constructed (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate : ℝ) (T : TensorField4) (t : ℝ) :
    boostEnergyFlux a c rate T t =
      screenHeatFlux (opticalEquilibriumScreen a c ha hc) T rate t := …
```

**theorem** `ChatgptAudit.Boost044.wave_matter_pair` (proof elided · prova elidida)

```lean
theorem wave_matter_pair (a c mass : ℝ) (x u v : Coordinate4) :
    tensorPair (waveMatter a c mass x) u v =
      mass*(dotProduct waveCovector u)*(dotProduct waveCovector v) := …
```

**theorem** `ChatgptAudit.Boost044.boost_wave_contraction` (proof elided · prova elidida)

> This contraction holds off the central ray for the special null source;
> it does not identify the two vector fields there.

```lean
theorem boost_wave_contraction (a c rate mass : ℝ) (x : Coordinate4) :
    tensorPair (waveMatter a c mass x) (boostField rate x) (opticalNullVelocity a c x) =
      -rate*opticalPhaseCoordinate x*mass := …
```

**theorem** `ChatgptAudit.Boost044.boost_energy_flux_wave` (proof elided · prova elidida)

```lean
theorem boost_energy_flux_wave (a c rate mass t : ℝ) :
    boostEnergyFlux a c rate (waveMatter a c mass) t =
      opticalHeatFlux a c rate mass t := …
```

**def** `ChatgptAudit.Boost044.boostEnergyHeat`

```lean
def boostEnergyHeat (a c rate : ℝ) (T : TensorField4) (t : ℝ) : ℝ :=
  ∫ s in (0:ℝ)..t, boostEnergyFlux a c rate T s
```

**theorem** `ChatgptAudit.Boost044.boost_energy_heat_wave` (proof elided · prova elidida)

```lean
theorem boost_energy_heat_wave (a c rate mass t : ℝ) :
    boostEnergyHeat a c rate (waveMatter a c mass) t = opticalHeat a c rate mass t := …
```

**theorem** `ChatgptAudit.Boost044.boost_energy_heat_constructed` (proof elided · prova elidida)

```lean
theorem boost_energy_heat_constructed (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass : ℝ) :
    boostEnergyHeat a c rate (waveMatter a c mass) =ᶠ[𝓝[<] (0:ℝ)]
      opticalScreenHeat a c ha hc rate mass := …
```

**def** `ChatgptAudit.Boost044.boostSegmentHeat`

> Orientation from the past endpoint to the origin, as in a physical segment integral.

```lean
def boostSegmentHeat (a c rate : ℝ) (T : TensorField4) (t : ℝ) : ℝ :=
  ∫ s in t..(0:ℝ), boostEnergyFlux a c rate T s
```

**theorem** `ChatgptAudit.Boost044.boost_segment_heat_orientation` (proof elided · prova elidida)

```lean
theorem boost_segment_heat_orientation (a c rate : ℝ) (T : TensorField4) (t : ℝ) :
    boostSegmentHeat a c rate T t = -boostEnergyHeat a c rate T t := …
```

**theorem** `ChatgptAudit.Boost044.boost_segment_heat_wave` (proof elided · prova elidida)

```lean
theorem boost_segment_heat_wave (a c rate mass t : ℝ) :
    boostSegmentHeat a c rate (waveMatter a c mass) t = -opticalHeat a c rate mass t := …
```

**theorem** `ChatgptAudit.Boost044.boost_segment_heat_constructed` (proof elided · prova elidida)

```lean
theorem boost_segment_heat_constructed (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass : ℝ) :
    boostSegmentHeat a c rate (waveMatter a c mass) =ᶠ[𝓝[<] (0:ℝ)]
      (fun t => -opticalScreenHeat a c ha hc rate mass t) := …
```

**theorem** `ChatgptAudit.Boost044.boost_energy_flux_nonnegative` (proof elided · prova elidida)

```lean
theorem boost_energy_flux_nonnegative (a c rate mass t : ℝ)
    (hrate : 0 ≤ rate) (hmass : 0 ≤ mass) (ht : t ≤ 0) :
    0≤boostEnergyFlux a c rate (waveMatter a c mass) t := …
```

**theorem** `ChatgptAudit.Boost044.boost_segment_heat_nonnegative` (proof elided · prova elidida)

```lean
theorem boost_segment_heat_nonnegative (a c rate mass t : ℝ)
    (hrate : 0 ≤ rate) (hmass : 0 ≤ mass) (ht : t ≤ 0) :
    0≤boostSegmentHeat a c rate (waveMatter a c mass) t := …
```

**def** `ChatgptAudit.Boost044.boostSegmentArea`

> Both heat and area use the same past-to-origin orientation.

```lean
def boostSegmentArea (a c t : ℝ) : ℝ :=
  geometricJacobiArea a c 0-geometricJacobiArea a c t
```

**def** `ChatgptAudit.Boost044.boostSegmentDefect`

> The normalization rate/(2*pi) is inherited, not derived as a temperature.

```lean
def boostSegmentDefect (a c rate mass eta t : ℝ) : ℝ :=
  boostSegmentHeat a c rate (waveMatter a c mass) t -
    (rate/(2*Real.pi)*eta)*boostSegmentArea a c t
```

**theorem** `ChatgptAudit.Boost044.boost_segment_defect_orientation` (proof elided · prova elidida)

```lean
theorem boost_segment_defect_orientation (a c rate mass eta t : ℝ) :
    boostSegmentDefect a c rate mass eta t = -opticalClausiusDefect a c rate mass eta t := …
```

**theorem** `ChatgptAudit.Boost044.boost_segment_defect_constructed` (proof elided · prova elidida)

```lean
theorem boost_segment_defect_constructed (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) :
    boostSegmentDefect a c rate mass eta =ᶠ[𝓝[<] (0:ℝ)]
      (fun t => -opticalScreenClausiusDefect a c ha hc rate mass eta t) := …
```

**theorem** `ChatgptAudit.Boost044.boost_segment_quadratic_limit` (proof elided · prova elidida)

```lean
theorem boost_segment_quadratic_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) :
    Tendsto (fun t => boostSegmentDefect a c rate mass eta t/t^2) (𝓝[<] 0)
      (𝓝 (-(rate*(eta*(a+c)-2*Real.pi*mass)/(4*Real.pi)))) := …
```

**theorem** `ChatgptAudit.Boost044.boost_segment_quadratic_balance_iff` (proof elided · prova elidida)

```lean
theorem boost_segment_quadratic_balance_iff (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) (hrate : rate≠0) :
    Tendsto (fun t => boostSegmentDefect a c rate mass eta t/t^2) (𝓝[<] 0) (𝓝 0) ↔
      eta*(a+c)=2*Real.pi*mass := …
```

### `TGLExt.BoostMetricJets` · v330 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoostMetricJets.lean)

**theorem** `ChatgptAudit.Boost044.scalar_fixed_tensor_jet` (proof elided · prova elidida)

```lean
theorem scalar_fixed_tensor_jet (f : Coordinate4 → ℝ) (K : Tensor4)
    (x : Coordinate4) (hf : DifferentiableAt ℝ f x) (d : Fin 4) :
    tensorFieldJet (fun y => f y • K) x d=coordinatePartial f x d • K := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_first` (proof elided · prova elidida)

> The complete first spatial jet of the coordinate Lie derivative.

```lean
theorem boost_metric_lie_first (a c rate : ℝ) (x : Coordinate4) (d : Fin 4) :
    tensorFieldJet
      (coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField rate)) x d =
      (-4*rate*waveTransverse a c x d) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_second` (proof elided · prova elidida)

> The complete second spatial jet; this is an ordinary derivative of the first jet.

```lean
theorem boost_metric_lie_second (a c rate : ℝ) (x : Coordinate4) (d e : Fin 4) :
    tensorFieldJet
      (fun y => tensorFieldJet
        (coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField rate)) y d) x e =
      (-4*rate*(if e=d then (if d=1 then a else if d=2 then c else 0) else 0)) •
        Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_second_one` (proof elided · prova elidida)

```lean
theorem boost_metric_lie_second_one (a c rate : ℝ) (x : Coordinate4) :
    tensorFieldJet
      (fun y => tensorFieldJet
        (coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField rate)) y 1) x 1 =
      (-4*rate*a) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_second_two` (proof elided · prova elidida)

```lean
theorem boost_metric_lie_second_two (a c rate : ℝ) (x : Coordinate4) :
    tensorFieldJet
      (fun y => tensorFieldJet
        (coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField rate)) y 2) x 2 =
      (-4*rate*c) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_central` (proof elided · prova elidida)

```lean
theorem boost_metric_lie_central (a c rate t : ℝ) :
    coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField rate)
      (centralNullCurve t)=0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_first_central` (proof elided · prova elidida)

```lean
theorem boost_metric_lie_first_central (a c rate t : ℝ) (d : Fin 4) :
    tensorFieldJet
      (coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField rate))
      (centralNullCurve t) d=0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_pullback_central` (proof elided · prova elidida)

```lean
theorem boost_metric_pullback_central (a c rate s t : ℝ) :
    boostMetricPullback a c rate s (centralNullCurve t)=
      frameMetricField (waveSolder a c) (centralNullCurve t) := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_zero_rate` (proof elided · prova elidida)

```lean
theorem boost_metric_lie_zero_rate (a c : ℝ) (x : Coordinate4) :
    coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField 0) x=0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_flat` (proof elided · prova elidida)

```lean
theorem boost_metric_lie_flat (rate : ℝ) (x : Coordinate4) :
    coordinateMetricLie (frameMetricField (waveSolder 0 0)) (boostField rate) x=0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_pullback_zero_rate` (proof elided · prova elidida)

```lean
theorem boost_metric_pullback_zero_rate (a c s : ℝ) (x : Coordinate4) :
    boostMetricPullback a c 0 s x=frameMetricField (waveSolder a c) x := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_pullback_flat` (proof elided · prova elidida)

```lean
theorem boost_metric_pullback_flat (rate s : ℝ) (x : Coordinate4) :
    boostMetricPullback 0 0 rate s x=frameMetricField (waveSolder 0 0) x := …
```

**theorem** `ChatgptAudit.Boost044.boost_not_killing_near_origin` (proof elided · prova elidida)

> This specified boost field is not exactly Killing on any open neighborhood of zero.
> The conclusion neither excludes other Killing fields nor asserts an obstruction to
> an approximate local boost, a KMS state, or any thermodynamic identification.

```lean
theorem boost_not_killing_near_origin (a c rate : ℝ)
    (hRate : rate≠0) (hac : a≠0 ∨ c≠0)
    (U : Set Coordinate4) (hU : IsOpen U) (h0 : (0:Coordinate4)∈U) :
    ¬ (∀ x∈U, coordinateMetricLie
      (frameMetricField (waveSolder a c)) (boostField rate) x=0) := …
```

### `TGLExt.BoostMetricPullback` · v330 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoostMetricPullback.lean)

**def** `ChatgptAudit.Boost044.boostMetricPullback`

> Pullback by the actual linear boost flow and its certified spatial Jacobian.

```lean
def boostMetricPullback (a c rate s : ℝ) (x : Coordinate4) : Tensor4 :=
  (boostMatrix rate s)ᵀ *
    frameMetricField (waveSolder a c) (boostFlow rate s x) * boostMatrix rate s
```

**def** `ChatgptAudit.Boost044.coordinateMetricLie`

> The coordinate Lie derivative uses the actual scalar and vector partial derivatives.

```lean
def coordinateMetricLie (g : TensorField4) (V : VectorField4) : TensorField4 :=
  fun x i j =>
    scalarAlong V (fun y => g y i j) x +
    (∑ k, g x k j * vectorPartial V x i k) +
    ∑ k, g x i k * vectorPartial V x j k
```

**theorem** `ChatgptAudit.Boost044.boost_wave_profile` (proof elided · prova elidida)

```lean
theorem boost_wave_profile (a c rate s : ℝ) (x : Coordinate4) :
    waveProfile a c (boostFlow rate s x)=waveProfile a c x := …
```

**theorem** `ChatgptAudit.Boost044.boost_wave_covector_pullback` (proof elided · prova elidida)

```lean
theorem boost_wave_covector_pullback (rate s : ℝ) :
    (boostMatrix rate s)ᵀ * Matrix.vecMulVec waveCovector waveCovector *
      boostMatrix rate s =
      Real.exp (-2*rate*s) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_pullback_formula` (proof elided · prova elidida)

> Exact pullback identity for arbitrary real profile coefficients.

```lean
theorem boost_metric_pullback_formula (a c rate s : ℝ) (x : Coordinate4) :
    boostMetricPullback a c rate s x =
      frameMetricField (waveSolder a c) x +
        ((Real.exp (-2*rate*s)-1)*waveProfile a c x) •
          Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_scalar_along` (proof elided · prova elidida)

```lean
theorem boost_metric_scalar_along (a c rate : ℝ) (x : Coordinate4) (i j : Fin 4) :
    scalarAlong (boostField rate)
      (fun y => frameMetricField (waveSolder a c) y i j) x=0 := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_lie_formula` (proof elided · prova elidida)

> The Lie defect is computed from derivatives, independently of its pullback description.

```lean
theorem boost_metric_lie_formula (a c rate : ℝ) (x : Coordinate4) :
    coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField rate) x =
      (-2*rate*waveProfile a c x) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Boost044.boost_metric_pullback_derivative_zero` (proof elided · prova elidida)

> Differentiating the actual pullback at zero gives the coordinate Lie derivative.

```lean
theorem boost_metric_pullback_derivative_zero (a c rate : ℝ) (x : Coordinate4) :
    HasMatrixDerivAt (fun s => boostMetricPullback a c rate s x)
      (coordinateMetricLie (frameMetricField (waveSolder a c)) (boostField rate) x) 0 := …
```

### `TGLExt.BoundedPositiveCongruence` · v330 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoundedPositiveCongruence.lean)

**def** `ChatgptAudit.Relative031.boundedCongruenceDomain`

```lean
def boundedCongruenceDomain (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) : Submodule ℂ E :=
  T.domain.comap e.toLinearMap
```

**def** `ChatgptAudit.Relative031.boundedCongruenceInput`

```lean
def boundedCongruenceInput (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) :
    boundedCongruenceDomain e T →ₗ[ℂ] T.domain where
  toFun x := ⟨e (x : E),x.property⟩
  map_add' x y := Subtype.ext (e.map_add (x : E) (y : E))
  map_smul' c x := Subtype.ext (e.map_smul c (x : E))
```

**def** `ChatgptAudit.Relative031.boundedCongruence`

```lean
def boundedCongruence (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) : E →ₗ.[ℂ] E where
  domain := boundedCongruenceDomain e T
  toFun := e.toLinearMap.comp (T.toFun.comp (boundedCongruenceInput e T))
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_domain_iff` (proof elided · prova elidida)

```lean
theorem bounded_congruence_domain_iff (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) (x : E) :
    x∈(boundedCongruence e T).domain ↔ e x∈T.domain := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_apply` (proof elided · prova elidida)

```lean
theorem bounded_congruence_apply (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E)
    (x : (boundedCongruence e T).domain) :
    boundedCongruence e T x=e (T (boundedCongruenceInput e T x)) := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_input_coe` (proof elided · prova elidida)

```lean
theorem bounded_congruence_input_coe (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E)
    (x : (boundedCongruence e T).domain) :
    (boundedCongruenceInput e T x : E)=e (x : E) := …
```

**def** `ChatgptAudit.Relative031.boundedCongruenceLift`

```lean
def boundedCongruenceLift (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) (x : T.domain) :
    (boundedCongruence e T).domain :=
  ⟨e.symm (x : E),by
    change e (e.symm (x : E))∈T.domain
    rw [e.apply_symm_apply]
    exact x.property⟩
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_lift_coe` (proof elided · prova elidida)

```lean
theorem bounded_congruence_lift_coe (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) (x : T.domain) :
    (boundedCongruenceLift e T x : E)=e.symm (x : E) := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_input_lift` (proof elided · prova elidida)

```lean
theorem bounded_congruence_input_lift (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) (x : T.domain) :
    boundedCongruenceInput e T (boundedCongruenceLift e T x)=x := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_lift_apply` (proof elided · prova elidida)

```lean
theorem bounded_congruence_lift_apply (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) (x : T.domain) :
    boundedCongruence e T (boundedCongruenceLift e T x)=e (T x) := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_graph_iff` (proof elided · prova elidida)

```lean
theorem bounded_congruence_graph_iff (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E) (x y : E) :
    (x,y)∈(boundedCongruence e T).graph ↔ (e x,e.symm y)∈T.graph := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_domain_dense` (proof elided · prova elidida)

```lean
theorem bounded_congruence_domain_dense (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E)
    (hD : Dense (T.domain : Set E)) : Dense ((boundedCongruence e T).domain : Set E) := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_closed` (proof elided · prova elidida)

```lean
theorem bounded_congruence_closed (e : E ≃L[ℂ] E) (T : E →ₗ.[ℂ] E)
    (hT : T.IsClosed) : (boundedCongruence e T).IsClosed := …
```

**theorem** `ChatgptAudit.Relative031.bounded_equiv_inner` (proof elided · prova elidida)

```lean
theorem bounded_equiv_inner (e : E ≃L[ℂ] E)
    (he : IsSelfAdjoint e.toContinuousLinearMap) (x y : E) :
    inner ℂ (e x) y=inner ℂ x (e y) := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_formal_adjoint` (proof elided · prova elidida)

```lean
theorem bounded_congruence_formal_adjoint (e : E ≃L[ℂ] E)
    (he : IsSelfAdjoint e.toContinuousLinearMap) (T R : E →ₗ.[ℂ] E)
    (hTR : T.IsFormalAdjoint R) :
    (boundedCongruence e T).IsFormalAdjoint (boundedCongruence e R) := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_selfadjoint` (proof elided · prova elidida)

```lean
theorem bounded_congruence_selfadjoint (e : E ≃L[ℂ] E)
    (he : IsSelfAdjoint e.toContinuousLinearMap)
    (hi : IsSelfAdjoint e.symm.toContinuousLinearMap)
    (T : E →ₗ.[ℂ] E) (hD : Dense (T.domain : Set E)) (hT : IsSelfAdjoint T) :
    IsSelfAdjoint (boundedCongruence e T) := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_quadratic` (proof elided · prova elidida)

```lean
theorem bounded_congruence_quadratic (e : E ≃L[ℂ] E)
    (he : IsSelfAdjoint e.toContinuousLinearMap) (T : E →ₗ.[ℂ] E)
    (x : (boundedCongruence e T).domain) :
    inner ℂ (x : E) (boundedCongruence e T x)=
      inner ℂ (boundedCongruenceInput e T x : E) (T (boundedCongruenceInput e T x)) := …
```

**theorem** `ChatgptAudit.Relative031.bounded_congruence_positive` (proof elided · prova elidida)

```lean
theorem bounded_congruence_positive (e : E ≃L[ℂ] E)
    (he : IsSelfAdjoint e.toContinuousLinearMap) (T : E →ₗ.[ℂ] E)
    (hT : ∀ z : T.domain, 0≤(inner ℂ (z : E) (T z)).re)
    (x : (boundedCongruence e T).domain) :
    0≤(inner ℂ (x : E) (boundedCongruence e T x)).re := …
```

### `TGLExt.CentralizerDensity` · v330 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CentralizerDensity.lean)

**instance** `ChatgptAudit.Density033.inst_CentralizerDensity_1`

```lean
local instance inst_CentralizerDensity_1 (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `ChatgptAudit.Density033.inst_CentralizerDensity_2`

```lean
local instance inst_CentralizerDensity_2 (P : SiteProfile) : IsScalarTower ℚ ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**theorem** `ChatgptAudit.Density033.omega_state_add` (proof elided · prova elidida)

```lean
theorem omega_state_add (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaState P (A+B)=omegaState P A+omegaState P B := …
```

**theorem** `ChatgptAudit.Density033.omega_state_smul` (proof elided · prova elidida)

```lean
theorem omega_state_smul (P : SiteProfile) (c : ℂ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaState P (c • A)=c*omegaState P A := …
```

**theorem** `ChatgptAudit.Density033.omega_centralizer_zero` (proof elided · prova elidida)

```lean
theorem omega_centralizer_zero (P : SiteProfile) :
    (0 : TowerHilbert P →L[ℂ] TowerHilbert P)∈omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Density033.omega_centralizer_one` (proof elided · prova elidida)

```lean
theorem omega_centralizer_one (P : SiteProfile) :
    (1 : TowerHilbert P →L[ℂ] TowerHilbert P)∈omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Density033.omega_centralizer_add` (proof elided · prova elidida)

```lean
theorem omega_centralizer_add (P : SiteProfile)
    {A C : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hA : A∈omegaCentralizer P) (hC : C∈omegaCentralizer P) :
    A+C∈omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Density033.omega_centralizer_smul` (proof elided · prova elidida)

```lean
theorem omega_centralizer_smul (P : SiteProfile) (c : ℂ)
    {A : TowerHilbert P →L[ℂ] TowerHilbert P} (hA : A∈omegaCentralizer P) :
    c • A∈omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Density033.omega_centralizer_mul` (proof elided · prova elidida)

```lean
theorem omega_centralizer_mul (P : SiteProfile)
    {A C : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hA : A∈omegaCentralizer P) (hC : C∈omegaCentralizer P) :
    A*C∈omegaCentralizer P := …
```

**def** `ChatgptAudit.Density033.omegaCentralizerAlgebra`

```lean
def omegaCentralizerAlgebra (P : SiteProfile) :
    Subalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) where
  carrier := omegaCentralizer P
  zero_mem' := omega_centralizer_zero P
  one_mem' := omega_centralizer_one P
  add_mem' := by
    intro A C hA hC
    exact omega_centralizer_add P hA hC
  mul_mem' := by
    intro A C hA hC
    exact omega_centralizer_mul P hA hC
  algebraMap_mem' := by
    intro c
    rw [Algebra.algebraMap_eq_smul_one]
    exact omega_centralizer_smul P c (omega_centralizer_one P)
```

**theorem** `ChatgptAudit.Density033.omega_centralizer_algebra_membership` (proof elided · prova elidida)

```lean
theorem omega_centralizer_algebra_membership (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    A∈omegaCentralizerAlgebra P ↔
      A∈theFactorObject P ∧ ∀ B∈theFactorObject P, omegaState P (A*B)=omegaState P (B*A) := …
```

**theorem** `ChatgptAudit.Density033.omega_centralizer_algebra_closed` (proof elided · prova elidida)

```lean
theorem omega_centralizer_algebra_closed (P : SiteProfile) :
    IsClosed (omegaCentralizerAlgebra P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.Density033.omega_centralizer_exp_mem` (proof elided · prova elidida)

```lean
theorem omega_centralizer_exp_mem (P : SiteProfile)
    {A : TowerHilbert P →L[ℂ] TowerHilbert P} (hA : A∈omegaCentralizer P) :
    NormedSpace.exp A∈omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Density033.likelihood_term_mem_centralizer` (proof elided · prova elidida)

```lean
theorem likelihood_term_mem_centralizer (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    likelihoodTerm b t n∈omegaCentralizer thirdThermalReference := …
```

**theorem** `ChatgptAudit.Density033.likelihood_prefix_mem_centralizer` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_mem_centralizer (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    likelihoodPrefix b t N∈omegaCentralizer thirdThermalReference := …
```

**theorem** `ChatgptAudit.Density033.likelihood_generator_mem_centralizer` (proof elided · prova elidida)

```lean
theorem likelihood_generator_mem_centralizer (b : SummableAmplitude) (t : ℝ) :
    likelihoodGenerator b t∈omegaCentralizer thirdThermalReference := …
```

**theorem** `ChatgptAudit.Density033.likelihood_filter_mem_centralizer` (proof elided · prova elidida)

```lean
theorem likelihood_filter_mem_centralizer (b : SummableAmplitude) (t : ℝ) :
    likelihoodFilter b t∈omegaCentralizer thirdThermalReference := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_mem_centralizer` (proof elided · prova elidida)

```lean
theorem likelihood_density_mem_centralizer (b : SummableAmplitude) (t : ℝ) :
    NormedSpace.exp (likelihoodGenerator b t)∈omegaCentralizer thirdThermalReference := …
```

**theorem** `ChatgptAudit.Density033.likelihood_cocycle_mem_centralizer` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_mem_centralizer (b : SummableAmplitude) (t s : ℝ) :
    likelihoodCocycle b t s∈omegaCentralizer thirdThermalReference := …
```

### `TGLExt.CentralizerPhaseOrbit` · v330 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CentralizerPhaseOrbit.lean)

**instance** `ChatgptAudit.Angular034.inst_CentralizerPhaseOrbit_1`

```lean
local instance inst_CentralizerPhaseOrbit_1 (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**def** `ChatgptAudit.Angular034.boundedPhase`

```lean
def boundedPhase (P : SiteProfile) (A : TowerHilbert P →L[ℂ] TowerHilbert P) (s : ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  NormedSpace.exp (((s : ℂ)*Complex.I) • A)
```

**theorem** `ChatgptAudit.Angular034.bounded_phase_zero` (proof elided · prova elidida)

```lean
theorem bounded_phase_zero (P : SiteProfile) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    boundedPhase P A 0=1 := …
```

**theorem** `ChatgptAudit.Angular034.bounded_phase_unitary` (proof elided · prova elidida)

```lean
theorem bounded_phase_unitary (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : IsSelfAdjoint A) (s : ℝ) :
    boundedPhase P A s∈unitary _ := …
```

**theorem** `ChatgptAudit.Angular034.bounded_phase_centralizer` (proof elided · prova elidida)

```lean
theorem bounded_phase_centralizer (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈omegaCentralizer P) (s : ℝ) :
    boundedPhase P A s∈omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Angular034.centralizer_unitary_preserves_state` (proof elided · prova elidida)

```lean
theorem centralizer_unitary_preserves_state (P : SiteProfile)
    (U : TowerHilbert P →L[ℂ] TowerHilbert P) (hU : U∈omegaCentralizer P)
    (hu : U∈unitary _) (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A∈theFactorObject P) :
    omegaState P (star U*A*U)=omegaState P A := …
```

**theorem** `ChatgptAudit.Angular034.bounded_phase_derivative_zero` (proof elided · prova elidida)

```lean
theorem bounded_phase_derivative_zero (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    HasDerivAt (boundedPhase P A) (Complex.I • A) 0 := …
```

**theorem** `ChatgptAudit.Angular034.bounded_phase_derivative` (proof elided · prova elidida)

```lean
theorem bounded_phase_derivative (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (s : ℝ) :
    HasDerivAt (boundedPhase P A) (boundedPhase P A s*(Complex.I • A)) s := …
```

**theorem** `ChatgptAudit.Angular034.bounded_phase_differentiable` (proof elided · prova elidida)

```lean
theorem bounded_phase_differentiable (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) : Differentiable ℝ (boundedPhase P A) := …
```

**theorem** `ChatgptAudit.Angular034.bounded_phase_vector_derivative_zero` (proof elided · prova elidida)

```lean
theorem bounded_phase_vector_derivative_zero (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (x : TowerHilbert P) :
    HasDerivAt (fun s : ℝ => boundedPhase P A s x) (Complex.I • A x) 0 := …
```

**def** `ChatgptAudit.Angular034.horizontalComponent`

```lean
def horizontalComponent (P : SiteProfile) (v : TowerHilbert P) : TowerHilbert P :=
  v-(inner ℂ (hOmega P) v) • hOmega P
```

**theorem** `ChatgptAudit.Angular034.horizontal_component_orthogonal` (proof elided · prova elidida)

```lean
theorem horizontal_component_orthogonal (P : SiteProfile) (v : TowerHilbert P) :
    inner ℂ (hOmega P) (horizontalComponent P v)=0 := …
```

**theorem** `ChatgptAudit.Angular034.horizontal_phase_derivative` (proof elided · prova elidida)

```lean
theorem horizontal_phase_derivative (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    horizontalComponent P (Complex.I • A (hOmega P))=
      Complex.I • (A (hOmega P)-omegaState P A • hOmega P) := …
```

**def** `ChatgptAudit.Angular034.twoPhaseOrbit`

```lean
def twoPhaseOrbit (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  boundedPhase P (siteZeroProjection P n) s * boundedPhase P (siteZeroProjection P m) t
```

**def** `ChatgptAudit.Angular034.twoPhaseVector`

```lean
def twoPhaseVector (P : SiteProfile) (n m : ℕ) (s t : ℝ) : TowerHilbert P :=
  twoPhaseOrbit P n m s t (hOmega P)
```

**theorem** `ChatgptAudit.Angular034.two_phase_unitary` (proof elided · prova elidida)

```lean
theorem two_phase_unitary (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    twoPhaseOrbit P n m s t∈unitary _ := …
```

**theorem** `ChatgptAudit.Angular034.two_phase_centralizer` (proof elided · prova elidida)

```lean
theorem two_phase_centralizer (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    twoPhaseOrbit P n m s t∈omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Angular034.two_phase_state_invariant` (proof elided · prova elidida)

```lean
theorem two_phase_state_invariant (P : SiteProfile) (n m : ℕ) (s t : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P) :
    omegaState P (star (twoPhaseOrbit P n m s t)*A*twoPhaseOrbit P n m s t)=omegaState P A := …
```

**theorem** `ChatgptAudit.Angular034.two_phase_vector_origin` (proof elided · prova elidida)

```lean
theorem two_phase_vector_origin (P : SiteProfile) (n m : ℕ) :
    twoPhaseVector P n m 0 0=hOmega P := …
```

**theorem** `ChatgptAudit.Angular034.two_phase_vector_norm` (proof elided · prova elidida)

```lean
theorem two_phase_vector_norm (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    ‖twoPhaseVector P n m s t‖=1 := …
```

**theorem** `ChatgptAudit.Angular034.two_phase_distance_preserved` (proof elided · prova elidida)

```lean
theorem two_phase_distance_preserved (P : SiteProfile) (n m : ℕ) (s t : ℝ)
    (x y : TowerHilbert P) :
    ‖twoPhaseOrbit P n m s t x-twoPhaseOrbit P n m s t y‖=‖x-y‖ := …
```

**theorem** `ChatgptAudit.Angular034.two_phase_first_derivative` (proof elided · prova elidida)

```lean
theorem two_phase_first_derivative (P : SiteProfile) (n m : ℕ) :
    HasDerivAt (fun s : ℝ => twoPhaseVector P n m s 0)
      (Complex.I • siteZeroProjection P n (hOmega P)) 0 := …
```

**theorem** `ChatgptAudit.Angular034.two_phase_second_derivative` (proof elided · prova elidida)

```lean
theorem two_phase_second_derivative (P : SiteProfile) (n m : ℕ) :
    HasDerivAt (fun t : ℝ => twoPhaseVector P n m 0 t)
      (Complex.I • siteZeroProjection P m (hOmega P)) 0 := …
```

**theorem** `ChatgptAudit.Angular034.two_phase_vector_differentiable` (proof elided · prova elidida)

```lean
theorem two_phase_vector_differentiable (P : SiteProfile) (n m : ℕ) :
    Differentiable ℝ (fun q : ℝ×ℝ => twoPhaseVector P n m q.1 q.2) := …
```

### `TGLExt.ConservativeNullResponse` · v330 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConservativeNullResponse.lean)

**def** `ChatgptAudit.Completion042.flatForce`

> The covector force that a variable metric trace must cancel.

```lean
def flatForce (w : CovectorField4) (c : ℝ) : CovectorField4 :=
  fun x j => c*(covectorDivergence flatMetric flatConnection w x*w x j)
```

**theorem** `ChatgptAudit.Completion042.coordinate_partial_congr_open` (proof elided · prova elidida)

```lean
theorem coordinate_partial_congr_open (U : Set Coordinate4) (hU : IsOpen U)
    (f g : Coordinate4 → ℝ) (he : Set.EqOn f g U)
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    coordinatePartial f x i=coordinatePartial g x i := …
```

**theorem** `ChatgptAudit.Completion042.coordinate_partial_neg_value` (proof elided · prova elidida)

```lean
theorem coordinate_partial_neg_value (f : Coordinate4 → ℝ) (x : Coordinate4)
    (hf : DifferentiableAt ℝ f x) (i : Fin 4) :
    coordinatePartial (fun y => -f y) x i = -coordinatePartial f x i := …
```

**theorem** `ChatgptAudit.Completion042.negative_gradient_force_closed` (proof elided · prova elidida)

> Smooth exactness implies closure. No converse on arbitrary domains is asserted.

```lean
theorem negative_gradient_force_closed (U : Set Coordinate4) (hU : IsOpen U)
    (force : CovectorField4) (f : Coordinate4 → ℝ)
    (hf : ContDiffOn ℝ ∞ f U)
    (hgrad : ∀ x∈U, ∀ j, coordinatePartial f x j = -force x j) :
    ClosedCovectorOn U force := …
```

**theorem** `ChatgptAudit.Completion042.completed_conserved_iff_gradient` (proof elided · prova elidida)

```lean
theorem completed_conserved_iff_gradient (U : Set Coordinate4) (hU : IsOpen U)
    (w : CovectorField4) (c : ℝ) (f : Coordinate4 → ℝ)
    (hw : SmoothVectorOn U w) (hclosed : ClosedCovectorOn U w)
    (hf : ContDiffOn ℝ ∞ f U) :
    (∀ x∈U, ∀ j, tensorFieldDivergence flatMetric flatConnection
      (traceCompletedStress w c f) x j=0) ↔
    (∀ x∈U, ∀ j, coordinatePartial f x j = -flatForce w c x j) := …
```

**theorem** `ChatgptAudit.Completion042.conserved_null_response_trace_gradient` (proof elided · prova elidida)

```lean
theorem conserved_null_response_trace_gradient
    (U : Set Coordinate4) (hU : IsOpen U) (w : CovectorField4) (c : ℝ) (T : TensorField4)
    (hw : SmoothVectorOn U w) (hclosed : ClosedCovectorOn U w)
    (hT : SmoothMatrixOn U T) (hs : ∀ x∈U, (T x)ᵀ=T x)
    (hn : ∀ x∈U, ∀ d, tensorQuad eta4 d=0 →
      tensorQuad (T x) d=c*(covectorRead (w x) d)^2)
    (hdiv : ∀ x∈U, ∀ j, tensorFieldDivergence flatMetric flatConnection T x j=0) :
    ∀ x∈U, ∀ j, coordinatePartial (traceCompletion w c T) x j = -flatForce w c x j := …
```

**theorem** `ChatgptAudit.Completion042.conserved_null_response_closed_force` (proof elided · prova elidida)

> Every symmetric smooth realization, including every variable trace, obeys this obstruction.

```lean
theorem conserved_null_response_closed_force
    (U : Set Coordinate4) (hU : IsOpen U) (w : CovectorField4) (c : ℝ) (T : TensorField4)
    (hw : SmoothVectorOn U w) (hclosed : ClosedCovectorOn U w)
    (hT : SmoothMatrixOn U T) (hs : ∀ x∈U, (T x)ᵀ=T x)
    (hn : ∀ x∈U, ∀ d, tensorQuad eta4 d=0 →
      tensorQuad (T x) d=c*(covectorRead (w x) d)^2)
    (hdiv : ∀ x∈U, ∀ j, tensorFieldDivergence flatMetric flatConnection T x j=0) :
    ClosedCovectorOn U (flatForce w c) := …
```

**def** `ChatgptAudit.Completion042.HasConservedNullRealization`

> Smooth realization of all null responses, with covariant conservation on the same open set.

```lean
def HasConservedNullRealization (U : Set Coordinate4) (w : CovectorField4) (c : ℝ) : Prop :=
  ∃ T : TensorField4, SmoothMatrixOn U T ∧
    (∀ x∈U, (T x)ᵀ=T x) ∧
    (∀ x∈U, ∀ d, tensorQuad eta4 d=0 → tensorQuad (T x) d=c*(covectorRead (w x) d)^2) ∧
    (∀ x∈U, ∀ j, tensorFieldDivergence flatMetric flatConnection T x j=0)
```

**theorem** `ChatgptAudit.Completion042.conserved_null_realization_iff_potential` (proof elided · prova elidida)

> The exact potential criterion; closure alone is not substituted for global exactness.

```lean
theorem conserved_null_realization_iff_potential
    (U : Set Coordinate4) (hU : IsOpen U) (w : CovectorField4) (c : ℝ)
    (hw : SmoothVectorOn U w) (hclosed : ClosedCovectorOn U w) :
    HasConservedNullRealization U w c ↔
      ∃ f : Coordinate4 → ℝ, ContDiffOn ℝ ∞ f U ∧
        ∀ x∈U, ∀ j, coordinatePartial f x j = -flatForce w c x j := …
```

**theorem** `ChatgptAudit.Completion042.nonclosed_force_excludes_realization` (proof elided · prova elidida)

```lean
theorem nonclosed_force_excludes_realization
    (U : Set Coordinate4) (hU : IsOpen U) (w : CovectorField4) (c : ℝ)
    (hw : SmoothVectorOn U w) (hclosed : ClosedCovectorOn U w)
    (hforce : ¬ ClosedCovectorOn U (flatForce w c)) :
    ¬ HasConservedNullRealization U w c := …
```

