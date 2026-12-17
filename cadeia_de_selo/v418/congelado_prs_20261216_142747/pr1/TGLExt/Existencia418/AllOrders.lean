import TGLExt.Existencia418.Plan

/- Every complete co-occurrence graph forces a large *first relevant*
   table, even when the schedule starts with unused indices. -/
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace Exist418

def completeDB (n : Nat) (d : DB) : Prop :=
  ∀ a < n, ∀ b < n, a ≠ b → ∃ c ∈ d, a ∈ c.scope ∧ b ∈ c.scope

theorem complete_db (n : Nat) (f : Formula) (h : clique n f) :
    completeDB n (f.map encode) := by
  intro a ha b hb ne
  obtain ⟨c,hc,h1,h2⟩ := h _ ha _ hb ne
  exact ⟨encode c,List.mem_map.mpr ⟨c,hc,rfl⟩,h1,h2⟩

theorem complete_out (n i : Nat) (d : DB) (hi : n ≤ i) (h : completeDB n d) :
    completeDB n (step i d) := by
  intro a ha b hb ne
  obtain ⟨c,hc,h1,h2⟩ := h _ ha _ hb ne
  by_cases e : i ∈ c.scope
  · have p : c ∈ bucket i d := List.mem_filter.mpr ⟨hc,List.contains_iff_mem.mpr e⟩
    exact ⟨collect i d,List.mem_cons_self,
      (boundary_mem i a d).mpr ⟨List.mem_flatMap.mpr ⟨c,p,h1⟩,by omega⟩,
      (boundary_mem i b d).mpr ⟨List.mem_flatMap.mpr ⟨c,p,h2⟩,by omega⟩⟩
  · exact ⟨c,List.mem_cons_of_mem _ (List.mem_filter.mpr ⟨hc,by simp [e]⟩),h1,h2⟩

theorem all_orders (n : Nat) (d : DB) (s : List Nat) (h : completeDB n d)
    (schedule_live : ∃ j ∈ s, j < n) : 2^(n-1) ≤ volume s d := by
  induction s generalizing d with
  | nil => simp at schedule_live
  | cons i s ih =>
    rw [volume]
    by_cases hi : i < n
    · have ei := List.mem_range.mpr hi
      have nd : (List.range n).Nodup := List.nodup_range
      have t := subset_len ((List.range n).erase i) (boundary i d) (nd.erase _) (by
        intro j hj
        obtain ⟨ne,hj'⟩ := nd.mem_erase_iff.mp hj
        obtain ⟨c,hc,a,b⟩ := h i hi j (List.mem_range.mp hj') (Ne.symm ne)
        apply (boundary_mem _ _ _).mpr
        refine ⟨List.mem_flatMap.mpr ⟨c,?_,b⟩,ne⟩
        exact List.mem_filter.mpr ⟨hc,List.contains_iff_mem.mpr a⟩)
      rw [List.length_erase_of_mem ei,List.length_range] at t
      rw [count,keys_count]
      exact Nat.le_trans (Nat.pow_le_pow_right (by decide : 0<2) t) (Nat.le_add_right _ _)
    · obtain ⟨j,hj,lt⟩ := schedule_live
      have g := complete_out n i d (by omega) h
      have hm := (List.mem_cons.mp hj).resolve_left (by omega)
      exact Nat.le_trans (ih _ g ⟨j,hm,lt⟩) (Nat.le_add_left _ _)

theorem cost_floor (f : Formula) :
    volume (both f) (f.map encode) ≤ pairedCost f := by
  exact Nat.le_trans (pays_volume _ _)
    (Nat.le_trans (Nat.le_add_left _ _) (Nat.le_add_left _ _))

theorem paired_exponential (n : Nat) (h : 2 ≤ n) :
    finiteSAT (dense n) ∧ unary (dense n) ≤ n*n*(2*n+1) ∧
    2^(n-1) ≤ pairedCost (dense n) := by
  refine ⟨(finite_iff _).mp (dense_sat n),dense_size n,?_⟩
  have a := dense_clique n
  apply Nat.le_trans _ (cost_floor _)
  apply all_orders _ _ _ (complete_db _ _ a)
  obtain ⟨c,hc,h0,_⟩ := a 0 (by omega) 1 (by omega) (by decide)
  obtain ⟨p,hp,he⟩ := List.mem_map.mp h0
  have t := bound_index _ _ hc p hp
  have q : 0 ∈ down (unary (dense n)) := (down_mem _ _).mpr (by omega)
  refine ⟨0,?_,by omega⟩
  let s := down (unary (dense n))
  change 0 ∈ choose s s.reverse _
  rcases choice_member s s.reverse ((dense n).map encode) with e|e
  · rw [e]; exact q
  · rw [e,List.mem_reverse]; exact q

end Exist418

#print axioms Exist418.complete_db
#print axioms Exist418.complete_out
#print axioms Exist418.all_orders
#print axioms Exist418.cost_floor
#print axioms Exist418.paired_exponential
