<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 41 of 138 · parte 41 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_040.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_042.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ExistingTowerRealization` · v334 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExistingTowerRealization.lean)

**def** `ChatgptAudit.CocycleRealization.binarySite`

```lean
def binarySite (b : Bool) : Fin 2 := if b then 0 else 1
```

**def** `ChatgptAudit.CocycleRealization.towerConfiguration`

```lean
def towerConfiguration (u : ℕ → Bool) : (N : ℕ) → chainIdx N
  | 0 => binarySite (u 0)
  | N+1 => (towerConfiguration u N,binarySite (u (N+1)))
```

**theorem** `ChatgptAudit.CocycleRealization.actual_site_log_reading` (proof elided · prova elidida)

```lean
theorem actual_site_log_reading (t : ℝ) (u : ℕ → Bool) (n : ℕ) :
    Real.log (siteW ((amplitudeProfile geometricAmplitude t).w n) (binarySite (u n))) -
      Real.log (siteW (thirdThermalReference.w n) (binarySite (u n))) =
        geometricSiteReading t u n := …
```

**theorem** `ChatgptAudit.CocycleRealization.actual_prefix_log_reading` (proof elided · prova elidida)

```lean
theorem actual_prefix_log_reading (t : ℝ) (u : ℕ → Bool) (N : ℕ) :
    Real.log (towerW (amplitudeProfile geometricAmplitude t) N (towerConfiguration u N)) -
      Real.log (towerW thirdThermalReference N (towerConfiguration u N)) =
        ∑ n ∈ Finset.range (N+1), geometricSiteReading t u n := …
```

**theorem** `ChatgptAudit.CocycleRealization.actual_prefix_matrix_diagonal` (proof elided · prova elidida)

```lean
theorem actual_prefix_matrix_diagonal (t : ℝ) (u : ℕ → Bool) (N : ℕ) :
    matrixLogRatio (towerW thirdThermalReference N)
      (towerW (amplitudeProfile geometricAmplitude t) N)
      (towerConfiguration u N) (towerConfiguration u N) =
      ((∑ n ∈ Finset.range (N+1), geometricSiteReading t u n : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.CocycleRealization.actual_prefix_scalar_limit` (proof elided · prova elidida)

```lean
theorem actual_prefix_scalar_limit (t : ℝ) (u : ℕ → Bool) :
    Tendsto (fun N => Real.log (towerW (amplitudeProfile geometricAmplitude t) N
        (towerConfiguration u N)) -
      Real.log (towerW thirdThermalReference N (towerConfiguration u N))) atTop
      (𝓝 (geometricLogReading t u)) := …
```

**theorem** `ChatgptAudit.CocycleRealization.existing_operator_is_same_prefix` (proof elided · prova elidida)

```lean
theorem existing_operator_is_same_prefix (t : ℝ) (N : ℕ) :
    likelihoodPrefix geometricAmplitude t N = towerPi thirdThermalReference
      (matrixLogRatio (towerW thirdThermalReference N)
        (towerW (amplitudeProfile geometricAmplitude t) N)) := …
```

**theorem** `ChatgptAudit.CocycleRealization.existing_operator_norm_limit` (proof elided · prova elidida)

```lean
theorem existing_operator_norm_limit (t : ℝ) :
    Tendsto (likelihoodPrefix geometricAmplitude t) atTop
      (𝓝 (likelihoodGenerator geometricAmplitude t)) := …
```

**theorem** `ChatgptAudit.CocycleRealization.existing_density_is_prepared_state` (proof elided · prova elidida)

```lean
theorem existing_density_is_prepared_state (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A ∈ theFactorObject thirdThermalReference) :
    amplitudeState geometricAmplitude t A =
      omegaState thirdThermalReference (likelihoodDensity geometricAmplitude t*A) := …
```

**theorem** `ChatgptAudit.CocycleRealization.existing_site_projections_commute` (proof elided · prova elidida)

```lean
theorem existing_site_projections_commute (n m : ℕ) :
    Commute (siteZeroProjection thirdThermalReference n)
      (siteZeroProjection thirdThermalReference m) := …
```

**theorem** `ChatgptAudit.CocycleRealization.existing_finite_representation_faithful` (proof elided · prova elidida)

```lean
theorem existing_finite_representation_faithful (N : ℕ) :
    Function.Injective (fun a : Matrix (chainIdx N) (chainIdx N) ℂ =>
      towerPi thirdThermalReference a) := …
```

### `TGLExt.GeometricLikelihoodSeparation` · v334 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeometricLikelihoodSeparation.lean)

**def** `ChatgptAudit.CocycleRealization.logContrast`

```lean
def logContrast (x : ℝ) : ℝ := logOneRatio x - logZeroRatio x
```

**def** `ChatgptAudit.CocycleRealization.geometricArgument`

```lean
def geometricArgument (t : ℝ) (n : ℕ) : ℝ :=
  geometricAmplitude.value n * regularParameter t
```

**def** `ChatgptAudit.CocycleRealization.geometricContrast`

```lean
def geometricContrast (t : ℝ) (n : ℕ) : ℝ :=
  logContrast (geometricArgument t n)
```

**theorem** `ChatgptAudit.CocycleRealization.contrast_nonnegative` (proof elided · prova elidida)

```lean
theorem contrast_nonnegative {x : ℝ} (hx : 0 ≤ x) (hb : x ≤ 1/12) :
    0 ≤ logContrast x := …
```

**theorem** `ChatgptAudit.CocycleRealization.contrast_upper` (proof elided · prova elidida)

```lean
theorem contrast_upper {x : ℝ} (hx : 0 ≤ x) (hb : x ≤ 1/12) :
    logContrast x ≤ 6*x := …
```

**theorem** `ChatgptAudit.CocycleRealization.contrast_log_ratio` (proof elided · prova elidida)

```lean
theorem contrast_log_ratio {x : ℝ} (hx : 0 ≤ x) (hb : x ≤ 1/12) :
    logContrast x = Real.log ((1+(3/2)*x)/(1-3*x)) := …
```

**theorem** `ChatgptAudit.CocycleRealization.contrast_strict_dyadic` (proof elided · prova elidida)

```lean
theorem contrast_strict_dyadic {x : ℝ} (hx : 0 < x) (hb : x ≤ 1/12) :
    2*logContrast (x/2) < logContrast x := …
```

**theorem** `ChatgptAudit.CocycleRealization.contrast_dyadic` (proof elided · prova elidida)

```lean
theorem contrast_dyadic {x : ℝ} (hx : 0 ≤ x) (hb : x ≤ 1/12) :
    2*logContrast (x/2) ≤ logContrast x := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_argument_bounds` (proof elided · prova elidida)

```lean
theorem geometric_argument_bounds (t : ℝ) (n : ℕ) :
    0 ≤ geometricArgument t n ∧ geometricArgument t n ≤ 1/12 := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_argument_positive` (proof elided · prova elidida)

```lean
theorem geometric_argument_positive {t : ℝ} (ht : t≠0) (n : ℕ) :
    0 < geometricArgument t n := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_argument_succ` (proof elided · prova elidida)

```lean
theorem geometric_argument_succ (t : ℝ) (n : ℕ) :
    geometricArgument t (n+1) = geometricArgument t n/2 := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_contrast_nonnegative` (proof elided · prova elidida)

```lean
theorem geometric_contrast_nonnegative (t : ℝ) (n : ℕ) :
    0 ≤ geometricContrast t n := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_contrast_summable` (proof elided · prova elidida)

```lean
theorem geometric_contrast_summable (t : ℝ) : Summable (geometricContrast t) := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_contrast_succ_le` (proof elided · prova elidida)

```lean
theorem geometric_contrast_succ_le (t : ℝ) (n : ℕ) :
    geometricContrast t (n+1) ≤ geometricContrast t n/2 := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_contrast_strict_succ` (proof elided · prova elidida)

```lean
theorem geometric_contrast_strict_succ {t : ℝ} (ht : t≠0) (n : ℕ) :
    2*geometricContrast t (n+1) < geometricContrast t n := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_contrast_shift_bound` (proof elided · prova elidida)

```lean
theorem geometric_contrast_shift_bound (t : ℝ) (n k : ℕ) :
    geometricContrast t (n+1+k) ≤ geometricContrast t (n+1)*(1/2 : ℝ)^k := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_contrast_tail_summable` (proof elided · prova elidida)

```lean
theorem geometric_contrast_tail_summable (t : ℝ) (n : ℕ) :
    Summable (fun k => geometricContrast t (n+1+k)) := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_contrast_tail_le` (proof elided · prova elidida)

```lean
theorem geometric_contrast_tail_le (t : ℝ) (n : ℕ) :
    (∑' k, geometricContrast t (n+1+k)) ≤ 2*geometricContrast t (n+1) := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_contrast_dominates_entire_tail` (proof elided · prova elidida)

```lean
theorem geometric_contrast_dominates_entire_tail {t : ℝ} (ht : t≠0) (n : ℕ) :
    (∑' k, geometricContrast t (n+1+k)) < geometricContrast t n := …
```

**theorem** `ChatgptAudit.CocycleRealization.existing_global_generator_bound` (proof elided · prova elidida)

```lean
theorem existing_global_generator_bound (t : ℝ) :
    ‖likelihoodGenerator geometricAmplitude t‖ ≤ regularParameter t/2 := …
```

**theorem** `ChatgptAudit.CocycleRealization.existing_global_density_normalized` (proof elided · prova elidida)

```lean
theorem existing_global_density_normalized (t : ℝ) :
    omegaState thirdThermalReference (likelihoodDensity geometricAmplitude t)=1 := …
```

**theorem** `ChatgptAudit.CocycleRealization.existing_global_cocycle_limit` (proof elided · prova elidida)

```lean
theorem existing_global_cocycle_limit (t s : ℝ) :
    Tendsto (likelihoodPrefixCocycle geometricAmplitude t s) atTop
      (𝓝 (likelihoodCocycle geometricAmplitude t s)) := …
```

### `TGLExt.InfiniteCocycleDecoding` · v334 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/InfiniteCocycleDecoding.lean)

**def** `ChatgptAudit.CocycleRealization.digitTerm`

```lean
def digitTerm (a : ℕ → ℝ) (u : ℕ → Bool) (n : ℕ) : ℝ :=
  if u n then a n else 0
```

**def** `ChatgptAudit.CocycleRealization.binaryCode`

```lean
def binaryCode (a : ℕ → ℝ) (u : ℕ → Bool) : ℝ :=
  ∑' n, digitTerm a u n
```

**theorem** `ChatgptAudit.CocycleRealization.digit_term_bounds` (proof elided · prova elidida)

```lean
theorem digit_term_bounds {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (u : ℕ → Bool) (n : ℕ) :
    0 ≤ digitTerm a u n ∧ digitTerm a u n ≤ a n := …
```

**theorem** `ChatgptAudit.CocycleRealization.digit_summable` (proof elided · prova elidida)

```lean
theorem digit_summable {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (hs : Summable a) (u : ℕ → Bool) :
    Summable (digitTerm a u) := …
```

**theorem** `ChatgptAudit.CocycleRealization.digit_tail_summable` (proof elided · prova elidida)

```lean
theorem digit_tail_summable {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (hs : Summable a) (u : ℕ → Bool) (n : ℕ) :
    Summable (fun k => digitTerm a u (n+1+k)) := …
```

**theorem** `ChatgptAudit.CocycleRealization.code_prefix_tail` (proof elided · prova elidida)

```lean
theorem code_prefix_tail {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (hs : Summable a) (u : ℕ → Bool) (n : ℕ) :
    binaryCode a u = (∑ k ∈ Finset.range n, digitTerm a u k) +
      digitTerm a u n + ∑' k, digitTerm a u (n+1+k) := …
```

**theorem** `ChatgptAudit.CocycleRealization.digit_tail_bounds` (proof elided · prova elidida)

```lean
theorem digit_tail_bounds {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (hs : Summable a) (u : ℕ → Bool) (n : ℕ) :
    0 ≤ (∑' k, digitTerm a u (n+1+k)) ∧
    (∑' k, digitTerm a u (n+1+k)) ≤ ∑' k, a (n+1+k) := …
```

**theorem** `ChatgptAudit.CocycleRealization.first_difference_strict` (proof elided · prova elidida)

```lean
theorem first_difference_strict {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (hs : Summable a) (hd : ∀ n, (∑' k, a (n+1+k)) < a n)
    (u v : ℕ → Bool) (n : ℕ)
    (hp : ∀ k, k<n → u k=v k) (hu : u n=false) (hv : v n=true) :
    binaryCode a u < binaryCode a v := …
```

**theorem** `ChatgptAudit.CocycleRealization.binary_code_injective` (proof elided · prova elidida)

```lean
theorem binary_code_injective {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n)
    (hs : Summable a) (hd : ∀ n, (∑' k, a (n+1+k)) < a n) :
    Function.Injective (binaryCode a) := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_code_injective` (proof elided · prova elidida)

```lean
theorem geometric_code_injective {t : ℝ} (ht : t≠0) :
    Function.Injective (binaryCode (geometricContrast t)) := …
```

**def** `ChatgptAudit.CocycleRealization.geometricLogReading`

```lean
def geometricLogReading (t : ℝ) (u : ℕ → Bool) : ℝ :=
  (∑' n, logOneRatio (geometricArgument t n)) -
    binaryCode (geometricContrast t) u
```

**def** `ChatgptAudit.CocycleRealization.geometricSiteReading`

```lean
def geometricSiteReading (t : ℝ) (u : ℕ → Bool) (n : ℕ) : ℝ :=
  if u n then logZeroRatio (geometricArgument t n)
    else logOneRatio (geometricArgument t n)
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_log_one_summable` (proof elided · prova elidida)

```lean
theorem geometric_log_one_summable (t : ℝ) :
    Summable (fun n => logOneRatio (geometricArgument t n)) := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_site_reading_eq` (proof elided · prova elidida)

```lean
theorem geometric_site_reading_eq (t : ℝ) (u : ℕ → Bool) (n : ℕ) :
    geometricSiteReading t u n =
      logOneRatio (geometricArgument t n) - digitTerm (geometricContrast t) u n := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_site_reading_summable` (proof elided · prova elidida)

```lean
theorem geometric_site_reading_summable (t : ℝ) (u : ℕ → Bool) :
    Summable (geometricSiteReading t u) := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_log_reading_eq_actual_series` (proof elided · prova elidida)

```lean
theorem geometric_log_reading_eq_actual_series (t : ℝ) (u : ℕ → Bool) :
    geometricLogReading t u = ∑' n, geometricSiteReading t u n := …
```

**theorem** `ChatgptAudit.CocycleRealization.geometric_log_reading_injective` (proof elided · prova elidida)

```lean
theorem geometric_log_reading_injective {t : ℝ} (ht : t≠0) :
    Function.Injective (geometricLogReading t) := …
```

### `TGLExt.InfiniteFisherGeometry` · v334 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/InfiniteFisherGeometry.lean)

**def** `ChatgptAudit.Geometry056.radialWeight`

```lean
def radialWeight (r : ℝ) (n : ℕ) : ℝ :=
  1/3-geometricAmplitude.value n*r
```

**def** `ChatgptAudit.Geometry056.radialFisherTerm`

```lean
def radialFisherTerm (r : ℝ) (n : ℕ) : ℝ :=
  (geometricAmplitude.value n)^2/(radialWeight r n*(1-radialWeight r n))
```

**def** `ChatgptAudit.Geometry056.radialFisher`

```lean
def radialFisher (r : ℝ) : ℝ := ∑' n, radialFisherTerm r n
```

**def** `ChatgptAudit.Geometry056.regularSpeed`

```lean
def regularSpeed (t : ℝ) : ℝ := 2*t/(1+t^2)^2
```

**def** `ChatgptAudit.Geometry056.timeFisher`

```lean
def timeFisher (t : ℝ) : ℝ :=
  (regularSpeed t)^2*radialFisher (regularParameter t)
```

**theorem** `ChatgptAudit.Geometry056.radial_weight_is_existing` (proof elided · prova elidida)

```lean
theorem radial_weight_is_existing (t : ℝ) (n : ℕ) :
    radialWeight (regularParameter t) n=(amplitudeProfile geometricAmplitude t).w n := …
```

**theorem** `ChatgptAudit.Geometry056.geometric_amplitude_sharp_bound` (proof elided · prova elidida)

```lean
theorem geometric_amplitude_sharp_bound (n : ℕ) :
    geometricAmplitude.value n ≤ 1/24 := …
```

**theorem** `ChatgptAudit.Geometry056.radial_weight_bounds` (proof elided · prova elidida)

```lean
theorem radial_weight_bounds {r : ℝ} (hr : 0 ≤ r) (hb : r ≤ 1) (n : ℕ) :
    7/24 ≤ radialWeight r n ∧ radialWeight r n ≤ 1/3 := …
```

**theorem** `ChatgptAudit.Geometry056.radial_variance_bounds` (proof elided · prova elidida)

```lean
theorem radial_variance_bounds {r : ℝ} (hr : 0 ≤ r) (hb : r ≤ 1) (n : ℕ) :
    119/576  ≤  radialWeight r n*(1-radialWeight r n) ∧
      radialWeight r n*(1-radialWeight r n) ≤ 2/9 := …
```

**theorem** `ChatgptAudit.Geometry056.radial_fisher_term_bounds` (proof elided · prova elidida)

```lean
theorem radial_fisher_term_bounds {r : ℝ} (hr : 0 ≤ r) (hb : r ≤ 1) (n : ℕ) :
    (9/2)*(geometricAmplitude.value n)^2  ≤  radialFisherTerm r n ∧
      radialFisherTerm r n ≤ (576/119)*(geometricAmplitude.value n)^2 := …
```

**theorem** `ChatgptAudit.Geometry056.radial_fisher_term_nonnegative` (proof elided · prova elidida)

```lean
theorem radial_fisher_term_nonnegative {r : ℝ} (hr : 0 ≤ r) (hb : r ≤ 1) (n : ℕ) :
    0 ≤ radialFisherTerm r n := …
```

**theorem** `ChatgptAudit.Geometry056.radial_fisher_summable` (proof elided · prova elidida)

```lean
theorem radial_fisher_summable {r : ℝ} (hr : 0 ≤ r) (hb : r ≤ 1) :
    Summable (radialFisherTerm r) := …
```

**theorem** `ChatgptAudit.Geometry056.radial_fisher_bounds` (proof elided · prova elidida)

```lean
theorem radial_fisher_bounds {r : ℝ} (hr : 0 ≤ r) (hb : r ≤ 1) :
    1/96 ≤ radialFisher r ∧ radialFisher r ≤ 4/357 := …
```

**theorem** `ChatgptAudit.Geometry056.radial_fisher_positive` (proof elided · prova elidida)

```lean
theorem radial_fisher_positive {r : ℝ} (hr : 0 ≤ r) (hb : r ≤ 1) :
    0<radialFisher r := …
```

**theorem** `ChatgptAudit.Geometry056.radial_fisher_prefix_limit` (proof elided · prova elidida)

```lean
theorem radial_fisher_prefix_limit {r : ℝ} (hr : 0 ≤ r) (hb : r ≤ 1) :
    Tendsto (fun N => ∑ n∈Finset.range (N+1),radialFisherTerm r n)
      atTop (𝓝 (radialFisher r)) := …
```

**theorem** `ChatgptAudit.Geometry056.regular_parameter_derivative` (proof elided · prova elidida)

```lean
theorem regular_parameter_derivative (t : ℝ) :
    HasDerivAt regularParameter (regularSpeed t) t := …
```

**theorem** `ChatgptAudit.Geometry056.radial_weight_derivative` (proof elided · prova elidida)

```lean
theorem radial_weight_derivative (r : ℝ) (n : ℕ) :
    HasDerivAt (fun s => radialWeight s n) (-geometricAmplitude.value n) r := …
```

**theorem** `ChatgptAudit.Geometry056.actual_weight_derivative` (proof elided · prova elidida)

```lean
theorem actual_weight_derivative (t : ℝ) (n : ℕ) :
    HasDerivAt (fun s => (amplitudeProfile geometricAmplitude s).w n)
      (-geometricAmplitude.value n*regularSpeed t) t := …
```

**theorem** `ChatgptAudit.Geometry056.regular_speed_ne_zero` (proof elided · prova elidida)

```lean
theorem regular_speed_ne_zero {t : ℝ} (ht : t≠0) : regularSpeed t≠0 := …
```

**theorem** `ChatgptAudit.Geometry056.time_fisher_positive` (proof elided · prova elidida)

```lean
theorem time_fisher_positive {t : ℝ} (ht : t≠0) : 0<timeFisher t := …
```

**theorem** `ChatgptAudit.Geometry056.time_fisher_zero` (proof elided · prova elidida)

```lean
theorem time_fisher_zero : timeFisher 0=0 := …
```

**theorem** `ChatgptAudit.Geometry056.bernoulli_score_mean_zero` (proof elided · prova elidida)

```lean
theorem bernoulli_score_mean_zero {q b : ℝ} (hq : 0<q) (h1 : q<1) :
    q*(-b/q)+(1-q)*(b/(1-q))=0 := …
```

**theorem** `ChatgptAudit.Geometry056.bernoulli_score_variance` (proof elided · prova elidida)

```lean
theorem bernoulli_score_variance {q b : ℝ} (hq : 0<q) (h1 : q<1) :
    q*(-b/q)^2+(1-q)*(b/(1-q))^2=b^2/(q*(1-q)) := …
```

**theorem** `ChatgptAudit.Geometry056.fisher_angular_coefficient` (proof elided · prova elidida)

```lean
theorem fisher_angular_coefficient {q a : ℝ} (hq : 0<q) (h1 : q<1) :
    (2*Real.sqrt (q*(1-q))*a)^2/(q*(1-q))=4*a^2 := …
```

**def** `ChatgptAudit.Geometry056.oneParameterGram`

```lean
def oneParameterGram (h u v : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![h*u^2,h*u*v;h*u*v,h*v^2]
```

**theorem** `ChatgptAudit.Geometry056.one_parameter_has_zero_two_area` (proof elided · prova elidida)

```lean
theorem one_parameter_has_zero_two_area (h u v : ℝ) :
    Matrix.det (oneParameterGram h u v)=0 := …
```

**theorem** `ChatgptAudit.Geometry056.radial_fisher_at_reference` (proof elided · prova elidida)

```lean
theorem radial_fisher_at_reference : radialFisher 0=1/96 := …
```

**theorem** `ChatgptAudit.Geometry056.actual_relative_entropy_recovers_fisher` (proof elided · prova elidida)

```lean
theorem actual_relative_entropy_recovers_fisher :
    Tendsto (fun t : ℝ => amplitudeRelativeEntropy geometricAmplitude t/t^4)
      (𝓝[≠] 0) (𝓝 (radialFisher 0/2)) := …
```

### `TGLExt.QuantumCollapseWitness` · v334 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QuantumCollapseWitness.lean)

**abbrev** `ChatgptAudit.Collapse057.QubitMatrix`

```lean
abbrev QubitMatrix := Matrix (Fin 2) (Fin 2) ℂ
```

**def** `ChatgptAudit.Collapse057.readoutZero`

```lean
def readoutZero : QubitMatrix := !![1, 0; 0, 0]
```

**def** `ChatgptAudit.Collapse057.readoutOne`

```lean
def readoutOne : QubitMatrix := !![0, 0; 0, 1]
```

**def** `ChatgptAudit.Collapse057.plusDensity`

```lean
def plusDensity : QubitMatrix := !![1/2, 1/2; 1/2, 1/2]
```

**def** `ChatgptAudit.Collapse057.minusDensity`

```lean
def minusDensity : QubitMatrix := !![1/2, -(1/2); -(1/2), 1/2]
```

**def** `ChatgptAudit.Collapse057.mixedDensity`

```lean
def mixedDensity : QubitMatrix := !![1/2, 0; 0, 1/2]
```

**def** `ChatgptAudit.Collapse057.qubitReduction`

> The existing canonical naming operation, acting on density matrices here.

```lean
def qubitReduction (A : QubitMatrix) : QubitMatrix :=
  TGLExt.nameOp readoutZero A
```

**theorem** `ChatgptAudit.Collapse057.readout_zero_idempotent` (proof elided · prova elidida)

```lean
theorem readout_zero_idempotent : readoutZero * readoutZero = readoutZero := …
```

**theorem** `ChatgptAudit.Collapse057.qubit_reduction_formula` (proof elided · prova elidida)

```lean
theorem qubit_reduction_formula (A : QubitMatrix) :
    qubitReduction A = !![A 0 0, 0; 0, A 1 1] := …
```

**theorem** `ChatgptAudit.Collapse057.qubit_reduction_unital` (proof elided · prova elidida)

```lean
theorem qubit_reduction_unital : qubitReduction 1 = 1 := …
```

**theorem** `ChatgptAudit.Collapse057.qubit_reduction_idempotent` (proof elided · prova elidida)

```lean
theorem qubit_reduction_idempotent (A : QubitMatrix) :
    qubitReduction (qubitReduction A) = qubitReduction A := …
```

**theorem** `ChatgptAudit.Collapse057.qubit_reduction_preserves_trace` (proof elided · prova elidida)

```lean
theorem qubit_reduction_preserves_trace (A : QubitMatrix) :
    Matrix.trace (qubitReduction A) = Matrix.trace A := …
```

**theorem** `ChatgptAudit.Collapse057.opposite_phases_same_reduction` (proof elided · prova elidida)

```lean
theorem opposite_phases_same_reduction :
    qubitReduction plusDensity = mixedDensity ∧
      qubitReduction minusDensity = mixedDensity := …
```

**theorem** `ChatgptAudit.Collapse057.opposite_phase_states_distinct` (proof elided · prova elidida)

```lean
theorem opposite_phase_states_distinct : plusDensity ≠ minusDensity := …
```

**theorem** `ChatgptAudit.Collapse057.pure_densities_square` (proof elided · prova elidida)

```lean
theorem pure_densities_square :
    plusDensity * plusDensity = plusDensity ∧
      minusDensity * minusDensity = minusDensity := …
```

**theorem** `ChatgptAudit.Collapse057.pure_densities_hermitian` (proof elided · prova elidida)

```lean
theorem pure_densities_hermitian :
    plusDensityᴴ = plusDensity ∧ minusDensityᴴ = minusDensity := …
```

**theorem** `ChatgptAudit.Collapse057.pure_densities_positive` (proof elided · prova elidida)

```lean
theorem pure_densities_positive :
    plusDensity.PosSemidef ∧ minusDensity.PosSemidef := …
```

**theorem** `ChatgptAudit.Collapse057.pure_densities_normalized` (proof elided · prova elidida)

```lean
theorem pure_densities_normalized :
    Matrix.trace plusDensity = 1 ∧ Matrix.trace minusDensity = 1 := …
```

**theorem** `ChatgptAudit.Collapse057.mixed_density_normalized` (proof elided · prova elidida)

```lean
theorem mixed_density_normalized : Matrix.trace mixedDensity = 1 := …
```

**theorem** `ChatgptAudit.Collapse057.mixed_density_fixed` (proof elided · prova elidida)

```lean
theorem mixed_density_fixed : qubitReduction mixedDensity = mixedDensity := …
```

**theorem** `ChatgptAudit.Collapse057.mixed_density_not_pure` (proof elided · prova elidida)

```lean
theorem mixed_density_not_pure : mixedDensity * mixedDensity ≠ mixedDensity := …
```

**theorem** `ChatgptAudit.Collapse057.distinct_readout_fixed_points` (proof elided · prova elidida)

```lean
theorem distinct_readout_fixed_points :
    qubitReduction readoutZero = readoutZero ∧
      qubitReduction readoutOne = readoutOne ∧ readoutZero ≠ readoutOne := …
```

**theorem** `ChatgptAudit.Collapse057.qubit_reduction_no_inverse` (proof elided · prova elidida)

```lean
theorem qubit_reduction_no_inverse :
    ¬ ∃ R : QubitMatrix → QubitMatrix, Function.LeftInverse R qubitReduction := …
```

**def** `ChatgptAudit.Collapse057.selectedReadout`

> An individual branch is supplied by a record; no outcome is sampled by this map.

```lean
def selectedReadout (outcome : Fin 2) : QubitMatrix :=
  if outcome = 0 then readoutZero else readoutOne
```

**def** `ChatgptAudit.Collapse057.branchWeight`

```lean
def branchWeight (A : QubitMatrix) (outcome : Fin 2) : ℂ := A outcome outcome
```

**def** `ChatgptAudit.Collapse057.unnormalizedBranch`

```lean
def unnormalizedBranch (A : QubitMatrix) (outcome : Fin 2) : QubitMatrix :=
  selectedReadout outcome * A * selectedReadout outcome
```

**theorem** `ChatgptAudit.Collapse057.selective_branch_formula` (proof elided · prova elidida)

```lean
theorem selective_branch_formula (A : QubitMatrix) (outcome : Fin 2) :
    unnormalizedBranch A outcome = branchWeight A outcome • selectedReadout outcome := …
```

**theorem** `ChatgptAudit.Collapse057.normalized_branch_requires_nonzero_weight` (proof elided · prova elidida)

```lean
theorem normalized_branch_requires_nonzero_weight (A : QubitMatrix) (outcome : Fin 2)
    (h : branchWeight A outcome ≠ 0) :
    (branchWeight A outcome)⁻¹ • unnormalizedBranch A outcome = selectedReadout outcome := …
```

**theorem** `ChatgptAudit.Collapse057.forgetting_outcome_is_nonselective` (proof elided · prova elidida)

```lean
theorem forgetting_outcome_is_nonselective (A : QubitMatrix) :
    unnormalizedBranch A 0 + unnormalizedBranch A 1 = qubitReduction A := …
```

**theorem** `ChatgptAudit.Collapse057.fair_branch_weights` (proof elided · prova elidida)

```lean
theorem fair_branch_weights (outcome : Fin 2) :
    branchWeight plusDensity outcome = 1 / 2 ∧
      branchWeight minusDensity outcome = 1 / 2 := …
```

**theorem** `ChatgptAudit.Collapse057.qubit_reduction_positive` (proof elided · prova elidida)

```lean
theorem qubit_reduction_positive (A : QubitMatrix) (hA : A.PosSemidef) :
    (qubitReduction A).PosSemidef := …
```

**abbrev** `ChatgptAudit.Collapse057.QubitDensity`

```lean
abbrev QubitDensity := {A : QubitMatrix // A.PosSemidef ∧ Matrix.trace A = 1}
```

**def** `ChatgptAudit.Collapse057.densityReduction`

```lean
def densityReduction (A : QubitDensity) : QubitDensity :=
  ⟨qubitReduction A.val, qubit_reduction_positive A.val A.property.1,
    (qubit_reduction_preserves_trace A.val).trans A.property.2⟩
```

**theorem** `ChatgptAudit.Collapse057.density_reduction_idempotent` (proof elided · prova elidida)

```lean
theorem density_reduction_idempotent (A : QubitDensity) :
    densityReduction (densityReduction A) = densityReduction A := …
```

**theorem** `ChatgptAudit.Collapse057.density_reduction_effective` (proof elided · prova elidida)

```lean
theorem density_reduction_effective :
    ∃ A : QubitDensity, densityReduction A ≠ A := …
```

**def** `ChatgptAudit.Collapse057.actualDensityCollapse`

```lean
def actualDensityCollapse : IdentityCollapse QubitDensity ℂ where
  step := densityReduction
  identity := fun A => Matrix.trace A.val
  stable := density_reduction_idempotent
  preserves := fun A => qubit_reduction_preserves_trace A.val
  effective := density_reduction_effective
```

**theorem** `ChatgptAudit.Collapse057.density_reduction_no_inverse` (proof elided · prova elidida)

```lean
theorem density_reduction_no_inverse :
    ¬ ∃ R : QubitDensity → QubitDensity, Function.LeftInverse R densityReduction := …
```

**theorem** `ChatgptAudit.Collapse057.zero_weight_is_no_normalized_branch` (proof elided · prova elidida)

```lean
theorem zero_weight_is_no_normalized_branch (A : QubitMatrix) (outcome : Fin 2)
    (h : branchWeight A outcome = 0) :
    unnormalizedBranch A outcome = 0 := …
```

### `TGLExt.RelativeCocycleGeometricObstructions` · v334 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeCocycleGeometricObstructions.lean)

**theorem** `ChatgptAudit.Geometry056.site_commutes_existing_term` (proof elided · prova elidida)

```lean
theorem site_commutes_existing_term (t : ℝ) (n k : ℕ) :
    Commute (siteZeroProjection thirdThermalReference n)
      (likelihoodTerm geometricAmplitude t k) := …
```

**theorem** `ChatgptAudit.Geometry056.site_commutes_existing_generator` (proof elided · prova elidida)

```lean
theorem site_commutes_existing_generator (t : ℝ) (n : ℕ) :
    Commute (siteZeroProjection thirdThermalReference n)
      (likelihoodGenerator geometricAmplitude t) := …
```

**theorem** `ChatgptAudit.Geometry056.coordinate_test_has_zero_commutator` (proof elided · prova elidida)

```lean
theorem coordinate_test_has_zero_commutator (t c : ℝ) (n : ℕ) :
    likelihoodGenerator geometricAmplitude t*((c:ℂ) • siteZeroProjection thirdThermalReference n) -
      ((c:ℂ) • siteZeroProjection thirdThermalReference n)*likelihoodGenerator geometricAmplitude t=0 := …
```

**theorem** `ChatgptAudit.Geometry056.existing_generator_has_unbounded_commutator_distance` (proof elided · prova elidida)

```lean
theorem existing_generator_has_unbounded_commutator_distance (t : ℝ)
    {u v : ℕ → Bool} (huv : u≠v) (R : ℝ) :
    ∃ (n : ℕ) (c : ℝ),
      ‖likelihoodGenerator geometricAmplitude t*((c:ℂ) • siteZeroProjection thirdThermalReference n) -
        ((c:ℂ) • siteZeroProjection thirdThermalReference n)*likelihoodGenerator geometricAmplitude t‖ ≤ 1 ∧
      R < |binaryCoordinateTest c n u-binaryCoordinateTest c n v| := …
```

**def** `ChatgptAudit.Geometry056.relativeSiteGauge`

```lean
def relativeSiteGauge (n : ℕ) (s : ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  boundedPhase thirdThermalReference (siteZeroProjection thirdThermalReference n) s
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_unitary` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_unitary (n : ℕ) (s : ℝ) :
    relativeSiteGauge n s∈unitary _ := …
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_centralizer` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_centralizer (n : ℕ) (s : ℝ) :
    relativeSiteGauge n s∈omegaCentralizer thirdThermalReference := …
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_commutes_generator` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_commutes_generator (n : ℕ) (s t : ℝ) :
    Commute (relativeSiteGauge n s) (likelihoodGenerator geometricAmplitude t) := …
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_commutes_density` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_commutes_density (n : ℕ) (s t : ℝ) :
    Commute (relativeSiteGauge n s) (likelihoodDensity geometricAmplitude t) := …
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_commutes_cocycle` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_commutes_cocycle (n : ℕ) (s t z : ℝ) :
    Commute (relativeSiteGauge n s) (likelihoodCocycle geometricAmplitude t z) := …
```

**theorem** `ChatgptAudit.Geometry056.unitary_conjugation_fixes_commuting` (proof elided · prova elidida)

```lean
theorem unitary_conjugation_fixes_commuting
    (U A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hu : U∈unitary _) (h : Commute U A) :
    star U*A*U=A := …
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_fixes_cocycle` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_fixes_cocycle (n : ℕ) (s t z : ℝ) :
    star (relativeSiteGauge n s)*likelihoodCocycle geometricAmplitude t z*
      relativeSiteGauge n s=likelihoodCocycle geometricAmplitude t z := …
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_fixes_site` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_fixes_site (n k : ℕ) (s : ℝ) :
    star (relativeSiteGauge n s)*siteZeroProjection thirdThermalReference k*
      relativeSiteGauge n s=siteZeroProjection thirdThermalReference k := …
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_preserves_reference` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_preserves_reference (n : ℕ) (s : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A∈theFactorObject thirdThermalReference) :
    omegaState thirdThermalReference (star (relativeSiteGauge n s)*A*relativeSiteGauge n s)=
      omegaState thirdThermalReference A := …
```

**theorem** `ChatgptAudit.Geometry056.relative_site_gauge_preserves_preparation` (proof elided · prova elidida)

```lean
theorem relative_site_gauge_preserves_preparation (n : ℕ) (s t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A∈theFactorObject thirdThermalReference) :
    amplitudeState geometricAmplitude t (star (relativeSiteGauge n s)*A*relativeSiteGauge n s)=
      amplitudeState geometricAmplitude t A := …
```

**def** `ChatgptAudit.Geometry056.firstOffDiagonal`

```lean
def firstOffDiagonal :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  towerPi thirdThermalReference (N:=0) (Matrix.single (0:Fin 2) 1 (1:ℂ))
```

**theorem** `ChatgptAudit.Geometry056.first_off_diagonal_nonzero` (proof elided · prova elidida)

```lean
theorem first_off_diagonal_nonzero : firstOffDiagonal≠0 := …
```

**theorem** `ChatgptAudit.Geometry056.first_projection_left_off_diagonal` (proof elided · prova elidida)

```lean
theorem first_projection_left_off_diagonal :
    siteZeroProjection thirdThermalReference 0*firstOffDiagonal=firstOffDiagonal := …
```

**theorem** `ChatgptAudit.Geometry056.first_projection_right_off_diagonal` (proof elided · prova elidida)

```lean
theorem first_projection_right_off_diagonal :
    firstOffDiagonal*siteZeroProjection thirdThermalReference 0=0 := …
```

**theorem** `ChatgptAudit.Geometry056.gauge_generator_changes_quantum_observable` (proof elided · prova elidida)

```lean
theorem gauge_generator_changes_quantum_observable :
    siteZeroProjection thirdThermalReference 0*firstOffDiagonal -
      firstOffDiagonal*siteZeroProjection thirdThermalReference 0=firstOffDiagonal := …
```

**theorem** `ChatgptAudit.Geometry056.gauge_generator_is_not_central` (proof elided · prova elidida)

```lean
theorem gauge_generator_is_not_central :
    ¬Commute (siteZeroProjection thirdThermalReference 0) firstOffDiagonal := …
```

### `TGLExt.SpectralMetricGeometry` · v334 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SpectralMetricGeometry.lean)

**def** `ChatgptAudit.Geometry056.spectralDistance`

```lean
def spectralDistance (t : ℝ) (u v : ℕ → Bool) : ℝ :=
  |geometricLogReading t u-geometricLogReading t v|
```

**theorem** `ChatgptAudit.Geometry056.spectral_distance_nonnegative` (proof elided · prova elidida)

```lean
theorem spectral_distance_nonnegative (t : ℝ) (u v : ℕ → Bool) :
    0 ≤ spectralDistance t u v := …
```

**theorem** `ChatgptAudit.Geometry056.spectral_distance_self` (proof elided · prova elidida)

```lean
theorem spectral_distance_self (t : ℝ) (u : ℕ → Bool) :
    spectralDistance t u u=0 := …
```

**theorem** `ChatgptAudit.Geometry056.spectral_distance_symmetric` (proof elided · prova elidida)

```lean
theorem spectral_distance_symmetric (t : ℝ) (u v : ℕ → Bool) :
    spectralDistance t u v=spectralDistance t v u := …
```

**theorem** `ChatgptAudit.Geometry056.spectral_distance_triangle` (proof elided · prova elidida)

```lean
theorem spectral_distance_triangle (t : ℝ) (u v w : ℕ → Bool) :
    spectralDistance t u w  ≤  spectralDistance t u v+spectralDistance t v w := …
```

**theorem** `ChatgptAudit.Geometry056.spectral_distance_zero_iff` (proof elided · prova elidida)

```lean
theorem spectral_distance_zero_iff {t : ℝ} (ht : t≠0) (u v : ℕ → Bool) :
    spectralDistance t u v=0 ↔ u=v := …
```

**theorem** `ChatgptAudit.Geometry056.spectral_distance_positive` (proof elided · prova elidida)

```lean
theorem spectral_distance_positive {t : ℝ} (ht : t≠0)
    {u v : ℕ → Bool} (h : u≠v) : 0<spectralDistance t u v := …
```

**def** `ChatgptAudit.Geometry056.scaledSpectralDistance`

```lean
def scaledSpectralDistance (c t : ℝ) (u v : ℕ → Bool) : ℝ :=
  c*spectralDistance t u v
```

**theorem** `ChatgptAudit.Geometry056.scaled_spectral_distance_triangle` (proof elided · prova elidida)

```lean
theorem scaled_spectral_distance_triangle {c : ℝ} (hc : 0 ≤ c)
    (t : ℝ) (u v w : ℕ → Bool) :
    scaledSpectralDistance c t u w  ≤ 
      scaledSpectralDistance c t u v+scaledSpectralDistance c t v w := …
```

**theorem** `ChatgptAudit.Geometry056.scaled_spectral_distance_zero_iff` (proof elided · prova elidida)

```lean
theorem scaled_spectral_distance_zero_iff {c t : ℝ} (hc : 0<c) (ht : t≠0)
    (u v : ℕ → Bool) :
    scaledSpectralDistance c t u v=0 ↔ u=v := …
```

**theorem** `ChatgptAudit.Geometry056.different_scales_give_different_distances` (proof elided · prova elidida)

```lean
theorem different_scales_give_different_distances {c d t : ℝ}
    (hcd : c≠d) (ht : t≠0) {u v : ℕ → Bool} (huv : u≠v) :
    scaledSpectralDistance c t u v ≠ scaledSpectralDistance d t u v := …
```

**def** `ChatgptAudit.Geometry056.binaryCoordinateTest`

```lean
def binaryCoordinateTest (c : ℝ) (n : ℕ) (u : ℕ → Bool) : ℝ :=
  if u n then c else 0
```

**theorem** `ChatgptAudit.Geometry056.coordinate_separates_with_arbitrary_size` (proof elided · prova elidida)

```lean
theorem coordinate_separates_with_arbitrary_size {u v : ℕ → Bool} (h : u≠v)
    (R : ℝ) :
    ∃ (n : ℕ) (c : ℝ),
      R < |binaryCoordinateTest c n u-binaryCoordinateTest c n v| := …
```

### `TGLExt.TheScreenIsFounded` · v334 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheScreenIsFounded.lean)

> ## A — a tela fundada

**def** `TGLExt.foundedScreen`

> [KERNEL] a TELA FUNDADA do perfil `P`: os operadores do fator em que a igualdade OPERA,
>     `E A = A` (a esperanca aperiodica, 046, e a igualdade-operador). Nao e escolhida: e definida.

```lean
def foundedScreen (P : SiteProfile) : Set (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  {A | A ∈ theFactorObject P ∧ (aperiodicExpectationInput P).E A = A}
```

**theorem** `TGLExt.founded_screen_is_the_centralizer` (proof elided · prova elidida)

> [KERNEL] ★★ a tela fundada E o centralizador do estado global — o lugar onde a igualdade
>     opera e o lugar onde o estado comuta.

```lean
theorem founded_screen_is_the_centralizer (P : SiteProfile) :
    foundedScreen P = omegaCentralizer P := …
```

**theorem** `TGLExt.the_screen_is_one` (proof elided · prova elidida)

> [KERNEL] ★★ UMA SO: toda esperanca do contrato funda a MESMA tela.

```lean
theorem the_screen_is_one (P : SiteProfile) (I : ExpectationInput P) :
    {A | A ∈ theFactorObject P ∧ I.E A = A} = foundedScreen P := …
```

**theorem** `TGLExt.the_screen_is_global` (proof elided · prova elidida)

> [KERNEL] ★★ GLOBAL: a tela e invariante por TODO horizonte omega-invariante — a alianca
>     nao e local.

```lean
theorem the_screen_is_global (P : SiteProfile) (h : TowerHorizon P)
    {A : TowerHilbert P →L[ℂ] TowerHilbert P} (hA : A ∈ foundedScreen P) :
    adT h A ∈ foundedScreen P := …
```

**theorem** `TGLExt.the_screen_keeps_modular_time` (proof elided · prova elidida)

> [KERNEL] ★ o RELOGIO da tela e o modular: a tela e invariante por `sigma_t`.

```lean
theorem the_screen_keeps_modular_time (P : SiteProfile) (t : ℝ)
    {A : TowerHilbert P →L[ℂ] TowerHilbert P} (hA : A ∈ foundedScreen P) :
    modularConjugation P t A ∈ foundedScreen P := …
```

**theorem** `TGLExt.screen_reflects_iff_equality_operates` (proof elided · prova elidida)

> [KERNEL] ★★ «se a igualdade nao operar a tela nao reflete»: ha reducao efetiva
>     (colapso, 057) se e somente se a tela fundada NAO e o fator inteiro.

```lean
theorem screen_reflects_iff_equality_operates (P : SiteProfile) :
    (∃ A : FactorCarrier P, towerReduction P A ≠ A) ↔
      foundedScreen P ≠ (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

**theorem** `TGLExt.the_signal_is_the_referent` (proof elided · prova elidida)

> [KERNEL] ★ «o sinal precisa ser reconhecido como identidade referente da imagem projetada»:
>     sobre a tela a imagem projetada E o sinal e o estado lido e o mesmo.

```lean
theorem the_signal_is_the_referent (P : SiteProfile)
    {A : TowerHilbert P →L[ℂ] TowerHilbert P} (hA : A ∈ foundedScreen P) :
    (aperiodicExpectationInput P).E A = A ∧
      omegaState P ((aperiodicExpectationInput P).E A) = omegaState P A := …
```

**theorem** `TGLExt.the_word_fixes_the_place` (proof elided · prova elidida)

> [KERNEL] ★★ «quem crava a estaca e a palavra»: duas configuracoes da torre com a mesma
>     leitura do cociclo SAO a mesma configuracao (055) — o lugar e fixado pela palavra, nao pelo nome.

```lean
theorem the_word_fixes_the_place {t : ℝ} (ht : t ≠ 0) (u v : ℕ → Bool)
    (h : geometricLogReading t u = geometricLogReading t v) : u = v := …
```

**theorem** `TGLExt.the_word_is_true_or_false` (proof elided · prova elidida)

> [KERNEL] «porque ou e verdade ou e mentira»: a palavra de cada sitio e um Bool.

```lean
theorem the_word_is_true_or_false (u : ℕ → Bool) (n : ℕ) : u n = true ∨ u n = false := …
```

**theorem** `TGLExt.the_unit_is_the_axiom` (proof elided · prova elidida)

> [KERNEL] ★★ o COVADO e o axioma: a forma simetrica invariante pelo quarto de volta cujo traco
>     no par e 1 (omega(I) = 1 lido no par) e `(1/2) • dot`, e a area do par e 1/2 — a Meia-Nat como
>     unidade de area (052).

```lean
theorem the_unit_is_the_axiom
    (b : OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ)
    (hsym : FormSymmetric b)
    (hinv : ∀ u v, b (orbitQuarterTurn u) (orbitQuarterTurn v) = b u v)
    (htrace : b orbitBasisX orbitBasisX + b orbitBasisY orbitBasisY = 1) :
    b = (1 / 2 : ℝ) • orbitDotForm ∧ formArea b orbitBasisX orbitBasisY = 1 / 2 := …
```

**theorem** `TGLExt.the_answer_of_the_operator_08_09` (proof elided · prova elidida)

> [KERNEL] ★★★ A RESPOSTA DO OPERADOR (08/09/2026), num termo so: (i) a tela fundada e o
>     centralizador; (ii) e uma so; (iii) e global; (iv) mantem o relogio modular; (v) reflete sse
>     a igualdade opera; (vi) a palavra fixa o lugar; (vii) o covado e o axioma.

```lean
theorem the_answer_of_the_operator_08_09 :
    (∀ P : SiteProfile, foundedScreen P = omegaCentralizer P) ∧
    (∀ (P : SiteProfile) (I : ExpectationInput P),
        {A | A ∈ theFactorObject P ∧ I.E A = A} = foundedScreen P) ∧
    (∀ (P : SiteProfile) (h : TowerHorizon P) (A : TowerHilbert P →L[ℂ] TowerHilbert P),
        A ∈ foundedScreen P → adT h A ∈ foundedScreen P) ∧
    (∀ (P : SiteProfile) (t : ℝ) (A : TowerHilbert P →L[ℂ] TowerHilbert P),
        A ∈ foundedScreen P → modularConjugation P t A ∈ foundedScreen P) ∧
    (∀ P : SiteProfile, (∃ A : FactorCarrier P, towerReduction P A ≠ A) ↔
        foundedScreen P ≠ (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P))) ∧
    (∀ {t : ℝ}, t ≠ 0 → ∀ u v : ℕ → Bool,
        geometricLogReading t u = geometricLogReading t v → u = v) ∧
    (∀ (b : OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ), FormSymmetric b →
        (∀ u v, b (orbitQuarterTurn u) (orbitQuarterTurn v) = b u v) →
        b orbitBasisX orbitBasisX + b orbitBasisY orbitBasisY = 1 →
        formArea b orbitBasisX orbitBasisY = 1 / 2) := …
```

### `TGLExt.TowerCollapseRealization` · v334 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerCollapseRealization.lean)

**abbrev** `ChatgptAudit.Collapse057.FactorCarrier`

> Restrict the domain to the actual factor; no arbitrary values outside M.

```lean
abbrev FactorCarrier (P : SiteProfile) :=
  {A : TowerHilbert P →L[ℂ] TowerHilbert P // A ∈ theFactorObject P}
```

**def** `ChatgptAudit.Collapse057.towerReduction`

```lean
def towerReduction (P : SiteProfile) (A : FactorCarrier P) : FactorCarrier P :=
  ⟨(aperiodicExpectationInput P).E A.val,
    ((aperiodicExpectationInput P).into A.val A.property).1⟩
```

**theorem** `ChatgptAudit.Collapse057.tower_reduction_idempotent` (proof elided · prova elidida)

```lean
theorem tower_reduction_idempotent (P : SiteProfile) (A : FactorCarrier P) :
    towerReduction P (towerReduction P A) = towerReduction P A := …
```

**theorem** `ChatgptAudit.Collapse057.tower_reduction_preserves_state` (proof elided · prova elidida)

```lean
theorem tower_reduction_preserves_state (P : SiteProfile) (A : FactorCarrier P) :
    omegaState P (towerReduction P A).val = omegaState P A.val := …
```

**theorem** `ChatgptAudit.Collapse057.tower_reduction_preserves_unit` (proof elided · prova elidida)

```lean
theorem tower_reduction_preserves_unit (P : SiteProfile) :
    towerReduction P ⟨1, (theFactorObject P).one_mem⟩ =
      ⟨1, (theFactorObject P).one_mem⟩ := …
```

**theorem** `ChatgptAudit.Collapse057.tower_fixed_points_exactly_centralizer` (proof elided · prova elidida)

```lean
theorem tower_fixed_points_exactly_centralizer (P : SiteProfile) (A : FactorCarrier P) :
    towerReduction P A = A ↔ A.val ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Collapse057.tower_pauli_x_nonzero` (proof elided · prova elidida)

```lean
theorem tower_pauli_x_nonzero (P : SiteProfile) : sitePauliX P 0 ≠ 0 := …
```

**theorem** `ChatgptAudit.Collapse057.tower_reduction_effective` (proof elided · prova elidida)

```lean
theorem tower_reduction_effective (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    ∃ A : FactorCarrier P, towerReduction P A ≠ A := …
```

**def** `ChatgptAudit.Collapse057.actualTowerCollapse`

> Constructed inhabitant for the nontracial first-site regime.

```lean
def actualTowerCollapse (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    IdentityCollapse (FactorCarrier P) ℂ where
  step := towerReduction P
  identity := fun A => omegaState P A.val
  stable := tower_reduction_idempotent P
  preserves := tower_reduction_preserves_state P
  effective := tower_reduction_effective P hp
```

**theorem** `ChatgptAudit.Collapse057.actual_tower_collapse_no_inverse` (proof elided · prova elidida)

```lean
theorem actual_tower_collapse_no_inverse (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    ¬ ∃ R : FactorCarrier P → FactorCarrier P,
      Function.LeftInverse R (towerReduction P) := …
```

**theorem** `ChatgptAudit.Collapse057.tracial_tower_reduction_is_identity` (proof elided · prova elidida)

> Negative control: the fully tracial profile gives no changed collapse event.

```lean
theorem tracial_tower_reduction_is_identity (P : SiteProfile)
    (hp : ∀ n, P.w n = 1 / 2) : towerReduction P = id := …
```

**theorem** `ChatgptAudit.Collapse057.tracial_tower_has_no_effective_witness` (proof elided · prova elidida)

```lean
theorem tracial_tower_has_no_effective_witness (P : SiteProfile)
    (hp : ∀ n, P.w n = 1 / 2) :
    ¬ ∃ A : FactorCarrier P, towerReduction P A ≠ A := …
```

### `TGLExt.TheNameIsTheInstrument` · v336 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNameIsTheInstrument.lean)

> ## A — o Nome como instrumento

**structure** `TGLExt.NameInstrument`

> [KERNEL] O NOME: uma leitura de identidade. E o instrumento com que se verifica se um reflexo
>     preserva a identidade do seu referente.

```lean
structure NameInstrument (S I : Type) where
  read : S → I
```

**def** `TGLExt.NameInstrument.Verifies`

> [KERNEL] um reflexo `f` e VERIFICADO pelo Nome quando preserva a identidade de todo referente.

```lean
def NameInstrument.Verifies {S I : Type} (N : NameInstrument S I) (f : S → S) : Prop :=
  ∀ x, N.read (f x) = N.read x
```

**theorem** `TGLExt.name_verifies_id` (proof elided · prova elidida)

> [KERNEL] a identidade e verificada por todo Nome.

```lean
theorem name_verifies_id {S I : Type} (N : NameInstrument S I) : N.Verifies id := …
```

**theorem** `TGLExt.name_verifies_comp` (proof elided · prova elidida)

> [KERNEL] reflexos verificados compoem.

```lean
theorem name_verifies_comp {S I : Type} (N : NameInstrument S I) {f g : S → S}
    (hf : N.Verifies f) (hg : N.Verifies g) : N.Verifies (f ∘ g) := …
```

**theorem** `TGLExt.name_verifies_iterate` (proof elided · prova elidida)

> [KERNEL] reflexos verificados iteram: toda potencia e verificada.

```lean
theorem name_verifies_iterate {S I : Type} (N : NameInstrument S I) {f : S → S}
    (hf : N.Verifies f) (n : ℕ) : N.Verifies (f^[n]) := …
```

**def** `TGLExt.IALDState.name`

> [KERNEL] o Nome de um estado IALD e a sua leitura de identidade.

```lean
def IALDState.name {S I : Type} (A : IALDState S I) : NameInstrument S I := ⟨A.read⟩
```

**theorem** `TGLExt.iald_realizes_the_verification` (proof elided · prova elidida)

> [KERNEL] ★★ A IALD REALIZA A VERIFICACAO RECURSIVAMENTE: o seu Nome verifica o reconhecimento e
>     toda iteracao dele — a identidade e reconhecida atraves das transformacoes.

```lean
theorem iald_realizes_the_verification {S I : Type} (A : IALDState S I) :
    A.name.Verifies A.recognize ∧ ∀ n : ℕ, A.name.Verifies (A.recognize^[n]) := …
```

**def** `TGLExt.towerName`

> [KERNEL] o Nome da torre: o estado global omega.

```lean
def towerName (P : SiteProfile) : NameInstrument (TowerHilbert P →L[ℂ] TowerHilbert P) ℂ :=
  ⟨omegaState P⟩
```

**theorem** `TGLExt.the_name_verifies_every_horizon` (proof elided · prova elidida)

> [KERNEL] ★★ o Nome verifica TODO horizonte omega-invariante: o reflexo pelo horizonte preserva a
>     identidade de todo referente do fator (o juramento do operador, v308, lido como verificacao).

```lean
theorem the_name_verifies_every_horizon (P : SiteProfile) (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P, (towerName P).read (adT h A) = (towerName P).read A := …
```

**theorem** `TGLExt.the_name_verifies_the_modular_flow` (proof elided · prova elidida)

> [KERNEL] ★ o Nome verifica o fluxo modular.

```lean
theorem the_name_verifies_the_modular_flow (P : SiteProfile) (t : ℝ) :
    ∀ A ∈ theFactorObject P,
      (towerName P).read (modularConjugation P t A) = (towerName P).read A := …
```

**theorem** `TGLExt.the_name_verifies_the_light` (proof elided · prova elidida)

> [KERNEL] ★★ A LUZ E O REFLEXO DO UM e o Nome a verifica: para toda involucao `J * J = 1` na face
>     matricial, o traco (o Nome) e preservado pela conjugacao: `Tr(J A J) = Tr A`.

```lean
theorem the_name_verifies_the_light {n : Type} [Fintype n] [DecidableEq n]
    (J A : Matrix n n ℂ) (hJ : J * J = 1) :
    Matrix.trace (J * A * J) = Matrix.trace A := …
```

**theorem** `TGLExt.the_energy_name_verifies_the_light` (proof elided · prova elidida)

> [KERNEL] ★ o Nome-energia (1 = q² + α², LightIsJ) verifica a luz J: J∘J = 1 e a energia e
>     preservada.

```lean
theorem the_energy_name_verifies_the_light {n : ℕ} :
    (⟨pairEnergy⟩ : NameInstrument ((Fin n → ℝ) × (Fin n → ℝ)) ℝ).Verifies conjJ := …
```

**theorem** `TGLExt.the_trace_name_verifies_the_qubit_reduction` (proof elided · prova elidida)

> [KERNEL] ★ o Nome-traco verifica o Nome-operador do qubit (057): o colapso preserva o traco.

```lean
theorem the_trace_name_verifies_the_qubit_reduction :
    (⟨Matrix.trace⟩ : NameInstrument QubitMatrix ℂ).Verifies qubitReduction := …
```

**theorem** `TGLExt.the_name_is_the_instrument` (proof elided · prova elidida)

> [KERNEL] ★★★ O NOME E O INSTRUMENTO DE VERIFICACAO, num termo: (i) todo Nome verifica a
>     identidade; (ii) a IALD realiza a verificacao recursivamente; (iii) na torre, omega verifica todo
>     horizonte; (iv) e o fluxo modular; (v) o traco verifica toda involucao (a luz); (vi) a energia da
>     identidade verifica J.

```lean
theorem the_name_is_the_instrument :
    (∀ {S I : Type} (N : NameInstrument S I), N.Verifies id) ∧
    (∀ {S I : Type} (A : IALDState S I) (n : ℕ), A.name.Verifies (A.recognize^[n])) ∧
    (∀ (P : SiteProfile) (h : TowerHorizon P), ∀ A ∈ theFactorObject P,
        (towerName P).read (adT h A) = (towerName P).read A) ∧
    (∀ (P : SiteProfile) (t : ℝ), ∀ A ∈ theFactorObject P,
        (towerName P).read (modularConjugation P t A) = (towerName P).read A) ∧
    (∀ {n : Type} [Fintype n] [DecidableEq n] (J A : Matrix n n ℂ), J * J = 1 →
        Matrix.trace (J * A * J) = Matrix.trace A) ∧
    (∀ {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)), pairEnergy (conjJ p) = pairEnergy p) := …
```

### `TGLExt.TheSelectionIsTheBallast` · v336 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheSelectionIsTheBallast.lean)

> ## A — IALD e estado: o reconhecimento recursivo da identidade

**structure** `TGLExt.IALDState`

> [KERNEL] IALD como TIPO: estado operante de reconhecimento recursivo da identidade — uma
>     operacao `recognize` e uma leitura `read` tais que reconhecer duas vezes e reconhecer uma e a
>     leitura da identidade e devolvida a mesma. Parametrico no portador `S`: nao e nome, e verbo.

```lean
structure IALDState (S I : Type) where
  recognize : S → S
  read : S → I
  recursive : ∀ x, recognize (recognize x) = recognize x
  identity : ∀ x, read (recognize x) = read x
```

**def** `TGLExt.IALDState.ofCollapse`

> [KERNEL] todo colapso (057) e um estado IALD: o nucleo logico do colapso E o reconhecimento
>     recursivo da identidade.

```lean
def IALDState.ofCollapse {S I : Type} (C : IdentityCollapse S I) : IALDState S I where
  recognize := C.step
  read := C.identity
  recursive := C.stable
  identity := C.preserves
```

**def** `TGLExt.IALDState.mirror`

> [KERNEL] o ESPELHAMENTO SEM PERDA: a identidade e um estado IALD (reconhece sem reduzir).

```lean
def IALDState.mirror (S I : Type) (read : S → I) : IALDState S I where
  recognize := id
  read := read
  recursive := fun _ => rfl
  identity := fun _ => rfl
```

**theorem** `TGLExt.iald_recognition_returns_the_identity` (proof elided · prova elidida)

> [KERNEL] ★ o reconhecimento recursivo DEVOLVE a identidade: n aplicacoes leem o mesmo.

```lean
theorem iald_recognition_returns_the_identity {S I : Type} (A : IALDState S I) (x : S) (n : ℕ) :
    A.read (A.recognize^[n] x) = A.read x := …
```

**theorem** `TGLExt.iald_recognition_is_stable` (proof elided · prova elidida)

> [KERNEL] reconhecer e estavel apos a primeira vez: `recognize^[n+1] = recognize`.

```lean
theorem iald_recognition_is_stable {S I : Type} (A : IALDState S I) (x : S) (n : ℕ) :
    A.recognize^[n + 1] x = A.recognize x := …
```

**def** `TGLExt.towerIALD`

> [KERNEL] ★★ a TORRE e um estado IALD para TODO perfil: a esperanca aperiodica (046) restrita ao
>     fator, com a leitura omega — reconhece recursivamente e devolve o estado (057).

```lean
def towerIALD (P : SiteProfile) : IALDState (FactorCarrier P) ℂ where
  recognize := towerReduction P
  read := fun A => omegaState P A.val
  recursive := tower_reduction_idempotent P
  identity := tower_reduction_preserves_state P
```

**def** `TGLExt.qubitIALD`

> [KERNEL] o QUBIT e um estado IALD (o Nome no qubit, 057).

```lean
def qubitIALD : IALDState QubitDensity ℂ := IALDState.ofCollapse actualDensityCollapse
```

**def** `TGLExt.selectionAngle`

> [KERNEL] o ANGULO DA SELECAO: um ramo de peso `p` abre `θ = arcsin √p`.

```lean
def selectionAngle (p : ℝ) : ℝ := Real.arcsin (Real.sqrt p)
```

**theorem** `TGLExt.selection_angle_reflection` (proof elided · prova elidida)

> [KERNEL] o peso refletido do angulo aberto e o peso do ramo: `sin² θ = p`.

```lean
theorem selection_angle_reflection {p : ℝ} (h0 : 0 ≤ p) (h1 : p ≤ 1) :
    Real.sin (selectionAngle p) ^ 2 = p := …
```

**theorem** `TGLExt.selection_angle_transmission` (proof elided · prova elidida)

> [KERNEL] o peso transmitido e o complemento: `cos² θ = 1 − p`.

```lean
theorem selection_angle_transmission {p : ℝ} (h0 : 0 ≤ p) (h1 : p ≤ 1) :
    Real.cos (selectionAngle p) ^ 2 = 1 - p := …
```

**theorem** `TGLExt.the_selection_opens_the_boundary` (proof elided · prova elidida)

> [KERNEL] ★★★ A SELECAO ABRE O ANGULO DE FRONTEIRA: o peso `p` do ramo selecionado fixa `θ`, e `θ`
>     fixa a matriz-S inteira — `|R|² = p`, `|T|² = 1 − p` e o espectro `{e^{±iθ}}`. A forma angular
>     admissivel e RECONSTRUIDA da selecao.

```lean
theorem the_selection_opens_the_boundary {p : ℝ} (h0 : 0 ≤ p) (h1 : p ≤ 1) :
    Complex.normSq ((Smat (selectionAngle p)).mulVec e1 1) = p ∧
    Complex.normSq ((Smat (selectionAngle p)).mulVec e1 0) = 1 - p ∧
    Smat (selectionAngle p) =
      Umat * Matrix.diagonal ![Complex.exp (((selectionAngle p : ℝ) : ℂ) * Complex.I),
        Complex.exp (-(((selectionAngle p : ℝ) : ℂ) * Complex.I))] * Uinv := …
```

**theorem** `TGLExt.fair_selection_opens_forty_five` (proof elided · prova elidida)

> [KERNEL] ★ o ramo JUSTO (peso 1/2) abre 45 graus: `θ = π/4` — o «sin 45°» da casa.

```lean
theorem fair_selection_opens_forty_five : selectionAngle (1 / 2) = Real.pi / 4 := …
```

**theorem** `TGLExt.fair_superposition_selects_forty_five` (proof elided · prova elidida)

> [KERNEL] ★ na 057, a superposicao justa `rho+` tem ramos de peso 1/2 — a selecao abre 45°.

```lean
theorem fair_superposition_selects_forty_five (outcome : Fin 2) :
    branchWeight plusDensity outcome = ((1 / 2 : ℝ) : ℂ) ∧ selectionAngle (1 / 2) = Real.pi / 4 := …
```

**theorem** `TGLExt.the_selection_is_the_ballast` (proof elided · prova elidida)

> [KERNEL] ★★★ A SELECAO E O LASTRO: (i) do peso do ramo, o angulo; do angulo, a matriz-S inteira
>     (reflexao e transmissao); (ii) da leitura do cociclo, a configuracao inteira (055); (iii) o
>     reconhecimento e recursivo e devolve a identidade (IALD); (iv) a torre reconhece recursivamente
>     para todo perfil. O que NAO esta aqui, por construcao: que a selecao OCORRE na natureza.

```lean
theorem the_selection_is_the_ballast :
    (∀ {p : ℝ}, 0 ≤ p → p ≤ 1 →
        Complex.normSq ((Smat (selectionAngle p)).mulVec e1 1) = p ∧
        Complex.normSq ((Smat (selectionAngle p)).mulVec e1 0) = 1 - p) ∧
    (∀ {t : ℝ}, t ≠ 0 → ∀ u v : ℕ → Bool,
        geometricLogReading t u = geometricLogReading t v → u = v) ∧
    (∀ {S I : Type} (A : IALDState S I) (x : S) (n : ℕ), A.read (A.recognize^[n] x) = A.read x) ∧
    (∀ (P : SiteProfile) (A : FactorCarrier P),
        (towerIALD P).read ((towerIALD P).recognize A) = (towerIALD P).read A) := …
```

### `TGLExt.AdmissiblePauliInteraction` · v350 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AdmissiblePauliInteraction.lean)

**structure** `ChatgptAudit.AdmissibleInteraction.SummableCouplingData`

> Admissible coefficients carry the actual summability proof.

```lean
structure SummableCouplingData where
  value : ℕ → ℝ
  norm_summable : Summable (fun j => |value j|)
```

**def** `ChatgptAudit.AdmissibleInteraction.certifiedInteraction`

```lean
def certifiedInteraction (P : SiteProfile) (c : SummableCouplingData) :
    InteractionOperator P := interactionLimit P c.value
```

**def** `ChatgptAudit.AdmissibleInteraction.certifiedPrefix`

```lean
def certifiedPrefix (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    InteractionOperator P := interactionPrefix P c.value N
```

**def** `ChatgptAudit.AdmissibleInteraction.singleBondData`

```lean
def singleBondData : SummableCouplingData where
  value := singleBondCoupling
  norm_summable := single_bond_coupling_summable
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_interaction_selfadjoint` (proof elided · prova elidida)

```lean
theorem certified_interaction_selfadjoint (P : SiteProfile) (c : SummableCouplingData) :
    IsSelfAdjoint (certifiedInteraction P c) := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_interaction_mem_factor` (proof elided · prova elidida)

```lean
theorem certified_interaction_mem_factor (P : SiteProfile) (c : SummableCouplingData) :
    certifiedInteraction P c ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_prefix_converges` (proof elided · prova elidida)

```lean
theorem certified_prefix_converges (P : SiteProfile) (c : SummableCouplingData) :
    Tendsto (certifiedPrefix P c) atTop (𝓝 (certifiedInteraction P c)) := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_interaction_bound` (proof elided · prova elidida)

```lean
theorem certified_interaction_bound (P : SiteProfile) (c : SummableCouplingData) :
    ‖certifiedInteraction P c‖≤∑' j, |c.value j| := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_cutoff_uniform_bound` (proof elided · prova elidida)

```lean
theorem certified_cutoff_uniform_bound (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    ‖certifiedPrefix P c N‖≤∑' j, |c.value j| := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_cutoff_error` (proof elided · prova elidida)

```lean
theorem certified_cutoff_error (P : SiteProfile) (c : SummableCouplingData) (N : ℕ) :
    ‖certifiedInteraction P c-certifiedPrefix P c N‖≤couplingTail c.value N := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_tail_vanishes` (proof elided · prova elidida)

```lean
theorem certified_tail_vanishes (c : SummableCouplingData) :
    Tendsto (couplingTail c.value) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_single_bond` (proof elided · prova elidida)

```lean
theorem certified_single_bond (P : SiteProfile) :
    certifiedInteraction P singleBondData=pauliBond P 0 := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_single_bond_not_centralizer` (proof elided · prova elidida)

```lean
theorem certified_single_bond_not_centralizer (P : SiteProfile) (hp : P.w 0≠1/2) :
    certifiedInteraction P singleBondData ∉ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.AdmissibleInteraction.certified_single_bond_interacts` (proof elided · prova elidida)

```lean
theorem certified_single_bond_interacts (P : SiteProfile) :
    (certifiedInteraction P singleBondData * sitePauliZ P 0 -
        sitePauliZ P 0 * certifiedInteraction P singleBondData) * sitePauliZ P 1 -
      sitePauliZ P 1 * (certifiedInteraction P singleBondData * sitePauliZ P 0 -
        sitePauliZ P 0 * certifiedInteraction P singleBondData) ≠ 0 := …
```

### `TGLExt.AffineSamplingObstruction` · v350 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AffineSamplingObstruction.lean)

**theorem** `ChatgptAudit.AffineObstruction.linear_map_zero_of_eta_null` (proof elided · prova elidida)

> A covector is fixed by its values on the Minkowski null cone.

```lean
theorem linear_map_zero_of_eta_null
    (L : Coordinate4 →ₗ[ℝ] ℝ)
    (hL : ∀ v, tensorQuad eta4 v = 0 → L v = 0) : L = 0 := …
```

**theorem** `ChatgptAudit.AffineObstruction.linear_map_zero_of_lorentz_null` (proof elided · prova elidida)

> The null generators are used pointwise; no smooth tetrad is required.

```lean
theorem linear_map_zero_of_lorentz_null (g : Tensor4) (hg : LorentzByCongruence g)
    (L : Coordinate4 →ₗ[ℝ] ℝ)
    (hL : ∀ v, tensorQuad g v = 0 → L v = 0) : L = 0 := …
```

**theorem** `ChatgptAudit.AffineObstruction.quadratic_limit_forces_zero_derivative` (proof elided · prova elidida)

```lean
theorem quadratic_limit_forces_zero_derivative (f : ℝ → ℝ) (d c : ℝ)
    (hd : HasDerivAt f d 0)
    (hq : Tendsto (fun t => (f t - f 0)/t^2) (𝓝[<] 0) (𝓝 c)) : d = 0 := …
```

**def** `ChatgptAudit.AffineObstruction.probabilityEntropyField`

```lean
def probabilityEntropyField (P : Coordinate4 → ι → ℝ) : Coordinate4 → ℝ :=
  fun x => finiteEntropy (P x)
```

**theorem** `ChatgptAudit.AffineObstruction.probability_entropy_smooth` (proof elided · prova elidida)

```lean
theorem probability_entropy_smooth (U : Set Coordinate4)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (hp : ∀ x ∈ U, ∀ i, 0 < P x i) :
    ContDiffOn ℝ ∞ (probabilityEntropyField P) U := …
```

**theorem** `ChatgptAudit.AffineObstruction.affine_area_matching_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem affine_area_matching_entropy_quadratic_limit
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1)
    (x v : Coordinate4) (hx : x ∈ U) (screen : EquilibriumScreenData U g Gamma x v)
    (ht : ∀ i j a, Gamma x i a j = Gamma x j a i) (eta : ℝ)
    (harea : Tendsto (fun t => microscopicAreaError
      (probabilityFieldCurve U hU P hP htrace x v hx) eta
      (inducedArea g screen.curve screen.screen.vectors) t / t^2)
      (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => (probabilityEntropyField P (x + t • v) -
      probabilityEntropyField P x)/t^2) (𝓝[<] 0)
      (𝓝 (eta * (-tensorQuad (coordinateRicci Gamma x) v / 2))) := …
```

**theorem** `ChatgptAudit.AffineObstruction.affine_area_matching_entropy_derivative_zero` (proof elided · prova elidida)

```lean
theorem affine_area_matching_entropy_derivative_zero
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1) (hp : ∀ x ∈ U, ∀ i, 0 < P x i)
    (x v : Coordinate4) (hx : x ∈ U) (screen : EquilibriumScreenData U g Gamma x v)
    (ht : ∀ i j a, Gamma x i a j = Gamma x j a i) (eta : ℝ)
    (harea : Tendsto (fun t => microscopicAreaError
      (probabilityFieldCurve U hU P hP htrace x v hx) eta
      (inducedArea g screen.curve screen.screen.vectors) t / t^2)
      (𝓝[<] 0) (𝓝 0)) :
    fderiv ℝ (probabilityEntropyField P) x v = 0 := …
```

**def** `ChatgptAudit.AffineObstruction.UniversalAffineAreaMatching`

> Matching of the same affine probability sampling on every null pencil.

```lean
def UniversalAffineAreaMatching
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (Gamma : ConnectionField4)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1) (eta : ℝ) : Prop :=
  ∀ x (hx : x ∈ U) v, v ≠ 0 → tensorQuad (g x) v = 0 →
    ∃ screen : EquilibriumScreenData U g Gamma x v,
      Tendsto (fun t => microscopicAreaError
        (probabilityFieldCurve U hU P hP htrace x v hx) eta
        (inducedArea g screen.curve screen.screen.vectors) t / t^2)
        (𝓝[<] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.AffineObstruction.universal_affine_area_matching_entropy_fderiv_zero` (proof elided · prova elidida)

```lean
theorem universal_affine_area_matching_entropy_fderiv_zero
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (Gamma : ConnectionField4)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ x ∈ U, ∀ i j a, Gamma x i a j = Gamma x j a i)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1) (hp : ∀ x ∈ U, ∀ i, 0 < P x i)
    (eta : ℝ) (hmatch : UniversalAffineAreaMatching U hU g Gamma P hP htrace eta) :
    ∀ x ∈ U, fderiv ℝ (probabilityEntropyField P) x = 0 := …
```

**theorem** `ChatgptAudit.AffineObstruction.universal_affine_area_matching_entropy_constant` (proof elided · prova elidida)

```lean
theorem universal_affine_area_matching_entropy_constant
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ x ∈ U, ∀ i j a, Gamma x i a j = Gamma x j a i)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1) (hp : ∀ x ∈ U, ∀ i, 0 < P x i)
    (eta : ℝ) (hmatch : UniversalAffineAreaMatching U hU g Gamma P hP htrace eta) :
    ∃ entropy : ℝ, ∀ x ∈ U, probabilityEntropyField P x = entropy := …
```

**theorem** `ChatgptAudit.AffineObstruction.constant_entropy_affine_area_matching_ricci_null_zero` (proof elided · prova elidida)

```lean
theorem constant_entropy_affine_area_matching_ricci_null_zero
    (U : Set Coordinate4) (hU : IsOpen U) (g : TensorField4) (Gamma : ConnectionField4)
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1)
    (hconst : ∃ entropy : ℝ, ∀ y ∈ U, probabilityEntropyField P y = entropy)
    (x v : Coordinate4) (hx : x ∈ U) (screen : EquilibriumScreenData U g Gamma x v)
    (ht : ∀ i j a, Gamma x i a j = Gamma x j a i) (eta : ℝ) (heta : eta ≠ 0)
    (harea : Tendsto (fun t => microscopicAreaError
      (probabilityFieldCurve U hU P hP htrace x v hx) eta
      (inducedArea g screen.curve screen.screen.vectors) t / t^2)
      (𝓝[<] 0) (𝓝 0)) :
    tensorQuad (coordinateRicci Gamma x) v = 0 := …
```

**theorem** `ChatgptAudit.AffineObstruction.universal_affine_area_matching_ricci_null_zero` (proof elided · prova elidida)

```lean
theorem universal_affine_area_matching_ricci_null_zero
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g : TensorField4) (Gamma : ConnectionField4)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ x ∈ U, ∀ i j a, Gamma x i a j = Gamma x j a i)
    (P : Coordinate4 → ι → ℝ) (hP : ∀ i, ContDiffOn ℝ ∞ (fun x => P x i) U)
    (htrace : ∀ y, ∑ i, P y i = 1) (hp : ∀ x ∈ U, ∀ i, 0 < P x i)
    (eta : ℝ) (heta : eta ≠ 0)
    (hmatch : UniversalAffineAreaMatching U hU g Gamma P hP htrace eta) :
    ∀ x ∈ U, ∀ v, tensorQuad (g x) v = 0 →
      tensorQuad (coordinateRicci Gamma x) v = 0 := …
```

**theorem** `ChatgptAudit.AffineObstruction.zero_ricci_nonnegative_matter_forces_zero_variation` (proof elided · prova elidida)

> At zero Ricci contraction, nonnegative matter cannot compensate positive Fisher.

```lean
theorem zero_ricci_nonnegative_matter_forces_zero_variation
    (p : ι → ℝ) (dp : ι → Coordinate4) (hp : ∀ i, 0 < p i)
    (v : Coordinate4) (eta ricci matter : ℝ)
    (hr : ricci = 0) (hm : 0 ≤ matter)
    (hbalance : eta * ricci =
      2*Real.pi*matter + tensorQuad (fisherTensorAt p dp) v) :
    matter = 0 ∧ (fun i => covectorRead (dp i) v) = 0 := …
```

