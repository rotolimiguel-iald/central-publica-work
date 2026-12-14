<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 82 of 138 · parte 82 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_081.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_083.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.OneParticleDualityR2` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OneParticleDualityR2.lean)

> Exact one-particle symplectic duality for the already constructed standard
> wedge. The reverse inclusion uses the actual self-adjoint TW and its domain;
> no Haag-duality or Fock polar-identification hypothesis is introduced.

**theorem** `F1Fecho.OneParticleDuality.symplectic_tomita_pairing` (proof elided · prova elidida)

```lean
theorem symplectic_tomita_pairing (g : H1)
    (hg : g ∈ KWR.symplComp.toClosedSubmodule) (x : TW.domain) :
    inner ℂ (SW TW Jcandidate x) g = inner ℂ g (x : H1) := …
```

**theorem** `F1Fecho.OneParticleDuality.Jcandidate_of_symplectic` (proof elided · prova elidida)

```lean
theorem Jcandidate_of_symplectic (g : H1)
    (hg : g ∈ KWR.symplComp.toClosedSubmodule) :
    Jcandidate g ∈ KWR.toClosedSubmodule := …
```

**theorem** `F1Fecho.OneParticleDuality.Jcandidate_mem_symplectic_iff` (proof elided · prova elidida)

```lean
theorem Jcandidate_mem_symplectic_iff (g : H1) :
    Jcandidate g ∈ KWR.symplComp.toClosedSubmodule ↔ g ∈ KWR.toClosedSubmodule := …
```

**theorem** `F1Fecho.OneParticleDuality.Jcandidate_image_equals_symplectic` (proof elided · prova elidida)

```lean
theorem Jcandidate_image_equals_symplectic :
    Jcandidate '' (KWR.toClosedSubmodule : Set H1) =
      (KWR.symplComp.toClosedSubmodule : Set H1) := …
```

### `TGLExt.F1Fecho394.OneParticleSymplecticR2` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OneParticleSymplecticR2.lean)

> The existing canonical modular conjugation maps its fixed standard space
> into the symplectic complement. Derived from the self-adjoint half-modular
> operator, with its actual domain; not from a named locality assumption.

**theorem** `F1Fecho.OneParticleSymplectic.TW_on_KWR` (proof elided · prova elidida)

```lean
theorem TW_on_KWR (f : H1) (hf : f ∈ KWR.toClosedSubmodule) :
    ∃ hd : f ∈ TW.domain, TW ⟨f,hd⟩ = Jcandidate f := …
```

**theorem** `F1Fecho.OneParticleSymplectic.Jcandidate_into_symplectic` (proof elided · prova elidida)

```lean
theorem Jcandidate_into_symplectic (g : H1) (hg : g ∈ KWR.toClosedSubmodule) :
    Jcandidate g ∈ KWR.symplComp.toClosedSubmodule := …
```

### `TGLExt.F1Fecho394.OrbitalContractionAnalyticR1` · v393 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalContractionAnalyticR1.lean)

> The actual orbital multiplier exp(i z p.a) on the massless H1.
> For Im z>=0 it is contractive. The lower half-plane value is set to zero;
> only holomorphy above and continuity on the closed upper half-plane are used.

**def** `F1Fecho.OrbitalContraction.boundedWeight`

```lean
def boundedWeight {X : Type*} [MeasurableSpace X] (μ : Measure X)
    (u : X → ℂ) (hu : Measurable u) (hn : ∀ x, ‖u x‖ ≤ 1) : Lp ℂ ∞ μ :=
  (memLp_top_of_bound hu.aestronglyMeasurable 1 (ae_of_all _ hn)).toLp u
```

**def** `F1Fecho.OrbitalContraction.boundedMultiplier`

```lean
def boundedMultiplier {X E : Type*} [MeasurableSpace X]
    [NormedAddCommGroup E] [NormedSpace ℂ E] (μ : Measure X)
    (u : X → ℂ) (hu : Measurable u) (hn : ∀ x, ‖u x‖ ≤ 1) :
    Lp E 2 μ →L[ℂ] Lp E 2 μ :=
  (ContinuousLinearMap.lsmul ℂ ℂ).holderL μ ∞ 2 2 (boundedWeight μ u hu hn)
```

**theorem** `F1Fecho.OrbitalContraction.boundedMultiplier_ae` (proof elided · prova elidida)

```lean
theorem boundedMultiplier_ae {X E : Type*} [MeasurableSpace X]
    [NormedAddCommGroup E] [NormedSpace ℂ E] (μ : Measure X)
    (u : X → ℂ) (hu : Measurable u) (hn : ∀ x, ‖u x‖ ≤ 1) (f : Lp E 2 μ) :
    boundedMultiplier μ u hu hn f =ᵐ[μ] fun x => u x • f x := …
```

**theorem** `F1Fecho.OrbitalContraction.boundedMultiplier_norm` (proof elided · prova elidida)

```lean
theorem boundedMultiplier_norm {X E : Type*} [MeasurableSpace X]
    [NormedAddCommGroup E] [NormedSpace ℂ E] (μ : Measure X)
    (u : X → ℂ) (hu : Measurable u) (hn : ∀ x, ‖u x‖ ≤ 1) :
    ‖boundedMultiplier (E := E) μ u hu hn‖ ≤ 1 := …
```

**theorem** `F1Fecho.OrbitalContraction.energy_nonneg` (proof elided · prova elidida)

```lean
theorem energy_nonneg (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (x : MomentumCoordinates) :
    0 ≤ orbitPairing a (shellMomentum 0 x) := …
```

**def** `F1Fecho.OrbitalContraction.V`

```lean
def V (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (z : ℂ) : H1 →L[ℂ] H1 :=
  if hz : 0 ≤ z.im then
    boundedMultiplier (orbitalMeasure 0) (fun x => spectralPhase z (orbitPairing a (shellMomentum 0 x)))
      (spectralPhase_measurable _ (orbitalEnergy_measurable 0 a) z)
      (fun x => spectralPhase_norm_le_one z _ hz (energy_nonneg a ha x))
  else 0
```

**theorem** `F1Fecho.OrbitalContraction.V_norm` (proof elided · prova elidida)

```lean
theorem V_norm (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (z : ℂ) : ‖V a ha z‖ ≤ 1 := …
```

**theorem** `F1Fecho.OrbitalContraction.V_ae` (proof elided · prova elidida)

```lean
theorem V_ae (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (z : ℂ) (hz : 0 ≤ z.im) (f : H1) :
    V a ha z f =ᵐ[orbitalMeasure 0]
      fun x => spectralPhase z (orbitPairing a (shellMomentum 0 x)) • f x := …
```

**theorem** `F1Fecho.OrbitalContraction.V_boundary` (proof elided · prova elidida)

```lean
theorem V_boundary (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (t : ℝ) (f : H1) :
    V a ha t f = U1 (t • a) f := …
```

**theorem** `F1Fecho.OrbitalContraction.density_integral` (proof elided · prova elidida)

```lean
theorem density_integral (a : Fin 4 → ℝ) (ha : a ∈ forwardCone)
    (z : ℂ) (hz : 0 ≤ z.im) (f : H1) :
    spectralIntegral (stateDensityMeasure (orbitalMeasure 0) f)
      (fun x => orbitPairing a (shellMomentum 0 x)) z = inner ℂ f (V a ha z f) := …
```

**theorem** `F1Fecho.OrbitalContraction.diagonal_analytic` (proof elided · prova elidida)

```lean
theorem diagonal_analytic (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (f : H1) :
    DiffContOnCl ℂ (fun z => inner ℂ f (V a ha z f)) upperHalf := …
```

**theorem** `F1Fecho.OrbitalContraction.coefficient_polarization` (proof elided · prova elidida)

```lean
theorem coefficient_polarization (T : H1 →L[ℂ] H1) (x y : H1) :
    inner ℂ x (T y) = (inner ℂ (x+y) (T (x+y)) - inner ℂ (x-y) (T (x-y)) -
      Complex.I*inner ℂ (x+Complex.I • y) (T (x+Complex.I • y)) +
      Complex.I*inner ℂ (x-Complex.I • y) (T (x-Complex.I • y))) / 4 := …
```

**theorem** `F1Fecho.OrbitalContraction.coefficient_analytic` (proof elided · prova elidida)

```lean
theorem coefficient_analytic (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (f g : H1) :
    DiffContOnCl ℂ (fun z => inner ℂ f (V a ha z g)) upperHalf := …
```

### `TGLExt.F1Fecho394.OrbitalGeneratedCovarianceR3` · v393 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalGeneratedCovarianceR3.lean)

> Strong continuity and exact translation covariance for the generated
> scalar Lorentz representation. The matrix-subtype topology is used, not a
> topology transported from words. No helicity phase or global net is inferred.

**instance** `F1Fecho.OrbitalSpatial.lorentzMatrixTopology`

```lean
instance lorentzMatrixTopology : TopologicalSpace LorentzGrp := by
  unfold LorentzGrp
  infer_instance
```

**def** `F1Fecho.OrbitalSpatial.generatedPullbackMap`

```lean
def generatedPullbackMap (L : generatedLorentz) : C(MomentumCoordinates,MomentumCoordinates) :=
  ⟨shellAction (L⁻¹).val,shellAction_continuous _⟩
```

**theorem** `F1Fecho.OrbitalSpatial.generatedPullbackMap_continuous` (proof elided · prova elidida)

```lean
theorem generatedPullbackMap_continuous : Continuous generatedPullbackMap := …
```

**theorem** `F1Fecho.OrbitalSpatial.generatedUnitary_strongly_continuous` (proof elided · prova elidida)

```lean
theorem generatedUnitary_strongly_continuous (f : H1) :
    Continuous (fun L : generatedLorentz => generatedUnitary L f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.orbitPairing_lorentz` (proof elided · prova elidida)

```lean
theorem orbitPairing_lorentz (L : LorentzGrp) (a b : Fin 4 → ℝ) :
    orbitPairing (L.val.mulVec a) (L.val.mulVec b)=orbitPairing a b := …
```

**theorem** `F1Fecho.OrbitalSpatial.lorentz_mul_inverse_apply` (proof elided · prova elidida)

```lean
theorem lorentz_mul_inverse_apply (L : LorentzGrp) (a : Fin 4 → ℝ) :
    L.val.mulVec ((L⁻¹).val.mulVec a)=a := …
```

**theorem** `F1Fecho.OrbitalSpatial.orbitPairing_lorentz_inverse` (proof elided · prova elidida)

```lean
theorem orbitPairing_lorentz_inverse (L : LorentzGrp) (a b : Fin 4 → ℝ) :
    orbitPairing a ((L⁻¹).val.mulVec b)=orbitPairing (L.val.mulVec a) b := …
```

**theorem** `F1Fecho.OrbitalSpatial.generatedPhase_ae` (proof elided · prova elidida)

```lean
theorem generatedPhase_ae (L : generatedLorentz) (a : Fin 4 → ℝ) :
    (fun p => orbitalPhase 0 a (shellAction (L⁻¹).val p)) =ᵐ[orbitalMeasure 0]
      orbitalPhase 0 (L.val.val.mulVec a) := …
```

**theorem** `F1Fecho.OrbitalSpatial.generatedUnitary_U1` (proof elided · prova elidida)

```lean
theorem generatedUnitary_U1 (L : generatedLorentz) (a : Fin 4 → ℝ) (f : H1) :
    generatedUnitary L (U1 a f)=U1 (L.val.val.mulVec a) (generatedUnitary L f) := …
```

**def** `F1Fecho.OrbitalSpatial.generatedPoincare`

```lean
def generatedPoincare (a : Fin 4 → ℝ) (L : generatedLorentz) : PoincareGroup := ⟨a,L.val⟩
```

**theorem** `F1Fecho.OrbitalSpatial.generatedPoincare_mul` (proof elided · prova elidida)

```lean
theorem generatedPoincare_mul (a b : Fin 4 → ℝ) (L M : generatedLorentz) :
    generatedPoincare a L*generatedPoincare b M=
      generatedPoincare (a+L.val.val.mulVec b) (L*M) := …
```

**def** `F1Fecho.OrbitalSpatial.generatedPoincareH1`

```lean
def generatedPoincareH1 (a : Fin 4 → ℝ) (L : generatedLorentz) : H1≃ₗᵢ[ℂ]H1 :=
  (generatedUnitary L).trans (U1 a)
```

**theorem** `F1Fecho.OrbitalSpatial.generatedPoincareH1_mul` (proof elided · prova elidida)

```lean
theorem generatedPoincareH1_mul (a b : Fin 4 → ℝ) (L M : generatedLorentz) (f : H1) :
    generatedPoincareH1 (a+L.val.val.mulVec b) (L*M) f=
      generatedPoincareH1 a L (generatedPoincareH1 b M f) := …
```

### `TGLExt.F1Fecho394.OrbitalGeneratedMeasureR2` · v393 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalGeneratedMeasureR2.lean)

> The actual subgroup generated by spatial orthogonal matrices and the
> longitudinal boost has a measure-preserving mass-shell action. No assertion
> that this subgroup exhausts the future Lorentz group is made here.

**def** `F1Fecho.OrbitalSpatial.momentumOf`

```lean
def momentumOf (a : Fin 4 → ℝ) : MomentumCoordinates := (![a 2,a 3],a 1)
```

**theorem** `F1Fecho.OrbitalSpatial.momentumOf_shell` (proof elided · prova elidida)

```lean
theorem momentumOf_shell (p : MomentumCoordinates) : momentumOf (shellMomentum 0 p)=p := …
```

**theorem** `F1Fecho.OrbitalSpatial.shell_injective` (proof elided · prova elidida)

```lean
theorem shell_injective : Function.Injective (shellMomentum 0) := …
```

**def** `F1Fecho.OrbitalSpatial.ShellLift`

```lean
def ShellLift (L : LorentzGrp) (r : MomentumCoordinates → MomentumCoordinates) : Prop :=
  MeasurePreserving r (orbitalMeasure 0) (orbitalMeasure 0) ∧
    ∀ᵐ p ∂orbitalMeasure 0, shellMomentum 0 (r p)=L.val.mulVec (shellMomentum 0 p)
```

**def** `F1Fecho.OrbitalSpatial.HasShellLift`

```lean
def HasShellLift (L : LorentzGrp) : Prop := ∃ r, ShellLift L r
```

**theorem** `F1Fecho.OrbitalSpatial.shellLift_unique` (proof elided · prova elidida)

```lean
theorem shellLift_unique {L : LorentzGrp} {r s : MomentumCoordinates → MomentumCoordinates}
    (hr : ShellLift L r) (hs : ShellLift L s) : r=ᵐ[orbitalMeasure 0] s := …
```

**theorem** `F1Fecho.OrbitalSpatial.shellLift_one` (proof elided · prova elidida)

```lean
theorem shellLift_one : ShellLift 1 id := …
```

**theorem** `F1Fecho.OrbitalSpatial.shellLift_mul` (proof elided · prova elidida)

```lean
theorem shellLift_mul {L M : LorentzGrp}
    {r s : MomentumCoordinates → MomentumCoordinates}
    (hr : ShellLift L r) (hs : ShellLift M s) : ShellLift (L*M) (r∘s) := …
```

**theorem** `F1Fecho.OrbitalSpatial.hasShellLift_mul` (proof elided · prova elidida)

```lean
theorem hasShellLift_mul {L M : LorentzGrp} (hL : HasShellLift L)
    (hM : HasShellLift M) : HasShellLift (L*M) := …
```

**def** `F1Fecho.OrbitalSpatial.shellAdmissible`

```lean
def shellAdmissible : Subgroup LorentzGrp where
  carrier := {L | HasShellLift L ∧ HasShellLift L⁻¹}
  one_mem' := by
    change HasShellLift 1 ∧ HasShellLift (1 : LorentzGrp)⁻¹
    rw [inv_one]
    exact ⟨⟨id,shellLift_one⟩,⟨id,shellLift_one⟩⟩
  mul_mem' := by
    intro L M hL hM
    exact ⟨hasShellLift_mul hL.1 hM.1,by simpa only [_root_.mul_inv_rev] using hasShellLift_mul hM.2 hL.2⟩
  inv_mem' := by
    intro L hL
    exact ⟨hL.2,by simpa only [inv_inv] using hL.1⟩
```

**theorem** `F1Fecho.OrbitalSpatial.shell_spatial` (proof elided · prova elidida)

```lean
theorem shell_spatial (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (p : MomentumCoordinates) :
    shellMomentum 0 (spatialAction Q p)=
      (spatialMatrix Q).mulVec (shellMomentum 0 p) := …
```

**theorem** `F1Fecho.OrbitalSpatial.shellLift_spatial` (proof elided · prova elidida)

```lean
theorem shellLift_spatial (q : SpatialOrthogonal) :
    ShellLift (orthogonalLorentzHom q) (spatialAction (Unitary.linearIsometryEquiv q)) := …
```

**theorem** `F1Fecho.OrbitalSpatial.shell_boost_ae` (proof elided · prova elidida)

```lean
theorem shell_boost_ae (s : ℝ) :
    ∀ᵐ p ∂orbitalMeasure 0, shellMomentum 0 (coordinateBoost 0 s p)=
      (theBoost s).val.mulVec (shellMomentum 0 p) := …
```

**theorem** `F1Fecho.OrbitalSpatial.shellLift_boost` (proof elided · prova elidida)

```lean
theorem shellLift_boost (s : ℝ) : ShellLift (theBoost s) (coordinateBoost 0 s) := …
```

**theorem** `F1Fecho.OrbitalSpatial.theBoost_zero_eq` (proof elided · prova elidida)

```lean
theorem theBoost_zero_eq : theBoost 0=(1 : LorentzGrp) := …
```

**theorem** `F1Fecho.OrbitalSpatial.theBoost_inv_eq` (proof elided · prova elidida)

```lean
theorem theBoost_inv_eq (s : ℝ) : (theBoost s)⁻¹=theBoost (-s) := …
```

**def** `F1Fecho.OrbitalSpatial.orbitalGenerators`

```lean
def orbitalGenerators : Set LorentzGrp :=
  Set.range orthogonalLorentzHom ∪ Set.range theBoost
```

**def** `F1Fecho.OrbitalSpatial.generatedLorentz`

```lean
def generatedLorentz : Subgroup LorentzGrp := Subgroup.closure orbitalGenerators
```

**theorem** `F1Fecho.OrbitalSpatial.generators_admissible` (proof elided · prova elidida)

```lean
theorem generators_admissible : orbitalGenerators ⊆ shellAdmissible := …
```

**theorem** `F1Fecho.OrbitalSpatial.generated_admissible` (proof elided · prova elidida)

```lean
theorem generated_admissible : generatedLorentz ≤ shellAdmissible := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatial_mem_generated` (proof elided · prova elidida)

```lean
theorem spatial_mem_generated (q : SpatialOrthogonal) : orthogonalLorentzHom q ∈ generatedLorentz := …
```

**theorem** `F1Fecho.OrbitalSpatial.boost_mem_generated` (proof elided · prova elidida)

```lean
theorem boost_mem_generated (s : ℝ) : theBoost s ∈ generatedLorentz := …
```

### `TGLExt.F1Fecho394.OrbitalGeneratedUnitaryR3` · v393 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalGeneratedUnitaryR3.lean)

> A scalar unitary representation of the actual generated Lorentz subgroup.
> The pullback is the explicit spatial projection of L^{-1}p on the mass shell;
> it does not depend on a word in generators or on a selected lift witness.

**def** `F1Fecho.OrbitalSpatial.shellAction`

```lean
def shellAction (L : LorentzGrp) (p : MomentumCoordinates) : MomentumCoordinates :=
  momentumOf (L.val.mulVec (shellMomentum 0 p))
```

**theorem** `F1Fecho.OrbitalSpatial.shellAction_continuous` (proof elided · prova elidida)

```lean
theorem shellAction_continuous (L : LorentzGrp) : Continuous (shellAction L) := …
```

**theorem** `F1Fecho.OrbitalSpatial.shellAction_eq_lift` (proof elided · prova elidida)

```lean
theorem shellAction_eq_lift {L : LorentzGrp} {r : MomentumCoordinates → MomentumCoordinates}
    (hr : ShellLift L r) : shellAction L=ᵐ[orbitalMeasure 0] r := …
```

**theorem** `F1Fecho.OrbitalSpatial.shellAction_lift` (proof elided · prova elidida)

```lean
theorem shellAction_lift (L : generatedLorentz) : ShellLift L.val (shellAction L.val) := …
```

**theorem** `F1Fecho.OrbitalSpatial.shellAction_one_ae` (proof elided · prova elidida)

```lean
theorem shellAction_one_ae : shellAction 1=ᵐ[orbitalMeasure 0] id := …
```

**theorem** `F1Fecho.OrbitalSpatial.shellAction_mul_ae` (proof elided · prova elidida)

```lean
theorem shellAction_mul_ae (L M : generatedLorentz) :
    shellAction (L*M).val=ᵐ[orbitalMeasure 0] shellAction L.val ∘ shellAction M.val := …
```

**def** `F1Fecho.OrbitalSpatial.generatedPullback`

```lean
def generatedPullback (L : generatedLorentz) : H1 →ₗᵢ[ℂ] H1 :=
  Lp.compMeasurePreservingₗᵢ ℂ (shellAction (L⁻¹).val) (shellAction_lift L⁻¹).1
```

**theorem** `F1Fecho.OrbitalSpatial.generatedPullback_ae` (proof elided · prova elidida)

```lean
theorem generatedPullback_ae (L : generatedLorentz) (f : H1) :
    generatedPullback L f=ᵐ[orbitalMeasure 0] fun p => f (shellAction (L⁻¹).val p) := …
```

**theorem** `F1Fecho.OrbitalSpatial.generatedPullback_one` (proof elided · prova elidida)

```lean
theorem generatedPullback_one (f : H1) : generatedPullback 1 f=f := …
```

**theorem** `F1Fecho.OrbitalSpatial.generatedPullback_mul` (proof elided · prova elidida)

```lean
theorem generatedPullback_mul (L M : generatedLorentz) (f : H1) :
    generatedPullback (L*M) f=generatedPullback L (generatedPullback M f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.generatedPullback_inverse` (proof elided · prova elidida)

```lean
theorem generatedPullback_inverse (L : generatedLorentz) (f : H1) :
    generatedPullback L (generatedPullback L⁻¹ f)=f := …
```

**def** `F1Fecho.OrbitalSpatial.generatedUnitary`

```lean
def generatedUnitary (L : generatedLorentz) : H1≃ₗᵢ[ℂ]H1 :=
  LinearIsometryEquiv.ofLinearIsometry (generatedPullback L)
    (generatedPullback L⁻¹).toLinearMap
    (by apply LinearMap.ext; intro f; exact generatedPullback_inverse L f)
    (by
      apply LinearMap.ext
      intro f
      change generatedPullback L⁻¹ (generatedPullback L f)=f
      simpa only [inv_inv] using generatedPullback_inverse L⁻¹ f)
```

**theorem** `F1Fecho.OrbitalSpatial.generatedUnitary_apply` (proof elided · prova elidida)

```lean
theorem generatedUnitary_apply (L : generatedLorentz) (f : H1) :
    generatedUnitary L f=generatedPullback L f := …
```

**def** `F1Fecho.OrbitalSpatial.generatedUnitaryHom`

```lean
def generatedUnitaryHom : generatedLorentz →* (H1≃ₗᵢ[ℂ]H1) where
  toFun := generatedUnitary
  map_one' := by apply LinearIsometryEquiv.ext; intro f; exact generatedPullback_one f
  map_mul' L M := by apply LinearIsometryEquiv.ext; intro f; exact generatedPullback_mul L M f
```

**theorem** `F1Fecho.OrbitalSpatial.generatedUnitary_ae` (proof elided · prova elidida)

```lean
theorem generatedUnitary_ae (L : generatedLorentz) (f : H1) :
    generatedUnitary L f=ᵐ[orbitalMeasure 0] fun p => f (shellAction (L⁻¹).val p) := …
```

**def** `F1Fecho.OrbitalSpatial.generatedSpatial`

```lean
def generatedSpatial (q : SpatialOrthogonal) : generatedLorentz :=
  ⟨orthogonalLorentzHom q,spatial_mem_generated q⟩
```

**def** `F1Fecho.OrbitalSpatial.generatedBoost`

```lean
def generatedBoost (s : ℝ) : generatedLorentz := ⟨theBoost s,boost_mem_generated s⟩
```

**theorem** `F1Fecho.OrbitalSpatial.generatedUnitary_spatial` (proof elided · prova elidida)

```lean
theorem generatedUnitary_spatial (q : SpatialOrthogonal) (f : H1) :
    generatedUnitary (generatedSpatial q) f=scalarOrthogonalH1 q f := …
```

**theorem** `F1Fecho.OrbitalSpatial.generatedUnitary_boost` (proof elided · prova elidida)

```lean
theorem generatedUnitary_boost (s : ℝ) (f : H1) :
    generatedUnitary (generatedBoost s) f=B0 s f := …
```

### `TGLExt.F1Fecho394.OrbitalLocalFinitenessR2` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalLocalFinitenessR2.lean)

> Local finiteness of the unchanged massless orbital measure, including
> the integrable singularity at zero momentum. No regularity is assumed.

**theorem** `F1Fecho.OrbitalSpatial.momentum_norm_le_energy` (proof elided · prova elidida)

```lean
theorem momentum_norm_le_energy (p : MomentumCoordinates) :
    ‖p‖ ≤ energy (transverseMass 0 p.1) p.2 := …
```

**def** `F1Fecho.OrbitalSpatial.masslessDensity`

```lean
def masslessDensity (p : MomentumCoordinates) : ℝ :=
  1 / energy (transverseMass 0 p.1) p.2
```

**theorem** `F1Fecho.OrbitalSpatial.masslessDensity_bound` (proof elided · prova elidida)

```lean
theorem masslessDensity_bound (p : MomentumCoordinates) :
    ‖masslessDensity p‖ ≤ 1 * ‖p‖ ^ (-(1 : ℝ)) := …
```

**theorem** `F1Fecho.OrbitalSpatial.masslessDensity_locallyIntegrable` (proof elided · prova elidida)

```lean
theorem masslessDensity_locallyIntegrable : LocallyIntegrable masslessDensity momentumMeasure := …
```

**instance** `F1Fecho.OrbitalSpatial.orbital_zero_finiteOnCompacts`

```lean
instance orbital_zero_finiteOnCompacts : IsFiniteMeasureOnCompacts (orbitalMeasure 0) := by
  constructor
  intro K hK
  rw [orbitalMeasure,withDensity_apply _ hK.measurableSet]
  exact (hasFiniteIntegral_iff_ofReal (Filter.Eventually.of_forall
    (fun p => by change 0 ≤ 1 / energy (transverseMass 0 p.1) p.2; unfold energy; positivity))).mp
      (masslessDensity_locallyIntegrable.integrableOn_isCompact hK).hasFiniteIntegral
```

**instance** `F1Fecho.OrbitalSpatial.orbital_zero_locallyFinite`

```lean
instance orbital_zero_locallyFinite : IsLocallyFiniteMeasure (orbitalMeasure 0) := inferInstance
```

**instance** `F1Fecho.OrbitalSpatial.orbital_zero_innerRegular`

```lean
instance orbital_zero_innerRegular : (orbitalMeasure 0).InnerRegularCompactLTTop := inferInstance
```

### `TGLExt.F1Fecho394.OrbitalOrientedBoostR1` · v393 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalOrientedBoostR1.lean)

> Conjugate the paid longitudinal boost by every scalar spatial rotation.
> Each resulting one-parameter group acts on the same H1 and has the actual
> conjugate Lorentz action on translations. This is not yet a representation
> of every Lorentz element, and has no photon Wigner phase.

**theorem** `F1Fecho.OrbitalSpatial.scalarSpatialH1_symm` (proof elided · prova elidida)

```lean
theorem scalarSpatialH1_symm (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (f : H1) :
    (scalarSpatialH1 Q).symm f=scalarSpatialH1 Q.symm f := …
```

**theorem** `F1Fecho.OrbitalSpatial.scalarSpatialH1_U1` (proof elided · prova elidida)

```lean
theorem scalarSpatialH1_U1 (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (a : Fin 4 → ℝ) (f : H1) :
    scalarSpatialH1 Q (U1 a f)=U1 (spatialSpacetime Q a) (scalarSpatialH1 Q f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.B0_U1` (proof elided · prova elidida)

```lean
theorem B0_U1 (s : ℝ) (a : Fin 4 → ℝ) (f : H1) :
    B0 s (U1 a f)=U1 (wedgeBoostMap s a) (B0 s f) := …
```

**def** `F1Fecho.OrbitalSpatial.orientedBoost`

```lean
def orientedBoost (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (s : ℝ) : H1≃ₗᵢ[ℂ]H1 :=
  ((scalarSpatialH1 Q).symm.trans (B0 s)).trans (scalarSpatialH1 Q)
```

**theorem** `F1Fecho.OrbitalSpatial.orientedBoost_apply` (proof elided · prova elidida)

```lean
theorem orientedBoost_apply (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (s : ℝ) (f : H1) :
    orientedBoost Q s f=scalarSpatialH1 Q (B0 s ((scalarSpatialH1 Q).symm f)) := …
```

**theorem** `F1Fecho.OrbitalSpatial.orientedBoost_zero` (proof elided · prova elidida)

```lean
theorem orientedBoost_zero (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (f : H1) :
    orientedBoost Q 0 f=f := …
```

**theorem** `F1Fecho.OrbitalSpatial.orientedBoost_add` (proof elided · prova elidida)

```lean
theorem orientedBoost_add (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (s t : ℝ) (f : H1) :
    orientedBoost Q (s+t) f=orientedBoost Q s (orientedBoost Q t f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.orientedBoost_continuous` (proof elided · prova elidida)

```lean
theorem orientedBoost_continuous (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (f : H1) :
    Continuous (fun s => orientedBoost Q s f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.orientedBoost_U1` (proof elided · prova elidida)

```lean
theorem orientedBoost_U1 (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (s : ℝ)
    (a : Fin 4 → ℝ) (f : H1) :
    orientedBoost Q s (U1 a f)=
      U1 (spatialSpacetime Q (wedgeBoostMap s (spatialSpacetime Q.symm a)))
        (orientedBoost Q s f) := …
```

**def** `F1Fecho.OrbitalSpatial.orientedLorentz`

```lean
def orientedLorentz (q : SpatialOrthogonal) (s : ℝ) : LorentzGrp :=
  orthogonalLorentzHom q * theBoost s * (orthogonalLorentzHom q)⁻¹
```

**theorem** `F1Fecho.OrbitalSpatial.orientedLorentz_apply` (proof elided · prova elidida)

```lean
theorem orientedLorentz_apply (q : SpatialOrthogonal) (s : ℝ) (a : Fin 4 → ℝ) :
    (orientedLorentz q s).val.mulVec a=
      spatialSpacetime (Unitary.linearIsometryEquiv q)
        (wedgeBoostMap s (spatialSpacetime (Unitary.linearIsometryEquiv q).symm a)) := …
```

**theorem** `F1Fecho.OrbitalSpatial.orientedBoost_U1_actualLorentz` (proof elided · prova elidida)

```lean
theorem orientedBoost_U1_actualLorentz (q : SpatialOrthogonal) (s : ℝ)
    (a : Fin 4 → ℝ) (f : H1) :
    orientedBoost (Unitary.linearIsometryEquiv q) s (U1 a f)=
      U1 ((orientedLorentz q s).val.mulVec a)
        (orientedBoost (Unitary.linearIsometryEquiv q) s f) := …
```

### `TGLExt.F1Fecho394.OrbitalSpatialContinuityR1` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalSpatialContinuityR1.lean)

> Strong continuity of the scalar orbital orthogonal-group action on the
> original massless H1. The group carries its existing operator-norm topology.
> This supplies no Wigner helicity phase.

**theorem** `F1Fecho.OrbitalSpatial.spatialChart_continuous` (proof elided · prova elidida)

```lean
theorem spatialChart_continuous : Continuous spatialChart := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialChart_symm_continuous` (proof elided · prova elidida)

```lean
theorem spatialChart_symm_continuous : Continuous spatialChart.symm := …
```

**abbrev** `F1Fecho.OrbitalSpatial.SpatialOrthogonal`

```lean
abbrev SpatialOrthogonal := unitary (Spatial →L[ℝ] Spatial)
```

**def** `F1Fecho.OrbitalSpatial.rotationPullbackMap`

```lean
def rotationPullbackMap (q : SpatialOrthogonal) : C(MomentumCoordinates,MomentumCoordinates) :=
  ⟨spatialAction (Unitary.linearIsometryEquiv q).symm, by
    change Continuous (fun p => spatialChart.symm ((star (q : Spatial →L[ℝ] Spatial)) (spatialChart p)))
    exact spatialChart_symm_continuous.comp
      ((star (q : Spatial →L[ℝ] Spatial)).continuous.comp spatialChart_continuous)⟩
```

**theorem** `F1Fecho.OrbitalSpatial.rotationPullbackMap_continuous` (proof elided · prova elidida)

```lean
theorem rotationPullbackMap_continuous : Continuous rotationPullbackMap := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialUnitary_strongly_continuous` (proof elided · prova elidida)

```lean
theorem spatialUnitary_strongly_continuous (f : Lp E 2 (orbitalMeasure 0)) :
    Continuous (fun q : SpatialOrthogonal => spatialUnitary 0 (Unitary.linearIsometryEquiv q) f) := …
```

**def** `F1Fecho.OrbitalSpatial.scalarOrthogonalH1`

```lean
def scalarOrthogonalH1 (q : SpatialOrthogonal) :
    TGLExt.ImportedSQ.H1 ≃ₗᵢ[ℂ] TGLExt.ImportedSQ.H1 :=
  scalarSpatialH1 (Unitary.linearIsometryEquiv q)
```

**theorem** `F1Fecho.OrbitalSpatial.scalarOrthogonalH1_strongly_continuous` (proof elided · prova elidida)

```lean
theorem scalarOrthogonalH1_strongly_continuous (f : TGLExt.ImportedSQ.H1) :
    Continuous (fun q => scalarOrthogonalH1 q f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.scalarOrthogonalH1_one` (proof elided · prova elidida)

```lean
theorem scalarOrthogonalH1_one (f : TGLExt.ImportedSQ.H1) : scalarOrthogonalH1 1 f=f := …
```

**theorem** `F1Fecho.OrbitalSpatial.scalarOrthogonalH1_mul` (proof elided · prova elidida)

```lean
theorem scalarOrthogonalH1_mul (q r : SpatialOrthogonal) (f : TGLExt.ImportedSQ.H1) :
    scalarOrthogonalH1 (q*r) f=scalarOrthogonalH1 q (scalarOrthogonalH1 r f) := …
```

### `TGLExt.F1Fecho394.OrbitalSpatialCovarianceR2` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalSpatialCovarianceR2.lean)

> Translation covariance for every scalar spatial orthogonal transformation
> on the unchanged massless H1. Helicity transport is a separate obligation.

**def** `F1Fecho.OrbitalSpatial.spacetimeSpatial`

```lean
def spacetimeSpatial (a : Fin 4 → ℝ) : Spatial := spatialChart (![a 2,a 3],a 1)
```

**def** `F1Fecho.OrbitalSpatial.spatialSpacetime`

```lean
def spatialSpacetime (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (a : Fin 4 → ℝ) : Fin 4 → ℝ :=
  let p := spatialAction Q (![a 2,a 3],a 1)
  ![a 0,p.2,p.1 0,p.1 1]
```

**theorem** `F1Fecho.OrbitalSpatial.spacetimeSpatial_rotation` (proof elided · prova elidida)

```lean
theorem spacetimeSpatial_rotation (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (a : Fin 4 → ℝ) :
    spacetimeSpatial (spatialSpacetime Q a)=Q (spacetimeSpatial a) := …
```

**theorem** `F1Fecho.OrbitalSpatial.orbitPairing_shell_spatial` (proof elided · prova elidida)

```lean
theorem orbitPairing_shell_spatial (m : ℝ) (a : Fin 4 → ℝ) (p : MomentumCoordinates) :
    orbitPairing a (shellMomentum m p)=
      a 0 * energy (transverseMass m p.1) p.2 - inner ℝ (spacetimeSpatial a) (spatialChart p) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatial_orbitalPhase` (proof elided · prova elidida)

```lean
theorem spatial_orbitalPhase (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (m : ℝ)
    (a : Fin 4 → ℝ) (p : MomentumCoordinates) :
    orbitalPhase m a (spatialAction Q.symm p)=orbitalPhase m (spatialSpacetime Q a) p := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialUnitary_translation_covariance` (proof elided · prova elidida)

```lean
theorem spatialUnitary_translation_covariance (Q : Spatial ≃ₗᵢ[ℝ] Spatial)
    (m : ℝ) (a : Fin 4 → ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    spatialUnitary m Q (orbitalTranslation m a f)=
      orbitalTranslation m (spatialSpacetime Q a) (spatialUnitary m Q f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.scalarOrthogonalH1_U1` (proof elided · prova elidida)

```lean
theorem scalarOrthogonalH1_U1 (q : SpatialOrthogonal) (a : Fin 4 → ℝ)
    (f : TGLExt.ImportedSQ.H1) :
    scalarOrthogonalH1 q (TGLExt.ImportedSQ.U1 a f)=
      TGLExt.ImportedSQ.U1 (spatialSpacetime (Unitary.linearIsometryEquiv q) a)
        (scalarOrthogonalH1 q f) := …
```

### `TGLExt.F1Fecho394.OrbitalSpatialLorentzR2` · v393 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalSpatialLorentzR2.lean)

> The scalar spatial transformations are actual elements of the existing
> LorentzGrp. This does not extend them to arbitrary Lorentz transformations.

**theorem** `F1Fecho.OrbitalSpatial.spatialChart_add` (proof elided · prova elidida)

```lean
theorem spatialChart_add (p r : MomentumCoordinates) :
    spatialChart (p+r)=spatialChart p+spatialChart r := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialChart_smul` (proof elided · prova elidida)

```lean
theorem spatialChart_smul (c : ℝ) (p : MomentumCoordinates) :
    spatialChart (c • p)=c • spatialChart p := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_add` (proof elided · prova elidida)

```lean
theorem spatialAction_add (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (p r : MomentumCoordinates) :
    spatialAction Q (p+r)=spatialAction Q p+spatialAction Q r := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_smul` (proof elided · prova elidida)

```lean
theorem spatialAction_smul (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (c : ℝ) (p : MomentumCoordinates) :
    spatialAction Q (c • p)=c • spatialAction Q p := …
```

**def** `F1Fecho.OrbitalSpatial.spatialSpacetimeLinear`

```lean
def spatialSpacetimeLinear (Q : Spatial ≃ₗᵢ[ℝ] Spatial) :
    (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ) where
  toFun := spatialSpacetime Q
  map_add' a b := by
    have hp : (![(a+b) 2,(a+b) 3],(a+b) 1)=
        (![a 2,a 3],a 1)+(![b 2,b 3],b 1) := by
      apply Prod.ext
      · funext i; fin_cases i <;> rfl
      · rfl
    unfold spatialSpacetime
    rw [hp,spatialAction_add]
    funext i
    fin_cases i <;> rfl
  map_smul' c a := by
    have hp : (![(c • a) 2,(c • a) 3],(c • a) 1)=c • (![a 2,a 3],a 1) := by
      apply Prod.ext
      · funext i; fin_cases i <;> rfl
      · rfl
    unfold spatialSpacetime
    rw [hp,spatialAction_smul]
    funext i
    fin_cases i <;> rfl
```

**theorem** `F1Fecho.OrbitalSpatial.orbitPairing_spatial` (proof elided · prova elidida)

```lean
theorem orbitPairing_spatial (a b : Fin 4 → ℝ) :
    orbitPairing a b=a 0*b 0-inner ℝ (spacetimeSpatial a) (spacetimeSpatial b) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialSpacetime_pairing` (proof elided · prova elidida)

```lean
theorem spatialSpacetime_pairing (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (a b : Fin 4 → ℝ) :
    orbitPairing (spatialSpacetime Q a) (spatialSpacetime Q b)=orbitPairing a b := …
```

**theorem** `F1Fecho.OrbitalSpatial.orbitPairing_eq_eta` (proof elided · prova elidida)

```lean
theorem orbitPairing_eq_eta (a b : Fin 4 → ℝ) :
    orbitPairing a b=dotProduct a (eta4.mulVec b) := …
```

**def** `F1Fecho.OrbitalSpatial.spatialMatrix`

```lean
def spatialMatrix (Q : Spatial ≃ₗᵢ[ℝ] Spatial) : Matrix (Fin 4) (Fin 4) ℝ :=
  LinearMap.toMatrix' (spatialSpacetimeLinear Q)
```

**theorem** `F1Fecho.OrbitalSpatial.spatialMatrix_mulVec` (proof elided · prova elidida)

```lean
theorem spatialMatrix_mulVec (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (a : Fin 4 → ℝ) :
    (spatialMatrix Q).mulVec a=spatialSpacetime Q a := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialMatrix_isLorentz` (proof elided · prova elidida)

```lean
theorem spatialMatrix_isLorentz (Q : Spatial ≃ₗᵢ[ℝ] Spatial) : IsLorentz (spatialMatrix Q) := …
```

**def** `F1Fecho.OrbitalSpatial.spatialLorentz`

```lean
def spatialLorentz (Q : Spatial ≃ₗᵢ[ℝ] Spatial) : LorentzGrp :=
  ⟨spatialMatrix Q,spatialMatrix_isLorentz Q⟩
```

**theorem** `F1Fecho.OrbitalSpatial.spatialLorentz_time` (proof elided · prova elidida)

```lean
theorem spatialLorentz_time (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (a : Fin 4 → ℝ) :
    ((spatialLorentz Q).val.mulVec a) 0=a 0 := …
```

### `TGLExt.F1Fecho394.OrbitalSpatialMeasureR1` · v393 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalSpatialMeasureR1.lean)

> Spatial orthogonal transformations preserve the existing orbital measure.
> The auxiliary Euclidean chart is only a coordinate identification: neither the
> orbitalMeasure nor H1 is replaced. This is the scalar orbital part; no Wigner
> helicity phase, full Lorentz representation or global localization is claimed.

**abbrev** `F1Fecho.OrbitalSpatial.Spatial`

```lean
abbrev Spatial := WithLp 2 (EuclideanSpace ℝ (Fin 2) × ℝ)
```

**def** `F1Fecho.OrbitalSpatial.spatialChart`

```lean
def spatialChart : MomentumCoordinates ≃ᵐ Spatial :=
  (MeasurableEquiv.prodCongr (MeasurableEquiv.toLp 2 Transverse)
    (MeasurableEquiv.refl ℝ)).trans
      (MeasurableEquiv.toLp 2 (EuclideanSpace ℝ (Fin 2) × ℝ))
```

**theorem** `F1Fecho.OrbitalSpatial.spatialChart_preserving` (proof elided · prova elidida)

```lean
theorem spatialChart_preserving : MeasurePreserving spatialChart momentumMeasure volume := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialChart_norm_sq` (proof elided · prova elidida)

```lean
theorem spatialChart_norm_sq (p : MomentumCoordinates) :
    ‖spatialChart p‖^2 = p.1 0^2+p.1 1^2+p.2^2 := …
```

**theorem** `F1Fecho.OrbitalSpatial.energy_spatialChart` (proof elided · prova elidida)

```lean
theorem energy_spatialChart (m : ℝ) (p : MomentumCoordinates) :
    energy (transverseMass m p.1) p.2 = Real.sqrt (m^2+‖spatialChart p‖^2) := …
```

**def** `F1Fecho.OrbitalSpatial.spatialAction`

```lean
def spatialAction (Q : Spatial ≃ₗᵢ[ℝ] Spatial) :
    MomentumCoordinates ≃ᵐ MomentumCoordinates :=
  spatialChart.trans (Q.toMeasurableEquiv.trans spatialChart.symm)
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_chart` (proof elided · prova elidida)

```lean
theorem spatialAction_chart (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (p : MomentumCoordinates) :
    spatialChart (spatialAction Q p) = Q (spatialChart p) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_volume` (proof elided · prova elidida)

```lean
theorem spatialAction_volume (Q : Spatial ≃ₗᵢ[ℝ] Spatial) :
    MeasurePreserving (spatialAction Q) momentumMeasure momentumMeasure := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_energy` (proof elided · prova elidida)

```lean
theorem spatialAction_energy (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (m : ℝ) (p : MomentumCoordinates) :
    energy (transverseMass m (spatialAction Q p).1) (spatialAction Q p).2 =
      energy (transverseMass m p.1) p.2 := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_weight` (proof elided · prova elidida)

```lean
theorem spatialAction_weight (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (m : ℝ) (p : MomentumCoordinates) :
    orbitalWeight m (spatialAction Q p) = orbitalWeight m p := …
```

**theorem** `F1Fecho.OrbitalSpatial.preserving_withDensity` (proof elided · prova elidida)

```lean
theorem preserving_withDensity {X : Type*} [MeasurableSpace X]
    (μ : Measure X) (r : X→X) (hr : MeasurePreserving r μ μ)
    (w : X→ℝ≥0∞) (hw : Measurable w) (hi : ∀x,w (r x)=w x) :
    MeasurePreserving r (μ.withDensity w) (μ.withDensity w) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_orbital` (proof elided · prova elidida)

```lean
theorem spatialAction_orbital (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (m : ℝ) :
    MeasurePreserving (spatialAction Q) (orbitalMeasure m) (orbitalMeasure m) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_refl` (proof elided · prova elidida)

```lean
theorem spatialAction_refl (p : MomentumCoordinates) :
    spatialAction (LinearIsometryEquiv.refl ℝ Spatial) p = p := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_trans` (proof elided · prova elidida)

```lean
theorem spatialAction_trans (Q R : Spatial ≃ₗᵢ[ℝ] Spatial) (p : MomentumCoordinates) :
    spatialAction (Q.trans R) p = spatialAction R (spatialAction Q p) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialAction_inverse` (proof elided · prova elidida)

```lean
theorem spatialAction_inverse (Q : Spatial ≃ₗᵢ[ℝ] Spatial) (p : MomentumCoordinates) :
    spatialAction Q.symm (spatialAction Q p) = p := …
```

### `TGLExt.F1Fecho394.OrbitalSpatialPoincareR2` · v393 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalSpatialPoincareR2.lean)

> A concrete spatial subgroup of the existing PoincareGroup, represented
> on the original H1. Arbitrary boosts and helicity phases remain separate.

**theorem** `F1Fecho.OrbitalSpatial.spacetime_ext` (proof elided · prova elidida)

```lean
theorem spacetime_ext {a b : Fin 4 → ℝ} (h0 : a 0=b 0)
    (hs : spacetimeSpatial a=spacetimeSpatial b) : a=b := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialSpacetime_refl` (proof elided · prova elidida)

```lean
theorem spatialSpacetime_refl (a : Fin 4 → ℝ) :
    spatialSpacetime (LinearIsometryEquiv.refl ℝ Spatial) a=a := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialSpacetime_trans` (proof elided · prova elidida)

```lean
theorem spatialSpacetime_trans (Q R : Spatial ≃ₗᵢ[ℝ] Spatial) (a : Fin 4 → ℝ) :
    spatialSpacetime (Q.trans R) a=spatialSpacetime R (spatialSpacetime Q a) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialMatrix_refl` (proof elided · prova elidida)

```lean
theorem spatialMatrix_refl : spatialMatrix (LinearIsometryEquiv.refl ℝ Spatial)=1 := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialMatrix_trans` (proof elided · prova elidida)

```lean
theorem spatialMatrix_trans (Q R : Spatial ≃ₗᵢ[ℝ] Spatial) :
    spatialMatrix (Q.trans R)=spatialMatrix R*spatialMatrix Q := …
```

**def** `F1Fecho.OrbitalSpatial.orthogonalLorentzHom`

```lean
def orthogonalLorentzHom : SpatialOrthogonal →* LorentzGrp where
  toFun q := spatialLorentz (Unitary.linearIsometryEquiv q)
  map_one' := by
    apply Subtype.ext
    change spatialMatrix (Unitary.linearIsometryEquiv (1 : SpatialOrthogonal))=1
    have h : Unitary.linearIsometryEquiv (1 : SpatialOrthogonal)=LinearIsometryEquiv.refl ℝ Spatial := by
      ext x; rfl
    rw [h,spatialMatrix_refl]
  map_mul' q r := by
    apply Subtype.ext
    change spatialMatrix (Unitary.linearIsometryEquiv (q*r))=
      spatialMatrix (Unitary.linearIsometryEquiv q)*spatialMatrix (Unitary.linearIsometryEquiv r)
    have h : Unitary.linearIsometryEquiv (q*r)=
        (Unitary.linearIsometryEquiv r).trans (Unitary.linearIsometryEquiv q) := by
      ext x; rfl
    rw [h,spatialMatrix_trans]
```

**def** `F1Fecho.OrbitalSpatial.spatialPoincare`

```lean
def spatialPoincare (a : Fin 4 → ℝ) (q : SpatialOrthogonal) : PoincareGroup :=
  ⟨a,orthogonalLorentzHom q⟩
```

**theorem** `F1Fecho.OrbitalSpatial.spatialPoincare_mul` (proof elided · prova elidida)

```lean
theorem spatialPoincare_mul (a b : Fin 4 → ℝ) (q r : SpatialOrthogonal) :
    spatialPoincare a q*spatialPoincare b r=
      spatialPoincare (a+spatialSpacetime (Unitary.linearIsometryEquiv q) b) (q*r) := …
```

**def** `F1Fecho.OrbitalSpatial.spatialPoincareH1`

```lean
def spatialPoincareH1 (a : Fin 4 → ℝ) (q : SpatialOrthogonal) : H1≃ₗᵢ[ℂ]H1 :=
  (scalarOrthogonalH1 q).trans (U1 a)
```

**theorem** `F1Fecho.OrbitalSpatial.spatialPoincareH1_mul` (proof elided · prova elidida)

```lean
theorem spatialPoincareH1_mul (a b : Fin 4 → ℝ) (q r : SpatialOrthogonal) (f : H1) :
    spatialPoincareH1 (a+spatialSpacetime (Unitary.linearIsometryEquiv q) b) (q*r) f=
      spatialPoincareH1 a q (spatialPoincareH1 b r f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialPoincareH1_one` (proof elided · prova elidida)

```lean
theorem spatialPoincareH1_one (f : H1) : spatialPoincareH1 0 1 f=f := …
```

### `TGLExt.F1Fecho394.OrbitalSpatialUnitaryR3` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/OrbitalSpatialUnitaryR3.lean)

> The scalar spatial action on the very same orbital L2 space. The inverse
> map in pullback gives the usual active-action convention. Helicity cocycles
> are not supplied by this construction.

**def** `F1Fecho.OrbitalSpatial.spatialIsometry`

```lean
def spatialIsometry (m : ℝ) (Q : Spatial ≃ₗᵢ[ℝ] Spatial) :
    Lp E 2 (orbitalMeasure m) →ₗᵢ[ℂ] Lp E 2 (orbitalMeasure m) :=
  Lp.compMeasurePreservingₗᵢ ℂ (spatialAction Q.symm) (spatialAction_orbital Q.symm m)
```

**theorem** `F1Fecho.OrbitalSpatial.spatialIsometry_inverse` (proof elided · prova elidida)

```lean
theorem spatialIsometry_inverse (m : ℝ) (Q : Spatial ≃ₗᵢ[ℝ] Spatial)
    (f : Lp E 2 (orbitalMeasure m)) :
    spatialIsometry m Q.symm (spatialIsometry m Q f) = f := …
```

**def** `F1Fecho.OrbitalSpatial.spatialUnitary`

```lean
def spatialUnitary (m : ℝ) (Q : Spatial ≃ₗᵢ[ℝ] Spatial) :
    Lp E 2 (orbitalMeasure m) ≃ₗᵢ[ℂ] Lp E 2 (orbitalMeasure m) :=
  LinearIsometryEquiv.ofLinearIsometry (spatialIsometry m Q)
    (spatialIsometry m Q.symm).toLinearMap
    (by
      apply LinearMap.ext
      intro f
      change spatialIsometry m Q (spatialIsometry m Q.symm f) = f
      simpa only [LinearIsometryEquiv.symm_symm] using spatialIsometry_inverse m Q.symm f)
    (by apply LinearMap.ext; intro f; exact spatialIsometry_inverse m Q f)
```

**theorem** `F1Fecho.OrbitalSpatial.spatialUnitary_ae` (proof elided · prova elidida)

```lean
theorem spatialUnitary_ae (m : ℝ) (Q : Spatial ≃ₗᵢ[ℝ] Spatial)
    (f : Lp E 2 (orbitalMeasure m)) :
    (spatialUnitary m Q f : MomentumCoordinates → E) =ᵐ[orbitalMeasure m]
      fun p => f (spatialAction Q.symm p) := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialUnitary_refl` (proof elided · prova elidida)

```lean
theorem spatialUnitary_refl (m : ℝ) :
    spatialUnitary (E := E) m (LinearIsometryEquiv.refl ℝ Spatial) =
      LinearIsometryEquiv.refl ℂ _ := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialUnitary_trans` (proof elided · prova elidida)

```lean
theorem spatialUnitary_trans (m : ℝ) (Q R : Spatial ≃ₗᵢ[ℝ] Spatial) :
    spatialUnitary (E := E) m (Q.trans R) =
      (spatialUnitary m Q).trans (spatialUnitary m R) := …
```

**def** `F1Fecho.OrbitalSpatial.scalarSpatialH1`

> This action is on the unchanged canonical H1, not an isomorphic replacement.

```lean
def scalarSpatialH1 (Q : Spatial ≃ₗᵢ[ℝ] Spatial) :
    TGLExt.ImportedSQ.H1 ≃ₗᵢ[ℂ] TGLExt.ImportedSQ.H1 := spatialUnitary 0 Q
```

### `TGLExt.F1Fecho394.PairClosedTomitaR2` · v393 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PairClosedTomitaR2.lean)

> Generic reuse of ClosedTomitaOperator.lean on the actual pair graph.
> The graph is closed here and its domain is constructed. Functionality is an
> explicit argument, supplied by the commuting cyclic algebra theorem. This
> does not assert that its polar conjugation or modular group is a given one.

**theorem** `F1Fecho.PairTomita.graph_zero` (proof elided · prova elidida)

```lean
theorem graph_zero : (0,0) ∈ graph M Ω := …
```

**theorem** `F1Fecho.PairTomita.graph_add` (proof elided · prova elidida)

```lean
theorem graph_add {p q : H × H} (hp : p ∈ graph M Ω) (hq : q ∈ graph M Ω) :
    p+q ∈ graph M Ω := …
```

**theorem** `F1Fecho.PairTomita.graph_conj_smul` (proof elided · prova elidida)

```lean
theorem graph_conj_smul (c : ℂ) {p : H × H} (hp : p ∈ graph M Ω) :
    (c • p.1, (starRingEnd ℂ c) • p.2) ∈ graph M Ω := …
```

**theorem** `F1Fecho.PairTomita.graph_swap` (proof elided · prova elidida)

```lean
theorem graph_swap {p : H × H} (hp : p ∈ graph M Ω) : p.swap ∈ graph M Ω := …
```

**theorem** `F1Fecho.PairTomita.closed_graph_add` (proof elided · prova elidida)

```lean
theorem closed_graph_add {p q : H × H}
    (hp : p ∈ closure (graph M Ω)) (hq : q ∈ closure (graph M Ω)) :
    p+q ∈ closure (graph M Ω) := …
```

**theorem** `F1Fecho.PairTomita.closed_graph_conj_smul` (proof elided · prova elidida)

```lean
theorem closed_graph_conj_smul (c : ℂ) {p : H × H}
    (hp : p ∈ closure (graph M Ω)) :
    (c • p.1, (starRingEnd ℂ c) • p.2) ∈ closure (graph M Ω) := …
```

**theorem** `F1Fecho.PairTomita.closed_graph_swap` (proof elided · prova elidida)

```lean
theorem closed_graph_swap {p : H × H} (hp : p ∈ closure (graph M Ω)) :
    p.swap ∈ closure (graph M Ω) := …
```

**def** `F1Fecho.PairTomita.closedDomain`

```lean
def closedDomain (M : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω : H) : Submodule ℂ H where
  carrier := {x | ∃ y, (x,y) ∈ closure (graph M Ω)}
  zero_mem' := ⟨0,subset_closure graph_zero⟩
  add_mem' := by
    rintro x z ⟨y,hy⟩ ⟨w,hw⟩
    exact ⟨y+w,closed_graph_add hy hw⟩
  smul_mem' := by
    rintro c x ⟨y,hy⟩
    exact ⟨(starRingEnd ℂ c) • y,closed_graph_conj_smul c hy⟩
```

**def** `F1Fecho.PairTomita.closedValue`

```lean
def closedValue (x : closedDomain M Ω) : H := Classical.choose x.property
```

**theorem** `F1Fecho.PairTomita.closedValue_graph` (proof elided · prova elidida)

```lean
theorem closedValue_graph (x : closedDomain M Ω) :
    ((x : H), closedValue x) ∈ closure (graph M Ω) := …
```

**def** `F1Fecho.PairTomita.closedTomita`

```lean
def closedTomita
    (hf : ∀ x y z : H, (x,y) ∈ closure (graph M Ω) → (x,z) ∈ closure (graph M Ω) → y=z) :
    closedDomain M Ω →ₛₗ[starRingEnd ℂ] H where
  toFun := closedValue
  map_add' x z := by
    apply hf ((x+z : closedDomain M Ω) : H)
    · exact closedValue_graph (x+z)
    · exact closed_graph_add (closedValue_graph x) (closedValue_graph z)
  map_smul' c x := by
    apply hf ((c • x : closedDomain M Ω) : H)
    · exact closedValue_graph (c • x)
    · exact closed_graph_conj_smul c (closedValue_graph x)
```

**theorem** `F1Fecho.PairTomita.closedTomita_graph` (proof elided · prova elidida)

```lean
theorem closedTomita_graph (x : closedDomain M Ω) :
    ((x : H),closedTomita hf x) ∈ closure (graph M Ω) := …
```

**theorem** `F1Fecho.PairTomita.closedTomita_graph_eq` (proof elided · prova elidida)

```lean
theorem closedTomita_graph_eq :
    Set.range (fun x : closedDomain M Ω => ((x : H),closedTomita hf x)) = closure (graph M Ω) := …
```

**theorem** `F1Fecho.PairTomita.closedTomita_isClosed` (proof elided · prova elidida)

```lean
theorem closedTomita_isClosed :
    IsClosed (Set.range (fun x : closedDomain M Ω => ((x : H),closedTomita hf x))) := …
```

**theorem** `F1Fecho.PairTomita.closedDomain_dense` (proof elided · prova elidida)

```lean
theorem closedDomain_dense
    (hM : Dense ((fun a : H →L[ℂ] H => a Ω) '' (M : Set (H →L[ℂ] H)))) :
    Dense (closedDomain M Ω : Set H) := …
```

**theorem** `F1Fecho.PairTomita.closedTomita_maps_domain` (proof elided · prova elidida)

```lean
theorem closedTomita_maps_domain (x : closedDomain M Ω) :
    closedTomita hf x ∈ closedDomain M Ω := …
```

**theorem** `F1Fecho.PairTomita.closedTomita_involutive` (proof elided · prova elidida)

```lean
theorem closedTomita_involutive (x : closedDomain M Ω) :
    closedTomita hf ⟨closedTomita hf x,closedTomita_maps_domain hf x⟩ = x := …
```

**theorem** `F1Fecho.PairTomita.algebra_vector_mem_domain` (proof elided · prova elidida)

```lean
theorem algebra_vector_mem_domain {a : H →L[ℂ] H} (ha : a ∈ M) :
    a Ω ∈ closedDomain M Ω := …
```

**theorem** `F1Fecho.PairTomita.closedTomita_extends_adjoint` (proof elided · prova elidida)

```lean
theorem closedTomita_extends_adjoint {a : H →L[ℂ] H} (ha : a ∈ M) :
    closedTomita hf ⟨a Ω,algebra_vector_mem_domain ha⟩ = (star a) Ω := …
```

### `TGLExt.F1Fecho394.PairTomitaClosabilityR2` · v393 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PairTomitaClosabilityR2.lean)

> Generic reuse of the pairing/closure argument in TomitaClosability.lean.
> The old proof is for TowerHilbert; this adapter accepts a commuting cyclic pair
> and uses exactly the existing pairTomitaGraph. It does not assert its polar data.

**def** `F1Fecho.PairTomita.orbit`

```lean
def orbit : Submodule ℂ H where
  carrier := (fun a : H →L[ℂ] H => a Ω) '' (M : Set (H →L[ℂ] H))
  zero_mem' := ⟨0,M.zero_mem,rfl⟩
  add_mem' := by
    rintro x y ⟨a,ha,rfl⟩ ⟨b,hb,rfl⟩
    exact ⟨a+b,M.add_mem ha hb,rfl⟩
  smul_mem' := by
    rintro c x ⟨a,ha,rfl⟩
    exact ⟨c • a,M.smul_mem ha c,rfl⟩
```

**theorem** `F1Fecho.PairTomita.span_orbit` (proof elided · prova elidida)

```lean
theorem span_orbit :
    Submodule.span ℂ ((fun a : H →L[ℂ] H => a Ω) '' (M : Set (H →L[ℂ] H))) = orbit M Ω := …
```

**theorem** `F1Fecho.PairTomita.dense_orbit_of_dense_span` (proof elided · prova elidida)

```lean
theorem dense_orbit_of_dense_span
    (h : Dense ((Submodule.span ℂ ((fun a : H →L[ℂ] H => a Ω) ''
      (M : Set (H →L[ℂ] H)))) : Set H)) :
    Dense ((fun a : H →L[ℂ] H => a Ω) '' (M : Set (H →L[ℂ] H))) := …
```

**abbrev** `F1Fecho.PairTomita.graph`

```lean
abbrev graph := ORDEM016.D6.pairTomitaGraph M Ω
```

**theorem** `F1Fecho.PairTomita.pairing` (proof elided · prova elidida)

```lean
theorem pairing {a b : H →L[ℂ] H} (ha : a ∈ M) (hb : b ∈ N) :
    inner ℂ ((star a) Ω) (b Ω) = inner ℂ ((star b) Ω) (a Ω) := …
```

**theorem** `F1Fecho.PairTomita.closure_pairing` (proof elided · prova elidida)

```lean
theorem closure_pairing {p : H × H} (hp : p ∈ closure (graph M Ω))
    {b : H →L[ℂ] H} (hb : b ∈ N) :
    inner ℂ p.2 (b Ω) = inner ℂ ((star b) Ω) p.1 := …
```

**theorem** `F1Fecho.PairTomita.closure_functional` (proof elided · prova elidida)

```lean
theorem closure_functional (x y z : H) (hy : (x,y) ∈ closure (graph M Ω))
    (hz : (x,z) ∈ closure (graph M Ω)) : y = z := …
```

**theorem** `F1Fecho.PairTomita.closure_vertical` (proof elided · prova elidida)

```lean
theorem closure_vertical (y : H) (hy : (0,y) ∈ closure (graph M Ω)) : y = 0 := …
```

**theorem** `F1Fecho.PairTomita.domain_dense` (proof elided · prova elidida)

```lean
theorem domain_dense (hM : Dense ((fun a : H →L[ℂ] H => a Ω) '' (M : Set (H →L[ℂ] H)))) :
    Dense (Prod.fst '' graph M Ω) := …
```

### `TGLExt.F1Fecho394.PairedExponentialClosureR4` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PairedExponentialClosureR4.lean)

> Closed-span membership from two-coordinate analytic polarization.
> Hahn-Banach is applied to the quotient of the actual closed submodule.

**theorem** `F1Fecho.PairedExponential.mem_closed_of_functionals` (proof elided · prova elidida)

```lean
private theorem mem_closed_of_functionals {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    (L : Submodule ℂ E) (hL : IsClosed (L : Set E)) (x : E)
    (hx : ∀ l : E →L[ℂ] ℂ, (∀ y ∈ L, l y = 0) → l x = 0) : x ∈ L := …
```

**theorem** `F1Fecho.PairedExponential.functional_pair` (proof elided · prova elidida)

```lean
private theorem functional_pair (l : (F × F) →L[ℂ] ℂ) :
    ∃ v w : F, ∀ x y : F, l (x,y) = inner ℂ v x + inner ℂ w y := …
```

**def** `F1Fecho.PairedExponential.pairCore`

```lean
def pairCore (K : Submodule ℝ H1) (A : H1 → H1) : Submodule ℂ (F × F) :=
  Submodule.span ℂ ((fun x => (exponential x,exponential (A x))) '' (K : Set H1))
```

**theorem** `F1Fecho.PairedExponential.complexification_pair_mem_closure` (proof elided · prova elidida)

```lean
theorem complexification_pair_mem_closure (K : Submodule ℝ H1) (A : H1 → H1)
    (hadd : ∀ x y, A (x+y) = A x + A y)
    (hreal : ∀ (t : ℝ) x, A (t•x) = t•A x)
    (x y : H1) (hx : x ∈ K) (hy : y ∈ K) :
    (exponential (x+Complex.I•y),exponential (A x+Complex.I•A y)) ∈
      (pairCore K A).topologicalClosure := …
```

**theorem** `F1Fecho.PairedExponential.pair_ray_zero` (proof elided · prova elidida)

```lean
theorem pair_ray_zero (v w : F) (x y : H1)
    (hv : ∀ t : ℝ, inner ℂ v (exponential ((t:ℂ)•x)) +
      inner ℂ w (exponential ((t:ℂ)•y)) = 0) (z : ℂ) :
    inner ℂ v (exponential (z•x)) + inner ℂ w (exponential (z•y)) = 0 := …
```

**theorem** `F1Fecho.PairedExponential.complex_ray_mem_closed` (proof elided · prova elidida)

```lean
theorem complex_ray_mem_closed (L : Submodule ℂ (F × F)) (hL : IsClosed (L : Set (F × F)))
    (x y : H1) (hr : ∀ t : ℝ, (exponential ((t:ℂ)•x),exponential ((t:ℂ)•y)) ∈ L)
    (z : ℂ) : (exponential (z•x),exponential (z•y)) ∈ L := …
```

### `TGLExt.F1Fecho394.PairedExponentialPolarizationR3` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PairedExponentialPolarizationR3.lean)

> Analytic polarization in both graph coordinates, on the same Fock.
> This lemma is about graph closure, not merely totality in the first coordinate.

**def** `F1Fecho.PairedExponential.pairCoefficient`

```lean
def pairCoefficient (v w : F) (x y : H1) (n : ℕ) : ℂ :=
  coefficient v x n + coefficient w y n
```

**theorem** `F1Fecho.PairedExponential.pair_scalar_series` (proof elided · prova elidida)

```lean
theorem pair_scalar_series (v w : F) (x y : H1) (z : ℂ) :
    HasSum (fun n => z^n * pairCoefficient v w x y n)
      (inner ℂ v (exponential (z•x)) + inner ℂ w (exponential (z•y))) := …
```

**theorem** `F1Fecho.PairedExponential.pair_coefficients_zero` (proof elided · prova elidida)

```lean
theorem pair_coefficients_zero (v w : F)
    (hv : ∀ x ∈ K, inner ℂ v (exponential x) + inner ℂ w (exponential (A x)) = 0)
    (x : H1) (hx : x ∈ K) (n : ℕ) : pairCoefficient v w x (A x) n = 0 := …
```

**theorem** `F1Fecho.PairedExponential.pair_pure_zero` (proof elided · prova elidida)

```lean
theorem pair_pure_zero (v w : F)
    (hv : ∀ x ∈ K, inner ℂ v (exponential x) + inner ℂ w (exponential (A x)) = 0)
    (x : H1) (hx : x ∈ K) (n : ℕ) :
    inner ℂ (v n) (pureTensor n x) + inner ℂ (w n) (pureTensor n (A x)) = 0 := …
```

**theorem** `F1Fecho.PairedExponential.pair_pure_zero_complexification` (proof elided · prova elidida)

```lean
theorem pair_pure_zero_complexification (v w : F)
    (hv : ∀ x ∈ K, inner ℂ v (exponential x) + inner ℂ w (exponential (A x)) = 0)
    (x y : H1) (hx : x ∈ K) (hy : y ∈ K) (n : ℕ) :
    inner ℂ (v n) (pureTensor n (x+Complex.I•y)) +
      inner ℂ (w n) (pureTensor n (A x+Complex.I•A y)) = 0 := …
```

**theorem** `F1Fecho.PairedExponential.pair_orthogonal_complexification` (proof elided · prova elidida)

```lean
theorem pair_orthogonal_complexification (v w : F)
    (hv : ∀ x ∈ K, inner ℂ v (exponential x) + inner ℂ w (exponential (A x)) = 0)
    (x y : H1) (hx : x ∈ K) (hy : y ∈ K) :
    inner ℂ v (exponential (x+Complex.I•y)) +
      inner ℂ w (exponential (A x+Complex.I•A y)) = 0 := …
```

### `TGLExt.F1Fecho394.PartialSquareClosedR3` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PartialSquareClosedR3.lean)

> Closedness of the genuine square of a closed symmetric partial operator.
> The proof controls the middle graph coordinate by Cauchy--Schwarz and uses
> completeness; ordinary density is not substituted for graph closedness.

**def** `F1Fecho.PartialSquare.middle`

```lean
def middle (T : H →ₗ.[ℂ] H) : (square T).domain →ₗ[ℂ] H := T.toFun.comp (input T)
```

**theorem** `F1Fecho.PartialSquare.middle_norm_sq_le` (proof elided · prova elidida)

```lean
theorem middle_norm_sq_le (T : H →ₗ.[ℂ] H) (hs : T.IsFormalAdjoint T)
    (x : (square T).domain) : ‖middle T x‖^2 ≤ ‖(x:H)‖ * ‖square T x‖ := …
```

**theorem** `F1Fecho.PartialSquare.square_graph_iff_two` (proof elided · prova elidida)

```lean
theorem square_graph_iff_two (T : H →ₗ.[ℂ] H) (x y : H) :
    (x,y) ∈ (square T).graph ↔ ∃ z : H, (x,z) ∈ T.graph ∧ (z,y) ∈ T.graph := …
```

**theorem** `F1Fecho.PartialSquare.square_formalAdjoint` (proof elided · prova elidida)

```lean
theorem square_formalAdjoint (T : H →ₗ.[ℂ] H) (hs : T.IsFormalAdjoint T) :
    (square T).IsFormalAdjoint (square T) := …
```

**theorem** `F1Fecho.PartialSquare.square_closed` (proof elided · prova elidida)

```lean
theorem square_closed (T : H →ₗ.[ℂ] H) (hc : T.IsClosed) (hs : T.IsFormalAdjoint T) :
    (square T).IsClosed := …
```

### `TGLExt.F1Fecho394.PartialSquareGraphR2` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PartialSquareGraphR2.lean)

> The exact composition domain and graph of a partial operator square,
> reusing the canonical partialSquareDomain. No selfadjointness of the square
> or imaginary power identification is asserted by this algebraic lemma.

**def** `F1Fecho.PartialSquare.input`

```lean
def input (T : H →ₗ.[ℂ] H) : partialSquareDomain T →ₗ[ℂ] T.domain :=
  Submodule.inclusion (fun _ h => h.choose)
```

**def** `F1Fecho.PartialSquare.square`

```lean
def square (T : H →ₗ.[ℂ] H) : H →ₗ.[ℂ] H where
  domain := partialSquareDomain T
  toFun := T.toFun.comp ((T.toFun.comp (input T)).codRestrict
    T.domain (fun x => x.property.choose_spec))
```

**theorem** `F1Fecho.PartialSquare.square_graph_iff` (proof elided · prova elidida)

```lean
theorem square_graph_iff (T : H →ₗ.[ℂ] H) (x y : H) :
    (x,y) ∈ (square T).graph ↔
      ∃ hx : x ∈ T.domain, ∃ hTx : T ⟨x,hx⟩ ∈ T.domain, T ⟨T ⟨x,hx⟩,hTx⟩ = y := …
```

**theorem** `F1Fecho.PartialSquare.square_graph_iff_tomita_comp` (proof elided · prova elidida)

```lean
theorem square_graph_iff_tomita_comp (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J) (x y : H) :
    (x,y) ∈ (square T).graph ↔
      ∃ hx : x ∈ T.domain,
        ∃ hSx : genericTomita T J ⟨x,hx⟩ ∈ (genericTomitaAdjoint T J).domain,
          genericTomitaAdjoint T J ⟨genericTomita T J ⟨x,hx⟩,hSx⟩ = y := …
```

**theorem** `F1Fecho.PartialSquare.square_energy` (proof elided · prova elidida)

```lean
theorem square_energy (T : H →ₗ.[ℂ] H) (hs : T.IsFormalAdjoint T)
    (x : (square T).domain) :
    (inner ℂ (x:H) (square T x)).re = ‖T ⟨x,x.property.choose⟩‖^2 := …
```

### `TGLExt.F1Fecho394.PositiveRegularizedRootR3` · v393 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/PositiveRegularizedRootR3.lean)

> The regularized positive root of a prescribed positive selfadjoint operator.
> Constructs L = D (1+D²)⁻¹ and proves L = sqrt(R(1-R)); no polar identity is input.

**def** `F1Fecho.PositiveRegularized.R`

```lean
def R : H →L[ℂ] H := selfadjointSquareResolvent D hs
```

**theorem** `F1Fecho.PositiveRegularized.R_mem` (proof elided · prova elidida)

```lean
theorem R_mem (x : H) : R D hs x ∈ D.domain := …
```

**def** `F1Fecho.PositiveRegularized.input`

```lean
def input : H →ₗ[ℂ] D.domain := (R D hs).toLinearMap.codRestrict D.domain (R_mem D hs)
```

**theorem** `F1Fecho.PositiveRegularized.image_mem` (proof elided · prova elidida)

```lean
theorem image_mem (x : H) : D (input D hs x) ∈ D.domain := …
```

**def** `F1Fecho.PositiveRegularized.second`

```lean
def second (x : H) : D.domain := ⟨D (input D hs x),image_mem D hs x⟩
```

**theorem** `F1Fecho.PositiveRegularized.equation` (proof elided · prova elidida)

```lean
theorem equation (x : H) : R D hs x + D (second D hs x) = x := …
```

**theorem** `F1Fecho.PositiveRegularized.image_bound` (proof elided · prova elidida)

```lean
theorem image_bound (x : H) : ‖D (input D hs x)‖ ≤ ‖x‖ := …
```

**def** `F1Fecho.PositiveRegularized.L`

```lean
def L : H →L[ℂ] H := (D.toFun.comp (input D hs)).mkContinuous 1 (by
  intro x
  change ‖D (input D hs x)‖ ≤ 1 * ‖x‖
  rw [one_mul]
  exact image_bound D hs x)
```

**theorem** `F1Fecho.PositiveRegularized.L_symmetric` (proof elided · prova elidida)

```lean
theorem L_symmetric : (L D hs).IsSymmetric := …
```

**theorem** `F1Fecho.PositiveRegularized.L_selfadjoint` (proof elided · prova elidida)

```lean
theorem L_selfadjoint : IsSelfAdjoint (L D hs) := …
```

**theorem** `F1Fecho.PositiveRegularized.L_nonneg` (proof elided · prova elidida)

```lean
theorem L_nonneg : 0 ≤ L D hs := …
```

**theorem** `F1Fecho.PositiveRegularized.L_square` (proof elided · prova elidida)

```lean
theorem L_square : L D hs * L D hs = resolventDampingOperator (R D hs) := …
```

**theorem** `F1Fecho.PositiveRegularized.sqrt_damping` (proof elided · prova elidida)

```lean
theorem sqrt_damping : CFC.sqrt (resolventDampingOperator (R D hs)) = L D hs := …
```

**theorem** `F1Fecho.PositiveRegularized.regularized_graph` (proof elided · prova elidida)

```lean
theorem regularized_graph (x : H) :
    (R D hs x,CFC.sqrt (resolventDampingOperator (R D hs)) x) ∈ D.graph := …
```

### `TGLExt.F1Fecho394.RealSubspaceTotalityR5` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RealSubspaceTotalityR5.lean)

> Exponential totality over a real subspace is proved from density of its
> complex span. This supplies a wedge-specific density theorem; it does not
> identify the Tomita operator of a von Neumann algebra.

**def** `F1Fecho.WedgeExponential.complexification`

```lean
def complexification (K : Submodule ℝ H1) : Submodule ℂ H1 where …
```

**theorem** `F1Fecho.WedgeExponential.complexification_eq_span` (proof elided · prova elidida)

```lean
theorem complexification_eq_span (K : Submodule ℝ H1) :
    complexification K = Submodule.span ℂ (K : Set H1) := …
```

**theorem** `F1Fecho.WedgeExponential.pure_inner_zero_on_complexification` (proof elided · prova elidida)

```lean
theorem pure_inner_zero_on_complexification (K : Submodule ℝ H1) (v : F)
    (hv : ∀ x ∈ K, inner ℂ v (exponential x) = 0) (n : ℕ)
    (z : H1) (hz : z ∈ complexification K) :
    inner ℂ (v n) (pureTensor n z) = 0 := …
```

**theorem** `F1Fecho.WedgeExponential.exponential_real_subspace_orthogonal_zero` (proof elided · prova elidida)

```lean
theorem exponential_real_subspace_orthogonal_zero (K : Submodule ℝ H1)
    (hK : (Submodule.span ℂ (K : Set H1)).topologicalClosure = ⊤)
    (v : F) (hv : ∀ x ∈ K, inner ℂ v (exponential x) = 0) : v = 0 := …
```

**theorem** `F1Fecho.WedgeExponential.exponential_real_subspace_total` (proof elided · prova elidida)

```lean
theorem exponential_real_subspace_total (K : Submodule ℝ H1)
    (hK : (Submodule.span ℂ (K : Set H1)).topologicalClosure = ⊤) :
    (Submodule.span ℂ (exponential '' (K : Set H1))).topologicalClosure = ⊤ := …
```

**theorem** `F1Fecho.WedgeExponential.standard_complex_span_dense` (proof elided · prova elidida)

```lean
theorem standard_complex_span_dense (K : StandardSubspace H1) :
    (Submodule.span ℂ (K.toClosedSubmodule : Set H1)).topologicalClosure = ⊤ := …
```

**theorem** `F1Fecho.WedgeExponential.standard_exponential_total` (proof elided · prova elidida)

```lean
theorem standard_exponential_total (K : StandardSubspace H1) :
    (Submodule.span ℂ (exponential '' (K.toClosedSubmodule : Set H1))).topologicalClosure = ⊤ := …
```

**theorem** `F1Fecho.WedgeExponential.canonical_wedge_exponential_total` (proof elided · prova elidida)

```lean
theorem canonical_wedge_exponential_total :
    (Submodule.span ℂ (exponential ''
      (F1Rede.CanonicalWedge.spectralOutput.KWR.toClosedSubmodule : Set H1))).topologicalClosure = ⊤ := …
```

### `TGLExt.F1Fecho394.RegularCoreAverageR2` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularCoreAverageR2.lean)

> Generic strong regular averages, ported from V350 to the supplied actual
> unitary flow; membership is in its actual generated bicommutant.

**def** `F1Fecho.RegularCoreAverage.regularBundledUnitary`

```lean
def regularBundledUnitary (B : UnitaryFlow H) (t : ℝ) :
    unitary (RegularHilbert H →L[ℂ]
      RegularHilbert H) :=
  ⟨regularUnitary B t, Unitary.mem_iff.mpr (regular_unitary B t)⟩
```

**theorem** `F1Fecho.RegularCoreAverage.regular_norm_map` (proof elided · prova elidida)

```lean
theorem regular_norm_map (B : UnitaryFlow H) (t : ℝ)
    (v : RegularHilbert H) :
    ‖regularUnitary B t v‖ = ‖v‖ := …
```

**def** `F1Fecho.RegularCoreAverage.regularIntegralFamily`

```lean
def regularIntegralFamily (B : UnitaryFlow H) :
    StrongIntegral.Family (H := RegularHilbert H) where
  op := regularUnitary B
  continuous_apply := regular_strongly_continuous B
  bound := 1
  bound_nonneg := zero_le_one
  norm_bound := fun t => ContinuousLinearMap.opNorm_le_bound _ zero_le_one
    (fun v => by rw [regular_norm_map, one_mul])
```

**def** `F1Fecho.RegularCoreAverage.regularAverage`

> One-sided normalized averages of the actual regular unitaries. The value
> at h=0 is zero; convergence is asserted on the punctured neighborhood.

```lean
def regularAverage (B : UnitaryFlow H) (h : ℝ) :
    RegularHilbert H →L[ℂ]
      RegularHilbert H :=
  (h⁻¹ : ℝ) • StrongIntegral.operatorIntegral (regularIntegralFamily B) 0 h
```

**theorem** `F1Fecho.RegularCoreAverage.regularAverage_apply` (proof elided · prova elidida)

```lean
theorem regularAverage_apply (B : UnitaryFlow H) (h : ℝ)
    (v : RegularHilbert H) :
    regularAverage B h v = h⁻¹ • ∫ t in 0..h, regularUnitary B t v := …
```

**theorem** `F1Fecho.RegularCoreAverage.regularAverage_mem` (proof elided · prova elidida)

```lean
theorem regularAverage_mem (B : UnitaryFlow H) (M : VonNeumannAlgebra H) (h : ℝ) :
    regularAverage B h ∈ core B M := …
```

**theorem** `F1Fecho.RegularCoreAverage.regularAverage_norm_le_one` (proof elided · prova elidida)

```lean
theorem regularAverage_norm_le_one (B : UnitaryFlow H) (h : ℝ) :
    ‖regularAverage B h‖ ≤ 1 := …
```

**theorem** `F1Fecho.RegularCoreAverage.regularAverage_tendsto_identity` (proof elided · prova elidida)

> The fundamental theorem of calculus gives strong convergence without
> operator-norm continuity of the unitary group.

```lean
theorem regularAverage_tendsto_identity (B : UnitaryFlow H)
    (v : RegularHilbert H) :
    Tendsto (fun h : ℝ => regularAverage B h v) (𝓝[≠] 0) (𝓝 v) := …
```

**theorem** `F1Fecho.RegularCoreAverage.regularAverage_mul_tendsto` (proof elided · prova elidida)

```lean
theorem regularAverage_mul_tendsto (B : UnitaryFlow H)
    (A : RegularHilbert H →L[ℂ]
      RegularHilbert H)
    (v : RegularHilbert H) :
    Tendsto (fun h : ℝ => (A * regularAverage B h) v) (𝓝[≠] 0) (𝓝 (A v)) := …
```

**theorem** `F1Fecho.RegularCoreAverage.regularAverage_dual_apply` (proof elided · prova elidida)

> The dual orbit of the average is the Fourier-modulated vector integral
> of the same regular unitary group.

```lean
theorem regularAverage_dual_apply (B : UnitaryFlow H) (s h : ℝ)
    (v : RegularHilbert H) :
    dualAmbient s (regularAverage B h) v =
      h⁻¹ • ∫ t in 0..h, characterPhase s t • regularUnitary B t v := …
```

### `TGLExt.F1Fecho394.RegularCoreFiniteWeightR3` · v393 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/RegularCoreFiniteWeightR3.lean)

> Plancherel evaluation of actual generic regular averages. This is the
> same V350 Fourier argument on H, without substituting a different core.

**def** `F1Fecho.RegularCoreFiniteWeight.regularOrbitCut`

> The actual Hilbert-valued regular orbit restricted to a finite interval.

```lean
def regularOrbitCut (B : UnitaryFlow H) (h : ℝ)
    (v : RegularHilbert H) :
    ℝ → RegularHilbert H :=
  (Set.Ioc 0 h).indicator (fun t => regularUnitary B t v)
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularOrbitCut_memLp` (proof elided · prova elidida)

```lean
theorem regularOrbitCut_memLp (B : UnitaryFlow H) (h : ℝ)
    (v : RegularHilbert H) (p : ℝ≥0∞) :
    MemLp (regularOrbitCut B h v) p := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularOrbitCut_integrable` (proof elided · prova elidida)

```lean
theorem regularOrbitCut_integrable (B : UnitaryFlow H) (h : ℝ)
    (v : RegularHilbert H) :
    Integrable (regularOrbitCut B h v) := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularOrbitCut_integral_norm_sq` (proof elided · prova elidida)

```lean
theorem regularOrbitCut_integral_norm_sq (B : UnitaryFlow H) (h : ℝ) (hh : 0 < h)
    (v : RegularHilbert H) :
    (∫ t : ℝ, ‖regularOrbitCut B h v t‖ ^ 2) = h * ‖v‖ ^ 2 := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularAverage_dual_fourier` (proof elided · prova elidida)

```lean
theorem regularAverage_dual_fourier (B : UnitaryFlow H) (s h : ℝ) (hh : 0 < h)
    (v : RegularHilbert H) :
    dualAmbient s (regularAverage B h) v =
      h⁻¹ • (𝓕 (regularOrbitCut B h v)) (s / (2 * Real.pi)) := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularAverage_dual_sq_integrable` (proof elided · prova elidida)

```lean
theorem regularAverage_dual_sq_integrable (B : UnitaryFlow H) (h : ℝ) (hh : 0 < h)
    (v : RegularHilbert H) :
    Integrable (fun s : ℝ => ‖dualAmbient s (regularAverage B h) v‖ ^ 2) := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularAverage_dual_integral_norm_sq` (proof elided · prova elidida)

```lean
theorem regularAverage_dual_integral_norm_sq (B : UnitaryFlow H) (h : ℝ) (hh : 0 < h)
    (v : RegularHilbert H) :
    (∫ s : ℝ, ‖dualAmbient s (regularAverage B h) v‖ ^ 2) =
      (2 * Real.pi) * h⁻¹ * ‖v‖ ^ 2 := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularAverage_dualQuadraticIntegral` (proof elided · prova elidida)

> Uniform finite form for the square of the averaging operator. The coefficient
> is 1/h with the already fixed dual Haar convention, not an imposed normalization.

```lean
theorem regularAverage_dualQuadraticIntegral (B : UnitaryFlow H) (h : ℝ) (hh : 0 < h)
    (v : RegularHilbert H) :
    dualQuadraticIntegral (star (regularAverage B h) * regularAverage B h) v =
      ENNReal.ofReal (h⁻¹ * ‖v‖ ^ 2) := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularAverage_dualQuadraticIntegral_lt_top` (proof elided · prova elidida)

```lean
theorem regularAverage_dualQuadraticIntegral_lt_top (B : UnitaryFlow H)
    (h : ℝ) (hh : 0 < h) (v : RegularHilbert H) :
    dualQuadraticIntegral (star (regularAverage B h) * regularAverage B h) v < ⊤ := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.regularAverage_hasFiniteDualSquare` (proof elided · prova elidida)

```lean
theorem regularAverage_hasFiniteDualSquare (B : UnitaryFlow H)
    (h : ℝ) (hh : 0 < h) : HasFiniteDualSquare (regularAverage B h) := …
```

**theorem** `F1Fecho.RegularCoreFiniteWeight.finiteDualLeftIdeal_strong_approximation` (proof elided · prova elidida)

```lean
theorem finiteDualLeftIdeal_strong_approximation (B : UnitaryFlow H) (M : VonNeumannAlgebra H)
    (A : (core B M).toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → HasFiniteDualSquare (A.val * regularAverage B h)) ∧
    (∀ h : ℝ, A.val * regularAverage B h ∈ core B M) ∧
    (∀ v, Tendsto (fun h : ℝ => (A.val * regularAverage B h) v) (𝓝[>] 0) (𝓝 (A.val v))) := …
```

