<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 46 of 138 · parte 46 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_045.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_047.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.MixedGibbsGravitationalBridge` · v350 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MixedGibbsGravitationalBridge.lean)

**def** `ChatgptAudit.MixedGibbsGravity.gibbsSlope`

> The positive response is derived from the fixed mixed Gibbs protocol, not from T.

```lean
def gibbsSlope (k : ℝ) : ℝ := Real.sqrt (2*k/Real.cosh k^2)
```

**def** `ChatgptAudit.MixedGibbsGravity.gibbsEntropyIncrement`

> Sum of the entropies of finitely many independent, normalized two-outcome probes.

```lean
def gibbsEntropyIncrement (k : J → ℝ) (w : J → Coordinate4) (d : Coordinate4) (t : ℝ) : ℝ :=
  ∑ j, (finiteEntropy (quadraticWeights (k j) (covectorRead (w j) d) t)-finiteEntropy (mixedBase (k j)))
```

**def** `ChatgptAudit.MixedGibbsGravity.gibbsModularIncrement`

```lean
def gibbsModularIncrement (k : J → ℝ) (w : J → Coordinate4) (d : Coordinate4) (t : ℝ) : ℝ :=
  ∑ j, modularIncrement (mixedBase (k j)) (quadraticWeights (k j) (covectorRead (w j) d) t)
```

**def** `ChatgptAudit.MixedGibbsGravity.gibbsRecord`

```lean
def gibbsRecord (metric : LorentzProbabilityRecord U) (k : J → ℝ)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) :
    GravitationalResponseRecord U :=
  probeRecord metric (fun j => gibbsSlope (k j)) w hw
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_slope_sq` (proof elided · prova elidida)

```lean
theorem gibbs_slope_sq (k : ℝ) (hk : 0 < k) : gibbsSlope k^2=2*k/Real.cosh k^2 := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_slope_positive` (proof elided · prova elidida)

```lean
theorem gibbs_slope_positive (k : ℝ) (hk : 0 < k) : 0 < gibbsSlope k := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_coupling` (proof elided · prova elidida)

```lean
theorem gibbs_coupling (k : ℝ) (hk : 0 < k) :
    responseCoupling (gibbsSlope k)=k/(Real.pi*Real.cosh k^2) := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_response_coefficient` (proof elided · prova elidida)

```lean
theorem gibbs_response_coefficient (k velocity : ℝ) (hk : 0 < k) :
    -(gibbsSlope k*velocity)^2/2 = -k/Real.cosh k^2*velocity^2 := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_entropy_response_limit` (proof elided · prova elidida)

```lean
theorem gibbs_entropy_response_limit (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → Coordinate4) (d : Coordinate4) :
    Tendsto (fun t => gibbsEntropyIncrement k w d t/t^2) (𝓝[<] (0 : ℝ))
      (𝓝 (probeEntropyResponse (fun j => gibbsSlope (k j)) w d)) := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_modular_response_limit` (proof elided · prova elidida)

```lean
theorem gibbs_modular_response_limit (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → Coordinate4) (d : Coordinate4) :
    Tendsto (fun t => gibbsModularIncrement k w d t/t^2) (𝓝[<] (0 : ℝ))
      (𝓝 (probeEntropyResponse (fun j => gibbsSlope (k j)) w d)) := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_entropy_modular_difference` (proof elided · prova elidida)

```lean
theorem gibbs_entropy_modular_difference (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → Coordinate4) (d : Coordinate4) :
    Tendsto (fun t => (gibbsEntropyIncrement k w d t-gibbsModularIncrement k w d t)/t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 0) := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_record_metric` (proof elided · prova elidida)

```lean
theorem gibbs_record_metric (metric : LorentzProbabilityRecord U) (k : J → ℝ)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) :
    recordMetric (gibbsRecord metric k w hw)=decodeRecord metric.data := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_record_source` (proof elided · prova elidida)

```lean
theorem gibbs_record_source (metric : LorentzProbabilityRecord U) (k : J → ℝ)
    (hk : ∀ j, 0 < k j) (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) :
    recordSource (gibbsRecord metric k w hw)=
      finiteCovectorStressField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data))
        w (fun _ => 1) (fun j => k j/(Real.pi*Real.cosh (k j)^2)) := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_entropy_null_limit` (proof elided · prova elidida)

```lean
theorem gibbs_entropy_null_limit (metric : LorentzProbabilityRecord U) (k : J → ℝ)
    (hk : ∀ j, 0 < k j) (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j))
    (x d : Coordinate4) (hn : tensorQuad (recordMetric (gibbsRecord metric k w hw) x) d=0) :
    Tendsto (fun t => gibbsEntropyIncrement k (fun j => w j x) d t/t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (-Real.pi*tensorQuad (recordSource (gibbsRecord metric k w hw) x) d)) := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_modular_null_limit` (proof elided · prova elidida)

```lean
theorem gibbs_modular_null_limit (metric : LorentzProbabilityRecord U) (k : J → ℝ)
    (hk : ∀ j, 0 < k j) (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j))
    (x d : Coordinate4) (hn : tensorQuad (recordMetric (gibbsRecord metric k w hw) x) d=0) :
    Tendsto (fun t => gibbsModularIncrement k (fun j => w j x) d t/t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (-Real.pi*tensorQuad (recordSource (gibbsRecord metric k w hw) x) d)) := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_area_transfers_to_record` (proof elided · prova elidida)

> Transfer of area matching uses equality of response coefficients, not equality of states.

```lean
theorem gibbs_area_transfers_to_record (metric : LorentzProbabilityRecord U) (k : J → ℝ)
    (hk : ∀ j, 0 < k j) (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j))
    (x d : Coordinate4) (hx : x∈U)
    (hn : tensorQuad (recordMetric (gibbsRecord metric k w hw) x) d=0)
    (eta : ℝ) (area : ℝ → ℝ)
    (ha : Tendsto (fun t => (gibbsEntropyIncrement k (fun j => w j x) d t-
      eta*(area t-area 0))/t^2) (𝓝[<] (0 : ℝ)) (𝓝 0)) :
    Tendsto (fun t => microscopicAreaError (recordPreparation (gibbsRecord metric k w hw) x d)
      eta area t/t^2) (𝓝[<] (0 : ℝ)) (𝓝 0) := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_einstein_from_observed_area` (proof elided · prova elidida)

> The physical area correspondence remains an explicit hypothesis. Conservation is paid
> by the closed and wave equations of the probe covectors; no source tensor is an input.

```lean
theorem gibbs_einstein_from_observed_area
    (hU : IsOpen U) (hconn : IsPreconnected U)
    (metric : LorentzProbabilityRecord U) (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j))
    (hc : ∀ j, ClosedCovectorOn U (w j))
    (hwave : ∀ j, CovectorWaveOn U (metricInverse (decodeRecord metric.data))
      (leviCivitaField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data))) (w j))
    (screens : MetricScreenFamily U (recordMetric (gibbsRecord metric k w hw)))
    (eta : ℝ) (heta : eta≠0)
    (harea : ∀ x (hx : x∈U) d (hv : d≠0)
      (hn : tensorQuad (recordMetric (gibbsRecord metric k w hw) x) d=0),
      Tendsto (fun t => (gibbsEntropyIncrement k (fun j => w j x) d t-eta*
        (inducedArea (recordMetric (gibbsRecord metric k w hw)) (screens x hx d hv hn).curve
          (screens x hx d hv hn).screen.vectors t-
         inducedArea (recordMetric (gibbsRecord metric k w hw)) (screens x hx d hv hn).curve
          (screens x hx d hv hn).screen.vectors 0))/t^2) (𝓝[<] (0 : ℝ)) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor (recordMetric (gibbsRecord metric k w hw))
        (metricInverse (recordMetric (gibbsRecord metric k w hw)))
        (leviCivitaField (recordMetric (gibbsRecord metric k w hw))
          (metricInverse (recordMetric (gibbsRecord metric k w hw)))) x +
        cosmological • recordMetric (gibbsRecord metric k w hw) x =
          (2*Real.pi/eta) • recordSource (gibbsRecord metric k w hw) x := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_selector_recovers_fields` (proof elided · prova elidida)

```lean
theorem gibbs_selector_recovers_fields [Nonempty U] (parameter : ℝ) (hp : parameter≠0)
    (metric : LorentzProbabilityRecord U) (k : J → ℝ)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) :
    let R := …
```

**theorem** `ChatgptAudit.MixedGibbsGravity.gibbs_selector_einstein_from_observed_area` (proof elided · prova elidida)

```lean
theorem gibbs_selector_einstein_from_observed_area [Nonempty U]
    (parameter : ℝ) (hp : parameter≠0) (hU : IsOpen U) (hconn : IsPreconnected U)
    (metric : LorentzProbabilityRecord U) (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j))
    (hc : ∀ j, ClosedCovectorOn U (w j))
    (hwave : ∀ j, CovectorWaveOn U (metricInverse (decodeRecord metric.data))
      (leviCivitaField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data))) (w j))
    (screens : MetricScreenFamily U (recordMetric (gibbsRecord metric k w hw)))
    (eta : ℝ) (heta : eta≠0)
    (harea : ∀ x (hx : x∈U) d (hv : d≠0)
      (hn : tensorQuad (recordMetric (gibbsRecord metric k w hw) x) d=0),
      Tendsto (fun t => (gibbsEntropyIncrement k (fun j => w j x) d t-eta*
        (inducedArea (recordMetric (gibbsRecord metric k w hw)) (screens x hx d hv hn).curve
          (screens x hx d hv hn).screen.vectors t-
         inducedArea (recordMetric (gibbsRecord metric k w hw)) (screens x hx d hv hn).curve
          (screens x hx d hv hn).screen.vectors 0))/t^2) (𝓝[<] (0 : ℝ)) (𝓝 0)) :
    let D := …
```

### `TGLExt.MixedQuadraticGibbsResponse` · v350 · 33 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MixedQuadraticGibbsResponse.lean)

**def** `ChatgptAudit.MixedQuadraticGibbs.mixedRadius`

```lean
def mixedRadius (k s : ℝ) : ℝ := Real.sqrt ((k+s)^2+s^2)
```

**def** `ChatgptAudit.MixedQuadraticGibbs.mixedZ`

```lean
def mixedZ (k s : ℝ) : ℝ :=
  (k+s) * (Real.tanh (mixedRadius k s) / mixedRadius k s)
```

**def** `ChatgptAudit.MixedQuadraticGibbs.mixedWeights`

```lean
def mixedWeights (k s : ℝ) (i : Fin 2) : ℝ :=
  (1 + signOutcome i * mixedZ k s) / 2
```

**def** `ChatgptAudit.MixedQuadraticGibbs.mixedBase`

```lean
def mixedBase (k : ℝ) (i : Fin 2) : ℝ :=
  (1 + signOutcome i * Real.tanh k) / 2
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_radius_positive` (proof elided · prova elidida)

```lean
theorem mixed_radius_positive {k : ℝ} (hk : 0 < k) (s : ℝ) :
    0 < mixedRadius k s := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_radius_zero` (proof elided · prova elidida)

```lean
theorem mixed_radius_zero {k : ℝ} (hk : 0 < k) : mixedRadius k 0 = k := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_radius_smooth` (proof elided · prova elidida)

```lean
theorem mixed_radius_smooth {k : ℝ} (hk : 0 < k) :
    ContDiff ℝ ∞ (mixedRadius k) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_radius_first_jet` (proof elided · prova elidida)

```lean
theorem mixed_radius_first_jet {k : ℝ} (hk : 0 < k) :
    HasDerivAt (mixedRadius k) 1 0 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_z_smooth` (proof elided · prova elidida)

```lean
theorem mixed_z_smooth {k : ℝ} (hk : 0 < k) :
    ContDiff ℝ ∞ (mixedZ k) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_z_zero` (proof elided · prova elidida)

```lean
theorem mixed_z_zero {k : ℝ} (hk : 0 < k) : mixedZ k 0 = Real.tanh k := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_z_first_jet` (proof elided · prova elidida)

```lean
theorem mixed_z_first_jet {k : ℝ} (hk : 0 < k) :
    HasDerivAt (mixedZ k) (1 / Real.cosh k ^ 2) 0 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_z_strict_bound` (proof elided · prova elidida)

```lean
theorem mixed_z_strict_bound {k : ℝ} (hk : 0 < k) (s : ℝ) :
    |mixedZ k s| < 1 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_weights_smooth` (proof elided · prova elidida)

```lean
theorem mixed_weights_smooth {k : ℝ} (hk : 0 < k) (i : Fin 2) :
    ContDiff ℝ ∞ (fun s => mixedWeights k s i) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_weights_normalized` (proof elided · prova elidida)

```lean
theorem mixed_weights_normalized (k s : ℝ) : ∑ i, mixedWeights k s i = 1 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_weights_interior` (proof elided · prova elidida)

```lean
theorem mixed_weights_interior {k : ℝ} (hk : 0 < k) (s : ℝ) (i : Fin 2) :
    0 < mixedWeights k s i ∧ mixedWeights k s i < 1 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_base_interior` (proof elided · prova elidida)

```lean
theorem mixed_base_interior (k : ℝ) (i : Fin 2) :
    0 < mixedBase k i ∧ mixedBase k i < 1 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_weights_zero` (proof elided · prova elidida)

```lean
theorem mixed_weights_zero {k : ℝ} (hk : 0 < k) (i : Fin 2) :
    mixedWeights k 0 i = mixedBase k i := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_weights_first_jet` (proof elided · prova elidida)

```lean
theorem mixed_weights_first_jet {k : ℝ} (hk : 0 < k) (i : Fin 2) :
    HasDerivAt (fun s => mixedWeights k s i)
      (signOutcome i / (2 * Real.cosh k ^ 2)) 0 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_base_exp_formula` (proof elided · prova elidida)

```lean
theorem mixed_base_exp_formula (k : ℝ) :
    mixedBase k 0 = Real.exp k / (Real.exp k + Real.exp (-k)) ∧
    mixedBase k 1 = Real.exp (-k) / (Real.exp k + Real.exp (-k)) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_base_log_ratio` (proof elided · prova elidida)

```lean
theorem mixed_base_log_ratio (k : ℝ) :
    Real.log (mixedBase k 1) - Real.log (mixedBase k 0) = -2*k := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_entropy_binary` (proof elided · prova elidida)

```lean
theorem mixed_entropy_binary (k s : ℝ) :
    finiteEntropy (mixedWeights k s) = Real.binEntropy (mixedWeights k s 0) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_entropy_first_jet` (proof elided · prova elidida)

```lean
theorem mixed_entropy_first_jet {k : ℝ} (hk : 0 < k) :
    HasDerivAt (fun s => finiteEntropy (mixedWeights k s))
      (-k / Real.cosh k ^ 2) 0 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.derivative_quadratic_clock_limit` (proof elided · prova elidida)

```lean
theorem derivative_quadratic_clock_limit (f : ℝ → ℝ) (a velocity : ℝ)
    (hf : HasDerivAt f a 0) :
    Tendsto (fun t => (f (velocity^2*t^2)-f 0)/t^2) (𝓝[<] 0) (𝓝 (a*velocity^2)) := …
```

**def** `ChatgptAudit.MixedQuadraticGibbs.quadraticWeights`

```lean
def quadraticWeights (k velocity t : ℝ) : Fin 2 → ℝ :=
  mixedWeights k (velocity^2*t^2)
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.quadratic_weights_smooth` (proof elided · prova elidida)

```lean
theorem quadratic_weights_smooth {k : ℝ} (hk : 0 < k) (velocity : ℝ) (i : Fin 2) :
    ContDiff ℝ ∞ (fun t => quadraticWeights k velocity t i) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.quadratic_weights_first_jet` (proof elided · prova elidida)

```lean
theorem quadratic_weights_first_jet {k : ℝ} (hk : 0 < k) (velocity : ℝ) (i : Fin 2) :
    HasDerivAt (fun t => quadraticWeights k velocity t i) 0 0 := …
```

**def** `ChatgptAudit.MixedQuadraticGibbs.mixedCurve`

```lean
def mixedCurve (k : ℝ) (hk : 0 < k) (velocity : ℝ) :
    DiagonalStateCurve (mixedBase k) where
  weights := quadraticWeights k velocity
  tangent := fun t i => deriv (fun s => quadraticWeights k velocity s i) t
  at_zero := by intro i; simpa [quadraticWeights] using mixed_weights_zero hk i
  trace_one := fun t => mixed_weights_normalized k (velocity^2*t^2)
  derivative_zero := fun i =>
    ((quadratic_weights_smooth hk velocity i).differentiable (by simp) 0).hasDerivAt
  derivative_past := Filter.Eventually.of_forall (fun t i =>
    ((quadratic_weights_smooth hk velocity i).differentiable (by simp) t).hasDerivAt)
  tangent_continuous := fun i =>
    ((quadratic_weights_smooth hk velocity i).continuous_deriv (by simp)).continuousAt
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.quadratic_tangent_zero` (proof elided · prova elidida)

```lean
theorem quadratic_tangent_zero {k : ℝ} (hk : 0 < k) (velocity : ℝ) :
    (mixedCurve k hk velocity).tangent 0 = 0 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.quadratic_fisher_zero` (proof elided · prova elidida)

```lean
theorem quadratic_fisher_zero {k : ℝ} (hk : 0 < k) (velocity : ℝ) :
    diagonalFisher (mixedBase k) ((mixedCurve k hk velocity).tangent 0) = 0 := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.quadratic_relative_entropy_limit` (proof elided · prova elidida)

```lean
theorem quadratic_relative_entropy_limit {k : ℝ} (hk : 0 < k) (velocity : ℝ) :
    Tendsto (fun t => diagonalRelativeEntropy (quadraticWeights k velocity t) (mixedBase k) / t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.quadratic_entropy_limit` (proof elided · prova elidida)

```lean
theorem quadratic_entropy_limit {k : ℝ} (hk : 0 < k) (velocity : ℝ) :
    Tendsto (fun t => (finiteEntropy (quadraticWeights k velocity t) -
      finiteEntropy (mixedBase k)) / t^2) (𝓝[<] 0)
      (𝓝 (-k / Real.cosh k ^ 2 * velocity^2)) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.quadratic_modular_increment_limit` (proof elided · prova elidida)

```lean
theorem quadratic_modular_increment_limit {k : ℝ} (hk : 0 < k) (velocity : ℝ) :
    Tendsto (fun t => modularIncrement (mixedBase k) (quadraticWeights k velocity t) / t^2)
      (𝓝[<] 0) (𝓝 (-k / Real.cosh k ^ 2 * velocity^2)) := …
```

**theorem** `ChatgptAudit.MixedQuadraticGibbs.mixed_response_coefficient_negative` (proof elided · prova elidida)

```lean
theorem mixed_response_coefficient_negative {k : ℝ} (hk : 0 < k) :
    -k / Real.cosh k ^ 2 < 0 := …
```

### `TGLExt.ModularOpticalIdentity` · v350 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularOpticalIdentity.lean)

**def** `ChatgptAudit.OpticalS.displacement`

> Exact displacement from identity; no small-parameter expansion.

```lean
def displacement {R : Type*} [Ring R] (S : R) : R := S - 1
```

**def** `ChatgptAudit.OpticalS.opticalBalance`

> The optical balance in displacement convention.

```lean
def opticalBalance {R : Type*} [Ring R] [StarRing R] (S : R) : R :=
  displacement S + star (displacement S) + star (displacement S) * displacement S
```

**theorem** `ChatgptAudit.OpticalS.optical_balance_eq` (proof elided · prova elidida)

```lean
theorem optical_balance_eq {R : Type*} [Ring R] [StarRing R] (S : R) :
    opticalBalance S = star S * S - 1 := …
```

**theorem** `ChatgptAudit.OpticalS.optical_balance_zero_iff` (proof elided · prova elidida)

```lean
theorem optical_balance_zero_iff {R : Type*} [Ring R] [StarRing R] (S : R) :
    opticalBalance S = 0 ↔ star S * S = 1 := …
```

**theorem** `ChatgptAudit.OpticalS.unitary_optical_balance` (proof elided · prova elidida)

```lean
theorem unitary_optical_balance {R : Type*} [Ring R] [StarRing R]
    (S : R) (hS : S ∈ unitary R) : opticalBalance S = 0 := …
```

**theorem** `ChatgptAudit.OpticalS.displacement_product` (proof elided · prova elidida)

```lean
theorem displacement_product {R : Type*} [Ring R] (S V : R) :
    displacement (S * V) =
      displacement S + displacement V + displacement S * displacement V := …
```

**theorem** `ChatgptAudit.OpticalS.displacement_order_difference` (proof elided · prova elidida)

> Order sensitivity survives in the exact quadratic term.

```lean
theorem displacement_order_difference {R : Type*} [Ring R] (S V : R) :
    displacement (S * V) - displacement (V * S) =
      displacement S * displacement V - displacement V * displacement S := …
```

**def** `ChatgptAudit.OpticalS.transition`

> Standard convention S = 1 + i T.

```lean
def transition {R : Type*} [Ring R] [Algebra ℂ R] (S : R) : R :=
  (-Complex.I) • displacement S
```

**theorem** `ChatgptAudit.OpticalS.transition_reconstructs` (proof elided · prova elidida)

```lean
theorem transition_reconstructs {R : Type*} [Ring R] [Algebra ℂ R] (S : R) :
    1 + Complex.I • transition S = S := …
```

**theorem** `ChatgptAudit.OpticalS.transition_star` (proof elided · prova elidida)

```lean
theorem transition_star {R : Type*} [Ring R] [StarRing R] [Algebra ℂ R]
    [StarModule ℂ R] (S : R) :
    star (transition S) = Complex.I • star (displacement S) := …
```

**theorem** `ChatgptAudit.OpticalS.transition_positive_product` (proof elided · prova elidida)

```lean
theorem transition_positive_product {R : Type*} [Ring R] [StarRing R]
    [Algebra ℂ R] [StarModule ℂ R] (S : R) :
    star (transition S) * transition S =
      star (displacement S) * displacement S := …
```

**theorem** `ChatgptAudit.OpticalS.exact_optical_identity` (proof elided · prova elidida)

> Exact optical identity, retaining the quadratic transition contribution.

```lean
theorem exact_optical_identity {R : Type*} [Ring R] [StarRing R]
    [Algebra ℂ R] [StarModule ℂ R] (S : R) (hS : S ∈ unitary R) :
    (-Complex.I) • (transition S - star (transition S)) =
      star (transition S) * transition S := …
```

**theorem** `ChatgptAudit.OpticalS.transition_product` (proof elided · prova elidida)

```lean
theorem transition_product {R : Type*} [Ring R] [Algebra ℂ R] (S V : R) :
    transition (S * V) =
      transition S + transition V + Complex.I • (transition S * transition V) := …
```

**theorem** `ChatgptAudit.OpticalS.matrix_optical_channel` (proof elided · prova elidida)

> The forward matrix element equals total transition probability in that channel.

```lean
theorem matrix_optical_channel {n : Type*} [Fintype n] [DecidableEq n]
    (S : Matrix n n ℂ) (hS : S ∈ unitary (Matrix n n ℂ)) (j : n) :
    2 * (transition S j j).im = ∑ k, Complex.normSq (transition S k j) := …
```

**theorem** `ChatgptAudit.OpticalS.boundary_exact_optical` (proof elided · prova elidida)

> Direct instance on the canonical boundary S matrix.

```lean
theorem boundary_exact_optical (theta : ℝ) :
    (-Complex.I) • (transition (Smat theta) - star (transition (Smat theta))) =
      star (transition (Smat theta)) * transition (Smat theta) := …
```

**theorem** `ChatgptAudit.OpticalS.tower_orbit_exact_optical` (proof elided · prova elidida)

> The existing tower orbit may have noncommuting self-adjoint generators.

```lean
theorem tower_orbit_exact_optical (P : SiteProfile)
    (A C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : IsSelfAdjoint A) (hC : IsSelfAdjoint C) (s t : ℝ) :
    (-Complex.I) •
      (transition (operatorOrbit P A C s t) - star (transition (operatorOrbit P A C s t))) =
      star (transition (operatorOrbit P A C s t)) * transition (operatorOrbit P A C s t) := …
```

**theorem** `ChatgptAudit.OpticalS.pauli_orbit_exact_optical` (proof elided · prova elidida)

> A concrete instance within the existing tower, using its Pauli observables.

```lean
theorem pauli_orbit_exact_optical (P : SiteProfile) (n : ℕ) (s t : ℝ) :
    let S := …
```

**theorem** `ChatgptAudit.OpticalS.tower_orbit_transition_product` (proof elided · prova elidida)

> Direct nonlinear composition law on the existing noncommuting orbit.

```lean
theorem tower_orbit_transition_product (P : SiteProfile)
    (A C : TowerHilbert P →L[ℂ] TowerHilbert P) (s t : ℝ) :
    transition (operatorOrbit P A C s t) =
      transition (ChatgptAudit.Angular034.boundedPhase P A s) +
      transition (ChatgptAudit.Angular034.boundedPhase P C t) +
      Complex.I • (transition (ChatgptAudit.Angular034.boundedPhase P A s) *
        transition (ChatgptAudit.Angular034.boundedPhase P C t)) := …
```

**def** `ChatgptAudit.OpticalS.linearBoundary`

> The canonical first Taylor polynomial, used as a negative control.

```lean
def linearBoundary (theta : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  1 + (theta : ℂ) • Grot
```

**theorem** `ChatgptAudit.OpticalS.linear_boundary_defect` (proof elided · prova elidida)

```lean
theorem linear_boundary_defect (theta : ℝ) :
    (linearBoundary theta)ᴴ * linearBoundary theta =
      (1 + (theta : ℂ)^2) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := …
```

**theorem** `ChatgptAudit.OpticalS.nonzero_linear_boundary_not_unitary` (proof elided · prova elidida)

```lean
theorem nonzero_linear_boundary_not_unitary (theta : ℝ) (ht : theta ≠ 0) :
    linearBoundary theta ∉ unitary (Matrix (Fin 2) (Fin 2) ℂ) := …
```

### `TGLExt.NoncommutingLocalWitness` · v350 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NoncommutingLocalWitness.lean)

**def** `ChatgptAudit.NoncommutingLocal.firstBond`

```lean
def firstBond (P : SiteProfile) : InteractionOperator P := sitePauliX P 0 * sitePauliX P 1
```

**def** `ChatgptAudit.NoncommutingLocal.secondBond`

```lean
def secondBond (P : SiteProfile) : InteractionOperator P := sitePauliZ P 1 * sitePauliZ P 2
```

**def** `ChatgptAudit.NoncommutingLocal.threeSiteWitness`

```lean
def threeSiteWitness (P : SiteProfile) : InteractionOperator P :=
  sitePauliX P 0 * sitePauliY P 1 * sitePauliZ P 2
```

**theorem** `ChatgptAudit.NoncommutingLocal.operator_site_mem_level` (proof elided · prova elidida)

```lean
theorem operator_site_mem_level (P : SiteProfile) {j N : ℕ} (h : j ≤ N)
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P j a ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.first_bond_support` (proof elided · prova elidida)

```lean
theorem first_bond_support (P : SiteProfile) :
    firstBond P ∈ levelOperatorAlgebra P 1 := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.second_bond_support` (proof elided · prova elidida)

```lean
theorem second_bond_support (P : SiteProfile) :
    secondBond P ∈ levelOperatorAlgebra P 2 := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.first_bond_selfadjoint` (proof elided · prova elidida)

```lean
theorem first_bond_selfadjoint (P : SiteProfile) : IsSelfAdjoint (firstBond P) := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.second_bond_selfadjoint` (proof elided · prova elidida)

```lean
theorem second_bond_selfadjoint (P : SiteProfile) : IsSelfAdjoint (secondBond P) := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.first_times_second` (proof elided · prova elidida)

```lean
theorem first_times_second (P : SiteProfile) :
    firstBond P * secondBond P = (-Complex.I) • threeSiteWitness P := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.second_times_first` (proof elided · prova elidida)

```lean
theorem second_times_first (P : SiteProfile) :
    secondBond P * firstBond P = Complex.I • threeSiteWitness P := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.three_site_witness_ne_zero` (proof elided · prova elidida)

```lean
theorem three_site_witness_ne_zero (P : SiteProfile) : threeSiteWitness P ≠ 0 := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.two_bonds_commutator` (proof elided · prova elidida)

```lean
theorem two_bonds_commutator (P : SiteProfile) :
    firstBond P * secondBond P - secondBond P * firstBond P =
      (-2 * Complex.I) • threeSiteWitness P := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.two_bonds_do_not_commute` (proof elided · prova elidida)

```lean
theorem two_bonds_do_not_commute (P : SiteProfile) :
    ¬ Commute (firstBond P) (secondBond P) := …
```

**def** `ChatgptAudit.NoncommutingLocal.twoBondTerm`

```lean
def twoBondTerm (P : SiteProfile) (j : ℕ) : InteractionOperator P :=
  if j=0 then firstBond P else if j=1 then secondBond P else 0
```

**theorem** `ChatgptAudit.NoncommutingLocal.two_bond_term_selfadjoint` (proof elided · prova elidida)

```lean
theorem two_bond_term_selfadjoint (P : SiteProfile) (j : ℕ) :
    IsSelfAdjoint (twoBondTerm P j) := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.two_bond_term_support` (proof elided · prova elidida)

```lean
theorem two_bond_term_support (P : SiteProfile) (j : ℕ) :
    twoBondTerm P j ∈ levelOperatorAlgebra P (j+1) := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.two_bond_norm_summable` (proof elided · prova elidida)

```lean
theorem two_bond_norm_summable (P : SiteProfile) :
    Summable (fun j => ‖twoBondTerm P j‖) := …
```

**def** `ChatgptAudit.NoncommutingLocal.noncommutingLocalData`

```lean
def noncommutingLocalData (P : SiteProfile) : LocalInteractionData P where
  term := twoBondTerm P
  selfadjoint := two_bond_term_selfadjoint P
  support := two_bond_term_support P
  norm_summable := two_bond_norm_summable P
```

**theorem** `ChatgptAudit.NoncommutingLocal.certified_terms_do_not_commute` (proof elided · prova elidida)

```lean
theorem certified_terms_do_not_commute (P : SiteProfile) :
    ¬ Commute ((noncommutingLocalData P).term 0) ((noncommutingLocalData P).term 1) := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.noncommuting_data_potential` (proof elided · prova elidida)

```lean
theorem noncommuting_data_potential (P : SiteProfile) :
    localPotential P (noncommutingLocalData P) = firstBond P + secondBond P := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.noncommuting_data_has_actual_cocycle` (proof elided · prova elidida)

```lean
theorem noncommuting_data_has_actual_cocycle (P : SiteProfile) (s t : ℝ) :
    localCocycle P (noncommutingLocalData P) (s+t) =
      localCocycle P (noncommutingLocalData P) s *
        modularConjugation P s (localCocycle P (noncommutingLocalData P) t) := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.noncommuting_potential_ne_zero` (proof elided · prova elidida)

```lean
theorem noncommuting_potential_ne_zero (P : SiteProfile) :
    localPotential P (noncommutingLocalData P) ≠ 0 := …
```

**theorem** `ChatgptAudit.NoncommutingLocal.noncommuting_cocycle_nontrivial` (proof elided · prova elidida)

```lean
theorem noncommuting_cocycle_nontrivial (P : SiteProfile) :
    ¬ ∀ t : ℝ, localCocycle P (noncommutingLocalData P) t = 1 := …
```

### `TGLExt.PauliCocycleGenerator` · v350 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PauliCocycleGenerator.lean)

**theorem** `ChatgptAudit.PauliGenerator.cutoff_generators_tendsto` (proof elided · prova elidida)

```lean
theorem cutoff_generators_tendsto (P : SiteProfile) (c : SummableCouplingData) :
    Tendsto (fun N => Complex.I • certifiedPrefix P c N) atTop
      (𝓝 (Complex.I • certifiedInteraction P c)) := …
```

**theorem** `ChatgptAudit.PauliGenerator.pauli_cocycle_generator_zero` (proof elided · prova elidida)

> The derivative of the infinite cocycle is derived from its linear cutoff error.

```lean
theorem pauli_cocycle_generator_zero (P : SiteProfile) (c : SummableCouplingData) :
    HasDerivAt (pauliCocycle P c) (Complex.I • certifiedInteraction P c) 0 := …
```

**theorem** `ChatgptAudit.PauliGenerator.pauli_cocycle_generator_equation` (proof elided · prova elidida)

```lean
theorem pauli_cocycle_generator_equation (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    HasDerivAt (pauliCocycle P c)
      (pauliCocycle P c t * (Complex.I • modularConjugation P t (certifiedInteraction P c))) t := …
```

**theorem** `ChatgptAudit.PauliGenerator.pauli_cocycle_differentiable` (proof elided · prova elidida)

```lean
theorem pauli_cocycle_differentiable (P : SiteProfile) (c : SummableCouplingData) :
    Differentiable ℝ (pauliCocycle P c) := …
```

**theorem** `ChatgptAudit.PauliGenerator.constant_cocycle_forces_zero_interaction` (proof elided · prova elidida)

```lean
theorem constant_cocycle_forces_zero_interaction (P : SiteProfile) (c : SummableCouplingData)
    (h : ∀ t, pauliCocycle P c t = 1) : certifiedInteraction P c = 0 := …
```

**theorem** `ChatgptAudit.PauliGenerator.single_bond_interaction_ne_zero` (proof elided · prova elidida)

```lean
theorem single_bond_interaction_ne_zero (P : SiteProfile) :
    certifiedInteraction P singleBondData ≠ 0 := …
```

**theorem** `ChatgptAudit.PauliGenerator.single_bond_cocycle_nontrivial` (proof elided · prova elidida)

```lean
theorem single_bond_cocycle_nontrivial (P : SiteProfile) :
    ¬ ∀ t : ℝ, pauliCocycle P singleBondData t = 1 := …
```

### `TGLExt.PauliInteractionCocycle` · v350 · 32 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PauliInteractionCocycle.lean)

**theorem** `ChatgptAudit.PauliCocycle.site_x_mem_level` (proof elided · prova elidida)

```lean
theorem site_x_mem_level (P : SiteProfile) {j N : ℕ} (h : j ≤ N) :
    sitePauliX P j ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_bond_mem_level` (proof elided · prova elidida)

```lean
theorem pauli_bond_mem_level (P : SiteProfile) {j N : ℕ} (h : j < N) :
    pauliBond P j ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.PauliCocycle.certified_prefix_mem_level` (proof elided · prova elidida)

```lean
theorem certified_prefix_mem_level (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    certifiedPrefix P c N ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.PauliCocycle.certified_prefix_selfadjoint` (proof elided · prova elidida)

```lean
theorem certified_prefix_selfadjoint (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    IsSelfAdjoint (certifiedPrefix P c N) := …
```

**def** `ChatgptAudit.PauliCocycle.pauliCutoffCocycle`

```lean
def pauliCutoffCocycle (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    Operator P := boundedCocycle (finiteModularHamiltonian P N) (certifiedPrefix P c N) t
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_zero` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_zero (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    pauliCutoffCocycle P c N 0 = 1 := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_unitary` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_unitary (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    pauliCutoffCocycle P c N t ∈ unitary _ := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_continuous` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_continuous (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    Continuous (pauliCutoffCocycle P c N) := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_mem_level` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_mem_level (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    pauliCutoffCocycle P c N t ∈ levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_mem_factor` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_mem_factor (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    pauliCutoffCocycle P c N t ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.PauliCocycle.finite_inner_action_is_canonical` (proof elided · prova elidida)

```lean
theorem finite_inner_action_is_canonical (P : SiteProfile) (N : ℕ) (t : ℝ)
    (A : Operator P) (hA : A ∈ levelOperatorAlgebra P N) :
    innerAction (finiteModularHamiltonian P N) t A = modularConjugation P t A := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_twisted` (proof elided · prova elidida)

> The finite certificate uses the canonical modular action, not a substituted action.

```lean
theorem pauli_cutoff_twisted (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (s t : ℝ) :
    pauliCutoffCocycle P c N (s+t) =
      pauliCutoffCocycle P c N s * modularConjugation P s (pauliCutoffCocycle P c N t) := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_derivative` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_derivative (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    HasDerivAt (pauliCutoffCocycle P c N)
      (pauliCutoffCocycle P c N t *
        modularConjugation P t (Complex.I • certifiedPrefix P c N)) t := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_generator` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_generator (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    HasDerivAt (pauliCutoffCocycle P c N) (Complex.I • certifiedPrefix P c N) 0 := …
```

**theorem** `ChatgptAudit.PauliCocycle.coupling_tail_as_remainder` (proof elided · prova elidida)

```lean
theorem coupling_tail_as_remainder (c : SummableCouplingData) (N : ℕ) :
    couplingTail c.value N = (∑' j, |c.value j|) - ∑ j ∈ Finset.range N, |c.value j| := …
```

**theorem** `ChatgptAudit.PauliCocycle.coupling_tail_antitone` (proof elided · prova elidida)

```lean
theorem coupling_tail_antitone (c : SummableCouplingData) : Antitone (couplingTail c.value) := …
```

**theorem** `ChatgptAudit.PauliCocycle.certified_prefix_difference` (proof elided · prova elidida)

```lean
theorem certified_prefix_difference (P : SiteProfile) (c : SummableCouplingData)
    (N M : ℕ) (hNM : N ≤ M) :
    ‖certifiedPrefix P c N - certifiedPrefix P c M‖ ≤ 2 * couplingTail c.value N := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_ordered_bound` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_ordered_bound (P : SiteProfile) (c : SummableCouplingData)
    (N M : ℕ) (hNM : N ≤ M) (t : ℝ) :
    ‖pauliCutoffCocycle P c N t - pauliCutoffCocycle P c M t‖ ≤
      (2 * couplingTail c.value N) * |t| := …
```

**def** `ChatgptAudit.PauliCocycle.pauliCutoffError`

```lean
def pauliCutoffError (c : SummableCouplingData) (N : ℕ) : ℝ := 2 * couplingTail c.value N
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_error_nonnegative` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_error_nonnegative (c : SummableCouplingData) (N : ℕ) :
    0 ≤ pauliCutoffError c N := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_error_tendsto` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_error_tendsto (c : SummableCouplingData) :
    Tendsto (pauliCutoffError c) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_difference_bound` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_difference_bound (P : SiteProfile) (c : SummableCouplingData)
    (N M : ℕ) (t : ℝ) :
    ‖pauliCutoffCocycle P c N t - pauliCutoffCocycle P c M t‖ ≤
      |t| * pauliCutoffError c (min N M) := …
```

**def** `ChatgptAudit.PauliCocycle.pauliApproximation`

> Every finite hypothesis is discharged by the concrete XX construction.

```lean
def pauliApproximation (P : SiteProfile) (c : SummableCouplingData) : CocycleApproximation P where
  cutoff := pauliCutoffCocycle P c
  error := pauliCutoffError c
  error_nonnegative := pauli_cutoff_error_nonnegative c
  error_tendsto := pauli_cutoff_error_tendsto c
  difference_bound := pauli_cutoff_difference_bound P c
  cutoff_continuous := pauli_cutoff_continuous P c
  cutoff_unitary := pauli_cutoff_unitary P c
  cutoff_factor := pauli_cutoff_mem_factor P c
  cutoff_twisted := pauli_cutoff_twisted P c
```

**def** `ChatgptAudit.PauliCocycle.pauliCocycle`

```lean
def pauliCocycle (P : SiteProfile) (c : SummableCouplingData) : ℝ → Operator P :=
  limitCocycle (pauliApproximation P c)
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cocycle_zero` (proof elided · prova elidida)

```lean
theorem pauli_cocycle_zero (P : SiteProfile) (c : SummableCouplingData) :
    pauliCocycle P c 0 = 1 := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cocycle_unitary` (proof elided · prova elidida)

```lean
theorem pauli_cocycle_unitary (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    pauliCocycle P c t ∈ unitary _ := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cocycle_mem_factor` (proof elided · prova elidida)

```lean
theorem pauli_cocycle_mem_factor (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    pauliCocycle P c t ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cocycle_continuous` (proof elided · prova elidida)

```lean
theorem pauli_cocycle_continuous (P : SiteProfile) (c : SummableCouplingData) :
    Continuous (pauliCocycle P c) := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cocycle_twisted` (proof elided · prova elidida)

```lean
theorem pauli_cocycle_twisted (P : SiteProfile) (c : SummableCouplingData) (s t : ℝ) :
    pauliCocycle P c (s+t) = pauliCocycle P c s * modularConjugation P s (pauliCocycle P c t) := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_tendsto` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_tendsto (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    Tendsto (fun N => pauliCutoffCocycle P c N t) atTop (𝓝 (pauliCocycle P c t)) := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cutoff_uniform_on_compact` (proof elided · prova elidida)

```lean
theorem pauli_cutoff_uniform_on_compact (P : SiteProfile) (c : SummableCouplingData)
    (K : Set ℝ) (hK : IsCompact K) :
    TendstoUniformlyOn (pauliCutoffCocycle P c) (pauliCocycle P c) atTop K := …
```

**theorem** `ChatgptAudit.PauliCocycle.pauli_cocycle_cutoff_bound` (proof elided · prova elidida)

```lean
theorem pauli_cocycle_cutoff_bound (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) (t : ℝ) :
    ‖pauliCocycle P c t - pauliCutoffCocycle P c N t‖ ≤ |t| * pauliCutoffError c N := …
```

### `TGLExt.PauliInteractionWitness` · v350 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PauliInteractionWitness.lean)

**def** `ChatgptAudit.InteractionWitness.interactionProbe`

```lean
def interactionProbe (P : SiteProfile) (j : ℕ) : InteractionOperator P :=
  sitePauliY P j * sitePauliX P (j+1)
```

**theorem** `ChatgptAudit.InteractionWitness.interaction_probe_mem_factor` (proof elided · prova elidida)

```lean
theorem interaction_probe_mem_factor (P : SiteProfile) (j : ℕ) :
    interactionProbe P j ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.InteractionWitness.bond_times_probe` (proof elided · prova elidida)

```lean
theorem bond_times_probe (P : SiteProfile) (j : ℕ) :
    pauliBond P j * interactionProbe P j = Complex.I • sitePauliZ P j := …
```

**theorem** `ChatgptAudit.InteractionWitness.probe_times_bond` (proof elided · prova elidida)

```lean
theorem probe_times_bond (P : SiteProfile) (j : ℕ) :
    interactionProbe P j * pauliBond P j = (-Complex.I) • sitePauliZ P j := …
```

**theorem** `ChatgptAudit.InteractionWitness.bond_not_in_centralizer` (proof elided · prova elidida)

```lean
theorem bond_not_in_centralizer (P : SiteProfile) (j : ℕ) (hp : P.w j ≠ 1/2) :
    pauliBond P j ∉ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.InteractionWitness.first_prefix_is_one_bond` (proof elided · prova elidida)

```lean
theorem first_prefix_is_one_bond (P : SiteProfile) (c : ℕ → ℝ) (hc : c 0=1) :
    interactionPrefix P c 1 = pauliBond P 0 := …
```

**theorem** `ChatgptAudit.InteractionWitness.first_prefix_not_in_centralizer` (proof elided · prova elidida)

```lean
theorem first_prefix_not_in_centralizer (P : SiteProfile) (c : ℕ → ℝ)
    (hc : c 0=1) (hp : P.w 0≠1/2) :
    interactionPrefix P c 1 ∉ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.InteractionWitness.interaction_pauli_xz` (proof elided · prova elidida)

```lean
theorem interaction_pauli_xz :
    pauliXMatrix * pauliZMatrix = (-Complex.I) • pauliYMatrix := …
```

**theorem** `ChatgptAudit.InteractionWitness.interaction_pauli_zx` (proof elided · prova elidida)

```lean
theorem interaction_pauli_zx :
    pauliZMatrix * pauliXMatrix = Complex.I • pauliYMatrix := …
```

**theorem** `ChatgptAudit.InteractionWitness.interaction_site_xz` (proof elided · prova elidida)

```lean
theorem interaction_site_xz (P : SiteProfile) (j : ℕ) :
    sitePauliX P j * sitePauliZ P j = (-Complex.I) • sitePauliY P j := …
```

**theorem** `ChatgptAudit.InteractionWitness.interaction_site_zx` (proof elided · prova elidida)

```lean
theorem interaction_site_zx (P : SiteProfile) (j : ℕ) :
    sitePauliZ P j * sitePauliX P j = Complex.I • sitePauliY P j := …
```

**theorem** `ChatgptAudit.InteractionWitness.bond_times_left_z` (proof elided · prova elidida)

```lean
theorem bond_times_left_z (P : SiteProfile) (j : ℕ) :
    pauliBond P j * sitePauliZ P j = (-Complex.I) • interactionProbe P j := …
```

**theorem** `ChatgptAudit.InteractionWitness.left_z_times_bond` (proof elided · prova elidida)

```lean
theorem left_z_times_bond (P : SiteProfile) (j : ℕ) :
    sitePauliZ P j * pauliBond P j = Complex.I • interactionProbe P j := …
```

**theorem** `ChatgptAudit.InteractionWitness.bond_left_commutator` (proof elided · prova elidida)

```lean
theorem bond_left_commutator (P : SiteProfile) (j : ℕ) :
    pauliBond P j * sitePauliZ P j - sitePauliZ P j * pauliBond P j =
      (-2*Complex.I) • interactionProbe P j := …
```

**theorem** `ChatgptAudit.InteractionWitness.probe_times_right_z` (proof elided · prova elidida)

```lean
theorem probe_times_right_z (P : SiteProfile) (j : ℕ) :
    interactionProbe P j * sitePauliZ P (j+1) =
      (-Complex.I) • (sitePauliY P j * sitePauliY P (j+1)) := …
```

**theorem** `ChatgptAudit.InteractionWitness.right_z_times_probe` (proof elided · prova elidida)

```lean
theorem right_z_times_probe (P : SiteProfile) (j : ℕ) :
    sitePauliZ P (j+1) * interactionProbe P j =
      Complex.I • (sitePauliY P j * sitePauliY P (j+1)) := …
```

**theorem** `ChatgptAudit.InteractionWitness.probe_right_commutator` (proof elided · prova elidida)

```lean
theorem probe_right_commutator (P : SiteProfile) (j : ℕ) :
    interactionProbe P j * sitePauliZ P (j+1) -
      sitePauliZ P (j+1) * interactionProbe P j =
      (-2*Complex.I) • (sitePauliY P j * sitePauliY P (j+1)) := …
```

**theorem** `ChatgptAudit.InteractionWitness.bond_double_commutator` (proof elided · prova elidida)

```lean
theorem bond_double_commutator (P : SiteProfile) (j : ℕ) :
    (pauliBond P j * sitePauliZ P j - sitePauliZ P j * pauliBond P j) *
        sitePauliZ P (j+1) -
      sitePauliZ P (j+1) *
        (pauliBond P j * sitePauliZ P j - sitePauliZ P j * pauliBond P j) =
      (-4 : ℂ) • (sitePauliY P j * sitePauliY P (j+1)) := …
```

**theorem** `ChatgptAudit.InteractionWitness.tower_operator_one_ne_zero` (proof elided · prova elidida)

```lean
theorem tower_operator_one_ne_zero (P : SiteProfile) :
    (1 : InteractionOperator P)≠0 := …
```

**theorem** `ChatgptAudit.InteractionWitness.two_site_yy_square` (proof elided · prova elidida)

```lean
theorem two_site_yy_square (P : SiteProfile) (j : ℕ) :
    (sitePauliY P j * sitePauliY P (j+1)) *
      (sitePauliY P j * sitePauliY P (j+1)) = 1 := …
```

**theorem** `ChatgptAudit.InteractionWitness.bond_double_commutator_ne_zero` (proof elided · prova elidida)

```lean
theorem bond_double_commutator_ne_zero (P : SiteProfile) (j : ℕ) :
    (pauliBond P j * sitePauliZ P j - sitePauliZ P j * pauliBond P j) *
        sitePauliZ P (j+1) -
      sitePauliZ P (j+1) *
        (pauliBond P j * sitePauliZ P j - sitePauliZ P j * pauliBond P j) ≠ 0 := …
```

**def** `ChatgptAudit.InteractionWitness.singleBondCoupling`

```lean
def singleBondCoupling (j : ℕ) : ℝ := if j=0 then 1 else 0
```

**theorem** `ChatgptAudit.InteractionWitness.single_bond_coupling_summable` (proof elided · prova elidida)

```lean
theorem single_bond_coupling_summable :
    Summable (fun j => |singleBondCoupling j|) := …
```

**theorem** `ChatgptAudit.InteractionWitness.single_bond_limit` (proof elided · prova elidida)

```lean
theorem single_bond_limit (P : SiteProfile) :
    interactionLimit P singleBondCoupling = pauliBond P 0 := …
```

**theorem** `ChatgptAudit.InteractionWitness.single_bond_limit_not_in_centralizer` (proof elided · prova elidida)

```lean
theorem single_bond_limit_not_in_centralizer (P : SiteProfile) (hp : P.w 0≠1/2) :
    interactionLimit P singleBondCoupling ∉ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.InteractionWitness.single_bond_limit_interacts` (proof elided · prova elidida)

```lean
theorem single_bond_limit_interacts (P : SiteProfile) :
    (interactionLimit P singleBondCoupling * sitePauliZ P 0 -
        sitePauliZ P 0 * interactionLimit P singleBondCoupling) * sitePauliZ P 1 -
      sitePauliZ P 1 * (interactionLimit P singleBondCoupling * sitePauliZ P 0 -
        sitePauliZ P 0 * interactionLimit P singleBondCoupling) ≠ 0 := …
```

### `TGLExt.PauliPerturbedDynamics` · v350 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PauliPerturbedDynamics.lean)

**def** `ChatgptAudit.PerturbedDynamics.pauliCocycleUnitary`

```lean
def pauliCocycleUnitary (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    unitary (Operator P) := ⟨pauliCocycle P c t,pauli_cocycle_unitary P c t⟩
```

**def** `ChatgptAudit.PerturbedDynamics.perturbedAction`

```lean
def perturbedAction (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    Operator P ≃⋆ₐ[ℂ] Operator P :=
  (modularConjugation P t).trans
    (Unitary.conjStarAlgAut ℂ (Operator P) (pauliCocycleUnitary P c t))
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_formula` (proof elided · prova elidida)

```lean
theorem perturbed_action_formula (P : SiteProfile) (c : SummableCouplingData) (t : ℝ)
    (A : Operator P) :
    perturbedAction P c t A =
      pauliCocycle P c t * modularConjugation P t A * star (pauliCocycle P c t) := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_zero` (proof elided · prova elidida)

```lean
theorem perturbed_action_zero (P : SiteProfile) (c : SummableCouplingData) (A : Operator P) :
    perturbedAction P c 0 A=A := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_zero_equiv` (proof elided · prova elidida)

```lean
theorem perturbed_action_zero_equiv (P : SiteProfile) (c : SummableCouplingData) :
    perturbedAction P c 0=(StarAlgEquiv.refl : Operator P ≃⋆ₐ[ℂ] Operator P) := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_group` (proof elided · prova elidida)

```lean
theorem perturbed_action_group (P : SiteProfile) (c : SummableCouplingData) (s t : ℝ)
    (A : Operator P) :
    perturbedAction P c s (perturbedAction P c t A)=perturbedAction P c (s+t) A := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_inverse_left` (proof elided · prova elidida)

```lean
theorem perturbed_action_inverse_left (P : SiteProfile) (c : SummableCouplingData) (t : ℝ)
    (A : Operator P) :
    perturbedAction P c (-t) (perturbedAction P c t A)=A := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_inverse_right` (proof elided · prova elidida)

```lean
theorem perturbed_action_inverse_right (P : SiteProfile) (c : SummableCouplingData) (t : ℝ)
    (A : Operator P) :
    perturbedAction P c t (perturbedAction P c (-t) A)=A := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_symm` (proof elided · prova elidida)

```lean
theorem perturbed_action_symm (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    (perturbedAction P c t).symm=perturbedAction P c (-t) := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_mul` (proof elided · prova elidida)

```lean
theorem perturbed_action_mul (P : SiteProfile) (c : SummableCouplingData) (t : ℝ)
    (A B : Operator P) :
    perturbedAction P c t (A*B)=perturbedAction P c t A*perturbedAction P c t B := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_star` (proof elided · prova elidida)

```lean
theorem perturbed_action_star (P : SiteProfile) (c : SummableCouplingData) (t : ℝ)
    (A : Operator P) :
    perturbedAction P c t (star A)=star (perturbedAction P c t A) := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_mem_factor` (proof elided · prova elidida)

```lean
theorem perturbed_action_mem_factor (P : SiteProfile) (c : SummableCouplingData) (t : ℝ)
    (A : Operator P) (hA : A∈theFactorObject P) :
    perturbedAction P c t A∈theFactorObject P := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_factor_iff` (proof elided · prova elidida)

```lean
theorem perturbed_action_factor_iff (P : SiteProfile) (c : SummableCouplingData) (t : ℝ)
    (A : Operator P) :
    A∈theFactorObject P ↔ perturbedAction P c t A∈theFactorObject P := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_norm` (proof elided · prova elidida)

```lean
theorem perturbed_action_norm (P : SiteProfile) (c : SummableCouplingData) (t : ℝ)
    (A : Operator P) :
    ‖perturbedAction P c t A‖=‖A‖ := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_isometry` (proof elided · prova elidida)

```lean
theorem perturbed_action_isometry (P : SiteProfile) (c : SummableCouplingData) (t : ℝ) :
    Isometry (perturbedAction P c t) := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_action_operator_continuous` (proof elided · prova elidida)

```lean
theorem perturbed_action_operator_continuous (P : SiteProfile) (c : SummableCouplingData)
    (t : ℝ) : Continuous (perturbedAction P c t) := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_orbit_continuous_of_canonical` (proof elided · prova elidida)

```lean
theorem perturbed_orbit_continuous_of_canonical (P : SiteProfile) (c : SummableCouplingData)
    (A : Operator P) (hA : Continuous (fun t : ℝ => modularConjugation P t A)) :
    Continuous (fun t : ℝ => perturbedAction P c t A) := …
```

**theorem** `ChatgptAudit.PerturbedDynamics.perturbed_potential_orbit_continuous` (proof elided · prova elidida)

```lean
theorem perturbed_potential_orbit_continuous (P : SiteProfile) (c : SummableCouplingData) :
    Continuous (fun t : ℝ => perturbedAction P c t (certifiedInteraction P c)) := …
```

### `TGLExt.ProbabilityRecordState` · v350 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProbabilityRecordState.lean)

**abbrev** `ChatgptAudit.ProbabilityRecordState.StateIndex`

```lean
abbrev StateIndex := (Fin 4 × Fin 4) × Fin 2
```

**def** `ChatgptAudit.ProbabilityRecordState.labelledState`

> Uniformly labelled Bernoulli components; branch one is reflection.

```lean
def labelledState (p : Tensor4) (k : StateIndex) : ℝ :=
  if k.2 = 1 then p k.1.1 k.1.2 / 16 else (1 - p k.1.1 k.1.2) / 16
```

**def** `ChatgptAudit.ProbabilityRecordState.recordState`

```lean
def recordState {U : Set Coordinate4} (R : ProbabilityFieldRecord U) :
    Coordinate4 → StateIndex → ℝ :=
  fun x => labelledState (R.probabilities x)
```

**theorem** `ChatgptAudit.ProbabilityRecordState.labelled_state_reflection` (proof elided · prova elidida)

```lean
theorem labelled_state_reflection (p : Tensor4) (i j : Fin 4) :
    labelledState p ((i,j),1) = p i j / 16 := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.labelled_state_transmission` (proof elided · prova elidida)

```lean
theorem labelled_state_transmission (p : Tensor4) (i j : Fin 4) :
    labelledState p ((i,j),0) = (1-p i j) / 16 := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.labelled_state_pair_mass` (proof elided · prova elidida)

```lean
theorem labelled_state_pair_mass (p : Tensor4) (a : Fin 4 × Fin 4) :
    (∑ b : Fin 2, labelledState p (a,b)) = 1/16 := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.labelled_state_normalized` (proof elided · prova elidida)

```lean
theorem labelled_state_normalized (p : Tensor4) :
    ∑ k : StateIndex, labelledState p k = 1 := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.record_state_normalized` (proof elided · prova elidida)

```lean
theorem record_state_normalized {U : Set Coordinate4} (R : ProbabilityFieldRecord U) :
    ∀ x, ∑ k : StateIndex, recordState R x k = 1 := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.record_state_positive` (proof elided · prova elidida)

```lean
theorem record_state_positive {U : Set Coordinate4} (R : ProbabilityFieldRecord U) :
    ∀ x ∈ U, ∀ k : StateIndex, 0 < recordState R x k := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.record_state_smooth` (proof elided · prova elidida)

```lean
theorem record_state_smooth {U : Set Coordinate4} (R : ProbabilityFieldRecord U) :
    ∀ k : StateIndex, ContDiffOn ℝ ∞ (fun x => recordState R x k) U := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.record_state_recovers_probability` (proof elided · prova elidida)

```lean
theorem record_state_recovers_probability {U : Set Coordinate4}
    (R : ProbabilityFieldRecord U) (x : Coordinate4) (i j : Fin 4) :
    16 * recordState R x ((i,j),1) = R.probabilities x i j := …
```

**def** `ChatgptAudit.ProbabilityRecordState.stateProbabilities`

> The inverse reads only the reflected weight of each labelled pair.

```lean
def stateProbabilities (Q : StateIndex → ℝ) : Tensor4 :=
  fun i j => 16 * Q ((i,j),1)
```

**theorem** `ChatgptAudit.ProbabilityRecordState.state_probabilities_of_labelled_state` (proof elided · prova elidida)

```lean
theorem state_probabilities_of_labelled_state (p : Tensor4) :
    stateProbabilities (labelledState p) = p := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.labelled_state_of_state_probabilities` (proof elided · prova elidida)

```lean
theorem labelled_state_of_state_probabilities (Q : StateIndex → ℝ)
    (hpair : ∀ a : Fin 4 × Fin 4, Q (a,0) + Q (a,1) = 1/16) :
    labelledState (stateProbabilities Q) = Q := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.labelled_state_injective` (proof elided · prova elidida)

```lean
theorem labelled_state_injective : Function.Injective labelledState := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.record_state_equality_iff` (proof elided · prova elidida)

```lean
theorem record_state_equality_iff {U : Set Coordinate4} (R S : ProbabilityFieldRecord U) :
    recordState R = recordState S ↔ R.probabilities = S.probabilities := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.record_state_eqOn_iff` (proof elided · prova elidida)

```lean
theorem record_state_eqOn_iff {U : Set Coordinate4} (R S : ProbabilityFieldRecord U) :
    Set.EqOn (recordState R) (recordState S) U ↔
      Set.EqOn R.probabilities S.probabilities U := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.record_state_injective` (proof elided · prova elidida)

```lean
theorem record_state_injective {U : Set Coordinate4} :
    Function.Injective (@recordState U) := …
```

**def** `ChatgptAudit.ProbabilityRecordState.stateProbabilityField`

```lean
def stateProbabilityField (Q : Coordinate4 → StateIndex → ℝ) : TensorField4 :=
  fun x => stateProbabilities (Q x)
```

**theorem** `ChatgptAudit.ProbabilityRecordState.state_probability_field_of_record` (proof elided · prova elidida)

```lean
theorem state_probability_field_of_record {U : Set Coordinate4} (R : ProbabilityFieldRecord U) :
    stateProbabilityField (recordState R) = R.probabilities := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.decode_record_from_state` (proof elided · prova elidida)

```lean
theorem decode_record_from_state {U : Set Coordinate4} (R : ProbabilityFieldRecord U) :
    decodeTensorField (stateProbabilityField (recordState R)) = decodeRecord R := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.same_state_same_decoded_metric_on` (proof elided · prova elidida)

```lean
theorem same_state_same_decoded_metric_on {U : Set Coordinate4}
    (R S : ProbabilityFieldRecord U) (h : Set.EqOn (recordState R) (recordState S) U) :
    Set.EqOn (decodeRecord R) (decodeRecord S) U := …
```

**def** `ChatgptAudit.ProbabilityRecordState.labelledTangent`

> The differential of the labelled state applies the same fixed normalization.

```lean
def labelledTangent (w : Tensor4) (k : StateIndex) : ℝ :=
  if k.2 = 1 then w k.1.1 k.1.2 / 16 else -(w k.1.1 k.1.2) / 16
```

**theorem** `ChatgptAudit.ProbabilityRecordState.labelled_state_derivative` (proof elided · prova elidida)

```lean
theorem labelled_state_derivative (p : ℝ → Tensor4) (w : Tensor4) (t : ℝ)
    (h : ∀ i j, HasDerivAt (fun s => p s i j) (w i j) t) :
    ∀ k : StateIndex, HasDerivAt
      (fun s => labelledState (p s) k) (labelledTangent w k) t := …
```

**theorem** `ChatgptAudit.ProbabilityRecordState.labelled_state_fisher_average` (proof elided · prova elidida)

> Fisher is the mean of the sixteen Bernoulli contributions, not their unscaled sum.

```lean
theorem labelled_state_fisher_average (p w : Tensor4)
    (hp : ∀ i j, 0 < p i j ∧ p i j < 1) :
    diagonalFisher (labelledState p) (labelledTangent w) =
      (1/16) * ∑ a : Fin 4 × Fin 4, (w a.1 a.2)^2 /
        (p a.1 a.2 * (1 - p a.1 a.2)) := …
```

### `TGLExt.ProbeResponseRecord` · v350 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProbeResponseRecord.lean)

**def** `ChatgptAudit.ProbeSource.responseCoupling`

```lean
def responseCoupling (slope : ℝ) : ℝ := slope^2/(2*Real.pi)
```

**def** `ChatgptAudit.ProbeSource.probeEntropyResponse`

```lean
def probeEntropyResponse (slope : J → ℝ) (w : J → Coordinate4) (d : Coordinate4) : ℝ :=
  ∑ j, -(slope j * covectorRead (w j) d)^2/2
```

**def** `ChatgptAudit.ProbeSource.probeResponseTensor`

```lean
def probeResponseTensor (slope : J → ℝ) (w : J → Coordinate4) : Tensor4 :=
  ∑ j, responseCoupling (slope j) • Matrix.vecMulVec (w j) (w j)
```

**theorem** `ChatgptAudit.ProbeSource.response_coupling_nonnegative` (proof elided · prova elidida)

```lean
theorem response_coupling_nonnegative (slope : ℝ) : 0 ≤ responseCoupling slope := …
```

**theorem** `ChatgptAudit.ProbeSource.response_coupling_positive` (proof elided · prova elidida)

```lean
theorem response_coupling_positive (slope : ℝ) (hs : slope ≠ 0) :
    0 < responseCoupling slope := …
```

**theorem** `ChatgptAudit.ProbeSource.probe_response_nonpositive` (proof elided · prova elidida)

```lean
theorem probe_response_nonpositive (slope : J → ℝ) (w : J → Coordinate4) (d : Coordinate4) :
    probeEntropyResponse slope w d ≤ 0 := …
```

**theorem** `ChatgptAudit.ProbeSource.probe_tensor_symmetric` (proof elided · prova elidida)

```lean
theorem probe_tensor_symmetric (slope : J → ℝ) (w : J → Coordinate4) :
    (probeResponseTensor slope w)ᵀ=probeResponseTensor slope w := …
```

**theorem** `ChatgptAudit.ProbeSource.probe_tensor_quad` (proof elided · prova elidida)

```lean
theorem probe_tensor_quad (slope : J → ℝ) (w : J → Coordinate4) (d : Coordinate4) :
    tensorQuad (probeResponseTensor slope w) d=
      ∑ j, responseCoupling (slope j)*(covectorRead (w j) d)^2 := …
```

**theorem** `ChatgptAudit.ProbeSource.normalized_probe_response` (proof elided · prova elidida)

```lean
theorem normalized_probe_response (slope : J → ℝ) (w : J → Coordinate4) (d : Coordinate4) :
    probeEntropyResponse slope w d/(-Real.pi)=tensorQuad (probeResponseTensor slope w) d := …
```

**theorem** `ChatgptAudit.ProbeSource.ten_probes_reconstruct_response` (proof elided · prova elidida)

```lean
theorem ten_probes_reconstruct_response (slope : J → ℝ) (w : J → Coordinate4) :
    decodeResponse (normalizedSamples (sampleResponse (probeEntropyResponse slope w)))=
      probeResponseTensor slope w := …
```

**theorem** `ChatgptAudit.ProbeSource.trace_reverse_scaled_outer` (proof elided · prova elidida)

```lean
theorem trace_reverse_scaled_outer (g gi : Tensor4) (w : Coordinate4) (c : ℝ) :
    traceReverse g gi (c • Matrix.vecMulVec w w)=covectorStress g gi w c := …
```

**theorem** `ChatgptAudit.ProbeSource.ten_probes_reconstruct_source` (proof elided · prova elidida)

```lean
theorem ten_probes_reconstruct_source (g gi : Tensor4) (slope : J → ℝ) (w : J → Coordinate4) :
    decodeSource g gi (sampleResponse (probeEntropyResponse slope w))=
      ∑ j, covectorStress g gi (w j) (responseCoupling (slope j)) := …
```

**theorem** `ChatgptAudit.ProbeSource.probe_response_samples_smooth` (proof elided · prova elidida)

```lean
theorem probe_response_samples_smooth (slope : J → ℝ) (w : J → CovectorField4)
    (hw : ∀ j, SmoothVectorOn U (w j)) (i : Fin 10) :
    ContDiffOn ℝ ∞ (fun x => sampleResponse (probeEntropyResponse slope (fun j => w j x)) i) U := …
```

**def** `ChatgptAudit.ProbeSource.probeRecord`

```lean
def probeRecord (metric : LorentzProbabilityRecord U) (slope : J → ℝ)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) :
    GravitationalResponseRecord U where
  metric := metric
  responses := fun x => sampleResponse (probeEntropyResponse slope (fun j => w j x))
  smooth_responses := probe_response_samples_smooth slope w hw
```

**theorem** `ChatgptAudit.ProbeSource.probe_record_metric` (proof elided · prova elidida)

```lean
theorem probe_record_metric (metric : LorentzProbabilityRecord U) (slope : J → ℝ)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) :
    recordMetric (probeRecord metric slope w hw)=decodeRecord metric.data := …
```

**theorem** `ChatgptAudit.ProbeSource.probe_record_source` (proof elided · prova elidida)

```lean
theorem probe_record_source (metric : LorentzProbabilityRecord U) (slope : J → ℝ)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) :
    recordSource (probeRecord metric slope w hw)=
      finiteCovectorStressField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data))
        w (fun _ => 1) (fun j => responseCoupling (slope j)) := …
```

**theorem** `ChatgptAudit.ProbeSource.probe_record_null_response` (proof elided · prova elidida)

```lean
theorem probe_record_null_response (metric : LorentzProbabilityRecord U) (slope : J → ℝ)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) (x d : Coordinate4)
    (hn : tensorQuad (decodeRecord metric.data x) d=0) :
    probeEntropyResponse slope (fun j => w j x) d=
      -Real.pi*tensorQuad (recordSource (probeRecord metric slope w hw) x) d := …
```

**theorem** `ChatgptAudit.ProbeSource.probe_record_null_nonnegative` (proof elided · prova elidida)

```lean
theorem probe_record_null_nonnegative (metric : LorentzProbabilityRecord U) (slope : J → ℝ)
    (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j)) (x d : Coordinate4)
    (hn : tensorQuad (decodeRecord metric.data x) d=0) :
    0 ≤ tensorQuad (recordSource (probeRecord metric slope w hw) x) d := …
```

**theorem** `ChatgptAudit.ProbeSource.probe_record_conserved` (proof elided · prova elidida)

```lean
theorem probe_record_conserved (hU : IsOpen U) (metric : LorentzProbabilityRecord U)
    (slope : J → ℝ) (w : J → CovectorField4) (hw : ∀ j, SmoothVectorOn U (w j))
    (hc : ∀ j, ClosedCovectorOn U (w j))
    (hwave : ∀ j, CovectorWaveOn U (metricInverse (decodeRecord metric.data))
      (leviCivitaField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data))) (w j)) :
    ∀ x∈U, ∀ a, tensorFieldDivergence (metricInverse (decodeRecord metric.data))
      (leviCivitaField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data)))
        (recordSource (probeRecord metric slope w hw)) x a=0 := …
```

### `TGLExt.RecordCharacterMeshControl` · v350 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RecordCharacterMeshControl.lean)

**theorem** `ChatgptAudit.RecordMeshPrecision.close_character_preserves_probe_interval` (proof elided · prova elidida)

> A resolved pair of rational cuts bounds the second record at an actual dense probe.

```lean
theorem close_character_preserves_probe_interval
    (t : ℝ) (R S : GravitationalResponseRecord U) (N n : ℕ)
    (k : RecordComponent) (lower upper : ℚ)
    (hlowIndex : Encodable.encode (n, k, lower) < N)
    (huppIndex : Encodable.encode (n, k, upper) < N)
    (hclose : |recordCharacter t R - recordCharacter t S| < prefixGap t N)
    (hlow : (lower : ℝ) ≤ recordValue R (TopologicalSpace.denseSeq U n) k)
    (hupp : recordValue R (TopologicalSpace.denseSeq U n) k < (upper : ℝ)) :
    (lower : ℝ) ≤ recordValue S (TopologicalSpace.denseSeq U n) k ∧
      recordValue S (TopologicalSpace.denseSeq U n) k < (upper : ℝ) := …
```

**theorem** `ChatgptAudit.RecordMeshPrecision.close_character_controls_probe_value` (proof elided · prova elidida)

```lean
theorem close_character_controls_probe_value
    (t : ℝ) (R S : GravitationalResponseRecord U) (N n : ℕ)
    (k : RecordComponent) (lower upper : ℚ) (error : ℝ)
    (hlowIndex : Encodable.encode (n, k, lower) < N)
    (huppIndex : Encodable.encode (n, k, upper) < N)
    (hclose : |recordCharacter t R - recordCharacter t S| < prefixGap t N)
    (hlow : (lower : ℝ) ≤ recordValue R (TopologicalSpace.denseSeq U n) k)
    (hupp : recordValue R (TopologicalSpace.denseSeq U n) k < (upper : ℝ))
    (hwidth : (upper : ℝ) - (lower : ℝ) ≤ error) :
    |recordValue R (TopologicalSpace.denseSeq U n) k -
      recordValue S (TopologicalSpace.denseSeq U n) k| ≤ error := …
```

**theorem** `ChatgptAudit.RecordMeshPrecision.record_mesh_error_from_samples` (proof elided · prova elidida)

> Finite sample control propagates under a shared, explicit spatial Lipschitz bound.

```lean
theorem record_mesh_error_from_samples (R S : GravitationalResponseRecord U)
    (K : Set U) (M : ℕ) (samples : Fin M → U) (L radius error : ℝ)
    (hL : 0 ≤ L)
    (hR : ∀ x y : U, ∀ k, |recordValue R x k - recordValue R y k| ≤ L * dist x y)
    (hS : ∀ x y : U, ∀ k, |recordValue S x k - recordValue S y k| ≤ L * dist x y)
    (hcover : ∀ x ∈ K, ∃ j : Fin M, dist x (samples j) ≤ radius)
    (hsamples : ∀ j : Fin M, ∀ k,
      |recordValue R (samples j) k - recordValue S (samples j) k| ≤ error) :
    ∀ x ∈ K, ∀ k, |recordValue R x k - recordValue S x k| ≤ error + 2 * L * radius := …
```

**theorem** `ChatgptAudit.RecordMeshPrecision.near_characters_control_record_fields_on_mesh` (proof elided · prova elidida)

> Actual character proximity yields a uniform finite-mesh error for record components.
> It does not create a physical metric, the mesh, regularity, or a noisy decoder outside the image.

```lean
theorem near_characters_control_record_fields_on_mesh
    (t : ℝ) (R S : GravitationalResponseRecord U) (N M : ℕ) (K : Set U)
    (L radius error : ℝ) (lower upper : Fin M → RecordComponent → ℚ)
    (hL : 0 ≤ L)
    (hR : ∀ x y : U, ∀ k, |recordValue R x k - recordValue R y k| ≤ L * dist x y)
    (hS : ∀ x y : U, ∀ k, |recordValue S x k - recordValue S y k| ≤ L * dist x y)
    (hcover : ∀ x ∈ K, ∃ j : Fin M,
      dist x (TopologicalSpace.denseSeq U j.val) ≤ radius)
    (hlowIndex : ∀ j : Fin M, ∀ k, Encodable.encode (j.val, k, lower j k) < N)
    (huppIndex : ∀ j : Fin M, ∀ k, Encodable.encode (j.val, k, upper j k) < N)
    (hclose : |recordCharacter t R - recordCharacter t S| < prefixGap t N)
    (hlow : ∀ j : Fin M, ∀ k,
      (lower j k : ℝ) ≤ recordValue R (TopologicalSpace.denseSeq U j.val) k)
    (hupp : ∀ j : Fin M, ∀ k,
      recordValue R (TopologicalSpace.denseSeq U j.val) k < (upper j k : ℝ))
    (hwidth : ∀ j : Fin M, ∀ k, (upper j k : ℝ) - (lower j k : ℝ) ≤ error) :
    ∀ x ∈ K, ∀ k, |recordValue R x k - recordValue S x k| ≤ error + 2 * L * radius := …
```

