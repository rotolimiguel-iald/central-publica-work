<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 49 of 138 · parte 49 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_048.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_050.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.SmoothSelectedAtlasGluing` · v350 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SmoothSelectedAtlasGluing.lean)

**structure** `ChatgptAudit.SmoothAtlasGluing.SmoothRecordTransition`

> A transition from chart j to chart i on actual open subdomains.
> All points, not only the distinguished overlap point, agree in the underlying space.
> The Einstein transformation is deliberately not a field of this structure.

```lean
structure SmoothRecordTransition {X ι : Type} [TopologicalSpace X]
    (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i))
    (S : ι → Set X) (chart : ∀ i, S i ≃ₜ U i) (i j : ι) where
  source : Set Coordinate4
  target : Set Coordinate4
  change : SmoothCoordinateChange source target
  source_subset : source ⊆ U j
  target_subset : target ⊆ U i
  same_point : ∀ x (hx : x ∈ source),
    ((chart i).symm ⟨change.forward x, target_subset (change.forward_maps hx)⟩).val =
      ((chart j).symm ⟨x, source_subset hx⟩).val
  metric : EqOn (recordMetric (R j)) (pullbackMetric change (recordMetric (R i))) source
  matter : EqOn (recordSource (R j)) (pullbackMetric change (recordSource (R i))) source
```

**theorem** `ChatgptAudit.SmoothAtlasGluing.transition_same_coordinates` (proof elided · prova elidida)

```lean
theorem transition_same_coordinates {X ι : Type} [TopologicalSpace X]
    (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i))
    (S : ι → Set X) (chart : ∀ i, S i ≃ₜ U i) (i j : ι)
    (D : SmoothRecordTransition U R S chart i j)
    (p : X) (hi : p ∈ S i) (hj : p ∈ S j)
    (hp : (chart j ⟨p,hj⟩).val ∈ D.source) :
    D.change.forward (chart j ⟨p,hj⟩) = (chart i ⟨p,hi⟩).val := …
```

**theorem** `ChatgptAudit.SmoothAtlasGluing.transition_einstein` (proof elided · prova elidida)

```lean
theorem transition_einstein {X ι : Type} [TopologicalSpace X]
    (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i))
    (S : ι → Set X) (chart : ∀ i, S i ≃ₜ U i) (i j : ι)
    (D : SmoothRecordTransition U R S chart i j)
    (x : Coordinate4) (hx : x ∈ D.source) :
    recordEinstein (R j) x = frameMetric (changeJacobian D.change x)
      (recordEinstein (R i) (D.change.forward x)) := …
```

**theorem** `ChatgptAudit.SmoothAtlasGluing.transition_supplies_tensor_match` (proof elided · prova elidida)

```lean
theorem transition_supplies_tensor_match {X ι : Type} [TopologicalSpace X]
    (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i))
    (S : ι → Set X) (chart : ∀ i, S i ≃ₜ U i) (i j : ι)
    (D : SmoothRecordTransition U R S chart i j)
    (p : X) (hi : p ∈ S i) (hj : p ∈ S j)
    (hp : (chart j ⟨p,hj⟩).val ∈ D.source) :
    ∃ F : Tensor4, F.det ≠ 0 ∧
      recordMetric (R j) (chart j ⟨p,hj⟩) =
        frameMetric F (recordMetric (R i) (chart i ⟨p,hi⟩)) ∧
      recordSource (R j) (chart j ⟨p,hj⟩) =
        frameMetric F (recordSource (R i) (chart i ⟨p,hi⟩)) ∧
      recordEinstein (R j) (chart j ⟨p,hj⟩) =
        frameMetric F (recordEinstein (R i) (chart i ⟨p,hi⟩)) := …
```

**def** `ChatgptAudit.SmoothAtlasGluing.decodedTransition`

> Decoding preserves the same geometric transition because the decoded fields
> agree on each chart domain. No new physical laws are imposed on representatives.

```lean
def decodedTransition {X ι : Type} [TopologicalSpace X]
    (U : ι → Set Coordinate4) [∀ i, Nonempty (U i)]
    (R : ∀ i, GravitationalResponseRecord (U i))
    (S : ι → Set X) (chart : ∀ i, S i ≃ₜ U i) (i j : ι)
    (D : SmoothRecordTransition U R S chart i j) (t : ℝ) (ht : t ≠ 0) :
    SmoothRecordTransition U (fun i => decodedFromCharacter t (R i)) S chart i j where …
```

**theorem** `ChatgptAudit.SmoothAtlasGluing.connected_smooth_atlas_einstein` (proof elided · prova elidida)

```lean
theorem connected_smooth_atlas_einstein {X ι : Type}
    [TopologicalSpace X] [PreconnectedSpace X]
    (eta : ℝ) (heta : eta ≠ 0) (C : ι → AreaChart eta) (anchor : ι)
    (S : ι → Set X) (hopen : ∀ i, IsOpen (S i))
    (hcover : ∀ x, ∃ i, x ∈ S i) (hne : ∀ i, (S i).Nonempty)
    (chart : ∀ i, S i ≃ₜ (C i).domain)
    (htransitions : ∀ i j p (_hi : p ∈ S i) (hj : p ∈ S j),
      ∃ D : SmoothRecordTransition (fun i => (C i).domain)
        (fun i => (C i).record) S chart i j, (chart j ⟨p,hj⟩).val ∈ D.source) :
    ∃! a : ℝ, ∀ i x, x ∈ (C i).domain →
      recordEinstein (C i).record x + a • recordMetric (C i).record x =
        (2*Real.pi/eta) • recordSource (C i).record x := …
```

**theorem** `ChatgptAudit.SmoothAtlasGluing.selected_connected_smooth_atlas_einstein` (proof elided · prova elidida)

```lean
theorem selected_connected_smooth_atlas_einstein {X ι : Type}
    [TopologicalSpace X] [PreconnectedSpace X]
    (eta : ℝ) (heta : eta ≠ 0) (C : ι → AreaChart eta)
    [∀ i, Nonempty (C i).domain]
    (t : ℝ) (ht : t ≠ 0) (anchor : ι)
    (S : ι → Set X) (hopen : ∀ i, IsOpen (S i))
    (hcover : ∀ x, ∃ i, x ∈ S i) (hne : ∀ i, (S i).Nonempty)
    (chart : ∀ i, S i ≃ₜ (C i).domain)
    (htransitions : ∀ i j p (_hi : p ∈ S i) (hj : p ∈ S j),
      ∃ D : SmoothRecordTransition (fun i => (C i).domain)
        (fun i => (C i).record) S chart i j, (chart j ⟨p,hj⟩).val ∈ D.source) :
    ∃! a : ℝ, ∀ i x, x ∈ (C i).domain →
      recordEinstein (decodedFromCharacter t (C i).record) x +
        a • recordMetric (decodedFromCharacter t (C i).record) x =
          (2*Real.pi/eta) • recordSource (decodedFromCharacter t (C i).record) x := …
```

### `TGLExt.SpectatorCancellation` · v350 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SpectatorCancellation.lean)

**instance** `ChatgptAudit.SpectatorCancellation.operatorRationalAlgebra`

```lean
local instance operatorRationalAlgebra (P : SiteProfile) :
    NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `ChatgptAudit.SpectatorCancellation.operatorRationalTower`

```lean
local instance operatorRationalTower (P : SiteProfile) :
    IsScalarTower ℚ ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**theorem** `ChatgptAudit.SpectatorCancellation.evolution_commuting_sum` (proof elided · prova elidida)

```lean
theorem evolution_commuting_sum {P : SiteProfile} (H K : Operator P)
    (hHK : Commute H K) (t : ℝ) :
    evolution (H+K) t = evolution H t * evolution K t := …
```

**theorem** `ChatgptAudit.SpectatorCancellation.bounded_cocycle_spectator` (proof elided · prova elidida)

> A commuting spectator cancels from the relative evolution exactly.

```lean
theorem bounded_cocycle_spectator {P : SiteProfile} (H K V : Operator P)
    (hKH : Commute K H) (hKV : Commute K V) (t : ℝ) :
    boundedCocycle (H+K) V t = boundedCocycle H V t := …
```

**theorem** `ChatgptAudit.SpectatorCancellation.bounded_cocycle_background_extension` (proof elided · prova elidida)

```lean
theorem bounded_cocycle_background_extension {P : SiteProfile} (H G V : Operator P)
    (hGH : Commute (G-H) H) (hGV : Commute (G-H) V) (t : ℝ) :
    boundedCocycle G V t = boundedCocycle H V t := …
```

**theorem** `ChatgptAudit.SpectatorCancellation.varying_background_duhamel` (proof elided · prova elidida)

> Only the spectator part of the background must commute with the old potential.

```lean
theorem varying_background_duhamel {P : SiteProfile} (H G V W : Operator P)
    (hG : IsSelfAdjoint G) (hV : IsSelfAdjoint V) (hW : IsSelfAdjoint W)
    (hGH : Commute (G-H) H) (hGV : Commute (G-H) V) (t : ℝ) :
    ‖boundedCocycle H V t - boundedCocycle G W t‖ ≤ ‖V-W‖ * |t| := …
```

**theorem** `ChatgptAudit.SpectatorCancellation.varying_background_bound_on_interval` (proof elided · prova elidida)

```lean
theorem varying_background_bound_on_interval {P : SiteProfile} (H G V W : Operator P)
    (hG : IsSelfAdjoint G) (hV : IsSelfAdjoint V) (hW : IsSelfAdjoint W)
    (hGH : Commute (G-H) H) (hGV : Commute (G-H) V) (T t : ℝ) (ht : |t| ≤ T) :
    ‖boundedCocycle H V t - boundedCocycle G W t‖ ≤ ‖V-W‖ * T := …
```

### `TGLExt.StaticDynamicMixture` · v350 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/StaticDynamicMixture.lean)

**def** `ChatgptAudit.StaticDynamic.mixedWeights`

```lean
def mixedWeights (q : ι → ℝ) (r : κ → ℝ) : ι ⊕ κ → ℝ :=
  Sum.elim (fun i => (1/2 : ℝ) * q i) (fun j => (1/2 : ℝ) * r j)
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_weights_normalized` (proof elided · prova elidida)

```lean
theorem mixed_weights_normalized (q : ι → ℝ) (r : κ → ℝ)
    (hq : ∑ i, q i = 1) (hr : ∑ j, r j = 1) :
    ∑ k, mixedWeights q r k = 1 := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_weights_positive` (proof elided · prova elidida)

```lean
theorem mixed_weights_positive (q : ι → ℝ) (r : κ → ℝ)
    (hq : ∀ i, 0 < q i) (hr : ∀ j, 0 < r j) :
    ∀ k, 0 < mixedWeights q r k := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_static_readout` (proof elided · prova elidida)

```lean
theorem mixed_static_readout (q : ι → ℝ) (r : κ → ℝ) (i : ι) :
    2 * mixedWeights q r (Sum.inl i) = q i := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_dynamic_readout` (proof elided · prova elidida)

```lean
theorem mixed_dynamic_readout (q : ι → ℝ) (r : κ → ℝ) (j : κ) :
    2 * mixedWeights q r (Sum.inr j) = r j := …
```

**theorem** `ChatgptAudit.StaticDynamic.dilation_tendsto_past` (proof elided · prova elidida)

```lean
theorem dilation_tendsto_past :
    Tendsto (fun t : ℝ => Real.sqrt 2 * t) (𝓝[<] 0) (𝓝[<] 0) := …
```

**theorem** `ChatgptAudit.StaticDynamic.dilated_weight_derivative` (proof elided · prova elidida)

```lean
theorem dilated_weight_derivative {p : κ → ℝ} (X : DiagonalStateCurve p)
    (t : ℝ) (j : κ)
    (hd : HasDerivAt (fun s => X.weights s j) (X.tangent (Real.sqrt 2*t) j) (Real.sqrt 2*t)) :
    HasDerivAt (fun s => (1/2 : ℝ) * X.weights (Real.sqrt 2*s) j)
      ((1/2 : ℝ) * (X.tangent (Real.sqrt 2*t) j * Real.sqrt 2)) t := …
```

**def** `ChatgptAudit.StaticDynamic.mixedCurve`

```lean
def mixedCurve (q : ι → ℝ) (hq : ∑ i, q i = 1)
    {p : κ → ℝ} (X : DiagonalStateCurve p) : DiagonalStateCurve (mixedWeights q p) where …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_curve_positive_near` (proof elided · prova elidida)

```lean
theorem mixed_curve_positive_near (q : ι → ℝ) (hq : ∑ i, q i = 1)
    {p : κ → ℝ} (X : DiagonalStateCurve p)
    (hqp : ∀ i, 0 < q i) (hpp : ∀ j, 0 < p j) :
    ∀ᶠ t in 𝓝 (0 : ℝ), ∀ k, 0 < (mixedCurve q hq X).weights t k := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_tangent_zero` (proof elided · prova elidida)

```lean
theorem mixed_tangent_zero (q : ι → ℝ) (hq : ∑ i, q i = 1)
    {p : κ → ℝ} (X : DiagonalStateCurve p) (hz : X.tangent 0 = 0) :
    (mixedCurve q hq X).tangent 0 = 0 := …
```

**theorem** `ChatgptAudit.StaticDynamic.finite_entropy_scaled` (proof elided · prova elidida)

```lean
theorem finite_entropy_scaled {ν : Type} [Fintype ν]
    (r : ν → ℝ) (hr : ∑ j, r j = 1) (a : ℝ) :
    finiteEntropy (fun j => a*r j) = a*finiteEntropy r - a*Real.log a := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_entropy` (proof elided · prova elidida)

```lean
theorem mixed_entropy (q : ι → ℝ) (r : κ → ℝ)
    (hq : ∑ i, q i = 1) (hr : ∑ j, r j = 1) :
    finiteEntropy (mixedWeights q r) =
      (1/2 : ℝ)*finiteEntropy q + (1/2 : ℝ)*finiteEntropy r - Real.log (1/2 : ℝ) := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_entropy_increment` (proof elided · prova elidida)

```lean
theorem mixed_entropy_increment (q : ι → ℝ) (hq : ∑ i, q i = 1)
    {p : κ → ℝ} (X : DiagonalStateCurve p) (t : ℝ) :
    finiteEntropy ((mixedCurve q hq X).weights t) - finiteEntropy (mixedWeights q p) =
      (1/2 : ℝ)*(finiteEntropy (X.weights (Real.sqrt 2*t)) - finiteEntropy p) := …
```

**theorem** `ChatgptAudit.StaticDynamic.modular_scaled` (proof elided · prova elidida)

```lean
theorem modular_scaled {ν : Type} [Fintype ν]
    (p r : ν → ℝ) (hp : ∀ j, 0 < p j)
    (hnp : ∑ j, p j = 1) (hnr : ∑ j, r j = 1) :
    modularIncrement (fun j => (1/2 : ℝ)*p j) (fun j => (1/2 : ℝ)*r j) =
      (1/2 : ℝ)*modularIncrement p r := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_modular_increment` (proof elided · prova elidida)

```lean
theorem mixed_modular_increment (q : ι → ℝ) (hq : ∑ i, q i = 1)
    {p : κ → ℝ} (X : DiagonalStateCurve p) (hp : ∀ j, 0 < p j) (t : ℝ) :
    modularIncrement (mixedWeights q p) ((mixedCurve q hq X).weights t) =
      (1/2 : ℝ)*modularIncrement p (X.weights (Real.sqrt 2*t)) := …
```

**theorem** `ChatgptAudit.StaticDynamic.dilated_quadratic_preserved` (proof elided · prova elidida)

```lean
theorem dilated_quadratic_preserved (f : ℝ → ℝ) (c : ℝ)
    (hf : Tendsto (fun t => f t/t^2) (𝓝[<] 0) (𝓝 c)) :
    Tendsto (fun t => ((1/2 : ℝ)*f (Real.sqrt 2*t))/t^2) (𝓝[<] 0) (𝓝 c) := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem mixed_entropy_quadratic_limit (q : ι → ℝ) (hq : ∑ i, q i = 1)
    {p : κ → ℝ} (X : DiagonalStateCurve p) (c : ℝ)
    (h : Tendsto (fun t => (finiteEntropy (X.weights t)-finiteEntropy p)/t^2)
      (𝓝[<] 0) (𝓝 c)) :
    Tendsto (fun t => (finiteEntropy ((mixedCurve q hq X).weights t)-
      finiteEntropy (mixedWeights q p))/t^2) (𝓝[<] 0) (𝓝 c) := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_modular_quadratic_limit` (proof elided · prova elidida)

```lean
theorem mixed_modular_quadratic_limit (q : ι → ℝ) (hq : ∑ i, q i = 1)
    {p : κ → ℝ} (X : DiagonalStateCurve p) (hp : ∀ j, 0 < p j) (c : ℝ)
    (h : Tendsto (fun t => modularIncrement p (X.weights t)/t^2)
      (𝓝[<] 0) (𝓝 c)) :
    Tendsto (fun t => modularIncrement (mixedWeights q p)
      ((mixedCurve q hq X).weights t)/t^2) (𝓝[<] 0) (𝓝 c) := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_joint_entropy_limit` (proof elided · prova elidida)

```lean
theorem mixed_joint_entropy_limit (q : ι → ℝ) (hq : ∑ i, q i = 1)
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) :
    Tendsto (fun t => (finiteEntropy ((mixedCurve q hq
      (jointUnitaryCurve C frequency)).weights t)-finiteEntropy (mixedWeights q (jointBase C)))/t^2)
      (𝓝[<] 0) (𝓝 (jointResponse C frequency)) := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_joint_modular_limit` (proof elided · prova elidida)

```lean
theorem mixed_joint_modular_limit (q : ι → ℝ) (hq : ∑ i, q i = 1)
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) :
    Tendsto (fun t => modularIncrement (mixedWeights q (jointBase C))
      ((mixedCurve q hq (jointUnitaryCurve C frequency)).weights t)/t^2)
      (𝓝[<] 0) (𝓝 (jointResponse C frequency)) := …
```

**theorem** `ChatgptAudit.StaticDynamic.mixed_joint_weights_nonnegative` (proof elided · prova elidida)

```lean
theorem mixed_joint_weights_nonnegative (q : ι → ℝ) (hq : ∑ i, q i = 1)
    (hqp : ∀ i, 0 ≤ q i) (C : UnitaryLabelData κ) (frequency : κ → ℝ) (t : ℝ) :
    ∀ k, 0 ≤ (mixedCurve q hq (jointUnitaryCurve C frequency)).weights t k := …
```

### `TGLExt.StaticDynamicUnitary` · v350 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/StaticDynamicUnitary.lean)

**def** `ChatgptAudit.StaticDynamicUnitary.mixedLabelEquiv`

```lean
def mixedLabelEquiv : (ι ⊕ (Fin 2 × κ)) ≃ (ι ⊕ (κ × Fin 2)) :=
  Equiv.sumCongr (Equiv.refl ι) (Equiv.prodComm (Fin 2) κ)
```

**def** `ChatgptAudit.StaticDynamicUnitary.mixedBlockFlow`

```lean
def mixedBlockFlow [DecidableEq ι] [DecidableEq κ]
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) (t : ℝ) :
    Matrix (ι ⊕ (Fin 2 × κ)) (ι ⊕ (Fin 2 × κ)) ℂ :=
  Matrix.fromBlocks 1 0 0 (jointBlockFlow C frequency (Real.sqrt 2*t))
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.mixed_block_flow_unitary` (proof elided · prova elidida)

```lean
theorem mixed_block_flow_unitary [DecidableEq ι] [DecidableEq κ]
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) (t : ℝ) :
    (mixedBlockFlow (ι := ι) C frequency t)ᴴ * mixedBlockFlow C frequency t = 1 ∧
      mixedBlockFlow (ι := ι) C frequency t * (mixedBlockFlow C frequency t)ᴴ = 1 := …
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.mixed_block_flow_zero` (proof elided · prova elidida)

```lean
theorem mixed_block_flow_zero [DecidableEq ι] [DecidableEq κ]
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) :
    mixedBlockFlow (ι := ι) C frequency 0 = 1 := …
```

**def** `ChatgptAudit.StaticDynamicUnitary.mixedInitialAmplitude`

```lean
def mixedInitialAmplitude (q : ι → ℝ) (C : UnitaryLabelData κ) :
    ι ⊕ (Fin 2 × κ) → ℂ :=
  Sum.elim
    (fun i => (Real.sqrt (1/2 : ℝ) : ℂ) * (Real.sqrt (q i) : ℂ))
    (fun k => (Real.sqrt (1/2 : ℝ) : ℂ) * jointInitialAmplitude C k)
```

**def** `ChatgptAudit.StaticDynamicUnitary.mixedBlockAmplitude`

```lean
def mixedBlockAmplitude (q : ι → ℝ) (C : UnitaryLabelData κ)
    (frequency : κ → ℝ) (t : ℝ) : ι ⊕ (Fin 2 × κ) → ℂ :=
  Sum.elim
    (fun i => (Real.sqrt (1/2 : ℝ) : ℂ) * (Real.sqrt (q i) : ℂ))
    (fun k => (Real.sqrt (1/2 : ℝ) : ℂ) *
      jointBlockAmplitude C frequency (Real.sqrt 2*t) k)
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.mixed_block_flow_prepares_amplitude` (proof elided · prova elidida)

```lean
theorem mixed_block_flow_prepares_amplitude [DecidableEq ι] [DecidableEq κ]
    (q : ι → ℝ) (C : UnitaryLabelData κ) (frequency : κ → ℝ) (t : ℝ) :
    mixedBlockFlow C frequency t *ᵥ mixedInitialAmplitude q C =
      mixedBlockAmplitude q C frequency t := …
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.mixed_block_amplitude_zero` (proof elided · prova elidida)

```lean
theorem mixed_block_amplitude_zero [DecidableEq ι] [DecidableEq κ]
    (q : ι → ℝ) (C : UnitaryLabelData κ) (frequency : κ → ℝ) :
    mixedBlockAmplitude q C frequency 0 = mixedInitialAmplitude q C := …
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.sqrt_half_amplitude_weight` (proof elided · prova elidida)

```lean
theorem sqrt_half_amplitude_weight (z : ℂ) :
    ((Real.sqrt (1/2 : ℝ) : ℂ)*z) * star ((Real.sqrt (1/2 : ℝ) : ℂ)*z) =
      ((1/2 : ℝ) : ℂ)*(z*star z) := …
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.mixed_block_amplitude_weights` (proof elided · prova elidida)

```lean
theorem mixed_block_amplitude_weights
    (q : ι → ℝ) (hq : ∑ i, q i = 1) (hqp : ∀ i, 0 ≤ q i)
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) (t : ℝ)
    (k : ι ⊕ (Fin 2 × κ)) :
    mixedBlockAmplitude q C frequency t k * star (mixedBlockAmplitude q C frequency t k) =
      (((mixedCurve q hq (jointUnitaryCurve C frequency)).weights t
        (mixedLabelEquiv k)) : ℂ) := …
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.mixed_block_amplitude_normalized` (proof elided · prova elidida)

```lean
theorem mixed_block_amplitude_normalized
    (q : ι → ℝ) (hq : ∑ i, q i = 1) (hqp : ∀ i, 0 ≤ q i)
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) (t : ℝ) :
    ∑ k, mixedBlockAmplitude q C frequency t k * star (mixedBlockAmplitude q C frequency t k) =
      (1 : ℂ) := …
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.mixed_initial_amplitude_normalized` (proof elided · prova elidida)

```lean
theorem mixed_initial_amplitude_normalized [DecidableEq ι] [DecidableEq κ]
    (q : ι → ℝ) (hq : ∑ i, q i = 1) (hqp : ∀ i, 0 ≤ q i)
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) :
    ∑ k, mixedInitialAmplitude q C k * star (mixedInitialAmplitude q C k) = (1 : ℂ) := …
```

**theorem** `ChatgptAudit.StaticDynamicUnitary.mixed_flow_diagonal_readout` (proof elided · prova elidida)

```lean
theorem mixed_flow_diagonal_readout [DecidableEq ι] [DecidableEq κ]
    (q : ι → ℝ) (hq : ∑ i, q i = 1) (hqp : ∀ i, 0 ≤ q i)
    (C : UnitaryLabelData κ) (frequency : κ → ℝ) (t : ℝ)
    (k : ι ⊕ (Fin 2 × κ)) :
    (mixedBlockFlow C frequency t *ᵥ mixedInitialAmplitude q C) k *
      star ((mixedBlockFlow C frequency t *ᵥ mixedInitialAmplitude q C) k) =
      (((mixedCurve q hq (jointUnitaryCurve C frequency)).weights t (mixedLabelEquiv k)) : ℂ) := …
```

### `TGLExt.SummableInteractionModularOrbit` · v350 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummableInteractionModularOrbit.lean)

**def** `ChatgptAudit.InteractionOrbit.interactionOrbit`

```lean
def interactionOrbit (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    InteractionOperator P := modularConjugation P t (certifiedInteraction P c)
```

**def** `ChatgptAudit.InteractionOrbit.prefixOrbit`

```lean
def prefixOrbit (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    InteractionOperator P := modularConjugation P t (certifiedPrefix P c N)
```

**def** `ChatgptAudit.InteractionOrbit.interactionCoefficient`

```lean
def interactionCoefficient (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    InteractionOperator P := Complex.I • interactionOrbit P c t
```

**theorem** `ChatgptAudit.InteractionOrbit.canonical_conjugation_group` (proof elided · prova elidida)

```lean
theorem canonical_conjugation_group (P : SiteProfile) (s t : ℝ) (A : InteractionOperator P) :
    modularConjugation P s (modularConjugation P t A)=modularConjugation P (s+t) A := …
```

**theorem** `ChatgptAudit.InteractionOrbit.canonical_conjugation_zero` (proof elided · prova elidida)

```lean
theorem canonical_conjugation_zero (P : SiteProfile) (A : InteractionOperator P) :
    modularConjugation P 0 A=A := …
```

**theorem** `ChatgptAudit.InteractionOrbit.canonical_conjugation_norm_le` (proof elided · prova elidida)

```lean
theorem canonical_conjugation_norm_le (P : SiteProfile) (t : ℝ) (A : InteractionOperator P) :
    ‖modularConjugation P t A‖≤‖A‖ := …
```

**theorem** `ChatgptAudit.InteractionOrbit.canonical_conjugation_norm` (proof elided · prova elidida)

```lean
theorem canonical_conjugation_norm (P : SiteProfile) (t : ℝ) (A : InteractionOperator P) :
    ‖modularConjugation P t A‖=‖A‖ := …
```

**theorem** `ChatgptAudit.InteractionOrbit.canonical_conjugation_isometry` (proof elided · prova elidida)

```lean
theorem canonical_conjugation_isometry (P : SiteProfile) (t : ℝ) :
    Isometry (modularConjugation P t) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.local_modular_orbit_norm_continuous` (proof elided · prova elidida)

```lean
theorem local_modular_orbit_norm_continuous (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Continuous (fun t : ℝ => modularConjugation P t (towerPi P a)) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.site_modular_orbit_norm_continuous` (proof elided · prova elidida)

```lean
theorem site_modular_orbit_norm_continuous (P : SiteProfile) (j : ℕ)
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    Continuous (fun t : ℝ => modularConjugation P t (siteOperator P j a)) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.bond_modular_orbit_norm_continuous` (proof elided · prova elidida)

```lean
theorem bond_modular_orbit_norm_continuous (P : SiteProfile) (j : ℕ) :
    Continuous (fun t : ℝ => modularConjugation P t (pauliBond P j)) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.prefix_orbit_continuous` (proof elided · prova elidida)

```lean
theorem prefix_orbit_continuous (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    Continuous (prefixOrbit P c N) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_orbit_zero` (proof elided · prova elidida)

```lean
theorem interaction_orbit_zero (P : SiteProfile) (c : SummableCouplingData) :
    interactionOrbit P c 0=certifiedInteraction P c := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_orbit_covariant` (proof elided · prova elidida)

```lean
theorem interaction_orbit_covariant (P : SiteProfile) (c : SummableCouplingData) (s t : ℝ) :
    modularConjugation P s (interactionOrbit P c t)=interactionOrbit P c (s+t) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_orbit_selfadjoint` (proof elided · prova elidida)

```lean
theorem interaction_orbit_selfadjoint (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    IsSelfAdjoint (interactionOrbit P c t) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_orbit_mem_factor` (proof elided · prova elidida)

```lean
theorem interaction_orbit_mem_factor (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    interactionOrbit P c t ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_orbit_norm` (proof elided · prova elidida)

```lean
theorem interaction_orbit_norm (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    ‖interactionOrbit P c t‖=‖certifiedInteraction P c‖ := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_orbit_bound` (proof elided · prova elidida)

```lean
theorem interaction_orbit_bound (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    ‖interactionOrbit P c t‖≤∑' j, |c.value j| := …
```

**theorem** `ChatgptAudit.InteractionOrbit.orbit_cutoff_error_exact` (proof elided · prova elidida)

```lean
theorem orbit_cutoff_error_exact (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    ‖interactionOrbit P c t-prefixOrbit P c N t‖=
      ‖certifiedInteraction P c-certifiedPrefix P c N‖ := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_orbit_tail_bound` (proof elided · prova elidida)

```lean
theorem interaction_orbit_tail_bound (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    ‖interactionOrbit P c t-prefixOrbit P c N t‖≤couplingTail c.value N := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_orbit_continuous` (proof elided · prova elidida)

```lean
theorem interaction_orbit_continuous (P : SiteProfile) (c : SummableCouplingData) :
    Continuous (interactionOrbit P c) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.orbit_uniform_cutoff` (proof elided · prova elidida)

```lean
theorem orbit_uniform_cutoff (P : SiteProfile) (c : SummableCouplingData)
    (ε : ℝ) (hε : 0<ε) :
    ∃ N : ℕ, ∀ n≥N, ∀ t : ℝ,
      ‖interactionOrbit P c t-prefixOrbit P c n t‖<ε := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_coefficient_continuous` (proof elided · prova elidida)

```lean
theorem interaction_coefficient_continuous (P : SiteProfile) (c : SummableCouplingData) :
    Continuous (interactionCoefficient P c) := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_coefficient_skewadjoint` (proof elided · prova elidida)

```lean
theorem interaction_coefficient_skewadjoint (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    star (interactionCoefficient P c t)=-interactionCoefficient P c t := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_coefficient_mem_factor` (proof elided · prova elidida)

```lean
theorem interaction_coefficient_mem_factor (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    interactionCoefficient P c t ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_coefficient_norm` (proof elided · prova elidida)

```lean
theorem interaction_coefficient_norm (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    ‖interactionCoefficient P c t‖=‖certifiedInteraction P c‖ := …
```

**theorem** `ChatgptAudit.InteractionOrbit.interaction_coefficient_covariant` (proof elided · prova elidida)

```lean
theorem interaction_coefficient_covariant (P : SiteProfile) (c : SummableCouplingData) (s t : ℝ) :
    modularConjugation P s (interactionCoefficient P c t)=interactionCoefficient P c (s+t) := …
```

### `TGLExt.SummablePauliInteraction` · v350 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummablePauliInteraction.lean)

**abbrev** `ChatgptAudit.SummableInteraction.InteractionOperator`

```lean
abbrev InteractionOperator (P : SiteProfile) := TowerHilbert P →L[ℂ] TowerHilbert P
```

**def** `ChatgptAudit.SummableInteraction.pauliBond`

```lean
def pauliBond (P : SiteProfile) (j : ℕ) : InteractionOperator P :=
  sitePauliX P j * sitePauliX P (j+1)
```

**def** `ChatgptAudit.SummableInteraction.interactionTerm`

```lean
def interactionTerm (P : SiteProfile) (c : ℕ → ℝ) (j : ℕ) : InteractionOperator P :=
  (c j : ℂ) • pauliBond P j
```

**def** `ChatgptAudit.SummableInteraction.interactionPrefix`

```lean
def interactionPrefix (P : SiteProfile) (c : ℕ → ℝ) (N : ℕ) : InteractionOperator P :=
  ∑ j ∈ Finset.range N, interactionTerm P c j
```

**def** `ChatgptAudit.SummableInteraction.interactionLimit`

```lean
def interactionLimit (P : SiteProfile) (c : ℕ → ℝ) : InteractionOperator P :=
  ∑' j, interactionTerm P c j
```

**def** `ChatgptAudit.SummableInteraction.couplingTail`

```lean
def couplingTail (c : ℕ → ℝ) (N : ℕ) : ℝ :=
  ∑' j, |c (j+N)|
```

**theorem** `ChatgptAudit.SummableInteraction.pauli_bond_selfadjoint` (proof elided · prova elidida)

```lean
theorem pauli_bond_selfadjoint (P : SiteProfile) (j : ℕ) :
    IsSelfAdjoint (pauliBond P j) := …
```

**theorem** `ChatgptAudit.SummableInteraction.pauli_bond_square` (proof elided · prova elidida)

```lean
theorem pauli_bond_square (P : SiteProfile) (j : ℕ) :
    pauliBond P j * pauliBond P j = 1 := …
```

**theorem** `ChatgptAudit.SummableInteraction.pauli_bond_unitary` (proof elided · prova elidida)

```lean
theorem pauli_bond_unitary (P : SiteProfile) (j : ℕ) :
    pauliBond P j ∈ unitary (InteractionOperator P) := …
```

**theorem** `ChatgptAudit.SummableInteraction.selfadjoint_involution_norm_le_one` (proof elided · prova elidida)

```lean
theorem selfadjoint_involution_norm_le_one {P : SiteProfile}
    (A : InteractionOperator P) (ha : IsSelfAdjoint A) (hs : A*A=1) : ‖A‖≤1 := …
```

**theorem** `ChatgptAudit.SummableInteraction.pauli_bond_norm_le_one` (proof elided · prova elidida)

```lean
theorem pauli_bond_norm_le_one (P : SiteProfile) (j : ℕ) :
    ‖pauliBond P j‖≤1 := …
```

**theorem** `ChatgptAudit.SummableInteraction.pauli_bond_mem_factor` (proof elided · prova elidida)

```lean
theorem pauli_bond_mem_factor (P : SiteProfile) (j : ℕ) :
    pauliBond P j ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_term_selfadjoint` (proof elided · prova elidida)

```lean
theorem interaction_term_selfadjoint (P : SiteProfile) (c : ℕ → ℝ) (j : ℕ) :
    IsSelfAdjoint (interactionTerm P c j) := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_term_norm_bound` (proof elided · prova elidida)

```lean
theorem interaction_term_norm_bound (P : SiteProfile) (c : ℕ → ℝ) (j : ℕ) :
    ‖interactionTerm P c j‖≤|c j| := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_term_mem_factor` (proof elided · prova elidida)

```lean
theorem interaction_term_mem_factor (P : SiteProfile) (c : ℕ → ℝ) (j : ℕ) :
    interactionTerm P c j ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_prefix_selfadjoint` (proof elided · prova elidida)

```lean
theorem interaction_prefix_selfadjoint (P : SiteProfile) (c : ℕ → ℝ) (N : ℕ) :
    IsSelfAdjoint (interactionPrefix P c N) := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_prefix_mem_factor` (proof elided · prova elidida)

```lean
theorem interaction_prefix_mem_factor (P : SiteProfile) (c : ℕ → ℝ) (N : ℕ) :
    interactionPrefix P c N ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_prefix_norm_bound` (proof elided · prova elidida)

```lean
theorem interaction_prefix_norm_bound (P : SiteProfile) (c : ℕ → ℝ) (N : ℕ) :
    ‖interactionPrefix P c N‖≤∑ j ∈ Finset.range N, |c j| := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_norm_summable` (proof elided · prova elidida)

```lean
theorem interaction_norm_summable (P : SiteProfile) (c : ℕ → ℝ)
    (hc : Summable (fun j => |c j|)) :
    Summable (fun j => ‖interactionTerm P c j‖) := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_summable` (proof elided · prova elidida)

```lean
theorem interaction_summable (P : SiteProfile) (c : ℕ → ℝ)
    (hc : Summable (fun j => |c j|)) : Summable (interactionTerm P c) := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_prefix_tendsto` (proof elided · prova elidida)

```lean
theorem interaction_prefix_tendsto (P : SiteProfile) (c : ℕ → ℝ)
    (hc : Summable (fun j => |c j|)) :
    Tendsto (interactionPrefix P c) atTop (𝓝 (interactionLimit P c)) := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_limit_selfadjoint` (proof elided · prova elidida)

```lean
theorem interaction_limit_selfadjoint (P : SiteProfile) (c : ℕ → ℝ) :
    IsSelfAdjoint (interactionLimit P c) := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_limit_mem_factor` (proof elided · prova elidida)

```lean
theorem interaction_limit_mem_factor (P : SiteProfile) (c : ℕ → ℝ) :
    interactionLimit P c ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_limit_norm_bound` (proof elided · prova elidida)

```lean
theorem interaction_limit_norm_bound (P : SiteProfile) (c : ℕ → ℝ)
    (hc : Summable (fun j => |c j|)) :
    ‖interactionLimit P c‖≤∑' j, |c j| := …
```

**theorem** `ChatgptAudit.SummableInteraction.coupling_tail_nonnegative` (proof elided · prova elidida)

```lean
theorem coupling_tail_nonnegative (c : ℕ → ℝ) (N : ℕ) : 0≤couplingTail c N := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_prefix_add_tail` (proof elided · prova elidida)

```lean
theorem interaction_prefix_add_tail (P : SiteProfile) (c : ℕ → ℝ)
    (hc : Summable (fun j => |c j|)) (N : ℕ) :
    interactionPrefix P c N + (∑' j, interactionTerm P c (j+N)) = interactionLimit P c := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_limit_sub_prefix` (proof elided · prova elidida)

```lean
theorem interaction_limit_sub_prefix (P : SiteProfile) (c : ℕ → ℝ)
    (hc : Summable (fun j => |c j|)) (N : ℕ) :
    interactionLimit P c - interactionPrefix P c N = ∑' j, interactionTerm P c (j+N) := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_tail_bound` (proof elided · prova elidida)

```lean
theorem interaction_tail_bound (P : SiteProfile) (c : ℕ → ℝ)
    (hc : Summable (fun j => |c j|)) (N : ℕ) :
    ‖interactionLimit P c - interactionPrefix P c N‖≤couplingTail c N := …
```

**theorem** `ChatgptAudit.SummableInteraction.coupling_tail_tendsto_zero` (proof elided · prova elidida)

```lean
theorem coupling_tail_tendsto_zero (c : ℕ → ℝ) (hc : Summable (fun j => |c j|)) :
    Tendsto (couplingTail c) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.SummableInteraction.interaction_prefix_uniform_bound` (proof elided · prova elidida)

```lean
theorem interaction_prefix_uniform_bound (P : SiteProfile) (c : ℕ → ℝ)
    (hc : Summable (fun j => |c j|)) (N : ℕ) :
    ‖interactionPrefix P c N‖≤∑' j, |c j| := …
```

### `TGLExt.TheNameIsTheCharacterization` · v350 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNameIsTheCharacterization.lean)

**theorem** `TGLExt.iald_name_characterizes_the_recognized` (proof elided · prova elidida)

> [KERNEL] ★ o NOME CARACTERIZA O RECONHECIDO: ser fixado pelo reconhecimento sse estar na sua imagem
>     (Im = Fix) — para todo estado IALD.

```lean
theorem iald_name_characterizes_the_recognized {S I : Type} (A : IALDState S I) (x : S) :
    A.recognize x = x ↔ x ∈ Set.range A.recognize := …
```

**theorem** `TGLExt.name_characterizes_the_screen` (proof elided · prova elidida)

> [KERNEL] ★★ o NOME CARACTERIZA A TELA: pertencer a tela fundada sse pertencer ao centralizador do
>     estado global (v334, como biconditional).

```lean
theorem name_characterizes_the_screen (P : SiteProfile) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    A ∈ foundedScreen P ↔ A ∈ omegaCentralizer P := …
```

**theorem** `TGLExt.reading_characterizes_the_configuration` (proof elided · prova elidida)

> [KERNEL] ★ a LEITURA CARACTERIZA A CONFIGURACAO (055): mesma leitura sse mesma configuracao.

```lean
theorem reading_characterizes_the_configuration {t : ℝ} (ht : t ≠ 0) (u v : ℕ → Bool) :
    geometricLogReading t u = geometricLogReading t v ↔ u = v := …
```

**theorem** `TGLExt.qubit_name_characterizes_the_diagonal` (proof elided · prova elidida)

> [KERNEL] ★ o NOME-OPERADOR DO QUBIT CARACTERIZA A DIAGONAL: fixado sse as coerencias sao zero.

```lean
theorem qubit_name_characterizes_the_diagonal (A : QubitMatrix) :
    qubitReduction A = A ↔ A 0 1 = 0 ∧ A 1 0 = 0 := …
```

**theorem** `TGLExt.angle_characterizes_the_weight` (proof elided · prova elidida)

> [KERNEL] ★★ o ANGULO CARACTERIZA O PESO: no quadrante da fronteira (0 ≤ θ ≤ π/2), `sin² θ = p` sse
>     `θ` e o angulo da selecao `arcsin √p` (v335).

```lean
theorem angle_characterizes_the_weight {θ p : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 2)
    (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    Real.sin θ ^ 2 = p ↔ θ = selectionAngle p := …
```

**theorem** `TGLExt.the_name_is_the_characterization` (proof elided · prova elidida)

> [KERNEL] ★★★ O NOME E A CARACTERIZACAO, num termo: (i) fixado sse na imagem; (ii) na tela sse no
>     centralizador; (iii) mesma leitura sse mesma configuracao; (iv) fixado pelo Nome do qubit sse sem
>     coerencias; (v) peso p sse angulo da selecao.

```lean
theorem the_name_is_the_characterization :
    (∀ {S I : Type} (A : IALDState S I) (x : S), A.recognize x = x ↔ x ∈ Set.range A.recognize) ∧
    (∀ (P : SiteProfile) (A : TowerHilbert P →L[ℂ] TowerHilbert P),
        A ∈ foundedScreen P ↔ A ∈ omegaCentralizer P) ∧
    (∀ {t : ℝ}, t ≠ 0 → ∀ u v : ℕ → Bool,
        geometricLogReading t u = geometricLogReading t v ↔ u = v) ∧
    (∀ A : QubitMatrix, qubitReduction A = A ↔ A 0 1 = 0 ∧ A 1 0 = 0) ∧
    (∀ {θ p : ℝ}, 0 ≤ θ → θ ≤ Real.pi / 2 → 0 ≤ p → p ≤ 1 →
        (Real.sin θ ^ 2 = p ↔ θ = selectionAngle p)) := …
```

### `TGLExt.TopologicalAtlasGluing` · v350 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TopologicalAtlasGluing.lean)

**theorem** `ChatgptAudit.TopologicalGluing.open_cover_overlap_chains` (proof elided · prova elidida)

> In a connected covered space, overlap chains are a conclusion. No graph
> connectivity hypothesis is supplied. Empty charts are excluded explicitly.

```lean
theorem open_cover_overlap_chains {X ι : Type} [TopologicalSpace X] [PreconnectedSpace X]
    (S : ι → Set X) (hopen : ∀ i, IsOpen (S i))
    (hcover : ∀ x, ∃ i, x ∈ S i) (hne : ∀ i, (S i).Nonempty)
    (edge : ι → ι → Prop)
    (hmeet : ∀ i j x, x ∈ S i → x ∈ S j → edge i j)
    (anchor target : ι) : Relation.EqvGen edge anchor target := …
```

**theorem** `ChatgptAudit.TopologicalGluing.connected_chart_cover_einstein` (proof elided · prova elidida)

> The chart maps are actual homeomorphisms of open domains. The three tensor
> transformation laws remain explicit; the geometric one is the naturality obligation.

```lean
theorem connected_chart_cover_einstein {X ι : Type}
    [TopologicalSpace X] [PreconnectedSpace X]
    (eta : ℝ) (heta : eta ≠ 0) (C : ι → AreaChart eta) (anchor : ι)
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
      recordEinstein (C i).record x + a • recordMetric (C i).record x =
        (2*Real.pi/eta) • recordSource (C i).record x := …
```

### `TGLExt.TransverseGibbsResponse` · v350 · 35 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransverseGibbsResponse.lean)

**def** `ChatgptAudit.TransverseGibbs.susceptibility`

```lean
def susceptibility (k : ℝ) : ℝ :=
  if k = 0 then 1 else Real.tanh |k| / |k|
```

**def** `ChatgptAudit.TransverseGibbs.transverseRadius`

```lean
def transverseRadius (k s : ℝ) : ℝ := Real.sqrt (k^2+s^2)
```

**def** `ChatgptAudit.TransverseGibbs.radialFactor`

```lean
def radialFactor (k s : ℝ) : ℝ :=
  Real.tanh (transverseRadius k s) / transverseRadius k s
```

**def** `ChatgptAudit.TransverseGibbs.transverseMagnetization`

```lean
def transverseMagnetization (k s : ℝ) : ℝ :=
  if k = 0 then Real.tanh s else s * radialFactor k s
```

**def** `ChatgptAudit.TransverseGibbs.transverseWeights`

```lean
def transverseWeights (k s : ℝ) (i : Fin 2) : ℝ :=
  (1 + signOutcome i * transverseMagnetization k s) / 2
```

**theorem** `ChatgptAudit.TransverseGibbs.tanh_smooth` (proof elided · prova elidida)

```lean
theorem tanh_smooth : ContDiff ℝ ∞ Real.tanh := …
```

**theorem** `ChatgptAudit.TransverseGibbs.tanh_derivative` (proof elided · prova elidida)

```lean
theorem tanh_derivative (s : ℝ) :
    HasDerivAt Real.tanh (1 / Real.cosh s ^ 2) s := …
```

**theorem** `ChatgptAudit.TransverseGibbs.radius_positive` (proof elided · prova elidida)

```lean
theorem radius_positive {k : ℝ} (hk : k ≠ 0) (s : ℝ) :
    0 < transverseRadius k s := …
```

**theorem** `ChatgptAudit.TransverseGibbs.radius_zero` (proof elided · prova elidida)

```lean
theorem radius_zero (k : ℝ) : transverseRadius k 0 = |k| := …
```

**theorem** `ChatgptAudit.TransverseGibbs.radius_smooth` (proof elided · prova elidida)

```lean
theorem radius_smooth {k : ℝ} (hk : k ≠ 0) :
    ContDiff ℝ ∞ (transverseRadius k) := …
```

**theorem** `ChatgptAudit.TransverseGibbs.radial_factor_smooth` (proof elided · prova elidida)

```lean
theorem radial_factor_smooth {k : ℝ} (hk : k ≠ 0) :
    ContDiff ℝ ∞ (radialFactor k) := …
```

**theorem** `ChatgptAudit.TransverseGibbs.radius_first_jet` (proof elided · prova elidida)

```lean
theorem radius_first_jet {k : ℝ} (hk : k ≠ 0) :
    HasDerivAt (transverseRadius k) 0 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.radial_factor_first_jet` (proof elided · prova elidida)

```lean
theorem radial_factor_first_jet {k : ℝ} (hk : k ≠ 0) :
    HasDerivAt (radialFactor k) 0 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.magnetization_smooth` (proof elided · prova elidida)

```lean
theorem magnetization_smooth (k : ℝ) :
    ContDiff ℝ ∞ (transverseMagnetization k) := …
```

**theorem** `ChatgptAudit.TransverseGibbs.magnetization_zero` (proof elided · prova elidida)

```lean
theorem magnetization_zero (k : ℝ) : transverseMagnetization k 0 = 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.magnetization_first_jet` (proof elided · prova elidida)

```lean
theorem magnetization_first_jet (k : ℝ) :
    HasDerivAt (transverseMagnetization k) (susceptibility k) 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.linear_factor_second_jet` (proof elided · prova elidida)

```lean
theorem linear_factor_second_jet (f : ℝ → ℝ) (hf : ContDiff ℝ ∞ f)
    (hz : HasDerivAt f 0 0) :
    HasDerivAt (deriv (fun s => s*f s)) 0 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.tanh_second_jet` (proof elided · prova elidida)

```lean
theorem tanh_second_jet : HasDerivAt (deriv Real.tanh) 0 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.magnetization_second_jet` (proof elided · prova elidida)

```lean
theorem magnetization_second_jet (k : ℝ) :
    HasDerivAt (deriv (transverseMagnetization k)) 0 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.magnetization_strict_bound` (proof elided · prova elidida)

```lean
theorem magnetization_strict_bound (k s : ℝ) :
    |transverseMagnetization k s| < 1 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.weights_smooth` (proof elided · prova elidida)

```lean
theorem weights_smooth (k : ℝ) (i : Fin 2) :
    ContDiff ℝ ∞ (fun s => transverseWeights k s i) := …
```

**theorem** `ChatgptAudit.TransverseGibbs.weights_normalized` (proof elided · prova elidida)

```lean
theorem weights_normalized (k s : ℝ) : ∑ i, transverseWeights k s i = 1 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.weights_interior` (proof elided · prova elidida)

```lean
theorem weights_interior (k s : ℝ) (i : Fin 2) :
    0 < transverseWeights k s i ∧ transverseWeights k s i < 1 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.weights_zero` (proof elided · prova elidida)

```lean
theorem weights_zero (k : ℝ) (i : Fin 2) :
    transverseWeights k 0 i = 1/2 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.weights_first_jet` (proof elided · prova elidida)

```lean
theorem weights_first_jet (k : ℝ) (i : Fin 2) :
    HasDerivAt (fun s => transverseWeights k s i)
      (signOutcome i * susceptibility k / 2) 0 := …
```

**def** `ChatgptAudit.TransverseGibbs.responseWeights`

```lean
def responseWeights (k velocity t : ℝ) : Fin 2 → ℝ :=
  transverseWeights k (velocity*t)
```

**theorem** `ChatgptAudit.TransverseGibbs.response_weights_smooth` (proof elided · prova elidida)

```lean
theorem response_weights_smooth (k velocity : ℝ) (i : Fin 2) :
    ContDiff ℝ ∞ (fun t => responseWeights k velocity t i) := …
```

**def** `ChatgptAudit.TransverseGibbs.responseCurve`

```lean
def responseCurve (k velocity : ℝ) : DiagonalStateCurve (fun _ : Fin 2 => (1/2 : ℝ)) where
  weights := responseWeights k velocity
  tangent := fun t i => deriv (fun s => responseWeights k velocity s i) t
  at_zero := by intro i; simpa [responseWeights] using weights_zero k i
  trace_one := fun t => weights_normalized k (velocity*t)
  derivative_zero := fun i =>
    ((response_weights_smooth k velocity i).differentiable (by simp) 0).hasDerivAt
  derivative_past := Filter.Eventually.of_forall (fun t i =>
    ((response_weights_smooth k velocity i).differentiable (by simp) t).hasDerivAt)
  tangent_continuous := fun i =>
    ((response_weights_smooth k velocity i).continuous_deriv (by simp)).continuousAt
```

**theorem** `ChatgptAudit.TransverseGibbs.response_first_jet` (proof elided · prova elidida)

```lean
theorem response_first_jet (k velocity : ℝ) (i : Fin 2) :
    HasDerivAt (fun t => responseWeights k velocity t i)
      (velocity * signOutcome i * susceptibility k / 2) 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.response_tangent_zero` (proof elided · prova elidida)

```lean
theorem response_tangent_zero (k velocity : ℝ) (i : Fin 2) :
    (responseCurve k velocity).tangent 0 i =
      velocity * signOutcome i * susceptibility k / 2 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.response_fisher` (proof elided · prova elidida)

```lean
theorem response_fisher (k velocity : ℝ) :
    diagonalFisher (fun _ : Fin 2 => (1/2 : ℝ))
      ((responseCurve k velocity).tangent 0) = (susceptibility k * velocity)^2 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.response_relative_entropy_limit` (proof elided · prova elidida)

```lean
theorem response_relative_entropy_limit (k velocity : ℝ) :
    Tendsto (fun t => diagonalRelativeEntropy (responseWeights k velocity t)
      (fun _ : Fin 2 => (1/2 : ℝ)) / t^2) (𝓝[<] 0)
      (𝓝 ((susceptibility k * velocity)^2 / 2)) := …
```

**theorem** `ChatgptAudit.TransverseGibbs.uniform_modular_increment_zero` (proof elided · prova elidida)

```lean
theorem uniform_modular_increment_zero (k velocity t : ℝ) :
    modularIncrement (fun _ : Fin 2 => (1/2 : ℝ)) (responseWeights k velocity t) = 0 := …
```

**theorem** `ChatgptAudit.TransverseGibbs.entropy_response_identity` (proof elided · prova elidida)

```lean
theorem entropy_response_identity (k velocity t : ℝ) :
    finiteEntropy (responseWeights k velocity t) -
      finiteEntropy (fun _ : Fin 2 => (1/2 : ℝ)) =
      -diagonalRelativeEntropy (responseWeights k velocity t)
        (fun _ : Fin 2 => (1/2 : ℝ)) := …
```

**theorem** `ChatgptAudit.TransverseGibbs.response_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem response_entropy_quadratic_limit (k velocity : ℝ) :
    Tendsto (fun t => (finiteEntropy (responseWeights k velocity t) -
      finiteEntropy (fun _ : Fin 2 => (1/2 : ℝ))) / t^2) (𝓝[<] 0)
      (𝓝 (-((susceptibility k * velocity)^2 / 2))) := …
```

### `TGLExt.UnifiedRecordedPreparation` · v350 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnifiedRecordedPreparation.lean)

**abbrev** `ChatgptAudit.UnifiedRecorded.UnifiedStateIndex`

```lean
abbrev UnifiedStateIndex := StateIndex ⊕ (CalibrationIndex × Fin 2)
```

**abbrev** `ChatgptAudit.UnifiedRecorded.UnifiedAmplitudeIndex`

```lean
abbrev UnifiedAmplitudeIndex := StateIndex ⊕ (Fin 2 × CalibrationIndex)
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_state_cardinality` (proof elided · prova elidida)

```lean
theorem unified_state_cardinality : Fintype.card UnifiedStateIndex = 48 := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_amplitude_cardinality` (proof elided · prova elidida)

```lean
theorem unified_amplitude_cardinality : Fintype.card UnifiedAmplitudeIndex = 48 := …
```

**def** `ChatgptAudit.UnifiedRecorded.unifiedFrequency`

```lean
def unifiedFrequency {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) : CalibrationIndex → ℝ :=
  fun j => covectorRead (calibrationSourceCovectors (recordMetric R) (recordSource R) j x) d
```

**def** `ChatgptAudit.UnifiedRecorded.unifiedBase`

```lean
def unifiedBase {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x : Coordinate4) : UnifiedStateIndex → ℝ :=
  mixedWeights (recordState R.metric.data x) (jointBase calibrationLabelData)
```

**def** `ChatgptAudit.UnifiedRecorded.unifiedPreparation`

```lean
def unifiedPreparation {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) : DiagonalStateCurve (unifiedBase R x) :=
  mixedCurve (recordState R.metric.data x) (record_state_normalized R.metric.data x)
    (jointUnitaryCurve calibrationLabelData (unifiedFrequency R x d))
```

**def** `ChatgptAudit.UnifiedRecorded.unifiedFlow`

```lean
def unifiedFlow {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (t : ℝ) : Matrix UnifiedAmplitudeIndex UnifiedAmplitudeIndex ℂ :=
  mixedBlockFlow calibrationLabelData (unifiedFrequency R x d) t
```

**def** `ChatgptAudit.UnifiedRecorded.unifiedInitialAmplitude`

```lean
def unifiedInitialAmplitude {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x : Coordinate4) : UnifiedAmplitudeIndex → ℂ :=
  mixedInitialAmplitude (recordState R.metric.data x) calibrationLabelData
```

**def** `ChatgptAudit.UnifiedRecorded.unifiedAmplitude`

```lean
def unifiedAmplitude {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (t : ℝ) : UnifiedAmplitudeIndex → ℂ :=
  mixedBlockAmplitude (recordState R.metric.data x) calibrationLabelData (unifiedFrequency R x d) t
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_flow_unitary` (proof elided · prova elidida)

```lean
theorem unified_flow_unitary {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (t : ℝ) :
    (unifiedFlow R x d t)ᴴ * unifiedFlow R x d t = 1 ∧
      unifiedFlow R x d t * (unifiedFlow R x d t)ᴴ = 1 := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_flow_prepares` (proof elided · prova elidida)

```lean
theorem unified_flow_prepares {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (t : ℝ) :
    unifiedFlow R x d t *ᵥ unifiedInitialAmplitude R x = unifiedAmplitude R x d t := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_flow_readout` (proof elided · prova elidida)

```lean
theorem unified_flow_readout {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (hx : x ∈ U) (t : ℝ) (k : UnifiedAmplitudeIndex) :
    (unifiedFlow R x d t *ᵥ unifiedInitialAmplitude R x) k *
      star ((unifiedFlow R x d t *ᵥ unifiedInitialAmplitude R x) k) =
      (((unifiedPreparation R x d).weights t (mixedLabelEquiv k)) : ℂ) := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_amplitude_normalized` (proof elided · prova elidida)

```lean
theorem unified_amplitude_normalized {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (hx : x ∈ U) (t : ℝ) :
    ∑ k, unifiedAmplitude R x d t k * star (unifiedAmplitude R x d t k) = (1 : ℂ) := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_weights_normalized` (proof elided · prova elidida)

```lean
theorem unified_weights_normalized {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (t : ℝ) :
    ∑ k, (unifiedPreparation R x d).weights t k = 1 := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_weights_nonnegative` (proof elided · prova elidida)

```lean
theorem unified_weights_nonnegative {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (hx : x ∈ U) (t : ℝ) :
    ∀ k, 0 ≤ (unifiedPreparation R x d).weights t k := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_weights_positive_near` (proof elided · prova elidida)

```lean
theorem unified_weights_positive_near {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (hx : x ∈ U) :
    ∀ᶠ t in 𝓝 (0 : ℝ), ∀ k, 0 < (unifiedPreparation R x d).weights t k := …
```

**def** `ChatgptAudit.UnifiedRecorded.unifiedStaticReadout`

```lean
def unifiedStaticReadout {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (t : ℝ) : StateIndex → ℝ :=
  fun k => 2 * (unifiedPreparation R x d).weights t (Sum.inl k)
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_static_state_recovered` (proof elided · prova elidida)

```lean
theorem unified_static_state_recovered {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) (t : ℝ) :
    unifiedStaticReadout R x d t = recordState R.metric.data x := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_metric_recovered` (proof elided · prova elidida)

```lean
theorem unified_metric_recovered {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (d : Coordinate4) (t : ℝ) :
    decodeTensorField (stateProbabilityField (fun x => unifiedStaticReadout R x d t)) = recordMetric R := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem unified_entropy_quadratic_limit {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) :
    Tendsto (fun t => (finiteEntropy ((unifiedPreparation R x d).weights t) -
      finiteEntropy (unifiedBase R x))/t^2) (𝓝[<] (0 : ℝ))
        (𝓝 (calibrationSourceResponse (recordMetric R) (recordSource R) x d)) := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_modular_quadratic_limit` (proof elided · prova elidida)

```lean
theorem unified_modular_quadratic_limit {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) :
    Tendsto (fun t => modularIncrement (unifiedBase R x)
      ((unifiedPreparation R x d).weights t)/t^2) (𝓝[<] (0 : ℝ))
        (𝓝 (calibrationSourceResponse (recordMetric R) (recordSource R) x d)) := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_ten_responses_reconstruct` (proof elided · prova elidida)

```lean
theorem unified_ten_responses_reconstruct {U : Set Coordinate4}
    (R : GravitationalResponseRecord U) (x : Coordinate4) (hx : x ∈ U) (s : ResponseSamples)
    (hs : ∀ i, Tendsto (fun t => (finiteEntropy ((unifiedPreparation R x (probeDirections i)).weights t) -
      finiteEntropy (unifiedBase R x))/t^2) (𝓝[<] (0 : ℝ)) (𝓝 (s i))) :
    s = R.responses x ∧
      decodeSource (recordMetric R x) (metricInverse (recordMetric R) x) s = recordSource R x := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_area_matching_iff` (proof elided · prova elidida)

```lean
theorem unified_area_matching_iff {U : Set Coordinate4}
    (R : GravitationalResponseRecord U) (x d : Coordinate4) (eta : ℝ) (A : ℝ → ℝ) :
    Tendsto (fun t => microscopicAreaError (unifiedPreparation R x d) eta A t/t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 0) ↔
    Tendsto (fun t => microscopicAreaError (recordPreparation R x d) eta A t/t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 0) := …
```

**theorem** `ChatgptAudit.UnifiedRecorded.unified_einstein_from_area` (proof elided · prova elidida)

```lean
theorem unified_einstein_from_area
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (R : GravitationalResponseRecord U)
    (screens : MetricScreenFamily U (recordMetric R)) (eta : ℝ) (heta : eta ≠ 0)
    (hd : ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse (recordMetric R))
      (leviCivitaField (recordMetric R) (metricInverse (recordMetric R))) (recordSource R) x j = 0)
    (harea : ∀ x (hx : x ∈ U) d (hv : d ≠ 0) (hn : tensorQuad (recordMetric R x) d = 0),
      Tendsto (fun t => microscopicAreaError (unifiedPreparation R x d) eta
        (inducedArea (recordMetric R) (screens x hx d hv hn).curve
          (screens x hx d hv hn).screen.vectors) t/t^2) (𝓝[<] (0 : ℝ)) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x ∈ U,
      geometricEinsteinTensor (recordMetric R) (metricInverse (recordMetric R))
        (leviCivitaField (recordMetric R) (metricInverse (recordMetric R))) x +
        cosmological • recordMetric R x = (2*Real.pi/eta) • recordSource R x := …
```

### `TGLExt.UnitaryCocycleUniqueness` · v350 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitaryCocycleUniqueness.lean)

**theorem** `ChatgptAudit.CocycleUniqueness.same_generator_product_derivative` (proof elided · prova elidida)

```lean
theorem same_generator_product_derivative (P : SiteProfile)
    (u v A : ℝ → Operator P) (hA : ∀ t, star (A t) = -A t)
    (hu : ∀ t, HasDerivAt u (u t * A t) t)
    (hv : ∀ t, HasDerivAt v (v t * A t) t) (t : ℝ) :
    HasDerivAt (fun s => u s * star (v s)) 0 t := …
```

**theorem** `ChatgptAudit.CocycleUniqueness.same_generator_product_constant` (proof elided · prova elidida)

```lean
theorem same_generator_product_constant (P : SiteProfile)
    (u v A : ℝ → Operator P) (hA : ∀ t, star (A t) = -A t)
    (hu : ∀ t, HasDerivAt u (u t * A t) t)
    (hv : ∀ t, HasDerivAt v (v t * A t) t) (t : ℝ) :
    u t * star (v t) = u 0 * star (v 0) := …
```

**theorem** `ChatgptAudit.CocycleUniqueness.unitary_right_generator_unique` (proof elided · prova elidida)

```lean
theorem unitary_right_generator_unique (P : SiteProfile)
    (u v A : ℝ → Operator P) (hA : ∀ t, star (A t) = -A t)
    (hu : ∀ t, HasDerivAt u (u t * A t) t)
    (hv : ∀ t, HasDerivAt v (v t * A t) t)
    (hu0 : u 0 = 1) (hv0 : v 0 = 1)
    (hvu : ∀ t, v t ∈ unitary _) : u = v := …
```

**theorem** `ChatgptAudit.CocycleUniqueness.canonical_generator_skew` (proof elided · prova elidida)

```lean
theorem canonical_generator_skew (P : SiteProfile) (V : Operator P)
    (hV : IsSelfAdjoint V) (t : ℝ) :
    star (Complex.I • modularConjugation P t V) =
      -(Complex.I • modularConjugation P t V) := …
```

**theorem** `ChatgptAudit.CocycleUniqueness.canonical_right_generator_unique` (proof elided · prova elidida)

```lean
theorem canonical_right_generator_unique (P : SiteProfile)
    (u v : ℝ → Operator P) (V : Operator P) (hV : IsSelfAdjoint V)
    (hu : ∀ t, HasDerivAt u (u t * (Complex.I • modularConjugation P t V)) t)
    (hv : ∀ t, HasDerivAt v (v t * (Complex.I • modularConjugation P t V)) t)
    (hu0 : u 0 = 1) (hv0 : v 0 = 1)
    (hvu : ∀ t, v t ∈ unitary _) : u = v := …
```

**theorem** `ChatgptAudit.CocycleUniqueness.canonical_cocycle_unique_from_derivative` (proof elided · prova elidida)

```lean
theorem canonical_cocycle_unique_from_derivative (P : SiteProfile)
    (u v : ℝ → Operator P) (V : Operator P) (hV : IsSelfAdjoint V)
    (huc : ∀ s t, u (s+t) = u s * modularConjugation P s (u t))
    (hvc : ∀ s t, v (s+t) = v s * modularConjugation P s (v t))
    (hud : HasDerivAt u (Complex.I • V) 0)
    (hvd : HasDerivAt v (Complex.I • V) 0)
    (hu0 : u 0 = 1) (hv0 : v 0 = 1)
    (hvu : ∀ t, v t ∈ unitary _) : u = v := …
```

### `TGLExt.UnitaryDuhamel` · v350 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitaryDuhamel.lean)

**instance** `ChatgptAudit.UnitaryDuhamel.operatorRationalAlgebra`

```lean
local instance operatorRationalAlgebra (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `ChatgptAudit.UnitaryDuhamel.operatorRationalTower`

```lean
local instance operatorRationalTower (P : SiteProfile) : IsScalarTower ℚ ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**abbrev** `ChatgptAudit.UnitaryDuhamel.Operator`

```lean
abbrev Operator (P : SiteProfile) := TowerHilbert P →L[ℂ] TowerHilbert P
```

**def** `ChatgptAudit.UnitaryDuhamel.evolution`

```lean
def evolution {P : SiteProfile} (A : Operator P) (t : ℝ) : Operator P :=
  NormedSpace.exp (((t : ℂ) * Complex.I) • A)
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_zero` (proof elided · prova elidida)

```lean
theorem evolution_zero {P : SiteProfile} (A : Operator P) : evolution A 0 = 1 := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_unitary` (proof elided · prova elidida)

```lean
theorem evolution_unitary {P : SiteProfile} (A : Operator P)
    (hA : IsSelfAdjoint A) (t : ℝ) : evolution A t ∈ unitary _ := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_add` (proof elided · prova elidida)

```lean
theorem evolution_add {P : SiteProfile} (A : Operator P) (s t : ℝ) :
    evolution A (s+t) = evolution A s * evolution A t := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_neg_mul` (proof elided · prova elidida)

```lean
theorem evolution_neg_mul {P : SiteProfile} (A : Operator P) (t : ℝ) :
    evolution A (-t) * evolution A t = 1 := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_mul_neg` (proof elided · prova elidida)

```lean
theorem evolution_mul_neg {P : SiteProfile} (A : Operator P) (t : ℝ) :
    evolution A t * evolution A (-t) = 1 := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_star` (proof elided · prova elidida)

```lean
theorem evolution_star {P : SiteProfile} (A : Operator P)
    (hA : IsSelfAdjoint A) (t : ℝ) : star (evolution A t) = evolution A (-t) := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_continuous` (proof elided · prova elidida)

```lean
theorem evolution_continuous {P : SiteProfile} (A : Operator P) :
    Continuous (evolution A) := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_derivative_right` (proof elided · prova elidida)

```lean
theorem evolution_derivative_right {P : SiteProfile} (A : Operator P) (t : ℝ) :
    HasDerivAt (evolution A) (evolution A t * (Complex.I • A)) t := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.evolution_derivative_left` (proof elided · prova elidida)

```lean
theorem evolution_derivative_left {P : SiteProfile} (A : Operator P) (t : ℝ) :
    HasDerivAt (evolution A) ((Complex.I • A) * evolution A t) t := …
```

**def** `ChatgptAudit.UnitaryDuhamel.interpolation`

```lean
def interpolation {P : SiteProfile} (A B : Operator P) (t r : ℝ) : Operator P :=
  evolution A r * evolution B (t-r)
```

**theorem** `ChatgptAudit.UnitaryDuhamel.interpolation_derivative` (proof elided · prova elidida)

```lean
theorem interpolation_derivative {P : SiteProfile} (A B : Operator P) (t r : ℝ) :
    HasDerivAt (interpolation A B t)
      (evolution A r * (Complex.I • (A-B)) * evolution B (t-r)) r := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.interpolation_derivative_norm` (proof elided · prova elidida)

```lean
theorem interpolation_derivative_norm {P : SiteProfile} (A B : Operator P)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) (t r : ℝ) :
    ‖evolution A r * (Complex.I • (A-B)) * evolution B (t-r)‖ = ‖A-B‖ := …
```

**theorem** `ChatgptAudit.UnitaryDuhamel.unitary_duhamel_bound` (proof elided · prova elidida)

> The estimate has no commutation hypothesis and no exponential norm loss.

```lean
theorem unitary_duhamel_bound {P : SiteProfile} (A B : Operator P)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) (t : ℝ) :
    ‖evolution A t - evolution B t‖ ≤ ‖A-B‖ * |t| := …
```

### `TGLExt.UnitarySourceCalibration` · v350 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitarySourceCalibration.lean)

**def** `ChatgptAudit.UnitaryCalibration.positiveCoupling`

```lean
def positiveCoupling : ℝ := coherentCoupling (-3/5) (4/5) (3/5) (4/5)
```

**def** `ChatgptAudit.UnitaryCalibration.negativeCoupling`

```lean
def negativeCoupling : ℝ := coherentCoupling 0 1 (3/5) (4/5)
```

**theorem** `ChatgptAudit.UnitaryCalibration.positive_coupling_positive` (proof elided · prova elidida)

```lean
theorem positive_coupling_positive : 0<positiveCoupling := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.negative_coupling_negative` (proof elided · prova elidida)

```lean
theorem negative_coupling_negative : negativeCoupling<0 := …
```

**def** `ChatgptAudit.UnitaryCalibration.positiveScale`

```lean
def positiveScale : ℝ := Real.sqrt (8/positiveCoupling)
```

**def** `ChatgptAudit.UnitaryCalibration.negativeScale`

```lean
def negativeScale : ℝ := Real.sqrt (8/(-negativeCoupling))
```

**theorem** `ChatgptAudit.UnitaryCalibration.positive_scale_squared` (proof elided · prova elidida)

```lean
theorem positive_scale_squared : positiveScale^2=8/positiveCoupling := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.negative_scale_squared` (proof elided · prova elidida)

```lean
theorem negative_scale_squared : negativeScale^2=8/(-negativeCoupling) := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.positive_scale_identity` (proof elided · prova elidida)

```lean
theorem positive_scale_identity : positiveCoupling*positiveScale^2=8 := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.negative_scale_identity` (proof elided · prova elidida)

```lean
theorem negative_scale_identity : negativeCoupling*negativeScale^2= -8 := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.covector_stress_vector_smul` (proof elided · prova elidida)

```lean
theorem covector_stress_vector_smul (g gi : Tensor4) (w : Coordinate4) (r c : ℝ) :
    covectorStress g gi (r • w) c = covectorStress g gi w (c*r^2) := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.weighted_scaled_stress` (proof elided · prova elidida)

```lean
theorem weighted_scaled_stress (g gi : Tensor4) (w : Coordinate4) (r c weight : ℝ) :
    weight • covectorStress g gi (r • w) c =
      covectorStress g gi w (weight*(c*r^2)) := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.positive_calibration` (proof elided · prova elidida)

```lean
theorem positive_calibration (g gi : Tensor4) (w : Coordinate4) :
    ((1:ℝ)/8) • covectorStress g gi (positiveScale • w) positiveCoupling =
      covectorStress g gi w 1 := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.negative_calibration` (proof elided · prova elidida)

```lean
theorem negative_calibration (g gi : Tensor4) (w : Coordinate4) :
    ((1:ℝ)/8) • covectorStress g gi (negativeScale • w) negativeCoupling =
      covectorStress g gi w (-1) := …
```

**abbrev** `ChatgptAudit.UnitaryCalibration.CalibrationIndex`

```lean
abbrev CalibrationIndex := Fin 4 × Fin 2
```

**def** `ChatgptAudit.UnitaryCalibration.calibrationAxisA`

```lean
def calibrationAxisA (j : CalibrationIndex) : ℝ :=
  if j.2=0 then -3/5 else 0
```

**def** `ChatgptAudit.UnitaryCalibration.calibrationAxisB`

```lean
def calibrationAxisB (j : CalibrationIndex) : ℝ :=
  if j.2=0 then 4/5 else 1
```

**def** `ChatgptAudit.UnitaryCalibration.calibrationCovector`

```lean
def calibrationCovector (A : Tensor4) (j : CalibrationIndex) : Coordinate4 :=
  if j.2=0 then positiveScale • plusCovector A j.1
  else negativeScale • minusCovector A j.1
```

**def** `ChatgptAudit.UnitaryCalibration.calibratedStress`

```lean
def calibratedStress (g gi A : Tensor4) : Tensor4 :=
  ∑ j : CalibrationIndex, ((1:ℝ)/8) • covectorStress g gi (calibrationCovector A j)
    (coherentCoupling (calibrationAxisA j) (calibrationAxisB j) (3/5) (4/5))
```

**theorem** `ChatgptAudit.UnitaryCalibration.calibration_axes_normalized` (proof elided · prova elidida)

```lean
theorem calibration_axes_normalized (j : CalibrationIndex) :
    (calibrationAxisA j)^2+(calibrationAxisB j)^2=1 := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.calibration_weights_positive` (proof elided · prova elidida)

```lean
theorem calibration_weights_positive : ∀ _j : CalibrationIndex, (0:ℝ)<1/8 := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.calibration_weights_normalized` (proof elided · prova elidida)

```lean
theorem calibration_weights_normalized : (∑ _j : CalibrationIndex, (1:ℝ)/8)=1 := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.calibrated_stress_is_signed_stress` (proof elided · prova elidida)

```lean
theorem calibrated_stress_is_signed_stress (g gi A : Tensor4) :
    calibratedStress g gi A=signedStress g gi A := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.every_symmetric_source_has_unitary_calibration` (proof elided · prova elidida)

```lean
theorem every_symmetric_source_has_unitary_calibration (g gi T : Tensor4)
    (hi : gi*g=1) (hg : gᵀ=g) (hT : Tᵀ=T) :
    calibratedStress g gi (traceReverse g gi T)=T := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.calibration_covector_smooth` (proof elided · prova elidida)

```lean
theorem calibration_covector_smooth (U : Set Coordinate4) (A : TensorField4)
    (hA : SmoothMatrixOn U A) (j : CalibrationIndex) :
    SmoothVectorOn U (fun x => calibrationCovector (A x) j) := …
```

**theorem** `ChatgptAudit.UnitaryCalibration.general_source_unitary_covectors_smooth` (proof elided · prova elidida)

```lean
theorem general_source_unitary_covectors_smooth
    (U : Set Coordinate4) (g T : TensorField4)
    (hg : SmoothMatrixOn U g) (hT : SmoothMatrixOn U T)
    (hLor : ∀ x∈U, LorentzByCongruence (g x)) (j : CalibrationIndex) :
    SmoothVectorOn U (fun x =>
      calibrationCovector (traceReverse (g x) (metricInverse g x) (T x)) j) := …
```

### `TGLExt.ActionCouplingControls` · v357 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ActionCouplingControls.lean)

> Algebraic controls, not a physical realization of a wave operator.

**def** `TGLExt.ActionCouplingControls.scalarModel`

> Independent xi and an independently chosen gain in the box operator.

```lean
def scalarModel (xi gain : ℝ) : ActionCouplingData Unit where
  boxOperator := (xi + gain) • LinearMap.id
  mass := 0
  xi := xi
  scalarCurvature := fun _ => 1
  K_boundary := LinearMap.id
```

**def** `TGLExt.ActionCouplingControls.unitSection`

```lean
def unitSection : Unit → ℂ := fun _ => 1
```

**theorem** `TGLExt.ActionCouplingControls.unitSection_ne_zero` (proof elided · prova elidida)

```lean
theorem unitSection_ne_zero : unitSection ≠ 0 := …
```

**theorem** `TGLExt.ActionCouplingControls.scalar_model_field` (proof elided · prova elidida)

```lean
theorem scalar_model_field (xi gain : ℝ) :
    (scalarModel xi gain).fieldOperator unitSection = gain • unitSection := …
```

**theorem** `TGLExt.ActionCouplingControls.scalar_model_eom` (proof elided · prova elidida)

```lean
theorem scalar_model_eom (c : TGLCoupling) (xi : ℝ) :
    (scalarModel xi c.beta).EOM c unitSection := …
```

**theorem** `TGLExt.ActionCouplingControls.nonzero_model_for_every_xi` (proof elided · prova elidida)

> Nonzero section/source and arbitrary xi: the conditional type is inhabited.

```lean
theorem nonzero_model_for_every_xi (c : TGLCoupling) (xi : ℝ) :
    (scalarModel xi c.beta).xi = xi ∧
    (scalarModel xi c.beta).K_boundary unitSection ≠ 0 ∧
    (scalarModel xi c.beta).EOM c unitSection := …
```

**theorem** `TGLExt.ActionCouplingControls.scalar_model_rejects_wrong_gain` (proof elided · prova elidida)

> Same data shape and nonzero source, but a different box gain refutes EOM.

```lean
theorem scalar_model_rejects_wrong_gain (c : TGLCoupling) (xi gain : ℝ)
    (hg : gain ≠ c.beta) : ¬ (scalarModel xi gain).EOM c unitSection := …
```

**theorem** `TGLExt.ActionCouplingControls.data_alone_does_not_supply_eom` (proof elided · prova elidida)

> In particular the three readings and the operator data do not supply EOM.

```lean
theorem data_alone_does_not_supply_eom (c : TGLCoupling) (xi : ℝ) :
    ¬ (scalarModel xi (-c.beta)).EOM c unitSection := …
```

**theorem** `TGLExt.ActionCouplingControls.reject_sign_flip` (proof elided · prova elidida)

```lean
theorem reject_sign_flip {X : Type*} (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (hEOM : D.EOM c psi) (hK : D.K_boundary psi ≠ 0) :
    D.fieldOperator psi ≠ (-c.beta) • D.K_boundary psi := …
```

**theorem** `TGLExt.ActionCouplingControls.reject_xi_as_beta` (proof elided · prova elidida)

```lean
theorem reject_xi_as_beta {X : Type*} (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (hEOM : D.EOM c psi) (hK : D.K_boundary psi ≠ 0)
    (hxi : D.xi ≠ c.beta) : D.fieldOperator psi ≠ D.xi • D.K_boundary psi := …
```

**theorem** `TGLExt.ActionCouplingControls.reject_bare_alpha` (proof elided · prova elidida)

```lean
theorem reject_bare_alpha {X : Type*} (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (hEOM : D.EOM c psi) (hK : D.K_boundary psi ≠ 0) :
    D.fieldOperator psi ≠ c.alpha • D.K_boundary psi := …
```

**theorem** `TGLExt.ActionCouplingControls.xi_is_not_selected` (proof elided · prova elidida)

> Even after assuming EOM on a nonzero field, xi is not selected.

```lean
theorem xi_is_not_selected (c : TGLCoupling) (referenceXi : ℝ) :
    ∃ D : ActionCouplingData Unit, D.EOM c unitSection ∧
      D.K_boundary unitSection ≠ 0 ∧ D.xi ≠ referenceXi := …
```

**theorem** `TGLExt.ActionCouplingControls.zero_source_not_unique` (proof elided · prova elidida)

> With a zero source distinct symbolic coefficients give the same result.

```lean
theorem zero_source_not_unique {X : Type*} (D : ActionCouplingData X)
    (c : TGLCoupling) (psi : X → ℂ) (hK : D.K_boundary psi = 0) :
    ∃ b : ℝ, b ≠ c.beta ∧ b • D.K_boundary psi = D.modularSource c psi := …
```

