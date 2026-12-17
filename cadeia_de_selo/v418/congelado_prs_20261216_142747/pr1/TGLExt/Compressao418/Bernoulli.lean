import TGLExt.Compressao418.SubsetLayers
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
# Matrix entries of the weighted Bernoulli block
For independent violation bits of probability 1/4, the basis indexed by S
is a product of centered coordinates. Multiplication by a single coordinate
connects only neighboring subsets and the original subset.
-/
set_option autoImplicit false
set_option maxHeartbeats 750000
namespace TGLExt.WeightedLayers

variable {t d : ℕ}

def prob (b : Fin t → Bool) : ℚ :=
  ∏ i, if b i then (1/4 : ℚ) else 3/4

def phi (s : Finset (Fin t)) (b : Fin t → Bool) : ℚ :=
  ∏ i ∈ s, if b i then (3 : ℚ) else -1

def center (u : Bool) : ℚ := if u then 3 else -1

def overlap (s y : Finset (Fin t)) : ℚ :=
  ∑ b : Fin t → Bool, prob b * (phi s b * phi y b)

def oneSite (s y : Finset (Fin t)) (i : Fin t) (u : Bool) : ℚ :=
  (if u then (1/4 : ℚ) else 3/4) *
    ((if i ∈ s then center u else 1) * (if i ∈ y then center u else 1))

theorem phi_full (s : Finset (Fin t)) (b : Fin t → Bool) :
    phi s b = ∏ i, if i ∈ s then center (b i) else 1 := by
  rw [← Finset.prod_filter]
  simp [phi, center]

theorem overlap_factor (s y : Finset (Fin t)) :
    overlap s y = ∏ i, ∑ u : Bool, oneSite s y i u := by
  rw [Fintype.prod_sum (κ := fun _ : Fin t => Bool)]
  unfold overlap
  refine Finset.sum_congr rfl ?_
  intro b _
  rw [phi_full, phi_full]
  simp only [prob, oneSite, Finset.prod_mul_distrib]

theorem orthogonal (s y : Finset (Fin t)) :
    overlap s y = if s = y then (3 : ℚ)^y.card else 0 := by
  rw [overlap_factor]
  by_cases e : s = y
  · subst y
    rw [if_pos rfl]
    have h (i : Fin t) :
        (∑ u : Bool, oneSite s s i u) = if i ∈ s then (3 : ℚ) else 1 := by
      by_cases hi : i ∈ s <;> norm_num [Fintype.sum_bool, oneSite, center, hi]
    simp_rw [h]
    rw [← Finset.prod_filter]
    simp
  · rw [if_neg e]
    have diff : ∃ i, ¬ (i ∈ s ↔ i ∈ y) := by
      by_contra! same
      exact e (Finset.ext same)
    obtain ⟨i,hi⟩ := diff
    refine Finset.prod_eq_zero (Finset.mem_univ i) ?_
    by_cases hs : i ∈ s
    · have hy : i ∉ y := fun h => hi ⟨fun _ => h, fun _ => hs⟩
      norm_num [Fintype.sum_bool, oneSite, center, hs, hy]
    · have hy : i ∈ y := by
        by_contra no
        exact hi (iff_of_false hs no)
      norm_num [Fintype.sum_bool, oneSite, center, hs, hy]

theorem center_square (u : Bool) : center u * center u = 2 * center u + 3 := by
  cases u <;> norm_num [center]

theorem phi_insert {i : Fin t} {s : Finset (Fin t)} (hi : i ∉ s) (b : Fin t → Bool) :
    phi (insert i s) b = center (b i) * phi s b := by
  exact Finset.prod_insert hi

theorem phi_lower {i : Fin t} {s : Finset (Fin t)} (hi : i ∈ s) (b : Fin t → Bool) :
    center (b i) * phi s b = 2 * phi s b + 3 * phi (s.erase i) b := by
  have h := phi_insert (Finset.notMem_erase i s) b
  rw [Finset.insert_erase hi] at h
  rw [h, ← mul_assoc, center_square, add_mul, mul_assoc]

def hit (s y : Finset (Fin t)) (i : Fin t) : ℚ :=
  ∑ b : Fin t → Bool, prob b * (center (b i) * phi s b * phi y b)

theorem lower_hit {s : Finset (Fin t)} (y : Finset (Fin t)) {i : Fin t} (hi : i ∈ s) :
    hit s y i = 2 * overlap s y + 3 * overlap (s.erase i) y := by
  unfold hit overlap
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl ?_
  intro b _
  rw [phi_lower hi]
  ring

theorem upper_hit {s : Finset (Fin t)} (y : Finset (Fin t)) {i : Fin t} (hi : i ∉ s) :
    hit s y i = overlap (insert i s) y := by
  unfold hit overlap
  simp_rw [phi_insert hi]

theorem hit_formula (s y : Finset (Fin t)) (i : Fin t) :
    hit s y i = (if i ∈ s then 2 * overlap s y else 0) +
      (if i ∉ s ∧ insert i s = y then (3 : ℚ)^s.card * 3 else 0) +
      (if i ∉ y ∧ insert i y = s then (3 : ℚ)^y.card * 3 else 0) := by
  by_cases hi : i ∈ s
  · have iffErase : s.erase i = y ↔ i ∉ y ∧ insert i y = s := by
      constructor
      · rintro rfl
        exact ⟨Finset.notMem_erase i s, Finset.insert_erase hi⟩
      · rintro ⟨h, he⟩
        rw [← he, Finset.erase_insert h]
    rw [lower_hit y hi, orthogonal (s.erase i) y]
    simp only [hi, not_true_eq_false, false_and, if_false, if_true, add_zero, ← iffErase]
    split <;> ring
  · have no : ¬ (i ∉ y ∧ insert i y = s) := by
      intro h
      exact hi (h.2 ▸ Finset.mem_insert_self i y)
    rw [upper_hit y hi, orthogonal]
    by_cases h : insert i s = y
    · subst y
      simp [hi, Finset.card_insert_of_notMem hi, pow_succ]
    · simp [hi, h, no]

theorem edge_sum (s y : Node t d) :
    (∑ i, if i ∉ s.val ∧ insert i s.val = y.val then (3 : ℚ)^s.val.card * 3 else 0) =
      if y ∈ children s then (3 : ℚ)^(level s) * 3 else 0 := by
  by_cases e : y ∈ children s
  · obtain ⟨i,hi,he⟩ := (mem_children s y).mp e
    rw [if_pos e, Finset.sum_eq_single_of_mem i (Finset.mem_univ i)]
    · exact if_pos ⟨hi,he⟩
    · intro j _ ne
      apply if_neg
      rintro ⟨hj,je⟩
      have hjy : j ∈ y.val := je ▸ Finset.mem_insert_self j s.val
      rw [← he] at hjy
      exact ne ((Finset.mem_insert.mp hjy).resolve_right hj)
  · rw [if_neg e]
    refine Finset.sum_eq_zero fun i _ => if_neg ?_
    exact fun h => e ((mem_children s y).mpr ⟨i,h⟩)

theorem split_energy (b : Fin t → Bool) :
    (∑ i, if b i then (4 : ℚ) else 0) - 4 =
      ((t : ℚ) - 4) + ∑ i, center (b i) := by
  have h (i : Fin t) : (if b i then (4 : ℚ) else 0) = 1 + center (b i) := by
    cases e : b i <;> norm_num [center]
  simp_rw [h]
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  ring

theorem split_entry (s y : Finset (Fin t)) :
    (∑ b : Fin t → Bool, prob b * ((∑ i, (if b i then (4:ℚ) else 0)) - 4) *
      (phi s b * phi y b)) = ((t:ℚ) - 4) * overlap s y + ∑ i, hit s y i := by
  unfold hit overlap
  rw [Finset.mul_sum, Finset.sum_comm (s := Finset.univ) (t := (Finset.univ : Finset (Fin t → Bool))),
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl ?_
  intro b _
  rw [split_energy]
  simp only [← Finset.mul_sum, ← Finset.sum_mul]
  ring

theorem kernel_entry (s y : Node t d) :
    (∑ b : Fin t → Bool, prob b * ((∑ i, (if b i then (4:ℚ) else 0)) - 4) *
      (phi s.val b * phi y.val b)) =
      (if s = y then (3:ℚ)^(level s) * ((t:ℚ) + 2*(level s:ℚ) - 4) else 0) +
      (if y ∈ children s then (3:ℚ)^(level s) * 3 else 0) +
      (if s ∈ children y then (3:ℚ)^(level y) * 3 else 0) := by
  rw [split_entry]
  simp_rw [hit_formula]
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, edge_sum s y, edge_sum y s,
    ← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, orthogonal]
  have filt : (Finset.univ.filter (fun i => i ∈ s.val)) = s.val := by ext; simp
  rw [filt]
  by_cases e : s = y
  · subst y
    simp only [if_true, level]
    ring
  · have ne : s.val ≠ y.val := fun h => e (Subtype.ext h)
    simp [ne, e]

end TGLExt.WeightedLayers

#print axioms TGLExt.WeightedLayers.phi_full
#print axioms TGLExt.WeightedLayers.overlap_factor
#print axioms TGLExt.WeightedLayers.orthogonal
#print axioms TGLExt.WeightedLayers.center_square
#print axioms TGLExt.WeightedLayers.phi_insert
#print axioms TGLExt.WeightedLayers.phi_lower
#print axioms TGLExt.WeightedLayers.lower_hit
#print axioms TGLExt.WeightedLayers.upper_hit
#print axioms TGLExt.WeightedLayers.hit_formula
#print axioms TGLExt.WeightedLayers.edge_sum
#print axioms TGLExt.WeightedLayers.split_energy
#print axioms TGLExt.WeightedLayers.split_entry
#print axioms TGLExt.WeightedLayers.kernel_entry

