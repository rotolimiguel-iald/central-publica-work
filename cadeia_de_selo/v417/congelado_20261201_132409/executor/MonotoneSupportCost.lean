import MonotoneSupport

set_option autoImplicit false

namespace GoalPNP.MonotoneSupport

open TGLExt.TraducaoTuring Codex.BranchPresence Codex.LiteralSearchCost
open Codex.PolinomioPorEscolha (original)

private def AllPositive (ms : List (Literal 3)) : Prop := ∀ l ∈ ms, l.pos = true

private theorem pos_cons (i : Fin 3) {ms : List (Literal 3)} (h : AllPositive ms) :
    AllPositive (pos i :: ms) := by
  intro l hl
  rcases List.mem_cons.mp hl with rfl | hm
  · rfl
  · exact h l hm

private theorem consistent_pos (ms : List (Literal 3)) (h : AllPositive ms) :
    consistent ms = true := by
  apply (consistent_correct ms).2
  exact ⟨fun _ => true, rfl, fun l hl => (h l hl).symm⟩

private theorem conflict (ms : List (Literal 3)) :
    consistent (neg 2 :: pos 2 :: ms) = false := by
  cases hc : consistent (neg 2 :: pos 2 :: ms) with
  | false => rfl
  | true =>
    obtain ⟨x, _, hx⟩ := (consistent_correct _).mp hc
    have low : x 2 = false := hx (neg 2) (by simp)
    have high : x 2 = true := hx (pos 2) (by simp)
    simp [low] at high

/-- Each unsuccessful node visits both positive children. At the bottom, the
two unit clauses and their rejected leaf contribute three consistency checks. -/
theorem hard_checks_from_positive (k : Nat) (ms : List (Literal 3))
    (h : ∀ l ∈ ms, l.pos = true) :
    readMarked (hard k) ms = (false, 4 * 2^k - 1) := by
  induction k generalizing ms with
  | zero =>
    simp [hard, readMarked, firstSuccess, consistent_pos ms h,
      consistent_pos _ (pos_cons 2 h), conflict]
  | succ k ih =>
    have h₀ := ih (pos 0 :: ms) (pos_cons 0 h)
    have h₁ := ih (pos 1 :: ms) (pos_cons 1 h)
    simp only [hard, readMarked, consistent_pos ms h, if_true, firstSuccess, h₀, h₁,
      Bool.false_eq_true, ↓reduceIte, Nat.add_zero, Prod.mk.injEq, true_and, pow_succ]
    have hp : 0 < 2 ^ k := Nat.pow_pos (by decide) 
    omega

theorem hard_checks_and_input (k : Nat) :
    readMarked (hard k) [] = (false, 4 * 2^k - 1) ∧ (original (hard k)).length = 4*k + 8 :=
  ⟨hard_checks_from_positive k [] (by simp), input_letters k⟩

end GoalPNP.MonotoneSupport

#print axioms GoalPNP.MonotoneSupport.hard_checks_from_positive
#print axioms GoalPNP.MonotoneSupport.hard_checks_and_input
