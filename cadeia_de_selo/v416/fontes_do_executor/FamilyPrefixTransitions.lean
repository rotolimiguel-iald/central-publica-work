import FamilyPrefixSimulation
import FamilyPrefixScores

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-! Exact transition normal forms at the three prefix control states.
The clean-door lists are not assumed to be empty or complete: they remain
the actual implementation's filters in these equations. -/
namespace TGLExt.BootstrapFamilyPrefixTransitions

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep
open TGLExt.OSinalDeRetorno TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.AparedeDoPassoIngenuo TGLExt.OPassoFiel
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixDescent
open TGLExt.BootstrapFamilyPrefixScores TGLExt.BootstrapFamilyPrefixBookStates
open TGLExt.BootstrapFamilyContext
open TGLExt.BootstrapCanonicalDescentShift TGLExt.BootstrapChoiceShift

variable {m : ℕ}

def configAt (S : Espectro2 m) (stack : List (Espectro2 m))
    (book : List (Espectro2 m × Literal m)) : Config m :=
  ⟨S, ressurreicaoConstrutiva S, stack, book⟩

def actAt (G : CNF m) (S : Espectro2 m) (stack : List (Espectro2 m))
    (book : List (Espectro2 m × Literal m)) (C : Clausula m) : ReadStep m :=
  match limpasNoveisDe G book S C with
  | [] => match stack with
    | [] => .inr false
    | Q :: rest => .inl (configAt Q rest book)
  | novas => match oMelhorDe G S novas with
    | some l => .inl (configAt (S ++ [literalEquation l]) (S :: stack) ((S,l) :: book))
    | none => .inr false

theorem zero_cost_positive (hm : 4 ≤ m) (F : CNF m) :
    custoCNF (prefixCNF hm ++ F) (fun _ => false) ≠ 0 := by
  rw [custoCNF_append]
  simp [custoCNF, prefixCNF, satisfeita, Literal.vale, lowLiteral]

theorem readStep_zero_normal_form (hm : 4 ≤ m) (F : CNF m)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m)) :
    readStep (prefixCNF hm ++ F) (configAt [] stack book) =
      actAt (prefixCNF hm ++ F) [] stack book
        [lowLiteral hm 0 true, lowLiteral hm 1 true] := by
  have hd := canonical_empty_descent_point hm F
  change (descerGenerico passoFiel (prefixCNF hm ++ F) []
    (prefixCNF hm ++ F).length ([], fun _ => false)).2 = _ at hd
  have hz : ressurreicaoConstrutiva ([] : Espectro2 m) = (fun _ => false) := by
    funext i
    simp [ressurreicaoConstrutiva, oEscalonado, pontoConstruido]
  unfold readStep
  simp only [configAt, hz]
  rw [hd, if_neg (zero_cost_positive hm F), first_at_zero]
  cases hnova : limpasNoveisDe (prefixCNF hm ++ F) book [] [lowLiteral hm 0 true, lowLiteral hm 1 true] with
  | nil =>
      simp only [actAt, hnova]
      cases stack <;> rfl
  | cons l ls =>
      simp only [actAt, hnova]
      cases hb : oMelhorDe (prefixCNF hm ++ F) [] (l :: ls) <;> rfl

theorem readStep_a_normal_form (hm : 4 ≤ m) (F : CNF m)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m)) :
    readStep (prefixCNF hm ++ F) (configAt (singleSpectrum hm 0) stack book) =
      actAt (prefixCNF hm ++ F) (singleSpectrum hm 0) stack book
        [lowLiteral hm 0 false, lowLiteral hm 2 true] := by
  have hn : custoCNF (prefixCNF hm ++ F) (singlePoint hm 0) ≠ 0 := by
    rw [custoCNF_append, prefix_score_a]; omega
  unfold readStep
  simp only [configAt, resurrection_single, descent_at_a_fixed]
  rw [if_neg hn, first_at_a]
  cases hnova : limpasNoveisDe (prefixCNF hm ++ F) book (singleSpectrum hm 0) [lowLiteral hm 0 false, lowLiteral hm 2 true] with
  | nil =>
      simp only [actAt, hnova]
      cases stack <;> rfl
  | cons l ls =>
      simp only [actAt, hnova]
      cases hb : oMelhorDe (prefixCNF hm ++ F) (singleSpectrum hm 0) (l :: ls) <;> rfl

theorem readStep_b_normal_form (hm : 4 ≤ m) (F : CNF m)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m)) :
    readStep (prefixCNF hm ++ F) (configAt (singleSpectrum hm 1) stack book) =
      actAt (prefixCNF hm ++ F) (singleSpectrum hm 1) stack book
        [lowLiteral hm 1 false, lowLiteral hm 3 true] := by
  have hn : custoCNF (prefixCNF hm ++ F) (singlePoint hm 1) ≠ 0 := by
    rw [custoCNF_append, prefix_score_b]; omega
  unfold readStep
  simp only [configAt, resurrection_single, descent_at_b_fixed]
  rw [if_neg hn, first_at_b]
  cases hnova : limpasNoveisDe (prefixCNF hm ++ F) book (singleSpectrum hm 1) [lowLiteral hm 1 false, lowLiteral hm 3 true] with
  | nil =>
      simp only [actAt, hnova]
      cases stack <;> rfl
  | cons l ls =>
      simp only [actAt, hnova]
      cases hb : oMelhorDe (prefixCNF hm ++ F) (singleSpectrum hm 1) (l :: ls) <;> rfl

end TGLExt.BootstrapFamilyPrefixTransitions

#print axioms TGLExt.BootstrapFamilyPrefixTransitions.readStep_zero_normal_form
#print axioms TGLExt.BootstrapFamilyPrefixTransitions.readStep_a_normal_form
#print axioms TGLExt.BootstrapFamilyPrefixTransitions.readStep_b_normal_form
