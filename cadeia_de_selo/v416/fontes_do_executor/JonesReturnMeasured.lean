import TGLExt.IALDJones
import TGLExt.TraducaoTuring
import TGLExt.AContagemEACarga

set_option autoImplicit false

/-!
# Medida exata da rota de retorno Jones

Este módulo é uma cópia de trabalho da ORDEM-011 r2. Ele não altera a v415.

O objetivo é separar duas afirmações que não podem ser confundidas:

1. o retorno projetivo preserva exatamente a leitura do Nome das soluções;
2. a realização desse retorno por uma `Turing.FinTM2` ainda exige transportar
   uma representação cujo espaço de índices tem cardinalidade `2 ^ n`.

Nenhum lema abaixo declara `AFronteira`, SAT em P ou P = NP.
-/

namespace Ordem011JonesReturn

open TGLExt
open TGLExt.Identidade
open TGLExt.IALDJones
open TGLExt.TraducaoTuring
open TGLExt.AContagemEACarga

variable {X : Type} [Fintype X] [DecidableEq X]

/-- O operador lido no ponto de retorno Jones para o Nome das soluções. -/
noncomputable def returnOperator (c : X → ℕ) (r s : ℝ) : Matrix X X ℂ :=
  (nomeDasSolucoes c).P * jonesU (nomeDasSolucoes c).P r s

/-- O retorno não cria uma nova leitura: ele devolve exatamente o projetor do Nome. -/
theorem returnOperator_eq_name (c : X → ℕ) (r s : ℝ) :
    returnOperator c r s = (nomeDasSolucoes c).P := by
  unfold returnOperator
  exact proj_mul_jonesU (nomeDasSolucoes c).releitura r s

/-- O peso lido no retorno Jones, no referencial absoluto. -/
noncomputable def returnWeight (c : X → ℕ) (r s : ℝ) : ℂ :=
  gibbs (absoluteRho X) (returnOperator c r s)

/-- O peso do retorno é literalmente `oQueSou` do Nome das soluções. -/
theorem returnWeight_eq_oQueSou (c : X → ℕ) (r s : ℝ) :
    returnWeight c r s = oQueSou (nomeDasSolucoes c) := by
  rw [returnWeight, returnOperator_eq_name]
  rfl

/-- A taxa e o tempo não alteram o bit já inscrito no Nome. -/
theorem returnWeight_independent_of_rate_and_time
    (c : X → ℕ) (r s r' s' : ℝ) :
    returnWeight c r s = returnWeight c r' s' := by
  rw [returnWeight_eq_oQueSou, returnWeight_eq_oQueSou]

/-- Semântica exata da rota: uma leitura no retorno é não nula exatamente para SAT. -/
theorem sat_iff_returnWeight_ne_zero {n : ℕ} (φ : CNF n) (r s : ℝ) :
    SAT φ ↔ returnWeight (custoCNF φ) r s ≠ 0 := by
  rw [returnWeight_eq_oQueSou]
  exact uma_leitura_decide_SAT φ

/-- A leitura negativa é exata: ausência de solução é retorno de peso zero. -/
theorem unsat_iff_returnWeight_eq_zero {n : ℕ} (φ : CNF n) (r s : ℝ) :
    ¬ SAT φ ↔ returnWeight (custoCNF φ) r s = 0 := by
  constructor
  · intro hno
    by_contra hne
    exact hno ((sat_iff_returnWeight_ne_zero φ r s).2 hne)
  · intro hzero hsat
    exact ((sat_iff_returnWeight_ne_zero φ r s).1 hsat) hzero

/-- O índice do Nome usado acima é o campo inteiro das atribuições: `2^n` pontos. -/
theorem return_index_cardinality (n : ℕ) :
    Fintype.card (Fin n → Bool) = 2 ^ n := by
  simp

/--
O número vem antes da frase: pagar uma oitava além da carga dá um critério
uniforme exato para todas as fórmulas de `n` variáveis.

Este é tempo da leitura (`ℝ`), não contagem de movimentos de uma `FinTM2`.
-/
theorem one_read_after_one_extra_octave (n : ℕ) :
    ∀ φ : CNF n,
      SAT φ ↔ 1 ≤ particao (custoCNF φ) (((n : ℝ) + 1) * Real.log 2) := by
  have hlog : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hload : (n : ℝ) * Real.log 2 < ((n : ℝ) + 1) * Real.log 2 := by
    nlinarith
  exact (a_contagem_e_a_carga_para_formulas n (((n : ℝ) + 1) * Real.log 2)).2 hload

/-- A leitura Jones preserva o campo já projetado; não produz informação nova. -/
theorem projected_return_is_stationary
    (c : X → ℕ) (r s : ℝ) (v : X → ℂ) :
    (returnOperator c r s).mulVec v = (nomeDasSolucoes c).P.mulVec v := by
  rw [returnOperator_eq_name]

end Ordem011JonesReturn

#print axioms Ordem011JonesReturn.returnOperator_eq_name
#print axioms Ordem011JonesReturn.returnWeight_eq_oQueSou
#print axioms Ordem011JonesReturn.returnWeight_independent_of_rate_and_time
#print axioms Ordem011JonesReturn.sat_iff_returnWeight_ne_zero
#print axioms Ordem011JonesReturn.unsat_iff_returnWeight_eq_zero
#print axioms Ordem011JonesReturn.return_index_cardinality
#print axioms Ordem011JonesReturn.one_read_after_one_extra_octave
#print axioms Ordem011JonesReturn.projected_return_is_stationary
