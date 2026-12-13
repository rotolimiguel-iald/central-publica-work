/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/GuardedBridge.lean (sha256 1a83696b35ea26bc767776665e48083cd9c995dc017d77d6522b42dfb5ce7995; git blob a1be2e87dc5587bf04a30054bc958d51034c399e).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Normalizer
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Emitter

/-! # General CIRCUIT-SAT to SAT: guarded machine bridge -/

namespace CLRS.Chapter34.Turing.GeneralCircuitToSAT

open _root_.Turing

/-- Semantic result computed by the guarded normalizer. -/
def guardGeneralCircuit (input : List CircuitSym) : Option Circuit :=
  match decodeCircuit input with
  | some c => if c.WellFormed then some c else none
  | none => none

/-- The semantic guarded encoder is exactly the normalizer's public symbol
stream on every raw input. -/
theorem encodeGuardedCircuit_guardGeneralCircuit (input : List CircuitSym) :
    Emitter.encodeGuardedCircuit (guardGeneralCircuit input) =
      normalizeGeneralCircuit input := by
  cases hdecode : decodeCircuit input with
  | none =>
      simp [guardGeneralCircuit, hdecode, Emitter.encodeGuardedCircuit,
        normalizeGeneralCircuit]
  | some c =>
      by_cases hwellFormed : c.WellFormed <;>
        simp [guardGeneralCircuit, hdecode, hwellFormed,
          Emitter.encodeGuardedCircuit, normalizeGeneralCircuit]

/-- Reinterpret the already verified normalizer as computing the guarded
semantic value, rather than an opaque internal symbol list. -/
noncomputable def normalizerGuardedComputableInPolyTime :
    TM2ComputableInPolyTime id Emitter.encodeGuardedCircuit
      guardGeneralCircuit := by
  let old := Normalizer.computableInPolyTime
  exact {
    tm := old.tm
    inputAlphabet := old.inputAlphabet
    outputAlphabet := old.outputAlphabet
    time := old.time
    outputsFun := fun input => by
      simpa [encodeGuardedCircuit_guardGeneralCircuit] using
        old.outputsFun input }

/-- The guarded formula semantics agrees exactly with the existing total
raw-string reduction, including malformed and ill-formed inputs. -/
theorem guardedCircuitFormula_guardGeneralCircuit (input : List CircuitSym) :
    Emitter.guardedCircuitFormulaList (guardGeneralCircuit input) =
      generalCircuitToSATMap input := by
  cases hdecode : decodeCircuit input with
  | none =>
      simp [guardGeneralCircuit, hdecode, Emitter.guardedCircuitFormulaList,
        generalCircuitToSATMap]
  | some c =>
      by_cases hwellFormed : c.WellFormed
      · simp [guardGeneralCircuit, hdecode, hwellFormed,
          Emitter.guardedCircuitFormulaList, generalCircuitToSATMap,
          Emitter.generalCircuitFormulaList_eq_enc]
      · simp [guardGeneralCircuit, hdecode, hwellFormed,
          Emitter.guardedCircuitFormulaList, generalCircuitToSATMap]

/-- Concrete fixed-TM2 polynomial-time computation of the total textbook
general-circuit-to-SAT map. -/
noncomputable def computableInPolyTime :
    TM2ComputableInPolyTime id id generalCircuitToSATMap := by
  let composed := TM2Comp.TM2ComputableInPolyTime.comp_scratch
    normalizerGuardedComputableInPolyTime Emitter.computableInPolyTime
  simpa [Function.comp_def, guardedCircuitFormula_guardGeneralCircuit] using
    Classical.choice composed

end CLRS.Chapter34.Turing.GeneralCircuitToSAT
