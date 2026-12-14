<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 91 of 138 · parte 91 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_090.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_092.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.CanonicalFockActualRightCutoffsR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualRightCutoffsR2.lean)

> Candidate specialization to the already constructed polar antiunitary.
> No right-action hypothesis is added: the regular generator membership is a
> proved consequence of the same closed Tomita operator and positive root.
> The full scaled trace and finite projection are separate obligations.

**theorem** `F1Fecho.CanonicalFockActualRightCutoffs.actualRegularResolvent_right` (proof elided · prova elidida)

```lean
theorem actualRegularResolvent_right :
    (⟨regularSpectralResolvent fockFlow, regularSpectralResolvent_mem fockFlow M⟩ :
      core.toStarSubalgebra) ∈ scalarPolarRightAlgebra scalarTomitaPolarFactor := …
```

**theorem** `F1Fecho.CanonicalFockActualRightCutoffs.actualInverseCutoff_right` (proof elided · prova elidida)

```lean
theorem actualInverseCutoff_right (ε : ℝ) (hε : 0 < ε) :
    (⟨regularInverseGeneratorCutoff fockFlow ε,
      regularInverseGeneratorCutoff_mem fockFlow M ε⟩ : core.toStarSubalgebra) ∈
        scalarPolarRightAlgebra scalarTomitaPolarFactor := …
```

**theorem** `F1Fecho.CanonicalFockActualRightCutoffs.actualInverseCutoff_root_right` (proof elided · prova elidida)

```lean
theorem actualInverseCutoff_root_right (ε : ℝ) (hε : 0 < ε) :
    ∃ h : hilbertPositiveSqrt (regularInverseGeneratorCutoff fockFlow ε) ∈ core,
      (⟨hilbertPositiveSqrt (regularInverseGeneratorCutoff fockFlow ε), h⟩ :
        core.toStarSubalgebra) ∈ scalarPolarRightAlgebra scalarTomitaPolarFactor := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualRootCutFormsR2` · v406 · 36 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualRootCutFormsR2.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R48, 2026-10-16.
> R2 fixes only conjugate_affine: semilinearity is applied at the explicit
> complex scalar (e : complex) before simplification can rewrite it as real smul.
> R1 failed at that scalar step; its other three public reports had the trio.
> Concrete root-cut supremum and identification with the EXISTING inverse weight.
> All double-cut, positivity, commutation and convergence hypotheses are supplied
> by constructed operators on the SAME original scalar-weight Fock GNS.
> The represented-positive-root norm proof is reused from the generic proof
> inside canonical V351QuadraticTrace; no SiteProfile is substituted for Fock.
> The actual right-product norm identifies each weight cutoff. Regulator
> antitonicity then identifies the all-positive-regulator supremum with the
> cofinal sequence. Neither finiteness of the supremum nor traciality is assumed.
> The finite star-core Tomita application, extension of traciality, total trace
> and PF remain downstream obligations. Four public axiom reports are required.
> Native dictionaries and the 400000 heartbeat limit are preserved.

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeNormedAddCommGroup`

```lean
private abbrev nativeNormedAddCommGroup : NormedAddCommGroup GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeInnerProductSpace`

```lean
private abbrev nativeInnerProductSpace : InnerProductSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeNormedSpace`

```lean
private abbrev nativeNormedSpace : NormedSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeModule`

```lean
private abbrev nativeModule : Module ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeTopologicalSpace`

```lean
private abbrev nativeTopologicalSpace : TopologicalSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeUniformSpace`

```lean
private abbrev nativeUniformSpace : UniformSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeCompleteSpace`

```lean
private abbrev nativeCompleteSpace : CompleteSpace GNSHilbert :=
  F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeStar`

```lean
private abbrev nativeStar : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.nativeOrder`

```lean
private abbrev nativeOrder : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.fockNormedAddCommGroup`

```lean
private abbrev fockNormedAddCommGroup : NormedAddCommGroup F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.fockInnerProductSpace`

```lean
private abbrev fockInnerProductSpace : InnerProductSpace ℂ F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.fockCompleteSpace`

```lean
private abbrev fockCompleteSpace : CompleteSpace F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.AmbientHilbert`

```lean
private abbrev AmbientHilbert := TGLV350.Regular.RegularHilbert F1Rede.BosonicFock.F
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientNormedAddCommGroup`

```lean
private abbrev ambientNormedAddCommGroup : NormedAddCommGroup AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientInnerProductSpace`

```lean
private abbrev ambientInnerProductSpace : InnerProductSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientNormedSpace`

```lean
private abbrev ambientNormedSpace : NormedSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientModule`

```lean
private abbrev ambientModule : Module ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientTopologicalSpace`

```lean
private abbrev ambientTopologicalSpace : TopologicalSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientUniformSpace`

```lean
private abbrev ambientUniformSpace : UniformSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientCompleteSpace`

```lean
private abbrev ambientCompleteSpace : CompleteSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientStar`

```lean
private abbrev ambientStar : Star (AmbientHilbert →L[ℂ] AmbientHilbert) := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualRootCutFormsR2.ambientOrder`

```lean
private abbrev ambientOrder : PartialOrder (AmbientHilbert →L[ℂ] AmbientHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := AmbientHilbert)
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.mapped_affine` (proof elided · prova elidida)

```lean
private theorem mapped_affine
    {𝒜 : Type*} {H : Type} [Ring 𝒜] [Algebra ℂ 𝒜] [StarRing 𝒜] [StarModule ℂ 𝒜]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (pi : 𝒜 →⋆ₐ[ℂ] (H →L[ℂ] H)) (a : 𝒜) (e : ℝ) :
    pi (1-(e : ℂ) • a) = 1-(e : ℂ) • pi a := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.affine_commutes` (proof elided · prova elidida)

```lean
private theorem affine_commutes
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (S U V : H →L[ℂ] H) (e : ℝ)
    (hV : V = 1-(e : ℂ) • U) (hSU : Commute S U) : Commute S V := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.conjugate_affine` (proof elided · prova elidida)

```lean
private theorem conjugate_affine
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (j : H ≃ₛₗᵢ[starRingEnd ℂ] H) (U : H →L[ℂ] H) (e : ℝ) :
    antiunitaryConjugate (H := H) j (1-(e : ℂ) • U) =
      1-(e : ℂ) • antiunitaryConjugate (H := H) j U := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.P_affine` (proof elided · prova elidida)

```lean
private theorem P_affine (ε : ℝ) : P ε = 1-(ε : ℂ) • C ε := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.T_commutes_P` (proof elided · prova elidida)

```lean
private theorem T_commutes_P (ε : ℝ) (hε : 0 < ε) : Commute T (P ε) := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.C_commutes_conjugate_P` (proof elided · prova elidida)

```lean
private theorem C_commutes_conjugate_P (ε η : ℝ) (hη : 0 < η) :
    Commute (C ε) (antiunitaryConjugate (H := GNSHilbert) J (P η)) := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.C_nonneg` (proof elided · prova elidida)

```lean
private theorem C_nonneg (ε : ℝ) (hε : 0 < ε) : 0 ≤ C ε := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.actual_root_cut_supremum` (proof elided · prova elidida)

> Both sides may be infinite. The root domain is the original Tomita root.

```lean
theorem actual_root_cut_supremum (x : scalarTomitaPositiveRoot.domain) :
    (⨆ n : ℕ, ENNReal.ofReal (inner ℂ (scalarTomitaPositiveRoot x)
      (C (1/((n : ℝ)+1)) (scalarTomitaPositiveRoot x))).re) =
    ⨆ n : ℕ, ENNReal.ofReal (inner ℂ (x : GNSHilbert)
      (antiunitaryConjugate (H := GNSHilbert) J (C (1/((n : ℝ)+1))) x)).re := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.represented_positive_root_norm` (proof elided · prova elidida)

```lean
private theorem represented_positive_root_norm {H K : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [NormedAddCommGroup K] [InnerProductSpace ℂ K] [CompleteSpace K]
    (N : StarSubalgebra ℂ (H →L[ℂ] H))
    (pi : N →⋆ₐ[ℂ] (K →L[ℂ] K)) (a : N) (ha : 0 ≤ a.val)
    (hm : hilbertPositiveSqrt a.val ∈ N) (v : K) :
    ‖pi (star (⟨hilbertPositiveSqrt a.val,hm⟩ : N)) v‖^2 =
      (inner ℂ v (pi a v)).re := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.cutoffWeight_square_form` (proof elided · prova elidida)

> The actual inverse-cutoff weight on the full scalar weight left ideal.

```lean
theorem cutoffWeight_square_form (ε : ℝ) (hε : 0 < ε) (a : scalarWeightLeftIdeal) :
    cutoffWeight fockFlow regularFockVacuum ε (star a.val.val*a.val.val) =
      ENNReal.ofReal (inner ℂ (J.symm (scalarWeightGNSEmbedding a))
        (C ε (J.symm (scalarWeightGNSEmbedding a)))).re := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.cofinal_regulator_supremum` (proof elided · prova elidida)

```lean
private theorem cofinal_regulator_supremum (f : ℝ → ℝ≥0∞)
    (hf : ∀ e d : PositiveRegulator, e.val ≤ d.val → f d.val ≤ f e.val) :
    (⨆ e : PositiveRegulator, f e.val) = ⨆ n : ℕ, f (1/((n : ℝ)+1)) := …
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.value_eq_iSup_sequence` (proof elided · prova elidida)

```lean
theorem value_eq_iSup_sequence (X : PositiveInput) :
    F1Fecho.CanonicalFockInverseSupremum.value X =
      ⨆ n : ℕ, cutoffWeight fockFlow regularFockVacuum (1/((n : ℝ)+1)) X.val := …
```

**def** `F1Fecho.CanonicalFockActualRootCutFormsR2.squareInput`

```lean
private def squareInput (a : core.toStarSubalgebra) : PositiveInput :=
  ⟨star a.val*a.val, (star a*a).property, star_mul_self_nonneg a.val⟩
```

**theorem** `F1Fecho.CanonicalFockActualRootCutFormsR2.inverseSupremum_square_form` (proof elided · prova elidida)

> Identification of the existing all-regulator inverse supremum, without
>     replacing it by a new quadratic-form definition.

```lean
theorem inverseSupremum_square_form (a : scalarWeightLeftIdeal) :
    inverseSupremum fockFlow regularFockVacuum (star a.val.val*a.val.val) =
      ⨆ n : ℕ, ENNReal.ofReal (inner ℂ (J.symm (scalarWeightGNSEmbedding a))
        (C (1/((n : ℝ)+1)) (J.symm (scalarWeightGNSEmbedding a)))).re := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualStarCoreTracialR1` · v406 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualStarCoreTracialR1.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R49, 2026-10-16.
> Tracial square equality on the existing finite star-core of the SAME Fock
> regular algebra and original scalar-weight GNS. The closed original Tomita
> extends adjunction on this core; its proved polar factorization supplies the
> root vector used in ActualRootCutFormsR2. Both inverse suprema are the existing
> all-positive-regulator weights, not new definitions of a trace.
> The proof pattern of V351QuadraticTrace is reused at the concrete Fock objects;
> no SiteProfile, new trace/balance/regularity premise, or replacement GNS occurs.
> The public final interface accepts exactly the finiteDualStarCore membership
> needed by GeneralInverseFiniteApproximationR1.inverseSupremum_tracial_iff_core.
> The bounded-core extension is a separate consumer. Total trace/PF remain open.
> Native dictionaries and heartbeat limits are retained from R48.
> Require EXIT0 and all four public axiom reports before calling this compiled.

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.nativeNormedAddCommGroup`

```lean
private abbrev nativeNormedAddCommGroup : NormedAddCommGroup GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.nativeInnerProductSpace`

```lean
private abbrev nativeInnerProductSpace : InnerProductSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.nativeNormedSpace`

```lean
private abbrev nativeNormedSpace : NormedSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.nativeModule`

```lean
private abbrev nativeModule : Module ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.nativeTopologicalSpace`

```lean
private abbrev nativeTopologicalSpace : TopologicalSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.nativeUniformSpace`

```lean
private abbrev nativeUniformSpace : UniformSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.nativeCompleteSpace`

```lean
private abbrev nativeCompleteSpace : CompleteSpace GNSHilbert :=
  F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.nativeStar`

```lean
private abbrev nativeStar : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockActualStarCoreTracialR1.UniformStarCore`

```lean
abbrev UniformStarCore := finiteStarCore weightContext
```

**def** `F1Fecho.CanonicalFockActualStarCoreTracialR1.starCoreWeightInput`

> Inclusion of the already finite uniform star-core into the scalar-weight ideal.

```lean
def starCoreWeightInput (a : UniformStarCore) : scalarWeightLeftIdeal :=
  Submodule.inclusion finiteDualLeftIdeal_le_scalarWeight ⟨a.val,a.property.1⟩
```

**theorem** `F1Fecho.CanonicalFockActualStarCoreTracialR1.uniform_embedding` (proof elided · prova elidida)

```lean
theorem uniform_embedding (a : UniformStarCore) :
    scalarWeightGNSEmbedding (starCoreWeightInput a) = scalarGNSStarEmbedding weightContext a := …
```

**def** `F1Fecho.CanonicalFockActualStarCoreTracialR1.starCoreRootInput`

> Original closed Tomita domain, followed by the proved domain inclusion.

```lean
def starCoreRootInput (a : UniformStarCore) : scalarTomitaPositiveRoot.domain :=
  Submodule.inclusion scalarClosedTomitaDomain_le_root
    ⟨scalarGNSStarEmbedding weightContext a,scalarStarCore_mem_closedTomitaDomain a⟩
```

**theorem** `F1Fecho.CanonicalFockActualStarCoreTracialR1.starCore_root_eq_inverse_polar` (proof elided · prova elidida)

> The adjoint core vector is obtained from the original Tomita graph.

```lean
theorem starCore_root_eq_inverse_polar (a : UniformStarCore) :
    J.symm (scalarGNSStarEmbedding weightContext (star a)) =
      scalarTomitaPositiveRoot (starCoreRootInput a) := …
```

**theorem** `F1Fecho.CanonicalFockActualStarCoreTracialR1.inverseSupremum_uniform_square_form` (proof elided · prova elidida)

> Restriction of the previously identified all-regulator supremum.

```lean
theorem inverseSupremum_uniform_square_form (a : UniformStarCore) :
    inverseSupremum fockFlow regularFockVacuum (star a.val.val*a.val.val) =
      ⨆ n : ℕ, ENNReal.ofReal
        (inner ℂ (J.symm (scalarGNSStarEmbedding weightContext a))
          (C (1/((n : ℝ)+1)) (J.symm (scalarGNSStarEmbedding weightContext a)))).re := …
```

**theorem** `F1Fecho.CanonicalFockActualStarCoreTracialR1.conjugated_form_re` (proof elided · prova elidida)

```lean
private theorem conjugated_form_re
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (j : H ≃ₛₗᵢ[starRingEnd ℂ] H) (V : H →L[ℂ] H) (x : H) :
    (inner ℂ x (antiunitaryConjugate j V x)).re =
      (inner ℂ (j.symm x) (V (j.symm x))).re := …
```

**theorem** `F1Fecho.CanonicalFockActualStarCoreTracialR1.inverseSupremum_star_core` (proof elided · prova elidida)

> The exact finite-star-core interface required by the bounded-core extension.
> No traciality or polar balance is an input to this theorem.

```lean
theorem inverseSupremum_star_core (a : core.toStarSubalgebra)
    (ha : a ∈ F1Fecho.RegularFiniteStarCore.finiteDualStarCore fockFlow M) :
    inverseSupremum fockFlow regularFockVacuum (star a.val*a.val) =
      inverseSupremum fockFlow regularFockVacuum (a.val*star a.val) := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualTracialExtensionR1` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualTracialExtensionR1.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R49, 2026-10-16.
> Reuse the proved regular-average/Fatou extension on the SAME Fock core and
> inverseSupremum. The generic extension is already present in
> GeneralInverseFiniteApproximationR1, following V351InverseLimitTracialExtension.
> Its vacuum-fixed premise is supplied by the actual Fock vacuum theorem.
> The finite-star-core identity is supplied by the independently authored
> CanonicalFockActualStarCoreTracialR1, rather than added to the final statement.
>
> No representation, weight, Hilbert structure, regulator family, approximation,
> or trace axiom is introduced. ENNReal values may be infinite. This is only the
> bounded-core square law; total trace packaging, semifiniteness/PF and their
> normalization remain separate. Require terminal EXIT0 for this file and the
> star-core supplier, then independent review; source presence is not proof.

**abbrev** `F1Fecho.CanonicalFockActualTracialExtensionR1.fockNormedAddCommGroup`

```lean
private abbrev fockNormedAddCommGroup : NormedAddCommGroup F1Rede.BosonicFock.F :=
  inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualTracialExtensionR1.fockInnerProductSpace`

```lean
private abbrev fockInnerProductSpace : InnerProductSpace ℂ F1Rede.BosonicFock.F :=
  inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualTracialExtensionR1.fockCompleteSpace`

```lean
private abbrev fockCompleteSpace : CompleteSpace F1Rede.BosonicFock.F := inferInstance
```

**theorem** `F1Fecho.CanonicalFockActualTracialExtensionR1.inverseSupremum_tracial_iff_finiteStarCore` (proof elided · prova elidida)

> Concrete reduction using the existing sandwich bounds and strong Fatou.
> This equivalence alone does not assert its finite-star-core premise.

```lean
theorem inverseSupremum_tracial_iff_finiteStarCore :
    (∀ a : core.toStarSubalgebra,
      inverseSupremum fockFlow regularFockVacuum (star a.val * a.val) =
        inverseSupremum fockFlow regularFockVacuum (a.val * star a.val)) ↔
    (∀ a : core.toStarSubalgebra,
      a ∈ F1Fecho.RegularFiniteStarCore.finiteDualStarCore fockFlow M →
      inverseSupremum fockFlow regularFockVacuum (star a.val * a.val) =
        inverseSupremum fockFlow regularFockVacuum (a.val * star a.val)) := …
```

**theorem** `F1Fecho.CanonicalFockActualTracialExtensionR1.inverseSupremum_tracial` (proof elided · prova elidida)

> The existing inverse supremum satisfies the square law on EVERY bounded
> core element. The finite-star-core equality is consumed, not hypothesized.

```lean
theorem inverseSupremum_tracial (a : core.toStarSubalgebra) :
    inverseSupremum fockFlow regularFockVacuum (star a.val * a.val) =
      inverseSupremum fockFlow regularFockVacuum (a.val * star a.val) := …
```

### `TGLExt.F1Fecho394.CanonicalFockCoefficientDenseR6` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockCoefficientDenseR6.lean)

> The actual normalized Fourier coefficient map is onto the dual-weight
> GNS completion. Surjectivity is proved from interval totality and the concrete
> cyclic wedge vacuum, without an abstract Hilbert-space identification.

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.fockFlow_vacuum` (proof elided · prova elidida)

```lean
theorem fockFlow_vacuum (t : ℝ) : fockFlow.U t vacuum=vacuum := …
```

**def** `F1Fecho.CanonicalFockCoefficientGNS.coefficientGNS`

```lean
def coefficientGNS : Submodule ℂ (RegularHilbert F) :=
  GNSSubspace.comap spectralCode.toLinearMap
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.coefficientGNS_closed` (proof elided · prova elidida)

```lean
theorem coefficientGNS_closed : IsClosed (coefficientGNS : Set (RegularHilbert F)) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.coefficientGNS_mem` (proof elided · prova elidida)

```lean
theorem coefficientGNS_mem (f : RegularHilbert F) :
    f ∈ coefficientGNS ↔ spectralCode f ∈ GNSSubspace := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.average_coefficient_mem` (proof elided · prova elidida)

```lean
theorem average_coefficient_mem (h : ℝ) (hh : 0<h) :
    (h⁻¹ : ℝ) • coefficient h vacuum ∈ coefficientGNS := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.coefficient_mem` (proof elided · prova elidida)

```lean
theorem coefficient_mem (h : ℝ) (hh : 0<h) : coefficient h vacuum ∈ coefficientGNS := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.regular_preserves` (proof elided · prova elidida)

```lean
theorem regular_preserves (t : ℝ) (f : RegularHilbert F) (hf : f∈coefficientGNS) :
    regularUnitary t f ∈ coefficientGNS := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.fibre_preserves` (proof elided · prova elidida)

```lean
theorem fibre_preserves (A : F →L[ℂ] F) (hA : A∈M)
    (f : RegularHilbert F) (hf : f∈coefficientGNS) : fibre A f ∈ coefficientGNS := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.interval_vacuum_mem` (proof elided · prova elidida)

```lean
theorem interval_vacuum_mem (a b : ℝ) : intervalVector a b vacuum ∈ coefficientGNS := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.interval_orbit_mem` (proof elided · prova elidida)

```lean
theorem interval_orbit_mem (a b : ℝ) (A : F →L[ℂ] F) (hA : A∈M) :
    intervalVector a b (A vacuum) ∈ coefficientGNS := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.coefficientGNS_eq_top` (proof elided · prova elidida)

```lean
theorem coefficientGNS_eq_top : coefficientGNS=⊤ := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.spectralCode_mem_GNS` (proof elided · prova elidida)

```lean
theorem spectralCode_mem_GNS (f : RegularHilbert F) : spectralCode f ∈ GNSSubspace := …
```

### `TGLExt.F1Fecho394.CanonicalFockCoefficientEmbeddingR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockCoefficientEmbeddingR2.lean)

> Concrete normalized-Fourier isometry into the actual GNS. This construction
> uses only the already proved inclusion and does not require surjectivity.

**def** `F1Fecho.CanonicalFockCoefficientGNS.coefficientEmbedding`

```lean
def coefficientEmbedding : RegularHilbert F →ₗᵢ[ℂ] GNSHilbert where
  toFun f := ⟨spectralCode f,spectralCode_mem_GNS f⟩
  map_add' f g := Subtype.ext (spectralCode.map_add f g)
  map_smul' c f := Subtype.ext (spectralCode.map_smul c f)
  norm_map' f := spectralCode.norm_map f
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.coefficientEmbedding_coe` (proof elided · prova elidida)

```lean
theorem coefficientEmbedding_coe (f:RegularHilbert F) :
    (coefficientEmbedding f).val=spectralCode f := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.coefficientEmbedding_injective` (proof elided · prova elidida)

```lean
theorem coefficientEmbedding_injective : Function.Injective coefficientEmbedding := …
```

### `TGLExt.F1Fecho394.CanonicalFockCoefficientInclusionR6` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockCoefficientInclusionR6.lean)

> The full closed coefficient Tomita graph embeds in the actual dual-weight
> GNS Tomita graph. This is one inclusion only: the reverse inclusion needs
> actual regularization and is not inferred from involutivity or covariance.

**def** `F1Fecho.CanonicalFockCoefficientInclusion.basePairs`

```lean
 def basePairs : Set (LpPairTransport.PairH F) :=
  (WithLp.ofLp : LpPairTransport.PairH F→F×F) ⁻¹' pairTomitaGraph (algebra KWR) vacuum
```

**theorem** `F1Fecho.CanonicalFockCoefficientInclusion.basePairs_dense` (proof elided · prova elidida)

```lean
 theorem basePairs_dense : closure basePairs=
    (RealTomitaGraph.graph (resolventSquareRoot modularR modularR_nonneg modularR_injective) JF:
      Set (LpPairTransport.PairH F)) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientInclusion.base_interval_mem` (proof elided · prova elidida)

```lean
 theorem base_interval_mem (a b:ℝ) (v:LpPairTransport.PairH F) (hv:v∈basePairs) :
    LpPairTransport.decode fockFlow (RealLpGraphCore.intervalVector a b v)∈coefficientGraph := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientInclusion.coefficient_graph_into_GNS` (proof elided · prova elidida)

```lean
 theorem coefficient_graph_into_GNS (f g:RegularHilbert F)
    (hfg:(f,g)∈CoefficientTomitaSquare.graph coefficientRoot coefficientJ) :
    (coefficientEmbedding f,coefficientEmbedding g)∈RegularScalarRealGraph.closedGraph weightContext := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientInclusion.coefficient_graph_closed` (proof elided · prova elidida)

```lean
theorem coefficient_graph_closed :
    IsClosed (CoefficientTomitaSquare.graph coefficientRoot coefficientJ) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientInclusion.coefficientGNSGraph_functional` (proof elided · prova elidida)

```lean
theorem coefficientGNSGraph_functional (x y z:RegularHilbert F)
    (hy:(x,y)∈coefficientGraph) (hz:(x,z)∈coefficientGraph) : y=z := …
```

### `TGLExt.F1Fecho394.CanonicalFockCoefficientIntervalsR5` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockCoefficientIntervalsR5.lean)

> Concrete interval generators in the closed Tomita graph of the same
> Fock dual weight. Both coefficients are proved from translated finite
> regular averages; no equality of the completed Tomita graphs is assumed.

**def** `F1Fecho.CanonicalFockCoefficientIntervals.coefficientPair`

```lean
 def coefficientPair : (RegularHilbert F×RegularHilbert F)→L[ℝ](GNSHilbert×GNSHilbert) :=
  { toFun := fun p=>(coefficientEmbedding p.1,coefficientEmbedding p.2)
    map_add' := fun p q=>Prod.ext (map_add coefficientEmbedding p.1 q.1)
      (map_add coefficientEmbedding p.2 q.2)
    map_smul' := by
      intro c p
      change (coefficientEmbedding ((c:ℂ) • p.1),coefficientEmbedding ((c:ℂ) • p.2))=
        ((c:ℂ) • coefficientEmbedding p.1,(c:ℂ) • coefficientEmbedding p.2)
      exact Prod.ext (map_smul coefficientEmbedding (c:ℂ) p.1)
        (map_smul coefficientEmbedding (c:ℂ) p.2)
    cont := (coefficientEmbedding.continuous.comp continuous_fst).prodMk
      (coefficientEmbedding.continuous.comp continuous_snd) }
```

**def** `F1Fecho.CanonicalFockCoefficientIntervals.coefficientGraph`

```lean
 def coefficientGraph : Submodule ℝ (RegularHilbert F×RegularHilbert F) :=
  (closedGraph weightContext).comap coefficientPair.toLinearMap
```

**theorem** `F1Fecho.CanonicalFockCoefficientIntervals.coefficientGraph_closed` (proof elided · prova elidida)

```lean
 theorem coefficientGraph_closed : IsClosed (coefficientGraph:Set (RegularHilbert F×RegularHilbert F)) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientIntervals.coefficientGraph_mem` (proof elided · prova elidida)

```lean
 theorem coefficientGraph_mem (f g:RegularHilbert F) :
  (f,g)∈coefficientGraph ↔ (coefficientEmbedding f,coefficientEmbedding g)∈closedGraph weightContext := …
```

**def** `F1Fecho.CanonicalFockCoefficientIntervals.intervalCore`

```lean
 def intervalCore (A:F→L[ℂ]F) (hA:A∈M) (a b:ℝ) (hab:a<b) : finiteStarCore weightContext :=
  ⟨⟨fibre A*(regularUnitary a*RegularCoreAverage.regularAverage fockFlow (b-a)),
    core.mul_mem (fibre_mem A hA) (core.mul_mem (regular_mem a)
      (RegularCoreAverage.regularAverage_mem fockFlow M (b-a)))⟩,
    RegularTranslatedAverage.translated_finite fockFlow A a (b-a) (sub_pos.mpr hab)⟩
```

**theorem** `F1Fecho.CanonicalFockCoefficientIntervals.intervalCore_left` (proof elided · prova elidida)

```lean
 theorem intervalCore_left (A:F→L[ℂ]F) (hA:A∈M) (a b:ℝ) (hab:a<b) :
    coefficientEmbedding (((b-a)⁻¹:ℝ) • intervalVector a b (A vacuum))=
      scalarGNSStarEmbedding weightContext (intervalCore A hA a b hab) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientIntervals.intervalCore_right` (proof elided · prova elidida)

```lean
 theorem intervalCore_right (A:F→L[ℂ]F) (hA:A∈M) (a b:ℝ) (hab:a<b) :
    coefficientEmbedding (((b-a)⁻¹:ℝ) • CoefficientConjugation.reflection
      (CoefficientBoost.multiplier fockFlow (-1) (intervalVector a b (star A vacuum))))=
      scalarGNSStarEmbedding weightContext (star (intervalCore A hA a b hab)) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientIntervals.interval_pair_mem` (proof elided · prova elidida)

```lean
 theorem interval_pair_mem (A:F→L[ℂ]F) (hA:A∈M) (a b:ℝ) :
    (intervalVector a b (A vacuum),CoefficientConjugation.reflection
      (CoefficientBoost.multiplier fockFlow (-1) (intervalVector a b (star A vacuum))))∈coefficientGraph := …
```

### `TGLExt.F1Fecho394.CanonicalFockCoefficientUnitaryR3` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockCoefficientUnitaryR3.lean)

> The same normalized Fourier coefficient isometry onto the actual GNS.
> Both image inclusions are imported from their proved consumers.

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.GNS_eq_spectralCode_range` (proof elided · prova elidida)

```lean
theorem GNS_eq_spectralCode_range :
    (GNSSubspace : Set (RegularHilbert (RegularHilbert F)))=Set.range (spectralCode (H:=F)) := …
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.coefficientEmbedding_surjective` (proof elided · prova elidida)

```lean
theorem coefficientEmbedding_surjective : Function.Surjective coefficientEmbedding := …
```

**def** `F1Fecho.CanonicalFockCoefficientGNS.coefficientUnitary`

```lean
def coefficientUnitary : RegularHilbert F ≃ₗᵢ[ℂ] GNSHilbert :=
  LinearIsometryEquiv.ofSurjective coefficientEmbedding coefficientEmbedding_surjective
```

**theorem** `F1Fecho.CanonicalFockCoefficientGNS.coefficientUnitary_coe` (proof elided · prova elidida)

```lean
theorem coefficientUnitary_coe (f : RegularHilbert F) :
    (coefficientUnitary f).val=spectralCode f := …
```

### `TGLExt.F1Fecho394.CanonicalFockConcreteSpecializationR2` · v406 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockConcreteSpecializationR2.lean)

> R46 candidate, 2026-10-16. R1 printed all five declarations with the trio,
> but EXIT1 rejected the local irreducibility attribute before the declarations.
> This R2 removes that unsupported attribute; no unsafe reducibility override.
> R44 showed that the native normed/inner/star dictionaries and native polar
> witness agree, but even Hilbert-only generic specialization exhausts whnf.
> This file caches the EXISTING concrete dictionaries while GNSHilbert is
> transparent, with the original type abbreviation left transparent.
> The generic norm/order applications receive their Hilbert dictionaries
> explicitly. No replacement Hilbert space, transported norm, added premise,
> new axiom, or larger heartbeat budget is introduced.
> The three public consumer statements are the R5 statements unchanged.
> The two Hilbert-only checks precede them so a failure has a bounded boundary.
> A printed stage is not success: require EXIT0 and all five axiom reports.
> Actual trace/PF and the complete R7 criterion remain open.

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeNormedAddCommGroup`

```lean
private abbrev nativeNormedAddCommGroup : NormedAddCommGroup GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeInnerProductSpace`

```lean
private abbrev nativeInnerProductSpace : InnerProductSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeNormedSpace`

```lean
private abbrev nativeNormedSpace : NormedSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeModule`

```lean
private abbrev nativeModule : Module ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeTopologicalSpace`

```lean
private abbrev nativeTopologicalSpace : TopologicalSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeUniformSpace`

```lean
private abbrev nativeUniformSpace : UniformSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeCompleteSpace`

```lean
private abbrev nativeCompleteSpace : CompleteSpace GNSHilbert :=
  F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeStar`

```lean
private abbrev nativeStar : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.nativeOrder`

```lean
private abbrev nativeOrder : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.pi`

```lean
private abbrev pi : core.toStarSubalgebra →⋆ₐ[ℂ] (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.CanonicalFockGNSRepresentation.scalarGNSRepresentation
```

**abbrev** `F1Fecho.CanonicalFockConcreteSpecializationR2.lambda`

```lean
private abbrev lambda : scalarWeightLeftIdeal →ₗ[ℂ] GNSHilbert :=
  F1Fecho.CanonicalFockWeightCompletion.scalarWeightGNSEmbedding
```

**theorem** `F1Fecho.CanonicalFockConcreteSpecializationR2.norm_from_polar_identity` (proof elided · prova elidida)

```lean
private theorem norm_from_polar_identity
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (B : H →L[ℂ] H) (u v : H)
    (h : u = antiunitaryConjugate (H := H) J B v) : ‖u‖ = ‖B (J.symm v)‖ := …
```

**theorem** `F1Fecho.CanonicalFockConcreteSpecializationR2.exists_norm_from_polar_identity` (proof elided · prova elidida)

```lean
private theorem exists_norm_from_polar_identity
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {P : Prop} (u : P → H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (B : H →L[ℂ] H) (v : H)
    (h : ∃ p : P, u p = antiunitaryConjugate (H := H) J B v) :
    ∃ p : P, ‖u p‖ = ‖B (J.symm v)‖ := …
```

**theorem** `F1Fecho.CanonicalFockConcreteSpecializationR2.norm_specialization` (proof elided · prova elidida)

```lean
theorem norm_specialization
    (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (B : GNSHilbert →L[ℂ] GNSHilbert) (u v : GNSHilbert)
    (h : u = antiunitaryConjugate (H := GNSHilbert) J B v) :
    ‖u‖ = ‖B (J.symm v)‖ := …
```

**theorem** `F1Fecho.CanonicalFockConcreteSpecializationR2.order_specialization` (proof elided · prova elidida)

```lean
theorem order_specialization
    (B C : GNSHilbert →L[ℂ] GNSHilbert)
    (hBC : B * star B ≤ C * star C) (v : GNSHilbert) :
    ‖star B v‖ ^ 2 ≤ ‖star C v‖ ^ 2 := …
```

**theorem** `F1Fecho.CanonicalFockConcreteSpecializationR2.exists_rightProduct_norm` (proof elided · prova elidida)

```lean
theorem exists_rightProduct_norm
    (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert) (b : core.toStarSubalgebra)
    (hb : ScalarPolarRight J b) (A : scalarWeightLeftIdeal) :
    ∃ h : A.val * b ∈ scalarWeightLeftIdeal,
      ‖lambda ⟨A.val * b, h⟩‖ = ‖pi (star b) (J.symm (lambda A))‖ := …
```

**theorem** `F1Fecho.CanonicalFockConcreteSpecializationR2.represented_right_norm_squared_mono` (proof elided · prova elidida)

```lean
theorem represented_right_norm_squared_mono
    (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert) (b c : core.toStarSubalgebra)
    (hbc : b * star b ≤ c * star c) (A : scalarWeightLeftIdeal) :
    ‖pi (star b) (J.symm (lambda A))‖^2 ≤
      ‖pi (star c) (J.symm (lambda A))‖^2 := …
```

**theorem** `F1Fecho.CanonicalFockConcreteSpecializationR2.conjugate_regular_right` (proof elided · prova elidida)

```lean
theorem conjugate_regular_right (t : ℝ) :
    antiunitaryConjugate (H := GNSHilbert) F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolarFactor
      (F1Fecho.CanonicalFockRegularRightGNS.regularRightGNS t) =
      pi (F1Fecho.CanonicalFockRegularRightGNS.regularRightCoreElement (-t)) := …
```

### `TGLExt.F1Fecho394.CanonicalFockConjugationActionR3` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockConjugationActionR3.lean)

> The actual regular left-right action on the full weight GNS, with its
> coefficient formula. The same product as RegularGNSR8 is used, but the graph
> consumer does not require its separate Star algebra instance elaboration.

**def** `F1Fecho.CanonicalFockConjugation.regularConjugationGNS`

```lean
def regularConjugationGNS (t : ℝ) : GNSHilbert →L[ℂ] GNSHilbert :=
  scalarGNSRepresentation (regularRightCoreElement t) * regularRightGNS (-t)
```

**theorem** `F1Fecho.CanonicalFockConjugation.regularConjugationGNS_intertwines` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_intertwines (t : ℝ) (A : scalarWeightLeftIdeal) :
    regularConjugationGNS t (scalarWeightGNSEmbedding A) =
      scalarWeightGNSEmbedding (scalarWeightLeftProduct (regularRightCoreElement t)
        (scalarRegularRightProduct (-t) A)) := …
```

**theorem** `F1Fecho.CanonicalFockConjugation.regularConjugationGNS_ambient` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_ambient (t : ℝ) (z : GNSHilbert) :
    (regularConjugationGNS t z).val =
      TGLV350.Regular.fibre (TGLV350.Regular.fibre
        (F1Fecho.RegularCovariantCore.boostCLM fockFlow t)) z.val := …
```

**theorem** `F1Fecho.CanonicalFockConjugation.regularConjugationGNS_strongly_continuous` (proof elided · prova elidida)

```lean
theorem regularConjugationGNS_strongly_continuous (z : GNSHilbert) :
    Continuous (fun t : ℝ => regularConjugationGNS t z) := …
```

### `TGLExt.F1Fecho394.CanonicalFockCyclicTraceCompletionR3` · v406 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockCyclicTraceCompletionR3.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R51, 2026-10-16.
> R3 replaces concrete rewrite search by typed equality transport and a generic
> ENNReal double-supremum lemma. The R2 transport supplier remains unchanged.
> The ShiftRelated completion from V354CyclicTraceCompletion is instantiated on
> the SAME represented Fock core and the EXISTING PositiveInput/value. It takes
> all shift-related positive readings, including infinite values; it does not
> zero-extend the weight outside the positive cone. Positive compatibility is
> supplied by the constructed polar and R49 square law in the imported module.
> No new trace or equality premise occurs in the final positive/cyclic laws.
> This does not package PF or assert full R7. Require compilation and independent
> review before regarding the declarations below as established.

**def** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.cyclicTraceCandidate`

> The canonical shift-related positive completion of the existing value.

```lean
def cyclicTraceCandidate (a : core.toStarSubalgebra) : ℝ≥0∞ :=
  ⨆ (p : PositiveInput) (_ : ShiftRelated (positiveAsCore p) a), value p
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.positiveTrace_le_cyclicTraceCandidate` (proof elided · prova elidida)

```lean
theorem positiveTrace_le_cyclicTraceCandidate (p : PositiveInput) :
    value p ≤ cyclicTraceCandidate (positiveAsCore p) := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.cyclicTraceCandidate_related` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_related {a b : core.toStarSubalgebra}
    (h : ShiftRelated a b) : cyclicTraceCandidate a = cyclicTraceCandidate b := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.cyclicTraceCandidate_cyclic` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_cyclic (x y : core.toStarSubalgebra) :
    cyclicTraceCandidate (x * y) = cyclicTraceCandidate (y * x) := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.star_positiveAsCore` (proof elided · prova elidida)

```lean
private theorem star_positiveAsCore (p : PositiveInput) :
    star (positiveAsCore p) = positiveAsCore p := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.candidate_star_le` (proof elided · prova elidida)

```lean
private theorem candidate_star_le (a : core.toStarSubalgebra) :
    cyclicTraceCandidate (star a) ≤ cyclicTraceCandidate a := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.cyclicTraceCandidate_star` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_star (a : core.toStarSubalgebra) :
    cyclicTraceCandidate (star a) = cyclicTraceCandidate a := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.ambient_dual_cancel` (proof elided · prova elidida)

```lean
private theorem ambient_dual_cancel {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (s : ℝ) (A : RegularHilbert H →L[ℂ] RegularHilbert H) :
    dualAmbient (H := H) s (dualAmbient (H := H) (-s) A) = A := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.ennreal_mul_iSup₂` (proof elided · prova elidida)

```lean
private theorem ennreal_mul_iSup₂ {ι : Sort*} {κ : ι → Sort*}
    (c : ℝ≥0∞) (f : ∀ i, κ i → ℝ≥0∞) :
    c * (⨆ i, ⨆ j, f i j) = ⨆ i, ⨆ j, c * f i j := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.dual_cancel` (proof elided · prova elidida)

```lean
private theorem dual_cancel (s : ℝ) (a : core.toStarSubalgebra) :
    dualAction s (dualAction (-s) a) = a := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.positive_dual_cancel` (proof elided · prova elidida)

```lean
private theorem positive_dual_cancel (s : ℝ) (p : PositiveInput) :
    positiveDual s (positiveDual (-s) p) = p := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.cyclicTraceCandidate_dual` (proof elided · prova elidida)

> The same dual character action has the existing exp(-s) weight scaling.

```lean
theorem cyclicTraceCandidate_dual (s : ℝ) (a : core.toStarSubalgebra) :
    cyclicTraceCandidate (dualAction s a) =
      ENNReal.ofReal (Real.exp (-s)) * cyclicTraceCandidate a := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.cyclicTraceCandidate_positive` (proof elided · prova elidida)

> Exact agreement on every positive operator, including infinite values.
> The compatibility premise of the generic template is already discharged.

```lean
theorem cyclicTraceCandidate_positive (p : PositiveInput) :
    cyclicTraceCandidate (positiveAsCore p) = value p := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.cyclicTraceCandidate_zero` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_zero : cyclicTraceCandidate 0 = 0 := …
```

**theorem** `F1Fecho.CanonicalFockCyclicTraceCompletionR3.cyclicTraceCandidate_positive_faithful` (proof elided · prova elidida)

```lean
theorem cyclicTraceCandidate_positive_faithful (p : PositiveInput) :
    cyclicTraceCandidate (positiveAsCore p) = 0 ↔ p.val = 0 := …
```

### `TGLExt.F1Fecho394.CanonicalFockFiniteProjectionR3` · v406 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockFiniteProjectionR3.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R51, 2026-10-16.
> Finite nonzero projections for the existing inverse-supremum trace on the SAME
> represented Fock core. The finite seed is supplied by actual semifiniteness;
> the threshold is the existing generic spectral theorem, specialized on
> RegularHilbert Fock. No trace, spectral projection, type-II, corner or split
> is assumed. A finite subprojection below each nonzero projection is included
> for the subsequent matrix-corner consumer. Actual dual scaling calibrates a
> projection to trace one. Equal orthogonal faces remain a separate obligation.
> The consumer is RemainingModularCoreInput on this very represented core.
> Require EXIT0 and all five public axiom reports before integration.

**theorem** `F1Fecho.CanonicalFockFiniteProjectionR3.scaled_projection_support` (proof elided · prova elidida)

> Scalar cancellation is proved before specializing the Hilbert space.
> This avoids reducing the concrete Fock scalar-action dictionaries.

```lean
private theorem scaled_projection_support {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (epsilon : ℝ) (he : 0 < epsilon) (e q : H →L[ℂ] H)
    (heproj : IsStarProjection e) (hq : 0 ≤ q) (hbound : epsilon • q ≤ e) :
    q * e = q := …
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.AmbientHilbert`

```lean
private abbrev AmbientHilbert := RegularHilbert F1Rede.BosonicFock.F
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientNormedAddCommGroup`

```lean
private abbrev ambientNormedAddCommGroup : NormedAddCommGroup AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientInnerProductSpace`

```lean
private abbrev ambientInnerProductSpace : InnerProductSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientNormedSpace`

```lean
private abbrev ambientNormedSpace : NormedSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientModule`

```lean
private abbrev ambientModule : Module ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientTopologicalSpace`

```lean
private abbrev ambientTopologicalSpace : TopologicalSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientUniformSpace`

```lean
private abbrev ambientUniformSpace : UniformSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientCompleteSpace`

```lean
private abbrev ambientCompleteSpace : CompleteSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientStar`

```lean
private abbrev ambientStar : Star (AmbientHilbert →L[ℂ] AmbientHilbert) := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockFiniteProjectionR3.ambientOrder`

```lean
private abbrev ambientOrder : PartialOrder (AmbientHilbert →L[ℂ] AmbientHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := AmbientHilbert)
```

**theorem** `F1Fecho.CanonicalFockFiniteProjectionR3.finite_positive_below` (proof elided · prova elidida)

```lean
theorem finite_positive_below (X : PositiveInput) (hX : X ≠ zero) :
    ∃ Y : PositiveInput, Y.val ≤ X.val ∧ 0 < value Y ∧ value Y < ⊤ := …
```

**theorem** `F1Fecho.CanonicalFockFiniteProjectionR3.finite_subprojection_exists` (proof elided · prova elidida)

```lean
theorem finite_subprojection_exists (e : PositiveInput)
    (heproj : IsStarProjection e.val) (hene : e ≠ zero) :
    ∃ q : PositiveInput, IsStarProjection q.val ∧
      0 < value q ∧ value q < ⊤ ∧ q.val * e.val = q.val := …
```

**theorem** `F1Fecho.CanonicalFockFiniteProjectionR3.finite_projection_exists` (proof elided · prova elidida)

> Unconditional finite nonzero projection in the original Fock core.

```lean
theorem finite_projection_exists :
    ∃ q : PositiveInput, IsStarProjection q.val ∧ q.val ≠ 0 ∧
      0 < value q ∧ value q < ⊤ := …
```

**theorem** `F1Fecho.CanonicalFockFiniteProjectionR3.dual_calibration` (proof elided · prova elidida)

> Calibration uses the actual exp(-s)-scaling dual action, not a new trace.

```lean
theorem dual_calibration (X : PositiveInput) (hpos : 0 < value X) (hfin : value X < ⊤) :
    value (positiveDual (Real.log (value X).toReal) X) = 1 := …
```

**theorem** `F1Fecho.CanonicalFockFiniteProjectionR3.normalized_projection_exists` (proof elided · prova elidida)

> A trace-one projection; no assertion of equal orthogonal halves yet.

```lean
theorem normalized_projection_exists :
    ∃ q : PositiveInput, IsStarProjection q.val ∧ q.val ≠ 0 ∧ value q = 1 := …
```

### `TGLExt.F1Fecho394.CanonicalFockFullWeightStarCoreR3` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockFullWeightStarCoreR3.lean)

> Full finite-weight star algebra on the same Fock core. This file only
> constructs its raw adjunction graph and includes the original uniform core;
> equality of graph closures requires the separate sandwich approximation.

**abbrev** `F1Fecho.CanonicalFockFullWeightStarCore.scalarWeightStarCore`

```lean
abbrev scalarWeightStarCore := F1Fecho.RegularScalarWeightStarAlgebra.scalarWeightStarCore weightContext
```

**def** `F1Fecho.CanonicalFockFullWeightStarCore.scalarWeightStarEmbedding`

```lean
def scalarWeightStarEmbedding  (A : scalarWeightStarCore) : GNSHilbert :=
  scalarWeightGNSEmbedding ⟨A.val,A.property.1⟩
```

**def** `F1Fecho.CanonicalFockFullWeightStarCore.scalarUniformToWeightStar`

```lean
def scalarUniformToWeightStar  (A : F1Fecho.RegularScalarTomitaGraph.finiteStarCore weightContext) : scalarWeightStarCore :=
  ⟨A.val,finiteSquare_scalar_finite _ A.property.1,
    finiteSquare_scalar_finite _ A.property.2⟩
```

**theorem** `F1Fecho.CanonicalFockFullWeightStarCore.scalarUniformToWeightStar_star` (proof elided · prova elidida)

```lean
theorem scalarUniformToWeightStar_star  (A : F1Fecho.RegularScalarTomitaGraph.finiteStarCore weightContext) :
    scalarUniformToWeightStar (star A) = star (scalarUniformToWeightStar A) := …
```

**theorem** `F1Fecho.CanonicalFockFullWeightStarCore.scalarWeightStarEmbedding_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightStarEmbedding_uniform  (A : F1Fecho.RegularScalarTomitaGraph.finiteStarCore weightContext) :
    scalarWeightStarEmbedding (scalarUniformToWeightStar A) = F1Fecho.RegularScalarTomitaGraph.scalarGNSStarEmbedding weightContext A := …
```

**def** `F1Fecho.CanonicalFockFullWeightStarCore.scalarWeightTomitaGraph`

```lean
def scalarWeightTomitaGraph  : Set (GNSHilbert × GNSHilbert) :=
  Set.range fun A : scalarWeightStarCore =>
    (scalarWeightStarEmbedding A,scalarWeightStarEmbedding (star A))
```

**theorem** `F1Fecho.CanonicalFockFullWeightStarCore.scalarTomitaGraph_subset_weight` (proof elided · prova elidida)

```lean
theorem scalarTomitaGraph_subset_weight  :
    F1Fecho.RegularScalarTomitaGraph.scalarTomitaGraph weightContext ⊆ scalarWeightTomitaGraph := …
```

### `TGLExt.F1Fecho394.CanonicalFockFullWeightTomitaR5` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockFullWeightTomitaR5.lean)

> The original closed adjunction operator equals the graph closure from the
> FULL finite-weight star algebra n_nu intersect n_nu^*. This is the missing
> domain identification; it does not identify its modular flow with Ad(lambda).

**theorem** `F1Fecho.CanonicalFockFullWeightTomita.scalarWeightGNSEmbedding_sandwich_uniform` (proof elided · prova elidida)

```lean
theorem scalarWeightGNSEmbedding_sandwich_uniform 
    (A : scalarWeightLeftIdeal) (h : ℝ) (hh : 0 < h) :
    scalarWeightGNSEmbedding (scalarWeightSandwich A h) =
      F1Fecho.RegularScalarTomitaGraph.scalarGNSStarEmbedding weightContext ⟨F1Fecho.RegularFiniteStarCore.regularSandwich fockFlow M A.val h,
        F1Fecho.CanonicalFockFiniteStarCore.finiteSandwich_mem A.val h hh⟩ := …
```

**theorem** `F1Fecho.CanonicalFockFullWeightTomita.scalarWeightTomitaGraph_subset_closure_original` (proof elided · prova elidida)

> Both coordinates of the full-weight star graph are approximated by the
> same uniform-star-core sandwich, in the GNS product topology.

```lean
theorem scalarWeightTomitaGraph_subset_closure_original  :
    scalarWeightTomitaGraph ⊆ closure (F1Fecho.RegularScalarTomitaGraph.scalarTomitaGraph weightContext) := …
```

**theorem** `F1Fecho.CanonicalFockFullWeightTomita.scalarWeightTomitaGraph_closure_eq` (proof elided · prova elidida)

```lean
theorem scalarWeightTomitaGraph_closure_eq  :
    closure (scalarWeightTomitaGraph) = closure (F1Fecho.RegularScalarTomitaGraph.scalarTomitaGraph weightContext) := …
```

**theorem** `F1Fecho.CanonicalFockFullWeightTomita.graph_eq_weight` (proof elided · prova elidida)

> The existing closed S is exactly the closure of the full-weight star
> graph. This does not assert equality with the raw algebraic graph.

```lean
theorem graph_eq_weight  :
    Set.range (fun x : closedTomitaDomain =>
      ((x : GNSHilbert),closedTomita x)) =
        closure (scalarWeightTomitaGraph) := …
```

**theorem** `F1Fecho.CanonicalFockFullWeightTomita.scalarWeightStar_mem_closedTomitaDomain` (proof elided · prova elidida)

```lean
theorem scalarWeightStar_mem_closedTomitaDomain 
    (A : scalarWeightStarCore) :
    scalarWeightStarEmbedding A ∈ closedTomitaDomain := …
```

**theorem** `F1Fecho.CanonicalFockFullWeightTomita.scalarClosedTomita_extends_weight_star` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_extends_weight_star 
    (A : scalarWeightStarCore) :
    closedTomita ⟨scalarWeightStarEmbedding A,
      scalarWeightStar_mem_closedTomitaDomain A⟩ = scalarWeightStarEmbedding (star A) := …
```

### `TGLExt.F1Fecho394.CanonicalFockGNSClosednessR5` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockGNSClosednessR5.lean)

> Closed graph of the actual full-weight Fock GNS inscription.
> Countably many finite-interval cuts identify the vector. Both operator-strong
> and GNS-norm convergence are required, exactly as in the incorporated v393 proof.

**theorem** `F1Fecho.CanonicalFockGNSClosedness.hasFiniteScalarSquare_iff_memLp` (proof elided · prova elidida)

```lean
theorem hasFiniteScalarSquare_iff_memLp 
    (A : RegularHilbert F →L[ℂ] RegularHilbert F) :
    HasFiniteScalarSquare  A ↔ MemLp (fun s : ℝ => dualAmbient s A (regularFockVacuum)) 2 := …
```

**theorem** `F1Fecho.CanonicalFockGNSClosedness.scalarGNSCutMap_weight_embedding` (proof elided · prova elidida)

> Extend the existing cut identity from the uniform finite ideal to all n_nu.

```lean
theorem scalarGNSCutMap_weight_embedding (r : ℝ)
    (A : scalarWeightLeftIdeal ) :
    scalarGNSCutMap  r (scalarWeightGNSEmbedding  A) =
      dualOrbitRepresentation A.val.val (scalarCutVacuum  r) := …
```

**theorem** `F1Fecho.CanonicalFockGNSClosedness.scalarWeightGNSEmbedding_of_cut_actions` (proof elided · prova elidida)

> Countably many existing cuts identify a full weight vector; no finite
> minorant formula for the nontracial weight is used.

```lean
theorem scalarWeightGNSEmbedding_of_cut_actions 
    (A : core.toStarSubalgebra) (v : GNSHilbert)
    (hcut : ∀ n : ℕ, scalarGNSCutMap  (n : ℝ) v =
      dualOrbitRepresentation A.val (scalarCutVacuum  (n : ℝ))) :
    ∃ hA : A ∈ scalarWeightLeftIdeal , scalarWeightGNSEmbedding  ⟨A,hA⟩ = v := …
```

**theorem** `F1Fecho.CanonicalFockGNSClosedness.scalarWeightGNSEmbedding_closed_of_bounded_strong` (proof elided · prova elidida)

> The two required convergences close the same GNS inscription. Strong
> operator convergence alone is not asserted to imply convergence in GNS norm.

```lean
theorem scalarWeightGNSEmbedding_closed_of_bounded_strong 
    {ι : Type*} {l : Filter ι} [NeBot l]
    (T : ι → scalarWeightLeftIdeal )
    (A : core.toStarSubalgebra) (v : GNSHilbert) (C : ℝ)
    (hbound : ∀ i, ‖(T i).val.val‖ ≤ C)
    (hstrong : ∀ x, Tendsto (fun i => (T i).val.val x) l (𝓝 (A.val x)))
    (hgns : Tendsto (fun i => scalarWeightGNSEmbedding  (T i)) l (𝓝 v)) :
    ∃ hA : A ∈ scalarWeightLeftIdeal , scalarWeightGNSEmbedding  ⟨A,hA⟩ = v := …
```

### `TGLExt.F1Fecho394.CanonicalFockGNSCutsR2` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockGNSCutsR2.lean)

> Actual cut maps for the existing concrete Fock GNS completion.
> Reuses the v393 cut proofs. No new GNS space, state or modular identity is assumed.

**def** `F1Fecho.CanonicalFockGNSCuts.scalarGNSCutMap`

> A contraction from the actual scalar GNS completion into its ambient L² space.
> Its identification with the bounded cut functional is a separate norm theorem.

```lean
def scalarGNSCutMap (R : ℝ) :
    GNSHilbert →L[ℂ] RegularHilbert (RegularHilbert F) :=
  (measurableCut (Set.Ioc (-R) R) measurableSet_Ioc).comp (GNSSubspace).subtypeL
```

**theorem** `F1Fecho.CanonicalFockGNSCuts.scalarGNSCutMap_norm_le` (proof elided · prova elidida)

```lean
theorem scalarGNSCutMap_norm_le (R : ℝ) (v : GNSHilbert) :
    ‖scalarGNSCutMap  R v‖ ≤ ‖v‖ := …
```

**theorem** `F1Fecho.CanonicalFockGNSCuts.scalarGNSCutMap_intertwines` (proof elided · prova elidida)

```lean
theorem scalarGNSCutMap_intertwines (R : ℝ)
    (B : core.toStarSubalgebra) (v : GNSHilbert) :
    scalarGNSCutMap  R (scalarGNSRepresentation  B v) =
      dualOrbitRepresentation B.val (scalarGNSCutMap  R v) := …
```

**theorem** `F1Fecho.CanonicalFockGNSCuts.scalarGNSCutMap_joint_zero` (proof elided · prova elidida)

```lean
theorem scalarGNSCutMap_joint_zero (v : GNSHilbert)
    (h : ∀ n : ℕ, scalarGNSCutMap  (n : ℝ) v = 0) : v = 0 := …
```

**def** `F1Fecho.CanonicalFockGNSCuts.scalarCutVacuum`

> A finite-interval vector in the existing ambient L² space. It is not normalized
> to a state and no separating property is included in its definition.

```lean
def scalarCutVacuum (R : ℝ) :
    RegularHilbert (RegularHilbert F) :=
  (Real.sqrt dualHaarFactor : ℝ) •
    indicatorConstLp 2 (measurableSet_Ioc (a := -R) (b := R)) (by simp) (regularFockVacuum)
```

**theorem** `F1Fecho.CanonicalFockGNSCuts.scalarCutVacuum_ae` (proof elided · prova elidida)

```lean
theorem scalarCutVacuum_ae (R : ℝ) :
    (scalarCutVacuum  R : ℝ → RegularHilbert F) =ᵐ[volume]
      (Set.Ioc (-R) R).indicator (fun _ => (Real.sqrt dualHaarFactor : ℝ) • regularFockVacuum) := …
```

### `TGLExt.F1Fecho394.CanonicalFockGNSOrderR4` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockGNSOrderR4.lean)

> Positivity and bounded-strong continuity of the actual Fock weight GNS representation.

**instance** `(instance)`

```lean
local instance : CompleteSpace GNSHilbert := F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**instance** `(instance)`

```lean
local instance : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**theorem** `F1Fecho.CanonicalFockGNSOrder.scalarGNSRepresentation_tendsto_of_uniformly_bounded` (proof elided · prova elidida)

> Transfer bounded strong nets to the actual completed finite-ideal representation.
> This does not claim closability of the involutive graph.

```lean
theorem scalarGNSRepresentation_tendsto_of_uniformly_bounded 
    {ι : Type*} {l : Filter ι}
    (T : ι → core.toStarSubalgebra)
    (B : core.toStarSubalgebra) (C : ℝ)
    (hbound : ∀ i, ‖(T i).val‖ ≤ C)
    (hT : ∀ v, Tendsto (fun i => (T i).val v) l (𝓝 (B.val v)))
    (v : GNSHilbert) :
    Tendsto (fun i => scalarGNSRepresentation (T i) v) l
      (𝓝 (scalarGNSRepresentation B v)) := …
```

**theorem** `F1Fecho.CanonicalFockGNSOrder.scalarGNSRepresentation_nonneg` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_nonneg 
    (B : core.toStarSubalgebra) (hB : 0 ≤ B) :
    0 ≤ scalarGNSRepresentation B := …
```

**theorem** `F1Fecho.CanonicalFockGNSOrder.scalarGNSRepresentation_monotone` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_monotone  :
    Monotone (scalarGNSRepresentation) := …
```

### `TGLExt.F1Fecho394.CanonicalFockInverseNormalR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockInverseNormalR1.lean)

> Internal order normality and the infinite identity of the SAME inverse
> weight on the Fock core. The latter follows from proved scaling and
> faithfulness, not from a zero surrogate or a finiteness assumption.

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_mono` (proof elided · prova elidida)

```lean
theorem value_mono (X Y:PositiveInput) (h:X.val≤Y.val) : value X≤value Y := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_internal_normal` (proof elided · prova elidida)

```lean
theorem value_internal_normal {ι:Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A:ι→core.toStarSubalgebra) (S:core.toStarSubalgebra)
    (hpos:∀i,0≤A i) (hmono:Monotone A) (hS:IsLUB (Set.range A) S) (hSpos:0≤S) :
    value ⟨S.val,S.property,hSpos⟩=⨆i,value ⟨(A i).val,(A i).property,hpos i⟩ := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.positiveDual_one` (proof elided · prova elidida)

```lean
theorem positiveDual_one (s:ℝ) : positiveDual s one=one := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_one` (proof elided · prova elidida)

```lean
theorem value_one : value one=⊤ := …
```

### `TGLExt.F1Fecho394.CanonicalFockInverseSupremumR2` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockInverseSupremumR2.lean)

> Actual inverse-generator perturbation on the SAME Fock represented core.
> The supremum is homogeneous, normal, faithful, and dual-scaled. Its positive
> additivity and tracial law are not claimed until regulator order is proved.
> This is not a total cyclic ENNReal-valued extension to arbitrary operators.

**def** `F1Fecho.CanonicalFockInverseSupremum.cut`

```lean
def cut (e:ℝ) (X:PositiveInput):ℝ≥0∞:=cutoffWeight fockFlow regularFockVacuum e X.val
```

**def** `F1Fecho.CanonicalFockInverseSupremum.value`

```lean
def value (X:PositiveInput):ℝ≥0∞:=inverseSupremum fockFlow regularFockVacuum X.val
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_zero` (proof elided · prova elidida)

```lean
theorem value_zero:value zero=0 := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_scale` (proof elided · prova elidida)

```lean
theorem value_scale (r:ℝ≥0) (X:PositiveInput):
    value (scale r X)=(r:ℝ≥0∞)*value X := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_dual` (proof elided · prova elidida)

```lean
theorem value_dual (s:ℝ) (X:PositiveInput):
    value (positiveDual s X)=ENNReal.ofReal (Real.exp (-s))*value X := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.cut_one_faithful` (proof elided · prova elidida)

```lean
theorem cut_one_faithful (X:PositiveInput):cut 1 X=0 ↔ X.val=0 := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_faithful` (proof elided · prova elidida)

```lean
theorem value_faithful (X:PositiveInput):value X=0 ↔ X.val=0 := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_normal` (proof elided · prova elidida)

```lean
theorem value_normal {i:Type*} [Preorder i] [IsDirectedOrder i] [Nonempty i]
    (A:i→PositiveInput) (S:PositiveInput)
    (hmono:Monotone (fun j=>(A j).val))
    (hlim:∀v,Tendsto (fun j=>(A j).val v) atTop (𝓝 (S.val v))) :
    value S=⨆j,value (A j) := …
```

**theorem** `F1Fecho.CanonicalFockInverseSupremum.value_subadditive` (proof elided · prova elidida)

```lean
theorem value_subadditive (X Y:PositiveInput):value (add X Y) ≤ value X+value Y := …
```

### `TGLExt.F1Fecho394.CanonicalFockMatrixCornerR2` · v406 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockMatrixCornerR2.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R51, 2026-10-16.
> An actual nilpotent and orthogonal corner in the SAME represented Fock core.
> The existing normalized Weyl pair is reused. With A=W(f)+W(f)* and U=W(g),
> U A U*=-A; the vacuum characteristic proves A is nonzero. Uniqueness of the
> positive and negative parts gives U A+ U*=A-. Consequently T=A+ U is nonzero
> and square-zero. Membership is proved inside the actual wedge algebra and
> then transported by the injective fibre representation to the existing core.
> No nonabelian, nilpotent, matrix-corner, type-II, trace or split premise is
> added to the final suppliers. The generic sign-flip lemma has explicit
> hypotheses, all discharged by the concrete Weyl construction below.
> Require EXIT0 and all five public axiom reports.

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.nilpotent_of_sign_flip` (proof elided · prova elidida)

```lean
theorem nilpotent_of_sign_flip {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H) (A U : H →L[ℂ] H)
    (hAm : A ∈ N) (hUm : U ∈ N) (hAs : IsSelfAdjoint A) (hA : A ≠ 0)
    (huL : star U * U = 1) (huR : U * star U = 1)
    (hflip : U * A * star U = -A) :
    ∃ T : H →L[ℂ] H, T ∈ N ∧ T ≠ 0 ∧ T*T = 0 := …
```

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.real_part_selfAdjoint` (proof elided · prova elidida)

```lean
private theorem real_part_selfAdjoint {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (X : H →L[ℂ] H) : IsSelfAdjoint (X+star X) := …
```

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.real_part_flip` (proof elided · prova elidida)

```lean
private theorem real_part_flip {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (X U : H →L[ℂ] H) (hx : U*X*star U = -X) :
    U*(X+star X)*star U = -(X+star X) := …
```

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.positive_corner_from_nilpotent_exists` (proof elided · prova elidida)

```lean
private theorem positive_corner_from_nilpotent_exists {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : VonNeumannAlgebra H)
    (h : ∃ T : H →L[ℂ] H, T ∈ N ∧ T ≠ 0 ∧ T*T = 0) :
    ∃ (e : {B : H →L[ℂ] H // B ∈ N ∧ 0 ≤ B}) (v : N.toStarSubalgebra),
      IsStarProjection e.val ∧ e ≠ ⟨0,N.zero_mem,le_rfl⟩ ∧
      star v.val*v.val = e.val ∧ e.val*v.val = 0 := …
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.fockNormedAddCommGroup`

```lean
private abbrev fockNormedAddCommGroup : NormedAddCommGroup F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.fockInnerProductSpace`

```lean
private abbrev fockInnerProductSpace : InnerProductSpace ℂ F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.fockCompleteSpace`

```lean
private abbrev fockCompleteSpace : CompleteSpace F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.AmbientHilbert`

```lean
private abbrev AmbientHilbert := RegularHilbert F
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientNormedAddCommGroup`

```lean
private abbrev ambientNormedAddCommGroup : NormedAddCommGroup AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientInnerProductSpace`

```lean
private abbrev ambientInnerProductSpace : InnerProductSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientNormedSpace`

```lean
private abbrev ambientNormedSpace : NormedSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientModule`

```lean
private abbrev ambientModule : Module ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientTopologicalSpace`

```lean
private abbrev ambientTopologicalSpace : TopologicalSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientUniformSpace`

```lean
private abbrev ambientUniformSpace : UniformSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientCompleteSpace`

```lean
private abbrev ambientCompleteSpace : CompleteSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientStar`

```lean
private abbrev ambientStar : Star (AmbientHilbert →L[ℂ] AmbientHilbert) := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockMatrixCornerR2.ambientOrder`

```lean
private abbrev ambientOrder : PartialOrder (AmbientHilbert →L[ℂ] AmbientHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := AmbientHilbert)
```

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.weyl_mul_neg` (proof elided · prova elidida)

```lean
private theorem weyl_mul_neg (f : H1) : FieldWeyl.W f * FieldWeyl.W (-f) = 1 := …
```

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.weyl_real_part_ne_zero` (proof elided · prova elidida)

```lean
theorem weyl_real_part_ne_zero (f : H1) : FieldWeyl.W f + star (FieldWeyl.W f) ≠ 0 := …
```

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.wedge_nilpotent_exists` (proof elided · prova elidida)

```lean
theorem wedge_nilpotent_exists : ∃ T : F →L[ℂ] F, T ∈ M ∧ T ≠ 0 ∧ T*T = 0 := …
```

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.core_nilpotent_exists` (proof elided · prova elidida)

```lean
theorem core_nilpotent_exists :
    ∃ T : AmbientHilbert →L[ℂ] AmbientHilbert, T ∈ core ∧ T ≠ 0 ∧ T*T = 0 := …
```

**theorem** `F1Fecho.CanonicalFockMatrixCornerR2.core_matrix_corner` (proof elided · prova elidida)

> The orthogonal corner needed by the finite split, on the unchanged core.

```lean
theorem core_matrix_corner :
    ∃ (e : PositiveInput) (v : core.toStarSubalgebra),
      IsStarProjection e.val ∧ e ≠ zero ∧ star v.val*v.val = e.val ∧ e.val*v.val = 0 := …
```

