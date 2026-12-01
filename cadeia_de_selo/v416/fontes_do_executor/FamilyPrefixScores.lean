import FamilyPrefixDescent
import BootstrapChoiceShift

set_option autoImplicit false

/-! Exact clause scores and first-candidate tie choice at the first prefix door.
These scores are not running times. Detector admission is a separate obligation. -/
namespace TGLExt.BootstrapFamilyPrefixScores

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OSolverGF2 TGLExt.OSinalDeRetorno TGLExt.ATensaoMinima
open TGLExt.APodaFechaOContorno
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyPrefixStates
open TGLExt.BootstrapFamilyPrefixInvariants TGLExt.BootstrapFamilyPrefixDescent
open TGLExt.BootstrapChoiceShift

variable {n m : ℕ}

theorem shift_ne_low (h : n + 4 ≤ m) (hm : 4 ≤ m) (i : Fin n) (j : Fin 4) :
    shiftFin4 h i ≠ lowIndex hm j := by
  intro heq
  have hv := congrArg (fun z : Fin m => z.val) heq
  dsimp [shiftFin4, lowIndex] at hv
  have hj := j.isLt
  omega

theorem singlePoint_shift_zero (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (j : Fin 4) (i : Fin n) : singlePoint hm j (shiftFin4 h i) = false := by
  simp [singlePoint, shift_ne_low h hm i j]

theorem prefix_score_a (hm : 4 ≤ m) :
    custoCNF (prefixCNF hm) (singlePoint hm 0) = 1 := by
  simp [custoCNF, prefixCNF, satisfeita, Literal.vale, lowLiteral, singlePoint]

theorem prefix_score_b (hm : 4 ≤ m) :
    custoCNF (prefixCNF hm) (singlePoint hm 1) = 1 := by
  simp [custoCNF, prefixCNF, satisfeita, Literal.vale, lowLiteral, singlePoint]

theorem return_score_a (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n) :
    custoDoRetorno (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) []
      (lowLiteral hm 0 true) = 1 + custoCNF φ (fun _ => false) := by
  unfold custoDoRetorno
  change custoCNF _ (ressurreicaoConstrutiva (singleSpectrum hm 0)) = _
  rw [resurrection_single, custoCNF_append, prefix_score_a,
    custoCNF_rename _ φ (fun _ => false) _ (singlePoint_shift_zero h hm 0)]

theorem return_score_b (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n) :
    custoDoRetorno (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) []
      (lowLiteral hm 1 true) = 1 + custoCNF φ (fun _ => false) := by
  unfold custoDoRetorno
  change custoCNF _ (ressurreicaoConstrutiva (singleSpectrum hm 1)) = _
  rw [resurrection_single, custoCNF_append, prefix_score_b,
    custoCNF_rename _ φ (fun _ => false) _ (singlePoint_shift_zero h hm 1)]

theorem first_door_tie_chooses_a (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n) :
    oMelhorDe (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) []
      [lowLiteral hm 0 true, lowLiteral hm 1 true] = some (lowLiteral hm 0 true) := by
  simp [oMelhorDe, return_score_a h hm φ, return_score_b h hm φ]

end TGLExt.BootstrapFamilyPrefixScores

#print axioms TGLExt.BootstrapFamilyPrefixScores.return_score_a
#print axioms TGLExt.BootstrapFamilyPrefixScores.return_score_b
#print axioms TGLExt.BootstrapFamilyPrefixScores.first_door_tie_chooses_a
