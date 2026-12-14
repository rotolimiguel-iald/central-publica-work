<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 55 of 138 · parte 55 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_054.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_056.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V350ScalarCommutantRegularization` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarCommutantRegularization.lean)

**def** `TGLV350.Regular.ScalarRightBounded`

> A bounded right multiplier on the ORIGINAL full weight ideal. This
> predicate alone does not assert an adjoint vector or a Hilbert algebra.

```lean
def ScalarRightBounded (P : SiteProfile)
    (R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) : Prop :=
  ∃ η : ScalarGNSHilbert P, ∀ a : scalarWeightLeftIdeal P,
    R (scalarWeightGNSEmbedding P a) = scalarGNSRepresentation P a.val η
```

**theorem** `TGLV350.Regular.scalarRightBounded_commutes` (proof elided · prova elidida)

```lean
theorem scalarRightBounded_commutes (P : SiteProfile)
    (R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hR : ScalarRightBounded P R)
    (b : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute R (scalarGNSRepresentation P b) := …
```

**theorem** `TGLV350.Regular.scalarRightBounded_commutant_mem` (proof elided · prova elidida)

```lean
theorem scalarRightBounded_commutant_mem (P : SiteProfile)
    (R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hR : ScalarRightBounded P R) :
    R ∈ StarSubalgebra.centralizer ℂ (Set.range (scalarGNSRepresentation P)) := …
```

**theorem** `TGLV350.Regular.scalarRightRegularization_rightBounded` (proof elided · prova elidida)

```lean
theorem scalarRightRegularization_rightBounded (P : SiteProfile) (h : ℝ) (hh : 0 < h) :
    ScalarRightBounded P (scalarRightRegularization P h) := …
```

**theorem** `TGLV350.Regular.scalarCommutantRegularization_rightBounded` (proof elided · prova elidida)

```lean
theorem scalarCommutantRegularization_rightBounded (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : ∀ a, Commute T (scalarGNSRepresentation P a)) (h : ℝ) (hh : 0 < h) :
    ScalarRightBounded P (T * scalarRightRegularization P h) := …
```

**theorem** `TGLV350.Regular.scalarCommutantRegularization_norm_le` (proof elided · prova elidida)

```lean
theorem scalarCommutantRegularization_norm_le (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (h : ℝ) :
    ‖T * scalarRightRegularization P h‖ ≤ ‖T‖ := …
```

**theorem** `TGLV350.Regular.scalarCommutantRegularization_tendsto` (proof elided · prova elidida)

```lean
theorem scalarCommutantRegularization_tendsto (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (x : ScalarGNSHilbert P) :
    Tendsto (fun h : ℝ => (T * scalarRightRegularization P h) x)
      (𝓝[>] 0) (𝓝 (T x)) := …
```

**theorem** `TGLV350.Regular.scalarCommutant_rightBounded_approximation` (proof elided · prova elidida)

> Every commutant element has concrete uniformly bounded right-multiplier
> approximants. The reconstruction as J*pi(a)*J remains a separate obligation.

```lean
theorem scalarCommutant_rightBounded_approximation (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : T ∈ StarSubalgebra.centralizer ℂ (Set.range (scalarGNSRepresentation P))) :
    (∀ᶠ h in 𝓝[>] (0 : ℝ), ScalarRightBounded P (T * scalarRightRegularization P h)) ∧
    (∀ h : ℝ, ‖T * scalarRightRegularization P h‖ ≤ ‖T‖) ∧
    (∀ x, Tendsto (fun h : ℝ => (T * scalarRightRegularization P h) x)
      (𝓝[>] 0) (𝓝 (T x))) := …
```

**theorem** `TGLV350.Regular.scalarCommutant_mem_of_rightBounded` (proof elided · prova elidida)

> A sufficient closure criterion with a REAL reconstruction premise.
> No assertion here says that the polar image is already a von Neumann algebra.

```lean
theorem scalarCommutant_mem_of_rightBounded (P : SiteProfile)
    (Q : VonNeumannAlgebra (ScalarGNSHilbert P))
    (hQ : ∀ R, ScalarRightBounded P R → R ∈ Q)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : T ∈ StarSubalgebra.centralizer ℂ (Set.range (scalarGNSRepresentation P))) :
    T ∈ Q := …
```

**theorem** `TGLV350.Regular.scalarCommutant_mem_generated_rightBounded` (proof elided · prova elidida)

```lean
theorem scalarCommutant_mem_generated_rightBounded (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : T ∈ StarSubalgebra.centralizer ℂ (Set.range (scalarGNSRepresentation P))) :
    T ∈ generatedAlgebra {R | ScalarRightBounded P R} := …
```

### `TGLExt.V350ScalarCommutantSandwich` · v357 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarCommutantSandwich.lean)

**theorem** `TGLV350.Regular.boundedRightStarMul` (proof elided · prova elidida)

```lean
private theorem boundedRightStarMul {H : Type*} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (A B : H →L[ℂ] H) :
    star (A*B) = star B * star A := …
```

**theorem** `TGLV350.Regular.boundedRightNormStar` (proof elided · prova elidida)

```lean
private theorem boundedRightNormStar {H : Type*} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (A : H →L[ℂ] H) :
    ‖star A‖ = ‖A‖ := …
```

**theorem** `TGLV350.Regular.scalarGNSCommutation_adjoint` (proof elided · prova elidida)

```lean
theorem scalarGNSCommutation_adjoint (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : ∀ a, Commute T (scalarGNSRepresentation P a)) :
    ∀ a, Commute (star T) (scalarGNSRepresentation P a) := …
```

**theorem** `TGLV350.Regular.scalarRightRegularization_adjoint_tendsto` (proof elided · prova elidida)

```lean
theorem scalarRightRegularization_adjoint_tendsto (P : SiteProfile) (x : ScalarGNSHilbert P) :
    Tendsto (fun h : ℝ => star (scalarRightRegularization P h) x) (𝓝[≠] 0) (𝓝 x) := …
```

**def** `TGLV350.Regular.scalarCommutantSandwich`

> The order is essential: elements of pi(N)' need not commute mutually.

```lean
def scalarCommutantSandwich (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (h : ℝ) :
    ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P :=
  star (scalarRightRegularization P h) * T * scalarRightRegularization P h
```

**theorem** `TGLV350.Regular.scalarCommutantSandwich_star` (proof elided · prova elidida)

```lean
theorem scalarCommutantSandwich_star (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (h : ℝ) :
    star (scalarCommutantSandwich P T h) = scalarCommutantSandwich P (star T) h := …
```

**theorem** `TGLV350.Regular.scalarCommutantSandwich_norm_le` (proof elided · prova elidida)

```lean
theorem scalarCommutantSandwich_norm_le (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (h : ℝ) :
    ‖scalarCommutantSandwich P T h‖ ≤ ‖T‖ := …
```

**def** `TGLV350.Regular.scalarCommutantSandwichVector`

```lean
def scalarCommutantSandwichVector (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (h : ℝ) (hh : 0 < h) :
    ScalarGNSHilbert P :=
  star (scalarRightRegularization P h) (T (scalarRegularizationVector P h hh))
```

**theorem** `TGLV350.Regular.scalarCommutantSandwich_right` (proof elided · prova elidida)

```lean
theorem scalarCommutantSandwich_right (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : ∀ a, Commute T (scalarGNSRepresentation P a)) (h : ℝ) (hh : 0 < h)
    (a : scalarWeightLeftIdeal P) :
    scalarCommutantSandwich P T h (scalarWeightGNSEmbedding P a) =
      scalarGNSRepresentation P a.val (scalarCommutantSandwichVector P T h hh) := …
```

**def** `TGLV350.Regular.scalarCommutantSandwichPair`

```lean
def scalarCommutantSandwichPair (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : ∀ a, Commute T (scalarGNSRepresentation P a)) (h : ℝ) (hh : 0 < h) :
    ScalarRightAdjointPair P (scalarCommutantSandwich P T h) where
  vector := scalarCommutantSandwichVector P T h hh
  adjointVector := scalarCommutantSandwichVector P (star T) h hh
  right := scalarCommutantSandwich_right P T hT h hh
  adjoint := by
    intro a
    rw [scalarCommutantSandwich_star]
    exact scalarCommutantSandwich_right P (star T) (scalarGNSCommutation_adjoint P T hT) h hh a
```

**theorem** `TGLV350.Regular.scalarCommutantSandwich_in_original_adjoint` (proof elided · prova elidida)

> A concrete pair in the graph of the ORIGINAL maximal F=S†.

```lean
theorem scalarCommutantSandwich_in_original_adjoint (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : ∀ a, Commute T (scalarGNSRepresentation P a)) (h : ℝ) (hh : 0 < h) :
    ∃ hv : scalarCommutantSandwichVector P T h hh ∈ scalarTomitaAdjointDomain P,
      scalarTomitaAdjoint P ⟨scalarCommutantSandwichVector P T h hh,hv⟩ =
        scalarCommutantSandwichVector P (star T) h hh := …
```

**theorem** `TGLV350.Regular.scalarCommutantSandwich_tendsto` (proof elided · prova elidida)

```lean
theorem scalarCommutantSandwich_tendsto (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (x : ScalarGNSHilbert P) :
    Tendsto (fun h : ℝ => scalarCommutantSandwich P T h x) (𝓝[>] 0) (𝓝 (T x)) := …
```

**theorem** `TGLV350.Regular.scalarCommutantSandwich_star_tendsto` (proof elided · prova elidida)

```lean
theorem scalarCommutantSandwich_star_tendsto (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (x : ScalarGNSHilbert P) :
    Tendsto (fun h : ℝ => star (scalarCommutantSandwich P T h) x)
      (𝓝[>] 0) (𝓝 (star T x)) := …
```

**theorem** `TGLV350.Regular.scalarCommutant_paired_right_approximation` (proof elided · prova elidida)

> Every commutant operator is approximated strongly-* with uniform bound
> by operators having BOTH right-vector identities on the same full ideal.

```lean
theorem scalarCommutant_paired_right_approximation (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : T ∈ StarSubalgebra.centralizer ℂ (Set.range (scalarGNSRepresentation P))) :
    (∀ᶠ h in 𝓝[>] (0 : ℝ), Nonempty (ScalarRightAdjointPair P (scalarCommutantSandwich P T h))) ∧
    (∀ h : ℝ, ‖scalarCommutantSandwich P T h‖ ≤ ‖T‖) ∧
    (∀ x, Tendsto (fun h : ℝ => scalarCommutantSandwich P T h x) (𝓝[>] 0) (𝓝 (T x))) ∧
    (∀ x, Tendsto (fun h : ℝ => star (scalarCommutantSandwich P T h) x)
      (𝓝[>] 0) (𝓝 (star T x))) := …
```

### `TGLExt.V350ScalarCutCyclicSpace` · v357 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarCutCyclicSpace.lean)

**def** `TGLV350.Regular.scalarCutLinear`

```lean
def scalarCutLinear (P : SiteProfile) (R : ℝ) :
    (regularCoreAlgebra P).toStarSubalgebra →ₗ[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)) where
  toFun A := dualOrbitRepresentation A.val (scalarCutVacuum P R)
  map_add' A B := by
    change dualOrbitRepresentation (A.val+B.val) _ = _
    rw [map_add]
    rfl
  map_smul' c A := by
    change dualOrbitRepresentation (c • A.val) _ = _
    rw [map_smul]
    rfl
```

**def** `TGLV350.Regular.scalarCutSubspace`

```lean
def scalarCutSubspace (P : SiteProfile) (R : ℝ) :
    Submodule ℂ (RegularHilbert (RegularHilbert (TowerHilbert P))) :=
  (scalarCutLinear P R).range.topologicalClosure
```

**abbrev** `TGLV350.Regular.ScalarCutHilbert`

```lean
abbrev ScalarCutHilbert (P : SiteProfile) (R : ℝ) := scalarCutSubspace P R
```

**instance** `TGLV350.Regular.scalarCutCompleteSpace`

```lean
instance scalarCutCompleteSpace (P : SiteProfile) (R : ℝ) :
    CompleteSpace (ScalarCutHilbert P R) :=
  Submodule.topologicalClosure.completeSpace (scalarCutLinear P R).range
```

**def** `TGLV350.Regular.scalarCutEmbedding`

```lean
def scalarCutEmbedding (P : SiteProfile) (R : ℝ) :
    (regularCoreAlgebra P).toStarSubalgebra →ₗ[ℂ] ScalarCutHilbert P R :=
  (scalarCutLinear P R).codRestrict (scalarCutSubspace P R)
    (fun A => (scalarCutLinear P R).range.le_topologicalClosure ⟨A,rfl⟩)
```

**theorem** `TGLV350.Regular.scalarCutAmbientAction_preserves` (proof elided · prova elidida)

```lean
theorem scalarCutAmbientAction_preserves (P : SiteProfile) (R : ℝ)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    ∀ v ∈ scalarCutSubspace P R,
      dualOrbitRepresentation B.val v ∈ scalarCutSubspace P R := …
```

**def** `TGLV350.Regular.scalarCutRepresentation`

```lean
def scalarCutRepresentation (P : SiteProfile) (R : ℝ) :
    (regularCoreAlgebra P).toStarSubalgebra →⋆ₐ[ℂ]
      (ScalarCutHilbert P R →L[ℂ] ScalarCutHilbert P R) :=
  reducingStarRepresentation
    (dualOrbitRepresentation.comp (regularCoreAlgebra P).toStarSubalgebra.subtype)
    (scalarCutSubspace P R) (scalarCutAmbientAction_preserves P R)
```

**def** `TGLV350.Regular.scalarCutCyclicVector`

```lean
def scalarCutCyclicVector (P : SiteProfile) (R : ℝ) : ScalarCutHilbert P R :=
  scalarCutEmbedding P R 1
```

**theorem** `TGLV350.Regular.scalarCutCyclicVector_val` (proof elided · prova elidida)

```lean
theorem scalarCutCyclicVector_val (P : SiteProfile) (R : ℝ) :
    (scalarCutCyclicVector P R).val = scalarCutVacuum P R := …
```

**theorem** `TGLV350.Regular.scalarCutRepresentation_intertwines` (proof elided · prova elidida)

```lean
theorem scalarCutRepresentation_intertwines (P : SiteProfile) (R : ℝ)
    (B A : (regularCoreAlgebra P).toStarSubalgebra) :
    scalarCutRepresentation P R B (scalarCutEmbedding P R A) =
      scalarCutEmbedding P R (B*A) := …
```

**theorem** `TGLV350.Regular.scalarCutEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem scalarCutEmbedding_denseRange (P : SiteProfile) (R : ℝ) :
    DenseRange (scalarCutEmbedding P R) := …
```

**theorem** `TGLV350.Regular.scalarCutCyclicVector_generates` (proof elided · prova elidida)

```lean
theorem scalarCutCyclicVector_generates (P : SiteProfile) (R : ℝ) :
    DenseRange (fun B : (regularCoreAlgebra P).toStarSubalgebra =>
      scalarCutRepresentation P R B (scalarCutCyclicVector P R)) := …
```

**theorem** `TGLV350.Regular.scalarGNSCutMap_mem_cyclicSubspace` (proof elided · prova elidida)

> The cut of every vector of H_I lies in this cyclic space, by Hilbert-norm density.
> This does not assert that the cut preserves H_I itself.

```lean
theorem scalarGNSCutMap_mem_cyclicSubspace (P : SiteProfile) (R : ℝ)
    (v : ScalarGNSHilbert P) : scalarGNSCutMap P R v ∈ scalarCutSubspace P R := …
```

**def** `TGLV350.Regular.scalarGNSCutCyclicMap`

```lean
def scalarGNSCutCyclicMap (P : SiteProfile) (R : ℝ) :
    ScalarGNSHilbert P →L[ℂ] ScalarCutHilbert P R :=
  (scalarGNSCutMap P R).codRestrict (scalarCutSubspace P R)
    (scalarGNSCutMap_mem_cyclicSubspace P R)
```

### `TGLExt.V350ScalarCutGNSProperties` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarCutGNSProperties.lean)

**theorem** `TGLV350.Regular.scalarCutCyclicVector_functional` (proof elided · prova elidida)

```lean
theorem scalarCutCyclicVector_functional (P : SiteProfile) (R : ℝ) (hR : 0 ≤ R)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    inner ℂ (scalarCutCyclicVector P R)
      (scalarCutRepresentation P R B (scalarCutCyclicVector P R)) =
      dualCutFunctional R (regularVacuum P) B.val := …
```

**theorem** `TGLV350.Regular.scalarCutEmbedding_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarCutEmbedding_norm_sq (P : SiteProfile) (R : ℝ) (hR : 0 ≤ R)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    ‖scalarCutEmbedding P R A‖ ^ 2 =
      (dualCutFunctional R (regularVacuum P) (star A.val * A.val)).re := …
```

**theorem** `TGLV350.Regular.scalarGNSCutCyclicMap_embedding` (proof elided · prova elidida)

```lean
theorem scalarGNSCutCyclicMap_embedding (P : SiteProfile) (R : ℝ)
    (A : finiteDualLeftIdeal P) :
    scalarGNSCutCyclicMap P R (scalarGNSEmbedding P A) = scalarCutEmbedding P R A.val := …
```

**theorem** `TGLV350.Regular.scalarGNSCutCyclicMap_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGNSCutCyclicMap_intertwines (P : SiteProfile) (R : ℝ)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (v : ScalarGNSHilbert P) :
    scalarGNSCutCyclicMap P R (scalarGNSRepresentation P B v) =
      scalarCutRepresentation P R B (scalarGNSCutCyclicMap P R v) := …
```

**theorem** `TGLV350.Regular.scalarGNSCutCyclicMap_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGNSCutCyclicMap_norm_le (P : SiteProfile) (R : ℝ)
    (v : ScalarGNSHilbert P) : ‖scalarGNSCutCyclicMap P R v‖ ≤ ‖v‖ := …
```

**theorem** `TGLV350.Regular.scalarGNSCutCyclicMap_joint_zero` (proof elided · prova elidida)

```lean
theorem scalarGNSCutCyclicMap_joint_zero (P : SiteProfile) (v : ScalarGNSHilbert P)
    (h : ∀ n : ℕ, scalarGNSCutCyclicMap P (n : ℝ) v = 0) : v = 0 := …
```

**theorem** `TGLV350.Regular.scalarGNSCutCyclicMap_denseRange` (proof elided · prova elidida)

> Each contraction has dense range in its concrete cyclic GNS target.
> This asserts neither surjectivity nor injectivity of an individual contraction.

```lean
theorem scalarGNSCutCyclicMap_denseRange (P : SiteProfile) (R : ℝ) :
    DenseRange (scalarGNSCutCyclicMap P R) := …
```

### `TGLExt.V350ScalarCutNormality` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarCutNormality.lean)

**theorem** `TGLV350.Regular.dualCutFunctional_re_tendsto` (proof elided · prova elidida)

```lean
theorem dualCutFunctional_re_tendsto {ι : Type*} [Preorder ι]
    (A : ι → RegularHilbert H →L[ℂ] RegularHilbert H)
    (B : RegularHilbert H →L[ℂ] RegularHilbert H) (hmono : Monotone A)
    (hlim : ∀ v, Tendsto (fun i => A i v) atTop (𝓝 (B v)))
    (R : ℝ) (v : RegularHilbert H) :
    Tendsto (fun i => (dualCutFunctional R v (A i)).re) atTop
      (𝓝 (dualCutFunctional R v B).re) := …
```

**theorem** `TGLV350.Regular.scalarCut_tendsto_internal_isLUB` (proof elided · prova elidida)

> Normality criterion on the original N: positive increasing nets converge
> in every bounded cut reading to their internal supremum, without a supplied
> strong-convergence premise. It applies to nonnegative radii in particular.

```lean
theorem scalarCut_tendsto_internal_isLUB (P : SiteProfile)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (B : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hB : IsLUB (Set.range A) B)
    (R : ℝ) :
    Tendsto (fun i => (dualCutFunctional R (regularVacuum P) (A i).val).re) atTop
      (𝓝 (dualCutFunctional R (regularVacuum P) B.val).re) := …
```

### `TGLExt.V350ScalarCutVacuum` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarCutVacuum.lean)

**def** `TGLV350.Regular.scalarCutVacuum`

> A finite-interval vector in the existing ambient L² space. It is not normalized
> to a state and no separating property is included in its definition.

```lean
def scalarCutVacuum (P : SiteProfile) (R : ℝ) :
    RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  (Real.sqrt dualHaarFactor : ℝ) •
    indicatorConstLp 2 (measurableSet_Ioc (a := -R) (b := R)) (by simp) (regularVacuum P)
```

**theorem** `TGLV350.Regular.scalarCutVacuum_ae` (proof elided · prova elidida)

```lean
theorem scalarCutVacuum_ae (P : SiteProfile) (R : ℝ) :
    (scalarCutVacuum P R : ℝ → RegularHilbert (TowerHilbert P)) =ᵐ[volume]
      (Set.Ioc (-R) R).indicator (fun _ => (Real.sqrt dualHaarFactor : ℝ) • regularVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarGNSCutMap_embedding_eq_action` (proof elided · prova elidida)

> The cut of every finite-ideal GNS vector is generated from the same cut vacuum.

```lean
theorem scalarGNSCutMap_embedding_eq_action (P : SiteProfile) (R : ℝ)
    (A : finiteDualLeftIdeal P) :
    scalarGNSCutMap P R (scalarGNSEmbedding P A) =
      dualOrbitRepresentation A.val.val (scalarCutVacuum P R) := …
```

**theorem** `TGLV350.Regular.scalarCutVacuum_mem_closure_cut_range` (proof elided · prova elidida)

```lean
theorem scalarCutVacuum_mem_closure_cut_range (P : SiteProfile) (R : ℝ) :
    scalarCutVacuum P R ∈ closure (Set.range (scalarGNSCutMap P R)) := …
```

### `TGLExt.V350ScalarCutVectorFunctional` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarCutVectorFunctional.lean)

**theorem** `TGLV350.Regular.scalarCutVacuum_inner_action` (proof elided · prova elidida)

> The same bounded functional is realized by the concrete cutoff vector,
> for every operator of the ambient regular Hilbert space and R ≥ 0.

```lean
theorem scalarCutVacuum_inner_action (P : SiteProfile) (R : ℝ) (hR : 0 ≤ R)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) :
    inner ℂ (scalarCutVacuum P R) (dualOrbitRepresentation A (scalarCutVacuum P R)) =
      dualCutFunctional R (regularVacuum P) A := …
```

**theorem** `TGLV350.Regular.scalarCutLinear_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarCutLinear_norm_sq (P : SiteProfile) (R : ℝ) (hR : 0 ≤ R)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) :
    ‖dualOrbitRepresentation A (scalarCutVacuum P R)‖ ^ 2 =
      (dualCutFunctional R (regularVacuum P) (star A * A)).re := …
```

### `TGLExt.V350ScalarDualWeight` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarDualWeight.lean)

**def** `TGLV350.Regular.scalarDualWeight`

> Scalar evaluation of the actual dual form at the same tower vacuum,
> embedded in the unit interval. This is a weight, not a trace.

```lean
def scalarDualWeight (P : SiteProfile) (A : PositiveCoreInput P) : ℝ≥0∞ :=
  dualQuadraticIntegral A.val (regularVacuum P)
```

**theorem** `TGLV350.Regular.scalarDualWeight_zero` (proof elided · prova elidida)

```lean
theorem scalarDualWeight_zero (P : SiteProfile) :
    scalarDualWeight P (PositiveCoreInput.zero P) = 0 := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_add` (proof elided · prova elidida)

```lean
theorem scalarDualWeight_add (P : SiteProfile) (A B : PositiveCoreInput P) :
    scalarDualWeight P (A.add B) = scalarDualWeight P A + scalarDualWeight P B := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_scale` (proof elided · prova elidida)

```lean
theorem scalarDualWeight_scale (P : SiteProfile) (r : ℝ≥0) (A : PositiveCoreInput P) :
    scalarDualWeight P (A.scale r) = (r : ℝ≥0∞) * scalarDualWeight P A := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_mono` (proof elided · prova elidida)

```lean
theorem scalarDualWeight_mono (P : SiteProfile) (A B : PositiveCoreInput P) (hAB : A ≤ B) :
    scalarDualWeight P A ≤ scalarDualWeight P B := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_faithful` (proof elided · prova elidida)

```lean
theorem scalarDualWeight_faithful (P : SiteProfile) (A : PositiveCoreInput P) :
    scalarDualWeight P A = 0 ↔ A = PositiveCoreInput.zero P := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_normal` (proof elided · prova elidida)

> Normality uses an internal directed supremum in N, not a separately
> assumed ambient strong limit.

```lean
theorem scalarDualWeight_normal (P : SiteProfile)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    scalarDualWeight P ⟨S.val,S.property,positive_internal_isLUB_nonneg P A S hpos hS⟩ =
      ⨆ i, scalarDualWeight P ⟨(A i).val,(A i).property,hpos i⟩ := …
```

**theorem** `TGLV350.Regular.HasFiniteDualSquare.scalar_finite` (proof elided · prova elidida)

```lean
theorem HasFiniteDualSquare.scalar_finite (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hf : HasFiniteDualSquare A) :
    dualQuadraticIntegral (star A * A) (regularVacuum P) < ⊤ := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_square_finite_strong_density` (proof elided · prova elidida)

> The already constructed complex left ideal is strongly dense in N,
> and all of its squares have finite scalar weight.

```lean
theorem scalarDualWeight_square_finite_strong_density (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → dualQuadraticIntegral
      (star (A.val * regularAverage P h) * (A.val * regularAverage P h)) (regularVacuum P) < ⊤) ∧
    (∀ h : ℝ, A.val * regularAverage P h ∈ regularCoreAlgebra P) ∧
    (∀ v, Tendsto (fun h : ℝ => (A.val * regularAverage P h) v) (𝓝[>] 0) (𝓝 (A.val v))) := …
```

**theorem** `TGLV350.Regular.scalarDualWeight_bounded_base_value` (proof elided · prova elidida)

> On a bounded base-valued output, scalar evaluation agrees with the
> original vector state on that very base element.

```lean
theorem scalarDualWeight_bounded_base_value (P : SiteProfile) (A : PositiveCoreInput P)
    (D : (theFactorObject P).toStarSubalgebra)
    (hrep : ∀ v, dualQuadraticIntegral A.val v =
      ENNReal.ofReal (inner ℂ v (fibre D.val v)).re) :
    scalarDualWeight P A = ENNReal.ofReal (inner ℂ (hOmega P) (D.val (hOmega P))).re := …
```

### `TGLExt.V350ScalarDualWeightFaithfulness` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarDualWeightFaithfulness.lean)

**def** `TGLV350.Regular.regularVacuum`

```lean
def regularVacuum (P : SiteProfile) : RegularHilbert (TowerHilbert P) :=
  testVector (hOmega P)
```

**theorem** `TGLV350.Regular.regularVacuum_norm` (proof elided · prova elidida)

```lean
theorem regularVacuum_norm (P : SiteProfile) : ‖regularVacuum P‖ = 1 := …
```

**theorem** `TGLV350.Regular.fixedCore_regularVacuum_separating` (proof elided · prova elidida)

> The interval vacuum is separating for F, using the original tower's
> separating vector and the proved fixed-base identification.

```lean
theorem fixedCore_regularVacuum_separating (P : SiteProfile)
    (B : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hB : B ∈ dualFixedCore P) (hzero : B (regularVacuum P) = 0) : B = 0 := …
```

**theorem** `TGLV350.Regular.dualResolvent_fixes_zero_form_vector` (proof elided · prova elidida)

```lean
theorem dualResolvent_fixes_zero_form_vector
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (v : RegularHilbert H) (hv : dualQuadraticIntegral A v = 0) : R v = v := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_vacuum_faithful` (proof elided · prova elidida)

> Evaluating the dual form at the interval vacuum is faithful on N+.
> Finitude is checked before toReal is used; the resolvent is in F.

```lean
theorem dualQuadraticIntegral_vacuum_faithful (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hm : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A) :
    dualQuadraticIntegral A (regularVacuum P) = 0 ↔ A = 0 := …
```

### `TGLExt.V350ScalarGNSAction` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSAction.lean)

**def** `TGLV350.Regular.scalarGNSLeftProduct`

```lean
def scalarGNSLeftProduct (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (A : finiteDualLeftIdeal P) :
    finiteDualLeftIdeal P :=
  ⟨B * A.val,finiteDualLeftIdeal_left_mul P B A.val A.property⟩
```

**def** `TGLV350.Regular.scalarGNSAmbientAction`

> The ambient left action uses the same dual orbit at every coordinate.
> Restriction to the completed GNS range is a separate step.

```lean
def scalarGNSAmbientAction (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  operatorFieldLift (dualIntegralFamily B.val)
```

**theorem** `TGLV350.Regular.scalarGNSAmbientAction_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGNSAmbientAction_norm_le (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    ‖scalarGNSAmbientAction P B‖ ≤ ‖B.val‖ := …
```

**theorem** `TGLV350.Regular.scalarGNSAmbientAction_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGNSAmbientAction_intertwines (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (A : finiteDualLeftIdeal P) :
    scalarGNSAmbientAction P B (scalarGNSOrbit P A) =
      scalarGNSOrbit P (scalarGNSLeftProduct P B A) := …
```

### `TGLExt.V350ScalarGNSCompletion` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSCompletion.lean)

**def** `TGLV350.Regular.scalarGNSSubspace`

> Completion of the actual finite-square orbit range, in the ambient L² norm.
> No density claim about the maximal scalar-weight domain is built into this definition.

```lean
def scalarGNSSubspace (P : SiteProfile) :
    Submodule ℂ (RegularHilbert (RegularHilbert (TowerHilbert P))) :=
  (scalarGNSLinear P).range.topologicalClosure
```

**abbrev** `TGLV350.Regular.ScalarGNSHilbert`

```lean
abbrev ScalarGNSHilbert (P : SiteProfile) := scalarGNSSubspace P
```

**instance** `TGLV350.Regular.scalarGNSCompleteSpace`

```lean
instance scalarGNSCompleteSpace (P : SiteProfile) : CompleteSpace (ScalarGNSHilbert P) :=
  Submodule.topologicalClosure.completeSpace (scalarGNSLinear P).range
```

**def** `TGLV350.Regular.scalarGNSEmbedding`

```lean
def scalarGNSEmbedding (P : SiteProfile) : finiteDualLeftIdeal P →ₗ[ℂ] ScalarGNSHilbert P :=
  (scalarGNSLinear P).codRestrict (scalarGNSSubspace P)
    (fun A => (scalarGNSLinear P).range.le_topologicalClosure ⟨A,rfl⟩)
```

**theorem** `TGLV350.Regular.scalarGNSEmbedding_injective` (proof elided · prova elidida)

```lean
theorem scalarGNSEmbedding_injective (P : SiteProfile) :
    Function.Injective (scalarGNSEmbedding P) := …
```

**theorem** `TGLV350.Regular.scalarGNSAmbientAction_preserves` (proof elided · prova elidida)

```lean
theorem scalarGNSAmbientAction_preserves (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    ∀ v ∈ scalarGNSSubspace P, scalarGNSAmbientAction P B v ∈ scalarGNSSubspace P := …
```

**def** `TGLV350.Regular.scalarGNSAction`

```lean
def scalarGNSAction (P : SiteProfile) (B : (regularCoreAlgebra P).toStarSubalgebra) :
    ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P :=
  (scalarGNSAmbientAction P B).restrict (scalarGNSAmbientAction_preserves P B)
```

**theorem** `TGLV350.Regular.scalarGNSAction_apply` (proof elided · prova elidida)

```lean
theorem scalarGNSAction_apply (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (v : ScalarGNSHilbert P) :
    (scalarGNSAction P B v).val = scalarGNSAmbientAction P B v.val := …
```

**theorem** `TGLV350.Regular.scalarGNSAction_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGNSAction_norm_le (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) : ‖scalarGNSAction P B‖ ≤ ‖B.val‖ := …
```

**theorem** `TGLV350.Regular.scalarGNSAction_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGNSAction_intertwines (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (A : finiteDualLeftIdeal P) :
    scalarGNSAction P B (scalarGNSEmbedding P A) =
      scalarGNSEmbedding P (scalarGNSLeftProduct P B A) := …
```

### `TGLExt.V350ScalarGNSCutMaps` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSCutMaps.lean)

**theorem** `TGLV350.Regular.measurableCut_operatorFieldLift` (proof elided · prova elidida)

> Measurable cuts commute with a bounded operator field on the same L² space.

```lean
theorem measurableCut_operatorFieldLift (S : Set ℝ) (hS : MeasurableSet S)
    (F : StrongIntegral.Family (H := H)) (f : RegularHilbert H) :
    measurableCut S hS (operatorFieldLift F f) =
      operatorFieldLift F (measurableCut S hS f) := …
```

**theorem** `TGLV350.Regular.measurableCut_nat_joint_zero` (proof elided · prova elidida)

> Exhausting cuts are jointly injective; no individual cut is asserted faithful.

```lean
theorem measurableCut_nat_joint_zero (f : RegularHilbert H)
    (h : ∀ n : ℕ, measurableCut (Set.Ioc (-(n : ℝ)) (n : ℝ)) measurableSet_Ioc f = 0) :
    f = 0 := …
```

**def** `TGLV350.Regular.scalarGNSCutMap`

> A contraction from the actual scalar GNS completion into its ambient L² space.
> Its identification with the bounded cut functional is a separate norm theorem.

```lean
def scalarGNSCutMap (P : SiteProfile) (R : ℝ) :
    ScalarGNSHilbert P →L[ℂ] RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  (measurableCut (Set.Ioc (-R) R) measurableSet_Ioc).comp (scalarGNSSubspace P).subtypeL
```

**theorem** `TGLV350.Regular.scalarGNSCutMap_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGNSCutMap_norm_le (P : SiteProfile) (R : ℝ) (v : ScalarGNSHilbert P) :
    ‖scalarGNSCutMap P R v‖ ≤ ‖v‖ := …
```

**theorem** `TGLV350.Regular.scalarGNSCutMap_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGNSCutMap_intertwines (P : SiteProfile) (R : ℝ)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (v : ScalarGNSHilbert P) :
    scalarGNSCutMap P R (scalarGNSRepresentation P B v) =
      dualOrbitRepresentation B.val (scalarGNSCutMap P R v) := …
```

**theorem** `TGLV350.Regular.scalarGNSCutMap_joint_zero` (proof elided · prova elidida)

```lean
theorem scalarGNSCutMap_joint_zero (P : SiteProfile) (v : ScalarGNSHilbert P)
    (h : ∀ n : ℕ, scalarGNSCutMap P (n : ℝ) v = 0) : v = 0 := …
```

### `TGLExt.V350ScalarGNSCutNorm` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSCutNorm.lean)

**theorem** `TGLV350.Regular.measurableCut_norm_sq` (proof elided · prova elidida)

```lean
theorem measurableCut_norm_sq (S : Set ℝ) (hS : MeasurableSet S) (f : RegularHilbert H) :
    ‖measurableCut S hS f‖ ^ 2 = ∫ x : ℝ in S, ‖f x‖ ^ 2 := …
```

**theorem** `TGLV350.Regular.dualCutFunctional_square_re` (proof elided · prova elidida)

```lean
theorem dualCutFunctional_square_re (R : ℝ) (v : RegularHilbert H)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    (dualCutFunctional R v (star A * A)).re =
      dualHaarFactor * ∫ s in (-R)..R, ‖dualAmbient s A v‖ ^ 2 := …
```

**theorem** `TGLV350.Regular.scalarGNSCutMap_embedding_norm_sq` (proof elided · prova elidida)

> The cutoff contraction realizes exactly the bounded functional already constructed.
> The factor is the original Haar factor; no new normalization or state is inserted.

```lean
theorem scalarGNSCutMap_embedding_norm_sq (P : SiteProfile) (R : ℝ) (hR : 0 ≤ R)
    (A : finiteDualLeftIdeal P) :
    ‖scalarGNSCutMap P R (scalarGNSEmbedding P A)‖ ^ 2 =
      (dualCutFunctional R (regularVacuum P) (star A.val.val * A.val.val)).re := …
```

### `TGLExt.V350ScalarGNSGeneratorTransport` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSGeneratorTransport.lean)

**theorem** `TGLV350.Regular.dualOrbit_generated_mem` (proof elided · prova elidida)

```lean
theorem dualOrbit_generated_mem
    (S : Set (RegularHilbert H →L[ℂ] RegularHilbert H))
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : A ∈ generatedAlgebra S) :
    dualOrbitRepresentation A ∈ generatedAlgebra ((dualOrbitRepresentation (H := H)) '' S) := …
```

**theorem** `TGLV350.Regular.regularGenerators_star` (proof elided · prova elidida)

```lean
theorem regularGenerators_star (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : A ∈ regularGenerators P) : star A ∈ regularGenerators P := …
```

**def** `TGLV350.Regular.scalarCoreGenerators`

```lean
def scalarCoreGenerators (P : SiteProfile) : Set (regularCoreAlgebra P).toStarSubalgebra :=
  {A | A.val ∈ regularGenerators P}
```

**theorem** `TGLV350.Regular.dualOrbit_core_commutation_from_generators` (proof elided · prova elidida)

> Bicommutant generation is transported through the concrete dual-orbit
> amplification, before restricting to the GNS subspace.

```lean
theorem dualOrbit_core_commutation_from_generators (P : SiteProfile)
    (T : RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)))
    (hT : ∀ A ∈ scalarCoreGenerators P, Commute T (dualOrbitRepresentation A.val)) :
    ∀ A : (regularCoreAlgebra P).toStarSubalgebra,
      Commute T (dualOrbitRepresentation A.val) := …
```

**theorem** `TGLV350.Regular.scalarGNS_commutation_from_generators` (proof elided · prova elidida)

> The actual scalar GNS representation is generated by the represented
> regular generators. There is no residual normality or density hypothesis.

```lean
theorem scalarGNS_commutation_from_generators (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : ∀ A ∈ scalarCoreGenerators P, Commute T (scalarGNSRepresentation P A)) :
    ∀ A : (regularCoreAlgebra P).toStarSubalgebra,
      Commute T (scalarGNSRepresentation P A) := …
```

### `TGLExt.V350ScalarGNSLinear` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSLinear.lean)

**theorem** `TGLV350.Regular.dualAmbient_add_apply` (proof elided · prova elidida)

```lean
theorem dualAmbient_add_apply {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (s : ℝ)
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    dualAmbient s (A+B) v = dualAmbient s A v + dualAmbient s B v := …
```

**theorem** `TGLV350.Regular.scalarGNSOrbit_ae` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_ae (P : SiteProfile) (A : finiteDualLeftIdeal P) :
    (scalarGNSOrbit P A : ℝ → RegularHilbert (TowerHilbert P)) =ᵐ[volume]
      fun s => (Real.sqrt dualHaarFactor : ℝ) • dualAmbient s A.val.val (regularVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarGNSOrbit_add` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_add (P : SiteProfile) (A B : finiteDualLeftIdeal P) :
    scalarGNSOrbit P (A+B) = scalarGNSOrbit P A + scalarGNSOrbit P B := …
```

**theorem** `TGLV350.Regular.scalarGNSOrbit_smul` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_smul (P : SiteProfile) (c : ℂ) (A : finiteDualLeftIdeal P) :
    scalarGNSOrbit P (c • A) = c • scalarGNSOrbit P A := …
```

**def** `TGLV350.Regular.scalarGNSLinear`

```lean
def scalarGNSLinear (P : SiteProfile) :
    finiteDualLeftIdeal P →ₗ[ℂ] RegularHilbert (RegularHilbert (TowerHilbert P)) where
  toFun := scalarGNSOrbit P
  map_add' := scalarGNSOrbit_add P
  map_smul' := scalarGNSOrbit_smul P
```

**theorem** `TGLV350.Regular.scalarGNSOrbit_zero_iff` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_zero_iff (P : SiteProfile) (A : finiteDualLeftIdeal P) :
    scalarGNSOrbit P A = 0 ↔ A = 0 := …
```

**theorem** `TGLV350.Regular.scalarGNSLinear_injective` (proof elided · prova elidida)

```lean
theorem scalarGNSLinear_injective (P : SiteProfile) :
    Function.Injective (scalarGNSLinear P) := …
```

### `TGLExt.V350ScalarGNSNormality` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSNormality.lean)

**theorem** `TGLV350.Regular.operator_le_of_sub_nonneg` (proof elided · prova elidida)

```lean
theorem operator_le_of_sub_nonneg {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (A B : H →L[ℂ] H) (h : 0 ≤ B-A) : A ≤ B := …
```

**theorem** `TGLV350.Regular.dualOrbitRepresentation_nonneg` (proof elided · prova elidida)

```lean
theorem dualOrbitRepresentation_nonneg {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    0 ≤ dualOrbitRepresentation A := …
```

**theorem** `TGLV350.Regular.scalarGNSRepresentation_nonneg` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_nonneg (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (hB : 0 ≤ B) :
    0 ≤ scalarGNSRepresentation P B := …
```

**theorem** `TGLV350.Regular.scalarGNSRepresentation_monotone` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_monotone (P : SiteProfile) :
    Monotone (scalarGNSRepresentation P) := …
```

**theorem** `TGLV350.Regular.scalarGNSRepresentation_preserves_positive_isLUB` (proof elided · prova elidida)

> Normality in order of the actual representation on H_I. The strong limit
> is constructed from the internal supremum, rather than supplied as a premise.

```lean
theorem scalarGNSRepresentation_preserves_positive_isLUB (P : SiteProfile)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (B : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ T i) (hmono : Monotone T)
    (hB : IsLUB (Set.range T) B) :
    IsLUB (Set.range (fun i => scalarGNSRepresentation P (T i)))
      (scalarGNSRepresentation P B) := …
```

**theorem** `TGLV350.Regular.scalarGNSRepresentation_preserves_positive_directed_isLUB` (proof elided · prova elidida)

> The same statement for all nonempty directed positive subsets of N.
> This theorem does not identify the maximal scalar GNS domain or prove KMS.

```lean
theorem scalarGNSRepresentation_preserves_positive_directed_isLUB (P : SiteProfile)
    (S : Set (regularCoreAlgebra P).toStarSubalgebra)
    (B : (regularCoreAlgebra P).toStarSubalgebra)
    (hne : S.Nonempty) (hdir : DirectedOn (· ≤ ·) S)
    (hpos : ∀ A ∈ S, 0 ≤ A) (hB : IsLUB S B) :
    IsLUB (scalarGNSRepresentation P '' S) (scalarGNSRepresentation P B) := …
```

### `TGLExt.V350ScalarGNSOrbit` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSOrbit.lean)

**theorem** `TGLV350.Regular.scalarOrbit_memLp` (proof elided · prova elidida)

> Square integrability of the actual dual orbit follows from the finite
> weight, with the fixed positive Haar factor removed explicitly.

```lean
theorem scalarOrbit_memLp (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : HasFiniteDualSquare A) :
    MemLp (fun s : ℝ => dualAmbient s A (regularVacuum P)) 2 := …
```

**def** `TGLV350.Regular.scalarGNSOrbit`

> An orbit vector in a concrete Hilbert space. Completion of its range,
> the left representation and the Tomita operator are separate constructions.

```lean
def scalarGNSOrbit (P : SiteProfile) (A : finiteDualLeftIdeal P) :
    RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  (Real.sqrt dualHaarFactor : ℝ) •
    (scalarOrbit_memLp P A.val.val A.property).toLp
      (fun s : ℝ => dualAmbient s A.val.val (regularVacuum P))
```

**theorem** `TGLV350.Regular.scalarGNSOrbit_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_norm_sq (P : SiteProfile) (A : finiteDualLeftIdeal P) :
    ENNReal.ofReal (‖scalarGNSOrbit P A‖ ^ 2) =
      dualQuadraticIntegral (star A.val.val * A.val.val) (regularVacuum P) := …
```

### `TGLExt.V350ScalarGNSRepresentation` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSRepresentation.lean)

**def** `TGLV350.Regular.scalarGNSRepresentation`

```lean
def scalarGNSRepresentation (P : SiteProfile) :
    (regularCoreAlgebra P).toStarSubalgebra →⋆ₐ[ℂ]
      (ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) :=
  reducingStarRepresentation
    (dualOrbitRepresentation.comp (regularCoreAlgebra P).toStarSubalgebra.subtype)
    (scalarGNSSubspace P) (scalarGNSAmbientAction_preserves P)
```

**theorem** `TGLV350.Regular.scalarGNSEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem scalarGNSEmbedding_denseRange (P : SiteProfile) :
    DenseRange (scalarGNSEmbedding P) := …
```

**theorem** `TGLV350.Regular.scalarGNSRepresentation_zero_iff` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_zero_iff (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    scalarGNSRepresentation P B = 0 ↔ B = 0 := …
```

**theorem** `TGLV350.Regular.scalarGNSRepresentation_injective` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_injective (P : SiteProfile) :
    Function.Injective (scalarGNSRepresentation P) := …
```

### `TGLExt.V350ScalarGNSStarApproximation` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSStarApproximation.lean)

**def** `TGLV350.Regular.scalarGNSLeftRegularization`

> Left regularization suffices on the finite ideal itself.

```lean
def scalarGNSLeftRegularization (P : SiteProfile) (A : finiteDualLeftIdeal P) (h : ℝ) :
    finiteDualLeftIdeal P :=
  scalarGNSLeftProduct P
    ⟨star (regularAverage P h),
      (regularCoreAlgebra P).toStarSubalgebra.star_mem' (regularAverage_mem P h)⟩ A
```

**theorem** `TGLV350.Regular.scalarGNSLeftRegularization_mem_starCore` (proof elided · prova elidida)

```lean
theorem scalarGNSLeftRegularization_mem_starCore (P : SiteProfile)
    (A : finiteDualLeftIdeal P) (h : ℝ) (hh : 0 < h) :
    (scalarGNSLeftRegularization P A h).val ∈ finiteDualStarCore P := …
```

**theorem** `TGLV350.Regular.scalarGNSOrbit_leftRegularization_tendsto` (proof elided · prova elidida)

```lean
theorem scalarGNSOrbit_leftRegularization_tendsto (P : SiteProfile)
    (A : finiteDualLeftIdeal P) :
    Tendsto (fun h : ℝ => scalarGNSOrbit P (scalarGNSLeftRegularization P A h))
      (𝓝[>] 0) (𝓝 (scalarGNSOrbit P A)) := …
```

### `TGLExt.V350ScalarGNSStarDensity` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSStarDensity.lean)

**def** `TGLV350.Regular.scalarGNSStarEmbedding`

```lean
def scalarGNSStarEmbedding (P : SiteProfile) (A : finiteDualStarCore P) :
    ScalarGNSHilbert P := scalarGNSEmbedding P ⟨A.val,A.property.1⟩
```

**theorem** `TGLV350.Regular.scalarGNSEmbedding_leftRegularization_tendsto` (proof elided · prova elidida)

```lean
theorem scalarGNSEmbedding_leftRegularization_tendsto (P : SiteProfile)
    (A : finiteDualLeftIdeal P) :
    Tendsto (fun h : ℝ => scalarGNSEmbedding P (scalarGNSLeftRegularization P A h))
      (𝓝[>] 0) (𝓝 (scalarGNSEmbedding P A)) := …
```

**theorem** `TGLV350.Regular.scalarGNSStarEmbedding_denseRange` (proof elided · prova elidida)

> Density is in the Hilbert norm inherited from the scalar weight, not
> merely strong operator density of the algebraic domain inside N.

```lean
theorem scalarGNSStarEmbedding_denseRange (P : SiteProfile) :
    DenseRange (scalarGNSStarEmbedding P) := …
```

### `TGLExt.V350ScalarGNSStrongContinuity` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSStrongContinuity.lean)

**theorem** `TGLV350.Regular.scalarGNSRepresentation_tendsto_of_uniformly_bounded` (proof elided · prova elidida)

> Transfer bounded strong nets to the actual completed finite-ideal representation.
> This does not claim closability of the involutive graph.

```lean
theorem scalarGNSRepresentation_tendsto_of_uniformly_bounded (P : SiteProfile)
    {ι : Type*} {l : Filter ι}
    (T : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (C : ℝ)
    (hbound : ∀ i, ‖(T i).val‖ ≤ C)
    (hT : ∀ v, Tendsto (fun i => (T i).val v) l (𝓝 (B.val v)))
    (v : ScalarGNSHilbert P) :
    Tendsto (fun i => scalarGNSRepresentation P (T i) v) l
      (𝓝 (scalarGNSRepresentation P B v)) := …
```

### `TGLExt.V350ScalarGNSVonNeumann` · v357 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGNSVonNeumann.lean)

**theorem** `TGLV350.Regular.rangePreimageEquivalence` (proof elided · prova elidida)

```lean
private theorem rangePreimageEquivalence {A B C : Type} (f : A → C) (g : B → C)
    (he : Set.range f = Set.range g) (z : C) :
    (∃ a, z = f a) ↔ ∃ b, z = g b := …
```

**theorem** `TGLV350.Regular.conjugatedRange` (proof elided · prova elidida)

```lean
private theorem conjugatedRange {A X Y : Type} (e : X → Y) (f : A → X) (g : A → Y)
    (he : ∀ a, e (f a) = g a) : e '' Set.range f = Set.range g := …
```

**theorem** `TGLV350.Regular.transportedGeneratedPreimage` (proof elided · prova elidida)

```lean
private theorem transportedGeneratedPreimage {H K A : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [NormedAddCommGroup K] [InnerProductSpace ℂ K] [CompleteSpace K]
    (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (K →L[ℂ] K))
    (f : A → (H →L[ℂ] H)) (g : A → (K →L[ℂ] K))
    (he : ∀ a, e (f a) = g a)
    (hg : ∀ B, B ∈ generatedAlgebra (Set.range g) ↔ ∃ a, B = g a)
    (B : H →L[ℂ] H) :
    B ∈ generatedAlgebra (Set.range f) ↔ ∃ a, B = f a := …
```

**theorem** `TGLV350.Regular.actualImageEquality` (proof elided · prova elidida)

```lean
private theorem actualImageEquality {A B : Type} (s : Set B) (f : A → B)
    (h : ∀ b, b ∈ s ↔ ∃ a, b = f a) : s = Set.range f := …
```

**theorem** `TGLV350.Regular.scalarGaussianImage_ambient_invariant` (proof elided · prova elidida)

```lean
theorem scalarGaussianImage_ambient_invariant (P : SiteProfile)
    (a : (dualOrbitVonNeumann (regularCoreAlgebra P)).toStarSubalgebra)
    (v : RegularHilbert (RegularHilbert (TowerHilbert P)))
    (hv : v ∈ scalarGaussianImage P) : a.val v ∈ scalarGaussianImage P := …
```

**def** `TGLV350.Regular.scalarGaussianRestrictedAmbientRepresentation`

```lean
def scalarGaussianRestrictedAmbientRepresentation (P : SiteProfile) :
    (dualOrbitVonNeumann (regularCoreAlgebra P)).toStarSubalgebra →⋆ₐ[ℂ]
      (scalarGaussianImage P →L[ℂ] scalarGaussianImage P) :=
  reducingStarRepresentation
    (dualOrbitVonNeumann (regularCoreAlgebra P)).toStarSubalgebra.subtype
    (scalarGaussianImage P) (scalarGaussianImage_ambient_invariant P)
```

**theorem** `TGLV350.Regular.scalarGaussianRestrictedAmbient_dual` (proof elided · prova elidida)

```lean
theorem scalarGaussianRestrictedAmbient_dual (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra) :
    scalarGaussianRestrictedAmbientRepresentation P
      ⟨dualOrbitRepresentation a.val,
        (mem_dualOrbitVonNeumann_iff (regularCoreAlgebra P) _).mpr ⟨a.val,a.property,rfl⟩⟩ =
      scalarGaussianImageRepresentation P a := …
```

**theorem** `TGLV350.Regular.scalarGaussianRestrictedAmbient_range` (proof elided · prova elidida)

```lean
theorem scalarGaussianRestrictedAmbient_range (P : SiteProfile) :
    Set.range (scalarGaussianRestrictedAmbientRepresentation P) =
      Set.range (scalarGaussianImageRepresentation P) := …
```

**theorem** `TGLV350.Regular.scalarGaussianImage_generated_iff` (proof elided · prova elidida)

> The auxiliary Gaussian image is bicommutant closed, with every ambient
> membership hypothesis discharged for the actual regular core.

```lean
theorem scalarGaussianImage_generated_iff (P : SiteProfile)
    (B : scalarGaussianImage P →L[ℂ] scalarGaussianImage P) :
    B ∈ generatedAlgebra (Set.range (scalarGaussianImageRepresentation P)) ↔
      ∃ a : (regularCoreAlgebra P).toStarSubalgebra,
        B = scalarGaussianImageRepresentation P a := …
```

**theorem** `TGLV350.Regular.scalarGaussianUnitary_conjugates_representation` (proof elided · prova elidida)

```lean
theorem scalarGaussianUnitary_conjugates_representation (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra) :
    (scalarGaussianUnitary P).conjStarAlgEquiv (scalarGNSRepresentation P a) =
      scalarGaussianImageRepresentation P a := …
```

**theorem** `TGLV350.Regular.scalarGaussianUnitary_representation_image` (proof elided · prova elidida)

```lean
theorem scalarGaussianUnitary_representation_image (P : SiteProfile) :
    (scalarGaussianUnitary P).conjStarAlgEquiv '' Set.range (scalarGNSRepresentation P) =
      Set.range (scalarGaussianImageRepresentation P) := …
```

**def** `TGLV350.Regular.scalarGNSVonNeumann`

> The algebra is now proved to equal the actual scalar representation image.
> This definition alone does not assert that fact; see mem_scalarGNSVonNeumann_iff.

```lean
def scalarGNSVonNeumann (P : SiteProfile) : VonNeumannAlgebra (ScalarGNSHilbert P) :=
  generatedAlgebra (Set.range (scalarGNSRepresentation P))
```

**theorem** `TGLV350.Regular.mem_scalarGNSVonNeumann_iff` (proof elided · prova elidida)

```lean
theorem mem_scalarGNSVonNeumann_iff (P : SiteProfile)
    (B : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) :
    B ∈ scalarGNSVonNeumann P ↔
      ∃ a : (regularCoreAlgebra P).toStarSubalgebra, B = scalarGNSRepresentation P a := …
```

**theorem** `TGLV350.Regular.scalarGNSVonNeumann_coe` (proof elided · prova elidida)

```lean
theorem scalarGNSVonNeumann_coe (P : SiteProfile) :
    (scalarGNSVonNeumann P : Set (ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)) =
      Set.range (scalarGNSRepresentation P) := …
```

### `TGLExt.V350ScalarGaussianClosureTransport` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGaussianClosureTransport.lean)

**theorem** `TGLV350.Regular.scalarGaussianImage_separating` (proof elided · prova elidida)

```lean
theorem scalarGaussianImage_separating (P : SiteProfile)
    (B : RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)))
    (hB : B ∈ dualOrbitVonNeumann (regularCoreAlgebra P))
    (hz : B (scalarGaussianVacuum P) = 0) : B = 0 := …
```

**theorem** `TGLV350.Regular.scalarGaussian_maps_graph` (proof elided · prova elidida)

```lean
theorem scalarGaussian_maps_graph (P : SiteProfile) :
    Set.MapsTo (Prod.map (scalarGaussianGNSMap P) (scalarGaussianGNSMap P))
      (scalarTomitaGraph P)
      (vectorTomitaGraph (dualOrbitVonNeumann (regularCoreAlgebra P)) (scalarGaussianVacuum P)) := …
```

**theorem** `TGLV350.Regular.scalarGaussian_maps_graph_closure` (proof elided · prova elidida)

```lean
theorem scalarGaussian_maps_graph_closure (P : SiteProfile) :
    Set.MapsTo (Prod.map (scalarGaussianGNSMap P) (scalarGaussianGNSMap P))
      (closure (scalarTomitaGraph P))
      (closure (vectorTomitaGraph (dualOrbitVonNeumann (regularCoreAlgebra P))
        (scalarGaussianVacuum P))) := …
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_closure_vertical` (proof elided · prova elidida)

> The original scalar-weight GNS graph is closable. The auxiliary graph is
> used only through a continuous injective map of the original Hilbert space.

```lean
theorem scalarTomitaGraph_closure_vertical (P : SiteProfile) (y : ScalarGNSHilbert P)
    (hy : (0,y) ∈ closure (scalarTomitaGraph P)) : y = 0 := …
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_closure_single_valued` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_closure_single_valued (P : SiteProfile)
    (x y z : ScalarGNSHilbert P)
    (hy : (x,y) ∈ closure (scalarTomitaGraph P))
    (hz : (x,z) ∈ closure (scalarTomitaGraph P)) : y = z := …
```

### `TGLExt.V350ScalarGaussianGNSMap` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGaussianGNSMap.lean)

**def** `TGLV350.Regular.scalarGaussianGNSMap`

> An injective contraction from the original H_I to its existing L² ambient
> space. It does not assert that Gaussian multiplication preserves H_I.

```lean
def scalarGaussianGNSMap (P : SiteProfile) : ScalarGNSHilbert P →L[ℂ]
    RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  (realScalarMultiplier gaussianProfile gaussianProfile_continuous
    (fun s => (gaussianProfile_pos s).le) gaussianProfile_le_one).comp
      (scalarGNSSubspace P).subtypeL
```

**theorem** `TGLV350.Regular.scalarGaussianGNSMap_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGaussianGNSMap_norm_le (P : SiteProfile) (v : ScalarGNSHilbert P) :
    ‖scalarGaussianGNSMap P v‖ ≤ ‖v‖ := …
```

**theorem** `TGLV350.Regular.scalarGaussianGNSMap_injective` (proof elided · prova elidida)

```lean
theorem scalarGaussianGNSMap_injective (P : SiteProfile) :
    Function.Injective (scalarGaussianGNSMap P) := …
```

**theorem** `TGLV350.Regular.scalarGaussianGNSMap_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGaussianGNSMap_intertwines (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (v : ScalarGNSHilbert P) :
    scalarGaussianGNSMap P (scalarGNSRepresentation P B v) =
      dualOrbitRepresentation B.val (scalarGaussianGNSMap P v) := …
```

**theorem** `TGLV350.Regular.scalarGaussianGNSMap_embedding` (proof elided · prova elidida)

> The transport sends the original finite-ideal GNS vectors to the orbit of
> the auxiliary separating vector, with exactly the same Haar coefficient.

```lean
theorem scalarGaussianGNSMap_embedding (P : SiteProfile) (A : finiteDualLeftIdeal P) :
    scalarGaussianGNSMap P (scalarGNSEmbedding P A) =
      dualOrbitRepresentation A.val.val (scalarGaussianVacuum P) := …
```

### `TGLExt.V350ScalarGaussianImage` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGaussianImage.lean)

**def** `TGLV350.Regular.scalarGaussianImage`

> The actual closed image of the bounded Gaussian map; no claim that
> Gaussian multiplication preserves the original H_I is used.

```lean
def scalarGaussianImage (P : SiteProfile) :
    Submodule ℂ (RegularHilbert (RegularHilbert (TowerHilbert P))) :=
  (scalarGaussianGNSMap P).range.topologicalClosure
```

**instance** `TGLV350.Regular.scalarGaussianImage_complete`

```lean
instance scalarGaussianImage_complete (P : SiteProfile) : CompleteSpace (scalarGaussianImage P) :=
  Submodule.topologicalClosure.completeSpace (scalarGaussianGNSMap P).range
```

**theorem** `TGLV350.Regular.scalarGaussianImage_invariant` (proof elided · prova elidida)

```lean
theorem scalarGaussianImage_invariant (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    ∀ v ∈ scalarGaussianImage P, dualOrbitRepresentation A.val v ∈ scalarGaussianImage P := …
```

**theorem** `TGLV350.Regular.scalarGaussianVacuum_mem_image` (proof elided · prova elidida)

> Finite-square regular averages place the Gaussian vacuum in the image
> closure. The value at h=0 is never used as an approximation to the identity.

```lean
theorem scalarGaussianVacuum_mem_image (P : SiteProfile) :
    scalarGaussianVacuum P ∈ scalarGaussianImage P := …
```

**def** `TGLV350.Regular.scalarGaussianOrbitLinear`

```lean
def scalarGaussianOrbitLinear (P : SiteProfile) :
    (regularCoreAlgebra P).toStarSubalgebra →ₗ[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)) where
  toFun A := dualOrbitRepresentation A.val (scalarGaussianVacuum P)
  map_add' A B := by simp
  map_smul' c A := by simp
```

**theorem** `TGLV350.Regular.scalarGaussianImage_eq_orbit` (proof elided · prova elidida)

```lean
theorem scalarGaussianImage_eq_orbit (P : SiteProfile) :
    scalarGaussianImage P = (scalarGaussianOrbitLinear P).range.topologicalClosure := …
```

**def** `TGLV350.Regular.scalarGaussianImageMap`

```lean
def scalarGaussianImageMap (P : SiteProfile) :
    ScalarGNSHilbert P →L[ℂ] scalarGaussianImage P :=
  (scalarGaussianGNSMap P).codRestrict (scalarGaussianImage P)
    (fun v => (scalarGaussianGNSMap P).range.le_topologicalClosure ⟨v,rfl⟩)
```

**theorem** `TGLV350.Regular.scalarGaussianImageMap_injective` (proof elided · prova elidida)

```lean
theorem scalarGaussianImageMap_injective (P : SiteProfile) :
    Function.Injective (scalarGaussianImageMap P) := …
```

**theorem** `TGLV350.Regular.scalarGaussianImageMap_denseRange` (proof elided · prova elidida)

```lean
theorem scalarGaussianImageMap_denseRange (P : SiteProfile) :
    DenseRange (scalarGaussianImageMap P) := …
```

### `TGLExt.V350ScalarGaussianRightPairs` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGaussianRightPairs.lean)

**theorem** `TGLV350.Regular.gaussianSandwichAdjoint` (proof elided · prova elidida)

```lean
private theorem gaussianSandwichAdjoint {H E : Type*}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (C : H →L[ℂ] E) (B : E →L[ℂ] E) :
    (C.adjoint.comp (B.comp C)).adjoint = C.adjoint.comp (B.adjoint.comp C) := …
```

**theorem** `TGLV350.Regular.scalarGaussianGNSMap_weightEmbedding` (proof elided · prova elidida)

> The original Gaussian intertwiner acts on the FULL scalar weight ideal.

```lean
theorem scalarGaussianGNSMap_weightEmbedding (P : SiteProfile) (a : scalarWeightLeftIdeal P) :
    scalarGaussianGNSMap P (scalarWeightGNSEmbedding P a) =
      dualOrbitRepresentation a.val.val (scalarGaussianVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarGaussianAdjoint_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGaussianAdjoint_intertwines (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra)
    (v : RegularHilbert (RegularHilbert (TowerHilbert P))) :
    (scalarGaussianGNSMap P).adjoint (dualOrbitRepresentation a.val v) =
      scalarGNSRepresentation P a ((scalarGaussianGNSMap P).adjoint v) := …
```

**def** `TGLV350.Regular.scalarGaussianRightOperator`

```lean
def scalarGaussianRightOperator (P : SiteProfile)
    (B : RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P))) :
    ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P :=
  (scalarGaussianGNSMap P).adjoint.comp (B.comp (scalarGaussianGNSMap P))
```

**theorem** `TGLV350.Regular.scalarGaussianRightOperator_adjoint` (proof elided · prova elidida)

```lean
theorem scalarGaussianRightOperator_adjoint (P : SiteProfile)
    (B : RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P))) :
    star (scalarGaussianRightOperator P B) = scalarGaussianRightOperator P (star B) := …
```

**theorem** `TGLV350.Regular.scalarGaussianRightOperator_right` (proof elided · prova elidida)

```lean
theorem scalarGaussianRightOperator_right (P : SiteProfile)
    (B : RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)))
    (hB : B ∈ (dualOrbitVonNeumann (regularCoreAlgebra P)).commutant)
    (a : scalarWeightLeftIdeal P) :
    scalarGaussianRightOperator P B (scalarWeightGNSEmbedding P a) =
      scalarGNSRepresentation P a.val
        ((scalarGaussianGNSMap P).adjoint (B (scalarGaussianVacuum P))) := …
```

**def** `TGLV350.Regular.scalarGaussianRightAdjointPair`

> Genuine bounded right pairs in the SAME scalar GNS realization.
> The auxiliary state only supplies vectors; the adjoint relation uses original F.

```lean
def scalarGaussianRightAdjointPair (P : SiteProfile)
    (B : RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)))
    (hB : B ∈ (dualOrbitVonNeumann (regularCoreAlgebra P)).commutant) :
    ScalarRightAdjointPair P (scalarGaussianRightOperator P B) where
  vector := (scalarGaussianGNSMap P).adjoint (B (scalarGaussianVacuum P))
  adjointVector := (scalarGaussianGNSMap P).adjoint (star B (scalarGaussianVacuum P))
  right := scalarGaussianRightOperator_right P B hB
  adjoint := by
    intro a
    rw [scalarGaussianRightOperator_adjoint]
    exact scalarGaussianRightOperator_right P (star B)
      ((dualOrbitVonNeumann (regularCoreAlgebra P)).commutant.toStarSubalgebra.star_mem' hB) a
```

### `TGLExt.V350ScalarGaussianUnitary` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGaussianUnitary.lean)

**def** `TGLV350.Regular.scalarGaussianImageRepresentation`

```lean
def scalarGaussianImageRepresentation (P : SiteProfile) :
    (regularCoreAlgebra P).toStarSubalgebra →⋆ₐ[ℂ]
      (scalarGaussianImage P →L[ℂ] scalarGaussianImage P) :=
  reducingStarRepresentation
    (dualOrbitRepresentation.comp (regularCoreAlgebra P).toStarSubalgebra.subtype)
    (scalarGaussianImage P) (scalarGaussianImage_invariant P)
```

**theorem** `TGLV350.Regular.scalarGaussianImageMap_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGaussianImageMap_intertwines (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    (scalarGaussianImageMap P).comp (scalarGNSRepresentation P A) =
      (scalarGaussianImageRepresentation P A).comp (scalarGaussianImageMap P) := …
```

**def** `TGLV350.Regular.scalarGaussianUnitary`

> A linear unitary between H_I and the actual Gaussian image closure.
> This is not scalarTomitaPolarFactor and does not identify two Tomita operators.

```lean
def scalarGaussianUnitary (P : SiteProfile) :
    ScalarGNSHilbert P ≃ₗᵢ[ℂ] scalarGaussianImage P :=
  boundedInjectivePolar (scalarGaussianImageMap P)
    (scalarGaussianImageMap_injective P) (scalarGaussianImageMap_denseRange P)
```

**theorem** `TGLV350.Regular.scalarGaussianUnitary_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGaussianUnitary_intertwines (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (v : ScalarGNSHilbert P) :
    scalarGaussianUnitary P (scalarGNSRepresentation P A v) =
      scalarGaussianImageRepresentation P A (scalarGaussianUnitary P v) := …
```

**def** `TGLV350.Regular.scalarGNSCyclicVector`

> The auxiliary vector lies in the original scalar-weight GNS space.
> Its own modular objects are not identified with those of the original weight.

```lean
def scalarGNSCyclicVector (P : SiteProfile) : ScalarGNSHilbert P :=
  (scalarGaussianUnitary P).symm ⟨scalarGaussianVacuum P,scalarGaussianVacuum_mem_image P⟩
```

**theorem** `TGLV350.Regular.scalarGNSCyclicVector_image` (proof elided · prova elidida)

```lean
theorem scalarGNSCyclicVector_image (P : SiteProfile) :
    scalarGaussianUnitary P (scalarGNSCyclicVector P) =
      ⟨scalarGaussianVacuum P,scalarGaussianVacuum_mem_image P⟩ := …
```

**theorem** `TGLV350.Regular.scalarGNSCyclicVector_separating` (proof elided · prova elidida)

```lean
theorem scalarGNSCyclicVector_separating (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra)
    (h : scalarGNSRepresentation P A (scalarGNSCyclicVector P) = 0) : A = 0 := …
```

**def** `TGLV350.Regular.scalarGaussianOrbitEmbedding`

```lean
def scalarGaussianOrbitEmbedding (P : SiteProfile) :
    (regularCoreAlgebra P).toStarSubalgebra →ₗ[ℂ] scalarGaussianImage P :=
  (scalarGaussianOrbitLinear P).codRestrict (scalarGaussianImage P) (fun A =>
    scalarGaussianImage_invariant P A _ (scalarGaussianVacuum_mem_image P))
```

**theorem** `TGLV350.Regular.scalarGaussianOrbitEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem scalarGaussianOrbitEmbedding_denseRange (P : SiteProfile) :
    DenseRange (scalarGaussianOrbitEmbedding P) := …
```

**theorem** `TGLV350.Regular.scalarGNSCyclicVector_cyclic` (proof elided · prova elidida)

```lean
theorem scalarGNSCyclicVector_cyclic (P : SiteProfile) :
    DenseRange (fun A : (regularCoreAlgebra P).toStarSubalgebra =>
      scalarGNSRepresentation P A (scalarGNSCyclicVector P)) := …
```

### `TGLExt.V350ScalarGaussianVacuum` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarGaussianVacuum.lean)

**def** `TGLV350.Regular.scalarGaussianVacuum`

> An auxiliary vector of the existing orbit representation. It is not used
> to replace the scalar dual weight or to change the physical input.

```lean
def scalarGaussianVacuum (P : SiteProfile) :
    RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  (gaussianProfile_memLp_vector ((Real.sqrt dualHaarFactor : ℂ) • regularVacuum P)).toLp
    (fun s : ℝ => (gaussianProfile s : ℂ) •
      ((Real.sqrt dualHaarFactor : ℂ) • regularVacuum P))
```

**theorem** `TGLV350.Regular.scalarGaussianVacuum_ae` (proof elided · prova elidida)

```lean
theorem scalarGaussianVacuum_ae (P : SiteProfile) :
    (scalarGaussianVacuum P : ℝ → RegularHilbert (TowerHilbert P)) =ᵐ[volume]
      fun s => (gaussianProfile s : ℂ) •
        ((Real.sqrt dualHaarFactor : ℂ) • regularVacuum P) := …
```

**theorem** `TGLV350.Regular.gaussian_zero_action_orbit_ae` (proof elided · prova elidida)

> A zero Gaussian-weighted orbit has zero unweighted orbit almost everywhere.
> Strict positivity is used before any extended integral is evaluated.

```lean
theorem gaussian_zero_action_orbit_ae (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hz : dualOrbitRepresentation A (scalarGaussianVacuum P) = 0) :
    (fun s : ℝ => dualAmbient s A (regularVacuum P)) =ᵐ[volume] 0 := …
```

**theorem** `TGLV350.Regular.scalarGaussianVacuum_separating` (proof elided · prova elidida)

> The Gaussian vector is separating for the concrete image of N, by the
> already established faithfulness of the original scalar dual weight.

```lean
theorem scalarGaussianVacuum_separating (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P)
    (hz : dualOrbitRepresentation A (scalarGaussianVacuum P) = 0) : A = 0 := …
```

### `TGLExt.V350ScalarHomogeneousRightGNS` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarHomogeneousRightGNS.lean)

**def** `TGLV350.Regular.scalarHomogeneousRightProduct`

```lean
def scalarHomogeneousRightProduct {P : SiteProfile} (d : HomogeneousRightData P)
    (A : scalarWeightLeftIdeal P) : scalarWeightLeftIdeal P :=
  ⟨⟨A.val.val * fibre d.left,
    (regularCoreAlgebra P).mul_mem A.val.property (amplified_factor_mem P d.left d.left_mem)⟩,
    scalarWeight_right_homogeneous_finite P d.right d.left d.frequency
      d.right_mem d.homogeneous d.vacuum A⟩
```

**theorem** `TGLV350.Regular.scalarHomogeneousRightOrbit_intertwines` (proof elided · prova elidida)

```lean
theorem scalarHomogeneousRightOrbit_intertwines {P : SiteProfile}
    (d : HomogeneousRightData P) (A : scalarWeightLeftIdeal P) :
    homogeneousRightAmbient d (scalarWeightOrbit P A) =
      scalarWeightOrbit P (scalarHomogeneousRightProduct d A) := …
```

**theorem** `TGLV350.Regular.homogeneousRightAmbient_preserves_GNS` (proof elided · prova elidida)

```lean
theorem homogeneousRightAmbient_preserves_GNS {P : SiteProfile}
    (d : HomogeneousRightData P) :
    ∀ v ∈ scalarGNSSubspace P, homogeneousRightAmbient d v ∈ scalarGNSSubspace P := …
```

**def** `TGLV350.Regular.homogeneousRightGNS`

```lean
def homogeneousRightGNS {P : SiteProfile} (d : HomogeneousRightData P) :
    ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P :=
  (homogeneousRightAmbient d).restrict (homogeneousRightAmbient_preserves_GNS d)
```

**theorem** `TGLV350.Regular.homogeneousRightGNS_intertwines` (proof elided · prova elidida)

```lean
theorem homogeneousRightGNS_intertwines {P : SiteProfile}
    (d : HomogeneousRightData P) (A : scalarWeightLeftIdeal P) :
    homogeneousRightGNS d (scalarWeightGNSEmbedding P A) =
      scalarWeightGNSEmbedding P (scalarHomogeneousRightProduct d A) := …
```

**theorem** `TGLV350.Regular.homogeneousRightGNS_adjoint` (proof elided · prova elidida)

```lean
theorem homogeneousRightGNS_adjoint {P : SiteProfile}
    (d e : HomogeneousRightData P) (hR : e.right = star d.right)
    (hc : e.frequency = -d.frequency) :
    star (homogeneousRightGNS d) = homogeneousRightGNS e := …
```

**theorem** `TGLV350.Regular.scalarWeight_right_adjoint_pairing` (proof elided · prova elidida)

> A pairing on the full scalar-weight domain in the same GNS Hilbert space.
> It is a right-adjoint identity, not yet a global strip-analytic KMS theorem.

```lean
theorem scalarWeight_right_adjoint_pairing {P : SiteProfile}
    (d e : HomogeneousRightData P) (hR : e.right = star d.right)
    (hc : e.frequency = -d.frequency) (A B : scalarWeightLeftIdeal P) :
    inner ℂ (scalarWeightGNSEmbedding P (scalarHomogeneousRightProduct d A))
      (scalarWeightGNSEmbedding P B) =
    inner ℂ (scalarWeightGNSEmbedding P A)
      (scalarWeightGNSEmbedding P (scalarHomogeneousRightProduct e B)) := …
```

**theorem** `TGLV350.Regular.matrixUnitRightGNS_adjoint` (proof elided · prova elidida)

```lean
theorem matrixUnitRightGNS_adjoint (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    star (homogeneousRightGNS (matrixUnitRightData P N i j)) =
      homogeneousRightGNS (matrixUnitTwistedRightData P N i j) := …
```

**theorem** `TGLV350.Regular.matrixUnit_scalarWeight_pairing` (proof elided · prova elidida)

```lean
theorem matrixUnit_scalarWeight_pairing (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (A B : scalarWeightLeftIdeal P) :
    inner ℂ (scalarWeightGNSEmbedding P
      (scalarHomogeneousRightProduct (matrixUnitRightData P N i j) A))
      (scalarWeightGNSEmbedding P B) =
    inner ℂ (scalarWeightGNSEmbedding P A) (scalarWeightGNSEmbedding P
      (scalarHomogeneousRightProduct (matrixUnitTwistedRightData P N i j) B)) := …
```

### `TGLExt.V350ScalarHomogeneousRightOrbit` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarHomogeneousRightOrbit.lean)

**theorem** `TGLV350.Regular.hasFiniteScalarSquare_iff_memLp` (proof elided · prova elidida)

```lean
theorem hasFiniteScalarSquare_iff_memLp (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) :
    HasFiniteScalarSquare P A ↔ MemLp (fun s : ℝ => dualAmbient s A (regularVacuum P)) 2 := …
```

**theorem** `TGLV350.Regular.scalarOrbit_right_homogeneous` (proof elided · prova elidida)

> The right multiplier is a shift on the dual variable together with a
> base commutant operator. This is not a constant right action on coefficients.

```lean
theorem scalarOrbit_right_homogeneous (P : SiteProfile)
    (D Y : TowerHilbert P →L[ℂ] TowerHilbert P) (c : ℝ)
    (hD : D ∈ (theFactorObject P).commutant)
    (he : ∀ t : ℝ, modularConjugation P t D = modularPhase t c • D)
    (hv : Y (hOmega P) = D (hOmega P))
    (A : (regularCoreAlgebra P).toStarSubalgebra) (s : ℝ) :
    dualAmbient s (A.val * fibre Y) (regularVacuum P) =
      fibre D (dualAmbient (s-c) A.val (regularVacuum P)) := …
```

**theorem** `TGLV350.Regular.scalarWeight_right_homogeneous_finite` (proof elided · prova elidida)

```lean
theorem scalarWeight_right_homogeneous_finite (P : SiteProfile)
    (D Y : TowerHilbert P →L[ℂ] TowerHilbert P) (c : ℝ)
    (hD : D ∈ (theFactorObject P).commutant)
    (he : ∀ t : ℝ, modularConjugation P t D = modularPhase t c • D)
    (hv : Y (hOmega P) = D (hOmega P)) (A : scalarWeightLeftIdeal P) :
    HasFiniteScalarSquare P (A.val.val * fibre Y) := …
```

**theorem** `TGLV350.Regular.scalarOrbit_right_matrixUnit` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_matrixUnit (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (s : ℝ) :
    dualAmbient s (A.val * fibre (towerPi P (Matrix.single i j 1))) (regularVacuum P) =
      fibre (rTowerPi P (Matrix.single i j 1))
        (dualAmbient (s-Real.log (localEigenvalue P N i j)) A.val (regularVacuum P)) := …
```

