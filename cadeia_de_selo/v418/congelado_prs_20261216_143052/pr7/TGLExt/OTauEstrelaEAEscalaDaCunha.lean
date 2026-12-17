import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic

/-!
# O τ★ como impressão do gerador, e a escala da cunha (16/12/2026)

Palavras do operador (16/12/2026): «O τ★ é a impressão do gerador»; «O produto do relógio é o
semigrupo».

O que o arquivo tipa (só Mathlib; nenhuma dependência do resto do kernel):

1. **O produto do relógio.** Para uma leitura `E` idempotente e taxa `betatgl`, o gerador impresso
   é `G = betatgl · (E − 1)` (a forma provada no PR 6, `o_gerador_impresso_e_a_leitura_com_a_taxa`)
   e o relógio `t` produz `T t = E + e^{−betatgl·t}(1 − E)`. Lei do produto
   (`o_produto_do_relogio_e_o_semigrupo`), o gerador como o que o semigrupo imprime
   (`o_semigrupo_e_o_gerador_impresso`), a derivada do resíduo no zero é `−betatgl`
   (`a_derivada_no_zero_e_a_taxa`), os fixos são os da leitura (`os_fixos_do_semigrupo`).
2. **A irreversibilidade.** O único inverso de `T t` é `T (−t)`, e ele amplia por `e^{betatgl·t} > 1`
   tudo o que a leitura anula (`o_unico_inverso_e_o_relogio_ao_contrario`,
   `o_inverso_nao_e_contracao`). Que uma aplicação positiva que guarda o traço seja contração na
   norma do traço é [KNOWN] e NÃO está tipado aqui: a conclusão «o inverso não é canal» fica por
   essa via.
3. **A constante do gerador.** `tauDoGerador betatgl = 1/betatgl` é o único tempo em que o
   resíduo vale `e⁻¹` (`a_constante_e_unica`); o passo discreto `(1 − betatgl)ⁿ` é o mesmo
   semigrupo com taxa `−ln(1 − betatgl) ≥ betatgl` (`o_passo_e_o_semigrupo`).
4. **A escala da cunha.** A órbita do impulso de rapidez `s` por `(0, 1/a)` é a linha de mundo de
   aceleração `a`, parametrizada pelo tempo próprio `τ = s/a` (`a_linha_de_mundo_e_a_orbita_do_impulso`,
   `a_velocidade_e_unitaria`). Como o fluxo modular da cunha em `t` é o impulso de rapidez `2πt`
   (kernel, `fluxo_e_impulso`), uma unidade de tempo modular vale `escalaBW a = 2π/a` de tempo
   próprio.
5. **τ★ em tempo próprio.** HIPÓTESE DE LEITURA (não é teorema): o parâmetro do semigrupo é o
   parâmetro modular da cunha. Sob ela, `tauEstrela betatgl a = (1/betatgl)·(2π/a)`
   (`tau_estrela_fecha_o_residuo`); é relativo à cunha (`tau_estrela_e_relativo_a_cunha`,
   `o_invariante_de_tau_estrela`).
6. **A parede.** `a_estrutura_modular_nao_fixa_o_segundo`: mudar a unidade (a ↦ a/c) muda τ★ por
   `c`, e todo valor positivo é o τ★ de alguma cunha (`todo_tempo_e_o_tau_estrela_de_uma_cunha`).
   O número em segundos pede a aceleração da cunha em segundos: [INPUT].
7. **Conferência com os usos.** A lei de defasagem `Γ = ½·betatgl·τ★·ω²` sai da forma modular
   com `τ★ = τm · escalaBW a` (`a_lei_de_defasagem_na_escala_da_cunha`, só álgebra); no horizonte,
   `escalaBW (1/(4GM)) = 8πGM` (`a_escala_no_horizonte`, c = 1), o período KMS do «ramo B». A lei
   de maio `τ = 2GM·ln(1/betatgl)` é o tempo em que `e^{−2κτ} = betatgl`
   (`a_lei_de_maio_e_o_desvio_ao_quadrado`), tem a mesma escala da cunha
   (`a_lei_de_maio_tem_a_escala_da_cunha`) e NÃO é a constante do gerador
   (`a_lei_de_maio_nao_e_a_constante_do_gerador`): as duas leituras diferem por um número puro
   que só depende de `betatgl`.

O que NÃO se afirma: que a natureza realize a hipótese do item 5; qual cunha (Planck, horizonte)
é a do sistema; o valor de τ★ em segundos. Nada aqui move `AFronteira` ([OPEN]).
Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OTauEstrelaEAEscalaDaCunha

open Real

/-! ## 1. O produto do relógio é o semigrupo -/

/-- O resíduo no tempo `t` à taxa `betatgl`. -/
noncomputable def residuo (betatgl t : ℝ) : ℝ := Real.exp (-(betatgl * t))

theorem residuo_zero (betatgl : ℝ) : residuo betatgl 0 = 1 := by
  unfold residuo
  simp

theorem residuo_pos (betatgl t : ℝ) : 0 < residuo betatgl t := Real.exp_pos _

/-- A lei do produto no resíduo. -/
theorem residuo_add (betatgl s t : ℝ) :
    residuo betatgl (s + t) = residuo betatgl s * residuo betatgl t := by
  unfold residuo
  rw [← Real.exp_add]
  congr 1
  ring

theorem residuo_lt_one {betatgl t : ℝ} (hb : 0 < betatgl) (ht : 0 < t) :
    residuo betatgl t < 1 := by
  unfold residuo
  rw [Real.exp_lt_one_iff]
  have := mul_pos hb ht
  linarith

/-- ★ A impressão se lê no zero: a derivada do resíduo em `t = 0` é `−betatgl`. -/
theorem a_derivada_no_zero_e_a_taxa (betatgl : ℝ) :
    HasDerivAt (fun t : ℝ => residuo betatgl t) (-betatgl) 0 := by
  have h2 := (((hasDerivAt_id' (0 : ℝ)).const_mul betatgl).neg).exp
  exact h2.congr_deriv (by simp)

section Semigrupo

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- O gerador impresso: a leitura com a taxa, `betatgl · (E − 1)`. -/
def gerador (E : V →ₗ[ℝ] V) (betatgl : ℝ) (x : V) : V := betatgl • (E x - x)

/-- O que o relógio produz no tempo `t`: `E + e^{−betatgl·t}(1 − E)`. -/
noncomputable def T (E : V →ₗ[ℝ] V) (betatgl t : ℝ) (x : V) : V :=
  E x + residuo betatgl t • (x - E x)

theorem T_zero (E : V →ₗ[ℝ] V) (betatgl : ℝ) (x : V) : T E betatgl 0 x = x := by
  unfold T
  rw [residuo_zero, one_smul]
  abel

theorem E_T (E : V →ₗ[ℝ] V) (hE : ∀ x, E (E x) = E x) (betatgl t : ℝ) (x : V) :
    E (T E betatgl t x) = E x := by
  unfold T
  rw [map_add, map_smul, map_sub, hE, sub_self, smul_zero, add_zero]

/-- ★ O PRODUTO DO RELÓGIO É O SEMIGRUPO: `T (s + t) = T s ∘ T t`. -/
theorem o_produto_do_relogio_e_o_semigrupo (E : V →ₗ[ℝ] V) (hE : ∀ x, E (E x) = E x)
    (betatgl s t : ℝ) (x : V) :
    T E betatgl (s + t) x = T E betatgl s (T E betatgl t x) := by
  have h1 : T E betatgl s (T E betatgl t x)
      = E (T E betatgl t x) + residuo betatgl s • (T E betatgl t x - E (T E betatgl t x)) := rfl
  rw [h1, E_T E hE]
  unfold T
  rw [residuo_add, add_sub_cancel_left, smul_smul]

/-- ★ O semigrupo é o gerador impresso: `T t x = x + ((1 − resíduo)/betatgl) · G x`. -/
theorem o_semigrupo_e_o_gerador_impresso (E : V →ₗ[ℝ] V) {betatgl : ℝ} (hb : betatgl ≠ 0)
    (t : ℝ) (x : V) :
    T E betatgl t x = x + ((1 - residuo betatgl t) / betatgl) • gerador E betatgl x := by
  unfold T gerador
  rw [smul_smul, div_mul_cancel₀ _ hb, sub_smul, one_smul, smul_sub, smul_sub]
  abel

/-- ★ Os fixos do semigrupo (taxa e tempo positivos) são os fixos da leitura. -/
theorem os_fixos_do_semigrupo (E : V →ₗ[ℝ] V) {betatgl t : ℝ} (hb : 0 < betatgl) (ht : 0 < t)
    (x : V) : T E betatgl t x = x ↔ E x = x := by
  have hr : (1 - residuo betatgl t) ≠ 0 := by
    have := residuo_lt_one hb ht
    linarith
  constructor
  · intro h
    have h2 : (1 - residuo betatgl t) • (E x - x) = 0 := by
      have h3 : (1 - residuo betatgl t) • (E x - x) = T E betatgl t x - x := by
        unfold T
        rw [sub_smul, one_smul, smul_sub, smul_sub]
        abel
      rw [h3, h, sub_self]
    rcases smul_eq_zero.mp h2 with h4 | h4
    · exact absurd h4 hr
    · exact sub_eq_zero.mp h4
  · intro h
    unfold T
    rw [h, sub_self, smul_zero, add_zero]

/-! ## 2. A irreversibilidade -/

/-- ★ O relógio ao contrário desfaz o passo, e é o único que o desfaz. -/
theorem o_unico_inverso_e_o_relogio_ao_contrario (E : V →ₗ[ℝ] V) (hE : ∀ x, E (E x) = E x)
    (betatgl t : ℝ) (S : V → V) (hS : ∀ x, S (T E betatgl t x) = x) (y : V) :
    S y = T E betatgl (-t) y := by
  have h := hS (T E betatgl (-t) y)
  rw [← o_produto_do_relogio_e_o_semigrupo E hE, add_neg_cancel, T_zero] at h
  exact h

/-- ★ A IRREVERSIBILIDADE: o inverso amplia por `e^{betatgl·t} > 1` tudo o que a leitura anula.
    `N` é qualquer medida homogênea (por exemplo uma norma). -/
theorem o_inverso_nao_e_contracao (E : V →ₗ[ℝ] V) {betatgl t : ℝ} (hb : 0 < betatgl)
    (ht : 0 < t) (N : V → ℝ) (hN : ∀ (c : ℝ) (x : V), N (c • x) = |c| * N x)
    (z : V) (hz : E z = 0) (hNz : 0 < N z) :
    N z < N (T E betatgl (-t) z) := by
  have h1 : T E betatgl (-t) z = residuo betatgl (-t) • z := by
    unfold T
    rw [hz, zero_add, sub_zero]
  have h2 : 1 < residuo betatgl (-t) := by
    unfold residuo
    rw [Real.one_lt_exp_iff]
    have := mul_pos hb ht
    linarith
  rw [h1, hN, abs_of_pos (residuo_pos _ _)]
  nlinarith

/-- No sentido do relógio, o que a leitura anula encolhe. -/
theorem o_passo_encolhe_o_que_a_leitura_anula (E : V →ₗ[ℝ] V) {betatgl t : ℝ} (hb : 0 < betatgl)
    (ht : 0 < t) (N : V → ℝ) (hN : ∀ (c : ℝ) (x : V), N (c • x) = |c| * N x)
    (z : V) (hz : E z = 0) (hNz : 0 < N z) :
    N (T E betatgl t z) < N z := by
  have h1 : T E betatgl t z = residuo betatgl t • z := by
    unfold T
    rw [hz, zero_add, sub_zero]
  have h2 := residuo_lt_one hb ht
  rw [h1, hN, abs_of_pos (residuo_pos _ _)]
  nlinarith

end Semigrupo

/-! ## 3. A constante de tempo do gerador -/

/-- A constante de tempo do gerador impresso, em unidades do seu próprio parâmetro. -/
noncomputable def tauDoGerador (betatgl : ℝ) : ℝ := 1 / betatgl

/-- ★ O resíduo vale `e⁻¹` exatamente na constante do gerador. -/
theorem a_constante_e_unica {betatgl : ℝ} (hb : 0 < betatgl) (t : ℝ) :
    residuo betatgl t = Real.exp (-1) ↔ t = tauDoGerador betatgl := by
  unfold residuo tauDoGerador
  rw [Real.exp_eq_exp, neg_inj, eq_div_iff hb.ne']
  constructor <;> intro h <;> linarith

/-- ★ O passo discreto é o mesmo semigrupo, com taxa `−ln(1 − betatgl)`. -/
theorem o_passo_e_o_semigrupo {betatgl : ℝ} (hb : betatgl < 1) (n : ℕ) :
    (1 - betatgl) ^ n = residuo (-(Real.log (1 - betatgl))) n := by
  unfold residuo
  rw [show -(-Real.log (1 - betatgl) * (n : ℝ)) = (n : ℝ) * Real.log (1 - betatgl) by ring,
    Real.exp_nat_mul, Real.exp_log (by linarith)]

/-- A taxa do passo discreto cobre a do gerador. -/
theorem a_taxa_do_passo_cobre_a_do_gerador {betatgl : ℝ} (hb : betatgl < 1) :
    betatgl ≤ -(Real.log (1 - betatgl)) := by
  have h := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 1 - betatgl by linarith)
  linarith

/-! ## 4. A escala da cunha: tempo modular e tempo próprio -/

/-- O impulso de rapidez `s` no plano `(t, x)`. -/
noncomputable def boost (s : ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (Real.cosh s * p.1 + Real.sinh s * p.2, Real.sinh s * p.1 + Real.cosh s * p.2)

/-- A linha de mundo de aceleração `a`, no parâmetro `τ`. -/
noncomputable def linhaDeMundo (a τ : ℝ) : ℝ × ℝ :=
  (Real.sinh (a * τ) / a, Real.cosh (a * τ) / a)

/-- ★ A linha de mundo é a órbita do impulso: rapidez `a·τ` aplicada a `(0, 1/a)`. -/
theorem a_linha_de_mundo_e_a_orbita_do_impulso (a τ : ℝ) :
    linhaDeMundo a τ = boost (a * τ) (0, 1 / a) := by
  unfold linhaDeMundo boost
  refine Prod.ext ?_ ?_
  · dsimp only
    ring
  · dsimp only
    ring

/-- ★ O parâmetro `τ` é o tempo próprio: a velocidade é `(cosh, sinh)`, de norma de Minkowski 1. -/
theorem a_velocidade_e_unitaria {a : ℝ} (ha : a ≠ 0) (τ : ℝ) :
    HasDerivAt (fun y : ℝ => (linhaDeMundo a y).1) (Real.cosh (a * τ)) τ ∧
    HasDerivAt (fun y : ℝ => (linhaDeMundo a y).2) (Real.sinh (a * τ)) τ ∧
    Real.cosh (a * τ) ^ 2 - Real.sinh (a * τ) ^ 2 = 1 := by
  have h0 : HasDerivAt (fun y : ℝ => a * y) (a * 1) τ := (hasDerivAt_id' τ).const_mul a
  refine ⟨?_, ?_, ?_⟩
  · have h1 := (h0.sinh).div_const a
    exact h1.congr_deriv (by field_simp)
  · have h1 := (h0.cosh).div_const a
    exact h1.congr_deriv (by field_simp)
  · rw [Real.cosh_sq]
    ring

/-- Tempo próprio, na órbita de aceleração `a`, de uma unidade de tempo modular. -/
noncomputable def escalaBW (a : ℝ) : ℝ := 2 * π / a

theorem escalaBW_pos {a : ℝ} (ha : 0 < a) : 0 < escalaBW a := by
  unfold escalaBW
  positivity

/-- ★ O impulso de rapidez `2πt` (o fluxo modular em `t`, pelo kernel) leva `(0, 1/a)` ao ponto
    da linha de mundo de tempo próprio `t · escalaBW a`. -/
theorem o_tempo_proprio_do_parametro_modular {a : ℝ} (ha : a ≠ 0) (t : ℝ) :
    boost (2 * π * t) (0, 1 / a) = linhaDeMundo a (t * escalaBW a) := by
  rw [a_linha_de_mundo_e_a_orbita_do_impulso]
  have h : a * (t * escalaBW a) = 2 * π * t := by
    unfold escalaBW
    field_simp
  rw [h]

/-! ## 5. τ★ em tempo próprio, relativo à cunha -/

/-- τ★ em tempo próprio da cunha de aceleração `a`: a constante do gerador vezes a escala. -/
noncomputable def tauEstrela (betatgl a : ℝ) : ℝ := tauDoGerador betatgl * escalaBW a

/-- ★ Sob a leitura «o parâmetro do semigrupo é o parâmetro modular» (o tempo próprio `τ`
    corresponde ao parâmetro `τ / escalaBW a`), o resíduo vale `e⁻¹` exatamente em `τ★`. -/
theorem tau_estrela_fecha_o_residuo {betatgl a : ℝ} (hb : 0 < betatgl) (ha : 0 < a) (τ : ℝ) :
    residuo betatgl (τ / escalaBW a) = Real.exp (-1) ↔ τ = tauEstrela betatgl a := by
  rw [a_constante_e_unica hb, div_eq_iff (escalaBW_pos ha).ne']
  rfl

/-- ★ O invariante: `τ★ · a = 2π / betatgl`. -/
theorem o_invariante_de_tau_estrela {betatgl a : ℝ} (hb : betatgl ≠ 0) (ha : a ≠ 0) :
    tauEstrela betatgl a * a = 2 * π / betatgl := by
  unfold tauEstrela tauDoGerador escalaBW
  field_simp

/-- ★ τ★ é relativo à cunha: cunhas de acelerações distintas têm τ★ distintos. -/
theorem tau_estrela_e_relativo_a_cunha {betatgl a a' : ℝ} (hb : 0 < betatgl) (ha : 0 < a)
    (ha' : 0 < a') : tauEstrela betatgl a = tauEstrela betatgl a' ↔ a = a' := by
  constructor
  · intro h
    have h1 := o_invariante_de_tau_estrela hb.ne' ha.ne'
    have h2 := o_invariante_de_tau_estrela hb.ne' ha'.ne'
    have hpos : 0 < tauEstrela betatgl a' := by
      unfold tauEstrela tauDoGerador
      have := escalaBW_pos ha'
      positivity
    rw [h] at h1
    have h3 : tauEstrela betatgl a' * a = tauEstrela betatgl a' * a' := by rw [h1, h2]
    exact mul_left_cancel₀ hpos.ne' h3
  · intro h
    rw [h]

/-! ## 6. A parede: a estrutura modular não fixa o segundo -/

/-- ★ PAREDE: mudar a unidade de tempo por `c` muda τ★ por `c`. -/
theorem a_estrutura_modular_nao_fixa_o_segundo {betatgl a c : ℝ} (ha : a ≠ 0) (hc : c ≠ 0) :
    tauEstrela betatgl (a / c) = c * tauEstrela betatgl a := by
  unfold tauEstrela tauDoGerador escalaBW
  field_simp

/-- ★ PAREDE: todo tempo positivo é o τ★ de alguma cunha. -/
theorem todo_tempo_e_o_tau_estrela_de_uma_cunha {betatgl : ℝ} (hb : 0 < betatgl) {D : ℝ}
    (hD : 0 < D) : ∃ a : ℝ, 0 < a ∧ tauEstrela betatgl a = D := by
  refine ⟨2 * π / (betatgl * D), by positivity, ?_⟩
  unfold tauEstrela tauDoGerador escalaBW
  field_simp

/-! ## 7. Conferência com os usos de τ★ -/

/-- ★ A lei de defasagem na escala da cunha (só álgebra): se em unidades modulares a taxa é
    `½·betatgl·τm·k²`, então em tempo próprio, com `ω = k / escalaBW a`, a taxa é
    `½·betatgl·(τm · escalaBW a)·ω²`. -/
theorem a_lei_de_defasagem_na_escala_da_cunha {a : ℝ} (ha : a ≠ 0) (betatgl τm k : ℝ) :
    (1 / 2 * betatgl * τm * k ^ 2) / escalaBW a
      = 1 / 2 * betatgl * (τm * escalaBW a) * (k / escalaBW a) ^ 2 := by
  have hp : π ≠ 0 := Real.pi_ne_zero
  unfold escalaBW
  field_simp

/-- A escala no horizonte (c = 1, gravidade de superfície `1/(4GM)`): `8πGM`. -/
theorem a_escala_no_horizonte {G M : ℝ} (hG : G ≠ 0) (hM : M ≠ 0) :
    escalaBW (1 / (4 * G * M)) = 8 * π * G * M := by
  unfold escalaBW
  field_simp
  ring

/-- A lei de maio com a gravidade de superfície `κ`: `ln(1/betatgl) / (2κ)`. -/
noncomputable def tauDeMaio (betatgl κ : ℝ) : ℝ := Real.log (1 / betatgl) / (2 * κ)

/-- No horizonte a lei de maio é `2GM · ln(1/betatgl)`. -/
theorem a_lei_de_maio_no_horizonte {G M : ℝ} (hG : G ≠ 0) (hM : M ≠ 0) (betatgl : ℝ) :
    tauDeMaio betatgl (1 / (4 * G * M)) = 2 * G * M * Real.log (1 / betatgl) := by
  unfold tauDeMaio
  field_simp
  ring

/-- ★ A lei de maio é o tempo em que `e^{−2κτ}` chega a `betatgl`. -/
theorem a_lei_de_maio_e_o_desvio_ao_quadrado {betatgl κ : ℝ} (hb : 0 < betatgl) (hk : 0 < κ)
    (τ : ℝ) : Real.exp (-(2 * κ * τ)) = betatgl ↔ τ = tauDeMaio betatgl κ := by
  unfold tauDeMaio
  rw [one_div, Real.log_inv, eq_div_iff (by positivity)]
  constructor
  · intro h
    have h2 := congrArg Real.log h
    rw [Real.log_exp] at h2
    linarith
  · intro h
    rw [show -(2 * κ * τ) = Real.log betatgl by linarith, Real.exp_log hb]

/-- ★ A lei de maio tem a escala da cunha: um número puro vezes `escalaBW κ`. -/
theorem a_lei_de_maio_tem_a_escala_da_cunha {κ : ℝ} (hk : κ ≠ 0) (betatgl : ℝ) :
    tauDeMaio betatgl κ = Real.log (1 / betatgl) / (4 * π) * escalaBW κ := by
  have hp : π ≠ 0 := Real.pi_ne_zero
  unfold tauDeMaio escalaBW
  field_simp
  ring

/-- ★ PAREDE: a lei de maio não é a constante do gerador; fica estritamente abaixo dela em toda
    cunha. -/
theorem a_lei_de_maio_nao_e_a_constante_do_gerador {betatgl κ : ℝ} (hb : 0 < betatgl)
    (hk : 0 < κ) : tauDeMaio betatgl κ < tauEstrela betatgl κ := by
  have hi : 0 < 1 / betatgl := by positivity
  have h1 : Real.log (1 / betatgl) ≤ 1 / betatgl - 1 := Real.log_le_sub_one_of_pos hi
  have hp : (3 : ℝ) < π := Real.pi_gt_three
  have e1 : tauDeMaio betatgl κ = Real.log (1 / betatgl) * (1 / (2 * κ)) := by
    unfold tauDeMaio
    ring
  have e2 : tauEstrela betatgl κ = (1 / betatgl) * (4 * π) * (1 / (2 * κ)) := by
    unfold tauEstrela tauDoGerador escalaBW
    field_simp
    ring
  have hk2 : 0 < 1 / (2 * κ) := by positivity
  rw [e1, e2]
  apply mul_lt_mul_of_pos_right _ hk2
  nlinarith

end TGLExt.OTauEstrelaEAEscalaDaCunha
