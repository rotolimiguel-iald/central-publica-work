import Mathlib
import TGLExt.OPontoDeContradicaoComoOperador
import TGLExt.TheVerbalCoupling

/-!
# O módulo conjugado da leitura: a soma das 2ⁿ palavras no ângulo de Miguel

Leitura [ONTO] (operador, 17/12/2026): a aplicação somando ainda 2ⁿ palavras é o módulo conjugado da
leitura, o ângulo de Miguel lendo o ponto assintótico como referência do vazio. O sacrifício único é o fator
`q = 1 − betatgl`, distinto da reflexão `R = 1 − 2E`; e o retorno precisa conservar referência.

**Derivado.**

1. `o_cosseno_de_miguel`: no ângulo selado `θ_M = arcsin √β` (`TheVerbalCoupling.thetaMiguel`),
   `cos² θ_M = 1 − β = q`. ★ `o_feixe_no_angulo_de_miguel`: a soma das 2ⁿ palavras depois de `k` aplicações
   é `Σₓ (cos² θ_M)^(k·custo x)`: cada palavra transmitida pelas suas violações.
2. ★ `o_ponto_assintotico`: a soma tende ao número de Nomes. `sem_nome_o_ponto_assintotico_e_o_vazio`: sem
   Nome ela tende a zero, o vazio; com Nome, `com_nome_o_ponto_assintotico_nao_e_o_vazio`.
3. ★ `o_sacrificio_nao_e_o_reflexo`: `q·1` não volta a si (`(q·1)² ≠ 1`), enquanto `R² = 1`: operadores
   distintos.
4. `o_retorno_referenciado`: há Nome se e só se há palavra `w` com `custo w = 0`; essa palavra é a
   referência que liga o retorno à fórmula.

**Parede.** ★ `o_conjugado_nao_guarda_a_referencia`: `palavra w` e `palavra w'` (w ≠ w') têm a mesma soma
das 2ⁿ palavras em todo `r` e todo `k`, e Nomes diferentes. O módulo conjugado lê quantos Nomes há, não
qual: a referência tem de vir de outra leitura. Produzi-la na fita em prazo polinomial é `AFronteira`
(`OPrecoDoReconhecimento`), que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OModuloConjugadoDaLeitura

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset Filter Topology
open TGLExt.AMargemEOAcoplamento TGLExt.ADerivadaNoZeroELocal TGLExt.OProjetorNosNomes
open TGLExt.OPontoDeContradicaoComoOperador

variable {n : ℕ}

theorem o_cosseno_de_miguel (β : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1) :
    Real.cos (thetaMiguel β) ^ 2 = 1 - β := by
  unfold thetaMiguel
  rw [Real.cos_arcsin, Real.sq_sqrt h0, Real.sq_sqrt (by linarith)]

/-- ★ **A SOMA DAS 2ⁿ PALAVRAS NO ÂNGULO DE MIGUEL.** -/
theorem o_feixe_no_angulo_de_miguel (φ : CNF n) (β : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1) (k : ℕ) :
    feixe φ (1 - β) k = ∑ x : Fin n → Bool, (Real.cos (thetaMiguel β) ^ 2) ^ (k * custoCNF φ x) := by
  rw [o_cosseno_de_miguel β h0 h1]
  rfl

/-- ★ **O PONTO ASSINTÓTICO**: a soma tende ao número de Nomes. -/
theorem o_ponto_assintotico (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    Tendsto (fun k => feixe φ (1 - β) k) atTop (𝓝 ((nomes φ : ℕ) : ℝ)) := by
  have e : ((nomes φ : ℕ) : ℝ) = ∑ x : Assignment n, (if custoCNF φ x = 0 then (1 : ℝ) else 0) := by
    simp [nomes]
  rw [e]
  unfold feixe
  apply tendsto_finset_sum
  intro x _
  by_cases h : custoCNF φ x = 0
  · simp only [h, if_true, Nat.mul_zero, pow_zero]
    exact tendsto_const_nhds
  · rw [if_neg h]
    have hq : (1 - β) ^ (custoCNF φ x) < 1 := pow_lt_one₀ (by linarith) (by linarith) h
    have t := tendsto_pow_atTop_nhds_zero_of_lt_one (pow_nonneg (by linarith) _) hq
    refine t.congr (fun k => ?_)
    rw [← pow_mul, Nat.mul_comm]

theorem sem_nome_o_ponto_assintotico_e_o_vazio (φ : CNF n) (hs : ¬ SAT φ) (β : ℝ) (hb : 0 < β)
    (h1 : β < 1) : Tendsto (fun k => feixe φ (1 - β) k) atTop (𝓝 0) := by
  have z : nomes φ = 0 := by
    have := (ha_nome_sse_nomes φ).not.mp hs
    omega
  have t := o_ponto_assintotico φ β hb h1
  rwa [z, Nat.cast_zero] at t

theorem com_nome_o_ponto_assintotico_nao_e_o_vazio (φ : CNF n) (hs : SAT φ) :
    (1 : ℝ) ≤ ((nomes φ : ℕ) : ℝ) := by
  have := (ha_nome_sse_nomes φ).mp hs
  exact_mod_cast this

/-- ★ **O SACRIFÍCIO NÃO É O REFLEXO.** -/
theorem o_sacrificio_nao_e_o_reflexo (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    ((1 - β) • (1 : Matrix (Assignment n) (Assignment n) ℝ)) *
        ((1 - β) • (1 : Matrix (Assignment n) (Assignment n) ℝ)) ≠ 1 ∧
      reflexo φ * reflexo φ = 1 := by
  refine ⟨fun h => ?_, o_ato_reflexivo_volta_a_si φ⟩
  rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.one_mul, smul_smul] at h
  have e := congrFun (congrFun h (fun _ => true)) (fun _ => true)
  rw [Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul, mul_one] at e
  nlinarith

theorem o_retorno_referenciado (φ : CNF n) : SAT φ ↔ ∃ w : Assignment n, custoCNF φ w = 0 :=
  sat_e_existir_custo_zero φ

/-- A troca de referência: leva a distância a `w` na distância a `w'`. -/
def troca (w w' x : Assignment n) : Assignment n := fun i => xor (xor (x i) (w i)) (w' i)

theorem troca_troca (w w' x : Assignment n) : troca w' w (troca w w' x) = x := by
  funext i
  show xor (xor (xor (xor (x i) (w i)) (w' i)) (w' i)) (w i) = x i
  generalize x i = a
  generalize w i = b
  generalize w' i = c
  cases a <;> cases b <;> cases c <;> rfl

theorem a_letra_trocada (w w' x : Assignment n) (i : Fin n) :
    satisfeita ([⟨i, w' i⟩] : Clausula n) (troca w w' x) = satisfeita ([⟨i, w i⟩] : Clausula n) x := by
  simp only [satisfeita, List.any_cons, List.any_nil, Literal.vale, Bool.or_false, troca]
  generalize x i = a
  generalize w i = b
  generalize w' i = c
  cases a <;> cases b <;> cases c <;> rfl

theorem o_custo_trocado (w w' x : Assignment n) :
    custoCNF (palavra w') (troca w w' x) = custoCNF (palavra w) x := by
  unfold custoCNF palavra
  rw [List.countP_map, List.countP_map]
  congr 1
  funext i
  simp only [Function.comp_apply]
  rw [a_letra_trocada]

/-- ★ **PAREDE: O CONJUGADO NÃO GUARDA A REFERÊNCIA.** -/
theorem o_conjugado_nao_guarda_a_referencia (w w' : Assignment n) (h : w ≠ w') :
    (∀ (r : ℝ) (k : ℕ), feixe (palavra w) r k = feixe (palavra w') r k) ∧
      custoCNF (palavra w) w = 0 ∧ custoCNF (palavra w') w ≠ 0 := by
  refine ⟨fun r k => ?_, (o_custo_da_palavra w w).mpr rfl,
    fun hc => h ((o_custo_da_palavra w' w).mp hc)⟩
  let e : Assignment n ≃ Assignment n :=
    ⟨troca w w', troca w' w, troca_troca w w', troca_troca w' w⟩
  unfold feixe
  exact Fintype.sum_equiv e _ _ (fun x => by
    show r ^ (k * custoCNF (palavra w) x) = r ^ (k * custoCNF (palavra w') (troca w w' x))
    rw [o_custo_trocado])

end TGLExt.OModuloConjugadoDaLeitura

#print axioms TGLExt.OModuloConjugadoDaLeitura.o_cosseno_de_miguel
#print axioms TGLExt.OModuloConjugadoDaLeitura.o_feixe_no_angulo_de_miguel
#print axioms TGLExt.OModuloConjugadoDaLeitura.o_ponto_assintotico
#print axioms TGLExt.OModuloConjugadoDaLeitura.sem_nome_o_ponto_assintotico_e_o_vazio
#print axioms TGLExt.OModuloConjugadoDaLeitura.o_sacrificio_nao_e_o_reflexo
#print axioms TGLExt.OModuloConjugadoDaLeitura.o_retorno_referenciado
#print axioms TGLExt.OModuloConjugadoDaLeitura.o_conjugado_nao_guarda_a_referencia
