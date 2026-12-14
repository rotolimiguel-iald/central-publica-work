<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 38 of 138 · parte 38 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_037.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_039.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ContinuousModularReconstruction` · v331 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuousModularReconstruction.lean)

**theorem** `ChatgptAudit.Continuous050.continuous_tomita_eq_generic` (proof elided · prova elidida)

> The generic construction is the already constructed concrete Tomita operator.

```lean
theorem continuous_tomita_eq_generic (c : ℝ) (x : (continuousModularOperator c).domain) :
    continuousModularTomita c x =
      genericTomita (continuousModularOperator c) spectralJ x := …
```

**def** `ChatgptAudit.Continuous050.continuousTomitaAdjoint`

```lean
def continuousTomitaAdjoint (c : ℝ) : SpectralHilbert →ₛₗ.[starRingEnd ℂ] SpectralHilbert :=
  genericTomitaAdjoint (continuousModularOperator c) spectralJ
```

**theorem** `ChatgptAudit.Continuous050.continuous_tomita_adjoint_pairing` (proof elided · prova elidida)

```lean
theorem continuous_tomita_adjoint_pairing (c : ℝ)
    (x : (continuousModularOperator c).domain) (y : (continuousTomitaAdjoint c).domain) :
    inner ℂ (continuousModularTomita c x) (y : SpectralHilbert) =
      inner ℂ (continuousTomitaAdjoint c y) (x : SpectralHilbert) := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_tomita_adjoint_maximal` (proof elided · prova elidida)

```lean
theorem continuous_tomita_adjoint_maximal (c : ℝ) {y z : SpectralHilbert}
    (h : ∀ x : (continuousModularOperator c).domain,
      inner ℂ (continuousModularTomita c x) y = inner ℂ z (x : SpectralHilbert)) :
    ∃ hy : y ∈ (continuousTomitaAdjoint c).domain,
      continuousTomitaAdjoint c ⟨y, hy⟩ = z := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_tomita_adjoint_domain_iff` (proof elided · prova elidida)

```lean
theorem continuous_tomita_adjoint_domain_iff (c : ℝ) (y : SpectralHilbert) :
    y ∈ (continuousTomitaAdjoint c).domain ↔
      ∃ z : SpectralHilbert, ∀ x : (continuousModularOperator c).domain,
        inner ℂ (continuousModularTomita c x) y = inner ℂ z (x : SpectralHilbert) := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_tomita_composition_domain` (proof elided · prova elidida)

```lean
theorem continuous_tomita_composition_domain (c : ℝ)
    (x : (continuousModularOperator c).domain) :
    continuousModularTomita c x ∈ (continuousTomitaAdjoint c).domain ↔
      continuousModularOperator c x ∈ (continuousModularOperator c).domain := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_tomita_adjoint_comp` (proof elided · prova elidida)

```lean
theorem continuous_tomita_adjoint_comp (c : ℝ)
    (x : (continuousModularOperator c).domain)
    (hx : continuousModularOperator c x ∈ (continuousModularOperator c).domain) :
    continuousTomitaAdjoint c
      ⟨continuousModularTomita c x, (continuous_tomita_composition_domain c x).mpr hx⟩ =
        continuousModularOperator c ⟨continuousModularOperator c x, hx⟩ := …
```

**def** `ChatgptAudit.Continuous050.continuousModularDelta`

> The full graph characterization below identifies this operator as S†S.

```lean
def continuousModularDelta (c : ℝ) : SpectralHilbert →ₗ.[ℂ] SpectralHilbert :=
  continuousModularSquare c
```

**theorem** `ChatgptAudit.Continuous050.continuous_delta_graph_iff_tomita_comp` (proof elided · prova elidida)

```lean
theorem continuous_delta_graph_iff_tomita_comp (c : ℝ) (f g : SpectralHilbert) :
    (f, g) ∈ (continuousModularDelta c).graph ↔
      ∃ hf : f ∈ (continuousModularOperator c).domain,
        ∃ hSf : continuousModularTomita c ⟨f, hf⟩ ∈ (continuousTomitaAdjoint c).domain,
          continuousTomitaAdjoint c ⟨continuousModularTomita c ⟨f, hf⟩, hSf⟩ = g := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_delta_eq_double` (proof elided · prova elidida)

```lean
theorem continuous_delta_eq_double (c : ℝ) :
    continuousModularDelta c = continuousModularOperator (2*c) := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_delta_domain_iff` (proof elided · prova elidida)

```lean
theorem continuous_delta_domain_iff (c : ℝ) (f : SpectralHilbert) :
    f ∈ (continuousModularDelta c).domain ↔
      ∃ hf : f ∈ (continuousModularOperator c).domain,
        continuousModularTomita c ⟨f, hf⟩ ∈ (continuousTomitaAdjoint c).domain := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_delta_selfadjoint` (proof elided · prova elidida)

```lean
theorem continuous_delta_selfadjoint (c : ℝ) : IsSelfAdjoint (continuousModularDelta c) := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_delta_closed` (proof elided · prova elidida)

```lean
theorem continuous_delta_closed (c : ℝ) : (continuousModularDelta c).IsClosed := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_delta_energy` (proof elided · prova elidida)

```lean
theorem continuous_delta_energy (c : ℝ) (x : (continuousModularDelta c).domain) :
    (inner ℂ (continuousModularDelta c x) (x : SpectralHilbert)).re =
      ‖continuousModularTomita c ⟨(x : SpectralHilbert), x.property.choose⟩‖ ^ 2 := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_delta_positive` (proof elided · prova elidida)

```lean
theorem continuous_delta_positive (c : ℝ) (x : (continuousModularDelta c).domain) :
    0 ≤ (inner ℂ (x : SpectralHilbert) (continuousModularDelta c x)).re := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_positive_square_root` (proof elided · prova elidida)

> A positive self-adjoint square root, with its exact composition domain proved above.

```lean
theorem continuous_modular_positive_square_root (c : ℝ) :
    IsSelfAdjoint (continuousModularOperator c) ∧
      (∀ x : (continuousModularOperator c).domain,
        0 ≤ (inner ℂ (x : SpectralHilbert) (continuousModularOperator c x)).re) ∧
      continuousModularSquare c = continuousModularDelta c := …
```

### `TGLExt.ContinuousModularResolvent` · v331 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuousModularResolvent.lean)

**instance** `ChatgptAudit.Continuous050.instSpectralOperatorRealModule`

> Use the real action induced by the complex action, avoiding the Lp instance diamond.

```lean
local instance instSpectralOperatorRealModule :
    Module ℝ (SpectralHilbert →L[ℂ] SpectralHilbert) :=
  Module.restrictScalars ℝ ℂ (SpectralHilbert →L[ℂ] SpectralHilbert)
```

**theorem** `ChatgptAudit.Continuous050.spectral_operator_real_smul_apply` (proof elided · prova elidida)

> The compatible action is pointwise the ordinary real action on the Hilbert space.

```lean
theorem spectral_operator_real_smul_apply (r : ℝ)
    (A : SpectralHilbert →L[ℂ] SpectralHilbert) (f : SpectralHilbert) :
    (r • A) f = r • (A f) := …
```

**theorem** `ChatgptAudit.Continuous050.bounded_spectral_multiplier_nonneg` (proof elided · prova elidida)

> Nonnegative scalar weights produce positive bounded operators in the Loewner order.

```lean
theorem bounded_spectral_multiplier_nonneg (w : ℝ → ℝ) (hw : Continuous w)
    (hb : ∀ x, ‖w x‖ ≤ 1) (hn : ∀ x, 0 ≤ w x) :
    0 ≤ boundedSpectralMultiplier w hw hb := …
```

**theorem** `ChatgptAudit.Continuous050.spectralA_nonneg` (proof elided · prova elidida)

```lean
theorem spectralA_nonneg (c : ℝ) : 0 ≤ spectralA c := …
```

**theorem** `ChatgptAudit.Continuous050.spectralB_nonneg` (proof elided · prova elidida)

```lean
theorem spectralB_nonneg (c : ℝ) : 0 ≤ spectralB c := …
```

**def** `ChatgptAudit.Continuous050.continuousResolvent`

> Its resolvent meaning is proved by the two domain identities below.

```lean
def continuousResolvent (c : ℝ) : SpectralHilbert →L[ℂ] SpectralHilbert :=
  spectralA c * spectralA c
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_complement` (proof elided · prova elidida)

```lean
theorem continuous_resolvent_complement (c : ℝ) :
    1 - continuousResolvent c = spectralB c * spectralB c := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_sqrt` (proof elided · prova elidida)

```lean
theorem continuous_resolvent_sqrt (c : ℝ) :
    CFC.sqrt (continuousResolvent c) = spectralA c := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_complement_sqrt` (proof elided · prova elidida)

```lean
theorem continuous_resolvent_complement_sqrt (c : ℝ) :
    CFC.sqrt (1 - continuousResolvent c) = spectralB c := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_graph_from_cfc` (proof elided · prova elidida)

> The graph coordinates are genuine bounded CFC roots.

```lean
theorem continuous_modular_graph_from_cfc (c : ℝ) (f g : SpectralHilbert) :
    (f,g) ∈ (continuousModularOperator c).graph ↔
      ∃ h : SpectralHilbert,
        CFC.sqrt (continuousResolvent c) h = f ∧
        CFC.sqrt (1 - continuousResolvent c) h = g := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_domain_from_cfc` (proof elided · prova elidida)

```lean
theorem continuous_modular_domain_from_cfc (c : ℝ) :
    (continuousModularOperator c).domain =
      (CFC.sqrt (continuousResolvent c)).range := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_ae` (proof elided · prova elidida)

> Pointwise meaning of the bounded resolvent, independent of its inverse identities.

```lean
theorem continuous_resolvent_ae (c : ℝ) (f : SpectralHilbert) :
    continuousResolvent c f =ᵐ[volume]
      fun x => (spectralWeightA c x : ℂ)^2 * f x := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_square_graph` (proof elided · prova elidida)

> The two bounded coordinates construct both successive domain witnesses.

```lean
theorem continuous_resolvent_square_graph (c : ℝ) (f : SpectralHilbert) :
    (continuousResolvent c f, spectralB c (spectralB c f)) ∈
      (continuousModularSquare c).graph := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_mem_square_domain` (proof elided · prova elidida)

```lean
theorem continuous_resolvent_mem_square_domain (c : ℝ) (f : SpectralHilbert) :
    continuousResolvent c f ∈ (continuousModularSquare c).domain := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_square_apply` (proof elided · prova elidida)

```lean
theorem continuous_resolvent_square_apply (c : ℝ) (f : SpectralHilbert) :
    continuousModularSquare c
      ⟨continuousResolvent c f, continuous_resolvent_mem_square_domain c f⟩ =
        spectralB c (spectralB c f) := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_right_inverse` (proof elided · prova elidida)

> (I+T_c²) C_c f=f, with C_c f proved to lie in the full square domain.

```lean
theorem continuous_resolvent_right_inverse (c : ℝ) (f : SpectralHilbert) :
    continuousResolvent c f +
      continuousModularSquare c
        ⟨continuousResolvent c f, continuous_resolvent_mem_square_domain c f⟩ = f := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_left_inverse` (proof elided · prova elidida)

> C_c (x+T_c²x)=x for every x in the actual composition domain.

```lean
theorem continuous_resolvent_left_inverse (c : ℝ)
    (x : (continuousModularSquare c).domain) :
    continuousResolvent c ((x : SpectralHilbert) + continuousModularSquare c x) =
      (x : SpectralHilbert) := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_resolvent_unique` (proof elided · prova elidida)

> Uniqueness of the bounded resolvent among maps satisfying the right-inverse domain law.

```lean
theorem continuous_resolvent_unique (c : ℝ)
    (R : SpectralHilbert →L[ℂ] SpectralHilbert)
    (hdom : ∀ f : SpectralHilbert, R f ∈ (continuousModularSquare c).domain)
    (hinv : ∀ f : SpectralHilbert,
      R f + continuousModularSquare c ⟨R f,hdom f⟩ = f) :
    R = continuousResolvent c := …
```

### `TGLExt.ContinuousModularSquare` · v331 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuousModularSquare.lean)

**def** `ChatgptAudit.Continuous050.partialSquareDomain`

> The actual domain of two successive applications, with no invariance assumption.

```lean
def partialSquareDomain {H : Type*} [AddCommGroup H] [Module ℂ H]
    (T : H →ₗ.[ℂ] H) : Submodule ℂ H where
  carrier := {f | ∃ hf : f ∈ T.domain,
    T ⟨f,hf⟩ ∈ T.domain}
  zero_mem' := by
    refine ⟨T.domain.zero_mem, ?_⟩
    change T 0 ∈ T.domain
    rw [LinearPMap.map_zero]
    exact T.domain.zero_mem
  add_mem' := by
    rintro f g ⟨hf,hTf⟩ ⟨hg,hTg⟩
    refine ⟨T.domain.add_mem hf hg, ?_⟩
    change T
      ((⟨f,hf⟩ : T.domain) + ⟨g,hg⟩) ∈ _
    rw [LinearPMap.map_add]
    exact T.domain.add_mem hTf hTg
  smul_mem' := by
    rintro z f ⟨hf,hTf⟩
    refine ⟨T.domain.smul_mem z hf, ?_⟩
    change T
      (z • (⟨f,hf⟩ : T.domain)) ∈ _
    rw [LinearPMap.map_smul]
    exact T.domain.smul_mem z hTf
```

**def** `ChatgptAudit.Continuous050.continuousModularSquareDomain`

> Specialization of the genuine composition domain to the continuous model.

```lean
def continuousModularSquareDomain (c : ℝ) : Submodule ℂ SpectralHilbert :=
  partialSquareDomain (continuousModularOperator c)
```

**def** `ChatgptAudit.Continuous050.continuousModularSquareInput`

> Inclusion of the composition domain into the domain of its first application.

```lean
def continuousModularSquareInput (c : ℝ) :
    continuousModularSquareDomain c →ₗ[ℂ] (continuousModularOperator c).domain :=
  Submodule.inclusion (fun _ hf => hf.choose)
```

**def** `ChatgptAudit.Continuous050.continuousModularSquare`

> T_c composed with itself on the domain on which both applications exist.

```lean
def continuousModularSquare (c : ℝ) : SpectralHilbert →ₗ.[ℂ] SpectralHilbert where
  domain := continuousModularSquareDomain c
  toFun := (continuousModularOperator c).toFun.comp
    (((continuousModularOperator c).toFun.comp (continuousModularSquareInput c)).codRestrict
      (continuousModularOperator c).domain (fun f => f.property.choose_spec))
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_square_domain_iff` (proof elided · prova elidida)

```lean
theorem continuous_modular_square_domain_iff (c : ℝ) (f : SpectralHilbert) :
    f ∈ (continuousModularSquare c).domain ↔
      ∃ hf : f ∈ (continuousModularOperator c).domain,
        continuousModularOperator c ⟨f,hf⟩ ∈ (continuousModularOperator c).domain := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_square_apply` (proof elided · prova elidida)

```lean
theorem continuous_modular_square_apply (c : ℝ)
    (f : (continuousModularSquare c).domain) :
    continuousModularSquare c f =
      continuousModularOperator c
        ⟨continuousModularOperator c ⟨(f : SpectralHilbert), f.property.choose⟩,
          f.property.choose_spec⟩ := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_square_graph_iff` (proof elided · prova elidida)

```lean
theorem continuous_modular_square_graph_iff (c : ℝ) (f g : SpectralHilbert) :
    (f,g) ∈ (continuousModularSquare c).graph ↔
      ∃ h : SpectralHilbert, (f,h) ∈ (continuousModularOperator c).graph ∧
        (h,g) ∈ (continuousModularOperator c).graph := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_weight_double` (proof elided · prova elidida)

```lean
theorem continuous_weight_double (c x : ℝ) :
    Real.exp (-(2*c) * x) = Real.exp (-c * x) ^ 2 := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_weight_double_complex` (proof elided · prova elidida)

```lean
theorem continuous_weight_double_complex (c x : ℝ) :
    (Real.exp (-(2*c) * x) : ℂ) =
      (Real.exp (-c * x) : ℂ) * (Real.exp (-c * x) : ℂ) := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_weight_half_norm_le` (proof elided · prova elidida)

> A pointwise bound that proves the missing inclusion of domains.

```lean
theorem continuous_weight_half_norm_le (c x : ℝ) (z : ℂ) :
    ‖(Real.exp (-c*x) : ℂ) * z‖ ≤
      ‖z‖ + ‖(Real.exp (-(2*c)*x) : ℂ) * z‖ := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_double_domain_le` (proof elided · prova elidida)

> The input is arbitrary in H; membership in D_c is a conclusion.

```lean
theorem continuous_modular_double_domain_le (c : ℝ) :
    (continuousModularOperator (2*c)).domain ≤ (continuousModularOperator c).domain := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_square_eq` (proof elided · prova elidida)

> Exact equality of partial operators, including their domains.

```lean
theorem continuous_modular_square_eq (c : ℝ) :
    continuousModularSquare c = continuousModularOperator (2*c) := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_square_domain_eq` (proof elided · prova elidida)

```lean
theorem continuous_modular_square_domain_eq (c : ℝ) :
    (continuousModularSquare c).domain = (continuousModularOperator (2*c)).domain := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_composable_iff` (proof elided · prova elidida)

> Global composability criterion; no initial domain assumption is added.

```lean
theorem continuous_modular_composable_iff (c : ℝ) (f : SpectralHilbert) :
    (∃ hf : f ∈ (continuousModularOperator c).domain,
      continuousModularOperator c ⟨f,hf⟩ ∈ (continuousModularOperator c).domain) ↔
        f ∈ (continuousModularOperator (2*c)).domain := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_square_closed` (proof elided · prova elidida)

```lean
theorem continuous_modular_square_closed (c : ℝ) : (continuousModularSquare c).IsClosed := …
```

**theorem** `ChatgptAudit.Continuous050.continuous_modular_square_selfadjoint` (proof elided · prova elidida)

```lean
theorem continuous_modular_square_selfadjoint (c : ℝ) :
    IsSelfAdjoint (continuousModularSquare c) := …
```

### `TGLExt.ContinuousModularStandardSubspace` · v331 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuousModularStandardSubspace.lean)

**def** `ChatgptAudit.Continuous049.continuousModularTomita`

> The concrete densely defined anti-linear Tomita map.

```lean
def continuousModularTomita (c : ℝ) :
    (continuousModularOperator c).domain →ₛₗ[starRingEnd ℂ] SpectralHilbert :=
  boundedGraphTomita (spectralA c) (spectralB c) (spectralA_injective c) spectralJ
```

**def** `ChatgptAudit.Continuous049.continuousStandardSubspace`

> A standard real subspace of Lebesgue L² built from explicit multipliers.

```lean
def continuousStandardSubspace (c : ℝ) : StandardSubspace SpectralHilbert :=
  boundedGraphStandardSubspace (spectralA c) (spectralB c) (spectralA_injective c)
    (spectralA_selfadjoint c) (spectralAB_commute c) (spectralAB_square_sum c)
    spectralJ spectralJ_involutive (spectralJB_eq_AJ c)
```

**theorem** `ChatgptAudit.Continuous049.continuous_tomita_domain_dense` (proof elided · prova elidida)

```lean
theorem continuous_tomita_domain_dense (c : ℝ) :
    Dense ((continuousModularOperator c).domain : Set SpectralHilbert) := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_tomita_closed` (proof elided · prova elidida)

```lean
theorem continuous_tomita_closed (c : ℝ) :
    IsClosed (Set.range (fun f : (continuousModularOperator c).domain =>
      ((f : SpectralHilbert), continuousModularTomita c f))) := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_tomita_maps_domain` (proof elided · prova elidida)

```lean
theorem continuous_tomita_maps_domain (c : ℝ) (f : (continuousModularOperator c).domain) :
    continuousModularTomita c f ∈ (continuousModularOperator c).domain := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_tomita_involutive` (proof elided · prova elidida)

```lean
theorem continuous_tomita_involutive (c : ℝ) (f : (continuousModularOperator c).domain) :
    continuousModularTomita c
      ⟨continuousModularTomita c f, continuous_tomita_maps_domain c f⟩ = (f : SpectralHilbert) := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_J_tomita_eq_modular` (proof elided · prova elidida)

```lean
theorem continuous_J_tomita_eq_modular (c : ℝ) (f : (continuousModularOperator c).domain) :
    spectralJ (continuousModularTomita c f) = continuousModularOperator c f := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_standard_fixed_iff` (proof elided · prova elidida)

```lean
theorem continuous_standard_fixed_iff (c : ℝ) (f : SpectralHilbert) :
    f ∈ (continuousStandardSubspace c).toClosedSubmodule ↔
      ∃ hf : f ∈ (continuousModularOperator c).domain,
        continuousModularTomita c ⟨f, hf⟩ = f := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_domain_iff_standard_sum` (proof elided · prova elidida)

```lean
theorem continuous_domain_iff_standard_sum (c : ℝ) (f : SpectralHilbert) :
    f ∈ (continuousModularOperator c).domain ↔
      ∃ h k : SpectralHilbert,
        h ∈ (continuousStandardSubspace c).toClosedSubmodule ∧
        k ∈ (continuousStandardSubspace c).toClosedSubmodule ∧ f = h + I • k := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_tomita_decomposition` (proof elided · prova elidida)

```lean
theorem continuous_tomita_decomposition (c : ℝ) (f : (continuousModularOperator c).domain) :
    ∃ h k : SpectralHilbert,
      h ∈ (continuousStandardSubspace c).toClosedSubmodule ∧
      k ∈ (continuousStandardSubspace c).toClosedSubmodule ∧
      (f : SpectralHilbert) = h + I • k ∧ continuousModularTomita c f = h - I • k := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_tomita_apply_ae` (proof elided · prova elidida)

> The Tomita map is explicit almost everywhere on its weighted L² domain.

```lean
theorem continuous_tomita_apply_ae (c : ℝ) (f : (continuousModularOperator c).domain) :
    continuousModularTomita c f =ᵐ[volume]
      fun x => (Real.exp (c * x) : ℂ) * star ((f : SpectralHilbert) (-x)) := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_tomita_zero_apply` (proof elided · prova elidida)

```lean
theorem continuous_tomita_zero_apply (f : (continuousModularOperator 0).domain) :
    continuousModularTomita 0 f = spectralJ (f : SpectralHilbert) := …
```

### `TGLExt.CovariantAreaCounterexample` · v331 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CovariantAreaCounterexample.lean)

**abbrev** `ChatgptAudit.Covariant053.ReferenceOperator`

```lean
abbrev ReferenceOperator :=
  TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference
```

**def** `ChatgptAudit.Covariant053.normalizedCovariantForm`

> Both forms are normalized on the same first-site GNS orthonormal pair.

```lean
def normalizedCovariantForm (epsilon : ℝ) :
    ReferenceOperator →ₗ[ℝ] ReferenceOperator →ₗ[ℝ] ℝ :=
  (2 * (1 / 9 + epsilon / 81))⁻¹ • stateCovariantBilinear thirdThermalReference epsilon
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_apply` (proof elided · prova elidida)

```lean
theorem normalized_covariant_apply (epsilon : ℝ) (A B : ReferenceOperator) :
    normalizedCovariantForm epsilon A B =
      (2 * (1 / 9 + epsilon / 81))⁻¹ *
        stateCovariantBilinear thirdThermalReference epsilon A B := …
```

**theorem** `ChatgptAudit.Covariant053.normalization_positive` (proof elided · prova elidida)

```lean
theorem normalization_positive (epsilon : ℝ) (he : 0 ≤ epsilon) :
    0 < (2 * (1 / 9 + epsilon / 81))⁻¹ := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_symmetric` (proof elided · prova elidida)

```lean
theorem normalized_covariant_symmetric (epsilon : ℝ) (A B : ReferenceOperator) :
    normalizedCovariantForm epsilon A B = normalizedCovariantForm epsilon B A := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_nonneg` (proof elided · prova elidida)

```lean
theorem normalized_covariant_nonneg (epsilon : ℝ) (he : 0 ≤ epsilon)
    (A : ReferenceOperator) : 0 ≤ normalizedCovariantForm epsilon A A := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_invariant` (proof elided · prova elidida)

> Covariance quantifies over every actual tower horizon, with the original adjoint action.

```lean
theorem normalized_covariant_invariant (epsilon : ℝ) (h : TowerHorizon thirdThermalReference)
    (A B : ReferenceOperator) (hA : A ∈ theFactorObject thirdThermalReference)
    (hAsa : IsSelfAdjoint A) (hB : B ∈ theFactorObject thirdThermalReference)
    (hBsa : IsSelfAdjoint B) :
    normalizedCovariantForm epsilon (adT h A) (adT h B) =
      normalizedCovariantForm epsilon A B := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_kernel` (proof elided · prova elidida)

```lean
theorem normalized_covariant_kernel (epsilon : ℝ) (he : 0 ≤ epsilon)
    (A : ReferenceOperator) (hA : A ∈ theFactorObject thirdThermalReference)
    (hAsa : IsSelfAdjoint A) :
    normalizedCovariantForm epsilon A A = 0 ↔ A ∈ omegaCentralizer thirdThermalReference := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_positive_iff` (proof elided · prova elidida)

```lean
theorem normalized_covariant_positive_iff (epsilon : ℝ) (he : 0 ≤ epsilon)
    (A : ReferenceOperator) (hA : A ∈ theFactorObject thirdThermalReference)
    (hAsa : IsSelfAdjoint A) :
    0 < normalizedCovariantForm epsilon A A ↔
      A ∉ omegaCentralizer thirdThermalReference := …
```

**theorem** `ChatgptAudit.Covariant053.state_covariant_rotating_pair_gram` (proof elided · prova elidida)

> A calculation for any two vectors on which D acts as a real rotation times k.

```lean
theorem state_covariant_rotating_pair_gram (P : SiteProfile) (epsilon k n : ℝ)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hDA : statePolarizer P (A (hOmega P)) = k • B (hOmega P))
    (hDB : statePolarizer P (B (hOmega P)) = (-k) • A (hOmega P))
    (hAA : inner ℝ (A (hOmega P)) (A (hOmega P)) = n)
    (hBB : inner ℝ (B (hOmega P)) (B (hOmega P)) = n)
    (hAB : inner ℝ (A (hOmega P)) (B (hOmega P)) = 0)
    (hBA : inner ℝ (B (hOmega P)) (A (hOmega P)) = 0) :
    formGram (stateCovariantBilinear P epsilon) A B =
      !![(k^2 + epsilon * k^4) * n, 0; 0, (k^2 + epsilon * k^4) * n] := …
```

**theorem** `ChatgptAudit.Covariant053.first_pair_real_gram` (proof elided · prova elidida)

```lean
theorem first_pair_real_gram :
    inner ℝ (sitePauliX thirdThermalReference 0 (hOmega _))
      (sitePauliX thirdThermalReference 0 (hOmega _)) = 1 ∧
    inner ℝ (sitePauliY thirdThermalReference 0 (hOmega _))
      (sitePauliY thirdThermalReference 0 (hOmega _)) = 1 ∧
    inner ℝ (sitePauliX thirdThermalReference 0 (hOmega _))
      (sitePauliY thirdThermalReference 0 (hOmega _)) = 0 ∧
    inner ℝ (sitePauliY thirdThermalReference 0 (hOmega _))
      (sitePauliX thirdThermalReference 0 (hOmega _)) = 0 := …
```

**theorem** `ChatgptAudit.Covariant053.first_pair_unnormalized_gram` (proof elided · prova elidida)

```lean
theorem first_pair_unnormalized_gram (epsilon : ℝ) :
    formGram (stateCovariantBilinear thirdThermalReference epsilon)
      (sitePauliX thirdThermalReference 0) (sitePauliY thirdThermalReference 0) =
      !![1 / 9 + epsilon / 81, 0; 0, 1 / 9 + epsilon / 81] := …
```

**theorem** `ChatgptAudit.Covariant053.double_pair_unnormalized_gram` (proof elided · prova elidida)

```lean
theorem double_pair_unnormalized_gram (epsilon : ℝ) :
    formGram (stateCovariantBilinear thirdThermalReference epsilon) doubleFlipX doubleFlipY =
      !![1 / 5 + 9 * epsilon / 125, 0; 0, 1 / 5 + 9 * epsilon / 125] := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_first_pair_gram` (proof elided · prova elidida)

> This fixed trace-one calibration is shared by the entire epsilon family.

```lean
theorem normalized_first_pair_gram (epsilon : ℝ) (he : 0 ≤ epsilon) :
    formGram (normalizedCovariantForm epsilon)
      (sitePauliX thirdThermalReference 0) (sitePauliY thirdThermalReference 0) =
      !![1 / 2, 0; 0, 1 / 2] := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_double_pair_gram_zero` (proof elided · prova elidida)

```lean
theorem normalized_double_pair_gram_zero :
    formGram (normalizedCovariantForm 0) doubleFlipX doubleFlipY =
      !![9 / 10, 0; 0, 9 / 10] := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_double_pair_gram_one` (proof elided · prova elidida)

```lean
theorem normalized_double_pair_gram_one :
    formGram (normalizedCovariantForm 1) doubleFlipX doubleFlipY =
      !![1377 / 1250, 0; 0, 1377 / 1250] := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_double_pair_area_zero` (proof elided · prova elidida)

```lean
theorem normalized_double_pair_area_zero :
    formArea (normalizedCovariantForm 0) doubleFlipX doubleFlipY = 9 / 10 := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_double_pair_area_one` (proof elided · prova elidida)

```lean
theorem normalized_double_pair_area_one :
    formArea (normalizedCovariantForm 1) doubleFlipX doubleFlipY = 1377 / 1250 := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_area_gap` (proof elided · prova elidida)

```lean
theorem normalized_area_gap :
    formArea (normalizedCovariantForm 1) doubleFlipX doubleFlipY -
      formArea (normalizedCovariantForm 0) doubleFlipX doubleFlipY = 126 / 625 := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_forms_distinct` (proof elided · prova elidida)

```lean
theorem normalized_forms_distinct : normalizedCovariantForm 0 ≠ normalizedCovariantForm 1 := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_forms_not_global_rescaling` (proof elided · prova elidida)

> The same calibration cannot make these two global forms scalar multiples.

```lean
theorem normalized_forms_not_global_rescaling (c : ℝ) :
    normalizedCovariantForm 1 ≠ c • normalizedCovariantForm 0 := …
```

**theorem** `ChatgptAudit.Covariant053.two_global_covariant_calibrated_forms` (proof elided · prova elidida)

> Fixed state, factor, action, calibration and effective directions; two different areas.

```lean
theorem two_global_covariant_calibrated_forms :
    ∃ F G : ReferenceOperator →ₗ[ℝ] ReferenceOperator →ₗ[ℝ] ℝ,
      F ≠ G ∧
      (∀ A B, F A B = F B A ∧ G A B = G B A) ∧
      (∀ A, 0 ≤ F A A ∧ 0 ≤ G A A) ∧
      (∀ h : TowerHorizon thirdThermalReference, ∀ A B,
        A ∈ theFactorObject thirdThermalReference → IsSelfAdjoint A →
        B ∈ theFactorObject thirdThermalReference → IsSelfAdjoint B →
        F (adT h A) (adT h B) = F A B ∧ G (adT h A) (adT h B) = G A B) ∧
      (∀ A, A ∈ theFactorObject thirdThermalReference → IsSelfAdjoint A →
        (F A A = 0 ↔ A ∈ omegaCentralizer thirdThermalReference) ∧
        (G A A = 0 ↔ A ∈ omegaCentralizer thirdThermalReference)) ∧
      formGram F (sitePauliX thirdThermalReference 0) (sitePauliY thirdThermalReference 0) =
        !![1 / 2, 0; 0, 1 / 2] ∧
      formGram G (sitePauliX thirdThermalReference 0) (sitePauliY thirdThermalReference 0) =
        !![1 / 2, 0; 0, 1 / 2] ∧
      formArea F doubleFlipX doubleFlipY = 9 / 10 ∧
      formArea G doubleFlipX doubleFlipY = 1377 / 1250 ∧
      Function.Injective doubleFlipResponse := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_add_centralizer_left` (proof elided · prova elidida)

> Adding a self-adjoint stationary direction changes neither argument of the form.

```lean
theorem normalized_covariant_add_centralizer_left (epsilon : ℝ)
    (A B C : ReferenceOperator) (hC : C ∈ omegaCentralizer thirdThermalReference)
    (hCsa : IsSelfAdjoint C) :
    normalizedCovariantForm epsilon (A + C) B = normalizedCovariantForm epsilon A B := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_add_centralizer_right` (proof elided · prova elidida)

```lean
theorem normalized_covariant_add_centralizer_right (epsilon : ℝ)
    (A B C : ReferenceOperator) (hC : C ∈ omegaCentralizer thirdThermalReference)
    (hCsa : IsSelfAdjoint C) :
    normalizedCovariantForm epsilon A (B + C) = normalizedCovariantForm epsilon A B := …
```

**theorem** `ChatgptAudit.Covariant053.normalized_covariant_response_kernel` (proof elided · prova elidida)

> The radical is exactly the kernel of the already defined actual state response.

```lean
theorem normalized_covariant_response_kernel (epsilon : ℝ) (he : 0 ≤ epsilon)
    (A : ReferenceOperator) (hA : A ∈ theFactorObject thirdThermalReference)
    (hAsa : IsSelfAdjoint A) :
    normalizedCovariantForm epsilon A A = 0 ↔
      ∀ B : ReferenceOperator, B ∈ theFactorObject thirdThermalReference →
        IsSelfAdjoint B → realStateResponse thirdThermalReference A B = 0 := …
```

### `TGLExt.ExpectationAlgebra` · v331 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationAlgebra.lean)

**theorem** `ChatgptAudit.Expectation047.omega_state_star` (proof elided · prova elidida)

> The vector state takes adjoints to scalar conjugates.

```lean
theorem omega_state_star (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaState P (star A) = star (omegaState P A) := …
```

**theorem** `ChatgptAudit.Expectation047.omega_centralizer_star` (proof elided · prova elidida)

> The state centralizer is closed under adjoints.

```lean
theorem omega_centralizer_star (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ omegaCentralizer P) :
    star A ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_eq_of_ortho` (proof elided · prova elidida)

> Orthogonality determines a single image, without positing a second expectation.

```lean
theorem expectation_eq_of_ortho (P : SiteProfile) (I : ExpectationInput P)
    (A C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hC : C ∈ omegaCentralizer P)
    (h : ∀ B ∈ omegaCentralizer P, omegaState P (star B * (A-C)) = 0) :
    I.E A = C := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_zero` (proof elided · prova elidida)

```lean
theorem expectation_zero (P : SiteProfile) (I : ExpectationInput P) :
    I.E 0 = 0 := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_one` (proof elided · prova elidida)

```lean
theorem expectation_one (P : SiteProfile) (I : ExpectationInput P) :
    I.E 1 = 1 := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_add` (proof elided · prova elidida)

```lean
theorem expectation_add (P : SiteProfile) (I : ExpectationInput P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hB : B ∈ theFactorObject P) :
    I.E (A+B) = I.E A+I.E B := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_smul` (proof elided · prova elidida)

```lean
theorem expectation_smul (P : SiteProfile) (I : ExpectationInput P) (c : ℂ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    I.E (c • A) = c • I.E A := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_sub` (proof elided · prova elidida)

```lean
theorem expectation_sub (P : SiteProfile) (I : ExpectationInput P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hB : B ∈ theFactorObject P) :
    I.E (A-B) = I.E A-I.E B := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_preserves_omega` (proof elided · prova elidida)

```lean
theorem expectation_preserves_omega (P : SiteProfile) (I : ExpectationInput P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    omegaState P (I.E A) = omegaState P A := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_star` (proof elided · prova elidida)

> Adjoint preservation uses centralizer cyclicity and orthogonality.

```lean
theorem expectation_star (P : SiteProfile) (I : ExpectationInput P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    I.E (star A) = star (I.E A) := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_mul_left` (proof elided · prova elidida)

```lean
theorem expectation_mul_left (P : SiteProfile) (I : ExpectationInput P)
    (C A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hC : C ∈ omegaCentralizer P) (hA : A ∈ theFactorObject P) :
    I.E (C*A) = C*I.E A := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_mul_right` (proof elided · prova elidida)

```lean
theorem expectation_mul_right (P : SiteProfile) (I : ExpectationInput P)
    (A D : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hD : D ∈ omegaCentralizer P) :
    I.E (A*D) = I.E A*D := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_bimodular` (proof elided · prova elidida)

```lean
theorem expectation_bimodular (P : SiteProfile) (I : ExpectationInput P)
    (C A D : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hC : C ∈ omegaCentralizer P) (hA : A ∈ theFactorObject P)
    (hD : D ∈ omegaCentralizer P) :
    I.E (C*A*D) = C*I.E A*D := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_norm_le` (proof elided · prova elidida)

> Any contract inherits the constructed norm estimate by uniqueness on the factor.

```lean
theorem expectation_norm_le (P : SiteProfile) (I : ExpectationInput P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    ‖I.E A‖ ≤ ‖A‖ := …
```

**def** `ChatgptAudit.Expectation047.expectationLinearMap`

> The expectation is linear on the factor; no assertion concerns external inputs.

```lean
def expectationLinearMap (P : SiteProfile) (I : ExpectationInput P) :
    (theFactorObject P).toStarSubalgebra →ₗ[ℂ]
      (TowerHilbert P →L[ℂ] TowerHilbert P) where
  toFun := fun A => I.E A
  map_add' := fun A B => expectation_add P I A B A.property B.property
  map_smul' := fun c A => expectation_smul P I c A A.property
```

**theorem** `ChatgptAudit.Expectation047.expectation_linear_map_apply` (proof elided · prova elidida)

```lean
theorem expectation_linear_map_apply (P : SiteProfile) (I : ExpectationInput P)
    (A : (theFactorObject P).toStarSubalgebra) :
    expectationLinearMap P I A = I.E A := …
```

**def** `ChatgptAudit.Expectation047.expectationContinuousLinearMap`

> Continuity follows from the norm bound, which was derived rather than added to the contract.

```lean
def expectationContinuousLinearMap (P : SiteProfile) (I : ExpectationInput P) :
    (theFactorObject P).toStarSubalgebra →L[ℂ]
      (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  (expectationLinearMap P I).mkContinuous 1 (fun A => by
    change ‖I.E A‖ ≤ 1*‖(A : TowerHilbert P →L[ℂ] TowerHilbert P)‖
    simpa only [one_mul] using expectation_norm_le P I A A.property)
```

**theorem** `ChatgptAudit.Expectation047.expectation_continuous_linear_map_apply` (proof elided · prova elidida)

```lean
theorem expectation_continuous_linear_map_apply (P : SiteProfile) (I : ExpectationInput P)
    (A : (theFactorObject P).toStarSubalgebra) :
    expectationContinuousLinearMap P I A = I.E A := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_continuous_linear_map_norm_le_one` (proof elided · prova elidida)

```lean
theorem expectation_continuous_linear_map_norm_le_one (P : SiteProfile)
    (I : ExpectationInput P) :
    ‖expectationContinuousLinearMap P I‖ ≤ 1 := …
```

### `TGLExt.ExpectationBlockPositive` · v331 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationBlockPositive.lean)

**def** `ChatgptAudit.Expectation047.blockQuadratic`

> The quadratic form of a finite operator block on arbitrary Hilbert vectors.

```lean
def blockQuadratic (P : SiteProfile) (k : ℕ)
    (A : Matrix (Fin k) (Fin k) (TowerHilbert P →L[ℂ] TowerHilbert P))
    (v : Fin k → TowerHilbert P) : ℂ :=
  ∑ i, ∑ j, inner ℂ (v i) (A i j (v j))
```

**def** `ChatgptAudit.Expectation047.BlockPositive`

> Full block positivity; this is not entrywise positivity.

```lean
def BlockPositive (P : SiteProfile) (k : ℕ)
    (A : Matrix (Fin k) (Fin k) (TowerHilbert P →L[ℂ] TowerHilbert P)) : Prop :=
  (∀ i j, star (A i j) = A j i) ∧ ∀ v, 0 ≤ (blockQuadratic P k A v).re
```

**theorem** `ChatgptAudit.Expectation047.block_modular_quadratic` (proof elided · prova elidida)

```lean
theorem block_modular_quadratic (P : SiteProfile) (k : ℕ)
    (A : Matrix (Fin k) (Fin k) (TowerHilbert P →L[ℂ] TowerHilbert P))
    (t : ℝ) (v : Fin k → TowerHilbert P) :
    blockQuadratic P k (fun i j => modularConjugation P t (A i j)) v =
      blockQuadratic P k A (fun i => modularFlow P (-t) (v i)) := …
```

**theorem** `ChatgptAudit.Expectation047.block_period_average_quadratic` (proof elided · prova elidida)

> Finite sums and continuous real vector functionals commute with the actual averages.

```lean
theorem block_period_average_quadratic (P : SiteProfile) (k : ℕ)
    (A : Matrix (Fin k) (Fin k) (TowerHilbert P →L[ℂ] TowerHilbert P))
    (T : ℝ) (hT : 0 < T) (v : Fin k → TowerHilbert P) :
    (blockQuadratic P k (fun i j => periodAverage P T hT (A i j)) v).re =
      T⁻¹ * (∫ t in (0 : ℝ)..T,
        (blockQuadratic P k A (fun i => modularFlow P (-t) (v i))).re) := …
```

**theorem** `ChatgptAudit.Expectation047.block_period_average_nonnegative` (proof elided · prova elidida)

```lean
theorem block_period_average_nonnegative (P : SiteProfile) (k : ℕ)
    (A : Matrix (Fin k) (Fin k) (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hA : BlockPositive P k A) (T : ℝ) (hT : 0 < T)
    (v : Fin k → TowerHilbert P) :
    0 ≤ (blockQuadratic P k (fun i j => periodAverage P T hT (A i j)) v).re := …
```

**theorem** `ChatgptAudit.Expectation047.block_average_quadratic_tendsto` (proof elided · prova elidida)

> The block form converges because every entry converges strongly and the sums are finite.

```lean
theorem block_average_quadratic_tendsto (P : SiteProfile) (I : ExpectationInput P)
    (k : ℕ)
    (A : Matrix (Fin k) (Fin k) (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hmem : ∀ i j, A i j ∈ theFactorObject P) (v : Fin k → TowerHilbert P) :
    Tendsto
      (fun n : ℕ => (blockQuadratic P k
        (fun i j => periodAverage P ((n : ℝ) + 1) (by positivity) (A i j)) v).re)
      atTop (𝓝 (blockQuadratic P k (fun i j => I.E (A i j)) v).re) := …
```

**theorem** `ChatgptAudit.Expectation047.general_expectation_block_positive` (proof elided · prova elidida)

> Every finite amplification preserves the full Hilbert block form.

```lean
theorem general_expectation_block_positive (P : SiteProfile) (I : ExpectationInput P)
    (k : ℕ)
    (A : Matrix (Fin k) (Fin k) (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hmem : ∀ i j, A i j ∈ theFactorObject P) (hA : BlockPositive P k A) :
    BlockPositive P k (fun i j => I.E (A i j)) := …
```

**theorem** `ChatgptAudit.Expectation047.gram_block_quadratic` (proof elided · prova elidida)

> Gram blocks are nonvacuous examples of the full condition.

```lean
theorem gram_block_quadratic (P : SiteProfile) (k : ℕ)
    (B : Fin k → TowerHilbert P →L[ℂ] TowerHilbert P)
    (v : Fin k → TowerHilbert P) :
    blockQuadratic P k (fun i j => star (B i) * B j) v =
      inner ℂ (∑ i, B i (v i)) (∑ j, B j (v j)) := …
```

**theorem** `ChatgptAudit.Expectation047.gram_block_positive` (proof elided · prova elidida)

```lean
theorem gram_block_positive (P : SiteProfile) (k : ℕ)
    (B : Fin k → TowerHilbert P →L[ℂ] TowerHilbert P) :
    BlockPositive P k (fun i j => star (B i) * B j) := …
```

### `TGLExt.ExpectationContinuity` · v331 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationContinuity.lean)

**theorem** `ChatgptAudit.Expectation047.expectation_gns_norm_le` (proof elided · prova elidida)

> The constructed averages yield the GNS norm bound; uniqueness transfers it to every contract.

```lean
theorem expectation_gns_norm_le (P : SiteProfile) (I : ExpectationInput P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    ‖I.E A (hOmega P)‖ ≤ ‖A (hOmega P)‖ := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_gns_dist_le` (proof elided · prova elidida)

> The GNS metric contracts on pairs of factor elements.

```lean
theorem expectation_gns_dist_le (P : SiteProfile) (I : ExpectationInput P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hB : B ∈ theFactorObject P) :
    dist (I.E A (hOmega P)) (I.E B (hOmega P)) ≤
      dist (A (hOmega P)) (B (hOmega P)) := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_omega_tendsto` (proof elided · prova elidida)

> Convergence in the GNS metric is preserved for an arbitrary index filter.

```lean
theorem expectation_omega_tendsto (P : SiteProfile) (I : ExpectationInput P)
    {ι : Type*} (l : Filter ι)
    (A : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : ∀ i, A i ∈ theFactorObject P) (hB : B ∈ theFactorObject P)
    (hlim : Tendsto (fun i => A i (hOmega P)) l (𝓝 (B (hOmega P)))) :
    Tendsto (fun i => I.E (A i) (hOmega P)) l (𝓝 (I.E B (hOmega P))) := …
```

**theorem** `ChatgptAudit.Expectation047.bounded_local_tendsto` (proof elided · prova elidida)

> Uniformly bounded operators converging on the dense local space converge on every vector.

```lean
theorem bounded_local_tendsto (P : SiteProfile) {ι : Type*} (l : Filter ι)
    (C : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (bound : ℝ) (hbound : 0 ≤ bound) (hnorm : ∀ i, ‖C i‖ ≤ bound)
    (hlocal : ∀ w : TowerPre P,
      Tendsto (fun i => C i (w : TowerHilbert P)) l (𝓝 (B (w : TowerHilbert P))))
    (v : TowerHilbert P) :
    Tendsto (fun i => C i v) l (𝓝 (B v)) := …
```

**theorem** `ChatgptAudit.Expectation047.bounded_omega_tendsto` (proof elided · prova elidida)

> The right local orbit turns bounded convergence on Ω into strong convergence for any filter.

```lean
theorem bounded_omega_tendsto (P : SiteProfile) {ι : Type*} (l : Filter ι)
    (C : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (bound : ℝ) (hbound : 0 ≤ bound)
    (hmem : ∀ i, C i ∈ theFactorObject P) (hB : B ∈ theFactorObject P)
    (hnorm : ∀ i, ‖C i‖ ≤ bound)
    (hlim : Tendsto (fun i => C i (hOmega P)) l (𝓝 (B (hOmega P)))) :
    ∀ v, Tendsto (fun i => C i v) l (𝓝 (B v)) := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_strong_tendsto_of_omega` (proof elided · prova elidida)

> Every expectation contract preserves bounded strong convergence, with arbitrary net indices.

```lean
theorem expectation_strong_tendsto_of_omega (P : SiteProfile) (I : ExpectationInput P)
    {ι : Type*} (l : Filter ι)
    (A : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : ∀ i, A i ∈ theFactorObject P) (hB : B ∈ theFactorObject P)
    (bound : ℝ) (hbound : 0 ≤ bound) (hnorm : ∀ i, ‖A i‖ ≤ bound)
    (hlim : Tendsto (fun i => A i (hOmega P)) l (𝓝 (B (hOmega P)))) :
    ∀ v, Tendsto (fun i => I.E (A i) v) l (𝓝 (I.E B v)) := …
```

### `TGLExt.ExpectationNormality` · v331 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExpectationNormality.lean)

**theorem** `ChatgptAudit.Expectation047.strong_net_limit_commutes` (proof elided · prova elidida)

> A fixed commutation relation survives a strong limit along any nontrivial filter.

```lean
theorem strong_net_limit_commutes (P : SiteProfile)
    {ι : Type*} (l : Filter ι) [l.NeBot]
    (A : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (B Y : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hlim : ∀ v, Tendsto (fun i => A i v) l (𝓝 (B v)))
    (hcomm : ∀ i, Y * A i = A i * Y) :
    Y * B = B * Y := …
```

**theorem** `ChatgptAudit.Expectation047.factor_mem_of_net_strong_limit` (proof elided · prova elidida)

> The bicommutant defining M is strongly closed for arbitrary nets.

```lean
theorem factor_mem_of_net_strong_limit (P : SiteProfile)
    {ι : Type*} (l : Filter ι) [l.NeBot]
    (A : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : ∀ i, A i ∈ theFactorObject P)
    (hlim : ∀ v, Tendsto (fun i => A i v) l (𝓝 (B v))) :
    B ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_order_preserving` (proof elided · prova elidida)

> Linearity and positivity imply monotonicity on the actual factor domain.

```lean
theorem expectation_order_preserving (P : SiteProfile) (I : ExpectationInput P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hB : B ∈ theFactorObject P) (hAB : A ≤ B) :
    I.E A ≤ I.E B := …
```

**theorem** `ChatgptAudit.Expectation047.factor_monotone_supremum_and_expectation` (proof elided · prova elidida)

> The supremum is constructed in M, and E preserves it for every bounded positive directed net.

```lean
theorem factor_monotone_supremum_and_expectation (P : SiteProfile) (I : ExpectationInput P)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : ∀ i, A i ∈ theFactorObject P)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A)
    (C : ℝ) (hC : 0 ≤ C) (hbound : ∀ i, ‖A i‖ ≤ C) :
    ∃ B : TowerHilbert P →L[ℂ] TowerHilbert P,
      B ∈ theFactorObject P ∧ 0 ≤ B ∧ ‖B‖ ≤ C ∧
      IsLUB (Set.range A) B ∧
      IsLUB (Set.range (fun i => I.E (A i))) (I.E B) ∧
      (∀ v, Tendsto (fun i => A i v) atTop (𝓝 (B v))) ∧
      (∀ v, Tendsto (fun i => I.E (A i) v) atTop (𝓝 (I.E B v))) := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_preserves_order_bounded_nets` (proof elided · prova elidida)

> An order bound suffices: positivity converts it into a uniform norm bound.

```lean
theorem expectation_preserves_order_bounded_nets (P : SiteProfile) (I : ExpectationInput P)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : ∀ i, A i ∈ theFactorObject P)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A)
    (D : TowerHilbert P →L[ℂ] TowerHilbert P) (hbound : ∀ i, A i ≤ D) :
    ∃ B : TowerHilbert P →L[ℂ] TowerHilbert P,
      B ∈ theFactorObject P ∧ IsLUB (Set.range A) B ∧
      IsLUB (Set.range (fun i => I.E (A i))) (I.E B) := …
```

**theorem** `ChatgptAudit.Expectation047.general_expectation_normal_order` (proof elided · prova elidida)

> Normality in the order sense: every positive increasing directed supremum is preserved.

```lean
theorem general_expectation_normal_order (P : SiteProfile) (I : ExpectationInput P)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : ∀ i, A i ∈ theFactorObject P)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (hB : IsLUB (Set.range A) B) :
    B ∈ theFactorObject P ∧ IsLUB (Set.range (fun i => I.E (A i))) (I.E B) := …
```

**theorem** `ChatgptAudit.Expectation047.aperiodic_expectation_normal_order` (proof elided · prova elidida)

> The aperiodic expectation constructed in046 is normal in this full directed-order sense.

```lean
theorem aperiodic_expectation_normal_order (P : SiteProfile)
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : ∀ i, A i ∈ theFactorObject P)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (hB : IsLUB (Set.range A) B) :
    B ∈ theFactorObject P ∧
      IsLUB (Set.range (fun i => aperiodicExpectation P (A i))) (aperiodicExpectation P B) := …
```

### `TGLExt.FaithfulGeometricLocalization` · v331 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FaithfulGeometricLocalization.lean)

**theorem** `ChatgptAudit.Geometry048.faithful_covariance_period_return` (proof elided · prova elidida)

> Faithfulness transfers an algebraic period to the labels of a covariant family.

```lean
theorem faithful_covariance_period_return {R X : Type*}
    (localize : R → X) (hfaith : Function.Injective localize)
    (Phi : ℝ → R → R) (sigma : ℝ → X → X) (T : ℝ)
    (hperiod : ∀ x, sigma T x = x)
    (hcov : ∀ s r, localize (Phi s r) = sigma s (localize r)) :
    ∀ r, Phi T r = r := …
```

**theorem** `ChatgptAudit.Geometry048.modular_period_conjugation_eq` (proof elided · prova elidida)

> A period of the modular unitary is a period on all bounded operators.

```lean
theorem modular_period_conjugation_eq (P : SiteProfile) (T : ℝ)
    (hperiod : modularFlow P T = id)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    modularConjugation P T A = A := …
```

**theorem** `ChatgptAudit.Geometry048.modular_period_image_eq` (proof elided · prova elidida)

> At a modular period, the image of every set of operators is unchanged.

```lean
theorem modular_period_image_eq (P : SiteProfile) (T : ℝ)
    (hperiod : modularFlow P T = id)
    (C : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) :
    (modularConjugation P T) '' C = C := …
```

**theorem** `ChatgptAudit.Geometry048.modular_period_geometric_return` (proof elided · prova elidida)

> This conclusion needs faithfulness of the region family, not merely isotony.

```lean
theorem modular_period_geometric_return {R : Type*} (P : SiteProfile)
    (localize : R → Set (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hfaith : Function.Injective localize) (Phi : ℝ → R → R)
    (T : ℝ) (hperiod : modularFlow P T = id)
    (hcov : ∀ s r, (modularConjugation P s) '' localize r = localize (Phi s r)) :
    ∀ r, Phi T r = r := …
```

**theorem** `ChatgptAudit.Geometry048.modular_period_dilation_return` (proof elided · prova elidida)

> A global dilation-covariant family must identify these two labels at a period.

```lean
theorem modular_period_dilation_return (P : SiteProfile) (T : ℝ)
    (hperiod : modularFlow P T = id)
    (A : ℝ → Set (TowerHilbert P →L[ℂ] TowerHilbert P)) (rate : ℝ)
    (hcov : ∀ s r, (modularConjugation P s) '' A r =
      A (Real.exp (-rate * s) * r)) (r : ℝ) :
    A (Real.exp (-rate * T) * r) = A r := …
```

**theorem** `ChatgptAudit.Geometry048.modular_period_dilation_obstruction` (proof elided · prova elidida)

> Separation of just one pair of labels suffices; no injective net is postulated.

```lean
theorem modular_period_dilation_obstruction (P : SiteProfile) (T : ℝ)
    (hperiod : modularFlow P T = id)
    (A : ℝ → Set (TowerHilbert P →L[ℂ] TowerHilbert P)) (rate : ℝ)
    (hseparates : A (Real.exp (-rate * T)) ≠ A 1) :
    ¬ (∀ s r, (modularConjugation P s) '' A r =
      A (Real.exp (-rate * s) * r)) := …
```

**theorem** `ChatgptAudit.Geometry048.dilation_factor_ne_one` (proof elided · prova elidida)

```lean
theorem dilation_factor_ne_one (rate T : ℝ) (hrate : rate ≠ 0) (hT : T ≠ 0) :
    Real.exp (-rate * T) ≠ 1 := …
```

**theorem** `ChatgptAudit.Geometry048.faithful_modular_dilation_localization_impossible` (proof elided · prova elidida)

> A periodic modular flow cannot globally dilate a faithful family nontrivially.

```lean
theorem faithful_modular_dilation_localization_impossible (P : SiteProfile)
    (T : ℝ) (hT : 0 < T) (hperiod : modularFlow P T = id)
    (A : ℝ → Set (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hfaith : Function.Injective A) (rate : ℝ) (hrate : rate ≠ 0) :
    ¬ (∀ s r, (modularConjugation P s) '' A r =
      A (Real.exp (-rate * s) * r)) := …
```

**theorem** `ChatgptAudit.Geometry048.central_null_curve_injective` (proof elided · prova elidida)

> The actual central null curve has an inverse coordinate on its image.

```lean
theorem central_null_curve_injective : Function.Injective centralNullCurve := …
```

**theorem** `ChatgptAudit.Geometry048.central_boost_no_return` (proof elided · prova elidida)

> The geometric flow044 really fails to return at a nonzero central point.

```lean
theorem central_boost_no_return (rate T r : ℝ)
    (hrate : rate ≠ 0) (hT : T ≠ 0) (hr : r ≠ 0) :
    boostFlow rate T (centralNullCurve r) ≠ centralNullCurve r := …
```

**theorem** `ChatgptAudit.Geometry048.central_boost_covariance_to_dilation` (proof elided · prova elidida)

> Restricting the actual boost-covariant family to the ray gives the exact dilation.

```lean
theorem central_boost_covariance_to_dilation (P : SiteProfile)
    (localize : Coordinate4 → Set (TowerHilbert P →L[ℂ] TowerHilbert P))
    (rate : ℝ)
    (hcov : ∀ s x, (modularConjugation P s) '' localize x =
      localize (boostFlow rate s x)) :
    ∀ s r, (modularConjugation P s) '' localize (centralNullCurve r) =
      localize (centralNullCurve (Real.exp (-rate * s) * r)) := …
```

**theorem** `ChatgptAudit.Geometry048.faithful_central_boost_localization_impossible` (proof elided · prova elidida)

> Only faithfulness along the central ray is required, rather than across the chart.

```lean
theorem faithful_central_boost_localization_impossible (P : SiteProfile)
    (T : ℝ) (hT : 0 < T) (hperiod : modularFlow P T = id)
    (localize : Coordinate4 → Set (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hfaith : Function.Injective (fun r : ℝ => localize (centralNullCurve r)))
    (rate : ℝ) (hrate : rate ≠ 0) :
    ¬ (∀ s x, (modularConjugation P s) '' localize x =
      localize (boostFlow rate s x)) := …
```

**def** `ChatgptAudit.Geometry048.thirdModularPeriod`

> The previously constructed period of the nontracial reference profile.

```lean
def thirdModularPeriod : ℝ :=
  2 * Real.pi / |Real.log (1 / 3 : ℝ) - Real.log (1 - (1 / 3 : ℝ))|
```

**theorem** `ChatgptAudit.Geometry048.third_modular_period_positive` (proof elided · prova elidida)

```lean
theorem third_modular_period_positive : 0 < thirdModularPeriod := …
```

**theorem** `ChatgptAudit.Geometry048.third_modular_flow_period` (proof elided · prova elidida)

```lean
theorem third_modular_flow_period :
    modularFlow thirdThermalReference thirdModularPeriod = id := …
```

**theorem** `ChatgptAudit.Geometry048.third_faithful_dilation_localization_impossible` (proof elided · prova elidida)

```lean
theorem third_faithful_dilation_localization_impossible
    (A : ℝ → Set (TowerHilbert thirdThermalReference →L[ℂ]
      TowerHilbert thirdThermalReference))
    (hfaith : Function.Injective A) (rate : ℝ) (hrate : rate ≠ 0) :
    ¬ (∀ s r, (modularConjugation thirdThermalReference s) '' A r =
      A (Real.exp (-rate * s) * r)) := …
```

**theorem** `ChatgptAudit.Geometry048.third_faithful_central_boost_localization_impossible` (proof elided · prova elidida)

```lean
theorem third_faithful_central_boost_localization_impossible
    (localize : Coordinate4 → Set (TowerHilbert thirdThermalReference →L[ℂ]
      TowerHilbert thirdThermalReference))
    (hfaith : Function.Injective (fun r : ℝ => localize (centralNullCurve r)))
    (rate : ℝ) (hrate : rate ≠ 0) :
    ¬ (∀ s x, (modularConjugation thirdThermalReference s) '' localize x =
      localize (boostFlow rate s x)) := …
```

**theorem** `ChatgptAudit.Geometry048.constant_factor_localization_covariant` (proof elided · prova elidida)

> A constant family equal to the actual factor is covariant: faithfulness matters.

```lean
theorem constant_factor_localization_covariant (P : SiteProfile) (s : ℝ) :
    (modularConjugation P s) '' (theFactorObject P :
      Set (TowerHilbert P →L[ℂ] TowerHilbert P)) = theFactorObject P := …
```

**theorem** `ChatgptAudit.Geometry048.constant_factor_localization_not_injective` (proof elided · prova elidida)

```lean
theorem constant_factor_localization_not_injective (P : SiteProfile) :
    ¬ Function.Injective (fun _ : ℝ => (theFactorObject P :
      Set (TowerHilbert P →L[ℂ] TowerHilbert P))) := …
```

### `TGLExt.GeneralExpectationCP` · v331 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralExpectationCP.lean)

**instance** `ChatgptAudit.Expectation047.factor_subalgebra_closed`

> Norm closure supplies the actual C-star structure on the factor subtype.

```lean
instance factor_subalgebra_closed (P : SiteProfile) :
    IsClosed ((theFactorObject P).toStarSubalgebra :
      Set (TowerHilbert P →L[ℂ] TowerHilbert P)) :=
  ChatgptAudit.Cocycle030.factor_norm_closed P
```

**theorem** `ChatgptAudit.Expectation047.factor_positive_sqrt_mem` (proof elided · prova elidida)

> The ambient positive square root remains in the norm-closed factor.

```lean
theorem factor_positive_sqrt_mem (P : SiteProfile)
    (A : (theFactorObject P).toStarSubalgebra) (hA : 0 ≤ A) :
    CFC.sqrt (A : TowerHilbert P →L[ℂ] TowerHilbert P) ∈
      (theFactorObject P).toStarSubalgebra := …
```

**theorem** `ChatgptAudit.Expectation047.factor_nonnegative_iff_star_square` (proof elided · prova elidida)

> The inherited operator order is exactly the star-square order on the factor.

```lean
theorem factor_nonnegative_iff_star_square (P : SiteProfile)
    (A : (theFactorObject P).toStarSubalgebra) :
    0 ≤ A ↔ ∃ B : (theFactorObject P).toStarSubalgebra, A = star B * B := …
```

**instance** `ChatgptAudit.Expectation047.factor_subalgebra_star_ordered`

> This instance keeps the subtype order inherited from bounded operators.

```lean
instance factor_subalgebra_star_ordered (P : SiteProfile) :
    StarOrderedRing (theFactorObject P).toStarSubalgebra :=
  StarOrderedRing.of_nonneg_iff'
    (fun {x y} h z => by
      change (z : TowerHilbert P →L[ℂ] TowerHilbert P) +
          (x : TowerHilbert P →L[ℂ] TowerHilbert P) ≤
        (z : TowerHilbert P →L[ℂ] TowerHilbert P) +
          (y : TowerHilbert P →L[ℂ] TowerHilbert P)
      have hxy : (x : TowerHilbert P →L[ℂ] TowerHilbert P) ≤
          (y : TowerHilbert P →L[ℂ] TowerHilbert P) := h
      simpa only [add_comm] using
        add_le_add_left hxy (z : TowerHilbert P →L[ℂ] TowerHilbert P))
    (factor_nonnegative_iff_star_square P)
```

**theorem** `ChatgptAudit.Expectation047.expectation_cstarMatrix_nonnegative` (proof elided · prova elidida)

> Genuine C-star matrix positivity follows from the represented block form.

```lean
theorem expectation_cstarMatrix_nonnegative (P : SiteProfile) (I : ExpectationInput P)
    (k : ℕ)
    (M : CStarMatrix (Fin k) (Fin k) (theFactorObject P).toStarSubalgebra)
    (hM : 0 ≤ M) :
    0 ≤ M.map (expectationLinearMap P I) := …
```

**def** `ChatgptAudit.Expectation047.generalExpectationCompletelyPositiveMap`

> The constructed expectation, restricted to its actual algebra, as a genuine CP map.

```lean
def generalExpectationCompletelyPositiveMap (P : SiteProfile) (I : ExpectationInput P) :
    CompletelyPositiveMap (theFactorObject P).toStarSubalgebra
      (TowerHilbert P →L[ℂ] TowerHilbert P) where
  toLinearMap := expectationLinearMap P I
  map_cstarMatrix_nonneg' := expectation_cstarMatrix_nonnegative P I
```

**theorem** `ChatgptAudit.Expectation047.general_expectation_cp_apply` (proof elided · prova elidida)

```lean
theorem general_expectation_cp_apply (P : SiteProfile) (I : ExpectationInput P)
    (A : (theFactorObject P).toStarSubalgebra) :
    generalExpectationCompletelyPositiveMap P I A = I.E A := …
```

**theorem** `ChatgptAudit.Expectation047.general_expectation_cp_toLinearMap` (proof elided · prova elidida)

```lean
theorem general_expectation_cp_toLinearMap (P : SiteProfile) (I : ExpectationInput P) :
    (generalExpectationCompletelyPositiveMap P I).toLinearMap =
      expectationLinearMap P I := …
```

### `TGLExt.GeneralExpectationPositive` · v331 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralExpectationPositive.lean)

**theorem** `ChatgptAudit.Expectation047.modular_conjugation_inner` (proof elided · prova elidida)

> Simultaneous modular transport of both test vectors is the actual conjugation form.

```lean
theorem modular_conjugation_inner (P : SiteProfile) (t : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (v w : TowerHilbert P) :
    inner ℂ v (modularConjugation P t A w) =
      inner ℂ (modularFlow P (-t) v) (A (modularFlow P (-t) w)) := …
```

**theorem** `ChatgptAudit.Expectation047.modular_conjugation_inner_continuous` (proof elided · prova elidida)

```lean
theorem modular_conjugation_inner_continuous (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (v w : TowerHilbert P) :
    Continuous (fun t : ℝ => inner ℂ v (modularConjugation P t A w)) := …
```

**theorem** `ChatgptAudit.Expectation047.period_average_inner` (proof elided · prova elidida)

> The continuous vector functional commutes with the finite-time average.

```lean
theorem period_average_inner (P : SiteProfile) (T : ℝ) (hT : 0 < T)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (v w : TowerHilbert P) :
    inner ℂ v (periodAverage P T hT A w) =
      T⁻¹ • (∫ t in (0 : ℝ)..T, inner ℂ v (modularConjugation P t A w)) := …
```

**theorem** `ChatgptAudit.Expectation047.period_average_re_inner` (proof elided · prova elidida)

```lean
theorem period_average_re_inner (P : SiteProfile) (T : ℝ) (hT : 0 < T)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (v w : TowerHilbert P) :
    (inner ℂ v (periodAverage P T hT A w)).re =
      T⁻¹ * (∫ t in (0 : ℝ)..T, (inner ℂ v (modularConjugation P t A w)).re) := …
```

**theorem** `ChatgptAudit.Expectation047.period_average_re_inner_nonneg` (proof elided · prova elidida)

> Positive input gives a nonnegative real diagonal form for every interval length T>0.

```lean
theorem period_average_re_inner_nonneg (P : SiteProfile) (T : ℝ) (hT : 0 < T)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A.IsPositive)
    (v : TowerHilbert P) :
    0 ≤ (inner ℂ v (periodAverage P T hT A v)).re := …
```

**theorem** `ChatgptAudit.Expectation047.expectation_re_inner_nonneg` (proof elided · prova elidida)

> Nonnegativity passes through the strong limit; any contract agrees with the constructed one.

```lean
theorem expectation_re_inner_nonneg (P : SiteProfile) (I : ExpectationInput P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : A ∈ theFactorObject P) (hA : A.IsPositive) (v : TowerHilbert P) :
    0 ≤ (inner ℂ v (I.E A v)).re := …
```

**theorem** `ChatgptAudit.Expectation047.general_expectation_isPositive` (proof elided · prova elidida)

> Positivity on the factor is proved from averages and adjoint preservation.

```lean
theorem general_expectation_isPositive (P : SiteProfile) (I : ExpectationInput P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : A ∈ theFactorObject P) (hA : A.IsPositive) :
    (I.E A).IsPositive := …
```

**theorem** `ChatgptAudit.Expectation047.general_expectation_nonnegative` (proof elided · prova elidida)

> The order-theoretic form of positivity, restricted to the actual factor.

```lean
theorem general_expectation_nonnegative (P : SiteProfile) (I : ExpectationInput P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : A ∈ theFactorObject P) (hA : 0 ≤ A) :
    0 ≤ I.E A := …
```

### `TGLExt.GenericAntilinearAdjoint` · v331 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GenericAntilinearAdjoint.lean)

**theorem** `ChatgptAudit.Continuous050.antiunitary_inner_conj` (proof elided · prova elidida)

> The inner product identity follows from semilinearity and the norm, by polarization.

```lean
theorem antiunitary_inner_conj (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (x y : H) :
    inner ℂ (J x) (J y) = star (inner ℂ x y) := …
```

**theorem** `ChatgptAudit.Continuous050.antiunitary_pairing_flip` (proof elided · prova elidida)

```lean
theorem antiunitary_pairing_flip (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hJ : Function.Involutive J) (x y : H) :
    inner ℂ (J x) y = inner ℂ (J y) x := …
```

**def** `ChatgptAudit.Continuous050.genericTomita`

> The antilinear partial map S=JT has exactly the domain of T.

```lean
def genericTomita (T : H →ₗ.[ℂ] H) (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) :
    H →ₛₗ.[starRingEnd ℂ] H where
  domain := T.domain
  toFun := J.toLinearEquiv.toLinearMap.comp T.toFun
```

**theorem** `ChatgptAudit.Continuous050.generic_tomita_apply` (proof elided · prova elidida)

```lean
theorem generic_tomita_apply (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (x : T.domain) :
    genericTomita T J x = J (T x) := …
```

**def** `ChatgptAudit.Continuous050.genericAdjointDomain`

> The candidate domain is later proved to equal the full adjoint domain.

```lean
def genericAdjointDomain (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) : Submodule ℂ H :=
  T.domain.comap J.toLinearEquiv.toLinearMap
```

**def** `ChatgptAudit.Continuous050.genericAdjointInput`

```lean
def genericAdjointInput (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) :
    genericAdjointDomain T J →ₛₗ[starRingEnd ℂ] T.domain :=
  ((J.toLinearEquiv.toLinearMap.domRestrict (genericAdjointDomain T J)).codRestrict
    T.domain (fun y => y.property))
```

**theorem** `ChatgptAudit.Continuous050.generic_adjoint_input_coe` (proof elided · prova elidida)

```lean
theorem generic_adjoint_input_coe (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (y : genericAdjointDomain T J) :
    (genericAdjointInput T J y : H) = J (y : H) := …
```

**def** `ChatgptAudit.Continuous050.genericTomitaAdjoint`

> This partial map is identified as the maximal antilinear adjoint when T is self-adjoint.

```lean
def genericTomitaAdjoint (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) : H →ₛₗ.[starRingEnd ℂ] H where
  domain := genericAdjointDomain T J
  toFun := T.toFun.comp (genericAdjointInput T J)
```

**theorem** `ChatgptAudit.Continuous050.generic_tomita_adjoint_apply` (proof elided · prova elidida)

```lean
theorem generic_tomita_adjoint_apply (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (y : genericAdjointDomain T J) :
    genericTomitaAdjoint T J y = T (genericAdjointInput T J y) := …
```

**theorem** `ChatgptAudit.Continuous050.generic_pairing_with_J` (proof elided · prova elidida)

```lean
theorem generic_pairing_with_J (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J)
    (x : T.domain) (y : H) :
    inner ℂ (genericTomita T J x) y = inner ℂ (J y) (T x) := …
```

**theorem** `ChatgptAudit.Continuous050.generic_adjoint_pairing` (proof elided · prova elidida)

> Adjoint convention: the representative lies in the first inner-product argument.

```lean
theorem generic_adjoint_pairing [CompleteSpace H] (T : H →ₗ.[ℂ] H)
    (hT : IsSelfAdjoint T) (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hJ : Function.Involutive J) (x : T.domain) (y : genericAdjointDomain T J) :
    inner ℂ (genericTomita T J x) (y : H) =
      inner ℂ (genericTomitaAdjoint T J y) (x : H) := …
```

**theorem** `ChatgptAudit.Continuous050.generic_adjoint_maximal` (proof elided · prova elidida)

> Maximality uses the actual Mathlib adjoint, not only the formal pairing identity.

```lean
theorem generic_adjoint_maximal [CompleteSpace H] (T : H →ₗ.[ℂ] H)
    (hT : IsSelfAdjoint T) (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hJ : Function.Involutive J) {y z : H}
    (h : ∀ x : T.domain,
      inner ℂ (genericTomita T J x) y = inner ℂ z (x : H)) :
    ∃ hy : y ∈ genericAdjointDomain T J, genericTomitaAdjoint T J ⟨y, hy⟩ = z := …
```

**theorem** `ChatgptAudit.Continuous050.generic_adjoint_domain_iff` (proof elided · prova elidida)

```lean
theorem generic_adjoint_domain_iff [CompleteSpace H] (T : H →ₗ.[ℂ] H)
    (hT : IsSelfAdjoint T) (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hJ : Function.Involutive J) (y : H) :
    y ∈ genericAdjointDomain T J ↔ ∃ z : H, ∀ x : T.domain,
      inner ℂ (genericTomita T J x) y = inner ℂ z (x : H) := …
```

**theorem** `ChatgptAudit.Continuous050.generic_composition_domain` (proof elided · prova elidida)

> The composition domain is paid explicitly; no invariance of all of D(T) is assumed.

```lean
theorem generic_composition_domain (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J) (x : T.domain) :
    genericTomita T J x ∈ genericAdjointDomain T J ↔ T x ∈ T.domain := …
```

**theorem** `ChatgptAudit.Continuous050.generic_adjoint_comp` (proof elided · prova elidida)

```lean
theorem generic_adjoint_comp (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J)
    (x : T.domain) (hx : T x ∈ T.domain) :
    genericTomitaAdjoint T J
      ⟨genericTomita T J x, (generic_composition_domain T J hJ x).mpr hx⟩ =
      T ⟨T x, hx⟩ := …
```

