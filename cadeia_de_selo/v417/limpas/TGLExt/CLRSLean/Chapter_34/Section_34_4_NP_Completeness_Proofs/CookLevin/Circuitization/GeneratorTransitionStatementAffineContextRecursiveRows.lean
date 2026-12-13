/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionStatementAffineContextRecursiveRows.lean (sha256 c679327691be02cd44836f53ee40febe1c4606efeee8f3b8ef00f28898430422; git blob aac87c4cbf798ca56b765b74d388d395478aaca6).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionStatementAffineContextRecursiveLabels

/-!
# Recursive statement streams for every transition row

The canonical transition-row seed family supplies one dispatch start and one
public row base for each adjacent tableau pair.  Flattening the recursive
all-label statement stream over those seeds therefore covers every statement
subscript in the complete transition family.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- All generated recursive statement-controller frames, in row-major order. -/
def verifierTransitionRecursiveStatementControllerTarget
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) : List UnaryFrameSym :=
  (verifierTransitionRowSeeds W input).flatMap
    (transitionDispatchRecursiveStatementControllerFrames W.machine.tm)

/-- All corresponding semantic statement-script frames, in row-major order. -/
def verifierTransitionRecursiveStatementSemanticTarget
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) : List UnaryFrameSym :=
  (verifierTransitionRowSeeds W input).flatMap
    (transitionDispatchRecursiveStatementSemanticFrames W.machine.tm)

/-- The unrestricted recursive generator covers every label of every local
transition row. -/
theorem verifierTransitionRecursiveStatementControllerTarget_eq
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (input : List Γ) :
    verifierTransitionRecursiveStatementControllerTarget W input =
      verifierTransitionRecursiveStatementSemanticTarget W input := by
  unfold verifierTransitionRecursiveStatementControllerTarget
    verifierTransitionRecursiveStatementSemanticTarget
  apply List.flatMap_congr
  intro seed hseed
  apply verifierTransitionDispatchRecursiveStatementControllerFrames_eq
    W input seed
  exact verifierTransitionRowSeeds_height_eq W input seed hseed

end CLRS.Chapter34.Turing.CookLevin
