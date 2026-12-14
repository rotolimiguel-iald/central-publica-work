<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 35 of 138 · parte 35 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_034.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_036.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.OpticalJacobiArea` · v330 · 46 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalJacobiArea.lean)

**structure** `ChatgptAudit.Optical036.ConstantJacobiField`

```lean
structure ConstantJacobiField (a : ℝ) where
  displacement : ℝ → ℝ
  velocity : ℝ → ℝ
  displacement_derivative : ∀ t, HasDerivAt displacement (velocity t) t
  velocity_derivative : ∀ t, HasDerivAt velocity (-a * displacement t) t
  displacement_zero : displacement 0 = 1
  velocity_zero : velocity 0 = 0
```

**def** `ChatgptAudit.Optical036.jacobiFieldOfContDiff`

```lean
def jacobiFieldOfContDiff (a : ℝ) (f : ℝ → ℝ) (hf : ContDiff ℝ 4 f)
    (hode : ∀ t, deriv (deriv f) t = -a * f t)
    (hzero : f 0 = 1) (hvelocity : deriv f 0 = 0) : ConstantJacobiField a where
  displacement := f
  velocity := deriv f
  displacement_derivative t := (hf.differentiable (by norm_num) t).hasDerivAt
  velocity_derivative t := by
    have hd : Differentiable ℝ (deriv f) := by
      simpa only [iteratedDeriv_one] using
        hf.differentiable_iteratedDeriv 1 (by norm_num)
    exact (hd t).hasDerivAt.congr_deriv (hode t)
  displacement_zero := hzero
  velocity_zero := hvelocity
```

**def** `ChatgptAudit.Optical036.jacobiArea`

```lean
def jacobiArea {a c : ℝ} (F : ConstantJacobiField a) (G : ConstantJacobiField c)
    (t : ℝ) : ℝ := F.displacement t * G.displacement t
```

**def** `ChatgptAudit.Optical036.jacobiAreaFirst`

```lean
def jacobiAreaFirst {a c : ℝ} (F : ConstantJacobiField a) (G : ConstantJacobiField c)
    (t : ℝ) : ℝ :=
  F.velocity t * G.displacement t + F.displacement t * G.velocity t
```

**def** `ChatgptAudit.Optical036.jacobiAreaSecond`

```lean
def jacobiAreaSecond {a c : ℝ} (F : ConstantJacobiField a) (G : ConstantJacobiField c)
    (t : ℝ) : ℝ :=
  -(a + c) * (F.displacement t * G.displacement t) +
    2 * (F.velocity t * G.velocity t)
```

**def** `ChatgptAudit.Optical036.jacobiAreaThird`

```lean
def jacobiAreaThird {a c : ℝ} (F : ConstantJacobiField a) (G : ConstantJacobiField c)
    (t : ℝ) : ℝ :=
  -(a + 3 * c) * (F.velocity t * G.displacement t) -
    (3 * a + c) * (F.displacement t * G.velocity t)
```

**def** `ChatgptAudit.Optical036.jacobiAreaFourth`

```lean
def jacobiAreaFourth {a c : ℝ} (F : ConstantJacobiField a) (G : ConstantJacobiField c)
    (t : ℝ) : ℝ :=
  (a ^ 2 + 6 * a * c + c ^ 2) * (F.displacement t * G.displacement t) -
    4 * (a + c) * (F.velocity t * G.velocity t)
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_hasDerivAt` (proof elided · prova elidida)

```lean
theorem jacobi_area_hasDerivAt {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) (t : ℝ) :
    HasDerivAt (jacobiArea F G) (jacobiAreaFirst F G t) t := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_first_hasDerivAt` (proof elided · prova elidida)

```lean
theorem jacobi_area_first_hasDerivAt {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) (t : ℝ) :
    HasDerivAt (jacobiAreaFirst F G) (jacobiAreaSecond F G t) t := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_second_hasDerivAt` (proof elided · prova elidida)

```lean
theorem jacobi_area_second_hasDerivAt {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) (t : ℝ) :
    HasDerivAt (jacobiAreaSecond F G) (jacobiAreaThird F G t) t := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_third_hasDerivAt` (proof elided · prova elidida)

```lean
theorem jacobi_area_third_hasDerivAt {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) (t : ℝ) :
    HasDerivAt (jacobiAreaThird F G) (jacobiAreaFourth F G t) t := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_deriv` (proof elided · prova elidida)

```lean
theorem jacobi_area_deriv {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    deriv (jacobiArea F G) = jacobiAreaFirst F G := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_iterated_two` (proof elided · prova elidida)

```lean
theorem jacobi_area_iterated_two {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    iteratedDeriv 2 (jacobiArea F G) = jacobiAreaSecond F G := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_iterated_three` (proof elided · prova elidida)

```lean
theorem jacobi_area_iterated_three {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    iteratedDeriv 3 (jacobiArea F G) = jacobiAreaThird F G := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_iterated_four` (proof elided · prova elidida)

```lean
theorem jacobi_area_iterated_four {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    iteratedDeriv 4 (jacobiArea F G) = jacobiAreaFourth F G := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_zero` (proof elided · prova elidida)

```lean
theorem jacobi_area_zero {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    jacobiArea F G 0 = 1 := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_iterated_one_zero` (proof elided · prova elidida)

```lean
theorem jacobi_area_iterated_one_zero {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    iteratedDeriv 1 (jacobiArea F G) 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_iterated_two_zero` (proof elided · prova elidida)

```lean
theorem jacobi_area_iterated_two_zero {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    iteratedDeriv 2 (jacobiArea F G) 0 = -(a + c) := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_iterated_three_zero` (proof elided · prova elidida)

```lean
theorem jacobi_area_iterated_three_zero {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    iteratedDeriv 3 (jacobiArea F G) 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_iterated_four_zero` (proof elided · prova elidida)

```lean
theorem jacobi_area_iterated_four_zero {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    iteratedDeriv 4 (jacobiArea F G) 0 = a ^ 2 + 6 * a * c + c ^ 2 := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_quartic_coefficient` (proof elided · prova elidida)

```lean
theorem jacobi_area_quartic_coefficient {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    iteratedDeriv 4 (jacobiArea F G) 0 / 24 =
      (a ^ 2 + c ^ 2) / 24 + a * c / 4 := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_positive_near_zero` (proof elided · prova elidida)

```lean
theorem jacobi_area_positive_near_zero {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    ∀ᶠ t in 𝓝 0, 0 < jacobiArea F G t := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_abs_agrees_near_zero` (proof elided · prova elidida)

```lean
theorem jacobi_area_abs_agrees_near_zero {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    (fun t => |jacobiArea F G t|) =ᶠ[𝓝 0] jacobiArea F G := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_area_contDiff_four` (proof elided · prova elidida)

```lean
theorem jacobi_area_contDiff_four {a c : ℝ}
    (F : ConstantJacobiField a) (G : ConstantJacobiField c) :
    ContDiff ℝ 4 (jacobiArea F G) := …
```

**def** `ChatgptAudit.Optical036.jacobiOscillator`

```lean
def jacobiOscillator (a t : ℝ) : ℝ := Real.cos (Real.sqrt a * t)
```

**def** `ChatgptAudit.Optical036.jacobiOscillatorVelocity`

```lean
def jacobiOscillatorVelocity (a t : ℝ) : ℝ :=
  -Real.sqrt a * Real.sin (Real.sqrt a * t)
```

**theorem** `ChatgptAudit.Optical036.jacobi_oscillator_hasDerivAt` (proof elided · prova elidida)

```lean
theorem jacobi_oscillator_hasDerivAt (a t : ℝ) :
    HasDerivAt (jacobiOscillator a) (jacobiOscillatorVelocity a t) t := …
```

**theorem** `ChatgptAudit.Optical036.jacobi_oscillator_velocity_hasDerivAt` (proof elided · prova elidida)

```lean
theorem jacobi_oscillator_velocity_hasDerivAt (a : ℝ) (ha : 0 ≤ a) (t : ℝ) :
    HasDerivAt (jacobiOscillatorVelocity a) (-a * jacobiOscillator a t) t := …
```

**def** `ChatgptAudit.Optical036.oscillatorJacobiField`

```lean
def oscillatorJacobiField (a : ℝ) (ha : 0 ≤ a) : ConstantJacobiField a where
  displacement := jacobiOscillator a
  velocity := jacobiOscillatorVelocity a
  displacement_derivative := jacobi_oscillator_hasDerivAt a
  velocity_derivative := jacobi_oscillator_velocity_hasDerivAt a ha
  displacement_zero := by simp [jacobiOscillator]
  velocity_zero := by simp [jacobiOscillatorVelocity]
```

**def** `ChatgptAudit.Optical036.opticalJacobiArea`

```lean
def opticalJacobiArea (a c t : ℝ) : ℝ :=
  jacobiOscillator a t * jacobiOscillator c t
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_is_jacobi` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_is_jacobi (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    opticalJacobiArea a c = jacobiArea (oscillatorJacobiField a ha)
      (oscillatorJacobiField c hc) := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_zero` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_zero (a c : ℝ) : opticalJacobiArea a c 0 = 1 := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_contDiff` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_contDiff (a c : ℝ) : ContDiff ℝ 4 (opticalJacobiArea a c) := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_iterated_one_zero` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_iterated_one_zero (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    iteratedDeriv 1 (opticalJacobiArea a c) 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_iterated_two_zero` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_iterated_two_zero (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    iteratedDeriv 2 (opticalJacobiArea a c) 0 = -(a + c) := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_iterated_three_zero` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_iterated_three_zero (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    iteratedDeriv 3 (opticalJacobiArea a c) 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_iterated_four_zero` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_iterated_four_zero (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    iteratedDeriv 4 (opticalJacobiArea a c) 0 = a ^ 2 + 6 * a * c + c ^ 2 := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_quartic_coefficient` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_quartic_coefficient (a c : ℝ)
    (ha : 0 ≤ a) (hc : 0 ≤ c) :
    iteratedDeriv 4 (opticalJacobiArea a c) 0 / 24 =
      (a ^ 2 + c ^ 2) / 24 + a * c / 4 := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_positive_near_zero` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_positive_near_zero (a c : ℝ)
    (ha : 0 ≤ a) (hc : 0 ≤ c) :
    ∀ᶠ t in 𝓝 0, 0 < opticalJacobiArea a c t := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_abs_agrees_near_zero` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_abs_agrees_near_zero (a c : ℝ)
    (ha : 0 ≤ a) (hc : 0 ≤ c) :
    (fun t => |opticalJacobiArea a c t|) =ᶠ[𝓝 0] opticalJacobiArea a c := …
```

**theorem** `ChatgptAudit.Optical036.optical_rs_positive_coefficients` (proof elided · prova elidida)

```lean
theorem optical_rs_positive_coefficients (r s : ℝ) (hs : |s| < r / 2) :
    0 < r / 2 + s ∧ 0 < r / 2 - s := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_rs_second` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_rs_second (r s : ℝ) (hs : |s| < r / 2) :
    iteratedDeriv 2 (opticalJacobiArea (r / 2 + s) (r / 2 - s)) 0 = -r := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_rs_fourth` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_rs_fourth (r s : ℝ) (hs : |s| < r / 2) :
    iteratedDeriv 4 (opticalJacobiArea (r / 2 + s) (r / 2 - s)) 0 =
      2 * r ^ 2 - 4 * s ^ 2 := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_rs_quartic_coefficient` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_rs_quartic_coefficient (r s : ℝ) (hs : |s| < r / 2) :
    iteratedDeriv 4 (opticalJacobiArea (r / 2 + s) (r / 2 - s)) 0 / 24 =
      r ^ 2 / 12 - s ^ 2 / 6 := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_same_second_distinct_fourth` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_same_second_distinct_fourth (r s u : ℝ)
    (hs : |s| < r / 2) (hu : |u| < r / 2) (hne : s ^ 2 ≠ u ^ 2) :
    iteratedDeriv 2 (opticalJacobiArea (r / 2 + s) (r / 2 - s)) 0 =
      iteratedDeriv 2 (opticalJacobiArea (r / 2 + u) (r / 2 - u)) 0 ∧
    iteratedDeriv 4 (opticalJacobiArea (r / 2 + s) (r / 2 - s)) 0 ≠
      iteratedDeriv 4 (opticalJacobiArea (r / 2 + u) (r / 2 - u)) 0 := …
```

**theorem** `ChatgptAudit.Optical036.optical_jacobi_area_nonunique` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_nonunique (r s u : ℝ)
    (hs : |s| < r / 2) (hu : |u| < r / 2) (hne : s ^ 2 ≠ u ^ 2) :
    opticalJacobiArea (r / 2 + s) (r / 2 - s) ≠
      opticalJacobiArea (r / 2 + u) (r / 2 - u) := …
```

### `TGLExt.OpticalNullCongruence` · v330 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalNullCongruence.lean)

**def** `ChatgptAudit.Optical043.opticalRate`

> The Jacobi rate pulled back to the existing affine null coordinate.

```lean
def opticalRate (a : ℝ) (x : Coordinate4) : ℝ :=
  jacobiLogDerivative a (opticalPhaseCoordinate x)
```

**def** `ChatgptAudit.Optical043.opticalLongitudinalCorrection`

> The longitudinal correction required by the full plane-wave null equation.

```lean
def opticalLongitudinalCorrection (a c : ℝ) (x : Coordinate4) : ℝ :=
  ((opticalRate a x ^ 2 - a) * (x 1)^2 +
    (opticalRate c x ^ 2 - c) * (x 2)^2) / 2
```

**def** `ChatgptAudit.Optical043.opticalNullVelocity`

> A congruence field in the original coordinates, not just a tangent on one ray.

```lean
def opticalNullVelocity (a c : ℝ) (x : Coordinate4) : Coordinate4 :=
  ![1/2 + opticalLongitudinalCorrection a c x,
    opticalRate a x * x 1, opticalRate c x * x 2,
    1/2 - opticalLongitudinalCorrection a c x]
```

**def** `ChatgptAudit.Optical043.opticalCubicProfile`

```lean
def opticalCubicProfile (a c : ℝ) (x : Coordinate4) : ℝ :=
  opticalRate a x ^ 3 * (x 1)^2 + opticalRate c x ^ 3 * (x 2)^2
```

**def** `ChatgptAudit.Optical043.opticalNullGradientMatrix`

> The complete covariant derivative, including its longitudinal entries.

```lean
def opticalNullGradientMatrix (a c : ℝ) (x : Coordinate4) : Tensor4 :=
  !![-opticalCubicProfile a c x, opticalRate a x ^ 2 * x 1,
      opticalRate c x ^ 2 * x 2, -opticalCubicProfile a c x;
    -(opticalRate a x ^ 2 * x 1), opticalRate a x, 0, -(opticalRate a x ^ 2 * x 1);
    -(opticalRate c x ^ 2 * x 2), 0, opticalRate c x, -(opticalRate c x ^ 2 * x 2);
    opticalCubicProfile a c x, -(opticalRate a x ^ 2 * x 1),
      -(opticalRate c x ^ 2 * x 2), opticalCubicProfile a c x]
```

**theorem** `ChatgptAudit.Optical043.optical_rate_central` (proof elided · prova elidida)

```lean
theorem optical_rate_central (a t : ℝ) :
    opticalRate a (centralNullCurve t) = jacobiLogDerivative a t := …
```

**theorem** `ChatgptAudit.Optical043.optical_rate_hasFDerivAt` (proof elided · prova elidida)

```lean
theorem optical_rate_hasFDerivAt (a : ℝ) (ha : 0 ≤ a) (x : Coordinate4)
    (hx : jacobiOscillator a (opticalPhaseCoordinate x) ≠ 0) :
    HasFDerivAt (opticalRate a)
      ((-a - opticalRate a x ^ 2) •
        ((ContinuousLinearMap.proj (0 : Fin 4) : Coordinate4 →L[ℝ] ℝ) +
          (ContinuousLinearMap.proj (3 : Fin 4) : Coordinate4 →L[ℝ] ℝ))) x := …
```

**theorem** `ChatgptAudit.Optical043.optical_rate_partial` (proof elided · prova elidida)

```lean
theorem optical_rate_partial (a : ℝ) (ha : 0 ≤ a) (x : Coordinate4)
    (hx : jacobiOscillator a (opticalPhaseCoordinate x) ≠ 0) (i : Fin 4) :
    coordinatePartial (opticalRate a) x i =
      (-a - opticalRate a x ^ 2) *
        ((Pi.single i (1 : ℝ) : Coordinate4) 0 + (Pi.single i (1 : ℝ) : Coordinate4) 3) := …
```

**theorem** `ChatgptAudit.Optical043.optical_longitudinal_smooth` (proof elided · prova elidida)

```lean
theorem optical_longitudinal_smooth (a c : ℝ) :
    ContDiffOn ℝ ∞ (opticalLongitudinalCorrection a c) (opticalCongruenceDomain a c) := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_smooth` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_smooth (a c : ℝ) :
    SmoothVectorOn (opticalCongruenceDomain a c) (opticalNullVelocity a c) := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_frequency` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_frequency (a c : ℝ) (x : Coordinate4) :
    opticalNullVelocity a c x 0 + opticalNullVelocity a c x 3 = 1 := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_nonzero` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_nonzero (a c : ℝ) (x : Coordinate4) :
    opticalNullVelocity a c x ≠ 0 := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_null` (proof elided · prova elidida)

> Nullity is algebraic. Differential conclusions below are restricted to the domain.

```lean
theorem optical_null_velocity_null (a c : ℝ) (x : Coordinate4) :
    tensorQuad (frameMetricField (waveSolder a c) x) (opticalNullVelocity a c x) = 0 := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_central` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_central (a c t : ℝ) :
    opticalNullVelocity a c (centralNullCurve t) = centralNullDirection := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_origin` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_origin (a c : ℝ) :
    opticalNullVelocity a c 0 = centralNullDirection := …
```

**theorem** `ChatgptAudit.Optical043.optical_longitudinal_partial` (proof elided · prova elidida)

```lean
theorem optical_longitudinal_partial (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (x : Coordinate4) (hx : x ∈ opticalCongruenceDomain a c) (i : Fin 4) :
    coordinatePartial (opticalLongitudinalCorrection a c) x i =
      (opticalRate a x * (-a - opticalRate a x ^ 2) * (x 1)^2 +
        opticalRate c x * (-c - opticalRate c x ^ 2) * (x 2)^2) *
          ((Pi.single i (1 : ℝ) : Coordinate4) 0 + (Pi.single i (1 : ℝ) : Coordinate4) 3) +
      (opticalRate a x ^ 2 - a) * x 1 * (Pi.single i (1 : ℝ) : Coordinate4) 1 +
      (opticalRate c x ^ 2 - c) * x 2 * (Pi.single i (1 : ℝ) : Coordinate4) 2 := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_partial` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_partial (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (x : Coordinate4) (hx : x ∈ opticalCongruenceDomain a c) (i r : Fin 4) :
    coordinatePartial (fun y => opticalNullVelocity a c y r) x i =
      ![coordinatePartial (opticalLongitudinalCorrection a c) x i,
        (-a - opticalRate a x ^ 2) *
          ((Pi.single i (1 : ℝ) : Coordinate4) 0 + (Pi.single i (1 : ℝ) : Coordinate4) 3) *
            x 1 + opticalRate a x * (Pi.single i (1 : ℝ) : Coordinate4) 1,
        (-c - opticalRate c x ^ 2) *
          ((Pi.single i (1 : ℝ) : Coordinate4) 0 + (Pi.single i (1 : ℝ) : Coordinate4) 3) *
            x 2 + opticalRate c x * (Pi.single i (1 : ℝ) : Coordinate4) 2,
        -coordinatePartial (opticalLongitudinalCorrection a c) x i] r := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_gradient_formula` (proof elided · prova elidida)

> All sixteen entries are derived from the Riccati equations and the actual connection.

```lean
theorem optical_null_gradient_formula (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (x : Coordinate4) (hx : x ∈ opticalCongruenceDomain a c) :
    covariantVectorGradient (waveConnection a c) (opticalNullVelocity a c) x =
      opticalNullGradientMatrix a c x := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_geodesic` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_geodesic (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    EqOn (vectorAcceleration (waveConnection a c) (opticalNullVelocity a c))
      (fun _ => 0) (opticalCongruenceDomain a c) := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_gradient_central` (proof elided · prova elidida)

```lean
theorem optical_null_gradient_central (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (t : ℝ) (ht : centralNullCurve t ∈ opticalCongruenceDomain a c) :
    covariantVectorGradient (waveConnection a c) (opticalNullVelocity a c)
      (centralNullCurve t) =
        Matrix.diagonal ![0, jacobiLogDerivative a t, jacobiLogDerivative c t, 0] := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_gradient_origin` (proof elided · prova elidida)

```lean
theorem optical_null_gradient_origin (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    covariantVectorGradient (waveConnection a c) (opticalNullVelocity a c) 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_expansion` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_expansion (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (x : Coordinate4) (hx : x ∈ opticalCongruenceDomain a c) :
    vectorExpansion (waveConnection a c) (opticalNullVelocity a c) x =
      opticalRate a x + opticalRate c x := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_gradient_formula_levi_civita` (proof elided · prova elidida)

```lean
theorem optical_null_gradient_formula_levi_civita (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (x : Coordinate4) (hx : x ∈ opticalCongruenceDomain a c) :
    covariantVectorGradient
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
      (opticalNullVelocity a c) x = opticalNullGradientMatrix a c x := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_gradient_central_levi_civita` (proof elided · prova elidida)

```lean
theorem optical_null_gradient_central_levi_civita (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (t : ℝ) (ht : centralNullCurve t ∈ opticalCongruenceDomain a c) :
    covariantVectorGradient
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
      (opticalNullVelocity a c) (centralNullCurve t) =
        Matrix.diagonal ![0, jacobiLogDerivative a t, jacobiLogDerivative c t, 0] := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_gradient_origin_levi_civita` (proof elided · prova elidida)

```lean
theorem optical_null_gradient_origin_levi_civita (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    covariantVectorGradient
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
      (opticalNullVelocity a c) 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical043.optical_null_velocity_geodesic_levi_civita` (proof elided · prova elidida)

```lean
theorem optical_null_velocity_geodesic_levi_civita (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    EqOn (vectorAcceleration
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) (opticalNullVelocity a c))
      (fun _ => 0) (opticalCongruenceDomain a c) := …
```

### `TGLExt.OpticalScreenInvariant` · v330 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalScreenInvariant.lean)

**def** `ChatgptAudit.Optical036.screenTraceFree`

```lean
def screenTraceFree (K : Matrix (Fin 2) (Fin 2) ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  K - (Matrix.trace K / 2) • 1
```

**def** `ChatgptAudit.Optical036.screenAnisotropy`

```lean
def screenAnisotropy (K : Matrix (Fin 2) (Fin 2) ℝ) : ℝ :=
  Matrix.trace ((screenTraceFree K).transpose * screenTraceFree K)
```

**theorem** `ChatgptAudit.Optical036.orthogonal_trace_conjugation` (proof elided · prova elidida)

```lean
theorem orthogonal_trace_conjugation (K Q : Matrix (Fin 2) (Fin 2) ℝ)
    (hR : Q * Q.transpose = 1) :
    Matrix.trace (Q.transpose * K * Q) = Matrix.trace K := …
```

**theorem** `ChatgptAudit.Optical036.screen_tracefree_conjugation` (proof elided · prova elidida)

```lean
theorem screen_tracefree_conjugation (K Q : Matrix (Fin 2) (Fin 2) ℝ)
    (hL : Q.transpose * Q = 1) (hR : Q * Q.transpose = 1) :
    screenTraceFree (Q.transpose * K * Q) =
      Q.transpose * screenTraceFree K * Q := …
```

**theorem** `ChatgptAudit.Optical036.screen_anisotropy_conjugation` (proof elided · prova elidida)

```lean
theorem screen_anisotropy_conjugation (K Q : Matrix (Fin 2) (Fin 2) ℝ)
    (hL : Q.transpose * Q = 1) (hR : Q * Q.transpose = 1) :
    screenAnisotropy (Q.transpose * K * Q) = screenAnisotropy K := …
```

**theorem** `ChatgptAudit.Optical036.screen_anisotropy_diagonal` (proof elided · prova elidida)

```lean
theorem screen_anisotropy_diagonal (a c : ℝ) :
    screenAnisotropy (Matrix.diagonal ![a,c]) = (a-c)^2/2 := …
```

**theorem** `ChatgptAudit.Optical036.screen_anisotropy_matched` (proof elided · prova elidida)

```lean
theorem screen_anisotropy_matched (r s : ℝ) :
    screenAnisotropy (Matrix.diagonal ![r/2+s,r/2-s]) = 2*s^2 := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_anisotropy_basis` (proof elided · prova elidida)

```lean
theorem optical_tidal_anisotropy_basis (a c t : ℝ)
    (Q : Matrix (Fin 2) (Fin 2) ℝ)
    (hL : Q.transpose * Q = 1) (hR : Q * Q.transpose = 1) :
    screenAnisotropy (Q.transpose * opticalTidalMatrix a c (centralNullCurve t) * Q) =
      (a-c)^2/2 := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_no_orthogonal_match` (proof elided · prova elidida)

```lean
theorem optical_tidal_no_orthogonal_match (r s u t : ℝ) (hne : s^2 ≠ u^2)
    (Q : Matrix (Fin 2) (Fin 2) ℝ)
    (hL : Q.transpose * Q = 1) (hR : Q * Q.transpose = 1) :
    Q.transpose * opticalTidalMatrix (r/2+s) (r/2-s) (centralNullCurve t) * Q ≠
      opticalTidalMatrix (r/2+u) (r/2-u) (centralNullCurve t) := …
```

### `TGLExt.OpticalTidalScreen` · v330 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalTidalScreen.lean)

**def** `ChatgptAudit.Optical036.centralNullDirection`

> The affine normalization is waveCovector(d) = 1.

```lean
def centralNullDirection : Coordinate4 := ![1/2,0,0,1/2]
```

**def** `ChatgptAudit.Optical036.centralNullCurve`

```lean
def centralNullCurve (t : ℝ) : Coordinate4 := t • centralNullDirection
```

**def** `ChatgptAudit.Optical036.transverseScreenVector`

```lean
def transverseScreenVector (i : Fin 2) : Coordinate4 :=
  ![![0,1,0,0], ![0,0,1,0]] i
```

**def** `ChatgptAudit.Optical036.transverseScreenColumns`

```lean
def transverseScreenColumns : ScreenVectors :=
  fun r i => transverseScreenVector i r
```

**def** `ChatgptAudit.Optical036.curvatureAction`

> R(u,v)w, with R_ij = partial_i Gamma_j - partial_j Gamma_i + [Gamma_i,Gamma_j].

```lean
def curvatureAction (Gamma : ConnectionField4) (x u v w : Coordinate4) : Coordinate4 :=
  ∑ i, ∑ j, (u i * v j) • ((coordinateCurvature Gamma x i j).mulVec w)
```

**def** `ChatgptAudit.Optical036.opticalTidalMatrix`

> K(e_j) = R(e_j,d)d. The minus sign uses the positive metric on the spacelike screen.
> The associated Jacobi equation has the convention J'' + K J = 0.

```lean
def opticalTidalMatrix (a c : ℝ) (x : Coordinate4) : ScreenMatrix :=
  fun i j => -tensorPair (frameMetricField (waveSolder a c) x)
    (transverseScreenVector i)
    (curvatureAction (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x
      (transverseScreenVector j) centralNullDirection centralNullDirection)
```

**def** `ChatgptAudit.Optical036.opticalTidalTraceFree`

```lean
def opticalTidalTraceFree (a c : ℝ) (x : Coordinate4) : ScreenMatrix :=
  opticalTidalMatrix a c x - (Matrix.trace (opticalTidalMatrix a c x)/2) • 1
```

**def** `ChatgptAudit.Optical036.opticalTidalTraceFreeNormSq`

> Squared Frobenius norm in the displayed orthonormal screen.

```lean
def opticalTidalTraceFreeNormSq (a c : ℝ) (x : Coordinate4) : ℝ :=
  Matrix.trace ((opticalTidalTraceFree a c x)ᵀ * opticalTidalTraceFree a c x)
```

**theorem** `ChatgptAudit.Optical036.central_direction_frequency` (proof elided · prova elidida)

```lean
theorem central_direction_frequency :
    dotProduct waveCovector centralNullDirection = 1 := …
```

**theorem** `ChatgptAudit.Optical036.central_direction_nonzero` (proof elided · prova elidida)

```lean
theorem central_direction_nonzero : centralNullDirection ≠ 0 := …
```

**theorem** `ChatgptAudit.Optical036.central_curve_metric` (proof elided · prova elidida)

```lean
theorem central_curve_metric (a c t : ℝ) :
    frameMetricField (waveSolder a c) (centralNullCurve t) = eta4 := …
```

**theorem** `ChatgptAudit.Optical036.central_curve_null` (proof elided · prova elidida)

```lean
theorem central_curve_null (a c t : ℝ) :
    tensorQuad (frameMetricField (waveSolder a c) (centralNullCurve t))
      centralNullDirection = 0 := …
```

**theorem** `ChatgptAudit.Optical036.central_curve_derivative` (proof elided · prova elidida)

```lean
theorem central_curve_derivative (t : ℝ) :
    HasDerivAt centralNullCurve centralNullDirection t := …
```

**theorem** `ChatgptAudit.Optical036.central_curve_connection_zero` (proof elided · prova elidida)

```lean
theorem central_curve_connection_zero (a c t : ℝ) :
    frameLeviCivita (waveSolder a c) (waveInverseSolder a c) (centralNullCurve t) = 0 := …
```

**theorem** `ChatgptAudit.Optical036.central_curve_acceleration_zero` (proof elided · prova elidida)

```lean
theorem central_curve_acceleration_zero (a c t : ℝ) :
    sprayAcceleration (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
      (centralNullCurve t) centralNullDirection = 0 := …
```

**theorem** `ChatgptAudit.Optical036.central_curve_geodesic` (proof elided · prova elidida)

> The actual position and velocity equations for the Levi-Civita geodesic.

```lean
theorem central_curve_geodesic (a c t : ℝ) :
    HasDerivAt centralNullCurve centralNullDirection t ∧
    HasDerivAt (fun _ : ℝ => centralNullDirection)
      (sprayAcceleration (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (centralNullCurve t) centralNullDirection) t := …
```

**theorem** `ChatgptAudit.Optical036.transverse_screen_null_orthogonal` (proof elided · prova elidida)

```lean
theorem transverse_screen_null_orthogonal (a c t : ℝ) (i : Fin 2) :
    tensorPair (frameMetricField (waveSolder a c) (centralNullCurve t))
      centralNullDirection (transverseScreenVector i) = 0 := …
```

**theorem** `ChatgptAudit.Optical036.transverse_screen_gram` (proof elided · prova elidida)

```lean
theorem transverse_screen_gram (a c : ℝ) (x : Coordinate4) :
    screenGram (frameMetricField (waveSolder a c) x) transverseScreenColumns =
      -(1 : ScreenMatrix) := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_action` (proof elided · prova elidida)

> The contraction uses the full Riemann tensor of the existing Levi-Civita connection.

```lean
theorem optical_tidal_action (a c : ℝ) (x : Coordinate4) (i : Fin 2) :
    curvatureAction (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x
      (transverseScreenVector i) centralNullDirection centralNullDirection =
        (if i=0 then a else c) • transverseScreenVector i := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_diagonal` (proof elided · prova elidida)

```lean
theorem optical_tidal_diagonal (a c : ℝ) (x : Coordinate4) :
    opticalTidalMatrix a c x = !![a,0;0,c] := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_trace` (proof elided · prova elidida)

```lean
theorem optical_tidal_trace (a c : ℝ) (x : Coordinate4) :
    Matrix.trace (opticalTidalMatrix a c x) = a+c := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_trace_eq_ricci` (proof elided · prova elidida)

> The trace is the Ricci contraction in the same normalized null direction.

```lean
theorem optical_tidal_trace_eq_ricci (a c : ℝ) (x : Coordinate4) :
    Matrix.trace (opticalTidalMatrix a c x) =
      tensorQuad (coordinateRicci
        (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x)
        centralNullDirection := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_tracefree_diagonal` (proof elided · prova elidida)

```lean
theorem optical_tidal_tracefree_diagonal (a c : ℝ) (x : Coordinate4) :
    opticalTidalTraceFree a c x = !![(a-c)/2,0;0,(c-a)/2] := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_tracefree_norm_sq` (proof elided · prova elidida)

```lean
theorem optical_tidal_tracefree_norm_sq (a c : ℝ) (x : Coordinate4) :
    opticalTidalTraceFreeNormSq a c x = (a-c)^2/2 := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_tracefree_norm_sq_nonnegative` (proof elided · prova elidida)

```lean
theorem optical_tidal_tracefree_norm_sq_nonnegative (a c : ℝ) (x : Coordinate4) :
    0 ≤ opticalTidalTraceFreeNormSq a c x := …
```

**theorem** `ChatgptAudit.Optical036.optical_tidal_tracefree_norm_sq_zero_iff` (proof elided · prova elidida)

```lean
theorem optical_tidal_tracefree_norm_sq_zero_iff (a c : ℝ) (x : Coordinate4) :
    opticalTidalTraceFreeNormSq a c x = 0 ↔ a=c := …
```

### `TGLExt.PauliMeasurementFisher` · v330 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PauliMeasurementFisher.lean)

**def** `ChatgptAudit.Observable035.pauliProbabilityGradient`

> Coordinate derivatives of the actual joint measurement probabilities at the origin.

```lean
def pauliProbabilityGradient (P : SiteProfile) (n m : ℕ) (z : Fin 2 × Fin 2) :
    Fin 2 → ℝ :=
  ![deriv (fun s : ℝ => pauliProbability P n m z s 0) 0,
    deriv (fun t : ℝ => pauliProbability P n m z 0 t) 0]
```

**def** `ChatgptAudit.Observable035.pauliMeasurementFisher`

> Classical Fisher matrix of the specified measurement, evaluated at the origin.

```lean
def pauliMeasurementFisher (P : SiteProfile) (n m : ℕ) : ScreenMatrix :=
  fun i j => ∑ z : Fin 2 × Fin 2,
    pauliProbabilityGradient P n m z i*pauliProbabilityGradient P n m z j /
      pauliProbability P n m z 0 0
```

**def** `ChatgptAudit.Observable035.pauliFisherArea`

> Area density in these parameter coordinates; no spacetime identification.

```lean
def pauliFisherArea (P : SiteProfile) (n m : ℕ) : ℝ :=
  screenArea (pauliMeasurementFisher P n m)
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_gradient` (proof elided · prova elidida)

```lean
theorem pauli_probability_gradient (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (z : Fin 2 × Fin 2) :
    pauliProbabilityGradient P n m z =
      ![signOutcome z.1*(2*P.w n-1)/2,signOutcome z.2*(2*P.w m-1)/2] := …
```

**theorem** `ChatgptAudit.Observable035.pauli_measurement_fisher_diagonal` (proof elided · prova elidida)

```lean
theorem pauli_measurement_fisher_diagonal (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    pauliMeasurementFisher P n m=!![4*(2*P.w n-1)^2,0;0,4*(2*P.w m-1)^2] := …
```

**theorem** `ChatgptAudit.Observable035.pauli_measurement_fisher_determinant` (proof elided · prova elidida)

```lean
theorem pauli_measurement_fisher_determinant (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    (pauliMeasurementFisher P n m).det=16*(2*P.w n-1)^2*(2*P.w m-1)^2 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_measurement_fisher_determinant_square` (proof elided · prova elidida)

```lean
theorem pauli_measurement_fisher_determinant_square (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    (pauliMeasurementFisher P n m).det=(4*(2*P.w n-1)*(2*P.w m-1))^2 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_measurement_fisher_determinant_nonnegative` (proof elided · prova elidida)

```lean
theorem pauli_measurement_fisher_determinant_nonnegative
    (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    0≤(pauliMeasurementFisher P n m).det := …
```

**theorem** `ChatgptAudit.Observable035.pauli_measurement_fisher_determinant_positive` (proof elided · prova elidida)

```lean
theorem pauli_measurement_fisher_determinant_positive
    (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (hn : P.w n≠1/2) (hm : P.w m≠1/2) :
    0<(pauliMeasurementFisher P n m).det := …
```

**theorem** `ChatgptAudit.Observable035.pauli_fisher_area_formula` (proof elided · prova elidida)

```lean
theorem pauli_fisher_area_formula (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    pauliFisherArea P n m=4*|(2*P.w n-1)*(2*P.w m-1)| := …
```

**theorem** `ChatgptAudit.Observable035.pauli_fisher_area_eq_abs_jacobian` (proof elided · prova elidida)

> Equality is derived from measured probabilities, not imposed as a metric definition.

```lean
theorem pauli_fisher_area_eq_abs_jacobian (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    pauliFisherArea P n m=|(pauliObservableJacobian P n m).det| := …
```

**theorem** `ChatgptAudit.Observable035.pauli_fisher_area_positive` (proof elided · prova elidida)

```lean
theorem pauli_fisher_area_positive (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (hn : P.w n≠1/2) (hm : P.w m≠1/2) :
    0<pauliFisherArea P n m := …
```

**theorem** `ChatgptAudit.Observable035.pauli_measurement_fisher_quadratic` (proof elided · prova elidida)

```lean
theorem pauli_measurement_fisher_quadratic (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (v : Fin 2 → ℝ) :
    ∑ i, ∑ j, v i*pauliMeasurementFisher P n m i j*v j =
      4*(2*P.w n-1)^2*(v 0)^2+4*(2*P.w m-1)^2*(v 1)^2 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_measurement_fisher_quadratic_nonnegative` (proof elided · prova elidida)

```lean
theorem pauli_measurement_fisher_quadratic_nonnegative
    (P : SiteProfile) {n m : ℕ} (h : n≠m) (v : Fin 2 → ℝ) :
    0≤∑ i, ∑ j, v i*pauliMeasurementFisher P n m i j*v j := …
```

**theorem** `ChatgptAudit.Observable035.pauli_fisher_area_first_tracial` (proof elided · prova elidida)

```lean
theorem pauli_fisher_area_first_tracial (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (hn : P.w n=1/2) : pauliFisherArea P n m=0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_fisher_area_second_tracial` (proof elided · prova elidida)

```lean
theorem pauli_fisher_area_second_tracial (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (hm : P.w m=1/2) : pauliFisherArea P n m=0 := …
```

**theorem** `ChatgptAudit.Observable035.reference_pauli_measurement_fisher` (proof elided · prova elidida)

```lean
theorem reference_pauli_measurement_fisher :
    pauliMeasurementFisher thirdThermalReference 0 1=!![4/9,0;0,4/9] := …
```

**theorem** `ChatgptAudit.Observable035.reference_pauli_fisher_area` (proof elided · prova elidida)

```lean
theorem reference_pauli_fisher_area :
    pauliFisherArea thirdThermalReference 0 1=4/9 := …
```

**theorem** `ChatgptAudit.Observable035.tracial_pauli_measurement_fisher` (proof elided · prova elidida)

```lean
theorem tracial_pauli_measurement_fisher {n m : ℕ} (h : n≠m) :
    pauliMeasurementFisher halfThermalReference n m=0 := …
```

**theorem** `ChatgptAudit.Observable035.tracial_pauli_fisher_area` (proof elided · prova elidida)

```lean
theorem tracial_pauli_fisher_area {n m : ℕ} (h : n≠m) :
    pauliFisherArea halfThermalReference n m=0 := …
```

### `TGLExt.PauliOperationalSurface` · v330 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PauliOperationalSurface.lean)

**def** `ChatgptAudit.Observable035.pauliOrbit`

```lean
def pauliOrbit (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  operatorOrbit P (sitePauliX P n) (sitePauliX P m) s t
```

**def** `ChatgptAudit.Observable035.pauliExpectation`

```lean
def pauliExpectation (P : SiteProfile) (n m : ℕ)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (s t : ℝ) : ℂ :=
  orbitExpectation P (sitePauliX P n) (sitePauliX P m) B s t
```

**def** `ChatgptAudit.Observable035.pauliYReading`

> A fixed Y observable is read in the rotated state.

```lean
def pauliYReading (P : SiteProfile) (n m k : ℕ) (s t : ℝ) : ℝ :=
  (pauliExpectation P n m (sitePauliY P k) s t).re
```

**def** `ChatgptAudit.Observable035.pauliObservableJacobian`

> This Jacobian is defined from derivatives of actual expectation values.

```lean
def pauliObservableJacobian (P : SiteProfile) (n m : ℕ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![deriv (fun s : ℝ => pauliYReading P n m n s 0) 0,
      deriv (fun t : ℝ => pauliYReading P n m n 0 t) 0;
     deriv (fun s : ℝ => pauliYReading P n m m s 0) 0,
      deriv (fun t : ℝ => pauliYReading P n m m 0 t) 0]
```

**theorem** `ChatgptAudit.Observable035.pauli_orbit_unitary` (proof elided · prova elidida)

```lean
theorem pauli_orbit_unitary (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    pauliOrbit P n m s t∈unitary _ := …
```

**theorem** `ChatgptAudit.Observable035.pauli_orbit_mem_factor` (proof elided · prova elidida)

```lean
theorem pauli_orbit_mem_factor (P : SiteProfile) (n m : ℕ) (s t : ℝ) :
    pauliOrbit P n m s t∈theFactorObject P := …
```

**theorem** `ChatgptAudit.Observable035.pauli_expectation_vector_state` (proof elided · prova elidida)

```lean
theorem pauli_expectation_vector_state (P : SiteProfile) (n m : ℕ)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (s t : ℝ) :
    pauliExpectation P n m B s t=
      inner ℂ (pauliOrbit P n m s t (hOmega P))
        (B (pauliOrbit P n m s t (hOmega P))) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_reading_origin` (proof elided · prova elidida)

```lean
theorem pauli_y_reading_origin (P : SiteProfile) (n m k : ℕ) :
    pauliYReading P n m k 0 0=0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_first_axis_derivative` (proof elided · prova elidida)

```lean
theorem pauli_y_first_axis_derivative (P : SiteProfile) (n m : ℕ) :
    HasDerivAt (fun s : ℝ => pauliYReading P n m n s 0)
      (2*(2*P.w n-1)) 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_second_axis_derivative` (proof elided · prova elidida)

```lean
theorem pauli_y_second_axis_derivative (P : SiteProfile) (n m : ℕ) :
    HasDerivAt (fun t : ℝ => pauliYReading P n m m 0 t)
      (2*(2*P.w m-1)) 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_first_cross_derivative` (proof elided · prova elidida)

```lean
theorem pauli_y_first_cross_derivative (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    HasDerivAt (fun s : ℝ => pauliYReading P n m m s 0) 0 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_second_cross_derivative` (proof elided · prova elidida)

```lean
theorem pauli_y_second_cross_derivative (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    HasDerivAt (fun t : ℝ => pauliYReading P n m n 0 t) 0 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_observable_jacobian_diagonal` (proof elided · prova elidida)

```lean
theorem pauli_observable_jacobian_diagonal (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    pauliObservableJacobian P n m = !![2*(2*P.w n-1),0;0,2*(2*P.w m-1)] := …
```

**theorem** `ChatgptAudit.Observable035.pauli_observable_jacobian_determinant` (proof elided · prova elidida)

```lean
theorem pauli_observable_jacobian_determinant (P : SiteProfile) {n m : ℕ} (h : n≠m) :
    (pauliObservableJacobian P n m).det=4*(2*P.w n-1)*(2*P.w m-1) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_observable_jacobian_nondegenerate` (proof elided · prova elidida)

> Nontracial axes ensure invertibility, not a prescribed orientation.

```lean
theorem pauli_observable_jacobian_nondegenerate (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (hn : P.w n≠1/2) (hm : P.w m≠1/2) :
    (pauliObservableJacobian P n m).det≠0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_observable_jacobian_squared_determinant_positive` (proof elided · prova elidida)

```lean
theorem pauli_observable_jacobian_squared_determinant_positive
    (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (hn : P.w n≠1/2) (hm : P.w m≠1/2) :
    0<((pauliObservableJacobian P n m).det)^2 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_observable_jacobian_first_tracial` (proof elided · prova elidida)

```lean
theorem pauli_observable_jacobian_first_tracial (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (hn : P.w n=1/2) : (pauliObservableJacobian P n m).det=0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_observable_jacobian_second_tracial` (proof elided · prova elidida)

```lean
theorem pauli_observable_jacobian_second_tracial (P : SiteProfile) {n m : ℕ} (h : n≠m)
    (hm : P.w m=1/2) : (pauliObservableJacobian P n m).det=0 := …
```

**theorem** `ChatgptAudit.Observable035.reference_pauli_observable_jacobian` (proof elided · prova elidida)

```lean
theorem reference_pauli_observable_jacobian :
    pauliObservableJacobian thirdThermalReference 0 1 = !![-2/3,0;0,-2/3] := …
```

**theorem** `ChatgptAudit.Observable035.reference_pauli_observable_jacobian_determinant` (proof elided · prova elidida)

```lean
theorem reference_pauli_observable_jacobian_determinant :
    (pauliObservableJacobian thirdThermalReference 0 1).det=4/9 := …
```

**theorem** `ChatgptAudit.Observable035.tracial_pauli_observable_jacobian` (proof elided · prova elidida)

```lean
theorem tracial_pauli_observable_jacobian {n m : ℕ} (h : n≠m) :
    pauliObservableJacobian halfThermalReference n m=0 := …
```

### `TGLExt.PauliProbabilityModel` · v330 · 45 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PauliProbabilityModel.lean)

**def** `ChatgptAudit.Observable035.signOutcome`

```lean
def signOutcome (a : Fin 2) : ℝ := if a = 0 then 1 else -1
```

**theorem** `ChatgptAudit.Observable035.sign_outcome_zero`

```lean
@[simp]
```

**theorem** `ChatgptAudit.Observable035.sign_outcome_one`

```lean
@[simp]
```

**theorem** `ChatgptAudit.Observable035.sign_outcome_square` (proof elided · prova elidida)

```lean
theorem sign_outcome_square (a : Fin 2) : signOutcome a ^ 2 = 1 := …
```

**theorem** `ChatgptAudit.Observable035.sign_outcome_sum` (proof elided · prova elidida)

```lean
theorem sign_outcome_sum : ∑ a : Fin 2, signOutcome a = 0 := …
```

**def** `ChatgptAudit.Observable035.pauliYProjectionMatrix`

```lean
def pauliYProjectionMatrix (a : Fin 2) : Matrix (Fin 2) (Fin 2) ℂ :=
  (1 / 2 : ℂ) • (1 + (signOutcome a : ℂ) • pauliYMatrix)
```

**def** `ChatgptAudit.Observable035.pauliYProjection`

```lean
def pauliYProjection (P : SiteProfile) (n : ℕ) (a : Fin 2) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  siteOperator P n (pauliYProjectionMatrix a)
```

**def** `ChatgptAudit.Observable035.pauliJointEffect`

```lean
def pauliJointEffect (P : SiteProfile) (n m : ℕ) (z : Fin 2 × Fin 2) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  pauliYProjection P n z.1 * pauliYProjection P m z.2
```

**def** `ChatgptAudit.Observable035.pauliProbability`

```lean
def pauliProbability (P : SiteProfile) (n m : ℕ) (z : Fin 2 × Fin 2) (s t : ℝ) : ℝ :=
  (orbitExpectation P (sitePauliX P n) (sitePauliX P m)
    (pauliJointEffect P n m z) s t).re
```

**theorem** `ChatgptAudit.Observable035.pauli_y_matrix_square` (proof elided · prova elidida)

```lean
theorem pauli_y_matrix_square (a : Fin 2) :
    pauliYProjectionMatrix a * pauliYProjectionMatrix a = pauliYProjectionMatrix a := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_matrix_star` (proof elided · prova elidida)

```lean
theorem pauli_y_matrix_star (a : Fin 2) :
    (pauliYProjectionMatrix a)ᴴ = pauliYProjectionMatrix a := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_matrix_orthogonal` (proof elided · prova elidida)

```lean
theorem pauli_y_matrix_orthogonal {a b : Fin 2} (h : a ≠ b) :
    pauliYProjectionMatrix a * pauliYProjectionMatrix b = 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_matrix_sum` (proof elided · prova elidida)

```lean
theorem pauli_y_matrix_sum :
    ∑ a : Fin 2, pauliYProjectionMatrix a = 1 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_matrix_commutator` (proof elided · prova elidida)

```lean
theorem pauli_y_matrix_commutator (a : Fin 2) :
    Complex.I • (pauliYProjectionMatrix a * pauliXMatrix -
      pauliXMatrix * pauliYProjectionMatrix a) =
        (signOutcome a : ℂ) • pauliZMatrix := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_formula` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_formula (P : SiteProfile) (n : ℕ) (a : Fin 2) :
    pauliYProjection P n a =
      (1 / 2 : ℂ) • (1 + (signOutcome a : ℂ) • sitePauliY P n) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_isStarProjection` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_isStarProjection (P : SiteProfile) (n : ℕ) (a : Fin 2) :
    IsStarProjection (pauliYProjection P n a) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_mem_factor` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_mem_factor (P : SiteProfile) (n : ℕ) (a : Fin 2) :
    pauliYProjection P n a ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_orthogonal` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_orthogonal (P : SiteProfile) (n : ℕ)
    {a b : Fin 2} (h : a ≠ b) :
    pauliYProjection P n a * pauliYProjection P n b = 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_sum` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_sum (P : SiteProfile) (n : ℕ) :
    ∑ a : Fin 2, pauliYProjection P n a = 1 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_state` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_state (P : SiteProfile) (n : ℕ) (a : Fin 2) :
    omegaState P (pauliYProjection P n a) = (1 / 2 : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_commute` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_commute (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (a b : Fin 2) :
    Commute (pauliYProjection P n a) (pauliYProjection P m b) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_x_commute` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_x_commute (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (a : Fin 2) : Commute (pauliYProjection P n a) (sitePauliX P m) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_commutator` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_commutator (P : SiteProfile) (n : ℕ) (a : Fin 2) :
    Complex.I • (pauliYProjection P n a * sitePauliX P n -
      sitePauliX P n * pauliYProjection P n a) =
        (signOutcome a : ℂ) • sitePauliZ P n := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_projection_response` (proof elided · prova elidida)

```lean
theorem pauli_y_projection_response (P : SiteProfile) (n : ℕ) (a : Fin 2) :
    Complex.I * omegaState P (pauliYProjection P n a * sitePauliX P n -
      sitePauliX P n * pauliYProjection P n a) =
        ((signOutcome a * (2 * P.w n - 1) : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_effect_isStarProjection` (proof elided · prova elidida)

```lean
theorem pauli_joint_effect_isStarProjection (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) : IsStarProjection (pauliJointEffect P n m z) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_effect_mem_factor` (proof elided · prova elidida)

```lean
theorem pauli_joint_effect_mem_factor (P : SiteProfile) (n m : ℕ)
    (z : Fin 2 × Fin 2) : pauliJointEffect P n m z ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_effect_positive` (proof elided · prova elidida)

```lean
theorem pauli_joint_effect_positive (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) : (pauliJointEffect P n m z).IsPositive := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_effect_swap` (proof elided · prova elidida)

```lean
theorem pauli_joint_effect_swap (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) : pauliJointEffect P n m z = pauliJointEffect P m n (z.2, z.1) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_effect_product` (proof elided · prova elidida)

```lean
theorem pauli_joint_effect_product (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z w : Fin 2 × Fin 2) :
    pauliJointEffect P n m z * pauliJointEffect P n m w =
      (pauliYProjection P n z.1 * pauliYProjection P n w.1) *
        (pauliYProjection P m z.2 * pauliYProjection P m w.2) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_effect_orthogonal` (proof elided · prova elidida)

```lean
theorem pauli_joint_effect_orthogonal (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    {z w : Fin 2 × Fin 2} (hzw : z ≠ w) :
    pauliJointEffect P n m z * pauliJointEffect P n m w = 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_effect_sum` (proof elided · prova elidida)

```lean
theorem pauli_joint_effect_sum (P : SiteProfile) (n m : ℕ) :
    ∑ z : Fin 2 × Fin 2, pauliJointEffect P n m z = 1 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_effect_state` (proof elided · prova elidida)

```lean
theorem pauli_joint_effect_state (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) : omegaState P (pauliJointEffect P n m z) = (1 / 4 : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.star_projection_inner_norm_sq` (proof elided · prova elidida)

```lean
theorem star_projection_inner_norm_sq (P : SiteProfile)
    (E : TowerHilbert P →L[ℂ] TowerHilbert P) (hE : IsStarProjection E)
    (v : TowerHilbert P) :
    inner ℂ v (E v) = ((‖E v‖ ^ 2 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_expectation_norm_sq` (proof elided · prova elidida)

```lean
theorem pauli_expectation_norm_sq (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) (s t : ℝ) :
    orbitExpectation P (sitePauliX P n) (sitePauliX P m) (pauliJointEffect P n m z) s t =
      ((‖pauliJointEffect P n m z
        (operatorOrbit P (sitePauliX P n) (sitePauliX P m) s t (hOmega P))‖ ^ 2 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_norm_sq` (proof elided · prova elidida)

```lean
theorem pauli_probability_norm_sq (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) (s t : ℝ) :
    pauliProbability P n m z s t =
      ‖pauliJointEffect P n m z
        (operatorOrbit P (sitePauliX P n) (sitePauliX P m) s t (hOmega P))‖ ^ 2 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_real` (proof elided · prova elidida)

```lean
theorem pauli_probability_real (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) (s t : ℝ) :
    orbitExpectation P (sitePauliX P n) (sitePauliX P m) (pauliJointEffect P n m z) s t =
      (pauliProbability P n m z s t : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_nonnegative` (proof elided · prova elidida)

```lean
theorem pauli_probability_nonnegative (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) (s t : ℝ) : 0 ≤ pauliProbability P n m z s t := …
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_sum` (proof elided · prova elidida)

```lean
theorem pauli_probability_sum (P : SiteProfile) {n m : ℕ} (_h : n ≠ m) (s t : ℝ) :
    ∑ z : Fin 2 × Fin 2, pauliProbability P n m z s t = 1 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_origin` (proof elided · prova elidida)

```lean
theorem pauli_probability_origin (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) : pauliProbability P n m z 0 0 = 1 / 4 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_origin_pos` (proof elided · prova elidida)

```lean
theorem pauli_probability_origin_pos (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) : 0 < pauliProbability P n m z 0 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_first_commutator` (proof elided · prova elidida)

```lean
theorem pauli_joint_first_commutator (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) :
    pauliJointEffect P n m z * sitePauliX P n -
      sitePauliX P n * pauliJointEffect P n m z =
        (pauliYProjection P n z.1 * sitePauliX P n -
          sitePauliX P n * pauliYProjection P n z.1) * pauliYProjection P m z.2 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_first_response` (proof elided · prova elidida)

```lean
theorem pauli_joint_first_response (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) :
    Complex.I * omegaState P (pauliJointEffect P n m z * sitePauliX P n -
      sitePauliX P n * pauliJointEffect P n m z) =
        ((signOutcome z.1 * (2 * P.w n - 1) / 2 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_joint_second_response` (proof elided · prova elidida)

```lean
theorem pauli_joint_second_response (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) :
    Complex.I * omegaState P (pauliJointEffect P n m z * sitePauliX P m -
      sitePauliX P m * pauliJointEffect P n m z) =
        ((signOutcome z.2 * (2 * P.w m - 1) / 2 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_first_derivative` (proof elided · prova elidida)

```lean
theorem pauli_probability_first_derivative (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) :
    HasDerivAt (fun s : ℝ => pauliProbability P n m z s 0)
      (signOutcome z.1 * (2 * P.w n - 1) / 2) 0 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_probability_second_derivative` (proof elided · prova elidida)

```lean
theorem pauli_probability_second_derivative (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (z : Fin 2 × Fin 2) :
    HasDerivAt (fun t : ℝ => pauliProbability P n m z 0 t)
      (signOutcome z.2 * (2 * P.w m - 1) / 2) 0 := …
```

### `TGLExt.PhaseFrequencySeparation` · v330 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PhaseFrequencySeparation.lean)

**theorem** `ChatgptAudit.Commutation032.phase_frequency_separation` (proof elided · prova elidida)

```lean
theorem phase_frequency_separation (a b : ℝ) (c : ℂ) (hc : c≠0)
    (h : ∀ s : ℝ,
      Complex.exp ((s : ℂ)*Complex.I*(a : ℂ))*c=
      Complex.exp ((s : ℂ)*Complex.I*(b : ℂ))*c) :
    a=b := …
```

**theorem** `ChatgptAudit.Commutation032.modular_phase_exponential` (proof elided · prova elidida)

```lean
theorem modular_phase_exponential (s a : ℝ) :
    modularPhase s a=Complex.exp ((s : ℂ)*Complex.I*(a : ℂ)) := …
```

**theorem** `ChatgptAudit.Commutation032.modular_phase_frequency_separation` (proof elided · prova elidida)

```lean
theorem modular_phase_frequency_separation (a b : ℝ) (c : ℂ) (hc : c≠0)
    (h : ∀ s : ℝ, modularPhase s a*c=modularPhase s b*c) :
    a=b := …
```

**theorem** `ChatgptAudit.Commutation032.phase_frequency_zero_or_equal` (proof elided · prova elidida)

```lean
theorem phase_frequency_zero_or_equal (a b : ℝ) (c : ℂ)
    (h : ∀ s : ℝ,
      Complex.exp ((s : ℂ)*Complex.I*(a : ℂ))*c=
      Complex.exp ((s : ℂ)*Complex.I*(b : ℂ))*c) :
    c=0 ∨ a=b := …
```

**theorem** `ChatgptAudit.Commutation032.modular_phase_frequency_zero_or_equal` (proof elided · prova elidida)

```lean
theorem modular_phase_frequency_zero_or_equal (a b : ℝ) (c : ℂ)
    (h : ∀ s : ℝ, modularPhase s a*c=modularPhase s b*c) :
    c=0 ∨ a=b := …
```

**theorem** `ChatgptAudit.Commutation032.modular_phase_frequency_iff` (proof elided · prova elidida)

```lean
theorem modular_phase_frequency_iff (a b : ℝ) (c : ℂ) :
    (∀ s : ℝ, modularPhase s a*c=modularPhase s b*c) ↔ c=0 ∨ a=b := …
```

### `TGLExt.QuarticClockTransport` · v330 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QuarticClockTransport.lean)

**def** `ChatgptAudit.Quartic037.cubicClock`

```lean
def cubicClock (lam t : ℝ) : ℝ := t + lam * t^3
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_zero` (proof elided · prova elidida)

```lean
theorem cubic_clock_zero (lam : ℝ) : cubicClock lam 0 = 0 := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_factor` (proof elided · prova elidida)

```lean
theorem cubic_clock_factor (lam t : ℝ) :
    cubicClock lam t = t * (1 + lam * t^2) := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_hasDerivAt_zero` (proof elided · prova elidida)

```lean
theorem cubic_clock_hasDerivAt_zero (lam : ℝ) :
    HasDerivAt (cubicClock lam) 1 0 := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_factor_tendsto` (proof elided · prova elidida)

```lean
theorem cubic_clock_factor_tendsto (lam : ℝ) :
    Tendsto (fun t : ℝ => 1 + lam * t^2) (𝓝 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_factor_positive` (proof elided · prova elidida)

```lean
theorem cubic_clock_factor_positive (lam : ℝ) :
    ∀ᶠ t : ℝ in 𝓝 0, 0 < 1 + lam * t^2 := …
```

**theorem** `ChatgptAudit.Quartic037.punctured_time_nonzero` (proof elided · prova elidida)

```lean
theorem punctured_time_nonzero : ∀ᶠ t : ℝ in 𝓝[≠] 0, t ≠ 0 := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_nonzero` (proof elided · prova elidida)

```lean
theorem cubic_clock_nonzero (lam : ℝ) :
    ∀ᶠ t : ℝ in 𝓝[≠] 0, cubicClock lam t ≠ 0 := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_preserves_negative` (proof elided · prova elidida)

```lean
theorem cubic_clock_preserves_negative (lam : ℝ) :
    ∀ᶠ t : ℝ in 𝓝 0, t < 0 → cubicClock lam t < 0 := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_tendsto_zero` (proof elided · prova elidida)

```lean
theorem cubic_clock_tendsto_zero (lam : ℝ) :
    Tendsto (cubicClock lam) (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_tendsto_punctured` (proof elided · prova elidida)

```lean
theorem cubic_clock_tendsto_punctured (lam : ℝ) :
    Tendsto (cubicClock lam) (𝓝[≠] 0) (𝓝[≠] 0) := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_fourth_ratio` (proof elided · prova elidida)

```lean
theorem cubic_clock_fourth_ratio (lam t : ℝ) (ht : t ≠ 0) :
    (cubicClock lam t)^4 / t^4 = (1 + lam*t^2)^4 := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_quadratic_correction` (proof elided · prova elidida)

```lean
theorem cubic_clock_quadratic_correction (lam t : ℝ) (ht : t ≠ 0) :
    ((cubicClock lam t)^2 - t^2) / t^4 = 2*lam + lam^2*t^2 := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_fourth_ratio_limit` (proof elided · prova elidida)

```lean
theorem cubic_clock_fourth_ratio_limit (lam : ℝ) :
    Tendsto (fun t : ℝ => (cubicClock lam t)^4 / t^4) (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Quartic037.cubic_clock_quadratic_correction_limit` (proof elided · prova elidida)

```lean
theorem cubic_clock_quadratic_correction_limit (lam : ℝ) :
    Tendsto (fun t : ℝ => ((cubicClock lam t)^2-t^2)/t^4)
      (𝓝[≠] 0) (𝓝 (2*lam)) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_remainder_clock_transport` (proof elided · prova elidida)

```lean
theorem quartic_remainder_clock_transport (f : ℝ → ℝ) (a C lam : ℝ)
    (hf : Tendsto (fun t : ℝ => (f t-a*t^2)/t^4) (𝓝[≠] 0) (𝓝 C)) :
    Tendsto (fun t : ℝ => (f (cubicClock lam t)-a*t^2)/t^4)
      (𝓝[≠] 0) (𝓝 (C+2*a*lam)) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_coefficient_clock_invariant` (proof elided · prova elidida)

```lean
theorem quartic_coefficient_clock_invariant (f : ℝ → ℝ) (C lam : ℝ)
    (hf : Tendsto (fun t : ℝ => f t/t^4) (𝓝[≠] 0) (𝓝 C)) :
    Tendsto (fun t : ℝ => f (cubicClock lam t)/t^4) (𝓝[≠] 0) (𝓝 C) := …
```

**theorem** `ChatgptAudit.Quartic037.common_clock_preserves_quartic_defect` (proof elided · prova elidida)

```lean
theorem common_clock_preserves_quartic_defect (f g : ℝ → ℝ) (C lam : ℝ)
    (h : Tendsto (fun t : ℝ => (f t-g t)/t^4) (𝓝[≠] 0) (𝓝 C)) :
    Tendsto (fun t : ℝ => (f (cubicClock lam t)-g (cubicClock lam t))/t^4)
      (𝓝[≠] 0) (𝓝 C) := …
```

### `TGLExt.QuarticMatchingClockControls` · v330 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QuarticMatchingClockControls.lean)

**theorem** `ChatgptAudit.Quartic037.likelihood_reading_quartic_limit` (proof elided · prova elidida)

> The new quartic coefficient reads the same L already constructed in 030.

```lean
theorem likelihood_reading_quartic_limit (b : SummableAmplitude) :
    Tendsto (fun t : ℝ =>
      (amplitudeState b t (ChatgptAudit.Cocycle030.likelihoodGenerator b t)).re / t^4)
      (𝓝[≠] 0) (𝓝 ((9/4) * amplitudeSquareMass b)) := …
```

**def** `ChatgptAudit.Quartic037.retimedQuarticStateAreaDefect`

> A change of the state parameter, with the optical parameter held fixed.

```lean
def retimedQuarticStateAreaDefect (b : SummableAmplitude) (eta s lam t : ℝ) : ℝ :=
  amplitudeEntropyIncrement b (cubicClock lam t) -
    eta * (geometricJacobiArea
      (quarticMatchedRicci b eta / 2 + s) (quarticMatchedRicci b eta / 2 - s) t - 1)
```

**def** `ChatgptAudit.Quartic037.cancellingStateClock`

```lean
def cancellingStateClock (b : SummableAmplitude) (eta s : ℝ) : ℝ :=
  quarticMatchingCoefficient b eta s / (2 * Real.log 2 * amplitudeMass b)
```

**theorem** `ChatgptAudit.Quartic037.retimed_entropy_quartic_limit` (proof elided · prova elidida)

```lean
theorem retimed_entropy_quartic_limit (b : SummableAmplitude) (lam : ℝ) :
    Tendsto (fun t : ℝ => (amplitudeEntropyIncrement b (cubicClock lam t) +
        Real.log 2 * amplitudeMass b * t^2) / t^4)
      (𝓝[≠] 0)
      (𝓝 (entropyQuarticCoefficient b - 2 * lam * Real.log 2 * amplitudeMass b)) := …
```

**theorem** `ChatgptAudit.Quartic037.retimed_quartic_defect_identity` (proof elided · prova elidida)

```lean
theorem retimed_quartic_defect_identity (b : SummableAmplitude) (eta s lam t : ℝ)
    (heta : eta ≠ 0) :
    (amplitudeEntropyIncrement b (cubicClock lam t) +
        Real.log 2 * amplitudeMass b * t^2) / t^4 -
      eta * ((geometricJacobiArea
        (quarticMatchedRicci b eta / 2 + s) (quarticMatchedRicci b eta / 2 - s) t -
          1 + quarticMatchedRicci b eta * t^2 / 2) / t^4) =
      retimedQuarticStateAreaDefect b eta s lam t / t^4 := …
```

**theorem** `ChatgptAudit.Quartic037.retimed_quartic_state_area_defect_limit` (proof elided · prova elidida)

```lean
theorem retimed_quartic_state_area_defect_limit (b : SummableAmplitude) (eta s lam : ℝ)
    (heta : eta ≠ 0) (hs : |s| < quarticMatchedRicci b eta / 2) :
    Tendsto (fun t : ℝ => retimedQuarticStateAreaDefect b eta s lam t / t^4)
      (𝓝[≠] 0)
      (𝓝 (quarticMatchingCoefficient b eta s -
        2 * lam * Real.log 2 * amplitudeMass b)) := …
```

**theorem** `ChatgptAudit.Quartic037.cancelling_state_clock_identity` (proof elided · prova elidida)

```lean
theorem cancelling_state_clock_identity (b : SummableAmplitude) (eta s : ℝ)
    (hB : 0 < amplitudeMass b) :
    quarticMatchingCoefficient b eta s -
      2 * cancellingStateClock b eta s * Real.log 2 * amplitudeMass b = 0 := …
```

**theorem** `ChatgptAudit.Quartic037.retimed_quartic_matching` (proof elided · prova elidida)

> This is a mathematical control of the still unselected relative clock.
>     It is not a derivation of the physical relation between state and beam time.

```lean
theorem retimed_quartic_matching (b : SummableAmplitude) (eta s : ℝ)
    (heta : eta ≠ 0) (hB : 0 < amplitudeMass b)
    (hs : |s| < quarticMatchedRicci b eta / 2) :
    Tendsto
      (fun t : ℝ => retimedQuarticStateAreaDefect b eta s
        (cancellingStateClock b eta s) t / t^4)
      (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Quartic037.cancelling_clock_same_initial_calibration` (proof elided · prova elidida)

```lean
theorem cancelling_clock_same_initial_calibration (b : SummableAmplitude) (eta s : ℝ) :
    cubicClock (cancellingStateClock b eta s) 0 = 0 ∧
      HasDerivAt (cubicClock (cancellingStateClock b eta s)) 1 0 := …
```

**theorem** `ChatgptAudit.Quartic037.common_state_area_clock_limit` (proof elided · prova elidida)

```lean
theorem common_state_area_clock_limit (b : SummableAmplitude) (eta s lam : ℝ)
    (heta : eta ≠ 0) (hs : |s| < quarticMatchedRicci b eta / 2) :
    Tendsto (fun t : ℝ => quarticStateAreaDefect b eta s (cubicClock lam t) / t^4)
      (𝓝[≠] 0) (𝓝 (quarticMatchingCoefficient b eta s)) := …
```

**theorem** `ChatgptAudit.Quartic037.common_clock_small_amplitude_no_go` (proof elided · prova elidida)

```lean
theorem common_clock_small_amplitude_no_go (b : SummableAmplitude) (eta s lam : ℝ)
    (heta : 0 < eta) (hB : 0 < amplitudeMass b) (hsmall : amplitudeMass b ≤ eta)
    (hs : |s| < quarticMatchedRicci b eta / 2) :
    ¬ Tendsto (fun t : ℝ => quarticStateAreaDefect b eta s (cubicClock lam t) / t^4)
      (𝓝[≠] 0) (𝓝 0) := …
```

**def** `ChatgptAudit.Quartic037.smallSingleAmplitude`

> A nonzero, finitely supported member of the already defined global-state family.

```lean
def smallSingleAmplitude (eta : ℝ) (heta : 0 < eta) : SummableAmplitude where
  value n := if n = 0 then min (1/24) (eta/2) else 0
  nonnegative n := by
    split_ifs
    · exact le_of_lt (lt_min_iff.mpr ⟨by norm_num, by positivity⟩)
    · exact le_rfl
  bound n := by
    split_ifs
    · exact (min_le_left _ _).trans (by norm_num)
    · norm_num
  summable := (hasSum_ite_eq (0 : ℕ) (min (1/24 : ℝ) (eta/2))).summable
```

**theorem** `ChatgptAudit.Quartic037.small_single_amplitude_mass` (proof elided · prova elidida)

```lean
theorem small_single_amplitude_mass (eta : ℝ) (heta : 0 < eta) :
    amplitudeMass (smallSingleAmplitude eta heta) = min (1/24) (eta/2) := …
```

**theorem** `ChatgptAudit.Quartic037.small_single_amplitude_square_mass` (proof elided · prova elidida)

```lean
theorem small_single_amplitude_square_mass (eta : ℝ) (heta : 0 < eta) :
    amplitudeSquareMass (smallSingleAmplitude eta heta) = (min (1/24) (eta/2))^2 := …
```

**theorem** `ChatgptAudit.Quartic037.small_single_amplitude_bounds` (proof elided · prova elidida)

```lean
theorem small_single_amplitude_bounds (eta : ℝ) (heta : 0 < eta) :
    0 < amplitudeMass (smallSingleAmplitude eta heta) ∧
      amplitudeMass (smallSingleAmplitude eta heta) ≤ eta := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_matched_ricci_positive` (proof elided · prova elidida)

```lean
theorem quartic_matched_ricci_positive (b : SummableAmplitude) (eta : ℝ)
    (heta : 0 < eta) (hB : 0 < amplitudeMass b) :
    0 < quarticMatchedRicci b eta := …
```

**theorem** `ChatgptAudit.Quartic037.nonvacuous_quartic_clock_control` (proof elided · prova elidida)

> Every positive area conversion admits an actual nonzero state and optical
>     screen for which fixed-clock quartic matching fails but a relative retiming
>     matches. This does not contradict the established quadratic matching.

```lean
theorem nonvacuous_quartic_clock_control (eta : ℝ) (heta : 0 < eta) :
    let b := …
```

### `TGLExt.RelativeEntropyClock` · v330 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeEntropyClock.lean)

**theorem** `ChatgptAudit.Clock040.primitive_cubic_limit` (proof elided · prova elidida)

> A cubic primitive limit from an actual derivative on the negative half-neighbourhood.

```lean
theorem primitive_cubic_limit (flux primitive : ℝ → ℝ) (coefficient : ℝ)
    (hderiv : ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt primitive (flux t) t)
    (hcontinuous : ContinuousAt primitive 0) (hzero : primitive 0 = 0)
    (hflux : Tendsto (fun t => flux t / t^2) (𝓝[<] 0) (𝓝 coefficient)) :
    Tendsto (fun t => primitive t / t^3) (𝓝[<] 0) (𝓝 (coefficient / 3)) := …
```

**def** `ChatgptAudit.Clock040.binaryEntropySlope`

```lean
def binaryEntropySlope (k y : ℝ) : ℝ :=
  k*(Real.log (1/3+k*y)-Real.log (1/3)) -
    k*(Real.log (1-(1/3+k*y))-Real.log (1-(1/3)))
```

**def** `ChatgptAudit.Clock040.binaryEntropyCurvature`

```lean
def binaryEntropyCurvature (k y : ℝ) : ℝ :=
  k^2/(1/3+k*y)+k^2/(1-(1/3+k*y))
```

**theorem** `ChatgptAudit.Clock040.binary_entropy_slope_zero` (proof elided · prova elidida)

```lean
theorem binary_entropy_slope_zero (k : ℝ) : binaryEntropySlope k 0 = 0 := …
```

**theorem** `ChatgptAudit.Clock040.binary_entropy_curvature_zero` (proof elided · prova elidida)

```lean
theorem binary_entropy_curvature_zero (k : ℝ) :
    binaryEntropyCurvature k 0 = (9/2)*k^2 := …
```

**theorem** `ChatgptAudit.Clock040.binary_entropy_curvature_derivative_zero` (proof elided · prova elidida)

```lean
theorem binary_entropy_curvature_derivative_zero (k : ℝ) :
    HasDerivAt (binaryEntropyCurvature k) (-(27/4)*k^3) 0 := …
```

**theorem** `ChatgptAudit.Clock040.binary_entropy_positive_near` (proof elided · prova elidida)

```lean
theorem binary_entropy_positive_near (k : ℝ) :
    ∀ᶠ y in 𝓝 (0:ℝ), 0 < 1/3+k*y ∧ 0 < 1-(1/3+k*y) := …
```

**theorem** `ChatgptAudit.Clock040.binary_entropy_slope_derivative` (proof elided · prova elidida)

```lean
theorem binary_entropy_slope_derivative (k y : ℝ)
    (hp : 1/3+k*y ≠ 0) (hq : 1-(1/3+k*y) ≠ 0) :
    HasDerivAt (binaryEntropySlope k) (binaryEntropyCurvature k y) y := …
```

**theorem** `ChatgptAudit.Clock040.binary_entropy_actual_derivative` (proof elided · prova elidida)

```lean
theorem binary_entropy_actual_derivative (k : ℝ) :
    ∀ᶠ y in 𝓝[<] (0:ℝ),
      HasDerivAt
        (fun z => diagonalRelativeEntropy (siteW (1/3+k*z)) (siteW (1/3)))
        (binaryEntropySlope k y) y := …
```

**theorem** `ChatgptAudit.Clock040.binary_entropy_slope_quadratic_limit` (proof elided · prova elidida)

```lean
theorem binary_entropy_slope_quadratic_limit (k : ℝ) :
    Tendsto (fun y => (binaryEntropySlope k y-(9/2)*k^2*y)/y^2)
      (𝓝[<] 0) (𝓝 (-(27/8)*k^3)) := …
```

**theorem** `ChatgptAudit.Clock040.binary_entropy_cubic_limit` (proof elided · prova elidida)

```lean
theorem binary_entropy_cubic_limit (k : ℝ) :
    Tendsto (fun y => (diagonalRelativeEntropy (siteW (1/3+k*y)) (siteW (1/3)) -
        (9/4)*k^2*y^2)/y^3)
      (𝓝[<] 0) (𝓝 (-(9/8)*k^3)) := …
```

**theorem** `ChatgptAudit.Clock040.regular_parameter_square_sixth_limit` (proof elided · prova elidida)

```lean
theorem regular_parameter_square_sixth_limit :
    Tendsto (fun t : ℝ => (regularParameter t ^ 2 - t^4)/t^6)
      (𝓝[≠] 0) (𝓝 (-2)) := …
```

**theorem** `ChatgptAudit.Clock040.binary_relative_sixth_limit` (proof elided · prova elidida)

> Sixth order of the actual existing one-site relative entropy.

```lean
theorem binary_relative_sixth_limit (k : ℝ) :
    Tendsto (fun t : ℝ => (binaryRelativeAt k t-(9/4)*k^2*t^4)/t^6)
      (𝓝[≠] 0) (𝓝 (-(9/2)*k^2+(9/8)*k^3)) := …
```

**def** `ChatgptAudit.Clock040.entropyClockRatio`

> The normalized relative entropy, extended by the field convention at zero.

```lean
def entropyClockRatio (k t : ℝ) : ℝ :=
  binaryRelativeAt k t / ((9/4)*k^2*t^4)
```

**def** `ChatgptAudit.Clock040.entropyReadClock`

> An oriented fourth-root reading; orientation and normalization are explicit.

```lean
def entropyReadClock (k t : ℝ) : ℝ :=
  t * Real.sqrt (Real.sqrt (entropyClockRatio k t))
```

**theorem** `ChatgptAudit.Clock040.entropy_read_clock_zero` (proof elided · prova elidida)

```lean
theorem entropy_read_clock_zero (k : ℝ) : entropyReadClock k 0 = 0 := …
```

**theorem** `ChatgptAudit.Clock040.entropy_clock_ratio_limit` (proof elided · prova elidida)

```lean
theorem entropy_clock_ratio_limit (k : ℝ) (hk : k ≠ 0) :
    Tendsto (entropyClockRatio k) (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Clock040.entropy_clock_ratio_correction` (proof elided · prova elidida)

```lean
theorem entropy_clock_ratio_correction (k : ℝ) (hk : k ≠ 0) :
    Tendsto (fun t => (entropyClockRatio k t-1)/t^2)
      (𝓝[≠] 0) (𝓝 (-2+k/2)) := …
```

**theorem** `ChatgptAudit.Clock040.entropy_clock_root_limit` (proof elided · prova elidida)

```lean
theorem entropy_clock_root_limit (k : ℝ) (hk : k ≠ 0) :
    Tendsto (fun t => Real.sqrt (Real.sqrt (entropyClockRatio k t)))
      (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Clock040.fourth_root_correction_identity` (proof elided · prova elidida)

> A real fourth-root correction, with the nonnegative branch displayed.

```lean
theorem fourth_root_correction_identity (r t : ℝ) (hr : 0 ≤ r) (ht : t ≠ 0) :
    (t*Real.sqrt (Real.sqrt r)-t)/t^3 =
      ((r-1)/t^2) /
        ((Real.sqrt (Real.sqrt r))^3 + (Real.sqrt (Real.sqrt r))^2 +
          Real.sqrt (Real.sqrt r) + 1) := …
```

**theorem** `ChatgptAudit.Clock040.entropy_read_clock_cubic_limit` (proof elided · prova elidida)

> The cubic coefficient of the actual entropy reading, before inversion.

```lean
theorem entropy_read_clock_cubic_limit (k : ℝ) (hk : k ≠ 0) :
    Tendsto (fun t => (entropyReadClock k t-t)/t^3)
      (𝓝[≠] 0) (𝓝 (-(1/2)+k/8)) := …
```

**theorem** `ChatgptAudit.Clock040.entropy_read_clock_ratio_limit` (proof elided · prova elidida)

```lean
theorem entropy_read_clock_ratio_limit (k : ℝ) (hk : k ≠ 0) :
    Tendsto (fun t => entropyReadClock k t/t) (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Clock040.entropy_read_clock_fourth_power` (proof elided · prova elidida)

> At nonzero time the fourth power is exactly the existing relative entropy.

```lean
theorem entropy_read_clock_fourth_power (k t : ℝ)
    (hk : 0 < k) (hb : k ≤ 1/12) (ht : t ≠ 0) :
    ((9/4)*k^2) * (entropyReadClock k t)^4 = binaryRelativeAt k t := …
```

