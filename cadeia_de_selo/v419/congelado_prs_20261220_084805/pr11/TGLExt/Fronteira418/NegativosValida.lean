import TGLExt.Fronteira418.NegativosCota

/-!
# A máquina modular no contrato polinomial, sobre entradas válidas
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt TGLExt.APonteAoTM2

/-- Uma base positiva, ou uma corrente vazia quando a base é zero. -/
def ValidNegInput := { v : ℕ × List (ℕ × ℕ) // 0 < v.1 ∨ v.2 = [] }

/-- Fita intermediária calculada pelo enumerador e pelo gerador de prefixo. -/
def validNegEncoding (v : ValidNegInput) : List NegSym := entradaNeg v.1.1 v.1.2

/-- Saída reversa correspondente à entrada válida. -/
def validNegSpec (v : ValidNegInput) : List Simbolo := negativosReversaSpec v.1.1 v.1.2

/-- A configuração inicial explícita usada nas provas é a `initList` do Mathlib. -/
theorem neg_initList (input : List NegSym) :
    Turing.initList finTM2_Negativos input =
      negCfg .carga none false false input [] [] [] [] [] [] [] [] [] [] := by
  unfold Turing.initList
  congr 1
  funext k
  cases k <;> rfl

/-- O filtro modular habita o contrato de TM2 polinomial em entradas válidas. -/
noncomputable def negativosValid_TM2 :
    Turing.TM2ComputableInPolyTime validNegEncoding id validNegSpec where
  tm := finTM2_Negativos
  inputAlphabet := Equiv.refl NegSym
  outputAlphabet := Equiv.refl Simbolo
  time := negativosPoly
  outputsFun v := by
    let run := negativos_run v.1.1 v.1.2 v.2
    have hc := negativosSteps_le_valid v.1.1 v.1.2 v.2
    change Turing.TM2OutputsInTime finTM2_Negativos ((validNegEncoding v).map id)
      (some ((validNegSpec v).map id)) (negativosPoly.eval (validNegEncoding v).length)
    rw [List.map_id, List.map_id]
    change EvalsToInTime (Turing.TM2.step negM)
      (Turing.initList finTM2_Negativos (validNegEncoding v))
      (some (Turing.haltList finTM2_Negativos (validNegSpec v)))
      (negativosPoly.eval (validNegEncoding v).length)
    rw [neg_initList]
    exact { run with steps_le_m := run.steps_le_m.trans hc }

end Fronteira418

#print axioms Fronteira418.neg_initList
#print axioms Fronteira418.negativosValid_TM2
