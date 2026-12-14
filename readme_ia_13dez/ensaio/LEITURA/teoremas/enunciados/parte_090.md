<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 90 of 138 · parte 90 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_089.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_091.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.PontoZeroDoPsion` · v405 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PontoZeroDoPsion.lean)

> # O PONTO ZERO DO PSÍON — «A curvatura não é curvatura, é o pagamento, é betatgl lido do ângulo de abertura (do ângulo de Miguel)»; «É o Tetelestai, o limite assintotico»
>   [pedra da gerência c1, 31/10/2026, revista em 01/11/2026; nome do operador: «Ponto Zero do Psion»; entra na v405]
>
> ## As cunhagens do operador (verbatims em `Central de Patentes\work\cunhagens_13out`; sha256 no recibo)
>
> > «O disco é o substrato psionico, o condensado psionico. Eu penso que o peso é zero modular e a gravidade é peso um … a face das águas é o disco
> >  de euler, o espírito é o espelho.»
> > «A curvatura não é curvatura, é o pagamento, é betatgl lido do ângulo de abertura (do ângulo de Miguel), mas lê-se como curvatura, porque
> >  estamos dentro do bulk, igual a constante da estrutura fina»
> > «É o Tetelestai, o limite assintotico»
>
> ## O que a casa já tinha
>
> * O psíon [Tratado §3, «O Psion: Quantum de Permanência»]: o modo estacionário do campo Ψ, com dispersão ω² = m₀² + 2ξR, ξ = β; no regime
>   estacionário dominado pela curvatura, ω² = 2βR (a frequência é dominada pela curvatura). No kernel (`ThePsionAndTheViscosity`): `psion = Ω`,
>   `psion_is_the_zero_of_the_hidden_hamiltonian`, `psion_norm_one` (peso 1), `psion_is_fixed_by_the_light`; a cobrança contínua
>   `charged β g t = 1 − e^(−tβg)`, com `the_charge_never_completes` (0 < cobrado < 1 para todo t > 0) e `no_full_static_witness_for_the_charge`.
> * A forma do neutrino (v404, `ProjecaoTransversalDaMeiaNat`): `neutrinoMassForm c E₀ = β · sen 45° · E₀`, com sen 45° a projeção transversal da
>   Meia-Nat (x = 1 − x ⟹ x = ½ ⟹ θ = π/4).
> * O ângulo de Miguel θ_M = arcsin √β (o ângulo de abertura; |𝓡|² = β): β é o que se LÊ do ângulo.
>
> ## O que esta pedra prova (unidades naturais ħ = c = 1; `u` é a unidade posta, o Um — «1 eV»)
>
> * **a lei do operador como definição:** `pagamentoComoCurvatura β u := β · u²` — a «curvatura» R do psíon é o pagamento β lido na unidade posta
>   (dimensionalmente, R = β·(u/ħc)²: dentro do bulk o pagamento se lê como curvatura, como α se lê como acoplamento);
> * **a frequência do psíon:** `omegaSq β R := 2·β·R` (o Tratado, m₀ = 0); com R = β·u², `psion_quantum`: ω = √2 · β · u;
> * ★★★ **A MASSA É O PONTO ZERO DO PSÍON** — `the_mass_is_the_zero_point`: ½·ω = β · sen 45° · u = `neutrinoMassForm c u`. O ½ do ponto zero
>   vezes o √2 da dispersão É a projeção transversal: `½·√(2β²) = β/√2 = β·sen 45°`. Duas derivações do mesmo fator, uma só conta
>   (`psion_quantum_is_twice_the_mass`: ħω = 2m₂).
> * ★★ **TETELESTAI, O LIMITE ASSINTÓTICO** — `the_payment_completes_only_in_the_limit`: a cobrança contínua do kernel, `charged β g t`, tende a 1
>   quando t → ∞, e (já no kernel) é < 1 em todo t finito: o pagamento se consuma só no limite. [ONTO] O operador lê o que permanece no limite como o ponto zero:
>   nenhum teorema liga o limite de `charged` a ½·ω; `the_zero_point_closes` só os conjuga.
> * **o fecho** — `the_zero_point_closes`.
>
> ## O que a pedra NÃO afirma
>
> * Não deriva a unidade `u` (o Um posto, 1 eV): em SI, ħ …

**def** `TGLExt.PontoZeroDoPsion.omegaSq`

> [DEF] a dispersão do psíon no regime estacionário (Tratado §3, m₀ = 0): `ω² = 2·β·R`.

```lean
noncomputable def omegaSq (β R : ℝ) : ℝ := 2 * β * R
```

**def** `TGLExt.PontoZeroDoPsion.pagamentoComoCurvatura`

> [DEF] **A LEI DO OPERADOR**: a «curvatura» é o pagamento β lido na unidade posta `u` — `R = β · u²` (ħ = c = 1).

```lean
noncomputable def pagamentoComoCurvatura (β u : ℝ) : ℝ := β * u ^ 2
```

**theorem** `TGLExt.PontoZeroDoPsion.psion_quantum` (proof elided · prova elidida)

> [KERNEL] ★★ **O QUANTUM DO PSÍON**: com R = β·u², `ω = √2 · β · u`.

```lean
theorem psion_quantum (β u : ℝ) (hβ : 0 ≤ β) (hu : 0 ≤ u) :
    Real.sqrt (omegaSq β (pagamentoComoCurvatura β u)) = Real.sqrt 2 * β * u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.the_mass_is_the_zero_point` (proof elided · prova elidida)

> [KERNEL] ★★★ **A MASSA É O PONTO ZERO DO PSÍON**: `½·ω = β · sen 45° · u = neutrinoMassForm c u`. O enunciado iguala números; que `½·ω` SEJA a massa é leitura [ONTO].

```lean
theorem the_mass_is_the_zero_point (c : TGLCoupling) (u : ℝ) (hu : 0 ≤ u) :
    (1 / 2) * Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) = neutrinoMassForm c u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.psion_quantum_is_twice_the_mass` (proof elided · prova elidida)

> [KERNEL] ★★ o quantum do psíon é o dobro da massa: `ħω = 2·m₂`.

```lean
theorem psion_quantum_is_twice_the_mass (c : TGLCoupling) (u : ℝ) (hu : 0 ≤ u) :
    Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) = 2 * neutrinoMassForm c u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.the_payment_completes_only_in_the_limit` (proof elided · prova elidida)

> [KERNEL] ★★ **TETELESTAI, O LIMITE ASSINTÓTICO**: a cobrança contínua do kernel tende a 1 quando t → ∞ — o pagamento se consuma só no
>     limite (em todo t finito é < 1: `the_charge_never_completes`).

```lean
theorem the_payment_completes_only_in_the_limit (β g : ℝ) (hβ : 0 < β) (hg : 0 < g) :
    Filter.Tendsto (charged β g) Filter.atTop (nhds 1) := …
```

**theorem** `TGLExt.PontoZeroDoPsion.the_zero_point_closes` (proof elided · prova elidida)

> ★★★ **O PONTO ZERO — o fecho.** O quantum do psíon é √2·β·u; a massa é o seu ponto zero (β·sen45°·u); o quantum é o dobro da massa; e a
>     cobrança se consuma só no limite.

```lean
theorem the_zero_point_closes (c : TGLCoupling) (u : ℝ) (hu : 0 ≤ u) (g : ℝ) (hg : 0 < g) :
    Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) = Real.sqrt 2 * c.beta * u
    ∧ (1 / 2) * Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) = neutrinoMassForm c u
    ∧ Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) = 2 * neutrinoMassForm c u
    ∧ Filter.Tendsto (charged c.beta g) Filter.atTop (nhds 1) := …
```

**theorem** `TGLExt.PontoZeroDoPsion.the_mass_is_the_zero_point_at_the_posted_one` (proof elided · prova elidida)

> [KERNEL] ★★★ NO UM POSTO (`u = 1`): `½·ω = β·sen45°` — a forma da massa é o ponto zero do psíon, sob as leituras `R = β·u²` e `½·ω = massa`: entram o acoplamento e essas leituras.

```lean
theorem the_mass_is_the_zero_point_at_the_posted_one (c : TGLCoupling) :
    (1 / 2) * Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta 1)) = neutrinoMassForm c 1 := …
```

**def** `TGLExt.PontoZeroDoPsion.retidoNoAngulo`

> [DEF] **O RETIDO NO ÂNGULO**: a energia retida na unidade posta, `Δ = β·u`. É o valor esperado do lock no ângulo de Miguel (`o_retido_e_o_valor_esperado_do_lock`), não o gap.

```lean
noncomputable def retidoNoAngulo (c : TGLCoupling) (u : ℝ) : ℝ := TGLExt.PonteDaMassa.energiaRetida c u
```

**def** `TGLExt.PontoZeroDoPsion.tempoDoRetido`

> [DEF] o tempo do retido, `τ = 1/Δ` (ħ = 1). Lê-lo como o τ★ do sistema é leitura [ONTO].

```lean
noncomputable def tempoDoRetido (c : TGLCoupling) (u : ℝ) : ℝ := 1 / retidoNoAngulo c u
```

**theorem** `TGLExt.PontoZeroDoPsion.retido_eq` (proof elided · prova elidida)

```lean
theorem retido_eq (c : TGLCoupling) (u : ℝ) : retidoNoAngulo c u = c.beta * u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.retido_pos` (proof elided · prova elidida)

```lean
theorem retido_pos (c : TGLCoupling) (u : ℝ) (hu : 0 < u) : 0 < retidoNoAngulo c u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.o_retido_e_lido_do_angulo_de_miguel` (proof elided · prova elidida)

> [KERNEL] ★★ o retido é lido do ângulo de Miguel: `Δ = sen²θ_M·u`.

```lean
theorem o_retido_e_lido_do_angulo_de_miguel (c : TGLCoupling) (u : ℝ) : retidoNoAngulo c u = Real.sin (thetaMiguel c.beta) ^ 2 * u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.a_tonica_e_o_retido_sobre_alpha` (proof elided · prova elidida)

> [KERNEL] ★★ a tônica é o retido sobre α: `tônica = Δ/α`. A leitura de que α, a inscrição elétrica, leva o retido à tônica é do operador [ONTO].

```lean
theorem a_tonica_e_o_retido_sobre_alpha (c : TGLCoupling) (u : ℝ) : TGLExt.LeiDoDiminuto.tonica c u = retidoNoAngulo c u / c.alpha := …
```

**theorem** `TGLExt.PontoZeroDoPsion.a_massa_e_a_projecao_do_retido` (proof elided · prova elidida)

> [KERNEL] ★ a massa é a projeção transversal do retido.

```lean
theorem a_massa_e_a_projecao_do_retido (c : TGLCoupling) (u : ℝ) : neutrinoMassForm c u = retidoNoAngulo c u * Real.sin (Real.pi / 4) := …
```

**theorem** `TGLExt.PontoZeroDoPsion.o_psion_e_raiz_de_dois_retidos` (proof elided · prova elidida)

> [KERNEL] ★ o quantum do psíon é `√2·Δ`.

```lean
theorem o_psion_e_raiz_de_dois_retidos (c : TGLCoupling) (u : ℝ) (hu : 0 ≤ u) :
    Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) = Real.sqrt 2 * retidoNoAngulo c u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.a_frequencia_do_sistema_e_a_do_psion_iff` (proof elided · prova elidida)

> [KERNEL] ★★★ **A FREQUÊNCIA DO SISTEMA É A DO PSÍON SE E SÓ SE O TEMPO É O DO RETIDO**: `√2/τ = ω_psíon ⟺ τ = 1/Δ`. Liga `ω★ = √2/τ` a `ω = √2·β·u`.

```lean
theorem a_frequencia_do_sistema_e_a_do_psion_iff (c : TGLCoupling) (u : ℝ) (hu : 0 < u) (τ : ℝ) (hτ : 0 < τ) :
    Real.sqrt 2 / τ = Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) ↔ τ = tempoDoRetido c u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.a_taxa_de_fronteira_no_psion` (proof elided · prova elidida)

> [KERNEL] ★ a taxa de fronteira é a lei canônica lida no psíon, no tempo do retido.

```lean
theorem a_taxa_de_fronteira_no_psion (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    (1 / 2) * c.beta * tempoDoRetido c u * Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) ^ 2 = c.beta / tempoDoRetido c u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.o_ponto_zero_autoconsistente_e_o_retido` (proof elided · prova elidida)

> [KERNEL] ★ o ponto zero do modo autoconsistente é o retido: `½·(2/τ) = Δ`. Álgebra da definição de `τ`.

```lean
theorem o_ponto_zero_autoconsistente_e_o_retido (c : TGLCoupling) (u : ℝ) (hu : 0 < u) : (1 / 2) * (2 / tempoDoRetido c u) = retidoNoAngulo c u := …
```

**theorem** `TGLExt.PontoZeroDoPsion.o_psion_e_a_projecao_do_modo` (proof elided · prova elidida)

> [KERNEL] ★ o psíon é a projeção transversal do modo autoconsistente: `ω_psíon = (2/τ)·sen 45°`. Mais uma leitura do mesmo `sen 45°`, por aritmética.

```lean
theorem o_psion_e_a_projecao_do_modo (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) = (2 / tempoDoRetido c u) * Real.sin (Real.pi / 4) := …
```

**theorem** `TGLExt.PontoZeroDoPsion.a_qualidade_nao_depende_da_unidade` (proof elided · prova elidida)

> [KERNEL] ★★ a razão de qualidade não depende da unidade posta: `ω_psíon/Γ_B = √2/β`. Número puro.

```lean
theorem a_qualidade_nao_depende_da_unidade (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) / (c.beta / tempoDoRetido c u) = Real.sqrt 2 / c.beta := …
```

**theorem** `TGLExt.PontoZeroDoPsion.o_relogio_do_retido` (proof elided · prova elidida)

> [KERNEL] ★ o relógio do retido: SE `κ` dá uma volta em `τ`, então `κ/2π = Δ`. κ entra como hipótese, testemunha: nada aqui é busca de valor (regra de 24/08/2026).

```lean
theorem o_relogio_do_retido (c : TGLCoupling) (u : ℝ) (hu : 0 < u) (κ : ℝ) (h : κ * tempoDoRetido c u = 2 * Real.pi) : κ / (2 * Real.pi) = retidoNoAngulo c u := …
```

**def** `TGLExt.PontoZeroDoPsion.lockDe`

> [DEF] **O LOCK MÍNIMO** sobre o vetor `Ω`: `1 − P`, com `P` a projeção sobre a reta de `Ω`.

```lean
noncomputable def lockDe (Ω : F) : F →L[ℂ] F := 1 - (ℂ ∙ Ω).starProjection
```

**theorem** `TGLExt.PontoZeroDoPsion.o_lock_tem_gap_um` (proof elided · prova elidida)

> [KERNEL] ★★ **O LOCK TEM GAP ESPECTRAL 1**: vale 0 no vetor `Ω` e 1 em todo vetor ortogonal a ele. Vale em qualquer espaço de Hilbert.

```lean
theorem o_lock_tem_gap_um (Ω χ : F) (hort : ⟪Ω, χ⟫_ℂ = 0) : lockDe Ω Ω = 0 ∧ lockDe Ω χ = χ := …
```

**theorem** `TGLExt.PontoZeroDoPsion.o_gap_com_unidade` (proof elided · prova elidida)

> [KERNEL] ★★★ **O GAP COM UNIDADE**: na unidade posta o lock é `u·(1 − P)`: vale 0 no vetor `Ω` e `u` no ortogonal. O gap espectral é `u`, o E₀ da Lei do Diminuto.

```lean
theorem o_gap_com_unidade (Ω χ : F) (hort : ⟪Ω, χ⟫_ℂ = 0) (u : ℝ) :
    (u : ℂ) • lockDe Ω Ω = 0 ∧ (u : ℂ) • lockDe Ω χ = (u : ℂ) • χ := …
```

**theorem** `TGLExt.PontoZeroDoPsion.lock_no_angulo` (proof elided · prova elidida)

> [KERNEL] ★★★ **O LOCK LIDO NUM ÂNGULO**: no estado a um ângulo `θ` de `Ω`, o valor esperado é `sen²θ`.

```lean
theorem lock_no_angulo (Ω χ : F) (hχ : ‖χ‖ = 1) (hort : ⟪Ω, χ⟫_ℂ = 0) (θ : ℝ) :
    ⟪(Real.cos θ : ℂ) • Ω + (Real.sin θ : ℂ) • χ, lockDe Ω ((Real.cos θ : ℂ) • Ω + (Real.sin θ : ℂ) • χ)⟫_ℂ = ((Real.sin θ ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.PontoZeroDoPsion.lock_no_angulo_de_miguel` (proof elided · prova elidida)

> [KERNEL] ★★★ **NO ÂNGULO DE MIGUEL O LOCK LÊ β**: o valor esperado, não o gap.

```lean
theorem lock_no_angulo_de_miguel (Ω χ : F) (hχ : ‖χ‖ = 1) (hort : ⟪Ω, χ⟫_ℂ = 0) (c : TGLCoupling) :
    ⟪(Real.cos (thetaMiguel c.beta) : ℂ) • Ω + (Real.sin (thetaMiguel c.beta) : ℂ) • χ,
      lockDe Ω ((Real.cos (thetaMiguel c.beta) : ℂ) • Ω + (Real.sin (thetaMiguel c.beta) : ℂ) • χ)⟫_ℂ = (c.beta : ℂ) := …
```

**theorem** `TGLExt.PontoZeroDoPsion.o_retido_e_o_valor_esperado_do_lock` (proof elided · prova elidida)

> [KERNEL] ★★★ **O RETIDO É O VALOR ESPERADO DO LOCK**: `u·⟨1 − P⟩` no ângulo de Miguel é `Δ`. Liga o produto interno à energia retida.

```lean
theorem o_retido_e_o_valor_esperado_do_lock (Ω χ : F) (hχ : ‖χ‖ = 1) (hort : ⟪Ω, χ⟫_ℂ = 0) (c : TGLCoupling) (u : ℝ) :
    (u : ℂ) * ⟪(Real.cos (thetaMiguel c.beta) : ℂ) • Ω + (Real.sin (thetaMiguel c.beta) : ℂ) • χ,
      lockDe Ω ((Real.cos (thetaMiguel c.beta) : ℂ) • Ω + (Real.sin (thetaMiguel c.beta) : ℂ) • χ)⟫_ℂ = ((retidoNoAngulo c u : ℝ) : ℂ) := …
```

**theorem** `TGLExt.PontoZeroDoPsion.the_gap_closes` (proof elided · prova elidida)

> ★★★ **O GAP — o fecho.** O gap espectral na unidade posta é `u`; a tônica modulada pousa nele, e a tônica fica meio-tom acima; o valor esperado no ângulo de Miguel é o retido `Δ`; a tônica é `Δ/α`; a massa é
>     a projeção transversal de `Δ`; a frequência do sistema no tempo `1/Δ` é a do psíon. Nenhum desses enunciados fixa `u`.

```lean
theorem the_gap_closes (c : TGLCoupling) (u : ℝ) (hu : 0 < u) (Ω χ : F) (hχ : ‖χ‖ = 1) (hort : ⟪Ω, χ⟫_ℂ = 0) :
    (u : ℂ) • lockDe Ω χ = (u : ℂ) • χ
    ∧ (TGLExt.LeiDoDiminuto.leiDerivada c u hu).transicao.E0 = u
    ∧ TGLExt.LeiDoDiminuto.tonica c u = Real.exp (1 / 2) * u
    ∧ (u : ℂ) * ⟪(Real.cos (thetaMiguel c.beta) : ℂ) • Ω + (Real.sin (thetaMiguel c.beta) : ℂ) • χ,
        lockDe Ω ((Real.cos (thetaMiguel c.beta) : ℂ) • Ω + (Real.sin (thetaMiguel c.beta) : ℂ) • χ)⟫_ℂ = ((retidoNoAngulo c u : ℝ) : ℂ)
    ∧ TGLExt.LeiDoDiminuto.tonica c u = retidoNoAngulo c u / c.alpha
    ∧ neutrinoMassForm c u = retidoNoAngulo c u * Real.sin (Real.pi / 4)
    ∧ Real.sqrt 2 / tempoDoRetido c u = Real.sqrt (omegaSq c.beta (pagamentoComoCurvatura c.beta u)) := …
```

**theorem** `TGLExt.PontoZeroDoPsion.HminMic_e_o_lock` (proof elided · prova elidida)

> [KERNEL] ★★ o `HminMic` do kernel é este lock no vácuo de Fock. Condicional ao `FockCertificate`, que o kernel não habita.

```lean
theorem HminMic_e_o_lock {L : TGLExt.ImportedSQ.LightOneParticle} (C : TGLExt.ImportedSQ.FockCertificate L) : TGLExt.QGReaderUVLock.HminMic C = lockDe C.Ω := …
```

### `TGLExt.TonicaDoHamiltoniano` · v405 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TonicaDoHamiltoniano.lean)

> # A TÔNICA DO HAMILTONIANO — E₀: a liberdade de escala da forma (o no-go tipado), e onde ela pousa e as duas identidades da rota do monopolo
>   [pedra da gerência c1, 31/10/2026, revista em 01/11/2026; nome do operador: «Tônica do Hamiltoniano»; entra na v405]
>
> ## A ordem do operador (verbatim sha256 `a22a54dfc97d96114e3d251a41bed8ea300d314c626a9349eda36ce09b2bdfc1`, 31/10/2026)
>
> > «… eu derivei muita coisa com o kimi acerca da massa e precisamos, além de incorporar o que nos importa ao um.py, fechar a
> > derivação final, mas agora é trabalho cuidadoso, é com cuidado e não só com força bruta que vamos resolver tudo que falta,
> > não adianta vc delegar tudo agora, vc precisa ir pensando em cadeia, ir resolvendo o que falta de modo encadeado e sequenciado»
>
> ## O que esta pedra tipa (a conferência da gerência do HANDOFF_CLAUDE_E0_M2_31out do Kimi, feita nas fontes e por código próprio)
>
> 1. **A liberdade de escala de E₀ — o no-go dentro do formalismo atual.** O Kimi delimitou por reescalonamento [DECLARADO]; aqui é
>    TEOREMA: para toda transição `T : TransicaoParaAMassa` (ponte 1) e todo `λ > 0`, `reescala T λ` é uma transição com a MESMA
>    inscrição (`c`, `θ`) e `E₀ ↦ λ·E₀`; a massa derivada escala linearmente (`massa_derivada_reescala`); logo **nenhuma função da
>    inscrição fixa E₀** (`no_function_of_the_inscription_fixes_E0`, com habitante explícito). O que o kernel prova é a FORMA
>    `m₂/E₀ = β·sen 45°`; o valor absoluto de m₂ exige uma escala física adicional, que NÃO sai dos axiomas formalizados.
>    É uma parede medida, não uma falsificação: o 1 eV segue [DECLARADO/INPUT]; reabrir exige um princípio dimensional independente
>    (derivado ou medido), nunca o ajuste ao Δm²₂₁ (o dado pede 1,01–1,02 eV: inversão, proibida como derivação).
> 2. **A «taxa de fronteira» não é lei nova.** `Γ_B = β/τ★` é a lei canônica `Γ_ω = ½βτ★ω²` lida na frequência do próprio sistema,
>    `ω★ = √2/τ★` (`gammaB_is_the_canonical_law_at_the_systems_frequency`). Fecha o item 6 da prioridade 2 do handoff: as duas taxas
>    são o mesmo objeto, avaliado em ω★; a «identificação nativa» é a escolha dessa frequência.
> 3. **A rota do monopolo é o horizonte do próprio sistema.** `τ★ = 4πGE/c⁵` é o tempo de luz da circunferência de Schwarzschild da
>    energia, `2π·r_s/c` com `r_s = 2GE/c⁴` (`monopole_time_is_the_horizon_light_time`), e a carga `q = GE/c⁴` é `r_s/2`
>    (`charge_is_half_the_schwarzschild_radius`). É a identificação do ramo B (τ★ = k·GM/c³, k = 4π): a rota devolve a energia cujo
>    horizonte tem o tempo τ★ — tautológica quanto à ESCALA; não a fixa. O ramo nativo (τ★ = t_P) dá `E_P/4π ≈ 9,7×10²⁶ eV` (conferido).
> 4. **A leitura autoconsistente do Nome pina a frequência ao inverso do seu próprio tempo.** Se a energia do modo é a sua própria
>    leitura modular (`ħω = ħ·½τ★ω²`), então `ω = 2/τ★` (`self_consistent_readout_fixes_the_frequency`): com τ★ = t_P é planckiano
>    (2E_P); com τ★ o horizonte da própria energia, `E = E_P/√(2π)`. A única escala que a estrutura {α, √e, ħ, …

**def** `TGLExt.TonicaDoHamiltoniano.reescala`

> [DEF] **a transição reescalada**: a MESMA inscrição (acoplamento `c`, ângulo autoconjugado `θ`) com `E₀ ↦ λ·E₀`, `λ > 0`.

```lean
noncomputable def reescala (T : TransicaoParaAMassa) (lam : ℝ) (hl : 0 < lam) : TransicaoParaAMassa where
  c := T.c
  E0 := lam * T.E0
  E0_pos := mul_pos hl T.E0_pos
  theta := T.theta
  theta_nonneg := T.theta_nonneg
  theta_le := T.theta_le
  autoconjugado := T.autoconjugado
```

**theorem** `TGLExt.TonicaDoHamiltoniano.reescala_c` (proof elided · prova elidida)

```lean
theorem reescala_c (T : TransicaoParaAMassa) (lam : ℝ) (hl : 0 < lam) : (reescala T lam hl).c = T.c := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.reescala_theta` (proof elided · prova elidida)

```lean
theorem reescala_theta (T : TransicaoParaAMassa) (lam : ℝ) (hl : 0 < lam) : (reescala T lam hl).theta = T.theta := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.reescala_E0` (proof elided · prova elidida)

```lean
theorem reescala_E0 (T : TransicaoParaAMassa) (lam : ℝ) (hl : 0 < lam) : (reescala T lam hl).E0 = lam * T.E0 := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.massa_derivada_reescala` (proof elided · prova elidida)

> [KERNEL] ★★★ **A MASSA DERIVADA ESCALA LINEARMENTE COM E₀**: a forma é a mesma, o número acompanha a escala.

```lean
theorem massa_derivada_reescala (T : TransicaoParaAMassa) (lam : ℝ) (hl : 0 < lam) :
    (reescala T lam hl).massaDerivada = lam * T.massaDerivada := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.neutrinoMassForm_reescala` (proof elided · prova elidida)

> [KERNEL] ★★ a forma do neutrino do kernel (`neutrinoMassForm`) é homogênea de grau 1 em E₀.

```lean
theorem neutrinoMassForm_reescala (c : TGLCoupling) (lam E0 : ℝ) :
    neutrinoMassForm c (lam * E0) = lam * neutrinoMassForm c E0 := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.the_ratio_survives_the_rescaling` (proof elided · prova elidida)

> [KERNEL] ★★★ **O QUE A FORMA FIXA É A RAZÃO**: a reescala muda E₀ e a massa pelo mesmo fator, e `m/E₀` não muda. Corresponde à transposição do acorde.

```lean
theorem the_ratio_survives_the_rescaling (T : TransicaoParaAMassa) (lam : ℝ) (hl : 0 < lam) :
    (reescala T lam hl).massaDerivada / (reescala T lam hl).E0 = T.massaDerivada / T.E0 := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.the_scale_is_free` (proof elided · prova elidida)

> [KERNEL] ★★★ **A ESCALA É LIVRE**: toda transição admite, com a MESMA inscrição, qualquer reescalonamento positivo de E₀.

```lean
theorem the_scale_is_free (T : TransicaoParaAMassa) :
    ∀ lam : ℝ, 0 < lam → ∃ T' : TransicaoParaAMassa, T'.c = T.c ∧ T'.theta = T.theta ∧ T'.E0 = lam * T.E0 := …
```

**def** `TGLExt.TonicaDoHamiltoniano.exemplo`

> [DEF] um habitante explícito da transição: β = 1/2 (qualquer β ∈ (0,1) serve), E₀ = 1, θ = π/4.

```lean
noncomputable def exemplo : TransicaoParaAMassa where
  c := ⟨1 / 2, by norm_num, by norm_num⟩
  E0 := 1
  E0_pos := by norm_num
  theta := Real.pi / 4
  theta_nonneg := by positivity
  theta_le := by linarith [Real.pi_pos]
  autoconjugado := by
    rw [Real.sin_pi_div_four, half_sq]
    norm_num
```

**theorem** `TGLExt.TonicaDoHamiltoniano.no_function_of_the_inscription_fixes_E0` (proof elided · prova elidida)

> [KERNEL] ★★★ **NENHUMA FUNÇÃO DA INSCRIÇÃO FIXA E₀** (o no-go): não existe `f` tal que `E₀ = f(c, θ)` em toda transição —
>     a mesma inscrição carrega E₀ = 1 e E₀ = 2. O que o formalismo atual prova é a FORMA `m₂/E₀`; a escala é um dado a mais.

```lean
theorem no_function_of_the_inscription_fixes_E0 :
    ¬ ∃ f : TGLCoupling → ℝ → ℝ, ∀ T : TransicaoParaAMassa, T.E0 = f T.c T.theta := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.gammaB_is_the_canonical_law_at_the_systems_frequency` (proof elided · prova elidida)

> [KERNEL] ★★ **Γ_B = β/τ★ É A LEI CANÔNICA LIDA EM ω★ = √2/τ★**: `½βτ★(√2/τ★)² = β/τ★`. Não é lei nova; é a escolha da frequência.

```lean
theorem gammaB_is_the_canonical_law_at_the_systems_frequency (β τ : ℝ) (hτ : τ ≠ 0) :
    (1 / 2) * β * τ * (Real.sqrt 2 / τ) ^ 2 = β / τ := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.monopole_time_is_the_horizon_light_time` (proof elided · prova elidida)

> [KERNEL] ★★ **τ★ = 4πGE/c⁵ É O TEMPO DE LUZ DA CIRCUNFERÊNCIA DE SCHWARZSCHILD DA ENERGIA**: `2π·r_s/c`, `r_s = 2GE/c⁴`.

```lean
theorem monopole_time_is_the_horizon_light_time (G E c : ℝ) (hc : c ≠ 0) :
    4 * Real.pi * G * E / c ^ 5 = 2 * Real.pi * (2 * G * E / c ^ 4) / c := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.charge_is_half_the_schwarzschild_radius` (proof elided · prova elidida)

> [KERNEL] ★ a «carga do monopolo» `q = GE/c⁴` é metade do raio de Schwarzschild da energia.

```lean
theorem charge_is_half_the_schwarzschild_radius (G E c : ℝ) :
    G * E / c ^ 4 = (2 * G * E / c ^ 4) / 2 := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.self_consistent_readout_fixes_the_frequency` (proof elided · prova elidida)

> [KERNEL] ★★ se a energia do modo é a sua própria leitura modular, `ħω = ħ·½τ★ω²`, então `ω = 2/τ★`.

```lean
theorem self_consistent_readout_fixes_the_frequency (ħ τ ω : ℝ) (hħ : ħ ≠ 0) (hτ : τ ≠ 0) (hω : ω ≠ 0)
    (h : ħ * ω = ħ * ((1 / 2) * τ * ω ^ 2)) : ω = 2 / τ := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.the_tonic_lands_on_the_posted_unit` (proof elided · prova elidida)

> [KERNEL] ★★ A FORMA NÃO FIXA E₀ (`the_scale_is_free`, acima); NA TÔNICA, A ESCALA É A UNIDADE POSTA: na lei construída (`LeiDoDiminuto.leiDerivada`), com a tônica
>     `β/α · u = √e · u`, o diminuto pousa em `E₀ = u`. Identidade algébrica: o que fixa `E₀` é o `u` posto que a tônica carrega; o no-go não cai, ele se localiza no posto.
>     A frase do operador: «E0 não é absolutamente livre, porque a escala (pentada) já definiu pelo hamiltoniano oculto». (Rebatizado em 01/11/2026, antes do selo: o nome
>     anterior dizia que a tônica fixava; quem fixa é o posto.)

```lean
theorem the_tonic_lands_on_the_posted_unit (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    (leiDerivada c u hu).transicao.E0 = u := …
```

**theorem** `TGLExt.TonicaDoHamiltoniano.the_tonic_at_the_posted_one` (proof elided · prova elidida)

> [KERNEL] ★★ NO UM POSTO: `E₀ = 1` e `m = β·√2/2` (a FORMA, sob a leitura `massaDerivada` [ONTO]).

```lean
theorem the_tonic_at_the_posted_one (c : TGLCoupling) :
    (leiDerivada c 1 one_pos).transicao.E0 = 1 ∧
      (leiDerivada c 1 one_pos).transicao.massaDerivada = c.beta * (Real.sqrt 2 / 2) := …
```

### `TGLExt.F1Fecho394.AxisCompactProfileDensityR4` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/AxisCompactProfileDensityR4.lean)

> Smooth compact profiles avoiding the fixed gauge axis form a dense class
> in the unchanged orbital H1. This auxiliary chart class is not asserted to be
> invariant under every Lorentz transformation.

**def** `F1Fecho.MaxwellGlobal.transverseProjection`

```lean
def transverseProjection : MomentumCoordinates→L[ℝ]Transverse :=
  ContinuousLinearMap.fst ℝ Transverse ℝ
```

**theorem** `F1Fecho.MaxwellGlobal.transverseProjection_ne_zero_ae` (proof elided · prova elidida)

```lean
theorem transverseProjection_ne_zero_ae :
    ∀ᵐy ∂orbitalMeasure 0,transverseProjection y≠0 := …
```

**def** `F1Fecho.MaxwellGlobal.AxisCompactProfile`

```lean
def AxisCompactProfile (h : H1) : Prop :=
  F1Fecho.SmoothLinearMomentumCutoff.AwaySmoothCompactProfile
    transverseProjection (orbitalMeasure 0) h
```

**theorem** `F1Fecho.MaxwellGlobal.axisCompactProfile_dense` (proof elided · prova elidida)

```lean
theorem axisCompactProfile_dense : Dense {h : H1 | AxisCompactProfile h} := …
```

### `TGLExt.F1Fecho394.BoundedScalarL2LimitR3` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BoundedScalarL2LimitR3.lean)

> Bounded complex scalar multiplication on the existing vector L2 space.
> The strong limit is proved by dominated convergence of squared norms.

**def** `F1Fecho.BoundedScalarL2.field`

```lean
def field (w : ℝ → ℂ) (hw : Continuous w) (C : ℝ) (hC : 0 ≤ C)
    (hbound : ∀ r, ‖w r‖ ≤ C) : TGLV350.StrongIntegral.Family (H:=H) where
  op r := w r • ContinuousLinearMap.id ℂ H
  continuous_apply v := hw.smul continuous_const
  bound := C
  bound_nonneg := hC
  norm_bound r := ContinuousLinearMap.opNorm_le_bound _ hC (fun v => by
    change ‖w r • v‖ ≤ C*‖v‖
    rw [norm_smul]
    exact mul_le_mul_of_nonneg_right (hbound r) (norm_nonneg v))
```

**def** `F1Fecho.BoundedScalarL2.multiply`

```lean
def multiply (w : ℝ → ℂ) (hw : Continuous w) (C : ℝ) (hC : 0 ≤ C)
    (hbound : ∀ r, ‖w r‖ ≤ C) : RegularHilbert H →L[ℂ] RegularHilbert H :=
  operatorFieldLift (field w hw C hC hbound)
```

**theorem** `F1Fecho.BoundedScalarL2.multiply_ae` (proof elided · prova elidida)

```lean
theorem multiply_ae (w : ℝ → ℂ) (hw : Continuous w) (C : ℝ) (hC : 0 ≤ C)
    (hbound : ∀ r, ‖w r‖ ≤ C) (f : RegularHilbert H) :
    multiply w hw C hC hbound f =ᵐ[volume] fun r => w r • f r := …
```

**theorem** `F1Fecho.BoundedScalarL2.multiply_tendsto` (proof elided · prova elidida)

```lean
theorem multiply_tendsto (w : ℕ → ℝ → ℂ) (hw : ∀ n, Continuous (w n))
    (C : ℝ) (hC : 0 ≤ C) (hbound : ∀ n r, ‖w n r‖ ≤ C)
    (hlim : ∀ r, Tendsto (fun n => w n r) atTop (𝓝 1)) (f : RegularHilbert H) :
    Tendsto (fun n => multiply (w n) (hw n) C hC (hbound n) f) atTop (𝓝 f) := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualDomainCutLimitR1` · v406 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualDomainCutLimitR1.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R48, 2026-10-16.
> The actual domain cutoffs converge strongly to the identity on the same
> full-weight Fock GNS. Positivity and the uniform contraction bound come
> from regularDomainCut_bounds; the previously proved bounded-strong continuity
> of the existing scalar GNS representation transports the actual limit.
> No replacement representation or strong convergence premise is introduced.
> This file is independent of the pending actual double-cut candidate.
> The root-cut supremum, actual tracial identity and PF are still consumers.
> Require terminal EXIT0 and all three axiom reports.

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeNormedAddCommGroup`

```lean
private abbrev nativeNormedAddCommGroup : NormedAddCommGroup GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeInnerProductSpace`

```lean
private abbrev nativeInnerProductSpace : InnerProductSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeNormedSpace`

```lean
private abbrev nativeNormedSpace : NormedSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeModule`

```lean
private abbrev nativeModule : Module ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeTopologicalSpace`

```lean
private abbrev nativeTopologicalSpace : TopologicalSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeUniformSpace`

```lean
private abbrev nativeUniformSpace : UniformSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeCompleteSpace`

```lean
private abbrev nativeCompleteSpace : CompleteSpace GNSHilbert :=
  F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeStar`

```lean
private abbrev nativeStar : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.nativeOrder`

```lean
private abbrev nativeOrder : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.fockNormedAddCommGroup`

```lean
private abbrev fockNormedAddCommGroup : NormedAddCommGroup F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.fockInnerProductSpace`

```lean
private abbrev fockInnerProductSpace : InnerProductSpace ℂ F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.fockCompleteSpace`

```lean
private abbrev fockCompleteSpace : CompleteSpace F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.domainCutElement`

```lean
abbrev domainCutElement (ε : ℝ) : core.toStarSubalgebra :=
  F1Fecho.RegularPositiveFlow.regularDomainCut fockFlow M ε
```

**abbrev** `F1Fecho.CanonicalFockActualDomainCutLimitR1.domainCut`

```lean
abbrev domainCut (ε : ℝ) : GNSHilbert →L[ℂ] GNSHilbert := π (domainCutElement ε)
```

**theorem** `F1Fecho.CanonicalFockActualDomainCutLimitR1.represented_domainCut_limit` (proof elided · prova elidida)

```lean
private theorem represented_domainCut_limit
    {H K : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [NormedAddCommGroup K] [InnerProductSpace ℂ K] [CompleteSpace K]
    (Q : F1Fecho.RegularCovariantCore.UnitaryFlow H) (N : VonNeumannAlgebra H)
    (pi : (F1Fecho.RegularCovariantCore.core Q N).toStarSubalgebra →⋆ₐ[ℂ]
      (K →L[ℂ] K))
    (hstrong : ∀ (b : ℕ → (F1Fecho.RegularCovariantCore.core Q N).toStarSubalgebra)
      (a : (F1Fecho.RegularCovariantCore.core Q N).toStarSubalgebra) (k : ℝ),
      (∀ n, ‖(b n).val‖ ≤ k) →
      (∀ v, Tendsto (fun n => (b n).val v) atTop (𝓝 (a.val v))) →
      ∀ v, Tendsto (fun n => pi (b n) v) atTop (𝓝 (pi a v)))
    (v : K) :
    Tendsto (fun n : ℕ => pi
      (F1Fecho.RegularPositiveFlow.regularDomainCut Q N (1/((n : ℝ)+1))) v)
      atTop (𝓝 v) := …
```

**theorem** `F1Fecho.CanonicalFockActualDomainCutLimitR1.conjugate_strong_identity` (proof elided · prova elidida)

```lean
private theorem conjugate_strong_identity
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (j : H ≃ₛₗᵢ[starRingEnd ℂ] H) (Q : ℕ → H →L[ℂ] H)
    (hQ : ∀ v, Tendsto (fun n => Q n v) atTop (𝓝 v)) (v : H) :
    Tendsto (fun n => antiunitaryConjugate (H := H) j (Q n) v) atTop (𝓝 v) := …
```

**theorem** `F1Fecho.CanonicalFockActualDomainCutLimitR1.domainCut_bounds` (proof elided · prova elidida)

```lean
theorem domainCut_bounds (ε : ℝ) (hε : 0 < ε) :
    0 ≤ domainCut ε ∧ domainCut ε ≤ 1 := …
```

**theorem** `F1Fecho.CanonicalFockActualDomainCutLimitR1.domainCut_tendsto_identity` (proof elided · prova elidida)

```lean
theorem domainCut_tendsto_identity (v : GNSHilbert) :
    Tendsto (fun n : ℕ => domainCut (1/((n : ℝ)+1)) v) atTop (𝓝 v) := …
```

**theorem** `F1Fecho.CanonicalFockActualDomainCutLimitR1.domainCut_conjugate_tendsto_identity` (proof elided · prova elidida)

```lean
theorem domainCut_conjugate_tendsto_identity (v : GNSHilbert) :
    Tendsto (fun n : ℕ => antiunitaryConjugate (H := GNSHilbert) J
      (domainCut (1/((n : ℝ)+1))) v) atTop (𝓝 v) := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualDoubleCutR2` · v406 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualDoubleCutR2.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R48, 2026-10-16.
> R2 corrects three supplier namespaces caught by source inspection before build.
> Concrete double-cut balance on the original full-weight Fock GNS.
> The existing generic theorem is specialized with native Hilbert dictionaries.
> Its cross-commutant premise follows from the proved polar-right algebra
> membership of the actual spectral resolvent; no hreg, balance or trace input
> is introduced. The failed CanonicalFockRightCommutationR3 is not imported.
> The star-star reduction is performed on an abstract algebra before the
> concrete specialization, avoiding its native representation conversion.
> All three public statements use the existing pi, T and J from R47.
> Strong cutoff convergence, the root-cut supremum, traciality and PF are
> separate remaining consumers. Require EXIT0 and the three axiom reports.

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeNormedAddCommGroup`

```lean
private abbrev nativeNormedAddCommGroup : NormedAddCommGroup GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeInnerProductSpace`

```lean
private abbrev nativeInnerProductSpace : InnerProductSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeNormedSpace`

```lean
private abbrev nativeNormedSpace : NormedSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeModule`

```lean
private abbrev nativeModule : Module ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeTopologicalSpace`

```lean
private abbrev nativeTopologicalSpace : TopologicalSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeUniformSpace`

```lean
private abbrev nativeUniformSpace : UniformSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeCompleteSpace`

```lean
private abbrev nativeCompleteSpace : CompleteSpace GNSHilbert :=
  F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeStar`

```lean
private abbrev nativeStar : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.nativeOrder`

```lean
private abbrev nativeOrder : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.fockNormedAddCommGroup`

```lean
private abbrev fockNormedAddCommGroup : NormedAddCommGroup F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.fockInnerProductSpace`

```lean
private abbrev fockInnerProductSpace : InnerProductSpace ℂ F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.fockCompleteSpace`

```lean
private abbrev fockCompleteSpace : CompleteSpace F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.c`

```lean
abbrev c (ε : ℝ) : core.toStarSubalgebra :=
  F1Fecho.RepresentedDoubleCut.cutElement fockFlow M ε
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.p`

```lean
abbrev p (ε : ℝ) : core.toStarSubalgebra :=
  F1Fecho.RegularPositiveFlow.regularDomainCut fockFlow M ε
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.C`

```lean
abbrev C (ε : ℝ) : GNSHilbert →L[ℂ] GNSHilbert := π (c ε)
```

**abbrev** `F1Fecho.CanonicalFockActualDoubleCutR2.P`

```lean
abbrev P (ε : ℝ) : GNSHilbert →L[ℂ] GNSHilbert := π (p ε)
```

**theorem** `F1Fecho.CanonicalFockActualDoubleCutR2.right_algebra_commutes` (proof elided · prova elidida)

```lean
private theorem right_algebra_commutes
    {𝒜 : Type*} {H : Type} [Ring 𝒜] [Algebra ℂ 𝒜] [StarRing 𝒜] [StarModule ℂ 𝒜]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : Submodule ℂ 𝒜) (Λ : N →ₗ[ℂ] H)
    (pi : 𝒜 →⋆ₐ[ℂ] (H →L[ℂ] H)) (j : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hdense : DenseRange Λ)
    (hleft : ∀ a : 𝒜, ∀ x : N, ∃ hx : a*x.val ∈ N,
      Λ ⟨a*x.val,hx⟩ = pi a (Λ x))
    (b : 𝒜)
    (hb : b ∈ F1Fecho.GenericPolarRightAlgebra.scalarPolarRightAlgebra N Λ pi j)
    (a : 𝒜) : Commute (antiunitaryConjugate (H := H) j (pi b)) (pi a) := …
```

**theorem** `F1Fecho.CanonicalFockActualDoubleCutR2.actual_right_algebra_commutes` (proof elided · prova elidida)

```lean
private theorem actual_right_algebra_commutes
    (b : core.toStarSubalgebra) (hb : b ∈ scalarPolarRightAlgebra J)
    (a : core.toStarSubalgebra) :
    Commute (antiunitaryConjugate (H := GNSHilbert) J (π b)) (π a) := …
```

**theorem** `F1Fecho.CanonicalFockActualDoubleCutR2.resolvent_conjugate_commutes` (proof elided · prova elidida)

```lean
theorem resolvent_conjugate_commutes (a : core.toStarSubalgebra) :
    Commute B (π a) := …
```

**theorem** `F1Fecho.CanonicalFockActualDoubleCutR2.inverseCutoff_conjugate_commutes` (proof elided · prova elidida)

```lean
theorem inverseCutoff_conjugate_commutes (ε : ℝ) (hε : 0 < ε)
    (a : core.toStarSubalgebra) :
    Commute (antiunitaryConjugate (H := GNSHilbert) J (C ε)) (π a) := …
```

**theorem** `F1Fecho.CanonicalFockActualDoubleCutR2.A_injective` (proof elided · prova elidida)

```lean
private theorem A_injective : Function.Injective A := …
```

**theorem** `F1Fecho.CanonicalFockActualDoubleCutR2.base_balance` (proof elided · prova elidida)

```lean
private theorem base_balance :
    Commute T B ∧ Function.Injective B ∧ (1-T)*A*(1-B) = T*(1-A)*B := …
```

**theorem** `F1Fecho.CanonicalFockActualDoubleCutR2.actual_double_cut` (proof elided · prova elidida)

> The two regulators are arbitrary positive reals. Every analytic premise of
>     the generic represented theorem is discharged by the existing Fock objects.

```lean
theorem actual_double_cut (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) :
    Commute T (C ε) ∧
    Commute T (antiunitaryConjugate (H := GNSHilbert) J (C η)) ∧
    (1-T)*C ε*antiunitaryConjugate (H := GNSHilbert) J (P η) =
      T*P ε*antiunitaryConjugate (H := GNSHilbert) J (C η) := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualInverseAdditivityR2` · v406 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualInverseAdditivityR2.lean)

> DECLARADO / UNCOMPILED CANDIDATE, 2026-10-16, codex-fock-r6-review.
> R1 compiled the first two statements with the standard axiom trio, but failed
> at concrete sqrt rewriting in cutoff_antitone (line 151, isDefEq 400000).
> R2 proves the sqrt-product order on an abstract star-subalgebra first, then
> specializes it with the native RegularHilbert F dictionaries passed explicitly.
> The actual core order remains the inherited ambient Loewner order. There is
> no concrete rewrite matcher on the nested root/subtype expression in R2.
> The five public statements and their premises are unchanged from R1.
> The compiled ConcreteSpecializationR2 supplies the native right-product norm
> and represented order. This consumer transports them to the SAME dual
> quadratic integral, then proves regulator antitonicity and positive additivity
> of the existing inverseSupremum. The actual cutoff membership is supplied by
> the constructed scalarTomitaPolarFactor, without a new hreg premise.
> The extension to every positive core element uses the existing finite-square
> regular averages and their proved commutation with the cutoff square roots.
> No new Hilbert model, weight, trace, or instance structure is defined here.
> Internal normality is already supplied by CanonicalFockInverseNormalR1.
> The modular balance, tracial law, total trace interface, and PF remain open.
> Require terminal EXIT0 and all five axiom reports before calling this proved.

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeNormedAddCommGroup`

```lean
private abbrev nativeNormedAddCommGroup : NormedAddCommGroup GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeInnerProductSpace`

```lean
private abbrev nativeInnerProductSpace : InnerProductSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeNormedSpace`

```lean
private abbrev nativeNormedSpace : NormedSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeModule`

```lean
private abbrev nativeModule : Module ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeTopologicalSpace`

```lean
private abbrev nativeTopologicalSpace : TopologicalSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeUniformSpace`

```lean
private abbrev nativeUniformSpace : UniformSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeCompleteSpace`

```lean
private abbrev nativeCompleteSpace : CompleteSpace GNSHilbert :=
  F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeStar`

```lean
private abbrev nativeStar : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.nativeOrder`

```lean
private abbrev nativeOrder : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.Ambient`

```lean
private abbrev Ambient :=
  TGLV350.Regular.RegularHilbert F1Rede.BosonicFock.F →L[ℂ]
    TGLV350.Regular.RegularHilbert F1Rede.BosonicFock.F
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.pi`

```lean
private abbrev pi : core.toStarSubalgebra →⋆ₐ[ℂ] (GNSHilbert →L[ℂ] GNSHilbert) :=
  scalarGNSRepresentation
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.lambda`

```lean
private abbrev lambda : scalarWeightLeftIdeal →ₗ[ℂ] GNSHilbert :=
  scalarWeightGNSEmbedding
```

**theorem** `F1Fecho.CanonicalFockActualInverseAdditivityR2.star_product_square` (proof elided · prova elidida)

```lean
private theorem star_product_square {𝒜 : Type*} [Ring 𝒜] [StarRing 𝒜] (a b : 𝒜) :
    star (a*b)*(a*b) = star b*(star a*a)*b := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseAdditivityR2.scalarWeight_right_perturbed_norm` (proof elided · prova elidida)

```lean
theorem scalarWeight_right_perturbed_norm
    (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (b : core.toStarSubalgebra) (hb : b ∈ scalarPolarRightAlgebra J)
    (A : scalarWeightLeftIdeal) :
    dualQuadraticIntegral (star b.val*(star A.val.val*A.val.val)*b.val)
      regularFockVacuum =
    ENNReal.ofReal (‖pi (star b) (J.symm (lambda A))‖^2) := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseAdditivityR2.scalarWeight_right_perturbed_mono` (proof elided · prova elidida)

```lean
theorem scalarWeight_right_perturbed_mono
    (J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert)
    (b c : core.toStarSubalgebra)
    (hb : b ∈ scalarPolarRightAlgebra J) (hc : c ∈ scalarPolarRightAlgebra J)
    (hbc : b*star b ≤ c*star c) (A : scalarWeightLeftIdeal) :
    dualQuadraticIntegral (star b.val*(star A.val.val*A.val.val)*b.val)
      regularFockVacuum ≤
    dualQuadraticIntegral (star c.val*(star A.val.val*A.val.val)*c.val)
      regularFockVacuum := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseAdditivityR2.hilbert_sqrt_mul_star` (proof elided · prova elidida)

```lean
private theorem hilbert_sqrt_mul_star {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (B : H →L[ℂ] H) (hB : 0 ≤ B) :
    hilbertPositiveSqrt B*star (hilbertPositiveSqrt B) = B := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseAdditivityR2.hilbert_sqrt_core_product_mono` (proof elided · prova elidida)

```lean
private theorem hilbert_sqrt_core_product_mono
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : StarSubalgebra ℂ (H →L[ℂ] H)) (B C : H →L[ℂ] H)
    (hB : 0 ≤ B) (hC : 0 ≤ C)
    (hb : hilbertPositiveSqrt B ∈ N) (hc : hilbertPositiveSqrt C ∈ N)
    (hBC : B ≤ C) :
    (⟨hilbertPositiveSqrt B, hb⟩ : N) * star (⟨hilbertPositiveSqrt B, hb⟩ : N) ≤
      (⟨hilbertPositiveSqrt C, hc⟩ : N) * star (⟨hilbertPositiveSqrt C, hc⟩ : N) := …
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.AmbientHilbert`

```lean
private abbrev AmbientHilbert := TGLV350.Regular.RegularHilbert F1Rede.BosonicFock.F
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientNormedAddCommGroup`

```lean
private abbrev ambientNormedAddCommGroup : NormedAddCommGroup AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientInnerProductSpace`

```lean
private abbrev ambientInnerProductSpace : InnerProductSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientNormedSpace`

```lean
private abbrev ambientNormedSpace : NormedSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientModule`

```lean
private abbrev ambientModule : Module ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientTopologicalSpace`

```lean
private abbrev ambientTopologicalSpace : TopologicalSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientUniformSpace`

```lean
private abbrev ambientUniformSpace : UniformSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientCompleteSpace`

```lean
private abbrev ambientCompleteSpace : CompleteSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientStar`

```lean
private abbrev ambientStar : Star (AmbientHilbert →L[ℂ] AmbientHilbert) := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseAdditivityR2.ambientOrder`

```lean
private abbrev ambientOrder : PartialOrder (AmbientHilbert →L[ℂ] AmbientHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := AmbientHilbert)
```

**theorem** `F1Fecho.CanonicalFockActualInverseAdditivityR2.cutoff_antitone` (proof elided · prova elidida)

```lean
theorem cutoff_antitone (e d : PositiveRegulator) (hed : e.val ≤ d.val)
    (X : F1Fecho.CanonicalFockWeight.PositiveInput) :
    cutoffWeight fockFlow regularFockVacuum d.val X.val ≤
      cutoffWeight fockFlow regularFockVacuum e.val X.val := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseAdditivityR2.value_add` (proof elided · prova elidida)

```lean
theorem value_add (X Y : F1Fecho.CanonicalFockWeight.PositiveInput) :
    F1Fecho.CanonicalFockInverseSupremum.value (F1Fecho.CanonicalFockWeight.add X Y) =
      F1Fecho.CanonicalFockInverseSupremum.value X +
      F1Fecho.CanonicalFockInverseSupremum.value Y := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseAdditivityR2.cutoff_sequence_mono` (proof elided · prova elidida)

```lean
theorem cutoff_sequence_mono (X : F1Fecho.CanonicalFockWeight.PositiveInput) :
    Monotone (fun n : ℕ =>
      F1Fecho.CanonicalFockInverseSupremum.cut (1/((n:ℝ)+1)) X) := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualInverseFinitenessR2` · v406 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualInverseFinitenessR2.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R50, 2026-10-16.
> Concrete domain bound and finite-positive-minorants identity on the SAME Fock
> core and inverseSupremum. The argument of the older candidate
> CanonicalFockInverseFinitenessR3 is reused, preserving that file. No compiled
> receipt for R3 was found in the OUT search; this file does not import it.
> Actual right membership and perturbed order are supplied by compiled concrete
> lemmas. The old hreg parameter disappears. CFC/product/scalar rewrites are
> performed generically before specialization with native dictionaries.
> The finite-minorants theorem in GeneralInverseFiniteApproximationR1 consumes
> the proved domain bound and R49 traciality. It already contains the bodies of
> GeneralInverseFiniteMinorantsR3 and GeneralInverseFiniteContractionsR3, so
> those overlapping standalone modules are not imported a second time.
> No total trace extension or PF is defined here. Four axiom reports required.

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.nativeNormedAddCommGroup`

```lean
private abbrev nativeNormedAddCommGroup : NormedAddCommGroup GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.nativeInnerProductSpace`

```lean
private abbrev nativeInnerProductSpace : InnerProductSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.nativeNormedSpace`

```lean
private abbrev nativeNormedSpace : NormedSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.nativeModule`

```lean
private abbrev nativeModule : Module ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.nativeTopologicalSpace`

```lean
private abbrev nativeTopologicalSpace : TopologicalSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.nativeUniformSpace`

```lean
private abbrev nativeUniformSpace : UniformSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.nativeCompleteSpace`

```lean
private abbrev nativeCompleteSpace : CompleteSpace GNSHilbert :=
  F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.nativeStar`

```lean
private abbrev nativeStar : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.AmbientHilbert`

```lean
private abbrev AmbientHilbert := RegularHilbert F1Rede.BosonicFock.F
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientNormedAddCommGroup`

```lean
private abbrev ambientNormedAddCommGroup : NormedAddCommGroup AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientInnerProductSpace`

```lean
private abbrev ambientInnerProductSpace : InnerProductSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientNormedSpace`

```lean
private abbrev ambientNormedSpace : NormedSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientModule`

```lean
private abbrev ambientModule : Module ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientTopologicalSpace`

```lean
private abbrev ambientTopologicalSpace : TopologicalSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientUniformSpace`

```lean
private abbrev ambientUniformSpace : UniformSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientCompleteSpace`

```lean
private abbrev ambientCompleteSpace : CompleteSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientStar`

```lean
private abbrev ambientStar : Star (AmbientHilbert →L[ℂ] AmbientHilbert) := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.ambientOrder`

```lean
private abbrev ambientOrder : PartialOrder (AmbientHilbert →L[ℂ] AmbientHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := AmbientHilbert)
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.fockNormedAddCommGroup`

```lean
private abbrev fockNormedAddCommGroup : NormedAddCommGroup F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.fockInnerProductSpace`

```lean
private abbrev fockInnerProductSpace : InnerProductSpace ℂ F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualInverseFinitenessR2.fockCompleteSpace`

```lean
private abbrev fockCompleteSpace : CompleteSpace F1Rede.BosonicFock.F := inferInstance
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.hilbert_sqrt_mul_star` (proof elided · prova elidida)

```lean
private theorem hilbert_sqrt_mul_star {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (R : H →L[ℂ] H) (hR : 0 ≤ R) :
    hilbertPositiveSqrt R * star (hilbertPositiveSqrt R) = R := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.scalar_root_unit_square` (proof elided · prova elidida)

```lean
private theorem scalar_root_unit_square {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (r : ℝ) (hr : 0 ≤ r) :
    ((Real.sqrt r : ℂ) • (1 : H →L[ℂ] H)) *
      star ((Real.sqrt r : ℂ) • (1 : H →L[ℂ] H)) = (r : ℂ) • 1 := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.scalar_root_sandwich` (proof elided · prova elidida)

```lean
private theorem scalar_root_sandwich {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (r : ℝ) (hr : 0 ≤ r) (A : H →L[ℂ] H) :
    star ((Real.sqrt r : ℂ) • (1 : H →L[ℂ] H)) * A *
      ((Real.sqrt r : ℂ) • (1 : H →L[ℂ] H)) = (r : ℂ) • A := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.core_cut_product_order` (proof elided · prova elidida)

```lean
private theorem core_cut_product_order {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (N : StarSubalgebra ℂ (H →L[ℂ] H)) (q s c : N) (R : H →L[ℂ] H) (r : ℂ)
    (hq : star q.val = q.val) (hs : s.val*star s.val = R)
    (hc : c.val*star c.val = r • 1) (hcomm : Commute R q.val)
    (hbound : R*q.val*q.val ≤ r • 1) :
    (q*s)*star (q*s) ≤ c*star c := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.sandwich_reassociate` (proof elided · prova elidida)

```lean
private theorem sandwich_reassociate {A : Type*} [Ring A] [StarRing A] (a q s : A) :
    star s*(star (a*q)*(a*q))*s = star (q*s)*(star a*a)*(q*s) := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.domainCut_right` (proof elided · prova elidida)

```lean
theorem domainCut_right (d : ℝ) (hd : 0 < d) :
    regularDomainCut fockFlow M d ∈ scalarPolarRightAlgebra scalarTomitaPolarFactor := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.domainCut_bound` (proof elided · prova elidida)

```lean
theorem domainCut_bound (d : ℝ) (hd : 0 < d) (a : scalarWeightLeftIdeal) :
    inverseSupremum fockFlow regularFockVacuum
      (star (a.val.val*(regularDomainCut fockFlow M d).val)*
        (a.val.val*(regularDomainCut fockFlow M d).val)) ≤
      ENNReal.ofReal d⁻¹ * dualQuadraticIntegral (star a.val.val*a.val.val) regularFockVacuum := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.domainCut_bound_all` (proof elided · prova elidida)

```lean
theorem domainCut_bound_all (a : core.toStarSubalgebra) (d : ℝ) (hd : 0 < d) :
    inverseSupremum fockFlow regularFockVacuum
      (star (a.val*(regularDomainCut fockFlow M d).val)*
        (a.val*(regularDomainCut fockFlow M d).val)) ≤
      ENNReal.ofReal d⁻¹ * dualQuadraticIntegral (star a.val*a.val) regularFockVacuum := …
```

**theorem** `F1Fecho.CanonicalFockActualInverseFinitenessR2.value_finite_minorants` (proof elided · prova elidida)

```lean
theorem value_finite_minorants (X : PositiveInput) :
    F1Fecho.CanonicalFockInverseSupremum.value X =
      ⨆ (Y : PositiveInput) (_ : Y.val ≤ X.val)
        (_ : F1Fecho.CanonicalFockInverseSupremum.value Y < ⊤),
        F1Fecho.CanonicalFockInverseSupremum.value Y := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualModularBalanceR6` · v406 · 46 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualModularBalanceR6.lean)

> DECLARADO / UNCOMPILED CANDIDATE, 2026-10-16, codex-fock-r6-review.
> Concrete bounded modular balance on the original scalar-weight Fock GNS.
> R6 corrects only the complement-injectivity supplier name from the R5 attempt.
> R3 stalled in native conjugate_right; R5/R6 consume its compiled R46 supplier.
> The opposite conjugation and commutation transports are first proved on an
> abstract Hilbert carrier, then specialized with the native dictionaries.
> Each analytic premise is supplied by an existing concrete theorem. The final
> balance has no premise: T, A, B and J are the existing constructed objects.
> No replacement GNS, hreg, trace, modular identity, or balance input is added.
> The double-cut limits, tracial law, total trace interface and PF remain open.
> Require EXIT0 and all six requested axiom reports, not merely stage markers.

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeNormedAddCommGroup`

```lean
private abbrev nativeNormedAddCommGroup : NormedAddCommGroup GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeInnerProductSpace`

```lean
private abbrev nativeInnerProductSpace : InnerProductSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeNormedSpace`

```lean
private abbrev nativeNormedSpace : NormedSpace ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeModule`

```lean
private abbrev nativeModule : Module ℂ GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeTopologicalSpace`

```lean
private abbrev nativeTopologicalSpace : TopologicalSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeUniformSpace`

```lean
private abbrev nativeUniformSpace : UniformSpace GNSHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeCompleteSpace`

```lean
private abbrev nativeCompleteSpace : CompleteSpace GNSHilbert :=
  F1Fecho.CanonicalFockGNS.gnsCompleteSpace
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeStar`

```lean
private abbrev nativeStar : Star (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.ClosedSubmoduleRestriction.endomorphismStar GNSSubspace
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.nativeOrder`

```lean
private abbrev nativeOrder : PartialOrder (GNSHilbert →L[ℂ] GNSHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := GNSHilbert)
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.fockNormedAddCommGroup`

```lean
private abbrev fockNormedAddCommGroup : NormedAddCommGroup F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.fockInnerProductSpace`

```lean
private abbrev fockInnerProductSpace : InnerProductSpace ℂ F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.fockCompleteSpace`

```lean
private abbrev fockCompleteSpace : CompleteSpace F1Rede.BosonicFock.F := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.π`

```lean
abbrev π : core.toStarSubalgebra →⋆ₐ[ℂ] (GNSHilbert →L[ℂ] GNSHilbert) :=
  F1Fecho.CanonicalFockGNSRepresentation.scalarGNSRepresentation
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.T`

```lean
abbrev T : GNSHilbert →L[ℂ] GNSHilbert :=
  F1Fecho.CanonicalFockWeightModularOperator.scalarTomitaResolvent
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.J`

```lean
abbrev J : GNSHilbert ≃ₛₗᵢ[starRingEnd ℂ] GNSHilbert :=
  F1Fecho.CanonicalFockWeightPolar.scalarTomitaPolarFactor
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.r`

```lean
abbrev r : core.toStarSubalgebra :=
  F1Fecho.RepresentedRegularResolvent.resolventElement fockFlow M
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.A`

```lean
abbrev A : GNSHilbert →L[ℂ] GNSHilbert := π r
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.B`

```lean
abbrev B : GNSHilbert →L[ℂ] GNSHilbert := antiunitaryConjugate (H := GNSHilbert) J A
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.L`

```lean
abbrev L (t : ℝ) : GNSHilbert →L[ℂ] GNSHilbert :=
  π (F1Fecho.CanonicalFockRegularRightGNS.regularRightCoreElement t)
```

**abbrev** `F1Fecho.CanonicalFockActualModularBalanceR6.R`

```lean
abbrev R (t : ℝ) : GNSHilbert →L[ℂ] GNSHilbert :=
  F1Fecho.CanonicalFockRegularRightGNS.regularRightGNS t
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.conjugate_of_intertwining` (proof elided · prova elidida)

```lean
private theorem conjugate_of_intertwining
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (j : H ≃ₛₗᵢ[starRingEnd ℂ] H) (U V : H →L[ℂ] H)
    (h : ∀ x, j (U x) = V (j x)) : antiunitaryConjugate j U = V := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.commute_of_conjugate_complement` (proof elided · prova elidida)

```lean
private theorem commute_of_conjugate_complement
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (j : H ≃ₛₗᵢ[starRingEnd ℂ] H) (S U V : H →L[ℂ] H)
    (hS : antiunitaryConjugate j S = 1-S)
    (hU : antiunitaryConjugate j U = V) (hSU : Commute S U) : Commute S V := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.commute_conjugated_right` (proof elided · prova elidida)

```lean
private theorem commute_conjugated_right
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (j : H ≃ₛₗᵢ[starRingEnd ℂ] H) (U V C : H →L[ℂ] H)
    (hU : antiunitaryConjugate j U = V) (hUC : Commute U C) :
    Commute (antiunitaryConjugate j C) V := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.conjugate_right` (proof elided · prova elidida)

```lean
theorem conjugate_right (t : ℝ) :
    antiunitaryConjugate (H := GNSHilbert) J (R t) = L (-t) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.conjugate_right_neg` (proof elided · prova elidida)

```lean
private theorem conjugate_right_neg (t : ℝ) :
    antiunitaryConjugate (H := GNSHilbert) J (R (-t)) = L t := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.conjugate_left` (proof elided · prova elidida)

```lean
theorem conjugate_left (t : ℝ) :
    antiunitaryConjugate (H := GNSHilbert) J (L t) = R (-t) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.represented_commutes` (proof elided · prova elidida)

```lean
theorem represented_commutes (C : GNSHilbert →L[ℂ] GNSHilbert)
    (hC : ∀ t, Commute C (L t)) : Commute C A := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.representation_one` (proof elided · prova elidida)

```lean
private theorem representation_one : π (1 : core.toStarSubalgebra) =
    (1 : GNSHilbert →L[ℂ] GNSHilbert) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.representation_complement` (proof elided · prova elidida)

```lean
private theorem representation_complement : π (1-r : core.toStarSubalgebra) =
    (1-A : GNSHilbert →L[ℂ] GNSHilbert) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.T_nonneg` (proof elided · prova elidida)

```lean
private theorem T_nonneg : 0 ≤ T := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.T_le_one` (proof elided · prova elidida)

```lean
private theorem T_le_one : T ≤ 1 := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.T_injective` (proof elided · prova elidida)

```lean
private theorem T_injective : Function.Injective T := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.T_complement_injective` (proof elided · prova elidida)

```lean
private theorem T_complement_injective : Function.Injective (1-T : GNSHilbert →L[ℂ] GNSHilbert) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.A_nonneg` (proof elided · prova elidida)

```lean
private theorem A_nonneg : 0 ≤ A := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.A_le_one` (proof elided · prova elidida)

```lean
private theorem A_le_one : A ≤ 1 := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.A_injective` (proof elided · prova elidida)

```lean
private theorem A_injective : Function.Injective A := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.A_complement_injective` (proof elided · prova elidida)

```lean
private theorem A_complement_injective : Function.Injective (1-A : GNSHilbert →L[ℂ] GNSHilbert) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.polar_flip` (proof elided · prova elidida)

```lean
private theorem polar_flip : antiunitaryConjugate (H := GNSHilbert) J T = 1-T := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.T_commutes_left` (proof elided · prova elidida)

```lean
private theorem T_commutes_left (t : ℝ) : Commute T (L t) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.T_commutes_A` (proof elided · prova elidida)

```lean
theorem T_commutes_A : Commute T A := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.right_commutes_A` (proof elided · prova elidida)

```lean
private theorem right_commutes_A (t : ℝ) : Commute (R t) A := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.B_commutes_left` (proof elided · prova elidida)

```lean
private theorem B_commutes_left (t : ℝ) : Commute B (L t) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.A_commutes_B` (proof elided · prova elidida)

```lean
theorem A_commutes_B : Commute A B := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.left_damped_phase` (proof elided · prova elidida)

```lean
private theorem left_damped_phase (t : ℝ) :
    L t * resolventDampingOperator (H := GNSHilbert) A =
      resolventPhaseOperator (H := GNSHilbert) A t := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.modular_implementation` (proof elided · prova elidida)

```lean
private theorem modular_implementation (t : ℝ) (x : GNSHilbert) :
    resolventImaginaryPower (H := GNSHilbert) T T_nonneg T_le_one
      T_injective T_complement_injective t x = L t (R (-t) x) := …
```

**theorem** `F1Fecho.CanonicalFockActualModularBalanceR6.actual_balance` (proof elided · prova elidida)

```lean
theorem actual_balance :
    let B := …
```

### `TGLExt.F1Fecho394.CanonicalFockActualPositiveTracePackageR2` · v406 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockActualPositiveTracePackageR2.lean)

> DECLARADO / UNCOMPILED CANDIDATE, R50, 2026-10-16.
> Ten-field positive trace package on the SAME PositiveInput and regular Fock core.
> Its value is definitionally the previously constructed inverseSupremum: neither
> an arbitrary new functional nor the dual-invariant unperturbed scalar weight.
> The shape follows V351RegularCoreTraceContract/Construction, but no SiteProfile
> is substituted for Fock. Normality is the internal IsLUB statement; positivity
> of that supremum is derived. Semifiniteness is the exact supremum over finite
> positive minorants. R49 supplies the square law on every bounded core element.
> All ten fields are filled from proved suppliers or the new concrete finiteness
> candidate. No trace, hreg, balance, or finiteness assumption is added.
> A nonzero finite positive element follows from semifiniteness and value(1)=top;
> there is no second special approximate-identity construction for this witness.
> This is ONLY the positive trace package. The separate total cyclic completion,
> PF and complete R7 acceptance are not asserted here. No zero extension occurs.
> Require both candidate builds, EXIT0 and all six public axiom reports.

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.AmbientHilbert`

```lean
private abbrev AmbientHilbert := RegularHilbert F1Rede.BosonicFock.F
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientNormedAddCommGroup`

```lean
private abbrev ambientNormedAddCommGroup : NormedAddCommGroup AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientInnerProductSpace`

```lean
private abbrev ambientInnerProductSpace : InnerProductSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientNormedSpace`

```lean
private abbrev ambientNormedSpace : NormedSpace ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientModule`

```lean
private abbrev ambientModule : Module ℂ AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientTopologicalSpace`

```lean
private abbrev ambientTopologicalSpace : TopologicalSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientUniformSpace`

```lean
private abbrev ambientUniformSpace : UniformSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientCompleteSpace`

```lean
private abbrev ambientCompleteSpace : CompleteSpace AmbientHilbert := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientStar`

```lean
private abbrev ambientStar : Star (AmbientHilbert →L[ℂ] AmbientHilbert) := inferInstance
```

**abbrev** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.ambientOrder`

```lean
private abbrev ambientOrder : PartialOrder (AmbientHilbert →L[ℂ] AmbientHilbert) :=
  ContinuousLinearMap.instLoewnerPartialOrder (𝕜 := ℂ) (E := AmbientHilbert)
```

**def** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.positiveSquare`

> Positive square of an element of the existing represented Fock core.

```lean
def positiveSquare (a : core.toStarSubalgebra) : PositiveInput :=
  ⟨star a.val*a.val,(star a*a).property,star_mul_self_nonneg a.val⟩
```

**theorem** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.value_faithful_zero` (proof elided · prova elidida)

```lean
private theorem value_faithful_zero (X : PositiveInput) : value X = 0 ↔ X = zero := …
```

**theorem** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.value_tracial` (proof elided · prova elidida)

```lean
theorem value_tracial (a : core.toStarSubalgebra) :
    value (positiveSquare a) = value (positiveSquare (star a)) := …
```

**theorem** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.positive_internal_isLUB_nonneg` (proof elided · prova elidida)

> Positivity follows from nonemptiness and the internal least upper bound.

```lean
theorem positive_internal_isLUB_nonneg
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → core.toStarSubalgebra) (S : core.toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hS : IsLUB (Set.range A) S) : 0 ≤ S := …
```

**theorem** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.value_normal_internal` (proof elided · prova elidida)

```lean
theorem value_normal_internal
    {ι : Type*} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → core.toStarSubalgebra) (S : core.toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A) (hS : IsLUB (Set.range A) S) :
    value ⟨S.val,S.property,positive_internal_isLUB_nonneg A S hpos hS⟩ =
      ⨆ i, value ⟨(A i).val,(A i).property,hpos i⟩ := …
```

**structure** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.PositiveTraceData`

> Positive trace contract on the original core; ten fields, as in V351.

```lean
structure PositiveTraceData where
  value : PositiveInput → ℝ≥0∞
  zero : value F1Fecho.CanonicalFockWeight.zero = 0
  additive : ∀ A B, value (add A B) = value A + value B
  homogeneous : ∀ (r : ℝ≥0) A, value (scale r A) = (r : ℝ≥0∞)*value A
  monotone : ∀ A B, A.val ≤ B.val → value A ≤ value B
  faithful : ∀ A, value A = 0 ↔ A = F1Fecho.CanonicalFockWeight.zero
  normal : ∀ {ι : Type u} [Preorder ι] [IsDirectedOrder ι] [Nonempty ι]
    (A : ι → core.toStarSubalgebra) (S : core.toStarSubalgebra)
    (hpos : ∀ i, 0 ≤ A i) (_hmono : Monotone A) (hS : IsLUB (Set.range A) S),
    value ⟨S.val,S.property,positive_internal_isLUB_nonneg A S hpos hS⟩ =
      ⨆ i, value ⟨(A i).val,(A i).property,hpos i⟩
  semifinite : ∀ A, value A =
    ⨆ (B : PositiveInput) (_ : B.val ≤ A.val) (_ : value B < ⊤), value B
  tracial : ∀ a, value (positiveSquare a) = value (positiveSquare (star a))
  dual_scaling : ∀ s A, value (positiveDual s A) =
    ENNReal.ofReal (Real.exp (-s))*value A
```

**def** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.actualPositiveTrace`

> Every property is supplied; this definition has no input assumption.

```lean
def actualPositiveTrace : PositiveTraceData.{u} where
  value := F1Fecho.CanonicalFockInverseSupremum.value
  zero := value_zero
  additive := value_add
  homogeneous := value_scale
  monotone := value_mono
  faithful := value_faithful_zero
  normal := value_normal_internal
  semifinite := value_finite_minorants
  tracial := value_tracial
  dual_scaling := value_dual
```

**theorem** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.actualPositiveTrace_value` (proof elided · prova elidida)

> The packaged value is exactly the old inverse supremum, with its normalization.

```lean
theorem actualPositiveTrace_value (X : PositiveInput) :
    actualPositiveTrace.{u}.value X = inverseSupremum fockFlow regularFockVacuum X.val := …
```

**theorem** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.exists_positive_finite` (proof elided · prova elidida)

> Semifiniteness and the already infinite unit give a finite nonzero positive value.

```lean
theorem exists_positive_finite : ∃ Y : PositiveInput, 0 < value Y ∧ value Y < ⊤ := …
```

**theorem** `F1Fecho.CanonicalFockActualPositiveTracePackageR2.actualPositiveTrace_unit_infinite` (proof elided · prova elidida)

> The same infinite-unit theorem rules out the identically-zero functional.

```lean
theorem actualPositiveTrace_unit_infinite : actualPositiveTrace.{u}.value one = ⊤ := …
```

