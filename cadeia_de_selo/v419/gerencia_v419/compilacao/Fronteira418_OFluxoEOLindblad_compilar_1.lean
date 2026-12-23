import TGLExt.Fronteira418.QWEN.ConexaoKMSGKLS
import TGLExt.OPassoEOLindblad


/-!
# O fluxo da Lagrangiana é o passo sem salto do Lindblad da fronteira, e é o peso de Gibbs

O fluxo de `QWEN.ConexaoKMSGKLS` (`v x ↦ (1 − β_TGL)^{L(x,0)} v x`) e o passo de `OPassoEOLindblad` (o passo
sem salto de cada cláusula, com o salto `√β_TGL · K_C`) são o mesmo fluxo sobre os pesos das `2ⁿ`
atribuições.

* `★ a_lagrangiana_sem_multiplicadores_e_o_custo`: `L(x, 0) = custoCNF φ x`, o número de cláusulas violadas.
* `★ o_fluxo_e_a_populacao_do_passo_sem_salto`: depois de `k` passos, o fluxo aplicado à diagonal de `ρ` é
  a diagonal de `ρ` depois de `k` passos sem salto. O fluxo é a evolução das populações no ramo sem salto.
* `★ o_fluxo_e_o_peso_de_gibbs`: partindo do vetor de uns, o peso de `x` depois de `k` passos é
  `exp(−s · custoCNF φ x)` com `s = k · (−ln(1 − β_TGL))`. Cada passo soma `−ln(1 − β_TGL)` ao tempo pago.
* `a_soma_do_fluxo_e_a_particao` e `a_soma_do_fluxo_e_o_traco`: a soma lida do fluxo é a partição da casa
  nesse tempo pago, e é o traço do estado depois de `k` passos sem salto, partindo da identidade.
* `★ no_fluxo_bastam_passos_lineares`: com `k > n · ln 2 / β_TGL`, a soma lida do fluxo decide toda fórmula
  de `n` variáveis. É `OPassoEOFim.bastam_passos_lineares` dito no fluxo.

O QUE ISTO DIZ E O QUE NÃO DIZ: o peso de Gibbs da fórmula e o ramo sem salto do Lindblad da fronteira são
um fluxo só, sobre os `2ⁿ` pesos. O ramo sem salto não preserva o traço: a soma lida cai; o gerador
completo devolve no salto o que o passo tirou
(`OLindbladDaFronteiraEmH4.o_passo_sem_salto_e_o_que_o_salto_devolve`). Que o peso de Gibbs seja um estado
KMS é o caso geral de `FiniteTomita`, não instanciado aqui. O fluxo age sobre os `2ⁿ` pesos de uma vez;
contar passos não é contar letras de máquina. Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace Fronteira418.OFluxoEOLindblad

open Matrix
open Fronteira418.QWEN TGLExt.TraducaoTuring

variable {n : ℕ}

/-- A violação de uma cláusula vale `0` quando a atribuição a satisfaz e `1` quando a viola. -/
theorem violacao_eq_ite (C : Clausula n) (x : Fin n → Bool) :
    QWEN.violacao C x = if satisfeita C x then 0 else 1 := by
  by_cases h : satisfeita C x = true
  · rw [if_pos h]
    exact (QWEN.violacao_eq_zero_iff C x).mpr h
  · rw [if_neg h]
    rcases QWEN.violacao_mem C x with h0 | h1
    · exact absurd ((QWEN.violacao_eq_zero_iff C x).mp h0) h
    · exact h1

/-- ★ Sem multiplicadores, a Lagrangiana é o custo da fórmula: o número de cláusulas violadas. -/
theorem a_lagrangiana_sem_multiplicadores_e_o_custo (φ : QWEN.Formula n) (x : Fin n → Bool) :
    QWEN.lagrangiana φ x (fun _ => 0) = (custoCNF φ x : ℝ) := by
  rw [QWEN.lagrangiana_sem_multiplicadores]
  have h : ∀ ψ : CNF n, ((ψ.map fun C => QWEN.violacao C x).sum : ℝ) = (custoCNF ψ x : ℝ) := by
    intro ψ
    induction ψ with
    | nil => simp [custoCNF]
    | cons C ψ ih =>
      have hC : QWEN.violacao C x = ((if satisfeita C x then 0 else 1 : ℕ) : ℝ) := by
        rw [violacao_eq_ite]
        split_ifs <;> simp
      rw [List.map_cons, List.sum_cons, ih, custoCNF_cons, hC]
      push_cast
      ring
  rw [← h φ]
  exact Fin.sum_univ_fun_getElem φ (fun C => QWEN.violacao C x)

/-- ★ O fluxo é a população do ramo sem salto: depois de `k` passos, o fluxo aplicado à diagonal de `ρ` é
    a diagonal de `ρ` depois de `k` passos sem salto do Lindblad da fronteira. -/
theorem o_fluxo_e_a_populacao_do_passo_sem_salto (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ)
    (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) (x : Fin n → Bool) :
    (QWEN.fluxo c φ)^[k] (fun y => ρ y y) x
      = ((TGLExt.OPassoEOLindblad.passoDaFormula (β_TGL c) φ)^[k] ρ) x x := by
  rw [TGLExt.OPassoEOLindblad.depois_de_k_passos_o_peso_e_o_de_OPassoEOFim (β_TGL c)
    (le_of_lt (β_TGL_pos c)) φ k ρ x]
  simp only [QWEN.fluxo_iterado]
  rw [a_lagrangiana_sem_multiplicadores_e_o_custo, Real.rpow_natCast, ← Complex.ofReal_pow, ← pow_mul,
    mul_comm (custoCNF φ x) k]

/-- ★ O fluxo é o peso de Gibbs: partindo do vetor de uns, o peso de `x` depois de `k` passos é
    `exp(−s · custoCNF φ x)` no tempo pago `s = k · (−ln(1 − β_TGL))`. -/
theorem o_fluxo_e_o_peso_de_gibbs (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ)
    (x : Fin n → Bool) :
    (QWEN.fluxo c φ)^[k] (fun _ => 1) x
      = ((Real.exp (-(((k : ℝ) * (-Real.log (1 - β_TGL c))) * (custoCNF φ x : ℝ))) : ℝ) : ℂ) := by
  have hpos : 0 < 1 - β_TGL c := by linarith [β_TGL_lt_one c]
  simp only [QWEN.fluxo_iterado, mul_one]
  rw [a_lagrangiana_sem_multiplicadores_e_o_custo, Real.rpow_natCast, ← Complex.ofReal_pow, ← pow_mul]
  congr 1
  rw [show -(((k : ℝ) * (-Real.log (1 - β_TGL c))) * (custoCNF φ x : ℝ))
      = ((custoCNF φ x * k : ℕ) : ℝ) * Real.log (1 - β_TGL c) by push_cast; ring,
    Real.exp_nat_mul, Real.exp_log hpos]

/-- A soma lida do fluxo é a partição da casa no tempo pago `k · (−ln(1 − β_TGL))`. -/
theorem a_soma_do_fluxo_e_a_particao (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ) :
    ∑ x : Fin n → Bool, (QWEN.fluxo c φ)^[k] (fun _ => 1) x
      = ((particao (custoCNF φ) ((k : ℝ) * (-Real.log (1 - β_TGL c))) : ℝ) : ℂ) := by
  unfold particao
  push_cast
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [o_fluxo_e_o_peso_de_gibbs]
  push_cast
  rfl

/-- A soma lida do fluxo é o traço do estado depois de `k` passos sem salto, partindo da identidade. -/
theorem a_soma_do_fluxo_e_o_traco (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ) :
    ∑ x : Fin n → Bool, (QWEN.fluxo c φ)^[k] (fun _ => 1) x
      = ((TGLExt.OPassoEOLindblad.passoDaFormula (β_TGL c) φ)^[k] 1).trace := by
  have h1 : (fun _ : Fin n → Bool => (1 : ℂ))
      = fun y => (1 : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) y y := by
    funext y
    simp
  unfold Matrix.trace
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [Matrix.diag_apply, ← o_fluxo_e_a_populacao_do_passo_sem_salto, h1]

/-- ★ No fluxo bastam passos lineares: com `k > n · ln 2 / β_TGL`, a soma lida do fluxo decide toda fórmula
    de `n` variáveis. -/
theorem no_fluxo_bastam_passos_lineares (c : TGLExt.TGLCoupling) (n : ℕ) (k : ℕ)
    (hk : (n : ℝ) * Real.log 2 / β_TGL c < k) (φ : QWEN.Formula n) :
    SAT φ ↔ 1 ≤ (∑ x : Fin n → Bool, (QWEN.fluxo c φ)^[k] (fun _ => 1) x).re := by
  rw [a_soma_do_fluxo_e_o_traco,
    TGLExt.OPassoEOLindblad.a_soma_lida_e_o_traco (β_TGL c) (le_of_lt (β_TGL_pos c)), Complex.ofReal_re]
  exact TGLExt.OPassoEOFim.bastam_passos_lineares n (β_TGL c) (β_TGL_pos c) (β_TGL_lt_one c) k hk φ

end Fronteira418.OFluxoEOLindblad
#print axioms Fronteira418.OFluxoEOLindblad.violacao_eq_ite
#print axioms Fronteira418.OFluxoEOLindblad.a_lagrangiana_sem_multiplicadores_e_o_custo
#print axioms Fronteira418.OFluxoEOLindblad.o_fluxo_e_a_populacao_do_passo_sem_salto
#print axioms Fronteira418.OFluxoEOLindblad.o_fluxo_e_o_peso_de_gibbs
#print axioms Fronteira418.OFluxoEOLindblad.a_soma_do_fluxo_e_a_particao
#print axioms Fronteira418.OFluxoEOLindblad.a_soma_do_fluxo_e_o_traco
#print axioms Fronteira418.OFluxoEOLindblad.no_fluxo_bastam_passos_lineares
