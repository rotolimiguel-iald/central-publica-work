/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/PolyBuilder/Narrowing.lean (sha256 054486f1c1fe1c825ba47fda9d9037b62cc2e638159be0c0bac6a7b5a63d011a; git blob c4f1ceabb1b6629df9dc8b8d795294390866ca78).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.OrFin
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Tableau.Workspace

/-!
# Executable Cook--Levin narrowing trace

This module connects the pure narrowing trace in `Tableau.Workspace` to one
fixed `PolyBuilder` machine.  The machine emits the false-seeded overflow
disjunction and its final negation in one continuous run; the intermediate OR
phase does not halt and hand its output to a second machine.
-/

noncomputable section

open StateTransition

namespace CLRS.Chapter34.Turing.PolyBuilder

open CookLevin

/-- Canonical runtime OR frames for the overflow-height wires inspected by
Cook--Levin narrowing. -/
def affineNarrowCfgFrames {tm : _root_.Turing.FinTM2} {H : Nat}
    (start : Nat) (source : CfgWires tm (workHeight tm H)) :
    List AffineOrFinPairFrame :=
  affineOrFinCanonicalFrames start (narrowCfgOverflowWires source)

/-- The exact input consumed by the continuous OR-then-NOT controller. -/
def encodeAffineNarrowCfgInput {tm : _root_.Turing.FinTM2} {H : Nat}
    (start : Nat) (source : CfgWires tm (workHeight tm H)) :
    List UnaryFrameSym :=
  let disjunction := CircuitBuilder.disjunctionGateTrace start
    (narrowCfgOverflowWires source)
  encodeAffineOrThenNotInput (affineNarrowCfgFrames start source)
    disjunction.wire

/-- The machine's forward byte stream is exactly the semantic narrowing trace. -/
theorem affineNarrowCfgGateStream_eq_trace
    {tm : _root_.Turing.FinTM2} {H : Nat}
    (start : Nat) (source : CfgWires tm (workHeight tm H)) :
    let disjunction := CircuitBuilder.disjunctionGateTrace start
      (narrowCfgOverflowWires source)
    affineOrThenNotGateStream (affineNarrowCfgFrames start source)
        disjunction.wire =
      (narrowCfgGateTrace start source).gates.flatMap encodeCircuitGate := by
  dsimp only
  simpa [affineNarrowCfgFrames, narrowCfgGateTrace] using
    affineOrThenNotGateStream_eq_trace start (narrowCfgOverflowWires source)

/-- One fixed machine emits the complete narrowing gate trace and halts with
all scratch stacks cleared. -/
def affineNarrowCfg_run {tm : _root_.Turing.FinTM2} {H : Nat}
    (start : Nat) (source : CfgWires tm (workHeight tm H))
    (output : List CircuitSym) :
    let disjunction := CircuitBuilder.disjunctionGateTrace start
      (narrowCfgOverflowWires source)
    EvalsToInTime (step affineOrFinRevProgram)
      (affineOrThenNotLoopCfg (encodeAffineNarrowCfgInput start source) output)
      (some (haltCfg affineOrFinRevProgram
        (((narrowCfgGateTrace start source).gates.flatMap
          encodeCircuitGate).reverse ++ output)))
      (affineOrThenNotRevSteps (affineNarrowCfgFrames start source)
        disjunction.wire) := by
  dsimp only
  simpa [encodeAffineNarrowCfgInput, affineNarrowCfgFrames,
    narrowCfgGateTrace] using
    affineOrThenNotCanonical_run start (narrowCfgOverflowWires source) output

/-- The exact narrowing controller runtime is linear in its explicit input. -/
theorem affineNarrowCfgRev_steps_le
    {tm : _root_.Turing.FinTM2} {H : Nat}
    (start : Nat) (source : CfgWires tm (workHeight tm H)) :
    let disjunction := CircuitBuilder.disjunctionGateTrace start
      (narrowCfgOverflowWires source)
    affineOrThenNotRevSteps (affineNarrowCfgFrames start source)
        disjunction.wire ≤
      100 * (encodeAffineNarrowCfgInput start source).length + 2 := by
  dsimp only
  simpa [encodeAffineNarrowCfgInput] using
    affineOrThenNotRev_steps_le (affineNarrowCfgFrames start source)
      (CircuitBuilder.disjunctionGateTrace start
        (narrowCfgOverflowWires source)).wire

end CLRS.Chapter34.Turing.PolyBuilder
