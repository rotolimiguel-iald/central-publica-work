<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 36 of 138 · parte 36 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_035.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_037.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.RelativeFilterInverse` · v330 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeFilterInverse.lean)

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : IsScalarTower ℚ ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**def** `ChatgptAudit.Relative031.inverseLikelihoodFilter`

```lean
def inverseLikelihoodFilter (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  NormedSpace.exp ((-1/2 : ℂ) • likelihoodGenerator b t)
```

**theorem** `ChatgptAudit.Relative031.filter_mul_inverse` (proof elided · prova elidida)

```lean
theorem filter_mul_inverse (b : SummableAmplitude) (t : ℝ) :
    likelihoodFilter b t*inverseLikelihoodFilter b t=1 := …
```

**theorem** `ChatgptAudit.Relative031.inverse_mul_filter` (proof elided · prova elidida)

```lean
theorem inverse_mul_filter (b : SummableAmplitude) (t : ℝ) :
    inverseLikelihoodFilter b t*likelihoodFilter b t=1 := …
```

**theorem** `ChatgptAudit.Relative031.inverse_filter_selfadjoint` (proof elided · prova elidida)

```lean
theorem inverse_filter_selfadjoint (b : SummableAmplitude) (t : ℝ) :
    IsSelfAdjoint (inverseLikelihoodFilter b t) := …
```

**theorem** `ChatgptAudit.Relative031.inverse_filter_mem_factor` (proof elided · prova elidida)

```lean
theorem inverse_filter_mem_factor (b : SummableAmplitude) (t : ℝ) :
    inverseLikelihoodFilter b t∈theFactorObject thirdThermalReference := …
```

**def** `ChatgptAudit.Relative031.likelihoodFilterEquiv`

```lean
def likelihoodFilterEquiv (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert thirdThermalReference ≃L[ℂ] TowerHilbert thirdThermalReference where
  toLinearEquiv :=
    { toFun := likelihoodFilter b t
      invFun := inverseLikelihoodFilter b t
      map_add' := (likelihoodFilter b t).map_add
      map_smul' := (likelihoodFilter b t).map_smul
      left_inv := by
        intro x
        change (inverseLikelihoodFilter b t*likelihoodFilter b t) x=x
        rw [inverse_mul_filter]
        rfl
      right_inv := by
        intro x
        change (likelihoodFilter b t*inverseLikelihoodFilter b t) x=x
        rw [filter_mul_inverse]
        rfl }
  continuous_toFun := (likelihoodFilter b t).continuous
  continuous_invFun := (inverseLikelihoodFilter b t).continuous
```

**theorem** `ChatgptAudit.Relative031.filter_equiv_apply` (proof elided · prova elidida)

```lean
theorem filter_equiv_apply (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference) :
    likelihoodFilterEquiv b t x=likelihoodFilter b t x := …
```

**theorem** `ChatgptAudit.Relative031.inverse_filter_equiv_apply` (proof elided · prova elidida)

```lean
theorem inverse_filter_equiv_apply (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference) :
    (likelihoodFilterEquiv b t).symm x=inverseLikelihoodFilter b t x := …
```

**theorem** `ChatgptAudit.Relative031.inverse_filter_vector` (proof elided · prova elidida)

```lean
theorem inverse_filter_vector (b : SummableAmplitude) (t : ℝ) :
    inverseLikelihoodFilter b t (amplitudeVector b t)=hOmega thirdThermalReference := …
```

### `TGLExt.RelativeModularOperator` · v330 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeModularOperator.lean)

**def** `ChatgptAudit.Relative031.relativeTomitaLift`

```lean
def relativeTomitaLift (b : SummableAmplitude) (t : ℝ)
    (x : closedTomitaDomain thirdThermalReference) : relativeTomitaDomain b t :=
  boundedCongruenceLift (likelihoodFilterEquiv b t) (closedModulatorCandidate thirdThermalReference) x
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_input_lift` (proof elided · prova elidida)

```lean
theorem relative_tomita_input_lift (b : SummableAmplitude) (t : ℝ)
    (x : closedTomitaDomain thirdThermalReference) :
    relativeTomitaInput b t (relativeTomitaLift b t x)=x := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_lift_apply` (proof elided · prova elidida)

```lean
theorem relative_tomita_lift_apply (b : SummableAmplitude) (t : ℝ)
    (x : closedTomitaDomain thirdThermalReference) :
    relativeTomita b t (relativeTomitaLift b t x)=closedTomita thirdThermalReference x := …
```

**def** `ChatgptAudit.Relative031.relativeTomitaAdjoint`

```lean
def relativeTomitaAdjoint (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert thirdThermalReference →ₛₗ.[starRingEnd ℂ] TowerHilbert thirdThermalReference where
  domain := tomitaAdjointDomain thirdThermalReference
  toFun := (likelihoodFilter b t).toLinearMap.comp (closedTomitaAdjoint thirdThermalReference).toFun
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_adjoint_apply` (proof elided · prova elidida)

```lean
theorem relative_tomita_adjoint_apply (b : SummableAmplitude) (t : ℝ)
    (y : tomitaAdjointDomain thirdThermalReference) :
    relativeTomitaAdjoint b t y=likelihoodFilter b t (closedTomitaAdjoint thirdThermalReference y) := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_adjoint_pairing` (proof elided · prova elidida)

```lean
theorem relative_tomita_adjoint_pairing (b : SummableAmplitude) (t : ℝ)
    (x : relativeTomitaDomain b t) (y : tomitaAdjointDomain thirdThermalReference) :
    inner ℂ (relativeTomita b t x) (y : TowerHilbert thirdThermalReference)=
      inner ℂ (relativeTomitaAdjoint b t y) (x : TowerHilbert thirdThermalReference) := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_adjoint_maximal` (proof elided · prova elidida)

```lean
theorem relative_tomita_adjoint_maximal (b : SummableAmplitude) (t : ℝ)
    {y w : TowerHilbert thirdThermalReference}
    (h : ∀ x : relativeTomitaDomain b t,
      inner ℂ (relativeTomita b t x) y=inner ℂ w (x : TowerHilbert thirdThermalReference)) :
    ∃ hy : y∈(relativeTomitaAdjoint b t).domain, relativeTomitaAdjoint b t ⟨y,hy⟩=w := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_adjoint_domain_iff` (proof elided · prova elidida)

```lean
theorem relative_tomita_adjoint_domain_iff (b : SummableAmplitude) (t : ℝ)
    (y : TowerHilbert thirdThermalReference) :
    y∈(relativeTomitaAdjoint b t).domain ↔
      ∃ w : TowerHilbert thirdThermalReference, ∀ x : relativeTomitaDomain b t,
        inner ℂ (relativeTomita b t x) y=inner ℂ w (x : TowerHilbert thirdThermalReference) := …
```

**def** `ChatgptAudit.Relative031.relativeDelta`

```lean
def relativeDelta (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert thirdThermalReference →ₗ.[ℂ] TowerHilbert thirdThermalReference :=
  boundedCongruence (likelihoodFilterEquiv b t) (towerDeltaClosed thirdThermalReference)
```

**theorem** `ChatgptAudit.Relative031.relative_delta_domain_iff` (proof elided · prova elidida)

```lean
theorem relative_delta_domain_iff (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference) :
    x∈(relativeDelta b t).domain ↔ likelihoodFilter b t x∈modularSquareDomain thirdThermalReference := …
```

**theorem** `ChatgptAudit.Relative031.relative_delta_apply` (proof elided · prova elidida)

```lean
theorem relative_delta_apply (b : SummableAmplitude) (t : ℝ)
    (x : (relativeDelta b t).domain) :
    relativeDelta b t x=likelihoodFilter b t
      (towerDeltaClosed thirdThermalReference
        (boundedCongruenceInput (likelihoodFilterEquiv b t) (towerDeltaClosed thirdThermalReference) x)) := …
```

**theorem** `ChatgptAudit.Relative031.relative_delta_domain_dense` (proof elided · prova elidida)

```lean
theorem relative_delta_domain_dense (b : SummableAmplitude) (t : ℝ) :
    Dense ((relativeDelta b t).domain : Set (TowerHilbert thirdThermalReference)) := …
```

**theorem** `ChatgptAudit.Relative031.relative_delta_closed` (proof elided · prova elidida)

```lean
theorem relative_delta_closed (b : SummableAmplitude) (t : ℝ) :
    (relativeDelta b t).IsClosed := …
```

**theorem** `ChatgptAudit.Relative031.relative_delta_selfadjoint` (proof elided · prova elidida)

```lean
theorem relative_delta_selfadjoint (b : SummableAmplitude) (t : ℝ) :
    IsSelfAdjoint (relativeDelta b t) := …
```

**theorem** `ChatgptAudit.Relative031.relative_delta_positive` (proof elided · prova elidida)

```lean
theorem relative_delta_positive (b : SummableAmplitude) (t : ℝ)
    (x : (relativeDelta b t).domain) :
    0≤(inner ℂ (x : TowerHilbert thirdThermalReference) (relativeDelta b t x)).re := …
```

**theorem** `ChatgptAudit.Relative031.relative_composition_domain` (proof elided · prova elidida)

```lean
theorem relative_composition_domain (b : SummableAmplitude) (t : ℝ)
    (x : relativeTomitaDomain b t) :
    relativeTomita b t x∈(relativeTomitaAdjoint b t).domain ↔
      (x : TowerHilbert thirdThermalReference)∈(relativeDelta b t).domain := …
```

**theorem** `ChatgptAudit.Relative031.relative_delta_domain_le` (proof elided · prova elidida)

```lean
theorem relative_delta_domain_le (b : SummableAmplitude) (t : ℝ) :
    (relativeDelta b t).domain≤relativeTomitaDomain b t := …
```

**def** `ChatgptAudit.Relative031.relativeDeltaTomitaInput`

```lean
def relativeDeltaTomitaInput (b : SummableAmplitude) (t : ℝ) :
    (relativeDelta b t).domain →ₗ[ℂ] relativeTomitaDomain b t :=
  Submodule.inclusion (relative_delta_domain_le b t)
```

**theorem** `ChatgptAudit.Relative031.relative_delta_tomita_mem_adjoint` (proof elided · prova elidida)

```lean
theorem relative_delta_tomita_mem_adjoint (b : SummableAmplitude) (t : ℝ)
    (x : (relativeDelta b t).domain) :
    relativeTomita b t (relativeDeltaTomitaInput b t x)∈(relativeTomitaAdjoint b t).domain := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_adjoint_comp_is_delta` (proof elided · prova elidida)

```lean
theorem relative_tomita_adjoint_comp_is_delta (b : SummableAmplitude) (t : ℝ)
    (x : (relativeDelta b t).domain) :
    relativeTomitaAdjoint b t
      ⟨relativeTomita b t (relativeDeltaTomitaInput b t x),relative_delta_tomita_mem_adjoint b t x⟩=
        relativeDelta b t x := …
```

**theorem** `ChatgptAudit.Relative031.relative_delta_quadratic_is_tomita_norm` (proof elided · prova elidida)

```lean
theorem relative_delta_quadratic_is_tomita_norm (b : SummableAmplitude) (t : ℝ)
    (x : (relativeDelta b t).domain) :
    (inner ℂ (x : TowerHilbert thirdThermalReference) (relativeDelta b t x)).re=
      ‖relativeTomita b t (relativeDeltaTomitaInput b t x)‖^2 := …
```

### `TGLExt.RelativeModularProduct` · v330 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeModularProduct.lean)

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : IsScalarTower ℚ ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**theorem** `ChatgptAudit.Commutation032.inverse_filter_modular_fixed` (proof elided · prova elidida)

```lean
theorem inverse_filter_modular_fixed (b : SummableAmplitude) (t s : ℝ) :
    modularConjugation thirdThermalReference s (inverseLikelihoodFilter b t)=
      inverseLikelihoodFilter b t := …
```

**theorem** `ChatgptAudit.Commutation032.filter_flow_commutes` (proof elided · prova elidida)

```lean
theorem filter_flow_commutes (b : SummableAmplitude) (t s : ℝ)
    (x : TowerHilbert thirdThermalReference) :
    modularFlow thirdThermalReference s (likelihoodFilter b t x)=
      likelihoodFilter b t (modularFlow thirdThermalReference s x) := …
```

**theorem** `ChatgptAudit.Commutation032.inverse_filter_flow_commutes` (proof elided · prova elidida)

```lean
theorem inverse_filter_flow_commutes (b : SummableAmplitude) (t s : ℝ)
    (x : TowerHilbert thirdThermalReference) :
    modularFlow thirdThermalReference s (inverseLikelihoodFilter b t x)=
      inverseLikelihoodFilter b t (modularFlow thirdThermalReference s x) := …
```

**theorem** `ChatgptAudit.Commutation032.filter_preserves_delta_domain` (proof elided · prova elidida)

```lean
theorem filter_preserves_delta_domain (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference) (hx : x∈modularSquareDomain thirdThermalReference) :
    likelihoodFilter b t x∈modularSquareDomain thirdThermalReference := …
```

**theorem** `ChatgptAudit.Commutation032.inverse_filter_preserves_delta_domain` (proof elided · prova elidida)

```lean
theorem inverse_filter_preserves_delta_domain (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference) (hx : x∈modularSquareDomain thirdThermalReference) :
    inverseLikelihoodFilter b t x∈modularSquareDomain thirdThermalReference := …
```

**theorem** `ChatgptAudit.Commutation032.filter_delta_commutes` (proof elided · prova elidida)

```lean
theorem filter_delta_commutes (b : SummableAmplitude) (t : ℝ)
    (x : modularSquareDomain thirdThermalReference) :
    towerDeltaClosed thirdThermalReference
      ⟨likelihoodFilter b t (x : TowerHilbert thirdThermalReference),
        filter_preserves_delta_domain b t (x : TowerHilbert thirdThermalReference) x.property⟩=
      likelihoodFilter b t (towerDeltaClosed thirdThermalReference x) := …
```

**theorem** `ChatgptAudit.Commutation032.inverse_filter_delta_commutes` (proof elided · prova elidida)

```lean
theorem inverse_filter_delta_commutes (b : SummableAmplitude) (t : ℝ)
    (x : modularSquareDomain thirdThermalReference) :
    towerDeltaClosed thirdThermalReference
      ⟨inverseLikelihoodFilter b t (x : TowerHilbert thirdThermalReference),
        inverse_filter_preserves_delta_domain b t (x : TowerHilbert thirdThermalReference) x.property⟩=
      inverseLikelihoodFilter b t (towerDeltaClosed thirdThermalReference x) := …
```

**theorem** `ChatgptAudit.Commutation032.filter_delta_domain_iff` (proof elided · prova elidida)

```lean
theorem filter_delta_domain_iff (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference) :
    likelihoodFilter b t x∈modularSquareDomain thirdThermalReference ↔
      x∈modularSquareDomain thirdThermalReference := …
```

**theorem** `ChatgptAudit.Commutation032.relative_delta_original_domain` (proof elided · prova elidida)

```lean
theorem relative_delta_original_domain (b : SummableAmplitude) (t : ℝ) :
    (relativeDelta b t).domain=(towerDeltaClosed thirdThermalReference).domain := …
```

**theorem** `ChatgptAudit.Commutation032.relative_delta_product_value` (proof elided · prova elidida)

```lean
theorem relative_delta_product_value (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference)
    (hx : x∈(towerDeltaClosed thirdThermalReference).domain)
    (hr : x∈(relativeDelta b t).domain) :
    relativeDelta b t ⟨x,hr⟩=
      NormedSpace.exp (likelihoodGenerator b t) (towerDeltaClosed thirdThermalReference ⟨x,hx⟩) := …
```

**def** `ChatgptAudit.Commutation032.likelihoodModularProduct`

```lean
def likelihoodModularProduct (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert thirdThermalReference →ₗ.[ℂ] TowerHilbert thirdThermalReference where
  domain := (towerDeltaClosed thirdThermalReference).domain
  toFun := (NormedSpace.exp (likelihoodGenerator b t)).toLinearMap.comp
    (towerDeltaClosed thirdThermalReference).toFun
```

**theorem** `ChatgptAudit.Commutation032.relative_delta_eq_likelihood_product` (proof elided · prova elidida)

```lean
theorem relative_delta_eq_likelihood_product (b : SummableAmplitude) (t : ℝ) :
    relativeDelta b t=likelihoodModularProduct b t := …
```

**theorem** `ChatgptAudit.Commutation032.likelihood_modular_product_selfadjoint` (proof elided · prova elidida)

```lean
theorem likelihood_modular_product_selfadjoint (b : SummableAmplitude) (t : ℝ) :
    IsSelfAdjoint (likelihoodModularProduct b t) := …
```

**theorem** `ChatgptAudit.Commutation032.likelihood_modular_product_closed` (proof elided · prova elidida)

```lean
theorem likelihood_modular_product_closed (b : SummableAmplitude) (t : ℝ) :
    (likelihoodModularProduct b t).IsClosed := …
```

**theorem** `ChatgptAudit.Commutation032.likelihood_modular_product_positive` (proof elided · prova elidida)

```lean
theorem likelihood_modular_product_positive (b : SummableAmplitude) (t : ℝ)
    (x : (likelihoodModularProduct b t).domain) :
    0≤(inner ℂ (x : TowerHilbert thirdThermalReference) (likelihoodModularProduct b t x)).re := …
```

**theorem** `ChatgptAudit.Commutation032.generator_preserves_delta_domain` (proof elided · prova elidida)

```lean
theorem generator_preserves_delta_domain (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference) (hx : x∈modularSquareDomain thirdThermalReference) :
    likelihoodGenerator b t x∈modularSquareDomain thirdThermalReference := …
```

**theorem** `ChatgptAudit.Commutation032.generator_delta_commutes` (proof elided · prova elidida)

```lean
theorem generator_delta_commutes (b : SummableAmplitude) (t : ℝ)
    (x : modularSquareDomain thirdThermalReference) :
    towerDeltaClosed thirdThermalReference
      ⟨likelihoodGenerator b t (x : TowerHilbert thirdThermalReference),
        generator_preserves_delta_domain b t (x : TowerHilbert thirdThermalReference) x.property⟩=
      likelihoodGenerator b t (towerDeltaClosed thirdThermalReference x) := …
```

**theorem** `ChatgptAudit.Commutation032.relative_delta_reference_control` (proof elided · prova elidida)

```lean
theorem relative_delta_reference_control (b : SummableAmplitude) :
    relativeDelta b 0=towerDeltaClosed thirdThermalReference := …
```

### `TGLExt.RelativeTomitaClosure` · v330 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeTomitaClosure.lean)

**def** `ChatgptAudit.Relative031.relativePairHomeomorph`

```lean
def relativePairHomeomorph (b : SummableAmplitude) (t : ℝ) :
    (TowerHilbert thirdThermalReference×TowerHilbert thirdThermalReference) ≃ₜ
      (TowerHilbert thirdThermalReference×TowerHilbert thirdThermalReference) :=
  (likelihoodFilterEquiv b t).symm.toHomeomorph.prodCongr (Homeomorph.refl _)
```

**def** `ChatgptAudit.Relative031.relativeTomitaGraph`

```lean
def relativeTomitaGraph (b : SummableAmplitude) (t : ℝ) :
    Set (TowerHilbert thirdThermalReference×TowerHilbert thirdThermalReference) :=
  {p | ∃ A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference,
    A∈theFactorObject thirdThermalReference ∧
      p=(A (hOmega thirdThermalReference),(star A) (amplitudeVector b t))}
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_graph_image` (proof elided · prova elidida)

```lean
theorem relative_tomita_graph_image (b : SummableAmplitude) (t : ℝ) :
    relativePairHomeomorph b t '' tomitaGraph thirdThermalReference=relativeTomitaGraph b t := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_closed_graph_image` (proof elided · prova elidida)

```lean
theorem relative_tomita_closed_graph_image (b : SummableAmplitude) (t : ℝ) :
    relativePairHomeomorph b t '' closure (tomitaGraph thirdThermalReference)=
      closure (relativeTomitaGraph b t) := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_closed_graph_iff` (proof elided · prova elidida)

```lean
theorem relative_tomita_closed_graph_iff (b : SummableAmplitude) (t : ℝ)
    (x y : TowerHilbert thirdThermalReference) :
    (x,y)∈closure (relativeTomitaGraph b t) ↔
      (likelihoodFilter b t x,y)∈closure (tomitaGraph thirdThermalReference) := …
```

**def** `ChatgptAudit.Relative031.relativeTomitaDomain`

```lean
def relativeTomitaDomain (b : SummableAmplitude) (t : ℝ) :
    Submodule ℂ (TowerHilbert thirdThermalReference) :=
  (closedTomitaDomain thirdThermalReference).comap (likelihoodFilter b t).toLinearMap
```

**def** `ChatgptAudit.Relative031.relativeTomitaInput`

```lean
def relativeTomitaInput (b : SummableAmplitude) (t : ℝ) :
    relativeTomitaDomain b t →ₗ[ℂ] closedTomitaDomain thirdThermalReference where
  toFun x := ⟨likelihoodFilter b t (x : TowerHilbert thirdThermalReference),x.property⟩
  map_add' x y := Subtype.ext ((likelihoodFilter b t).map_add
    (x : TowerHilbert thirdThermalReference) (y : TowerHilbert thirdThermalReference))
  map_smul' c x := Subtype.ext ((likelihoodFilter b t).map_smul c (x : TowerHilbert thirdThermalReference))
```

**def** `ChatgptAudit.Relative031.relativeTomita`

```lean
def relativeTomita (b : SummableAmplitude) (t : ℝ) :
    relativeTomitaDomain b t →ₛₗ[starRingEnd ℂ] TowerHilbert thirdThermalReference :=
  (closedTomita thirdThermalReference).comp (relativeTomitaInput b t)
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_apply` (proof elided · prova elidida)

```lean
theorem relative_tomita_apply (b : SummableAmplitude) (t : ℝ)
    (x : relativeTomitaDomain b t) :
    relativeTomita b t x=closedTomita thirdThermalReference (relativeTomitaInput b t x) := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_graph` (proof elided · prova elidida)

```lean
theorem relative_tomita_graph (b : SummableAmplitude) (t : ℝ)
    (x : relativeTomitaDomain b t) :
    ((x : TowerHilbert thirdThermalReference),relativeTomita b t x)∈closure (relativeTomitaGraph b t) := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_domain_iff` (proof elided · prova elidida)

```lean
theorem relative_tomita_domain_iff (b : SummableAmplitude) (t : ℝ)
    (x : TowerHilbert thirdThermalReference) :
    x∈relativeTomitaDomain b t ↔ ∃ y, (x,y)∈closure (relativeTomitaGraph b t) := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_single_valued` (proof elided · prova elidida)

```lean
theorem relative_tomita_single_valued (b : SummableAmplitude) (t : ℝ)
    (x y z : TowerHilbert thirdThermalReference)
    (hy : (x,y)∈closure (relativeTomitaGraph b t))
    (hz : (x,z)∈closure (relativeTomitaGraph b t)) : y=z := …
```

**theorem** `ChatgptAudit.Relative031.unique_graph_range` (proof elided · prova elidida)

```lean
theorem unique_graph_range {E F : Type} (D : Set E) (G : Set (E×F)) (f : D→F)
    (hd : ∀ x, x∈D ↔ ∃ y, (x,y)∈G)
    (hf : ∀ x : D, ((x : E),f x)∈G)
    (hu : ∀ x y z, (x,y)∈G → (x,z)∈G → y=z) :
    range (fun x : D => ((x : E),f x))=G := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_closed_graph_eq` (proof elided · prova elidida)

```lean
theorem relative_tomita_closed_graph_eq (b : SummableAmplitude) (t : ℝ) :
    range (fun x : relativeTomitaDomain b t =>
      ((x : TowerHilbert thirdThermalReference),relativeTomita b t x))=
        closure (relativeTomitaGraph b t) := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_closed` (proof elided · prova elidida)

```lean
theorem relative_tomita_closed (b : SummableAmplitude) (t : ℝ) :
    IsClosed (range (fun x : relativeTomitaDomain b t =>
      ((x : TowerHilbert thirdThermalReference),relativeTomita b t x))) := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_domain_dense` (proof elided · prova elidida)

```lean
theorem relative_tomita_domain_dense (b : SummableAmplitude) (t : ℝ) :
    Dense (relativeTomitaDomain b t : Set (TowerHilbert thirdThermalReference)) := …
```

**theorem** `ChatgptAudit.Relative031.relative_factor_vector_mem` (proof elided · prova elidida)

```lean
theorem relative_factor_vector_mem (b : SummableAmplitude) (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A∈theFactorObject thirdThermalReference) :
    A (hOmega thirdThermalReference)∈relativeTomitaDomain b t := …
```

**theorem** `ChatgptAudit.Relative031.relative_tomita_extends_star` (proof elided · prova elidida)

```lean
theorem relative_tomita_extends_star (b : SummableAmplitude) (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A∈theFactorObject thirdThermalReference) :
    relativeTomita b t ⟨A (hOmega thirdThermalReference),relative_factor_vector_mem b t A hA⟩=
      (star A) (amplitudeVector b t) := …
```

### `TGLExt.SiteLogLikelihood` · v330 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SiteLogLikelihood.lean)

**def** `ChatgptAudit.Cocycle030.siteZeroProjection`

```lean
def siteZeroProjection (P : SiteProfile) (n : ℕ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  siteOperator P n (Matrix.single 0 0 1)
```

**theorem** `ChatgptAudit.Cocycle030.last_site_mul` (proof elided · prova elidida)

```lean
theorem last_site_mul (n : ℕ) (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    lastSiteMatrix n (a*b)=lastSiteMatrix n a*lastSiteMatrix n b := …
```

**theorem** `ChatgptAudit.Cocycle030.last_site_one` (proof elided · prova elidida)

```lean
theorem last_site_one (n : ℕ) :
    lastSiteMatrix n (1 : Matrix (Fin 2) (Fin 2) ℂ)=1 := …
```

**theorem** `ChatgptAudit.Cocycle030.site_zero_projection` (proof elided · prova elidida)

```lean
theorem site_zero_projection (P : SiteProfile) (n : ℕ) :
    IsStarProjection (siteZeroProjection P n) := …
```

**theorem** `ChatgptAudit.Cocycle030.site_zero_norm` (proof elided · prova elidida)

```lean
theorem site_zero_norm (P : SiteProfile) (n : ℕ) : ‖siteZeroProjection P n‖≤1 := …
```

**theorem** `ChatgptAudit.Cocycle030.site_one_norm` (proof elided · prova elidida)

```lean
theorem site_one_norm (P : SiteProfile) (n : ℕ) : ‖1-siteZeroProjection P n‖≤1 := …
```

**theorem** `ChatgptAudit.Cocycle030.site_zero_commute` (proof elided · prova elidida)

```lean
theorem site_zero_commute (P : SiteProfile) (n m : ℕ) :
    Commute (siteZeroProjection P n) (siteZeroProjection P m) := …
```

**theorem** `ChatgptAudit.Cocycle030.last_site_diagonal` (proof elided · prova elidida)

```lean
theorem last_site_diagonal (n : ℕ) (d : Fin 2 → ℂ) :
    ∃ v : chainIdx n → ℂ, lastSiteMatrix n (Matrix.diagonal d)=Matrix.diagonal v := …
```

**theorem** `ChatgptAudit.Cocycle030.site_zero_modular_fixed` (proof elided · prova elidida)

```lean
theorem site_zero_modular_fixed (P : SiteProfile) (n : ℕ) (s : ℝ) :
    modularConjugation P s (siteZeroProjection P n)=siteZeroProjection P n := …
```

**theorem** `ChatgptAudit.Cocycle030.site_zero_mem_centralizer` (proof elided · prova elidida)

```lean
theorem site_zero_mem_centralizer (P : SiteProfile) (n : ℕ) :
    siteZeroProjection P n∈omegaCentralizer P := …
```

**def** `ChatgptAudit.Cocycle030.logZeroRatio`

```lean
def logZeroRatio (x : ℝ) : ℝ := Real.log (1-3*x)
```

**def** `ChatgptAudit.Cocycle030.logOneRatio`

```lean
def logOneRatio (x : ℝ) : ℝ := Real.log (1+(3/2)*x)
```

**theorem** `ChatgptAudit.Cocycle030.log_zero_ratio_bounds` (proof elided · prova elidida)

```lean
theorem log_zero_ratio_bounds (x : ℝ) (hx : 0 ≤ x) (hb : x≤1/12) :
    -4*x≤logZeroRatio x ∧ logZeroRatio x≤0 := …
```

**theorem** `ChatgptAudit.Cocycle030.log_one_ratio_bounds` (proof elided · prova elidida)

```lean
theorem log_one_ratio_bounds (x : ℝ) (hx : 0 ≤ x) :
    0 ≤ logOneRatio x ∧ logOneRatio x≤2*x := …
```

**theorem** `ChatgptAudit.Cocycle030.log_ratio_abs_bound` (proof elided · prova elidida)

```lean
theorem log_ratio_abs_bound (x : ℝ) (hx : 0 ≤ x) (hb : x≤1/12) :
    |logZeroRatio x|+|logOneRatio x|≤6*x := …
```

**def** `ChatgptAudit.Cocycle030.siteLikelihood`

```lean
def siteLikelihood (P : SiteProfile) (n : ℕ) (x : ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  (logZeroRatio x : ℂ) • siteZeroProjection P n+
    (logOneRatio x : ℂ) • (1-siteZeroProjection P n)
```

**theorem** `ChatgptAudit.Cocycle030.site_likelihood_selfadjoint` (proof elided · prova elidida)

```lean
theorem site_likelihood_selfadjoint (P : SiteProfile) (n : ℕ) (x : ℝ) :
    IsSelfAdjoint (siteLikelihood P n x) := …
```

**theorem** `ChatgptAudit.Cocycle030.site_likelihood_bound` (proof elided · prova elidida)

```lean
theorem site_likelihood_bound (P : SiteProfile) (n : ℕ) (x : ℝ)
    (hx : 0 ≤ x) (hb : x≤1/12) : ‖siteLikelihood P n x‖≤6*x := …
```

**theorem** `ChatgptAudit.Cocycle030.site_likelihood_modular_fixed` (proof elided · prova elidida)

```lean
theorem site_likelihood_modular_fixed (P : SiteProfile) (n : ℕ) (x s : ℝ) :
    modularConjugation P s (siteLikelihood P n x)=siteLikelihood P n x := …
```

**theorem** `ChatgptAudit.Cocycle030.site_likelihood_mem_factor` (proof elided · prova elidida)

```lean
theorem site_likelihood_mem_factor (P : SiteProfile) (n : ℕ) (x : ℝ) :
    siteLikelihood P n x∈theFactorObject P := …
```

**theorem** `ChatgptAudit.Cocycle030.site_likelihood_zero` (proof elided · prova elidida)

```lean
theorem site_likelihood_zero (P : SiteProfile) (n : ℕ) : siteLikelihood P n 0=0 := …
```

### `TGLExt.SitePauliObservables` · v330 · 46 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SitePauliObservables.lean)

**def** `ChatgptAudit.Observable035.pauliXMatrix`

```lean
def pauliXMatrix : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
```

**def** `ChatgptAudit.Observable035.pauliYMatrix`

```lean
def pauliYMatrix : Matrix (Fin 2) (Fin 2) ℂ := !![0, -Complex.I; Complex.I, 0]
```

**def** `ChatgptAudit.Observable035.pauliZMatrix`

```lean
def pauliZMatrix : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]
```

**def** `ChatgptAudit.Observable035.sitePauliX`

```lean
def sitePauliX (P : SiteProfile) (n : ℕ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  siteOperator P n pauliXMatrix
```

**def** `ChatgptAudit.Observable035.sitePauliY`

```lean
def sitePauliY (P : SiteProfile) (n : ℕ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  siteOperator P n pauliYMatrix
```

**def** `ChatgptAudit.Observable035.sitePauliZ`

```lean
def sitePauliZ (P : SiteProfile) (n : ℕ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  siteOperator P n pauliZMatrix
```

**def** `ChatgptAudit.Observable035.siteOperatorLinear`

```lean
def siteOperatorLinear (P : SiteProfile) (n : ℕ) :
    Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  (towerPiLinear P n).comp (lastSiteLinear n)
```

**theorem** `ChatgptAudit.Observable035.site_operator_one` (proof elided · prova elidida)

```lean
theorem site_operator_one (P : SiteProfile) (n : ℕ) :
    siteOperator P n (1 : Matrix (Fin 2) (Fin 2) ℂ) = 1 := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_add` (proof elided · prova elidida)

```lean
theorem site_operator_add (P : SiteProfile) (n : ℕ)
    (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P n (a + b) = siteOperator P n a + siteOperator P n b := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_sub` (proof elided · prova elidida)

```lean
theorem site_operator_sub (P : SiteProfile) (n : ℕ)
    (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P n (a - b) = siteOperator P n a - siteOperator P n b := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_smul` (proof elided · prova elidida)

```lean
theorem site_operator_smul (P : SiteProfile) (n : ℕ) (c : ℂ)
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P n (c • a) = c • siteOperator P n a := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_state` (proof elided · prova elidida)

```lean
theorem site_operator_state (P : SiteProfile) (n : ℕ)
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    omegaState P (siteOperator P n a) =
      ∑ i : Fin 2, (siteW (P.w n) i : ℂ) * a i i := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_state_diagonal` (proof elided · prova elidida)

```lean
theorem site_operator_state_diagonal (P : SiteProfile) (n : ℕ)
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    omegaState P (siteOperator P n a) =
      (P.w n : ℂ) * a 0 0 + ((1 - P.w n : ℝ) : ℂ) * a 1 1 := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_mem_tail` (proof elided · prova elidida)

```lean
theorem site_operator_mem_tail (P : SiteProfile) (N m : ℕ) (h : N ≤ m)
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P m a ∈ chainTailClosure P N := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_tail_factorization` (proof elided · prova elidida)

```lean
theorem site_operator_tail_factorization (P : SiteProfile) (n : ℕ)
    (a : Matrix (Fin 2) (Fin 2) ℂ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ chainTailClosure P (n + 1)) :
    omegaState P (siteOperator P n a * A) =
      omegaState P (siteOperator P n a) * omegaState P A := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_product_state_lt` (proof elided · prova elidida)

```lean
theorem site_operator_product_state_lt (P : SiteProfile) {n m : ℕ} (h : n < m)
    (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    omegaState P (siteOperator P n a * siteOperator P m b) =
      omegaState P (siteOperator P n a) * omegaState P (siteOperator P m b) := …
```

**theorem** `ChatgptAudit.Observable035.site_operator_product_state` (proof elided · prova elidida)

```lean
theorem site_operator_product_state (P : SiteProfile) {n m : ℕ} (h : n ≠ m)
    (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    omegaState P (siteOperator P n a * siteOperator P m b) =
      omegaState P (siteOperator P n a) * omegaState P (siteOperator P m b) := …
```

**theorem** `ChatgptAudit.Observable035.pauli_x_conjTranspose` (proof elided · prova elidida)

```lean
theorem pauli_x_conjTranspose : pauliXMatrixᴴ = pauliXMatrix := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_conjTranspose` (proof elided · prova elidida)

```lean
theorem pauli_y_conjTranspose : pauliYMatrixᴴ = pauliYMatrix := …
```

**theorem** `ChatgptAudit.Observable035.pauli_z_conjTranspose` (proof elided · prova elidida)

```lean
theorem pauli_z_conjTranspose : pauliZMatrixᴴ = pauliZMatrix := …
```

**theorem** `ChatgptAudit.Observable035.pauli_x_square` (proof elided · prova elidida)

```lean
theorem pauli_x_square : pauliXMatrix * pauliXMatrix = 1 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_y_square` (proof elided · prova elidida)

```lean
theorem pauli_y_square : pauliYMatrix * pauliYMatrix = 1 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_z_square` (proof elided · prova elidida)

```lean
theorem pauli_z_square : pauliZMatrix * pauliZMatrix = 1 := …
```

**theorem** `ChatgptAudit.Observable035.pauli_xy` (proof elided · prova elidida)

```lean
theorem pauli_xy : pauliXMatrix * pauliYMatrix = Complex.I • pauliZMatrix := …
```

**theorem** `ChatgptAudit.Observable035.pauli_yx` (proof elided · prova elidida)

```lean
theorem pauli_yx : pauliYMatrix * pauliXMatrix = (-Complex.I) • pauliZMatrix := …
```

**theorem** `ChatgptAudit.Observable035.pauli_z_projection` (proof elided · prova elidida)

```lean
theorem pauli_z_projection :
    pauliZMatrix = (2 : ℂ) • Matrix.single (0 : Fin 2) 0 (1 : ℂ) - 1 := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_x_mem_factor` (proof elided · prova elidida)

```lean
theorem site_pauli_x_mem_factor (P : SiteProfile) (n : ℕ) :
    sitePauliX P n ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_y_mem_factor` (proof elided · prova elidida)

```lean
theorem site_pauli_y_mem_factor (P : SiteProfile) (n : ℕ) :
    sitePauliY P n ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_z_mem_factor` (proof elided · prova elidida)

```lean
theorem site_pauli_z_mem_factor (P : SiteProfile) (n : ℕ) :
    sitePauliZ P n ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_x_selfadjoint` (proof elided · prova elidida)

```lean
theorem site_pauli_x_selfadjoint (P : SiteProfile) (n : ℕ) :
    IsSelfAdjoint (sitePauliX P n) := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_y_selfadjoint` (proof elided · prova elidida)

```lean
theorem site_pauli_y_selfadjoint (P : SiteProfile) (n : ℕ) :
    IsSelfAdjoint (sitePauliY P n) := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_z_selfadjoint` (proof elided · prova elidida)

```lean
theorem site_pauli_z_selfadjoint (P : SiteProfile) (n : ℕ) :
    IsSelfAdjoint (sitePauliZ P n) := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_x_square` (proof elided · prova elidida)

```lean
theorem site_pauli_x_square (P : SiteProfile) (n : ℕ) :
    sitePauliX P n * sitePauliX P n = 1 := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_y_square` (proof elided · prova elidida)

```lean
theorem site_pauli_y_square (P : SiteProfile) (n : ℕ) :
    sitePauliY P n * sitePauliY P n = 1 := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_z_square` (proof elided · prova elidida)

```lean
theorem site_pauli_z_square (P : SiteProfile) (n : ℕ) :
    sitePauliZ P n * sitePauliZ P n = 1 := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_xy` (proof elided · prova elidida)

```lean
theorem site_pauli_xy (P : SiteProfile) (n : ℕ) :
    sitePauliX P n * sitePauliY P n = Complex.I • sitePauliZ P n := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_yx` (proof elided · prova elidida)

```lean
theorem site_pauli_yx (P : SiteProfile) (n : ℕ) :
    sitePauliY P n * sitePauliX P n = (-Complex.I) • sitePauliZ P n := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_z_projection` (proof elided · prova elidida)

```lean
theorem site_pauli_z_projection (P : SiteProfile) (n : ℕ) :
    sitePauliZ P n = (2 : ℂ) • siteZeroProjection P n - 1 := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_x_state` (proof elided · prova elidida)

```lean
theorem site_pauli_x_state (P : SiteProfile) (n : ℕ) :
    omegaState P (sitePauliX P n) = 0 := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_y_state` (proof elided · prova elidida)

```lean
theorem site_pauli_y_state (P : SiteProfile) (n : ℕ) :
    omegaState P (sitePauliY P n) = 0 := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_z_state` (proof elided · prova elidida)

```lean
theorem site_pauli_z_state (P : SiteProfile) (n : ℕ) :
    omegaState P (sitePauliZ P n) = ((2 * P.w n - 1 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_yx_commutator` (proof elided · prova elidida)

```lean
theorem site_pauli_yx_commutator (P : SiteProfile) (n : ℕ) :
    Complex.I • (sitePauliY P n * sitePauliX P n -
      sitePauliX P n * sitePauliY P n) = (2 : ℂ) • sitePauliZ P n := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_y_response` (proof elided · prova elidida)

```lean
theorem site_pauli_y_response (P : SiteProfile) (n : ℕ) :
    Complex.I * omegaState P (sitePauliY P n * sitePauliX P n -
      sitePauliX P n * sitePauliY P n) = ((2 * (2 * P.w n - 1) : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_xy_commute` (proof elided · prova elidida)

```lean
theorem site_pauli_xy_commute (P : SiteProfile) {n m : ℕ} (h : n ≠ m) :
    Commute (sitePauliX P n) (sitePauliY P m) := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_xx_commute` (proof elided · prova elidida)

```lean
theorem site_pauli_xx_commute (P : SiteProfile) {n m : ℕ} (h : n ≠ m) :
    Commute (sitePauliX P n) (sitePauliX P m) := …
```

**theorem** `ChatgptAudit.Observable035.site_pauli_yy_commute` (proof elided · prova elidida)

```lean
theorem site_pauli_yy_commute (P : SiteProfile) {n m : ℕ} (h : n ≠ m) :
    Commute (sitePauliY P n) (sitePauliY P m) := …
```

### `TGLExt.SitePhaseCovariance` · v330 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SitePhaseCovariance.lean)

**theorem** `ChatgptAudit.Angular034.site_zero_eq_site_mark` (proof elided · prova elidida)

```lean
theorem site_zero_eq_site_mark (P : SiteProfile) (n : ℕ) :
    siteZeroProjection P n = siteMark P n := …
```

**theorem** `ChatgptAudit.Angular034.site_zero_state` (proof elided · prova elidida)

```lean
theorem site_zero_state (P : SiteProfile) (n : ℕ) :
    omegaState P (siteZeroProjection P n) = (P.w n : ℂ) := …
```

**theorem** `ChatgptAudit.Angular034.site_mark_mem_tail` (proof elided · prova elidida)

```lean
theorem site_mark_mem_tail (P : SiteProfile) (N m : ℕ) (h : N ≤ m) :
    siteMark P m ∈ chainTailClosure P N := …
```

**theorem** `ChatgptAudit.Angular034.site_mark_tail_factorization` (proof elided · prova elidida)

```lean
theorem site_mark_tail_factorization (P : SiteProfile) (n : ℕ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ chainTailClosure P (n + 1)) :
    omegaState P (siteMark P n * A) = (P.w n : ℂ) * omegaState P A := …
```

**theorem** `ChatgptAudit.Angular034.site_zero_product_state_lt` (proof elided · prova elidida)

```lean
theorem site_zero_product_state_lt (P : SiteProfile) {n m : ℕ} (h : n < m) :
    omegaState P (siteZeroProjection P n * siteZeroProjection P m) =
      (P.w n : ℂ) * (P.w m : ℂ) := …
```

**theorem** `ChatgptAudit.Angular034.site_zero_product_state` (proof elided · prova elidida)

```lean
theorem site_zero_product_state (P : SiteProfile) {n m : ℕ} (h : n ≠ m) :
    omegaState P (siteZeroProjection P n * siteZeroProjection P m) =
      (P.w n : ℂ) * (P.w m : ℂ) := …
```

**def** `ChatgptAudit.Angular034.centeredSiteVector`

```lean
def centeredSiteVector (P : SiteProfile) (n : ℕ) : TowerHilbert P :=
  siteZeroProjection P n (hOmega P) - (P.w n : ℂ) • hOmega P
```

**theorem** `ChatgptAudit.Angular034.site_zero_omega_inner` (proof elided · prova elidida)

```lean
theorem site_zero_omega_inner (P : SiteProfile) (n : ℕ) :
    inner ℂ (siteZeroProjection P n (hOmega P)) (hOmega P) = (P.w n : ℂ) := …
```

**theorem** `ChatgptAudit.Angular034.centered_site_omega_inner` (proof elided · prova elidida)

```lean
theorem centered_site_omega_inner (P : SiteProfile) (n : ℕ) :
    inner ℂ (hOmega P) (centeredSiteVector P n) = 0 := …
```

**theorem** `ChatgptAudit.Angular034.centered_site_inner_self` (proof elided · prova elidida)

```lean
theorem centered_site_inner_self (P : SiteProfile) (n : ℕ) :
    inner ℂ (centeredSiteVector P n) (centeredSiteVector P n) =
      ((P.w n * (1 - P.w n) : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Angular034.centered_site_inner_distinct` (proof elided · prova elidida)

```lean
theorem centered_site_inner_distinct (P : SiteProfile) {n m : ℕ} (h : n ≠ m) :
    inner ℂ (centeredSiteVector P n) (centeredSiteVector P m) = 0 := …
```

**theorem** `ChatgptAudit.Angular034.centered_site_norm_sq` (proof elided · prova elidida)

```lean
theorem centered_site_norm_sq (P : SiteProfile) (n : ℕ) :
    ‖centeredSiteVector P n‖ ^ 2 = P.w n * (1 - P.w n) := …
```

**theorem** `ChatgptAudit.Angular034.centered_site_variance_pos` (proof elided · prova elidida)

```lean
theorem centered_site_variance_pos (P : SiteProfile) (n : ℕ) :
    0 < P.w n * (1 - P.w n) := …
```

**theorem** `ChatgptAudit.Angular034.centered_site_ne_zero` (proof elided · prova elidida)

```lean
theorem centered_site_ne_zero (P : SiteProfile) (n : ℕ) :
    centeredSiteVector P n ≠ 0 := …
```

### `TGLExt.StateClockDichotomy` · v330 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/StateClockDichotomy.lean)

**structure** `ChatgptAudit.Clock045.StateClock`

> An oriented reparametrization of a state curve, with a reference at zero.
> This structure does not assert that the clock is determined by an instantaneous
> state. Its cubic jet is a regularity hypothesis, not a matching conclusion.

```lean
structure StateClock where
  time : ℝ → ℝ
  coefficient : ℝ
  origin : time 0 = 0
  normalized : HasDerivAt time 1 0
  cubic_jet : Tendsto (fun t => (time t - t) / t^3)
    (𝓝[≠] 0) (𝓝 coefficient)
```

**theorem** `ChatgptAudit.Clock045.cubic_clock_jet_limit` (proof elided · prova elidida)

```lean
theorem cubic_clock_jet_limit (lam : ℝ) :
    Tendsto (fun t => (cubicClock lam t - t) / t^3)
      (𝓝[≠] 0) (𝓝 lam) := …
```

**def** `ChatgptAudit.Clock045.cubicStateClock`

> A nonempty class of normalized clocks, independent of any optical screen.

```lean
def cubicStateClock (lam : ℝ) : StateClock where
  time := cubicClock lam
  coefficient := lam
  origin := cubic_clock_zero lam
  normalized := cubic_clock_hasDerivAt_zero lam
  cubic_jet := cubic_clock_jet_limit lam
```

**theorem** `ChatgptAudit.Clock045.state_clock_ratio` (proof elided · prova elidida)

```lean
theorem state_clock_ratio (clock : StateClock) :
    Tendsto (fun t => clock.time t / t) (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Clock045.state_clock_positive_ratio` (proof elided · prova elidida)

> Positive ratio fixes the local orientation on both punctured branches.

```lean
theorem state_clock_positive_ratio (clock : StateClock) :
    ∀ᶠ t : ℝ in 𝓝[≠] 0, 0 < clock.time t / t := …
```

**def** `ChatgptAudit.Clock045.FourthOrderMatch`

> Actual entropy and Jacobi-area increments, using the already defined residual.

```lean
def FourthOrderMatch (b : SummableAmplitude) (eta sigma : ℝ)
    (g : ℝ → ℝ) : Prop :=
  Tendsto (fun t => actualClockStateAreaDefect b eta sigma g t / t^4)
    (𝓝[≠] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.Clock045.two_screen_anisotropies_admissible` (proof elided · prova elidida)

```lean
theorem two_screen_anisotropies_admissible (b : SummableAmplitude) (eta : ℝ)
    (heta : 0 < eta) (hB : 0 < amplitudeMass b) :
    |(0 : ℝ)| < quarticMatchedRicci b eta / 2 ∧
      |quarticMatchedRicci b eta / 4| < quarticMatchedRicci b eta / 2 := …
```

**theorem** `ChatgptAudit.Clock045.tidal_quartic_coefficient_gap` (proof elided · prova elidida)

```lean
theorem tidal_quartic_coefficient_gap (b : SummableAmplitude) (eta : ℝ) :
    quarticMatchingCoefficient b eta (quarticMatchedRicci b eta / 4) -
      quarticMatchingCoefficient b eta 0 = eta * (quarticMatchedRicci b eta)^2 / 96 := …
```

**theorem** `ChatgptAudit.Clock045.common_clock_residual_difference` (proof elided · prova elidida)

> The state contribution cancels for every function g, including clocks without
> continuity or a cubic jet. The optical parameter is the same t in both tests.

```lean
theorem common_clock_residual_difference (b : SummableAmplitude) (eta sigma : ℝ)
    (g : ℝ → ℝ) (t : ℝ) :
    actualClockStateAreaDefect b eta sigma g t / t^4 -
      actualClockStateAreaDefect b eta 0 g t / t^4 =
    quarticStateAreaDefect b eta sigma t / t^4 -
      quarticStateAreaDefect b eta 0 t / t^4 := …
```

**theorem** `ChatgptAudit.Clock045.common_clock_residual_gap_limit` (proof elided · prova elidida)

```lean
theorem common_clock_residual_gap_limit (b : SummableAmplitude) (eta : ℝ)
    (g : ℝ → ℝ) (heta : 0 < eta) (hB : 0 < amplitudeMass b) :
    Tendsto (fun t =>
      actualClockStateAreaDefect b eta (quarticMatchedRicci b eta / 4) g t / t^4 -
        actualClockStateAreaDefect b eta 0 g t / t^4)
      (𝓝[≠] 0) (𝓝 (eta * (quarticMatchedRicci b eta)^2 / 96)) := …
```

**theorem** `ChatgptAudit.Clock045.arbitrary_common_clock_pair_incompatible` (proof elided · prova elidida)

> Stronger than the cubic-jet obstruction in 040: no regularity of g is needed.

```lean
theorem arbitrary_common_clock_pair_incompatible (b : SummableAmplitude) (eta : ℝ)
    (g : ℝ → ℝ) (heta : 0 < eta) (hB : 0 < amplitudeMass b) :
    ¬ (FourthOrderMatch b eta 0 g ∧
      FourthOrderMatch b eta (quarticMatchedRicci b eta / 4) g) := …
```

**theorem** `ChatgptAudit.Clock045.arbitrary_common_clock_dichotomy` (proof elided · prova elidida)

> For each common clock, at least one of the two screens fails fourth-order
> matching. This does not say that each clock fails for every screen.

```lean
theorem arbitrary_common_clock_dichotomy (b : SummableAmplitude) (eta : ℝ)
    (g : ℝ → ℝ) (heta : 0 < eta) (hB : 0 < amplitudeMass b) :
    ¬ FourthOrderMatch b eta 0 g ∨
      ¬ FourthOrderMatch b eta (quarticMatchedRicci b eta / 4) g := …
```

**theorem** `ChatgptAudit.Clock045.state_clock_dichotomy` (proof elided · prova elidida)

```lean
theorem state_clock_dichotomy (b : SummableAmplitude) (eta : ℝ)
    (clock : StateClock) (heta : 0 < eta) (hB : 0 < amplitudeMass b) :
    ¬ FourthOrderMatch b eta 0 clock.time ∨
      ¬ FourthOrderMatch b eta (quarticMatchedRicci b eta / 4) clock.time := …
```

**theorem** `ChatgptAudit.Clock045.state_history_rule_dichotomy` (proof elided · prova elidida)

> A rule may read the entire parametrized state history, including a fixed
> reference and orientation. It receives no geometry argument; both screens use
> the very same state history. No regularity of the rule is assumed.

```lean
theorem state_history_rule_dichotomy (b : SummableAmplitude) (eta : ℝ)
    (rule : (ℝ → ((TowerHilbert thirdThermalReference →L[ℂ]
      TowerHilbert thirdThermalReference) → ℂ)) → ℝ → ℝ)
    (heta : 0 < eta) (hB : 0 < amplitudeMass b) :
    ¬ FourthOrderMatch b eta 0 (rule (amplitudeState b)) ∨
      ¬ FourthOrderMatch b eta (quarticMatchedRicci b eta / 4)
        (rule (amplitudeState b)) := …
```

**theorem** `ChatgptAudit.Clock045.state_clock_not_instantaneous` (proof elided · prova elidida)

> A normalized bilateral clock cannot factor through the instantaneous state
> of the even amplitude curve. Oriented branch/history readings are not excluded.

```lean
theorem state_clock_not_instantaneous (b : SummableAmplitude) (clock : StateClock) :
    ¬ ∃ reading : ((TowerHilbert thirdThermalReference →L[ℂ]
      TowerHilbert thirdThermalReference) → ℂ) → ℝ,
      ∀ t : ℝ, clock.time t = reading (amplitudeState b t) := …
```

**theorem** `ChatgptAudit.Clock045.state_clock_not_modular_reparametrization` (proof elided · prova elidida)

> Stationary modular evolution does not instantiate a normalized clock for
> the nonconstant amplitude curve. Modular and state-curve parameters stay distinct.

```lean
theorem state_clock_not_modular_reparametrization (b : SummableAmplitude) (n : ℕ)
    (hn : 0 < b.value n) (clock : StateClock) (sigma : ℝ → ℝ) :
    ¬ (∀ᶠ t : ℝ in 𝓝 0,
      amplitudeState b (clock.time t) =
        (fun A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference =>
          amplitudeState b 0
            (profileFlowConjugation thirdThermalReference (amplitudeProfile b 0)
              (amplitude_profile_affinity_positive b 0) (sigma t) A))) := …
```

**theorem** `ChatgptAudit.Clock045.state_clock_quartic_residual` (proof elided · prova elidida)

> The residual is the one already paid in 040, now applied to an explicit clock.

```lean
theorem state_clock_quartic_residual (b : SummableAmplitude) (eta sigma : ℝ)
    (clock : StateClock) (heta : eta ≠ 0)
    (hs : |sigma| < quarticMatchedRicci b eta / 2) :
    Tendsto (fun t => actualClockStateAreaDefect b eta sigma clock.time t / t^4)
      (𝓝[≠] 0) (𝓝 (quarticMatchingCoefficient b eta sigma -
        2 * clock.coefficient * Real.log 2 * amplitudeMass b)) := …
```

**theorem** `ChatgptAudit.Clock045.state_clock_preserves_quadratic_matching` (proof elided · prova elidida)

> Failure in fourth order does not remove the already matched quadratic limit.

```lean
theorem state_clock_preserves_quadratic_matching (b : SummableAmplitude) (eta sigma : ℝ)
    (clock : StateClock) (heta : eta ≠ 0)
    (hs : |sigma| < quarticMatchedRicci b eta / 2) :
    Tendsto (fun t => actualClockStateAreaDefect b eta sigma clock.time t / t^2)
      (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Clock045.state_clock_matching_iff_coefficient` (proof elided · prova elidida)

```lean
theorem state_clock_matching_iff_coefficient (b : SummableAmplitude) (eta sigma : ℝ)
    (clock : StateClock) (heta : eta ≠ 0) (hB : 0 < amplitudeMass b)
    (hs : |sigma| < quarticMatchedRicci b eta / 2) :
    FourthOrderMatch b eta sigma clock.time ↔
      clock.coefficient = cancellingStateClock b eta sigma := …
```

**theorem** `ChatgptAudit.Clock045.each_screen_has_a_matching_state_clock` (proof elided · prova elidida)

> Separate screen-dependent choices do match; this controls the quantifiers
> and does not select a physical clock from the state.

```lean
theorem each_screen_has_a_matching_state_clock (b : SummableAmplitude) (eta sigma : ℝ)
    (heta : eta ≠ 0) (hB : 0 < amplitudeMass b)
    (hs : |sigma| < quarticMatchedRicci b eta / 2) :
    ∃ clock : StateClock, FourthOrderMatch b eta sigma clock.time := …
```

**theorem** `ChatgptAudit.Clock045.required_state_clock_gap_positive` (proof elided · prova elidida)

```lean
theorem required_state_clock_gap_positive (b : SummableAmplitude) (eta : ℝ)
    (heta : 0 < eta) (hB : 0 < amplitudeMass b) :
    cancellingStateClock b eta (quarticMatchedRicci b eta / 4) -
        cancellingStateClock b eta 0 = quarticMatchedRicci b eta / 96 ∧
      0 < cancellingStateClock b eta (quarticMatchedRicci b eta / 4) -
        cancellingStateClock b eta 0 := …
```

### `TGLExt.StateClockMatchingControls` · v330 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/StateClockMatchingControls.lean)

**theorem** `ChatgptAudit.Clock040.clock_jet_ratio` (proof elided · prova elidida)

> The actual clock need only have the specified cubic jet.

```lean
theorem clock_jet_ratio {g : ℝ → ℝ} {lam : ℝ}
    (hj : Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 lam)) :
    Tendsto (fun t => g t/t) (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Clock040.clock_ratio_tendsto_zero` (proof elided · prova elidida)

```lean
theorem clock_ratio_tendsto_zero {g : ℝ → ℝ}
    (hr : Tendsto (fun t => g t/t) (𝓝[≠] 0) (𝓝 1)) :
    Tendsto g (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Clock040.clock_ratio_nonzero` (proof elided · prova elidida)

```lean
theorem clock_ratio_nonzero {g : ℝ → ℝ}
    (hr : Tendsto (fun t => g t/t) (𝓝[≠] 0) (𝓝 1)) :
    ∀ᶠ t in 𝓝[≠] (0:ℝ), g t ≠ 0 := …
```

**theorem** `ChatgptAudit.Clock040.clock_ratio_punctured` (proof elided · prova elidida)

```lean
theorem clock_ratio_punctured {g : ℝ → ℝ}
    (hr : Tendsto (fun t => g t/t) (𝓝[≠] 0) (𝓝 1)) :
    Tendsto g (𝓝[≠] 0) (𝓝[≠] 0) := …
```

**theorem** `ChatgptAudit.Clock040.clock_inverse_cubic_limit` (proof elided · prova elidida)

```lean
theorem clock_inverse_cubic_limit (f g : ℝ → ℝ) (a : ℝ)
    (hf : Tendsto (fun t => (f t-t)/t^3) (𝓝[≠] 0) (𝓝 a))
    (hg : Tendsto (fun t => g t/t) (𝓝[≠] 0) (𝓝 1))
    (hinv : ∀ᶠ t in 𝓝[≠] (0:ℝ), f (g t)=t) :
    Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 (-a)) := …
```

**theorem** `ChatgptAudit.Clock040.clock_jet_quadratic_change` (proof elided · prova elidida)

```lean
theorem clock_jet_quadratic_change {g : ℝ → ℝ} {lam : ℝ}
    (hj : Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 lam)) :
    Tendsto (fun t => ((g t)^2-t^2)/t^4) (𝓝[≠] 0) (𝓝 (2*lam)) := …
```

**theorem** `ChatgptAudit.Clock040.general_clock_quartic_transport` (proof elided · prova elidida)

```lean
theorem general_clock_quartic_transport (f g : ℝ → ℝ) (a C lam : ℝ)
    (hf : Tendsto (fun t => (f t-a*t^2)/t^4) (𝓝[≠] 0) (𝓝 C))
    (hj : Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 lam)) :
    Tendsto (fun t => (f (g t)-a*t^2)/t^4)
      (𝓝[≠] 0) (𝓝 (C+2*a*lam)) := …
```

**def** `ChatgptAudit.Clock040.actualClockStateAreaDefect`

```lean
def actualClockStateAreaDefect (b : SummableAmplitude) (eta s : ℝ)
    (g : ℝ → ℝ) (t : ℝ) : ℝ :=
  amplitudeEntropyIncrement b (g t) -
    eta*(geometricJacobiArea (quarticMatchedRicci b eta/2+s)
      (quarticMatchedRicci b eta/2-s) t-1)
```

**theorem** `ChatgptAudit.Clock040.actual_clock_state_area_limit` (proof elided · prova elidida)

```lean
theorem actual_clock_state_area_limit (b : SummableAmplitude) (eta s lam : ℝ)
    (g : ℝ → ℝ) (heta : eta ≠ 0)
    (hs : |s| < quarticMatchedRicci b eta/2)
    (hj : Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 lam)) :
    Tendsto (fun t => actualClockStateAreaDefect b eta s g t/t^4)
      (𝓝[≠] 0) (𝓝 (quarticMatchingCoefficient b eta s -
        2*lam*Real.log 2*amplitudeMass b)) := …
```

**theorem** `ChatgptAudit.Clock040.actual_clock_matching_requires_coefficient` (proof elided · prova elidida)

```lean
theorem actual_clock_matching_requires_coefficient (b : SummableAmplitude)
    (eta s lam : ℝ) (g : ℝ → ℝ) (heta : eta ≠ 0)
    (hB : 0 < amplitudeMass b) (hs : |s| < quarticMatchedRicci b eta/2)
    (hj : Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 lam))
    (hm : Tendsto (fun t => actualClockStateAreaDefect b eta s g t/t^4)
      (𝓝[≠] 0) (𝓝 0)) :
    lam=cancellingStateClock b eta s := …
```

**def** `ChatgptAudit.Clock040.oneSiteAmplitude`

```lean
def oneSiteAmplitude (k : ℝ) (hk : 0 ≤ k) (hb : k ≤ 1/12) : SummableAmplitude where
  value n := if n=0 then k else 0
  nonnegative n := by split_ifs <;> positivity
  bound n := by split_ifs <;> first | exact hb | norm_num
  summable := (hasSum_ite_eq (0:ℕ) k).summable
```

**theorem** `ChatgptAudit.Clock040.one_site_amplitude_mass` (proof elided · prova elidida)

```lean
theorem one_site_amplitude_mass (k : ℝ) (hk : 0 ≤ k) (hb : k ≤ 1/12) :
    amplitudeMass (oneSiteAmplitude k hk hb)=k := …
```

**theorem** `ChatgptAudit.Clock040.one_site_amplitude_square_mass` (proof elided · prova elidida)

```lean
theorem one_site_amplitude_square_mass (k : ℝ) (hk : 0 ≤ k) (hb : k ≤ 1/12) :
    amplitudeSquareMass (oneSiteAmplitude k hk hb)=k^2 := …
```

**theorem** `ChatgptAudit.Clock040.one_site_clock_excess` (proof elided · prova elidida)

```lean
theorem one_site_clock_excess (k eta s c : ℝ)
    (hk : 0 < k) (hb : k ≤ 1/12) :
    (1/2-c*k)-cancellingStateClock (oneSiteAmplitude k hk.le hb) eta s =
      k*(9/(8*Real.log 2)-c) +
      eta*((quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta)^2/12-s^2/6)/
        (2*Real.log 2*k) := …
```

**theorem** `ChatgptAudit.Clock040.one_site_clock_excess_positive` (proof elided · prova elidida)

```lean
theorem one_site_clock_excess_positive (k eta s c : ℝ)
    (hk : 0 < k) (hb : k ≤ 1/12) (heta : 0 < eta)
    (hc : c ≤ 3/16)
    (hs : |s| < quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2) :
    cancellingStateClock (oneSiteAmplitude k hk.le hb) eta s < 1/2-c*k := …
```

**theorem** `ChatgptAudit.Clock040.one_site_actual_clock_no_matching` (proof elided · prova elidida)

```lean
theorem one_site_actual_clock_no_matching (k eta s c : ℝ) (g : ℝ → ℝ)
    (hk : 0 < k) (hb : k ≤ 1/12) (heta : 0 < eta) (hc : c ≤ 3/16)
    (hs : |s| < quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2)
    (hj : Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 (1/2-c*k))) :
    ¬Tendsto (fun t => actualClockStateAreaDefect (oneSiteAmplitude k hk.le hb) eta s g t/t^4)
      (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_clock_no_fourth_matching` (proof elided · prova elidida)

```lean
theorem fisher_clock_no_fourth_matching (k eta s : ℝ)
    (hk : 0 < k) (hb : k ≤ 1/12) (heta : 0 < eta)
    (hs : |s| < quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2) :
    ¬Tendsto (fun t => actualClockStateAreaDefect (oneSiteAmplitude k hk.le hb)
      eta s (fisherOriginalTime k) t/t^4) (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Clock040.entropy_inverse_clock_cubic_limit` (proof elided · prova elidida)

```lean
theorem entropy_inverse_clock_cubic_limit (k : ℝ) (hk : k ≠ 0) (g : ℝ → ℝ)
    (hg : Tendsto (fun t => g t/t) (𝓝[≠] 0) (𝓝 1))
    (hinv : ∀ᶠ t in 𝓝[≠] (0:ℝ), entropyReadClock k (g t)=t) :
    Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 (1/2-k/8)) := …
```

**theorem** `ChatgptAudit.Clock040.entropy_inverse_clock_no_fourth_matching` (proof elided · prova elidida)

```lean
theorem entropy_inverse_clock_no_fourth_matching (k eta s : ℝ) (g : ℝ → ℝ)
    (hk : 0 < k) (hb : k ≤ 1/12) (heta : 0 < eta)
    (hs : |s| < quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2)
    (hg : Tendsto (fun t => g t/t) (𝓝[≠] 0) (𝓝 1))
    (hinv : ∀ᶠ t in 𝓝[≠] (0:ℝ), entropyReadClock k (g t)=t) :
    ¬Tendsto (fun t => actualClockStateAreaDefect (oneSiteAmplitude k hk.le hb)
      eta s g t/t^4) (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Clock040.required_clock_tidal_gap` (proof elided · prova elidida)

> Different tidal geometries with the same state and Ricci contraction require different clocks.

```lean
theorem required_clock_tidal_gap (b : SummableAmplitude) (eta : ℝ)
    (heta : eta ≠ 0) (hB : 0 < amplitudeMass b) :
    cancellingStateClock b eta (quarticMatchedRicci b eta/4) -
      cancellingStateClock b eta 0 = quarticMatchedRicci b eta/96 := …
```

**theorem** `ChatgptAudit.Clock040.no_clock_matching_two_tidal_geometries` (proof elided · prova elidida)

```lean
theorem no_clock_matching_two_tidal_geometries (b : SummableAmplitude)
    (eta lam : ℝ) (g : ℝ → ℝ) (heta : 0 < eta) (hB : 0 < amplitudeMass b)
    (hj : Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 lam)) :
    ¬(Tendsto (fun t => actualClockStateAreaDefect b eta 0 g t/t^4)
        (𝓝[≠] 0) (𝓝 0) ∧
      Tendsto (fun t => actualClockStateAreaDefect b eta (quarticMatchedRicci b eta/4) g t/t^4)
        (𝓝[≠] 0) (𝓝 0)) := …
```

**theorem** `ChatgptAudit.Clock040.single_control_coefficients` (proof elided · prova elidida)

```lean
theorem single_control_coefficients :
    (1/2-(3/16)*(1/24):ℝ)=63/128 ∧
      (1/2-(1/8)*(1/24):ℝ)=95/192 := …
```

**theorem** `ChatgptAudit.Clock040.actual_clock_quadratic_matching` (proof elided · prova elidida)

> Every clock with a cubic jet preserves the already matched quadratic limit.
> This is compatible with infinitesimal H3; it asserts no finite exact area law.

```lean
theorem actual_clock_quadratic_matching (b : SummableAmplitude) (eta s lam : ℝ)
    (g : ℝ → ℝ) (heta : eta ≠ 0)
    (hs : |s| < quarticMatchedRicci b eta/2)
    (hj : Tendsto (fun t => (g t-t)/t^3) (𝓝[≠] 0) (𝓝 lam)) :
    Tendsto (fun t => actualClockStateAreaDefect b eta s g t/t^2)
      (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Clock040.horizon_area_entropy_forces_defect` (proof elided · prova elidida)

> The canonical record's area_entropy field forces the finite defect to vanish
> when its entries are identified with these actual entropy and area increments.
> No heat flux is constructed or prescribed here.

```lean
theorem horizon_area_entropy_forces_defect (b : SummableAmplitude) (eta s t : ℝ)
    (g : ℝ → ℝ) (H : HorizonEquilibriumData) (heta : eta ≠ 0)
    (hG : H.G=1/(4*eta))
    (hS : H.dS=amplitudeEntropyIncrement b (g t))
    (hA : H.dA=geometricJacobiArea (quarticMatchedRicci b eta/2+s)
      (quarticMatchedRicci b eta/2-s) t-1) :
    actualClockStateAreaDefect b eta s g t=0 := …
```

**theorem** `ChatgptAudit.Clock040.exact_horizon_family_quartic_limit` (proof elided · prova elidida)

> A family of canonical H3 records with exact finite-increment identifications
> would imply fourth-order matching. The premise is stronger than infinitesimal H3.

```lean
theorem exact_horizon_family_quartic_limit (b : SummableAmplitude) (eta s : ℝ)
    (g : ℝ → ℝ) (H : ℝ → HorizonEquilibriumData) (heta : eta ≠ 0)
    (hH : ∀ᶠ t in 𝓝[≠] (0 : ℝ),
      (H t).G=1/(4*eta) ∧
      (H t).dS=amplitudeEntropyIncrement b (g t) ∧
      (H t).dA=geometricJacobiArea (quarticMatchedRicci b eta/2+s)
        (quarticMatchedRicci b eta/2-s) t-1) :
    Tendsto (fun t => actualClockStateAreaDefect b eta s g t/t^4)
      (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_clock_no_exact_horizon_family` (proof elided · prova elidida)

> No exact finite-increment H3 family has these one-site Fisher-clock entries.
> This excludes the specified finite equality, not H3 at infinitesimal order.

```lean
theorem fisher_clock_no_exact_horizon_family (k eta s : ℝ)
    (hk : 0 < k) (hb : k ≤ 1/12) (heta : 0 < eta)
    (hs : |s| < quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2) :
    ¬∃ H : ℝ → HorizonEquilibriumData, ∀ᶠ t in 𝓝[≠] (0 : ℝ),
      (H t).G=1/(4*eta) ∧
      (H t).dS=amplitudeEntropyIncrement (oneSiteAmplitude k hk.le hb)
        (fisherOriginalTime k t) ∧
      (H t).dA=geometricJacobiArea
        (quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2+s)
        (quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2-s) t-1 := …
```

**theorem** `ChatgptAudit.Clock040.entropy_inverse_no_exact_horizon_family` (proof elided · prova elidida)

> The same finite-equality obstruction holds for every normalized local right
> inverse of the entropy reading. Existence of that inverse remains a premise;
> neither this theorem nor its Fisher counterpart excludes infinitesimal H3.

```lean
theorem entropy_inverse_no_exact_horizon_family (k eta s : ℝ) (g : ℝ → ℝ)
    (hk : 0 < k) (hb : k ≤ 1/12) (heta : 0 < eta)
    (hs : |s| < quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2)
    (hg : Tendsto (fun t => g t/t) (𝓝[≠] 0) (𝓝 1))
    (hinv : ∀ᶠ t in 𝓝[≠] (0 : ℝ), entropyReadClock k (g t)=t) :
    ¬∃ H : ℝ → HorizonEquilibriumData, ∀ᶠ t in 𝓝[≠] (0 : ℝ),
      (H t).G=1/(4*eta) ∧
      (H t).dS=amplitudeEntropyIncrement (oneSiteAmplitude k hk.le hb) (g t) ∧
      (H t).dA=geometricJacobiArea
        (quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2+s)
        (quarticMatchedRicci (oneSiteAmplitude k hk.le hb) eta/2-s) t-1 := …
```

### `TGLExt.StateClockObstruction` · v330 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/StateClockObstruction.lean)

**theorem** `ChatgptAudit.Clock040.amplitude_profile_even` (proof elided · prova elidida)

> The profile is unchanged by reversing the external state parameter.

```lean
theorem amplitude_profile_even (b : SummableAmplitude) (t : ℝ) :
    amplitudeProfile b (-t) = amplitudeProfile b t := …
```

**theorem** `ChatgptAudit.Clock040.amplitude_state_even` (proof elided · prova elidida)

> Equality concerns the entire actual global vector state, not just its local weights.

```lean
theorem amplitude_state_even (b : SummableAmplitude) (t : ℝ) :
    amplitudeState b (-t) = amplitudeState b t := …
```

**theorem** `ChatgptAudit.Clock040.even_curve_reading_derivative_zero` (proof elided · prova elidida)

> An instantaneous scalar reading of an even curve has zero bilateral derivative,
>     whenever that derivative exists. No separate regularity of the reading is assumed.

```lean
theorem even_curve_reading_derivative_zero {α : Type*}
    (E : ℝ → α) (hE : ∀ t : ℝ, E (-t) = E t) (F : α → ℝ)
    {d : ℝ} (hd : HasDerivAt (fun t : ℝ => F (E t)) d 0) : d = 0 := …
```

**theorem** `ChatgptAudit.Clock040.instantaneous_state_clock_derivative_zero` (proof elided · prova elidida)

```lean
theorem instantaneous_state_clock_derivative_zero (b : SummableAmplitude)
    (F : ((TowerHilbert thirdThermalReference →L[ℂ]
      TowerHilbert thirdThermalReference) → ℂ) → ℝ)
    {d : ℝ} (hd : HasDerivAt (fun t : ℝ => F (amplitudeState b t)) d 0) :
    d = 0 := …
```

**theorem** `ChatgptAudit.Clock040.no_normalized_instantaneous_state_clock` (proof elided · prova elidida)

> This excludes a bilateral normalized clock of the instantaneous state alone.
>     It does not exclude an oriented branch or a reading of an entire history.

```lean
theorem no_normalized_instantaneous_state_clock (b : SummableAmplitude)
    (F : ((TowerHilbert thirdThermalReference →L[ℂ]
      TowerHilbert thirdThermalReference) → ℂ) → ℝ) :
    ¬ HasDerivAt (fun t : ℝ => F (amplitudeState b t)) 1 0 := …
```

**theorem** `ChatgptAudit.Clock040.amplitude_profile_flow_fixes_vector` (proof elided · prova elidida)

> The modular group of a fixed prepared profile fixes its prepared vector.

```lean
theorem amplitude_profile_flow_fixes_vector (b : SummableAmplitude) (u s : ℝ) :
    profileModularFlow thirdThermalReference (amplitudeProfile b u)
      (amplitude_profile_affinity_positive b u) s (amplitudeVector b u) =
      amplitudeVector b u := …
```

**theorem** `ChatgptAudit.Clock040.amplitude_profile_flow_stationary` (proof elided · prova elidida)

> Modular time evolves observables while preserving the state of the fixed profile.

```lean
theorem amplitude_profile_flow_stationary (b : SummableAmplitude) (u s : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference) :
    amplitudeState b u
      (profileFlowConjugation thirdThermalReference (amplitudeProfile b u)
        (amplitude_profile_affinity_positive b u) s A) =
      amplitudeState b u A := …
```

**theorem** `ChatgptAudit.Clock040.amplitude_state_site_mark` (proof elided · prova elidida)

> A site observable reads the changing weight of the already constructed state.

```lean
theorem amplitude_state_site_mark (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    amplitudeState b t (siteMark thirdThermalReference n) =
      ((1/3 - b.value n * regularParameter t : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Clock040.amplitude_state_not_initial` (proof elided · prova elidida)

> Any positive site amplitude distinguishes every nonzero state time from time zero.

```lean
theorem amplitude_state_not_initial (b : SummableAmplitude) (n : ℕ)
    (hn : 0 < b.value n) (t : ℝ) (ht : t ≠ 0) :
    amplitudeState b t ≠ amplitudeState b 0 := …
```

**theorem** `ChatgptAudit.Clock040.amplitude_state_eq_initial_time_zero` (proof elided · prova elidida)

```lean
theorem amplitude_state_eq_initial_time_zero (b : SummableAmplitude) (n : ℕ)
    (hn : 0 < b.value n) (t : ℝ)
    (heq : amplitudeState b t = amplitudeState b 0) : t = 0 := …
```

**theorem** `ChatgptAudit.Clock040.amplitude_modular_orbit_not_state` (proof elided · prova elidida)

> A noninitial state is not on the modular orbit of the initial state.

```lean
theorem amplitude_modular_orbit_not_state (b : SummableAmplitude) (n : ℕ)
    (hn : 0 < b.value n) (t : ℝ) (ht : t ≠ 0) (s : ℝ) :
    amplitudeState b t ≠
      (fun A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference =>
        amplitudeState b 0
          (profileFlowConjugation thirdThermalReference (amplitudeProfile b 0)
            (amplitude_profile_affinity_positive b 0) s A)) := …
```

**theorem** `ChatgptAudit.Clock040.no_normalized_modular_reparametrization` (proof elided · prova elidida)

> No time change with derivative one can turn the stationary modular orbit into
>     the nonzero amplitude curve, even when agreement is required only near zero.
>     Modular time is arbitrary here; stationarity does not select a cubic coefficient.

```lean
theorem no_normalized_modular_reparametrization (b : SummableAmplitude) (n : ℕ)
    (hn : 0 < b.value n) (tau sigma : ℝ → ℝ)
    (htau : HasDerivAt tau 1 0) :
    ¬ (∀ᶠ t : ℝ in 𝓝 0,
      amplitudeState b (tau t) =
        (fun A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference =>
          amplitudeState b 0
            (profileFlowConjugation thirdThermalReference (amplitudeProfile b 0)
              (amplitude_profile_affinity_positive b 0) (sigma t) A))) := …
```

**theorem** `ChatgptAudit.Clock040.zero_amplitude_curve_constant` (proof elided · prova elidida)

> The zero-amplitude curve is constant. Its reference remains the nonuniform
>     one-third profile, so this is not a tracial-limit assertion.

```lean
theorem zero_amplitude_curve_constant (t u : ℝ) :
    amplitudeState zeroAmplitude t = amplitudeState zeroAmplitude u := …
```

**theorem** `ChatgptAudit.Clock040.zero_amplitude_site_weight` (proof elided · prova elidida)

```lean
theorem zero_amplitude_site_weight (t : ℝ) (n : ℕ) :
    amplitudeState zeroAmplitude t (siteMark thirdThermalReference n) = (1/3 : ℂ) := …
```

**theorem** `ChatgptAudit.Clock040.zero_amplitude_site_weight_ne_half` (proof elided · prova elidida)

```lean
theorem zero_amplitude_site_weight_ne_half (t : ℝ) (n : ℕ) :
    amplitudeState zeroAmplitude t (siteMark thirdThermalReference n) ≠ (1/2 : ℂ) := …
```

### `TGLExt.SummableLikelihoodGenerator` · v330 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummableLikelihoodGenerator.lean)

**theorem** `ChatgptAudit.Cocycle030.factor_norm_closed` (proof elided · prova elidida)

```lean
theorem factor_norm_closed (P : SiteProfile) :
    IsClosed (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.Cocycle030.modular_conjugation_continuous` (proof elided · prova elidida)

```lean
theorem modular_conjugation_continuous (P : SiteProfile) (s : ℝ) :
    Continuous (modularConjugation P s) := …
```

**theorem** `ChatgptAudit.Cocycle030.state_norm_continuous` (proof elided · prova elidida)

```lean
theorem state_norm_continuous (P : SiteProfile) : Continuous (omegaState P) := …
```

**theorem** `ChatgptAudit.Cocycle030.centralizer_norm_closed` (proof elided · prova elidida)

```lean
theorem centralizer_norm_closed (P : SiteProfile) :
    IsClosed (omegaCentralizer P) := …
```

**theorem** `ChatgptAudit.Cocycle030.site_likelihood_mem_centralizer` (proof elided · prova elidida)

```lean
theorem site_likelihood_mem_centralizer (P : SiteProfile) (n : ℕ) (x : ℝ) :
    siteLikelihood P n x∈omegaCentralizer P := …
```

**def** `ChatgptAudit.Cocycle030.likelihoodTerm`

```lean
def likelihoodTerm (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  siteLikelihood thirdThermalReference n (b.value n*regularParameter t)
```

**def** `ChatgptAudit.Cocycle030.likelihoodPrefix`

```lean
def likelihoodPrefix (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  ∑ n∈Finset.range (N+1), likelihoodTerm b t n
```

**def** `ChatgptAudit.Cocycle030.likelihoodGenerator`

```lean
def likelihoodGenerator (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  ∑' n, likelihoodTerm b t n
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_argument_bounds` (proof elided · prova elidida)

```lean
theorem likelihood_argument_bounds (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    0 ≤ b.value n*regularParameter t ∧ b.value n*regularParameter t≤1/12 := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_term_bound` (proof elided · prova elidida)

```lean
theorem likelihood_term_bound (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    ‖likelihoodTerm b t n‖≤(6*regularParameter t)*b.value n := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_norm_summable` (proof elided · prova elidida)

```lean
theorem likelihood_norm_summable (b : SummableAmplitude) (t : ℝ) :
    Summable (fun n => ‖likelihoodTerm b t n‖) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_summable` (proof elided · prova elidida)

```lean
theorem likelihood_summable (b : SummableAmplitude) (t : ℝ) :
    Summable (likelihoodTerm b t) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_tendsto` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_tendsto (b : SummableAmplitude) (t : ℝ) :
    Tendsto (likelihoodPrefix b t) atTop (𝓝 (likelihoodGenerator b t)) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_generator_bound` (proof elided · prova elidida)

```lean
theorem likelihood_generator_bound (b : SummableAmplitude) (t : ℝ) :
    ‖likelihoodGenerator b t‖≤6*regularParameter t*amplitudeMass b := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_term_selfadjoint` (proof elided · prova elidida)

```lean
theorem likelihood_term_selfadjoint (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    IsSelfAdjoint (likelihoodTerm b t n) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_generator_selfadjoint` (proof elided · prova elidida)

```lean
theorem likelihood_generator_selfadjoint (b : SummableAmplitude) (t : ℝ) :
    IsSelfAdjoint (likelihoodGenerator b t) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_mem_factor` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_mem_factor (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    likelihoodPrefix b t N∈theFactorObject thirdThermalReference := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_generator_mem_factor` (proof elided · prova elidida)

```lean
theorem likelihood_generator_mem_factor (b : SummableAmplitude) (t : ℝ) :
    likelihoodGenerator b t∈theFactorObject thirdThermalReference := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_term_modular_fixed` (proof elided · prova elidida)

```lean
theorem likelihood_term_modular_fixed (b : SummableAmplitude) (t s : ℝ) (n : ℕ) :
    modularConjugation thirdThermalReference s (likelihoodTerm b t n)=likelihoodTerm b t n := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_modular_fixed` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_modular_fixed (b : SummableAmplitude) (t s : ℝ) (N : ℕ) :
    modularConjugation thirdThermalReference s (likelihoodPrefix b t N)=likelihoodPrefix b t N := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_generator_modular_fixed` (proof elided · prova elidida)

```lean
theorem likelihood_generator_modular_fixed (b : SummableAmplitude) (t s : ℝ) :
    modularConjugation thirdThermalReference s (likelihoodGenerator b t)=likelihoodGenerator b t := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_generator_zero` (proof elided · prova elidida)

```lean
theorem likelihood_generator_zero (b : SummableAmplitude) : likelihoodGenerator b 0=0 := …
```

