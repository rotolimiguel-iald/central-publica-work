<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 53 of 138 · parte 53 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_052.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_054.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V350HilbertProjectionBlocks` · v357 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350HilbertProjectionBlocks.lean)

**theorem** `TGLV350.Regular.hilbertPairInl_adjoint_apply` (proof elided · prova elidida)

```lean
theorem hilbertPairInl_adjoint_apply (p : WithLp 2 (H × H)) :
    (hilbertPairInl (H := H)).adjoint p = (ofLp p).1 := …
```

**theorem** `TGLV350.Regular.hilbertPairInr_adjoint_apply` (proof elided · prova elidida)

```lean
theorem hilbertPairInr_adjoint_apply (p : WithLp 2 (H × H)) :
    (hilbertPairInr (H := H)).adjoint p = (ofLp p).2 := …
```

**def** `TGLV350.Regular.hilbertBlockA`

```lean
def hilbertBlockA (P : WithLp 2 (H × H) →L[ℂ] WithLp 2 (H × H)) : H →L[ℂ] H :=
  hilbertPairInl.adjoint.comp (P.comp hilbertPairInl)
```

**def** `TGLV350.Regular.hilbertBlockB`

```lean
def hilbertBlockB (P : WithLp 2 (H × H) →L[ℂ] WithLp 2 (H × H)) : H →L[ℂ] H :=
  hilbertPairInl.adjoint.comp (P.comp hilbertPairInr)
```

**def** `TGLV350.Regular.hilbertBlockD`

```lean
def hilbertBlockD (P : WithLp 2 (H × H) →L[ℂ] WithLp 2 (H × H)) : H →L[ℂ] H :=
  hilbertPairInr.adjoint.comp (P.comp hilbertPairInr)
```

**theorem** `TGLV350.Regular.hilbertBlockB_adjoint` (proof elided · prova elidida)

```lean
theorem hilbertBlockB_adjoint
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] :
    (hilbertBlockB S.starProjection).adjoint =
      hilbertPairInr.adjoint.comp (S.starProjection.comp hilbertPairInl) := …
```

**theorem** `TGLV350.Regular.hilbertPairDiagonal_inl` (proof elided · prova elidida)

```lean
theorem hilbertPairDiagonal_inl (T : H →L[ℂ] H) (v : H) :
    hilbertPairDiagonal T (hilbertPairInl v) = hilbertPairInl (T v) := …
```

**theorem** `TGLV350.Regular.hilbertPairDiagonal_inr` (proof elided · prova elidida)

```lean
theorem hilbertPairDiagonal_inr (T : H →L[ℂ] H) (v : H) :
    hilbertPairDiagonal T (hilbertPairInr v) = hilbertPairInr (T v) := …
```

**theorem** `TGLV350.Regular.hilbertBlockA_commutes` (proof elided · prova elidida)

```lean
theorem hilbertBlockA_commutes
    (P : WithLp 2 (H × H) →L[ℂ] WithLp 2 (H × H)) (T : H →L[ℂ] H)
    (hc : ∀ x, P (hilbertPairDiagonal T x) = hilbertPairDiagonal T (P x)) :
    Commute (hilbertBlockA P) T := …
```

**theorem** `TGLV350.Regular.hilbertBlockB_commutes` (proof elided · prova elidida)

```lean
theorem hilbertBlockB_commutes
    (P : WithLp 2 (H × H) →L[ℂ] WithLp 2 (H × H)) (T : H →L[ℂ] H)
    (hc : ∀ x, P (hilbertPairDiagonal T x) = hilbertPairDiagonal T (P x)) :
    Commute (hilbertBlockB P) T := …
```

**theorem** `TGLV350.Regular.hilbertBlockD_commutes` (proof elided · prova elidida)

```lean
theorem hilbertBlockD_commutes
    (P : WithLp 2 (H × H) →L[ℂ] WithLp 2 (H × H)) (T : H →L[ℂ] H)
    (hc : ∀ x, P (hilbertPairDiagonal T x) = hilbertPairDiagonal T (P x)) :
    Commute (hilbertBlockD P) T := …
```

**theorem** `TGLV350.Regular.hilbertBlockB_from_rotated` (proof elided · prova elidida)

```lean
theorem hilbertBlockB_from_rotated
    (P : WithLp 2 (H × H) →L[ℂ] WithLp 2 (H × H)) (x y : H)
    (hp : P (toLp 2 (y,-x)) = 0) : hilbertBlockB P x = hilbertBlockA P y := …
```

**theorem** `TGLV350.Regular.hilbertBlockBadjoint_from_fixed` (proof elided · prova elidida)

```lean
theorem hilbertBlockBadjoint_from_fixed
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (x y : H)
    (hp : S.starProjection (toLp 2 (x,y)) = toLp 2 (x,y)) :
    (hilbertBlockB S.starProjection).adjoint x = y - hilbertBlockD S.starProjection y := …
```

**def** `TGLV350.Regular.hilbertProjectionWitness`

```lean
def hilbertProjectionWitness
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (v : H) : H :=
  hilbertBlockA S.starProjection v + v - hilbertBlockD S.starProjection v
```

**theorem** `TGLV350.Regular.hilbertProjectionWitness_energy` (proof elided · prova elidida)

```lean
theorem hilbertProjectionWitness_energy
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (v : H) :
    (inner ℂ v (hilbertProjectionWitness S v)).re =
      ‖S.starProjection (hilbertPairInl v)‖^2 +
        ‖S.orthogonal.starProjection (hilbertPairInr v)‖^2 := …
```

**theorem** `TGLV350.Regular.complexGraph_projection_inl_ne_zero` (proof elided · prova elidida)

> Norm density of the first graph coordinate makes the positive witness
> strictly detect every nonzero vector; no boundedness of f is used.

```lean
theorem complexGraph_projection_inl_ne_zero (e f : E →ₗ[ℂ] H)
    (he : DenseRange e) (v : H) (hv : v ≠ 0) :
    (complexGraphClosure e f).starProjection (hilbertPairInl v) ≠ 0 := …
```

**theorem** `TGLV350.Regular.complexGraph_witness_positive` (proof elided · prova elidida)

```lean
theorem complexGraph_witness_positive (e f : E →ₗ[ℂ] H) (he : DenseRange e)
    (v : H) (hv : v ≠ 0) :
    0 < (inner ℂ v (hilbertProjectionWitness (complexGraphClosure e f) v)).re := …
```

### `TGLExt.V350HilbertProjectionOrder` · v357 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350HilbertProjectionOrder.lean)

**theorem** `TGLV350.Regular.hilbertBlockA_adjoint` (proof elided · prova elidida)

```lean
theorem hilbertBlockA_adjoint
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] :
    (hilbertBlockA S.starProjection).adjoint = hilbertBlockA S.starProjection := …
```

**theorem** `TGLV350.Regular.hilbertBlockD_adjoint` (proof elided · prova elidida)

```lean
theorem hilbertBlockD_adjoint
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] :
    (hilbertBlockD S.starProjection).adjoint = hilbertBlockD S.starProjection := …
```

**theorem** `TGLV350.Regular.hilbertBlockA_energy` (proof elided · prova elidida)

```lean
theorem hilbertBlockA_energy
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (v : H) :
    (inner ℂ v (hilbertBlockA S.starProjection v)).re =
      ‖S.starProjection (hilbertPairInl v)‖^2 := …
```

**theorem** `TGLV350.Regular.hilbertBlockA_nonneg` (proof elided · prova elidida)

```lean
theorem hilbertBlockA_nonneg
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] :
    0 ≤ hilbertBlockA S.starProjection := …
```

**theorem** `TGLV350.Regular.inlNormSq` (proof elided · prova elidida)

```lean
private theorem inlNormSq (v : H) : ‖hilbertPairInl v‖^2 = ‖v‖^2 := …
```

**theorem** `TGLV350.Regular.hilbertBlockA_le_one` (proof elided · prova elidida)

```lean
theorem hilbertBlockA_le_one
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] :
    hilbertBlockA S.starProjection ≤ 1 := …
```

**theorem** `TGLV350.Regular.pairDecompose` (proof elided · prova elidida)

```lean
private theorem pairDecompose (p : WithLp 2 (H × H)) :
    hilbertPairInl ((hilbertPairInl (H:=H)).adjoint p) +
      hilbertPairInr ((hilbertPairInr (H:=H)).adjoint p) = p := …
```

**theorem** `TGLV350.Regular.projectionInlDecompose` (proof elided · prova elidida)

```lean
private theorem projectionInlDecompose
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (v : H) :
    S.starProjection (hilbertPairInl v) =
      hilbertPairInl (hilbertBlockA S.starProjection v) +
        hilbertPairInr ((hilbertBlockB S.starProjection).adjoint v) := …
```

**theorem** `TGLV350.Regular.projectionInrDecompose` (proof elided · prova elidida)

```lean
private theorem projectionInrDecompose
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (v : H) :
    S.starProjection (hilbertPairInr v) =
      hilbertPairInl (hilbertBlockB S.starProjection v) +
        hilbertPairInr (hilbertBlockD S.starProjection v) := …
```

**theorem** `TGLV350.Regular.firstProjectionOnInserts` (proof elided · prova elidida)

```lean
private theorem firstProjectionOnInserts
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] (x y : H) :
    (hilbertPairInl (H:=H)).adjoint (S.starProjection (hilbertPairInl x + hilbertPairInr y)) =
      hilbertBlockA S.starProjection x + hilbertBlockB S.starProjection y := …
```

**theorem** `TGLV350.Regular.projectionFirstIdempotence` (proof elided · prova elidida)

```lean
private theorem projectionFirstIdempotence
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] :
    hilbertBlockA S.starProjection * hilbertBlockA S.starProjection +
      hilbertBlockB S.starProjection * star (hilbertBlockB S.starProjection) =
        hilbertBlockA S.starProjection := …
```

**theorem** `TGLV350.Regular.hilbertBlockB_mul_adjoint` (proof elided · prova elidida)

```lean
theorem hilbertBlockB_mul_adjoint
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] :
    hilbertBlockB S.starProjection * star (hilbertBlockB S.starProjection) =
      hilbertBlockA S.starProjection * (1-hilbertBlockA S.starProjection) := …
```

**theorem** `TGLV350.Regular.hilbertBlockB_mul_D` (proof elided · prova elidida)

```lean
theorem hilbertBlockB_mul_D
    (S : Submodule ℂ (WithLp 2 (H × H))) [CompleteSpace S] :
    hilbertBlockB S.starProjection * hilbertBlockD S.starProjection =
      (1-hilbertBlockA S.starProjection) * hilbertBlockB S.starProjection := …
```

**theorem** `TGLV350.Regular.complexGraph_blockA_injective` (proof elided · prova elidida)

```lean
theorem complexGraph_blockA_injective (e f : E →ₗ[ℂ] H) (he : DenseRange e) :
    Function.Injective (hilbertBlockA (complexGraphClosure e f).starProjection) := …
```

### `TGLExt.V350HomogeneousCommutantTransport` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350HomogeneousCommutantTransport.lean)

**theorem** `TGLV350.Regular.characterPhase_neg_modularPhase` (proof elided · prova elidida)

```lean
theorem characterPhase_neg_modularPhase (c x : ℝ) :
    characterPhase (-c) x = modularPhase x c := …
```

**theorem** `TGLV350.Regular.homogeneous_twistedCommutantLift` (proof elided · prova elidida)

```lean
theorem homogeneous_twistedCommutantLift (P : SiteProfile)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) (c : ℝ)
    (he : ∀ t : ℝ, modularConjugation P t D = modularPhase t c • D) :
    operatorFieldLift (twistedCommutantField P D) = characterMultiplier (-c) * fibre D := …
```

**theorem** `TGLV350.Regular.homogeneous_commutant_dual_intertwines` (proof elided · prova elidida)

> A homogeneous base commutant operator shifts the dual orbit. The sign
> follows from the actual character multiplier, not a KMS convention assumed.

```lean
theorem homogeneous_commutant_dual_intertwines (P : SiteProfile)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) (c : ℝ)
    (hD : D ∈ (theFactorObject P).commutant)
    (he : ∀ t : ℝ, modularConjugation P t D = modularPhase t c • D)
    (A : (regularCoreAlgebra P).toStarSubalgebra) (s : ℝ) :
    dualAmbient s A.val * fibre D = fibre D * dualAmbient (s-c) A.val := …
```

### `TGLExt.V350HomogeneousRightData` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350HomogeneousRightData.lean)

**structure** `TGLV350.Regular.HomogeneousRightData`

> Explicit data for one homogeneous right multiplier. The local instances
> below discharge these fields from the existing tower; KMS is not a field.

```lean
structure HomogeneousRightData (P : SiteProfile) where
  right : TowerHilbert P →L[ℂ] TowerHilbert P
  left : TowerHilbert P →L[ℂ] TowerHilbert P
  frequency : ℝ
  right_mem : right ∈ (theFactorObject P).commutant
  left_mem : left ∈ theFactorObject P
  homogeneous : ∀ t : ℝ, modularConjugation P t right = modularPhase t frequency • right
  vacuum : left (hOmega P) = right (hOmega P)
```

**theorem** `TGLV350.Regular.modularPhase_star_frequency` (proof elided · prova elidida)

```lean
theorem modularPhase_star_frequency (t c : ℝ) :
    star (modularPhase t c) = modularPhase t (-c) := …
```

**theorem** `TGLV350.Regular.homogeneous_base_adjoint` (proof elided · prova elidida)

```lean
theorem homogeneous_base_adjoint (P : SiteProfile)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) (c : ℝ)
    (he : ∀ t : ℝ, modularConjugation P t D = modularPhase t c • D) (t : ℝ) :
    modularConjugation P t (star D) = modularPhase t (-c) • star D := …
```

**def** `TGLV350.Regular.homogeneousRightAmbient`

```lean
def homogeneousRightAmbient {P : SiteProfile} (d : HomogeneousRightData P) :
    RegularHilbert (RegularHilbert (TowerHilbert P)) →L[ℂ]
      RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  fibre (fibre d.right) * shift d.frequency
```

**theorem** `TGLV350.Regular.homogeneousRightAmbient_adjoint` (proof elided · prova elidida)

```lean
theorem homogeneousRightAmbient_adjoint {P : SiteProfile}
    (d e : HomogeneousRightData P) (hR : e.right = star d.right)
    (hc : e.frequency = -d.frequency) :
    star (homogeneousRightAmbient d) = homogeneousRightAmbient e := …
```

**def** `TGLV350.Regular.matrixUnitRightData`

```lean
def matrixUnitRightData (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    HomogeneousRightData P where
  right := rTowerPi P (Matrix.single i j 1)
  left := towerPi P (Matrix.single i j 1)
  frequency := Real.log (localEigenvalue P N i j)
  right_mem := rTowerPi_mem_baseCommutant _
  left_mem := towerPi_mem_factor _
  homogeneous := fun t => rTowerPi_matrixUnit_homogeneous t N i j
  vacuum := by rw [towerPi_omega,rTowerPi_omega]
```

**def** `TGLV350.Regular.matrixUnitTwistedRightData`

```lean
def matrixUnitTwistedRightData (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    HomogeneousRightData P where
  right := star (rTowerPi P (Matrix.single i j 1))
  left := towerPi P (modTwist P (Matrix.single i j 1))
  frequency := -Real.log (localEigenvalue P N i j)
  right_mem := (theFactorObject P).commutant.toStarSubalgebra.star_mem'
    (rTowerPi_mem_baseCommutant _)
  left_mem := towerPi_mem_factor _
  homogeneous := homogeneous_base_adjoint P _ _ (fun t => rTowerPi_matrixUnit_homogeneous t N i j)
  vacuum := by
    rw [ContinuousLinearMap.star_eq_adjoint,← rTowerPi_star,towerPi_omega,rTowerPi_omega]
```

**theorem** `TGLV350.Regular.matrixUnitRightAmbient_adjoint` (proof elided · prova elidida)

```lean
theorem matrixUnitRightAmbient_adjoint (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    star (homogeneousRightAmbient (matrixUnitRightData P N i j)) =
      homogeneousRightAmbient (matrixUnitTwistedRightData P N i j) := …
```

### `TGLExt.V350HomogeneousRightSquareDomain` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350HomogeneousRightSquareDomain.lean)

**theorem** `TGLV350.Regular.scalarRightSquare_S_image` (proof elided · prova elidida)

```lean
theorem scalarRightSquare_S_image {P : SiteProfile}
    (d e : HomogeneousRightData P)
    (he : homogeneousRightCoreElement e = star (homogeneousRightCoreElement d))
    (x : scalarTomitaSquareDomain P) :
    scalarClosedTomita P (scalarRightClosedTomitaInput d (scalarTomitaSquareInput P x)) =
      scalarGNSRepresentation P (homogeneousRightCoreElement e)
        (scalarTomitaSquareAdjointInput P x : ScalarGNSHilbert P) := …
```

**theorem** `TGLV350.Regular.scalarRight_mem_squareDomain` (proof elided · prova elidida)

> Right multiplication preserves the actual composition domain, provided
> the algebraic adjoint has its own homogeneous right data.

```lean
theorem scalarRight_mem_squareDomain {P : SiteProfile}
    (d e : HomogeneousRightData P)
    (he : homogeneousRightCoreElement e = star (homogeneousRightCoreElement d))
    (x : scalarTomitaSquareDomain P) :
    homogeneousRightGNS d (x : ScalarGNSHilbert P) ∈ scalarTomitaSquareDomain P := …
```

**def** `TGLV350.Regular.scalarRightSquareInput`

```lean
def scalarRightSquareInput {P : SiteProfile}
    (d e : HomogeneousRightData P)
    (he : homogeneousRightCoreElement e = star (homogeneousRightCoreElement d))
    (x : scalarTomitaSquareDomain P) : scalarTomitaSquareDomain P :=
  ⟨homogeneousRightGNS d (x : ScalarGNSHilbert P),scalarRight_mem_squareDomain d e he x⟩
```

**theorem** `TGLV350.Regular.scalarTomitaSquare_right_intertwines` (proof elided · prova elidida)

> Equality for A=S†S on its complete domain, not only algebraic vectors.

```lean
theorem scalarTomitaSquare_right_intertwines {P : SiteProfile}
    (d e : HomogeneousRightData P)
    (he : homogeneousRightCoreElement e = star (homogeneousRightCoreElement d))
    (x : scalarTomitaSquareDomain P) :
    scalarTomitaSquare P (scalarRightSquareInput d e he x) =
      star (homogeneousRightGNS e) (scalarTomitaSquare P x) := …
```

### `TGLExt.V350L2BoundedStrongContinuity` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2BoundedStrongContinuity.lean)

> Strong continuity of uniformly bounded operator families after Lebesgue L²
> amplification. The argument uses finite-measure simple functions and uniform
> Lipschitz estimates. No operator-norm continuity of the parameter is assumed.
> These are continuity statements, not a claim of normality of a star homomorphism.

**theorem** `TGLV350.Regular.fibre_norm_le` (proof elided · prova elidida)

> The norm estimate used only for uniform control of the vector variable.

```lean
theorem fibre_norm_le (T : H →L[ℂ] H) : ‖fibre T‖ ≤ ‖T‖ := …
```

**theorem** `TGLV350.Regular.fibre_apply_norm_le` (proof elided · prova elidida)

```lean
theorem fibre_apply_norm_le (T : H →L[ℂ] H) (f : RegularHilbert H) :
    ‖fibre T f‖ ≤ ‖T‖ * ‖f‖ := …
```

**theorem** `TGLV350.Regular.fibre_lipschitz_of_norm_le` (proof elided · prova elidida)

> A nonnegative Lipschitz constant is available even when the supplied real
> bound C is negative and the indexing type is empty.

```lean
theorem fibre_lipschitz_of_norm_le (T : H →L[ℂ] H) (C : ℝ) (hT : ‖T‖ ≤ C) :
    LipschitzWith (⟨max C 0, le_max_right C 0⟩ : NNReal) (fibre T) := …
```

**theorem** `TGLV350.Regular.fibre_bounded_jointly_continuous` (proof elided · prova elidida)

> Joint continuity for a strongly continuous, uniformly bounded family.
> Z is any topological space; no separability or first-countability is required.

```lean
theorem fibre_bounded_jointly_continuous {Z : Type*} [TopologicalSpace Z]
    (T : Z → (H →L[ℂ] H)) (C : ℝ) (hbound : ∀ z, ‖T z‖ ≤ C)
    (hT : ∀ v : H, Continuous (fun z => T z v)) :
    Continuous (fun p : RegularHilbert H × Z => fibre (T p.2) p.1) := …
```

**theorem** `TGLV350.Regular.fibre_bounded_strongly_continuous` (proof elided · prova elidida)

```lean
theorem fibre_bounded_strongly_continuous {Z : Type*} [TopologicalSpace Z]
    (T : Z → (H →L[ℂ] H)) (C : ℝ) (hbound : ∀ z, ‖T z‖ ≤ C)
    (hT : ∀ v : H, Continuous (fun z => T z v)) (f : RegularHilbert H) :
    Continuous (fun z => fibre (T z) f) := …
```

**theorem** `TGLV350.Regular.fibre_tendsto_of_uniformly_bounded` (proof elided · prova elidida)

> A uniformly bounded strong operator limit is preserved for an arbitrary
> filter, hence also for nets. No topology on the indexing type is needed, and
> the limit operator S needs no separately assumed norm bound.

```lean
theorem fibre_tendsto_of_uniformly_bounded {ι : Type*} {l : Filter ι}
    (T : ι → (H →L[ℂ] H)) (S : H →L[ℂ] H) (C : ℝ)
    (hbound : ∀ i, ‖T i‖ ≤ C)
    (hT : ∀ v : H, Tendsto (fun i => T i v) l (𝓝 (S v)))
    (f : RegularHilbert H) :
    Tendsto (fun i => fibre (T i) f) l (𝓝 (fibre S f)) := …
```

### `TGLExt.V350L2CharacterMultiplier` · v357 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2CharacterMultiplier.lean)

> The continuous character multiplier on Lebesgue L²(ℝ,H).
> The conventions are D_s f(x) = exp(-i*s*x) • f(x) and S_t f(x) = f(x-t).
> This constructs the implementing unitaries for a future dual action; it does not
> construct a crossed product or a canonical trace.

**def** `TGLV350.Regular.characterPhase`

> The negative-sign real character, with no discrete topology on the parameter.

```lean
def characterPhase (s x : ℝ) : ℂ := Complex.exp (-Complex.I * (s : ℂ) * (x : ℂ))
```

**theorem** `TGLV350.Regular.characterPhase_norm` (proof elided · prova elidida)

```lean
theorem characterPhase_norm (s x : ℝ) : ‖characterPhase s x‖ = 1 := …
```

**theorem** `TGLV350.Regular.characterPhase_continuous` (proof elided · prova elidida)

```lean
theorem characterPhase_continuous (s : ℝ) : Continuous (characterPhase s) := …
```

**theorem** `TGLV350.Regular.characterPhase_parameter_continuous` (proof elided · prova elidida)

```lean
theorem characterPhase_parameter_continuous (x : ℝ) :
    Continuous (fun s : ℝ => characterPhase s x) := …
```

**theorem** `TGLV350.Regular.characterPhase_zero` (proof elided · prova elidida)

```lean
theorem characterPhase_zero (x : ℝ) : characterPhase 0 x = 1 := …
```

**theorem** `TGLV350.Regular.characterPhase_add` (proof elided · prova elidida)

```lean
theorem characterPhase_add (s t x : ℝ) :
    characterPhase s x * characterPhase t x = characterPhase (s+t) x := …
```

**theorem** `TGLV350.Regular.characterPhase_weyl` (proof elided · prova elidida)

```lean
theorem characterPhase_weyl (s t x : ℝ) :
    characterPhase s x * characterPhase (-s) (x-t) = characterPhase s t := …
```

**theorem** `TGLV350.Regular.characterMultiplier_memLp` (proof elided · prova elidida)

```lean
theorem characterMultiplier_memLp (s : ℝ) (f : RegularHilbert H) :
    MemLp (fun x : ℝ => characterPhase s x • f x) 2 volume := …
```

**def** `TGLV350.Regular.characterMultiplierLp`

> The product is formed in the a.e. quotient, after proving square integrability.

```lean
def characterMultiplierLp (s : ℝ) (f : RegularHilbert H) : RegularHilbert H :=
  (characterMultiplier_memLp s f).toLp (fun x : ℝ => characterPhase s x • f x)
```

**theorem** `TGLV350.Regular.characterMultiplierLp_ae` (proof elided · prova elidida)

```lean
theorem characterMultiplierLp_ae (s : ℝ) (f : RegularHilbert H) :
    characterMultiplierLp s f =ᵐ[volume] fun x : ℝ => characterPhase s x • f x := …
```

**theorem** `TGLV350.Regular.characterMultiplierLp_norm` (proof elided · prova elidida)

```lean
theorem characterMultiplierLp_norm (s : ℝ) (f : RegularHilbert H) :
    ‖characterMultiplierLp s f‖ = ‖f‖ := …
```

**def** `TGLV350.Regular.characterMultiplierIsometry`

```lean
def characterMultiplierIsometry (s : ℝ) : RegularHilbert H →ₗᵢ[ℂ] RegularHilbert H where
  toFun := characterMultiplierLp s
  map_add' f g := by
    apply Lp.ext
    filter_upwards [characterMultiplierLp_ae s (f+g),
      Lp.coeFn_add f g, characterMultiplierLp_ae s f, characterMultiplierLp_ae s g,
      Lp.coeFn_add (characterMultiplierLp s f) (characterMultiplierLp s g)]
      with x h1 h2 h3 h4 h5
    simp only [h1, h2, h5, h3, h4, Pi.add_apply, smul_add]
  map_smul' c f := by
    apply Lp.ext
    filter_upwards [characterMultiplierLp_ae s (c • f), Lp.coeFn_smul c f,
      characterMultiplierLp_ae s f, Lp.coeFn_smul c (characterMultiplierLp s f)]
      with x h1 h2 h3 h4
    simp only [h1, h2, h4, h3, Pi.smul_apply, RingHom.id_apply]
    exact smul_comm _ _ _
  norm_map' := characterMultiplierLp_norm s
```

**def** `TGLV350.Regular.characterMultiplier`

> D_s, as a bounded complex-linear operator on the actual Lebesgue L² space.

```lean
def characterMultiplier (s : ℝ) : RegularHilbert H →L[ℂ] RegularHilbert H :=
  (characterMultiplierIsometry s).toContinuousLinearMap
```

**theorem** `TGLV350.Regular.characterMultiplier_ae` (proof elided · prova elidida)

```lean
theorem characterMultiplier_ae (s : ℝ) (f : RegularHilbert H) :
    characterMultiplier s f =ᵐ[volume]
      fun x : ℝ => Complex.exp (-Complex.I * (s : ℂ) * (x : ℂ)) • f x := …
```

**theorem** `TGLV350.Regular.characterMultiplier_norm` (proof elided · prova elidida)

```lean
theorem characterMultiplier_norm (s : ℝ) (f : RegularHilbert H) :
    ‖characterMultiplier s f‖ = ‖f‖ := …
```

**theorem** `TGLV350.Regular.characterMultiplier_zero` (proof elided · prova elidida)

```lean
theorem characterMultiplier_zero : characterMultiplier (H := H) 0 = 1 := …
```

**theorem** `TGLV350.Regular.characterMultiplier_mul` (proof elided · prova elidida)

```lean
theorem characterMultiplier_mul (s t : ℝ) :
    characterMultiplier (H := H) s * characterMultiplier t = characterMultiplier (s+t) := …
```

**theorem** `TGLV350.Regular.characterMultiplier_inverse` (proof elided · prova elidida)

```lean
theorem characterMultiplier_inverse (s : ℝ) (f : RegularHilbert H) :
    characterMultiplier s (characterMultiplier (-s) f) = f := …
```

**theorem** `TGLV350.Regular.characterMultiplier_star` (proof elided · prova elidida)

```lean
theorem characterMultiplier_star (s : ℝ) :
    star (characterMultiplier (H := H) s) = characterMultiplier (-s) := …
```

**theorem** `TGLV350.Regular.characterMultiplier_unitary` (proof elided · prova elidida)

```lean
theorem characterMultiplier_unitary (s : ℝ) :
    star (characterMultiplier (H := H) s) * characterMultiplier s = 1 ∧
      characterMultiplier (H := H) s * star (characterMultiplier (H := H) s) = 1 := …
```

**theorem** `TGLV350.Regular.characterMultiplier_commutes_fibre` (proof elided · prova elidida)

```lean
theorem characterMultiplier_commutes_fibre (s : ℝ) (T : H →L[ℂ] H) :
    characterMultiplier s * fibre T = fibre T * characterMultiplier s := …
```

**theorem** `TGLV350.Regular.characterMultiplier_weyl` (proof elided · prova elidida)

> Weyl covariance with precisely the signs of D_s and shift_t specified above.

```lean
theorem characterMultiplier_weyl (s t : ℝ) :
    characterMultiplier (H := H) s * shift t * star (characterMultiplier (H := H) s) =
      Complex.exp (-Complex.I * (s : ℂ) * (t : ℂ)) • shift t := …
```

**theorem** `TGLV350.Regular.characterMultiplier_inner_continuous` (proof elided · prova elidida)

> Matrix coefficients against a fixed orbit vector are continuous by dominated
> convergence; the integrable majorant is exactly the square norm of f.

```lean
theorem characterMultiplier_inner_continuous (f : RegularHilbert H) (t : ℝ) :
    Continuous (fun s : ℝ => inner ℂ (characterMultiplier s f) (characterMultiplier t f)) := …
```

**theorem** `TGLV350.Regular.characterMultiplier_strongly_continuous` (proof elided · prova elidida)

> Strong continuity for each fixed L² vector, in the ordinary real topology.
> No continuity in the operator norm is assumed or claimed.

```lean
theorem characterMultiplier_strongly_continuous (f : RegularHilbert H) :
    Continuous (fun s : ℝ => characterMultiplier s f) := …
```

### `TGLExt.V350L2CutIntegral` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2CutIntegral.lean)

**theorem** `TGLV350.Regular.setIntegral_measurableCut` (proof elided · prova elidida)

```lean
theorem setIntegral_measurableCut (S T : Set ℝ) (hT : MeasurableSet T)
    (f : RegularHilbert H) :
    (∫ x in S, measurableCut T hT f x) = ∫ x in S ∩ T, f x := …
```

**theorem** `TGLV350.Regular.unitCut_integral_eq_read_cut` (proof elided · prova elidida)

```lean
theorem unitCut_integral_eq_read_cut (S : Set ℝ) (hS : MeasurableSet S)
    (f : RegularHilbert H) :
    (∫ x in S, unitCut f x) = testEmbeddingCLM.adjoint (measurableCut S hS f) := …
```

**theorem** `TGLV350.Regular.testEmbedding_adjoint_fibre` (proof elided · prova elidida)

```lean
theorem testEmbedding_adjoint_fibre (C : H →L[ℂ] H) (f : RegularHilbert H) :
    testEmbeddingCLM.adjoint (fibre C f) = C (testEmbeddingCLM.adjoint f) := …
```

**theorem** `TGLV350.Regular.fibre_commutes_measurableCut` (proof elided · prova elidida)

```lean
theorem fibre_commutes_measurableCut (C : H →L[ℂ] H)
    (S : Set ℝ) (hS : MeasurableSet S) :
    measurableCut S hS * fibre C = fibre C * measurableCut S hS := …
```

**theorem** `TGLV350.Regular.unitCut_mul_eq_zero_of_zero_read` (proof elided · prova elidida)

> A local operator with zero interval read vanishes on that interval.
> The proof uses all finite-set Bochner integrals, not point evaluation in L2.

```lean
theorem unitCut_mul_eq_zero_of_zero_read
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hcut : ∀ (S : Set ℝ) (hS : MeasurableSet S), measurableCut S hS * A = A * measurableCut S hS)
    (hread : ∀ f : RegularHilbert H, testEmbeddingCLM.adjoint (A f) = 0) :
    unitCut * A = 0 := …
```

### `TGLExt.V350L2GaussianProfile` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2GaussianProfile.lean)

**def** `TGLV350.Regular.gaussianProfile`

> A strictly positive auxiliary profile, with no physical scale parameter.

```lean
def gaussianProfile (s : ℝ) : ℝ := Real.exp (-(s ^ 2))
```

**theorem** `TGLV350.Regular.gaussianProfile_continuous` (proof elided · prova elidida)

```lean
theorem gaussianProfile_continuous : Continuous gaussianProfile := …
```

**theorem** `TGLV350.Regular.gaussianProfile_pos` (proof elided · prova elidida)

```lean
theorem gaussianProfile_pos (s : ℝ) : 0 < gaussianProfile s := …
```

**theorem** `TGLV350.Regular.gaussianProfile_le_one` (proof elided · prova elidida)

```lean
theorem gaussianProfile_le_one (s : ℝ) : gaussianProfile s ≤ 1 := …
```

**theorem** `TGLV350.Regular.gaussianProfile_memLp_vector` (proof elided · prova elidida)

```lean
theorem gaussianProfile_memLp_vector (v : H) :
    MemLp (fun s : ℝ => (gaussianProfile s : ℂ) • v) 2 volume := …
```

### `TGLExt.V350L2MeasurableCut` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2MeasurableCut.lean)

**def** `TGLV350.Regular.measurableCutLp`

```lean
def measurableCutLp (S : Set ℝ) (hS : MeasurableSet S) (f : RegularHilbert H) :
    RegularHilbert H := ((Lp.memLp f).indicator hS).toLp (S.indicator f)
```

**theorem** `TGLV350.Regular.measurableCutLp_ae` (proof elided · prova elidida)

```lean
theorem measurableCutLp_ae (S : Set ℝ) (hS : MeasurableSet S) (f : RegularHilbert H) :
    measurableCutLp S hS f =ᵐ[volume] S.indicator f := …
```

**def** `TGLV350.Regular.measurableCutLinear`

```lean
def measurableCutLinear (S : Set ℝ) (hS : MeasurableSet S) :
    RegularHilbert H →ₗ[ℂ] RegularHilbert H where …
```

**theorem** `TGLV350.Regular.measurableCutLp_norm_le` (proof elided · prova elidida)

```lean
theorem measurableCutLp_norm_le (S : Set ℝ) (hS : MeasurableSet S) (f : RegularHilbert H) :
    ‖measurableCutLp S hS f‖ ≤ ‖f‖ := …
```

**def** `TGLV350.Regular.measurableCut`

> Multiplication by a measurable indicator on the actual L2 quotient,
> constructed as a bounded complex-linear map. The set need not have finite measure.

```lean
def measurableCut (S : Set ℝ) (hS : MeasurableSet S) :
    RegularHilbert H →L[ℂ] RegularHilbert H :=
  (measurableCutLinear S hS).mkContinuous 1
    (fun f => by simpa [measurableCutLinear] using measurableCutLp_norm_le S hS f)
```

**theorem** `TGLV350.Regular.measurableCut_ae` (proof elided · prova elidida)

```lean
theorem measurableCut_ae (S : Set ℝ) (hS : MeasurableSet S) (f : RegularHilbert H) :
    measurableCut S hS f =ᵐ[volume] S.indicator f := …
```

**theorem** `TGLV350.Regular.measurableCut_inner` (proof elided · prova elidida)

```lean
theorem measurableCut_inner (S : Set ℝ) (hS : MeasurableSet S) (f g : RegularHilbert H) :
    inner ℂ f (measurableCut S hS g) = ∫ x : ℝ in S, inner ℂ (f x) (g x) := …
```

### `TGLExt.V350L2OperatorLift` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2OperatorLift.lean)

**abbrev** `TGLV350.Regular.RegularHilbert`

```lean
abbrev RegularHilbert (H : Type) [NormedAddCommGroup H] :=
  Lp H 2 (volume : Measure ℝ)
```

**def** `TGLV350.Regular.fibre`

> Constant-fibre representation on the actual Lebesgue L² space.

```lean
def fibre (T : H →L[ℂ] H) : RegularHilbert H →L[ℂ] RegularHilbert H :=
  T.compLpL 2 volume
```

**theorem** `TGLV350.Regular.fibre_ae` (proof elided · prova elidida)

```lean
theorem fibre_ae (T : H →L[ℂ] H) (f : RegularHilbert H) :
    fibre T f =ᵐ[volume] fun x : ℝ => T (f x) := …
```

**theorem** `TGLV350.Regular.fibre_one` (proof elided · prova elidida)

```lean
theorem fibre_one : fibre (1 : H →L[ℂ] H) = 1 := …
```

**theorem** `TGLV350.Regular.fibre_mul` (proof elided · prova elidida)

```lean
theorem fibre_mul (T S : H →L[ℂ] H) : fibre (T*S) = fibre T * fibre S := …
```

**theorem** `TGLV350.Regular.fibre_add` (proof elided · prova elidida)

```lean
theorem fibre_add (T S : H →L[ℂ] H) : fibre (T+S) = fibre T + fibre S := …
```

**theorem** `TGLV350.Regular.fibre_smul` (proof elided · prova elidida)

```lean
theorem fibre_smul (c : ℂ) (T : H →L[ℂ] H) : fibre (c • T) = c • fibre T := …
```

**theorem** `TGLV350.Regular.fibre_star` (proof elided · prova elidida)

```lean
theorem fibre_star (T : H →L[ℂ] H) : fibre (star T) = star (fibre T) := …
```

**def** `TGLV350.Regular.fibreRepresentation`

```lean
def fibreRepresentation : (H →L[ℂ] H) →⋆ₐ[ℂ] (RegularHilbert H →L[ℂ] RegularHilbert H) where
  toFun := fibre
  map_one' := fibre_one
  map_mul' := fibre_mul
  map_zero' := by
    apply ContinuousLinearMap.ext
    intro f
    apply Lp.ext
    filter_upwards [fibre_ae (0 : H →L[ℂ] H) f, Lp.coeFn_zero H 2 volume] with x hx hz
    simpa only [zero_apply, Pi.zero_apply, hz] using hx
  map_add' := fibre_add
  commutes' c := by
    change fibre (c • (1 : H →L[ℂ] H)) = c • (1 : RegularHilbert H →L[ℂ] RegularHilbert H)
    rw [fibre_smul, fibre_one]
  map_star' := fibre_star
```

**def** `TGLV350.Regular.testVector`

> A finite-measure test vector, not a nonintegrable constant function on ℝ.

```lean
def testVector (v : H) : RegularHilbert H :=
  indicatorConstLp 2 (measurableSet_Ioc (a := (0 : ℝ)) (b := 1)) (by simp) v
```

**theorem** `TGLV350.Regular.testVector_norm` (proof elided · prova elidida)

```lean
theorem testVector_norm (v : H) : ‖testVector v‖ = ‖v‖ := …
```

**theorem** `TGLV350.Regular.testVector_sub` (proof elided · prova elidida)

```lean
theorem testVector_sub (v w : H) : testVector (v-w) = testVector v - testVector w := …
```

**theorem** `TGLV350.Regular.testVector_injective` (proof elided · prova elidida)

```lean
theorem testVector_injective : Function.Injective (testVector : H → RegularHilbert H) := …
```

**theorem** `TGLV350.Regular.fibre_testVector` (proof elided · prova elidida)

```lean
theorem fibre_testVector (T : H →L[ℂ] H) (v : H) :
    fibre T (testVector v) = testVector (T v) := …
```

**theorem** `TGLV350.Regular.fibre_injective` (proof elided · prova elidida)

```lean
theorem fibre_injective : Function.Injective (fibre : (H →L[ℂ] H) → _) := …
```

### `TGLExt.V350L2Order` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2Order.lean)

**def** `TGLV350.Regular.testVectorIsometry`

```lean
def testVectorIsometry : H →ₗᵢ[ℂ] RegularHilbert H where
  toFun := testVector
  map_add' v w := by
    unfold testVector
    exact indicatorConstLp_add.symm
  map_smul' c v := by
    have h := fibre_testVector (c • (1 : H →L[ℂ] H)) v
    rw [fibre_smul, fibre_one] at h
    exact h.symm
  norm_map' := testVector_norm
```

**theorem** `TGLV350.Regular.testVector_inner` (proof elided · prova elidida)

```lean
theorem testVector_inner (v w : H) :
    inner ℂ (testVector v) (testVector w) = inner ℂ v w := …
```

**theorem** `TGLV350.Regular.fibre_nonneg` (proof elided · prova elidida)

```lean
theorem fibre_nonneg {A : H →L[ℂ] H} (hA : 0 ≤ A) : 0 ≤ fibre A := …
```

**theorem** `TGLV350.Regular.fibre_nonneg_iff` (proof elided · prova elidida)

```lean
theorem fibre_nonneg_iff (A : H →L[ℂ] H) : 0 ≤ fibre A ↔ 0 ≤ A := …
```

**theorem** `TGLV350.Regular.fibre_le_iff` (proof elided · prova elidida)

```lean
theorem fibre_le_iff (A B : H →L[ℂ] H) : fibre A ≤ fibre B ↔ A ≤ B := …
```

**theorem** `TGLV350.Regular.fibre_monotone` (proof elided · prova elidida)

```lean
theorem fibre_monotone : Monotone (fibre (H := H)) := …
```

**theorem** `TGLV350.Regular.isLUB_fibre_of_monotone_strong_limit` (proof elided · prova elidida)

> This intermediate lemma keeps strong convergence explicit; it is not yet
> the theorem that every increasing bounded positive net has such a limit.

```lean
theorem isLUB_fibre_of_monotone_strong_limit {ι : Type*} [Preorder ι]
    [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → (H →L[ℂ] H)) (A : H →L[ℂ] H) (C : ℝ)
    (hbound : ∀ i, ‖T i‖ ≤ C) (hmono : Monotone T)
    (hT : ∀ v, Tendsto (fun i => T i v) atTop (𝓝 (A v))) :
    IsLUB (Set.range (fun i => fibre (T i))) (fibre A) := …
```

**theorem** `TGLV350.Regular.fibre_preserves_positive_isLUB` (proof elided · prova elidida)

> Normality in order: every positive directed supremum is preserved.
> Strong convergence is constructed from positivity, monotonicity and the supremum;
> it is not an extra hypothesis.

```lean
theorem fibre_preserves_positive_isLUB {ι : Type*} [Preorder ι]
    [IsDirectedOrder ι] [Nonempty ι]
    (T : ι → (H →L[ℂ] H)) (B : H →L[ℂ] H)
    (hpos : ∀ i, 0 ≤ T i) (hmono : Monotone T)
    (hB : IsLUB (Set.range T) B) :
    IsLUB (Set.range (fun i => fibre (T i))) (fibre B) := …
```

### `TGLExt.V350L2PositiveMultiplier` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2PositiveMultiplier.lean)

**def** `TGLV350.Regular.realScalarField`

> A continuous real scalar contraction, acting in the same L² coordinate.

```lean
def realScalarField (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1) : StrongIntegral.Family (H := H) where
  op s := (g s : ℂ) • ContinuousLinearMap.id ℂ H
  continuous_apply v := (Complex.continuous_ofReal.comp hg).smul continuous_const
  bound := 1
  bound_nonneg := zero_le_one
  norm_bound s := ContinuousLinearMap.opNorm_le_bound _ zero_le_one (fun v => by
    change ‖(g s : ℂ) • v‖ ≤ 1 * ‖v‖
    simp only [norm_smul,
      Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (h0 s),one_mul]
    exact mul_le_of_le_one_left (norm_nonneg v) (h1 s))
```

**def** `TGLV350.Regular.realScalarMultiplier`

```lean
def realScalarMultiplier (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1) :
    RegularHilbert H →L[ℂ] RegularHilbert H :=
  operatorFieldLift (realScalarField g hg h0 h1)
```

**theorem** `TGLV350.Regular.realScalarMultiplier_ae` (proof elided · prova elidida)

```lean
theorem realScalarMultiplier_ae (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1) (f : RegularHilbert H) :
    realScalarMultiplier g hg h0 h1 f =ᵐ[volume] fun s => (g s : ℂ) • f s := …
```

**theorem** `TGLV350.Regular.realScalarMultiplier_norm_le` (proof elided · prova elidida)

```lean
theorem realScalarMultiplier_norm_le (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1) (f : RegularHilbert H) :
    ‖realScalarMultiplier g hg h0 h1 f‖ ≤ ‖f‖ := …
```

**theorem** `TGLV350.Regular.realScalarMultiplier_injective` (proof elided · prova elidida)

> Strict positivity gives injectivity of L² classes, without a bounded inverse.

```lean
theorem realScalarMultiplier_injective (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1) (hpos : ∀ s, 0 < g s) :
    Function.Injective (realScalarMultiplier (H := H) g hg h0 h1) := …
```

**theorem** `TGLV350.Regular.realScalarMultiplier_commutes_field` (proof elided · prova elidida)

```lean
theorem realScalarMultiplier_commutes_field (g : ℝ → ℝ) (hg : Continuous g)
    (h0 : ∀ s, 0 ≤ g s) (h1 : ∀ s, g s ≤ 1)
    (F : StrongIntegral.Family (H := H)) :
    realScalarMultiplier g hg h0 h1 * operatorFieldLift F =
      operatorFieldLift F * realScalarMultiplier g hg h0 h1 := …
```

### `TGLExt.V350L2StrongContinuity` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2StrongContinuity.lean)

**theorem** `TGLV350.Regular.fibre_isometry_norm` (proof elided · prova elidida)

```lean
theorem fibre_isometry_norm (U : H →ₗᵢ[ℂ] H) (f : RegularHilbert H) :
    ‖fibre U.toContinuousLinearMap f‖ = ‖f‖ := …
```

**def** `TGLV350.Regular.fibreIsometry`

```lean
def fibreIsometry (U : H →ₗᵢ[ℂ] H) : RegularHilbert H →ₗᵢ[ℂ] RegularHilbert H where
  toLinearMap := (fibre U.toContinuousLinearMap).toLinearMap
  norm_map' := fibre_isometry_norm U
```

**theorem** `TGLV350.Regular.fibre_indicatorConst` (proof elided · prova elidida)

```lean
theorem fibre_indicatorConst (T : H →L[ℂ] H) {s : Set ℝ}
    (hs : MeasurableSet s) (hfinite : volume s ≠ ⊤) (v : H) :
    fibre T (indicatorConstLp 2 hs hfinite v) = indicatorConstLp 2 hs hfinite (T v) := …
```

**theorem** `TGLV350.Regular.indicatorConst_continuous` (proof elided · prova elidida)

```lean
theorem indicatorConst_continuous {s : Set ℝ}
    (hs : MeasurableSet s) (hfinite : volume s ≠ ⊤) :
    Continuous (fun v : H => indicatorConstLp 2 hs hfinite v) := …
```

**theorem** `TGLV350.Regular.fibre_jointly_continuous` (proof elided · prova elidida)

> A uniformly isometric strongly continuous family lifts to Lebesgue L².
> The proof uses density of finite-measure simple functions; it assumes no operator-norm
> continuity and makes no compactness assumption on the time parameter.

```lean
theorem fibre_jointly_continuous {Z : Type} [TopologicalSpace Z]
    (U : Z → (H →ₗᵢ[ℂ] H)) (hU : ∀ v : H, Continuous (fun z => U z v)) :
    Continuous (fun z : RegularHilbert H × Z => fibre (U z.2).toContinuousLinearMap z.1) := …
```

**theorem** `TGLV350.Regular.fibre_strongly_continuous` (proof elided · prova elidida)

```lean
theorem fibre_strongly_continuous {Z : Type} [TopologicalSpace Z]
    (U : Z → (H →ₗᵢ[ℂ] H)) (hU : ∀ v : H, Continuous (fun z => U z v))
    (f : RegularHilbert H) : Continuous (fun z => fibre (U z).toContinuousLinearMap f) := …
```

### `TGLExt.V350L2Translation` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350L2Translation.lean)

**def** `TGLV350.Regular.shiftIsometry`

> Translation on Lebesgue L², with the convention (S_t f)(x)=f(x-t).

```lean
def shiftIsometry (t : ℝ) : RegularHilbert H →ₗᵢ[ℂ] RegularHilbert H :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun x : ℝ => x-t) (measurePreserving_sub_right volume t)
```

**def** `TGLV350.Regular.shift`

```lean
def shift (t : ℝ) : RegularHilbert H →L[ℂ] RegularHilbert H :=
  (shiftIsometry t).toContinuousLinearMap
```

**theorem** `TGLV350.Regular.shift_ae` (proof elided · prova elidida)

```lean
theorem shift_ae (t : ℝ) (f : RegularHilbert H) :
    shift t f =ᵐ[volume] fun x : ℝ => f (x-t) := …
```

**theorem** `TGLV350.Regular.shift_norm` (proof elided · prova elidida)

```lean
theorem shift_norm (t : ℝ) (f : RegularHilbert H) : ‖shift t f‖ = ‖f‖ := …
```

**theorem** `TGLV350.Regular.shift_zero` (proof elided · prova elidida)

```lean
theorem shift_zero : shift (H := H) 0 = 1 := …
```

**theorem** `TGLV350.Regular.shift_mul` (proof elided · prova elidida)

```lean
theorem shift_mul (s t : ℝ) : shift (H := H) s * shift t = shift (s+t) := …
```

**theorem** `TGLV350.Regular.shift_inverse` (proof elided · prova elidida)

```lean
theorem shift_inverse (t : ℝ) (f : RegularHilbert H) : shift t (shift (-t) f) = f := …
```

**theorem** `TGLV350.Regular.shift_star` (proof elided · prova elidida)

```lean
theorem shift_star (t : ℝ) : star (shift (H := H) t) = shift (-t) := …
```

**theorem** `TGLV350.Regular.shift_commutes_fibre` (proof elided · prova elidida)

```lean
theorem shift_commutes_fibre (t : ℝ) (T : H →L[ℂ] H) :
    shift t * fibre T = fibre T * shift t := …
```

**def** `TGLV350.Regular.shiftMap`

```lean
def shiftMap (t : ℝ) : ContinuousMap ℝ ℝ :=
  ⟨fun x => x-t, continuous_id.sub continuous_const⟩
```

**theorem** `TGLV350.Regular.shiftMap_continuous` (proof elided · prova elidida)

```lean
theorem shiftMap_continuous : Continuous shiftMap := …
```

**theorem** `TGLV350.Regular.shift_strongly_continuous` (proof elided · prova elidida)

> The topology here is the real topology, not a discrete surrogate for ℝ.

```lean
theorem shift_strongly_continuous (f : RegularHilbert H) :
    Continuous (fun t : ℝ => shift t f) := …
```

### `TGLExt.V350LevelExpectationStrongLimit` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350LevelExpectationStrongLimit.lean)

**theorem** `TGLV350.Regular.levelExpectation_strong_tendsto` (proof elided · prova elidida)

> The existing finite-level expectations approximate every factor operator
> strongly, with the same uniform bound at every level.

```lean
theorem levelExpectation_strong_tendsto (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P)
    (v : TowerHilbert P) :
    Tendsto (fun N => towerExpectation P N A v) atTop (𝓝 (A v)) := …
```

**def** `TGLV350.Regular.levelCoreApproximation`

```lean
def levelCoreApproximation (P : SiteProfile) (N : ℕ)
    (A : (theFactorObject P).toStarSubalgebra) : (regularCoreAlgebra P).toStarSubalgebra :=
  regularCoreEmbedding P ⟨towerExpectation P N A.val, expectation_mem_factor N A.val⟩
```

**theorem** `TGLV350.Regular.levelCoreApproximation_uniform_bound` (proof elided · prova elidida)

```lean
theorem levelCoreApproximation_uniform_bound (P : SiteProfile) (N : ℕ)
    (A : (theFactorObject P).toStarSubalgebra) :
    ‖(levelCoreApproximation P N A).val‖ ≤ 4 * ‖A.val‖ := …
```

**theorem** `TGLV350.Regular.levelCoreApproximation_strong_tendsto` (proof elided · prova elidida)

```lean
theorem levelCoreApproximation_strong_tendsto (P : SiteProfile)
    (A : (theFactorObject P).toStarSubalgebra) (v : RegularHilbert (TowerHilbert P)) :
    Tendsto (fun N => (levelCoreApproximation P N A).val v) atTop
      (𝓝 ((regularCoreEmbedding P A).val v)) := …
```

**theorem** `TGLV350.Regular.represented_levelExpectation_strong_tendsto` (proof elided · prova elidida)

> This limit is in the same completed scalar GNS representation as S, B and J.

```lean
theorem represented_levelExpectation_strong_tendsto (P : SiteProfile)
    (A : (theFactorObject P).toStarSubalgebra) (v : ScalarGNSHilbert P) :
    Tendsto (fun N => scalarGNSRepresentation P (levelCoreApproximation P N A) v) atTop
      (𝓝 (scalarGNSRepresentation P (regularCoreEmbedding P A) v)) := …
```

### `TGLExt.V350LevelExpectationUniformBound` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350LevelExpectationUniformBound.lean)

**def** `TGLV350.Regular.levelPositiveMap`

> The actual finite-level expectation, restricted to the factor where its
> positivity was constructed. This is not a centralizer expectation contract.

```lean
def levelPositiveMap (P : SiteProfile) (N : ℕ) :
    (theFactorObject P).toStarSubalgebra →ₚ[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) where
  toLinearMap := (expectationLinear P N).comp
    (theFactorObject P).toStarSubalgebra.subtype.toLinearMap
  monotone' := by
    intro a b hab
    have hp := expectation_positive N (b.val-a.val)
      ((theFactorObject P).sub_mem b.property a.property) (sub_nonneg.mpr hab)
    change 0 ≤ expectationLinear P N (b.val-a.val) at hp
    rw [map_sub] at hp
    exact sub_nonneg.mp hp
```

**theorem** `TGLV350.Regular.levelPositiveMap_one` (proof elided · prova elidida)

```lean
theorem levelPositiveMap_one (P : SiteProfile) (N : ℕ) : levelPositiveMap P N 1 = 1 := …
```

**theorem** `TGLV350.Regular.positive_unital_four_norm_bound` (proof elided · prova elidida)

> An explicit bound depending only on f(1), not a separately chosen bound
> for each positive map. Four is sufficient for bounded strong transport.

```lean
theorem positive_unital_four_norm_bound {A B : Type*}
    [CStarAlgebra A] [CStarAlgebra B] [PartialOrder A] [PartialOrder B]
    [StarOrderedRing A] [StarOrderedRing B]
    (f : A →ₚ[ℂ] B) (h1 : f 1 = 1) (x : A) : ‖f x‖ ≤ 4 * ‖x‖ := …
```

**theorem** `TGLV350.Regular.vonNeumann_norm_closed` (proof elided · prova elidida)

```lean
theorem vonNeumann_norm_closed {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (M : VonNeumannAlgebra H) :
    IsClosed (M : Set (H →L[ℂ] H)) := …
```

**theorem** `TGLV350.Regular.vonNeumann_starOrdered` (proof elided · prova elidida)

> The inherited operator order is the star order: the square root of a
> positive element remains in the same norm-closed algebra.

```lean
theorem vonNeumann_starOrdered {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (M : VonNeumannAlgebra H) :
    StarOrderedRing M.toStarSubalgebra := …
```

**theorem** `TGLV350.Regular.levelExpectation_uniform_norm_bound` (proof elided · prova elidida)

```lean
theorem levelExpectation_uniform_norm_bound (P : SiteProfile) (N : ℕ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    ‖towerExpectation P N A‖ ≤ 4 * ‖A‖ := …
```

### `TGLExt.V350LocalBasePolarCommutation` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350LocalBasePolarCommutation.lean)

**theorem** `TGLV350.Regular.antiunitaryConjugate_add` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_add {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (U : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (T V : H →L[ℂ] H) :
    antiunitaryConjugate U (T+V) = antiunitaryConjugate U T + antiunitaryConjugate U V := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_smul` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_smul {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (U : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (c : ℂ) (T : H →L[ℂ] H) :
    antiunitaryConjugate U (c • T) = star c • antiunitaryConjugate U T := …
```

**def** `TGLV350.Regular.localBaseCore`

```lean
def localBaseCore (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ →ₗ[ℂ] (regularCoreAlgebra P).toStarSubalgebra where
  toFun a := regularCoreEmbedding P ⟨towerPi P a,towerPi_mem_factor a⟩
  map_add' a b := by
    apply Subtype.ext
    change fibre (towerPi P (a+b)) = fibre (towerPi P a) + fibre (towerPi P b)
    rw [towerPi_add,fibre_add]
  map_smul' c a := by
    apply Subtype.ext
    change fibre (towerPi P (c • a)) = c • fibre (towerPi P a)
    rw [towerPi_smul,fibre_smul]
```

**theorem** `TGLV350.Regular.matrix_linear_polar_commutes` (proof elided · prova elidida)

```lean
theorem matrix_linear_polar_commutes {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] {m n : Type*}
    [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (U : H ≃ₛₗᵢ[starRingEnd ℂ] H) (F : Matrix m n ℂ →ₗ[ℂ] (H →L[ℂ] H))
    (B : H →L[ℂ] H)
    (hunit : ∀ i j, Commute (antiunitaryConjugate U (F (Matrix.single i j 1))) B)
    (a : Matrix m n ℂ) : Commute (antiunitaryConjugate U (F a)) B := …
```

**theorem** `TGLV350.Regular.localBase_polar_commutes` (proof elided · prova elidida)

> The same polar conjugation now commutes with all represented elements
> for every matrix at every finite level, including arbitrary complex coefficients.

```lean
theorem localBase_polar_commutes (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (B : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute (antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P (localBaseCore P N a))) (scalarGNSRepresentation P B) := …
```

### `TGLExt.V350LocalRightModularTransport` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350LocalRightModularTransport.lean)

**theorem** `TGLV350.Regular.baseCommutant_eq_of_vacuum` (proof elided · prova elidida)

```lean
theorem baseCommutant_eq_of_vacuum
    (D E : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hD : D ∈ (theFactorObject P).commutant)
    (hE : E ∈ (theFactorObject P).commutant)
    (h : D (hOmega P) = E (hOmega P)) : D = E := …
```

**theorem** `TGLV350.Regular.rTowerPi_mem_baseCommutant` (proof elided · prova elidida)

```lean
theorem rTowerPi_mem_baseCommutant {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    rTowerPi P y ∈ (theFactorObject P).commutant := …
```

**theorem** `TGLV350.Regular.rTowerPi_parameter_smul` (proof elided · prova elidida)

```lean
theorem rTowerPi_parameter_smul {N : ℕ} (c : ℂ)
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    rTowerPi P (c • y) = c • rTowerPi P y := …
```

**theorem** `TGLV350.Regular.modularConjugation_rTowerPi` (proof elided · prova elidida)

```lean
theorem modularConjugation_rTowerPi (t : ℝ) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    modularConjugation P t (rTowerPi P y) = rTowerPi P (flowLevel P t N y) := …
```

**theorem** `TGLV350.Regular.rTowerPi_matrixUnit_homogeneous` (proof elided · prova elidida)

```lean
theorem rTowerPi_matrixUnit_homogeneous (t : ℝ) (N : ℕ) (i j : chainIdx N) :
    modularConjugation P t (rTowerPi P (Matrix.single i j 1)) =
      modularPhase t (Real.log (localEigenvalue P N i j)) • rTowerPi P (Matrix.single i j 1) := …
```

### `TGLExt.V350MatrixUnitPolarCommutation` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350MatrixUnitPolarCommutation.lean)

**theorem** `TGLV350.Regular.homogeneousRightGNS_commutes_left` (proof elided · prova elidida)

> Every constructed homogeneous right multiplier commutes with the full
> represented left algebra, by associativity on nν followed by density.

```lean
theorem homogeneousRightGNS_commutes_left {P : SiteProfile} (d : HomogeneousRightData P)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute (homogeneousRightGNS d) (scalarGNSRepresentation P B) := …
```

**theorem** `TGLV350.Regular.matrixUnit_polar_conjugate_generator` (proof elided · prova elidida)

```lean
theorem matrixUnit_polar_conjugate_generator (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P (homogeneousRightCoreElement (matrixUnitRightData P N i j))) =
    (Real.sqrt (localEigenvalue P N j i) : ℂ) • homogeneousRightGNS (matrixUnitRightData P N j i) := …
```

**theorem** `TGLV350.Regular.matrixUnit_polar_generator_commutes` (proof elided · prova elidida)

> This covers each local base matrix unit, not yet the entire bicommutant.

```lean
theorem matrixUnit_polar_generator_commutes (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute (antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P (homogeneousRightCoreElement (matrixUnitRightData P N i j))))
        (scalarGNSRepresentation P B) := …
```

### `TGLExt.V350MatrixUnitPolarTransport` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350MatrixUnitPolarTransport.lean)

**theorem** `TGLV350.Regular.antiunitary_ofReal_smul` (proof elided · prova elidida)

```lean
theorem antiunitary_ofReal_smul {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (U : H ≃ₛₗᵢ[starRingEnd ℂ] H) (r : ℝ) (x : H) :
    U ((r : ℂ) • x) = (r : ℂ) • U x := …
```

**theorem** `TGLV350.Regular.matrixUnit_polar_right_weighted` (proof elided · prova elidida)

> The actual J of S exchanges a homogeneous right matrix unit with its
> weighted left adjoint. Equality is extended from the dense image of B.

```lean
theorem matrixUnit_polar_right_weighted (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (z : ScalarGNSHilbert P) :
    (Real.sqrt (localEigenvalue P N i j) : ℂ) •
      scalarTomitaPolarFactor P (homogeneousRightGNS (matrixUnitRightData P N i j) z) =
    scalarGNSRepresentation P (star (homogeneousRightCoreElement (matrixUnitRightData P N i j)))
      (scalarTomitaPolarFactor P z) := …
```

**theorem** `TGLV350.Regular.matrixUnit_polar_left_weighted` (proof elided · prova elidida)

```lean
theorem matrixUnit_polar_left_weighted (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (z : ScalarGNSHilbert P) :
    scalarTomitaPolarFactor P
      (scalarGNSRepresentation P (star (homogeneousRightCoreElement (matrixUnitRightData P N i j))) z) =
    (Real.sqrt (localEigenvalue P N i j) : ℂ) •
      homogeneousRightGNS (matrixUnitRightData P N i j) (scalarTomitaPolarFactor P z) := …
```

**theorem** `TGLV350.Regular.matrixUnit_polar_conjugate_left` (proof elided · prova elidida)

```lean
theorem matrixUnit_polar_conjugate_left (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P (star (homogeneousRightCoreElement (matrixUnitRightData P N i j)))) =
    (Real.sqrt (localEigenvalue P N i j) : ℂ) • homogeneousRightGNS (matrixUnitRightData P N i j) := …
```

### `TGLExt.V350MatrixUnitResolventScaling` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350MatrixUnitResolventScaling.lean)

**theorem** `TGLV350.Regular.matrixUnit_resolvent_denominator_identity` (proof elided · prova elidida)

> The full-domain relation for A=S†S gives T R D=R T,
> where T=(I+A)⁻¹ and D=rI+(1-r)T.

```lean
theorem matrixUnit_resolvent_denominator_identity (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) :
    scalarTomitaResolvent P * homogeneousRightGNS (matrixUnitRightData P N i j) *
      scaledResolventDenominator (scalarTomitaResolvent P) (localEigenvalue P N i j) =
    homogeneousRightGNS (matrixUnitRightData P N i j) * scalarTomitaResolvent P := …
```

**theorem** `TGLV350.Regular.matrixUnit_resolvent_right_scaling` (proof elided · prova elidida)

```lean
theorem matrixUnit_resolvent_right_scaling (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) :
    scalarTomitaResolvent P * homogeneousRightGNS (matrixUnitRightData P N i j) =
      homogeneousRightGNS (matrixUnitRightData P N i j) *
        scaledPositiveResolvent (scalarTomitaResolvent P) (localEigenvalue P N i j) := …
```

### `TGLExt.V350MatrixUnitRightSquare` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350MatrixUnitRightSquare.lean)

**theorem** `TGLV350.Regular.localEigenvalue_reverse_log` (proof elided · prova elidida)

```lean
theorem localEigenvalue_reverse_log (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    -Real.log (localEigenvalue P N j i) = Real.log (localEigenvalue P N i j) := …
```

**theorem** `TGLV350.Regular.modTwist_matrixUnit_reverse` (proof elided · prova elidida)

```lean
theorem modTwist_matrixUnit_reverse (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    modTwist P (Matrix.single j i 1) =
      (localEigenvalue P N i j : ℂ) • Matrix.single i j 1 := …
```

**theorem** `TGLV350.Regular.homogeneousRightGNS_smul_data` (proof elided · prova elidida)

```lean
theorem homogeneousRightGNS_smul_data {P : SiteProfile}
    (d e : HomogeneousRightData P) (c : ℂ)
    (hR : e.right = c • d.right) (hc : e.frequency = d.frequency) :
    homogeneousRightGNS e = c • homogeneousRightGNS d := …
```

**theorem** `TGLV350.Regular.matrixUnitTwistedRightGNS_reverse` (proof elided · prova elidida)

```lean
theorem matrixUnitTwistedRightGNS_reverse (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    homogeneousRightGNS (matrixUnitTwistedRightData P N j i) =
      (localEigenvalue P N i j : ℂ) • homogeneousRightGNS (matrixUnitRightData P N i j) := …
```

**theorem** `TGLV350.Regular.matrixUnitRightGNS_star_reverse` (proof elided · prova elidida)

```lean
theorem matrixUnitRightGNS_star_reverse (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    star (homogeneousRightGNS (matrixUnitRightData P N j i)) =
      (localEigenvalue P N i j : ℂ) • homogeneousRightGNS (matrixUnitRightData P N i j) := …
```

**theorem** `TGLV350.Regular.matrixUnit_rightCore_star` (proof elided · prova elidida)

```lean
theorem matrixUnit_rightCore_star (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    homogeneousRightCoreElement (matrixUnitRightData P N j i) =
      star (homogeneousRightCoreElement (matrixUnitRightData P N i j)) := …
```

**theorem** `TGLV350.Regular.matrixUnitRight_mem_squareDomain` (proof elided · prova elidida)

```lean
theorem matrixUnitRight_mem_squareDomain (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (x : scalarTomitaSquareDomain P) :
    homogeneousRightGNS (matrixUnitRightData P N i j) (x : ScalarGNSHilbert P) ∈
      scalarTomitaSquareDomain P := …
```

**def** `TGLV350.Regular.matrixUnitRightSquareInput`

```lean
def matrixUnitRightSquareInput (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (x : scalarTomitaSquareDomain P) : scalarTomitaSquareDomain P :=
  scalarRightSquareInput _ _ (matrixUnit_rightCore_star P N i j) x
```

**theorem** `TGLV350.Regular.matrixUnit_TomitaSquare_right_scaling` (proof elided · prova elidida)

> A R_y = (w_i/w_j) R_y A for the actual A=S†S, on every vector in D(A).
> This is a local right-multiplier relation, not yet an identification of A^it.

```lean
theorem matrixUnit_TomitaSquare_right_scaling (P : SiteProfile) (N : ℕ) (i j : chainIdx N)
    (x : scalarTomitaSquareDomain P) :
    scalarTomitaSquare P (matrixUnitRightSquareInput P N i j x) =
      (localEigenvalue P N i j : ℂ) •
        homogeneousRightGNS (matrixUnitRightData P N i j) (scalarTomitaSquare P x) := …
```

### `TGLExt.V350MatrixUnitRootScaling` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350MatrixUnitRootScaling.lean)

**theorem** `TGLV350.Regular.matrixUnit_positiveRoot_graph_scaling` (proof elided · prova elidida)

```lean
theorem matrixUnit_positiveRoot_graph_scaling (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) (x : (scalarTomitaPositiveRoot P).domain) :
    (homogeneousRightGNS (matrixUnitRightData P N i j) (x : ScalarGNSHilbert P),
      (Real.sqrt (localEigenvalue P N i j) : ℂ) •
        homogeneousRightGNS (matrixUnitRightData P N i j) (scalarTomitaPositiveRoot P x)) ∈
      (scalarTomitaPositiveRoot P).graph := …
```

**theorem** `TGLV350.Regular.matrixUnit_mem_rootDomain` (proof elided · prova elidida)

```lean
theorem matrixUnit_mem_rootDomain (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) (x : (scalarTomitaPositiveRoot P).domain) :
    homogeneousRightGNS (matrixUnitRightData P N i j) (x : ScalarGNSHilbert P) ∈
      (scalarTomitaPositiveRoot P).domain := …
```

**def** `TGLV350.Regular.matrixUnitRightRootInput`

```lean
def matrixUnitRightRootInput (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) (x : (scalarTomitaPositiveRoot P).domain) : (scalarTomitaPositiveRoot P).domain :=
  ⟨homogeneousRightGNS (matrixUnitRightData P N i j) (x : ScalarGNSHilbert P),
    matrixUnit_mem_rootDomain P N i j x⟩
```

**theorem** `TGLV350.Regular.matrixUnit_positiveRoot_right_scaling` (proof elided · prova elidida)

> The scaled relation holds on EVERY vector of the actual root domain.
> No spectral ansatz or separate Hilbert realization replaces this B.

```lean
theorem matrixUnit_positiveRoot_right_scaling (P : SiteProfile) (N : ℕ)
    (i j : chainIdx N) (x : (scalarTomitaPositiveRoot P).domain) :
    scalarTomitaPositiveRoot P (matrixUnitRightRootInput P N i j x) =
      (Real.sqrt (localEigenvalue P N i j) : ℂ) •
        homogeneousRightGNS (matrixUnitRightData P N i j) (scalarTomitaPositiveRoot P x) := …
```

### `TGLExt.V350ModularCertificate` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ModularCertificate.lean)

**def** `TGLExt.qgConverse_JMJ_contains_commutant`

> An inhabitant of the precise converse contract, with no commutation premise.

```lean
def qgConverse_JMJ_contains_commutant (P : SiteProfile) : ConverseClauseContract P where
  inclusion := right_commutant_subset_left_bicommutant P
```

**def** `TGLExt.qgFrontier_modularRealization`

> The original tower conjugation now satisfies both directions of duality.

```lean
def qgFrontier_modularRealization : ModularRealizationCertificate := by
  have hc := (contract_iff_the_eighth_clause mixProfile).mp
    ⟨qgConverse_JMJ_contains_commutant mixProfile⟩
  have h := certificate_modulo_commutation hc
  refine {
    J := towerJ mixProfile
    add := h.1
    conj_smul := h.2.1
    isometric := h.2.2.1
    involutive := h.2.2.2.1
    fixes_vacuum := h.2.2.2.2.1
    maps_factor_to_commutant := ?_
    onto_commutant := ?_
  }
  · intro T hT
    refine ⟨conjByJ mixProfile T, h.2.2.2.2.2.1 ⟨T, hT, rfl⟩, ?_⟩
    intro v
    rfl
  · intro S hS
    obtain ⟨T, hT, he⟩ := h.2.2.2.2.2.2 hS
    refine ⟨T, hT, ?_⟩
    intro v
    change conjByJ mixProfile T v = S v
    rw [he]
```

**def** `TGLExt.qgPrice_towerActIII_inhabitantConstructed`

> The Act III debt consumes the same closed certificate; no second model is introduced.

```lean
def qgPrice_towerActIII_inhabitantConstructed : ModularRealizationCertificate :=
  qgFrontier_modularRealization
```

**def** `TGLExt.checkedV350ModularRealization`

> Type-checking bridge consumed by the extended gate.

```lean
def checkedV350ModularRealization : ModularRealizationCertificate :=
  qgFrontier_modularRealization
```

### `TGLExt.V350OperatorFieldAlgebra` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350OperatorFieldAlgebra.lean)

**theorem** `TGLV350.Regular.operatorFieldLift_constant` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_constant (F : StrongIntegral.Family (H := H))
    (T : H →L[ℂ] H) (h : ∀ x, F.op x = T) :
    operatorFieldLift F = fibre T := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_add` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_add (F G K : StrongIntegral.Family (H := H))
    (h : ∀ x, K.op x = F.op x + G.op x) :
    operatorFieldLift K = operatorFieldLift F + operatorFieldLift G := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_mul` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_mul (F G K : StrongIntegral.Family (H := H))
    (h : ∀ x, K.op x = F.op x * G.op x) :
    operatorFieldLift K = operatorFieldLift F * operatorFieldLift G := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_smul` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_smul (F G : StrongIntegral.Family (H := H)) (c : ℂ)
    (h : ∀ x, G.op x = c • F.op x) :
    operatorFieldLift G = c • operatorFieldLift F := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_star` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_star (F G : StrongIntegral.Family (H := H))
    (h : ∀ x, G.op x = star (F.op x)) :
    operatorFieldLift G = star (operatorFieldLift F) := …
```

### `TGLExt.V350OperatorFieldFaithfulness` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350OperatorFieldFaithfulness.lean)

**theorem** `TGLV350.Regular.continuous_operator_action_eq_of_L2_tests` (proof elided · prova elidida)

> L2 action determines a strongly continuous operator field pointwise.
> For each fixed vector only countably many interval tests are combined ae.

```lean
theorem continuous_operator_action_eq_of_L2_tests
    (F G : ℝ → (H →L[ℂ] H))
    (hF : ∀ v : H, Continuous (fun x : ℝ => F x v))
    (hG : ∀ v : H, Continuous (fun x : ℝ => G x v))
    (htests : ∀ f : RegularHilbert H, (fun x : ℝ => F x (f x)) =ᵐ[volume]
      (fun x : ℝ => G x (f x))) : ∀ x : ℝ, F x = G x := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_faithful` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_faithful (F G : StrongIntegral.Family (H := H))
    (he : operatorFieldLift F = operatorFieldLift G) : ∀ x : ℝ, F.op x = G.op x := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_commutation_reflects` (proof elided · prova elidida)

> Commutation of a continuous field lift with a constant amplification
> reflects pointwise commutation on the original Hilbert space.

```lean
theorem operatorFieldLift_commutation_reflects (F : StrongIntegral.Family (H := H))
    (C : H →L[ℂ] H)
    (he : operatorFieldLift F * fibre C = fibre C * operatorFieldLift F) :
    ∀ x : ℝ, F.op x * C = C * F.op x := …
```

### `TGLExt.V350PartialOperatorSquare` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PartialOperatorSquare.lean)

**def** `TGLV350.Regular.partialOperatorSquare`

> Genuine successive domain, reusing the existing generic partialSquareDomain.

```lean
def partialOperatorSquare (T : H →ₗ.[ℂ] H) : H →ₗ.[ℂ] H where
  domain := partialSquareDomain T
  toFun := T.toFun.comp
    ((T.toFun.comp (Submodule.inclusion
      (show partialSquareDomain T ≤ T.domain from fun _ hf => hf.choose))).codRestrict
      T.domain (fun x => x.property.choose_spec))
```

**theorem** `TGLV350.Regular.partialOperatorSquare_domain_iff` (proof elided · prova elidida)

```lean
theorem partialOperatorSquare_domain_iff (T : H →ₗ.[ℂ] H) (x : H) :
    x ∈ (partialOperatorSquare T).domain ↔
      ∃ hx : x ∈ T.domain, T ⟨x,hx⟩ ∈ T.domain := …
```

**theorem** `TGLV350.Regular.partialOperatorSquare_graph_iff` (proof elided · prova elidida)

```lean
theorem partialOperatorSquare_graph_iff (T : H →ₗ.[ℂ] H) (x z : H) :
    (x,z) ∈ (partialOperatorSquare T).graph ↔
      ∃ y : H, (x,y) ∈ T.graph ∧ (y,z) ∈ T.graph := …
```

**theorem** `TGLV350.Regular.boundedGraph_square_eq_resolvent` (proof elided · prova elidida)

> Squaring a bounded-pair graph yields the resolvent graph, with equality
> of the full successive domain. No domain invariance is assumed.

```lean
theorem boundedGraph_square_eq_resolvent
    (A B R : H →L[ℂ] H) (hiA : Function.Injective A) (hiR : Function.Injective R)
    (hc : A*B = B*A) (hA : A*A = R) (hB : B*B = 1-R) :
    partialOperatorSquare (boundedGraphOperator A B hiA) = resolventGraphOperator R hiR := …
```

### `TGLExt.V350PartialPositiveResolvent` · v357 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PartialPositiveResolvent.lean)

**theorem** `TGLV350.Regular.partialPositiveResolvent_coercive` (proof elided · prova elidida)

```lean
theorem partialPositiveResolvent_coercive (x : T.domain) :
    ‖(x : H)‖ ≤ ‖(x : H)+T x‖ := …
```

**def** `TGLV350.Regular.partialOneAdd`

```lean
def partialOneAdd : T.domain →ₗ[ℂ] H := T.domain.subtype + T.toFun
```

**theorem** `TGLV350.Regular.partialOneAdd_injective` (proof elided · prova elidida)

```lean
theorem partialOneAdd_injective : Function.Injective (partialOneAdd T) := …
```

**def** `TGLV350.Regular.partialResolventEquiv`

```lean
def partialResolventEquiv : T.domain ≃ₗ[ℂ] H :=
  LinearEquiv.ofBijective (partialOneAdd T)
    ⟨partialOneAdd_injective T hp,hr⟩
```

**def** `TGLV350.Regular.partialPositiveResolvent`

> The inverse takes values in the actual domain; its inclusion in H is bounded.

```lean
def partialPositiveResolvent : H →L[ℂ] H :=
  (T.domain.subtype.comp (partialResolventEquiv T hp hr).symm.toLinearMap).mkContinuous 1
    (by
      intro z
      have hb := partialPositiveResolvent_coercive T hp ((partialResolventEquiv T hp hr).symm z)
      have he := (partialResolventEquiv T hp hr).apply_symm_apply z
      change partialOneAdd T ((partialResolventEquiv T hp hr).symm z)=z at he
      change ‖(((partialResolventEquiv T hp hr).symm z : T.domain) : H)‖ ≤ 1*‖z‖
      rw [one_mul]
      exact hb.trans_eq (congrArg norm he))
```

**theorem** `TGLV350.Regular.partialPositiveResolvent_equation` (proof elided · prova elidida)

```lean
theorem partialPositiveResolvent_equation (z : H) :
    ∃ x : T.domain, (x : H)=partialPositiveResolvent T hp hr z ∧ (x : H)+T x=z := …
```

**theorem** `TGLV350.Regular.partialPositiveResolvent_inverse` (proof elided · prova elidida)

```lean
theorem partialPositiveResolvent_inverse (x : T.domain) :
    partialPositiveResolvent T hp hr ((x : H)+T x)=(x : H) := …
```

**theorem** `TGLV350.Regular.partialPositiveResolvent_norm_le` (proof elided · prova elidida)

```lean
theorem partialPositiveResolvent_norm_le (z : H) :
    ‖partialPositiveResolvent T hp hr z‖ ≤ ‖z‖ := …
```

**theorem** `TGLV350.Regular.partialPositiveResolvent_injective` (proof elided · prova elidida)

```lean
theorem partialPositiveResolvent_injective :
    Function.Injective (partialPositiveResolvent T hp hr) := …
```

**theorem** `TGLV350.Regular.partialPositiveResolvent_symmetric` (proof elided · prova elidida)

```lean
theorem partialPositiveResolvent_symmetric (hs : T.IsFormalAdjoint T) :
    (partialPositiveResolvent T hp hr).IsSymmetric := …
```

**theorem** `TGLV350.Regular.partialPositiveResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem partialPositiveResolvent_nonneg (hs : T.IsFormalAdjoint T) :
    0 ≤ partialPositiveResolvent T hp hr := …
```

**theorem** `TGLV350.Regular.partialPositiveResolvent_le_one` (proof elided · prova elidida)

```lean
theorem partialPositiveResolvent_le_one (hs : T.IsFormalAdjoint T) :
    partialPositiveResolvent T hp hr ≤ 1 := …
```

**theorem** `TGLV350.Regular.partialPositiveResolvent_graph` (proof elided · prova elidida)

> Equality of graphs, hence domains, with the operator produced from this resolvent.

```lean
theorem partialPositiveResolvent_graph :
    resolventGraphOperator (partialPositiveResolvent T hp hr)
      (partialPositiveResolvent_injective T hp hr) = T := …
```

### `TGLExt.V350PartialSelfadjointRange` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PartialSelfadjointRange.lean)

**theorem** `TGLV350.Regular.partialSelfadjoint_denseRange` (proof elided · prova elidida)

> A densely defined self-adjoint partial map with zero kernel has dense range.
> No lower bound, bounded inverse, or surjectivity is asserted.

```lean
theorem partialSelfadjoint_denseRange (B : H →ₗ.[ℂ] H)
    (hd : Dense (B.domain : Set H)) (hs : IsSelfAdjoint B)
    (hk : ∀ x : B.domain, B x=0 → (x : H)=0) : DenseRange B.toFun := …
```

### `TGLExt.V350PartialSquareEnergy` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PartialSquareEnergy.lean)

**theorem** `TGLV350.Regular.partialSquare_energy` (proof elided · prova elidida)

> The square identity transfers energy on the full domain of the square.

```lean
theorem partialSquare_energy (B A : H →ₗ.[ℂ] H) (hs : B.IsFormalAdjoint B)
    (hsq : partialOperatorSquare B=A) (x : A.domain) :
    ∃ u : B.domain, (u : H)=(x : H) ∧ ‖B u‖^2=(inner ℂ (x : H) (A x)).re := …
```

### `TGLExt.V350PartialSquareGraphCore` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350PartialSquareGraphCore.lean)

**instance** `TGLV350.Regular.squareGraphRealHilbert`

```lean
local instance squareGraphRealHilbert : InnerProductSpace ℝ H := InnerProductSpace.complexToReal
```

**theorem** `TGLV350.Regular.partialSquare_domain_le` (proof elided · prova elidida)

```lean
theorem partialSquare_domain_le : A.domain ≤ B.domain := …
```

**theorem** `TGLV350.Regular.partialSquare_pairing_all` (proof elided · prova elidida)

> The square pairing holds against the whole domain of B.

```lean
theorem partialSquare_pairing_all (hs : B.IsFormalAdjoint B)
    (u : A.domain) (x : B.domain) :
    inner ℂ (x : H) (A u) = inner ℂ (B x)
      (B (Submodule.inclusion (partialSquare_domain_le B A he) u)) := …
```

**theorem** `TGLV350.Regular.partialSquare_graph_core` (proof elided · prova elidida)

> A resolvent for B² gives graph-core density of D(B²) in D(B).

```lean
theorem partialSquare_graph_core (hs : B.IsFormalAdjoint B)
    (hc : IsClosed (Set.range (fun x : B.domain => ((x : H),B x))))
    (hr : ∀ z : H, ∃ u : A.domain, (u : H)+A u=z) :
    DenseRange (realGraphInclusion B.domain (B.toFun.restrictScalars ℝ)
      A.domain (partialSquare_domain_le B A he)) := …
```

