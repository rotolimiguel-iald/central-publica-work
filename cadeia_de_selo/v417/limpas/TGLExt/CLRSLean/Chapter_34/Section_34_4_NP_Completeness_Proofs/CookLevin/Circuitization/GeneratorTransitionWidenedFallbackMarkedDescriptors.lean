/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionWidenedFallbackMarkedDescriptors.lean (sha256 d5d71749a25b28a1bd22740240d7139ef9ca4098ea397396461692180a37e2b5; git blob ff0036490ed3db5653d3d1886ed0fddcf7e84e90).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionWidenedFallbackFrames
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.AffineUnaryTripleProgressionRowMark

/-!
# Marked widened-fallback descriptors from the raw verifier word

This is the concrete source boundary needed by descriptor-local stack-route
passes: the already verified raw-input affine source is followed by the fixed
seven-field row marker.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- Every runtime widened-fallback progression descriptor, now with an outer
row marker suitable for descriptor-local streaming rewrites. -/
noncomputable def verifierTransitionWidenedFallbackMarkedDescriptorFrames
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) : List UnaryFrameSym :=
  markAffineUnaryTripleProgressionRows
    (verifierTransitionWidenedFallbackDescriptorFrames W input)

/-- Exact marked descriptor semantics over every transition-row seed. -/
theorem verifierTransitionWidenedFallbackMarkedDescriptorFrames_eq
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionWidenedFallbackMarkedDescriptorFrames W input =
      encodeAffineUnaryTripleProgressionMarkedFamily
        ((verifierTransitionRowSeeds W input).flatMap
          (transitionWidenedFallbackProgressions W.machine.tm)) := by
  unfold verifierTransitionWidenedFallbackMarkedDescriptorFrames
  rw [verifierTransitionWidenedFallbackDescriptorFrames_eq]
  exact markAffineUnaryTripleProgressionRows_encode _

/-- One fixed polynomial-time TM2 emits the marked descriptor family directly
from the original verifier input. -/
noncomputable def
    verifierTransitionWidenedFallbackMarkedDescriptorFrames_computableInPolyTime
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) :
    _root_.Turing.TM2ComputableInPolyTime id id
      (verifierTransitionWidenedFallbackMarkedDescriptorFrames W) := by
  let composed :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
      (verifierTransitionWidenedFallbackDescriptorFrames_computableInPolyTime W)
      markAffineUnaryTripleProgressionRows_computableInPolyTime
  let result := Classical.choice composed
  exact
    { tm := result.tm
      inputAlphabet := result.inputAlphabet
      outputAlphabet := result.outputAlphabet
      time := result.time
      outputsFun := fun input => by
        have run := result.outputsFun input
        simpa only [Function.comp_apply, id_eq,
          verifierTransitionWidenedFallbackMarkedDescriptorFrames] using run }

end CLRS.Chapter34.Turing.CookLevin
