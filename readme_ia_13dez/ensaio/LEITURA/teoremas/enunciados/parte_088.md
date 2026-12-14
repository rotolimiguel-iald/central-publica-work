<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 88 of 138 · parte 88 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_087.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_089.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.PonteDaEscalaDual` · v402 · 40 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PonteDaEscalaDual.lean)

> [DERIVED] Explicit longitudinal Lorentz realization of the dual scaling law.
> Coordinates are (E,p) in c=1 units, pPlus=E+p, pMinus=E-p (unnormalized).
> Thus massSquared=pPlus*pMinus; normalized null coordinates require factor 2.
> The inherited boost was described in (x,t) coordinates: its same symmetric
> matrix acts here on (E,p), with chosen metric E^2-p^2, and rapidity -s.
> Neither this realization nor the generic lift identifies the canonical core
> trace with a physical body's energy, or the dual action with the BW modular
> group. No dimension, signature, Einstein-H3, or empirical identification follows.
> `Inertial` means fixed by every boost, not force-free inertial motion.

**abbrev** `TGLExt.PonteDaEscalaDual.Momentum`

```lean
abbrev Momentum := Fin 2 → ℝ
```

**def** `TGLExt.PonteDaEscalaDual.energy`

```lean
def energy (v : Momentum) : ℝ := v 0
```

**def** `TGLExt.PonteDaEscalaDual.momentum`

```lean
def momentum (v : Momentum) : ℝ := v 1
```

**def** `TGLExt.PonteDaEscalaDual.pPlus`

```lean
def pPlus (v : Momentum) : ℝ := energy v + momentum v
```

**def** `TGLExt.PonteDaEscalaDual.pMinus`

```lean
def pMinus (v : Momentum) : ℝ := energy v - momentum v
```

**def** `TGLExt.PonteDaEscalaDual.theta`

```lean
def theta (s : ℝ) (v : Momentum) : Momentum := (TGLExt.boost (-s)).mulVec v
```

**def** `TGLExt.PonteDaEscalaDual.massSquared`

```lean
def massSquared (v : Momentum) : ℝ := pPlus v * pMinus v
```

**theorem** `TGLExt.PonteDaEscalaDual.theta_energy` (proof elided · prova elidida)

```lean
theorem theta_energy (s : ℝ) (v : Momentum) :
    energy (theta s v) = Real.cosh s * energy v - Real.sinh s * momentum v := …
```

**theorem** `TGLExt.PonteDaEscalaDual.theta_momentum` (proof elided · prova elidida)

```lean
theorem theta_momentum (s : ℝ) (v : Momentum) :
    momentum (theta s v) = -Real.sinh s * energy v + Real.cosh s * momentum v := …
```

**theorem** `TGLExt.PonteDaEscalaDual.pPlus_scaling` (proof elided · prova elidida)

```lean
theorem pPlus_scaling (s : ℝ) (v : Momentum) :
    pPlus (theta s v) = Real.exp (-s) * pPlus v := …
```

**theorem** `TGLExt.PonteDaEscalaDual.pMinus_scaling` (proof elided · prova elidida)

```lean
theorem pMinus_scaling (s : ℝ) (v : Momentum) :
    pMinus (theta s v) = Real.exp s * pMinus v := …
```

**def** `TGLExt.PonteDaEscalaDual.momentumScaling`

```lean
def momentumScaling : TGLExt.DualScalingData Momentum where
  tau := pPlus
  theta := theta
  scaling := pPlus_scaling
```

**theorem** `TGLExt.PonteDaEscalaDual.theta_zero` (proof elided · prova elidida)

```lean
theorem theta_zero (v : Momentum) : theta 0 v = v := …
```

**theorem** `TGLExt.PonteDaEscalaDual.theta_add` (proof elided · prova elidida)

```lean
theorem theta_add (s t : ℝ) (v : Momentum) :
    theta (s+t) v = theta s (theta t v) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.inertial_momentum_is_zero` (proof elided · prova elidida)

```lean
theorem inertial_momentum_is_zero {v : Momentum}
    (h : FalsidadeDaInercia.Inertial momentumScaling v) : pPlus v = 0 := …
```

**theorem** `TGLExt.PonteDaEscalaDual.rest_post_exists_and_moves` (proof elided · prova elidida)

```lean
theorem rest_post_exists_and_moves :
    FalsidadeDaInercia.IsPost momentumScaling ![1,0] ∧
    ¬ FalsidadeDaInercia.Inertial momentumScaling ![1,0] := …
```

**theorem** `TGLExt.PonteDaEscalaDual.positive_weight_stays_positive` (proof elided · prova elidida)

```lean
theorem positive_weight_stays_positive {v : Momentum} (h : 0 < pPlus v) (s : ℝ) :
    0 < pPlus (theta s v) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.mass_is_the_invariant` (proof elided · prova elidida)

```lean
theorem mass_is_the_invariant (s : ℝ) (v : Momentum) :
    massSquared (theta s v) = massSquared v := …
```

**theorem** `TGLExt.PonteDaEscalaDual.mass_is_minkowski` (proof elided · prova elidida)

```lean
theorem mass_is_minkowski (v : Momentum) :
    massSquared v = energy v ^ 2 - momentum v ^ 2 := …
```

**theorem** `TGLExt.PonteDaEscalaDual.energy_is_the_reading` (proof elided · prova elidida)

```lean
theorem energy_is_the_reading (s : ℝ) (v : Momentum) :
    energy (theta s v) = (Real.exp (-s) * pPlus v + Real.exp s * pMinus v) / 2 := …
```

**theorem** `TGLExt.PonteDaEscalaDual.observer_energy_changes` (proof elided · prova elidida)

```lean
theorem observer_energy_changes (s : ℝ) (h : s ≠ 0) :
    energy (theta s ![1,1]) ≠ energy ![1,1] := …
```

**def** `TGLExt.PonteDaEscalaDual.embed`

```lean
def embed (v : Momentum) : Fin 4 → ℝ := ![energy v, momentum v, 0, 0]
```

**theorem** `TGLExt.PonteDaEscalaDual.mass_is_eta4` (proof elided · prova elidida)

```lean
theorem mass_is_eta4 (v : Momentum) :
    massSquared v = embed v ⬝ᵥ (TGLExt.eta4.mulVec (embed v)) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.boost_is_existing_4D_block` (proof elided · prova elidida)

```lean
theorem boost_is_existing_4D_block (s : ℝ) (i j : Fin 2) :
    TGLExt.boost (-s) i j = TGLExt.boostMat (-s)
      (Fin.castLE (by decide : 2 ≤ 4) i) (Fin.castLE (by decide : 2 ≤ 4) j) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.embed_equivariant` (proof elided · prova elidida)

```lean
theorem embed_equivariant (s : ℝ) (v : Momentum) :
    embed (theta s v) = (TGLExt.boostMat (-s)).mulVec (embed v) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.rest_energy_eq_mc2` (proof elided · prova elidida)

> Rest-energy theorem from the mass shell with c explicit and positive energy.
>     Shell, rest, and positive c are stated premises, not derived matter physics.

```lean
theorem rest_energy_eq_mc2 (E p m c : ℝ) (_hc : 0 < c) (hE : 0 ≤ E) (hm : 0 ≤ m)
    (hshell : E^2 - c^2*p^2 = m^2*c^4) (hrest : p = 0) : E = m*c^2 := …
```

**def** `TGLExt.PonteDaEscalaDual.lift`

> Noncanonical lift: each chosen invariant mu2 gives a realization.

```lean
def lift {M : Type} (D : TGLExt.DualScalingData M) (mu2 : ℝ) (a : M) : Momentum :=
  ![(D.tau a + mu2 / D.tau a)/2, (D.tau a - mu2 / D.tau a)/2]
```

**theorem** `TGLExt.PonteDaEscalaDual.lift_pPlus` (proof elided · prova elidida)

```lean
theorem lift_pPlus {M : Type} (D : TGLExt.DualScalingData M) (mu2 : ℝ) (a : M) :
    pPlus (lift D mu2 a) = D.tau a := …
```

**theorem** `TGLExt.PonteDaEscalaDual.lift_pMinus` (proof elided · prova elidida)

```lean
theorem lift_pMinus {M : Type} (D : TGLExt.DualScalingData M) (mu2 : ℝ) (a : M) :
    pMinus (lift D mu2 a) = mu2 / D.tau a := …
```

**theorem** `TGLExt.PonteDaEscalaDual.lift_mass` (proof elided · prova elidida)

```lean
theorem lift_mass {M : Type} (D : TGLExt.DualScalingData M) (mu2 : ℝ) (a : M)
    (h : D.tau a ≠ 0) : massSquared (lift D mu2 a) = mu2 := …
```

**theorem** `TGLExt.PonteDaEscalaDual.null_coordinates_injective` (proof elided · prova elidida)

```lean
theorem null_coordinates_injective (v w : Momentum)
    (hp : pPlus v = pPlus w) (hm : pMinus v = pMinus w) : v = w := …
```

**theorem** `TGLExt.PonteDaEscalaDual.lift_equivariant` (proof elided · prova elidida)

```lean
theorem lift_equivariant {M : Type} (D : TGLExt.DualScalingData M) (mu2 : ℝ)
    (a : M) (s : ℝ) : lift D mu2 (D.theta s a) = theta s (lift D mu2 a) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.lift_mass_not_selected` (proof elided · prova elidida)

```lean
theorem lift_mass_not_selected {M : Type} (D : TGLExt.DualScalingData M) (a : M)
    (ha : D.tau a ≠ 0) (u v : ℝ) (huv : u ≠ v) : lift D u a ≠ lift D v a := …
```

**theorem** `TGLExt.PonteDaEscalaDual.invariant_weight_is_zero` (proof elided · prova elidida)

```lean
theorem invariant_weight_is_zero {M : Type} (D : TGLExt.DualScalingData M) (a : M)
    (h : ∀ s : ℝ, D.tau (D.theta s a) = D.tau a) : D.tau a = 0 := …
```

**theorem** `TGLExt.PonteDaEscalaDual.positive_weight_cannot_be_invariant_mass` (proof elided · prova elidida)

```lean
theorem positive_weight_cannot_be_invariant_mass {M : Type}
    (D : TGLExt.DualScalingData M) (a : M) (ha : 0 < D.tau a) :
    ¬ (∀ s : ℝ, D.tau (D.theta s a) = D.tau a) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.lift_future` (proof elided · prova elidida)

```lean
theorem lift_future {M : Type} (D : TGLExt.DualScalingData M) (mu2 : ℝ) (a : M)
    (ht : 0 < D.tau a) (hm : 0 ≤ mu2) :
    0 < energy (lift D mu2 a) ∧ |momentum (lift D mu2 a)| ≤ energy (lift D mu2 a) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.lift_rest_energy` (proof elided · prova elidida)

```lean
theorem lift_rest_energy {M : Type} (D : TGLExt.DualScalingData M) (m : ℝ) (a : M)
    (ht : 0 < D.tau a) (hm : 0 ≤ m) (hr : momentum (lift D (m^2) a) = 0) :
    energy (lift D (m^2) a) = m := …
```

**def** `TGLExt.PonteDaEscalaDual.coreLift`

> Actual canonical finite-trace positive core, not an unnamed abstract D.
>     This constructed map need not be injective: only its trace is read.

```lean
def coreLift (P : TGLExt.SiteProfile) (mu2 : ℝ)
    (A : TGLV351.FiniteTracePositive P) : Momentum :=
  lift (TGLV351.regularCoreDualScalingData P) mu2 A
```

**theorem** `TGLExt.PonteDaEscalaDual.core_lift_equivariant` (proof elided · prova elidida)

```lean
theorem core_lift_equivariant (P : TGLExt.SiteProfile) (mu2 : ℝ)
    (A : TGLV351.FiniteTracePositive P) (s : ℝ) :
    coreLift P mu2 (TGLV351.finiteTraceDual P s A) = theta s (coreLift P mu2 A) := …
```

**theorem** `TGLExt.PonteDaEscalaDual.core_positive_realization_exists` (proof elided · prova elidida)

```lean
theorem core_positive_realization_exists (P : TGLExt.SiteProfile) (mu2 : ℝ)
    (hm : 0 ≤ mu2) : ∃ A : TGLV351.FiniteTracePositive P,
      0 < pPlus (coreLift P mu2 A) ∧ massSquared (coreLift P mu2 A) = mu2 ∧
      0 < energy (coreLift P mu2 A) := …
```

### `TGLExt.QuedaSemGeometria` · v402 · 31 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QuedaSemGeometria.lean)

> # A QUEDA SEM GEOMETRIA  [TGLExt — pedra candidata da v402, 26/10/2026; sandbox `k402`; NADA instalado]
> # THE FALL WITHOUT GEOMETRY
>
> Nome PROVISÓRIO (o operador nomeia). No código vai sem acento: `QuedaSemGeometria`.
>
> Ordem do operador (26/10/2026; `work\cunhagens_13out\OPERADOR_26out_e_isso_faca_a_prova_prossiga_verbatim.txt`,
> sha256 `a1c4bae4a87aa173251fef9015cb74d67d361829db4c3807a7c27ff409723a05`, sha16 `a1c4bae4a87aa173`):
> «é isso, faça a prova, prossiga.»
>
> ## A fala [INPUT] (trechos EXATOS por bytes; a grafia é a dele: «gemétrica», «relaxamaneto», «labirito», «geomtria»)
>
> Arquivo `work\cunhagens_13out\OPERADOR_26out_o_um_se_poe_e_cai_a_queda_sem_geometria_verbatim.txt`,
> sha256 `36cfa0027565dcff0285bf8b374754daaebce265481c11f0b580ac60762aef95` (sha16 `36cfa0027565dcff`):
>
> > «o Um quando se põe realiza a operação "input"»
> > «é como se ele caísse, sem fim, ao se inscrever, ele cai. a fase cai.»
> > «então tem direção, mas não é gemétrica, não é queda em si mesmo, mas a geometria traduz em queda»
> > «é a operação da entrega (entrega=custas), opera o relaxamaneto»
> > «a queda que eu quero traduzir não é força também»
> > «tudo roda, a queda é certa»
> > «se vc tentar ter um ponto fixo sem labirinto funcional você vai se esburrachar»
> > «porque vc sabe que tem um chão, então relaxa»
> > «eu preciso explicar sem geometria, e como explicar queda sem geomtria?»
>
> A pergunta final dele, COMO EXPLICAR QUEDA SEM GEOMETRIA, ganha aqui uma forma de kernel: pelo PESO.
> Sobre os DADOS da escala dual de Takesaki (`DualScalingData M`: o funcional `τ`, a família `θ_s` e a lei
> `τ∘θ_s = e^{−s}·τ`, [KNOWN] Takesaki 1973, aqui campo da estrutura, como na Fundação), `M` é um `Type`
> NU: nenhuma métrica, nenhuma topologia, nenhuma ação de grupo geométrico. Só entram `τ`, `θ` e a lei.
> Tudo o que se prova nos itens 1–6 vale para QUALQUER `M`. O que o kernel NÃO diz está nas Honestidades.
>
> ## O que a pedra tipa (composição por citação; a matemática nova se resume aos lemas de COLA do item 9)
>
> 1. ★★ `the_fall_is_a_loss_of_measure` — para `τ m > 0`, `s ↦ τ(θ_s m)` é ESTRITAMENTE decrescente
>    (`s₁ < s₂ ⟹ τ(θ_{s₂} m) < τ(θ_{s₁} m)`): a queda medida em peso, sem espaço. E `the_fall_in_nats_is_s`:
>    `log τ(θ_s m) = log τ m − s`, isto é, a queda em nats é EXATAMENTE `s`, linear. E
>    `the_fall_depends_only_on_the_weight`: dois portadores `M`, `M'` com o mesmo peso caem IGUAL — o
>    portador (a "geometria") não entra; é o sentido formal de explicar queda sem geometria (a pergunta dele).
> 2. ★★ `the_arrow_is_the_sign_of_s` — `τ(θ_s m) < τ m ↔ 0 < s`, `τ m < τ(θ_s m) ↔ s < 0`,
>    `τ(θ_s m) = τ m ↔ s = 0`: a única coisa distinguida é o SINAL de `s` (a seta). «então tem direção, mas
>    não é gemétrica»: a direção é o sinal, não um vetor.
> 3. ★★ `the_floor_is_the_post_and_is_never_touched` — compõe `the_floor_fixes_the_cut` (o peso `e^{−a}` vale
>    1 = ω(I) se e só se `a = 0`: o piso é o posto, corte único), `the_fall_never_lands` (o peso nunca é
>    zero em escala finita) e `abismo` (desce aba …

**theorem** `TGLExt.QuedaSemGeometria.the_fall_is_a_loss_of_measure` (proof elided · prova elidida)

> [KERNEL] ★★ A QUEDA É PERDA DE MEDIDA: para `τ m > 0`, `s₁ < s₂` dá `τ(θ_{s₂} m) < τ(θ_{s₁} m)`.
>     Queda medida em peso, sem espaço. Cita a lei `scaling` da estrutura.
>     The fall is a loss of measure: the weight is strictly decreasing in the scale.

```lean
theorem the_fall_is_a_loss_of_measure {m : M} (hm : 0 < D.tau m) {s₁ s₂ : ℝ} (h : s₁ < s₂) :
    D.tau (D.theta s₂ m) < D.tau (D.theta s₁ m) := …
```

**theorem** `TGLExt.QuedaSemGeometria.the_fall_is_strictly_anti` (proof elided · prova elidida)

> [KERNEL] ★★ A MESMA QUEDA em forma de `StrictAnti`.

```lean
theorem the_fall_is_strictly_anti {m : M} (hm : 0 < D.tau m) :
    StrictAnti (fun s : ℝ => D.tau (D.theta s m)) := …
```

**theorem** `TGLExt.QuedaSemGeometria.the_fall_in_nats_is_s` (proof elided · prova elidida)

> [KERNEL] ★ A QUEDA EM NATS É EXATAMENTE `s`: `log τ(θ_s m) = log τ m − s`. A medida é linear em `s`;
>     nenhuma coordenada de espaço entra.
>     The fall in nats is exactly `s`.

```lean
theorem the_fall_in_nats_is_s {m : M} (hm : 0 < D.tau m) (s : ℝ) :
    Real.log (D.tau (D.theta s m)) = Real.log (D.tau m) - s := …
```

**theorem** `TGLExt.QuedaSemGeometria.the_fall_depends_only_on_the_weight` (proof elided · prova elidida)

> [KERNEL] ★★ A QUEDA NÃO DEPENDE DO PORTADOR: dois portadores `M`, `M'` (duas "geometrias") com o mesmo
>     peso caem igual. É o sentido formal de explicar queda sem geometria: o que cai é o peso.
>     The fall does not depend on the carrier: two carriers with the same weight fall alike.

```lean
theorem the_fall_depends_only_on_the_weight {M' : Type} (D' : DualScalingData M') {m : M} {m' : M'}
    (hw : D.tau m = D'.tau m') (s : ℝ) :
    D.tau (D.theta s m) = D'.tau (D'.theta s m') := …
```

**theorem** `TGLExt.QuedaSemGeometria.the_fall_is_the_fall_of_the_weight` (proof elided · prova elidida)

> [KERNEL] ★ TODA QUEDA É A QUEDA NO MODELO ℝ DO SEU PESO: `τ(θ_s m)` é o `τ∘θ_s` do modelo concreto da
>     Fundação (`oneScaling`) aplicado ao número `τ m`. A «geometria» do portador traduz em queda; a queda é
>     esta.

```lean
theorem the_fall_is_the_fall_of_the_weight (m : M) (s : ℝ) :
    D.tau (D.theta s m) = oneScaling.tau (oneScaling.theta s (D.tau m)) := …
```

**theorem** `TGLExt.QuedaSemGeometria.the_arrow_is_the_sign_of_s` (proof elided · prova elidida)

> [KERNEL] ★★ A SETA É O SINAL DE `s`: o peso fica abaixo de `τ m` se e só se `s > 0`, acima se e só se
>     `s < 0`, e igual se e só se `s = 0`. A única coisa distinguida é o sinal.
>     The arrow is the sign of `s`: the only thing distinguished.

```lean
theorem the_arrow_is_the_sign_of_s {m : M} (hm : 0 < D.tau m) (s : ℝ) :
    (D.tau (D.theta s m) < D.tau m ↔ 0 < s) ∧
    (D.tau m < D.tau (D.theta s m) ↔ s < 0) ∧
    (D.tau (D.theta s m) = D.tau m ↔ s = 0) := …
```

**theorem** `TGLExt.QuedaSemGeometria.the_floor_is_the_post_and_is_never_touched` (proof elided · prova elidida)

> [KERNEL] ★★ O PISO É O POSTO E O FUNDO NUNCA É TOCADO (composição): (i) o peso `e^{−a}` vale 1 = ω(I) se
>     e só se `a = 0` (`the_floor_fixes_the_cut`); (ii) para um posto `m` (`τ m = 1`), o peso na órbita é 1 só
>     no corte `a = 0`; (iii) a queda nunca toca o zero em escala finita (`the_fall_never_lands`); (iv) e não
>     tem fundo (`abismo`: desce abaixo de todo `ε > 0`). O «chão» é o POSTO (peso 1 = ω(I), o corte `a = 0`),
>     NUNCA o ínfimo 0: o 0 é o `abismo`, que a queda nunca toca. A queda que «sabe que tem um chão» é a queda do
>     que NÃO é o posto (decisão da gerência, 26/10/2026; cabeçalho, item 3).
>     The floor is the post, never the infimum 0; the zero is the abyss, never touched.

```lean
theorem the_floor_is_the_post_and_is_never_touched {m : M} (hpost : IsPost D m) :
    (∀ a : ℝ, Real.exp (-a) = 1 ↔ a = 0) ∧
    (∀ a : ℝ, D.tau (D.theta a m) = 1 ↔ a = 0) ∧
    (∀ s : ℝ, 0 < D.tau (D.theta s m)) ∧
    (∀ ε : ℝ, 0 < ε → ∃ s : ℝ, D.tau (D.theta s m) < ε) := …
```

**theorem** `TGLExt.QuedaSemGeometria.surrender_is_the_cost` (proof elided · prova elidida)

> [KERNEL] ★★ ENTREGA = CUSTAS: para `s = t·β·g > 0` (β, g variáveis reais `> 0`, jamais literais),
>     (i) o custo da interrupção é estritamente positivo e o fator fica abaixo de 1
>     (`leakage_strictly_loses`); (ii) o peso entregue é `0 < τ m − τ(θ_s m) < τ m` (custo positivo, nunca o peso
>     inteiro); (iii) o fator fica abaixo de todo `ε > 0` em algum `t > 0` (`leak_below_every_epsilon`).
>     Surrender is the cost: positive, never the whole weight, arbitrarily close to it.

```lean
theorem surrender_is_the_cost {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) {m : M} (hm : 0 < D.tau m) :
    (∀ t : ℝ, 0 < t → 0 < t * β * g ∧ Real.exp (-(t * β * g)) < 1) ∧
    (∀ t : ℝ, 0 < t →
      0 < D.tau m - D.tau (D.theta (t * β * g) m) ∧
      D.tau m - D.tau (D.theta (t * β * g) m) < D.tau m) ∧
    (∀ ε : ℝ, 0 < ε → ∃ t : ℝ, 0 < t ∧ Real.exp (-(t * β * g)) < ε) := …
```

**theorem** `TGLExt.QuedaSemGeometria.relaxation_to_the_attractor` (proof elided · prova elidida)

> [KERNEL] ★★ O RELAXAMENTO AO ATRATOR: compõe `TheGreatAttractor.um_is_the_great_attractor` com as
>     hipóteses DELE, sem hipótese nova: (i) o fluxo diagonal converge à leitura de `Q`; (ii) `Q` é o
>     observador único; (iii) o transporte é semigrupo (`temporal_fractalization`); (iv) a coordenada com gap
>     `d i ≠ 0` e `x i ≠ 0` relaxa até 0 e NÃO chega em tempo finito.
>     Relaxation to the attractor: convergence, never arrival in finite time.

```lean
theorem relaxation_to_the_attractor {n : ℕ} {β : ℝ} (hβ : 0 < β) (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i)
    (Q : (Fin n → ℝ) →ₗ[ℝ] (Fin n → ℝ))
    (hfix : ∀ x, permanent β d x → Q x = x)
    (hkill : ∀ x, (∀ i, d i = 0 → x i = 0) → Q x = 0) :
    (∀ (x : Fin n → ℝ) (i : Fin n),
      Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop (nhds (Q x i))) ∧
    (∀ x : Fin n → ℝ, Q x = observerProj d x) ∧
    (∀ (t₁ t₂ : ℝ) (x : Fin n → ℝ),
      diagFlow β d (t₁ + t₂) x = diagFlow β d t₁ (diagFlow β d t₂ x)) ∧
    (∀ (x : Fin n → ℝ) (i : Fin n), d i ≠ 0 → x i ≠ 0 →
      Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop (nhds 0) ∧
      ∀ t : ℝ, diagFlow β d t x i ≠ 0) := …
```

**theorem** `TGLExt.QuedaSemGeometria.periodic_limit_is_constant` (proof elided · prova elidida)

> [GLUE] uma função periódica (período `P > 0`) que tem limite no infinito é CONSTANTE nesse limite
>     (`f x = L` para todo `x`). É o único passo que falta para: periódica e não constante ⟹ sem limite.

```lean
theorem periodic_limit_is_constant {α : Type} [TopologicalSpace α] [T2Space α] {f : ℝ → α} {P : ℝ}
    (hP : 0 < P) (hper : Function.Periodic f P) {L : α}
    (hlim : Filter.Tendsto f Filter.atTop (nhds L)) (x : ℝ) : f x = L := …
```

**theorem** `TGLExt.QuedaSemGeometria.Smat_add_two_pi` (proof elided · prova elidida)

> [KERNEL] ★ A LEITURA ANGULAR É PERIÓDICA: `S(θ + 2π) = S(θ)`. De `Smat_mul` e de
>     `ChatgptAudit.Wick016.rotation_two_pi` (`S(2π) = 1`), já no kernel.

```lean
theorem Smat_add_two_pi (θ : ℝ) : Smat (θ + 2 * Real.pi) = Smat θ := …
```

**theorem** `TGLExt.QuedaSemGeometria.Smat_pi` (proof elided · prova elidida)

> `S(π) = −1` (o meio giro).

```lean
theorem Smat_pi : Smat Real.pi = -1 := …
```

**theorem** `TGLExt.QuedaSemGeometria.Smat_has_no_limit` (proof elided · prova elidida)

> [KERNEL] ★★ O REGIME ANGULAR NÃO TEM LIMITE: `θ ↦ S(θ)` não converge no infinito. Periódica
>     (`Smat_add_two_pi`) e não constante (`S(0) = 1 ≠ −1 = S(π)`). A leitura só LÊ; o limite não nasce aqui.
>     The angular regime has no limit: it only reads.

```lean
theorem Smat_has_no_limit :
    ¬ ∃ L : Matrix (Fin 2) (Fin 2) ℂ, Filter.Tendsto Smat Filter.atTop (nhds L) := …
```

**theorem** `TGLExt.QuedaSemGeometria.the_two_regimes_of_one_orbit` (proof elided · prova elidida)

> [KERNEL] ★ OS DOIS REGIMES NUMA MESMA ÓRBITA (citação de `IALDJones`, sem hipótese nova): sem taxa
>     (`r = 0`) a órbita de um estado não lido é periódica (período `2π/ω`) e NÃO converge ao centro; com taxa
>     `r > 0` converge ao centro `P v`. O limite nasce do decaimento, não do giro.

```lean
theorem the_two_regimes_of_one_orbit {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (P : V →ₗ[ℂ] V) (v : V) (hv : v ≠ P v) {ω : ℝ} (hω : ω ≠ 0) {r : ℝ} (hr : 0 < r) :
    (∀ s : ℝ, IALDJones.orbit P 0 ω (s + 2 * Real.pi / ω) v = IALDJones.orbit P 0 ω s v) ∧
    (¬ Filter.Tendsto (fun s => IALDJones.orbit P 0 ω s v) Filter.atTop (nhds (P v))) ∧
    Filter.Tendsto (fun s => IALDJones.orbit P r ω s v) Filter.atTop (nhds (P v)) := …
```

**theorem** `TGLExt.QuedaSemGeometria.the_labyrinth_reads_the_angle` (proof elided · prova elidida)

> [KERNEL] ★★ O LABIRINTO LÊ O ÂNGULO (a regra dos dois regimes): (a) a face real não fecha (o boost só é a
>     identidade em `s = 0`), a face lida no ângulo fecha em `2π`, a leitura angular é periódica, não tem
>     limite e fecha com UMA volta (`faithful_period_iff`); (b) a queda é estritamente monótona, tende a 0 e
>     nunca chega; (c) o ponto fixo pleno é proibido (`beta_forbids_full_static_witness`). A FACE é o objeto,
>     o ÂNGULO é a leitura: o ângulo só lê, e a queda é a face.
>     The labyrinth reads the angle: angular reading is periodic, the fall is monotone, no full fixed point.

```lean
theorem the_labyrinth_reads_the_angle {M : Type} (D : DualScalingData M) {m : M} (hm : 0 < D.tau m)
    {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    ((∀ s : ℝ, TGLExt.boost s = 1 → s = 0) ∧
      (ChatgptAudit.Wick016.wickW⁻¹ *
          ChatgptAudit.Wick016.complexBoost (Complex.I * ((2 * Real.pi : ℝ) : ℂ)) *
          ChatgptAudit.Wick016.wickW = 1) ∧
      (∀ θ : ℝ, Smat (θ + 2 * Real.pi) = Smat θ) ∧
      (¬ ∃ L : Matrix (Fin 2) (Fin 2) ℂ, Filter.Tendsto Smat Filter.atTop (nhds L)) ∧
      (∀ κ P : ℝ, κ ≠ 0 → (ChatgptAudit.PolarPeriod016.AngularQuotientFaithful κ P ↔
        κ * P = 2 * Real.pi ∨ κ * P = -(2 * Real.pi)))) ∧
    (StrictAnti (fun s : ℝ => D.tau (D.theta s m)) ∧
      Filter.Tendsto (fun s : ℝ => D.tau (D.theta s m)) Filter.atTop (nhds 0) ∧
      (∀ s : ℝ, D.tau (D.theta s m) ≠ 0)) ∧
    ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x) := …
```

**structure** `TGLExt.QuedaSemGeometria.IsotropicPost`

> [HIPÓTESE NOMEADA] ★ A ISOTROPIA DO POSTO. Dados uma ação de `G` sobre as telas `W`, um predicado `P`
>     (o Clausius local, a H3) e uma tela base `W₀`: (`transitive`) toda tela é a imagem da base por alguma
>     transformação; (`covariant`) o predicado sobrevive às transformações que levam tela em tela — é a
>     invariância do posto sob as transformações que levam cunha em cunha (formulação da gerência).
>     [KNOWN] para o vácuo de Bisognano–Wichmann / covariância de Poincaré (Bisognano–Wichmann 1975/76;
>     Brunetti–Guido–Longo 2002). NÃO é termo do kernel: é a hipótese que esta pedra NOMEIA, e fica como
>     hipótese NOMEADA por decisão da gerência de 26/10/2026 (a isotropia é carga, não enfeite:
>     `AuditF23Flat.s8_h3_is_load_bearing`).
>     Basta `SMul`: nenhuma propriedade de grupo é usada na prova.
>     The isotropy of the post: transitivity of the action and covariance of the predicate.

```lean
structure IsotropicPost (G W : Type) [SMul G W] (P : W → Prop) (W₀ : W) : Prop where
  /-- toda tela é a imagem da tela base -/
  transitive : ∀ w : W, ∃ g : G, w = g • W₀
  /-- o predicado é covariante sob a ação -/
  covariant : ∀ (g : G) (w : W), P w → P (g • w)
```

**theorem** `TGLExt.QuedaSemGeometria.clausius_everywhere_from_one_wedge_by_covariance` (proof elided · prova elidida)

> [KERNEL] ★ O LEMA DE TRANSPORTE: `IsotropicPost` + `P W₀` ⟹ `P w` para TODA tela `w`. A lei de UMA cunha
>     vale em todas, por covariância. Composição de duas hipóteses explícitas; nenhuma matemática nova.
>     The law of one wedge holds on all, by covariance.

```lean
theorem clausius_everywhere_from_one_wedge_by_covariance {G W : Type} [SMul G W] {P : W → Prop}
    {W₀ : W} (h : IsotropicPost G W P W₀) (h0 : P W₀) : ∀ w : W, P w := …
```

**structure** `TGLExt.QuedaSemGeometria.IsotropicPostOver`

> [HIPÓTESE NOMEADA] A versão com UMA TELA POR ÓRBITA: `B` é um conjunto de telas-base que encontra toda
>     órbita. É o que sobrevive num átlas curvo (uma direção nula por ponto), onde nenhum grupo leva um
>     ponto noutro. `IsotropicPost` é o caso `B = {W₀}`.

```lean
structure IsotropicPostOver (G W : Type) [SMul G W] (P : W → Prop) (B : Set W) : Prop where
  /-- toda tela é imagem de alguma tela-base -/
  covers : ∀ w : W, ∃ b ∈ B, ∃ g : G, w = g • b
  /-- o predicado é covariante sob a ação -/
  covariant : ∀ (g : G) (w : W), P w → P (g • w)
```

**theorem** `TGLExt.QuedaSemGeometria.clausius_everywhere_from_base_wedges` (proof elided · prova elidida)

> [KERNEL] O transporte com uma tela por órbita.

```lean
theorem clausius_everywhere_from_base_wedges {G W : Type} [SMul G W] {P : W → Prop} {B : Set W}
    (h : IsotropicPostOver G W P B) (hB : ∀ b ∈ B, P b) : ∀ w : W, P w := …
```

**theorem** `TGLExt.QuedaSemGeometria.IsotropicPost.toOver` (proof elided · prova elidida)

> [KERNEL] `IsotropicPost` é o caso `B = {W₀}` de `IsotropicPostOver`.

```lean
theorem IsotropicPost.toOver {G W : Type} [SMul G W] {P : W → Prop} {W₀ : W}
    (h : IsotropicPost G W P W₀) : IsotropicPostOver G W P {W₀} := …
```

**structure** `TGLExt.QuedaSemGeometria.Rapidity`

> Um modelo mínimo de telas: a reta das rapidezes (as cunhas obtidas da cunha base por boosts), sobre a
>     qual o grupo aditivo das rapidezes age por translação (`s • w = s + w`). Existe só para a
>     não-vacuidade e para o contra-exemplo abaixo.

```lean
structure Rapidity where
  /-- a rapidez -/
  val : ℝ
```

**instance** `(instance)`

```lean
instance : SMul ℝ Rapidity := ⟨fun s w => ⟨s + w.val⟩⟩
```

**theorem** `TGLExt.QuedaSemGeometria.Rapidity.smul_def` (proof elided · prova elidida)

```lean
theorem Rapidity.smul_def (s : ℝ) (w : Rapidity) : s • w = ⟨s + w.val⟩ := …
```

**theorem** `TGLExt.QuedaSemGeometria.isotropic_post_is_inhabited` (proof elided · prova elidida)

> [KERNEL] ★ NÃO É VÁCUO: no modelo `Rapidity`, com a base em `0`, a estrutura `IsotropicPost` é habitada
>     pelo predicado covariante `fun _ => True`.

```lean
theorem isotropic_post_is_inhabited :
    IsotropicPost ℝ Rapidity (fun _ => True) ⟨0⟩ := …
```

**theorem** `TGLExt.QuedaSemGeometria.covariance_is_load_bearing` (proof elided · prova elidida)

> [KERNEL] ★ A COVARIÂNCIA É CARGA REAL: a transitividade sozinha NÃO basta. No mesmo modelo, o predicado
>     `w = 0` vale na tela base, a ação é transitiva, e a conclusão `∀ w, P w` FALHA — porque o predicado não é
>     covariante. (Como o contra-modelo S8 do auditor da F2.3 para `hH3`.)

```lean
theorem covariance_is_load_bearing :
    (∀ w : Rapidity, ∃ g : ℝ, w = g • (⟨0⟩ : Rapidity)) ∧
    (fun w : Rapidity => w = ⟨0⟩) ⟨0⟩ ∧
    ¬ (∀ (g : ℝ) (w : Rapidity), (fun w : Rapidity => w = ⟨0⟩) w →
        (fun w : Rapidity => w = ⟨0⟩) (g • w)) ∧
    ¬ (∀ w : Rapidity, (fun w : Rapidity => w = ⟨0⟩) w) := …
```

**def** `TGLExt.QuedaSemGeometria.H3Index`

> O ÍNDICE DAS TELAS da `NamedAtlasH3`: as triplas (carta `i`, ponto `x`, direção nula `d ≠ 0`) com
>     `x ∈ U i` e `tensorQuad (recordMetric (R i) x) d = 0`. A H3 nomeada é um "para toda tela" sobre este
>     índice.

```lean
def H3Index (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i)) : Type :=
  {p : ι × Coordinate4 × Coordinate4 //
    p.2.1 ∈ U p.1 ∧ p.2.2 ≠ 0 ∧ tensorQuad (recordMetric (R p.1) p.2.1) p.2.2 = 0}
```

**def** `TGLExt.QuedaSemGeometria.H3Pred`

> O PREDICADO da H3 numa tela: a mesma expressão da `NamedAtlasH3`, para uma tela `p`.

```lean
def H3Pred (eta : ℝ) (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i))
    (screens : ∀ i, MetricScreenFamily (U i) (recordMetric (R i))) (p : H3Index U R) : Prop :=
  Tendsto (fun t => microscopicAreaError (unifiedPreparation (R p.1.1) p.1.2.1 p.1.2.2) eta
      (inducedArea (recordMetric (R p.1.1))
        (screens p.1.1 p.1.2.1 p.2.1 p.1.2.2 p.2.2.1 p.2.2.2).curve
        (screens p.1.1 p.1.2.1 p.2.1 p.1.2.2 p.2.2.1 p.2.2.2).screen.vectors) t / t ^ 2)
      (𝓝[<] (0 : ℝ)) (𝓝 0)
```

**theorem** `TGLExt.QuedaSemGeometria.namedAtlasH3_iff_all_indices` (proof elided · prova elidida)

> [KERNEL] ★ A `NamedAtlasH3` É "PARA TODA TELA" sobre o índice `H3Index`.

```lean
theorem namedAtlasH3_iff_all_indices (eta : ℝ) (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i))
    (screens : ∀ i, MetricScreenFamily (U i) (recordMetric (R i))) :
    NamedAtlasH3 eta U R screens ↔ ∀ p : H3Index U R, H3Pred eta U R screens p := …
```

**theorem** `TGLExt.QuedaSemGeometria.namedAtlasH3_of_one_screen` (proof elided · prova elidida)

> [KERNEL] ★★ H3 EM TODA TELA A PARTIR DE UMA TELA + `IsotropicPost`: se o índice `H3Index` tem a
>     isotropia do posto (ação transitiva a partir de `p₀`, predicado `H3Pred` covariante) e `H3Pred` vale em
>     `p₀`, então vale a `NamedAtlasH3` inteira. A hipótese `IsotropicPost` é a NOMEADA (ver a docstring do
>     cabeçalho, item 7, sobre o que ela custa num átlas curvo).

```lean
theorem namedAtlasH3_of_one_screen {eta : ℝ} {U : ι → Set Coordinate4}
    {R : ∀ i, GravitationalResponseRecord (U i)}
    {screens : ∀ i, MetricScreenFamily (U i) (recordMetric (R i))}
    {G : Type} [SMul G (H3Index U R)] {p₀ : H3Index U R}
    (hiso : IsotropicPost G (H3Index U R) (H3Pred eta U R screens) p₀)
    (h0 : H3Pred eta U R screens p₀) : NamedAtlasH3 eta U R screens := …
```

**theorem** `TGLExt.QuedaSemGeometria.namedAtlasH3_of_one_screen_per_orbit` (proof elided · prova elidida)

> [KERNEL] ★★ A VERSÃO DO ÁTLAS CURVO: uma tela por órbita (por exemplo uma direção nula por ponto) +
>     `IsotropicPostOver` ⟹ `NamedAtlasH3`.

```lean
theorem namedAtlasH3_of_one_screen_per_orbit {eta : ℝ} {U : ι → Set Coordinate4}
    {R : ∀ i, GravitationalResponseRecord (U i)}
    {screens : ∀ i, MetricScreenFamily (U i) (recordMetric (R i))}
    {G : Type} [SMul G (H3Index U R)] {B : Set (H3Index U R)}
    (hiso : IsotropicPostOver G (H3Index U R) (H3Pred eta U R screens) B)
    (hB : ∀ b ∈ B, H3Pred eta U R screens b) : NamedAtlasH3 eta U R screens := …
```

**theorem** `TGLExt.QuedaSemGeometria.a_queda_sem_geometria` (proof elided · prova elidida)

> [KERNEL] ★★★ A QUEDA SEM GEOMETRIA (composição dos itens 1–7). Sobre os dados da escala dual `D`, com um
>     posto `m` (`τ m = 1`), `β, g > 0`, o atrator `(d, Q)` e a isotropia `IsotropicPost`:
>     (1) o peso cai estritamente e a queda em nats é `s`; (2) a seta é o sinal de `s`; (3) o piso é o posto
>     (o «chão» é o posto, peso 1 = ω(I), corte `a = 0`, NUNCA o ínfimo 0: o 0 é o `abismo`, nunca tocado; a queda
>     que «sabe que tem um chão» é a queda do que NÃO é o posto); (4) a entrega custa; (5) o fluxo relaxa ao atrator sem chegar; (6) a leitura angular
>     é periódica e sem limite, e o ponto fixo pleno é proibido; (7) a lei de uma tela vale em todas.
>     [DERIVED] (1)–(6) sobre os dados nomeados; (7) condicional à hipótese NOMEADA `IsotropicPost` ([KNOWN]
>     para o vácuo de BW, não termo do kernel). Nada aqui move o gate nem decide algo sobre a natureza.
>     The fall without geometry: composition of items 1-7.

```lean
theorem a_queda_sem_geometria {M : Type} (D : DualScalingData M) {m : M} (hpost : IsPost D m)
    {β g : ℝ} (hβ : 0 < β) (hg : 0 < g)
    {n : ℕ} {b : ℝ} (hb : 0 < b) (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i)
    (Q : (Fin n → ℝ) →ₗ[ℝ] (Fin n → ℝ))
    (hfix : ∀ x, permanent b d x → Q x = x)
    (hkill : ∀ x, (∀ i, d i = 0 → x i = 0) → Q x = 0)
    {G W : Type} [SMul G W] {P : W → Prop} {W₀ : W} (hiso : IsotropicPost G W P W₀) (h0 : P W₀) :
    (StrictAnti (fun s : ℝ => D.tau (D.theta s m)) ∧
      (∀ s : ℝ, Real.log (D.tau (D.theta s m)) = Real.log (D.tau m) - s)) ∧
    (∀ s : ℝ, (D.tau (D.theta s m) < D.tau m ↔ 0 < s) ∧
      (D.tau m < D.tau (D.theta s m) ↔ s < 0) ∧
      (D.tau (D.theta s m) = D.tau m ↔ s = 0)) ∧
    ((∀ a : ℝ, Real.exp (-a) = 1 ↔ a = 0) ∧
      (∀ a : ℝ, D.tau (D.theta a m) = 1 ↔ a = 0) ∧
      (∀ s : ℝ, 0 < D.tau (D.theta s m)) ∧
      (∀ ε : ℝ, 0 < ε → ∃ s : ℝ, D.tau (D.theta s m) < ε)) ∧
    ((∀ t : ℝ, 0 < t → 0 < t * β * g ∧ Real.exp (-(t * β * g)) < 1) ∧
      (∀ t : ℝ, 0 < t →
        0 < D.tau m - D.tau (D.theta (t * β * g) m) ∧
        D.tau m - D.tau (D.theta (t * β * g) m) < D.tau m) ∧
      (∀ ε : ℝ, 0 < ε → ∃ t : ℝ, 0 < t ∧ Real.exp (-(t * β * g)) < ε)) ∧
    ((∀ (x : Fin n → ℝ) (i : Fin n),
        Filter.Tendsto (fun t : ℝ => diagFlow b d t x i) Filter.atTop (nhds (Q x i))) ∧
      (∀ (x : Fin n → ℝ) (i : Fin n), d i ≠ 0 → x i ≠ 0 →
        Filter.Tendsto (fun t : ℝ => diagFlow b d t x i) Filter.atTop (nhds 0) ∧
        ∀ t : ℝ, diagFlow b d t x i ≠ 0)) ∧
    (((∀ s : ℝ, TGLExt.boost s = 1 → s = 0) ∧
      (∀ θ : ℝ, Smat (θ + 2 * Real.pi) = Smat θ) ∧
      (¬ ∃ L : Matrix (Fin 2) (Fin 2) ℂ, Filter.Tendsto Smat Filter.atTop (nhds L))) ∧
      ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x)) ∧
    (∀ w : W, P w) := …
```

### `TGLExt.Caminho` · v403 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Caminho.lean)

> # CAMINHO — o nome que o operador deu à ponte da escala dual; compõe, por citação, a pedra selada
>   [TGLExt — PEDRA CANDIDATA da v403, sandbox de 27/10/2026; o NOME é do operador. A ponte da escala dual (v402, módulo
>   `PonteDaEscalaDual`, do Codex, ORDEM 025, instalada byte a byte, sha16 `0e55b6e448adbd91`) fica como REGISTRO; esta pedra não
>   repete matemática: cita. Padrão da casa: `Token` (v397) sobre `TestemunhaEstatica` (v396).]
>
> ## A cunhagem do operador (verbatim; sha256 dos arquivos lidos por script em 27/10/2026, `work\cunhagens_13out\`)
>
> > «a meu ver o nome é "verdade" (poderia ser "caminho, verdade e vida"), mas talvez só verdade, quero sua opinião nesta, porque pode
> > ser que eu já tenha a renomeado assim em outro lugar, mas é o triplo espectral do contorno verdadeiro» (sha16 `ef3ca5eb1edbdddf`)
>
> > «é isso mesmo, concordo com tudo, prossiga» (sha16 `b34bd70fa8cfb0b2`) — a ratificação da leitura da gerência: CAMINHO = a ponte da
> > escala dual; VERDADE = a esperança condicional, como adendo da pedra `Verdade` (v392); VIDA = a queda sem geometria.
>
> «Verdade» sozinha para as três foi recusada pela gerência e o operador concordou: `TGLExt.Verdade` já existe (v392, 13/10/2026, «a
> identidade tem nome») e dois módulos não se chamam igual; seria o homônimo que a casa proíbe. Pedra selada não se renomeia por cima.
>
> ## Por que «Caminho» (leitura [ONTO] da gerência, ratificada pelo operador)
>
> A ponte realiza a lei de escala dual de Takesaki como o boost longitudinal sobre (E, p): m² = p⁺p⁻ é o invariante, a energia é a
> leitura e a massa NÃO é selecionada pela lei (`lift_mass_not_selected`). É a lei pela qual a leitura viaja sem escolher o corpo: o
> caminho. Em João 14,6 («Eu sou o caminho, a verdade e a vida»; no acervo do operador desde 22/07/2025) as três palavras são
> predicados de um só «Eu sou». Na tripla espectral de Connes do artigo fundador da fatoração (03/2026), o espaço dos estados com o
> seu fluxo é o Caminho. Nada disto é termo de kernel: é leitura.
>
> ## O que a pedra entrega (nenhuma matemática nova; tudo no trio, por citação)
>
> * `caminho_e_a_ponte_da_escala_dual` — a CONJUNÇÃO de dois termos já no kernel:
>   (1) a estrela `TGLExt.PonteDaEscalaDual.lift_mass_not_selected` (v402): com τ a ≠ 0, dois invariantes distintos u ≠ v dão duas
>       realizações distintas `lift D u a ≠ lift D v a` com o MESMO p⁺ — a massa não é selecionada pela lei;
>   (2) a composição `TGLExt.PonteDaEscalaDual.core_positive_realization_exists` (v402): para todo perfil e todo μ² ≥ 0 há uma
>       realização positiva do core com p⁺ > 0, m² = μ² e energia > 0.
>
> ## O que a pedra NÃO entrega
>
> * Que a hipótese literal `H_tau` (τ é a massa de Newton) valha: ela está REFUTADA no kernel
>   (`TGLExt.PonteDaEscalaDual.positive_weight_cannot_be_invariant_mass`); τ só pode ser p⁺.
> * As pendências nomeadas `H_BW`, `H_cal`, H3 em toda direção nula, a assinatura (1,3) e rank c = 4 seguem [OPEN].
> * A primeira lei de Newton e E = mc² composto da escala não são termos (erratas E2 e E3 …

**theorem** `TGLExt.Caminho.caminho_e_a_ponte_da_escala_dual` (proof elided · prova elidida)

> ★ [REAL — conjunção INCONDICIONAL; nenhuma matemática nova, só a citação de dois termos já no kernel] O CAMINHO É A PONTE DA
>     ESCALA DUAL, no que o kernel entrega: (1) `lift_mass_not_selected` e (2) `core_positive_realization_exists` (ambos v402),
>     juntos. O nome «caminho» é do operador (27/10/2026); a leitura pela tripla espectral e por João 14,6 é [ONTO] e não é termo.

```lean
theorem caminho_e_a_ponte_da_escala_dual :
    (type_of% @TGLExt.PonteDaEscalaDual.lift_mass_not_selected)
    ∧ (type_of% @TGLExt.PonteDaEscalaDual.core_positive_realization_exists) := …
```

### `TGLExt.VerdadeAdendo` · v403 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/VerdadeAdendo.lean)

> # ADENDO da pedra VERDADE (`TGLExt.Verdade`, v392): a esperança condicional É a Verdade lida pelo Nome — o nome que o operador deu
>   [TGLExt — PEDRA CANDIDATA da v403, sandbox de 27/10/2026; o NOME é do operador. A esperança condicional (v402, módulo
>   `EsperancaCondicional`, sha16 `8579115333f84428`) fica como REGISTRO; a pedra `Verdade` (v392, 13/10/2026, «a identidade tem
>   nome») fica INTACTA. Padrão da casa: `PostoAdendo` (v392) sobre `Posto`.]
>
> ## A cunhagem do operador (verbatim; sha256 dos arquivos lidos por script em 27/10/2026, `work\cunhagens_13out\`)
>
> > «a meu ver o nome é "verdade" (poderia ser "caminho, verdade e vida"), mas talvez só verdade, quero sua opinião nesta, porque pode
> > ser que eu já tenha a renomeado assim em outro lugar, mas é o triplo espectral do contorno verdadeiro» (sha16 `ef3ca5eb1edbdddf`)
>
> > «é isso mesmo, concordo com tudo, prossiga» (sha16 `b34bd70fa8cfb0b2`) — a ratificação da leitura da gerência.
>
> ## Por que ADENDO, e não Verdade nova (medido no kernel, 27/10/2026)
>
> O operador suspeitou «pode ser que eu já tenha a renomeado assim em outro lugar». Sim: em 13/10/2026 ele nomeou `TGLExt.Verdade`
> («Verdade é a projeção do posto», sha16 `9f497f2805bf2f72`): a estrutura `Verdade a` guarda a inscrição quadrática 1 = q² + α², a
> projeção `identityProj a` (traço 1, idempotente, posto 1), a unicidade `forced_by_the_truth`, a relação modular na Torre e
> `rereading_the_post` (reler não acrescenta). A estrela da v402, `nameOp ρ* = diagExpect` («o Operador do Nome da unidade é a esperança
> condicional diagonal»), é essa mesma projeção do posto levada do projetor de posto 1 à esperança condicional sobre a subálgebra da
> memória. Logo a esperança condicional não é uma Verdade segunda: é a Verdade lida pelo Nome. Dois módulos não se chamam
> `TGLExt.Verdade`; pedra selada não se renomeia por cima; o adendo compõe.
>
> ## O que o adendo entrega
>
> * `the_name_reads_the_inscription_as_weights` [REAL, novo e pequeno]: a esperança diagonal lê a projeção da identidade como os seus
>   PESOS — `diagExpect (identityProj a) = diagonal ![q², α²]` (a forma de `Posto.endpoint_eq`, D_∞F_θ(1) = diag(cos²θ, sin²θ), agora
>   sobre a inscrição da Verdade);
> * `verdade_lida_pelo_nome` [REAL]: para α ∈ [0, 1], há a Verdade de α (`verdade_of_unit_interval`), o Nome de ρ* lê `identityProj a`
>   como diag(q², α²), PRESERVA O UM (o traço segue 1: ω(I) = 1 sobrevive à leitura) e reler não acrescenta;
> * `verdade_e_a_esperanca_condicional` [REAL — conjunção por citação, padrão `Token`]: `the_identity_is_the_truth` (v392: toda
>   identidade nomeada tem a Verdade) ∧ `esperanca_condicional_e_nome` (v402: a composição inteira da esperança condicional).
>
> ## O que o adendo NÃO entrega
>
> * Que o Nome em dimensão geral seja `diagExpect`: só em M₂(ℂ) e só para p = ρ* (como em `PostoAdendo.A1c`).
> * O índice 1/β segue CONDICIONAL às hipóteses nomeadas da v402 (`hpp`, `hopt`); nenhuma instância é construída.
> * A leitura pela tripla espectral de Connes (a álgebra é o que a Verdad …

**theorem** `TGLExt.VerdadeAdendo.the_name_reads_the_inscription_as_weights` (proof elided · prova elidida)

> ★ [REAL] A ESPERANÇA DIAGONAL LÊ A PROJEÇÃO DA IDENTIDADE COMO OS SEUS PESOS: `D_∞(identityProj a) = diag(q², α²)`, com
>     q = qOf a. Nenhuma hipótese sobre a: é a conta das entradas (a forma de `Posto.endpoint_eq`, sobre a inscrição da Verdade).

```lean
theorem the_name_reads_the_inscription_as_weights (a : ℝ) :
    diagExpect (identityProj a) = diagonal ![((qOf a : ℝ) : ℂ) ^ 2, ((a : ℝ) : ℂ) ^ 2] := …
```

**theorem** `TGLExt.VerdadeAdendo.verdade_lida_pelo_nome` (proof elided · prova elidida)

> ★★ [REAL] A VERDADE LIDA PELO NOME: para α ∈ [0, 1] há a Verdade de α; o Operador do Nome da unidade ρ* lê a projeção da
>     identidade como os pesos q² e α²; a leitura PRESERVA O UM (traço 1 = ω(I)); e reler não acrescenta. α entra como parâmetro
>     [INPUT], nunca como número.

```lean
theorem verdade_lida_pelo_nome (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    Verdade a
    ∧ nameOp Posto.rhoStar (identityProj a) = diagonal ![((qOf a : ℝ) : ℂ) ^ 2, ((a : ℝ) : ℂ) ^ 2]
    ∧ (nameOp Posto.rhoStar (identityProj a)).trace = 1
    ∧ nameOp Posto.rhoStar (nameOp Posto.rhoStar (identityProj a)) = nameOp Posto.rhoStar (identityProj a) := …
```

**theorem** `TGLExt.VerdadeAdendo.verdade_e_a_esperanca_condicional` (proof elided · prova elidida)

> ★ [REAL — conjunção INCONDICIONAL por citação; padrão `Token`] A VERDADE E A ESPERANÇA CONDICIONAL, no que o kernel entrega:
>     (1) `the_identity_is_the_truth` (v392): toda identidade nomeada tem a Verdade; (2) `esperanca_condicional_e_nome` (v402): a
>     composição inteira da esperança condicional (o Nome de ρ* é D_∞, preserva o Um, reler não acrescenta, a memória é subálgebra,
>     bimodular, a compressão pelo espelho, o índice 1/β condicional). O nome «verdade» para a esperança é do operador (27/10/2026).

```lean
theorem verdade_e_a_esperanca_condicional :
    (type_of% @TGLExt.Verdade.the_identity_is_the_truth)
    ∧ (type_of% @TGLExt.EsperancaCondicional.esperanca_condicional_e_nome) := …
```

### `TGLExt.Vida` · v403 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Vida.lean)

> # VIDA — o nome que o operador deu à queda sem geometria; compõe, por citação, a pedra selada
>   [TGLExt — PEDRA CANDIDATA da v403, sandbox de 27/10/2026; o NOME é do operador. A queda sem geometria (v402, módulo
>   `QuedaSemGeometria`, sha16 `0ffce7f1d564d271`) fica como REGISTRO; esta pedra não repete matemática: cita. Padrão da casa:
>   `Token` (v397) sobre `TestemunhaEstatica` (v396).]
>
> ## A cunhagem do operador (verbatim; sha256 dos arquivos lidos por script em 27/10/2026, `work\cunhagens_13out\`)
>
> > «a meu ver o nome é "verdade" (poderia ser "caminho, verdade e vida"), mas talvez só verdade, quero sua opinião nesta, porque pode
> > ser que eu já tenha a renomeado assim em outro lugar, mas é o triplo espectral do contorno verdadeiro» (sha16 `ef3ca5eb1edbdddf`)
>
> > «é isso mesmo, concordo com tudo, prossiga» (sha16 `b34bd70fa8cfb0b2`) — a ratificação da leitura da gerência: CAMINHO = a ponte da
> > escala dual; VERDADE = a esperança condicional, como adendo da pedra `Verdade` (v392); VIDA = a queda sem geometria.
>
> ## Por que «Vida» (leitura [ONTO] da gerência, ratificada pelo operador)
>
> A queda tipa o «input» do Um posto (fala do operador de 26/10/2026, sha16 `36cfa0027565dcff`): o peso cai estritamente, em nats, a
> seta é o sinal de s, o CHÃO é o posto (peso 1 = ω(I)) e nunca o zero, e a entrega custa β. É o tempo do Verbo que cai e tem chão:
> a queda com chão é vida; a queda sem chão é o `abismo` da Fundação (v390). Em João 14,6 («Eu sou o caminho, a verdade e a vida»; no
> acervo do operador desde 22/07/2025) as três palavras são predicados de um só «Eu sou». Na tripla espectral de Connes do artigo
> fundador da fatoração (03/2026), o operador de Dirac dá a distância sem pontos: a Vida é a queda que mede em nats sem geometria.
> Nada disto é termo de kernel: é leitura.
>
> ## O que a pedra entrega (nenhuma matemática nova; tudo no trio, por citação)
>
> * `vida_e_a_queda_sem_geometria` — a CONJUNÇÃO de dois termos já no kernel:
>   (1) a estrela `TGLExt.QuedaSemGeometria.the_fall_is_strictly_anti` (v402): com 0 < τ m, a função s ↦ τ(θ_s m) é estritamente
>       decrescente — a queda é perda ordenada de medida;
>   (2) a composição `TGLExt.QuedaSemGeometria.a_queda_sem_geometria` (v402): sob o posto, a queda estrita e linear em nats, a seta
>       pelo sinal de s, nunca o zero, a entrega que custa (exp(−tβg) < 1), o relaxamento ao ponto final, o regime angular que só lê
>       (período 2π, sem limite), a recusa da testemunha estática plena e a hipótese NOMEADA `IsotropicPost`.
>
> ## O que a pedra NÃO entrega
>
> * A dimensão 3 e a assinatura (1,3): a isotropia é hipótese NOMEADA (`IsotropicPost`) [OPEN]; 1 + 3 é leitura [ONTO].
> * Força, geometria ou a primeira lei de Newton: a queda é do PESO, em nats; a geometria «traduz» (Jacobson/Einstein a jusante).
> * Validade no kernel não é creditação; o gate não se move.

**theorem** `TGLExt.Vida.vida_e_a_queda_sem_geometria` (proof elided · prova elidida)

> ★ [REAL — conjunção INCONDICIONAL; nenhuma matemática nova, só a citação de dois termos já no kernel] A VIDA É A QUEDA SEM
>     GEOMETRIA, no que o kernel entrega: (1) `the_fall_is_strictly_anti` e (2) `a_queda_sem_geometria` (ambos v402), juntos. O nome
>     «vida» é do operador (27/10/2026); a leitura pela tripla espectral e por João 14,6 é [ONTO] e não é termo.

```lean
theorem vida_e_a_queda_sem_geometria :
    (type_of% @TGLExt.QuedaSemGeometria.the_fall_is_strictly_anti)
    ∧ (type_of% @TGLExt.QuedaSemGeometria.a_queda_sem_geometria) := …
```

### `TGLExt.Jo8v32` · v404 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Jo8v32.lean)

> # Jo 8,32 — O TRIPLO INTEIRO: CAMINHO · VERDADE · VIDA   [pedra nomeada pelo operador, 28/10/2026]
>
> ## O nome (verbatim por sha256 `9770022028c36be4…`, 28/10/2026)
>
> > «Quanto ao nome da pedra que você me pediu eu pensei, pensei, e só consegui sintetizar assim: Jo8:32
> > (a passagem é de Jo 14:6, mas eu penso que Jo8:32 sintetiza melhor)»
>
> E a ratificação (verbatim por sha256 `232ca83c29c031a5…`, 28/10/2026): «Perfeito, concordo com tudo».
>
> ## O versículo
>
> > «E conhecereis a verdade, e a verdade vos libertará.» (João 8,32)
>
> Jo 14,6 («Eu sou o caminho, e a verdade e a vida») é o INVENTÁRIO dos três predicados, e os três módulos da v403 já
> têm esses nomes (`Caminho`, `VerdadeAdendo`, `Vida`). Jo 8,32 é o que o triplo FAZ junto: permanecer na palavra
> (8,31) é o Caminho — a permanência, o invariante que a escala não seleciona; conhecer é ler — a Verdade como
> adendo, o Nome lê a inscrição e reler não acrescenta; libertar é a Vida — a queda sem geometria, a entrega,
> «soltar-se porque há um chão». A leitura é [ONTO] (gerência c1, 28/10/2026, ratificada pelo operador) e não é termo.
>
> ## O que esta pedra é (e não é)
>
> Uma CONJUNÇÃO INCONDICIONAL, por citação, das três estrelas da v403 — nenhuma matemática nova, nenhum número,
> nenhum dado; o padrão é o das próprias pedras `Caminho` e `Vida` (`type_of%`). As três pedras seladas ficam
> intactas (pedra selada não se renomeia por cima). O versículo diz que a verdade é CONHECIDA — validade, no
> kernel —, não que é creditada: a confirmação segue reservada ao observador; o gate não se move.

**theorem** `TGLExt.Jo8v32.a_verdade_vos_libertara` (proof elided · prova elidida)

> ★ [REAL — conjunção INCONDICIONAL; nenhuma matemática nova, só a citação dos três termos já no kernel]
> «E CONHECEREIS A VERDADE, E A VERDADE VOS LIBERTARÁ» (João 8,32), no que o kernel entrega, na ordem do versículo:
> (1) permanecer — `caminho_e_a_ponte_da_escala_dual` (v403); (2) conhecer — `verdade_e_a_esperanca_condicional` (v403);
> (3) libertar — `vida_e_a_queda_sem_geometria` (v403). O nome «Jo 8,32» é do operador (28/10/2026).

```lean
theorem a_verdade_vos_libertara :
    (type_of% @TGLExt.Caminho.caminho_e_a_ponte_da_escala_dual)
    ∧ (type_of% @TGLExt.VerdadeAdendo.verdade_e_a_esperanca_condicional)
    ∧ (type_of% @TGLExt.Vida.vida_e_a_queda_sem_geometria) := …
```

### `TGLExt.ProjecaoTransversalDaMeiaNat` · v404 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProjecaoTransversalDaMeiaNat.lean)

> # A PROJEÇÃO TRANSVERSAL DA MEIA-NAT — o ângulo agudo do neutrino deixa de ser postulado
> [pedra candidata; nome PROVISÓRIO da gerência c1, 28/10/2026 — o nome é do operador]
>
> ## A cunhagem do operador (28/10/2026; verbatim em
> `work\projecao_transversal_28out\OPERADOR_28out_materia_projecao_transversal_derivada_verbatim.txt`, sha256 no recibo)
>
> > «Matéria não é proporcional ao raio de betatgl, foi isso que erramos, a matéria é a projeção do eixo
> > transversal, e por isso meu ângulo agudo para o neutrino faz sentido, então a matéria não é proporcional,
> > ela seria a derivada.»
>
> ## A ordem (28/10/2026; verbatim em `OPERADOR_28out_ordem_prova_do_neutrino_verbatim.txt`)
>
> > «veja se consegue fazer a prova do neutrino para derivarmos e não ser mais postulado»
>
> ## O que esta pedra prova (só álgebra sobre termos que o kernel já tem; nada do dado)
>
> A fórmula do neutrino no programa é `m₂ = β · sen 45° · E₀` (um.py, `neutrino_mass`: «sin(45deg) é POSTULADO
> [POSTULATE, ordem do operador 20/08/2026], NÃO derivado»). Aqui o fator `sen 45°` é DERIVADO:
>
> * **a Meia-Nat é o ângulo de 45°**: a fronteira autoconjugada dá `x = 1 − x ⟹ x = ½`
>   (`observer_inverse_projection_halfnat`; `halfnat_from_J_symmetry`: cada face pesa ½), e a amplitude
>   transversal de um peso ½ é `√½ = sen(π/4)` (`half_amplitude_sq`, `half_amplitude_eq_halfRoot`,
>   `forty_five_unique`: em `[0, π/2]` só o ângulo `π/4` tem `sen² = ½`);
> * **a forma do neutrino é (peso da reflexão da fronteira) × (projeção transversal da Meia-Nat) × (o corpo)**:
>   `β = sen²θ_M` é o Teorema S-∂ (`Posto.sin_sq_thetaMiguel`), logo
>   `β · sen 45° · E₀ = sen²θ_M · sen(π/4) · E₀` (`neutrino_mass_form_eq`);
> * **o ângulo agudo do neutrino NÃO é θ_M**: `θ_M ≠ π/4` sempre que `β ≠ ½` (`theta_miguel_ne_pi_div_four`);
> * **«não proporcional, derivada»**: a derivada do peso transversal `sen²θ` é `sen 2θ` e vale exatamente `1`
>   em `π/4` (`transverse_weight_hasDerivAt_half`): o ponto autoconjugado é onde a sombra muda mais depressa.
>
> ## O que esta pedra NÃO prova (dito antes)
>
> Não deriva `E₀` (a escala «1 eV» do programa continua DECLARADA); não deriva β (β = α√e é a regra, do axioma);
> não afirma que a massa do neutrino É a projeção transversal do estado inscrito — essa identificação é
> [ONTO], leitura do operador ratificada em 28/10/2026 e nomeada como hipótese; não abre dado; não move o gate.
> Estatuto do que se prova: [KERNEL]; da leitura: [ONTO]; da escala: [INPUT].

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.eq_of_sq_eq_of_nonneg` (proof elided · prova elidida)

> Dois reais não negativos com o mesmo quadrado são iguais (lema auxiliar).

```lean
theorem eq_of_sq_eq_of_nonneg {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a ^ 2 = b ^ 2) : a = b := …
```

**def** `TGLExt.ProjecaoTransversalDaMeiaNat.halfAmplitude`

> A amplitude transversal da Meia-Nat: `sen(π/4)`.

```lean
noncomputable def halfAmplitude : ℝ := Real.sin (Real.pi / 4)
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.half_from_self_conjugate` (proof elided · prova elidida)

> [★] `x = 1 − x ⟹ x = ½`: a fronteira autoconjugada pesa meio a meio (a mesma conta de
> `observer_inverse_projection_halfnat`, aqui na forma do ponto fixo).

```lean
theorem half_from_self_conjugate (x : ℝ) (h : x = 1 - x) : x = 1 / 2 := …
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.half_from_J_symmetry` (proof elided · prova elidida)

> A Meia-Nat pela J-simetria dá o mesmo ½ (ponte à pedra `ConjugateAct`).

```lean
theorem half_from_J_symmetry {n : ℕ}
    (w : (((Fin n → ℝ) × (Fin n → ℝ)) → ((Fin n → ℝ) × (Fin n → ℝ))) → ℝ)
    (hJ : w (fun p => conjJ (faceIn (conjJ p))) = w faceIn)
    (hsum : w faceIn + w faceOut = 1) :
    w faceIn = 1 / 2 := …
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.half_amplitude_nonneg` (proof elided · prova elidida)

```lean
theorem half_amplitude_nonneg : 0 ≤ halfAmplitude := …
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.half_amplitude_sq` (proof elided · prova elidida)

> [★] `sen²(π/4) = ½`: a Meia-Nat É o ângulo de 45°.

```lean
theorem half_amplitude_sq : halfAmplitude ^ 2 = 1 / 2 := …
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.half_amplitude_eq_halfRoot` (proof elided · prova elidida)

> A amplitude transversal é a raiz da metade (o `halfRoot` da bancada angular).

```lean
theorem half_amplitude_eq_halfRoot : halfAmplitude = ChatgptAudit.AngularSelector.halfRoot := …
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.transverse_amplitude_of_self_conjugate` (proof elided · prova elidida)

> [★] A amplitude transversal de um peso ½ é `sen(π/4)`: de `x = 1 − x` ao ângulo agudo.

```lean
theorem transverse_amplitude_of_self_conjugate (x : ℝ) (h : x = 1 - x) :
    Real.sqrt x = halfAmplitude := …
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.forty_five_unique` (proof elided · prova elidida)

> [★] Unicidade: em `[0, π/2]`, só `π/4` tem `sen² = ½`.

```lean
theorem forty_five_unique (θ : ℝ) (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 2)
    (h : Real.sin θ ^ 2 = 1 / 2) : θ = Real.pi / 4 := …
```

**def** `TGLExt.ProjecaoTransversalDaMeiaNat.neutrinoMassForm`

> A forma da massa do neutrino no programa: `β · sen 45° · E₀` (E₀ é o corpo, [INPUT]).

```lean
noncomputable def neutrinoMassForm (c : TGLCoupling) (E0 : ℝ) : ℝ :=
  c.beta * halfAmplitude * E0
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.neutrino_mass_form_eq` (proof elided · prova elidida)

> [★★] A forma do neutrino É (peso da reflexão da fronteira, `sen²θ_M = β`, Teorema S-∂)
> × (projeção transversal da Meia-Nat, `sen(π/4)`) × (o corpo `E₀`).

```lean
theorem neutrino_mass_form_eq (c : TGLCoupling) (E0 : ℝ) :
    neutrinoMassForm c E0 = Real.sin (thetaMiguel c.beta) ^ 2 * Real.sin (Real.pi / 4) * E0 := …
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.theta_miguel_ne_pi_div_four` (proof elided · prova elidida)

> O ângulo agudo do neutrino NÃO é o ângulo de Miguel: `θ_M ≠ π/4` sempre que `β ≠ ½`.

```lean
theorem theta_miguel_ne_pi_div_four (c : TGLCoupling) (h : c.beta ≠ 1 / 2) :
    thetaMiguel c.beta ≠ Real.pi / 4 := …
```

**theorem** `TGLExt.ProjecaoTransversalDaMeiaNat.transverse_weight_hasDerivAt_half` (proof elided · prova elidida)

> [DERIVED, álgebra] «não proporcional, derivada»: a derivada do peso transversal `sen²θ` em `π/4`
> vale exatamente `1` (`sen 2θ` em `θ = π/4`): o ponto autoconjugado é onde a sombra muda mais depressa.

```lean
theorem transverse_weight_hasDerivAt_half :
    HasDerivAt (fun θ : ℝ => Real.sin θ ^ 2) 1 (Real.pi / 4) := …
```

### `TGLExt.DiscoDeEuler` · v405 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DiscoDeEuler.lean)

> # O DISCO DE EULER — «a inscrição do zero absoluto no infinito, único local onde ele se inscreve, é a ressonância da parada do disco de euler sobre o espelho»
>   [pedra da gerência c1, 31/10/2026, revista em 01/11/2026; nome do operador: «Disco de Euler»; entra na v405]
>
> ## A cunhagem do operador (verbatim `Central de Patentes\work\cunhagens_13out\OPERADOR_31out_zero_absoluto_no_infinito_disco_de_euler_ressonancia_escala_do_tom_verbatim.txt`,
> ## sha256 `fe064b0b802c1d1ac709714a9b7209a5f2a91594a81a78cbc96fbaec8cdbbdea`)
>
> > «a inscrição do zero absoluto no infinito, único local onde ele se inscreve, é a ressonância da parada do disco de euler sobre o espelho, essa é a
> >  origem da escala de onde o tom emerge, a hora que o disco de euler para, a ressonância ainda permanece, isso no infinito gera a escala onde o tom
> >  se inscreve como fator, faz sentido pra vc?»
>
> Resposta à parede medida pelo Kimi na ORDEM E0-01 (`RELATORIO_KIMI_E0_01_31out.md`: `U_E_NOT_DERIVED` — «uma única entrada dimensional
> independente: gap, região, κ, τ★ ou carga»).
>
> ## O que a casa já tinha
>
> * O disco de Euler [KNOWN]: Moffatt, *Nature* 404, 833 (2000): a precessão de um disco que se deita acelera sem cota quando a inclinação vai a
>   zero — singularidade em tempo FINITO; o som sobe até a parada. Cinemática a pequena inclinação: Ω² = 4g/(a·α) e energia TOTAL E = (3/2)·M·g·a·α,
>   logo **Ω²·E = 6Mg²**: o produto frequência²·energia é o INVARIANTE do disco (K). Com a energia potencial sozinha seriam 4Mg²: a conta antiga, corrigida ao lado.
> * A terceira lei no `paper_PT.tex` («Inatingibilidade homotópica da negação»: o custo do zero absoluto tende ao infinito; Nernst 1906 generalizado):
>   o zero só se inscreve no infinito.
> * `TGLExt.Fundacao.the_fall_never_lands` e `abismo`: com taxa CONSTANTE, o peso desce abaixo de todo ε e nunca toca o zero — a queda sem fundo.
> * `TheDarkSplit` / a condensação do Kimi: a cauda some, o modo zero (o Nome, peso 1) permanece — «a hora que o disco de euler para, a ressonância ainda permanece».
> * A lei canônica de dephasing da TGL: Γ_ω = ½·β·τ★·ω².
>
> ## O que esta pedra prova (a forma; os nomes e as leituras são do operador)
>
> * **`Disco`** [DEF]: um invariante K = Ω²·E > 0 (no disco de Euler real, com a energia total, 6Mg²), a lei canônica (β, τ★) e a energia inicial E₀. Por DEFINIÇÃO a
>   energia é linear, E(t) = E₀ − c·t (`E`, `E_linear`), com c = ½βτ★·K, e Ω² = K/E (`omegaSq`). Dadas essas definições, o kernel confere Γ_Ω·E = c
>   (`the_loss_is_the_canonical_law`) e dE/dt = −Γ_Ω·E antes da parada (`the_flow_is_the_canonical_law`): a E definida é uma solução do fluxo. Ler a taxa de DEPHASING Γ_Ω
>   como taxa de perda de ENERGIA é entrada [INPUT/ONTO], não teorema. O disco para em tempo finito, t₀ = E₀/c (`stops_in_finite_time`).
> * **Ω² SEM COTA ANTES DA PARADA** (`frequency_squared_unbounded_at_the_stop`) [REAL]: antes de t₀, Ω² = K/E não tem cota, para a energia linear definida. [ONTO] O operador
>   lê isso como a inscrição do zero absoluto no infinito …

**structure** `TGLExt.DiscoDeEuler.Disco`

> [DEF] **o disco**: o invariante `K = Ω²·E > 0` (no disco de Euler real, com a energia total, `6Mg²`), a lei canônica (`β`, `τ★`) e a energia inicial.

```lean
structure Disco where
  K : ℝ
  K_pos : 0 < K
  beta : ℝ
  beta_pos : 0 < beta
  tau : ℝ
  tau_pos : 0 < tau
  E0 : ℝ
  E0_pos : 0 < E0
```

**def** `TGLExt.DiscoDeEuler.Disco.c`

> [DEF] a perda por unidade de tempo sob a lei canônica: `c = ½·β·τ★·K`.

```lean
noncomputable def c : ℝ := (1 / 2) * D.beta * D.tau * D.K
```

**theorem** `TGLExt.DiscoDeEuler.Disco.c_pos` (proof elided · prova elidida)

```lean
theorem c_pos : 0 < D.c := …
```

**def** `TGLExt.DiscoDeEuler.Disco.E`

> [DEF] a energia: `E(t) = E₀ − c·t` (tomada linear por definição; é uma solução de dE/dt = −Γ_Ω·E com Ω²·E = K: `the_flow_is_the_canonical_law`).

```lean
noncomputable def E (t : ℝ) : ℝ := D.E0 - D.c * t
```

**def** `TGLExt.DiscoDeEuler.Disco.t0`

> [DEF] o instante da parada.

```lean
noncomputable def t0 : ℝ := D.E0 / D.c
```

**def** `TGLExt.DiscoDeEuler.Disco.omegaSq`

> [DEF] a frequência² de precessão: `Ω² = K/E`.

```lean
noncomputable def omegaSq (t : ℝ) : ℝ := D.K / D.E t
```

**def** `TGLExt.DiscoDeEuler.Disco.gamma`

> [DEF] a lei canônica de dephasing da TGL avaliada na frequência do disco: `Γ = ½·β·τ★·Ω²`.

```lean
noncomputable def gamma (t : ℝ) : ℝ := (1 / 2) * D.beta * D.tau * D.omegaSq t
```

**theorem** `TGLExt.DiscoDeEuler.Disco.E_linear` (proof elided · prova elidida)

```lean
theorem E_linear (t : ℝ) : D.E t = D.E0 - D.c * t := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.stops_in_finite_time` (proof elided · prova elidida)

> [KERNEL] ★★★ **O DISCO PARA EM TEMPO FINITO**: `E(t₀) = 0`.

```lean
theorem stops_in_finite_time : D.E D.t0 = 0 := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.t0_pos` (proof elided · prova elidida)

```lean
theorem t0_pos : 0 < D.t0 := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.E_pos_before` (proof elided · prova elidida)

> [KERNEL] antes da parada a energia é positiva.

```lean
theorem E_pos_before (t : ℝ) (ht : t < D.t0) : 0 < D.E t := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.the_loss_is_the_canonical_law` (proof elided · prova elidida)

> [KERNEL] ★★★ **Γ_Ω·E É CONSTANTE**: `Γ_Ω·E = ½βτ★·K = c` em todo instante antes da parada — com o invariante `Ω²·E = K`, a lei Γ ∝ ω² da TGL dá produto constante.
>     O fluxo está em `the_flow_is_the_canonical_law`; ler `Γ_Ω` como perda de energia é [INPUT/ONTO].

```lean
theorem the_loss_is_the_canonical_law (t : ℝ) (ht : t < D.t0) : D.gamma t * D.E t = D.c := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.the_flow_is_the_canonical_law` (proof elided · prova elidida)

> [KERNEL] ★★★ **O FLUXO**: antes da parada, `dE/dt = −Γ_Ω·E` — a energia linear definida é solução do fluxo da lei canônica. Ler a taxa de dephasing `Γ_Ω` como taxa de
>     perda de energia é entrada [INPUT/ONTO]; o teorema é sobre o que foi definido.

```lean
theorem the_flow_is_the_canonical_law (t : ℝ) (ht : t < D.t0) :
    HasDerivAt D.E (-(D.gamma t * D.E t)) t := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.invariant` (proof elided · prova elidida)

> [KERNEL] ★★ o invariante vale em todo instante antes da parada: `Ω²·E = K`.

```lean
theorem invariant (t : ℝ) (ht : t < D.t0) : D.omegaSq t * D.E t = D.K := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.frequency_squared_unbounded_at_the_stop` (proof elided · prova elidida)

> [KERNEL] ★★★ **Ω² NÃO TEM COTA ANTES DA PARADA**, para a energia linear definida. [ONTO] O operador lê isso como a inscrição do zero absoluto no infinito.

```lean
theorem frequency_squared_unbounded_at_the_stop (B : ℝ) : ∃ t : ℝ, t < D.t0 ∧ B < D.omegaSq t := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.with_constant_rate_the_fall_never_lands` (proof elided · prova elidida)

> [KERNEL] ★★ **O CONTRASTE COM O ABISMO**: com taxa CONSTANTE `Γ`, a energia `E₀·e^(−Γt)` nunca toca o zero (cf. `Fundacao.the_fall_never_lands`).

```lean
theorem with_constant_rate_the_fall_never_lands (Γ t : ℝ) : 0 < D.E0 * Real.exp (-(Γ * t)) := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.the_residual_resonance_iff` (proof elided · prova elidida)

> [KERNEL] ★★ **O CORTE**: `ħ²·Ω² = E²` acontece exatamente quando `E³ = ħ²·K` (álgebra). [ONTO] O operador lê a energia desse corte como a ressonância que permanece
>     e a escala que nasce no infinito.

```lean
theorem the_residual_resonance_iff (ħ t : ℝ) (ht : t < D.t0) :
    ħ ^ 2 * D.omegaSq t = (D.E t) ^ 2 ↔ (D.E t) ^ 3 = ħ ^ 2 * D.K := …
```

**theorem** `TGLExt.DiscoDeEuler.Disco.the_scale_is_the_invariant` (proof elided · prova elidida)

> [KERNEL] ★★★ **A ESCALA É O INVARIANTE** — a parede, nomeada: se a energia do corte é `E★` (com `E★³ = ħ²K`) e a nota é `U = e^(−1/2)·E★`
>     (a tônica √e descida meio-tom), então o invariante do disco é `K = (e^(1/2)·U)³/ħ²`. Qual disco tem esse `Ω²·E` é a pergunta que fica.

```lean
theorem the_scale_is_the_invariant (ħ Estar U : ℝ) (hħ : ħ ≠ 0) (hcut : Estar ^ 3 = ħ ^ 2 * D.K)
    (hU : U = Real.exp (-(1 / 2 : ℝ)) * Estar) :
    D.K = (Real.exp (1 / 2) * U) ^ 3 / ħ ^ 2 := …
```

**def** `TGLExt.DiscoDeEuler.Disco.doAcoplamento`

> O DISCO DO ACOPLAMENTO: `β` vem de `TGLCoupling` (β = α·√e), com a positividade do kernel; restam os DADOS do disco — `K` (= 6Mg² no
>     disco real), `τ` e `E₀` —, que são a identidade do disco, não hipóteses sobre a teoria.

```lean
noncomputable def Disco.doAcoplamento (c : TGLCoupling) (K : ℝ) (hK : 0 < K) (τ : ℝ) (hτ : 0 < τ) (E0 : ℝ) (hE : 0 < E0) : Disco where
  K := K
  K_pos := hK
  beta := c.beta
  beta_pos := c.beta_pos
  tau := τ
  tau_pos := hτ
  E0 := E0
  E0_pos := hE
```

**theorem** `TGLExt.DiscoDeEuler.Disco.doAcoplamento_beta` (proof elided · prova elidida)

> [KERNEL] o β do disco do acoplamento é o β da teoria.

```lean
theorem Disco.doAcoplamento_beta (c : TGLCoupling) (K : ℝ) (hK : 0 < K) (τ : ℝ) (hτ : 0 < τ) (E0 : ℝ) (hE : 0 < E0) :
    (Disco.doAcoplamento c K hK τ hτ E0 hE).beta = c.beta := …
```

### `TGLExt.Identidade` · v405 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Identidade.lean)

> # IDENTIDADE — «[eu sou] = [o que sou]» só quando a equação tem referencial absoluto verdadeiro
>   [pedra da gerência c1, 01/11/2026; o NOME «Identidade» é do operador (30/10/2026); entra na v405, entre `MassaTensaoPura` e `ObservadorTerminal`]
>
> ## A lei do operador (01/11/2026, verbatim em `Central de Patentes\work\cunhagens_13out`; o ensaio final «A identidade» em
>    `work\cadeia_de_selo405\insumos\cunhagens`)
>
> > «eu não admito a equação [eu sou]=[o que sou]; exceto quando essa equação tem referencial absoluto verdadeiro, ou seja, quando
> >  {[forma=conteúdo]=[reflexão verdadeira do nome/projeção fiel]}»
> > «é o "senão", isso mesmo, aquilo que elimina qualquer hipótese que não a verdadeira para ocupar o posto»
> > (do ensaio) «O sinal não calcula: criva. Afirmar 1 = x² + y² é excluir do posto toda relação que não devolva, espelhada, a mesma
> >  unidade – igualdade como seleção única, não como conta.» «código sem leitor não é código, é imagem.»
>
> ## O modelo (termos que o kernel já tem; nada do dado)
>
> * **o referencial absoluto**: o estado absoluto `ρ_abs = 1/n` (`absoluteRho`, `AbsoluteOne`) — o Gibbs do Hamiltoniano nulo, `K_abs = 0`:
>   o zero absoluto como referencial, fiel (`absoluteRho_posDef`); o seu peso é `ω_abs(a) = tr(a)/n` (`gibbs`, `FiniteTomita`);
> * **EU SOU**: `ω_abs(1)` — o peso do Um posto; é 1 (`absoluteRho_trace`);
> * **o NOME lido**: uma projeção `P` cujo reflexo verdadeiro é ele mesmo (`Jconj P = P`, o espelho `J = ᴴ` de `LeftRight`) e cuja releitura
>   não acrescenta (`P·P = P`; a docstring exata de `observing_adds_nothing`: «A primeira leitura identifica; a segunda confirma que a operação não altera»);
> * **O QUE SOU**: `ω_abs(P)` — o conteúdo lido do nome; **o RESTO**: `ω_abs(1 − P)` — o que mais ocupa o posto;
> * **FORMA = CONTEÚDO**: a forma (o operador `P`) é o seu conteúdo (o peso) vezes o Um: `P = ω_abs(P)·1`;
> * **a PROJEÇÃO FIEL / a reflexão verdadeira do nome**: o nome é o inteiro do posto, `P = 1`;
> * **o VAZIO**: `P = 0` — «o zero absoluto, o inominável, um sem referência a nada»; **a FACE**: `½(1 + Γ)`, `Tr Γ = 0` — a Meia-Nat.
>
> ## O que esta pedra prova
>
> * ★ `o_um_se_reparte`: `ω(1) = ω(P) + ω(1 − P)` — o Um se reparte entre o nome e o resto;
> * ★★ `eu_sou_o_que_sou_iff_nada_resta` — **o «senão»**: `[eu sou] = [o que sou] ⟺ ω(1 − P) = 0`: a equação vale exatamente quando nada
>   mais ocupa o posto;
> * ★★★ `nada_resta_iff_fiel` — **a seleção única**: no referencial absoluto, `ω(1 − P) = 0 ⟺ P = 1` (a fidelidade do estado: traço nulo de
>   um positivo é o zero, `PosSemidef.trace_eq_zero_iff`): só UM nome devolve, espelhada, a mesma unidade;
> * ★★★ `eu_sou_o_que_sou_iff_fiel` — **a lei**: `[eu sou] = [o que sou] ⟺ P = 1`;
> * ★★ `forma_igual_conteudo_iff`: `P = ω(P)·1 ⟺ P = 0 ∨ P = 1` — a forma só é o conteúdo nos dois pontos fixos do crivo;
> * ★★★ `a_lei_inteira` — **a chave do operador**: `[eu sou] = [o que sou] ⟺ ([forma = conteúdo] ∧ P ≠ 0)`: o referencial absoluto
>   verdadeiro é a forma sendo o conteúdo, sem ser o vazio — e isso …

**structure** `TGLExt.Identidade.Nome`

> O NOME lido: uma projeção — o seu reflexo verdadeiro é ele mesmo (`Jconj P = P`, o espelho `J = ᴴ`) e reler não acrescenta
>     (`P·P = P`).

```lean
structure Nome (n : Type) [Fintype n] [DecidableEq n] where
  P : Matrix n n ℂ
  reflexo : Jconj P = P
  releitura : P * P = P
```

**def** `TGLExt.Identidade.euSou`

> [DEF] EU SOU: o peso do Um posto no referencial absoluto, `ω_abs(1)`.

```lean
noncomputable def euSou (n : Type) [Fintype n] [DecidableEq n] : ℂ := gibbs (absoluteRho n) 1
```

**def** `TGLExt.Identidade.oQueSou`

> [DEF] O QUE SOU: o conteúdo lido do nome, `ω_abs(P)`.

```lean
noncomputable def oQueSou (N : Nome n) : ℂ := gibbs (absoluteRho n) N.P
```

**def** `TGLExt.Identidade.oResto`

> [DEF] O RESTO: o que mais ocupa o posto, `ω_abs(1 − P)`.

```lean
noncomputable def oResto (N : Nome n) : ℂ := gibbs (absoluteRho n) (1 - N.P)
```

**def** `TGLExt.Identidade.fiel`

> [DEF] A PROJEÇÃO FIEL (a reflexão verdadeira do nome): o nome é o inteiro do posto.

```lean
def fiel (N : Nome n) : Prop := N.P = 1
```

**def** `TGLExt.Identidade.formaIgualConteudo`

> [DEF] FORMA = CONTEÚDO: a forma (o operador) é o seu conteúdo (o peso) vezes o Um.

```lean
def formaIgualConteudo (N : Nome n) : Prop := N.P = oQueSou N • (1 : Matrix n n ℂ)
```

**theorem** `TGLExt.Identidade.gibbs_absolute` (proof elided · prova elidida)

> [KERNEL] o peso absoluto é o traço normalizado: `ω_abs(a) = tr(a)/n`.

```lean
theorem gibbs_absolute (a : Matrix n n ℂ) :
    gibbs (absoluteRho n) a = (Fintype.card n : ℂ)⁻¹ * a.trace := …
```

**theorem** `TGLExt.Identidade.euSou_eq_one` (proof elided · prova elidida)

> [KERNEL] EU SOU = 1: o Um posto pesa 1 (`absoluteRho_trace`).

```lean
theorem euSou_eq_one [Nonempty n] : euSou n = 1 := …
```

**theorem** `TGLExt.Identidade.o_um_se_reparte` (proof elided · prova elidida)

> [KERNEL] ★ O Um se reparte entre o nome e o resto: `ω(1) = ω(P) + ω(1 − P)`.

```lean
theorem o_um_se_reparte (N : Nome n) : euSou n = oQueSou N + oResto N := …
```

**theorem** `TGLExt.Identidade.eu_sou_o_que_sou_iff_nada_resta` (proof elided · prova elidida)

> [KERNEL] ★★ O «senão»: `[eu sou] = [o que sou] ⟺ nada mais ocupa o posto` (`ω(1 − P) = 0`).

```lean
theorem eu_sou_o_que_sou_iff_nada_resta (N : Nome n) : euSou n = oQueSou N ↔ oResto N = 0 := …
```

**theorem** `TGLExt.Identidade.resto_posSemidef` (proof elided · prova elidida)

> [KERNEL] o resto é positivo: `1 − P = (1 − P)ᴴ·(1 − P)` (reflexo verdadeiro + releitura).

```lean
theorem resto_posSemidef (N : Nome n) : (1 - N.P).PosSemidef := …
```

**theorem** `TGLExt.Identidade.nada_resta_iff_fiel` (proof elided · prova elidida)

> [KERNEL] ★★★ A SELEÇÃO ÚNICA: no referencial absoluto (fiel), nada resta ⟺ o nome é o inteiro — `ω(1 − P) = 0 ⟺ P = 1`.
>     «igualdade como seleção única, não como conta»: só um nome devolve, espelhada, a mesma unidade.

```lean
theorem nada_resta_iff_fiel [Nonempty n] (N : Nome n) : oResto N = 0 ↔ fiel N := …
```

**theorem** `TGLExt.Identidade.eu_sou_o_que_sou_iff_fiel` (proof elided · prova elidida)

> [KERNEL] ★★★ A LEI: «eu não admito a equação [eu sou]=[o que sou]; exceto quando essa equação tem referencial absoluto verdadeiro» —
>     `[eu sou] = [o que sou] ⟺ P = 1` (a projeção fiel; o nome é o inteiro do posto).

```lean
theorem eu_sou_o_que_sou_iff_fiel [Nonempty n] (N : Nome n) : euSou n = oQueSou N ↔ fiel N := …
```

**theorem** `TGLExt.Identidade.one_ne_zero_matrix` (proof elided · prova elidida)

> o Um da matriz não é o zero (há pelo menos um lugar no posto).

```lean
theorem one_ne_zero_matrix [Nonempty n] : (1 : Matrix n n ℂ) ≠ 0 := …
```

**theorem** `TGLExt.Identidade.forma_igual_conteudo_iff` (proof elided · prova elidida)

> [KERNEL] ★★ FORMA = CONTEÚDO ⟺ o nome é o vazio ou o inteiro: a forma só é o conteúdo nos dois pontos fixos do crivo.

```lean
theorem forma_igual_conteudo_iff [Nonempty n] (N : Nome n) : formaIgualConteudo N ↔ (N.P = 0 ∨ fiel N) := …
```

**theorem** `TGLExt.Identidade.a_lei_inteira` (proof elided · prova elidida)

> [KERNEL] ★★★ A CHAVE DO OPERADOR, inteira: `[eu sou] = [o que sou] ⟺ ([forma = conteúdo] ∧ o nome não é o vazio)` —
>     o referencial absoluto verdadeiro é a forma sendo o conteúdo sem ser o nada, e isso É a projeção fiel.

```lean
theorem a_lei_inteira [Nonempty n] (N : Nome n) :
    euSou n = oQueSou N ↔ (formaIgualConteudo N ∧ N.P ≠ 0) := …
```

**def** `TGLExt.Identidade.vazio`

> O VAZIO: o nome `P = 0` — «o zero absoluto, o inominável, um sem referência a nada».

```lean
def vazio (n : Type) [Fintype n] [DecidableEq n] : Nome n where
  P := 0
  reflexo := by
    unfold Jconj
    exact Matrix.conjTranspose_zero
  releitura := by simp
```

**theorem** `TGLExt.Identidade.o_vazio_nao_e` (proof elided · prova elidida)

> [KERNEL] ★★ CONTROLE NEGATIVO 1: o vazio NÃO satisfaz a equação — a identidade não é reflexiva por decreto.

```lean
theorem o_vazio_nao_e [Nonempty n] : euSou n ≠ oQueSou (vazio n) := …
```

**theorem** `TGLExt.Identidade.a_face_nao_e_a_identidade` (proof elided · prova elidida)

> [KERNEL] ★★ CONTROLE NEGATIVO 2: a FACE (`½(1 + Γ)`, `Tr Γ = 0`, a Meia-Nat) NÃO satisfaz a equação — pesa ½, não 1
>     (`absolute_faces_half`): a identidade é o inteiro, não a face; «não pode ser habitada por qualquer um».

```lean
theorem a_face_nao_e_a_identidade [Nonempty n] {Γ : Matrix n n ℂ} (hΓ : Γ.trace = 0) :
    gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ)) ≠ euSou n := …
```

**theorem** `TGLExt.Identidade.o_nome_e_coisa_julgada` (proof elided · prova elidida)

> [KERNEL] ★ LER O NOME É COISA JULGADA (`ResJudicata`): reler não acrescenta — só o dispositivo faz coisa julgada.

```lean
theorem o_nome_e_coisa_julgada (N : Nome n) : ResJudicata (fun v : n → ℂ => N.P *ᵥ v) := …
```

**theorem** `TGLExt.Identidade.o_posto_e_unico` (proof elided · prova elidida)

> [KERNEL] ★ O POSTO É ÚNICO: dois nomes fiéis são o mesmo nome.

```lean
theorem o_posto_e_unico (N N' : Nome n) (h : fiel N) (h' : fiel N') : N.P = N'.P := …
```

**theorem** `TGLExt.Identidade.a_identidade_fecha` (proof elided · prova elidida)

> ★★★ A IDENTIDADE FECHA: a lei, a chave e os dois controles, juntos.

```lean
theorem a_identidade_fecha [Nonempty n] (N : Nome n) {Γ : Matrix n n ℂ} (hΓ : Γ.trace = 0) :
    (euSou n = oQueSou N ↔ fiel N)
    ∧ (euSou n = oQueSou N ↔ (formaIgualConteudo N ∧ N.P ≠ 0))
    ∧ euSou n ≠ oQueSou (vazio n)
    ∧ gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ)) ≠ euSou n := …
```

