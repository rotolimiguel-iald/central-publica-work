import TGLExt.Fatoracao418.GridCut

/-!
# Elimination across disjoint neighboring grid regions

The edge boundary of the union is the symmetric difference of the two
boundaries. If the pieces share a boundary edge, their two parity checks
project to a single check on the union. The projection may hide one common
edge or all common edges; variables outside the interface remain fixed.
-/

set_option autoImplicit false
namespace TGLExt.GridCut418
open TGLExt.PairProjection418 TGLExt.ParityProjection418

variable {r : ℕ}

def endpoints : Edge r → Cell r × Cell r
  | .inl (i,a,b) => ((i,a),(i,b))
  | .inr (i,a,b) => ((a,i),(b,i))

def adjacent : Edge r → Prop
  | .inl (_,a,b) => a.val + 1 = b.val
  | .inr (_,a,b) => a.val + 1 = b.val

def color (s : Region r) (p : Cell r) : Bool := decide (p ∈ s)

theorem mem_cut (s : Region r) (e : Edge r) :
    e ∈ cut s ↔ adjacent e ∧ color s (endpoints e).1 ≠ color s (endpoints e).2 := by
  rcases e with ⟨i,a,b⟩ | ⟨i,a,b⟩ <;>
    simp [cut, crossings, adjacent, endpoints, color, row, col]

theorem color_union {s t : Region r} (disj : Disjoint s t) (p : Cell r) :
    color (s ∪ t) p = (color s p ^^ color t p) := by
  by_cases hs : p ∈ s
  · have ht : p ∉ t := fun h => Finset.disjoint_left.mp disj hs h
    simp [color,hs,ht]
  · simp [color,hs]

theorem crossing_xor (valid : Prop) (a b c d : Bool) :
    (valid ∧ (a ^^ b) ≠ (c ^^ d)) ↔
      (((valid ∧ a ≠ c) ∨ (valid ∧ b ≠ d)) ∧
        ¬ ((valid ∧ a ≠ c) ∧ (valid ∧ b ≠ d))) := by
  by_cases h : valid
  · simp only [h, true_and]
    cases a <;> cases b <;> cases c <;> cases d <;> decide
  · simp [h]

theorem cut_union {s t : Region r} (disj : Disjoint s t) :
    cut (s ∪ t) = survivors (cut s) (cut t) := by
  ext e
  simp only [survivors, Finset.mem_sdiff, Finset.mem_union, Finset.mem_inter, mem_cut,
    color_union disj]
  exact crossing_xor _ _ _ _ _

theorem parity_union {s t : Region r} (disj : Disjoint s t) (x : Edge r → Bool) :
    parity (cut (s ∪ t)) x = (parity (cut s) x ^^ parity (cut t) x) := by
  rw [cut_union disj, survivors_parity]

theorem fuse_regions {s t : Region r} (disj : Disjoint s t) {e : Edge r}
    (hs : e ∈ cut s) (ht : e ∈ cut t) (x : Edge r → Bool) (a b : Bool) :
    (∃ z : Bool, parity (cut s) (Function.update x e z) = a ∧
      parity (cut t) (Function.update x e z) = b) ↔
      parity (cut (s ∪ t)) x = (a ^^ b) := by
  rw [cut_union disj]
  exact fuse_shared hs ht x a b

/-- Hide the entire interface while keeping every other coordinate unchanged. -/
def projected (s t : Region r) (a b : Bool) (x : Edge r → Bool) : Prop :=
  ∃ y : Edge r → Bool, (∀ i, i ∉ cut s ∩ cut t → y i = x i) ∧
    parity (cut s) y = a ∧ parity (cut t) y = b

theorem fuse_interface {s t : Region r} (disj : Disjoint s t)
    (touch : (cut s ∩ cut t).Nonempty) (x : Edge r → Bool) (a b : Bool) :
    projected s t a b x ↔ parity (cut (s ∪ t)) x = (a ^^ b) := by
  constructor
  · rintro ⟨y,keep,ha,hb⟩
    have eq : parity (cut (s ∪ t)) x = parity (cut (s ∪ t)) y := by
      unfold parity
      apply congrArg bit
      refine Finset.sum_congr rfl ?_
      intro i hi
      rw [cut_union disj] at hi
      rw [keep i (Finset.mem_sdiff.mp hi).2]
    rw [eq, parity_union disj,ha,hb]
  · intro h
    obtain ⟨e,he⟩ := touch
    obtain ⟨hs,ht⟩ := Finset.mem_inter.mp he
    obtain ⟨z,hz⟩ := (fuse_regions disj hs ht x a b).mpr h
    refine ⟨Function.update x e z, ?_,hz⟩
    intro i hi
    have ne : i ≠ e := by intro eq; exact hi (eq.symm ▸ he)
    exact Function.update_of_ne ne _ _

theorem projected_lower {s t : Region r} (disj : Disjoint s t)
    (touch : (cut s ∩ cut t).Nonempty) (a b : Bool)
    (f : CNF (Edge r)) (spec : ∀ x, sat x f ↔ projected s t a b x)
    (hr : 2 ≤ r) (inside : r*r ≤ 3*(s ∪ t).card) (outside : r*r ≤ 3*(s ∪ t)ᶜ.card) :
    2^(r-1) ≤ f.length := by
  have wide := cut_lower (s ∪ t) inside outside
  have cost := parity_lower (cut (s ∪ t)) (a ^^ b) f ((cut (s ∪ t)).card - 1)
    (by omega) (fun x => (spec x).trans (fuse_interface disj touch x a b))
  exact (Nat.pow_le_pow_right (by decide : 0 < 2)
    (by omega : r-1 ≤ (cut (s ∪ t)).card-1)).trans cost

end TGLExt.GridCut418

#print axioms TGLExt.GridCut418.mem_cut
#print axioms TGLExt.GridCut418.color_union
#print axioms TGLExt.GridCut418.crossing_xor
#print axioms TGLExt.GridCut418.cut_union
#print axioms TGLExt.GridCut418.parity_union
#print axioms TGLExt.GridCut418.fuse_regions
#print axioms TGLExt.GridCut418.fuse_interface
#print axioms TGLExt.GridCut418.projected_lower

