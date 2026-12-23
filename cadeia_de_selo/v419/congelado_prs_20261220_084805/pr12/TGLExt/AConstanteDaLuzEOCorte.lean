import TGLExt.OTauEstrelaEAEscalaDaCunha

set_option autoImplicit false

/-!
# A constante da luz e o corte

Pergunta do operador (19/12/2026, palavras dele): «a constante da luz é o efeito do resíduo da
codificação de dois bits no espaço h4? o efeito é o corte e sua manifestação é a constante da
luz?»; «Se eu estiver certo isso liga betatgl diretamente a constante da luz».

O que ele já escreveu (cópias em `v418_luz_h4/fontes`): «c = taxa de recursão» (Tratado,
sec. 06); «A constante da luz é o invariante irreversível dentro de betatgl» (reconstrução
lorentziana condicional); «Tempo = contagem de cortes irreversíveis» e «c está dentro de α, logo
dentro de betatgl» (A Ponte Einstein Cartan Miguel); «o gráviton é a Constante da Luz…
garante que a velocidade de propagação seja invariante» (Lei de Miguel); «a constante da luz é
a escala do tempo» (selado: `AEscala.a_constante_da_luz_e_a_escala_do_tempo`).

Este arquivo usa só o Mathlib e o `boost` de `OTauEstrelaEAEscalaDaCunha`. A ponte com o passo
do PsiBit em H4 está em `OCorteEmH4EALuz`.

## O que se prova [TEOREMA]

1. **A composição do corte.** `somaDoCorte β γ = β + γ − βγ`: o resíduo do corte composto é o
   produto dos resíduos (`o_residuo_multiplica`); o corte inteiro `1` absorve e é o único que
   absorve (`o_inteiro_absorve`, `o_inteiro_e_o_unico_que_absorve`); `n` cortes deixam
   `(1 − β)ⁿ` e nunca chegam ao inteiro (`corteRepetido_succ`, `o_inteiro_nao_se_alcanca`).
2. **A luz absorve na soma de Einstein** (`a_luz_absorve`): `c ⊕ v = c`.
3. **O corte compõe como a luz.** Com `v(β) = c·β/(2 − β)` (a velocidade do corte):
   `v(β ⊕ γ) = v(β) ⊕_Einstein v(γ)` para `β, γ < 1` (`o_corte_compoe_como_a_soma_de_einstein`);
   `v(1) = c` (`o_inteiro_vai_na_luz`); `−c < v(β) < c` para `β < 1`
   (`a_velocidade_do_corte_fica_abaixo_da_luz`); `v` de `n` cortes fica abaixo de `c` e tende a
   `c` (`nenhum_numero_finito_de_cortes_chega_a_luz`, `a_luz_e_o_limite_dos_cortes`).
4. **O resíduo é o retorno do eco.** `retornoDoEco c v = (c − v)/(c + v)` vale `1 − β` em
   `v(β)` (`o_retorno_do_eco_e_o_residuo`), e o retorno determina a velocidade
   (`o_retorno_determina_a_velocidade`). No impulso de rapidez `s`, a luz é direção própria com
   autovalor `e^{±s}` (`a_luz_e_propria_do_impulso`) e é a ÚNICA direção própria
   (`so_a_luz_e_propria_do_impulso`); o retorno em `c·tanh s` é `e^{−s}·e^{−s}`, ida e volta
   (`o_retorno_do_eco_e_ida_e_volta`). A rapidez do corte, `−ln(1 − β)/2`, soma na composição e
   conta os cortes (`a_rapidez_soma`, `a_rapidez_conta_os_cortes`), e `v(β) = c·tanh(rapidez)`
   (`a_velocidade_do_corte_e_a_tangente_da_rapidez`).
5. **betatgl.** Em `v★ = v(betatgl)`: o retorno é `1 − betatgl`, o corte lido de volta é
   `betatgl`, `0 < v★ < c` (`betatgl_e_o_corte_do_retorno`). Pela definição de α:
   `betatgl·c` não depende de `c` (`a_luz_esta_dentro_de_betatgl`).

## A parede [TEOREMA]

* **O valor de `c` não sai do corte** (`o_valor_de_c_nao_sai_do_corte`): a conjugação vale para
  todo `c ≠ 0`, as velocidades de duas unidades diferem pelo fator `c′/c` e o corte lido de
  volta é o mesmo. O corte fixa `v/c`, nunca o número de `c` (que no SI é definição do metro).
* **A composição sozinha não escolhe a volta** (`a_composicao_nao_escolhe_a_volta`): a leitura
  «de ida», `c·(1 − (1−β)²)/(1 + (1−β)²)`, também compõe como a soma de Einstein, também leva
  o inteiro em `c`, e difere da de volta. O que escolhe a volta é a leitura do operador «o
  sinal volta com 1 − betatgl» (16/12): o resíduo é o retorno do eco, não a ida.

## Leitura [ONTO], não teorema

Que a soma de Einstein aqui seja a da natureza (relatividade restrita) é [KNOWN] fora do Lean;
que o passo do PsiBit seja o espelho físico que recua é leitura. Nada aqui move `AFronteira`.
Sem sorry, sem axiom.
-/

namespace TGLExt.AConstanteDaLuzEOCorte

open Filter Topology

/-! ## 1. A composição do corte -/

/-- O corte composto: aplicar o corte `γ` e depois o corte `β`. -/
def somaDoCorte (β γ : ℝ) : ℝ := β + γ - β * γ

/-- ★ O resíduo do corte composto é o produto dos resíduos. -/
theorem o_residuo_multiplica (β γ : ℝ) : 1 - somaDoCorte β γ = (1 - β) * (1 - γ) := by
  unfold somaDoCorte
  ring

theorem somaDoCorte_comm (β γ : ℝ) : somaDoCorte β γ = somaDoCorte γ β := by
  unfold somaDoCorte
  ring

theorem somaDoCorte_assoc (β γ δ : ℝ) :
    somaDoCorte (somaDoCorte β γ) δ = somaDoCorte β (somaDoCorte γ δ) := by
  unfold somaDoCorte
  ring

theorem somaDoCorte_zero (β : ℝ) : somaDoCorte β 0 = β := by
  unfold somaDoCorte
  ring

/-- ★ O corte inteiro absorve. -/
theorem o_inteiro_absorve (γ : ℝ) : somaDoCorte 1 γ = 1 := by
  unfold somaDoCorte
  ring

/-- ★ E é o único que absorve. -/
theorem o_inteiro_e_o_unico_que_absorve {β γ : ℝ} (hγ : γ ≠ 0) :
    somaDoCorte β γ = β ↔ β = 1 := by
  constructor
  · intro h
    have h' : γ * (1 - β) = 0 := by
      unfold somaDoCorte at h
      linear_combination h
    rcases mul_eq_zero.mp h' with h1 | h1
    · exact absurd h1 hγ
    · linarith
  · rintro rfl
    exact o_inteiro_absorve γ

/-- `n` cortes de taxa `β`. -/
def corteRepetido (β : ℝ) (n : ℕ) : ℝ := 1 - (1 - β) ^ n

theorem corteRepetido_zero (β : ℝ) : corteRepetido β 0 = 0 := by
  unfold corteRepetido
  simp

/-- ★ Mais um corte é compor com `β`. -/
theorem corteRepetido_succ (β : ℝ) (n : ℕ) :
    corteRepetido β (n + 1) = somaDoCorte β (corteRepetido β n) := by
  unfold corteRepetido somaDoCorte
  ring

/-- ★ O inteiro não se alcança em número finito de cortes. -/
theorem o_inteiro_nao_se_alcanca {β : ℝ} (hβ : β < 1) (n : ℕ) : corteRepetido β n < 1 := by
  unfold corteRepetido
  have : 0 < (1 - β) ^ n := pow_pos (by linarith) n
  linarith

/-! ## 2. A soma de Einstein -/

/-- A soma relativística das velocidades, com a constante da luz `c`. -/
noncomputable def somaDeEinstein (c u v : ℝ) : ℝ := (u + v) / (1 + u * v / c ^ 2)

/-- ★ A luz absorve: somar qualquer velocidade (que não seja `−c`) à luz dá a luz. -/
theorem a_luz_absorve {c v : ℝ} (hc : c ≠ 0) (hv : c + v ≠ 0) : somaDeEinstein c c v = c := by
  unfold somaDeEinstein
  have hd : 1 + c * v / c ^ 2 = (c + v) / c := by
    field_simp
  rw [hd]
  field_simp

/-! ## 3. A velocidade do corte e o retorno do eco -/

/-- A velocidade do corte: `v(β) = c·β/(2 − β)`. -/
noncomputable def velocidadeDoCorte (c β : ℝ) : ℝ := c * β / (2 - β)

/-- O corte de uma velocidade: `β(v) = 2v/(c + v)`. -/
noncomputable def corteDaVelocidade (c v : ℝ) : ℝ := 2 * v / (c + v)

/-- O retorno do eco num espelho que recua a `v`: `(c − v)/(c + v)`. -/
noncomputable def retornoDoEco (c v : ℝ) : ℝ := (c - v) / (c + v)

/-- ★ O retorno é o que o corte deixa. -/
theorem o_retorno_e_o_que_o_corte_deixa {c v : ℝ} (hv : c + v ≠ 0) :
    retornoDoEco c v = 1 - corteDaVelocidade c v := by
  unfold retornoDoEco corteDaVelocidade
  field_simp
  ring

theorem a_velocidade_do_corte_desfaz_o_corte {c v : ℝ} (hc : c ≠ 0) (hv : c + v ≠ 0) :
    velocidadeDoCorte c (corteDaVelocidade c v) = v := by
  unfold velocidadeDoCorte corteDaVelocidade
  have h2 : 2 - 2 * v / (c + v) = 2 * c / (c + v) := by
    field_simp
    ring
  rw [h2]
  field_simp

theorem o_corte_desfaz_a_velocidade_do_corte {c β : ℝ} (hc : c ≠ 0) (hβ : β ≠ 2) :
    corteDaVelocidade c (velocidadeDoCorte c β) = β := by
  have h2 : (2 : ℝ) - β ≠ 0 := sub_ne_zero.mpr (Ne.symm hβ)
  unfold velocidadeDoCorte corteDaVelocidade
  have h3 : c + c * β / (2 - β) = 2 * c / (2 - β) := by
    field_simp
    ring
  rw [h3]
  field_simp

theorem c_mais_a_velocidade_do_corte {c β : ℝ} (hc : c ≠ 0) (hβ : β ≠ 2) :
    c + velocidadeDoCorte c β ≠ 0 := by
  have h2 : (2 : ℝ) - β ≠ 0 := sub_ne_zero.mpr (Ne.symm hβ)
  unfold velocidadeDoCorte
  have h3 : c + c * β / (2 - β) = 2 * c / (2 - β) := by
    field_simp
    ring
  rw [h3]
  exact div_ne_zero (mul_ne_zero two_ne_zero hc) h2

/-- ★★ O retorno do eco na velocidade do corte é o resíduo `1 − β`. -/
theorem o_retorno_do_eco_e_o_residuo {c β : ℝ} (hc : c ≠ 0) (hβ : β ≠ 2) :
    retornoDoEco c (velocidadeDoCorte c β) = 1 - β := by
  rw [o_retorno_e_o_que_o_corte_deixa (c_mais_a_velocidade_do_corte hc hβ),
    o_corte_desfaz_a_velocidade_do_corte hc hβ]

/-- ★ O retorno determina a velocidade. -/
theorem o_retorno_determina_a_velocidade {c v β : ℝ} (hv : c + v ≠ 0) (hβ : β ≠ 2)
    (h : retornoDoEco c v = 1 - β) : v = velocidadeDoCorte c β := by
  have h2 : (2 : ℝ) - β ≠ 0 := sub_ne_zero.mpr (Ne.symm hβ)
  unfold retornoDoEco at h
  unfold velocidadeDoCorte
  rw [div_eq_iff hv] at h
  rw [eq_div_iff h2]
  linear_combination (-1 : ℝ) * h

/-- ★★★ O CORTE COMPÕE COMO A LUZ: a velocidade do corte composto é a soma de Einstein das
    velocidades dos cortes. -/
theorem o_corte_compoe_como_a_soma_de_einstein {c β γ : ℝ} (hc : c ≠ 0) (hβ : β < 1)
    (hγ : γ < 1) :
    velocidadeDoCorte c (somaDoCorte β γ)
      = somaDeEinstein c (velocidadeDoCorte c β) (velocidadeDoCorte c γ) := by
  have h1 : (2 : ℝ) - β ≠ 0 := (by linarith : (0 : ℝ) < 2 - β).ne'
  have h2 : (2 : ℝ) - γ ≠ 0 := (by linarith : (0 : ℝ) < 2 - γ).ne'
  have hp : 0 < (1 - β) * (1 - γ) := mul_pos (by linarith) (by linarith)
  have hD : (1 : ℝ) + (1 - β) * (1 - γ) ≠ 0 :=
    (by linarith : (0 : ℝ) < 1 + (1 - β) * (1 - γ)).ne'
  have h4 : 1 + velocidadeDoCorte c β * velocidadeDoCorte c γ / c ^ 2
      = 2 * (1 + (1 - β) * (1 - γ)) / ((2 - β) * (2 - γ)) := by
    unfold velocidadeDoCorte
    field_simp
    ring
  have e : (2 : ℝ) - somaDoCorte β γ = 1 + (1 - β) * (1 - γ) := by
    unfold somaDoCorte
    ring
  unfold somaDeEinstein
  rw [h4]
  unfold velocidadeDoCorte
  rw [e]
  unfold somaDoCorte
  field_simp
  ring

/-- ★★ O corte inteiro vai na luz. -/
theorem o_inteiro_vai_na_luz (c : ℝ) : velocidadeDoCorte c 1 = c := by
  unfold velocidadeDoCorte
  norm_num

/-- ★★ Todo corte parcial fica entre `−c` e `c`. -/
theorem a_velocidade_do_corte_fica_abaixo_da_luz {c β : ℝ} (hc : 0 < c) (hβ : β < 1) :
    -c < velocidadeDoCorte c β ∧ velocidadeDoCorte c β < c := by
  have h2 : (0 : ℝ) < 2 - β := by linarith
  unfold velocidadeDoCorte
  constructor
  · rw [lt_div_iff₀ h2]
    have e : c * β - (-c * (2 - β)) = 2 * c := by ring
    linarith
  · rw [div_lt_iff₀ h2]
    have e : c * (2 - β) - c * β = 2 * c * (1 - β) := by ring
    have hp : 0 < 2 * c * (1 - β) := mul_pos (by linarith) (by linarith)
    linarith

/-- ★★ Nenhum número finito de cortes chega à luz. -/
theorem nenhum_numero_finito_de_cortes_chega_a_luz {c β : ℝ} (hc : 0 < c) (hβ : β < 1)
    (n : ℕ) : velocidadeDoCorte c (corteRepetido β n) < c :=
  (a_velocidade_do_corte_fica_abaixo_da_luz hc (o_inteiro_nao_se_alcanca hβ n)).2

/-- ★★ E a luz é o limite dos cortes. -/
theorem a_luz_e_o_limite_dos_cortes (c : ℝ) {β : ℝ} (hβ0 : 0 < β) (hβ1 : β < 1) :
    Tendsto (fun n : ℕ => velocidadeDoCorte c (corteRepetido β n)) atTop (𝓝 c) := by
  have hr : Tendsto (fun n : ℕ => (1 - β) ^ n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
  have h1 : Tendsto (fun n : ℕ => corteRepetido β n) atTop (𝓝 1) := by
    have h := (tendsto_const_nhds : Tendsto (fun _ : ℕ => (1 : ℝ)) atTop (𝓝 1)).sub hr
    simpa [corteRepetido] using h
  have h2 : Tendsto (fun n : ℕ => c * corteRepetido β n / (2 - corteRepetido β n)) atTop
      (𝓝 (c * 1 / (2 - 1))) :=
    (tendsto_const_nhds.mul h1).div (tendsto_const_nhds.sub h1) (by norm_num)
  have e : c * 1 / (2 - 1 : ℝ) = c := by norm_num
  rw [e] at h2
  exact h2

/-! ## 4. O cone: a luz é a única direção própria do impulso -/

/-- ★★ A luz é própria do impulso de rapidez `s` (no plano `(c·t, x)`), com autovalor `e^{±s}`. -/
theorem a_luz_e_propria_do_impulso (c s : ℝ) :
    OTauEstrelaEAEscalaDaCunha.boost s (c, c) = (Real.exp s * c, Real.exp s * c)
    ∧ OTauEstrelaEAEscalaDaCunha.boost s (c, -c) = (Real.exp (-s) * c, Real.exp (-s) * (-c)) := by
  unfold OTauEstrelaEAEscalaDaCunha.boost
  constructor
  · refine Prod.ext ?_ ?_ <;> dsimp only <;> rw [← Real.cosh_add_sinh] <;> ring
  · refine Prod.ext ?_ ?_ <;> dsimp only <;> rw [← Real.cosh_sub_sinh] <;> ring

/-- ★★★ SÓ A LUZ É PRÓPRIA DO IMPULSO: se um impulso de rapidez `s ≠ 0` guarda a direção
    `(c, w)`, então `w = c` ou `w = −c`. A constante da luz é o invariante. -/
theorem so_a_luz_e_propria_do_impulso {c s w l : ℝ} (hs : s ≠ 0)
    (h : OTauEstrelaEAEscalaDaCunha.boost s (c, w) = (l * c, l * w)) : w = c ∨ w = -c := by
  have h1 : Real.cosh s * c + Real.sinh s * w = l * c := congrArg Prod.fst h
  have h2 : Real.sinh s * c + Real.cosh s * w = l * w := congrArg Prod.snd h
  have hsh : Real.sinh s ≠ 0 := by
    intro h0
    rw [Real.sinh_eq] at h0
    have h3 : Real.exp s = Real.exp (-s) := by linarith
    have h4 := Real.exp_injective h3
    exact hs (by linarith)
  have key : Real.sinh s * ((c - w) * (c + w)) = 0 := by
    linear_combination c * h2 - w * h1
  rcases mul_eq_zero.mp key with h0 | h0
  · exact absurd h0 hsh
  · rcases mul_eq_zero.mp h0 with h3 | h3
    · left
      linarith
    · right
      linarith

/-- ★★ O retorno do eco na velocidade `c·tanh s` é `e^{−s}·e^{−s}`: ida e volta. -/
theorem o_retorno_do_eco_e_ida_e_volta {c : ℝ} (hc : c ≠ 0) (s : ℝ) :
    retornoDoEco c (c * Real.tanh s) = Real.exp (-s) * Real.exp (-s) := by
  have hch : Real.cosh s ≠ 0 := (Real.cosh_pos s).ne'
  have hk : c / Real.cosh s ≠ 0 := div_ne_zero hc hch
  have e1 : c - c * Real.tanh s = c / Real.cosh s * (Real.cosh s - Real.sinh s) := by
    rw [Real.tanh_eq_sinh_div_cosh]
    field_simp
  have e2 : c + c * Real.tanh s = c / Real.cosh s * (Real.cosh s + Real.sinh s) := by
    rw [Real.tanh_eq_sinh_div_cosh]
    field_simp
  unfold retornoDoEco
  rw [e1, e2, mul_div_mul_left _ _ hk, Real.cosh_sub_sinh, Real.cosh_add_sinh, div_eq_mul_inv,
    ← Real.exp_neg]

/-- A rapidez do corte: `−ln(1 − β)/2`. -/
noncomputable def rapidezDoCorte (β : ℝ) : ℝ := -(Real.log (1 - β)) / 2

/-- ★ A rapidez soma na composição dos cortes. -/
theorem a_rapidez_soma {β γ : ℝ} (hβ : β < 1) (hγ : γ < 1) :
    rapidezDoCorte (somaDoCorte β γ) = rapidezDoCorte β + rapidezDoCorte γ := by
  unfold rapidezDoCorte
  rw [o_residuo_multiplica, Real.log_mul (by linarith : (0 : ℝ) < 1 - β).ne'
    (by linarith : (0 : ℝ) < 1 - γ).ne']
  ring

/-- ★ A rapidez conta os cortes (tempo = contagem de cortes). -/
theorem a_rapidez_conta_os_cortes (β : ℝ) (n : ℕ) :
    rapidezDoCorte (corteRepetido β n) = n * rapidezDoCorte β := by
  unfold rapidezDoCorte corteRepetido
  rw [sub_sub_cancel, Real.log_pow]
  ring

/-- ★★ A velocidade do corte é `c·tanh` da rapidez do corte. -/
theorem a_velocidade_do_corte_e_a_tangente_da_rapidez {c β : ℝ} (hc : c ≠ 0) (hβ : β < 1) :
    velocidadeDoCorte c β = c * Real.tanh (rapidezDoCorte β) := by
  have hch : Real.cosh (rapidezDoCorte β) ≠ 0 := (Real.cosh_pos _).ne'
  have hv : c + c * Real.tanh (rapidezDoCorte β) ≠ 0 := by
    have e : c + c * Real.tanh (rapidezDoCorte β)
        = c * (Real.exp (rapidezDoCorte β) / Real.cosh (rapidezDoCorte β)) := by
      rw [Real.tanh_eq_sinh_div_cosh, ← Real.cosh_add_sinh]
      field_simp
    rw [e]
    exact mul_ne_zero hc (div_ne_zero (Real.exp_ne_zero _) hch)
  have hr : retornoDoEco c (c * Real.tanh (rapidezDoCorte β)) = 1 - β := by
    rw [o_retorno_do_eco_e_ida_e_volta hc, ← Real.exp_add]
    have e : -rapidezDoCorte β + -rapidezDoCorte β = Real.log (1 - β) := by
      unfold rapidezDoCorte
      ring
    rw [e, Real.exp_log (by linarith)]
  exact (o_retorno_determina_a_velocidade hv (by linarith : β < 2).ne hr).symm

/-! ## 5. betatgl -/

/-- ★★★ betatgl é o corte do retorno da luz na velocidade do corte `v★ = v(betatgl)`. -/
theorem betatgl_e_o_corte_do_retorno {c betatgl : ℝ} (hc : 0 < c) (hb0 : 0 < betatgl)
    (hb1 : betatgl < 1) :
    retornoDoEco c (velocidadeDoCorte c betatgl) = 1 - betatgl
    ∧ corteDaVelocidade c (velocidadeDoCorte c betatgl) = betatgl
    ∧ 0 < velocidadeDoCorte c betatgl
    ∧ velocidadeDoCorte c betatgl < c
    ∧ velocidadeDoCorte c betatgl = c * Real.tanh (rapidezDoCorte betatgl) := by
  have hβ2 : betatgl ≠ 2 := (by linarith : betatgl < 2).ne
  refine ⟨o_retorno_do_eco_e_o_residuo hc.ne' hβ2, o_corte_desfaz_a_velocidade_do_corte hc.ne' hβ2,
    ?_, (a_velocidade_do_corte_fica_abaixo_da_luz hc hb1).2,
    a_velocidade_do_corte_e_a_tangente_da_rapidez hc.ne' hb1⟩
  unfold velocidadeDoCorte
  exact div_pos (mul_pos hc hb0) (by linarith)

/-- O acoplamento escrito pela luz: `α = q²/(4π ε₀ ħ c)` e `betatgl = α·√e`. -/
noncomputable def acoplamentoPelaLuz (q ε hbar c : ℝ) : ℝ :=
  q ^ 2 / (4 * Real.pi * ε * hbar * c) * Real.exp (1 / 2)

/-- ★ A luz está dentro de betatgl (texto do operador): pela definição de α, `betatgl·c`
    não depende de `c`. -/
theorem a_luz_esta_dentro_de_betatgl {q ε hbar : ℝ} (hε : ε ≠ 0) (hh : hbar ≠ 0) {c c' : ℝ}
    (hc : c ≠ 0) (hc' : c' ≠ 0) :
    acoplamentoPelaLuz q ε hbar c * c = q ^ 2 / (4 * Real.pi * ε * hbar) * Real.exp (1 / 2)
    ∧ acoplamentoPelaLuz q ε hbar c * c = acoplamentoPelaLuz q ε hbar c' * c' := by
  have hπ : Real.pi ≠ 0 := Real.pi_ne_zero
  have key : ∀ d : ℝ, d ≠ 0 →
      acoplamentoPelaLuz q ε hbar d * d = q ^ 2 / (4 * Real.pi * ε * hbar) * Real.exp (1 / 2) := by
    intro d hd
    unfold acoplamentoPelaLuz
    field_simp
  exact ⟨key c hc, by rw [key c hc, key c' hc']⟩

/-! ## 6. A parede -/

/-- Mudar a unidade de `c` escala as velocidades e a soma de Einstein pelo mesmo fator. -/
theorem mudar_a_unidade_e_escalar {c c' : ℝ} (hc : c ≠ 0) (hc' : c' ≠ 0) {β : ℝ} (hβ : β ≠ 2)
    (u v : ℝ) :
    velocidadeDoCorte c' β = c' / c * velocidadeDoCorte c β
    ∧ somaDeEinstein c' (c' / c * u) (c' / c * v) = c' / c * somaDeEinstein c u v := by
  have h2 : (2 : ℝ) - β ≠ 0 := sub_ne_zero.mpr (Ne.symm hβ)
  constructor
  · unfold velocidadeDoCorte
    field_simp
  · unfold somaDeEinstein
    have hd : 1 + c' / c * u * (c' / c * v) / c' ^ 2 = 1 + u * v / c ^ 2 := by
      field_simp
    rw [hd, ← mul_add, mul_div_assoc]

/-- ★★★ PAREDE: O VALOR DE `c` NÃO SAI DO CORTE. Para quaisquer `c, c′ ≠ 0`: a conjugação vale
    com `c′`, as velocidades diferem pelo fator `c′/c`, e o corte lido de volta é o mesmo. -/
theorem o_valor_de_c_nao_sai_do_corte {c c' : ℝ} (hc : c ≠ 0) (hc' : c' ≠ 0) :
    (∀ β γ : ℝ, β < 1 → γ < 1 → velocidadeDoCorte c' (somaDoCorte β γ)
        = somaDeEinstein c' (velocidadeDoCorte c' β) (velocidadeDoCorte c' γ))
    ∧ (∀ β : ℝ, β ≠ 2 → velocidadeDoCorte c' β = c' / c * velocidadeDoCorte c β)
    ∧ (∀ β : ℝ, β ≠ 2 → corteDaVelocidade c' (velocidadeDoCorte c' β)
        = corteDaVelocidade c (velocidadeDoCorte c β)) :=
  ⟨fun _ _ hβ hγ => o_corte_compoe_como_a_soma_de_einstein hc' hβ hγ,
   fun _ hβ => (mudar_a_unidade_e_escalar hc hc' hβ 0 0).1,
   fun _ hβ => by
     rw [o_corte_desfaz_a_velocidade_do_corte hc' hβ, o_corte_desfaz_a_velocidade_do_corte hc hβ]⟩

/-- A leitura «de ida»: o resíduo como fator de Doppler de uma só passagem. -/
noncomputable def velocidadeDeIda (c β : ℝ) : ℝ := c * (1 - (1 - β) ^ 2) / (1 + (1 - β) ^ 2)

theorem a_ida_e_o_corte_dobrado (c β : ℝ) :
    velocidadeDeIda c β = velocidadeDoCorte c (somaDoCorte β β) := by
  unfold velocidadeDeIda velocidadeDoCorte somaDoCorte
  rw [show (1 : ℝ) - (1 - β) ^ 2 = β + β - β * β by ring,
    show (1 : ℝ) + (1 - β) ^ 2 = 2 - (β + β - β * β) by ring]

theorem o_corte_dobrado_fica_abaixo_do_inteiro {β : ℝ} (hβ : β < 1) : somaDoCorte β β < 1 := by
  have h := o_residuo_multiplica β β
  have hp : 0 < (1 - β) * (1 - β) := mul_pos (by linarith) (by linarith)
  linarith

/-- ★★★ PAREDE: A COMPOSIÇÃO SOZINHA NÃO ESCOLHE A VOLTA. A leitura de ida também compõe como
    a soma de Einstein e também leva o inteiro em `c`, mas difere da leitura de volta. -/
theorem a_composicao_nao_escolhe_a_volta {c : ℝ} (hc : c ≠ 0) :
    (∀ β γ : ℝ, β < 1 → γ < 1 → velocidadeDeIda c (somaDoCorte β γ)
        = somaDeEinstein c (velocidadeDeIda c β) (velocidadeDeIda c γ))
    ∧ velocidadeDeIda c 1 = c
    ∧ velocidadeDeIda c (1 / 2) ≠ velocidadeDoCorte c (1 / 2) := by
  refine ⟨fun β γ hβ hγ => ?_, ?_, ?_⟩
  · rw [a_ida_e_o_corte_dobrado, a_ida_e_o_corte_dobrado, a_ida_e_o_corte_dobrado]
    have e : somaDoCorte (somaDoCorte β γ) (somaDoCorte β γ)
        = somaDoCorte (somaDoCorte β β) (somaDoCorte γ γ) := by
      unfold somaDoCorte
      ring
    rw [e]
    exact o_corte_compoe_como_a_soma_de_einstein hc (o_corte_dobrado_fica_abaixo_do_inteiro hβ)
      (o_corte_dobrado_fica_abaixo_do_inteiro hγ)
  · unfold velocidadeDeIda
    norm_num
  · intro h
    have e1 : velocidadeDeIda c (1 / 2) = 3 * c / 5 := by
      unfold velocidadeDeIda
      ring
    have e2 : velocidadeDoCorte c (1 / 2) = c / 3 := by
      unfold velocidadeDoCorte
      ring
    rw [e1, e2] at h
    exact hc (by linarith)

end TGLExt.AConstanteDaLuzEOCorte

#print axioms TGLExt.AConstanteDaLuzEOCorte.o_residuo_multiplica
#print axioms TGLExt.AConstanteDaLuzEOCorte.somaDoCorte_comm
#print axioms TGLExt.AConstanteDaLuzEOCorte.somaDoCorte_assoc
#print axioms TGLExt.AConstanteDaLuzEOCorte.somaDoCorte_zero
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_inteiro_absorve
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_inteiro_e_o_unico_que_absorve
#print axioms TGLExt.AConstanteDaLuzEOCorte.corteRepetido_zero
#print axioms TGLExt.AConstanteDaLuzEOCorte.corteRepetido_succ
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_inteiro_nao_se_alcanca
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_luz_absorve
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_retorno_e_o_que_o_corte_deixa
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_velocidade_do_corte_desfaz_o_corte
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_corte_desfaz_a_velocidade_do_corte
#print axioms TGLExt.AConstanteDaLuzEOCorte.c_mais_a_velocidade_do_corte
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_retorno_do_eco_e_o_residuo
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_retorno_determina_a_velocidade
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_corte_compoe_como_a_soma_de_einstein
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_inteiro_vai_na_luz
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_velocidade_do_corte_fica_abaixo_da_luz
#print axioms TGLExt.AConstanteDaLuzEOCorte.nenhum_numero_finito_de_cortes_chega_a_luz
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_luz_e_o_limite_dos_cortes
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_luz_e_propria_do_impulso
#print axioms TGLExt.AConstanteDaLuzEOCorte.so_a_luz_e_propria_do_impulso
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_retorno_do_eco_e_ida_e_volta
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_rapidez_soma
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_rapidez_conta_os_cortes
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_velocidade_do_corte_e_a_tangente_da_rapidez
#print axioms TGLExt.AConstanteDaLuzEOCorte.betatgl_e_o_corte_do_retorno
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_luz_esta_dentro_de_betatgl
#print axioms TGLExt.AConstanteDaLuzEOCorte.mudar_a_unidade_e_escalar
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_valor_de_c_nao_sai_do_corte
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_ida_e_o_corte_dobrado
#print axioms TGLExt.AConstanteDaLuzEOCorte.o_corte_dobrado_fica_abaixo_do_inteiro
#print axioms TGLExt.AConstanteDaLuzEOCorte.a_composicao_nao_escolhe_a_volta
