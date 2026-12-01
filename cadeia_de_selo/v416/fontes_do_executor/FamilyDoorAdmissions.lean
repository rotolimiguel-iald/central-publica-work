import FamilyPrefixDoorDetector
import FamilyPrefixDescent

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-! Exact clean-door lists of the low prefix. The suffix is assumed to be
propagation-stationary and non-condemning at its empty spectrum. These local
admission lemmas do not assert a complete execution or a time bound. -/
namespace TGLExt.BootstrapFamilyDoorAdmissions

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental
open TGLExt.APodaFechaOContorno TGLExt.BootstrapFamilyShift
open TGLExt.BootstrapVariableRenaming TGLExt.BootstrapSolverShift
open TGLExt.BootstrapLowPrefixShift TGLExt.BootstrapFieldShift
open TGLExt.BootstrapDetectorShift TGLExt.BootstrapFieldStationarity
open TGLExt.BootstrapFamilyInitialField TGLExt.BootstrapFamilyPrefixStates
open TGLExt.BootstrapFamilyContext
open TGLExt.BootstrapFamilyPrefixInvariants TGLExt.BootstrapFamilyPrefixField
open TGLExt.BootstrapFamilyPrefixDoorDetector TGLExt.BootstrapFamilyPrefixDescent

variable {n m : ℕ}

theorem full_AC_field_stopped (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) :
    passoDePropagacaoEm (prefixAC hm)
      (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) = none := by
  simpa [liftSpectrum, hφ] using
    passoDePropagacaoEm_prefix_rename h (prefixCNF hm) (prefixAC hm) []
      (prefixAC_low hm) (prefixAC_field_none_over_lift h hm []) φ

theorem full_BD_field_stopped (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) :
    passoDePropagacaoEm (prefixBD hm)
      (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) = none := by
  simpa [liftSpectrum, hφ] using
    passoDePropagacaoEm_prefix_rename h (prefixCNF hm) (prefixBD hm) []
      (prefixBD_low hm) (prefixBD_field_none_over_lift h hm []) φ

theorem full_AC_safe (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hsafe : campoCondena φ [] = false) :
    campoCondena (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (prefixAC hm) = false := by
  simpa [liftSpectrum, hsafe] using
    campoCondena_prefix_rename h (prefixCNF hm) φ (prefixAC hm) []
      (prefixAC_low hm) (prefixAC_safe_over_lift h hm [])

theorem full_BD_safe (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hsafe : campoCondena φ [] = false) :
    campoCondena (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (prefixBD hm) = false := by
  simpa [liftSpectrum, hsafe] using
    campoCondena_prefix_rename h (prefixCNF hm) φ (prefixBD hm) []
      (prefixBD_low hm) (prefixBD_safe_over_lift h hm [])

theorem closure_A (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) :
    fechoDoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (m + 2)
      (spectrumA hm) = prefixAC hm := by
  rw [show m + 2 = (m + 1) + 1 by omega, fechoDoCampo,
    full_at_A_propagates_C h hm φ]
  change fechoDoCampo _ (m + 1) (prefixAC hm) = prefixAC hm
  exact fecho_of_stopped _ _ (full_AC_field_stopped h hm φ hφ) _

theorem closure_B (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) :
    fechoDoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (m + 2)
      (spectrumB hm) = prefixBD hm := by
  rw [show m + 2 = (m + 1) + 1 by omega, fechoDoCampo,
    full_at_B_propagates_D h hm φ]
  change fechoDoCampo _ (m + 1) (prefixBD hm) = prefixBD hm
  exact fecho_of_stopped _ _ (full_BD_field_stopped h hm φ hφ) _

theorem door_A_not_condemned (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    condenadaNoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) [] (doorA hm) = false := by
  change campoCondena _ (fechoDoCampo _ (m + 2) (spectrumA hm)) = false
  rw [closure_A h hm φ hφ]
  exact full_AC_safe h hm φ hsafe

theorem door_B_not_condemned (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    condenadaNoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) [] (doorB hm) = false := by
  change campoCondena _ (fechoDoCampo _ (m + 2) (spectrumB hm)) = false
  rw [closure_B h hm φ hφ]
  exact full_BD_safe h hm φ hsafe

theorem door_C_not_condemned (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    condenadaNoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (spectrumA hm) (doorC hm) = false := by
  change campoCondena _ (fechoDoCampo _ (m + 2) (prefixAC hm)) = false
  rw [fecho_of_stopped _ _ (full_AC_field_stopped h hm φ hφ)]
  exact full_AC_safe h hm φ hsafe

theorem door_D_not_condemned (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    condenadaNoCampo (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (spectrumB hm) (doorD hm) = false := by
  change campoCondena _ (fechoDoCampo _ (m + 2) (prefixBD hm)) = false
  rw [fecho_of_stopped _ _ (full_BD_field_stopped h hm φ hφ)]
  exact full_BD_safe h hm φ hsafe

theorem return_nil (l : Literal m) : retornoUtil [] l = true := by
  simp [retornoUtil, oEscalonado, reduzirNova, bitPivo_literal]

theorem return_single_other (a b : Literal m) (hne : a.var ≠ b.var) :
    retornoUtil [literalEquation a] b = true := by
  unfold retornoUtil
  simp only [oEscalonado, List.foldl_cons, List.foldl_nil]
  rw [inserir_literal_nil, reduzir_literal_singleton a b hne]
  simp [literalEquation, bitPivo_literal]

theorem return_single_same_negative (hm : 4 ≤ m) (i : Fin 4) :
    retornoUtil (singleSpectrum hm i) (lowLiteral hm i false) = false := by
  simp [retornoUtil, singleSpectrum, oEscalonado, inserirEscalonado,
    reduzirNova, literalEquation, bitPivo_literal, lowLiteral, mascaraDeLiteral]
  simp [bitPivo, mascaraDeLiteral, xorPonto]

theorem clean_doors_zero (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    limpasDe (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) []
      [doorA hm, doorB hm] = [doorA hm, doorB hm] := by
  simp [limpasDe, return_nil, door_A_not_condemned h hm φ hφ hsafe,
    door_B_not_condemned h hm φ hφ hsafe]

theorem clean_doors_A (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    limpasDe (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (spectrumA hm)
      [lowLiteral hm 0 false, doorC hm] = [doorC hm] := by
  have hr : retornoUtil (spectrumA hm) (lowLiteral hm 0 false) = false :=
    return_single_same_negative hm 0
  have hc : retornoUtil (spectrumA hm) (doorC hm) = true := by
    change retornoUtil [literalEquation (doorA hm)] (doorC hm) = true
    apply return_single_other (doorA hm) (doorC hm)
    simp [doorA, doorC, lowLiteral, lowIndex]
  simp [limpasDe, hr, hc, door_C_not_condemned h hm φ hφ hsafe]

theorem clean_doors_B (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false) :
    limpasDe (prefixCNF hm ++ renameCNF (shiftFin4 h) φ) (spectrumB hm)
      [lowLiteral hm 1 false, doorD hm] = [doorD hm] := by
  have hr : retornoUtil (spectrumB hm) (lowLiteral hm 1 false) = false :=
    return_single_same_negative hm 1
  have hd : retornoUtil (spectrumB hm) (doorD hm) = true := by
    change retornoUtil [literalEquation (doorB hm)] (doorD hm) = true
    apply return_single_other (doorB hm) (doorD hm)
    simp [doorB, doorD, lowLiteral, lowIndex]
  simp [limpasDe, hr, hd, door_D_not_condemned h hm φ hφ hsafe]

end TGLExt.BootstrapFamilyDoorAdmissions

#print axioms TGLExt.BootstrapFamilyDoorAdmissions.closure_A
#print axioms TGLExt.BootstrapFamilyDoorAdmissions.closure_B
#print axioms TGLExt.BootstrapFamilyDoorAdmissions.clean_doors_zero
#print axioms TGLExt.BootstrapFamilyDoorAdmissions.clean_doors_A
#print axioms TGLExt.BootstrapFamilyDoorAdmissions.clean_doors_B
