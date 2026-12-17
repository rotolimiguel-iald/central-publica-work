import TGLExt.Residuo418.Limit
/- One partial assignment covers many letters simultaneously. A successful
   test leaves only clauses disjoint from the assigned suffix. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Basin418
open Exist418

def stripe (i : Nat) := i%2 == 0
def covered (k : Nat) (x : Word) (c : Clause) : Bool :=
  c.any fun p => decide (k ≤ p.1) && (x p.1 == p.2)
def safe (k : Nat) (x : Word) (c : Clause) : Bool :=
  covered k x c || (decide (c.length ≤ 2) && c.all fun p => decide (p.1 < k))
def residual (k : Nat) (x : Word) (f : Formula) : Formula :=
  f.filter fun c => !(covered k x c)

theorem simultaneous (k : Nat) (x : Word) (f : Formula) (a : f.all (safe k x) = true) :
    (finiteSAT (residual k x f) ↔ finiteSAT f) ∧ low [] (residual k x f) := by
  have rest (c : Clause) (h : c ∈ f) (b : covered k x c = false) :
      c.length ≤ 2 ∧ ∀ p ∈ c, p.1 < k := by
    have hc := List.all_eq_true.mp a c h
    simpa [safe,b,List.all_eq_true] using hc
  constructor
  · rw [name_iff,name_iff]
    constructor
    · rintro ⟨w,hw⟩
      refine ⟨fun i => if k ≤ i then x i else w i,?_⟩
      intro c hc
      cases h : covered k x c with
      | false =>
        obtain ⟨p,hp,hb⟩ := List.any_eq_true.mp (hw c (List.mem_filter.mpr ⟨hc,by simp [h]⟩))
        apply List.any_eq_true.mpr
        exact ⟨p,hp,by simpa [Nat.not_le_of_lt ((rest c hc h).2 p hp)] using hb⟩
      | true =>
        obtain ⟨p,hp,hb⟩ := List.any_eq_true.mp h
        obtain ⟨u,v⟩ := Bool.and_eq_true_iff.mp hb
        apply List.any_eq_true.mpr
        exact ⟨p,hp,by simpa [of_decide_eq_true u] using v⟩
    · rintro ⟨w,hw⟩
      exact ⟨w,fun c hc => hw c (List.mem_filter.mp hc).1⟩
  · intro c hc
    obtain ⟨h,b⟩ := List.mem_filter.mp hc
    have e : covered k x c = false := by simpa using b
    exact Nat.le_trans (List.length_filter_le _ _) (rest c h e).1

def findCut (x : Word) (f : Formula) : Nat → Formula
  | 0 => f
  | t+1 => if f.all (safe t x) then residual t x f else findCut x f t

theorem cut_exact (x : Word) (f : Formula) (t : Nat) :
    finiteSAT (findCut x f t) ↔ finiteSAT f := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [findCut]
    split
    · exact (simultaneous _ _ _ ‹_›).1
    · exact ih

theorem finds_cut (x : Word) (f : Formula) (t k : Nat) (h : k < t)
    (a : f.all (safe k x) = true) : low [] (findCut x f t) := by
  induction t with
  | zero => omega
  | succ t ih =>
    rw [findCut]
    split
    · exact (simultaneous _ _ _ ‹_›).2
    · rename_i e
      have : k ≠ t := by rintro rfl; contradiction
      exact ih (by omega)

theorem cut_cost (x : Word) (f : Formula) (t : Nat) : unary (findCut x f t) ≤ unary f := by
  have filt (k : Nat) (g : Formula) : unary (residual k x g) ≤ unary g := by
    induction g with
    | nil => exact Nat.le_refl _
    | cons c g ih =>
      unfold residual at *
      rw [List.filter_cons,unary_cons]
      split
      · rw [unary_cons]; omega
      · omega
  induction t with
  | zero => exact Nat.le_refl _
  | succ t ih =>
    rw [findCut]
    split
    · exact filt _ _
    · exact ih

theorem two_colors (i : Nat) (b : Bool) : safe 2 stripe (block i b) = true := by
  have a : 2 ≤ 3*i+2 := by omega
  have d : 2 ≤ 3*i+3 := by omega
  have u : (3*i+2)%2 = 0 ∨ (3*i+3)%2 = 0 := by omega
  have v : (3*i+2)%2 ≠ 0 ∨ (3*i+3)%2 ≠ 0 := by omega
  cases b
  · rcases v with h|h <;> simp [safe,covered,block,stripe,a,d,h] <;> omega
  · rcases u with h|h <;> simp [safe,covered,block,stripe,a,d,h]

theorem all_blocks (n : Nat) : (difficult n).all (safe 2 stripe) = true := by
  induction n with
  | zero => decide
  | succ n ih => simp [difficult,two_colors,ih]

def peeled (f : Formula) := findCut stripe f (unary f + 1)

theorem peel_blocks (n : Nat) : guards (peeled (difficult n)) = [] := by
  have e := finds_cut stripe _ (unary (difficult n)+1) 2
    (by rw [formula_cost]; omega) (all_blocks n)
  exact List.eq_nil_of_length_eq_zero (Nat.eq_zero_of_le_zero (near_optimal _ [] e))

end Basin418

#print axioms Basin418.simultaneous
#print axioms Basin418.cut_exact
#print axioms Basin418.finds_cut
#print axioms Basin418.cut_cost
#print axioms Basin418.two_colors
#print axioms Basin418.all_blocks
#print axioms Basin418.peel_blocks
