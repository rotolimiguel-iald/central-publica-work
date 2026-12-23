import TGLExt.Fronteira418.NegativosParserComp

/-!
# Fechamento polinomial da família PHP

O contrato é sobre o subtipo das fórmulas que são literalmente `phpCNF p b`
com `b < p`. Nenhuma conclusão sobre fórmulas arbitrárias é extraída daí.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- Uma fórmula crua que pertence literalmente à família PHP. -/
def PHPInput := { f : List (List (ℕ × Bool)) //
  ∃ p b : ℕ, b < p ∧ f = aFormulaNaFita (phpCNF p b) }

/-- Codificação pública da fórmula na fita. -/
def phpInputEncoding (v : PHPInput) : List Simbolo := codificaSoFormula v.1

/-- A execução do parser e do poço tem o bit público em toda instância do subtipo. -/
theorem pocoViaParser_valid (v : PHPInput) :
    algoritmoPHPmarcado (parseRawSpec (codificaSoFormula v.1)) = codificaSaida (decideSAT v.1) := by
  obtain ⟨p, b, hb, he⟩ := v.2
  rw [he]
  exact pocoViaParser_php p b hb

/-- Uma única TM2 polinomial decide toda a família PHP no contrato do Mathlib. -/
noncomputable def phpDecide_TM2 :
    Turing.TM2ComputableInPolyTime phpInputEncoding (fun b : Bool => [b])
      (fun v => decideSAT v.1) where
  tm := pocoViaParser_TM2.tm
  inputAlphabet := pocoViaParser_TM2.inputAlphabet
  outputAlphabet := pocoViaParser_TM2.outputAlphabet
  time := pocoViaParser_TM2.time
  outputsFun v := by
    have h := pocoViaParser_TM2.outputsFun (codificaSoFormula v.1)
    rw [pocoViaParser_valid v] at h
    exact h

end Fronteira418

#print axioms Fronteira418.phpDecide_TM2
