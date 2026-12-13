/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/PolyBuilder/UnaryFrameQuoteRuntime.lean (sha256 28fe4f9ee354967aadad7846b19192503433d22258a703954c01a56bd963dfa3; git blob 65ac3c4ff2d1ebb828ac1aad0b67bcd71c24020d).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 3 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.UnaryFrameQuoteSimulation
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Reverse
import TGLExt.CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

/-!
# Polynomial runtime of unary-frame quoting
-/

noncomputable section

namespace CLRS.Chapter34.Turing.PolyBuilder

/-- The concrete quoting controller, before forward-order restoration. -/
noncomputable def unaryFrameQuoteMarkedRev_computableInPolyTime :
    _root_.Turing.TM2ComputableInPolyTime id id
      (fun input : List UnaryFrameSym =>
        (encodeUnaryFrameMarkedRowFamily
          (quotedUnaryFrameSingleton input)).reverse) where
  tm := compile unaryFrameQuoteMarkedRevProgram
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 3 * Polynomial.X + 3
  outputsFun := fun input => by
    have builderRun := unaryFrameQuoteMarkedRev_run input
    have compiledRun := compile_evalsToInTime
      unaryFrameQuoteMarkedRevProgram builderRun
    have machineRun : _root_.StateTransition.EvalsToInTime
        (compile unaryFrameQuoteMarkedRevProgram).step
        (_root_.Turing.initList
          (compile unaryFrameQuoteMarkedRevProgram) input)
        (some (_root_.Turing.haltList
          (compile unaryFrameQuoteMarkedRevProgram)
          (encodeUnaryFrameMarkedRowFamily
            (quotedUnaryFrameSingleton input)).reverse))
        (unaryFrameQuoteMarkedSteps input) := by
      simpa only [encodeCfg_initialCfg, encodeCfg_haltCfg] using compiledRun
    have htime : unaryFrameQuoteMarkedSteps input ≤
        (3 * Polynomial.X + 3).eval input.length := by
      simp [unaryFrameQuoteMarkedSteps]
    have boundedRun : _root_.StateTransition.EvalsToInTime
        (compile unaryFrameQuoteMarkedRevProgram).step
        (_root_.Turing.initList
          (compile unaryFrameQuoteMarkedRevProgram) input)
        (some (_root_.Turing.haltList
          (compile unaryFrameQuoteMarkedRevProgram)
          (encodeUnaryFrameMarkedRowFamily
            (quotedUnaryFrameSingleton input)).reverse))
        ((3 * Polynomial.X + 3).eval input.length) :=
      ⟨machineRun.toEvalsTo, machineRun.steps_le_m.trans htime⟩
    simpa [_root_.Turing.TM2OutputsInTime, compile] using boundedRun

/-- Forward marked singleton quoting in polynomial time. -/
noncomputable def unaryFrameQuoteMarked_computableInPolyTime :
    _root_.Turing.TM2ComputableInPolyTime id
      encodeUnaryFrameMarkedRowFamily quotedUnaryFrameSingleton := by
  let composed :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
      unaryFrameQuoteMarkedRev_computableInPolyTime
      (reverse_computableInPolyTime (Γ := UnaryFrameSym))
  let raw := Classical.choice composed
  exact
    { tm := raw.tm
      inputAlphabet := raw.inputAlphabet
      outputAlphabet := raw.outputAlphabet
      time := raw.time
      outputsFun := fun input => by
        have run := raw.outputsFun input
        simpa [Function.comp_def] using run }

/-- Quote the output of any concrete unary-frame transducer as one safe outer
row, while preserving the original raw input. -/
noncomputable def unaryFrameQuoteAfter_computableInPolyTime
    {α Γ : Type} [Fintype Γ] {encode : α → List Γ}
    {f : α → List UnaryFrameSym}
    (M : _root_.Turing.TM2ComputableInPolyTime encode id f) :
    _root_.Turing.TM2ComputableInPolyTime encode
      encodeUnaryFrameMarkedRowFamily
      (fun input => quotedUnaryFrameSingleton (f input)) := by
  let composed :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch M
      unaryFrameQuoteMarked_computableInPolyTime
  simpa [Function.comp_def] using Classical.choice composed

end CLRS.Chapter34.Turing.PolyBuilder
