<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 58 of 138 · parte 58 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_057.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_059.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V350ScalarWeightOrbit` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarWeightOrbit.lean)

**theorem** `TGLV350.Regular.scalarWeightOrbit_memLp` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_memLp (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hA : HasFiniteScalarSquare P A) :
    MemLp (fun s : ℝ => dualAmbient s A (regularVacuum P)) 2 := …
```

**def** `TGLV350.Regular.scalarWeightOrbit`

> An orbit vector in a concrete Hilbert space. Completion of its range,
> the left representation and the Tomita operator are separate constructions.

```lean
def scalarWeightOrbit (P : SiteProfile) (A : scalarWeightLeftIdeal P) :
    RegularHilbert (RegularHilbert (TowerHilbert P)) :=
  (Real.sqrt dualHaarFactor : ℝ) •
    (scalarWeightOrbit_memLp P A.val.val A.property).toLp
      (fun s : ℝ => dualAmbient s A.val.val (regularVacuum P))
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_norm_sq (P : SiteProfile) (A : scalarWeightLeftIdeal P) :
    ENNReal.ofReal (‖scalarWeightOrbit P A‖ ^ 2) =
      dualQuadraticIntegral (star A.val.val * A.val.val) (regularVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_ae` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_ae (P : SiteProfile) (A : scalarWeightLeftIdeal P) :
    (scalarWeightOrbit P A : ℝ → RegularHilbert (TowerHilbert P)) =ᵐ[volume]
      fun s => (Real.sqrt dualHaarFactor : ℝ) • dualAmbient s A.val.val (regularVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_add` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_add (P : SiteProfile) (A B : scalarWeightLeftIdeal P) :
    scalarWeightOrbit P (A+B) = scalarWeightOrbit P A + scalarWeightOrbit P B := …
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_smul` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_smul (P : SiteProfile) (c : ℂ) (A : scalarWeightLeftIdeal P) :
    scalarWeightOrbit P (c • A) = c • scalarWeightOrbit P A := …
```

**def** `TGLV350.Regular.scalarWeightLinear`

```lean
def scalarWeightLinear (P : SiteProfile) :
    scalarWeightLeftIdeal P →ₗ[ℂ] RegularHilbert (RegularHilbert (TowerHilbert P)) where
  toFun := scalarWeightOrbit P
  map_add' := scalarWeightOrbit_add P
  map_smul' := scalarWeightOrbit_smul P
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_zero_iff` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_zero_iff (P : SiteProfile) (A : scalarWeightLeftIdeal P) :
    scalarWeightOrbit P A = 0 ↔ A = 0 := …
```

**theorem** `TGLV350.Regular.scalarWeightLinear_injective` (proof elided · prova elidida)

```lean
theorem scalarWeightLinear_injective (P : SiteProfile) :
    Function.Injective (scalarWeightLinear P) := …
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_uniform (P : SiteProfile) (A : finiteDualLeftIdeal P) :
    scalarWeightOrbit P (Submodule.inclusion (finiteDualLeftIdeal_le_scalarWeight P) A) =
      scalarGNSOrbit P A := …
```

**theorem** `TGLV350.Regular.scalarWeightOrbit_norm_sq_real` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_norm_sq_real (P : SiteProfile) (A : scalarWeightLeftIdeal P) :
    ‖scalarWeightOrbit P A‖ ^ 2 = dualHaarFactor *
      ∫ s : ℝ, ‖dualAmbient s A.val.val (regularVacuum P)‖ ^ 2 := …
```

### `TGLExt.V350ScalarWeightSandwich` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarWeightSandwich.lean)

**def** `TGLV350.Regular.scalarWeightSandwich`

```lean
def scalarWeightSandwich (P : SiteProfile) (A : scalarWeightLeftIdeal P) (h : ℝ) :
    scalarWeightLeftIdeal P :=
  scalarWeightLeftProduct P
    ⟨star (regularAverage P h),
      (regularCoreAlgebra P).toStarSubalgebra.star_mem' (regularAverage_mem P h)⟩
    (scalarWeightRightRegularization P A h)
```

**theorem** `TGLV350.Regular.scalarWeightSandwich_val` (proof elided · prova elidida)

```lean
theorem scalarWeightSandwich_val (P : SiteProfile) (A : scalarWeightLeftIdeal P) (h : ℝ) :
    (scalarWeightSandwich P A h).val = regularSandwich P A.val h := …
```

**theorem** `TGLV350.Regular.scalarWeightGNSEmbedding_sandwich_tendsto` (proof elided · prova elidida)

> The sandwich converges in the actual scalar GNS norm. The adjoint limit
> uses the established contraction lemma, not continuity of star in SOT.

```lean
theorem scalarWeightGNSEmbedding_sandwich_tendsto (P : SiteProfile)
    (A : scalarWeightLeftIdeal P) :
    Tendsto (fun h : ℝ => scalarWeightGNSEmbedding P (scalarWeightSandwich P A h))
      (𝓝[≠] 0) (𝓝 (scalarWeightGNSEmbedding P A)) := …
```

### `TGLExt.V350ScalarWeightStarCore` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarWeightStarCore.lean)

**def** `TGLV350.Regular.scalarWeightStarCore`

> The algebraic full scalar-weight star core, n_ν ∩ n_ν*.

```lean
def scalarWeightStarCore (P : SiteProfile) :
    NonUnitalStarSubalgebra ℂ (regularCoreAlgebra P).toStarSubalgebra where …
```

**def** `TGLV350.Regular.scalarWeightStarEmbedding`

```lean
def scalarWeightStarEmbedding (P : SiteProfile) (A : scalarWeightStarCore P) : ScalarGNSHilbert P :=
  scalarWeightGNSEmbedding P ⟨A.val,A.property.1⟩
```

**def** `TGLV350.Regular.scalarUniformToWeightStar`

```lean
def scalarUniformToWeightStar (P : SiteProfile) (A : finiteDualStarCore P) : scalarWeightStarCore P :=
  ⟨A.val,HasFiniteDualSquare.scalar_finite P _ A.property.1,
    HasFiniteDualSquare.scalar_finite P _ A.property.2⟩
```

**theorem** `TGLV350.Regular.scalarUniformToWeightStar_star` (proof elided · prova elidida)

```lean
theorem scalarUniformToWeightStar_star (P : SiteProfile) (A : finiteDualStarCore P) :
    scalarUniformToWeightStar P (star A) = star (scalarUniformToWeightStar P A) := …
```

**theorem** `TGLV350.Regular.scalarWeightStarEmbedding_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightStarEmbedding_uniform (P : SiteProfile) (A : finiteDualStarCore P) :
    scalarWeightStarEmbedding P (scalarUniformToWeightStar P A) = scalarGNSStarEmbedding P A := …
```

**def** `TGLV350.Regular.scalarWeightTomitaGraph`

```lean
def scalarWeightTomitaGraph (P : SiteProfile) : Set (ScalarGNSHilbert P × ScalarGNSHilbert P) :=
  Set.range fun A : scalarWeightStarCore P =>
    (scalarWeightStarEmbedding P A,scalarWeightStarEmbedding P (star A))
```

**theorem** `TGLV350.Regular.scalarTomitaGraph_subset_weight` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_subset_weight (P : SiteProfile) :
    scalarTomitaGraph P ⊆ scalarWeightTomitaGraph P := …
```

### `TGLExt.V350ScalarWeightTomitaIdentification` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarWeightTomitaIdentification.lean)

**theorem** `TGLV350.Regular.scalarWeightGNSEmbedding_sandwich_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_sandwich_uniform (P : SiteProfile)
    (A : scalarWeightLeftIdeal P) (h : ℝ) (hh : 0 < h) :
    scalarWeightGNSEmbedding P (scalarWeightSandwich P A h) =
      scalarGNSStarEmbedding P ⟨regularSandwich P A.val h,
        regularSandwich_mem_finiteDualStarCore P A.val h hh⟩ := …
```

**theorem** `TGLV350.Regular.scalarWeightTomitaGraph_subset_closure_original` (proof elided · prova elidida)

> Both coordinates of the full-weight star graph are approximated by the
> same uniform-star-core sandwich, in the GNS product topology.

```lean
theorem scalarWeightTomitaGraph_subset_closure_original (P : SiteProfile) :
    scalarWeightTomitaGraph P ⊆ closure (scalarTomitaGraph P) := …
```

**theorem** `TGLV350.Regular.scalarWeightTomitaGraph_closure_eq` (proof elided · prova elidida)

```lean
theorem scalarWeightTomitaGraph_closure_eq (P : SiteProfile) :
    closure (scalarWeightTomitaGraph P) = closure (scalarTomitaGraph P) := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_graph_eq_weight` (proof elided · prova elidida)

> The existing closed S is exactly the closure of the full-weight star
> graph. This does not assert equality with the raw algebraic graph.

```lean
theorem scalarClosedTomita_graph_eq_weight (P : SiteProfile) :
    Set.range (fun x : scalarClosedTomitaDomain P =>
      ((x : ScalarGNSHilbert P),scalarClosedTomita P x)) =
        closure (scalarWeightTomitaGraph P) := …
```

**theorem** `TGLV350.Regular.scalarWeightStar_mem_closedTomitaDomain` (proof elided · prova elidida)

```lean
theorem scalarWeightStar_mem_closedTomitaDomain (P : SiteProfile)
    (A : scalarWeightStarCore P) :
    scalarWeightStarEmbedding P A ∈ scalarClosedTomitaDomain P := …
```

**theorem** `TGLV350.Regular.scalarClosedTomita_extends_weight_star` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_extends_weight_star (P : SiteProfile)
    (A : scalarWeightStarCore P) :
    scalarClosedTomita P ⟨scalarWeightStarEmbedding P A,
      scalarWeightStar_mem_closedTomitaDomain P A⟩ = scalarWeightStarEmbedding P (star A) := …
```

### `TGLExt.V350ScalarWeightedProjectionTest` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScalarWeightedProjectionTest.lean)

**theorem** `TGLV350.Regular.weightedAdjoint` (proof elided · prova elidida)

```lean
private theorem weightedAdjoint {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (A B e : H →L[ℂ] H)
    (hA : star A=A) (he : star e=e) (hc : Commute e A) :
    star (e*(1-A)*B)=star B*e*(1-A) := …
```

**theorem** `TGLV350.Regular.weightedFirstAction` (proof elided · prova elidida)

```lean
private theorem weightedFirstAction {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (A B e : H →L[ℂ] H) (v w : H)
    (hB : B*star B=A*(1-A)) (hv : B v=A w) :
    (e*(1-A)*B) v=(e*B*star B) w := …
```

**theorem** `TGLV350.Regular.weightedSecondAction` (proof elided · prova elidida)

```lean
private theorem weightedSecondAction {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (A B e : H →L[ℂ] H) (v w : H)
    (hA : star A=A) (he : star e=e) (hc : Commute e A) (hw : B w=(1-A) v) :
    star (e*(1-A)*B) v=(star B*e*B) w := …
```

**theorem** `TGLV350.Regular.actualGNSPairedCommute` (proof elided · prova elidida)

```lean
private theorem actualGNSPairedCommute (P : SiteProfile)
    (T : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P) (hT : T ∈ scalarGNSVonNeumann P)
    (a : scalarPairedRightAlgebra P) : Commute T a.val := …
```

**theorem** `TGLV350.Regular.scalarPairedProjection_weighted_graph` (proof elided · prova elidida)

> The weighted block pair is in the ORIGINAL S graph. The implementing
> bounded K and both of its right actions are constructed, not assumed.

```lean
theorem scalarPairedProjection_weighted_graph (P : SiteProfile)
    (η : scalarClosedTomitaDomain P) (hη : scalarClosedTomita P η=(η:ScalarGNSHilbert P))
    (e : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hem : e ∈ scalarGNSVonNeumann P) (hes : star e=e)
    (heA : Commute e (hilbertBlockA (scalarPairedMultiplicationGraph P η).starProjection)) :
    let B := …
```

**theorem** `TGLV350.Regular.equationOfGraphPair` (proof elided · prova elidida)

```lean
private theorem equationOfGraphPair {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] (D : Submodule ℂ H) (S : D → H)
    (x η y w : H) (z : ℂ)
    (hp : ∃ hy : y ∈ D, S ⟨y,hy⟩=w)
    (he : ∀ u : D, 2 * inner ℂ x (S u) =
      z * inner ℂ η (S u) + star z * inner ℂ (u : H) η) :
    2 * inner ℂ x w = z * inner ℂ η w + star z * inner ℂ y η := …
```

**theorem** `TGLV350.Regular.scalarPhaseVariational_weighted_block_equation` (proof elided · prova elidida)

> The existing phase variational equation is applied to the concrete weighted
> pair after its original-domain membership has been proved.

```lean
theorem scalarPhaseVariational_weighted_block_equation (P : SiteProfile)
    (z : ℂ) (hz : 0 < z.re) (x : scalarTomitaAdjointDomain P)
    (hx : scalarTomitaAdjoint P x=(x:ScalarGNSHilbert P))
    (e : ScalarGNSHilbert P →L[ℂ] ScalarGNSHilbert P)
    (hem : e ∈ scalarGNSVonNeumann P) (hes : star e=e)
    (heA : Commute e (hilbertBlockA (scalarPairedMultiplicationGraph P
      (scalarPhaseVariational P z hz x)).starProjection)) :
    let η : ScalarGNSHilbert P := …
```

### `TGLExt.V350ScaledPositiveResolvent` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScaledPositiveResolvent.lean)

**def** `TGLV350.Regular.scaledResolventDenominator`

```lean
def scaledResolventDenominator (T : H →L[ℂ] H) (r : ℝ) : H →L[ℂ] H :=
  r • 1 + (1-r) • T
```

**theorem** `TGLV350.Regular.scaledResolventDenominator_sub` (proof elided · prova elidida)

```lean
theorem scaledResolventDenominator_sub (T : H →L[ℂ] H) (r : ℝ) :
    scaledResolventDenominator T r - T = r • (1-T) := …
```

**theorem** `TGLV350.Regular.scaledResolventDenominator_alt` (proof elided · prova elidida)

```lean
theorem scaledResolventDenominator_alt (T : H →L[ℂ] H) (r : ℝ) :
    scaledResolventDenominator T r = 1 + (r-1) • (1-T) := …
```

**theorem** `TGLV350.Regular.scaledResolventDenominator_positive` (proof elided · prova elidida)

```lean
theorem scaledResolventDenominator_positive (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0 < r) :
    IsStrictlyPositive (scaledResolventDenominator T r) := …
```

**theorem** `TGLV350.Regular.scaledResolventDenominator_commutes` (proof elided · prova elidida)

```lean
theorem scaledResolventDenominator_commutes (T : H →L[ℂ] H) (r : ℝ) :
    Commute T (scaledResolventDenominator T r) := …
```

**theorem** `TGLV350.Regular.ring_inverse_commutes_of_unit` (proof elided · prova elidida)

```lean
theorem ring_inverse_commutes_of_unit (T D : H →L[ℂ] H)
    (h : Commute T D) (hd : IsUnit D) : Commute T (Ring.inverse D) := …
```

**def** `TGLV350.Regular.scaledPositiveResolvent`

```lean
def scaledPositiveResolvent (T : H →L[ℂ] H) (r : ℝ) : H →L[ℂ] H :=
  T * Ring.inverse (scaledResolventDenominator T r)
```

**theorem** `TGLV350.Regular.scaledPositiveResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem scaledPositiveResolvent_nonneg (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0 < r) :
    0 ≤ scaledPositiveResolvent T r := …
```

**theorem** `TGLV350.Regular.scaledPositiveResolvent_complement` (proof elided · prova elidida)

```lean
theorem scaledPositiveResolvent_complement (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0 < r) :
    1-scaledPositiveResolvent T r =
      r • ((1-T) * Ring.inverse (scaledResolventDenominator T r)) := …
```

**theorem** `TGLV350.Regular.scaledPositiveResolvent_le_one` (proof elided · prova elidida)

```lean
theorem scaledPositiveResolvent_le_one (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0 < r) :
    scaledPositiveResolvent T r ≤ 1 := …
```

### `TGLExt.V350ScaledResolventRoots` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScaledResolventRoots.lean)

**theorem** `TGLV350.Regular.positive_roots_commute` (proof elided · prova elidida)

```lean
theorem positive_roots_commute (A B : H →L[ℂ] H) (h : Commute A B) :
    Commute (CFC.sqrt A) (CFC.sqrt B) := …
```

**theorem** `TGLV350.Regular.positive_sqrt_product` (proof elided · prova elidida)

```lean
theorem positive_sqrt_product (A B : H →L[ℂ] H)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (h : Commute A B) :
    CFC.sqrt (A*B) = CFC.sqrt A * CFC.sqrt B := …
```

**theorem** `TGLV350.Regular.positive_sqrt_real_smul` (proof elided · prova elidida)

```lean
theorem positive_sqrt_real_smul (A : H →L[ℂ] H) (hA : 0 ≤ A) (r : ℝ) (hr : 0 ≤ r) :
    CFC.sqrt (r • A) = Real.sqrt r • CFC.sqrt A := …
```

**theorem** `TGLV350.Regular.scaledResolvent_root_pair_first` (proof elided · prova elidida)

```lean
theorem scaledResolvent_root_pair_first (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0 < r) :
    CFC.sqrt (scaledPositiveResolvent T r) =
      CFC.sqrt T * CFC.sqrt (Ring.inverse (scaledResolventDenominator T r)) := …
```

**theorem** `TGLV350.Regular.scaledResolvent_root_pair_second` (proof elided · prova elidida)

```lean
theorem scaledResolvent_root_pair_second (T : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (r : ℝ) (hr : 0 < r) :
    CFC.sqrt (1-scaledPositiveResolvent T r) =
      Real.sqrt r • (CFC.sqrt (1-T) * CFC.sqrt (Ring.inverse (scaledResolventDenominator T r))) := …
```

### `TGLExt.V350ScaledRootGraphTransport` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ScaledRootGraphTransport.lean)

**theorem** `TGLV350.Regular.unit_operator_surjective` (proof elided · prova elidida)

```lean
theorem unit_operator_surjective (F : H →L[ℂ] H) (hF : IsUnit F) :
    Function.Surjective F := …
```

**theorem** `TGLV350.Regular.complement_intertwines` (proof elided · prova elidida)

```lean
theorem complement_intertwines (A B U : H →L[ℂ] H) (h : A*U=U*B) :
    (1-A)*U=U*(1-B) := …
```

**theorem** `TGLV350.Regular.resolvent_root_graph_scaled` (proof elided · prova elidida)

> Scaling is transported to the actual bounded-pair graph. No boundedness,
> surjectivity or inverse is assumed for the unbounded root itself.

```lean
theorem resolvent_root_graph_scaled (T U : H →L[ℂ] H)
    (hT : 0 ≤ T) (h1 : T ≤ 1) (hi : Function.Injective T)
    (r : ℝ) (hr : 0 < r)
    (hU : T*U=U*scaledPositiveResolvent T r)
    (x y : H) (hxy : (x,y) ∈ (resolventSquareRoot T hT hi).graph) :
    (U x,Real.sqrt r • U y) ∈ (resolventSquareRoot T hT hi).graph := …
```

### `TGLExt.V350SeparatingCyclicCommutant` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350SeparatingCyclicCommutant.lean)

**def** `TGLV350.Regular.vectorOrbitLinear`

```lean
def vectorOrbitLinear (N : VonNeumannAlgebra H) (v : H) : N.toStarSubalgebra →ₗ[ℂ] H where
  toFun A := A.val v
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
```

**def** `TGLV350.Regular.vectorOrbitSubspace`

```lean
def vectorOrbitSubspace (N : VonNeumannAlgebra H) (v : H) : Submodule ℂ H :=
  (vectorOrbitLinear N v).range.topologicalClosure
```

**instance** `TGLV350.Regular.vectorOrbitSubspace_complete`

```lean
instance vectorOrbitSubspace_complete (N : VonNeumannAlgebra H) (v : H) :
    CompleteSpace (vectorOrbitSubspace N v) :=
  Submodule.topologicalClosure.completeSpace (vectorOrbitLinear N v).range
```

**theorem** `TGLV350.Regular.vectorOrbitSubspace_invariant` (proof elided · prova elidida)

```lean
theorem vectorOrbitSubspace_invariant (N : VonNeumannAlgebra H) (v : H)
    (A : H →L[ℂ] H) (hA : A ∈ N) : Invariant A (vectorOrbitSubspace N v) := …
```

**theorem** `TGLV350.Regular.separating_commutant_orbit_top` (proof elided · prova elidida)

> Separating for N implies that the orbit of N' is norm dense. No cyclic
> assumption on the original N-orbit is used.

```lean
theorem separating_commutant_orbit_top (N : VonNeumannAlgebra H) (v : H)
    (hsep : ∀ A ∈ N, A v = 0 → A = 0) : vectorOrbitSubspace N.commutant v = ⊤ := …
```

**theorem** `TGLV350.Regular.separating_commutant_orbit_dense` (proof elided · prova elidida)

```lean
theorem separating_commutant_orbit_dense (N : VonNeumannAlgebra H) (v : H)
    (hsep : ∀ A ∈ N, A v = 0 → A = 0) :
    DenseRange (fun A : N.commutant.toStarSubalgebra => A.val v) := …
```

### `TGLExt.V350SeparatingRestrictionVonNeumann` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350SeparatingRestrictionVonNeumann.lean)

**theorem** `TGLV350.Regular.starRepresentation_bicommutant_commutes` (proof elided · prova elidida)

```lean
theorem starRepresentation_bicommutant_commutes
    (ρ : A →⋆ₐ[ℂ] (H →L[ℂ] H)) (B : H →L[ℂ] H)
    (hB : B ∈ generatedAlgebra (Set.range ρ))
    (Q : H →L[ℂ] H) (hQ : ∀ a, Commute Q (ρ a)) : Commute B Q := …
```

**theorem** `TGLV350.Regular.mem_generated_restriction_iff` (proof elided · prova elidida)

> Faithful reducing restriction is proved bicommutant closed through an actual
> separating vector and a norm-controlled ambient lift.

```lean
theorem mem_generated_restriction_iff
    (M : VonNeumannAlgebra H) (S : Submodule ℂ H) [CompleteSpace S]
    (hS : ∀ a : M.toStarSubalgebra, ∀ x ∈ S, a.val x ∈ S)
    (v : S) (hsep : ∀ A ∈ M, A v.val = 0 → A = 0) (B : S →L[ℂ] S) :
    B ∈ generatedAlgebra (Set.range (reducingStarRepresentation M.toStarSubalgebra.subtype S hS)) ↔
      ∃ a : M.toStarSubalgebra,
        B = reducingStarRepresentation M.toStarSubalgebra.subtype S hS a := …
```

**theorem** `TGLV350.Regular.starEquiv_centralizer_transport` (proof elided · prova elidida)

> Transport between different Hilbert spaces; no same-space identification is implicit.

```lean
theorem starEquiv_centralizer_transport
    (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (K →L[ℂ] K))
    (S : Set (H →L[ℂ] H)) (B : H →L[ℂ] H) :
    e B ∈ StarSubalgebra.centralizer ℂ (e '' S) ↔
      B ∈ StarSubalgebra.centralizer ℂ S := …
```

**theorem** `TGLV350.Regular.starEquiv_centralizer_image` (proof elided · prova elidida)

```lean
theorem starEquiv_centralizer_image
    (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (K →L[ℂ] K)) (S : Set (H →L[ℂ] H)) :
    e '' ((StarSubalgebra.centralizer ℂ S) : Set (H →L[ℂ] H)) =
      ((StarSubalgebra.centralizer ℂ (e '' S)) : Set (K →L[ℂ] K)) := …
```

**theorem** `TGLV350.Regular.starEquiv_generated_transport` (proof elided · prova elidida)

```lean
theorem starEquiv_generated_transport
    (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (K →L[ℂ] K))
    (S : Set (H →L[ℂ] H)) (B : H →L[ℂ] H) :
    e B ∈ generatedAlgebra (e '' S) ↔ B ∈ generatedAlgebra S := …
```

### `TGLExt.V350ShiftCharacterAverage` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ShiftCharacterAverage.lean)

**def** `TGLV350.Regular.shiftCharacterFamily`

```lean
def shiftCharacterFamily (s : ℝ) : StrongIntegral.Family (H := RegularHilbert H) where
  op t := characterPhase s t • shift t
  continuous_apply v := (characterPhase_continuous s).smul (shift_strongly_continuous v)
  bound := 1
  bound_nonneg := zero_le_one
  norm_bound t := ContinuousLinearMap.opNorm_le_bound _ zero_le_one (fun v => by
    change ‖characterPhase s t • shift t v‖ ≤ 1 * ‖v‖
    rw [norm_smul,characterPhase_norm,shift_norm])
```

**def** `TGLV350.Regular.shiftCharacterAverage`

```lean
def shiftCharacterAverage (s h : ℝ) : RegularHilbert H →L[ℂ] RegularHilbert H :=
  (h⁻¹ : ℝ) • StrongIntegral.operatorIntegral (shiftCharacterFamily s) 0 h
```

**theorem** `TGLV350.Regular.shiftCharacterAverage_apply` (proof elided · prova elidida)

```lean
theorem shiftCharacterAverage_apply (s h : ℝ) (v : RegularHilbert H) :
    shiftCharacterAverage s h v = h⁻¹ • ∫ t in 0..h, characterPhase s t • shift t v := …
```

**theorem** `TGLV350.Regular.shiftCharacterAverage_norm_le_one` (proof elided · prova elidida)

```lean
theorem shiftCharacterAverage_norm_le_one (s h : ℝ) :
    ‖shiftCharacterAverage (H := H) s h‖ ≤ 1 := …
```

**theorem** `TGLV350.Regular.shiftCharacterAverage_norm_map_le` (proof elided · prova elidida)

```lean
theorem shiftCharacterAverage_norm_map_le (s h : ℝ) (v : RegularHilbert H) :
    ‖shiftCharacterAverage s h v‖ ≤ ‖v‖ := …
```

**theorem** `TGLV350.Regular.shiftCharacterAverage_tendsto_identity` (proof elided · prova elidida)

```lean
theorem shiftCharacterAverage_tendsto_identity (s : ℝ) (v : RegularHilbert H) :
    Tendsto (fun h : ℝ => shiftCharacterAverage s h v) (𝓝[≠] 0) (𝓝 v) := …
```

### `TGLExt.V350SquareResolventSupport` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350SquareResolventSupport.lean)

**def** `TGLV350.Regular.squareResolvent`

> Rational cutoffs for a bounded operator; the theorems require selfadjointness.

```lean
def squareResolvent (A : H →L[ℂ] H) (n : ℕ) : H →L[ℂ] H :=
  positiveResolvent (((n : ℝ)+1) • (A*A))
```

**theorem** `TGLV350.Regular.selfadjointSquare_nonneg` (proof elided · prova elidida)

```lean
private theorem selfadjointSquare_nonneg (A : H →L[ℂ] H) (hA : star A = A) :
    0 ≤ A*A := …
```

**theorem** `TGLV350.Regular.scaledSelfadjointSquare_nonneg` (proof elided · prova elidida)

```lean
private theorem scaledSelfadjointSquare_nonneg (A : H →L[ℂ] H)
    (hA : star A = A) (n : ℕ) : 0 ≤ ((n : ℝ)+1) • (A*A) := …
```

**theorem** `TGLV350.Regular.squareResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem squareResolvent_nonneg (A : H →L[ℂ] H) (hA : star A = A) (n : ℕ) :
    0 ≤ squareResolvent A n := …
```

**theorem** `TGLV350.Regular.squareResolvent_le_one` (proof elided · prova elidida)

```lean
theorem squareResolvent_le_one (A : H →L[ℂ] H) (hA : star A = A) (n : ℕ) :
    squareResolvent A n ≤ 1 := …
```

**theorem** `TGLV350.Regular.squareResolvent_antitone` (proof elided · prova elidida)

```lean
theorem squareResolvent_antitone (A : H →L[ℂ] H) (hA : star A = A) :
    Antitone (squareResolvent A) := …
```

**theorem** `TGLV350.Regular.squareResolvent_commutes` (proof elided · prova elidida)

```lean
theorem squareResolvent_commutes (A : H →L[ℂ] H) (hA : star A = A) (n : ℕ) :
    Commute A (squareResolvent A n) := …
```

**theorem** `TGLV350.Regular.squareResolvent_energy_bound` (proof elided · prova elidida)

> The energy bound does not assume an injective A or a spectral gap.

```lean
theorem squareResolvent_energy_bound (A : H →L[ℂ] H) (hA : star A = A)
    (n : ℕ) (v : H) :
    ((n : ℝ)+1) * ‖squareResolvent A n (A v)‖^2 ≤ ‖v‖^2 / 4 := …
```

**theorem** `TGLV350.Regular.annihilatesRangeFromEnergy` (proof elided · prova elidida)

```lean
private theorem annihilatesRangeFromEnergy (A L : H →L[ℂ] H) (hA : star A = A)
    (ht : ∀ v, Tendsto (fun n => squareResolvent A n v) atTop (𝓝 (L v)))
    (v : H) : L (A v) = 0 := …
```

**theorem** `TGLV350.Regular.squareResolvent_tendsto_zero_on_rangeClosure` (proof elided · prova elidida)

> Strong convergence to zero on the support. No operator-norm convergence is claimed.

```lean
theorem squareResolvent_tendsto_zero_on_rangeClosure (A : H →L[ℂ] H)
    (hA : star A = A) (x : H) (hx : x ∈ closure (Set.range A)) :
    Tendsto (fun n => squareResolvent A n x) atTop (𝓝 0) := …
```

### `TGLExt.V350StrongBoundedApplication` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350StrongBoundedApplication.lean)

**theorem** `TGLV350.Regular.bounded_application_tendsto` (proof elided · prova elidida)

> Uniform operator bounds permit the vector to move in a strong limit.
> No convergence in operator norm is required.

```lean
theorem bounded_application_tendsto {ι : Type*} (l : Filter ι)
    (A : ι → H →L[ℂ] H) (C : ℝ) (hbound : ∀ i, ‖A i‖ ≤ C)
    (v : ι → H) (v₀ w : H) (hv : Tendsto v l (𝓝 v₀))
    (hfixed : Tendsto (fun i => A i v₀) l (𝓝 w)) :
    Tendsto (fun i => A i (v i)) l (𝓝 w) := …
```

### `TGLExt.V350StrongOperatorField` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350StrongOperatorField.lean)

**theorem** `TGLV350.Regular.operatorField_jointly_continuous` (proof elided · prova elidida)

> The same bounded strongly continuous data used for integration also define
> a spatial operator field. Only strong continuity, not norm continuity, is used.

```lean
theorem operatorField_jointly_continuous (F : StrongIntegral.Family (H := H)) :
    Continuous (fun p : H × ℝ => F.op p.2 p.1) := …
```

**theorem** `TGLV350.Regular.operatorField_memLp` (proof elided · prova elidida)

```lean
theorem operatorField_memLp (F : StrongIntegral.Family (H := H)) (f : RegularHilbert H) :
    MemLp (fun x : ℝ => F.op x (f x)) 2 volume := …
```

**def** `TGLV350.Regular.operatorFieldLp`

```lean
def operatorFieldLp (F : StrongIntegral.Family (H := H)) (f : RegularHilbert H) :
    RegularHilbert H := (operatorField_memLp F f).toLp (fun x => F.op x (f x))
```

**theorem** `TGLV350.Regular.operatorFieldLp_ae` (proof elided · prova elidida)

```lean
theorem operatorFieldLp_ae (F : StrongIntegral.Family (H := H)) (f : RegularHilbert H) :
    operatorFieldLp F f =ᵐ[volume] fun x : ℝ => F.op x (f x) := …
```

**def** `TGLV350.Regular.operatorFieldLinear`

```lean
def operatorFieldLinear (F : StrongIntegral.Family (H := H)) :
    RegularHilbert H →ₗ[ℂ] RegularHilbert H where
  toFun := operatorFieldLp F
  map_add' f g := by
    apply Lp.ext
    filter_upwards [operatorFieldLp_ae F (f+g), operatorFieldLp_ae F f,
      operatorFieldLp_ae F g, Lp.coeFn_add f g,
      Lp.coeFn_add (operatorFieldLp F f) (operatorFieldLp F g)] with x h1 h2 h3 h4 h5
    simp only [Pi.add_apply] at h4 h5
    rw [h1,h5,h2,h3,h4,map_add]
  map_smul' c f := by
    apply Lp.ext
    filter_upwards [operatorFieldLp_ae F (c • f), operatorFieldLp_ae F f,
      Lp.coeFn_smul c f, Lp.coeFn_smul c (operatorFieldLp F f)] with x h1 h2 h3 h4
    simp only [Pi.smul_apply] at h3 h4
    simp only [RingHom.id_apply]
    rw [h1,h4,h2,h3,map_smul]
```

**theorem** `TGLV350.Regular.operatorFieldLp_norm_le` (proof elided · prova elidida)

```lean
theorem operatorFieldLp_norm_le (F : StrongIntegral.Family (H := H)) (f : RegularHilbert H) :
    ‖operatorFieldLp F f‖ ≤ F.bound * ‖f‖ := …
```

**def** `TGLV350.Regular.operatorFieldLift`

```lean
def operatorFieldLift (F : StrongIntegral.Family (H := H)) :
    RegularHilbert H →L[ℂ] RegularHilbert H :=
  (operatorFieldLinear F).mkContinuous F.bound (operatorFieldLp_norm_le F)
```

**theorem** `TGLV350.Regular.operatorFieldLift_ae` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_ae (F : StrongIntegral.Family (H := H)) (f : RegularHilbert H) :
    operatorFieldLift F f =ᵐ[volume] fun x : ℝ => F.op x (f x) := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_norm_le` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_norm_le (F : StrongIntegral.Family (H := H)) :
    ‖operatorFieldLift F‖ ≤ F.bound := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_commutes_fibre` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_commutes_fibre (F : StrongIntegral.Family (H := H))
    (C : H →L[ℂ] H) (hC : ∀ x : ℝ, F.op x * C = C * F.op x) :
    operatorFieldLift F * fibre C = fibre C * operatorFieldLift F := …
```

### `TGLExt.V350StrongOperatorIntegral` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350StrongOperatorIntegral.lean)

**structure** `TGLV350.StrongIntegral.Family`

> Data for a bounded strongly continuous family. No operator-norm continuity
> or Bochner integrability with values in B(H) is assumed.

```lean
structure Family where
  op : ℝ → (H →L[ℂ] H)
  continuous_apply : ∀ v, Continuous (fun t => op t v)
  bound : ℝ
  bound_nonneg : 0 ≤ bound
  norm_bound : ∀ t, ‖op t‖ ≤ bound
```

**def** `TGLV350.StrongIntegral.vectorIntegral`

```lean
def vectorIntegral (F : Family (H := H)) (a b : ℝ) (v : H) : H :=
  ∫ t in a..b, F.op t v
```

**theorem** `TGLV350.StrongIntegral.vectorIntegral_add` (proof elided · prova elidida)

```lean
theorem vectorIntegral_add (F : Family (H := H)) (a b : ℝ) (v w : H) :
    vectorIntegral F a b (v+w) = vectorIntegral F a b v + vectorIntegral F a b w := …
```

**theorem** `TGLV350.StrongIntegral.vectorIntegral_smul` (proof elided · prova elidida)

```lean
theorem vectorIntegral_smul (F : Family (H := H)) (a b : ℝ) (c : ℂ) (v : H) :
    vectorIntegral F a b (c • v) = c • vectorIntegral F a b v := …
```

**theorem** `TGLV350.StrongIntegral.vectorIntegral_bound` (proof elided · prova elidida)

```lean
theorem vectorIntegral_bound (F : Family (H := H)) (a b : ℝ) (v : H) :
    ‖vectorIntegral F a b v‖ ≤ (F.bound * |b-a|) * ‖v‖ := …
```

**def** `TGLV350.StrongIntegral.operatorIntegral`

> The integral is constructed on vectors and then proved to be a bounded operator.

```lean
def operatorIntegral (F : Family (H := H)) (a b : ℝ) : H →L[ℂ] H :=
  ({ toFun := vectorIntegral F a b
     map_add' := vectorIntegral_add F a b
     map_smul' := vectorIntegral_smul F a b } : H →ₗ[ℂ] H).mkContinuous
    (F.bound * |b-a|) (vectorIntegral_bound F a b)
```

**theorem** `TGLV350.StrongIntegral.operatorIntegral_apply` (proof elided · prova elidida)

```lean
theorem operatorIntegral_apply (F : Family (H := H)) (a b : ℝ) (v : H) :
    operatorIntegral F a b v = ∫ t in a..b, F.op t v := …
```

**theorem** `TGLV350.StrongIntegral.operatorIntegral_norm_le` (proof elided · prova elidida)

```lean
theorem operatorIntegral_norm_le (F : Family (H := H)) (a b : ℝ) :
    ‖operatorIntegral F a b‖ ≤ F.bound * |b-a| := …
```

**theorem** `TGLV350.StrongIntegral.operatorIntegral_commutes` (proof elided · prova elidida)

```lean
theorem operatorIntegral_commutes (F : Family (H := H)) (a b : ℝ)
    (B : H →L[ℂ] H) (hcomm : ∀ t, B * F.op t = F.op t * B) :
    B * operatorIntegral F a b = operatorIntegral F a b * B := …
```

**theorem** `TGLV350.StrongIntegral.operatorIntegral_mem` (proof elided · prova elidida)

> The integral belongs to the same concrete von Neumann algebra as its integrands.

```lean
theorem operatorIntegral_mem (F : Family (H := H)) (a b : ℝ)
    (N : VonNeumannAlgebra H) (hmem : ∀ t, F.op t ∈ N) : operatorIntegral F a b ∈ N := …
```

**theorem** `TGLV350.StrongIntegral.inner_operatorIntegral` (proof elided · prova elidida)

```lean
theorem inner_operatorIntegral (F : Family (H := H)) (a b : ℝ) (v w : H) :
    inner ℂ v (operatorIntegral F a b w) = ∫ t in a..b, inner ℂ v (F.op t w) := …
```

**theorem** `TGLV350.StrongIntegral.re_inner_operatorIntegral` (proof elided · prova elidida)

```lean
theorem re_inner_operatorIntegral (F : Family (H := H)) (a b : ℝ) (v w : H) :
    (inner ℂ v (operatorIntegral F a b w)).re =
      ∫ t in a..b, (inner ℂ v (F.op t w)).re := …
```

**theorem** `TGLV350.StrongIntegral.operatorIntegral_inner` (proof elided · prova elidida)

```lean
theorem operatorIntegral_inner (F : Family (H := H)) (a b : ℝ) (v w : H) :
    inner ℂ (operatorIntegral F a b v) w = ∫ t in a..b, inner ℂ (F.op t v) w := …
```

**theorem** `TGLV350.StrongIntegral.operatorIntegral_nonneg` (proof elided · prova elidida)

> A positive integrand has a positive strong integral over an oriented interval a≤b.

```lean
theorem operatorIntegral_nonneg (F : Family (H := H)) (a b : ℝ) (hab : a ≤ b)
    (hpos : ∀ t, 0 ≤ F.op t) : 0 ≤ operatorIntegral F a b := …
```

**theorem** `TGLV350.StrongIntegral.operatorIntegral_mono_interval` (proof elided · prova elidida)

> Positive cuts increase when the integration interval increases.

```lean
theorem operatorIntegral_mono_interval (F : Family (H := H)) {a b c d : ℝ}
    (hca : c ≤ a) (hab : a ≤ b) (hbd : b ≤ d) (hpos : ∀ t, 0 ≤ F.op t) :
    operatorIntegral F a b ≤ operatorIntegral F c d := …
```

### `TGLExt.V350TowerCommutation` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350TowerCommutation.lean)

**theorem** `TGLV350.right_commutant_compression` (proof elided · prova elidida)

> Finite compression only needs commutation with the right action.

```lean
theorem right_commutant_compression (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ commutantSet (rTowerImage P))
    {v : TowerHilbert P} (hv : v ∈ levelSpace P N) :
    towerExpectation P N x v = levelProject P N (x v) := …
```

**theorem** `TGLV350.left_commutant_compression` (proof elided · prova elidida)

> The analogous finite compression of a left-commuting operator is right multiplication.

```lean
theorem left_commutant_compression (N : ℕ)
    (y : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hy : y ∈ commutantSet (towerImage P))
    {v : TowerHilbert P} (hv : v ∈ levelSpace P N) :
    rTowerPi P (expectationMatrix P N y) v = levelProject P N (y v) := …
```

**def** `TGLV350.compressed`

```lean
def compressed (P : SiteProfile) (N : ℕ)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  levelProject P N * T * levelProject P N
```

**theorem** `TGLV350.compressed_apply` (proof elided · prova elidida)

```lean
theorem compressed_apply (N : ℕ)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P) (v : TowerHilbert P) :
    compressed P N T v = levelProject P N (T (levelProject P N v)) := …
```

### `TGLExt.V350TowerDuality` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350TowerDuality.lean)

**theorem** `TGLV350.compressed_right` (proof elided · prova elidida)

```lean
theorem compressed_right (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ commutantSet (rTowerImage P)) (v : TowerHilbert P) :
    compressed P N x v = towerPi P (expectationMatrix P N x) (levelProject P N v) := …
```

**theorem** `TGLV350.compressed_left` (proof elided · prova elidida)

```lean
theorem compressed_left (N : ℕ) (y : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hy : y ∈ commutantSet (towerImage P)) (v : TowerHilbert P) :
    compressed P N y v = rTowerPi P (expectationMatrix P N y) (levelProject P N v) := …
```

**theorem** `TGLV350.finite_compressions_commute` (proof elided · prova elidida)

> On each finite reducing level the two compressions commute exactly.

```lean
theorem finite_compressions_commute (N : ℕ)
    (x y : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ commutantSet (rTowerImage P))
    (hy : y ∈ commutantSet (towerImage P)) :
    compressed P N x * compressed P N y = compressed P N y * compressed P N x := …
```

**theorem** `TGLV350.compressed_strong_limit` (proof elided · prova elidida)

```lean
theorem compressed_strong_limit
    (T : TowerHilbert P →L[ℂ] TowerHilbert P) (v : TowerHilbert P) :
    Tendsto (fun n => compressed P n T v) atTop (𝓝 (T v)) := …
```

**theorem** `TGLV350.tower_commutants_commute` (proof elided · prova elidida)

> The finite commutation relations pass to the strong limit by contraction of the projections.

```lean
theorem tower_commutants_commute
    (x y : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ commutantSet (rTowerImage P))
    (hy : y ∈ commutantSet (towerImage P)) : x * y = y * x := …
```

**theorem** `TGLV350.right_commutant_subset_left_bicommutant` (proof elided · prova elidida)

> The previously reserved converse inclusion, on every product profile.

```lean
theorem right_commutant_subset_left_bicommutant (P : SiteProfile) :
    commutantSet (rTowerImage P) ⊆ commutantSet (commutantSet (towerImage P)) := …
```

**theorem** `TGLV350.tower_commutation_equality` (proof elided · prova elidida)

```lean
theorem tower_commutation_equality (P : SiteProfile) :
    commutantSet (rTowerImage P) = commutantSet (commutantSet (towerImage P)) := …
```

### `TGLExt.V350TranslationCorrelation` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350TranslationCorrelation.lean)

**def** `TGLV350.Regular.realInnerBilinear`

```lean
def realInnerBilinear : H →L[ℝ] H →L[ℝ] ℂ :=
  (LinearMap.mk₂ ℝ (inner ℂ)
    (fun x y z => inner_add_left x y z)
    (fun r x y => by
      rw [RCLike.real_smul_eq_coe_smul (K := ℂ) r x]
      exact inner_smul_real_left (𝕜 := ℂ) x y r)
    (fun x y z => inner_add_right x y z)
    (fun r x y => by
      rw [RCLike.real_smul_eq_coe_smul (K := ℂ) r y]
      exact inner_smul_real_right (𝕜 := ℂ) x y r)
    ).mkContinuous₂ 1 (fun x y => by
      change ‖inner ℂ x y‖ ≤ 1 * ‖x‖ * ‖y‖
      simpa only [one_mul] using norm_inner_le_norm x y)
```

**theorem** `TGLV350.Regular.translationCorrelation_integrable` (proof elided · prova elidida)

```lean
theorem translationCorrelation_integrable (f g : ℝ → H)
    (hf : Integrable f) (hg : Integrable g) :
    Integrable (fun p : ℝ × ℝ => inner ℂ (g p.2) (f (p.2 - p.1)))
      (volume.prod volume) := …
```

**theorem** `TGLV350.Regular.integral_translationCorrelation` (proof elided · prova elidida)

```lean
theorem integral_translationCorrelation (f g : ℝ → H)
    (hf : Integrable f) (hg : Integrable g) :
    (∫ t : ℝ, ∫ x : ℝ, inner ℂ (g x) (f (x-t))) =
      inner ℂ (∫ x : ℝ, g x) (∫ x : ℝ, f x) := …
```

### `TGLExt.V350TwistedCommutantField` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350TwistedCommutantField.lean)

**theorem** `TGLV350.Regular.modularConjugation_preserves_commutant` (proof elided · prova elidida)

```lean
theorem modularConjugation_preserves_commutant (P : SiteProfile) (t : ℝ)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) (hD : D ∈ (theFactorObject P).commutant) :
    modularConjugation P t D ∈ (theFactorObject P).commutant := …
```

**theorem** `TGLV350.Regular.modularFlow_jointly_continuous` (proof elided · prova elidida)

```lean
theorem modularFlow_jointly_continuous (P : SiteProfile) :
    Continuous (fun p : TowerHilbert P × ℝ => modularFlow P p.2 p.1) := …
```

**theorem** `TGLV350.Regular.modularConjugation_strongly_continuous` (proof elided · prova elidida)

```lean
theorem modularConjugation_strongly_continuous (P : SiteProfile)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) (v : TowerHilbert P) :
    Continuous (fun x : ℝ => modularConjugation P x D v) := …
```

**def** `TGLV350.Regular.twistedCommutantField`

> The continuous field x ↦ Δ^(ix) D Δ^(-ix), using the same tower flow.
> Its bounded lift will lie in the regular commutant when D lies in M'.

```lean
def twistedCommutantField (P : SiteProfile)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) :
    StrongIntegral.Family (H := TowerHilbert P) where
  op := fun x => modularConjugation P x D
  continuous_apply := modularConjugation_strongly_continuous P D
  bound := ‖D‖
  bound_nonneg := norm_nonneg D
  norm_bound := fun x => le_of_eq (StarAlgEquiv.norm_map (modularConjugation P x) D)
```

**theorem** `TGLV350.Regular.twistedCommutantField_zero` (proof elided · prova elidida)

```lean
theorem twistedCommutantField_zero (P : SiteProfile)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) : (twistedCommutantField P D).op 0 = D := …
```

**theorem** `TGLV350.Regular.twistedCommutantField_intertwines` (proof elided · prova elidida)

```lean
theorem twistedCommutantField_intertwines (P : SiteProfile)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) (x t : ℝ) :
    (twistedCommutantField P D).op x * modularFlowCLM P t =
      modularFlowCLM P t * (twistedCommutantField P D).op (x-t) := …
```

**theorem** `TGLV350.Regular.operatorFieldLift_commutes_regular_of_intertwining` (proof elided · prova elidida)

```lean
theorem operatorFieldLift_commutes_regular_of_intertwining (P : SiteProfile)
    (F : StrongIntegral.Family (H := TowerHilbert P))
    (hF : ∀ x t : ℝ, F.op x * modularFlowCLM P t = modularFlowCLM P t * F.op (x-t))
    (t : ℝ) :
    operatorFieldLift F * regularUnitary P t = regularUnitary P t * operatorFieldLift F := …
```

### `TGLExt.V350UnitIntervalProjection` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350UnitIntervalProjection.lean)

**def** `TGLV350.Regular.testEmbedding`

> Isometric embedding of the fibre as constant vectors on the unit interval.
> No nonzero constant function on the entire real line is put into L2.

```lean
def testEmbedding : H →ₗᵢ[ℂ] RegularHilbert H where
  toFun := testVector
  map_add' := fun v w => indicatorConstLp_add.symm
  map_smul' := by
    intro c v
    have he := fibre_testVector (c • (1 : H →L[ℂ] H)) v
    simpa only [fibre_smul, fibre_one, smul_apply, one_apply_eq_self, RingHom.id_apply] using he.symm
  norm_map' := testVector_norm
```

**def** `TGLV350.Regular.testEmbeddingCLM`

```lean
def testEmbeddingCLM : H →L[ℂ] RegularHilbert H :=
  (testEmbedding (H := H)).toContinuousLinearMap
```

**theorem** `TGLV350.Regular.inner_testVector` (proof elided · prova elidida)

```lean
theorem inner_testVector (v : H) (f : RegularHilbert H) :
    inner ℂ (testVector v) f = inner ℂ v (∫ x in Set.Ioc (0 : ℝ) 1, f x) := …
```

**theorem** `TGLV350.Regular.testEmbedding_adjoint` (proof elided · prova elidida)

```lean
theorem testEmbedding_adjoint (f : RegularHilbert H) :
    testEmbeddingCLM.adjoint f = ∫ x in Set.Ioc (0 : ℝ) 1, f x := …
```

**def** `TGLV350.Regular.unitIntervalProjection`

> Projection onto the constant fibre on (0,1].

```lean
def unitIntervalProjection : RegularHilbert H →L[ℂ] RegularHilbert H :=
  testEmbeddingCLM.comp testEmbeddingCLM.adjoint
```

**theorem** `TGLV350.Regular.unitIntervalProjection_apply` (proof elided · prova elidida)

```lean
theorem unitIntervalProjection_apply (f : RegularHilbert H) :
    unitIntervalProjection f = testVector (∫ x in Set.Ioc (0 : ℝ) 1, f x) := …
```

**theorem** `TGLV350.Regular.testEmbedding_adjoint_embedding` (proof elided · prova elidida)

```lean
theorem testEmbedding_adjoint_embedding :
    testEmbeddingCLM.adjoint.comp (testEmbeddingCLM (H := H)) = 1 := …
```

**theorem** `TGLV350.Regular.unitIntervalProjection_idempotent` (proof elided · prova elidida)

```lean
theorem unitIntervalProjection_idempotent :
    unitIntervalProjection (H := H) * unitIntervalProjection = unitIntervalProjection := …
```

**theorem** `TGLV350.Regular.unitIntervalProjection_selfAdjoint` (proof elided · prova elidida)

```lean
theorem unitIntervalProjection_selfAdjoint :
    IsSelfAdjoint (unitIntervalProjection (H := H)) := …
```

### `TGLExt.V350UnitIntervalShiftProjection` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350UnitIntervalShiftProjection.lean)

**def** `TGLV350.Regular.unitCut`

```lean
def unitCut : RegularHilbert H →L[ℂ] RegularHilbert H :=
  measurableCut (Set.Ioc (0 : ℝ) 1) measurableSet_Ioc
```

**def** `TGLV350.Regular.unitCutFunction`

```lean
def unitCutFunction (f : RegularHilbert H) : ℝ → H :=
  (Set.Ioc (0 : ℝ) 1).indicator f
```

**theorem** `TGLV350.Regular.unitCutFunction_integrable` (proof elided · prova elidida)

```lean
theorem unitCutFunction_integrable (f : RegularHilbert H) : Integrable (unitCutFunction f) := …
```

**theorem** `TGLV350.Regular.inner_unitCut_shift` (proof elided · prova elidida)

```lean
theorem inner_unitCut_shift (f g : RegularHilbert H) (t : ℝ) :
    inner ℂ g (unitCut (shift t (unitCut f))) =
      ∫ x : ℝ, inner ℂ (unitCutFunction g x) (unitCutFunction f (x-t)) := …
```

**theorem** `TGLV350.Regular.unitCut_correlation_support` (proof elided · prova elidida)

```lean
theorem unitCut_correlation_support (f g : RegularHilbert H) (t : ℝ)
    (ht : t ∉ Set.Ioc (-2 : ℝ) 2) :
    (∫ x : ℝ, inner ℂ (unitCutFunction g x) (unitCutFunction f (x-t))) = 0 := …
```

**def** `TGLV350.Regular.shiftIntegralFamily`

```lean
def shiftIntegralFamily : StrongIntegral.Family (H := RegularHilbert H) where
  op := shift
  continuous_apply := shift_strongly_continuous
  bound := 1
  bound_nonneg := zero_le_one
  norm_bound := fun t => ContinuousLinearMap.opNorm_le_bound _ zero_le_one
    (fun v => by rw [shift_norm, one_mul])
```

**def** `TGLV350.Regular.intervalShiftIntegral`

```lean
def intervalShiftIntegral : RegularHilbert H →L[ℂ] RegularHilbert H :=
  StrongIntegral.operatorIntegral shiftIntegralFamily (-2) 2
```

**theorem** `TGLV350.Regular.unitIntervalProjection_eq_cut_shift_integral` (proof elided · prova elidida)

> The constant-fibre interval projection is a cut of a strong translation
> integral. The integration window contains all differences of points in (0,1].

```lean
theorem unitIntervalProjection_eq_cut_shift_integral :
    unitIntervalProjection (H := H) = unitCut * intervalShiftIntegral * unitCut := …
```

**theorem** `TGLV350.Regular.commutes_unitIntervalProjection` (proof elided · prova elidida)

```lean
theorem commutes_unitIntervalProjection
    (B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hshift : ∀ t : ℝ, shift t * B = B * shift t)
    (hcut : unitCut * B = B * unitCut) :
    unitIntervalProjection * B = B * unitIntervalProjection := …
```

**theorem** `TGLV350.Regular.dualFixedCore_commutes_unitIntervalProjection` (proof elided · prova elidida)

```lean
theorem dualFixedCore_commutes_unitIntervalProjection (P : TGLExt.SiteProfile)
    (B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hB : B ∈ dualFixedCore P) :
    unitIntervalProjection * B = B * unitIntervalProjection := …
```

### `TGLExt.V350VectorTomitaClosability` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350VectorTomitaClosability.lean)

**def** `TGLV350.Regular.vectorTomitaGraph`

> The algebraic vector graph, with the ambient von Neumann algebra explicit.

```lean
def vectorTomitaGraph (N : VonNeumannAlgebra H) (v : H) : Set (H × H) :=
  {p | ∃ A : H →L[ℂ] H, A ∈ N ∧ p = (A v,(star A) v)}
```

**theorem** `TGLV350.Regular.vectorTomita_pairing` (proof elided · prova elidida)

```lean
theorem vectorTomita_pairing (N : VonNeumannAlgebra H) (v : H)
    (A B : H →L[ℂ] H) (hA : A ∈ N) (hB : B ∈ N.commutant) :
    inner ℂ ((star A) v) (B v) = inner ℂ ((star B) v) (A v) := …
```

**theorem** `TGLV350.Regular.vectorTomita_closure_pairing` (proof elided · prova elidida)

```lean
theorem vectorTomita_closure_pairing (N : VonNeumannAlgebra H) (v : H)
    (p : H × H) (hp : p ∈ closure (vectorTomitaGraph N v))
    (B : H →L[ℂ] H) (hB : B ∈ N.commutant) :
    inner ℂ p.2 (B v) = inner ℂ ((star B) v) p.1 := …
```

**theorem** `TGLV350.Regular.vectorTomita_closure_vertical` (proof elided · prova elidida)

> Separating suffices for no vertical fibre in the closure. The N-orbit of
> v need not be dense in the whole ambient Hilbert space.

```lean
theorem vectorTomita_closure_vertical (N : VonNeumannAlgebra H) (v : H)
    (hsep : ∀ A ∈ N, A v = 0 → A = 0)
    (y : H) (hy : (0,y) ∈ closure (vectorTomitaGraph N v)) : y = 0 := …
```

**theorem** `TGLV350.Regular.vectorTomita_closure_single_valued` (proof elided · prova elidida)

```lean
theorem vectorTomita_closure_single_valued (N : VonNeumannAlgebra H) (v : H)
    (hsep : ∀ A ∈ N, A v = 0 → A = 0)
    (x y z : H) (hy : (x,y) ∈ closure (vectorTomitaGraph N v))
    (hz : (x,z) ∈ closure (vectorTomitaGraph N v)) : y = z := …
```

### `TGLExt.V350WedgeModularData` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350WedgeModularData.lean)

**def** `TGLExt.V350Continuous.towerAntiunitary`

```lean
def towerAntiunitary (P : SiteProfile) : Antiunitary (TowerHilbert P) where
  toFun := towerJ P
  invFun := towerJ P
  left_inv := towerJ_involutive P
  right_inv := towerJ_involutive P
  map_add' := towerJ_add P
  map_smul' := towerJ_conj_smul P
  norm_map' := towerJ_norm P
```

**theorem** `TGLExt.V350Continuous.conjugation_zero` (proof elided · prova elidida)

```lean
theorem conjugation_zero (P : SiteProfile) (a : TowerHilbert P →L[ℂ] TowerHilbert P) :
    modularConjugation P 0 a = a := …
```

**theorem** `TGLExt.V350Continuous.conjugation_add` (proof elided · prova elidida)

```lean
theorem conjugation_add (P : SiteProfile) (s t : ℝ)
    (a : TowerHilbert P →L[ℂ] TowerHilbert P) :
    modularConjugation P (s+t) a = modularConjugation P t (modularConjugation P s a) := …
```

**def** `TGLExt.V350Continuous.factorFlow`

```lean
def factorFlow (P : SiteProfile) (t : ℝ) :
    (theFactorObject P).toStarSubalgebra ≃⋆ₐ[ℂ] (theFactorObject P).toStarSubalgebra where …
```

**theorem** `TGLExt.V350Continuous.factorFlow_zero` (proof elided · prova elidida)

```lean
theorem factorFlow_zero (P : SiteProfile) : factorFlow P 0 = StarAlgEquiv.refl := …
```

**theorem** `TGLExt.V350Continuous.factorFlow_add` (proof elided · prova elidida)

```lean
theorem factorFlow_add (P : SiteProfile) (s t : ℝ) :
    factorFlow P (s+t) = (factorFlow P s).trans (factorFlow P t) := …
```

**def** `TGLExt.V350Continuous.towerWedgeData`

> The minimal wedge modular data use the actual tower flow and its proven conjugation.
> This supplies layer 1A only; it is not a crossed product, a trace, or a BW geometry theorem.

```lean
def towerWedgeData : WedgeModularData theSpecificAQFTWitness where
  wedgeAlgebra := theFactorObject mixProfile
  wedgeAlgebra_eq := (wedgeNet_M hasRW_rightWedge not_hasLW_rightWedge).symm
  modularFlow := factorFlow mixProfile
  modularFlow_zero := factorFlow_zero mixProfile
  modularFlow_add := factorFlow_add mixProfile
  modularConjugation := towerAntiunitary mixProfile
  modularConjugation_involutive := towerJ_involutive mixProfile
  modularConjugation_vac := towerJ_fixes_hOmega mixProfile
```

**theorem** `TGLExt.V350Continuous.same_conjugation` (proof elided · prova elidida)

```lean
theorem same_conjugation (v : WH) :
    towerWedgeData.modularConjugation v = qgFrontier_modularRealization.J v := …
```

### `TGLExt.V350ZeroFromTranslatedCuts` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ZeroFromTranslatedCuts.lean)

**theorem** `TGLV350.Regular.eq_zero_of_shift_commutation_unitCut_zero` (proof elided · prova elidida)

> Translation covariance propagates zero on a unit interval to all of L2.
> Only a countable family of integer translates is combined almost everywhere.

```lean
theorem eq_zero_of_shift_commutation_unitCut_zero
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hshift : ∀ t : ℝ, shift t * A = A * shift t)
    (hunit : unitCut * A = 0) : A = 0 := …
```

### `TGLExt.V351AllPositiveWeightOrder` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351AllPositiveWeightOrder.lean)

**theorem** `TGLV350.Regular.hilbertPositiveSqrt_core_square` (proof elided · prova elidida)

```lean
private theorem hilbertPositiveSqrt_core_square {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) (X : N.toStarSubalgebra) (hX : 0 ≤ X.val) :
    ∃ _ : hilbertPositiveSqrt X.val ∈ N,
      star (hilbertPositiveSqrt X.val) * hilbertPositiveSqrt X.val = X.val := …
```

**theorem** `TGLV350.Regular.scalarWeight_right_perturbed_mono_all_squares` (proof elided · prova elidida)

> Extend the established finite-domain comparison by the original averages.
> Both values may be infinite. Commutation with these averages is explicit.

```lean
theorem scalarWeight_right_perturbed_mono_all_squares (P : SiteProfile)
    (b c : (regularCoreAlgebra P).toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra P) (hc : c ∈ scalarPolarRightAlgebra P)
    (hbc : b * star b ≤ c * star c)
    (hbe : ∀ δ : ℝ, Commute b.val (regularAverage P δ))
    (hce : ∀ δ : ℝ, Commute c.val (regularAverage P δ))
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    dualQuadraticIntegral (star b.val * (star A.val*A.val) * b.val) (regularVacuum P) ≤
      dualQuadraticIntegral (star c.val * (star A.val*A.val) * c.val) (regularVacuum P) := …
```

**theorem** `TGLV350.Regular.scalarWeight_right_perturbed_mono_all_positive` (proof elided · prova elidida)

> The comparison holds on the entire positive cone of the same core,
> using its actual positive square root, without a finite-weight premise.

```lean
theorem scalarWeight_right_perturbed_mono_all_positive (P : SiteProfile)
    (b c : (regularCoreAlgebra P).toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra P) (hc : c ∈ scalarPolarRightAlgebra P)
    (hbc : b * star b ≤ c * star c)
    (hbe : ∀ δ : ℝ, Commute b.val (regularAverage P δ))
    (hce : ∀ δ : ℝ, Commute c.val (regularAverage P δ))
    (X : PositiveCoreInput P) :
    dualQuadraticIntegral (star b.val * X.val * b.val) (regularVacuum P) ≤
      dualQuadraticIntegral (star c.val * X.val * c.val) (regularVacuum P) := …
```

### `TGLExt.V351AntiunitaryResolventPhase` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351AntiunitaryResolventPhase.lean)

**theorem** `TGLV350.Regular.resolventPhaseFunction_reflection` (proof elided · prova elidida)

```lean
theorem resolventPhaseFunction_reflection (t x : ℝ) :
    star (resolventPhaseFunction t (1-x)) = resolventPhaseFunction t x := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_star` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_star (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (T : H →L[ℂ] H) :
    antiunitaryConjugate J (star T) = star (antiunitaryConjugate J T) := …
```

**def** `TGLV350.Regular.antiunitaryConjugateRealHom`

> Antiunitary conjugation is a real, not complex, star algebra homomorphism.

```lean
def antiunitaryConjugateRealHom (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) :
    (H →L[ℂ] H) →⋆ₐ[ℝ] (H →L[ℂ] H) where
  toFun := antiunitaryConjugate J
  map_one' := by ext x; simp [antiunitaryConjugate_apply]
  map_mul' := antiunitaryConjugate_mul J
  map_zero' := by ext x; simp [antiunitaryConjugate_apply]
  map_add' := antiunitaryConjugate_add J
  commutes' := by
    intro r
    ext x
    simp [antiunitaryConjugate_apply, Algebra.algebraMap_eq_smul_one]
    calc
      J (r • J.symm x) = J ((r : ℂ) • J.symm x) :=
        congrArg J (RCLike.real_smul_eq_coe_smul (K := ℂ) r (J.symm x))
      _ = (r : ℂ) • x := by
        rw [map_smulₛₗ]
        rw [J.apply_symm_apply]
        exact congrArg (fun c : ℂ => c • x) (Complex.conj_ofReal r)
      _ = r • x := (RCLike.real_smul_eq_coe_smul (K := ℂ) r x).symm
  map_star' := antiunitaryConjugate_star J
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_continuous` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_continuous (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) :
    Continuous (antiunitaryConjugate J) := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_selfadjoint` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_selfadjoint (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) : IsSelfAdjoint (antiunitaryConjugate J T) := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_real_cfc` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_real_cfc (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (f : ℝ → ℝ) (hf : Continuous f) :
    antiunitaryConjugate J (cfc f T) = cfc f (antiunitaryConjugate J T) := …
```

**theorem** `TGLV350.Regular.complex_cfc_real_imaginary` (proof elided · prova elidida)

```lean
theorem complex_cfc_real_imaginary (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (f : ℝ → ℂ) (hf : Continuous f) :
    cfc (fun z : ℂ => f z.re) T =
      cfc (fun x : ℝ => (f x).re) T + Complex.I • cfc (fun x : ℝ => (f x).im) T := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_complex_cfc` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_complex_cfc (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (f : ℝ → ℂ) (hf : Continuous f) :
    antiunitaryConjugate J (cfc (fun z : ℂ => f z.re) T) =
      cfc (fun z : ℂ => star (f z.re)) (antiunitaryConjugate J T) := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_resolventPhase` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_resolventPhase (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (hflip : antiunitaryConjugate J T = 1-T) (t : ℝ) :
    antiunitaryConjugate J (resolventPhaseOperator T t) = resolventPhaseOperator T t := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_resolventDamping` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_resolventDamping (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (hflip : antiunitaryConjugate J T = 1-T) :
    antiunitaryConjugate J (resolventDampingOperator T) = resolventDampingOperator T := …
```

**theorem** `TGLV350.Regular.resolventImaginaryPower_antiunitary` (proof elided · prova elidida)

```lean
theorem resolventImaginaryPower_antiunitary (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (T : H →L[ℂ] H) (hT : 0 ≤ T) (h1 : T ≤ 1)
    (hi : Function.Injective T) (hj : Function.Injective (1-T : H →L[ℂ] H))
    (hflip : antiunitaryConjugate J T = 1-T) (t : ℝ) (x : H) :
    J (resolventImaginaryPower T hT h1 hi hj t x) =
      resolventImaginaryPower T hT h1 hi hj t (J x) := …
```

### `TGLExt.V351AverageFixedPair` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351AverageFixedPair.lean)

**theorem** `TGLV350.Regular.scalarWeightStar_fixed_pair_of_polarRight` (proof elided · prova elidida)

> A selfadjoint element with the actual polar right identity produces a
> vector fixed by both original closed S and its maximal adjoint F.

```lean
theorem scalarWeightStar_fixed_pair_of_polarRight (P : SiteProfile)
    (A : scalarWeightStarCore P) (hstar : star A = A)
    (hE : A.val ∈ scalarPolarRightAlgebra P) :
    scalarClosedTomita P ⟨scalarWeightStarEmbedding P A,
      scalarWeightStar_mem_closedTomitaDomain P A⟩ = scalarWeightStarEmbedding P A ∧
    ∃ hF : scalarWeightStarEmbedding P A ∈ scalarTomitaAdjointDomain P,
      scalarTomitaAdjoint P ⟨scalarWeightStarEmbedding P A,hF⟩ =
        scalarWeightStarEmbedding P A := …
```

**theorem** `TGLV350.Regular.regularAverage_square_fixed_pair` (proof elided · prova elidida)

> The square e*e of the SAME one-sided average yields actual simultaneous
> fixed vectors. No new weight, modular operator or average is substituted.

```lean
theorem regularAverage_square_fixed_pair (P : SiteProfile) (δ : ℝ) (hδ : 0 < δ) :
    ∃ A : scalarWeightStarCore P,
      A.val.val = star (regularAverage P δ)*regularAverage P δ ∧
      scalarClosedTomita P ⟨scalarWeightStarEmbedding P A,
        scalarWeightStar_mem_closedTomitaDomain P A⟩ = scalarWeightStarEmbedding P A ∧
      ∃ hF : scalarWeightStarEmbedding P A ∈ scalarTomitaAdjointDomain P,
        scalarTomitaAdjoint P ⟨scalarWeightStarEmbedding P A,hF⟩ =
          scalarWeightStarEmbedding P A := …
```

### `TGLExt.V351AveragePolarRight` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351AveragePolarRight.lean)

**theorem** `TGLV350.Regular.average_commutes_regular` (proof elided · prova elidida)

```lean
private theorem average_commutes_regular (P : SiteProfile) (h t : ℝ) :
    regularUnitary P t * regularAverage P h =
      regularAverage P h * regularUnitary P t := …
```

**theorem** `TGLV350.Regular.average_partition` (proof elided · prova elidida)

> Exact partition of the existing strong integral, not a new integral.

```lean
private theorem average_partition (P : SiteProfile) (h : ℝ) (N : ℕ) :
    ((((N : ℝ)⁻¹ : ℝ) : ℂ) • ∑ k ∈ Finset.range N, regularUnitary P ((k : ℝ)*h)) *
      regularAverage P h = regularAverage P ((N : ℝ)*h) := …
```

**theorem** `TGLV350.Regular.finite_regular_average_norm` (proof elided · prova elidida)

```lean
private theorem finite_regular_average_norm (P : SiteProfile) (N : ℕ) (hN : 0 < N)
    (h : ℝ) :
    ‖((((N : ℝ)⁻¹ : ℝ) : ℂ) • ∑ k ∈ Finset.range N, regularUnitary P ((k : ℝ)*h))‖ ≤ 1 := …
```

**theorem** `TGLV350.Regular.regularAverage_polar_approximants` (proof elided · prova elidida)

> The existing average is a bounded strong-star limit of finite combinations
> of regular unitaries in the already constructed right-identity algebra.

```lean
theorem regularAverage_polar_approximants (P : SiteProfile) (δ : ℝ) (hδ : 0 < δ) :
    ∃ b : ℕ → (regularCoreAlgebra P).toStarSubalgebra,
      (∀ n, b n ∈ scalarPolarRightAlgebra P) ∧
      (∀ n, ‖(b n).val‖ ≤ 1) ∧
      (∀ v, Tendsto (fun n => (b n).val v) atTop (𝓝 (regularAverage P δ v))) ∧
      (∀ v, Tendsto (fun n => (star (b n)).val v) atTop
        (𝓝 (star (regularAverage P δ) v))) := …
```

**theorem** `TGLV350.Regular.regularAverage_mem_scalarPolarRightAlgebra` (proof elided · prova elidida)

> The original one-sided average has the full polar right action.
> Selfadjointness of the average is neither asserted nor used.

```lean
theorem regularAverage_mem_scalarPolarRightAlgebra (P : SiteProfile)
    (δ : ℝ) (hδ : 0 < δ) :
    (⟨regularAverage P δ,regularAverage_mem P δ⟩ :
      (regularCoreAlgebra P).toStarSubalgebra) ∈ scalarPolarRightAlgebra P := …
```

### `TGLExt.V351BaseFunctionalEvaluation` · v357 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351BaseFunctionalEvaluation.lean)

**def** `TGLV351.baseDualApproximant`

> The sequence already constructed by Moreau, retained in the same base.

```lean
def baseDualApproximant (P : SiteProfile) (A : PositiveCoreInput P) (n : ℕ) :
    (theFactorObject P).toStarSubalgebra :=
  ⟨(exists_monotone_base_dual_approximation P A).choose n,
    (exists_monotone_base_dual_approximation P A).choose_spec.1 n⟩
```

**theorem** `TGLV351.baseDualApproximant_properties` (proof elided · prova elidida)

```lean
theorem baseDualApproximant_properties (P : SiteProfile) (A : PositiveCoreInput P) :
    (∀ n, 0 ≤ baseDualApproximant P A n) ∧ Monotone (baseDualApproximant P A) ∧
      ∀ v : TowerHilbert P, (baseDualWeight P A).value v =
        ⨆ n, ENNReal.ofReal (inner ℂ v ((baseDualApproximant P A n).val v)).re := …
```

**def** `TGLV351.baseDualEvaluation`

> An evaluation on bounded functionals on M. Normality is not asserted merely
> by this definition; the vector-series compatibility below identifies its domain.

```lean
def baseDualEvaluation (P : SiteProfile) (A : PositiveCoreInput P)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) : ℝ≥0∞ :=
  ⨆ n, ENNReal.ofReal (ψ (baseDualApproximant P A n)).re
```

**def** `TGLV351.baseVectorFunctional`

```lean
def baseVectorFunctional (P : SiteProfile) (v : TowerHilbert P) :
    (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ :=
  ((innerSL ℂ v).comp (ContinuousLinearMap.apply ℂ (TowerHilbert P) v)).comp
    (theFactorObject P).toStarSubalgebra.toSubalgebra.toSubmodule.subtypeL
```

**theorem** `TGLV351.baseVectorFunctional_apply` (proof elided · prova elidida)

```lean
theorem baseVectorFunctional_apply (P : SiteProfile) (v : TowerHilbert P)
    (D : (theFactorObject P).toStarSubalgebra) :
    baseVectorFunctional P v D = inner ℂ v (D.val v) := …
```

**theorem** `TGLV351.baseVectorFunctional_positive` (proof elided · prova elidida)

```lean
theorem baseVectorFunctional_positive (P : SiteProfile) (v : TowerHilbert P)
    (D : (theFactorObject P).toStarSubalgebra) (hD : 0 ≤ D) :
    0 ≤ baseVectorFunctional P v D := …
```

**theorem** `TGLV351.baseDualEvaluation_vector` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_vector (P : SiteProfile) (A : PositiveCoreInput P)
    (v : TowerHilbert P) :
    baseDualEvaluation P A (baseVectorFunctional P v) = (baseDualWeight P A).value v := …
```

**theorem** `TGLV351.baseDualEvaluation_vacuum` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_vacuum (P : SiteProfile) (A : PositiveCoreInput P) :
    baseDualEvaluation P A (baseVectorFunctional P (hOmega P)) = scalarDualWeight P A := …
```

**theorem** `TGLV351.baseDualEvaluation_zero` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_zero (P : SiteProfile) (A : PositiveCoreInput P) :
    baseDualEvaluation P A 0 = 0 := …
```

**theorem** `TGLV351.baseDualEvaluation_sequence_monotone` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_sequence_monotone (P : SiteProfile) (A : PositiveCoreInput P)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ)
    (hψ : ∀ D, 0 ≤ D → 0 ≤ ψ D) :
    Monotone (fun n => ENNReal.ofReal (ψ (baseDualApproximant P A n)).re) := …
```

**theorem** `TGLV351.baseDualEvaluation_add` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_add (P : SiteProfile) (A : PositiveCoreInput P)
    (ψ χ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ)
    (hψ : ∀ D, 0 ≤ D → 0 ≤ ψ D) (hχ : ∀ D, 0 ≤ D → 0 ≤ χ D) :
    baseDualEvaluation P A (ψ+χ) = baseDualEvaluation P A ψ + baseDualEvaluation P A χ := …
```

**theorem** `TGLV351.baseDualEvaluation_scale` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_scale (P : SiteProfile) (A : PositiveCoreInput P)
    (r : ℝ≥0) (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) :
    baseDualEvaluation P A ((r : ℂ) • ψ) = (r : ℝ≥0∞) * baseDualEvaluation P A ψ := …
```

**theorem** `TGLV351.baseDualEvaluation_lowerSemicontinuous` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_lowerSemicontinuous (P : SiteProfile) (A : PositiveCoreInput P) :
    LowerSemicontinuous (baseDualEvaluation P A) := …
```

**theorem** `TGLV351.ennreal_tsum_iSup_monotone` (proof elided · prova elidida)

> Monotone convergence for nonnegative series; no finite total is assumed.

```lean
theorem ennreal_tsum_iSup_monotone (f : ℕ → ℕ → ℝ≥0∞)
    (hf : ∀ k, Monotone (fun n => f n k)) :
    (∑' k, ⨆ n, f n k) = ⨆ n, ∑' k, f n k := …
```

**theorem** `TGLV351.baseDualEvaluation_eq_vector_series` (proof elided · prova elidida)

> This hypothesis is an explicit vector-series representation on positive
> elements of M. It is not silently supplied for arbitrary functionals.

```lean
theorem baseDualEvaluation_eq_vector_series (P : SiteProfile) (A : PositiveCoreInput P)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) (v : ℕ → TowerHilbert P)
    (hrep : ∀ D : (theFactorObject P).toStarSubalgebra, 0 ≤ D →
      ENNReal.ofReal (ψ D).re = ∑' k, ENNReal.ofReal (inner ℂ (v k) (D.val (v k))).re) :
    baseDualEvaluation P A ψ = ∑' k, (baseDualWeight P A).value (v k) := …
```

**theorem** `TGLV351.baseDualEvaluation_series_independent` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_series_independent (P : SiteProfile) (A : PositiveCoreInput P)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) (v w : ℕ → TowerHilbert P)
    (hv : ∀ D : (theFactorObject P).toStarSubalgebra, 0 ≤ D →
      ENNReal.ofReal (ψ D).re = ∑' k, ENNReal.ofReal (inner ℂ (v k) (D.val (v k))).re)
    (hw : ∀ D : (theFactorObject P).toStarSubalgebra, 0 ≤ D →
      ENNReal.ofReal (ψ D).re = ∑' k, ENNReal.ofReal (inner ℂ (w k) (D.val (w k))).re) :
    (∑' k, (baseDualWeight P A).value (v k)) = ∑' k, (baseDualWeight P A).value (w k) := …
```

**theorem** `TGLV351.baseFunctional_hasSum_positive_evaluation` (proof elided · prova elidida)

> A genuine convergent complex vector-series representation supplies the
> extended positive representation used above; no convention for divergent tsum.

```lean
theorem baseFunctional_hasSum_positive_evaluation (P : SiteProfile)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) (v : ℕ → TowerHilbert P)
    (hrep : ∀ D : (theFactorObject P).toStarSubalgebra,
      HasSum (fun k => inner ℂ (v k) (D.val (v k))) (ψ D))
    (D : (theFactorObject P).toStarSubalgebra) (hD : 0 ≤ D) :
    ENNReal.ofReal (ψ D).re = ∑' k, ENNReal.ofReal (inner ℂ (v k) (D.val (v k))).re := …
```

**theorem** `TGLV351.baseDualEvaluation_eq_hasSum_series` (proof elided · prova elidida)

```lean
theorem baseDualEvaluation_eq_hasSum_series (P : SiteProfile) (A : PositiveCoreInput P)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) (v : ℕ → TowerHilbert P)
    (hrep : ∀ D : (theFactorObject P).toStarSubalgebra,
      HasSum (fun k => inner ℂ (v k) (D.val (v k))) (ψ D)) :
    baseDualEvaluation P A ψ = ∑' k, (baseDualWeight P A).value (v k) := …
```

**theorem** `TGLV351.baseFunctional_hasSum_square_norm` (proof elided · prova elidida)

> The series has finite total square norm, derived by evaluating the unit.

```lean
theorem baseFunctional_hasSum_square_norm (P : SiteProfile)
    (ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ) (v : ℕ → TowerHilbert P)
    (hrep : ∀ D : (theFactorObject P).toStarSubalgebra,
      HasSum (fun k => inner ℂ (v k) (D.val (v k))) (ψ D)) :
    HasSum (fun k => ‖v k‖^2) (ψ 1).re := …
```

**theorem** `TGLV351.baseVectorFunctional_norm_le` (proof elided · prova elidida)

```lean
theorem baseVectorFunctional_norm_le (P : SiteProfile) (v : TowerHilbert P) :
    ‖baseVectorFunctional P v‖ ≤ ‖v‖^2 := …
```

**theorem** `TGLV351.exists_base_series_functional` (proof elided · prova elidida)

> A square-summable vector family really constructs a bounded positive
> functional on the original base; the representation is not an extra input.

```lean
theorem exists_base_series_functional (P : SiteProfile) (v : ℕ → TowerHilbert P)
    (hv : Summable (fun k => ‖v k‖^2)) :
    ∃ ψ : (theFactorObject P).toStarSubalgebra →L[ℂ] ℂ,
      (∀ D : (theFactorObject P).toStarSubalgebra,
        HasSum (fun k => inner ℂ (v k) (D.val (v k))) (ψ D)) ∧
      (∀ D, 0 ≤ D → 0 ≤ ψ D) ∧
      ∀ A : PositiveCoreInput P,
        baseDualEvaluation P A ψ = ∑' k, (baseDualWeight P A).value (v k) := …
```

