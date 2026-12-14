<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 54 of 138 · parte 54 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_053.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_055.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V350PositiveFormCone` · v357 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PositiveFormCone.lean)

**theorem** `TGLV350.Regular.ClosedPositiveForm.ext` (proof elided · prova elidida)

```lean
@[ext] theorem ClosedPositiveForm.ext (Q R : ClosedPositiveForm H)
    (h : ∀ v, Q.value v = R.value v) : Q = R := …
```

**def** `TGLV350.Regular.ClosedPositiveForm.zeroForm`

```lean
def ClosedPositiveForm.zeroForm : ClosedPositiveForm H where
  value := fun _ => 0
  map_zero := rfl
  map_smul := by intros; simp
  parallelogram := by intros; simp
  lowerSemicontinuous := lowerSemicontinuous_const
```

**def** `TGLV350.Regular.ClosedPositiveForm.addForm`

```lean
def ClosedPositiveForm.addForm (Q R : ClosedPositiveForm H) : ClosedPositiveForm H where
  value := fun v => Q.value v + R.value v
  map_zero := by rw [Q.map_zero,R.map_zero,add_zero]
  map_smul := by intro c v; rw [Q.map_smul,R.map_smul,mul_add]
  parallelogram := by
    intro v w
    calc
      _ = (Q.value (v+w) + Q.value (v-w)) + (R.value (v+w) + R.value (v-w)) := by ac_rfl
      _ = _ := by rw [Q.parallelogram,R.parallelogram]; ring
  lowerSemicontinuous := Q.lowerSemicontinuous.add R.lowerSemicontinuous
```

**def** `TGLV350.Regular.ClosedPositiveForm.scaleForm`

> Only finite nonnegative scalars are used; zero times infinity is handled
> by ENNReal multiplication, without taking toReal.

```lean
def ClosedPositiveForm.scaleForm (r : ℝ≥0) (Q : ClosedPositiveForm H) : ClosedPositiveForm H where
  value := fun v => (r : ℝ≥0∞) * Q.value v
  map_zero := by rw [Q.map_zero,mul_zero]
  map_smul := by intro c v; rw [Q.map_smul]; ac_rfl
  parallelogram := by intro v w; rw [← mul_add,Q.parallelogram]; ring
  lowerSemicontinuous :=
    (ENNReal.continuous_const_mul ENNReal.coe_ne_top).comp_lowerSemicontinuous
      Q.lowerSemicontinuous (fun _ _ h => mul_le_mul_right h (r : ℝ≥0∞))
```

**def** `TGLV350.Regular.ClosedPositiveForm.precompose`

```lean
def ClosedPositiveForm.precompose (Q : ClosedPositiveForm H) (B : H →L[ℂ] H) :
    ClosedPositiveForm H where
  value := fun v => Q.value (B v)
  map_zero := by rw [_root_.map_zero,Q.map_zero]
  map_smul := by intro c v; rw [_root_.map_smul,Q.map_smul]
  parallelogram := by intro v w; rw [map_add,map_sub,Q.parallelogram]
  lowerSemicontinuous := Q.lowerSemicontinuous.comp B.continuous
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.ext` (proof elided · prova elidida)

```lean
@[ext] theorem AffiliatedPositiveForm.ext {N : VonNeumannAlgebra H}
    (Q R : AffiliatedPositiveForm N) (h : ∀ v, Q.value v = R.value v) : Q = R := …
```

**instance** `(instance)`

```lean
instance (N : VonNeumannAlgebra H) : PartialOrder (AffiliatedPositiveForm N) :=
  PartialOrder.lift (fun Q => Q.value) (fun _ _ h => AffiliatedPositiveForm.ext _ _ (congrFun h))
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.le_iff` (proof elided · prova elidida)

```lean
theorem AffiliatedPositiveForm.le_iff {N : VonNeumannAlgebra H}
    (Q R : AffiliatedPositiveForm N) : Q ≤ R ↔ ∀ v, Q.value v ≤ R.value v := …
```

**def** `TGLV350.Regular.AffiliatedPositiveForm.zeroForm`

```lean
def AffiliatedPositiveForm.zeroForm (N : VonNeumannAlgebra H) : AffiliatedPositiveForm N where
  toClosedPositiveForm := ClosedPositiveForm.zeroForm
  unitary_commutant_invariant := by intros; rfl
```

**def** `TGLV350.Regular.AffiliatedPositiveForm.addForm`

```lean
def AffiliatedPositiveForm.addForm {N : VonNeumannAlgebra H}
    (Q R : AffiliatedPositiveForm N) : AffiliatedPositiveForm N where
  toClosedPositiveForm := Q.toClosedPositiveForm.addForm R.toClosedPositiveForm
  unitary_commutant_invariant := by
    intro U hU v
    change Q.value (U.val v) + R.value (U.val v) = Q.value v + R.value v
    rw [Q.unitary_commutant_invariant U hU,R.unitary_commutant_invariant U hU]
```

**def** `TGLV350.Regular.AffiliatedPositiveForm.scaleForm`

```lean
def AffiliatedPositiveForm.scaleForm {N : VonNeumannAlgebra H}
    (r : ℝ≥0) (Q : AffiliatedPositiveForm N) : AffiliatedPositiveForm N where
  toClosedPositiveForm := Q.toClosedPositiveForm.scaleForm r
  unitary_commutant_invariant := by
    intro U hU v
    change (r : ℝ≥0∞) * Q.value (U.val v) = (r : ℝ≥0∞) * Q.value v
    rw [Q.unitary_commutant_invariant U hU]
```

**def** `TGLV350.Regular.AffiliatedPositiveForm.conjugate`

```lean
def AffiliatedPositiveForm.conjugate {N : VonNeumannAlgebra H}
    (Q : AffiliatedPositiveForm N) (B : H →L[ℂ] H) (hB : B ∈ N) : AffiliatedPositiveForm N where
  toClosedPositiveForm := Q.toClosedPositiveForm.precompose B
  unitary_commutant_invariant := by
    intro U hU v
    change Q.value (B (U.val v)) = Q.value (B v)
    have he : B (U.val v) = U.val (B v) :=
      (congrArg (fun T : H →L[ℂ] H => T v) (hU B hB)).symm
    rw [he,Q.unitary_commutant_invariant U hU]
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.add_comm` (proof elided · prova elidida)

```lean
theorem AffiliatedPositiveForm.add_comm {N : VonNeumannAlgebra H}
    (Q R : AffiliatedPositiveForm N) : Q.addForm R = R.addForm Q := …
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.add_assoc` (proof elided · prova elidida)

```lean
theorem AffiliatedPositiveForm.add_assoc {N : VonNeumannAlgebra H}
    (Q R S : AffiliatedPositiveForm N) : (Q.addForm R).addForm S = Q.addForm (R.addForm S) := …
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.zero_add` (proof elided · prova elidida)

```lean
theorem AffiliatedPositiveForm.zero_add {N : VonNeumannAlgebra H}
    (Q : AffiliatedPositiveForm N) : (AffiliatedPositiveForm.zeroForm N).addForm Q = Q := …
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.scale_laws` (proof elided · prova elidida)

```lean
theorem AffiliatedPositiveForm.scale_laws {N : VonNeumannAlgebra H}
    (r s : ℝ≥0) (Q R : AffiliatedPositiveForm N) :
    Q.scaleForm 1 = Q ∧ Q.scaleForm 0 = AffiliatedPositiveForm.zeroForm N ∧
    (Q.scaleForm s).scaleForm r = Q.scaleForm (r*s) ∧
    (Q.addForm R).scaleForm r = (Q.scaleForm r).addForm (R.scaleForm r) ∧
    Q.scaleForm (r+s) = (Q.scaleForm r).addForm (Q.scaleForm s) := …
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.zero_le` (proof elided · prova elidida)

```lean
theorem AffiliatedPositiveForm.zero_le {N : VonNeumannAlgebra H}
    (Q : AffiliatedPositiveForm N) : AffiliatedPositiveForm.zeroForm N ≤ Q := …
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.add_mono` (proof elided · prova elidida)

```lean
theorem AffiliatedPositiveForm.add_mono {N : VonNeumannAlgebra H}
    (Q R S T : AffiliatedPositiveForm N) (hQR : Q ≤ R) (hST : S ≤ T) :
    Q.addForm S ≤ R.addForm T := …
```

**theorem** `TGLV350.Regular.AffiliatedPositiveForm.scale_mono` (proof elided · prova elidida)

```lean
theorem AffiliatedPositiveForm.scale_mono {N : VonNeumannAlgebra H}
    (r : ℝ≥0) (Q R : AffiliatedPositiveForm N) (hQR : Q ≤ R) :
    Q.scaleForm r ≤ R.scaleForm r := …
```

### `TGLExt.V350PositiveResolvent` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PositiveResolvent.lean)

**def** `TGLV350.Regular.positiveResolvent`

> The bounded inverse of one plus a positive operator. Positivity is required
> in the theorems, not hidden in the definition.

```lean
def positiveResolvent (A : H →L[ℂ] H) : H →L[ℂ] H := Ring.inverse (1 + A)
```

**theorem** `TGLV350.Regular.one_add_strictlyPositive` (proof elided · prova elidida)

```lean
theorem one_add_strictlyPositive (A : H →L[ℂ] H) (hA : 0 ≤ A) :
    IsStrictlyPositive (1 + A) := …
```

**theorem** `TGLV350.Regular.positiveResolvent_left_inverse` (proof elided · prova elidida)

```lean
theorem positiveResolvent_left_inverse (A : H →L[ℂ] H) (hA : 0 ≤ A) :
    positiveResolvent A * (1 + A) = 1 := …
```

**theorem** `TGLV350.Regular.positiveResolvent_right_inverse` (proof elided · prova elidida)

```lean
theorem positiveResolvent_right_inverse (A : H →L[ℂ] H) (hA : 0 ≤ A) :
    (1 + A) * positiveResolvent A = 1 := …
```

**theorem** `TGLV350.Regular.positiveResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem positiveResolvent_nonneg (A : H →L[ℂ] H) (hA : 0 ≤ A) :
    0 ≤ positiveResolvent A := …
```

**theorem** `TGLV350.Regular.positiveResolvent_le_one` (proof elided · prova elidida)

```lean
theorem positiveResolvent_le_one (A : H →L[ℂ] H) (hA : 0 ≤ A) :
    positiveResolvent A ≤ 1 := …
```

**theorem** `TGLV350.Regular.positiveResolvent_antitone` (proof elided · prova elidida)

```lean
theorem positiveResolvent_antitone {A B : H →L[ℂ] H} (hA : 0 ≤ A) (hAB : A ≤ B) :
    positiveResolvent B ≤ positiveResolvent A := …
```

**theorem** `TGLV350.Regular.positiveResolvent_injective` (proof elided · prova elidida)

```lean
theorem positiveResolvent_injective (A : H →L[ℂ] H) (hA : 0 ≤ A) :
    Function.Injective (positiveResolvent A) := …
```

**theorem** `TGLV350.Regular.positiveResolvent_mem` (proof elided · prova elidida)

> A bicommutant contains the resolvent of each of its positive elements.

```lean
theorem positiveResolvent_mem (N : VonNeumannAlgebra H) (A : H →L[ℂ] H)
    (hmem : A ∈ N) (hA : 0 ≤ A) : positiveResolvent A ∈ N := …
```

**theorem** `TGLV350.Regular.vonNeumann_antitone_contraction_limit` (proof elided · prova elidida)

> A decreasing family of positive contractions has a strong infimum in the same
> von Neumann algebra. No uniform positive lower bound is assumed.

```lean
theorem vonNeumann_antitone_contraction_limit (N : VonNeumannAlgebra H)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (F : ι → (H →L[ℂ] H)) (hmem : ∀ i, F i ∈ N)
    (hpos : ∀ i, 0 ≤ F i) (hone : ∀ i, F i ≤ 1) (hanti : Antitone F) :
    ∃ R : H →L[ℂ] H, R ∈ N ∧ 0 ≤ R ∧ R ≤ 1 ∧
      (∀ v, Tendsto (fun i => F i v) atTop (𝓝 (R v))) ∧ IsGLB (Set.range F) R := …
```

### `TGLExt.V350PositiveRootIntertwining` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PositiveRootIntertwining.lean)

**theorem** `TGLV350.Regular.real_cfc_intertwines` (proof elided · prova elidida)

> Continuous functional calculus transports an intertwiner between two
> different self-adjoint operators, using their common compact spectral union.

```lean
theorem real_cfc_intertwines (A B U : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) (h : A*U=U*B)
    (f : ℝ → ℝ) (hf : Continuous f) : cfc f A * U = U * cfc f B := …
```

**theorem** `TGLV350.Regular.positive_sqrt_intertwines` (proof elided · prova elidida)

```lean
theorem positive_sqrt_intertwines (A B U : H →L[ℂ] H)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (h : A*U=U*B) :
    CFC.sqrt A * U = U * CFC.sqrt B := …
```

**theorem** `TGLV350.Regular.positive_square_intertwines_roots` (proof elided · prova elidida)

```lean
theorem positive_square_intertwines_roots (A B U : H →L[ℂ] H)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (h : (A*A)*U=U*(B*B)) : A*U=U*B := …
```

### `TGLExt.V350PositiveSurjectiveResolvent` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PositiveSurjectiveResolvent.lean)

**theorem** `TGLV350.Regular.positive_surjective_resolvent_domain_dense` (proof elided · prova elidida)

```lean
theorem positive_surjective_resolvent_domain_dense : Dense (T.domain : Set H) := …
```

**theorem** `TGLV350.Regular.positive_surjective_resolvent_selfadjoint` (proof elided · prova elidida)

> Positivity gives density; full range of I+T eliminates any adjoint extension.
> This proves self-adjointness, not merely symmetry of a prescribed domain.

```lean
theorem positive_surjective_resolvent_selfadjoint (hs : T.IsFormalAdjoint T) :
    IsSelfAdjoint T := …
```

### `TGLExt.V350RealGraphCore` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RealGraphCore.lean)

**instance** `TGLV350.Regular.realGraphHilbert`

```lean
local instance realGraphHilbert : InnerProductSpace ℝ H := InnerProductSpace.complexToReal
```

**def** `TGLV350.Regular.antilinearRealMap`

> Real restriction of a conjugate-linear map, without making it complex linear.

```lean
def antilinearRealMap (A : D →ₛₗ[starRingEnd ℂ] H) : D →ₗ[ℝ] H where
  toFun := A
  map_add' := A.map_add
  map_smul' := by
    intro r x
    have h := A.map_smulₛₗ (r : ℂ) x
    simpa using h
```

**def** `TGLV350.Regular.realL2Graph`

```lean
def realL2Graph : Submodule ℝ (WithLp 2 (H × H)) where
  carrier := {p | ∃ x : D, ofLp p=((x : H),S x)}
  zero_mem' := ⟨0,by simp; rfl⟩
  add_mem' := by
    rintro p q ⟨x,hx⟩ ⟨y,hy⟩
    refine ⟨x+y,?_⟩
    change ofLp p+ofLp q=_
    rw [hx,hy,map_add]
    rfl
  smul_mem' := by
    rintro r p ⟨x,hx⟩
    refine ⟨r • x,?_⟩
    change r • ofLp p=_
    rw [hx,map_smul]
    rfl
```

**theorem** `TGLV350.Regular.realL2Graph_closed` (proof elided · prova elidida)

```lean
theorem realL2Graph_closed (hc : IsClosed (Set.range (fun x : D => ((x : H),S x)))) :
    IsClosed (realL2Graph D S : Set (WithLp 2 (H × H))) := …
```

**def** `TGLV350.Regular.realGraphInclusion`

```lean
def realGraphInclusion (C : Submodule ℂ H) (hCD : C ≤ D) :
    C →ₗ[ℝ] realL2Graph D S where
  toFun x := ⟨toLp 2 ((x : H),S (Submodule.inclusion hCD x)),
    ⟨Submodule.inclusion hCD x,rfl⟩⟩
  map_add' := by
    intro x y
    apply Subtype.ext
    change toLp 2 ((x : H)+(y : H),S (Submodule.inclusion hCD (x+y))) = _
    rw [map_add,map_add]
    rfl
  map_smul' := by
    intro r x
    apply Subtype.ext
    change toLp 2 (r • (x : H),S (Submodule.inclusion hCD (r • x))) = _
    have hi : Submodule.inclusion hCD (r • x)=r • Submodule.inclusion hCD x := rfl
    rw [hi,map_smul]
    rfl
```

**theorem** `TGLV350.Regular.realGraphInclusion_dense` (proof elided · prova elidida)

> A full weak resolvent family inside C makes C a core in the graph norm.
> The real graph may come from either a linear or an antilinear operator.

```lean
theorem realGraphInclusion_dense (C : Submodule ℂ H) (hCD : C ≤ D)
    (hc : IsClosed (Set.range (fun x : D => ((x : H),S x))))
    (hr : ∀ z : H, ∃ u : C, ∀ x : D,
      inner ℝ (x : H) (u : H)+inner ℝ (S x) (S (Submodule.inclusion hCD u)) =
        inner ℝ (x : H) z) : DenseRange (realGraphInclusion D S C hCD) := …
```

**theorem** `TGLV350.Regular.realGraphCore_sequence` (proof elided · prova elidida)

> Core density yields sequences converging in both graph coordinates.

```lean
theorem realGraphCore_sequence (C : Submodule ℂ H) (hCD : C ≤ D)
    (hd : DenseRange (realGraphInclusion D S C hCD)) (x : D) :
    ∃ u : ℕ → C, Tendsto (fun n => (u n : H)) atTop (𝓝 (x : H)) ∧
      Tendsto (fun n => S (Submodule.inclusion hCD (u n))) atTop (𝓝 (S x)) := …
```

### `TGLExt.V350RealPhaseVariational` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RealPhaseVariational.lean)

**def** `TGLV350.Regular.phaseRealMap`

> Conjugating the scalar places lambda in the first inner-product factor.

```lean
def phaseRealMap (z : ℂ) : H →L[ℝ] H :=
  ((star z) • ContinuousLinearMap.id ℂ H).restrictScalars ℝ
```

**def** `TGLV350.Regular.phaseCompression`

```lean
def phaseCompression (K : Submodule ℝ H) [CompleteSpace K] (z : ℂ) : K →L[ℝ] K :=
  K.orthogonalProjectionOnto.comp ((phaseRealMap z).comp K.subtypeL)
```

**def** `TGLV350.Regular.phaseVariationalForm`

> A bounded real bilinear form. Symmetry is neither assumed nor asserted.

```lean
def phaseVariationalForm (K : Submodule ℝ H) [CompleteSpace K] (z : ℂ) :
    K →L[ℝ] K →L[ℝ] ℝ :=
  (innerSL ℝ).comp (phaseCompression K z)
```

**theorem** `TGLV350.Regular.phaseVariationalForm_apply` (proof elided · prova elidida)

```lean
theorem phaseVariationalForm_apply (K : Submodule ℝ H) [CompleteSpace K]
    (z : ℂ) (x y : K) :
    phaseVariationalForm K z x y = (z * inner ℂ (x : H) (y : H)).re := …
```

**theorem** `TGLV350.Regular.phaseVariationalForm_diagonal` (proof elided · prova elidida)

```lean
theorem phaseVariationalForm_diagonal (K : Submodule ℝ H) [CompleteSpace K]
    (z : ℂ) (x : K) : phaseVariationalForm K z x x = z.re * ‖x‖ ^ 2 := …
```

**theorem** `TGLV350.Regular.phaseVariationalForm_coercive` (proof elided · prova elidida)

> Positive real part gives coercivity, including nonreal lambda.

```lean
theorem phaseVariationalForm_coercive (K : Submodule ℝ H) [CompleteSpace K]
    (z : ℂ) (hz : 0 < z.re) : IsCoercive (phaseVariationalForm K z) := …
```

**def** `TGLV350.Regular.phaseVariationalSolution`

> Lax-Milgram solves the real variational equation on the same closed K.

```lean
def phaseVariationalSolution (K : Submodule ℝ H) [CompleteSpace K]
    (z : ℂ) (hz : 0 < z.re) : H →L[ℝ] K :=
  (phaseVariationalForm_coercive K z hz).continuousLinearEquivOfBilin.symm.toContinuousLinearMap.comp
    K.orthogonalProjectionOnto
```

**theorem** `TGLV350.Regular.phaseVariationalSolution_equation` (proof elided · prova elidida)

```lean
theorem phaseVariationalSolution_equation (K : Submodule ℝ H) [CompleteSpace K]
    (z : ℂ) (hz : 0 < z.re) (x : H) (v : K) :
    (inner ℂ x (v : H)).re =
      (z * inner ℂ (phaseVariationalSolution K z hz x : H) (v : H)).re := …
```

**theorem** `TGLV350.Regular.phaseVariationalSolution_unique` (proof elided · prova elidida)

```lean
theorem phaseVariationalSolution_unique (K : Submodule ℝ H) [CompleteSpace K]
    (z : ℂ) (hz : 0 < z.re) (x : H) (u : K)
    (hu : ∀ v : K, (inner ℂ x (v : H)).re = (z * inner ℂ (u : H) (v : H)).re) :
    u = phaseVariationalSolution K z hz x := …
```

**theorem** `TGLV350.Regular.phaseVariationalSolution_bound` (proof elided · prova elidida)

> This controls the solution vector, not the associated multiplication operator.

```lean
theorem phaseVariationalSolution_bound (K : Submodule ℝ H) [CompleteSpace K]
    (z : ℂ) (hz : 0 < z.re) (x : H) :
    z.re * ‖phaseVariationalSolution K z hz x‖ ≤ ‖x‖ := …
```

**theorem** `TGLV350.Regular.phaseVariationalSolution_unit_real_bound` (proof elided · prova elidida)

```lean
theorem phaseVariationalSolution_unit_real_bound (K : Submodule ℝ H) [CompleteSpace K]
    (z : ℂ) (hz : z.re = 1) (x : H) :
    ‖phaseVariationalSolution K z (by rw [hz]; norm_num) x‖ ≤ ‖x‖ := …
```

**theorem** `TGLV350.Regular.phaseVariationalSolution_one` (proof elided · prova elidida)

```lean
theorem phaseVariationalSolution_one (K : Submodule ℝ H) [CompleteSpace K] (x : H) :
    phaseVariationalSolution K 1 (by norm_num) x = K.orthogonalProjectionOnto x := …
```

### `TGLExt.V350ReducingBicommutantLift` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ReducingBicommutantLift.lean)

**def** `TGLV350.Regular.reducingBicommutantLift`

> Extension along the dense commutant orbit. Theorems below supply its bound;
> the definition alone is not a membership or existence certificate.

```lean
def reducingBicommutantLift (M : VonNeumannAlgebra H)
    (S : Submodule ℂ H) [CompleteSpace S] (B : S →L[ℂ] S) (v : S) : H →L[ℂ] H :=
  (vectorOrbitLinear M.commutant (B v).val).extendOfNorm
    (vectorOrbitLinear M.commutant v.val)
```

**theorem** `TGLV350.Regular.reducingBicommutantLift_apply` (proof elided · prova elidida)

```lean
theorem reducingBicommutantLift_apply (D : M.commutant.toStarSubalgebra) :
    reducingBicommutantLift M S B v (D.val v.val) = D.val (B v).val := …
```

**theorem** `TGLV350.Regular.reducingBicommutantLift_norm` (proof elided · prova elidida)

```lean
theorem reducingBicommutantLift_norm : ‖reducingBicommutantLift M S B v‖ ≤ ‖B‖ := …
```

**theorem** `TGLV350.Regular.reducingBicommutantLift_mem` (proof elided · prova elidida)

```lean
theorem reducingBicommutantLift_mem : reducingBicommutantLift M S B v ∈ M := …
```

**theorem** `TGLV350.Regular.reducingCommutant_projectedOrbit_dense` (proof elided · prova elidida)

```lean
theorem reducingCommutant_projectedOrbit_dense :
    DenseRange (fun D : M.commutant.toStarSubalgebra =>
      S.orthogonalProjectionOnto (D.val v.val)) := …
```

**theorem** `TGLV350.Regular.reducingBicommutantLift_restrict` (proof elided · prova elidida)

```lean
theorem reducingBicommutantLift_restrict :
    reducingStarRepresentation M.toStarSubalgebra.subtype S hS
      ⟨reducingBicommutantLift M S B v,reducingBicommutantLift_mem M S hS B hB v hsep⟩ = B := …
```

**theorem** `TGLV350.Regular.reducingBicommutant_has_preimage` (proof elided · prova elidida)

> A separating vector inside a reducing subspace yields an actual ambient
> preimage of every restricted bicommutant operator, with controlled norm.

```lean
theorem reducingBicommutant_has_preimage :
    ∃ a : M.toStarSubalgebra,
      reducingStarRepresentation M.toStarSubalgebra.subtype S hS a = B ∧ ‖a.val‖ ≤ ‖B‖ := …
```

### `TGLExt.V350ReducingCommutantCompression` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ReducingCommutantCompression.lean)

**def** `TGLV350.Regular.reducingOperatorCompression`

> Compression of an arbitrary ambient operator; no multiplicativity is asserted.

```lean
def reducingOperatorCompression (S : Submodule ℂ H) [CompleteSpace S]
    (D : H →L[ℂ] H) : S →L[ℂ] S :=
  S.orthogonalProjectionOnto.comp (D.comp S.subtypeL)
```

**theorem** `TGLV350.Regular.reducingCommutant_column_intertwines` (proof elided · prova elidida)

```lean
theorem reducingCommutant_column_intertwines
    (M : VonNeumannAlgebra H) (S : Submodule ℂ H) [CompleteSpace S]
    (hS : ∀ a : M.toStarSubalgebra, ∀ v ∈ S, a.val v ∈ S)
    (D : H →L[ℂ] H) (hD : D ∈ M.commutant) (a : M.toStarSubalgebra) :
    (D.comp S.subtypeL).comp (reducingStarRepresentation M.toStarSubalgebra.subtype S hS a) =
      a.val.comp (D.comp S.subtypeL) := …
```

**theorem** `TGLV350.Regular.reducingCommutant_compression_commutes` (proof elided · prova elidida)

```lean
theorem reducingCommutant_compression_commutes
    (M : VonNeumannAlgebra H) (S : Submodule ℂ H) [CompleteSpace S]
    (hS : ∀ a : M.toStarSubalgebra, ∀ v ∈ S, a.val v ∈ S)
    (D : H →L[ℂ] H) (hD : D ∈ M.commutant) (a : M.toStarSubalgebra) :
    Commute (reducingOperatorCompression S D)
      (reducingStarRepresentation M.toStarSubalgebra.subtype S hS a) := …
```

**theorem** `TGLV350.Regular.reducingCommutant_gram_commutes` (proof elided · prova elidida)

```lean
theorem reducingCommutant_gram_commutes
    (M : VonNeumannAlgebra H) (S : Submodule ℂ H) [CompleteSpace S]
    (hS : ∀ a : M.toStarSubalgebra, ∀ v ∈ S, a.val v ∈ S)
    (D : H →L[ℂ] H) (hD : D ∈ M.commutant) (a : M.toStarSubalgebra) :
    Commute ((D.comp S.subtypeL).adjoint.comp (D.comp S.subtypeL))
      (reducingStarRepresentation M.toStarSubalgebra.subtype S hS a) := …
```

**theorem** `TGLV350.Regular.reducingBicommutant_orbit_bound` (proof elided · prova elidida)

> The estimate on the commutant orbit which makes the bicommutant lift bounded.
> The hypothesis refers to the actual restricted image, not to an assumed closed image.

```lean
theorem reducingBicommutant_orbit_bound
    (M : VonNeumannAlgebra H) (S : Submodule ℂ H) [CompleteSpace S]
    (hS : ∀ a : M.toStarSubalgebra, ∀ v ∈ S, a.val v ∈ S)
    (B : S →L[ℂ] S)
    (hB : ∀ Q : S →L[ℂ] S,
      (∀ a : M.toStarSubalgebra,
        Commute Q (reducingStarRepresentation M.toStarSubalgebra.subtype S hS a)) →
      Commute B Q)
    (D : H →L[ℂ] H) (hD : D ∈ M.commutant) (v : S) :
    ‖D (B v).val‖ ≤ ‖B‖ * ‖D v.val‖ := …
```

### `TGLExt.V350ReducingCommutantTransport` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ReducingCommutantTransport.lean)

**def** `TGLV350.Regular.reducingOperatorExtension`

> Extension by zero on the orthogonal complement, not an algebra homomorphism.

```lean
def reducingOperatorExtension (S : Submodule ℂ H) [CompleteSpace S]
    (T : S →L[ℂ] S) : H →L[ℂ] H :=
  S.subtypeL.comp (T.comp S.orthogonalProjectionOnto)
```

**theorem** `TGLV350.Regular.reducing_projection_intertwines` (proof elided · prova elidida)

```lean
theorem reducing_projection_intertwines
    (ρ : A →⋆ₐ[ℂ] (H →L[ℂ] H)) (S : Submodule ℂ H) [CompleteSpace S]
    (h : ∀ a, ∀ v ∈ S, ρ a v ∈ S) (a : A) (x : H) :
    S.orthogonalProjectionOnto (ρ a x) =
      reducingStarRepresentation ρ S h a (S.orthogonalProjectionOnto x) := …
```

**theorem** `TGLV350.Regular.reducingOperatorExtension_commutes_iff` (proof elided · prova elidida)

```lean
theorem reducingOperatorExtension_commutes_iff
    (ρ : A →⋆ₐ[ℂ] (H →L[ℂ] H)) (S : Submodule ℂ H) [CompleteSpace S]
    (h : ∀ a, ∀ v ∈ S, ρ a v ∈ S) (T : S →L[ℂ] S) (a : A) :
    Commute (reducingOperatorExtension S T) (ρ a) ↔
      Commute T (reducingStarRepresentation ρ S h a) := …
```

**theorem** `TGLV350.Regular.reducing_commutation_from_generators` (proof elided · prova elidida)

> Generator commutation transfers through a reducing restriction.
> The ambient generation premise must be discharged for the actual representation.

```lean
theorem reducing_commutation_from_generators
    (ρ : A →⋆ₐ[ℂ] (H →L[ℂ] H)) (S : Submodule ℂ H) [CompleteSpace S]
    (h : ∀ a, ∀ v ∈ S, ρ a v ∈ S) (G : Set A)
    (hgen : ∀ T : H →L[ℂ] H,
      (∀ g ∈ G, Commute T (ρ g)) → ∀ a, Commute T (ρ a))
    (T : S →L[ℂ] S)
    (hT : ∀ g ∈ G, Commute T (reducingStarRepresentation ρ S h g)) :
    ∀ a, Commute T (reducingStarRepresentation ρ S h a) := …
```

### `TGLExt.V350ReducingStarRepresentation` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ReducingStarRepresentation.lean)

**def** `TGLV350.Regular.reducingStarRepresentation`

> Restriction to a complete invariant subspace of a star representation.
> Invariance is required for every algebra element, hence also for adjoints.

```lean
def reducingStarRepresentation (ρ : A →⋆ₐ[ℂ] (H →L[ℂ] H))
    (S : Submodule ℂ H) [CompleteSpace S]
    (h : ∀ a, ∀ v ∈ S, ρ a v ∈ S) : A →⋆ₐ[ℂ] (S →L[ℂ] S) where …
```

### `TGLExt.V350RegularApproximation` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularApproximation.lean)

**def** `TGLV350.Regular.regularBundledUnitary`

```lean
def regularBundledUnitary (P : TGLExt.SiteProfile) (t : ℝ) :
    unitary (RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P)) :=
  ⟨regularUnitary P t, Unitary.mem_iff.mpr (regular_unitary P t)⟩
```

**theorem** `TGLV350.Regular.regular_norm_map` (proof elided · prova elidida)

```lean
theorem regular_norm_map (P : TGLExt.SiteProfile) (t : ℝ)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    ‖regularUnitary P t v‖ = ‖v‖ := …
```

**def** `TGLV350.Regular.regularIntegralFamily`

```lean
def regularIntegralFamily (P : TGLExt.SiteProfile) :
    StrongIntegral.Family (H := RegularHilbert (TGLExt.TowerHilbert P)) where
  op := regularUnitary P
  continuous_apply := regular_strongly_continuous P
  bound := 1
  bound_nonneg := zero_le_one
  norm_bound := fun t => ContinuousLinearMap.opNorm_le_bound _ zero_le_one
    (fun v => by rw [regular_norm_map, one_mul])
```

**def** `TGLV350.Regular.regularAverage`

> One-sided normalized averages of the actual regular unitaries. The value
> at h=0 is zero; convergence is asserted on the punctured neighborhood.

```lean
def regularAverage (P : TGLExt.SiteProfile) (h : ℝ) :
    RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P) :=
  (h⁻¹ : ℝ) • StrongIntegral.operatorIntegral (regularIntegralFamily P) 0 h
```

**theorem** `TGLV350.Regular.regularAverage_apply` (proof elided · prova elidida)

```lean
theorem regularAverage_apply (P : TGLExt.SiteProfile) (h : ℝ)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    regularAverage P h v = h⁻¹ • ∫ t in 0..h, regularUnitary P t v := …
```

**theorem** `TGLV350.Regular.regularAverage_mem` (proof elided · prova elidida)

```lean
theorem regularAverage_mem (P : TGLExt.SiteProfile) (h : ℝ) :
    regularAverage P h ∈ regularCoreAlgebra P := …
```

**theorem** `TGLV350.Regular.regularAverage_norm_le_one` (proof elided · prova elidida)

```lean
theorem regularAverage_norm_le_one (P : TGLExt.SiteProfile) (h : ℝ) :
    ‖regularAverage P h‖ ≤ 1 := …
```

**theorem** `TGLV350.Regular.regularAverage_tendsto_identity` (proof elided · prova elidida)

> The fundamental theorem of calculus gives strong convergence without
> operator-norm continuity of the unitary group.

```lean
theorem regularAverage_tendsto_identity (P : TGLExt.SiteProfile)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    Tendsto (fun h : ℝ => regularAverage P h v) (𝓝[≠] 0) (𝓝 v) := …
```

**theorem** `TGLV350.Regular.regularAverage_mul_tendsto` (proof elided · prova elidida)

```lean
theorem regularAverage_mul_tendsto (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    Tendsto (fun h : ℝ => (A * regularAverage P h) v) (𝓝[≠] 0) (𝓝 (A v)) := …
```

**theorem** `TGLV350.Regular.dualAmbient_strongIntegral_apply` (proof elided · prova elidida)

```lean
theorem dualAmbient_strongIntegral_apply (s : ℝ)
    (F : StrongIntegral.Family (H := RegularHilbert H)) (a b : ℝ)
    (v : RegularHilbert H) :
    dualAmbient s (StrongIntegral.operatorIntegral F a b) v =
      ∫ t in a..b, dualAmbient s (F.op t) v := …
```

**theorem** `TGLV350.Regular.regularAverage_dual_apply` (proof elided · prova elidida)

> The dual orbit of the average is the Fourier-modulated vector integral
> of the same regular unitary group.

```lean
theorem regularAverage_dual_apply (P : TGLExt.SiteProfile) (s h : ℝ)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    dualAmbient s (regularAverage P h) v =
      h⁻¹ • ∫ t in 0..h, characterPhase s t • regularUnitary P t v := …
```

### `TGLExt.V350RegularCoreCommutant` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularCoreCommutant.lean)

**theorem** `TGLV350.Regular.mem_regularCommutant_of_generators` (proof elided · prova elidida)

> Commutation with the two star-closed generating families extends to N.
> The adjoint of the prospective commutant element is handled algebraically.

```lean
theorem mem_regularCommutant_of_generators (P : SiteProfile)
    (T : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hM : ∀ A ∈ theFactorObject P, T * fibre A = fibre A * T)
    (hU : ∀ t : ℝ, T * regularUnitary P t = regularUnitary P t * T) :
    T ∈ (regularCoreAlgebra P).commutant := …
```

**theorem** `TGLV350.Regular.twistedCommutantLift_mem` (proof elided · prova elidida)

```lean
theorem twistedCommutantLift_mem (P : SiteProfile)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hD : D ∈ (theFactorObject P).commutant) :
    operatorFieldLift (twistedCommutantField P D) ∈ (regularCoreAlgebra P).commutant := …
```

**theorem** `TGLV350.Regular.fibre_mem_regularCore_iff` (proof elided · prova elidida)

> A constant fibre in the regular core comes from the original base M.
> The test against every D in M' is made with a strongly continuous twisted
> field; equality in L² is reflected before evaluation at zero.

```lean
theorem fibre_mem_regularCore_iff (P : SiteProfile)
    (C : TowerHilbert P →L[ℂ] TowerHilbert P) :
    fibre C ∈ regularCoreAlgebra P ↔ C ∈ theFactorObject P := …
```

### `TGLExt.V350RegularDualAction` · v357 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularDualAction.lean)

**def** `TGLV350.Regular.dualImplementer`

```lean
def dualImplementer (s : ℝ) : unitary (RegularHilbert H →L[ℂ] RegularHilbert H) :=
  ⟨characterMultiplier s, by
    rw [Unitary.mem_iff]
    exact characterMultiplier_unitary s⟩
```

**def** `TGLV350.Regular.dualAmbient`

```lean
def dualAmbient (s : ℝ) :
    (RegularHilbert H →L[ℂ] RegularHilbert H) ≃⋆ₐ[ℂ]
      (RegularHilbert H →L[ℂ] RegularHilbert H) :=
  Unitary.conjStarAlgAut ℂ _ (dualImplementer s)
```

**theorem** `TGLV350.Regular.dualAmbient_apply` (proof elided · prova elidida)

```lean
theorem dualAmbient_apply (s : ℝ) (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualAmbient s A = characterMultiplier s * A * star (characterMultiplier (H := H) s) := …
```

**theorem** `TGLV350.Regular.dualAmbient_zero` (proof elided · prova elidida)

```lean
theorem dualAmbient_zero : dualAmbient (H := H) 0 = StarAlgEquiv.refl := …
```

**theorem** `TGLV350.Regular.dualAmbient_add` (proof elided · prova elidida)

```lean
theorem dualAmbient_add (s t : ℝ) :
    dualAmbient (H := H) (s+t) = (dualAmbient (H := H) s).trans (dualAmbient (H := H) t) := …
```

**theorem** `TGLV350.Regular.dualAmbient_symm` (proof elided · prova elidida)

```lean
theorem dualAmbient_symm (s : ℝ) :
    (dualAmbient (H := H) s).symm = dualAmbient (-s) := …
```

**theorem** `TGLV350.Regular.dualAmbient_fibre` (proof elided · prova elidida)

```lean
theorem dualAmbient_fibre (s : ℝ) (A : H →L[ℂ] H) : dualAmbient s (fibre A) = fibre A := …
```

**theorem** `TGLV350.Regular.dualAmbient_regular` (proof elided · prova elidida)

```lean
theorem dualAmbient_regular (P : SiteProfile) (s t : ℝ) :
    dualAmbient s (regularUnitary P t) = characterPhase s t • regularUnitary P t := …
```

**theorem** `TGLV350.Regular.dualAmbient_preserves_generators` (proof elided · prova elidida)

```lean
theorem dualAmbient_preserves_generators (P : SiteProfile) (s : ℝ) :
    ∀ A ∈ regularGenerators P, dualAmbient s A ∈ regularCoreAlgebra P := …
```

**def** `TGLV350.Regular.regularDualAction`

> The dual action is an automorphism of the whole generated algebra, not merely
> an assignment on a formal list of generators. No trace is supplied here.

```lean
def regularDualAction (P : SiteProfile) (s : ℝ) :
    (regularCoreAlgebra P).toStarSubalgebra ≃⋆ₐ[ℂ] (regularCoreAlgebra P).toStarSubalgebra :=
  generatedAutomorphism (dualAmbient s) (regularGenerators P)
    (dualAmbient_preserves_generators P s) (by
      rw [dualAmbient_symm]
      exact dualAmbient_preserves_generators P (-s))
```

**theorem** `TGLV350.Regular.regularDualAction_apply` (proof elided · prova elidida)

```lean
theorem regularDualAction_apply (P : SiteProfile) (s : ℝ)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    ((regularDualAction P s A) : RegularHilbert (TowerHilbert P) →L[ℂ]
      RegularHilbert (TowerHilbert P)) = dualAmbient s A := …
```

**theorem** `TGLV350.Regular.regularDualAction_zero` (proof elided · prova elidida)

```lean
theorem regularDualAction_zero (P : SiteProfile) : regularDualAction P 0 = StarAlgEquiv.refl := …
```

**theorem** `TGLV350.Regular.regularDualAction_add` (proof elided · prova elidida)

```lean
theorem regularDualAction_add (P : SiteProfile) (s t : ℝ) :
    regularDualAction P (s+t) = (regularDualAction P s).trans (regularDualAction P t) := …
```

**theorem** `TGLV350.Regular.regularDualAction_fixes_embedding` (proof elided · prova elidida)

```lean
theorem regularDualAction_fixes_embedding (P : SiteProfile) (s : ℝ)
    (A : (theFactorObject P).toStarSubalgebra) :
    regularDualAction P s (regularCoreEmbedding P A) = regularCoreEmbedding P A := …
```

**theorem** `TGLV350.Regular.characterMultiplier_jointly_continuous` (proof elided · prova elidida)

```lean
theorem characterMultiplier_jointly_continuous :
    Continuous (fun p : RegularHilbert H × ℝ => characterMultiplier p.2 p.1) := …
```

**theorem** `TGLV350.Regular.dualAmbient_strongly_continuous` (proof elided · prova elidida)

```lean
theorem dualAmbient_strongly_continuous
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (f : RegularHilbert H) :
    Continuous (fun s : ℝ => dualAmbient s A f) := …
```

**theorem** `TGLV350.Regular.dualAmbient_preserves_strong_continuity` (proof elided · prova elidida)

> Fixed dual automorphisms preserve strong continuity of arbitrary operator families.

```lean
theorem dualAmbient_preserves_strong_continuity {Z : Type} [TopologicalSpace Z]
    (s : ℝ) (A : Z → (RegularHilbert H →L[ℂ] RegularHilbert H))
    (hA : ∀ f : RegularHilbert H, Continuous (fun z => A z f))
    (f : RegularHilbert H) : Continuous (fun z => dualAmbient s (A z) f) := …
```

**theorem** `TGLV350.Regular.regularDualAction_strongly_continuous` (proof elided · prova elidida)

```lean
theorem regularDualAction_strongly_continuous (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (f : RegularHilbert (TowerHilbert P)) :
    Continuous (fun s : ℝ => (regularDualAction P s A).val f) := …
```

### `TGLExt.V350RegularFiniteWeight` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularFiniteWeight.lean)

**def** `TGLV350.Regular.regularOrbitCut`

> The actual Hilbert-valued regular orbit restricted to a finite interval.

```lean
def regularOrbitCut (P : TGLExt.SiteProfile) (h : ℝ)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    ℝ → RegularHilbert (TGLExt.TowerHilbert P) :=
  (Set.Ioc 0 h).indicator (fun t => regularUnitary P t v)
```

**theorem** `TGLV350.Regular.regularOrbitCut_memLp` (proof elided · prova elidida)

```lean
theorem regularOrbitCut_memLp (P : TGLExt.SiteProfile) (h : ℝ)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) (p : ℝ≥0∞) :
    MemLp (regularOrbitCut P h v) p := …
```

**theorem** `TGLV350.Regular.regularOrbitCut_integrable` (proof elided · prova elidida)

```lean
theorem regularOrbitCut_integrable (P : TGLExt.SiteProfile) (h : ℝ)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    Integrable (regularOrbitCut P h v) := …
```

**theorem** `TGLV350.Regular.regularOrbitCut_integral_norm_sq` (proof elided · prova elidida)

```lean
theorem regularOrbitCut_integral_norm_sq (P : TGLExt.SiteProfile) (h : ℝ) (hh : 0 < h)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    (∫ t : ℝ, ‖regularOrbitCut P h v t‖ ^ 2) = h * ‖v‖ ^ 2 := …
```

**theorem** `TGLV350.Regular.regularAverage_dual_fourier` (proof elided · prova elidida)

```lean
theorem regularAverage_dual_fourier (P : TGLExt.SiteProfile) (s h : ℝ) (hh : 0 < h)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    dualAmbient s (regularAverage P h) v =
      h⁻¹ • (𝓕 (regularOrbitCut P h v)) (s / (2 * Real.pi)) := …
```

**theorem** `TGLV350.Regular.regularAverage_dual_sq_integrable` (proof elided · prova elidida)

```lean
theorem regularAverage_dual_sq_integrable (P : TGLExt.SiteProfile) (h : ℝ) (hh : 0 < h)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    Integrable (fun s : ℝ => ‖dualAmbient s (regularAverage P h) v‖ ^ 2) := …
```

**theorem** `TGLV350.Regular.regularAverage_dual_integral_norm_sq` (proof elided · prova elidida)

```lean
theorem regularAverage_dual_integral_norm_sq (P : TGLExt.SiteProfile) (h : ℝ) (hh : 0 < h)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    (∫ s : ℝ, ‖dualAmbient s (regularAverage P h) v‖ ^ 2) =
      (2 * Real.pi) * h⁻¹ * ‖v‖ ^ 2 := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegrand_star_mul` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegrand_star_mul
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) (s : ℝ) :
    dualQuadraticIntegrand (star A * A) v s =
      ENNReal.ofReal (‖dualAmbient s A v‖ ^ 2) := …
```

**theorem** `TGLV350.Regular.regularAverage_dualQuadraticIntegral` (proof elided · prova elidida)

> Uniform finite form for the square of the averaging operator. The coefficient
> is 1/h with the already fixed dual Haar convention, not an imposed normalization.

```lean
theorem regularAverage_dualQuadraticIntegral (P : TGLExt.SiteProfile) (h : ℝ) (hh : 0 < h)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    dualQuadraticIntegral (star (regularAverage P h) * regularAverage P h) v =
      ENNReal.ofReal (h⁻¹ * ‖v‖ ^ 2) := …
```

**theorem** `TGLV350.Regular.regularAverage_dualQuadraticIntegral_lt_top` (proof elided · prova elidida)

```lean
theorem regularAverage_dualQuadraticIntegral_lt_top (P : TGLExt.SiteProfile)
    (h : ℝ) (hh : 0 < h) (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    dualQuadraticIntegral (star (regularAverage P h) * regularAverage P h) v < ⊤ := …
```

### `TGLExt.V350RegularGeneratedAlgebra` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularGeneratedAlgebra.lean)

**def** `TGLV350.Regular.generatedAlgebra`

> The von Neumann algebra generated by a set, using the star-bicommutant definition.

```lean
def generatedAlgebra (S : Set (H →L[ℂ] H)) : VonNeumannAlgebra H where
  toStarSubalgebra := StarSubalgebra.centralizer ℂ
    ((StarSubalgebra.centralizer ℂ S) : Set (H →L[ℂ] H))
  centralizer_centralizer' := by simp
```

**theorem** `TGLV350.Regular.generator_mem` (proof elided · prova elidida)

```lean
theorem generator_mem {S : Set (H →L[ℂ] H)} {A : H →L[ℂ] H} (hA : A ∈ S) :
    A ∈ generatedAlgebra S := …
```

**theorem** `TGLV350.Regular.generated_minimal` (proof elided · prova elidida)

```lean
theorem generated_minimal (S : Set (H →L[ℂ] H)) (N : VonNeumannAlgebra H)
    (hN : S ⊆ (N : Set (H →L[ℂ] H))) : generatedAlgebra S ≤ N := …
```

**def** `TGLV350.Regular.regularGenerators`

```lean
def regularGenerators (P : SiteProfile) :
    Set (RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) :=
  (fibre '' (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P))) ∪
    Set.range (regularUnitary P)
```

**def** `TGLV350.Regular.regularCoreAlgebra`

> The algebra generated by the faithful amplified tower and its continuous regular unitaries.
> No trace, semifiniteness, or Three-Locks corner is asserted by this definition.

```lean
def regularCoreAlgebra (P : SiteProfile) : VonNeumannAlgebra (RegularHilbert (TowerHilbert P)) :=
  generatedAlgebra (regularGenerators P)
```

**theorem** `TGLV350.Regular.amplified_factor_mem` (proof elided · prova elidida)

```lean
theorem amplified_factor_mem (P : SiteProfile) (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) : fibre A ∈ regularCoreAlgebra P := …
```

**theorem** `TGLV350.Regular.regularUnitary_mem` (proof elided · prova elidida)

```lean
theorem regularUnitary_mem (P : SiteProfile) (t : ℝ) :
    regularUnitary P t ∈ regularCoreAlgebra P := …
```

**def** `TGLV350.Regular.factorAmplification`

```lean
def factorAmplification (P : SiteProfile) :
    (theFactorObject P).toStarSubalgebra →⋆ₐ[ℂ]
      (RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) :=
  fibreRepresentation.comp (theFactorObject P).toStarSubalgebra.subtype
```

**def** `TGLV350.Regular.regularCoreEmbedding`

```lean
def regularCoreEmbedding (P : SiteProfile) :
    (theFactorObject P).toStarSubalgebra →⋆ₐ[ℂ] (regularCoreAlgebra P).toStarSubalgebra :=
  (factorAmplification P).codRestrict (regularCoreAlgebra P).toStarSubalgebra
    (fun A => amplified_factor_mem P A A.property)
```

**theorem** `TGLV350.Regular.regularCoreEmbedding_injective` (proof elided · prova elidida)

```lean
theorem regularCoreEmbedding_injective (P : SiteProfile) :
    Function.Injective (regularCoreEmbedding P) := …
```

**theorem** `TGLV350.Regular.regularCore_minimal` (proof elided · prova elidida)

```lean
theorem regularCore_minimal (P : SiteProfile)
    (N : VonNeumannAlgebra (RegularHilbert (TowerHilbert P)))
    (hM : ∀ A ∈ theFactorObject P, fibre A ∈ N)
    (hU : ∀ t : ℝ, regularUnitary P t ∈ N) : regularCoreAlgebra P ≤ N := …
```

### `TGLExt.V350RegularNormality` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularNormality.lean)

**theorem** `TGLV350.Regular.strong_tendsto_wot` (proof elided · prova elidida)

> Pointwise norm convergence of operators implies weak operator convergence,
> along an arbitrary filter.

```lean
theorem strong_tendsto_wot {ι : Type*} {l : Filter ι}
    (T : ι → (H →L[ℂ] H)) (B : H →L[ℂ] H)
    (hstrong : ∀ v, Tendsto (fun i => T i v) l (𝓝 (B v))) :
    Tendsto (fun i => ContinuousLinearMapWOT.ofCLM (T i)) l
      (𝓝 (ContinuousLinearMapWOT.ofCLM B)) := …
```

**theorem** `TGLV350.Regular.vonNeumann_mem_of_strong_limit` (proof elided · prova elidida)

> The bicommutant's WOT closure keeps every existing strong limit in the algebra.

```lean
theorem vonNeumann_mem_of_strong_limit (N : VonNeumannAlgebra H)
    {ι : Type*} {l : Filter ι} [l.NeBot]
    (T : ι → (H →L[ℂ] H)) (B : H →L[ℂ] H)
    (hmem : ∀ᶠ i in l, T i ∈ N)
    (hstrong : ∀ v, Tendsto (fun i => T i v) l (𝓝 (B v))) : B ∈ N := …
```

**theorem** `TGLV350.Regular.vonNeumann_isLUB_of_coe_isLUB` (proof elided · prova elidida)

> An ambient supremum that belongs to the subalgebra is also its internal supremum.

```lean
theorem vonNeumann_isLUB_of_coe_isLUB (N : VonNeumannAlgebra H) {ι : Type*}
    (T : ι → N.toStarSubalgebra) (B : N.toStarSubalgebra)
    (hB : IsLUB (Set.range (fun i => (T i : H →L[ℂ] H))) (B : H →L[ℂ] H)) :
    IsLUB (Set.range T) B := …
```

**theorem** `TGLV350.Regular.vonNeumann_exists_positive_isLUB` (proof elided · prova elidida)

> A positive increasing norm-bounded net in a von Neumann algebra has a strong
> limit in that algebra, which is both its ambient and its internal supremum.

```lean
theorem vonNeumann_exists_positive_isLUB (N : VonNeumannAlgebra H)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → N.toStarSubalgebra) (hpos : ∀ i, 0 ≤ T i) (hmono : Monotone T)
    (C : ℝ) (hC : 0 ≤ C) (hbound : ∀ i, ‖(T i : H →L[ℂ] H)‖ ≤ C) :
    ∃ B : N.toStarSubalgebra, 0 ≤ B ∧ ‖(B : H →L[ℂ] H)‖ ≤ C ∧
      (∀ v, Tendsto (fun i => (T i : H →L[ℂ] H) v) atTop
        (𝓝 ((B : H →L[ℂ] H) v))) ∧
      IsLUB (Set.range (fun i => (T i : H →L[ℂ] H))) (B : H →L[ℂ] H) ∧
      IsLUB (Set.range T) B := …
```

**theorem** `TGLV350.Regular.vonNeumann_isLUB_coe` (proof elided · prova elidida)

> For positive increasing nets, an internal supremum of a von Neumann algebra
> is its ambient supremum. The ambient limit is constructed, not assumed.

```lean
theorem vonNeumann_isLUB_coe (N : VonNeumannAlgebra H)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → N.toStarSubalgebra) (B : N.toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ T i) (hmono : Monotone T) (hB : IsLUB (Set.range T) B) :
    IsLUB (Set.range (fun i => (T i : H →L[ℂ] H))) (B : H →L[ℂ] H) := …
```

**theorem** `TGLV350.Regular.vonNeumann_exists_positive_isLUB_of_bddAbove` (proof elided · prova elidida)

> In particular, an internally order-bounded positive increasing net has a
> supremum in the von Neumann algebra, also valid against all ambient upper bounds.

```lean
theorem vonNeumann_exists_positive_isLUB_of_bddAbove (N : VonNeumannAlgebra H)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → N.toStarSubalgebra) (hpos : ∀ i, 0 ≤ T i) (hmono : Monotone T)
    (hbounded : BddAbove (Set.range T)) :
    ∃ B : N.toStarSubalgebra, IsLUB (Set.range T) B ∧
      IsLUB (Set.range (fun i => (T i : H →L[ℂ] H))) (B : H →L[ℂ] H) := …
```

**theorem** `TGLV350.Regular.regularCoreEmbedding_coe`

```lean
@[simp]
```

**theorem** `TGLV350.Regular.regularCoreEmbedding_preserves_positive_isLUB` (proof elided · prova elidida)

> Order normality of the regular core embedding: every positive increasing net
> with an internal supremum is sent to a net with the corresponding internal supremum.
> There is no strong-convergence, predual, trace, or normality hypothesis.

```lean
theorem regularCoreEmbedding_preserves_positive_isLUB (P : SiteProfile)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → (theFactorObject P).toStarSubalgebra)
    (B : (theFactorObject P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ T i) (hmono : Monotone T) (hB : IsLUB (Set.range T) B) :
    IsLUB (Set.range (fun i => regularCoreEmbedding P (T i)))
      (regularCoreEmbedding P B) := …
```

**theorem** `TGLV350.Regular.regularCoreEmbedding_preserves_positive_directed_isLUB` (proof elided · prova elidida)

> The same normality contract stated for all nonempty directed sets of positive
> elements, with the least-upper-bound relation internal on both sides.

```lean
theorem regularCoreEmbedding_preserves_positive_directed_isLUB (P : SiteProfile)
    (S : Set (theFactorObject P).toStarSubalgebra)
    (B : (theFactorObject P).toStarSubalgebra)
    (hne : S.Nonempty) (hdir : DirectedOn (· ≤ ·) S)
    (hpos : ∀ A ∈ S, 0 ≤ A) (hB : IsLUB S B) :
    IsLUB (regularCoreEmbedding P '' S) (regularCoreEmbedding P B) := …
```

### `TGLExt.V350RegularScalarWeightCertificate` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularScalarWeightCertificate.lean)

**structure** `TGLV350.Regular.RegularScalarWeightCertificate`

> A certificate about the particular regular core, dual action, base and
> scalar weight built from one SiteProfile. Every field refers to those actual
> objects. It contains no canonical trace, KMS assertion or geometric witness.

```lean
structure RegularScalarWeightCertificate (P : SiteProfile) : Prop where
  fixed_base : ∀ B, B ∈ dualFixedCore P ↔
    ∃ C ∈ theFactorObject P, B = fibre C
  base_equivalence_is_amplification : ∀ A : (theFactorObject P).toStarSubalgebra,
    (fixedBaseEquiv P A).val = fibre A.val
  zero : scalarDualWeight P (PositiveCoreInput.zero P) = 0
  additive : ∀ A B : PositiveCoreInput P,
    scalarDualWeight P (A.add B) = scalarDualWeight P A + scalarDualWeight P B
  homogeneous : ∀ (r : ℝ≥0) (A : PositiveCoreInput P),
    scalarDualWeight P (A.scale r) = (r : ℝ≥0∞) * scalarDualWeight P A
  monotone : ∀ A B : PositiveCoreInput P, A ≤ B →
    scalarDualWeight P A ≤ scalarDualWeight P B
  faithful : ∀ A : PositiveCoreInput P,
    scalarDualWeight P A = 0 ↔ A = PositiveCoreInput.zero P
  normal : ∀ {ι : Type u} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S),
    scalarDualWeight P ⟨S.val,S.property,positive_internal_isLUB_nonneg P A S hpos hS⟩ =
      ⨆ i, scalarDualWeight P ⟨(A i).val,(A i).property,hpos i⟩
  ideal_left_closed : ∀ B A : (regularCoreAlgebra P).toStarSubalgebra,
    A ∈ finiteDualLeftIdeal P → B * A ∈ finiteDualLeftIdeal P
  ideal_square_finite : ∀ A : (regularCoreAlgebra P).toStarSubalgebra,
    A ∈ finiteDualLeftIdeal P →
    dualQuadraticIntegral (star A.val * A.val) (regularVacuum P) < ⊤
  ideal_strong_approximation : ∀ A : (regularCoreAlgebra P).toStarSubalgebra,
    (∀ h : ℝ, 0 < h → HasFiniteDualSquare (A.val * regularAverage P h)) ∧
    (∀ h : ℝ, A.val * regularAverage P h ∈ regularCoreAlgebra P) ∧
    (∀ v, Tendsto (fun h : ℝ => (A.val * regularAverage P h) v)
      (𝓝[>] 0) (𝓝 (A.val v)))
  candidate_flow_invariant : ∀ (A : PositiveCoreInput P) (t : ℝ),
    scalarDualWeight P (A.regularConjugate t) = scalarDualWeight P A
  bounded_value_is_original_state : ∀ (A : PositiveCoreInput P)
    (D : (theFactorObject P).toStarSubalgebra),
    (∀ v, dualQuadraticIntegral A.val v =
      ENNReal.ofReal (inner ℂ v (fibre D.val v)).re) →
    scalarDualWeight P A = ENNReal.ofReal (inner ℂ (hOmega P) (D.val (hOmega P))).re
```

**theorem** `TGLV350.Regular.regularScalarWeightCertificate` (proof elided · prova elidida)

> The fields are discharged for the actual construction, not accepted
> as hypotheses from a caller or replaced by Boolean flags.

```lean
theorem regularScalarWeightCertificate (P : SiteProfile) :
    RegularScalarWeightCertificate.{u} P := …
```

### `TGLExt.V350RegularTopology` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularTopology.lean)

**theorem** `TGLV350.Regular.centralizer_wot_preimage` (proof elided · prova elidida)

```lean
theorem centralizer_wot_preimage (S : Set (H →L[ℂ] H)) :
    {A : H →WOT[ℂ] H | A.toCLM ∈ Set.centralizer S} =
      Set.centralizer (ContinuousLinearMapWOT.ofCLM '' S) := …
```

**theorem** `TGLV350.Regular.vonNeumann_wot_closed` (proof elided · prova elidida)

> The bicommutant definition implies WOT closure. This is only this direction
> of the bicommutant theorem; no converse, predual, or normal trace is asserted.

```lean
theorem vonNeumann_wot_closed (N : VonNeumannAlgebra H) :
    IsClosed {A : H →WOT[ℂ] H | A.toCLM ∈ N} := …
```

**theorem** `TGLV350.Regular.regularCore_wot_closed` (proof elided · prova elidida)

```lean
theorem regularCore_wot_closed (P : TGLExt.SiteProfile) :
    IsClosed {A : RegularHilbert (TGLExt.TowerHilbert P) →WOT[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P) | A.toCLM ∈ regularCoreAlgebra P} := …
```

### `TGLExt.V350RegularTowerRepresentation` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350RegularTowerRepresentation.lean)

**def** `TGLV350.Regular.regularUnitary`

> Regular covariant representation in the constant-fibre picture.
> This is built from the same tower modular flow as towerWedgeData.

```lean
def regularUnitary (P : SiteProfile) (t : ℝ) :
    RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P) :=
  fibre (modularFlowCLM P t) * shift t
```

**theorem** `TGLV350.Regular.regular_zero` (proof elided · prova elidida)

```lean
theorem regular_zero (P : SiteProfile) : regularUnitary P 0 = 1 := …
```

**theorem** `TGLV350.Regular.regular_mul` (proof elided · prova elidida)

```lean
theorem regular_mul (P : SiteProfile) (s t : ℝ) :
    regularUnitary P s * regularUnitary P t = regularUnitary P (s+t) := …
```

**theorem** `TGLV350.Regular.regular_star` (proof elided · prova elidida)

```lean
theorem regular_star (P : SiteProfile) (t : ℝ) :
    star (regularUnitary P t) = regularUnitary P (-t) := …
```

**theorem** `TGLV350.Regular.regular_unitary` (proof elided · prova elidida)

```lean
theorem regular_unitary (P : SiteProfile) (t : ℝ) :
    star (regularUnitary P t) * regularUnitary P t = 1 ∧
      regularUnitary P t * star (regularUnitary P t) = 1 := …
```

**theorem** `TGLV350.Regular.shift_fibre_sandwich` (proof elided · prova elidida)

```lean
theorem shift_fibre_sandwich {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (t : ℝ) (A : H →L[ℂ] H) :
    shift t * fibre A * shift (-t) = fibre A := …
```

**theorem** `TGLV350.Regular.regular_covariance` (proof elided · prova elidida)

```lean
theorem regular_covariance (P : SiteProfile) (t : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    regularUnitary P t * fibre A * star (regularUnitary P t) =
      fibre (modularConjugation P t A) := …
```

**theorem** `TGLV350.Regular.modularFlowCLM_isometry` (proof elided · prova elidida)

```lean
theorem modularFlowCLM_isometry (P : SiteProfile) (t : ℝ) :
    modularFlowCLM P t = (modularFlowIsometry P t).toContinuousLinearMap := …
```

**theorem** `TGLV350.Regular.regular_strongly_continuous` (proof elided · prova elidida)

```lean
theorem regular_strongly_continuous (P : SiteProfile)
    (f : RegularHilbert (TowerHilbert P)) :
    Continuous (fun t : ℝ => regularUnitary P t f) := …
```

**theorem** `TGLV350.Regular.regular_covariance_on_factor` (proof elided · prova elidida)

> The covariance above restricts to precisely the factor used by the wedge data.

```lean
theorem regular_covariance_on_factor (P : SiteProfile) (t : ℝ)
    (A : (theFactorObject P).toStarSubalgebra) :
    regularUnitary P t * fibre (A : TowerHilbert P →L[ℂ] TowerHilbert P) *
        star (regularUnitary P t) =
      fibre ((TGLExt.V350Continuous.factorFlow P t A) : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

### `TGLExt.V350ResolventGraph` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ResolventGraph.lean)

**def** `TGLV350.Regular.resolventGraphOperator`

```lean
def resolventGraphOperator (R : H →L[ℂ] H) (hi : Function.Injective R) : H →ₗ.[ℂ] H :=
  boundedGraphOperator R (1-R) hi
```

**theorem** `TGLV350.Regular.resolvent_graph_commute` (proof elided · prova elidida)

```lean
theorem resolvent_graph_commute (R : H →L[ℂ] H) : R*(1-R) = (1-R)*R := …
```

**theorem** `TGLV350.Regular.resolvent_graph_equation` (proof elided · prova elidida)

> The domain and graph are produced from the resolvent, not supplied as hypotheses.

```lean
theorem resolvent_graph_equation (R : H →L[ℂ] H) (hi : Function.Injective R) (x y : H) :
    (x,y) ∈ (resolventGraphOperator R hi).graph ↔ (1-R) x = R y := …
```

**theorem** `TGLV350.Regular.resolvent_graph_closed` (proof elided · prova elidida)

```lean
theorem resolvent_graph_closed (R : H →L[ℂ] H) (hi : Function.Injective R) :
    (resolventGraphOperator R hi).IsClosed := …
```

**theorem** `TGLV350.Regular.resolvent_graph_domain_dense` (proof elided · prova elidida)

```lean
theorem resolvent_graph_domain_dense (R : H →L[ℂ] H) (hi : Function.Injective R)
    (hR : IsSelfAdjoint R) : Dense ((resolventGraphOperator R hi).domain : Set H) := …
```

**theorem** `TGLV350.Regular.resolvent_graph_selfadjoint` (proof elided · prova elidida)

```lean
theorem resolvent_graph_selfadjoint (R : H →L[ℂ] H) (hi : Function.Injective R)
    (hR : IsSelfAdjoint R) : IsSelfAdjoint (resolventGraphOperator R hi) := …
```

**theorem** `TGLV350.Regular.resolvent_graph_positive` (proof elided · prova elidida)

```lean
theorem resolvent_graph_positive (R : H →L[ℂ] H) (hi : Function.Injective R)
    (hR : 0 ≤ R) (hone : R ≤ 1) (x : (resolventGraphOperator R hi).domain) :
    0 ≤ (inner ℂ (x : H) (resolventGraphOperator R hi x)).re := …
```

**theorem** `TGLV350.Regular.resolvent_graph_resolvent_equation` (proof elided · prova elidida)

```lean
theorem resolvent_graph_resolvent_equation (R : H →L[ℂ] H) (hi : Function.Injective R)
    (u : H) : ∃ x : (resolventGraphOperator R hi).domain,
      (x : H) = R u ∧ (x : H) + resolventGraphOperator R hi x = u := …
```

### `TGLExt.V350ResolventGraphTransport` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ResolventGraphTransport.lean)

**theorem** `TGLV350.Regular.bounded_graph_transport_of_commute` (proof elided · prova elidida)

> Commutation transports the actual graph and therefore its domain.

```lean
theorem bounded_graph_transport_of_commute (A B U : H →L[ℂ] H)
    (hi : Function.Injective A) (hAU : Commute A U) (hBU : Commute B U)
    (x y : H) (hxy : (x,y) ∈ (boundedGraphOperator A B hi).graph) :
    (U x,U y) ∈ (boundedGraphOperator A B hi).graph := …
```

**theorem** `TGLV350.Regular.complement_commutes_of_commute` (proof elided · prova elidida)

```lean
theorem complement_commutes_of_commute (R U : H →L[ℂ] H)
    (h : Commute R U) : Commute (1-R) U := …
```

**theorem** `TGLV350.Regular.positive_sqrt_commutes_of_commute` (proof elided · prova elidida)

```lean
theorem positive_sqrt_commutes_of_commute (R U : H →L[ℂ] H)
    (h : Commute R U) : Commute (CFC.sqrt R : H →L[ℂ] H) U := …
```

**theorem** `TGLV350.Regular.resolvent_graph_transport_of_commute` (proof elided · prova elidida)

```lean
theorem resolvent_graph_transport_of_commute (R U : H →L[ℂ] H)
    (hi : Function.Injective R) (h : Commute R U)
    (x y : H) (hxy : (x,y) ∈ (resolventGraphOperator R hi).graph) :
    (U x,U y) ∈ (resolventGraphOperator R hi).graph := …
```

**theorem** `TGLV350.Regular.resolvent_sqrt_graph_transport_of_commute` (proof elided · prova elidida)

```lean
theorem resolvent_sqrt_graph_transport_of_commute (R U : H →L[ℂ] H)
    (hR : 0 ≤ R) (hi : Function.Injective R) (h : Commute R U)
    (x y : H) (hxy : (x,y) ∈ (resolventSquareRoot R hR hi).graph) :
    (U x,U y) ∈ (resolventSquareRoot R hR hi).graph := …
```

### `TGLExt.V350ResolventSquareRoot` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ResolventSquareRoot.lean)

**theorem** `TGLV350.Regular.positive_sqrt_injective` (proof elided · prova elidida)

```lean
theorem positive_sqrt_injective (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hi : Function.Injective R) : Function.Injective (CFC.sqrt R : H →L[ℂ] H) := …
```

**theorem** `TGLV350.Regular.resolvent_sqrt_pair_commute` (proof elided · prova elidida)

```lean
theorem resolvent_sqrt_pair_commute (R : H →L[ℂ] H) :
    CFC.sqrt R * CFC.sqrt (1-R) = CFC.sqrt (1-R) * CFC.sqrt R := …
```

**theorem** `TGLV350.Regular.resolvent_sqrt_pair_square_sum` (proof elided · prova elidida)

```lean
theorem resolvent_sqrt_pair_square_sum (R : H →L[ℂ] H) (hR : 0 ≤ R) (hone : R ≤ 1) :
    CFC.sqrt R * CFC.sqrt R + CFC.sqrt (1-R) * CFC.sqrt (1-R) = 1 := …
```

**def** `TGLV350.Regular.resolventSquareRoot`

> A positive square root of the resolvent graph, constructed from bounded CFC roots.

```lean
def resolventSquareRoot (R : H →L[ℂ] H) (hR : 0 ≤ R) (hi : Function.Injective R) :
    H →ₗ.[ℂ] H := boundedGraphOperator (CFC.sqrt R) (CFC.sqrt (1-R))
      (positive_sqrt_injective R hR hi)
```

**theorem** `TGLV350.Regular.resolventSquareRoot_domain` (proof elided · prova elidida)

```lean
theorem resolventSquareRoot_domain (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hi : Function.Injective R) :
    (resolventSquareRoot R hR hi).domain = (CFC.sqrt R).range := …
```

**theorem** `TGLV350.Regular.resolventSquareRoot_closed` (proof elided · prova elidida)

```lean
theorem resolventSquareRoot_closed (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hi : Function.Injective R) (hone : R ≤ 1) :
    (resolventSquareRoot R hR hi).IsClosed := …
```

**theorem** `TGLV350.Regular.resolventSquareRoot_dense` (proof elided · prova elidida)

```lean
theorem resolventSquareRoot_dense (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hi : Function.Injective R) : Dense ((resolventSquareRoot R hR hi).domain : Set H) := …
```

**theorem** `TGLV350.Regular.resolventSquareRoot_formalAdjoint` (proof elided · prova elidida)

```lean
theorem resolventSquareRoot_formalAdjoint (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hi : Function.Injective R) :
    (resolventSquareRoot R hR hi).IsFormalAdjoint (resolventSquareRoot R hR hi) := …
```

**theorem** `TGLV350.Regular.resolventSquareRoot_selfadjoint` (proof elided · prova elidida)

```lean
theorem resolventSquareRoot_selfadjoint (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hi : Function.Injective R) (hone : R ≤ 1) :
    IsSelfAdjoint (resolventSquareRoot R hR hi) := …
```

**theorem** `TGLV350.Regular.resolventSquareRoot_positive` (proof elided · prova elidida)

```lean
theorem resolventSquareRoot_positive (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hi : Function.Injective R) (x : (resolventSquareRoot R hR hi).domain) :
    0 ≤ (inner ℂ (x : H) (resolventSquareRoot R hR hi x)).re := …
```

**theorem** `TGLV350.Regular.resolventSquareRoot_square` (proof elided · prova elidida)

```lean
theorem resolventSquareRoot_square (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hi : Function.Injective R) (hone : R ≤ 1) :
    partialOperatorSquare (resolventSquareRoot R hR hi) = resolventGraphOperator R hi := …
```

### `TGLExt.V350ScalarBoundedCuts` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarBoundedCuts.lean)

**def** `TGLV350.Regular.dualCutFunctional`

> A bounded complex-linear functional. Positivity requires R ≥ 0.
> The normalization is the same dual Haar factor used in the scalar weight.

```lean
def dualCutFunctional (R : ℝ) (v : RegularHilbert H) :
    (RegularHilbert H →L[ℂ] RegularHilbert H) →L[ℂ] ℂ :=
  (dualHaarFactor : ℂ) • (innerSL ℂ v).comp
    ((ContinuousLinearMap.apply ℂ (RegularHilbert H) v).comp (dualWeightCutCLM R))
```

**theorem** `TGLV350.Regular.dualCutFunctional_apply` (proof elided · prova elidida)

```lean
theorem dualCutFunctional_apply (R : ℝ) (v : RegularHilbert H)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualCutFunctional R v A = (dualHaarFactor : ℂ) * inner ℂ v (dualWeightCut R A v) := …
```

**theorem** `TGLV350.Regular.dualCutFunctional_nonneg` (proof elided · prova elidida)

```lean
theorem dualCutFunctional_nonneg (R : ℝ) (hR : 0 ≤ R) (v : RegularHilbert H)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    0 ≤ dualCutFunctional R v A := …
```

**theorem** `TGLV350.Regular.dualCutFunctional_ofReal_re` (proof elided · prova elidida)

```lean
theorem dualCutFunctional_ofReal_re (R : ℝ) (v : RegularHilbert H)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    ENNReal.ofReal (dualCutFunctional R v A).re =
      ENNReal.ofReal dualHaarFactor * ENNReal.ofReal (inner ℂ v (dualWeightCut R A v)).re := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_dominates_cut` (proof elided · prova elidida)

> These bounded positive functionals are dominated by ν on N+.
> No faithfulness of an individual finite cut is asserted.

```lean
theorem scalarDualWeight_dominates_cut (P : SiteProfile) (R : ℝ) (hR : 0 ≤ R)
    (A : PositiveCoreInput P) :
    ENNReal.ofReal (dualCutFunctional R (regularVacuum P) A.val).re ≤ scalarDualWeight P A := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_eq_iSup_boundedCuts` (proof elided · prova elidida)

```lean
theorem scalarDualWeight_eq_iSup_boundedCuts (P : SiteProfile) (A : PositiveCoreInput P) :
    scalarDualWeight P A = ⨆ n : ℕ,
      ENNReal.ofReal (dualCutFunctional (n : ℝ) (regularVacuum P) A.val).re := …
```

### `TGLExt.V350ScalarClosedTomita` · v357 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarClosedTomita.lean)

**instance** `TGLV350.Regular.scalarStarCoreAdd`

```lean
local instance scalarStarCoreAdd : AddCommGroup (finiteDualStarCore P) :=
  (NonUnitalStarSubalgebra.toNonUnitalRing (finiteDualStarCore P)).toAddCommGroup
```

**instance** `TGLV350.Regular.scalarStarCoreSMul`

```lean
local instance scalarStarCoreSMul : SMul ℂ (finiteDualStarCore P) where
  smul c A := ⟨c • A.val, (finiteDualStarCore P).smul_mem c A.property⟩
```

**theorem** `TGLV350.Regular.scalarGNSStarEmbedding_add` (proof elided · prova elidida)

```lean
theorem scalarGNSStarEmbedding_add (A B : finiteDualStarCore P) :
    scalarGNSStarEmbedding P (A+B) = scalarGNSStarEmbedding P A + scalarGNSStarEmbedding P B := …
```

**theorem** `TGLV350.Regular.scalarGNSStarEmbedding_smul` (proof elided · prova elidida)

```lean
theorem scalarGNSStarEmbedding_smul (c : ℂ) (A : finiteDualStarCore P) :
    scalarGNSStarEmbedding P (c • A : finiteDualStarCore P) = c • scalarGNSStarEmbedding P A := …
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_zero` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_zero : (0,0) ∈ scalarTomitaGraph P := …
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_add` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_add {p q : ScalarGNSHilbert P × ScalarGNSHilbert P}
    (hp : p ∈ scalarTomitaGraph P) (hq : q ∈ scalarTomitaGraph P) :
    p+q ∈ scalarTomitaGraph P := …
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_conj_smul` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_conj_smul (c : ℂ)
    {p : ScalarGNSHilbert P × ScalarGNSHilbert P} (hp : p ∈ scalarTomitaGraph P) :
    (c • p.1,(starRingEnd ℂ c) • p.2) ∈ scalarTomitaGraph P := …
```

**theorem** `TGLV350.Regular.scalarClosedGraph_add` (proof elided · prova elidida)

```lean
theorem scalarClosedGraph_add {p q : ScalarGNSHilbert P × ScalarGNSHilbert P}
    (hp : p ∈ closure (scalarTomitaGraph P)) (hq : q ∈ closure (scalarTomitaGraph P)) :
    p+q ∈ closure (scalarTomitaGraph P) := …
```

**theorem** `TGLV350.Regular.scalarClosedGraph_conj_smul` (proof elided · prova elidida)

```lean
theorem scalarClosedGraph_conj_smul (c : ℂ)
    {p : ScalarGNSHilbert P × ScalarGNSHilbert P} (hp : p ∈ closure (scalarTomitaGraph P)) :
    (c • p.1,(starRingEnd ℂ c) • p.2) ∈ closure (scalarTomitaGraph P) := …
```

**theorem** `TGLV350.Regular.scalarClosedGraph_swap` (proof elided · prova elidida)

```lean
theorem scalarClosedGraph_swap {p : ScalarGNSHilbert P × ScalarGNSHilbert P}
    (hp : p ∈ closure (scalarTomitaGraph P)) : p.swap ∈ closure (scalarTomitaGraph P) := …
```

**def** `TGLV350.Regular.scalarClosedTomitaDomain`

> The actual domain of the closure, not the whole Hilbert space by declaration.

```lean
def scalarClosedTomitaDomain (P : SiteProfile) : Submodule ℂ (ScalarGNSHilbert P) where
  carrier := {x | ∃ y, (x,y) ∈ closure (scalarTomitaGraph P)}
  zero_mem' := ⟨0,subset_closure scalarTomitaGraph_zero⟩
  add_mem' := by
    rintro x z ⟨y,hy⟩ ⟨w,hw⟩
    exact ⟨y+w,scalarClosedGraph_add hy hw⟩
  smul_mem' := by
    rintro c x ⟨y,hy⟩
    exact ⟨(starRingEnd ℂ c) • y,scalarClosedGraph_conj_smul c hy⟩
```

**def** `TGLV350.Regular.scalarClosedTomitaValue`

```lean
def scalarClosedTomitaValue (x : scalarClosedTomitaDomain P) : ScalarGNSHilbert P :=
  Classical.choose x.property
```

**theorem** `TGLV350.Regular.scalarClosedTomitaValue_graph` (proof elided · prova elidida)

```lean
theorem scalarClosedTomitaValue_graph (x : scalarClosedTomitaDomain P) :
    ((x : ScalarGNSHilbert P),scalarClosedTomitaValue x) ∈ closure (scalarTomitaGraph P) := …
```

**def** `TGLV350.Regular.scalarClosedTomita`

> The closed antilinear operator associated with the original finite-star-core
> graph. No identification with the maximal scalar-weight domain is asserted.

```lean
def scalarClosedTomita (P : SiteProfile) :
    scalarClosedTomitaDomain P →ₛₗ[starRingEnd ℂ] ScalarGNSHilbert P where
  toFun := scalarClosedTomitaValue
  map_add' x z := by
    apply scalarTomitaGraph_closure_single_valued P ((x+z : scalarClosedTomitaDomain P) : ScalarGNSHilbert P)
    · exact scalarClosedTomitaValue_graph (x+z)
    · exact scalarClosedGraph_add (scalarClosedTomitaValue_graph x) (scalarClosedTomitaValue_graph z)
  map_smul' c x := by
    apply scalarTomitaGraph_closure_single_valued P ((c • x : scalarClosedTomitaDomain P) : ScalarGNSHilbert P)
    · exact scalarClosedTomitaValue_graph (c • x)
    · exact scalarClosedGraph_conj_smul c (scalarClosedTomitaValue_graph x)
```

**theorem** `TGLV350.Regular.scalarClosedTomita_graph` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_graph (x : scalarClosedTomitaDomain P) :
    ((x : ScalarGNSHilbert P),scalarClosedTomita P x) ∈ closure (scalarTomitaGraph P) := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_graph_eq` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_graph_eq :
    Set.range (fun x : scalarClosedTomitaDomain P =>
      ((x : ScalarGNSHilbert P),scalarClosedTomita P x)) = closure (scalarTomitaGraph P) := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_is_closed` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_is_closed :
    IsClosed (Set.range (fun x : scalarClosedTomitaDomain P =>
      ((x : ScalarGNSHilbert P),scalarClosedTomita P x))) := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_domain_dense` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_domain_dense :
    Dense (scalarClosedTomitaDomain P : Set (ScalarGNSHilbert P)) := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_maps_domain` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_maps_domain (x : scalarClosedTomitaDomain P) :
    scalarClosedTomita P x ∈ scalarClosedTomitaDomain P := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_involutive` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_involutive (x : scalarClosedTomitaDomain P) :
    scalarClosedTomita P ⟨scalarClosedTomita P x,scalarClosedTomita_maps_domain x⟩ = x := …
```

**theorem** `TGLV350.Regular.scalarStarCore_mem_closedTomitaDomain` (proof elided · prova elidida)

```lean
theorem scalarStarCore_mem_closedTomitaDomain (A : finiteDualStarCore P) :
    scalarGNSStarEmbedding P A ∈ scalarClosedTomitaDomain P := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_extends_star` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_extends_star (A : finiteDualStarCore P) :
    scalarClosedTomita P ⟨scalarGNSStarEmbedding P A,scalarStarCore_mem_closedTomitaDomain A⟩ =
      scalarGNSStarEmbedding P (star A) := …
```

