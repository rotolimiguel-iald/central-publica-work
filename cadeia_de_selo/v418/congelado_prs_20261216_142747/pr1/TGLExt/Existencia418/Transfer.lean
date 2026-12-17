import TGLExt.Existencia418.Reflect
import TGLExt.Existencia418.Plan
set_option autoImplicit false
set_option maxHeartbeats 2200000
namespace Exist418

/- Extend the reflection of [0,m] by identity off the interval. -/
def inv (m j : Nat) := if j ≤ m then m-j else j

theorem inv_cancel (m i : Nat) : inv m (inv m i) = i := by
  unfold inv
  split
  · split <;> omega
  · rfl

theorem inv_eq (m i j : Nat) : inv m i = inv m j ↔ i=j := by
  constructor
  · intro h
    have g := congrArg (inv m) h
    rwa [inv_cancel,inv_cancel] at g
  · intro e; rw [e]

theorem inv_contains (m i : Nat) (s : List Nat) :
    (s.map (inv m)).contains (inv m i) = s.contains i := by
  apply Bool.eq_iff_iff.mpr
  simp [List.mem_map,inv_eq]

theorem uniq_map (m : Nat) (s : List Nat) :
    uniq (s.map (inv m)) = (uniq s).map (inv m) := by
  induction s with
  | nil => rfl
  | cons j s ih =>
    rw [List.map_cons,uniq,inv_contains,ih,uniq]
    split <;> rfl

def flipRow (m : Nat) (c : Factor) : Factor := ⟨c.scope.map (inv m),[],false⟩
def flipDB (m : Nat) (d : DB) := d.map (flipRow m)

theorem flip_support (m : Nat) (d : DB) :
    support (flipDB m d) = (support d).map (inv m) := by
  induction d with
  | nil => rfl
  | cons c d ih =>
    change c.scope.map (inv m) ++ support (flipDB m d) = (c.scope ++ support d).map (inv m)
    rw [List.map_append,ih]

theorem flip_parts (m i : Nat) (d : DB) :
    bucket (inv m i) (flipDB m d) = flipDB m (bucket i d) ∧
    rest (inv m i) (flipDB m d) = flipDB m (rest i d) := by
  induction d with
  | nil => exact ⟨rfl,rfl⟩
  | cons c d ih =>
    unfold bucket rest flipDB at *
    cases h : c.scope.contains i <;>
      simp only [List.map_cons,List.filter_cons,
        show (flipRow m c).scope = c.scope.map (inv m) from rfl,inv_contains,h,
        Bool.not_false,Bool.not_true,Bool.false_eq_true,if_false,if_true,ih.1,ih.2,and_self]

theorem flip_filter (m i : Nat) (s : List Nat) :
    (s.map (inv m)).filter (fun j => j != inv m i) = (s.filter (· != i)).map (inv m) := by
  induction s with
  | nil => rfl
  | cons j s ih =>
    simp only [List.map_cons,List.filter_cons,ih,bne_iff_ne,ne_eq,inv_eq]
    split <;> rfl

theorem flip_boundary (m i : Nat) (d : DB) :
    boundary (inv m i) (flipDB m d) = (boundary i d).map (inv m) := by
  rw [boundary,(flip_parts _ _ _).1,flip_support,flip_filter,uniq_map]
  rfl

theorem flip_estimate (m : Nat) (s : List Nat) (d : DB) :
    estimate (s.map (inv m)) (flipDB m d) = estimate s d := by
  induction s generalizing d with
  | nil => rfl
  | cons i s ih =>
    have e : dry (inv m i) (flipDB m d) = flipDB m (dry i d) := by
      rw [dry,flip_boundary,(flip_parts _ _ _).2]
      rfl
    rw [List.map_cons,estimate,e,ih,flip_boundary,List.length_map,estimate]

theorem flip_input (m : Nat) (f : Formula) (h : ∀ c ∈ f, ∀ p ∈ c, p.1 ≤ m) :
    skeleton ((mirror m f).map encode) = flipDB m (skeleton (f.map encode)) := by
  simp only [skeleton,mirror,flipDB,List.map_map]
  apply List.map_congr_left
  intro c hc
  simp only [Function.comp_apply,blank,encode,flipRow,List.map_map]
  congr 1
  apply List.map_congr_left
  intro p hp
  simp [inv,h c hc p hp]

theorem down_as_range (k : Nat) : down k = (List.range k).reverse := by
  induction k with
  | zero => rfl
  | succ k ih => simp [down,ih,List.range_succ]

theorem ascending (m : Nat) : (down (m+1)).map (inv m) = List.range (m+1) := by
  rw [down_as_range]
  apply List.ext_getElem
  · simp
  · intro j hj h
    rw [List.getElem_map,List.getElem_reverse,List.getElem_range,List.getElem_range,
      List.length_range]
    simp only [List.length_range] at h
    unfold inv
    split <;> omega

theorem active_transfer (n : Nat) :
    volume (List.range (3*n+1)) ((newLabels n).map encode) ≤ 10*n+1 := by
  rw [← forecast,← relabel,flip_input _ _ (local_bound n),← ascending,flip_estimate,forecast]
  exact (same_chain n).2.1

theorem spent (s : List Nat) (d : DB) (empty : ∀ j, j ∉ support d) :
    volume s d = s.length := by
  induction s generalizing d with
  | nil => rfl
  | cons i s ih =>
    have none : boundary i d = [] := by
      apply List.eq_nil_iff_forall_not_mem.mpr
      intro j hj
      obtain ⟨c,hc,hj'⟩ := List.mem_flatMap.mp ((boundary_mem _ _ _).mp hj).1
      exact empty j (List.mem_flatMap.mpr ⟨c,(List.mem_filter.mp hc).1,hj'⟩)
    rw [volume,ih _ (fun j hj => empty j (removed _ _ _ hj).1),count,none,keys_count]
    simp [Nat.add_comm]

theorem padding (s t : List Nat) (d : DB) (covers : ∀ j ∈ support d, j ∈ s) :
    volume (s++t) d = volume s d + t.length := by
  induction s generalizing d with
  | nil =>
    rw [List.nil_append,volume,Nat.zero_add]
    exact spent t d (fun j hj => List.not_mem_nil (covers j hj))
  | cons i s ih =>
    have e : ∀ j ∈ support (step i d), j ∈ s := by
      intro j hj
      have a := removed _ _ _ hj
      exact (List.mem_cons.mp (covers j a.1)).resolve_left a.2
    rw [List.cons_append,volume,ih _ e,volume,Nat.add_assoc]

theorem padded_transfer (n : Nat) :
    volume (down (unary (newLabels n))).reverse ((newLabels n).map encode) ≤
      10*n+1 + (unary (newLabels n)-(3*n+1)) := by
  have a : 3*n < unary (newLabels n) := by
    have q := bound_index (newLabels n) [(3*n-0,true)] List.mem_cons_self
      (3*n-0,true) List.mem_cons_self
    simpa using q
  have c : ∀ j ∈ support ((newLabels n).map encode), j ∈ List.range (3*n+1) := by
    intro j hj
    rw [← relabel] at hj
    obtain ⟨r,hr,hj⟩ := List.mem_flatMap.mp hj
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hr
    obtain ⟨z,_,rfl⟩ := List.mem_map.mp hl
    obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hj
    obtain ⟨q,_,rfl⟩ := List.mem_map.mp hp
    apply List.mem_range.mpr
    change 3*n-q.1 < 3*n+1
    omega
  let k := unary (newLabels n)-(3*n+1)
  have e : unary (newLabels n) = 3*n+1+k := by unfold k; omega
  rw [down_as_range,List.reverse_reverse,e,List.range_add,padding _ _ _ c,List.length_map,
    List.length_range]
  have g := active_transfer n
  omega

theorem planned_chain (n : Nat) :
    pairedCost (newLabels n) ≤ pairedPoly (unary (newLabels n))
      (10*n+1 + (unary (newLabels n)-(3*n+1))) :=
  paired_cost _ _ (Nat.le_trans (Nat.min_le_right _ _) (padded_transfer _))

end Exist418

#print axioms Exist418.inv_cancel
#print axioms Exist418.inv_eq
#print axioms Exist418.inv_contains
#print axioms Exist418.uniq_map
#print axioms Exist418.flip_support
#print axioms Exist418.flip_parts
#print axioms Exist418.flip_filter
#print axioms Exist418.flip_boundary
#print axioms Exist418.flip_estimate
#print axioms Exist418.flip_input
#print axioms Exist418.down_as_range
#print axioms Exist418.ascending
#print axioms Exist418.active_transfer
#print axioms Exist418.spent
#print axioms Exist418.padding
#print axioms Exist418.padded_transfer
#print axioms Exist418.planned_chain
