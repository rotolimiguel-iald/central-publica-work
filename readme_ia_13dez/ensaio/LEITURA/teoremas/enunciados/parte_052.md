<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 52 of 138 · parte 52 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_051.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_053.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V350DualResolvent` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualResolvent.lean)

**theorem** `TGLV350.Regular.normalizedDualCut_mono_radius` (proof elided · prova elidida)

```lean
theorem normalizedDualCut_mono_radius {R S : ℝ} (hR : 0 ≤ R) (hRS : R ≤ S)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    normalizedDualCut R A ≤ normalizedDualCut S A := …
```

**theorem** `TGLV350.Regular.normalizedDualCut_quadratic` (proof elided · prova elidida)

```lean
theorem normalizedDualCut_quadratic (R : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    (inner ℂ v (normalizedDualCut R A v)).re =
      dualHaarFactor * (inner ℂ v (dualWeightCut R A v)).re := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_eq_iSup_normalized_cuts` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_eq_iSup_normalized_cuts
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v : RegularHilbert H) :
    dualQuadraticIntegral A v = ⨆ n : ℕ,
      ENNReal.ofReal (inner ℂ v (normalizedDualCut (n : ℝ) A v)).re := …
```

**def** `TGLV350.Regular.dualCutResolvent`

> Actual normalized dual cuts, not an arbitrary increasing surrogate.

```lean
def dualCutResolvent (n : ℕ) (A : RegularHilbert H →L[ℂ] RegularHilbert H) :=
  positiveResolvent (normalizedDualCut (n : ℝ) A)
```

**theorem** `TGLV350.Regular.dualCutResolvent_antitone` (proof elided · prova elidida)

```lean
theorem dualCutResolvent_antitone
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    Antitone (fun n => dualCutResolvent n A) := …
```

**theorem** `TGLV350.Regular.exists_dualResolvent_limit` (proof elided · prova elidida)

```lean
theorem exists_dualResolvent_limit (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P)) (hmem : A ∈ regularCoreAlgebra P)
    (hA : 0 ≤ A) :
    ∃ R : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P),
      R ∈ regularCoreAlgebra P ∧ 0 ≤ R ∧ R ≤ 1 ∧
      (∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) ∧
      IsGLB (Set.range (fun n => dualCutResolvent n A)) R := …
```

**theorem** `TGLV350.Regular.positiveResolvent_energy_bound` (proof elided · prova elidida)

> A uniform energy bound, derived from (I+C)r=v and Cauchy--Schwarz.
> The constant is independent of the cutoff norm.

```lean
theorem positiveResolvent_energy_bound (C : H →L[ℂ] H) (hC : 0 ≤ C) (v : H) :
    (inner ℂ (positiveResolvent C v) (C (positiveResolvent C v))).re ≤ ‖v‖^2 / 4 := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_energy_bound` (proof elided · prova elidida)

> The strong limit has range in the finite domain of the actual dual form.
> This is a connection to q_A, not yet the spectral representation theorem.

```lean
theorem dualResolvent_limit_energy_bound
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (v : RegularHilbert H) :
    dualQuadraticIntegral A (R v) ≤ ENNReal.ofReal (‖v‖^2 / 4) := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_range_finite` (proof elided · prova elidida)

```lean
theorem dualResolvent_limit_range_finite
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (v : RegularHilbert H) : R v ∈ (dualClosedPositiveForm A hA).finiteDomain := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_one_eq_zero` (proof elided · prova elidida)

> The limit for the unit is zero. Invertibility of every finite resolvent does
> not imply invertibility of its strong limit; the infinite part is retained.

```lean
theorem dualResolvent_limit_one_eq_zero (R : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n 1 v) atTop (𝓝 (R v))) : R = 0 := …
```

**theorem** `TGLV350.Regular.dualCutResolvent_zero` (proof elided · prova elidida)

```lean
theorem dualCutResolvent_zero (n : ℕ) :
    dualCutResolvent n (0 : RegularHilbert H →L[ℂ] RegularHilbert H) = 1 := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_zero_eq_one` (proof elided · prova elidida)

> The opposite endpoint retains the entire Hilbert space.

```lean
theorem dualResolvent_limit_zero_eq_one (R : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n 0 v) atTop (𝓝 (R v))) : R = 1 := …
```

### `TGLExt.V350DualResolventFixed` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualResolventFixed.lean)

**theorem** `TGLV350.Regular.ClosedPositiveForm.minimizer_transport` (proof elided · prova elidida)

```lean
theorem ClosedPositiveForm.minimizer_transport (Q : ClosedPositiveForm H)
    (e : H ≃ₗᵢ[ℂ] H) (hQ : ∀ w : H, Q.value (e w) = Q.value w)
    (v r : H)
    (hr : ∀ w : H, ENNReal.ofReal (‖r-v‖^2) + Q.value r ≤
      ENNReal.ofReal (‖w-v‖^2) + Q.value w) (w : H) :
    ENNReal.ofReal (‖e r-e v‖^2) + Q.value (e r) ≤
      ENNReal.ofReal (‖w-e v‖^2) + Q.value w := …
```

**theorem** `TGLV350.Regular.ClosedPositiveForm.resolvent_equivariant` (proof elided · prova elidida)

> Equivariance follows from uniqueness of the variational minimizer.
> Linearity of R is not needed in this abstract lemma.

```lean
theorem ClosedPositiveForm.resolvent_equivariant (Q : ClosedPositiveForm H)
    (R : H → H) (e : H ≃ₗᵢ[ℂ] H)
    (hQ : ∀ w : H, Q.value (e w) = Q.value w)
    (hmin : ∀ v w : H, ENNReal.ofReal (‖R v-v‖^2) + Q.value (R v) ≤
      ENNReal.ofReal (‖w-v‖^2) + Q.value w) (v : H) :
    R (e v) = e (R v) := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_commutes_character` (proof elided · prova elidida)

```lean
theorem dualResolvent_limit_commutes_character
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (s : ℝ) (v : RegularHilbert H) :
    R (characterMultiplier s v) = characterMultiplier s (R v) := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_dual_fixed` (proof elided · prova elidida)

```lean
theorem dualResolvent_limit_dual_fixed
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (s : ℝ) : dualAmbient s R = R := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_commutes_unitary_commutant` (proof elided · prova elidida)

```lean
theorem dualResolvent_limit_commutes_unitary_commutant
    (P : TGLExt.SiteProfile)
    (A R : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) (hpos : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (U : unitary (RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P)))
    (hU : ∀ B ∈ regularCoreAlgebra P, U.val * B = B * U.val)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) : R (U.val v) = U.val (R v) := …
```

**theorem** `TGLV350.Regular.exists_dualResolvent_fixed` (proof elided · prova elidida)

> The output resolvent is fixed by the full dual action. Identifying the
> entire fixed-point algebra with the original base is a separate obligation.

```lean
theorem exists_dualResolvent_fixed (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) (hpos : 0 ≤ A) :
    ∃ R : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P),
      R ∈ regularCoreAlgebra P ∧ 0 ≤ R ∧ R ≤ 1 ∧
      (∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) ∧
      (∀ s : ℝ, dualAmbient s R = R) := …
```

### `TGLExt.V350DualSemifiniteIdeal` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualSemifiniteIdeal.lean)

**def** `TGLV350.Regular.HasFiniteDualSquare`

> A single bound for all vectors: the output is a uniformly bounded
> quadratic form, not just finite on a chosen vector domain. Realization by
> a bounded operator in the fixed algebra is a separate obligation.

```lean
def HasFiniteDualSquare (A : RegularHilbert H →L[ℂ] RegularHilbert H) : Prop :=
  ∃ C : ℝ≥0, ∀ v, dualQuadraticIntegral (star A * A) v ≤
    (C : ℝ≥0∞) * ENNReal.ofReal (‖v‖ ^ 2)
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_left_square_le` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_left_square_le
    (B A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    dualQuadraticIntegral (star (B*A) * (B*A)) v ≤
      ENNReal.ofReal (‖B‖ ^ 2) * dualQuadraticIntegral (star A * A) v := …
```

**theorem** `TGLV350.Regular.HasFiniteDualSquare.zero` (proof elided · prova elidida)

```lean
theorem HasFiniteDualSquare.zero :
    HasFiniteDualSquare (0 : RegularHilbert H →L[ℂ] RegularHilbert H) := …
```

**theorem** `TGLV350.Regular.HasFiniteDualSquare.left_mul` (proof elided · prova elidida)

```lean
theorem HasFiniteDualSquare.left_mul
    (B A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : HasFiniteDualSquare A) :
    HasFiniteDualSquare (B*A) := …
```

**theorem** `TGLV350.Regular.dualSquare_add_le` (proof elided · prova elidida)

```lean
theorem dualSquare_add_le (A B : RegularHilbert H →L[ℂ] RegularHilbert H) :
    star (A+B) * (A+B) ≤ (2 : ℝ) • (star A * A + star B * B) := …
```

**theorem** `TGLV350.Regular.HasFiniteDualSquare.add` (proof elided · prova elidida)

```lean
theorem HasFiniteDualSquare.add
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : HasFiniteDualSquare A) (hB : HasFiniteDualSquare B) :
    HasFiniteDualSquare (A+B) := …
```

**theorem** `TGLV350.Regular.HasFiniteDualSquare.smul` (proof elided · prova elidida)

```lean
theorem HasFiniteDualSquare.smul (c : ℂ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : HasFiniteDualSquare A) :
    HasFiniteDualSquare (c • A) := …
```

**def** `TGLV350.Regular.finiteDualLeftIdeal`

> Linear finite-square domain inside the same regular core.

```lean
def finiteDualLeftIdeal (P : TGLExt.SiteProfile) :
    Submodule ℂ (regularCoreAlgebra P).toStarSubalgebra where
  carrier := {A | HasFiniteDualSquare A.val}
  zero_mem' := HasFiniteDualSquare.zero
  add_mem' := fun hA hB => HasFiniteDualSquare.add _ _ hA hB
  smul_mem' := fun c _ hA => HasFiniteDualSquare.smul c _ hA
```

**theorem** `TGLV350.Regular.finiteDualLeftIdeal_left_mul` (proof elided · prova elidida)

```lean
theorem finiteDualLeftIdeal_left_mul (P : TGLExt.SiteProfile)
    (B A : (regularCoreAlgebra P).toStarSubalgebra) (hA : A ∈ finiteDualLeftIdeal P) :
    B*A ∈ finiteDualLeftIdeal P := …
```

**theorem** `TGLV350.Regular.regularAverage_hasFiniteDualSquare` (proof elided · prova elidida)

```lean
theorem regularAverage_hasFiniteDualSquare (P : TGLExt.SiteProfile)
    (h : ℝ) (hh : 0 < h) : HasFiniteDualSquare (regularAverage P h) := …
```

**theorem** `TGLV350.Regular.finiteDualLeftIdeal_strong_approximation` (proof elided · prova elidida)

> Every core operator is approached strongly, from h>0, by elements of the
> finite-square left ideal. This is the density part of semifiniteness for the
> constructed fixed-algebra form-valued weight; identifying that algebra with
> the original base algebra and constructing the scalar trace remain separate.

```lean
theorem finiteDualLeftIdeal_strong_approximation (P : TGLExt.SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → HasFiniteDualSquare (A.val * regularAverage P h)) ∧
    (∀ h : ℝ, A.val * regularAverage P h ∈ regularCoreAlgebra P) ∧
    (∀ v, Tendsto (fun h : ℝ => (A.val * regularAverage P h) v) (𝓝[>] 0) (𝓝 (A.val v))) := …
```

### `TGLExt.V350DualSquareRoot` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualSquareRoot.lean)

**def** `TGLV350.Regular.boundedPositiveSquareRoot`

> Elaborate CFC using only the generic complex Hilbert structure, as in
> resolventSquareRoot, before specializing to the concrete Lp support.

```lean
def boundedPositiveSquareRoot (B : H →L[ℂ] H) : H →L[ℂ] H := CFC.sqrt B
```

**theorem** `TGLV350.Regular.boundedPositiveSquareRoot_sq` (proof elided · prova elidida)

```lean
theorem boundedPositiveSquareRoot_sq (B : H →L[ℂ] H) (hB : 0 ≤ B) :
    boundedPositiveSquareRoot B * boundedPositiveSquareRoot B = B := …
```

**def** `TGLV350.Regular.dualSupportSquareRoot`

```lean
def dualSupportSquareRoot
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    dualFormSupport A hA →ₗ.[ℂ] dualFormSupport A hA :=
  resolventSquareRoot (dualSupportResolvent A R hA hlim)
    (dualSupportResolvent_nonneg A R hA hR hlim)
    (dualSupportResolvent_injective A R hA hR hlim)
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_domain` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_domain
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    (dualSupportSquareRoot A R hA hR hlim).domain =
      (boundedPositiveSquareRoot (dualSupportResolvent A R hA hlim)).range := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_closed` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_closed
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    (dualSupportSquareRoot A R hA hR hlim).IsClosed := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_dense` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_dense
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    Dense ((dualSupportSquareRoot A R hA hR hlim).domain : Set (dualFormSupport A hA)) := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_selfadjoint` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_selfadjoint
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    IsSelfAdjoint (dualSupportSquareRoot A R hA hR hlim) := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_positive` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_positive
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportSquareRoot A R hA hR hlim).domain) :
    0 ≤ (inner ℂ (x : dualFormSupport A hA) (dualSupportSquareRoot A R hA hR hlim x)).re := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_square` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_square
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    partialOperatorSquare (dualSupportSquareRoot A R hA hR hlim) =
      dualSupportOperator A R hA hR hlim := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_energy_on_operator_domain` (proof elided · prova elidida)

> Agreement with the original dual form on D(T). Extension to all D(S)
> and the converse inclusion of finite form domains are not asserted here.

```lean
theorem dualSupportSquareRoot_energy_on_operator_domain
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportOperator A R hA hR hlim).domain) :
    ∃ y : (dualSupportSquareRoot A R hA hR hlim).domain,
      (y : dualFormSupport A hA) = (x : dualFormSupport A hA) ∧
      dualQuadraticIntegral A (x : dualFormSupport A hA) =
        ENNReal.ofReal (‖dualSupportSquareRoot A R hA hR hlim y‖^2) := …
```

**theorem** `TGLV350.Regular.exists_dualSupportSquareRoot` (proof elided · prova elidida)

```lean
theorem exists_dualSupportSquareRoot (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (hmem : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A) :
    ∃ R : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P),
    ∃ T S : dualFormSupport A hA →ₗ.[ℂ] dualFormSupport A hA,
      R ∈ regularCoreAlgebra P ∧ 0 ≤ R ∧ R ≤ 1 ∧
      (∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) ∧
      T.IsClosed ∧ Dense (T.domain : Set (dualFormSupport A hA)) ∧ IsSelfAdjoint T ∧
      S.IsClosed ∧ Dense (S.domain : Set (dualFormSupport A hA)) ∧ IsSelfAdjoint S ∧
      (∀ x : S.domain, 0 ≤ (inner ℂ (x : dualFormSupport A hA) (S x)).re) ∧
      partialOperatorSquare S = T ∧
      (∀ x : T.domain, ∃ y : S.domain,
        (y : dualFormSupport A hA) = (x : dualFormSupport A hA) ∧
        dualQuadraticIntegral A (x : dualFormSupport A hA) = ENNReal.ofReal (‖S y‖^2)) ∧
      (∀ u : dualFormSupport A hA, ∃ x : T.domain,
        ((x : dualFormSupport A hA) : RegularHilbert (TGLExt.TowerHilbert P)) = R u ∧
        (x : dualFormSupport A hA) + T x = u) := …
```

### `TGLExt.V350DualSquareRootFormBound` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualSquareRootFormBound.lean)

**theorem** `TGLV350.Regular.lsc_le_continuous_of_dense` (proof elided · prova elidida)

> A continuous upper bound that holds on a dense set extends to a lower
> semicontinuous extended-valued function. No finitude is assumed.

```lean
theorem lsc_le_continuous_of_dense (f g : H → ℝ≥0∞)
    (hf : LowerSemicontinuous f) (hg : Continuous g) (D : Set H) (hd : Dense D)
    (hle : ∀ u ∈ D, f u ≤ g u) (u : H) : f u ≤ g u := …
```

**theorem** `TGLV350.Regular.bounded_graph_form_upper_bound` (proof elided · prova elidida)

> Density of Ran B in the parameter space is enough to approximate the
> whole graph (Bu,Cu) by points with parameter in Ran B.

```lean
theorem bounded_graph_form_upper_bound (f : H → ℝ≥0∞)
    (hf : LowerSemicontinuous f) (B C : H →L[ℂ] H) (hi : Function.Injective B)
    (hd : Dense (B.range : Set H))
    (he : ∀ v : H, f (B (B v)) = ENNReal.ofReal (‖C (B v)‖^2))
    (x : (boundedGraphOperator B C hi).domain) :
    f (x : H) ≤ ENNReal.ofReal (‖boundedGraphOperator B C hi x‖^2) := …
```

**theorem** `TGLV350.Regular.resolventSquareRoot_form_upper_bound` (proof elided · prova elidida)

```lean
theorem resolventSquareRoot_form_upper_bound
    (R : H →L[ℂ] H) (hR : 0 ≤ R) (hi : Function.Injective R)
    (f : H → ℝ≥0∞) (hf : LowerSemicontinuous f)
    (he : ∀ x : (resolventGraphOperator R hi).domain,
      ∃ y : (resolventSquareRoot R hR hi).domain,
        (y : H) = (x : H) ∧ f (x : H) =
          ENNReal.ofReal (‖resolventSquareRoot R hR hi y‖^2))
    (x : (resolventSquareRoot R hR hi).domain) :
    f (x : H) ≤ ENNReal.ofReal (‖resolventSquareRoot R hR hi x‖^2) := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_form_upper_bound` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_form_upper_bound
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportSquareRoot A R hA hR hlim).domain) :
    dualQuadraticIntegral A (x : dualFormSupport A hA) ≤
      ENNReal.ofReal (‖dualSupportSquareRoot A R hA hR hlim x‖^2) := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_domain_finite` (proof elided · prova elidida)

> First inclusion only: the converse and equality of energies are separate obligations.

```lean
theorem dualSupportSquareRoot_domain_finite
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportSquareRoot A R hA hR hlim).domain) :
    dualQuadraticIntegral A (x : dualFormSupport A hA) < ⊤ := …
```

### `TGLExt.V350DualSupportOperator` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualSupportOperator.lean)

**def** `TGLV350.Regular.dualFormSupport`

```lean
def dualFormSupport (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    Submodule ℂ (RegularHilbert H) := (dualClosedPositiveForm A hA).finiteDomain.topologicalClosure
```

**instance** `TGLV350.Regular.dualFormSupport_complete`

```lean
instance dualFormSupport_complete (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    CompleteSpace (dualFormSupport A hA) := by
  unfold dualFormSupport
  infer_instance
```

**theorem** `TGLV350.Regular.dualResolvent_maps_into_support` (proof elided · prova elidida)

```lean
theorem dualResolvent_maps_into_support
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (v : RegularHilbert H) : R v ∈ dualFormSupport A hA := …
```

**def** `TGLV350.Regular.dualSupportResolvent`

```lean
def dualSupportResolvent
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    dualFormSupport A hA →L[ℂ] dualFormSupport A hA :=
  R.restrict (fun v _ => dualResolvent_maps_into_support A R hA hlim v)
```

**theorem** `TGLV350.Regular.dualSupportResolvent_apply` (proof elided · prova elidida)

```lean
theorem dualSupportResolvent_apply
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (v : dualFormSupport A hA) :
    (dualSupportResolvent A R hA hlim v : RegularHilbert H) = R v := …
```

**theorem** `TGLV350.Regular.dualSupportResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem dualSupportResolvent_nonneg
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    0 ≤ dualSupportResolvent A R hA hlim := …
```

**theorem** `TGLV350.Regular.dualSupportResolvent_le_one` (proof elided · prova elidida)

```lean
theorem dualSupportResolvent_le_one
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    dualSupportResolvent A R hA hlim ≤ 1 := …
```

**theorem** `TGLV350.Regular.dualSupportResolvent_injective` (proof elided · prova elidida)

> Injectivity is proved only after restriction to the support constructed from q_A.

```lean
theorem dualSupportResolvent_injective
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    Function.Injective (dualSupportResolvent A R hA hlim) := …
```

**def** `TGLV350.Regular.dualSupportOperator`

> A densely defined positive self-adjoint operator on the actual support.
> Its square-root form has not yet been identified with q_A.

```lean
def dualSupportOperator
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    dualFormSupport A hA →ₗ.[ℂ] dualFormSupport A hA :=
  resolventGraphOperator (dualSupportResolvent A R hA hlim)
    (dualSupportResolvent_injective A R hA hR hlim)
```

**theorem** `TGLV350.Regular.dualSupportOperator_closed` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_closed
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    (dualSupportOperator A R hA hR hlim).IsClosed := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_dense` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_dense
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    Dense ((dualSupportOperator A R hA hR hlim).domain : Set (dualFormSupport A hA)) := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_selfadjoint` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_selfadjoint
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    IsSelfAdjoint (dualSupportOperator A R hA hR hlim) := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_positive` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_positive
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R) (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportOperator A R hA hR hlim).domain) :
    0 ≤ (inner ℂ (x : dualFormSupport A hA) (dualSupportOperator A R hA hR hlim x)).re := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_resolvent_equation` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_resolvent_equation
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (u : dualFormSupport A hA) :
    ∃ x : (dualSupportOperator A R hA hR hlim).domain,
      (x : dualFormSupport A hA) = dualSupportResolvent A R hA hlim u ∧
      (x : dualFormSupport A hA) + dualSupportOperator A R hA hR hlim x = u := …
```

**theorem** `TGLV350.Regular.exists_dualSupportOperator` (proof elided · prova elidida)

> Existence in the actual regular representation. No limit operator or domain
> is supplied as a hypothesis. Identification of the square-root form remains open.

```lean
theorem exists_dualSupportOperator (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (hmem : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A) :
    ∃ R : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P),
    ∃ T : dualFormSupport A hA →ₗ.[ℂ] dualFormSupport A hA,
      R ∈ regularCoreAlgebra P ∧ 0 ≤ R ∧ R ≤ 1 ∧
      (∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) ∧
      T.IsClosed ∧ Dense (T.domain : Set (dualFormSupport A hA)) ∧
      IsSelfAdjoint T ∧
      (∀ x : T.domain, 0 ≤ (inner ℂ (x : dualFormSupport A hA) (T x)).re) ∧
      (∀ u : dualFormSupport A hA, ∃ x : T.domain,
        ((x : dualFormSupport A hA) : RegularHilbert (TGLExt.TowerHilbert P)) = R u ∧
        (x : dualFormSupport A hA) + T x = u) := …
```

### `TGLExt.V350DualSupportTransport` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualSupportTransport.lean)

**theorem** `TGLV350.Regular.range_closure_maps_of_commute` (proof elided · prova elidida)

```lean
theorem range_closure_maps_of_commute (R U : H →L[ℂ] H) (h : Commute R U)
    (v : H) (hv : v ∈ R.range.topologicalClosure) :
    U v ∈ R.range.topologicalClosure := …
```

**theorem** `TGLV350.Regular.dualSupport_maps_of_commute` (proof elided · prova elidida)

```lean
theorem dualSupport_maps_of_commute
    (A R U : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (h : Commute R U) (v : RegularHilbert H) (hv : v ∈ dualFormSupport A hA) :
    U v ∈ dualFormSupport A hA := …
```

**def** `TGLV350.Regular.dualSupportCommutingMap`

```lean
def dualSupportCommutingMap
    (A R U : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (h : Commute R U) : dualFormSupport A hA →L[ℂ] dualFormSupport A hA :=
  U.restrict (dualSupport_maps_of_commute A R U hA hR hlim h)
```

**theorem** `TGLV350.Regular.dualSupportCommutingMap_apply` (proof elided · prova elidida)

```lean
theorem dualSupportCommutingMap_apply
    (A R U : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (h : Commute R U) (v : dualFormSupport A hA) :
    (dualSupportCommutingMap A R U hA hR hlim h v : RegularHilbert H) = U v := …
```

**theorem** `TGLV350.Regular.dualSupportResolvent_commutes_map` (proof elided · prova elidida)

```lean
theorem dualSupportResolvent_commutes_map
    (A R U : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (h : Commute R U) : Commute (dualSupportResolvent A R hA hlim)
      (dualSupportCommutingMap A R U hA hR hlim h) := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_graph_transport` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_graph_transport
    (A R U : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (h : Commute R U) (x y : dualFormSupport A hA)
    (hxy : (x,y) ∈ (dualSupportOperator A R hA hR hlim).graph) :
    (dualSupportCommutingMap A R U hA hR hlim h x,
      dualSupportCommutingMap A R U hA hR hlim h y) ∈
      (dualSupportOperator A R hA hR hlim).graph := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_graph_transport` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_graph_transport
    (A R U : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (h : Commute R U) (x y : dualFormSupport A hA)
    (hxy : (x,y) ∈ (dualSupportSquareRoot A R hA hR hlim).graph) :
    (dualSupportCommutingMap A R U hA hR hlim h x,
      dualSupportCommutingMap A R U hA hR hlim h y) ∈
      (dualSupportSquareRoot A R hA hR hlim).graph := …
```

### `TGLExt.V350DualVariational` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualVariational.lean)

**def** `TGLV350.Regular.dualEnergy`

> The actual extended form plus the squared distance to the given vector.

```lean
def dualEnergy (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (v w : RegularHilbert H) : ℝ≥0∞ :=
  ENNReal.ofReal (‖w-v‖^2) + dualQuadraticIntegral A w
```

**theorem** `TGLV350.Regular.positiveResolvent_energy_identity` (proof elided · prova elidida)

```lean
theorem positiveResolvent_energy_identity (C : H →L[ℂ] H) (hC : 0 ≤ C) (v w : H) :
    ‖w-v‖^2 + (inner ℂ w (C w)).re =
      ‖positiveResolvent C v-v‖^2 +
      (inner ℂ (positiveResolvent C v) (C (positiveResolvent C v))).re +
      ‖w-positiveResolvent C v‖^2 +
      (inner ℂ (w-positiveResolvent C v) (C (w-positiveResolvent C v))).re := …
```

**theorem** `TGLV350.Regular.positiveResolvent_minimizes_energy` (proof elided · prova elidida)

```lean
theorem positiveResolvent_minimizes_energy (C : H →L[ℂ] H) (hC : 0 ≤ C) (v w : H) :
    ‖positiveResolvent C v-v‖^2 +
      (inner ℂ (positiveResolvent C v) (C (positiveResolvent C v))).re ≤
    ‖w-v‖^2 + (inner ℂ w (C w)).re := …
```

**theorem** `TGLV350.Regular.dualEnergy_eq_iSup_cuts` (proof elided · prova elidida)

```lean
theorem dualEnergy_eq_iSup_cuts
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v w : RegularHilbert H) :
    dualEnergy A v w = ⨆ n : ℕ, ENNReal.ofReal
      (‖w-v‖^2 + (inner ℂ w (normalizedDualCut (n : ℝ) A w)).re) := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_minimizes_energy` (proof elided · prova elidida)

> The actual dual form is minimized by the strong resolvent limit. Values at
> competitors may be infinite; no subtraction of extended values is used.

```lean
theorem dualResolvent_limit_minimizes_energy
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (v w : RegularHilbert H) : dualEnergy A v (R v) ≤ dualEnergy A v w := …
```

### `TGLExt.V350DualWeightCuts` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualWeightCuts.lean)

**def** `TGLV350.Regular.dualIntegralFamily`

> The actual dual orbit, strongly continuous and bounded by unitary conjugation.

```lean
def dualIntegralFamily (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    StrongIntegral.Family (H := RegularHilbert H) where
  op := fun s => dualAmbient s A
  continuous_apply := dualAmbient_strongly_continuous A
  bound := ‖A‖
  bound_nonneg := norm_nonneg A
  norm_bound := fun s => le_of_eq
    ((StarAlgEquiv.isometry (dualAmbient (H := H) s)).norm_map_of_map_zero
      (map_zero (dualAmbient (H := H) s)) A)
```

**def** `TGLV350.Regular.dualWeightCut`

> A finite strong integral of the dual action. This is unnormalized, and is
> only a bounded cutoff of the prospective operator-valued weight.

```lean
def dualWeightCut (R : ℝ) (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    RegularHilbert H →L[ℂ] RegularHilbert H :=
  StrongIntegral.operatorIntegral (dualIntegralFamily A) (-R) R
```

**theorem** `TGLV350.Regular.dualWeightCut_apply` (proof elided · prova elidida)

```lean
theorem dualWeightCut_apply (R : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    dualWeightCut R A v = ∫ s in (-R)..R, dualAmbient s A v := …
```

**theorem** `TGLV350.Regular.dualWeightCut_norm_le` (proof elided · prova elidida)

```lean
theorem dualWeightCut_norm_le (R : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    ‖dualWeightCut R A‖ ≤ ‖A‖ * |2*R| := …
```

**theorem** `TGLV350.Regular.dualAmbient_nonneg` (proof elided · prova elidida)

```lean
theorem dualAmbient_nonneg (s : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    0 ≤ dualAmbient s A := …
```

**theorem** `TGLV350.Regular.dualWeightCut_nonneg` (proof elided · prova elidida)

```lean
theorem dualWeightCut_nonneg (R : ℝ) (hR : 0 ≤ R)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    0 ≤ dualWeightCut R A := …
```

**theorem** `TGLV350.Regular.dualWeightCut_mono_radius` (proof elided · prova elidida)

```lean
theorem dualWeightCut_mono_radius {R S : ℝ} (hR : 0 ≤ R) (hRS : R ≤ S)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    dualWeightCut R A ≤ dualWeightCut S A := …
```

**theorem** `TGLV350.Regular.dualWeightCut_mem` (proof elided · prova elidida)

> Each cutoff belongs to the same generated algebra, not to a replacement model.

```lean
theorem dualWeightCut_mem (P : SiteProfile) (R : ℝ)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) : dualWeightCut R A ∈ regularCoreAlgebra P := …
```

**theorem** `TGLV350.Regular.dualWeightCut_fibre` (proof elided · prova elidida)

> On the embedded algebra the unnormalized dual integral grows with interval length.

```lean
theorem dualWeightCut_fibre (R : ℝ) (A : H →L[ℂ] H) :
    dualWeightCut R (fibre A) = (2*R : ℝ) • fibre A := …
```

**theorem** `TGLV350.Regular.dualWeightCut_one` (proof elided · prova elidida)

```lean
theorem dualWeightCut_one (R : ℝ) :
    dualWeightCut R (1 : RegularHilbert H →L[ℂ] RegularHilbert H) =
      (2*R : ℝ) • (1 : RegularHilbert H →L[ℂ] RegularHilbert H) := …
```

### `TGLExt.V350DualWeightExhaustion` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualWeightExhaustion.lean)

**theorem** `TGLV350.Regular.lintegral_eq_iSup_symmetric_cuts` (proof elided · prova elidida)

> Monotone exhaustion by finite intervals, with no finiteness assumption on the integral.

```lean
theorem lintegral_eq_iSup_symmetric_cuts (f : ℝ → ℝ≥0∞) (hf : Measurable f) :
    (∫⁻ s, f s) = ⨆ n : ℕ, ∫⁻ s in Set.Ioc (-(n : ℝ)) (n : ℝ), f s := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_eq_iSup_cuts` (proof elided · prova elidida)

> The extended quadratic evaluation is exactly the supremum of the constructed
> strong cuts, with dual Haar normalization. No bounded supremum in B(H) is asserted.

```lean
theorem dualQuadraticIntegral_eq_iSup_cuts
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v : RegularHilbert H) :
    dualQuadraticIntegral A v = ⨆ n : ℕ,
      ENNReal.ofReal dualHaarFactor *
        ENNReal.ofReal (inner ℂ v (dualWeightCut (n : ℝ) A v)).re := …
```

**theorem** `TGLV350.Regular.dual_unit_cut_supremum_infinite` (proof elided · prova elidida)

> The unit's quadratic supremum really is infinite, so the cutoff family cannot
> be mistaken for a normalized state or a bounded expectation.

```lean
theorem dual_unit_cut_supremum_infinite (v : RegularHilbert H) (hv : v ≠ 0) :
    (⨆ n : ℕ, ENNReal.ofReal dualHaarFactor *
      ENNReal.ofReal (inner ℂ v (dualWeightCut (n : ℝ) 1 v)).re) = ⊤ := …
```

### `TGLExt.V350DualWeightForm` · v357 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualWeightForm.lean)

**def** `TGLV350.Regular.dualHaarFactor`

> Dual Haar normalization for Lebesgue dt and characters exp(-i*s*t).
> This fixes the Fourier convention; it is not a normalization by cutoff length.

```lean
def dualHaarFactor : ℝ := (2 * Real.pi)⁻¹
```

**theorem** `TGLV350.Regular.dualHaarFactor_pos` (proof elided · prova elidida)

```lean
theorem dualHaarFactor_pos : 0 < dualHaarFactor := …
```

**def** `TGLV350.Regular.normalizedDualCut`

```lean
def normalizedDualCut (R : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :=
  dualHaarFactor • dualWeightCut R A
```

**theorem** `TGLV350.Regular.normalizedDualCut_nonneg` (proof elided · prova elidida)

```lean
theorem normalizedDualCut_nonneg (R : ℝ) (hR : 0 ≤ R)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    0 ≤ normalizedDualCut R A := …
```

**theorem** `TGLV350.Regular.normalizedDualCut_mem` (proof elided · prova elidida)

```lean
theorem normalizedDualCut_mem (P : TGLExt.SiteProfile) (R : ℝ)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P)) (hA : A ∈ regularCoreAlgebra P) :
    normalizedDualCut R A ∈ regularCoreAlgebra P := …
```

**def** `TGLV350.Regular.dualQuadraticIntegrand`

```lean
def dualQuadraticIntegrand (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (v : RegularHilbert H) (s : ℝ) : ℝ≥0∞ :=
  ENNReal.ofReal (inner ℂ v (dualAmbient s A v)).re
```

**theorem** `TGLV350.Regular.dualQuadraticIntegrand_measurable` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegrand_measurable
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    Measurable (dualQuadraticIntegrand A v) := …
```

**theorem** `TGLV350.Regular.dualQuadratic_nonneg` (proof elided · prova elidida)

```lean
theorem dualQuadratic_nonneg (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hA : 0 ≤ A) (v : RegularHilbert H) (s : ℝ) :
    0 ≤ (inner ℂ v (dualAmbient s A v)).re := …
```

**def** `TGLV350.Regular.dualQuadraticIntegral`

> Extended integral of quadratic evaluations on the actual regular Hilbert space.
> The positive-input laws are proved below. This is not yet an operator-valued weight
> with values in the base algebra, nor a faithful normal semifinite scalar trace.

```lean
def dualQuadraticIntegral (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (v : RegularHilbert H) : ℝ≥0∞ :=
  ENNReal.ofReal dualHaarFactor * ∫⁻ s : ℝ, dualQuadraticIntegrand A v s
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_zero` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_zero (v : RegularHilbert H) :
    dualQuadraticIntegral (0 : RegularHilbert H →L[ℂ] RegularHilbert H) v = 0 := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_zero_vector` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_zero_vector
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) : dualQuadraticIntegral A 0 = 0 := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_add` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_add
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hB : 0 ≤ B)
    (v : RegularHilbert H) :
    dualQuadraticIntegral (A+B) v = dualQuadraticIntegral A v + dualQuadraticIntegral B v := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_dual_invariant` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_dual_invariant (r : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    dualQuadraticIntegral (dualAmbient r A) v = dualQuadraticIntegral A v := …
```

**theorem** `TGLV350.Regular.dualWeightCut_quadratic` (proof elided · prova elidida)

> Finite strong cuts and scalar Lebesgue integrals are the same evaluation.

```lean
theorem dualWeightCut_quadratic (R : ℝ) (hR : 0 ≤ R)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v : RegularHilbert H) :
    ENNReal.ofReal (inner ℂ v (dualWeightCut R A v)).re =
      ∫⁻ s in Set.Ioc (-R) R, dualQuadraticIntegrand A v s := …
```

**theorem** `TGLV350.Regular.dualWeightCut_quadratic_le` (proof elided · prova elidida)

```lean
theorem dualWeightCut_quadratic_le (R : ℝ) (hR : 0 ≤ R)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v : RegularHilbert H) :
    ENNReal.ofReal dualHaarFactor * ENNReal.ofReal (inner ℂ v (dualWeightCut R A v)).re
      ≤ dualQuadraticIntegral A v := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_one` (proof elided · prova elidida)

> The unit has an infinite dual integral at every nonzero vector.

```lean
theorem dualQuadraticIntegral_one (v : RegularHilbert H) (hv : v ≠ 0) :
    dualQuadraticIntegral (1 : RegularHilbert H →L[ℂ] RegularHilbert H) v = ⊤ := …
```

### `TGLExt.V350FibreSlices` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FibreSlices.lean)

**theorem** `TGLV350.Regular.finiteSetEmbedding_ranges_total` (proof elided · prova elidida)

> The ranges of finite-set embeddings determine every bounded operator.

```lean
theorem finiteSetEmbedding_ranges_total (T : RegularHilbert H →L[ℂ] RegularHilbert H)
    (h : ∀ s : FiniteFibreSet, T.comp (finiteSetEmbedding s) = 0) : T = 0 := …
```

**def** `TGLV350.Regular.fibreSlice`

```lean
def fibreSlice (T : RegularHilbert H →L[ℂ] RegularHilbert H)
    (s t : FiniteFibreSet) : H →L[ℂ] H :=
  (finiteSetEmbedding s).adjoint.comp (T.comp (finiteSetEmbedding t))
```

**theorem** `TGLV350.Regular.fibreSlice_zero` (proof elided · prova elidida)

> Two-sided finite-set coefficients are jointly faithful.

```lean
theorem fibreSlice_zero (T : RegularHilbert H →L[ℂ] RegularHilbert H)
    (h : ∀ s t : FiniteFibreSet, fibreSlice T s t = 0) : T = 0 := …
```

**theorem** `TGLV350.Regular.fibreSlice_left` (proof elided · prova elidida)

```lean
theorem fibreSlice_left (T : RegularHilbert H →L[ℂ] RegularHilbert H)
    (A : H →L[ℂ] H) (s t : FiniteFibreSet) :
    fibreSlice (fibre A * T) s t = A * fibreSlice T s t := …
```

**theorem** `TGLV350.Regular.fibreSlice_right` (proof elided · prova elidida)

```lean
theorem fibreSlice_right (T : RegularHilbert H →L[ℂ] RegularHilbert H)
    (A : H →L[ℂ] H) (s t : FiniteFibreSet) :
    fibreSlice (T * fibre A) s t = fibreSlice T s t * A := …
```

**theorem** `TGLV350.Regular.fibreSlice_sub` (proof elided · prova elidida)

```lean
theorem fibreSlice_sub (T U : RegularHilbert H →L[ℂ] RegularHilbert H)
    (s t : FiniteFibreSet) : fibreSlice (T-U) s t = fibreSlice T s t - fibreSlice U s t := …
```

**theorem** `TGLV350.Regular.fibre_commutes_of_generated` (proof elided · prova elidida)

> Commutation with amplified generators passes to all their star-bicommutant.
> This proof uses finite-set coefficients, not a density theorem as an axiom.

```lean
theorem fibre_commutes_of_generated (S : Set (H →L[ℂ] H))
    (T : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hT : T ∈ StarSubalgebra.centralizer ℂ (fibre '' S))
    (A : H →L[ℂ] H) (hA : A ∈ generatedAlgebra S) :
    fibre A * T = T * fibre A := …
```

**theorem** `TGLV350.Regular.fibre_generated_mem` (proof elided · prova elidida)

```lean
theorem fibre_generated_mem (S : Set (H →L[ℂ] H))
    (A : H →L[ℂ] H) (hA : A ∈ generatedAlgebra S) :
    fibre A ∈ generatedAlgebra (fibre '' S) := …
```

### `TGLExt.V350FibreVonNeumann` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FibreVonNeumann.lean)

**theorem** `TGLV350.Regular.mem_fibreImage_centralizer` (proof elided · prova elidida)

```lean
theorem mem_fibreImage_centralizer (N : VonNeumannAlgebra H)
    (D : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hD : ∀ A ∈ N, fibre A * D = D * fibre A) :
    D ∈ StarSubalgebra.centralizer ℂ (fibre '' (N : Set (H →L[ℂ] H))) := …
```

**theorem** `TGLV350.Regular.mem_generated_fibre_iff` (proof elided · prova elidida)

> Amplifying a von Neumann algebra has no extra elements in its bicommutant.
> The proof uses commutation with external translations and characters, then
> reflects membership through the faithful constant-fibre representation.

```lean
theorem mem_generated_fibre_iff (N : VonNeumannAlgebra H)
    (B : RegularHilbert H →L[ℂ] RegularHilbert H) :
    B ∈ generatedAlgebra (fibre '' (N : Set (H →L[ℂ] H))) ↔
      ∃ C ∈ N, B = fibre C := …
```

**def** `TGLV350.Regular.fibreVonNeumann`

```lean
def fibreVonNeumann (N : VonNeumannAlgebra H) : VonNeumannAlgebra (RegularHilbert H) :=
  generatedAlgebra (fibre '' (N : Set (H →L[ℂ] H)))
```

**theorem** `TGLV350.Regular.fibreVonNeumann_coe` (proof elided · prova elidida)

```lean
theorem fibreVonNeumann_coe (N : VonNeumannAlgebra H) :
    (fibreVonNeumann N : Set (RegularHilbert H →L[ℂ] RegularHilbert H)) =
      fibre '' (N : Set (H →L[ℂ] H)) := …
```

### `TGLExt.V350FiniteDualStarCore` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FiniteDualStarCore.lean)

**def** `TGLV350.Regular.finiteDualStarCore`

> The actual finite-square left ideal intersected with its adjoint.
> No unit is asserted to have finite weight.

```lean
def finiteDualStarCore (P : SiteProfile) :
    NonUnitalStarSubalgebra ℂ (regularCoreAlgebra P).toStarSubalgebra where …
```

**def** `TGLV350.Regular.regularSandwich`

> A bounded sandwich in the same N, with a finite-square factor on the
> right both before and after taking the adjoint.

```lean
def regularSandwich (P : SiteProfile) (A : (regularCoreAlgebra P).toStarSubalgebra)
    (h : ℝ) : (regularCoreAlgebra P).toStarSubalgebra :=
  ⟨star (regularAverage P h) * A.val * regularAverage P h,
    (regularCoreAlgebra P).mul_mem
      ((regularCoreAlgebra P).mul_mem
        ((regularCoreAlgebra P).toStarSubalgebra.star_mem' (regularAverage_mem P h)) A.property)
      (regularAverage_mem P h)⟩
```

**theorem** `TGLV350.Regular.regularSandwich_star` (proof elided · prova elidida)

```lean
theorem regularSandwich_star (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (h : ℝ) :
    star (regularSandwich P A h) = regularSandwich P (star A) h := …
```

**theorem** `TGLV350.Regular.regularSandwich_mem_finiteDualStarCore` (proof elided · prova elidida)

```lean
theorem regularSandwich_mem_finiteDualStarCore (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (h : ℝ) (hh : 0 < h) :
    regularSandwich P A h ∈ finiteDualStarCore P := …
```

**theorem** `TGLV350.Regular.regularSandwich_norm_le` (proof elided · prova elidida)

```lean
theorem regularSandwich_norm_le (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (h : ℝ) :
    ‖(regularSandwich P A h).val‖ ≤ ‖A.val‖ := …
```

**theorem** `TGLV350.Regular.regularSandwich_tendsto` (proof elided · prova elidida)

```lean
theorem regularSandwich_tendsto (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra)
    (v : RegularHilbert (TowerHilbert P)) :
    Tendsto (fun h : ℝ => (regularSandwich P A h).val v) (𝓝[>] 0) (𝓝 (A.val v)) := …
```

**theorem** `TGLV350.Regular.finiteDualStarCore_strongStar_approximation` (proof elided · prova elidida)

> Every core element has uniformly bounded approximants in the algebraic
> star core, converging strongly together with their adjoints.

```lean
theorem finiteDualStarCore_strongStar_approximation (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → regularSandwich P A h ∈ finiteDualStarCore P) ∧
    (∀ h : ℝ, ‖(regularSandwich P A h).val‖ ≤ ‖A.val‖) ∧
    (∀ v, Tendsto (fun h : ℝ => (regularSandwich P A h).val v) (𝓝[>] 0) (𝓝 (A.val v))) ∧
    (∀ v, Tendsto (fun h : ℝ => star (regularSandwich P A h).val v) (𝓝[>] 0)
      (𝓝 (star A.val v))) := …
```

**theorem** `TGLV350.Regular.finiteDualStarCore_scalar_squares_finite` (proof elided · prova elidida)

```lean
theorem finiteDualStarCore_scalar_squares_finite (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (hA : A ∈ finiteDualStarCore P) :
    dualQuadraticIntegral (star A.val * A.val) (regularVacuum P) < ⊤ ∧
    dualQuadraticIntegral (A.val * star A.val) (regularVacuum P) < ⊤ := …
```

### `TGLExt.V350FiniteSetFibreRead` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FiniteSetFibreRead.lean)

**structure** `TGLV350.Regular.FiniteFibreSet`

```lean
structure FiniteFibreSet where
  carrier : Set ℝ
  measurable : MeasurableSet carrier
  finiteMeasure : volume carrier ≠ ⊤
```

**def** `TGLV350.Regular.finiteSetEmbeddingLinear`

```lean
def finiteSetEmbeddingLinear (s : FiniteFibreSet) : H →ₗ[ℂ] RegularHilbert H where
  toFun v := indicatorConstLp 2 s.measurable s.finiteMeasure v
  map_add' _ _ := indicatorConstLp_add.symm
  map_smul' c v := by
    apply Lp.ext
    filter_upwards [indicatorConstLp_coeFn (p := (2 : ENNReal))
      (hs := s.measurable) (hμs := s.finiteMeasure) (c := c • v),
      Lp.coeFn_smul c (indicatorConstLp 2 s.measurable s.finiteMeasure v),
      indicatorConstLp_coeFn (p := (2 : ENNReal))
        (hs := s.measurable) (hμs := s.finiteMeasure) (c := v)] with x h1 h2 h3
    change indicatorConstLp 2 s.measurable s.finiteMeasure (c • v) x =
      (c • indicatorConstLp 2 s.measurable s.finiteMeasure v) x
    rw [h1,h2,Pi.smul_apply,h3]
    by_cases hx : x ∈ s.carrier <;> simp [hx]
```

**def** `TGLV350.Regular.finiteSetEmbedding`

```lean
def finiteSetEmbedding (s : FiniteFibreSet) : H →L[ℂ] RegularHilbert H :=
  (finiteSetEmbeddingLinear s).mkContinuous (volume.real s.carrier ^ (1/(2 : ℝ))) (by
    intro v
    change ‖indicatorConstLp 2 s.measurable s.finiteMeasure v‖ ≤ _
    rw [norm_indicatorConstLp (by norm_num) (by norm_num)]
    simp only [ENNReal.toReal_ofNat]
    exact le_of_eq (mul_comm _ _))
```

**theorem** `TGLV350.Regular.finiteSetEmbedding_adjoint` (proof elided · prova elidida)

```lean
theorem finiteSetEmbedding_adjoint (s : FiniteFibreSet) (f : RegularHilbert H) :
    (finiteSetEmbedding s).adjoint f = ∫ x in s.carrier, f x := …
```

**theorem** `TGLV350.Regular.finiteSetEmbedding_reads_separate` (proof elided · prova elidida)

> All finite-set reads determine the L2 vector, with no point evaluation.

```lean
theorem finiteSetEmbedding_reads_separate (f : RegularHilbert H)
    (h : ∀ s : FiniteFibreSet, (finiteSetEmbedding s).adjoint f = 0) : f = 0 := …
```

**theorem** `TGLV350.Regular.finiteSetEmbedding_intertwines` (proof elided · prova elidida)

```lean
theorem finiteSetEmbedding_intertwines (s : FiniteFibreSet) (A : H →L[ℂ] H) :
    (fibre A).comp (finiteSetEmbedding s) = (finiteSetEmbedding s).comp A := …
```

**theorem** `TGLV350.Regular.finiteSetEmbedding_adjoint_intertwines` (proof elided · prova elidida)

```lean
theorem finiteSetEmbedding_adjoint_intertwines (s : FiniteFibreSet) (A : H →L[ℂ] H) :
    (finiteSetEmbedding s).adjoint.comp (fibre A) = A.comp (finiteSetEmbedding s).adjoint := …
```

### `TGLExt.V350FixedBaseEquivalence` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FixedBaseEquivalence.lean)

**def** `TGLV350.Regular.fixedBaseEmbedding`

```lean
def fixedBaseEmbedding (P : SiteProfile) :
    (theFactorObject P).toStarSubalgebra →⋆ₐ[ℂ] (dualFixedCore P).toStarSubalgebra :=
  (factorAmplification P).codRestrict (dualFixedCore P).toStarSubalgebra
    (fun A => amplified_factor_mem_dualFixedCore P A A.property)
```

**theorem** `TGLV350.Regular.fixedBaseEmbedding_bijective` (proof elided · prova elidida)

```lean
theorem fixedBaseEmbedding_bijective (P : SiteProfile) :
    Function.Bijective (fixedBaseEmbedding P) := …
```

**def** `TGLV350.Regular.fixedBaseEquiv`

> A concrete algebra equivalence, not merely existence of an isomorphism.

```lean
def fixedBaseEquiv (P : SiteProfile) :
    (theFactorObject P).toStarSubalgebra ≃⋆ₐ[ℂ] (dualFixedCore P).toStarSubalgebra :=
  StarAlgEquiv.ofBijective (fixedBaseEmbedding P) (fixedBaseEmbedding_bijective P)
```

**theorem** `TGLV350.Regular.fixedBaseEquiv_apply` (proof elided · prova elidida)

```lean
theorem fixedBaseEquiv_apply (P : SiteProfile) (A : (theFactorObject P).toStarSubalgebra) :
    (fixedBaseEquiv P A).val = fibre A.val := …
```

**theorem** `TGLV350.Regular.fixedBaseEquiv_symm_apply` (proof elided · prova elidida)

```lean
theorem fixedBaseEquiv_symm_apply (P : SiteProfile) (B : (dualFixedCore P).toStarSubalgebra) :
    ((fixedBaseEquiv P).symm B).val = fibreCandidate B.val := …
```

**def** `TGLV350.Regular.fixedBaseOrderIso`

> The same map preserves and reflects the inherited positive order.

```lean
def fixedBaseOrderIso (P : SiteProfile) :
    (theFactorObject P).toStarSubalgebra ≃o (dualFixedCore P).toStarSubalgebra where
  toEquiv := (fixedBaseEquiv P).toEquiv
  map_rel_iff' := by
    intro A B
    change fibre A.val ≤ fibre B.val ↔ A.val ≤ B.val
    exact fibre_le_iff A.val B.val
```

### `TGLExt.V350FixedCoreBaseIdentification` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FixedCoreBaseIdentification.lean)

**theorem** `TGLV350.Regular.dualFixedCore_fibreCandidate_mem` (proof elided · prova elidida)

```lean
theorem dualFixedCore_fibreCandidate_mem (P : SiteProfile)
    (B : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hB : B ∈ dualFixedCore P) : fibreCandidate B ∈ theFactorObject P := …
```

**theorem** `TGLV350.Regular.dualFixedCore_eq_amplified_base` (proof elided · prova elidida)

> The dual-fixed algebra of this concrete regular representation is
> exactly the amplified original base, on the same tower and real L² space.

```lean
theorem dualFixedCore_eq_amplified_base (P : SiteProfile)
    (B : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) :
    B ∈ dualFixedCore P ↔ ∃ C ∈ theFactorObject P, B = fibre C := …
```

**theorem** `TGLV350.Regular.dualFixedCore_existsUnique_base` (proof elided · prova elidida)

```lean
theorem dualFixedCore_existsUnique_base (P : SiteProfile)
    (B : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hB : B ∈ dualFixedCore P) :
    ∃! C : theFactorObject P, B = fibre (C : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

### `TGLExt.V350FixedCoreLocality` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FixedCoreLocality.lean)

**theorem** `TGLV350.Regular.character_commutation_measurableCut` (proof elided · prova elidida)

> Commutation with every character forces commutation with every measurable
> cut. The Fourier argument takes place on L1 pairings of actual L2 vectors.

```lean
theorem character_commutation_measurableCut
    (B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hB : ∀ s : ℝ, characterMultiplier s * B = B * characterMultiplier s)
    (S : Set ℝ) (hS : MeasurableSet S) :
    measurableCut S hS * B = B * measurableCut S hS := …
```

**theorem** `TGLV350.Regular.dualFixedCore_commutes_measurableCut` (proof elided · prova elidida)

> Fixed core operators preserve every measurable spatial cut. Membership in
> F still does not assert that the corresponding fibre action is constant.

```lean
theorem dualFixedCore_commutes_measurableCut (P : TGLExt.SiteProfile)
    (B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hB : B ∈ dualFixedCore P) (S : Set ℝ) (hS : MeasurableSet S) :
    measurableCut S hS * B = B * measurableCut S hS := …
```

### `TGLExt.V350FixedCoreShiftCommutation` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FixedCoreShiftCommutation.lean)

**theorem** `TGLV350.Regular.shift_commutes_regularUnitary` (proof elided · prova elidida)

> Ordinary translations commute with the regular modular unitaries in the
> constant-fibre representation. These are distinct one-parameter groups.

```lean
theorem shift_commutes_regularUnitary (P : TGLExt.SiteProfile) (s t : ℝ) :
    shift s * regularUnitary P t = regularUnitary P t * shift s := …
```

**theorem** `TGLV350.Regular.regularCore_le_shiftCommutant` (proof elided · prova elidida)

> Every member of N commutes with ordinary translations. This follows from
> its generators and bicommutant closure, not a decomposition theorem.

```lean
theorem regularCore_le_shiftCommutant (P : TGLExt.SiteProfile) :
    regularCoreAlgebra P ≤
      starCommutantAlgebra (Set.range (shift (H := TGLExt.TowerHilbert P))) := …
```

**theorem** `TGLV350.Regular.shift_mem_regularCommutant` (proof elided · prova elidida)

```lean
theorem shift_mem_regularCommutant (P : TGLExt.SiteProfile) (s : ℝ) :
    shift s ∈ (regularCoreAlgebra P).commutant := …
```

**theorem** `TGLV350.Regular.dualFixedCore_commutes_shift_and_character` (proof elided · prova elidida)

> A fixed core operator commutes with both translation and modulation.
> Identifying such an operator with a constant fibre is the next, separate step.

```lean
theorem dualFixedCore_commutes_shift_and_character (P : TGLExt.SiteProfile)
    (B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hB : B ∈ dualFixedCore P) (s : ℝ) :
    shift s * B = B * shift s ∧ characterMultiplier s * B = B * characterMultiplier s := …
```

### `TGLExt.V350FixedVectorGraphCore` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FixedVectorGraphCore.lean)

**theorem** `TGLV350.Regular.realSubmodule_closure_of_positive_detection` (proof elided · prova elidida)

```lean
theorem realSubmodule_closure_of_positive_detection
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H]
    (E K : Submodule ℝ H) (hle : E ≤ K) (hK : IsClosed (K : Set H))
    (hdetect : ∀ x : H, x ∈ K → x ≠ 0 → ∃ v : H, v ∈ E ∧ 0 < inner ℝ x v) :
    E.topologicalClosure = K := …
```

**def** `TGLV350.Regular.selfadjointVectorSubmodule`

```lean
def selfadjointVectorSubmodule (j : A →ₗ[ℂ] H) : Submodule ℝ H where
  carrier := {x | ∃ a : A, star a = a ∧ j a = x}
  zero_mem' := ⟨0,star_zero _,map_zero j⟩
  add_mem' := by
    rintro x y ⟨a,ha,rfl⟩ ⟨b,hb,rfl⟩
    exact ⟨a+b,by rw [star_add,ha,hb],map_add j a b⟩
  smul_mem' := by
    rintro c x ⟨a,ha,rfl⟩
    refine ⟨(c : ℂ) • a,?_,?_⟩
    · rw [star_smul,ha]
      simp
    · exact map_smul j (c : ℂ) a
```

**theorem** `TGLV350.Regular.selfadjointVectorSubmodule_mem` (proof elided · prova elidida)

```lean
theorem selfadjointVectorSubmodule_mem (j : A →ₗ[ℂ] H) (a : A) (ha : star a = a) :
    j a ∈ selfadjointVectorSubmodule j := …
```

**theorem** `TGLV350.Regular.selfadjointVectorSubmodule_le_fixed` (proof elided · prova elidida)

```lean
theorem selfadjointVectorSubmodule_le_fixed (j : A →ₗ[ℂ] H)
    (D : Submodule ℂ H) (F : D →ₛₗ[starRingEnd ℂ] H)
    (hF : ∀ a : A, ∃ hv : j a ∈ D, F ⟨j a,hv⟩ = j (star a)) :
    selfadjointVectorSubmodule j ≤ fixedRealSubmodule D F := …
```

**theorem** `TGLV350.Regular.selfadjointVectorSubmodule_closure` (proof elided · prova elidida)

```lean
theorem selfadjointVectorSubmodule_closure (j : A →ₗ[ℂ] H)
    (D : Submodule ℂ H) (F : D →ₛₗ[starRingEnd ℂ] H)
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H),F x))))
    (hF : ∀ a : A, ∃ hv : j a ∈ D, F ⟨j a,hv⟩ = j (star a))
    (hdetect : ∀ η : D, F η = (η : H) → (η : H) ≠ 0 →
      ∃ a : A, star a = a ∧ 0 < (inner ℂ (η : H) (j a)).re) :
    (selfadjointVectorSubmodule j).topologicalClosure = fixedRealSubmodule D F := …
```

**def** `TGLV350.Regular.conjugateGraphMix`

```lean
def conjugateGraphMix (x : H × H) : H × H :=
  (x.1 + Complex.I • x.2,x.1 - Complex.I • x.2)
```

**theorem** `TGLV350.Regular.conjugateGraphMix_continuous` (proof elided · prova elidida)

```lean
theorem conjugateGraphMix_continuous : Continuous (conjugateGraphMix (H := H)) := …
```

**theorem** `TGLV350.Regular.conjugateGraphMix_selfadjoint` (proof elided · prova elidida)

```lean
theorem conjugateGraphMix_selfadjoint (j : A →ₗ[ℂ] H) (a b : A)
    (ha : star a = a) (hb : star b = b) :
    conjugateGraphMix (j a,j b) = (j (a + Complex.I • b),j (star (a + Complex.I • b))) := …
```

**theorem** `TGLV350.Regular.conjugateGraph_closure_eq_original` (proof elided · prova elidida)

> Norm density in the real fixed space upgrades to graph density for the
> original closed antilinear involution. No continuity of F is assumed.

```lean
theorem conjugateGraph_closure_eq_original (j : A →ₗ[ℂ] H)
    (D : Submodule ℂ H) (F : D →ₛₗ[starRingEnd ℂ] H)
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H),F x))))
    (hF : ∀ a : A, ∃ hv : j a ∈ D, F ⟨j a,hv⟩ = j (star a))
    (hmaps : ∀ x : D, F x ∈ D)
    (hinv : ∀ x : D, F ⟨F x,hmaps x⟩ = (x : H))
    (hdense : (selfadjointVectorSubmodule j).topologicalClosure = fixedRealSubmodule D F) :
    closure (Set.range (fun a : A => (j a,j (star a)))) =
      Set.range (fun x : D => ((x : H),F x)) := …
```

### `TGLExt.V350FormMinimizerUniqueness` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FormMinimizerUniqueness.lean)

**theorem** `TGLV350.Regular.ClosedPositiveForm.midpoint_finite_and_bound` (proof elided · prova elidida)

```lean
theorem ClosedPositiveForm.midpoint_finite_and_bound (Q : ClosedPositiveForm H)
    (r s : H) (hr : Q.value r < ⊤) (hs : Q.value s < ⊤) :
    Q.value ((1/2 : ℂ) • (r+s)) < ⊤ ∧
    (Q.value ((1/2 : ℂ) • (r+s))).toReal ≤
      ((Q.value r).toReal + (Q.value s).toReal)/2 := …
```

**theorem** `TGLV350.Regular.norm_midpoint_sub_identity` (proof elided · prova elidida)

```lean
theorem norm_midpoint_sub_identity (v r s : H) :
    4 * ‖(1/2 : ℂ) • (r+s)-v‖^2 + ‖r-s‖^2 =
      2*(‖r-v‖^2+‖s-v‖^2) := …
```

**theorem** `TGLV350.Regular.ClosedPositiveForm.minimizer_unique` (proof elided · prova elidida)

> Strictness comes from the distance term, not from strict positivity of Q.
> Every value passed to toReal is proved finite first.

```lean
theorem ClosedPositiveForm.minimizer_unique (Q : ClosedPositiveForm H)
    (v r s : H)
    (hr : ∀ w : H, ENNReal.ofReal (‖r-v‖^2) + Q.value r ≤
      ENNReal.ofReal (‖w-v‖^2) + Q.value w)
    (hs : ∀ w : H, ENNReal.ofReal (‖s-v‖^2) + Q.value s ≤
      ENNReal.ofReal (‖w-v‖^2) + Q.value w) : r = s := …
```

### `TGLExt.V350FourierL1L2` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FourierL1L2.lean)

**theorem** `TGLV350.Fourier.fourier_integrable_continuous` (proof elided · prova elidida)

```lean
theorem fourier_integrable_continuous (f : ℝ → H) (hf : Integrable f) :
    Continuous (𝓕 f) := …
```

**theorem** `TGLV350.Fourier.fourier_test_pairing` (proof elided · prova elidida)

> Test-function pairing for the pointwise Fourier integral of an L1 function.

```lean
theorem fourier_test_pairing (f : ℝ → H) (hf : Integrable f) (g : 𝓢(ℝ, ℂ)) :
    (∫ x : ℝ, (𝓕 g) x • f x) = ∫ x : ℝ, g x • (𝓕 f) x := …
```

**theorem** `TGLV350.Fourier.fourier_integral_ae_eq_L2` (proof elided · prova elidida)

> For L1 intersect L2, the ordinary Fourier integral agrees almost everywhere
> with the isometric L2 transform. Equality is obtained from distributions and
> locally integrable test-function uniqueness, not assumed from a name match.

```lean
theorem fourier_integral_ae_eq_L2 (f : ℝ → H) (hf1 : Integrable f) (hf2 : MemLp f 2) :
    (𝓕 f) =ᵐ[volume] (𝓕 (hf2.toLp f) : Lp (α := ℝ) H 2 volume) := …
```

**theorem** `TGLV350.Fourier.fourier_integral_memLp_two` (proof elided · prova elidida)

```lean
theorem fourier_integral_memLp_two (f : ℝ → H) (hf1 : Integrable f) (hf2 : MemLp f 2) :
    MemLp (𝓕 f) 2 := …
```

**theorem** `TGLV350.Fourier.L2_integral_norm_sq` (proof elided · prova elidida)

```lean
theorem L2_integral_norm_sq (F : Lp (α := ℝ) H 2 volume) :
    (∫ x : ℝ, ‖F x‖ ^ 2) = ‖F‖ ^ 2 := …
```

**theorem** `TGLV350.Fourier.integral_norm_sq_eq_L2` (proof elided · prova elidida)

```lean
theorem integral_norm_sq_eq_L2 (f : ℝ → H) (hf : MemLp f 2) :
    (∫ x : ℝ, ‖f x‖ ^ 2) = ‖hf.toLp f‖ ^ 2 := …
```

**theorem** `TGLV350.Fourier.fourier_integral_norm_sq` (proof elided · prova elidida)

> Plancherel for the actual Bochner Fourier integral, with L1 and L2
> hypotheses discharged separately.

```lean
theorem fourier_integral_norm_sq (f : ℝ → H) (hf1 : Integrable f) (hf2 : MemLp f 2) :
    (∫ x : ℝ, ‖(𝓕 f) x‖ ^ 2) = ∫ x : ℝ, ‖f x‖ ^ 2 := …
```

**theorem** `TGLV350.Fourier.fourier_integral_lintegral_norm_sq` (proof elided · prova elidida)

```lean
theorem fourier_integral_lintegral_norm_sq (f : ℝ → H)
    (hf1 : Integrable f) (hf2 : MemLp f 2) :
    (∫⁻ x : ℝ, ENNReal.ofReal (‖(𝓕 f) x‖ ^ 2)) =
      ∫⁻ x : ℝ, ENNReal.ofReal (‖f x‖ ^ 2) := …
```

### `TGLExt.V350FourierUniqueness` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350FourierUniqueness.lean)

**theorem** `TGLV350.Fourier.fourier_integral_ae_injective` (proof elided · prova elidida)

> Injectivity of the ordinary Fourier integral on integrable functions,
> as equality almost everywhere. No continuity of the original functions or
> integrability of their transforms is assumed.

```lean
theorem fourier_integral_ae_injective (f g : ℝ → H)
    (hf : Integrable f) (hg : Integrable g) (he : ∀ x : ℝ, (𝓕 f) x = (𝓕 g) x) :
    f =ᵐ[volume] g := …
```

### `TGLExt.V350GateContract` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350GateContract.lean)

**def** `TGLExt.V350Gate.checkedConverse`

> Exact type bridges, independent of the names read by the Python parser.

```lean
def checkedConverse : (P : SiteProfile) → ConverseClauseContract P :=
  qgConverse_JMJ_contains_commutant
```

**def** `TGLExt.V350Gate.checkedModular`

```lean
def checkedModular : ModularRealizationCertificate :=
  qgFrontier_modularRealization
```

**def** `TGLExt.V350Gate.checkedActIII`

```lean
def checkedActIII : ModularRealizationCertificate :=
  qgPrice_towerActIII_inhabitantConstructed
```

### `TGLExt.V350GeneratedEquivariance` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350GeneratedEquivariance.lean)

**theorem** `TGLV350.Regular.centralizer_transport` (proof elided · prova elidida)

> An actual star-algebra equivalence transports the star commutant.

```lean
theorem centralizer_transport (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (S : Set (H →L[ℂ] H)) (B : H →L[ℂ] H) :
    e B ∈ StarSubalgebra.centralizer ℂ (e '' S) ↔ B ∈ StarSubalgebra.centralizer ℂ S := …
```

**theorem** `TGLV350.Regular.centralizer_image` (proof elided · prova elidida)

```lean
theorem centralizer_image (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (S : Set (H →L[ℂ] H)) :
    e '' ((StarSubalgebra.centralizer ℂ S) : Set (H →L[ℂ] H)) =
      ((StarSubalgebra.centralizer ℂ (e '' S)) : Set (H →L[ℂ] H)) := …
```

**theorem** `TGLV350.Regular.generated_transport` (proof elided · prova elidida)

> Bicommutant generation is preserved, with no topological closure assumption.

```lean
theorem generated_transport (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (S : Set (H →L[ℂ] H)) (A : H →L[ℂ] H) :
    e A ∈ generatedAlgebra (e '' S) ↔ A ∈ generatedAlgebra S := …
```

**theorem** `TGLV350.Regular.generated_maps_into` (proof elided · prova elidida)

```lean
theorem generated_maps_into (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (S : Set (H →L[ℂ] H)) (hS : ∀ A ∈ S, e A ∈ generatedAlgebra S)
    {A : H →L[ℂ] H} (hA : A ∈ generatedAlgebra S) : e A ∈ generatedAlgebra S := …
```

**def** `TGLV350.Regular.generatedAutomorphism`

> Restrictions require both forward and inverse preservation of the generators.

```lean
def generatedAutomorphism (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (S : Set (H →L[ℂ] H))
    (hS : ∀ A ∈ S, e A ∈ generatedAlgebra S)
    (hSi : ∀ A ∈ S, e.symm A ∈ generatedAlgebra S) :
    (generatedAlgebra S).toStarSubalgebra ≃⋆ₐ[ℂ] (generatedAlgebra S).toStarSubalgebra where
  toFun A := ⟨e A, generated_maps_into e S hS A.property⟩
  invFun A := ⟨e.symm A, generated_maps_into e.symm S hSi A.property⟩
  left_inv A := Subtype.ext (e.symm_apply_apply A)
  right_inv A := Subtype.ext (e.apply_symm_apply A)
  map_mul' A B := Subtype.ext (e.map_mul A B)
  map_add' A B := Subtype.ext (e.map_add A B)
  map_smul' c A := Subtype.ext (e.map_smul' c (A : H →L[ℂ] H))
  map_star' A := Subtype.ext (map_star e (A : H →L[ℂ] H))
```

**theorem** `TGLV350.Regular.generatedAutomorphism_apply` (proof elided · prova elidida)

```lean
theorem generatedAutomorphism_apply (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (S : Set (H →L[ℂ] H))
    (hS : ∀ A ∈ S, e A ∈ generatedAlgebra S)
    (hSi : ∀ A ∈ S, e.symm A ∈ generatedAlgebra S)
    (A : (generatedAlgebra S).toStarSubalgebra) :
    ((generatedAutomorphism e S hS hSi A) : H →L[ℂ] H) = e A := …
```

### `TGLExt.V350GraphCoreNormTransfer` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350GraphCoreNormTransfer.lean)

**theorem** `TGLV350.Regular.graphCore_norm_extension` (proof elided · prova elidida)

> Equal graph-coordinate norms on a core transfer domain membership to a closed map.
> No boundedness of S or T and no equality of their values is assumed.

```lean
theorem graphCore_norm_extension
    (hd : DenseRange (realGraphInclusion D S C hCD))
    (hc : IsClosed (Set.range (fun x : E => ((x : H),T x))))
    (hn : ∀ u : C, ‖S (Submodule.inclusion hCD u)‖ = ‖T (Submodule.inclusion hCE u)‖) :
    ∀ x : D, ∃ y : E, (y : H)=(x : H) ∧ ‖S x‖=‖T y‖ := …
```

**theorem** `TGLV350.Regular.graphCore_norm_domain_transfer` (proof elided · prova elidida)

```lean
theorem graphCore_norm_domain_transfer
    (hd : DenseRange (realGraphInclusion D S C hCD))
    (hc : IsClosed (Set.range (fun x : E => ((x : H),T x))))
    (hn : ∀ u : C, ‖S (Submodule.inclusion hCD u)‖ = ‖T (Submodule.inclusion hCE u)‖) :
    D ≤ E := …
```

