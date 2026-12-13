/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionStatementAffineContextRecursiveSegments.lean (sha256 710856bb94b34bd77a8009e8f3a35b336a755ded04db4330ee69d5fbfda3c89d; git blob fb6a6e5418d3b43a5cf2368ada4a17629dffc101).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionStatementAffineContextRecursiveBudget
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionDispatchMuxInvocationSegments

/-!
# Progression-controller segments for recursive statement muxes

Each nested branch mux is lowered to the same fixed generic progression
controller already used by the shallow compiler.  The arm rows now come from
the total recursive route, but the segment expansion and controller alphabet
are unchanged.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder
open _root_.Turing.TM2 _root_.Turing.TM2.Stmt

/-- Singleton progression segments for one recursively routed branch mux. -/
def transitionStmtRecursiveBranchMuxInvocationSegments
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed)
    (labelOffset : TransitionAffineNat)
    (context : TransitionStmtAffineContext tm) (test : tm.σ → Bool)
    (whenTrue whenFalse : _root_.Turing.TM2.Stmt tm.Γ tm.Λ tm.σ)
    (hsupport : ∀ k,
      stmtPushSet tm (.branch test whenTrue whenFalse) k ⊆
        reachableAlphabet tm k) : List AffineMuxInvocationProgression :=
  let view := transitionStmtRecursiveBranchMuxInvocationView tm seed
    labelOffset context test whenTrue whenFalse hsupport
  affineMuxInvocationSingletonSegments view.selector view.frames

/-- The generic progression controller expands those segments to the exact
tagged mux payload used by the recursive statement phases. -/
theorem transitionStmtRecursiveBranchMuxInvocationSegments_frames
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed)
    (hwork : 0 < workHeight tm seed.height)
    (labelOffset : TransitionAffineNat)
    (context : TransitionStmtAffineContext tm) (test : tm.σ → Bool)
    (whenTrue whenFalse : _root_.Turing.TM2.Stmt tm.Γ tm.Λ tm.σ)
    (hsupport : ∀ k,
      stmtPushSet tm (.branch test whenTrue whenFalse) k ⊆
        reachableAlphabet tm k)
    (htruePadding : transitionStmtRecursiveContextPadding tm seed
      (transitionStmtBranchTrueContext tm context test) whenTrue
      (transitionStmtBranchTrueSupport tm test whenTrue whenFalse hsupport))
    (hfalsePadding : transitionStmtRecursiveContextPadding tm seed
      (transitionStmtBranchFalseContext tm context test whenTrue) whenFalse
      (transitionStmtBranchFalseSupport tm test whenTrue whenFalse
        hsupport)) :
    affineMuxInvocationProgressionFamilyFrames
        (transitionStmtRecursiveBranchMuxInvocationSegments tm seed
          labelOffset context test whenTrue whenFalse hsupport) =
      (transitionStmtRecursiveBranchMuxInvocationView tm seed labelOffset
        context test whenTrue whenFalse hsupport).encode := by
  have htrueCapacity :=
    transitionStmtRecursiveContextPadding_linearResult_capacity tm seed
      (transitionStmtBranchTrueContext tm context test) whenTrue
      (transitionStmtBranchTrueSupport tm test whenTrue whenFalse hsupport)
      htruePadding
  have hfalseCapacity :=
    transitionStmtRecursiveContextPadding_linearResult_capacity tm seed
      (transitionStmtBranchFalseContext tm context test whenTrue) whenFalse
      (transitionStmtBranchFalseSupport tm test whenTrue whenFalse hsupport)
      hfalsePadding
  have hframes :=
    transitionStmtRecursiveBranchMuxInvocationView_frames tm seed hwork
      labelOffset context test whenTrue whenFalse hsupport htrueCapacity
      hfalseCapacity
  have hselector := transitionStmtBranchSelectorForm_value tm seed
    labelOffset context test
  have hviewSelector :
      (transitionStmtRecursiveBranchMuxInvocationView tm seed labelOffset
        context test whenTrue whenFalse hsupport).selector =
        transitionStmtBranchSemanticSelector tm seed labelOffset context
          test := by
    simpa [transitionStmtRecursiveBranchMuxInvocationView,
      transitionStmtBranchSemanticSelector] using hselector
  unfold transitionStmtRecursiveBranchMuxInvocationSegments
    TransitionDispatchMuxInvocationView.encode
  dsimp only
  rw [hviewSelector, hframes]
  apply affineMuxInvocationSingletonSegments_frames
  · exact affineMuxFinCanonicalFrames_selector _ _ _ _ _
  · exact affineMuxFinCanonicalFrames_falseArm _ _ _ _ _

end CLRS.Chapter34.Turing.CookLevin
