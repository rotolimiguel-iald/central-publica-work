import FamilyPrefixTransitions
import FamilyDoorAdmissions

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-! Seven concrete prefix control moves around two embedded suffix runs.
The suffix's empty field must be stopped and non-condemning. No suffix
running-time hypothesis is introduced by these local equations. -/
namespace TGLExt.BootstrapFamilyPrefixControl

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep
open TGLExt.OSinalDeRetorno TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapBookShift TGLExt.BootstrapFamilyContext
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixDescent
open TGLExt.BootstrapFamilyPrefixScores TGLExt.BootstrapFamilyPrefixBookStates
open TGLExt.BootstrapFamilyPrefixTransitions TGLExt.BootstrapFamilyPrefixDoorDetector
open TGLExt.BootstrapFamilyDoorAdmissions

variable {n m : ℕ}

def afterAC (h : n + 4 ≤ m) (hm : 4 ≤ m) (B : List (Espectro2 n × Literal n)) :=
  liftBook h (prefixAC hm) B ++ firstLowBook hm

def afterBD (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B C : List (Espectro2 n × Literal n)) :=
  liftBook h (prefixBD hm) C ++ (secondLowBook hm ++ afterAC h hm B)

variable (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false)

local notation "G" => prefixCNF hm ++ renameCNF (shiftFin4 h) φ

include hφ hsafe

theorem enter_a :
    readStep G (configAt [] [] []) =
      .inl (configAt (singleSpectrum hm 0) [[]] [([], lowLiteral hm 0 true)]) := by
  have hc : limpasDe G [] [lowLiteral hm 0 true, lowLiteral hm 1 true] =
      [lowLiteral hm 0 true, lowLiteral hm 1 true] := by
    simpa [doorA, doorB] using clean_doors_zero h hm φ hφ hsafe
  have hn : limpasNoveisDe G [] [] [lowLiteral hm 0 true, lowLiteral hm 1 true] =
      [lowLiteral hm 0 true, lowLiteral hm 1 true] := by
    simp [limpasNoveisDe, hc, tentadaNoPonto]
  rw [readStep_zero_normal_form, actAt, hn]
  dsimp only
  rw [first_door_tie_chooses_a]
  rfl

theorem enter_c :
    readStep G (configAt (singleSpectrum hm 0) [[]] [([], lowLiteral hm 0 true)]) =
      .inl (configAt (prefixAC hm) [singleSpectrum hm 0, []] (firstLowBook hm)) := by
  have hc : limpasDe G (singleSpectrum hm 0)
      [lowLiteral hm 0 false, lowLiteral hm 2 true] = [lowLiteral hm 2 true] := by
    simpa [doorA, doorC, spectrumA, singleSpectrum] using clean_doors_A h hm φ hφ hsafe
  have hn : limpasNoveisDe G [([], lowLiteral hm 0 true)] (singleSpectrum hm 0)
      [lowLiteral hm 0 false, lowLiteral hm 2 true] = [lowLiteral hm 2 true] := by
    simp [limpasNoveisDe, hc, tentadaNoPonto]
  rw [readStep_a_normal_form, actAt, hn]
  simp only [oMelhorDe, List.foldl_cons, List.foldl_nil]
  rfl

theorem return_a (B : List (Espectro2 n × Literal n)) :
    readStep G (configAt (singleSpectrum hm 0) [[]] (afterAC h hm B)) =
      .inl (configAt [] [] (afterAC h hm B)) := by
  have hc : limpasDe G (singleSpectrum hm 0)
      [lowLiteral hm 0 false, lowLiteral hm 2 true] = [lowLiteral hm 2 true] := by
    simpa [doorA, doorC, spectrumA, singleSpectrum] using clean_doors_A h hm φ hφ hsafe
  have hn : limpasNoveisDe G (afterAC h hm B) (singleSpectrum hm 0)
      [lowLiteral hm 0 false, lowLiteral hm 2 true] = [] := by
    simp [limpasNoveisDe, hc, afterAC, after_ac_query_low, first_book_marks_c]
  rw [readStep_a_normal_form, actAt, hn]

theorem enter_b (B : List (Espectro2 n × Literal n)) :
    readStep G (configAt [] [] (afterAC h hm B)) =
      .inl (configAt (singleSpectrum hm 1) [[]]
        (([], lowLiteral hm 1 true) :: afterAC h hm B)) := by
  have hc : limpasDe G [] [lowLiteral hm 0 true, lowLiteral hm 1 true] =
      [lowLiteral hm 0 true, lowLiteral hm 1 true] := by
    simpa [doorA, doorB] using clean_doors_zero h hm φ hφ hsafe
  have hn : limpasNoveisDe G (afterAC h hm B) []
      [lowLiteral hm 0 true, lowLiteral hm 1 true] = [lowLiteral hm 1 true] := by
    simp [limpasNoveisDe, hc, afterAC, after_ac_query_low,
      first_book_marks_a, first_book_does_not_mark_b]
  rw [readStep_zero_normal_form, actAt, hn]
  simp only [oMelhorDe, List.foldl_cons, List.foldl_nil]
  rfl

theorem enter_d (B : List (Espectro2 n × Literal n)) :
    readStep G (configAt (singleSpectrum hm 1) [[]]
        (([], lowLiteral hm 1 true) :: afterAC h hm B)) =
      .inl (configAt (prefixBD hm) [singleSpectrum hm 1, []]
        (secondLowBook hm ++ afterAC h hm B)) := by
  have hc : limpasDe G (singleSpectrum hm 1)
      [lowLiteral hm 1 false, lowLiteral hm 3 true] = [lowLiteral hm 3 true] := by
    simpa [doorB, doorD, spectrumB, singleSpectrum] using clean_doors_B h hm φ hφ hsafe
  have hq : tentadaNoPonto (([], lowLiteral hm 1 true) :: afterAC h hm B)
      (singleSpectrum hm 1) (lowLiteral hm 3 true) = false := by
    change ((_ && mesmaLiteral _ _) || tentadaNoPonto (afterAC h hm B) _ _) = false
    simp [afterAC, after_ac_query_low, first_book_does_not_mark_d]
  have hn : limpasNoveisDe G (([], lowLiteral hm 1 true) :: afterAC h hm B)
      (singleSpectrum hm 1) [lowLiteral hm 1 false, lowLiteral hm 3 true] =
      [lowLiteral hm 3 true] := by
    simp [limpasNoveisDe, hc, hq]
  rw [readStep_b_normal_form, actAt, hn]
  simp only [oMelhorDe, List.foldl_cons, List.foldl_nil]
  rfl

theorem return_b (B C : List (Espectro2 n × Literal n)) :
    readStep G (configAt (singleSpectrum hm 1) [[]] (afterBD h hm B C)) =
      .inl (configAt [] [] (afterBD h hm B C)) := by
  have hc : limpasDe G (singleSpectrum hm 1)
      [lowLiteral hm 1 false, lowLiteral hm 3 true] = [lowLiteral hm 3 true] := by
    simpa [doorB, doorD, spectrumB, singleSpectrum] using clean_doors_B h hm φ hφ hsafe
  have hq : tentadaNoPonto (afterBD h hm B C) (singleSpectrum hm 1)
      (lowLiteral hm 3 true) = true := by
    simp only [afterBD, afterAC, ← List.append_assoc]
    rw [after_bd_query_low, second_book_marks_d]
    rfl
  rw [readStep_b_normal_form]
  simp [actAt, limpasNoveisDe, hc, hq]

theorem final_negative (B C : List (Espectro2 n × Literal n)) :
    readStep G (configAt [] [] (afterBD h hm B C)) = .inr false := by
  have hc : limpasDe G [] [lowLiteral hm 0 true, lowLiteral hm 1 true] =
      [lowLiteral hm 0 true, lowLiteral hm 1 true] := by
    simpa [doorA, doorB] using clean_doors_zero h hm φ hφ hsafe
  have hqa : tentadaNoPonto (afterBD h hm B C) [] (lowLiteral hm 0 true) = true := by
    simp only [afterBD, afterAC, ← List.append_assoc]
    rw [after_bd_query_low, first_book_marks_a]
    simp
  have hqb : tentadaNoPonto (afterBD h hm B C) [] (lowLiteral hm 1 true) = true := by
    simp only [afterBD, afterAC, ← List.append_assoc]
    rw [after_bd_query_low, second_book_marks_b]
    rfl
  rw [readStep_zero_normal_form]
  simp [actAt, limpasNoveisDe, hc, hqa, hqb]

end TGLExt.BootstrapFamilyPrefixControl

#print axioms TGLExt.BootstrapFamilyPrefixControl.enter_a
#print axioms TGLExt.BootstrapFamilyPrefixControl.enter_c
#print axioms TGLExt.BootstrapFamilyPrefixControl.return_a
#print axioms TGLExt.BootstrapFamilyPrefixControl.enter_b
#print axioms TGLExt.BootstrapFamilyPrefixControl.enter_d
#print axioms TGLExt.BootstrapFamilyPrefixControl.return_b
#print axioms TGLExt.BootstrapFamilyPrefixControl.final_negative
