/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionStatementStackRouteHeightActions.lean (sha256 8c95060da659fb8feee5eab95bb42427cfb5099e19a05d368f47894adef99a90; git blob 1c8f5ed2b10beb6aec3b56ed54eb132df257842c).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionStatementStackRouteHeightSource
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionStatementStackValueRouting

/-!
# Descriptor routes for primitive stack-height actions

This module crosses the first semantic boundary from normalized affine
descriptors to actual Cook--Levin stack actions.  It proves that the routed
height stream is exactly the height component produced by the list-valued
push and pop semantics on the real widened source stack.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

/-- A descriptor-only push route: insert the false height wire and discard
the old bottom height coordinate. -/
noncomputable def transitionStackRoutePushHeightValues
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K) :
    List Nat :=
  seed.start :: transitionStackRouteFirstValues
    (transitionStackRouteTrimSuffix 1
      (transitionStackRouteHeightProgressions tm seed k))

/-- A descriptor-only pop route.  At zero capacity pop is the identity;
otherwise it inserts the fresh top-height wire, drops the old top two
coordinates, and appends the false bottom coordinate. -/
noncomputable def transitionStackRoutePopHeightValues
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K)
    (fresh : Nat) : List Nat :=
  match workHeight tm seed.height with
  | 0 => transitionStackRouteFirstValues
      (transitionStackRouteHeightProgressions tm seed k)
  | _ + 1 => fresh :: transitionStackRouteFirstValues
      (transitionStackRouteDropFamily 2
        (transitionStackRouteHeightProgressions tm seed k)) ++ [seed.start]

/-- The height component read from the real widened source stack is exactly
the first-track stream of its two affine descriptors. -/
theorem transitionWidenedStackHeightValues_eq_routeSource
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K) :
    (TransitionStackValueBlock.ofWires
      ((arithmeticWidenedCfgWires tm seed.height seed.start
        seed.rowBase).stack k)).heightValues =
      transitionStackRouteFirstValues
        (transitionStackRouteHeightProgressions tm seed k) := by
  rw [transitionStackRouteHeightProgressions_values]
  unfold TransitionStackValueBlock.ofWires transitionStackHeightWireValues
    transitionWidenedFallbackStackHeightValues
  apply List.ofFn_inj.mpr
  funext index
  exact arithmeticWidenedCfgWires_stackHeight tm seed k index

/-- The descriptor push route agrees exactly with the height component of the
actual list-valued push operation, including zero capacity. -/
theorem transitionStackRoutePushHeightValues_eq
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K)
    (symbol : SymbolWires tm k) :
    transitionStackRoutePushHeightValues tm seed k =
      ((TransitionStackValueBlock.ofWires
        ((arithmeticWidenedCfgWires tm seed.height seed.start
          seed.rowBase).stack k)).push tm k (workHeight tm seed.height)
            seed.start symbol).heightValues := by
  have hsource :
      (TransitionStackValueBlock.ofWires
        ((arithmeticWidenedCfgWires tm seed.height seed.start
          seed.rowBase).stack k)).heightValues =
        transitionWidenedFallbackStackHeightValues tm seed k :=
    (transitionWidenedStackHeightValues_eq_routeSource tm seed k).trans
      (transitionStackRouteHeightProgressions_values tm seed k)
  have hlength :
      (TransitionStackValueBlock.ofWires
        ((arithmeticWidenedCfgWires tm seed.height seed.start
          seed.rowBase).stack k)).heightValues.length =
        workHeight tm seed.height + 1 := by
    simp [TransitionStackValueBlock.ofWires,
      transitionStackHeightWireValues]
  unfold transitionStackRoutePushHeightValues
  rw [transitionStackRouteHeightTrimSuffix_values]
  rw [← hsource]
  unfold List.rdrop
  rw [hlength]
  by_cases hzero : workHeight tm seed.height = 0
  · simp [TransitionStackValueBlock.push, hzero]
  · obtain ⟨height, hheight⟩ := Nat.exists_eq_succ_of_ne_zero hzero
    simp [TransitionStackValueBlock.push, hheight]

/-- The descriptor pop route agrees exactly with the height component of the
actual list-valued pop operation, including its zero-capacity identity case. -/
theorem transitionStackRoutePopHeightValues_eq
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K)
    (fresh : Nat) :
    transitionStackRoutePopHeightValues tm seed k fresh =
      ((TransitionStackValueBlock.ofWires
        ((arithmeticWidenedCfgWires tm seed.height seed.start
          seed.rowBase).stack k)).pop tm k (workHeight tm seed.height)
            seed.start (seed.start + 1) fresh).heightValues := by
  unfold transitionStackRoutePopHeightValues
  by_cases hzero : workHeight tm seed.height = 0
  · simp only [hzero, TransitionStackValueBlock.pop]
    exact (transitionWidenedStackHeightValues_eq_routeSource tm seed k).symm
  · obtain ⟨height, hheight⟩ := Nat.exists_eq_succ_of_ne_zero hzero
    simp only [hheight, TransitionStackValueBlock.pop]
    rw [transitionStackRouteHeightDrop_values]
    rw [← (transitionWidenedStackHeightValues_eq_routeSource tm seed k).trans
      (transitionStackRouteHeightProgressions_values tm seed k)]

end CLRS.Chapter34.Turing.CookLevin
