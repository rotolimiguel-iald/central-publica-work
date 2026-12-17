import TGLExt.Escolha418.LinearDeadline
/- How much information is the lens asked to supply?
   Absolute accuracy before and after clipping are different specifications. -/
set_option autoImplicit false
namespace Relay418
open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda TGLExt.AContagemEACarga Lens418

variable {n : ℕ} (c : Lens418.Bits n → ℕ) (s : ℝ)
noncomputable def numberOf := (Finset.univ.filter fun x => c x = 0).card

theorem partition_band (t : cauda c s ≤ 1/3) :
    (numberOf c : ℝ) ≤ particao c s ∧ particao c s ≤ (numberOf c : ℝ) + 1/3 := by
  have a := a_cauda_nao_e_negativa c s
  unfold cauda at a t
  unfold numberOf
  constructor <;> linarith

theorem exact_count_band (t : cauda c s ≤ 1/3) (z : ℝ)
    (e : |z - particao c s| < 1/3) :
    (numberOf c : ℝ) ≤ z + 1/3 ∧ z + 1/3 < (numberOf c : ℝ) + 1 := by
  obtain ⟨a,b⟩ := partition_band c s t
  obtain ⟨d,f⟩ := abs_lt.mp e
  constructor <;> linarith

theorem exact_count (t : cauda c s ≤ 1/3) (z : ℝ)
    (e : |z - particao c s| < 1/3) :
    ⌊z + 1/3⌋₊ = numberOf c := by
  have b := exact_count_band c s t z e
  exact (Nat.floor_eq_iff (le_trans (Nat.cast_nonneg _) b.1)).mpr b

noncomputable def clip (z : ℝ) := min 1 z

theorem clipped_sum (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    clip (u + v) = clip (clip u + clip v) := by
  unfold clip
  rcases le_total 1 u with a|a
  · rw [min_eq_left a,min_eq_left (show 1 ≤ u + v by linarith)]
    exact (min_eq_left (le_add_of_nonneg_right (le_min (by norm_num) hv))).symm
  · rw [min_eq_right a]
    rcases le_total 1 v with b|b
    · rw [min_eq_left b,min_eq_left (show 1 ≤ u+v by linarith),min_eq_left (show 1 ≤ u+1 by linarith)]
    · rw [min_eq_right b]

theorem cases_clip (t : cauda c s ≤ 1/3) :
    ((∃ x, c x = 0) → clip (particao c s) = 1) ∧
    ((¬ ∃ x, c x = 0) → 0 ≤ clip (particao c s) ∧ clip (particao c s) ≤ 1/3) := by
  obtain ⟨a,b⟩ := partition_band c s t
  constructor
  · rintro ⟨x,hx⟩
    have u : 0 < numberOf c := Finset.card_pos.mpr ⟨x,by simp [hx]⟩
    have r : (1:ℝ) ≤ numberOf c := by exact_mod_cast (show 1 ≤ numberOf c from u)
    exact min_eq_left (r.trans a)
  · intro h
    have u : numberOf c = 0 := by
      apply Finset.card_eq_zero.mpr
      apply Finset.filter_eq_empty_iff.mpr
      exact fun x _ hx => h ⟨x,hx⟩
    rw [u,Nat.cast_zero] at a b
    unfold clip
    exact ⟨le_min (by norm_num) a,(min_le_right _ _).trans (by linarith)⟩

theorem clipped_reading (t : cauda c s ≤ 1/3) (z : ℝ)
    (h : |z - clip (particao c s)| ≤ 1/6) :
    (∃ x, c x = 0) ↔ 2/3 ≤ z := by
  obtain ⟨a,b⟩ := cases_clip c s t
  obtain ⟨d,f⟩ := abs_le.mp h
  constructor
  · intro yes
    linarith [a yes]
  · intro hz
    by_contra no
    linarith [(b no).2]

noncomputable def reportBit (b : Bool) : ℝ := if b then 1 else 1/6

theorem clipped_from_bit (t : cauda c s ≤ 1/3) (b : Bool)
    (e : b = true ↔ ∃ x, c x = 0) :
    |reportBit b - clip (particao c s)| ≤ 1/6 := by
  obtain ⟨a,d⟩ := cases_clip c s t
  cases b with
  | false =>
    obtain ⟨h,i⟩ := d (fun q => Bool.false_ne_true (e.mpr q))
    change |(1:ℝ)/6 - clip (particao c s)| ≤ 1/6
    apply abs_le.mpr
    constructor <;> linarith
  | true =>
    rw [a (e.mp rfl)]
    norm_num [reportBit]

theorem clipping_before_a_discount_can_fail :
    clip ((1/2) * 2) ≠ clip ((1/2) * clip 2) := by norm_num [clip]

end Relay418
#print axioms Relay418.partition_band
#print axioms Relay418.exact_count_band
#print axioms Relay418.exact_count
#print axioms Relay418.clipped_sum
#print axioms Relay418.cases_clip
#print axioms Relay418.clipped_reading
#print axioms Relay418.clipped_from_bit
#print axioms Relay418.clipping_before_a_discount_can_fail
