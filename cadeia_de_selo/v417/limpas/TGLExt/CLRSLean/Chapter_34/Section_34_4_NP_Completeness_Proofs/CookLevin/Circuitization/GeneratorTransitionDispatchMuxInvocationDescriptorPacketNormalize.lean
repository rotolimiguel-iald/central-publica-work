/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionDispatchMuxInvocationDescriptorPacketNormalize.lean (sha256 fe710cdc0bec54ed524f9f5aa4c2568323dba02d2984f171dff502f56c36390e; git blob be467c799ecf303bb5418ab5a486a928a90a40e5).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionDispatchMuxInvocationDescriptorPacketDuplicate
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.UnaryFrameFixedWidthPacketNormalize

/-!
# Standard marked-row normalization of duplicated mux packets

The unified descriptor packets now exist twice on the physical output tape.
This module restores the ordinary delimiter of each packet's last unary field,
making both copies valid inputs for the established marked-row prefix/suffix
routing controllers.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- Standard marked-row representation of both descriptor packet copies. -/
noncomputable def
    verifierTransitionDispatchMuxInvocationDescriptorStandardDuplicatedPacketFrames
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) : List UnaryFrameSym :=
  restoreUnaryFrameFixedWidthPacketSeparators
    (verifierTransitionDispatchMuxInvocationDescriptorDuplicatedPacketFrames
      W input)

/-- Both physical copies are exact ordinary unary rows with retained final
field separators and outer row markers. -/
theorem
    verifierTransitionDispatchMuxInvocationDescriptorStandardDuplicatedPacketFrames_eq
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionDispatchMuxInvocationDescriptorStandardDuplicatedPacketFrames
        W input =
      (verifierTransitionRowSeeds W input).flatMap fun seed =>
        let row := encodeUnaryFrame
          (transitionDispatchMuxInvocationDescriptorValues W.machine.tm seed) ++
          [.frameEnd]
        row ++ row := by
  unfold
    verifierTransitionDispatchMuxInvocationDescriptorStandardDuplicatedPacketFrames
    restoreUnaryFrameFixedWidthPacketSeparators
  rw [verifierTransitionDispatchMuxInvocationDescriptorDuplicatedPacketFrames_eq]
  rw [List.flatMap_assoc]
  apply List.flatMap_congr
  intro seed hseed
  simp only [List.flatMap_append]
  have hne :
      transitionDispatchMuxInvocationDescriptorValues W.machine.tm seed ≠
        [] := by
    intro hempty
    have hlength :=
      transitionDispatchMuxInvocationDescriptorValues_length
        W.machine.tm seed
    rw [hempty] at hlength
    simp only [List.length_nil] at hlength
    have hpositive :=
      transitionDispatchMuxInvocationDescriptorPacketWidth_pos W.machine.tm
    omega
  cases hvalues :
      transitionDispatchMuxInvocationDescriptorValues W.machine.tm seed with
  | nil => exact False.elim (hne hvalues)
  | cons value values =>
      have hone :=
        restoreUnaryFrameFixedWidthPacketSeparators_encode value values
      unfold restoreUnaryFrameFixedWidthPacketSeparators at hone
      simpa only [hvalues] using congrArg (fun frames => frames ++ frames) hone

/-- Packet marking, duplication, and canonical row normalization form one
continuous polynomial-time source pipeline from the verifier word. -/
noncomputable def
    verifierTransitionDispatchMuxInvocationDescriptorStandardDuplicatedPacketFrames_computableInPolyTime
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) :
    _root_.Turing.TM2ComputableInPolyTime id id
      (verifierTransitionDispatchMuxInvocationDescriptorStandardDuplicatedPacketFrames
        W) := by
  let duplicated :=
    verifierTransitionDispatchMuxInvocationDescriptorDuplicatedPacketFrames_computableInPolyTime
      W
  let composed :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
      duplicated
      restoreUnaryFrameFixedWidthPacketSeparators_computableInPolyTime
  change _root_.Turing.TM2ComputableInPolyTime id id
    (fun input : List Γ =>
      restoreUnaryFrameFixedWidthPacketSeparators
        (verifierTransitionDispatchMuxInvocationDescriptorDuplicatedPacketFrames
          W input))
  simpa [Function.comp_def] using Classical.choice composed

end CLRS.Chapter34.Turing.CookLevin
