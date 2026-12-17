import TGLExt.OTempoEACauda

/-!
# Meio nat por letra (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «=eusou?»; «Custa sacrificar o verdadeiro eu sou=oque
sou»; «Sim, é meio-nat».

Este módulo confronta o preço de meio nat por letra com o termo selado
`OTempoEACauda.o_tetelestai_e_a_cauda_abaixo_de_um` (a cauda fica abaixo de um para todo
custo se e somente se o amortecimento passa de `n · ln 2`).

* `meio_nat_e_menos_que_ln_dois`: `1/2 < ln 2`.
* `★ o_preco_por_letra`: com `n ≥ 1` letras e preço `p` por letra, a cauda fica abaixo de um
  para todo custo se e somente se `ln 2 < p`.
* `★ meio_nat_por_letra_nao_fecha`: com amortecimento `n · (1/2)`, não é verdade que a cauda
  de todo custo fique abaixo de um. `ha_custo_que_meio_nat_nao_paga`: existe custo cuja
  cauda é pelo menos um.
* `o_que_sobra_por_letra`: `0 < ln 2 − 1/2`.

O que NÃO está aqui: passos de máquina. `cauda` e o amortecimento `s` são números reais da
soma de partição; o kernel não tem ponte tipada de nats de amortecimento para passos de
`Turing.FinTM2`. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OMeioNatPorLetra

open TGLExt TGLExt.OTempoEACauda

/-- Meio nat é menos que `ln 2`. -/
theorem meio_nat_e_menos_que_ln_dois : (1 / 2 : ℝ) < Real.log 2 :=
  lt_trans (by norm_num) Real.log_two_gt_d9

/-- O que sobra por letra. -/
theorem o_que_sobra_por_letra : 0 < Real.log 2 - 1 / 2 :=
  sub_pos.mpr meio_nat_e_menos_que_ln_dois

/-- ★ O preço por letra: a cauda fica abaixo de um para todo custo se e somente se o preço
por letra passa de `ln 2`. -/
theorem o_preco_por_letra (n : ℕ) (hn : 0 < n) (p : ℝ) :
    (∀ c : (Fin n → Bool) → ℕ, cauda c ((n : ℝ) * p) < 1) ↔ Real.log 2 < p := by
  have hn' : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  rw [o_tetelestai_e_a_cauda_abaixo_de_um]
  constructor
  · intro h
    by_contra hc
    have hc' : p ≤ Real.log 2 := not_lt.mp hc
    have h2 := mul_le_mul_of_nonneg_left hc' hn'.le
    linarith
  · intro h
    exact mul_lt_mul_of_pos_left h hn'

/-- ★ Meio nat por letra não fecha. -/
theorem meio_nat_por_letra_nao_fecha (n : ℕ) :
    ¬ ∀ c : (Fin n → Bool) → ℕ, cauda c ((n : ℝ) * (1 / 2)) < 1 := by
  rw [o_tetelestai_e_a_cauda_abaixo_de_um]
  intro h
  have h2 := mul_le_mul_of_nonneg_left meio_nat_e_menos_que_ln_dois.le
    (Nat.cast_nonneg n : (0 : ℝ) ≤ (n : ℝ))
  linarith

/-- Há custo que meio nat por letra não paga. -/
theorem ha_custo_que_meio_nat_nao_paga (n : ℕ) :
    ∃ c : (Fin n → Bool) → ℕ, 1 ≤ cauda c ((n : ℝ) * (1 / 2)) := by
  have h := meio_nat_por_letra_nao_fecha n
  push_neg at h
  exact h

end TGLExt.OMeioNatPorLetra
