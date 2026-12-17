import TGLExt.Existencia418.AllOrders

/- Width exactly three. The extra port appears with both signs.
   The old n letters alone already force a wide first relevant table. -/
set_option autoImplicit false
namespace Exist418
def mark (n : Nat) (c : Clause) : Clause := (n,c.head? == some (0,false)) :: c
def triples (n : Nat) := (dense n).map (mark n)

theorem triples_sat (n : Nat) : finiteSAT (triples n) := by
  rw [← finite_iff,answer_iff]
  refine ⟨fun _ => false,?_⟩
  intro c hc
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hc
  obtain ⟨i,_,h⟩ := List.mem_flatMap.mp ha
  obtain ⟨j,_,rfl⟩ := List.mem_map.mp h
  simp [litOK,mark,arc]

theorem triples_width (n : Nat) : ∀ c ∈ triples n, c.length = 3 := by
  intro c hc
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hc
  obtain ⟨i,_,h⟩ := List.mem_flatMap.mp ha
  obtain ⟨j,_,rfl⟩ := List.mem_map.mp h
  rfl

theorem triples_size (n : Nat) : unary (triples n) ≤ n*n*(3*n+2) := by
  unfold unary
  apply Nat.le_trans (sum_bounded _ (3*n+2) (by
    intro z hz
    obtain ⟨c,hc,rfl⟩ := List.mem_map.mp hz
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hc
    obtain ⟨i,hi,h⟩ := List.mem_flatMap.mp ha
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp h
    have a := List.mem_range.mp hi
    have b := List.mem_range.mp (List.mem_of_mem_erase hj)
    simp only [mark,arc,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil]
    omega))
  rw [List.length_map,triples,List.length_map]
  exact Nat.mul_le_mul_right _ (dense_len n)

theorem triples_clique (n : Nat) : clique n (triples n) := by
  intro i hi j hj ne
  obtain ⟨c,hc,a,b⟩ := dense_clique n i hi j hj ne
  refine ⟨mark n c,List.mem_map.mpr ⟨c,hc,rfl⟩,?_,?_⟩
  · exact List.mem_cons_of_mem _ a
  · exact List.mem_cons_of_mem _ b

theorem triples_obstruction (n : Nat) (hn : 2 ≤ n) :
    (∃ c ∈ triples n, 2 < c.length) ∧ 2^(n-1) ≤ pairedCost (triples n) := by
  have h := triples_clique n
  obtain ⟨c,hc,h0,_⟩ := h 0 (by omega) 1 (by omega) (by decide)
  refine ⟨⟨c,hc,by rw [triples_width n c hc]; decide⟩,?_⟩
  apply Nat.le_trans _ (cost_floor _)
  apply all_orders _ _ _ (complete_db _ _ h)
  obtain ⟨p,hp,he⟩ := List.mem_map.mp h0
  have t := bound_index _ _ hc p hp
  have q : 0 ∈ down (unary (triples n)) := (down_mem _ _).mpr (by omega)
  refine ⟨0,?_,by omega⟩
  let s := down (unary (triples n))
  change 0 ∈ choose s s.reverse _
  rcases choice_member s s.reverse ((triples n).map encode) with e|e
  · rw [e]; exact q
  · rw [e,List.mem_reverse]; exact q

end Exist418

#print axioms Exist418.triples_sat
#print axioms Exist418.triples_width
#print axioms Exist418.triples_size
#print axioms Exist418.triples_clique
#print axioms Exist418.triples_obstruction
