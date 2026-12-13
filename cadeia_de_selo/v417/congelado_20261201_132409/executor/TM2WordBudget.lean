import Mathlib.Computability.TuringMachine.Computable
import Mathlib.Tactic

set_option autoImplicit false

namespace GoalPNP.WordBudget

open Turing

variable (M : FinTM2)
attribute [local instance] FinTM2.ΛFin

/-- Each jump is one outer TM2 step. Branch alternatives contribute a maximum. -/
def pushes : M.Stmt → ℕ
  | .push _ _ q => pushes q + 1
  | .peek _ _ q | .pop _ _ q | .load _ q => pushes q
  | .branch _ q r => max (pushes q) (pushes r)
  | .goto _ | .halt => 0

def maxPushes : ℕ := Finset.univ.sup (fun l => pushes M (M.m l))

private theorem pushed (s : ∀ i, List (M.Γ i)) (i k : M.K) (x : M.Γ i) :
    ((Function.update s i (x :: s i)) k).length ≤ (s k).length + 1 := by
  by_cases h : k = i
  · subst k; simp
  · simp [Function.update_of_ne h]

private theorem popped (s : ∀ i, List (M.Γ i)) (i k : M.K) :
    ((Function.update s i (s i).tail) k).length ≤ (s k).length := by
  by_cases h : k = i
  · subst k; simp
  · simp [Function.update_of_ne h]

theorem instr_growth (q : M.Stmt) (v : M.σ) (s : ∀ k, List (M.Γ k)) (k : M.K) :
    ((TM2.stepAux q v s).stk k).length ≤ (s k).length + pushes M q := by
  induction q generalizing v s with
  | push i f q ih =>
    simp only [TM2.stepAux, pushes]
    exact le_trans (ih _ _) (by have := pushed M s i k (f v); omega)
  | pop i f q ih =>
    simp only [TM2.stepAux, pushes]
    exact le_trans (ih _ _) (Nat.add_le_add_right (popped M s i k) _)
  | peek i f q ih => exact ih _ _
  | load f q ih => exact ih _ _
  | branch f q r hq hr =>
    cases h : f v <;> simp only [TM2.stepAux, h, cond_true, cond_false, pushes]
    · exact (hr v s).trans (Nat.add_le_add_left (le_max_right _ _) _)
    · exact (hq v s).trans (Nat.add_le_add_left (le_max_left _ _) _)
  | goto => simp [TM2.stepAux, pushes]
  | halt => simp [TM2.stepAux, pushes]

theorem step_growth (c d : M.Cfg) (h : M.step c = some d) (k : M.K) :
    (d.stk k).length ≤ (c.stk k).length + maxPushes M := by
  rcases c with ⟨_ | l, v, s⟩
  · cases h
  · change some (TM2.stepAux (M.m l) v s) = some d at h
    cases Option.some.inj h
    exact (instr_growth M (M.m l) v s k).trans
      (Nat.add_le_add_left (Finset.le_sup (f := fun j => pushes M (M.m j))
        (Finset.mem_univ l)) _)

private def tick (c : Option M.Cfg) : Option M.Cfg := c.bind M.step

private theorem stopped (t : ℕ) : (tick M)^[t] none = none := by
  induction t with
  | zero => rfl
  | succ n ih => simpa [Function.iterate_succ_apply, tick] using ih

theorem run_growth (t : ℕ) (c d : M.Cfg) (h : (tick M)^[t] (some c) = some d) (k : M.K) :
    (d.stk k).length ≤ (c.stk k).length + t * maxPushes M := by
  induction t generalizing c with
  | zero =>
    change some c = some d at h
    cases Option.some.inj h
    simp
  | succ n ih =>
    rw [Function.iterate_succ_apply] at h
    cases hs : M.step c with
    | none =>
      have hn : tick M (some c) = none := hs
      rw [hn, stopped] at h
      contradiction
    | some b =>
      have hb : tick M (some c) = some b := hs
      rw [hb] at h
      have h₁ := ih b h
      have h₂ := step_growth M c b hs k
      rw [Nat.succ_mul]
      omega

/-- Includes machines whose input and output use the same physical stack. -/
theorem output_length (input : List (M.Γ M.k₀)) (out : List (M.Γ M.k₁)) (t : ℕ)
    (h : TM2OutputsInTime M input (some out) t) :
    out.length ≤ input.length + t * maxPushes M := by
  have growth := run_growth M h.steps (initList M input) (haltList M out) h.evals_in_steps M.k₁
  have hstart (k : M.K) : ((initList M input).stk k).length ≤ input.length := by
    by_cases e : k = M.k₀
    · subst k; simp [initList]
    · simp [initList, e]
  have hend : (haltList M out).stk M.k₁ = out := by simp [haltList]
  rw [hend] at growth
  exact growth.trans (Nat.add_le_add (hstart M.k₁) (Nat.mul_le_mul_right _ h.steps_le_m))

theorem eval_mono (p : Polynomial ℕ) : Monotone (fun n => p.eval n) := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
    intro x y h
    simpa only [Polynomial.eval_add] using Nat.add_le_add (hp h) (hq h)
  | monomial n c =>
    intro x y h
    simpa only [Polynomial.eval_monomial] using Nat.mul_le_mul_left c (Nat.pow_le_pow_left h n)

/-- A fixed polynomial for the size of the intermediate word in any reduction proved on FinTM2. -/
noncomputable def wordBound {α β Γ Δ : Type} {ea : α → List Γ} {eb : β → List Δ} {f : α → β}
    (D : TM2ComputableInPolyTime ea eb f) : Polynomial ℕ :=
  Polynomial.X + D.time * Polynomial.C (maxPushes D.tm)

theorem wordBound_spec {α β Γ Δ : Type} {ea : α → List Γ} {eb : β → List Δ} {f : α → β}
    (D : TM2ComputableInPolyTime ea eb f) (a : α) :
    (eb (f a)).length ≤ (wordBound D).eval (ea a).length := by
  simpa [wordBound] using output_length D.tm _ _ _ (D.outputsFun a)

end GoalPNP.WordBudget

#print axioms GoalPNP.WordBudget.output_length
#print axioms GoalPNP.WordBudget.eval_mono
#print axioms GoalPNP.WordBudget.wordBound_spec
