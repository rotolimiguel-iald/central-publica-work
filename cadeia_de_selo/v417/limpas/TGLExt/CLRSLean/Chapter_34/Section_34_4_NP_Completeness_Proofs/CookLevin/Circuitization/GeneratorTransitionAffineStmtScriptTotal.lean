/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionAffineStmtScriptTotal.lean (sha256 699464e39218147b63bc34d0fd4ddb608e251c6cf5b37f3e9604fe4b15e1f258; git blob 4a91c9124928daae0c836eabc2a118e34219a566).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionAffineStmtScript
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Macros

/-!
# Total fixed affine statement-script compiler

The fixed-delimiter source requires a nonempty verifier-fixed column table.
This wrapper handles the only missing case with the verified bounded-loop
eraser, giving one unconditional compiler interface for every fixed symbolic
statement script, including `[]`.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- Row-major semantics of a fixed symbolic script, including the empty
script. -/
def verifierTransitionAffineStmtScriptTarget
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (script : List TransitionAffineStmtPhaseForm)
    (input : List Γ) : List UnaryFrameSym :=
  (verifierTransitionRowSeeds W input).flatMap fun seed =>
    encodeAffineStmtControllerScript (script.map fun phase =>
      phase.eval (transitionTailAffineSeed seed))

/-- The conditional fixed-delimiter source has exactly the total target when
the symbolic script is nonempty. -/
theorem verifierTransitionAffineStmtScript_eq_target
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (script : List TransitionAffineStmtPhaseForm) (hnonempty : script ≠ [])
    (input : List Γ) :
    verifierTransitionAffineStmtScript W script hnonempty input =
      verifierTransitionAffineStmtScriptTarget W script input := by
  exact verifierTransitionAffineStmtScript_eq_rows W script hnonempty input

/-- Symbol-local eraser for an empty fixed script. -/
def transitionAffineStmtScriptEraseBody (Γ : Type) :
    LoopBody Γ UnaryFrameSym where
  emit _ := []
  cost _ := 0
  emit_length_le_cost _ := le_rfl

private noncomputable def
    transitionAffineStmtScriptEmpty_computableInPolyTime
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) :
    _root_.Turing.TM2ComputableInPolyTime id id
      (fun _ : List Γ => ([] : List UnaryFrameSym)) := by
  letI : Fintype Γ := W.alphabetFintype
  let base := boundedLoop_computableInPolyTime
    (transitionAffineStmtScriptEraseBody Γ)
  exact
    { tm := base.tm
      inputAlphabet := base.inputAlphabet
      outputAlphabet := base.outputAlphabet
      time := base.time
      outputsFun := fun input => by
        have run := base.outputsFun input
        have hempty : input.flatMap
            (transitionAffineStmtScriptEraseBody Γ).emit = [] := by
          simp [transitionAffineStmtScriptEraseBody]
        rw [hempty] at run
        simpa only [id_eq, List.map_nil] using run }

/-- One fixed polynomial-time TM2 emits any fixed affine statement script,
with no nonempty side condition. -/
noncomputable def
    verifierTransitionAffineStmtScriptTarget_computableInPolyTime
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L)
    (script : List TransitionAffineStmtPhaseForm) :
    _root_.Turing.TM2ComputableInPolyTime id id
      (verifierTransitionAffineStmtScriptTarget W script) := by
  by_cases hscript : script = []
  · let base := transitionAffineStmtScriptEmpty_computableInPolyTime W
    exact
      { tm := base.tm
        inputAlphabet := base.inputAlphabet
        outputAlphabet := base.outputAlphabet
        time := base.time
        outputsFun := fun input => by
          have run := base.outputsFun input
          subst script
          have htarget :
              verifierTransitionAffineStmtScriptTarget W [] input = [] := by
            unfold verifierTransitionAffineStmtScriptTarget
            rw [List.flatMap_eq_nil_iff]
            simp [encodeAffineStmtControllerScript]
          rw [htarget]
          simpa only [id_eq, List.map_nil] using run }
  · let base := verifierTransitionAffineStmtScript_computableInPolyTime W
      script hscript
    exact
      { tm := base.tm
        inputAlphabet := base.inputAlphabet
        outputAlphabet := base.outputAlphabet
        time := base.time
        outputsFun := fun input => by
          have run := base.outputsFun input
          rw [verifierTransitionAffineStmtScript_eq_target W script hscript
            input] at run
          simpa only [id_eq] using run }

end CLRS.Chapter34.Turing.CookLevin
