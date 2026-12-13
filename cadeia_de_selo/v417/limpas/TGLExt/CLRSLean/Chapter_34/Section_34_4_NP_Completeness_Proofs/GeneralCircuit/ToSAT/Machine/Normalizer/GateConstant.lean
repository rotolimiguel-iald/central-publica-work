/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/Normalizer/GateConstant.lean (sha256 6e358f7deb4db116395cca5f6c3961106f39deb9d33dd8878d3bb72dec146f55; git blob ca334fd9c3f929d2bc0037bc935c8ba590cc3c22).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Normalizer.GateInput

/-!
# Guarded circuit normalizer: constant gates
-/

namespace CLRS.Chapter34.Turing.GeneralCircuitToSAT.Normalizer

open Computability StateTransition

private abbrev transition := flip Option.bind step

def constantKind : Bool → GateKind
  | false => .constFalse
  | true => .constTrue

/-- Constants need only the shared chronological-index pass; their finite tag
phase closes the row and advances the gate counter. -/
theorem constantGate_phase (state : State) (value : Bool) (gateIndex : Nat)
    (input : List CircuitSym) (output rows : List NormalizedCircuitSym)
    (inputCount : Nat) :
    ∃ finalState,
      transition^[2 * gateIndex + 3]
        (some (cfg (some .gates) state
          (encodeCircuitGate (.const value) ++ input) output rows
          inputCount gateIndex 0 0 0)) =
        some (cfg (some .gates) finalState input output
          ((encodeNormalizedGateRow gateIndex (.const value)).reverse ++ rows)
          inputCount (gateIndex + 1) 0 0 0) := by
  have h₁ : transition^[1]
      (some (cfg (some .gates) state
        (encodeCircuitGate (.const value) ++ input) output rows
        inputCount gateIndex 0 0 0)) =
      some (cfg (some (.rowIndexCopy (constantKind value)))
        { state with inputBuffer := some (rawGateTag (constantKind value)) }
        input output (.gateRowMark :: rows) inputCount gateIndex 0 0 0) := by
    change step (cfg (some .gates) state
      (encodeCircuitGate (.const value) ++ input) output rows
      inputCount gateIndex 0 0 0) = _
    have htag := gates_tag_step state (constantKind value) input output rows
      inputCount gateIndex 0 0 0
    cases value <;>
      simpa [encodeCircuitGate, constantKind, rawGateTag] using htag
  rcases rowPrefix_phase
      { state with inputBuffer := some (rawGateTag (constantKind value)) }
      (constantKind value) gateIndex input output (.gateRowMark :: rows)
      inputCount 0 0 with ⟨s₂, h₂⟩
  have hfull := step_comp _ _ h₁ h₂
  refine ⟨s₂, ?_⟩
  have hsteps : 1 + (2 * gateIndex + 2) = 2 * gateIndex + 3 := by omega
  rw [← hsteps]
  cases value <;>
    simpa [encodeNormalizedGateRow, encodeNormalizedNat, encodeNormalizedGate,
      constantKind, rawGateTag, normalizedGateTag, afterRowPrefixLabel,
      afterRowPrefixRows, afterRowPrefixGateCount, List.reverse_append,
      List.append_assoc, List.reverse_replicate] using hfull

end CLRS.Chapter34.Turing.GeneralCircuitToSAT.Normalizer
