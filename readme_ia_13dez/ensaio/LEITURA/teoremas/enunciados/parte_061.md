<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 61 of 138 · parte 61 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_060.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_062.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.V354PositiveTraceReader` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354PositiveTraceReader.lean)

**def** `TGLV350.Regular.positiveTraceReader`

> Total reader required by ContinuousCornerWitness's old signature.
> It agrees with A1 on EVERY positive input. The value zero outside that cone
> is a reader convention, NOT a cyclic trace on the whole ring.

```lean
def positiveTraceReader (P : SiteProfile)
    (a : (regularCoreAlgebra P).toStarSubalgebra) : ENNReal := by
  classical
  exact if h : 0 ≤ a.val then scalarInverseLimitWeight P ⟨a.val,a.property,h⟩ else 0
```

**theorem** `TGLV350.Regular.positiveTraceReader_positive` (proof elided · prova elidida)

```lean
theorem positiveTraceReader_positive (P : SiteProfile) (a : PositiveCoreInput P) :
    positiveTraceReader P ⟨a.val,a.property.1⟩ = scalarInverseLimitWeight P a := …
```

**def** `TGLV350.Regular.regularContinuousCorner`

> The existing corner consumer, with all its positive readings anchored to
> A1. This is not ContinuousCoreData: no global cyclicity is asserted for the reader.

```lean
def regularContinuousCorner (P : SiteProfile) : ContinuousCornerWitness where …
```

**theorem** `TGLV350.Regular.regularContinuousCorner_readings` (proof elided · prova elidida)

> An actual term of the old corner interface, without a witness premise.
> The already proved corner laws supply the normalized readings.

```lean
theorem regularContinuousCorner_readings (P : SiteProfile) :
    (regularContinuousCorner P).normalizedTrace (regularContinuousCorner P).P = 1 ∧
    (regularContinuousCorner P).normalizedTrace (regularContinuousCorner P).Pplus = 1/2 ∧
    (regularContinuousCorner P).normalizedTrace (regularContinuousCorner P).Pminus = 1/2 := …
```

**theorem** `TGLV350.Regular.regularMinimalLock_breuer_kernel` (proof elided · prova elidida)

> Genuine A1 trace on the zero spectral projection of the constructed
> affiliated minimal representative. No finite Hilbert rank is used.

```lean
theorem regularMinimalLock_breuer_kernel (P : SiteProfile) :
    ∃ p : PositiveCoreInput P,
      p.val = (regularMinimalLock P).ker.starProjection ∧
      scalarInverseLimitWeight P p = 1 ∧
      0 < scalarInverseLimitWeight P p ∧ scalarInverseLimitWeight P p < ⊤ := …
```

### `TGLExt.V354PositiveTraceTransport` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354PositiveTraceTransport.lean)

**theorem** `TGLV354.TraceCompletion.transport_square_pair` (proof elided · prova elidida)

```lean
private theorem transport_square_pair {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) (p q u : N.toStarSubalgebra) (hq : 0 ≤ q.val)
    (htransport : p.val = u.val*q.val*star u.val)
    (hsupport : (star u.val*u.val)*q.val = q.val) :
    ∃ a : N.toStarSubalgebra,
      star a.val*a.val=q.val ∧ a.val*star a.val=p.val := …
```

**theorem** `TGLV354.TraceCompletion.scalarTrace_transport_of_support` (proof elided · prova elidida)

> The final analytic step consumes A1 quadratic traciality, not a hypothetical
> cyclic trace. The transporting operator belongs to the SAME core.

```lean
theorem scalarTrace_transport_of_support (P : SiteProfile)
    (p q : PositiveCoreInput P) (u : (regularCoreAlgebra P).toStarSubalgebra)
    (htransport : p.val = u.val*q.val*star u.val)
    (hsupport : (star u.val*u.val)*q.val = q.val) :
    scalarInverseLimitWeight P p = scalarInverseLimitWeight P q := …
```

### `TGLExt.V354ProjectionTraceSubadditivity` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354ProjectionTraceSubadditivity.lean)

**theorem** `TGLV354.projection_join_comparison` (proof elided · prova elidida)

> The polar factor of (1-q)p gives the Kaplansky comparison needed for subadditivity.

```lean
theorem projection_join_comparison (N : VonNeumannAlgebra H) (p q : CoreProjection N) :
    ∃ u : H →L[ℂ] H, u ∈ N ∧
      star u*u ≤ p.operator ∧ u*star u = (p ⊔ q).operator-q.operator := …
```

**theorem** `TGLV354.coreProjectionTrace_subadd` (proof elided · prova elidida)

> Subadditivity uses the actual A1 trace and a partial isometry in the same N.

```lean
theorem coreProjectionTrace_subadd (P : SiteProfile)
    (p q : CoreProjection (regularCoreAlgebra P)) :
    (coreProjectionTrace P).tau (p ⊔ q) ≤
      (coreProjectionTrace P).tau p + (coreProjectionTrace P).tau q := …
```

**def** `TGLV354.coreProjectionTraceSubadditive`

> The legacy subadditive interface is now instantiated on all projections of N.

```lean
def coreProjectionTraceSubadditive (P : SiteProfile) :
    SubadditiveTraceData (CoreProjection (regularCoreAlgebra P)) where
  toSemifiniteTraceData := coreProjectionTrace P
  subadd := coreProjectionTrace_subadd P
```

### `TGLExt.V354RegularLegacyWitness` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354RegularLegacyWitness.lean)

**def** `TGLV354.TraceCompletion.regularLegacyCore`

> The old signature is inhabited without weakening its cyclicity field.
> The total ENNReal reader restricts exactly to the previously constructed A1
> trace on the positive cone; global complex linearity is not asserted.

```lean
def regularLegacyCore : ContinuousCoreData theSpecificAQFTWitness towerWedgeData where
  Core := (regularCoreAlgebra mixProfile).toStarSubalgebra
  embedding := regularCoreEmbedding mixProfile
  embedding_injective := regularCoreEmbedding_injective mixProfile
  dualAction := regularDualAction mixProfile
  dualAction_zero := regularDualAction_zero mixProfile
  dualAction_add := regularDualAction_add mixProfile
  canonicalTrace := cyclicTraceCandidate mixProfile
  trace_zero := cyclicTraceCandidate_zero mixProfile
  trace_tracial := cyclicTraceCandidate_cyclic mixProfile
  trace_star := cyclicTraceCandidate_star mixProfile
  trace_dual_scaling := cyclicTraceCandidate_dual mixProfile
```

**def** `TGLV354.TraceCompletion.regularLegacyThreeLocks`

> Existing CoreSupport constructor, applied to the already constructed
> finite support and equal faces on this same core and A1 trace.

```lean
def regularLegacyThreeLocks :
    ThreeLocksCoreData theSpecificAQFTWitness towerWedgeData regularLegacyCore := …
```

**theorem** `TGLV354.TraceCompletion.regularLegacyThreeLocks_concrete` (proof elided · prova elidida)

> The packaged fields are literally the support and bounded minimal operator
> whose graph affiliation and relative gap were already proved in A2.

```lean
theorem regularLegacyThreeLocks_concrete :
    (regularLegacyThreeLocks.PF : (regularCoreAlgebra mixProfile).toStarSubalgebra).val =
      (regularFiniteSupport mixProfile).val ∧
    (regularLegacyThreeLocks.H3Lt : (regularCoreAlgebra mixProfile).toStarSubalgebra).val =
      regularMinimalLock mixProfile := …
```

**def** `TGLV354.TraceCompletion.regularModularRealization`

> The exact dependent legacy realization. The wedge and infinite-Hilbert
> suppliers are reused unchanged; this is not a new Bisognano-Wichmann theorem.

```lean
def regularModularRealization : TGLModularRealization theSpecificAQFTWitness where
  infiniteHilbert := witnessV3_infinite
  modular := towerWedgeData
  core := regularLegacyCore
  threeLocks := regularLegacyThreeLocks
```

**def** `TGLV354.TraceCompletion.regularFullWitness`

> A term of the existing dependent-sum type, not merely Nonempty or a flag.
> Its scope is the constructed minimal lock and the existing formal wedge data.

```lean
def regularFullWitness : FullTGLWitness :=
  ⟨theSpecificAQFTWitness,regularModularRealization⟩
```

### `TGLExt.V354RegularMatrixCorner` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354RegularMatrixCorner.lean)

**theorem** `TGLV350.Regular.regularCore_matrix_corner` (proof elided · prova elidida)

> The first matrix site supplies a nonzero corner and a partial isometry
> into an orthogonal corner of the SAME regular representation. No trace
> finiteness is asserted for the full matrix-site projection.

```lean
theorem regularCore_matrix_corner (P : SiteProfile) :
    ∃ (e : PositiveCoreInput P)
      (v : (regularCoreAlgebra P).toStarSubalgebra),
      IsStarProjection e.val ∧ e ≠ PositiveCoreInput.zero P ∧
      star v.val * v.val = e.val ∧ e.val * v.val = 0 := …
```

### `TGLExt.V354RegularSupport` · v357 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354RegularSupport.lean)

**def** `TGLV350.Regular.regularNormalizedFaces`

> Actual choices from the constructed normalized split, not witness inputs.

```lean
def regularNormalizedFaces (P : SiteProfile) :
    {qr : PositiveCoreInput P × PositiveCoreInput P //
      IsStarProjection qr.1.val ∧ IsStarProjection qr.2.val ∧ qr.1.val*qr.2.val=0 ∧
      scalarInverseLimitWeight P (qr.1.add qr.2) = 1 ∧
      scalarInverseLimitWeight P qr.1 = scalarInverseLimitWeight P qr.2} := by
  let q := Classical.choose (scalarTrace_normalized_split_exists P)
  let r := Classical.choose (Classical.choose_spec (scalarTrace_normalized_split_exists P))
  exact ⟨(q,r),Classical.choose_spec
    (Classical.choose_spec (scalarTrace_normalized_split_exists P))⟩
```

**def** `TGLV350.Regular.regularFiniteSupport`

```lean
def regularFiniteSupport (P : SiteProfile) : PositiveCoreInput P :=
  (regularNormalizedFaces P).val.1.add (regularNormalizedFaces P).val.2
```

**theorem** `TGLV350.Regular.regularFiniteSupport_projection` (proof elided · prova elidida)

```lean
theorem regularFiniteSupport_projection (P : SiteProfile) :
    IsStarProjection (regularFiniteSupport P).val := …
```

**theorem** `TGLV350.Regular.regularFiniteSupport_trace` (proof elided · prova elidida)

```lean
theorem regularFiniteSupport_trace (P : SiteProfile) :
    scalarInverseLimitWeight P (regularFiniteSupport P) = 1 := …
```

**theorem** `TGLV350.Regular.regularFiniteSupport_ne_zero` (proof elided · prova elidida)

```lean
theorem regularFiniteSupport_ne_zero (P : SiteProfile) :
    (regularFiniteSupport P).val ≠ 0 := …
```

**def** `TGLV350.Regular.regularMinimalLock`

> CoreSupport's minimal representative, now with constructed support. This
> bounded representative is not identified with an unrelated microscopic operator.

```lean
def regularMinimalLock (P : SiteProfile) :
    RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P) :=
  1-(regularFiniteSupport P).val
```

**theorem** `TGLV350.Regular.regularMinimalLock_mem` (proof elided · prova elidida)

```lean
theorem regularMinimalLock_mem (P : SiteProfile) :
    regularMinimalLock P ∈ regularCoreAlgebra P := …
```

**theorem** `TGLV350.Regular.regularMinimalLock_selfadjoint` (proof elided · prova elidida)

```lean
theorem regularMinimalLock_selfadjoint (P : SiteProfile) :
    IsSelfAdjoint (regularMinimalLock P) := …
```

**theorem** `TGLV350.Regular.regularMinimalLock_annihilation` (proof elided · prova elidida)

```lean
theorem regularMinimalLock_annihilation (P : SiteProfile) :
    (regularFiniteSupport P).val * regularMinimalLock P = 0 := …
```

**theorem** `TGLV350.Regular.regularMinimalLock_maximal` (proof elided · prova elidida)

```lean
theorem regularMinimalLock_maximal (P : SiteProfile)
    (r : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hr : r * regularMinimalLock P = 0) : r * (regularFiniteSupport P).val = r := …
```

**theorem** `TGLV350.Regular.regularMinimalLock_ker` (proof elided · prova elidida)

```lean
theorem regularMinimalLock_ker (P : SiteProfile) :
    (regularMinimalLock P).ker = (regularFiniteSupport P).val.range := …
```

**theorem** `TGLV350.Regular.regularMinimalLock_spectral_zero` (proof elided · prova elidida)

> Literal Hilbert projection of the zero spectral subspace.

```lean
theorem regularMinimalLock_spectral_zero (P : SiteProfile) :
    (regularMinimalLock P).ker.starProjection = (regularFiniteSupport P).val := …
```

**theorem** `TGLV350.Regular.regularMinimalLock_relative_gap` (proof elided · prova elidida)

> Unit relative gap on the orthogonal complement of the kernel.

```lean
theorem regularMinimalLock_relative_gap (P : SiteProfile)
    (x : RegularHilbert (TowerHilbert P)) (hx : x ∈ (regularMinimalLock P).kerᗮ) :
    ‖regularMinimalLock P x‖ = ‖x‖ := …
```

**def** `TGLV350.Regular.regularMinimalLockGraph`

> Full-domain graph of the bounded minimal representative.

```lean
def regularMinimalLockGraph (P : SiteProfile) := (regularMinimalLock P).toPMap ⊤
```

**theorem** `TGLV350.Regular.regularMinimalLockGraph_selfadjoint` (proof elided · prova elidida)

```lean
theorem regularMinimalLockGraph_selfadjoint (P : SiteProfile) :
    IsSelfAdjoint (regularMinimalLockGraph P) := …
```

**theorem** `TGLV350.Regular.regularMinimalLockGraph_closed` (proof elided · prova elidida)

```lean
theorem regularMinimalLockGraph_closed (P : SiteProfile) :
    (regularMinimalLockGraph P).IsClosed := …
```

**theorem** `TGLV350.Regular.regularMinimalLockGraph_domain` (proof elided · prova elidida)

```lean
theorem regularMinimalLockGraph_domain (P : SiteProfile) :
    (regularMinimalLockGraph P).domain = ⊤ := …
```

**theorem** `TGLV350.Regular.regularMinimalLockGraph_affiliated` (proof elided · prova elidida)

> Affiliation by invariance of the actual graph under every bounded member
> of the commutant. The domain is all H, explicitly recorded above.

```lean
theorem regularMinimalLockGraph_affiliated (P : SiteProfile)
    (B : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hB : B ∈ (regularCoreAlgebra P).commutant)
    (x y : RegularHilbert (TowerHilbert P))
    (hxy : (x,y) ∈ (regularMinimalLockGraph P).graph) :
    (B x,B y) ∈ (regularMinimalLockGraph P).graph := …
```

### `TGLExt.V354RegularSusy` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354RegularSusy.lean)

**def** `TGLV354.regularSupportProjection`

> The A2 support, placed in the full concrete projection lattice.

```lean
def regularSupportProjection (P : SiteProfile) : CoreProjection (regularCoreAlgebra P) :=
  CoreProjection.ofOperator (regularCoreAlgebra P) (regularFiniteSupport P).val
    (regularFiniteSupport_projection P) (regularFiniteSupport P).property.1
```

**theorem** `TGLV354.regularSupportProjection_operator` (proof elided · prova elidida)

```lean
private theorem regularSupportProjection_operator (P : SiteProfile) :
    (regularSupportProjection P).operator=(regularFiniteSupport P).val := …
```

**theorem** `TGLV354.regularSupportProjection_trace` (proof elided · prova elidida)

```lean
private theorem regularSupportProjection_trace (P : SiteProfile) :
    (coreProjectionTraceSubadditive P).tau (regularSupportProjection P)=1 := …
```

**def** `TGLV354.regularSusyData`

> Concrete bounded representative: D=Hmin, D0=1, perturbation support=PF.
> The data use the same N and A1 trace; no microscopic identification is asserted.

```lean
def regularSusyData (P : SiteProfile) :
    SusyRelativeData (CoreProjection (regularCoreAlgebra P)) (coreProjectionTraceSubadditive P) where …
```

**theorem** `TGLV354.regularSusy_gives_breuer` (proof elided · prova elidida)

> The actual legacy consumer fires, with all lattice and trace data constructed.

```lean
theorem regularSusy_gives_breuer (P : SiteProfile) :
    0 < (coreProjectionTraceSubadditive P).tau (regularSusyData P).ker ∧
      (coreProjectionTraceSubadditive P).tau (regularSusyData P).ker < ⊤ := …
```

**theorem** `TGLV354.regularSusy_operator_identifications` (proof elided · prova elidida)

> Concrete identities and the A2 gap accompany the certificate; names alone do not identify operators.

```lean
theorem regularSusy_operator_identifications (P : SiteProfile) :
    (regularSusyData P).ker.operator=(regularMinimalLock P).ker.starProjection ∧
    (regularSusyData P).gapD.operator=(regularMinimalLock P).ker.starProjection ∧
    (regularSusyData P).gapD0.operator=
      (1 : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P)).ker.starProjection ∧
    (regularSusyData P).diff.operator=1-regularMinimalLock P ∧
    (∀ x ∈ (regularMinimalLock P).kerᗮ, ‖regularMinimalLock P x‖=‖x‖) ∧
    (coreProjectionTraceSubadditive P).tau (regularSusyData P).ker=1 := …
```

### `TGLExt.V354SelfAdjointPowerKernel` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354SelfAdjointPowerKernel.lean)

**theorem** `TGLV354.TraceCompletion.selfAdjoint_pow_ker` (proof elided · prova elidida)

> General Hilbert-space kernel identity, with no finite-rank hypothesis.
> It supplies the support comparison for positive shift-related operators.

```lean
theorem selfAdjoint_pow_ker (A : H →L[ℂ] H) (hA : IsSelfAdjoint A)
    (n : ℕ) (hn : 0 < n) : (A ^ n).ker = A.ker := …
```

**theorem** `TGLV354.TraceCompletion.selfAdjoint_pow_closedRange` (proof elided · prova elidida)

```lean
theorem selfAdjoint_pow_closedRange (A : H →L[ℂ] H) (hA : IsSelfAdjoint A)
    (n : ℕ) (hn : 0 < n) :
    (A ^ n).range.topologicalClosure = A.range.topologicalClosure := …
```

**theorem** `TGLV354.TraceCompletion.selfAdjoint_factor_supports` (proof elided · prova elidida)

> The support inclusions use the actual factorization witnesses. They do not
> assert equality of the polar supports with the two positive supports.

```lean
theorem selfAdjoint_factor_supports (A B r s : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (n : ℕ) (hn : 0 < n) (hArs : A ^ n = r*s) (hBsr : B ^ n = s*r) :
    r.ker ≤ B.ker ∧ A.range.topologicalClosure ≤ r.range.topologicalClosure := …
```

### `TGLExt.V354SpectralThreshold` · v357 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354SpectralThreshold.lean)

**theorem** `TGLV350.Regular.positive_operator_has_threshold_projection` (proof elided · prova elidida)

> A threshold projection is obtained from the kernel of the negative part.
> Its lower bound, rather than Hilbert rank, will control the semifinite trace.

```lean
theorem positive_operator_has_threshold_projection {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (M : VonNeumannAlgebra H) (X : H →L[ℂ] H)
    (hXm : X ∈ M) (hX : 0 ≤ X) (hXne : X ≠ 0) :
    ∃ (epsilon : ℝ) (q : H →L[ℂ] H), 0 < epsilon ∧
      IsStarProjection q ∧ q ∈ M ∧ q ≠ 0 ∧ epsilon • q ≤ X := …
```

**theorem** `TGLV350.Regular.scalarTrace_finite_subprojection_exists` (proof elided · prova elidida)

> Finiteness is obtained for A1's trace from its own finite positive seed.
> No projection, spectral witness or finite Hilbert dimension is an input.

```lean
theorem scalarTrace_finite_subprojection_exists (P : SiteProfile)
    (e : PositiveCoreInput P) (heproj : IsStarProjection e.val)
    (hene : e ≠ PositiveCoreInput.zero P) :
    ∃ q : PositiveCoreInput P, IsStarProjection q.val ∧
      0 < scalarInverseLimitWeight P q ∧ scalarInverseLimitWeight P q < ⊤ ∧
      q.val * e.val = q.val := …
```

### `TGLExt.V354TraceReaderWall` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354TraceReaderWall.lean)

**theorem** `TGLV350.Regular.positiveTraceReader_not_cyclic` (proof elided · prova elidida)

> Zero extension of A1's positive trace is NOT a cyclic function on all N.
> This wall prevents the corner reader from being silently reused as the
> canonicalTrace field of legacy ContinuousCoreData. It does not prove that
> every possible compatible total extension is impossible.

```lean
theorem positiveTraceReader_not_cyclic (P : SiteProfile) :
    ¬ ∀ x y : (regularCoreAlgebra P).toStarSubalgebra,
      positiveTraceReader P (x*y) = positiveTraceReader P (y*x) := …
```

### `TGLExt.V354TraceShiftEquivalence` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V354TraceShiftEquivalence.lean)

**def** `TGLV354.TraceCompletion.ShiftRelated`

> Algebraic shift equivalence with a positive lag. The intended consumer is
> the cyclic completion of the regular core's positive trace.

```lean
def ShiftRelated {A : Type*} [Monoid A] (a b : A) : Prop :=
  ∃ n : ℕ, 0 < n ∧ ∃ r s : A,
    a * r = r * b ∧ s * a = b * s ∧ a ^ n = r * s ∧ b ^ n = s * r
```

**theorem** `TGLV354.TraceCompletion.ShiftRelated.refl` (proof elided · prova elidida)

```lean
theorem refl (a : A) : ShiftRelated a a := …
```

**theorem** `TGLV354.TraceCompletion.ShiftRelated.symm` (proof elided · prova elidida)

```lean
theorem symm (h : ShiftRelated a b) : ShiftRelated b a := …
```

**theorem** `TGLV354.TraceCompletion.ShiftRelated.trans` (proof elided · prova elidida)

```lean
theorem trans (h : ShiftRelated a b) (k : ShiftRelated b c) : ShiftRelated a c := …
```

**theorem** `TGLV354.TraceCompletion.ShiftRelated.cyclic` (proof elided · prova elidida)

```lean
theorem cyclic (x y : A) : ShiftRelated (x*y) (y*x) := …
```

**theorem** `TGLV354.TraceCompletion.ShiftRelated.map` (proof elided · prova elidida)

```lean
theorem map {B : Type*} [Monoid B] (f : A →* B) (h : ShiftRelated a b) :
    ShiftRelated (f a) (f b) := …
```

**theorem** `TGLV354.TraceCompletion.ShiftRelated.star_transport` (proof elided · prova elidida)

```lean
theorem star_transport [StarMul A] (h : ShiftRelated a b) :
    ShiftRelated (star a) (star b) := …
```

### `TGLExt.CentralizerRemainderPerturbation` · v364 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CentralizerRemainderPerturbation.lean)

> Finite centralizer criterion and perturbative transport bookkeeping.
> No geometric identification or universal physical coefficient is assumed.
> The centralizer of a faithful diagonal density is the range of specExpect.

**theorem** `CentralizerRemainderPerturbation.commutes_with_preserved_algebra_iff` (proof elided · prova elidida)

> Commuting with the entire preserved algebra means being scalar on each
> spectral block, not merely being block diagonal.

```lean
theorem commutes_with_preserved_algebra_iff (d : n → ℝ) (Q : Matrix n n ℂ) :
    (∀ X, Commute Q (specExpect d X)) ↔
      ((∀ i j, i ≠ j → Q i j = 0) ∧
       ∀ i j, d i = d j → Q i i = Q j j) := …
```

**theorem** `CentralizerRemainderPerturbation.invisible_generator_is_preserved` (proof elided · prova elidida)

> In this full matrix setting the relative commutant is itself contained in
> the preserved algebra. This is not an assertion for arbitrary representations.

```lean
theorem invisible_generator_is_preserved (d : n → ℝ) (Q : Matrix n n ℂ)
    (h : ∀ X, Commute Q (specExpect d X)) : specExpect d Q = Q := …
```

**theorem** `CentralizerRemainderPerturbation.degenerate_block_counterexample` (proof elided · prova elidida)

> Commuting with the density alone does not imply centrality in a degenerate
> spectral block. The tracial density has every matrix in its centralizer.

```lean
theorem degenerate_block_counterexample :
    let d : Fin 2 → ℝ := …
```

**theorem** `CentralizerRemainderPerturbation.transported_first_order_balance` (proof elided · prova elidida)

> First-order commutator coefficient for R(e)=R0+e R1 and X(e)=X0+e X1.
> Taking e as a central scalar yields this coefficient; it is not [R1,X0] alone.

```lean
theorem transported_first_order_balance (K0 K1 Q0 Q1 X0 X1 : A)
    (h : K1 * X0 - X0 * K1 + (K0 * X1 - X1 * K0) = 0) :
    (K1-Q1)*X0-X0*(K1-Q1) + ((K0-Q0)*X1-X1*(K0-Q0)) =
      -(Q1*X0-X0*Q1 + (Q0*X1-X1*Q0)) := …
```

**theorem** `CentralizerRemainderPerturbation.transported_commutator` (proof elided · prova elidida)

> Moving a centralizer by a change of representation can move its center
> while preserving exact commutation of the transported pair.

```lean
theorem transported_commutator (u v R X : A) (hvu : v*u=1) :
    (u*R*v)*(u*X*v)-(u*X*v)*(u*R*v) = u*(R*X-X*R)*v := …
```

**theorem** `CentralizerRemainderPerturbation.arbitrary_order_obstruction` (proof elided · prova elidida)

> The algebraic class alone admits any nonzero amplitude and any positive
> perturbative order. This is a finite model, not a relativistic QFT counterexample.

```lean
theorem arbitrary_order_obstruction (c e : ℂ) (m : ℕ) :
    let R : Matrix (Fin 2) (Fin 2) ℂ := …
```

### `TGLExt.DiamondConformalCurrent` · v364 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DiamondConformalCurrent.lean)

**def** `DiamondConformalCurrent.timeComponent`

```lean
def timeComponent (radius spatialSquared time : ℝ) : ℝ :=
  Real.pi / radius * (radius^2-time^2-spatialSquared)
```

**def** `DiamondConformalCurrent.spatialComponent`

```lean
def spatialComponent (radius time coordinate : ℝ) : ℝ :=
  -2*Real.pi/radius*time*coordinate
```

**theorem** `DiamondConformalCurrent.time_derivative` (proof elided · prova elidida)

```lean
theorem time_derivative (radius spatialSquared time : ℝ) :
    HasDerivAt (timeComponent radius spatialSquared)
      (-2*Real.pi/radius*time) time := …
```

**theorem** `DiamondConformalCurrent.spatial_derivative` (proof elided · prova elidida)

```lean
theorem spatial_derivative (radius time coordinate : ℝ) :
    HasDerivAt (spatialComponent radius time)
      (-2*Real.pi/radius*time) coordinate := …
```

**theorem** `DiamondConformalCurrent.diamond_divergence` (proof elided · prova elidida)

> Actual divergence in n+1 spacetime dimensions, from component derivatives.

```lean
theorem diamond_divergence (n : ℕ) (radius spatialSquared time : ℝ)
    (x : Fin n → ℝ) :
    deriv (timeComponent radius spatialSquared) time +
      (∑ i : Fin n, deriv (spatialComponent radius time) (x i)) =
        -2*Real.pi/radius*time*(n+1) := …
```

**theorem** `DiamondConformalCurrent.symmetric_contraction` (proof elided · prova elidida)

> Symmetry permits contraction with the symmetric gradient.

```lean
theorem symmetric_contraction (T D : I → I → ℝ)
    (hT : ∀ i j, T i j = T j i) :
    (∑ i, ∑ j, T i j*((D i j+D j i)/2)) = ∑ i, ∑ j, T i j*D i j := …
```

**theorem** `DiamondConformalCurrent.conformal_current_divergence` (proof elided · prova elidida)

> The local divergence identity for a conserved symmetric stress tensor and
> a conformal Killing field. dT and D are its first jets at a point; this proves
> the contraction, not existence of a renormalized QFT stress tensor.

```lean
theorem conformal_current_divergence
    (T D eta : I → I → ℝ) (dT : I → I → I → ℝ) (xi : I → ℝ) (c : ℝ)
    (hT : ∀ i j, T i j=T j i)
    (hcons : ∀ j, ∑ i, dT i i j=0)
    (hCKV : ∀ i j, (D i j+D j i)/2=c*eta i j) :
    (∑ i, ∑ j, (dT i i j*xi j+T i j*D i j)) =
      c*(∑ i, ∑ j, T i j*eta i j) := …
```

### `TGLExt.GeometricSectorObstruction` · v364 · 29 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeometricSectorObstruction.lean)

**abbrev** `ChatgptAudit.GeometricSector.Mat4`

```lean
abbrev Mat4 := Matrix (Fin 4) (Fin 4) ℂ
```

**def** `ChatgptAudit.GeometricSector.productDensity`

```lean
def productDensity (p : ℝ) : Mat4 :=
  Matrix.diagonal ![((p : ℂ) ^ 2), (p : ℂ) * (1-p),
    (1-(p : ℂ)) * p, (1-(p : ℂ)) ^ 2]
```

**def** `ChatgptAudit.GeometricSector.localDiagonal`

```lean
def localDiagonal (a b : ℂ) : Mat4 :=
  Matrix.diagonal ![a, a, b, b]
```

**def** `ChatgptAudit.GeometricSector.localSeed`

```lean
def localSeed : Mat4 := localDiagonal 1 0
```

**def** `ChatgptAudit.GeometricSector.blockRotation`

```lean
def blockRotation : Mat4 :=
  !![1, 0, 0, 0;
     0, 3/5, -(4/5), 0;
     0, 4/5, 3/5, 0;
     0, 0, 0, 1]
```

**def** `ChatgptAudit.GeometricSector.rotate`

```lean
def rotate (a : Mat4) : Mat4 := blockRotation * a * blockRotationᴴ
```

**def** `ChatgptAudit.GeometricSector.spectralCenterAverage`

```lean
def spectralCenterAverage (a : Mat4) : Mat4 :=
  Matrix.diagonal ![a 0 0, (a 1 1 + a 2 2)/2, (a 1 1 + a 2 2)/2, a 3 3]
```

**def** `ChatgptAudit.GeometricSector.weightedState`

```lean
def weightedState (p : ℝ) (a : Mat4) : ℂ :=
  (p : ℂ)^2 * a 0 0 + (p : ℂ)*(1-p)*a 1 1 +
    (1-(p : ℂ))*p*a 2 2 + (1-(p : ℂ))^2*a 3 3
```

**def** `ChatgptAudit.GeometricSector.PairwiseCommutative`

```lean
def PairwiseCommutative (sector : Set Mat4) : Prop :=
  ∀ a ∈ sector, ∀ b ∈ sector, a*b=b*a
```

**def** `ChatgptAudit.GeometricSector.StateUnitaryCovariant`

```lean
def StateUnitaryCovariant (density : Mat4) (sector : Set Mat4) : Prop :=
  ∀ u : Mat4, uᴴ*u=1 → u*uᴴ=1 → u*density*uᴴ=density →
    ∀ a ∈ sector, u*a*uᴴ ∈ sector
```

**theorem** `ChatgptAudit.GeometricSector.block_rotation_left_unitary` (proof elided · prova elidida)

```lean
theorem block_rotation_left_unitary : blockRotationᴴ * blockRotation = 1 := …
```

**theorem** `ChatgptAudit.GeometricSector.block_rotation_right_unitary` (proof elided · prova elidida)

```lean
theorem block_rotation_right_unitary : blockRotation * blockRotationᴴ = 1 := …
```

**theorem** `ChatgptAudit.GeometricSector.block_rotation_preserves_product_density` (proof elided · prova elidida)

```lean
theorem block_rotation_preserves_product_density (p : ℝ) :
    blockRotation * productDensity p * blockRotationᴴ = productDensity p := …
```

**theorem** `ChatgptAudit.GeometricSector.local_seed_is_hermitian` (proof elided · prova elidida)

```lean
theorem local_seed_is_hermitian : localSeedᴴ = localSeed := …
```

**theorem** `ChatgptAudit.GeometricSector.local_seed_commutes_density` (proof elided · prova elidida)

```lean
theorem local_seed_commutes_density (p : ℝ) :
    localSeed * productDensity p = productDensity p * localSeed := …
```

**theorem** `ChatgptAudit.GeometricSector.rotated_seed_off_diagonal` (proof elided · prova elidida)

```lean
theorem rotated_seed_off_diagonal :
    rotate localSeed 1 2 = (12 : ℂ)/25 := …
```

**theorem** `ChatgptAudit.GeometricSector.local_seed_does_not_commute_with_rotated_seed` (proof elided · prova elidida)

```lean
theorem local_seed_does_not_commute_with_rotated_seed :
    localSeed * rotate localSeed ≠ rotate localSeed * localSeed := …
```

**theorem** `ChatgptAudit.GeometricSector.no_state_covariant_commutative_sector_containing_local_seed` (proof elided · prova elidida)

```lean
theorem no_state_covariant_commutative_sector_containing_local_seed
    (p : ℝ) (sector : Set Mat4)
    (hseed : localSeed ∈ sector)
    (hcov : StateUnitaryCovariant (productDensity p) sector)
    (hcomm : PairwiseCommutative sector) : False := …
```

**theorem** `ChatgptAudit.GeometricSector.no_state_covariant_commutative_extension` (proof elided · prova elidida)

```lean
theorem no_state_covariant_commutative_extension (p : ℝ) :
    ¬ ∃ sector : Set Mat4,
      (∀ a b : ℂ, localDiagonal a b ∈ sector) ∧
      StateUnitaryCovariant (productDensity p) sector ∧ PairwiseCommutative sector := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_unital` (proof elided · prova elidida)

```lean
theorem spectral_center_unital : spectralCenterAverage 1 = 1 := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_add` (proof elided · prova elidida)

```lean
theorem spectral_center_add (a b : Mat4) :
    spectralCenterAverage (a+b) = spectralCenterAverage a + spectralCenterAverage b := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_smul` (proof elided · prova elidida)

```lean
theorem spectral_center_smul (z : ℂ) (a : Mat4) :
    spectralCenterAverage (z • a) = z • spectralCenterAverage a := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_idempotent` (proof elided · prova elidida)

```lean
theorem spectral_center_idempotent (a : Mat4) :
    spectralCenterAverage (spectralCenterAverage a) = spectralCenterAverage a := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_outputs_commute` (proof elided · prova elidida)

```lean
theorem spectral_center_outputs_commute (a b : Mat4) :
    spectralCenterAverage a * spectralCenterAverage b =
      spectralCenterAverage b * spectralCenterAverage a := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_preserves_state` (proof elided · prova elidida)

```lean
theorem spectral_center_preserves_state (p : ℝ) (a : Mat4) :
    weightedState p (spectralCenterAverage a) = weightedState p a := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_covariant_under_block_rotation` (proof elided · prova elidida)

```lean
theorem spectral_center_covariant_under_block_rotation (a : Mat4) :
    spectralCenterAverage (rotate a) = rotate (spectralCenterAverage a) := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_changes_local_seed` (proof elided · prova elidida)

```lean
theorem spectral_center_changes_local_seed :
    spectralCenterAverage localSeed = Matrix.diagonal ![1, (1:ℂ)/2, 1/2, 0] := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_does_not_fix_local_seed` (proof elided · prova elidida)

```lean
theorem spectral_center_does_not_fix_local_seed :
    spectralCenterAverage localSeed ≠ localSeed := …
```

**theorem** `ChatgptAudit.GeometricSector.spectral_center_retains_local_diagonal_iff` (proof elided · prova elidida)

```lean
theorem spectral_center_retains_local_diagonal_iff (a b : ℂ) :
    spectralCenterAverage (localDiagonal a b) = localDiagonal a b ↔ a=b := …
```

### `TGLExt.ModularCornerCounterexample` · v364 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularCornerCounterexample.lean)

**abbrev** `ModularCornerCounterexample.M2`

```lean
abbrev M2 := Matrix (Fin 2) (Fin 2) ℂ
```

**def** `ModularCornerCounterexample.p`

```lean
def p : M2 := !![1,0;0,0]
```

**def** `ModularCornerCounterexample.residual`

> A selfadjoint Pauli generator, unitarily equivalent to sigma_x.

```lean
def residual : M2 := Complex.I • Grot
```

**def** `ModularCornerCounterexample.flow`

```lean
def flow (s : ℝ) : M2 := exp ((-(s : ℂ)*Complex.I) • residual)
```

**theorem** `ModularCornerCounterexample.p_projection` (proof elided · prova elidida)

```lean
theorem p_projection : p*p=p ∧ pᴴ=p := …
```

**theorem** `ModularCornerCounterexample.residual_selfadjoint` (proof elided · prova elidida)

```lean
theorem residual_selfadjoint : residualᴴ=residual := …
```

**theorem** `ModularCornerCounterexample.compressed_generator_zero` (proof elided · prova elidida)

```lean
theorem compressed_generator_zero : p*residual*p=0 := …
```

**theorem** `ModularCornerCounterexample.residual_nonzero` (proof elided · prova elidida)

```lean
theorem residual_nonzero : residual ≠ 0 := …
```

**theorem** `ModularCornerCounterexample.flow_eq` (proof elided · prova elidida)

> Reuses the existing matrix-S exponential theorem; no new evolution postulate.

```lean
theorem flow_eq (s : ℝ) : flow s=Smat s := …
```

**theorem** `ModularCornerCounterexample.compressed_flow` (proof elided · prova elidida)

```lean
theorem compressed_flow (s : ℝ) : p*flow s*p=(Real.cos s : ℂ) • p := …
```

**theorem** `ModularCornerCounterexample.compressed_flow_half_turn` (proof elided · prova elidida)

```lean
theorem compressed_flow_half_turn : p*flow (Real.pi/2)*p=0 := …
```

**theorem** `ModularCornerCounterexample.p_nonzero` (proof elided · prova elidida)

```lean
theorem p_nonzero : p ≠ 0 := …
```

**theorem** `ModularCornerCounterexample.compression_does_not_control_flow` (proof elided · prova elidida)

```lean
theorem compression_does_not_control_flow :
    p*residual*p=0 ∧ p*flow (Real.pi/2)*p ≠ p := …
```

**theorem** `ModularCornerCounterexample.half_turn_leaves_corner` (proof elided · prova elidida)

```lean
theorem half_turn_leaves_corner :
    flow (Real.pi/2)*p*(flow (Real.pi/2))ᴴ=1-p := …
```

**theorem** `ModularCornerCounterexample.corner_not_invariant` (proof elided · prova elidida)

```lean
theorem corner_not_invariant :
    flow (Real.pi/2)*p*(flow (Real.pi/2))ᴴ ≠ p := …
```

### `TGLExt.ModularDephasingBridge` · v364 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularDephasingBridge.lean)

> Reuses the tower's spectral expectation and modular flow. The exact spectral
> expectation of the full modular density has stationary range. A coarser
> expectation can retain a nontrivial common flow when the relative generator is
> constant on each retained block. No spacetime localization is asserted here.

**theorem** `ModularDephasingBridge.spectral_preserves_every_diagonal` (proof elided · prova elidida)

```lean
theorem spectral_preserves_every_diagonal (d : n → ℝ) (v : n → ℂ) :
    specExpect d (diagonal v) = diagonal v := …
```

**theorem** `ModularDephasingBridge.spectral_preserves_density` (proof elided · prova elidida)

```lean
theorem spectral_preserves_density (d : n → ℝ) :
    specExpect d (rhoD d) = rhoD d := …
```

**theorem** `ModularDephasingBridge.spectral_preserves_modular_generator` (proof elided · prova elidida)

```lean
theorem spectral_preserves_modular_generator (d : n → ℝ) (hd : ∀ i, 0 < d i) :
    specExpect d (-logRho (rhoD d)) = -logRho (rhoD d) := …
```

**theorem** `ModularDephasingBridge.spectral_reading_is_stationary` (proof elided · prova elidida)

```lean
theorem spectral_reading_is_stationary (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (alpha : ℝ → Matrix n n ℂ → Matrix n n ℂ) :
    (∀ t x, sigma (rhoD d) t (specExpect d x) = alpha t (specExpect d x)) ↔
    (∀ t x, alpha t (specExpect d x) = specExpect d x) := …
```

**theorem** `ModularDephasingBridge.spectral_preserves_remainder_balance` (proof elided · prova elidida)

```lean
theorem spectral_preserves_remainder_balance (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (Q R : Matrix n n ℂ) (h : -logRho (rhoD d) = Q + R) :
    -logRho (rhoD d) = specExpect d Q + specExpect d R := …
```

**theorem** `ModularDephasingBridge.stationary_generator_balance` (proof elided · prova elidida)

```lean
theorem stationary_generator_balance {A : Type*} [Ring A] (K Q R X : A)
    (h : K = Q + R) (hK : Commute K X) :
    Q * X - X * Q = -(R * X - X * R) := …
```

**theorem** `ModularDephasingBridge.generator_bridge_iff` (proof elided · prova elidida)

> The same equality on observables, without assuming K stationary.

```lean
theorem generator_bridge_iff {A : Type*} [Ring A] (K Q R X : A)
    (h : K = Q + R) :
    K * X - X * K = Q * X - X * Q ↔ Commute R X := …
```

**theorem** `ModularDephasingBridge.coarse_dephasing_flow_bridge` (proof elided · prova elidida)

> Normalization is explicit; the densities need not share a partition function.

```lean
theorem coarse_dephasing_flow_bridge (q r : n → ℝ) (Z Y : ℝ)
    (hZ : 0 < Z) (hY : 0 < Y) (x : Matrix n n ℂ) (t : ℝ) :
    sigma (rhoD (fun i => Real.exp (-(q i + r i)) / Z)) t (specExpect r x) =
    sigma (rhoD (fun i => Real.exp (-q i) / Y)) t (specExpect r x) := …
```

**theorem** `ModularDephasingBridge.coarse_preserves_vacuum` (proof elided · prova elidida)

```lean
theorem coarse_preserves_vacuum (q r : n → ℝ) (Z : ℝ) :
    specExpect r (rhoD (fun i => Real.exp (-(q i + r i)) / Z)) =
      rhoD (fun i => Real.exp (-(q i + r i)) / Z) := …
```

**theorem** `ModularDephasingBridge.coarse_remainder_survives` (proof elided · prova elidida)

```lean
theorem coarse_remainder_survives (r : n → ℝ) :
    specExpect r (rhoD r) = rhoD r := …
```

**theorem** `ModularDephasingBridge.coarse_remainder_is_invisible` (proof elided · prova elidida)

```lean
theorem coarse_remainder_is_invisible (r : n → ℝ) (x : Matrix n n ℂ) :
    Commute (rhoD r) (specExpect r x) := …
```

**theorem** `ModularDephasingBridge.tower_prefix_reading_stationary` (proof elided · prova elidida)

> This applies the existing pinching to the actual finite prefixes of the tower.

```lean
theorem tower_prefix_reading_stationary (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (t : ℝ) :
    sigma (rhoD (towerW P N)) t (specExpect (towerW P N) a) =
      specExpect (towerW P N) a := …
```

**theorem** `ModularDephasingBridge.product_dephasing_flow_bridge` (proof elided · prova elidida)

> Multiplicative version for the already constructed product densities.

```lean
theorem product_dephasing_flow_bridge (a b : n → ℝ)
    (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i) (Y : ℝ) (hY : 0 < Y)
    (x : Matrix n n ℂ) (t : ℝ) :
    sigma (rhoD (fun i => a i * b i)) t (specExpect b x) =
    sigma (rhoD (fun i => a i / Y)) t (specExpect b x) := …
```

**theorem** `ModularDephasingBridge.tower_last_site_flow_bridge` (proof elided · prova elidida)

> Exact restriction on every actual next level of PRODUCT_TOWER. The reading
> only dephases the last site. The reference retains the previous level and makes
> the last site tracial. It is not the full spectral expectation of the vacuum.

```lean
theorem tower_last_site_flow_bridge (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx (N+1)) (chainIdx (N+1)) ℂ) (t : ℝ) :
    sigma (rhoD (towerW P (N+1))) t
        (specExpect (fun i : chainIdx (N+1) => siteW (P.w (N+1)) i.2) a) =
    sigma (rhoD (fun i : chainIdx (N+1) => towerW P N i.1 / 2)) t
        (specExpect (fun i : chainIdx (N+1) => siteW (P.w (N+1)) i.2) a) := …
```

**theorem** `ModularDephasingBridge.tower_last_site_reference_normalized` (proof elided · prova elidida)

> Both densities in the tower bridge are normalized, not arbitrary weights.

```lean
theorem tower_last_site_reference_normalized (P : SiteProfile) (N : ℕ) :
    (∑ i : chainIdx (N+1), towerW P N i.1 / 2) = 1 := …
```

**theorem** `ModularDephasingBridge.erased_remainder_counterexample` (proof elided · prova elidida)

> Full spectral erasure of R does not erase its commutator action on a
> retained observable. The proposed universal shortcut is false already in M2.

```lean
theorem erased_remainder_counterexample :
    let d : Fin 2 → ℝ := …
```

### `TGLExt.ModularRemainderAction` · v364 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularRemainderAction.lean)

> Exact algebraic criteria for an invisible modular cocycle.
> These are implications about specified actions, not an assertion that a physical
> vacuum flow is geometric. No QFT, trace, or density matrix is assumed here.

**theorem** `ModularRemainder.conjugation_eq_iff_commute` (proof elided · prova elidida)

```lean
theorem conjugation_eq_iff_commute (u x : A)
    (hleft : star u * u = 1) (hright : u * star u = 1) :
    u * x * star u = x ↔ Commute u x := …
```

**theorem** `ModularRemainder.full_action_invisible_iff_central` (proof elided · prova elidida)

```lean
theorem full_action_invisible_iff_central (u : A)
    (hleft : star u * u = 1) (hright : u * star u = 1) :
    (∀ x : A, u * x * star u = x) ↔ (∀ x : A, Commute u x) := …
```

**theorem** `ModularRemainder.corner_image` (proof elided · prova elidida)

```lean
theorem corner_image (p x : A) (alpha : A ≃+* A)
    (hp : alpha p = p) (hx : p * x * p = x) :
    p * alpha x * p = alpha x := …
```

**theorem** `ModularRemainder.corner_inverse_image` (proof elided · prova elidida)

```lean
theorem corner_inverse_image (p x : A) (alpha : A ≃+* A)
    (hp : alpha p = p) (hx : p * x * p = x) :
    p * alpha.symm x * p = alpha.symm x := …
```

**theorem** `ModularRemainder.corner_flow_equality_iff` (proof elided · prova elidida)

> Equality on every corner observable is exactly trivial cocycle action there.
> The reference automorphism must preserve the corner.

```lean
theorem corner_flow_equality_iff (p u : A) (alpha : A ≃+* A)
    (hp : alpha p = p) (hleft : star u * u = 1)
    (hright : u * star u = 1) :
    (∀ x : A, p * x * p = x → u * alpha x * star u = alpha x) ↔
      (∀ x : A, p * x * p = x → Commute u x) := …
```

**theorem** `ModularRemainder.invariant_scalar_corner_commutes` (proof elided · prova elidida)

> An invariant block with scalar compression has trivial conjugation on that
> block. Invariance is a separate premise and cannot be removed.

```lean
theorem invariant_scalar_corner_commutes (p u : A) (c : ℂ)
    (hpp : p * p = p) (hup : Commute u p) (hphase : p * u * p = c • p)
    (x : A) (hx : p * x * p = x) : Commute u x := …
```

**theorem** `ModularRemainder.invariant_scalar_corner_invisible` (proof elided · prova elidida)

```lean
theorem invariant_scalar_corner_invisible (p u : A) (c : ℂ)
    (hpp : p * p = p) (hup : Commute u p) (hphase : p * u * p = c • p)
    (hright : u * star u = 1) (x : A) (hx : p * x * p = x) :
    u * x * star u = x := …
```

### `TGLExt.ModularRemainderDensity` · v364 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularRemainderDensity.lean)

**def** `ModularRemainderDensity.remainder`

> Regulated remainder, with reference and vacuum densities specified.

```lean
def remainder (rho reference : Matrix n n ℂ) : Matrix n n ℂ :=
  logRho reference - logRho rho
```

**theorem** `ModularRemainderDensity.remainder_isSelfAdjoint` (proof elided · prova elidida)

```lean
theorem remainder_isSelfAdjoint (rho reference : Matrix n n ℂ) :
    IsSelfAdjoint (remainder rho reference) := …
```

**theorem** `ModularRemainderDensity.modular_generator_decomposition` (proof elided · prova elidida)

```lean
theorem modular_generator_decomposition (rho reference : Matrix n n ℂ) :
    -logRho rho = -logRho reference + remainder rho reference := …
```

**theorem** `ModularRemainderDensity.remainder_zero_iff` (proof elided · prova elidida)

> Faithfulness makes equality of logarithms imply equality of states.

```lean
theorem remainder_zero_iff (rho reference : Matrix n n ℂ)
    (hrho : rho.PosDef) (href : reference.PosDef) :
    remainder rho reference = 0 ↔ rho = reference := …
```

**theorem** `ModularRemainderDensity.remainder_change_reference` (proof elided · prova elidida)

> Reference dependence is explicit; there is no unique remainder before
> choosing the candidate geometric reference.

```lean
theorem remainder_change_reference (rho a b : Matrix n n ℂ) :
    remainder rho b - remainder rho a = logRho b - logRho a := …
```

**theorem** `ModularRemainderDensity.remainder_antisymmetric` (proof elided · prova elidida)

```lean
theorem remainder_antisymmetric (rho reference : Matrix n n ℂ) :
    remainder reference rho = -remainder rho reference := …
```

**theorem** `ModularRemainderDensity.cocycle_intertwines` (proof elided · prova elidida)

> Intertwining of the actual matrix flows, without a commutativity premise.

```lean
theorem cocycle_intertwines (rho reference x : Matrix n n ℂ) (t : ℝ) :
    cocycle rho reference t * sigma reference t x *
      (cocycle rho reference t)ᴴ = sigma rho t x := …
```

**theorem** `ModularRemainderDensity.modular_power_derivative` (proof elided · prova elidida)

> Differentiation of the existing modular power, in its real time parameter.

```lean
theorem modular_power_derivative (rho : Matrix n n ℂ) (t : ℝ) :
    HasDerivAt (modPow rho)
      (modPow rho t * (Complex.I • logRho rho)) t := …
```

**theorem** `ModularRemainderDensity.cocycle_derivative_remainder` (proof elided · prova elidida)

> The relative modular correction is i times the derivative of the actual
> cocycle at zero; no commuting-density hypothesis is used.

```lean
theorem cocycle_derivative_remainder (rho reference : Matrix n n ℂ) :
    HasDerivAt (cocycle rho reference)
      ((-Complex.I) • remainder rho reference) 0 := …
```

**theorem** `ModularRemainderDensity.gibbs_reference_log` (proof elided · prova elidida)

> Exact Gibbs normalization for any positive normalizing scalar. Choosing Z
> as the partition function gives the normalized reference density.

```lean
theorem gibbs_reference_log (Q : Matrix n n ℂ) (hQ : IsSelfAdjoint Q)
    (Z : ℝ) (hZ : 0 < Z) :
    -logRho (Z⁻¹ • NormedSpace.exp (-Q)) =
      Q + (Real.log Z) • (1 : Matrix n n ℂ) := …
```

**def** `ModularRemainderDensity.entropy`

```lean
def entropy (rho : Matrix n n ℂ) : ℂ := -trace (rho * logRho rho)
```

**def** `ModularRemainderDensity.relativeEntropy`

```lean
def relativeEntropy (rho reference : Matrix n n ℂ) : ℂ :=
  trace (rho * (logRho rho - logRho reference))
```

**theorem** `ModularRemainderDensity.relative_entropy_balance` (proof elided · prova elidida)

> Exact noncommuting matrix entropy balance. Positivity is not needed for
> this algebraic identity, but is needed for the entropy interpretation.

```lean
theorem relative_entropy_balance (rho reference : Matrix n n ℂ) :
    relativeEntropy rho reference =
      trace ((rho-reference)*(-logRho reference)) -
        (entropy rho - entropy reference) := …
```

**theorem** `ModularRemainderDensity.scalar_normalization_cancels` (proof elided · prova elidida)

> Scalar normalization cancels in expectation differences of normalized states.

```lean
theorem scalar_normalization_cancels (rho reference : Matrix n n ℂ) (c : ℂ)
    (hrho : trace rho = 1) (href : trace reference = 1) :
    trace ((rho-reference)*(c • (1 : Matrix n n ℂ))) = 0 := …
```

**theorem** `ModularRemainderDensity.residual_entropy_balance` (proof elided · prova elidida)

```lean
theorem residual_entropy_balance (rho vacuum Q : Matrix n n ℂ) (c : ℂ)
    (hrho : trace rho = 1) (hvac : trace vacuum = 1) :
    trace ((rho-vacuum)*(-logRho vacuum-Q-c • (1 : Matrix n n ℂ))) =
      relativeEntropy rho vacuum + (entropy rho-entropy vacuum) -
        trace ((rho-vacuum)*Q) := …
```

**theorem** `ModularRemainderDensity.all_quadratic_forms_constant_iff` (proof elided · prova elidida)

> Polarization criterion, valid even without finite dimension. The scalar is
> real because it is an expectation of a selfadjoint remainder in the application.
> Testing all quadratic forms is essential; a single vacuum vector does not suffice.

```lean
theorem all_quadratic_forms_constant_iff (R : H →ₗ[ℂ] H) (c : ℝ) :
    (∀ v : H, inner ℂ (R v) v = (c : ℂ) * inner ℂ v v) ↔
      R = (c : ℂ) • LinearMap.id := …
```

**theorem** `ModularRemainderDensity.all_unit_expectations_constant_iff` (proof elided · prova elidida)

> It suffices to test unit vectors, i.e. pure normalized vector states.

```lean
theorem all_unit_expectations_constant_iff (R : H →ₗ[ℂ] H) (c : ℝ) :
    (∀ v : H, ‖v‖=1 → inner ℂ (R v) v=(c : ℂ)) ↔
      R=(c : ℂ) • LinearMap.id := …
```

### `TGLExt.Order005Algebra` · v364 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Order005Algebra.lean)

**theorem** `ChatgptAudit.equal_faces_half` (proof elided · prova elidida)

```lean
theorem equal_faces_half (w v : ℝ) (h : w + v = 1) (he : w = v) : w = 1/2 := …
```

**theorem** `ChatgptAudit.ga_mass_conditional` (proof elided · prova elidida)

```lean
theorem ga_mass_conditional (b k r rn m : ℝ)
    (hn : rn = 2*b*r) (hm : m = k*b*rn) : m = 2*b^2*k*r := …
```

**theorem** `ChatgptAudit.universal_compactness` (proof elided · prova elidida)

```lean
theorem universal_compactness (b c g p r : ℝ) (hg : g ≠ 0) (hp : p ≠ 0)
    (hr : r ≠ 0) : g * (2*b^2*(c^2/(4*p*g))*r) / r = b^2*c^2/(2*p) := …
```

**theorem** `ChatgptAudit.two_domain_quadratic` (proof elided · prova elidida)

```lean
theorem two_domain_quadratic (x y b : ℝ) :
    (x-b)^2 + (y-b)^2 =
    (x-(x+y)/2)^2 + (y-(x+y)/2)^2 + 2*((x+y)/2-b)^2 := …
```

**theorem** `ChatgptAudit.aic_fixed_advantage_at_most_two` (proof elided · prova elidida)

```lean
theorem aic_fixed_advantage_at_most_two (gain : ℝ) (h : 0 ≤ gain) : 2-gain ≤ 2 := …
```

**theorem** `ChatgptAudit.aic_free_wins` (proof elided · prova elidida)

```lean
theorem aic_free_wins (gain : ℝ) : 2-gain < 0 ↔ 2 < gain := …
```

**theorem** `ChatgptAudit.opposite_residuals_not_seen_by_mean` (proof elided · prova elidida)

```lean
theorem opposite_residuals_not_seen_by_mean (b d : ℝ) :
    ((b+d)+(b-d))/2 = b ∧ ((b+d)-b)^2+((b-d)-b)^2 = 2*d^2 := …
```

### `TGLExt.TowerDephasingStationary` · v364 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerDephasingStationary.lean)

**theorem** `TowerDephasingStationary.existing_tower_dephasing_is_stationary` (proof elided · prova elidida)

> Pointwise stationarity of the existing full centralizer expectation, proved
> on the actual infinite tower by its finite prefixes and their GNS limit. This
> is stronger than preservation of the range as a set.

```lean
theorem existing_tower_dephasing_is_stationary (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) (t : ℝ) :
    modularConjugation P t (aperiodicExpectation P A) = aperiodicExpectation P A := …
```

**theorem** `TowerDephasingStationary.existing_tower_flow_bridge_iff_stationary` (proof elided · prova elidida)

> The requested equality on the full dephased range forces the comparison
> flow to fix it pointwise. No physical geometric action is assumed.

```lean
theorem existing_tower_flow_bridge_iff_stationary (P : SiteProfile)
    (alpha : ℝ → (TowerHilbert P →L[ℂ] TowerHilbert P) →
      (TowerHilbert P →L[ℂ] TowerHilbert P)) :
    (∀ A ∈ theFactorObject P, ∀ t,
      modularConjugation P t (aperiodicExpectation P A) =
        alpha t (aperiodicExpectation P A)) ↔
    (∀ A ∈ theFactorObject P, ∀ t,
      alpha t (aperiodicExpectation P A) = aperiodicExpectation P A) := …
```

### `TGLExt.TracialDissipativeTorsion` · v364 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TracialDissipativeTorsion.lean)

> # A TORÇÃO TRACIAL-DISSIPATIVA, DO LADO DE LEVI-CIVITA
>   [TGLExt — a Face C da Ponte Einstein–Cartan–Miguel, parte algébrica]
>
> A Ponte escreve Γ = Γ_LC + K_β, com K_β a contorção da torção tracial-dissipativa
> T^a_{bc} = (δ^a_b V_c − δ^a_c V_b)/(n−1). Esta pedra prova, ponto a ponto e em qualquer
> dimensão finita, o que a álgebra dessa escolha entrega:
>
> * a contorção K_{abc} = g_{ab} A_c − g_{bc} A_a (A = V/(n−1)) reproduz a torção e é
>   compatível com a métrica;
> * o traço da torção é (n−1)·A = V; a parte axial é nula; o termo quadrático da primeira
>   identidade de Bianchi é nulo;
> * a curvatura de Riemann–Cartan decompõe-se na de Levi-Civita mais ∇̊K e KK
>   (Γ̊ simétrica); contraídas, as partes de contorção dão o Ricci
>   R_{bd} − R̊_{bd} = −(n−2)∇̊_d A_b − g_{bd}∇̊·A + (n−2)(A_b A_d − g_{bd} A²);
> * a derivada covariante da contorção sai da compatibilidade métrica e da regra de Leibniz
>   (`covK_Kmix`), e o Ricci da conexão Γ̊ + K fecha sem hipótese extra
>   (`ricci_of_tracial_connection`);
> * o escalar R = R̊ − 2(n−1)∇̊·A − (n−1)(n−2)A²; o Einstein
>   G_{bd} = G̊_{bd} − (n−2)[∇̊_d A_b − g_{bd}∇̊·A − A_b A_d − ((n−3)/2)g_{bd}A²];
>   a parte antissimétrica G_{[bd]} = −((n−2)/2)(∇̊_d A_b − ∇̊_b A_d);
> * O FORNECEDOR: κT^{tors/diss}_{bd} = (n−2)[∇̊_{(d}A_{b)} − g_{bd}∇̊·A − A_b A_d − ((n−3)/2)g_{bd}A²];
> * no fundo FLRW com A = α·n: 3(H−α)² = κρ ⟺ 3H² = κρ + (6αH − 3α²), e a lei em dimensão m.
>
> O que esta pedra NÃO faz: não fixa a escala ℓ de α = θ_M/((n−1)ℓ) [INPUT], não identifica
> a torção com um grau físico, não move gate nem bandeira. A primeira identidade de Bianchi
> completa (com λ = −1) e a leitura de fluido estão verificadas numericamente fora do kernel.
> β jamais literal. Nenhuma lacuna de prova e nenhum axioma novo.

**def** `TGLExt.TracialTorsion.kd`

> o delta de Kronecker real

```lean
def kd (a b : ι) : ℝ := if a = b then 1 else 0
```

**lemma** `TGLExt.TracialTorsion.sum_kd_left` (proof elided · prova elidida)

```lean
lemma sum_kd_left (f : ι → ℝ) (d : ι) : ∑ a, kd a d * f a = f d := …
```

**lemma** `TGLExt.TracialTorsion.sum_kd_right` (proof elided · prova elidida)

```lean
lemma sum_kd_right (f : ι → ℝ) (d : ι) : ∑ a, kd d a * f a = f d := …
```

**lemma** `TGLExt.TracialTorsion.sum_kd_self` (proof elided · prova elidida)

```lean
lemma sum_kd_self : ∑ a : ι, kd a a = (Fintype.card ι : ℝ) := …
```

**def** `TGLExt.TracialTorsion.torsion`

> [DEF] a torção tracial mista T^a_{bc} = δ^a_b A_c − δ^a_c A_b (A = V/(n−1))

```lean
def torsion (A : ι → ℝ) (a b c : ι) : ℝ := kd a b * A c - kd a c * A b
```

**theorem** `TGLExt.TracialTorsion.torsion_antisymm` (proof elided · prova elidida)

> [KERNEL] antissimetria nos índices baixos

```lean
theorem torsion_antisymm (A : ι → ℝ) (a b c : ι) :
    torsion A a b c = - torsion A a c b := …
```

**theorem** `TGLExt.TracialTorsion.torsion_trace` (proof elided · prova elidida)

> [KERNEL] o traço da torção: ∑_a T^a_{ac} = (n − 1)·A_c = V_c

```lean
theorem torsion_trace (A : ι → ℝ) (c : ι) :
    ∑ a, torsion A a a c = ((Fintype.card ι : ℝ) - 1) * A c := …
```

**theorem** `TGLExt.TracialTorsion.torsion_quadratic_bianchi_zero` (proof elided · prova elidida)

> [KERNEL] o termo quadrático da primeira identidade de Bianchi é NULO, em toda dimensão
>     e para todo A: ∑_e (T^e_{bc} T^a_{de} + T^e_{cd} T^a_{be} + T^e_{db} T^a_{ce}) = 0

```lean
theorem torsion_quadratic_bianchi_zero (A : ι → ℝ) (a b c d : ι) :
    ∑ e, (torsion A e b c * torsion A a d e + torsion A e c d * torsion A a b e
          + torsion A e d b * torsion A a c e) = 0 := …
```

**def** `TGLExt.TracialTorsion.contortion`

> [DEF] a contorção com todos os índices baixos: K_{abc} = g_{ab} A_c − g_{bc} A_a
>     (b é o índice de derivada)

```lean
def contortion (g : ι → ι → ℝ) (A : ι → ℝ) (a b c : ι) : ℝ := g a b * A c - g b c * A a
```

**theorem** `TGLExt.TracialTorsion.contortion_gives_torsion` (proof elided · prova elidida)

> [KERNEL] a contorção reproduz a torção tracial baixada: K_{abc} − K_{acb} = g_{ab}A_c − g_{ac}A_b

```lean
theorem contortion_gives_torsion (g : ι → ι → ℝ) (hg : ∀ i j, g i j = g j i) (A : ι → ℝ) (a b c : ι) :
    contortion g A a b c - contortion g A a c b = g a b * A c - g a c * A b := …
```

**theorem** `TGLExt.TracialTorsion.contortion_metric_compatible` (proof elided · prova elidida)

> [KERNEL] a contorção é compatível com a métrica: K_{abc} + K_{cba} = 0

```lean
theorem contortion_metric_compatible (g : ι → ι → ℝ) (hg : ∀ i j, g i j = g j i) (A : ι → ℝ) (a b c : ι) :
    contortion g A a b c + contortion g A c b a = 0 := …
```

**theorem** `TGLExt.TracialTorsion.torsion_axial_zero` (proof elided · prova elidida)

> [KERNEL] a parte axial (totalmente antissimétrica) da torção tracial é NULA

```lean
theorem torsion_axial_zero (g : ι → ι → ℝ) (hg : ∀ i j, g i j = g j i) (A : ι → ℝ) (a b c : ι) :
    (g a b * A c - g a c * A b) + (g b c * A a - g b a * A c) + (g c a * A b - g c b * A a) = 0 := …
```

**def** `TGLExt.TracialTorsion.riemann`

> [DEF] Riemann de uma conexão (índice de derivada primeiro):
>     R^a_{bcd} = ∂_c Γ^a_{db} − ∂_d Γ^a_{cb} + Γ^a_{ce}Γ^e_{db} − Γ^a_{de}Γ^e_{cb};
>     `dGam e a x y` = ∂_e Γ^a_{xy}

```lean
def riemann (Gam : ι → ι → ι → ℝ) (dGam : ι → ι → ι → ι → ℝ) (a b c d : ι) : ℝ :=
  dGam c a d b - dGam d a c b + ∑ e, (Gam a c e * Gam e d b - Gam a d e * Gam e c b)
```

**def** `TGLExt.TracialTorsion.covK`

> [DEF] a derivada covariante de Levi-Civita da contorção: ∇̊_c K^a_{db}

```lean
def covK (G0 K : ι → ι → ι → ℝ) (dK : ι → ι → ι → ι → ℝ) (c a d b : ι) : ℝ :=
  dK c a d b + ∑ e, (G0 a c e * K e d b - G0 e c d * K a e b - G0 e c b * K a d e)
```

**theorem** `TGLExt.TracialTorsion.riemann_cartan_decomposition` (proof elided · prova elidida)

> [KERNEL] ★★ A DECOMPOSIÇÃO DE RIEMANN–CARTAN: com Γ = Γ̊ + K e Γ̊ simétrica,
>     R^a_{bcd}(Γ) = R^a_{bcd}(Γ̊) + ∇̊_c K^a_{db} − ∇̊_d K^a_{cb} + K^a_{ce}K^e_{db} − K^a_{de}K^e_{cb}

```lean
theorem riemann_cartan_decomposition (G0 K : ι → ι → ι → ℝ) (dG0 dK : ι → ι → ι → ι → ℝ)
    (hsym : ∀ e x y, G0 e x y = G0 e y x) (a b c d : ι) :
    riemann (fun x y z => G0 x y z + K x y z) (fun w x y z => dG0 w x y z + dK w x y z) a b c d
      = riemann G0 dG0 a b c d + covK G0 K dK c a d b - covK G0 K dK d a c b
        + ∑ e, (K a c e * K e d b - K a d e * K e c b) := …
```

**def** `TGLExt.TracialTorsion.ricciOf`

> [DEF] a contração de Ricci R_{bd} = ∑_a R^a_{bad}

```lean
def ricciOf (Gam : ι → ι → ι → ℝ) (dGam : ι → ι → ι → ι → ℝ) (b d : ι) : ℝ :=
  ∑ a, riemann Gam dGam a b a d
```

**def** `TGLExt.TracialTorsion.raise`

> [DEF] o vetor com índice alto A^a = g^{ad} A_d

```lean
def raise (A : ι → ℝ) (a : ι) : ℝ := ∑ d, gi a d * A d
```

**def** `TGLExt.TracialTorsion.Kmix`

> [DEF] a contorção mista K^a_{bc} = δ^a_b A_c − g_{bc} A^a

```lean
def Kmix (A : ι → ℝ) (a b c : ι) : ℝ := kd a b * A c - g b c * raise gi A a
```

**theorem** `TGLExt.TracialTorsion.lower_raise` (proof elided · prova elidida)

> [KERNEL] baixar o índice levantado devolve o vetor: ∑_e g_{de} A^e = A_d

```lean
theorem lower_raise (A : ι → ℝ) (d : ι) : ∑ e, g d e * raise gi A e = A d := …
```

**theorem** `TGLExt.TracialTorsion.Kmix_trace` (proof elided · prova elidida)

> [KERNEL] o traço da contorção mista: ∑_a K^a_{ae} = (n − 1)·A_e

```lean
theorem Kmix_trace (A : ι → ℝ) (e : ι) :
    ∑ a, Kmix g gi A a a e = ((Fintype.card ι : ℝ) - 1) * A e := …
```

**def** `TGLExt.TracialTorsion.normSq`

> [DEF] A² = A_a A^a

```lean
def normSq (A : ι → ℝ) : ℝ := ∑ a, A a * raise gi A a
```

**theorem** `TGLExt.TracialTorsion.ricci_KK` (proof elided · prova elidida)

> [KERNEL] ★ a parte quadrática do Ricci:
>     ∑_{a,e} (K^a_{ae}K^e_{db} − K^a_{de}K^e_{ab}) = (n − 2)(A_b A_d − g_{db} A²)

```lean
theorem ricci_KK (A : ι → ℝ) (d b : ι) :
    ∑ a, ∑ e, (Kmix g gi A a a e * Kmix g gi A e d b - Kmix g gi A a d e * Kmix g gi A e a b)
      = ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A) := …
```

**def** `TGLExt.TracialTorsion.DKmix`

> [DEF] a derivada covariante de Levi-Civita da contorção mista, com `DA c b` = ∇̊_c A_b
>     (∇̊g = 0 e ∇̊δ = 0): ∇̊_c K^a_{db} = δ^a_d ∇̊_c A_b − g_{db} ∇̊_c A^a

```lean
def DKmix (DA : ι → ι → ℝ) (c a d b : ι) : ℝ :=
  kd a d * DA c b - g d b * ∑ e, gi a e * DA c e
```

**def** `TGLExt.TracialTorsion.divA`

> [DEF] a divergência ∇̊·A = g^{ae} ∇̊_a A_e

```lean
def divA (DA : ι → ι → ℝ) : ℝ := ∑ a, ∑ e, gi a e * DA a e
```

**theorem** `TGLExt.TracialTorsion.ricci_DK` (proof elided · prova elidida)

> [KERNEL] ★ a parte derivativa do Ricci:
>     ∑_a (∇̊_a K^a_{db} − ∇̊_d K^a_{ab}) = −(n − 2)∇̊_d A_b − g_{db} ∇̊·A

```lean
theorem ricci_DK (DA : ι → ι → ℝ) (d b : ι) :
    ∑ a, (DKmix g gi DA a a d b - DKmix g gi DA d a a b)
      = -((Fintype.card ι : ℝ) - 2) * DA d b - g d b * divA gi DA := …
```

**theorem** `TGLExt.TracialTorsion.covK_Kmix` (proof elided · prova elidida)

> [KERNEL] ★ a derivada covariante da contorção mista SAI da compatibilidade métrica:
>     se ∂_c g_{db} = Γ̊^e_{cd} g_{eb} + Γ̊^e_{cb} g_{de}, ∂_c g^{ae} = −g^{af}(∂_c g_{fh})g^{he}
>     e dK é a derivada (Leibniz) de K^a_{db} = δ^a_d A_b − g_{db}A^a, então
>     ∇̊_c K^a_{db} = δ^a_d ∇̊_c A_b − g_{db} g^{ae} ∇̊_c A_e, com ∇̊_c A_b = ∂_c A_b − Γ̊^e_{cb} A_e

```lean
theorem covK_Kmix (G0 : ι → ι → ι → ℝ) (A : ι → ℝ) (dg dgi : ι → ι → ι → ℝ) (dA : ι → ι → ℝ)
    (dK : ι → ι → ι → ι → ℝ)
    (hdg : ∀ c d b, dg c d b = ∑ e, (G0 e c d * g e b + G0 e c b * g d e))
    (hdgi : ∀ c a e, dgi c a e = - ∑ f, ∑ h, gi a f * dg c f h * gi h e)
    (hdK : ∀ c a d b, dK c a d b = kd a d * dA c b - dg c d b * raise gi A a
        - g d b * (∑ e, dgi c a e * A e + ∑ e, gi a e * dA c e))
    (c a d b : ι) :
    covK G0 (Kmix g gi A) dK c a d b
      = DKmix g gi (fun x y => dA x y - ∑ e, G0 e x y * A e) c a d b := …
```

**theorem** `TGLExt.TracialTorsion.ricci_closed_form` (proof elided · prova elidida)

> [KERNEL] ★★ O RICCI FECHADO da conexão Γ̊ + K (K tracial), dada a derivada covariante
>     da contorção: R_{bd} = R̊_{bd} − (n−2)∇̊_d A_b − g_{db}∇̊·A + (n−2)(A_b A_d − g_{db}A²)

```lean
theorem ricci_closed_form (G0 : ι → ι → ι → ℝ) (dG0 dK : ι → ι → ι → ι → ℝ) (A : ι → ℝ)
    (DA : ι → ι → ℝ) (hsym : ∀ e x y, G0 e x y = G0 e y x)
    (hcov : ∀ c a d b, covK G0 (Kmix g gi A) dK c a d b = DKmix g gi DA c a d b) (b d : ι) :
    ricciOf (fun x y z => G0 x y z + Kmix g gi A x y z) (fun w x y z => dG0 w x y z + dK w x y z) b d
      = ricciOf G0 dG0 b d - ((Fintype.card ι : ℝ) - 2) * DA d b - g d b * divA gi DA
        + ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A) := …
```

**theorem** `TGLExt.TracialTorsion.ricci_of_tracial_connection` (proof elided · prova elidida)

> [KERNEL] ★★ o Ricci da conexão tracial SEM hipótese sobre ∇̊K: só a compatibilidade
>     métrica de Γ̊, a derivada da inversa e a regra de Leibniz

```lean
theorem ricci_of_tracial_connection (G0 : ι → ι → ι → ℝ) (dG0 dK : ι → ι → ι → ι → ℝ)
    (A : ι → ℝ) (dg dgi : ι → ι → ι → ℝ) (dA : ι → ι → ℝ) (hsym : ∀ e x y, G0 e x y = G0 e y x)
    (hdg : ∀ c d b, dg c d b = ∑ e, (G0 e c d * g e b + G0 e c b * g d e))
    (hdgi : ∀ c a e, dgi c a e = - ∑ f, ∑ h, gi a f * dg c f h * gi h e)
    (hdK : ∀ c a d b, dK c a d b = kd a d * dA c b - dg c d b * raise gi A a
        - g d b * (∑ e, dgi c a e * A e + ∑ e, gi a e * dA c e))
    (b d : ι) :
    ricciOf (fun x y z => G0 x y z + Kmix g gi A x y z) (fun w x y z => dG0 w x y z + dK w x y z) b d
      = ricciOf G0 dG0 b d - ((Fintype.card ι : ℝ) - 2) * (dA d b - ∑ e, G0 e d b * A e)
        - g d b * divA gi (fun x y => dA x y - ∑ e, G0 e x y * A e)
        + ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A) := …
```

**def** `TGLExt.TracialTorsion.scalarOf`

> [DEF] o escalar de curvatura R = g^{bd} R_{bd}

```lean
def scalarOf (Ric : ι → ι → ℝ) : ℝ := ∑ b, ∑ d, gi b d * Ric b d
```

**def** `TGLExt.TracialTorsion.einsteinOf`

> [DEF] o tensor de Einstein G_{bd} = R_{bd} − ½ g_{bd} R

```lean
noncomputable def einsteinOf (Ric : ι → ι → ℝ) (b d : ι) : ℝ := Ric b d - g b d * scalarOf gi Ric / 2
```

**theorem** `TGLExt.TracialTorsion.scalar_closed_form` (proof elided · prova elidida)

> [KERNEL] ★ o escalar fechado: R = R̊ − 2(n−1)∇̊·A − (n−1)(n−2)A²

```lean
theorem scalar_closed_form (hgi : ∀ i j, gi i j = gi j i) (Ric Ric0 : ι → ι → ℝ) (A : ι → ℝ)
    (DA : ι → ι → ℝ)
    (hRic : ∀ b d, Ric b d = Ric0 b d - ((Fintype.card ι : ℝ) - 2) * DA d b - g d b * divA gi DA
        + ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A)) :
    scalarOf gi Ric = scalarOf gi Ric0 - 2 * ((Fintype.card ι : ℝ) - 1) * divA gi DA
      - ((Fintype.card ι : ℝ) - 1) * ((Fintype.card ι : ℝ) - 2) * normSq gi A := …
```

**theorem** `TGLExt.TracialTorsion.einstein_closed_form` (proof elided · prova elidida)

> [KERNEL] ★★ O EINSTEIN FECHADO:
>     G_{bd} = G̊_{bd} − (n−2)[∇̊_d A_b − g_{bd}∇̊·A − A_b A_d − ((n−3)/2) g_{bd} A²]

```lean
theorem einstein_closed_form (hgi : ∀ i j, gi i j = gi j i) (Ric Ric0 : ι → ι → ℝ) (A : ι → ℝ)
    (DA : ι → ι → ℝ)
    (hRic : ∀ b d, Ric b d = Ric0 b d - ((Fintype.card ι : ℝ) - 2) * DA d b - g d b * divA gi DA
        + ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A)) (b d : ι) :
    einsteinOf g gi Ric b d = einsteinOf g gi Ric0 b d
      - ((Fintype.card ι : ℝ) - 2) * (DA d b - g b d * divA gi DA - A b * A d
          - ((Fintype.card ι : ℝ) - 3) / 2 * (g b d * normSq gi A)) := …
```

**theorem** `TGLExt.TracialTorsion.einstein_antisymmetric_part` (proof elided · prova elidida)

> [KERNEL] ★ a parte antissimétrica: G_{[bd]} = −((n−2)/2)(∇̊_d A_b − ∇̊_b A_d) —
>     nula se e só se A é localmente um gradiente (F = dA = 0)

```lean
theorem einstein_antisymmetric_part (Ric Ric0 : ι → ι → ℝ) (A : ι → ℝ) (DA : ι → ι → ℝ)
    (hRic0 : ∀ b d, Ric0 b d = Ric0 d b)
    (hRic : ∀ b d, Ric b d = Ric0 b d - ((Fintype.card ι : ℝ) - 2) * DA d b - g d b * divA gi DA
        + ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A)) (b d : ι) :
    (einsteinOf g gi Ric b d - einsteinOf g gi Ric d b) / 2
      = -(((Fintype.card ι : ℝ) - 2) / 2) * (DA d b - DA b d) := …
```

**def** `TGLExt.TracialTorsion.torsionSupplier`

> [DEF] o FORNECEDOR DE TORÇÃO κ T^{tors/diss}_{bd}: a parte simétrica de G̊ − G
>     (a geometria fica Levi-Civita e a torção vira fonte)

```lean
noncomputable def torsionSupplier (Ric Ric0 : ι → ι → ℝ) (b d : ι) : ℝ :=
  ((einsteinOf g gi Ric0 b d - einsteinOf g gi Ric b d)
    + (einsteinOf g gi Ric0 d b - einsteinOf g gi Ric d b)) / 2
```

**theorem** `TGLExt.TracialTorsion.torsion_supplier_closed_form` (proof elided · prova elidida)

> [KERNEL] ★★★ O FORNECEDOR EM FORMA FECHADA:
>     κ T^{tors/diss}_{bd} = (n−2)[∇̊_{(d}A_{b)} − g_{bd}∇̊·A − A_b A_d − ((n−3)/2) g_{bd} A²]

```lean
theorem torsion_supplier_closed_form (hgi : ∀ i j, gi i j = gi j i) (Ric Ric0 : ι → ι → ℝ)
    (A : ι → ℝ) (DA : ι → ι → ℝ)
    (hRic : ∀ b d, Ric b d = Ric0 b d - ((Fintype.card ι : ℝ) - 2) * DA d b - g d b * divA gi DA
        + ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A)) (b d : ι) :
    torsionSupplier g gi Ric Ric0 b d = ((Fintype.card ι : ℝ) - 2) *
      ((DA d b + DA b d) / 2 - g b d * divA gi DA - A b * A d
        - ((Fintype.card ι : ℝ) - 3) / 2 * (g b d * normSq gi A)) := …
```

**theorem** `TGLExt.TracialTorsion.flrw_torsion_shift` (proof elided · prova elidida)

> [KERNEL] ★ a lei de expansão com torção tracial (A = α n, α constante, FLRW plano):
>     a equação de Friedmann com a fonte de torção 6αH − 3α² é exatamente 3(H − α)² = κρ

```lean
theorem flrw_torsion_shift (H α κρ : ℝ) :
    3 * H ^ 2 = κρ + (6 * α * H - 3 * α ^ 2) ↔ 3 * (H - α) ^ 2 = κρ := …
```

**theorem** `TGLExt.TracialTorsion.flrw_torsion_empty_limit` (proof elided · prova elidida)

> [KERNEL] no futuro vazio (κρ = 0) a taxa de expansão é H = α: a torção tracial com α
>     constante faz o papel de uma taxa de de Sitter

```lean
theorem flrw_torsion_empty_limit (H α : ℝ) (h : 3 * (H - α) ^ 2 = 0) : H = α := …
```

**theorem** `TGLExt.TracialTorsion.flrw_torsion_shift_dim` (proof elided · prova elidida)

> [KERNEL] a lei em dimensão m: com ϑ = (m−1)H e a fonte κρ_tors = (m−2)[αϑ − ((m−1)/2)α²],
>     ((m−1)(m−2)/2) H² = κρ + κρ_tors ⟺ ((m−1)(m−2)/2)(H − α)² = κρ

```lean
theorem flrw_torsion_shift_dim (m H α κρ : ℝ) :
    (m - 1) * (m - 2) / 2 * H ^ 2 = κρ + (m - 2) * (α * ((m - 1) * H) - (m - 1) / 2 * α ^ 2)
      ↔ (m - 1) * (m - 2) / 2 * (H - α) ^ 2 = κρ := …
```

### `TGLExt.UmPostoInscription` · v364 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UmPostoInscription.lean)

> # O UM POSTO: IDENTIDADE INSCRITA E RECONHECÍVEL
>   [TGLExt — a tipagem da definição do operador (17/09/2026) e a forma da interface de H2]
>
> O operador distingue o **Um pressuposto** (identidade declarada, sem individualização) do **Um posto**
> (identidade que se determina numa relação de referente, inscrição e leitura, e que não é
> indiferentemente substituível). A bancada tipou a definição por uma inscrição `i` das classes de
> identidade e uma leitura `L` que a recupera, `L ∘ i = id`, com a covariância `i ∘ T = U ∘ i` como
> permanência do reconhecimento sob transporte. Esta pedra prova:
>
> * a leitura que recupera torna a inscrição injetiva — o Um posto discrimina — e a recíproca;
> * um registro que confirma todos os referentes não reconhece nenhum;
> * cada registro reconhece exatamente uma identidade se e só se a inscrição é injetiva;
> * a leitura covariante devolve a identidade transportada;
> * a forma da interface de H2: se `k` é isometria e entrelaça a dinâmica da torre `T` com a dinâmica
>   modular `D` (`k T = D k`), então `T = k† D k` — a dinâmica da torre é a modular LIDA pela inscrição;
> * o critério exato: ler de volta paga se e só se a imagem da inscrição é invariante pela dinâmica,
>   `(1 − k k†) D k = 0`;
> * a honestidade: ler de volta (`T = k† D k`) NÃO torna a inscrição covariante — um contraexemplo
>   explícito. A consistência de uma leitura é o Um pressuposto; a covariância é o pagamento da H2.
>
> O que esta pedra NÃO faz: não constrói `k`, não identifica `T` nem `D` com objetos físicos, não
> move gate nem bandeira de H2. A ontologia é do operador [INPUT/ONTO]; aqui só a forma. Nenhuma lacuna
> de prova e nenhum axioma novo.

**theorem** `TGLExt.UmPosto.reading_recovers_implies_injective` (proof elided · prova elidida)

> [KERNEL] a leitura que recupera a identidade inscrita torna a inscrição injetiva

```lean
theorem reading_recovers_implies_injective {Q R : Type*} (i : Q → R) (L : R → Q)
    (h : ∀ q, L (i q) = q) : Function.Injective i := …
```

**theorem** `TGLExt.UmPosto.injective_admits_reading` (proof elided · prova elidida)

> [KERNEL] a recíproca: toda inscrição injetiva de um tipo habitado admite leitura que a recupera

```lean
theorem injective_admits_reading {Q R : Type*} [Nonempty Q] (i : Q → R) (hi : Function.Injective i) :
    ∃ L : R → Q, ∀ q, L (i q) = q := …
```

**theorem** `TGLExt.UmPosto.constant_registry_recognizes_nothing` (proof elided · prova elidida)

> [KERNEL] um registro que confirma todos os referentes não reconhece nenhum:
>     com duas identidades distintas, a inscrição constante não admite leitura que recupere

```lean
theorem constant_registry_recognizes_nothing {Q R : Type*} (r : R) (a b : Q) (hab : a ≠ b) :
    ¬ ∃ L : R → Q, ∀ q, L ((fun _ : Q => r) q) = q := …
```

**theorem** `TGLExt.UmPosto.unique_recognition_iff_injective` (proof elided · prova elidida)

> [KERNEL] ∃! : cada registro da imagem corresponde a exatamente uma identidade
>     se e só se a inscrição é injetiva

```lean
theorem unique_recognition_iff_injective {Q R : Type*} (i : Q → R) :
    (∀ q : Q, ∃! p : Q, i p = i q) ↔ Function.Injective i := …
```

**theorem** `TGLExt.UmPosto.covariant_reading_returns_transported` (proof elided · prova elidida)

> [KERNEL] permanência reconhecível: com a inscrição covariante (i ∘ T = U ∘ i) e a leitura que
>     recupera, ler o registro transportado devolve a identidade transportada

```lean
theorem covariant_reading_returns_transported {Q R : Type*} (i : Q → R) (L : R → Q) (T : Q → Q) (U : R → R)
    (h : ∀ q, L (i q) = q) (hcov : ∀ q, i (T q) = U (i q)) (q : Q) : L (U (i q)) = T q := …
```

**theorem** `TGLExt.UmPosto.intertwiner_reads_dynamics` (proof elided · prova elidida)

> [KERNEL] ★ a forma da interface de H2: uma isometria k (k† k = 1) que entrelaça a dinâmica da torre T
>     com a dinâmica modular D (k T = D k) faz T = k† D k — a dinâmica da torre é a modular lida pela inscrição

```lean
theorem intertwiner_reads_dynamics {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (k : Matrix n m ℂ) (T : Matrix m m ℂ) (D : Matrix n n ℂ)
    (hiso : kᴴ * k = 1) (hint : k * T = D * k) : T = kᴴ * D * k := …
```

**theorem** `TGLExt.UmPosto.intertwines_iff_range_invariant` (proof elided · prova elidida)

> [KERNEL] ★★ o critério exato: ler de volta PAGA (k (k† D k) = D k) se e só se a imagem da inscrição é
>     invariante pela dinâmica, (1 − k k†) D k = 0

```lean
theorem intertwines_iff_range_invariant {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (k : Matrix n m ℂ) (D : Matrix n n ℂ) :
    k * (kᴴ * D * k) = D * k ↔ (1 - k * kᴴ) * D * k = 0 := …
```

**theorem** `TGLExt.UmPosto.reading_back_does_not_make_covariant` (proof elided · prova elidida)

> [KERNEL] ★ a honestidade: ler de volta não é pagar. Existe uma isometria k e uma dinâmica D tais que
>     a leitura T := k† D k é consistente, mas k NÃO entrelaça T com D. O Um pressuposto não é o Um posto.

```lean
theorem reading_back_does_not_make_covariant :
    ∃ (k : Matrix (Fin 2) (Fin 1) ℂ) (D : Matrix (Fin 2) (Fin 2) ℂ),
      kᴴ * k = 1 ∧ ¬ (k * (kᴴ * D * k) = D * k) := …
```

