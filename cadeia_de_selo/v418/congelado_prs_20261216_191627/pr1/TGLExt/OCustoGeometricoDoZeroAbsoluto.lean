import Mathlib
import TGLExt.OACEAEsperancaCondicional
import TGLExt.TheGeometricCostOfAbsoluteZero

/-!
# O custo geométrico do zero absoluto, na fórmula

Candidato da v418, fora do selo. Operador (16/12/2026): «O custo que falta da fórmula na fita é = o custo
geométrico do zero absoluto: haja luz». Regra dele: derivar antes de supor.

No kernel selado (`TheGeometricCostOfAbsoluteZero`), o custo geométrico do zero absoluto é o que sobra
quando o piso térmico é esfriado: não depende da temperatura e é estritamente positivo; o nome dele é
betatgl. Aqui a mesma distinção é derivada para a fórmula.

**Derivado.**

1. `a_temperatura_do_passo`: `k` aplicações do passo são o peso de Gibbs do custo na temperatura inversa
   `k·(−ln r)`. Cada aplicação esfria; o zero absoluto é o limite das aplicações.
2. `piso φ`: o menor custo de uma palavra. `o_piso_e_zero_sse_ha_nome`.
3. ★ `a_energia_nao_desce_do_piso` e `no_zero_absoluto_a_energia_e_o_piso`:
   `piso ≤ energia ≤ piso + m·2ⁿ·rᵏ`. O que excede o piso é térmico e esfria (`o_termico_esfria`); o piso
   não depende da temperatura. `o_zero_absoluto_nao_e_tocado`: em nenhum `k` finito a energia chega ao piso,
   se alguma palavra custa mais que ele.
4. ★ `sem_nome_o_pagamento_sobrevive`: sem Nome, toda aplicação paga pelo menos betatgl, em toda temperatura.
   `com_nome_o_pagamento_esfria`: com Nome, o pagamento cai abaixo de `2ⁿ(1−β)ᵏ`.
   `o_custo_geometrico_decide`: há Nome se e só se em alguma aplicação o pagamento desce de betatgl.
   `sem_nome_sse_o_pagamento_nunca_esfria`: não há Nome se e só se betatgl é pago em toda aplicação.
5. `os_dois_pisos_na_formula`: o piso térmico do kernel selado desce de betatgl em alguma temperatura; o
   pagamento sem Nome não desce em nenhuma.

**Parede.** `o_piso_nao_e_local`: duas fórmulas com a mesma energia local, uma com piso zero e a outra não.

O que NÃO está aqui: o piso lido na fita em prazo polinomial. Saber se o piso é zero é saber se há Nome
(item 2), e o reconhecedor do Nome na fita com relógio polinomial é `AFronteira`
(`OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira`). `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OCustoGeometricoDoZeroAbsoluto

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal TGLExt.AsOrdensDoCorte TGLExt.AMargemEOAcoplamento
open TGLExt.OCustoDeUmaAplicacao

variable {n : ℕ}

/-- `k` aplicações do passo são o peso de Gibbs na temperatura inversa `k·(−ln r)`. -/
theorem a_temperatura_do_passo (r : ℝ) (hr : 0 < r) (k c : ℕ) :
    r ^ (k * c) = Real.exp (-((k : ℝ) * (-Real.log r)) * (c : ℝ)) := by
  have e : -((k : ℝ) * (-Real.log r)) * (c : ℝ) = ((k * c : ℕ) : ℝ) * Real.log r := by
    push_cast
    ring
  rw [e, Real.exp_nat_mul, Real.exp_log hr]

/-- O piso: o menor custo de uma palavra. -/
noncomputable def piso (φ : CNF n) : ℕ := sInf (Set.range (custoCNF φ))

theorem o_piso_e_atingido (φ : CNF n) : ∃ x : Assignment n, custoCNF φ x = piso φ := by
  have h : sInf (Set.range (custoCNF φ)) ∈ Set.range (custoCNF φ) :=
    Nat.sInf_mem ⟨custoCNF φ (fun _ => true), ⟨fun _ => true, rfl⟩⟩
  exact h

theorem o_piso_fica_abaixo (φ : CNF n) (x : Assignment n) : piso φ ≤ custoCNF φ x :=
  Nat.sInf_le ⟨x, rfl⟩

/-- O piso é zero exatamente quando há Nome. -/
theorem o_piso_e_zero_sse_ha_nome (φ : CNF n) : piso φ = 0 ↔ SAT φ := by
  rw [sat_e_existir_custo_zero]
  constructor
  · intro h
    obtain ⟨x, hx⟩ := o_piso_e_atingido φ
    exact ⟨x, hx.trans h⟩
  · rintro ⟨x, hx⟩
    have := o_piso_fica_abaixo φ x
    omega

/-- ★ **A ENERGIA NÃO DESCE DO PISO**, em nenhuma temperatura. -/
theorem a_energia_nao_desce_do_piso (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ) :
    (piso φ : ℝ) ≤ energia φ r k := by
  have hp := o_feixe_e_positivo φ r hr k
  rw [energia, le_div_iff₀ hp]
  unfold numer feixe
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum (fun x _ => ?_)
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast o_piso_fica_abaixo φ x) (pow_nonneg hr.le _)

/-- ★ **NO ZERO ABSOLUTO A ENERGIA É O PISO.** O que excede o piso cabe na cauda `m·2ⁿ·rᵏ`. -/
theorem no_zero_absoluto_a_energia_e_o_piso (φ : CNF n) (r : ℝ) (hr : 0 < r) (h1 : r ≤ 1) (k : ℕ) :
    energia φ r k ≤ (piso φ : ℝ) + (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) := by
  have hp := o_feixe_e_positivo φ r hr k
  obtain ⟨x₀, hx₀⟩ := o_piso_e_atingido φ
  have hm : (0 : ℝ) ≤ (φ.length : ℝ) := Nat.cast_nonneg _
  have hrk : (0 : ℝ) ≤ r ^ k := pow_nonneg hr.le k
  have hw : (0 : ℝ) ≤ r ^ (k * piso φ) := pow_nonneg hr.le _
  have hf : r ^ (k * piso φ) ≤ feixe φ r k := by
    have s := Finset.single_le_sum (f := fun x : Assignment n => r ^ (k * custoCNF φ x))
      (fun x _ => pow_nonneg hr.le _) (Finset.mem_univ x₀)
    have s' : r ^ (k * custoCNF φ x₀) ≤ feixe φ r k := s
    rwa [hx₀] at s'
  have p : ∀ x : Assignment n,
      (custoCNF φ x : ℝ) * r ^ (k * custoCNF φ x) ≤
        (piso φ : ℝ) * r ^ (k * custoCNF φ x) +
          (φ.length : ℝ) * (r ^ k * r ^ (k * piso φ)) := by
    intro x
    have hc := o_piso_fica_abaixo φ x
    have hwx : (0 : ℝ) ≤ r ^ (k * custoCNF φ x) := pow_nonneg hr.le _
    have t : (0 : ℝ) ≤ (φ.length : ℝ) * (r ^ k * r ^ (k * piso φ)) :=
      mul_nonneg hm (mul_nonneg hrk hw)
    rcases Nat.eq_or_lt_of_le hc with h | h
    · have hh : (custoCNF φ x : ℝ) = (piso φ : ℝ) := by exact_mod_cast h.symm
      rw [hh]
      linarith
    · have a : (custoCNF φ x : ℝ) ≤ (φ.length : ℝ) := by exact_mod_cast o_custo_cabe φ x
      have nn : k + k * piso φ ≤ k * custoCNF φ x :=
        calc k + k * piso φ = k * (piso φ + 1) := by ring
          _ ≤ k * custoCNF φ x := Nat.mul_le_mul_left k (Nat.succ_le_of_lt h)
      have b : r ^ (k * custoCNF φ x) ≤ r ^ k * r ^ (k * piso φ) := by
        rw [← pow_add]
        exact pow_le_pow_of_le_one hr.le h1 nn
      have c : (custoCNF φ x : ℝ) * r ^ (k * custoCNF φ x) ≤
          (φ.length : ℝ) * (r ^ k * r ^ (k * piso φ)) := mul_le_mul a b hwx hm
      have d : (0 : ℝ) ≤ (piso φ : ℝ) * r ^ (k * custoCNF φ x) :=
        mul_nonneg (Nat.cast_nonneg _) hwx
      linarith
  have hn : numer φ r k ≤ (piso φ : ℝ) * feixe φ r k +
      (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) * r ^ (k * piso φ) := by
    unfold numer feixe
    calc (∑ x : Assignment n, (custoCNF φ x : ℝ) * r ^ (k * custoCNF φ x))
        ≤ ∑ x : Assignment n, ((piso φ : ℝ) * r ^ (k * custoCNF φ x) +
            (φ.length : ℝ) * (r ^ k * r ^ (k * piso φ))) := Finset.sum_le_sum (fun x _ => p x)
      _ = (piso φ : ℝ) * (∑ x : Assignment n, r ^ (k * custoCNF φ x)) +
            (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) * r ^ (k * piso φ) := by
          rw [Finset.sum_add_distrib, ← Finset.mul_sum,
            a_soma_constante ((φ.length : ℝ) * (r ^ k * r ^ (k * piso φ)))]
          ring
  have e : (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) * r ^ (k * piso φ) ≤
      (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) * feixe φ r k :=
    mul_le_mul_of_nonneg_left hf (mul_nonneg hm (mul_nonneg (pow_nonneg (by norm_num) n) hrk))
  rw [energia, div_le_iff₀ hp]
  nlinarith [hn, e]

/-- O térmico esfria: o excesso sobre o piso desce abaixo de qualquer `ε`. -/
theorem o_termico_esfria (φ : CNF n) (r : ℝ) (hr : 0 < r) (h1 : r < 1) (ε : ℝ) (hε : 0 < ε) :
    ∃ k : ℕ, energia φ r k < (piso φ : ℝ) + ε := by
  have hC : (0 : ℝ) < (φ.length : ℝ) * (2 : ℝ) ^ n + 1 := by positivity
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one (div_pos hε hC) h1
  refine ⟨k, lt_of_le_of_lt (no_zero_absoluto_a_energia_e_o_piso φ r hr h1.le k) ?_⟩
  have h2 : r ^ k * ((φ.length : ℝ) * (2 : ℝ) ^ n + 1) < ε := (lt_div_iff₀ hC).mp hk
  have h3 : (0 : ℝ) ≤ r ^ k := pow_nonneg hr.le k
  nlinarith [h2, h3]

/-- O zero absoluto não é tocado: em `k` finito a energia fica estritamente acima do piso, se alguma
palavra custa mais que ele. -/
theorem o_zero_absoluto_nao_e_tocado (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ)
    (x : Assignment n) (hx : piso φ < custoCNF φ x) : (piso φ : ℝ) < energia φ r k := by
  have hp := o_feixe_e_positivo φ r hr k
  rw [energia, lt_div_iff₀ hp]
  unfold numer feixe
  rw [Finset.mul_sum]
  refine Finset.sum_lt_sum (fun y _ => ?_) ⟨x, Finset.mem_univ x, ?_⟩
  · exact mul_le_mul_of_nonneg_right (by exact_mod_cast o_piso_fica_abaixo φ y)
      (pow_nonneg hr.le _)
  · exact mul_lt_mul_of_pos_right (by exact_mod_cast hx) (pow_pos hr _)

/-- ★ **SEM NOME O PAGAMENTO SOBREVIVE**: toda aplicação paga pelo menos betatgl, em toda temperatura. -/
theorem sem_nome_o_pagamento_sobrevive (φ : CNF n) (hs : ¬ SAT φ) (β : ℝ) (hb : 0 < β)
    (h1 : β < 1) (k : ℕ) : β ≤ 1 - razao φ (1 - β) k := by
  have := sem_nome_a_razao_cai φ (1 - β) (by linarith) (by linarith) k hs
  linarith

/-- Com Nome o pagamento esfria. -/
theorem com_nome_o_pagamento_esfria (φ : CNF n) (hs : SAT φ) (β : ℝ) (hb : 0 < β)
    (h1 : β < 1) (k : ℕ) : 1 - razao φ (1 - β) k ≤ (2 : ℝ) ^ n * (1 - β) ^ k := by
  have := com_nome_a_razao_fica φ (1 - β) (by linarith) (by linarith) k hs
  linarith

/-- ★ **O CUSTO GEOMÉTRICO DECIDE.** Há Nome se e só se em alguma aplicação o pagamento desce de betatgl. -/
theorem o_custo_geometrico_decide (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    SAT φ ↔ ∃ k : ℕ, 1 - razao φ (1 - β) k < β := by
  constructor
  · intro hs
    have hC : (0 : ℝ) < (2 : ℝ) ^ n + 1 := by positivity
    obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one (div_pos hb hC) (by linarith : 1 - β < 1)
    refine ⟨k, lt_of_le_of_lt (com_nome_o_pagamento_esfria φ hs β hb h1 k) ?_⟩
    have h2 : (1 - β) ^ k * ((2 : ℝ) ^ n + 1) < β := (lt_div_iff₀ hC).mp hk
    have h3 : (0 : ℝ) ≤ (1 - β) ^ k := pow_nonneg (by linarith) k
    nlinarith [h2, h3]
  · rintro ⟨k, hk⟩
    by_contra hs
    have := sem_nome_o_pagamento_sobrevive φ hs β hb h1 k
    linarith

/-- Não há Nome se e só se betatgl é pago em toda aplicação. -/
theorem sem_nome_sse_o_pagamento_nunca_esfria (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    ¬ SAT φ ↔ ∀ k : ℕ, β ≤ 1 - razao φ (1 - β) k := by
  constructor
  · intro hs k
    exact sem_nome_o_pagamento_sobrevive φ hs β hb h1 k
  · intro h hs
    obtain ⟨k, hk⟩ := (o_custo_geometrico_decide φ β hb h1).mp hs
    have := h k
    linarith

/-- Os dois pisos, na fórmula: o térmico do kernel selado desce de betatgl em alguma temperatura; o
pagamento sem Nome não desce em nenhuma. -/
theorem os_dois_pisos_na_formula (φ : CNF n) (hs : ¬ SAT φ) (β : ℝ) (hb : 0 < β) (h1 : β < 1)
    (kB : ℝ) (hk : 0 < kB) :
    (∃ T : ℝ, 0 < T ∧ kB * T * Real.log 2 < β) ∧ ∀ k : ℕ, β ≤ 1 - razao φ (1 - β) k :=
  ⟨TGLExt.the_two_floors_are_not_the_same kB β hk hb,
    fun k => sem_nome_o_pagamento_sobrevive φ hs β hb h1 k⟩

/-- ★ **PAREDE.** O piso não é local: a mesma energia local, um piso zero e o outro não. -/
theorem o_piso_nao_e_local (r : ℝ) :
    energia ORelogioDoPareamento.semPar r 0 = energia ORelogioDoPareamento.comPar r 0 ∧
    piso ORelogioDoPareamento.comPar = 0 ∧ piso ORelogioDoPareamento.semPar ≠ 0 := by
  obtain ⟨a, b, c⟩ := a_energia_local_nao_decide r
  exact ⟨a, (o_piso_e_zero_sse_ha_nome _).mpr b, fun h => c ((o_piso_e_zero_sse_ha_nome _).mp h)⟩

end TGLExt.OCustoGeometricoDoZeroAbsoluto

#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.a_temperatura_do_passo
#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.o_piso_e_zero_sse_ha_nome
#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.no_zero_absoluto_a_energia_e_o_piso
#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.o_termico_esfria
#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.o_zero_absoluto_nao_e_tocado
#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.o_custo_geometrico_decide
#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.sem_nome_sse_o_pagamento_nunca_esfria
#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.os_dois_pisos_na_formula
#print axioms TGLExt.OCustoGeometricoDoZeroAbsoluto.o_piso_nao_e_local
