import TGLExt.Compressao418.ExplicitIntersections

/-!
# Separate violation indicators for all 2t ordinary CNF clauses

The t NAE constraints split into t triples of positive literals and t
triples of negative literals. Each term is indexed by an arbitrary pair
of subsets, one for each polarity. A single assignment slice kills every
term using a negative clause. The positive terms still span all profiles.
-/

set_option autoImplicit false
namespace TGLExt.ExplicitIntersections

variable {t n : ℕ} {R : Type*} [CommRing R]

def posBad (x y : Fin t → Bool) (z : Bool) : Finset (Fin t) :=
  Finset.univ.filter fun i => (x i || y i || z) = false

def negBad (x y : Fin t → Bool) (z : Bool) : Finset (Fin t) :=
  Finset.univ.filter fun i => (!x i || !y i || !z) = false

theorem pos_slice (S : Finset (Fin t)) :
    posBad (slice S) (fun _ => false) false = S := by
  ext i
  simp [posBad, slice]

theorem neg_slice (S : Finset (Fin t)) :
    negBad (slice S) (fun _ => false) false = ∅ := by
  ext i
  simp [negBad]

/-- Slots in a sum of intersections of individual clause violations.
Both index sets may be empty, giving a constant slot. -/
def signedExpansion (pos neg : Fin n → Finset (Fin t)) (weight : Fin n → R)
    (P N : Finset (Fin t)) : R :=
  ∑ j, if pos j ⊆ P ∧ neg j ⊆ N then weight j else 0

theorem signed_restriction (pos neg : Fin n → Finset (Fin t)) (weight : Fin n → R)
    (S : Finset (Fin t)) :
    signedExpansion pos neg weight S ∅ =
      expanded pos (fun j => if neg j = ∅ then weight j else 0) S := by
  unfold signedExpansion expanded
  refine Finset.sum_congr rfl ?_
  intro j _
  by_cases e : pos j ⊆ S <;> simp [e]

/-- At least 2^t slots for the assignment truth function of a CNF
with exactly 2t ordinary clauses, each containing three literals. -/
theorem signed_cnf_lower [Nontrivial R] (pos neg : Fin n → Finset (Fin t))
    (weight : Fin n → R)
    (exact_on_cnf : ∀ (x y : Fin t → Bool) (z : Bool),
      signedExpansion pos neg weight (posBad x y z) (negBad x y z) =
        if (∀ i, nae (x i) (y i) z = true) then 1 else 0) :
    2 ^ t ≤ n := by
  apply explicit_lower pos (fun j => if neg j = ∅ then weight j else 0)
  intro S
  have e := exact_on_cnf (slice S) (fun _ => false) false
  simp only [pos_slice, neg_slice, signed_restriction, ← violations_empty, slice_realizes] at e
  exact e

end TGLExt.ExplicitIntersections

#print axioms TGLExt.ExplicitIntersections.pos_slice
#print axioms TGLExt.ExplicitIntersections.neg_slice
#print axioms TGLExt.ExplicitIntersections.signed_restriction
#print axioms TGLExt.ExplicitIntersections.signed_cnf_lower

