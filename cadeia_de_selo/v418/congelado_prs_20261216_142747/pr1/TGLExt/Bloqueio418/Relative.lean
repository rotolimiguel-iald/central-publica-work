import TGLExt.Bloqueio418.Gradient
set_option autoImplicit false
namespace Relative418
open TGLExt TGLExt.TraducaoTuring Exclusion418 Finset

variable {n : ℕ}

def domain (ψ : CNF n) : Finset (Word n) := univ \ cover (blocks ψ)
def restricted (D : Finset (Word n)) (φ : CNF n) : Family (Word n) :=
  (blocks φ).map fun B => B ∩ D

theorem domain_mem (ψ : CNF n) (x : Word n) :
    x ∈ domain ψ ↔ ∀ C ∈ ψ, satisfeita C x = true := by
  simp only [domain,mem_sdiff,mem_univ,true_and,name]

theorem hit (D : Finset (Word n)) (φ : CNF n) :
    cover (restricted D φ) = cover (blocks φ) ∩ D := by
  ext x
  simp only [cover_mem,restricted,List.mem_map,mem_inter]
  constructor
  · rintro ⟨_,⟨B,hB,rfl⟩,h⟩
    exact ⟨⟨B,hB,(mem_inter.mp h).1⟩,(mem_inter.mp h).2⟩
  · rintro ⟨⟨B,hB,hx⟩,hd⟩
    exact ⟨B ∩ D,⟨B,hB,rfl⟩,mem_inter.mpr ⟨hx,hd⟩⟩

theorem domain_gap (ψ φ : CNF n) : SAT (ψ ++ φ) ↔
    (cover (restricted (domain ψ) φ)).card < (domain ψ).card := by
  rw [hit]
  constructor
  · rintro ⟨x,hx⟩
    have hd := (domain_mem ψ x).mpr fun C hC => hx C (List.mem_append_left _ hC)
    have he := (name φ x).mpr fun C hC => hx C (List.mem_append_right _ hC)
    exact card_lt_card ⟨inter_subset_right, fun h => he (mem_inter.mp (h hd)).1⟩
  · intro h
    by_contra hn
    have hsub : domain ψ ⊆ cover (blocks φ) ∩ domain ψ := by
      intro x hx
      refine mem_inter.mpr ⟨?_,hx⟩
      by_contra he
      apply hn
      refine ⟨x,?_⟩
      intro C hc
      exact (List.mem_append.mp hc).elim ((domain_mem ψ x).mp hx C) ((name φ x).mp he C)
    exact (not_le.mpr h) (card_le_card hsub)

theorem at_capacity (ψ φ : CNF n) {T : Family (Word n)}
    (same : cover T = cover (restricted (domain ψ) φ)) (h : weight T = (domain ψ).card) :
    SAT (ψ ++ φ) ↔ ¬ T.Pairwise Disjoint := by
  rw [domain_gap,← same,← h,← exact_iff_disjoint]
  have := weight_bound T
  omega

theorem charge_le (T : Family (Word n)) (D : Finset (Word n)) : charge T D ≤ weight T := by
  unfold charge
  induction T with
  | nil => exact le_rfl
  | cons B T ih =>
    rw [List.map_cons,weight,weight]
    exact Nat.add_le_add (card_le_card inter_subset_left) ih

theorem build (ψ φ : CNF n) (T : Family (Word n))
    (same : cover T = cover (restricted (domain ψ) φ)) (h : weight T < (domain ψ).card) :
    ∃ x, walk T (coordinates n) (domain ψ) = {x} ∧
      ∀ C ∈ ψ ++ φ, satisfeita C x = true := by
  obtain ⟨x,hx,he⟩ := escape T _ (walk_margin T (coordinates n) _
    (lt_of_le_of_lt (charge_le T (domain ψ)) h))
  have hd := (walk_fiber _ _ _ _ _ hx hx).1
  rw [same,hit] at he
  have ho := (name φ x).mp (fun hp => he (mem_inter.mpr ⟨hp,hd⟩))
  refine ⟨x,?_,fun C hc => (List.mem_append.mp hc).elim ((domain_mem ψ x).mp hd C) (ho C)⟩
  ext y
  rw [mem_singleton]
  constructor
  · intro hy
    funext i
    exact (walk_fiber _ _ _ _ _ hy hx).2.2 (fun z => z i)
      (List.mem_map.mpr ⟨i,List.mem_finRange i,rfl⟩)
  · rintro rfl
    exact hx

theorem build_at_capacity (ψ φ : CNF n) {T : Family (Word n)}
    (same : cover T = cover (restricted (domain ψ) φ)) (h : weight T = (domain ψ).card)
    (hd : ¬ T.Pairwise Disjoint) :
    ∃ U x, Forest T U ∧ walk U (coordinates n) (domain ψ) = {x} ∧
      ∀ C ∈ ψ ++ φ, satisfeita C x = true := by
  obtain ⟨U,hU,hu⟩ := double_debit T hd
  obtain ⟨x,hx,he⟩ := build ψ φ U ((forest_cover hU).trans same) (hu.trans_eq h)
  exact ⟨U,x,hU,hx,he⟩

/-- A product of independent local state spaces never needs a list of global words. -/
theorem independent_count {ι : Type} [Fintype ι] [DecidableEq ι] {Y : ι → Type}
    (allowed : ∀ i, Finset (Y i)) :
    (Fintype.piFinset allowed).card = ∏ i, (allowed i).card :=
  Fintype.card_piFinset _

/-- Conditional counts after pinning whole groups or part of each group. -/
theorem pinned_product {ι : Type} [Fintype ι] [DecidableEq ι]
    {Y : ι → Type} [∀ i, DecidableEq (Y i)]
    (allowed pins : ∀ i, Finset (Y i)) :
    (Fintype.piFinset allowed ∩ Fintype.piFinset pins).card =
      ∏ i, (allowed i ∩ pins i).card := by
  have he : (Fintype.piFinset allowed ∩ Fintype.piFinset pins) =
      Fintype.piFinset (fun i => allowed i ∩ pins i) := by
    ext x
    simp only [Finset.mem_inter, Fintype.mem_piFinset]
    exact ⟨fun h i => ⟨h.1 i,h.2 i⟩, fun h => ⟨fun i => (h i).1,fun i => (h i).2⟩⟩
  rw [he,Fintype.card_piFinset]

/-- One forbidden local pattern removes one unit if it is still possible. -/
theorem one_out {Y : Type} [DecidableEq Y] (pin : Finset Y) (b : Y) :
    (pin.erase b).card = pin.card - (if b ∈ pin then 1 else 0) := by
  by_cases h : b ∈ pin
  · rw [if_pos h,card_erase_of_mem h]
  · rw [if_neg h,erase_eq_of_notMem h,Nat.sub_zero]

end Relative418

#print axioms Relative418.domain_mem
#print axioms Relative418.hit
#print axioms Relative418.domain_gap
#print axioms Relative418.at_capacity
#print axioms Relative418.charge_le
#print axioms Relative418.build
#print axioms Relative418.build_at_capacity
#print axioms Relative418.independent_count
#print axioms Relative418.pinned_product
#print axioms Relative418.one_out
