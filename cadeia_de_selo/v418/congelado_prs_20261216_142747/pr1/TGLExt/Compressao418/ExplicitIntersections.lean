import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Ring.Commute
import Mathlib.Data.Fintype.Powerset

/-!
# Exact explicit expansion in intersections of violation events

A point S lists the violated constraints. A basis term T is the indicator
of T ⊆ S, i.e. the product of positive violation indicators indexed by T.
The empty product is counted once. The weights are independent of S.
Repeated terms and cancellation are allowed. We count terms in this
specific representation of the truth function, not steps of a SAT decider.
-/

set_option autoImplicit false
namespace TGLExt.ExplicitIntersections

variable {t n : ℕ} {R : Type*} [CommRing R]

/-- A zero-violation indicator. -/
def accepted (R : Type*) [CommRing R] (S : Finset (Fin t)) : R :=
  if S = ∅ then 1 else 0

def Exact (c : Finset (Fin t) → R) : Prop :=
  ∀ S : Finset (Fin t), (∑ T ∈ S.powerset, c T) = accepted R S

theorem alternating_exact (t : ℕ) (R : Type*) [CommRing R] :
    Exact (fun T : Finset (Fin t) => (-1 : R) ^ T.card) := by
  intro S
  have h := Finset.prod_one_add (f := fun _ : Fin t => (-1 : R)) S
  simp only [Finset.prod_const, add_neg_cancel] at h
  rw [← h]
  by_cases e : S = ∅
  · simp [accepted, e]
  · rw [accepted, if_neg e, zero_pow (Finset.card_ne_zero.mpr (Finset.nonempty_iff_ne_empty.mpr e))]

/-- Triangular uniqueness by induction over proper subsets. -/
theorem unique_coefficients {c : Finset (Fin t) → R} (h : Exact c)
    (S : Finset (Fin t)) : c S = (-1 : R) ^ S.card := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    have mem : S ∈ S.powerset := Finset.mem_powerset.mpr (Finset.Subset.refl S)
    have eq := (h S).trans (alternating_exact t R S).symm
    have rest : (∑ T ∈ S.powerset.erase S, c T) =
        ∑ T ∈ S.powerset.erase S, (-1 : R) ^ T.card := by
      refine Finset.sum_congr rfl ?_
      intro T hT
      obtain ⟨ne, sub⟩ := Finset.mem_erase.mp hT
      exact ih T ⟨Finset.mem_powerset.mp sub, fun rev =>
        ne (Finset.Subset.antisymm (Finset.mem_powerset.mp sub) rev)⟩
    rw [← Finset.add_sum_erase _ c mem,
      ← Finset.add_sum_erase _ (fun T : Finset (Fin t) => (-1 : R) ^ T.card) mem,
      rest] at eq
    exact add_right_cancel eq

theorem no_missing_coefficient [Nontrivial R] {c : Finset (Fin t) → R} (h : Exact c)
    (S : Finset (Fin t)) : c S ≠ 0 := by
  rw [unique_coefficients h S]
  rcases neg_one_pow_eq_or R S.card with hp | hp <;> simp [hp]

theorem support_size [Nontrivial R] [DecidableEq R] {c : Finset (Fin t) → R} (h : Exact c) :
    (Finset.univ.filter (fun S => c S ≠ 0)).card = 2 ^ t := by
  classical
  have e : (Finset.univ.filter (fun S => c S ≠ 0)) = Finset.univ := by
    ext S
    simp [no_missing_coefficient h S]
  rw [e, Finset.card_univ, Fintype.card_finset, Fintype.card_fin]

/-- A literal expansion with n slots. Slots may repeat a subset. -/
def expanded (term : Fin n → Finset (Fin t)) (weight : Fin n → R)
    (S : Finset (Fin t)) : R :=
  ∑ j, if term j ⊆ S then weight j else 0

def collected (term : Fin n → Finset (Fin t)) (weight : Fin n → R)
    (T : Finset (Fin t)) : R :=
  ∑ j, if T = term j then weight j else 0

theorem regroup (term : Fin n → Finset (Fin t)) (weight : Fin n → R)
    (S : Finset (Fin t)) :
    (∑ T ∈ S.powerset, collected term weight T) = expanded term weight S := by
  unfold collected expanded
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro j _
  simp [Finset.mem_powerset]

theorem explicit_lower [Nontrivial R] (term : Fin n → Finset (Fin t))
    (weight : Fin n → R) (h : ∀ S, expanded term weight S = accepted R S) :
    2 ^ t ≤ n := by
  have hc : Exact (collected term weight) := fun S => (regroup term weight S).trans (h S)
  have onto : Function.Surjective term := by
    intro T
    by_contra no
    apply no_missing_coefficient hc T
    unfold collected
    refine Finset.sum_eq_zero ?_
    intro j _
    exact if_neg (fun e => no ⟨j, e.symm⟩)
  simpa using Fintype.card_le_of_surjective term onto

/-- NAE(x,y,z) written as a conjunction of two signed clauses. -/
def nae (x y z : Bool) : Bool := (x || y || z) && (!x || !y || !z)

def violations (x y : Fin t → Bool) (z : Bool) : Finset (Fin t) :=
  Finset.univ.filter fun i => nae (x i) (y i) z = false

def slice (S : Finset (Fin t)) : Fin t → Bool := fun i => decide (i ∉ S)

/-- All violation profiles occur even with the common bit and every y fixed. -/
theorem slice_realizes (S : Finset (Fin t)) :
    violations (slice S) (fun _ => false) false = S := by
  ext i
  simp [violations, slice, nae]

theorem violations_empty (x y : Fin t → Bool) (z : Bool) :
    violations x y z = ∅ ↔ ∀ i, nae (x i) (y i) z = true := by
  simp [Finset.ext_iff, violations]

/-- An exact pointwise expansion for this family must contain at least 2^t slots. -/
theorem family_lower [Nontrivial R] (term : Fin n → Finset (Fin t))
    (weight : Fin n → R)
    (exact_on_family : ∀ (x y : Fin t → Bool) (z : Bool),
      expanded term weight (violations x y z) =
        if (∀ i, nae (x i) (y i) z = true) then 1 else 0) :
    2 ^ t ≤ n := by
  apply explicit_lower term weight
  intro S
  have e := exact_on_family (slice S) (fun _ => false) false
  simp only [← violations_empty, slice_realizes] at e
  exact e

/-- The same function has a product representation with t factors. -/
theorem factored (S : Finset (Fin t)) (R : Type*) [CommRing R] :
    (∏ i : Fin t, if i ∈ S then (0 : R) else 1) = accepted R S := by
  by_cases e : S = ∅
  · simp [e, accepted]
  · obtain ⟨i, hi⟩ := Finset.nonempty_iff_ne_empty.mpr e
    rw [accepted, if_neg e]
    exact Finset.prod_eq_zero (Finset.mem_univ i) (if_pos hi)

/-- This family is satisfiable for every t, including the empty family. -/
theorem family_witness (t : ℕ) :
    ∃ (x y : Fin t → Bool) (z : Bool), ∀ i, nae (x i) (y i) z = true :=
  ⟨fun _ => true, fun _ => false, false, fun _ => rfl⟩

end TGLExt.ExplicitIntersections

#print axioms TGLExt.ExplicitIntersections.alternating_exact
#print axioms TGLExt.ExplicitIntersections.unique_coefficients
#print axioms TGLExt.ExplicitIntersections.no_missing_coefficient
#print axioms TGLExt.ExplicitIntersections.support_size
#print axioms TGLExt.ExplicitIntersections.regroup
#print axioms TGLExt.ExplicitIntersections.explicit_lower
#print axioms TGLExt.ExplicitIntersections.slice_realizes
#print axioms TGLExt.ExplicitIntersections.violations_empty
#print axioms TGLExt.ExplicitIntersections.family_lower
#print axioms TGLExt.ExplicitIntersections.factored
#print axioms TGLExt.ExplicitIntersections.family_witness

