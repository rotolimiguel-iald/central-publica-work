/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/Emitter/Guarded.lean (sha256 c121dec8a00881aa1a32fe8eb36e634f2df68120f36aa09e219ca905f636df20; git blob bd20183fc3a1ee23047e03ed04b7df5f4e8a6958).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Emitter.Bounds

/-! # General-circuit formula emitter: guarded semantic interface -/

namespace CLRS.Chapter34.Turing.GeneralCircuitToSAT.Emitter

/-- Semantic encoder for the only two record shapes produced by the verified
normalizer. -/
def encodeGuardedCircuit : Option Circuit → List NormalizedCircuitSym
  | none => [.invalidMark]
  | some c => encodeNormalizedCircuit c

/-- Invalid records become false; valid records become the exact consistency
formula stream for their circuit. -/
def guardedCircuitFormulaList : Option Circuit → List FormulaSym
  | none => enc (.const false)
  | some c => generalCircuitFormulaList c

def guardedReverseSteps : Option Circuit → Nat
  | none => invalidReverseSteps
  | some c => reverseSuccessfulSteps c

/-- One total exact-run theorem for the guarded semantic input type. -/
theorem guarded_reverse_run (guarded : Option Circuit) :
    (flip Option.bind step)^[guardedReverseSteps guarded]
      (some (_root_.Turing.initList reverseMachine
        (encodeGuardedCircuit guarded))) =
    some (_root_.Turing.haltList reverseMachine
      (guardedCircuitFormulaList guarded).reverse) := by
  cases guarded with
  | none => simpa [guardedReverseSteps, encodeGuardedCircuit,
      guardedCircuitFormulaList] using invalid_reverse_run
  | some c => simpa [guardedReverseSteps, encodeGuardedCircuit,
      guardedCircuitFormulaList] using canonical_reverse_run c

end CLRS.Chapter34.Turing.GeneralCircuitToSAT.Emitter
