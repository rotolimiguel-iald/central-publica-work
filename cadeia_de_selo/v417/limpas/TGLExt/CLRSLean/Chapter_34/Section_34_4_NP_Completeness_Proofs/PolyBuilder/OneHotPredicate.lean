/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/PolyBuilder/OneHotPredicate.lean (sha256 a5043fe9f23d8df5b82dddc72cefbdfa115df01f700b1d52937f408090dc0b02; git blob e0b747b469a49172da5a15b66681460bb5e608af).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.OrFin
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Tableau.FiniteLookup

/-!
# Concrete serialization of Boolean queries over one-hot families

A static predicate selects one sparse source-wire fiber.  The arbitrary-list
OR controller serializes that fiber exactly, including the all-false predicate
whose operand list is empty.
-/

noncomputable section

open StateTransition

namespace CLRS.Chapter34.Turing.PolyBuilder

open CookLevin

def affineOneHotPredicateCanonicalFrames {n : Nat} (start : Nat)
    (source : Fin n → CircuitBuilder.Wire) (f : Fin n → Bool) :
    List AffineOrFinPairFrame :=
  affineOrFinCanonicalFrames start (oneHotPredicateWires source f)

theorem affineOneHotPredicateGateStream_eq_trace {n : Nat} (start : Nat)
    (source : Fin n → CircuitBuilder.Wire) (f : Fin n → Bool) :
    affineOrFinGateStream
        (affineOneHotPredicateCanonicalFrames start source f) =
      (CircuitBuilder.disjunctionGateTrace start
        (oneHotPredicateWires source f)).gates.flatMap
          encodeCircuitGate :=
  affineOrFinCanonicalGateStream_eq_trace start _

/-- Execute the exact semantic suffix of a one-hot predicate query. -/
def affineOneHotPredicate_run {n : Nat} (start : Nat)
    (source : Fin n → CircuitBuilder.Wire) (f : Fin n → Bool)
    (output : List CircuitSym) :
    EvalsToInTime (step affineOrFinRevProgram)
      (affineOrFinLoopCfg
        (encodeAffineOrFinFrames
          (affineOneHotPredicateCanonicalFrames start source f)) output)
      (some (haltCfg affineOrFinRevProgram
        (((CircuitBuilder.disjunctionGateTrace start
          (oneHotPredicateWires source f)).gates.flatMap
            encodeCircuitGate).reverse ++ output)))
      (affineOrFinRevSteps
        (affineOneHotPredicateCanonicalFrames start source f)) := by
  simpa [affineOneHotPredicateCanonicalFrames] using
    affineOrFinCanonical_run start (oneHotPredicateWires source f) output

theorem affineOneHotPredicate_steps_le {n : Nat} (start : Nat)
    (source : Fin n → CircuitBuilder.Wire) (f : Fin n → Bool) :
    affineOrFinRevSteps
        (affineOneHotPredicateCanonicalFrames start source f) ≤
      100 * (encodeAffineOrFinFrames
        (affineOneHotPredicateCanonicalFrames start source f)).length + 3 :=
  affineOrFinRev_steps_le _

end CLRS.Chapter34.Turing.PolyBuilder
