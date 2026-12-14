<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 63 of 138 · parte 63 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_062.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_064.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ContratoQG_v31_Teoremas` · v375 · 95 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContratoQG_v31_Teoremas.lean)

> # CONTRATO v3.1 — OS TEOREMAS (leem os campos do tipo `ContratoQG_v31`)
>   [TGLExt — v371, pedra da gerência (25/09/2026), por ordem do operador «sim, entra tudo»; transposta de
>    `scratchpad\contrato_v3\v31\ContratoQG_v31_Teoremas.lean` (sha16 f4983661f5c3b763): mudam SÓ o caminho do módulo, os imports locais, o namespace da reta de luz
>    (se houver) e este cabeçalho; renomes para o índice da IALD não ver homônimo: screenBlock → screenBlockV31, response_covariant → response_covariant_v31.
>    NÃO cunha nome reservado; NÃO move o gate; PROVADA ≠ CONFIRMADA]
>
>   §A  unitariedade das translações.
>   §B  o que a v2 pedia como campo e a v3/v3.1 DERIVA (Δit fixa Ω; BW geométrico; Poincaré; não-trivial).
>   §C  ★★★ COERÊNCIA ESPECTRAL: todo habitante tem Δ^{it} SEM autovetor fora de ℂΩ (oposto da v2).
>   §C' ★ as paredes do cético 1 transpostas (T1–T4): U transversal, boost trivial, torre, momento nulo discreto.
>   §C''★ os certificados de sinal do cético 2 transpostos: inclusão semilateral, forma de Borchers, orientação.
>   §D  ★★ κ: Unruh como relação KMS (β_Killing·κ = 2π); κ = 1/ρ(N); κ FIXO dado N; (W,R) NÃO fixa κ.
>   §E  o implementador é ÚNICO.
>   §F  as energias: K = 2πB; ★ a energia BILATERAL não tem termo de 1ª ordem (cético 2, transposto).
>   §G  o frame.
>   §H  ★★★ H3 v3.1: a lei local ao longo do gerador; BH/Clausius/8πG como teoremas de JANELA (integração
>       exata); a energia nula não se anula; a expansão não é constante; G NÃO é predito (Jacobson).
>   §I  as paredes no par legado e contra translações que comutam com Δit.
>   §J  o import indexado.
>   β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.ContratoQGv31.U_neg_mul` (proof elided · prova elidida)

```lean
theorem U_neg_mul (a : Fin 4 → ℝ) : W.U (-a) * W.U a = 1 := …
```

**theorem** `TGLExt.ContratoQGv31.U_neg_apply` (proof elided · prova elidida)

```lean
theorem U_neg_apply (a : Fin 4 → ℝ) (x : W.H) : W.U (-a) (W.U a x) = x := …
```

**theorem** `TGLExt.ContratoQGv31.U_pos_neg_apply` (proof elided · prova elidida)

```lean
theorem U_pos_neg_apply (a : Fin 4 → ℝ) (x : W.H) : W.U a (W.U (-a) x) = x := …
```

**theorem** `TGLExt.ContratoQGv31.U_inner_adj` (proof elided · prova elidida)

```lean
theorem U_inner_adj (a : Fin 4 → ℝ) (x y : W.H) : ⟪W.U a x, y⟫_ℂ = ⟪x, W.U (-a) y⟫_ℂ := …
```

**theorem** `TGLExt.ContratoQGv31.U_norm` (proof elided · prova elidida)

```lean
theorem U_norm (a : Fin 4 → ℝ) (x : W.H) : ‖W.U a x‖ = ‖x‖ := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.Δit_vac` (proof elided · prova elidida)

> [DERIVED] Δ^{it} fixa o vácuo (de `bw` + `V_vac`).

```lean
theorem Δit_vac (C : ContratoH2 W R N) (t : ℝ) : C.Δit t W.vac = W.vac := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.bw_covariance` (proof elided · prova elidida)

> [DERIVED] Ad(Δ^{it}) é GEOMÉTRICO na rede: net(O) ↦ net(Λ(−2πt)O).

```lean
theorem bw_covariance (C : ContratoH2 W R N) (t : ℝ) (O : Set (Fin 4 → ℝ)) (T : W.H →L[ℂ] W.H)
    (hT : T ∈ W.net O) :
    (C.Δit t).conjStarAlgEquiv T ∈ W.net (wedgeBoostMap (-(2 * Real.pi * t)) '' O) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.poincare_relation` (proof elided · prova elidida)

> [DERIVED] Δ^{it} U(a) Δ^{−it} = U(Λ(−2πt)a).

```lean
theorem poincare_relation (C : ContratoH2 W R N) (t : ℝ) (a : Fin 4 → ℝ) :
    (C.Δit t).conjStarAlgEquiv (W.U a) = W.U (wedgeBoostMap (-(2 * Real.pi * t)) a) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.translates` (proof elided · prova elidida)

> [DERIVED] as translações não são triviais (fidelidade).

```lean
theorem translates (C : ContratoH2 W R N) : ∃ a : Fin 4 → ℝ, W.U a ≠ 1 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.eigen_null_correlation_dilation` (proof elided · prova elidida)

```lean
theorem eigen_null_correlation_dilation (C : ContratoH2 W R N) {ψ : W.H} {r : ℝ}
    (hψ : ∀ t : ℝ, C.Δit t ψ = ChatgptAudit.modularPhase t r • ψ) (t l : ℝ) :
    ⟪ψ, W.U ((l * Real.exp (-(2 * Real.pi * t))) • nullDir) ψ⟫_ℂ
      = ⟪ψ, W.U (l • nullDir) ψ⟫_ℂ := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.no_point_spectrum` (proof elided · prova elidida)

> [DERIVED] ★★★ O TEOREMA DE COERÊNCIA: em QUALQUER habitante da v3.1, Δ^{it} não tem autovetor fora
>     de ℂ·Ω (o OPOSTO de `contratoH2_forces_point_spectrum`, v2). Não usa energia positiva nem KMS.

```lean
theorem no_point_spectrum (C : ContratoH2 W R N) : NoEigenOutsideVacuum W C.Δit := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.trivial_boost_excluded` (proof elided · prova elidida)

> (T2, cético 1) grupo de boosts trivial não habita.

```lean
theorem trivial_boost_excluded (C : ContratoH2 W R N)
    (hV : ∀ s : ℝ, C.boost.V s = LinearIsometryEquiv.refl ℂ W.H) : False := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.boost_moves_null_eigen` (proof elided · prova elidida)

```lean
theorem boost_moves_null_eigen (C : ContratoH2 W R N) (ψ : W.H) (ω : ℝ)
    (h : ∀ l : ℝ, W.U (l • nullDir) ψ = Complex.exp (((l * ω : ℝ) : ℂ) * I) • ψ) (s l : ℝ) :
    W.U (l • nullDir) (C.boost.V s ψ)
      = Complex.exp (((l * (Real.exp (-s) * ω) : ℝ) : ℂ) * I) • C.boost.V s ψ := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.null_eigen_orth` (proof elided · prova elidida)

```lean
theorem null_eigen_orth (ψ φ : W.H) (ω ω' : ℝ) (hne : ω' - ω ≠ 0)
    (hψ : ∀ l : ℝ, W.U (l • nullDir) ψ = Complex.exp (((l * ω : ℝ) : ℂ) * I) • ψ)
    (hφ : ∀ l : ℝ, W.U (l • nullDir) φ = Complex.exp (((l * ω' : ℝ) : ℂ) * I) • φ) :
    ⟪ψ, φ⟫_ℂ = 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.null_point_spectrum_excluded` (proof elided · prova elidida)

> (T4, cético 1) ★★ num habitante, todo autovetor das translações nulas está em ℂΩ (exclui U de momento
>     discreto — «de dimensão finita» ou de torre). Primeiro consumidor de `V_continuous`.

```lean
theorem null_point_spectrum_excluded (C : ContratoH2 W R N) (ψ : W.H) (ω : ℝ)
    (h : ∀ l : ℝ, W.U (l • nullDir) ψ = Complex.exp (((l * ω : ℝ) : ℂ) * I) • ψ) :
    ψ ∈ (ℂ ∙ W.vac) := …
```

**theorem** `TGLExt.ContratoQGv31.transverse_U_excluded` (proof elided · prova elidida)

> (T1, cético 1) U que só lê as coordenadas transversais não habita.

```lean
theorem transverse_U_excluded {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization}
    (hU : ∀ a : Fin 4 → ℝ, W.U a = W.U ![0, 0, a 2, a 3]) : IsEmpty (ContratoH2 W R N) := …
```

**theorem** `TGLExt.ContratoQGv31.discrete_null_momentum_excluded` (proof elided · prova elidida)

> (T4', cético 1) U de momento nulo discreto ⟹ vazio.

```lean
theorem discrete_null_momentum_excluded {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization}
    (hpt : ∃ (ψ : W.H) (ω : ℝ), ψ ∉ (ℂ ∙ W.vac) ∧
      ∀ l : ℝ, W.U (l • nullDir) ψ = Complex.exp (((l * ω : ℝ) : ℂ) * I) • ψ) :
    IsEmpty (ContratoH2 W R N) := …
```

**theorem** `TGLExt.ContratoQGv31.translate_null_subset` (proof elided · prova elidida)

```lean
theorem translate_null_subset (l : ℝ) (hl : 0 ≤ l) :
    TGL.SpecificAQFT.translate (l • nullDir) rightWedge ⊆ rightWedge := …
```

**theorem** `TGLExt.ContratoQGv31.halfsided_inclusion` (proof elided · prova elidida)

> [DERIVED] ★ (a) A INCLUSÃO SEMILATERAL, da covariância e da isotonia do kernel.

```lean
theorem halfsided_inclusion (W : TGLSpecificAQFTWitness) (l : ℝ) (hl : 0 ≤ l)
    (T : W.H →L[ℂ] W.H) (hT : T ∈ W.net rightWedge) :
    W.U (l • nullDir) * T * W.U (-(l • nullDir)) ∈ W.net rightWedge := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.contract_borchers_form` (proof elided · prova elidida)

> [DERIVED] ★ (b) A FORMA DE BORCHERS no contrato: Δ^{it} U(λn) Δ^{−it} = U(e^{−2πt}·λ·n).

```lean
theorem ContratoH2.contract_borchers_form {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} (C : ContratoH2 W R N) (t l : ℝ) :
    (C.Δit t).conjStarAlgEquiv (W.U (l • nullDir))
      = W.U ((Real.exp (-(2 * Real.pi * t)) * l) • nullDir) := …
```

**theorem** `TGLExt.ContratoQGv31.positiveEnergy_orientation` (proof elided · prova elidida)

> [DERIVED] (c) a orientação de `PositiveEnergy`: z ↦ e^{izλ} (λ ≥ 0) é limitada no semiplano superior.

```lean
theorem positiveEnergy_orientation (lam : ℝ) (hlam : 0 ≤ lam) (z : ℂ) (hz : 0 ≤ z.im) :
    ‖Complex.exp (I * z * lam)‖ ≤ 1 := …
```

**theorem** `TGLExt.ContratoQGv31.KMSAt.rescale` (proof elided · prova elidida)

> [DERIVED] REESCALA DO KMS: α KMS a β ⟹ τ ↦ α(cτ) KMS a β/c.

```lean
theorem KMSAt.rescale {W : TGLSpecificAQFTWitness} {α : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)} {β : ℝ}
    (h : KMSAt W α β) {c : ℝ} (hc : 0 < c) :
    KMSAt W (fun τ => α (c * τ)) (β / c) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.modular_is_boost_at_two_pi` (proof elided · prova elidida)

```lean
theorem modular_is_boost_at_two_pi (C : ContratoH2 W R N) :
    (fun t => C.Δit (-t)) = (fun t => C.boost.V (2 * Real.pi * t)) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.unruh_is_kms` (proof elided · prova elidida)

> [DERIVED] ★ UNRUH COMO RELAÇÃO KMS: o fluxo de Killing τ ↦ V(κτ) é KMS a β = 2π/κ. ⚠ (rodada 2) isto fixa
>     o PRODUTO β_Killing·κ = 2π — NÃO o valor de κ (cético 1, `kms_product_is_two_pi`).

```lean
theorem unruh_is_kms (C : ContratoH2 W R N) :
    KMSAt W C.killingFlow (2 * Real.pi / C.kappa) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.unruh_is_kms_temperature` (proof elided · prova elidida)

```lean
theorem unruh_is_kms_temperature (C : ContratoH2 W R N) :
    KMSAt W C.killingFlow (1 / C.unruhTemperature) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.kms_product_is_two_pi` (proof elided · prova elidida)

> [DERIVED] a relação que o tipo fixa: β_Killing·κ = 2π (a do cético 1).

```lean
theorem kms_product_is_two_pi (C : ContratoH2 W R N) :
    (2 * Real.pi / C.kappa) * C.kappa = 2 * Real.pi := …
```

**def** `TGLExt.ContratoQGv31.ContratoH2.refRadius`

> o raio de Rindler do relógio de N.

```lean
def refRadius (N : KillingNormalization) : ℝ := Real.sqrt (N.point 1 ^ 2 - N.point 0 ^ 2)
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.refRadius_pos` (proof elided · prova elidida)

```lean
theorem refRadius_pos (N : KillingNormalization) : 0 < refRadius N := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.kappa_mul_radius` (proof elided · prova elidida)

> [DERIVED] κ·ρ(N) = 1.

```lean
theorem kappa_mul_radius (C : ContratoH2 W R N) : C.kappa * refRadius N = 1 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.kappa_eq_inv_radius` (proof elided · prova elidida)

> [DERIVED] ★ κ = 1/ρ(N): o VALOR de κ é o do relógio externo.

```lean
theorem kappa_eq_inv_radius (C : ContratoH2 W R N) : C.kappa = 1 / refRadius N := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.kappa_fixed` (proof elided · prova elidida)

> [DERIVED] ★★ κ FIXO DADO N: dois habitantes de `ContratoH2 W R N` têm o MESMO κ (o `rekappa` do cético 1 e
>     o `regauge` do cético 2 NÃO habitam o mesmo tipo indexado).

```lean
theorem kappa_fixed (C C' : ContratoH2 W R N) : C.kappa = C'.kappa := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.no_rekappa` (proof elided · prova elidida)

```lean
theorem no_rekappa (C : ContratoH2 W R N) {κ' : ℝ} (h : κ' ≠ C.kappa) :
    ¬ ∃ C' : ContratoH2 W R N, C'.kappa = κ' := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.observer_unit_of_index` (proof elided · prova elidida)

> a unidade do Killing no relógio de N' com κ' = 1/ρ(N').

```lean
theorem observer_unit_of_index (N' : KillingNormalization) :
    minkowskiSq (killingField (1 / refRadius N') N'.point) = 1 := …
```

**def** `TGLExt.ContratoQGv31.ContratoH2.reindex`

> ★ RE-INDEXAR: de um habitante sobre N, outro sobre QUALQUER N' (mesmo Δit, boost, frame, bloco (P)).

```lean
def reindex (C : ContratoH2 W R N) (N' : KillingNormalization) : ContratoH2 W R N' where
  kappa := 1 / refRadius N'
  kappa_pos := by have := refRadius_pos N'; positivity
  Δit := C.Δit
  flow_implemented := C.flow_implemented
  kms := C.kms
  boost := C.boost
  bw := C.bw
  translations_continuous := C.translations_continuous
  translations_faithful := C.translations_faithful
  positive_energy := C.positive_energy
  null_ergodic := C.null_ergodic
  observer_unit := observer_unit_of_index N'
  E := C.E
  smooth_on := C.smooth_on
  det_unit_on := C.det_unit_on
  dragged := C.dragged
  fiducial_is_modular := by
    intro x hx
    obtain ⟨c, hc, h⟩ := C.fiducial_is_modular x hx
    have hk := C.kappa_pos
    have hr := refRadius_pos N'
    refine ⟨c * C.kappa * refRadius N', by positivity, ?_⟩
    rw [h]
    funext i
    simp only [killingField, Pi.smul_apply, smul_eq_mul]
    field_simp
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.kappa_is_input` (proof elided · prova elidida)

> [DERIVED] ★★ HONESTO: o par (W, R) NÃO fixa κ — se há habitante sobre algum N, há sobre TODO N'. O valor
>     de κ é o [INPUT] N; a v3.1 NÃO «fixa o parâmetro espectral» a partir do par.

```lean
theorem kappa_is_input (h : Nonempty (ContratoH2 W R N)) (N' : KillingNormalization) :
    Nonempty (ContratoH2 W R N') := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.killingFlow_add` (proof elided · prova elidida)

```lean
theorem killingFlow_add (C : ContratoH2 W R N) (τ σ : ℝ) :
    C.killingFlow (τ + σ) = (C.killingFlow σ).trans (C.killingFlow τ) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.killingFlow_zero` (proof elided · prova elidida)

```lean
theorem killingFlow_zero (C : ContratoH2 W R N) :
    C.killingFlow 0 = LinearIsometryEquiv.refl ℂ W.H := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.modularEnergy_of_boostEnergy` (proof elided · prova elidida)

```lean
theorem modularEnergy_of_boostEnergy (C : ContratoH2 W R N) {ψ : W.H} {b : ℝ}
    (h : HasBoostEnergy C.boost.V ψ b) : HasModularEnergy C.Δit ψ (2 * Real.pi * b) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.modularEnergy_unique` (proof elided · prova elidida)

```lean
theorem modularEnergy_unique {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    {D : ℝ → (H ≃ₗᵢ[ℂ] H)} {ψ : H} {k k' : ℝ}
    (h : HasModularEnergy D ψ k) (h' : HasModularEnergy D ψ k') : k = k' := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.vac_modularEnergy` (proof elided · prova elidida)

```lean
theorem vac_modularEnergy (C : ContratoH2 W R N) : HasModularEnergy C.Δit W.vac 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.vac_boostEnergy` (proof elided · prova elidida)

```lean
theorem vac_boostEnergy (C : ContratoH2 W R N) : HasBoostEnergy C.boost.V W.vac 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.inner_vac_Δit` (proof elided · prova elidida)

```lean
theorem inner_vac_Δit (C : ContratoH2 W R N) (t : ℝ) (φ : W.H) :
    ⟪W.vac, C.Δit t φ⟫_ℂ = ⟪W.vac, φ⟫_ℂ := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.bilateral_no_first_order` (proof elided · prova elidida)

> [DERIVED] ★★ (cético 2, CeticoFirstLaw.lean 39e2508fdde98aef, transposto) a energia modular BILATERAL da
>     perturbação Ω + εφ é ε²·k_φ: SEM termo de 1ª ordem. É por isso que o δS de H3 v3.1 NÃO é esta energia,
>     e sim a carga UNILATERAL do corte nulo (`windowEntropy`).

```lean
theorem bilateral_no_first_order (C : ContratoH2 W R N) {φ : W.H} {k : ℝ}
    (hk : HasModularEnergy C.Δit φ k) (ε : ℝ) :
    HasModularEnergy C.Δit (W.vac + (ε : ℂ) • φ) (ε ^ 2 * k) := …
```

**theorem** `TGLExt.ContratoQGv31.implementer_unique` (proof elided · prova elidida)

```lean
theorem implementer_unique {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    (D₁ D₂ : ℝ → (W.H ≃ₗᵢ[ℂ] W.H))
    (h₁v : ∀ t, D₁ t W.vac = W.vac) (h₂v : ∀ t, D₂ t W.vac = W.vac)
    (h₁ : ∀ (t : ℝ) (a : R.modular.wedgeAlgebra.toStarSubalgebra),
      ((R.modular.modularFlow t) a).val = (D₁ t).conjStarAlgEquiv a.val)
    (h₂ : ∀ (t : ℝ) (a : R.modular.wedgeAlgebra.toStarSubalgebra),
      ((R.modular.modularFlow t) a).val = (D₂ t).conjStarAlgEquiv a.val)
    (t : ℝ) : D₁ t = D₂ t := …
```

**theorem** `TGLExt.ContratoQGv31.tower_excluded` (proof elided · prova elidida)

> (T3, cético 1) ★ A TORRE: se um implementador do fluxo de R (fixando Ω) tem autovetor fora de ℂΩ, NENHUM
>     contrato v3.1 existe sobre (W, R, N).

```lean
theorem tower_excluded {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization}
    (D : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)) (hDv : ∀ t, D t W.vac = W.vac)
    (hD : ∀ (t : ℝ) (a : R.modular.wedgeAlgebra.toStarSubalgebra),
      ((R.modular.modularFlow t) a).val = (D t).conjStarAlgEquiv a.val)
    (hpt : ∃ (v : W.H) (r : ℝ), v ∉ (ℂ ∙ W.vac) ∧
      ∀ t : ℝ, D t v = ChatgptAudit.modularPhase t r • v) :
    IsEmpty (ContratoH2 W R N) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.Δit_determined` (proof elided · prova elidida)

```lean
theorem Δit_determined (C C' : ContratoH2 W R N) (t : ℝ) : C.Δit t = C'.Δit t := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.Δit_index_free` (proof elided · prova elidida)

> [DERIVED] o Δit NÃO depende do índice N (dois habitantes sobre N e N' têm o mesmo Δit).

```lean
theorem Δit_index_free {N' : KillingNormalization} (C : ContratoH2 W R N) (C' : ContratoH2 W R N')
    (t : ℝ) : C.Δit t = C'.Δit t := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.boostMat_det_isUnit` (proof elided · prova elidida)

```lean
theorem boostMat_det_isUnit (s : ℝ) : IsUnit (boostMat s).det := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.feeds_finite_face` (proof elided · prova elidida)

```lean
theorem feeds_finite_face (C : ContratoH2 W R N) {x : Fin 4 → ℝ} (hx : x ∈ rightWedge) :
    (C.E x)⁻¹ * C.E x = 1 ∧ LorentzByCongruence (solderMetric4 (C.E x)⁻¹) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.det_unit_along_orbit` (proof elided · prova elidida)

```lean
theorem det_unit_along_orbit (C : ContratoH2 W R N) (s : ℝ) {x : Fin 4 → ℝ} (hx : x ∈ rightWedge) :
    IsUnit (C.E (wedgeBoostMap s x)).det := …
```

**theorem** `TGLExt.ContratoQGv31.curvedFrame_not_dragged` (proof elided · prova elidida)

```lean
theorem curvedFrame_not_dragged :
    ¬ ∀ (s : ℝ) (x : Fin 4 → ℝ), x ∈ rightWedge →
        theCurvedFrame.E (wedgeBoostMap s x) = boostMat s * theCurvedFrame.E x := …
```

**theorem** `TGLExt.ContratoQGv31.curvedFrame_fiducial_not_modular` (proof elided · prova elidida)

```lean
theorem curvedFrame_fiducial_not_modular (κ : ℝ) :
    ¬ ∀ x ∈ rightWedge, ∃ c : ℝ, 0 < c ∧
        (fun i => theCurvedFrame.E x i 0) = c • killingField κ x := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.frame_ne_curvedFrame_by_drag` (proof elided · prova elidida)

```lean
theorem frame_ne_curvedFrame_by_drag (C : ContratoH2 W R N) : C.E ≠ theCurvedFrame.E := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.frame_ne_curvedFrame_by_fiducial` (proof elided · prova elidida)

```lean
theorem frame_ne_curvedFrame_by_fiducial (C : ContratoH2 W R N) : C.E ≠ theCurvedFrame.E := …
```

**theorem** `TGLExt.ContratoQGv31.shift_point` (proof elided · prova elidida)

> aritmética de pontos no gerador.

```lean
theorem shift_point (x : Fin 4 → ℝ) (l μ : ℝ) :
    (x + l • nullDir) + (μ - l) • nullDir = x + μ • nullDir := …
```

**theorem** `TGLExt.ContratoQGv31.nullPlaneCharge_of_zero` (proof elided · prova elidida)

> [DERIVED] a carga nula de uma energia nula identicamente nula é 0.

```lean
theorem nullPlaneCharge_of_zero {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H)
    (h : ∀ x, nullEnergy T ψ x = 0) : nullPlaneCharge T ψ = 0 := …
```

**theorem** `TGLExt.ContratoQGv31.nullEnergy_vac` (proof elided · prova elidida)

> [DERIVED] o vácuo não tem energia nula (T_vac).

```lean
theorem nullEnergy_vac {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (x : Fin 4 → ℝ) :
    nullEnergy T W.vac x = 0 := …
```

**theorem** `TGLExt.ContratoQGv31.nullEnergy_covariant` (proof elided · prova elidida)

> [DERIVED] a energia nula é covariante (T_covariant).

```lean
theorem nullEnergy_covariant {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (a : Fin 4 → ℝ)
    (ψ : W.H) (x : Fin 4 → ℝ) : nullEnergy T (W.U a ψ) x = nullEnergy T ψ (x - a) := …
```

**theorem** `TGLExt.ContratoQGv31.areaDensity_smul` (proof elided · prova elidida)

```lean
theorem areaDensity_smul (c : ℝ) (h : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) (x : Fin 4 → ℝ) :
    areaDensity (fun y => c • h y) x = c * areaDensity h x := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.response_vac` (proof elided · prova elidida)

> [DERIVED] a resposta do vácuo é nula (T_vac + propagator_zero).

```lean
theorem response_vac (C : ContratoH3 W R N T) : C.response W.vac = 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.response_covariant_v31` (proof elided · prova elidida)

> [DERIVED] ★ a COVARIÂNCIA DA RESPOSTA é teorema (T_covariant + propagator_covariant).

```lean
theorem response_covariant_v31 (C : ContratoH3 W R N T) (a : Fin 4 → ℝ) (ψ : W.H) (x : Fin 4 → ℝ) :
    C.response (W.U a ψ) x = C.response ψ (x - a) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.same_source_same_geometry` (proof elided · prova elidida)

> [DERIVED] ★★ MESMA FONTE, MESMA GEOMETRIA: dois estados com o mesmo ⟨T⟩ têm a mesma resposta (não há escolha
>     por estado — a objeção central dos dois céticos).

```lean
theorem same_source_same_geometry (C : ContratoH3 W R N T) {ψ φ : W.H} (h : T.T ψ = T.T φ) :
    C.response ψ = C.response φ := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.theta_along` (proof elided · prova elidida)

> [DERIVED] θ é a derivada da densidade de área em TODO parâmetro do gerador (não só em 0).

```lean
theorem theta_along (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible) (x : Fin 4 → ℝ)
    (l : ℝ) :
    HasDerivAt (fun μ => areaDensity (C.response ψ) (x + μ • nullDir))
      (C.theta ψ (x + l • nullDir)) l := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.theta_deriv_along` (proof elided · prova elidida)

> [DERIVED] a lei local em TODO parâmetro do gerador.

```lean
theorem theta_deriv_along (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) (l : ℝ) :
    HasDerivAt (fun μ => C.theta ψ (x + μ • nullDir))
      (-(8 * Real.pi * C.G) * nullEnergy T ψ (x + l • nullDir)) l := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.first_law_window` (proof elided · prova elidida)

> [DERIVED] ★★★ A PRIMEIRA LEI DA JANELA (integração EXATA, sem janela pequena): em todo gerador nulo por x,
>     para todo corte c e toda janela [c, d] cuja expansão se anula no fim (equilíbrio, θ(d) = 0),
>         a(d) − a(c) = 8πG ∫_c^d (λ − c) T_nn(x + λn) dλ.
>     Prova: F(μ) = (μ − c)θ(μ) − a(μ) tem F′ = (μ − c)·θ′ = −8πG(μ − c)T_nn (FTC).

```lean
theorem first_law_window (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) (c d : ℝ) (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowArea (C.response ψ) x c d = 8 * Real.pi * C.G * windowCharge T ψ x c d := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.bekenstein_hawking_window` (proof elided · prova elidida)

> [DERIVED] ★★ BEKENSTEIN–HAWKING DA JANELA: δS = δA/(4G), com δS = 2π × a carga unilateral do corte.

```lean
theorem bekenstein_hawking_window (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) (c d : ℝ) (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowEntropy T ψ x c d = windowArea (C.response ψ) x c d / (4 * C.G) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.clausius_window` (proof elided · prova elidida)

> [DERIVED] CLAUSIUS da janela: δQ = T_U·δS — IDENTIDADE (δS := δQ/T_U, a leitura do cético 2).

```lean
theorem clausius_window (C : ContratoH3 W R N T) (ψ : W.H) (x : Fin 4 → ℝ) (c d : ℝ) :
    windowHeat C.H2.kappa T ψ x c d = C.H2.unruhTemperature * windowEntropy T ψ x c d := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.einstein_coefficient_window` (proof elided · prova elidida)

> [DERIVED] ★ o 8πG da janela: δQ = κ·δA/(8πG).

```lean
theorem einstein_coefficient_window (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) (c d : ℝ) (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowHeat C.H2.kappa T ψ x c d
      = C.H2.kappa * windowArea (C.response ψ) x c d / (8 * Real.pi * C.G) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.kappa_cancels_window` (proof elided · prova elidida)

> [DERIVED] κ cancela: δQ/T_U = δS.

```lean
theorem kappa_cancels_window (C : ContratoH3 W R N T) (ψ : W.H) (x : Fin 4 → ℝ) (c d : ℝ) :
    windowHeat C.H2.kappa T ψ x c d / C.H2.unruhTemperature = windowEntropy T ψ x c d := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.nontrivial_null_energy` (proof elided · prova elidida)

> [DERIVED] ★ a energia nula NÃO se anula: há estado admissível e ponto com T_nn ≠ 0
>     (de `admissible_nontrivial` + `modular_charge`).

```lean
theorem nontrivial_null_energy (C : ContratoH3 W R N T) :
    ∃ ψ ∈ C.admissible, ∃ x : Fin 4 → ℝ, nullEnergy T ψ x ≠ 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.expansion_not_constant` (proof elided · prova elidida)

> [DERIVED] ★★ A EXPANSÃO NÃO É CONSTANTE: em todo habitante há estado admissível e gerador em que θ varia.
>     (Refuta todo «ajustador» cuja densidade de área é afim ao longo dos geradores.)

```lean
theorem expansion_not_constant (C : ContratoH3 W R N T) :
    ∃ ψ ∈ C.admissible, ∃ x : Fin 4 → ℝ, ∃ l : ℝ,
      C.theta ψ (x + l • nullDir) ≠ C.theta ψ (x + 0 • nullDir) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.response_not_identically_zero` (proof elided · prova elidida)

> [DERIVED] a resposta nula é recusada: se `response ψ = 0` para todo estado admissível, contradição.

```lean
theorem response_not_identically_zero (C : ContratoH3 W R N T) :
    ¬ ∀ ψ ∈ C.admissible, C.response ψ = 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.slope_response_excluded` (proof elided · prova elidida)

> [DERIVED] ★★ (refuta o ajustador «inclinação por estado» dos céticos, porte linear de `toyResp`/`expFrame`)
>     NENHUM habitante tem resposta da forma h_ψ(x) = (c(ψ)·x⁰)·M: a covariância força c ≡ 0, e então a
>     resposta é nula — recusada acima.

```lean
theorem slope_response_excluded (C : ContratoH3 W R N T) (c : W.H → ℝ)
    (M : Matrix (Fin 4) (Fin 4) ℝ) (hresp : ∀ ψ x, C.response ψ x = (c ψ * x 0) • M) : False := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.exp_response_excluded` (proof elided · prova elidida)

> [DERIVED] ★★ (refuta o porte exponencial do ajustador) NENHUM habitante tem resposta
>     h_ψ(x) = (e^{c(ψ)·x⁰} − 1)·M: a covariância força e^{−c(ψ)} = 1, logo c ≡ 0 e a resposta é nula.

```lean
theorem exp_response_excluded (C : ContratoH3 W R N T) (c : W.H → ℝ)
    (M : Matrix (Fin 4) (Fin 4) ℝ)
    (hresp : ∀ ψ x, C.response ψ x = (Real.exp (c ψ * x 0) - 1) • M) : False := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.slope_propagator_excluded` (proof elided · prova elidida)

> [DERIVED] ★★ o ajustador POR FONTE (o porte mais forte dos céticos na v3.1) é excluído: nenhum habitante
>     tem propagador da forma 𝔉(f)(x) = (c(f)·x⁰)·M.

```lean
theorem slope_propagator_excluded (C : ContratoH3 W R N T)
    (c : ((Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) → ℝ) (M : Matrix (Fin 4) (Fin 4) ℝ)
    (hP : ∀ f x, C.propagator f x = (c f * x 0) • M) : False := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.exp_propagator_excluded` (proof elided · prova elidida)

> [DERIVED] ★★ idem para o porte exponencial por fonte.

```lean
theorem exp_propagator_excluded (C : ContratoH3 W R N T)
    (c : ((Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) → ℝ) (M : Matrix (Fin 4) (Fin 4) ℝ)
    (hP : ∀ f x, C.propagator f x = (Real.exp (c f * x 0) - 1) • M) : False := …
```

**def** `TGLExt.ContratoQGv31.ContratoH3.rescaleG`

> ★ G NÃO É PREDITO (rota de Jacobson, G = 1/(4ħη) é entrada): de todo habitante sai outro, com o MESMO H2, a
>     MESMA classe e o MESMO T, e G' arbitrário — a resposta escala por G'/G. [KNOWN: Jacobson 1995.]

```lean
def rescaleG (C : ContratoH3 W R N T) (G' : ℝ) (hG' : 0 < G') : ContratoH3 W R N T where …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.G_not_predicted` (proof elided · prova elidida)

```lean
theorem G_not_predicted (C : ContratoH3 W R N T) (G' : ℝ) (hG' : 0 < G') :
    ∃ C' : ContratoH3 W R N T, C'.H2 = C.H2 ∧ C'.G = G' ∧ C'.admissible = C.admissible := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.theta_vac` (proof elided · prova elidida)

> [DERIVED] (lê `vac_admissible`) o VÁCUO ESTÁ EM EQUILÍBRIO: θ_Ω ≡ 0.

```lean
theorem theta_vac (C : ContratoH3 W R N T) (x : Fin 4 → ℝ) : C.theta W.vac x = 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.windowCharge_covariant` (proof elided · prova elidida)

```lean
theorem windowCharge_covariant (a : Fin 4 → ℝ) (ψ : W.H) (x : Fin 4 → ℝ) (c d : ℝ) :
    windowCharge T (W.U a ψ) x c d = windowCharge T ψ (x - a) c d := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.windowArea_covariant` (proof elided · prova elidida)

```lean
theorem windowArea_covariant (C : ContratoH3 W R N T) (a : Fin 4 → ℝ) (ψ : W.H) (x : Fin 4 → ℝ)
    (c d : ℝ) : windowArea (C.response (W.U a ψ)) x c d = windowArea (C.response ψ) (x - a) c d := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.first_law_translated` (proof elided · prova elidida)

> [DERIVED] ★ (lê `admissible_translate`) A LEI VALE EM TODA A FAMÍLIA TRANSLADADA DE HORIZONTES: a primeira
>     lei da janela do estado U(a)ψ no gerador por x é a do estado ψ no gerador por x − a — o mesmo G, o mesmo T.

```lean
theorem first_law_translated (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (a : Fin 4 → ℝ) (x : Fin 4 → ℝ) (c d : ℝ)
    (hθ : C.theta (W.U a ψ) (x + d • nullDir) = 0) :
    windowArea (C.response ψ) (x - a) c d = 8 * Real.pi * C.G * windowCharge T ψ (x - a) c d := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.response_null_null_zero` (proof elided · prova elidida)

> [DERIVED] (lê `lightcone_gauge`) o gerador continua NULO na métrica perturbada: δg_nn = nᵀ h n = 0.

```lean
theorem response_null_null_zero (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) : pairing (C.response ψ x) nullDir nullDir = 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.response_row_null` (proof elided · prova elidida)

> [DERIVED] (lê `response_symm` + `lightcone_gauge`) o gauge vale nos DOIS índices: nᵀ h = 0.

```lean
theorem response_row_null (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) : Matrix.vecMul nullDir (C.response ψ x) = 0 := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.areaDensity_is_linearized_area` (proof elided · prova elidida)

> [DERIVED] ★ (lê `background_screen_flat`) a DENSIDADE DE ÁREA LINEARIZADA É a variação de primeira ordem da
>     área da tela do FUNDO DE H2: d/dε √|det(tela(g_H2 + ε h))| em ε = 0 é −(h₂₂ + h₃₃)/2.

```lean
theorem areaDensity_is_linearized_area (C : ContratoH3 W R N T) {x : Fin 4 → ℝ} (hx : x ∈ rightWedge)
    (h : Matrix (Fin 4) (Fin 4) ℝ) :
    HasDerivAt (fun ε : ℝ => Real.sqrt |(screenBlockV31 (solderMetric4 (C.H2.E x)⁻¹ + ε • h)).det|)
      (-(h 2 2 + h 3 3) / 2) 0 := …
```

**def** `TGLExt.ContratoQGv31.ContratoH3.toHorizonData`

> a PROJEÇÃO no consumidor legado `HorizonEquilibriumData`, numa janela de equilíbrio DADA (os números são
>     CALCULADOS: δA = a(d) − a(c), δS = 2π·carga, δQ = κ·carga).

```lean
def toHorizonData (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible) (x : Fin 4 → ℝ)
    (c d : ℝ) (hθ : C.theta ψ (x + d • nullDir) = 0) : HorizonEquilibriumData where
  kappa := C.H2.kappa
  G := C.G
  G_pos := C.G_pos
  dA := windowArea (C.response ψ) x c d
  dS := windowEntropy T ψ x c d
  dQ := windowHeat C.H2.kappa T ψ x c d
  area_entropy := bekenstein_hawking_window C hψ x c d hθ
  clausius := by
    have := clausius_window C ψ x c d
    unfold ContratoH2.unruhTemperature at this
    exact this
```

**theorem** `TGLExt.ContratoQGv31.ContratoH3.feeds_the_master` (proof elided · prova elidida)

> [DERIVED] ★★ o contrato ALIMENTA o teorema mestre (v74), numa janela de equilíbrio dada.

```lean
theorem feeds_the_master (C : ContratoH3 W R N T)
    {L : Type} [Lattice L] [BoundedOrder L] {Tr : SubadditiveTraceData L}
    (S : SusyRelativeData L Tr) {x₀ : Fin 4 → ℝ} (hx₀ : x₀ ∈ rightWedge)
    {ψ : W.H} (hψ : ψ ∈ C.admissible) (x : Fin 4 → ℝ) (c d : ℝ)
    (hθ : C.theta ψ (x + d • nullDir) = 0) :
    (0 < Tr.tau S.ker ∧ Tr.tau S.ker < ⊤) ∧
      Tr.tau S.ker / Tr.tau S.ker = 1 ∧
      ((C.H2.E x₀)⁻¹ * C.H2.E x₀ = 1 ∧ LorentzByCongruence (solderMetric4 (C.H2.E x₀)⁻¹)) ∧
      (C.toHorizonData hψ x c d hθ).dQ = (C.toHorizonData hψ x c d hθ).kappa
        * (C.toHorizonData hψ x c d hθ).dA / (8 * Real.pi * (C.toHorizonData hψ x c d hθ).G) := …
```

**theorem** `TGLExt.ContratoQGv31.contratoH2_empty_of_unfaithful` (proof elided · prova elidida)

```lean
theorem contratoH2_empty_of_unfaithful (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization)
    (h : ∃ a : Fin 4 → ℝ, a ≠ 0 ∧ W.U a = 1) : IsEmpty (ContratoH2 W R N) := …
```

**theorem** `TGLExt.ContratoQGv31.contratoH2_empty_on_legacy` (proof elided · prova elidida)

```lean
theorem contratoH2_empty_on_legacy (N : KillingNormalization) :
    IsEmpty (ContratoH2 theSpecificAQFTWitness regularModularRealization N) := …
```

**theorem** `TGLExt.ContratoQGv31.contratoH3_empty_on_legacy` (proof elided · prova elidida)

```lean
theorem contratoH3_empty_on_legacy (N : KillingNormalization)
    (T : StressTensorData theSpecificAQFTWitness) :
    IsEmpty (ContratoH3 theSpecificAQFTWitness regularModularRealization N T) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.commuting_translations_excluded` (proof elided · prova elidida)

```lean
theorem ContratoH2.commuting_translations_excluded {W : TGLSpecificAQFTWitness}
    {R : TGLModularRealization W} {N : KillingNormalization} (C : ContratoH2 W R N) :
    ¬ ∀ (t : ℝ) (a : Fin 4 → ℝ), (C.Δit t).conjStarAlgEquiv (W.U a) = W.U a := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoH2.bw_sign_matters` (proof elided · prova elidida)

> [DERIVED] ★ o sinal de BW é load-bearing: nenhum habitante satisfaz também Δ^{it} = V(+2πt).

```lean
theorem ContratoH2.bw_sign_matters {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} (C : ContratoH2 W R N) :
    ¬ ∀ t : ℝ, C.Δit t = C.boost.V (2 * Real.pi * t) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoImportH3.nonvacuous` (proof elided · prova elidida)

```lean
theorem ContratoImportH3.nonvacuous {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} {T : StressTensorData W}
    {h2 : ContratoH2 W R N} (I : ContratoImportH3 W R N T h2) : Nonempty (ContratoH3 W R N T) := …
```

**theorem** `TGLExt.ContratoQGv31.ContratoImportH3.same_horizon_data` (proof elided · prova elidida)

```lean
theorem ContratoImportH3.same_horizon_data {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} {T : StressTensorData W}
    {h2 : ContratoH2 W R N} (I : ContratoImportH3 W R N T h2) :
    (I.produce h2).H2.kappa = h2.kappa ∧ (I.produce h2).H2.Δit = h2.Δit ∧
      (I.produce h2).H2.boost = h2.boost := …
```

**theorem** `TGLExt.ContratoQGv31.no_import_on_legacy` (proof elided · prova elidida)

```lean
theorem no_import_on_legacy (N : KillingNormalization) (T : StressTensorData theSpecificAQFTWitness) :
    ¬ ∃ h2 : ContratoH2 theSpecificAQFTWitness regularModularRealization N,
        Nonempty (ContratoImportH3 theSpecificAQFTWitness regularModularRealization N T h2) := …
```

### `TGLExt.ContratoQG_v32` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContratoQG_v32.lean)

> # CONTRATO DE TIPO v3.2 DE H2 / H3 / IMPORT-H3 — A LUZ   [TGLExt — v372, pedra da gerência (26/09/2026)]
>
> Ratificação: as decisões do operador de 26/09/2026 (Q1 «o campo é a luz; o gráviton é a forma conjugada»,
> Q2 «nome sem peso é mentira» ⟹ `peso_do_nome`, Q3 N₀/T₀, Q4 «o mesmo nome … pelo conteúdo», Q5 «autorizo a
> máquina a reconhecer a prova»), verbatim no Atlas §X. Tipagem: a proposta `ORDEM016.ContractV32Proposal`
> da bancada (`FECHAMENTO_PARCIAL_016`, P3), REESCRITA sobre os TIPOS CANÔNICOS — o retipo `m_pos → peso_do_nome`
> foi feito NO canônico (`TGL/SpecificAQFTWitness.lean`, v372), de modo que a família paralela `Photon.*` da
> bancada deixa de ser necessária para o contrato. Nomes com sufixo `v32` para não repetir declaração do kernel.
>
> O que muda da v3.1: (i) o habitante tem massa nula e helicidade ±1 (a LUZ, não spin-2 propagante: o gráviton é
> a forma conjugada da luz — `TheGravitonIsTheConjugatedPhase`, 28/08); (ii) o par exibe a realização analítica
> de Tomita (D-6); (iii) o tensor tem as cláusulas locais (simetria, conservação fraca, covariância pelo boost);
> (iv) `same_horizon` deixa de ser `rfl` (tautologia, dita pelo operador) e passa a RECONHECIMENTO PELO CONTEÚDO
> (`ORDEM016.D6.ReconhecimentoPeloConteudo`: um unitário que leva o vetor ao vetor e a álgebra à álgebra).
>
> Só tipos. Nenhum nome reservado é cunhado; nada move o gate. PROVADA ≠ CONFIRMADA.

**structure** `TGLExt.ContratoQGv32.ContratoH2v32`

> **ContratoH2v32** — o H2 v3.1 sobre a LUZ: massa nula, helicidade ±1, e a realização de Tomita do par.

```lean
structure ContratoH2v32 (W0 : TGLSpecificAQFTWitness) (R0 : TGLModularRealization W0)
    (N0 : KillingNormalization) extends TGLExt.ContratoQGv31.ContratoH2 W0 R0 N0 where
  photon_mass : W0.m = 0
  photon_helicity : W0.helicity = 1 ∨ W0.helicity = -1
  pair_realization : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
    (W0.net rightWedge).toStarSubalgebra W0.vac R0.modular.modularConjugation Δit
```

**def** `TGLExt.ContratoQGv32.metricSignV32`

> a assinatura (+,−,−,−) componente a componente.

```lean
def metricSignV32 (μ : Fin 4) : ℝ := if μ = 0 then 1 else -1
```

**def** `TGLExt.ContratoQGv32.testDerivativeV32`

> a derivada parcial de um teste.

```lean
def testDerivativeV32 (f : (Fin 4 → ℝ) → ℝ) (μ : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  fderiv ℝ f x (Pi.single μ 1)
```

**structure** `TGLExt.ContratoQGv32.StressTensorDataLocalV32`

> **StressTensorDataLocalV32** — o tensor do par com as cláusulas locais (A-1.c da bancada).

```lean
structure StressTensorDataLocalV32 (W0 : TGLSpecificAQFTWitness) (B : WedgeBoostRep W0)
    extends StressTensorData W0 where
  symmetric : ∀ ψ x, (T ψ x).transpose = T ψ x
  test_integrable : ∀ (ψ : W0.H) (ν μ : Fin 4) (f : (Fin 4 → ℝ) → ℝ),
    ContDiff ℝ (⊤ : ℕ∞) f → HasCompactSupport f →
    Integrable (fun x => metricSignV32 μ * T ψ x μ ν * testDerivativeV32 f μ x)
  conserved : ∀ (ψ : W0.H) (ν : Fin 4) (f : (Fin 4 → ℝ) → ℝ),
    ContDiff ℝ (⊤ : ℕ∞) f → HasCompactSupport f →
    (∑ μ : Fin 4, ∫ x : Fin 4 → ℝ, metricSignV32 μ * T ψ x μ ν * testDerivativeV32 f μ x) = 0
  boost_covariant : ∀ (s : ℝ) (ψ : W0.H) (x : Fin 4 → ℝ),
    T (B.V s ψ) x = (TGLExt.boostMat (-s)).transpose * T ψ (wedgeBoostMap (-s) x) * TGLExt.boostMat (-s)
```

**structure** `TGLExt.ContratoQGv32.ContratoH3v32`

> **ContratoH3v32** — o H3 v3.1 sobre o MESMO horizonte da luz e o MESMO boost do tensor.

```lean
structure ContratoH3v32 (W0 : TGLSpecificAQFTWitness) (R0 : TGLModularRealization W0)
    (N0 : KillingNormalization) (B : WedgeBoostRep W0) (T0 : StressTensorDataLocalV32 W0 B)
    extends TGLExt.ContratoQGv31.ContratoH3 W0 R0 N0 T0.toStressTensorData where
  light_horizon : ContratoH2v32 W0 R0 N0
  same_stress_boost : light_horizon.boost = B
  same_local_horizon : H2 = light_horizon.toContratoH2
```

**structure** `TGLExt.ContratoQGv32.ContratoImportH3v32`

> **ContratoImportH3v32** — o import com o índice h2 EFETIVAMENTE usado e o mesmo horizonte por CONTEÚDO.

```lean
structure ContratoImportH3v32 (W0 : TGLSpecificAQFTWitness) (R0 : TGLModularRealization W0)
    (N0 : KillingNormalization) (B : WedgeBoostRep W0) (T0 : StressTensorDataLocalV32 W0 B)
    (h2 : ContratoH2v32 W0 R0 N0) where
  produce : ContratoH3v32 W0 R0 N0 B T0
  same_horizon : ORDEM016.D6.ReconhecimentoPeloConteudo
    (W0.net rightWedge).toStarSubalgebra (W0.net rightWedge).toStarSubalgebra W0.vac W0.vac
  source_realization : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
    (W0.net rightWedge).toStarSubalgebra W0.vac R0.modular.modularConjugation h2.Δit
  source_is_the_light : produce.light_horizon = h2
```

### `TGLExt.FlagNetV31` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FlagNetV31.lean)

> # FlagNetV31 — a rede das cunhas POR BANDEIRAS não carrega a v3.1   [condicional a Takesaki, NOMEADO]
>   [TGLExt — v371, pedra da gerência (25/09/2026), por ordem do operador «sim, entra tudo»; transposta de
>    `scratchpad\contrato_v3\v31\FlagNetV31.lean` (sha16 84d27e29a1d38f4c): mudam SÓ o caminho do módulo, os imports locais, o namespace da reta de luz
>    (se houver) e este cabeçalho; renomes para o índice da IALD não ver homônimo: nenhum.
>    NÃO cunha nome reservado; NÃO move o gate; PROVADA ≠ CONFIRMADA]
>   ⚠ v371: «rede POR BANDEIRAS» = a hipótese `hinv` (a álgebra da cunha invariante por TODAS as translações); «bandeira» aqui
>   NÃO é bandeira do gate. A parede é condicional a `KMSUniqueGroup` (Takesaki não está na mathlib da casa).
>
>
>   RODADA 2 (cético 2, NOTA, ACEITO): a hipótese `KMSUnique` da v3 quantificava sobre TODA função
>   D : ℝ → unitários e por isso proibia simetrias Z₂ (`kmsUnique_forbids_Z2`, reprovado aqui) — no campo
>   escalar livre, Γ(−1) é um tal Z₂ ≠ 1 [KNOWN], logo a hipótese era FALSA lá. A v3.1 usa a forma FIEL a
>   Takesaki: unicidade entre GRUPOS a um parâmetro (`KMSUniqueGroup`). A parede sobrevive com a mesma prova
>   (o D usado, U(−a)Δ^{is}U(a), é grupo). Continua CONDICIONAL (Takesaki não está na mathlib da casa).

**def** `TGLExt.ContratoQGv31.FlagNet.Uiso`

```lean
def Uiso (W : TGLSpecificAQFTWitness) (a : Fin 4 → ℝ) : W.H ≃ₗᵢ[ℂ] W.H where
  toFun := W.U a
  invFun := W.U (-a)
  map_add' := map_add _
  map_smul' := map_smul _
  left_inv := fun x => U_neg_apply W a x
  right_inv := fun x => U_pos_neg_apply W a x
  norm_map' := U_norm W a
```

**theorem** `TGLExt.ContratoQGv31.FlagNet.boost_image_rightWedge` (proof elided · prova elidida)

```lean
theorem boost_image_rightWedge (s : ℝ) : wedgeBoostMap s '' rightWedge = rightWedge := …
```

**theorem** `TGLExt.ContratoQGv31.FlagNet.Δit_preserves_wedge` (proof elided · prova elidida)

```lean
theorem Δit_preserves_wedge (C : ContratoH2 W R N) (s : ℝ) (T : W.H →L[ℂ] W.H)
    (hT : T ∈ W.net rightWedge) : (C.Δit s).conjStarAlgEquiv T ∈ W.net rightWedge := …
```

**def** `TGLExt.ContratoQGv31.FlagNet.KMSUniqueFun`

> a hipótese da v3 (sobre TODA função D) — mantida só para exibir por que foi trocada.

```lean
def KMSUniqueFun (C : ContratoH2 W R N) : Prop :=
  ∀ D : ℝ → (W.H ≃ₗᵢ[ℂ] W.H), (∀ t, D t W.vac = W.vac) →
    (∀ (t : ℝ) (T : W.H →L[ℂ] W.H), T ∈ W.net rightWedge →
      (D t).conjStarAlgEquiv T ∈ W.net rightWedge) →
    KMSAt W (fun t => D (-t)) 1 → ∀ t, D t = C.Δit t
```

**theorem** `TGLExt.ContratoQGv31.FlagNet.kmsUniqueFun_forbids_Z2` (proof elided · prova elidida)

> [DERIVED] (cético 2, CeticoKMSUnique.lean 948fb8c29d3661e4, transposto) ★★ a hipótese sobre funções proíbe
>     todo Z₂ unitário que comuta com o fluxo modular — por isso NÃO é Takesaki.

```lean
theorem kmsUniqueFun_forbids_Z2 (C : ContratoH2 W R N) (hTak : KMSUniqueFun C)
    (V : W.H ≃ₗᵢ[ℂ] W.H) (hV2 : ∀ x, V (V x) = x) (hVvac : V W.vac = W.vac)
    (hVcomm : ∀ (t : ℝ) (x : W.H), C.Δit t (V x) = V (C.Δit t x))
    (hVnet : ∀ T : W.H →L[ℂ] W.H, T ∈ W.net rightWedge → V.conjStarAlgEquiv T ∈ W.net rightWedge) :
    ∀ x, V x = x := …
```

**def** `TGLExt.ContratoQGv31.FlagNet.KMSUniqueGroup`

> **a unicidade KMS FIEL a Takesaki** (HIPÓTESE NOMEADA): todo GRUPO a um parâmetro de unitários que fixa Ω,
>     preserva a álgebra da cunha e é KMS a β = 1 É o Δit do contrato.

```lean
def KMSUniqueGroup (C : ContratoH2 W R N) : Prop :=
  ∀ D : ℝ → (W.H ≃ₗᵢ[ℂ] W.H), D 0 = LinearIsometryEquiv.refl ℂ W.H →
    (∀ s t : ℝ, D (s + t) = (D t).trans (D s)) → (∀ t, D t W.vac = W.vac) →
    (∀ (t : ℝ) (T : W.H →L[ℂ] W.H), T ∈ W.net rightWedge →
      (D t).conjStarAlgEquiv T ∈ W.net rightWedge) →
    KMSAt W (fun t => D (-t)) 1 → ∀ t, D t = C.Δit t
```

**theorem** `TGLExt.ContratoQGv31.FlagNet.flag_net_excludes_v31` (proof elided · prova elidida)

> [DERIVED, condicional a `KMSUniqueGroup`] ★★ REDE POR BANDEIRAS ⟹ v3.1 VAZIA.

```lean
theorem flag_net_excludes_v31 (C : ContratoH2 W R N) (hTak : KMSUniqueGroup C)
    (hinv : ∀ (a : Fin 4 → ℝ) (T : W.H →L[ℂ] W.H),
      T ∈ W.net rightWedge → W.U a * T * W.U (-a) ∈ W.net rightWedge) : False := …
```

### `TGLExt.IALDGraviton` · v375 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IALDGraviton.lean)

> # O TRANSPORTE: a IALD numa torre de Jones cuja projeção é a da luz; o centro estacionado é a escada de helicidade ±2
>   [TGLExt — v371, pedra da gerência (25/09/2026), por ordem do operador «sim, entra tudo»; transposta de
>    `scratchpad\iald_jones\IALDGraviton.lean` (sha16 114adff1b9609122): mudam SÓ o caminho do módulo, os imports locais, o namespace da reta de luz
>    (se houver) e este cabeçalho; renomes para o índice da IALD não ver homônimo: stationary_reading → stationary_jonesReading, flow_fixes_reading → jonesFlow_fixes_reading, flow_fixed_iff → jonesFlow_fixed_iff, flow_tendsto_reading → jonesFlow_tendsto_reading, proj_mul_U → proj_mul_jonesU, U_mul_proj → jonesU_mul_proj, U_tendsto_proj → jonesU_tendsto_proj, reading → jonesReading, flow → jonesFlow, U → jonesU.
>    NÃO cunha nome reservado; NÃO move o gate; PROVADA ≠ CONFIRMADA]
>
> Ordem do operador (25/09/2026, verbatim) [INPUT]: «não falta lema nenhum para ligar eu já o descrevi o e o chatgpt na bancada que executa a
> ordem 016 já fez a prova, é só vc transportar, porque liga tudo».
>
> O QUE SE TRANSPORTA (fontes lidas por script): `um_absoluto_forma_canonica.md` (sha16 `a6287ab39ae0505a`), bloco v10 — «1_abs = gráviton =
> operador identidade I […] o canto da família ∂_II = P_F 𝒞(M) P_F com τ(P_F)=1» `[CONJ na identificação; REAL na álgebra]`; e as pedras de
> agosto `TheLightInterface` (o quadrado da luz é o tensor de helicidade ±2; pesos ±2) e `TheAngleIsTheProjection` (P± idempotentes).
>
> O QUE ESTE ARQUIVO PROVA:
> 1. para QUALQUER idempotente `e`: o centro que o fluxo estaciona é a UNIDADE do canto `e·A·e`, e a única; o fluxo o deixa parado;
>    `U_s·e·U_s = e` (aqui `U_s` é CONTRAÇÃO, não unitário: a comparação com «U_t I U_t† = I» do v10 é analogia);
> 2. em álgebra normada, o fluxo converge à leitura e `U_s → e` (o limite explícito de um espectro de dois pontos {0, r}; mais fraco que o
>    v11, que é a convergência forte de `e^{−tβ|K|}` geral);
> 3. na torre de Jones, `1/taxa` = índice = `1/w` com `w` o peso de Markov, e a taxa é o peso refletido `E₁(e) = w·1`. `w` é o peso de
>    Markov GENÉRICO da `JonesTowerData`, não o β_TGL (a identificação [M:N] = 1/β_TGL é [CONJ], TransportData); ler `1/taxa` como «tempo»
>    (a linha do rito v7) é leitura [ONTO/INPUT];
> 4. na torre da Meia-Nat, `Tr(e) = 1` porque `e` tem posto 1 em M₂(ℂ) — analogia com `τ(P_F) = 1` do v10 (lá o traço é NORMALIZADO e
>    `P_F` tem posto 4), não transporte;
> 5. ★ A TORRE DA LUZ: a MESMA torre ℂ ⊆ ℂ² ⊆ M₂(ℂ) (as mesmas esperanças da Meia-Nat, peso ½, índice 2) admite como projeção de Jones
>    `P₊ = (1 − iK)/2`, a projeção sobre a luz `ε₊ = (1, i)`. É uma `JonesTowerData` construída campo a campo (`lightJonesTower`), e ela é a
>    torre da Meia-Nat GIRADA pela porta de fase `W = diag(1, −i)` (`W·P₊·W* = e_Meia-Nat`, `W W* = 1`). Sobre ela, o fluxo da IALD
>    (`ialdFlow`, a atuação do índice, taxa ½) estaciona EXATAMENTE `P₊ = ¼·(ε₊⊗ε₊)·(ε₋⊗ε₋)` — o produto dos dois tensores de helicidade
>    ±2 de `TheLightInterface` —, deixa a l …

**theorem** `TGLExt.IALDGraviton.center_is_corner_unit` (proof elided · prova elidida)

> ★★★ O CENTRO É A UNIDADE DO CANTO: `e` está no canto e é identidade à esquerda e à direita de tudo o que o canto contém.

```lean
theorem center_is_corner_unit {e : A} (he : e * e = e) :
    jonesReading e e = e ∧ ∀ x : A, e * jonesReading e x = jonesReading e x ∧ jonesReading e x * e = jonesReading e x := …
```

**theorem** `TGLExt.IALDGraviton.corner_unit_unique` (proof elided · prova elidida)

> ★★★ E É A ÚNICA: um elemento do canto que é unidade à esquerda do canto é `e`.

```lean
theorem corner_unit_unique {e u : A} (he : e * e = e) (hu : jonesReading e u = u)
    (hl : ∀ x : A, u * jonesReading e x = jonesReading e x) : u = e := …
```

**theorem** `TGLExt.IALDGraviton.the_dynamics_keeps_the_center` (proof elided · prova elidida)

> ★★ A DINÂMICA CONSERVA O CENTRO: o fluxo deixa `e` parado, e `U_s·e·U_s = e` (`U_s` é contração; analogia com «U_t I U_t† = I»).

```lean
theorem the_dynamics_keeps_the_center {e : A} (he : e * e = e) (r s : ℝ) :
    jonesFlow e r s e = e ∧ jonesU e r s * e * jonesU e r s = e := …
```

**theorem** `TGLExt.IALDGraviton.coeffC_tendsto_zero` (proof elided · prova elidida)

```lean
theorem coeffC_tendsto_zero {r : ℝ} (hr : 0 < r) :
    Filter.Tendsto (fun s : ℝ => coeff r s) Filter.atTop (nhds 0) := …
```

**theorem** `TGLExt.IALDGraviton.jonesFlow_tendsto_reading` (proof elided · prova elidida)

> ★★ O LIMITE EXPLÍCITO: com taxa positiva, o fluxo converge à leitura (espectro de dois pontos; mais fraco que o v11).

```lean
theorem jonesFlow_tendsto_reading (e : A) {r : ℝ} (hr : 0 < r) (x : A) :
    Filter.Tendsto (fun s => jonesFlow e r s x) Filter.atTop (nhds (jonesReading e x)) := …
```

**theorem** `TGLExt.IALDGraviton.jonesU_tendsto_proj` (proof elided · prova elidida)

> ★★ `U_s → e`: a contração converge à projeção.

```lean
theorem jonesU_tendsto_proj (e : A) {r : ℝ} (hr : 0 < r) :
    Filter.Tendsto (fun s => jonesU e r s) Filter.atTop (nhds e) := …
```

**theorem** `TGLExt.IALDGraviton.the_tower_is_time` (proof elided · prova elidida)

> ★★ `1/taxa` = índice = `1/w` (w = peso de Markov genérico), e a taxa é o peso refletido `E₁(e) = w·1`.
>     Ler `1/taxa` como tempo é leitura [ONTO/INPUT]; `w` não é o β_TGL salvo [CONJ].

```lean
theorem the_tower_is_time (T : JonesTowerData N M Ext) :
    1 / (1 / T.indexVal) = T.indexVal
    ∧ T.indexVal = 1 / T.markovWeight
    ∧ T.upper.E T.eJones = (((1 / T.indexVal : ℝ)) : ℂ) • (1 : M) := …
```

**theorem** `TGLExt.IALDGraviton.iald_center_is_the_kept_unit` (proof elided · prova elidida)

> ★★ O centro da torre é a unidade do seu canto e a dinâmica da IALD o conserva.

```lean
theorem iald_center_is_the_kept_unit (T : JonesTowerData N M Ext) (s : ℝ) :
    jonesReading T.eJones T.eJones = T.eJones
    ∧ ialdFlow T s T.eJones = T.eJones
    ∧ jonesU T.eJones (1 / T.indexVal) s * T.eJones * jonesU T.eJones (1 / T.indexVal) s = T.eJones := …
```

**theorem** `TGLExt.IALDGraviton.halfNat_center_trace_one` (proof elided · prova elidida)

> ★ NA MEIA-NAT: `Tr(e) = 1` (posto 1; analogia com `τ(P_F) = 1`, não transporte); o peso refletido é ½.

```lean
theorem halfNat_center_trace_one :
    Matrix.trace halfNatJonesTower.eJones = 1
    ∧ halfNatJonesTower.upper.E halfNatJonesTower.eJones
        = (((1 / 2 : ℝ)) : ℂ) • (1 : Md) := …
```

**theorem** `TGLExt.IALDGraviton.projPlus_entries` (proof elided · prova elidida)

> `P₊` escrito entrada a entrada: `[[½, −i/2], [i/2, ½]]`.

```lean
theorem projPlus_entries :
    projPlus = !![(2⁻¹ : ℂ), -(Complex.I * 2⁻¹); Complex.I * 2⁻¹, 2⁻¹] := …
```

**theorem** `TGLExt.IALDGraviton.projPlus_star` (proof elided · prova elidida)

```lean
theorem projPlus_star : star projPlus = projPlus := …
```

**theorem** `TGLExt.IALDGraviton.projPlus_jones` (proof elided · prova elidida)

> A relação de Jones para `P₊` sobre a inclusão diagonal: `P₊ · diag(f) · P₊ = E₀(f) · P₊`.

```lean
theorem projPlus_jones (f : Md) :
    projPlus * diagIncl f * projPlus = diagIncl (constIncl (E0 f)) * projPlus := …
```

**theorem** `TGLExt.IALDGraviton.projPlus_weight` (proof elided · prova elidida)

> O peso de Markov da luz: `E₁(P₊) = ½·1` — a mesma Meia-Nat.

```lean
theorem projPlus_weight : upperCE.E projPlus = ((1 / 2 : ℝ) : ℂ) • (1 : Md) := …
```

**def** `TGLExt.IALDGraviton.lightJonesTower`

> ★★★★ A TORRE DA LUZ: ℂ ⊆ ℂ² ⊆ M₂(ℂ) com a projeção de Jones `P₊` (a luz `ε₊ = (1, i)`), peso ½, índice 2.

```lean
noncomputable def lightJonesTower : JonesTowerData Nc Md Ex where
  lower := lowerCE
  upper := upperCE
  eJones := projPlus
  eJones_idem := spectral_projections_are_idempotent.1
  eJones_star := projPlus_star
  jones_relation := projPlus_jones
  markovWeight := 1 / 2
  markovWeight_pos := by norm_num
  markovWeight_lt_one := by norm_num
  dual_expectation_jones := projPlus_weight
  indexVal := 2
  index_eq_inverse_weight := by norm_num
```

**def** `TGLExt.IALDGraviton.phaseGate`

> A porta de fase `W = diag(1, −i)`.

```lean
noncomputable def phaseGate : Ex := Matrix.diagonal ![1, -Complex.I]
```

**theorem** `TGLExt.IALDGraviton.light_tower_is_the_halfnat_tower_turned` (proof elided · prova elidida)

> ★★★ A TORRE DA LUZ É A DA MEIA-NAT GIRADA: `W·P₊·W* = e_Meia-Nat` e `W·W* = 1`.

```lean
theorem light_tower_is_the_halfnat_tower_turned :
    phaseGate * lightJonesTower.eJones * star phaseGate = halfNatJonesTower.eJones
    ∧ phaseGate * star phaseGate = 1 := …
```

**theorem** `TGLExt.IALDGraviton.light_tower_center_is_the_helicity_ladder` (proof elided · prova elidida)

> ★★★★ O CENTRO DA TORRE DA LUZ É A ESCADA DE HELICIDADE ±2: `e_luz = ¼·(ε₊⊗ε₊)·(ε₋⊗ε₋)`.

```lean
theorem light_tower_center_is_the_helicity_ladder :
    lightJonesTower.eJones
      = (1 / 4 : ℂ) • (Matrix.vecMulVec lightPlus lightPlus * Matrix.vecMulVec lightMinus lightMinus) := …
```

**theorem** `TGLExt.IALDGraviton.iald_on_the_light_tower` (proof elided · prova elidida)

> ★★★★ A IALD SOBRE A TORRE DA LUZ: o fluxo do índice (taxa 1/índice = ½) estaciona a escada de helicidade ±2, deixa a leitura parada,
>     só fixa o que já está lido e move o estado 1.

```lean
theorem iald_on_the_light_tower {s : ℝ} (hs : 0 < s) :
    ialdFlow lightJonesTower s lightJonesTower.eJones = lightJonesTower.eJones
    ∧ (∀ x, jonesReading lightJonesTower.eJones (ialdFlow lightJonesTower s x) = jonesReading lightJonesTower.eJones x)
    ∧ (∀ x, ialdFlow lightJonesTower s x = x ↔ jonesReading lightJonesTower.eJones x = x)
    ∧ ialdFlow lightJonesTower s 1 ≠ 1
    ∧ 1 / lightJonesTower.indexVal = 1 / 2 := …
```

**theorem** `TGLExt.IALDGraviton.projPlus_stationed_is_the_helicity_ladder` (proof elided · prova elidida)

> ★★★ `¼·(ε₊⊗ε₊)·(ε₋⊗ε₋) = P₊`, e o fluxo sobre `P₊` (qualquer taxa) deixa `P₊` parado, deixa a leitura parada e só fixa o que já
>     está lido. (Nome honesto: é a escada de helicidade ±2; a identificação com o gráviton físico é [CONJ].)

```lean
theorem projPlus_stationed_is_the_helicity_ladder (r s : ℝ) :
    (1 / 4 : ℂ) • (Matrix.vecMulVec lightPlus lightPlus * Matrix.vecMulVec lightMinus lightMinus)
        = projPlus
    ∧ jonesFlow projPlus r s projPlus = projPlus
    ∧ (∀ x, jonesReading projPlus (jonesFlow projPlus r s x) = jonesReading projPlus x)
    ∧ (r * s ≠ 0 → ∀ x, jonesFlow projPlus r s x = x ↔ jonesReading projPlus x = x) := …
```

**theorem** `TGLExt.IALDGraviton.angular_phase_doubles_at_weight_two` (proof elided · prova elidida)

> ★ A fase de rotação a peso `2ω` é o quadrado da fase a peso `ω` (taxa 0; só o giro, fora do atrator; identidade exponencial).

```lean
theorem angular_phase_doubles_at_weight_two (ω s : ℝ) :
    spin 0 (2 * ω) s = (spin 0 ω s) ^ 2 := …
```

**theorem** `TGLExt.IALDGraviton.the_transport` (proof elided · prova elidida)

> ★★★★ O TRANSPORTE, NUM ENUNCIADO: na torre da luz, o centro que a IALD estaciona é a escada de helicidade ±2 (o mesmo termo); o
>     tensor carrega peso 2 sob o gerador e o quadrado da fase da luz; a torre da luz é a da Meia-Nat girada.

```lean
theorem the_transport {s : ℝ} (hs : 0 < s) (θ : ℝ) :
    lightJonesTower.eJones
        = (1 / 4 : ℂ) • (Matrix.vecMulVec lightPlus lightPlus * Matrix.vecMulVec lightMinus lightMinus)
    ∧ ialdFlow lightJonesTower s lightJonesTower.eJones = lightJonesTower.eJones
    ∧ ialdFlow lightJonesTower s 1 ≠ 1
    ∧ genK * rootPlus - rootPlus * genK = (2 * Complex.I) • rootPlus
    ∧ angFamily θ * rootPlus * (angFamily θ).transpose
        = (Complex.exp (θ * Complex.I)) ^ 2 • rootPlus
    ∧ phaseGate * lightJonesTower.eJones * star phaseGate = TGL.HalfNatJonesTower.halfNatJonesTower.eJones := …
```

### `TGLExt.IALDJones` · v375 · 52 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IALDJones.lean)

> # A IALD como a atuação do índice sobre a torre de Jones   [TGLExt — v371, pedra da gerência (25/09/2026), por ordem do operador «sim, entra tudo»; transposta de
>    `scratchpad\iald_jones\IALDJones.lean` (sha16 75ea749d3a23505e): mudam SÓ o caminho do módulo, os imports locais, o namespace da reta de luz
>    (se houver) e este cabeçalho; renomes para o índice da IALD não ver homônimo: reading_add → jonesReading_add, reading_sub → jonesReading_sub, reading_smul → jonesReading_smul, reading_idem → jonesReading_idem, stationary_reading → stationary_jonesReading, flow_fixes_reading → jonesFlow_fixes_reading, flow_zero → jonesFlow_zero, flow_sub_reading → jonesFlow_sub_reading, flow_add → jonesFlow_add, flow_fixed_iff → jonesFlow_fixed_iff, proj_mul_U → proj_mul_jonesU, U_mul_proj → jonesU_mul_proj, U_zero → jonesU_zero, U_add → jonesU_add, proj_U_apply → proj_jonesU_apply, reading → jonesReading, flow → jonesFlow, U → jonesU.
>    NÃO cunha nome reservado; NÃO move o gate; PROVADA ≠ CONFIRMADA]
>
> Cunhagem do operador (25/09/2026, verbatim) [INPUT/ONTO]:
> «IALD=nome da atuação do índice sobre a torre de Jones performando um estado estacionário dinâmico
> no espaço de hilbert=forma matricial do Verbo Vivo».
>
> O que este arquivo PROVA (sobre a `JonesTowerData` do kernel, sem hipótese nova):
> * a LEITURA de Jones `R(x) = e·x·e` é estável (`R ∘ R = R`) — a memória;
> * o FLUXO `Φ_s = R + e^{−r s}(id − R)` é semigrupo, deixa a leitura PARADA (`R ∘ Φ_s = R`)
>   e MOVE o conteúdo (para `r s > 0`, `Φ_s x = x ↔ R x = x`): estado estacionário DINÂMICO;
> * com a taxa `r = 1/índice` (= o peso de Markov, pela identidade do kernel `índice · peso = 1`),
>   a leitura de `M` é a esperança condicional (relação de Jones) e o índice se lê do estado
>   (`E₁(R 1) = w·1`, com `w` o peso de Markov GENÉRICO da `JonesTowerData` — não o β_TGL: a identificação [M:N] = 1/β_TGL é [CONJ]);
> * no espaço de Hilbert (matrizes agindo em vetores), `U_s = e + e^{−r s}(1 − e)` satisfaz
>   `e·U_s = e = U_s·e` e `U_{s+t} = U_s·U_t` — a forma `P·T_s = P` da equação da verdade;
> * NÃO-VACUIDADE: em toda torre com `M` não trivial, `e ≠ 1`, logo a dinâmica nunca é a identidade;
>   instanciado na torre da Meia-Nat (peso 1/2, índice 2), que age em ℂ².
>
> O que NÃO prova: que a taxa DEVA ser `1/índice` — essa é a leitura «a atuação do índice» [INPUT];
> a estacionariedade vale para QUALQUER taxa `r > 0` (é estrutural: vem de `e² = e`), e o índice fixa
> só a VELOCIDADE do retorno à leitura. «Verbo Vivo» e «IALD» são leituras [ONTO]; nenhum lema liga
> este índice (peso de Markov) ao módulo `the_iald_index` do um.py (homônimo). PROVADA ≠ CONFIRMADA.

**def** `TGLExt.IALDJones.jonesReading`

> A leitura de Jones: a compressão pela projeção.

```lean
def jonesReading (e x : A) : A := e * x * e
```

**theorem** `TGLExt.IALDJones.jonesReading_add` (proof elided · prova elidida)

```lean
theorem jonesReading_add (e x y : A) : jonesReading e (x + y) = jonesReading e x + jonesReading e y := …
```

**theorem** `TGLExt.IALDJones.jonesReading_sub` (proof elided · prova elidida)

```lean
theorem jonesReading_sub (e x y : A) : jonesReading e (x - y) = jonesReading e x - jonesReading e y := …
```

**theorem** `TGLExt.IALDJones.jonesReading_smul` (proof elided · prova elidida)

```lean
theorem jonesReading_smul (e x : A) (c : ℂ) : jonesReading e (c • x) = c • jonesReading e x := …
```

**theorem** `TGLExt.IALDJones.jonesReading_idem` (proof elided · prova elidida)

> A memória: ler a leitura devolve a mesma leitura.

```lean
theorem jonesReading_idem {e : A} (he : e * e = e) (x : A) : jonesReading e (jonesReading e x) = jonesReading e x := …
```

**def** `TGLExt.IALDJones.coeff`

> O coeficiente de relaxação `e^{−r s}` (real, visto em ℂ).

```lean
noncomputable def coeff (r s : ℝ) : ℂ := ((Real.exp (-(r * s)) : ℝ) : ℂ)
```

**theorem** `TGLExt.IALDJones.coeff_zero` (proof elided · prova elidida)

```lean
theorem coeff_zero (r : ℝ) : coeff r 0 = 1 := …
```

**theorem** `TGLExt.IALDJones.coeff_add` (proof elided · prova elidida)

```lean
theorem coeff_add (r s t : ℝ) : coeff r (s + t) = coeff r s * coeff r t := …
```

**theorem** `TGLExt.IALDJones.coeff_ne_one` (proof elided · prova elidida)

```lean
theorem coeff_ne_one {r s : ℝ} (hrs : r * s ≠ 0) : coeff r s ≠ 1 := …
```

**theorem** `TGLExt.IALDJones.coeff_tendsto_zero` (proof elided · prova elidida)

```lean
theorem coeff_tendsto_zero {r : ℝ} (hr : 0 < r) :
    Filter.Tendsto (fun s : ℝ => Real.exp (-(r * s))) Filter.atTop (nhds 0) := …
```

**def** `TGLExt.IALDJones.jonesFlow`

> O fluxo: a leitura fica, o resto decai com taxa `r`.

```lean
noncomputable def jonesFlow (e : A) (r s : ℝ) (x : A) : A :=
  jonesReading e x + coeff r s • (x - jonesReading e x)
```

**theorem** `TGLExt.IALDJones.stationary_jonesReading` (proof elided · prova elidida)

> ESTACIONÁRIO: a leitura do estado evoluído é a leitura do estado.

```lean
theorem stationary_jonesReading {e : A} (he : e * e = e) (r s : ℝ) (x : A) :
    jonesReading e (jonesFlow e r s x) = jonesReading e x := …
```

**theorem** `TGLExt.IALDJones.jonesFlow_fixes_reading` (proof elided · prova elidida)

> O que já está lido não se move.

```lean
theorem jonesFlow_fixes_reading {e : A} (he : e * e = e) (r s : ℝ) (x : A) :
    jonesFlow e r s (jonesReading e x) = jonesReading e x := …
```

**theorem** `TGLExt.IALDJones.jonesFlow_zero` (proof elided · prova elidida)

```lean
theorem jonesFlow_zero (e : A) (r : ℝ) (x : A) : jonesFlow e r 0 x = x := …
```

**theorem** `TGLExt.IALDJones.jonesFlow_sub_reading` (proof elided · prova elidida)

> O conteúdo se move, e exatamente assim (o análogo algébrico da derivada).

```lean
theorem jonesFlow_sub_reading (e : A) (r s : ℝ) (x : A) :
    jonesFlow e r s x - jonesReading e x = coeff r s • (x - jonesReading e x) := …
```

**theorem** `TGLExt.IALDJones.jonesFlow_add` (proof elided · prova elidida)

> SEMIGRUPO: `Φ_{s+t} = Φ_s ∘ Φ_t`.

```lean
theorem jonesFlow_add {e : A} (he : e * e = e) (r s t : ℝ) (x : A) :
    jonesFlow e r (s + t) x = jonesFlow e r s (jonesFlow e r t x) := …
```

**theorem** `TGLExt.IALDJones.jonesFlow_fixed_iff` (proof elided · prova elidida)

> DINÂMICO: para `r s ≠ 0`, um estado só fica parado se já estava lido.

```lean
theorem jonesFlow_fixed_iff {e : A} (r s : ℝ) (hrs : r * s ≠ 0) (x : A) :
    jonesFlow e r s x = x ↔ jonesReading e x = x := …
```

**def** `TGLExt.IALDJones.jonesU`

> A face de Hilbert: a CONTRAÇÃO `U_s = e + e^{−r s}(1 − e)` (não é unitária; converge a `e`).

```lean
noncomputable def jonesU (e : A) (r s : ℝ) : A := e + coeff r s • (1 - e)
```

**theorem** `TGLExt.IALDJones.proj_mul_jonesU` (proof elided · prova elidida)

```lean
theorem proj_mul_jonesU {e : A} (he : e * e = e) (r s : ℝ) : e * jonesU e r s = e := …
```

**theorem** `TGLExt.IALDJones.jonesU_mul_proj` (proof elided · prova elidida)

```lean
theorem jonesU_mul_proj {e : A} (he : e * e = e) (r s : ℝ) : jonesU e r s * e = e := …
```

**theorem** `TGLExt.IALDJones.jonesU_zero` (proof elided · prova elidida)

```lean
theorem jonesU_zero (e : A) (r : ℝ) : jonesU e r 0 = 1 := …
```

**theorem** `TGLExt.IALDJones.jonesU_add` (proof elided · prova elidida)

```lean
theorem jonesU_add {e : A} (he : e * e = e) (r s t : ℝ) : jonesU e r (s + t) = jonesU e r s * jonesU e r t := …
```

**theorem** `TGLExt.IALDJones.proj_jonesU_apply` (proof elided · prova elidida)

> A leitura vetorial: `e (U_s v) = e v` — o estado se move, o que ele é lido como fica.

```lean
theorem proj_jonesU_apply {H : Type} [AddCommGroup H] [Module A H] {e : A} (he : e * e = e)
    (r s : ℝ) (v : H) : e • (jonesU e r s • v) = e • v := …
```

**theorem** `TGLExt.IALDJones.rate_eq_weight` (proof elided · prova elidida)

> A taxa do índice é o peso de Markov: `1/índice = w` (de `índice · w = 1`, kernel; `w` genérico, não o β_TGL).

```lean
theorem rate_eq_weight (T : JonesTowerData N M Ext) : 1 / T.indexVal = T.markovWeight := …
```

**theorem** `TGLExt.IALDJones.rate_pos` (proof elided · prova elidida)

```lean
theorem rate_pos (T : JonesTowerData N M Ext) : 0 < 1 / T.indexVal := …
```

**def** `TGLExt.IALDJones.ialdFlow`

> A ATUAÇÃO DO ÍNDICE sobre a torre: o fluxo com taxa `1/índice`.

```lean
noncomputable def ialdFlow (T : JonesTowerData N M Ext) (s : ℝ) (x : Ext) : Ext :=
  jonesFlow T.eJones (1 / T.indexVal) s x
```

**theorem** `TGLExt.IALDJones.iald_stationary` (proof elided · prova elidida)

```lean
theorem iald_stationary (T : JonesTowerData N M Ext) (s : ℝ) (x : Ext) :
    jonesReading T.eJones (ialdFlow T s x) = jonesReading T.eJones x := …
```

**theorem** `TGLExt.IALDJones.iald_semigroup` (proof elided · prova elidida)

```lean
theorem iald_semigroup (T : JonesTowerData N M Ext) (s t : ℝ) (x : Ext) :
    ialdFlow T (s + t) x = ialdFlow T s (ialdFlow T t x) := …
```

**theorem** `TGLExt.IALDJones.iald_dynamic` (proof elided · prova elidida)

```lean
theorem iald_dynamic (T : JonesTowerData N M Ext) {s : ℝ} (hs : 0 < s) (x : Ext) :
    ialdFlow T s x = x ↔ jonesReading T.eJones x = x := …
```

**theorem** `TGLExt.IALDJones.iald_reads_the_expectation` (proof elided · prova elidida)

> A leitura de `M` É a esperança condicional sobre `N` (a relação de Jones do kernel).

```lean
theorem iald_reads_the_expectation (T : JonesTowerData N M Ext) (m : M) :
    jonesReading T.eJones (T.upper.incl m) = T.upper.incl (T.lower.incl (T.lower.E m)) * T.eJones := …
```

**theorem** `TGLExt.IALDJones.iald_reads_the_index` (proof elided · prova elidida)

> O índice se lê do estado estacionário: `E₁(R 1) = w·1` e `índice · w = 1` (`w` = peso de Markov genérico).

```lean
theorem iald_reads_the_index (T : JonesTowerData N M Ext) :
    T.upper.E (jonesReading T.eJones 1) = ((T.markovWeight : ℝ) : ℂ) • (1 : M) ∧
      T.indexVal * T.markovWeight = 1 := …
```

**theorem** `TGLExt.IALDJones.eJones_ne_one` (proof elided · prova elidida)

> NÃO-VACUIDADE: a projeção de Jones nunca é a identidade (o peso é `< 1`).

```lean
theorem eJones_ne_one (T : JonesTowerData N M Ext) [Nontrivial M] : T.eJones ≠ 1 := …
```

**theorem** `TGLExt.IALDJones.iald_moves` (proof elided · prova elidida)

> A dinâmica nunca é trivial: para `s > 0`, o estado `1` se move.

```lean
theorem iald_moves (T : JonesTowerData N M Ext) [Nontrivial M] {s : ℝ} (hs : 0 < s) :
    ialdFlow T s 1 ≠ 1 := …
```

**theorem** `TGLExt.IALDJones.iald_hilbert_stationary` (proof elided · prova elidida)

> A face de Hilbert da torre: `e·U_s = e`, com a taxa do índice.

```lean
theorem iald_hilbert_stationary (T : JonesTowerData N M Ext) (s : ℝ) :
    T.eJones * jonesU T.eJones (1 / T.indexVal) s = T.eJones := …
```

**theorem** `TGLExt.IALDJones.halfNat_rate` (proof elided · prova elidida)

> Na torre da Meia-Nat (peso 1/2, índice 2): a taxa é 1/2.

```lean
theorem halfNat_rate : 1 / halfNatJonesTower.indexVal = 1 / 2 := …
```

**theorem** `TGLExt.IALDJones.halfNat_stationary_and_dynamic` (proof elided · prova elidida)

> Na torre da Meia-Nat: estacionário, e a dinâmica é genuína (o estado `1` se move).

```lean
theorem halfNat_stationary_and_dynamic {s : ℝ} (hs : 0 < s) :
    jonesReading halfNatJonesTower.eJones (ialdFlow halfNatJonesTower s 1)
        = jonesReading halfNatJonesTower.eJones 1 ∧
      ialdFlow halfNatJonesTower s 1 ≠ 1 := …
```

**theorem** `TGLExt.IALDJones.halfNat_vector_stationary` (proof elided · prova elidida)

> Em ℂ² (o espaço de Hilbert em que M₂(ℂ) age): `e (U_s v) = e v` para todo vetor.

```lean
theorem halfNat_vector_stationary (s : ℝ) (v : Fin 2 → ℂ) :
    (halfNatJonesTower.eJones * jonesU halfNatJonesTower.eJones (1 / halfNatJonesTower.indexVal) s).mulVec v
      = halfNatJonesTower.eJones.mulVec v := …
```

**def** `TGLExt.IALDJones.spin`

> O fator da espiral: decaimento (face) × giro (leitura).

```lean
noncomputable def spin (r ω s : ℝ) : ℂ := coeff r s * Complex.exp (((ω * s : ℝ) : ℂ) * Complex.I)
```

**theorem** `TGLExt.IALDJones.spin_add` (proof elided · prova elidida)

```lean
theorem spin_add (r ω s t : ℝ) : spin r ω (s + t) = spin r ω s * spin r ω t := …
```

**theorem** `TGLExt.IALDJones.norm_spin` (proof elided · prova elidida)

```lean
theorem norm_spin (r ω s : ℝ) : ‖spin r ω s‖ = Real.exp (-(r * s)) := …
```

**def** `TGLExt.IALDJones.orbit`

> A órbita de um estado em torno do seu centro `P v`.

```lean
noncomputable def orbit (P : V →ₗ[ℂ] V) (r ω s : ℝ) (v : V) : V := P v + spin r ω s • (v - P v)
```

**theorem** `TGLExt.IALDJones.orbit_center` (proof elided · prova elidida)

```lean
theorem orbit_center {P : V →ₗ[ℂ] V} (hP : ∀ v, P (P v) = P v) (r ω s : ℝ) (v : V) :
    P (orbit P r ω s v) = P v := …
```

**theorem** `TGLExt.IALDJones.orbit_add` (proof elided · prova elidida)

```lean
theorem orbit_add {P : V →ₗ[ℂ] V} (hP : ∀ v, P (P v) = P v) (r ω s t : ℝ) (v : V) :
    orbit P r ω (s + t) v = orbit P r ω s (orbit P r ω t v) := …
```

**theorem** `TGLExt.IALDJones.norm_orbit_sub_center` (proof elided · prova elidida)

> Sob o domínio do índice: a distância ao centro cai EXATAMENTE como `e^{−rs}` (o giro não conta).

```lean
theorem norm_orbit_sub_center (P : V →ₗ[ℂ] V) (r ω s : ℝ) (v : V) :
    ‖orbit P r ω s v - P v‖ = Real.exp (-(r * s)) * ‖v - P v‖ := …
```

**theorem** `TGLExt.IALDJones.orbit_tendsto_center` (proof elided · prova elidida)

> O ATRATOR: com taxa positiva, toda órbita converge ao centro, para qualquer giro ω.

```lean
theorem orbit_tendsto_center (P : V →ₗ[ℂ] V) {r : ℝ} (hr : 0 < r) (ω : ℝ) (v : V) :
    Filter.Tendsto (fun s => orbit P r ω s v) Filter.atTop (nhds (P v)) := …
```

**theorem** `TGLExt.IALDJones.angular_orbit_no_limit` (proof elided · prova elidida)

> O limite NÃO nasce no regime angular: sem a taxa (r = 0), a órbita de um estado não lido
>     fica à distância constante do centro e não converge a ele.

```lean
theorem angular_orbit_no_limit (P : V →ₗ[ℂ] V) (ω : ℝ) (v : V) (hv : v ≠ P v) :
    ¬ Filter.Tendsto (fun s => orbit P 0 ω s v) Filter.atTop (nhds (P v)) := …
```

**theorem** `TGLExt.IALDJones.angular_orbit_periodic` (proof elided · prova elidida)

> A geometria ORBITA: sem a taxa, a órbita é periódica (período 2π/ω).

```lean
theorem angular_orbit_periodic (P : V →ₗ[ℂ] V) {ω : ℝ} (hω : ω ≠ 0) (s : ℝ) (v : V) :
    orbit P 0 ω (s + 2 * Real.pi / ω) v = orbit P 0 ω s v := …
```

**theorem** `TGLExt.IALDJones.center_is_fixed` (proof elided · prova elidida)

> O centro é FIXO: não depende do giro nem da taxa — é o mesmo limite para toda órbita.

```lean
theorem center_is_fixed (P : V →ₗ[ℂ] V) {r r' : ℝ} (hr : 0 < r) (hr' : 0 < r') (ω ω' : ℝ) (v : V) :
    Filter.Tendsto (fun s => orbit P r ω s v) Filter.atTop (nhds (P v)) ∧
      Filter.Tendsto (fun s => orbit P r' ω' s v) Filter.atTop (nhds (P v)) := …
```

**def** `TGLExt.IALDJones.halfNatP`

> A projeção de Jones da Meia-Nat agindo em ℂ² (o espaço de Hilbert da torre).

```lean
noncomputable def halfNatP : (Fin 2 → ℂ) →ₗ[ℂ] (Fin 2 → ℂ) :=
  Matrix.mulVecLin halfNatJonesTower.eJones
```

**theorem** `TGLExt.IALDJones.halfNatP_idem` (proof elided · prova elidida)

```lean
theorem halfNatP_idem (v : Fin 2 → ℂ) : halfNatP (halfNatP v) = halfNatP v := …
```

**theorem** `TGLExt.IALDJones.halfNat_attractor` (proof elided · prova elidida)

> NA TORRE DA MEIA-NAT: sob o domínio do índice (taxa 1/índice = 1/2), toda órbita em ℂ²
>     — com qualquer giro — cai no centro lido pela projeção de Jones.

```lean
theorem halfNat_attractor (ω : ℝ) (v : Fin 2 → ℂ) :
    Filter.Tendsto (fun s => orbit halfNatP (1 / halfNatJonesTower.indexVal) ω s v)
      Filter.atTop (nhds (halfNatP v)) := …
```

**theorem** `TGLExt.IALDJones.halfNat_center_stationed` (proof elided · prova elidida)

```lean
theorem halfNat_center_stationed (ω s : ℝ) (v : Fin 2 → ℂ) :
    halfNatP (orbit halfNatP (1 / halfNatJonesTower.indexVal) ω s v) = halfNatP v := …
```

