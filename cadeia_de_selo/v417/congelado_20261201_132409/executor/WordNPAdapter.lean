import PublicVerifierAdapter
import CLRSLean.Chapter_34.Section_34_2_Polynomial_Time_Verification

set_option autoImplicit false

namespace GoalPNP.WordNPAdapter

open Turing TGLExt.PonteCookLevin CLRS.Chapter34

/-- On the literal word domain the local verifier already halts on every word.
This exports it as the actual upstream NP witness, including non-injective bit maps. -/
theorem raw_verifiable {Γ : Type} (sep : Γ) (bit : Bool → Γ) (L : CLRS.Chapter34.Language Γ)
    (h : EmNP id sep bit (fun x => x ∈ L)) : PolyTimeVerifiable L := by
  classical
  obtain ⟨V, p, ⟨D⟩, hV⟩ := h
  obtain ⟨M⟩ := PublicVerifierAdapter.public_verifier id sep bit D
  refine ⟨fun c x => V (x, c.map (CertificatePair.decodeBit bit)), p, ⟨?_⟩, ?_⟩
  · refine { M with outputsFun := ?_ }
    intro q
    simpa [pairEncoding, CertificatePair.publicPair, Turing.TM2Comp.boolEncoding,
      List.append_assoc] using M.outputsFun q
  · exact PublicVerifierAdapter.witness_spec id sep bit p D hV

private theorem verifier_respects_encoding {α Γ : Type} {ea : α → List Γ}
    {sep : Γ} {bit : Bool → Γ} {V : α × List Bool → Bool}
    (D : TM2ComputableInPolyTime (juntaNaFita ea sep bit) (fun b : Bool => [b]) V)
    {a b : α} (he : ea a = ea b) (w : List Bool) : V (a, w) = V (b, w) := by
  have eq : juntaNaFita ea sep bit (a, w) = juntaNaFita ea sep bit (b, w) := by
    simp only [juntaNaFita, he]
  have r := D.outputsFun (a, w)
  rw [eq] at r
  have e := CookLevinMachineBridge.output_unique D.tm r (D.outputsFun (b, w))
  apply D.outputAlphabet.symm.injective
  simpa using e

/-- The representative is used only in the specification. Surjectivity supplies
every raw-word halting proof for the very same machine, at its same cost. -/
theorem of_surjective_encoding {α Γ : Type} (ea : α → List Γ) (surj : Function.Surjective ea)
    (sep : Γ) (bit : Bool → Γ) (A : α → Prop) (hn : EmNP ea sep bit A) :
    ∃ L : CLRS.Chapter34.Language Γ, PolyTimeVerifiable L ∧ ∀ a, A a ↔ ea a ∈ L := by
  classical
  obtain ⟨V, p, ⟨D⟩, spec⟩ := hn
  let representative (x : List Γ) := Classical.choose (surj x)
  have repr (x : List Γ) : ea (representative x) = x := Classical.choose_spec (surj x)
  let L : CLRS.Chapter34.Language Γ := { x | A (representative x) }
  refine ⟨L, raw_verifiable sep bit L ?_, ?_⟩
  · refine ⟨fun q => V (representative q.1, q.2), p, ⟨?_⟩, ?_⟩
    · refine { D with outputsFun := ?_ }
      intro q
      simpa [juntaNaFita, repr] using D.outputsFun (representative q.1, q.2)
    · intro x
      simpa [L, repr] using spec (representative x)
  · intro a
    change A a ↔ A (representative (ea a))
    rw [spec, spec, repr]
    apply exists_congr
    intro w
    rw [verifier_respects_encoding D (repr (ea a)).symm w]

end GoalPNP.WordNPAdapter

#print axioms GoalPNP.WordNPAdapter.raw_verifiable
#print axioms GoalPNP.WordNPAdapter.of_surjective_encoding
