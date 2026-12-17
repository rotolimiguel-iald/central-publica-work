import Mathlib.Data.Finset.Card
/-! A counting certificate for overlapping NAE triples. No parity
    substitution, permutation search, or enumeration of Boolean words. -/
set_option autoImplicit false
namespace Affine418
abbrev Triple := Nat × Nat × Nat
abbrev Edge := Nat × Nat
abbrev Color := Nat → Bool

def edges (t : Triple) : List Edge :=
  [(t.1,t.2.1),(t.1,t.2.2),(t.2.1,t.2.2)]
def different (x : Color) (e : Edge) : Bool := x e.1 != x e.2
def nae (x : Color) (t : Triple) : Bool :=
  (x t.1 || x t.2.1 || x t.2.2) && (!x t.1 || !x t.2.1 || !x t.2.2)

theorem two_edges (x : Color) (t : Triple) (h : nae x t = true) :
    ((edges t).filter (different x)).length = 2 := by
  unfold nae at h
  cases ha : x t.1 <;> cases hb : x t.2.1 <;> cases hc : x t.2.2 <;>
    simp [ha,hb,hc,edges,different] at *

theorem demanded (x : Color) (ts : List Triple) (h : ∀ t ∈ ts, nae x t = true) :
    ((ts.flatMap edges).filter (different x)).length = 2*ts.length := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    rw [List.flatMap_cons,List.filter_append,List.length_append,
      two_edges _ _ (h _ List.mem_cons_self),ih (fun u hu => h u (List.mem_cons_of_mem _ hu)),
      List.length_cons,Nat.mul_succ,Nat.add_comm]

def ordered (a b : Nat) : Edge := if a < b then (a,b) else (b,a)
def cross (zero one : List Nat) := zero.flatMap fun a => one.map (ordered a)

theorem cross_size (zero one : List Nat) : (cross zero one).length = zero.length * one.length := by
  induction zero with
  | nil => simp [cross]
  | cons a z ih =>
    unfold cross at *
    rw [List.flatMap_cons,List.length_append,List.length_map,ih,List.length_cons,Nat.succ_mul,Nat.add_comm]

def certificate (vs : List Nat) (ts : List Triple) : Bool :=
  let es := ts.flatMap edges
  decide es.Nodup &&
  es.all (fun e => decide (e.1 < e.2) && vs.contains e.1 && vs.contains e.2) &&
  (List.range (vs.length+1)).all (fun z => decide (z*(vs.length-z) < 2*ts.length))

theorem insufficient_pairs (vs : List Nat) (ts : List Triple)
    (h : certificate vs ts = true) (x : Color) : ¬∀ t ∈ ts, nae x t = true := by
  intro ha
  unfold certificate at h
  simp only [Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.contains_iff_mem] at h
  let z := vs.filter fun i => !(x i)
  let o := vs.filter x
  have count : z.length + o.length = vs.length := by
    unfold z o
    clear h
    induction vs with
    | nil => rfl
    | cons i vs ih =>
      cases hx : x i <;> simp only [List.filter_cons,hx,Bool.not_false,Bool.not_true,
        Bool.false_eq_true,if_true,if_false,List.length_cons] <;> omega
  let selected := (ts.flatMap edges).filter (different x)
  have sub : selected ⊆ cross z o := by
    intro e he
    obtain ⟨hm,hd⟩ := List.mem_filter.mp he
    obtain ⟨⟨hlt,hl⟩,hr⟩ := h.1.2 _ hm
    apply List.mem_flatMap.mpr
    cases hu : x e.1 <;> cases hv : x e.2
    · simp [different,hu,hv] at hd
    · exact ⟨_,List.mem_filter.mpr ⟨hl,by simp [hu]⟩,List.mem_map.mpr
        ⟨_,List.mem_filter.mpr ⟨hr,hv⟩,by simp [ordered,hlt]⟩⟩
    · exact ⟨_,List.mem_filter.mpr ⟨hr,by simp [hv]⟩,List.mem_map.mpr
        ⟨_,List.mem_filter.mpr ⟨hl,hu⟩,by simp [ordered,Nat.not_lt.mpr (Nat.le_of_lt hlt)]⟩⟩
    · simp [different,hu,hv] at hd
  have nd : selected.Nodup := h.1.1.filter _
  have small : selected.length ≤ (cross z o).length := by
    rw [← List.toFinset_card_of_nodup nd]
    have hs : selected.toFinset ⊆ (cross z o).toFinset := fun _ hx =>
      List.mem_toFinset.mpr (sub (List.mem_toFinset.mp hx))
    exact le_trans (Finset.card_le_card hs) (List.toFinset_card_le _)
  have need : selected.length = 2*ts.length := demanded x ts ha
  have limit := h.2 z.length (List.mem_range.mpr (by omega))
  rw [show vs.length-z.length = o.length by omega] at limit
  rw [need,cross_size] at small
  exact (Nat.not_lt_of_ge small) limit

def plane : List Triple :=
  [(1,2,3),(1,4,5),(1,6,7),(2,4,6),(2,5,7),(3,4,7),(3,5,6)]

theorem plane_certificate : certificate [1,2,3,4,5,6,7] plane = true := by decide

theorem plane_impossible (x : Color) : ¬∀ t ∈ plane, nae x t = true :=
  insufficient_pairs _ _ plane_certificate x

end Affine418

#print axioms Affine418.two_edges
#print axioms Affine418.demanded
#print axioms Affine418.cross_size
#print axioms Affine418.insufficient_pairs
#print axioms Affine418.plane_certificate
#print axioms Affine418.plane_impossible
