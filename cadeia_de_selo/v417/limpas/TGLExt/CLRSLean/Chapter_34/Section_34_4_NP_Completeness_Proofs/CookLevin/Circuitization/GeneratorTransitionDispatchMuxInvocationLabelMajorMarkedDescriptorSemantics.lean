/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionDispatchMuxInvocationLabelMajorMarkedDescriptorSemantics.lean (sha256 375d792bef96cf879c612b4a8c0d9e77512ddbb0bda90ca78a290087faacfebf; git blob b76ee98cf0a3efa9256d0f0e2fc0ad328759c5f4).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionDispatchMuxInvocationLabelMajorDescriptorSemantics

/-!
# Physical semantics of marked label-major dispatch descriptors

The source module supplies the concrete delimiter-rewriting TM2, while the
semantics module identifies its ordinary unary values with canonical
label-local descriptor packets.  This file joins those two interfaces: the
actual machine output is exactly the cyclic unary encoding of the canonical
descriptor values under the verifier-fixed label-boundary table.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- Canonical physical target of the label-major delimiter pass. -/
noncomputable def
    verifierTransitionDispatchMuxInvocationLabelMajorCanonicalMarkedDescriptorFrames
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) : List UnaryFrameSym :=
  encodeUnaryFrameWithDelimiterCycle
    (transitionDispatchMuxInvocationLabelMajorDescriptorDelimiterTable
      W.machine.tm)
    (transitionDispatchMuxInvocationLabelMajorDescriptorDelimiterTable_nonempty
      W.machine.tm)
    ((verifierTransitionRowSeeds W input).flatMap fun seed =>
      (transitionDispatchMuxInvocationLabelMajorCanonicalDescriptorValueGroups
        W.machine.tm seed).flatten)

/-- The concrete raw-input delimiter machine emits the canonical marked
descriptor value stream byte for byte. -/
theorem
    verifierTransitionDispatchMuxInvocationLabelMajorMarkedDescriptorFrames_eq_canonical
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionDispatchMuxInvocationLabelMajorMarkedDescriptorFrames
        W input =
      verifierTransitionDispatchMuxInvocationLabelMajorCanonicalMarkedDescriptorFrames
        W input := by
  unfold
    verifierTransitionDispatchMuxInvocationLabelMajorMarkedDescriptorFrames
    verifierTransitionDispatchMuxInvocationLabelMajorCanonicalMarkedDescriptorFrames
  rw [
    verifierTransitionDispatchMuxInvocationLabelMajorDescriptorFrames_eq_canonical]
  exact rewriteUnaryFrameDelimiters_encodeUnaryFrame _ _ _

end CLRS.Chapter34.Turing.CookLevin
