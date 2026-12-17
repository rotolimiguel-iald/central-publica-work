import TGLExt.Existencia418.Charge

/- Lower bound on local table generation, independent of the order.
   This applies to explicit tables only. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Exist418

theorem subset_len (a b : List Nat) (nd : a.Nodup) (sub : ∀ i ∈ a, i ∈ b) :
    a.length ≤ b.length := by
  induction a generalizing b with
  | nil => exact Nat.zero_le _
  | cons j a ih =>
    obtain ⟨hn,ha⟩ := List.nodup_cons.mp nd
    have hj := sub j (by simp)
    have t := ih (b.erase j) ha (by
      intro i hi
      have ne : i ≠ j := by intro eq; subst i; exact hn hi
      exact (List.mem_erase_of_ne ne).mpr (sub i (by simp [hi])))
    rw [List.length_erase_of_mem hj] at t
    have l : 0 < b.length := List.length_pos_of_mem hj
    rw [List.length_cons]
    omega

def clique (n : Nat) (f : Formula) : Prop :=
  ∀ i < n, ∀ j < n, i ≠ j → ∃ c ∈ f, i ∈ c.map Prod.fst ∧ j ∈ c.map Prod.fst

theorem complete_width (n i : Nat) (f : Formula) (hi : i < n) (h : clique n f) :
    n-1 ≤ (boundary i (f.map encode)).length := by
  have ei := List.mem_range.mpr hi
  have nd : (List.range n).Nodup := List.nodup_range
  have g := subset_len ((List.range n).erase i) (boundary i (f.map encode)) (nd.erase _) (by
    intro j hj
    obtain ⟨ne,hj'⟩ := nd.mem_erase_iff.mp hj
    obtain ⟨c,hc,a,b⟩ := h i hi j (List.mem_range.mp hj') (Ne.symm ne)
    apply (boundary_mem _ _ _).mpr
    refine ⟨List.mem_flatMap.mpr ⟨encode c,?_,b⟩,ne⟩
    exact List.mem_filter.mpr ⟨List.mem_map.mpr ⟨c,hc,rfl⟩,List.contains_iff_mem.mpr a⟩)
  rwa [List.length_erase_of_mem ei,List.length_range] at g

theorem every_first_pivot (n i : Nat) (s : List Nat) (f : Formula) (hi : i < n)
    (h : clique n f) : 2^(n-1) ≤ bill (i::s) (f.map encode) := by
  apply Nat.le_trans _ (pays_volume _ _)
  rw [volume,count,keys_count]
  exact Nat.le_trans (Nat.pow_le_pow_right (by decide : 0<2) (complete_width n i f hi h))
    (Nat.le_add_right _ _)

def arc (i j : Nat) : Clause := [(i,false),(j,true)]
def dense (n : Nat) : Formula :=
  (List.range n).flatMap fun i => ((List.range n).erase i).map (arc i)

theorem dense_clique (n : Nat) : clique n (dense n) := by
  intro i hi j hj ne
  refine ⟨arc i j, ?_, by simp [arc], by simp [arc]⟩
  exact List.mem_flatMap.mpr ⟨i,List.mem_range.mpr hi,List.mem_map.mpr
    ⟨j,(List.mem_erase_of_ne (Ne.symm ne)).mpr (List.mem_range.mpr hj),rfl⟩⟩

theorem dense_sat (n : Nat) : answer (dense n) = true := by
  apply (answer_iff _).mpr
  refine ⟨fun _ => false, ?_⟩
  intro c hc
  obtain ⟨i,_,h⟩ := List.mem_flatMap.mp hc
  obtain ⟨j,_,rfl⟩ := List.mem_map.mp h
  rfl

theorem sum_bounded (l : List Nat) (m : Nat) (h : ∀ z ∈ l, z ≤ m) :
    l.sum ≤ l.length * m := by
  induction l with
  | nil => simp
  | cons z l ih =>
    have a := ih (fun i hi => h i (by simp [hi]))
    have b := h z (by simp)
    rw [List.sum_cons,List.length_cons,Nat.succ_mul]
    omega

theorem dense_len (n : Nat) : (dense n).length ≤ n*n := by
  rw [dense,List.length_flatMap]
  apply Nat.le_trans (sum_bounded _ n (by
    intro z hz
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hz
    rw [List.length_map,List.length_erase_of_mem hi,List.length_range]
    omega))
  simp

theorem dense_size (n : Nat) : unary (dense n) ≤ n*n*(2*n+1) := by
  unfold unary
  apply Nat.le_trans (sum_bounded _ (2*n+1) (by
    intro z hz
    obtain ⟨c,hc,rfl⟩ := List.mem_map.mp hz
    obtain ⟨i,hi,h⟩ := List.mem_flatMap.mp hc
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp h
    have a := List.mem_range.mp hi
    have b := List.mem_range.mp (List.mem_of_mem_erase hj)
    simp only [arc,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil]
    omega))
  rw [List.length_map]
  exact Nat.mul_le_mul_right _ (dense_len n)

theorem dense_actual (n : Nat) (h : 2 ≤ n) : 2^(n-1) ≤ cost (dense n) := by
  have has : 0 ∈ schedule (dense n) := by
    apply (mem_uniq _ _).mpr
    obtain ⟨c,hc,ha,_⟩ := dense_clique n 0 (by omega) 1 (by omega) (by decide)
    exact List.mem_flatMap.mpr ⟨encode c,List.mem_map.mpr ⟨c,hc,rfl⟩,ha⟩
  have lim : ∀ i ∈ schedule (dense n), i < n := by
    intro j hj
    obtain ⟨c,hc,ha⟩ := List.mem_flatMap.mp ((mem_uniq _ _).mp hj)
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
    obtain ⟨i,hi,ht⟩ := List.mem_flatMap.mp hl
    obtain ⟨k,hk,rfl⟩ := List.mem_map.mp ht
    have a := List.mem_range.mp hi
    have b := List.mem_range.mp (List.mem_of_mem_erase hk)
    simp [encode,arc] at ha
    omega
  unfold cost
  dsimp only
  apply Nat.le_trans _ (Nat.le_add_left _ _)
  cases e : schedule (dense n) with
  | nil => simp [e] at has
  | cons i s =>
    have hi := lim i (by simp [e])
    exact every_first_pivot n i s (dense n) hi (dense_clique n)

end Exist418

#print axioms Exist418.subset_len
#print axioms Exist418.complete_width
#print axioms Exist418.every_first_pivot
#print axioms Exist418.dense_clique
#print axioms Exist418.dense_sat
#print axioms Exist418.sum_bounded
#print axioms Exist418.dense_len
#print axioms Exist418.dense_size
#print axioms Exist418.dense_actual
