import TGLExt.Fatoracao418.ParityProjection
import Mathlib.Data.Finset.Sum
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith

/-!
# Grid cuts and local parity projections
Edges use two tags, horizontal and vertical. Their data are a line index and
two consecutive positions in increasing order, so no edge is counted twice.
The tree result concerns explicit auxiliary-free CNFs for individual regions.
It does not bound arbitrary decision procedures or factored representations.
-/

set_option autoImplicit false
set_option maxHeartbeats 800000
namespace TGLExt.GridCut418
open TGLExt.PairProjection418 TGLExt.ParityProjection418

abbrev Cell (r : ℕ) := Fin r × Fin r
abbrev Region (r : ℕ) := Finset (Cell r)
abbrev Step (r : ℕ) := Fin r × Fin r × Fin r
abbrev Edge (r : ℕ) := Sum (Step r) (Step r)
variable {r : ℕ}

def row (s : Region r) (i j : Fin r) : Bool := decide ((i,j) ∈ s)
def col (s : Region r) (j i : Fin r) : Bool := row s i j

def mixed (f : Fin r → Fin r → Bool) : Finset (Fin r) :=
  Finset.univ.filter fun i => ∃ j k, f i j ≠ f i k

def crossings (f : Fin r → Fin r → Bool) : Finset (Step r) :=
  Finset.univ.filter fun e =>
    e.2.1.val + 1 = e.2.2.val ∧ f e.1 e.2.1 ≠ f e.1 e.2.2

def cut (s : Region r) : Finset (Edge r) :=
  (crossings (row s)).disjSum (crossings (col s))

theorem adjacent_change (g : Fin r → Bool) (diff : ∃ a b, g a ≠ g b) :
    ∃ a b : Fin r, a.val + 1 = b.val ∧ g a ≠ g b := by
  obtain ⟨x,y,hxy⟩ := diff
  have hr : 0 < r := Nat.zero_lt_of_lt x.isLt
  by_contra! same
  have constant (i : Fin r) : g i = g ⟨0,hr⟩ := by
    obtain ⟨i,hi⟩ := i
    induction i with
    | zero => rfl
    | succ i ih =>
      have hp : i < r := by omega
      exact (same ⟨i,hp⟩ ⟨i+1,hi⟩ rfl).symm.trans (ih hp)
  exact hxy ((constant x).trans (constant y).symm)

theorem mixed_pays_edge (f : Fin r → Fin r → Bool) :
    (mixed f).card ≤ (crossings f).card := by
  have h : mixed f ⊆ (crossings f).image Prod.fst := by
    intro i hi
    obtain ⟨a,b,hab⟩ := adjacent_change (f i) (Finset.mem_filter.mp hi).2
    exact Finset.mem_image.mpr ⟨(i,a,b),Finset.mem_filter.mpr ⟨Finset.mem_univ _,hab⟩,rfl⟩
  exact (Finset.card_le_card h).trans Finset.card_image_le

theorem mono_line (f : Fin r → Fin r → Bool) {i : Fin r}
    (hi : i ∉ mixed f) (j k : Fin r) : f i j = f i k := by
  by_contra e
  exact hi (Finset.mem_filter.mpr ⟨Finset.mem_univ _,j,k,e⟩)

theorem missing_index (s : Finset (Fin r)) (hs : s.card < r) : ∃ i, i ∉ s := by
  by_contra! all
  have h : s = Finset.univ := Finset.eq_univ_of_forall all
  simp [h] at hs

/-- The color opposite a monochromatic intersection lies in the mixed rectangle. -/
theorem opposite_rectangle (s : Region r) (i j : Fin r)
    (hi : i ∉ mixed (row s)) (hj : j ∉ mixed (col s)) (p : Cell r)
    (hp : row s p.1 p.2 ≠ row s i j) :
    p ∈ (mixed (row s)).product (mixed (col s)) := by
  apply Finset.mem_product.mpr
  constructor
  · by_contra h
    exact hp ((mono_line (row s) h p.2 j).trans (mono_line (col s) hj p.1 i))
  · by_contra h
    exact hp ((mono_line (col s) h p.1 i).trans (mono_line (row s) hi p.2 j))

theorem rectangle_small (h c : ℕ) (lt : h+c < r) : 3*(h*c) < r*r := by
  have hh : h*c ≤ h*h + c*c := by
    rcases Nat.le_total h c with l | l
    · exact (Nat.mul_le_mul_right c l).trans (Nat.le_add_left _ _)
    · exact (Nat.mul_le_mul_left h l).trans (Nat.le_add_right _ _)
  have hs : (h+c)*(h+c) < r*r := Nat.mul_self_lt_mul_self lt
  nlinarith

theorem mixed_lower (s : Region r) (inside : r*r ≤ 3*s.card)
    (outside : r*r ≤ 3*sᶜ.card) :
    r ≤ (mixed (row s)).card + (mixed (col s)).card := by
  by_contra! lt
  have small := rectangle_small _ _ lt
  obtain ⟨i,hi⟩ := missing_index (mixed (row s)) (by omega)
  obtain ⟨j,hj⟩ := missing_index (mixed (col s)) (by omega)
  let rect := (mixed (row s)).product (mixed (col s))
  have bound : 3*rect.card < r*r := by
    have er : rect.card = (mixed (row s)).card * (mixed (col s)).card :=
      Finset.card_product (mixed (row s)) (mixed (col s))
    rw [er]
    exact small
  have cover := opposite_rectangle s i j hi hj
  cases h : row s i j with
  | false =>
    have sub : s ⊆ rect := by
      intro p hp
      apply cover
      rw [h]
      simp [row,hp]
    exact (Nat.not_le_of_lt bound) (inside.trans (Nat.mul_le_mul_left 3 (Finset.card_le_card sub)))
  | true =>
    have sub : sᶜ ⊆ rect := by
      intro p hp
      apply cover
      rw [h]
      simp [row, Finset.mem_compl.mp hp]
    exact (Nat.not_le_of_lt bound) (outside.trans (Nat.mul_le_mul_left 3 (Finset.card_le_card sub)))

theorem cut_lower (s : Region r) (inside : r*r ≤ 3*s.card)
    (outside : r*r ≤ 3*sᶜ.card) : r ≤ (cut s).card := by
  rw [cut, Finset.card_disjSum]
  exact (mixed_lower s inside outside).trans
    (Nat.add_le_add (mixed_pays_edge _) (mixed_pays_edge _))

inductive Fusion (r : ℕ)
  | leaf (p : Cell r)
  | join (left right : Fusion r)

def region : Fusion r → Region r
  | .leaf p => {p}
  | .join l h => region l ∪ region h

def parts : Fusion r → Finset (Region r)
  | .leaf p => {{p}}
  | .join l h => insert (region l ∪ region h) (parts l ∪ parts h)

/-- Descend through a child of sufficient size until neither child qualifies. -/
theorem balanced_part (hr : 2 ≤ r) (T : Fusion r) (large : r*r ≤ 3*(region T).card) :
    ∃ s ∈ parts T, r*r ≤ 3*s.card ∧ 3*s.card ≤ 2*(r*r) := by
  induction T with
  | leaf p =>
    refine ⟨{p},Finset.mem_singleton_self _,large,?_⟩
    rw [Finset.card_singleton]
    nlinarith
  | join l h il ih =>
    by_cases hl : r*r ≤ 3*(region l).card
    · obtain ⟨s,hs,lo,up⟩ := il hl
      exact ⟨s,Finset.mem_insert_of_mem (Finset.mem_union.mpr (Or.inl hs)),lo,up⟩
    by_cases hh : r*r ≤ 3*(region h).card
    · obtain ⟨s,hs,lo,up⟩ := ih hh
      exact ⟨s,Finset.mem_insert_of_mem (Finset.mem_union.mpr (Or.inr hs)),lo,up⟩
    refine ⟨region l ∪ region h, Finset.mem_insert_self _ _, large, ?_⟩
    have hcard := Finset.card_union_le (region l) (region h)
    omega

theorem every_tree_has_cut (hr : 2 ≤ r) (T : Fusion r) (whole : region T = Finset.univ) :
    ∃ s ∈ parts T, r ≤ (cut s).card := by
  have full : (region T).card = r*r := by rw [whole]; simp [Cell]
  obtain ⟨s,hs,lo,up⟩ := balanced_part hr T (by omega)
  refine ⟨s,hs,cut_lower s lo ?_⟩
  rw [Finset.card_compl]
  have e : Fintype.card (Cell r) = r*r := by simp [Cell]
  rw [e]
  omega

/-- Every binary fusion tree has an expensive local factor if every region
is explicitly represented by a pointwise equivalent signed CNF without auxiliaries. -/
theorem explicit_tree_lower (hr : 2 ≤ r) (T : Fusion r) (whole : region T = Finset.univ)
    (rhs : Region r → Bool) (f : Region r → CNF (Edge r))
    (spec : ∀ s ∈ parts T, ∀ x, sat x (f s) ↔ parity (cut s) x = rhs s) :
    ∃ s ∈ parts T, 2^(r-1) ≤ (f s).length := by
  obtain ⟨s,hs,wide⟩ := every_tree_has_cut hr T whole
  refine ⟨s,hs,?_⟩
  have cost := parity_lower (cut s) (rhs s) (f s) ((cut s).card-1)
    (by omega) (spec s hs)
  exact (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : r-1 ≤ (cut s).card-1)).trans cost

end TGLExt.GridCut418

#print axioms TGLExt.GridCut418.adjacent_change
#print axioms TGLExt.GridCut418.mixed_pays_edge
#print axioms TGLExt.GridCut418.mono_line
#print axioms TGLExt.GridCut418.missing_index
#print axioms TGLExt.GridCut418.opposite_rectangle
#print axioms TGLExt.GridCut418.rectangle_small
#print axioms TGLExt.GridCut418.mixed_lower
#print axioms TGLExt.GridCut418.cut_lower
#print axioms TGLExt.GridCut418.balanced_part
#print axioms TGLExt.GridCut418.every_tree_has_cut
#print axioms TGLExt.GridCut418.explicit_tree_lower

