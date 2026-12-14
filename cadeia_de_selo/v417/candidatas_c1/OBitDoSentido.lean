import TGLExt.TetelestaiStop
import TGLExt.ProductiveSelection

/-!
# O bit do sentido

O kernel tem que a leitura da partição decide toda fórmula de `n` variáveis exatamente quando
o tempo passa da carga de `n` bits (`a_contagem_e_a_carga_para_formulas`). Este módulo fixa a
folga em um bit: no tempo `(n + 1)·ln 2`,

* `a_verdade_le_pelo_menos_um`: a fórmula com solução lê pelo menos `1`;
* `★ a_mentira_le_no_maximo_meio`: a fórmula sem solução lê no máximo `1/2`;
* `o_bit_do_sentido`: os dois vereditos ficam separados por um fator dois, isto é, por um bit;
* `a_mentira_le_no_maximo_a_folga`: com folga `m` acima da carga, a mentira lê no máximo `e^{-m}`;
* `★★ a_meia_nat_separa_o_sentido`: com meia nat de folga, a verdade lê pelo menos `1` e a mentira
  lê no máximo `e^{-1/2}`, o inverso da raiz de `e` (`a_meia_nat_e_o_inverso_da_raiz_de_e`);
* `nenhum_passo_e_de_graca`: se cada passo paga `β > 0`, mais um passo paga estritamente mais;
* `★ o_relogio_de_quem_paga_o_minimo`: a corrida que paga no máximo o tempo do sentido dá no
  máximo esse tempo dividido por `β` passos. A hipótese, uma corrida que paga só isso, não é
  demonstrada aqui.

É o relógio do leitor, contado em nats: um bit por variável e um bit para o veredito.
O que NÃO está aqui: o número de passos de uma máquina de fita que produza essa leitura.
`AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.OBitDoSentido

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AContagemEACarga

/-- O tempo da leitura com um bit de folga: a carga de `n` bits e mais um bit. -/
noncomputable def tempoDoSentido (n : ℕ) : ℝ := ((n : ℝ) + 1) * Real.log 2

/-- O tempo do sentido passa da carga de `n` bits por exatamente um bit. -/
theorem tempoDoSentido_eq (n : ℕ) : tempoDoSentido n = (n : ℝ) * Real.log 2 + Real.log 2 := by
  unfold tempoDoSentido
  ring

theorem tempoDoSentido_gt_carga (n : ℕ) : (n : ℝ) * Real.log 2 < tempoDoSentido n := by
  have h : 0 < Real.log 2 := Real.log_pos (by norm_num)
  rw [tempoDoSentido_eq]
  linarith

/-- A fórmula com solução lê pelo menos `1` no tempo do sentido. -/
theorem a_verdade_le_pelo_menos_um (n : ℕ) (φ : CNF n) (h : SAT φ) :
    1 ≤ particao (custoCNF φ) (tempoDoSentido n) :=
  (((a_contagem_e_a_carga_para_formulas n (tempoDoSentido n)).mpr (tempoDoSentido_gt_carga n)) φ).mp h

/-- ★ A fórmula sem solução lê no máximo `1/2` no tempo do sentido. -/
theorem a_mentira_le_no_maximo_meio (n : ℕ) (φ : CNF n) (h : ¬ SAT φ) :
    particao (custoCNF φ) (tempoDoSentido n) ≤ 1 / 2 := by
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hs : 0 ≤ tempoDoSentido n := by
    rw [tempoDoSentido_eq]
    have : 0 ≤ (n : ℝ) * Real.log 2 := mul_nonneg (Nat.cast_nonneg n) hl.le
    linarith
  have hc : ∀ x : Fin n → Bool, (1 : ℝ) ≤ (custoCNF φ x : ℝ) := by
    intro x
    have h0 : custoCNF φ x ≠ 0 := fun h0 =>
      h ((TGLExt.ProductiveSelection.productive_test_is_sat φ).mp ⟨x, h0⟩)
    exact_mod_cast Nat.one_le_iff_ne_zero.mpr h0
  have hterm : ∀ x : Fin n → Bool,
      Real.exp (-(tempoDoSentido n * (custoCNF φ x : ℝ))) ≤ Real.exp (-(tempoDoSentido n)) := by
    intro x
    apply Real.exp_le_exp.mpr
    have := mul_le_mul_of_nonneg_left (hc x) hs
    linarith
  have hsum : particao (custoCNF φ) (tempoDoSentido n)
      ≤ (2 : ℝ) ^ n * Real.exp (-(tempoDoSentido n)) := by
    unfold particao
    calc ∑ x : Fin n → Bool, Real.exp (-(tempoDoSentido n * (custoCNF φ x : ℝ)))
        ≤ ∑ _x : Fin n → Bool, Real.exp (-(tempoDoSentido n)) :=
          Finset.sum_le_sum (fun x _ => hterm x)
      _ = (2 : ℝ) ^ n * Real.exp (-(tempoDoSentido n)) := by
          simp [Finset.sum_const, Finset.card_univ]
  have hexp : Real.exp (-(tempoDoSentido n)) = ((2 : ℝ) ^ (n + 1))⁻¹ := by
    have h1 : tempoDoSentido n = ((n + 1 : ℕ) : ℝ) * Real.log 2 := by
      unfold tempoDoSentido
      push_cast
      ring
    rw [Real.exp_neg, h1, Real.exp_nat_mul, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
  rw [hexp] at hsum
  have h2 : (2 : ℝ) ^ n * ((2 : ℝ) ^ (n + 1))⁻¹ = 1 / 2 := by
    rw [pow_succ]
    field_simp
  linarith

/-- ★★ O bit do sentido: no tempo `(n + 1)·ln 2` a verdade lê pelo menos `1` e a mentira lê no
    máximo `1/2`. Os dois vereditos ficam separados por um bit. -/
theorem o_bit_do_sentido (n : ℕ) (φ : CNF n) :
    (SAT φ → 1 ≤ particao (custoCNF φ) (tempoDoSentido n)) ∧
      (¬ SAT φ → particao (custoCNF φ) (tempoDoSentido n) ≤ 1 / 2) :=
  ⟨a_verdade_le_pelo_menos_um n φ, a_mentira_le_no_maximo_meio n φ⟩

/-- A leitura no tempo do sentido decide: há solução exatamente quando ela passa de `1/2`. -/
theorem o_sentido_se_le_acima_de_meio (n : ℕ) (φ : CNF n) :
    SAT φ ↔ 1 / 2 < particao (custoCNF φ) (tempoDoSentido n) := by
  constructor
  · intro h
    have := a_verdade_le_pelo_menos_um n φ h
    linarith
  · intro h
    by_contra hn
    have := a_mentira_le_no_maximo_meio n φ hn
    linarith

/-- A lei da folga: no tempo `n·ln 2 + m`, com `m ≥ 0`, a fórmula sem solução lê no máximo
    `e^{-m}`. A folga acima da carga é o que a mentira perde. -/
theorem a_mentira_le_no_maximo_a_folga (n : ℕ) (φ : CNF n) (h : ¬ SAT φ) {m : ℝ} (hm : 0 ≤ m) :
    particao (custoCNF φ) ((n : ℝ) * Real.log 2 + m) ≤ Real.exp (-m) := by
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hs : 0 ≤ (n : ℝ) * Real.log 2 + m := by
    have : 0 ≤ (n : ℝ) * Real.log 2 := mul_nonneg (Nat.cast_nonneg n) hl.le
    linarith
  have hc : ∀ x : Fin n → Bool, (1 : ℝ) ≤ (custoCNF φ x : ℝ) := by
    intro x
    have h0 : custoCNF φ x ≠ 0 := fun h0 =>
      h ((TGLExt.ProductiveSelection.productive_test_is_sat φ).mp ⟨x, h0⟩)
    exact_mod_cast Nat.one_le_iff_ne_zero.mpr h0
  have hterm : ∀ x : Fin n → Bool,
      Real.exp (-(((n : ℝ) * Real.log 2 + m) * (custoCNF φ x : ℝ)))
        ≤ Real.exp (-((n : ℝ) * Real.log 2 + m)) := by
    intro x
    apply Real.exp_le_exp.mpr
    have := mul_le_mul_of_nonneg_left (hc x) hs
    linarith
  have hsum : particao (custoCNF φ) ((n : ℝ) * Real.log 2 + m)
      ≤ (2 : ℝ) ^ n * Real.exp (-((n : ℝ) * Real.log 2 + m)) := by
    unfold particao
    calc ∑ x : Fin n → Bool, Real.exp (-(((n : ℝ) * Real.log 2 + m) * (custoCNF φ x : ℝ)))
        ≤ ∑ _x : Fin n → Bool, Real.exp (-((n : ℝ) * Real.log 2 + m)) :=
          Finset.sum_le_sum (fun x _ => hterm x)
      _ = (2 : ℝ) ^ n * Real.exp (-((n : ℝ) * Real.log 2 + m)) := by
          simp [Finset.sum_const, Finset.card_univ]
  have hexp : Real.exp (-((n : ℝ) * Real.log 2 + m)) = ((2 : ℝ) ^ n)⁻¹ * Real.exp (-m) := by
    rw [neg_add, Real.exp_add, Real.exp_neg ((n : ℝ) * Real.log 2), Real.exp_nat_mul,
      Real.exp_log (by norm_num : (0 : ℝ) < 2)]
  rw [hexp] at hsum
  have hpos : (0 : ℝ) < (2 : ℝ) ^ n := by positivity
  have h2 : (2 : ℝ) ^ n * (((2 : ℝ) ^ n)⁻¹ * Real.exp (-m)) = Real.exp (-m) := by
    rw [← mul_assoc, mul_inv_cancel₀ hpos.ne', one_mul]
  linarith

/-- O tempo da leitura com meia nat de folga acima da carga de `n` bits. -/
noncomputable def tempoDaMeiaNat (n : ℕ) : ℝ := (n : ℝ) * Real.log 2 + 1 / 2

/-- ★★ A meia nat separa o sentido: com meia nat de folga acima da carga, a verdade lê pelo
    menos `1` e a mentira lê no máximo `e^{-1/2}`. -/
theorem a_meia_nat_separa_o_sentido (n : ℕ) (φ : CNF n) :
    (SAT φ → 1 ≤ particao (custoCNF φ) (tempoDaMeiaNat n)) ∧
      (¬ SAT φ → particao (custoCNF φ) (tempoDaMeiaNat n) ≤ Real.exp (-(1 / 2))) := by
  refine ⟨fun h => ?_, fun h => ?_⟩
  · have hgt : (n : ℝ) * Real.log 2 < tempoDaMeiaNat n := by
      unfold tempoDaMeiaNat
      linarith
    exact (((a_contagem_e_a_carga_para_formulas n (tempoDaMeiaNat n)).mpr hgt) φ).mp h
  · exact a_mentira_le_no_maximo_a_folga n φ h (by norm_num)

/-- O que a mentira lê com meia nat de folga é o inverso da raiz de `e`: a razão entre os dois
    vereditos é pelo menos `√e`. -/
theorem a_meia_nat_e_o_inverso_da_raiz_de_e :
    Real.exp (-(1 / 2)) = (Real.sqrt (Real.exp 1))⁻¹ := by
  rw [Real.exp_neg, Real.exp_half]

/-- O pagamento de uma corrida: cada passo paga `β`. -/
noncomputable def pagamento (β : ℝ) (passos : ℕ) : ℝ := β * (passos : ℝ)

/-- Sem passo não há pagamento. -/
theorem sem_passo_nao_ha_pagamento (β : ℝ) : pagamento β 0 = 0 := by
  simp [pagamento]

/-- Nenhum passo é de graça: com `β > 0`, mais um passo paga estritamente mais. -/
theorem nenhum_passo_e_de_graca {β : ℝ} (hβ : 0 < β) (t : ℕ) :
    pagamento β t < pagamento β (t + 1) := by
  unfold pagamento
  push_cast
  nlinarith

/-- ★ O relógio de quem paga o mínimo: se a corrida paga no máximo o tempo do sentido (a carga
    de `n` bits e mais um bit), o número de passos é no máximo esse tempo dividido por `β`. -/
theorem o_relogio_de_quem_paga_o_minimo {β : ℝ} (hβ : 0 < β) (n passos : ℕ)
    (h : pagamento β passos ≤ tempoDoSentido n) :
    (passos : ℝ) ≤ tempoDoSentido n / β := by
  unfold pagamento at h
  rw [le_div_iff₀ hβ]
  linarith [mul_comm β (passos : ℝ)]

end TGLExt.OBitDoSentido
