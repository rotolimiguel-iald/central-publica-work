<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 37 of 138 · parte 37 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_036.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_038.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.SummableNullIntegrability` · v330 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummableNullIntegrability.lean)

**def** `ChatgptAudit.Completion042.HasSummableNullRealization`

> Realization of the already computed summable response on the chosen flat
> background. The field w and the background remain inputs.

```lean
def HasSummableNullRealization (U : Set Coordinate4) (w : CovectorField4)
    (b : SummableAmplitude) : Prop :=
  ∃ T : TensorField4, SmoothMatrixOn U T ∧
    (∀ x ∈ U, (T x)ᵀ = T x) ∧
    (∀ x ∈ U, ∀ d, tensorQuad eta4 d = 0 →
      amplitudeResponse b (covectorRead (w x) d) = -Real.pi * tensorQuad (T x) d) ∧
    (∀ x ∈ U, ∀ j, tensorFieldDivergence flatMetric flatConnection T x j = 0)
```

**theorem** `ChatgptAudit.Completion042.amplitude_response_null_value_iff` (proof elided · prova elidida)

> The conversion factor is fixed by the existing summable response.

```lean
theorem amplitude_response_null_value_iff (b : SummableAmplitude) (frequency value : ℝ) :
    amplitudeResponse b frequency = -Real.pi * value ↔
      value = amplitudeCoupling b * frequency^2 := …
```

**theorem** `ChatgptAudit.Completion042.summable_coupling_positive` (proof elided · prova elidida)

```lean
theorem summable_coupling_positive (b : SummableAmplitude) (hb : 0 < amplitudeMass b) :
    0 < amplitudeCoupling b := …
```

**theorem** `ChatgptAudit.Completion042.summable_null_realization_iff` (proof elided · prova elidida)

```lean
theorem summable_null_realization_iff (U : Set Coordinate4) (w : CovectorField4)
    (b : SummableAmplitude) :
    HasSummableNullRealization U w b ↔
      HasConservedNullRealization U w (amplitudeCoupling b) := …
```

**theorem** `ChatgptAudit.Completion042.summable_null_realization_iff_potential` (proof elided · prova elidida)

```lean
theorem summable_null_realization_iff_potential (U : Set Coordinate4) (hU : IsOpen U)
    (w : CovectorField4) (b : SummableAmplitude)
    (hw : SmoothVectorOn U w) (hclosed : ClosedCovectorOn U w) :
    HasSummableNullRealization U w b ↔
      ∃ f : Coordinate4 → ℝ, ContDiffOn ℝ ∞ f U ∧
        ∀ x ∈ U, ∀ j, coordinatePartial f x j =
          -flatForce w (amplitudeCoupling b) x j := …
```

**theorem** `ChatgptAudit.Completion042.mixed_no_summable_null_realization` (proof elided · prova elidida)

> Every smooth symmetric conserved candidate is excluded, including all
> variable traces, for this field on a neighborhood of mixedPoint.

```lean
theorem mixed_no_summable_null_realization (U : Set Coordinate4) (hU : IsOpen U)
    (hpoint : mixedPoint ∈ U) (b : SummableAmplitude) (hb : 0 < amplitudeMass b) :
    ¬ HasSummableNullRealization U mixedCovector b := …
```

**theorem** `ChatgptAudit.Completion042.summable_entropy_limit_iff_response` (proof elided · prova elidida)

> The limiting coefficient is identified by the established entropy theorem,
> not by defining entropy in terms of a candidate tensor.

```lean
theorem summable_entropy_limit_iff_response (b : SummableAmplitude) (frequency value : ℝ) :
    Tendsto (fun t => amplitudeEntropyIncrement b (frequency*t) / t^2)
      (𝓝[<] 0) (𝓝 (-Real.pi * value)) ↔
        amplitudeResponse b frequency = -Real.pi * value := …
```

**theorem** `ChatgptAudit.Completion042.mixed_no_summable_entropy_limit` (proof elided · prova elidida)

> The obstruction stated directly for the actual summable entropy limits.

```lean
theorem mixed_no_summable_entropy_limit (U : Set Coordinate4) (hU : IsOpen U)
    (hpoint : mixedPoint ∈ U) (b : SummableAmplitude) (hb : 0 < amplitudeMass b) :
    ¬ ∃ T : TensorField4, SmoothMatrixOn U T ∧
      (∀ x ∈ U, (T x)ᵀ = T x) ∧
      (∀ x ∈ U, ∀ d, tensorQuad eta4 d = 0 →
        Tendsto (fun t => amplitudeEntropyIncrement b
          (covectorRead (mixedCovector x) d * t) / t^2)
          (𝓝[<] 0) (𝓝 (-Real.pi * tensorQuad (T x) d))) ∧
      (∀ x ∈ U, ∀ j, tensorFieldDivergence flatMetric flatConnection T x j = 0) := …
```

**theorem** `ChatgptAudit.Completion042.mixed_geometric_no_summable_realization` (proof elided · prova elidida)

> A nonzero summable profile already present in the library witnesses the
> nonvacuous amplitude regime of the obstruction.

```lean
theorem mixed_geometric_no_summable_realization (U : Set Coordinate4)
    (hU : IsOpen U) (hpoint : mixedPoint ∈ U) :
    ¬ HasSummableNullRealization U mixedCovector geometricAmplitude := …
```

**theorem** `ChatgptAudit.Completion042.growing_summable_null_response` (proof elided · prova elidida)

```lean
theorem growing_summable_null_response (b : SummableAmplitude) (x d : Coordinate4)
    (hd : tensorQuad eta4 d = 0) :
    amplitudeResponse b (covectorRead (growingTimeCovector x) d) =
      -Real.pi * tensorQuad
        (traceCompletedStress growingTimeCovector (amplitudeCoupling b)
          (growingTraceCorrection (amplitudeCoupling b)) x) d := …
```

**theorem** `ChatgptAudit.Completion042.growing_summable_null_realization` (proof elided · prova elidida)

> The growing field has an explicit conserved completion for every summable
> amplitude; its uncompleted representative alone was not conserved.

```lean
theorem growing_summable_null_realization (b : SummableAmplitude) :
    HasSummableNullRealization univ growingTimeCovector b := …
```

**theorem** `ChatgptAudit.Completion042.zero_amplitude_summable_null_realization` (proof elided · prova elidida)

> The zero response is realized by the zero tensor for every supplied field,
> without any regularity assumption on that field.

```lean
theorem zero_amplitude_summable_null_realization (U : Set Coordinate4) (w : CovectorField4) :
    HasSummableNullRealization U w zeroAmplitude := …
```

### `TGLExt.SummableRelativeQuartic` · v330 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SummableRelativeQuartic.lean)

**theorem** `ChatgptAudit.Quartic037.amplitude_relative_as_binary_sum` (proof elided · prova elidida)

```lean
theorem amplitude_relative_as_binary_sum (b : SummableAmplitude) (t : ℝ) :
    amplitudeRelativeEntropy b t = ∑' n, binaryRelativeAt (b.value n) t := …
```

**theorem** `ChatgptAudit.Quartic037.amplitude_relative_quartic_sum` (proof elided · prova elidida)

```lean
theorem amplitude_relative_quartic_sum (b : SummableAmplitude) (t : ℝ) :
    amplitudeRelativeEntropy b t / t ^ 4 =
      ∑' n, binaryRelativeAt (b.value n) t / t ^ 4 := …
```

**theorem** `ChatgptAudit.Quartic037.amplitude_relative_quartic_limit` (proof elided · prova elidida)

```lean
theorem amplitude_relative_quartic_limit (b : SummableAmplitude) :
    Tendsto (fun t : ℝ => amplitudeRelativeEntropy b t / t ^ 4)
      (𝓝[≠] 0) (𝓝 ((9 / 4) * amplitudeSquareMass b)) := …
```

**theorem** `ChatgptAudit.Quartic037.amplitude_entropy_quartic_identity` (proof elided · prova elidida)

```lean
theorem amplitude_entropy_quartic_identity (b : SummableAmplitude) (t : ℝ) (ht : t ≠ 0) :
    (amplitudeEntropyIncrement b t + Real.log 2 * amplitudeMass b * t ^ 2) / t ^ 4 =
      Real.log 2 * amplitudeMass b / (1 + t ^ 2) -
        amplitudeRelativeEntropy b t / t ^ 4 := …
```

**theorem** `ChatgptAudit.Quartic037.amplitude_entropy_quartic_limit` (proof elided · prova elidida)

```lean
theorem amplitude_entropy_quartic_limit (b : SummableAmplitude) :
    Tendsto
      (fun t : ℝ => (amplitudeEntropyIncrement b t +
        Real.log 2 * amplitudeMass b * t ^ 2) / t ^ 4)
      (𝓝[≠] 0)
      (𝓝 (Real.log 2 * amplitudeMass b - (9 / 4) * amplitudeSquareMass b)) := …
```

**theorem** `ChatgptAudit.Quartic037.amplitude_square_mass_le_mass_twelfth` (proof elided · prova elidida)

```lean
theorem amplitude_square_mass_le_mass_twelfth (b : SummableAmplitude) :
    amplitudeSquareMass b ≤ amplitudeMass b / 12 := …
```

### `TGLExt.TheLiftFiresOnThePeriodicTower` · v330 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheLiftFiresOnThePeriodicTower.lean)

**theorem** `TGLExt.the_lift_fires_on_the_periodic_tower` (proof elided · prova elidida)

> [KERNEL] ★★★ **O LEVANTAMENTO DISPARA na torre PERIODICA**: para todo perfil com
>     periodo comum `T` das fases locais e todo horizonte omega-invariante `h`, a esperanca
>     de Takesaki CONSTRUIDA (`periodicExpectationInput`) e covariante sobre o fator:
>     `Ad(h) ∘ E = E ∘ Ad(h)`. Antes desta pedra o antecedente `I : ExpectationInput P` de
>     `the_lift_on_the_tower` era hipotese; agora e termo.

```lean
theorem the_lift_fires_on_the_periodic_tower (T : ℝ) (hT : 0 < T)
    (hp : LocalPhasePeriod P T) (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P,
      adT h ((periodicExpectationInput P T hT hp).E A)
        = (periodicExpectationInput P T hT hp).E (adT h A) := …
```

**theorem** `TGLExt.the_lift_fires_on_the_stationary_tower` (proof elided · prova elidida)

> [KERNEL] ★★ o caso ESTACIONARIO nao tracial (`w(n) = p`, `p ≠ 1/2`): o periodo e
>     `2π/|log p − log(1−p)|` (o invariante T do fator de Powers, agora sem importacao).

```lean
theorem the_lift_fires_on_the_stationary_tower (p : ℝ) (hp : ∀ n, P.w n = p)
    (hne : p ≠ 1/2) (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P,
      adT h ((stationaryExpectationInput P p hp hne).E A)
        = (stationaryExpectationInput P p hp hne).E (adT h A) := …
```

**theorem** `TGLExt.the_lift_fires_on_the_tracial_tower` (proof elided · prova elidida)

> [KERNEL] ★ o caso TRACIAL (`w = 1/2`): `E = id`, a covariancia e imediata — registrada
>     para que os TRES habitantes construidos estejam sob o mesmo enunciado.

```lean
theorem the_lift_fires_on_the_tracial_tower (hp : ∀ n, P.w n = 1/2) (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P,
      adT h ((tracialExpectationInput P hp).E A)
        = (tracialExpectationInput P hp).E (adT h A) := …
```

**theorem** `TGLExt.every_expectation_on_the_periodic_tower_is_covariant` (proof elided · prova elidida)

> [KERNEL] ★★ **unicidade + covariancia**: QUALQUER habitante do contrato coincide com o
>     periodico sobre M (`the_expectation_is_unique`) e, portanto, e covariante por todo
>     horizonte — nao ha esperanca «alternativa» que escape ao levantamento.

```lean
theorem every_expectation_on_the_periodic_tower_is_covariant (T : ℝ) (hT : 0 < T)
    (hp : LocalPhasePeriod P T) (I : ExpectationInput P) (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P,
      I.E A = (periodicExpectationInput P T hT hp).E A ∧
        adT h (I.E A) = I.E (adT h A) := …
```

**theorem** `TGLExt.the_lift_on_the_aperiodic_tower_is_still_conditional` (proof elided · prova elidida)

> [KERNEL] ★ o que NAO se prova aqui, dito como enunciado condicional: para um perfil
>     SEM periodo comum o antecedente segue hipotese — a implicacao permanece a mesma.

```lean
theorem the_lift_on_the_aperiodic_tower_is_still_conditional (I : ExpectationInput P)
    (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P, adT h (I.E A) = I.E (adT h A) := …
```

**theorem** `TGLExt.response_covariant_on_the_periodic_tower` (proof elided · prova elidida)

> [KERNEL] ★★ **o funcional de resposta transporta covariante na torre** (a forma do G_μν global
>     condicional, agora com a esperanca CONSTRUIDA): se a fonte `K` preserva M e transporta covariante
>     por `h`, entao `E ∘ K` transporta covariante — o corolario `response_covariant` da face finita
>     (v143) sobe a torre para todo horizonte omega-invariante e todo perfil periodico.

```lean
theorem response_covariant_on_the_periodic_tower (T : ℝ) (hT : 0 < T)
    (hp : LocalPhasePeriod P T) (h : TowerHorizon P)
    (K : (TowerHilbert P →L[ℂ] TowerHilbert P) → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hKmem : ∀ A ∈ theFactorObject P, K A ∈ theFactorObject P)
    (hKcov : ∀ A ∈ theFactorObject P, adT h (K A) = K (adT h A)) :
    ∀ A ∈ theFactorObject P,
      adT h ((periodicExpectationInput P T hT hp).E (K A))
        = (periodicExpectationInput P T hT hp).E (K (adT h A)) := …
```

### `TGLExt.TheModularFlowIsAHorizon` · v330 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheModularFlowIsAHorizon.lean)

**def** `TGLExt.modularFlowCLM`

> o unitario `Delta^{it}` como operador limitado.

```lean
def modularFlowCLM (P : SiteProfile) (t : ℝ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  ((modularFlowUnitary P t).toContinuousLinearEquiv : TowerHilbert P →L[ℂ] TowerHilbert P)
```

**theorem** `TGLExt.modularFlowCLM_apply` (proof elided · prova elidida)

```lean
theorem modularFlowCLM_apply (t : ℝ) (x : TowerHilbert P) :
    modularFlowCLM P t x = modularFlow P t x := …
```

**theorem** `TGLExt.modularFlowCLM_mul` (proof elided · prova elidida)

```lean
theorem modularFlowCLM_mul (s t : ℝ) :
    modularFlowCLM P s * modularFlowCLM P t = modularFlowCLM P (s + t) := …
```

**theorem** `TGLExt.modularFlowCLM_zero` (proof elided · prova elidida)

```lean
theorem modularFlowCLM_zero : modularFlowCLM P 0 = 1 := …
```

**theorem** `TGLExt.modularFlowCLM_star` (proof elided · prova elidida)

> o adjunto de `Delta^{it}` e `Delta^{-it}` (isometria sobrejetiva).

```lean
theorem modularFlowCLM_star (t : ℝ) : star (modularFlowCLM P t) = modularFlowCLM P (-t) := …
```

**theorem** `TGLExt.modularConjugation_eq_sandwich` (proof elided · prova elidida)

```lean
theorem modularConjugation_eq_sandwich (t : ℝ) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    modularConjugation P t A = modularFlowCLM P t * A * star (modularFlowCLM P t) := …
```

**def** `TGLExt.modularHorizon`

> ★★★ [KERNEL] **o fluxo modular E um horizonte da torre** — unitario, normaliza M, preserva omega.

```lean
def modularHorizon (P : SiteProfile) (t : ℝ) : TowerHorizon P where
  U := modularFlowCLM P t
  unitary_left := by rw [modularFlowCLM_star, modularFlowCLM_mul, neg_add_cancel, modularFlowCLM_zero]
  unitary_right := by rw [modularFlowCLM_star, modularFlowCLM_mul, add_neg_cancel, modularFlowCLM_zero]
  normalizes := by
    intro A hA
    rw [← modularConjugation_eq_sandwich]
    exact (modularConjugation_preserves_factor P t A).mp hA
  normalizes_inv := by
    intro A hA
    have hst : modularFlowCLM P t = star (modularFlowCLM P (-t)) := by
      rw [modularFlowCLM_star, neg_neg]
    rw [modularFlowCLM_star, hst, ← modularConjugation_eq_sandwich]
    exact (modularConjugation_preserves_factor P (-t) A).mp hA
  preserves := by
    intro A _
    rw [← modularConjugation_eq_sandwich]
    exact modularConjugation_preserves_state t A
```

**theorem** `TGLExt.adT_modularHorizon` (proof elided · prova elidida)

```lean
theorem adT_modularHorizon (t : ℝ) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT (modularHorizon P t) A = modularConjugation P t A := …
```

**theorem** `TGLExt.periodic_expectation_commutes_with_modular_flow` (proof elided · prova elidida)

> ★★★★ [KERNEL] **a esperanca de Takesaki construida COMUTA com o fluxo modular** (perfil periodico):
>     `E (sigma_t A) = sigma_t (E A)` para todo A no fator — o levantamento do Lema 3 disparando num
>     horizonte CONCRETO e nao trivial.

```lean
theorem periodic_expectation_commutes_with_modular_flow (T : ℝ) (hT : 0 < T)
    (hp : LocalPhasePeriod P T) (t : ℝ) :
    ∀ A ∈ theFactorObject P,
      modularConjugation P t ((periodicExpectationInput P T hT hp).E A)
        = (periodicExpectationInput P T hT hp).E (modularConjugation P t A) := …
```

**theorem** `TGLExt.every_expectation_commutes_with_modular_flow` (proof elided · prova elidida)

> ★★ [KERNEL] o mesmo para QUALQUER habitante do contrato (unicidade): a esperanca de Takesaki,
>     seja qual for a sua construcao, comuta com o fluxo modular.

```lean
theorem every_expectation_commutes_with_modular_flow (I : ExpectationInput P) (t : ℝ) :
    ∀ A ∈ theFactorObject P,
      modularConjugation P t (I.E A) = I.E (modularConjugation P t A) := …
```

### `TGLExt.UnitaryStateDerivative` · v330 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitaryStateDerivative.lean)

**instance** `ChatgptAudit.Observable035.inst_UnitaryStateDerivative_normedAlgebra`

```lean
local instance inst_UnitaryStateDerivative_normedAlgebra (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `ChatgptAudit.Observable035.inst_UnitaryStateDerivative_scalarTower`

```lean
local instance inst_UnitaryStateDerivative_scalarTower (P : SiteProfile) : IsScalarTower ℚ ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**def** `ChatgptAudit.Observable035.omegaContinuous`

```lean
def omegaContinuous (P : SiteProfile) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) →L[ℂ] ℂ :=
  (innerSL ℂ (hOmega P)).comp (ContinuousLinearMap.apply ℂ (TowerHilbert P) (hOmega P))
```

**theorem** `ChatgptAudit.Observable035.omega_continuous_apply` (proof elided · prova elidida)

```lean
theorem omega_continuous_apply (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) : omegaContinuous P B=omegaState P B := …
```

**theorem** `ChatgptAudit.Observable035.bounded_phase_star` (proof elided · prova elidida)

```lean
theorem bounded_phase_star (P : SiteProfile) (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : IsSelfAdjoint A) (s : ℝ) :
    star (boundedPhase P A s)=boundedPhase P A (-s) := …
```

**theorem** `ChatgptAudit.Observable035.bounded_phase_mem_factor` (proof elided · prova elidida)

```lean
theorem bounded_phase_mem_factor (P : SiteProfile) (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A∈theFactorObject P) (s : ℝ) :
    boundedPhase P A s∈theFactorObject P := …
```

**def** `ChatgptAudit.Observable035.unitaryConjugation`

```lean
def unitaryConjugation (P : SiteProfile) (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (s : ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  star (boundedPhase P A s)*B*boundedPhase P A s
```

**theorem** `ChatgptAudit.Observable035.unitary_conjugation_derivative_zero` (proof elided · prova elidida)

```lean
theorem unitary_conjugation_derivative_zero (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : IsSelfAdjoint A) :
    HasDerivAt (unitaryConjugation P A B) (Complex.I • (B*A-A*B)) 0 := …
```

**theorem** `ChatgptAudit.Observable035.unitary_expectation_derivative_zero` (proof elided · prova elidida)

```lean
theorem unitary_expectation_derivative_zero (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : IsSelfAdjoint A) :
    HasDerivAt (fun s : ℝ => omegaState P (unitaryConjugation P A B s))
      (Complex.I*omegaState P (B*A-A*B)) 0 := …
```

**def** `ChatgptAudit.Observable035.operatorOrbit`

```lean
def operatorOrbit (P : SiteProfile) (A C : TowerHilbert P →L[ℂ] TowerHilbert P) (s t : ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  boundedPhase P A s*boundedPhase P C t
```

**def** `ChatgptAudit.Observable035.orbitExpectation`

```lean
def orbitExpectation (P : SiteProfile) (A C B : TowerHilbert P →L[ℂ] TowerHilbert P) (s t : ℝ) : ℂ :=
  omegaState P (star (operatorOrbit P A C s t)*B*operatorOrbit P A C s t)
```

**theorem** `ChatgptAudit.Observable035.orbit_unitary` (proof elided · prova elidida)

```lean
theorem orbit_unitary (P : SiteProfile) (A C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : IsSelfAdjoint A) (hC : IsSelfAdjoint C) (s t : ℝ) :
    operatorOrbit P A C s t∈unitary _ := …
```

**theorem** `ChatgptAudit.Observable035.orbit_mem_factor` (proof elided · prova elidida)

```lean
theorem orbit_mem_factor (P : SiteProfile) (A C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A∈theFactorObject P) (hC : C∈theFactorObject P) (s t : ℝ) :
    operatorOrbit P A C s t∈theFactorObject P := …
```

**theorem** `ChatgptAudit.Observable035.orbit_origin` (proof elided · prova elidida)

```lean
theorem orbit_origin (P : SiteProfile) (A C : TowerHilbert P →L[ℂ] TowerHilbert P) :
    operatorOrbit P A C 0 0=1 := …
```

**theorem** `ChatgptAudit.Observable035.orbit_expectation_origin` (proof elided · prova elidida)

```lean
theorem orbit_expectation_origin (P : SiteProfile)
    (A C B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    orbitExpectation P A C B 0 0=omegaState P B := …
```

**theorem** `ChatgptAudit.Observable035.orbit_expectation_first_derivative` (proof elided · prova elidida)

```lean
theorem orbit_expectation_first_derivative (P : SiteProfile)
    (A C B : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : IsSelfAdjoint A) :
    HasDerivAt (fun s : ℝ => orbitExpectation P A C B s 0)
      (Complex.I*omegaState P (B*A-A*B)) 0 := …
```

**theorem** `ChatgptAudit.Observable035.orbit_expectation_second_derivative` (proof elided · prova elidida)

```lean
theorem orbit_expectation_second_derivative (P : SiteProfile)
    (A C B : TowerHilbert P →L[ℂ] TowerHilbert P) (hC : IsSelfAdjoint C) :
    HasDerivAt (fun t : ℝ => orbitExpectation P A C B 0 t)
      (Complex.I*omegaState P (B*C-C*B)) 0 := …
```

**theorem** `ChatgptAudit.Observable035.orbit_vector_state` (proof elided · prova elidida)

```lean
theorem orbit_vector_state (P : SiteProfile)
    (A C B : TowerHilbert P →L[ℂ] TowerHilbert P) (s t : ℝ) :
    orbitExpectation P A C B s t=
      inner ℂ (operatorOrbit P A C s t (hOmega P)) (B (operatorOrbit P A C s t (hOmega P))) := …
```

**theorem** `ChatgptAudit.Observable035.orbit_vector_norm` (proof elided · prova elidida)

```lean
theorem orbit_vector_norm (P : SiteProfile) (A C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : IsSelfAdjoint A) (hC : IsSelfAdjoint C) (s t : ℝ) :
    ‖operatorOrbit P A C s t (hOmega P)‖=1 := …
```

**theorem** `ChatgptAudit.Observable035.orbit_expectation_one` (proof elided · prova elidida)

```lean
theorem orbit_expectation_one (P : SiteProfile) (A C : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : IsSelfAdjoint A) (hC : IsSelfAdjoint C) (s t : ℝ) :
    orbitExpectation P A C 1 s t=1 := …
```

**theorem** `ChatgptAudit.Observable035.orbit_expectation_nonnegative` (proof elided · prova elidida)

```lean
theorem orbit_expectation_nonnegative (P : SiteProfile)
    (A C B : TowerHilbert P →L[ℂ] TowerHilbert P) (hB : B.IsPositive) (s t : ℝ) :
    0≤(orbitExpectation P A C B s t).re := …
```

**theorem** `ChatgptAudit.Observable035.orbit_expectation_add` (proof elided · prova elidida)

```lean
theorem orbit_expectation_add (P : SiteProfile)
    (A C B D : TowerHilbert P →L[ℂ] TowerHilbert P) (s t : ℝ) :
    orbitExpectation P A C (B+D) s t=orbitExpectation P A C B s t+orbitExpectation P A C D s t := …
```

**theorem** `ChatgptAudit.Observable035.orbit_expectation_smul` (proof elided · prova elidida)

```lean
theorem orbit_expectation_smul (P : SiteProfile)
    (A C B : TowerHilbert P →L[ℂ] TowerHilbert P) (z : ℂ) (s t : ℝ) :
    orbitExpectation P A C (z • B) s t=z*orbitExpectation P A C B s t := …
```

**theorem** `ChatgptAudit.Observable035.orbit_expectation_sum` (proof elided · prova elidida)

```lean
theorem orbit_expectation_sum (P : SiteProfile)
    (A C : TowerHilbert P →L[ℂ] TowerHilbert P) {ι : Type} [Fintype ι]
    (B : ι → TowerHilbert P →L[ℂ] TowerHilbert P) (s t : ℝ) :
    orbitExpectation P A C (∑ i, B i) s t=∑ i, orbitExpectation P A C (B i) s t := …
```

### `TGLExt.AperiodicAveragePrefix` · v331 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AperiodicAveragePrefix.lean)

**theorem** `ChatgptAudit.Aperiodic046.period_average_prefix_vector` (proof elided · prova elidida)

> Projecting a finite-time average is exactly the local finite matrix average.

```lean
theorem period_average_prefix_vector (P : SiteProfile) (T : ℝ) (hT : 0 < T)
    (N : ℕ) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P N (periodAverage P T hT A) (hOmega P) =
      levelEmbeddingCLM P N (flowAverage P T N (expectationMatrix P N A)) := …
```

**theorem** `ChatgptAudit.Aperiodic046.period_average_prefix_omega_limit` (proof elided · prova elidida)

> Each finite cut of the time averages has the spectral-pinching limit.

```lean
theorem period_average_prefix_omega_limit (P : SiteProfile) (N : ℕ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    Tendsto
      (fun n : ℕ => towerExpectation P N
        (periodAverage P ((n : ℝ) + 1) (by positivity) A) (hOmega P))
      atTop (𝓝 (levelEmbedding P N
        (specExpect (towerW P N) (expectationMatrix P N A)))) := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_average_prefix_of_limit` (proof elided · prova elidida)

> A limit on Ω forces the exact prefix identity; existence of that limit is separate.

```lean
theorem aperiodic_average_prefix_of_limit (P : SiteProfile) (N : ℕ)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hlim : Tendsto
      (fun n : ℕ => periodAverage P ((n : ℝ) + 1) (by positivity) A (hOmega P))
      atTop (𝓝 (B (hOmega P)))) :
    towerExpectation P N B =
      towerPi P (specExpect (towerW P N) (expectationMatrix P N A)) := …
```

### `TGLExt.AperiodicCentralizerExpectation` · v331 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AperiodicCentralizerExpectation.lean)

**def** `ChatgptAudit.Aperiodic046.aperiodicExpectation`

> Choose the constructed strong limit on the factor; the contract ignores values outside it.

```lean
def aperiodicExpectation (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    TowerHilbert P →L[ℂ] TowerHilbert P := by
  classical
  exact if hA : A ∈ theFactorObject P then
    Classical.choose (aperiodic_average_operator P A hA)
  else 0
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_spec` (proof elided · prova elidida)

> Membership, norm bound, and strong convergence are proved by the operator construction.

```lean
theorem aperiodic_expectation_spec (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    aperiodicExpectation P A ∈ theFactorObject P ∧
      ‖aperiodicExpectation P A‖ ≤ ‖A‖ ∧
      ∀ v, Tendsto
        (fun n : ℕ => periodAverage P ((n : ℝ) + 1) (by positivity) A v)
        atTop (𝓝 (aperiodicExpectation P A v)) := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_prefix` (proof elided · prova elidida)

> The selected limit has the local pinching as every finite prefix.

```lean
theorem aperiodic_expectation_prefix (P : SiteProfile) (N : ℕ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    towerExpectation P N (aperiodicExpectation P A) =
      towerPi P (specExpect (towerW P N) (expectationMatrix P N A)) := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_into` (proof elided · prova elidida)

> The limit lies in the global centralizer, without a common local phase period.

```lean
theorem aperiodic_expectation_into (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    aperiodicExpectation P A ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_fixes` (proof elided · prova elidida)

> Every element of the centralizer is fixed by the constructed map.

```lean
theorem aperiodic_expectation_fixes (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ omegaCentralizer P) :
    aperiodicExpectation P A = A := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_ortho` (proof elided · prova elidida)

> The finite pinching orthogonalities pass to the GNS limit.

```lean
theorem aperiodic_expectation_ortho (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hB : B ∈ omegaCentralizer P) :
    omegaState P (star B * (A - aperiodicExpectation P A)) = 0 := …
```

**def** `ChatgptAudit.Aperiodic046.aperiodicExpectationInput`

> A constructed inhabitant for every admissible profile, including aperiodic ones.

```lean
def aperiodicExpectationInput (P : SiteProfile) : ExpectationInput P where
  E := aperiodicExpectation P
  into := aperiodic_expectation_into P
  fixes := aperiodic_expectation_fixes P
  ortho := fun A hA B hB => aperiodic_expectation_ortho P A B hA hB
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_contract_inhabited` (proof elided · prova elidida)

```lean
theorem aperiodic_contract_inhabited (P : SiteProfile) : Nonempty (ExpectationInput P) := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_contractive` (proof elided · prova elidida)

```lean
theorem aperiodic_expectation_contractive (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    ‖(aperiodicExpectationInput P).E A‖ ≤ ‖A‖ := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_idempotent` (proof elided · prova elidida)

```lean
theorem aperiodic_expectation_idempotent (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    (aperiodicExpectationInput P).E ((aperiodicExpectationInput P).E A) =
      (aperiodicExpectationInput P).E A := …
```

### `TGLExt.AperiodicPhaseAverage` · v331 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AperiodicPhaseAverage.lean)

**def** `ChatgptAudit.Aperiodic046.phaseAverage`

> The normalized interval average of one modular phase. No period is specified.

```lean
def phaseAverage (T r : ℝ) : ℂ :=
  T⁻¹ • (∫ t in (0 : ℝ)..T, modularPhase t r)
```

**theorem** `ChatgptAudit.Aperiodic046.phase_average_zero` (proof elided · prova elidida)

> The zero frequency survives every nondegenerate averaging interval.

```lean
theorem phase_average_zero (T : ℝ) (hT : T ≠ 0) :
    phaseAverage T 0 = 1 := …
```

**theorem** `ChatgptAudit.Aperiodic046.integral_phase_nonzero` (proof elided · prova elidida)

> An exact primitive for a nonzero frequency; no endpoint phase is assumed.

```lean
theorem integral_phase_nonzero (T r : ℝ) (hr : r ≠ 0) :
    (∫ t in (0 : ℝ)..T, modularPhase t r) =
      (modularPhase T r - 1) / ((r : ℂ) * Complex.I) := …
```

**theorem** `ChatgptAudit.Aperiodic046.phase_average_norm_le` (proof elided · prova elidida)

> The nonresonant average is bounded by an explicit inverse-length estimate.

```lean
theorem phase_average_norm_le (T r : ℝ) (hT : 0 < T) (hr : r ≠ 0) :
    ‖phaseAverage T r‖ ≤ T⁻¹ * (2 / |r|) := …
```

**theorem** `ChatgptAudit.Aperiodic046.phase_average_nonzero_limit` (proof elided · prova elidida)

> Cesaro cancellation at every nonzero real frequency.

```lean
theorem phase_average_nonzero_limit (r : ℝ) (hr : r ≠ 0) :
    Tendsto (fun n : ℕ => phaseAverage ((n : ℝ) + 1) r)
      atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.Aperiodic046.phase_average_limit` (proof elided · prova elidida)

> Resonant and nonresonant frequencies are handled without a common period.

```lean
theorem phase_average_limit (r : ℝ) :
    Tendsto (fun n : ℕ => phaseAverage ((n : ℝ) + 1) r)
      atTop (𝓝 (if r = 0 then 1 else 0)) := …
```

**def** `ChatgptAudit.Aperiodic046.flowAverage`

> The finite matrix average of the actual local modular flow.

```lean
def flowAverage (P : SiteProfile) (T : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  T⁻¹ • (∫ t in (0 : ℝ)..T, flowLevel P t N a)
```

**theorem** `ChatgptAudit.Aperiodic046.flow_average_entry` (proof elided · prova elidida)

```lean
theorem flow_average_entry (P : SiteProfile) (T : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (i j : chainIdx N) :
    flowAverage P T N a i j =
      phaseAverage T (Real.log (towerW P N i) - Real.log (towerW P N j)) *
        a i j := …
```

**theorem** `ChatgptAudit.Aperiodic046.flow_average_limit` (proof elided · prova elidida)

> The whole finite matrix converges to spectral pinching, including degenerate blocks.

```lean
theorem flow_average_limit (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Tendsto (fun n : ℕ => flowAverage P ((n : ℝ) + 1) N a)
      atTop (𝓝 (specExpect (towerW P N) a)) := …
```

**theorem** `ChatgptAudit.Aperiodic046.local_average_eq_embedding` (proof elided · prova elidida)

> The finite matrix average is exactly the average of its existing GNS image.

```lean
theorem local_average_eq_embedding (P : SiteProfile) (T : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    T⁻¹ • (∫ t in (0 : ℝ)..T, modularFlow P t (levelEmbedding P N a)) =
      levelEmbeddingCLM P N (flowAverage P T N a) := …
```

**theorem** `ChatgptAudit.Aperiodic046.local_average_limit` (proof elided · prova elidida)

> Local GNS vectors have an aperiodic Cesaro limit; this is not an expectation on M.

```lean
theorem local_average_limit (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Tendsto
      (fun n : ℕ => ((n : ℝ) + 1)⁻¹ •
        (∫ t in (0 : ℝ)..((n : ℝ) + 1),
          modularFlow P t (levelEmbedding P N a)))
      atTop (𝓝 (levelEmbedding P N (specExpect (towerW P N) a))) := …
```

### `TGLExt.AperiodicTowerLift` · v331 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AperiodicTowerLift.lean)

**theorem** `ChatgptAudit.Aperiodic046.the_lift_fires_on_the_aperiodic_tower` (proof elided · prova elidida)

> The lift now has a constructed expectation for every admissible profile.

```lean
theorem the_lift_fires_on_the_aperiodic_tower (P : SiteProfile) (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P,
      adT h ((aperiodicExpectationInput P).E A) =
        (aperiodicExpectationInput P).E (adT h A) := …
```

**theorem** `ChatgptAudit.Aperiodic046.every_expectation_on_the_general_tower_is_covariant` (proof elided · prova elidida)

> Every other inhabitant agrees on the factor and has the same covariance.

```lean
theorem every_expectation_on_the_general_tower_is_covariant (P : SiteProfile)
    (I : ExpectationInput P) (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P,
      I.E A = (aperiodicExpectationInput P).E A ∧
        adT h (I.E A) = I.E (adT h A) := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_agrees_periodic` (proof elided · prova elidida)

```lean
theorem aperiodic_expectation_agrees_periodic (P : SiteProfile)
    (T : ℝ) (hT : 0 < T) (hp : LocalPhasePeriod P T)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    (aperiodicExpectationInput P).E A = (periodicExpectationInput P T hT hp).E A := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_agrees_tracial` (proof elided · prova elidida)

```lean
theorem aperiodic_expectation_agrees_tracial (P : SiteProfile)
    (hp : ∀ n, P.w n = 1 / 2)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    (aperiodicExpectationInput P).E A = (tracialExpectationInput P hp).E A := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_expectation_commutes_with_modular_flow` (proof elided · prova elidida)

```lean
theorem aperiodic_expectation_commutes_with_modular_flow (P : SiteProfile) (t : ℝ) :
    ∀ A ∈ theFactorObject P,
      modularConjugation P t ((aperiodicExpectationInput P).E A) =
        (aperiodicExpectationInput P).E (modularConjugation P t A) := …
```

**theorem** `ChatgptAudit.Aperiodic046.response_covariant_on_the_general_tower` (proof elided · prova elidida)

> The response composition remains conditional on a factor-preserving covariant source.

```lean
theorem response_covariant_on_the_general_tower (P : SiteProfile) (h : TowerHorizon P)
    (K : (TowerHilbert P →L[ℂ] TowerHilbert P) → (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hKmem : ∀ A ∈ theFactorObject P, K A ∈ theFactorObject P)
    (hKcov : ∀ A ∈ theFactorObject P, adT h (K A) = K (adT h A)) :
    ∀ A ∈ theFactorObject P,
      adT h ((aperiodicExpectationInput P).E (K A)) =
        (aperiodicExpectationInput P).E (K (adT h A)) := …
```

### `TGLExt.AperiodicVectorAverage` · v331 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AperiodicVectorAverage.lean)

**def** `ChatgptAudit.Aperiodic046.modularAverageVector`

> A normalized interval average of the actual modular flow on Hilbert vectors.

```lean
def modularAverageVector (P : SiteProfile) (T : ℝ)
    (v : TowerHilbert P) : TowerHilbert P :=
  T⁻¹ • ∫ t in (0 : ℝ)..T, modularFlow P t v
```

**theorem** `ChatgptAudit.Aperiodic046.modular_average_vector_add` (proof elided · prova elidida)

```lean
theorem modular_average_vector_add (P : SiteProfile) (T : ℝ)
    (v w : TowerHilbert P) :
    modularAverageVector P T (v+w) =
      modularAverageVector P T v + modularAverageVector P T w := …
```

**theorem** `ChatgptAudit.Aperiodic046.modular_average_vector_smul` (proof elided · prova elidida)

```lean
theorem modular_average_vector_smul (P : SiteProfile) (T : ℝ)
    (c : ℂ) (v : TowerHilbert P) :
    modularAverageVector P T (c • v) = c • modularAverageVector P T v := …
```

**theorem** `ChatgptAudit.Aperiodic046.modular_average_vector_bound` (proof elided · prova elidida)

> This vector estimate, rather than an estimate only on AΩ, permits dense approximation.

```lean
theorem modular_average_vector_bound (P : SiteProfile) (T : ℝ) (hT : 0 < T)
    (v : TowerHilbert P) :
    ‖modularAverageVector P T v‖ ≤ ‖v‖ := …
```

**def** `ChatgptAudit.Aperiodic046.modularVectorAverage`

> The vector average as a complex continuous linear contraction.

```lean
def modularVectorAverage (P : SiteProfile) (T : ℝ) (hT : 0 < T) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  ({ toFun := modularAverageVector P T
     map_add' := modular_average_vector_add P T
     map_smul' := fun c v => modular_average_vector_smul P T c v } :
    TowerHilbert P →ₗ[ℂ] TowerHilbert P).mkContinuous 1
      (fun v => by
        change ‖modularAverageVector P T v‖ ≤ 1 * ‖v‖
        simpa only [one_mul] using modular_average_vector_bound P T hT v)
```

**theorem** `ChatgptAudit.Aperiodic046.modular_vector_average_apply` (proof elided · prova elidida)

```lean
theorem modular_vector_average_apply (P : SiteProfile) (T : ℝ) (hT : 0 < T)
    (v : TowerHilbert P) :
    modularVectorAverage P T hT v =
      T⁻¹ • ∫ t in (0 : ℝ)..T, modularFlow P t v := …
```

**theorem** `ChatgptAudit.Aperiodic046.modular_vector_average_norm_le_one` (proof elided · prova elidida)

```lean
theorem modular_vector_average_norm_le_one (P : SiteProfile) (T : ℝ) (hT : 0 < T) :
    ‖modularVectorAverage P T hT‖ ≤ 1 := …
```

**theorem** `ChatgptAudit.Aperiodic046.modular_vector_average_local_limit` (proof elided · prova elidida)

> Local convergence is spectral pinching, with no common phase period.

```lean
theorem modular_vector_average_local_limit (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Tendsto
      (fun n : ℕ => modularVectorAverage P ((n : ℝ)+1) (by positivity)
        (levelEmbedding P N a))
      atTop (𝓝 (levelEmbedding P N (specExpect (towerW P N) a))) := …
```

**theorem** `ChatgptAudit.Aperiodic046.modular_vector_average_cauchy` (proof elided · prova elidida)

> The uniform contraction bound extends Cauchy convergence from the dense pre-Hilbert space.

```lean
theorem modular_vector_average_cauchy (P : SiteProfile) (v : TowerHilbert P) :
    CauchySeq
      (fun n : ℕ => modularVectorAverage P ((n : ℝ)+1) (by positivity) v) := …
```

**theorem** `ChatgptAudit.Aperiodic046.modular_vector_average_limit_exists` (proof elided · prova elidida)

> The Hilbert limit is constructed by completeness for every vector.

```lean
theorem modular_vector_average_limit_exists (P : SiteProfile) (v : TowerHilbert P) :
    ∃ z : TowerHilbert P,
      Tendsto
        (fun n : ℕ => modularVectorAverage P ((n : ℝ)+1) (by positivity) v)
        atTop (𝓝 z) := …
```

**theorem** `ChatgptAudit.Aperiodic046.period_average_omega_eq_vector_average` (proof elided · prova elidida)

> Conjugation averages on Ω are exactly the vector averages of AΩ.

```lean
theorem period_average_omega_eq_vector_average (P : SiteProfile) (T : ℝ)
    (hT : 0 < T) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    periodAverage P T hT A (hOmega P) =
      modularVectorAverage P T hT (A (hOmega P)) := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_average_omega_limit` (proof elided · prova elidida)

> Aperiodic convergence on Ω follows without assuming A belongs to the factor.

```lean
theorem aperiodic_average_omega_limit (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    ∃ z : TowerHilbert P,
      Tendsto
        (fun n : ℕ => periodAverage P ((n : ℝ)+1) (by positivity) A (hOmega P))
        atTop (𝓝 z) := …
```

**theorem** `ChatgptAudit.Aperiodic046.aperiodic_average_operator` (proof elided · prova elidida)

> The limiting factor element and its strong convergence are conclusions.
> No expectation, periodicity, or operator limit is supplied as a hypothesis.

```lean
theorem aperiodic_average_operator (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    ∃ B : TowerHilbert P →L[ℂ] TowerHilbert P,
      B ∈ theFactorObject P ∧ ‖B‖ ≤ ‖A‖ ∧
      ∀ v : TowerHilbert P,
        Tendsto
          (fun n : ℕ => periodAverage P ((n : ℝ)+1) (by positivity) A v)
          atTop (𝓝 (B v)) := …
```

### `TGLExt.BoundedGraphOperator` · v331 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoundedGraphOperator.lean)

**def** `ChatgptAudit.Continuous049.boundedGraphParameter`

> The inverse of A on its range is linear; continuity is not assumed.

```lean
def boundedGraphParameter (A : E →L[ℂ] E) (hAi : Function.Injective A) :
    A.range →ₗ[ℂ] E :=
  (LinearEquiv.ofInjective A.toLinearMap hAi).symm.toLinearMap
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_parameter_apply` (proof elided · prova elidida)

```lean
theorem bounded_graph_parameter_apply (A : E →L[ℂ] E) (hAi : Function.Injective A)
    (x : A.range) :
    A (boundedGraphParameter A hAi x) = (x : E) := …
```

**def** `ChatgptAudit.Continuous049.boundedGraphOperator`

> The domain is exactly range A, which need not be the full Hilbert space.

```lean
def boundedGraphOperator (A B : E →L[ℂ] E) (hAi : Function.Injective A) :
    E →ₗ.[ℂ] E where
  domain := A.range
  toFun := B.toLinearMap.comp (boundedGraphParameter A hAi)
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_domain_iff` (proof elided · prova elidida)

```lean
theorem bounded_graph_domain_iff (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (x : E) :
    x ∈ (boundedGraphOperator A B hAi).domain ↔ ∃ h, A h = x := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_apply` (proof elided · prova elidida)

```lean
theorem bounded_graph_apply (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (x : (boundedGraphOperator A B hAi).domain) :
    boundedGraphOperator A B hAi x = B (boundedGraphParameter A hAi x) := …
```

**def** `ChatgptAudit.Continuous049.boundedGraphLift`

```lean
def boundedGraphLift (A B : E →L[ℂ] E) (hAi : Function.Injective A) (h : E) :
    (boundedGraphOperator A B hAi).domain :=
  ⟨A h, ⟨h, rfl⟩⟩
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_lift_coe` (proof elided · prova elidida)

```lean
theorem bounded_graph_lift_coe (A B : E →L[ℂ] E) (hAi : Function.Injective A) (h : E) :
    (boundedGraphLift A B hAi h : E) = A h := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_parameter_lift` (proof elided · prova elidida)

```lean
theorem bounded_graph_parameter_lift (A B : E →L[ℂ] E)
    (hAi : Function.Injective A) (h : E) :
    boundedGraphParameter A hAi (boundedGraphLift A B hAi h) = h := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_lift_apply` (proof elided · prova elidida)

```lean
theorem bounded_graph_lift_apply (A B : E →L[ℂ] E) (hAi : Function.Injective A) (h : E) :
    boundedGraphOperator A B hAi (boundedGraphLift A B hAi h) = B h := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_param_iff` (proof elided · prova elidida)

```lean
theorem bounded_graph_param_iff (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (x y : E) :
    (x,y) ∈ (boundedGraphOperator A B hAi).graph ↔ ∃ h, A h = x ∧ B h = y := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_equation_iff` (proof elided · prova elidida)

> The reverse implication constructs its parameter as Ax+By.

```lean
theorem bounded_graph_equation_iff (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (hcomm : A * B = B * A) (hsum : A * A + B * B = 1) (x y : E) :
    (x,y) ∈ (boundedGraphOperator A B hAi).graph ↔ B x = A y := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_domain_dense` (proof elided · prova elidida)

> Density uses A*=A and injectivity, not a bounded inverse of A.

```lean
theorem bounded_graph_domain_dense [CompleteSpace E] (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (hA : IsSelfAdjoint A) :
    Dense ((boundedGraphOperator A B hAi).domain : Set E) := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_closed` (proof elided · prova elidida)

> Closedness is a closed relation in the ordinary product topology.

```lean
theorem bounded_graph_closed (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (hcomm : A * B = B * A) (hsum : A * A + B * B = 1) :
    (boundedGraphOperator A B hAi).IsClosed := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_selfadjoint_inner` (proof elided · prova elidida)

```lean
theorem bounded_graph_selfadjoint_inner [CompleteSpace E] (A : E →L[ℂ] E)
    (hA : IsSelfAdjoint A) (x y : E) :
    inner ℂ (A x) y = inner ℂ x (A y) := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_formal_adjoint` (proof elided · prova elidida)

```lean
theorem bounded_graph_formal_adjoint [CompleteSpace E] (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) (hcomm : A * B = B * A) :
    (boundedGraphOperator A B hAi).IsFormalAdjoint (boundedGraphOperator A B hAi) := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_selfadjoint` (proof elided · prova elidida)

> Maximality is proved using the actual densely defined Mathlib adjoint.

```lean
theorem bounded_graph_selfadjoint [CompleteSpace E] (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (hcomm : A * B = B * A) (hsum : A * A + B * B = 1) :
    IsSelfAdjoint (boundedGraphOperator A B hAi) := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_positive` (proof elided · prova elidida)

> The bounded-pair inequality yields positivity on the constructed domain.

```lean
theorem bounded_graph_positive (A B : E →L[ℂ] E) (hAi : Function.Injective A)
    (hpos : ∀ h : E, 0 ≤ (inner ℂ (A h) (B h)).re)
    (x : (boundedGraphOperator A B hAi).domain) :
    0 ≤ (inner ℂ (x : E) (boundedGraphOperator A B hAi x)).re := …
```

### `TGLExt.BoundedGraphStandardSubspace` · v331 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoundedGraphStandardSubspace.lean)

**def** `ChatgptAudit.Continuous049.boundedGraphTomita`

> The anti-linear operator JT on the exact domain of the graph operator T.

```lean
def boundedGraphTomita (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) :
    (boundedGraphOperator A B hAi).domain →ₛₗ[starRingEnd ℂ] H :=
  J.toLinearEquiv.toLinearMap.comp (boundedGraphOperator A B hAi).toFun
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_tomita_apply` (proof elided · prova elidida)

```lean
theorem bounded_graph_tomita_apply (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (x : (boundedGraphOperator A B hAi).domain) :
    boundedGraphTomita A B hAi J x = J (B (boundedGraphParameter A hAi x)) := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_tomita_lift` (proof elided · prova elidida)

```lean
theorem bounded_graph_tomita_lift (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJB : ∀ h, J (B h) = A (J h)) (h : H) :
    boundedGraphTomita A B hAi J (boundedGraphLift A B hAi h) = A (J h) := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_tomita_maps_domain` (proof elided · prova elidida)

```lean
theorem bounded_graph_tomita_maps_domain (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJB : ∀ h, J (B h) = A (J h))
    (x : (boundedGraphOperator A B hAi).domain) :
    boundedGraphTomita A B hAi J x ∈ (boundedGraphOperator A B hAi).domain := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_tomita_involutive` (proof elided · prova elidida)

```lean
theorem bounded_graph_tomita_involutive (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J)
    (hJB : ∀ h, J (B h) = A (J h)) (x : (boundedGraphOperator A B hAi).domain) :
    boundedGraphTomita A B hAi J
      ⟨boundedGraphTomita A B hAi J x, bounded_graph_tomita_maps_domain A B hAi J hJB x⟩
        = (x : H) := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_tomita_closed` (proof elided · prova elidida)

```lean
theorem bounded_graph_tomita_closed (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (hcomm : A * B = B * A) (hsum : A * A + B * B = 1)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J) :
    IsClosed (Set.range (fun x : (boundedGraphOperator A B hAi).domain =>
      ((x : H), boundedGraphTomita A B hAi J x))) := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_graph_J_tomita` (proof elided · prova elidida)

```lean
theorem bounded_graph_J_tomita (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J)
    (x : (boundedGraphOperator A B hAi).domain) :
    J (boundedGraphTomita A B hAi J x) = boundedGraphOperator A B hAi x := …
```

**def** `ChatgptAudit.Continuous049.boundedGraphStandardSubspace`

> A concrete standard subspace obtained from the bounded graph data.

```lean
def boundedGraphStandardSubspace [CompleteSpace H]
    (A B : H →L[ℂ] H) (hAi : Function.Injective A) (hA : IsSelfAdjoint A)
    (hcomm : A * B = B * A) (hsum : A * A + B * B = 1)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (hJ : Function.Involutive J)
    (hJB : ∀ h, J (B h) = A (J h)) : StandardSubspace H :=
  closedAntilinearStandardSubspace
    (boundedGraphOperator A B hAi).domain (boundedGraphTomita A B hAi J)
    (bounded_graph_tomita_closed A B hAi hcomm hsum J hJ)
    (bounded_graph_tomita_maps_domain A B hAi J hJB)
    (bounded_graph_tomita_involutive A B hAi J hJ hJB)
    (bounded_graph_domain_dense A B hAi hA)
```

### `TGLExt.BoundedOmegaLimit` · v331 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoundedOmegaLimit.lean)

**theorem** `ChatgptAudit.Aperiodic046.omega_limit_on_local` (proof elided · prova elidida)

> Convergence on the cyclic vector propagates to each local right orbit.

```lean
theorem omega_limit_on_local (P : SiteProfile)
    (C : ℕ → TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : ∀ n, C n ∈ theFactorObject P)
    (z : TowerHilbert P)
    (hz : Tendsto (fun n => C n (hOmega P)) atTop (𝓝 z))
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Tendsto
      (fun n => C n ((tof P N a : TowerPre P) : TowerHilbert P))
      atTop (𝓝 (rTowerPi P a z)) := …
```

**theorem** `ChatgptAudit.Aperiodic046.bounded_local_cauchy` (proof elided · prova elidida)

> A common operator bound extends local Cauchy convergence to every Hilbert vector.

```lean
theorem bounded_local_cauchy (P : SiteProfile)
    (C : ℕ → TowerHilbert P →L[ℂ] TowerHilbert P)
    (bound : ℝ) (hbound : 0 ≤ bound)
    (hnorm : ∀ n, ‖C n‖ ≤ bound)
    (hlocal : ∀ w : TowerPre P,
      CauchySeq (fun n => C n (w : TowerHilbert P)))
    (v : TowerHilbert P) :
    CauchySeq (fun n => C n v) := …
```

**theorem** `ChatgptAudit.Aperiodic046.strong_limit_commutes` (proof elided · prova elidida)

> Strong limits preserve a fixed commutation relation, without a norm limit.

```lean
theorem strong_limit_commutes (P : SiteProfile)
    (C : ℕ → TowerHilbert P →L[ℂ] TowerHilbert P)
    (B Y : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hlim : ∀ v, Tendsto (fun n => C n v) atTop (𝓝 (B v)))
    (hcomm : ∀ n, Y * C n = C n * Y) :
    Y * B = B * Y := …
```

**theorem** `ChatgptAudit.Aperiodic046.factor_mem_of_strong_limit` (proof elided · prova elidida)

> Membership in the factor passes to a strong limit through its defining bicommutant.

```lean
theorem factor_mem_of_strong_limit (P : SiteProfile)
    (C : ℕ → TowerHilbert P →L[ℂ] TowerHilbert P)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmem : ∀ n, C n ∈ theFactorObject P)
    (hlim : ∀ v, Tendsto (fun n => C n v) atTop (𝓝 (B v))) :
    B ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Aperiodic046.bounded_omega_limit_lift` (proof elided · prova elidida)

> Construct a bounded operator in the factor from a bounded sequence and its limit on Ω.
> The strong limit and the operator itself are conclusions, not inputs.

```lean
theorem bounded_omega_limit_lift (P : SiteProfile)
    (C : ℕ → TowerHilbert P →L[ℂ] TowerHilbert P)
    (bound : ℝ) (hbound : 0 ≤ bound)
    (hmem : ∀ n, C n ∈ theFactorObject P)
    (hnorm : ∀ n, ‖C n‖ ≤ bound)
    (z : TowerHilbert P)
    (hz : Tendsto (fun n => C n (hOmega P)) atTop (𝓝 z)) :
    ∃ B : TowerHilbert P →L[ℂ] TowerHilbert P,
      B ∈ theFactorObject P ∧ ‖B‖ ≤ bound ∧ B (hOmega P) = z ∧
      ∀ v, Tendsto (fun n => C n v) atTop (𝓝 (B v)) := …
```

**theorem** `ChatgptAudit.Aperiodic046.omega_lift_unique` (proof elided · prova elidida)

> The constructed factor element is uniquely determined by its value on Ω.

```lean
theorem omega_lift_unique (P : SiteProfile)
    (B D : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hB : B ∈ theFactorObject P) (hD : D ∈ theFactorObject P)
    (z : TowerHilbert P) (hBz : B (hOmega P) = z) (hDz : D (hOmega P) = z) :
    B = D := …
```

### `TGLExt.ClosedAntilinearStandardSubspace` · v331 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ClosedAntilinearStandardSubspace.lean)

**def** `ChatgptAudit.Continuous049.fixedRealSubmodule`

> Fixed vectors of a partially defined antilinear map, as a real submodule.

```lean
def fixedRealSubmodule : Submodule ℝ H where
  carrier := {x | ∃ hx : x ∈ D, S ⟨x, hx⟩ = x}
  zero_mem' := ⟨D.zero_mem, map_zero S⟩
  add_mem' := by
    rintro x y ⟨hx, hSx⟩ ⟨hy, hSy⟩
    refine ⟨D.add_mem hx hy, ?_⟩
    change S (⟨x, hx⟩ + ⟨y, hy⟩) = x + y
    rw [map_add, hSx, hSy]
  smul_mem' := by
    rintro c x ⟨hx, hSx⟩
    refine ⟨D.smul_mem (c : ℂ) hx, ?_⟩
    change S ((c : ℂ) • (⟨x, hx⟩ : D)) = c • x
    rw [map_smulₛₗ, hSx]
    simp
```

**theorem** `ChatgptAudit.Continuous049.mem_fixedRealSubmodule_iff` (proof elided · prova elidida)

```lean
theorem mem_fixedRealSubmodule_iff (x : H) :
    x ∈ fixedRealSubmodule D S ↔ ∃ hx : x ∈ D, S ⟨x, hx⟩ = x := …
```

**theorem** `ChatgptAudit.Continuous049.fixedRealSubmodule_closed` (proof elided · prova elidida)

```lean
theorem fixedRealSubmodule_closed
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H), S x)))) :
    IsClosed (fixedRealSubmodule D S : Set H) := …
```

**def** `ChatgptAudit.Continuous049.fixedClosedSubmodule`

> Closed real fixed space; only closedness of the partial graph is used here.

```lean
def fixedClosedSubmodule
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H), S x)))) :
    ClosedSubmodule ℝ H :=
  ⟨fixedRealSubmodule D S, fixedRealSubmodule_closed D S hclosed⟩
```

**def** `ChatgptAudit.Continuous049.domainConjugation`

> Regard S as a semilinear endomorphism of its invariant domain.

```lean
def domainConjugation (hmaps : ∀ x : D, S x ∈ D) : D →ₛₗ[starRingEnd ℂ] D where
  toFun x := ⟨S x, hmaps x⟩
  map_add' x y := Subtype.ext (map_add S x y)
  map_smul' c x := Subtype.ext (map_smulₛₗ S c x)
```

**theorem** `ChatgptAudit.Continuous049.domainConjugation_involutive` (proof elided · prova elidida)

```lean
theorem domainConjugation_involutive
    (hmaps : ∀ x : D, S x ∈ D)
    (hinv : ∀ x : D, S ⟨S x, hmaps x⟩ = (x : H)) :
    Function.Involutive (domainConjugation D S hmaps) := …
```

**theorem** `ChatgptAudit.Continuous049.domain_fixed_decomposition` (proof elided · prova elidida)

```lean
theorem domain_fixed_decomposition
    (hmaps : ∀ x : D, S x ∈ D)
    (hinv : ∀ x : D, S ⟨S x, hmaps x⟩ = (x : H)) (x : D) :
    ∃ h k : H, h ∈ fixedRealSubmodule D S ∧ k ∈ fixedRealSubmodule D S ∧
      (x : H) = h + I • k ∧ S x = h - I • k := …
```

**theorem** `ChatgptAudit.Continuous049.mem_domain_iff_fixed_sum` (proof elided · prova elidida)

```lean
theorem mem_domain_iff_fixed_sum
    (hmaps : ∀ x : D, S x ∈ D)
    (hinv : ∀ x : D, S ⟨S x, hmaps x⟩ = (x : H)) (x : H) :
    x ∈ D ↔ ∃ h k : H, h ∈ fixedRealSubmodule D S ∧
      k ∈ fixedRealSubmodule D S ∧ x = h + I • k := …
```

**theorem** `ChatgptAudit.Continuous049.fixed_sum_tomita` (proof elided · prova elidida)

```lean
theorem fixed_sum_tomita (h k : H)
    (hh : h ∈ fixedRealSubmodule D S) (hk : k ∈ fixedRealSubmodule D S) :
    S ⟨h + I • k, D.add_mem hh.choose (D.smul_mem I hk.choose)⟩ = h - I • k := …
```

**theorem** `ChatgptAudit.Continuous049.fixed_subspace_separating` (proof elided · prova elidida)

```lean
theorem fixed_subspace_separating
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H), S x)))) :
    fixedClosedSubmodule D S hclosed ⊓ (fixedClosedSubmodule D S hclosed).mulI = ⊥ := …
```

**theorem** `ChatgptAudit.Continuous049.fixed_subspace_cyclic` (proof elided · prova elidida)

```lean
theorem fixed_subspace_cyclic
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H), S x))))
    (hmaps : ∀ x : D, S x ∈ D)
    (hinv : ∀ x : D, S ⟨S x, hmaps x⟩ = (x : H))
    (hdense : Dense (D : Set H)) :
    fixedClosedSubmodule D S hclosed ⊔ (fixedClosedSubmodule D S hclosed).mulI = ⊤ := …
```

**def** `ChatgptAudit.Continuous049.closedAntilinearStandardSubspace`

> A closed, densely defined antilinear involution determines its real standard subspace.

```lean
def closedAntilinearStandardSubspace
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H), S x))))
    (hmaps : ∀ x : D, S x ∈ D)
    (hinv : ∀ x : D, S ⟨S x, hmaps x⟩ = (x : H))
    (hdense : Dense (D : Set H)) : StandardSubspace H where
  toClosedSubmodule := fixedClosedSubmodule D S hclosed
  IsSeparating := fixed_subspace_separating D S hclosed
  IsCyclic := fixed_subspace_cyclic D S hclosed hmaps hinv hdense
```

### `TGLExt.ContinuousModularDomain` · v331 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuousModularDomain.lean)

**def** `ChatgptAudit.Continuous049.continuousModularOperator`

> The very same partial operator defined by the bounded graph coordinates.

```lean
def continuousModularOperator (c : ℝ) : SpectralHilbert →ₗ.[ℂ] SpectralHilbert :=
  boundedGraphOperator (spectralA c) (spectralB c) (spectralA_injective c)
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_domain_dense` (proof elided · prova elidida)

```lean
theorem continuous_modular_domain_dense (c : ℝ) :
    Dense ((continuousModularOperator c).domain : Set SpectralHilbert) := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_closed` (proof elided · prova elidida)

```lean
theorem continuous_modular_closed (c : ℝ) : (continuousModularOperator c).IsClosed := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_selfadjoint` (proof elided · prova elidida)

```lean
theorem continuous_modular_selfadjoint (c : ℝ) : IsSelfAdjoint (continuousModularOperator c) := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_positive` (proof elided · prova elidida)

```lean
theorem continuous_modular_positive (c : ℝ) (f : (continuousModularOperator c).domain) :
    0 ≤ (inner ℂ (f : SpectralHilbert) (continuousModularOperator c f)).re := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_graph_iff` (proof elided · prova elidida)

> Equality of the graph with multiplication by exp(-cξ), in L² equivalence classes.

```lean
theorem continuous_modular_graph_iff (c : ℝ) (f g : SpectralHilbert) :
    (f,g) ∈ (continuousModularOperator c).graph ↔
      g =ᵐ[volume] fun x => (Real.exp (-c * x) : ℂ) * f x := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_apply_ae` (proof elided · prova elidida)

```lean
theorem continuous_modular_apply_ae (c : ℝ) (f : (continuousModularOperator c).domain) :
    continuousModularOperator c f =ᵐ[volume]
      fun x => (Real.exp (-c * x) : ℂ) * (f : SpectralHilbert) x := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_domain_iff` (proof elided · prova elidida)

> Domain membership is proved equivalent to the integrability of the weighted function.

```lean
theorem continuous_modular_domain_iff (c : ℝ) (f : SpectralHilbert) :
    f ∈ (continuousModularOperator c).domain ↔
      MemLp (fun x => (Real.exp (-c * x) : ℂ) * f x) 2 (volume : Measure ℝ) := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_weight_fiber_subsingleton` (proof elided · prova elidida)

```lean
theorem continuous_weight_fiber_subsingleton (c : ℝ) (hc : c ≠ 0) (z : ℂ) :
    ({x : ℝ | (Real.exp (-c * x) : ℂ) = z} : Set ℝ).Subsingleton := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_weight_fiber_null` (proof elided · prova elidida)

> Every eigenvalue fiber is null, including for arbitrary complex candidate eigenvalues.

```lean
theorem continuous_weight_fiber_null (c : ℝ) (hc : c ≠ 0) (z : ℂ) :
    (volume : Measure ℝ) {x : ℝ | (Real.exp (-c * x) : ℂ) = z} = 0 := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_no_eigen` (proof elided · prova elidida)

```lean
theorem continuous_modular_no_eigen (c : ℝ) (hc : c ≠ 0) (z : ℂ)
    (f : (continuousModularOperator c).domain)
    (hf : continuousModularOperator c f = z • (f : SpectralHilbert)) :
    (f : SpectralHilbert) = 0 := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_zero_graph` (proof elided · prova elidida)

> At c=0 the construction is the identity, with its full domain.

```lean
theorem continuous_modular_zero_graph (f : SpectralHilbert) :
    (f,f) ∈ (continuousModularOperator 0).graph := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_zero_domain` (proof elided · prova elidida)

```lean
theorem continuous_modular_zero_domain : (continuousModularOperator 0).domain = ⊤ := …
```

**theorem** `ChatgptAudit.Continuous049.continuous_modular_zero_apply` (proof elided · prova elidida)

```lean
theorem continuous_modular_zero_apply (f : (continuousModularOperator 0).domain) :
    continuousModularOperator 0 f = (f : SpectralHilbert) := …
```

### `TGLExt.ContinuousModularMultipliers` · v331 · 45 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuousModularMultipliers.lean)

> Concrete bounded multipliers on Lebesgue L².
> No identification with a spacetime action or a functional-calculus modular phase is assumed.

**abbrev** `ChatgptAudit.Continuous049.SpectralHilbert`

```lean
abbrev SpectralHilbert := Lp ℂ 2 (volume : Measure ℝ)
```

**def** `ChatgptAudit.Continuous049.spectralWeightA`

> The positive bounded graph coordinate.

```lean
def spectralWeightA (c x : ℝ) : ℝ :=
  Real.exp (c * x / 2) / Real.sqrt (Real.exp (c * x) + Real.exp (-c * x))
```

**def** `ChatgptAudit.Continuous049.spectralWeightB`

> The second bounded graph coordinate.

```lean
def spectralWeightB (c x : ℝ) : ℝ :=
  Real.exp (-c * x / 2) / Real.sqrt (Real.exp (c * x) + Real.exp (-c * x))
```

**theorem** `ChatgptAudit.Continuous049.spectral_weight_den_pos` (proof elided · prova elidida)

```lean
theorem spectral_weight_den_pos (c x : ℝ) :
    0 < Real.sqrt (Real.exp (c * x) + Real.exp (-c * x)) := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightA_pos` (proof elided · prova elidida)

```lean
theorem spectral_weightA_pos (c x : ℝ) : 0 < spectralWeightA c x := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightB_pos` (proof elided · prova elidida)

```lean
theorem spectral_weightB_pos (c x : ℝ) : 0 < spectralWeightB c x := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weight_square_sum` (proof elided · prova elidida)

```lean
theorem spectral_weight_square_sum (c x : ℝ) :
    spectralWeightA c x ^ 2 + spectralWeightB c x ^ 2 = 1 := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightA_le_one` (proof elided · prova elidida)

```lean
theorem spectral_weightA_le_one (c x : ℝ) : spectralWeightA c x ≤ 1 := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightB_le_one` (proof elided · prova elidida)

```lean
theorem spectral_weightB_le_one (c x : ℝ) : spectralWeightB c x ≤ 1 := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightA_norm_le_one` (proof elided · prova elidida)

```lean
theorem spectral_weightA_norm_le_one (c x : ℝ) : ‖spectralWeightA c x‖ ≤ 1 := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightB_norm_le_one` (proof elided · prova elidida)

```lean
theorem spectral_weightB_norm_le_one (c x : ℝ) : ‖spectralWeightB c x‖ ≤ 1 := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightA_continuous` (proof elided · prova elidida)

```lean
theorem spectral_weightA_continuous (c : ℝ) : Continuous (spectralWeightA c) := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightB_continuous` (proof elided · prova elidida)

```lean
theorem spectral_weightB_continuous (c : ℝ) : Continuous (spectralWeightB c) := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weight_reflection` (proof elided · prova elidida)

```lean
theorem spectral_weight_reflection (c x : ℝ) :
    spectralWeightA c (-x) = spectralWeightB c x := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weightB_reflection` (proof elided · prova elidida)

```lean
theorem spectral_weightB_reflection (c x : ℝ) :
    spectralWeightB c (-x) = spectralWeightA c x := …
```

**theorem** `ChatgptAudit.Continuous049.spectral_weight_ratio` (proof elided · prova elidida)

```lean
theorem spectral_weight_ratio (c x : ℝ) :
    spectralWeightB c x = Real.exp (-c * x) * spectralWeightA c x := …
```

**def** `ChatgptAudit.Continuous049.boundedSpectralWeight`

> A bounded measurable weight regarded as an L∞ vector.

```lean
def boundedSpectralWeight (w : ℝ → ℝ) (hw : Continuous w) (hb : ∀ x, ‖w x‖ ≤ 1) :
    Lp ℂ ∞ (volume : Measure ℝ) :=
  (memLp_top_of_bound (Complex.continuous_ofReal.comp hw).aestronglyMeasurable 1
    (Eventually.of_forall fun x => by simpa only [Function.comp_apply, Complex.norm_real] using hb x)).toLp _
```

**theorem** `ChatgptAudit.Continuous049.bounded_spectral_weight_ae` (proof elided · prova elidida)

```lean
theorem bounded_spectral_weight_ae (w : ℝ → ℝ) (hw : Continuous w)
    (hb : ∀ x, ‖w x‖ ≤ 1) :
    boundedSpectralWeight w hw hb =ᵐ[volume] fun x => (w x : ℂ) := …
```

**def** `ChatgptAudit.Continuous049.boundedSpectralMultiplier`

> Multiplication is constructed through the L∞ × L² Hölder map.

```lean
def boundedSpectralMultiplier (w : ℝ → ℝ) (hw : Continuous w)
    (hb : ∀ x, ‖w x‖ ≤ 1) : SpectralHilbert →L[ℂ] SpectralHilbert :=
  (ContinuousLinearMap.lsmul ℂ ℂ).holderL volume ∞ 2 2
    (boundedSpectralWeight w hw hb)
```

**theorem** `ChatgptAudit.Continuous049.bounded_spectral_multiplier_ae` (proof elided · prova elidida)

```lean
theorem bounded_spectral_multiplier_ae (w : ℝ → ℝ) (hw : Continuous w)
    (hb : ∀ x, ‖w x‖ ≤ 1) (f : SpectralHilbert) :
    boundedSpectralMultiplier w hw hb f =ᵐ[volume] fun x => (w x : ℂ) * f x := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_spectral_multiplier_norm` (proof elided · prova elidida)

```lean
theorem bounded_spectral_multiplier_norm (w : ℝ → ℝ) (hw : Continuous w)
    (hb : ∀ x, ‖w x‖ ≤ 1) (f : SpectralHilbert) :
    ‖boundedSpectralMultiplier w hw hb f‖ ≤ ‖f‖ := …
```

**theorem** `ChatgptAudit.Continuous049.bounded_spectral_multiplier_selfadjoint` (proof elided · prova elidida)

```lean
theorem bounded_spectral_multiplier_selfadjoint (w : ℝ → ℝ) (hw : Continuous w)
    (hb : ∀ x, ‖w x‖ ≤ 1) : IsSelfAdjoint (boundedSpectralMultiplier w hw hb) := …
```

**def** `ChatgptAudit.Continuous049.spectralA`

```lean
def spectralA (c : ℝ) : SpectralHilbert →L[ℂ] SpectralHilbert :=
  boundedSpectralMultiplier (spectralWeightA c) (spectral_weightA_continuous c)
    (spectral_weightA_norm_le_one c)
```

**def** `ChatgptAudit.Continuous049.spectralB`

```lean
def spectralB (c : ℝ) : SpectralHilbert →L[ℂ] SpectralHilbert :=
  boundedSpectralMultiplier (spectralWeightB c) (spectral_weightB_continuous c)
    (spectral_weightB_norm_le_one c)
```

**theorem** `ChatgptAudit.Continuous049.spectralA_ae` (proof elided · prova elidida)

```lean
theorem spectralA_ae (c : ℝ) (f : SpectralHilbert) :
    spectralA c f =ᵐ[volume] fun x => (spectralWeightA c x : ℂ) * f x := …
```

**theorem** `ChatgptAudit.Continuous049.spectralB_ae` (proof elided · prova elidida)

```lean
theorem spectralB_ae (c : ℝ) (f : SpectralHilbert) :
    spectralB c f =ᵐ[volume] fun x => (spectralWeightB c x : ℂ) * f x := …
```

**theorem** `ChatgptAudit.Continuous049.spectralA_norm_le` (proof elided · prova elidida)

```lean
theorem spectralA_norm_le (c : ℝ) (f : SpectralHilbert) : ‖spectralA c f‖ ≤ ‖f‖ := …
```

**theorem** `ChatgptAudit.Continuous049.spectralB_norm_le` (proof elided · prova elidida)

```lean
theorem spectralB_norm_le (c : ℝ) (f : SpectralHilbert) : ‖spectralB c f‖ ≤ ‖f‖ := …
```

**theorem** `ChatgptAudit.Continuous049.spectralA_selfadjoint` (proof elided · prova elidida)

```lean
theorem spectralA_selfadjoint (c : ℝ) : IsSelfAdjoint (spectralA c) := …
```

**theorem** `ChatgptAudit.Continuous049.spectralB_selfadjoint` (proof elided · prova elidida)

```lean
theorem spectralB_selfadjoint (c : ℝ) : IsSelfAdjoint (spectralB c) := …
```

**theorem** `ChatgptAudit.Continuous049.spectralAB_commute` (proof elided · prova elidida)

```lean
theorem spectralAB_commute (c : ℝ) : spectralA c * spectralB c = spectralB c * spectralA c := …
```

**theorem** `ChatgptAudit.Continuous049.spectralAB_square_sum` (proof elided · prova elidida)

```lean
theorem spectralAB_square_sum (c : ℝ) :
    spectralA c * spectralA c + spectralB c * spectralB c = 1 := …
```

**theorem** `ChatgptAudit.Continuous049.spectralA_injective` (proof elided · prova elidida)

```lean
theorem spectralA_injective (c : ℝ) : Function.Injective (spectralA c) := …
```

**theorem** `ChatgptAudit.Continuous049.spectralAB_quadratic_nonneg` (proof elided · prova elidida)

```lean
theorem spectralAB_quadratic_nonneg (c : ℝ) (h : SpectralHilbert) :
    0 ≤ (inner ℂ (spectralA c h) (spectralB c h)).re := …
```

**def** `ChatgptAudit.Continuous049.spectralScalarConjugation`

> Scalar conjugation as a continuous semilinear map.

```lean
def spectralScalarConjugation : ℂ →SL[starRingEnd ℂ] ℂ where
  toFun := star
  map_add' := star_add
  map_smul' a z := by simp [smul_eq_mul]
  cont := continuous_star
```

**def** `ChatgptAudit.Continuous049.spectralReflection`

> Reflection on the real spectral variable preserves Lebesgue measure.

```lean
def spectralReflection : SpectralHilbert →ₗᵢ[ℂ] SpectralHilbert :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun x : ℝ => -x) (Measure.measurePreserving_neg volume)
```

**def** `ChatgptAudit.Continuous049.spectralJMap`

> Conjugation followed by reflection, before bundling its inverse.

```lean
def spectralJMap : SpectralHilbert →SL[starRingEnd ℂ] SpectralHilbert :=
  (spectralScalarConjugation.compLpL 2 volume).comp spectralReflection.toContinuousLinearMap
```

**theorem** `ChatgptAudit.Continuous049.spectralJMap_ae` (proof elided · prova elidida)

```lean
theorem spectralJMap_ae (f : SpectralHilbert) :
    spectralJMap f =ᵐ[volume] fun x => star (f (-x)) := …
```

**theorem** `ChatgptAudit.Continuous049.spectralJMap_involutive` (proof elided · prova elidida)

```lean
theorem spectralJMap_involutive : Function.Involutive spectralJMap := …
```

**theorem** `ChatgptAudit.Continuous049.spectralJMap_norm` (proof elided · prova elidida)

```lean
theorem spectralJMap_norm (f : SpectralHilbert) : ‖spectralJMap f‖ = ‖f‖ := …
```

**def** `ChatgptAudit.Continuous049.spectralJ`

> The concrete antiunitary Jf(ξ)=conj(f(-ξ)).

```lean
def spectralJ : SpectralHilbert ≃ₛₗᵢ[starRingEnd ℂ] SpectralHilbert where
  toLinearEquiv :=
    { spectralJMap.toLinearMap with
      invFun := spectralJMap
      left_inv := spectralJMap_involutive
      right_inv := spectralJMap_involutive }
  norm_map' := spectralJMap_norm
```

**theorem** `ChatgptAudit.Continuous049.spectralJ_ae` (proof elided · prova elidida)

```lean
theorem spectralJ_ae (f : SpectralHilbert) :
    spectralJ f =ᵐ[volume] fun x => star (f (-x)) := …
```

**theorem** `ChatgptAudit.Continuous049.spectralJ_involutive` (proof elided · prova elidida)

```lean
theorem spectralJ_involutive : Function.Involutive spectralJ := …
```

**theorem** `ChatgptAudit.Continuous049.spectralJA_eq_BJ` (proof elided · prova elidida)

```lean
theorem spectralJA_eq_BJ (c : ℝ) (f : SpectralHilbert) :
    spectralJ (spectralA c f) = spectralB c (spectralJ f) := …
```

**theorem** `ChatgptAudit.Continuous049.spectralJB_eq_AJ` (proof elided · prova elidida)

```lean
theorem spectralJB_eq_AJ (c : ℝ) (f : SpectralHilbert) :
    spectralJ (spectralB c f) = spectralA c (spectralJ f) := …
```

