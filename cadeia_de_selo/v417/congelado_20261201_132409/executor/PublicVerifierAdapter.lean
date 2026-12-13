import CertificatePairAdapter
import CookLevinMachineBridge
import CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

namespace GoalPNP.PublicVerifierAdapter

open Turing TGLExt.PonteCookLevin GoalPNP.CertificatePair
open Turing.TM2Comp.TM2ComputableInPolyTime (comp_scratch)

variable {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ)

private def source (q : List Γ × α) := publicPair q.1 (ea q.2)

private def translate [DecidableEq Γ] (q : List Γ × α) : α × List Bool :=
  (q.2, q.1.map (decodeBit bit))

private noncomputable def prepare [Fintype Γ] [DecidableEq Γ] :
    TM2ComputableInPolyTime (source ea) (juntaNaFita ea sep bit) (translate bit) where
  tm := (conversion sep (bit ∘ decodeBit bit)).tm
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2 * Polynomial.X + 2
  outputsFun := by
    intro q
    change TM2OutputsInTime (machine sep (bit ∘ decodeBit bit)) ((publicPair q.1 (ea q.2)).map id)
      (some ((juntaNaFita ea sep bit (translate bit q)).map id)) _
    simpa [juntaNaFita, translate, List.map_map, List.append_assoc, source]
      using outputs sep (bit ∘ decodeBit bit) q.1 (ea q.2)

variable [DecidableEq Γ] {V : α × List Bool → Bool}

omit [DecidableEq Γ] in
/-- The old verifier makes the same decision on any two physically identical encodings,
including collisions of the two Boolean letters. -/
private theorem identical_inputs (D : TM2ComputableInPolyTime (juntaNaFita ea sep bit)
    (fun b : Bool => [b]) V) (a : α) (u v : List Bool) (h : u.map bit = v.map bit) :
    V (a, u) = V (a, v) := by
  have eq : juntaNaFita ea sep bit (a, u) = juntaNaFita ea sep bit (a, v) := by
    simpa [juntaNaFita] using congrArg (fun s => ea a ++ [sep] ++ s) h
  have r := D.outputsFun (a, u)
  rw [eq] at r
  have out := CookLevinMachineBridge.output_unique D.tm r (D.outputsFun (a, v))
  apply D.outputAlphabet.symm.injective
  simpa using out

private theorem represented (D : TM2ComputableInPolyTime (juntaNaFita ea sep bit)
    (fun b : Bool => [b]) V) (a : α) (w : List Bool) :
    V (a, (w.map bit).map (decodeBit bit)) = V (a, w) := by
  apply identical_inputs ea sep bit D
  simp only [List.map_map]
  exact List.map_congr_left fun b _ => reencode_bit bit b

/-- The public certificate may use the full input alphabet. The original Boolean
certificate still gives a public witness, and every public witness decodes to a
Boolean witness of exactly the same length. -/
theorem witness_spec {A : α → Prop} (p : Polynomial ℕ)
    (D : TM2ComputableInPolyTime (juntaNaFita ea sep bit) (fun b : Bool => [b]) V)
    (spec : ∀ a, A a ↔ ∃ w : List Bool, w.length ≤ p.eval (ea a).length ∧ V (a, w) = true)
    (a : α) : A a ↔ ∃ c : List Γ, c.length ≤ p.eval (ea a).length ∧
      V (a, c.map (decodeBit bit)) = true := by
  rw [spec a]
  constructor
  · rintro ⟨w, hw, h⟩
    exact ⟨w.map bit, by simpa using hw, (represented ea sep bit D a w).trans h⟩
  · rintro ⟨c, hc, h⟩
    exact ⟨c.map (decodeBit bit), by simpa using hc, h⟩

/-- A single actual verifier on the public pair encoding, with a polynomial bound
on every encoded input, for every certificate over the source alphabet. -/
theorem public_verifier
    (D : TM2ComputableInPolyTime (juntaNaFita ea sep bit) (fun b : Bool => [b]) V) :
    Nonempty (TM2ComputableInPolyTime (fun q : List Γ × α => publicPair q.1 (ea q.2))
      (fun b : Bool => [b]) (fun q => V (q.2, q.1.map (decodeBit bit)))) := by
  letI := D.tm.Γk₀Fin
  letI : Fintype Γ := Fintype.ofEquiv _ D.inputAlphabet
  exact comp_scratch (prepare ea sep bit) D

end GoalPNP.PublicVerifierAdapter

#print axioms GoalPNP.PublicVerifierAdapter.witness_spec
#print axioms GoalPNP.PublicVerifierAdapter.public_verifier
