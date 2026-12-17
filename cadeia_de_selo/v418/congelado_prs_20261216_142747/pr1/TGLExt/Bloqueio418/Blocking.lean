import TGLExt.Espelho418.Espelhamento
set_option autoImplicit false
namespace Exclusion418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open Finset

section Sets
variable {X : Type} [DecidableEq X]
abbrev Family (X : Type) := List (Finset X)

def cover : Family X → Finset X
  | [] => ∅
  | B :: T => B ∪ cover T

def weight : Family X → ℕ
  | [] => 0
  | B :: T => B.card + weight T

theorem cover_mem (T : Family X) (x : X) :
    x ∈ cover T ↔ ∃ B ∈ T, x ∈ B := by
  induction T with
  | nil => simp [cover]
  | cons B T ih => simp [cover, ih]

theorem weight_bound (T : Family X) : (cover T).card ≤ weight T := by
  induction T with
  | nil => simp [cover, weight]
  | cons B T ih => exact (card_union_le B (cover T)).trans (Nat.add_le_add_left ih B.card)

theorem exact_iff_disjoint (T : Family X) :
    (cover T).card = weight T ↔ T.Pairwise Disjoint := by
  induction T with
  | nil => simp [cover, weight]
  | cons B T ih =>
    have hd : Disjoint B (cover T) ↔ ∀ C ∈ T, Disjoint B C := by
      simp only [Finset.disjoint_left, cover_mem]
      constructor
      · intro h C hc x hx hy
        exact h hx ⟨C,hc,hy⟩
      · rintro h x hx ⟨C,hC,hxC⟩
        exact h C hC hx hxC
    rw [cover,weight,List.pairwise_cons,← hd,← ih,← card_union_eq_card_add_card]
    have := card_union_le B (cover T)
    have := weight_bound T
    omega

/-- A child can discard a block already accounted for by any later parent.
    Order makes cycles impossible. These are occurrences, not distinct clauses. -/
inductive Forest : Family X → Family X → Prop where
  | nil : Forest [] []
  | root {T U : Family X} (B : Finset X) (rest : Forest T U) :
      Forest (B :: T) (B :: U)
  | child {T U : Family X} (B P : Finset X) (parent : P ∈ T) (rest : Forest T U) :
      Forest (B :: T) ((B \ P) :: U)

theorem unchanged (T : Family X) : Forest T T := by
  induction T with
  | nil => exact .nil
  | cons B _ ih => exact .root B ih

theorem forest_cover {T U : Family X} (plan : Forest T U) :
    cover U = cover T := by
  induction plan with
  | nil => rfl
  | root B rest ih => rw [cover,cover,ih]
  | @child T U B P hp rest ih =>
    rw [cover,cover,ih]
    ext x
    have h : x ∈ P → x ∈ cover T := fun hx => (cover_mem T x).mpr ⟨P,hp,hx⟩
    simp only [mem_union, mem_sdiff]
    tauto

theorem forest_discount {T U : Family X} (plan : Forest T U) :
    weight U ≤ weight T := by
  induction plan with
  | nil => exact le_rfl
  | root B rest ih => exact Nat.add_le_add_left ih B.card
  | child B P hp rest ih =>
    rw [weight,weight,card_sdiff]
    omega

theorem overlap_credit (B P : Finset X) :
    (B \ P).card + (B ∩ P).card = B.card := card_sdiff_add_card_inter B P

theorem double_debit (T : Family X) (h : ¬ T.Pairwise Disjoint) :
    ∃ U, Forest T U ∧ weight U < weight T := by
  induction T with
  | nil => simp at h
  | cons B T ih =>
    by_cases ht : T.Pairwise Disjoint
    · rw [List.pairwise_cons] at h
      have hbad : ¬ ∀ C ∈ T, Disjoint B C := fun hp => h ⟨hp,ht⟩
      push Not at hbad
      obtain ⟨C,hc,hbc⟩ := hbad
      refine ⟨(B \ C) :: T, .child B C hc (unchanged T), ?_⟩
      have hs := overlap_credit B C
      have hpos : 0 < (B ∩ C).card := by
        rw [Finset.disjoint_iff_inter_eq_empty] at hbc
        exact Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hbc)
      rw [weight,weight]
      omega
    · obtain ⟨U,hu,hw⟩ := ih ht
      exact ⟨B :: U, .root B hu, Nat.add_lt_add_left hw B.card⟩

def charge (T : Family X) (D : Finset X) : ℕ := weight (T.map fun B => B ∩ D)

theorem charge_split (T : Family X) (D : Finset X) (f : X → Bool) :
    charge T (D.filter fun x => f x = false) + charge T (D.filter fun x => f x = true)
      = charge T D := by
  induction T with
  | nil => simp [charge,weight]
  | cons B T ih =>
    have hb : (B ∩ (D.filter fun x => f x = false)).card +
        (B ∩ (D.filter fun x => f x = true)).card = (B ∩ D).card := by
      rw [← card_union_of_disjoint (by simp only [Finset.disjoint_left,mem_inter,mem_filter]; grind)]
      congr 1
      ext x
      simp only [mem_union,mem_inter,mem_filter]
      cases f x <;> simp
    unfold charge at *
    simp only [List.map_cons,weight]
    omega

def descend (T : Family X) (f : X → Bool) (D : Finset X) : Finset X :=
  let L := D.filter fun x => f x = false
  let R := D.filter fun x => f x = true
  if charge T L + R.card ≤ charge T R + L.card then L else R

theorem step (T : Family X) (f : X → Bool) (D : Finset X) (h : charge T D < D.card) :
    charge T (descend T f D) < (descend T f D).card := by
  have hs := charge_split T D f
  have hd : (D.filter fun x => f x = false).card + (D.filter fun x => f x = true).card =
      D.card := by
    rw [← card_union_of_disjoint (by simp only [Finset.disjoint_left, mem_filter]; grind)]
    congr 1
    ext x
    simp only [mem_union,mem_filter]
    cases f x <;> simp
  unfold descend
  dsimp only
  split <;> omega

def walk (T : Family X) (fs : List (X → Bool)) (D : Finset X) : Finset X :=
  fs.foldl (fun A f => descend T f A) D

theorem walk_margin (T : Family X) (fs : List (X → Bool)) (D : Finset X)
    (h : charge T D < D.card) : charge T (walk T fs D) < (walk T fs D).card := by
  induction fs generalizing D with
  | nil => exact h
  | cons f fs ih => exact ih _ (step T f D h)

theorem walk_fiber (T : Family X) (fs : List (X → Bool)) (D : Finset X)
    (x y : X) (hx : x ∈ walk T fs D) (hy : y ∈ walk T fs D) :
    x ∈ D ∧ y ∈ D ∧ ∀ f ∈ fs, f x = f y := by
  induction fs generalizing D with
  | nil => exact ⟨hx,hy, by simp⟩
  | cons f fs ih =>
    obtain ⟨h1,h2,h3⟩ := ih (descend T f D) hx hy
    simp only [List.forall_mem_cons]
    unfold descend at h1 h2
    dsimp only at h1 h2
    split at h1 <;> simp_all only [if_pos, if_neg, mem_filter] <;> grind

theorem escape (T : Family X) (D : Finset X) (hm : charge T D < D.card) :
    ∃ x ∈ D, x ∉ cover T := by
  by_contra! h
  have hsub : D ⊆ cover (T.map fun B => B ∩ D) := by
    intro x hx
    obtain ⟨B,hB,hxB⟩ := (cover_mem _ _).mp (h x hx)
    exact (cover_mem _ _).mpr ⟨B ∩ D,List.mem_map.mpr ⟨B,hB,rfl⟩,mem_inter.mpr ⟨hxB,hx⟩⟩
  exact (not_le.mpr hm) ((card_le_card hsub).trans (weight_bound _))
end Sets

variable {n : ℕ}
abbrev Word (n : ℕ) := Fin n → Bool

def bad (C : Clausula n) : Finset (Word n) := univ.filter fun x => satisfeita C x = false
def blocks (φ : CNF n) : Family (Word n) := φ.map bad

theorem name (φ : CNF n) (x : Word n) :
    x ∉ cover (blocks φ) ↔ ∀ C ∈ φ, satisfeita C x = true := by
  simp [cover_mem,blocks,bad]

theorem sat_iff_gap (φ : CNF n) :
    SAT φ ↔ (cover (blocks φ)).card < 2^n := by
  have size : (univ : Finset (Word n)).card = 2^n := by simp [Word]
  rw [← size]
  constructor
  · rintro ⟨x,hx⟩
    exact card_lt_card ⟨subset_univ _, fun h => (name φ x).mpr hx (h (mem_univ x))⟩
  · intro h
    by_contra hno
    have ht : (univ : Finset (Word n)) ⊆ cover (blocks φ) := by
      intro x _
      by_contra hx
      exact hno ⟨x,(name φ x).mp hx⟩
    exact (not_le.mpr h) (card_le_card ht)

theorem at_one (φ : CNF n) (T : Family (Word n)) (same : cover T = cover (blocks φ))
    (h : weight T = 2^n) : SAT φ ↔ ¬ T.Pairwise Disjoint := by
  rw [sat_iff_gap,← same,← h,← exact_iff_disjoint]
  have := weight_bound T
  omega

theorem exact_forest (φ : CNF n) {T : Family (Word n)} (plan : Forest (blocks φ) T)
    (hd : T.Pairwise Disjoint) : SAT φ ↔ weight T < 2^n := by
  rw [sat_iff_gap,← forest_cover plan,exact_iff_disjoint T |>.mpr hd]

def coordinates (n : ℕ) : List (Word n → Bool) := (List.finRange n).map fun i x => x i

theorem constructive (φ : CNF n) (T : Family (Word n)) (same : cover T = cover (blocks φ))
    (h : weight T < 2^n) :
    ∃ x, walk T (coordinates n) univ = {x} ∧ ∀ C ∈ φ, satisfeita C x = true := by
  have init : charge T univ < (univ : Finset (Word n)).card := by
    simpa [charge,Word,Function.id_def] using h
  obtain ⟨x,hx,he⟩ := escape T _ (walk_margin T (coordinates n) _ init)
  refine ⟨x,?_,(name φ x).mp (by rw [← same];exact he)⟩
  ext y
  rw [mem_singleton]
  constructor
  · intro hy
    funext i
    exact (walk_fiber _ _ _ _ _ hy hx).2.2 (fun z => z i)
      (List.mem_map.mpr ⟨i,List.mem_finRange i,rfl⟩)
  · rintro rfl
    exact hx

theorem construct_at_one (φ : CNF n) (T : Family (Word n))
    (same : cover T = cover (blocks φ)) (h : weight T = 2^n) (hd : ¬ T.Pairwise Disjoint) :
    ∃ U x, Forest T U ∧ weight U < 2^n ∧ walk U (coordinates n) univ = {x} ∧
      ∀ C ∈ φ, satisfeita C x = true := by
  obtain ⟨U,plan,hu⟩ := double_debit T hd
  have ht := hu.trans_eq h
  obtain ⟨x,hx,hv⟩ := constructive φ U ((forest_cover plan).trans same) ht
  exact ⟨U,x,plan,ht,hx,hv⟩
end Exclusion418

#print axioms Exclusion418.cover_mem
#print axioms Exclusion418.weight_bound
#print axioms Exclusion418.exact_iff_disjoint
#print axioms Exclusion418.unchanged
#print axioms Exclusion418.forest_cover
#print axioms Exclusion418.forest_discount
#print axioms Exclusion418.overlap_credit
#print axioms Exclusion418.double_debit
#print axioms Exclusion418.charge_split
#print axioms Exclusion418.step
#print axioms Exclusion418.walk_margin
#print axioms Exclusion418.walk_fiber
#print axioms Exclusion418.escape
#print axioms Exclusion418.name
#print axioms Exclusion418.sat_iff_gap
#print axioms Exclusion418.at_one
#print axioms Exclusion418.exact_forest
#print axioms Exclusion418.constructive
#print axioms Exclusion418.construct_at_one
