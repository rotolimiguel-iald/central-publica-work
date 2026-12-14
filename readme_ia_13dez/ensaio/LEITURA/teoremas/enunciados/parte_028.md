<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 28 of 138 · parte 28 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_027.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_029.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.NullScreenAlgebra` · v320 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NullScreenAlgebra.lean)

**def** `ChatgptAudit.screenIndex`

```lean
def screenIndex (i : Fin 2) : Fin 4 := if i=0 then 2 else 3
```

**def** `ChatgptAudit.screenBlock`

```lean
def screenBlock (A : Tensor4) : ScreenMatrix := A.submatrix screenIndex screenIndex
```

**def** `ChatgptAudit.screenColumns`

```lean
def screenColumns (F : Tensor4) : ScreenVectors := F.submatrix id screenIndex
```

**def** `ChatgptAudit.nullScreenGram`

```lean
def nullScreenGram (h : ScreenMatrix) : Tensor4 :=
  !![0,-1,0,0; -1,0,0,0; 0,0,h 0 0,h 0 1; 0,0,h 1 0,h 1 1]
```

**def** `ChatgptAudit.inNullFrame`

```lean
def inNullFrame (D B F : Tensor4) : Tensor4 := D*B*F
```

**theorem** `ChatgptAudit.null_gram_screen_block` (proof elided · prova elidida)

```lean
theorem null_gram_screen_block (h : ScreenMatrix) :
    screenBlock (nullScreenGram h)=h := …
```

**theorem** `ChatgptAudit.screen_gram_in_frame` (proof elided · prova elidida)

```lean
theorem screen_gram_in_frame (g F : Tensor4) :
    screenGram g (screenColumns F)=screenBlock (Fᵀ*g*F) := …
```

**theorem** `ChatgptAudit.null_screen_variation_block` (proof elided · prova elidida)

```lean
theorem null_screen_variation_block (h : ScreenMatrix) (b : Tensor4) :
    screenBlock (bᵀ*nullScreenGram h+nullScreenGram h*b)=
      (screenBlock b)ᵀ*h+h*screenBlock b := …
```

**theorem** `ChatgptAudit.null_frame_trace` (proof elided · prova elidida)

```lean
theorem null_frame_trace (D B F : Tensor4) (hFD : F*D=1) :
    Matrix.trace (inNullFrame D B F)=Matrix.trace B := …
```

**theorem** `ChatgptAudit.null_frame_first_diagonal` (proof elided · prova elidida)

```lean
theorem null_frame_first_diagonal (D B F : Tensor4)
    (hk : ∀ a, (B*F) a 0=0) : inNullFrame D B F 0 0=0 := …
```

**theorem** `ChatgptAudit.null_frame_metric_product` (proof elided · prova elidida)

```lean
theorem null_frame_metric_product (g D B F : Tensor4) (hFD : F*D=1) :
    (Fᵀ*g*F)*inNullFrame D B F=Fᵀ*g*B*F := …
```

**theorem** `ChatgptAudit.null_frame_second_diagonal` (proof elided · prova elidida)

```lean
theorem null_frame_second_diagonal (g D B F : Tensor4) (h : ScreenMatrix)
    (hFD : F*D=1) (hgram : Fᵀ*g*F=nullScreenGram h)
    (hn : (Fᵀ*g*B*F) 0 1=0) : inNullFrame D B F 1 1=0 := …
```

**theorem** `ChatgptAudit.ambient_expansion_is_screen_trace` (proof elided · prova elidida)

```lean
theorem ambient_expansion_is_screen_trace (g D B F : Tensor4) (h : ScreenMatrix)
    (hFD : F*D=1) (hgram : Fᵀ*g*F=nullScreenGram h)
    (hk : ∀ a, (B*F) a 0=0) (hn : (Fᵀ*g*B*F) 0 1=0) :
    Matrix.trace B=Matrix.trace (screenBlock (inNullFrame D B F)) := …
```

**theorem** `ChatgptAudit.frame_metric_variation` (proof elided · prova elidida)

```lean
theorem frame_metric_variation (g D B F : Tensor4) (hFD : F*D=1) :
    Fᵀ*(Bᵀ*g+g*B)*F=
      (inNullFrame D B F)ᵀ*(Fᵀ*g*F)+(Fᵀ*g*F)*inNullFrame D B F := …
```

**theorem** `ChatgptAudit.screen_metric_variation` (proof elided · prova elidida)

```lean
theorem screen_metric_variation (g D B F : Tensor4) (h : ScreenMatrix)
    (hFD : F*D=1) (hgram : Fᵀ*g*F=nullScreenGram h) :
    (screenColumns F)ᵀ*(Bᵀ*g+g*B)*screenColumns F=
      (screenBlock (inNullFrame D B F))ᵀ*h+h*screenBlock (inNullFrame D B F) := …
```

### `TGLExt.NullSeedWithJet` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NullSeedWithJet.lean)

**theorem** `ChatgptAudit.Flow019.null_companion_of_frame` (proof elided · prova elidida)

```lean
theorem null_companion_of_frame (g : Tensor4) (v : Coordinate4)
    (F : Screen013.NormalizedNullFrame g v) :
    ∃ n : Coordinate4, tensorQuad g n=0 ∧ tensorPair g v n= -1 := …
```

**theorem** `ChatgptAudit.Flow019.null_seed_with_companion` (proof elided · prova elidida)

```lean
theorem null_seed_with_companion (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (hg : SmoothMatrixOn U g)
    (hm : MetricCompatibleOn U g Gamma) (hgs : ∀ x∈U, (g x)ᵀ=g x)
    (n : VectorField4) (hns : SmoothVectorOn U n)
    (hnn : ∀ x∈U, tensorQuad (g x) (n x)=0)
    (p v : Coordinate4) (hp : p∈U) (hnv : tensorQuad (g p) v=0)
    (hpair : tensorPair (g p) v (n p)≠0) :
    ∃ D : Set Coordinate4, IsOpen D ∧ D⊆U ∧ p∈D ∧
      ∃ W : VectorField4, SmoothVectorOn D W ∧ W p=v ∧
        (∀ x∈D, tensorQuad (g x) (W x)=0) ∧
        HasFDerivAt W (connectionInitialJet Gamma p v) p ∧
        covariantVectorGradient Gamma W p=0 := …
```

**theorem** `ChatgptAudit.Flow019.local_null_seed_with_zero_covariant_jet` (proof elided · prova elidida)

```lean
theorem local_null_seed_with_zero_covariant_jet (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0)
    (hn : tensorQuad (frameMetricField A p) v=0) :
    ∃ D : Set Coordinate4, IsOpen D ∧ D⊆U ∧ p∈D ∧
      ∃ W : VectorField4, SmoothVectorOn D W ∧ W p=v ∧
        (∀ x∈D, tensorQuad (frameMetricField A x) (W x)=0) ∧
        HasFDerivAt W (connectionInitialJet (frameLeviCivita A B) p v) p ∧
        covariantVectorGradient (frameLeviCivita A B) W p=0 := …
```

### `TGLExt.Order007Bridges` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Order007Bridges.lean)

**theorem** `ChatgptAudit.periodic_expectation_unique` (proof elided · prova elidida)

```lean
theorem periodic_expectation_unique (T : ℝ) (hT : 0<T) (hp : LocalPhasePeriod P T)
    (F : ExpectationInput P) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) : (periodicExpectationInput P T hT hp).E x=F.E x := …
```

**theorem** `ChatgptAudit.periodic_expectation_local` (proof elided · prova elidida)

```lean
theorem periodic_expectation_local (T : ℝ) (hT : 0<T) (hp : LocalPhasePeriod P T)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (periodicExpectationInput P T hT hp).E (towerPi P a)=towerPi P (specExpect (towerW P N) a) := …
```

**theorem** `ChatgptAudit.boost4_is_canonical_generator` (proof elided · prova elidida)

```lean
theorem boost4_is_canonical_generator (s : ℝ) :
    boost4 s = 1 + Real.sinh s • K1 + (Real.cosh s-1) • (K1*K1) := …
```

**theorem** `ChatgptAudit.boost4_is_canonical_block` (proof elided · prova elidida)

```lean
theorem boost4_is_canonical_block (s : ℝ) (i j : Fin 2) :
    boost4 s (Fin.castLE (by decide : 2≤4) i) (Fin.castLE (by decide : 2≤4) j)=
      TGLExt.boost s i j := …
```

**theorem** `ChatgptAudit.tower_modular_cannot_intertwine_nonzero_boost` (proof elided · prova elidida)

```lean
theorem tower_modular_cannot_intertwine_nonzero_boost (t s : ℝ)
    (F : (Fin 4 → ℝ) →ₗ[ℝ] TowerHilbert P) (hF : Function.Injective F)
    (hintertwine : ∀ v, modularFlow P t (F v)=F ((boost4 s).mulVec v)) : s=0 := …
```

### `TGLExt.PastContinuousExtension` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PastContinuousExtension.lean)

**def** `ChatgptAudit.Flow020.pastClamp`

```lean
def pastClamp (a t : ℝ) : ℝ := max a (min t 0)
```

**theorem** `ChatgptAudit.Flow020.past_clamp_continuous` (proof elided · prova elidida)

```lean
theorem past_clamp_continuous (a : ℝ) : Continuous (pastClamp a) := …
```

**theorem** `ChatgptAudit.Flow020.past_clamp_mem` (proof elided · prova elidida)

```lean
theorem past_clamp_mem (a : ℝ) (ha : a≤0) (t : ℝ) : pastClamp a t∈Icc a 0 := …
```

**theorem** `ChatgptAudit.Flow020.past_clamp_fixes` (proof elided · prova elidida)

```lean
theorem past_clamp_fixes (a t : ℝ) (ht : t∈Icc a 0) : pastClamp a t=t := …
```

**structure** `ChatgptAudit.Flow020.PastContinuousExtension`

```lean
structure PastContinuousExtension (f : ℝ → ℝ) where
  value : ℝ → ℝ
  continuous : Continuous value
  at_zero : value 0=f 0
  matches_past : value =ᶠ[𝓝[<] 0] f
```

**def** `ChatgptAudit.Flow020.pastContinuousExtension`

```lean
def pastContinuousExtension (f : ℝ → ℝ) (hf0 : ContinuousAt f 0)
    (hf : ∀ᶠ t in 𝓝[<] (0:ℝ), ContinuousAt f t) : PastContinuousExtension f := …
```

**def** `ChatgptAudit.Flow020.pastIntegral`

```lean
def pastIntegral {f : ℝ → ℝ} (E : PastContinuousExtension f) (t : ℝ) : ℝ :=
  ∫ s in (0:ℝ)..t, E.value s
```

**theorem** `ChatgptAudit.Flow020.past_integral_derivative` (proof elided · prova elidida)

```lean
theorem past_integral_derivative {f : ℝ → ℝ} (E : PastContinuousExtension f) (t : ℝ) :
    HasDerivAt (pastIntegral E) (E.value t) t := …
```

**theorem** `ChatgptAudit.Flow020.past_integral_continuous` (proof elided · prova elidida)

```lean
theorem past_integral_continuous {f : ℝ → ℝ} (E : PastContinuousExtension f) :
    Continuous (pastIntegral E) := …
```

**theorem** `ChatgptAudit.Flow020.past_integral_zero` (proof elided · prova elidida)

```lean
theorem past_integral_zero {f : ℝ → ℝ} (E : PastContinuousExtension f) :
    pastIntegral E 0=0 := …
```

**theorem** `ChatgptAudit.Flow020.past_integral_initial_derivative` (proof elided · prova elidida)

```lean
theorem past_integral_initial_derivative {f : ℝ → ℝ} (E : PastContinuousExtension f) :
    HasDerivAt (pastIntegral E) (f 0) 0 := …
```

**theorem** `ChatgptAudit.Flow020.past_integral_matches_flux` (proof elided · prova elidida)

```lean
theorem past_integral_matches_flux {f : ℝ → ℝ} (E : PastContinuousExtension f) :
    ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt (pastIntegral E) (f t) t := …
```

### `TGLExt.PeriodAverageOperator` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PeriodAverageOperator.lean)

**theorem** `ChatgptAudit.modularFlow_continuous_apply` (proof elided · prova elidida)

```lean
theorem modularFlow_continuous_apply (f : ℝ → TowerHilbert P) (hf : Continuous f) :
    Continuous (fun t => modularFlow P t (f t)) := …
```

**theorem** `ChatgptAudit.modular_orbit_continuous` (proof elided · prova elidida)

```lean
theorem modular_orbit_continuous (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (v : TowerHilbert P) : Continuous (fun t : ℝ => modularConjugation P t x v) := …
```

**theorem** `ChatgptAudit.modular_orbit_bound` (proof elided · prova elidida)

```lean
theorem modular_orbit_bound (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (v : TowerHilbert P) (t : ℝ) : ‖modularConjugation P t x v‖ ≤ ‖x‖*‖v‖ := …
```

**def** `ChatgptAudit.periodAverageVector`

```lean
def periodAverageVector (P : SiteProfile) (T : ℝ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (v : TowerHilbert P) : TowerHilbert P :=
  T⁻¹ • ∫ t in (0:ℝ)..T, modularConjugation P t x v
```

**theorem** `ChatgptAudit.average_vector_add` (proof elided · prova elidida)

```lean
theorem average_vector_add (T : ℝ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (v w : TowerHilbert P) :
    periodAverageVector P T x (v+w) = periodAverageVector P T x v + periodAverageVector P T x w := …
```

**theorem** `ChatgptAudit.average_vector_smul` (proof elided · prova elidida)

```lean
theorem average_vector_smul (T : ℝ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (c : ℂ) (v : TowerHilbert P) :
    periodAverageVector P T x (c•v) = c•periodAverageVector P T x v := …
```

**theorem** `ChatgptAudit.average_vector_bound` (proof elided · prova elidida)

```lean
theorem average_vector_bound (T : ℝ) (hT : 0<T)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (v : TowerHilbert P) :
    ‖periodAverageVector P T x v‖ ≤ ‖x‖*‖v‖ := …
```

**def** `ChatgptAudit.periodAverage`

```lean
def periodAverage (P : SiteProfile) (T : ℝ) (hT : 0<T)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  ({ toFun := periodAverageVector P T x
     map_add' := average_vector_add T x
     map_smul' := fun c v => average_vector_smul T x c v } :
    TowerHilbert P →ₗ[ℂ] TowerHilbert P).mkContinuous ‖x‖ (average_vector_bound T hT x)
```

**theorem** `ChatgptAudit.period_average_operator` (proof elided · prova elidida)

```lean
theorem period_average_operator (T : ℝ) (hT : 0<T)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    (∀ v, periodAverage P T hT x v = T⁻¹ • ∫ t in (0:ℝ)..T, modularConjugation P t x v) ∧
      ‖periodAverage P T hT x‖ ≤ ‖x‖ := …
```

**theorem** `ChatgptAudit.period_average_commutes` (proof elided · prova elidida)

```lean
theorem period_average_commutes (T : ℝ) (hT : 0<T)
    (x y : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hc : ∀ t, y * modularConjugation P t x = modularConjugation P t x * y) :
    y * periodAverage P T hT x = periodAverage P T hT x * y := …
```

**theorem** `ChatgptAudit.period_average_mem_factor` (proof elided · prova elidida)

```lean
theorem period_average_mem_factor (T : ℝ) (hT : 0<T)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P) :
    periodAverage P T hT x ∈ theFactorObject P := …
```

### `TGLExt.PeriodAveragePrefix` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PeriodAveragePrefix.lean)

**def** `ChatgptAudit.LocalPhasePeriod`

```lean
def LocalPhasePeriod (P : SiteProfile) (T : ℝ) : Prop :=
  ∀ N (i j : chainIdx N),
    modularPhase T (Real.log (towerW P N i)-Real.log (towerW P N j)) = 1
```

**theorem** `ChatgptAudit.lattice_local_phase_period` (proof elided · prova elidida)

```lean
theorem lattice_local_phase_period {r : ℝ} (hr : r ≠ 0) (h : SiteLogLattice P r) :
    LocalPhasePeriod P (2*Real.pi/|r|) := …
```

**theorem** `ChatgptAudit.integral_modularPhase` (proof elided · prova elidida)

```lean
theorem integral_modularPhase (T r : ℝ) (hp : modularPhase T r = 1) :
    (∫ t in (0:ℝ)..T, modularPhase t r) = if r=0 then (T:ℂ) else 0 := …
```

**def** `ChatgptAudit.matrixEntryCLM`

```lean
def matrixEntryCLM (N : ℕ) (i j : chainIdx N) :
    Matrix (chainIdx N) (chainIdx N) ℂ →L[ℂ] ℂ :=
  (ContinuousLinearMap.proj j : (chainIdx N → ℂ) →L[ℂ] ℂ).comp
    (ContinuousLinearMap.proj i : (chainIdx N → chainIdx N → ℂ) →L[ℂ] (chainIdx N → ℂ))
```

**theorem** `ChatgptAudit.integral_flowLevel` (proof elided · prova elidida)

```lean
theorem integral_flowLevel (T : ℝ) (hp : LocalPhasePeriod P T) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (∫ t in (0:ℝ)..T, flowLevel P t N a) = T • specExpect (towerW P N) a := …
```

**def** `ChatgptAudit.levelEmbeddingCLM`

```lean
def levelEmbeddingCLM (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ →L[ℂ] TowerHilbert P :=
  { toLinearMap := levelEmbedding P N
    cont := (levelEmbedding P N).continuous_of_finiteDimensional }
```

**theorem** `ChatgptAudit.integral_modularFlow_local` (proof elided · prova elidida)

```lean
theorem integral_modularFlow_local (T : ℝ) (hp : LocalPhasePeriod P T) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (∫ t in (0:ℝ)..T, modularFlow P t (levelEmbedding P N a)) =
      T • levelEmbedding P N (specExpect (towerW P N) a) := …
```

**theorem** `ChatgptAudit.period_average_prefix` (proof elided · prova elidida)

```lean
theorem period_average_prefix (T : ℝ) (hT : 0<T) (hp : LocalPhasePeriod P T)
    (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P N (periodAverage P T hT x) =
      towerPi P (specExpect (towerW P N) (expectationMatrix P N x)) := …
```

### `TGLExt.PeriodicBorchersObstruction` · v320 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PeriodicBorchersObstruction.lean)

**theorem** `ChatgptAudit.contraction_invariant_continuous_constant` (proof elided · prova elidida)

```lean
theorem contraction_invariant_continuous_constant {X : Type*} [TopologicalSpace X] [T2Space X]
    (f : ℝ → X) (hf : ContinuousAt f 0) {c : ℝ} (hc0 : 0≤c) (hc1 : c<1)
    (hinv : ∀ a, f (c*a)=f a) (a : ℝ) : f a=f 0 := …
```

**theorem** `ChatgptAudit.periodic_borchers_trivial` (proof elided · prova elidida)

```lean
theorem periodic_borchers_trivial (T : ℝ) (hT : 0<T)
    (hperiod : modularFlow P T=id)
    (V : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hcont : ∀ v, ContinuousAt (fun a => V a v) 0) (hzero : V 0=1)
    (hborchers : ∀ t a, modularConjugation P t (V a)=V (Real.exp (-2*Real.pi*t)*a)) :
    ∀ a, V a=1 := …
```

### `TGLExt.PeriodicCentralizerExpectation` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PeriodicCentralizerExpectation.lean)

**theorem** `ChatgptAudit.period_average_into` (proof elided · prova elidida)

```lean
theorem period_average_into (T : ℝ) (hT : 0<T) (hp : LocalPhasePeriod P T)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P) :
    periodAverage P T hT x ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.period_average_fixes` (proof elided · prova elidida)

```lean
theorem period_average_fixes (T : ℝ) (hT : 0<T) (hp : LocalPhasePeriod P T)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ omegaCentralizer P) :
    periodAverage P T hT x = x := …
```

**theorem** `ChatgptAudit.period_average_ortho` (proof elided · prova elidida)

```lean
theorem period_average_ortho (T : ℝ) (hT : 0<T) (hp : LocalPhasePeriod P T)
    (x b : TowerHilbert P →L[ℂ] TowerHilbert P) (hb : b ∈ omegaCentralizer P) :
    omegaState P (star b*(x-periodAverage P T hT x)) = 0 := …
```

**def** `ChatgptAudit.periodicExpectationInput`

```lean
def periodicExpectationInput (P : SiteProfile) (T : ℝ) (hT : 0<T)
    (hp : LocalPhasePeriod P T) : ExpectationInput P where
  E := periodAverage P T hT
  into := period_average_into T hT hp
  fixes := period_average_fixes T hT hp
  ortho := fun x _ b hb => period_average_ortho T hT hp x b hb
```

**def** `ChatgptAudit.stationaryExpectationInput`

```lean
def stationaryExpectationInput (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p)
    (hne : p ≠ 1/2) : ExpectationInput P :=
  periodicExpectationInput P (2*Real.pi/|Real.log p-Real.log (1-p)|)
    (div_pos (mul_pos (by norm_num) Real.pi_pos)
      (abs_pos.mpr (stationary_log_gap_ne_zero hp hne)))
    (lattice_local_phase_period (stationary_log_gap_ne_zero hp hne) (stationary_site_log_lattice hp))
```

**theorem** `ChatgptAudit.half_profile_has_period` (proof elided · prova elidida)

```lean
theorem half_profile_has_period (hp : ∀ n, P.w n=1/2) (T : ℝ) : LocalPhasePeriod P T := …
```

**theorem** `ChatgptAudit.periodic_half_agrees` (proof elided · prova elidida)

```lean
theorem periodic_half_agrees (hp : ∀ n, P.w n=1/2) (T : ℝ) (hT : 0<T)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P) :
    (periodicExpectationInput P T hT (half_profile_has_period hp T)).E x =
      (tracialExpectationInput P hp).E x := …
```

### `TGLExt.PlaneWaveConnection` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PlaneWaveConnection.lean)

**def** `ChatgptAudit.Wave029.waveTransverse`

```lean
def waveTransverse (a c : ℝ) (x : Coordinate4) : Coordinate4 := ![0,a*x 1,c*x 2,0]
```

**def** `ChatgptAudit.Wave029.waveConnection`

```lean
def waveConnection (a c : ℝ) (x : Coordinate4) : ConnectionMatrix4 :=
  fun i r j => waveRaised r*(waveCovector j*waveTransverse a c x i+
    waveCovector i*waveTransverse a c x j)+
    waveTransverse a c x r*waveCovector i*waveCovector j
```

**theorem** `ChatgptAudit.Wave029.wave_metric_jet` (proof elided · prova elidida)

```lean
theorem wave_metric_jet (a c : ℝ) (x : Coordinate4) (i : Fin 4) :
    tensorFieldJet (frameMetricField (waveSolder a c)) x i=
      (2*waveTransverse a c x i) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Wave029.wave_levi_civita` (proof elided · prova elidida)

```lean
theorem wave_levi_civita (a c : ℝ) :
    frameLeviCivita (waveSolder a c) (waveInverseSolder a c)=waveConnection a c := …
```

**theorem** `ChatgptAudit.Wave029.wave_connection_smooth` (proof elided · prova elidida)

```lean
theorem wave_connection_smooth (a c : ℝ) : SmoothConnectionOn univ (waveConnection a c) := …
```

**theorem** `ChatgptAudit.Wave029.wave_connection_torsion_free` (proof elided · prova elidida)

```lean
theorem wave_connection_torsion_free (a c : ℝ) (x : Coordinate4) (i j r : Fin 4) :
    waveConnection a c x i r j=waveConnection a c x j r i := …
```

**theorem** `ChatgptAudit.Wave029.wave_transverse_partial` (proof elided · prova elidida)

```lean
theorem wave_transverse_partial (a c : ℝ) (x : Coordinate4) (i j : Fin 4) :
    coordinatePartial (fun y => waveTransverse a c y j) x i=
      if i=j then (if j=1 then a else if j=2 then c else 0) else 0 := …
```

### `TGLExt.PlaneWaveCurvature` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PlaneWaveCurvature.lean)

**theorem** `ChatgptAudit.Wave029.wave_connection_linear` (proof elided · prova elidida)

```lean
theorem wave_connection_linear (a c : ℝ) (x : Coordinate4) (i r j : Fin 4) :
    waveConnection a c x i r j=
      waveConnection a c (Pi.single 1 1) i r j*x 1+
      waveConnection a c (Pi.single 2 1) i r j*x 2 := …
```

**theorem** `ChatgptAudit.Wave029.wave_connection_jet` (proof elided · prova elidida)

```lean
theorem wave_connection_jet (a c : ℝ) (x : Coordinate4) (k i : Fin 4) :
    connectionFirstJet (waveConnection a c) x k i=
      waveConnection a c (Pi.single k 1) i := …
```

**theorem** `ChatgptAudit.Wave029.wave_connection_commute` (proof elided · prova elidida)

```lean
theorem wave_connection_commute (a c : ℝ) (x : Coordinate4) (i j : Fin 4) :
    waveConnection a c x i*waveConnection a c x j=
      waveConnection a c x j*waveConnection a c x i := …
```

**theorem** `ChatgptAudit.Wave029.wave_curvature_formula` (proof elided · prova elidida)

```lean
theorem wave_curvature_formula (a c : ℝ) (x : Coordinate4) (i j : Fin 4) :
    coordinateCurvature (waveConnection a c) x i j=
      waveConnection a c (Pi.single i 1) j-waveConnection a c (Pi.single j 1) i := …
```

**theorem** `ChatgptAudit.Wave029.wave_ricci` (proof elided · prova elidida)

```lean
theorem wave_ricci (a c : ℝ) (x : Coordinate4) :
    coordinateRicci (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x=
      (a+c) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Wave029.wave_scalar_curvature` (proof elided · prova elidida)

```lean
theorem wave_scalar_curvature (a c : ℝ) (x : Coordinate4) :
    coordinateScalarCurvature (inverseFrameMetricField (waveInverseSolder a c))
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x=0 := …
```

**theorem** `ChatgptAudit.Wave029.wave_einstein` (proof elided · prova elidida)

```lean
theorem wave_einstein (a c : ℝ) (x : Coordinate4) :
    frameEinsteinTensor (waveSolder a c) (waveInverseSolder a c) x=
      (a+c) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Wave029.wave_first_curvature` (proof elided · prova elidida)

```lean
theorem wave_first_curvature (a c : ℝ) (x : Coordinate4) :
    coordinateCurvature (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x 1 0 1 0=a := …
```

**theorem** `ChatgptAudit.Wave029.wave_second_curvature` (proof elided · prova elidida)

```lean
theorem wave_second_curvature (a c : ℝ) (x : Coordinate4) :
    coordinateCurvature (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x 2 0 2 0=c := …
```

**theorem** `ChatgptAudit.Wave029.wave_curvature_nonzero` (proof elided · prova elidida)

```lean
theorem wave_curvature_nonzero (a c : ℝ) (ha : a≠0) (x : Coordinate4) :
    coordinateCurvature (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x 1 0≠0 := …
```

### `TGLExt.PlaneWaveEntropyMatching` · v320 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PlaneWaveEntropyMatching.lean)

**def** `ChatgptAudit.Wave029.waveRicciScale`

```lean
def waveRicciScale (b : SummableAmplitude) (eta : ℝ) : ℝ :=
  2*Real.pi*amplitudeCoupling b/eta
```

**def** `ChatgptAudit.Wave029.matchedLeft`

```lean
def matchedLeft (b : SummableAmplitude) (eta shear : ℝ) : ℝ := waveRicciScale b eta/2+shear
```

**def** `ChatgptAudit.Wave029.matchedRight`

```lean
def matchedRight (b : SummableAmplitude) (eta shear : ℝ) : ℝ := waveRicciScale b eta/2-shear
```

**def** `ChatgptAudit.Wave029.matchedSolder`

```lean
def matchedSolder (b : SummableAmplitude) (eta shear : ℝ) : TensorField4 :=
  waveSolder (matchedLeft b eta shear) (matchedRight b eta shear)
```

**def** `ChatgptAudit.Wave029.matchedInverseSolder`

```lean
def matchedInverseSolder (b : SummableAmplitude) (eta shear : ℝ) : TensorField4 :=
  waveInverseSolder (matchedLeft b eta shear) (matchedRight b eta shear)
```

**theorem** `ChatgptAudit.Wave029.matched_parameter_sum` (proof elided · prova elidida)

```lean
theorem matched_parameter_sum (b : SummableAmplitude) (eta shear : ℝ) :
    matchedLeft b eta shear+matchedRight b eta shear=waveRicciScale b eta := …
```

**theorem** `ChatgptAudit.Wave029.wave_ricci_quad` (proof elided · prova elidida)

```lean
theorem wave_ricci_quad (a c : ℝ) (x d : Coordinate4) :
    tensorQuad (coordinateRicci (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x) d=
      (a+c)*(covectorRead waveCovector d)^2 := …
```

**theorem** `ChatgptAudit.Wave029.wave_matter_quad` (proof elided · prova elidida)

```lean
theorem wave_matter_quad (a c coupling : ℝ) (x d : Coordinate4) :
    tensorQuad (waveMatter a c coupling x) d=coupling*(covectorRead waveCovector d)^2 := …
```

**theorem** `ChatgptAudit.Wave029.wave_area_matching_of_sum` (proof elided · prova elidida)

```lean
theorem wave_area_matching_of_sum (a c : ℝ) (b : SummableAmplitude) (eta : ℝ)
    (heta : eta≠0) (hac : a+c=waveRicciScale b eta) (x d : Coordinate4)
    (P : EquilibriumScreenData univ (frameMetricField (waveSolder a c))
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x d)
    (hn : tensorQuad (frameMetricField (waveSolder a c) x) d=0) :
    Tendsto (fun t => amplitudeAreaDefect b (covectorRead waveCovector d) eta
      (inducedArea (frameMetricField (waveSolder a c)) P.curve P.screen.vectors) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Wave029.matched_wave_area` (proof elided · prova elidida)

```lean
theorem matched_wave_area (b : SummableAmplitude) (eta shear : ℝ) (heta : eta≠0)
    (x d : Coordinate4)
    (P : EquilibriumScreenData univ (frameMetricField (matchedSolder b eta shear))
      (frameLeviCivita (matchedSolder b eta shear) (matchedInverseSolder b eta shear)) x d)
    (hn : tensorQuad (frameMetricField (matchedSolder b eta shear) x) d=0) :
    Tendsto (fun t => amplitudeAreaDefect b (covectorRead waveCovector d) eta
      (inducedArea (frameMetricField (matchedSolder b eta shear)) P.curve P.screen.vectors) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**def** `ChatgptAudit.Wave029.matchedScreen`

```lean
def matchedScreen (b : SummableAmplitude) (eta shear : ℝ) (x d : Coordinate4) (hd : d≠0)
    (hn : tensorQuad (frameMetricField (matchedSolder b eta shear) x) d=0) :
    EquilibriumScreenData univ (frameMetricField (matchedSolder b eta shear))
      (frameLeviCivita (matchedSolder b eta shear) (matchedInverseSolder b eta shear)) x d :=
  localEquilibriumScreen univ isOpen_univ _ _
    (fun y _ => wave_solder_inverse _ _ y) (fun y _ => wave_inverse_solder _ _ y)
    (wave_solder_smooth _ _) (wave_inverse_solder_smooth _ _) x d (mem_univ _) hd hn
```

**theorem** `ChatgptAudit.Wave029.matched_constructed_area` (proof elided · prova elidida)

```lean
theorem matched_constructed_area (b : SummableAmplitude) (eta shear : ℝ) (heta : eta≠0)
    (x d : Coordinate4) (hd : d≠0)
    (hn : tensorQuad (frameMetricField (matchedSolder b eta shear) x) d=0) :
    let P := …
```

**theorem** `ChatgptAudit.Wave029.wave_heat_matching` (proof elided · prova elidida)

```lean
theorem wave_heat_matching (a c : ℝ) (b : SummableAmplitude) (rate : ℝ) (x d : Coordinate4)
    (P : EquilibriumScreenData univ (frameMetricField (waveSolder a c))
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x d)
    (hn : tensorQuad (frameMetricField (waveSolder a c) x) d=0) :
    Tendsto (fun t => amplitudeHeatDefect b (covectorRead waveCovector d) rate
      (constructedHeat P (waveMatter a c (amplitudeCoupling b)) rate isOpen_univ
        (frame_metric_smooth univ _ (wave_solder_smooth a c))
        (fun i j => (wave_matter_smooth a c (amplitudeCoupling b) i j).differentiableOn (by simp))) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Wave029.matched_wave_einstein` (proof elided · prova elidida)

```lean
theorem matched_wave_einstein (b : SummableAmplitude) (eta shear : ℝ) (x : Coordinate4) :
    frameEinsteinTensor (matchedSolder b eta shear) (matchedInverseSolder b eta shear) x=
      (2*Real.pi/eta) • frameCovectorStress (matchedSolder b eta shear)
        (matchedInverseSolder b eta shear) waveCovectorField (amplitudeCoupling b) x := …
```

**theorem** `ChatgptAudit.Wave029.matched_wave_einstein_from_area` (proof elided · prova elidida)

```lean
theorem matched_wave_einstein_from_area (b : SummableAmplitude) (eta shear : ℝ) (heta : eta≠0) :
    ∃ cosmological : ℝ, ∀ x∈(univ : Set Coordinate4),
      frameEinsteinTensor (matchedSolder b eta shear) (matchedInverseSolder b eta shear) x+
        cosmological • frameMetricField (matchedSolder b eta shear) x=
      (2*Real.pi/eta) • frameCovectorStress (matchedSolder b eta shear)
        (matchedInverseSolder b eta shear) waveCovectorField (amplitudeCoupling b) x := …
```

**theorem** `ChatgptAudit.Wave029.wave_read_entropy_joint` (proof elided · prova elidida)

```lean
theorem wave_read_entropy_joint {α : Type} {l : Filter α}
    (b : SummableAmplitude) (d : Coordinate4) (cutoff : α → ℕ) (time : α → ℝ)
    (hN : Tendsto cutoff l atTop) (ht : Tendsto time l (𝓝 0)) (hne : ∀ᶠ y in l, time y≠0) :
    Tendsto (fun y =>
      (finiteEntropy (amplitudeReadWeights b (covectorRead waveCovector d*time y) (cutoff y))-
        finiteEntropy (towerW thirdThermalReference (cutoff y)))/(time y)^2) l
      (𝓝 (amplitudeResponse b (covectorRead waveCovector d))) := …
```

**theorem** `ChatgptAudit.Wave029.matched_read_area_joint` (proof elided · prova elidida)

```lean
theorem matched_read_area_joint {α : Type} {l : Filter α}
    (b : SummableAmplitude) (eta shear : ℝ) (heta : eta≠0) (x d : Coordinate4)
    (P : EquilibriumScreenData univ (frameMetricField (matchedSolder b eta shear))
      (frameLeviCivita (matchedSolder b eta shear) (matchedInverseSolder b eta shear)) x d)
    (hn : tensorQuad (frameMetricField (matchedSolder b eta shear) x) d=0)
    (cutoff : α → ℕ) (time : α → ℝ) (hN : Tendsto cutoff l atTop)
    (ht : Tendsto time l (𝓝[<] 0)) :
    Tendsto (fun y =>
      (finiteEntropy (amplitudeReadWeights b (covectorRead waveCovector d*time y) (cutoff y))-
        finiteEntropy (towerW thirdThermalReference (cutoff y))-
        eta*(inducedArea (frameMetricField (matchedSolder b eta shear)) P.curve P.screen.vectors (time y)-
          inducedArea (frameMetricField (matchedSolder b eta shear)) P.curve P.screen.vectors 0))/
        (time y)^2) l (𝓝 0) := …
```

### `TGLExt.PlaneWaveMatter` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PlaneWaveMatter.lean)

**def** `ChatgptAudit.Wave029.waveCovectorField`

```lean
def waveCovectorField (_x : Coordinate4) : Coordinate4 := waveCovector
```

**def** `ChatgptAudit.Wave029.waveMatter`

```lean
def waveMatter (a c coupling : ℝ) : TensorField4 :=
  frameCovectorStress (waveSolder a c) (waveInverseSolder a c) waveCovectorField coupling
```

**theorem** `ChatgptAudit.Wave029.wave_covector_smooth` (proof elided · prova elidida)

```lean
theorem wave_covector_smooth : SmoothVectorOn univ waveCovectorField := …
```

**theorem** `ChatgptAudit.Wave029.wave_covector_closed` (proof elided · prova elidida)

```lean
theorem wave_covector_closed : ClosedCovectorOn univ waveCovectorField := …
```

**theorem** `ChatgptAudit.Wave029.wave_covector_parallel` (proof elided · prova elidida)

```lean
theorem wave_covector_parallel (a c : ℝ) (x : Coordinate4) (i : Fin 4) :
    covectorDerivative (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
      waveCovectorField x i=0 := …
```

**theorem** `ChatgptAudit.Wave029.wave_covector_wave` (proof elided · prova elidida)

```lean
theorem wave_covector_wave (a c : ℝ) :
    CovectorWaveOn univ (inverseFrameMetricField (waveInverseSolder a c))
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) waveCovectorField := …
```

**theorem** `ChatgptAudit.Wave029.wave_matter_formula` (proof elided · prova elidida)

```lean
theorem wave_matter_formula (a c coupling : ℝ) (x : Coordinate4) :
    waveMatter a c coupling x=coupling • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Wave029.wave_matter_smooth` (proof elided · prova elidida)

```lean
theorem wave_matter_smooth (a c coupling : ℝ) :
    SmoothMatrixOn univ (waveMatter a c coupling) := …
```

**theorem** `ChatgptAudit.Wave029.wave_matter_conserved` (proof elided · prova elidida)

```lean
theorem wave_matter_conserved (a c coupling : ℝ) :
    ∀ x∈(univ : Set Coordinate4), ∀ j,
      tensorFieldDivergence (inverseFrameMetricField (waveInverseSolder a c))
        (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) (waveMatter a c coupling) x j=0 := …
```

**theorem** `ChatgptAudit.Wave029.wave_matter_independent` (proof elided · prova elidida)

```lean
theorem wave_matter_independent (a c a' c' coupling : ℝ) :
    waveMatter a c coupling=waveMatter a' c' coupling := …
```

**theorem** `ChatgptAudit.Wave029.wave_matter_nonzero` (proof elided · prova elidida)

```lean
theorem wave_matter_nonzero (a c coupling : ℝ) (hc : coupling≠0) (x : Coordinate4) :
    waveMatter a c coupling x≠0 := …
```

**theorem** `ChatgptAudit.Wave029.wave_covector_potential` (proof elided · prova elidida)

```lean
theorem wave_covector_potential :
    potentialCovector (fun x : Coordinate4 => x 0+x 3)=waveCovectorField := …
```

### `TGLExt.PlaneWaveReconstructionControls` · v320 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PlaneWaveReconstructionControls.lean)

**def** `ChatgptAudit.Wave029.waveTestDirection`

```lean
def waveTestDirection : Coordinate4 := ![1,1,0,0]
```

**theorem** `ChatgptAudit.Wave029.wave_test_nonzero` (proof elided · prova elidida)

```lean
theorem wave_test_nonzero : waveTestDirection≠0 := …
```

**theorem** `ChatgptAudit.Wave029.wave_test_null` (proof elided · prova elidida)

```lean
theorem wave_test_null (a c : ℝ) :
    tensorQuad (frameMetricField (waveSolder a c) 0) waveTestDirection=0 := …
```

**theorem** `ChatgptAudit.Wave029.wave_test_frequency` (proof elided · prova elidida)

```lean
theorem wave_test_frequency : covectorRead waveCovector waveTestDirection=1 := …
```

**def** `ChatgptAudit.Wave029.waveOriginScreen`

```lean
def waveOriginScreen (a c : ℝ) :
    EquilibriumScreenData univ (frameMetricField (waveSolder a c))
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) 0 waveTestDirection :=
  localEquilibriumScreen univ isOpen_univ _ _
    (fun x _ => wave_solder_inverse a c x) (fun x _ => wave_inverse_solder a c x)
    (wave_solder_smooth a c) (wave_inverse_solder_smooth a c)
    0 waveTestDirection (mem_univ _) wave_test_nonzero (wave_test_null a c)
```

**theorem** `ChatgptAudit.Wave029.wave_origin_area_iff` (proof elided · prova elidida)

```lean
theorem wave_origin_area_iff (a c : ℝ) (b : SummableAmplitude) (eta : ℝ) :
    Tendsto (fun t => amplitudeAreaDefect b 1 eta
      (inducedArea (frameMetricField (waveSolder a c)) (waveOriginScreen a c).curve
        (waveOriginScreen a c).screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) ↔
      eta*(a+c)=2*Real.pi*amplitudeCoupling b := …
```

**theorem** `ChatgptAudit.Wave029.wave_wrong_trace_refused` (proof elided · prova elidida)

```lean
theorem wave_wrong_trace_refused (a c : ℝ) (b : SummableAmplitude) (eta : ℝ)
    (hbad : eta*(a+c)≠2*Real.pi*amplitudeCoupling b) :
    ¬Tendsto (fun t => amplitudeAreaDefect b 1 eta
      (inducedArea (frameMetricField (waveSolder a c)) (waveOriginScreen a c).curve
        (waveOriginScreen a c).screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Wave029.matched_ricci_independent` (proof elided · prova elidida)

```lean
theorem matched_ricci_independent (b : SummableAmplitude) (eta s s' : ℝ) :
    coordinateRicci (frameLeviCivita (matchedSolder b eta s) (matchedInverseSolder b eta s))=
      coordinateRicci (frameLeviCivita (matchedSolder b eta s') (matchedInverseSolder b eta s')) := …
```

**theorem** `ChatgptAudit.Wave029.matched_curvature_difference` (proof elided · prova elidida)

```lean
theorem matched_curvature_difference (b : SummableAmplitude) (eta shear : ℝ) (x : Coordinate4) :
    coordinateCurvature (frameLeviCivita (matchedSolder b eta shear) (matchedInverseSolder b eta shear)) x 1 0 1 0-
      coordinateCurvature (frameLeviCivita (matchedSolder b eta shear) (matchedInverseSolder b eta shear)) x 2 0 2 0=
      2*shear := …
```

**theorem** `ChatgptAudit.Wave029.matched_curvature_distinguishes` (proof elided · prova elidida)

```lean
theorem matched_curvature_distinguishes (b : SummableAmplitude) (eta s s' : ℝ) (hs : s≠s')
    (x : Coordinate4) :
    coordinateCurvature (frameLeviCivita (matchedSolder b eta s) (matchedInverseSolder b eta s)) x 1 0 1 0≠
      coordinateCurvature (frameLeviCivita (matchedSolder b eta s') (matchedInverseSolder b eta s')) x 1 0 1 0 := …
```

**theorem** `ChatgptAudit.Wave029.matched_metrics_agree_at_origin` (proof elided · prova elidida)

```lean
theorem matched_metrics_agree_at_origin (b : SummableAmplitude) (eta s s' : ℝ) :
    frameMetricField (matchedSolder b eta s) 0=frameMetricField (matchedSolder b eta s') 0 := …
```

**theorem** `ChatgptAudit.Wave029.zero_wave_ricci_scale` (proof elided · prova elidida)

```lean
theorem zero_wave_ricci_scale (eta : ℝ) : waveRicciScale zeroAmplitude eta=0 := …
```

**theorem** `ChatgptAudit.Wave029.zero_wave_vacuum` (proof elided · prova elidida)

```lean
theorem zero_wave_vacuum (eta shear : ℝ) (x : Coordinate4) :
    coordinateRicci (frameLeviCivita (matchedSolder zeroAmplitude eta shear)
      (matchedInverseSolder zeroAmplitude eta shear)) x=0 := …
```

**theorem** `ChatgptAudit.Wave029.zero_wave_nonflat` (proof elided · prova elidida)

```lean
theorem zero_wave_nonflat (eta shear : ℝ) (hs : shear≠0) (x : Coordinate4) :
    coordinateCurvature (frameLeviCivita (matchedSolder zeroAmplitude eta shear)
      (matchedInverseSolder zeroAmplitude eta shear)) x 1 0≠0 := …
```

**theorem** `ChatgptAudit.Wave029.geometric_wave_matter_nonzero` (proof elided · prova elidida)

```lean
theorem geometric_wave_matter_nonzero (eta shear : ℝ) (x : Coordinate4) :
    frameCovectorStress (matchedSolder geometricAmplitude eta shear)
      (matchedInverseSolder geometricAmplitude eta shear) waveCovectorField
        (amplitudeCoupling geometricAmplitude) x≠0 := …
```

**theorem** `ChatgptAudit.Wave029.geometric_wave_curved` (proof elided · prova elidida)

```lean
theorem geometric_wave_curved (eta : ℝ) (heta : eta≠0) (x : Coordinate4) :
    coordinateCurvature (frameLeviCivita (matchedSolder geometricAmplitude eta 0)
      (matchedInverseSolder geometricAmplitude eta 0)) x 1 0≠0 := …
```

**theorem** `ChatgptAudit.Wave029.state_alone_not_curvature_coordinate` (proof elided · prova elidida)

```lean
theorem state_alone_not_curvature_coordinate (b : SummableAmplitude) (eta t : ℝ) :
    ¬∃ F : ((TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference) → ℂ) → ℝ,
      ∀ shear : ℝ, F (amplitudeState b t)=
        coordinateCurvature (frameLeviCivita (matchedSolder b eta shear)
          (matchedInverseSolder b eta shear)) 0 1 0 1 0 := …
```

**theorem** `ChatgptAudit.Wave029.zero_eta_nonzero_source_refused` (proof elided · prova elidida)

```lean
theorem zero_eta_nonzero_source_refused (a c : ℝ) (b : SummableAmplitude)
    (hb : amplitudeCoupling b≠0) :
    ¬Tendsto (fun t => amplitudeAreaDefect b 1 0
      (inducedArea (frameMetricField (waveSolder a c)) (waveOriginScreen a c).curve
        (waveOriginScreen a c).screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

### `TGLExt.PlaneWaveSolder` · v320 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PlaneWaveSolder.lean)

**def** `ChatgptAudit.Wave029.waveCovector`

```lean
def waveCovector : Coordinate4 := ![1,0,0,1]
```

**def** `ChatgptAudit.Wave029.waveRaised`

```lean
def waveRaised : Coordinate4 := ![1,0,0,-1]
```

**def** `ChatgptAudit.Wave029.waveNilpotent`

```lean
def waveNilpotent : Tensor4 := Matrix.vecMulVec waveRaised waveCovector
```

**def** `ChatgptAudit.Wave029.waveProfile`

```lean
def waveProfile (a c : ℝ) (x : Coordinate4) : ℝ := a*(x 1)^2+c*(x 2)^2
```

**def** `ChatgptAudit.Wave029.waveSolder`

```lean
def waveSolder (a c : ℝ) (x : Coordinate4) : Tensor4 :=
  1+(waveProfile a c x/2) • waveNilpotent
```

**def** `ChatgptAudit.Wave029.waveInverseSolder`

```lean
def waveInverseSolder (a c : ℝ) (x : Coordinate4) : Tensor4 :=
  1-(waveProfile a c x/2) • waveNilpotent
```

**theorem** `ChatgptAudit.Wave029.wave_covector_nonzero` (proof elided · prova elidida)

```lean
theorem wave_covector_nonzero : waveCovector ≠ 0 := …
```

**theorem** `ChatgptAudit.Wave029.wave_nilpotent_square` (proof elided · prova elidida)

```lean
theorem wave_nilpotent_square : waveNilpotent*waveNilpotent=0 := …
```

**theorem** `ChatgptAudit.Wave029.wave_solder_inverse` (proof elided · prova elidida)

```lean
theorem wave_solder_inverse (a c : ℝ) (x : Coordinate4) :
    waveSolder a c x*waveInverseSolder a c x=1 := …
```

**theorem** `ChatgptAudit.Wave029.wave_inverse_solder` (proof elided · prova elidida)

```lean
theorem wave_inverse_solder (a c : ℝ) (x : Coordinate4) :
    waveInverseSolder a c x*waveSolder a c x=1 := …
```

**theorem** `ChatgptAudit.Wave029.wave_metric_formula` (proof elided · prova elidida)

```lean
theorem wave_metric_formula (a c : ℝ) (x : Coordinate4) :
    frameMetricField (waveSolder a c) x=
      eta4+waveProfile a c x • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `ChatgptAudit.Wave029.wave_inverse_metric_formula` (proof elided · prova elidida)

```lean
theorem wave_inverse_metric_formula (a c : ℝ) (x : Coordinate4) :
    inverseFrameMetricField (waveInverseSolder a c) x=
      eta4-waveProfile a c x • Matrix.vecMulVec waveRaised waveRaised := …
```

**theorem** `ChatgptAudit.Wave029.wave_profile_smooth` (proof elided · prova elidida)

```lean
theorem wave_profile_smooth (a c : ℝ) : ContDiff ℝ ∞ (waveProfile a c) := …
```

**theorem** `ChatgptAudit.Wave029.wave_solder_smooth` (proof elided · prova elidida)

```lean
theorem wave_solder_smooth (a c : ℝ) : SmoothMatrixOn univ (waveSolder a c) := …
```

**theorem** `ChatgptAudit.Wave029.wave_inverse_solder_smooth` (proof elided · prova elidida)

```lean
theorem wave_inverse_solder_smooth (a c : ℝ) : SmoothMatrixOn univ (waveInverseSolder a c) := …
```

**theorem** `ChatgptAudit.Wave029.wave_profile_partial` (proof elided · prova elidida)

```lean
theorem wave_profile_partial (a c : ℝ) (x : Coordinate4) (i : Fin 4) :
    coordinatePartial (waveProfile a c) x i=
      2*a*x 1*(Pi.single i (1:ℝ) : Coordinate4) 1+
      2*c*x 2*(Pi.single i (1:ℝ) : Coordinate4) 2 := …
```

**theorem** `ChatgptAudit.Wave029.wave_metric_at_origin` (proof elided · prova elidida)

```lean
theorem wave_metric_at_origin (a c : ℝ) :
    frameMetricField (waveSolder a c) 0=eta4 := …
```

**theorem** `ChatgptAudit.Wave029.wave_inverse_metric_null` (proof elided · prova elidida)

```lean
theorem wave_inverse_metric_null (a c : ℝ) (x : Coordinate4) :
    tensorQuad (inverseFrameMetricField (waveInverseSolder a c) x) waveCovector=0 := …
```

### `TGLExt.PrescribedCovariantJet` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PrescribedCovariantJet.lean)

**def** `ChatgptAudit.Flow019.connectionInitialJet`

```lean
def connectionInitialJet (Gamma : ConnectionField4) (p v : Coordinate4) :
    Coordinate4 →L[ℝ] Coordinate4 :=
  -∑ i : Fin 4, (ContinuousLinearMap.proj i).smulRight ((Gamma p i).mulVec v)
```

**def** `ChatgptAudit.Flow019.affineInitialSeed`

```lean
def affineInitialSeed (Gamma : ConnectionField4) (p v x : Coordinate4) : Coordinate4 :=
  v+connectionInitialJet Gamma p v (x-p)
```

**theorem** `ChatgptAudit.Flow019.connection_initial_jet_apply` (proof elided · prova elidida)

```lean
theorem connection_initial_jet_apply (Gamma : ConnectionField4) (p v w : Coordinate4) :
    connectionInitialJet Gamma p v w= -((connectionAlong Gamma p w).mulVec v) := …
```

**theorem** `ChatgptAudit.Flow019.vector_partial_of_derivative` (proof elided · prova elidida)

```lean
theorem vector_partial_of_derivative (V : VectorField4) (p : Coordinate4)
    (L : Coordinate4 →L[ℝ] Coordinate4) (hV : HasFDerivAt V L p) (i : Fin 4) :
    vectorPartial V p i=L (Pi.single i 1) := …
```

**theorem** `ChatgptAudit.Flow019.gradient_action_derivative` (proof elided · prova elidida)

```lean
theorem gradient_action_derivative (Gamma : ConnectionField4) (V : VectorField4)
    (p : Coordinate4) (hV : DifferentiableAt ℝ V p) (w : Coordinate4) :
    (covariantVectorGradient Gamma V p).mulVec w=
      fderiv ℝ V p w+(connectionAlong Gamma p w).mulVec (V p) := …
```

**theorem** `ChatgptAudit.Flow019.derivative_of_zero_covariant_gradient` (proof elided · prova elidida)

```lean
theorem derivative_of_zero_covariant_gradient (Gamma : ConnectionField4) (V : VectorField4)
    (p : Coordinate4) (hV : DifferentiableAt ℝ V p)
    (hz : covariantVectorGradient Gamma V p=0) :
    HasFDerivAt V (connectionInitialJet Gamma p (V p)) p := …
```

**theorem** `ChatgptAudit.Flow019.affine_seed_initial` (proof elided · prova elidida)

```lean
theorem affine_seed_initial (Gamma : ConnectionField4) (p v : Coordinate4) :
    affineInitialSeed Gamma p v p=v := …
```

**theorem** `ChatgptAudit.Flow019.affine_seed_smooth` (proof elided · prova elidida)

```lean
theorem affine_seed_smooth (Gamma : ConnectionField4) (p v : Coordinate4) :
    ContDiff ℝ ∞ (affineInitialSeed Gamma p v) := …
```

**theorem** `ChatgptAudit.Flow019.affine_seed_derivative` (proof elided · prova elidida)

```lean
theorem affine_seed_derivative (Gamma : ConnectionField4) (p v x : Coordinate4) :
    HasFDerivAt (affineInitialSeed Gamma p v) (connectionInitialJet Gamma p v) x := …
```

**theorem** `ChatgptAudit.Flow019.affine_seed_covariant_derivative_zero` (proof elided · prova elidida)

```lean
theorem affine_seed_covariant_derivative_zero (Gamma : ConnectionField4) (p v : Coordinate4)
    (i : Fin 4) : covariantVectorDerivative Gamma (affineInitialSeed Gamma p v) p i=0 := …
```

**theorem** `ChatgptAudit.Flow019.affine_seed_gradient_zero` (proof elided · prova elidida)

```lean
theorem affine_seed_gradient_zero (Gamma : ConnectionField4) (p v : Coordinate4) :
    covariantVectorGradient Gamma (affineInitialSeed Gamma p v) p=0 := …
```

**theorem** `ChatgptAudit.Flow019.affine_seed_energy_derivative_zero` (proof elided · prova elidida)

```lean
theorem affine_seed_energy_derivative_zero (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (hg : SmoothMatrixOn U g)
    (hm : MetricCompatibleOn U g Gamma) (p v : Coordinate4) (hp : p∈U)
    (hgs : (g p)ᵀ=g p) :
    HasFDerivAt (fun x => tensorQuad (g x) (affineInitialSeed Gamma p v x)) (0 : Coordinate4 →L[ℝ] ℝ) p := …
```

### `TGLExt.ProductBorchersObstruction` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProductBorchersObstruction.lean)

**theorem** `ChatgptAudit.eigenvector_diagonal_modular_invariant` (proof elided · prova elidida)

```lean
theorem eigenvector_diagonal_modular_invariant (t : ℝ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (N : ℕ) (i j : chainIdx N) :
    inner ℂ (localEigenvector P N i j) (modularConjugation P t x (localEigenvector P N i j)) =
      inner ℂ (localEigenvector P N i j) (x (localEigenvector P N i j)) := …
```

**theorem** `ChatgptAudit.isometry_fixed_of_diagonal` (proof elided · prova elidida)

```lean
theorem isometry_fixed_of_diagonal
    (V : TowerHilbert P →L[ℂ] TowerHilbert P) (v : TowerHilbert P)
    (hn : ‖V v‖=‖v‖) (hi : inner ℂ v (V v)=inner ℂ v v) : V v=v := …
```

**theorem** `ChatgptAudit.product_borchers_fixes_eigenvector` (proof elided · prova elidida)

```lean
theorem product_borchers_fixes_eigenvector
    (V : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hcont : ∀ v, ContinuousAt (fun a => V a v) 0) (hzero : V 0=1)
    (hnorm : ∀ a v, ‖V a v‖=‖v‖)
    (hborchers : ∀ t a, modularConjugation P t (V a)=V (Real.exp (-2*Real.pi*t)*a))
    (a : ℝ) (N : ℕ) (i j : chainIdx N) :
    V a (localEigenvector P N i j)=localEigenvector P N i j := …
```

**theorem** `ChatgptAudit.product_borchers_trivial` (proof elided · prova elidida)

```lean
theorem product_borchers_trivial
    (V : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hcont : ∀ v, ContinuousAt (fun a => V a v) 0) (hzero : V 0=1)
    (hnorm : ∀ a v, ‖V a v‖=‖v‖)
    (hborchers : ∀ t a, modularConjugation P t (V a)=V (Real.exp (-2*Real.pi*t)*a)) :
    ∀ a, V a=1 := …
```

### `TGLExt.ProfileAffinityBound` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileAffinityBound.lean)

**theorem** `ChatgptAudit.Profile026.sqrt_difference_square_bound` (proof elided · prova elidida)

```lean
theorem sqrt_difference_square_bound (p q : ℝ) (hp : 0<p) (hq : 0≤q) :
    (Real.sqrt p-Real.sqrt q)^2≤(p-q)^2/p := …
```

**theorem** `ChatgptAudit.Profile026.binary_affinity_quadratic_bound` (proof elided · prova elidida)

```lean
theorem binary_affinity_quadratic_bound (p q : ℝ) (hp0 : 0<p) (hp1 : p<1)
    (hq0 : 0<q) (hq1 : q<1) :
    1-diagonalAffinity (siteW p) (siteW q)≤
      (p-q)^2*(1/(2*p)+1/(2*(1-p))) := …
```

**theorem** `ChatgptAudit.Profile026.binary_third_affinity_bound` (proof elided · prova elidida)

```lean
theorem binary_third_affinity_bound (q : ℝ) (hq0 : 0<q) (hq1 : q<1) :
    1-diagonalAffinity (siteW (1/3)) (siteW q)≤(9/4)*(1/3-q)^2 := …
```

**theorem** `ChatgptAudit.Profile026.profile_weighted_square_summable_positive` (proof elided · prova elidida)

```lean
theorem profile_weighted_square_summable_positive (P Q : SiteProfile)
    (hs : Summable (fun n => (P.w n-Q.w n)^2*(1/(2*P.w n)+1/(2*(1-P.w n))))) :
    0<profileAffinityLimit P Q := …
```

**theorem** `ChatgptAudit.Profile026.profile_square_summable_positive` (proof elided · prova elidida)

```lean
theorem profile_square_summable_positive (P Q : SiteProfile) (c : ℝ)
    (hb : ∀ n, 1-siteAffinity P Q n≤c*(P.w n-Q.w n)^2)
    (hs : Summable (fun n => (P.w n-Q.w n)^2)) :
    0<profileAffinityLimit P Q := …
```

### `TGLExt.ProfileEntropyLimits` · v320 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileEntropyLimits.lean)

**def** `ChatgptAudit.Response028.siteRelativeEntropy`

```lean
def siteRelativeEntropy (P Q : SiteProfile) (n : ℕ) : ℝ :=
  diagonalRelativeEntropy (siteW (Q.w n)) (siteW (P.w n))
```

**def** `ChatgptAudit.Response028.prefixRelativeEntropy`

```lean
def prefixRelativeEntropy (P Q : SiteProfile) (N : ℕ) : ℝ :=
  diagonalRelativeEntropy (towerW Q N) (towerW P N)
```

**def** `ChatgptAudit.Response028.prefixModularIncrement`

```lean
def prefixModularIncrement (P Q : SiteProfile) (N : ℕ) : ℝ :=
  modularIncrement (towerW P N) (towerW Q N)
```

**def** `ChatgptAudit.Response028.prefixEntropyIncrement`

```lean
def prefixEntropyIncrement (P Q : SiteProfile) (N : ℕ) : ℝ :=
  finiteEntropy (towerW Q N)-finiteEntropy (towerW P N)
```

**def** `ChatgptAudit.Response028.profileRelativeTotal`

```lean
def profileRelativeTotal (P Q : SiteProfile) : ℝ := ∑' n, siteRelativeEntropy P Q n
```

**theorem** `ChatgptAudit.Response028.site_relative_nonnegative` (proof elided · prova elidida)

```lean
theorem site_relative_nonnegative (P Q : SiteProfile) (n : ℕ) :
    0 ≤ siteRelativeEntropy P Q n := …
```

**theorem** `ChatgptAudit.Response028.prefix_relative_nonnegative` (proof elided · prova elidida)

```lean
theorem prefix_relative_nonnegative (P Q : SiteProfile) (N : ℕ) :
    0≤prefixRelativeEntropy P Q N := …
```

**theorem** `ChatgptAudit.Response028.prefix_relative_succ` (proof elided · prova elidida)

```lean
theorem prefix_relative_succ (P Q : SiteProfile) (N : ℕ) :
    prefixRelativeEntropy P Q (N+1)=prefixRelativeEntropy P Q N+siteRelativeEntropy P Q (N+1) := …
```

**theorem** `ChatgptAudit.Response028.prefix_relative_sum` (proof elided · prova elidida)

```lean
theorem prefix_relative_sum (P Q : SiteProfile) (N : ℕ) :
    prefixRelativeEntropy P Q N=∑ n∈Finset.range (N+1), siteRelativeEntropy P Q n := …
```

**theorem** `ChatgptAudit.Response028.prefix_modular_succ` (proof elided · prova elidida)

```lean
theorem prefix_modular_succ (P Q : SiteProfile) (N : ℕ) :
    prefixModularIncrement P Q (N+1)=prefixModularIncrement P Q N+
      modularIncrement (siteW (P.w (N+1))) (siteW (Q.w (N+1))) := …
```

**theorem** `ChatgptAudit.Response028.prefix_modular_sum` (proof elided · prova elidida)

```lean
theorem prefix_modular_sum (P Q : SiteProfile) (N : ℕ) :
    prefixModularIncrement P Q N=
      ∑ n∈Finset.range (N+1), modularIncrement (siteW (P.w n)) (siteW (Q.w n)) := …
```

**theorem** `ChatgptAudit.Response028.prefix_entropy_identity` (proof elided · prova elidida)

```lean
theorem prefix_entropy_identity (P Q : SiteProfile) (N : ℕ) :
    prefixEntropyIncrement P Q N=prefixModularIncrement P Q N-prefixRelativeEntropy P Q N := …
```

**theorem** `ChatgptAudit.Response028.prefix_relative_tendsto` (proof elided · prova elidida)

```lean
theorem prefix_relative_tendsto (P Q : SiteProfile)
    (hs : Summable (siteRelativeEntropy P Q)) :
    Tendsto (prefixRelativeEntropy P Q) atTop (𝓝 (profileRelativeTotal P Q)) := …
```

**theorem** `ChatgptAudit.Response028.prefix_relative_le_total` (proof elided · prova elidida)

```lean
theorem prefix_relative_le_total (P Q : SiteProfile)
    (hs : Summable (siteRelativeEntropy P Q)) (N : ℕ) :
    prefixRelativeEntropy P Q N≤profileRelativeTotal P Q := …
```

**theorem** `ChatgptAudit.Response028.profile_relative_total_nonnegative` (proof elided · prova elidida)

```lean
theorem profile_relative_total_nonnegative (P Q : SiteProfile) :
    0≤profileRelativeTotal P Q := …
```

**theorem** `ChatgptAudit.Response028.third_relative_sites_summable` (proof elided · prova elidida)

```lean
theorem third_relative_sites_summable (Q : SiteProfile)
    (hs : Summable (fun n => (Q.w n-1/3)^2)) :
    Summable (siteRelativeEntropy thirdThermalReference Q) := …
```

**theorem** `ChatgptAudit.Response028.third_relative_total_bound` (proof elided · prova elidida)

```lean
theorem third_relative_total_bound (Q : SiteProfile)
    (hs : Summable (fun n => (Q.w n-1/3)^2)) :
    profileRelativeTotal thirdThermalReference Q≤(9/2)*∑' n, (Q.w n-1/3)^2 := …
```

**theorem** `ChatgptAudit.Response028.third_prefix_modular_formula` (proof elided · prova elidida)

```lean
theorem third_prefix_modular_formula (Q : SiteProfile) (N : ℕ) :
    prefixModularIncrement thirdThermalReference Q N=
      Real.log 2*(∑ n∈Finset.range (N+1), (Q.w n-1/3)) := …
```

**theorem** `ChatgptAudit.Response028.third_prefix_modular_tendsto` (proof elided · prova elidida)

```lean
theorem third_prefix_modular_tendsto (Q : SiteProfile)
    (hs : Summable (fun n => Q.w n-1/3)) :
    Tendsto (prefixModularIncrement thirdThermalReference Q) atTop
      (𝓝 (Real.log 2*∑' n, (Q.w n-1/3))) := …
```

**theorem** `ChatgptAudit.Response028.prefix_entropy_tendsto` (proof elided · prova elidida)

```lean
theorem prefix_entropy_tendsto (P Q : SiteProfile) (K : ℝ)
    (hK : Tendsto (prefixModularIncrement P Q) atTop (𝓝 K))
    (hD : Summable (siteRelativeEntropy P Q)) :
    Tendsto (prefixEntropyIncrement P Q) atTop (𝓝 (K-profileRelativeTotal P Q)) := …
```

### `TGLExt.ProfileFactorTransport` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileFactorTransport.lean)

**theorem** `ChatgptAudit.Transport027.star_equiv_centralizer_transport` (proof elided · prova elidida)

```lean
theorem star_equiv_centralizer_transport
    {E F : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] [CompleteSpace F]
    (e : (E →L[ℂ] E) ≃⋆ₐ[ℂ] (F →L[ℂ] F))
    (s : Set (E →L[ℂ] E)) (t : Set (F →L[ℂ] F))
    (hst : ∀ a, a∈s ↔ e a∈t) (a : E →L[ℂ] E) :
    a∈StarSubalgebra.centralizer ℂ s ↔ e a∈StarSubalgebra.centralizer ℂ t := …
```

**def** `ChatgptAudit.Transport027.profileFactorConjugation`

```lean
def profileFactorConjugation (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    (TowerHilbert Q →L[ℂ] TowerHilbert Q) ≃⋆ₐ[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  (profileGNSUnitary P Q hpos).conjStarAlgEquiv
```

**theorem** `ChatgptAudit.Transport027.profile_factor_conjugation_apply` (proof elided · prova elidida)

```lean
theorem profile_factor_conjugation_apply (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert Q →L[ℂ] TowerHilbert Q) (x : TowerHilbert P) :
    profileFactorConjugation P Q hpos A x=
      profileGNSUnitary P Q hpos (A ((profileGNSUnitary P Q hpos).symm x)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_factor_conjugation_local` (proof elided · prova elidida)

```lean
theorem profile_factor_conjugation_local (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileFactorConjugation P Q hpos (towerPi Q a)=towerPi P a := …
```

**theorem** `ChatgptAudit.Transport027.profile_factor_conjugation_tower` (proof elided · prova elidida)

```lean
theorem profile_factor_conjugation_tower (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert Q →L[ℂ] TowerHilbert Q) :
    A∈towerImage Q ↔ profileFactorConjugation P Q hpos A∈towerImage P := …
```

**theorem** `ChatgptAudit.Transport027.profile_factor_conjugation_iff` (proof elided · prova elidida)

```lean
theorem profile_factor_conjugation_iff (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert Q →L[ℂ] TowerHilbert Q) :
    A∈theFactorObject Q ↔ profileFactorConjugation P Q hpos A∈theFactorObject P := …
```

**theorem** `ChatgptAudit.Transport027.profile_factor_inverse_mem` (proof elided · prova elidida)

```lean
theorem profile_factor_inverse_mem (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P) :
    (profileFactorConjugation P Q hpos).symm A∈theFactorObject Q := …
```

**theorem** `ChatgptAudit.Transport027.profile_factor_conjugation_vector` (proof elided · prova elidida)

```lean
theorem profile_factor_conjugation_vector (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert Q →L[ℂ] TowerHilbert Q) :
    profileFactorConjugation P Q hpos A (globalProfileVector P Q hpos)=
      profileGNSUnitary P Q hpos (A (hOmega Q)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_factor_state_transport` (proof elided · prova elidida)

```lean
theorem profile_factor_state_transport (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert Q →L[ℂ] TowerHilbert Q) :
    globalProfileState P Q hpos (profileFactorConjugation P Q hpos A)=omegaState Q A := …
```

### `TGLExt.ProfileFlowTransport` · v320 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileFlowTransport.lean)

**def** `ChatgptAudit.Transport027.profileModularFlow`

```lean
def profileModularFlow (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) (t : ℝ) :
    TowerHilbert P ≃ₗᵢ[ℂ] TowerHilbert P :=
  (profileGNSUnitary P Q hpos).symm.trans ((modularFlowUnitary Q t).trans (profileGNSUnitary P Q hpos))
```

**theorem** `ChatgptAudit.Transport027.profile_flow_apply` (proof elided · prova elidida)

```lean
theorem profile_flow_apply (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (x : TowerHilbert P) :
    profileModularFlow P Q hpos t x=profileGNSUnitary P Q hpos
      (modularFlow Q t ((profileGNSUnitary P Q hpos).symm x)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_on_unitary` (proof elided · prova elidida)

```lean
theorem profile_flow_on_unitary (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (x : TowerHilbert Q) :
    profileModularFlow P Q hpos t (profileGNSUnitary P Q hpos x)=
      profileGNSUnitary P Q hpos (modularFlow Q t x) := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_group` (proof elided · prova elidida)

```lean
theorem profile_flow_group (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (s t : ℝ) (x : TowerHilbert P) :
    profileModularFlow P Q hpos s (profileModularFlow P Q hpos t x)=profileModularFlow P Q hpos (s+t) x := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_zero` (proof elided · prova elidida)

```lean
theorem profile_flow_zero (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerHilbert P) : profileModularFlow P Q hpos 0 x=x := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_fixes_vector` (proof elided · prova elidida)

```lean
theorem profile_flow_fixes_vector (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) (t : ℝ) :
    profileModularFlow P Q hpos t (globalProfileVector P Q hpos)=globalProfileVector P Q hpos := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_strongly_continuous` (proof elided · prova elidida)

```lean
theorem profile_flow_strongly_continuous (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerHilbert P) : Continuous (fun t : ℝ => profileModularFlow P Q hpos t x) := …
```

**def** `ChatgptAudit.Transport027.profileFlowConjugation`

```lean
def profileFlowConjugation (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) (t : ℝ) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) ≃⋆ₐ[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  (profileModularFlow P Q hpos t).conjStarAlgEquiv
```

**theorem** `ChatgptAudit.Transport027.profile_flow_conjugation_eq` (proof elided · prova elidida)

```lean
theorem profile_flow_conjugation_eq (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    profileFlowConjugation P Q hpos t A=
      profileFactorConjugation P Q hpos
        (modularConjugation Q t ((profileFactorConjugation P Q hpos).symm A)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_preserves_factor` (proof elided · prova elidida)

```lean
theorem profile_flow_preserves_factor (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    A∈theFactorObject P ↔ profileFlowConjugation P Q hpos t A∈theFactorObject P := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_preserves_state` (proof elided · prova elidida)

```lean
theorem profile_flow_preserves_state (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    globalProfileState P Q hpos (profileFlowConjugation P Q hpos t A)=globalProfileState P Q hpos A := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_local_conjugation` (proof elided · prova elidida)

```lean
theorem profile_flow_local_conjugation (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileFlowConjugation P Q hpos t (towerPi P a)=towerPi P (flowLevel Q t N a) := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_local_vector` (proof elided · prova elidida)

```lean
theorem profile_flow_local_vector (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileModularFlow P Q hpos t (towerPi P a (globalProfileVector P Q hpos))=
      towerPi P (flowLevel Q t N a) (globalProfileVector P Q hpos) := …
```

**def** `ChatgptAudit.Transport027.profileEigenvector`

```lean
def profileEigenvector (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (i j : chainIdx N) : TowerHilbert P :=
  profileGNSUnitary P Q hpos (localEigenvector Q N i j)
```

**theorem** `ChatgptAudit.Transport027.profile_eigenvector_mem_delta` (proof elided · prova elidida)

```lean
theorem profile_eigenvector_mem_delta (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (i j : chainIdx N) :
    profileEigenvector P Q hpos N i j∈(profileDeltaOperator P Q hpos).domain := …
```

**theorem** `ChatgptAudit.Transport027.profile_delta_eigenvector` (proof elided · prova elidida)

```lean
theorem profile_delta_eigenvector (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (i j : chainIdx N) :
    profileDeltaOperator P Q hpos ⟨profileEigenvector P Q hpos N i j,profile_eigenvector_mem_delta P Q hpos N i j⟩=
      (localEigenvalue Q N i j:ℂ) • profileEigenvector P Q hpos N i j := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_eigenvector` (proof elided · prova elidida)

```lean
theorem profile_flow_eigenvector (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (N : ℕ) (i j : chainIdx N) :
    profileModularFlow P Q hpos t (profileEigenvector P Q hpos N i j)=
      modularPhase t (Real.log (localEigenvalue Q N i j)) • profileEigenvector P Q hpos N i j := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_spectral_unique` (proof elided · prova elidida)

```lean
theorem profile_flow_spectral_unique (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (t : ℝ) (T : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hT : ∀ (N : ℕ) (i j : chainIdx N), T (profileEigenvector P Q hpos N i j)=
      modularPhase t (Real.log (localEigenvalue Q N i j)) • profileEigenvector P Q hpos N i j)
    (x : TowerHilbert P) : T x=profileModularFlow P Q hpos t x := …
```

### `TGLExt.ProfileGNSPre` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileGNSPre.lean)

**def** `ChatgptAudit.Transport027.profileGNSPre`

```lean
def profileGNSPre (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    TowerPre Q → TowerHilbert P :=
  Quotient.lift (fun p : TowerPt => towerPi P p.2 (globalProfileVector P Q hpos)) (by
    intro x y h
    obtain ⟨K,hx,hy,he⟩ := h
    rw [←towerPi_compat hx x.2,he,towerPi_compat])
```

**theorem** `ChatgptAudit.Transport027.profile_gns_pre_tof` (proof elided · prova elidida)

```lean
theorem profile_gns_pre_tof (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileGNSPre P Q hpos (tof Q N a)=towerPi P a (globalProfileVector P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_pre_add` (proof elided · prova elidida)

```lean
theorem profile_gns_pre_add (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x y : TowerPre Q) :
    profileGNSPre P Q hpos (x+y)=profileGNSPre P Q hpos x+profileGNSPre P Q hpos y := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_pre_smul` (proof elided · prova elidida)

```lean
theorem profile_gns_pre_smul (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (c : ℂ) (x : TowerPre Q) :
    profileGNSPre P Q hpos (c • x)=c • profileGNSPre P Q hpos x := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_local_inner` (proof elided · prova elidida)

```lean
theorem profile_gns_local_inner (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    inner ℂ (towerPi P a (globalProfileVector P Q hpos))
      (towerPi P b (globalProfileVector P Q hpos))=tInner Q N a b := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_pre_inner` (proof elided · prova elidida)

```lean
theorem profile_gns_pre_inner (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x y : TowerPre Q) :
    inner ℂ (profileGNSPre P Q hpos x) (profileGNSPre P Q hpos y)=inner ℂ x y := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_pre_norm` (proof elided · prova elidida)

```lean
theorem profile_gns_pre_norm (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerPre Q) : ‖profileGNSPre P Q hpos x‖=‖x‖ := …
```

**def** `ChatgptAudit.Transport027.profileGNSPreIsometry`

```lean
def profileGNSPreIsometry (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    TowerPre Q →ₗᵢ[ℂ] TowerHilbert P where
  toFun := profileGNSPre P Q hpos
  map_add' := profile_gns_pre_add P Q hpos
  map_smul' := profile_gns_pre_smul P Q hpos
  norm_map' := profile_gns_pre_norm P Q hpos
```

**theorem** `ChatgptAudit.Transport027.profile_gns_pre_left` (proof elided · prova elidida)

```lean
theorem profile_gns_pre_left (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) (x : TowerPre Q) :
    profileGNSPre P Q hpos (lmulPre Q a x)=towerPi P a (profileGNSPre P Q hpos x) := …
```

### `TGLExt.ProfileGNSUnitary` · v320 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileGNSUnitary.lean)

**def** `ChatgptAudit.Transport027.profileGNSMap`

```lean
def profileGNSMap (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    TowerHilbert Q → TowerHilbert P :=
  Completion.extension (profileGNSPre P Q hpos)
```

**theorem** `ChatgptAudit.Transport027.profile_gns_map_coe` (proof elided · prova elidida)

```lean
theorem profile_gns_map_coe (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerPre Q) :
    profileGNSMap P Q hpos (x : TowerHilbert Q)=profileGNSPre P Q hpos x := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_map_continuous` (proof elided · prova elidida)

```lean
theorem profile_gns_map_continuous (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Continuous (profileGNSMap P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_map_add` (proof elided · prova elidida)

```lean
theorem profile_gns_map_add (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x y : TowerHilbert Q) :
    profileGNSMap P Q hpos (x+y)=profileGNSMap P Q hpos x+profileGNSMap P Q hpos y := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_map_smul` (proof elided · prova elidida)

```lean
theorem profile_gns_map_smul (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (c : ℂ) (x : TowerHilbert Q) :
    profileGNSMap P Q hpos (c • x)=c • profileGNSMap P Q hpos x := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_map_norm` (proof elided · prova elidida)

```lean
theorem profile_gns_map_norm (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerHilbert Q) : ‖profileGNSMap P Q hpos x‖=‖x‖ := …
```

**def** `ChatgptAudit.Transport027.profileGNSIsometry`

```lean
def profileGNSIsometry (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    TowerHilbert Q →ₗᵢ[ℂ] TowerHilbert P where
  toFun := profileGNSMap P Q hpos
  map_add' := profile_gns_map_add P Q hpos
  map_smul' := profile_gns_map_smul P Q hpos
  norm_map' := profile_gns_map_norm P Q hpos
```

**theorem** `ChatgptAudit.Transport027.profile_gns_map_intertwines` (proof elided · prova elidida)

```lean
theorem profile_gns_map_intertwines (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) (x : TowerHilbert Q) :
    profileGNSMap P Q hpos (towerPi Q a x)=towerPi P a (profileGNSMap P Q hpos x) := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_map_omega` (proof elided · prova elidida)

```lean
theorem profile_gns_map_omega (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    profileGNSMap P Q hpos (hOmega Q)=globalProfileVector P Q hpos := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_range_closed` (proof elided · prova elidida)

```lean
theorem profile_gns_range_closed (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    IsClosed (range (profileGNSMap P Q hpos)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_range_local_invariant` (proof elided · prova elidida)

```lean
theorem profile_gns_range_local_invariant (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) {y : TowerHilbert P}
    (hy : y∈range (profileGNSMap P Q hpos)) :
    towerPi P a y∈range (profileGNSMap P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_range_omega` (proof elided · prova elidida)

```lean
theorem profile_gns_range_omega (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    hOmega P∈range (profileGNSMap P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_surjective` (proof elided · prova elidida)

```lean
theorem profile_gns_surjective (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Function.Surjective (profileGNSMap P Q hpos) := …
```

**def** `ChatgptAudit.Transport027.profileGNSUnitary`

```lean
def profileGNSUnitary (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    TowerHilbert Q ≃ₗᵢ[ℂ] TowerHilbert P :=
  LinearIsometryEquiv.ofSurjective (profileGNSIsometry P Q hpos) (profile_gns_surjective P Q hpos)
```

**theorem** `ChatgptAudit.Transport027.profile_gns_unitary_apply` (proof elided · prova elidida)

```lean
theorem profile_gns_unitary_apply (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerHilbert Q) : profileGNSUnitary P Q hpos x=profileGNSMap P Q hpos x := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_unitary_omega` (proof elided · prova elidida)

```lean
theorem profile_gns_unitary_omega (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    profileGNSUnitary P Q hpos (hOmega Q)=globalProfileVector P Q hpos := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_unitary_local` (proof elided · prova elidida)

```lean
theorem profile_gns_unitary_local (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileGNSUnitary P Q hpos ((tof Q N a : TowerPre Q) : TowerHilbert Q)=
      towerPi P a (globalProfileVector P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_gns_unitary_intertwines` (proof elided · prova elidida)

```lean
theorem profile_gns_unitary_intertwines (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) (x : TowerHilbert Q) :
    profileGNSUnitary P Q hpos (towerPi Q a x)=
      towerPi P a (profileGNSUnitary P Q hpos x) := …
```

