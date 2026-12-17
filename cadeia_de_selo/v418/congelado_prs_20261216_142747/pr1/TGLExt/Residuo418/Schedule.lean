import TGLExt.Residuo418.Reader
import TGLExt.Residuo418.Two
set_option autoImplicit false
set_option maxHeartbeats 2400000
namespace Basin418
open Exist418

theorem old_heads (b : Bool) (n : Nat) (i : Nat) (h : i ∈ heads (groups b n)) : i < 3*n+2 := by
  induction n with
  | zero => simp [groups,conflict,heads] at h
  | succ n ih =>
    cases b <;> simp [groups,block,heads] at h
    · rcases h with rfl|e
      · omega
      · have := ih e; omega
    · rcases h with rfl|e
      · omega
      · have := ih e; omega

theorem thin_groups (b : Bool) (n : Nat) : thin (heads (groups b n)) = select n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have e : 3*n+2 ∉ heads (groups b n) := fun h => Nat.lt_irrefl _ (old_heads _ _ _ h)
    cases b <;> simp [groups,heads,block,thin,select,e,ih]

theorem delete_first (g : List Nat) (c : Clause) (i : Nat) (s : Bool)
    (r : i ∈ g) (h : c.length ≤ 2) : (cut g ((i,s)::c)).length ≤ 2 := by
  have e : cut g ((i,s)::c) = cut g c := by simp [cut,r]
  rw [e]
  exact Nat.le_trans (List.length_filter_le _ _) h

theorem order_cover (b : Bool) (n : Nat) (g : List Nat) (hg : select n ⊆ g) :
    low g (groups b n) := by
  induction n with
  | zero =>
    intro c hc
    apply Nat.le_trans (List.length_filter_le _ _)
    change c ∈ conflict at hc
    simp [conflict] at hc
    rcases hc with rfl|rfl|rfl|rfl <;> decide
  | succ n ih =>
    have self : 3*n+2 ∈ g := hg List.mem_cons_self
    have e := ih (fun _ h => hg (List.mem_cons_of_mem _ h))
    have bl (s : Bool) : (cut g (block n s)).length ≤ 2 :=
      delete_first _ _ _ s self (Nat.le_refl _)
    intro c hc
    cases b <;> simp [groups] at hc
    · rcases hc with rfl|h
      · exact bl _
      · exact e _ h
    · rcases hc with rfl|rfl|h
      · exact bl _
      · exact bl _
      · exact e _ h

theorem automatic_order (b : Bool) (n : Nat) : plan (groups b n) = select n := by
  have a : binary (dropVars (select n) (groups b n)) = true := by
    apply (is_binary _).mpr
    intro c hc
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
    exact order_cover b n _ (fun _ h => h) _ hd
  simp [plan,thin_groups,a]

theorem count_twins (n : Nat) :
    (prism (groups true n)).nodes = n+1 ∧
    (prism (groups false n)).nodes + 1 = 2^(n+1) := by
  simp only [prism,automatic_order]
  exact ⟨paired_nodes _ n [] (by simp [high]),plain_nodes _ n [] (by simp [high])⟩

theorem size_plain (n : Nat) : 2*unary (groups false n) = 9*n*n+17*n+32 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change 2*unary (block n true :: groups false n) = _
    rw [unary_cons]
    simp only [block,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil]
    nlinarith

end Basin418

#print axioms Basin418.old_heads
#print axioms Basin418.thin_groups
#print axioms Basin418.delete_first
#print axioms Basin418.order_cover
#print axioms Basin418.automatic_order
#print axioms Basin418.count_twins
#print axioms Basin418.size_plain
