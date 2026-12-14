<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 68 of 138 · parte 68 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_067.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_069.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.O16.PhotonWitness` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PhotonWitness.lean)

> # Testemunha AQFT especifica RIGIDA   [KERNEL/CONDITIONAL]   witness_constructed = TRUE desde v135 (TGLExt/WedgeNet: theSpecificAQFTWitness; nesta v23 era false)
>
> v23 -- RIGIDIFICACAO (interface = luz = (forma = conteudo)).
>
> A versao v22 desta estrutura era uma lista de campos `: Prop` (forma SEM conteudo):
> trivialmente habitavel (`Region := Unit`, tudo `True`), como o controle negativo
> `TGL/ProbeTrivial.lean` PROVOU ao compilar. `Nonempty` daquele tipo era VACUO.
> (O original frouxo esta preservado em `SpecificAQFTWitness.lean.bak_v22_loose`.)
>
> Nesta versao a testemunha e' o CONTEUDO CARREGANDO A PROVA DE QUE E' A FORMA:
>
>     W  ~  Sigma_{x : Conteudo} Realiza(x, Forma)
>
>   [DATA]          massa `m`, espaco de Hilbert `H`, rede `net : regioes -> vN-algebras`,
>                   vacuo `vac`, translacoes `U` -- o conteudo fisico-matematico concreto.
>   [KERNEL-RIGID]  cada obrigacao e' uma PROPOSICAO CONCRETA sobre esses dados
>                   (isotonia, localidade em separacao tipo-espaco de Minkowski,
>                   covariancia por translacao, vacuo invariante/ciclico/separador,
>                   nao-abelianidade da cunha). Preencher exige matematica real.
>   [EXTERNAL-KNOWN / OPEN]  o residuo modular NAO-enunciavel na mathlib de hoje
>                   (tipo III_1, Bisognano--Wichmann, core de Takesaki, afiliacao de
>                   H_3L, projecao espectral do zero, traco canonico, covariancia de
>                   Poincare de P_F) fica QUARENTENADO em `TGLWitnessModularObligations`,
>                   nomeado campo a campo -- nunca `axiom`, nunca escondido.
>                   Formaliza-lo E' parte do teorema aberto.
>
>   -- No inhabitant of TGLSpecificAQFTWitness is constructed in v23.
>   -- ERRATA v304 (ao lado): desde a v135, TGLExt.theSpecificAQFTWitness O HABITA
>   -- (WedgeNet). O aberto que resta e a realizacao modular (TGLModularRealization).
>
> O criterio de rigidez e' MEDIDO, nao declarado: `TGL/ProbeTrivial.lean` (o habitante
> trivial da versao frouxa) DEVE deixar de compilar contra esta estrutura. Nenhum
> `sorry`/`axiom` aqui.

**def** `ORDEM016.Photon.SpecificAQFT.minkowskiSq`

> Forma quadratica de Minkowski em `ℝ^{1,3}`, assinatura `(+,-,-,-)`. [DATA/geometria]

```lean
def minkowskiSq (v : Fin 4 → ℝ) : ℝ :=
  v 0 ^ 2 - v 1 ^ 2 - v 2 ^ 2 - v 3 ^ 2
```

**def** `ORDEM016.Photon.SpecificAQFT.SpacelikeSep`

> Separacao tipo-espaco entre regioes: todo par de pontos e' spacelike.

```lean
def SpacelikeSep (O₁ O₂ : Set (Fin 4 → ℝ)) : Prop :=
  ∀ x ∈ O₁, ∀ y ∈ O₂, minkowskiSq (x - y) < 0
```

**def** `ORDEM016.Photon.SpecificAQFT.rightWedge`

> Cunha direita de Rindler: `|x⁰| < x¹`.

```lean
def rightWedge : Set (Fin 4 → ℝ) := {x | |x 0| < x 1}
```

**def** `ORDEM016.Photon.SpecificAQFT.leftWedge`

> Cunha esquerda: `|x⁰| < -x¹` (reflexao da direita).

```lean
def leftWedge : Set (Fin 4 → ℝ) := {x | |x 0| < -(x 1)}
```

**def** `ORDEM016.Photon.SpecificAQFT.translate`

> Translacao de uma regiao por `a`.

```lean
def translate (a : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) : Set (Fin 4 → ℝ) :=
  (fun x => x + a) '' O
```

**theorem** `ORDEM016.Photon.SpecificAQFT.wedges_spacelike` (proof elided · prova elidida)

> [KERNEL, incondicional] As duas cunhas sao tipo-espaco separadas -- geometria
>     de Minkowski provada pelo kernel, nao assumida.

```lean
theorem wedges_spacelike : SpacelikeSep rightWedge leftWedge := …
```

**structure** `ORDEM016.Photon.SpecificAQFT.TGLSpecificAQFTWitness`

> A testemunha AQFT especifica RIGIDA: o conteudo (rede de von Neumann sobre
>     `ℝ^{1,3}`, vacuo, translacoes, massa) acompanhado das provas de que ele
>     realiza a forma. NENHUMA instancia e' construida em v23.

```lean
structure TGLSpecificAQFTWitness where
  -- [DATA] o conteudo fisico-matematico concreto
  /-- massa do campo escalar livre (dado fisico do modelo v21-A) -/
  m : ℝ
  /-- espaco de Hilbert do setor de vacuo -/
  H : Type
  [instNormed : NormedAddCommGroup H]
  [instInner : InnerProductSpace ℂ H]
  [instComplete : CompleteSpace H]
  /-- a rede local: regioes de `ℝ^{1,3}` → algebras de von Neumann em `B(H)` -/
  net : Set (Fin 4 → ℝ) → VonNeumannAlgebra H
  /-- o vetor de vacuo -/
  vac : H
  /-- representacao das translacoes de `ℝ^{1,3}` -/
  U : (Fin 4 → ℝ) → (H →L[ℂ] H)
  -- [KERNEL-RIGID] forma = conteudo: proposicoes concretas sobre os dados
  helicity : ℤ
  peso_do_nome : 0 < m ∨ helicity ≠ 0
  vac_norm : ‖vac‖ = 1
  /-- isotonia (Haag--Kastler): regiao maior, algebra maior -/
  isotony : ∀ O₁ O₂ : Set (Fin 4 → ℝ), O₁ ⊆ O₂ →
    (net O₁ : Set (H →L[ℂ] H)) ⊆ (net O₂ : Set (H →L[ℂ] H))
  /-- localidade (Haag--Kastler): observaveis em regioes tipo-espaco comutam -/
  locality : ∀ O₁ O₂ : Set (Fin 4 → ℝ), SpacelikeSep O₁ O₂ →
    ∀ a ∈ net O₁, ∀ b ∈ net O₂, Commute a b
  /-- grupo de translacoes: identidade, aditividade, unitariedade -/
  U_zero : U 0 = 1
  U_add : ∀ v w : Fin 4 → ℝ, U (v + w) = U v * U w
  U_star : ∀ v : Fin 4 → ℝ, star (U v) = U (-v)
  /-- covariancia por translacao da rede -/
  covariance : ∀ (a : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) (x : H →L[ℂ] H),
    x ∈ net O ↔ U a * x * U (-a) ∈ net (translate a O)
  /-- o vacuo e' invariante por translacao -/
  vac_invariant : ∀ a : Fin 4 → ℝ, U a vac = vac
  /-- a algebra da cunha e' nao-abeliana (exclui degenerados comutativos) -/
  wedge_nonabelian : ∃ a ∈ net rightWedge, ∃ b ∈ net rightWedge, a * b ≠ b * a
  /-- [EXTERNAL-KNOWN: Reeh--Schlieder, aqui ENUNCIADO concretamente]
      o vacuo e' ciclico para a algebra da cunha -/
  vac_cyclic_wedge :
    Dense ((Submodule.span ℂ
      ((fun T : H →L[ℂ] H => T vac) '' (net rightWedge : Set (H →L[ℂ] H))) :
        Submodule ℂ H) : Set H)
  /-- [EXTERNAL-KNOWN: Reeh--Schlieder] o vacuo e' separador para a cunha -/
  vac_separating_wedge : ∀ a ∈ net rightWedge, (a : H →L[ℂ] H) vac = 0 → a = 0
```

**theorem** `ORDEM016.Photon.SpecificAQFT.wedge_locality` (proof elided · prova elidida)

> [KERNEL, condicional a `W` -- e aqui `W` e' USADO de verdade] Localidade das
>     cunhas: toda observavel da cunha direita comuta com toda da esquerda, pela
>     localidade de `W` aplicada ao teorema geometrico `wedges_spacelike`.

```lean
theorem wedge_locality (W : TGLSpecificAQFTWitness) :
    ∀ a ∈ W.net rightWedge, ∀ b ∈ W.net leftWedge, Commute a b := …
```

### `TGLExt.O16.PolarMinimalPeriod_v2` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PolarMinimalPeriod_v2.lean)

**def** `ChatgptAudit.PolarPeriod016.AngularQuotientFaithful`

> Equality on the circle is exactly equality modulo P*Z. This is the
> descent-and-injectivity criterion for the angular quotient, not a definition
> of the value of the period.

```lean
def AngularQuotientFaithful (kappa period : ℝ) : Prop :=
  ∀ t u : ℝ, Circle.exp (kappa*t) = Circle.exp (kappa*u) ↔
    ∃ n : ℤ, t = u + (n : ℝ)*period
```

**theorem** `ChatgptAudit.PolarPeriod016.faithful_period_forces_one_turn` (proof elided · prova elidida)

```lean
theorem faithful_period_forces_one_turn {kappa period : ℝ} (hk : kappa ≠ 0)
    (h : AngularQuotientFaithful kappa period) :
    kappa*period = 2*Real.pi ∨ kappa*period = -(2*Real.pi) := …
```

**theorem** `ChatgptAudit.PolarPeriod016.one_turn_gives_faithful_period` (proof elided · prova elidida)

```lean
theorem one_turn_gives_faithful_period {kappa period : ℝ} (hk : kappa ≠ 0)
    (hp : kappa*period = 2*Real.pi ∨ kappa*period = -(2*Real.pi)) :
    AngularQuotientFaithful kappa period := …
```

**theorem** `ChatgptAudit.PolarPeriod016.faithful_period_iff` (proof elided · prova elidida)

```lean
theorem faithful_period_iff {kappa period : ℝ} (hk : kappa ≠ 0) :
    AngularQuotientFaithful kappa period ↔
      kappa*period = 2*Real.pi ∨ kappa*period = -(2*Real.pi) := …
```

**theorem** `ChatgptAudit.PolarPeriod016.positive_faithful_period` (proof elided · prova elidida)

```lean
theorem positive_faithful_period {kappa period : ℝ} (hk : 0 < kappa)
    (hp : 0 < period) (h : AngularQuotientFaithful kappa period) :
    period = 2*Real.pi/kappa := …
```

**theorem** `ChatgptAudit.PolarPeriod016.reciprocal_temperature` (proof elided · prova elidida)

```lean
theorem reciprocal_temperature {kappa period : ℝ} (hk : 0 < kappa)
    (hp : 0 < period) (h : AngularQuotientFaithful kappa period) :
    1/period = kappa/(2*Real.pi) := …
```

### `TGLExt.O16.PolarQuotientGeometry_v2` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PolarQuotientGeometry_v2.lean)

**def** `ChatgptAudit.PolarPeriod016.periodSetoid`

```lean
def periodSetoid (period : ℝ) : Setoid ℝ where
  r t u := ∃ n : ℤ, t = u + (n : ℝ)*period
  iseqv := {
    refl := fun t => ⟨0, by simp⟩
    symm := by
      intro t u h
      obtain ⟨n, hn⟩ := h
      refine ⟨-n, ?_⟩
      push_cast
      linarith
    trans := by
      intro t u v htu huv
      obtain ⟨n, hn⟩ := htu
      obtain ⟨m, hm⟩ := huv
      refine ⟨m+n, ?_⟩
      push_cast
      nlinarith }
```

**theorem** `ChatgptAudit.PolarPeriod016.injective_quotient_factor_iff` (proof elided · prova elidida)

> General descent criterion, with an actual quotient map and injectivity.

```lean
theorem injective_quotient_factor_iff {A B : Type*} (s : Setoid A) (f : A → B) :
    (∃ F : Quotient s → B,
      (∀ t, F (Quotient.mk s t) = f t) ∧ Function.Injective F) ↔
      ∀ t u, f t = f u ↔ s.r t u := …
```

**def** `ChatgptAudit.PolarPeriod016.polarPoint`

> Complex coordinates identify the ordinary Euclidean plane R^2.

```lean
def polarPoint (radius kappa t : ℝ) : ℂ :=
  (radius : ℂ) * (Circle.exp (kappa*t) : ℂ)
```

**theorem** `ChatgptAudit.PolarPeriod016.polarPoint_eq_iff` (proof elided · prova elidida)

```lean
theorem polarPoint_eq_iff {radius kappa t u : ℝ} (hr : radius ≠ 0) :
    polarPoint radius kappa t = polarPoint radius kappa u ↔
      Circle.exp (kappa*t) = Circle.exp (kappa*u) := …
```

**theorem** `ChatgptAudit.PolarPeriod016.polar_descends_injectively_iff` (proof elided · prova elidida)

```lean
theorem polar_descends_injectively_iff {radius kappa period : ℝ}
    (hr : 0 < radius) (hk : kappa ≠ 0) :
    (∃ F : Quotient (periodSetoid period) → ℂ,
      (∀ t, F (Quotient.mk (periodSetoid period) t) = polarPoint radius kappa t) ∧
      Function.Injective F) ↔
      kappa*period = 2*Real.pi ∨ kappa*period = -(2*Real.pi) := …
```

**theorem** `ChatgptAudit.PolarPeriod016.polar_quotient_reciprocal_temperature` (proof elided · prova elidida)

> The positive-temperature reading follows from an injective polar quotient.
> It is not, by itself, a KMS theorem for a Lorentzian quantum state.

```lean
theorem polar_quotient_reciprocal_temperature {radius kappa period : ℝ}
    (hr : 0 < radius) (hk : 0 < kappa) (hp : 0 < period)
    (h : ∃ F : Quotient (periodSetoid period) → ℂ,
      (∀ t, F (Quotient.mk (periodSetoid period) t) = polarPoint radius kappa t) ∧
      Function.Injective F) : 1/period = kappa/(2*Real.pi) := …
```

### `TGLExt.O16.PositiveEnergyIntegral_v4` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PositiveEnergyIntegral_v4.lean)

**def** `ChatgptAudit.PositiveEnergy016.spectralPhase`

```lean
def spectralPhase (z : ℂ) (r : ℝ) : ℂ := Complex.exp (z * ((r : ℂ) * Complex.I))
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralPhase_norm` (proof elided · prova elidida)

```lean
theorem spectralPhase_norm (z : ℂ) (r : ℝ) :
    ‖spectralPhase z r‖ = Real.exp (-z.im*r) := …
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralPhase_norm_le_one` (proof elided · prova elidida)

```lean
theorem spectralPhase_norm_le_one (z : ℂ) (r : ℝ) (hz : 0 ≤ z.im) (hr : 0 ≤ r) :
    ‖spectralPhase z r‖ ≤ 1 := …
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralPhase_hasDerivAt` (proof elided · prova elidida)

```lean
theorem spectralPhase_hasDerivAt (z : ℂ) (r : ℝ) :
    HasDerivAt (fun w => spectralPhase w r)
      (((r : ℂ)*Complex.I)*spectralPhase z r) z := …
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralPhase_derivative_bound` (proof elided · prova elidida)

> Uniform derivative bound on every strict interior sub-half-plane.
> No finite first moment of the spectral measure is assumed.

```lean
theorem spectralPhase_derivative_bound (z : ℂ) (r δ : ℝ)
    (hr : 0 ≤ r) (hδ : 0 < δ) (hz : δ ≤ z.im) :
    ‖((r : ℂ)*Complex.I)*spectralPhase z r‖ ≤ 1/δ := …
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralPhase_measurable` (proof elided · prova elidida)

```lean
theorem spectralPhase_measurable (freq : X → ℝ) (hfreq : Measurable freq) (z : ℂ) :
    Measurable (fun x => spectralPhase z (freq x)) := …
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralPhase_integrable` (proof elided · prova elidida)

```lean
theorem spectralPhase_integrable (μ : Measure X) [IsFiniteMeasure μ]
    (freq : X → ℝ) (hfreq : Measurable freq) (hpos : ∀ x, 0 ≤ freq x)
    (z : ℂ) (hz : 0 ≤ z.im) : Integrable (fun x => spectralPhase z (freq x)) μ := …
```

**def** `ChatgptAudit.PositiveEnergy016.spectralIntegral`

```lean
def spectralIntegral (μ : Measure X) (freq : X → ℝ) (z : ℂ) : ℂ :=
  ∫ x, spectralPhase z (freq x) ∂μ
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralIntegral_bound` (proof elided · prova elidida)

```lean
theorem spectralIntegral_bound (μ : Measure X) [IsFiniteMeasure μ]
    (freq : X → ℝ) (hpos : ∀ x, 0 ≤ freq x) (z : ℂ) (hz : 0 ≤ z.im) :
    ‖spectralIntegral μ freq z‖ ≤ μ.real Set.univ := …
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralIntegral_differentiableAt` (proof elided · prova elidida)

```lean
theorem spectralIntegral_differentiableAt (μ : Measure X) [IsFiniteMeasure μ]
    (freq : X → ℝ) (hfreq : Measurable freq) (hpos : ∀ x, 0 ≤ freq x)
    (z : ℂ) (hz : 0 < z.im) : DifferentiableAt ℂ (spectralIntegral μ freq) z := …
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralIntegral_holomorphic` (proof elided · prova elidida)

```lean
theorem spectralIntegral_holomorphic (μ : Measure X) [IsFiniteMeasure μ]
    (freq : X → ℝ) (hfreq : Measurable freq) (hpos : ∀ x, 0 ≤ freq x) :
    DifferentiableOn ℂ (spectralIntegral μ freq) {z : ℂ | 0 < z.im} := …
```

**theorem** `ChatgptAudit.PositiveEnergy016.spectralIntegral_continuous_closed` (proof elided · prova elidida)

```lean
theorem spectralIntegral_continuous_closed (μ : Measure X) [IsFiniteMeasure μ]
    (freq : X → ℝ) (hfreq : Measurable freq) (hpos : ∀ x, 0 ≤ freq x) :
    ContinuousOn (spectralIntegral μ freq) {z : ℂ | 0 ≤ z.im} := …
```

### `TGLExt.O16.ProbeFieldMutations_v2` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ProbeFieldMutations_v2.lean)

**structure** `ChatgptAudit.FieldMutations.H2WithoutSmooth`

```lean
structure H2WithoutSmooth (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) where
  /-- (A) a normalização do campo de Killing — determinada por N (`observer_unit`). -/
  kappa : ℝ
  kappa_pos : 0 < kappa
  /-- (Δ) o implementador do fluxo de R em vetores. -/
  Δit : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)
  /-- (Δ) o fluxo da camada 1A de R É Ad(Δ^{it}). -/
  flow_implemented : ∀ (t : ℝ) (a : R.modular.wedgeAlgebra.toStarSubalgebra),
    ((R.modular.modularFlow t) a).val = (Δit t).conjStarAlgEquiv a.val
  /-- (KMS) Δit é o grupo modular de (W.net rightWedge, W.vac): KMS a β = 1 para t ↦ Δit(−t). -/
  kms : KMSAt W (fun t => Δit (-t)) 1
  /-- (S) o grupo de boosts da cunha, representado em W.H. -/
  boost : WedgeBoostRep W
  /-- (S) BISOGNANO–WICHMANN COMO CAMPO: Δ^{it} = V(Λ(−2πt)). -/
  bw : ∀ t : ℝ, Δit t = boost.V (-(2 * Real.pi * t))
  /-- (P) translações fortemente contínuas. -/
  translations_continuous : ∀ ψ : W.H, Continuous (fun a : Fin 4 → ℝ => W.U a ψ)
  /-- (P) O DENTE DE FIDELIDADE: só a translação nula age trivialmente. -/
  translations_faithful : ∀ a : Fin 4 → ℝ, W.U a = 1 → a = 0
  /-- (P) energia positiva (condição espectral), forma analítica. -/
  positive_energy : PositiveEnergy W
  /-- (P) ergodicidade nula: os invariantes da translação nula são múltiplos do vácuo. -/
  null_ergodic : ∀ ψ : W.H, (∀ l : ℝ, W.U (l • nullDir) ψ = ψ) → ψ ∈ (ℂ ∙ W.vac)
  /-- (K) ★ NOVO: |ξ_κ| = 1 no ponto de referência de N — κ é a aceleração própria do relógio externo. -/
  observer_unit : minkowskiSq (killingField kappa N.point) = 1
  /-- (C) o campo de frames, REGIONAL. -/
  E : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  smooth_on : True
  det_unit_on : ∀ x ∈ rightWedge, IsUnit (E x).det
  /-- (D) o jato: arrasto pelo diferencial da ação geométrica do boost. -/
  dragged : ∀ (s : ℝ) (x : Fin 4 → ℝ), x ∈ rightWedge →
    E (wedgeBoostMap s x) = boostMat s * E x
  /-- (E) a fiducial é a direção do tempo modular, positivamente. -/
  fiducial_is_modular : ∀ x ∈ rightWedge,
    ∃ c : ℝ, 0 < c ∧ (fun i => E x i 0) = c • killingField kappa x
```

**structure** `ChatgptAudit.FieldMutations.H3WithoutUnit`

```lean
structure H3WithoutUnit (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) (T : StressTensorData W) where
  /-- o MESMO horizonte: o contrato H2 sobre o MESMO par (W, R) e a MESMA normalização N. -/
  H2 : ContratoH2 W R N
  /-- G [INPUT na rota de Jacobson: G = 1/(4ħη)]. -/
  G : ℝ
  G_pos : 0 < G
  /-- a classe admissível de estados (vetores unitários), fechada por translações. -/
  admissible : Set W.H
  admissible_unit : True
  vac_admissible : W.vac ∈ admissible
  admissible_translate : ∀ (a : Fin 4 → ℝ) (ψ : W.H), ψ ∈ admissible → W.U a ψ ∈ admissible
  /-- ★ O ELO MATÉRIA ↔ FLUXO MODULAR: a energia modular (bilateral) é 2π × a carga nula de T. -/
  modular_charge : ∀ ψ ∈ admissible, ∀ k : ℝ, HasModularEnergy H2.Δit ψ k →
    k = 2 * Real.pi * nullPlaneCharge T ψ
  /-- o balanço não é vazio: há estado admissível de energia modular ≠ 0. -/
  admissible_nontrivial : ∃ ψ ∈ admissible, ∃ k : ℝ, HasModularEnergy H2.Δit ψ k ∧ k ≠ 0
  /-- regularidade: T_nn é contínua ao longo de cada gerador nulo. -/
  energy_continuous : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ,
    Continuous (fun l : ℝ => nullEnergy T ψ (x + l • nullDir))
  /-- o fundo da linearização É o de H2: a tela do frame de H2 é plana (−1₂) na cunha. -/
  background_screen_flat : ∀ x ∈ rightWedge, screenBlockV31 (solderMetric4 (H2.E x)⁻¹) = -1
  /-- ★ O PROPAGADOR: a lei FIXA (antes de todo ψ) que leva o campo de tensão à perturbação de métrica. -/
  propagator : ((Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) → (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  /-- fonte nula, resposta nula. -/
  propagator_zero : propagator 0 = 0
  /-- ★ COVARIÂNCIA DO PROPAGADOR: fonte transladada, resposta transladada. -/
  propagator_covariant : ∀ (a : Fin 4 → ℝ) (f : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ),
    propagator (fun x => f (x - a)) = fun x => propagator f (x - a)
  /-- a resposta dos estados admissíveis é simétrica. -/
  response_symm : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ,
    (propagator (T.T ψ) x)ᵀ = propagator (T.T ψ) x
  /-- gauge do cone de luz ao longo do gerador: h·n = 0 (λ afim; a(h) é a área). -/
  lightcone_gauge : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ, (propagator (T.T ψ) x).mulVec nullDir = 0
  /-- a expansão θ_ψ(x) := d/dλ a(h_ψ)(x + λn)|₀. -/
  theta : W.H → (Fin 4 → ℝ) → ℝ
  theta_is_expansion : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ,
    HasDerivAt (fun l : ℝ => areaDensity (propagator (T.T ψ)) (x + l • nullDir)) (theta ψ x) 0
  /-- ★★ A LEI LOCAL (Raychaudhuri linear + Einstein nn), em TODO ponto: dθ/dλ = −8πG·T_nn. -/
  raychaudhuri_einstein : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ,
    HasDerivAt (fun l : ℝ => theta ψ (x + l • nullDir))
      (-(8 * Real.pi * G) * nullEnergy T ψ x) 0
```

**def** `ChatgptAudit.FieldMutations.roughFrame`

```lean
def roughFrame (x : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![x 1, x 0, 0, 0; x 0, x 1, 0, 0;
     0, 0, 1 + |x 2|, 0; 0, 0, 0, 1]
```

**theorem** `ChatgptAudit.FieldMutations.roughFrame_det` (proof elided · prova elidida)

```lean
theorem roughFrame_det (x : Fin 4 → ℝ) :
    (roughFrame x).det = (x 1 ^ 2 - x 0 ^ 2) * (1 + |x 2|) := …
```

**theorem** `ChatgptAudit.FieldMutations.roughFrame_det_unit` (proof elided · prova elidida)

```lean
theorem roughFrame_det_unit (x : Fin 4 → ℝ) (hx : x ∈ rightWedge) :
    IsUnit (roughFrame x).det := …
```

**theorem** `ChatgptAudit.FieldMutations.roughFrame_dragged` (proof elided · prova elidida)

```lean
theorem roughFrame_dragged (s : ℝ) (x : Fin 4 → ℝ) :
    roughFrame (wedgeBoostMap s x) = boostMat s * roughFrame x := …
```

**theorem** `ChatgptAudit.FieldMutations.roughFrame_fiducial` (proof elided · prova elidida)

```lean
theorem roughFrame_fiducial (κ : ℝ) (hκ : 0 < κ) (x : Fin 4 → ℝ) :
    ∃ c : ℝ, 0 < c ∧ (fun i => roughFrame x i 0) = c • killingField κ x := …
```

**theorem** `ChatgptAudit.FieldMutations.roughFrame_not_smooth` (proof elided · prova elidida)

```lean
theorem roughFrame_not_smooth :
    ¬ ∀ i j : Fin 4, ContDiffOn ℝ (⊤ : ℕ∞) (fun x => roughFrame x i j) rightWedge := …
```

**def** `ChatgptAudit.FieldMutations.replaceFrame`

```lean
def replaceFrame (C : ContratoH2 W R N) : H2WithoutSmooth W R N where
  kappa := C.kappa
  kappa_pos := C.kappa_pos
  Δit := C.Δit
  flow_implemented := C.flow_implemented
  kms := C.kms
  boost := C.boost
  bw := C.bw
  translations_continuous := C.translations_continuous
  translations_faithful := C.translations_faithful
  positive_energy := C.positive_energy
  null_ergodic := C.null_ergodic
  observer_unit := C.observer_unit
  E := roughFrame
  smooth_on := True.intro
  det_unit_on := roughFrame_det_unit
  dragged := fun s x _ => roughFrame_dragged s x
  fiducial_is_modular := fun x _ => roughFrame_fiducial C.kappa C.kappa_pos x
```

**theorem** `ChatgptAudit.FieldMutations.zero_modular_energy` (proof elided · prova elidida)

```lean
theorem zero_modular_energy {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (D : ℝ → (H ≃ₗᵢ[ℂ] H)) (k : ℝ) (hk : HasModularEnergy D 0 k) : k = 0 := …
```

**def** `ChatgptAudit.FieldMutations.admitZero`

```lean
def admitZero {T : StressTensorData W} (C : ContratoH3 W R N T)
    (hT0 : ∀ x, T.T 0 x = 0) (hθ0 : ∀ x, C.theta 0 x = 0) : H3WithoutUnit W R N T where …
```

**theorem** `ChatgptAudit.FieldMutations.admitZero_not_unit` (proof elided · prova elidida)

```lean
theorem admitZero_not_unit {T : StressTensorData W} (C : ContratoH3 W R N T)
    (hT0 : ∀ x, T.T 0 x = 0) (hθ0 : ∀ x, C.theta 0 x = 0) :
    ¬ ∀ ψ ∈ (admitZero C hT0 hθ0).admissible, ‖ψ‖ = 1 := …
```

### `TGLExt.O16.ProbeForgedStressContract` · v375 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ProbeForgedStressContract.lean)

> A-1.b2, conditional attack on the actual v3.1 definitions (unchanged body,
> import-only variant). A supplied H3 and symmetric source are hypotheses;
> this file does not construct a physical H2/H3 or claim nonvacuity.
> The attack disproves enforcement of symmetry, not spacelike locality itself.

**def** `ChatgptAudit.ForgedStressContract.forgedTensor`

```lean
def forgedTensor (T : StressTensorData W) : StressTensorData W where
  T := fun ψ x => forge (T.T ψ x) (nullEnergy T ψ x)
  T_vac := by
    intro x
    ext i j
    simp [forge, transverseSkew, nullEnergy, pairing, T.T_vac]
  T_covariant := by
    intro a ψ x
    simp only [nullEnergy, T.T_covariant]
```

**theorem** `ChatgptAudit.ForgedStressContract.forged_nullEnergy` (proof elided · prova elidida)

```lean
theorem forged_nullEnergy (T : StressTensorData W) (ψ : W.H) (x : Fin 4 → ℝ) :
    nullEnergy (forgedTensor T) ψ x = nullEnergy T ψ x := …
```

**theorem** `ChatgptAudit.ForgedStressContract.forged_nullPlaneCharge` (proof elided · prova elidida)

```lean
theorem forged_nullPlaneCharge (T : StressTensorData W) (ψ : W.H) :
    nullPlaneCharge (forgedTensor T) ψ = nullPlaneCharge T ψ := …
```

**def** `ChatgptAudit.ForgedStressContract.symSource`

```lean
def symSource (f : (Fin 4 → ℝ) → Tensor) : (Fin 4 → ℝ) → Tensor :=
  fun x => symmetrize (f x)
```

**theorem** `ChatgptAudit.ForgedStressContract.symSource_zero` (proof elided · prova elidida)

```lean
theorem symSource_zero : symSource 0 = 0 := …
```

**theorem** `ChatgptAudit.ForgedStressContract.symSource_forged` (proof elided · prova elidida)

```lean
theorem symSource_forged (T : StressTensorData W)
    (hsym : ∀ ψ x, (T.T ψ x).transpose = T.T ψ x) (ψ : W.H) :
    symSource ((forgedTensor T).T ψ) = T.T ψ := …
```

**def** `ChatgptAudit.ForgedStressContract.transportH3`

```lean
def transportH3 {T : StressTensorData W} (C : ContratoH3 W R N T)
    (hsym : ∀ ψ x, (T.T ψ x).transpose = T.T ψ x) :
    ContratoH3 W R N (forgedTensor T) where …
```

**theorem** `ChatgptAudit.ForgedStressContract.same_response` (proof elided · prova elidida)

```lean
theorem same_response {T : StressTensorData W} (C : ContratoH3 W R N T)
    (hsym : ∀ ψ x, (T.T ψ x).transpose = T.T ψ x) (ψ : W.H) :
    (transportH3 C hsym).response ψ = C.response ψ := …
```

**theorem** `ChatgptAudit.ForgedStressContract.forgery_has_nonsymmetric_admissible_value` (proof elided · prova elidida)

```lean
theorem forgery_has_nonsymmetric_admissible_value {T : StressTensorData W}
    (C : ContratoH3 W R N T) (hsym : ∀ ψ x, (T.T ψ x).transpose = T.T ψ x) :
    ∃ ψ ∈ C.admissible, ∃ x : Fin 4 → ℝ,
      ((forgedTensor T).T ψ x).transpose ≠ (forgedTensor T).T ψ x := …
```

### `TGLExt.O16.ProbeForgedStress_v2` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ProbeForgedStress_v2.lean)

> A-1.b2: independent algebraic control, NOT an inhabitant of ContratoH3 v3.1.
> The full contract reproduction hit the prescribed memory limit. These lemmas
> isolate the transverse ambiguity in the actual null contraction n=(1,1,0,0).
> No assertion of locality/nonlocality follows solely from a matrix of expectations.

**abbrev** `ChatgptAudit.ForgedStress.Tensor`

```lean
abbrev Tensor := Matrix (Fin 4) (Fin 4) ℝ
```

**def** `ChatgptAudit.ForgedStress.nullVector`

```lean
def nullVector : Fin 4 → ℝ := ![1, 1, 0, 0]
```

**def** `ChatgptAudit.ForgedStress.nullRead`

```lean
def nullRead (T : Tensor) : ℝ := dotProduct nullVector (T.mulVec nullVector)
```

**def** `ChatgptAudit.ForgedStress.transverseSkew`

```lean
def transverseSkew (a : ℝ) : Tensor := fun i j =>
  if i = 2 ∧ j = 3 then a else if i = 3 ∧ j = 2 then -a else 0
```

**def** `ChatgptAudit.ForgedStress.forge`

```lean
def forge (T : Tensor) (a : ℝ) : Tensor := T + transverseSkew a
```

**def** `ChatgptAudit.ForgedStress.symmetrize`

```lean
def symmetrize (T : Tensor) : Tensor := fun i j => (T i j + T j i) / 2
```

**theorem** `ChatgptAudit.ForgedStress.nullRead_entries` (proof elided · prova elidida)

```lean
theorem nullRead_entries (T : Tensor) :
    nullRead T = T 0 0 + T 0 1 + T 1 0 + T 1 1 := …
```

**theorem** `ChatgptAudit.ForgedStress.forge_preserves_nullRead` (proof elided · prova elidida)

```lean
theorem forge_preserves_nullRead (T : Tensor) (a : ℝ) :
    nullRead (forge T a) = nullRead T := …
```

**theorem** `ChatgptAudit.ForgedStress.symmetrize_forge` (proof elided · prova elidida)

```lean
theorem symmetrize_forge (T : Tensor) (a : ℝ) :
    symmetrize (forge T a) = symmetrize T := …
```

**theorem** `ChatgptAudit.ForgedStress.symmetrize_of_symmetric` (proof elided · prova elidida)

```lean
theorem symmetrize_of_symmetric (T : Tensor) (h : T.transpose = T) :
    symmetrize T = T := …
```

**theorem** `ChatgptAudit.ForgedStress.forge_not_symmetric` (proof elided · prova elidida)

```lean
theorem forge_not_symmetric (T : Tensor) (h : T.transpose = T)
    (a : ℝ) (ha : a ≠ 0) : (forge T a).transpose ≠ forge T a := …
```

**theorem** `ChatgptAudit.ForgedStress.charge_unchanged` (proof elided · prova elidida)

```lean
theorem charge_unchanged {X : Type} (T : X → Tensor) (a : X → ℝ)
    (charge : (X → ℝ) → ℝ) :
    charge (fun x => nullRead (forge (T x) (a x))) =
      charge (fun x => nullRead (T x)) := …
```

### `TGLExt.O16.ProbeNonKMS_v3` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ProbeNonKMS_v3.lean)

**theorem** `ChatgptAudit.NonKMSProbe.horizontal_zero_on_closed_strip` (proof elided · prova elidida)

```lean
theorem horizontal_zero_on_closed_strip {f : ℂ → ℂ} {b : ℝ} (hb : 0 < b)
    (hd : DiffContOnCl ℂ f {z : ℂ | 0 < z.im ∧ z.im < b})
    (hbound : ∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → z.im ≤ b → ‖f z‖ ≤ M)
    (hedge : ∀ z : ℂ, z.im = 0 → f z = 0)
    {z : ℂ} (hz0 : 0 ≤ z.im) (hzb : z.im ≤ b) : f z = 0 := …
```

**theorem** `ChatgptAudit.NonKMSProbe.identity_kms_forces_tracial_boundary` (proof elided · prova elidida)

```lean
theorem identity_kms_forces_tracial_boundary (W : TGLSpecificAQFTWitness)
    (hkms : KMSAt W (fun _ => LinearIsometryEquiv.refl ℂ W.H) 1)
    (A B : W.H →L[ℂ] W.H) (hA : A ∈ W.net rightWedge) (hB : B ∈ W.net rightWedge) :
    ⟪(star A) W.vac, B W.vac⟫_ℂ = ⟪(star B) W.vac, A W.vac⟫_ℂ := …
```

**theorem** `ChatgptAudit.NonKMSProbe.identity_flow_not_kms` (proof elided · prova elidida)

> An explicit flow (identity), rejected by the actual KMSAt field when the state is nontracial.

```lean
theorem identity_flow_not_kms (W : TGLSpecificAQFTWitness)
    (A B : W.H →L[ℂ] W.H) (hA : A ∈ W.net rightWedge) (hB : B ∈ W.net rightWedge)
    (hcontrast : ⟪(star A) W.vac, B W.vac⟫_ℂ ≠ ⟪(star B) W.vac, A W.vac⟫_ℂ) :
    ¬ KMSAt W (fun _ => LinearIsometryEquiv.refl ℂ W.H) 1 := …
```

### `TGLExt.O16.ProbeNoncommutingInternal_v4` · v375 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ProbeNoncommutingInternal_v4.lean)

> Finite CONTROL, not an AQFT witness. Both matrix groups fix e0.
> Their actions do not commute. Translations only read a0 and therefore
> cannot satisfy the actual faithful-translation field of ContratoH2.
> No identification of D with the genuine modular flow is assumed.

**abbrev** `ChatgptAudit.NoncommutingInternal.V`

```lean
abbrev V := Fin 3 → ℂ
```

**def** `ChatgptAudit.NoncommutingInternal.vacuum`

```lean
def vacuum : V := ![1,0,0]
```

**def** `ChatgptAudit.NoncommutingInternal.probe`

```lean
def probe : V := ![0,1,0]
```

**def** `ChatgptAudit.NoncommutingInternal.phase`

```lean
def phase (t : ℝ) : ℂ := Complex.exp ((t : ℂ) * Complex.I)
```

**def** `ChatgptAudit.NoncommutingInternal.U`

```lean
def U (a : Fin 4 → ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![1,0,0; 0,phase (a 0),0; 0,0,1]
```

**def** `ChatgptAudit.NoncommutingInternal.D`

```lean
def D (t : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![1,0,0; 0,Real.cos t,-Real.sin t; 0,Real.sin t,Real.cos t]
```

**def** `ChatgptAudit.NoncommutingInternal.spatialShift`

```lean
def spatialShift : Fin 4 → ℝ := ![0,1,0,0]
```

**def** `ChatgptAudit.NoncommutingInternal.halfTurn`

```lean
def halfTurn : Fin 4 → ℝ := ![Real.pi,0,0,0]
```

**theorem** `ChatgptAudit.NoncommutingInternal.U_zero` (proof elided · prova elidida)

```lean
theorem U_zero : U 0 = 1 := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.U_add` (proof elided · prova elidida)

```lean
theorem U_add (a b : Fin 4 → ℝ) : U (a+b) = U a * U b := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.D_zero` (proof elided · prova elidida)

```lean
theorem D_zero : D 0 = 1 := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.D_add` (proof elided · prova elidida)

```lean
theorem D_add (s t : ℝ) : D (s+t) = D s * D t := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.U_fixes_vacuum` (proof elided · prova elidida)

```lean
theorem U_fixes_vacuum (a : Fin 4 → ℝ) : (U a).mulVec vacuum = vacuum := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.D_fixes_vacuum` (proof elided · prova elidida)

```lean
theorem D_fixes_vacuum (t : ℝ) : (D t).mulVec vacuum = vacuum := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.noncommuting_on_probe` (proof elided · prova elidida)

```lean
theorem noncommuting_on_probe :
    (D (Real.pi/2)).mulVec ((U halfTurn).mulVec probe) ≠
    (U halfTurn).mulVec ((D (Real.pi/2)).mulVec probe) := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.spatialShift_nonzero` (proof elided · prova elidida)

```lean
theorem spatialShift_nonzero : spatialShift ≠ 0 := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.U_spatialShift` (proof elided · prova elidida)

```lean
theorem U_spatialShift : U spatialShift = 1 := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.contract_rejects_this_translation_action` (proof elided · prova elidida)

> Conditional comparison to the ACTUAL contract, not an invented finite witness.

```lean
theorem contract_rejects_this_translation_action
    {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} (C : ContratoH2 W R N)
    (read : W.H → V) (faithful_read : Function.Injective read)
    (reads_action : ∀ a ψ, read (W.U a ψ) = (U a).mulVec (read ψ)) : False := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.U_adjoint` (proof elided · prova elidida)

```lean
theorem U_adjoint (a : Fin 4 → ℝ) : (U a).conjTranspose = U (-a) := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.D_adjoint` (proof elided · prova elidida)

```lean
theorem D_adjoint (t : ℝ) : (D t).conjTranspose = D (-t) := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.U_unitary` (proof elided · prova elidida)

```lean
theorem U_unitary (a : Fin 4 → ℝ) : (U a).conjTranspose * U a = 1 := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.D_unitary` (proof elided · prova elidida)

```lean
theorem D_unitary (t : ℝ) : (D t).conjTranspose * D t = 1 := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.U_continuous` (proof elided · prova elidida)

```lean
theorem U_continuous : Continuous U := …
```

**theorem** `ChatgptAudit.NoncommutingInternal.D_continuous` (proof elided · prova elidida)

```lean
theorem D_continuous : Continuous D := …
```

### `TGLExt.O16.ProbePositiveEnergy_v2` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ProbePositiveEnergy_v2.lean)

**theorem** `ChatgptAudit.PositiveEnergyProbe.bounded_upper_extension_unique_negative_phase` (proof elided · prova elidida)

```lean
theorem bounded_upper_extension_unique_negative_phase {F : ℂ → ℂ}
    (hd : DiffContOnCl ℂ F upperHalf)
    (hM : ∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖F z‖ ≤ M)
    (hedge : ∀ t : ℝ, F t = Complex.exp (-I * (t : ℂ)))
    {z : ℂ} (hz : 0 ≤ z.im) : F z = Complex.exp (-I * z) := …
```

**theorem** `ChatgptAudit.PositiveEnergyProbe.negative_phase_has_no_bounded_upper_extension` (proof elided · prova elidida)

```lean
theorem negative_phase_has_no_bounded_upper_extension :
    ¬ ∃ F : ℂ → ℂ, DiffContOnCl ℂ F upperHalf ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖F z‖ ≤ M) ∧
      (∀ t : ℝ, F t = Complex.exp (-I * (t : ℂ))) := …
```

**theorem** `ChatgptAudit.PositiveEnergyProbe.positive_energy_excludes_negative_unit_mode` (proof elided · prova elidida)

> A genuine consumer of the PositiveEnergy field; the eigenmode assumption is explicit.

```lean
theorem positive_energy_excludes_negative_unit_mode
    (W : TGLSpecificAQFTWitness) (hE : PositiveEnergy W)
    (a : Fin 4 → ℝ) (ha : a ∈ forwardCone) (ψ : W.H) (hψ : ‖ψ‖ = 1)
    (hmode : ∀ t : ℝ, W.U (t • a) ψ = Complex.exp (-I * (t : ℂ)) • ψ) : False := …
```

### `TGLExt.O16.ProductOrbitalSpectrum_v3` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ProductOrbitalSpectrum_v3.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.integer_periodic_lintegral_zero` (proof elided · prova elidida)

> Existing integer-tile argument, factored out without changing its proof.

```lean
theorem integer_periodic_lintegral_zero (g : ℝ → ℝ≥0∞)
    (hfin : ∫⁻ x, g x < ∞)
    (hper : ∀ n : ℤ, (fun x => g (x+n)) =ᵐ[volume] g) : ∫⁻ x, g x = 0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.product_norm_periodic_zero` (proof elided · prova elidida)

```lean
theorem product_norm_periodic_zero (f : Lp E 2 momentumMeasure)
    (hper : ∀ n : ℤ,
      (fun y : MomentumCoordinates => ‖f (y.1,y.2+n)‖ₑ) =ᵐ[momentumMeasure]
        (fun y => ‖f y‖ₑ)) : f=0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.productRapidityShift_no_eigen` (proof elided · prova elidida)

```lean
theorem productRapidityShift_no_eigen (f : Lp E 2 momentumMeasure)
    (h : ∀ s : ℝ, ∃ c : ℂ, ‖c‖=1 ∧ productRapidityShift s f = c • f) : f=0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_no_eigen` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_no_eigen (m : ℝ) (f : Lp E 2 (orbitalMeasure m))
    (h : ∀ s : ℝ, ∃ c : ℂ, ‖c‖=1 ∧ orbitalScalarBoost m s f = c • f) : f=0 := …
```

### `TGLExt.O16.QubitEntropyDerivative_v3` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/QubitEntropyDerivative_v3.lean)

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.hasDerivAt_radius` (proof elided · prova elidida)

```lean
theorem hasDerivAt_radius (p k s : ℝ) (hr : 0 < radius p k s) :
    HasDerivAt (radius p k) (-4*k*Real.exp (-2*s)/radius p k s) s := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.entropy_log_ratio` (proof elided · prova elidida)

```lean
theorem entropy_log_ratio (r : ℝ) (hr0 : 0 ≤ r) (hr1 : r < 1) :
    Real.log (1-(1+r)/2) - Real.log ((1+r)/2) =
      -Real.log ((1+r)/(1-r)) := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.hasDerivAt_entropy` (proof elided · prova elidida)

```lean
theorem hasDerivAt_entropy (p k s : ℝ) (hk : 0 ≤ k)
    (hkp : k < p*(1-p)) (hs : 0 ≤ s) (hr : 0 < radius p k s) :
    HasDerivAt (entropy p k)
      (2*k*Real.exp (-2*s)/radius p k s *
        Real.log ((1+radius p k s)/(1-radius p k s))) s := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.deriv_entropy` (proof elided · prova elidida)

```lean
theorem deriv_entropy (p k s : ℝ) (hk : 0 ≤ k)
    (hkp : k < p*(1-p)) (hs : 0 ≤ s) (hr : 0 < radius p k s) :
    deriv (entropy p k) s = 2*k*Real.exp (-2*s)/radius p k s *
      Real.log ((1+radius p k s)/(1-radius p k s)) := …
```

### `TGLExt.O16.QubitScalarEntropy` · v375 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/QubitScalarEntropy.lean)

**def** `ORDEM016.EquationOfTruth.QubitScalar.radius`

```lean
def radius (p k s : ℝ) : ℝ := Real.sqrt ((2*p-1)^2 + 4*k*Real.exp (-2*s))
```

**def** `ORDEM016.EquationOfTruth.QubitScalar.entropy`

```lean
def entropy (p k s : ℝ) : ℝ := Real.binEntropy ((1+radius p k s)/2)
```

**def** `ORDEM016.EquationOfTruth.QubitScalar.deficit`

```lean
def deficit (p k s : ℝ) : ℝ := Real.binEntropy p - entropy p k s
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.radius_nonneg` (proof elided · prova elidida)

```lean
theorem radius_nonneg (p k s : ℝ) : 0 ≤ radius p k s := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.radicand_nonneg` (proof elided · prova elidida)

```lean
theorem radicand_nonneg (p k s : ℝ) (hk : 0 ≤ k) :
    0 ≤ (2*p-1)^2+4*k*Real.exp (-2*s) := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.radius_lt_one` (proof elided · prova elidida)

```lean
theorem radius_lt_one (p k s : ℝ) (hk : 0 ≤ k)
    (hkp : k < p*(1-p)) (hs : 0 ≤ s) : radius p k s < 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.radius_antitone` (proof elided · prova elidida)

```lean
theorem radius_antitone (p k : ℝ) (hk : 0 ≤ k) : Antitone (radius p k) := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.radius_strictAnti` (proof elided · prova elidida)

```lean
theorem radius_strictAnti (p k : ℝ) (hk : 0 < k) : StrictAnti (radius p k) := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.entropy_argument_mem` (proof elided · prova elidida)

```lean
theorem entropy_argument_mem (p k s : ℝ) (hk : 0 ≤ k)
    (hkp : k < p*(1-p)) (hs : 0 ≤ s) :
    (1+radius p k s)/2 ∈ Icc (2:ℝ)⁻¹ 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.entropy_monotoneOn` (proof elided · prova elidida)

```lean
theorem entropy_monotoneOn (p k : ℝ) (hk : 0 ≤ k) (hkp : k < p*(1-p)) :
    MonotoneOn (entropy p k) (Ici 0) := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.entropy_strictMonoOn` (proof elided · prova elidida)

```lean
theorem entropy_strictMonoOn (p k : ℝ) (hk : 0 < k) (hkp : k < p*(1-p)) :
    StrictMonoOn (entropy p k) (Ici 0) := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.entropy_abs_identity` (proof elided · prova elidida)

```lean
theorem entropy_abs_identity (p : ℝ) :
    Real.binEntropy ((1+|2*p-1|)/2) = Real.binEntropy p := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.radius_lower_bound` (proof elided · prova elidida)

```lean
theorem radius_lower_bound (p k s : ℝ) (hk : 0 ≤ k) :
    |2*p-1| ≤ radius p k s := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.asymptotic_argument_mem` (proof elided · prova elidida)

```lean
theorem asymptotic_argument_mem (p : ℝ) (hp0 : 0 < p) (hp1 : p < 1) :
    (1+|2*p-1|)/2 ∈ Icc (2:ℝ)⁻¹ 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.entropy_le_diagonal` (proof elided · prova elidida)

```lean
theorem entropy_le_diagonal (p k s : ℝ) (hp0 : 0 < p) (hp1 : p < 1)
    (hk : 0 ≤ k) (hkp : k < p*(1-p)) (hs : 0 ≤ s) :
    entropy p k s ≤ Real.binEntropy p := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.deficit_nonneg` (proof elided · prova elidida)

```lean
theorem deficit_nonneg (p k s : ℝ) (hp0 : 0 < p) (hp1 : p < 1)
    (hk : 0 ≤ k) (hkp : k < p*(1-p)) (hs : 0 ≤ s) :
    0 ≤ deficit p k s := …
```

**theorem** `ORDEM016.EquationOfTruth.QubitScalar.deficit_antitoneOn` (proof elided · prova elidida)

```lean
theorem deficit_antitoneOn (p k : ℝ) (hk : 0 ≤ k) (hkp : k < p*(1-p)) :
    AntitoneOn (deficit p k) (Ici 0) := …
```

### `TGLExt.O16.RapidityJacobian_v2` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/RapidityJacobian_v2.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.longitudinal`

> Longitudinal momentum at fixed positive transverse mass.

```lean
def longitudinal (r x : ℝ) : ℝ := r * Real.sinh x
```

**def** `ChatgptAudit.WignerRapidityMeasure016.energy`

```lean
def energy (r p : ℝ) : ℝ := Real.sqrt (r^2+p^2)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.longitudinal_hasDerivAt` (proof elided · prova elidida)

```lean
theorem longitudinal_hasDerivAt (r x : ℝ) :
    HasDerivAt (longitudinal r) (r * Real.cosh x) x := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.longitudinal_bijective` (proof elided · prova elidida)

```lean
theorem longitudinal_bijective (r : ℝ) (hr : 0<r) :
    Function.Bijective (longitudinal r) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.energy_longitudinal` (proof elided · prova elidida)

```lean
theorem energy_longitudinal (r : ℝ) (hr : 0<r) (x : ℝ) :
    energy r (longitudinal r x) = r*Real.cosh x := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.jacobian_weight_cancels` (proof elided · prova elidida)

```lean
theorem jacobian_weight_cancels (r : ℝ) (hr : 0<r) (x : ℝ) :
    ENNReal.ofReal (|r*Real.cosh x|) *
      ENNReal.ofReal (1 / energy r (longitudinal r x)) = 1 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.longitudinal_lintegral` (proof elided · prova elidida)

> Exact change of measure dp/sqrt(r²+p²)=dx, not just a formal Jacobian.

```lean
theorem longitudinal_lintegral (r : ℝ) (hr : 0<r) (g : ℝ → ℝ≥0∞) :
    (∫⁻ p, ENNReal.ofReal (1 / energy r p) * g p) =
      ∫⁻ x, g (longitudinal r x) := …
```

### `TGLExt.O16.ReaderPositive_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ReaderPositive_v2.lean)

**def** `ChatgptAudit.ReaderControl.identityWitness`

```lean
def identityWitness : Nat := 1
```

**def** `ChatgptAudit.ReaderControl.preserve`

```lean
def preserve (n : Nat) : n = n := rfl
```

### `TGLExt.O16.RecognitionGraph_v2` · v375 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/RecognitionGraph_v2.lean)

**structure** `ORDEM016.D6.ReconhecimentoPeloConteudo`

> The pair is specified independently. Its algebra and reference vector
> are transported; no modular intertwining equation is a field.

```lean
structure ReconhecimentoPeloConteudo
    (M : StarSubalgebra ℂ (H →L[ℂ] H))
    (N : StarSubalgebra ℂ (K →L[ℂ] K)) (omega : H) (omega' : K) where
  U : H ≃ₗᵢ[ℂ] K
  reference : U omega = omega'
  algebra : ∀ A : H →L[ℂ] H, A ∈ M ↔ U.conjStarAlgEquiv A ∈ N
```

**def** `ORDEM016.D6.pairTomitaGraph`

```lean
def pairTomitaGraph (M : StarSubalgebra ℂ (H →L[ℂ] H)) (omega : H) :
    Set (H × H) := {p | ∃ A : H →L[ℂ] H, A ∈ M ∧ p = (A omega, (star A) omega)}
```

**def** `ORDEM016.D6.pairTransport`

```lean
def pairTransport (R : ReconhecimentoPeloConteudo M N omega omega') :
    (H × H) ≃ₜ (K × K) := R.U.toHomeomorph.prodCongr R.U.toHomeomorph
```

**theorem** `ORDEM016.D6.recognition_on_vector` (proof elided · prova elidida)

```lean
theorem recognition_on_vector (R : ReconhecimentoPeloConteudo M N omega omega')
    (A : H →L[ℂ] H) : R.U.conjStarAlgEquiv A omega' = R.U (A omega) := …
```

**theorem** `ORDEM016.D6.recognition_on_star_vector` (proof elided · prova elidida)

```lean
theorem recognition_on_star_vector (R : ReconhecimentoPeloConteudo M N omega omega')
    (A : H →L[ℂ] H) : (star (R.U.conjStarAlgEquiv A)) omega' = R.U ((star A) omega) := …
```

**theorem** `ORDEM016.D6.recognition_tomita_graph` (proof elided · prova elidida)

> Recognition transports the Tomita graph of the independently given pair.

```lean
theorem recognition_tomita_graph (R : ReconhecimentoPeloConteudo M N omega omega') :
    pairTransport R '' pairTomitaGraph M omega = pairTomitaGraph N omega' := …
```

**theorem** `ORDEM016.D6.recognition_closed_tomita_graph` (proof elided · prova elidida)

```lean
theorem recognition_closed_tomita_graph (R : ReconhecimentoPeloConteudo M N omega omega') :
    pairTransport R '' closure (pairTomitaGraph M omega) = closure (pairTomitaGraph N omega') := …
```

**theorem** `ORDEM016.D6.recognition_closed_graph_membership` (proof elided · prova elidida)

```lean
theorem recognition_closed_graph_membership (R : ReconhecimentoPeloConteudo M N omega omega')
    (x y : H) (h : (x,y) ∈ closure (pairTomitaGraph M omega)) :
    (R.U x,R.U y) ∈ closure (pairTomitaGraph N omega') := …
```

**theorem** `ORDEM016.D6.recognition_identifies_closed_operator` (proof elided · prova elidida)

> Independently constructed closed operators are identified by their graphs.
> The graph realization hypotheses are explicit; no Delta/J equation is assumed.

```lean
theorem recognition_identifies_closed_operator
    (R : ReconhecimentoPeloConteudo M N omega omega')
    (D : Set H) (E : Set K) (S : D → H) (T : E → K)
    (source_graph : Set.range (fun x : D => ((x : H),S x)) = closure (pairTomitaGraph M omega))
    (target_graph : Set.range (fun y : E => ((y : K),T y)) = closure (pairTomitaGraph N omega'))
    (x : D) : ∃ y : E, (y : K) = R.U x ∧ T y = R.U (S x) := …
```

**def** `ORDEM016.D6.identityByConstruction`

```lean
def identityByConstruction (M : StarSubalgebra ℂ (H →L[ℂ] H)) (omega : H) :
    ReconhecimentoPeloConteudo M M omega omega where
  U := LinearIsometryEquiv.refl ℂ H
  reference := rfl
  algebra := by intro A; simp
```

### `TGLExt.O16.RecognitionInverse_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/RecognitionInverse_v2.lean)

**def** `ORDEM016.D6.ReconhecimentoPeloConteudo.symm`

```lean
def ReconhecimentoPeloConteudo.symm (R : ReconhecimentoPeloConteudo M N omega omega') :
    ReconhecimentoPeloConteudo N M omega' omega where
  U := R.U.symm
  reference := (congrArg R.U.symm R.reference.symm).trans (R.U.symm_apply_apply omega)
  algebra := by
    intro B
    have h := (R.algebra (R.U.conjStarAlgEquiv.symm B)).symm
    rw [R.U.conjStarAlgEquiv.apply_symm_apply B] at h
    exact h
```

**theorem** `ORDEM016.D6.recognized_domains_equal` (proof elided · prova elidida)

```lean
theorem recognized_domains_equal (R : ReconhecimentoPeloConteudo M N omega omega')
    (D : Set H) (E : Set K) (S : D → H) (T : E → K)
    (hs : Set.range (fun x : D => ((x : H),S x)) = closure (pairTomitaGraph M omega))
    (ht : Set.range (fun y : E => ((y : K),T y)) = closure (pairTomitaGraph N omega')) :
    R.U '' D = E := …
```

### `TGLExt.O16.RecognitionModular_v2` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/RecognitionModular_v2.lean)

**structure** `ORDEM016.D6.ModularGraphRealization`

> Analytic realizations of one closed Tomita graph, supplied independently.
> No equation relating two pairs or two modular operators is a field.

```lean
structure ModularGraphRealization (G : Set (H × H)) where
  R : H →L[ℂ] H
  nonneg : 0 ≤ R
  le_one : R ≤ 1
  injective : Function.Injective R
  complement_injective : Function.Injective (1-R : H →L[ℂ] H)
  resolvent_mem : ∀ x : H, (R x,x-R x) ∈ antilinearSquareGraph G
  resolvent_inverse : ∀ x y : H, (x,y) ∈ antilinearSquareGraph G → R (x+y)=x
  graph_functional : ∀ x y z : H, (x,y) ∈ G → (x,z) ∈ G → y=z
  J : H ≃ₛₗᵢ[starRingEnd ℂ] H
  polar_regularized : ∀ x : H,
    (R x,J (CFC.sqrt (resolventDampingOperator R) x)) ∈ G
```

**theorem** `ORDEM016.D6.recognizes_resolvent` (proof elided · prova elidida)

```lean
theorem recognizes_resolvent (U : H ≃ₗᵢ[ℂ] H)
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (A : ModularGraphRealization G) (B : ModularGraphRealization G') (x : H) :
    U (A.R x)=B.R (U x) := …
```

**theorem** `ORDEM016.D6.recognizes_resolvent_operator` (proof elided · prova elidida)

```lean
theorem recognizes_resolvent_operator (U : H ≃ₗᵢ[ℂ] H)
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (A : ModularGraphRealization G) (B : ModularGraphRealization G') :
    B.R * U.toContinuousLinearEquiv.toContinuousLinearMap =
      U.toContinuousLinearEquiv.toContinuousLinearMap * A.R := …
```

**theorem** `ORDEM016.D6.recognizes_imaginary_powers` (proof elided · prova elidida)

```lean
theorem recognizes_imaginary_powers (U : H ≃ₗᵢ[ℂ] H)
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (A : ModularGraphRealization G) (B : ModularGraphRealization G') (t : ℝ) (x : H) :
    U (resolventImaginaryPower A.R A.nonneg A.le_one A.injective A.complement_injective t x) =
      resolventImaginaryPower B.R B.nonneg B.le_one B.injective B.complement_injective t (U x) := …
```

**theorem** `ORDEM016.D6.regularized_root_dense` (proof elided · prova elidida)

```lean
theorem regularized_root_dense (A : ModularGraphRealization G) :
    DenseRange (CFC.sqrt (resolventDampingOperator A.R) : H →L[ℂ] H) := …
```

**theorem** `ORDEM016.D6.recognizes_regularized_root` (proof elided · prova elidida)

```lean
theorem recognizes_regularized_root (U : H ≃ₗᵢ[ℂ] H)
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (A : ModularGraphRealization G) (B : ModularGraphRealization G') (x : H) :
    CFC.sqrt (resolventDampingOperator B.R) (U x) =
      U (CFC.sqrt (resolventDampingOperator A.R) x) := …
```

**theorem** `ORDEM016.D6.recognizes_polar_factor` (proof elided · prova elidida)

```lean
theorem recognizes_polar_factor (U : H ≃ₗᵢ[ℂ] H)
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (A : ModularGraphRealization G) (B : ModularGraphRealization G') (x : H) :
    U (A.J x)=B.J (U x) := …
```

**theorem** `ORDEM016.D6.same_horizon_by_content` (proof elided · prova elidida)

> Conditional bridge for independently realized pairs on the same Hilbert space.
> Instantiation of each analytic realization is a separate obligation.

```lean
theorem same_horizon_by_content
    {M N : StarSubalgebra ℂ (H →L[ℂ] H)} {omega omega' : H}
    (C : ReconhecimentoPeloConteudo M N omega omega')
    (A : ModularGraphRealization (closure (pairTomitaGraph M omega)))
    (B : ModularGraphRealization (closure (pairTomitaGraph N omega'))) :
    (∀ x, C.U (A.J x)=B.J (C.U x)) ∧
    (∀ t x, C.U (resolventImaginaryPower A.R A.nonneg A.le_one A.injective A.complement_injective t x) =
      resolventImaginaryPower B.R B.nonneg B.le_one B.injective B.complement_injective t (C.U x)) := …
```

### `TGLExt.O16.RecognitionReadout` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/RecognitionReadout.lean)

**structure** `ORDEM016.D6.ModularReadout`

> Independent modular readout, characterized on its own dense damped range.
> This is an analytic obligation, not an equation between different horizons.

```lean
structure ModularReadout {G : Set (H × H)} (A : ModularGraphRealization G) where
  flow : ℝ → H ≃ₗᵢ[ℂ] H
  spectral_readout : ∀ t x, flow t (resolventDampingOperator A.R x) =
    resolventPhaseOperator A.R t x
```

**theorem** `ORDEM016.D6.readout_eq_imaginary_power` (proof elided · prova elidida)

```lean
theorem readout_eq_imaginary_power {G : Set (H × H)}
    (A : ModularGraphRealization G) (F : ModularReadout A) (t : ℝ) (x : H) :
    F.flow t x = resolventImaginaryPower A.R A.nonneg A.le_one
      A.injective A.complement_injective t x := …
```

**theorem** `ORDEM016.D6.recognizes_independent_readouts` (proof elided · prova elidida)

```lean
theorem recognizes_independent_readouts {G G' : Set (H × H)}
    (U : H ≃ₗᵢ[ℂ] H)
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (A : ModularGraphRealization G) (B : ModularGraphRealization G')
    (F : ModularReadout A) (F' : ModularReadout B) (t : ℝ) (x : H) :
    U (F.flow t x)=F'.flow t (U x) := …
```

**theorem** `ORDEM016.D6.same_horizon_by_content_readout` (proof elided · prova elidida)

> Proposed content clause to accompany, not masquerade as, definitional identity.
> The result mentions the flows given before recognition, rather than renamed copies.
> No physical KMS/BW hypotheses of ContratoH2 are discharged by this bridge.

```lean
theorem same_horizon_by_content_readout
    {M N : StarSubalgebra ℂ (H →L[ℂ] H)} {omega omega' : H}
    (C : ReconhecimentoPeloConteudo M N omega omega')
    (A : ModularGraphRealization (closure (pairTomitaGraph M omega)))
    (B : ModularGraphRealization (closure (pairTomitaGraph N omega')))
    (F : ModularReadout A) (F' : ModularReadout B) :
    (∀ x, C.U (A.J (C.U.symm x))=B.J x) ∧
    (∀ t x, C.U (F.flow t (C.U.symm x))=F'.flow t x) := …
```

### `TGLExt.O16.RecognitionSquare` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/RecognitionSquare.lean)

**def** `ORDEM016.D6.antilinearSquareGraph`

> Graph of S* S for an antilinear S, given by the adjoint pairing.
> For an arbitrary relation this definition alone asserts neither density
> nor selfadjointness. Those analytic properties are not hidden premises.

```lean
def antilinearSquareGraph (G : Set (H × H)) : Set (H × H) :=
  {p | ∃ sx : H, (p.1,sx) ∈ G ∧ ∀ y sy : H, (y,sy) ∈ G →
    inner ℂ p.2 y = inner ℂ sy sx}
```

**theorem** `ORDEM016.D6.unitary_square_graph_forward` (proof elided · prova elidida)

```lean
theorem unitary_square_graph_forward (U : H ≃ₗᵢ[ℂ] K)
    (G : Set (H × H)) (G' : Set (K × K))
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (x z : H) (hx : (x,z) ∈ antilinearSquareGraph G) :
    (U x,U z) ∈ antilinearSquareGraph G' := …
```

**theorem** `ORDEM016.D6.recognition_square_graph_forward` (proof elided · prova elidida)

```lean
theorem recognition_square_graph_forward
    {M : StarSubalgebra ℂ (H →L[ℂ] H)} {N : StarSubalgebra ℂ (K →L[ℂ] K)}
    {omega : H} {omega' : K} (R : ReconhecimentoPeloConteudo M N omega omega')
    (x z : H) (hx : (x,z) ∈ antilinearSquareGraph (closure (pairTomitaGraph M omega))) :
    (R.U x,R.U z) ∈ antilinearSquareGraph (closure (pairTomitaGraph N omega')) := …
```

**theorem** `ORDEM016.D6.unitary_recognizes_square_resolvent` (proof elided · prova elidida)

> Resolvents supplied independently are identified using their graph
> realizations. The intertwining equation is proved, not a record field.

```lean
theorem unitary_recognizes_square_resolvent (U : H ≃ₗᵢ[ℂ] K)
    (G : Set (H × H)) (G' : Set (K × K))
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (A : H →L[ℂ] H) (B : K →L[ℂ] K)
    (ha : ∀ z : H, (A z,z-A z) ∈ antilinearSquareGraph G)
    (hb : ∀ x y : K, (x,y) ∈ antilinearSquareGraph G' → B (x+y)=x)
    (z : H) : U (A z)=B (U z) := …
```

### `TGLExt.O16.ResolventBoundedTransform_v3` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ResolventBoundedTransform_v3.lean)

**theorem** `ChatgptAudit.UnboundedTransform016.resolvent_bounded_transform_action` (proof elided · prova elidida)

> This is the actual product D sqrt(R), evaluated on its proven domain.

```lean
theorem resolvent_bounded_transform_action (x : H) :
    resolventSquareRoot R hR hi
      (boundedGraphLift (CFC.sqrt R) (CFC.sqrt (1-R)) (positive_sqrt_injective R hR hi) x) =
      CFC.sqrt (1-R) x := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.resolvent_bounded_transform_kernel` (proof elided · prova elidida)

```lean
theorem resolvent_bounded_transform_kernel :
    ambientKernel (resolventSquareRoot R hR hi) = (CFC.sqrt (1-R)).ker := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.resolvent_bounded_transform_gap` (proof elided · prova elidida)

```lean
theorem resolvent_bounded_transform_gap (γ : ℝ) (hγ : 0 ≤ γ)
    (hgap : ∀ u : (resolventSquareRoot R hR hi).domain,
      (u : H) ∈ (ambientKernel (resolventSquareRoot R hR hi))ᗮ →
        γ*‖(u : H)‖ ≤ ‖resolventSquareRoot R hR hi u‖) :
    ∀ x ∈ (CFC.sqrt (1-R)).kerᗮ,
      (γ/Real.sqrt (1+γ^2))*‖x‖ ≤ ‖CFC.sqrt (1-R) x‖ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.resolvent_bounded_transform_contraction` (proof elided · prova elidida)

```lean
theorem resolvent_bounded_transform_contraction (x : H) :
    ‖CFC.sqrt (1-R) x‖ ≤ ‖x‖ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.resolvent_is_inverse_one_add_square` (proof elided · prova elidida)

```lean
theorem resolvent_is_inverse_one_add_square (z : H) :
    ∃ u : (partialOperatorSquare (resolventSquareRoot R hR hi)).domain,
      (u : H)=R z ∧ (u : H)+partialOperatorSquare (resolventSquareRoot R hR hi) u=z := …
```

### `TGLExt.O16.RetaDeLuzBorchersAudited` · v375 · 29 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/RetaDeLuzBorchersAudited.lean)

> # A RETA DE LUZ: a representacao de energia positiva do grupo ax+b e a relacao de Borchers
>   [RASCUNHO DE GERENCIA — frente forma_inscrita_da_luz/habitante_v3, 23/09/2026; scratchpad;
>    NAO cunha nome reservado; NAO toca o kernel; NAO move o gate]
>
>   Modelo: o espaco de uma particula da reta de luz, em RAPIDEZ xi = log p (p > 0 o momento nulo):
>   L^2(R_+, dp/p) = L^2(R, dxi) (a medida invariante de dilatacao dp/p vira Lebesgue em xi).
>
>     translacao nula   U(a) f (xi) = exp(i a e^xi) f(xi)       (gerador P = e^xi > 0: ENERGIA POSITIVA)
>     dilatacao         D(s) f (xi) = f(xi - s)                  (o boost da cunha, lido na reta)
>
>   O que este arquivo PROVA [DERIVED, kernel Lean, zero sorry]:
>     (1) U e grupo:  U 0 = 1,  U (a + b) = U a * U b;
>     (2) D e grupo de isometrias: D 0 = id, D (s + t) = D s ∘ D t, D s ∘ D (-s) = id;
>     (3) ★ a RELACAO DE BORCHERS como identidade entre operadores concretos:
>             D s * U a * D (-s) = U (e^{-s} a);
>         e, com Delta^{it} := D(2 pi t) (a normalizacao de Bisognano--Wichmann),
>             Delta^{it} U(a) Delta^{-it} = U(e^{-2 pi t} a);
>     (4) FIDELIDADE na reta: U a = 1 -> a = 0;
>     (5) a PAREDE DE TIPO: nenhuma representacao de R^4 que se fatora por UM funcional linear (a reta de luz
>         sozinha) satisfaz a fidelidade em Fin 4 -> R: existe a /= 0 com U4 a = 1.
>
>   O que este arquivo NAO prova [OPEN]:
>     * que D(2 pi t) E o grupo modular de algum subespaco padrao K (a identificacao modular: Borchers/BGL
>       Thm 3.2 dizem que, dado K com (3.1)-(3.2), U(a)K ⊆ K (a ≥ 0) <-> energia positiva; aqui Delta^{it} e
>       DEFINIDO pela dilatacao, logo (3) com o fator 2 pi e DEFINICIONAL, nao o teorema de Borchers);
>     * espectro continuo de D (ausencia de autovetores) — proximo elo;
>     * a segunda quantizacao (vacuo, rede de von Neumann) — sem ela nao ha TGLSpecificAQFTWitness;
>     * a cunha 3+1 (representacao de Wigner de massa zero).
>   beta nao aparece. Nada aqui e fisica confirmada.

**abbrev** `FormaInscrita.RetaDeLuz.L2R`

> o espaco de uma particula da reta de luz, em rapidez.

```lean
abbrev L2R := Lp ℂ 2 (volume : Measure ℝ)
```

**def** `FormaInscrita.RetaDeLuz.nullMomentum`

> o momento nulo em rapidez: p(xi) = e^xi > 0.

```lean
def nullMomentum (ξ : ℝ) : ℝ := Real.exp ξ
```

**theorem** `FormaInscrita.RetaDeLuz.nullMomentum_pos` (proof elided · prova elidida)

```lean
theorem nullMomentum_pos (ξ : ℝ) : 0 < nullMomentum ξ := …
```

**theorem** `FormaInscrita.RetaDeLuz.nullMomentum_range` (proof elided · prova elidida)

> [DERIVED] o espectro do gerador e EXATAMENTE (0, ∞): energia positiva, sem zero (sem modo invariante).

```lean
theorem nullMomentum_range : Set.range nullMomentum = Set.Ioi 0 := …
```

**def** `FormaInscrita.RetaDeLuz.transSymbol`

> o simbolo da translacao nula por a.

```lean
def transSymbol (a ξ : ℝ) : ℂ := Complex.exp (Complex.I * ((a * nullMomentum ξ : ℝ) : ℂ))
```

**theorem** `FormaInscrita.RetaDeLuz.transSymbol_norm` (proof elided · prova elidida)

```lean
theorem transSymbol_norm (a ξ : ℝ) : ‖transSymbol a ξ‖ = 1 := …
```

**theorem** `FormaInscrita.RetaDeLuz.transSymbol_continuous` (proof elided · prova elidida)

```lean
theorem transSymbol_continuous (a : ℝ) : Continuous (transSymbol a) := …
```

**theorem** `FormaInscrita.RetaDeLuz.transSymbol_zero` (proof elided · prova elidida)

```lean
theorem transSymbol_zero (ξ : ℝ) : transSymbol 0 ξ = 1 := …
```

**theorem** `FormaInscrita.RetaDeLuz.transSymbol_add` (proof elided · prova elidida)

```lean
theorem transSymbol_add (a b ξ : ℝ) :
    transSymbol (a + b) ξ = transSymbol a ξ * transSymbol b ξ := …
```

**theorem** `FormaInscrita.RetaDeLuz.transSymbol_shift` (proof elided · prova elidida)

> [DERIVED] a covariancia do simbolo sob a dilatacao: o nucleo da relacao de Borchers.

```lean
theorem transSymbol_shift (a s ξ : ℝ) :
    transSymbol a (ξ + -s) = transSymbol (Real.exp (-s) * a) ξ := …
```

**def** `FormaInscrita.RetaDeLuz.symbolLinf`

> o simbolo como vetor de L^∞.

```lean
def symbolLinf (a : ℝ) : Lp ℂ ∞ (volume : Measure ℝ) :=
  (memLp_top_of_bound (transSymbol_continuous a).aestronglyMeasurable 1
    (Eventually.of_forall fun ξ => (transSymbol_norm a ξ).le)).toLp _
```

**theorem** `FormaInscrita.RetaDeLuz.symbolLinf_ae` (proof elided · prova elidida)

```lean
theorem symbolLinf_ae (a : ℝ) : symbolLinf a =ᵐ[volume] transSymbol a := …
```

**def** `FormaInscrita.RetaDeLuz.U`

> **U(a)** — a translacao nula, pelo mapa de Holder L^∞ × L^2 → L^2.

```lean
def U (a : ℝ) : L2R →L[ℂ] L2R :=
  (ContinuousLinearMap.lsmul ℂ ℂ).holderL volume ∞ 2 2 (symbolLinf a)
```

**theorem** `FormaInscrita.RetaDeLuz.U_ae` (proof elided · prova elidida)

```lean
theorem U_ae (a : ℝ) (f : L2R) : U a f =ᵐ[volume] fun ξ => transSymbol a ξ * f ξ := …
```

**theorem** `FormaInscrita.RetaDeLuz.U_zero` (proof elided · prova elidida)

> [DERIVED] U 0 = 1.

```lean
theorem U_zero : U 0 = 1 := …
```

**theorem** `FormaInscrita.RetaDeLuz.U_add` (proof elided · prova elidida)

> [DERIVED] U (a + b) = U a * U b.

```lean
theorem U_add (a b : ℝ) : U (a + b) = U a * U b := …
```

**theorem** `FormaInscrita.RetaDeLuz.shift_mp` (proof elided · prova elidida)

```lean
theorem shift_mp (s : ℝ) : MeasurePreserving (fun ξ : ℝ => ξ + -s) volume volume := …
```

**def** `FormaInscrita.RetaDeLuz.D`

> **D(s)** — a dilatacao, como isometria linear de L^2 (composicao com xi ↦ xi - s).

```lean
def D (s : ℝ) : L2R →ₗᵢ[ℂ] L2R :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun ξ : ℝ => ξ + -s) (shift_mp s)
```

**theorem** `FormaInscrita.RetaDeLuz.D_ae` (proof elided · prova elidida)

```lean
theorem D_ae (s : ℝ) (f : L2R) : D s f =ᵐ[volume] fun ξ => f (ξ + -s) := …
```

**theorem** `FormaInscrita.RetaDeLuz.D_add` (proof elided · prova elidida)

> [DERIVED] D (s + t) = D s ∘ D t (lei de grupo).

```lean
theorem D_add (s t : ℝ) (f : L2R) : D (s + t) f = D s (D t f) := …
```

**theorem** `FormaInscrita.RetaDeLuz.D_zero` (proof elided · prova elidida)

```lean
theorem D_zero (f : L2R) : D 0 f = f := …
```

**theorem** `FormaInscrita.RetaDeLuz.D_inv` (proof elided · prova elidida)

```lean
theorem D_inv (s : ℝ) (f : L2R) : D s (D (-s) f) = f := …
```

**theorem** `FormaInscrita.RetaDeLuz.borchers_dilation` (proof elided · prova elidida)

> [DERIVED] ★ D(s) U(a) D(-s) = U(e^{-s} a): a dilatacao contrai a translacao nula.

```lean
theorem borchers_dilation (s a : ℝ) (f : L2R) :
    D s (U a (D (-s) f)) = U (Real.exp (-s) * a) f := …
```

**def** `FormaInscrita.RetaDeLuz.modularCandidate`

> o grupo «modular» na normalizacao de Bisognano--Wichmann: Delta^{it} := D(2 pi t).
>     ⚠ DEFINICAO: que isto seja o grupo modular de um subespaco padrao e [OPEN] neste arquivo.

```lean
def modularCandidate (t : ℝ) : L2R →ₗᵢ[ℂ] L2R := D (2 * Real.pi * t)
```

**theorem** `FormaInscrita.RetaDeLuz.borchers_bw_form` (proof elided · prova elidida)

> [DERIVED, definicional no fator 2 pi] Delta^{it} U(a) Delta^{-it} = U(e^{-2 pi t} a).

```lean
theorem borchers_bw_form (t a : ℝ) (f : L2R) :
    modularCandidate t (U a (modularCandidate (-t) f)) = U (Real.exp (-(2 * Real.pi * t)) * a) f := …
```

**theorem** `FormaInscrita.RetaDeLuz.transSymbol_ne_one` (proof elided · prova elidida)

> [DERIVED] o simbolo nao e identicamente 1 se a ≠ 0: em xi0 = log(pi/|a|) ele vale −1.

```lean
theorem transSymbol_ne_one {a : ℝ} (ha : a ≠ 0) : ∃ ξ : ℝ, transSymbol a ξ ≠ 1 := …
```

**theorem** `FormaInscrita.RetaDeLuz.U_faithful` (proof elided · prova elidida)

> [DERIVED] ★ FIDELIDADE: so a translacao nula age trivialmente na reta de luz.

```lean
theorem U_faithful (a : ℝ) (h : U a = 1) : a = 0 := …
```

**theorem** `FormaInscrita.RetaDeLuz.lightray_not_faithful_in_four` (proof elided · prova elidida)

> [DERIVED] ★ toda «translacao de R^4» que se fatora por UM funcional linear (U4 = F ∘ ℓ, F 0 = 1) tem
>     uma translacao NAO nula agindo trivialmente: a reta de luz sozinha NAO habita `translations_faithful`
>     do contrato v3/v3.1 (Fin 4 → ℝ).

```lean
theorem lightray_not_faithful_in_four {X : Type*} (F : ℝ → X) (x1 : X) (hF : F 0 = x1)
    (ℓ : (Fin 4 → ℝ) →ₗ[ℝ] ℝ) :
    ∃ a : Fin 4 → ℝ, a ≠ 0 ∧ F (ℓ a) = x1 := …
```

**theorem** `FormaInscrita.RetaDeLuz.lightray_lift_not_faithful` (proof elided · prova elidida)

> a instancia: a reta de luz levantada a R^4 pela coordenada nula a⁺ = a⁰ + a¹ nao e fiel.

```lean
theorem lightray_lift_not_faithful :
    ∃ a : Fin 4 → ℝ, a ≠ 0 ∧ U (a 0 + a 1) = 1 := …
```

### `TGLExt.O16.RotationGeneratorBridges` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/RotationGeneratorBridges.lean)

**theorem** `ChatgptAudit.Wick016.genK_eq_Grot` (proof elided · prova elidida)

```lean
theorem genK_eq_Grot : TGLExt.genK = TGLExt.Grot := …
```

**theorem** `ChatgptAudit.Wick016.rotGen_complex_eq_Grot` (proof elided · prova elidida)

```lean
theorem rotGen_complex_eq_Grot : TGLExt.rotGen.map Complex.ofReal = TGLExt.Grot := …
```

**theorem** `ChatgptAudit.Wick016.exp_genK_eq_rotation` (proof elided · prova elidida)

```lean
theorem exp_genK_eq_rotation (phi : ℝ) :
    exp ((phi : ℂ) • TGLExt.genK) = TGLExt.Smat phi := …
```

**theorem** `ChatgptAudit.Wick016.exp_complex_rotGen_eq_rotation` (proof elided · prova elidida)

```lean
theorem exp_complex_rotGen_eq_rotation (phi : ℝ) :
    exp ((phi : ℂ) • TGLExt.rotGen.map Complex.ofReal) = TGLExt.Smat phi := …
```

**theorem** `ChatgptAudit.Wick016.wick_boost_eq_exp_genK` (proof elided · prova elidida)

```lean
theorem wick_boost_eq_exp_genK (phi : ℝ) :
    wickW⁻¹ * complexBoost (Complex.I*(phi : ℂ)) * wickW =
      exp ((phi : ℂ) • TGLExt.genK) := …
```

**theorem** `ChatgptAudit.Wick016.wick_boost_eq_exp_rotGen` (proof elided · prova elidida)

```lean
theorem wick_boost_eq_exp_rotGen (phi : ℝ) :
    wickW⁻¹ * complexBoost (Complex.I*(phi : ℂ)) * wickW =
      exp ((phi : ℂ) • TGLExt.rotGen.map Complex.ofReal) := …
```

### `TGLExt.O16.SameSquareDomain` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/SameSquareDomain.lean)

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_graph_range_closed` (proof elided · prova elidida)

```lean
theorem selfadjoint_graph_range_closed (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    IsClosed (Set.range (fun x : D.domain => ((x : H),D x))) := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.sameSquare_norm_core` (proof elided · prova elidida)

```lean
theorem sameSquare_norm_core (D E Q : H →ₗ.[ℂ] H)
    (hd : IsSelfAdjoint D) (he : IsSelfAdjoint E)
    (hdq : partialOperatorSquare D=Q) (heq : partialOperatorSquare E=Q)
    (x : Q.domain) :
    ‖D (Submodule.inclusion (partialSquare_domain_le D Q hdq) x)‖ =
      ‖E (Submodule.inclusion (partialSquare_domain_le E Q heq) x)‖ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.sameSquare_domain_le` (proof elided · prova elidida)

```lean
theorem sameSquare_domain_le (D E Q : H →ₗ.[ℂ] H)
    (hd : IsSelfAdjoint D) (he : IsSelfAdjoint E)
    (hdq : partialOperatorSquare D=Q) (heq : partialOperatorSquare E=Q) :
    D.domain ≤ E.domain := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.sameSquare_domain_eq` (proof elided · prova elidida)

```lean
theorem sameSquare_domain_eq (D E Q : H →ₗ.[ℂ] H)
    (hd : IsSelfAdjoint D) (he : IsSelfAdjoint E)
    (hdq : partialOperatorSquare D=Q) (heq : partialOperatorSquare E=Q) :
    D.domain=E.domain := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.sameSquare_norm_full` (proof elided · prova elidida)

```lean
theorem sameSquare_norm_full (D E Q : H →ₗ.[ℂ] H)
    (hd : IsSelfAdjoint D) (he : IsSelfAdjoint E)
    (hdq : partialOperatorSquare D=Q) (heq : partialOperatorSquare E=Q)
    (x : D.domain) :
    ‖D x‖ = ‖E (Submodule.inclusion (sameSquare_domain_le D E Q hd he hdq heq) x)‖ := …
```

### `TGLExt.O16.ScalarGraphRealization_v3` · v375 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ScalarGraphRealization_v3.lean)

**theorem** `ORDEM016.D6.scalar_square_relation` (proof elided · prova elidida)

> Identify our adjoint-pairing relation with the existing maximal composition.
> This is the scalar GNS construction, not a photon-net identification.

```lean
theorem scalar_square_relation :
    antilinearSquareGraph (closure (scalarTomitaGraph P)) = (scalarTomitaSquare P).graph := …
```

**theorem** `ORDEM016.D6.scalar_resolvent_in_relation` (proof elided · prova elidida)

```lean
theorem scalar_resolvent_in_relation (z : ScalarGNSHilbert P) :
    (scalarTomitaResolvent P z,z-scalarTomitaResolvent P z) ∈
      antilinearSquareGraph (closure (scalarTomitaGraph P)) := …
```

**theorem** `ORDEM016.D6.scalar_resolvent_inverse_relation` (proof elided · prova elidida)

```lean
theorem scalar_resolvent_inverse_relation (x y : ScalarGNSHilbert P)
    (h : (x,y) ∈ antilinearSquareGraph (closure (scalarTomitaGraph P))) :
    scalarTomitaResolvent P (x+y)=x := …
```

**theorem** `ORDEM016.D6.sqrt_damping_factorization` (proof elided · prova elidida)

```lean
theorem sqrt_damping_factorization {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (R : H →L[ℂ] H) (hR : 0 ≤ R) (h1 : R ≤ 1) :
    CFC.sqrt (resolventDampingOperator R)=CFC.sqrt R*CFC.sqrt (1-R) := …
```

**def** `ORDEM016.D6.dampingRoot`

```lean
def dampingRoot {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (R : H →L[ℂ] H) : H →L[ℂ] H := CFC.sqrt (resolventDampingOperator R)
```

**theorem** `ORDEM016.D6.damping_root_in_partial_graph` (proof elided · prova elidida)

```lean
theorem damping_root_in_partial_graph {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (R : H →L[ℂ] H) (hR : 0 ≤ R) (hi : Function.Injective R) (h1 : R ≤ 1) (z : H) :
    (R z,dampingRoot R z) ∈ (resolventSquareRoot R hR hi).graph := …
```

**theorem** `ORDEM016.D6.scalar_polar_regularized` (proof elided · prova elidida)

```lean
theorem scalar_polar_regularized (z : ScalarGNSHilbert P) :
    (scalarTomitaResolvent P z,scalarTomitaPolarFactor P (dampingRoot (scalarTomitaResolvent P) z)) ∈
      closure (scalarTomitaGraph P) := …
```

**def** `ORDEM016.D6.scalarGraphRealization`

> A concrete analytic realization already present in the scalar GNS tower.
> It does not identify this graph with the physical photon wedge graph.

```lean
def scalarGraphRealization : ModularGraphRealization (closure (scalarTomitaGraph P)) where
  R := scalarTomitaResolvent P
  nonneg := scalarTomitaResolvent_nonneg P
  le_one := scalarTomitaResolvent_le_one P
  injective := scalarTomitaResolvent_injective P
  complement_injective := scalarTomitaResolvent_complement_injective P
  resolvent_mem := scalar_resolvent_in_relation P
  resolvent_inverse := scalar_resolvent_inverse_relation P
  graph_functional := scalarTomitaGraph_closure_single_valued P
  J := scalarTomitaPolarFactor P
  polar_regularized := scalar_polar_regularized P
```

**def** `ORDEM016.D6.scalarGraphReadout`

```lean
def scalarGraphReadout : ModularReadout (scalarGraphRealization P) where
  flow := scalarTomitaImaginaryPower P
  spectral_readout := scalarTomitaImaginaryPower_damping P
```

### `TGLExt.O16.ScreenMetricAlgebra_v3` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ScreenMetricAlgebra_v3.lean)

**def** `ChatgptAudit.ScreenMetric016.screenMetric`

```lean
def screenMetric (a : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.diagonal ![0,0,-a,-a]
```

**theorem** `ChatgptAudit.ScreenMetric016.screenMetric_zero` (proof elided · prova elidida)

```lean
theorem screenMetric_zero : screenMetric 0 = 0 := …
```

**theorem** `ChatgptAudit.ScreenMetric016.screenMetric_symmetric` (proof elided · prova elidida)

```lean
theorem screenMetric_symmetric (a : ℝ) : Matrix.transpose (screenMetric a)=screenMetric a := …
```

**theorem** `ChatgptAudit.ScreenMetric016.screenMetric_gauge` (proof elided · prova elidida)

```lean
theorem screenMetric_gauge (a : ℝ) : (screenMetric a).mulVec ![1,1,0,0]=0 := …
```

**theorem** `ChatgptAudit.ScreenMetric016.screenMetric_area` (proof elided · prova elidida)

```lean
theorem screenMetric_area (a : ℝ) :
    -((screenMetric a) 2 2+(screenMetric a) 3 3)/2=a := …
```

