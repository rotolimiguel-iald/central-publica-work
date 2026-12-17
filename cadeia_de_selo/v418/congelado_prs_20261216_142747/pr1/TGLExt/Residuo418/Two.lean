import TGLExt.Residuo418.Fold
import TGLExt.Residuo418.Cases
/- Two families with a common inconsistent binary suffix. The selector
   picks the first variable of each triple, most recent block first. -/
set_option autoImplicit false
set_option maxHeartbeats 2400000
namespace Basin418
open Exist418

def groups (b : Bool) : Nat → Formula
  | 0 => conflict
  | n+1 => block n true :: (if b then [block n false] else []) ++ groups b n

def select : Nat → List Nat
  | 0 => []
  | n+1 => (3*n+2)::select n

def tailPair (n : Nat) (b : Bool) : Clause := [(3*n+3,b),(3*n+4,b)]

def high (p : Formula) (n : Nat) : Prop := ∀ c ∈ p, ∀ x ∈ c, 3*n+2 ≤ x.1

theorem down (p : Formula) (n : Nat) (h : high p (n+1)) : high p n := by
  intro c hc x hx
  have e := h c hc x hx
  omega

theorem more (p : Formula) (n : Nat) (h : high p (n+1)) (s : Bool) :
    high (p ++ [tailPair n s]) n := by
  intro c hc x hx
  rcases List.mem_append.mp hc with e|e
  · exact down _ _ h _ e _ hx
  · obtain rfl := List.mem_singleton.mp e
    simp [tailPair] at hx
    rcases hx with rfl|rfl <;> simp <;> omega

theorem subset_blocks (b : Bool) (n : Nat) : groups b n ⊆ difficult n := by
  induction n with
  | zero => exact fun _ h => h
  | succ n ih =>
    intro c hc
    cases b <;> simp [groups,difficult] at hc ⊢
    · rcases hc with h|h
      · exact Or.inl h
      · exact Or.inr (Or.inr (ih h))
    · rcases hc with h|h|h
      · exact Or.inl h
      · exact Or.inr (Or.inl h)
      · exact Or.inr (Or.inr (ih h))

theorem untouched (f : Formula) (i : Nat) (b : Bool)
    (a : ∀ c ∈ f, ∀ p ∈ c, p.1 ≠ i) : fixAt i b f = f := by
  have e : f.filter (fun c => !(hit i b c)) = f := by
    apply List.filter_eq_self.mpr
    intro c hc
    have m : (i,b) ∉ c := fun hm => a c hc _ hm rfl
    simp [hit,m]
  unfold fixAt
  rw [e]
  conv => rhs; rw [← List.map_id f]
  apply List.map_congr_left
  intro c hc
  apply List.filter_eq_self.mpr
  intro p hp
  simp [a c hc p hp]

theorem untouched_sign (f : Formula) (v : Word)
    (a : ∀ c ∈ f, ∀ p ∈ c, v p.1 = true) : recolor v f = f := by
  conv => rhs; rw [← List.map_id f]
  apply List.map_congr_left
  intro c hc
  change c.map (paint v) = c
  conv => rhs; rw [← List.map_id c]
  apply List.map_congr_left
  intro p hp
  simp [paint,a c hc p hp]

theorem sides (p : Formula) (n : Nat) (h : high p (n+1)) (b s : Bool) :
    fixAt (3*n+2) s (p ++ groups b (n+1)) =
      (p ++ (if s then (if b then [tailPair n false] else []) else [tailPair n true])) ++
        groups b n := by
  have left : fixAt (3*n+2) s p = p := untouched _ _ _ (by
    intro c hc x hx
    have := h c hc x hx
    omega)
  have right : fixAt (3*n+2) s (groups b n) = groups b n := untouched _ _ _ (by
    intro c hc x hx
    exact Nat.ne_of_lt (small_indices n c (subset_blocks b n hc) x hx))
  have app (g q : Formula) : fixAt (3*n+2) s (g++q) =
      fixAt (3*n+2) s g ++ fixAt (3*n+2) s q := by simp [fixAt]
  have e : groups b (n+1) =
      (block n true :: (if b then [block n false] else [])) ++ groups b n := by rfl
  rw [e,app,app,left,right,List.append_assoc]
  cases b <;> cases s <;> simp [fixAt,block,tailPair,cut,hit]

theorem pair_step (p : Formula) (n : Nat) (h : high p (n+1)) :
    matchPair (3*n+2) (p ++ groups true (n+1)) := by
  let v : Word := fun j => !(j == 3*n+3 || j == 3*n+4)
  have l : recolor v p = p := untouched_sign _ _ (by
    intro c hc x hx
    have := h c hc x hx
    simp [v]; omega)
  have r : recolor v (groups true n) = groups true n := untouched_sign _ _ (by
    intro c hc x hx
    have := small_indices n c (subset_blocks true n hc) x hx
    simp [v]; omega)
  have t : recolor v [tailPair n true] = [tailPair n false] := by
    simp [v,recolor,paint,tailPair]
  have app (g q : Formula) : recolor v (g++q) = recolor v g ++ recolor v q := List.map_append
  unfold matchPair
  rw [sides _ _ h,sides _ _ h]
  change orient (p ++ [tailPair n true] ++ groups true n) =
    orient (p ++ [tailPair n false] ++ groups true n)
  rw [← orient_invariant v (p ++ [tailPair n true] ++ groups true n),app,app,l,r,t]

theorem plain_step (p : Formula) (n : Nat) (h : high p (n+1)) :
    ¬ matchPair (3*n+2) (p ++ groups false (n+1)) := by
  intro a
  unfold matchPair at a
  rw [sides _ _ h,sides _ _ h] at a
  have u := congrArg List.length a
  simp [orient,recolor] at u

theorem paired_nodes (leaf : Formula → Bool) (n : Nat) (p : Formula) (h : high p n) :
    (folded leaf (select n) (p ++ groups true n)).nodes = n+1 := by
  induction n generalizing p with
  | zero => rfl
  | succ n ih =>
    have m := pair_step p n h
    unfold matchPair at m
    simp only [select,folded,if_pos m,oneChild]
    rw [sides p n h true false]
    exact congrArg Nat.succ (ih _ (more _ _ h true))

theorem plain_nodes (leaf : Formula → Bool) (n : Nat) (p : Formula) (h : high p n) :
    (folded leaf (select n) (p ++ groups false n)).nodes + 1 = 2^(n+1) := by
  induction n generalizing p with
  | zero => rfl
  | succ n ih =>
    have m := plain_step p n h
    unfold matchPair at m
    simp only [select,folded,if_neg m,bothChildren]
    rw [sides p n h false false,sides p n h false true,Nat.pow_succ _ (n+1)]
    simp only [Bool.false_eq_true,if_true,if_false,List.append_nil]
    have a := ih _ (more p n h true)
    have b := ih _ (down p n h)
    omega

end Basin418

#print axioms Basin418.down
#print axioms Basin418.more
#print axioms Basin418.subset_blocks
#print axioms Basin418.untouched
#print axioms Basin418.untouched_sign
#print axioms Basin418.sides
#print axioms Basin418.pair_step
#print axioms Basin418.plain_step
#print axioms Basin418.paired_nodes
#print axioms Basin418.plain_nodes
