import Mathlib
import TGLExt.OCustoDeUmaAplicacao

/-!
# O piso do custo

O passo `r` tira informação da leitura: na aplicação `k`, `ln feixe(k) − ln feixe(k+1)` nats. A energia do
estado nessa aplicação (o funcional `A_C`, `OCustoDeUmaAplicacao.energia`) paga essa informação.

1. ★ `o_passo_cobra_a_informacao`: `ln feixe(k) − ln feixe(k+1) ≤ (−ln r)·energia(k)`. A prova é a reta
   tangente da exponencial, `1 + t ≤ eᵗ`, somada com os pesos do estado: a desigualdade de Jensen para `x ↦ rˣ`.
2. ★ `o_piso_do_custo`: somada ao longo de `K` aplicações, `n·ln 2 − ln feixe(K) ≤ (−ln r)·∑_{k<K} energia(k)`.
   Em `k = 0` o feixe são as `2ⁿ` palavras; `n·ln 2 − ln feixe(K)` é a informação que as `K` aplicações tiraram.
3. ★ `o_piso_do_custo_em_beta`: com o passo `1 − β`, a energia somada é pelo menos a informação tirada dividida
   por `−ln(1 − β)`: cada nat tirado custa ao menos `1/(−ln(1 − β))` de energia.

Com `o_custo_total_em_energia` (a energia somada não passa de `K·m`), a energia paga fica entre a informação
tirada dividida por `−ln(1 − β)` e `K·m`. O piso usa `β`; o teto não.

O que NÃO está aqui: passo de fita. O piso e o teto estão na unidade do funcional; `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OPisoDoCusto

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal TGLExt.AsOrdensDoCorte TGLExt.AMargemEOAcoplamento
open TGLExt.OCustoDeUmaAplicacao

variable {n : ℕ}

/-- A reta tangente da exponencial no ponto `E·ln r`, lida em `rᶜ`. -/
theorem a_reta_tangente (r : ℝ) (hr : 0 < r) (E : ℝ) (c : ℕ) :
    Real.exp (E * Real.log r) * (1 + ((c : ℝ) - E) * Real.log r) ≤ r ^ c := by
  have h1 : r ^ c = Real.exp ((c : ℝ) * Real.log r) := by
    rw [Real.exp_nat_mul, Real.exp_log hr]
  have h2 : Real.exp ((c : ℝ) * Real.log r) =
      Real.exp (E * Real.log r) * Real.exp (((c : ℝ) - E) * Real.log r) := by
    rw [← Real.exp_add]
    congr 1
    ring
  rw [h1, h2]
  have h3 : 1 + ((c : ℝ) - E) * Real.log r ≤ Real.exp (((c : ℝ) - E) * Real.log r) := by
    have := Real.add_one_le_exp (((c : ℝ) - E) * Real.log r)
    linarith
  exact mul_le_mul_of_nonneg_left h3 (Real.exp_pos _).le

/-- ★ **O PASSO COBRA A INFORMAÇÃO.** O que uma aplicação do passo tira da leitura, em nats, não passa de
`−ln r` vezes a energia do estado. -/
theorem o_passo_cobra_a_informacao (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ) :
    Real.log (feixe φ r k) - Real.log (feixe φ r (k + 1)) ≤ (-Real.log r) * energia φ r k := by
  obtain ⟨E, hE⟩ : ∃ E : ℝ, E = energia φ r k := ⟨_, rfl⟩
  obtain ⟨L, hL⟩ : ∃ L : ℝ, L = Real.log r := ⟨_, rfl⟩
  have hp : 0 < feixe φ r k := o_feixe_e_positivo φ r hr k
  have hEf : E * feixe φ r k = numer φ r k := by
    rw [hE, energia, div_mul_cancel₀ _ hp.ne']
  have hsum : (∑ x : Fin n → Bool, r ^ (k * custoCNF φ x) *
      (Real.exp (E * L) * (1 + ((custoCNF φ x : ℝ) - E) * L))) = Real.exp (E * L) * feixe φ r k := by
    have term : ∀ x : Fin n → Bool, r ^ (k * custoCNF φ x) *
        (Real.exp (E * L) * (1 + ((custoCNF φ x : ℝ) - E) * L)) =
        Real.exp (E * L) * r ^ (k * custoCNF φ x)
          + (Real.exp (E * L) * L) * ((custoCNF φ x : ℝ) * r ^ (k * custoCNF φ x))
          - (Real.exp (E * L) * L * E) * r ^ (k * custoCNF φ x) := by
      intro x
      ring
    rw [Finset.sum_congr rfl (fun x _ => term x), Finset.sum_sub_distrib, Finset.sum_add_distrib,
      ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum]
    have hf : (∑ x : Fin n → Bool, r ^ (k * custoCNF φ x)) = feixe φ r k := rfl
    have hn : (∑ x : Fin n → Bool, (custoCNF φ x : ℝ) * r ^ (k * custoCNF φ x)) = numer φ r k := rfl
    rw [hf, hn, ← hEf]
    ring
  have key : Real.exp (E * L) * feixe φ r k ≤ feixe φ r (k + 1) := by
    rw [← hsum]
    unfold feixe
    refine Finset.sum_le_sum (fun x _ => ?_)
    have s : r ^ ((k + 1) * custoCNF φ x) = r ^ (k * custoCNF φ x) * r ^ custoCNF φ x := by
      rw [← pow_add]
      congr 1
      ring
    rw [s, hL]
    exact mul_le_mul_of_nonneg_left (a_reta_tangente r hr E (custoCNF φ x)) (pow_nonneg hr.le _)
  have hpos : 0 < Real.exp (E * L) * feixe φ r k := mul_pos (Real.exp_pos _) hp
  have hlog := Real.log_le_log hpos key
  rw [Real.log_mul (Real.exp_pos _).ne' hp.ne', Real.log_exp] at hlog
  rw [← hL, ← hE]
  have e : (-L) * E = -(E * L) := by ring
  rw [e]
  linarith

/-- ★ **O PISO DO CUSTO.** Somada ao longo de `K` aplicações, a energia paga, vezes `−ln r`, cobre a
informação que as aplicações tiraram das `2ⁿ` palavras. -/
theorem o_piso_do_custo (φ : CNF n) (r : ℝ) (hr : 0 < r) (K : ℕ) :
    (n : ℝ) * Real.log 2 - Real.log (feixe φ r K) ≤
      (-Real.log r) * ∑ k ∈ range K, energia φ r k := by
  have h0 : feixe φ r 0 = (2 : ℝ) ^ n := by
    unfold feixe
    simp only [Nat.zero_mul, pow_zero]
    rw [a_soma_constante (1 : ℝ), mul_one]
  have tel := Finset.sum_range_sub' (fun k => Real.log (feixe φ r k)) K
  rw [Finset.mul_sum]
  calc (n : ℝ) * Real.log 2 - Real.log (feixe φ r K)
      = Real.log (feixe φ r 0) - Real.log (feixe φ r K) := by rw [h0, Real.log_pow]
    _ = ∑ k ∈ range K, (Real.log (feixe φ r k) - Real.log (feixe φ r (k + 1))) := tel.symm
    _ ≤ ∑ k ∈ range K, (-Real.log r) * energia φ r k :=
        Finset.sum_le_sum (fun k _ => o_passo_cobra_a_informacao φ r hr k)

/-- ★ **O PISO DO CUSTO EM `β`.** Com o passo `1 − β`, a informação tirada não passa de `−ln(1 − β)` vezes a
energia somada. -/
theorem o_piso_do_custo_em_beta (φ : CNF n) (β : ℝ) (h1 : β < 1) (K : ℕ) :
    (n : ℝ) * Real.log 2 - Real.log (feixe φ (1 - β) K) ≤
      (-Real.log (1 - β)) * ∑ k ∈ range K, energia φ (1 - β) k :=
  o_piso_do_custo φ (1 - β) (by linarith) K

end TGLExt.OPisoDoCusto

#print axioms TGLExt.OPisoDoCusto.a_reta_tangente
#print axioms TGLExt.OPisoDoCusto.o_passo_cobra_a_informacao
#print axioms TGLExt.OPisoDoCusto.o_piso_do_custo
#print axioms TGLExt.OPisoDoCusto.o_piso_do_custo_em_beta
