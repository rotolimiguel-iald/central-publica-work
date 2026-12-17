import TGLExt.Compressao418.SubsetLayers
import Mathlib.Algebra.BigOperators.Ring.Finset
/-! Convert the exact moment matrix into the weighted subset graph. -/
set_option autoImplicit false
set_option maxHeartbeats 800000
namespace Residual418
open TGLExt.WeightedLayers
noncomputable section
variable {t d : ℕ}

def arc (u : Node t d → ℚ) (s y : Node t d) : ℚ :=
  if y ∈ children s then (3:ℚ)^level s * 3 * u s * u y else 0

def gramEntry (s y : Node t d) : ℚ :=
  (if s = y then (3:ℚ)^level s * ((t:ℚ) + 2*(level s:ℚ) - 4) else 0) +
  (if y ∈ children s then (3:ℚ)^level s * 3 else 0) +
  (if s ∈ children y then (3:ℚ)^level y * 3 else 0)

theorem split_entry (u : Node t d → ℚ) (s y : Node t d) :
    u s * u y * gramEntry s y =
      (if s = y then diagonal t (level s) (u s) else 0) +
      arc u s y + arc u y s := by
  simp only [gramEntry, arc, mul_add, mul_ite, mul_zero, diagonal]
  by_cases h : s = y
  · subst y
    simp
    split <;> ring
  · simp only [if_neg h]
    split_ifs <;> ring

theorem sum_arcs (u : Node t d → ℚ) :
    (∑ s, ∑ y, arc u s y) + (∑ s, ∑ y, arc u s y) =
      ∑ s, ∑ y ∈ children s, coupling (level s) (u s) (u y) := by
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun s _ => ?_
  unfold arc
  rw [← Finset.sum_filter,Finset.filter_mem_eq_inter,Finset.univ_inter,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun y _ => ?_
  unfold coupling
  ring

theorem to_block (u : Node t d → ℚ) :
    (∑ s, ∑ y, u s * u y * gramEntry s y) =
    TGLExt.WeightedLayers.block t level children u := by
  simp only [split_entry,Finset.sum_add_distrib,Finset.sum_ite_eq,
    Finset.mem_univ,ite_true]
  rw [Finset.sum_comm (f := fun s y => arc u y s),add_assoc,sum_arcs]
  rfl

variable {X : Type} [Fintype X]

theorem weighted_layer_test (ht : 4*(d+1) ≤ t)
    (w : X → ℚ) (v : Node t d → X → ℚ) (u : Node t d → ℚ)
    (entries : ∀ s y, ∑ x, w x * (v s x * v y x) = gramEntry s y) :
    0 ≤ ∑ x, w x * (∑ s, u s * v s x)^2 := by
  apply le_trans (subset_nonneg ht u)
  rw [← to_block]
  simp_rw [← entries]
  apply le_of_eq
  symm
  simp only [pow_two, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun y _ => ?_
  refine Finset.sum_congr rfl fun x _ => ?_
  ring
end
end Residual418

#print axioms Residual418.split_entry
#print axioms Residual418.sum_arcs
#print axioms Residual418.to_block
#print axioms Residual418.weighted_layer_test
