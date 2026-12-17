import TGLExt.RelogioBeta
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Gap418
open TGLExt Codex.RelogioBeta

def amplified (b : ℝ) (m : ℕ) := 1 - (1-b)^m

theorem gain_identity (b : ℝ) (m : ℕ) :
    amplified b m = b * ∑ j ∈ Finset.range m, (1-b)^j := by
  unfold amplified
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ,mul_add,← ih,pow_succ]
    ring

theorem half_block (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m:ℝ)) : (1-c.beta)^m < 1/2 := by
  have hb := c.beta_pos
  have hr : 0 < 1-c.beta := by linarith [c.beta_lt_one]
  have ll : c.beta ≤ -Real.log (1-c.beta) := by linarith [Real.log_le_sub_one_of_pos hr]
  rw [div_lt_iff₀ hb] at hm
  rw [← Real.log_lt_log_iff (by positivity : 0 < (1-c.beta)^m)
    (by norm_num : (0:ℝ) < 1/2),Real.log_pow,Real.log_div (by norm_num) (by norm_num),Real.log_one]
  linarith [mul_le_mul_of_nonneg_left ll (show 0 ≤ (m:ℝ) by positivity)]

theorem exact_fifth (b : ℝ) (m : ℕ) :
    (2/5:ℝ)*amplified b m = 1/5 ↔ (1-b)^m = 1/2 := by
  unfold amplified
  constructor <;> intro h <;> linarith

theorem integer_margin (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m:ℝ)) :
    1/5 < (2/5:ℝ)*amplified c.beta m := by
  unfold amplified
  linarith [half_block c m hm]

theorem geometric_clock (b : ℝ) (m n : ℕ) (hp : 0 < 1-b)
    (hm : (1-b)^m ≤ 1/2) :
    (2:ℝ)^n * (1-b)^(clock m n) ≤ ((1-b)^m)^2 := by
  rw [clock,pow_mul,pow_add,← mul_assoc,← mul_pow]
  have hh : 2*(1-b)^m ≤ 1 := by linarith
  exact mul_le_of_le_one_left (by positivity) (pow_le_one₀ (by positivity) hh)

end Gap418

#print axioms Gap418.gain_identity
#print axioms Gap418.half_block
#print axioms Gap418.exact_fifth
#print axioms Gap418.integer_margin
#print axioms Gap418.geometric_clock
