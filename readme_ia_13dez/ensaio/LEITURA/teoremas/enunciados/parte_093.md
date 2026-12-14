<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 93 of 138 · parte 93 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_092.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_094.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.CanonicalFockWeightPolarR9` · v406 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightPolarR9.lean)

> Actual polar decomposition on the SAME dual-weight GNS.
> The root is the positive root of the independently constructed S-adjoint-S
> resolvent; transport of the full graphs proves S=J root with equal domains.
> No polar identity, traciality, or scaled trace is supplied as a hypothesis.

**instance** `(instance)`

```lean
local instance : CompleteSpace GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPositiveRoot`

```lean
abbrev scalarTomitaPositiveRoot :=
  resolventSquareRoot (H := GNSHilbert) CanonicalFockWeightModularOperator.scalarTomitaResolvent scalarTomitaResolvent_nonneg scalarTomitaResolvent_injective
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.root_coefficient_graph_iff` (proof elided · prova elidida)

```lean
theorem root_coefficient_graph_iff (x y : RegularHilbert F) :
    (coefficientUnitary x,coefficientUnitary y) ∈ scalarTomitaPositiveRoot.graph ↔
      (x,y) ∈ coefficientRoot.graph := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.polar_graph` (proof elided · prova elidida)

```lean
theorem polar_graph (x y : GNSHilbert) (hxy : (x,y) ∈ scalarTomitaPositiveRoot.graph) :
    (x,scalarTomitaPolarFactor y) ∈ ClosedTomitaSquareGraph.graph actualClosedInput := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaRootDomain_le_closed` (proof elided · prova elidida)

```lean
theorem scalarTomitaRootDomain_le_closed : scalarTomitaPositiveRoot.domain ≤ closedTomitaDomain := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolarFactor_root` (proof elided · prova elidida)

```lean
theorem scalarTomitaPolarFactor_root (x : scalarTomitaPositiveRoot.domain) :
    scalarTomitaPolarFactor (scalarTomitaPositiveRoot x) =
      closedTomita (Submodule.inclusion scalarTomitaRootDomain_le_closed x) := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarClosedTomitaDomain_le_root` (proof elided · prova elidida)

```lean
theorem scalarClosedTomitaDomain_le_root : closedTomitaDomain ≤ scalarTomitaPositiveRoot.domain := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaRootDomain_eq_closed` (proof elided · prova elidida)

```lean
theorem scalarTomitaRootDomain_eq_closed : scalarTomitaPositiveRoot.domain=closedTomitaDomain := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPositiveRoot_selfadjoint` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_selfadjoint : IsSelfAdjoint scalarTomitaPositiveRoot := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPositiveRoot_dense` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_dense : Dense (scalarTomitaPositiveRoot.domain:Set GNSHilbert) := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPositiveRoot_zero_only` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_zero_only (x:scalarTomitaPositiveRoot.domain)
    (hz:scalarTomitaPositiveRoot x=0) : (x:GNSHilbert)=0 := …
```

**theorem** `F1Fecho.CanonicalFockWeightPolar.scalarTomitaPositiveRoot_denseRange` (proof elided · prova elidida)

```lean
theorem scalarTomitaPositiveRoot_denseRange : DenseRange scalarTomitaPositiveRoot.toFun := …
```

### `TGLExt.F1Fecho394.CanonicalFockWeightSandwichR5` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockWeightSandwichR5.lean)

> Actual full-weight GNS action and simultaneous sandwich approximation,
> reusing V350's proof on the same regular Fock algebra and scalar weight.

**def** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightLeftProduct`

```lean
def scalarWeightLeftProduct 
    (B : core.toStarSubalgebra) (A : scalarWeightLeftIdeal) :
    scalarWeightLeftIdeal :=
  ⟨B * A.val,scalarWeightLeftIdeal_left_mul B A.val A.property⟩
```

**theorem** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightOrbit_left_intertwines` (proof elided · prova elidida)

```lean
theorem scalarWeightOrbit_left_intertwines 
    (B : core.toStarSubalgebra) (A : scalarWeightLeftIdeal) :
    dualOrbitRepresentation B.val (F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit A) =
      F1Fecho.CanonicalFockWeightOrbit.scalarWeightOrbit (scalarWeightLeftProduct B A) := …
```

**theorem** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightGNSAction_intertwines` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSAction_intertwines 
    (B : core.toStarSubalgebra) (A : scalarWeightLeftIdeal) :
    scalarGNSRepresentation B (scalarWeightGNSEmbedding A) =
      scalarWeightGNSEmbedding (scalarWeightLeftProduct B A) := …
```

**theorem** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightGNSEmbedding_norm_sq` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_norm_sq  (A : scalarWeightLeftIdeal) :
    ENNReal.ofReal (‖scalarWeightGNSEmbedding A‖^2) =
      dualQuadraticIntegral (star A.val.val*A.val.val) (regularFockVacuum) := …
```

**theorem** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightGNSEmbedding_injective` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_injective  :
    Function.Injective (scalarWeightGNSEmbedding) := …
```

**theorem** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightGNSEmbedding_denseRange` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_denseRange  :
    DenseRange (scalarWeightGNSEmbedding) := …
```

**def** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightSandwich`

```lean
def scalarWeightSandwich  (A : scalarWeightLeftIdeal) (h : ℝ) :
    scalarWeightLeftIdeal :=
  scalarWeightLeftProduct
    ⟨star (F1Fecho.RegularCoreAverage.regularAverage fockFlow h),
      core.toStarSubalgebra.star_mem' (F1Fecho.RegularCoreAverage.regularAverage_mem fockFlow M h)⟩
    (scalarWeightRightRegularization A h)
```

**theorem** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightSandwich_val` (proof elided · prova elidida)

```lean
theorem scalarWeightSandwich_val  (A : scalarWeightLeftIdeal) (h : ℝ) :
    (scalarWeightSandwich A h).val = F1Fecho.RegularFiniteStarCore.regularSandwich fockFlow M A.val h := …
```

**theorem** `F1Fecho.CanonicalFockWeightSandwich.scalarWeightGNSEmbedding_sandwich_tendsto` (proof elided · prova elidida)

> The sandwich converges in the actual scalar GNS norm. The adjoint limit
> uses the established contraction lemma, not continuity of star in SOT.

```lean
theorem scalarWeightGNSEmbedding_sandwich_tendsto 
    (A : scalarWeightLeftIdeal) :
    Tendsto (fun h : ℝ => scalarWeightGNSEmbedding (scalarWeightSandwich A h))
      (𝓝[≠] 0) (𝓝 (scalarWeightGNSEmbedding A)) := …
```

### `TGLExt.F1Fecho394.CanonicalFullTGLWitnessR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFullTGLWitnessR1.lean)

> Candidata da gerencia c1 (02/11/2026): a TESTEMUNHA CANONICA PLENA como termo. Nome provisorio; o nome e do operador.
>
> `TGL/ModularRealization.lean` anuncia desde a v24, em comentario, «def canonicalFullTGLWitness : FullTGLWitness := ... -- TERMO
> (nao construido)»; o `um.py` le a chave `witness_layers.canonical_full_witness_term_constructed` pela presenca de
> `TGL.ModularRealization.canonicalFullTGLWitness` no `axiom_report`. Com o certificado de Fock fisico habitado pela bancada
> (`physicalFockCertificate`, F1.FECHO 16/10/2026, recompilado no sandbox em 02/11/2026), o termo e a montagem de duas pecas
> que o kernel ja tem: a rede da luz `lightNet C` e a sua realizacao modular `lightRealization C`
> (`TheImportedSecondQuantization.lean`). `FullTGLWitness := Σ W : TGLSpecificAQFTWitness, TGLModularRealization W`.
>
> O que NAO e afirmado: nada da natureza; nenhuma confirmacao; o gate nao se move; as ressalvas da ratificacao R10 (K(O) ≠ ⊥ so
> na cunha; «nucleo II_∞» como [KNOWN]; traco ENNReal ciclico, nao linear) valem aqui por heranca.

**def** `TGL.ModularRealization.canonicalFullTGLWitness`

> a testemunha canonica plena: a rede da luz sobre o certificado de Fock fisico, com a sua realizacao modular.

```lean
noncomputable def canonicalFullTGLWitness : FullTGLWitness :=
  ⟨lightNet physicalFockCertificate, lightRealization physicalFockCertificate⟩
```

**theorem** `TGL.ModularRealization.canonical_full_witness_inhabited` (proof elided · prova elidida)

> o tipo-Sigma esta habitado pelo termo canonico (nao so pelo regular da torre, `regularFullWitness`).

```lean
theorem canonical_full_witness_inhabited : Nonempty FullTGLWitness := …
```

**theorem** `TGL.ModularRealization.canonicalFullTGLWitness_fst` (proof elided · prova elidida)

> a primeira componente e a rede da luz fisica: o nome e a leitura, o conteudo e a definicao (rfl).

```lean
theorem canonicalFullTGLWitness_fst : canonicalFullTGLWitness.1 = lightNet physicalFockCertificate := …
```

### `TGLExt.F1Fecho394.CanonicalOneParticleBWR2` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalOneParticleBWR2.lean)

> Existing canonical one-particle Tomita square: its actual CFC powers equal B0(-2*pi*t).
> This theorem is on H1. No second-quantization interchange is assumed or asserted.

**def** `F1Fecho.OneParticleBW.R`

```lean
def R : H1→L[ℂ]H1 := pull (VectorWedgePowers.R rootParameter)
```

**lemma** `F1Fecho.OneParticleBW.R_eq` (proof elided · prova elidida)

```lean
lemma R_eq : R=WA rootParameter*WA rootParameter := …
```

**lemma** `F1Fecho.OneParticleBW.complement_eq` (proof elided · prova elidida)

```lean
lemma complement_eq : 1-R=WB rootParameter*WB rootParameter := …
```

**lemma** `F1Fecho.OneParticleBW.R_nonneg` (proof elided · prova elidida)

```lean
lemma R_nonneg : 0≤R := …
```

**lemma** `F1Fecho.OneParticleBW.R_le_one` (proof elided · prova elidida)

```lean
lemma R_le_one : R≤1 := …
```

**lemma** `F1Fecho.OneParticleBW.R_injective` (proof elided · prova elidida)

```lean
lemma R_injective : Function.Injective R := …
```

**lemma** `F1Fecho.OneParticleBW.R_complement_injective` (proof elided · prova elidida)

```lean
lemma R_complement_injective : Function.Injective (1-R : H1→L[ℂ]H1) := …
```

**theorem** `F1Fecho.OneParticleBW.square_eq` (proof elided · prova elidida)

```lean
theorem square_eq : partialOperatorSquare TW=resolventGraphOperator R R_injective := …
```

**theorem** `F1Fecho.OneParticleBW.R_is_actual` (proof elided · prova elidida)

```lean
theorem R_is_actual : R=selfadjointSquareResolvent TW TW_selfadjoint := …
```

**def** `F1Fecho.OneParticleBW.modularFlow`

```lean
def modularFlow : ℝ→H1≃ₗᵢ[ℂ]H1 :=
  resolventImaginaryPower R R_nonneg R_le_one R_injective R_complement_injective
```

**theorem** `F1Fecho.OneParticleBW.modularFlow_eq_boost` (proof elided · prova elidida)

```lean
theorem modularFlow_eq_boost (t : ℝ) (f : H1) : modularFlow t f=B0 (-(2*Real.pi*t)) f := …
```

### `TGLExt.F1Fecho394.CanonicalSectionCriterionR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalSectionCriterionR2.lean)

> A sectionwise integral identity implies membership in the previously
> constructed canonical standard subspace, on the original H1. Section L1 and
> the actual boundary identity are explicit inputs, to be discharged by the
> regulated physical Maxwell coefficient.

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ Fib := InnerProductSpace.complexToReal
```

**theorem** `F1Fecho.CanonicalSectionCriterion.Jcandidate_section_ae` (proof elided · prova elidida)

```lean
theorem Jcandidate_section_ae (f : H1) :
    ∀ᵐ q ∂(volume : Measure Transverse),
      (fun r : ℝ => toRapidity (Jcandidate f) (q,r)) =ᵐ[volume]
        fun r => fiberSwappedJ (toRapidity f (-q,r)) := …
```

**theorem** `F1Fecho.CanonicalSectionCriterion.mem_KWR_of_section_balance` (proof elided · prova elidida)

```lean
theorem mem_KWR_of_section_balance (f : H1)
    (hL1 : ∀ᵐ q ∂(volume : Measure Transverse),
      Integrable (fun r : ℝ => toRapidity f (q,r)))
    (hb : ∀ᵐ q ∂(volume : Measure Transverse), ∀ p : ℝ,
      (Real.exp (2*Real.pi^2*p):ℂ) • 𝓕 (fun r : ℝ => toRapidity f (q,r)) p =
        fiberSwappedJ (𝓕 (fun r : ℝ => toRapidity f (-q,r)) (-p))) :
    f ∈ KWR.toClosedSubmodule := …
```

### `TGLExt.F1Fecho394.CanonicalWedgeUniquenessR5` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalWedgeUniquenessR5.lean)

> A closed real subspace of the canonical wedge is the whole wedge if its
> complex span is dense and it is boost invariant. The bounded regularizers and
> their Tomita images are constructed here from the already proved Gaussian
> average. Physical localization must still supply density and boost invariance.
> Ordinary complex density is never substituted for a graph-core argument.

**instance** `(instance)`

```lean
local instance : Module ℝ (H1→L[ℂ]H1) := Module.restrictScalars ℝ ℂ _
```

**abbrev** `F1Fecho.CanonicalWedgeUniqueness.gaussian`

```lean
abbrev gaussian (n:ℕ) : H1→L[ℂ]H1 :=
  average OneParticleBW.R OneParticleBW.R_nonneg OneParticleBW.R_le_one
    OneParticleBW.R_injective OneParticleBW.R_complement_injective (scale n)
```

**theorem** `F1Fecho.CanonicalWedgeUniqueness.factor_exists` (proof elided · prova elidida)

```lean
theorem factor_exists (n:ℕ) : ∃ F:H1→L[ℂ]H1,
    spectral OneParticleBW.R ((scale n)^2/4)=OneParticleBW.R*F := …
```

**def** `F1Fecho.CanonicalWedgeUniqueness.factor`

> A witness of the explicitly constructed CFC factor; no factor is assumed.

```lean
def factor (n:ℕ) : H1→L[ℂ]H1 := (factor_exists n).choose
```

**def** `F1Fecho.CanonicalWedgeUniqueness.rootImage`

```lean
def rootImage (n:ℕ) : H1→L[ℂ]H1 :=
  WB rootParameter * WA rootParameter * factor n
```

**def** `F1Fecho.CanonicalWedgeUniqueness.tomitaImage`

```lean
def tomitaImage (n:ℕ) : H1→SL[starRingEnd ℂ]H1 :=
  Jcandidate.toContinuousLinearEquiv.toContinuousLinearMap.comp (rootImage n)
```

**theorem** `F1Fecho.CanonicalWedgeUniqueness.gaussian_factor` (proof elided · prova elidida)

```lean
theorem gaussian_factor (n:ℕ) : gaussian n=OneParticleBW.R*factor n := …
```

**theorem** `F1Fecho.CanonicalWedgeUniqueness.gaussian_root_graph` (proof elided · prova elidida)

```lean
theorem gaussian_root_graph (n:ℕ) (x:H1) :
    (gaussian n x,rootImage n x)∈TW.graph := …
```

**theorem** `F1Fecho.CanonicalWedgeUniqueness.gaussian_mem_of_boost_invariant` (proof elided · prova elidida)

```lean
theorem gaussian_mem_of_boost_invariant
    (M:Submodule ℝ H1) (hM:IsClosed (M:Set H1))
    (hboost:∀s x,x∈M→B0 s x∈M) (n:ℕ) (x:H1) (hx:x∈M) :
    gaussian n x∈M := …
```

**theorem** `F1Fecho.CanonicalWedgeUniqueness.tomitaImage_eq_on_KWR` (proof elided · prova elidida)

```lean
theorem tomitaImage_eq_on_KWR (n:ℕ) (x:H1)
    (hx:x∈KWR.toClosedSubmodule) : tomitaImage n x=gaussian n x := …
```

**theorem** `F1Fecho.CanonicalWedgeUniqueness.eq_KWR_of_dense_and_boost_invariant` (proof elided · prova elidida)

```lean
theorem eq_KWR_of_dense_and_boost_invariant
    (M:Submodule ℝ H1) (hM:IsClosed (M:Set H1))
    (hMK:M≤KWR.toClosedSubmodule.toSubmodule)
    (hd:(Submodule.span ℂ (M:Set H1)).topologicalClosure=⊤)
    (hboost:∀s x,x∈M→B0 s x∈M) : M=KWR.toClosedSubmodule.toSubmodule := …
```

### `TGLExt.F1Fecho394.CartesianMaxwellBivectorR6` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CartesianMaxwellBivectorR6.lean)

> Globally measurable Cartesian representatives of the same regular-chart
> bivectors. At the exceptional transverse axis the representative is zero.
> The entire bivector is bounded by the shell energy, despite the 1/rho screen.

**def** `F1Fecho.MaxwellGlobal.transverseRatio`

```lean
def transverseRatio (y : MomentumCoordinates) (i : Fin 2) : ℝ := y.1 i/transverseMass 0 y.1
```

**def** `F1Fecho.MaxwellGlobal.cartesianStrength`

```lean
def cartesianStrength (y : MomentumCoordinates) (j : Fin 2) : Matrix (Fin 4) (Fin 4) ℝ :=
  let r:=transverseMass 0 y.1
  let a:=transverseRatio y 0
  let b:=transverseRatio y 1
  let l:=y.2
  let e:=shellEnergy y
  ![!![0,r,-a*l,-b*l; -r,0,-a*e,-b*e; a*l,a*e,0,0; b*l,b*e,0,0],
    !![0,0,-b*e,a*e; 0,0,-b*l,a*l; b*e,b*l,0,r; -a*e,-a*l,-r,0]] j
```

**theorem** `F1Fecho.MaxwellGlobal.transverse_abs_le` (proof elided · prova elidida)

```lean
theorem transverse_abs_le (y : MomentumCoordinates) (i : Fin 2) :
    |y.1 i|≤transverseMass 0 y.1 := …
```

**theorem** `F1Fecho.MaxwellGlobal.transverseRatio_bound` (proof elided · prova elidida)

```lean
theorem transverseRatio_bound (y : MomentumCoordinates) (i : Fin 2) : |transverseRatio y i|≤1 := …
```

**theorem** `F1Fecho.MaxwellGlobal.transverse_le_energy` (proof elided · prova elidida)

```lean
theorem transverse_le_energy (y : MomentumCoordinates) : transverseMass 0 y.1≤ shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellGlobal.ratio_mul_energy_bound` (proof elided · prova elidida)

```lean
theorem ratio_mul_energy_bound (y : MomentumCoordinates) (i : Fin 2) :
    |transverseRatio y i*shellEnergy y|≤ shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellGlobal.ratio_mul_longitudinal_bound` (proof elided · prova elidida)

```lean
theorem ratio_mul_longitudinal_bound (y : MomentumCoordinates) (i : Fin 2) :
    |transverseRatio y i*y.2|≤ shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellGlobal.cartesianStrength_bound` (proof elided · prova elidida)

```lean
theorem cartesianStrength_bound (y : MomentumCoordinates) (j : Fin 2) (μ ν : Fin 4) :
    |cartesianStrength y j μ ν|≤ shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellGlobal.cartesianStrength_measurable` (proof elided · prova elidida)

```lean
theorem cartesianStrength_measurable (j : Fin 2) (μ ν : Fin 4) :
    Measurable (fun y => cartesianStrength y j μ ν) := …
```

### `TGLExt.F1Fecho394.CartesianMaxwellChartR3` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CartesianMaxwellChartR3.lean)

> The global Cartesian representative is the same O16 p-wedge-screen
> bivector on the regular chart. Its axis convention changes only a null set.

**theorem** `F1Fecho.MaxwellGlobal.cartesianStrength_chart` (proof elided · prova elidida)

```lean
theorem cartesianStrength_chart (y : MomentumCoordinates) (hy : y.1≠0)
    (j : Fin 2) (μ ν : Fin 4) :
    cartesianStrength (rapidityChart 0 y) j μ ν=
      realStrength (shellMomentum 0 (rapidityChart 0 y)) (screen y j) μ ν := …
```

**theorem** `F1Fecho.MaxwellGlobal.cartesianStrength_inverse_chart` (proof elided · prova elidida)

```lean
theorem cartesianStrength_inverse_chart (y : MomentumCoordinates) (hy : y.1≠0)
    (j : Fin 2) (μ ν : Fin 4) :
    cartesianStrength y j μ ν=
      realStrength (shellMomentum 0 y) (screen (inverseRapidityChart 0 y) j) μ ν := …
```

### `TGLExt.F1Fecho394.CircularConjugationR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CircularConjugationR1.lean)

> The fixed circular coordinate change carries real-screen conjugation to
> the already constructed helicity-swapping conjugation, on the same fiber.

**theorem** `F1Fecho.OrbitalScreen.circularFiber_apply` (proof elided · prova elidida)

```lean
theorem circularFiber_apply (v : Fiber) :
    circularFiber v=matrixFiberOperator circularMatrix v := …
```

**theorem** `F1Fecho.OrbitalScreen.circularFiber_conjugation` (proof elided · prova elidida)

```lean
theorem circularFiber_conjugation (v : Fiber) :
    fiberJ (circularFiber v)=circularFiber (fiberSwappedJ v) := …
```

**theorem** `F1Fecho.OrbitalScreen.circularFiber_symm_conjugation` (proof elided · prova elidida)

```lean
theorem circularFiber_symm_conjugation (v : Fiber) :
    circularFiber.symm (fiberJ v)=fiberSwappedJ (circularFiber.symm v) := …
```

### `TGLExt.F1Fecho394.ClosedGraphRegularizationR3` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ClosedGraphRegularizationR3.lean)

> Closed real graphs are preserved by integrable real group averages.
> A graph equality criterion requires actual regularizers with range in the
> smaller domain and strong convergence, rather than mere involutivity.

**theorem** `F1Fecho.ClosedGraphRegularization.integral_mem` (proof elided · prova elidida)

```lean
theorem integral_mem (G:Submodule ℝ E) (hG:IsClosed (G:Set E))
    (f:ℝ→E) (hf:Integrable f volume) (hm:∀ᵐ t:ℝ ∂volume,f t∈G) :
    (∫ t:ℝ,f t)∈G := …
```

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ H := InnerProductSpace.complexToReal
```

**theorem** `F1Fecho.ClosedGraphRegularization.weighted_orbit_integrable` (proof elided · prova elidida)

```lean
theorem weighted_orbit_integrable (U:ℝ→H≃ₗᵢ[ℂ]H)
    (hc:∀x,Continuous (fun t=>U t x)) (w:ℝ→ℝ) (hw:Integrable w volume) (x:H) :
    Integrable (fun t=>w t • U t x) volume := …
```

**theorem** `F1Fecho.ClosedGraphRegularization.average_preserves_graph` (proof elided · prova elidida)

```lean
theorem average_preserves_graph (G:Submodule ℝ (WithLp 2 (H×H)))
    (hG:IsClosed (G:Set (WithLp 2 (H×H))))
    (U:ℝ→H≃ₗᵢ[ℂ]H) (hc:∀x,Continuous (fun t=>U t x))
    (hU:∀t x y,WithLp.toLp 2 (x,y)∈G→WithLp.toLp 2 (U t x,U t y)∈G)
    (w:ℝ→ℝ) (hw:Integrable w volume) (x y:H) (hxy:WithLp.toLp 2 (x,y)∈G) :
    WithLp.toLp 2 ((∫t,w t • U t x),(∫t,w t • U t y))∈G := …
```

**theorem** `F1Fecho.ClosedGraphRegularization.graph_eq_of_regularizers` (proof elided · prova elidida)

```lean
theorem graph_eq_of_regularizers (S T:Set (H×H)) (hS:IsClosed S)
    (hST:S⊆T)
    (hfun:∀x y z,(x,y)∈T→(x,z)∈T→y=z)
    (A:ℕ→H→H) (ha:∀x,Tendsto (fun n=>A n x) atTop (𝓝 x))
    (hcomm:∀n x y,(x,y)∈T→(A n x,A n y)∈T)
    (hrange:∀n x,∃y,(A n x,y)∈S) : S=T := …
```

### `TGLExt.F1Fecho394.ClosedSubmoduleRestrictionR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ClosedSubmoduleRestrictionR2.lean)

> Adjoint of the restriction to a reducing closed subspace.

**theorem** `F1Fecho.ClosedSubmoduleRestriction.adjoint_restrict` (proof elided · prova elidida)

```lean
theorem adjoint_restrict (A B : E →L[ℂ] E)
    (hA : ∀ x∈S, A x∈S) (hB : ∀ x∈S, B x∈S) (hs : star A=B) :
    (A.restrict hA).adjoint=B.restrict hB := …
```

**def** `F1Fecho.ClosedSubmoduleRestriction.endomorphismStar`

```lean
def endomorphismStar : Star (S →L[ℂ] S) := inferInstance
```

**theorem** `F1Fecho.ClosedSubmoduleRestriction.closure_range_preserved` (proof elided · prova elidida)

```lean
theorem closure_range_preserved {X : Type} [AddCommMonoid X] [Module ℂ X]
    (V : X →ₗ[ℂ] E) (A : E →L[ℂ] E)
    (h : ∀ x, A (V x) ∈ V.range.topologicalClosure) :
    ∀ y∈V.range.topologicalClosure, A y∈V.range.topologicalClosure := …
```

### `TGLExt.F1Fecho394.ClosedSubmoduleStarLawsR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ClosedSubmoduleStarLawsR1.lean)

**theorem** `F1Fecho.ClosedSubmoduleRestriction.endomorphismStar_mul` (proof elided · prova elidida)

```lean
theorem endomorphismStar_mul (A B:S→L[ℂ]S) :
    @star _ (endomorphismStar S) (A*B)=
      @star _ (endomorphismStar S) B * @star _ (endomorphismStar S) A := …
```

### `TGLExt.F1Fecho394.ClosedTomitaPolarFlipR2` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ClosedTomitaPolarFlipR2.lean)

> Generic resolvent flip of a closed dense antilinear involution. The original
> v393-embedded proof is applied to Input H, without a SiteProfile surrogate.
> The polar consequence below consumes a proved J-root factorization.

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint_swap` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_swap {y z : H}
    (h : ∀ x : scalarClosedTomitaDomain A,
      inner ℂ (scalarClosedTomita A x) y = inner ℂ z (x : H)) :
    ∀ x : scalarClosedTomitaDomain A,
      inner ℂ (scalarClosedTomita A x) z = inner ℂ y (x : H) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint_maps_domain` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_maps_domain (y : scalarTomitaAdjointDomain A) :
    scalarTomitaAdjoint A y ∈ scalarTomitaAdjointDomain A := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint_involutive` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_involutive (y : scalarTomitaAdjointDomain A) :
    scalarTomitaAdjoint A
        ⟨scalarTomitaAdjoint A y,scalarTomitaAdjoint_maps_domain A y⟩ = y := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_memDomain` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_memDomain (z : H) :
    scalarTomitaResolvent A z ∈ scalarClosedTomitaDomain A := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_flip` (proof elided · prova elidida)

> The actual resolvent is exchanged with its complement by S on D(S).
> This bounded-resolvent identity does not by itself supply the square-root flip.

```lean
theorem scalarTomitaResolvent_flip (x : scalarClosedTomitaDomain A) :
    scalarClosedTomita A ⟨scalarTomitaResolvent A (x : H),
      scalarTomitaResolvent_memDomain A (x : H)⟩ =
        scalarClosedTomita A x - scalarTomitaResolvent A (scalarClosedTomita A x) := …
```

**abbrev** `F1Fecho.ClosedTomitaOperator.positiveRoot`

```lean
abbrev positiveRoot := resolventSquareRoot (scalarTomitaResolvent A)
  (scalarTomitaResolvent_nonneg A) (scalarTomitaResolvent_injective A)
```

**theorem** `F1Fecho.ClosedTomitaOperator.positiveRoot_resolvent_graph` (proof elided · prova elidida)

```lean
theorem positiveRoot_resolvent_graph (x:(positiveRoot A).domain) :
    (scalarTomitaResolvent A (x:H),scalarTomitaResolvent A (positiveRoot A x)) ∈
      (positiveRoot A).graph := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.polar_resolvent` (proof elided · prova elidida)

```lean
theorem polar_resolvent (J:H≃ₛₗᵢ[starRingEnd ℂ]H)
    (hincl:(positiveRoot A).domain ≤ A.domain)
    (hpolar:∀x:(positiveRoot A).domain,
      J (positiveRoot A x)=A.operator (Submodule.inclusion hincl x))
    (hdense:DenseRange (positiveRoot A).toFun) (z:H) :
    J (scalarTomitaResolvent A z)=J z-scalarTomitaResolvent A (J z) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.polar_conjugate_resolvent` (proof elided · prova elidida)

```lean
theorem polar_conjugate_resolvent (J:H≃ₛₗᵢ[starRingEnd ℂ]H)
    (hincl:(positiveRoot A).domain ≤ A.domain)
    (hpolar:∀x:(positiveRoot A).domain,
      J (positiveRoot A x)=A.operator (Submodule.inclusion hincl x))
    (hdense:DenseRange (positiveRoot A).toFun) :
    antiunitaryConjugate J (scalarTomitaResolvent A)=1-scalarTomitaResolvent A := …
```

### `TGLExt.F1Fecho394.ClosedTomitaSquareGraphR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ClosedTomitaSquareGraphR1.lean)

> The pairing-defined square relation is the exact maximal-adjoint
> composition already constructed from a closed dense antilinear involution.

**def** `F1Fecho.ClosedTomitaSquareGraph.graph`

```lean
def graph : Set (H×H) := Set.range (fun x:A.domain=>((x:H),A.operator x))
```

**theorem** `F1Fecho.ClosedTomitaSquareGraph.square_graph` (proof elided · prova elidida)

```lean
theorem square_graph : antilinearSquareGraph (graph A)=((scalarTomitaSquare A).graph:Set (H×H)) := …
```

**theorem** `F1Fecho.ClosedTomitaSquareGraph.resolvent_mem` (proof elided · prova elidida)

```lean
theorem resolvent_mem (x:H) :
    (scalarTomitaResolvent A x,x-scalarTomitaResolvent A x)∈antilinearSquareGraph (graph A) := …
```

**theorem** `F1Fecho.ClosedTomitaSquareGraph.resolvent_inverse` (proof elided · prova elidida)

```lean
theorem resolvent_inverse (x y:H) (hxy:(x,y)∈antilinearSquareGraph (graph A)) :
    scalarTomitaResolvent A (x+y)=x := …
```

### `TGLExt.F1Fecho394.CoefficientBoostR1` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CoefficientBoostR1.lean)

> The coefficient boost f(a) -> B_(epsilon*a) f(a) is an actual
> L2 unitary. Strong continuity is sufficient; no norm-continuous boost is assumed.

**def** `F1Fecho.CoefficientBoost.family`

```lean
def family : TGLV350.StrongIntegral.Family (H:=H) where
  op a := boostCLM B (epsilon*a)
  continuous_apply v := (B.strong v).comp (continuous_const.mul continuous_id)
  bound := 1
  bound_nonneg := by norm_num
  norm_bound a := by
    apply ContinuousLinearMap.opNorm_le_bound _ (by norm_num : (0:ℝ)≤1)
    intro v
    change ‖B.U (epsilon*a) v‖≤1*‖v‖
    rw [(B.U (epsilon*a)).norm_map,one_mul]
```

**def** `F1Fecho.CoefficientBoost.multiplier`

```lean
def multiplier : RegularHilbert H →L[ℂ] RegularHilbert H :=
  operatorFieldLift (family B epsilon)
```

**theorem** `F1Fecho.CoefficientBoost.multiplier_ae` (proof elided · prova elidida)

```lean
theorem multiplier_ae (f : RegularHilbert H) :
    multiplier B epsilon f =ᵐ[volume] fun a => B.U (epsilon*a) (f a) := …
```

**theorem** `F1Fecho.CoefficientBoost.multiplier_norm` (proof elided · prova elidida)

```lean
theorem multiplier_norm (f : RegularHilbert H) : ‖multiplier B epsilon f‖=‖f‖ := …
```

**theorem** `F1Fecho.CoefficientBoost.multiplier_inverse` (proof elided · prova elidida)

```lean
theorem multiplier_inverse (f : RegularHilbert H) :
    multiplier B (-epsilon) (multiplier B epsilon f)=f := …
```

**def** `F1Fecho.CoefficientBoost.unitary`

```lean
def unitary : RegularHilbert H ≃ₗᵢ[ℂ] RegularHilbert H where
  toFun := multiplier B epsilon
  map_add' := (multiplier B epsilon).map_add
  map_smul' := (multiplier B epsilon).map_smul
  norm_map' := multiplier_norm B epsilon
  invFun := multiplier B (-epsilon)
  left_inv := multiplier_inverse B epsilon
  right_inv f := by simpa only [neg_neg] using multiplier_inverse B (-epsilon) f
```

**theorem** `F1Fecho.CoefficientBoost.unitary_ae` (proof elided · prova elidida)

```lean
theorem unitary_ae (f : RegularHilbert H) :
    unitary B epsilon f =ᵐ[volume] fun a => B.U (epsilon*a) (f a) := …
```

**theorem** `F1Fecho.CoefficientBoost.multiplier_commutes_fibre` (proof elided · prova elidida)

```lean
theorem multiplier_commutes_fibre (A : H→L[ℂ]H)
    (hA : ∀ a, boostCLM B a*A=A*boostCLM B a) :
    multiplier B epsilon*fibre A=fibre A*multiplier B epsilon := …
```

### `TGLExt.F1Fecho394.CoefficientConjugationR2` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CoefficientConjugationR2.lean)

> Pointwise antiunitary and argument reflection on Lebesgue L2.
> Both operations are constructed on equivalence classes, with a.e. formulas.

**def** `F1Fecho.CoefficientConjugation.liftMap`

```lean
def liftMap (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) :
    RegularHilbert H →ₛₗᵢ[starRingEnd ℂ] RegularHilbert H where
  toLinearMap := (J.toLinearIsometry.toContinuousLinearMap.compLpL 2 volume).toLinearMap
  norm_map' f := by
    rw [Lp.norm_def,Lp.norm_def]
    congr 1
    apply eLpNorm_congr_norm_ae
    filter_upwards [J.toLinearIsometry.toContinuousLinearMap.coeFn_compLpL f] with a ha
    change ‖(J.toLinearIsometry.toContinuousLinearMap.compLpL 2 volume f) a‖=‖f a‖
    rw [ha]
    exact J.norm_map (f a)
```

**theorem** `F1Fecho.CoefficientConjugation.liftMap_ae` (proof elided · prova elidida)

```lean
theorem liftMap_ae (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (f : RegularHilbert H) :
    liftMap J f =ᵐ[volume] fun a => J (f a) := …
```

**theorem** `F1Fecho.CoefficientConjugation.liftMap_inverse` (proof elided · prova elidida)

```lean
theorem liftMap_inverse (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (f : RegularHilbert H) :
    liftMap J.symm (liftMap J f)=f := …
```

**def** `F1Fecho.CoefficientConjugation.lift`

```lean
def lift (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) :
    RegularHilbert H ≃ₛₗᵢ[starRingEnd ℂ] RegularHilbert H where
  toFun := liftMap J
  map_add' := (liftMap J).map_add
  map_smul' := (liftMap J).map_smulₛₗ
  norm_map' := (liftMap J).norm_map
  invFun := liftMap J.symm
  left_inv := liftMap_inverse J
  right_inv := liftMap_inverse J.symm
```

**theorem** `F1Fecho.CoefficientConjugation.lift_ae` (proof elided · prova elidida)

```lean
theorem lift_ae (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (f : RegularHilbert H) :
    lift J f =ᵐ[volume] fun a => J (f a) := …
```

**theorem** `F1Fecho.CoefficientConjugation.lift_involutive` (proof elided · prova elidida)

```lean
theorem lift_involutive (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J) :
    Function.Involutive (lift J) := …
```

**def** `F1Fecho.CoefficientConjugation.reflectionMap`

```lean
def reflectionMap : RegularHilbert H →ₗᵢ[ℂ] RegularHilbert H :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun a : ℝ => -a) (Measure.measurePreserving_neg volume)
```

**theorem** `F1Fecho.CoefficientConjugation.reflectionMap_ae` (proof elided · prova elidida)

```lean
theorem reflectionMap_ae (f : RegularHilbert H) :
    reflectionMap f =ᵐ[volume] fun a : ℝ => f (-a) := …
```

**theorem** `F1Fecho.CoefficientConjugation.reflectionMap_involutive` (proof elided · prova elidida)

```lean
theorem reflectionMap_involutive : Function.Involutive (reflectionMap (H:=H)) := …
```

**def** `F1Fecho.CoefficientConjugation.reflection`

```lean
def reflection : RegularHilbert H ≃ₗᵢ[ℂ] RegularHilbert H where
  toFun := reflectionMap
  map_add' := reflectionMap.map_add
  map_smul' := reflectionMap.map_smul
  norm_map' := reflectionMap.norm_map
  invFun := reflectionMap
  left_inv := reflectionMap_involutive
  right_inv := reflectionMap_involutive
```

**theorem** `F1Fecho.CoefficientConjugation.reflection_fibre` (proof elided · prova elidida)

```lean
theorem reflection_fibre (A : H →L[ℂ] H) (f : RegularHilbert H) :
    reflection (fibre A f)=fibre A (reflection f) := …
```

**theorem** `F1Fecho.CoefficientConjugation.reflection_lift` (proof elided · prova elidida)

```lean
theorem reflection_lift (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (f : RegularHilbert H) :
    reflection (lift J f)=lift J (reflection f) := …
```

### `TGLExt.F1Fecho394.CoefficientFockConjugationR2` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CoefficientFockConjugationR2.lean)

> Concrete coefficient conjugation on the SAME canonical bosonic Fock.
> The boost/reflection commutation is derived on the total exponential family.
> The coefficient square and flow reuse the actual Weyl-vacuum modular data.
> No identification with the regular-weight GNS is assumed here.

**def** `F1Fecho.CoefficientFockConjugation.conjugateBoost`

```lean
def conjugateBoost (t:ℝ) : F→L[ℂ]F where
  toFun x := JF (fockFlow.U t (JF x))
  map_add' x y := by simp only [map_add]
  map_smul' c x := by
    simp only [map_smulₛₗ,map_smul,starRingEnd_apply,star_star,RingHom.id_apply]
  cont := JF.continuous.comp ((fockFlow.U t).continuous.comp JF.continuous)
```

**theorem** `F1Fecho.CoefficientFockConjugation.conjugateBoost_eq` (proof elided · prova elidida)

```lean
theorem conjugateBoost_eq (t:ℝ) :
    conjugateBoost t=(fockFlow.U t).toLinearIsometry.toContinuousLinearMap := …
```

**theorem** `F1Fecho.CoefficientFockConjugation.JF_boost` (proof elided · prova elidida)

```lean
theorem JF_boost (t:ℝ) (x:F) : JF (fockFlow.U t x)=fockFlow.U t (JF x) := …
```

**def** `F1Fecho.CoefficientFockConjugation.coefficientJ`

```lean
def coefficientJ : RegularHilbert F ≃ₛₗᵢ[starRingEnd ℂ] RegularHilbert F :=
  CoefficientTwistedConjugation.twist fockFlow JF
```

**theorem** `F1Fecho.CoefficientFockConjugation.coefficientJ_involutive` (proof elided · prova elidida)

```lean
theorem coefficientJ_involutive : Function.Involutive coefficientJ := …
```

**abbrev** `F1Fecho.CoefficientFockConjugation.coefficientRoot`

```lean
abbrev coefficientRoot := FibreModularCalculus.liftedRoot modularR modularR_nonneg modularR_injective
```

**abbrev** `F1Fecho.CoefficientFockConjugation.coefficientS`

```lean
abbrev coefficientS := CoefficientTomitaSquare.coefficientS modularR modularR_nonneg modularR_injective fockFlow JF
```

**theorem** `F1Fecho.CoefficientFockConjugation.coefficient_square` (proof elided · prova elidida)

```lean
theorem coefficient_square :
    ORDEM016.D6.antilinearSquareGraph (CoefficientTomitaSquare.graph coefficientRoot coefficientJ)=
      (resolventGraphOperator (fibre modularR)
        (FibreModularCalculus.fibre_operator_injective modularR modularR_injective)).graph := …
```

**theorem** `F1Fecho.CoefficientFockConjugation.coefficient_modular_flow` (proof elided · prova elidida)

```lean
theorem coefficient_modular_flow (t:ℝ) (f:RegularHilbert F) :
    FibreModularCalculus.liftedFlow modularR modularR_nonneg modularR_le_one
      modularR_injective modularR_complement_injective t f=
      fibre ((fockFlow.U t).toLinearIsometry.toContinuousLinearMap) f := …
```

### `TGLExt.F1Fecho394.CoefficientFockPointwiseR1` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CoefficientFockPointwiseR1.lean)

> Exact AE graph of the coefficient Tomita on the SAME Fock.
> This identifies its full L2 domain with the fibrewise Weyl-vacuum Tomita graph.
> It does not assume or assert the weight-GNS identification.

**theorem** `F1Fecho.CoefficientFockPointwise.generic_graph_iff` (proof elided · prova elidida)

```lean
theorem generic_graph_iff {H:Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (T:H→ₗ.[ℂ]H)
    (J:H≃ₛₗᵢ[starRingEnd ℂ]H) (hJ:Function.Involutive J) (x y:H) :
    (x,y)∈CoefficientTomitaSquare.graph T J ↔ (x,J y)∈T.graph := …
```

**theorem** `F1Fecho.CoefficientFockPointwise.base_root_eq` (proof elided · prova elidida)

```lean
theorem base_root_eq : resolventSquareRoot modularR modularR_nonneg modularR_injective=
    canonicalLift := …
```

**theorem** `F1Fecho.CoefficientFockPointwise.actual_graph_iff` (proof elided · prova elidida)

```lean
theorem actual_graph_iff (x y:F) : (x,y)∈actualGraph ↔ (x,JF y)∈canonicalLift.graph := …
```

**theorem** `F1Fecho.CoefficientFockPointwise.coefficient_graph_ae_direct` (proof elided · prova elidida)

```lean
theorem coefficient_graph_ae_direct (f g:RegularHilbert F) :
    (f,g)∈CoefficientTomitaSquare.graph coefficientRoot coefficientJ ↔
      ∀ᵐ a:ℝ ∂volume,(f a,fockFlow.U a (g (-a)))∈actualGraph := …
```

**theorem** `F1Fecho.CoefficientFockPointwise.coefficient_graph_ae` (proof elided · prova elidida)

```lean
theorem coefficient_graph_ae (f g:RegularHilbert F) :
    (f,g)∈CoefficientTomitaSquare.graph coefficientRoot coefficientJ ↔
      ∀ᵐ a:ℝ ∂volume,(f (-a),fockFlow.U (-a) (g a))∈actualGraph := …
```

### `TGLExt.F1Fecho394.CoefficientGraphCoreR3` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CoefficientGraphCoreR3.lean)

> Interval vectors in a dense base Tomita graph are a coefficient graph core.
> The target closed real graph is arbitrary. This proves a genuine graph-norm
> core implication; it does not assert that a GNS graph has those generators.

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ H := InnerProductSpace.complexToReal
```

**theorem** `F1Fecho.CoefficientGraphCore.interval_lift` (proof elided · prova elidida)

```lean
theorem interval_lift {E F:Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [CompleteSpace E] [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    (A:E→L[ℝ]F) (a b:ℝ) (v:E) :
    A.compLpL 2 (volume:Measure ℝ) (intervalVector a b v)=intervalVector a b (A v) := …
```

**theorem** `F1Fecho.CoefficientGraphCore.decode_interval` (proof elided · prova elidida)

```lean
theorem decode_interval (B:UnitaryFlow H) (a b:ℝ) (v:PairH H) :
    decode B (intervalVector a b v)=
      (intervalVector a b (WithLp.ofLp v).1,
       CoefficientConjugation.reflection
        (CoefficientBoost.multiplier B (-1) (intervalVector a b (WithLp.ofLp v).2))) := …
```

**theorem** `F1Fecho.CoefficientGraphCore.coefficient_mem_of_dense_intervals` (proof elided · prova elidida)

```lean
theorem coefficient_mem_of_dense_intervals
    (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1) (hi:Function.Injective R)
    (B:UnitaryFlow H) (J:H≃ₛₗᵢ[starRingEnd ℂ]H) (hJ:Function.Involutive J)
    (hBJ:∀a x,J (B.U a x)=B.U a (J x))
    (D:Set (PairH H))
    (hD:closure D=(RealTomitaGraph.graph (resolventSquareRoot R hR hi) J:Set (PairH H)))
    (N:Submodule ℝ (RegularHilbert H×RegularHilbert H))
    (hN:IsClosed (N:Set (RegularHilbert H×RegularHilbert H)))
    (hI:∀a b v,v∈D→decode B (intervalVector a b v)∈N)
    (f g:RegularHilbert H)
    (hfg:(f,g)∈CoefficientTomitaSquare.graph (FibreModularCalculus.liftedRoot R hR hi)
        (CoefficientTwistedConjugation.twist B J)) : (f,g)∈N := …
```

### `TGLExt.F1Fecho394.CoefficientPointwiseR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CoefficientPointwiseR1.lean)

> Domain-exact coefficient graph for a general base resolvent. This avoids
> unfolding the nested concrete Fock construction during the AE argument.

**theorem** `F1Fecho.CoefficientPointwise.graph_iff` (proof elided · prova elidida)

```lean
theorem graph_iff (T:H→ₗ.[ℂ]H) (J:H≃ₛₗᵢ[starRingEnd ℂ]H)
    (hJ:Function.Involutive J) (x y:H) :
    (x,y)∈CoefficientTomitaSquare.graph T J ↔ (x,J y)∈T.graph := …
```

**theorem** `F1Fecho.CoefficientPointwise.graph_ae_direct` (proof elided · prova elidida)

```lean
theorem graph_ae_direct (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1) (hi:Function.Injective R)
    (B:UnitaryFlow H) (J:H≃ₛₗᵢ[starRingEnd ℂ]H) (hJ:Function.Involutive J)
    (hBJ:∀a x,J (B.U a x)=B.U a (J x)) (f g:RegularHilbert H) :
    (f,g)∈CoefficientTomitaSquare.graph (FibreModularCalculus.liftedRoot R hR hi)
        (CoefficientTwistedConjugation.twist B J) ↔
      ∀ᵐ a:ℝ ∂volume,(f a,B.U a (g (-a)))∈
        CoefficientTomitaSquare.graph (resolventSquareRoot R hR hi) J := …
```

**theorem** `F1Fecho.CoefficientPointwise.graph_ae` (proof elided · prova elidida)

```lean
theorem graph_ae (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1) (hi:Function.Injective R)
    (B:UnitaryFlow H) (J:H≃ₛₗᵢ[starRingEnd ℂ]H) (hJ:Function.Involutive J)
    (hBJ:∀a x,J (B.U a x)=B.U a (J x)) (f g:RegularHilbert H) :
    (f,g)∈CoefficientTomitaSquare.graph (FibreModularCalculus.liftedRoot R hR hi)
        (CoefficientTwistedConjugation.twist B J) ↔
      ∀ᵐ a:ℝ ∂volume,(f (-a),B.U (-a) (g a))∈
        CoefficientTomitaSquare.graph (resolventSquareRoot R hR hi) J := …
```

### `TGLExt.F1Fecho394.CoefficientTomitaSquareR2` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CoefficientTomitaSquareR2.lean)

> Exact maximal-adjoint square of the coefficient operator.
> The coefficient Hilbert space is concrete Lebesgue L2. Identification with
> the actual weight GNS map and the pointwise base Tomita remain separate.

**def** `F1Fecho.CoefficientTomitaSquare.graph`

```lean
def graph (T : H→ₗ.[ℂ]H) (J : H≃ₛₗᵢ[starRingEnd ℂ]H) : Set (H×H) :=
  Set.range (fun x:T.domain => ((x:H),genericTomita T J x))
```

**theorem** `F1Fecho.CoefficientTomitaSquare.square_graph` (proof elided · prova elidida)

```lean
theorem square_graph (T : H→ₗ.[ℂ]H) (hT : IsSelfAdjoint T)
    (J : H≃ₛₗᵢ[starRingEnd ℂ]H) (hJ : Function.Involutive J) :
    antilinearSquareGraph (graph T J)=(partialOperatorSquare T).graph := …
```

**def** `F1Fecho.CoefficientTomitaSquare.coefficientS`

```lean
def coefficientS (R : H→L[ℂ]H) (hR : 0≤R) (hi : Function.Injective R)
    (B : UnitaryFlow H) (J : H≃ₛₗᵢ[starRingEnd ℂ]H) :
    RegularHilbert H→ₛₗ.[starRingEnd ℂ]RegularHilbert H :=
  genericTomita (liftedRoot R hR hi) (twist B J)
```

**theorem** `F1Fecho.CoefficientTomitaSquare.coefficient_square_graph` (proof elided · prova elidida)

```lean
theorem coefficient_square_graph (R : H→L[ℂ]H) (hR : 0≤R) (h1 : R≤1)
    (hi : Function.Injective R) (B : UnitaryFlow H) (J : H≃ₛₗᵢ[starRingEnd ℂ]H)
    (hJ : Function.Involutive J) (hBJ : ∀ a x, J (B.U a x)=B.U a (J x)) :
    antilinearSquareGraph (graph (liftedRoot R hR hi) (twist B J))=
      (resolventGraphOperator (fibre R) (fibre_operator_injective R hi)).graph := …
```

### `TGLExt.F1Fecho394.CoefficientTwistedConjugationR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CoefficientTwistedConjugationR1.lean)

> The antiunitary f(a) -> B_a J f(-a). Its involution is proved from
> the named base conjugation/flow relations, not asserted as a new field.

**def** `F1Fecho.CoefficientTwistedConjugation.twist`

```lean
def twist : RegularHilbert H≃ₛₗᵢ[starRingEnd ℂ]RegularHilbert H :=
  (reflection.trans (lift J)).trans (CoefficientBoost.unitary B 1)
```

**theorem** `F1Fecho.CoefficientTwistedConjugation.twist_ae` (proof elided · prova elidida)

```lean
theorem twist_ae (f : RegularHilbert H) :
    twist B J f =ᵐ[volume] fun a : ℝ => B.U a (J (f (-a))) := …
```

**theorem** `F1Fecho.CoefficientTwistedConjugation.twist_involutive` (proof elided · prova elidida)

```lean
theorem twist_involutive (hJ : Function.Involutive J)
    (hBJ : ∀ a x, J (B.U a x)=B.U a (J x)) : Function.Involutive (twist B J) := …
```

**theorem** `F1Fecho.CoefficientTwistedConjugation.twist_fibre` (proof elided · prova elidida)

```lean
theorem twist_fibre (A C : H→L[ℂ]H)
    (hJC : ∀ x, J (A x)=C (J x))
    (hBC : ∀ a x, B.U a (C x)=C (B.U a x)) (f : RegularHilbert H) :
    twist B J (fibre A f)=fibre C (twist B J f) := …
```

### `TGLExt.F1Fecho394.CompactPairCoverR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CompactPairCoverR1.lean)

> Finite rectangular localization for two compact sets. For each member of
> the first cover the second compact set has its own finite cover. No single
> pair of wedges for arbitrary sets is asserted.

**theorem** `F1Fecho.CompactPairCover.finite_rectangular_cover` (proof elided · prova elidida)

```lean
theorem finite_rectangular_cover (K L : Set X) (hK : IsCompact K) (hL : IsCompact L)
    (R : Set X → Set X → Prop)
    (hmono : ∀ U U' V, U' ⊆ U → R U V → R U' V)
    (hloc : ∀ (x : K) (y : L), ∃ U V : Set X,
      IsOpen U ∧ IsOpen V ∧ x.val ∈ U ∧ y.val ∈ V ∧ R U V) :
    ∃ s : Finset K, ∃ t : K → Finset L, ∃ U : K → Set X, ∃ V : K → L → Set X,
      K ⊆ ⋃ x ∈ s, U x ∧
      ∀ x ∈ s, IsOpen (U x) ∧ L ⊆ ⋃ y ∈ t x, V x y ∧
        ∀ y ∈ t x, IsOpen (V x y) ∧ R (U x) (V x y) := …
```

### `TGLExt.F1Fecho394.CompactSchwartzPartitionR3` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CompactSchwartzPartitionR3.lean)

> A compact Schwartz test splits into finitely many smooth compact tests
> subordinate to an open cover. Each piece keeps the original support as well.
> This supplies support decomposition, not causal commutation.

**abbrev** `F1Fecho.CompactSchwartzPartition.E`

```lean
abbrev E := EuclideanSpace ℝ (Fin 4)
```

**theorem** `F1Fecho.CompactSchwartzPartition.finite_partition` (proof elided · prova elidida)

```lean
theorem finite_partition (f : SchwartzMap E F) (hf : HasCompactSupport (f : E → F))
    (U : ι → Set E) (ho : ∀ i, IsOpen (U i))
    (hcover : tsupport (f : E → F) ⊆ ⋃ i, U i) :
    ∃ parts : ι → SchwartzMap E F, (∑ i, parts i) = f ∧
      ∀ i, HasCompactSupport (parts i : E → F) ∧
        (support (parts i : E → F) ⊆ U i ∩ support (f : E → F)) ∧
        ∀ x, ∃ r : ℝ, parts i x = r • f x := …
```

### `TGLExt.F1Fecho394.ComplexHalfConjugationR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ComplexHalfConjugationR1.lean)

**theorem** `F1Fecho.ComplexNormalization.half_conj` (proof elided · prova elidida)

```lean
 theorem half_conj : conj (1/2:ℂ)=(1/2:ℂ) := …
```

### `TGLExt.F1Fecho394.ContourFourierBalanceR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ContourFourierBalanceR2.lean)

> Fourier balance follows from the linear contour domain, independently
> of the particular coefficient used to establish membership.

**theorem** `F1Fecho.WedgeLaplace.contour_integral_balance` (proof elided · prova elidida)

```lean
theorem contour_integral_balance (b p : ℝ) (F : ℂ → ℂ)
    (hF : F ∈ contourSpace b p) :
    (Real.exp (2*Real.pi^2*p):ℂ)*
      (∫ x : ℝ, exp (-2*(Real.pi:ℂ)*I*(p:ℂ)*(x:ℂ))*regularizedReal b 0 F x) =
      ∫ x : ℝ, exp (-2*(Real.pi:ℂ)*I*(p:ℂ)*(x:ℂ))*regularizedLower b 0 F x := …
```

**theorem** `F1Fecho.WedgeLaplace.contour_fourier_balance` (proof elided · prova elidida)

```lean
theorem contour_fourier_balance (b p : ℝ) (F : ℂ → ℂ)
    (hF : F ∈ contourSpace b p) :
    (Real.exp (2*Real.pi^2*p):ℂ)*𝓕 (regularizedReal b 0 F) p =
      𝓕 (regularizedLower b 0 F) p := …
```

### `TGLExt.F1Fecho394.CovariantTensorPullbackR3` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CovariantTensorPullbackR3.lean)

> Covariant test tensors transform by A-transpose T A. Their contraction
> with p wedge epsilon therefore transports both contravariant vectors by A.
> This finite algebra supplies the tensor part of the physical test action.

**def** `F1Fecho.CovariantTensor.pullLinear`

```lean
def pullLinear (A:Matrix (Fin 4) (Fin 4) ℂ) : TensorValue→ₗ[ℂ]TensorValue where
  toFun T := A.transpose*(Matrix.of T)*A
  map_add' T U := by
    change A.transpose*(Matrix.of T+Matrix.of U)*A=_
    simp only [Matrix.mul_add,Matrix.add_mul]
    rfl
  map_smul' c T := by
    change A.transpose*(c • Matrix.of T)*A=c • (A.transpose*Matrix.of T*A)
    simp only [Matrix.mul_smul,Matrix.smul_mul]
```

**def** `F1Fecho.CovariantTensor.pull`

```lean
def pull (A:Matrix (Fin 4) (Fin 4) ℂ) : TensorValue→L[ℂ]TensorValue :=
  (pullLinear A).toContinuousLinearMap
```

**def** `F1Fecho.CovariantTensor.contraction`

```lean
def contraction (p e:Fin 4→ℂ) (T:TensorValue) : ℂ :=
  dotProduct p ((Matrix.of T).mulVec e)-dotProduct e ((Matrix.of T).mulVec p)
```

**theorem** `F1Fecho.CovariantTensor.contraction_eq_sum` (proof elided · prova elidida)

```lean
theorem contraction_eq_sum (p e:Fin 4→ℂ) (T:TensorValue) :
    contraction p e T=∑μ,∑ν,(p μ*e ν-p ν*e μ)*T μ ν := …
```

**theorem** `F1Fecho.CovariantTensor.contraction_pull` (proof elided · prova elidida)

```lean
theorem contraction_pull (A:Matrix (Fin 4) (Fin 4) ℂ)
    (p e:Fin 4→ℂ) (T:TensorValue) :
    contraction p e (pull A T)=contraction (A.mulVec p) (A.mulVec e) T := …
```

**theorem** `F1Fecho.CovariantTensor.real_contraction_eq_sum` (proof elided · prova elidida)

```lean
theorem real_contraction_eq_sum (p e:Fin 4→ℝ) (T:TensorValue) :
    contraction (realLift p) (realLift e) T=
      ∑μ,∑ν,(realStrength p e μ ν:ℂ)*T μ ν := …
```

**theorem** `F1Fecho.CovariantTensor.pull_real` (proof elided · prova elidida)

```lean
theorem pull_real (A:Matrix (Fin 4) (Fin 4) ℝ) (T:TensorValue)
    (hT:∀μ ν,(T μ ν).im=0) : ∀μ ν,(pull (A.map Complex.ofReal) T μ ν).im=0 := …
```

### `TGLExt.F1Fecho394.DominatedWithinIntegralR3` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/DominatedWithinIntegralR3.lean)

> Differentiation under a Bochner integral along a closed parameter set.
> This is the within-set counterpart of the mathlib dominated Lipschitz lemma;
> all integrability, derivative, and domination hypotheses remain explicit.

**theorem** `F1Fecho.DominatedWithin.integral_hasDerivWithinAt` (proof elided · prova elidida)

```lean
theorem integral_hasDerivWithinAt
    (hF : ∀ w ∈ s, Integrable (F w) μ) (hz : z ∈ s)
    (hD : Integrable D μ) (hB : Integrable B μ)
    (hBn : ∀ᵐ x ∂μ, 0 ≤ B x)
    (hLip : ∀ᵐ x ∂μ, ∀ w ∈ s, ‖F w x-F z x‖ ≤ B x*‖w-z‖)
    (hd : ∀ᵐ x ∂μ, HasDerivWithinAt (fun w => F w x) (D x) s z) :
    HasDerivWithinAt (fun w => ∫ x, F w x ∂μ) (∫ x, D x ∂μ) s z := …
```

### `TGLExt.F1Fecho394.FibreModularCalculusR2` · v406 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FibreModularCalculusR2.lean)

> Lebesgue L2 amplification of the actual resolvent calculus.
> This module constructs the positive root and spectral flow on coefficients.
> Identification with the weight-GNS Tomita operator is a separate obligation.

**theorem** `F1Fecho.FibreModularCalculus.fibre_operator_injective` (proof elided · prova elidida)

```lean
theorem fibre_operator_injective (A : H →L[ℂ] H) (hA : Function.Injective A) :
    Function.Injective (fibre A) := …
```

**def** `F1Fecho.FibreModularCalculus.fibreLinear`

```lean
def fibreLinear : (H →L[ℂ] H) →L[ℂ] (RegularHilbert H →L[ℂ] RegularHilbert H) :=
  (fibreRepresentation (H:=H)).toLinearMap.mkContinuous 1 (by
    intro A
    change ‖fibre A‖≤1*‖A‖
    simpa only [one_mul] using fibre_norm_le A)
```

**theorem** `F1Fecho.FibreModularCalculus.fibre_continuous` (proof elided · prova elidida)

```lean
theorem fibre_continuous : Continuous (fibreRepresentation (H:=H)) := …
```

**theorem** `F1Fecho.FibreModularCalculus.fibre_cfc` (proof elided · prova elidida)

```lean
theorem fibre_cfc (A : H →L[ℂ] H) (hA : IsSelfAdjoint A)
    (f : ℂ → ℂ) (hf : Continuous f) :
    fibre (cfc f A)=cfc f (fibre A) := …
```

**theorem** `F1Fecho.FibreModularCalculus.fibre_damping` (proof elided · prova elidida)

```lean
theorem fibre_damping (R : H →L[ℂ] H) :
    fibre (resolventDampingOperator R)=resolventDampingOperator (fibre R) := …
```

**theorem** `F1Fecho.FibreModularCalculus.fibre_phase` (proof elided · prova elidida)

```lean
theorem fibre_phase (R : H →L[ℂ] H) (hR : 0≤R) (t : ℝ) :
    fibre (resolventPhaseOperator R t)=resolventPhaseOperator (fibre R) t := …
```

**theorem** `F1Fecho.FibreModularCalculus.lifted_le_one` (proof elided · prova elidida)

```lean
theorem lifted_le_one : fibre R≤1 := …
```

**theorem** `F1Fecho.FibreModularCalculus.lifted_complement_injective` (proof elided · prova elidida)

```lean
theorem lifted_complement_injective : Function.Injective (1-fibre R:RegularHilbert H→L[ℂ]RegularHilbert H) := …
```

**def** `F1Fecho.FibreModularCalculus.liftedRoot`

```lean
def liftedRoot : RegularHilbert H →ₗ.[ℂ] RegularHilbert H :=
  resolventSquareRoot (fibre R) (fibre_nonneg hR) (fibre_operator_injective R hi)
```

**theorem** `F1Fecho.FibreModularCalculus.liftedRoot_selfadjoint` (proof elided · prova elidida)

```lean
theorem liftedRoot_selfadjoint : IsSelfAdjoint (liftedRoot R hR hi) := …
```

**theorem** `F1Fecho.FibreModularCalculus.liftedRoot_square` (proof elided · prova elidida)

```lean
theorem liftedRoot_square :
    partialOperatorSquare (liftedRoot R hR hi)=
      resolventGraphOperator (fibre R) (fibre_operator_injective R hi) := …
```

**def** `F1Fecho.FibreModularCalculus.liftedFlow`

```lean
def liftedFlow (t : ℝ) : RegularHilbert H ≃ₗᵢ[ℂ] RegularHilbert H :=
  resolventImaginaryPower (fibre R) (fibre_nonneg hR) (lifted_le_one R h1)
    (fibre_operator_injective R hi) (lifted_complement_injective R hj) t
```

**theorem** `F1Fecho.FibreModularCalculus.liftedFlow_eq_fibre` (proof elided · prova elidida)

```lean
theorem liftedFlow_eq_fibre (t : ℝ) (f : RegularHilbert H) :
    liftedFlow R hR h1 hi hj t f =
      fibre ((resolventImaginaryPower R hR h1 hi hj t).toLinearIsometry.toContinuousLinearMap) f := …
```

### `TGLExt.F1Fecho394.FibreRootGraphR3` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FibreRootGraphR3.lean)

> Exact bounded regularized graph cores for the coefficient positive root.

**theorem** `F1Fecho.FibreRootGraph.sqrt_damping_product` (proof elided · prova elidida)

```lean
theorem sqrt_damping_product (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1) :
    CFC.sqrt (resolventDampingOperator R)=CFC.sqrt R*CFC.sqrt (1-R) := …
```

**theorem** `F1Fecho.FibreRootGraph.root_regularized_graph` (proof elided · prova elidida)

```lean
theorem root_regularized_graph (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (hi:Function.Injective R) (x:H) :
    (R x,CFC.sqrt (resolventDampingOperator R) x)∈(resolventSquareRoot R hR hi).graph := …
```

**instance** `F1Fecho.FibreRootGraph.operatorRealModule`

```lean
local instance operatorRealModule : Module ℝ (RegularHilbert H →L[ℂ] RegularHilbert H) :=
  Module.restrictScalars ℝ ℂ (RegularHilbert H →L[ℂ] RegularHilbert H)
```

**theorem** `F1Fecho.FibreRootGraph.fibre_sqrt` (proof elided · prova elidida)

```lean
theorem fibre_sqrt (R:H→L[ℂ]H) (hR:0≤R) :
    (fibre (H:=H) (CFC.sqrt R) : RegularHilbert H→L[ℂ]RegularHilbert H)=
      CFC.sqrt (fibre (H:=H) R : RegularHilbert H→L[ℂ]RegularHilbert H) := …
```

**theorem** `F1Fecho.FibreRootGraph.coefficient_root_regularized` (proof elided · prova elidida)

```lean
theorem coefficient_root_regularized (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (hi:Function.Injective R) (f:RegularHilbert H) :
    (fibre R f,fibre (CFC.sqrt (resolventDampingOperator R)) f)∈
      (FibreModularCalculus.liftedRoot R hR hi).graph := …
```

### `TGLExt.F1Fecho394.FibreRootPointwiseR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FibreRootPointwiseR1.lean)

> Domain-exact lifting of a closed positive graph to Lebesgue L2.
> Both coefficient functions are required to belong to L2; no domain is assumed.

**instance** `F1Fecho.FibreRootPointwise.operatorRealModule`

```lean
local instance operatorRealModule : Module ℝ (RegularHilbert H →L[ℂ] RegularHilbert H) :=
  Module.restrictScalars ℝ ℂ (RegularHilbert H →L[ℂ] RegularHilbert H)
```

**theorem** `F1Fecho.FibreRootPointwise.fibre_complement` (proof elided · prova elidida)

```lean
theorem fibre_complement (R:H→L[ℂ]H) : fibre (1-R)=1-fibre R := …
```

**theorem** `F1Fecho.FibreRootPointwise.root_graph_ae` (proof elided · prova elidida)

```lean
theorem root_graph_ae (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (hi:Function.Injective R) (f g:RegularHilbert H) :
    (f,g)∈(liftedRoot R hR hi).graph ↔
      ∀ᵐ a:ℝ ∂volume,(f a,g a)∈(resolventSquareRoot R hR hi).graph := …
```

### `TGLExt.F1Fecho394.FourierConjugation` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FourierConjugation.lean)

**abbrev** `F1Rede.FourierConjugation.LH`

```lean
abbrev LH (H : Type) [NormedAddCommGroup H] := Lp H 2 (volume : Measure ℝ)
```

**def** `F1Rede.FourierConjugation.realMap`

> The same antiunitary, viewed as a real continuous linear map for Schwartz postcomposition.

```lean
def realMap : H →L[ℝ] H where
  toFun := jc
  map_add' := jc.map_add
  map_smul' := by
    intro r x
    change jc ((r : ℂ) • x) = (r : ℂ) • jc x
    rw [map_smulₛₗ]
    simp
  cont := jc.continuous
```

**def** `F1Rede.FourierConjugation.pointwise`

```lean
def pointwise : LH H →SL[starRingEnd ℂ] LH H :=
  jc.toContinuousLinearEquiv.toContinuousLinearMap.compLpL 2 volume
```

**theorem** `F1Rede.FourierConjugation.pointwise_ae` (proof elided · prova elidida)

```lean
theorem pointwise_ae (f : LH H) : pointwise jc f =ᵐ[volume] fun r => jc (f r) := …
```

**theorem** `F1Rede.FourierConjugation.pointwise_schwartz` (proof elided · prova elidida)

```lean
theorem pointwise_schwartz (f : 𝓢(ℝ,H)) :
    pointwise jc (f.toLp 2) = (f.postcompCLM (realMap jc)).toLp 2 := …
```

**theorem** `F1Rede.FourierConjugation.fourier_integral` (proof elided · prova elidida)

> Fourier of a value antiunitary is the value antiunitary of Fourier at reflected frequency.

```lean
theorem fourier_integral (f : ℝ → H) (hf : Integrable f) (ξ : ℝ) :
    𝓕 (fun r => jc (f r)) ξ = jc (𝓕 f (-ξ)) := …
```

**theorem** `F1Rede.FourierConjugation.fourier_pointwise_schwartz` (proof elided · prova elidida)

```lean
theorem fourier_pointwise_schwartz (hJ : Function.Involutive jc) (f : 𝓢(ℝ,H)) :
    𝓕 (pointwise jc (f.toLp 2)) = SpectralConjugation.J jc hJ (𝓕 (f.toLp 2)) := …
```

**theorem** `F1Rede.FourierConjugation.fourier_pointwise` (proof elided · prova elidida)

> Exact L² identity, extended from the dense Schwartz subspace; no pointwise Fourier assumption.

```lean
theorem fourier_pointwise (hJ : Function.Involutive jc) (f : LH H) :
    Lp.fourierTransformₗᵢ ℝ H (pointwise jc f) =
      SpectralConjugation.J jc hJ (Lp.fourierTransformₗᵢ ℝ H f) := …
```

### `TGLExt.F1Fecho394.FourierFubiniR3` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FourierFubiniR3.lean)

> The Fourier transform in the real coordinate commutes with the actual
> L2 Fubini interchange. Equality is proved first on a total rank-one family
> and then by continuity, rather than assumed from a pointwise integral.

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ E := InnerProductSpace.complexToReal
```

**def** `F1Fecho.FourierFubini.outerFourier`

```lean
def outerFourier : Lp (Lp E 2 μ) 2 (volume : Measure ℝ) →L[ℂ]
    Lp (Lp E 2 μ) 2 (volume : Measure ℝ) :=
  (Lp.fourierTransformₗᵢ ℝ (Lp E 2 μ)).toLinearIsometry.toContinuousLinearMap
```

**def** `F1Fecho.FourierFubini.fiberFourier`

```lean
def fiberFourier : Lp (Lp E 2 (volume : Measure ℝ)) 2 μ →L[ℂ]
    Lp (Lp E 2 (volume : Measure ℝ)) 2 μ :=
  (Lp.fourierTransformₗᵢ ℝ E).toLinearIsometry.toContinuousLinearMap.compLpL 2 μ
```

**theorem** `F1Fecho.FourierFubini.fourier_pointwise` (proof elided · prova elidida)

```lean
theorem fourier_pointwise (a : Lp ℂ 2 (volume : Measure ℝ)) (e : E) :
    Lp.fourierTransformₗᵢ ℝ E (pointwise volume (a,e))=
      pointwise volume (Lp.fourierTransformₗᵢ ℝ ℂ a,e) := …
```

**theorem** `F1Fecho.FourierFubini.transpose_fourier_rank_one` (proof elided · prova elidida)

```lean
theorem transpose_fourier_rank_one (a : Lp ℂ 2 (volume : Measure ℝ)) (e : Lp E 2 μ) :
    transpose μ volume (outerFourier μ (pointwise volume (a,e)))=
      fiberFourier μ (transpose μ volume (pointwise volume (a,e))) := …
```

**theorem** `F1Fecho.FourierFubini.transpose_fourier` (proof elided · prova elidida)

```lean
theorem transpose_fourier (f : Lp (Lp E 2 μ) 2 (volume : Measure ℝ)) :
    transpose μ volume (outerFourier μ f)=fiberFourier μ (transpose μ volume f) := …
```

### `TGLExt.F1Fecho394.FourierLpPostcompR1` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FourierLpPostcompR1.lean)

> Naturality of the actual Hilbert-valued L2 Fourier equivalence under a
> bounded complex-linear map. Proved on Schwartz functions and extended by
> density, without assuming a pointwise Fourier representative for arbitrary L2.

**abbrev** `F1Fecho.FourierNaturality.LH`

```lean
abbrev LH (H : Type) [NormedAddCommGroup H] := Lp H 2 (volume : Measure ℝ)
```

**theorem** `F1Fecho.FourierNaturality.postcomp_toLp` (proof elided · prova elidida)

```lean
theorem postcomp_toLp (L : H →L[ℂ] G) (f : 𝓢(ℝ,H)) :
    L.compLp (f.toLp 2)=(SchwartzMap.postcompCLM L f).toLp 2 := …
```

**theorem** `F1Fecho.FourierNaturality.fourier_integral_postcomp` (proof elided · prova elidida)

```lean
theorem fourier_integral_postcomp (L : H →L[ℂ] G) (f : ℝ → H)
    (hf : Integrable f) (p : ℝ) :
    𝓕 (fun r => L (f r)) p=L (𝓕 f p) := …
```

**theorem** `F1Fecho.FourierNaturality.fourier_schwartz_postcomp` (proof elided · prova elidida)

```lean
theorem fourier_schwartz_postcomp (L : H →L[ℂ] G) (f : 𝓢(ℝ,H)) :
    𝓕 (SchwartzMap.postcompCLM L f)=SchwartzMap.postcompCLM L (𝓕 f) := …
```

**theorem** `F1Fecho.FourierNaturality.fourier_compLp` (proof elided · prova elidida)

```lean
theorem fourier_compLp (L : H →L[ℂ] G) (f : LH H) :
    Lp.fourierTransformₗᵢ ℝ G (L.compLp f)=
      L.compLp (Lp.fourierTransformₗᵢ ℝ H f) := …
```

### `TGLExt.F1Fecho394.FubiniTransposeR2` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FubiniTransposeR2.lean)

> Actual interchange of vector L2 variables, using the established Fubini
> isometry and the measure-preserving swap. Rank-one formulas are proved on
> representatives and will support Fourier interchange by density.

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ E := InnerProductSpace.complexToReal
```

**def** `F1Fecho.FubiniTranspose.flip`

```lean
def flip : Lp E 2 (μ.prod ν) →ₗᵢ[ℂ] Lp E 2 (ν.prod μ) :=
  Lp.compMeasurePreservingₗᵢ ℂ Prod.swap Measure.measurePreserving_swap
```

**theorem** `F1Fecho.FubiniTranspose.flip_ae` (proof elided · prova elidida)

```lean
theorem flip_ae (f : Lp E 2 (μ.prod ν)) :
    flip μ ν f =ᵐ[ν.prod μ] fun p => f (p.2,p.1) := …
```

**def** `F1Fecho.FubiniTranspose.transpose`

```lean
def transpose : Lp (Lp E 2 μ) 2 ν →ₗᵢ[ℂ] Lp (Lp E 2 ν) 2 μ :=
  (F1Rede.fubiniL2Equiv (𝕜:=ℂ) (μ:=ν) (ν:=μ)).toLinearIsometry.comp
    ((flip μ ν).comp
      (F1Rede.fubiniL2Equiv (𝕜:=ℂ) (μ:=μ) (ν:=ν)).symm.toLinearIsometry)
```

**theorem** `F1Fecho.FubiniTranspose.transpose_fubini_ae` (proof elided · prova elidida)

```lean
theorem transpose_fubini_ae (f : Lp E 2 (μ.prod ν)) :
    ∀ᵐ x ∂μ, (transpose μ ν (F1Rede.fubiniL2Equiv (𝕜:=ℂ) f) x : Y → E)
      =ᵐ[ν] fun y => f (x,y) := …
```

**theorem** `F1Fecho.FubiniTranspose.product_memLp` (proof elided · prova elidida)

```lean
theorem product_memLp (a : Lp ℂ 2 ν) (e : Lp E 2 μ) :
    MemLp (fun p : X × Y => a p.2 • e p.1) 2 (μ.prod ν) := …
```

**def** `F1Fecho.FubiniTranspose.product`

```lean
def product (a : Lp ℂ 2 ν) (e : Lp E 2 μ) : Lp E 2 (μ.prod ν) :=
  (product_memLp μ ν a e).toLp (fun p => a p.2 • e p.1)
```

**theorem** `F1Fecho.FubiniTranspose.product_ae` (proof elided · prova elidida)

```lean
theorem product_ae (a : Lp ℂ 2 ν) (e : Lp E 2 μ) :
    product μ ν a e =ᵐ[μ.prod ν] fun p => a p.2 • e p.1 := …
```

**theorem** `F1Fecho.FubiniTranspose.fubini_product` (proof elided · prova elidida)

```lean
theorem fubini_product (a : Lp ℂ 2 ν) (e : Lp E 2 μ) :
    F1Rede.fubiniL2Equiv (𝕜:=ℂ) (product μ ν a e)=TensorL2.pointwise ν (a,e) := …
```

**theorem** `F1Fecho.FubiniTranspose.transpose_rank_one_ae` (proof elided · prova elidida)

```lean
theorem transpose_rank_one_ae (a : Lp ℂ 2 ν) (e : Lp E 2 μ) :
    transpose μ ν (TensorL2.pointwise ν (a,e)) =ᵐ[μ]
      fun x => TensorL2.pointwise ν (a,e x) := …
```

### `TGLExt.F1Fecho394.GaussianL2RemovalR4` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GaussianL2RemovalR4.lean)

> The actual lower-strip Gaussian regulator tends strongly to identity on
> the same vector L2 space. No closed-subspace membership is assumed here.

**def** `F1Fecho.GaussianL2Removal.width`

```lean
def width (n : ℕ) : ℝ := 1/((n:ℝ)+1)
```

**theorem** `F1Fecho.GaussianL2Removal.width_pos` (proof elided · prova elidida)

```lean
theorem width_pos (n : ℕ) : 0 < width n := …
```

**theorem** `F1Fecho.GaussianL2Removal.width_le_one` (proof elided · prova elidida)

```lean
theorem width_le_one (n : ℕ) : width n ≤ 1 := …
```

**theorem** `F1Fecho.GaussianL2Removal.width_tendsto` (proof elided · prova elidida)

```lean
theorem width_tendsto : Tendsto width atTop (𝓝 0) := …
```

**def** `F1Fecho.GaussianL2Removal.bound`

```lean
def bound : ℝ := Real.exp (Real.pi^2/4)
```

**theorem** `F1Fecho.GaussianL2Removal.bound_pos` (proof elided · prova elidida)

```lean
theorem bound_pos : 0 < bound := …
```

**theorem** `F1Fecho.GaussianL2Removal.regulator_bound` (proof elided · prova elidida)

```lean
theorem regulator_bound (n : ℕ) (r : ℝ) : ‖lowerGaussian (width n) r‖ ≤ bound := …
```

**theorem** `F1Fecho.GaussianL2Removal.regulator_continuous` (proof elided · prova elidida)

```lean
theorem regulator_continuous (n : ℕ) : Continuous (fun r : ℝ => lowerGaussian (width n) r) := …
```

**theorem** `F1Fecho.GaussianL2Removal.regulator_tendsto` (proof elided · prova elidida)

```lean
theorem regulator_tendsto (r : ℝ) :
    Tendsto (fun n => lowerGaussian (width n) r) atTop (𝓝 1) := …
```

**def** `F1Fecho.GaussianL2Removal.regularize`

```lean
def regularize (n : ℕ) : TGLV350.Regular.RegularHilbert H →L[ℂ]
    TGLV350.Regular.RegularHilbert H :=
  multiply (fun r => lowerGaussian (width n) r) (regulator_continuous n)
    bound bound_pos.le (regulator_bound n)
```

**theorem** `F1Fecho.GaussianL2Removal.regularize_ae` (proof elided · prova elidida)

```lean
theorem regularize_ae (n : ℕ) (f : TGLV350.Regular.RegularHilbert H) :
    regularize n f =ᵐ[volume] fun r => lowerGaussian (width n) r • f r := …
```

**theorem** `F1Fecho.GaussianL2Removal.regularize_tendsto` (proof elided · prova elidida)

```lean
theorem regularize_tendsto (f : TGLV350.Regular.RegularHilbert H) :
    Tendsto (fun n => regularize n f) atTop (𝓝 f) := …
```

### `TGLExt.F1Fecho394.GaussianLogScalarR4` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GaussianLogScalarR4.lean)

> Scalar Gaussian averaging and endpoint decay for the log-resolvent
> coordinate. The constants are derived from the Fourier integral.

**theorem** `F1Fecho.GaussianLogScalar.gaussian_fourier` (proof elided · prova elidida)

```lean
theorem gaussian_fourier (a:ℝ) (ha:0<a) (l:ℝ) :
    (∫t:ℝ,(Real.exp (-a*t^2):ℂ)*modularPhase t l)=
      ((Real.pi:ℂ)/a)^(1/2:ℂ)*Complex.exp (-(l:ℂ)^2/(4*a)) := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussian_linear_atTop` (proof elided · prova elidida)

```lean
theorem gaussian_linear_atTop (b:ℝ) (hb:0<b) (c:ℝ) :
    Tendsto (fun l:ℝ=>Real.exp (-b*l^2+c*l)) atTop (𝓝 0) := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussian_linear_atBot` (proof elided · prova elidida)

```lean
theorem gaussian_linear_atBot (b:ℝ) (hb:0<b) (c:ℝ) :
    Tendsto (fun l:ℝ=>Real.exp (-b*l^2+c*l)) atBot (𝓝 0) := …
```

**def** `F1Fecho.GaussianLogScalar.logCoordinate`

```lean
def logCoordinate (x:ℝ):ℝ:=Real.log ((1-x)/x)
```

**def** `F1Fecho.GaussianLogScalar.compactify`

```lean
def compactify (f:ℝ→ℝ) (x:ℝ):ℝ:=if x=0 ∨ x=1 then 0 else f (logCoordinate x)
```

**theorem** `F1Fecho.GaussianLogScalar.logCoordinate_zero` (proof elided · prova elidida)

```lean
theorem logCoordinate_zero : Tendsto logCoordinate (𝓝[≠] (0:ℝ)) atTop := …
```

**theorem** `F1Fecho.GaussianLogScalar.logCoordinate_one` (proof elided · prova elidida)

```lean
theorem logCoordinate_one : Tendsto logCoordinate (𝓝[≠] (1:ℝ)) atBot := …
```

**theorem** `F1Fecho.GaussianLogScalar.compactify_continuous` (proof elided · prova elidida)

```lean
theorem compactify_continuous (f:ℝ→ℝ) (hf:Continuous f)
    (h0:Tendsto f atTop (𝓝 0)) (h1:Tendsto f atBot (𝓝 0)) : Continuous (compactify f) := …
```

### `TGLExt.F1Fecho394.GaussianProbabilityKernelR4` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GaussianProbabilityKernelR4.lean)

> Fixed real Gaussian probability kernel and its exact angular Fourier
> transform. A later group average uses this kernel with time c*t.

**def** `F1Fecho.GaussianLogScalar.gaussianWeight`

```lean
def gaussianWeight (t:ℝ):ℝ:=(Real.sqrt Real.pi)⁻¹*Real.exp (-t^2)
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianWeight_continuous` (proof elided · prova elidida)

```lean
theorem gaussianWeight_continuous : Continuous gaussianWeight := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianWeight_integrable` (proof elided · prova elidida)

```lean
theorem gaussianWeight_integrable : Integrable gaussianWeight volume := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianWeight_nonneg` (proof elided · prova elidida)

```lean
theorem gaussianWeight_nonneg (t:ℝ) : 0≤gaussianWeight t := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianWeight_integral` (proof elided · prova elidida)

```lean
theorem gaussianWeight_integral : ∫t:ℝ,gaussianWeight t=1 := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussian_fourier_constant` (proof elided · prova elidida)

```lean
theorem gaussian_fourier_constant : ((Real.pi:ℂ)/1)^(1/2:ℂ)=(Real.sqrt Real.pi:ℂ) := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianWeight_fourier` (proof elided · prova elidida)

```lean
theorem gaussianWeight_fourier (c l:ℝ) :
    (∫t:ℝ,(gaussianWeight t:ℂ)*modularPhase (c*t) l)=
      (Real.exp (-(c*l)^2/4):ℂ) := …
```

