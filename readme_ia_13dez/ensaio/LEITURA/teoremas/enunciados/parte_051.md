<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 51 of 138 · parte 51 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_050.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_052.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V350ComplexGraphProjection` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ComplexGraphProjection.lean)

**def** `TGLV350.Regular.hilbertPairInl`

```lean
def hilbertPairInl : H →L[ℂ] WithLp 2 (H × H) :=
  (WithLp.prodContinuousLinearEquiv 2 ℂ H H).symm.toContinuousLinearMap.comp
    ((ContinuousLinearMap.id ℂ H).prod (0 : H →L[ℂ] H))
```

**def** `TGLV350.Regular.hilbertPairInr`

```lean
def hilbertPairInr : H →L[ℂ] WithLp 2 (H × H) :=
  (WithLp.prodContinuousLinearEquiv 2 ℂ H H).symm.toContinuousLinearMap.comp
    ((0 : H →L[ℂ] H).prod (ContinuousLinearMap.id ℂ H))
```

**def** `TGLV350.Regular.hilbertPairDiagonal`

```lean
def hilbertPairDiagonal (T : H →L[ℂ] H) : WithLp 2 (H × H) →L[ℂ] WithLp 2 (H × H) :=
  (WithLp.prodContinuousLinearEquiv 2 ℂ H H).symm.toContinuousLinearMap.comp
    ((T.prodMap T).comp (WithLp.prodContinuousLinearEquiv 2 ℂ H H).toContinuousLinearMap)
```

**theorem** `TGLV350.Regular.hilbertPairDiagonal_adjoint` (proof elided · prova elidida)

```lean
theorem hilbertPairDiagonal_adjoint (T : H →L[ℂ] H) :
    (hilbertPairDiagonal T).adjoint = hilbertPairDiagonal T.adjoint := …
```

**def** `TGLV350.Regular.complexGraphEmbedding`

```lean
def complexGraphEmbedding (e f : E →ₗ[ℂ] H) : E →ₗ[ℂ] WithLp 2 (H × H) :=
  (WithLp.linearEquiv 2 ℂ (H × H)).symm.toLinearMap.comp (e.prod f)
```

**def** `TGLV350.Regular.complexGraphClosure`

> Closed complex graph relation; single-valuedness is not assumed.

```lean
def complexGraphClosure (e f : E →ₗ[ℂ] H) : Submodule ℂ (WithLp 2 (H × H)) :=
  (complexGraphEmbedding e f).range.topologicalClosure
```

**instance** `TGLV350.Regular.complexGraphClosure_complete`

```lean
instance complexGraphClosure_complete (e f : E →ₗ[ℂ] H) :
    CompleteSpace (complexGraphClosure e f) :=
  Submodule.topologicalClosure.completeSpace (complexGraphEmbedding e f).range
```

**theorem** `TGLV350.Regular.complexGraphEmbedding_mem` (proof elided · prova elidida)

```lean
theorem complexGraphEmbedding_mem (e f : E →ₗ[ℂ] H) (a : E) :
    toLp 2 (e a,f a) ∈ complexGraphClosure e f := …
```

**theorem** `TGLV350.Regular.complexGraphClosure_invariant` (proof elided · prova elidida)

```lean
theorem complexGraphClosure_invariant (e f : E →ₗ[ℂ] H) (T : H →L[ℂ] H)
    (h : ∀ a, ∃ b, e b = T (e a) ∧ f b = T (f a)) :
    Invariant (hilbertPairDiagonal T) (complexGraphClosure e f) := …
```

**theorem** `TGLV350.Regular.complexGraphClosure_rotated_orthogonal` (proof elided · prova elidida)

```lean
theorem complexGraphClosure_rotated_orthogonal (e f : E →ₗ[ℂ] H)
    (hs : ∀ a b, inner ℂ (f a) (e b) = inner ℂ (e a) (f b)) (a : E) :
    toLp 2 (f a,-e a) ∈ (complexGraphClosure e f).orthogonal := …
```

**theorem** `TGLV350.Regular.complexGraphClosure_projection_rotated` (proof elided · prova elidida)

```lean
theorem complexGraphClosure_projection_rotated (e f : E →ₗ[ℂ] H)
    (hs : ∀ a b, inner ℂ (f a) (e b) = inner ℂ (e a) (f b)) (a : E) :
    (complexGraphClosure e f).starProjection (toLp 2 (f a,-e a)) = 0 := …
```

**theorem** `TGLV350.Regular.complexGraphClosure_projection_commutes` (proof elided · prova elidida)

```lean
theorem complexGraphClosure_projection_commutes (e f : E →ₗ[ℂ] H) (T : H →L[ℂ] H)
    (h : ∀ a, ∃ b, e b = T (e a) ∧ f b = T (f a))
    (ha : ∀ a, ∃ b, e b = T.adjoint (e a) ∧ f b = T.adjoint (f a))
    (x : WithLp 2 (H × H)) :
    (complexGraphClosure e f).starProjection (hilbertPairDiagonal T x) =
      hilbertPairDiagonal T ((complexGraphClosure e f).starProjection x) := …
```

### `TGLExt.V350CompressionLimit` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350CompressionLimit.lean)

**theorem** `TGLV350.project_variable_tendsto` (proof elided · prova elidida)

> Orthogonal compression preserves limits even when the input vector varies.

```lean
theorem project_variable_tendsto (v : ℕ → TowerHilbert P) (z : TowerHilbert P)
    (hv : Tendsto v atTop (𝓝 z)) :
    Tendsto (fun n => levelProject P n (v n)) atTop (𝓝 z) := …
```

**theorem** `TGLV350.compression_variable_tendsto` (proof elided · prova elidida)

> Nested compressions and a fixed bounded operator converge strongly.

```lean
theorem compression_variable_tendsto
    (T : TowerHilbert P →L[ℂ] TowerHilbert P)
    (v : ℕ → TowerHilbert P) (z : TowerHilbert P)
    (hv : Tendsto v atTop (𝓝 z)) :
    Tendsto (fun n => levelProject P n (T (levelProject P n (v n))))
      atTop (𝓝 (T z)) := …
```

### `TGLExt.V350ConstantFibreCandidate` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ConstantFibreCandidate.lean)

**def** `TGLV350.Regular.fibreCandidate`

> The fibre candidate is extracted by the isometric unit-interval embedding.
> This definition alone does not identify B with its constant amplification.

```lean
def fibreCandidate (B : RegularHilbert H →L[ℂ] RegularHilbert H) : H →L[ℂ] H :=
  testEmbeddingCLM.adjoint.comp (B.comp testEmbeddingCLM)
```

**theorem** `TGLV350.Regular.unitIntervalProjection_testVector` (proof elided · prova elidida)

```lean
theorem unitIntervalProjection_testVector (v : H) :
    unitIntervalProjection (testVector v) = testVector v := …
```

**theorem** `TGLV350.Regular.testEmbedding_adjoint_projection` (proof elided · prova elidida)

```lean
theorem testEmbedding_adjoint_projection (f : RegularHilbert H) :
    testEmbeddingCLM.adjoint (unitIntervalProjection f) = testEmbeddingCLM.adjoint f := …
```

**theorem** `TGLV350.Regular.commutation_testVector_action` (proof elided · prova elidida)

```lean
theorem commutation_testVector_action
    (B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hB : unitIntervalProjection * B = B * unitIntervalProjection) (v : H) :
    B (testVector v) = testVector (fibreCandidate B v) := …
```

**theorem** `TGLV350.Regular.commutation_fibreCandidate_read` (proof elided · prova elidida)

```lean
theorem commutation_fibreCandidate_read
    (B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hB : unitIntervalProjection * B = B * unitIntervalProjection)
    (f : RegularHilbert H) :
    testEmbeddingCLM.adjoint (B f) = fibreCandidate B (testEmbeddingCLM.adjoint f) := …
```

**theorem** `TGLV350.Regular.dualFixedCore_testVector_action` (proof elided · prova elidida)

```lean
theorem dualFixedCore_testVector_action (P : TGLExt.SiteProfile)
    (B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hB : B ∈ dualFixedCore P) (v : TGLExt.TowerHilbert P) :
    B (testVector v) = testVector (fibreCandidate B v) := …
```

### `TGLExt.V350ConstantFibreIdentification` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ConstantFibreIdentification.lean)

**theorem** `TGLV350.Regular.eq_fibre_of_shift_character_commutation` (proof elided · prova elidida)

> Translation and character commutation determine one constant fibre action.
> The conclusion holds on all of Lebesgue L2, with no separability assumption on H.

```lean
theorem eq_fibre_of_shift_character_commutation
    (B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hshift : ∀ t : ℝ, shift t * B = B * shift t)
    (hchar : ∀ s : ℝ, characterMultiplier s * B = B * characterMultiplier s) :
    B = fibre (fibreCandidate B) := …
```

**theorem** `TGLV350.Regular.existsUnique_fibre_of_shift_character_commutation` (proof elided · prova elidida)

```lean
theorem existsUnique_fibre_of_shift_character_commutation
    (B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hshift : ∀ t : ℝ, shift t * B = B * shift t)
    (hchar : ∀ s : ℝ, characterMultiplier s * B = B * characterMultiplier s) :
    ∃! C : H →L[ℂ] H, B = fibre C := …
```

**theorem** `TGLV350.Regular.dualFixedCore_eq_fibre_candidate` (proof elided · prova elidida)

> Every fixed-core operator is a constant fibre on the original tower Hilbert
> space. Membership of the extracted fibre operator in the original algebra M
> is still a separate obligation.

```lean
theorem dualFixedCore_eq_fibre_candidate (P : TGLExt.SiteProfile)
    (B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hB : B ∈ dualFixedCore P) : B = fibre (fibreCandidate B) := …
```

### `TGLExt.V350ContractionAdjointLimit` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ContractionAdjointLimit.lean)

**theorem** `TGLV350.Regular.contraction_adjoint_tendsto_identity` (proof elided · prova elidida)

> Strong convergence of contractions to the identity also controls their
> adjoints. This uses the contraction bound, not SOT continuity of star.

```lean
theorem contraction_adjoint_tendsto_identity {ι : Type*} (l : Filter ι)
    (A : ι → H →L[ℂ] H) (hbound : ∀ i, ‖A i‖ ≤ 1)
    (hstrong : ∀ v, Tendsto (fun i => A i v) l (𝓝 v)) (v : H) :
    Tendsto (fun i => star (A i) v) l (𝓝 v) := …
```

**theorem** `TGLV350.Regular.regularAverage_star_tendsto_identity` (proof elided · prova elidida)

```lean
theorem regularAverage_star_tendsto_identity (P : TGLExt.SiteProfile)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    Tendsto (fun h : ℝ => star (regularAverage P h) v) (𝓝[≠] 0) (𝓝 v) := …
```

### `TGLExt.V350CoreContractCounterexample` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350CoreContractCounterexample.lean)

**def** `TGLV350.ContractAudit.zeroTraceLegacyCore`

> Adversarial model of the LEGACY contract only. This is not a continuous
> crossed product or a proposed canonical trace. It exhibits missing obligations.

```lean
def zeroTraceLegacyCore (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness)
    (D : WedgeModularData W) : ContinuousCoreData W D where
  Core := D.wedgeAlgebra.toStarSubalgebra
  instCoreRing := inferInstance
  instCoreStarRing := inferInstance
  instCoreAlgebra := inferInstance
  embedding := StarAlgHom.id ℂ D.wedgeAlgebra.toStarSubalgebra
  embedding_injective := Function.injective_id
  dualAction := fun _ => StarAlgEquiv.refl
  dualAction_zero := rfl
  dualAction_add := fun _ _ => rfl
  canonicalTrace := fun _ => 0
  trace_zero := rfl
  trace_tracial := fun _ _ => rfl
  trace_star := fun _ => rfl
  trace_dual_scaling := by intro s x; simp
```

**theorem** `TGLV350.ContractAudit.legacy_contract_accepts_zero_trace` (proof elided · prova elidida)

> The purported canonical trace may vanish on every element under the
> legacy signature, even though the algebra embedding is injective.

```lean
theorem legacy_contract_accepts_zero_trace
    (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness) (D : WedgeModularData W) :
    ∃ C : ContinuousCoreData W D, ∀ x : C.Core, C.canonicalTrace x = 0 := …
```

**theorem** `TGLV350.ContractAudit.zeroTraceLegacyCore_has_no_threeLocks` (proof elided · prova elidida)

> This countermodel cannot supply a positive-trace Three-Locks corner.
> It diagnoses the core contract without claiming to bypass the full witness.

```lean
theorem zeroTraceLegacyCore_has_no_threeLocks
    (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness) (D : WedgeModularData W) :
    ¬ Nonempty (ThreeLocksCoreData W D (zeroTraceLegacyCore W D)) := …
```

### `TGLExt.V350CorePolarInclusion` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350CorePolarInclusion.lean)

**theorem** `TGLV350.Regular.antiunitaryConjugate_involutive` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_involutive (U : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hU : Function.Involutive U) : Function.Involutive (antiunitaryConjugate U) := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_commutation_flip` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_commutation_flip (U : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hU : Function.Involutive U) (A B : H →L[ℂ] H)
    (h : Commute (antiunitaryConjugate U A) B) :
    Commute (antiunitaryConjugate U B) A := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_commutes_generators` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_commutes_generators (P : SiteProfile)
    (B : (regularCoreAlgebra P).toStarSubalgebra) :
    ∀ A ∈ scalarCoreGenerators P,
      Commute (antiunitaryConjugate (scalarTomitaPolarFactor P)
        (scalarGNSRepresentation P B)) (scalarGNSRepresentation P A) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_core_commutes` (proof elided · prova elidida)

> The actual polar J conjugates EVERY core element into the commutant,
> in the same scalar-weight GNS Hilbert space. Reverse inclusion is not asserted.

```lean
theorem scalarTomitaPolar_core_commutes (P : SiteProfile)
    (A B : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute (antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P A)) (scalarGNSRepresentation P B) := …
```

**theorem** `TGLV350.Regular.scalarTomitaPolar_core_commutant_mem` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_core_commutant_mem (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    antiunitaryConjugate (scalarTomitaPolarFactor P) (scalarGNSRepresentation P A) ∈
      StarSubalgebra.centralizer ℂ (Set.range (scalarGNSRepresentation P)) := …
```

### `TGLExt.V350DenseAntilinearExtension` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DenseAntilinearExtension.lean)

**theorem** `TGLV350.Regular.denseAntilinearExtension_apply` (proof elided · prova elidida)

> The same ambient Hilbert space is used on both sides of the extension.

```lean
theorem denseAntilinearExtension_apply (x : E) : f.extendOfNorm e (e x)=f x := …
```

**theorem** `TGLV350.Regular.denseAntilinearExtension_norm` (proof elided · prova elidida)

```lean
theorem denseAntilinearExtension_norm (x : H) : ‖f.extendOfNorm e x‖=‖x‖ := …
```

**def** `TGLV350.Regular.denseAntilinearIsometry`

```lean
def denseAntilinearIsometry : H →ₛₗᵢ[starRingEnd ℂ] H where
  toLinearMap := (f.extendOfNorm e).toLinearMap
  norm_map' := denseAntilinearExtension_norm f e hd hn
```

**theorem** `TGLV350.Regular.denseAntilinearIsometry_surjective` (proof elided · prova elidida)

```lean
theorem denseAntilinearIsometry_surjective (hf : DenseRange f) :
    Function.Surjective (denseAntilinearIsometry f e hd hn) := …
```

**def** `TGLV350.Regular.denseAntilinearEquiv`

> Dense image of f is required for an antiunitary equivalence, not just an isometry.

```lean
def denseAntilinearEquiv (hf : DenseRange f) : H ≃ₛₗᵢ[starRingEnd ℂ] H :=
  LinearIsometryEquiv.ofSurjective (denseAntilinearIsometry f e hd hn)
    (denseAntilinearIsometry_surjective f e hd hn hf)
```

**theorem** `TGLV350.Regular.denseAntilinearEquiv_apply` (proof elided · prova elidida)

```lean
theorem denseAntilinearEquiv_apply (hf : DenseRange f) (x : E) :
    denseAntilinearEquiv f e hd hn hf (e x)=f x := …
```

### `TGLExt.V350DenseLinearPolarExtension` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DenseLinearPolarExtension.lean)

**theorem** `TGLV350.Regular.denseLinearExtension_apply` (proof elided · prova elidida)

```lean
theorem denseLinearExtension_apply (x : E) : f.extendOfNorm e (e x) = f x := …
```

**theorem** `TGLV350.Regular.denseLinearExtension_norm` (proof elided · prova elidida)

```lean
theorem denseLinearExtension_norm (x : H) : ‖f.extendOfNorm e x‖ = ‖x‖ := …
```

**def** `TGLV350.Regular.denseLinearIsometry`

```lean
def denseLinearIsometry : H →ₗᵢ[ℂ] K where
  toLinearMap := (f.extendOfNorm e).toLinearMap
  norm_map' := denseLinearExtension_norm f e hd hn
```

**theorem** `TGLV350.Regular.denseLinearIsometry_surjective` (proof elided · prova elidida)

```lean
theorem denseLinearIsometry_surjective (hf : DenseRange f) :
    Function.Surjective (denseLinearIsometry f e hd hn) := …
```

**def** `TGLV350.Regular.denseLinearEquiv`

> Both dense-range hypotheses are proved separately at each application.

```lean
def denseLinearEquiv (hf : DenseRange f) : H ≃ₗᵢ[ℂ] K :=
  LinearIsometryEquiv.ofSurjective (denseLinearIsometry f e hd hn)
    (denseLinearIsometry_surjective f e hd hn hf)
```

**theorem** `TGLV350.Regular.denseLinearEquiv_apply` (proof elided · prova elidida)

```lean
theorem denseLinearEquiv_apply (hf : DenseRange f) (x : E) :
    denseLinearEquiv f e hd hn hf (e x) = f x := …
```

### `TGLExt.V350DualClosedForm` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualClosedForm.lean)

**structure** `TGLV350.Regular.ClosedPositiveForm`

> A lower semicontinuous extended positive quadratic form. Its finite domain
> need not be dense. No spectral representation theorem is built into this structure.

```lean
structure ClosedPositiveForm (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] where
  value : H → ℝ≥0∞
  map_zero : value 0 = 0
  map_smul : ∀ (c : ℂ) (v : H), value (c • v) = ENNReal.ofReal (‖c‖^2) * value v
  parallelogram : ∀ v w, value (v+w) + value (v-w) = 2*value v + 2*value w
  lowerSemicontinuous : LowerSemicontinuous value
```

**theorem** `TGLV350.Regular.ClosedPositiveForm.add_le` (proof elided · prova elidida)

```lean
theorem add_le (Q : ClosedPositiveForm H) (v w : H) :
    Q.value (v+w) ≤ 2*Q.value v + 2*Q.value w := …
```

**def** `TGLV350.Regular.ClosedPositiveForm.finiteDomain`

> The finite domain is constructed from the form, not supplied as input.

```lean
def finiteDomain (Q : ClosedPositiveForm H) : Submodule ℂ H where
  carrier := {v | Q.value v < ⊤}
  zero_mem' := by simp only [Set.mem_setOf_eq, Q.map_zero, ENNReal.zero_lt_top]
  add_mem' := by
    intro v w hv hw
    exact lt_of_le_of_lt (Q.add_le v w)
      (ENNReal.add_lt_top.mpr ⟨ENNReal.mul_lt_top (by norm_num) hv,
        ENNReal.mul_lt_top (by norm_num) hw⟩)
  smul_mem' := by
    intro c v hv
    change Q.value (c • v) < ⊤
    rw [Q.map_smul]
    exact ENNReal.mul_lt_top ENNReal.ofReal_lt_top hv
```

**theorem** `TGLV350.Regular.ClosedPositiveForm.mem_finiteDomain` (proof elided · prova elidida)

```lean
theorem mem_finiteDomain (Q : ClosedPositiveForm H) (v : H) :
    v ∈ Q.finiteDomain ↔ Q.value v < ⊤ := …
```

**theorem** `TGLV350.Regular.ClosedPositiveForm.isClosed_sublevel` (proof elided · prova elidida)

```lean
theorem isClosed_sublevel (Q : ClosedPositiveForm H) (c : ℝ≥0∞) :
    IsClosed {v | Q.value v ≤ c} := …
```

**def** `TGLV350.Regular.dualClosedPositiveForm`

```lean
def dualClosedPositiveForm
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    ClosedPositiveForm (RegularHilbert H) where
  value := dualQuadraticIntegral A
  map_zero := dualQuadraticIntegral_zero_vector A
  map_smul := fun c v => dualQuadraticIntegral_smul_vector A v c
  parallelogram := dualQuadraticIntegral_parallelogram A hA
  lowerSemicontinuous := dualQuadraticIntegral_lowerSemicontinuous A hA
```

**theorem** `TGLV350.Regular.dualClosedPositiveForm_one_domain` (proof elided · prova elidida)

```lean
theorem dualClosedPositiveForm_one_domain :
    (dualClosedPositiveForm (1 : RegularHilbert H →L[ℂ] RegularHilbert H)
      zero_le_one).finiteDomain = ⊥ := …
```

**theorem** `TGLV350.Regular.dualClosedPositiveForm_zero_domain` (proof elided · prova elidida)

```lean
theorem dualClosedPositiveForm_zero_domain :
    (dualClosedPositiveForm (0 : RegularHilbert H →L[ℂ] RegularHilbert H)
      le_rfl).finiteDomain = ⊤ := …
```

**structure** `TGLV350.Regular.AffiliatedPositiveForm`

> Invariance under the full unitary commutant, expressed directly in this
> representation. This does not assume a spectral operator realizing the form.

```lean
structure AffiliatedPositiveForm (N : VonNeumannAlgebra H) extends ClosedPositiveForm H where
  unitary_commutant_invariant : ∀ (U : unitary (H →L[ℂ] H)),
    (∀ B ∈ N, (U : H →L[ℂ] H) * B = B * (U : H →L[ℂ] H)) →
    ∀ v, value ((U : H →L[ℂ] H) v) = value v
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_commutant_invariant` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_commutant_invariant
    (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) (hpos : 0 ≤ A)
    (U : unitary (RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P)))
    (hU : ∀ B ∈ regularCoreAlgebra P, U.val * B = B * U.val)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    dualQuadraticIntegral A (U.val v) = dualQuadraticIntegral A v := …
```

**def** `TGLV350.Regular.dualAffiliatedPositiveForm`

```lean
def dualAffiliatedPositiveForm (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) (hpos : 0 ≤ A) :
    AffiliatedPositiveForm (regularCoreAlgebra P) where
  toClosedPositiveForm := dualClosedPositiveForm A hpos
  unitary_commutant_invariant := fun U hU v => dualQuadraticIntegral_commutant_invariant P A hA hpos U hU v
```

### `TGLExt.V350DualCutLinearMap` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualCutLinearMap.lean)

**theorem** `TGLV350.Regular.dualWeightCut_add` (proof elided · prova elidida)

```lean
theorem dualWeightCut_add (R : ℝ)
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualWeightCut R (A+B) = dualWeightCut R A + dualWeightCut R B := …
```

**theorem** `TGLV350.Regular.dualWeightCut_smul` (proof elided · prova elidida)

```lean
theorem dualWeightCut_smul (R : ℝ) (c : ℂ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualWeightCut R (c • A) = c • dualWeightCut R A := …
```

**def** `TGLV350.Regular.dualWeightCutCLM`

> A bounded linear map of operators, obtained from strong vector integrals.
> It does not require norm-continuity of the dual automorphism group.

```lean
def dualWeightCutCLM (R : ℝ) :
    (RegularHilbert H →L[ℂ] RegularHilbert H) →L[ℂ]
      (RegularHilbert H →L[ℂ] RegularHilbert H) :=
  ({ toFun := dualWeightCut R
     map_add' := dualWeightCut_add R
     map_smul' := dualWeightCut_smul R } :
    (RegularHilbert H →L[ℂ] RegularHilbert H) →ₗ[ℂ]
      (RegularHilbert H →L[ℂ] RegularHilbert H)).mkContinuous
    |2*R| (fun A => by
      change ‖dualWeightCut R A‖ ≤ |2*R| * ‖A‖
      simpa only [mul_comm] using dualWeightCut_norm_le R A)
```

### `TGLExt.V350DualCutNormality` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualCutNormality.lean)

**theorem** `TGLV350.Regular.intervalIntegral_tendsto_of_uniform` (proof elided · prova elidida)

> Uniform convergence on a compact interval controls its integral for any filter.

```lean
theorem intervalIntegral_tendsto_of_uniform {ι : Type*} {l : Filter ι}
    (F : ι → ℝ → ℝ) (f : ℝ → ℝ) (a b : ℝ)
    (hF : ∀ i, Continuous (F i)) (hf : Continuous f)
    (hu : TendstoUniformlyOn F f l (Set.uIcc a b)) :
    Tendsto (fun i => ∫ s in a..b, F i s) l (𝓝 (∫ s in a..b, f s)) := …
```

**theorem** `TGLV350.Regular.dualRealQuadratic_continuous` (proof elided · prova elidida)

```lean
theorem dualRealQuadratic_continuous
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    Continuous (fun s : ℝ => (inner ℂ v (dualAmbient s A v)).re) := …
```

**theorem** `TGLV350.Regular.dualRealQuadratic_mono` (proof elided · prova elidida)

```lean
theorem dualRealQuadratic_mono
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H) (hAB : A ≤ B)
    (v : RegularHilbert H) (s : ℝ) :
    (inner ℂ v (dualAmbient s A v)).re ≤ (inner ℂ v (dualAmbient s B v)).re := …
```

**theorem** `TGLV350.Regular.dualAmbient_tendsto_strong` (proof elided · prova elidida)

> Fixed implemented conjugation preserves strong convergence of arbitrary nets.

```lean
theorem dualAmbient_tendsto_strong {ι : Type*} {l : Filter ι}
    (A : ι → RegularHilbert H →L[ℂ] RegularHilbert H)
    (S : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hlim : ∀ v, Tendsto (fun i => A i v) l (𝓝 (S v))) (s : ℝ) (v : RegularHilbert H) :
    Tendsto (fun i => dualAmbient s (A i) v) l (𝓝 (dualAmbient s S v)) := …
```

**theorem** `TGLV350.Regular.dualRealQuadratic_uniform_on_compact` (proof elided · prova elidida)

> Dini's theorem is used with an arbitrary preorder, not a countable sequence.

```lean
theorem dualRealQuadratic_uniform_on_compact {ι : Type*} [Preorder ι]
    (A : ι → RegularHilbert H →L[ℂ] RegularHilbert H)
    (S : RegularHilbert H →L[ℂ] RegularHilbert H) (hmono : Monotone A)
    (hlim : ∀ v, Tendsto (fun i => A i v) atTop (𝓝 (S v)))
    (v : RegularHilbert H) (C : Set ℝ) (hC : IsCompact C) :
    TendstoUniformlyOn (fun i s => (inner ℂ v (dualAmbient s (A i) v)).re)
      (fun s => (inner ℂ v (dualAmbient s S v)).re) atTop C := …
```

**theorem** `TGLV350.Regular.dualWeightCut_tendsto_quadratic` (proof elided · prova elidida)

> Every actual finite strong cut preserves monotone strong limits in quadratic readings.

```lean
theorem dualWeightCut_tendsto_quadratic {ι : Type*} [Preorder ι]
    (A : ι → RegularHilbert H →L[ℂ] RegularHilbert H)
    (S : RegularHilbert H →L[ℂ] RegularHilbert H) (hmono : Monotone A)
    (hlim : ∀ v, Tendsto (fun i => A i v) atTop (𝓝 (S v)))
    (v : RegularHilbert H) (R : ℝ) :
    Tendsto (fun i => (inner ℂ v (dualWeightCut R (A i) v)).re) atTop
      (𝓝 ((inner ℂ v (dualWeightCut R S v)).re)) := …
```

### `TGLExt.V350DualEnergyOnResolvent` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualEnergyOnResolvent.lean)

**theorem** `TGLV350.Regular.ClosedPositiveForm.minimizer_energy_identity` (proof elided · prova elidida)

> Radial stationarity at a finite-energy minimizer. This does not identify
> the entire form domain with the domain of a square root.

```lean
theorem ClosedPositiveForm.minimizer_energy_identity
    (Q : ClosedPositiveForm H) (v r : H) (hr : Q.value r ≠ ⊤)
    (hmin : ∀ w : H, ENNReal.ofReal (‖r-v‖^2) + Q.value r ≤
      ENNReal.ofReal (‖w-v‖^2) + Q.value w) :
    (Q.value r).toReal = (inner ℂ r v).re - ‖r‖^2 := …
```

**theorem** `TGLV350.Regular.dualResolvent_limit_energy_identity` (proof elided · prova elidida)

```lean
theorem dualResolvent_limit_energy_identity
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (v : RegularHilbert H) :
    (dualQuadraticIntegral A (R v)).toReal = (inner ℂ (R v) (v-R v)).re := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_inverse_parameter` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_inverse_parameter
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportOperator A R hA hR hlim).domain) :
    R (((x : dualFormSupport A hA) + dualSupportOperator A R hA hR hlim x :
      dualFormSupport A hA) : RegularHilbert H) = (x : dualFormSupport A hA) := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_domain_finite` (proof elided · prova elidida)

> Finitude is explicit, before applying ENNReal.toReal.

```lean
theorem dualSupportOperator_domain_finite
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportOperator A R hA hR hlim).domain) :
    dualQuadraticIntegral A (x : dualFormSupport A hA) < ⊤ := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_energy_identity` (proof elided · prova elidida)

> The original form and the constructed operator agree on the operator
> domain. This is still not the full square-root form-domain equality.

```lean
theorem dualSupportOperator_energy_identity
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportOperator A R hA hR hlim).domain) :
    (dualQuadraticIntegral A (x : dualFormSupport A hA)).toReal =
      (inner ℂ (x : dualFormSupport A hA) (dualSupportOperator A R hA hR hlim x)).re := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_energy_ennreal` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_energy_ennreal
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportOperator A R hA hR hlim).domain) :
    dualQuadraticIntegral A (x : dualFormSupport A hA) = ENNReal.ofReal
      (inner ℂ (x : dualFormSupport A hA) (dualSupportOperator A R hA hR hlim x)).re := …
```

### `TGLExt.V350DualFixedCore` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFixedCore.lean)

**def** `TGLV350.Regular.starCommutantAlgebra`

> The star commutant of an arbitrary set is a concrete von Neumann algebra.

```lean
def starCommutantAlgebra (S : Set (H →L[ℂ] H)) : VonNeumannAlgebra H where
  toStarSubalgebra := StarSubalgebra.centralizer ℂ S
  centralizer_centralizer' := by simp
```

**theorem** `TGLV350.Regular.dualAmbient_fixed_iff_commutes` (proof elided · prova elidida)

```lean
theorem dualAmbient_fixed_iff_commutes (s : ℝ)
    (R : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualAmbient s R = R ↔ characterMultiplier s * R = R * characterMultiplier s := …
```

**def** `TGLV350.Regular.dualFixedCore`

> N intersected with the commutant of the dual implementers, constructed
> as one star commutant. This does not identify it with the original base.

```lean
def dualFixedCore (P : TGLExt.SiteProfile) :
    VonNeumannAlgebra (RegularHilbert (TGLExt.TowerHilbert P)) :=
  starCommutantAlgebra
    (((regularCoreAlgebra P).commutant : Set
        (RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))) ∪
      Set.range (characterMultiplier (H := TGLExt.TowerHilbert P)))
```

**theorem** `TGLV350.Regular.dualFixedCore_mem_iff` (proof elided · prova elidida)

```lean
theorem dualFixedCore_mem_iff (P : TGLExt.SiteProfile)
    (R : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P)) :
    R ∈ dualFixedCore P ↔ R ∈ regularCoreAlgebra P ∧ ∀ s : ℝ, dualAmbient s R = R := …
```

**theorem** `TGLV350.Regular.amplified_factor_mem_dualFixedCore` (proof elided · prova elidida)

```lean
theorem amplified_factor_mem_dualFixedCore (P : TGLExt.SiteProfile)
    (B : TGLExt.TowerHilbert P →L[ℂ] TGLExt.TowerHilbert P)
    (hB : B ∈ TGLExt.theFactorObject P) : fibre B ∈ dualFixedCore P := …
```

**theorem** `TGLV350.Regular.dualResolvent_mem_dualFixedCore` (proof elided · prova elidida)

```lean
theorem dualResolvent_mem_dualFixedCore (P : TGLExt.SiteProfile)
    (A R : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hA : 0 ≤ A) (hmR : R ∈ regularCoreAlgebra P)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    R ∈ dualFixedCore P := …
```

**theorem** `TGLV350.Regular.exists_dualFixedFormRepresentation` (proof elided · prova elidida)

> The fixed resolvent and the full form representation share the same
> R,T,S. The output is not a pairing of unrelated existence statements.

```lean
theorem exists_dualFixedFormRepresentation (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hmem : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A) :
    ∃ R : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P),
    ∃ T S : dualFormSupport A hA →ₗ.[ℂ] dualFormSupport A hA,
      R ∈ dualFixedCore P ∧ 0 ≤ R ∧ R ≤ 1 ∧
      (∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) ∧
      T.IsClosed ∧ Dense (T.domain : Set (dualFormSupport A hA)) ∧ IsSelfAdjoint T ∧
      S.IsClosed ∧ Dense (S.domain : Set (dualFormSupport A hA)) ∧ IsSelfAdjoint S ∧
      (∀ x : S.domain, 0 ≤ (inner ℂ (x : dualFormSupport A hA) (S x)).re) ∧
      partialOperatorSquare S = T ∧
      (∀ w : RegularHilbert (TGLExt.TowerHilbert P), dualQuadraticIntegral A w < ⊤ ↔
        ∃ x : S.domain, ((x : dualFormSupport A hA) : RegularHilbert (TGLExt.TowerHilbert P)) = w) ∧
      (∀ x : S.domain, dualQuadraticIntegral A (x : dualFormSupport A hA) =
        ENNReal.ofReal (‖S x‖^2)) ∧
      (∀ u : dualFormSupport A hA, ∃ x : T.domain,
        ((x : dualFormSupport A hA) : RegularHilbert (TGLExt.TowerHilbert P)) = R u ∧
        (x : dualFormSupport A hA) + T x = u) := …
```

### `TGLExt.V350DualFixedFormAffiliation` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFixedFormAffiliation.lean)

**theorem** `TGLV350.Regular.selfadjoint_commutes_star_of_commute` (proof elided · prova elidida)

```lean
theorem selfadjoint_commutes_star_of_commute (R U : H →L[ℂ] H)
    (hR : IsSelfAdjoint R) (h : Commute R U) : Commute R (star U) := …
```

**theorem** `TGLV350.Regular.graph_transport_iff_of_left_inverse` (proof elided · prova elidida)

```lean
theorem graph_transport_iff_of_left_inverse (T : H →ₗ.[ℂ] H) (U V : H →L[ℂ] H)
    (hVU : ∀ x, V (U x) = x)
    (hU : ∀ x y, (x,y) ∈ T.graph → (U x,U y) ∈ T.graph)
    (hV : ∀ x y, (x,y) ∈ T.graph → (V x,V y) ∈ T.graph)
    (x y : H) : (U x,U y) ∈ T.graph ↔ (x,y) ∈ T.graph := …
```

**theorem** `TGLV350.Regular.dualSupportCommutingMap_star_cancel` (proof elided · prova elidida)

```lean
theorem dualSupportCommutingMap_star_cancel
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (U : unitary (RegularHilbert H →L[ℂ] RegularHilbert H)) (h : Commute R U.val)
    (hs : Commute R (star U).val) (x : dualFormSupport A hA) :
    dualSupportCommutingMap A R (star U).val hA hR hlim hs
      (dualSupportCommutingMap A R U.val hA hR hlim h x) = x := …
```

**theorem** `TGLV350.Regular.dualSupportOperator_unitary_graph_iff` (proof elided · prova elidida)

```lean
theorem dualSupportOperator_unitary_graph_iff
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (U : unitary (RegularHilbert H →L[ℂ] RegularHilbert H)) (h : Commute R U.val)
    (x y : dualFormSupport A hA) :
    (dualSupportCommutingMap A R U.val hA hR hlim h x,
      dualSupportCommutingMap A R U.val hA hR hlim h y) ∈
      (dualSupportOperator A R hA hR hlim).graph ↔
      (x,y) ∈ (dualSupportOperator A R hA hR hlim).graph := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_unitary_graph_iff` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_unitary_graph_iff
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (U : unitary (RegularHilbert H →L[ℂ] RegularHilbert H)) (h : Commute R U.val)
    (x y : dualFormSupport A hA) :
    (dualSupportCommutingMap A R U.val hA hR hlim h x,
      dualSupportCommutingMap A R U.val hA hR hlim h y) ∈
      (dualSupportSquareRoot A R hA hR hlim).graph ↔
      (x,y) ∈ (dualSupportSquareRoot A R hA hR hlim).graph := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_finite_unitary_commuting` (proof elided · prova elidida)

> Finite-energy invariance is recovered from the same root graph.
> No invariance of the form is assumed in this lemma.

```lean
theorem dualQuadraticIntegral_finite_unitary_commuting
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (U : unitary (RegularHilbert H →L[ℂ] RegularHilbert H)) (h : Commute R U.val)
    (w : RegularHilbert H) (hw : dualQuadraticIntegral A w < ⊤) :
    dualQuadraticIntegral A (U.val w) = dualQuadraticIntegral A w := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_unitary_commuting` (proof elided · prova elidida)

> The inverse unitary controls the infinite part as well: invariance is
> an equality in ENNReal on the entire ambient Hilbert space.

```lean
theorem dualQuadraticIntegral_unitary_commuting
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (U : unitary (RegularHilbert H →L[ℂ] RegularHilbert H)) (h : Commute R U.val)
    (w : RegularHilbert H) :
    dualQuadraticIntegral A (U.val w) = dualQuadraticIntegral A w := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_fixed_commutant_invariant` (proof elided · prova elidida)

> Invariance under the larger commutant of the fixed-point algebra,
> not merely under the commutant of the continuous core.

```lean
theorem dualQuadraticIntegral_fixed_commutant_invariant (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hmem : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A)
    (U : unitary (RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P)))
    (hU : ∀ B ∈ dualFixedCore P, U.val * B = B * U.val)
    (w : RegularHilbert (TGLExt.TowerHilbert P)) :
    dualQuadraticIntegral A (U.val w) = dualQuadraticIntegral A w := …
```

**def** `TGLV350.Regular.dualFixedAffiliatedPositiveForm`

> A form-valued element affiliated with the actual fixed algebra.
> Identification of that algebra with the original base remains separate.

```lean
def dualFixedAffiliatedPositiveForm (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hmem : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A) :
    AffiliatedPositiveForm (dualFixedCore P) where
  toClosedPositiveForm := dualClosedPositiveForm A hA
  unitary_commutant_invariant :=
    dualQuadraticIntegral_fixed_commutant_invariant P A hmem hA
```

**theorem** `TGLV350.Regular.dualFixedAffiliatedPositiveForm_value` (proof elided · prova elidida)

```lean
theorem dualFixedAffiliatedPositiveForm_value (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hmem : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A)
    (w : RegularHilbert (TGLExt.TowerHilbert P)) :
    (dualFixedAffiliatedPositiveForm P A hmem hA).value w = dualQuadraticIntegral A w := …
```

### `TGLExt.V350DualFixedWeightLaws` · v357 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFixedWeightLaws.lean)

**abbrev** `TGLV350.Regular.PositiveCoreInput`

> Positive bounded inputs in the same regular algebra.

```lean
abbrev PositiveCoreInput (P : TGLExt.SiteProfile) :=
  {A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
    RegularHilbert (TGLExt.TowerHilbert P) // A ∈ regularCoreAlgebra P ∧ 0 ≤ A}
```

**def** `TGLV350.Regular.PositiveCoreInput.zero`

```lean
def PositiveCoreInput.zero (P : TGLExt.SiteProfile) : PositiveCoreInput P :=
  ⟨0, (regularCoreAlgebra P).zero_mem, le_rfl⟩
```

**def** `TGLV350.Regular.PositiveCoreInput.add`

```lean
def PositiveCoreInput.add {P : TGLExt.SiteProfile}
    (A B : PositiveCoreInput P) : PositiveCoreInput P :=
  ⟨A.val+B.val, (regularCoreAlgebra P).add_mem A.property.1 B.property.1,
    add_nonneg A.property.2 B.property.2⟩
```

**def** `TGLV350.Regular.PositiveCoreInput.scale`

```lean
def PositiveCoreInput.scale {P : TGLExt.SiteProfile}
    (r : ℝ≥0) (A : PositiveCoreInput P) : PositiveCoreInput P :=
  ⟨(r : ℝ) • A.val, by
      change ((r : ℝ) : ℂ) • A.val ∈ regularCoreAlgebra P
      exact (regularCoreAlgebra P).toStarSubalgebra.smul_mem A.property.1 _,
    by
      change 0 ≤ ((r : ℝ) : ℂ) • A.val
      apply (ContinuousLinearMap.nonneg_iff_isPositive _).mpr
      exact ((ContinuousLinearMap.nonneg_iff_isPositive _).mp A.property.2).smul_of_nonneg
        (by exact_mod_cast r.property)⟩
```

**def** `TGLV350.Regular.PositiveCoreInput.conjugate`

```lean
def PositiveCoreInput.conjugate {P : TGLExt.SiteProfile}
    (A : PositiveCoreInput P)
    (B : (dualFixedCore P).toStarSubalgebra) : PositiveCoreInput P :=
  ⟨star B.val * A.val * B.val, by
      have hB := ((dualFixedCore_mem_iff P B.val).mp B.property).1
      exact (regularCoreAlgebra P).mul_mem
        ((regularCoreAlgebra P).mul_mem
          ((regularCoreAlgebra P).toStarSubalgebra.star_mem' hB) A.property.1) hB,
    star_left_conjugate_nonneg A.property.2 B.val⟩
```

**def** `TGLV350.Regular.dualFixedWeight`

> The output is the actual dual integral, now in the cone affiliated with
> the fixed algebra F. No identification F=base or semifiniteness is assumed.

```lean
def dualFixedWeight (P : TGLExt.SiteProfile) (A : PositiveCoreInput P) :
    AffiliatedPositiveForm (dualFixedCore P) :=
  dualFixedAffiliatedPositiveForm P A.val A.property.1 A.property.2
```

**theorem** `TGLV350.Regular.dualFixedWeight_value` (proof elided · prova elidida)

```lean
theorem dualFixedWeight_value (P : TGLExt.SiteProfile) (A : PositiveCoreInput P)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    (dualFixedWeight P A).value v = dualQuadraticIntegral A.val v := …
```

**theorem** `TGLV350.Regular.dualFixedWeight_zero` (proof elided · prova elidida)

```lean
theorem dualFixedWeight_zero (P : TGLExt.SiteProfile) :
    dualFixedWeight P (PositiveCoreInput.zero P) =
      AffiliatedPositiveForm.zeroForm (dualFixedCore P) := …
```

**theorem** `TGLV350.Regular.dualFixedWeight_add` (proof elided · prova elidida)

```lean
theorem dualFixedWeight_add (P : TGLExt.SiteProfile) (A B : PositiveCoreInput P) :
    dualFixedWeight P (A.add B) = (dualFixedWeight P A).addForm (dualFixedWeight P B) := …
```

**theorem** `TGLV350.Regular.dualFixedWeight_scale` (proof elided · prova elidida)

```lean
theorem dualFixedWeight_scale (P : TGLExt.SiteProfile)
    (r : ℝ≥0) (A : PositiveCoreInput P) :
    dualFixedWeight P (A.scale r) = (dualFixedWeight P A).scaleForm r := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_fixed_bimodule` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_fixed_bimodule (P : TGLExt.SiteProfile)
    (A : PositiveCoreInput P) (B : (dualFixedCore P).toStarSubalgebra)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    dualQuadraticIntegral (star B.val * A.val * B.val) v =
      dualQuadraticIntegral A.val (B.val v) := …
```

**theorem** `TGLV350.Regular.dualFixedWeight_bimodule` (proof elided · prova elidida)

> The bimodule identity holds for every B in F, not only fibre operators.

```lean
theorem dualFixedWeight_bimodule (P : TGLExt.SiteProfile)
    (A : PositiveCoreInput P) (B : (dualFixedCore P).toStarSubalgebra) :
    dualFixedWeight P (A.conjugate B) =
      (dualFixedWeight P A).conjugate B.val B.property := …
```

**theorem** `TGLV350.Regular.dualFixedWeight_mono` (proof elided · prova elidida)

```lean
theorem dualFixedWeight_mono (P : TGLExt.SiteProfile)
    (A B : PositiveCoreInput P) (hAB : A ≤ B) :
    dualFixedWeight P A ≤ dualFixedWeight P B := …
```

**theorem** `TGLV350.Regular.dualFixedWeight_faithful` (proof elided · prova elidida)

```lean
theorem dualFixedWeight_faithful (P : TGLExt.SiteProfile) (A : PositiveCoreInput P) :
    dualFixedWeight P A = AffiliatedPositiveForm.zeroForm (dualFixedCore P) ↔
      A = PositiveCoreInput.zero P := …
```

**theorem** `TGLV350.Regular.positive_internal_isLUB_nonneg` (proof elided · prova elidida)

```lean
theorem positive_internal_isLUB_nonneg (P : TGLExt.SiteProfile)
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hS : IsLUB (Set.range A) S) : 0 ≤ S := …
```

**theorem** `TGLV350.Regular.dualFixedWeight_preserves_internal_isLUB` (proof elided · prova elidida)

> Order normality as an actual least-upper-bound statement in the target
> cone. The input supremum is internal to N; its positivity is derived.

```lean
theorem dualFixedWeight_preserves_internal_isLUB (P : TGLExt.SiteProfile)
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    IsLUB (Set.range (fun i => dualFixedWeight P ⟨(A i).val, (A i).property, hpos i⟩))
      (dualFixedWeight P ⟨S.val, S.property, positive_internal_isLUB_nonneg P A S hpos hS⟩) := …
```

### `TGLExt.V350DualFormFaithfulness` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFormFaithfulness.lean)

**theorem** `TGLV350.Regular.dualQuadraticIntegrand_continuous` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegrand_continuous
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    Continuous (dualQuadraticIntegrand A v) := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_zero_iff_integrand_zero` (proof elided · prova elidida)

> Continuity and full support of Lebesgue upgrade vanishing almost everywhere
> to vanishing at every dual parameter.

```lean
theorem dualQuadraticIntegral_zero_iff_integrand_zero
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    dualQuadraticIntegral A v = 0 ↔ ∀ s, dualQuadraticIntegrand A v s = 0 := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_zero_implies_apply_zero` (proof elided · prova elidida)

> On a positive input, a zero integral cannot hide a nonzero action at s=0.

```lean
theorem dualQuadraticIntegral_zero_implies_apply_zero
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v : RegularHilbert H) (hv : dualQuadraticIntegral A v = 0) : A v = 0 := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_faithful` (proof elided · prova elidida)

> Faithfulness of the positive-input evaluation family. This is not yet a
> faithful normal semifinite trace or a constructed operator-valued weight.

```lean
theorem dualQuadraticIntegral_faithful
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    (∀ v, dualQuadraticIntegral A v = 0) ↔ A = 0 := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_detects_nonzero_positive` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_detects_nonzero_positive
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hne : A ≠ 0) :
    ∃ v, 0 < dualQuadraticIntegral A v := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_mono` (proof elided · prova elidida)

> Positivity of the operator increment gives monotonicity of every evaluation.

```lean
theorem dualQuadraticIntegral_mono
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H) (hAB : A ≤ B)
    (v : RegularHilbert H) : dualQuadraticIntegral A v ≤ dualQuadraticIntegral B v := …
```

### `TGLExt.V350DualFormNormality` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFormNormality.lean)

**theorem** `TGLV350.Regular.dualQuadraticIntegral_of_monotone_strong_limit` (proof elided · prova elidida)

> Extended integral evaluations preserve arbitrary positive monotone strong limits.
> The proof passes through finite compact cuts, not a countability assumption on the net.

```lean
theorem dualQuadraticIntegral_of_monotone_strong_limit
    (A : ι → RegularHilbert H →L[ℂ] RegularHilbert H)
    (S : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A)
    (hlim : ∀ v, Tendsto (fun i => A i v) atTop (𝓝 (S v)))
    (v : RegularHilbert H) :
    dualQuadraticIntegral S v = ⨆ i, dualQuadraticIntegral (A i) v := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_preserves_positive_isLUB` (proof elided · prova elidida)

> No strong convergence hypothesis: the bounded positive operator limit is constructed
> and identified with the given least upper bound.

```lean
theorem dualQuadraticIntegral_preserves_positive_isLUB
    (A : ι → RegularHilbert H →L[ℂ] RegularHilbert H)
    (S : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S)
    (v : RegularHilbert H) :
    dualQuadraticIntegral S v = ⨆ i, dualQuadraticIntegral (A i) v := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_preserves_internal_isLUB` (proof elided · prova elidida)

> Order normality for an internal least upper bound of any concrete von Neumann
> subalgebra of the regular representation. No ambient supremum is assumed.

```lean
theorem dualQuadraticIntegral_preserves_internal_isLUB
    (N : VonNeumannAlgebra (RegularHilbert H))
    (A : ι → N.toStarSubalgebra) (S : N.toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S)
    (v : RegularHilbert H) :
    dualQuadraticIntegral S.val v = ⨆ i, dualQuadraticIntegral (A i).val v := …
```

**theorem** `TGLV350.Regular.regularDualForm_preserves_internal_isLUB` (proof elided · prova elidida)

> The theorem applies to the same regular core, with the supremum internal to it.
> This is normality of the family of extended forms, not yet a base-valued weight.

```lean
theorem regularDualForm_preserves_internal_isLUB (P : TGLExt.SiteProfile)
    (A : ι → (regularCoreAlgebra P).toStarSubalgebra)
    (S : (regularCoreAlgebra P).toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    dualQuadraticIntegral S.val v = ⨆ i, dualQuadraticIntegral (A i).val v := …
```

### `TGLExt.V350DualFormRepresentation` · v357 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFormRepresentation.lean)

**theorem** `TGLV350.Regular.boundedPositiveSquareRoot_energy` (proof elided · prova elidida)

```lean
theorem boundedPositiveSquareRoot_energy (R : H →L[ℂ] H) (hR : 0 ≤ R) (v : H) :
    ‖boundedPositiveSquareRoot R v‖^2 = (inner ℂ (R v) v).re := …
```

**theorem** `TGLV350.Regular.resolvent_sqrt_pair_norm_sum` (proof elided · prova elidida)

```lean
theorem resolvent_sqrt_pair_norm_sum (R : H →L[ℂ] H) (hR : 0 ≤ R)
    (hone : R ≤ 1) (v : H) :
    ‖boundedPositiveSquareRoot R v‖^2 + ‖boundedPositiveSquareRoot (1-R) v‖^2 = ‖v‖^2 := …
```

**theorem** `TGLV350.Regular.resolventSquareRoot_form_lower_bound` (proof elided · prova elidida)

> The converse inclusion uses variational duality and a bounded Riesz
> extension. No finite-form-domain equality is an input.

```lean
theorem resolventSquareRoot_form_lower_bound
    (R : H →L[ℂ] H) (hR : 0 ≤ R) (hi : Function.Injective R) (hone : R ≤ 1)
    (f : H → ℝ≥0∞) (w : H) (hw : f w < ⊤)
    (hv : ∀ v : H, 2*(inner ℂ w v).re ≤
      (inner ℂ (R v) v).re + ‖w‖^2 + (f w).toReal) :
    ∃ x : (resolventSquareRoot R hR hi).domain,
      (x : H) = w ∧ ENNReal.ofReal (‖resolventSquareRoot R hR hi x‖^2) ≤ f w := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_form_lower_bound` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_form_lower_bound
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (w : dualFormSupport A hA) (hw : dualQuadraticIntegral A w < ⊤) :
    ∃ x : (dualSupportSquareRoot A R hA hR hlim).domain,
      (x : dualFormSupport A hA) = w ∧
      ENNReal.ofReal (‖dualSupportSquareRoot A R hA hR hlim x‖^2) ≤ dualQuadraticIntegral A w := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_domain_iff_finite` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_domain_iff_finite
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (w : dualFormSupport A hA) :
    w ∈ (dualSupportSquareRoot A R hA hR hlim).domain ↔ dualQuadraticIntegral A w < ⊤ := …
```

**theorem** `TGLV350.Regular.dualSupportSquareRoot_form_eq` (proof elided · prova elidida)

```lean
theorem dualSupportSquareRoot_form_eq
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (x : (dualSupportSquareRoot A R hA hR hlim).domain) :
    dualQuadraticIntegral A (x : dualFormSupport A hA) =
      ENNReal.ofReal (‖dualSupportSquareRoot A R hA hR hlim x‖^2) := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_finite_iff_squareRoot_domain` (proof elided · prova elidida)

> Extended-valued representation in the full ambient Hilbert space; vectors
> of finite energy automatically lie in the constructed support.

```lean
theorem dualQuadraticIntegral_finite_iff_squareRoot_domain
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hone : R ≤ 1)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (w : RegularHilbert H) :
    dualQuadraticIntegral A w < ⊤ ↔
      ∃ x : (dualSupportSquareRoot A R hA hR hlim).domain,
        ((x : dualFormSupport A hA) : RegularHilbert H) = w := …
```

**theorem** `TGLV350.Regular.exists_dualFormRepresentation` (proof elided · prova elidida)

> Complete form representation on the same regular construction, starting
> with a positive element of its core. No resolvent, root, or domain is an input.

```lean
theorem exists_dualFormRepresentation (P : TGLExt.SiteProfile)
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
      (∀ w : RegularHilbert (TGLExt.TowerHilbert P), dualQuadraticIntegral A w < ⊤ ↔
        ∃ x : S.domain, ((x : dualFormSupport A hA) : RegularHilbert (TGLExt.TowerHilbert P)) = w) ∧
      (∀ x : S.domain, dualQuadraticIntegral A (x : dualFormSupport A hA) =
        ENNReal.ofReal (‖S x‖^2)) ∧
      (∀ u : dualFormSupport A hA, ∃ x : T.domain,
        ((x : dualFormSupport A hA) : RegularHilbert (TGLExt.TowerHilbert P)) = R u ∧
        (x : dualFormSupport A hA) + T x = u) := …
```

### `TGLExt.V350DualFormSupport` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFormSupport.lean)

**theorem** `TGLV350.Regular.linear_coefficient_zero_of_nonnegative_quadratic` (proof elided · prova elidida)

```lean
theorem linear_coefficient_zero_of_nonnegative_quadratic (a b : ℝ) (ha : 0 ≤ a)
    (h : ∀ t : ℝ, 0 ≤ a*t^2 - 2*b*t) : b = 0 := …
```

**theorem** `TGLV350.Regular.ClosedPositiveForm.zero_minimizer_orthogonal` (proof elided · prova elidida)

> A zero minimizer is orthogonal to every finite-energy direction. This lemma
> uses arbitrary closed positive forms and does not assume a dense finite domain.

```lean
theorem ClosedPositiveForm.zero_minimizer_orthogonal (Q : ClosedPositiveForm H) (v : H)
    (hmin : ∀ w : H, ENNReal.ofReal (‖v‖^2) ≤
      ENNReal.ofReal (‖w-v‖^2) + Q.value w) : v ∈ Q.finiteDomainᗮ := …
```

**theorem** `TGLV350.Regular.dualResolvent_kernel_eq_finiteDomain_orthogonal` (proof elided · prova elidida)

> The kernel of the constructed strong limit is exactly the infinite-domain
> orthogonal part. Strong convergence is supplied by exists_dualResolvent_limit.

```lean
theorem dualResolvent_kernel_eq_finiteDomain_orthogonal
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    R.ker = (dualClosedPositiveForm A hA).finiteDomainᗮ := …
```

**theorem** `TGLV350.Regular.dualResolvent_range_closure_eq_finiteDomain_closure` (proof elided · prova elidida)

```lean
theorem dualResolvent_range_closure_eq_finiteDomain_closure
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v))) :
    R.range.topologicalClosure = (dualClosedPositiveForm A hA).finiteDomain.topologicalClosure := …
```

### `TGLExt.V350DualFormTransport` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFormTransport.lean)

**theorem** `TGLV350.Regular.operatorQuadratic_conjugate` (proof elided · prova elidida)

```lean
theorem operatorQuadratic_conjugate (A B : H →L[ℂ] H) (v : H) :
    (inner ℂ v ((star B * A * B) v)).re = (inner ℂ (B v) (A (B v))).re := …
```

**theorem** `TGLV350.Regular.dualAmbient_conjugate_fibre` (proof elided · prova elidida)

```lean
theorem dualAmbient_conjugate_fibre (s : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (B : H →L[ℂ] H) :
    dualAmbient s (star (fibre B) * A * fibre B) =
      star (fibre B) * dualAmbient s A * fibre B := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegrand_bimodule` (proof elided · prova elidida)

> Bimodule identity as equality of extended quadratic evaluations.
> It does not assume that the value has already been represented in the base cone.

```lean
theorem dualQuadraticIntegrand_bimodule
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (B : H →L[ℂ] H)
    (v : RegularHilbert H) (s : ℝ) :
    dualQuadraticIntegrand (star (fibre B) * A * fibre B) v s =
      dualQuadraticIntegrand A (fibre B v) s := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_bimodule` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_bimodule
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (B : H →L[ℂ] H)
    (v : RegularHilbert H) :
    dualQuadraticIntegral (star (fibre B) * A * fibre B) v =
      dualQuadraticIntegral A (fibre B v) := …
```

**theorem** `TGLV350.Regular.base_conjugate_mem` (proof elided · prova elidida)

```lean
theorem base_conjugate_mem (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P)) (hA : A ∈ regularCoreAlgebra P)
    (B : (TGLExt.theFactorObject P).toStarSubalgebra) :
    star (fibre B.val) * A * fibre B.val ∈ regularCoreAlgebra P := …
```

**def** `TGLV350.Regular.dualBaseConjugatedForm`

> The conjugated input is positive in the same algebra.

```lean
def dualBaseConjugatedForm (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) (hpos : 0 ≤ A)
    (B : (TGLExt.theFactorObject P).toStarSubalgebra) :
    AffiliatedPositiveForm (regularCoreAlgebra P) :=
  dualAffiliatedPositiveForm P (star (fibre B.val) * A * fibre B.val)
    (base_conjugate_mem P A hA B) (star_left_conjugate_nonneg hpos _)
```

**theorem** `TGLV350.Regular.dualBaseConjugatedForm_value` (proof elided · prova elidida)

```lean
theorem dualBaseConjugatedForm_value (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
      RegularHilbert (TGLExt.TowerHilbert P))
    (hA : A ∈ regularCoreAlgebra P) (hpos : 0 ≤ A)
    (B : (TGLExt.theFactorObject P).toStarSubalgebra)
    (v : RegularHilbert (TGLExt.TowerHilbert P)) :
    (dualBaseConjugatedForm P A hA hpos B).value v =
      (dualAffiliatedPositiveForm P A hA hpos).value (fibre B.val v) := …
```

**theorem** `TGLV350.Regular.dualAmbient_commute` (proof elided · prova elidida)

```lean
theorem dualAmbient_commute (s r : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualAmbient s (dualAmbient r A) = dualAmbient r (dualAmbient s A) := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegrand_transport` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegrand_transport (r : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H)
    (v : RegularHilbert H) (s : ℝ) :
    dualQuadraticIntegrand (dualAmbient r A) v s =
      dualQuadraticIntegrand A (characterMultiplier (-r) v) s := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_transport` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_transport (r : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    dualQuadraticIntegral (dualAmbient r A) v =
      dualQuadraticIntegral A (characterMultiplier (-r) v) := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_vector_dual_invariant` (proof elided · prova elidida)

> The output form is fixed by the implemented dual transport, including infinity.

```lean
theorem dualQuadraticIntegral_vector_dual_invariant (r : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    dualQuadraticIntegral A (characterMultiplier r v) = dualQuadraticIntegral A v := …
```

**theorem** `TGLV350.Regular.dualFiniteDomain_dual_invariant` (proof elided · prova elidida)

```lean
theorem dualFiniteDomain_dual_invariant (r : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v : RegularHilbert H) :
    characterMultiplier r v ∈ (dualClosedPositiveForm A hA).finiteDomain ↔
      v ∈ (dualClosedPositiveForm A hA).finiteDomain := …
```

### `TGLExt.V350DualFormVariationalBound` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualFormVariationalBound.lean)

**theorem** `TGLV350.Regular.inner_norm_bound_of_variational_bound` (proof elided · prova elidida)

> The complex phase is tested as well as the real scaling; a bound on the
> real part alone is not silently substituted for the modulus.

```lean
theorem inner_norm_bound_of_variational_bound (B : H →L[ℂ] H) (w : H)
    (c : ℝ) (hc : 0 ≤ c)
    (h : ∀ v : H, 2*(inner ℂ w v).re ≤ ‖B v‖^2 + c) (v : H) :
    ‖inner ℂ w v‖ ≤ Real.sqrt c * ‖B v‖ := …
```

**theorem** `TGLV350.Regular.exists_preimage_of_inner_bound` (proof elided · prova elidida)

> Construct the preimage via a bounded extension and Riesz. The dense range,
> self-adjointness, and optimal bound are explicit inputs.

```lean
theorem exists_preimage_of_inner_bound (B : H →L[ℂ] H) (hB : IsSelfAdjoint B)
    (hd : DenseRange B) (w : H) (c : ℝ) (hc : 0 ≤ c)
    (hb : ∀ v : H, ‖inner ℂ w v‖ ≤ c * ‖B v‖) :
    ∃ z : H, B z = w ∧ ‖z‖ ≤ c := …
```

**theorem** `TGLV350.Regular.dualResolvent_variational_dual_bound` (proof elided · prova elidida)

> A finite-energy vector bounds the dual quadratic expression. Both
> energies are proved finite before applying ENNReal.toReal.

```lean
theorem dualResolvent_variational_dual_bound
    (A R : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (hlim : ∀ v, Tendsto (fun n => dualCutResolvent n A v) atTop (𝓝 (R v)))
    (w : RegularHilbert H) (hw : dualQuadraticIntegral A w < ⊤)
    (v : RegularHilbert H) :
    2*(inner ℂ w v).re ≤ (inner ℂ (R v) v).re +
      ‖w‖^2 + (dualQuadraticIntegral A w).toReal := …
```

### `TGLExt.V350DualOrbitRepresentation` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualOrbitRepresentation.lean)

**def** `TGLV350.Regular.dualOrbitRepresentation`

> The bounded dual field is a genuine unital star representation on the
> outer L² space, independently of any choice of finite-weight domain.

```lean
def dualOrbitRepresentation : (RegularHilbert H →L[ℂ] RegularHilbert H) →⋆ₐ[ℂ]
    (RegularHilbert (RegularHilbert H) →L[ℂ] RegularHilbert (RegularHilbert H)) where …
```

**theorem** `TGLV350.Regular.dualOrbitRepresentation_scalar_apply` (proof elided · prova elidida)

```lean
theorem dualOrbitRepresentation_scalar_apply (c : ℂ)
    (v : RegularHilbert (RegularHilbert H)) :
    dualOrbitRepresentation (c • (1 : RegularHilbert H →L[ℂ] _)) v = c • v := …
```

### `TGLExt.V350DualOrbitStrongLimits` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualOrbitStrongLimits.lean)

**def** `TGLV350.Regular.dualCharacterField`

```lean
def dualCharacterField (a : ℝ) : StrongIntegral.Family (H := RegularHilbert H) where
  op s := characterMultiplier (a*s)
  continuous_apply v := (characterMultiplier_strongly_continuous v).comp
    (continuous_const.mul continuous_id)
  bound := 1
  bound_nonneg := zero_le_one
  norm_bound s := ContinuousLinearMap.opNorm_le_bound _ zero_le_one (fun v => by
    rw [characterMultiplier_norm,one_mul])
```

**theorem** `TGLV350.Regular.dualOrbit_factorization` (proof elided · prova elidida)

> The varying dual field is a fixed conjugation of a constant-fibre lift.
> This identity allows arbitrary bounded strong nets, without exchanging an
> uncountable intersection of conull sets with a net limit.

```lean
theorem dualOrbit_factorization (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualOrbitRepresentation A = operatorFieldLift (dualCharacterField 1) *
      fibre A * operatorFieldLift (dualCharacterField (-1)) := …
```

**theorem** `TGLV350.Regular.dualOrbit_tendsto_of_uniformly_bounded` (proof elided · prova elidida)

```lean
theorem dualOrbit_tendsto_of_uniformly_bounded {ι : Type*} {l : Filter ι}
    (T : ι → (RegularHilbert H →L[ℂ] RegularHilbert H))
    (S : RegularHilbert H →L[ℂ] RegularHilbert H) (C : ℝ)
    (hbound : ∀ i, ‖T i‖ ≤ C)
    (hT : ∀ v, Tendsto (fun i => T i v) l (𝓝 (S v)))
    (f : RegularHilbert (RegularHilbert H)) :
    Tendsto (fun i => dualOrbitRepresentation (T i) f) l
      (𝓝 (dualOrbitRepresentation S f)) := …
```

### `TGLExt.V350DualOrbitVonNeumann` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualOrbitVonNeumann.lean)

**theorem** `TGLV350.Regular.dualCharacterField_lift_star` (proof elided · prova elidida)

```lean
theorem dualCharacterField_lift_star (a : ℝ) :
    star (operatorFieldLift (dualCharacterField (H := H) a)) =
      operatorFieldLift (dualCharacterField (-a)) := …
```

**theorem** `TGLV350.Regular.dualCharacterField_lift_mul` (proof elided · prova elidida)

```lean
theorem dualCharacterField_lift_mul (a b : ℝ) :
    operatorFieldLift (dualCharacterField (H := H) a) *
      operatorFieldLift (dualCharacterField b) = operatorFieldLift (dualCharacterField (a+b)) := …
```

**theorem** `TGLV350.Regular.dualCharacterField_lift_zero` (proof elided · prova elidida)

```lean
theorem dualCharacterField_lift_zero :
    operatorFieldLift (dualCharacterField (H := H) 0) = 1 := …
```

**def** `TGLV350.Regular.dualOrbitImplementer`

```lean
def dualOrbitImplementer :
    unitary (RegularHilbert (RegularHilbert H) →L[ℂ] RegularHilbert (RegularHilbert H)) :=
  ⟨operatorFieldLift (dualCharacterField 1),by
    rw [Unitary.mem_iff]
    constructor <;>
      simp only [dualCharacterField_lift_star,dualCharacterField_lift_mul,
        neg_add_cancel,add_neg_cancel,dualCharacterField_lift_zero]⟩
```

**def** `TGLV350.Regular.dualOrbitConjugation`

```lean
def dualOrbitConjugation :
    (RegularHilbert (RegularHilbert H) →L[ℂ] RegularHilbert (RegularHilbert H)) ≃⋆ₐ[ℂ]
      (RegularHilbert (RegularHilbert H) →L[ℂ] RegularHilbert (RegularHilbert H)) :=
  Unitary.conjStarAlgAut ℂ _ (dualOrbitImplementer (H := H))
```

**theorem** `TGLV350.Regular.dualOrbitConjugation_fibre` (proof elided · prova elidida)

```lean
theorem dualOrbitConjugation_fibre (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualOrbitConjugation (H := H) (fibre A) = dualOrbitRepresentation A := …
```

**theorem** `TGLV350.Regular.dualOrbitConjugation_image` (proof elided · prova elidida)

```lean
theorem dualOrbitConjugation_image (N : VonNeumannAlgebra (RegularHilbert H)) :
    dualOrbitConjugation (H := H) '' (fibre '' (N : Set (RegularHilbert H →L[ℂ] RegularHilbert H))) =
      dualOrbitRepresentation (H := H) '' (N : Set (RegularHilbert H →L[ℂ] RegularHilbert H)) := …
```

**def** `TGLV350.Regular.dualOrbitVonNeumann`

```lean
def dualOrbitVonNeumann (N : VonNeumannAlgebra (RegularHilbert H)) :
    VonNeumannAlgebra (RegularHilbert (RegularHilbert H)) :=
  generatedAlgebra (dualOrbitRepresentation ''
    (N : Set (RegularHilbert H →L[ℂ] RegularHilbert H)))
```

**theorem** `TGLV350.Regular.mem_dualOrbitVonNeumann_iff` (proof elided · prova elidida)

```lean
theorem mem_dualOrbitVonNeumann_iff (N : VonNeumannAlgebra (RegularHilbert H))
    (B : RegularHilbert (RegularHilbert H) →L[ℂ] RegularHilbert (RegularHilbert H)) :
    B ∈ dualOrbitVonNeumann (H := H) N ↔ ∃ A ∈ N, B = dualOrbitRepresentation (H := H) A := …
```

### `TGLExt.V350DualQuadraticLaws` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350DualQuadraticLaws.lean)

**theorem** `TGLV350.Regular.operatorQuadratic_smul` (proof elided · prova elidida)

```lean
theorem operatorQuadratic_smul (A : H →L[ℂ] H) (v : H) (c : ℂ) :
    (inner ℂ (c • v) (A (c • v))).re = ‖c‖^2 * (inner ℂ v (A v)).re := …
```

**theorem** `TGLV350.Regular.operatorQuadratic_parallelogram` (proof elided · prova elidida)

```lean
theorem operatorQuadratic_parallelogram (A : H →L[ℂ] H) (v w : H) :
    (inner ℂ (v+w) (A (v+w))).re + (inner ℂ (v-w) (A (v-w))).re =
      2 * (inner ℂ v (A v)).re + 2 * (inner ℂ w (A w)).re := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegrand_smul_vector` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegrand_smul_vector
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) (c : ℂ)
    (s : ℝ) :
    dualQuadraticIntegrand A (c • v) s =
      ENNReal.ofReal (‖c‖^2) * dualQuadraticIntegrand A v s := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_smul_vector` (proof elided · prova elidida)

> Homogeneity in the vector, including c=0 and integral value infinity.

```lean
theorem dualQuadraticIntegral_smul_vector
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) (c : ℂ) :
    dualQuadraticIntegral A (c • v) =
      ENNReal.ofReal (‖c‖^2) * dualQuadraticIntegral A v := …
```

**theorem** `TGLV350.Regular.dualAmbient_real_smul` (proof elided · prova elidida)

```lean
theorem dualAmbient_real_smul (s r : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualAmbient s (r • A) = r • dualAmbient s A := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegrand_smul_operator` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegrand_smul_operator (r : ℝ) (hr : 0 ≤ r)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) (s : ℝ) :
    dualQuadraticIntegrand (r • A) v s =
      ENNReal.ofReal r * dualQuadraticIntegrand A v s := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_smul_operator` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_smul_operator (r : ℝ) (hr : 0 ≤ r)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H) :
    dualQuadraticIntegral (r • A) v = ENNReal.ofReal r * dualQuadraticIntegral A v := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegrand_parallelogram` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegrand_parallelogram
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v w : RegularHilbert H) (s : ℝ) :
    dualQuadraticIntegrand A (v+w) s + dualQuadraticIntegrand A (v-w) s =
      2 * dualQuadraticIntegrand A v s + 2 * dualQuadraticIntegrand A w s := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_parallelogram` (proof elided · prova elidida)

> The parallelogram law is proved in ENNReal without subtracting infinities.

```lean
theorem dualQuadraticIntegral_parallelogram
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v w : RegularHilbert H) :
    dualQuadraticIntegral A (v+w) + dualQuadraticIntegral A (v-w) =
      2 * dualQuadraticIntegral A v + 2 * dualQuadraticIntegral A w := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_add_vector_le` (proof elided · prova elidida)

```lean
theorem dualQuadraticIntegral_add_vector_le
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (v w : RegularHilbert H) :
    dualQuadraticIntegral A (v+w) ≤
      2 * dualQuadraticIntegral A v + 2 * dualQuadraticIntegral A w := …
```

**theorem** `TGLV350.Regular.dualCutEvaluation_continuous` (proof elided · prova elidida)

```lean
theorem dualCutEvaluation_continuous (R : ℝ)
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    Continuous (fun v : RegularHilbert H => ENNReal.ofReal dualHaarFactor *
      ENNReal.ofReal (inner ℂ v (dualWeightCut R A v)).re) := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_lowerSemicontinuous` (proof elided · prova elidida)

> Lower semicontinuity follows from the actual increasing finite-cut representation.

```lean
theorem dualQuadraticIntegral_lowerSemicontinuous
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A) :
    LowerSemicontinuous (dualQuadraticIntegral A) := …
```

