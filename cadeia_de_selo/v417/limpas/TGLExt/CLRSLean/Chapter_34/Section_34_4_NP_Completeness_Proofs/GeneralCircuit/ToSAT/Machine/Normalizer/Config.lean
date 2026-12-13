/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/Normalizer/Config.lean (sha256 ffed69a98b4faab7f4923d71d9be01de891acc193605b5b7de7f45254d2b2eac; git blob e69b0c6fc30f4252fade182c89937be369ac4a82).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Normalizer.Basic

/-!
# Guarded circuit normalizer: named configurations
-/

namespace CLRS.Chapter34.Turing.GeneralCircuitToSAT.Normalizer

/-- Concrete stack family used by all phase specifications. -/
abbrev stackContents (input : List CircuitSym)
    (output rows : List NormalizedCircuitSym)
    (inputCount gateCount operand saved outputIndex : Nat) :
    ∀ stack : Stack, List (Alphabet stack)
  | .input => input
  | .output => output
  | .rows => rows
  | .inputCount => List.replicate inputCount ()
  | .gateCount => List.replicate gateCount ()
  | .operand => List.replicate operand ()
  | .saved => List.replicate saved ()
  | .outputIndex => List.replicate outputIndex ()

/-- Named constructor for configurations in exact run lemmas. -/
def cfg (label : Option Label) (state : State)
    (input : List CircuitSym) (output rows : List NormalizedCircuitSym)
    (inputCount gateCount operand saved outputIndex : Nat) : machine.Cfg :=
  ⟨label, state, stackContents input output rows inputCount gateCount operand saved outputIndex⟩

/-- Short name for the normalizer transition function. -/
def step : machine.Cfg → Option machine.Cfg := machine.step

end CLRS.Chapter34.Turing.GeneralCircuitToSAT.Normalizer
