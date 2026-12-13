/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorInputBoundaryInputCodeSource.lean (sha256 d21876ed95bd918e50a7b1fc5834421d1e8afe54a64163ae48d07c81a5eae14b; git blob 0907df2ee47bfdb8345279674a95a9be411c136b).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorInputBoundaryArmSeparatorPrefixSource
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.FiniteSymbolUnaryFrames

/-!
# Raw verifier-symbol source for input-boundary arms

Unlike the preceding coordinate sources, this component depends on the actual
input symbols rather than only on the input length.  The verifier's fixed
alphabet code table is compiled into finite control and emits the exact unary
cell-code block for every public input symbol.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- Natural code of one public verifier input symbol in the initial tableau
stack alphabet. -/
def verifierPublicInputCode
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) (symbol : Γ) : Nat :=
  (verifierInputCode W (some symbol)).val

/-- Exact delimiter-bearing code stream for every symbol of the raw word. -/
def verifierPublicInputCodeFrames
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) : List UnaryFrameSym :=
  encodeUnaryFrame (input.map (verifierPublicInputCode W))

/-- The generic bounded-loop symbol compiler has exactly the verifier-specific
cell-code semantics. -/
theorem verifierPublicInputCodeFrames_eq_finiteSymbolUnaryFrames
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierPublicInputCodeFrames W input =
      finiteSymbolUnaryFrames (verifierPublicInputCode W) input := by
  exact (finiteSymbolUnaryFrames_eq_encodeUnaryFrame
    (verifierPublicInputCode W) input).symm

/-- One fixed polynomial-time TM2 reads the raw verifier word and emits all
of its exact initial-tableau cell codes. -/
noncomputable def verifierPublicInputCodeFrames_computableInPolyTime
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) :
    _root_.Turing.TM2ComputableInPolyTime id id
      (verifierPublicInputCodeFrames W) := by
  letI : Fintype Γ := W.alphabetFintype
  let compiled := finiteSymbolUnaryFrames_computableInPolyTime
    (verifierPublicInputCode W)
  exact
    { tm := compiled.tm
      inputAlphabet := compiled.inputAlphabet
      outputAlphabet := compiled.outputAlphabet
      time := compiled.time
      outputsFun := fun input => by
        simpa only [id_eq,
          verifierPublicInputCodeFrames_eq_finiteSymbolUnaryFrames W input]
          using compiled.outputsFun input }

end CLRS.Chapter34.Turing.CookLevin
