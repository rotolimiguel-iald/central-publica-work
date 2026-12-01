import BootstrapTermination

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Read-only cost analysis for ORDEM-011 r2.

This file does not claim a polynomial bound.  It proves that, on an actual
nonterminal execution prefix, the number of high-level bootstrap transitions
is accounted for exactly by additions to the consulted book and the current
stack depth.  Consequently the missing asymptotic lemma is a bound on the book
of *reachable* point/literal pairs, not a comparison with the cardinality of
the ambient universe.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ODentroOuMorto

/-- Exact amortized identity for every nonterminal prefix of `readRun`. -/
theorem readRun_nonterminal_balance {n : ℕ} (φ : CNF n) (c next : Config n) (k : ℕ)
    (h : readRun φ c k = .inl next) :
    2 * next.livro.length + c.pilha.length =
      2 * c.livro.length + next.pilha.length + k := by
  induction k generalizing next with
  | zero =>
      simp only [readRun_zero, Sum.inl.injEq] at h
      subst next
      omega
  | succ k ih =>
      rw [readRun_succ] at h
      cases hr : readRun φ c k with
      | inr b => simp [hr, advanceRead] at h
      | inl middle =>
          have hstep : readStep φ middle = .inl next := by
            simpa [hr, advanceRead] using h
          have hprefix := ih middle hr
          have hone := step_book_stack_balance φ middle next hstep
          omega

/-- From the empty initial book/stack, elapsed nonterminal steps are exactly
    twice the number of recorded doors minus the live stack depth. -/
theorem initial_nonterminal_balance {n : ℕ} (φ : CNF n) (next : Config n) (k : ℕ)
    (h : readRun φ (initialConfig φ) k = .inl next) :
    2 * next.livro.length = next.pilha.length + k := by
  simpa [initialConfig] using
    (readRun_nonterminal_balance φ (initialConfig φ) next k h)

/-- A first signal at step `k` is paid by the book present immediately before
    that signal.  This is an exact reachable-state reduction, not a global
    cardinal bound. -/
theorem signal_time_reduces_to_reachable_book {n : ℕ} (φ : CNF n) (k : ℕ)
    (hk : 0 < k) (before : Config n)
    (hbefore : readRun φ (initialConfig φ) (k - 1) = .inl before) :
    k ≤ 2 * before.livro.length + 1 := by
  have hbalance := initial_nonterminal_balance φ before (k - 1) hbefore
  omega

#print axioms readRun_nonterminal_balance
#print axioms initial_nonterminal_balance
#print axioms signal_time_reduces_to_reachable_book

end TGLExt.BootstrapReadStep
