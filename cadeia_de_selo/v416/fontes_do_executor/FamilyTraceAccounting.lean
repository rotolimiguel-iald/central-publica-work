import FamilyShiftEmbedding
import BootstrapTermination

set_option autoImplicit false

/-!
Exact bookkeeping for `firstSignalWithin`.
This is independent of the proposed family recurrence.
-/

namespace TGLExt.BootstrapFamilyTraceAccounting

open TGLExt.TraducaoTuring TGLExt.ODentroOuMorto
open TGLExt.BootstrapReadStep
open TGLExt.BootstrapFamilyProbe

/-- Summing the one-step balance through the first observed terminal. -/
theorem firstSignalWithin_balance {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (c : Config n) (steps : ℕ) (b : Bool) (book stack : ℕ),
      firstSignalWithin φ fuel c = some (steps, b, book, stack) →
      2 * book + c.pilha.length + 1 =
        2 * c.livro.length + stack + steps := by
  intro fuel
  induction fuel with
  | zero =>
      intro c steps b book stack h
      simp [firstSignalWithin] at h
  | succ fuel ih =>
      intro c steps b book stack h
      unfold firstSignalWithin at h
      cases hs : readStep φ c with
      | inr signal =>
          rw [hs] at h
          simp at h
          obtain ⟨rfl, rfl, rfl, rfl⟩ := h
          simp
      | inl next =>
          rw [hs] at h
          dsimp only at h
          cases hr : firstSignalWithin φ fuel next with
          | none => simp [hr] at h
          | some result =>
              obtain ⟨s, signal, bk, st⟩ := result
              have hrec := ih next s signal bk st hr
              rw [hr] at h
              simp at h
              obtain ⟨rfl, rfl, rfl, rfl⟩ := h
              have hstep := step_book_stack_balance φ c next hs
              omega

/-- For the standard empty-book, empty-stack start and an empty-stack terminal, steps are exactly
`2 * terminalBook + 1`. -/
theorem initial_firstSignal_steps_eq {n : ℕ} (φ : CNF n)
    (fuel steps : ℕ) (b : Bool) (book : ℕ)
    (h : firstSignalWithin φ fuel (initialConfig φ) =
      some (steps, b, book, 0)) :
    steps = 2 * book + 1 := by
  have hb := firstSignalWithin_balance φ fuel (initialConfig φ) steps b book 0 h
  simp [initialConfig] at hb
  omega

#print axioms firstSignalWithin_balance
#print axioms initial_firstSignal_steps_eq

end TGLExt.BootstrapFamilyTraceAccounting
