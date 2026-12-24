import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.ADerivadaNoZeroELocal
import TGLExt.PonteCookLevin
import TGLExt.ATetelestaiNaTM2

set_option autoImplicit false

/-!
# O contrato do reconhecedor sob a promessa de posto até um

A promessa usa a contagem de Nomes de `paraCNF`. O contrato computacional usa a
mesma codificação de `AFronteira`; a recíproca não é enunciada.
-/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.PonteCookLevin TGLExt.ADerivadaNoZeroELocal

/-- A correção semântica de um reconhecedor sob a promessa de no máximo um Nome. -/
def ReconhecePostoUm (R : FormulaCrua → Bool) : Prop :=
  ∀ f, nomes (paraCNF f) ≤ 1 → (R f = true ↔ SATcru f)

/-- Uma TM2 polinomial que realiza o reconhecedor na codificação pública. -/
def ReconhecedorPostoUmNaFita (R : FormulaCrua → Bool) : Prop :=
  Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida R)

/-- A fronteira fornece o reconhecedor, inclusive sem usar a promessa. -/
theorem a_fronteira_da_o_reconhecedor_posto_um (h : AFronteira) :
    ∃ R, ReconhecedorPostoUmNaFita R ∧ ReconhecePostoUm R := by
  classical
  refine ⟨decideSAT, h, ?_⟩
  intro f _
  rw [decideSAT, decide_eq_true_eq, TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru]

end Fronteira418

#print axioms Fronteira418.a_fronteira_da_o_reconhecedor_posto_um
