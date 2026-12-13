/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorFinalConstraintTransitionSource.lean (sha256 5dee42a1e96adb03c55d816ff0313ab7462f3e359e14269492135316f26d7455; git blob 9b1c4858fda03ae052452b1c8189a7118a6b3455).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorFinalConstraintTransitionOutputs
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.ExactPolynomialAffineUnaryProgression

/-!
# Raw-input source for final transition constraint wires

The transition outputs form a second exact polynomial affine progression,
starting at the completed-validity endpoint.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- First final-conjunction transition source wire. -/
def verifierTransitionOutputBasePolynomial
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) :
    Polynomial Nat :=
  verifierTransitionStartPolynomial W +
    verifierTransitionOutputOffsetPolynomial W

/-- Forward delimiter-bearing transition source blocks. -/
def verifierTransitionOutputSource
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) : List UnaryFrameSym :=
  exactPolynomialAffineUnaryProgressionFrameStream
    (verifierTransitionOutputBasePolynomial W)
    (verifierTransitionCostPolynomial W)
    (verifierHorizon W) input

/-- The affine source is exactly the semantic transition-output list. -/
theorem verifierTransitionOutputSource_eq
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionOutputSource W input =
      encodeAffineConjunctionSources
        (List.ofFn (verifierTransitions W input).outputs) := by
  unfold verifierTransitionOutputSource
    exactPolynomialAffineUnaryProgressionFrameStream
    affineUnaryProgressionFrameStream affineUnaryProgressionValues
    exactPolynomialAffineUnaryProgression
  rw [affineUnaryProgressionValuesFrom_eq_ofFn]
  simp only [verifierTransitionOutputBasePolynomial,
    Polynomial.eval_add, verifierTransitionCostPolynomial_eval]
  unfold encodeAffineConjunctionSources encodeUnaryFrame
  congr 1
  apply List.ofFn_inj.mpr
  funext step
  rw [verifierTransitions_output_eq]
  ring

/-- A fixed polynomial-time TM2 emits every transition output source from the
original verifier word. -/
noncomputable def verifierTransitionOutputSource_computableInPolyTime
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) :
    _root_.Turing.TM2ComputableInPolyTime id id
      (verifierTransitionOutputSource W) := by
  letI : Fintype Γ := W.alphabetFintype
  exact
    exactPolynomialAffineUnaryProgressionFrameStream_computableInPolyTime
      (verifierTransitionOutputBasePolynomial W)
      (verifierTransitionCostPolynomial W)
      (verifierHorizon W)

end CLRS.Chapter34.Turing.CookLevin
