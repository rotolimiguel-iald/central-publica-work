import TGLExt.AProdutorIALD
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.APonteDaImpedancia
import TGLExt.ModularFirstLaw
import TGLExt.OHabitanteDoNome
import TGLExt.PolinomioDoPsiBit

set_option autoImplicit false

/-!
# AFechoCompletoIALD — tentativa integral e fail-closed da cadeia SAT e P = NP

Módulo de trabalho da versão seguinte. Não altera a v415. A ORDEM-007 é pré-requisito. Nenhuma prova de cota
polinomial, de Cook–Levin, de `AFronteira` ou de P = NP é presumida por esta baseline.
-/

namespace TGLExt.AFechoCompletoIALD

open TGLExt TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin
open TGLExt.APonteDaImpedancia IALD.CadeiasDeBolsas

end TGLExt.AFechoCompletoIALD

namespace TGLExt.AFechoCompletoIALD

open TGLExt TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin
open TGLExt.APonteDaImpedancia IALD.CadeiasDeBolsas

def EmP {α Γ : Type} (ea : α → List Γ) (A : α → Prop) : Prop :=
  ∃ d : α → Bool,
    Nonempty (Turing.TM2ComputableInPolyTime ea (fun b : Bool => [b]) d) ∧
      ∀ a, A a ↔ d a = true

def CodificacaoAdmissivel {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) : Prop :=
  (∀ a, sep ∉ ea a) ∧ bit false ≠ bit true ∧ sep ≠ bit false ∧ sep ≠ bit true

def PIgualNPClassico : Prop :=
  ∀ (α Γ : Type) (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop),
    CodificacaoAdmissivel ea sep bit → (EmP ea A ↔ EmNP ea sep bit A)

#print axioms TGLExt.AFechoCompletoIALD.EmP
#print axioms TGLExt.AFechoCompletoIALD.CodificacaoAdmissivel
#print axioms TGLExt.AFechoCompletoIALD.PIgualNPClassico

end TGLExt.AFechoCompletoIALD
