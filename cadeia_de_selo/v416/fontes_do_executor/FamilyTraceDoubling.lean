import FamilyPrefixControl
import FamilyBDReturn
import BootstrapTraceConcat

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-! Composition of two actual suffix traces through the concrete seven
prefix control moves. The inner live trace and its final negative read are
explicit premises, to be discharged by induction for the concrete family. -/
namespace TGLExt.BootstrapFamilyTraceDoubling

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep
open TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapSolverShift TGLExt.BootstrapBookShift
open TGLExt.BootstrapReadStepShift TGLExt.BootstrapReadStepOuterShift TGLExt.BootstrapTraceToReturn
open TGLExt.BootstrapTraceConcat TGLExt.BootstrapFamilyPrefixControl
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixDescent
open TGLExt.BootstrapFamilyPrefixBookStates TGLExt.BootstrapFamilyPrefixTransitions
open TGLExt.BootstrapFamilyPrefixSimulation TGLExt.BootstrapFamilyBDReturn

variable {n m : ℕ}

theorem duplicate_suffix_trace (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (hφ : passoDePropagacaoEm [] φ = none) (hsafe : campoCondena φ [] = false)
    (k : ℕ) (B : List (Espectro2 n × Literal n))
    (hk : readRun φ (configAt [] [] []) k = .inl (configAt [] [] B))
    (hf : readStep φ (configAt [] [] B) = .inr false) :
    readRun (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
        (configAt [] [] []) (2 * k + 8) =
      .inl (configAt [] [] (afterBD h hm B B)) ∧
    readStep (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
        (configAt [] [] (afterBD h hm B B)) = .inr false := by
  let G := prefixCNF hm ++ renameCNF (shiftFin4 h) φ
  have hentryAC : readRun G (configAt [] [] []) 2 =
      .inl (configAt (prefixAC hm) [singleSpectrum hm 0, []] (firstLowBook hm)) := by
    rw [readRun_first_step, enter_a h hm φ hφ hsafe]
    exact enter_c h hm φ hφ hsafe
  have hrunAC : readRun G
      (configAt (prefixAC hm) [singleSpectrum hm 0, []] (firstLowBook hm)) (k+1) =
      .inl (configAt (singleSpectrum hm 0) [[]] (afterAC h hm B)) := by
    simpa [liftConfigOuter, liftConfigOuterAt, configAt, liftSpectrum,
      liftStack, liftBook, afterAC] using
      ac_inner_negative_returns h hm φ (singleSpectrum hm 0) [[]]
        (firstLowBook hm) (firstLowBook_low hm) k (configAt [] [] [])
        (configAt [] [] B) rfl hk hf
  have hpopA : readRun G
      (configAt (singleSpectrum hm 0) [[]] (afterAC h hm B)) 1 =
      .inl (configAt [] [] (afterAC h hm B)) :=
    return_a h hm φ hφ hsafe B
  have hentryBD : readRun G (configAt [] [] (afterAC h hm B)) 2 =
      .inl (configAt (prefixBD hm) [singleSpectrum hm 1, []]
        (secondLowBook hm ++ afterAC h hm B)) := by
    rw [readRun_first_step, enter_b h hm φ hφ hsafe B]
    exact enter_d h hm φ hφ hsafe B
  have hrunBD : readRun G
      (configAt (prefixBD hm) [singleSpectrum hm 1, []]
        (secondLowBook hm ++ afterAC h hm B)) (k+1) =
      .inl (configAt (singleSpectrum hm 1) [[]] (afterBD h hm B B)) := by
    simpa [liftConfigOuter, liftConfigOuterAt, configAt, liftSpectrum,
      liftStack, liftBook, afterAC, afterBD, List.append_assoc] using
      bd_inner_negative_returns h hm φ (singleSpectrum hm 1) [[]] B k
        (configAt [] [] []) (configAt [] [] B) rfl hk hf
  have hpopB : readRun G
      (configAt (singleSpectrum hm 1) [[]] (afterBD h hm B B)) 1 =
      .inl (configAt [] [] (afterBD h hm B B)) :=
    return_b h hm φ hφ hsafe B B
  constructor
  · have t1 := readRun_concat G _ _ _ 2 (k+1) hentryAC hrunAC
    have t2 := readRun_concat G _ _ _ (2+(k+1)) 1 t1 hpopA
    have t3 := readRun_concat G _ _ _ (2+(k+1)+1) 2 t2 hentryBD
    have t4 := readRun_concat G _ _ _ (2+(k+1)+1+2) (k+1) t3 hrunBD
    have t5 := readRun_concat G _ _ _ (2+(k+1)+1+2+(k+1)) 1 t4 hpopB
    convert t5 using 1 <;> congr 1 <;> omega
  · exact final_negative h hm φ hφ hsafe B B

theorem doubled_book_length (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n)) :
    (afterBD h hm B B).length = 2 * B.length + 4 := by
  simp [afterBD, afterAC, liftBook, firstLowBook, secondLowBook]
  omega

end TGLExt.BootstrapFamilyTraceDoubling

#print axioms TGLExt.BootstrapFamilyTraceDoubling.duplicate_suffix_trace
#print axioms TGLExt.BootstrapFamilyTraceDoubling.doubled_book_length
