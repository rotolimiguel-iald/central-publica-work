import FamilyTraceDoubling
import FamilyBaseRead
import FamilyRecurrenceArithmetic

set_option autoImplicit false
set_option maxHeartbeats 2000000

/-! The actual first negative signal of the exact bootstrap on the binary
gadget family. This is an algorithm-specific trace theorem, not a lower
bound for all SAT decision procedures or for the extensional AFronteira. -/
namespace TGLExt.BootstrapFamilyExactTrace

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2 TGLExt.ODentroOuMorto
open TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental
open TGLExt.BootstrapReadStep TGLExt.BootstrapTraceConcat
open TGLExt.BootstrapFamilyProbe TGLExt.BootstrapFamilyShift
open TGLExt.BootstrapFamilyCNFShift TGLExt.BootstrapFamilyPrefixCNFBridge
open TGLExt.BootstrapFamilyInitialField TGLExt.BootstrapFamilyPrefixDoorDetector
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixTransitions
open TGLExt.BootstrapFamilyPrefixControl TGLExt.BootstrapFamilyTraceDoubling
open TGLExt.BootstrapFamilyBaseRead TGLExt.BootstrapFamilyRecurrenceArithmetic

theorem family_initial_eq (k : ℕ) :
    initialConfig (paraCNF (familyRaw k)) = configAt [] [] [] := by
  simp [initialConfig, family_initial_field, configAt]

theorem family_live_trace (k : ℕ) :
    ∃ B : List (Espectro2 (nomesDaFita (familyRaw k)) × Literal (nomesDaFita (familyRaw k))),
      readRun (paraCNF (familyRaw k)) (configAt [] [] []) (liveCount k) =
        .inl (configAt [] [] B) ∧
      readStep (paraCNF (familyRaw k)) (configAt [] [] B) = .inr false ∧
      2 * B.length = liveCount k := by
  induction k with
  | zero =>
      refine ⟨[], ?_, ?_, ?_⟩
      · rfl
      · simpa only [family_initial_eq] using base_read_false
      · rfl
  | succ k ih =>
      obtain ⟨B, hr, hf, hb⟩ := ih
      let h := family_dimension_shift_bound k
      let hm := family_prefix_dimension k
      have ht := duplicate_suffix_trace h hm (paraCNF (familyRaw k))
        (propagationEm_nil_binary _ (familyCNF_binary k))
        (campoCondena_nil_of_binary _ (familyCNF_binary k)) (liveCount k) B hr hf
      have hdecomp : paraCNF (familyRaw (k+1)) =
          TGLExt.BootstrapFamilyPrefixStates.prefixCNF hm ++
            TGLExt.BootstrapVariableRenaming.renameCNF
              (shiftFin4 h) (paraCNF (familyRaw k)) := by
        rw [paraCNF_family_succ_decomp, familyPrefixCNF_eq_prefixCNF]
        rfl
      refine ⟨afterBD h hm B B, ?_, ?_, ?_⟩
      · rw [hdecomp]
        exact ht.1
      · rw [hdecomp]
        exact ht.2
      · rw [doubled_book_length]
        simp only [liveCount]
        omega

theorem family_first_signal (k : ℕ) :
    readRun (paraCNF (familyRaw k)) (initialConfig (paraCNF (familyRaw k)))
        (liveCount k + 1) = .inr false ∧
      ∀ i ≤ liveCount k, ∃ c,
        readRun (paraCNF (familyRaw k)) (initialConfig (paraCNF (familyRaw k))) i =
          .inl c := by
  obtain ⟨B, hr, hf, _⟩ := family_live_trace k
  rw [family_initial_eq]
  exact readRun_first_signal _ _ _ _ false hr hf

end TGLExt.BootstrapFamilyExactTrace

#print axioms TGLExt.BootstrapFamilyExactTrace.family_live_trace
#print axioms TGLExt.BootstrapFamilyExactTrace.family_first_signal
