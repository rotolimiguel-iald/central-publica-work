<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 67 of 138 · parte 67 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_066.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_068.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.O16.PhotonContractTheorems_v2` · v375 · 95 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PhotonContractTheorems_v2.lean)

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

**theorem** `ORDEM016.Photon.Contract.U_neg_mul` (proof elided · prova elidida)

```lean
theorem U_neg_mul (a : Fin 4 → ℝ) : W.U (-a) * W.U a = 1 := …
```

**theorem** `ORDEM016.Photon.Contract.U_neg_apply` (proof elided · prova elidida)

```lean
theorem U_neg_apply (a : Fin 4 → ℝ) (x : W.H) : W.U (-a) (W.U a x) = x := …
```

**theorem** `ORDEM016.Photon.Contract.U_pos_neg_apply` (proof elided · prova elidida)

```lean
theorem U_pos_neg_apply (a : Fin 4 → ℝ) (x : W.H) : W.U a (W.U (-a) x) = x := …
```

**theorem** `ORDEM016.Photon.Contract.U_inner_adj` (proof elided · prova elidida)

```lean
theorem U_inner_adj (a : Fin 4 → ℝ) (x y : W.H) : ⟪W.U a x, y⟫_ℂ = ⟪x, W.U (-a) y⟫_ℂ := …
```

**theorem** `ORDEM016.Photon.Contract.U_norm` (proof elided · prova elidida)

```lean
theorem U_norm (a : Fin 4 → ℝ) (x : W.H) : ‖W.U a x‖ = ‖x‖ := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.Δit_vac` (proof elided · prova elidida)

> [DERIVED] Δ^{it} fixa o vácuo (de `bw` + `V_vac`).

```lean
theorem Δit_vac (C : ContratoH2 W R N) (t : ℝ) : C.Δit t W.vac = W.vac := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.bw_covariance` (proof elided · prova elidida)

> [DERIVED] Ad(Δ^{it}) é GEOMÉTRICO na rede: net(O) ↦ net(Λ(−2πt)O).

```lean
theorem bw_covariance (C : ContratoH2 W R N) (t : ℝ) (O : Set (Fin 4 → ℝ)) (T : W.H →L[ℂ] W.H)
    (hT : T ∈ W.net O) :
    (C.Δit t).conjStarAlgEquiv T ∈ W.net (wedgeBoostMap (-(2 * Real.pi * t)) '' O) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.poincare_relation` (proof elided · prova elidida)

> [DERIVED] Δ^{it} U(a) Δ^{−it} = U(Λ(−2πt)a).

```lean
theorem poincare_relation (C : ContratoH2 W R N) (t : ℝ) (a : Fin 4 → ℝ) :
    (C.Δit t).conjStarAlgEquiv (W.U a) = W.U (wedgeBoostMap (-(2 * Real.pi * t)) a) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.translates` (proof elided · prova elidida)

> [DERIVED] as translações não são triviais (fidelidade).

```lean
theorem translates (C : ContratoH2 W R N) : ∃ a : Fin 4 → ℝ, W.U a ≠ 1 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.eigen_null_correlation_dilation` (proof elided · prova elidida)

```lean
theorem eigen_null_correlation_dilation (C : ContratoH2 W R N) {ψ : W.H} {r : ℝ}
    (hψ : ∀ t : ℝ, C.Δit t ψ = ChatgptAudit.modularPhase t r • ψ) (t l : ℝ) :
    ⟪ψ, W.U ((l * Real.exp (-(2 * Real.pi * t))) • nullDir) ψ⟫_ℂ
      = ⟪ψ, W.U (l • nullDir) ψ⟫_ℂ := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.no_point_spectrum` (proof elided · prova elidida)

> [DERIVED] ★★★ O TEOREMA DE COERÊNCIA: em QUALQUER habitante da v3.1, Δ^{it} não tem autovetor fora
>     de ℂ·Ω (o OPOSTO de `contratoH2_forces_point_spectrum`, v2). Não usa energia positiva nem KMS.

```lean
theorem no_point_spectrum (C : ContratoH2 W R N) : NoEigenOutsideVacuum W C.Δit := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.trivial_boost_excluded` (proof elided · prova elidida)

> (T2, cético 1) grupo de boosts trivial não habita.

```lean
theorem trivial_boost_excluded (C : ContratoH2 W R N)
    (hV : ∀ s : ℝ, C.boost.V s = LinearIsometryEquiv.refl ℂ W.H) : False := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.boost_moves_null_eigen` (proof elided · prova elidida)

```lean
theorem boost_moves_null_eigen (C : ContratoH2 W R N) (ψ : W.H) (ω : ℝ)
    (h : ∀ l : ℝ, W.U (l • nullDir) ψ = Complex.exp (((l * ω : ℝ) : ℂ) * I) • ψ) (s l : ℝ) :
    W.U (l • nullDir) (C.boost.V s ψ)
      = Complex.exp (((l * (Real.exp (-s) * ω) : ℝ) : ℂ) * I) • C.boost.V s ψ := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.null_eigen_orth` (proof elided · prova elidida)

```lean
theorem null_eigen_orth (ψ φ : W.H) (ω ω' : ℝ) (hne : ω' - ω ≠ 0)
    (hψ : ∀ l : ℝ, W.U (l • nullDir) ψ = Complex.exp (((l * ω : ℝ) : ℂ) * I) • ψ)
    (hφ : ∀ l : ℝ, W.U (l • nullDir) φ = Complex.exp (((l * ω' : ℝ) : ℂ) * I) • φ) :
    ⟪ψ, φ⟫_ℂ = 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.null_point_spectrum_excluded` (proof elided · prova elidida)

> (T4, cético 1) ★★ num habitante, todo autovetor das translações nulas está em ℂΩ (exclui U de momento
>     discreto — «de dimensão finita» ou de torre). Primeiro consumidor de `V_continuous`.

```lean
theorem null_point_spectrum_excluded (C : ContratoH2 W R N) (ψ : W.H) (ω : ℝ)
    (h : ∀ l : ℝ, W.U (l • nullDir) ψ = Complex.exp (((l * ω : ℝ) : ℂ) * I) • ψ) :
    ψ ∈ (ℂ ∙ W.vac) := …
```

**theorem** `ORDEM016.Photon.Contract.transverse_U_excluded` (proof elided · prova elidida)

> (T1, cético 1) U que só lê as coordenadas transversais não habita.

```lean
theorem transverse_U_excluded {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization}
    (hU : ∀ a : Fin 4 → ℝ, W.U a = W.U ![0, 0, a 2, a 3]) : IsEmpty (ContratoH2 W R N) := …
```

**theorem** `ORDEM016.Photon.Contract.discrete_null_momentum_excluded` (proof elided · prova elidida)

> (T4', cético 1) U de momento nulo discreto ⟹ vazio.

```lean
theorem discrete_null_momentum_excluded {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization}
    (hpt : ∃ (ψ : W.H) (ω : ℝ), ψ ∉ (ℂ ∙ W.vac) ∧
      ∀ l : ℝ, W.U (l • nullDir) ψ = Complex.exp (((l * ω : ℝ) : ℂ) * I) • ψ) :
    IsEmpty (ContratoH2 W R N) := …
```

**theorem** `ORDEM016.Photon.Contract.translate_null_subset` (proof elided · prova elidida)

```lean
theorem translate_null_subset (l : ℝ) (hl : 0 ≤ l) :
    ORDEM016.Photon.SpecificAQFT.translate (l • nullDir) rightWedge ⊆ rightWedge := …
```

**theorem** `ORDEM016.Photon.Contract.halfsided_inclusion` (proof elided · prova elidida)

> [DERIVED] ★ (a) A INCLUSÃO SEMILATERAL, da covariância e da isotonia do kernel.

```lean
theorem halfsided_inclusion (W : TGLSpecificAQFTWitness) (l : ℝ) (hl : 0 ≤ l)
    (T : W.H →L[ℂ] W.H) (hT : T ∈ W.net rightWedge) :
    W.U (l • nullDir) * T * W.U (-(l • nullDir)) ∈ W.net rightWedge := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.contract_borchers_form` (proof elided · prova elidida)

> [DERIVED] ★ (b) A FORMA DE BORCHERS no contrato: Δ^{it} U(λn) Δ^{−it} = U(e^{−2πt}·λ·n).

```lean
theorem ContratoH2.contract_borchers_form {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} (C : ContratoH2 W R N) (t l : ℝ) :
    (C.Δit t).conjStarAlgEquiv (W.U (l • nullDir))
      = W.U ((Real.exp (-(2 * Real.pi * t)) * l) • nullDir) := …
```

**theorem** `ORDEM016.Photon.Contract.positiveEnergy_orientation` (proof elided · prova elidida)

> [DERIVED] (c) a orientação de `PositiveEnergy`: z ↦ e^{izλ} (λ ≥ 0) é limitada no semiplano superior.

```lean
theorem positiveEnergy_orientation (lam : ℝ) (hlam : 0 ≤ lam) (z : ℂ) (hz : 0 ≤ z.im) :
    ‖Complex.exp (I * z * lam)‖ ≤ 1 := …
```

**theorem** `ORDEM016.Photon.Contract.KMSAt.rescale` (proof elided · prova elidida)

> [DERIVED] REESCALA DO KMS: α KMS a β ⟹ τ ↦ α(cτ) KMS a β/c.

```lean
theorem KMSAt.rescale {W : TGLSpecificAQFTWitness} {α : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)} {β : ℝ}
    (h : KMSAt W α β) {c : ℝ} (hc : 0 < c) :
    KMSAt W (fun τ => α (c * τ)) (β / c) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.modular_is_boost_at_two_pi` (proof elided · prova elidida)

```lean
theorem modular_is_boost_at_two_pi (C : ContratoH2 W R N) :
    (fun t => C.Δit (-t)) = (fun t => C.boost.V (2 * Real.pi * t)) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.unruh_is_kms` (proof elided · prova elidida)

> [DERIVED] ★ UNRUH COMO RELAÇÃO KMS: o fluxo de Killing τ ↦ V(κτ) é KMS a β = 2π/κ. ⚠ (rodada 2) isto fixa
>     o PRODUTO β_Killing·κ = 2π — NÃO o valor de κ (cético 1, `kms_product_is_two_pi`).

```lean
theorem unruh_is_kms (C : ContratoH2 W R N) :
    KMSAt W C.killingFlow (2 * Real.pi / C.kappa) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.unruh_is_kms_temperature` (proof elided · prova elidida)

```lean
theorem unruh_is_kms_temperature (C : ContratoH2 W R N) :
    KMSAt W C.killingFlow (1 / C.unruhTemperature) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.kms_product_is_two_pi` (proof elided · prova elidida)

> [DERIVED] a relação que o tipo fixa: β_Killing·κ = 2π (a do cético 1).

```lean
theorem kms_product_is_two_pi (C : ContratoH2 W R N) :
    (2 * Real.pi / C.kappa) * C.kappa = 2 * Real.pi := …
```

**def** `ORDEM016.Photon.Contract.ContratoH2.refRadius`

> o raio de Rindler do relógio de N.

```lean
def refRadius (N : KillingNormalization) : ℝ := Real.sqrt (N.point 1 ^ 2 - N.point 0 ^ 2)
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.refRadius_pos` (proof elided · prova elidida)

```lean
theorem refRadius_pos (N : KillingNormalization) : 0 < refRadius N := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.kappa_mul_radius` (proof elided · prova elidida)

> [DERIVED] κ·ρ(N) = 1.

```lean
theorem kappa_mul_radius (C : ContratoH2 W R N) : C.kappa * refRadius N = 1 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.kappa_eq_inv_radius` (proof elided · prova elidida)

> [DERIVED] ★ κ = 1/ρ(N): o VALOR de κ é o do relógio externo.

```lean
theorem kappa_eq_inv_radius (C : ContratoH2 W R N) : C.kappa = 1 / refRadius N := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.kappa_fixed` (proof elided · prova elidida)

> [DERIVED] ★★ κ FIXO DADO N: dois habitantes de `ContratoH2 W R N` têm o MESMO κ (o `rekappa` do cético 1 e
>     o `regauge` do cético 2 NÃO habitam o mesmo tipo indexado).

```lean
theorem kappa_fixed (C C' : ContratoH2 W R N) : C.kappa = C'.kappa := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.no_rekappa` (proof elided · prova elidida)

```lean
theorem no_rekappa (C : ContratoH2 W R N) {κ' : ℝ} (h : κ' ≠ C.kappa) :
    ¬ ∃ C' : ContratoH2 W R N, C'.kappa = κ' := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.observer_unit_of_index` (proof elided · prova elidida)

> a unidade do Killing no relógio de N' com κ' = 1/ρ(N').

```lean
theorem observer_unit_of_index (N' : KillingNormalization) :
    minkowskiSq (killingField (1 / refRadius N') N'.point) = 1 := …
```

**def** `ORDEM016.Photon.Contract.ContratoH2.reindex`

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

**theorem** `ORDEM016.Photon.Contract.ContratoH2.kappa_is_input` (proof elided · prova elidida)

> [DERIVED] ★★ HONESTO: o par (W, R) NÃO fixa κ — se há habitante sobre algum N, há sobre TODO N'. O valor
>     de κ é o [INPUT] N; a v3.1 NÃO «fixa o parâmetro espectral» a partir do par.

```lean
theorem kappa_is_input (h : Nonempty (ContratoH2 W R N)) (N' : KillingNormalization) :
    Nonempty (ContratoH2 W R N') := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.killingFlow_add` (proof elided · prova elidida)

```lean
theorem killingFlow_add (C : ContratoH2 W R N) (τ σ : ℝ) :
    C.killingFlow (τ + σ) = (C.killingFlow σ).trans (C.killingFlow τ) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.killingFlow_zero` (proof elided · prova elidida)

```lean
theorem killingFlow_zero (C : ContratoH2 W R N) :
    C.killingFlow 0 = LinearIsometryEquiv.refl ℂ W.H := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.modularEnergy_of_boostEnergy` (proof elided · prova elidida)

```lean
theorem modularEnergy_of_boostEnergy (C : ContratoH2 W R N) {ψ : W.H} {b : ℝ}
    (h : HasBoostEnergy C.boost.V ψ b) : HasModularEnergy C.Δit ψ (2 * Real.pi * b) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.modularEnergy_unique` (proof elided · prova elidida)

```lean
theorem modularEnergy_unique {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    {D : ℝ → (H ≃ₗᵢ[ℂ] H)} {ψ : H} {k k' : ℝ}
    (h : HasModularEnergy D ψ k) (h' : HasModularEnergy D ψ k') : k = k' := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.vac_modularEnergy` (proof elided · prova elidida)

```lean
theorem vac_modularEnergy (C : ContratoH2 W R N) : HasModularEnergy C.Δit W.vac 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.vac_boostEnergy` (proof elided · prova elidida)

```lean
theorem vac_boostEnergy (C : ContratoH2 W R N) : HasBoostEnergy C.boost.V W.vac 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.inner_vac_Δit` (proof elided · prova elidida)

```lean
theorem inner_vac_Δit (C : ContratoH2 W R N) (t : ℝ) (φ : W.H) :
    ⟪W.vac, C.Δit t φ⟫_ℂ = ⟪W.vac, φ⟫_ℂ := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.bilateral_no_first_order` (proof elided · prova elidida)

> [DERIVED] ★★ (cético 2, CeticoFirstLaw.lean 39e2508fdde98aef, transposto) a energia modular BILATERAL da
>     perturbação Ω + εφ é ε²·k_φ: SEM termo de 1ª ordem. É por isso que o δS de H3 v3.1 NÃO é esta energia,
>     e sim a carga UNILATERAL do corte nulo (`windowEntropy`).

```lean
theorem bilateral_no_first_order (C : ContratoH2 W R N) {φ : W.H} {k : ℝ}
    (hk : HasModularEnergy C.Δit φ k) (ε : ℝ) :
    HasModularEnergy C.Δit (W.vac + (ε : ℂ) • φ) (ε ^ 2 * k) := …
```

**theorem** `ORDEM016.Photon.Contract.implementer_unique` (proof elided · prova elidida)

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

**theorem** `ORDEM016.Photon.Contract.tower_excluded` (proof elided · prova elidida)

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

**theorem** `ORDEM016.Photon.Contract.ContratoH2.Δit_determined` (proof elided · prova elidida)

```lean
theorem Δit_determined (C C' : ContratoH2 W R N) (t : ℝ) : C.Δit t = C'.Δit t := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.Δit_index_free` (proof elided · prova elidida)

> [DERIVED] o Δit NÃO depende do índice N (dois habitantes sobre N e N' têm o mesmo Δit).

```lean
theorem Δit_index_free {N' : KillingNormalization} (C : ContratoH2 W R N) (C' : ContratoH2 W R N')
    (t : ℝ) : C.Δit t = C'.Δit t := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.boostMat_det_isUnit` (proof elided · prova elidida)

```lean
theorem boostMat_det_isUnit (s : ℝ) : IsUnit (boostMat s).det := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.feeds_finite_face` (proof elided · prova elidida)

```lean
theorem feeds_finite_face (C : ContratoH2 W R N) {x : Fin 4 → ℝ} (hx : x ∈ rightWedge) :
    (C.E x)⁻¹ * C.E x = 1 ∧ LorentzByCongruence (solderMetric4 (C.E x)⁻¹) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.det_unit_along_orbit` (proof elided · prova elidida)

```lean
theorem det_unit_along_orbit (C : ContratoH2 W R N) (s : ℝ) {x : Fin 4 → ℝ} (hx : x ∈ rightWedge) :
    IsUnit (C.E (wedgeBoostMap s x)).det := …
```

**theorem** `ORDEM016.Photon.Contract.curvedFrame_not_dragged` (proof elided · prova elidida)

```lean
theorem curvedFrame_not_dragged :
    ¬ ∀ (s : ℝ) (x : Fin 4 → ℝ), x ∈ rightWedge →
        theCurvedFrame.E (wedgeBoostMap s x) = boostMat s * theCurvedFrame.E x := …
```

**theorem** `ORDEM016.Photon.Contract.curvedFrame_fiducial_not_modular` (proof elided · prova elidida)

```lean
theorem curvedFrame_fiducial_not_modular (κ : ℝ) :
    ¬ ∀ x ∈ rightWedge, ∃ c : ℝ, 0 < c ∧
        (fun i => theCurvedFrame.E x i 0) = c • killingField κ x := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.frame_ne_curvedFrame_by_drag` (proof elided · prova elidida)

```lean
theorem frame_ne_curvedFrame_by_drag (C : ContratoH2 W R N) : C.E ≠ theCurvedFrame.E := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.frame_ne_curvedFrame_by_fiducial` (proof elided · prova elidida)

```lean
theorem frame_ne_curvedFrame_by_fiducial (C : ContratoH2 W R N) : C.E ≠ theCurvedFrame.E := …
```

**theorem** `ORDEM016.Photon.Contract.shift_point` (proof elided · prova elidida)

> aritmética de pontos no gerador.

```lean
theorem shift_point (x : Fin 4 → ℝ) (l μ : ℝ) :
    (x + l • nullDir) + (μ - l) • nullDir = x + μ • nullDir := …
```

**theorem** `ORDEM016.Photon.Contract.nullPlaneCharge_of_zero` (proof elided · prova elidida)

> [DERIVED] a carga nula de uma energia nula identicamente nula é 0.

```lean
theorem nullPlaneCharge_of_zero {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H)
    (h : ∀ x, nullEnergy T ψ x = 0) : nullPlaneCharge T ψ = 0 := …
```

**theorem** `ORDEM016.Photon.Contract.nullEnergy_vac` (proof elided · prova elidida)

> [DERIVED] o vácuo não tem energia nula (T_vac).

```lean
theorem nullEnergy_vac {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (x : Fin 4 → ℝ) :
    nullEnergy T W.vac x = 0 := …
```

**theorem** `ORDEM016.Photon.Contract.nullEnergy_covariant` (proof elided · prova elidida)

> [DERIVED] a energia nula é covariante (T_covariant).

```lean
theorem nullEnergy_covariant {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (a : Fin 4 → ℝ)
    (ψ : W.H) (x : Fin 4 → ℝ) : nullEnergy T (W.U a ψ) x = nullEnergy T ψ (x - a) := …
```

**theorem** `ORDEM016.Photon.Contract.areaDensity_smul` (proof elided · prova elidida)

```lean
theorem areaDensity_smul (c : ℝ) (h : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) (x : Fin 4 → ℝ) :
    areaDensity (fun y => c • h y) x = c * areaDensity h x := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.response_vac` (proof elided · prova elidida)

> [DERIVED] a resposta do vácuo é nula (T_vac + propagator_zero).

```lean
theorem response_vac (C : ContratoH3 W R N T) : C.response W.vac = 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.response_covariant_v31` (proof elided · prova elidida)

> [DERIVED] ★ a COVARIÂNCIA DA RESPOSTA é teorema (T_covariant + propagator_covariant).

```lean
theorem response_covariant_v31 (C : ContratoH3 W R N T) (a : Fin 4 → ℝ) (ψ : W.H) (x : Fin 4 → ℝ) :
    C.response (W.U a ψ) x = C.response ψ (x - a) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.same_source_same_geometry` (proof elided · prova elidida)

> [DERIVED] ★★ MESMA FONTE, MESMA GEOMETRIA: dois estados com o mesmo ⟨T⟩ têm a mesma resposta (não há escolha
>     por estado — a objeção central dos dois céticos).

```lean
theorem same_source_same_geometry (C : ContratoH3 W R N T) {ψ φ : W.H} (h : T.T ψ = T.T φ) :
    C.response ψ = C.response φ := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.theta_along` (proof elided · prova elidida)

> [DERIVED] θ é a derivada da densidade de área em TODO parâmetro do gerador (não só em 0).

```lean
theorem theta_along (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible) (x : Fin 4 → ℝ)
    (l : ℝ) :
    HasDerivAt (fun μ => areaDensity (C.response ψ) (x + μ • nullDir))
      (C.theta ψ (x + l • nullDir)) l := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.theta_deriv_along` (proof elided · prova elidida)

> [DERIVED] a lei local em TODO parâmetro do gerador.

```lean
theorem theta_deriv_along (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) (l : ℝ) :
    HasDerivAt (fun μ => C.theta ψ (x + μ • nullDir))
      (-(8 * Real.pi * C.G) * nullEnergy T ψ (x + l • nullDir)) l := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.first_law_window` (proof elided · prova elidida)

> [DERIVED] ★★★ A PRIMEIRA LEI DA JANELA (integração EXATA, sem janela pequena): em todo gerador nulo por x,
>     para todo corte c e toda janela [c, d] cuja expansão se anula no fim (equilíbrio, θ(d) = 0),
>         a(d) − a(c) = 8πG ∫_c^d (λ − c) T_nn(x + λn) dλ.
>     Prova: F(μ) = (μ − c)θ(μ) − a(μ) tem F′ = (μ − c)·θ′ = −8πG(μ − c)T_nn (FTC).

```lean
theorem first_law_window (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) (c d : ℝ) (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowArea (C.response ψ) x c d = 8 * Real.pi * C.G * windowCharge T ψ x c d := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.bekenstein_hawking_window` (proof elided · prova elidida)

> [DERIVED] ★★ BEKENSTEIN–HAWKING DA JANELA: δS = δA/(4G), com δS = 2π × a carga unilateral do corte.

```lean
theorem bekenstein_hawking_window (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) (c d : ℝ) (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowEntropy T ψ x c d = windowArea (C.response ψ) x c d / (4 * C.G) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.clausius_window` (proof elided · prova elidida)

> [DERIVED] CLAUSIUS da janela: δQ = T_U·δS — IDENTIDADE (δS := δQ/T_U, a leitura do cético 2).

```lean
theorem clausius_window (C : ContratoH3 W R N T) (ψ : W.H) (x : Fin 4 → ℝ) (c d : ℝ) :
    windowHeat C.H2.kappa T ψ x c d = C.H2.unruhTemperature * windowEntropy T ψ x c d := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.einstein_coefficient_window` (proof elided · prova elidida)

> [DERIVED] ★ o 8πG da janela: δQ = κ·δA/(8πG).

```lean
theorem einstein_coefficient_window (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) (c d : ℝ) (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowHeat C.H2.kappa T ψ x c d
      = C.H2.kappa * windowArea (C.response ψ) x c d / (8 * Real.pi * C.G) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.kappa_cancels_window` (proof elided · prova elidida)

> [DERIVED] κ cancela: δQ/T_U = δS.

```lean
theorem kappa_cancels_window (C : ContratoH3 W R N T) (ψ : W.H) (x : Fin 4 → ℝ) (c d : ℝ) :
    windowHeat C.H2.kappa T ψ x c d / C.H2.unruhTemperature = windowEntropy T ψ x c d := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.nontrivial_null_energy` (proof elided · prova elidida)

> [DERIVED] ★ a energia nula NÃO se anula: há estado admissível e ponto com T_nn ≠ 0
>     (de `admissible_nontrivial` + `modular_charge`).

```lean
theorem nontrivial_null_energy (C : ContratoH3 W R N T) :
    ∃ ψ ∈ C.admissible, ∃ x : Fin 4 → ℝ, nullEnergy T ψ x ≠ 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.expansion_not_constant` (proof elided · prova elidida)

> [DERIVED] ★★ A EXPANSÃO NÃO É CONSTANTE: em todo habitante há estado admissível e gerador em que θ varia.
>     (Refuta todo «ajustador» cuja densidade de área é afim ao longo dos geradores.)

```lean
theorem expansion_not_constant (C : ContratoH3 W R N T) :
    ∃ ψ ∈ C.admissible, ∃ x : Fin 4 → ℝ, ∃ l : ℝ,
      C.theta ψ (x + l • nullDir) ≠ C.theta ψ (x + 0 • nullDir) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.response_not_identically_zero` (proof elided · prova elidida)

> [DERIVED] a resposta nula é recusada: se `response ψ = 0` para todo estado admissível, contradição.

```lean
theorem response_not_identically_zero (C : ContratoH3 W R N T) :
    ¬ ∀ ψ ∈ C.admissible, C.response ψ = 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.slope_response_excluded` (proof elided · prova elidida)

> [DERIVED] ★★ (refuta o ajustador «inclinação por estado» dos céticos, porte linear de `toyResp`/`expFrame`)
>     NENHUM habitante tem resposta da forma h_ψ(x) = (c(ψ)·x⁰)·M: a covariância força c ≡ 0, e então a
>     resposta é nula — recusada acima.

```lean
theorem slope_response_excluded (C : ContratoH3 W R N T) (c : W.H → ℝ)
    (M : Matrix (Fin 4) (Fin 4) ℝ) (hresp : ∀ ψ x, C.response ψ x = (c ψ * x 0) • M) : False := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.exp_response_excluded` (proof elided · prova elidida)

> [DERIVED] ★★ (refuta o porte exponencial do ajustador) NENHUM habitante tem resposta
>     h_ψ(x) = (e^{c(ψ)·x⁰} − 1)·M: a covariância força e^{−c(ψ)} = 1, logo c ≡ 0 e a resposta é nula.

```lean
theorem exp_response_excluded (C : ContratoH3 W R N T) (c : W.H → ℝ)
    (M : Matrix (Fin 4) (Fin 4) ℝ)
    (hresp : ∀ ψ x, C.response ψ x = (Real.exp (c ψ * x 0) - 1) • M) : False := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.slope_propagator_excluded` (proof elided · prova elidida)

> [DERIVED] ★★ o ajustador POR FONTE (o porte mais forte dos céticos na v3.1) é excluído: nenhum habitante
>     tem propagador da forma 𝔉(f)(x) = (c(f)·x⁰)·M.

```lean
theorem slope_propagator_excluded (C : ContratoH3 W R N T)
    (c : ((Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) → ℝ) (M : Matrix (Fin 4) (Fin 4) ℝ)
    (hP : ∀ f x, C.propagator f x = (c f * x 0) • M) : False := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.exp_propagator_excluded` (proof elided · prova elidida)

> [DERIVED] ★★ idem para o porte exponencial por fonte.

```lean
theorem exp_propagator_excluded (C : ContratoH3 W R N T)
    (c : ((Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) → ℝ) (M : Matrix (Fin 4) (Fin 4) ℝ)
    (hP : ∀ f x, C.propagator f x = (Real.exp (c f * x 0) - 1) • M) : False := …
```

**def** `ORDEM016.Photon.Contract.ContratoH3.rescaleG`

> ★ G NÃO É PREDITO (rota de Jacobson, G = 1/(4ħη) é entrada): de todo habitante sai outro, com o MESMO H2, a
>     MESMA classe e o MESMO T, e G' arbitrário — a resposta escala por G'/G. [KNOWN: Jacobson 1995.]

```lean
def rescaleG (C : ContratoH3 W R N T) (G' : ℝ) (hG' : 0 < G') : ContratoH3 W R N T where …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.G_not_predicted` (proof elided · prova elidida)

```lean
theorem G_not_predicted (C : ContratoH3 W R N T) (G' : ℝ) (hG' : 0 < G') :
    ∃ C' : ContratoH3 W R N T, C'.H2 = C.H2 ∧ C'.G = G' ∧ C'.admissible = C.admissible := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.theta_vac` (proof elided · prova elidida)

> [DERIVED] (lê `vac_admissible`) o VÁCUO ESTÁ EM EQUILÍBRIO: θ_Ω ≡ 0.

```lean
theorem theta_vac (C : ContratoH3 W R N T) (x : Fin 4 → ℝ) : C.theta W.vac x = 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.windowCharge_covariant` (proof elided · prova elidida)

```lean
theorem windowCharge_covariant (a : Fin 4 → ℝ) (ψ : W.H) (x : Fin 4 → ℝ) (c d : ℝ) :
    windowCharge T (W.U a ψ) x c d = windowCharge T ψ (x - a) c d := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.windowArea_covariant` (proof elided · prova elidida)

```lean
theorem windowArea_covariant (C : ContratoH3 W R N T) (a : Fin 4 → ℝ) (ψ : W.H) (x : Fin 4 → ℝ)
    (c d : ℝ) : windowArea (C.response (W.U a ψ)) x c d = windowArea (C.response ψ) (x - a) c d := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.first_law_translated` (proof elided · prova elidida)

> [DERIVED] ★ (lê `admissible_translate`) A LEI VALE EM TODA A FAMÍLIA TRANSLADADA DE HORIZONTES: a primeira
>     lei da janela do estado U(a)ψ no gerador por x é a do estado ψ no gerador por x − a — o mesmo G, o mesmo T.

```lean
theorem first_law_translated (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (a : Fin 4 → ℝ) (x : Fin 4 → ℝ) (c d : ℝ)
    (hθ : C.theta (W.U a ψ) (x + d • nullDir) = 0) :
    windowArea (C.response ψ) (x - a) c d = 8 * Real.pi * C.G * windowCharge T ψ (x - a) c d := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.response_null_null_zero` (proof elided · prova elidida)

> [DERIVED] (lê `lightcone_gauge`) o gerador continua NULO na métrica perturbada: δg_nn = nᵀ h n = 0.

```lean
theorem response_null_null_zero (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) : pairing (C.response ψ x) nullDir nullDir = 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.response_row_null` (proof elided · prova elidida)

> [DERIVED] (lê `response_symm` + `lightcone_gauge`) o gauge vale nos DOIS índices: nᵀ h = 0.

```lean
theorem response_row_null (C : ContratoH3 W R N T) {ψ : W.H} (hψ : ψ ∈ C.admissible)
    (x : Fin 4 → ℝ) : Matrix.vecMul nullDir (C.response ψ x) = 0 := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH3.areaDensity_is_linearized_area` (proof elided · prova elidida)

> [DERIVED] ★ (lê `background_screen_flat`) a DENSIDADE DE ÁREA LINEARIZADA É a variação de primeira ordem da
>     área da tela do FUNDO DE H2: d/dε √|det(tela(g_H2 + ε h))| em ε = 0 é −(h₂₂ + h₃₃)/2.

```lean
theorem areaDensity_is_linearized_area (C : ContratoH3 W R N T) {x : Fin 4 → ℝ} (hx : x ∈ rightWedge)
    (h : Matrix (Fin 4) (Fin 4) ℝ) :
    HasDerivAt (fun ε : ℝ => Real.sqrt |(screenBlockV31 (solderMetric4 (C.H2.E x)⁻¹ + ε • h)).det|)
      (-(h 2 2 + h 3 3) / 2) 0 := …
```

**def** `ORDEM016.Photon.Contract.ContratoH3.toHorizonData`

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

**theorem** `ORDEM016.Photon.Contract.ContratoH3.feeds_the_master` (proof elided · prova elidida)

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

**theorem** `ORDEM016.Photon.Contract.contratoH2_empty_of_unfaithful` (proof elided · prova elidida)

```lean
theorem contratoH2_empty_of_unfaithful (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization)
    (h : ∃ a : Fin 4 → ℝ, a ≠ 0 ∧ W.U a = 1) : IsEmpty (ContratoH2 W R N) := …
```

**theorem** `ORDEM016.Photon.Contract.contratoH2_empty_on_legacy` (proof elided · prova elidida)

```lean
theorem contratoH2_empty_on_legacy (N : KillingNormalization) :
    IsEmpty (ContratoH2 ORDEM016.Photon.Transport.legacyW ORDEM016.Photon.Transport.legacyR N) := …
```

**theorem** `ORDEM016.Photon.Contract.contratoH3_empty_on_legacy` (proof elided · prova elidida)

```lean
theorem contratoH3_empty_on_legacy (N : KillingNormalization)
    (T : StressTensorData ORDEM016.Photon.Transport.legacyW) :
    IsEmpty (ContratoH3 ORDEM016.Photon.Transport.legacyW ORDEM016.Photon.Transport.legacyR N T) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.commuting_translations_excluded` (proof elided · prova elidida)

```lean
theorem ContratoH2.commuting_translations_excluded {W : TGLSpecificAQFTWitness}
    {R : TGLModularRealization W} {N : KillingNormalization} (C : ContratoH2 W R N) :
    ¬ ∀ (t : ℝ) (a : Fin 4 → ℝ), (C.Δit t).conjStarAlgEquiv (W.U a) = W.U a := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoH2.bw_sign_matters` (proof elided · prova elidida)

> [DERIVED] ★ o sinal de BW é load-bearing: nenhum habitante satisfaz também Δ^{it} = V(+2πt).

```lean
theorem ContratoH2.bw_sign_matters {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} (C : ContratoH2 W R N) :
    ¬ ∀ t : ℝ, C.Δit t = C.boost.V (2 * Real.pi * t) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoImportH3.nonvacuous` (proof elided · prova elidida)

```lean
theorem ContratoImportH3.nonvacuous {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} {T : StressTensorData W}
    {h2 : ContratoH2 W R N} (I : ContratoImportH3 W R N T h2) : Nonempty (ContratoH3 W R N T) := …
```

**theorem** `ORDEM016.Photon.Contract.ContratoImportH3.same_horizon_data` (proof elided · prova elidida)

```lean
theorem ContratoImportH3.same_horizon_data {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    {N : KillingNormalization} {T : StressTensorData W}
    {h2 : ContratoH2 W R N} (I : ContratoImportH3 W R N T h2) :
    (I.produce h2).H2.kappa = h2.kappa ∧ (I.produce h2).H2.Δit = h2.Δit ∧
      (I.produce h2).H2.boost = h2.boost := …
```

**theorem** `ORDEM016.Photon.Contract.no_import_on_legacy` (proof elided · prova elidida)

```lean
theorem no_import_on_legacy (N : KillingNormalization) (T : StressTensorData ORDEM016.Photon.Transport.legacyW) :
    ¬ ∃ h2 : ContratoH2 ORDEM016.Photon.Transport.legacyW ORDEM016.Photon.Transport.legacyR N,
        Nonempty (ContratoImportH3 ORDEM016.Photon.Transport.legacyW ORDEM016.Photon.Transport.legacyR N T h2) := …
```

### `TGLExt.O16.PhotonContract_v2` · v375 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PhotonContract_v2.lean)

> # CONTRATO DE TIPO v3.1 DE H2 / H3 / IMPORT-H3 — O TIPO (só definições)
>   [TGLExt — v371, pedra da gerência (25/09/2026), por ordem do operador «sim, entra tudo»; transposta de
>    `scratchpad\contrato_v3\v31\ContratoQG_v31.lean` (sha16 e44e485a79dacf01): mudam SÓ o caminho do módulo, os imports locais, o namespace da reta de luz
>    (se houver) e este cabeçalho; renomes para o índice da IALD não ver homônimo: screenBlock → screenBlockV31.
>    NÃO cunha nome reservado; NÃO move o gate; PROVADA ≠ CONFIRMADA]
>   ⚠ v371: entram no kernel SÓ o tipo (este arquivo), `ContratoQG_v31_Teoremas` e `FlagNetV31`. As
>   `ContratoQG_v31_Paredes`, `PonteV3V31` e os probes ficam FORA: importam o contrato v2, a v3 e os brinquedos,
>   e os probes falham por construção (rc = 1 esperado). O leitor H2/H3 (G_W2) segue DESLIGADO; os quatro
>   índices (W₀, R₀), N₀, T₀ e o tipo de `m_pos` seguem [INPUT] a ratificar pelo operador.
>   ⚠ VACUIDADE, dita: nenhum habitante de ContratoH2/ContratoH3 v3.1 é exibido no kernel; a não-vacuidade para o campo livre
>   é argumento à mão (DIVERGENCIAS.md §2.7/§3), NÃO teorema — os teoremas deste contrato valem para todo habitante, possivelmente
>   nenhum. O único par concreto do kernel, o legado, NÃO o habita (teorema). `ContratoImportH3.nonvacuous` é condicional; o índice
>   h2 do import não entra em campo algum.
>
>
>   A v3.1 é a v3 (74e2f6be62211c04) CORRIGIDA pelos dois céticos da rodada 1. Este arquivo tem SÓ o tipo;
>   teoremas em `ContratoQG_v31_Teoremas.lean`, paredes em `ContratoQG_v31_Paredes.lean`. As divergências
>   (o que se aceitou, o que se recusou e com que fonte) estão em `DIVERGENCIAS.md`.
>
>   Os tipos que os nomes reservados terão de habitar (NENHUM é cunhado aqui):
>
>     TGLExt.qgPrice_H2_smoothModularFourFrame_discharged    : ContratoH2 W₀ R₀ N₀
>     TGLExt.qgPrice_H3_localHorizonEquilibrium_discharged  : ContratoH3 W₀ R₀ N₀ T₀
>     TGLExt.qgImport_H3_horizonEquilibriumData_produced    : ContratoImportH3 W₀ R₀ N₀ T₀ qgPrice_H2_…
>
>   com (W₀, R₀) o par a ratificar (partição M01), N₀ a NORMALIZAÇÃO DO KILLING e T₀ o TENSOR DE
>   ENERGIA-MOMENTO do par. Os quatro são ÍNDICES, parametrizados; nenhum é escolhido aqui.
>
> ## O que muda da v3 para a v3.1 (e porquê — ver DIVERGENCIAS.md)
>   (κ)  [cético 1 IMPORTANTE, cético 2 IMPORTANTE — ACEITO] na v3 o VALOR de κ era calibre (`rekappa`,
>        `regauge`): o tipo só fixava o produto β_Killing·κ = 2π. Na v3.1 a calibração é um ÍNDICE EXTERNO
>        `N : KillingNormalization` [INPUT]: o ponto de referência (relógio/detector) cuja aceleração
>        própria é κ. Dentro de `ContratoH2 W R N`, κ é FIXO (teorema `kappa_fixed`); mas o par (W, R) NÃO
>        fixa κ (teorema `kappa_is_input`: todo N' é realizado). A frase «κ amarrado» da v3 está retirada.
>   (H3) [cético 1 BLOQUEANTE, cético 2 IMPORTANTE — ACEITO] H3 v3 era pagável por AJUSTE estado a estado
>        (resposta e matéria livres por estado; `toyH3`, `adjustH3`, `genericImport`). Na v3.1:
>        * a matéria NÃO é do habitante: é o índice `T : Str …

**def** `ORDEM016.Photon.Contract.wedgeBoostMap`

> a ação geométrica do boost no plano (0,1) (rapidez `s`), com a matriz `TGLExt.boostMat` do kernel.

```lean
def wedgeBoostMap (s : ℝ) (x : Fin 4 → ℝ) : Fin 4 → ℝ := (boostMat s).mulVec x
```

**def** `ORDEM016.Photon.Contract.killingField`

> o campo de Killing do boost normalizado por κ: ξ_κ(x) = κ·(x¹, x⁰, 0, 0).

```lean
def killingField (κ : ℝ) (x : Fin 4 → ℝ) : Fin 4 → ℝ := κ • ![x 1, x 0, 0, 0]
```

**def** `ORDEM016.Photon.Contract.nullDir`

> o vetor nulo do horizonte futuro da cunha: n = (1, 1, 0, 0).

```lean
def nullDir : Fin 4 → ℝ := ![1, 1, 0, 0]
```

**theorem** `ORDEM016.Photon.Contract.boostMat_add` (proof elided · prova elidida)

> [DERIVED] ★ A LEI DE GRUPO DO BOOST: boostMat(a+b) = boostMat a · boostMat b (lida de `theBoost_add`,
>     PoincareGroup.lean:173).

```lean
theorem boostMat_add (a b : ℝ) : boostMat (a + b) = boostMat a * boostMat b := …
```

**theorem** `ORDEM016.Photon.Contract.boostMat_zero` (proof elided · prova elidida)

```lean
theorem boostMat_zero : boostMat 0 = 1 := …
```

**theorem** `ORDEM016.Photon.Contract.wedgeBoostMap_add` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_add (a b : ℝ) (x : Fin 4 → ℝ) :
    wedgeBoostMap (a + b) x = wedgeBoostMap a (wedgeBoostMap b x) := …
```

**theorem** `ORDEM016.Photon.Contract.wedgeBoostMap_zero` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_zero (x : Fin 4 → ℝ) : wedgeBoostMap 0 x = x := …
```

**theorem** `ORDEM016.Photon.Contract.wedgeBoostMap_smul` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_smul (s c : ℝ) (x : Fin 4 → ℝ) :
    wedgeBoostMap s (c • x) = c • wedgeBoostMap s x := …
```

**theorem** `ORDEM016.Photon.Contract.wedgeBoostMap_apply0` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_apply0 (s : ℝ) (x : Fin 4 → ℝ) :
    wedgeBoostMap s x 0 = Real.cosh s * x 0 + Real.sinh s * x 1 := …
```

**theorem** `ORDEM016.Photon.Contract.wedgeBoostMap_apply1` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_apply1 (s : ℝ) (x : Fin 4 → ℝ) :
    wedgeBoostMap s x 1 = Real.sinh s * x 0 + Real.cosh s * x 1 := …
```

**theorem** `ORDEM016.Photon.Contract.wedgeBoostMap_nullDir` (proof elided · prova elidida)

> [DERIVED] o vetor nulo é autodireção do boost com dilatação e^s.

```lean
theorem wedgeBoostMap_nullDir (s : ℝ) : wedgeBoostMap s nullDir = Real.exp s • nullDir := …
```

**def** `ORDEM016.Photon.Contract.kmsStrip`

```lean
def kmsStrip (β : ℝ) : Set ℂ := {z | 0 < z.im ∧ z.im < β}
```

**def** `ORDEM016.Photon.Contract.upperHalf`

```lean
def upperHalf : Set ℂ := {z | 0 < z.im}
```

**def** `ORDEM016.Photon.Contract.forwardCone`

```lean
def forwardCone : Set (Fin 4 → ℝ) := {a | 0 ≤ a 0 ∧ 0 ≤ minkowskiSq a}
```

**def** `ORDEM016.Photon.Contract.KMSAt`

> **KMS a β** (forma vetorial) de um grupo a um parâmetro α sobre (W.net cunha, W.vac). [KNOWN:
>     caracteriza o grupo modular (Takesaki); aqui é DEFINIÇÃO de tipo.]

```lean
def KMSAt (W : TGLSpecificAQFTWitness) (α : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)) (β : ℝ) : Prop :=
  ∀ A ∈ W.net rightWedge, ∀ B ∈ W.net rightWedge, ∃ F : ℂ → ℂ,
    DiffContOnCl ℂ F (kmsStrip β) ∧
    (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → z.im ≤ β → ‖F z‖ ≤ M) ∧
    (∀ t : ℝ, F t = ⟪(star A) W.vac, α t (B W.vac)⟫_ℂ) ∧
    (∀ t : ℝ, F (t + β * I) = ⟪(star B) W.vac, α (-t) (A W.vac)⟫_ℂ)
```

**def** `ORDEM016.Photon.Contract.PositiveEnergy`

> **Energia positiva** (forma analítica) [KNOWN: equivalente a a·P ≥ 0; aqui é DEFINIÇÃO].

```lean
def PositiveEnergy (W : TGLSpecificAQFTWitness) : Prop :=
  ∀ a ∈ forwardCone, ∀ ψ : W.H, ∃ F : ℂ → ℂ,
    DiffContOnCl ℂ F upperHalf ∧
    (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖F z‖ ≤ M) ∧
    (∀ t : ℝ, F t = ⟪ψ, W.U (t • a) ψ⟫_ℂ)
```

**def** `ORDEM016.Photon.Contract.HasModularEnergy`

> a expectativa do hamiltoniano modular BILATERAL K = −log Δ: d/dt ⟪ψ, Δ^{it}ψ⟫|₀ = −i·k.

```lean
def HasModularEnergy {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (Δit : ℝ → (H ≃ₗᵢ[ℂ] H)) (ψ : H) (k : ℝ) : Prop :=
  HasDerivAt (fun t : ℝ => ⟪ψ, Δit t ψ⟫_ℂ) (-(I * (k : ℂ))) 0
```

**def** `ORDEM016.Photon.Contract.HasBoostEnergy`

> a expectativa do gerador do boost B (V(s) = e^{isB}): d/ds ⟪ψ, V(s)ψ⟫|₀ = i·b.

```lean
def HasBoostEnergy {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (V : ℝ → (H ≃ₗᵢ[ℂ] H)) (ψ : H) (b : ℝ) : Prop :=
  HasDerivAt (fun s : ℝ => ⟪ψ, V s ψ⟫_ℂ) (I * (b : ℂ)) 0
```

**def** `ORDEM016.Photon.Contract.NoEigenOutsideVacuum`

> «Δit não tem autovetor fora da reta do vácuo» — a MESMA forma de `W5Final.Espectral.NoEigenOutsideVacuum`.

```lean
def NoEigenOutsideVacuum (W : TGLSpecificAQFTWitness) (D : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)) : Prop :=
  ∀ (v : W.H) (r : ℝ), (∀ t : ℝ, D t v = ChatgptAudit.modularPhase t r • v) → v ∈ (ℂ ∙ W.vac)
```

**structure** `ORDEM016.Photon.Contract.WedgeBoostRep`

> **WedgeBoostRep W** — representação unitária fortemente contínua do grupo de boosts, tipada pela
>     `boostMat` do kernel. As paredes `no_injective_isometric_boost_intertwiner` (ModularSignatureObstruction:102)
>     e `tower_modular_cannot_intertwine_nonzero_boost` (Order007Bridges:47) NÃO são contrariadas: V age em W.H
>     e U é multiplicativo; nenhuma aplicação LINEAR injetiva ℝ⁴ → W.H é entrelaçada.

```lean
structure WedgeBoostRep (W : TGLSpecificAQFTWitness) where
  V : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)
  V_zero : V 0 = LinearIsometryEquiv.refl ℂ W.H
  V_add : ∀ a b : ℝ, V (a + b) = (V b).trans (V a)
  V_continuous : ∀ ψ : W.H, Continuous (fun s : ℝ => V s ψ)
  V_vac : ∀ s : ℝ, V s W.vac = W.vac
  V_translations : ∀ (s : ℝ) (a : Fin 4 → ℝ),
    (V s).conjStarAlgEquiv (W.U a) = W.U (wedgeBoostMap s a)
  V_net : ∀ (s : ℝ) (O : Set (Fin 4 → ℝ)) (T : W.H →L[ℂ] W.H),
    T ∈ W.net O → (V s).conjStarAlgEquiv T ∈ W.net (wedgeBoostMap s '' O)
```

**structure** `ORDEM016.Photon.Contract.KillingNormalization`

> **KillingNormalization** [INPUT, EXTERNO ao par] — o relógio que fixa a ESCALA do campo de Killing: um
>     ponto de referência na cunha (o observador/detector cujo tempo próprio é o tempo físico). No espaço plano
>     nada no par (W, R) escolhe esse ponto (teorema `kappa_is_input`); κ é a aceleração própria dele. Para o
>     κ_H de um buraco negro, a normalização é a assintótica (ξ → ∂_t no infinito) — FORA deste tipo plano
>     [OPEN].

```lean
structure KillingNormalization where
  point : Fin 4 → ℝ
  point_in_wedge : point ∈ rightWedge
```

**structure** `ORDEM016.Photon.Contract.ContratoH2`

> **ContratoH2 W R N** (v3.1) — igual à v3 (fidelidade, espectro contínuo, BW como campo, KMS), com o
>     observador fiducial substituído pelo ÍNDICE N: `observer_unit` pede |ξ_κ| = 1 NO PONTO DE REFERÊNCIA de N,
>     logo κ = 1/ρ(N) (teorema `kappa_eq_inv_radius`) — fixo dado N, livre como função de (W, R).

```lean
structure ContratoH2 (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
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
  smooth_on : ∀ i j : Fin 4, ContDiffOn ℝ (⊤ : ℕ∞) (fun x => E x i j) rightWedge
  det_unit_on : ∀ x ∈ rightWedge, IsUnit (E x).det
  /-- (D) o jato: arrasto pelo diferencial da ação geométrica do boost. -/
  dragged : ∀ (s : ℝ) (x : Fin 4 → ℝ), x ∈ rightWedge →
    E (wedgeBoostMap s x) = boostMat s * E x
  /-- (E) a fiducial é a direção do tempo modular, positivamente. -/
  fiducial_is_modular : ∀ x ∈ rightWedge,
    ∃ c : ℝ, 0 < c ∧ (fun i => E x i 0) = c • killingField kappa x
```

**def** `ORDEM016.Photon.Contract.ContratoH2.unruhTemperature`

> a temperatura de Unruh em tempo de Killing: o NÚMERO κ/2π (que ela é a temperatura KMS do fluxo de
>     Killing é o teorema `unruh_is_kms`).

```lean
def unruhTemperature (C : ContratoH2 W R N) : ℝ := C.kappa / (2 * Real.pi)
```

**def** `ORDEM016.Photon.Contract.ContratoH2.killingFlow`

> o FLUXO DE KILLING do campo ξ_κ, em tempo de Killing τ: τ ↦ V(κτ).

```lean
def killingFlow (C : ContratoH2 W R N) (τ : ℝ) : W.H ≃ₗᵢ[ℂ] W.H := C.boost.V (C.kappa * τ)
```

**structure** `ORDEM016.Photon.Contract.StressTensorData`

> **StressTensorData W** [INPUT: índice do par, não do habitante de H3] — a expectativa
>     T(ψ)(x) = ⟨ψ, T_ab(x) ψ⟩ (componentes covariantes), nula no vácuo (ordenamento normal) e COVARIANTE por
>     translações na convenção do kernel (Ad U(a) net(O) = net(O + a) ⟹ U(a)* T(x) U(a) = T(x − a)).
>     ⚠ Não se tipa aqui a forma sesquilinear nem a covariância de Lorentz (não são necessárias às paredes
>     abaixo; são refinamento [OPEN]).

```lean
structure StressTensorData (W : TGLSpecificAQFTWitness) where
  T : W.H → (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  T_vac : ∀ x : Fin 4 → ℝ, T W.vac x = 0
  T_covariant : ∀ (a : Fin 4 → ℝ) (ψ : W.H) (x : Fin 4 → ℝ), T (W.U a ψ) x = T ψ (x - a)
```

**def** `ORDEM016.Photon.Contract.pairing`

> o pareamento T(u, v) = uᵀ T v.

```lean
def pairing (A : Matrix (Fin 4) (Fin 4) ℝ) (u v : Fin 4 → ℝ) : ℝ := dotProduct u (A.mulVec v)
```

**def** `ORDEM016.Photon.Contract.nullEnergy`

> a densidade de energia nula T_nn(ψ)(x) = nᵃ nᵇ T_ab.

```lean
def nullEnergy {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) (x : Fin 4 → ℝ) : ℝ :=
  pairing (T.T ψ x) nullDir nullDir
```

**def** `ORDEM016.Photon.Contract.screenEmbed`

> o ponto transversal (0, 0, y², y³).

```lean
def screenEmbed (y : Fin 2 → ℝ) : Fin 4 → ℝ := ![0, 0, y 0, y 1]
```

**def** `ORDEM016.Photon.Contract.nullPlaneCharge`

> a CARGA NULA BILATERAL de ψ no plano nulo do horizonte: ∫∫ λ T_nn(λn + y) dλ d²y (sobre λ ∈ ℝ).
>     [KNOWN: −log Δ = 2π × esta carga (CTT 2017); aqui é o lado direito do campo `modular_charge`.]

```lean
def nullPlaneCharge {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) : ℝ :=
  ∫ p : ℝ × (Fin 2 → ℝ), p.1 * nullEnergy T ψ (p.1 • nullDir + screenEmbed p.2)
```

**def** `ORDEM016.Photon.Contract.screenBlockV31`

> o bloco (2,3) de uma métrica: a métrica induzida na tela.

```lean
def screenBlockV31 (g : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![g 2 2, g 2 3; g 3 2, g 3 3]
```

**def** `ORDEM016.Photon.Contract.areaDensity`

> a DENSIDADE DE ÁREA LINEARIZADA da tela numa perturbação de métrica h (fundo de tela plana −1₂):
>     a(h)(x) = −(h₂₂ + h₃₃)/2.

```lean
def areaDensity (h : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) (x : Fin 4 → ℝ) : ℝ :=
  -(h x 2 2 + h x 3 3) / 2
```

**def** `ORDEM016.Photon.Contract.windowCharge`

> a CARGA UNILATERAL da janela [c, d] do gerador por x, acima do corte c:
>     ∫_c^d (λ − c)·T_nn(ψ)(x + λn) dλ (o campo de Killing do corte c é (λ − c)n).

```lean
def windowCharge {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) (x : Fin 4 → ℝ)
    (c d : ℝ) : ℝ :=
  ∫ l in c..d, (l - c) * nullEnergy T ψ (x + l • nullDir)
```

**def** `ORDEM016.Photon.Contract.windowEntropy`

> a entropia da janela: δS = 2π × a carga unilateral (a primeira lei do corte nulo [KNOWN: CTT 2017];
>     por construção, δS = δQ/T_U — Clausius como LEITURA).

```lean
def windowEntropy {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) (x : Fin 4 → ℝ)
    (c d : ℝ) : ℝ :=
  2 * Real.pi * windowCharge T ψ x c d
```

**def** `ORDEM016.Photon.Contract.windowHeat`

> o calor da janela com o Killing do corte normalizado por κ: δQ = κ × a carga unilateral.

```lean
def windowHeat {W : TGLSpecificAQFTWitness} (κ : ℝ) (T : StressTensorData W) (ψ : W.H)
    (x : Fin 4 → ℝ) (c d : ℝ) : ℝ :=
  κ * windowCharge T ψ x c d
```

**def** `ORDEM016.Photon.Contract.windowArea`

> a variação da densidade de área entre os cortes c e d do gerador por x.

```lean
def windowArea (h : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) (x : Fin 4 → ℝ) (c d : ℝ) : ℝ :=
  areaDensity h (x + d • nullDir) - areaDensity h (x + c • nullDir)
```

**structure** `ORDEM016.Photon.Contract.ContratoH3`

> **ContratoH3 W R N T** (v3.1) — o tipo que `qgPrice_H3_localHorizonEquilibrium_discharged` terá de habitar.
> 
>     O MESMO horizonte (o `H2`, com o MESMO κ, Δit, boost e n); G fixo; a matéria é o ÍNDICE T (não um campo);
>     a classe admissível é fechada por translações; o elo matéria ↔ fluxo modular é campo; a resposta é uma
>     perturbação de métrica dada por um PROPAGADOR fixo e covariante, no gauge do cone de luz; e a lei é LOCAL em todo gerador nulo de
>     direção n: dθ/dλ = −8πG·T_nn. Bekenstein–Hawking, Clausius e o 8πG são TEOREMAS de janela.

```lean
structure ContratoH3 (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) (T : StressTensorData W) where
  /-- o MESMO horizonte: o contrato H2 sobre o MESMO par (W, R) e a MESMA normalização N. -/
  H2 : ContratoH2 W R N
  /-- G [INPUT na rota de Jacobson: G = 1/(4ħη)]. -/
  G : ℝ
  G_pos : 0 < G
  /-- a classe admissível de estados (vetores unitários), fechada por translações. -/
  admissible : Set W.H
  admissible_unit : ∀ ψ ∈ admissible, ‖ψ‖ = 1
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

**def** `ORDEM016.Photon.Contract.ContratoH3.response`

> a resposta geométrica de ψ: h_ψ := 𝔉(T(ψ)) (definição; não é campo).

```lean
def response (C : ContratoH3 W R N T) (ψ : W.H) : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ :=
  C.propagator (T.T ψ)
```

**structure** `ORDEM016.Photon.Contract.ContratoImportH3`

> **ContratoImportH3 W R N T h2** (v3.1): o índice `h2` é o termo H2 do MESMO (W, R, N); a função produz, de
>     todo H2 no par, um H3 sobre o MESMO H2 e o MESMO tensor T.

```lean
structure ContratoImportH3 (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) (T : StressTensorData W) (h2 : ContratoH2 W R N) where
  produce : ContratoH2 W R N → ContratoH3 W R N T
  same_horizon : ∀ h : ContratoH2 W R N, (produce h).H2 = h
```

### `TGLExt.O16.PhotonMassiveTransport` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PhotonMassiveTransport.lean)

**def** `ORDEM016.Photon.Transport.liftW`

```lean
def liftW (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness) :
    ORDEM016.Photon.SpecificAQFT.TGLSpecificAQFTWitness where
  m := W.m
  H := W.H
  instNormed := W.instNormed
  instInner := W.instInner
  instComplete := W.instComplete
  net := W.net
  vac := W.vac
  U := W.U
  helicity := W.helicity
  peso_do_nome := W.peso_do_nome
  vac_norm := W.vac_norm
  isotony := W.isotony
  locality := W.locality
  U_zero := W.U_zero
  U_add := W.U_add
  U_star := W.U_star
  covariance := W.covariance
  vac_invariant := W.vac_invariant
  wedge_nonabelian := W.wedge_nonabelian
  vac_cyclic_wedge := W.vac_cyclic_wedge
  vac_separating_wedge := W.vac_separating_wedge
```

**def** `ORDEM016.Photon.Transport.liftD`

```lean
def liftD (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness) (d : TGL.ModularRealization.WedgeModularData W) : ORDEM016.Photon.ModularRealization.WedgeModularData (liftW W) where
  wedgeAlgebra := d.wedgeAlgebra
  wedgeAlgebra_eq := d.wedgeAlgebra_eq
  modularFlow := d.modularFlow
  modularFlow_zero := d.modularFlow_zero
  modularFlow_add := d.modularFlow_add
  modularConjugation := d.modularConjugation
  modularConjugation_involutive := d.modularConjugation_involutive
  modularConjugation_vac := d.modularConjugation_vac
```

**def** `ORDEM016.Photon.Transport.liftC`

```lean
def liftC (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness) (d : TGL.ModularRealization.WedgeModularData W) (c : TGL.ModularRealization.ContinuousCoreData W d) : ORDEM016.Photon.ModularRealization.ContinuousCoreData (liftW W) (liftD W d) where
  Core := c.Core
  instCoreRing := c.instCoreRing
  instCoreStarRing := c.instCoreStarRing
  instCoreAlgebra := c.instCoreAlgebra
  embedding := c.embedding
  embedding_injective := c.embedding_injective
  dualAction := c.dualAction
  dualAction_zero := c.dualAction_zero
  dualAction_add := c.dualAction_add
  canonicalTrace := c.canonicalTrace
  trace_zero := c.trace_zero
  trace_tracial := c.trace_tracial
  trace_star := c.trace_star
  trace_dual_scaling := c.trace_dual_scaling
```

**def** `ORDEM016.Photon.Transport.liftL`

```lean
def liftL (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness) (d : TGL.ModularRealization.WedgeModularData W) (c : TGL.ModularRealization.ContinuousCoreData W d) (l : TGL.ModularRealization.ThreeLocksCoreData W d c) : ORDEM016.Photon.ModularRealization.ThreeLocksCoreData (liftW W) (liftD W d) (liftC W d c) where …
```

**def** `ORDEM016.Photon.Transport.liftR`

```lean
def liftR (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness)
    (R : TGL.ModularRealization.TGLModularRealization W) :
    ORDEM016.Photon.ModularRealization.TGLModularRealization (liftW W) where
  infiniteHilbert := R.infiniteHilbert
  modular := liftD W R.modular
  core := liftC W R.modular R.core
  threeLocks := liftL W R.modular R.core R.threeLocks
```

**def** `ORDEM016.Photon.Transport.legacyW`

```lean
def legacyW := liftW TGLExt.theSpecificAQFTWitness
```

**def** `ORDEM016.Photon.Transport.legacyR`

```lean
def legacyR := liftR TGLExt.theSpecificAQFTWitness TGLV354.TraceCompletion.regularModularRealization
```

### `TGLExt.O16.PhotonModularRealization` · v375 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PhotonModularRealization.lean)

> # Realizacao modular por DADOS   [KERNEL/CONDITIONAL]   full_witness_constructed = false
>
> v24 -- ESVAZIAR A QUARENTENA SEM FABRICAR A TESTEMUNHA.
>
> A antiga `TGLWitnessModularObligations` (campos `: Prop`) foi SUBSTITUIDA por tres
> camadas de DADOS dependentes: cada obrigacao modular agora exige o OBJETO concreto
> e EQUACOES concretas sobre ele -- nenhum campo-rotulo `: Prop` resta. Regra:
>
>     permitido : h : PF * PF = PF          (proposicao concreta sobre dados)
>     proibido  : wedge_typeIII1 : Prop     (forma vazia, preenchivel com True)
>
> O que a mathlib ainda NAO enuncia (tipo III_1, Bisognano--Wichmann como conteudo
> geometrico do fluxo, teoria de afiliacao ilimitada, split modular agindo no core)
> NAO virou campo `: Prop`: vive no LEDGER EXTERNO do um.py
> (`external_known_theorems`, status KNOWN_EXTERNAL_NOT_KERNEL_FORMALIZED) e so'
> migra para ca' quando ganhar enunciado concreto. Codificacoes minimas honestas
> usadas aqui: fluxo modular como grupo a um parametro de `StarAlgEquiv`; conjugacao
> modular como antiunitario involutivo `H ≃ₛₗᵢ[starRingEnd ℂ] H`; afiliacao de
> `H_3L` via TRANSFORMADA LIMITADA `H3Lt` com o lock de nucleo `PF * H3Lt = 0` e a
> maximalidade de `PF` entre os projetores que anulam `H3Lt`; escala dual do traco
> de Takesaki como equacao `trace (dualAction s x) = e^{-s} * trace x`.
>
> ALVO NOMEADO (TGL_FORM_EQUALS_CONTENT_WITNESS_THEOREM):
>     def canonicalFullTGLWitness : FullTGLWitness := ...   -- TERMO (nao construido)
>     theorem fullTGLWitness_exists : Nonempty FullTGLWitness := ⟨canonicalFullTGLWitness⟩
> A existencia e' COROLARIO do objeto construido, nunca substituta dele. E' proibido
> provar `Nonempty` por qualquer via que nao seja ⟨termo construido⟩.
>
>   -- No inhabitant of FullTGLWitness (nor of any layer) is constructed in v24.

**abbrev** `ORDEM016.Photon.ModularRealization.Antiunitary`

> Antiunitario concreto: equivalencia isometrica conjugado-linear de `H`.

```lean
abbrev Antiunitary (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] :=
  H ≃ₛₗᵢ[starRingEnd ℂ] H
```

**structure** `ORDEM016.Photon.ModularRealization.WedgeModularData`

> Camada 1A -- DADOS do fluxo modular da cunha: a algebra da cunha (igual, por
>     equacao, a `W.net rightWedge`), um grupo a um parametro de automorfismos-*, e
>     a conjugacao modular antiunitaria involutiva fixando o vacuo.
>     O CONTEUDO geometrico de Bisognano--Wichmann (fluxo = boosts) NAO e' enunciavel
>     hoje e permanece no ledger externo [OPEN].

```lean
structure WedgeModularData (W : TGLSpecificAQFTWitness) where
  wedgeAlgebra : VonNeumannAlgebra W.H
  wedgeAlgebra_eq : wedgeAlgebra = W.net rightWedge
  modularFlow : ℝ → (wedgeAlgebra.toStarSubalgebra ≃⋆ₐ[ℂ] wedgeAlgebra.toStarSubalgebra)
  modularFlow_zero : modularFlow 0 = StarAlgEquiv.refl
  modularFlow_add : ∀ s t : ℝ, modularFlow (s + t) = (modularFlow s).trans (modularFlow t)
  modularConjugation : Antiunitary W.H
  modularConjugation_involutive : ∀ ξ : W.H, modularConjugation (modularConjugation ξ) = ξ
  modularConjugation_vac : modularConjugation W.vac = W.vac
```

**structure** `ORDEM016.Photon.ModularRealization.ContinuousCoreData`

> Camada 1B -- DADOS do core continuo (Takesaki): o tipo `Core` com estrutura
>     algebrico-estelar concreta, a inclusao *-algebrica injetiva da algebra da
>     cunha, a acao dual a um parametro, e o traco canonico em `ℝ≥0∞` com traco de
>     zero nulo, tracialidade, invariancia por estrela e a ESCALA DUAL de Takesaki
>     `trace (θ_s x) = e^{-s}·trace x`. A existencia do core significa que ESTES
>     dados foram fornecidos -- nao um rotulo `: Prop`.

```lean
structure ContinuousCoreData (W : TGLSpecificAQFTWitness) (D : WedgeModularData W) where
  Core : Type
  [instCoreRing : Ring Core]
  [instCoreStarRing : StarRing Core]
  [instCoreAlgebra : Algebra ℂ Core]
  embedding : D.wedgeAlgebra.toStarSubalgebra →⋆ₐ[ℂ] Core
  embedding_injective : Function.Injective embedding
  dualAction : ℝ → (Core ≃⋆ₐ[ℂ] Core)
  dualAction_zero : dualAction 0 = StarAlgEquiv.refl
  dualAction_add : ∀ s t : ℝ, dualAction (s + t) = (dualAction s).trans (dualAction t)
  canonicalTrace : Core → ENNReal
  trace_zero : canonicalTrace 0 = 0
  trace_tracial : ∀ x y : Core, canonicalTrace (x * y) = canonicalTrace (y * x)
  trace_star : ∀ x : Core, canonicalTrace (star x) = canonicalTrace x
  trace_dual_scaling : ∀ (s : ℝ) (x : Core),
    canonicalTrace ((dualAction s) x) = ENNReal.ofReal (Real.exp (-s)) * canonicalTrace x
```

**structure** `ORDEM016.Photon.ModularRealization.ThreeLocksCoreData`

> Camada 1C -- DADOS dos Three Locks no core: a transformada limitada `H3Lt` de
>     `H_3L` (codificacao concreta minima da afiliacao: o operador ilimitado nao e'
>     elemento do anel; sua transformada limitada e'), o projetor `P_F` com o lock
>     de nucleo `PF * H3Lt = 0` e MAXIMALIDADE entre os projetores que anulam
>     `H3Lt` (= projecao espectral do zero, na forma enunciavel), traco positivo e
>     finito, e o split em duas faces ortogonais de traco igual. Covariancia de
>     Poincare e split pela conjugacao modular AGINDO NO CORE permanecem no ledger
>     externo [OPEN] (nao-enunciaveis sem representar o core em um Hilbert).
>     NO-GO (kernel-checked abaixo): `P_F` NAO pode ser exigido invariante pela
>     acao dual -- a escala de Takesaki forcaria `Tr(P_F) ∈ {0,∞}`; tal campo
>     tornaria este tipo VAZIO por definicao (0_abs fabricado por especificacao).

```lean
structure ThreeLocksCoreData (W : TGLSpecificAQFTWitness) (D : WedgeModularData W)
    (C : ContinuousCoreData W D) where
  H3Lt : C.Core
  H3Lt_selfAdjoint : star H3Lt = H3Lt
  PF : C.Core
  PF_selfAdjoint : star PF = PF
  PF_idempotent : PF * PF = PF
  PF_locks : PF * H3Lt = 0
  PF_maximal : ∀ q : C.Core, star q = q → q * q = q → q * H3Lt = 0 → q * PF = q
  PF_nonzero : PF ≠ 0
  PF_trace_pos : 0 < C.canonicalTrace PF
  PF_trace_finite : C.canonicalTrace PF < ⊤
  Pplus : C.Core
  Pminus : C.Core
  Pplus_selfAdjoint : star Pplus = Pplus
  Pplus_idempotent : Pplus * Pplus = Pplus
  Pminus_selfAdjoint : star Pminus = Pminus
  Pminus_idempotent : Pminus * Pminus = Pminus
  split : Pplus + Pminus = PF
  orthogonal : Pplus * Pminus = 0
  trace_split_additive : C.canonicalTrace PF = C.canonicalTrace Pplus + C.canonicalTrace Pminus
  equal_face_trace : C.canonicalTrace Pplus = C.canonicalTrace Pminus
```

**structure** `ORDEM016.Photon.ModularRealization.TGLModularRealization`

> A realizacao modular COMPLETA de uma testemunha-base rigida: Hilbert de
>     dimensao infinita (condicao NECESSARIA, nao suficiente, para tipo III_1) +
>     as tres camadas de dados.

```lean
structure TGLModularRealization (W : TGLSpecificAQFTWitness) where
  infiniteHilbert : ¬ FiniteDimensional ℂ W.H
  modular : WedgeModularData W
  core : ContinuousCoreData W modular
  threeLocks : ThreeLocksCoreData W modular core
```

**abbrev** `ORDEM016.Photon.ModularRealization.FullTGLWitness`

> A TESTEMUNHA FINAL: o par dependente (conteudo, prova de que realiza a forma).
>     `1_inscrito` = um TERMO `canonicalFullTGLWitness : FullTGLWitness`
>     (NAO construido em v24); `Nonempty` sera' apenas o corolario `⟨termo⟩`.

```lean
abbrev FullTGLWitness := Σ W : TGLSpecificAQFTWitness, TGLModularRealization W
```

**def** `ORDEM016.Photon.ModularRealization.cornerOf`

> O canto continuo abstrato PRODUZIDO pela realizacao modular: a implicacao
>     condicional do v22 deixa de ter hipotese muda -- e' composicao real de dados.

```lean
noncomputable def cornerOf {W : TGLSpecificAQFTWitness} (R : TGLModularRealization W) :
    ContinuousCornerWitness where …
```

**theorem** `ORDEM016.Photon.ModularRealization.dualInvariant_PF_no_go` (proof elided · prova elidida)

> [KERNEL] NO-GO da invariancia dual: se `P_F` fosse invariante pela acao dual
>     (ja' em `s = 1`), a escala de Takesaki `Tr(θ_s x) = e^{-s}·Tr(x)` daria
>     `Tr(P_F) = e^{-1}·Tr(P_F)` com `0 < Tr(P_F) < ∞` -- absurdo. Por isso
>     `PF_dual_invariant` NAO e' campo de `ThreeLocksCoreData`: o campo tornaria o
>     tipo vazio por definicao (a especificacao fabricaria `0_abs`). Detectado pelo
>     codificador ao redigir a pergunta ao especialista; agora e' teorema.

```lean
theorem dualInvariant_PF_no_go {W : TGLSpecificAQFTWitness} {D : WedgeModularData W}
    (C : ContinuousCoreData W D) (T : ThreeLocksCoreData W D C)
    (hinv : (C.dualAction 1) T.PF = T.PF) : False := …
```

**theorem** `ORDEM016.Photon.ModularRealization.fullWitness_not_finiteDimensional` (proof elided · prova elidida)

> [KERNEL] Testemunha completa de dimensao finita e' IMPOSSIVEL (por tipo):
>     a camada exige `¬ FiniteDimensional`. Condicao necessaria para III_1 --
>     NAO e' uma prova de III_1.

```lean
theorem fullWitness_not_finiteDimensional (X : FullTGLWitness) :
    ¬ FiniteDimensional ℂ X.1.H := …
```

**theorem** `ORDEM016.Photon.ModularRealization.fullWitness_core_nonempty` (proof elided · prova elidida)

> [KERNEL] O core de qualquer testemunha completa tem um termo canonico
>     concreto: a unidade do anel (sem choice).

```lean
theorem fullWitness_core_nonempty (X : FullTGLWitness) : Nonempty X.2.core.Core := …
```

**theorem** `ORDEM016.Photon.ModularRealization.fullWitness_PF_nonzero_finite` (proof elided · prova elidida)

> [KERNEL/CONDITIONAL ON FullTGLWitness] `P_F` e' nao-nulo, de traco positivo e
>     finito -- lido dos DADOS, nao de rotulos.

```lean
theorem fullWitness_PF_nonzero_finite (X : FullTGLWitness) :
    X.2.threeLocks.PF ≠ 0 ∧
      0 < X.2.core.canonicalTrace X.2.threeLocks.PF ∧
      X.2.core.canonicalTrace X.2.threeLocks.PF < ⊤ := …
```

**theorem** `ORDEM016.Photon.SpecificAQFT.continuousCorner_of_witness` (proof elided · prova elidida)

> Teorema CONDICIONAL (nome preservado desde v22; conteudo AGORA composicional):
>     toda realizacao modular de uma testemunha-base rigida produz o canto continuo
>     com traco normalizado `1`. Sem hipotese muda: o canto e' `cornerOf R`.

```lean
theorem continuousCorner_of_witness {W : TGLSpecificAQFTWitness}
    (R : TGLModularRealization W) :
    (cornerOf R).normalizedTrace (cornerOf R).P = 1 := …
```

**theorem** `ORDEM016.Photon.SpecificAQFT.threeLocksCorner_of_witness` (proof elided · prova elidida)

> Teorema CONDICIONAL: as duas faces conjugadas do canto produzido tem traco
>     normalizado `1/2` (a Meia-Nat tracial da realizacao).

```lean
theorem threeLocksCorner_of_witness {W : TGLSpecificAQFTWitness}
    (R : TGLModularRealization W) :
    (cornerOf R).normalizedTrace (cornerOf R).Pplus = 1 / 2 ∧
      (cornerOf R).normalizedTrace (cornerOf R).Pminus = 1 / 2 := …
```

### `TGLExt.O16.PhotonScreenCharacters_v3` · v375 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PhotonScreenCharacters_v3.lean)

**theorem** `ORDEM016.D1prime.pairing_sub_left` (proof elided · prova elidida)

```lean
theorem pairing_sub_left (a b c : Fin 4 → ℝ) :
    orbitPairing (a-b) c = orbitPairing a c-orbitPairing b c := …
```

**theorem** `ORDEM016.D1prime.pairing_smul_left` (proof elided · prova elidida)

```lean
theorem pairing_smul_left (a b : Fin 4 → ℝ) (r : ℝ) :
    orbitPairing (r • a) b = r*orbitPairing a b := …
```

**theorem** `ORDEM016.D1prime.transverse_pairing` (proof elided · prova elidida)

> The induced positive metric on the transverse quotient, in the existing chart.

```lean
theorem transverse_pairing (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (v w : Fin 4 → ℝ)
    (hv : orbitPairing v (shellMomentum 0 (rapidityChart 0 y))=0)
    (hw : orbitPairing w (shellMomentum 0 (rapidityChart 0 y))=0) :
    orbitPairing v w = -(orbitPairing v (screenOne y)*orbitPairing w (screenOne y))
      -orbitPairing v (screenTwo y)*orbitPairing w (screenTwo y) := …
```

**theorem** `ORDEM016.D1prime.screen_metric` (proof elided · prova elidida)

```lean
theorem screen_metric (x : MomentumCoordinates) (hx : x.1 ≠ 0) (i j : Fin 2) :
    orbitPairing (screen x i) (screen x j) = -(if i=j then 1 else 0) := …
```

**theorem** `ORDEM016.D1prime.screen_columns_orthonormal` (proof elided · prova elidida)

> Metric preservation yields O(2); orientation is deliberately not assumed here.

```lean
theorem screen_columns_orthonormal
    (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (gp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (gm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b) (i j : Fin 2) :
    screenCoefficient g x y 0 i*screenCoefficient g x y 0 j+
      screenCoefficient g x y 1 i*screenCoefficient g x y 1 j = if i=j then 1 else 0 := …
```

**theorem** `ORDEM016.D1prime.oriented_two_frame` (proof elided · prova elidida)

> Determinant +1 is the exact additional orientation obligation.

```lean
theorem oriented_two_frame (a b c d : ℝ)
    (h0 : a*a+c*c=1) (h1 : b*b+d*d=1) (hd : a*d-b*c=1) :
    d=a ∧ c = -b ∧ a*a+b*b=1 := …
```

**def** `ORDEM016.D1prime.photonPhase`

```lean
def photonPhase (a b : ℝ) : ℂ := (a : ℂ)+(b : ℂ)*Complex.I
```

**theorem** `ORDEM016.D1prime.photon_phase_unit` (proof elided · prova elidida)

```lean
theorem photon_phase_unit (a b : ℝ) (h : a*a+b*b=1) :
    Complex.normSq (photonPhase a b)=1 := …
```

**theorem** `ORDEM016.D1prime.photon_phase_composes` (proof elided · prova elidida)

```lean
theorem photon_phase_composes (a b c d : ℝ) :
    photonPhase (a*c-b*d) (a*d+b*c)=photonPhase a b*photonPhase c d := …
```

**theorem** `ORDEM016.D1prime.conjugation_reverses_character` (proof elided · prova elidida)

```lean
theorem conjugation_reverses_character (a b : ℝ) :
    star (photonPhase a b)=photonPhase a (-b) := …
```

**theorem** `ORDEM016.D1prime.conjugation_exchanges_wave_sections` (proof elided · prova elidida)

> Conjugation exchanges the two existing circular polarizations, on wavefunctions.
> No PCT implementation on a photon net is inferred from this pointwise identity.

```lean
theorem conjugation_exchanges_wave_sections (f : MomentumCoordinates → ℂ) :
    (fun y i => star (f y * circularScreen 1 y i)) =
      fun y i => star (f y)*circularScreen (-1) y i := …
```

