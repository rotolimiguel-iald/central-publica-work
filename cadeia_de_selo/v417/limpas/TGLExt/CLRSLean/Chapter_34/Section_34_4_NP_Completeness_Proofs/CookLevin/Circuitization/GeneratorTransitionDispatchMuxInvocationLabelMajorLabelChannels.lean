/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionDispatchMuxInvocationLabelMajorLabelChannels.lean (sha256 9a3f783c7df078281e8f69dffd6616aa7f950dc3be2310ad402a3ef1fedcb878; git blob c8a5bbc0e0e25d5b5d633591968649beb5598a34).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 5 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionDispatchMuxInvocationLabelMajorSelectorLabelFrames
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionDispatchMuxInvocationLabelMajorCoordinateLabelFrames
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionDispatchMuxInvocationLabelMajorTrueLabelFrames
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionDispatchMuxInvocationLabelMajorFalseLabelFrames
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionDispatchMuxInvocationDescriptorLabelChannels

/-!
# Closed label-major channel interface

All four final row channels now arise by concrete polynomial-time continuations
of the same label-major descriptor source.  This module pins those outputs to
the four projections of the canonical label-packet family and bundles their
machine witnesses.  It deliberately does not claim a four-way fan-out or row
zipper; that is the next physical construction boundary.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

theorem
    verifierTransitionDispatchMuxInvocationLabelMajorSelectorLabelFrames_eq_channel
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionDispatchMuxInvocationLabelMajorSelectorLabelFrames
        W input =
      verifierTransitionDispatchMuxInvocationDescriptorLabelPacketSelectorFrames
        W input := by
  rw [
    verifierTransitionDispatchMuxInvocationLabelMajorSelectorLabelFrames_eq_existing,
    ←
      verifierTransitionDispatchMuxInvocationDescriptorLabelPacketSelectorFrames_eq]

theorem
    verifierTransitionDispatchMuxInvocationLabelMajorCoordinateLabelFrames_eq_channel
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionDispatchMuxInvocationLabelMajorCoordinateLabelFrames
        W input =
      verifierTransitionDispatchMuxInvocationDescriptorLabelPacketCoordinateFrames
        W input := by
  rw [
    verifierTransitionDispatchMuxInvocationLabelMajorCoordinateLabelFrames_eq_existing,
    ←
      verifierTransitionDispatchMuxInvocationDescriptorLabelPacketCoordinateFrames_eq]

theorem
    verifierTransitionDispatchMuxInvocationLabelMajorTrueLabelFrames_eq_channel
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionDispatchMuxInvocationLabelMajorTrueLabelFrames W input =
      verifierTransitionDispatchMuxInvocationDescriptorLabelPacketTrueFrames
        W input := by
  rw [
    verifierTransitionDispatchMuxInvocationLabelMajorTrueLabelFrames_eq_existing,
    ← verifierTransitionDispatchMuxInvocationDescriptorLabelPacketTrueFrames_eq]

theorem
    verifierTransitionDispatchMuxInvocationLabelMajorFalseLabelFrames_eq_channel
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionDispatchMuxInvocationLabelMajorFalseLabelFrames W input =
      verifierTransitionDispatchMuxInvocationDescriptorLabelPacketFalseFrames
        W input := by
  rw [
    verifierTransitionDispatchMuxInvocationLabelMajorFalseLabelFrames_eq_existing,
    ← verifierTransitionDispatchMuxInvocationDescriptorLabelPacketFalseFrames_eq]

/-- Machine-level evidence for the four independently executed label-major
channels.  A consumer must still provide a physical same-input fan-out and
row zipper before treating these witnesses as one packet compiler. -/
structure TransitionDispatchMuxInvocationLabelMajorChannelCompilers
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) where
  selector : _root_.Turing.TM2ComputableInPolyTime id id
    (verifierTransitionDispatchMuxInvocationLabelMajorSelectorLabelFrames W)
  coordinates : _root_.Turing.TM2ComputableInPolyTime id id
    (verifierTransitionDispatchMuxInvocationLabelMajorCoordinateLabelFrames W)
  whenTrue : _root_.Turing.TM2ComputableInPolyTime id id
    (verifierTransitionDispatchMuxInvocationLabelMajorTrueLabelFrames W)
  whenFalse : _root_.Turing.TM2ComputableInPolyTime id id
    (verifierTransitionDispatchMuxInvocationLabelMajorFalseLabelFrames W)

/-- The four concrete label-major pipelines satisfy the common compiler
interface. -/
noncomputable def
    verifierTransitionDispatchMuxInvocationLabelMajorChannelCompilers
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) :
    TransitionDispatchMuxInvocationLabelMajorChannelCompilers W :=
  { selector :=
      verifierTransitionDispatchMuxInvocationLabelMajorSelectorLabelFrames_computableInPolyTime
        W
    coordinates :=
      verifierTransitionDispatchMuxInvocationLabelMajorCoordinateLabelFrames_computableInPolyTime
        W
    whenTrue :=
      verifierTransitionDispatchMuxInvocationLabelMajorTrueLabelFrames_computableInPolyTime
        W
    whenFalse :=
      verifierTransitionDispatchMuxInvocationLabelMajorFalseLabelFrames_computableInPolyTime
        W }

end CLRS.Chapter34.Turing.CookLevin
