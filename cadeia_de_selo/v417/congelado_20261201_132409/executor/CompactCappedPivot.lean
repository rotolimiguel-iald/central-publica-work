import CappedFactors
import TGLExt.EliminacaoDePares

set_option autoImplicit false
namespace GoalPNP.CompactCappedPivot
open TGLExt.TraducaoTuring GoalPNP.CappedFactors
open Codex.PairElimination (hit cut)
variable {n : ℕ}

def opposite (v : Fin n) (c d : Clausula n) : Bool :=
  (hit v true c && !hit v false c && hit v false d && !hit v true d) ||
  (hit v false c && !hit v true c && hit v true d && !hit v false d)

def resolvent (v : Fin n) (c d : Clausula n) := cut v c ++ cut v d

def taut (c : Clausula n) : Bool := c.any fun l => hit l.var (!l.pos) c

private theorem taut_sound (c : Clausula n) (x : Assignment n) (h : taut c = true) :
    satisfeita c x = true := by
  obtain ⟨l,hl,other⟩ := List.any_eq_true.mp h
  obtain ⟨k,hk,flag⟩ := List.any_eq_true.mp other
  have same : k.var = l.var ∧ k.pos = !l.pos := by simpa using flag
  apply List.any_eq_true.mpr
  by_cases yes : x l.var = l.pos
  · exact ⟨l,hl,by simp [Literal.vale,yes]⟩
  · refine ⟨k,hk,?_⟩
    simp only [Literal.vale,same.1,same.2,beq_iff_eq]
    cases hx : x l.var <;> cases hp : l.pos <;> simp_all

private theorem cut_value (v : Fin n) (b : Bool) (c : Clausula n) (x : Assignment n) :
    satisfeita c (Function.update x v b) = (hit v b c || satisfeita (cut v c) x) := by
  induction c with
  | nil => rfl
  | cons l c ih =>
    change (l.vale (Function.update x v b) || satisfeita c (Function.update x v b)) = _
    rw [ih]
    by_cases h : l.var = v
    · cases b <;> cases e : l.pos <;> simp [Literal.vale,h,e,hit,cut,satisfeita,List.any_cons]
    · simp [Literal.vale,h,beq_eq_false_iff_ne.mpr h,hit,cut,satisfeita,Bool.or_left_comm]

/-- Exact unsaturated minimum: the two clauses together can have optimum zero or one. -/
theorem two_clause_min (v : Fin n) (c d : Clausula n) (x : Assignment n)
    (h : opposite v c d = true) :
    min (sumCost [.clause c,.clause d] (Function.update x v false))
        (sumCost [.clause c,.clause d] (Function.update x v true)) =
    (Factor.clause (resolvent v c d)).eval x := by
  have joined : satisfeita (resolvent v c d) x = (satisfeita (cut v c) x || satisfeita (cut v d) x) := by
    simp [resolvent,satisfeita,List.any_append]
  simp only [sumCost,Factor.eval,Nat.add_zero,cut_value,joined]
  cases a : hit v true c <;> cases b : hit v false c <;>
    cases e : hit v true d <;> cases f : hit v false d <;>
    simp [opposite,a,b,e,f] at h ⊢ <;>
    cases u : satisfeita (cut v c) x <;> cases w : satisfeita (cut v d) x <;> decide

def compact (v : Fin n) : List (Factor n) → Option (List (Factor n))
  | [.clause c,.clause d] =>
      if opposite v c d then
        let r := resolvent v c d
        some (if taut r then [] else [.clause r])
      else none
  | _ => none

def uniformArm (v : Fin n) (b : Bool) (bag : List (Factor n)) : Bool :=
  bag.all (fun | .clause c => hit v b c | .table _ _ => false)

private theorem uniform_zero (v : Fin n) (b : Bool) (bag : List (Factor n)) (x : Assignment n)
    (yes : uniformArm v b bag = true) : sumCost bag (Function.update x v b) = 0 := by
  induction bag with
  | nil => rfl
  | cons f bag ih =>
    simp only [uniformArm,List.all_cons,Bool.and_eq_true] at yes
    have tail := ih yes.2
    cases f with
    | table s t => cases yes.1
    | clause c =>
      have hits : hit v b c = true := yes.1
      simp only [sumCost,Factor.eval,cut_value,hits,Bool.true_or,if_true,tail,Nat.add_zero]

def pivot (v : Fin n) (fs : List (Factor n)) :=
  match compact v (active v fs) with
  | some localFactors => localFactors ++ outside v fs
  | none =>
    if uniformArm v false (active v fs) || uniformArm v true (active v fs)
    then outside v fs else CappedFactors.pivot v fs

private theorem append_sum (a b : List (Factor n)) (x : Assignment n) :
    sumCost (a ++ b) x = sumCost a x + sumCost b x := by
  induction a with
  | nil => simp [sumCost]
  | cons f a ih => simp [sumCost,ih,Nat.add_assoc]

private theorem compact_exact (v : Fin n) (bag terms : List (Factor n)) (x : Assignment n)
    (ok : compact v bag = some terms) :
    sumCost terms x =
      min (sumCost bag (Function.update x v false)) (sumCost bag (Function.update x v true)) := by
  unfold compact at ok
  split at ok
  · rename_i c d
    split at ok
    · rename_i oppositePair
      have m := two_clause_min v c d x oppositePair
      dsimp only at ok
      split at ok
      · rename_i t
        have yes := taut_sound _ x t
        cases ok
        simp only [sumCost,Factor.eval,yes,if_true] at m ⊢
        exact m.symm
      · cases ok
        simpa only [sumCost,Nat.add_zero] using m.symm
    · contradiction
  · contradiction

private theorem replace_law (v : Fin n) (fs terms : List (Factor n)) (x : Assignment n)
    (m : sumCost terms x = min (sumCost (active v fs) (Function.update x v false))
      (sumCost (active v fs) (Function.update x v true))) :
    score (terms ++ outside v fs) x =
      min (score fs (Function.update x v false)) (score fs (Function.update x v true)) := by
  have a := CappedFactors.split_sum v fs (Function.update x v false)
  have b := CappedFactors.split_sum v fs (Function.update x v true)
  rw [CappedFactors.unchanged] at a b
  simp only [score,append_sum,m,a,b]
  omega

/-- The replacement has exactly the general pivot's min-plus law on arbitrary factors. -/
theorem law (v : Fin n) (fs : List (Factor n)) (x : Assignment n) :
    score (pivot v fs) x =
      min (score fs (Function.update x v false)) (score fs (Function.update x v true)) := by
  unfold pivot
  cases h : compact v (active v fs) with
  | some terms => exact replace_law v fs terms x (compact_exact v _ terms x h)
  | none =>
    dsimp only
    split
    · next yes =>
      apply replace_law v fs [] x
      simp only [Bool.or_eq_true] at yes
      rcases yes with h | h
      · simp [uniform_zero v false _ x h,sumCost]
      · simp [uniform_zero v true _ x h,sumCost]
    · exact CappedFactors.pivot_law v fs x

theorem uniform_step (v : Fin n) (fs : List (Factor n)) (b : Bool)
    (notPair : compact v (active v fs) = none) (hitAll : uniformArm v b (active v fs) = true) :
    pivot v fs = outside v fs := by
  cases b <;> simp [pivot,notPair,hitAll]

/-- The fast path creates at most one clause and leaves outside factors in place. -/
theorem opposite_step (v : Fin n) (fs : List (Factor n)) (c d : Clausula n)
    (bag : active v fs = [.clause c,.clause d]) (h : opposite v c d = true) :
    pivot v fs = (if taut (resolvent v c d) then outside v fs
      else .clause (resolvent v c d) :: outside v fs) := by
  unfold pivot
  rw [bag]
  simp only [compact,h,if_true]
  split <;> rfl

def tableCells : List (Factor n) → Nat
  | [] => 0
  | .clause _ :: rest => tableCells rest
  | .table _ t :: rest => t.cells + tableCells rest

theorem zero_new_tables (v : Fin n) (fs : List (Factor n)) (c d : Clausula n)
    (bag : active v fs = [.clause c,.clause d]) (h : opposite v c d = true) :
    tableCells (pivot v fs) = tableCells (outside v fs) := by
  rw [opposite_step _ _ _ _ bag h]; split <;> rfl

theorem resolvent_size (v : Fin n) (c d : Clausula n) :
    (resolvent v c d).length ≤ c.length+d.length := by
  unfold resolvent cut
  rw [List.length_append]
  exact Nat.add_le_add (List.length_filter_le ..) (List.length_filter_le ..)

end GoalPNP.CompactCappedPivot

#print axioms GoalPNP.CompactCappedPivot.two_clause_min
#print axioms GoalPNP.CompactCappedPivot.law
#print axioms GoalPNP.CompactCappedPivot.uniform_step
#print axioms GoalPNP.CompactCappedPivot.opposite_step
#print axioms GoalPNP.CompactCappedPivot.zero_new_tables
#print axioms GoalPNP.CompactCappedPivot.resolvent_size
