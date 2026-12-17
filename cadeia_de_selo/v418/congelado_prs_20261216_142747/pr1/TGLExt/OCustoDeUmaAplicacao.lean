import Mathlib
import TGLExt.OPrecoDoReconhecimento
import TGLExt.MinimoFuncionalDeEnergia

/-!
# O custo de uma aplicação do passo e o funcional A_C (candidato v418)

Fala do operador (16/12/2026): «o custo de uma aplicação do passo é o funcional mínimo de energia (A_C)».

O objeto já está no kernel selado: `MinimoFuncionalDeEnergia`. Lá, `A_C = −H` (`seletora`), com `H` o operador
do custo da fórmula; `H` é a soma dos vínculos, um por cláusula
(`o_operador_do_custo_da_formula_e_a_penalidade_das_clausulas`); o funcional é `E(v) = re ⟨v, H v⟩`
(`a_energia_do_custo`), e vale zero exatamente no Nome (`a_energia_e_zero_exatamente_no_nome`).

Aqui o funcional é lido no estado da fórmula depois de `k` aplicações do passo:
`energia φ r k = (∑ₓ custo(x)·r^(k·custo(x))) / (∑ₓ r^(k·custo(x)))`.

**Derivado, para toda fórmula.**

1. `a_energia_do_estado_e_o_a_c`: o numerador é o funcional do kernel selado no estado `r^(k·custo/2)`.
2. ★ `no_estado_inicial_a_energia_e_local`: em `k = 0` a energia é a soma por cláusula (a derivada no zero
   normalizada). `a_energia_cabe_em_m`: em todo `k`, `0 ≤ energia ≤ m`.
3. ★ `o_passo_tira_no_maximo_beta_vezes_a_energia`: o que uma aplicação do passo `1 − β` tira da leitura é no
   máximo `β` vezes a energia: `1 − razão ≤ β·energia`. É aqui que betatgl multiplica o `A_C`.
4. ★ `sem_nome_a_energia_nao_desce_de_um` e `com_nome_a_energia_cai` (`≤ m·2ⁿ·rᵏ`): o mínimo zero só é
   aproximado onde há Nome. ★ `a_energia_decide`: paga a cauda (`m·2ⁿ·rᵏ < 1`), há Nome se e só se a energia
   é menor que um.
5. ★ `o_custo_total_em_energia`: somada ao longo de `k` aplicações, a energia não passa de `k·m`. É cota
   polinomial NA UNIDADE DO FUNCIONAL.

**Onde para.** ★ PAREDE `a_energia_local_nao_decide`: a energia em `k = 0` (a única que é soma por cláusula) é
a mesma em duas fórmulas, uma com Nome e a outra sem. De `k = 1` em diante a energia é um quociente de somas
sobre as `2ⁿ` palavras.

O que NÃO está aqui: que a unidade do funcional seja passo de fita. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OCustoDeUmaAplicacao

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal TGLExt.AsOrdensDoCorte TGLExt.AMargemEOAcoplamento

variable {n : ℕ}

/-- O numerador: o custo pesado pelo estado. -/
noncomputable def numer (φ : CNF n) (r : ℝ) (k : ℕ) : ℝ :=
  ∑ x : Assignment n, (custoCNF φ x : ℝ) * r ^ (k * custoCNF φ x)

/-- A energia do estado da fórmula depois de `k` aplicações do passo. -/
noncomputable def energia (φ : CNF n) (r : ℝ) (k : ℕ) : ℝ := numer φ r k / feixe φ r k

theorem a_energia_nao_e_negativa (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ) : 0 ≤ energia φ r k :=
  div_nonneg (Finset.sum_nonneg fun _ _ => mul_nonneg (Nat.cast_nonneg _) (pow_nonneg hr.le _))
    (o_feixe_e_positivo φ r hr k).le

/-- Em todo `k`, a energia cabe no número de cláusulas. -/
theorem a_energia_cabe_em_m (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ) :
    energia φ r k ≤ (φ.length : ℝ) := by
  have hp := o_feixe_e_positivo φ r hr k
  rw [energia, div_le_iff₀ hp]
  unfold numer feixe
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum (fun x _ => ?_)
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast o_custo_cabe φ x) (pow_nonneg hr.le _)

/-- ★ **NO ESTADO INICIAL A ENERGIA É LOCAL**: a soma por cláusula, normalizada. -/
theorem no_estado_inicial_a_energia_e_local (φ : CNF n) (r : ℝ) :
    energia φ r 0 = (((φ.map volume).sum : ℕ) : ℝ) / (2 : ℝ) ^ n := by
  have a : numer φ r 0 = ((total φ : ℕ) : ℝ) := by
    unfold numer
    simp only [Nat.zero_mul, pow_zero, mul_one]
    rw [← occupancy φ, Nat.cast_sum]
  have b : feixe φ r 0 = (2 : ℝ) ^ n := by
    unfold feixe
    simp only [Nat.zero_mul, pow_zero]
    rw [a_soma_constante (1 : ℝ), mul_one]
  rw [energia, a, b]
  rfl

theorem bernoulli (β : ℝ) (h1 : β ≤ 1) (c : ℕ) : 1 - (c : ℝ) * β ≤ (1 - β) ^ c := by
  have h := one_add_mul_le_pow (show (-2 : ℝ) ≤ -β by linarith) c
  have e : (1 : ℝ) + -β = 1 - β := by ring
  rw [e] at h
  linarith

/-- ★ **O PASSO TIRA NO MÁXIMO `β` VEZES A ENERGIA.** -/
theorem o_passo_tira_no_maximo_beta_vezes_a_energia (φ : CNF n) (β : ℝ) (hb : 0 ≤ β)
    (h1 : β < 1) (k : ℕ) :
    1 - razao φ (1 - β) k ≤ β * energia φ (1 - β) k := by
  have hr : (0 : ℝ) < 1 - β := by linarith
  have hp := o_feixe_e_positivo φ (1 - β) hr k
  have hne := hp.ne'
  have key : feixe φ (1 - β) k - β * numer φ (1 - β) k ≤ feixe φ (1 - β) (k + 1) := by
    unfold feixe numer
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_le_sum (fun x _ => ?_)
    have s : (1 - β) ^ ((k + 1) * custoCNF φ x) =
        (1 - β) ^ (k * custoCNF φ x) * (1 - β) ^ custoCNF φ x := by
      rw [← pow_add]
      congr 1
      ring
    rw [s]
    have w : (0 : ℝ) ≤ (1 - β) ^ (k * custoCNF φ x) := pow_nonneg hr.le _
    have t := mul_le_mul_of_nonneg_left (bernoulli β h1.le (custoCNF φ x)) w
    linarith
  rw [razao, energia]
  have e1 : 1 - feixe φ (1 - β) (k + 1) / feixe φ (1 - β) k =
      (feixe φ (1 - β) k - feixe φ (1 - β) (k + 1)) / feixe φ (1 - β) k := by
    field_simp
  have e2 : β * (numer φ (1 - β) k / feixe φ (1 - β) k) =
      (β * numer φ (1 - β) k) / feixe φ (1 - β) k := by ring
  rw [e1, e2, div_le_iff₀ hp, div_mul_cancel₀ _ hne]
  linarith

/-- ★ **SEM NOME A ENERGIA NÃO DESCE DE UM.** -/
theorem sem_nome_a_energia_nao_desce_de_um (φ : CNF n) (hs : ¬ SAT φ) (r : ℝ) (hr : 0 < r)
    (k : ℕ) : 1 ≤ energia φ r k := by
  have hp := o_feixe_e_positivo φ r hr k
  rw [energia, le_div_iff₀ hp, one_mul]
  unfold feixe numer
  refine Finset.sum_le_sum (fun x _ => ?_)
  have c1 : 1 ≤ custoCNF φ x := by
    have : custoCNF φ x ≠ 0 := fun h => hs ((sat_e_existir_custo_zero φ).mpr ⟨x, h⟩)
    omega
  have c1' : (1 : ℝ) ≤ (custoCNF φ x : ℝ) := by exact_mod_cast c1
  have w : (0 : ℝ) ≤ r ^ (k * custoCNF φ x) := pow_nonneg hr.le _
  nlinarith

/-- ★ **COM NOME A ENERGIA CAI.** -/
theorem com_nome_a_energia_cai (φ : CNF n) (hs : SAT φ) (r : ℝ) (hr : 0 < r) (h1 : r ≤ 1)
    (k : ℕ) : energia φ r k ≤ (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) := by
  have hf := com_nome_o_feixe_guarda_o_um φ r hr.le k hs
  have hm : (0 : ℝ) ≤ (φ.length : ℝ) := Nat.cast_nonneg _
  have hrk : (0 : ℝ) ≤ r ^ k := pow_nonneg hr.le k
  have hn : numer φ r k ≤ (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) := by
    have p : ∀ x : Assignment n,
        (custoCNF φ x : ℝ) * r ^ (k * custoCNF φ x) ≤ (φ.length : ℝ) * r ^ k := by
      intro x
      by_cases h : custoCNF φ x = 0
      · rw [h]
        simp only [Nat.cast_zero, zero_mul]
        exact mul_nonneg hm hrk
      · have a : (custoCNF φ x : ℝ) ≤ (φ.length : ℝ) := by exact_mod_cast o_custo_cabe φ x
        have b : r ^ (k * custoCNF φ x) ≤ r ^ k :=
          pow_le_pow_of_le_one hr.le h1 (Nat.le_mul_of_pos_right k (Nat.pos_of_ne_zero h))
        exact mul_le_mul a b (pow_nonneg hr.le _) hm
    unfold numer
    calc (∑ x : Assignment n, (custoCNF φ x : ℝ) * r ^ (k * custoCNF φ x))
        ≤ ∑ _x : Assignment n, (φ.length : ℝ) * r ^ k := Finset.sum_le_sum (fun x _ => p x)
      _ = (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) := by
          rw [a_soma_constante ((φ.length : ℝ) * r ^ k)]
          ring
  have hnn : 0 ≤ numer φ r k :=
    Finset.sum_nonneg fun _ _ => mul_nonneg (Nat.cast_nonneg _) (pow_nonneg hr.le _)
  exact (div_le_self hnn hf).trans hn

/-- ★ **A ENERGIA DECIDE.** Paga a cauda, há Nome se e só se a energia é menor que um. -/
theorem a_energia_decide (φ : CNF n) (r : ℝ) (hr : 0 < r) (h1 : r ≤ 1) (k : ℕ)
    (hk : (φ.length : ℝ) * ((2 : ℝ) ^ n * r ^ k) < 1) : SAT φ ↔ energia φ r k < 1 := by
  constructor
  · intro hs
    exact lt_of_le_of_lt (com_nome_a_energia_cai φ hs r hr h1 k) hk
  · intro h
    by_contra hs
    have := sem_nome_a_energia_nao_desce_de_um φ hs r hr k
    linarith

/-- ★ **O CUSTO TOTAL, NA UNIDADE DO FUNCIONAL.** -/
theorem o_custo_total_em_energia (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ) :
    (∑ j ∈ range k, energia φ r j) ≤ (k : ℝ) * (φ.length : ℝ) := by
  calc (∑ j ∈ range k, energia φ r j) ≤ ∑ _j ∈ range k, (φ.length : ℝ) :=
        Finset.sum_le_sum (fun j _ => a_energia_cabe_em_m φ r hr j)
    _ = (k : ℝ) * (φ.length : ℝ) := by simp

/-- ★ **PAREDE.** A energia local (a de `k = 0`) é a mesma em duas fórmulas, uma com Nome e a outra sem. -/
theorem a_energia_local_nao_decide (r : ℝ) :
    energia ORelogioDoPareamento.semPar r 0 = energia ORelogioDoPareamento.comPar r 0 ∧
    SAT ORelogioDoPareamento.comPar ∧ ¬ SAT ORelogioDoPareamento.semPar := by
  obtain ⟨a, b, c⟩ := a_primeira_ordem_nao_decide
  refine ⟨?_, b, c⟩
  rw [no_estado_inicial_a_energia_e_local, no_estado_inicial_a_energia_e_local]
  have a' : (ORelogioDoPareamento.semPar.map volume).sum =
      (ORelogioDoPareamento.comPar.map volume).sum := a
  rw [a']

section Selado

open scoped InnerProductSpace

/-- O estado da fórmula depois de `k` meias aplicações, como vetor. -/
noncomputable def estado (φ : CNF n) (s : ℝ) (k : ℕ) : EuclideanSpace ℂ (Assignment n) :=
  WithLp.toLp 2 fun x => ((s ^ (k * custoCNF φ x) : ℝ) : ℂ)

/-- O numerador é o funcional do kernel selado (`re ⟨v, H v⟩`, com `A_C = −H`) nesse estado. -/
theorem a_energia_do_estado_e_o_a_c (φ : CNF n) (s : ℝ) (k : ℕ) :
    RCLike.re ⟪estado φ s k, opDaInstancia (custoCNF φ) (estado φ s k)⟫_ℂ =
      numer φ (s ^ 2) k := by
  rw [MinimoFuncionalDeEnergia.a_energia_do_custo]
  unfold numer
  refine Finset.sum_congr rfl (fun x _ => ?_)
  congr 1
  simp [estado] <;> ring

end Selado

end TGLExt.OCustoDeUmaAplicacao

#print axioms TGLExt.OCustoDeUmaAplicacao.no_estado_inicial_a_energia_e_local
#print axioms TGLExt.OCustoDeUmaAplicacao.a_energia_cabe_em_m
#print axioms TGLExt.OCustoDeUmaAplicacao.o_passo_tira_no_maximo_beta_vezes_a_energia
#print axioms TGLExt.OCustoDeUmaAplicacao.sem_nome_a_energia_nao_desce_de_um
#print axioms TGLExt.OCustoDeUmaAplicacao.com_nome_a_energia_cai
#print axioms TGLExt.OCustoDeUmaAplicacao.a_energia_decide
#print axioms TGLExt.OCustoDeUmaAplicacao.o_custo_total_em_energia
#print axioms TGLExt.OCustoDeUmaAplicacao.a_energia_local_nao_decide
#print axioms TGLExt.OCustoDeUmaAplicacao.a_energia_do_estado_e_o_a_c
