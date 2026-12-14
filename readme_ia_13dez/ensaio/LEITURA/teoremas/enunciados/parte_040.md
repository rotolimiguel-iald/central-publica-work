<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 40 of 138 · parte 40 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_039.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_041.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.OpticalRiccatiInvariant` · v331 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalRiccatiInvariant.lean)

**def** `ChatgptAudit.Optical051.opticalScreenMatrix`

> A symmetric optical endomorphism in an orthonormal two-dimensional screen.

```lean
def opticalScreenMatrix (x z y : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![x, z; z, y]
```

**def** `ChatgptAudit.Optical051.opticalScreenNormSq`

```lean
def opticalScreenNormSq (x z y : ℝ) : ℝ := x ^ 2 + 2 * z ^ 2 + y ^ 2
```

**def** `ChatgptAudit.Optical051.opticalShearNormSq`

> Half the squared norm of the trace-free part, in the convention used here.

```lean
def opticalShearNormSq (x z y : ℝ) : ℝ := ((x - y) / 2) ^ 2 + z ^ 2
```

**def** `ChatgptAudit.Optical051.opticalRiccatiSystem`

> All three independent components of the symmetric matrix Riccati equation.

```lean
def opticalRiccatiSystem (x z y rxx rxy ryy : ℝ → ℝ) (t : ℝ) : Prop :=
  HasDerivAt x (-(x t ^ 2 + z t ^ 2) - rxx t) t ∧
  HasDerivAt z (-(x t * z t + z t * y t) - rxy t) t ∧
  HasDerivAt y (-(z t ^ 2 + y t ^ 2) - ryy t) t
```

**theorem** `ChatgptAudit.Optical051.optical_screen_matrix_symmetric` (proof elided · prova elidida)

```lean
theorem optical_screen_matrix_symmetric (x z y : ℝ) :
    (opticalScreenMatrix x z y).transpose = opticalScreenMatrix x z y := …
```

**theorem** `ChatgptAudit.Optical051.optical_screen_matrix_trace` (proof elided · prova elidida)

```lean
theorem optical_screen_matrix_trace (x z y : ℝ) :
    Matrix.trace (opticalScreenMatrix x z y) = x + y := …
```

**theorem** `ChatgptAudit.Optical051.optical_screen_matrix_square_trace` (proof elided · prova elidida)

```lean
theorem optical_screen_matrix_square_trace (x z y : ℝ) :
    Matrix.trace (opticalScreenMatrix x z y * opticalScreenMatrix x z y) =
      opticalScreenNormSq x z y := …
```

**theorem** `ChatgptAudit.Optical051.optical_screen_raychaudhuri_decomposition` (proof elided · prova elidida)

```lean
theorem optical_screen_raychaudhuri_decomposition (x z y : ℝ) :
    opticalScreenNormSq x z y = (x + y) ^ 2 / 2 + 2 * opticalShearNormSq x z y := …
```

**theorem** `ChatgptAudit.Optical051.optical_screen_norm_nonneg` (proof elided · prova elidida)

```lean
theorem optical_screen_norm_nonneg (x z y : ℝ) : 0 ≤ opticalScreenNormSq x z y := …
```

**theorem** `ChatgptAudit.Optical051.optical_screen_shear_nonneg` (proof elided · prova elidida)

```lean
theorem optical_screen_shear_nonneg (x z y : ℝ) : 0 ≤ opticalShearNormSq x z y := …
```

**theorem** `ChatgptAudit.Optical051.optical_screen_norm_eq_zero` (proof elided · prova elidida)

```lean
theorem optical_screen_norm_eq_zero (x z y : ℝ) :
    opticalScreenNormSq x z y = 0 ↔ x = 0 ∧ z = 0 ∧ y = 0 := …
```

**theorem** `ChatgptAudit.Optical051.optical_rotated_trace` (proof elided · prova elidida)

> Trace is unchanged by an orthonormal rotation of screen coordinates.

```lean
theorem optical_rotated_trace (x z y c s : ℝ) (hcs : c ^ 2 + s ^ 2 = 1) :
    (c ^ 2 * x + 2 * c * s * z + s ^ 2 * y) +
      (s ^ 2 * x - 2 * c * s * z + c ^ 2 * y) = x + y := …
```

**theorem** `ChatgptAudit.Optical051.optical_rotated_norm` (proof elided · prova elidida)

```lean
theorem optical_rotated_norm (x z y c s : ℝ) (hcs : c ^ 2 + s ^ 2 = 1) :
    opticalScreenNormSq
      (c ^ 2 * x + 2 * c * s * z + s ^ 2 * y)
      (c * s * (y - x) + (c ^ 2 - s ^ 2) * z)
      (s ^ 2 * x - 2 * c * s * z + c ^ 2 * y) =
      opticalScreenNormSq x z y := …
```

**theorem** `ChatgptAudit.Optical051.optical_rotated_shear` (proof elided · prova elidida)

```lean
theorem optical_rotated_shear (x z y c s : ℝ) (hcs : c ^ 2 + s ^ 2 = 1) :
    opticalShearNormSq
      (c ^ 2 * x + 2 * c * s * z + s ^ 2 * y)
      (c * s * (y - x) + (c ^ 2 - s ^ 2) * z)
      (s ^ 2 * x - 2 * c * s * z + c ^ 2 * y) =
      opticalShearNormSq x z y := …
```

**theorem** `ChatgptAudit.Optical051.optical_riccati_trace` (proof elided · prova elidida)

> Taking the trace of the optical Riccati system yields Raychaudhuri's ODE.

```lean
theorem optical_riccati_trace (x z y rxx rxy ryy : ℝ → ℝ) (t : ℝ)
    (h : opticalRiccatiSystem x z y rxx rxy ryy t) :
    HasDerivAt (fun u => x u + y u)
      (-(rxx t + ryy t) - opticalScreenNormSq (x t) (z t) (y t)) t := …
```

**theorem** `ChatgptAudit.Optical051.optical_riccati_raychaudhuri` (proof elided · prova elidida)

```lean
theorem optical_riccati_raychaudhuri (x z y rxx rxy ryy : ℝ → ℝ) (t : ℝ)
    (h : opticalRiccatiSystem x z y rxx rxy ryy t) :
    HasDerivAt (fun u => x u + y u)
      (-(rxx t + ryy t) - (x t + y t) ^ 2 / 2 -
        2 * opticalShearNormSq (x t) (z t) (y t)) t := …
```

**theorem** `ChatgptAudit.Optical051.optical_diagonal_distortion` (proof elided · prova elidida)

```lean
theorem optical_diagonal_distortion (x y : ℝ) :
    opticalScreenNormSq x 0 y = x ^ 2 + y ^ 2 := …
```

### `TGLExt.OpticalVolterraBalance` · v331 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalVolterraBalance.lean)

**def** `ChatgptAudit.Optical051.opticalPrimitive`

> The oriented primitive with base point zero.

```lean
def opticalPrimitive (f : ℝ → ℝ) (t : ℝ) : ℝ :=
  ∫ s in 0..t, f s
```

**def** `ChatgptAudit.Optical051.opticalVolterraCorrection`

> The optical correction, defined independently of heat and entropy.

```lean
def opticalVolterraCorrection (A F : ℝ → ℝ) (t : ℝ) : ℝ :=
  ∫ s in 0..t, A s * opticalPrimitive F s
```

**def** `ChatgptAudit.Optical051.opticalCurvatureDrift`

> Ricci variation remaining even when matter agrees pointwise with Ricci.

```lean
def opticalCurvatureDrift (R : ℝ → ℝ) (t : ℝ) : ℝ :=
  opticalPrimitive R t - t * R t
```

**theorem** `ChatgptAudit.Optical051.optical_primitive_zero` (proof elided · prova elidida)

```lean
theorem optical_primitive_zero (f : ℝ → ℝ) : opticalPrimitive f 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical051.optical_primitive_const` (proof elided · prova elidida)

```lean
theorem optical_primitive_const (r t : ℝ) :
    opticalPrimitive (fun _ => r) t = t * r := …
```

**theorem** `ChatgptAudit.Optical051.optical_primitive_intervalIntegrable` (proof elided · prova elidida)

```lean
theorem optical_primitive_intervalIntegrable (I : Set ℝ) (hI : Convex ℝ I)
    (h0 : 0 ∈ I) (f : ℝ → ℝ) (hf : ContinuousOn f I) (t : ℝ) (ht : t ∈ I) :
    IntervalIntegrable f volume 0 t := …
```

**theorem** `ChatgptAudit.Optical051.optical_primitive_hasDerivAt` (proof elided · prova elidida)

```lean
theorem optical_primitive_hasDerivAt (I : Set ℝ) (ho : IsOpen I) (hI : Convex ℝ I)
    (h0 : 0 ∈ I) (f : ℝ → ℝ) (hf : ContinuousOn f I) (t : ℝ) (ht : t ∈ I) :
    HasDerivAt (opticalPrimitive f) (f t) t := …
```

**theorem** `ChatgptAudit.Optical051.optical_primitive_continuousOn` (proof elided · prova elidida)

```lean
theorem optical_primitive_continuousOn (I : Set ℝ) (ho : IsOpen I) (hI : Convex ℝ I)
    (h0 : 0 ∈ I) (f : ℝ → ℝ) (hf : ContinuousOn f I) :
    ContinuousOn (opticalPrimitive f) I := …
```

**theorem** `ChatgptAudit.Optical051.optical_expansion_integral` (proof elided · prova elidida)

> Integrating Raychaudhuri with zero initial expansion, in either time direction.

```lean
theorem optical_expansion_integral (I : Set ℝ) (hI : Convex ℝ I) (h0 : 0 ∈ I)
    (theta R F : ℝ → ℝ) (hR : ContinuousOn R I) (hF : ContinuousOn F I)
    (htheta : ∀ s ∈ I, HasDerivAt theta (-R s - F s) s)
    (htheta0 : theta 0 = 0) (t : ℝ) (ht : t ∈ I) :
    theta t = -opticalPrimitive R t - opticalPrimitive F t := …
```

**theorem** `ChatgptAudit.Optical051.optical_volterra_balance` (proof elided · prova elidida)

> The exact finite balance, including variable Ricci and matter data.

```lean
theorem optical_volterra_balance (I : Set ℝ) (ho : IsOpen I) (hI : Convex ℝ I)
    (h0 : 0 ∈ I) (A theta R F M Q : ℝ → ℝ) (K : ℝ)
    (hR : ContinuousOn R I) (hF : ContinuousOn F I) (hM : ContinuousOn M I)
    (hA : ∀ s ∈ I, HasDerivAt A (A s * theta s) s)
    (htheta : ∀ s ∈ I, HasDerivAt theta (-R s - F s) s)
    (htheta0 : theta 0 = 0)
    (hQ : ∀ s ∈ I, HasDerivAt Q (-K * s * M s * A s) s)
    (hQ0 : Q 0 = 0) (t : ℝ) (ht : t ∈ I) :
    Q t - K * (A t - A 0) =
      K * ∫ s in 0..t, A s *
        (opticalPrimitive F s + opticalPrimitive R s - s * M s) := …
```

**theorem** `ChatgptAudit.Optical051.optical_volterra_balance_matched` (proof elided · prova elidida)

> Pointwise Ricci--matter matching retains a curvature variation term.

```lean
theorem optical_volterra_balance_matched (I : Set ℝ) (ho : IsOpen I) (hI : Convex ℝ I)
    (h0 : 0 ∈ I) (A theta R F Q : ℝ → ℝ) (K : ℝ)
    (hR : ContinuousOn R I) (hF : ContinuousOn F I)
    (hA : ∀ s ∈ I, HasDerivAt A (A s * theta s) s)
    (htheta : ∀ s ∈ I, HasDerivAt theta (-R s - F s) s)
    (htheta0 : theta 0 = 0)
    (hQ : ∀ s ∈ I, HasDerivAt Q (-K * s * R s * A s) s)
    (hQ0 : Q 0 = 0) (t : ℝ) (ht : t ∈ I) :
    Q t - K * (A t - A 0) =
      K * ∫ s in 0..t, A s * (opticalPrimitive F s + opticalCurvatureDrift R s) := …
```

**theorem** `ChatgptAudit.Optical051.optical_volterra_balance_constant` (proof elided · prova elidida)

> Constant Ricci matching removes the drift, leaving the independently defined correction.

```lean
theorem optical_volterra_balance_constant (I : Set ℝ) (ho : IsOpen I) (hI : Convex ℝ I)
    (h0 : 0 ∈ I) (A theta F Q : ℝ → ℝ) (K r : ℝ)
    (hF : ContinuousOn F I)
    (hA : ∀ s ∈ I, HasDerivAt A (A s * theta s) s)
    (htheta : ∀ s ∈ I, HasDerivAt theta (-r - F s) s)
    (htheta0 : theta 0 = 0)
    (hQ : ∀ s ∈ I, HasDerivAt Q (-K * s * r * A s) s)
    (hQ0 : Q 0 = 0) (t : ℝ) (ht : t ∈ I) :
    Q t - K * (A t - A 0) = K * opticalVolterraCorrection A F t := …
```

**theorem** `ChatgptAudit.Optical051.optical_volterra_correction_zero` (proof elided · prova elidida)

```lean
theorem optical_volterra_correction_zero (A F : ℝ → ℝ) :
    opticalVolterraCorrection A F 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical051.optical_volterra_correction_nonneg` (proof elided · prova elidida)

> The double orientation makes the correction nonnegative on both sides of zero.

```lean
theorem optical_volterra_correction_nonneg (I : Set ℝ) (hI : Convex ℝ I)
    (h0 : 0 ∈ I) (A F : ℝ → ℝ)
    (hA : ∀ s ∈ I, 0 ≤ A s) (hF : ∀ s ∈ I, 0 ≤ F s)
    (t : ℝ) (ht : t ∈ I) : 0 ≤ opticalVolterraCorrection A F t := …
```

**theorem** `ChatgptAudit.Optical051.optical_scaled_correction_nonneg` (proof elided · prova elidida)

```lean
theorem optical_scaled_correction_nonneg (I : Set ℝ) (hI : Convex ℝ I)
    (h0 : 0 ∈ I) (A F : ℝ → ℝ)
    (hA : ∀ s ∈ I, 0 ≤ A s) (hF : ∀ s ∈ I, 0 ≤ F s)
    (K : ℝ) (hK : 0 ≤ K) (t : ℝ) (ht : t ∈ I) :
    0 ≤ K * opticalVolterraCorrection A F t := …
```

### `TGLExt.PolarizerCostSeries` · v331 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PolarizerCostSeries.lean)

**theorem** `ChatgptAudit.Cost054.polarizer_cost_series_term_nonneg` (proof elided · prova elidida)

> Every term is nonnegative, including for a negative transition ratio.

```lean
theorem polarizer_cost_series_term_nonneg (d : ℝ) (n : ℕ) :
    0 ≤ (2 : ℝ) / (2 * (n : ℝ) + 1) * d ^ (2 * (n + 1)) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_hasSum` (proof elided · prova elidida)

> The scalar series gives the quadratic coefficient, not the second derivative.

```lean
theorem polarizer_cost_hasSum (d : ℝ) (hd : |d| < 1) :
    HasSum (fun n : ℕ =>
      (2 : ℝ) / (2 * (n : ℝ) + 1) * d ^ (2 * (n + 1)))
      (d * (Real.log (1 + d) - Real.log (1 - d))) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_log_ratio_hasSum` (proof elided · prova elidida)

```lean
theorem polarizer_cost_log_ratio_hasSum (d : ℝ) (hd : |d| < 1) :
    HasSum (fun n : ℕ =>
      (2 : ℝ) / (2 * (n : ℝ) + 1) * d ^ (2 * (n + 1)))
      (d * Real.log ((1 + d) / (1 - d))) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_weight_ratio_abs_lt_one` (proof elided · prova elidida)

```lean
theorem polarizer_weight_ratio_abs_lt_one (wi wj : ℝ)
    (hi : 0 < wi) (hj : 0 < wj) :
    |(wi - wj) / (wi + wj)| < 1 := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_weight_ratio_identity` (proof elided · prova elidida)

> This identity does not divide by the signed ratio, so equal weights are included.

```lean
theorem polarizer_weight_ratio_identity (wi wj : ℝ)
    (hi : 0 < wi) (hj : 0 < wj) :
    (1 + (wi - wj) / (wi + wj)) /
      (1 - (wi - wj) / (wi + wj)) = wi / wj := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_weights_hasSum` (proof elided · prova elidida)

```lean
theorem polarizer_cost_weights_hasSum (wi wj : ℝ)
    (hi : 0 < wi) (hj : 0 < wj) :
    HasSum (fun n : ℕ =>
      (2 : ℝ) / (2 * (n : ℝ) + 1) *
        ((wi - wj) / (wi + wj)) ^ (2 * (n + 1)))
      (((wi - wj) / (wi + wj)) * (Real.log wi - Real.log wj)) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_scalar_nonneg` (proof elided · prova elidida)

```lean
theorem polarizer_cost_scalar_nonneg (d : ℝ) (hd : |d| < 1) :
    0 ≤ d * (Real.log (1 + d) - Real.log (1 - d)) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_scalar_ennreal` (proof elided · prova elidida)

> The extended sum is identified only after real summability has been proved.

```lean
theorem polarizer_cost_scalar_ennreal (d : ℝ) (hd : |d| < 1) :
    (∑' n : ℕ, ENNReal.ofReal
      ((2 : ℝ) / (2 * (n : ℝ) + 1) * d ^ (2 * (n + 1)))) =
      ENNReal.ofReal (d * (Real.log (1 + d) - Real.log (1 - d))) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_weights_ennreal` (proof elided · prova elidida)

```lean
theorem polarizer_cost_weights_ennreal (wi wj : ℝ)
    (hi : 0 < wi) (hj : 0 < wj) :
    (∑' n : ℕ, ENNReal.ofReal
      ((2 : ℝ) / (2 * (n : ℝ) + 1) *
        ((wi - wj) / (wi + wj)) ^ (2 * (n + 1)))) =
      ENNReal.ofReal (((wi - wj) / (wi + wj)) *
        (Real.log wi - Real.log wj)) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_of_norm_powers` (proof elided · prova elidida)

> A proved norm law evaluates the existing extended cost; no spectral law is assumed
> for arbitrary vectors.

```lean
theorem polarizer_cost_of_norm_powers (D : H →L[ℝ] H) (x : H)
    (d : ℝ) (hd : |d| < 1)
    (hnorm : ∀ n : ℕ,
      ‖(D ^ (n + 1)) x‖ ^ 2 = d ^ (2 * (n + 1)) * ‖x‖ ^ 2) :
    polarizerModularCost D x =
      ENNReal.ofReal (d * (Real.log (1 + d) - Real.log (1 - d)) * ‖x‖ ^ 2) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_of_weight_norm_powers` (proof elided · prova elidida)

```lean
theorem polarizer_cost_of_weight_norm_powers (D : H →L[ℝ] H) (x : H)
    (wi wj : ℝ) (hi : 0 < wi) (hj : 0 < wj)
    (hnorm : ∀ n : ℕ, ‖(D ^ (n + 1)) x‖ ^ 2 =
      ((wi - wj) / (wi + wj)) ^ (2 * (n + 1)) * ‖x‖ ^ 2) :
    polarizerModularCost D x =
      ENNReal.ofReal (((wi - wj) / (wi + wj)) *
        (Real.log wi - Real.log wj) * ‖x‖ ^ 2) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_norm_powers_lt_top` (proof elided · prova elidida)

```lean
theorem polarizer_cost_norm_powers_lt_top (D : H →L[ℝ] H) (x : H)
    (d : ℝ) (hd : |d| < 1)
    (hnorm : ∀ n : ℕ,
      ‖(D ^ (n + 1)) x‖ ^ 2 = d ^ (2 * (n + 1)) * ‖x‖ ^ 2) :
    polarizerModularCost D x < ⊤ := …
```

### `TGLExt.PolarizerModularCost` · v331 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PolarizerModularCost.lean)

**def** `ChatgptAudit.Cost054.polarizerCostWeight`

> The positive coefficients of the modular-cost series.

```lean
def polarizerCostWeight (n : ℕ) : ℝ := 2 / (2 * (n : ℝ) + 1)
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_weight_pos` (proof elided · prova elidida)

```lean
theorem polarizer_cost_weight_pos (n : ℕ) : 0 < polarizerCostWeight n := …
```

**def** `ChatgptAudit.Cost054.polarizerCostTerm`

> Every summand is finite, even when the full cost is infinite.

```lean
def polarizerCostTerm (D : H →L[ℝ] H) (x : H) (n : ℕ) : ℝ≥0∞ :=
  ENNReal.ofReal (polarizerCostWeight n * ‖(D ^ (n + 1)) x‖ ^ 2)
```

**def** `ChatgptAudit.Cost054.polarizerModularCost`

> An extended cost: divergence is retained as infinity.

```lean
def polarizerModularCost (D : H →L[ℝ] H) (x : H) : ℝ≥0∞ :=
  ∑' n : ℕ, polarizerCostTerm D x n
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_eq_tsum` (proof elided · prova elidida)

```lean
theorem polarizer_modular_cost_eq_tsum (D : H →L[ℝ] H) (x : H) :
    polarizerModularCost D x =
      ∑' n : ℕ, ENNReal.ofReal ((2 : ℝ) / (2 * (n : ℝ) + 1) *
        ‖(D ^ (n + 1)) x‖ ^ 2) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_term_zero` (proof elided · prova elidida)

```lean
theorem polarizer_cost_term_zero (D : H →L[ℝ] H) (n : ℕ) :
    polarizerCostTerm D 0 n = 0 := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_zero` (proof elided · prova elidida)

```lean
theorem polarizer_modular_cost_zero (D : H →L[ℝ] H) :
    polarizerModularCost D 0 = 0 := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_term_smul` (proof elided · prova elidida)

```lean
theorem polarizer_cost_term_smul (D : H →L[ℝ] H) (a : ℝ) (x : H) (n : ℕ) :
    polarizerCostTerm D (a • x) n =
      ENNReal.ofReal (a ^ 2) * polarizerCostTerm D x n := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_smul` (proof elided · prova elidida)

```lean
theorem polarizer_modular_cost_smul (D : H →L[ℝ] H) (a : ℝ) (x : H) :
    polarizerModularCost D (a • x) =
      ENNReal.ofReal (a ^ 2) * polarizerModularCost D x := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_term_add_le` (proof elided · prova elidida)

```lean
theorem polarizer_cost_term_add_le (D : H →L[ℝ] H) (x y : H) (n : ℕ) :
    polarizerCostTerm D (x + y) n ≤
      2 * polarizerCostTerm D x n + 2 * polarizerCostTerm D y n := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_add_le` (proof elided · prova elidida)

```lean
theorem polarizer_modular_cost_add_le (D : H →L[ℝ] H) (x y : H) :
    polarizerModularCost D (x + y) ≤
      2 * polarizerModularCost D x + 2 * polarizerModularCost D y := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_first_le` (proof elided · prova elidida)

> The first positive summand detects the entire radical.

```lean
theorem polarizer_modular_cost_first_le (D : H →L[ℝ] H) (x : H) :
    ENNReal.ofReal (2 * ‖D x‖ ^ 2) ≤ polarizerModularCost D x := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_zero_iff` (proof elided · prova elidida)

```lean
theorem polarizer_modular_cost_zero_iff (D : H →L[ℝ] H) (x : H) :
    polarizerModularCost D x = 0 ↔ D x = 0 := …
```

**def** `ChatgptAudit.Cost054.polarizerCostDomain`

> The domain consists exactly of vectors with finite extended cost.

```lean
def polarizerCostDomain (D : H →L[ℝ] H) : Submodule ℝ H where
  carrier := {x | polarizerModularCost D x < ∞}
  zero_mem' := by
    change polarizerModularCost D 0 < ∞
    rw [polarizer_modular_cost_zero]
    exact bot_lt_top
  add_mem' := by
    intro x y hx hy
    exact lt_of_le_of_lt (polarizer_modular_cost_add_le D x y)
      (ENNReal.add_lt_top.mpr
        ⟨ENNReal.mul_lt_top (by norm_num) hx, ENNReal.mul_lt_top (by norm_num) hy⟩)
  smul_mem' := by
    intro a x hx
    change polarizerModularCost D (a • x) < ∞
    rw [polarizer_modular_cost_smul]
    exact ENNReal.mul_lt_top ENNReal.ofReal_lt_top hx
```

**theorem** `ChatgptAudit.Cost054.mem_polarizerCostDomain` (proof elided · prova elidida)

```lean
theorem mem_polarizerCostDomain (D : H →L[ℝ] H) (x : H) :
    x ∈ polarizerCostDomain D ↔ polarizerModularCost D x < ∞ := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_kernel_mem_domain` (proof elided · prova elidida)

```lean
theorem polarizer_cost_kernel_mem_domain (D : H →L[ℝ] H) (x : H) (hx : D x = 0) :
    x ∈ polarizerCostDomain D := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_power_covariant` (proof elided · prova elidida)

```lean
theorem polarizer_power_covariant (D : H →L[ℝ] H) (W : H ≃ₗᵢ[ℝ] H)
    (hW : ∀ x : H, D (W x) = W (D x)) (n : ℕ) (x : H) :
    (D ^ n) (W x) = W ((D ^ n) x) := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_term_covariant` (proof elided · prova elidida)

```lean
theorem polarizer_cost_term_covariant (D : H →L[ℝ] H) (W : H ≃ₗᵢ[ℝ] H)
    (hW : ∀ x : H, D (W x) = W (D x)) (x : H) (n : ℕ) :
    polarizerCostTerm D (W x) n = polarizerCostTerm D x n := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_covariant` (proof elided · prova elidida)

```lean
theorem polarizer_modular_cost_covariant (D : H →L[ℝ] H) (W : H ≃ₗᵢ[ℝ] H)
    (hW : ∀ x : H, D (W x) = W (D x)) (x : H) :
    polarizerModularCost D (W x) = polarizerModularCost D x := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_domain_covariant` (proof elided · prova elidida)

```lean
theorem polarizer_cost_domain_covariant (D : H →L[ℝ] H) (W : H ≃ₗᵢ[ℝ] H)
    (hW : ∀ x : H, D (W x) = W (D x)) (x : H) :
    W x ∈ polarizerCostDomain D ↔ x ∈ polarizerCostDomain D := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_eq_of_hasSum` (proof elided · prova elidida)

> A convergent real series can be transferred to the extended cost without losing divergence.

```lean
theorem polarizer_modular_cost_eq_of_hasSum (D : H →L[ℝ] H) (x : H) (c : ℝ)
    (hs : HasSum (fun n : ℕ =>
      (2 : ℝ) / (2 * (n : ℝ) + 1) * ‖(D ^ (n + 1)) x‖ ^ 2) c) :
    polarizerModularCost D x = ENNReal.ofReal c := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_cost_mem_domain_of_hasSum` (proof elided · prova elidida)

```lean
theorem polarizer_cost_mem_domain_of_hasSum (D : H →L[ℝ] H) (x : H) (c : ℝ)
    (hs : HasSum (fun n : ℕ =>
      (2 : ℝ) / (2 * (n : ℝ) + 1) * ‖(D ^ (n + 1)) x‖ ^ 2) c) :
    x ∈ polarizerCostDomain D := …
```

**theorem** `ChatgptAudit.Cost054.polarizer_modular_cost_lowerSemicontinuous` (proof elided · prova elidida)

> The extended cost is lower semicontinuous, including at its infinite values.

```lean
theorem polarizer_modular_cost_lowerSemicontinuous (D : H →L[ℝ] H) :
    LowerSemicontinuous (polarizerModularCost D) := …
```

### `TGLExt.QuantumOrbitArea` · v331 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QuantumOrbitArea.lean)

**theorem** `ChatgptAudit.Orbit052.quantum_horizontal_re_pairing` (proof elided · prova elidida)

```lean
theorem quantum_horizontal_re_pairing (P : SiteProfile) (u v : OrbitPlane) :
    (omegaState P (star (pauliHorizontal P u) * pauliHorizontal P v)).re =
      orbitDotForm u v := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_horizontal_im_pairing` (proof elided · prova elidida)

```lean
theorem quantum_horizontal_im_pairing (P : SiteProfile) (u v : OrbitPlane) :
    (omegaState P (star (pauliHorizontal P u) * pauliHorizontal P v)).im =
      orbitSymplectic (2 * P.w 0 - 1) u v := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_horizontal_quarter_action` (proof elided · prova elidida)

```lean
theorem quantum_horizontal_quarter_action (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (v : OrbitPlane) :
    adT (modularHorizon P (modularQuarterTurnTime P)) (pauliHorizontal P v) =
      pauliHorizontal P (orbitQuarterTurn v) := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_horizontal_oriented_action` (proof elided · prova elidida)

```lean
theorem quantum_horizontal_oriented_action (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (v : OrbitPlane) :
    adT (modularHorizon P (modularOrientedQuarterTime P)) (pauliHorizontal P v) =
      pauliHorizontal P (orbitOrientedTurn (2 * P.w 0 - 1) v) := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_horizontal_tracial_action` (proof elided · prova elidida)

```lean
theorem quantum_horizontal_tracial_action (P : SiteProfile) (hp : P.w 0 = 1 / 2)
    (t : ℝ) (v : OrbitPlane) :
    adT (modularHorizon P t) (pauliHorizontal P v) = pauliHorizontal P v := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_asymmetry_ne_zero` (proof elided · prova elidida)

```lean
theorem quantum_orbit_asymmetry_ne_zero (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    2 * P.w 0 - 1 ≠ 0 := …
```

**def** `ChatgptAudit.Orbit052.quantumOrbitPairing`

> The calibration is evaluated on the actual horizon and actual state of the tower.

```lean
def quantumOrbitPairing (P : SiteProfile) (u v : OrbitPlane) : ℝ :=
  (omegaState P (star (pauliHorizontal P u) *
    adT (modularHorizon P (modularOrientedQuarterTime P)) (pauliHorizontal P v))).im
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_pairing_eq` (proof elided · prova elidida)

```lean
theorem quantum_orbit_pairing_eq (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (u v : OrbitPlane) :
    quantumOrbitPairing P u v = orbitCalibratedForm (2 * P.w 0 - 1) u v := …
```

**def** `ChatgptAudit.Orbit052.quantumOrbitForm`

> Bilinearity is proved for the state-and-horizon expression, not postulated.

```lean
def quantumOrbitForm (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ where
  toFun u :=
    { toFun := quantumOrbitPairing P u
      map_add' := by
        intro v w
        simp only [quantum_orbit_pairing_eq P hp, map_add]
      map_smul' := by
        intro a v
        simp only [quantum_orbit_pairing_eq P hp, map_smul, RingHom.id_apply] }
  map_add' := by
    intro u v
    apply LinearMap.ext
    intro w
    change quantumOrbitPairing P (u + v) w =
      quantumOrbitPairing P u w + quantumOrbitPairing P v w
    simp only [quantum_orbit_pairing_eq P hp, map_add, LinearMap.add_apply]
  map_smul' := by
    intro a u
    apply LinearMap.ext
    intro v
    change quantumOrbitPairing P (a • u) v = a • quantumOrbitPairing P u v
    simp only [quantum_orbit_pairing_eq P hp, map_smul, LinearMap.smul_apply]
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_form_apply` (proof elided · prova elidida)

```lean
theorem quantum_orbit_form_apply (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (u v : OrbitPlane) :
    quantumOrbitForm P hp u v =
      (omegaState P (star (pauliHorizontal P u) *
        adT (modularHorizon P (modularOrientedQuarterTime P))
          (pauliHorizontal P v))).im := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_form_eq` (proof elided · prova elidida)

```lean
theorem quantum_orbit_form_eq (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    quantumOrbitForm P hp = orbitCalibratedForm (2 * P.w 0 - 1) := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_form_symmetric` (proof elided · prova elidida)

```lean
theorem quantum_orbit_form_symmetric (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    FormSymmetric (quantumOrbitForm P hp) := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_form_positive` (proof elided · prova elidida)

```lean
theorem quantum_orbit_form_positive (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    FormPositive (quantumOrbitForm P hp) := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_form_nondegenerate` (proof elided · prova elidida)

```lean
theorem quantum_orbit_form_nondegenerate (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (u : OrbitPlane) (h : ∀ v, quantumOrbitForm P hp u v = 0) : u = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_form_area` (proof elided · prova elidida)

```lean
theorem quantum_orbit_form_area (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    formArea (quantumOrbitForm P hp) orbitBasisX orbitBasisY = |2 * P.w 0 - 1| := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_form_trace` (proof elided · prova elidida)

```lean
theorem quantum_orbit_form_trace (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    quantumOrbitForm P hp orbitBasisX orbitBasisX +
      quantumOrbitForm P hp orbitBasisY orbitBasisY = 2 * |2 * P.w 0 - 1| := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_pairing_tracial` (proof elided · prova elidida)

> The local modular action is identity here; only its imaginary pairing degenerates.

```lean
theorem quantum_orbit_pairing_tracial (P : SiteProfile) (hp : P.w 0 = 1 / 2)
    (u v : OrbitPlane) : quantumOrbitPairing P u v = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_directions_effective` (proof elided · prova elidida)

```lean
theorem quantum_orbit_directions_effective (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (u : OrbitPlane) (hu : u ≠ 0) :
    horizontalResponse P u ≠ horizontalResponse P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_effective_positive` (proof elided · prova elidida)

> Positive calibrated length is attached to distinguishable derivatives of state readings.

```lean
theorem quantum_orbit_effective_positive (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (u : OrbitPlane) (hu : u ≠ 0) :
    0 < quantumOrbitForm P hp u u ∧
      horizontalResponse P u ≠ horizontalResponse P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_centralizer_imaginary_zero` (proof elided · prova elidida)

```lean
theorem quantum_centralizer_imaginary_zero (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ omegaCentralizer P) (hAsa : IsSelfAdjoint A)
    (hB : B ∈ theFactorObject P) (hBsa : IsSelfAdjoint B) :
    (omegaState P (star A * B)).im = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_orbit_third_reference_area` (proof elided · prova elidida)

> This is the density on the normalized Pauli pair, not the area of another screen.

```lean
theorem quantum_orbit_third_reference_area :
    formArea (quantumOrbitForm ChatgptAudit.Thermal025.thirdThermalReference
      (by norm_num [ChatgptAudit.Thermal025.thirdThermalReference]))
      orbitBasisX orbitBasisY = 1 / 3 := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_candidate_quarter_invariant` (proof elided · prova elidida)

> The invariance hypothesis mentions the actual horizon before passing to coordinates.

```lean
theorem quantum_candidate_quarter_invariant :
    ∀ u v, b (orbitQuarterTurn u) (orbitQuarterTurn v) = b u v := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_candidate_isotropic` (proof elided · prova elidida)

```lean
theorem quantum_candidate_isotropic (hsym : FormSymmetric b) :
    b = b orbitBasisX orbitBasisX • orbitDotForm := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_candidate_gns_restriction` (proof elided · prova elidida)

> Isotropy is relative to the real GNS pairing of the same tower state.

```lean
theorem quantum_candidate_gns_restriction (hsym : FormSymmetric b) (u v : OrbitPlane) :
    F (pauliHorizontal P u) (pauliHorizontal P v) =
      F (sitePauliX P 0) (sitePauliX P 0) *
        (omegaState P (star (pauliHorizontal P u) * pauliHorizontal P v)).re := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_candidate_trace_one` (proof elided · prova elidida)

> Trace is measured on the existing GNS orthonormal Pauli pair.

```lean
theorem quantum_candidate_trace_one (hsym : FormSymmetric b)
    (htrace : F (sitePauliX P 0) (sitePauliX P 0) +
      F (sitePauliY P 0) (sitePauliY P 0) = 1) :
    b = (1 / 2 : ℝ) • orbitDotForm := …
```

**theorem** `ChatgptAudit.Orbit052.quantum_candidate_trace_one_area` (proof elided · prova elidida)

```lean
theorem quantum_candidate_trace_one_area (hsym : FormSymmetric b)
    (htrace : F (sitePauliX P 0) (sitePauliX P 0) +
      F (sitePauliY P 0) (sitePauliY P 0) = 1) :
    formArea b orbitBasisX orbitBasisY = 1 / 2 := …
```

### `TGLExt.SymplecticPolarizer` · v331 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SymplecticPolarizer.lean)

**def** `ChatgptAudit.Covariant053.symplecticPolarizer`

> The ambient real polarizer is the actual compression P_R (-i) P_R.
> It is not a modular conjugation or a modular generator.

```lean
def symplecticPolarizer : H →L[ℝ] H :=
  R.starProjection.comp
    ((((-Complex.I) • ContinuousLinearMap.id ℂ H).restrictScalars ℝ).comp
      R.starProjection)
```

**theorem** `ChatgptAudit.Covariant053.polarizer_apply` (proof elided · prova elidida)

```lean
theorem polarizer_apply (x : H) :
    symplecticPolarizer R x =
      R.starProjection ((-Complex.I) • R.starProjection x) := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_mem` (proof elided · prova elidida)

```lean
theorem polarizer_mem (x : H) : symplecticPolarizer R x ∈ R := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_pairing` (proof elided · prova elidida)

> On the ambient space the imaginary pairing is compressed in both variables.

```lean
theorem polarizer_pairing (x y : H) :
    inner ℝ x (symplecticPolarizer R y) =
      (inner ℂ (R.starProjection x) (R.starProjection y)).im := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_duality` (proof elided · prova elidida)

```lean
theorem polarizer_duality {x y : H} (hx : x ∈ R) (hy : y ∈ R) :
    (inner ℂ x (symplecticPolarizer R y)).re = (inner ℂ x y).im := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_norm_le` (proof elided · prova elidida)

```lean
theorem polarizer_norm_le (x : H) : ‖symplecticPolarizer R x‖ ≤ ‖x‖ := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_opNorm_le` (proof elided · prova elidida)

```lean
theorem polarizer_opNorm_le : ‖symplecticPolarizer R‖ ≤ 1 := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_antisymmetric` (proof elided · prova elidida)

```lean
theorem polarizer_antisymmetric (x y : H) :
    inner ℝ x (symplecticPolarizer R y) =
      -inner ℝ (symplecticPolarizer R x) y := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_eq_of_pairing` (proof elided · prova elidida)

> Riesz uniqueness within the real subspace, with all domains explicit.

```lean
theorem polarizer_eq_of_pairing {y z : H} (hy : y ∈ R) (hz : z ∈ R)
    (hp : ∀ x ∈ R, (inner ℂ x z).re = (inner ℂ x y).im) :
    symplecticPolarizer R y = z := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_kernel_iff` (proof elided · prova elidida)

```lean
theorem polarizer_kernel_iff {y : H} (hy : y ∈ R) :
    symplecticPolarizer R y = 0 ↔
      ∀ x ∈ R, (inner ℂ x y).im = 0 := …
```

**def** `ChatgptAudit.Covariant053.polarizerForm`

> A quadratic family on the real ambient space. It can have a nontrivial radical.

```lean
def polarizerForm (epsilon : ℝ) (x y : H) : ℝ :=
  inner ℝ (symplecticPolarizer R x) (symplecticPolarizer R y) +
    epsilon * inner ℝ (symplecticPolarizer R (symplecticPolarizer R x))
      (symplecticPolarizer R (symplecticPolarizer R y))
```

**theorem** `ChatgptAudit.Covariant053.polarizer_form_re` (proof elided · prova elidida)

```lean
theorem polarizer_form_re (epsilon : ℝ) (x y : H) :
    polarizerForm R epsilon x y =
      (inner ℂ (symplecticPolarizer R x) (symplecticPolarizer R y)).re +
        epsilon * (inner ℂ (symplecticPolarizer R (symplecticPolarizer R x))
          (symplecticPolarizer R (symplecticPolarizer R y))).re := …
```

**def** `ChatgptAudit.Covariant053.polarizerFormBilin`

> The bilinear bundle has the literal polarizer family as its evaluation.

```lean
def polarizerFormBilin (epsilon : ℝ) : H →ₗ[ℝ] H →ₗ[ℝ] ℝ where
  toFun x :=
    { toFun := polarizerForm R epsilon x
      map_add' := by
        intro y z
        simp only [polarizerForm, map_add, inner_add_right]
        ring
      map_smul' := by
        intro c y
        change polarizerForm R epsilon x (c • y) = c * polarizerForm R epsilon x y
        simp only [polarizerForm, map_smul, real_inner_smul_right]
        ring }
  map_add' := by
    intro x y
    ext z
    change polarizerForm R epsilon (x+y) z =
      polarizerForm R epsilon x z + polarizerForm R epsilon y z
    simp only [polarizerForm, map_add, inner_add_left]
    ring
  map_smul' := by
    intro c x
    ext y
    change polarizerForm R epsilon (c • x) y = c * polarizerForm R epsilon x y
    simp only [polarizerForm, map_smul, real_inner_smul_left]
    ring
```

**theorem** `ChatgptAudit.Covariant053.polarizer_form_apply` (proof elided · prova elidida)

```lean
theorem polarizer_form_apply (epsilon : ℝ) (x y : H) :
    polarizerFormBilin R epsilon x y = polarizerForm R epsilon x y := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_form_symmetric` (proof elided · prova elidida)

```lean
theorem polarizer_form_symmetric (epsilon : ℝ) (x y : H) :
    polarizerForm R epsilon x y = polarizerForm R epsilon y x := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_form_diagonal` (proof elided · prova elidida)

```lean
theorem polarizer_form_diagonal (epsilon : ℝ) (x : H) :
    polarizerForm R epsilon x x =
      ‖symplecticPolarizer R x‖^2 +
        epsilon * ‖symplecticPolarizer R (symplecticPolarizer R x)‖^2 := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_form_nonneg` (proof elided · prova elidida)

```lean
theorem polarizer_form_nonneg (epsilon : ℝ) (he : 0 ≤ epsilon) (x : H) :
    0 ≤ polarizerForm R epsilon x x := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_form_zero_iff` (proof elided · prova elidida)

```lean
theorem polarizer_form_zero_iff (epsilon : ℝ) (he : 0 ≤ epsilon) (x : H) :
    polarizerForm R epsilon x x = 0 ↔ symplecticPolarizer R x = 0 := …
```

**theorem** `ChatgptAudit.Covariant053.real_projection_covariant` (proof elided · prova elidida)

> An ambient complex isometry preserving R also preserves its real projection.

```lean
theorem real_projection_covariant (W : H ≃ₗᵢ[ℂ] H)
    (hWR : ∀ x : H, x ∈ R ↔ W x ∈ R) (x : H) :
    R.starProjection (W x) = W (R.starProjection x) := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_covariant` (proof elided · prova elidida)

```lean
theorem polarizer_covariant (W : H ≃ₗᵢ[ℂ] H)
    (hWR : ∀ x : H, x ∈ R ↔ W x ∈ R) (x : H) :
    symplecticPolarizer R (W x) = W (symplecticPolarizer R x) := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_square_covariant` (proof elided · prova elidida)

```lean
theorem polarizer_square_covariant (W : H ≃ₗᵢ[ℂ] H)
    (hWR : ∀ x : H, x ∈ R ↔ W x ∈ R) (x : H) :
    symplecticPolarizer R (symplecticPolarizer R (W x)) =
      W (symplecticPolarizer R (symplecticPolarizer R x)) := …
```

**theorem** `ChatgptAudit.Covariant053.polarizer_form_covariant` (proof elided · prova elidida)

> Covariance requires a genuine complex isometry carrying R onto itself.

```lean
theorem polarizer_form_covariant (epsilon : ℝ) (W : H ≃ₗᵢ[ℂ] H)
    (hWR : ∀ x : H, x ∈ R ↔ W x ∈ R) (x y : H) :
    polarizerForm R epsilon (W x) (W y) = polarizerForm R epsilon x y := …
```

### `TGLExt.TheRootOfTheProofTree` · v331 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheRootOfTheProofTree.lean)

> ## A — o grupo dos horizontes da torre

**def** `TGLExt.TowerHorizon.comp`

> [KERNEL] ★ a COMPOSICAO de dois horizontes omega-invariantes e um horizonte:
>     `U = h.U * k.U` e unitario, normaliza o fator (nos dois sentidos) e preserva omega.

```lean
def TowerHorizon.comp (h k : TowerHorizon P) : TowerHorizon P where …
```

**theorem** `TGLExt.adT_comp` (proof elided · prova elidida)

> [KERNEL] `adT` respeita a composicao: `Ad(h ∘ k) = Ad(h) ∘ Ad(k)`.

```lean
theorem adT_comp (h k : TowerHorizon P) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT (h.comp k) A = adT h (adT k A) := …
```

**theorem** `TGLExt.adT_inv_adT` (proof elided · prova elidida)

> [KERNEL] `Ad(h⁻¹) ∘ Ad(h) = id` sobre TODO operador.

```lean
theorem adT_inv_adT (h : TowerHorizon P) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h.inv (adT h A) = A := …
```

**theorem** `TGLExt.adT_adT_inv` (proof elided · prova elidida)

> [KERNEL] `Ad(h) ∘ Ad(h⁻¹) = id` sobre TODO operador.

```lean
theorem adT_adT_inv (h : TowerHorizon P) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h (adT h.inv A) = A := …
```

**theorem** `TGLExt.expectation_covariant_under_horizon_composition` (proof elided · prova elidida)

> [KERNEL] ★★ a esperanca e covariante por TODA composicao de horizontes — o
>     levantamento do Lema 3 (`the_lift_on_the_tower`) vale sobre o GRUPO gerado
>     (fluxo modular, trocas de sitios, permutacoes finitas e suas composicoes).

```lean
theorem expectation_covariant_under_horizon_composition (I : ExpectationInput P)
    (h k : TowerHorizon P) :
    ∀ A ∈ theFactorObject P, adT h (adT k (I.E A)) = I.E (adT h (adT k A)) := …
```

**theorem** `TGLExt.aperiodic_expectation_covariant_under_inverse` (proof elided · prova elidida)

> [KERNEL] ★★ a esperanca APERIODICA (046) e covariante pelo inverso de todo horizonte.

```lean
theorem aperiodic_expectation_covariant_under_inverse (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P,
      adT h.inv ((aperiodicExpectationInput P).E A) =
        (aperiodicExpectationInput P).E (adT h.inv A) := …
```

**theorem** `TGLExt.the_root_of_the_proof_tree` (proof elided · prova elidida)

> [KERNEL] ★★★ **A RAIZ DA ARVORE DA PROVA.** Um termo so, sete conjuntos, cada um
>     ja teorema no kernel; a raiz NAO acrescenta hipotese nem axioma — ela NOMEIA, num
>     unico `print axioms` (Audit.lean), o que esta provado e onde ficam as folhas:
>     (i) H1 ∧ H2 ∧ H3 ⟹ pentada; (ii) o Lema 3 na torre para TODO perfil;
>     (iii) unicidade; (iv) fluxo modular; (v) trocas de sitios; (vi) a parede de H3;
>     (vii) a forma nao fixa o valor. O que a natureza decide nao esta aqui — por
>     construcao, nao por omissao.

```lean
theorem the_root_of_the_proof_tree :
    -- (i) o TEOREMA MESTRE: H1 ∧ H2 ∧ H3 ⟹ pentada
    (∀ {L : Type} [Lattice L] [BoundedOrder L] {T : SubadditiveTraceData L}
        (S : SusyRelativeData L T) (E : Matrix (Fin 4) (Fin 4) ℝ) (_hE : IsUnit E.det)
        (H : HorizonEquilibriumData),
        (0 < T.tau S.ker ∧ T.tau S.ker < ⊤) ∧
          T.tau S.ker / T.tau S.ker = 1 ∧
          (E⁻¹ * E = 1 ∧ LorentzByCongruence (solderMetric4 E⁻¹)) ∧
          H.dQ = H.kappa * H.dA / (8 * Real.pi * H.G)) ∧
    -- (ii) o LEMA 3 NA TORRE: todo perfil, todo horizonte omega-invariante
    (∀ (P : SiteProfile) (h : TowerHorizon P), ∀ A ∈ theFactorObject P,
        adT h ((aperiodicExpectationInput P).E A) =
          (aperiodicExpectationInput P).E (adT h A)) ∧
    -- (iii) a UNICIDADE do habitante do contrato
    (∀ (P : SiteProfile) (I : ExpectationInput P), ∀ A ∈ theFactorObject P,
        I.E A = (aperiodicExpectationInput P).E A) ∧
    -- (iv) o FLUXO MODULAR comuta com a esperanca
    (∀ (P : SiteProfile) (t : ℝ), ∀ A ∈ theFactorObject P,
        modularConjugation P t ((aperiodicExpectationInput P).E A) =
          (aperiodicExpectationInput P).E (modularConjugation P t A)) ∧
    -- (v) as TROCAS DE SITIOS comutam com a esperanca (perfil estacionario)
    (∀ (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n = p) (i j : ℕ), ∀ A ∈ theFactorObject P,
        adT (swapHorizon P p hp i j) ((aperiodicExpectationInput P).E A) =
          (aperiodicExpectationInput P).E (adT (swapHorizon P p hp i j) A)) ∧
    -- (vi) a PAREDE de H3: nenhum relogio do estado fecha as duas telas
    (∀ (b : SummableAmplitude) (eta : ℝ) (clock : StateClock),
        0 < eta → 0 < amplitudeMass b →
        ¬ FourthOrderMatch b eta 0 clock.time ∨
          ¬ FourthOrderMatch b eta (quarticMatchedRicci b eta / 4) clock.time) ∧
    -- (vii) a FORMA NAO FIXA O VALOR: alpha e INPUT do observador
    (∀ {L m c : ℝ}, L ≠ 0 → m ≠ 0 → c ≠ 0 →
        ∀ a : ℝ, a ≠ 0 → ∃ r : ℝ, r ≠ 0 ∧ alphaIdentity L m c r = a) := …
```

**theorem** `TGLExt.the_aperiodic_antecedent_is_now_a_term` (proof elided · prova elidida)

> [KERNEL] ★ a pedra v329 `the_lift_on_the_aperiodic_tower_is_still_conditional` esta
>     SUPERADA AO LADO (nao apagada): o antecedente que ela deixava como hipotese e agora
>     termo — para todo perfil existe habitante do contrato.

```lean
theorem the_aperiodic_antecedent_is_now_a_term (P : SiteProfile) :
    ∃ I : ExpectationInput P, ∀ h : TowerHorizon P, ∀ A ∈ theFactorObject P,
      adT h (I.E A) = I.E (adT h A) := …
```

### `TGLExt.TowerModularCost` · v331 · 29 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerModularCost.lean)

**def** `ChatgptAudit.Cost054.towerModularCost`

> The extended cost of the actual global state polarizer, with no spectral gap assumed.

```lean
def towerModularCost (P : SiteProfile) (x : TowerHilbert P) : ℝ≥0∞ :=
  polarizerModularCost (statePolarizer P) x
```

**def** `ChatgptAudit.Cost054.towerModularCostDomain`

```lean
def towerModularCostDomain (P : SiteProfile) : Submodule ℝ (TowerHilbert P) :=
  polarizerCostDomain (statePolarizer P)
```

**theorem** `ChatgptAudit.Cost054.tower_modular_cost_domain` (proof elided · prova elidida)

```lean
theorem tower_modular_cost_domain (P : SiteProfile) (x : TowerHilbert P) :
    x ∈ towerModularCostDomain P ↔ towerModularCost P x < ⊤ := …
```

**theorem** `ChatgptAudit.Cost054.tower_modular_cost_zero_iff` (proof elided · prova elidida)

```lean
theorem tower_modular_cost_zero_iff (P : SiteProfile) (x : TowerHilbert P) :
    towerModularCost P x = 0 ↔ statePolarizer P x = 0 := …
```

**theorem** `ChatgptAudit.Cost054.tower_modular_cost_centralizer` (proof elided · prova elidida)

```lean
theorem tower_modular_cost_centralizer (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hsa : IsSelfAdjoint A) :
    towerModularCost P (A (hOmega P)) = 0 ↔ A ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Cost054.tower_modular_cost_response_kernel` (proof elided · prova elidida)

```lean
theorem tower_modular_cost_response_kernel (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hsa : IsSelfAdjoint A) :
    towerModularCost P (A (hOmega P)) = 0 ↔
      ∀ B ∈ theFactorObject P, IsSelfAdjoint B → realStateResponse P A B = 0 := …
```

**def** `ChatgptAudit.Cost054.horizonCostIsometry`

> Scalar restriction of the existing GNS implementation, not a new horizon.

```lean
def horizonCostIsometry (P : SiteProfile) (h : TowerHorizon P) :
    TowerHilbert P ≃ₗᵢ[ℝ] TowerHilbert P :=
  { (horizonGNSUnitary P h).toLinearEquiv.restrictScalars ℝ with
    norm_map' := (horizonGNSUnitary P h).norm_map }
```

**theorem** `ChatgptAudit.Cost054.tower_modular_cost_covariant` (proof elided · prova elidida)

```lean
theorem tower_modular_cost_covariant (P : SiteProfile) (h : TowerHorizon P)
    (x : TowerHilbert P) :
    towerModularCost P (horizonGNSUnitary P h x) = towerModularCost P x := …
```

**theorem** `ChatgptAudit.Cost054.tower_modular_domain_covariant` (proof elided · prova elidida)

```lean
theorem tower_modular_domain_covariant (P : SiteProfile) (h : TowerHorizon P)
    (x : TowerHilbert P) :
    horizonGNSUnitary P h x ∈ towerModularCostDomain P ↔
      x ∈ towerModularCostDomain P := …
```

**theorem** `ChatgptAudit.Cost054.tower_modular_cost_factor_invariant` (proof elided · prova elidida)

```lean
theorem tower_modular_cost_factor_invariant (P : SiteProfile) (h : TowerHorizon P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    towerModularCost P (adT h A (hOmega P)) = towerModularCost P (A (hOmega P)) := …
```

**theorem** `ChatgptAudit.Cost054.tower_modular_cost_lowerSemicontinuous` (proof elided · prova elidida)

```lean
theorem tower_modular_cost_lowerSemicontinuous (P : SiteProfile) :
    LowerSemicontinuous (towerModularCost P) := …
```

**def** `ChatgptAudit.Cost054.localPolarizerIterate`

> Iteration takes place in the same finite matrix algebra and represents powers of global D.

```lean
def localPolarizerIterate (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : ℕ → Matrix (chainIdx N) (chainIdx N) ℂ
  | 0 => a
  | n + 1 => localPolarizerMatrix P N (localPolarizerIterate P N a n)
```

**theorem** `ChatgptAudit.Cost054.local_polarizer_iterate_hermitian` (proof elided · prova elidida)

```lean
theorem local_polarizer_iterate_hermitian (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) (n : ℕ) :
    (localPolarizerIterate P N a n).IsHermitian := …
```

**theorem** `ChatgptAudit.Cost054.local_polarizer_iterate_entry` (proof elided · prova elidida)

```lean
theorem local_polarizer_iterate_entry (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (n : ℕ) (i j : chainIdx N) :
    localPolarizerIterate P N a n i j =
      (Complex.I * (((towerW P N i - towerW P N j) /
        (towerW P N i + towerW P N j) : ℝ) : ℂ)) ^ n * a i j := …
```

**theorem** `ChatgptAudit.Cost054.state_polarizer_local_power` (proof elided · prova elidida)

```lean
theorem state_polarizer_local_power (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) (n : ℕ) :
    (statePolarizer P ^ n) (towerPi P a (hOmega P)) =
      towerPi P (localPolarizerIterate P N a n) (hOmega P) := …
```

**theorem** `ChatgptAudit.Cost054.local_iterate_normSq` (proof elided · prova elidida)

```lean
theorem local_iterate_normSq (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (n : ℕ) (i j : chainIdx N) :
    Complex.normSq (localPolarizerIterate P N a n i j) =
      ((towerW P N i - towerW P N j) / (towerW P N i + towerW P N j)) ^ (2 * n) *
        Complex.normSq (a i j) := …
```

**theorem** `ChatgptAudit.Cost054.state_polarizer_local_power_norm` (proof elided · prova elidida)

```lean
theorem state_polarizer_local_power_norm (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) (n : ℕ) :
    ‖(statePolarizer P ^ n) (towerPi P a (hOmega P))‖ ^ 2 =
      ∑ j, ∑ i, towerW P N j *
        (((towerW P N i - towerW P N j) / (towerW P N i + towerW P N j)) ^ (2 * n) *
          Complex.normSq (a i j)) := …
```

**def** `ChatgptAudit.Cost054.localModularCost`

> A finite column-weighted expression, before symmetrizing the ordered pairs.

```lean
def localModularCost (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : ℝ :=
  ∑ j, ∑ i, towerW P N j *
    (((towerW P N i - towerW P N j) / (towerW P N i + towerW P N j)) *
      (Real.log (towerW P N i) - Real.log (towerW P N j))) * Complex.normSq (a i j)
```

**theorem** `ChatgptAudit.Cost054.tower_local_cost_hasSum` (proof elided · prova elidida)

```lean
theorem tower_local_cost_hasSum (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    HasSum (fun n : ℕ => (2 : ℝ) / (2 * (n : ℝ) + 1) *
      ‖(statePolarizer P ^ (n + 1)) (towerPi P a (hOmega P))‖ ^ 2)
      (localModularCost P N a) := …
```

**theorem** `ChatgptAudit.Cost054.tower_local_cost_formula` (proof elided · prova elidida)

```lean
theorem tower_local_cost_formula (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    towerModularCost P (towerPi P a (hOmega P)) = ENNReal.ofReal (localModularCost P N a) := …
```

**theorem** `ChatgptAudit.Cost054.tower_local_mem_cost_domain` (proof elided · prova elidida)

```lean
theorem tower_local_mem_cost_domain (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    towerPi P a (hOmega P) ∈ towerModularCostDomain P := …
```

**theorem** `ChatgptAudit.Cost054.tower_cost_domain_dense_real` (proof elided · prova elidida)

> Local self-adjoint vectors form a Hilbert-dense subset of the real state sector.
> This does not claim that they are a core for the cost form.

```lean
theorem tower_cost_domain_dense_real (P : SiteProfile) :
    (towerModularCostDomain P ⊓ realStateSubspace P).topologicalClosure =
      realStateSubspace P := …
```

**theorem** `ChatgptAudit.Cost054.local_modular_cost_symmetric` (proof elided · prova elidida)

> The ordered-pair formula has a factor one half. No choice of ordering on chainIdx is used.

```lean
theorem local_modular_cost_symmetric (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    localModularCost P N a = (1 / 2 : ℝ) *
      ∑ i, ∑ j, (towerW P N i - towerW P N j) *
        (Real.log (towerW P N i) - Real.log (towerW P N j)) * Complex.normSq (a i j) := …
```

**theorem** `ChatgptAudit.Cost054.tower_local_cost_symmetric_formula` (proof elided · prova elidida)

```lean
theorem tower_local_cost_symmetric_formula (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    towerModularCost P (towerPi P a (hOmega P)) = ENNReal.ofReal ((1 / 2 : ℝ) *
      ∑ i, ∑ j, (towerW P N i - towerW P N j) *
        (Real.log (towerW P N i) - Real.log (towerW P N j)) * Complex.normSq (a i j)) := …
```

**theorem** `ChatgptAudit.Cost054.rotating_pair_norm_powers` (proof elided · prova elidida)

```lean
theorem rotating_pair_norm_powers (D : H →L[ℝ] H) (x y : H) (k : ℝ)
    (hx : D x = k • y) (hy : D y = (-k) • x) (hn : ‖y‖ ^ 2 = ‖x‖ ^ 2) (n : ℕ) :
    ‖(D ^ n) x‖ ^ 2 = k ^ (2 * n) * ‖x‖ ^ 2 ∧
      ‖(D ^ n) y‖ ^ 2 = k ^ (2 * n) * ‖x‖ ^ 2 := …
```

**theorem** `ChatgptAudit.Cost054.first_pauli_cost_norm_powers` (proof elided · prova elidida)

```lean
theorem first_pauli_cost_norm_powers (n : ℕ) :
    ‖(statePolarizer thirdThermalReference ^ n)
      (sitePauliX thirdThermalReference 0 (hOmega _))‖ ^ 2 = (1 / 3 : ℝ) ^ (2 * n) := …
```

**theorem** `ChatgptAudit.Cost054.double_flip_cost_norm_powers` (proof elided · prova elidida)

```lean
theorem double_flip_cost_norm_powers (n : ℕ) :
    ‖(statePolarizer thirdThermalReference ^ n) (doubleFlipX (hOmega _))‖ ^ 2 =
      (3 / 5 : ℝ) ^ (2 * n) * (5 / 9) := …
```

**theorem** `ChatgptAudit.Cost054.first_pauli_modular_cost` (proof elided · prova elidida)

> The first reference vector is unchanged from the previous construction.

```lean
theorem first_pauli_modular_cost :
    towerModularCost thirdThermalReference (sitePauliX thirdThermalReference 0 (hOmega _)) =
      ENNReal.ofReal (Real.log 2 / 3) := …
```

**theorem** `ChatgptAudit.Cost054.double_flip_modular_cost` (proof elided · prova elidida)

> The second vector is raw: its squared GNS norm is five ninths, not one.

```lean
theorem double_flip_modular_cost :
    towerModularCost thirdThermalReference (doubleFlipX (hOmega _)) =
      ENNReal.ofReal (2 * Real.log 2 / 3) := …
```

### `TGLExt.TowerStatePolarizer` · v331 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerStatePolarizer.lean)

**theorem** `ChatgptAudit.Covariant053.real_state_pairing_ext` (proof elided · prova elidida)

> Real self-adjoint factor vectors separate the real closed state subspace.

```lean
theorem real_state_pairing_ext (P : SiteProfile) (u v : TowerHilbert P)
    (hu : u ∈ realStateSubspace P) (hv : v ∈ realStateSubspace P)
    (h : ∀ B : TowerHilbert P →L[ℂ] TowerHilbert P,
      B ∈ theFactorObject P → IsSelfAdjoint B →
      (inner ℂ (B (hOmega P)) u).re = (inner ℂ (B (hOmega P)) v).re) :
    u = v := …
```

**def** `ChatgptAudit.Covariant053.statePolarizer`

> The tower uses the previously constructed real compression, without a second operator.

```lean
def statePolarizer (P : SiteProfile) : TowerHilbert P →L[ℝ] TowerHilbert P :=
  symplecticPolarizer (realStateSubspace P)
```

**theorem** `ChatgptAudit.Covariant053.state_polarizer_pairing` (proof elided · prova elidida)

```lean
theorem state_polarizer_pairing (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hAsa : IsSelfAdjoint A)
    (hB : B ∈ theFactorObject P) (hBsa : IsSelfAdjoint B) :
    (inner ℂ (A (hOmega P)) (statePolarizer P (B (hOmega P)))).re =
      (omegaState P (star A * B)).im := …
```

**theorem** `ChatgptAudit.Covariant053.tower_polarizer_eq_of_pairing` (proof elided · prova elidida)

```lean
theorem tower_polarizer_eq_of_pairing (P : SiteProfile)
    (A C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hAsa : IsSelfAdjoint A)
    (hC : C ∈ theFactorObject P) (hCsa : IsSelfAdjoint C)
    (h : ∀ B : TowerHilbert P →L[ℂ] TowerHilbert P,
      B ∈ theFactorObject P → IsSelfAdjoint B →
      (omegaState P (star B * C)).re = (omegaState P (star B * A)).im) :
    statePolarizer P (A (hOmega P)) = C (hOmega P) := …
```

**theorem** `ChatgptAudit.Covariant053.state_centralizer_iff_imaginary` (proof elided · prova elidida)

> Testing both self-adjoint parts pays the full complex centralizer condition.

```lean
theorem state_centralizer_iff_imaginary (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hAsa : IsSelfAdjoint A) :
    A ∈ omegaCentralizer P ↔
      ∀ B : TowerHilbert P →L[ℂ] TowerHilbert P,
        B ∈ theFactorObject P → IsSelfAdjoint B → (omegaState P (B*A)).im = 0 := …
```

**theorem** `ChatgptAudit.Covariant053.state_polarizer_zero_iff` (proof elided · prova elidida)

> The exact radical is the centralizer, including its converse.

```lean
theorem state_polarizer_zero_iff (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hAsa : IsSelfAdjoint A) :
    statePolarizer P (A (hOmega P)) = 0 ↔ A ∈ omegaCentralizer P := …
```

**def** `ChatgptAudit.Covariant053.stateVectorReal`

```lean
def stateVectorReal (P : SiteProfile) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) →ₗ[ℝ] TowerHilbert P where
  toFun A := A (hOmega P)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
```

**def** `ChatgptAudit.Covariant053.stateCovariantBilinear`

> A global real bilinear form on bounded generators, prior to taking the radical quotient.

```lean
def stateCovariantBilinear (P : SiteProfile) (epsilon : ℝ) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) →ₗ[ℝ]
      (TowerHilbert P →L[ℂ] TowerHilbert P) →ₗ[ℝ] ℝ where
  toFun A := (polarizerFormBilin (realStateSubspace P) epsilon
    (stateVectorReal P A)).comp (stateVectorReal P)
  map_add' A B := by
    ext C
    exact (polarizerFormBilin (realStateSubspace P) epsilon).map_add
      (stateVectorReal P A) (stateVectorReal P B) |> congrArg (fun L => L (stateVectorReal P C))
  map_smul' c A := by
    ext B
    exact (polarizerFormBilin (realStateSubspace P) epsilon).map_smul c
      (stateVectorReal P A) |> congrArg (fun L => L (stateVectorReal P B))
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_apply` (proof elided · prova elidida)

```lean
theorem state_covariant_apply (P : SiteProfile) (epsilon : ℝ)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    stateCovariantBilinear P epsilon A B =
      (inner ℂ (statePolarizer P (A (hOmega P)))
        (statePolarizer P (B (hOmega P)))).re +
      epsilon * (inner ℂ (statePolarizer P (statePolarizer P (A (hOmega P))))
        (statePolarizer P (statePolarizer P (B (hOmega P))))).re := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_symmetric` (proof elided · prova elidida)

```lean
theorem state_covariant_symmetric (P : SiteProfile) (epsilon : ℝ)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    stateCovariantBilinear P epsilon A B = stateCovariantBilinear P epsilon B A := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_nonneg` (proof elided · prova elidida)

```lean
theorem state_covariant_nonneg (P : SiteProfile) (epsilon : ℝ) (he : 0 ≤ epsilon)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    0 ≤ stateCovariantBilinear P epsilon A A := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_kernel` (proof elided · prova elidida)

```lean
theorem state_covariant_kernel (P : SiteProfile) (epsilon : ℝ) (he : 0 ≤ epsilon)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hAsa : IsSelfAdjoint A) :
    stateCovariantBilinear P epsilon A A = 0 ↔ A ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_positive_iff` (proof elided · prova elidida)

```lean
theorem state_covariant_positive_iff (P : SiteProfile) (epsilon : ℝ) (he : 0 ≤ epsilon)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hAsa : IsSelfAdjoint A) :
    0 < stateCovariantBilinear P epsilon A A ↔ A ∉ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_real_iff` (proof elided · prova elidida)

```lean
theorem horizon_gns_real_iff (P : SiteProfile) (h : TowerHorizon P) (x : TowerHilbert P) :
    x ∈ realStateSubspace P ↔ horizonGNSUnitary P h x ∈ realStateSubspace P := …
```

**theorem** `ChatgptAudit.Covariant053.state_polarizer_covariant` (proof elided · prova elidida)

```lean
theorem state_polarizer_covariant (P : SiteProfile) (h : TowerHorizon P)
    (x : TowerHilbert P) :
    statePolarizer P (horizonGNSUnitary P h x) =
      horizonGNSUnitary P h (statePolarizer P x) := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_factor_invariant` (proof elided · prova elidida)

> Covariance holds for every specified horizon and every bounded factor generator.

```lean
theorem state_covariant_factor_invariant (P : SiteProfile) (epsilon : ℝ) (h : TowerHorizon P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hB : B ∈ theFactorObject P) :
    stateCovariantBilinear P epsilon (adT h A) (adT h B) =
      stateCovariantBilinear P epsilon A B := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_invariant` (proof elided · prova elidida)

```lean
theorem state_covariant_invariant (P : SiteProfile) (epsilon : ℝ) (h : TowerHorizon P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (_hAsa : IsSelfAdjoint A)
    (hB : B ∈ theFactorObject P) (_hBsa : IsSelfAdjoint B) :
    stateCovariantBilinear P epsilon (adT h A) (adT h B) =
      stateCovariantBilinear P epsilon A B := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_add_centralizer` (proof elided · prova elidida)

> Centralizing additions do not change the form; this pays descent in the first slot.

```lean
theorem state_covariant_add_centralizer (P : SiteProfile) (epsilon : ℝ)
    (A B C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hC : C ∈ omegaCentralizer P) (hCsa : IsSelfAdjoint C) :
    stateCovariantBilinear P epsilon (A+C) B = stateCovariantBilinear P epsilon A B := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_add_centralizer_right` (proof elided · prova elidida)

```lean
theorem state_covariant_add_centralizer_right (P : SiteProfile) (epsilon : ℝ)
    (A B C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hC : C ∈ omegaCentralizer P) (hCsa : IsSelfAdjoint C) :
    stateCovariantBilinear P epsilon A (B+C) = stateCovariantBilinear P epsilon A B := …
```

**def** `ChatgptAudit.Covariant053.realStateResponse`

> The response is the actual derivative of real state readings under bounded unitary motion.

```lean
def realStateResponse (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) : ℝ :=
  deriv (fun t : ℝ => (omegaState P (unitaryConjugation P A B t)).re) 0
```

**theorem** `ChatgptAudit.Covariant053.state_reading_real_hasDerivAt` (proof elided · prova elidida)

```lean
theorem state_reading_real_hasDerivAt (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) :
    HasDerivAt (fun t : ℝ => (omegaState P (unitaryConjugation P A B t)).re)
      (-2 * (omegaState P (B * A)).im) 0 := …
```

**theorem** `ChatgptAudit.Covariant053.state_response_formula` (proof elided · prova elidida)

```lean
theorem state_response_formula (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) :
    realStateResponse P A B = -2 * (omegaState P (B*A)).im := …
```

**theorem** `ChatgptAudit.Covariant053.state_response_kernel` (proof elided · prova elidida)

```lean
theorem state_response_kernel (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hAsa : IsSelfAdjoint A) :
    (∀ B : TowerHilbert P →L[ℂ] TowerHilbert P,
      B ∈ theFactorObject P → IsSelfAdjoint B → realStateResponse P A B = 0) ↔
      A ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_response_kernel` (proof elided · prova elidida)

```lean
theorem state_covariant_response_kernel (P : SiteProfile) (epsilon : ℝ) (he : 0 ≤ epsilon)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hAsa : IsSelfAdjoint A) :
    stateCovariantBilinear P epsilon A A = 0 ↔
      ∀ B : TowerHilbert P →L[ℂ] TowerHilbert P,
        B ∈ theFactorObject P → IsSelfAdjoint B → realStateResponse P A B = 0 := …
```

### `TGLExt.TransportedBorchersObstruction` · v331 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransportedBorchersObstruction.lean)

**theorem** `ChatgptAudit.Geometry048.profile_borchers_trivial` (proof elided · prova elidida)

> A product-profile modular flow transported by the concrete GNS unitary027
> still admits only the trivial norm-preserving Borchers family. No common period
> is assumed. This does not rule out Bisognano-Wichmann for other modular data.

```lean
theorem profile_borchers_trivial
    (P Q : SiteProfile) (hpos : 0 < profileAffinityLimit P Q)
    (V : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hcont : ∀ v, ContinuousAt (fun a => V a v) 0)
    (hzero : V 0 = 1)
    (hnorm : ∀ a v, ‖V a v‖ = ‖v‖)
    (hborchers : ∀ t a, profileFlowConjugation P Q hpos t (V a) =
      V (Real.exp (-2 * Real.pi * t) * a)) :
    ∀ a, V a = 1 := …
```

### `TGLExt.CollapseContract` · v334 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CollapseContract.lean)

**structure** `ChatgptAudit.Collapse057.IdentityCollapse`

> Logical core. The identity reading is specified, not inferred from a name.

```lean
structure IdentityCollapse (State Identity : Type) where
  step : State → State
  identity : State → Identity
  stable : ∀ x, step (step x) = step x
  preserves : ∀ x, identity (step x) = identity x
  effective : ∃ x, step x ≠ x
```

**theorem** `ChatgptAudit.Collapse057.collapse_reuses_canonical_preservation` (proof elided · prova elidida)

```lean
theorem collapse_reuses_canonical_preservation {S I : Type}
    (C : IdentityCollapse S I) (x : S) :
    TGLExt.Preserves C.identity C.step x := …
```

**theorem** `ChatgptAudit.Collapse057.collapse_is_not_identity` (proof elided · prova elidida)

```lean
theorem collapse_is_not_identity {S I : Type} (C : IdentityCollapse S I) :
    C.step ≠ id := …
```

**theorem** `ChatgptAudit.Collapse057.collapse_is_not_injective` (proof elided · prova elidida)

```lean
theorem collapse_is_not_injective {S I : Type} (C : IdentityCollapse S I) :
    ¬ Function.Injective C.step := …
```

**theorem** `ChatgptAudit.Collapse057.collapse_has_no_left_inverse` (proof elided · prova elidida)

```lean
theorem collapse_has_no_left_inverse {S I : Type} (C : IdentityCollapse S I) :
    ¬ ∃ R : S → S, Function.LeftInverse R C.step := …
```

**theorem** `ChatgptAudit.Collapse057.collapse_fixed_iff_in_range` (proof elided · prova elidida)

```lean
theorem collapse_fixed_iff_in_range {S I : Type} (C : IdentityCollapse S I) (y : S) :
    C.step y = y ↔ y ∈ Set.range C.step := …
```

**theorem** `ChatgptAudit.Collapse057.collapse_iteration_is_stable` (proof elided · prova elidida)

```lean
theorem collapse_iteration_is_stable {S I : Type}
    (C : IdentityCollapse S I) (x : S) (n : ℕ) :
    C.step^[n + 1] x = C.step x := …
```

**def** `ChatgptAudit.Collapse057.fixedRetraction`

> The image admits its inclusion section; this does not recover pre-collapse inputs.

```lean
def fixedRetraction {S I : Type} (C : IdentityCollapse S I)
    (x : S) : {y : S // C.step y = y} := ⟨C.step x, C.stable x⟩
```

**theorem** `ChatgptAudit.Collapse057.inclusion_is_right_inverse_on_fixed_sector` (proof elided · prova elidida)

```lean
theorem inclusion_is_right_inverse_on_fixed_sector {S I : Type}
    (C : IdentityCollapse S I) :
    Function.RightInverse (fun y : {y : S // C.step y = y} => y.val)
      (fixedRetraction C) := …
```

**def** `ChatgptAudit.Collapse057.CollapseTransition`

> Actual changed event, not merely application to an already fixed point.

```lean
def CollapseTransition {S I : Type} (C : IdentityCollapse S I) (before after : S) : Prop :=
  C.step before = after ∧ before ≠ after
```

**theorem** `ChatgptAudit.Collapse057.transition_preserves_identity_and_is_fixed` (proof elided · prova elidida)

```lean
theorem transition_preserves_identity_and_is_fixed {S I : Type}
    (C : IdentityCollapse S I) {before after : S}
    (h : CollapseTransition C before after) :
    C.identity after = C.identity before ∧ C.step after = after := …
```

**theorem** `ChatgptAudit.Collapse057.no_changed_transition_at_fixed_point` (proof elided · prova elidida)

```lean
theorem no_changed_transition_at_fixed_point {S I : Type}
    (C : IdentityCollapse S I) {x : S} (hx : C.step x = x) :
    ¬ CollapseTransition C x (C.step x) := …
```

**theorem** `ChatgptAudit.Collapse057.involution_cannot_be_collapse` (proof elided · prova elidida)

```lean
theorem involution_cannot_be_collapse {S I : Type}
    (C : IdentityCollapse S I) (J : S → S) (hJ : Function.Involutive J) :
    C.step ≠ J := …
```

**theorem** `ChatgptAudit.Collapse057.reflection_of_output_cannot_restore_input` (proof elided · prova elidida)

```lean
theorem reflection_of_output_cannot_restore_input {S I R : Type}
    (C : IdentityCollapse S I) (reflect : S → R) :
    ¬ ∃ recover : R → S, ∀ x, recover (reflect (C.step x)) = x := …
```

### `TGLExt.CollapseCostAndAttestation` · v334 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CollapseCostAndAttestation.lean)

**structure** `ChatgptAudit.Collapse057.CollapseCostLaw`

> Dimensionless proposed TGL cost law. Separate components; no implicit addition.

```lean
structure CollapseCostLaw where
  localNats : ℝ
  octaveNats : ℕ → ℝ
  local_half : localNats = 1 / 2
  per_octave : ∀ n, octaveNats n = (n : ℝ) * Real.log 2
```

**def** `ChatgptAudit.Collapse057.proposedCollapseCost`

```lean
noncomputable def proposedCollapseCost : CollapseCostLaw where
  localNats := 1 / 2
  octaveNats := fun n => (n : ℝ) * Real.log 2
  local_half := rfl
  per_octave := fun _ => rfl
```

**theorem** `ChatgptAudit.Collapse057.proposed_cost_components` (proof elided · prova elidida)

```lean
theorem proposed_cost_components (K : CollapseCostLaw) (n : ℕ) :
    K.localNats = 1 / 2 ∧ K.octaveNats n = (n : ℝ) * Real.log 2 := …
```

**theorem** `ChatgptAudit.Collapse057.local_cost_positive` (proof elided · prova elidida)

```lean
theorem local_cost_positive (K : CollapseCostLaw) : 0 < K.localNats := …
```

**theorem** `ChatgptAudit.Collapse057.octave_cost_zero` (proof elided · prova elidida)

```lean
theorem octave_cost_zero (K : CollapseCostLaw) : K.octaveNats 0 = 0 := …
```

**theorem** `ChatgptAudit.Collapse057.octave_cost_add` (proof elided · prova elidida)

```lean
theorem octave_cost_add (K : CollapseCostLaw) (m n : ℕ) :
    K.octaveNats (m + n) = K.octaveNats m + K.octaveNats n := …
```

**theorem** `ChatgptAudit.Collapse057.octave_cost_positive` (proof elided · prova elidida)

```lean
theorem octave_cost_positive (K : CollapseCostLaw) {n : ℕ} (hn : 0 < n) :
    0 < K.octaveNats n := …
```

**theorem** `ChatgptAudit.Collapse057.local_is_not_one_octave` (proof elided · prova elidida)

```lean
theorem local_is_not_one_octave (K : CollapseCostLaw) :
    K.localNats < K.octaveNats 1 := …
```

**def** `ChatgptAudit.Collapse057.fairBitEntropy`

> Entropy of the fair binary distribution, in nats.

```lean
noncomputable def fairBitEntropy : ℝ :=
  -((1 / 2 : ℝ) * Real.log (1 / 2) + (1 / 2 : ℝ) * Real.log (1 / 2))
```

**theorem** `ChatgptAudit.Collapse057.fair_bit_entropy_is_log_two` (proof elided · prova elidida)

```lean
theorem fair_bit_entropy_is_log_two : fairBitEntropy = Real.log 2 := …
```

**theorem** `ChatgptAudit.Collapse057.fair_bit_entropy_is_not_half_nat` (proof elided · prova elidida)

```lean
theorem fair_bit_entropy_is_not_half_nat : fairBitEntropy ≠ (1 / 2 : ℝ) := …
```

**theorem** `ChatgptAudit.Collapse057.logical_core_allows_distinct_nonnegative_cost_readings` (proof elided · prova elidida)

> Logical collapse alone supplies no numerical cost observable or calibration.

```lean
theorem logical_core_allows_distinct_nonnegative_cost_readings {S I : Type}
    (C : IdentityCollapse S I) :
    ∃ a b : S → ℝ, (∀ x, 0 ≤ a x) ∧ (∀ x, 0 ≤ b x) ∧ a ≠ b := …
```

**structure** `ChatgptAudit.Collapse057.ReflectionProtocol`

> Physical provenance is a separate predicate supplied by the observer's protocol.

```lean
structure ReflectionProtocol (State Record Agent : Type) where
  outputReading : State → Record
  producer : Agent
  recorder : Record → Agent
  externallyValidated : State → State → Record → Prop
```

**structure** `ChatgptAudit.Collapse057.AttestedCollapse`

> Evidence links an actual changed transition to its recorded output.

```lean
structure AttestedCollapse {S I R A : Type}
    (C : IdentityCollapse S I) (P : ReflectionProtocol S R A) (before after : S) where
  transition : CollapseTransition C before after
  record : R
  reflected : record = P.outputReading after
  different_recorder : P.recorder record ≠ P.producer
  validated : P.externallyValidated before after record
```

**theorem** `ChatgptAudit.Collapse057.attestation_requires_external_evidence` (proof elided · prova elidida)

```lean
theorem attestation_requires_external_evidence {S I R A : Type}
    (C : IdentityCollapse S I) (P : ReflectionProtocol S R A)
    {before after : S} (h : AttestedCollapse C P before after) :
    ∃ r, r = P.outputReading after ∧ P.recorder r ≠ P.producer ∧
      P.externallyValidated before after r := …
```

**theorem** `ChatgptAudit.Collapse057.no_self_attestation` (proof elided · prova elidida)

```lean
theorem no_self_attestation {S I R A : Type}
    (C : IdentityCollapse S I) (P : ReflectionProtocol S R A)
    {before after : S}
    (self : ∀ r, P.recorder r = P.producer) :
    ¬ Nonempty (AttestedCollapse C P before after) := …
```

**theorem** `ChatgptAudit.Collapse057.missing_external_evidence_blocks_attestation` (proof elided · prova elidida)

```lean
theorem missing_external_evidence_blocks_attestation {S I R A : Type}
    (C : IdentityCollapse S I) (P : ReflectionProtocol S R A)
    {before after : S} (missing : ∀ r, ¬ P.externallyValidated before after r) :
    ¬ Nonempty (AttestedCollapse C P before after) := …
```

**theorem** `ChatgptAudit.Collapse057.attested_output_stable_and_identity_preserved` (proof elided · prova elidida)

```lean
theorem attested_output_stable_and_identity_preserved {S I R A : Type}
    (C : IdentityCollapse S I) (P : ReflectionProtocol S R A)
    {before after : S} (h : AttestedCollapse C P before after) :
    C.identity after = C.identity before ∧ C.step after = after := …
```

**structure** `ChatgptAudit.Collapse057.TGLCollapseSpecification`

> The complete proposed TGL definition: logical object, cost law, reflection protocol.

```lean
structure TGLCollapseSpecification (S I R A : Type) where
  core : IdentityCollapse S I
  cost : CollapseCostLaw
  reflection : ReflectionProtocol S R A
```

**def** `ChatgptAudit.Collapse057.AttestedTGLCollapse`

> An actual testimony is required; the specification does not manufacture one.

```lean
def AttestedTGLCollapse {S I R A : Type}
    (C : TGLCollapseSpecification S I R A) (before after : S) :=
  AttestedCollapse C.core C.reflection before after
```

**theorem** `ChatgptAudit.Collapse057.typed_collapse_content` (proof elided · prova elidida)

```lean
theorem typed_collapse_content {S I R A : Type}
    (C : TGLCollapseSpecification S I R A) {before after : S}
    (h : AttestedTGLCollapse C before after) (n : ℕ) :
    before ≠ after ∧
      C.core.step after = after ∧
      C.core.identity after = C.core.identity before ∧
      (¬ ∃ recover : S → S, Function.LeftInverse recover C.core.step) ∧
      C.cost.localNats = 1 / 2 ∧
      C.cost.octaveNats n = (n : ℝ) * Real.log 2 ∧
      ∃ r, r = C.reflection.outputReading after ∧
        C.reflection.recorder r ≠ C.reflection.producer ∧
        C.reflection.externallyValidated before after r := …
```

**theorem** `ChatgptAudit.Collapse057.typed_collapse_has_no_self_attestation` (proof elided · prova elidida)

```lean
theorem typed_collapse_has_no_self_attestation {S I R A : Type}
    (C : TGLCollapseSpecification S I R A) (before after : S)
    (self : ∀ r, C.reflection.recorder r = C.reflection.producer) :
    ¬ Nonempty (AttestedTGLCollapse C before after) := …
```

