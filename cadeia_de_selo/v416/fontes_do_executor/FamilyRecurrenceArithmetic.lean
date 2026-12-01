import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Tactic

set_option autoImplicit false

/-!
Arithmetic only.  No theorem in this file identifies the recurrence with
the bootstrap, proves a machine simulation, or asserts a lower bound for SAT.
The actual trace and the machine cost bridge are separate obligations.
-/
namespace TGLExt.BootstrapFamilyRecurrenceArithmetic

open Filter Asymptotics

def liveCount : ℕ → ℕ
  | 0 => 0
  | k + 1 => 2 * liveCount k + 8

@[simp] theorem liveCount_zero : liveCount 0 = 0 := rfl

@[simp] theorem liveCount_succ (k : ℕ) :
    liveCount (k + 1) = 2 * liveCount k + 8 := rfl

theorem liveCount_closed (k : ℕ) : liveCount k + 8 = 8 * 2 ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [liveCount_succ, pow_succ]
      omega

theorem firstSignal_recurrence (k : ℕ) :
    liveCount (k + 1) + 1 = 2 * (liveCount k + 1) + 7 := by
  rw [liveCount_succ]
  omega

theorem firstSignal_closed (k : ℕ) : liveCount k + 1 = 8 * 2 ^ k - 7 := by
  have h := liveCount_closed k
  omega

theorem two_pow_lt_firstSignal (k : ℕ) (hk : 1 ≤ k) :
    2 ^ k < liveCount k + 1 := by
  have htwo : 2 ≤ 2 ^ k := by
    calc
      2 = 2 ^ (1 : ℕ) := by norm_num
      _ ≤ 2 ^ k := Nat.pow_le_pow_right (by omega) hk
  have h := liveCount_closed k
  omega

theorem realPolynomial_littleO (p : Polynomial ℝ) :
    (fun k : ℕ => p.eval (k : ℝ)) =o[atTop] (fun k : ℕ => (2 : ℝ) ^ k) := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
      simpa only [Polynomial.eval_add] using hp.add hq
  | monomial d c =>
      simpa only [Polynomial.eval_monomial] using
        (isLittleO_pow_const_const_pow_of_one_lt (R := ℝ) d
          (by norm_num : (1 : ℝ) < 2)).const_mul_left c

theorem eval_nat_cast (p : Polynomial ℕ) (k : ℕ) :
    (p.map (Nat.castRingHom ℝ)).eval (k : ℝ) = ((p.eval k : ℕ) : ℝ) := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq => simp only [Polynomial.map_add, Polynomial.eval_add, Nat.cast_add, hp, hq]
  | monomial d c => simp

theorem polynomial_eventually_le_two_pow (p : Polynomial ℕ) :
    ∀ᶠ k : ℕ in atTop, p.eval k ≤ 2 ^ k := by
  have h := (realPolynomial_littleO (p.map (Nat.castRingHom ℝ))).bound
    (by norm_num : (0 : ℝ) < 1)
  filter_upwards [h] with k hk
  rw [eval_nat_cast] at hk
  have hreal : ((p.eval k : ℕ) : ℝ) ≤ (2 : ℝ) ^ k := by
    simpa only [Real.norm_natCast, norm_pow, Real.norm_ofNat, one_mul] using hk
  exact_mod_cast hreal

def inputLength (k : ℕ) : ℕ := 12 * k * k + 36 * k + 18

@[simp] theorem inputPolynomial_eval (k : ℕ) :
    (Polynomial.C 12 * Polynomial.X ^ 2 + Polynomial.C 36 * Polynomial.X +
      Polynomial.C 18 : Polynomial ℕ).eval k = inputLength k := by
  simp [inputLength, pow_two, mul_assoc]

theorem eventually_polynomial_lt_firstSignal (p : Polynomial ℕ) :
    ∀ᶠ k : ℕ in atTop, p.eval (inputLength k) < liveCount k + 1 := by
  have h := polynomial_eventually_le_two_pow (p.comp
    (Polynomial.C 12 * Polynomial.X ^ 2 + Polynomial.C 36 * Polynomial.X + Polynomial.C 18))
  filter_upwards [h, eventually_ge_atTop (1 : ℕ)] with k hk hpos
  have hle : p.eval (inputLength k) ≤ 2 ^ k := by
    simpa only [Polynomial.eval_comp, inputPolynomial_eval] using hk
  exact hle.trans_lt (two_pow_lt_firstSignal k hpos)

theorem no_fixed_polynomial_bound :
    ¬ ∃ p : Polynomial ℕ, ∀ k : ℕ, liveCount k + 1 ≤ p.eval (inputLength k) := by
  rintro ⟨p, hp⟩
  obtain ⟨k, hk⟩ := (eventually_polynomial_lt_firstSignal p).exists
  exact (Nat.not_lt_of_ge (hp k)) hk

end TGLExt.BootstrapFamilyRecurrenceArithmetic

#print axioms TGLExt.BootstrapFamilyRecurrenceArithmetic.liveCount_closed
#print axioms TGLExt.BootstrapFamilyRecurrenceArithmetic.firstSignal_closed
#print axioms TGLExt.BootstrapFamilyRecurrenceArithmetic.eventually_polynomial_lt_firstSignal
#print axioms TGLExt.BootstrapFamilyRecurrenceArithmetic.no_fixed_polynomial_bound
