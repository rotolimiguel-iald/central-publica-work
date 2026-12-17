import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-!
# Weighted quadratic form on layers 0 through d

The bound t ≥ 4(d+1) makes the form positive semidefinite. Only edge
ranks and incoming/outgoing counts are assumed. A separate bridge is
needed from the truth-function test to the quadratic form. The form
can vanish at the threshold, so the resulting test bound is non-strict.
-/

set_option autoImplicit false
set_option maxHeartbeats 750000
namespace TGLExt.WeightedLayers

def gap (t k : ℕ) : ℚ := (t : ℚ) - 4 * k
def rate (t k : ℕ) : ℚ := (gap t k - 4) / gap t k
def back (t k : ℕ) : ℚ := (gap t k + 4) / gap t k

def diagonal (t k : ℕ) (u : ℚ) : ℚ :=
  (3 : ℚ)^k * ((t : ℚ) + 2*k - 4) * u^2

def outgoing (t k : ℕ) (u : ℚ) : ℚ :=
  (3 : ℚ)^k * rate t k * u^2

def incoming (t k : ℕ) (u : ℚ) : ℚ :=
  (3 : ℚ)^k * (3 * back t k) * u^2

def coupling (k : ℕ) (u v : ℚ) : ℚ := (3 : ℚ)^k * 6 * u * v

def tail (t d k : ℕ) (u : ℚ) : ℚ :=
  if k = d then ((t : ℚ) - k) * outgoing t k u else 0

variable {t d k : ℕ}

theorem gap_bound (ht : 4 * (d + 1) ≤ t) (hk : k ≤ d) : 4 ≤ gap t k := by
  unfold gap
  have h : 4 * (k+1) ≤ t := by omega
  have hq : 4 * ((k : ℚ)+1) ≤ t := by exact_mod_cast h
  linarith

theorem rate_nonneg (ht : 4 * (d + 1) ≤ t) (hk : k ≤ d) : 0 ≤ rate t k := by
  have h := gap_bound ht hk
  exact div_nonneg (sub_nonneg.mpr h) (by linarith)

theorem rate_pos (ht : 4 * (d + 1) ≤ t) (hk : k < d) : 0 < rate t k := by
  have h := gap_bound ht (show k+1 ≤ d by omega)
  have he : gap t (k+1) = gap t k - 4 := by unfold gap; push_cast; ring
  rw [he] at h
  exact div_pos (by linarith) (by linarith)

theorem reciprocal (ht : 4 * (d + 1) ≤ t) (hk : k < d) :
    rate t k * back t (k+1) = 1 := by
  have hg := gap_bound ht (Nat.le_of_lt hk)
  have hp := rate_pos ht hk
  have hn : gap t k ≠ 0 := by linarith
  have hn' : gap t k - 4 ≠ 0 := by
    intro e
    simp [rate, e] at hp
  have he : gap t (k+1) = gap t k - 4 := by unfold gap; push_cast; ring
  unfold rate back
  rw [he, sub_add_cancel]
  field_simp

theorem edge_square (ht : 4 * (d + 1) ≤ t) (hk : k < d) (u v : ℚ) :
    rate t k * (outgoing t k u + incoming t (k+1) v + coupling k u v) =
      (3 : ℚ)^k * (rate t k * u + 3*v)^2 := by
  unfold outgoing incoming coupling
  rw [pow_succ]
  linear_combination (9 * (3 : ℚ)^k * v^2) * reciprocal ht hk

theorem edge_nonneg (ht : 4 * (d + 1) ≤ t) (hk : k < d) (u v : ℚ) :
    0 ≤ outgoing t k u + incoming t (k+1) v + coupling k u v := by
  apply (mul_nonneg_iff_of_pos_left (rate_pos ht hk)).mp
  rw [edge_square ht hk]
  positivity

theorem diagonal_identity (ht : 4 * (d + 1) ≤ t) (hk : k ≤ d) (u : ℚ) :
    diagonal t k u = ((t : ℚ) - k) * outgoing t k u + k * incoming t k u := by
  have hg := gap_bound ht hk
  have hn : gap t k ≠ 0 := by linarith
  have ha : gap t k * rate t k = gap t k - 4 := by
    unfold rate
    field_simp
  have hb : gap t k * back t k = gap t k + 4 := by
    unfold back
    field_simp
  apply mul_left_cancel₀ hn
  unfold diagonal outgoing incoming
  unfold gap at ha hb ⊢
  linear_combination -(((t : ℚ) - k) * 3^k * u^2) * ha - (k * 3 * (3 : ℚ)^k * u^2) * hb

theorem tail_nonneg (ht : 4 * (d + 1) ≤ t) (hk : k ≤ d) (u : ℚ) :
    0 ≤ tail t d k u := by
  have htk : (k : ℚ) ≤ t := by exact_mod_cast (show k ≤ t by omega)
  have hp := rate_nonneg ht hk
  unfold tail outgoing
  split
  · exact mul_nonneg (sub_nonneg.mpr htk) (by positivity)
  · exact le_rfl

theorem node_split (ht : 4 * (d + 1) ≤ t) (hk : k ≤ d) (u : ℚ)
    (no ni : ℕ) (ho : no = if k < d then t - k else 0) (hi : ni = k) :
    diagonal t k u =
      no * outgoing t k u + ni * incoming t k u + tail t d k u := by
  rw [diagonal_identity ht hk, ho, hi]
  rcases hk.eq_or_lt with eq | lt
  · simp [eq, tail, add_comm]
  · simp [lt, tail, lt.ne, Nat.cast_sub (show k ≤ t by omega)]

section Graph
variable {V : Type*} [Fintype V] [DecidableEq V]

def parents (next : V → Finset V) (j : V) : Finset V :=
  Finset.univ.filter fun i => j ∈ next i

theorem incoming_count (next : V → Finset V) (f : V → ℚ) :
    (∑ i, ∑ j ∈ next i, f j) = ∑ j, (parents next j).card * f j := by
  have e : ∀ j, (parents next j).card * f j =
      ∑ i : V, if j ∈ next i then f j else 0 := by
    intro j
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
    rfl
  simp_rw [e]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro i _
  rw [← Finset.sum_filter]
  simp

def block (t : ℕ) (level : V → ℕ) (next : V → Finset V) (u : V → ℚ) : ℚ :=
  (∑ i, diagonal t (level i) (u i)) +
  ∑ i, ∑ j ∈ next i, coupling (level i) (u i) (u j)

/-- Each adjacent pair is counted in the increasing direction only. -/
theorem layer_nonneg (ht : 4 * (d + 1) ≤ t)
    (level : V → ℕ) (next : V → Finset V) (u : V → ℚ)
    (rank : ∀ i, level i ≤ d)
    (step : ∀ i, ∀ j ∈ next i, level j = level i + 1)
    (up : ∀ i, (next i).card = if level i < d then t - level i else 0)
    (down : ∀ i, (parents next i).card = level i) :
    0 ≤ block t level next u := by
  have edges : 0 ≤ ∑ i, ∑ j ∈ next i,
      (outgoing t (level i) (u i) + incoming t (level j) (u j) +
        coupling (level i) (u i) (u j)) := by
    refine Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j hj => ?_
    have h := rank j
    rw [step i j hj] at h ⊢
    exact edge_nonneg ht h _ _
  have rem : 0 ≤ ∑ i, tail t d (level i) (u i) :=
    Finset.sum_nonneg fun i _ => tail_nonneg ht (rank i) (u i)
  have splitNode (i : V) := node_split ht (rank i) (u i) _ _ (up i) (down i)
  have indeg := incoming_count next (fun j => incoming t (level j) (u j))
  simp only [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, indeg] at edges
  unfold block
  simp only [splitNode, Finset.sum_add_distrib]
  linarith

/-- The normalization connecting the block to the lower test must be supplied. -/
theorem lower_nonpos (ht : 4 * (d + 1) ≤ t)
    (level : V → ℕ) (next : V → Finset V) (u : V → ℚ)
    (rank : ∀ i, level i ≤ d)
    (step : ∀ i, ∀ j ∈ next i, level j = level i + 1)
    (up : ∀ i, (next i).card = if level i < d then t - level i else 0)
    (down : ∀ i, (parents next i).card = level i)
    (L c : ℚ) (hc : 0 < c) (bridge : block t level next u = -c * L) : L ≤ 0 := by
  have h := layer_nonneg ht level next u rank step up down
  rw [bridge] at h
  by_contra! hp
  exact (not_lt.mpr h) (mul_neg_of_neg_of_pos (neg_neg_of_pos hc) hp)

end Graph
end TGLExt.WeightedLayers

#print axioms TGLExt.WeightedLayers.gap_bound
#print axioms TGLExt.WeightedLayers.rate_nonneg
#print axioms TGLExt.WeightedLayers.rate_pos
#print axioms TGLExt.WeightedLayers.reciprocal
#print axioms TGLExt.WeightedLayers.edge_square
#print axioms TGLExt.WeightedLayers.edge_nonneg
#print axioms TGLExt.WeightedLayers.diagonal_identity
#print axioms TGLExt.WeightedLayers.tail_nonneg
#print axioms TGLExt.WeightedLayers.node_split
#print axioms TGLExt.WeightedLayers.incoming_count
#print axioms TGLExt.WeightedLayers.layer_nonneg
#print axioms TGLExt.WeightedLayers.lower_nonpos

