import FamilyTraceAccounting

set_option autoImplicit false

/-!
Exact outer-transition accounting for a demonstrated negative answer.
This is not a polynomial bound and does not identify an outer transition with
one finite TM2 instruction. It exposes the reachable book length to be bounded.
-/

namespace TGLExt.BootstrapNegativeTime

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OPassoFiel
open TGLExt.AparedeDoPassoIngenuo TGLExt.OSolverGF2
open TGLExt.OSinalDeRetorno TGLExt.APodaFechaOContorno
open TGLExt.OLivroConsultado TGLExt.OAlgoritmoPenP TGLExt.ODentroOuMorto
open TGLExt.BootstrapReadStep TGLExt.BootstrapFamilyProbe
open TGLExt.BootstrapFamilyTraceAccounting

theorem readStep_false_stack_nil {n : ℕ} (φ : CNF n) (c : Config n)
    (h : readStep φ c = .inr false) : c.pilha = [] := by
  rcases c with ⟨S, x, stack, book⟩
  unfold readStep at h
  dsimp only at h ⊢
  split at h
  · cases h
  · rename_i hcost
    split at h
    · rename_i hclause
      have hex := a_primeira_sem_par_existe φ _ hcost
      simp [hclause] at hex
    · rename_i C hclause
      split at h
      · cases stack with
        | nil => rfl
        | cons top rest => cases h
      · rename_i novas hnew
        split at h
        · cases h
        · rename_i hbest
          exact False.elim
            (hnew (o_melhor_de_none φ S (limpasNoveisDe φ book S C) hbest))

theorem firstSignalWithin_false_stack_zero {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (c : Config n) (steps book stack : ℕ),
      firstSignalWithin φ fuel c = some (steps, false, book, stack) → stack = 0 := by
  intro fuel
  induction fuel with
  | zero =>
      intro c steps book stack h
      simp [firstSignalWithin] at h
  | succ fuel ih =>
      intro c steps book stack h
      unfold firstSignalWithin at h
      cases hs : readStep φ c with
      | inr signal =>
          rw [hs] at h
          simp only [Option.some.injEq, Prod.mk.injEq] at h
          obtain ⟨rfl, rfl, rfl, rfl⟩ := h
          simp [readStep_false_stack_nil φ c hs]
      | inl next =>
          rw [hs] at h
          dsimp only at h
          cases hr : firstSignalWithin φ fuel next with
          | none => simp [hr] at h
          | some result =>
              obtain ⟨s, signal, bk, st⟩ := result
              rw [hr] at h
              simp only [Option.some.injEq, Prod.mk.injEq] at h
              obtain ⟨rfl, rfl, rfl, rfl⟩ := h
              exact ih next s bk st hr

/-- Exact cost in outer bootstrap transitions, including the terminal read.
The size of the visited book has not been replaced by a polynomial hypothesis. -/
theorem negative_signal_steps_eq {n : ℕ} (φ : CNF n)
    (fuel steps book stack : ℕ)
    (h : firstSignalWithin φ fuel (initialConfig φ) =
      some (steps, false, book, stack)) :
    steps = 2 * book + 1 := by
  have hs := firstSignalWithin_false_stack_zero φ fuel (initialConfig φ)
    steps book stack h
  subst stack
  exact initial_firstSignal_steps_eq φ fuel steps false book h

end TGLExt.BootstrapNegativeTime

#print axioms TGLExt.BootstrapNegativeTime.readStep_false_stack_nil
#print axioms TGLExt.BootstrapNegativeTime.firstSignalWithin_false_stack_zero
#print axioms TGLExt.BootstrapNegativeTime.negative_signal_steps_eq
