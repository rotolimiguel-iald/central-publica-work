import TGLExt.Fronteira418.NegativosEntradaPHP

/-!
# Negativos PHP e candidato completo, como TM2 polinomiais
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica
open CLRS.Chapter34.Turing.PolyBuilder

/-- A seleção operacional coincide com a parte negativa serial original. -/
theorem clausulasNegativas_paresProduto (q : ℕ × ℕ) :
    clausulasNegativas q.2 (paresProduto q) = negativosPHPSerial q.1 q.2 := by
  rw [negativosPHPSerial_eq]
  rfl

/-- A reversão de trabalho entrega os negativos em ordem e os dois terminadores. -/
theorem reverse_negativosReversaSpec (b : ℕ) (xs : List (ℕ × ℕ)) :
    (negativosReversaSpec b xs).reverse =
      (clausulasNegativas b xs).flatMap codificaClausula ++ [.fimF, .sep] := by
  simp [negativosReversaSpec, saidaNegativosReversa, List.append_assoc]

/-- Composição da fita válida com a máquina modular. -/
noncomputable def negativosReversaPHP_TM2 :
    Turing.TM2ComputableInPolyTime entradaPHP id
      (fun q => negativosReversaSpec q.2 (paresProduto q)) := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    entradaValidPHP_TM2 negativosValid_TM2
  let M := Classical.choice composed
  exact
    { tm := M.tm
      inputAlphabet := M.inputAlphabet
      outputAlphabet := M.outputAlphabet
      time := M.time
      outputsFun q := by
        simpa [Function.comp_def, validNegSpec, entradaValidPHP] using M.outputsFun q }

/-- A parte negativa exigida pela montagem, agora em ordem pública. -/
noncomputable def negativosPHP_TM2 :
    Turing.TM2ComputableInPolyTime entradaPHP id negativosComFinal := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    negativosReversaPHP_TM2 (reverse_computableInPolyTime (Γ := Simbolo))
  let M := Classical.choice composed
  exact
    { tm := M.tm
      inputAlphabet := M.inputAlphabet
      outputAlphabet := M.outputAlphabet
      time := M.time
      outputsFun q := by
        simpa [Function.comp_def, reverse_negativosReversaSpec,
          clausulasNegativas_paresProduto, negativosComFinal] using M.outputsFun q }

/-- O candidato PHP completo é a concatenação polinomial dos positivos e negativos. -/
noncomputable def candidatoPHP_TM2 :
    Turing.TM2ComputableInPolyTime entradaPHP id
      (fun q => codificaSoFormula (aFormulaNaFita (phpCNF q.1 q.2))) := by
  let M := montaCandidatoPHP negativosPHP_TM2
  exact
    { tm := M.tm
      inputAlphabet := M.inputAlphabet
      outputAlphabet := M.outputAlphabet
      time := M.time
      outputsFun q := by
        have h := M.outputsFun q
        rw [montagem_serial] at h
        exact h }

end Fronteira418

#print axioms Fronteira418.negativosReversaPHP_TM2
#print axioms Fronteira418.negativosPHP_TM2
#print axioms Fronteira418.candidatoPHP_TM2
