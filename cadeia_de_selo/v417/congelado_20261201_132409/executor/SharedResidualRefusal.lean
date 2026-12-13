import SharedResidualBudget
import TGLExt.FamilyRecurrenceArithmetic
import TM2WordBudget

set_option autoImplicit false

namespace GoalPNP.SharedResidualRefusal

open SharedResidualBudget TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica (codificaSoFormula)

/-- A refusal from this evaluator has completed both recursive calls at every
internal node, regardless of the program or its cost at individual leaves. -/
theorem refusal_visits (d : ℕ) (f : (Fin d → Bool) → Bool × ℕ)
    (no : (visit d f).1 = false) : 2 ^ d ≤ (visit d f).2 + 1 := by
  induction d with
  | zero => simp
  | succ d ih =>
    let left := fun a => f (Fin.cases false a)
    let right := fun a => f (Fin.cases true a)
    let result := if (visit d left).1 then (true,(visit d left).2+1)
      else ((visit d right).1,(visit d left).2+(visit d right).2+1)
    change result.1 = false at no
    change 2 ^ (d+1) ≤ result.2 + 1
    cases h : (visit d left).1 with
    | true => simp [result, h] at no
    | false =>
      have hr : (visit d right).1 = false := by simpa [result, h] using no
      have lo := ih left h
      have hi := ih right hr
      simp only [result, h, Bool.false_eq_true, ↓reduceIte, pow_succ]
      omega

theorem all_unsatisfiable (p : FormulaCrua) (no : ¬ SATcru p) :
    2 ^ (names p).card ≤ (solver p).2 + 1 := by
  have h : (solver p).1 = false := Bool.eq_false_iff.mpr (fun a => no ((all_inputs p).1.mp a))
  exact refusal_visits _ _ h

private def rejected : ℕ → FormulaCrua
  | 0 => [[]]
  | k+1 => [(k,true)] :: rejected k

private theorem no_model (k : ℕ) : ¬ SATcru (rejected k) := by
  have empty : ([] : List (ℕ × Bool)) ∈ rejected k := by
    induction k with
    | zero => simp [rejected]
    | succ k ih => exact List.mem_cons_of_mem _ ih
  rintro ⟨x, h⟩
  simpa using h [] empty

private theorem labels (k : ℕ) : names (rejected k) = Finset.range k := by
  induction k with
  | zero => simp [rejected, names]
  | succ k ih =>
    change (((k,true) :: (rejected k).flatten).map Prod.fst).toFinset = _
    simpa [names, Finset.range_add_one] using congrArg (insert k) ih

private theorem short_tape (k : ℕ) : (codificaSoFormula (rejected k)).length ≤ k^2+2*k+3 := by
  rw [frontier_length]
  induction k with
  | zero => decide
  | succ k ih =>
    have next : (codificaFormula (rejected (k+1))).length =
        (codificaFormula (rejected k)).length + k + 2 := by
      simp [rejected,codificaFormula,codificaClausula,codificaLiteral]
      omega
    rw [next]
    nlinarith

/-- Even on the pinned unary encoding, no polynomial bounds the dispatch count
of this specific shared-code evaluator. This assertion does not quantify over other machines. -/
theorem no_polynomial_dispatch_bound :
    ¬ ∃ q : Polynomial ℕ, ∀ p : FormulaCrua, (solver p).2 ≤ q.eval (codificaSoFormula p).length := by
  rintro ⟨q, bound⟩
  let size : Polynomial ℕ := Polynomial.X^2 + 2*Polynomial.X + 3
  obtain ⟨k, hk⟩ := (TGLExt.BootstrapFamilyRecurrenceArithmetic.polynomial_eventually_le_two_pow
    (q.comp size + 2)).exists
  have upper : q.eval (k^2 + 2*k + 3) + 2 ≤ 2^k := by
    simpa [size, Polynomial.eval_comp] using hk
  have time : (solver (rejected k)).2 ≤ q.eval (k^2+2*k+3) :=
    (bound (rejected k)).trans (WordBudget.eval_mono q (short_tape k))
  have lower := all_unsatisfiable (rejected k) (no_model k)
  rw [labels, Finset.card_range] at lower
  omega

end GoalPNP.SharedResidualRefusal

#print axioms GoalPNP.SharedResidualRefusal.all_unsatisfiable
#print axioms GoalPNP.SharedResidualRefusal.no_polynomial_dispatch_bound
