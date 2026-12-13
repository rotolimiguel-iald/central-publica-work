import TGLExt.CustoDaBuscaLiteral
import TGLExt.ConsultasRotuladas

set_option autoImplicit false

namespace GoalPNP.MonotoneSupport

open TGLExt.TraducaoTuring Codex.BranchPresence Codex.LiteralSearchCost
open IALD.LeitorDaFormula (passes sat_iff)

/-- Refuse an inconsistent list of required literals as soon as it occurs.
The counter charges every consistency query, including the initial, terminal
and refused queries. The imported firstSuccess skips the remaining alternatives
as soon as one succeeds. -/
def readMarked {n : Nat} : CNF n → List (Literal n) → Bool × Nat
  | [], marks => (consistent marks, 1)
  | c :: p, marks =>
    if consistent marks then
      let answer := firstSuccess (fun l => readMarked p (l :: marks)) c
      (answer.1, 1 + answer.2)
    else (false, 1)

private theorem inconsistent_search {n : Nat} (p : CNF n) (marks : List (Literal n))
    (h : consistent marks = false) : search p marks = false := by
  cases hs : search p marks with
  | false => rfl
  | true =>
    obtain ⟨x, _, hx⟩ := (search_correct p marks).mp hs
    have ht := (consistent_correct marks).mpr ⟨x, rfl, hx⟩
    simp [h] at ht

theorem readMarked_eq_search {n : Nat} (p : CNF n) (marks : List (Literal n)) :
    (readMarked p marks).1 = search p marks := by
  induction p generalizing marks with
  | nil => rfl
  | cons c p ih =>
    cases hc : consistent marks with
    | false => simp [readMarked, hc, inconsistent_search (c :: p) marks hc]
    | true => simp [readMarked, hc, first_spec, ih, search]

theorem readMarked_correct {n : Nat} (p : CNF n) :
    (readMarked p []).1 = true ↔ SAT p := by
  rw [readMarked_eq_search, search_correct, sat_iff]
  simp [Compatible, Agrees]

/-- A family containing only singleton clauses in its given order. -/
def units {n : Nat} (ls : List (Literal n)) : CNF n := ls.map fun l => [l]

private theorem firstSingleton {α : Type} (visit : α → Bool × Nat) (a : α) :
    firstSuccess visit [a] = visit a := by
  cases e : visit a with
  | mk b k => cases b <;> simp [firstSuccess, e]

/-- Holds on both answers, with arbitrary initial marks. Conflicts can only
shorten this scan. This counts consistency queries, not TM2 movements. -/
theorem linear_checks_unit {n : Nat} (ls marks : List (Literal n)) :
    (readMarked (units ls) marks).2 ≤ ls.length + 1 := by
  induction ls generalizing marks with
  | nil => simp [units, readMarked]
  | cons l ls ih =>
    change (readMarked ([l] :: units ls) marks).2 ≤ (l :: ls).length + 1
    cases hc : consistent marks with
    | false => simp [readMarked, hc]
    | true =>
      simp only [readMarked, hc, if_true, firstSingleton, List.length_cons]
      have h := ih (l :: marks)
      omega

/-- If two subquery counts are replaced by their nonzero bits, even the bit
of the difference is lost. Both pairs below come from actual one-variable
CNFs and the same new positive unit clause. -/
theorem support_pair_does_not_determine_clause :
    ¬ ∃ merge : Bool → Bool → Bool, ∀ (p : CNF 1) (c : Clausula 1),
      merge (decide (0 < (Codex.LabeledQueries.run p Codex.LabeledQueries.free).1))
        (decide (0 < (Codex.LabeledQueries.run p
          (Codex.LabeledQueries.miss Codex.LabeledQueries.free c)).1)) =
      decide (0 < (Codex.LabeledQueries.run (c :: p) Codex.LabeledQueries.free).1) := by
  rintro ⟨merge, hm⟩
  have a : merge true true = true := hm [] [⟨0,true⟩]
  have b : merge true true = false := hm [[⟨0,false⟩]] [⟨0,true⟩]
  simp [a] at b

example : readMarked (units ([⟨0,true⟩,⟨0,true⟩] : List (Literal 1))) [] = (true,3) := by decide
example : readMarked (units ([⟨0,true⟩,⟨0,false⟩,⟨0,true⟩] : List (Literal 1))) [] = (false,3) := by decide
example : readMarked ([[]] : CNF 1) [] = (false,1) := by decide

end GoalPNP.MonotoneSupport

#print axioms GoalPNP.MonotoneSupport.readMarked_correct
#print axioms GoalPNP.MonotoneSupport.linear_checks_unit
#print axioms GoalPNP.MonotoneSupport.support_pair_does_not_determine_clause
