<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 56 of 138 · parte 56 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_055.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_057.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V350ScalarModularInvariance` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarModularInvariance.lean)

**theorem** `TGLV350.Regular.regular_conjugation_eq_fibre_modular` (proof elided · prova elidida)

> On N, conjugation by a regular unitary agrees with fibre modular
> conjugation: the ordinary shift belongs to N'.

```lean
theorem regular_conjugation_eq_fibre_modular (P : SiteProfile) (t : ℝ)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) :
    star (regularUnitary P t) * A * regularUnitary P t =
      star (fibre (modularFlowCLM P t)) * A * fibre (modularFlowCLM P t) := …
```

**theorem** `TGLV350.Regular.fibre_modular_fixes_regularVacuum` (proof elided · prova elidida)

```lean
theorem fibre_modular_fixes_regularVacuum (P : SiteProfile) (t : ℝ) :
    fibre (modularFlowCLM P t) (regularVacuum P) = regularVacuum P := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_regular_conjugate_vacuum` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_regular_conjugate_vacuum (P : SiteProfile) (t : ℝ)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) :
    dualQuadraticIntegral (star (regularUnitary P t) * A * regularUnitary P t) (regularVacuum P) =
      dualQuadraticIntegral A (regularVacuum P) := …
```

**def** `TGLV350.Regular.PositiveCoreInput.regularConjugate`

```lean
def PositiveCoreInput.regularConjugate {P : SiteProfile} (A : PositiveCoreInput P) (t : ℝ) :
    PositiveCoreInput P :=
  ⟨star (regularUnitary P t) * A.val * regularUnitary P t,
    (regularCoreAlgebra P).mul_mem
      ((regularCoreAlgebra P).mul_mem
        ((regularCoreAlgebra P).toStarSubalgebra.star_mem' (regularUnitary_mem P t)) A.property.1)
      (regularUnitary_mem P t),
    star_left_conjugate_nonneg A.property.2 _⟩
```

**theorem** `TGLV350.Regular.scalarDualWeight_regular_invariant` (proof elided · prova elidida)

> Invariance is proved for the candidate modular group. It does not
> identify that group with the weight's modular group without KMS/domain data.

```lean
theorem scalarDualWeight_regular_invariant (P : SiteProfile) (A : PositiveCoreInput P) (t : ℝ) :
    scalarDualWeight P (A.regularConjugate t) = scalarDualWeight P A := …
```

### `TGLExt.V350ScalarPairedMultiplicationGraph` · v357 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarPairedMultiplicationGraph.lean)

**def** `TGLV350.Regular.pairedEvaluation`

```lean
private def pairedEvaluation {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (η : H) : E →ₗ[ℂ] H where
  toFun a := a.val η
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
```

**def** `TGLV350.Regular.pairedGraph`

```lean
private def pairedGraph {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j : E →ₗ[ℂ] H) (η : H) :
    Submodule ℂ (WithLp 2 (H × H)) :=
  complexGraphClosure (H:=H) (E:=E) j (pairedEvaluation E η)
```

**instance** `TGLV350.Regular.pairedGraphComplete`

```lean
private instance pairedGraphComplete {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j : E →ₗ[ℂ] H) (η : H) :
    CompleteSpace (pairedGraph E j η) := complexGraphClosure_complete j (pairedEvaluation E η)
```

**theorem** `TGLV350.Regular.pairedFixedSymmetry` (proof elided · prova elidida)

```lean
private theorem pairedFixedSymmetry {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j : E →ₗ[ℂ] H)
    (hm : ∀ a b : E, j (a*b)=a.val (j b)) (η : H)
    (hp : ∀ a : E, inner ℂ (j (star a)) η = inner ℂ η (j a)) (a b : E) :
    inner ℂ (a.val η) (j b) = inner ℂ (j a) (b.val η) := …
```

**theorem** `TGLV350.Regular.pairedCorePairing` (proof elided · prova elidida)

```lean
private theorem pairedCorePairing {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j : E →ₗ[ℂ] H)
    (D : Submodule ℂ H) (F : D →ₛₗ[starRingEnd ℂ] H)
    (hj : ∀ a : E, ∃ hx : j a ∈ D, F ⟨j a,hx⟩=j (star a))
    (η : H) (hp : ∀ x : D, inner ℂ (F x) η = inner ℂ η (x:H)) (a : E) :
    inner ℂ (j (star a)) η = inner ℂ η (j a) := …
```

**theorem** `TGLV350.Regular.pairedGraphInvariant` (proof elided · prova elidida)

```lean
private theorem pairedGraphInvariant {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j : E →ₗ[ℂ] H)
    (hm : ∀ a b : E, j (a*b)=a.val (j b)) (η : H) (c : E) :
    Invariant (hilbertPairDiagonal c.val) (pairedGraph E j η) := …
```

**theorem** `TGLV350.Regular.pairedGraphProjectionCommutes` (proof elided · prova elidida)

```lean
private theorem pairedGraphProjectionCommutes {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j : E →ₗ[ℂ] H)
    (hm : ∀ a b : E, j (a*b)=a.val (j b)) (η : H) (c : E)
    (x : WithLp 2 (H × H)) :
    (pairedGraph E j η).starProjection (hilbertPairDiagonal c.val x) =
      hilbertPairDiagonal c.val ((pairedGraph E j η).starProjection x) := …
```

**theorem** `TGLV350.Regular.pairedGraphFixed` (proof elided · prova elidida)

```lean
private theorem pairedGraphFixed {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j : E →ₗ[ℂ] H) (η : H) (a : E) :
    (pairedGraph E j η).starProjection (toLp 2 (j a,a.val η))=toLp 2 (j a,a.val η) := …
```

**theorem** `TGLV350.Regular.pairedGraphRotated` (proof elided · prova elidida)

```lean
private theorem pairedGraphRotated {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j : E →ₗ[ℂ] H) (η : H)
    (hs : ∀ a b : E, inner ℂ (a.val η) (j b)=inner ℂ (j a) (b.val η)) (a : E) :
    (pairedGraph E j η).starProjection (toLp 2 (a.val η,-j a))=0 := …
```

**def** `TGLV350.Regular.scalarPairedMultiplicationVector`

```lean
def scalarPairedMultiplicationVector (P : SiteProfile) (η : ScalarGNSHilbert P) :
    scalarPairedRightAlgebra P →ₗ[ℂ] ScalarGNSHilbert P :=
  pairedEvaluation (scalarPairedRightAlgebra P) η
```

**def** `TGLV350.Regular.scalarPairedMultiplicationGraph`

> This graph uses the right-pair algebra E and its vector map j.

```lean
def scalarPairedMultiplicationGraph (P : SiteProfile) (η : ScalarGNSHilbert P) :
    Submodule ℂ (WithLp 2 (ScalarGNSHilbert P × ScalarGNSHilbert P)) :=
  pairedGraph (scalarPairedRightAlgebra P) (scalarRightPairVector P) η
```

**instance** `TGLV350.Regular.scalarPairedMultiplicationGraph_complete`

```lean
instance scalarPairedMultiplicationGraph_complete (P : SiteProfile) (η : ScalarGNSHilbert P) :
    CompleteSpace (scalarPairedMultiplicationGraph P η) :=
  pairedGraphComplete (scalarPairedRightAlgebra P) (scalarRightPairVector P) η
```

**theorem** `TGLV350.Regular.scalarPairedMultiplicationVector_symmetric` (proof elided · prova elidida)

> Fixedness is for the original S, unlike the older weight-ideal graph.

```lean
theorem scalarPairedMultiplicationVector_symmetric (P : SiteProfile)
    (η : scalarClosedTomitaDomain P) (hη : scalarClosedTomita P η=(η:ScalarGNSHilbert P))
    (a b : scalarPairedRightAlgebra P) :
    inner ℂ (scalarPairedMultiplicationVector P η a) (scalarRightPairVector P b) =
      inner ℂ (scalarRightPairVector P a) (scalarPairedMultiplicationVector P η b) := …
```

**theorem** `TGLV350.Regular.scalarPairedMultiplicationGraph_invariant` (proof elided · prova elidida)

```lean
theorem scalarPairedMultiplicationGraph_invariant (P : SiteProfile) (η : ScalarGNSHilbert P)
    (a : scalarPairedRightAlgebra P) :
    Invariant (hilbertPairDiagonal a.val) (scalarPairedMultiplicationGraph P η) := …
```

**theorem** `TGLV350.Regular.scalarPairedMultiplicationGraph_projection_commutes` (proof elided · prova elidida)

```lean
theorem scalarPairedMultiplicationGraph_projection_commutes (P : SiteProfile)
    (η : ScalarGNSHilbert P) (a : scalarPairedRightAlgebra P)
    (x : WithLp 2 (ScalarGNSHilbert P × ScalarGNSHilbert P)) :
    (scalarPairedMultiplicationGraph P η).starProjection (hilbertPairDiagonal a.val x) =
      hilbertPairDiagonal a.val ((scalarPairedMultiplicationGraph P η).starProjection x) := …
```

**theorem** `TGLV350.Regular.scalarPairedMultiplicationGraph_projection_fixed` (proof elided · prova elidida)

```lean
theorem scalarPairedMultiplicationGraph_projection_fixed (P : SiteProfile)
    (η : ScalarGNSHilbert P) (a : scalarPairedRightAlgebra P) :
    (scalarPairedMultiplicationGraph P η).starProjection
      (toLp 2 (scalarRightPairVector P a,a.val η)) =
        toLp 2 (scalarRightPairVector P a,a.val η) := …
```

**theorem** `TGLV350.Regular.scalarPairedMultiplicationGraph_rotated_zero` (proof elided · prova elidida)

```lean
theorem scalarPairedMultiplicationGraph_rotated_zero (P : SiteProfile)
    (η : scalarClosedTomitaDomain P) (hη : scalarClosedTomita P η=(η:ScalarGNSHilbert P))
    (a : scalarPairedRightAlgebra P) :
    (scalarPairedMultiplicationGraph P η).starProjection
      (toLp 2 (a.val η,-scalarRightPairVector P a)) = 0 := …
```

### `TGLExt.V350ScalarPairedProjectionBlocks` · v357 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarPairedProjectionBlocks.lean)

**theorem** `TGLV350.Regular.centralizerGeneratedRightAlgebra` (proof elided · prova elidida)

```lean
private theorem centralizerGeneratedRightAlgebra {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) :
    Set.centralizer (generatedAlgebra (E : Set (H →L[ℂ] H)) : Set (H →L[ℂ] H)) = Set.centralizer (E : Set (H →L[ℂ] H)) := …
```

**theorem** `TGLV350.Regular.centralizerOfRange` (proof elided · prova elidida)

```lean
private theorem centralizerOfRange {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (M : VonNeumannAlgebra H) (r : Set (H →L[ℂ] H)) (hr : r=(M : Set (H →L[ℂ] H))) :
    Set.centralizer (StarSubalgebra.centralizer ℂ r : Set (H →L[ℂ] H)) = (M : Set (H →L[ℂ] H)) := …
```

**theorem** `TGLV350.Regular.scalarPairedRightAlgebra_centralizer` (proof elided · prova elidida)

```lean
theorem scalarPairedRightAlgebra_centralizer (P : SiteProfile) :
    Set.centralizer (scalarPairedRightAlgebra P : Set (ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)) =
      (scalarGNSVonNeumann P : Set (ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)) := …
```

**theorem** `TGLV350.Regular.scalarPairedCommutant_mem_GNS` (proof elided · prova elidida)

```lean
theorem scalarPairedCommutant_mem_GNS (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hT : ∀ a : scalarPairedRightAlgebra P, Commute T a.val) : T ∈ scalarGNSVonNeumann P := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_A_mem` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_A_mem (P : SiteProfile) (η : ScalarGNSHilbert P) :
    hilbertBlockA (scalarPairedMultiplicationGraph P η).starProjection ∈ scalarGNSVonNeumann P := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_B_mem` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_B_mem (P : SiteProfile) (η : ScalarGNSHilbert P) :
    hilbertBlockB (scalarPairedMultiplicationGraph P η).starProjection ∈ scalarGNSVonNeumann P := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_D_mem` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_D_mem (P : SiteProfile) (η : ScalarGNSHilbert P) :
    hilbertBlockD (scalarPairedMultiplicationGraph P η).starProjection ∈ scalarGNSVonNeumann P := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_A_positive_contraction` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_A_positive_contraction (P : SiteProfile) (η : ScalarGNSHilbert P) :
    0 ≤ hilbertBlockA (scalarPairedMultiplicationGraph P η).starProjection ∧
      hilbertBlockA (scalarPairedMultiplicationGraph P η).starProjection ≤ 1 := …
```

**theorem** `TGLV350.Regular.subalgebraGraphBlockInjective` (proof elided · prova elidida)

```lean
private theorem subalgebraGraphBlockInjective {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (E : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)) (j f : E →ₗ[ℂ] H) (hj : DenseRange j) :
    Function.Injective (hilbertBlockA (complexGraphClosure j f).starProjection) := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_A_injective` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_A_injective (P : SiteProfile) (η : ScalarGNSHilbert P) :
    Function.Injective (hilbertBlockA (scalarPairedMultiplicationGraph P η).starProjection) := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_BBstar` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_BBstar (P : SiteProfile) (η : ScalarGNSHilbert P) :
    let S := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_BD` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_BD (P : SiteProfile) (η : ScalarGNSHilbert P) :
    let S := …
```

**theorem** `TGLV350.Regular.blockBFromFixed` (proof elided · prova elidida)

```lean
private theorem blockBFromFixed {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (x y : H)
    (hp : S.starProjection (toLp 2 (x,y))=toLp 2 (x,y)) :
    hilbertBlockB S.starProjection y = (1-hilbertBlockA S.starProjection) x := …
```

**theorem** `TGLV350.Regular.blockBadjointFromRotated` (proof elided · prova elidida)

```lean
private theorem blockBadjointFromRotated {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (x y : H)
    (hp : S.starProjection (toLp 2 (y,-x))=0) :
    (hilbertBlockB S.starProjection).adjoint y = hilbertBlockD S.starProjection x := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_B_left` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_B_left (P : SiteProfile) (η : scalarClosedTomitaDomain P)
    (hη : scalarClosedTomita P η=(η:ScalarGNSHilbert P)) (a : scalarPairedRightAlgebra P) :
    hilbertBlockB (scalarPairedMultiplicationGraph P η).starProjection (scalarRightPairVector P a) =
      hilbertBlockA (scalarPairedMultiplicationGraph P η).starProjection (a.val η) := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_B_right` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_B_right (P : SiteProfile) (η : ScalarGNSHilbert P)
    (a : scalarPairedRightAlgebra P) :
    hilbertBlockB (scalarPairedMultiplicationGraph P η).starProjection (a.val η) =
      (1-hilbertBlockA (scalarPairedMultiplicationGraph P η).starProjection) (scalarRightPairVector P a) := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_Badjoint_right` (proof elided · prova elidida)

```lean
theorem scalarPairedProjection_Badjoint_right (P : SiteProfile) (η : scalarClosedTomitaDomain P)
    (hη : scalarClosedTomita P η=(η:ScalarGNSHilbert P)) (a : scalarPairedRightAlgebra P) :
    star (hilbertBlockB (scalarPairedMultiplicationGraph P η).starProjection) (a.val η) =
      hilbertBlockD (scalarPairedMultiplicationGraph P η).starProjection (scalarRightPairVector P a) := …
```

### `TGLExt.V350ScalarPairedRightAlgebra` · v357 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarPairedRightAlgebra.lean)

**theorem** `TGLV350.Regular.pairedStarZero` (proof elided · prova elidida)

```lean
private theorem pairedStarZero {H : Type*} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] :
    star (0 : H →L[ℂ] H) = 0 := …
```

**theorem** `TGLV350.Regular.pairedStarAdd` (proof elided · prova elidida)

```lean
private theorem pairedStarAdd {H : Type*} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (R S : H →L[ℂ] H) :
    star (R+S) = star R + star S := …
```

**theorem** `TGLV350.Regular.pairedStarMul` (proof elided · prova elidida)

```lean
private theorem pairedStarMul {H : Type*} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (R S : H →L[ℂ] H) :
    star (R*S) = star S * star R := …
```

**theorem** `TGLV350.Regular.pairedStarInvolutive` (proof elided · prova elidida)

```lean
private theorem pairedStarInvolutive {H : Type*} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (R : H →L[ℂ] H) :
    star (star R) = R := …
```

**def** `TGLV350.Regular.scalarRightAdjointPair_zero`

```lean
def scalarRightAdjointPair_zero (P : SiteProfile) : ScalarRightAdjointPair P 0 where
  vector := 0
  adjointVector := 0
  right := by intro a; simp only [zero_apply,map_zero]
  adjoint := by
    intro a
    rw [pairedStarZero (H := ScalarGNSHilbert P)]
    simp only [zero_apply,map_zero]
```

**def** `TGLV350.Regular.scalarRightAdjointPair_add`

```lean
def scalarRightAdjointPair_add {P : SiteProfile}
    {R S : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P}
    (d : ScalarRightAdjointPair P R) (e : ScalarRightAdjointPair P S) :
    ScalarRightAdjointPair P (R+S) where
  vector := d.vector+e.vector
  adjointVector := d.adjointVector+e.adjointVector
  right := by
    intro a
    change R (scalarWeightGNSEmbedding P a)+S (scalarWeightGNSEmbedding P a) = _
    exact (congrArg₂ (fun x y : ScalarGNSHilbert P => x+y) (d.right a) (e.right a)).trans
      ((scalarGNSRepresentation P a.val).map_add _ _).symm
  adjoint := by
    intro a
    rw [pairedStarAdd R S]
    change star R (scalarWeightGNSEmbedding P a)+star S (scalarWeightGNSEmbedding P a) = _
    exact (congrArg₂ (fun x y : ScalarGNSHilbert P => x+y) (d.adjoint a) (e.adjoint a)).trans
      ((scalarGNSRepresentation P a.val).map_add _ _).symm
```

**def** `TGLV350.Regular.scalarRightAdjointPair_smul`

```lean
def scalarRightAdjointPair_smul {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P}
    (d : ScalarRightAdjointPair P R) (c : ℂ) : ScalarRightAdjointPair P (c • R) where
  vector := c • d.vector
  adjointVector := star c • d.adjointVector
  right := by
    intro a
    change c • R (scalarWeightGNSEmbedding P a) = _
    exact (congrArg (fun x : ScalarGNSHilbert P => c • x) (d.right a)).trans
      ((scalarGNSRepresentation P a.val).map_smul c d.vector).symm
  adjoint := by
    intro a
    rw [StarModule.star_smul]
    change star c • star R (scalarWeightGNSEmbedding P a) = _
    exact (congrArg (fun x : ScalarGNSHilbert P => star c • x) (d.adjoint a)).trans
      ((scalarGNSRepresentation P a.val).map_smul (star c) d.adjointVector).symm
```

**def** `TGLV350.Regular.scalarRightAdjointPair_mul`

```lean
def scalarRightAdjointPair_mul {P : SiteProfile}
    {R S : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P}
    (d : ScalarRightAdjointPair P R) (e : ScalarRightAdjointPair P S) :
    ScalarRightAdjointPair P (R*S) where …
```

**def** `TGLV350.Regular.scalarRightAdjointPair_star`

```lean
def scalarRightAdjointPair_star {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P}
    (d : ScalarRightAdjointPair P R) : ScalarRightAdjointPair P (star R) where
  vector := d.adjointVector
  adjointVector := d.vector
  right := d.adjoint
  adjoint := by intro a; rw [pairedStarInvolutive R]; exact d.right a
```

**def** `TGLV350.Regular.scalarPairedRightAlgebra`

> An actual nonunital star algebra of bounded OPERATORS with right pairs.
> No claim of a full left Hilbert algebra or of graph-core density for F.

```lean
def scalarPairedRightAlgebra (P : SiteProfile) :
    NonUnitalStarSubalgebra ℂ (ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) where
  carrier := {R | Nonempty (ScalarRightAdjointPair P R)}
  zero_mem' := ⟨scalarRightAdjointPair_zero P⟩
  add_mem' := by rintro _ _ ⟨d⟩ ⟨e⟩; exact ⟨scalarRightAdjointPair_add d e⟩
  mul_mem' := by rintro _ _ ⟨d⟩ ⟨e⟩; exact ⟨scalarRightAdjointPair_mul d e⟩
  smul_mem' := by rintro c _ ⟨d⟩; exact ⟨scalarRightAdjointPair_smul d c⟩
  star_mem' := by rintro _ ⟨d⟩; exact ⟨scalarRightAdjointPair_star d⟩
```

**def** `TGLV350.Regular.scalarGNSCommutant`

```lean
def scalarGNSCommutant (P : SiteProfile) : VonNeumannAlgebra (ScalarGNSHilbert P) where
  toStarSubalgebra := StarSubalgebra.centralizer ℂ (Set.range (scalarGNSRepresentation P))
  centralizer_centralizer' := by simp
```

**theorem** `TGLV350.Regular.scalarPairedRightAlgebra_mem_commutant` (proof elided · prova elidida)

```lean
theorem scalarPairedRightAlgebra_mem_commutant (P : SiteProfile)
    (R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hR : R ∈ scalarPairedRightAlgebra P) :
    R ∈ scalarGNSCommutant P := …
```

**theorem** `TGLV350.Regular.scalarPairedRightAlgebra_generated_eq_commutant` (proof elided · prova elidida)

> The operator star algebra of genuine right pairs generates the ENTIRE
> commutant in the same representation. It is not yet identified with J*pi(N)*J.

```lean
theorem scalarPairedRightAlgebra_generated_eq_commutant (P : SiteProfile) :
    generatedAlgebra (scalarPairedRightAlgebra P : Set _) = scalarGNSCommutant P := …
```

### `TGLExt.V350ScalarPhaseVariational` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarPhaseVariational.lean)

**instance** `TGLV350.Regular.scalarPhaseSpaceComplete`

```lean
local instance scalarPhaseSpaceComplete (P : SiteProfile) :
    CompleteSpace (scalarTomitaStandardSubspace P).toClosedSubmodule.toSubmodule :=
  (ChatgptAudit.Continuous049.fixedRealSubmodule_closed
    (scalarClosedTomitaDomain P) (scalarClosedTomita P) scalarClosedTomita_is_closed).completeSpace_coe
```

**def** `TGLV350.Regular.scalarPhaseVariational`

> The solver acts in Fix S on the original scalar GNS Hilbert space.

```lean
def scalarPhaseVariational (P : SiteProfile) (z : ℂ) (hz : 0 < z.re) :
    ScalarGNSHilbert P →L[ℝ] (scalarTomitaStandardSubspace P).toClosedSubmodule.toSubmodule :=
  phaseVariationalSolution (scalarTomitaStandardSubspace P).toClosedSubmodule.toSubmodule z hz
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_fixed` (proof elided · prova elidida)

```lean
theorem scalarPhaseVariational_fixed (P : SiteProfile) (z : ℂ) (hz : 0 < z.re)
    (x : ScalarGNSHilbert P) :
    ∃ hy : (scalarPhaseVariational P z hz x : ScalarGNSHilbert P) ∈ scalarClosedTomitaDomain P,
      scalarClosedTomita P ⟨(scalarPhaseVariational P z hz x : ScalarGNSHilbert P),hy⟩ =
        (scalarPhaseVariational P z hz x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_equation` (proof elided · prova elidida)

```lean
theorem scalarPhaseVariational_equation (P : SiteProfile) (z : ℂ) (hz : 0 < z.re)
    (x : ScalarGNSHilbert P) (v : (scalarTomitaStandardSubspace P).toClosedSubmodule.toSubmodule) :
    (inner ℂ x (v : ScalarGNSHilbert P)).re =
      (z * inner ℂ (scalarPhaseVariational P z hz x : ScalarGNSHilbert P) (v : ScalarGNSHilbert P)).re := …
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_unique` (proof elided · prova elidida)

```lean
theorem scalarPhaseVariational_unique (P : SiteProfile) (z : ℂ) (hz : 0 < z.re)
    (x : ScalarGNSHilbert P) (u : (scalarTomitaStandardSubspace P).toClosedSubmodule.toSubmodule)
    (hu : ∀ v : (scalarTomitaStandardSubspace P).toClosedSubmodule.toSubmodule,
      (inner ℂ x (v : ScalarGNSHilbert P)).re = (z * inner ℂ (u : ScalarGNSHilbert P) (v : ScalarGNSHilbert P)).re) :
    u = scalarPhaseVariational P z hz x := …
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_bound` (proof elided · prova elidida)

> A bound on the vector; no bounded multiplication is claimed.

```lean
theorem scalarPhaseVariational_bound (P : SiteProfile) (z : ℂ) (hz : 0 < z.re)
    (x : ScalarGNSHilbert P) : z.re * ‖scalarPhaseVariational P z hz x‖ ≤ ‖x‖ := …
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_unit_real_bound` (proof elided · prova elidida)

```lean
theorem scalarPhaseVariational_unit_real_bound (P : SiteProfile) (z : ℂ) (hz : z.re = 1)
    (x : ScalarGNSHilbert P) :
    ‖scalarPhaseVariational P z (by rw [hz]; norm_num) x‖ ≤ ‖x‖ := …
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_one` (proof elided · prova elidida)

```lean
theorem scalarPhaseVariational_one (P : SiteProfile) (x : ScalarGNSHilbert P) :
    scalarPhaseVariational P 1 (by norm_num) x =
      (scalarTomitaStandardSubspace P).toClosedSubmodule.toSubmodule.orthogonalProjectionOnto x := …
```

**theorem** `TGLV350.Regular.fixedPairReal` (proof elided · prova elidida)

```lean
private theorem fixedPairReal {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (x v : H) (h : inner ℂ v x = inner ℂ x v) : (inner ℂ x v).im = 0 := …
```

**theorem** `TGLV350.Regular.realPairComplexIdentity` (proof elided · prova elidida)

```lean
private theorem realPairComplexIdentity (a b z : ℂ) (ha : a.im = 0)
    (h : a.re = (z*b).re) : 2*a = z*b + (star z)*(star b) := …
```

**theorem** `TGLV350.Regular.fixedComplexFromPairing` (proof elided · prova elidida)

```lean
private theorem fixedComplexFromPairing {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (D : Submodule ℂ H) (S : D → H) (x v η : H) (z : ℂ)
    (hv : ∃ hv : v ∈ D, S ⟨v,hv⟩ = v)
    (hp : ∀ u : D, inner ℂ (S u) x = inner ℂ x (u : H))
    (he : (inner ℂ x v).re = (z * inner ℂ η v).re) :
    2 * inner ℂ x v = z * inner ℂ η v + (star z) * inner ℂ v η := …
```

**theorem** `TGLV350.Regular.complexRelationFromDecomposition` (proof elided · prova elidida)

```lean
private theorem complexRelationFromDecomposition {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (x η h k u Su : H) (z : ℂ) (hu : u = h + Complex.I • k) (hSu : Su = h - Complex.I • k)
    (hh : 2 * inner ℂ x h = z * inner ℂ η h + (star z) * inner ℂ h η)
    (hk : 2 * inner ℂ x k = z * inner ℂ η k + (star z) * inner ℂ k η) :
    2 * inner ℂ x Su = z * inner ℂ η Su + (star z) * inner ℂ u η := …
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_fixed_complex_equation` (proof elided · prova elidida)

> The adjoint fixed condition supplies the missing imaginary-part constraint.

```lean
theorem scalarPhaseVariational_fixed_complex_equation (P : SiteProfile)
    (z : ℂ) (hz : 0 < z.re) (x : scalarTomitaAdjointDomain P)
    (hx : scalarTomitaAdjoint P x = (x : ScalarGNSHilbert P))
    (v : (scalarTomitaStandardSubspace P).toClosedSubmodule.toSubmodule) :
    2 * inner ℂ (x : ScalarGNSHilbert P) (v : ScalarGNSHilbert P) =
      z * inner ℂ (scalarPhaseVariational P z hz x : ScalarGNSHilbert P) (v : ScalarGNSHilbert P) +
      (star z) * inner ℂ (v : ScalarGNSHilbert P) (scalarPhaseVariational P z hz x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.graphEquationFromFixed` (proof elided · prova elidida)

```lean
private theorem graphEquationFromFixed {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (K : Set H) (x η u Su : H) (z : ℂ)
    (hd : ∃ h k : H, h ∈ K ∧ k ∈ K ∧ u = h + Complex.I • k ∧ Su = h - Complex.I • k)
    (hf : ∀ v ∈ K, 2 * inner ℂ x v = z * inner ℂ η v + (star z) * inner ℂ v η) :
    2 * inner ℂ x Su = z * inner ℂ η Su + (star z) * inner ℂ u η := …
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_graph_equation` (proof elided · prova elidida)

> The variational identity now holds on the whole original domain of S.

```lean
theorem scalarPhaseVariational_graph_equation (P : SiteProfile)
    (z : ℂ) (hz : 0 < z.re) (x : scalarTomitaAdjointDomain P)
    (hx : scalarTomitaAdjoint P x = (x : ScalarGNSHilbert P))
    (u : scalarClosedTomitaDomain P) :
    2 * inner ℂ (x : ScalarGNSHilbert P) (scalarClosedTomita P u) =
      z * inner ℂ (scalarPhaseVariational P z hz x : ScalarGNSHilbert P) (scalarClosedTomita P u) +
      (star z) * inner ℂ (u : ScalarGNSHilbert P) (scalarPhaseVariational P z hz x : ScalarGNSHilbert P) := …
```

### `TGLExt.V350ScalarRegularPolarCommutation` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRegularPolarCommutation.lean)

**theorem** `TGLV350.Regular.regularRightGNS_commutes_left` (proof elided · prova elidida)

> Associativity on the full scalar-weight ideal, followed by density,
> proves commutation with EVERY represented left algebra element.

```lean
theorem regularRightGNS_commutes_left (P : SiteProfile) (t : ℝ)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute (regularRightGNS P t) (scalarGNSRepresentation P B) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_conjugate_regular_left` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_conjugate_regular_left (P : SiteProfile) (t : ℝ) :
    antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P (star (regularRightCoreElement P t))) =
        regularRightGNS P t := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_regular_generator` (proof elided · prova elidida)

> A generator identity for the actual polar factor of the weight's S.
> This is not an equality of the whole represented algebra and its commutant.

```lean
theorem scalarTomitaPolar_regular_generator (P : SiteProfile) (t : ℝ) :
    antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P (regularRightCoreElement P t)) =
        regularRightGNS P (-t) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_regular_generator_commutes` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_regular_generator_commutes (P : SiteProfile) (t : ℝ)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute (antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P (regularRightCoreElement P t)))
        (scalarGNSRepresentation P B) := …
```

### `TGLExt.V350ScalarRegularRightContinuity` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRegularRightContinuity.lean)

**theorem** `TGLV350.Regular.regularUnitary_norm_le_one` (proof elided · prova elidida)

```lean
theorem regularUnitary_norm_le_one (P : SiteProfile) (t : ℝ) :
    ‖regularUnitary P t‖ ≤ 1 := …
```

**theorem** `TGLV350.Regular.scalarGNSRegular_strongly_continuous` (proof elided · prova elidida)

```lean
theorem scalarGNSRegular_strongly_continuous (P : SiteProfile) (z : ScalarGNSHilbert P) :
    Continuous (fun t : ℝ => scalarGNSRepresentation P (regularRightCoreElement P t) z) := …
```

**theorem** `TGLV350.Regular.regularRightGNS_strongly_continuous` (proof elided · prova elidida)

> Strong continuity of the same right group follows from its identification
> by the already constructed polar factor, not from operator-norm continuity.

```lean
theorem regularRightGNS_strongly_continuous (P : SiteProfile) (z : ScalarGNSHilbert P) :
    Continuous (fun t : ℝ => regularRightGNS P t z) := …
```

### `TGLExt.V350ScalarRegularRightGNS` · v357 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRegularRightGNS.lean)

**def** `TGLV350.Regular.regularRightCoreElement`

```lean
def regularRightCoreElement (P : SiteProfile) (t : ℝ) :
    (regularCoreAlgebra P).toStarSubalgebra :=
  ⟨regularUnitary P t,regularUnitary_mem P t⟩
```

**theorem** `TGLV350.Regular.regularRightCoreElement_star` (proof elided · prova elidida)

```lean
theorem regularRightCoreElement_star (P : SiteProfile) (t : ℝ) :
    star (regularRightCoreElement P t) = regularRightCoreElement P (-t) := …
```

**theorem** `TGLV350.Regular.scalarWeight_right_regular_eq` (proof elided · prova elidida)

```lean
theorem scalarWeight_right_regular_eq (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (t : ℝ) :
    dualQuadraticIntegral (star (A.val * regularUnitary P t) *
      (A.val * regularUnitary P t)) (regularVacuum P) =
    dualQuadraticIntegral (star A.val * A.val) (regularVacuum P) := …
```

**def** `TGLV350.Regular.scalarRegularRightProduct`

```lean
def scalarRegularRightProduct (P : SiteProfile)
    (t : ℝ) (A : scalarWeightLeftIdeal P) : scalarWeightLeftIdeal P :=
  ⟨A.val * regularRightCoreElement P t,by
    change dualQuadraticIntegral (star (A.val.val * regularUnitary P t) *
      (A.val.val * regularUnitary P t)) (regularVacuum P) < ⊤
    rw [scalarWeight_right_regular_eq]
    exact A.property⟩
```

**def** `TGLV350.Regular.regularRightAmbient`

> Right translation on the outer orbit space. The character acts on the
> outer real coordinate, whereas shift acts on the inner regular Hilbert space.

```lean
def regularRightAmbient (P : SiteProfile) (t : ℝ) :
    RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  characterMultiplier t * fibre (shift t)
```

**theorem** `TGLV350.Regular.characterPhase_comm` (proof elided · prova elidida)

```lean
theorem characterPhase_comm (s t : ℝ) : characterPhase s t = characterPhase t s := …
```

**theorem** `TGLV350.Regular.regularRightAmbient_zero` (proof elided · prova elidida)

```lean
theorem regularRightAmbient_zero (P : SiteProfile) : regularRightAmbient P 0 = 1 := …
```

**theorem** `TGLV350.Regular.regularRightAmbient_mul` (proof elided · prova elidida)

```lean
theorem regularRightAmbient_mul (P : SiteProfile) (s t : ℝ) :
    regularRightAmbient P s * regularRightAmbient P t = regularRightAmbient P (s+t) := …
```

**theorem** `TGLV350.Regular.regularRightAmbient_star` (proof elided · prova elidida)

```lean
theorem regularRightAmbient_star (P : SiteProfile) (t : ℝ) :
    star (regularRightAmbient P t) = regularRightAmbient P (-t) := …
```

**theorem** `TGLV350.Regular.scalarRegularRightOrbit_intertwines` (proof elided · prova elidida)

```lean
theorem scalarRegularRightOrbit_intertwines (P : SiteProfile)
    (t : ℝ) (A : scalarWeightLeftIdeal P) :
    regularRightAmbient P t (scalarWeightOrbit P A) =
      scalarWeightOrbit P (scalarRegularRightProduct P t A) := …
```

**theorem** `TGLV350.Regular.regularRightAmbient_preserves_GNS` (proof elided · prova elidida)

```lean
theorem regularRightAmbient_preserves_GNS (P : SiteProfile) (t : ℝ) :
    ∀ v ∈ scalarGNSSubspace P, regularRightAmbient P t v ∈ scalarGNSSubspace P := …
```

**def** `TGLV350.Regular.regularRightGNS`

```lean
def regularRightGNS (P : SiteProfile) (t : ℝ) : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P :=
  (regularRightAmbient P t).restrict (regularRightAmbient_preserves_GNS P t)
```

**theorem** `TGLV350.Regular.regularRightGNS_intertwines` (proof elided · prova elidida)

```lean
theorem regularRightGNS_intertwines (P : SiteProfile) (t : ℝ) (A : scalarWeightLeftIdeal P) :
    regularRightGNS P t (scalarWeightGNSEmbedding P A) =
      scalarWeightGNSEmbedding P (scalarRegularRightProduct P t A) := …
```

**theorem** `TGLV350.Regular.regularRightGNS_zero` (proof elided · prova elidida)

```lean
theorem regularRightGNS_zero (P : SiteProfile) : regularRightGNS P 0 = 1 := …
```

**theorem** `TGLV350.Regular.regularRightGNS_mul` (proof elided · prova elidida)

```lean
theorem regularRightGNS_mul (P : SiteProfile) (s t : ℝ) :
    regularRightGNS P s * regularRightGNS P t = regularRightGNS P (s+t) := …
```

**theorem** `TGLV350.Regular.regularRightGNS_star` (proof elided · prova elidida)

```lean
theorem regularRightGNS_star (P : SiteProfile) (t : ℝ) :
    star (regularRightGNS P t) = regularRightGNS P (-t) := …
```

**theorem** `TGLV350.Regular.regularRightGNS_unitary` (proof elided · prova elidida)

```lean
theorem regularRightGNS_unitary (P : SiteProfile) (t : ℝ) :
    star (regularRightGNS P t) * regularRightGNS P t = 1 ∧
      regularRightGNS P t * star (regularRightGNS P t) = 1 := …
```

### `TGLExt.V350ScalarRegularRightPolar` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRegularRightPolar.lean)

**theorem** `TGLV350.Regular.scalarTomitaResolvent_regular_right_commutes` (proof elided · prova elidida)

> Commutation is transferred from the full domain of A to its actual
> bounded inverse (I+A)^(-1), using both inverse equations already proved.

```lean
theorem scalarTomitaResolvent_regular_right_commutes (P : SiteProfile) (t : ℝ) :
    Commute (scalarTomitaResolvent P) (regularRightGNS P t) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_regular_right_graph` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_regular_right_graph (P : SiteProfile) (t : ℝ)
    (x : (scalarTomitaPositiveRoot P).domain) :
    (regularRightGNS P t (x : ScalarGNSHilbert P),
      regularRightGNS P t (scalarTomitaPositiveRoot P x)) ∈ (scalarTomitaPositiveRoot P).graph := …
```

**theorem** `TGLV350.Regular.scalarRegularRight_mem_rootDomain` (proof elided · prova elidida)

```lean
theorem scalarRegularRight_mem_rootDomain (P : SiteProfile) (t : ℝ)
    (x : (scalarTomitaPositiveRoot P).domain) :
    regularRightGNS P t (x : ScalarGNSHilbert P) ∈ (scalarTomitaPositiveRoot P).domain := …
```

**def** `TGLV350.Regular.scalarRegularRightRootInput`

```lean
def scalarRegularRightRootInput (P : SiteProfile) (t : ℝ)
    (x : (scalarTomitaPositiveRoot P).domain) : (scalarTomitaPositiveRoot P).domain :=
  ⟨regularRightGNS P t (x : ScalarGNSHilbert P),scalarRegularRight_mem_rootDomain P t x⟩
```

**theorem** `TGLV350.Regular.scalarTomitaPositiveRoot_regular_right_commutes` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_regular_right_commutes (P : SiteProfile) (t : ℝ)
    (x : (scalarTomitaPositiveRoot P).domain) :
    scalarTomitaPositiveRoot P (scalarRegularRightRootInput P t x) =
      regularRightGNS P t (scalarTomitaPositiveRoot P x) := …
```

**theorem** `TGLV350.Regular.scalarRegularRight_rootDomain_iff` (proof elided · prova elidida)

```lean
theorem scalarRegularRight_rootDomain_iff (P : SiteProfile) (t : ℝ)
    (x : ScalarGNSHilbert P) :
    regularRightGNS P t x ∈ (scalarTomitaPositiveRoot P).domain ↔
      x ∈ (scalarTomitaPositiveRoot P).domain := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolarFactor_regular_right` (proof elided · prova elidida)

> The actual polar antiunitary exchanges this right action with left
> multiplication. The extension uses the dense image of the SAME positive root.

```lean
theorem scalarTomitaPolarFactor_regular_right (P : SiteProfile) (t : ℝ)
    (z : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P (regularRightGNS P t z) =
      scalarGNSRepresentation P (star (regularRightCoreElement P t))
        (scalarTomitaPolarFactor P z) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_conjugate_regular_right` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_conjugate_regular_right (P : SiteProfile) (t : ℝ) :
    antiunitaryConjugate (scalarTomitaPolarFactor P) (regularRightGNS P t) =
      scalarGNSRepresentation P (star (regularRightCoreElement P t)) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolarFactor_regular_left` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_regular_left (P : SiteProfile) (t : ℝ)
    (z : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P
      (scalarGNSRepresentation P (star (regularRightCoreElement P t)) z) =
        regularRightGNS P t (scalarTomitaPolarFactor P z) := …
```

### `TGLExt.V350ScalarRegularRightSquare` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRegularRightSquare.lean)

**theorem** `TGLV350.Regular.scalarRegularRightTomitaAdjoint_pairing` (proof elided · prova elidida)

> The closed-S intertwining determines a relation for its maximal adjoint.
> The left operator is pi(y), while the right operator is the Hilbert adjoint
> of R_y. This uses every vector in D(S), not only the algebraic core.

```lean
theorem scalarRegularRightTomitaAdjoint_pairing (P : SiteProfile) (t : ℝ) (z : scalarTomitaAdjointDomain P)
    (x : scalarClosedTomitaDomain P) :
    inner ℂ (scalarClosedTomita P x)
      (scalarGNSRepresentation P (regularRightCoreElement P t) z) =
    inner ℂ (star (regularRightGNS P t) (scalarTomitaAdjoint P z))
      (x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarRegularRightTomitaAdjoint_maximal` (proof elided · prova elidida)

```lean
theorem scalarRegularRightTomitaAdjoint_maximal (P : SiteProfile) (t : ℝ) (z : scalarTomitaAdjointDomain P) :
    ∃ hz : scalarGNSRepresentation P (regularRightCoreElement P t) z ∈
        scalarTomitaAdjointDomain P,
      scalarTomitaAdjoint P
        ⟨scalarGNSRepresentation P (regularRightCoreElement P t) z,hz⟩ =
      star (regularRightGNS P t) (scalarTomitaAdjoint P z) := …
```

**def** `TGLV350.Regular.scalarRegularRightTomitaAdjointInput`

```lean
def scalarRegularRightTomitaAdjointInput (P : SiteProfile) (t : ℝ) (z : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjointDomain P :=
  ⟨scalarGNSRepresentation P (regularRightCoreElement P t) z,
    (scalarRegularRightTomitaAdjoint_maximal P t z).choose⟩
```

**theorem** `TGLV350.Regular.scalarTomitaAdjoint_regular_left_intertwines` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_regular_left_intertwines (P : SiteProfile) (t : ℝ) (z : scalarTomitaAdjointDomain P) :
    scalarTomitaAdjoint P (scalarRegularRightTomitaAdjointInput P t z) =
      star (regularRightGNS P t) (scalarTomitaAdjoint P z) := …
```

**theorem** `TGLV350.Regular.scalarRegularRightSquare_S_image` (proof elided · prova elidida)

```lean
theorem scalarRegularRightSquare_S_image (P : SiteProfile) (t : ℝ)
    (x : scalarTomitaSquareDomain P) :
    scalarClosedTomita P (scalarRegularRightClosedTomitaInput P t (scalarTomitaSquareInput P x)) =
      scalarGNSRepresentation P (regularRightCoreElement P (-t))
        (scalarTomitaSquareAdjointInput P x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarRegularRight_mem_squareDomain` (proof elided · prova elidida)

```lean
theorem scalarRegularRight_mem_squareDomain (P : SiteProfile) (t : ℝ)
    (x : scalarTomitaSquareDomain P) :
    regularRightGNS P t (x : ScalarGNSHilbert P) ∈ scalarTomitaSquareDomain P := …
```

**def** `TGLV350.Regular.scalarRegularRightSquareInput`

```lean
def scalarRegularRightSquareInput (P : SiteProfile) (t : ℝ)
    (x : scalarTomitaSquareDomain P) : scalarTomitaSquareDomain P :=
  ⟨regularRightGNS P t (x : ScalarGNSHilbert P),scalarRegularRight_mem_squareDomain P t x⟩
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_regular_right_commutes` (proof elided · prova elidida)

> The SAME positive selfadjoint A=S†S commutes on its entire composition
>  domain with right multiplication by the regular unitary lambda_t.

```lean
theorem scalarTomitaSquare_regular_right_commutes (P : SiteProfile) (t : ℝ)
    (x : scalarTomitaSquareDomain P) :
    scalarTomitaSquare P (scalarRegularRightSquareInput P t x) =
      regularRightGNS P t (scalarTomitaSquare P x) := …
```

**theorem** `TGLV350.Regular.scalarRegularRight_squareDomain_iff` (proof elided · prova elidida)

> The inverse is the already constructed right action at -t.

```lean
theorem scalarRegularRight_squareDomain_iff (P : SiteProfile) (t : ℝ)
    (x : ScalarGNSHilbert P) :
    regularRightGNS P t x ∈ scalarTomitaSquareDomain P ↔ x ∈ scalarTomitaSquareDomain P := …
```

### `TGLExt.V350ScalarRegularRightTomita` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRegularRightTomita.lean)

**def** `TGLV350.Regular.scalarWeightStarRegularRightProduct`

```lean
def scalarWeightStarRegularRightProduct (P : SiteProfile) (t : ℝ)
    (A : scalarWeightStarCore P) : scalarWeightStarCore P :=
  ⟨A.val * regularRightCoreElement P t,
    (scalarRegularRightProduct P t ⟨A.val,A.property.1⟩).property,
    by
      change HasFiniteScalarSquare P (star (A.val.val * regularUnitary P t))
      rw [star_mul]
      exact HasFiniteScalarSquare.left_mul P _ _ A.property.2⟩
```

**theorem** `TGLV350.Regular.scalarWeightStarRegularRight_embedding` (proof elided · prova elidida)

```lean
theorem scalarWeightStarRegularRight_embedding (P : SiteProfile) (t : ℝ)
    (A : scalarWeightStarCore P) :
    scalarWeightStarEmbedding P (scalarWeightStarRegularRightProduct P t A) =
      regularRightGNS P t (scalarWeightStarEmbedding P A) := …
```

**theorem** `TGLV350.Regular.scalarWeightStarRegularRight_star_embedding` (proof elided · prova elidida)

```lean
theorem scalarWeightStarRegularRight_star_embedding (P : SiteProfile) (t : ℝ)
    (A : scalarWeightStarCore P) :
    scalarWeightStarEmbedding P (star (scalarWeightStarRegularRightProduct P t A)) =
      scalarGNSRepresentation P (star (regularRightCoreElement P t))
        (scalarWeightStarEmbedding P (star A)) := …
```

**def** `TGLV350.Regular.regularRightGraphMap`

```lean
def regularRightGraphMap (P : SiteProfile) (t : ℝ)
    (p : ScalarGNSHilbert P × ScalarGNSHilbert P) :
    ScalarGNSHilbert P × ScalarGNSHilbert P :=
  (regularRightGNS P t p.1,
    scalarGNSRepresentation P (star (regularRightCoreElement P t)) p.2)
```

**theorem** `TGLV350.Regular.regularRightGraphMap_continuous` (proof elided · prova elidida)

```lean
theorem regularRightGraphMap_continuous (P : SiteProfile) (t : ℝ) :
    Continuous (regularRightGraphMap P t) := …
```

**theorem** `TGLV350.Regular.regularRightGraphMap_preserves_weight_graph` (proof elided · prova elidida)

```lean
theorem regularRightGraphMap_preserves_weight_graph (P : SiteProfile) (t : ℝ) :
    Set.MapsTo (regularRightGraphMap P t) (scalarWeightTomitaGraph P)
      (scalarWeightTomitaGraph P) := …
```

**theorem** `TGLV350.Regular.regularRightGraphMap_preserves_closed_graph` (proof elided · prova elidida)

```lean
theorem regularRightGraphMap_preserves_closed_graph (P : SiteProfile) (t : ℝ) :
    Set.MapsTo (regularRightGraphMap P t) (closure (scalarTomitaGraph P))
      (closure (scalarTomitaGraph P)) := …
```

**theorem** `TGLV350.Regular.scalarRegularRight_mem_closedTomitaDomain` (proof elided · prova elidida)

```lean
theorem scalarRegularRight_mem_closedTomitaDomain (P : SiteProfile) (t : ℝ)
    (x : scalarClosedTomitaDomain P) :
    regularRightGNS P t (x : ScalarGNSHilbert P) ∈ scalarClosedTomitaDomain P := …
```

**def** `TGLV350.Regular.scalarRegularRightClosedTomitaInput`

```lean
def scalarRegularRightClosedTomitaInput (P : SiteProfile) (t : ℝ)
    (x : scalarClosedTomitaDomain P) : scalarClosedTomitaDomain P :=
  ⟨regularRightGNS P t (x : ScalarGNSHilbert P),scalarRegularRight_mem_closedTomitaDomain P t x⟩
```

**theorem** `TGLV350.Regular.scalarClosedTomita_regular_right_intertwines` (proof elided · prova elidida)

> The actual closed S intertwines right multiplication by lambda_t with
> left multiplication by lambda_t*. The identity holds on its full domain.

```lean
theorem scalarClosedTomita_regular_right_intertwines (P : SiteProfile) (t : ℝ)
    (x : scalarClosedTomitaDomain P) :
    scalarClosedTomita P (scalarRegularRightClosedTomitaInput P t x) =
      scalarGNSRepresentation P (star (regularRightCoreElement P t)) (scalarClosedTomita P x) := …
```

### `TGLExt.V350ScalarRightAdjointPair` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightAdjointPair.lean)

**structure** `TGLV350.Regular.ScalarRightAdjointPair`

> Both right-vector identities on the original full weight ideal.
> The relation with the maximal Tomita adjoint is proved below, not a field.

```lean
structure ScalarRightAdjointPair (P : SiteProfile)
    (R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) where
  vector : ScalarGNSHilbert P
  adjointVector : ScalarGNSHilbert P
  right : ∀ a : scalarWeightLeftIdeal P,
    R (scalarWeightGNSEmbedding P a) = scalarGNSRepresentation P a.val vector
  adjoint : ∀ a : scalarWeightLeftIdeal P,
    star R (scalarWeightGNSEmbedding P a) = scalarGNSRepresentation P a.val adjointVector
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_rightBounded` (proof elided · prova elidida)

```lean
theorem scalarRightAdjointPair_rightBounded {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P} (d : ScalarRightAdjointPair P R) :
    ScalarRightBounded P R := …
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_adjoint_rightBounded` (proof elided · prova elidida)

```lean
theorem scalarRightAdjointPair_adjoint_rightBounded {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P} (d : ScalarRightAdjointPair P R) :
    ScalarRightBounded P (star R) := …
```

**theorem** `TGLV350.Regular.scalarGNSAverage_tendsto` (proof elided · prova elidida)

```lean
theorem scalarGNSAverage_tendsto (P : SiteProfile) (x : ScalarGNSHilbert P) :
    Tendsto (fun h : ℝ => scalarGNSRepresentation P
      ⟨regularAverage P h,regularAverage_mem P h⟩ x) (𝓝[≠] 0) (𝓝 x) := …
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_regularized_pairing` (proof elided · prova elidida)

```lean
theorem scalarRightAdjointPair_regularized_pairing {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P} (d : ScalarRightAdjointPair P R)
    (a : scalarWeightStarCore P) (h : ℝ) (hh : 0 < h) :
    inner ℂ (scalarWeightStarEmbedding P (star a))
      (scalarGNSRepresentation P ⟨regularAverage P h,regularAverage_mem P h⟩ d.vector) =
    inner ℂ d.adjointVector
      (scalarRightRegularization P h (scalarWeightStarEmbedding P a)) := …
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_starCore_pairing` (proof elided · prova elidida)

```lean
theorem scalarRightAdjointPair_starCore_pairing {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P} (d : ScalarRightAdjointPair P R)
    (a : scalarWeightStarCore P) :
    inner ℂ (scalarWeightStarEmbedding P (star a)) d.vector =
      inner ℂ d.adjointVector (scalarWeightStarEmbedding P a) := …
```

**theorem** `TGLV350.Regular.rightPairing_closure` (proof elided · prova elidida)

```lean
private theorem rightPairing_closure {H : Type*} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] (y z : H) (G : Set (H × H))
    (hG : ∀ p ∈ G, inner ℂ p.2 y = inner ℂ z p.1)
    {p : H × H} (hp : p ∈ closure G) : inner ℂ p.2 y = inner ℂ z p.1 := …
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_closed_pairing` (proof elided · prova elidida)

```lean
theorem scalarRightAdjointPair_closed_pairing {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P} (d : ScalarRightAdjointPair P R)
    (x : scalarClosedTomitaDomain P) :
    inner ℂ (scalarClosedTomita P x) d.vector =
      inner ℂ d.adjointVector (x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_maximal` (proof elided · prova elidida)

> Every actual bounded right pair belongs to the SAME maximal F=S†.
> No Gaussian state or new modular conjugation is substituted.

```lean
theorem scalarRightAdjointPair_maximal {P : SiteProfile}
    {R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P} (d : ScalarRightAdjointPair P R) :
    ∃ hv : d.vector ∈ scalarTomitaAdjointDomain P,
      scalarTomitaAdjoint P ⟨d.vector,hv⟩ = d.adjointVector := …
```

### `TGLExt.V350ScalarRightAverage` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightAverage.lean)

**theorem** `TGLV350.Regular.regularUnitary_vacuum_is_shift` (proof elided · prova elidida)

```lean
theorem regularUnitary_vacuum_is_shift (P : SiteProfile) (t : ℝ) :
    regularUnitary P t (regularVacuum P) = shift t (regularVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarOrbit_right_regular` (proof elided · prova elidida)

> Right multiplication on an orbit is a phase and ordinary translation.
> No KMS identity or modular identification is assumed.

```lean
theorem scalarOrbit_right_regular (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (s t : ℝ) :
    dualAmbient s (A.val * regularUnitary P t) (regularVacuum P) =
      characterPhase s t • shift t (dualAmbient s A.val (regularVacuum P)) := …
```

**theorem** `TGLV350.Regular.scalarOrbit_right_average` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (s h : ℝ) :
    dualAmbient s (A.val * regularAverage P h) (regularVacuum P) =
      shiftCharacterAverage s h (dualAmbient s A.val (regularVacuum P)) := …
```

**theorem** `TGLV350.Regular.scalarOrbit_right_average_norm_le` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average_norm_le (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (s h : ℝ) :
    ‖dualAmbient s (A.val * regularAverage P h) (regularVacuum P)‖ ≤
      ‖dualAmbient s A.val (regularVacuum P)‖ := …
```

**theorem** `TGLV350.Regular.scalarOrbit_right_average_tendsto` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average_tendsto (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (s : ℝ) :
    Tendsto (fun h : ℝ => dualAmbient s (A.val * regularAverage P h) (regularVacuum P))
      (𝓝[≠] 0) (𝓝 (dualAmbient s A.val (regularVacuum P))) := …
```

**theorem** `TGLV350.Regular.scalarWeight_right_average_le` (proof elided · prova elidida)

```lean
theorem scalarWeight_right_average_le (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (h : ℝ) :
    dualQuadraticIntegral (star (A.val * regularAverage P h) * (A.val * regularAverage P h))
      (regularVacuum P) ≤ dualQuadraticIntegral (star A.val * A.val) (regularVacuum P) := …
```

**def** `TGLV350.Regular.scalarWeightRightRegularization`

```lean
def scalarWeightRightRegularization (P : SiteProfile) (A : scalarWeightLeftIdeal P) (h : ℝ) :
    scalarWeightLeftIdeal P :=
  ⟨⟨A.val.val * regularAverage P h,
    (regularCoreAlgebra P).mul_mem A.val.property (regularAverage_mem P h)⟩,
    (scalarWeight_right_average_le P A.val h).trans_lt A.property⟩
```

**theorem** `TGLV350.Regular.scalarWeightRightRegularization_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightRightRegularization_uniform (P : SiteProfile)
    (A : scalarWeightLeftIdeal P) (h : ℝ) (hh : 0 < h) :
    (scalarWeightRightRegularization P A h).val ∈ finiteDualLeftIdeal P := …
```

### `TGLExt.V350ScalarRightClosedTomita` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightClosedTomita.lean)

**theorem** `TGLV350.Regular.homogeneousRightGraphMap_preserves_closed_graph` (proof elided · prova elidida)

```lean
theorem homogeneousRightGraphMap_preserves_closed_graph {P : SiteProfile}
    (d : HomogeneousRightData P) :
    Set.MapsTo (homogeneousRightGraphMap d) (closure (scalarTomitaGraph P))
      (closure (scalarTomitaGraph P)) := …
```

**theorem** `TGLV350.Regular.scalarRight_mem_closedTomitaDomain` (proof elided · prova elidida)

```lean
theorem scalarRight_mem_closedTomitaDomain {P : SiteProfile}
    (d : HomogeneousRightData P) (x : scalarClosedTomitaDomain P) :
    homogeneousRightGNS d (x : ScalarGNSHilbert P) ∈ scalarClosedTomitaDomain P := …
```

**def** `TGLV350.Regular.scalarRightClosedTomitaInput`

```lean
def scalarRightClosedTomitaInput {P : SiteProfile}
    (d : HomogeneousRightData P) (x : scalarClosedTomitaDomain P) : scalarClosedTomitaDomain P :=
  ⟨homogeneousRightGNS d (x : ScalarGNSHilbert P),scalarRight_mem_closedTomitaDomain d x⟩
```

**theorem** `TGLV350.Regular.scalarClosedTomita_right_intertwines` (proof elided · prova elidida)

> Domain invariance and an equality for the same closed S: S R_y = π(y*) S
> on D(S). No KMS analytic extension or identification of S†S is assumed.

```lean
theorem scalarClosedTomita_right_intertwines {P : SiteProfile}
    (d : HomogeneousRightData P) (x : scalarClosedTomitaDomain P) :
    scalarClosedTomita P (scalarRightClosedTomitaInput d x) =
      scalarGNSRepresentation P (star (homogeneousRightCoreElement d)) (scalarClosedTomita P x) := …
```

**theorem** `TGLV350.Regular.matrixUnit_closedTomita_right_intertwines` (proof elided · prova elidida)

```lean
theorem matrixUnit_closedTomita_right_intertwines (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (x : scalarClosedTomitaDomain P) :
    scalarClosedTomita P (scalarRightClosedTomitaInput (matrixUnitRightData P N i j) x) =
      scalarGNSRepresentation P (star (homogeneousRightCoreElement (matrixUnitRightData P N i j)))
        (scalarClosedTomita P x) := …
```

### `TGLExt.V350ScalarRightConjugateGraph` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightConjugateGraph.lean)

**theorem** `TGLV350.Regular.involutionImageReverse` (proof elided · prova elidida)

```lean
private theorem involutionImageReverse {X : Type} (f : X → X)
    (hi : Function.Involutive f) (s t : Set X) (h : f '' s = t) : f '' t = s := …
```

**theorem** `TGLV350.Regular.imageRangeComposition` (proof elided · prova elidida)

```lean
private theorem imageRangeComposition {X Y Z : Type} (f : Y → Z) (g : X → Y) :
    Set.range (fun x => f (g x)) = f '' Set.range g := …
```

**theorem** `TGLV350.Regular.conjugateValueFromGraph` (proof elided · prova elidida)

```lean
private theorem conjugateValueFromGraph {H : Type} (J : H → H)
    (D E : Set H) (S : D → H) (F : E → H)
    (hi : Function.Involutive J)
    (hf : ∀ y : E, ∃ hx : J (y : H) ∈ D, F y = J (S ⟨J y, hx⟩))
    (v w : H) (hv : ∃ hy : v ∈ E, F ⟨v, hy⟩ = w)
    (hd : J v ∈ D) : S ⟨J v, hd⟩ = J w := …
```

**def** `TGLV350.Regular.scalarTomitaGraphConjugation`

> The same original J acts on both coordinates. This is a homeomorphism
> of graph spaces, not a linear identification of the two algebras.

```lean
def scalarTomitaGraphConjugation (P : SiteProfile) :
    (ScalarGNSHilbert P × ScalarGNSHilbert P) ≃ₜ
      (ScalarGNSHilbert P × ScalarGNSHilbert P) where
  toFun p := (scalarTomitaPolarFactor P p.1, scalarTomitaPolarFactor P p.2)
  invFun p := (scalarTomitaPolarFactor P p.1, scalarTomitaPolarFactor P p.2)
  left_inv p := Prod.ext (scalarTomitaPolarFactor_involutive P p.1)
    (scalarTomitaPolarFactor_involutive P p.2)
  right_inv p := Prod.ext (scalarTomitaPolarFactor_involutive P p.1)
    (scalarTomitaPolarFactor_involutive P p.2)
  continuous_toFun := by fun_prop
  continuous_invFun := by fun_prop
```

**theorem** `TGLV350.Regular.scalarTomitaGraphConjugation_involutive` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraphConjugation_involutive (P : SiteProfile) :
    Function.Involutive (scalarTomitaGraphConjugation P) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_conjugates_adjoint_graph` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_conjugates_adjoint_graph (P : SiteProfile) :
    scalarTomitaGraphConjugation P ''
      Set.range (fun y : scalarTomitaAdjointDomain P =>
        ((y : ScalarGNSHilbert P), scalarTomitaAdjoint P y)) =
    Set.range (fun x : scalarClosedTomitaDomain P =>
      ((x : ScalarGNSHilbert P), scalarClosedTomita P x)) := …
```

**def** `TGLV350.Regular.scalarRightConjugateVector`

> Conjugate-linear inscription of the existing right algebra in H_I.

```lean
def scalarRightConjugateVector (P : SiteProfile) :
    scalarPairedRightAlgebra P →ₛₗ[starRingEnd ℂ] ScalarGNSHilbert P :=
  (scalarTomitaPolarFactor P).toLinearEquiv.toLinearMap.comp (scalarRightPairVector P)
```

**theorem** `TGLV350.Regular.scalarRightConjugateVector_mem_original` (proof elided · prova elidida)

```lean
theorem scalarRightConjugateVector_mem_original (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) :
    scalarRightConjugateVector P a ∈ scalarClosedTomitaDomain P := …
```

**theorem** `TGLV350.Regular.scalarRightConjugateVector_star` (proof elided · prova elidida)

> S acts by the original star on the conjugated right inscriptions.

```lean
theorem scalarRightConjugateVector_star (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) :
    scalarClosedTomita P ⟨scalarRightConjugateVector P a,
      scalarRightConjugateVector_mem_original P a⟩ =
        scalarRightConjugateVector P (star a) := …
```

**theorem** `TGLV350.Regular.scalarRightConjugateGraph_closure_eq_original` (proof elided · prova elidida)

> Graph density for the original S, transported from the already proved
> graph core of the original F. This asserts no commutant reconstruction.

```lean
theorem scalarRightConjugateGraph_closure_eq_original (P : SiteProfile) :
    closure (Set.range (fun a : scalarPairedRightAlgebra P =>
      (scalarRightConjugateVector P a, scalarRightConjugateVector P (star a)))) =
    Set.range (fun x : scalarClosedTomitaDomain P =>
      ((x : ScalarGNSHilbert P), scalarClosedTomita P x)) := …
```

### `TGLExt.V350ScalarRightFunctionalStability` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightFunctionalStability.lean)

**theorem** `TGLV350.Regular.commutingSelfadjointProduct` (proof elided · prova elidida)

```lean
private theorem commutingSelfadjointProduct {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (T R : H →L[ℂ] H)
    (hT : star T = T) (hR : star R = R) (h : Commute T R) : star (T*R) = T*R := …
```

**theorem** `TGLV350.Regular.scalarGNSCommutant_commutes` (proof elided · prova elidida)

```lean
theorem scalarGNSCommutant_commutes (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hT : T ∈ scalarGNSCommutant P)
    (a : (regularCoreAlgebra P).toStarSubalgebra) : Commute T (scalarGNSRepresentation P a) := …
```

**theorem** `TGLV350.Regular.selfadjointRightValue` (proof elided · prova elidida)

```lean
private theorem selfadjointRightValue (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a) : star a.val = a.val := …
```

**theorem** `TGLV350.Regular.commutingRightVectorEquation` (proof elided · prova elidida)

```lean
private theorem commutingRightVectorEquation {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] (T R A : H →L[ℂ] H) (x v : H)
    (hr : R x = A v) (hc : Commute T A) : (T*R) x = A (T v) := …
```

**def** `TGLV350.Regular.scalarSelfadjointRightPairMultiplier`

> Multiplying a selfadjoint right pair by a commuting selfadjoint member
> of the full commutant preserves the pair, even if T is not itself in E.

```lean
def scalarSelfadjointRightPairMultiplier (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hT : T ∈ scalarGNSCommutant P)
    (hTs : star T = T) (hTa : Commute T a.val) : ScalarRightAdjointPair P (T*a.val) where …
```

**def** `TGLV350.Regular.scalarSelfadjointRightMultiplier`

```lean
def scalarSelfadjointRightMultiplier (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hT : T ∈ scalarGNSCommutant P)
    (hTs : star T = T) (hTa : Commute T a.val) : scalarPairedRightAlgebra P :=
  ⟨T*a.val, ⟨scalarSelfadjointRightPairMultiplier P a ha T hT hTs hTa⟩⟩
```

**theorem** `TGLV350.Regular.scalarSelfadjointRightMultiplier_star` (proof elided · prova elidida)

```lean
theorem scalarSelfadjointRightMultiplier_star (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hT : T ∈ scalarGNSCommutant P)
    (hTs : star T = T) (hTa : Commute T a.val) :
    star (scalarSelfadjointRightMultiplier P a ha T hT hTs hTa) =
      scalarSelfadjointRightMultiplier P a ha T hT hTs hTa := …
```

**theorem** `TGLV350.Regular.scalarSelfadjointRightMultiplier_vector` (proof elided · prova elidida)

```lean
theorem scalarSelfadjointRightMultiplier_vector (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) (ha : star a = a)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hT : T ∈ scalarGNSCommutant P)
    (hTs : star T = T) (hTa : Commute T a.val) :
    scalarRightPairVector P (scalarSelfadjointRightMultiplier P a ha T hT hTs hTa) =
      T (scalarRightPairVector P a) := …
```

**theorem** `TGLV350.Regular.scalarRightAdjointPair_vector_mem_range_closure` (proof elided · prova elidida)

> The pair vector is supported on the norm closure of the multiplier range.
> No uniform bound on the approximate-unit GNS vectors is required.

```lean
theorem scalarRightAdjointPair_vector_mem_range_closure (P : SiteProfile)
    (R : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (d : ScalarRightAdjointPair P R) :
    d.vector ∈ closure (Set.range R) := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_mem_range_closure` (proof elided · prova elidida)

```lean
theorem scalarRightPairVector_mem_range_closure (P : SiteProfile)
    (a : scalarPairedRightAlgebra P) : scalarRightPairVector P a ∈ closure (Set.range a.val) := …
```

### `TGLExt.V350ScalarRightGraphCore` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightGraphCore.lean)

**theorem** `TGLV350.Regular.originalFixedSetClosure` (proof elided · prova elidida)

```lean
private theorem originalFixedSetClosure {H A : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [AddCommGroup A] [Module ℂ A] [StarAddMonoid A] [StarModule ℂ A]
    (j : A →ₗ[ℂ] H) (D : Submodule ℂ H) (F : D →ₛₗ[starRingEnd ℂ] H)
    (hc : IsClosed (Set.range (fun x : D => ((x : H),F x))))
    (hj : ∀ a : A, ∃ hv : j a ∈ D, F ⟨j a,hv⟩ = j (star a))
    (hd : ∀ η : D, F η = (η : H) → (η : H) ≠ 0 →
      ∃ a : A, star a = a ∧ 0 < (inner ℂ (η : H) (j a)).re) :
    closure {x : H | ∃ a : A, star a = a ∧ j a = x} =
      {x : H | ∃ hx : x ∈ D, F ⟨x,hx⟩ = x} := …
```

**theorem** `TGLV350.Regular.originalGraphByDetection` (proof elided · prova elidida)

```lean
private theorem originalGraphByDetection {H A : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [AddCommGroup A] [Module ℂ A] [StarAddMonoid A] [StarModule ℂ A]
    (j : A →ₗ[ℂ] H) (D : Submodule ℂ H) (F : D →ₛₗ[starRingEnd ℂ] H)
    (hc : IsClosed (Set.range (fun x : D => ((x : H),F x))))
    (hj : ∀ a : A, ∃ hv : j a ∈ D, F ⟨j a,hv⟩ = j (star a))
    (hmaps : ∀ x : D, F x ∈ D)
    (hinv : ∀ x : D, F ⟨F x,hmaps x⟩ = (x : H))
    (hd : ∀ η : D, F η = (η : H) → (η : H) ≠ 0 →
      ∃ a : A, star a = a ∧ 0 < (inner ℂ (η : H) (j a)).re) :
    closure (Set.range (fun a : A => (j a,j (star a)))) =
      Set.range (fun x : D => ((x : H),F x)) := …
```

**theorem** `TGLV350.Regular.scalarRightSelfadjointVectors_closure` (proof elided · prova elidida)

> Density is in the real fixed space of the original maximal adjoint F.

```lean
theorem scalarRightSelfadjointVectors_closure (P : SiteProfile) :
    closure {x : ScalarGNSHilbert P | ∃ a : scalarPairedRightAlgebra P,
      star a = a ∧ scalarRightPairVector P a = x} =
      {x : ScalarGNSHilbert P | ∃ hx : x ∈ scalarTomitaAdjointDomain P,
        scalarTomitaAdjoint P ⟨x,hx⟩ = x} := …
```

**theorem** `TGLV350.Regular.scalarRightPairGraph_closure_eq_original` (proof elided · prova elidida)

> The closure is the graph of the already defined original F, not a new
> operator defined by the right algebra. All graph-core hypotheses are proved.

```lean
theorem scalarRightPairGraph_closure_eq_original (P : SiteProfile) :
    closure (scalarRightPairGraph P) = Set.range (fun y : scalarTomitaAdjointDomain P =>
      ((y : ScalarGNSHilbert P),scalarTomitaAdjoint P y)) := …
```

**theorem** `TGLV350.Regular.scalarRightPairGraph_original_subset_closure` (proof elided · prova elidida)

```lean
theorem scalarRightPairGraph_original_subset_closure (P : SiteProfile) :
    Set.range (fun y : scalarTomitaAdjointDomain P =>
      ((y : ScalarGNSHilbert P),scalarTomitaAdjoint P y)) ⊆ closure (scalarRightPairGraph P) := …
```

### `TGLExt.V350ScalarRightHilbertCore` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightHilbertCore.lean)

**theorem** `TGLV350.Regular.rightGraphClosedContain` (proof elided · prova elidida)

```lean
private theorem rightGraphClosedContain {H A : Type*} [TopologicalSpace H]
    (D : Set H) (F : D → H) (v w : A → H)
    (hc : IsClosed (Set.range (fun y : D => ((y : H),F y))))
    (hv : ∀ a, ∃ ha : v a ∈ D, F ⟨v a,ha⟩ = w a) :
    closure (Set.range (fun a => (v a,w a))) ⊆
      Set.range (fun y : D => ((y : H),F y)) := …
```

**theorem** `TGLV350.Regular.rightGraphNoVertical` (proof elided · prova elidida)

```lean
private theorem rightGraphNoVertical {H : Type*} [Zero H] [TopologicalSpace H]
    (D : Set H) (h0 : (0 : H) ∈ D) (F : D → H) (hF0 : F ⟨0,h0⟩ = 0)
    (G : Set (H × H)) (hG : closure G ⊆ Set.range (fun y : D => ((y : H),F y)))
    (z : H) (hz : (0,z) ∈ closure G) : z = 0 := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_product_bound` (proof elided · prova elidida)

> The vector norm is the GNS norm; the multiplier bound is its operator norm.

```lean
theorem scalarRightPairVector_product_bound (P : SiteProfile) (a b : scalarPairedRightAlgebra P) :
    ‖scalarRightPairVector P (a*b)‖ ≤ ‖a.val‖ * ‖scalarRightPairVector P b‖ := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_inner_product` (proof elided · prova elidida)

```lean
theorem scalarRightPairVector_inner_product (P : SiteProfile)
    (a b c : scalarPairedRightAlgebra P) :
    inner ℂ (scalarRightPairVector P (a*b)) (scalarRightPairVector P c) =
      inner ℂ (scalarRightPairVector P b) (scalarRightPairVector P (star a*c)) := …
```

**def** `TGLV350.Regular.scalarRightPairGraph`

> Only the graph of the involution on actual right-pair vectors.

```lean
def scalarRightPairGraph (P : SiteProfile) : Set (ScalarGNSHilbert P × ScalarGNSHilbert P) :=
  Set.range (fun a : scalarPairedRightAlgebra P =>
    (scalarRightPairVector P a,scalarRightPairVector P (star a)))
```

**theorem** `TGLV350.Regular.scalarRightPairGraph_closure_subset_original` (proof elided · prova elidida)

> Inclusion in the original maximal graph is proved; equality is not asserted.

```lean
theorem scalarRightPairGraph_closure_subset_original (P : SiteProfile) :
    closure (scalarRightPairGraph P) ⊆ Set.range (fun y : scalarTomitaAdjointDomain P =>
      ((y : ScalarGNSHilbert P),scalarTomitaAdjoint P y)) := …
```

**theorem** `TGLV350.Regular.scalarRightPairGraph_closable` (proof elided · prova elidida)

```lean
theorem scalarRightPairGraph_closable (P : SiteProfile) (z : ScalarGNSHilbert P)
    (hz : (0,z) ∈ closure (scalarRightPairGraph P)) : z = 0 := …
```

**def** `TGLV350.Regular.scalarRightPairApproximateUnit`

> Bounded approximate units from the already constructed commutant sandwiches.

```lean
def scalarRightPairApproximateUnit (P : SiteProfile) (h : ℝ) : scalarPairedRightAlgebra P :=
  if hh : 0 < h then
    ⟨scalarCommutantSandwich P 1 h,
      ⟨scalarCommutantSandwichPair P 1 (fun _ => Commute.one_left _) h hh⟩⟩
  else 0
```

**theorem** `TGLV350.Regular.scalarRightPairApproximateUnit_tendsto` (proof elided · prova elidida)

```lean
theorem scalarRightPairApproximateUnit_tendsto (P : SiteProfile) (x : ScalarGNSHilbert P) :
    Tendsto (fun h : ℝ => (scalarRightPairApproximateUnit P h).val x)
      (𝓝[>] 0) (𝓝 x) := …
```

**theorem** `TGLV350.Regular.scalarRightPairVector_products_dense` (proof elided · prova elidida)

> Products themselves are norm dense. This does not give a graph core for F.

```lean
theorem scalarRightPairVector_products_dense (P : SiteProfile) :
    Dense (Set.range (fun ab : scalarPairedRightAlgebra P × scalarPairedRightAlgebra P =>
      scalarRightPairVector P (ab.1*ab.2))) := …
```

### `TGLExt.V350ScalarRightMultiplicationGraph` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarRightMultiplicationGraph.lean)

**def** `TGLV350.Regular.scalarRightMultiplicationVector`

```lean
def scalarRightMultiplicationVector (P : SiteProfile) (η : ScalarGNSHilbert P) :
    scalarWeightLeftIdeal P →ₗ[ℂ] ScalarGNSHilbert P where
  toFun a := scalarGNSRepresentation P a.val η
  map_add' a b := by
    change scalarGNSRepresentation P (a.val+b.val) η = _
    rw [map_add]
    rfl
  map_smul' c a := by
    change scalarGNSRepresentation P (c • a.val) η = _
    rw [map_smul]
    rfl
```

**def** `TGLV350.Regular.scalarWeightPairProduct`

```lean
def scalarWeightPairProduct (P : SiteProfile) (a b : scalarWeightLeftIdeal P) :
    scalarWeightStarCore P :=
  ⟨star a.val * b.val,scalarWeightLeftIdeal_left_mul P (star a.val) b.val b.property,by
    change HasFiniteScalarSquare P (star (star a.val.val * b.val.val))
    rw [star_mul,star_star]
    exact HasFiniteScalarSquare.left_mul P (star b.val.val) a.val.val a.property⟩
```

**theorem** `TGLV350.Regular.scalarWeightPairProduct_star` (proof elided · prova elidida)

```lean
theorem scalarWeightPairProduct_star (P : SiteProfile) (a b : scalarWeightLeftIdeal P) :
    star (scalarWeightPairProduct P a b) = scalarWeightPairProduct P b a := …
```

**theorem** `TGLV350.Regular.scalarWeightPairProduct_embedding` (proof elided · prova elidida)

```lean
theorem scalarWeightPairProduct_embedding (P : SiteProfile) (a b : scalarWeightLeftIdeal P) :
    scalarWeightStarEmbedding P (scalarWeightPairProduct P a b) =
      scalarGNSRepresentation P (star a.val) (scalarWeightGNSEmbedding P b) := …
```

**theorem** `TGLV350.Regular.scalarRightMultiplicationVector_symmetric` (proof elided · prova elidida)

> A vector fixed by the original maximal adjoint makes right multiplication
> symmetric on the full scalar weight ideal.

```lean
theorem scalarRightMultiplicationVector_symmetric (P : SiteProfile)
    (η : scalarTomitaAdjointDomain P) (hη : scalarTomitaAdjoint P η = (η : ScalarGNSHilbert P))
    (a b : scalarWeightLeftIdeal P) :
    inner ℂ (scalarRightMultiplicationVector P η a) (scalarWeightGNSEmbedding P b) =
      inner ℂ (scalarWeightGNSEmbedding P a) (scalarRightMultiplicationVector P η b) := …
```

**def** `TGLV350.Regular.scalarRightMultiplicationGraph`

```lean
def scalarRightMultiplicationGraph (P : SiteProfile) (η : ScalarGNSHilbert P) :
    Submodule ℂ (WithLp 2 (ScalarGNSHilbert P × ScalarGNSHilbert P)) :=
  complexGraphClosure (scalarWeightGNSEmbedding P) (scalarRightMultiplicationVector P η)
```

**instance** `TGLV350.Regular.scalarRightMultiplicationGraph_complete`

```lean
instance scalarRightMultiplicationGraph_complete (P : SiteProfile) (η : ScalarGNSHilbert P) :
    CompleteSpace (scalarRightMultiplicationGraph P η) := complexGraphClosure_complete _ _
```

**theorem** `TGLV350.Regular.scalarRightMultiplicationGraph_invariant` (proof elided · prova elidida)

```lean
theorem scalarRightMultiplicationGraph_invariant (P : SiteProfile) (η : ScalarGNSHilbert P)
    (c : (regularCoreAlgebra P).toStarSubalgebra) :
    Invariant (hilbertPairDiagonal (scalarGNSRepresentation P c)) (scalarRightMultiplicationGraph P η) := …
```

**theorem** `TGLV350.Regular.scalarRightMultiplicationGraph_projection_commutes` (proof elided · prova elidida)

```lean
theorem scalarRightMultiplicationGraph_projection_commutes (P : SiteProfile) (η : ScalarGNSHilbert P)
    (c : (regularCoreAlgebra P).toStarSubalgebra)
    (x : WithLp 2 (ScalarGNSHilbert P × ScalarGNSHilbert P)) :
    (scalarRightMultiplicationGraph P η).starProjection
        (hilbertPairDiagonal (scalarGNSRepresentation P c) x) =
      hilbertPairDiagonal (scalarGNSRepresentation P c)
        ((scalarRightMultiplicationGraph P η).starProjection x) := …
```

**theorem** `TGLV350.Regular.scalarRightMultiplicationGraph_rotated_zero` (proof elided · prova elidida)

```lean
theorem scalarRightMultiplicationGraph_rotated_zero (P : SiteProfile)
    (η : scalarTomitaAdjointDomain P) (hη : scalarTomitaAdjoint P η = (η : ScalarGNSHilbert P))
    (a : scalarWeightLeftIdeal P) :
    (scalarRightMultiplicationGraph P η).starProjection
      (toLp 2 (scalarGNSRepresentation P a.val η,-scalarWeightGNSEmbedding P a)) = 0 := …
```

