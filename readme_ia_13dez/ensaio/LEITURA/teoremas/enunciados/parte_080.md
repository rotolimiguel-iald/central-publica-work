<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 80 of 138 · parte 80 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_079.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_081.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.CanonicalTensorResolventR3` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalTensorResolventR3.lean)

> The actual Fock resolvent and modular flow in each non-vacuum sector.
> All coordinates refer to the previously constructed Fock space.

**theorem** `F1Fecho.TensorCoordinates.Q_resolvent` (proof elided · prova elidida)

```lean
theorem Q_resolvent (n:ℕ) (x:F) : Q n (modularR x)=tensorR rootParameter n (Q n x) := …
```

**theorem** `F1Fecho.TensorCoordinates.Q_resolvent_intertwine` (proof elided · prova elidida)

```lean
theorem Q_resolvent_intertwine (n:ℕ) :
    (Q n).comp modularR=(tensorR rootParameter n).comp (Q n) := …
```

**lemma** `F1Fecho.TensorCoordinates.phase_eq_boost` (proof elided · prova elidida)

```lean
lemma phase_eq_boost (n:ℕ) (t:ℝ) :
    ScalarL2Spectral.phase (data n).measure (sumEnergy rootParameter n)
      (sumEnergy_measurable rootParameter n) t=spectralBoost n (-(2*Real.pi*t)) := …
```

**theorem** `F1Fecho.TensorCoordinates.Q_modularFlow` (proof elided · prova elidida)

```lean
theorem Q_modularFlow (n:ℕ) (t:ℝ) (x:F) :
    Q n (actualModularFlow t x)=spectralBoost n (-(2*Real.pi*t)) (Q n x) := …
```

**theorem** `F1Fecho.TensorCoordinates.positive_component_modularFlow` (proof elided · prova elidida)

```lean
theorem positive_component_modularFlow (n:ℕ) (t:ℝ) (x:F) :
    (actualModularFlow t x) (n+1)=
      (F1Rede.BosonicFock.gamma (TGLExt.ImportedSQ.B0 (-(2*Real.pi*t))) x) (n+1) := …
```

### `TGLExt.F1Fecho394.CanonicalWedge` · v393 · 36 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalWedge.lean)

**theorem** `F1Rede.Wedge.JA_eq_BJ` (proof elided · prova elidida)

```lean
theorem JA_eq_BJ (c : ℝ) (f : VH H) :
    SpectralConjugation.J jc hJ (A c f) = B c (SpectralConjugation.J jc hJ f) := …
```

**theorem** `F1Rede.Wedge.JB_eq_AJ` (proof elided · prova elidida)

```lean
theorem JB_eq_AJ (c : ℝ) (f : VH H) :
    SpectralConjugation.J jc hJ (B c f) = A c (SpectralConjugation.J jc hJ f) := …
```

**abbrev** `F1Rede.CanonicalWedge.RH`

```lean
abbrev RH := RapidityHilbert
```

**abbrev** `F1Rede.CanonicalWedge.Phi`

```lean
abbrev Phi := canonicalPartialFourier
```

**def** `F1Rede.CanonicalWedge.Js`

```lean
def Js : RH ≃ₛₗᵢ[starRingEnd ℂ] RH := SpectralConjugation.J transverseGeometricJ transverseGeometricJ_involutive
```

**theorem** `F1Rede.CanonicalWedge.Js_involutive` (proof elided · prova elidida)

```lean
theorem Js_involutive : Function.Involutive Js := …
```

**def** `F1Rede.CanonicalWedge.Jcandidate`

> Concrete spectral candidate on canonical H1: xi and q reflection, conjugation and helicity swap.
> Its geometric covariance/localization as a physical wedge reflection is NOT asserted here.

```lean
def Jcandidate : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1 := (Phi.trans Js).trans Phi.symm
```

**theorem** `F1Rede.CanonicalWedge.Jcandidate_apply` (proof elided · prova elidida)

```lean
theorem Jcandidate_apply (f : H1) : Jcandidate f = Phi.symm (Js (Phi f)) := …
```

**theorem** `F1Rede.CanonicalWedge.Jcandidate_involutive` (proof elided · prova elidida)

```lean
theorem Jcandidate_involutive : Function.Involutive Jcandidate := …
```

**def** `F1Rede.CanonicalWedge.pull`

```lean
def pull : (RH →L[ℂ] RH) ≃⋆ₐ[ℂ] (H1 →L[ℂ] H1) := Phi.symm.conjStarAlgEquiv
```

**theorem** `F1Rede.CanonicalWedge.pull_apply` (proof elided · prova elidida)

```lean
theorem pull_apply (L : RH →L[ℂ] RH) (f : H1) : pull L f = Phi.symm (L (Phi f)) := …
```

**theorem** `F1Rede.CanonicalWedge.Phi_pull` (proof elided · prova elidida)

```lean
theorem Phi_pull (L : RH →L[ℂ] RH) (f : H1) : Phi (pull L f) = L (Phi f) := …
```

**def** `F1Rede.CanonicalWedge.WA`

```lean
def WA (c : ℝ) : H1 →L[ℂ] H1 := pull (Wedge.A (H := TransverseFiber) c)
```

**def** `F1Rede.CanonicalWedge.WB`

```lean
def WB (c : ℝ) : H1 →L[ℂ] H1 := pull (Wedge.B (H := TransverseFiber) c)
```

**theorem** `F1Rede.CanonicalWedge.WA_injective` (proof elided · prova elidida)

```lean
theorem WA_injective (c : ℝ) : Function.Injective (WA c) := …
```

**theorem** `F1Rede.CanonicalWedge.WA_selfadjoint` (proof elided · prova elidida)

```lean
theorem WA_selfadjoint (c : ℝ) : IsSelfAdjoint (WA c) := …
```

**theorem** `F1Rede.CanonicalWedge.WB_selfadjoint` (proof elided · prova elidida)

```lean
theorem WB_selfadjoint (c : ℝ) : IsSelfAdjoint (WB c) := …
```

**theorem** `F1Rede.CanonicalWedge.WAB_commute` (proof elided · prova elidida)

```lean
theorem WAB_commute (c : ℝ) : WA c * WB c = WB c * WA c := …
```

**theorem** `F1Rede.CanonicalWedge.WAB_square_sum` (proof elided · prova elidida)

```lean
theorem WAB_square_sum (c : ℝ) : WA c * WA c + WB c * WB c = 1 := …
```

**theorem** `F1Rede.CanonicalWedge.WAB_positive` (proof elided · prova elidida)

```lean
theorem WAB_positive (c : ℝ) (f : H1) : 0 ≤ (inner ℂ (WA c f) (WB c f)).re := …
```

**theorem** `F1Rede.CanonicalWedge.Jcandidate_WB` (proof elided · prova elidida)

```lean
theorem Jcandidate_WB (c : ℝ) (f : H1) : Jcandidate (WB c f) = WA c (Jcandidate f) := …
```

**def** `F1Rede.CanonicalWedge.WT`

> Parameterized positive self-adjoint multiplier, represented on the unchanged H1.

```lean
def WT (c : ℝ) : H1 →ₗ.[ℂ] H1 := boundedGraphOperator (WA c) (WB c) (WA_injective c)
```

**theorem** `F1Rede.CanonicalWedge.WT_selfadjoint` (proof elided · prova elidida)

```lean
theorem WT_selfadjoint (c : ℝ) : IsSelfAdjoint (WT c) := …
```

**theorem** `F1Rede.CanonicalWedge.WT_positive` (proof elided · prova elidida)

```lean
theorem WT_positive (c : ℝ) (f : (WT c).domain) : 0 ≤ (inner ℂ (f:H1) (WT c f)).re := …
```

**theorem** `F1Rede.CanonicalWedge.WT_dense` (proof elided · prova elidida)

```lean
theorem WT_dense (c : ℝ) : Dense ((WT c).domain : Set H1) := …
```

**theorem** `F1Rede.CanonicalWedge.WT_graph` (proof elided · prova elidida)

```lean
theorem WT_graph (c : ℝ) (f g : H1) : (f,g) ∈ (WT c).graph ↔
    (Phi f,Phi g) ∈ (Wedge.T (H := TransverseFiber) c).graph := …
```

**def** `F1Rede.CanonicalWedge.rootParameter`

```lean
def rootParameter : ℝ := -(2 * Real.pi ^ 2)
```

**def** `F1Rede.CanonicalWedge.TW`

```lean
def TW : H1 →ₗ.[ℂ] H1 := WT rootParameter
```

**theorem** `F1Rede.CanonicalWedge.TW_multiplier` (proof elided · prova elidida)

> Positive half-modular multiplier exp(2*pi^2*xi), including its full graph/domain.

```lean
theorem TW_multiplier (f g : H1) : (f,g) ∈ TW.graph ↔
    (Phi g : ℝ → TransverseFiber) =ᵐ[volume]
      fun ξ => (Real.exp (2 * Real.pi ^ 2 * ξ) : ℂ) • Phi f ξ := …
```

**theorem** `F1Rede.CanonicalWedge.TW_positive` (proof elided · prova elidida)

```lean
theorem TW_positive (f : TW.domain) : 0 ≤ (inner ℂ (f:H1) (TW f)).re := …
```

**theorem** `F1Rede.CanonicalWedge.TW_selfadjoint` (proof elided · prova elidida)

```lean
theorem TW_selfadjoint : IsSelfAdjoint TW := …
```

**theorem** `F1Rede.CanonicalWedge.SW_closed` (proof elided · prova elidida)

```lean
theorem SW_closed : IsClosed (Set.range (fun x : TW.domain => ((x:H1),SW TW Jcandidate x))) := …
```

**theorem** `F1Rede.CanonicalWedge.SW_maps` (proof elided · prova elidida)

```lean
theorem SW_maps (x : TW.domain) : SW TW Jcandidate x ∈ TW.domain := …
```

**theorem** `F1Rede.CanonicalWedge.SW_involutive` (proof elided · prova elidida)

```lean
theorem SW_involutive (x : TW.domain) : SW TW Jcandidate ⟨SW TW Jcandidate x, SW_maps x⟩ = (x:H1) := …
```

**def** `F1Rede.CanonicalWedge.KWR`

> A concrete standard real subspace on canonical H1, built as Fix(Jcandidate*TW).

```lean
def KWR : StandardSubspace H1 := closedAntilinearStandardSubspace TW.domain (SW TW Jcandidate)
  SW_closed SW_maps SW_involutive (WT_dense rootParameter)
```

**theorem** `F1Rede.CanonicalWedge.KWR_mem` (proof elided · prova elidida)

```lean
theorem KWR_mem (f : H1) : f ∈ KWR.toClosedSubmodule ↔ ∃ hf : f ∈ TW.domain, SW TW Jcandidate ⟨f,hf⟩ = f := …
```

### `TGLExt.F1Fecho394.CanonicalWedgeFlowR2` · v393 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalWedgeFlowR2.lean)

> Boost invariance of the ALREADY constructed canonical standard subspace.
> The spectral multiplier and conjugation are reused. No global localization net
> is invented: this proves the one-wedge flow restriction directly.

**theorem** `F1Fecho.CanonicalWedgeFlow.phase_reflection` (proof elided · prova elidida)

```lean
 theorem phase_reflection (s x : ℝ) : star (characterPhase s (-x)) = characterPhase s x := …
```

**theorem** `F1Fecho.CanonicalWedgeFlow.Js_character` (proof elided · prova elidida)

```lean
theorem Js_character (s : ℝ) (f : RH) :
    Js (characterMultiplier s f) = characterMultiplier s (Js f) := …
```

**theorem** `F1Fecho.CanonicalWedgeFlow.Jcandidate_boost` (proof elided · prova elidida)

```lean
theorem Jcandidate_boost (s : ℝ) (f : H1) : Jcandidate (B0 s f) = B0 s (Jcandidate f) := …
```

**theorem** `F1Fecho.CanonicalWedgeFlow.TW_graph_boost` (proof elided · prova elidida)

```lean
theorem TW_graph_boost (s : ℝ) (f g : H1) (h : (f,g) ∈ TW.graph) :
    (B0 s f,B0 s g) ∈ TW.graph := …
```

**theorem** `F1Fecho.CanonicalWedgeFlow.boost_mem_KWR` (proof elided · prova elidida)

```lean
theorem boost_mem_KWR (s : ℝ) (f : H1) (hf : f ∈ KWR.toClosedSubmodule) :
    B0 s f ∈ KWR.toClosedSubmodule := …
```

**theorem** `F1Fecho.CanonicalWedgeFlow.boost_mem_KWR_iff` (proof elided · prova elidida)

```lean
theorem boost_mem_KWR_iff (s : ℝ) (f : H1) :
    f ∈ KWR.toClosedSubmodule ↔ B0 s f ∈ KWR.toClosedSubmodule := …
```

**def** `F1Fecho.CanonicalWedgeFlow.M`

```lean
def M : VonNeumannAlgebra F1Rede.BosonicFock.F := FieldWeyl.R KWR.toClosedSubmodule.toSubmodule
```

**theorem** `F1Fecho.CanonicalWedgeFlow.boostAd_preserves` (proof elided · prova elidida)

```lean
theorem boostAd_preserves (t : ℝ) (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    x ∈ M ↔ WeylFlow.boostAd t x ∈ M := …
```

**def** `F1Fecho.CanonicalWedgeFlow.flow`

```lean
def flow (t : ℝ) : M.toStarSubalgebra ≃⋆ₐ[ℂ] M.toStarSubalgebra :=
  WeylFlow.restrictAutomorphism M (WeylFlow.boostAd t) (boostAd_preserves t)
```

**theorem** `F1Fecho.CanonicalWedgeFlow.flow_is_Ad` (proof elided · prova elidida)

```lean
theorem flow_is_Ad (t : ℝ) (a : M.toStarSubalgebra) :
    ((flow t) a).val = WeylFlow.boostAd t a.val := …
```

**theorem** `F1Fecho.CanonicalWedgeFlow.flow_zero` (proof elided · prova elidida)

```lean
theorem flow_zero : flow 0 = StarAlgEquiv.refl := …
```

**theorem** `F1Fecho.CanonicalWedgeFlow.flow_add` (proof elided · prova elidida)

```lean
theorem flow_add (s t : ℝ) : flow (s+t) = (flow s).trans (flow t) := …
```

### `TGLExt.F1Fecho394.CanonicalWedgeKMSR4` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalWedgeKMSR4.lean)

> The actual bounded KMS condition on the von Neumann wedge algebra.
> Finite Weyl sums supply analytic strips. Proved joint approximation of A Omega
> and A* Omega, plus the strip maximum theorem, supplies the full closure.
> The physical KMS flow is Gamma(B0(+2*pi*t)); the modular CFC convention has
> negative sign. No Fock KMS or analytic-domain premise is assumed.

**def** `F1Fecho.CanonicalWedgeKMS.finitePairs`

```lean
def finitePairs : Set (F×F) :=
  {p | ∃ A∈finiteAlgebra,p=(A vacuum,(star A) vacuum)}
```

**theorem** `F1Fecho.CanonicalWedgeKMS.finite_pair_graph` (proof elided · prova elidida)

```lean
theorem finite_pair_graph (x y : F×F) (hx : x∈finitePairs) (hy : y∈finitePairs) :
    KMSGraphClosure.Pair boostFlow x y := …
```

**theorem** `F1Fecho.CanonicalWedgeKMS.pair_mem_closure` (proof elided · prova elidida)

```lean
theorem pair_mem_closure (A : F→L[ℂ]F) (hA : A∈FieldWeyl.R K) :
    (A vacuum,(star A) vacuum)∈closure finitePairs := …
```

**theorem** `F1Fecho.CanonicalWedgeKMS.canonical_bw_kms` (proof elided · prova elidida)

```lean
theorem canonical_bw_kms :
    KMSBody (FieldWeyl.R KWR.toClosedSubmodule.toSubmodule) vacuum
      (fun t => gamma (B0 (2*Real.pi*t))) 1 := …
```

### `TGLExt.F1Fecho394.CanonicalWeylAssemblyR5` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalWeylAssemblyR5.lean)

> Concrete regular Weyl algebra and boost-flow consumer on the SAME Fock.
> Ten former input fields are now supplied by derived terms. RemainingWeylInput
> is still an uninhabited-by-this-file analytic record; no whole FockCertificate,
> KMS/Tomita pair, physical Maxwell source or Takesaki identification is asserted.
> The convention is W(f)=D(i f), preserving the one-particle Tomita sign.

**structure** `F1Fecho.NetworkWeyl.RemainingWeylInput`

```lean
structure RemainingWeylInput (D : CanonicalNetInput) where
  /-- a condição espectral é preservada pela segunda quantização [KNOWN]. -/
  Γ_positive : OneParticlePositiveEnergy →
    ∀ a ∈ forwardCone, ∀ ψ : F, ∃ G : ℂ → ℂ, DiffContOnCl ℂ G upperHalf ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖G z‖ ≤ M) ∧ (∀ t : ℝ, G t = ⟪ψ, F1Rede.BosonicFock.gamma (U1 (t • a)) ψ⟫_ℂ)
  /-- sem espectro pontual em uma partícula ⟹ só o vácuo é fixo no Fock [KNOWN; demonstração escrita da
      bancada, DIAMANTE_MODULAR 16/09, por Fubini]. -/
  Γ_no_fixed : ∀ u : ℝ → (H1 ≃ₗᵢ[ℂ] H1),
    u 0 = LinearIsometryEquiv.refl ℂ H1 → (∀ s t, u (s + t) = (u t).trans (u s)) →
    (∀ ξ, Continuous (fun s => u s ξ)) →
    (∀ f : H1, (∀ l : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u l f = c • f) → f = 0) →
    ∀ ψ : F, (∀ l : ℝ, F1Rede.BosonicFock.gamma (u l) ψ = ψ) → ψ ∈ (ℂ ∙ F1Rede.BosonicFock.vacuum)
  wedge_nonabelian : ∃ a ∈ FieldWeyl.R (D.K rightWedge), ∃ b ∈ FieldWeyl.R (D.K rightWedge), a * b ≠ b * a
  /-- ★ BISOGNANO–WICHMANN da luz: o boost segundo-quantizado em 2πt satisfaz KMS a β = 1 na cunha
      [Bisognano–Wichmann 1975/76; BGL 2002 + Araki 1963]. -/
  bw_kms : KMSBody (FieldWeyl.R (D.K rightWedge)) F1Rede.BosonicFock.vacuum (fun t => F1Rede.BosonicFock.gamma (B0 (2 * Real.pi * t))) 1
  /-- a realização analítica de Tomita do par [Tomita–Takesaki]. -/
  tomita : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
    (FieldWeyl.R (D.K rightWedge)).toStarSubalgebra F1Rede.BosonicFock.vacuum canonicalFockJ (fun t => F1Rede.BosonicFock.gamma (B0 (-(2 * Real.pi * t))))
  /-- o núcleo de Takesaki [Takesaki 1973]. -/
  Core : Type
  [instCR : Ring Core]
  [instCS : StarRing Core]
  [instCA : Algebra ℂ Core]
  embedding : (FieldWeyl.R (D.K rightWedge)).toStarSubalgebra →⋆ₐ[ℂ] Core
  embedding_injective : Function.Injective embedding
  dualAction : ℝ → (Core ≃⋆ₐ[ℂ] Core)
  dualAction_zero : dualAction 0 = StarAlgEquiv.refl
  dualAction_add : ∀ s t : ℝ, dualAction (s + t) = (dualAction s).trans (dualAction t)
  trace : Core → ENNReal
  trace_zero : trace 0 = 0
  trace_tracial : ∀ x y : Core, trace (x * y) = trace (y * x)
  trace_star : ∀ x : Core, trace (star x) = trace x
  trace_dual_scaling : ∀ (s : ℝ) (x : Core),
    trace ((dualAction s) x) = ENNReal.ofReal (Real.exp (-s)) * trace x
  /-- uma projeção finita não nula do núcleo II_∞, partida em duas metades de traço igual [Connes 1973]. -/
  PF : Core
  PF_sa : star PF = PF
  PF_idem : PF * PF = PF
  PF_ne : PF ≠ 0
  PF_pos : 0 < trace PF
  PF_fin : trace PF < ⊤
  Pp : Core
  Pm : Core
  Pp_sa : star Pp = Pp
  Pp_idem : Pp * Pp = Pp
  Pm_sa : star Pm = Pm
  Pm_idem : Pm * Pm = Pm
  split : Pp + Pm = PF
  orth : Pp * Pm = 0
  trace_additive : trace PF = trace Pp + trace Pm
  equal_halves : trace Pp = trace Pm
```

**def** `F1Fecho.NetworkWeyl.RemainingWeylInput.toAnalytic`

```lean
def RemainingWeylInput.toAnalytic {D : CanonicalNetInput}
    (A : RemainingWeylInput D) : RemainingAnalyticInput D.toLightNetData.toLightOneParticle where …
```

**def** `F1Fecho.NetworkWeyl.RemainingWeylInput.toCertificate`

```lean
def RemainingWeylInput.toCertificate {D : CanonicalNetInput}
    (A : RemainingWeylInput D) : FockCertificate D.toLightNetData.toLightOneParticle :=
  A.toAnalytic.toCertificate
```

**theorem** `F1Fecho.NetworkWeyl.assembled_R_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_R_is_concrete {D : CanonicalNetInput} (A : RemainingWeylInput D) :
    A.toCertificate.R = FieldWeyl.R := …
```

**theorem** `F1Fecho.NetworkWeyl.assembled_flow_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_flow_is_concrete {D : CanonicalNetInput} (A : RemainingWeylInput D) :
    A.toCertificate.flow = FieldWeyl.wedgeFlow D.toLightNetData := …
```

**theorem** `F1Fecho.NetworkWeyl.assembled_generator_regular` (proof elided · prova elidida)

```lean
theorem assembled_generator_regular {D : CanonicalNetInput} (A : RemainingWeylInput D)
    (v : F) : Continuous (fun f : H1 => FieldWeyl.W f v) := …
```

**theorem** `F1Fecho.NetworkWeyl.assembled_generator_mem` (proof elided · prova elidida)

```lean
theorem assembled_generator_mem {D : CanonicalNetInput} (A : RemainingWeylInput D)
    (K : Submodule ℝ H1) (f : H1) (hf : f ∈ K) : FieldWeyl.W f ∈ A.toCertificate.R K := …
```

### `TGLExt.F1Fecho394.CanonicalWeylKMSFiniteR2` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalWeylKMSFiniteR2.lean)

> KMS is proved for the actual field-Weyl generators and their complex
> finite span in the same Fock space. The one-particle continuation is derived
> from the canonical multiplier and standard wedge, not assumed in this output.
> Extension to the von Neumann closure is a separate graph-density argument.

**def** `F1Fecho.CanonicalWeylKMSFinite.boostFlow`

```lean
def boostFlow (t : ℝ) : F ≃ₗᵢ[ℂ] F := gamma (B0 (2*Real.pi*t))
```

**theorem** `F1Fecho.CanonicalWeylKMSFinite.generator_pair` (proof elided · prova elidida)

```lean
theorem generator_pair (f g : H1) (hf : f ∈ K) (hg : g ∈ K) :
    KMSFiniteSpan.Pair vacuum boostFlow (FieldWeyl.W f) (FieldWeyl.W g) := …
```

**theorem** `F1Fecho.CanonicalWeylKMSFinite.finite_pair` (proof elided · prova elidida)

```lean
theorem finite_pair (A B : F →L[ℂ] F)
    (hA : A ∈ finiteAlgebra) (hB : B ∈ finiteAlgebra) :
    KMSFiniteSpan.Pair vacuum boostFlow A B := …
```

### `TGLExt.F1Fecho394.CanonicalZeroSectorFlowR3` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalZeroSectorFlowR3.lean)

> The spectral modular flow fixes the actual zero-particle component.
> This follows from the measured resolvent relation through continuous calculus
> and the dense damped range; no sector-preservation premise is introduced.

**lemma** `F1Fecho.CanonicalZeroSector.half_selfadjoint_generic` (proof elided · prova elidida)

```lean
lemma half_selfadjoint_generic :
    IsSelfAdjoint (algebraMap ℂ (E→L[ℂ]E) (1/2)) := …
```

**lemma** `F1Fecho.CanonicalZeroSector.half_phase_generic` (proof elided · prova elidida)

```lean
lemma half_phase_generic (t:ℝ) :
    resolventPhaseOperator (algebraMap ℂ (E→L[ℂ]E) (1/2)) t=
      algebraMap ℂ (E→L[ℂ]E) (1/4) := …
```

**def** `F1Fecho.CanonicalZeroSector.Q0`

```lean
def Q0 : F →L[ℂ] Sector 0 := lp.evalCLM ℂ (fun n => Sector n) 2 0
```

**def** `F1Fecho.CanonicalZeroSector.halfIdentity`

```lean
def halfIdentity : Sector 0 →L[ℂ] Sector 0 :=
  algebraMap ℂ (Sector 0 →L[ℂ] Sector 0) (1/2)
```

**theorem** `F1Fecho.CanonicalZeroSector.Q0_resolvent` (proof elided · prova elidida)

```lean
theorem Q0_resolvent : Q0.comp modularR = halfIdentity.comp Q0 := …
```

**theorem** `F1Fecho.CanonicalZeroSector.halfIdentity_selfadjoint` (proof elided · prova elidida)

```lean
theorem halfIdentity_selfadjoint : IsSelfAdjoint halfIdentity := …
```

**theorem** `F1Fecho.CanonicalZeroSector.halfIdentity_phase` (proof elided · prova elidida)

```lean
theorem halfIdentity_phase (t : ℝ) :
    resolventPhaseOperator halfIdentity t =
      algebraMap ℂ (Sector 0 →L[ℂ] Sector 0) (1/4) := …
```

**theorem** `F1Fecho.CanonicalZeroSector.Q0_damping` (proof elided · prova elidida)

```lean
theorem Q0_damping (x : F) :
    (resolventDampingOperator modularR x) 0 = (1/4 : ℂ) • x 0 := …
```

**theorem** `F1Fecho.CanonicalZeroSector.Q0_phase` (proof elided · prova elidida)

```lean
theorem Q0_phase (t : ℝ) (x : F) :
    (resolventPhaseOperator modularR t x) 0 = (1/4 : ℂ) • x 0 := …
```

**theorem** `F1Fecho.CanonicalZeroSector.modularFlow_zero_component` (proof elided · prova elidida)

```lean
theorem modularFlow_zero_component (t : ℝ) (x : F) :
    (actualModularFlow t x) 0 = x 0 := …
```

### `TGLExt.F1Fecho394.CanonicalZeroSectorResolventR1` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalZeroSectorResolventR1.lean)

> The actual modular resolvent on the vacuum sector is one half.
> The proof uses the constructed bounded graph parameters and their resolvent
> equation. It does not assume that the resolvent preserves particle sectors.

**theorem** `F1Fecho.CanonicalZeroSector.tensor_zero` (proof elided · prova elidida)

```lean
theorem tensor_zero (A : H1 →L[ℂ] H1) (x : TensorHilbert 0) :
    BoundedGamma.tensor A 0 x = x := …
```

**theorem** `F1Fecho.CanonicalZeroSector.sector_zero` (proof elided · prova elidida)

```lean
theorem sector_zero (A : H1 →L[ℂ] H1) (x : Sector 0) :
    BoundedGamma.sector A 0 x = x := …
```

**theorem** `F1Fecho.CanonicalZeroSector.GA_zero` (proof elided · prova elidida)

```lean
theorem GA_zero (x : F) : GA x 0 = x 0 := …
```

**theorem** `F1Fecho.CanonicalZeroSector.GB_zero` (proof elided · prova elidida)

```lean
theorem GB_zero (x : F) : GB x 0 = x 0 := …
```

**theorem** `F1Fecho.CanonicalZeroSector.modularR_zero` (proof elided · prova elidida)

```lean
theorem modularR_zero (x : F) :
    modularR x 0 = (1/2 : ℂ) • x 0 := …
```

### `TGLExt.F1Fecho394.ClosedTomitaFlowR1` · v393 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ClosedTomitaFlowR1.lean)

> Strongly continuous imaginary powers of the actual positive operator
> S_nu^* S_nu, on the Hilbert space of a closed dense antilinear involution. The complement of
> its bounded resolvent is injective because the square has trivial kernel.
> This is not an identification with the regular conjugation group, KMS, or
> an exp(-s)-scaled trace.

**instance** `(instance)`

```lean
local instance : PartialOrder (H →L[ℂ] H) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := H)
```

**theorem** `F1Fecho.ClosedTomitaFlow.scalarTomitaResolvent_complement_injective` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_complement_injective :
    Function.Injective (1-scalarTomitaResolvent A : H →L[ℂ] H) := …
```

**def** `F1Fecho.ClosedTomitaFlow.scalarTomitaImaginaryPower`

> Imaginary powers of the same S†S, defined by its already identified resolvent.
> No identification with the regular modular automorphism is claimed here.

```lean
def scalarTomitaImaginaryPower (t : ℝ) : H ≃ₗᵢ[ℂ] H :=
  resolventImaginaryPower (H := H) (scalarTomitaResolvent A) (scalarTomitaResolvent_nonneg A)
    (scalarTomitaResolvent_le_one A) (scalarTomitaResolvent_injective A)
    (scalarTomitaResolvent_complement_injective A) t
```

**theorem** `F1Fecho.ClosedTomitaFlow.scalarTomitaImaginaryPower_damping` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_damping (t : ℝ) (x : H) :
    scalarTomitaImaginaryPower A t (resolventDampingOperator (H := H) (scalarTomitaResolvent A) x)=
      resolventPhaseOperator (H := H) (scalarTomitaResolvent A) t x := …
```

**theorem** `F1Fecho.ClosedTomitaFlow.scalarTomitaImaginaryPower_unique` (proof elided · prova elidida)

> The dense-range identity uniquely specifies this operator among bounded maps.

```lean
theorem scalarTomitaImaginaryPower_unique (t : ℝ)
    (U : H →L[ℂ] H)
    (hU : ∀ x, U (resolventDampingOperator (H := H) (scalarTomitaResolvent A) x)=
      resolventPhaseOperator (H := H) (scalarTomitaResolvent A) t x) (x : H) :
    U x=scalarTomitaImaginaryPower A t x := …
```

**theorem** `F1Fecho.ClosedTomitaFlow.scalarTomitaImaginaryPower_zero` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_zero (x : H) :
    scalarTomitaImaginaryPower A 0 x=x := …
```

**theorem** `F1Fecho.ClosedTomitaFlow.scalarTomitaImaginaryPower_add` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_add (s t : ℝ) (x : H) :
    scalarTomitaImaginaryPower A s (scalarTomitaImaginaryPower A t x)=
      scalarTomitaImaginaryPower A (s+t) x := …
```

**theorem** `F1Fecho.ClosedTomitaFlow.scalarTomitaImaginaryPower_strongly_continuous` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_strongly_continuous (x : H) :
    Continuous (fun t : ℝ => scalarTomitaImaginaryPower A t x) := …
```

**theorem** `F1Fecho.ClosedTomitaFlow.scalarTomitaImaginaryPower_inverse` (proof elided · prova elidida)

```lean
theorem scalarTomitaImaginaryPower_inverse (t : ℝ) (x : H) :
    scalarTomitaImaginaryPower A (-t) (scalarTomitaImaginaryPower A t x)=x := …
```

### `TGLExt.F1Fecho394.ClosedTomitaOperatorR1` · v393 · 41 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ClosedTomitaOperatorR1.lean)

> The positive selfadjoint operator S_nu^* S_nu and its bounded resolvent
> on any Hilbert space carrying a closed dense antilinear involution. Its domain is the exact adjoint
> composition domain. No equality with regular or geometric modular flow is
> inserted; the scalar weight is not called a scaled trace.

**structure** `F1Fecho.ClosedTomitaOperator.Input`

```lean
structure Input (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] where
  domain : Submodule ℂ H
  operator : domain →ₛₗ[starRingEnd ℂ] H
  dense : Dense (domain : Set H)
  closed : IsClosed (Set.range (fun x : domain => ((x : H), operator x)))
  maps_domain : ∀ x : domain, operator x ∈ domain
  involutive : ∀ x : domain, operator ⟨operator x,maps_domain x⟩ = x
```

**instance** `(instance)`

```lean
local instance : PartialOrder (H →L[ℂ] H) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := H)
```

**abbrev** `F1Fecho.ClosedTomitaOperator.scalarClosedTomitaDomain`

```lean
abbrev scalarClosedTomitaDomain := A.domain
```

**abbrev** `F1Fecho.ClosedTomitaOperator.scalarClosedTomita`

```lean
abbrev scalarClosedTomita := A.operator
 theorem scalarClosedTomita_domain_dense : Dense (scalarClosedTomitaDomain A : Set H) := A.dense
 theorem scalarClosedTomita_is_closed : IsClosed (Set.range (fun x : scalarClosedTomitaDomain A => ((x:H),scalarClosedTomita A x))) := A.closed
 theorem scalarClosedTomita_maps_domain (x:scalarClosedTomitaDomain A) : scalarClosedTomita A x ∈ scalarClosedTomitaDomain A := A.maps_domain x
 theorem scalarClosedTomita_involutive (x:scalarClosedTomitaDomain A) : scalarClosedTomita A ⟨scalarClosedTomita A x,scalarClosedTomita_maps_domain A x⟩ = x := A.involutive x
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarClosedTomita_domain_dense` (proof elided · prova elidida)

```lean
 theorem scalarClosedTomita_domain_dense : Dense (scalarClosedTomitaDomain A : Set H) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarClosedTomita_is_closed` (proof elided · prova elidida)

```lean
 theorem scalarClosedTomita_is_closed : IsClosed (Set.range (fun x : scalarClosedTomitaDomain A => ((x:H),scalarClosedTomita A x))) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarClosedTomita_maps_domain` (proof elided · prova elidida)

```lean
 theorem scalarClosedTomita_maps_domain (x:scalarClosedTomitaDomain A) : scalarClosedTomita A x ∈ scalarClosedTomitaDomain A := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarClosedTomita_involutive` (proof elided · prova elidida)

```lean
 theorem scalarClosedTomita_involutive (x:scalarClosedTomitaDomain A) : scalarClosedTomita A ⟨scalarClosedTomita A x,scalarClosedTomita_maps_domain A x⟩ = x := …
```

**def** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjointDomain`

```lean
def scalarTomitaAdjointDomain : Submodule ℂ (H) :=
  maximalAntilinearAdjointDomain (H := H) (scalarClosedTomitaDomain A) (scalarClosedTomita A)
```

**def** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint`

> The maximal complex-antilinear adjoint of the same closed operator on the given Hilbert space.

```lean
def scalarTomitaAdjoint : H →ₛₗ.[starRingEnd ℂ] H :=
  maximalAntilinearAdjoint (H := H) (scalarClosedTomitaDomain A) (scalarClosedTomita A)
    (scalarClosedTomita_domain_dense A )
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint_pairing` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_pairing (y : scalarTomitaAdjointDomain A)
    (x : scalarClosedTomitaDomain A) :
    inner ℂ (scalarClosedTomita A x) (y : H) =
      inner ℂ (scalarTomitaAdjoint A y) (x : H) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint_maximal` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_maximal {y z : H}
    (h : ∀ x : scalarClosedTomitaDomain A,
      inner ℂ (scalarClosedTomita A x) y = inner ℂ z (x : H)) :
    ∃ hy : y ∈ scalarTomitaAdjointDomain A, scalarTomitaAdjoint A ⟨y,hy⟩ = z := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint_domain_iff` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_domain_iff (y : H) :
    y ∈ scalarTomitaAdjointDomain A ↔ ∃ z : H,
      ∀ x : scalarClosedTomitaDomain A,
        inner ℂ (scalarClosedTomita A x) y = inner ℂ z (x : H) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaAdjoint_isClosed` (proof elided · prova elidida)

```lean
theorem scalarTomitaAdjoint_isClosed :
    IsClosed (Set.range (fun y : scalarTomitaAdjointDomain A =>
      ((y : H),scalarTomitaAdjoint A y))) := …
```

**def** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquareDomain`

> The composition domain is exactly x in D(S) with Sx in D(S†).

```lean
def scalarTomitaSquareDomain : Submodule ℂ (H) :=
  antilinearPreimageDomain (H := H) (scalarClosedTomitaDomain A) (scalarTomitaAdjointDomain A)
    (scalarClosedTomita A)
```

**def** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquareInput`

```lean
def scalarTomitaSquareInput : scalarTomitaSquareDomain A →ₗ[ℂ]
    scalarClosedTomitaDomain A :=
  antilinearPreimageInput (H := H) _ _ _
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquareInput_coe` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquareInput_coe (x : scalarTomitaSquareDomain A) :
    (scalarTomitaSquareInput A x : H) = x := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquareInput_image_mem` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquareInput_image_mem (x : scalarTomitaSquareDomain A) :
    scalarClosedTomita A (scalarTomitaSquareInput A x) ∈ scalarTomitaAdjointDomain A := …
```

**def** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquareAdjointInput`

```lean
def scalarTomitaSquareAdjointInput : scalarTomitaSquareDomain A →ₛₗ[starRingEnd ℂ]
    scalarTomitaAdjointDomain A :=
  antilinearPreimageMap (H := H) _ _ _
```

**def** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare`

> The actual complex-linear composition. Self-adjointness is not part of
> this definition and must be proved separately.

```lean
def scalarTomitaSquare : H →ₗ.[ℂ] H where
  domain := scalarTomitaSquareDomain A
  toFun := (antilinearComposite (scalarClosedTomitaDomain A) (scalarTomitaAdjointDomain A)
    (scalarClosedTomita A) (scalarTomitaAdjoint A).toFun).toFun
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_domain_iff` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_domain_iff (x : H) :
    x ∈ (scalarTomitaSquare A).domain ↔
      ∃ hx : x ∈ scalarClosedTomitaDomain A,
        scalarClosedTomita A ⟨x,hx⟩ ∈ scalarTomitaAdjointDomain A := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_apply` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_apply (x : scalarTomitaSquareDomain A) :
    scalarTomitaSquare A x = scalarTomitaAdjoint A
      ⟨scalarClosedTomita A (scalarTomitaSquareInput A x),
        scalarTomitaSquareInput_image_mem A x⟩ := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_pairing` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_pairing (x : scalarTomitaSquareDomain A)
    (y : scalarClosedTomitaDomain A) :
    inner ℂ (scalarTomitaSquare A x) (y : H) =
      inner ℂ (scalarClosedTomita A y)
        (scalarClosedTomita A (scalarTomitaSquareInput A x)) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_symmetric` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_symmetric :
    (scalarTomitaSquare A).IsFormalAdjoint (scalarTomitaSquare A) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_quadratic` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_quadratic (x : scalarTomitaSquareDomain A) :
    (inner ℂ (x : H) (scalarTomitaSquare A x)).re =
      ‖scalarClosedTomita A (scalarTomitaSquareInput A x)‖^2 := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_positive` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_positive (x : scalarTomitaSquareDomain A) :
    0 ≤ (inner ℂ (x : H) (scalarTomitaSquare A x)).re := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_resolvent_surjective` (proof elided · prova elidida)

> The full range of I+S†S is obtained from the same closed graph of S.

```lean
theorem scalarTomitaSquare_resolvent_surjective (z : H) :
    ∃ x : (scalarTomitaSquare A).domain,
      (x : H)+scalarTomitaSquare A x=z := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_domain_dense` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_domain_dense :
    Dense ((scalarTomitaSquare A).domain : Set (H)) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_selfadjoint` (proof elided · prova elidida)

> Actual self-adjointness on the composition domain, not a separate model.

```lean
theorem scalarTomitaSquare_selfadjoint : IsSelfAdjoint (scalarTomitaSquare A) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_isClosed` (proof elided · prova elidida)

```lean
theorem scalarTomitaSquare_isClosed : (scalarTomitaSquare A).IsClosed := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarClosedTomita_zero_only` (proof elided · prova elidida)

```lean
theorem scalarClosedTomita_zero_only (x : scalarClosedTomitaDomain A)
    (hz : scalarClosedTomita A x=0) : (x : H)=0 := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaSquare_zero_only` (proof elided · prova elidida)

> The positive self-adjoint composition has no zero vector in its kernel
> apart from zero; no spectral gap is asserted.

```lean
theorem scalarTomitaSquare_zero_only (x : (scalarTomitaSquare A).domain)
    (hz : scalarTomitaSquare A x=0) : (x : H)=0 := …
```

**def** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent`

> A bounded resolvent of the actual S†S, on the same scalar GNS Hilbert space.

```lean
def scalarTomitaResolvent : H →L[ℂ] H :=
  partialPositiveResolvent (H := H) (scalarTomitaSquare A) (scalarTomitaSquare_positive A)
    (scalarTomitaSquare_resolvent_surjective A)
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_equation` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_equation (z : H) :
    ∃ x : (scalarTomitaSquare A).domain,
      (x : H)=scalarTomitaResolvent A z ∧
        (x : H)+scalarTomitaSquare A x=z := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_inverse` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_inverse (x : (scalarTomitaSquare A).domain) :
    scalarTomitaResolvent A ((x : H)+scalarTomitaSquare A x)=
      (x : H) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_norm_le` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_norm_le (z : H) :
    ‖scalarTomitaResolvent A z‖ ≤ ‖z‖ := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_injective` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_injective : Function.Injective (scalarTomitaResolvent A) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_nonneg : 0 ≤ scalarTomitaResolvent A := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_le_one` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_le_one : scalarTomitaResolvent A ≤ 1 := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_selfadjoint` (proof elided · prova elidida)

```lean
theorem scalarTomitaResolvent_selfadjoint : IsSelfAdjoint (scalarTomitaResolvent A) := …
```

**theorem** `F1Fecho.ClosedTomitaOperator.scalarTomitaResolvent_graph` (proof elided · prova elidida)

> Equality as partial maps includes the exact composition domain.

```lean
theorem scalarTomitaResolvent_graph :
    resolventGraphOperator (H := H) (scalarTomitaResolvent A) (scalarTomitaResolvent_injective A) =
      scalarTomitaSquare A := …
```

### `TGLExt.F1Fecho394.CompletedTensorStructureR3` · v393 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CompletedTensorStructureR3.lean)

> Completion, associativity and factor transport on the existing Hilbert tensor norm.
> All maps are defined from Gram-preserving dense algebraic families.

**abbrev** `F1Fecho.CompletedTensor.CT`

```lean
abbrev CT (E F : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] := Completion (E⊗[ℂ]F)
```

**def** `F1Fecho.CompletedTensor.pure`

```lean
def pure (p : E×F) : CT E F := (p.1⊗ₜ[ℂ]p.2 : E⊗[ℂ]F)
```

**def** `F1Fecho.CompletedTensor.bilinear`

```lean
def bilinear : E→L[ℂ]F→L[ℂ](E⊗[ℂ]F) :=
  (TensorProduct.mk ℂ E F).mkContinuous₂ 1 (by
    intro x y
    simp only [TensorProduct.mk_apply,TensorProduct.norm_tmul,one_mul,le_refl])
```

**theorem** `F1Fecho.CompletedTensor.pure_total` (proof elided · prova elidida)

```lean
theorem pure_total : GramExtension.Total (𝕜:=ℂ) (pure (E:=E) (F:=F)) := …
```

**def** `F1Fecho.CompletedTensor.leftDense`

```lean
def leftDense (p : E×F) : CT (Completion E) F := pure ((p.1:Completion E),p.2)
```

**theorem** `F1Fecho.CompletedTensor.leftDense_total` (proof elided · prova elidida)

```lean
theorem leftDense_total : GramExtension.Total (𝕜:=ℂ) (leftDense (E:=E) (F:=F)) := …
```

**theorem** `F1Fecho.CompletedTensor.left_gram` (proof elided · prova elidida)

```lean
theorem left_gram : GramExtension.GramEqual (𝕜:=ℂ)
    (leftDense (E:=E) (F:=F)) pure := …
```

**def** `F1Fecho.CompletedTensor.collapseLeft`

```lean
def collapseLeft : CT (Completion E) F ≃ₗᵢ[ℂ] CT E F :=
  GramExtension.equivalence leftDense pure left_gram leftDense_total pure_total
```

**theorem** `F1Fecho.CompletedTensor.collapseLeft_pure` (proof elided · prova elidida)

```lean
theorem collapseLeft_pure (x:E) (y:F) :
    collapseLeft (pure ((x:Completion E),y))=pure (x,y) := …
```

**def** `F1Fecho.CompletedTensor.congr`

```lean
def congr (u:E≃ₗᵢ[ℂ]E') (v:F≃ₗᵢ[ℂ]F') : CT E F≃ₗᵢ[ℂ]CT E' F' :=
  completionEquiv (TensorProduct.congrIsometry u v)
```

**def** `F1Fecho.CompletedTensor.comm`

```lean
def comm : CT E F≃ₗᵢ[ℂ]CT F E := completionEquiv (TensorProduct.commIsometry ℂ E F)
```

**def** `F1Fecho.CompletedTensor.assoc`

```lean
def assoc : CT (E⊗[ℂ]F) G≃ₗᵢ[ℂ]CT E (F⊗[ℂ]G) :=
  completionEquiv (TensorProduct.assocIsometry ℂ E F G)
```

**theorem** `F1Fecho.CompletedTensor.congr_pure` (proof elided · prova elidida)

```lean
theorem congr_pure (u:E≃ₗᵢ[ℂ]E') (v:F≃ₗᵢ[ℂ]F') (x:E) (y:F) :
    congr u v (pure (x,y))=pure (u x,v y) := …
```

**theorem** `F1Fecho.CompletedTensor.comm_pure` (proof elided · prova elidida)

```lean
theorem comm_pure (x:E) (y:F) : comm (pure (x,y))=pure (y,x) := …
```

**theorem** `F1Fecho.CompletedTensor.assoc_pure` (proof elided · prova elidida)

```lean
theorem assoc_pure (x:E) (y:F) (z:G) : assoc (pure (x⊗ₜ[ℂ]y,z))=pure (x,y⊗ₜ[ℂ]z) := …
```

**def** `F1Fecho.CompletedTensor.completeRight`

```lean
def completeRight : CT E F≃ₗᵢ[ℂ]CT E (Completion F) :=
  (comm (E:=E) (F:=F)).trans ((collapseLeft (E:=F) (F:=E)).symm.trans comm)
```

**theorem** `F1Fecho.CompletedTensor.completeRight_pure` (proof elided · prova elidida)

```lean
theorem completeRight_pure (x:E) (y:F) :
    completeRight (pure (x,y))=pure (x,(y:Completion F)) := …
```

### `TGLExt.F1Fecho394.ConcreteLightRayNet` · v393 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ConcreteLightRayNet.lean)

> # A concrete standard-subspace net on the light ray
> [DERIVED — sandbox candidate]
> The objects below are constructed from the existing O16 operators and the
> existing Fourier-transported standard subspace. No standardness or isotony
> field is postulated. This is a real-subspace net of one-particle half-lines;
> it is not a von Neumann algebra net in four-dimensional spacetime.
> The final negative control preserves the existing obstruction to promoting
> a single null translation coordinate to faithful four-dimensional translations.

**instance** `(instance)`

```lean
local instance : Module ℝ L2R := NormedSpace.complexToReal.toModule
```

**instance** `(instance)`

```lean
local instance : NormedSpace ℝ L2R := NormedSpace.complexToReal
```

**theorem** `F1Rede.LightRay.translation_add_apply` (proof elided · prova elidida)

```lean
theorem translation_add_apply (a b : ℝ) (f : L2R) :
    U (a+b) f = U a (U b f) := …
```

**theorem** `F1Rede.LightRay.translation_inv_apply` (proof elided · prova elidida)

```lean
theorem translation_inv_apply (a : ℝ) (f : L2R) : U (-a) (U a f) = f := …
```

**def** `F1Rede.LightRay.translationEquiv`

> The concrete null translations are continuous complex linear equivalences.

```lean
def translationEquiv (a : ℝ) : L2R ≃L[ℂ] L2R where
  toLinearEquiv :=
    { (U a).toLinearMap with
      invFun := U (-a)
      left_inv := translation_inv_apply a
      right_inv := by
        intro f
        change U a (U (-a) f) = f
        simpa only [neg_neg] using translation_inv_apply (-a) f }
  continuous_toFun := (U a).continuous
  continuous_invFun := (U (-a)).continuous
```

**theorem** `F1Rede.LightRay.transport_mulI` (proof elided · prova elidida)

```lean
theorem transport_mulI (e : L2R ≃L[ℂ] L2R) (S : ClosedSubmodule ℝ L2R) :
    S.mulI.mapEquiv (e.restrictScalars ℝ) =
      (S.mapEquiv (e.restrictScalars ℝ)).mulI := …
```

**def** `F1Rede.LightRay.transportStandard`

> Standardness is proved by transport through a complex linear equivalence.

```lean
def transportStandard (e : L2R ≃L[ℂ] L2R) (K : StandardSubspace L2R) :
    StandardSubspace L2R where
  toClosedSubmodule := K.toClosedSubmodule.mapEquiv (e.restrictScalars ℝ)
  IsSeparating := by
    rw [← transport_mulI, ← ClosedSubmodule.mapEquiv_inf_eq,
      K.IsSeparating, ClosedSubmodule.mapEquiv_bot_eq_bot]
  IsCyclic := by
    rw [← transport_mulI, ← ClosedSubmodule.mapEquiv_sup_eq,
      K.IsCyclic, ClosedSubmodule.mapEquiv_top_eq_top]
```

**def** `F1Rede.LightRay.halfline`

> K(a) = U(a) K(0), with the existing O16 standard subspace at a=0.

```lean
def halfline (a : ℝ) : StandardSubspace L2R :=
  transportStandard (translationEquiv a) (rapidityStandardSubspace (2 * Real.pi^2))
```

**theorem** `F1Rede.LightRay.mem_halfline` (proof elided · prova elidida)

```lean
theorem mem_halfline (a : ℝ) (f : L2R) :
    f ∈ (halfline a).toClosedSubmodule ↔
      U (-a) f ∈ (rapidityStandardSubspace (2 * Real.pi^2)).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.mem_halfline_image` (proof elided · prova elidida)

```lean
theorem mem_halfline_image (a : ℝ) (f : L2R) :
    f ∈ (halfline a).toClosedSubmodule ↔
      ∃ g ∈ (rapidityStandardSubspace (2 * Real.pi^2)).toClosedSubmodule, U a g = f := …
```

**theorem** `F1Rede.LightRay.halfline_zero` (proof elided · prova elidida)

```lean
theorem halfline_zero :
    (halfline 0).toClosedSubmodule =
      (rapidityStandardSubspace (2 * Real.pi^2)).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.halfline_antitone` (proof elided · prova elidida)

> Inclusion follows from the proved O16 half-sided isotony.

```lean
theorem halfline_antitone {a b : ℝ} (hab : a ≤ b) :
    (halfline b).toClosedSubmodule ≤ (halfline a).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.translation_covariance` (proof elided · prova elidida)

> Every real translation transports the actual half-line, in both directions.

```lean
theorem translation_covariance (t a : ℝ) (f : L2R) :
    U t f ∈ (halfline (t+a)).toClosedSubmodule ↔
      f ∈ (halfline a).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.translation_image` (proof elided · prova elidida)

```lean
theorem translation_image (t a : ℝ) :
    (halfline a).toClosedSubmodule.mapEquiv ((translationEquiv t).restrictScalars ℝ) =
      (halfline (t+a)).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.no_four_dimensional_promotion` (proof elided · prova elidida)

> The ray cannot supply faithful four-dimensional translations through one
> linear coordinate. This is a proved negative control, not a missing import.

```lean
theorem no_four_dimensional_promotion (ell : (Fin 4 → ℝ) →ₗ[ℝ] ℝ) :
    ∃ a : Fin 4 → ℝ, a ≠ 0 ∧ U (ell a) = 1 := …
```

**theorem** `F1Rede.LightRay.phase_reflection` (proof elided · prova elidida)

```lean
theorem phase_reflection (s x : ℝ) :
    star (characterPhase s (-x)) = characterPhase s x := …
```

**theorem** `F1Rede.LightRay.character_preserves_standard` (proof elided · prova elidida)

> The multiplier preserves the actual domain and fixed-point equation of
> Tomita. Domain membership is obtained from the proved multiplier graph.

```lean
theorem character_preserves_standard (c s : ℝ) (f : L2R)
    (hf : f ∈ (continuousStandardSubspace c).toClosedSubmodule) :
    characterMultiplier s f ∈ (continuousStandardSubspace c).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.dilation_preserves_origin` (proof elided · prova elidida)

```lean
theorem dilation_preserves_origin (s : ℝ) (f : L2R)
    (hf : f ∈ (rapidityStandardSubspace (2 * Real.pi^2)).toClosedSubmodule) :
    D s f ∈ (rapidityStandardSubspace (2 * Real.pi^2)).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.dilation_origin_iff` (proof elided · prova elidida)

```lean
theorem dilation_origin_iff (s : ℝ) (f : L2R) :
    D s f ∈ (rapidityStandardSubspace (2 * Real.pi^2)).toClosedSubmodule ↔
      f ∈ (rapidityStandardSubspace (2 * Real.pi^2)).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.dilation_intertwines` (proof elided · prova elidida)

```lean
theorem dilation_intertwines (s a : ℝ) (f : L2R) :
    D s (U a f) = U (Real.exp (-s) * a) (D s f) := …
```

**theorem** `F1Rede.LightRay.dilation_covariance` (proof elided · prova elidida)

> Exact dilation covariance of the constructed half-lines.

```lean
theorem dilation_covariance (s a : ℝ) (f : L2R) :
    D s f ∈ (halfline (Real.exp (-s) * a)).toClosedSubmodule ↔
      f ∈ (halfline a).toClosedSubmodule := …
```

**theorem** `F1Rede.LightRay.halfline_ne_bot` (proof elided · prova elidida)

> Non-vacuity follows from cyclicity and the already proved faithfulness
> of the concrete null translations, without a new inhabitedness hypothesis.

```lean
theorem halfline_ne_bot (a : ℝ) : (halfline a).toClosedSubmodule ≠ ⊥ := …
```

**theorem** `F1Rede.LightRay.halfline_exists_nonzero` (proof elided · prova elidida)

```lean
theorem halfline_exists_nonzero (a : ℝ) :
    ∃ f ∈ (halfline a).toClosedSubmodule, f ≠ 0 := …
```

### `TGLExt.F1Fecho394.ConcreteWeylContinuityR2` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ConcreteWeylContinuityR2.lean)

> Norm continuity of the actual exponential map and strong continuity of the
> constructed Weyl family. The closed continuous-orbit subspace is reused from
> the existing sector-continuity construction; no regularity is assumed.

**theorem** `F1Fecho.ConcreteWeyl.exponential_norm_sub` (proof elided · prova elidida)

```lean
theorem exponential_norm_sub (x y : H1) :
    ‖exponential y - exponential x‖ = Real.sqrt
      ((Complex.exp (inner ℂ y y) - Complex.exp (inner ℂ y x) -
        (Complex.exp (inner ℂ x y) - Complex.exp (inner ℂ x x))).re) := …
```

**theorem** `F1Fecho.ConcreteWeyl.exponential_continuous` (proof elided · prova elidida)

```lean
theorem exponential_continuous : Continuous exponential := …
```

**theorem** `F1Fecho.ConcreteWeyl.amplitude_continuous` (proof elided · prova elidida)

```lean
theorem amplitude_continuous (g : H1) : Continuous (fun f : H1 => amplitude f g) := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_strongly_continuous` (proof elided · prova elidida)

```lean
theorem W_strongly_continuous (ψ : F) : Continuous (fun f : H1 => W f ψ) := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_regular` (proof elided · prova elidida)

```lean
theorem W_regular (f : H1) (ψ : F) : Continuous (fun t : ℝ => W (t • f) ψ) := …
```

### `TGLExt.F1Fecho394.ConcreteWeylR1` · v393 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ConcreteWeylR1.lean)

> Concrete Weyl operators on the original canonical bosonic Fock, constructed
> from its total exponential vectors. No Weyl/CCR, covariance or totality fields
> are assumed. R(K), isotony, locality and covariance are instantiated here.
> The global vacuum cyclicity below concerns K=top; it is NOT wedge cyclicity.
> The restricted boost flow still takes a LightNetData as the localization input.

**def** `F1Fecho.ConcreteWeyl.D`

```lean
def D (f : H1) : F ≃ₗᵢ[ℂ] F :=
  F1Fecho.WeylConstruction.D exponential exponential_inner exponential_total f
```

**def** `F1Fecho.ConcreteWeyl.W`

```lean
def W (f : H1) : F →L[ℂ] F :=
  F1Fecho.WeylConstruction.W exponential exponential_inner exponential_total f
```

**theorem** `F1Fecho.ConcreteWeyl.W_exponential` (proof elided · prova elidida)

```lean
theorem W_exponential (f g : H1) : W f (exponential g) =
    amplitude f g • exponential (g+f) := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_zero` (proof elided · prova elidida)

```lean
theorem W_zero : W 0 = 1 := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_ccr` (proof elided · prova elidida)

```lean
theorem W_ccr (f g : H1) : W f * W g = phase f g • W (f+g) := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_star` (proof elided · prova elidida)

```lean
theorem W_star (f : H1) : star (W f) = W (-f) := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_local` (proof elided · prova elidida)

```lean
theorem W_local (f g : H1) (h : (inner ℂ f g).im = 0) : Commute (W f) (W g) := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_covariance` (proof elided · prova elidida)

```lean
theorem W_covariance (u : H1 ≃ₗᵢ[ℂ] H1) (f : H1) :
    (gamma u).conjStarAlgEquiv (W f) = W (u f) := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_vacuum` (proof elided · prova elidida)

```lean
theorem W_vacuum (f : H1) : W f vacuum = amplitude f 0 • exponential f := …
```

**theorem** `F1Fecho.ConcreteWeyl.vacuum_characteristic` (proof elided · prova elidida)

```lean
theorem vacuum_characteristic (f : H1) :
    inner ℂ vacuum (W f vacuum) = Complex.exp (-((‖f‖ : ℂ)^2)/2) := …
```

**theorem** `F1Fecho.ConcreteWeyl.vacuum_orbit_total` (proof elided · prova elidida)

```lean
theorem vacuum_orbit_total :
    (Submodule.span ℂ (Set.range (fun f : H1 => W f vacuum))).topologicalClosure = ⊤ := …
```

**def** `F1Fecho.ConcreteWeyl.R`

```lean
def R (K : Submodule ℝ H1) : VonNeumannAlgebra F := F1Fecho.WeylNet.R W K
```

**theorem** `F1Fecho.ConcreteWeyl.R_mono` (proof elided · prova elidida)

```lean
theorem R_mono (K K' : Submodule ℝ H1) (h : K ≤ K') :
    (R K : Set (F →L[ℂ] F)) ⊆ R K' := …
```

**theorem** `F1Fecho.ConcreteWeyl.R_local` (proof elided · prova elidida)

```lean
theorem R_local (K K' : Submodule ℝ H1)
    (h : ∀ f ∈ K, ∀ g ∈ K', (inner ℂ f g).im = 0) :
    ∀ x ∈ R K, ∀ y ∈ R K', Commute x y := …
```

**theorem** `F1Fecho.ConcreteWeyl.R_covariance` (proof elided · prova elidida)

```lean
theorem R_covariance (u : H1 ≃ₗᵢ[ℂ] H1) (K K' : Submodule ℝ H1)
    (h : ∀ f, f ∈ K ↔ u f ∈ K') (x : F →L[ℂ] F) :
    x ∈ R K ↔ (gamma u).conjStarAlgEquiv x ∈ R K' := …
```

**theorem** `F1Fecho.ConcreteWeyl.W_mem_R` (proof elided · prova elidida)

```lean
theorem W_mem_R (K : Submodule ℝ H1) (f : H1) (hf : f ∈ K) : W f ∈ R K := …
```

**theorem** `F1Fecho.ConcreteWeyl.global_vacuum_cyclic` (proof elided · prova elidida)

```lean
theorem global_vacuum_cyclic :
    (Submodule.span ℂ ((fun a : F →L[ℂ] F => a vacuum) ''
      (R ⊤ : Set (F →L[ℂ] F)))).topologicalClosure = ⊤ := …
```

**def** `F1Fecho.ConcreteWeyl.wedgeFlow`

```lean
def wedgeFlow (L : TGLExt.QGSolution.LightNetData) (t : ℝ) :
    (R (L.K TGL.SpecificAQFT.rightWedge)).toStarSubalgebra ≃⋆ₐ[ℂ]
    (R (L.K TGL.SpecificAQFT.rightWedge)).toStarSubalgebra :=
  F1Fecho.WeylFlow.wedgeFlow W W_star W_covariance L t
```

**theorem** `F1Fecho.ConcreteWeyl.wedgeFlow_zero` (proof elided · prova elidida)

```lean
theorem wedgeFlow_zero (L : TGLExt.QGSolution.LightNetData) :
    wedgeFlow L 0 = StarAlgEquiv.refl := …
```

**theorem** `F1Fecho.ConcreteWeyl.wedgeFlow_add` (proof elided · prova elidida)

```lean
theorem wedgeFlow_add (L : TGLExt.QGSolution.LightNetData) (s t : ℝ) :
    wedgeFlow L (s+t) = (wedgeFlow L s).trans (wedgeFlow L t) := …
```

### `TGLExt.F1Fecho394.ContinuousHomIntertwiningR2` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ContinuousHomIntertwiningR2.lean)

> Naturality under a bounded intertwiner, which need not be invertible.
> The compact function algebra is generated densely by the coordinate and its
> conjugate; no identification of different Hilbert spaces is presumed.

**theorem** `F1Fecho.ContinuousIntertwining.hom_intertwine` (proof elided · prova elidida)

```lean
theorem hom_intertwine
    (hgen:V.comp (φ (.restrict s (.id ℂ)))=(ψ (.restrict s (.id ℂ))).comp V)
    (hstar:V.comp (φ (star (.restrict s (.id ℂ))))=(ψ (star (.restrict s (.id ℂ)))).comp V)
    (f:C(s,ℂ)) : V.comp (φ f)=(ψ f).comp V := …
```

**theorem** `F1Fecho.ContinuousIntertwining.hom_intertwine_selfadjoint` (proof elided · prova elidida)

```lean
theorem hom_intertwine_selfadjoint
    (hφs:IsSelfAdjoint (φ (.restrict s (.id ℂ))))
    (hψs:IsSelfAdjoint (ψ (.restrict s (.id ℂ))))
    (hgen:V.comp (φ (.restrict s (.id ℂ)))=(ψ (.restrict s (.id ℂ))).comp V)
    (f:C(s,ℂ)) : V.comp (φ f)=(ψ f).comp V := …
```

### `TGLExt.F1Fecho394.CreationAndSegalR2` · v393 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CreationAndSegalR2.lean)

> Actual creation and symmetric Segal operators on the existing dense
> exponential domain. The creation output is not claimed to remain in that
> domain. Closed adjoints give closed extensions; essential self-adjointness,
> the Weyl-generator identity, spacetime smearing and Maxwell stress are separate.

**def** `F1Fecho.Creation.creationCombination`

```lean
def creationCombination (f : H1) : (H1 →₀ ℂ) →ₗ[ℂ] F :=
  Finsupp.linearCombination ℂ (creationVector f)
```

**theorem** `F1Fecho.Creation.inner_creationCombination` (proof elided · prova elidida)

```lean
theorem inner_creationCombination (f h : H1) (c : H1 →₀ ℂ) :
    inner ℂ (exponential h) (creationCombination f c) =
      inner ℂ h f * inner ℂ (exponential h) (synthesize c) := …
```

**theorem** `F1Fecho.Creation.creationCombination_kernel` (proof elided · prova elidida)

```lean
theorem creationCombination_kernel (f : H1) (c : H1 →₀ ℂ) (hc : synthesize c = 0) :
    creationCombination f c = 0 := …
```

**theorem** `F1Fecho.Creation.creationCombination_eq` (proof elided · prova elidida)

```lean
theorem creationCombination_eq (f : H1) (c d : H1 →₀ ℂ)
    (h : synthesize c = synthesize d) : creationCombination f c = creationCombination f d := …
```

**def** `F1Fecho.Creation.creationOnDomain`

```lean
def creationOnDomain (f : H1) : domain →ₗ[ℂ] F where
  toFun x := creationCombination f (preimage x)
  map_add' x y := by
    rw [← map_add]
    apply creationCombination_eq
    rw [map_add,preimage_spec,preimage_spec,preimage_spec]
    rfl
  map_smul' z x := by
    change creationCombination f (preimage (z • x)) = z • creationCombination f (preimage x)
    rw [← map_smul]
    apply creationCombination_eq
    rw [map_smul,preimage_spec,preimage_spec]
    rfl
```

**def** `F1Fecho.Creation.creation`

```lean
def creation (f : H1) : F →ₗ.[ℂ] F where
  domain := domain
  toFun := creationOnDomain f
```

**theorem** `F1Fecho.Creation.creation_exponential` (proof elided · prova elidida)

```lean
theorem creation_exponential (f g : H1) :
    creation f ⟨exponential g,exponential_mem_domain g⟩ = creationVector f g := …
```

**theorem** `F1Fecho.Creation.finite_pairing` (proof elided · prova elidida)

```lean
theorem finite_pairing (f : H1) (c d : H1 →₀ ℂ) :
    inner ℂ (weighted f c) (synthesize d) =
      inner ℂ (synthesize c) (creationCombination f d) := …
```

**theorem** `F1Fecho.Creation.annihilation_creation_formalAdjoint` (proof elided · prova elidida)

```lean
theorem annihilation_creation_formalAdjoint (f : H1) :
    (annihilation f).IsFormalAdjoint (creation f) := …
```

**theorem** `F1Fecho.Creation.creation_dense` (proof elided · prova elidida)

```lean
theorem creation_dense (f : H1) : Dense ((creation f).domain : Set F) := …
```

**theorem** `F1Fecho.Creation.creation_le_annihilation_adjoint` (proof elided · prova elidida)

```lean
theorem creation_le_annihilation_adjoint (f : H1) : creation f ≤ (annihilation f).adjoint := …
```

**theorem** `F1Fecho.Creation.annihilation_le_creation_adjoint` (proof elided · prova elidida)

```lean
theorem annihilation_le_creation_adjoint (f : H1) : annihilation f ≤ (creation f).adjoint := …
```

**theorem** `F1Fecho.Creation.annihilation_has_closed_extension` (proof elided · prova elidida)

```lean
theorem annihilation_has_closed_extension (f : H1) :
    ∃ T : F →ₗ.[ℂ] F, T.IsClosed ∧ annihilation f ≤ T := …
```

**theorem** `F1Fecho.Creation.creation_has_closed_extension` (proof elided · prova elidida)

```lean
theorem creation_has_closed_extension (f : H1) :
    ∃ T : F →ₗ.[ℂ] F, T.IsClosed ∧ creation f ≤ T := …
```

**theorem** `F1Fecho.Creation.exponential_inner_oneParticle` (proof elided · prova elidida)

```lean
theorem exponential_inner_oneParticle (h f : H1) :
    inner ℂ (exponential h) (oneParticle f) = inner ℂ h f := …
```

**theorem** `F1Fecho.Creation.creationVector_zero` (proof elided · prova elidida)

```lean
theorem creationVector_zero (f : H1) : creationVector f 0 = oneParticle f := …
```

**theorem** `F1Fecho.Creation.creation_vacuum` (proof elided · prova elidida)

```lean
theorem creation_vacuum (f : H1) : creation f ⟨vacuum,vacuum_mem_domain⟩ = oneParticle f := …
```

**def** `F1Fecho.Creation.segal`

```lean
def segal (f : H1) : F →ₗ.[ℂ] F where
  domain := domain
  toFun := ((Real.sqrt 2)⁻¹ : ℂ) • (onDomain f + creationOnDomain f)
```

**theorem** `F1Fecho.Creation.segal_formal_selfadjoint` (proof elided · prova elidida)

```lean
theorem segal_formal_selfadjoint (f : H1) : (segal f).IsFormalAdjoint (segal f) := …
```

**theorem** `F1Fecho.Creation.segal_dense` (proof elided · prova elidida)

```lean
theorem segal_dense (f : H1) : Dense ((segal f).domain : Set F) := …
```

**theorem** `F1Fecho.Creation.segal_has_closed_extension` (proof elided · prova elidida)

```lean
theorem segal_has_closed_extension (f : H1) :
    ∃ T : F →ₗ.[ℂ] F, T.IsClosed ∧ segal f ≤ T := …
```

**theorem** `F1Fecho.Creation.segal_vacuum` (proof elided · prova elidida)

```lean
theorem segal_vacuum (f : H1) :
    segal f ⟨vacuum,vacuum_mem_domain⟩ = ((Real.sqrt 2)⁻¹ : ℂ) • oneParticle f := …
```

### `TGLExt.F1Fecho394.DeficiencyCriterionR5` · v393 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/DeficiencyCriterionR5.lean)

> A closed symmetric operator is self-adjoint when both actual adjoint
> nonreal eigenspaces vanish. Proof by projection onto its closed L2 graph.
> No self-adjoint extension or resolvent surjectivity is assumed.

**theorem** `F1Fecho.DeficiencyCriterion.selfAdjoint_of_no_deficiency` (proof elided · prova elidida)

```lean
 theorem selfAdjoint_of_no_deficiency (G : H →ₗ.[ℂ] H)
    (hc : G.IsClosed) (hs : G.IsFormalAdjoint G) (hd : Dense (G.domain : Set H))
    (hplus : ∀ x : H, (x,Complex.I • x) ∈ G.adjoint.graph → x=0)
    (hminus : ∀ x : H, (x,-Complex.I • x) ∈ G.adjoint.graph → x=0) :
    IsSelfAdjoint G := …
```

### `TGLExt.F1Fecho394.DeviceRootObstructionR4` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/DeviceRootObstructionR4.lean)

> The one-excitation jump already written in the device/clock contract is
> J=|b><a|+|c><b| on the basis (a,b,c). This file formalizes the existing
> Schrodinger-picture obstruction: its isolated dissipator is not unital,
> whereas every Hermitian-jump dissipator annihilates the identity.
> Thus no change by a unital algebra equivalence, even with nonzero time scaling,
> identifies these isolated generators. This does not exclude a dilation,
> effective reduction, additional balancing channels, or the full device model.
> It does not concern the always-unital Heisenberg dual of a trace-preserving map.

**abbrev** `F1Fecho.DeviceRootObstruction.M`

```lean
abbrev M := Matrix (Fin 3) (Fin 3) ℂ
```

**def** `F1Fecho.DeviceRootObstruction.dissipator`

```lean
def dissipator (L ρ : M) : M :=
  L * ρ * Lᴴ - (1/2 : ℂ) • (Lᴴ * L * ρ + ρ * Lᴴ * L)
```

**theorem** `F1Fecho.DeviceRootObstruction.dissipator_one` (proof elided · prova elidida)

```lean
theorem dissipator_one (L : M) : dissipator L 1 = L*Lᴴ-Lᴴ*L := …
```

**theorem** `F1Fecho.DeviceRootObstruction.hermitian_jump_annihilates_one` (proof elided · prova elidida)

```lean
theorem hermitian_jump_annihilates_one (L : M) (hL : Lᴴ=L) : dissipator L 1 = 0 := …
```

**def** `F1Fecho.DeviceRootObstruction.deviceJump`

```lean
def deviceJump : M := fun i j => if (i.val=1 ∧ j.val=0) ∨ (i.val=2 ∧ j.val=1) then 1 else 0
```

**theorem** `F1Fecho.DeviceRootObstruction.device_jump_on_one` (proof elided · prova elidida)

```lean
theorem device_jump_on_one : dissipator deviceJump 1 = (fun i j => if i.val=j.val then (if i.val=0 then -1 else if i.val=2 then 1 else 0) else 0) := …
```

**theorem** `F1Fecho.DeviceRootObstruction.device_jump_not_unital` (proof elided · prova elidida)

```lean
theorem device_jump_not_unital : dissipator deviceJump 1 ≠ 0 := …
```

**def** `F1Fecho.DeviceRootObstruction.generator`

```lean
def generator (H L : M) (rate : ℂ) (ρ : M) : M :=
  -Complex.I • (H*ρ-ρ*H) + rate • dissipator L ρ
```

**theorem** `F1Fecho.DeviceRootObstruction.generator_one` (proof elided · prova elidida)

```lean
theorem generator_one (H L : M) (rate : ℂ) :
    generator H L rate 1 = rate • dissipator L 1 := …
```

**theorem** `F1Fecho.DeviceRootObstruction.no_unital_conjugacy` (proof elided · prova elidida)

```lean
theorem no_unital_conjugacy (H K L : M) (hL : Lᴴ=L)
    (rate otherRate : ℂ) (hrate : rate ≠ 0) (e : M ≃ₐ[ℂ] M) :
    ¬ ∀ ρ : M, generator H deviceJump rate ρ = e (generator K L otherRate (e.symm ρ)) := …
```

### `TGLExt.F1Fecho394.ExponentialAnnihilationR2` · v393 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialAnnihilationR2.lean)

> The annihilation map on the actual canonical Fock exponential domain.
> Well-definedness is proved by differentiating the already proved exponential
> inner kernel. No boundedness, creation operator, physical smearing, stress tensor,
> or Maxwell equation is assumed or asserted. The domain is dense and concrete.

**def** `F1Fecho.Annihilation.synthesize`

```lean
def synthesize : (H1 →₀ ℂ) →ₗ[ℂ] F := Finsupp.linearCombination ℂ exponential
```

**def** `F1Fecho.Annihilation.weighted`

```lean
def weighted (f : H1) : (H1 →₀ ℂ) →ₗ[ℂ] F :=
  Finsupp.linearCombination ℂ (fun g => inner ℂ f g • exponential g)
```

**theorem** `F1Fecho.Annihilation.weighted_kernel` (proof elided · prova elidida)

```lean
theorem weighted_kernel (f : H1) (c : H1 →₀ ℂ) (hc : synthesize c = 0) :
    weighted f c = 0 := …
```

**theorem** `F1Fecho.Annihilation.weighted_eq_of_synthesize_eq` (proof elided · prova elidida)

```lean
theorem weighted_eq_of_synthesize_eq (f : H1) (c d : H1 →₀ ℂ)
    (h : synthesize c = synthesize d) : weighted f c = weighted f d := …
```

**def** `F1Fecho.Annihilation.domain`

```lean
def domain : Submodule ℂ F := LinearMap.range synthesize
```

**def** `F1Fecho.Annihilation.preimage`

```lean
def preimage (x : domain) : H1 →₀ ℂ := Classical.choose x.property
```

**theorem** `F1Fecho.Annihilation.preimage_spec` (proof elided · prova elidida)

```lean
theorem preimage_spec (x : domain) : synthesize (preimage x) = x := …
```

**def** `F1Fecho.Annihilation.onDomain`

```lean
def onDomain (f : H1) : domain →ₗ[ℂ] F where
  toFun x := weighted f (preimage x)
  map_add' x y := by
    rw [← map_add]
    apply weighted_eq_of_synthesize_eq
    rw [map_add,preimage_spec,preimage_spec,preimage_spec]
    rfl
  map_smul' z x := by
    change weighted f (preimage (z • x)) = z • weighted f (preimage x)
    rw [← map_smul]
    apply weighted_eq_of_synthesize_eq
    rw [map_smul,preimage_spec,preimage_spec]
    rfl
```

**def** `F1Fecho.Annihilation.annihilation`

```lean
def annihilation (f : H1) : F →ₗ.[ℂ] F where
  domain := domain
  toFun := onDomain f
```

**theorem** `F1Fecho.Annihilation.exponential_mem_domain` (proof elided · prova elidida)

```lean
theorem exponential_mem_domain (g : H1) : exponential g ∈ domain := …
```

**theorem** `F1Fecho.Annihilation.annihilation_exponential` (proof elided · prova elidida)

```lean
theorem annihilation_exponential (f g : H1) :
    annihilation f ⟨exponential g, exponential_mem_domain g⟩ = inner ℂ f g • exponential g := …
```

**theorem** `F1Fecho.Annihilation.domain_eq_span` (proof elided · prova elidida)

```lean
theorem domain_eq_span : domain = Submodule.span ℂ (Set.range exponential) := …
```

**theorem** `F1Fecho.Annihilation.domain_dense` (proof elided · prova elidida)

```lean
theorem domain_dense : Dense (domain : Set F) := …
```

**theorem** `F1Fecho.Annihilation.vacuum_mem_domain` (proof elided · prova elidida)

```lean
theorem vacuum_mem_domain : vacuum ∈ domain := …
```

**theorem** `F1Fecho.Annihilation.annihilation_vacuum` (proof elided · prova elidida)

```lean
theorem annihilation_vacuum (f : H1) : annihilation f ⟨vacuum,vacuum_mem_domain⟩ = 0 := …
```

**theorem** `F1Fecho.Annihilation.exponential_ne_zero` (proof elided · prova elidida)

```lean
theorem exponential_ne_zero (g : H1) : exponential g ≠ 0 := …
```

**theorem** `F1Fecho.Annihilation.annihilation_nonzero` (proof elided · prova elidida)

```lean
theorem annihilation_nonzero (f : H1) (hf : f ≠ 0) :
    annihilation f ⟨exponential f,exponential_mem_domain f⟩ ≠ 0 := …
```

### `TGLExt.F1Fecho394.ExponentialCreationVectorR2` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialCreationVectorR2.lean)

> Creation vectors by a Bochner Cauchy integral of the existing Fock
> exponentials. Only their previously proved continuity and Gram kernel are used.
> No creation operator or vector differentiability is a premise.

**theorem** `F1Fecho.Creation.map_circleIntegral` (proof elided · prova elidida)

```lean
theorem map_circleIntegral {E G : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    [CompleteSpace E] [NormedAddCommGroup G] [NormedSpace ℂ G] [CompleteSpace G]
    (L : E →L[ℂ] G) (v : ℂ → E) (hv : CircleIntegrable v 0 1) :
    L (∮ z in C(0,1), v z) = ∮ z in C(0,1), L (v z) := …
```

**def** `F1Fecho.Creation.integrand`

```lean
def integrand (f g : H1) (z : ℂ) : F := (1 / z^2) • exponential (g + z • f)
```

**theorem** `F1Fecho.Creation.integrand_integrable` (proof elided · prova elidida)

```lean
theorem integrand_integrable (f g : H1) : CircleIntegrable (integrand f g) 0 1 := …
```

**def** `F1Fecho.Creation.creationVector`

```lean
def creationVector (f g : H1) : F :=
  (2 * Real.pi * I : ℂ)⁻¹ • ∮ z in C(0,1), integrand f g z
```

**theorem** `F1Fecho.Creation.exponential_inner_creationVector` (proof elided · prova elidida)

```lean
theorem exponential_inner_creationVector (h f g : H1) :
    inner ℂ (exponential h) (creationVector f g) =
      inner ℂ h f * Complex.exp (inner ℂ h g) := …
```

### `TGLExt.F1Fecho394.ExponentialDirectionalDerivativeR2` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialDirectionalDerivativeR2.lean)

> Strong holomorphy and the directional derivative of the existing
> exponential vectors. The vector Cauchy formula follows from the scalar Gram
> kernel and totality. Hence creation is an actual Hilbert derivative.

**theorem** `F1Fecho.Creation.exponential_cauchy` (proof elided · prova elidida)

```lean
theorem exponential_cauchy (f g : H1) (w : ℂ) (hw : w ∈ ball (0:ℂ) 1) :
    ((2*Real.pi*I:ℂ)⁻¹ • ∮ z in C(0,1), (z-w)⁻¹ • exponential (g+z•f)) =
      exponential (g+w•f) := …
```

**theorem** `F1Fecho.Creation.exponential_line_analytic_zero` (proof elided · prova elidida)

```lean
theorem exponential_line_analytic_zero (f g : H1) :
    AnalyticAt ℂ (fun z : ℂ => exponential (g+z•f)) 0 := …
```

**theorem** `F1Fecho.Creation.exponential_line_hasDerivAt` (proof elided · prova elidida)

```lean
theorem exponential_line_hasDerivAt (f g : H1) :
    HasDerivAt (fun z : ℂ => exponential (g+z•f)) (creationVector f g) 0 := …
```

### `TGLExt.F1Fecho394.ExponentialLiftPositiveR2` · v393 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialLiftPositiveR2.lean)

> Positivity of the constructed closed lift on the same Fock space.
> The square-root factor is the existing one-particle multiplier WT(c/2),
> not a newly assumed positive operator. Self-adjointness and identification
> with the algebra-vacuum modular polar factor remain separate obligations.

**theorem** `F1Fecho.ExponentialLiftPositive.graph_pairing` (proof elided · prova elidida)

```lean
private theorem graph_pairing (Q : H1 →ₗ.[ℂ] H1) (hQ : IsSelfAdjoint Q)
    (a b c d : H1) (hab : (a,b) ∈ Q.graph) (hcd : (c,d) ∈ Q.graph) :
    inner ℂ b c = inner ℂ a d := …
```

**def** `F1Fecho.ExponentialLiftPositive.halfOperator`

```lean
def halfOperator : H1 →ₗ.[ℂ] H1 := WT (rootParameter/2)
```

**theorem** `F1Fecho.ExponentialLiftPositive.half_graph_exists` (proof elided · prova elidida)

```lean
theorem half_graph_exists (f : TW.domain) :
    ∃ h : H1, ((f:H1),h) ∈ halfOperator.graph ∧ (h,TW f) ∈ halfOperator.graph := …
```

**def** `F1Fecho.ExponentialLiftPositive.halfValue`

```lean
def halfValue (f : TW.domain) : H1 := Classical.choose (half_graph_exists f)
```

**theorem** `F1Fecho.ExponentialLiftPositive.halfValue_graphs` (proof elided · prova elidida)

```lean
theorem halfValue_graphs (f : TW.domain) :
    ((f:H1),halfValue f) ∈ halfOperator.graph ∧
      (halfValue f,TW f) ∈ halfOperator.graph := …
```

**theorem** `F1Fecho.ExponentialLiftPositive.halfValue_pairing` (proof elided · prova elidida)

```lean
theorem halfValue_pairing (f g : TW.domain) :
    inner ℂ (f:H1) (TW g) = inner ℂ (halfValue f) (halfValue g) := …
```

**theorem** `F1Fecho.ExponentialLiftPositive.exponential_half_pairing` (proof elided · prova elidida)

```lean
theorem exponential_half_pairing (f g : TW.domain) :
    inner ℂ (exponential f) (exponential (TW g)) =
      inner ℂ (exponential (halfValue f)) (exponential (halfValue g)) := …
```

**theorem** `F1Fecho.ExponentialLiftPositive.gram_finite` (proof elided · prova elidida)

```lean
private theorem gram_finite {I : Type*} (a b q : I → F)
    (h : ∀ i j, inner ℂ (a i) (b j) = inner ℂ (q i) (q j)) (c : I →₀ ℂ) :
    inner ℂ (c.sum (fun i z => z • a i)) (c.sum (fun i z => z • b i)) =
      inner ℂ (c.sum (fun i z => z • q i)) (c.sum (fun i z => z • q i)) := …
```

**theorem** `F1Fecho.ExponentialLiftPositive.coreGraph_positive` (proof elided · prova elidida)

```lean
theorem coreGraph_positive (p : F × F) (hp : p ∈ coreGraph TW) :
    0 ≤ (inner ℂ p.1 p.2).re := …
```

**theorem** `F1Fecho.ExponentialLiftPositive.closedGraph_positive` (proof elided · prova elidida)

```lean
theorem closedGraph_positive (p : F × F) (hp : p ∈ closedGraph TW) :
    0 ≤ (inner ℂ p.1 p.2).re := …
```

**theorem** `F1Fecho.ExponentialLiftPositive.canonicalLift_positive` (proof elided · prova elidida)

```lean
theorem canonicalLift_positive (x : canonicalLift.domain) :
    0 ≤ (inner ℂ (x:F) (canonicalLift x)).re := …
```

