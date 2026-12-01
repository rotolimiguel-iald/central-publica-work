import FamilyPrefixLifted
import FamilyPrefixDoorDetector
import FamilyPrefixBookStates
import BootstrapTraceToReturn

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-! Concrete AC/BD one-step simulations: all prefix satisfaction, reconstruction,
propagation and safety premises are proved. The current point must be the
implemented reconstruction; outer-book irrelevance remains explicit here. -/
namespace TGLExt.BootstrapFamilyPrefixSimulation

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapBookShift TGLExt.BootstrapReadStepOuterShift
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixInvariants
open TGLExt.BootstrapFamilyPrefixLifted TGLExt.BootstrapFamilyPrefixDoorDetector
open TGLExt.BootstrapFamilyPrefixBook TGLExt.BootstrapFamilyPrefixBookStates
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado

variable {n m : ℕ}

def reconstructed (c : Config n) : Prop :=
  c.ponto = ressurreicaoConstrutiva c.esp

theorem readStep_next_reconstructed (φ : CNF n) (c next : Config n)
    (hs : readStep φ c = .inl next) : reconstructed next := by
  rcases c with ⟨S, x, stack, book⟩
  unfold readStep at hs
  dsimp only at hs
  split at hs
  · cases hs
  · split at hs
    · cases hs
    · split at hs
      · split at hs
        · cases hs
        · cases hs; rfl
      · split at hs
        · cases hs; rfl
        · cases hs

theorem initial_reconstructed (φ : CNF n) : reconstructed (initialConfig φ) := rfl

def outerIrrelevant (h : n + 4 ≤ m) (P : Espectro2 m)
    (B : List (Espectro2 m × Literal m)) : Prop :=
  ∀ (T : Espectro2 n) (r : Espectro2 m × Literal m), r ∈ B →
    ∀ l : Literal n,
      (mesmoPonto r.1 (P ++ liftSpectrum h T) && mesmaLiteral r.2 (shiftLiteral4 h l)) = false

theorem low_book_outer_irrelevant (h : n + 4 ≤ m) (P : Espectro2 m)
    (B : List (Espectro2 m × Literal m)) (hB : lowBook B) : outerIrrelevant h P B := by
  intro T r hr l
  rw [TGLExt.BootstrapFamilyContext.prefix_literal_does_not_match_shifted r.2
    (shiftLiteral4 h l) (hB r hr) (shiftLiteral4_var_ge_four h l)]
  simp

theorem readStep_AC_outer (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m))
    (hb : outerIrrelevant h (prefixAC hm) book) (c : Config n) (hc : reconstructed c) :
    readStep (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (liftConfigOuter h (prefixAC hm) stack book c) =
        liftOuterReadResult h (prefixAC hm) stack book c (readStep φ c) := by
  apply readStep_prefix_shift_with_outer
  · exact prefixCNF_low hm
  · exact prefixAC_lift_satisfied h hm c.esp
  · exact prefixAC_low hm
  · exact prefixAC_lift_serves h hm c.esp
  · intro i
    exact (TGLExt.BootstrapLowPrefixShift.ressurreicaoConstrutiva_lowPrefix_lift
      h _ c.esp (prefixAC_low hm) i).trans (congrFun hc.symm i)
  · exact prefixAC_field_none_over_lift h hm
  · exact prefixAC_safe_over_lift h hm
  · exact prefixAC_lift_cost_zero h hm
  · intro T C r hr l hl
    exact hb T r hr l

theorem readStep_BD_outer (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (stack : List (Espectro2 m)) (book : List (Espectro2 m × Literal m))
    (hb : outerIrrelevant h (prefixBD hm) book) (c : Config n) (hc : reconstructed c) :
    readStep (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (liftConfigOuter h (prefixBD hm) stack book c) =
        liftOuterReadResult h (prefixBD hm) stack book c (readStep φ c) := by
  apply readStep_prefix_shift_with_outer
  · exact prefixCNF_low hm
  · exact prefixBD_lift_satisfied h hm c.esp
  · exact prefixBD_low hm
  · exact prefixBD_lift_serves h hm c.esp
  · intro i
    exact (TGLExt.BootstrapLowPrefixShift.ressurreicaoConstrutiva_lowPrefix_lift
      h _ c.esp (prefixBD_low hm) i).trans (congrFun hc.symm i)
  · exact prefixBD_field_none_over_lift h hm
  · exact prefixBD_safe_over_lift h hm
  · exact prefixBD_lift_cost_zero h hm
  · intro T C r hr l hl
    exact hb T r hr l

theorem ac_inner_negative_returns (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (top : Espectro2 m) (rest : List (Espectro2 m))
    (book : List (Espectro2 m × Literal m)) (hb : lowBook book)
    (k : ℕ) (c terminal : Config n) (hc : reconstructed c)
    (hlive : readRun φ c k = .inl terminal)
    (hfalse : readStep φ terminal = .inr false) :
    readRun (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (liftConfigOuter h (prefixAC hm) (top :: rest) book c) (k + 1) =
        .inl ⟨top, ressurreicaoConstrutiva top, rest,
          liftBook h (prefixAC hm) terminal.livro ++ book⟩ := by
  apply TGLExt.BootstrapTraceToReturn.traceToReturn h (prefixAC hm) top rest book
    φ _ reconstructed
    (fun x y _ hs => readStep_next_reconstructed φ x y hs)
    (fun x hx => readStep_AC_outer h hm φ (top :: rest) book
      (low_book_outer_irrelevant h _ book hb) x hx) k c terminal hc hlive hfalse

end TGLExt.BootstrapFamilyPrefixSimulation

#print axioms TGLExt.BootstrapFamilyPrefixSimulation.readStep_next_reconstructed
#print axioms TGLExt.BootstrapFamilyPrefixSimulation.readStep_AC_outer
#print axioms TGLExt.BootstrapFamilyPrefixSimulation.readStep_BD_outer
#print axioms TGLExt.BootstrapFamilyPrefixSimulation.ac_inner_negative_returns
