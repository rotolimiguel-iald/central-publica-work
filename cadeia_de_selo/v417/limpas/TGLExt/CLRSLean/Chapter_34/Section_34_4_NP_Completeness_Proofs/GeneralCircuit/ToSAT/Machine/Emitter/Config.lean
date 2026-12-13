/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/Emitter/Config.lean (sha256 84baf1b9ea423e92f70db60bd174f965dff31d7bfde506e0955aa0cdcd05a5d3; git blob cb3e3cf34cf18d338c0b1f362ae0fc57675b7cf0).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Emitter.Basic

/-! # General-circuit formula emitter: named configurations -/

namespace CLRS.Chapter34.Turing.GeneralCircuitToSAT.Emitter

abbrev stackContents (input : List NormalizedCircuitSym)
    (output : List FormulaSym) (inputCount saved : Nat) :
    ∀ stack : Stack, List (Alphabet stack)
  | .input => input
  | .output => output
  | .inputCount => List.replicate inputCount ()
  | .saved => List.replicate saved ()

def cfg (label : Option Label) (state : State)
    (input : List NormalizedCircuitSym) (output : List FormulaSym)
    (inputCount saved : Nat) : reverseMachine.Cfg :=
  ⟨label, state, stackContents input output inputCount saved⟩

def step : reverseMachine.Cfg → Option reverseMachine.Cfg := reverseMachine.step

end CLRS.Chapter34.Turing.GeneralCircuitToSAT.Emitter
