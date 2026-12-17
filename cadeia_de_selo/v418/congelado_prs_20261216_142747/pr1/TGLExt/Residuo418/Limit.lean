import TGLExt.Residuo418.Fee
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Basin418
open Exist418

def block (i : Nat) (b : Bool) : Clause :=
  [(3*i+2,b),(3*i+3,b),(3*i+4,b)]
def ports (i : Nat) := [3*i+2,3*i+3,3*i+4]
def conflict : Formula :=
  [[(0,false),(1,false)],[(0,false),(1,true)],[(0,true),(1,false)],[(0,true),(1,true)]]

def difficult : Nat → Formula
  | 0 => conflict
  | i+1 => block i true :: block i false :: difficult i

theorem small_indices (n : Nat) : ∀ c ∈ difficult n, ∀ p ∈ c, p.1 < 3*n+2 := by
  induction n with
  | zero => decide
  | succ n ih =>
    intro c hc p hp
    rcases List.mem_cons.mp hc with rfl|hc
    · simp [block] at hp
      rcases hp with rfl|rfl|rfl <;> simp <;> omega
    rcases List.mem_cons.mp hc with rfl|hc
    · simp [block] at hp
      rcases hp with rfl|rfl|rfl <;> simp <;> omega
    have := ih c hc p hp
    omega

theorem disjoint_old (n : Nat) : dropVars (ports n) (difficult n) = difficult n := by
  unfold dropVars
  conv => rhs; rw [← List.map_id (difficult n)]
  apply List.map_congr_left
  intro c hc
  apply List.filter_eq_self.mpr
  intro p hp
  have a := small_indices n c hc p hp
  simp [ports]
  omega

theorem minimum_large (n : Nat) (h : List Nat) (g : low h (difficult n)) : n ≤ h.length := by
  induction n generalizing h with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    have hit := charge_hit h (ports n) _ g (by rfl)
    have old : low h (difficult n) :=
      fun c hc => g c (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hc))
    have low' := remain_low (ports n) _ _ old
    rw [disjoint_old] at low'
    have := ih _ low'
    omega

theorem formula_cost (n : Nat) : unary (difficult n) = 9*n*n+17*n+16 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [difficult,unary_cons,unary_cons,ih]
    simp only [block,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,Nat.mul_succ,
      Nat.add_mul,Nat.succ_mul]
    omega

theorem impossible (n : Nat) : ¬ finiteSAT (difficult n) := by
  rw [name_iff]
  rintro ⟨x,h⟩
  have g : model conflict x := by
    induction n with
    | zero => exact h
    | succ n ih => exact ih (fun c hc => h _ (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hc)))
  have bad : [(0,!x 0),(1,!x 1)] ∈ conflict := by
    cases p : x 0 <;> cases q : x 1 <;> decide
  have u := g _ bad
  change ((x 0 == !x 0) || ((x 1 == !x 1) || false)) = true at u
  cases p : x 0 <;> cases q : x 1 <;> simp [p,q] at u

theorem tree_min (fee : Nat → Nat) (g : List Nat) (f : Formula) :
    2^g.length ≤ walkBill fee g f + 1 := by
  induction g generalizing f with
  | nil => simp [walkBill]
  | cons i g ih =>
    have a := ih (fixAt i false f)
    have b := ih (fixAt i true f)
    rw [walkBill,List.length_cons,Nat.pow_succ]
    unfold scan
    omega

theorem guard_limit (fee : Nat → Nat) (n : Nat) :
    ¬ finiteSAT (difficult n) ∧ unary (difficult n) = 9*n*n+17*n+16 ∧
    2^n ≤ payment fee (difficult n) + 1 := by
  refine ⟨impossible n,formula_cost n,?_⟩
  have a := minimum_large n _ (guards_work _)
  have b := Nat.pow_le_pow_right (by decide : 0 < 2) a
  have c := tree_min fee (guards (difficult n)) (difficult n)
  unfold payment
  omega

end Basin418

#print axioms Basin418.small_indices
#print axioms Basin418.disjoint_old
#print axioms Basin418.minimum_large
#print axioms Basin418.formula_cost
#print axioms Basin418.impossible
#print axioms Basin418.tree_min
#print axioms Basin418.guard_limit
