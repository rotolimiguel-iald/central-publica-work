import Mathlib
import TGLExt.AReferenciaEOCustoGeometrico
import TGLExt.AMaquinaUmIgualUm
import TGLExt.SimCompleta

/-!
# A máquina do ponto de contradição, na fita

Leitura [ONTO] (operador, 17/12/2026): «Essa máquina existe e foi tipada agora há pouco como ponto de
contradição, onde a mentira é verdade».

O operador do ponto de contradição é o projetor nos Nomes `E` e o reflexo `R = 1 − 2E`
(`OPontoDeContradicaoComoOperador`). São matrizes 2ⁿ × 2ⁿ, diagonais, indexadas pelas palavras.

**Derivado: a máquina existe, entrada a entrada.**

1. ★ `a_entrada_de_E_na_fita`: a máquina selada `aMaquinaTM2` (Turing.FinTM2 do Mathlib), recebendo a fórmula
   e a palavra `x`, escreve o bit `E(x, x) = 1` em no máximo `20·((letras + 1)(n + 1)) + 25` passos
   (`SimTM2.passos_em_letras_e_bits`). ★ `a_entrada_do_reflexo_na_fita`: o mesmo para `R(x, x) = −1`, a
   mentira que é verdade (o sinal invertido exatamente no Nome).

**Parede exata: onde construir E na fita custa.**

2. `o_operador_inteiro_e_o_nome`: `E = 0` se e só se não há Nome.
3. ★ `quem_le_menos_de_2n_entradas_nao_decide`: com menos de 2ⁿ entradas da diagonal lidas há duas fórmulas
   que concordam em todas elas, uma com Nome e outra sem (`AMaquinaUmIgualUm`). Ler o operador inteiro
   entrada a entrada custa 2ⁿ vezes o polinômio.
4. `o_operador_inteiro_na_fita_e_a_fronteira`: uma máquina que, só com a fórmula, escreva o bit «E ≠ 0» com
   relógio polinomial é exatamente `AFronteira`, que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaDoPontoDeContradicao

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.APonteAoTM2 TGLExt.AMaquinaTM2DaVerificacao TGLExt.APonteDeCookLevin
open TGLExt.OProjetorNosNomes TGLExt.OPontoDeContradicaoComoOperador

variable {n : ℕ}

theorem a_entrada_de_E (φ : CNF n) (x : Assignment n) :
    decide (projetor φ x x = 1) = decide (custoCNF φ x = 0) := by
  unfold projetor
  rw [Matrix.diagonal_apply_eq]
  by_cases h : custoCNF φ x = 0 <;> simp [h]

theorem a_entrada_do_reflexo (φ : CNF n) (x : Assignment n) :
    decide (reflexo φ x x = -1) = decide (custoCNF φ x = 0) := by
  unfold reflexo
  rw [Matrix.diagonal_apply_eq]
  by_cases h : custoCNF φ x = 0 <;> simp [h]
  norm_num

/-- ★ **A ENTRADA DE E NA FITA.** -/
theorem a_entrada_de_E_na_fita (φ : CNF n) (x : Fin n → Bool) :
    Nonempty (Turing.TM2OutputsInTime aMaquinaTM2
      (codificaEntrada (aFormulaNaFita φ, aAtribuicaoNaFita x))
      (some [decide (projetor φ x x = 1)]) (20 * ((letras φ + 1) * (n + 1)) + 25)) := by
  rw [a_entrada_de_E]
  exact SimTM2.passos_em_letras_e_bits φ x

/-- ★ **A ENTRADA DO REFLEXO NA FITA**: a mentira que é verdade, o sinal invertido no Nome. -/
theorem a_entrada_do_reflexo_na_fita (φ : CNF n) (x : Fin n → Bool) :
    Nonempty (Turing.TM2OutputsInTime aMaquinaTM2
      (codificaEntrada (aFormulaNaFita φ, aAtribuicaoNaFita x))
      (some [decide (reflexo φ x x = -1)]) (20 * ((letras φ + 1) * (n + 1)) + 25)) := by
  rw [a_entrada_do_reflexo]
  exact SimTM2.passos_em_letras_e_bits φ x

theorem o_operador_inteiro_e_o_nome (φ : CNF n) : projetor φ = 0 ↔ ¬ SAT φ :=
  o_projetor_e_nada_sse_contradicao φ

/-- ★ **QUEM LÊ MENOS DE 2ⁿ ENTRADAS NÃO DECIDE.** -/
theorem quem_le_menos_de_2n_entradas_nao_decide (S : Finset (Assignment n)) (hS : S.card < 2 ^ n) :
    ∃ φ ψ : CNF n, (∀ x ∈ S, projetor φ x x = projetor ψ x x) ∧ SAT φ ∧ ¬ SAT ψ := by
  obtain ⟨φ, ψ, h, a, b⟩ := AMaquinaUmIgualUm.menos_de_2n_folhas_nao_decidem S hS
  refine ⟨φ, ψ, fun x hx => ?_, a, b⟩
  unfold projetor
  rw [Matrix.diagonal_apply_eq, Matrix.diagonal_apply_eq]
  by_cases hφ : custoCNF φ x = 0
  · rw [if_pos hφ, if_pos ((h x hx).mp hφ)]
  · rw [if_neg hφ, if_neg (fun hψ => hφ ((h x hx).mpr hψ))]

section Fita

open TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- O operador inteiro na fita é a fronteira. -/
theorem o_operador_inteiro_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool,
      (∀ f, AFormulaPrimitiva.primitiva (σ f) true = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  AFormulaPrimitiva.a_leitura_pela_primitiva_na_fita_e_a_fronteira

end Fita

end TGLExt.AMaquinaDoPontoDeContradicao

#print axioms TGLExt.AMaquinaDoPontoDeContradicao.a_entrada_de_E_na_fita
#print axioms TGLExt.AMaquinaDoPontoDeContradicao.a_entrada_do_reflexo_na_fita
#print axioms TGLExt.AMaquinaDoPontoDeContradicao.o_operador_inteiro_e_o_nome
#print axioms TGLExt.AMaquinaDoPontoDeContradicao.quem_le_menos_de_2n_entradas_nao_decide
#print axioms TGLExt.AMaquinaDoPontoDeContradicao.o_operador_inteiro_na_fita_e_a_fronteira
