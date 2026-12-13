/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionStatementTerminalStackRouteWidths.lean (sha256 1f2cca9ec0bea89a0cfcf49c78c985f8846bb7efb0538e1e79c6796228767df0; git blob 7de45cc8bc6c0d9e28f83ec60273a5ce87f87638).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionStatementTerminalStackValueRouting
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionStatementStackValueShape

/-!
# Canonical widths of terminal stack value routes

Every per-stack terminal route has the same length as its canonical tableau
stack block.  Thus the remaining source compiler may stream fixed-width stack
blocks without depending on the particular push/pop path selected by a label.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

/-- The list of routed stack-block lengths is exactly the list of canonical
tableau stack widths, in the same fixed machine-stack order. -/
theorem TransitionStmtTerminalRowLayout.stackValueRouteValues_map_length
    (tm : _root_.Turing.FinTM2) (start height falseWire trueWire : Nat)
    (source : CfgWires tm height)
    (layout : TransitionStmtTerminalRowLayout tm) :
    (layout.stackValueRouteValues tm start height falseWire trueWire source).map
        List.length =
      (arithmeticRuntimeStackSourceIndices tm).map fun position =>
        cfgStackBitWidth tm height
          ((arithmeticStackEquiv tm).symm position) := by
  unfold TransitionStmtTerminalRowLayout.stackValueRouteValues
    TransitionStmtTerminalRowLayout.stackValueBlocks
  simp only [List.map_map]
  apply List.map_congr_left
  intro position hposition
  let k := (arithmeticStackEquiv tm).symm position
  let block := transitionStmtSelectedStackActionValues_eval tm k start height
    falseWire trueWire (TransitionStackValueBlock.ofWires (source.stack k))
    (transitionStmtStackActionsFor tm k layout.stackActions)
  change block.flatten.length = cfgStackBitWidth tm height k
  apply TransitionStackValueBlock.HasShape.flatten_length_eq_cfgStackBitWidth
  apply transitionStmtSelectedStackActionValues_eval_hasShape
  exact TransitionStackValueBlock.hasShape_ofWires tm k height
    (source.stack k)

end CLRS.Chapter34.Turing.CookLevin
