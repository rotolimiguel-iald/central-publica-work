import Mathlib.Data.Finset.Powerset

/-! The missing subsets test. The powersets occur only in the proof.
    No enumeration of them is required by capacityCheck. -/
set_option autoImplicit false
namespace Affine418

abbrev Nodes := Finset Nat
abbrev Rows := Finset Nodes

def uniform (v : Nodes) (k : Nat) (f : Rows) : Prop := ∀ c ∈ f, c ⊆ v ∧ c.card = k

def missing (n k count : Nat) := Nat.choose n k - count

theorem hole_bound (v s : Nodes) (k : Nat) (f : Rows)
    (hu : uniform v k f) (hs : s ⊆ v) (ha : ∀ c ∈ f, ¬c ⊆ s) :
    Nat.choose s.card k ≤ missing v.card k f.card := by
  have hf : f ⊆ v.powersetCard k := fun c h => Finset.mem_powersetCard.mpr (hu c h)
  have sub : s.powersetCard k ⊆ v.powersetCard k \ f := by
    intro c hc
    obtain ⟨hcs,he⟩ := Finset.mem_powersetCard.mp hc
    exact Finset.mem_sdiff.mpr ⟨Finset.mem_powersetCard.mpr ⟨fun _ h => hs (hcs h),he⟩,
      fun hm => ha c hm hcs⟩
  have h := Finset.card_le_card sub
  rw [Finset.card_sdiff_of_subset hf,Finset.card_powersetCard,Finset.card_powersetCard] at h
  exact h

def capacityCheck (n a b p q : Nat) : Bool :=
  (List.range (n+1)).all fun z =>
    decide (missing n a p < Nat.choose z a ∨ missing n b q < Nat.choose (n-z) b)

def realizes (_v : Nodes) (pos neg : Rows) (x : Nat → Bool) : Prop :=
  (∀ c ∈ pos, ∃ i ∈ c, x i = true) ∧ (∀ c ∈ neg, ∃ i ∈ c, x i = false)

theorem no_split (v : Nodes) (a b : Nat) (pos neg : Rows)
    (hp : uniform v a pos) (hn : uniform v b neg)
    (h : capacityCheck v.card a b pos.card neg.card = true) :
    ¬∃ x, realizes v pos neg x := by
  rintro ⟨x,hp',hn'⟩
  let zs := v.filter fun i => x i = false
  let os := v.filter fun i => ¬x i = false
  have hz : zs ⊆ v := Finset.filter_subset _ _
  have ho : os ⊆ v := Finset.filter_subset _ _
  have ez : zs.card + os.card = v.card :=
    Finset.card_filter_add_card_filter_not (s := v) (fun i => x i = false)
  have left := hole_bound v zs a pos hp hz (by
    intro c hc sub
    obtain ⟨i,hi,hx⟩ := hp' c hc
    have he := (Finset.mem_filter.mp (sub hi)).2
    simp [hx] at he)
  have right := hole_bound v os b neg hn ho (by
    intro c hc sub
    obtain ⟨i,hi,hx⟩ := hn' c hc
    exact (Finset.mem_filter.mp (sub hi)).2 hx)
  have hb := of_decide_eq_true (List.all_eq_true.mp h zs.card
    (List.mem_range.mpr (by omega)))
  rw [show v.card-zs.card = os.card by omega] at hb
  exact hb.elim (Nat.not_lt_of_ge left) (Nat.not_lt_of_ge right)

theorem seven_four : capacityCheck 7 4 4 35 35 = true := by decide
theorem nine_with_holes : capacityCheck 9 4 4 124 124 = true := by decide

end Affine418

#print axioms Affine418.hole_bound
#print axioms Affine418.no_split
#print axioms Affine418.seven_four
#print axioms Affine418.nine_with_holes
