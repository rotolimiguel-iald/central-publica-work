import AProdutorIALD
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.PonteCookLevin

namespace TGLExt.AFechoCompletoIALDCheckpoint

open TGLExt TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin

def EmP {α Γ : Type} (ea : α → List Γ) (A : α → Prop) : Prop :=
  ∃ d : α → Bool,
    Nonempty (Turing.TM2ComputableInPolyTime ea (fun b : Bool => [b]) d) ∧
      ∀ a, A a ↔ d a = true

def CodificacaoAdmissivel {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) : Prop :=
  (∀ a, sep ∉ ea a) ∧ bit false ≠ bit true ∧ sep ≠ bit false ∧ sep ≠ bit true

def PIgualNPClassico : Prop :=
  ∀ (α Γ : Type) (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop),
    CodificacaoAdmissivel ea sep bit → (EmP ea A ↔ EmNP ea sep bit A)

#print axioms TGLExt.AFechoCompletoIALDCheckpoint.EmP
#print axioms TGLExt.AFechoCompletoIALDCheckpoint.CodificacaoAdmissivel
#print axioms TGLExt.AFechoCompletoIALDCheckpoint.PIgualNPClassico

end TGLExt.AFechoCompletoIALDCheckpoint
