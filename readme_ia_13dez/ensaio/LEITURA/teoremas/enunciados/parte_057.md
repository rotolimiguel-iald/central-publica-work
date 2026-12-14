<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 57 of 138 · parte 57 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_056.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_058.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V350ScalarRightPairVector` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightPairVector.lean)

**theorem** `TGLV350.Regular.rightVectorValueTransport` (proof elided · prova elidida)

```lean
private theorem rightVectorValueTransport {H : Type*} (D : Set H) (F : D → H)
    (v z w : H) (h : ∃ hv : v ∈ D, F ⟨v,hv⟩ = z) (he : z = w) :
    ∃ hv : v ∈ D, F ⟨v,hv⟩ = w := …
```

**theorem** `TGLV350.Regular.scalarWeightAction_separates_vectors` (proof elided · prova elidida)

```lean
theorem scalarWeightAction_separates_vectors (P : SiteProfile) (x y : ScalarGNSHilbert P)
    (hxy : ∀ a : scalarWeightLeftIdeal P,
      scalarGNSRepresentation P a.val x = scalarGNSRepresentation P a.val y) : x = y := …
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_vector_unique` (proof elided · prova elidida)

```lean
theorem scalarRightAdjointPair_vector_unique {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P}
    (d e : ScalarRightAdjointPair P R) : d.vector = e.vector := …
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_operator_unique` (proof elided · prova elidida)

```lean
theorem scalarRightAdjointPair_operator_unique {P : SiteProfile}
    {R S : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P}
    (d : ScalarRightAdjointPair P R) (e : ScalarRightAdjointPair P S)
    (he : d.vector = e.vector) : R = S := …
```

**def** `TGLV350.Regular.scalarPairedRightChoice`

> Choice supplies a representative pair; the vector below is proved independent of it.

```lean
def scalarPairedRightChoice (P : SiteProfile) (a : scalarPairedRightAlgebra P) :
    ScalarRightAdjointPair P a.val := Classical.choice a.property
```

**def** `TGLV350.Regular.scalarRightPairVector`

```lean
def scalarRightPairVector (P : SiteProfile) :
    scalarPairedRightAlgebra P →ₗ[ℂ] ScalarGNSHilbert P where
  toFun a := (scalarPairedRightChoice P a).vector
  map_add' a b := scalarRightAdjointPair_vector_unique
    (scalarPairedRightChoice P (a+b))
    (scalarRightAdjointPair_add (scalarPairedRightChoice P a) (scalarPairedRightChoice P b))
  map_smul' c a := scalarRightAdjointPair_vector_unique
    (scalarPairedRightChoice P (c • a))
    (scalarRightAdjointPair_smul (scalarPairedRightChoice P a) c)
```

**theorem** `TGLV350.Regular.scalarRightPairVector_of_pair` (proof elided · prova elidida)

```lean
theorem scalarRightPairVector_of_pair (P : SiteProfile)
    (R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (d : ScalarRightAdjointPair P R) :
    scalarRightPairVector P ⟨R,⟨d⟩⟩ = d.vector := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_injective` (proof elided · prova elidida)

```lean
theorem scalarRightPairVector_injective (P : SiteProfile) :
    Function.Injective (scalarRightPairVector P) := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_mul` (proof elided · prova elidida)

```lean
theorem scalarRightPairVector_mul (P : SiteProfile) (a b : scalarPairedRightAlgebra P) :
    scalarRightPairVector P (a*b) = a.val (scalarRightPairVector P b) := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_star` (proof elided · prova elidida)

```lean
theorem scalarRightPairVector_star (P : SiteProfile) (a : scalarPairedRightAlgebra P) :
    scalarRightPairVector P (star a) = (scalarPairedRightChoice P a).adjointVector := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_original_adjoint` (proof elided · prova elidida)

```lean
theorem scalarRightPairVector_original_adjoint (P : SiteProfile) (a : scalarPairedRightAlgebra P) :
    ∃ hv : scalarRightPairVector P a ∈ scalarTomitaAdjointDomain P,
      scalarTomitaAdjoint P ⟨scalarRightPairVector P a,hv⟩ = scalarRightPairVector P (star a) := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_denseRange` (proof elided · prova elidida)

> Norm density of actual right-pair vectors, NOT density in the graph norm of F.

```lean
theorem scalarRightPairVector_denseRange (P : SiteProfile) :
    DenseRange (scalarRightPairVector P) := …
```

### `TGLExt.V350ScalarRightProjectionPair` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightProjectionPair.lean)

**def** `TGLV350.Regular.scalarRightProjectionPair`

> The off-diagonal block is an actual bounded right-adjoint pair,
> constructed from a fixed vector of the original maximal F.

```lean
def scalarRightProjectionPair (P : SiteProfile)
    (η : scalarTomitaAdjointDomain P)
    (hη : scalarTomitaAdjoint P η = (η : ScalarGNSHilbert P)) :
    ScalarRightAdjointPair P
      (hilbertBlockB (scalarRightMultiplicationGraph P η).starProjection) where …
```

**theorem** `TGLV350.Regular.adjointSumSelfAdjoint` (proof elided · prova elidida)

```lean
private theorem adjointSumSelfAdjoint {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (B : H →L[ℂ] H) :
    star (B + star B) = B + star B := …
```

**def** `TGLV350.Regular.scalarRightProjectionElement`

```lean
def scalarRightProjectionElement (P : SiteProfile)
    (η : scalarTomitaAdjointDomain P)
    (hη : scalarTomitaAdjoint P η = (η : ScalarGNSHilbert P)) : scalarPairedRightAlgebra P :=
  let B := hilbertBlockB (scalarRightMultiplicationGraph P η).starProjection
  let d := scalarRightProjectionPair P η hη
  ⟨B + star B,⟨scalarRightAdjointPair_add d (scalarRightAdjointPair_star d)⟩⟩
```

**theorem** `TGLV350.Regular.scalarRightProjectionElement_selfadjoint` (proof elided · prova elidida)

```lean
theorem scalarRightProjectionElement_selfadjoint (P : SiteProfile)
    (η : scalarTomitaAdjointDomain P)
    (hη : scalarTomitaAdjoint P η = (η : ScalarGNSHilbert P)) :
    star (scalarRightProjectionElement P η hη) = scalarRightProjectionElement P η hη := …
```

**theorem** `TGLV350.Regular.projectionWitness_reassociate` (proof elided · prova elidida)

```lean
private theorem projectionWitness_reassociate {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (v : H) :
    hilbertBlockA S.starProjection v + (v - hilbertBlockD S.starProjection v) =
      hilbertProjectionWitness S v := …
```

**theorem** `TGLV350.Regular.scalarRightProjectionElement_vector` (proof elided · prova elidida)

```lean
theorem scalarRightProjectionElement_vector (P : SiteProfile)
    (η : scalarTomitaAdjointDomain P)
    (hη : scalarTomitaAdjoint P η = (η : ScalarGNSHilbert P)) :
    scalarRightPairVector P (scalarRightProjectionElement P η hη) =
      hilbertProjectionWitness (scalarRightMultiplicationGraph P η) η := …
```

**theorem** `TGLV350.Regular.scalarRightProjectionElement_positive` (proof elided · prova elidida)

```lean
theorem scalarRightProjectionElement_positive (P : SiteProfile)
    (η : scalarTomitaAdjointDomain P)
    (hη : scalarTomitaAdjoint P η = (η : ScalarGNSHilbert P))
    (hne : (η : ScalarGNSHilbert P) ≠ 0) :
    0 < (inner ℂ (η : ScalarGNSHilbert P)
      (scalarRightPairVector P (scalarRightProjectionElement P η hη))).re := …
```

**theorem** `TGLV350.Regular.scalarRight_selfadjoint_detects_fixed` (proof elided · prova elidida)

> Every nonzero original F-fixed vector is detected by a genuine
> self-adjoint element of the previously constructed right algebra.

```lean
theorem scalarRight_selfadjoint_detects_fixed (P : SiteProfile)
    (η : scalarTomitaAdjointDomain P)
    (hη : scalarTomitaAdjoint P η = (η : ScalarGNSHilbert P))
    (hne : (η : ScalarGNSHilbert P) ≠ 0) :
    ∃ a : scalarPairedRightAlgebra P, star a = a ∧
      0 < (inner ℂ (η : ScalarGNSHilbert P) (scalarRightPairVector P a)).re := …
```

### `TGLExt.V350ScalarRightRegularization` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightRegularization.lean)

**def** `TGLV350.Regular.scalarRightRegularizationLinear`

```lean
def scalarRightRegularizationLinear (P : SiteProfile) (h : ℝ) :
    scalarWeightLeftIdeal P →ₗ[ℂ] scalarWeightLeftIdeal P where
  toFun := fun a => scalarWeightRightRegularization P a h
  map_add' := by
    intro a b
    apply Subtype.ext
    apply Subtype.ext
    exact add_mul _ _ _
  map_smul' := by
    intro c a
    apply Subtype.ext
    apply Subtype.ext
    exact smul_mul_assoc _ _ _
```

**theorem** `TGLV350.Regular.scalarWeightRightRegularization_norm_le` (proof elided · prova elidida)

```lean
theorem scalarWeightRightRegularization_norm_le (P : SiteProfile)
    (a : scalarWeightLeftIdeal P) (h : ℝ) :
    ‖scalarWeightGNSEmbedding P (scalarWeightRightRegularization P a h)‖ ≤
      ‖scalarWeightGNSEmbedding P a‖ := …
```

**def** `TGLV350.Regular.scalarRightRegularization`

> The right average is constructed on the original full weight ideal,
> then extended by its measured GNS norm bound. No inverse Gaussian map.

```lean
def scalarRightRegularization (P : SiteProfile) (h : ℝ) :
    ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P :=
  ((scalarWeightGNSEmbedding P).comp (scalarRightRegularizationLinear P h)).extendOfNorm
    (scalarWeightGNSEmbedding P)
```

**theorem** `TGLV350.Regular.scalarRightRegularization_embedding` (proof elided · prova elidida)

```lean
theorem scalarRightRegularization_embedding (P : SiteProfile) (h : ℝ)
    (a : scalarWeightLeftIdeal P) :
    scalarRightRegularization P h (scalarWeightGNSEmbedding P a) =
      scalarWeightGNSEmbedding P (scalarWeightRightRegularization P a h) := …
```

**theorem** `TGLV350.Regular.scalarRightRegularization_norm_le` (proof elided · prova elidida)

```lean
theorem scalarRightRegularization_norm_le (P : SiteProfile) (h : ℝ) :
    ‖scalarRightRegularization P h‖ ≤ 1 := …
```

**theorem** `TGLV350.Regular.scalarRightRegularization_commutes` (proof elided · prova elidida)

```lean
theorem scalarRightRegularization_commutes (P : SiteProfile) (h : ℝ)
    (b : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute (scalarRightRegularization P h) (scalarGNSRepresentation P b) := …
```

**theorem** `TGLV350.Regular.scalarRightRegularization_tendsto` (proof elided · prova elidida)

```lean
theorem scalarRightRegularization_tendsto (P : SiteProfile) (x : ScalarGNSHilbert P) :
    Tendsto (fun h : ℝ => scalarRightRegularization P h x) (𝓝[≠] 0) (𝓝 x) := …
```

**def** `TGLV350.Regular.scalarRegularizationVector`

```lean
def scalarRegularizationVector (P : SiteProfile) (h : ℝ) (hh : 0 < h) :
    ScalarGNSHilbert P :=
  scalarGNSEmbedding P ⟨⟨regularAverage P h,regularAverage_mem P h⟩,
    regularAverage_hasFiniteDualSquare P h hh⟩
```

**theorem** `TGLV350.Regular.scalarRightRegularization_vector` (proof elided · prova elidida)

```lean
theorem scalarRightRegularization_vector (P : SiteProfile) (h : ℝ) (hh : 0 < h)
    (a : scalarWeightLeftIdeal P) :
    scalarRightRegularization P h (scalarWeightGNSEmbedding P a) =
      scalarGNSRepresentation P a.val (scalarRegularizationVector P h hh) := …
```

### `TGLExt.V350ScalarRightSquareApproximation` · v357 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightSquareApproximation.lean)

**theorem** `TGLV350.Regular.rightSelfadjointValue` (proof elided · prova elidida)

```lean
private theorem rightSelfadjointValue (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a) : star a.val = a.val := …
```

**theorem** `TGLV350.Regular.squareResolvent_mem` (proof elided · prova elidida)

```lean
theorem squareResolvent_mem {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (N : VonNeumannAlgebra H)
    (A : H →L[ℂ] H) (hA : star A = A) (hmem : A ∈ N) (n : ℕ) :
    squareResolvent A n ∈ N := …
```

**theorem** `TGLV350.Regular.squareResolvent_complement_eq` (proof elided · prova elidida)

```lean
theorem squareResolvent_complement_eq {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : H →L[ℂ] H) (hA : star A = A) (n : ℕ) :
    ((n : ℝ)+1) • (A*(squareResolvent A n*A)) = 1-squareResolvent A n := …
```

**theorem** `TGLV350.Regular.commutingDifferenceSquares` (proof elided · prova elidida)

```lean
private theorem commutingDifferenceSquares {B : Type*} [NonUnitalRing B] [Module ℂ B]
    (A D : B) (h : Commute A D) :
    A*D = (1/4 : ℂ) • ((A+D)*(A+D)-(A-D)*(A-D)) := …
```

**theorem** `TGLV350.Regular.subalgebraDifferenceSquares` (proof elided · prova elidida)

```lean
private theorem subalgebraDifferenceSquares {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (a d : E) (h : Commute a d) :
    a*d = (1/4 : ℂ) • ((a+d)*(a+d)-(a-d)*(a-d)) := …
```

**theorem** `TGLV350.Regular.cutoffSelfadjoint` (proof elided · prova elidida)

```lean
private theorem cutoffSelfadjoint {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (D R : H →L[ℂ] H)
    (he : D = 1-R) (hs : star R = R) : star D = D := …
```

**theorem** `TGLV350.Regular.commutingCutoff` (proof elided · prova elidida)

```lean
private theorem commutingCutoff {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] (A D R : H →L[ℂ] H)
    (he : D = 1-R) (h : Commute A R) : Commute A D := …
```

**theorem** `TGLV350.Regular.commutingProductSelfadjoint` (proof elided · prova elidida)

```lean
private theorem commutingProductSelfadjoint {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (A D : H →L[ℂ] H)
    (ha : star A=A) (hd : star D=D) (h : Commute A D) : star (A*D)=A*D := …
```

**theorem** `TGLV350.Regular.vectorApproximationTendsto` (proof elided · prova elidida)

```lean
private theorem vectorApproximationTendsto {H B : Type} [NormedAddCommGroup H]
    (j : B → H) (f : ℕ → B) (v : H) (g : ℕ → H)
    (ht : Tendsto g atTop (𝓝 0)) (he : ∀ n, j (f n) = v-g n) :
    Tendsto (fun n => j (f n)) atTop (𝓝 v) := …
```

**def** `TGLV350.Regular.scalarRightResolventPair`

> R_n a is a genuine right pair; R_n itself need not belong to the nonunital algebra.

```lean
def scalarRightResolventPair (P : SiteProfile) (a : scalarPairedRightAlgebra P)
    (ha : star a = a) (n : ℕ) : scalarPairedRightAlgebra P :=
  scalarSelfadjointRightMultiplier P a ha (squareResolvent a.val n)
    (squareResolvent_mem (scalarGNSCommutant P) a.val (rightSelfadjointValue P a ha)
      (scalarPairedRightAlgebra_mem_commutant P a.val a.property) n)
    (squareResolvent_nonneg a.val (rightSelfadjointValue P a ha) n).isSelfAdjoint.star_eq
    (squareResolvent_commutes a.val (rightSelfadjointValue P a ha) n).symm
```

**def** `TGLV350.Regular.scalarRightSquareCutoff`

> Construct the cutoff inside E first, without assuming that E contains the identity.

```lean
def scalarRightSquareCutoff (P : SiteProfile) (a : scalarPairedRightAlgebra P)
    (ha : star a = a) (n : ℕ) : scalarPairedRightAlgebra P :=
  ((((n : ℝ)+1 : ℝ) : ℂ)) • (a * scalarRightResolventPair P a ha n)
```

**theorem** `TGLV350.Regular.scalarRightSquareCutoff_value` (proof elided · prova elidida)

```lean
theorem scalarRightSquareCutoff_value (P : SiteProfile) (a : scalarPairedRightAlgebra P)
    (ha : star a = a) (n : ℕ) :
    (scalarRightSquareCutoff P a ha n).val = 1-squareResolvent a.val n := …
```

**theorem** `TGLV350.Regular.scalarRightSquareCutoff_star` (proof elided · prova elidida)

```lean
theorem scalarRightSquareCutoff_star (P : SiteProfile) (a : scalarPairedRightAlgebra P)
    (ha : star a = a) (n : ℕ) :
    star (scalarRightSquareCutoff P a ha n) = scalarRightSquareCutoff P a ha n := …
```

**theorem** `TGLV350.Regular.scalarRightSquareCutoff_commutes` (proof elided · prova elidida)

```lean
theorem scalarRightSquareCutoff_commutes (P : SiteProfile) (a : scalarPairedRightAlgebra P)
    (ha : star a = a) (n : ℕ) : Commute a (scalarRightSquareCutoff P a ha n) := …
```

**def** `TGLV350.Regular.scalarRightSquareApproximation`

```lean
def scalarRightSquareApproximation (P : SiteProfile) (a : scalarPairedRightAlgebra P)
    (ha : star a = a) (n : ℕ) : scalarPairedRightAlgebra P :=
  a * scalarRightSquareCutoff P a ha n
```

**theorem** `TGLV350.Regular.scalarRightSquareApproximation_star` (proof elided · prova elidida)

```lean
theorem scalarRightSquareApproximation_star (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a) (n : ℕ) :
    star (scalarRightSquareApproximation P a ha n) = scalarRightSquareApproximation P a ha n := …
```

**theorem** `TGLV350.Regular.scalarRightSquareApproximation_difference_of_squares` (proof elided · prova elidida)

```lean
theorem scalarRightSquareApproximation_difference_of_squares (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a) (n : ℕ) :
    let d : scalarPairedRightAlgebra P := …
```

**theorem** `TGLV350.Regular.scalarRightSquareApproximation_vector` (proof elided · prova elidida)

```lean
theorem scalarRightSquareApproximation_vector (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a) (n : ℕ) :
    scalarRightPairVector P (scalarRightSquareApproximation P a ha n) =
      scalarRightPairVector P a - squareResolvent a.val n (scalarRightPairVector P a) := …
```

**theorem** `TGLV350.Regular.scalarRightSquareApproximation_vector_tendsto` (proof elided · prova elidida)

```lean
theorem scalarRightSquareApproximation_vector_tendsto (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a) :
    Tendsto (fun n => scalarRightPairVector P (scalarRightSquareApproximation P a ha n))
      atTop (𝓝 (scalarRightPairVector P a)) := …
```

### `TGLExt.V350ScalarRightStarGraph` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightStarGraph.lean)

**def** `TGLV350.Regular.homogeneousRightCoreElement`

```lean
def homogeneousRightCoreElement {P : SiteProfile} (d : HomogeneousRightData P) :
    (regularCoreAlgebra P).toStarSubalgebra :=
  ⟨fibre d.left,amplified_factor_mem P d.left d.left_mem⟩
```

**def** `TGLV350.Regular.scalarWeightStarRightProduct`

```lean
def scalarWeightStarRightProduct {P : SiteProfile} (d : HomogeneousRightData P)
    (A : scalarWeightStarCore P) : scalarWeightStarCore P :=
  ⟨A.val * homogeneousRightCoreElement d,
    scalarWeight_right_homogeneous_finite P d.right d.left d.frequency
      d.right_mem d.homogeneous d.vacuum ⟨A.val,A.property.1⟩,
    by
      change HasFiniteScalarSquare P (star (A.val.val * fibre d.left))
      rw [star_mul]
      exact HasFiniteScalarSquare.left_mul P _ _ A.property.2⟩
```

**theorem** `TGLV350.Regular.scalarWeightStarRight_embedding` (proof elided · prova elidida)

```lean
theorem scalarWeightStarRight_embedding {P : SiteProfile} (d : HomogeneousRightData P)
    (A : scalarWeightStarCore P) :
    scalarWeightStarEmbedding P (scalarWeightStarRightProduct d A) =
      homogeneousRightGNS d (scalarWeightStarEmbedding P A) := …
```

**theorem** `TGLV350.Regular.scalarWeightStarRight_star_embedding` (proof elided · prova elidida)

```lean
theorem scalarWeightStarRight_star_embedding {P : SiteProfile} (d : HomogeneousRightData P)
    (A : scalarWeightStarCore P) :
    scalarWeightStarEmbedding P (star (scalarWeightStarRightProduct d A)) =
      scalarGNSRepresentation P (star (homogeneousRightCoreElement d))
        (scalarWeightStarEmbedding P (star A)) := …
```

**def** `TGLV350.Regular.homogeneousRightGraphMap`

> Both graph coordinates are transported by bounded operators on the
> same GNS. The second coordinate is left multiplication by the actual y*.

```lean
def homogeneousRightGraphMap {P : SiteProfile} (d : HomogeneousRightData P)
    (p : ScalarGNSHilbert P × ScalarGNSHilbert P) :
    ScalarGNSHilbert P × ScalarGNSHilbert P :=
  (homogeneousRightGNS d p.1,
    scalarGNSRepresentation P (star (homogeneousRightCoreElement d)) p.2)
```

**theorem** `TGLV350.Regular.homogeneousRightGraphMap_continuous` (proof elided · prova elidida)

```lean
theorem homogeneousRightGraphMap_continuous {P : SiteProfile} (d : HomogeneousRightData P) :
    Continuous (homogeneousRightGraphMap d) := …
```

**theorem** `TGLV350.Regular.homogeneousRightGraphMap_preserves_weight_graph` (proof elided · prova elidida)

```lean
theorem homogeneousRightGraphMap_preserves_weight_graph {P : SiteProfile}
    (d : HomogeneousRightData P) :
    Set.MapsTo (homogeneousRightGraphMap d) (scalarWeightTomitaGraph P)
      (scalarWeightTomitaGraph P) := …
```

### `TGLExt.V350ScalarRightTomitaAdjoint` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightTomitaAdjoint.lean)

**theorem** `TGLV350.Regular.scalarRightTomitaAdjoint_pairing` (proof elided · prova elidida)

> The closed-S intertwining determines a relation for its maximal adjoint.
> The left operator is pi(y), while the right operator is the Hilbert adjoint
> of R_y. This uses every vector in D(S), not only the algebraic core.

```lean
theorem scalarRightTomitaAdjoint_pairing {P : SiteProfile}
    (d : HomogeneousRightData P) (z : scalarTomitaAdjointDomain P)
    (x : scalarClosedTomitaDomain P) :
    inner ℂ (scalarClosedTomita P x)
      (scalarGNSRepresentation P (homogeneousRightCoreElement d) z) =
    inner ℂ (star (homogeneousRightGNS d) (scalarTomitaAdjoint P z))
      (x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarRightTomitaAdjoint_maximal` (proof elided · prova elidida)

```lean
theorem scalarRightTomitaAdjoint_maximal {P : SiteProfile}
    (d : HomogeneousRightData P) (z : scalarTomitaAdjointDomain P) :
    ∃ hz : scalarGNSRepresentation P (homogeneousRightCoreElement d) z ∈
        scalarTomitaAdjointDomain P,
      scalarTomitaAdjoint P
        ⟨scalarGNSRepresentation P (homogeneousRightCoreElement d) z,hz⟩ =
      star (homogeneousRightGNS d) (scalarTomitaAdjoint P z) := …
```

**def** `TGLV350.Regular.scalarRightTomitaAdjointInput`

```lean
def scalarRightTomitaAdjointInput {P : SiteProfile}
    (d : HomogeneousRightData P) (z : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjointDomain P :=
  ⟨scalarGNSRepresentation P (homogeneousRightCoreElement d) z,
    (scalarRightTomitaAdjoint_maximal d z).choose⟩
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_left_intertwines` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_left_intertwines {P : SiteProfile}
    (d : HomogeneousRightData P) (z : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjoint P (scalarRightTomitaAdjointInput d z) =
      star (homogeneousRightGNS d) (scalarTomitaAdjoint P z) := …
```

**theorem** `TGLV350.Regular.matrixUnit_TomitaAdjoint_left_intertwines` (proof elided · prova elidida)

```lean
theorem matrixUnit_TomitaAdjoint_left_intertwines (P : SiteProfile)
    (N : ℕ) (i j : chainIdx N) (z : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjoint P
        (scalarRightTomitaAdjointInput (matrixUnitRightData P N i j) z) =
      homogeneousRightGNS (matrixUnitTwistedRightData P N i j)
        (scalarTomitaAdjoint P z) := …
```

### `TGLExt.V350ScalarSquareAdjointTest` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarSquareAdjointTest.lean)

**theorem** `TGLV350.Regular.differencePairing` (proof elided · prova elidida)

```lean
private theorem differencePairing {H B : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [AddCommGroup B] [Module ℂ B] [Mul B]
    (j : B →ₗ[ℂ] H) (a u v : B) (y z : H)
    (he : a = (1/4 : ℂ) • (u*u-v*v))
    (hu : inner ℂ (j (u*u)) y = inner ℂ z (j (u*u)))
    (hv : inner ℂ (j (v*v)) y = inner ℂ z (j (v*v))) :
    inner ℂ (j a) y = inner ℂ z (j a) := …
```

**theorem** `TGLV350.Regular.subalgebraDifferencePairing` (proof elided · prova elidida)

```lean
private theorem subalgebraDifferencePairing {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H))
    (j : E →ₗ[ℂ] H) (a u v : E) (y z : H)
    (he : a = (1/4 : ℂ) • (u*u-v*v))
    (hu : inner ℂ (j (u*u)) y = inner ℂ z (j (u*u)))
    (hv : inner ℂ (j (v*v)) y = inner ℂ z (j (v*v))) :
    inner ℂ (j a) y = inner ℂ z (j a) := …
```

**theorem** `TGLV350.Regular.pairingConstraintClosed` (proof elided · prova elidida)

```lean
private theorem pairingConstraintClosed {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] (y z : H) :
    IsClosed {v : H | inner ℂ v y = inner ℂ z v} := …
```

**theorem** `TGLV350.Regular.pairingLimit` (proof elided · prova elidida)

```lean
private theorem pairingLimit {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (y z : H) (f : ℕ → H) (v : H) (ht : Tendsto f atTop (𝓝 v))
    (hf : ∀ n, inner ℂ (f n) y = inner ℂ z (f n)) :
    inner ℂ v y = inner ℂ z v := …
```

**theorem** `TGLV350.Regular.starSumFixed` (proof elided · prova elidida)

```lean
private theorem starSumFixed {B : Type} [AddCommGroup B] [StarAddMonoid B]
    (a d : B) (ha : star a=a) (hd : star d=d) : star (a+d)=a+d := …
```

**theorem** `TGLV350.Regular.starDifferenceFixed` (proof elided · prova elidida)

```lean
private theorem starDifferenceFixed {B : Type} [AddCommGroup B] [StarAddMonoid B]
    (a d : B) (ha : star a=a) (hd : star d=d) : star (a-d)=a-d := …
```

**theorem** `TGLV350.Regular.scalarSelfadjointPairing_of_squarePairing` (proof elided · prova elidida)

> Tests on selfadjoint squares suffice for every selfadjoint right vector.

```lean
theorem scalarSelfadjointPairing_of_squarePairing (P : SiteProfile)
    (y z : ScalarGNSHilbert P)
    (hsq : ∀ b : scalarPairedRightAlgebra P, star b=b →
      inner ℂ (scalarRightPairVector P (b*b)) y =
        inner ℂ z (scalarRightPairVector P (b*b)))
    (a : scalarPairedRightAlgebra P) (ha : star a=a) :
    inner ℂ (scalarRightPairVector P a) y = inner ℂ z (scalarRightPairVector P a) := …
```

**theorem** `TGLV350.Regular.scalarFixedPairing_of_squarePairing` (proof elided · prova elidida)

> The limit is in the fixed space of the already defined F, not an auxiliary operator.

```lean
theorem scalarFixedPairing_of_squarePairing (P : SiteProfile)
    (y z : ScalarGNSHilbert P)
    (hsq : ∀ b : scalarPairedRightAlgebra P, star b=b →
      inner ℂ (scalarRightPairVector P (b*b)) y =
        inner ℂ z (scalarRightPairVector P (b*b)))
    (x : ScalarGNSHilbert P)
    (hx : ∃ hx : x ∈ scalarTomitaAdjointDomain P, scalarTomitaAdjoint P ⟨x,hx⟩=x) :
    inner ℂ x y = inner ℂ z x := …
```

**theorem** `TGLV350.Regular.pairingViaFixedDecomposition` (proof elided · prova elidida)

```lean
private theorem pairingViaFixedDecomposition {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] (D : Submodule ℂ H) (F : D →ₛₗ[starRingEnd ℂ] H)
    (hm : ∀ x : D, F x ∈ D) (hi : ∀ x : D, F ⟨F x,hm x⟩=(x:H))
    (y z : H) (hf : ∀ x : H, x ∈ fixedRealSubmodule D F → inner ℂ x y = inner ℂ z x)
    (x : D) : inner ℂ (F x) y = inner ℂ z (x:H) := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_of_squarePairing` (proof elided · prova elidida)

> Membership and value in the original S follow from square tests alone.

```lean
theorem scalarClosedTomita_of_squarePairing (P : SiteProfile)
    (y z : ScalarGNSHilbert P)
    (hsq : ∀ b : scalarPairedRightAlgebra P, star b=b →
      inner ℂ (scalarRightPairVector P (b*b)) y =
        inner ℂ z (scalarRightPairVector P (b*b))) :
    ∃ hy : y ∈ scalarClosedTomitaDomain P, scalarClosedTomita P ⟨y,hy⟩=z := …
```

**theorem** `TGLV350.Regular.fixedVectorTest` (proof elided · prova elidida)

```lean
private theorem fixedVectorTest {H B : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [AddCommGroup B] [Module ℂ B] [Star B]
    (j : B →ₗ[ℂ] H) (D : Submodule ℂ H) (F : D → H)
    (hj : ∀ a : B, ∃ ha : j a ∈ D, F ⟨j a,ha⟩=j (star a))
    (y z : H) (hp : ∀ x : D, inner ℂ (F x) y = inner ℂ z (x:H))
    (a : B) (ha : star a=a) : inner ℂ (j a) y = inner ℂ z (j a) := …
```

**theorem** `TGLV350.Regular.subalgebraFixedVectorTest` (proof elided · prova elidida)

```lean
private theorem subalgebraFixedVectorTest {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H))
    (j : E →ₗ[ℂ] H) (D : Submodule ℂ H) (F : D →ₛₗ[starRingEnd ℂ] H)
    (hj : ∀ a : E, ∃ ha : j a ∈ D, F ⟨j a,ha⟩=j (star a))
    (y z : H) (hp : ∀ x : D, inner ℂ (F x) y = inner ℂ z (x:H))
    (a : E) (ha : star a=a) : inner ℂ (j a) y = inner ℂ z (j a) := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_squarePairing_iff` (proof elided · prova elidida)

> Exact test characterization. It does not postulate graph density of squares.

```lean
theorem scalarClosedTomita_squarePairing_iff (P : SiteProfile) (y z : ScalarGNSHilbert P) :
    (∃ hy : y ∈ scalarClosedTomitaDomain P, scalarClosedTomita P ⟨y,hy⟩=z) ↔
    ∀ b : scalarPairedRightAlgebra P, star b=b →
      inner ℂ (scalarRightPairVector P (b*b)) y =
        inner ℂ z (scalarRightPairVector P (b*b)) := …
```

**theorem** `TGLV350.Regular.boundedActionSquarePairing` (proof elided · prova elidida)

```lean
private theorem boundedActionSquarePairing {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (A K : H →L[ℂ] H)
    (hA : star A=A) (v y z : H) (hk : K v=A y) (hks : star K v=A z) :
    inner ℂ (A v) y = inner ℂ z (A v) := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_of_boundedPairAction` (proof elided · prova elidida)

> A bounded operator and its adjoint implementing both right actions force
> the vector pair into the original S graph. No replacement of S or J occurs.

```lean
theorem scalarClosedTomita_of_boundedPairAction (P : SiteProfile)
    (K : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (y z : ScalarGNSHilbert P)
    (hk : ∀ a : scalarPairedRightAlgebra P, K (scalarRightPairVector P a)=a.val y)
    (hks : ∀ a : scalarPairedRightAlgebra P, star K (scalarRightPairVector P a)=a.val z) :
    ∃ hy : y ∈ scalarClosedTomitaDomain P, scalarClosedTomita P ⟨y,hy⟩=z := …
```

### `TGLExt.V350ScalarTomitaAdjoint` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaAdjoint.lean)

**def** `TGLV350.Regular.scalarTomitaAdjointDomain`

```lean
def scalarTomitaAdjointDomain : Submodule ℂ (ScalarGNSHilbert P) :=
  maximalAntilinearAdjointDomain (scalarClosedTomitaDomain P) (scalarClosedTomita P)
```

**def** `TGLV350.Regular.scalarTomitaAdjoint`

> The maximal complex-antilinear adjoint of the same closed operator on H_I.

```lean
def scalarTomitaAdjoint : ScalarGNSHilbert P →ₛₗ.[starRingEnd ℂ] ScalarGNSHilbert P :=
  maximalAntilinearAdjoint (scalarClosedTomitaDomain P) (scalarClosedTomita P)
    (scalarClosedTomita_domain_dense (P := P))
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_pairing` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_pairing (y : scalarTomitaAdjointDomain P)
    (x : scalarClosedTomitaDomain P) :
    inner ℂ (scalarClosedTomita P x) (y : ScalarGNSHilbert P) =
      inner ℂ (scalarTomitaAdjoint P y) (x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_maximal` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_maximal {y z : ScalarGNSHilbert P}
    (h : ∀ x : scalarClosedTomitaDomain P,
      inner ℂ (scalarClosedTomita P x) y = inner ℂ z (x : ScalarGNSHilbert P)) :
    ∃ hy : y ∈ scalarTomitaAdjointDomain P, scalarTomitaAdjoint P ⟨y,hy⟩ = z := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_domain_iff` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_domain_iff (y : ScalarGNSHilbert P) :
    y ∈ scalarTomitaAdjointDomain P ↔ ∃ z : ScalarGNSHilbert P,
      ∀ x : scalarClosedTomitaDomain P,
        inner ℂ (scalarClosedTomita P x) y = inner ℂ z (x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_isClosed` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_isClosed :
    IsClosed (Set.range (fun y : scalarTomitaAdjointDomain P =>
      ((y : ScalarGNSHilbert P),scalarTomitaAdjoint P y))) := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_gaussian_pairing` (proof elided · prova elidida)

> Pullback by the bounded Gaussian adjoint supplies actual domain vectors.
> It uses no inverse of the Gaussian transport.

```lean
theorem scalarTomitaAdjoint_gaussian_pairing
    (B : RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)))
    (hB : B ∈ (dualOrbitVonNeumann (regularCoreAlgebra P)).commutant)
    (x : scalarClosedTomitaDomain P) :
    inner ℂ (scalarClosedTomita P x)
        ((scalarGaussianGNSMap P).adjoint (B (scalarGaussianVacuum P))) =
      inner ℂ ((scalarGaussianGNSMap P).adjoint ((star B) (scalarGaussianVacuum P)))
        (x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_gaussian_domain` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_gaussian_domain
    (B : RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)))
    (hB : B ∈ (dualOrbitVonNeumann (regularCoreAlgebra P)).commutant) :
    (scalarGaussianGNSMap P).adjoint (B (scalarGaussianVacuum P)) ∈
      scalarTomitaAdjointDomain P := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_domain_dense` (proof elided · prova elidida)

> Density is proved on H_I from Gaussian injectivity and the dense commutant
> orbit of the auxiliary separating vector, not assumed as an adjoint property.

```lean
theorem scalarTomitaAdjoint_domain_dense :
    Dense (scalarTomitaAdjointDomain P : Set (ScalarGNSHilbert P)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_swap` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_swap {y z : ScalarGNSHilbert P}
    (h : ∀ x : scalarClosedTomitaDomain P,
      inner ℂ (scalarClosedTomita P x) y = inner ℂ z (x : ScalarGNSHilbert P)) :
    ∀ x : scalarClosedTomitaDomain P,
      inner ℂ (scalarClosedTomita P x) z = inner ℂ y (x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_maps_domain` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_maps_domain (y : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjoint P y ∈ scalarTomitaAdjointDomain P := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_involutive` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_involutive (y : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjoint P
        ⟨scalarTomitaAdjoint P y,scalarTomitaAdjoint_maps_domain P y⟩ = y := …
```

### `TGLExt.V350ScalarTomitaAdjointPolar` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaAdjointPolar.lean)

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_polar_domain_iff` (proof elided · prova elidida)

> The existing maximal adjoint domain is exactly the inverse image of the
> original positive-root domain under the original polar antiunitary.

```lean
theorem scalarTomitaAdjoint_polar_domain_iff (y : ScalarGNSHilbert P) :
    y ∈ scalarTomitaAdjointDomain P ↔
      scalarTomitaPolarFactor P y ∈ (scalarTomitaPositiveRoot P).domain := …
```

**def** `TGLV350.Regular.scalarTomitaAdjointRootInput`

```lean
def scalarTomitaAdjointRootInput (y : scalarTomitaAdjointDomain P) :
    (scalarTomitaPositiveRoot P).domain :=
  ⟨scalarTomitaPolarFactor P (y : ScalarGNSHilbert P),
    (scalarTomitaAdjoint_polar_domain_iff P y).mp y.property⟩
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_polar_value` (proof elided · prova elidida)

> F = B J on the entire original maximal adjoint domain; B is the same
> positive root that gave S = J B. No new adjoint or polar factor is defined.

```lean
theorem scalarTomitaAdjoint_polar_value (y : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjoint P y =
      scalarTomitaPositiveRoot P (scalarTomitaAdjointRootInput P y) := …
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_conjugate_domain_iff` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_conjugate_domain_iff (y : ScalarGNSHilbert P) :
    y ∈ scalarTomitaAdjointDomain P ↔
      scalarTomitaPolarFactor P y ∈ scalarClosedTomitaDomain P := …
```

**def** `TGLV350.Regular.scalarTomitaAdjointConjugateInput`

```lean
def scalarTomitaAdjointConjugateInput (y : scalarTomitaAdjointDomain P) :
    scalarClosedTomitaDomain P :=
  ⟨scalarTomitaPolarFactor P (y : ScalarGNSHilbert P),
    (scalarTomitaAdjoint_conjugate_domain_iff P y).mp y.property⟩
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_conjugate_value` (proof elided · prova elidida)

> Full-domain identity F = J S J, with the original S, F, and J.

```lean
theorem scalarTomitaAdjoint_conjugate_value (y : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjoint P y = scalarTomitaPolarFactor P
      (scalarClosedTomita P (scalarTomitaAdjointConjugateInput P y)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_closed_domain_iff` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_closed_domain_iff (x : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P x ∈ scalarTomitaAdjointDomain P ↔
      x ∈ scalarClosedTomitaDomain P := …
```

**def** `TGLV350.Regular.scalarClosedTomitaConjugateInput`

```lean
def scalarClosedTomitaConjugateInput (x : scalarClosedTomitaDomain P) :
    scalarTomitaAdjointDomain P :=
  ⟨scalarTomitaPolarFactor P (x : ScalarGNSHilbert P),
    (scalarTomitaPolar_closed_domain_iff P x).mpr x.property⟩
```

**theorem** `TGLV350.Regular.scalarClosedTomita_conjugate_value` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_conjugate_value (x : scalarClosedTomitaDomain P) :
    scalarClosedTomita P x = scalarTomitaPolarFactor P
      (scalarTomitaAdjoint P (scalarClosedTomitaConjugateInput P x)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_conjugates_closed_graph` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_conjugates_closed_graph :
    (fun p : ScalarGNSHilbert P × ScalarGNSHilbert P =>
      (scalarTomitaPolarFactor P p.1, scalarTomitaPolarFactor P p.2)) ''
      Set.range (fun x : scalarClosedTomitaDomain P =>
        ((x : ScalarGNSHilbert P), scalarClosedTomita P x)) =
    Set.range (fun y : scalarTomitaAdjointDomain P =>
      ((y : ScalarGNSHilbert P), scalarTomitaAdjoint P y)) := …
```

### `TGLExt.V350ScalarTomitaBidual` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaBidual.lean)

**theorem** `TGLV350.Regular.bidualPairingTransfer` (proof elided · prova elidida)

```lean
private theorem bidualPairingTransfer {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J)
    (s a f y z : H) (hs : s = J f)
    (h : inner ℂ f y = inner ℂ z (J a)) :
    inner ℂ s (J y) = inner ℂ (J z) a := …
```

**theorem** `TGLV350.Regular.bidualMaximalFromTransport` (proof elided · prova elidida)

```lean
private theorem bidualMaximalFromTransport {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (D E : Submodule ℂ H) (S : D → H) (F : E → H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J)
    (c : D → E) (hc : ∀ x : D, (c x : H) = J (x : H))
    (hs : ∀ x : D, S x = J (F (c x)))
    (hd : ∀ y : H, J y ∈ E ↔ y ∈ D)
    (hm : ∀ y z : H, (∀ x : D, inner ℂ (S x) y = inner ℂ z (x : H)) →
      ∃ hy : y ∈ E, F ⟨y,hy⟩ = z)
    (y z : H) (hp : ∀ x : E, inner ℂ (F x) y = inner ℂ z (x : H)) :
    ∃ hy : y ∈ D, S ⟨y,hy⟩ = z := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_bidual_maximal` (proof elided · prova elidida)

> Every adjoint pair for the original F already lies in the original S graph.

```lean
theorem scalarClosedTomita_bidual_maximal (P : SiteProfile) (y z : ScalarGNSHilbert P)
    (h : ∀ x : scalarTomitaAdjointDomain P,
      inner ℂ (scalarTomitaAdjoint P x) y = inner ℂ z (x : ScalarGNSHilbert P)) :
    ∃ hy : y ∈ scalarClosedTomitaDomain P, scalarClosedTomita P ⟨y,hy⟩ = z := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_bidual_graph_iff` (proof elided · prova elidida)

> Full original-domain characterization of the adjoint of F; no new S is defined.

```lean
theorem scalarClosedTomita_bidual_graph_iff (P : SiteProfile) (y z : ScalarGNSHilbert P) :
    (∃ hy : y ∈ scalarClosedTomitaDomain P, scalarClosedTomita P ⟨y,hy⟩ = z) ↔
      ∀ x : scalarTomitaAdjointDomain P,
        inner ℂ (scalarTomitaAdjoint P x) y = inner ℂ z (x : ScalarGNSHilbert P) := …
```

### `TGLExt.V350ScalarTomitaGraph` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaGraph.lean)

**theorem** `TGLV350.Regular.scalarGNSStarEmbedding_injective` (proof elided · prova elidida)

```lean
theorem scalarGNSStarEmbedding_injective (P : SiteProfile) :
    Function.Injective (scalarGNSStarEmbedding P) := …
```

**def** `TGLV350.Regular.scalarTomitaGraph`

> The initial involutive graph is concrete; no closure is taken here.

```lean
def scalarTomitaGraph (P : SiteProfile) : Set (ScalarGNSHilbert P × ScalarGNSHilbert P) :=
  Set.range (fun A : finiteDualStarCore P =>
    (scalarGNSStarEmbedding P A, scalarGNSStarEmbedding P (star A)))
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_single_valued` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_single_valued (P : SiteProfile) (x y z : ScalarGNSHilbert P)
    (hy : (x,y) ∈ scalarTomitaGraph P) (hz : (x,z) ∈ scalarTomitaGraph P) : y = z := …
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_swap` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_swap (P : SiteProfile) (p : ScalarGNSHilbert P × ScalarGNSHilbert P)
    (hp : p ∈ scalarTomitaGraph P) : p.swap ∈ scalarTomitaGraph P := …
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_domain_dense` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_domain_dense (P : SiteProfile) :
    Dense (Prod.fst '' scalarTomitaGraph P) := …
```

### `TGLExt.V350ScalarTomitaGraphCore` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaGraphCore.lean)

**instance** `TGLV350.Regular.scalarGraphRealHilbert`

```lean
local instance scalarGraphRealHilbert : InnerProductSpace ℝ (ScalarGNSHilbert P) :=
  InnerProductSpace.complexToReal
```

**theorem** `TGLV350.Regular.scalarTomitaSquareDomain_le` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquareDomain_le :
    (scalarTomitaSquare P).domain ≤ scalarClosedTomitaDomain P := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_weak_graph_identity` (proof elided · prova elidida)

> The already constructed resolvent supplies the weak identity on all of D(S).

```lean
theorem scalarTomitaSquare_weak_graph_identity (z : ScalarGNSHilbert P) :
    ∃ u : (scalarTomitaSquare P).domain, ∀ x : scalarClosedTomitaDomain P,
      inner ℝ (x : ScalarGNSHilbert P) (u : ScalarGNSHilbert P) +
        inner ℝ (scalarClosedTomita P x)
          (scalarClosedTomita P (Submodule.inclusion (scalarTomitaSquareDomain_le P) u)) =
            inner ℝ (x : ScalarGNSHilbert P) z := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_graph_core` (proof elided · prova elidida)

> D(S†S) is dense in D(S) with its graph norm, not merely dense in H_I.

```lean
theorem scalarTomitaSquare_graph_core :
    DenseRange (realGraphInclusion (scalarClosedTomitaDomain P)
      (antilinearRealMap (scalarClosedTomitaDomain P) (scalarClosedTomita P))
      (scalarTomitaSquare P).domain (scalarTomitaSquareDomain_le P)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_graph_approximation` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_graph_approximation (x : scalarClosedTomitaDomain P) :
    ∃ u : ℕ → (scalarTomitaSquare P).domain,
      Tendsto (fun n => (u n : ScalarGNSHilbert P)) atTop (𝓝 (x : ScalarGNSHilbert P)) ∧
      Tendsto (fun n => scalarClosedTomita P (scalarTomitaSquareInput P (u n)))
        atTop (𝓝 (scalarClosedTomita P x)) := …
```

### `TGLExt.V350ScalarTomitaPolarFactor` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaPolarFactor.lean)

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_denseRange` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_denseRange : DenseRange (scalarTomitaPositiveRoot P).toFun := …
```

**def** `TGLV350.Regular.scalarTomitaRootImage`

> S read on the already proved identical root domain.

```lean
def scalarTomitaRootImage :
    (scalarTomitaPositiveRoot P).domain →ₛₗ[starRingEnd ℂ] ScalarGNSHilbert P :=
  (scalarClosedTomita P).comp (Submodule.inclusion (scalarTomitaRootDomain_le_closed P))
```

**theorem** `TGLV350.Regular.scalarTomitaRootImage_norm` (proof elided · prova elidida)

```lean
theorem scalarTomitaRootImage_norm (x : (scalarTomitaPositiveRoot P).domain) :
    ‖scalarTomitaRootImage P x‖=‖scalarTomitaPositiveRoot P x‖ := …
```

**theorem** `TGLV350.Regular.scalarTomitaRootImage_denseRange` (proof elided · prova elidida)

```lean
theorem scalarTomitaRootImage_denseRange : DenseRange (scalarTomitaRootImage P) := …
```

**def** `TGLV350.Regular.scalarTomitaPolarFactor`

> The polar factor is constructed as an antiunitary on the original H_I.
> This declaration alone does not claim U^2=1 or identify a modular weight.

```lean
def scalarTomitaPolarFactor : ScalarGNSHilbert P ≃ₛₗᵢ[starRingEnd ℂ] ScalarGNSHilbert P :=
  denseAntilinearEquiv (scalarTomitaRootImage P) (scalarTomitaPositiveRoot P).toFun
    (scalarTomitaPositiveRoot_denseRange P) (scalarTomitaRootImage_norm P)
    (scalarTomitaRootImage_denseRange P)
```

**theorem** `TGLV350.Regular.scalarTomitaPolarFactor_root` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_root (x : (scalarTomitaPositiveRoot P).domain) :
    scalarTomitaPolarFactor P (scalarTomitaPositiveRoot P x)=scalarTomitaRootImage P x := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolarFactor_factorization` (proof elided · prova elidida)

> Exact S=UB on the full domain D(S), with both maps on the same H_I.

```lean
theorem scalarTomitaPolarFactor_factorization (x : scalarClosedTomitaDomain P) :
    scalarTomitaPolarFactor P
      (scalarTomitaPositiveRoot P (Submodule.inclusion (scalarClosedTomitaDomain_le_root P) x))=
        scalarClosedTomita P x := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolarFactor_norm` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_norm (x : ScalarGNSHilbert P) :
    ‖scalarTomitaPolarFactor P x‖=‖x‖ := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolarFactor_surjective` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_surjective : Function.Surjective (scalarTomitaPolarFactor P) := …
```

### `TGLExt.V350ScalarTomitaPolarInvolution` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaPolarInvolution.lean)

**theorem** `TGLV350.Regular.scalarTomitaPolar_conjugate_resolvent` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_conjugate_resolvent :
    antiunitaryConjugate (scalarTomitaPolarFactor P) (scalarTomitaResolvent P)=
      1-scalarTomitaResolvent P := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_conjugate_complement` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_conjugate_complement :
    antiunitaryConjugate (scalarTomitaPolarFactor P) (1-scalarTomitaResolvent P)=
      scalarTomitaResolvent P := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_sqrt_resolvent` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_sqrt_resolvent (x : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P (hilbertPositiveSqrt (scalarTomitaResolvent P) x)=
      hilbertPositiveSqrt (1-scalarTomitaResolvent P) (scalarTomitaPolarFactor P x) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_sqrt_complement` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_sqrt_complement (x : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P (hilbertPositiveSqrt (1-scalarTomitaResolvent P) x)=
      hilbertPositiveSqrt (scalarTomitaResolvent P) (scalarTomitaPolarFactor P x) := …
```

**def** `TGLV350.Regular.scalarTomitaRootLift`

```lean
def scalarTomitaRootLift (x : ScalarGNSHilbert P) : (scalarTomitaPositiveRoot P).domain :=
  boundedGraphLift (hilbertPositiveSqrt (scalarTomitaResolvent P)) (hilbertPositiveSqrt (1-scalarTomitaResolvent P))
    (positive_sqrt_injective _ (scalarTomitaResolvent_nonneg P) (scalarTomitaResolvent_injective P)) x
```

**theorem** `TGLV350.Regular.scalarTomitaRootLift_coe` (proof elided · prova elidida)

```lean
theorem scalarTomitaRootLift_coe (x : ScalarGNSHilbert P) :
    (scalarTomitaRootLift P x : ScalarGNSHilbert P)=hilbertPositiveSqrt (scalarTomitaResolvent P) x := …
```

**theorem** `TGLV350.Regular.scalarTomita_sqrt_factor` (proof elided · prova elidida)

```lean
theorem scalarTomita_sqrt_factor (x : ScalarGNSHilbert P) :
    scalarClosedTomita P (Submodule.inclusion (scalarTomitaRootDomain_le_closed P)
      (scalarTomitaRootLift P x)) =
        scalarTomitaPolarFactor P (hilbertPositiveSqrt (1-scalarTomitaResolvent P) x) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolarFactor_involutive` (proof elided · prova elidida)

> Involution is proved from the original S, its resolvent and the positive root.
> It is not inserted as a premise of the polar construction.

```lean
theorem scalarTomitaPolarFactor_involutive : Function.Involutive (scalarTomitaPolarFactor P) := …
```

### `TGLExt.V350ScalarTomitaPolarResolvent` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaPolarResolvent.lean)

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_resolvent_graph` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_resolvent_graph (x : (scalarTomitaPositiveRoot P).domain) :
    (scalarTomitaResolvent P (x : ScalarGNSHilbert P),
      scalarTomitaResolvent P (scalarTomitaPositiveRoot P x)) ∈ (scalarTomitaPositiveRoot P).graph := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolarFactor_resolvent` (proof elided · prova elidida)

> Bounded antiunitary transport of the resolvent, extended from its dense root image.

```lean
theorem scalarTomitaPolarFactor_resolvent (z : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P (scalarTomitaResolvent P z)=
      scalarTomitaPolarFactor P z - scalarTomitaResolvent P (scalarTomitaPolarFactor P z) := …
```

### `TGLExt.V350ScalarTomitaPositiveRoot` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaPositiveRoot.lean)

**def** `TGLV350.Regular.scalarTomitaPositiveRoot`

> A positive self-adjoint square root of the concrete S†S, constructed by CFC
> of its bounded resolvent. Equality of its domain with D(S) is not asserted here.

```lean
def scalarTomitaPositiveRoot : ScalarGNSHilbert P →ₗ.[ℂ] ScalarGNSHilbert P :=
  resolventSquareRoot (scalarTomitaResolvent P) (scalarTomitaResolvent_nonneg P)
    (scalarTomitaResolvent_injective P)
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_closed` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_closed : (scalarTomitaPositiveRoot P).IsClosed := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_dense` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_dense :
    Dense ((scalarTomitaPositiveRoot P).domain : Set (ScalarGNSHilbert P)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_selfadjoint` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_selfadjoint : IsSelfAdjoint (scalarTomitaPositiveRoot P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_positive` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_positive (x : (scalarTomitaPositiveRoot P).domain) :
    0 ≤ (inner ℂ (x : ScalarGNSHilbert P) (scalarTomitaPositiveRoot P x)).re := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_square` (proof elided · prova elidida)

> The square agrees with the original composition as partial maps, not just
> on an algebraic core or up to an unspecified unitary equivalence.

```lean
theorem scalarTomitaPositiveRoot_square :
    partialOperatorSquare (scalarTomitaPositiveRoot P) = scalarTomitaSquare P := …
```

### `TGLExt.V350ScalarTomitaResolvent` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaResolvent.lean)

**def** `TGLV350.Regular.scalarTomitaResolvent`

> A bounded resolvent of the actual S†S, on the same scalar GNS Hilbert space.

```lean
def scalarTomitaResolvent : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P :=
  partialPositiveResolvent (scalarTomitaSquare P) (scalarTomitaSquare_positive P)
    (scalarTomitaSquare_resolvent_surjective P)
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_equation` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_equation (z : ScalarGNSHilbert P) :
    ∃ x : (scalarTomitaSquare P).domain,
      (x : ScalarGNSHilbert P)=scalarTomitaResolvent P z ∧
        (x : ScalarGNSHilbert P)+scalarTomitaSquare P x=z := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_inverse` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_inverse (x : (scalarTomitaSquare P).domain) :
    scalarTomitaResolvent P ((x : ScalarGNSHilbert P)+scalarTomitaSquare P x)=
      (x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_norm_le` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_norm_le (z : ScalarGNSHilbert P) :
    ‖scalarTomitaResolvent P z‖ ≤ ‖z‖ := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_injective` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_injective : Function.Injective (scalarTomitaResolvent P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_nonneg : 0 ≤ scalarTomitaResolvent P := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_le_one` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_le_one : scalarTomitaResolvent P ≤ 1 := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_selfadjoint` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_selfadjoint : IsSelfAdjoint (scalarTomitaResolvent P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_graph` (proof elided · prova elidida)

> Equality as partial maps includes the exact composition domain.

```lean
theorem scalarTomitaResolvent_graph :
    resolventGraphOperator (scalarTomitaResolvent P) (scalarTomitaResolvent_injective P) =
      scalarTomitaSquare P := …
```

### `TGLExt.V350ScalarTomitaResolventFlip` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaResolventFlip.lean)

**theorem** `TGLV350.Regular.scalarTomitaResolvent_memDomain` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_memDomain (z : ScalarGNSHilbert P) :
    scalarTomitaResolvent P z ∈ scalarClosedTomitaDomain P := …
```

**theorem** `TGLV350.Regular.scalarTomitaResolvent_flip` (proof elided · prova elidida)

> The actual resolvent is exchanged with its complement by S on D(S).
> This bounded-resolvent identity does not by itself supply the square-root flip.

```lean
theorem scalarTomitaResolvent_flip (x : scalarClosedTomitaDomain P) :
    scalarClosedTomita P ⟨scalarTomitaResolvent P (x : ScalarGNSHilbert P),
      scalarTomitaResolvent_memDomain P (x : ScalarGNSHilbert P)⟩ =
        scalarClosedTomita P x - scalarTomitaResolvent P (scalarClosedTomita P x) := …
```

### `TGLExt.V350ScalarTomitaRootDomain` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaRootDomain.lean)

**theorem** `TGLV350.Regular.scalarTomitaSquare_norm_match` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_norm_match (x : (scalarTomitaSquare P).domain) :
    ‖scalarClosedTomita P (Submodule.inclusion (scalarTomitaSquareDomain_le P) x)‖ =
      ‖scalarTomitaPositiveRoot P (Submodule.inclusion (scalarTomitaSquareDomain_le_root P) x)‖ := …
```

**theorem** `TGLV350.Regular.scalarClosedTomitaDomain_le_root` (proof elided · prova elidida)

```lean
theorem scalarClosedTomitaDomain_le_root :
    scalarClosedTomitaDomain P ≤ (scalarTomitaPositiveRoot P).domain := …
```

**theorem** `TGLV350.Regular.scalarTomitaRootDomain_le_closed` (proof elided · prova elidida)

```lean
theorem scalarTomitaRootDomain_le_closed :
    (scalarTomitaPositiveRoot P).domain ≤ scalarClosedTomitaDomain P := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_domain_eq` (proof elided · prova elidida)

> Exact equality on the original GNS space, not an unspecified equivalent model.

```lean
theorem scalarTomitaPositiveRoot_domain_eq :
    (scalarTomitaPositiveRoot P).domain = scalarClosedTomitaDomain P := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_norm` (proof elided · prova elidida)

> The norm identity extends from the square domain to the full domain of S.

```lean
theorem scalarTomitaPositiveRoot_norm (x : scalarClosedTomitaDomain P) :
    ‖scalarTomitaPositiveRoot P (Submodule.inclusion (scalarClosedTomitaDomain_le_root P) x)‖ =
      ‖scalarClosedTomita P x‖ := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_energy` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_energy (x : scalarClosedTomitaDomain P) :
    ‖scalarTomitaPositiveRoot P (Submodule.inclusion (scalarClosedTomitaDomain_le_root P) x)‖^2 =
      ‖scalarClosedTomita P x‖^2 := …
```

### `TGLExt.V350ScalarTomitaRootEnergy` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaRootEnergy.lean)

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_energy_on_square_domain` (proof elided · prova elidida)

> Equality of energies on D(S†S). Extension to all D(S) remains a separate proof.

```lean
theorem scalarTomitaPositiveRoot_energy_on_square_domain
    (x : (scalarTomitaSquare P).domain) :
    ∃ u : (scalarTomitaPositiveRoot P).domain,
      (u : ScalarGNSHilbert P)=(x : ScalarGNSHilbert P) ∧
        ‖scalarTomitaPositiveRoot P u‖^2 =
          ‖scalarClosedTomita P (scalarTomitaSquareInput P x)‖^2 := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_zero_only` (proof elided · prova elidida)

> A zero vector of the root gives a zero vector of its square on the full
> successive domain; no inverse boundedness or spectral gap follows.

```lean
theorem scalarTomitaPositiveRoot_zero_only
    (x : (scalarTomitaPositiveRoot P).domain)
    (hz : scalarTomitaPositiveRoot P x=0) : (x : ScalarGNSHilbert P)=0 := …
```

### `TGLExt.V350ScalarTomitaRootGraphCore` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaRootGraphCore.lean)

**theorem** `TGLV350.Regular.scalarTomitaSquareDomain_le_root` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquareDomain_le_root :
    (scalarTomitaSquare P).domain ≤ (scalarTomitaPositiveRoot P).domain := …
```

**theorem** `TGLV350.Regular.scalarTomitaRoot_real_graph_closed` (proof elided · prova elidida)

```lean
theorem scalarTomitaRoot_real_graph_closed :
    IsClosed (Set.range (fun x : (scalarTomitaPositiveRoot P).domain =>
      ((x : ScalarGNSHilbert P),scalarTomitaPositiveRoot P x))) := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_root_graph_core` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_root_graph_core :
    DenseRange (realGraphInclusion (scalarTomitaPositiveRoot P).domain
      ((scalarTomitaPositiveRoot P).toFun.restrictScalars ℝ)
      (scalarTomitaSquare P).domain (scalarTomitaSquareDomain_le_root P)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_root_graph_approximation` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_root_graph_approximation
    (x : (scalarTomitaPositiveRoot P).domain) :
    ∃ u : ℕ → (scalarTomitaSquare P).domain,
      Tendsto (fun n => (u n : ScalarGNSHilbert P)) atTop (𝓝 (x : ScalarGNSHilbert P)) ∧
      Tendsto (fun n => scalarTomitaPositiveRoot P
        (Submodule.inclusion (scalarTomitaSquareDomain_le_root P) (u n))) atTop
          (𝓝 (scalarTomitaPositiveRoot P x)) := …
```

### `TGLExt.V350ScalarTomitaSelfAdjoint` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaSelfAdjoint.lean)

**theorem** `TGLV350.Regular.scalarTomitaSquare_resolvent_surjective` (proof elided · prova elidida)

> The full range of I+S†S is obtained from the same closed graph of S.

```lean
theorem scalarTomitaSquare_resolvent_surjective (z : ScalarGNSHilbert P) :
    ∃ x : (scalarTomitaSquare P).domain,
      (x : ScalarGNSHilbert P)+scalarTomitaSquare P x=z := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_domain_dense` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_domain_dense :
    Dense ((scalarTomitaSquare P).domain : Set (ScalarGNSHilbert P)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_selfadjoint` (proof elided · prova elidida)

> Actual self-adjointness on the composition domain, not a separate model.

```lean
theorem scalarTomitaSquare_selfadjoint : IsSelfAdjoint (scalarTomitaSquare P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_isClosed` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_isClosed : (scalarTomitaSquare P).IsClosed := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_zero_only` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_zero_only (x : scalarClosedTomitaDomain P)
    (hz : scalarClosedTomita P x=0) : (x : ScalarGNSHilbert P)=0 := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_zero_only` (proof elided · prova elidida)

> The positive self-adjoint composition has no zero vector in its kernel
> apart from zero; no spectral gap is asserted.

```lean
theorem scalarTomitaSquare_zero_only (x : (scalarTomitaSquare P).domain)
    (hz : scalarTomitaSquare P x=0) : (x : ScalarGNSHilbert P)=0 := …
```

### `TGLExt.V350ScalarTomitaSquare` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaSquare.lean)

**def** `TGLV350.Regular.scalarTomitaSquareDomain`

> The composition domain is exactly x in D(S) with Sx in D(S†).

```lean
def scalarTomitaSquareDomain : Submodule ℂ (ScalarGNSHilbert P) :=
  antilinearPreimageDomain (scalarClosedTomitaDomain P) (scalarTomitaAdjointDomain P)
    (scalarClosedTomita P)
```

**def** `TGLV350.Regular.scalarTomitaSquareInput`

```lean
def scalarTomitaSquareInput : scalarTomitaSquareDomain P →ₗ[ℂ]
    scalarClosedTomitaDomain P :=
  antilinearPreimageInput _ _ _
```

**theorem** `TGLV350.Regular.scalarTomitaSquareInput_coe` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquareInput_coe (x : scalarTomitaSquareDomain P) :
    (scalarTomitaSquareInput P x : ScalarGNSHilbert P) = x := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquareInput_image_mem` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquareInput_image_mem (x : scalarTomitaSquareDomain P) :
    scalarClosedTomita P (scalarTomitaSquareInput P x) ∈ scalarTomitaAdjointDomain P := …
```

**def** `TGLV350.Regular.scalarTomitaSquareAdjointInput`

```lean
def scalarTomitaSquareAdjointInput : scalarTomitaSquareDomain P →ₛₗ[starRingEnd ℂ]
    scalarTomitaAdjointDomain P :=
  antilinearPreimageMap _ _ _
```

**def** `TGLV350.Regular.scalarTomitaSquare`

> The actual complex-linear composition. Self-adjointness is not part of
> this definition and must be proved separately.

```lean
def scalarTomitaSquare : ScalarGNSHilbert P →ₗ.[ℂ] ScalarGNSHilbert P where
  domain := scalarTomitaSquareDomain P
  toFun := (antilinearComposite (scalarClosedTomitaDomain P) (scalarTomitaAdjointDomain P)
    (scalarClosedTomita P) (scalarTomitaAdjoint P).toFun).toFun
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_domain_iff` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_domain_iff (x : ScalarGNSHilbert P) :
    x ∈ (scalarTomitaSquare P).domain ↔
      ∃ hx : x ∈ scalarClosedTomitaDomain P,
        scalarClosedTomita P ⟨x,hx⟩ ∈ scalarTomitaAdjointDomain P := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_apply` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_apply (x : scalarTomitaSquareDomain P) :
    scalarTomitaSquare P x = scalarTomitaAdjoint P
      ⟨scalarClosedTomita P (scalarTomitaSquareInput P x),
        scalarTomitaSquareInput_image_mem P x⟩ := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_pairing` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_pairing (x : scalarTomitaSquareDomain P)
    (y : scalarClosedTomitaDomain P) :
    inner ℂ (scalarTomitaSquare P x) (y : ScalarGNSHilbert P) =
      inner ℂ (scalarClosedTomita P y)
        (scalarClosedTomita P (scalarTomitaSquareInput P x)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_symmetric` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_symmetric :
    (scalarTomitaSquare P).IsFormalAdjoint (scalarTomitaSquare P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_quadratic` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_quadratic (x : scalarTomitaSquareDomain P) :
    (inner ℂ (x : ScalarGNSHilbert P) (scalarTomitaSquare P x)).re =
      ‖scalarClosedTomita P (scalarTomitaSquareInput P x)‖^2 := …
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_positive` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_positive (x : scalarTomitaSquareDomain P) :
    0 ≤ (inner ℂ (x : ScalarGNSHilbert P) (scalarTomitaSquare P x)).re := …
```

### `TGLExt.V350ScalarTomitaStandardSubspace` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarTomitaStandardSubspace.lean)

**def** `TGLV350.Regular.scalarTomitaStandardSubspace`

> The standard real subspace of the closed original finite-ideal graph.
> This does not identify its polar data with the scalar weight's modular group.

```lean
def scalarTomitaStandardSubspace (P : SiteProfile) : StandardSubspace (ScalarGNSHilbert P) :=
  ChatgptAudit.Continuous049.closedAntilinearStandardSubspace
    (scalarClosedTomitaDomain P) (scalarClosedTomita P)
    scalarClosedTomita_is_closed scalarClosedTomita_maps_domain
    scalarClosedTomita_involutive scalarClosedTomita_domain_dense
```

**theorem** `TGLV350.Regular.scalarTomitaStandardSubspace_mem` (proof elided · prova elidida)

```lean
theorem scalarTomitaStandardSubspace_mem (P : SiteProfile) (x : ScalarGNSHilbert P) :
    x ∈ (scalarTomitaStandardSubspace P).toClosedSubmodule ↔
      ∃ hx : x ∈ scalarClosedTomitaDomain P, scalarClosedTomita P ⟨x,hx⟩ = x := …
```

**theorem** `TGLV350.Regular.scalarClosedTomitaDomain_fixed_sum` (proof elided · prova elidida)

```lean
theorem scalarClosedTomitaDomain_fixed_sum (P : SiteProfile) (x : ScalarGNSHilbert P) :
    x ∈ scalarClosedTomitaDomain P ↔
      ∃ h k : ScalarGNSHilbert P, h ∈ (scalarTomitaStandardSubspace P).toClosedSubmodule ∧
        k ∈ (scalarTomitaStandardSubspace P).toClosedSubmodule ∧ x = h + Complex.I • k := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_fixed_decomposition` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_fixed_decomposition (P : SiteProfile)
    (x : scalarClosedTomitaDomain P) :
    ∃ h k : ScalarGNSHilbert P, h ∈ (scalarTomitaStandardSubspace P).toClosedSubmodule ∧
      k ∈ (scalarTomitaStandardSubspace P).toClosedSubmodule ∧
      (x : ScalarGNSHilbert P) = h + Complex.I • k ∧
      scalarClosedTomita P x = h - Complex.I • k := …
```

### `TGLExt.V350ScalarWeightAction` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarWeightAction.lean)

**def** `TGLV350.Regular.scalarWeightLeftProduct`

```lean
def scalarWeightLeftProduct (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (A : scalarWeightLeftIdeal P) :
    scalarWeightLeftIdeal P :=
  ⟨B * A.val,scalarWeightLeftIdeal_left_mul P B A.val A.property⟩
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_left_intertwines` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_left_intertwines (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (A : scalarWeightLeftIdeal P) :
    dualOrbitRepresentation B.val (scalarWeightOrbit P A) =
      scalarWeightOrbit P (scalarWeightLeftProduct P B A) := …
```

**theorem** `TGLV350.Regular.scalarWeightGNSAction_intertwines` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSAction_intertwines (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) (A : scalarWeightLeftIdeal P) :
    scalarGNSRepresentation P B (scalarWeightGNSEmbedding P A) =
      scalarWeightGNSEmbedding P (scalarWeightLeftProduct P B A) := …
```

**theorem** `TGLV350.Regular.scalarWeightGNSEmbedding_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_norm_sq (P : SiteProfile) (A : scalarWeightLeftIdeal P) :
    ENNReal.ofReal (‖scalarWeightGNSEmbedding P A‖^2) =
      dualQuadraticIntegral (star A.val.val*A.val.val) (regularVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarWeightGNSEmbedding_injective` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_injective (P : SiteProfile) :
    Function.Injective (scalarWeightGNSEmbedding P) := …
```

**theorem** `TGLV350.Regular.scalarWeightGNSEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_denseRange (P : SiteProfile) :
    DenseRange (scalarWeightGNSEmbedding P) := …
```

### `TGLExt.V350ScalarWeightCompletion` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarWeightCompletion.lean)

**theorem** `TGLV350.Regular.scalarWeightOrbit_rightRegularization_tendsto` (proof elided · prova elidida)

> The original uniformly finite ideal approximates every n_ν vector in the
> actual scalar GNS norm, not just in the strong operator topology.

```lean
theorem scalarWeightOrbit_rightRegularization_tendsto (P : SiteProfile)
    (A : scalarWeightLeftIdeal P) :
    Tendsto (fun h : ℝ => scalarWeightOrbit P (scalarWeightRightRegularization P A h))
      (𝓝[≠] 0) (𝓝 (scalarWeightOrbit P A)) := …
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_mem_original_GNS` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_mem_original_GNS (P : SiteProfile) (A : scalarWeightLeftIdeal P) :
    scalarWeightOrbit P A ∈ scalarGNSSubspace P := …
```

**theorem** `TGLV350.Regular.scalarWeight_completion_eq` (proof elided · prova elidida)

```lean
theorem scalarWeight_completion_eq (P : SiteProfile) :
    (scalarWeightLinear P).range.topologicalClosure = scalarGNSSubspace P := …
```

**def** `TGLV350.Regular.scalarWeightGNSEmbedding`

```lean
def scalarWeightGNSEmbedding (P : SiteProfile) : scalarWeightLeftIdeal P →ₗ[ℂ] ScalarGNSHilbert P :=
  (scalarWeightLinear P).codRestrict (scalarGNSSubspace P) (scalarWeightOrbit_mem_original_GNS P)
```

**theorem** `TGLV350.Regular.scalarWeightGNSEmbedding_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_uniform (P : SiteProfile) (A : finiteDualLeftIdeal P) :
    scalarWeightGNSEmbedding P (Submodule.inclusion (finiteDualLeftIdeal_le_scalarWeight P) A) =
      scalarGNSEmbedding P A := …
```

### `TGLExt.V350ScalarWeightDomain` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarWeightDomain.lean)

**def** `TGLV350.Regular.HasFiniteScalarSquare`

> Finiteness of the scalar weight, without a uniform bound on every vector.

```lean
def HasFiniteScalarSquare (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)) : Prop :=
  dualQuadraticIntegral (star A * A) (regularVacuum P) < ⊤
```

**theorem** `TGLV350.Regular.HasFiniteScalarSquare.zero` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.zero (P : SiteProfile) :
    HasFiniteScalarSquare P 0 := …
```

**theorem** `TGLV350.Regular.HasFiniteScalarSquare.left_mul` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.left_mul (P : SiteProfile)
    (B A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : HasFiniteScalarSquare P A) : HasFiniteScalarSquare P (B*A) := …
```

**theorem** `TGLV350.Regular.HasFiniteScalarSquare.add` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.add (P : SiteProfile)
    (A B : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : HasFiniteScalarSquare P A) (hB : HasFiniteScalarSquare P B) :
    HasFiniteScalarSquare P (A+B) := …
```

**theorem** `TGLV350.Regular.HasFiniteScalarSquare.smul` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.smul (P : SiteProfile) (c : ℂ)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : HasFiniteScalarSquare P A) : HasFiniteScalarSquare P (c • A) := …
```

**def** `TGLV350.Regular.scalarWeightLeftIdeal`

> The actual n_ν domain inside the same regular core.

```lean
def scalarWeightLeftIdeal (P : SiteProfile) :
    Submodule ℂ (regularCoreAlgebra P).toStarSubalgebra where
  carrier := {A | HasFiniteScalarSquare P A.val}
  zero_mem' := HasFiniteScalarSquare.zero P
  add_mem' := fun hA hB => HasFiniteScalarSquare.add P _ _ hA hB
  smul_mem' := fun c _ hA => HasFiniteScalarSquare.smul P c _ hA
```

**theorem** `TGLV350.Regular.finiteDualLeftIdeal_le_scalarWeight` (proof elided · prova elidida)

```lean
theorem finiteDualLeftIdeal_le_scalarWeight (P : SiteProfile) :
    finiteDualLeftIdeal P ≤ scalarWeightLeftIdeal P := …
```

**theorem** `TGLV350.Regular.scalarWeightLeftIdeal_left_mul` (proof elided · prova elidida)

```lean
theorem scalarWeightLeftIdeal_left_mul (P : SiteProfile)
    (B A : (regularCoreAlgebra P).toStarSubalgebra) (hA : A ∈ scalarWeightLeftIdeal P) :
    B*A ∈ scalarWeightLeftIdeal P := …
```

