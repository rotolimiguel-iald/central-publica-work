<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 30 of 138 · parte 30 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_029.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_031.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ScreenImportIntegration` · v320 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScreenImportIntegration.lean)

**theorem** `ChatgptAudit.Screen014.previous_and_constructed_frames_coexist` (proof elided · prova elidida)

```lean
theorem previous_and_constructed_frames_coexist :
    ChatgptAudit.flatNullFrame*flatNullInverse=1 ∧
    Screen013.offAxisNullFrame.frame*Screen013.offAxisNullFrame.inverse=1 ∧
    Screen013.offAxisNullFrame.frameᵀ*eta4*Screen013.offAxisNullFrame.frame=nullScreenGram (-1) := …
```

### `TGLExt.ScreenPairTransport` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScreenPairTransport.lean)

**def** `ChatgptAudit.Screen014.vectorColumn`

```lean
def vectorColumn (v : Coordinate4) : Matrix (Fin 4) (Fin 1) ℝ := fun a _ => v a
```

**theorem** `ChatgptAudit.Screen014.vector_column_pair` (proof elided · prova elidida)

```lean
theorem vector_column_pair (g : Tensor4) (u v : Coordinate4) :
    ((vectorColumn u)ᵀ*g*vectorColumn v) 0 0=tensorPair g u v := …
```

**theorem** `ChatgptAudit.Screen014.pair_curve_derivative` (proof elided · prova elidida)

```lean
theorem pair_curve_derivative (g : ℝ → Tensor4) (u v : ℝ → Coordinate4)
    (dg : Tensor4) (du dv : Coordinate4) (t : ℝ)
    (hg : HasMatrixDerivAt g dg t) (hu : HasDerivAt u du t) (hv : HasDerivAt v dv t) :
    HasDerivAt (fun s => tensorPair (g s) (u s) (v s))
      (tensorPair (g t) du (v t)+tensorPair dg (u t) (v t)+tensorPair (g t) (u t) dv) t := …
```

**theorem** `ChatgptAudit.Screen014.generator_pair_cancellation` (proof elided · prova elidida)

```lean
theorem generator_pair_cancellation (g L B : Tensor4) (u v : Coordinate4) :
    tensorPair g ((B-L).mulVec u) v+tensorPair (Lᵀ*g+g*L) u v+
      tensorPair g u ((B-L).mulVec v)=tensorPair g (B.mulVec u) v+tensorPair g u (B.mulVec v) := …
```

**theorem** `ChatgptAudit.Screen014.frame_column_transport` (proof elided · prova elidida)

```lean
theorem frame_column_transport (A F : Tensor4) (curve : ℝ → Tensor4) (t : ℝ)
    (hF : HasMatrixDerivAt curve (A*F) t) (j : Fin 4) :
    HasDerivAt (fun s a => curve s a j) (A.mulVec (fun a => F a j)) t := …
```

**theorem** `ChatgptAudit.Screen014.transported_null_pair_derivative` (proof elided · prova elidida)

```lean
theorem transported_null_pair_derivative (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (hgs : ∀ x∈U, (g x)ᵀ=g x)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hn : ∀ x∈U, tensorQuad (g x) (V x)=0)
    (hgeo : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (curve : ℝ → Coordinate4) (Z : ℝ → Coordinate4) (t : ℝ)
    (ht : curve t∈U) (hc : HasDerivAt curve (V (curve t)) t)
    (hZ : HasDerivAt Z ((transportGenerator Gamma V (curve t)).mulVec (Z t)) t) :
    HasDerivAt (fun s => tensorPair (g (curve s)) (V (curve s)) (Z s)) 0 t := …
```

**theorem** `ChatgptAudit.Screen014.frame_flow_pair_preserved` (proof elided · prova elidida)

```lean
theorem frame_flow_pair_preserved (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (hgs : ∀ y∈U, (g y)ᵀ=g y)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hn : ∀ y∈U, tensorQuad (g y) (V y)=0)
    (hgeo : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (x : Coordinate4) (F : Tensor4)
    (P : LocalFrameFlow U V (transportGenerator Gamma V) x F)
    (j : Fin 4) (t : ℝ) (ht : t∈Ioo (-P.radius) P.radius) :
    tensorPair (g (P.curve t)) (V (P.curve t)) (fun a => P.frame t a j)=
      tensorPair (g x) (V x) (fun a => F a j) := …
```

### `TGLExt.ScreenTransportODE` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScreenTransportODE.lean)

**abbrev** `ChatgptAudit.Screen014.FrameFlowState`

```lean
abbrev FrameFlowState := Coordinate4 × Tensor4
```

**def** `ChatgptAudit.Screen014.transportGenerator`

```lean
def transportGenerator (Gamma : ConnectionField4) (V : VectorField4) (x : Coordinate4) : Tensor4 :=
  covariantVectorGradient Gamma V x-connectionAlong Gamma x (V x)
```

**def** `ChatgptAudit.Screen014.coupledFrameField`

```lean
def coupledFrameField (V : VectorField4) (A : TensorField4) (p : FrameFlowState) : FrameFlowState :=
  (V p.1,A p.1*p.2)
```

**theorem** `ChatgptAudit.Screen014.transport_generator_smooth` (proof elided · prova elidida)

```lean
theorem transport_generator_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (V : VectorField4)
    (hG : SmoothConnectionOn U Gamma) (hV : SmoothVectorOn U V) :
    SmoothMatrixOn U (transportGenerator Gamma V) := …
```

**theorem** `ChatgptAudit.Screen014.coupled_frame_field_c1` (proof elided · prova elidida)

```lean
theorem coupled_frame_field_c1 (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (A : TensorField4) (hV : SmoothVectorOn U V)
    (hA : SmoothMatrixOn U A) (x : Coordinate4) (hx : x∈U) (F : Tensor4) :
    ContDiffAt ℝ 1 (coupledFrameField V A) (x,F) := …
```

**theorem** `ChatgptAudit.Screen014.eventually_symmetric_interval` (proof elided · prova elidida)

```lean
theorem eventually_symmetric_interval (P : ℝ → Prop) (hP : ∀ᶠ t in 𝓝 (0:ℝ), P t) :
    ∃ radius > (0:ℝ), ∀ t∈Ioo (-radius) radius, P t := …
```

**theorem** `ChatgptAudit.Screen014.matrix_derivative_components` (proof elided · prova elidida)

```lean
theorem matrix_derivative_components (F : ℝ → Tensor4) (dF : Tensor4) (t : ℝ)
    (hF : HasDerivAt F dF t) : HasMatrixDerivAt F dF t := …
```

**structure** `ChatgptAudit.Screen014.LocalFrameFlow`

```lean
structure LocalFrameFlow (U : Set Coordinate4) (V : VectorField4) (A : TensorField4)
    (x : Coordinate4) (F : Tensor4) where
  radius : ℝ
  radius_positive : 0 < radius
  curve : ℝ → Coordinate4
  frame : ℝ → Tensor4
  curve_zero : curve 0=x
  frame_zero : frame 0=F
  curve_mem : ∀ t∈Ioo (-radius) radius, curve t∈U
  tangent : ∀ t∈Ioo (-radius) radius, HasDerivAt curve (V (curve t)) t
  transport : ∀ t∈Ioo (-radius) radius, HasMatrixDerivAt frame (A (curve t)*frame t) t
```

**def** `ChatgptAudit.Screen014.localFrameFlow`

```lean
def localFrameFlow (U : Set Coordinate4) (hU : IsOpen U)
    (V : VectorField4) (A : TensorField4) (hV : SmoothVectorOn U V)
    (hA : SmoothMatrixOn U A) (x : Coordinate4) (hx : x∈U) (F : Tensor4) :
    LocalFrameFlow U V A x F := …
```

**theorem** `ChatgptAudit.Screen014.local_frame_flow_continuous_zero` (proof elided · prova elidida)

```lean
theorem local_frame_flow_continuous_zero (U : Set Coordinate4) (V : VectorField4)
    (A : TensorField4) (x : Coordinate4) (F : Tensor4) (P : LocalFrameFlow U V A x F) :
    ContinuousAt P.curve 0 ∧ (∀ a b, ContinuousAt (fun t => P.frame t a b) 0) := …
```

**theorem** `ChatgptAudit.Screen014.ordinary_velocity_generator` (proof elided · prova elidida)

```lean
theorem ordinary_velocity_generator (Gamma : ConnectionField4) (V : VectorField4)
    (x : Coordinate4) (a : Fin 4) :
    fderiv ℝ (fun y => V y a) x (V x)=(transportGenerator Gamma V x).mulVec (V x) a := …
```

**theorem** `ChatgptAudit.Screen014.velocity_along_flow_derivative` (proof elided · prova elidida)

```lean
theorem velocity_along_flow_derivative (Gamma : ConnectionField4) (V : VectorField4)
    (curve : ℝ → Coordinate4) (t : ℝ)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) (curve t))
    (hc : HasDerivAt curve (V (curve t)) t) :
    HasDerivAt (fun s => V (curve s))
      ((transportGenerator Gamma V (curve t)).mulVec (V (curve t))) t := …
```

### `TGLExt.ShootingJetTransfer` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ShootingJetTransfer.lean)

**theorem** `ChatgptAudit.Flow019.shooting_velocity_derivative_zero` (proof elided · prova elidida)

```lean
theorem shooting_velocity_derivative_zero (hU : IsOpen U) (hG : SmoothConnectionOn U Gamma)
    (hWp : W p=v) (J : Coordinate4 →L[ℝ] Coordinate4) (hJ : HasFDerivAt W J p)
    (hJv : J v=sprayAcceleration Gamma p v) :
    HasFDerivAt (shootingVelocity F ell W) J 0 := …
```

**theorem** `ChatgptAudit.Flow019.shooting_inverse_base_zero` (proof elided · prova elidida)

```lean
theorem shooting_inverse_base_zero (hWp : W p=v) : C.chart.symm p=0 := …
```

**theorem** `ChatgptAudit.Flow019.shooting_inverse_derivative_base` (proof elided · prova elidida)

```lean
theorem shooting_inverse_derivative_base (hWp : W p=v)
    (hX : HasFDerivAt (shootingPosition F ell W) (ContinuousLinearMap.id ℝ Coordinate4) 0) :
    HasFDerivAt C.chart.symm (ContinuousLinearMap.id ℝ Coordinate4) p := …
```

**theorem** `ChatgptAudit.Flow019.congruence_derivative_base` (proof elided · prova elidida)

```lean
theorem congruence_derivative_base (hWp : W p=v)
    (hX : HasFDerivAt (shootingPosition F ell W) (ContinuousLinearMap.id ℝ Coordinate4) 0)
    (J : Coordinate4 →L[ℝ] Coordinate4) (hY : HasFDerivAt (shootingVelocity F ell W) J 0) :
    HasFDerivAt (shootingCongruence F ell W C) J p := …
```

**theorem** `ChatgptAudit.Flow019.congruence_prescribed_gradient_zero` (proof elided · prova elidida)

```lean
theorem congruence_prescribed_gradient_zero (hU : IsOpen U)
    (hG : SmoothConnectionOn U Gamma) (hW : ContDiffOn ℝ ∞ W U) (hp : p∈U)
    (hWp : W p=v) (hJ : HasFDerivAt W (connectionInitialJet Gamma p v) p) :
    covariantVectorGradient Gamma (shootingCongruence F ell W C) p=0 := …
```

### `TGLExt.ShootingLocalInverse` · v320 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ShootingLocalInverse.lean)

**structure** `ChatgptAudit.Flow018.SmoothLocalChart`

```lean
structure SmoothLocalChart (X : E → E) (D : Set E) (a : E) where
  chart : OpenPartialHomeomorph E E
  map_eq : (chart : E → E)=X
  source_subset : chart.source ⊆ D
  base_mem : a∈chart.source
  inverse_smooth : ContDiffOn ℝ ∞ chart.symm chart.target
```

**def** `ChatgptAudit.Flow018.smoothLocalChart`

```lean
def smoothLocalChart (X : E → E) (D : Set E) (hD : IsOpen D)
    (hf : ContDiffOn ℝ ∞ X D) (a : E) (ha : a∈D)
    (hd : HasFDerivAt X (ContinuousLinearMap.id ℝ E) a) : SmoothLocalChart X D a := …
```

### `TGLExt.SiteModularInvariance` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SiteModularInvariance.lean)

**theorem** `ChatgptAudit.modularConjugation_inverse_time` (proof elided · prova elidida)

```lean
theorem modularConjugation_inverse_time (t : ℝ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    modularConjugation P (-t) (modularConjugation P t x) = x := …
```

**theorem** `ChatgptAudit.chain_flow_into` (proof elided · prova elidida)

```lean
theorem chain_flow_into (t : ℝ) (I : Set ℕ)
    {x : TowerHilbert P →L[ℂ] TowerHilbert P} (hx : x ∈ chainLocalAlgebra P I) :
    modularConjugation P t x ∈ chainLocalAlgebra P I := …
```

**theorem** `ChatgptAudit.chain_flow_iff` (proof elided · prova elidida)

```lean
theorem chain_flow_iff (t : ℝ) (I : Set ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    x ∈ chainLocalAlgebra P I ↔ modularConjugation P t x ∈ chainLocalAlgebra P I := …
```

**theorem** `ChatgptAudit.chain_flow_image` (proof elided · prova elidida)

```lean
theorem chain_flow_image (t : ℝ) (I : Set ℕ) :
    modularConjugation P t '' (chainLocalAlgebra P I : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) =
    (chainLocalAlgebra P I : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.tail_flow_iff` (proof elided · prova elidida)

```lean
theorem tail_flow_iff (t : ℝ) (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    x ∈ chainTailClosure P N ↔ modularConjugation P t x ∈ chainTailClosure P N := …
```

**theorem** `ChatgptAudit.tail_flow_image` (proof elided · prova elidida)

```lean
theorem tail_flow_image (t : ℝ) (N : ℕ) :
    modularConjugation P t '' (chainTailClosure P N : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) =
    (chainTailClosure P N : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.invariant_is_not_strict` (proof elided · prova elidida)

```lean
theorem invariant_is_not_strict {X : Type*} (f : X → X) (s : Set X)
    (h : f '' s = s) : ¬ f '' s ⊂ s := …
```

**theorem** `ChatgptAudit.tail_never_strict` (proof elided · prova elidida)

```lean
theorem tail_never_strict (t : ℝ) (N : ℕ) :
    ¬ modularConjugation P t '' (chainTailClosure P N : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) ⊂
      (chainTailClosure P N : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

### `TGLExt.SmoothFlowControls` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SmoothFlowControls.lean)

**theorem** `ChatgptAudit.Flow017.zero_field_smooth_flow_control` (proof elided · prova elidida)

```lean
theorem zero_field_smooth_flow_control {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] (p : E) :
    ∃ F : LipschitzLocalFlow (fun _ : E => 0) univ p,
      ContDiffOn ℝ ∞ F.flow (Metric.ball p F.radius ×ˢ Ioo (-F.radius) F.radius) ∧
      ∀ q∈Metric.ball p F.radius, ∀ t∈Ioo (-F.radius) F.radius, F.flow (q,t)=q := …
```

**theorem** `ChatgptAudit.Flow017.flat_geodesic_smooth_control` (proof elided · prova elidida)

```lean
theorem flat_geodesic_smooth_control (p : Phase4)
    (F : LocalPhaseFlow (geodesicSpray (fun _ => 0)) (regularPhaseDomain univ) p) :
    ContDiffOn ℝ ∞ F.flow (Metric.ball p F.radius ×ˢ Ioo (-F.radius) F.radius) := …
```

**theorem** `ChatgptAudit.Flow017.curved_smooth_null_flow_control` (proof elided · prova elidida)

```lean
theorem curved_smooth_null_flow_control :
    ∃ V : LocalPhaseFlow (geodesicSpray controlConformalConnection) (regularPhaseDomain univ)
      (0,horizonControlDirection),
      ContDiffOn ℝ ∞ V.flow
        (Metric.ball (0,horizonControlDirection) V.radius ×ˢ Ioo (-V.radius) V.radius) ∧
      (∀ t∈Ioo (-V.radius) V.radius,
        tensorQuad (controlConformalMetric (V.flow ((0,horizonControlDirection),t)).1)
          (V.flow ((0,horizonControlDirection),t)).2=0) ∧
      HasDerivAt (fun t => (V.flow ((0,horizonControlDirection),t)).2)
        ((-2:ℝ) • horizonControlDirection) 0 := …
```

### `TGLExt.SmoothGeodesicFlow` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SmoothGeodesicFlow.lean)

**theorem** `ChatgptAudit.Flow017.phase_flow_of_variational_smooth` (proof elided · prova elidida)

```lean
theorem phase_flow_of_variational_smooth {f : Phase4 → Phase4} {Q : Set Phase4} {p : Phase4}
    (V : LipschitzLocalFlow (variationalField f) (variationalDomain Q)
      (p,ContinuousLinearMap.id ℝ Phase4)) (hQ : IsOpen Q) (hf : ContDiffOn ℝ ∞ f Q) :
    ContDiffOn ℝ ∞ (phaseFlowOfVariational V).flow
      (Metric.ball p (phaseFlowOfVariational V).radius ×ˢ
        Ioo (-(phaseFlowOfVariational V).radius) (phaseFlowOfVariational V).radius) := …
```

**theorem** `ChatgptAudit.Flow017.c1_geodesic_flow_smooth` (proof elided · prova elidida)

```lean
theorem c1_geodesic_flow_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (Gamma : ConnectionField4) (hG : SmoothConnectionOn U Gamma)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    let V := …
```

**theorem** `ChatgptAudit.Flow017.local_smooth_metric_null_geodesics` (proof elided · prova elidida)

```lean
theorem local_smooth_metric_null_geodesics (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma) (hm : MetricCompatibleOn U g Gamma)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    ∃ V : LocalPhaseFlow (geodesicSpray Gamma) (regularPhaseDomain U) (x,v),
      ContDiffOn ℝ ∞ V.flow (Metric.ball (x,v) V.radius ×ˢ Ioo (-V.radius) V.radius) ∧
      ∀ q∈Metric.ball (x,v) V.radius, tensorQuad (g q.1) q.2=0 →
        ∀ t∈Ioo (-V.radius) V.radius, tensorQuad (g (V.flow (q,t)).1) (V.flow (q,t)).2=0 := …
```

**theorem** `ChatgptAudit.Flow017.local_smooth_levi_civita_null_geodesics` (proof elided · prova elidida)

```lean
theorem local_smooth_levi_civita_null_geodesics (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : ∀ y∈U, A y*B y=1) (hBA : ∀ y∈U, B y*A y=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (x v : Coordinate4) (hx : x∈U) (hv : v≠0) :
    ∃ V : LocalPhaseFlow (geodesicSpray (frameLeviCivita A B)) (regularPhaseDomain U) (x,v),
      ContDiffOn ℝ ∞ V.flow (Metric.ball (x,v) V.radius ×ˢ Ioo (-V.radius) V.radius) ∧
      ∀ q∈Metric.ball (x,v) V.radius, tensorQuad (frameMetricField A q.1) q.2=0 →
        ∀ t∈Ioo (-V.radius) V.radius,
          tensorQuad (frameMetricField A (V.flow (q,t)).1) (V.flow (q,t)).2=0 := …
```

### `TGLExt.SmoothMatrixCalculus` · v320 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SmoothMatrixCalculus.lean)

**def** `ChatgptAudit.SmoothMatrixOn`

```lean
def SmoothMatrixOn (U : Set Coordinate4) (A : TensorField4) : Prop :=
  ∀ j k, ContDiffOn ℝ ∞ (fun x => A x j k) U
```

**theorem** `ChatgptAudit.coordinatePartial_add` (proof elided · prova elidida)

```lean
theorem coordinatePartial_add (f g : Coordinate4 → ℝ) (x : Coordinate4)
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) (i : Fin 4) :
    coordinatePartial (fun y => f y+g y) x i = coordinatePartial f x i+coordinatePartial g x i := …
```

**theorem** `ChatgptAudit.coordinatePartial_sub` (proof elided · prova elidida)

```lean
theorem coordinatePartial_sub (f g : Coordinate4 → ℝ) (x : Coordinate4)
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) (i : Fin 4) :
    coordinatePartial (fun y => f y-g y) x i = coordinatePartial f x i-coordinatePartial g x i := …
```

**theorem** `ChatgptAudit.coordinatePartial_sum` (proof elided · prova elidida)

```lean
theorem coordinatePartial_sum (f : Fin 4 → Coordinate4 → ℝ) (x : Coordinate4)
    (hf : ∀ k, DifferentiableAt ℝ (f k) x) (i : Fin 4) :
    coordinatePartial (fun y => ∑ k, f k y) x i=∑ k, coordinatePartial (f k) x i := …
```

**theorem** `ChatgptAudit.coordinatePartial_smooth` (proof elided · prova elidida)

```lean
theorem coordinatePartial_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (f : Coordinate4 → ℝ) (hf : ContDiffOn ℝ ∞ f U) (i : Fin 4) :
    ContDiffOn ℝ ∞ (fun x => coordinatePartial f x i) U := …
```

**theorem** `ChatgptAudit.coordinatePartial_second_eq` (proof elided · prova elidida)

```lean
theorem coordinatePartial_second_eq (f : Coordinate4 → ℝ) (x : Coordinate4)
    (hf : ContDiffAt ℝ ∞ f x) (i j : Fin 4) :
    coordinatePartial (fun y => coordinatePartial f y j) x i =
      fderiv ℝ (fderiv ℝ f) x (Pi.single i 1) (Pi.single j 1) := …
```

**theorem** `ChatgptAudit.coordinate_partials_commute` (proof elided · prova elidida)

```lean
theorem coordinate_partials_commute (f : Coordinate4 → ℝ) (x : Coordinate4)
    (hf : ContDiffAt ℝ ∞ f x) (i j : Fin 4) :
    coordinatePartial (fun y => coordinatePartial f y j) x i =
      coordinatePartial (fun y => coordinatePartial f y i) x j := …
```

**theorem** `ChatgptAudit.smooth_matrix_differentiableAt` (proof elided · prova elidida)

```lean
theorem smooth_matrix_differentiableAt (U : Set Coordinate4) (hU : IsOpen U)
    (A : TensorField4) (hA : SmoothMatrixOn U A) (x : Coordinate4) (hx : x∈U) :
    ∀ j k, DifferentiableAt ℝ (fun y => A y j k) x := …
```

**theorem** `ChatgptAudit.tensorFieldJet_smooth` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (A : TensorField4) (hA : SmoothMatrixOn U A) (i : Fin 4) :
    SmoothMatrixOn U (fun x => tensorFieldJet A x i) := …
```

**theorem** `ChatgptAudit.tensorFieldJet_add` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_add (A B : TensorField4) (x : Coordinate4)
    (hA : ∀ j k, DifferentiableAt ℝ (fun y => A y j k) x)
    (hB : ∀ j k, DifferentiableAt ℝ (fun y => B y j k) x) :
    tensorFieldJet (fun y => A y+B y) x=tensorFieldJet A x+tensorFieldJet B x := …
```

**theorem** `ChatgptAudit.tensorFieldJet_transpose` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_transpose (A : TensorField4) (x : Coordinate4) (i : Fin 4) :
    tensorFieldJet (fun y => (A y)ᵀ) x i=(tensorFieldJet A x i)ᵀ := …
```

**theorem** `ChatgptAudit.tensorFieldJet_mul` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_mul (A B : TensorField4) (x : Coordinate4)
    (hA : ∀ j k, DifferentiableAt ℝ (fun y => A y j k) x)
    (hB : ∀ j k, DifferentiableAt ℝ (fun y => B y j k) x) (i : Fin 4) :
    tensorFieldJet (fun y => A y*B y) x i=tensorFieldJet A x i*B x+A x*tensorFieldJet B x i := …
```

**theorem** `ChatgptAudit.tensorFieldJet_commute` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_commute (U : Set Coordinate4) (hU : IsOpen U)
    (A : TensorField4) (hA : SmoothMatrixOn U A) (x : Coordinate4) (hx : x∈U) (i j : Fin 4) :
    tensorFieldJet (fun y => tensorFieldJet A y j) x i=
      tensorFieldJet (fun y => tensorFieldJet A y i) x j := …
```

**theorem** `ChatgptAudit.SmoothMatrixOn.add` (proof elided · prova elidida)

```lean
theorem SmoothMatrixOn.add (U : Set Coordinate4) (A B : TensorField4)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) :
    SmoothMatrixOn U (fun x => A x+B x) := …
```

**theorem** `ChatgptAudit.SmoothMatrixOn.sub` (proof elided · prova elidida)

```lean
theorem SmoothMatrixOn.sub (U : Set Coordinate4) (A B : TensorField4)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) :
    SmoothMatrixOn U (fun x => A x-B x) := …
```

**theorem** `ChatgptAudit.SmoothMatrixOn.mul` (proof elided · prova elidida)

```lean
theorem SmoothMatrixOn.mul (U : Set Coordinate4) (A B : TensorField4)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) :
    SmoothMatrixOn U (fun x => A x*B x) := …
```

**theorem** `ChatgptAudit.SmoothMatrixOn.transpose` (proof elided · prova elidida)

```lean
theorem SmoothMatrixOn.transpose (U : Set Coordinate4) (A : TensorField4)
    (hA : SmoothMatrixOn U A) : SmoothMatrixOn U (fun x => (A x)ᵀ) := …
```

### `TGLExt.SpatialScreenConstruction` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SpatialScreenConstruction.lean)

**abbrev** `ChatgptAudit.SpatialVector`

```lean
abbrev SpatialVector := EuclideanSpace ℝ (Fin 3)
```

**def** `ChatgptAudit.spatialAxis`

```lean
def spatialAxis (i : Fin 3) : SpatialVector := EuclideanSpace.single i (1:ℝ)
```

**structure** `ChatgptAudit.SpatialScreenBasis`

```lean
structure SpatialScreenBasis (u : SpatialVector) where
  first : SpatialVector
  second : SpatialVector
  unit_first : inner ℝ first first=1
  unit_second : inner ℝ second second=1
  cross_zero : inner ℝ first second=0
  axis_first_zero : inner ℝ u first=0
  axis_second_zero : inner ℝ u second=0
```

**def** `ChatgptAudit.reflectedSpatialScreen`

```lean
def reflectedSpatialScreen (u : SpatialVector) (hu : ‖u‖=1) : SpatialScreenBasis u := by
  let R : SpatialVector ≃ₗᵢ[ℝ] SpatialVector :=
    Submodule.reflection (ℝ ∙ (spatialAxis 0-u))ᗮ
  have hR : R (spatialAxis 0)=u := by
    apply Submodule.reflection_sub
    simp [spatialAxis,hu]
  refine {
    first := R (spatialAxis 1)
    second := R (spatialAxis 2)
    unit_first := ?_
    unit_second := ?_
    cross_zero := ?_
    axis_first_zero := ?_
    axis_second_zero := ?_ }
  · rw [R.inner_map_map]
    simp [spatialAxis]
  · rw [R.inner_map_map]
    simp [spatialAxis]
  · rw [R.inner_map_map]
    simp [spatialAxis,EuclideanSpace.inner_single_left]
  · rw [← hR,R.inner_map_map]
    simp [spatialAxis,EuclideanSpace.inner_single_left]
  · rw [← hR,R.inner_map_map]
    simp [spatialAxis,EuclideanSpace.inner_single_left]
```

**theorem** `ChatgptAudit.spatial_inner_components` (proof elided · prova elidida)

```lean
theorem spatial_inner_components (u v : SpatialVector) :
    inner ℝ u v=u 0*v 0+u 1*v 1+u 2*v 2 := …
```

**theorem** `ChatgptAudit.minkowski_quad_coordinates` (proof elided · prova elidida)

```lean
theorem minkowski_quad_coordinates (v : Coordinate4) :
    tensorQuad eta4 v=(v 0)^2-(v 1)^2-(v 2)^2-(v 3)^2 := …
```

**theorem** `ChatgptAudit.nonzero_null_time` (proof elided · prova elidida)

```lean
theorem nonzero_null_time (v : Coordinate4) (hv : v≠0) (hn : tensorQuad eta4 v=0) :
    v 0≠0 := …
```

**def** `ChatgptAudit.unitNullSpatial`

```lean
def unitNullSpatial (v : Coordinate4) : SpatialVector :=
  WithLp.toLp 2 (fun i : Fin 3 => v i.succ/v 0)
```

**theorem** `ChatgptAudit.unit_null_spatial_norm` (proof elided · prova elidida)

```lean
theorem unit_null_spatial_norm (v : Coordinate4) (hv : v≠0)
    (hn : tensorQuad eta4 v=0) : ‖unitNullSpatial v‖=1 := …
```

### `TGLExt.StationaryModularPeriod` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/StationaryModularPeriod.lean)

**def** `ChatgptAudit.SiteLogLattice`

```lean
def SiteLogLattice (P : SiteProfile) (r : ℝ) : Prop :=
  ∀ n (i j : Fin 2), ∃ k : ℤ,
    Real.log (siteW (P.w n) i) - Real.log (siteW (P.w n) j) = k * r
```

**theorem** `ChatgptAudit.tower_log_lattice` (proof elided · prova elidida)

```lean
theorem tower_log_lattice {r : ℝ} (h : SiteLogLattice P r) (N : ℕ)
    (i j : chainIdx N) : ∃ k : ℤ,
    Real.log (towerW P N i) - Real.log (towerW P N j) = k * r := …
```

**theorem** `ChatgptAudit.modularPhase_lattice_period` (proof elided · prova elidida)

```lean
theorem modularPhase_lattice_period {r : ℝ} (hr : r ≠ 0) (k : ℤ) :
    modularPhase (2*Real.pi/|r|) (k*r) = 1 := …
```

**theorem** `ChatgptAudit.lattice_flowLevel_period` (proof elided · prova elidida)

```lean
theorem lattice_flowLevel_period {r : ℝ} (hr : r ≠ 0) (h : SiteLogLattice P r)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowLevel P (2*Real.pi/|r|) N a = a := …
```

**theorem** `ChatgptAudit.lattice_modular_period` (proof elided · prova elidida)

```lean
theorem lattice_modular_period {r : ℝ} (hr : r ≠ 0) (h : SiteLogLattice P r) :
    modularFlow P (2*Real.pi/|r|) = id := …
```

**theorem** `ChatgptAudit.stationary_site_log_lattice` (proof elided · prova elidida)

```lean
theorem stationary_site_log_lattice {p : ℝ} (hp : ∀ n, P.w n = p) :
    SiteLogLattice P (Real.log p - Real.log (1-p)) := …
```

**theorem** `ChatgptAudit.stationary_log_gap_ne_zero` (proof elided · prova elidida)

```lean
theorem stationary_log_gap_ne_zero {p : ℝ} (hp : ∀ n, P.w n = p) (hne : p ≠ 1/2) :
    Real.log p - Real.log (1-p) ≠ 0 := …
```

**theorem** `ChatgptAudit.stationary_modular_period` (proof elided · prova elidida)

```lean
theorem stationary_modular_period {p : ℝ} (hp : ∀ n, P.w n = p) (hne : p ≠ 1/2) :
    modularFlow P (2*Real.pi/|Real.log (p/(1-p))|) = id := …
```

### `TGLExt.SummableGravityBridge` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummableGravityBridge.lean)

**def** `ChatgptAudit.Response028.amplitudeCoupling`

```lean
def amplitudeCoupling (b : SummableAmplitude) : ℝ := Real.log 2*amplitudeMass b/Real.pi
```

**def** `ChatgptAudit.Response028.amplitudeHeatDefect`

```lean
def amplitudeHeatDefect (b : SummableAmplitude) (frequency rate : ℝ) (heat : ℝ → ℝ) (t : ℝ) : ℝ :=
  heat t-rate/(2*Real.pi)*amplitudeModularIncrement b (frequency*t)
```

**def** `ChatgptAudit.Response028.amplitudeAreaDefect`

```lean
def amplitudeAreaDefect (b : SummableAmplitude) (frequency eta : ℝ) (area : ℝ → ℝ) (t : ℝ) : ℝ :=
  amplitudeEntropyIncrement b (frequency*t)-eta*(area t-area 0)
```

**theorem** `ChatgptAudit.Response028.amplitude_coupling_nonnegative` (proof elided · prova elidida)

```lean
theorem amplitude_coupling_nonnegative (b : SummableAmplitude) : 0 ≤ amplitudeCoupling b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_response_null_stress` (proof elided · prova elidida)

```lean
theorem amplitude_response_null_stress (b : SummableAmplitude) (g gInv : Tensor4) (w d : Coordinate4)
    (hn : tensorQuad g d=0) :
    amplitudeResponse b (covectorRead w d)=
      -Real.pi*tensorQuad (covectorStress g gInv w (amplitudeCoupling b)) d := …
```

**theorem** `ChatgptAudit.Response028.amplitude_heat_defect_limit` (proof elided · prova elidida)

```lean
theorem amplitude_heat_defect_limit (b : SummableAmplitude) (frequency rate : ℝ)
    (heat : ℝ → ℝ) (coefficient : ℝ)
    (hq : Tendsto (fun t => heat t/t^2) (𝓝[<] 0) (𝓝 coefficient)) :
    Tendsto (fun t => amplitudeHeatDefect b frequency rate heat t/t^2) (𝓝[<] 0)
      (𝓝 (coefficient-rate/(2*Real.pi)*amplitudeResponse b frequency)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_heat_matching` (proof elided · prova elidida)

```lean
theorem amplitude_heat_matching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x d) (gInv : TensorField4) (w : CovectorField4)
    (b : SummableAmplitude) (rate : ℝ) (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => covectorStressField g gInv w (amplitudeCoupling b) y i j) U)
    (hn : tensorQuad (g x) d=0) :
    Tendsto (fun t => amplitudeHeatDefect b (covectorRead (w x) d) rate
      (constructedHeat P (covectorStressField g gInv w (amplitudeCoupling b)) rate hU hg hT) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_area_defect_limit` (proof elided · prova elidida)

```lean
theorem amplitude_area_defect_limit
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x d) (b : SummableAmplitude) (frequency eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j=Gamma x j k i) :
    Tendsto (fun t => amplitudeAreaDefect b frequency eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0)
      (𝓝 (amplitudeResponse b frequency+eta*tensorQuad (coordinateRicci Gamma x) d/2)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_area_matching_iff_ricci` (proof elided · prova elidida)

```lean
theorem amplitude_area_matching_iff_ricci
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x d) (gInv : TensorField4) (w : CovectorField4)
    (b : SummableAmplitude) (eta : ℝ) (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hG : SmoothConnectionOn U Gamma) (ht : ∀ i j k, Gamma x i k j=Gamma x j k i)
    (hn : tensorQuad (g x) d=0) :
    Tendsto (fun t => amplitudeAreaDefect b (covectorRead (w x) d) eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) ↔
      eta*tensorQuad (coordinateRicci Gamma x) d=
        2*Real.pi*tensorQuad (covectorStressField g gInv w (amplitudeCoupling b) x) d := …
```

**theorem** `ChatgptAudit.Response028.amplitude_balance_from_matching` (proof elided · prova elidida)

```lean
theorem amplitude_balance_from_matching (b : SummableAmplitude) (frequency rate eta : ℝ)
    (area heat : ℝ → ℝ)
    (hheat : Tendsto (fun t => amplitudeHeatDefect b frequency rate heat t/t^2) (𝓝[<] 0) (𝓝 0))
    (harea : Tendsto (fun t => amplitudeAreaDefect b frequency eta area t/t^2) (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta area heat t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Response028.einstein_from_summable_area_matching` (proof elided · prova elidida)

```lean
theorem einstein_from_summable_area_matching
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (A B : TensorField4) (w : CovectorField4) (b : SummableAmplitude)
    (rate eta : ℝ) (hrate : rate≠0) (heta : eta≠0)
    (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) (hw : SmoothVectorOn U w)
    (hclosed : ClosedCovectorOn U w)
    (hwave : CovectorWaveOn U (inverseFrameMetricField B) (frameLeviCivita A B) w)
    (harea : ∀ x (hx : x∈U) d (hd : d≠0) (hn : tensorQuad (frameMetricField A x) d=0),
      let P := localEquilibriumScreen U hU A B hAB hBA hA hB x d hx hd hn
      Tendsto (fun t => amplitudeAreaDefect b (covectorRead (w x) d) eta
        (inducedArea (frameMetricField A) P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x∈U, frameEinsteinTensor A B x+cosmological • frameMetricField A x=
      (2*Real.pi/eta) • frameCovectorStress A B w (amplitudeCoupling b) x := …
```

### `TGLExt.SummableGravityControls` · v320 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummableGravityControls.lean)

**def** `ChatgptAudit.Response028.geometricAmplitude`

```lean
def geometricAmplitude : SummableAmplitude where
  value n := (1/24)*(1/2)^n
  nonnegative n := by positivity
  bound n := by
    have hp : (1/2:ℝ)^n≤1 := pow_le_one₀ (by norm_num) (by norm_num)
    nlinarith
  summable := (summable_geometric_of_lt_one (by norm_num : (0:ℝ)≤1/2) (by norm_num)).mul_left (1/24)
```

**def** `ChatgptAudit.Response028.zeroAmplitude`

```lean
def zeroAmplitude : SummableAmplitude where
  value _ := 0
  nonnegative _ := le_rfl
  bound _ := by norm_num
  summable := summable_zero
```

**theorem** `ChatgptAudit.Response028.geometric_amplitude_positive` (proof elided · prova elidida)

```lean
theorem geometric_amplitude_positive (n : ℕ) : 0<geometricAmplitude.value n := …
```

**theorem** `ChatgptAudit.Response028.geometric_amplitude_mass` (proof elided · prova elidida)

```lean
theorem geometric_amplitude_mass : amplitudeMass geometricAmplitude=1/12 := …
```

**theorem** `ChatgptAudit.Response028.geometric_amplitude_square_mass` (proof elided · prova elidida)

```lean
theorem geometric_amplitude_square_mass : amplitudeSquareMass geometricAmplitude=1/432 := …
```

**theorem** `ChatgptAudit.Response028.geometric_coupling` (proof elided · prova elidida)

```lean
theorem geometric_coupling : amplitudeCoupling geometricAmplitude=Real.log 2/(12*Real.pi) := …
```

**theorem** `ChatgptAudit.Response028.geometric_coupling_positive` (proof elided · prova elidida)

```lean
theorem geometric_coupling_positive : 0<amplitudeCoupling geometricAmplitude := …
```

**theorem** `ChatgptAudit.Response028.geometric_profile_changes_every_site` (proof elided · prova elidida)

```lean
theorem geometric_profile_changes_every_site (t : ℝ) (ht : t≠0) (n : ℕ) :
    (amplitudeProfile geometricAmplitude t).w n≠thirdThermalReference.w n := …
```

**theorem** `ChatgptAudit.Response028.geometric_state_not_reference` (proof elided · prova elidida)

```lean
theorem geometric_state_not_reference (t : ℝ) (ht : t≠0) :
    amplitudeState geometricAmplitude t≠omegaState thirdThermalReference := …
```

**theorem** `ChatgptAudit.Response028.geometric_joint_entropy` (proof elided · prova elidida)

```lean
theorem geometric_joint_entropy {α : Type} {l : Filter α} (frequency : ℝ)
    (cutoff : α → ℕ) (time : α → ℝ) (hN : Tendsto cutoff l atTop)
    (ht : Tendsto time l (𝓝 0)) (hne : ∀ᶠ x in l, time x≠0) :
    Tendsto (fun x => prefixEntropyIncrement thirdThermalReference
      (amplitudeProfile geometricAmplitude (frequency*time x)) (cutoff x)/(time x)^2) l
      (𝓝 (-(Real.log 2/12)*frequency^2)) := …
```

**theorem** `ChatgptAudit.Response028.site_profiles_eq_of_weights` (proof elided · prova elidida)

```lean
theorem site_profiles_eq_of_weights (P Q : SiteProfile) (h : P.w=Q.w) : P=Q := …
```

**theorem** `ChatgptAudit.Response028.zero_amplitude_profile` (proof elided · prova elidida)

```lean
theorem zero_amplitude_profile (t : ℝ) : amplitudeProfile zeroAmplitude t=thirdThermalReference := …
```

**theorem** `ChatgptAudit.Response028.zero_amplitude_state` (proof elided · prova elidida)

```lean
theorem zero_amplitude_state (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference) :
    amplitudeState zeroAmplitude t A=omegaState thirdThermalReference A := …
```

**theorem** `ChatgptAudit.Response028.zero_amplitude_response` (proof elided · prova elidida)

```lean
theorem zero_amplitude_response (frequency : ℝ) : amplitudeResponse zeroAmplitude frequency=0 := …
```

**theorem** `ChatgptAudit.Response028.zero_amplitude_entropy` (proof elided · prova elidida)

```lean
theorem zero_amplitude_entropy (t : ℝ) : amplitudeEntropyIncrement zeroAmplitude t=0 := …
```

**def** `ChatgptAudit.Response028.amplitudeFlatMatter`

```lean
def amplitudeFlatMatter (b : SummableAmplitude) : TensorField4 :=
  frameCovectorStress flatSolder flatSolder constantTimeCovector (amplitudeCoupling b)
```

**theorem** `ChatgptAudit.Response028.amplitude_flat_matter_smooth` (proof elided · prova elidida)

```lean
theorem amplitude_flat_matter_smooth (b : SummableAmplitude) : SmoothMatrixOn univ (amplitudeFlatMatter b) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_flat_matter_conserved` (proof elided · prova elidida)

```lean
theorem amplitude_flat_matter_conserved (b : SummableAmplitude) : ∀ x∈(univ : Set Coordinate4), ∀ j,
    tensorFieldDivergence (inverseFrameMetricField flatSolder) (frameLeviCivita flatSolder flatSolder)
      (amplitudeFlatMatter b) x j=0 := …
```

**theorem** `ChatgptAudit.Response028.amplitude_flat_null_value` (proof elided · prova elidida)

```lean
theorem amplitude_flat_null_value (b : SummableAmplitude) :
    tensorQuad (amplitudeFlatMatter b 0) horizonControlDirection=amplitudeCoupling b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_flat_heat_matching` (proof elided · prova elidida)

```lean
theorem amplitude_flat_heat_matching (b : SummableAmplitude) :
    Tendsto (fun t => amplitudeHeatDefect b (covectorRead (constantTimeCovector 0) horizonControlDirection)
      1 (constructedHeat flatConstructedScreen (amplitudeFlatMatter b) 1 isOpen_univ
        (frame_metric_smooth univ flatSolder flat_solder_smooth)
        (fun i j => (amplitude_flat_matter_smooth b i j).differentiableOn (by simp))) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Response028.geometric_flat_area_not_matching` (proof elided · prova elidida)

```lean
theorem geometric_flat_area_not_matching (eta : ℝ) :
    ¬Tendsto (fun t => amplitudeAreaDefect geometricAmplitude
      (covectorRead (constantTimeCovector 0) horizonControlDirection) eta
      (inducedArea (frameMetricField flatSolder) flatConstructedScreen.curve
        flatConstructedScreen.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

### `TGLExt.SummableProfileCurve` · v320 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummableProfileCurve.lean)

**structure** `ChatgptAudit.Response028.SummableAmplitude`

```lean
structure SummableAmplitude where
  value : ℕ → ℝ
  nonnegative : ∀ n, 0 ≤ value n
  bound : ∀ n, value n≤1/12
  summable : Summable value
```

**def** `ChatgptAudit.Response028.amplitudeMass`

```lean
def amplitudeMass (b : SummableAmplitude) : ℝ := ∑' n, b.value n
```

**def** `ChatgptAudit.Response028.amplitudeSquareMass`

```lean
def amplitudeSquareMass (b : SummableAmplitude) : ℝ := ∑' n, (b.value n)^2
```

**def** `ChatgptAudit.Response028.regularParameter`

```lean
def regularParameter (t : ℝ) : ℝ := t^2/(1+t^2)
```

**theorem** `ChatgptAudit.Response028.amplitude_square_summable` (proof elided · prova elidida)

```lean
theorem amplitude_square_summable (b : SummableAmplitude) :
    Summable (fun n => (b.value n)^2) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_mass_nonnegative` (proof elided · prova elidida)

```lean
theorem amplitude_mass_nonnegative (b : SummableAmplitude) : 0 ≤ amplitudeMass b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_square_mass_nonnegative` (proof elided · prova elidida)

```lean
theorem amplitude_square_mass_nonnegative (b : SummableAmplitude) : 0 ≤ amplitudeSquareMass b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_prefix_le_mass` (proof elided · prova elidida)

```lean
theorem amplitude_prefix_le_mass (b : SummableAmplitude) (N : ℕ) :
    (∑ n∈Finset.range (N+1), b.value n)≤amplitudeMass b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_square_prefix_le_mass` (proof elided · prova elidida)

```lean
theorem amplitude_square_prefix_le_mass (b : SummableAmplitude) (N : ℕ) :
    (∑ n∈Finset.range (N+1), (b.value n)^2)≤amplitudeSquareMass b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_prefix_tendsto` (proof elided · prova elidida)

```lean
theorem amplitude_prefix_tendsto (b : SummableAmplitude) :
    Tendsto (fun N => ∑ n∈Finset.range (N+1), b.value n) atTop (𝓝 (amplitudeMass b)) := …
```

**theorem** `ChatgptAudit.Response028.regular_parameter_nonnegative` (proof elided · prova elidida)

```lean
theorem regular_parameter_nonnegative (t : ℝ) : 0 ≤ regularParameter t := …
```

**theorem** `ChatgptAudit.Response028.regular_parameter_lt_one` (proof elided · prova elidida)

```lean
theorem regular_parameter_lt_one (t : ℝ) : regularParameter t<1 := …
```

**theorem** `ChatgptAudit.Response028.regular_parameter_le_square` (proof elided · prova elidida)

```lean
theorem regular_parameter_le_square (t : ℝ) : regularParameter t≤t^2 := …
```

**theorem** `ChatgptAudit.Response028.regular_parameter_zero` (proof elided · prova elidida)

```lean
theorem regular_parameter_zero : regularParameter 0=0 := …
```

**theorem** `ChatgptAudit.Response028.regular_parameter_positive` (proof elided · prova elidida)

```lean
theorem regular_parameter_positive (t : ℝ) (ht : t≠0) : 0<regularParameter t := …
```

**def** `ChatgptAudit.Response028.amplitudeProfile`

```lean
def amplitudeProfile (b : SummableAmplitude) (t : ℝ) : SiteProfile where
  w n := 1/3-b.value n*regularParameter t
  pos n := by
    have hm := mul_le_of_le_one_right (b.nonnegative n) (regular_parameter_lt_one t).le
    have hb := b.bound n
    linarith
  lt_one n := by
    have hn := mul_nonneg (b.nonnegative n) (regular_parameter_nonnegative t)
    linarith
```

**theorem** `ChatgptAudit.Response028.amplitude_profile_deviation` (proof elided · prova elidida)

```lean
theorem amplitude_profile_deviation (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    (amplitudeProfile b t).w n-1/3= -regularParameter t*b.value n := …
```

**theorem** `ChatgptAudit.Response028.amplitude_profile_square_summable` (proof elided · prova elidida)

```lean
theorem amplitude_profile_square_summable (b : SummableAmplitude) (t : ℝ) :
    Summable (fun n => ((amplitudeProfile b t).w n-1/3)^2) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_profile_affinity_positive` (proof elided · prova elidida)

```lean
theorem amplitude_profile_affinity_positive (b : SummableAmplitude) (t : ℝ) :
    0<profileAffinityLimit thirdThermalReference (amplitudeProfile b t) := …
```

**def** `ChatgptAudit.Response028.amplitudeVector`

```lean
def amplitudeVector (b : SummableAmplitude) (t : ℝ) : TowerHilbert thirdThermalReference :=
  globalProfileVector _ _ (amplitude_profile_affinity_positive b t)
```

**def** `ChatgptAudit.Response028.amplitudeState`

```lean
def amplitudeState (b : SummableAmplitude) (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference) : ℂ :=
  globalProfileState _ _ (amplitude_profile_affinity_positive b t) A
```

**def** `ChatgptAudit.Response028.amplitudeUnitary`

```lean
def amplitudeUnitary (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert (amplitudeProfile b t) ≃ₗᵢ[ℂ] TowerHilbert thirdThermalReference :=
  profileGNSUnitary _ _ (amplitude_profile_affinity_positive b t)
```

**theorem** `ChatgptAudit.Response028.amplitude_vector_norm` (proof elided · prova elidida)

```lean
theorem amplitude_vector_norm (b : SummableAmplitude) (t : ℝ) : ‖amplitudeVector b t‖=1 := …
```

**theorem** `ChatgptAudit.Response028.amplitude_state_local` (proof elided · prova elidida)

```lean
theorem amplitude_state_local (b : SummableAmplitude) (t : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    amplitudeState b t (towerPi thirdThermalReference a)=tState (amplitudeProfile b t) N a := …
```

**theorem** `ChatgptAudit.Response028.amplitude_state_faithful` (proof elided · prova elidida)

```lean
theorem amplitude_state_faithful (b : SummableAmplitude) (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A∈theFactorObject thirdThermalReference) (hz : amplitudeState b t (star A*A)=0) : A=0 := …
```

**theorem** `ChatgptAudit.Response028.amplitude_unitary_omega` (proof elided · prova elidida)

```lean
theorem amplitude_unitary_omega (b : SummableAmplitude) (t : ℝ) :
    amplitudeUnitary b t (hOmega (amplitudeProfile b t))=amplitudeVector b t := …
```

### `TGLExt.SummableStateThermodynamics` · v320 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummableStateThermodynamics.lean)

**def** `ChatgptAudit.Response028.amplitudeModularIncrement`

```lean
def amplitudeModularIncrement (b : SummableAmplitude) (t : ℝ) : ℝ :=
  -Real.log 2*amplitudeMass b*regularParameter t
```

**def** `ChatgptAudit.Response028.amplitudeRelativeEntropy`

```lean
def amplitudeRelativeEntropy (b : SummableAmplitude) (t : ℝ) : ℝ :=
  profileRelativeTotal thirdThermalReference (amplitudeProfile b t)
```

**def** `ChatgptAudit.Response028.amplitudeEntropyIncrement`

```lean
def amplitudeEntropyIncrement (b : SummableAmplitude) (t : ℝ) : ℝ :=
  amplitudeModularIncrement b t-amplitudeRelativeEntropy b t
```

**def** `ChatgptAudit.Response028.amplitudeReadWeights`

```lean
def amplitudeReadWeights (b : SummableAmplitude) (t : ℝ) (N : ℕ) (i : chainIdx N) : ℝ :=
  (amplitudeState b t (towerPi thirdThermalReference (Matrix.single i i (1:ℂ)))).re
```

**theorem** `ChatgptAudit.Response028.amplitude_read_weights` (proof elided · prova elidida)

```lean
theorem amplitude_read_weights (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    amplitudeReadWeights b t N=towerW (amplitudeProfile b t) N := …
```

**theorem** `ChatgptAudit.Response028.amplitude_read_entropy` (proof elided · prova elidida)

```lean
theorem amplitude_read_entropy (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    finiteEntropy (amplitudeReadWeights b t N)-finiteEntropy (towerW thirdThermalReference N)=
      prefixEntropyIncrement thirdThermalReference (amplitudeProfile b t) N := …
```

**theorem** `ChatgptAudit.Response028.amplitude_state_generator` (proof elided · prova elidida)

```lean
theorem amplitude_state_generator (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    amplitudeState b t (towerPi thirdThermalReference (diagonalModularGenerator (towerW thirdThermalReference N)))=
      (referenceEnergy (towerW thirdThermalReference N) (towerW (amplitudeProfile b t) N):ℂ) := …
```

**theorem** `ChatgptAudit.Response028.reference_state_generator` (proof elided · prova elidida)

```lean
theorem reference_state_generator (P : SiteProfile) (N : ℕ) :
    omegaState P (towerPi P (diagonalModularGenerator (towerW P N)))=(finiteEntropy (towerW P N):ℂ) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_read_modular_increment` (proof elided · prova elidida)

```lean
theorem amplitude_read_modular_increment (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    (amplitudeState b t (towerPi thirdThermalReference (diagonalModularGenerator (towerW thirdThermalReference N)))-
      omegaState thirdThermalReference (towerPi thirdThermalReference
        (diagonalModularGenerator (towerW thirdThermalReference N)))).re=
      prefixModularIncrement thirdThermalReference (amplitudeProfile b t) N := …
```

**theorem** `ChatgptAudit.Response028.amplitude_deviation_summable` (proof elided · prova elidida)

```lean
theorem amplitude_deviation_summable (b : SummableAmplitude) (t : ℝ) :
    Summable (fun n => (amplitudeProfile b t).w n-1/3) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_relative_summable` (proof elided · prova elidida)

```lean
theorem amplitude_relative_summable (b : SummableAmplitude) (t : ℝ) :
    Summable (siteRelativeEntropy thirdThermalReference (amplitudeProfile b t)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_prefix_modular_formula` (proof elided · prova elidida)

```lean
theorem amplitude_prefix_modular_formula (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    prefixModularIncrement thirdThermalReference (amplitudeProfile b t) N=
      -Real.log 2*(∑ n∈Finset.range (N+1), b.value n)*regularParameter t := …
```

**theorem** `ChatgptAudit.Response028.amplitude_modular_tendsto` (proof elided · prova elidida)

```lean
theorem amplitude_modular_tendsto (b : SummableAmplitude) (t : ℝ) :
    Tendsto (prefixModularIncrement thirdThermalReference (amplitudeProfile b t)) atTop
      (𝓝 (amplitudeModularIncrement b t)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_relative_tendsto` (proof elided · prova elidida)

```lean
theorem amplitude_relative_tendsto (b : SummableAmplitude) (t : ℝ) :
    Tendsto (prefixRelativeEntropy thirdThermalReference (amplitudeProfile b t)) atTop
      (𝓝 (amplitudeRelativeEntropy b t)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_entropy_tendsto` (proof elided · prova elidida)

```lean
theorem amplitude_entropy_tendsto (b : SummableAmplitude) (t : ℝ) :
    Tendsto (prefixEntropyIncrement thirdThermalReference (amplitudeProfile b t)) atTop
      (𝓝 (amplitudeEntropyIncrement b t)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_relative_nonnegative` (proof elided · prova elidida)

```lean
theorem amplitude_relative_nonnegative (b : SummableAmplitude) (t : ℝ) :
    0 ≤ amplitudeRelativeEntropy b t := …
```

**theorem** `ChatgptAudit.Response028.amplitude_relative_bound` (proof elided · prova elidida)

```lean
theorem amplitude_relative_bound (b : SummableAmplitude) (t : ℝ) :
    amplitudeRelativeEntropy b t≤(9/2)*(regularParameter t)^2*amplitudeSquareMass b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_prefix_relative_bound` (proof elided · prova elidida)

```lean
theorem amplitude_prefix_relative_bound (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    0 ≤ prefixRelativeEntropy thirdThermalReference (amplitudeProfile b t) N ∧
      prefixRelativeEntropy thirdThermalReference (amplitudeProfile b t) N≤
        (9/2)*(regularParameter t)^2*amplitudeSquareMass b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_modular_zero` (proof elided · prova elidida)

```lean
theorem amplitude_modular_zero (b : SummableAmplitude) : amplitudeModularIncrement b 0=0 := …
```

**theorem** `ChatgptAudit.Response028.amplitude_relative_zero` (proof elided · prova elidida)

```lean
theorem amplitude_relative_zero (b : SummableAmplitude) : amplitudeRelativeEntropy b 0=0 := …
```

**theorem** `ChatgptAudit.Response028.amplitude_entropy_zero` (proof elided · prova elidida)

```lean
theorem amplitude_entropy_zero (b : SummableAmplitude) : amplitudeEntropyIncrement b 0=0 := …
```

**theorem** `ChatgptAudit.Response028.amplitude_read_entropy_tendsto` (proof elided · prova elidida)

```lean
theorem amplitude_read_entropy_tendsto (b : SummableAmplitude) (t : ℝ) :
    Tendsto (fun N => finiteEntropy (amplitudeReadWeights b t N)-finiteEntropy (towerW thirdThermalReference N))
      atTop (𝓝 (amplitudeEntropyIncrement b t)) := …
```

### `TGLExt.TailNotCyclic` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TailNotCyclic.lean)

**theorem** `ChatgptAudit.tail_prefix_expectation_scalar` (proof elided · prova elidida)

```lean
theorem tail_prefix_expectation_scalar (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ chainTailClosure P (N+1)) :
    towerExpectation P N x = omegaState P x • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

**theorem** `ChatgptAudit.tail_mark_factorization` (proof elided · prova elidida)

```lean
theorem tail_mark_factorization (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ chainTailClosure P 1) :
    omegaState P (siteMark P 0*x) = (P.w 0:ℂ)*omegaState P x := …
```

**def** `ChatgptAudit.tailWitness`

```lean
def tailWitness (P : SiteProfile) : TowerHilbert P :=
  siteMark P 0 (hOmega P) - (P.w 0:ℂ) • hOmega P
```

**theorem** `ChatgptAudit.tail_witness_orthogonal` (proof elided · prova elidida)

```lean
theorem tail_witness_orthogonal (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ chainTailClosure P 1) : inner ℂ (tailWitness P) (x (hOmega P)) = 0 := …
```

**theorem** `ChatgptAudit.tail_witness_inner` (proof elided · prova elidida)

```lean
theorem tail_witness_inner : inner ℂ (tailWitness P) (tailWitness P) = (P.w 0*(1-P.w 0):ℝ) := …
```

**theorem** `ChatgptAudit.tail_witness_norm_sq` (proof elided · prova elidida)

```lean
theorem tail_witness_norm_sq : ‖tailWitness P‖^2 = P.w 0*(1-P.w 0) := …
```

**theorem** `ChatgptAudit.tail_witness_ne_zero` (proof elided · prova elidida)

```lean
theorem tail_witness_ne_zero : tailWitness P ≠ 0 := …
```

**theorem** `ChatgptAudit.tail_not_cyclic` (proof elided · prova elidida)

```lean
theorem tail_not_cyclic :
    ¬ Dense ((fun x : TowerHilbert P →L[ℂ] TowerHilbert P => x (hOmega P)) ''
      (chainTailClosure P 1 : Set (TowerHilbert P →L[ℂ] TowerHilbert P))) := …
```

### `TGLExt.TensorFieldLinearity` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TensorFieldLinearity.lean)

**theorem** `ChatgptAudit.tensorFieldJet_sub` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_sub (A B : TensorField4) (x : Coordinate4)
    (hA : ∀ j k, DifferentiableAt ℝ (fun y => A y j k) x)
    (hB : ∀ j k, DifferentiableAt ℝ (fun y => B y j k) x) :
    tensorFieldJet (fun y => A y-B y) x = tensorFieldJet A x-tensorFieldJet B x := …
```

**theorem** `ChatgptAudit.tensorFieldJet_const_smul` (proof elided · prova elidida)

```lean
theorem tensorFieldJet_const_smul (c : ℝ) (A : TensorField4) (x : Coordinate4)
    (hA : ∀ j k, DifferentiableAt ℝ (fun y => A y j k) x) :
    tensorFieldJet (fun y => c • A y) x=c • tensorFieldJet A x := …
```

**theorem** `ChatgptAudit.tensorFieldDivergence_sub` (proof elided · prova elidida)

```lean
theorem tensorFieldDivergence_sub (gInv : TensorField4)
    (Gamma : Coordinate4 → Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (A B : TensorField4) (x : Coordinate4)
    (hA : ∀ j k, DifferentiableAt ℝ (fun y => A y j k) x)
    (hB : ∀ j k, DifferentiableAt ℝ (fun y => B y j k) x) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (fun y => A y-B y) x j =
      tensorFieldDivergence gInv Gamma A x j-tensorFieldDivergence gInv Gamma B x j := …
```

**theorem** `ChatgptAudit.tensorFieldDivergence_const_smul` (proof elided · prova elidida)

```lean
theorem tensorFieldDivergence_const_smul (gInv : TensorField4)
    (Gamma : Coordinate4 → Fin 4 → Matrix (Fin 4) (Fin 4) ℝ)
    (c : ℝ) (A : TensorField4) (x : Coordinate4)
    (hA : ∀ j k, DifferentiableAt ℝ (fun y => A y j k) x) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (fun y => c • A y) x j =
      c*tensorFieldDivergence gInv Gamma A x j := …
```

### `TGLExt.TensorNullCone` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TensorNullCone.lean)

**abbrev** `ChatgptAudit.SpacetimeVector`

```lean
abbrev SpacetimeVector := Fin 4 → ℝ
```

**abbrev** `ChatgptAudit.Tensor4`

```lean
abbrev Tensor4 := Matrix (Fin 4) (Fin 4) ℝ
```

**def** `ChatgptAudit.tensorQuad`

```lean
def tensorQuad (A : Tensor4) (v : SpacetimeVector) : ℝ := v ⬝ᵥ (A *ᵥ v)
```

**theorem** `ChatgptAudit.tensorQuad_single` (proof elided · prova elidida)

```lean
theorem tensorQuad_single (A : Tensor4) (i : Fin 4) :
    tensorQuad A (Pi.single i 1) = A i i := …
```

**theorem** `ChatgptAudit.tensorQuad_single_add` (proof elided · prova elidida)

```lean
theorem tensorQuad_single_add (A : Tensor4) (i j : Fin 4) :
    tensorQuad A (Pi.single i 1+Pi.single j 1) = A i i+A i j+A j i+A j j := …
```

**theorem** `ChatgptAudit.symmetric_tensor_ext` (proof elided · prova elidida)

```lean
theorem symmetric_tensor_ext {A B : Tensor4} (hA : Aᵀ=A) (hB : Bᵀ=B)
    (hq : ∀ v, tensorQuad A v=tensorQuad B v) : A=B := …
```

**theorem** `ChatgptAudit.tensorQuad_congruence` (proof elided · prova elidida)

```lean
theorem tensorQuad_congruence (E A : Tensor4) (v : SpacetimeVector) :
    tensorQuad (Eᵀ*A*E) v=tensorQuad A (E*ᵥv) := …
```

**theorem** `ChatgptAudit.tensorQuad_eta` (proof elided · prova elidida)

```lean
theorem tensorQuad_eta (t x y z : ℝ) :
    tensorQuad eta4 ![t,x,y,z]=t^2-x^2-y^2-z^2 := …
```

**theorem** `ChatgptAudit.tensorQuad_components` (proof elided · prova elidida)

```lean
theorem tensorQuad_components (A : Tensor4) (hA : Aᵀ=A) (t x y z : ℝ) :
    tensorQuad A ![t,x,y,z] = symmetricForm4
      (A 0 0) (A 1 1) (A 2 2) (A 3 3) (A 0 1) (A 0 2) (A 0 3) (A 1 2) (A 1 3) (A 2 3)
      t x y z := …
```

**theorem** `ChatgptAudit.minkowski_tensor_null_rigidity` (proof elided · prova elidida)

```lean
theorem minkowski_tensor_null_rigidity (A : Tensor4) (hA : Aᵀ=A)
    (hc : ∀ v, tensorQuad eta4 v=0 → tensorQuad A v=0) : A=(A 0 0) • eta4 := …
```

**theorem** `ChatgptAudit.congruence_symmetric` (proof elided · prova elidida)

```lean
theorem congruence_symmetric (D A : Tensor4) (hA : Aᵀ=A) : (Dᵀ*A*D)ᵀ=Dᵀ*A*D := …
```

**theorem** `ChatgptAudit.congruence_undo` (proof elided · prova elidida)

```lean
theorem congruence_undo (D E A : Tensor4) (hDE : D*E=1) : Eᵀ*(Dᵀ*A*D)*E=A := …
```

**theorem** `ChatgptAudit.lorentz_tensor_null_rigidity` (proof elided · prova elidida)

```lean
theorem lorentz_tensor_null_rigidity (A g : Tensor4) (hA : Aᵀ=A)
    (hg : LorentzByCongruence g)
    (hc : ∀ v, tensorQuad g v=0 → tensorQuad A v=0) : ∃ c : ℝ, A=c • g := …
```

### `TGLExt.TensorReconstructionControls` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TensorReconstructionControls.lean)

**def** `ChatgptAudit.linearTraceField`

```lean
def linearTraceField (x : Coordinate4) : Tensor4 := x 0 • eta4
```

**theorem** `ChatgptAudit.linear_trace_annihilates_null_cone` (proof elided · prova elidida)

```lean
theorem linear_trace_annihilates_null_cone (x : Coordinate4) (v : SpacetimeVector)
    (hv : tensorQuad eta4 v=0) : tensorQuad (linearTraceField x) v=0 := …
```

**theorem** `ChatgptAudit.linear_trace_has_no_constant_coefficient` (proof elided · prova elidida)

```lean
theorem linear_trace_has_no_constant_coefficient :
    ¬ ∃ c : ℝ, ∀ x : Coordinate4, linearTraceField x=c • eta4 := …
```

**theorem** `ChatgptAudit.linear_trace_divergence` (proof elided · prova elidida)

```lean
theorem linear_trace_divergence (x : Coordinate4) (j : Fin 4) :
    tensorFieldDivergence (fun _ => eta4) (fun _ _ => 0) linearTraceField x j =
      (Pi.single j (1:ℝ) : Coordinate4) 0 := …
```

### `TGLExt.ThermalCutoffResponse` · v320 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ThermalCutoffResponse.lean)

**def** `ChatgptAudit.Thermal025.cutoffSize`

```lean
def cutoffSize (N : ℕ) : ℝ := (N:ℝ)+1
```

**def** `ChatgptAudit.Thermal025.cutoffFrequency`

```lean
def cutoffFrequency (frequency : ℝ) (N : ℕ) : ℝ := frequency/Real.sqrt (cutoffSize N)
```

**def** `ChatgptAudit.Thermal025.cutoffParameter`

```lean
def cutoffParameter (frequency t : ℝ) (N : ℕ) : ℝ := (frequency*t)^2/cutoffSize N
```

**theorem** `ChatgptAudit.Thermal025.cutoff_size_positive` (proof elided · prova elidida)

```lean
theorem cutoff_size_positive (N : ℕ) : 0<cutoffSize N := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_frequency_square` (proof elided · prova elidida)

```lean
theorem cutoff_frequency_square (frequency : ℝ) (N : ℕ) :
    (cutoffFrequency frequency N)^2=frequency^2/cutoffSize N := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_parameter_matches` (proof elided · prova elidida)

```lean
theorem cutoff_parameter_matches (frequency t : ℝ) (N : ℕ) :
    (cutoffFrequency frequency N*t)^2=cutoffParameter frequency t N := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_size_tends_infinity` (proof elided · prova elidida)

```lean
theorem cutoff_size_tends_infinity : Tendsto cutoffSize atTop atTop := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_parameter_tends_zero` (proof elided · prova elidida)

```lean
theorem cutoff_parameter_tends_zero (frequency t : ℝ) :
    Tendsto (cutoffParameter frequency t) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_coupling_uniform` (proof elided · prova elidida)

```lean
theorem tower_coupling_uniform (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (N : ℕ) :
    gibbsCoupling (towerW P N)=cutoffSize N*gibbsCoupling (siteW q) := …
```

**theorem** `ChatgptAudit.Thermal025.stationary_site_variance_positive` (proof elided · prova elidida)

```lean
theorem stationary_site_variance_positive (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (hq : q≠1/2) :
    0 < modularVariance (siteW q) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_coupling_unbounded` (proof elided · prova elidida)

```lean
theorem tower_coupling_unbounded (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (hq : q≠1/2) :
    Tendsto (fun N : ℕ => gibbsCoupling (towerW P N)) atTop atTop := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_response_equals_site` (proof elided · prova elidida)

```lean
theorem cutoff_response_equals_site (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (frequency : ℝ) (N : ℕ) :
    gibbsResponse (towerW P N) (cutoffFrequency frequency N)=gibbsResponse (siteW q) frequency := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_modular_limit` (proof elided · prova elidida)

```lean
theorem cutoff_modular_limit (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (frequency : ℝ) (N : ℕ) :
    Tendsto (fun t => modularIncrement (towerW P N)
      (gibbsWeights (towerW P N) (cutoffParameter frequency t N))/t^2) (𝓝[<] 0)
      (𝓝 (-frequency^2*modularVariance (siteW q))) := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_entropy_limit` (proof elided · prova elidida)

```lean
theorem cutoff_entropy_limit (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (frequency : ℝ) (N : ℕ) :
    Tendsto (fun t => (finiteEntropy (gibbsWeights (towerW P N) (cutoffParameter frequency t N))-
      finiteEntropy (towerW P N))/t^2) (𝓝[<] 0) (𝓝 (-frequency^2*modularVariance (siteW q))) := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_relative_entropy_limit` (proof elided · prova elidida)

```lean
theorem cutoff_relative_entropy_limit (P : SiteProfile) (frequency : ℝ) (N : ℕ) :
    Tendsto (fun t => diagonalRelativeEntropy
      (gibbsWeights (towerW P N) (cutoffParameter frequency t N)) (towerW P N)/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_state_entropy_limit` (proof elided · prova elidida)

```lean
theorem cutoff_state_entropy_limit (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (frequency : ℝ) (N : ℕ) :
    Tendsto (fun t => (finiteEntropy (towerGibbsReadWeights P N (cutoffParameter frequency t N))-
      finiteEntropy (towerW P N))/t^2) (𝓝[<] 0) (𝓝 (-frequency^2*modularVariance (siteW q))) := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_local_state_continuous` (proof elided · prova elidida)

```lean
theorem thermal_local_state_continuous (P : SiteProfile) (L : ℕ) (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    Continuous (fun s => towerGibbsState P L s (towerPi P a)) := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_local_state_returns_reference` (proof elided · prova elidida)

```lean
theorem cutoff_local_state_returns_reference (P : SiteProfile) (L : ℕ)
    (a : Matrix (chainIdx L) (chainIdx L) ℂ) (frequency t : ℝ) :
    Tendsto (fun N : ℕ => towerGibbsState P N (cutoffParameter frequency t N) (towerPi P a))
      atTop (𝓝 (omegaState P (towerPi P a))) := …
```

### `TGLExt.ThermalLimitControls` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ThermalLimitControls.lean)

**def** `ChatgptAudit.Thermal025.halfThermalReference`

```lean
def halfThermalReference : SiteProfile where
  w _ := 1/2
  pos _ := by norm_num
  lt_one _ := by norm_num
```

**def** `ChatgptAudit.Thermal025.thirdThermalReference`

```lean
def thirdThermalReference : SiteProfile where
  w _ := 1/3
  pos _ := by norm_num
  lt_one _ := by norm_num
```

**theorem** `ChatgptAudit.Thermal025.half_site_equal` (proof elided · prova elidida)

```lean
theorem half_site_equal : ∀ i j : Fin 2, siteW (1/2) i=siteW (1/2) j := …
```

**theorem** `ChatgptAudit.Thermal025.half_gibbs_affinity` (proof elided · prova elidida)

```lean
theorem half_gibbs_affinity (s : ℝ) : gibbsAffinity (siteW (1/2)) s=1 := …
```

**theorem** `ChatgptAudit.Thermal025.half_thermal_vectors_fixed` (proof elided · prova elidida)

```lean
theorem half_thermal_vectors_fixed (N : ℕ) (s : ℝ) :
    towerGibbsVector halfThermalReference N s=hOmega halfThermalReference := …
```

**theorem** `ChatgptAudit.Thermal025.half_thermal_variance_zero` (proof elided · prova elidida)

```lean
theorem half_thermal_variance_zero (N : ℕ) : modularVariance (towerW halfThermalReference N)=0 := …
```

**theorem** `ChatgptAudit.Thermal025.third_thermal_vectors_not_cauchy` (proof elided · prova elidida)

```lean
theorem third_thermal_vectors_not_cauchy (s : ℝ) (hs : s≠0) :
    ¬CauchySeq (fun N : ℕ => towerGibbsVector thirdThermalReference N s) := …
```

**theorem** `ChatgptAudit.Thermal025.third_thermal_coupling_unbounded` (proof elided · prova elidida)

```lean
theorem third_thermal_coupling_unbounded :
    Tendsto (fun N : ℕ => gibbsCoupling (towerW thirdThermalReference N)) atTop atTop := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_heat_matching` (proof elided · prova elidida)

```lean
theorem cutoff_heat_matching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (S : EquilibriumScreenData U g Gamma x d) (gInv : TensorField4) (w : CovectorField4)
    (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (N : ℕ) (rate : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => covectorStressField g gInv w (gibbsCoupling (siteW q)) y i j) U)
    (hn : tensorQuad (g x) d=0) :
    Tendsto (fun t => microscopicHeatError
      (quadraticGibbsCurve (towerW P N) (towerW_pos P N) (towerW_sum P N)
        (cutoffFrequency (covectorRead (w x) d) N)) rate
      (constructedHeat S (covectorStressField g gInv w (gibbsCoupling (siteW q))) rate hU hg hT) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_area_matching_iff_ricci` (proof elided · prova elidida)

```lean
theorem cutoff_area_matching_iff_ricci
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (S : EquilibriumScreenData U g Gamma x d) (gInv : TensorField4) (w : CovectorField4)
    (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (N : ℕ) (eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j=Gamma x j k i) (hn : tensorQuad (g x) d=0) :
    Tendsto (fun t => microscopicAreaError
      (quadraticGibbsCurve (towerW P N) (towerW_pos P N) (towerW_sum P N)
        (cutoffFrequency (covectorRead (w x) d) N)) eta
      (inducedArea g S.curve S.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) ↔
      eta*tensorQuad (coordinateRicci Gamma x) d=
        2*Real.pi*tensorQuad (covectorStressField g gInv w (gibbsCoupling (siteW q)) x) d := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_flat_heat_matching` (proof elided · prova elidida)

```lean
theorem cutoff_flat_heat_matching (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (N : ℕ) :
    Tendsto (fun t => microscopicHeatError
      (quadraticGibbsCurve (towerW P N) (towerW_pos P N) (towerW_sum P N)
        (cutoffFrequency (covectorRead (constantTimeCovector 0) horizonControlDirection) N))
      1 (constructedHeat flatConstructedScreen (gibbsFlatMatter (siteW q)) 1 isOpen_univ
        (frame_metric_smooth univ flatSolder flat_solder_smooth)
        (fun i j => (gibbs_flat_matter_smooth (siteW q) i j).differentiableOn (by simp))) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal025.cutoff_flat_area_not_matching` (proof elided · prova elidida)

```lean
theorem cutoff_flat_area_not_matching (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q)
    (hq : q≠1/2) (N : ℕ) (eta : ℝ) :
    ¬Tendsto (fun t => microscopicAreaError
      (quadraticGibbsCurve (towerW P N) (towerW_pos P N) (towerW_sum P N)
        (cutoffFrequency (covectorRead (constantTimeCovector 0) horizonControlDirection) N))
      eta (inducedArea (frameMetricField flatSolder) flatConstructedScreen.curve
        flatConstructedScreen.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

### `TGLExt.TomitaAdjoint` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TomitaAdjoint.lean)

**def** `ChatgptAudit.tomitaAdjointDomain`

> Domínio do adjunto antilinear: Jy pertence ao domínio da parte positiva.

```lean
def tomitaAdjointDomain (P : SiteProfile) : Submodule ℂ (TowerHilbert P) :=
  (closedModulatorCandidate P).domain.comap (towerJequiv P).toLinearEquiv.toLinearMap
```

**def** `ChatgptAudit.adjointJInput`

```lean
def adjointJInput (P : SiteProfile) :
    tomitaAdjointDomain P →ₛₗ[starRingEnd ℂ] (closedModulatorCandidate P).domain :=
  ((towerJequiv P).toLinearEquiv.toLinearMap.domRestrict (tomitaAdjointDomain P)).codRestrict
    (closedModulatorCandidate P).domain (fun y => y.property)
```

**def** `ChatgptAudit.closedTomitaAdjoint`

```lean
def closedTomitaAdjoint (P : SiteProfile) :
    TowerHilbert P →ₛₗ.[starRingEnd ℂ] TowerHilbert P where
  domain := tomitaAdjointDomain P
  toFun := (closedModulatorCandidate P).toFun.comp (adjointJInput P)
```

**theorem** `ChatgptAudit.adjointJInput_coe` (proof elided · prova elidida)

```lean
theorem adjointJInput_coe (y : tomitaAdjointDomain P) :
    (adjointJInput P y : TowerHilbert P) = towerJ P (y : TowerHilbert P) := …
```

**theorem** `ChatgptAudit.tomita_pairing_with_J` (proof elided · prova elidida)

```lean
theorem tomita_pairing_with_J (x : closedTomitaDomain P) (y : TowerHilbert P) :
    inner ℂ (closedTomita P x) y =
      inner ℂ (towerJ P y) (closedModulatorCandidate P x) := …
```

**theorem** `ChatgptAudit.tomita_adjoint_pairing` (proof elided · prova elidida)

> Convenção do adjunto antilinear: <Sx,y> = <S†y,x>.

```lean
theorem tomita_adjoint_pairing (x : closedTomitaDomain P) (y : tomitaAdjointDomain P) :
    inner ℂ (closedTomita P x) (y : TowerHilbert P) =
      inner ℂ (closedTomitaAdjoint P y) (x : TowerHilbert P) := …
```

**theorem** `ChatgptAudit.tomita_adjoint_maximal` (proof elided · prova elidida)

> Maximalidade: todo par que satisfaz a identidade do adjunto entra no domínio definido.

```lean
theorem tomita_adjoint_maximal {y z : TowerHilbert P}
    (h : ∀ x : closedTomitaDomain P,
      inner ℂ (closedTomita P x) y = inner ℂ z (x : TowerHilbert P)) :
    ∃ hy : y ∈ tomitaAdjointDomain P, closedTomitaAdjoint P ⟨y, hy⟩ = z := …
```

**theorem** `ChatgptAudit.tomita_adjoint_domain_iff` (proof elided · prova elidida)

```lean
theorem tomita_adjoint_domain_iff (y : TowerHilbert P) :
    y ∈ tomitaAdjointDomain P ↔ ∃ z : TowerHilbert P,
      ∀ x : closedTomitaDomain P,
        inner ℂ (closedTomita P x) y = inner ℂ z (x : TowerHilbert P) := …
```

**theorem** `ChatgptAudit.tomita_composition_domain` (proof elided · prova elidida)

```lean
theorem tomita_composition_domain (x : closedTomitaDomain P) :
    closedTomita P x ∈ tomitaAdjointDomain P ↔
      closedModulatorCandidate P x ∈ (closedModulatorCandidate P).domain := …
```

**theorem** `ChatgptAudit.square_tomita_mem_adjoint` (proof elided · prova elidida)

```lean
theorem square_tomita_mem_adjoint (x : modularSquareDomain P) :
    closedTomita P (squareInput P x) ∈ tomitaAdjointDomain P := …
```

**theorem** `ChatgptAudit.tomita_adjoint_comp_is_delta` (proof elided · prova elidida)

> S†S=Δ como valores, no domínio da composição provado acima.

```lean
theorem tomita_adjoint_comp_is_delta (x : modularSquareDomain P) :
    closedTomitaAdjoint P ⟨closedTomita P (squareInput P x), square_tomita_mem_adjoint x⟩ =
      towerDeltaClosed P x := …
```

**theorem** `ChatgptAudit.delta_quadratic_is_tomita_norm` (proof elided · prova elidida)

```lean
theorem delta_quadratic_is_tomita_norm (x : modularSquareDomain P) :
    (inner ℂ (x : TowerHilbert P) (towerDeltaClosed P x)).re =
      ‖closedTomita P (squareInput P x)‖ ^ 2 := …
```

### `TGLExt.TomitaClosability` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TomitaClosability.lean)

**theorem** `ChatgptAudit.tomita_pairing` (proof elided · prova elidida)

> Identidade de dualidade com a direita limitada da torre.

```lean
theorem tomita_pairing
    {A : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hA : A ∈ theFactorObject P) {N : ℕ}
    (b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    inner ℂ ((star A) (hOmega P)) (rTowerPi P b (hOmega P)) =
      inner ℂ ((star (rTowerPi P b)) (hOmega P)) (A (hOmega P)) := …
```

**theorem** `ChatgptAudit.tomita_sequential_closability` (proof elided · prova elidida)

> Critério sequencial de fechabilidade no completamento genuíno.
>     Não pressupõe TakesakiInput nem CommutationInput.

```lean
theorem tomita_sequential_closability
    (A : ℕ → TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : ∀ n, A n ∈ theFactorObject P)
    (y : TowerHilbert P)
    (hzero : Tendsto (fun n => A n (hOmega P)) atTop (𝓝 0))
    (hy : Tendsto (fun n => (star (A n)) (hOmega P)) atTop (𝓝 y)) :
    y = 0 := …
```

**theorem** `ChatgptAudit.tomita_well_defined` (proof elided · prova elidida)

> A regra AΩ ↦ A*Ω é bem definida pela separância já provada.

```lean
theorem tomita_well_defined
    {A B : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hA : A ∈ theFactorObject P) (hB : B ∈ theFactorObject P)
    (h : A (hOmega P) = B (hOmega P)) :
    (star A) (hOmega P) = (star B) (hOmega P) := …
```

**def** `ChatgptAudit.tomitaGraph`

> Gráfico do operador antilinear AΩ ↦ A*Ω no domínio MΩ.

```lean
def tomitaGraph (P : SiteProfile) : Set (TowerHilbert P × TowerHilbert P) :=
  {p | ∃ A : TowerHilbert P →L[ℂ] TowerHilbert P,
    A ∈ theFactorObject P ∧ p = (A (hOmega P), (star A) (hOmega P))}
```

**theorem** `ChatgptAudit.local_tomita_graph` (proof elided · prova elidida)

> Ponte explícita ao operador S no andar: o adjunto matricial vive neste gráfico.

```lean
theorem local_tomita_graph {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (((tof P N a : TowerPre P) : TowerHilbert P),
      ((tof P N (Matrix.conjTranspose a) : TowerPre P) : TowerHilbert P)) ∈ tomitaGraph P := …
```

**theorem** `ChatgptAudit.closure_graph_pairing` (proof elided · prova elidida)

> A identidade de dualidade sobrevive ao fecho topológico do gráfico.

```lean
theorem closure_graph_pairing
    {p : TowerHilbert P × TowerHilbert P}
    (hp : p ∈ closure (tomitaGraph P)) {N : ℕ}
    (b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    inner ℂ p.2 (rTowerPi P b (hOmega P)) =
      inner ℂ ((star (rTowerPi P b)) (hOmega P)) p.1 := …
```

**theorem** `ChatgptAudit.tomita_graph_closure_vertical` (proof elided · prova elidida)

> Fechabilidade em forma topológica: o fecho não adquire fibra vertical não nula.

```lean
theorem tomita_graph_closure_vertical
    (y : TowerHilbert P) (hy : (0, y) ∈ closure (tomitaGraph P)) : y = 0 := …
```

**theorem** `ChatgptAudit.tomita_graph_closure_single_valued` (proof elided · prova elidida)

> O fecho do gráfico é univalente, inclusive fora do domínio inicial MΩ.

```lean
theorem tomita_graph_closure_single_valued
    (x y z : TowerHilbert P)
    (hy : (x, y) ∈ closure (tomitaGraph P))
    (hz : (x, z) ∈ closure (tomitaGraph P)) : y = z := …
```

**theorem** `ChatgptAudit.tomita_graph_domain_dense` (proof elided · prova elidida)

> Densidade do domínio inicial, com a definição concreta do gráfico.

```lean
theorem tomita_graph_domain_dense :
    Dense (Prod.fst '' tomitaGraph P) := …
```

