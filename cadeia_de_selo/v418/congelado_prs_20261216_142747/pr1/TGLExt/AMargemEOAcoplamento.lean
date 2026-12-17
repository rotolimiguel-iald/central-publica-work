import TGLExt.OPassoEOFim
import Mathlib.Tactic

/-!
# A margem e o acoplamento (candidato v418, fora do selo)

[INPUT] «o verbo é o relógio ele conjuga, antes (do salto); durante (processamento), depois (reflexão);
sua estacionariedade é dinâmica»; «então 1/5 é a taxa de acomplamento não mínimo».

A oficina `Verbo418.Margin` fixa o fator do passo em `1/2` (uma meia-vida) e `k = n + 2`, e obtém
`razão ≤ 1/2` sem Nome, `razão > 9/10` com Nome, erro tolerado `1/5`. Aqui o fator do passo é `1 − β` com `β`
qualquer em `(0, 1)` e `k` qualquer.

1. `sem_nome_a_razao_cai`: sem Nome, a razão de duas leituras sucessivas é no máximo `1 − β`.
2. `com_nome_a_razao_fica`: com Nome, a razão é pelo menos `1 − 2ⁿ·(1 − β)ᵏ`.
3. ★ `a_margem_e_o_acoplamento`: paga a cauda (`2ⁿ·(1 − β)ᵏ ≤ β/2`), quem lê a razão com erro menor que `β/4`
   decide: `SAT φ ↔ 1 − 3β/4 < z`.
4. `o_numero_de_passos`: a cauda está paga se e somente se `n·ln 2 + ln(2/β) ≤ k·(−ln(1 − β))`.
5. ★ PAREDE `a_margem_nao_passa_do_acoplamento`: há fórmula sem Nome com razão exatamente `1 − β` e fórmula com
   Nome com razão exatamente `1`; o vão entre os dois lados nunca é maior que `β`.

O que NÃO está aqui: máquina que produza a razão a partir dos símbolos da fórmula com relógio provado. A soma
continua definida sobre o cubo inteiro. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AMargemEOAcoplamento

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Finset

noncomputable section

variable {n : ℕ}

/-- A soma lida depois de `k` passos de fator `r`. -/
def feixe (φ : CNF n) (r : ℝ) (k : ℕ) : ℝ := ∑ x : Fin n → Bool, r ^ (k * custoCNF φ x)

theorem o_feixe_e_positivo (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ) : 0 < feixe φ r k :=
  Finset.sum_pos (fun x _ => pow_pos hr _) Finset.univ_nonempty

theorem com_nome_o_feixe_guarda_o_um (φ : CNF n) (r : ℝ) (hr : 0 ≤ r) (k : ℕ) (h : SAT φ) :
    1 ≤ feixe φ r k := by
  obtain ⟨x, hx⟩ := (sat_e_existir_custo_zero φ).mp h
  have eq : (1 : ℝ) = r ^ (k * custoCNF φ x) := by rw [hx, Nat.mul_zero, pow_zero]
  calc
    (1 : ℝ) = r ^ (k * custoCNF φ x) := eq
    _ ≤ feixe φ r k := Finset.single_le_sum
      (f := fun y => r ^ (k * custoCNF φ y)) (fun y _ => pow_nonneg hr _) (mem_univ x)

/-- Sem Nome, um passo a mais multiplica a soma por no máximo `r`. -/
theorem sem_nome_o_passo_contrai (φ : CNF n) (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ)
    (h : ¬ SAT φ) : feixe φ r (k + 1) ≤ r * feixe φ r k := by
  unfold feixe
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro x _
  have a : 1 ≤ custoCNF φ x := Nat.one_le_iff_ne_zero.mpr
    (fun hx => h ((sat_e_existir_custo_zero φ).mpr ⟨x, hx⟩))
  rw [Nat.add_mul, one_mul, pow_add, mul_comm]
  apply mul_le_mul_of_nonneg_right _ (pow_nonneg h0 _)
  have := pow_le_pow_of_le_one h0 h1 a
  rwa [pow_one] at this

theorem o_passo_nao_aumenta (φ : CNF n) (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ) :
    feixe φ r (k + 1) ≤ feixe φ r k := by
  unfold feixe
  apply Finset.sum_le_sum
  intro x _
  exact pow_le_pow_of_le_one h0 h1 (Nat.mul_le_mul_right _ (Nat.le_succ k))

theorem a_soma_constante (c : ℝ) : (∑ _x : Fin n → Bool, c) = (2 : ℝ) ^ n * c := by
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin,
    nsmul_eq_mul]
  push_cast
  rfl

/-- Com ou sem Nome, um passo muda a soma em no máximo `2ⁿ·rᵏ`. -/
theorem a_mudanca_de_um_passo (φ : CNF n) (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ) :
    feixe φ r k - feixe φ r (k + 1) ≤ (2 : ℝ) ^ n * r ^ k := by
  rw [← a_soma_constante (n := n) (r ^ k)]
  unfold feixe
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro x _
  by_cases e : custoCNF φ x = 0
  · rw [e, Nat.mul_zero, Nat.mul_zero, sub_self]
    exact pow_nonneg h0 _
  · have a := Nat.le_mul_of_pos_right k (Nat.pos_of_ne_zero e)
    exact (sub_le_self _ (pow_nonneg h0 _)).trans (pow_le_pow_of_le_one h0 h1 a)

/-- A razão de duas leituras sucessivas. A amplitude comum cancela. -/
def razao (φ : CNF n) (r : ℝ) (k : ℕ) : ℝ := feixe φ r (k + 1) / feixe φ r k

/-- Sem Nome, a razão é no máximo o fator do passo. -/
theorem sem_nome_a_razao_cai (φ : CNF n) (r : ℝ) (h0 : 0 < r) (h1 : r ≤ 1) (k : ℕ)
    (h : ¬ SAT φ) : razao φ r k ≤ r :=
  (div_le_iff₀ (o_feixe_e_positivo φ r h0 k)).mpr (sem_nome_o_passo_contrai φ r h0.le h1 k h)

/-- Com Nome, a razão fica a menos da cauda `2ⁿ·rᵏ` do um. -/
theorem com_nome_a_razao_fica (φ : CNF n) (r : ℝ) (h0 : 0 < r) (h1 : r ≤ 1) (k : ℕ)
    (h : SAT φ) : 1 - (2 : ℝ) ^ n * r ^ k ≤ razao φ r k := by
  have hp := o_feixe_e_positivo φ r h0 k
  rw [razao, le_div_iff₀ hp]
  have a := com_nome_o_feixe_guarda_o_um φ r h0.le k h
  have b := a_mudanca_de_um_passo φ r h0.le h1 k
  have c : 0 ≤ (2 : ℝ) ^ n * r ^ k := mul_nonneg (pow_nonneg (by norm_num) n) (pow_nonneg h0.le k)
  nlinarith [mul_nonneg c (sub_nonneg.mpr a)]

theorem a_razao_nao_passa_de_um (φ : CNF n) (r : ℝ) (h0 : 0 < r) (h1 : r ≤ 1) (k : ℕ) :
    razao φ r k ≤ 1 :=
  (div_le_one (o_feixe_e_positivo φ r h0 k)).mpr (o_passo_nao_aumenta φ r h0.le h1 k)

/-- ★ **A MARGEM É O ACOPLAMENTO.** Com o passo `1 − β` e a cauda paga, quem lê a razão com erro menor que
`β/4` decide a fórmula. -/
theorem a_margem_e_o_acoplamento (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ)
    (cauda : (2 : ℝ) ^ n * (1 - β) ^ k ≤ β / 2) (z : ℝ)
    (h : |z - razao φ (1 - β) k| < β / 4) :
    SAT φ ↔ 1 - 3 * β / 4 < z := by
  obtain ⟨lo, hi⟩ := abs_lt.mp h
  have p0 : 0 < 1 - β := by linarith
  have p1 : 1 - β ≤ 1 := by linarith
  constructor
  · intro hs
    linarith [com_nome_a_razao_fica φ (1 - β) p0 p1 k hs]
  · intro hz
    by_contra hn
    linarith [sem_nome_a_razao_cai φ (1 - β) p0 p1 k hn]

/-- O número de passos que paga a cauda: depende de `n` e de `β`. -/
theorem o_numero_de_passos (n : ℕ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ) :
    (2 : ℝ) ^ n * (1 - β) ^ k ≤ β / 2 ↔
      (n : ℝ) * Real.log 2 + Real.log (2 / β) ≤ (k : ℝ) * (-Real.log (1 - β)) := by
  have hr : 0 < 1 - β := by linarith
  have h2 : (0 : ℝ) < 2 := by norm_num
  have hl : 0 < (2 : ℝ) ^ n * (1 - β) ^ k := mul_pos (pow_pos h2 n) (pow_pos hr k)
  have hβ2 : 0 < β / 2 := by linarith
  have e : Real.log ((2 : ℝ) ^ n * (1 - β) ^ k) =
      (n : ℝ) * Real.log 2 + (k : ℝ) * Real.log (1 - β) := by
    rw [Real.log_mul (pow_pos h2 n).ne' (pow_pos hr k).ne', Real.log_pow, Real.log_pow]
  have e2 : Real.log (β / 2) = -Real.log (2 / β) := by
    rw [Real.log_div hb.ne' h2.ne', Real.log_div h2.ne' hb.ne']
    ring
  constructor
  · intro h
    have t := Real.log_le_log hl h
    rw [e, e2] at t
    linarith
  · intro h
    have t : Real.log ((2 : ℝ) ^ n * (1 - β) ^ k) ≤ Real.log (β / 2) := by
      rw [e, e2]
      linarith
    exact (Real.log_le_log_iff hl hβ2).mp t

/-- Na cláusula vazia sozinha (sem Nome) a razão é exatamente o fator do passo. -/
theorem na_clausula_vazia_a_razao_e_o_passo (n : ℕ) (r : ℝ) (h0 : 0 < r) (k : ℕ) :
    razao ([[]] : CNF n) r k = r := by
  have c : ∀ x : Fin n → Bool, custoCNF ([[]] : CNF n) x = 1 := fun x => by
    simp [custoCNF, satisfeita]
  have s : ∀ j : ℕ, feixe ([[]] : CNF n) r j = (2 : ℝ) ^ n * r ^ j := fun j => by
    unfold feixe
    simp only [c, Nat.mul_one]
    exact a_soma_constante (r ^ j)
  have hp : (2 : ℝ) ^ n * r ^ k ≠ 0 := (mul_pos (pow_pos (by norm_num) n) (pow_pos h0 k)).ne'
  rw [razao, s, s, div_eq_iff hp, pow_succ]
  ring

/-- Na fórmula vazia (com Nome) a razão é exatamente um. -/
theorem na_formula_vazia_a_razao_e_um (n : ℕ) (r : ℝ) (h0 : 0 < r) (k : ℕ) :
    razao ([] : CNF n) r k = 1 := by
  have s : ∀ j : ℕ, feixe ([] : CNF n) r j = (2 : ℝ) ^ n * 1 := fun j => by
    unfold feixe
    simp only [custoCNF, List.countP_nil, Nat.mul_zero, pow_zero]
    exact a_soma_constante 1
  have hp : (2 : ℝ) ^ n * 1 ≠ 0 := by positivity
  rw [razao, s, s, div_self hp]

/-- ★ **PAREDE.** O vão entre o lado com Nome e o lado sem Nome nunca passa de `β`: os dois extremos são
alcançados em toda dimensão e em todo número de passos. -/
theorem a_margem_nao_passa_do_acoplamento (n : ℕ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ) :
    (∀ φ : CNF n, razao φ (1 - β) k ≤ 1) ∧
    ∃ φ ψ : CNF n, ¬ SAT φ ∧ SAT ψ ∧ razao φ (1 - β) k = 1 - β ∧ razao ψ (1 - β) k = 1 := by
  have p0 : 0 < 1 - β := by linarith
  refine ⟨fun φ => a_razao_nao_passa_de_um φ (1 - β) p0 (by linarith) k, [[]], [], ?_, ?_,
    na_clausula_vazia_a_razao_e_o_passo n (1 - β) p0 k, na_formula_vazia_a_razao_e_um n (1 - β) p0 k⟩
  · rintro ⟨x, hx⟩
    have t := hx [] (by simp)
    simp [satisfeita] at t
  · exact ⟨fun _ => false, by simp⟩

/-- Leitura da oficina `Verbo418.Margin`: com o passo `1/2` e `k = n + 2` a cauda vale `1/4 = β/2`. -/
theorem na_meia_vida_a_cauda_esta_paga (n : ℕ) :
    (2 : ℝ) ^ n * (1 - 1 / 2) ^ (n + 2) ≤ (1 / 2 : ℝ) / 2 := by
  have c : (2 : ℝ) ^ n * (1 / 2 : ℝ) ^ n = 1 := by rw [← mul_pow]; norm_num
  have e : (1 - 1 / 2 : ℝ) = 1 / 2 := by norm_num
  rw [e, pow_add]
  nlinarith [c]

end

end TGLExt.AMargemEOAcoplamento
