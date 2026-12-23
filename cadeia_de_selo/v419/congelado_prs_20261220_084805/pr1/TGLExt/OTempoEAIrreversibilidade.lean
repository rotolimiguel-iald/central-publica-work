import Mathlib
import TGLExt.AMorteNoPocoComoSinal

/-!
# O tempo é a irreversibilidade medida

Leitura [ONTO] (operador, 17/12/2026): «O tempo é a irreversibilidade medida».

**Derivado.**

1. ★ `a_morte_nao_distingue` e ★ `a_morte_e_irreversivel`: depois da morte da letra `i`, as duas faces da
   letra têm o mesmo custo, para toda fórmula. A morte não se desfaz pelo custo: ela apaga um bit.
2. ★ `o_custo_depois_das_n_mortes_e_constante`: depois das `n` mortes o custo é o mesmo nas `2ⁿ` palavras.
   ★ `a_irreversibilidade_medida`: o que se apagou mede `ln 2ⁿ = n ln 2`.
3. ★ `o_relogio_e_a_irreversibilidade_medida`: o relógio de `OPontoDeContradicaoComoOperador` é
   `⌈(ln |palavras| + ln(2/β)) / β⌉`: a irreversibilidade medida das `n` mortes mais a margem, sobre a taxa.
   `cada_passo_apaga_ao_menos_beta` (`β ≤ −ln(1 − β)`) e ★ `no_relogio_a_irreversibilidade_e_paga`: os passos
   do relógio apagam, por unidade de custo, ao menos `n ln 2 + ln(2/β)`. O tempo é a irreversibilidade
   medida, em teorema, e é linear em `n`.

**Parede.** ★ `a_irreversibilidade_nao_mede_o_tamanho`: a medida é a mesma para toda fórmula com as mesmas
letras (só conta bits), e há fórmula de uma letra cuja morte tem mais de `M` cláusulas, para todo `M`
(`leque k`: `2k` cláusulas, morte com `k·k`). A irreversibilidade dá o relógio das mortes, não o tamanho do
que cada morte herda (`o_tamanho_da_morte`). Cota polinomial desse tamanho: não provada (casa dos pombos:
exponencial [KNOWN, fora do kernel]). Na fita, `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OTempoEAIrreversibilidade

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 TGLExt.AMorteNoPocoComoSinal

variable {n : ℕ}

/-- Onde a letra não está, a cláusula não vê a letra. -/
theorem igual_sem_a_letra (i : Fin n) (K : Clausula n) (hK : ∀ l ∈ K, l.var ≠ i) (x : Assignment n)
    (b : Bool) : satisfeita K (Function.update x i b) = satisfeita K x := by
  cases h : satisfeita K x
  · cases h' : satisfeita K (Function.update x i b)
    · rfl
    · have := transfere i K hK _ (x i) h'
      rw [Function.update_idem, Function.update_eq_self] at this
      exact absurd (this.symm.trans h) (by decide)
  · exact transfere i K hK x b h

theorem custo_congr : ∀ (φ : CNF n) (x y : Assignment n),
    (∀ C ∈ φ, satisfeita C x = satisfeita C y) → custoCNF φ x = custoCNF φ y
  | [], _, _, _ => rfl
  | C :: φ, x, y, h => by
    have h1 := h C (List.mem_cons_self ..)
    have h2 := custo_congr φ x y (fun D hD => h D (List.mem_cons_of_mem _ hD))
    simp only [custoCNF, List.countP_cons] at h2 ⊢
    rw [h1, h2]

/-- ★ Depois da morte, as duas faces da letra custam o mesmo. -/
theorem a_morte_nao_distingue (i : Fin n) (φ : CNF n) (x : Assignment n) (b : Bool) :
    custoCNF (morte i φ) (Function.update x i b) = custoCNF (morte i φ) x :=
  custo_congr _ _ _ fun E hE => igual_sem_a_letra i E (a_morte_apaga_a_letra i φ E hE) x b

/-- ★ **A MORTE É IRREVERSÍVEL.** Há outra palavra com o mesmo custo morto, para toda fórmula. -/
theorem a_morte_e_irreversivel (i : Fin n) (x : Assignment n) :
    ∃ y : Assignment n, y ≠ x ∧ ∀ φ : CNF n, custoCNF (morte i φ) y = custoCNF (morte i φ) x := by
  refine ⟨Function.update x i (!x i), ?_, fun φ => a_morte_nao_distingue i φ x _⟩
  intro h
  have := congrFun h i
  simp at this

/-- ★ Depois das `n` mortes, o custo é o mesmo em toda palavra. -/
theorem o_custo_depois_das_n_mortes_e_constante (φ : CNF n) (x y : Assignment n) :
    custoCNF (mortes (List.finRange n) φ) x = custoCNF (mortes (List.finRange n) φ) y :=
  custo_congr _ _ _ fun E hE => by
    rw [depois_de_todas_as_mortes_nao_resta_letra φ E hE]; rfl

/-- ★ **A IRREVERSIBILIDADE MEDIDA.** O que as `n` mortes apagam: `ln 2ⁿ = n ln 2`. -/
theorem a_irreversibilidade_medida :
    Real.log (Fintype.card (Assignment n)) = n * Real.log 2 := by
  rw [show Fintype.card (Assignment n) = 2 ^ n by simp]
  push_cast
  rw [Real.log_pow]

/-- ★ **O RELÓGIO É A IRREVERSIBILIDADE MEDIDA** (mais a margem), sobre a taxa. -/
theorem o_relogio_e_a_irreversibilidade_medida (β : ℝ) :
    OPontoDeContradicaoComoOperador.relogio n β =
      ⌈(Real.log (Fintype.card (Assignment n)) + Real.log (2 / β)) / β⌉₊ := by
  unfold OPontoDeContradicaoComoOperador.relogio
  rw [a_irreversibilidade_medida]

/-- Cada passo `1 − β` apaga, por unidade de custo, ao menos `β`. -/
theorem cada_passo_apaga_ao_menos_beta (β : ℝ) (h1 : β < 1) : β ≤ -Real.log (1 - β) := by
  have := Real.log_le_sub_one_of_pos (show 0 < 1 - β by linarith)
  linarith

/-- ★ **NO RELÓGIO A IRREVERSIBILIDADE É PAGA.** -/
theorem no_relogio_a_irreversibilidade_e_paga (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    Real.log (Fintype.card (Assignment n)) + Real.log (2 / β) ≤
      (OPontoDeContradicaoComoOperador.relogio n β : ℝ) * (-Real.log (1 - β)) := by
  rw [o_relogio_e_a_irreversibilidade_medida]
  set A := Real.log (Fintype.card (Assignment n)) + Real.log (2 / β)
  have hc := Nat.le_ceil (A / β)
  have hβ := cada_passo_apaga_ao_menos_beta β h1
  have hA : A ≤ (⌈A / β⌉₊ : ℝ) * β := by
    have := mul_le_mul_of_nonneg_right hc hb.le
    rwa [div_mul_cancel₀ _ hb.ne'] at this
  calc A ≤ (⌈A / β⌉₊ : ℝ) * β := hA
    _ ≤ _ := mul_le_mul_of_nonneg_left hβ (Nat.cast_nonneg _)

/-- `k` cláusulas que afirmam a letra e `k` que a negam. -/
def leque (k : ℕ) : CNF 1 :=
  List.replicate k [⟨0, true⟩] ++ List.replicate k [⟨0, false⟩]

theorem o_tamanho_do_leque (k : ℕ) : (leque k).length = 2 * k := by
  simp [leque]; ring

theorem a_morte_do_leque (k : ℕ) : (morte 0 (leque k)).length = k * k := by
  rw [o_tamanho_da_morte]
  simp [leque, List.filter_append, List.filter_replicate, afirma, nega]

/-- ★ **PAREDE.** A medida não depende da fórmula; o tamanho da morte não tem cota por ela. -/
theorem a_irreversibilidade_nao_mede_o_tamanho :
    Real.log (Fintype.card (Assignment 1)) = Real.log 2 ∧
      ∀ M : ℕ, ∃ φ : CNF 1, M < (morte 0 φ).length := by
  refine ⟨by rw [a_irreversibilidade_medida]; simp, fun M => ⟨leque (M + 1), ?_⟩⟩
  rw [a_morte_do_leque]
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self M) (Nat.le_mul_self _)

end TGLExt.OTempoEAIrreversibilidade

#print axioms TGLExt.OTempoEAIrreversibilidade.a_morte_e_irreversivel
#print axioms TGLExt.OTempoEAIrreversibilidade.o_custo_depois_das_n_mortes_e_constante
#print axioms TGLExt.OTempoEAIrreversibilidade.a_irreversibilidade_medida
#print axioms TGLExt.OTempoEAIrreversibilidade.o_relogio_e_a_irreversibilidade_medida
#print axioms TGLExt.OTempoEAIrreversibilidade.no_relogio_a_irreversibilidade_e_paga
#print axioms TGLExt.OTempoEAIrreversibilidade.a_morte_do_leque
#print axioms TGLExt.OTempoEAIrreversibilidade.a_irreversibilidade_nao_mede_o_tamanho
