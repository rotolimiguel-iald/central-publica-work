import ClockedVerifierSemantics
import ClockInputLoader
import PolynomialFuelInput
import WordNPAdapter
import PublicSATToRaw

set_option autoImplicit false

namespace GoalPNP.TotalWordVerifier

open Turing TGLExt.PonteCookLevin
open CookLevinMachineBridge ClockedVerifierSemantics

/-- On raw words the verifier may be undefined outside the original encoding.
The bounded machine admits those words as inputs as well. -/
theorem public_word_language {Γ : Type} (D : TM2ComputableAux Γ Bool)
    [DecidableEq D.tm.σ] (p q : Polynomial ℕ) (sep : Γ) (bit : Bool → Γ)
    (total : TM2ComputableInPolyTime id (fun b : Bool => [b])
      (fun w : List Γ => runBit D w (q.eval w.length))) :
    CLRS.Chapter34.PolyTimeVerifiable {u | boundedLanguage D p q sep bit u} := by
  apply WordNPAdapter.raw_verifiable sep bit
  let verify (v : List Γ × List Bool) :=
    let w := juntaNaFita id sep bit v
    runBit D w (q.eval w.length)
  refine ⟨verify, p, ⟨?_⟩, ?_⟩
  · exact { total with outputsFun := fun v => total.outputsFun (juntaNaFita id sep bit v) }
  · intro input
    exact bounded_language D p q sep bit input

/-- The complete clocked machine starts from the raw word alone. The finite
alphabet includes the separator, which supplies a default register value. -/
noncomputable def machine {Γ : Type} (D : TM2ComputableAux Γ Bool)
    [DecidableEq D.tm.σ] (sep : Γ) (q : Polynomial ℕ) :
    TM2ComputableInPolyTime id (fun b : Bool => [b])
      (fun w : List Γ => runBit D w (q.eval w.length)) := by
  letI := D.tm.Γk₀Fin
  letI : Fintype Γ := Fintype.ofEquiv _ D.inputAlphabet
  let joined := Classical.choice (TM2Comp.TM2ComputableInPolyTime.comp_scratch
    (PolynomialFuelInput.writer Γ q) (ClockInputLoader.reader D sep))
  refine { joined with outputsFun := ?_ }
  intro w
  have out := joined.outputsFun w
  have e := ClockInputLoader.read_prefix D (q.eval w.length) w
  simpa only [Function.comp_apply, PolynomialFuelInput.pack, e] using out

/-- Every locally encoded NP problem is represented by an ordinary language
of words in public verifier NP, including nonsurjective and colliding encodings. -/
theorem all_encodings {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ)
    (A : α → Prop) (hn : EmNP ea sep bit A) :
    ∃ L : CLRS.Chapter34.Language Γ, CLRS.Chapter34.PolyTimeVerifiable L ∧
      ∀ a, A a ↔ ea a ∈ L := by
  classical
  obtain ⟨V, p, ⟨D⟩, spec⟩ := hn
  exact ⟨_, public_word_language D.toTM2ComputableAux p D.time sep bit
    (machine D.toTM2ComputableAux sep D.time), encoded_language p D spec⟩

/-- Transport the public SAT-hardness statement itself across both concrete
tape conventions, without a local tableau premise or any encoding hypothesis. -/
theorem cookLevin_of_public_hardness (hard : CLRS.Chapter34.NPHard CLRS.Chapter34.SAT) :
    CookLevin := by
  intro α Γ ea sep bit A hn
  obtain ⟨L, verified, represents⟩ := all_encodings ea sep bit A hn
  exact PublicSATToRaw.of_public_reduction ea A L represents (hard Γ L verified)

end GoalPNP.TotalWordVerifier

#print axioms GoalPNP.TotalWordVerifier.public_word_language
#print axioms GoalPNP.TotalWordVerifier.machine
#print axioms GoalPNP.TotalWordVerifier.all_encodings
#print axioms GoalPNP.TotalWordVerifier.cookLevin_of_public_hardness
