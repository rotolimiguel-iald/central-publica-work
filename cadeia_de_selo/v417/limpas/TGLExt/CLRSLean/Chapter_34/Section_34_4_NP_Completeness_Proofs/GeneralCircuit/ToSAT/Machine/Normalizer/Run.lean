/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/Normalizer/Run.lean (sha256 16d937cf60cfb33e9a2a932682c1e5883e8c28b7904fa8ce0946e07ad98cf8b6; git blob c96c7f12e10c214034ebc07ba0f9af6b6630fa8b).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Normalizer.MalformedRun

/-!
# Guarded circuit normalizer: public exact run

This small facade packages total exact semantics in Mathlib's standard
`TM2OutputsInTime` interface.  The time parameter is the chosen exact run
length; the next layer replaces it with one uniform polynomial in input size.
-/

namespace CLRS.Chapter34.Turing.GeneralCircuitToSAT.Normalizer

open Computability StateTransition

/-- The fixed normalizer outputs the guarded normalization on every raw input
in some finite number of steps. -/
theorem outputs (input : List CircuitSym) :
    ∃ steps,
      Nonempty (_root_.Turing.TM2OutputsInTime machine input
        (some (normalizeGeneralCircuit input)) steps) := by
  rcases normalizer_run input with ⟨steps, hrun⟩
  refine ⟨steps, ⟨{
    steps := steps
    evals_in_steps := ?_
    steps_le_m := le_rfl }⟩⟩
  change (flip Option.bind step)^[steps]
    (some (_root_.Turing.initList machine input)) =
      some (_root_.Turing.haltList machine (normalizeGeneralCircuit input))
  exact hrun

end CLRS.Chapter34.Turing.GeneralCircuitToSAT.Normalizer
