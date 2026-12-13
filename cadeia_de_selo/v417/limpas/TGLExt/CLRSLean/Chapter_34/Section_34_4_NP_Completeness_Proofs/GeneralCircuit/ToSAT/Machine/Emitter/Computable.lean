/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/Emitter/Computable.lean (sha256 d19111401cd4d011a0fd4e78a13cde20e63ff71cdb20c5b85b431a4229a95201; git blob 930ef55092e8ee5c9a20a650c1a0ca0c0a5fe235).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Emitter.PolynomialRuntime
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Reverse

/-! # General-circuit formula emitter: forward polynomial-time interface -/

namespace CLRS.Chapter34.Turing.GeneralCircuitToSAT.Emitter

/-- Composing the direct emitter with the verified generic reversal machine
returns the forward exact formula stream. -/
noncomputable def computableInPolyTime :
    _root_.Turing.TM2ComputableInPolyTime encodeGuardedCircuit id
      guardedCircuitFormulaList := by
  let composed :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
      reverseComputableInPolyTime
      (PolyBuilder.reverse_computableInPolyTime (Γ := FormulaSym))
  simpa [Function.comp_def] using Classical.choice composed

end CLRS.Chapter34.Turing.GeneralCircuitToSAT.Emitter
