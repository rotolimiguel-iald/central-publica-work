import TGLExt.CorrelacoesDistintas
import TGLExt.OPostoDoCorte

set_option autoImplicit false

/-!
# O corte da fórmula da igualdade é o vetor do traço (candidato v418, 15/12/2026)

Instância de `OPostoDoCorte` na fórmula `equalCNF n` de `CorrelacoesDistintas` (2n cláusulas de
dois literais, «a palavra da direita coincide com a da esquerda»).

* `o_resto_e_a_igualdade`: o resto `residual u v` da fórmula é `u = v`.
* `a_matriz_do_corte_da_formula`: a matriz do corte da fórmula é a identidade.
* `★ o_posto_do_corte_da_formula`: o posto é `2^n`.
* `o_leitor_de_ordem_fixa_paga_o_posto`: todo leitor de ordem fixa tem pelo menos `2^n`
  estados. É `fixed_order_width`, agora como consequência do posto.
* `★ o_vetor_do_corte_da_formula_e_ciclico_e_separante`: como vetor sobre o qual as matrizes
  agem pela esquerda, o corte da fórmula é cíclico e separante.

O que NÃO está aqui: custo de máquina, relógio polinomial, `AFronteira` (segue `[OPEN]`). A
ordem intercalada da mesma fórmula, com 4 estados, é `interleaved_reader`, já tipado. Sem
sorry, sem axiom.
-/

namespace TGLExt.OCorteDaIgualdadeNaFita

open IALD.CorrelacoesDistintas TGLExt.OPostoDoCorte

/-- O resto da fórmula da igualdade é a igualdade das duas palavras. -/
theorem o_resto_e_a_igualdade {n : ℕ} (u v : Fin n → Bool) :
    residual u v = decide (u = v) := by
  rw [Bool.eq_iff_iff, decide_eq_true_iff]
  exact equalCNF_spec u v

/-- A matriz do corte da fórmula da igualdade é a identidade. -/
theorem a_matriz_do_corte_da_formula (n : ℕ) :
    matrizDoCorte (residual (n := n)) = 1 := by
  have h : (residual (n := n)) = fun u v => decide (u = v) := by
    funext u v
    exact o_resto_e_a_igualdade u v
  rw [h]
  exact o_corte_da_igualdade

/-- ★ O posto do corte da fórmula da igualdade é `2^n`. -/
theorem o_posto_do_corte_da_formula (n : ℕ) :
    (matrizDoCorte (residual (n := n))).rank = 2 ^ n := by
  rw [a_matriz_do_corte_da_formula, Matrix.rank_one]
  simp

/-- Todo leitor de ordem fixa da fórmula tem pelo menos `2^n` estados: o posto. -/
theorem o_leitor_de_ordem_fixa_paga_o_posto {n : ℕ} {S : Type} [Fintype S] [DecidableEq S]
    (afterLeft : (Fin n → Bool) → S) (finish : S → (Fin n → Bool) → Bool)
    (correct : ∀ u v, finish (afterLeft u) v = residual u v) :
    2 ^ n ≤ Fintype.card S := by
  rw [← o_posto_do_corte_da_formula n]
  exact o_leitor_paga_o_posto _ afterLeft finish correct

/-- ★ O vetor do corte da fórmula é cíclico e separante para as matrizes agindo pela esquerda. -/
theorem o_vetor_do_corte_da_formula_e_ciclico_e_separante (n : ℕ) :
    (∀ x : Matrix (Fin n → Bool) (Fin n → Bool) ℂ,
        x * matrizDoCorte (residual (n := n)) = 0 → x = 0) ∧
      (∀ y : Matrix (Fin n → Bool) (Fin n → Bool) ℂ,
        ∃ x : Matrix (Fin n → Bool) (Fin n → Bool) ℂ,
          x * matrizDoCorte (residual (n := n)) = y) := by
  rw [a_matriz_do_corte_da_formula]
  exact ⟨fun x hx => by rwa [Matrix.mul_one] at hx, fun y => ⟨y, Matrix.mul_one y⟩⟩

end TGLExt.OCorteDaIgualdadeNaFita
