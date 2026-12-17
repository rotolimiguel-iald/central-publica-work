import TGLExt.Compressao418.WeightedLayers
import Mathlib.Data.Fintype.Powerset

/-!
# The concrete truncated Boolean lattice for the weighted layer inequality
The degree bounds and both incidence counts are proved by explicit bijections.
They are not additional hypotheses of subset_nonneg.
-/
set_option autoImplicit false
set_option maxHeartbeats 700000
namespace TGLExt.WeightedLayers

abbrev Node (t d : ℕ) := {s : Finset (Fin t) // s.card ≤ d}
variable {t d : ℕ}

def level (s : Node t d) : ℕ := s.val.card

def children (s : Node t d) : Finset (Node t d) :=
  Finset.univ.filter fun y => ∃ i : Fin t, i ∉ s.val ∧ insert i s.val = y.val

theorem mem_children (s y : Node t d) :
    y ∈ children s ↔ ∃ i : Fin t, i ∉ s.val ∧ insert i s.val = y.val := by
  simp only [children, Finset.mem_filter, Finset.mem_univ, true_and]

theorem one_level (s y : Node t d) (h : y ∈ children s) :
    level y = level s + 1 := by
  obtain ⟨i,hi,he⟩ := (mem_children s y).mp h
  unfold level
  rw [← he, Finset.card_insert_of_notMem hi]

theorem child_count (s : Node t d) :
    (children s).card = if level s < d then t - level s else 0 := by
  by_cases hs : level s < d
  · rw [if_pos hs]
    have card : s.valᶜ.card = t - level s := by
      rw [Finset.card_compl, Fintype.card_fin]; rfl
    rw [← card]
    symm
    let addOne : ∀ i ∈ s.valᶜ, Node t d := fun i hi =>
      ⟨insert i s.val, by
        rw [Finset.card_insert_of_notMem (Finset.mem_compl.mp hi)]
        exact hs⟩
    refine Finset.card_bij addOne ?_ ?_ ?_
    · intro i hi
      exact (mem_children _ _).mpr ⟨i, Finset.mem_compl.mp hi, rfl⟩
    · intro i hi j _ he
      have e : insert i s.val = insert j s.val := congrArg Subtype.val he
      have h : i ∈ insert j s.val := e ▸ Finset.mem_insert_self i s.val
      exact (Finset.mem_insert.mp h).resolve_right (Finset.mem_compl.mp hi)
    · intro y hy
      obtain ⟨i,hi,e⟩ := (mem_children s y).mp hy
      exact ⟨i, Finset.mem_compl.mpr hi, Subtype.ext e⟩
  · rw [if_neg hs, Finset.card_eq_zero, Finset.eq_empty_iff_forall_notMem]
    intro y hy
    have h := one_level s y hy
    have hle : level y ≤ d := y.property
    omega

theorem parent_count (s : Node t d) : (parents children s).card = level s := by
  let dropOne : ∀ i ∈ s.val, Node t d := fun i _ =>
    ⟨s.val.erase i, (Finset.card_le_card (Finset.erase_subset i s.val)).trans s.property⟩
  symm
  unfold level
  refine Finset.card_bij dropOne ?_ ?_ ?_
  · intro i hi
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, (mem_children _ _).mpr ?_⟩
    exact ⟨i, Finset.notMem_erase i s.val, Finset.insert_erase hi⟩
  · intro i hi j _ he
    have e : s.val.erase i = s.val.erase j := congrArg Subtype.val he
    by_contra ne
    have mem : i ∈ s.val.erase j := Finset.mem_erase.mpr ⟨ne,hi⟩
    rw [← e] at mem
    exact Finset.notMem_erase i s.val mem
  · intro y hy
    obtain ⟨i,hi,e⟩ := (mem_children y s).mp (Finset.mem_filter.mp hy).2
    refine ⟨i, ?_, Subtype.ext ?_⟩
    · rw [← e]
      exact Finset.mem_insert_self _ _
    · change s.val.erase i = y.val
      rw [← e, Finset.erase_insert hi]

theorem subset_nonneg (ht : 4 * (d + 1) ≤ t) (u : Node t d → ℚ) :
    0 ≤ block t level children u :=
  layer_nonneg ht level children u (fun i => i.property) one_level child_count parent_count

theorem subset_lower_nonpos (ht : 4 * (d + 1) ≤ t) (u : Node t d → ℚ)
    (L c : ℚ) (hc : 0 < c) (bridge : block t level children u = -c * L) : L ≤ 0 :=
  lower_nonpos ht level children u (fun i => i.property) one_level child_count parent_count
    L c hc bridge

end TGLExt.WeightedLayers

#print axioms TGLExt.WeightedLayers.mem_children
#print axioms TGLExt.WeightedLayers.one_level
#print axioms TGLExt.WeightedLayers.child_count
#print axioms TGLExt.WeightedLayers.parent_count
#print axioms TGLExt.WeightedLayers.subset_nonneg
#print axioms TGLExt.WeightedLayers.subset_lower_nonpos

