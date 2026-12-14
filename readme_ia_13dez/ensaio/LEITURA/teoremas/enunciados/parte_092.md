<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 92 of 138 · parte 92 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_091.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_093.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.CanonicalFockModularCoreInputR1` · v406 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockModularCoreInputR1.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R52, 2026-10-16.
> All 21 fields of the unchanged RemainingModularCoreInput are assembled from
> the existing cyclic ENNReal completion and the normalized positive split on
> the SAME regular Fock core. D stays explicit in the generic factory; the
> physical specialization reuses the already constructed physicalCanonicalNet.
> No trace, PF, corner, type-II, net inhabitance or equal-halves premise is added.
> The positive reading agrees exactly with the existing inverse-supremum value.
> This ENNReal cyclic completion does not assert complex linearity on the whole
> algebra or a factor-type classification. Device and geometric-source contracts
> remain separate. SplitR5 is a candidate dependency and must compile first.
> Require EXIT0 and all eleven public reports before integration.

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.AmbientHilbert`

```lean
private abbrev AmbientHilbert := RegularHilbert F1Rede.BosonicFock.F
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientNormedAddCommGroup`

```lean
private abbrev ambientNormedAddCommGroup : NormedAddCommGroup AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientInnerProductSpace`

```lean
private abbrev ambientInnerProductSpace : InnerProductSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientNormedSpace`

```lean
private abbrev ambientNormedSpace : NormedSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientModule`

```lean
private abbrev ambientModule : Module ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientTopologicalSpace`

```lean
private abbrev ambientTopologicalSpace : TopologicalSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientUniformSpace`

```lean
private abbrev ambientUniformSpace : UniformSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientCompleteSpace`

```lean
private abbrev ambientCompleteSpace : CompleteSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientStar`

```lean
private abbrev ambientStar : Star (AmbientHilbert →L[ℂ] AmbientHilbert) := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockModularCoreInputR1.ambientOrder`

```lean
private abbrev ambientOrder : PartialOrder (AmbientHilbert →L[ℂ] AmbientHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := AmbientHilbert)
```

**def** `F1Fecho.CanonicalFockModularCoreInputR1.leftPositive`

```lean
private def leftPositive : PositiveInput := Classical.choose normalized_split_exists
```

**def** `F1Fecho.CanonicalFockModularCoreInputR1.rightPositive`

```lean
private def rightPositive : PositiveInput :=
  Classical.choose (Classical.choose_spec normalized_split_exists)
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.chosen_split` (proof elided · prova elidida)

```lean
private theorem chosen_split :
    IsStarProjection leftPositive.val ∧ IsStarProjection rightPositive.val ∧
      leftPositive.val*rightPositive.val=0 ∧
      value (add leftPositive rightPositive)=1 ∧ value leftPositive=value rightPositive := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.chosen_sum_projection` (proof elided · prova elidida)

```lean
private theorem chosen_sum_projection :
    IsStarProjection (add leftPositive rightPositive).val := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.chosen_sum_trace` (proof elided · prova elidida)

```lean
private theorem chosen_sum_trace :
    cyclicTraceCandidate (positiveAsCore (add leftPositive rightPositive))=1 := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.chosen_sum_ne_zero` (proof elided · prova elidida)

```lean
private theorem chosen_sum_ne_zero :
    positiveAsCore (add leftPositive rightPositive) ≠ 0 := …
```

**def** `F1Fecho.CanonicalFockModularCoreInputR1.modularCoreInput`

> The full existing modular-core input, with only the global net D explicit.

```lean
def modularCoreInput (D : CanonicalNetInput) : RemainingModularCoreInput D where …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.modularCoreInput_trace` (proof elided · prova elidida)

> The total reading is the existing shift-related cyclic completion.

```lean
theorem modularCoreInput_trace (D : CanonicalNetInput) :
    (modularCoreInput D).trace=cyclicTraceCandidate := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.modularCoreInput_trace_positive` (proof elided · prova elidida)

> On every positive operator, including infinite values, no value changes.

```lean
theorem modularCoreInput_trace_positive (D : CanonicalNetInput) (p : PositiveInput) :
    (modularCoreInput D).trace (positiveAsCore p)=value p := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.modularCoreInput_PF_trace` (proof elided · prova elidida)

```lean
theorem modularCoreInput_PF_trace (D : CanonicalNetInput) :
    (modularCoreInput D).trace (modularCoreInput D).PF=1 := …
```

**def** `F1Fecho.CanonicalFockModularCoreInputR1.physicalModularCoreInput`

> Specialization to the existing compact Maxwell net; no new net is chosen.

```lean
def physicalModularCoreInput : RemainingModularCoreInput physicalCanonicalNet :=
  modularCoreInput physicalCanonicalNet
```

**def** `F1Fecho.CanonicalFockModularCoreInputR1.physicalFockCertificate`

> Consume the original full Fock assembly on the existing physical net.

```lean
def physicalFockCertificate :
    FockCertificate physicalCanonicalNet.toLightNetData.toLightOneParticle :=
  physicalModularCoreInput.toCertificate
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.physical_core` (proof elided · prova elidida)

```lean
theorem physical_core : physicalFockCertificate.Core=RepresentedCore := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.physical_trace` (proof elided · prova elidida)

```lean
theorem physical_trace : physicalFockCertificate.trace=cyclicTraceCandidate := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.physical_dual` (proof elided · prova elidida)

```lean
theorem physical_dual : physicalFockCertificate.dualAction=dualAction := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.physical_embedding` (proof elided · prova elidida)

```lean
theorem physical_embedding :
    physicalFockCertificate.embedding=coreEmbedding physicalCanonicalNet := …
```

**theorem** `F1Fecho.CanonicalFockModularCoreInputR1.physical_net` (proof elided · prova elidida)

```lean
theorem physical_net (O : Set (Fin 4 → ℝ)) :
    physicalFockCertificate.R (physicalCanonicalNet.K O)=F1Fecho.PhysicalFockNet.net O := …
```

### `TGLExt.F1Fecho394.CanonicalFockModularGraphEqualityR1` · v406 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockModularGraphEqualityR1.lean)

> Abstract regular conjugation and full finite-star-domain assembly, before Fock specialization.

**theorem** `F1Fecho.GenericStarConjugation.regular_conjugation_star` (proof elided · prova elidida)

```lean
theorem regular_conjugation_star (B:UnitaryFlow H) (t:ℝ)
    (A:RegularHilbert H →L[ℂ] RegularHilbert H) :
    star (regularUnitary B t*(A*regularUnitary B (-t))) =
      regularUnitary B t*(star A*regularUnitary B (-t)) := …
```

**def** `F1Fecho.GenericStarConjugation.starCoreOfLeft`

```lean
def starCoreOfLeft (D:Context H) (A B:scalarWeightLeftIdeal D)
    (h:star A.val=B.val) : scalarWeightStarCore D :=
  ⟨A.val,A.property,by
    change star A.val ∈ scalarWeightLeftIdeal D
    rw [h]
    exact B.property⟩
```

**def** `F1Fecho.CanonicalFockGNSCovariance.conjugateLeft`

```lean
 def conjugateLeft (t:ℝ) (A:scalarWeightStarCore) : scalarWeightLeftIdeal :=
  scalarWeightLeftProduct (regularRightCoreElement t)
    (scalarRegularRightProduct (-t) ⟨A.val,A.property.1⟩)
```

**theorem** `F1Fecho.CanonicalFockGNSCovariance.conjugateLeft_star` (proof elided · prova elidida)

```lean
 theorem conjugateLeft_star (t:ℝ) (A:scalarWeightStarCore) :
    star (conjugateLeft t A).val=(conjugateLeft t (star A)).val := …
```

**def** `F1Fecho.CanonicalFockGNSCovariance.conjugateStar`

```lean
 def conjugateStar (t:ℝ) (A:scalarWeightStarCore) : scalarWeightStarCore :=
  GenericStarConjugation.starCoreOfLeft weightContext (conjugateLeft t A)
    (conjugateLeft t (star A)) (conjugateLeft_star t A)
```

**theorem** `F1Fecho.CanonicalFockGNSCovariance.conjugateStar_star` (proof elided · prova elidida)

```lean
 theorem conjugateStar_star (t:ℝ) (A:scalarWeightStarCore) :
    star (conjugateStar t A)=conjugateStar t (star A) := …
```

**theorem** `F1Fecho.CanonicalFockGNSCovariance.conjugate_embedding` (proof elided · prova elidida)

```lean
 theorem conjugate_embedding (t:ℝ) (A:scalarWeightStarCore) :
    regularConjugationGNS t (scalarWeightStarEmbedding A)=
      scalarWeightStarEmbedding (conjugateStar t A) := …
```

**def** `F1Fecho.CanonicalFockGNSCovariance.conjugatePair`

```lean
 def conjugatePair (t:ℝ) : (GNSHilbert×GNSHilbert)→L[ℂ](GNSHilbert×GNSHilbert) :=
  (regularConjugationGNS t).prodMap (regularConjugationGNS t)
```

**theorem** `F1Fecho.CanonicalFockGNSCovariance.conjugate_raw_graph` (proof elided · prova elidida)

```lean
 theorem conjugate_raw_graph (t:ℝ) (p:GNSHilbert×GNSHilbert)
    (hp:p∈scalarWeightTomitaGraph) : conjugatePair t p∈scalarWeightTomitaGraph := …
```

**theorem** `F1Fecho.CanonicalFockGNSCovariance.conjugate_closed_graph` (proof elided · prova elidida)

```lean
 theorem conjugate_closed_graph (t:ℝ) (p:GNSHilbert×GNSHilbert)
    (hp:p∈closedGraph weightContext) : conjugatePair t p∈closedGraph weightContext := …
```

**def** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolarFactor`

```lean
def scalarTomitaPolarFactor : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert :=
  UnitaryAntiunitaryTransport.conjugate (H := RegularHilbert F) (E := GNSHilbert) coefficientUnitary coefficientJ
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolarFactor_apply` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_apply (x : GNSHilbert) :
    scalarTomitaPolarFactor x =
      coefficientUnitary (coefficientJ (coefficientUnitary.symm x)) := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolarFactor_coefficient` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_coefficient (x : RegularHilbert F) :
    scalarTomitaPolarFactor (coefficientUnitary x) = coefficientUnitary (coefficientJ x) := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolarFactor_involutive` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_involutive : Function.Involutive scalarTomitaPolarFactor := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolarFactor_norm` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_norm (x : GNSHilbert) :
    ‖scalarTomitaPolarFactor x‖ = ‖x‖ := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientFlow.intertwines` (proof elided · prova elidida)

```lean
theorem intertwines (t:ℝ) (f:RegularHilbert F) :
    coefficientEmbedding (fibre (RegularCovariantCore.boostCLM fockFlow t) f)=
      regularConjugationGNS t (coefficientEmbedding f) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientFlow.cfc_intertwines` (proof elided · prova elidida)

```lean
theorem cfc_intertwines (t:ℝ) (f:RegularHilbert F) :
    coefficientEmbedding (FibreModularCalculus.liftedFlow modularR modularR_nonneg modularR_le_one
      modularR_injective modularR_complement_injective t f)=
      regularConjugationGNS t (coefficientEmbedding f) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientFlow.graph_invariant` (proof elided · prova elidida)

```lean
theorem graph_invariant (t:ℝ) (f g:RegularHilbert F) (hfg:(f,g)∈coefficientGraph) :
    (fibre (RegularCovariantCore.boostCLM fockFlow t) f,
      fibre (RegularCovariantCore.boostCLM fockFlow t) g)∈coefficientGraph := …
```

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ (RegularHilbert F) := InnerProductSpace.complexToReal
```

**abbrev** `F1Fecho.CanonicalFockCoefficientGraphEquality.coefficientR`

```lean
abbrev coefficientR := fibre modularR
```

**abbrev** `F1Fecho.CanonicalFockCoefficientGraphEquality.hR`

```lean
abbrev hR := fibre_nonneg modularR_nonneg
```

**abbrev** `F1Fecho.CanonicalFockCoefficientGraphEquality.h1`

```lean
abbrev h1 := lifted_le_one modularR modularR_le_one
```

**abbrev** `F1Fecho.CanonicalFockCoefficientGraphEquality.hi`

```lean
abbrev hi := fibre_operator_injective modularR modularR_injective
```

**abbrev** `F1Fecho.CanonicalFockCoefficientGraphEquality.hj`

```lean
abbrev hj := lifted_complement_injective modularR modularR_complement_injective
```

**abbrev** `F1Fecho.CanonicalFockCoefficientGraphEquality.coefficientAverage`

```lean
abbrev coefficientAverage (n:ℕ) := average coefficientR hR h1 hi hj (scale n)
```

**def** `F1Fecho.CanonicalFockCoefficientGraphEquality.realGNSGraph`

```lean
def realGNSGraph : Submodule ℝ (WithLp 2 (RegularHilbert F×RegularHilbert F)) :=
  coefficientGraph.comap (WithLp.prodContinuousLinearEquiv 2 ℝ (RegularHilbert F)
    (RegularHilbert F)).toLinearMap
```

**theorem** `F1Fecho.CanonicalFockCoefficientGraphEquality.realGNSGraph_closed` (proof elided · prova elidida)

```lean
theorem realGNSGraph_closed : IsClosed (realGNSGraph:Set (WithLp 2 (RegularHilbert F×RegularHilbert F))) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGraphEquality.average_preserves` (proof elided · prova elidida)

```lean
theorem average_preserves (n:ℕ) (x y:RegularHilbert F) (hxy:(x,y)∈coefficientGraph) :
    (coefficientAverage n x,coefficientAverage n y)∈coefficientGraph := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGraphEquality.average_range` (proof elided · prova elidida)

```lean
theorem average_range (n:ℕ) (x:RegularHilbert F) :
    ∃y,(coefficientAverage n x,y)∈CoefficientTomitaSquare.graph coefficientRoot coefficientJ := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGraphEquality.coefficient_graph_eq_GNS` (proof elided · prova elidida)

```lean
theorem coefficient_graph_eq_GNS :
    CoefficientTomitaSquare.graph coefficientRoot coefficientJ=
      (coefficientGraph:Set (RegularHilbert F×RegularHilbert F)) := …
```

### `TGLExt.F1Fecho394.CanonicalFockModularIdentificationR17` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockModularIdentificationR17.lean)

> The actual dual-weight modular group is the regular implementation.
> The concrete coefficient unitary transports the full Tomita graphs, then
> recognition of their independently constructed resolvents transports CFC.
> No modular-flow equality or trace is supplied as an input.

**instance** `(instance)`

```lean
local instance : CompleteSpace GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : Star (GNSHilbert →L[ℂ] GNSHilbert) := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.target_graph_eq` (proof elided · prova elidida)

```lean
 theorem target_graph_eq : ClosedTomitaSquareGraph.graph actualClosedInput=
    (RegularScalarRealGraph.closedGraph weightContext:Set (GNSHilbert×GNSHilbert)) := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.target_graph_mem_iff` (proof elided · prova elidida)

```lean
 theorem target_graph_mem_iff (x y:GNSHilbert) :
    (x,y)∈ClosedTomitaSquareGraph.graph actualClosedInput ↔
      (x,y)∈RegularScalarRealGraph.closedGraph weightContext := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.unitary_graph` (proof elided · prova elidida)

```lean
 theorem unitary_graph :
    (coefficientUnitary.toHomeomorph.prodCongr coefficientUnitary.toHomeomorph) ''
      CoefficientTomitaSquare.graph coefficientRoot coefficientJ=
        ClosedTomitaSquareGraph.graph actualClosedInput := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.source_resolvent_mem` (proof elided · prova elidida)

```lean
 theorem source_resolvent_mem (x:RegularHilbert F) :
    (coefficientR x,x-coefficientR x)∈antilinearSquareGraph
      (CoefficientTomitaSquare.graph coefficientRoot coefficientJ) := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.resolvent_intertwines` (proof elided · prova elidida)

```lean
 theorem resolvent_intertwines (x:RegularHilbert F) :
    coefficientUnitary (coefficientR x)=CanonicalFockWeightModularOperator.scalarTomitaResolvent (coefficientUnitary x) := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.transported_resolvent_eq` (proof elided · prova elidida)

```lean
 theorem transported_resolvent_eq :
    SpectralTransport.transported (H := RegularHilbert F) (E := GNSHilbert) coefficientUnitary coefficientR=CanonicalFockWeightModularOperator.scalarTomitaResolvent := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.imaginary_intertwines` (proof elided · prova elidida)

```lean
 theorem imaginary_intertwines (t:ℝ) (x:RegularHilbert F) :
    coefficientUnitary (FibreModularCalculus.liftedFlow
      CanonicalFockPolar.modularR CanonicalFockPolar.modularR_nonneg CanonicalFockPolar.modularR_le_one
      CanonicalFockPolar.modularR_injective CanonicalFockPolar.modularR_complement_injective t x)=
        scalarTomitaImaginaryPower t (coefficientUnitary x) := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.actual_modular_implementation` (proof elided · prova elidida)

```lean
 theorem actual_modular_implementation (t:ℝ) (y:GNSHilbert) :
    scalarTomitaImaginaryPower t y=regularConjugationGNS t y := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.actual_regular_conjugation_norm` (proof elided · prova elidida)

```lean
theorem actual_regular_conjugation_norm (t:ℝ) (y:GNSHilbert) :
    ‖regularConjugationGNS t y‖=‖y‖ := …
```

**theorem** `F1Fecho.CanonicalFockModularIdentification.actual_regular_conjugation_group` (proof elided · prova elidida)

```lean
theorem actual_regular_conjugation_group (s t:ℝ) (y:GNSHilbert) :
    regularConjugationGNS s (regularConjugationGNS t y)=regularConjugationGNS (s+t) y := …
```

### `TGLExt.F1Fecho394.CanonicalFockNormalizedSplitR5` · v406 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockNormalizedSplitR5.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R52, 2026-10-16.
> Composition of the actual Fock corner, finite subprojection and existing
> inverse-supremum tracial law. Reuses the proof of V354FiniteEqualSplit and
> V354NormalizedSplit with the actual Fock suppliers, never SiteProfile.
> The trace normalization is performed by the actual dual action. No corner,
> finite projection, type-II property, equality of halves, or trace law is an
> input to the final existence theorems. The two imported R51 suppliers have
> terminal EXIT0 receipts. This consumer remains DECLARADO and uncompiled; it
> does not claim a total cyclic trace or a complete RemainingModularCoreInput.
> Require EXIT0 and all three public axiom reports.

**theorem** `F1Fecho.CanonicalFockNormalizedSplitR5.compressed_corner_algebra` (proof elided · prova elidida)

```lean
private theorem compressed_corner_algebra {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (e v q : H →L[ℂ] H) (hq : IsStarProjection q)
    (hv : star v*v=e) (hev : e*v=0) (hqe : q*e=q) :
    star (v*q)*(v*q)=q ∧
      IsStarProjection (star (star (v*q))*star (v*q)) ∧
      q*(star (star (v*q))*star (v*q))=0 := …
```

**theorem** `F1Fecho.CanonicalFockNormalizedSplitR5.mapped_orthogonal` (proof elided · prova elidida)

```lean
private theorem mapped_orthogonal {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (phi : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (q r : H →L[ℂ] H) (hqr : q*r=0) : phi q * phi r = 0 := …
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.PositiveCone`

```lean
private abbrev PositiveCone {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) :=
  {B : H →L[ℂ] H // B ∈ N ∧ 0 ≤ B}
```

**theorem** `F1Fecho.CanonicalFockNormalizedSplitR5.finite_equal_split_generic` (proof elided · prova elidida)

```lean
private theorem finite_equal_split_generic {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) (W : PositiveCone N → ℝ≥0∞)
    (square : N.toStarSubalgebra → PositiveCone N)
    (hsquare : ∀ a, (square a).val=star a.val*a.val)
    (htr : ∀ a, W (square a)=W (square (star a)))
    (hfinite : ∀ e : PositiveCone N, IsStarProjection e.val →
      e ≠ ⟨0,N.zero_mem,le_rfl⟩ →
      ∃ q : PositiveCone N, IsStarProjection q.val ∧
        0<W q ∧ W q<⊤ ∧ q.val*e.val=q.val)
    (hcorner : ∃ (e : PositiveCone N) (v : N.toStarSubalgebra),
      IsStarProjection e.val ∧ e ≠ ⟨0,N.zero_mem,le_rfl⟩ ∧
      star v.val*v.val=e.val ∧ e.val*v.val=0) :
    ∃ q r : PositiveCone N,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      W q=W r ∧ 0<W q ∧ W q<⊤ := …
```

**theorem** `F1Fecho.CanonicalFockNormalizedSplitR5.finite_split_support_generic` (proof elided · prova elidida)

```lean
private theorem finite_split_support_generic {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) (W : PositiveCone N → ℝ≥0∞)
    (plus : PositiveCone N → PositiveCone N → PositiveCone N)
    (hplus : ∀ q r, (plus q r).val=q.val+r.val)
    (hadd : ∀ q r, W (plus q r)=W q+W r)
    (hsplit : ∃ q r : PositiveCone N,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      W q=W r ∧ 0<W q ∧ W q<⊤) :
    ∃ q r : PositiveCone N,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      IsStarProjection (plus q r).val ∧ 0<W (plus q r) ∧ W (plus q r)<⊤ ∧
      W q=W r ∧ 0<W q := …
```

**theorem** `F1Fecho.CanonicalFockNormalizedSplitR5.normalized_split_generic` (proof elided · prova elidida)

```lean
private theorem normalized_split_generic {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) (W : PositiveCone N → ℝ≥0∞)
    (plus : PositiveCone N → PositiveCone N → PositiveCone N)
    (hplus : ∀ q r, (plus q r).val=q.val+r.val)
    (phi : ℝ → (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (dual : ℝ → PositiveCone N → PositiveCone N)
    (hdual : ∀ s p, (dual s p).val=phi s p.val)
    (hscale : ∀ s p, W (dual s p)=ENNReal.ofReal (Real.exp (-s))*W p)
    (hcalibrate : ∀ p, 0<W p → W p<⊤ → W (dual (Real.log (W p).toReal) p)=1)
    (hsplit : ∃ q r : PositiveCone N,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      IsStarProjection (plus q r).val ∧ 0<W (plus q r) ∧ W (plus q r)<⊤ ∧
      W q=W r ∧ 0<W q) :
    ∃ q r : PositiveCone N,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      W (plus q r)=1 ∧ W q=W r := …
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.AmbientHilbert`

```lean
private abbrev AmbientHilbert := RegularHilbert F1Rede.BosonicFock.F
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientNormedAddCommGroup`

```lean
private abbrev ambientNormedAddCommGroup : NormedAddCommGroup AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientInnerProductSpace`

```lean
private abbrev ambientInnerProductSpace : InnerProductSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientNormedSpace`

```lean
private abbrev ambientNormedSpace : NormedSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientModule`

```lean
private abbrev ambientModule : Module ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientTopologicalSpace`

```lean
private abbrev ambientTopologicalSpace : TopologicalSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientUniformSpace`

```lean
private abbrev ambientUniformSpace : UniformSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientCompleteSpace`

```lean
private abbrev ambientCompleteSpace : CompleteSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientStar`

```lean
private abbrev ambientStar : Star (AmbientHilbert →L[ℂ] AmbientHilbert) := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockNormalizedSplitR5.ambientOrder`

```lean
private abbrev ambientOrder : PartialOrder (AmbientHilbert →L[ℂ] AmbientHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := AmbientHilbert)
```

**theorem** `F1Fecho.CanonicalFockNormalizedSplitR5.finite_equal_split` (proof elided · prova elidida)

```lean
theorem finite_equal_split :
    ∃ q r : PositiveInput,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      value q=value r ∧ 0<value q ∧ value q<⊤ := …
```

**theorem** `F1Fecho.CanonicalFockNormalizedSplitR5.finite_split_support` (proof elided · prova elidida)

> The sum is a positive finite projection with equal positive faces.

```lean
theorem finite_split_support :
    ∃ q r : PositiveInput,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      IsStarProjection (add q r).val ∧ 0<value (add q r) ∧ value (add q r)<⊤ ∧
      value q=value r ∧ 0<value q := …
```

**theorem** `F1Fecho.CanonicalFockNormalizedSplitR5.normalized_split_exists` (proof elided · prova elidida)

> Exact positive-data interface for PF=Q+R in RemainingModularCoreInput.

```lean
theorem normalized_split_exists :
    ∃ q r : PositiveInput,
      IsStarProjection q.val ∧ IsStarProjection r.val ∧ q.val*r.val=0 ∧
      value (add q r)=1 ∧ value q=value r := …
```

### `TGLExt.F1Fecho394.CanonicalFockPolarFlipR4` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockPolarFlipR4.lean)

> The actual polar antiunitary exchanges the independently constructed GNS
> resolvent with its complement. All inputs below have concrete constructors;
> no modular flip, trace, or polar factorization is assumed.

**instance** `(instance)`

```lean
local instance : CompleteSpace GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolar_resolvent` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_resolvent (z : GNSHilbert) :
    scalarTomitaPolarFactor (CanonicalFockWeightModularOperator.scalarTomitaResolvent z)=
      scalarTomitaPolarFactor z-CanonicalFockWeightModularOperator.scalarTomitaResolvent (scalarTomitaPolarFactor z) := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolar_conjugate_resolvent` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_conjugate_resolvent :
    antiunitaryConjugate (H := GNSHilbert) scalarTomitaPolarFactor CanonicalFockWeightModularOperator.scalarTomitaResolvent=
      1-CanonicalFockWeightModularOperator.scalarTomitaResolvent := …
```

### `TGLExt.F1Fecho394.CanonicalFockPolarRightAlgebraR6` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockPolarRightAlgebraR6.lean)

> Algebraic closure on the actual full-weight Fock domain. Consumes the
> generic star algebra directly and checks its carrier against the native predicate.
> J remains explicit until the actual polar consumer.

**instance** `(instance)`

```lean
local instance : CompleteSpace GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**def** `F1Fecho.CanonicalFockPolarRight.ScalarPolarRight`

> The actual polar right identity on the existing full weight domain.

```lean
def ScalarPolarRight  (b : F1Fecho.CanonicalFockRegular.core.toStarSubalgebra) : Prop :=
  ∀ A : scalarWeightLeftIdeal, ∃ h : A.val*b ∈ scalarWeightLeftIdeal,
    scalarWeightGNSEmbedding ⟨A.val*b,h⟩ =
      antiunitaryConjugate (H := GNSHilbert) J
        (scalarGNSRepresentation (star b)) (scalarWeightGNSEmbedding A)
```

**abbrev** `F1Fecho.CanonicalFockPolarRight.scalarPolarRightAlgebra`

> Consume the already proved generic star algebra in one application.

```lean
abbrev scalarPolarRightAlgebra := F1Fecho.GenericPolarRightAlgebra.scalarPolarRightAlgebra
  (H := GNSHilbert) (𝒜 := F1Fecho.CanonicalFockRegular.core.toStarSubalgebra)
  scalarWeightLeftIdeal scalarWeightGNSEmbedding scalarGNSRepresentation J
```

**theorem** `F1Fecho.CanonicalFockPolarRight.scalarPolarRightAlgebra_mem_iff` (proof elided · prova elidida)

```lean
theorem scalarPolarRightAlgebra_mem_iff
    (b : F1Fecho.CanonicalFockRegular.core.toStarSubalgebra) :
    b ∈ scalarPolarRightAlgebra J ↔ ScalarPolarRight J b ∧ ScalarPolarRight J (star b) := …
```

### `TGLExt.F1Fecho394.CanonicalFockPolarRightClosureR10` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockPolarRightClosureR10.lean)

> Closure, strong-star transport and cutoff consequences on the SAME Fock
> GNS. The regular-unitary polar identity remains explicit until its separate
> actual polar consumer. Reuses V351 modules as incorporated in v393.

**instance** `(instance)`

```lean
local instance : CompleteSpace F1Fecho.CanonicalFockGNS.GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : Star (F1Fecho.CanonicalFockGNS.GNSHilbert →L[ℂ] F1Fecho.CanonicalFockGNS.GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar F1Fecho.CanonicalFockGNS.GNSSubspace
```

**theorem** `F1Fecho.CanonicalFockPolarRight.scalarPolarRight_isClosed` (proof elided · prova elidida)

> Closedness uses bounded cut identities, not a false finite-minorant
> characterization of the nontracial weight.

```lean
theorem scalarPolarRight_isClosed  :
    IsClosed {b : core.toStarSubalgebra | ScalarPolarRight J b} := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.scalarPolarRightAlgebra_isClosed` (proof elided · prova elidida)

```lean
theorem scalarPolarRightAlgebra_isClosed  :
    IsClosed (scalarPolarRightAlgebra J : Set core.toStarSubalgebra) := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.scalarRightAction_cfc` (proof elided · prova elidida)

> Consume the ambient CFC, using a norm-closed image of the actual
> right-identity algebra. No CFC or completeness of the core subtype is assumed.

```lean
theorem scalarRightAction_cfc 
    (b : core.toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra J) (f : ℂ → ℂ) :
    ∃ hf : cfc f b.val ∈ core.toStarSubalgebra,
      (⟨cfc f b.val,hf⟩ : core.toStarSubalgebra) ∈
        scalarPolarRightAlgebra J := …
```

**instance** `(instance)`

```lean
local instance : CompleteSpace F1Fecho.CanonicalFockGNS.GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : Star (F1Fecho.CanonicalFockGNS.GNSHilbert →L[ℂ] F1Fecho.CanonicalFockGNS.GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar F1Fecho.CanonicalFockGNS.GNSSubspace
```

**theorem** `F1Fecho.CanonicalFockPolarRight.scalarRightAction_closed_of_bounded_strongStar` (proof elided · prova elidida)

> Pass a proved right identity to an actual bounded strong-star limit.
> The approximating family is an input, not asserted to exist by this theorem.

```lean
theorem scalarRightAction_closed_of_bounded_strongStar 
    {ι : Type*} {l : Filter ι} [NeBot l]
    (b : ι → core.toStarSubalgebra)
    (B : core.toStarSubalgebra) (C : ℝ)
    (hbound : ∀ i, ‖(b i).val‖ ≤ C)
    (hstrong : ∀ x, Tendsto (fun i => (b i).val x) l (𝓝 (B.val x)))
    (hadjoint : ∀ x, Tendsto (fun i => (star (b i)).val x) l (𝓝 ((star B).val x)))
    (A : scalarWeightLeftIdeal)
    (hact : ∀ i, ∃ hi : A.val * b i ∈ scalarWeightLeftIdeal,
      scalarWeightGNSEmbedding ⟨A.val*b i,hi⟩ =
        antiunitaryConjugate (H := GNSHilbert) J
          (scalarGNSRepresentation (star (b i))) (scalarWeightGNSEmbedding A)) :
    ∃ hAB : A.val * B ∈ scalarWeightLeftIdeal,
      scalarWeightGNSEmbedding ⟨A.val*B,hAB⟩ =
        antiunitaryConjugate (H := GNSHilbert) J
          (scalarGNSRepresentation (star B)) (scalarWeightGNSEmbedding A) := …
```

### `TGLExt.F1Fecho394.CanonicalFockPolarRightCutoffsR13` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockPolarRightCutoffsR13.lean)

> Cutoff and right-action consequences using the compiled first-resolvent module.
> The full scaled trace/PF construction remains a later obligation.
> No original or earlier attempt is replaced.

**theorem** `F1Fecho.CanonicalFockPolarRight.regularSpectralResolvent_right` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_right (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (hreg : ∀t, regularRightCoreElement t ∈ scalarPolarRightAlgebra J) :
    (⟨regularSpectralResolvent fockFlow,regularSpectralResolvent_mem fockFlow M⟩ :
      (core).toStarSubalgebra) ∈ scalarPolarRightAlgebra J := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.regularInverseGeneratorCutoff_right` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_right (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (hreg : ∀t, regularRightCoreElement t ∈ scalarPolarRightAlgebra J) (ε : ℝ) (hε : 0 < ε) :
    (⟨regularInverseGeneratorCutoff fockFlow ε,regularInverseGeneratorCutoff_mem fockFlow M ε⟩ :
      (core).toStarSubalgebra) ∈ scalarPolarRightAlgebra J := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.hilbertPositiveSqrt_complex_cfc` (proof elided · prova elidida)

> Consume the standard real/complex CFC bridges for the original positive
> square root; no independent root is introduced.

```lean
private theorem hilbertPositiveSqrt_complex_cfc
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (T : H →L[ℂ] H) (h0 : 0 ≤ T) :
    hilbertPositiveSqrt T = cfc (fun z : ℂ => (Real.sqrt z.re : ℂ)) T := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.scalarRightAction_sqrt` (proof elided · prova elidida)

```lean
theorem scalarRightAction_sqrt (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (b : (core).toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra J) (h0 : 0 ≤ b.val) :
    ∃ h : hilbertPositiveSqrt b.val ∈ core,
      (⟨hilbertPositiveSqrt b.val,h⟩ : (core).toStarSubalgebra) ∈
        scalarPolarRightAlgebra J := …
```

**theorem** `F1Fecho.CanonicalFockPolarRight.regularInverseGeneratorCutoff_sqrt_right` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_sqrt_right (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (hreg : ∀t, regularRightCoreElement t ∈ scalarPolarRightAlgebra J) (ε : ℝ) (hε : 0 < ε) :
    ∃ h : hilbertPositiveSqrt (regularInverseGeneratorCutoff fockFlow ε) ∈ core,
      (⟨hilbertPositiveSqrt (regularInverseGeneratorCutoff fockFlow ε),h⟩ :
        (core).toStarSubalgebra) ∈ scalarPolarRightAlgebra J := …
```

### `TGLExt.F1Fecho394.CanonicalFockPolarRightCutsR3` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockPolarRightCutsR3.lean)

> Closure, strong-star transport and cutoff consequences on the SAME Fock
> GNS. The regular-unitary polar identity remains explicit until its separate
> actual polar consumer. Reuses V351 modules as incorporated in v393.

**instance** `(instance)`

```lean
local instance : CompleteSpace F1Fecho.CanonicalFockGNS.GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**theorem** `F1Fecho.CanonicalFockPolarRight.scalarPolarRight_iff_cuts` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_iff_cuts 
    (b : core.toStarSubalgebra) :
    ScalarPolarRight J b ↔ ∀ A : scalarWeightLeftIdeal, ∀ n : ℕ,
      scalarGNSCutMap (n : ℝ)
        (antiunitaryConjugate (H := GNSHilbert) J
          (scalarGNSRepresentation (star b)) (scalarWeightGNSEmbedding A)) =
        dualOrbitRepresentation (A.val.val*b.val) (scalarCutVacuum (n : ℝ)) := …
```

### `TGLExt.F1Fecho394.CanonicalFockPositiveShiftTransportR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockPositiveShiftTransportR2.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R50, 2026-10-16.
> R2 unfolds positiveAsCore explicitly in the two power-coercion proofs.
> The square-pair proof from V354PositiveTraceTransport is reused at a generic
> von Neumann algebra. Its quadratic-value premise is discharged in the concrete
> Fock consumer by R49, rather than assumed as a trace on the final interface.
> The already constructed boundedPolar and its shift-support theorem are reused.
> PositiveInput, inverseSupremum and value are the existing Fock objects.
> No SiteProfile, replacement GNS, positive weight or polar construction is added.
> Compilation and independent review remain required; full R7/PF is not asserted.

**theorem** `F1Fecho.CanonicalFockPositiveShiftTransportR2.positive_transport_square_pair` (proof elided · prova elidida)

```lean
theorem positive_transport_square_pair {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) (p q u : N.toStarSubalgebra) (hq : 0 ≤ q.val)
    (htransport : p.val = u.val*q.val*star u.val)
    (hsupport : (star u.val*u.val)*q.val = q.val) :
    ∃ a : N.toStarSubalgebra,
      star a.val*a.val=q.val ∧ a.val*star a.val=p.val := …
```

**theorem** `F1Fecho.CanonicalFockPositiveShiftTransportR2.quadraticValue_transport_of_support` (proof elided · prova elidida)

> Generic algebraic consumer. The concrete theorem below supplies hquadratic.

```lean
theorem quadraticValue_transport_of_support {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) (W : (H →L[ℂ] H) → ℝ≥0∞)
    (hquadratic : ∀ a : N.toStarSubalgebra,
      W (star a.val * a.val) = W (a.val * star a.val))
    (p q u : N.toStarSubalgebra) (hq : 0 ≤ q.val)
    (htransport : p.val = u.val * q.val * star u.val)
    (hsupport : (star u.val * u.val) * q.val = q.val) :
    W p.val = W q.val := …
```

**def** `F1Fecho.CanonicalFockPositiveShiftTransportR2.positiveAsCore`

> The positive operator embedded into the same represented Fock core.

```lean
def positiveAsCore (p : PositiveInput) : core.toStarSubalgebra := ⟨p.val, p.property.1⟩
```

**theorem** `F1Fecho.CanonicalFockPositiveShiftTransportR2.value_transport_of_support` (proof elided · prova elidida)

> R49 supplies the quadratic law of the existing inverse supremum.

```lean
theorem value_transport_of_support (p q : PositiveInput) (u : core.toStarSubalgebra)
    (htransport : p.val = u.val * q.val * star u.val)
    (hsupport : (star u.val * u.val) * q.val = q.val) :
    value p = value q := …
```

**theorem** `F1Fecho.CanonicalFockPositiveShiftTransportR2.positiveShift_value_compatible` (proof elided · prova elidida)

> The actual polar in the same core gives positive shift compatibility.
> No trace, support equality, or polar existence premise is added.

```lean
theorem positiveShift_value_compatible (p q : PositiveInput)
    (h : ShiftRelated (positiveAsCore p) (positiveAsCore q)) :
    value p = value q := …
```

### `TGLExt.F1Fecho394.CanonicalFockRegularGNSR9` · v406 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockRegularGNSR9.lean)

> Actual commuting right action and regular-conjugation candidate on the
> same weight GNS space. No equality with its CFC modular group is assumed.

**instance** `(instance)`

```lean
local instance : CompleteSpace GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : Star (GNSHilbert →L[ℂ] GNSHilbert) := F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularRightGNS_commutes_left` (proof elided · prova elidida)

> Associativity on the full scalar-weight ideal, followed by density,
> proves commutation with EVERY represented left algebra element.

```lean
theorem regularRightGNS_commutes_left (t : ℝ)
    (B : (core).toStarSubalgebra) :
    Commute (regularRightGNS t) (scalarGNSRepresentation B) := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularRightGNS_strongly_continuous` (proof elided · prova elidida)

```lean
theorem regularRightGNS_strongly_continuous (z : GNSHilbert) :
    Continuous (fun t : ℝ => regularRightGNS t z) := …
```

**def** `F1Fecho.CanonicalFockRegularGNS.regularConjugationGNS`

```lean
def regularConjugationGNS (t : ℝ) : GNSHilbert →L[ℂ] GNSHilbert :=
  scalarGNSRepresentation (regularRightCoreElement t) * regularRightGNS (-t)
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularConjugationGNS_intertwines` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_intertwines (t : ℝ) (A : scalarWeightLeftIdeal) :
    regularConjugationGNS t (scalarWeightGNSEmbedding A) =
      scalarWeightGNSEmbedding (scalarWeightLeftProduct (regularRightCoreElement t)
        (scalarRegularRightProduct (-t) A)) := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularConjugationGNS_zero` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_zero : regularConjugationGNS 0=1 := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularRightCoreElement_mul` (proof elided · prova elidida)

```lean
theorem regularRightCoreElement_mul (s t : ℝ) :
    regularRightCoreElement s * regularRightCoreElement t = regularRightCoreElement (s+t) := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.group_product_mul` (proof elided · prova elidida)

```lean
private theorem group_product_mul {A:Type*} [Monoid A] (L R:ℝ→A)
    (hL:∀s t,L s*L t=L (s+t)) (hR:∀s t,R s*R t=R (s+t))
    (hc:∀s t,Commute (R s) (L t)) (s t:ℝ) :
    (L s*R (-s))*(L t*R (-t))=L (s+t)*R (-(s+t)) := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularConjugationGNS_mul` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_mul (s t : ℝ) :
    regularConjugationGNS s * regularConjugationGNS t = regularConjugationGNS (s+t) := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.group_product_star` (proof elided · prova elidida)

```lean
private theorem group_product_star {A:Type*} [Monoid A]
    (st:A→A) (hstm:∀x y,st (x*y)=st y*st x)
    (L R:ℝ→A) (hL:∀t,st (L t)=L (-t)) (hR:∀t,st (R t)=R (-t))
    (hc:∀s t,Commute (R s) (L t)) (t:ℝ) :
    st (L t*R (-t))=L (-t)*R (-(-t)) := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularConjugationGNS_star` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_star (t : ℝ) :
    star (regularConjugationGNS t) = regularConjugationGNS (-t) := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.group_unitary` (proof elided · prova elidida)

```lean
private theorem group_unitary {A:Type*} [Monoid A] [Star A]
    (U:ℝ→A) (h0:U 0=1) (hm:∀s t,U s*U t=U (s+t))
    (hs:∀t,star (U t)=U (-t)) (t:ℝ) : star (U t)*U t=1 ∧ U t*star (U t)=1 := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularConjugationGNS_unitary` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_unitary (t : ℝ) :
    star (regularConjugationGNS t) * regularConjugationGNS t=1 ∧
    regularConjugationGNS t * star (regularConjugationGNS t)=1 := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularConjugationGNS_ambient` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_ambient (t : ℝ) (z : GNSHilbert) :
    (regularConjugationGNS t z).val =
      TGLV350.Regular.fibre (TGLV350.Regular.fibre
        (F1Fecho.RegularCovariantCore.boostCLM fockFlow t)) z.val := …
```

**theorem** `F1Fecho.CanonicalFockRegularGNS.regularConjugationGNS_strongly_continuous` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_strongly_continuous (z : GNSHilbert) :
    Continuous (fun t : ℝ => regularConjugationGNS t z) := …
```

### `TGLExt.F1Fecho394.CanonicalFockRegularRightGNSR11` · v406 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockRegularRightGNSR11.lean)

**instance** `(instance)`

```lean
local instance : CompleteSpace GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : Star (GNSHilbert →L[ℂ] GNSHilbert) := F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**def** `F1Fecho.CanonicalFockRegularRightGNS.regularRightCoreElement`

```lean
def regularRightCoreElement (t : ℝ) :
    (core).toStarSubalgebra :=
  ⟨regularUnitary t,regular_mem t⟩
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightCoreElement_star` (proof elided · prova elidida)

```lean
theorem regularRightCoreElement_star (t : ℝ) :
    star (regularRightCoreElement t) = regularRightCoreElement (-t) := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.scalarWeight_right_regular_eq` (proof elided · prova elidida)

```lean
theorem scalarWeight_right_regular_eq
    (A : (core).toStarSubalgebra) (t : ℝ) :
    TGLV350.Regular.dualQuadraticIntegral (star (A.val * regularUnitary t) *
      (A.val * regularUnitary t)) (regularFockVacuum) =
    TGLV350.Regular.dualQuadraticIntegral (star A.val * A.val) (regularFockVacuum) := …
```

**def** `F1Fecho.CanonicalFockRegularRightGNS.scalarRegularRightProduct`

```lean
def scalarRegularRightProduct
    (t : ℝ) (A : scalarWeightLeftIdeal) : scalarWeightLeftIdeal :=
  ⟨A.val * regularRightCoreElement t,by
    change TGLV350.Regular.dualQuadraticIntegral (star (A.val.val * regularUnitary t) *
      (A.val.val * regularUnitary t)) (regularFockVacuum) < ⊤
    rw [scalarWeight_right_regular_eq]
    exact A.property⟩
```

**def** `F1Fecho.CanonicalFockRegularRightGNS.regularRightAmbient`

> The character acts on the outer coordinate and TGLV350.Regular.shift on the inner coordinate.

```lean
def regularRightAmbient (t : ℝ) :
    TGLV350.Regular.RegularHilbert (TGLV350.Regular.RegularHilbert (F)) →L[ℂ]
      TGLV350.Regular.RegularHilbert (TGLV350.Regular.RegularHilbert (F)) :=
  F1Fecho.RegularRightAction.ambient (H:=F) t
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.characterPhase_comm` (proof elided · prova elidida)

```lean
theorem characterPhase_comm (s t : ℝ) : TGLV350.Regular.characterPhase s t = TGLV350.Regular.characterPhase t s := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightAmbient_zero` (proof elided · prova elidida)

```lean
theorem regularRightAmbient_zero : regularRightAmbient 0 = 1 := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightAmbient_mul` (proof elided · prova elidida)

```lean
theorem regularRightAmbient_mul (s t : ℝ) :
    regularRightAmbient s * regularRightAmbient t = regularRightAmbient (s+t) := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightAmbient_star` (proof elided · prova elidida)

```lean
theorem regularRightAmbient_star (t : ℝ) :
    star (regularRightAmbient t) = regularRightAmbient (-t) := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.scalarRegularRightOrbit_intertwines` (proof elided · prova elidida)

```lean
theorem scalarRegularRightOrbit_intertwines
    (t : ℝ) (A : scalarWeightLeftIdeal) :
    regularRightAmbient t (F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit A) =
      F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit (scalarRegularRightProduct t A) := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightAmbient_preserves_GNS` (proof elided · prova elidida)

```lean
theorem regularRightAmbient_preserves_GNS (t : ℝ) :
    ∀ v ∈ GNSSubspace, regularRightAmbient t v ∈ GNSSubspace := …
```

**def** `F1Fecho.CanonicalFockRegularRightGNS.regularRightGNS`

```lean
def regularRightGNS (t : ℝ) : GNSHilbert →L[ℂ] GNSHilbert :=
  (regularRightAmbient t).restrict (regularRightAmbient_preserves_GNS t)
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightGNS_intertwines` (proof elided · prova elidida)

```lean
theorem regularRightGNS_intertwines (t : ℝ) (A : scalarWeightLeftIdeal) :
    regularRightGNS t (scalarWeightGNSEmbedding A) =
      scalarWeightGNSEmbedding (scalarRegularRightProduct t A) := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightGNS_zero` (proof elided · prova elidida)

```lean
theorem regularRightGNS_zero : regularRightGNS 0 = 1 := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightGNS_mul` (proof elided · prova elidida)

```lean
theorem regularRightGNS_mul (s t : ℝ) :
    regularRightGNS s * regularRightGNS t = regularRightGNS (s+t) := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightGNS_star` (proof elided · prova elidida)

```lean
theorem regularRightGNS_star (t : ℝ) :
    star (regularRightGNS t) = regularRightGNS (-t) := …
```

**theorem** `F1Fecho.CanonicalFockRegularRightGNS.regularRightGNS_unitary` (proof elided · prova elidida)

```lean
theorem regularRightGNS_unitary (t : ℝ) :
    star (regularRightGNS t) * regularRightGNS t = 1 ∧
      regularRightGNS t * star (regularRightGNS t) = 1 := …
```

### `TGLExt.F1Fecho394.CanonicalFockRightAverageR3` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockRightAverageR3.lean)

**theorem** `F1Fecho.CanonicalFockRightAverage.regularUnitary_vacuum_is_shift` (proof elided · prova elidida)

```lean
theorem regularUnitary_vacuum_is_shift  (t : ℝ) :
    regularUnitary t regularFockVacuum = shift t regularFockVacuum := …
```

**theorem** `F1Fecho.CanonicalFockRightAverage.scalarOrbit_right_regular` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_regular 
    (A : (core).toStarSubalgebra) (s t : ℝ) :
    dualAmbient s (A.val * regularUnitary t) regularFockVacuum =
      characterPhase s t • shift t (dualAmbient s A.val regularFockVacuum) := …
```

**theorem** `F1Fecho.CanonicalFockRightAverage.scalarOrbit_right_average` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average 
    (A : (core).toStarSubalgebra) (s h : ℝ) :
    dualAmbient s (A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h) regularFockVacuum =
      shiftCharacterAverage s h (dualAmbient s A.val regularFockVacuum) := …
```

**theorem** `F1Fecho.CanonicalFockRightAverage.scalarOrbit_right_average_norm_le` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average_norm_le 
    (A : (core).toStarSubalgebra) (s h : ℝ) :
    ‖dualAmbient s (A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h) regularFockVacuum‖ ≤
      ‖dualAmbient s A.val regularFockVacuum‖ := …
```

**theorem** `F1Fecho.CanonicalFockRightAverage.scalarOrbit_right_average_tendsto` (proof elided · prova elidida)

```lean
theorem scalarOrbit_right_average_tendsto 
    (A : (core).toStarSubalgebra) (s : ℝ) :
    Tendsto (fun h : ℝ => dualAmbient s (A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h) regularFockVacuum)
      (𝓝[≠] 0) (𝓝 (dualAmbient s A.val regularFockVacuum)) := …
```

**theorem** `F1Fecho.CanonicalFockRightAverage.scalarWeight_right_average_le` (proof elided · prova elidida)

```lean
theorem scalarWeight_right_average_le 
    (A : (core).toStarSubalgebra) (h : ℝ) :
    dualQuadraticIntegral (star (A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h) * (A.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h))
      regularFockVacuum ≤ dualQuadraticIntegral (star A.val * A.val) regularFockVacuum := …
```

**def** `F1Fecho.CanonicalFockRightAverage.scalarWeightRightRegularization`

```lean
def scalarWeightRightRegularization  (A : scalarWeightLeftIdeal ) (h : ℝ) :
    scalarWeightLeftIdeal :=
  ⟨⟨A.val.val * F1Fecho.RegularCoreAverage.regularAverage fockFlow h,
    (core).mul_mem A.val.property (F1Fecho.RegularCoreAverage.regularAverage_mem fockFlow M h)⟩,
    (scalarWeight_right_average_le A.val h).trans_lt A.property⟩
```

**theorem** `F1Fecho.CanonicalFockRightAverage.scalarWeightRightRegularization_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightRightRegularization_uniform 
    (A : scalarWeightLeftIdeal ) (h : ℝ) (hh : 0 < h) :
    (scalarWeightRightRegularization A h).val ∈ finiteLeftIdeal := …
```

### `TGLExt.F1Fecho394.CanonicalFockRightPolarBridgeR5` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockRightPolarBridgeR5.lean)

> The actual polar conjugation exchanges regular left and right multiplication. Uses the dense range of the proved positive root, not an input right-action identity.

**instance** `(instance)`

```lean
local instance : CompleteSpace F1Fecho.CanonicalFockGNS.GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : Star (F1Fecho.CanonicalFockGNS.GNSHilbert →L[ℂ] F1Fecho.CanonicalFockGNS.GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar F1Fecho.CanonicalFockGNS.GNSSubspace
```

**theorem** `F1Fecho.CanonicalFockRightPolar.scalarTomitaPolarFactor_regular_right` (proof elided · prova elidida)

> The actual polar antiunitary exchanges this right action with left
> multiplication. The extension uses the dense image of the SAME positive root.

```lean
theorem scalarTomitaPolarFactor_regular_right  (t : ℝ)
    (z : GNSHilbert) :
    scalarTomitaPolarFactor (regularRightGNS t z) =
      scalarGNSRepresentation (star (regularRightCoreElement t))
        (scalarTomitaPolarFactor z) := …
```

**theorem** `F1Fecho.CanonicalFockRightPolar.scalarTomitaPolar_conjugate_regular_right` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolar_conjugate_regular_right  (t : ℝ) :
    antiunitaryConjugate (H := GNSHilbert) (scalarTomitaPolarFactor) (regularRightGNS t) =
      scalarGNSRepresentation (star (regularRightCoreElement t)) := …
```

**theorem** `F1Fecho.CanonicalFockRightPolar.scalarTomitaPolarFactor_regular_left` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_regular_left  (t : ℝ)
    (z : GNSHilbert) :
    scalarTomitaPolarFactor
      (scalarGNSRepresentation (star (regularRightCoreElement t)) z) =
        regularRightGNS t (scalarTomitaPolarFactor z) := …
```

**theorem** `F1Fecho.CanonicalFockRightPolar.scalarRightAction_regular` (proof elided · prova elidida)

> The previously constructed right translation is the original polar right
> action on every vector in the full scalar-weight ideal.

```lean
theorem scalarRightAction_regular  (t : ℝ)
    (A : scalarWeightLeftIdeal) :
    scalarWeightGNSEmbedding (scalarRegularRightProduct t A) =
      antiunitaryConjugate (H := GNSHilbert) (scalarTomitaPolarFactor)
        (scalarGNSRepresentation (star (regularRightCoreElement t)))
          (scalarWeightGNSEmbedding A) := …
```

**theorem** `F1Fecho.CanonicalFockRightPolar.scalarPolarRightAlgebra_regular_mem` (proof elided · prova elidida)

```lean
theorem scalarPolarRightAlgebra_regular_mem (t : ℝ) :
    regularRightCoreElement t ∈ scalarPolarRightAlgebra scalarTomitaPolarFactor := …
```

### `TGLExt.F1Fecho394.CanonicalFockRightRootR10` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockRightRootR10.lean)

> Regular right multiplication commutes with the exact resolvent and its
> positive graph square root on the same Fock weight GNS.

**theorem** `F1Fecho.MappedStarFamily.star_inverse_family` (proof elided · prova elidida)

```lean
theorem star_inverse_family (π : A →⋆ₐ[ℂ] (H →L[ℂ] H))
    (b : ℝ → A) (hb : ∀ t, star (b t) = b (-t)) (t : ℝ) :
    star (π (star (b t))) = π (star (b (-t))) := …
```

**instance** `(instance)`

```lean
local instance : CompleteSpace F1Fecho.CanonicalFockGNS.GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : Star (F1Fecho.CanonicalFockGNS.GNSHilbert →L[ℂ] F1Fecho.CanonicalFockGNS.GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar F1Fecho.CanonicalFockGNS.GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockRightRoot.scalarTomitaPositiveRoot`

```lean
abbrev scalarTomitaPositiveRoot := resolventSquareRoot (H := GNSHilbert) scalarTomitaResolvent
  scalarTomitaResolvent_nonneg scalarTomitaResolvent_injective
```

**theorem** `F1Fecho.CanonicalFockRightRoot.scalarTomitaResolvent_regular_right_commutes` (proof elided · prova elidida)

> Commutation is transferred from the full domain of A to its actual
> bounded inverse (I+A)^(-1), using both inverse equations already proved.

```lean
theorem scalarTomitaResolvent_regular_right_commutes (t : ℝ) :
    Commute scalarTomitaResolvent (regularRightGNS t) := …
```

**theorem** `F1Fecho.CanonicalFockRightRoot.scalarTomitaPositiveRoot_regular_right_graph` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_regular_right_graph  (t : ℝ)
    (x : (scalarTomitaPositiveRoot ).domain) :
    (regularRightGNS  t (x : GNSHilbert),
      regularRightGNS  t (scalarTomitaPositiveRoot  x)) ∈ (scalarTomitaPositiveRoot ).graph := …
```

**theorem** `F1Fecho.CanonicalFockRightRoot.scalarRegularRight_mem_rootDomain` (proof elided · prova elidida)

```lean
theorem scalarRegularRight_mem_rootDomain (t : ℝ)
    (x : scalarTomitaPositiveRoot.domain) :
    regularRightGNS t (x : GNSHilbert) ∈ scalarTomitaPositiveRoot.domain := …
```

**abbrev** `F1Fecho.CanonicalFockRightRoot.scalarRegularRightRootInput`

```lean
abbrev scalarRegularRightRootInput (t : ℝ)
    (x : scalarTomitaPositiveRoot.domain) : scalarTomitaPositiveRoot.domain :=
  GenericRootDomainTransport.mappedInput (H := GNSHilbert)
    scalarTomitaResolvent (regularRightGNS t) scalarTomitaResolvent_nonneg
    scalarTomitaResolvent_injective (scalarTomitaResolvent_regular_right_commutes t) x
```

**theorem** `F1Fecho.CanonicalFockRightRoot.scalarTomitaPositiveRoot_regular_right_commutes` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_regular_right_commutes (t : ℝ)
    (x : scalarTomitaPositiveRoot.domain) :
    scalarTomitaPositiveRoot (scalarRegularRightRootInput t x) =
      regularRightGNS t (scalarTomitaPositiveRoot x) := …
```

**theorem** `F1Fecho.CanonicalFockRightRoot.scalarRegularRight_rootDomain_iff` (proof elided · prova elidida)

```lean
theorem scalarRegularRight_rootDomain_iff (t : ℝ) (x : GNSHilbert) :
    regularRightGNS t x ∈ scalarTomitaPositiveRoot.domain ↔ x ∈ scalarTomitaPositiveRoot.domain := …
```

### `TGLExt.F1Fecho394.CanonicalFockRightTomitaR3` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockRightTomitaR3.lean)

> Actual regular right multiplication preserves the full closed Tomita graph
> on the existing Fock weight GNS. No modular identity is assumed.

**def** `F1Fecho.CanonicalFockRightTomita.scalarWeightStarRegularRightProduct`

```lean
def scalarWeightStarRegularRightProduct  (t : ℝ)
    (A : scalarWeightStarCore ) : scalarWeightStarCore  :=
  F1Fecho.GenericFiniteStarRight.product weightContext A (regularRightCoreElement t)
    (scalarRegularRightProduct t ⟨A.val,A.property.1⟩).property
```

**theorem** `F1Fecho.CanonicalFockRightTomita.scalarWeightStarRegularRight_embedding` (proof elided · prova elidida)

```lean
theorem scalarWeightStarRegularRight_embedding  (t : ℝ)
    (A : scalarWeightStarCore ) :
    scalarWeightStarEmbedding  (scalarWeightStarRegularRightProduct  t A) =
      regularRightGNS  t (scalarWeightStarEmbedding  A) := …
```

**theorem** `F1Fecho.CanonicalFockRightTomita.scalarWeightStarRegularRight_star_embedding` (proof elided · prova elidida)

```lean
theorem scalarWeightStarRegularRight_star_embedding  (t : ℝ)
    (A : scalarWeightStarCore ) :
    scalarWeightStarEmbedding  (star (scalarWeightStarRegularRightProduct  t A)) =
      scalarGNSRepresentation  (star (regularRightCoreElement  t))
        (scalarWeightStarEmbedding  (star A)) := …
```

**def** `F1Fecho.CanonicalFockRightTomita.regularRightGraphMap`

```lean
def regularRightGraphMap  (t : ℝ)
    (p : GNSHilbert × GNSHilbert) :
    GNSHilbert × GNSHilbert :=
  (regularRightGNS  t p.1,
    scalarGNSRepresentation  (star (regularRightCoreElement  t)) p.2)
```

**theorem** `F1Fecho.CanonicalFockRightTomita.regularRightGraphMap_continuous` (proof elided · prova elidida)

```lean
theorem regularRightGraphMap_continuous  (t : ℝ) :
    Continuous (regularRightGraphMap  t) := …
```

**theorem** `F1Fecho.CanonicalFockRightTomita.regularRightGraphMap_preserves_weight_graph` (proof elided · prova elidida)

```lean
theorem regularRightGraphMap_preserves_weight_graph  (t : ℝ) :
    Set.MapsTo (regularRightGraphMap  t) (scalarWeightTomitaGraph )
      (scalarWeightTomitaGraph ) := …
```

**theorem** `F1Fecho.CanonicalFockRightTomita.regularRightGraphMap_preserves_closed_graph` (proof elided · prova elidida)

```lean
theorem regularRightGraphMap_preserves_closed_graph  (t : ℝ) :
    Set.MapsTo (regularRightGraphMap  t) (closure (F1Fecho.RegularScalarTomitaGraph.scalarTomitaGraph weightContext))
      (closure (F1Fecho.RegularScalarTomitaGraph.scalarTomitaGraph weightContext)) := …
```

**theorem** `F1Fecho.CanonicalFockRightTomita.scalarRegularRight_mem_closedTomitaDomain` (proof elided · prova elidida)

```lean
theorem scalarRegularRight_mem_closedTomitaDomain  (t : ℝ)
    (x : closedTomitaDomain) :
    regularRightGNS  t (x : GNSHilbert) ∈ closedTomitaDomain := …
```

**def** `F1Fecho.CanonicalFockRightTomita.scalarRegularRightClosedTomitaInput`

```lean
def scalarRegularRightClosedTomitaInput  (t : ℝ)
    (x : closedTomitaDomain) : closedTomitaDomain :=
  ⟨regularRightGNS  t (x : GNSHilbert),scalarRegularRight_mem_closedTomitaDomain  t x⟩
```

**theorem** `F1Fecho.CanonicalFockRightTomita.scalarClosedTomita_regular_right_intertwines` (proof elided · prova elidida)

> The actual closed S intertwines right multiplication by lambda_t with
> left multiplication by lambda_t*. The identity holds on its full domain.

```lean
theorem scalarClosedTomita_regular_right_intertwines  (t : ℝ)
    (x : closedTomitaDomain) :
    closedTomita (scalarRegularRightClosedTomitaInput  t x) =
      scalarGNSRepresentation  (star (regularRightCoreElement  t)) (closedTomita x) := …
```

### `TGLExt.F1Fecho394.CanonicalFockSpectralGNSR6` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockSpectralGNSR6.lean)

> Inclusion of the entire actual dual-weight GNS completion into the
> concrete normalized-Fourier coefficient image. No surjectivity or modular
> identification is assumed.

**theorem** `F1Fecho.CanonicalFockSpectralGNS.fockFlow_vacuum` (proof elided · prova elidida)

```lean
theorem fockFlow_vacuum (t : ℝ) : fockFlow.U t vacuum=vacuum := …
```

**theorem** `F1Fecho.CanonicalFockSpectralGNS.rightRegularization_orbit` (proof elided · prova elidida)

```lean
theorem rightRegularization_orbit (A : scalarWeightLeftIdeal) (h : ℝ) (hh : 0<h) :
    dualOrbitRepresentation A.val.val
      (spectralCode ((h⁻¹ : ℝ) • coefficient h vacuum)) =
      scalarWeightOrbit (scalarWeightRightRegularization A h) := …
```

**theorem** `F1Fecho.CanonicalFockSpectralGNS.rightRegularization_in_range` (proof elided · prova elidida)

```lean
theorem rightRegularization_in_range (A : scalarWeightLeftIdeal) (h : ℝ) (hh : 0<h) :
    scalarWeightOrbit (scalarWeightRightRegularization A h) ∈
      Set.range (spectralCode (H:=F)) := …
```

**theorem** `F1Fecho.CanonicalFockSpectralGNS.weightOrbit_in_range` (proof elided · prova elidida)

```lean
theorem weightOrbit_in_range (A : scalarWeightLeftIdeal) :
    scalarWeightOrbit A ∈ Set.range (spectralCode (H:=F)) := …
```

**theorem** `F1Fecho.CanonicalFockSpectralGNS.GNS_subset_spectralCode` (proof elided · prova elidida)

```lean
theorem GNS_subset_spectralCode :
    (GNSSubspace : Set (RegularHilbert (RegularHilbert F))) ⊆ Set.range (spectralCode (H:=F)) := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightCompletionR5` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightCompletionR5.lean)

**theorem** `F1Fecho.CanonicalFockWeightCompletion.scalarWeightOrbit_rightRegularization_tendsto` (proof elided · prova elidida)

> The original uniformly finite ideal approximates every n_ν vector in the
> actual scalar GNS norm, not just in the strong operator topology.

```lean
theorem scalarWeightOrbit_rightRegularization_tendsto 
    (A : scalarWeightLeftIdeal ) :
    Tendsto (fun h : ℝ => F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit (scalarWeightRightRegularization A h))
      (𝓝[≠] 0) (𝓝 (F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit A)) := …
```

**theorem** `F1Fecho.CanonicalFockWeightCompletion.scalarWeightOrbit_mem_original_GNS` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_mem_original_GNS  (A : scalarWeightLeftIdeal ) :
    F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit A ∈ GNSSubspace := …
```

**theorem** `F1Fecho.CanonicalFockWeightCompletion.scalarWeight_completion_eq` (proof elided · prova elidida)

```lean
theorem scalarWeight_completion_eq  :
    (F1Fecho.CanonicalFockWeightOrbit.scalarWeightLinear ).range.topologicalClosure = GNSSubspace := …
```

**def** `F1Fecho.CanonicalFockWeightCompletion.scalarWeightGNSEmbedding`

```lean
def scalarWeightGNSEmbedding  : scalarWeightLeftIdeal →ₗ[ℂ] GNSHilbert :=
  (F1Fecho.CanonicalFockWeightOrbit.scalarWeightLinear ).codRestrict (GNSSubspace) (scalarWeightOrbit_mem_original_GNS )
```

**theorem** `F1Fecho.CanonicalFockWeightCompletion.scalarWeightGNSEmbedding_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_uniform  (A : finiteLeftIdeal) :
    scalarWeightGNSEmbedding (Submodule.inclusion (finiteDualLeftIdeal_le_scalarWeight ) A) =
      GNSEmbedding A := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightDomainR1` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightDomainR1.lean)

**def** `F1Fecho.CanonicalFockWeightDomain.HasFiniteScalarSquare`

> Finiteness of the scalar weight, without a uniform bound on every vector.

```lean
def HasFiniteScalarSquare 
    (A : RegularHilbert F →L[ℂ] RegularHilbert F) : Prop :=
  dualQuadraticIntegral (star A * A) regularFockVacuum < ⊤
```

**theorem** `F1Fecho.CanonicalFockWeightDomain.HasFiniteScalarSquare.zero` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.zero  :
    HasFiniteScalarSquare 0 := …
```

**theorem** `F1Fecho.CanonicalFockWeightDomain.HasFiniteScalarSquare.left_mul` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.left_mul 
    (B A : RegularHilbert F →L[ℂ] RegularHilbert F)
    (hA : HasFiniteScalarSquare A) : HasFiniteScalarSquare (B*A) := …
```

**theorem** `F1Fecho.CanonicalFockWeightDomain.HasFiniteScalarSquare.add` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.add 
    (A B : RegularHilbert F →L[ℂ] RegularHilbert F)
    (hA : HasFiniteScalarSquare A) (hB : HasFiniteScalarSquare B) :
    HasFiniteScalarSquare (A+B) := …
```

**theorem** `F1Fecho.CanonicalFockWeightDomain.HasFiniteScalarSquare.smul` (proof elided · prova elidida)

```lean
theorem HasFiniteScalarSquare.smul  (c : ℂ)
    (A : RegularHilbert F →L[ℂ] RegularHilbert F)
    (hA : HasFiniteScalarSquare A) : HasFiniteScalarSquare (c • A) := …
```

**def** `F1Fecho.CanonicalFockWeightDomain.scalarWeightLeftIdeal`

> The actual n_ν domain inside the same regular core.

```lean
def scalarWeightLeftIdeal  :
    Submodule ℂ (core).toStarSubalgebra where
  carrier := {A | HasFiniteScalarSquare A.val}
  zero_mem' := HasFiniteScalarSquare.zero 
  add_mem' := fun hA hB => HasFiniteScalarSquare.add _ _ hA hB
  smul_mem' := fun c _ hA => HasFiniteScalarSquare.smul c _ hA
```

**theorem** `F1Fecho.CanonicalFockWeightDomain.finiteDualLeftIdeal_le_scalarWeight` (proof elided · prova elidida)

```lean
theorem finiteDualLeftIdeal_le_scalarWeight  :
    finiteLeftIdeal ≤ scalarWeightLeftIdeal := …
```

**theorem** `F1Fecho.CanonicalFockWeightDomain.scalarWeightLeftIdeal_left_mul` (proof elided · prova elidida)

```lean
theorem scalarWeightLeftIdeal_left_mul 
    (B A : (core).toStarSubalgebra) (hA : A ∈ scalarWeightLeftIdeal ) :
    B*A ∈ scalarWeightLeftIdeal := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightInvarianceR4` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightInvarianceR4.lean)

> The constructed Fock dual weight is invariant under the actual regular
> boost conjugation. Invariance alone does NOT identify this candidate flow as
> the modular group of the weight; no KMS premise is silently introduced.

**theorem** `F1Fecho.CanonicalFockWeightInvariance.regular_conjugation_eq_fibre` (proof elided · prova elidida)

```lean
theorem regular_conjugation_eq_fibre (t : ℝ)
    (A : RegularHilbert F →L[ℂ] RegularHilbert F) (hA : A ∈ core) :
    star (regularUnitary t) * A * regularUnitary t =
      star (fibre (F1Fecho.RegularCovariantCore.boostCLM fockFlow t)) * A *
      fibre (F1Fecho.RegularCovariantCore.boostCLM fockFlow t) := …
```

**theorem** `F1Fecho.CanonicalFockWeightInvariance.fibre_boost_fixes_regularVacuum` (proof elided · prova elidida)

```lean
theorem fibre_boost_fixes_regularVacuum (t : ℝ) :
    fibre (F1Fecho.RegularCovariantCore.boostCLM fockFlow t) regularFockVacuum = regularFockVacuum := …
```

**def** `F1Fecho.CanonicalFockWeightInvariance.regularConjugate`

```lean
def regularConjugate (A : PositiveInput) (t : ℝ) : PositiveInput :=
  ⟨star (regularUnitary t) * A.val * regularUnitary t,
    core.mul_mem (core.mul_mem
      (core.toStarSubalgebra.star_mem' (regular_mem t)) A.property.1) (regular_mem t),
    star_left_conjugate_nonneg A.property.2 _⟩
```

**theorem** `F1Fecho.CanonicalFockWeightInvariance.weight_regular_invariant` (proof elided · prova elidida)

```lean
theorem weight_regular_invariant (A : PositiveInput) (t : ℝ) :
    weight (regularConjugate A t) = weight A := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightOrbitR3` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightOrbitR3.lean)

> Full n_nu orbit of the concrete Fock weight, extending the uniformly finite
> ideal without changing the original weight. No traciality is asserted.

**theorem** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit_memLp` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_memLp (A : RegularHilbert F →L[ℂ] RegularHilbert F)
    (hA : HasFiniteScalarSquare A) : MemLp (fun s : ℝ => dualAmbient s A regularFockVacuum) 2 := …
```

**abbrev** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit`

```lean
abbrev scalarWeightOrbit : scalarWeightLeftIdeal → RegularHilbert (RegularHilbert F) :=
  F1Fecho.RegularScalarWeightOrbit.scalarWeightOrbit weightContext
```

**theorem** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_norm_sq (A : scalarWeightLeftIdeal) :
    ENNReal.ofReal (‖scalarWeightOrbit A‖^2) = dualQuadraticIntegral (star A.val.val*A.val.val) regularFockVacuum := …
```

**theorem** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit_norm_sq_real` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_norm_sq_real (A : scalarWeightLeftIdeal) :
    ‖scalarWeightOrbit A‖^2 = dualHaarFactor * ∫ s : ℝ, ‖dualAmbient s A.val.val regularFockVacuum‖^2 := …
```

**theorem** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit_ae` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_ae (A : scalarWeightLeftIdeal) :
    (scalarWeightOrbit A : ℝ → RegularHilbert F) =ᵐ[volume]
      fun s => (Real.sqrt dualHaarFactor : ℝ) • dualAmbient s A.val.val regularFockVacuum := …
```

**abbrev** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightLinear`

```lean
abbrev scalarWeightLinear : scalarWeightLeftIdeal →ₗ[ℂ] RegularHilbert (RegularHilbert F) :=
  F1Fecho.RegularScalarWeightOrbit.scalarWeightLinear weightContext
```

**theorem** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit_zero_iff` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_zero_iff (A : scalarWeightLeftIdeal) : scalarWeightOrbit A=0 ↔ A=0 := …
```

**theorem** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightLinear_injective` (proof elided · prova elidida)

```lean
theorem scalarWeightLinear_injective : Function.Injective scalarWeightLinear := …
```

**theorem** `F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_uniform (A : finiteLeftIdeal) :
    scalarWeightOrbit (Submodule.inclusion finiteDualLeftIdeal_le_scalarWeight A) = scalarGNSOrbit A := …
```

