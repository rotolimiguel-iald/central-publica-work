import TGLExt.Pareamento418.RatioGuard
set_option autoImplicit false
set_option maxHeartbeats 2400000
namespace Pair418
open TGLExt TGLExt.TraducaoTuring TGLExt.AMargemEOAcoplamento

-- A is an integer upper reading in units 1/D. B/D is a conservative gap.
def digital (n k D B A : ℕ) : Option Bool :=
  if D < A+B then some true
  else if 2^n*A^(k+1) < D^(k+1) then some false else none

theorem cross_power (n k D A : ℕ) (hd : 0 < D) :
    2^n*A^(k+1) < D^(k+1) ↔ (2:ℝ)^n * ((A:ℝ)/D)^(k+1) < 1 := by
  have hp : (0:ℝ) < D := by exact_mod_cast hd
  rw [div_pow,← mul_div_assoc,div_lt_iff₀ (by positivity),one_mul]
  norm_cast

theorem grid_cut (D B A : ℕ) (hd : 0 < D) :
    D < A+B ↔ 1-(B:ℝ)/D < (A:ℝ)/D := by
  have hp : (0:ℝ) < D := by exact_mod_cast hd
  rw [sub_lt_iff_lt_add,← add_div,lt_div_iff₀ hp,one_mul]
  norm_cast

theorem digital_correct {n : ℕ} (φ : CNF n) (β : ℝ) (h0 : 0 < β) (h1 : β < 1)
    (k D B A : ℕ) (hd : 0 < D) (gap : (B:ℝ)/D ≤ β/2)
    (lo : razao φ (1-β) k ≤ (A:ℝ)/D)
    (hi : (A:ℝ)/D ≤ razao φ (1-β) k + β/2)
    (b : Bool) (ans : digital n k D B A = some b) : b = true ↔ SAT φ := by
  have hr : 0 < 1-β := by linarith
  unfold digital at ans
  split at ans
  · next yes =>
      cases ans
      refine iff_of_true rfl ?_
      by_contra ns
      have := sem_nome_a_razao_cai φ (1-β) hr (by linarith) k ns
      linarith [(grid_cut D B A hd).mp yes]
  · split at ans
    · next no =>
        cases ans
        refine iff_of_false (by decide) ?_
        intro sat
        have pf := com_nome_o_feixe_guarda_o_um φ (1-β) hr.le (k+1) sat
        have pos : 0 < razao φ (1-β) k :=
          div_pos (o_feixe_e_positivo φ _ hr _) (o_feixe_e_positivo φ _ hr _)
        apply (not_lt_of_ge ((pf.trans (mass_bound φ _ hr k)).trans _))
          ((cross_power n k D A hd).mp no)
        exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ pos.le lo _) (by positivity)
    · contradiction

-- Index bound for any stream of nonnegative integers, calibrated or not.
theorem digital_stops (n k D B A : ℕ) (hb : 0 < B) (hd : B < D)
    (hk : (n:ℝ)*Real.log 2 < ((k:ℝ)+1)*((B:ℝ)/D)) :
    digital n k D B A ≠ none := by
  have dp : 0 < D := by omega
  have hp : (0:ℝ) < D := by exact_mod_cast dp
  have hp' : 0 < (B:ℝ)/D := by positivity
  have hq : (B:ℝ)/D < 1 := by rw [div_lt_one hp];exact_mod_cast hd
  have tail : (2:ℝ)^n * (1-(B:ℝ)/D)^(k+1) < 1 := by
    have hr : 0 < 1-(B:ℝ)/D := by linarith
    have hl : Real.log (1-(B:ℝ)/D) ≤ -((B:ℝ)/D) := by
      linarith [Real.log_le_sub_one_of_pos hr]
    have hc := mul_le_mul_of_nonneg_left hl (show (0:ℝ) ≤ (k:ℝ)+1 by positivity)
    rw [← Real.log_lt_log_iff (by positivity) (by norm_num),Real.log_one,
      Real.log_mul (by positivity) (by positivity),Real.log_pow,Real.log_pow]
    push_cast
    linarith
  unfold digital
  by_cases h : D < A+B
  · simp [h]
  have le := le_of_not_gt (mt (grid_cut D B A dp).mpr h)
  have small := (cross_power n k D A dp).mpr
    (lt_of_le_of_lt (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by positivity) le _) (by positivity)) tail)
  simp [h,small]

theorem register_limit (n k D B A w : ℕ) (dw : D ≤ 2^w) (test : ¬ D < A+B) :
    2^n*A^(k+1) ≤ 2^(n+w*(k+1)) ∧ D^(k+1) ≤ 2^(w*(k+1)) := by
  rw [pow_add (2:ℕ) n (w*(k+1)), pow_mul (2:ℕ) w (k+1)]
  have ha : A ≤ 2^w := by omega
  exact ⟨Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ha _),Nat.pow_le_pow_left dw _⟩

-- Sufficient calibration, keeping the physical coupling as a real parameter.
theorem quantize (r z β : ℝ) (pos : 0 < r) (D : ℕ) (hd : 0 < D)
    (step : 1/(D:ℝ) ≤ β/4) (hz : |z-r| < β/8) :
    let a := ⌈(z+β/8)*(D:ℝ)⌉₊
    r ≤ (a:ℝ)/D ∧ (a:ℝ)/D ≤ r + β/2 := by
  intro a
  have dp : (0:ℝ) < D := by exact_mod_cast hd
  obtain ⟨hl,hu⟩ := abs_lt.mp hz
  have low := Nat.le_ceil ((z+β/8)*(D:ℝ))
  have hpos := mul_nonneg (show 0 ≤ z+β/8 by linarith) dp.le
  have high : (a:ℝ) < (z+β/8)*(D:ℝ)+1 := Nat.ceil_lt_add_one hpos
  constructor
  · rw [le_div_iff₀ dp]
    exact (mul_le_mul_of_nonneg_right (show r ≤ z+β/8 by linarith) dp.le).trans low
  · have c : (a:ℝ)/D < (z+β/8)+1/D := by
      rw [div_lt_iff₀ dp,add_mul,div_mul_cancel₀ _ dp.ne']
      exact high
    linarith

#eval digital 2 0 100 2 100
#eval digital 2 0 100 2 98
#eval digital 2 1 100 2 20
end Pair418
#print axioms Pair418.cross_power
#print axioms Pair418.grid_cut
#print axioms Pair418.digital_correct
#print axioms Pair418.digital_stops
#print axioms Pair418.register_limit
#print axioms Pair418.quantize
