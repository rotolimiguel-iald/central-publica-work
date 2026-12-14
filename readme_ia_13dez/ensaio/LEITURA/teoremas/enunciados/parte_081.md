<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 81 of 138 · parte 81 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_080.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_082.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.ExponentialLiftR2` · v393 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialLiftR2.lean)

> Concrete exponential lift of a self-adjoint one-particle operator on the SAME
> constructed Fock space. Its closed graph is the closure of the span of
> (e(f),e(Tf)); functionality is proved from the exponential inner kernel and
> self-adjointness, not assumed. This supplies an actual graph core.
> Self-adjointness/positivity of the CLOSED LIFT, tensor spectral identification,
> and equality with the algebra-vacuum Tomita polar operator remain unclaimed.

**def** `F1Fecho.ExponentialLift.coreGraph`

```lean
def coreGraph : Submodule ℂ (F × F) :=
  Submodule.span ℂ (Set.range (fun f : T.domain => (exponential f, exponential (T f))))
```

**def** `F1Fecho.ExponentialLift.closedGraph`

```lean
def closedGraph : Submodule ℂ (F × F) := (coreGraph T).topologicalClosure
```

**theorem** `F1Fecho.ExponentialLift.domain_complex_dense` (proof elided · prova elidida)

```lean
theorem domain_complex_dense (hT : Dense (T.domain : Set H1)) :
    (Submodule.span ℂ (T.domain.restrictScalars ℝ : Set H1)).topologicalClosure = ⊤ := …
```

**theorem** `F1Fecho.ExponentialLift.exponential_domain_total` (proof elided · prova elidida)

```lean
theorem exponential_domain_total (hT : Dense (T.domain : Set H1)) :
    (Submodule.span ℂ (exponential '' (T.domain : Set H1))).topologicalClosure = ⊤ := …
```

**theorem** `F1Fecho.ExponentialLift.one_particle_pairing` (proof elided · prova elidida)

```lean
theorem one_particle_pairing (hT : IsSelfAdjoint T) (f g : T.domain) :
    inner ℂ (T f) (g : H1) = inner ℂ (f : H1) (T g) := …
```

**theorem** `F1Fecho.ExponentialLift.exponential_pairing` (proof elided · prova elidida)

```lean
theorem exponential_pairing (hT : IsSelfAdjoint T) (f g : T.domain) :
    inner ℂ (exponential (T f)) (exponential g) =
      inner ℂ (exponential f) (exponential (T g)) := …
```

**theorem** `F1Fecho.ExponentialLift.core_pairing` (proof elided · prova elidida)

```lean
theorem core_pairing (hT : IsSelfAdjoint T) (p : F × F) (hp : p ∈ coreGraph T)
    (g : T.domain) : inner ℂ p.2 (exponential g) = inner ℂ p.1 (exponential (T g)) := …
```

**theorem** `F1Fecho.ExponentialLift.closed_pairing` (proof elided · prova elidida)

```lean
theorem closed_pairing (hT : IsSelfAdjoint T) (p : F × F) (hp : p ∈ closedGraph T)
    (g : T.domain) : inner ℂ p.2 (exponential g) = inner ℂ p.1 (exponential (T g)) := …
```

**theorem** `F1Fecho.ExponentialLift.closedGraph_functional` (proof elided · prova elidida)

```lean
theorem closedGraph_functional (hT : IsSelfAdjoint T) (x y z : F)
    (hy : (x,y) ∈ closedGraph T) (hz : (x,z) ∈ closedGraph T) : y = z := …
```

**def** `F1Fecho.ExponentialLift.closedDomain`

```lean
def closedDomain : Submodule ℂ F where
  carrier := {x | ∃ y, (x,y) ∈ closedGraph T}
  zero_mem' := ⟨0,(closedGraph T).zero_mem⟩
  add_mem' := by
    rintro x z ⟨y,hy⟩ ⟨w,hw⟩
    exact ⟨y+w,(closedGraph T).add_mem hy hw⟩
  smul_mem' := by
    rintro c x ⟨y,hy⟩
    exact ⟨c•y,(closedGraph T).smul_mem c hy⟩
```

**def** `F1Fecho.ExponentialLift.closedValue`

```lean
def closedValue (x : closedDomain T) : F := Classical.choose x.property
```

**theorem** `F1Fecho.ExponentialLift.closedValue_graph` (proof elided · prova elidida)

```lean
theorem closedValue_graph (x : closedDomain T) :
    ((x : F),closedValue T x) ∈ closedGraph T := …
```

**def** `F1Fecho.ExponentialLift.closedLift`

```lean
def closedLift (hT : IsSelfAdjoint T) : F →ₗ.[ℂ] F where
  domain := closedDomain T
  toFun :=
    { toFun := closedValue T
      map_add' := fun x z => closedGraph_functional T hT _ _ _
        (closedValue_graph T (x+z)) ((closedGraph T).add_mem (closedValue_graph T x) (closedValue_graph T z))
      map_smul' := fun c x => closedGraph_functional T hT _ _ _
        (closedValue_graph T (c•x)) ((closedGraph T).smul_mem c (closedValue_graph T x)) }
```

**theorem** `F1Fecho.ExponentialLift.closedLift_graph_eq` (proof elided · prova elidida)

```lean
theorem closedLift_graph_eq (hT : IsSelfAdjoint T) : (closedLift T hT).graph = closedGraph T := …
```

**theorem** `F1Fecho.ExponentialLift.closedLift_isClosed` (proof elided · prova elidida)

```lean
theorem closedLift_isClosed (hT : IsSelfAdjoint T) :
    IsClosed ((closedLift T hT).graph : Set (F × F)) := …
```

**theorem** `F1Fecho.ExponentialLift.exponential_mem_domain` (proof elided · prova elidida)

```lean
theorem exponential_mem_domain (f : T.domain) : exponential f ∈ closedDomain T := …
```

**theorem** `F1Fecho.ExponentialLift.closedLift_exponential` (proof elided · prova elidida)

```lean
theorem closedLift_exponential (hT : IsSelfAdjoint T) (f : T.domain) :
    closedLift T hT ⟨exponential f,exponential_mem_domain T f⟩ = exponential (T f) := …
```

**theorem** `F1Fecho.ExponentialLift.closedLift_exponential_sector` (proof elided · prova elidida)

```lean
theorem closedLift_exponential_sector (hT : IsSelfAdjoint T) (f : T.domain) (n : ℕ) :
    (closedLift T hT ⟨exponential f,exponential_mem_domain T f⟩) n =
      (weight n : ℂ) • pureTensor n (T f) := …
```

**theorem** `F1Fecho.ExponentialLift.closedGraph_pairing` (proof elided · prova elidida)

```lean
theorem closedGraph_pairing (hT : IsSelfAdjoint T) (p q : F × F)
    (hp : p ∈ closedGraph T) (hq : q ∈ closedGraph T) :
    inner ℂ p.2 q.1 = inner ℂ p.1 q.2 := …
```

**theorem** `F1Fecho.ExponentialLift.closedLift_isFormalAdjoint` (proof elided · prova elidida)

```lean
theorem closedLift_isFormalAdjoint (hT : IsSelfAdjoint T) :
    (closedLift T hT).IsFormalAdjoint (closedLift T hT) := …
```

**theorem** `F1Fecho.ExponentialLift.closedDomain_dense` (proof elided · prova elidida)

```lean
theorem closedDomain_dense (hT : IsSelfAdjoint T) : Dense (closedDomain T : Set F) := …
```

**theorem** `F1Fecho.ExponentialLift.core_graph_sequence` (proof elided · prova elidida)

> Actual graph-core conclusion: approximation in BOTH graph coordinates.

```lean
theorem core_graph_sequence (hT : IsSelfAdjoint T) (x : (closedLift T hT).domain) :
    ∃ u : ℕ → F × F, (∀ n, u n ∈ coreGraph T) ∧
      Tendsto u atTop (𝓝 ((x : F),closedLift T hT x)) := …
```

**def** `F1Fecho.ExponentialLift.canonicalLift`

```lean
def canonicalLift : F →ₗ.[ℂ] F :=
  closedLift F1Rede.CanonicalWedge.TW F1Rede.CanonicalWedge.TW_selfadjoint
```

**theorem** `F1Fecho.ExponentialLift.canonicalLift_closed` (proof elided · prova elidida)

```lean
theorem canonicalLift_closed : IsClosed (canonicalLift.graph : Set (F × F)) := …
```

**theorem** `F1Fecho.ExponentialLift.canonicalLift_dense` (proof elided · prova elidida)

```lean
theorem canonicalLift_dense : Dense (canonicalLift.domain : Set F) := …
```

**theorem** `F1Fecho.ExponentialLift.canonicalLift_exponential` (proof elided · prova elidida)

```lean
theorem canonicalLift_exponential (f : F1Rede.CanonicalWedge.TW.domain) :
    canonicalLift ⟨exponential f,exponential_mem_domain _ f⟩ =
      exponential (F1Rede.CanonicalWedge.TW f) := …
```

### `TGLExt.F1Fecho394.ExponentialTomitaEqualityR4` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialTomitaEqualityR4.lean)

> Equality of the actual algebra/vacuum Tomita graph with the concrete
> exponential Tomita graph on the same canonical Fock space. The reverse inclusion
> uses proved two-vector bicommutant density and real graph separation. No graph
> core or strong-star density is supplied as an additional hypothesis.

**theorem** `F1Fecho.ExponentialTomitaEquality.algebra_pair_mem_Sexp` (proof elided · prova elidida)

```lean
theorem algebra_pair_mem_Sexp (a : F →L[ℂ] F) (ha : a ∈ FieldWeyl.R K) :
    (a vacuum,(star a) vacuum) ∈
      Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x)) := …
```

**theorem** `F1Fecho.ExponentialTomitaEquality.pair_graph_subset_Sexp_graph` (proof elided · prova elidida)

```lean
theorem pair_graph_subset_Sexp_graph :
    Set.range (fun x : domain KWR => ((x:F),S KWR x)) ⊆
      Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x)) := …
```

**theorem** `F1Fecho.ExponentialTomitaEquality.tomita_graph_eq` (proof elided · prova elidida)

```lean
theorem tomita_graph_eq :
    Set.range (fun x : domain KWR => ((x:F),S KWR x)) =
      Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x)) := …
```

**theorem** `F1Fecho.ExponentialTomitaEquality.tomita_domain_eq` (proof elided · prova elidida)

```lean
theorem tomita_domain_eq : domain KWR = canonicalLift.domain := …
```

**theorem** `F1Fecho.ExponentialTomitaEquality.tomita_action_eq` (proof elided · prova elidida)

```lean
theorem tomita_action_eq (x : domain KWR) :
    S KWR x = Sexp ⟨(x:F),tomita_domain_eq ▸ x.property⟩ := …
```

### `TGLExt.F1Fecho394.ExponentialTomitaInclusionR2` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialTomitaInclusionR2.lean)

> One inclusion of ACTUAL graphs: Sexp is a restriction of the closed
> Tomita operator of R(KWR), vacuum. Reverse inclusion is not assumed or asserted.

**def** `F1Fecho.ExponentialTomitaInclusion.pairLift`

> Transport the output of the actual pair Tomita by Gamma(J), producing a linear map.

```lean
def pairLift : F →ₗ.[ℂ] F where
  domain := domain KWR
  toFun :=
    { toFun := fun x => JF (S KWR x)
      map_add' := by intro x y; rw [map_add,map_add]
      map_smul' := by
        intro c x
        rw [(S KWR).map_smulₛₗ,JF.map_smulₛₗ]
        simp }
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.pairLift_graph_iff` (proof elided · prova elidida)

```lean
theorem pairLift_graph_iff (p : F × F) : p ∈ pairLift.graph ↔
    (p.1,JF p.2) ∈ Set.range (fun x : domain KWR => ((x:F),S KWR x)) := …
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.pairLift_closed` (proof elided · prova elidida)

```lean
theorem pairLift_closed : IsClosed (pairLift.graph : Set (F × F)) := …
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.vacuum_amplitude_star` (proof elided · prova elidida)

```lean
theorem vacuum_amplitude_star (f : H1) : star (amplitude f 0) = amplitude f 0 := …
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.vacuum_amplitude_neg` (proof elided · prova elidida)

```lean
theorem vacuum_amplitude_neg (f : H1) : amplitude (-f) 0 = amplitude f 0 := …
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.weyl_pair_mem` (proof elided · prova elidida)

```lean
theorem weyl_pair_mem (k : K) :
    (exponential (Complex.I•(k:H1)),exponential (Complex.I•Jcandidate k)) ∈ pairLift.graph := …
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.lift_graph_inclusion` (proof elided · prova elidida)

```lean
theorem lift_graph_inclusion : closedGraph TW ≤ pairLift.graph := …
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.Sexp_domain_inclusion` (proof elided · prova elidida)

```lean
theorem Sexp_domain_inclusion (x : canonicalLift.domain) : (x:F) ∈ domain KWR := …
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.Sexp_eq_pair_on_domain` (proof elided · prova elidida)

```lean
theorem Sexp_eq_pair_on_domain (x : canonicalLift.domain) :
    S KWR ⟨(x:F),Sexp_domain_inclusion x⟩ = Sexp x := …
```

**theorem** `F1Fecho.ExponentialTomitaInclusion.Sexp_graph_subset_pair_graph` (proof elided · prova elidida)

```lean
theorem Sexp_graph_subset_pair_graph :
    Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x)) ⊆
      Set.range (fun x : domain KWR => ((x:F),S KWR x)) := …
```

### `TGLExt.F1Fecho394.ExponentialTomitaR2` · v393 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialTomitaR2.lean)

> Closed, densely-defined involution obtained from the exponential lift and
> concrete Gamma(J). This is an actual operator on the same Fock space, with a
> proved graph invariance. Equality with the Tomita operator of the Weyl algebra
> and vacuum is NOT asserted here.

**abbrev** `F1Fecho.ExponentialTomita.JF`

```lean
abbrev JF := canonicalFockJ
```

**theorem** `F1Fecho.ExponentialTomita.JF_exponential` (proof elided · prova elidida)

```lean
theorem JF_exponential (f : H1) : JF (exponential f) = exponential (Jcandidate f) := …
```

**theorem** `F1Fecho.ExponentialTomita.TW_SW` (proof elided · prova elidida)

```lean
theorem TW_SW (f : TW.domain) : TW ⟨SW TW Jcandidate f,SW_maps f⟩ = Jcandidate f := …
```

**def** `F1Fecho.ExponentialTomita.flipJ`

```lean
def flipJ (p : F × F) : F × F := (JF p.2,JF p.1)
```

**theorem** `F1Fecho.ExponentialTomita.flipJ_continuous` (proof elided · prova elidida)

```lean
theorem flipJ_continuous : Continuous flipJ := …
```

**theorem** `F1Fecho.ExponentialTomita.flipJ_involutive` (proof elided · prova elidida)

```lean
theorem flipJ_involutive (p : F × F) : flipJ (flipJ p) = p := …
```

**theorem** `F1Fecho.ExponentialTomita.coreGraph_flipJ` (proof elided · prova elidida)

```lean
theorem coreGraph_flipJ (p : F × F) (hp : p ∈ coreGraph TW) : flipJ p ∈ coreGraph TW := …
```

**theorem** `F1Fecho.ExponentialTomita.closedGraph_flipJ` (proof elided · prova elidida)

```lean
theorem closedGraph_flipJ (p : F × F) (hp : p ∈ closedGraph TW) :
    flipJ p ∈ closedGraph TW := …
```

**def** `F1Fecho.ExponentialTomita.Sexp`

> Constructed exponential Tomita candidate, without algebra identification.

```lean
def Sexp : canonicalLift.domain →ₛₗ[starRingEnd ℂ] F :=
  (genericTomita canonicalLift JF).toFun
```

**theorem** `F1Fecho.ExponentialTomita.Sexp_maps_domain` (proof elided · prova elidida)

```lean
theorem Sexp_maps_domain (x : canonicalLift.domain) : Sexp x ∈ canonicalLift.domain := …
```

**theorem** `F1Fecho.ExponentialTomita.Sexp_involutive` (proof elided · prova elidida)

```lean
theorem Sexp_involutive (x : canonicalLift.domain) :
    Sexp ⟨Sexp x,Sexp_maps_domain x⟩ = x := …
```

**theorem** `F1Fecho.ExponentialTomita.Sexp_graph_iff` (proof elided · prova elidida)

```lean
theorem Sexp_graph_iff (p : F × F) :
    p ∈ Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x)) ↔
      (p.1,JF p.2) ∈ closedGraph TW := …
```

**theorem** `F1Fecho.ExponentialTomita.Sexp_closed` (proof elided · prova elidida)

```lean
theorem Sexp_closed :
    IsClosed (Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x))) := …
```

**theorem** `F1Fecho.ExponentialTomita.Sexp_dense` (proof elided · prova elidida)

```lean
theorem Sexp_dense : Dense (canonicalLift.domain : Set F) := …
```

**theorem** `F1Fecho.ExponentialTomita.Sexp_exponential` (proof elided · prova elidida)

```lean
theorem Sexp_exponential (f : TW.domain) :
    Sexp ⟨exponential f,exponential_mem_domain TW f⟩ = exponential (SW TW Jcandidate f) := …
```

### `TGLExt.F1Fecho394.ExponentialTotalityR4` · v393 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialTotalityR4.lean)

> Totality is derived by uniqueness of a scalar analytic power series and by
> the actual closed-span definition of each existing symmetric sector. No density
> assumption, alternative Fock space, or nonzero placeholder is introduced.

**theorem** `F1Fecho.Exponential.component_smul` (proof elided · prova elidida)

```lean
theorem component_smul (z : ℂ) (x : H1) (n : ℕ) :
    component (z • x) n = z^n • component x n := …
```

**def** `F1Fecho.Exponential.coefficient`

```lean
def coefficient (v : F) (x : H1) (n : ℕ) : ℂ :=
  inner ℂ (v n) (component x n)
```

**theorem** `F1Fecho.Exponential.scalar_series` (proof elided · prova elidida)

```lean
theorem scalar_series (v : F) (x : H1) (z : ℂ) :
    HasSum (fun n => z^n * coefficient v x n) (inner ℂ v (exponential (z • x))) := …
```

**theorem** `F1Fecho.Exponential.coefficients_zero_of_orthogonal` (proof elided · prova elidida)

```lean
theorem coefficients_zero_of_orthogonal (v : F)
    (hv : ∀ x : H1, inner ℂ v (exponential x) = 0) (x : H1) (n : ℕ) :
    coefficient v x n = 0 := …
```

**theorem** `F1Fecho.Exponential.pure_inner_zero_of_orthogonal` (proof elided · prova elidida)

```lean
theorem pure_inner_zero_of_orthogonal (v : F)
    (hv : ∀ x : H1, inner ℂ v (exponential x) = 0) (x : H1) (n : ℕ) :
    inner ℂ (v n) (pureTensor n x) = 0 := …
```

**theorem** `F1Fecho.Exponential.sector_eq_zero_of_pure_inner_zero` (proof elided · prova elidida)

```lean
theorem sector_eq_zero_of_pure_inner_zero (n : ℕ) (v : Sector n)
    (hv : ∀ x : H1, inner ℂ v (pureTensor n x) = 0) : v = 0 := …
```

**theorem** `F1Fecho.Exponential.exponential_orthogonal_zero` (proof elided · prova elidida)

```lean
theorem exponential_orthogonal_zero (v : F)
    (hv : ∀ x : H1, inner ℂ v (exponential x) = 0) : v = 0 := …
```

**theorem** `F1Fecho.Exponential.exponential_total` (proof elided · prova elidida)

```lean
theorem exponential_total :
    (Submodule.span ℂ (Set.range exponential)).topologicalClosure = ⊤ := …
```

**theorem** `F1Fecho.Exponential.gamma_exponential` (proof elided · prova elidida)

```lean
theorem gamma_exponential (u : H1 ≃ₗᵢ[ℂ] H1) (x : H1) :
    gamma u (exponential x) = exponential (u x) := …
```

**theorem** `F1Fecho.Exponential.gammaJ_exponential` (proof elided · prova elidida)

```lean
theorem gammaJ_exponential (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1)
    (hj : Function.Involutive j) (x : H1) :
    F1Fecho.Antilinear.gammaJ j hj (exponential x) = exponential (j x) := …
```

**theorem** `F1Fecho.Exponential.exponential_zero` (proof elided · prova elidida)

```lean
theorem exponential_zero : exponential 0 = vacuum := …
```

### `TGLExt.F1Fecho394.ExponentialVectorsR3` · v393 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ExponentialVectorsR3.lean)

> Exponential vectors in the previously constructed canonical bosonic Fock space.
> The sectors and Hilbert direct sum are imported unchanged. This module constructs
> the vectors by a proved l2 estimate; neither membership nor their inner kernel is
> assumed as a field. No Weyl, Tomita, KMS, or global net theorem is asserted here.

**theorem** `F1Fecho.Exponential.pureAlgebraic_inner` (proof elided · prova elidida)

```lean
theorem pureAlgebraic_inner (x y : H1) (n : ℕ) :
    inner ℂ (pureAlgebraic x n) (pureAlgebraic y n) = (inner ℂ x y)^n := …
```

**theorem** `F1Fecho.Exponential.pureTensor_inner` (proof elided · prova elidida)

```lean
theorem pureTensor_inner (x y : H1) (n : ℕ) :
    inner ℂ (pureTensor n x) (pureTensor n y) = (inner ℂ x y)^n := …
```

**theorem** `F1Fecho.Exponential.pureAlgebraic_smul` (proof elided · prova elidida)

```lean
theorem pureAlgebraic_smul (z : ℂ) (x : H1) (n : ℕ) :
    pureAlgebraic (z • x) n = z^n • pureAlgebraic x n := …
```

**theorem** `F1Fecho.Exponential.pureTensor_smul` (proof elided · prova elidida)

```lean
theorem pureTensor_smul (z : ℂ) (x : H1) (n : ℕ) :
    pureTensor n (z • x) = z^n • pureTensor n x := …
```

**def** `F1Fecho.Exponential.weight`

```lean
def weight (n : ℕ) : ℝ := (Real.sqrt (n.factorial : ℝ))⁻¹
```

**theorem** `F1Fecho.Exponential.weight_pos` (proof elided · prova elidida)

```lean
theorem weight_pos (n : ℕ) : 0 < weight n := …
```

**theorem** `F1Fecho.Exponential.weight_sq` (proof elided · prova elidida)

```lean
theorem weight_sq (n : ℕ) : weight n ^ 2 = (n.factorial : ℝ)⁻¹ := …
```

**theorem** `F1Fecho.Exponential.complex_weight_sq` (proof elided · prova elidida)

```lean
theorem complex_weight_sq (n : ℕ) : (weight n : ℂ)^2 = (n.factorial : ℂ)⁻¹ := …
```

**def** `F1Fecho.Exponential.component`

```lean
def component (x : H1) (n : ℕ) : Sector n := (weight n : ℂ) • pureTensor n x
```

**theorem** `F1Fecho.Exponential.component_norm_sq` (proof elided · prova elidida)

```lean
theorem component_norm_sq (x : H1) (n : ℕ) :
    ‖component x n‖^2 = (‖x‖^2)^n / (n.factorial : ℝ) := …
```

**theorem** `F1Fecho.Exponential.component_inner` (proof elided · prova elidida)

```lean
theorem component_inner (x y : H1) (n : ℕ) :
    inner ℂ (component x n) (component y n) = (inner ℂ x y)^n / (n.factorial : ℂ) := …
```

**theorem** `F1Fecho.Exponential.component_mem_lp` (proof elided · prova elidida)

```lean
theorem component_mem_lp (x : H1) : Memℓp (component x) 2 := …
```

**def** `F1Fecho.Exponential.exponential`

```lean
def exponential (x : H1) : F := ⟨component x, component_mem_lp x⟩
```

**theorem** `F1Fecho.Exponential.exponential_apply` (proof elided · prova elidida)

```lean
@[simp] theorem exponential_apply (x : H1) (n : ℕ) : exponential x n = component x n := …
```

**theorem** `F1Fecho.Exponential.exponential_inner` (proof elided · prova elidida)

```lean
theorem exponential_inner (x y : H1) :
    inner ℂ (exponential x) (exponential y) = Complex.exp (inner ℂ x y) := …
```

**theorem** `F1Fecho.Exponential.exponential_norm_sq` (proof elided · prova elidida)

```lean
theorem exponential_norm_sq (x : H1) : ‖exponential x‖^2 = Real.exp (‖x‖^2) := …
```

### `TGLExt.F1Fecho394.FiberConjugation` · v393 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FiberConjugation.lean)

> Coordinatewise conjugation on the existing two-component fiber, then pointwise
> conjugation on its transverse L2 space. No arbitrary Hilbert-space equivalence,
> new physical hypothesis, or choice of basis beyond the existing Fib coordinates.

**def** `F1Rede.FiberConjugation.fiberConj`

```lean
def fiberConj (v : Fib) : Fib := WithLp.toLp 2 (fun i => star (v i))
```

**theorem** `F1Rede.FiberConjugation.fiberConj_apply` (proof elided · prova elidida)

```lean
@[simp] theorem fiberConj_apply (v : Fib) (i : Fin 2) :
    fiberConj v i = star (v i) := …
```

**theorem** `F1Rede.FiberConjugation.fiberConj_involutive` (proof elided · prova elidida)

```lean
theorem fiberConj_involutive : Function.Involutive fiberConj := …
```

**def** `F1Rede.FiberConjugation.fiberJ`

```lean
def fiberJ : Fib ≃ₛₗᵢ[starRingEnd ℂ] Fib where
  toFun := fiberConj
  invFun := fiberConj
  left_inv := fiberConj_involutive
  right_inv := fiberConj_involutive
  map_add' := by intro x y; ext i; simp [fiberConj]
  map_smul' := by intro c x; ext i; simp [fiberConj]
  norm_map' := by
    intro v
    change ‖fiberConj v‖ = ‖v‖
    simp only [PiLp.norm_eq_of_L2, fiberConj_apply, norm_star]
```

**theorem** `F1Rede.FiberConjugation.fiberJ_apply` (proof elided · prova elidida)

```lean
@[simp] theorem fiberJ_apply (v : Fib) (i : Fin 2) :
    fiberJ v i = star (v i) := …
```

**theorem** `F1Rede.FiberConjugation.fiberJ_involutive` (proof elided · prova elidida)

```lean
theorem fiberJ_involutive : Function.Involutive fiberJ := …
```

**def** `F1Rede.FiberConjugation.transverseConj`

```lean
def transverseConj : TransverseFiber →ₛₗ[starRingEnd ℂ] TransverseFiber :=
  fiberJ.toContinuousLinearEquiv.toContinuousLinearMap.compLpₗ 2 volume
```

**theorem** `F1Rede.FiberConjugation.transverseConj_ae` (proof elided · prova elidida)

```lean
theorem transverseConj_ae (f : TransverseFiber) :
    ∀ᵐ q ∂(volume : Measure Transverse), transverseConj f q = fiberJ (f q) := …
```

**theorem** `F1Rede.FiberConjugation.transverseConj_involutive` (proof elided · prova elidida)

```lean
theorem transverseConj_involutive : Function.Involutive transverseConj := …
```

**theorem** `F1Rede.FiberConjugation.transverseConj_norm` (proof elided · prova elidida)

```lean
theorem transverseConj_norm (f : TransverseFiber) : ‖transverseConj f‖ = ‖f‖ := …
```

**def** `F1Rede.FiberConjugation.transverseJ`

```lean
def transverseJ : TransverseFiber ≃ₛₗᵢ[starRingEnd ℂ] TransverseFiber where
  toFun := transverseConj
  invFun := transverseConj
  left_inv := transverseConj_involutive
  right_inv := transverseConj_involutive
  map_add' := transverseConj.map_add
  map_smul' := transverseConj.map_smulₛₗ
  norm_map' := transverseConj_norm
```

**theorem** `F1Rede.FiberConjugation.transverseJ_involutive` (proof elided · prova elidida)

```lean
theorem transverseJ_involutive : Function.Involutive transverseJ := …
```

**theorem** `F1Rede.FiberConjugation.transverseJ_ae` (proof elided · prova elidida)

```lean
theorem transverseJ_ae (f : TransverseFiber) :
    ∀ᵐ q ∂(volume : Measure Transverse), transverseJ f q = fiberJ (f q) := …
```

**theorem** `F1Rede.FiberConjugation.transverseJ_coordinates` (proof elided · prova elidida)

```lean
theorem transverseJ_coordinates (f : TransverseFiber) :
    ∀ᵐ q ∂(volume : Measure Transverse), ∀ i : Fin 2,
      transverseJ f q i = star (f q i) := …
```

### `TGLExt.F1Fecho394.FieldWeylR3` · v393 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FieldWeylR3.lean)

> Field convention W(f)=D(i f), with D the previously constructed displacement.
> Thus W(k)Omega is proportional to e(i k). If one-particle Tomita fixes k in K,
> its antilinearity sends i k to -i k, matching W(k)*Omega. This file establishes
> the phase change and its algebraic consequences, not the Tomita identification.
> There is no 1/sqrt(2) in this convention: the cocycle is exp(-i Im inner(f,g)).
> The earlier displacement construction remains unchanged.

**def** `F1Fecho.FieldWeyl.rotate`

```lean
def rotate (f : H1) : H1 := Complex.I • f
```

**theorem** `F1Fecho.FieldWeyl.rotate_inner` (proof elided · prova elidida)

```lean
theorem rotate_inner (f g : H1) : inner ℂ (rotate f) (rotate g) = inner ℂ f g := …
```

**theorem** `F1Fecho.FieldWeyl.rotate_add` (proof elided · prova elidida)

```lean
theorem rotate_add (f g : H1) : rotate (f+g) = rotate f + rotate g := …
```

**theorem** `F1Fecho.FieldWeyl.rotate_neg` (proof elided · prova elidida)

```lean
theorem rotate_neg (f : H1) : rotate (-f) = -rotate f := …
```

**def** `F1Fecho.FieldWeyl.W`

```lean
def W (f : H1) : F →L[ℂ] F := ConcreteWeyl.W (rotate f)
```

**theorem** `F1Fecho.FieldWeyl.W_zero` (proof elided · prova elidida)

```lean
theorem W_zero : W 0 = 1 := …
```

**theorem** `F1Fecho.FieldWeyl.W_strongly_continuous` (proof elided · prova elidida)

```lean
theorem W_strongly_continuous (v : F) : Continuous (fun f : H1 => W f v) := …
```

**theorem** `F1Fecho.FieldWeyl.W_star` (proof elided · prova elidida)

```lean
theorem W_star (f : H1) : star (W f) = W (-f) := …
```

**theorem** `F1Fecho.FieldWeyl.W_ccr` (proof elided · prova elidida)

```lean
theorem W_ccr (f g : H1) : W f * W g = phase f g • W (f+g) := …
```

**theorem** `F1Fecho.FieldWeyl.W_local` (proof elided · prova elidida)

```lean
theorem W_local (f g : H1) (h : (inner ℂ f g).im = 0) : Commute (W f) (W g) := …
```

**theorem** `F1Fecho.FieldWeyl.W_covariance` (proof elided · prova elidida)

```lean
theorem W_covariance (u : H1 ≃ₗᵢ[ℂ] H1) (f : H1) :
    (gamma u).conjStarAlgEquiv (W f) = W (u f) := …
```

**theorem** `F1Fecho.FieldWeyl.W_vacuum` (proof elided · prova elidida)

```lean
theorem W_vacuum (f : H1) : W f vacuum = amplitude (rotate f) 0 • exponential (rotate f) := …
```

**theorem** `F1Fecho.FieldWeyl.vacuum_characteristic` (proof elided · prova elidida)

```lean
theorem vacuum_characteristic (f : H1) :
    inner ℂ vacuum (W f vacuum) = Complex.exp (-((‖f‖ : ℂ)^2)/2) := …
```

**def** `F1Fecho.FieldWeyl.R`

```lean
def R (K : Submodule ℝ H1) : VonNeumannAlgebra F := F1Fecho.WeylNet.R W K
```

**theorem** `F1Fecho.FieldWeyl.R_mono` (proof elided · prova elidida)

```lean
theorem R_mono (K K' : Submodule ℝ H1) (h : K ≤ K') :
    (R K : Set (F →L[ℂ] F)) ⊆ R K' := …
```

**theorem** `F1Fecho.FieldWeyl.R_local` (proof elided · prova elidida)

```lean
theorem R_local (K K' : Submodule ℝ H1)
    (h : ∀ f ∈ K, ∀ g ∈ K', (inner ℂ f g).im = 0) :
    ∀ x ∈ R K, ∀ y ∈ R K', Commute x y := …
```

**theorem** `F1Fecho.FieldWeyl.R_covariance` (proof elided · prova elidida)

```lean
theorem R_covariance (u : H1 ≃ₗᵢ[ℂ] H1) (K K' : Submodule ℝ H1)
    (h : ∀ f, f ∈ K ↔ u f ∈ K') (x : F →L[ℂ] F) :
    x ∈ R K ↔ (gamma u).conjStarAlgEquiv x ∈ R K' := …
```

**theorem** `F1Fecho.FieldWeyl.W_mem_R` (proof elided · prova elidida)

```lean
theorem W_mem_R (K : Submodule ℝ H1) (f : H1) (hf : f ∈ K) : W f ∈ R K := …
```

**def** `F1Fecho.FieldWeyl.wedgeFlow`

```lean
def wedgeFlow (L : TGLExt.QGSolution.LightNetData) (t : ℝ) :
    (R (L.K TGL.SpecificAQFT.rightWedge)).toStarSubalgebra ≃⋆ₐ[ℂ]
    (R (L.K TGL.SpecificAQFT.rightWedge)).toStarSubalgebra :=
  F1Fecho.WeylFlow.wedgeFlow W W_star W_covariance L t
```

**theorem** `F1Fecho.FieldWeyl.wedgeFlow_zero` (proof elided · prova elidida)

```lean
theorem wedgeFlow_zero (L : TGLExt.QGSolution.LightNetData) :
    wedgeFlow L 0 = StarAlgEquiv.refl := …
```

**theorem** `F1Fecho.FieldWeyl.wedgeFlow_add` (proof elided · prova elidida)

```lean
theorem wedgeFlow_add (L : TGLExt.QGSolution.LightNetData) (s t : ℝ) :
    wedgeFlow L (s+t) = (wedgeFlow L s).trans (wedgeFlow L t) := …
```

**theorem** `F1Fecho.FieldWeyl.wedgeFlow_is_Ad` (proof elided · prova elidida)

```lean
theorem wedgeFlow_is_Ad (L : TGLExt.QGSolution.LightNetData) (t : ℝ)
    (a : (R (L.K TGL.SpecificAQFT.rightWedge)).toStarSubalgebra) :
    ((wedgeFlow L t) a).val = (gamma (B0 (-(2*Real.pi*t)))).conjStarAlgEquiv a.val := …
```

### `TGLExt.F1Fecho394.FiniteCommutingEigenR3` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FiniteCommutingEigenR3.lean)

> A finite-dimensional common eigenvector lemma for the no-fixed-vector
> construction. No Fock ergodicity is claimed by this auxiliary theorem.

**def** `F1Fecho.FiniteCommonEigen.part`

```lean
def part (A : ℝ → H →L[ℂ] H) (i : ℝ × Bool) : H →L[ℂ] H :=
  if i.2 then (-Complex.I / 2) • (A i.1 - A (-i.1))
  else (1 / 2 : ℂ) • (A i.1 + A (-i.1))
```

**theorem** `F1Fecho.FiniteCommonEigen.part_selfadjoint` (proof elided · prova elidida)

```lean
theorem part_selfadjoint (A : ℝ → H →L[ℂ] H)
    (hA : ∀ s, star (A s) = A (-s)) (i : ℝ × Bool) :
    IsSelfAdjoint (part A i) := …
```

**theorem** `F1Fecho.FiniteCommonEigen.part_commute` (proof elided · prova elidida)

```lean
theorem part_commute (A : ℝ → H →L[ℂ] H)
    (hA : ∀ s t, Commute (A s) (A t)) (i j : ℝ × Bool) :
    Commute (part A i) (part A j) := …
```

**theorem** `F1Fecho.FiniteCommonEigen.parts_reconstruct` (proof elided · prova elidida)

```lean
theorem parts_reconstruct (A : ℝ → H →L[ℂ] H) (s : ℝ) :
    part A (s,false) + Complex.I • part A (s,true) = A s := …
```

**theorem** `F1Fecho.FiniteCommonEigen.exists_common_eigenvector` (proof elided · prova elidida)

```lean
theorem exists_common_eigenvector (A : ℝ → H →L[ℂ] H)
    (hstar : ∀ s, star (A s) = A (-s))
    (hcomm : ∀ s t, Commute (A s) (A t)) :
    ∃ x : H, x ≠ 0 ∧ ∀ s : ℝ, ∃ c : ℂ, A s x = c • x := …
```

### `TGLExt.F1Fecho394.FubiniL2` · v393 · 31 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/FubiniL2.lean)

**theorem** `F1Rede.measurable_of_distances` (proof elided · prova elidida)

```lean
theorem measurable_of_distances {X Y : Type*} [MeasurableSpace X]
    [MetricSpace Y] [SecondCountableTopology Y] [MeasurableSpace Y] [BorelSpace Y]
    (f : X → Y) (hf : ∀ y, Measurable (fun x => dist (f x) y)) : Measurable f := …
```

**theorem** `F1Rede.memLp_section_ae` (proof elided · prova elidida)

```lean
theorem memLp_section_ae (f : Lp E 2 (μ.prod ν)) :
    ∀ᵐ y ∂ν, MemLp (fun x => f (x,y)) 2 μ := …
```

**def** `F1Rede.sectionLp`

```lean
noncomputable def sectionLp (f : Lp E 2 (μ.prod ν)) (y : β) : Lp E 2 μ := by
  classical
  exact if h : MemLp (fun x => f (x,y)) 2 μ then h.toLp (fun x => f (x,y)) else 0
```

**theorem** `F1Rede.sectionLp_coe_ae` (proof elided · prova elidida)

```lean
theorem sectionLp_coe_ae (f : Lp E 2 (μ.prod ν)) :
    ∀ᵐ y ∂ν, (sectionLp f y : α → E) =ᵐ[μ] fun x => f (x,y) := …
```

**theorem** `F1Rede.measurable_section_eLpNorm` (proof elided · prova elidida)

```lean
theorem measurable_section_eLpNorm (f : α × β → E) (hf : StronglyMeasurable f) :
    Measurable (fun y => eLpNorm (fun x => f (x,y)) 2 μ) := …
```

**theorem** `F1Rede.measurableSet_good_sections` (proof elided · prova elidida)

```lean
theorem measurableSet_good_sections (f : Lp E 2 (μ.prod ν)) :
    MeasurableSet {y | MemLp (fun x => f (x,y)) 2 μ} := …
```

**theorem** `F1Rede.sectionLp_dist` (proof elided · prova elidida)

```lean
theorem sectionLp_dist (f : Lp E 2 (μ.prod ν)) (g : Lp E 2 μ) (y : β)
    (hy : MemLp (fun x => f (x,y)) 2 μ) :
    dist (sectionLp f y) g = (eLpNorm (fun x => f (x,y) - g x) 2 μ).toReal := …
```

**theorem** `F1Rede.sectionLp_stronglyMeasurable` (proof elided · prova elidida)

```lean
theorem sectionLp_stronglyMeasurable [IsSeparable μ] [TopologicalSpace.SeparableSpace E]
    (f : Lp E 2 (μ.prod ν)) : StronglyMeasurable (sectionLp f) := …
```

**theorem** `F1Rede.norm_sq_integral` (proof elided · prova elidida)

```lean
theorem norm_sq_integral (f : Lp E 2 μ) :
    ‖f‖^2 = ∫ x, ‖f x‖^2 ∂μ := …
```

**theorem** `F1Rede.sectionLp_norm_ae` (proof elided · prova elidida)

```lean
theorem sectionLp_norm_ae (f : Lp E 2 (μ.prod ν)) :
    ∀ᵐ y ∂ν, ‖sectionLp f y‖^2 = ∫ x, ‖f (x,y)‖^2 ∂μ := …
```

**theorem** `F1Rede.norm_sq_disintegration` (proof elided · prova elidida)

```lean
theorem norm_sq_disintegration (f : Lp E 2 (μ.prod ν)) :
    ‖f‖^2 = ∫ y, ‖sectionLp f y‖^2 ∂ν := …
```

**theorem** `F1Rede.sectionLp_memLp` (proof elided · prova elidida)

```lean
theorem sectionLp_memLp (f : Lp E 2 (μ.prod ν)) : MemLp (sectionLp f) 2 ν := …
```

**def** `F1Rede.curryLp`

```lean
noncomputable def curryLp (f : Lp E 2 (μ.prod ν)) : Lp (Lp E 2 μ) 2 ν :=
  (sectionLp_memLp f).toLp (sectionLp f)
```

**theorem** `F1Rede.curryLp_coe_ae` (proof elided · prova elidida)

```lean
theorem curryLp_coe_ae (f : Lp E 2 (μ.prod ν)) :
    ∀ᵐ y ∂ν, (curryLp f y : α → E) =ᵐ[μ] fun x => f (x,y) := …
```

**theorem** `F1Rede.curryLp_norm` (proof elided · prova elidida)

```lean
theorem curryLp_norm (f : Lp E 2 (μ.prod ν)) : ‖curryLp f‖ = ‖f‖ := …
```

**theorem** `F1Rede.ae_ae_reverse` (proof elided · prova elidida)

```lean
theorem ae_ae_reverse {p : α × β → Prop} (h : ∀ᵐ z ∂μ.prod ν, p z) :
    ∀ᵐ y ∂ν, ∀ᵐ x ∂μ, p (x,y) := …
```

**theorem** `F1Rede.curryLp_add` (proof elided · prova elidida)

```lean
theorem curryLp_add (f g : Lp E 2 (μ.prod ν)) : curryLp (f+g) = curryLp f + curryLp g := …
```

**theorem** `F1Rede.curryLp_smul` (proof elided · prova elidida)

```lean
theorem curryLp_smul (c : 𝕜) (f : Lp E 2 (μ.prod ν)) : curryLp (c • f) = c • curryLp f := …
```

**def** `F1Rede.curryLinearIsometry`

```lean
noncomputable def curryLinearIsometry : Lp E 2 (μ.prod ν) →ₗᵢ[𝕜] Lp (Lp E 2 μ) 2 ν where
  toFun := curryLp
  map_add' := curryLp_add
  map_smul' := curryLp_smul
  norm_map' := curryLp_norm
```

**theorem** `F1Rede.rectangle_memLp` (proof elided · prova elidida)

```lean
theorem rectangle_memLp (g : Lp E 2 μ) {s : Set β} (hs : MeasurableSet s) (hsf : ν s ≠ ⊤) :
    MemLp ((Prod.snd ⁻¹' s).indicator (fun z : α × β => g z.1)) 2 (μ.prod ν) := …
```

**theorem** `F1Rede.indicator_in_range` (proof elided · prova elidida)

```lean
theorem indicator_in_range (g : Lp E 2 μ) {s : Set β} (hs : MeasurableSet s) (hsf : ν s ≠ ⊤) :
    ∃ f : Lp E 2 (μ.prod ν), curryLp f = indicatorConstLp 2 hs hsf g := …
```

**theorem** `F1Rede.curryLinearIsometry_surjective` (proof elided · prova elidida)

```lean
theorem curryLinearIsometry_surjective :
    Function.Surjective (curryLinearIsometry (𝕜 := 𝕜) (E := E) (μ := μ) (ν := ν)) := …
```

**def** `F1Rede.fubiniL2Equiv`

```lean
noncomputable def fubiniL2Equiv : Lp E 2 (μ.prod ν) ≃ₗᵢ[𝕜] Lp (Lp E 2 μ) 2 ν :=
  LinearIsometryEquiv.ofSurjective curryLinearIsometry curryLinearIsometry_surjective
```

**def** `F1Rede.Canonical.canonicalFub`

> Actual vector-valued Fubini currification on the unchanged canonical momentum Hilbert space.
> It is constructed from measurable sections, disintegration of the squared norm, and density of
> finite-measure indicators; its existence is not an input field.

```lean
noncomputable def canonicalFub : Lp Fib 2 momentumMeasure ≃ₗᵢ[ℂ] RapidityHilbert := by
  letI : InnerProductSpace ℝ Fib := InnerProductSpace.complexToReal
  exact fubiniL2Equiv (𝕜 := ℂ) (μ := (volume : Measure Transverse)) (ν := (volume : Measure ℝ))
```

**theorem** `F1Rede.Canonical.canonicalFub_sections` (proof elided · prova elidida)

> The new equivalence really sends f(q,r) to r ↦ [q ↦ f(q,r)] almost everywhere.

```lean
theorem canonicalFub_sections (f : Lp Fib 2 momentumMeasure) :
    ∀ᵐ r ∂(volume : Measure ℝ), (canonicalFub f r : Transverse → Fib) =ᵐ[volume]
      fun q => f (q,r) := …
```

**def** `F1Rede.Canonical.canonicalPartialFourier`

> D1a.1 now has an actual partial Fourier equivalence on H1, without changing H1 or its measure.

```lean
noncomputable def canonicalPartialFourier : H1 ≃ₗᵢ[ℂ] RapidityHilbert :=
  partialFourier canonicalFub
```

**theorem** `F1Rede.Canonical.canonicalFub_shift` (proof elided · prova elidida)

> Currification preserves the actual rapidity translation; no arbitrary Hilbert-space identification.

```lean
theorem canonicalFub_shift (s : ℝ) (f : Lp Fib 2 momentumMeasure) :
    canonicalFub (productRapidityShift s f) = TGLV350.Regular.shift s (canonicalFub f) := …
```

**theorem** `F1Rede.Canonical.canonical_toRapidity_boost` (proof elided · prova elidida)

> The canonical orbital boost becomes translation before the partial Fourier transform.

```lean
theorem canonical_toRapidity_boost (s : ℝ) (f : H1) :
    canonicalFub (toRapidity (B0 s f)) = TGLV350.Regular.shift s (canonicalFub (toRapidity f)) := …
```

**theorem** `F1Rede.Canonical.canonicalPartialFourier_boost` (proof elided · prova elidida)

> Fourier convention is pinned by the existing V351 translation theorem (the factor is 2*pi*s).

```lean
theorem canonicalPartialFourier_boost (s : ℝ) (f : H1) :
    canonicalPartialFourier (B0 s f) =
      TGLV350.Regular.characterMultiplier (2 * Real.pi * s) (canonicalPartialFourier f) := …
```

**def** `F1Rede.Canonical.canonicalSigma`

> The symbol compatible with B0(-2*pi*t) and mathlib's Fourier normalization.

```lean
noncomputable def canonicalSigma (ξ : ℝ) : ℝ := 4 * Real.pi ^ 2 * ξ
```

**theorem** `F1Rede.Canonical.canonical_modularGroupIsBoost` (proof elided · prova elidida)

> The modular-group field of D1a.3 has a concrete spectral representation; no claim about J or S.

```lean
theorem canonical_modularGroupIsBoost : ModularGroupIsBoost canonicalPartialFourier canonicalSigma := …
```

### `TGLExt.F1Fecho394.GammaGraphParametersR3` · v393 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GammaGraphParametersR3.lean)

> Concrete bounded graph parameters for the unbounded canonical Fock lift.
> The one-particle square-sum identity is used only to bound WA and WB. Its
> second-quantized analogue is NOT assumed and is not generally true.

**theorem** `F1Fecho.GammaGraph.WAB_norm_sq` (proof elided · prova elidida)

```lean
theorem WAB_norm_sq (c : ℝ) (f : H1) : ‖WA c f‖^2 + ‖WB c f‖^2 = ‖f‖^2 := …
```

**theorem** `F1Fecho.GammaGraph.WA_norm_le` (proof elided · prova elidida)

```lean
theorem WA_norm_le (c : ℝ) : ‖WA c‖ ≤ 1 := …
```

**theorem** `F1Fecho.GammaGraph.WB_norm_le` (proof elided · prova elidida)

```lean
theorem WB_norm_le (c : ℝ) : ‖WB c‖ ≤ 1 := …
```

**theorem** `F1Fecho.GammaGraph.WA_denseRange` (proof elided · prova elidida)

```lean
theorem WA_denseRange (c : ℝ) : DenseRange (WA c) := …
```

**def** `F1Fecho.GammaGraph.GA`

```lean
def GA : F →L[ℂ] F := BoundedGamma.gamma (WA rootParameter) (WA_norm_le rootParameter)
```

**def** `F1Fecho.GammaGraph.GB`

```lean
def GB : F →L[ℂ] F := BoundedGamma.gamma (WB rootParameter) (WB_norm_le rootParameter)
```

**theorem** `F1Fecho.GammaGraph.GA_selfadjoint` (proof elided · prova elidida)

```lean
theorem GA_selfadjoint : IsSelfAdjoint GA := …
```

**theorem** `F1Fecho.GammaGraph.GB_selfadjoint` (proof elided · prova elidida)

```lean
theorem GB_selfadjoint : IsSelfAdjoint GB := …
```

**theorem** `F1Fecho.GammaGraph.GAB_commute` (proof elided · prova elidida)

```lean
theorem GAB_commute : GA * GB = GB * GA := …
```

**theorem** `F1Fecho.GammaGraph.GA_denseRange` (proof elided · prova elidida)

```lean
theorem GA_denseRange : DenseRange GA := …
```

**theorem** `F1Fecho.GammaGraph.GA_injective` (proof elided · prova elidida)

```lean
theorem GA_injective : Function.Injective GA := …
```

**theorem** `F1Fecho.GammaGraph.graph_parameters_exponential` (proof elided · prova elidida)

```lean
theorem graph_parameters_exponential (f : H1) :
    (GA (exponential f),GB (exponential f)) ∈ closedGraph TW := …
```

**theorem** `F1Fecho.GammaGraph.graph_parameters` (proof elided · prova elidida)

```lean
theorem graph_parameters (x : F) : (GA x,GB x) ∈ canonicalLift.graph := …
```

### `TGLExt.F1Fecho394.GeometricFiberConjugation` · v393 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeometricFiberConjugation.lean)

> A geometric candidate: transverse reflection and exchange of the two existing
> fiber components, composed with coordinate conjugation. The pointwise formula and
> involution are proved. No identification with global PCT is asserted.

**def** `F1Rede.FiberConjugation.helicitySwap`

```lean
def helicitySwap : Fin 2 ≃ Fin 2 := Equiv.swap 0 1
```

**theorem** `F1Rede.FiberConjugation.helicitySwap_twice` (proof elided · prova elidida)

```lean
@[simp] theorem helicitySwap_twice (i : Fin 2) : helicitySwap (helicitySwap i) = i := …
```

**def** `F1Rede.FiberConjugation.fiberSwap`

```lean
def fiberSwap : Fib ≃ₗᵢ[ℂ] Fib :=
  LinearIsometryEquiv.piLpCongrLeft 2 ℂ ℂ helicitySwap
```

**theorem** `F1Rede.FiberConjugation.fiberSwap_apply` (proof elided · prova elidida)

```lean
@[simp] theorem fiberSwap_apply (v : Fib) (i : Fin 2) :
    fiberSwap v i = v (helicitySwap i) := …
```

**def** `F1Rede.FiberConjugation.fiberSwappedJ`

```lean
def fiberSwappedJ : Fib ≃ₛₗᵢ[starRingEnd ℂ] Fib := fiberJ.trans fiberSwap
```

**theorem** `F1Rede.FiberConjugation.fiberSwappedJ_apply` (proof elided · prova elidida)

```lean
@[simp] theorem fiberSwappedJ_apply (v : Fib) (i : Fin 2) :
    fiberSwappedJ v i = star (v (helicitySwap i)) := …
```

**theorem** `F1Rede.FiberConjugation.fiberSwappedJ_involutive` (proof elided · prova elidida)

```lean
theorem fiberSwappedJ_involutive : Function.Involutive fiberSwappedJ := …
```

**def** `F1Rede.FiberConjugation.transverseNeg`

```lean
def transverseNeg : TransverseFiber →ₗᵢ[ℂ] TransverseFiber :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun q : Transverse => -q)
    (Measure.measurePreserving_neg volume)
```

**theorem** `F1Rede.FiberConjugation.transverseNeg_ae` (proof elided · prova elidida)

```lean
theorem transverseNeg_ae (f : TransverseFiber) :
    ∀ᵐ q ∂(volume : Measure Transverse), transverseNeg f q = f (-q) := …
```

**def** `F1Rede.FiberConjugation.swappedPointwise`

```lean
def swappedPointwise : TransverseFiber →ₛₗ[starRingEnd ℂ] TransverseFiber :=
  fiberSwappedJ.toContinuousLinearEquiv.toContinuousLinearMap.compLpₗ 2 volume
```

**theorem** `F1Rede.FiberConjugation.swappedPointwise_ae` (proof elided · prova elidida)

```lean
theorem swappedPointwise_ae (f : TransverseFiber) :
    ∀ᵐ q ∂(volume : Measure Transverse), swappedPointwise f q = fiberSwappedJ (f q) := …
```

**theorem** `F1Rede.FiberConjugation.swappedPointwise_norm` (proof elided · prova elidida)

```lean
theorem swappedPointwise_norm (f : TransverseFiber) : ‖swappedPointwise f‖ = ‖f‖ := …
```

**def** `F1Rede.FiberConjugation.transverseGeometricConj`

```lean
def transverseGeometricConj : TransverseFiber →ₛₗ[starRingEnd ℂ] TransverseFiber :=
  swappedPointwise.comp transverseNeg.toLinearMap
```

**theorem** `F1Rede.FiberConjugation.transverseGeometricConj_ae` (proof elided · prova elidida)

```lean
theorem transverseGeometricConj_ae (f : TransverseFiber) :
    ∀ᵐ q ∂(volume : Measure Transverse),
      transverseGeometricConj f q = fiberSwappedJ (f (-q)) := …
```

**theorem** `F1Rede.FiberConjugation.transverseGeometricConj_involutive` (proof elided · prova elidida)

```lean
theorem transverseGeometricConj_involutive : Function.Involutive transverseGeometricConj := …
```

**theorem** `F1Rede.FiberConjugation.transverseGeometricConj_norm` (proof elided · prova elidida)

```lean
theorem transverseGeometricConj_norm (f : TransverseFiber) :
    ‖transverseGeometricConj f‖ = ‖f‖ := …
```

**def** `F1Rede.FiberConjugation.transverseGeometricJ`

```lean
def transverseGeometricJ : TransverseFiber ≃ₛₗᵢ[starRingEnd ℂ] TransverseFiber where
  toFun := transverseGeometricConj
  invFun := transverseGeometricConj
  left_inv := transverseGeometricConj_involutive
  right_inv := transverseGeometricConj_involutive
  map_add' := transverseGeometricConj.map_add
  map_smul' := transverseGeometricConj.map_smulₛₗ
  norm_map' := transverseGeometricConj_norm
```

**theorem** `F1Rede.FiberConjugation.transverseGeometricJ_involutive` (proof elided · prova elidida)

```lean
theorem transverseGeometricJ_involutive : Function.Involutive transverseGeometricJ := …
```

**theorem** `F1Rede.FiberConjugation.transverseGeometricJ_ae` (proof elided · prova elidida)

```lean
theorem transverseGeometricJ_ae (f : TransverseFiber) :
    ∀ᵐ q ∂(volume : Measure Transverse), transverseGeometricJ f q = fiberSwappedJ (f (-q)) := …
```

**theorem** `F1Rede.FiberConjugation.transverseGeometricJ_coordinates` (proof elided · prova elidida)

```lean
theorem transverseGeometricJ_coordinates (f : TransverseFiber) :
    ∀ᵐ q ∂(volume : Measure Transverse), ∀ i : Fin 2,
      transverseGeometricJ f q i = star (f (-q) (helicitySwap i)) := …
```

### `TGLExt.F1Fecho394.GramTotalExtensionR4` · v393 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GramTotalExtensionR4.lean)

> Gram-preserving transport on a total family, extended by the existing bounded
> linear extension theorem. No linear independence, isometry, extension or inverse
> is assumed. Totality of the target family is needed only for surjectivity.

**abbrev** `F1Fecho.GramExtension.Total`

```lean
abbrev Total (f : ι → E) : Prop :=
  (Submodule.span 𝕜 (Set.range f)).topologicalClosure = ⊤
```

**abbrev** `F1Fecho.GramExtension.GramEqual`

```lean
abbrev GramEqual (f : ι → E) (g : ι → F) : Prop :=
  ∀ i j, inner 𝕜 (g i) (g j) = inner 𝕜 (f i) (f j)
```

**theorem** `F1Fecho.GramExtension.linearCombination_inner` (proof elided · prova elidida)

```lean
theorem linearCombination_inner (f : ι → E) (g : ι → F)
    (hg : GramEqual (𝕜 := 𝕜) f g) (a b : ι →₀ 𝕜) :
    inner 𝕜 (Finsupp.linearCombination 𝕜 g a) (Finsupp.linearCombination 𝕜 g b) =
      inner 𝕜 (Finsupp.linearCombination 𝕜 f a) (Finsupp.linearCombination 𝕜 f b) := …
```

**theorem** `F1Fecho.GramExtension.linearCombination_norm` (proof elided · prova elidida)

```lean
theorem linearCombination_norm (f : ι → E) (g : ι → F)
    (hg : GramEqual (𝕜 := 𝕜) f g) (a : ι →₀ 𝕜) :
    ‖Finsupp.linearCombination 𝕜 g a‖ = ‖Finsupp.linearCombination 𝕜 f a‖ := …
```

**theorem** `F1Fecho.GramExtension.dense_linearCombination` (proof elided · prova elidida)

```lean
theorem dense_linearCombination (f : ι → E) (hf : Total (𝕜 := 𝕜) f) :
    DenseRange (Finsupp.linearCombination 𝕜 f) := …
```

**def** `F1Fecho.GramExtension.extensionMap`

```lean
def extensionMap (f : ι → E) (g : ι → F) : E →L[𝕜] F :=
  (Finsupp.linearCombination 𝕜 g).extendOfNorm (Finsupp.linearCombination 𝕜 f)
```

**theorem** `F1Fecho.GramExtension.extensionMap_linearCombination` (proof elided · prova elidida)

```lean
theorem extensionMap_linearCombination (f : ι → E) (g : ι → F)
    (hg : GramEqual (𝕜 := 𝕜) f g) (hf : Total (𝕜 := 𝕜) f) (a : ι →₀ 𝕜) :
    extensionMap (𝕜 := 𝕜) f g (Finsupp.linearCombination 𝕜 f a) = Finsupp.linearCombination 𝕜 g a := …
```

**theorem** `F1Fecho.GramExtension.extensionMap_norm` (proof elided · prova elidida)

```lean
theorem extensionMap_norm (f : ι → E) (g : ι → F)
    (hg : GramEqual (𝕜 := 𝕜) f g) (hf : Total (𝕜 := 𝕜) f) (x : E) : ‖extensionMap (𝕜 := 𝕜) f g x‖ = ‖x‖ := …
```

**def** `F1Fecho.GramExtension.isometry`

```lean
def isometry (f : ι → E) (g : ι → F) (hg : GramEqual (𝕜 := 𝕜) f g) (hf : Total (𝕜 := 𝕜) f) : E →ₗᵢ[𝕜] F where
  toLinearMap := (extensionMap (𝕜 := 𝕜) f g).toLinearMap
  norm_map' := extensionMap_norm (𝕜 := 𝕜) f g hg hf
```

**theorem** `F1Fecho.GramExtension.isometry_apply` (proof elided · prova elidida)

```lean
theorem isometry_apply (f : ι → E) (g : ι → F)
    (hg : GramEqual (𝕜 := 𝕜) f g) (hf : Total (𝕜 := 𝕜) f) (i : ι) : isometry (𝕜 := 𝕜) f g hg hf (f i) = g i := …
```

**def** `F1Fecho.GramExtension.equivalence`

```lean
def equivalence (f : ι → E) (g : ι → F)
    (hg : GramEqual (𝕜 := 𝕜) f g) (hf : Total (𝕜 := 𝕜) f) (ht : Total (𝕜 := 𝕜) g) : E ≃ₗᵢ[𝕜] F :=
  (LinearEquiv.refl 𝕜 (ι →₀ 𝕜)).extendOfIsometry
    (Finsupp.linearCombination 𝕜 f) (Finsupp.linearCombination 𝕜 g)
    (dense_linearCombination (𝕜 := 𝕜) f hf) (dense_linearCombination (𝕜 := 𝕜) g ht)
    (linearCombination_norm (𝕜 := 𝕜) f g hg)
```

**theorem** `F1Fecho.GramExtension.equivalence_apply` (proof elided · prova elidida)

```lean
theorem equivalence_apply (f : ι → E) (g : ι → F)
    (hg : GramEqual (𝕜 := 𝕜) f g) (hf : Total (𝕜 := 𝕜) f) (ht : Total (𝕜 := 𝕜) g) (i : ι) :
    equivalence (𝕜 := 𝕜) f g hg hf ht (f i) = g i := …
```

**theorem** `F1Fecho.GramExtension.extensionMap_unique` (proof elided · prova elidida)

> Uniqueness among continuous linear maps follows from the total source family.

```lean
theorem extensionMap_unique (f : ι → E) (g : ι → F)
    (hg : GramEqual (𝕜 := 𝕜) f g) (hf : Total (𝕜 := 𝕜) f)
    (T : E →L[𝕜] F) (hT : ∀ i, T (f i) = g i) :
    T = extensionMap (𝕜 := 𝕜) f g := …
```

**theorem** `F1Fecho.GramExtension.span_weighted_reindex` (proof elided · prova elidida)

> A surjective reindexing and nonzero weights do not change the algebraic span.

```lean
theorem span_weighted_reindex (v : ι → E) (c : ι → 𝕜) (σ : ι → ι)
    (hc : ∀ i, c i ≠ 0) (hσ : Function.Surjective σ) :
    Submodule.span 𝕜 (Set.range (fun i => c i • v (σ i))) =
      Submodule.span 𝕜 (Set.range v) := …
```

**theorem** `F1Fecho.GramExtension.total_weighted_reindex` (proof elided · prova elidida)

```lean
theorem total_weighted_reindex (v : ι → E) (c : ι → 𝕜) (σ : ι → ι)
    (hc : ∀ i, c i ≠ 0) (hσ : Function.Surjective σ) (hv : Total (𝕜 := 𝕜) v) :
    Total (𝕜 := 𝕜) (fun i => c i • v (σ i)) := …
```

### `TGLExt.F1Fecho394.HalfModularStripR3` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/HalfModularStripR3.lean)

> The exponential-moment hypothesis of the strip integral follows from
> the genuine half-modular L2 domains of both vectors. No differentiability or
> analytic vector hypothesis is added to these domains.

**def** `F1Fecho.HalfModularStrip.half`

```lean
def half (h : X→ℝ) (f : X→E) : X→E := fun x => (Real.exp (h x/2) : ℂ) • f x
```

**theorem** `F1Fecho.HalfModularStrip.half_inner` (proof elided · prova elidida)

```lean
theorem half_inner (h : X→ℝ) (f g : X→E) (x : X) :
    inner ℂ (half h f x) (half h g x) = (Real.exp (h x) : ℂ)*inner ℂ (f x) (g x) := …
```

**theorem** `F1Fecho.HalfModularStrip.half_norm_product` (proof elided · prova elidida)

```lean
theorem half_norm_product (h : X→ℝ) (f g : X→E) (x : X) :
    ‖half h f x‖*‖half h g x‖ = Real.exp (h x)*(‖f x‖*‖g x‖) := …
```

**theorem** `F1Fecho.HalfModularStrip.moment_integrable` (proof elided · prova elidida)

```lean
theorem moment_integrable (μ : Measure X) (h : X→ℝ) (hh : Measurable h)
    (f g : X→E) (hf : MemLp f 2 μ) (hg : MemLp g 2 μ)
    (hfhalf : MemLp (half h f) 2 μ) (hghalf : MemLp (half h g) 2 μ) :
    Integrable (bound (fun x => inner ℂ (f x) (g x)) h) μ := …
```

**theorem** `F1Fecho.HalfModularStrip.coefficient_analytic` (proof elided · prova elidida)

```lean
theorem coefficient_analytic (μ : Measure X) (h : X→ℝ) (hh : Measurable h)
    (f g : X→E) (hf : MemLp f 2 μ) (hg : MemLp g 2 μ)
    (hfhalf : MemLp (half h f) 2 μ) (hghalf : MemLp (half h g) 2 μ) :
    DiffContOnCl ℂ (transform μ (fun x => inner ℂ (f x) (g x)) h)
      {z : ℂ | 0<z.im ∧ z.im<1} := …
```

**theorem** `F1Fecho.HalfModularStrip.coefficient_top` (proof elided · prova elidida)

```lean
theorem coefficient_top (μ : Measure X) (h : X→ℝ) (f g : X→E) (t : ℝ) :
    transform μ (fun x => inner ℂ (f x) (g x)) h ((t:ℂ)+Complex.I) =
      transform μ (fun x => inner ℂ (half h f x) (half h g x)) h t := …
```

### `TGLExt.F1Fecho394.ImaginaryPowerIntertwiningR2` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ImaginaryPowerIntertwiningR2.lean)

> Damping-defined imaginary powers respect bounded intertwiners.
> No invertibility or surjectivity of the intertwiner is assumed.

**lemma** `F1Fecho.ContinuousIntertwining.damping_intertwine` (proof elided · prova elidida)

```lean
lemma damping_intertwine (x:H) :
    V (resolventDampingOperator A x)=resolventDampingOperator B (V x) := …
```

**lemma** `F1Fecho.ContinuousIntertwining.phase_intertwine` (proof elided · prova elidida)

```lean
lemma phase_intertwine (hA:IsSelfAdjoint A) (hB:IsSelfAdjoint B) (t:ℝ) (x:H) :
    V (resolventPhaseOperator A t x)=resolventPhaseOperator B t (V x) := …
```

**theorem** `F1Fecho.ContinuousIntertwining.imaginaryPower_intertwine` (proof elided · prova elidida)

```lean
theorem imaginaryPower_intertwine (hA0:0≤A) (hA1:A≤1) (hAi:Function.Injective A)
    (hAj:Function.Injective (1-A:H→L[ℂ]H))
    (hB0:0≤B) (hB1:B≤1) (hBi:Function.Injective B)
    (hBj:Function.Injective (1-B:K→L[ℂ]K)) (t:ℝ) (x:H) :
    V (resolventImaginaryPower A hA0 hA1 hAi hAj t x)=
      resolventImaginaryPower B hB0 hB1 hBi hBj t (V x) := …
```

### `TGLExt.F1Fecho394.InvariantUnitaryEssentialR2` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/InvariantUnitaryEssentialR2.lean)

> A symmetric generator on an invariant dense domain is essentially
> self-adjoint when its actual norm-preserving group has the stated derivative.
> The proof eliminates adjoint deficiency vectors by bounded scalar growth.

**theorem** `F1Fecho.DeficiencyCriterion.invariant_orbit_derivative` (proof elided · prova elidida)

```lean
theorem invariant_orbit_derivative (x : A.domain) (t : ℝ) :
    HasDerivAt (fun s : ℝ => U s (x:H))
      ((I*(c:ℂ)) • A ⟨U t (x:H),hinv t x⟩) t := …
```

**theorem** `F1Fecho.DeficiencyCriterion.adjoint_imaginary_eigen_zero` (proof elided · prova elidida)

```lean
theorem adjoint_imaginary_eigen_zero (hd : Dense (A.domain : Set H)) (hc : c≠0)
    (y : A.adjoint.domain) (a : ℝ) (ha : a≠0)
    (he : A.adjoint y=(I*(a:ℂ)) • (y:H)) : (y:H)=0 := …
```

**theorem** `F1Fecho.DeficiencyCriterion.invariant_unitary_essentialSelfAdjoint` (proof elided · prova elidida)

```lean
theorem invariant_unitary_essentialSelfAdjoint (hd : Dense (A.domain : Set H))
    (hs : A.IsFormalAdjoint A) (hc : c≠0) : IsSelfAdjoint A.closure := …
```

### `TGLExt.F1Fecho394.KMSBoundaryExchangeR1` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/KMSBoundaryExchangeR1.lean)

> The upper-boundary exchange used after spectral-strip analyticity.
> This is a Hilbert-space identity, using the genuine antiunitary and commuting
> unitary. Application to a Weyl/vacuum pair must supply its actual half-modular
> domain and the identities G(A*Omega)=J(AOmega), G(BOmega)=J(B*Omega).

**theorem** `F1Fecho.KMSBoundaryExchange.exchange` (proof elided · prova elidida)

```lean
theorem exchange (J : H ≃ₗᵢ⋆[ℂ] H) (u : H ≃ₗᵢ[ℂ] H)
    (hcomm : ∀ x, u (J x)=J (u x)) (x y : H) :
    inner ℂ (J x) (u (J y)) = inner ℂ y (u.symm x) := …
```

**theorem** `F1Fecho.KMSBoundaryExchange.exchange_from_pair_values` (proof elided · prova elidida)

```lean
theorem exchange_from_pair_values (J : H ≃ₗᵢ⋆[ℂ] H) (u : H ≃ₗᵢ[ℂ] H)
    (hcomm : ∀ x, u (J x)=J (u x)) (a b gaStar gb : H)
    (ha : gaStar=J a) (hb : gb=J b) :
    inner ℂ gaStar (u gb) = inner ℂ b (u.symm a) := …
```

### `TGLExt.F1Fecho394.KMSFiniteSpanR3` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/KMSFiniteSpanR3.lean)

> Bilinear closure of the genuine KMS strip condition. This extends a
> proved generator condition to finite linear combinations, without adding an
> analyticity premise to the resulting finite-algebra statement.

**def** `F1Fecho.KMSFiniteSpan.Pair`

```lean
def Pair (Ω : H) (α : ℝ → H ≃ₗᵢ[ℂ] H) (A B : H →L[ℂ] H) : Prop :=
  ∃ G : ℂ → ℂ, DiffContOnCl ℂ G (kmsStrip 1) ∧
    (∃ C : ℝ, ∀ z : ℂ, 0 ≤ z.im → z.im ≤ 1 → ‖G z‖ ≤ C) ∧
    (∀ t : ℝ, G t = inner ℂ ((star A) Ω) (α t (B Ω))) ∧
    (∀ t : ℝ, G ((t:ℂ)+Complex.I) = inner ℂ ((star B) Ω) (α (-t) (A Ω)))
```

**theorem** `F1Fecho.KMSFiniteSpan.zero_left` (proof elided · prova elidida)

```lean
theorem zero_left (B : H →L[ℂ] H) : Pair Ω α 0 B := …
```

**theorem** `F1Fecho.KMSFiniteSpan.zero_right` (proof elided · prova elidida)

```lean
theorem zero_right (A : H →L[ℂ] H) : Pair Ω α A 0 := …
```

**theorem** `F1Fecho.KMSFiniteSpan.add_left` (proof elided · prova elidida)

```lean
theorem add_left (hA : Pair Ω α A B) (hD : Pair Ω α D B) : Pair Ω α (A+D) B := …
```

**theorem** `F1Fecho.KMSFiniteSpan.add_right` (proof elided · prova elidida)

```lean
theorem add_right (hB : Pair Ω α A B) (hD : Pair Ω α A D) : Pair Ω α A (B+D) := …
```

**theorem** `F1Fecho.KMSFiniteSpan.smul_left` (proof elided · prova elidida)

```lean
theorem smul_left (c : ℂ) (hA : Pair Ω α A B) : Pair Ω α (c • A) B := …
```

**theorem** `F1Fecho.KMSFiniteSpan.smul_right` (proof elided · prova elidida)

```lean
theorem smul_right (c : ℂ) (hB : Pair Ω α A B) : Pair Ω α A (c • B) := …
```

**theorem** `F1Fecho.KMSFiniteSpan.span_pair` (proof elided · prova elidida)

```lean
theorem span_pair (S : Set (H →L[ℂ] H))
    (h : ∀ A ∈ S, ∀ B ∈ S, Pair Ω α A B)
    (A B : H →L[ℂ] H) (hA : A ∈ Submodule.span ℂ S) (hB : B ∈ Submodule.span ℂ S) :
    Pair Ω α A B := …
```

### `TGLExt.F1Fecho394.KMSGraphClosureR3` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/KMSGraphClosureR3.lean)

> The bounded KMS strip relation is closed in the graph vectors
> (A Omega,A* Omega), separately in each algebra argument. Thus joint strong-star
> vacuum density is sufficient; no operator-norm approximation is assumed.

**def** `F1Fecho.KMSGraphClosure.Pair`

```lean
def Pair (α : ℝ→H≃ₗᵢ[ℂ]H) (x y : H×H) : Prop :=
  ∃ G : ℂ→ℂ, DiffContOnCl ℂ G strip ∧
    (∃ C : ℝ, ∀ z∈closedStrip, ‖G z‖≤C) ∧
    (∀ t : ℝ, G t=inner ℂ x.2 (α t y.1)) ∧
    (∀ t : ℝ, G ((t:ℂ)+Complex.I)=inner ℂ y.2 (α (-t) x.1))
```

**theorem** `F1Fecho.KMSGraphClosure.closed_left` (proof elided · prova elidida)

```lean
theorem closed_left (α : ℝ→H≃ₗᵢ[ℂ]H) (y : H×H) :
    IsClosed {x : H×H | Pair α x y} := …
```

**theorem** `F1Fecho.KMSGraphClosure.closed_right` (proof elided · prova elidida)

```lean
theorem closed_right (α : ℝ→H≃ₗᵢ[ℂ]H) (x : H×H) :
    IsClosed {y : H×H | Pair α x y} := …
```

**theorem** `F1Fecho.KMSGraphClosure.of_dense_pairs` (proof elided · prova elidida)

```lean
theorem of_dense_pairs (α : ℝ→H≃ₗᵢ[ℂ]H) (S : Set (H×H))
    (h : ∀ x∈S, ∀ y∈S, Pair α x y)
    (x y : H×H) (hx : x∈closure S) (hy : y∈closure S) : Pair α x y := …
```

### `TGLExt.F1Fecho394.KMSStripIntegralR2` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/KMSStripIntegralR2.lean)

> A two-sided exponential-moment strip theorem. This consumes an integrable
> dominator derived from the two vectors' true half-modular domains; it does not
> assume analyticity. The application to the concrete modular operator is a
> separate consumer. No KMS boundary exchange is assumed or concluded here.

**def** `F1Fecho.StripIntegral.bound`

```lean
def bound (a : X→ℂ) (h : X→ℝ) (x : X) : ℝ := ‖a x‖*(1+Real.exp (h x))
```

**def** `F1Fecho.StripIntegral.transform`

```lean
def transform (μ : Measure X) (a : X→ℂ) (h : X→ℝ) (z : ℂ) : ℂ :=
  ∫ x, a x*phase z (h x) ∂μ
```

**theorem** `F1Fecho.StripIntegral.integrand_measurable` (proof elided · prova elidida)

```lean
theorem integrand_measurable (μ : Measure X) (a : X→ℂ) (h : X→ℝ)
    (ha : AEStronglyMeasurable a μ) (hh : Measurable h) (z : ℂ) :
    AEStronglyMeasurable (fun x => a x*phase z (h x)) μ := …
```

**theorem** `F1Fecho.StripIntegral.integrand_bound` (proof elided · prova elidida)

```lean
theorem integrand_bound (a : X→ℂ) (h : X→ℝ) (z : ℂ)
    (hz0 : 0≤z.im) (hz1 : z.im≤1) (x : X) :
    ‖a x*phase z (h x)‖ ≤ bound a h x := …
```

**theorem** `F1Fecho.StripIntegral.integrand_integrable` (proof elided · prova elidida)

```lean
theorem integrand_integrable (μ : Measure X) (a : X→ℂ) (h : X→ℝ)
    (ha : AEStronglyMeasurable a μ) (hh : Measurable h)
    (hb : Integrable (bound a h) μ) (z : ℂ) (hz0 : 0≤z.im) (hz1 : z.im≤1) :
    Integrable (fun x => a x*phase z (h x)) μ := …
```

**theorem** `F1Fecho.StripIntegral.transform_bound` (proof elided · prova elidida)

```lean
theorem transform_bound (μ : Measure X) (a : X→ℂ) (h : X→ℝ)
    (hb : Integrable (bound a h) μ) (z : ℂ) (hz0 : 0≤z.im) (hz1 : z.im≤1) :
    ‖transform μ a h z‖ ≤ ∫ x, bound a h x ∂μ := …
```

**theorem** `F1Fecho.StripIntegral.transform_differentiableAt` (proof elided · prova elidida)

```lean
theorem transform_differentiableAt (μ : Measure X) (a : X→ℂ) (h : X→ℝ)
    (ha : AEStronglyMeasurable a μ) (hh : Measurable h)
    (hb : Integrable (bound a h) μ) (z : ℂ) (hz0 : 0<z.im) (hz1 : z.im<1) :
    DifferentiableAt ℂ (transform μ a h) z := …
```

**theorem** `F1Fecho.StripIntegral.transform_continuous_closed` (proof elided · prova elidida)

```lean
theorem transform_continuous_closed (μ : Measure X) (a : X→ℂ) (h : X→ℝ)
    (ha : AEStronglyMeasurable a μ) (hh : Measurable h)
    (hb : Integrable (bound a h) μ) :
    ContinuousOn (transform μ a h) {z : ℂ | 0≤z.im ∧ z.im≤1} := …
```

**theorem** `F1Fecho.StripIntegral.transform_diffContOnCl` (proof elided · prova elidida)

```lean
theorem transform_diffContOnCl (μ : Measure X) (a : X→ℂ) (h : X→ℝ)
    (ha : AEStronglyMeasurable a μ) (hh : Measurable h)
    (hb : Integrable (bound a h) μ) :
    DiffContOnCl ℂ (transform μ a h) {z : ℂ | 0<z.im ∧ z.im<1} := …
```

**theorem** `F1Fecho.StripIntegral.phase_top` (proof elided · prova elidida)

```lean
theorem phase_top (t h : ℝ) : phase ((t:ℂ)+Complex.I) h = (Real.exp h : ℂ)*phase t h := …
```

### `TGLExt.F1Fecho394.L2UnitaryMapR2` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/L2UnitaryMapR2.lean)

> Pointwise transport of L2 vectors by a prescribed Hilbert unitary.

**def** `F1Fecho.L2UnitaryMap.map`

```lean
def map : Lp E 2 μ→ₗᵢ[ℂ]Lp F 2 μ where
  toLinearMap := (U.toLinearIsometry.toContinuousLinearMap.compLpL 2 μ).toLinearMap
  norm_map' f := by
    simp only [Lp.norm_def]
    congr 1
    apply eLpNorm_congr_norm_ae
    filter_upwards [U.toLinearIsometry.toContinuousLinearMap.coeFn_compLpL f] with x hx
    change ‖(U.toLinearIsometry.toContinuousLinearMap.compLpL 2 μ f) x‖=‖f x‖
    rw [hx]
    exact U.norm_map (f x)
```

**theorem** `F1Fecho.L2UnitaryMap.map_ae` (proof elided · prova elidida)

```lean
theorem map_ae (f:Lp E 2 μ) : map μ U f =ᵐ[μ] fun x => U (f x) := …
```

**theorem** `F1Fecho.L2UnitaryMap.inverse` (proof elided · prova elidida)

```lean
theorem inverse (f:Lp E 2 μ) : map μ U.symm (map μ U f)=f := …
```

**def** `F1Fecho.L2UnitaryMap.unitary`

```lean
def unitary : Lp E 2 μ≃ₗᵢ[ℂ]Lp F 2 μ where
  toFun := map μ U
  map_add' := (map μ U).map_add
  map_smul' := (map μ U).map_smul
  norm_map' := (map μ U).norm_map
  invFun := map μ U.symm
  left_inv := inverse μ U
  right_inv := inverse μ U.symm
```

**theorem** `F1Fecho.L2UnitaryMap.unitary_ae` (proof elided · prova elidida)

```lean
theorem unitary_ae (f:Lp E 2 μ) : unitary μ U f =ᵐ[μ] fun x => U (f x) := …
```

### `TGLExt.F1Fecho394.LorentzFutureGenerationR6` · v393 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LorentzFutureGenerationR6.lean)

> Every Lorentz transformation with a future time column belongs to the
> already represented subgroup. The proof uses an explicit boost and a spatial
> reflection, followed by the proved time stabilizer. The action stays scalar.

**def** `F1Fecho.OrbitalSpatial.longitudinalUnit`

```lean
def longitudinalUnit : Spatial := spatialChart (0,1)
```

**theorem** `F1Fecho.OrbitalSpatial.longitudinalUnit_norm` (proof elided · prova elidida)

```lean
theorem longitudinalUnit_norm : ‖longitudinalUnit‖=1 := …
```

**theorem** `F1Fecho.OrbitalSpatial.lorentz_time_column_norm` (proof elided · prova elidida)

```lean
theorem lorentz_time_column_norm (L : LorentzGrp) :
    (lorentzLinear L timeBasis 0)^2=1+‖spatialPart (lorentzLinear L timeBasis)‖^2 := …
```

**theorem** `F1Fecho.OrbitalSpatial.boost_time_column` (proof elided · prova elidida)

```lean
theorem boost_time_column (s : ℝ) :
    (theBoost s).val.mulVec timeBasis=![Real.cosh s,Real.sinh s,0,0] := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialPart_boost_time` (proof elided · prova elidida)

```lean
theorem spatialPart_boost_time (r : ℝ) :
    spatialPart ((theBoost (Real.arsinh r)).val.mulVec timeBasis)=r • longitudinalUnit := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialLorentz_mem_generated` (proof elided · prova elidida)

```lean
theorem spatialLorentz_mem_generated (Q : Spatial≃ₗᵢ[ℝ]Spatial) :
    spatialLorentz Q ∈ generatedLorentz := …
```

**theorem** `F1Fecho.OrbitalSpatial.future_lorentz_mem_generated` (proof elided · prova elidida)

```lean
theorem future_lorentz_mem_generated (L : LorentzGrp)
    (hf : 0 < lorentzLinear L timeBasis 0) : L ∈ generatedLorentz := …
```

**def** `F1Fecho.OrbitalSpatial.futureLorentzUnitary`

```lean
def futureLorentzUnitary (L : LorentzGrp) (hf : 0 < lorentzLinear L timeBasis 0) :=
  generatedUnitary ⟨L,future_lorentz_mem_generated L hf⟩
```

**theorem** `F1Fecho.OrbitalSpatial.futureLorentzUnitary_U1` (proof elided · prova elidida)

```lean
theorem futureLorentzUnitary_U1 (L : LorentzGrp) (hf : 0 < lorentzLinear L timeBasis 0)
    (a : Fin 4 → ℝ) (f : TGLExt.ImportedSQ.H1) :
    futureLorentzUnitary L hf (TGLExt.ImportedSQ.U1 a f)=
      TGLExt.ImportedSQ.U1 (L.val.mulVec a) (futureLorentzUnitary L hf f) := …
```

### `TGLExt.F1Fecho394.LorentzFutureRepresentationR1` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LorentzFutureRepresentationR1.lean)

> Strong continuity and the actual product law of the scalar representation
> on every Lorentz matrix with future time column. This has no helicity phase.

**abbrev** `F1Fecho.OrbitalSpatial.FutureLorentz`

```lean
abbrev FutureLorentz := {L : LorentzGrp // 0 < lorentzLinear L timeBasis 0}
```

**def** `F1Fecho.OrbitalSpatial.futureToGenerated`

```lean
def futureToGenerated (L : FutureLorentz) : generatedLorentz :=
  ⟨L.val,future_lorentz_mem_generated L.val L.property⟩
```

**theorem** `F1Fecho.OrbitalSpatial.futureToGenerated_continuous` (proof elided · prova elidida)

```lean
theorem futureToGenerated_continuous : Continuous futureToGenerated := …
```

**theorem** `F1Fecho.OrbitalSpatial.futureLorentzUnitary_strongly_continuous` (proof elided · prova elidida)

```lean
theorem futureLorentzUnitary_strongly_continuous (f : H1) :
    Continuous (fun L : FutureLorentz => futureLorentzUnitary L.val L.property f) := …
```

**theorem** `F1Fecho.OrbitalSpatial.futureLorentzUnitary_mul` (proof elided · prova elidida)

```lean
theorem futureLorentzUnitary_mul (L M : LorentzGrp)
    (hL : 0 < lorentzLinear L timeBasis 0) (hM : 0 < lorentzLinear M timeBasis 0)
    (hLM : 0 < lorentzLinear (L*M) timeBasis 0) (f : H1) :
    futureLorentzUnitary (L*M) hLM f=
      futureLorentzUnitary L hL (futureLorentzUnitary M hM f) := …
```

### `TGLExt.F1Fecho394.LorentzTimeStabilizerR4` · v393 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LorentzTimeStabilizerR4.lean)

> A Lorentz element fixing the time basis vector is a spatial orthogonal
> transformation. This is an algebraic decomposition lemma, not helicity.

**def** `F1Fecho.OrbitalSpatial.timeBasis`

```lean
def timeBasis : Fin 4 → ℝ := ![1,0,0,0]
```

**def** `F1Fecho.OrbitalSpatial.spatialEmbed`

```lean
def spatialEmbed : Spatial →ₗ[ℝ] (Fin 4 → ℝ) where
  toFun v := let p:=spatialChart.symm v; ![0,p.2,p.1 0,p.1 1]
  map_add' x y := by ext i; fin_cases i <;> first | rfl | simp
  map_smul' c x := by ext i; fin_cases i <;> first | rfl | simp
```

**def** `F1Fecho.OrbitalSpatial.spatialPart`

```lean
def spatialPart : (Fin 4 → ℝ) →ₗ[ℝ] Spatial where
  toFun := spacetimeSpatial
  map_add' x y := by
    have hp : (![(x+y) 2,(x+y) 3],(x+y) 1)=
        (![x 2,x 3],x 1)+(![y 2,y 3],y 1) := by
      apply Prod.ext
      · funext i; fin_cases i <;> rfl
      · rfl
    change spatialChart (![(x+y) 2,(x+y) 3],(x+y) 1)=
      spatialChart (![x 2,x 3],x 1)+spatialChart (![y 2,y 3],y 1)
    rw [hp,spatialChart_add]
  map_smul' c x := by
    have hp : (![(c • x) 2,(c • x) 3],(c • x) 1)=c • (![x 2,x 3],x 1) := by
      apply Prod.ext
      · funext i; fin_cases i <;> rfl
      · rfl
    change spatialChart (![(c • x) 2,(c • x) 3],(c • x) 1)=c • spatialChart (![x 2,x 3],x 1)
    rw [hp,spatialChart_smul]
```

**theorem** `F1Fecho.OrbitalSpatial.spatialPart_embed` (proof elided · prova elidida)

```lean
theorem spatialPart_embed (v : Spatial) : spatialPart (spatialEmbed v)=v := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialEmbed_time` (proof elided · prova elidida)

```lean
theorem spatialEmbed_time (v : Spatial) : spatialEmbed v 0=0 := …
```

**theorem** `F1Fecho.OrbitalSpatial.spatialPart_timeBasis` (proof elided · prova elidida)

```lean
theorem spatialPart_timeBasis : spatialPart timeBasis=0 := …
```

**theorem** `F1Fecho.OrbitalSpatial.spacetime_decompose` (proof elided · prova elidida)

```lean
theorem spacetime_decompose (a : Fin 4 → ℝ) :
    a=a 0 • timeBasis+spatialEmbed (spatialPart a) := …
```

**def** `F1Fecho.OrbitalSpatial.lorentzLinear`

```lean
def lorentzLinear (L : LorentzGrp) : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ) where
  toFun := L.val.mulVec
  map_add' a b := Matrix.mulVec_add _ _ _
  map_smul' c a := by simp [Matrix.mulVec_smul]
```

**theorem** `F1Fecho.OrbitalSpatial.lorentz_fixed_time_coordinate` (proof elided · prova elidida)

```lean
theorem lorentz_fixed_time_coordinate (L : LorentzGrp)
    (hL : lorentzLinear L timeBasis=timeBasis) (a : Fin 4 → ℝ) :
    lorentzLinear L a 0=a 0 := …
```

**def** `F1Fecho.OrbitalSpatial.spatialRestriction`

```lean
def spatialRestriction (L : LorentzGrp) : Spatial →ₗ[ℝ] Spatial :=
  spatialPart.comp ((lorentzLinear L).comp spatialEmbed)
```

**theorem** `F1Fecho.OrbitalSpatial.spatialRestriction_norm` (proof elided · prova elidida)

```lean
theorem spatialRestriction_norm (L : LorentzGrp)
    (hL : lorentzLinear L timeBasis=timeBasis) (v : Spatial) :
    ‖spatialRestriction L v‖=‖v‖ := …
```

**def** `F1Fecho.OrbitalSpatial.spatialRestrictionIsometry`

```lean
def spatialRestrictionIsometry (L : LorentzGrp)
    (hL : lorentzLinear L timeBasis=timeBasis) : Spatial →ₗᵢ[ℝ] Spatial where
  toLinearMap := spatialRestriction L
  norm_map' := spatialRestriction_norm L hL
```

**def** `F1Fecho.OrbitalSpatial.spatialRestrictionEquiv`

```lean
def spatialRestrictionEquiv (L : LorentzGrp)
    (hL : lorentzLinear L timeBasis=timeBasis) : Spatial≃ₗᵢ[ℝ]Spatial :=
  LinearIsometryEquiv.ofSurjective (spatialRestrictionIsometry L hL)
    (LinearMap.injective_iff_surjective.mp (spatialRestrictionIsometry L hL).injective)
```

**theorem** `F1Fecho.OrbitalSpatial.spatialRestriction_all` (proof elided · prova elidida)

```lean
theorem spatialRestriction_all (L : LorentzGrp)
    (hL : lorentzLinear L timeBasis=timeBasis) (a : Fin 4 → ℝ) :
    spatialPart (lorentzLinear L a)=spatialRestriction L (spatialPart a) := …
```

**theorem** `F1Fecho.OrbitalSpatial.lorentz_fixed_time_spatial` (proof elided · prova elidida)

```lean
theorem lorentz_fixed_time_spatial (L : LorentzGrp)
    (hL : lorentzLinear L timeBasis=timeBasis) :
    L=spatialLorentz (spatialRestrictionEquiv L hL) := …
```

**theorem** `F1Fecho.OrbitalSpatial.lorentz_fixed_time_mem_generated` (proof elided · prova elidida)

```lean
theorem lorentz_fixed_time_mem_generated (L : LorentzGrp)
    (hL : lorentzLinear L timeBasis=timeBasis) : L ∈ generatedLorentz := …
```

### `TGLExt.F1Fecho394.NetworkProofAuditR3` · v393 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/NetworkProofAuditR3.lean)

### `TGLExt.F1Fecho394.NetworkProofAuditR7` · v393 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/NetworkProofAuditR7.lean)

### `TGLExt.F1Fecho394.NetworkProofAuditR8` · v393 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/NetworkProofAuditR8.lean)

### `TGLExt.F1Fecho394.NoFiniteInvariantR3` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/NoFiniteInvariantR3.lean)

> Absence of common one-dimensional eigenspaces excludes finite invariant
> subspaces and compact symmetric operators in the commutant. This is an
> intermediate step toward the Fock no-fixed-vector field, not that field.

**theorem** `F1Fecho.NoFiniteInvariant.finite_invariant_eq_bot` (proof elided · prova elidida)

```lean
theorem finite_invariant_eq_bot (A : ℝ → H →L[ℂ] H)
    (hstar : ∀ s, star (A s) = A (-s))
    (hcomm : ∀ s t, Commute (A s) (A t))
    (hnorm : ∀ s x, ‖A s x‖ = ‖x‖)
    (hno : ∀ x : H, (∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ A s x = c • x) → x = 0)
    (S : Submodule ℂ H) [FiniteDimensional ℂ S]
    (hInv : ∀ s x, x ∈ S → A s x ∈ S) : S = ⊥ := …
```

**theorem** `F1Fecho.NoFiniteInvariant.compact_symmetric_commutant_eq_zero` (proof elided · prova elidida)

```lean
theorem compact_symmetric_commutant_eq_zero (A : ℝ → H →L[ℂ] H)
    (hstar : ∀ s, star (A s) = A (-s))
    (hcomm : ∀ s t, Commute (A s) (A t))
    (hnorm : ∀ s x, ‖A s x‖ = ‖x‖)
    (hno : ∀ x : H, (∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ A s x = c • x) → x = 0)
    (B : H →L[ℂ] H) (hB : IsCompactOperator B) (hs : B.IsSymmetric)
    (hBA : ∀ s, Commute B (A s)) : B = 0 := …
```

