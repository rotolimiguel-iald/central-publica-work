import FamilyPrefixCNFBridge
import FamilyPrefixField
import BootstrapDetectorShift

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
Concrete propagation at the first two low-coordinate doors, and uniform
prefix field-inertness/non-condemnation for the AC/BD contexts. Binary CNFs
are also shown non-condemning at their empty spectrum. Full door admission
and the family recurrence are not established by these local calculations.
-/

namespace TGLExt.BootstrapFamilyPrefixDoorDetector

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.AMorteEARessurreicao TGLExt.OSinalDeRetorno
open TGLExt.OSolverGF2 TGLExt.BootstrapSolverShift
open TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental
open TGLExt.APodaFechaOContorno
open TGLExt.BootstrapFamilyProbe TGLExt.BootstrapFamilyShift
open TGLExt.BootstrapFamilyCNFShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyInitialField
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixInvariants
open TGLExt.BootstrapFamilyPrefixField TGLExt.BootstrapFamilyPrefixCNFBridge
open TGLExt.BootstrapLowPrefixShift TGLExt.BootstrapLowLiteralShift
open TGLExt.BootstrapFieldShift TGLExt.BootstrapDetectorShift

variable {n m : ℕ}

def doorA (hm : 4 ≤ m) : Literal m := lowLiteral hm 0 true
def doorB (hm : 4 ≤ m) : Literal m := lowLiteral hm 1 true
def doorC (hm : 4 ≤ m) : Literal m := lowLiteral hm 2 true
def doorD (hm : 4 ≤ m) : Literal m := lowLiteral hm 3 true

def spectrumA (hm : 4 ≤ m) : Espectro2 m := [literalEquation (doorA hm)]
def spectrumB (hm : 4 ≤ m) : Espectro2 m := [literalEquation (doorB hm)]

theorem singleton_low (hm : 4 ≤ m) (i : Fin 4) (p : Bool) :
    lowSpectrum [literalEquation (lowLiteral hm i p)] := by
  intro e he
  have heq := List.mem_singleton.mp he
  subst e
  exact lowLiteral_support hm i p

theorem spectrumA_low (hm : 4 ≤ m) : lowSpectrum (spectrumA hm) := by
  simpa [spectrumA, doorA] using singleton_low hm (0 : Fin 4) true

theorem spectrumB_low (hm : 4 ≤ m) : lowSpectrum (spectrumB hm) := by
  simpa [spectrumB, doorB] using singleton_low hm (1 : Fin 4) true

theorem prefix_at_A_propagates_C (hm : 4 ≤ m) :
    passoDePropagacaoEm (spectrumA hm) (prefixCNF hm) = some (doorC hm) := by
  simp [spectrumA, doorA, doorB, doorC, prefixCNF, passoDePropagacaoEm,
    passoDePropagacao, literalImplicada, literalProibida, reducaoLiteral,
    oEscalonado, inserirEscalonado, reduzirNova, literalEquation, bitPivo_literal,
    mascaraDeLiteral, valorDeLiteral, lowLiteral, lowIndex,
    List.filter_cons, TGLExt.AInvarianciaDaLeitura.xorPonto_self]
  simp [mascaraDeLiteral, xorPonto, bitPivo]

theorem prefix_at_B_propagates_D (hm : 4 ≤ m) :
    passoDePropagacaoEm (spectrumB hm) (prefixCNF hm) = some (doorD hm) := by
  simp [spectrumB, doorA, doorB, doorD, prefixCNF, passoDePropagacaoEm,
    passoDePropagacao, literalImplicada, literalProibida, reducaoLiteral,
    oEscalonado, inserirEscalonado, reduzirNova, literalEquation, bitPivo_literal,
    mascaraDeLiteral, valorDeLiteral, lowLiteral, lowIndex,
    List.filter_cons, TGLExt.AInvarianciaDaLeitura.xorPonto_self]
  simp [mascaraDeLiteral, xorPonto, bitPivo]

theorem passoDePropagacaoEm_append_of_some {k : ℕ}
    (Q : Espectro2 k) (G H : CNF k) (l : Literal k)
    (hG : passoDePropagacaoEm Q G = some l) :
    passoDePropagacaoEm Q (G ++ H) = some l := by
  induction G with
  | nil => simp [passoDePropagacaoEm] at hG
  | cons C G ih =>
      simp only [List.cons_append, passoDePropagacaoEm] at hG ⊢
      cases hC : passoDePropagacao Q C with
      | none =>
          simpa only [hC] using ih (by simpa only [hC] using hG)
      | some z => simpa [hC] using hG

theorem campoCondena_lowCNF_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (G : CNF m) (hG : lowCNF G) :
    campoCondena G (P ++ liftSpectrum h S) = campoCondena G P := by
  unfold campoCondena
  induction G with
  | nil => rfl
  | cons C G ih =>
      have hC : lowClause C := hG C List.mem_cons_self
      have htail : lowCNF G := by
        intro D hD
        exact hG D (List.mem_cons_of_mem C hD)
      simp only [List.any_cons]
      congr 1
      · unfold clausulaCondenada
        induction C with
        | nil => rfl
        | cons l C ihC =>
            have hl : l.var.val < 4 := hC l List.mem_cons_self
            have hCtail : lowClause C := by
              intro z hz
              exact hC z (List.mem_cons_of_mem l hz)
            simp only [List.all_cons]
            rw [literalProibida_lowPrefix_lift h P S hP l hl]
            have hCG : lowCNF (C :: G) := by
              intro D hD
              rcases List.mem_cons.mp hD with rfl | hD
              · exact hCtail
              · exact htail D hD
            rw [ihC hCG hCtail]
      · exact ih htail

theorem campoCondena_nil_of_binary (phi : CNF n)
    (hbinary : ∀ C ∈ phi, C.length = 2) :
    campoCondena phi [] = false := by
  induction phi with
  | nil => rfl
  | cons C phi ih =>
      have hC := hbinary C List.mem_cons_self
      have htail : ∀ D ∈ phi, D.length = 2 := by
        intro D hD
        exact hbinary D (List.mem_cons_of_mem C hD)
      cases C with
      | nil => simp at hC
      | cons l C =>
          cases C with
          | nil => simp at hC
          | cons r C =>
              have hc : C = [] := by simpa using hC
              subst C
              change (clausulaCondenada [] [l,r] || campoCondena phi []) = false
              rw [ih htail]
              simp [clausulaCondenada, literalProibida_nil]

theorem prefixAC_field_none_over_lift (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (S : Espectro2 n) :
    passoDePropagacaoEm (prefixAC hm ++ liftSpectrum h S) (prefixCNF hm) = none :=
  passoDePropagacaoEm_lowPrefix_lift_none h (prefixAC hm) S
    (prefixAC_low hm) (prefixCNF hm) (prefixCNF_low hm)
    (prefixAC_field_stopped hm)

theorem prefixBD_field_none_over_lift (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (S : Espectro2 n) :
    passoDePropagacaoEm (prefixBD hm ++ liftSpectrum h S) (prefixCNF hm) = none :=
  passoDePropagacaoEm_lowPrefix_lift_none h (prefixBD hm) S
    (prefixBD_low hm) (prefixCNF hm) (prefixCNF_low hm)
    (prefixBD_field_stopped hm)

theorem prefixAC_safe_over_lift (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (S : Espectro2 n) :
    campoCondena (prefixCNF hm) (prefixAC hm ++ liftSpectrum h S) = false := by
  rw [campoCondena_lowCNF_lift h (prefixAC hm) S (prefixAC_low hm)
    (prefixCNF hm) (prefixCNF_low hm)]
  exact prefixAC_not_condemned hm

theorem prefixBD_safe_over_lift (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (S : Espectro2 n) :
    campoCondena (prefixCNF hm) (prefixBD hm ++ liftSpectrum h S) = false := by
  rw [campoCondena_lowCNF_lift h (prefixBD hm) S (prefixBD_low hm)
    (prefixCNF hm) (prefixCNF_low hm)]
  exact prefixBD_not_condemned hm

theorem full_at_A_propagates_C (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (phi : CNF n) :
    passoDePropagacaoEm (spectrumA hm)
        (prefixCNF hm ++ renameCNF (shiftFin4 h) phi) = some (doorC hm) := by
  apply passoDePropagacaoEm_append_of_some
  exact prefix_at_A_propagates_C hm

theorem full_at_B_propagates_D (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (phi : CNF n) :
    passoDePropagacaoEm (spectrumB hm)
        (prefixCNF hm ++ renameCNF (shiftFin4 h) phi) = some (doorD hm) := by
  apply passoDePropagacaoEm_append_of_some
  exact prefix_at_B_propagates_D hm

end TGLExt.BootstrapFamilyPrefixDoorDetector

#print axioms TGLExt.BootstrapFamilyPrefixDoorDetector.prefix_at_A_propagates_C
#print axioms TGLExt.BootstrapFamilyPrefixDoorDetector.prefix_at_B_propagates_D
#print axioms TGLExt.BootstrapFamilyPrefixDoorDetector.prefixAC_field_none_over_lift
#print axioms TGLExt.BootstrapFamilyPrefixDoorDetector.prefixBD_field_none_over_lift
#print axioms TGLExt.BootstrapFamilyPrefixDoorDetector.prefixAC_safe_over_lift
#print axioms TGLExt.BootstrapFamilyPrefixDoorDetector.prefixBD_safe_over_lift
#print axioms TGLExt.BootstrapFamilyPrefixDoorDetector.campoCondena_nil_of_binary
