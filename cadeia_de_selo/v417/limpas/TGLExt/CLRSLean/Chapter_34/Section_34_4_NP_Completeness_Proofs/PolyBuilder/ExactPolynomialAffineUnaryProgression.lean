/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/PolyBuilder/ExactPolynomialAffineUnaryProgression.lean (sha256 7e801136dc841b1a7db9396cf47e124e1ed3778fae67a85bdf51379b89e94afc; git blob c700826c9c35b945be61c8425140ea462eb7a04d).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.AffineUnaryProgression
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.ExactPolynomialUnaryFrameFamily

/-!
# Exact polynomial affine unary progressions

This module connects raw source words to the runtime affine progression
controller.  A shared exact-polynomial compiler first emits the three unary
parameters {lit}`(base, step, count)`; the fixed affine controller then
expands them into every runtime value.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.PolyBuilder

/-- Evaluate three fixed natural polynomials into one runtime progression. -/
def exactPolynomialAffineUnaryProgression {Γ : Type}
    (base step count : Polynomial Nat) (input : List Γ) :
    AffineUnaryProgression :=
  { base := base.eval input.length
    step := step.eval input.length
    count := count.eval input.length }

/-- The structured progression encoding is byte-for-byte the existing exact
three-polynomial unary-frame family. -/
theorem exactPolynomialAffineUnaryProgression_encode {Γ : Type}
    (base step count : Polynomial Nat) (input : List Γ) :
    encodeAffineUnaryProgression
        (exactPolynomialAffineUnaryProgression base step count input) =
      exactPolynomialUnaryFrames [base, step, count] input := by
  rfl

/-- Public forward expansion from a raw source word. -/
def exactPolynomialAffineUnaryProgressionFrameStream {Γ : Type}
    (base step count : Polynomial Nat) (input : List Γ) :
    List UnaryFrameSym :=
  affineUnaryProgressionFrameStream
    (exactPolynomialAffineUnaryProgression base step count input)

set_option maxHeartbeats 800000 in
/-- A single fixed polynomial-time TM2 maps the raw source word to the exact
delimiter-bearing affine progression. -/
noncomputable def
    exactPolynomialAffineUnaryProgressionFrameStream_computableInPolyTime
    {Γ : Type} [Fintype Γ]
    (base step count : Polynomial Nat) :
    _root_.Turing.TM2ComputableInPolyTime id id
      (@exactPolynomialAffineUnaryProgressionFrameStream
        Γ base step count) := by
  have source : _root_.Turing.TM2ComputableInPolyTime id
      encodeAffineUnaryProgression
      (@exactPolynomialAffineUnaryProgression Γ base step count) := by
    let compiled := exactPolynomialUnaryFrames_computableInPolyTime
      (Γ := Γ) [base, step, count]
    exact
      { tm := compiled.tm
        inputAlphabet := compiled.inputAlphabet
        outputAlphabet := compiled.outputAlphabet
        time := compiled.time
        outputsFun := fun input => by
          simpa [exactPolynomialAffineUnaryProgression_encode] using
            compiled.outputsFun input }
  let composed :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
      source affineUnaryProgressionFrameStream_computableInPolyTime
  have hfunction :
      (fun input : List Γ =>
        affineUnaryProgressionFrameStream
          (exactPolynomialAffineUnaryProgression base step count input)) =
        @exactPolynomialAffineUnaryProgressionFrameStream
          Γ base step count := rfl
  rw [← hfunction]
  simpa [Function.comp_def] using Classical.choice composed

end CLRS.Chapter34.Turing.PolyBuilder
