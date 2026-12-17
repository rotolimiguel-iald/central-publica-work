import TGLExt.Vao418.Stable
set_option autoImplicit false
set_option maxHeartbeats 3500000
noncomputable section
namespace Gap418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Finset
variable {n : ℕ}

theorem power_lip {a b : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2)
    (hb : 0 ≤ b) (hb2 : b ≤ 1/2) (k : ℕ) : |a^k-b^k| ≤ |a-b| := by
  induction k with
  | zero => simp [abs_nonneg]
  | succ k ih =>
    cases k with
    | zero => simp
    | succ k =>
      rw [show a^(k+1+1)-b^(k+1+1) =
          a*(a^(k+1)-b^(k+1)) + (a-b)*b^(k+1) by ring]
      apply (abs_add_le _ _).trans
      rw [abs_mul,abs_mul,abs_of_nonneg ha,abs_of_nonneg (show 0 ≤ b^(k+1) by positivity)]
      have l := mul_le_mul ha2 ih (abs_nonneg _) (by norm_num)
      have r := mul_le_mul_of_nonneg_left (upper_power hb hb2 k) (abs_nonneg (a-b))
      linarith

theorem sample_lip (φ : CNF n) {a b : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2)
    (hb : 0 ≤ b) (hb2 : b ≤ 1/2) (k : ℕ) :
    |sampleAt φ a k - sampleAt φ b k| ≤ (2:ℝ)^n * |a-b| := by
  unfold sampleAt mass
  rw [← Finset.sum_sub_distrib]
  apply (Finset.abs_sum_le_sum_abs _ _).trans
  calc
    _ ≤ ∑ _x : Fin n → Bool, |a-b| := by
      apply Finset.sum_le_sum
      intro x _
      rw [← pow_mul,← pow_mul]
      exact power_lip ha ha2 hb hb2 _
    _ = _ := by
      rw [Finset.sum_const,Finset.card_univ,Fintype.card_fun,Fintype.card_bool,
        Fintype.card_fin,nsmul_eq_mul]
      push_cast
      rfl

theorem finite_calibration (φ : CNF n) {a b : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2)
    (hb : 0 ≤ b) (hb2 : b ≤ 1/2) (close : |a-b| ≤ 1/(2:ℝ)^(n+7))
    (d : ℕ) (budget : n+3 ≤ tri d) (f : ℕ → ℝ)
    (err : ∀ i, i ≤ d → |f i - sampleAt φ a i| ≤ 1/128) :
    ⌊sieve b f d 0 + 1/2⌋₊ = models φ := by
  apply recover φ hb hb2 d budget f
  intro i hi
  have h := (sample_lip φ ha ha2 hb hb2 i).trans
    (mul_le_mul_of_nonneg_left close (by positivity))
  have s : (2:ℝ)^n * (1/2^(n+7)) = 1/128 := by
    rw [pow_add]
    field_simp
    norm_num
  rw [s] at h
  apply (abs_sub_le _ (sampleAt φ a i) _).trans
  linarith [err i hi]

/-- Integer triangle with one common denominator per row. -/
def denom (B p : ℤ) : ℕ → ℤ
  | 0 => 128
  | j+1 => denom B p j * (B^(j+1)-p^(j+1))

def top (B p : ℤ) (v : ℕ → ℤ) : ℕ → ℕ → ℤ
  | 0, i => v i
  | j+1, i => B^(j+1)*top B p v j (i+1) - p^(j+1)*top B p v j i

theorem quotient_row (B p : ℤ) (hB : 0 < B) (v : ℕ → ℤ) (d i : ℕ) :
    sieve ((p:ℝ)/B) (fun k => (v k:ℝ)/128) d i =
    (top B p v d i:ℝ)/(denom B p d:ℝ) := by
  induction d generalizing i with
  | zero => simp [sieve,top,denom]
  | succ d ih =>
    have hb : (B:ℝ)^(d+1) ≠ 0 := by positivity
    rw [sieve,ih,ih,top,denom,div_pow]
    push_cast
    generalize (denom B p d:ℝ) = D
    generalize (top B p v d i:ℝ) = x
    generalize (top B p v d (i+1):ℝ) = y
    generalize (p:ℝ)^(d+1) = P
    generalize (B:ℝ)^(d+1) = Q at hb ⊢
    by_cases hd : D = 0
    · simp [hd]
    by_cases he : Q = P
    · subst P
      simp [div_self hb]
    have hm : Q - P ≠ 0 := sub_ne_zero.mpr he
    rw [show 1-P/Q=(Q-P)/Q by field_simp]
    field_simp


theorem integer_count (φ : CNF n) {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2)
    (B p : ℤ) (hB : 0 < B) (hb : 0 ≤ (p:ℝ)/B) (hb2 : (p:ℝ)/B ≤ 1/2)
    (close : |a-(p:ℝ)/B| ≤ 1/(2:ℝ)^(n+7))
    (d : ℕ) (budget : n+3 ≤ tri d) (v : ℕ → ℤ)
    (err : ∀ i, i ≤ d → |(v i:ℝ)/128 - sampleAt φ a i| ≤ 1/128) :
    ⌊(top B p v d 0:ℝ)/(denom B p d:ℝ) + 1/2⌋₊ = models φ := by
  rw [← quotient_row B p hB]
  exact finite_calibration φ ha ha2 hb hb2 close d budget _ err

end Gap418

#print axioms Gap418.power_lip
#print axioms Gap418.sample_lip
#print axioms Gap418.finite_calibration
#print axioms Gap418.quotient_row
#print axioms Gap418.integer_count
