/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/PolyBuilder/FixedPairSameInputConcat.lean (sha256 bb545373313a04b5b90c287602b7d245e7b440d5b3ddad2ab77d0782e2dd1ab4; git blob f34261c41c505e39513e5142ecec65b047b87169).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.FixedPairCodecRuntime
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.UnaryFrameSameInputConcat

/-!
# Same-input concatenation through a fixed pair codec

The existing parallel concatenator works over `UnaryFrameSym`.  A fixed
two-symbol left-invertible code transports that closure theorem to any finite
alphabet admitting such a code.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.PolyBuilder

/-- Two same-input transducers can be concatenated after transporting their
output alphabet through a fixed pair code over `UnaryFrameSym`. -/
noncomputable def fixedPairSameInputConcat_computableInPolyTime
    {α Γ Ω : Type} [Fintype Γ] [Fintype Ω]
    {inputEncoding : α → List Γ}
    (encode : Ω → UnaryFrameSym × UnaryFrameSym)
    (decode : UnaryFrameSym → UnaryFrameSym → Ω)
    (hleft : ∀ symbol, decode (encode symbol).1 (encode symbol).2 = symbol)
    {left right : α → List Ω}
    (M₁ : _root_.Turing.TM2ComputableInPolyTime inputEncoding id left)
    (M₂ : _root_.Turing.TM2ComputableInPolyTime inputEncoding id right) :
    _root_.Turing.TM2ComputableInPolyTime inputEncoding id
      (fun input => left input ++ right input) := by
  let encoder := fixedPairEncode_computableInPolyTime encode
  let leftEncodedExists :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch M₁ encoder
  let rightEncodedExists :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch M₂ encoder
  let leftEncoded := Classical.choice leftEncodedExists
  let rightEncoded := Classical.choice rightEncodedExists
  let joined := unaryFrameSameInputConcat_computableInPolyTime
    leftEncoded rightEncoded
  let decodedExists :=
    _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch joined
      (fixedPairDecode_computableInPolyTime decode)
  let decoded := Classical.choice decodedExists
  exact
    { tm := decoded.tm
      inputAlphabet := decoded.inputAlphabet
      outputAlphabet := decoded.outputAlphabet
      time := decoded.time
      outputsFun := fun input => by
        have run := decoded.outputsFun input
        have hsemantic :
            fixedPairDecode decode
                (fixedPairEncode encode (left input) ++
                  fixedPairEncode encode (right input)) =
              left input ++ right input := by
          rw [← fixedPairEncode_append]
          exact fixedPairDecode_encode encode decode hleft
            (left input ++ right input)
        simp only [Function.comp_def, id_eq] at run
        rw [hsemantic] at run
        simpa only [Function.comp_def, id_eq] using run }

end CLRS.Chapter34.Turing.PolyBuilder
