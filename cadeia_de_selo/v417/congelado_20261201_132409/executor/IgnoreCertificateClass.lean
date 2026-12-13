import IgnoreCertificateLift
import TM2WordBudget
import ClassicalContractCheckpoint

set_option autoImplicit false

namespace GoalPNP.IgnoreCertificate

open Turing TGLExt.PonteCookLevin

/-- Turn a polynomial-time computation into a verifier that ignores the certificate.
The separation phase consumes the entire supplied word, even for nonempty witnesses. -/
noncomputable def verifier {α γ β δ : Type} (ea : α → List γ) (eb : β → List δ)
    (sep : γ) (bit : Bool → γ) (d : α → β)
    (free : ∀ a, sep ∉ ea a) (D : TM2ComputableInPolyTime ea eb d) :
    TM2ComputableInPolyTime (juntaNaFita ea sep bit) eb (fun q => d q.1) := by
  classical
  letI : Fintype (D.tm.Γ D.tm.k₀) := D.tm.Γk₀Fin
  letI : Fintype γ := Fintype.ofEquiv _ D.inputAlphabet
  refine { tm := liftMachine D.tm sep D.inputAlphabet
           inputAlphabet := Equiv.refl _
           outputAlphabet := D.outputAlphabet
           time := 2 * Polynomial.X + 1 + D.time
           outputsFun := ?_ }
  rintro ⟨a, w⟩
  let joined := ea a ++ sep :: w.map bit
  have hg : (ea a).length ≤ joined.length := by simp [joined]
  have hm := GoalPNP.WordBudget.eval_mono D.time hg
  have h := outputs D.tm sep D.inputAlphabet (ea a) (w.map bit) (free a)
    ((eb (d a)).map D.outputAlphabet.invFun) _ (D.outputsFun a)
  have ht : TM2OutputsInTime (liftMachine D.tm sep D.inputAlphabet) joined
      (some ((eb (d a)).map D.outputAlphabet.invFun))
      (2 * joined.length + 1 + D.time.eval joined.length) :=
    ⟨h.toEvalsTo, h.steps_le_m.trans (Nat.add_le_add_left hm _)⟩
  change TM2OutputsInTime (liftMachine D.tm sep D.inputAlphabet)
    ((juntaNaFita ea sep bit (a, w)).map id)
    (some ((eb (d a)).map D.outputAlphabet.invFun))
    ((2 * Polynomial.X + 1 + D.time).eval (juntaNaFita ea sep bit (a, w)).length)
  simpa [juntaNaFita, joined, List.append_assoc] using ht

end GoalPNP.IgnoreCertificate

namespace TGLExt.AFechoCompletoIALD

open Turing TGLExt.PonteCookLevin

/-- Every polynomial-time decider admits a verifier with a zero-length witness. -/
theorem EmP_em_NP {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop)
    (h : CodificacaoAdmissivel ea sep bit) : EmP ea A → EmNP ea sep bit A := by
  rintro ⟨d, ⟨D⟩, correct⟩
  refine ⟨fun q => d q.1, 0,
    ⟨GoalPNP.IgnoreCertificate.verifier ea (fun b : Bool => [b]) sep bit d h.1 D⟩, ?_⟩
  intro a
  constructor
  · intro ha
    exact ⟨[], by simp, (correct a).1 ha⟩
  · rintro ⟨w, _, hw⟩
    exact (correct a).2 hw

end TGLExt.AFechoCompletoIALD

#print axioms TGLExt.AFechoCompletoIALD.EmP_em_NP
