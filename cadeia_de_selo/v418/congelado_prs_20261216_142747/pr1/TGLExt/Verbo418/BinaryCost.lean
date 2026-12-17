import TGLExt.Verbo418.Margin
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Finset
variable {n : ℕ}

def numerator (φ : CNF n) (k : ℕ) : ℕ :=
  ∑ x : Fin n → Bool, 2^(k*(φ.length - custoCNF φ x))

theorem cost_le (φ : CNF n) (x : Fin n → Bool) : custoCNF φ x ≤ φ.length := by
  induction φ with
  | nil => simp [custoCNF]
  | cons c t ih =>
    rw [custoCNF_cons,List.length_cons]
    split <;> omega

theorem int_bound (φ : CNF n) (k : ℕ) :
    numerator φ k ≤ 2^(n+k*φ.length) := by
  unfold numerator
  calc
    _ ≤ ∑ _x : Fin n → Bool, (2:ℕ)^(k*φ.length) := by
      apply sum_le_sum
      intro x _
      exact Nat.pow_le_pow_right (by decide) (Nat.mul_le_mul_left k (Nat.sub_le _ _))
    _ = _ := by simp [pow_add]

theorem clear_denominator (φ : CNF n) (k : ℕ) :
    (numerator φ k : ℝ) = (2:ℝ)^(k*φ.length) * beam φ k := by
  unfold numerator beam
  rw [Finset.mul_sum,Nat.cast_sum]
  apply Finset.sum_congr rfl
  intro x _
  have e : k*φ.length = k*(φ.length - custoCNF φ x) + k*custoCNF φ x := by
    rw [← Nat.left_distrib, Nat.sub_add_cancel (cost_le φ x)]
  push_cast
  rw [e,pow_add,mul_assoc,← mul_pow]
  norm_num

theorem int_decision (φ : CNF n) :
    SAT φ ↔ 7*2^φ.length*numerator φ (n+2) < 10*numerator φ (n+2+1) := by
  have e := constant_margin φ (ratio φ) (by norm_num)
  rw [ratio,lt_div_iff₀ (beam_pos φ (n+2))] at e
  rw [e]
  have scale : (0:ℝ) < 2^((n+2+1)*φ.length) := by positivity
  have r : (7:ℝ)/10 * beam φ (n+2) < beam φ (n+2+1) ↔
      7*2^φ.length*(numerator φ (n+2):ℝ) < 10*(numerator φ (n+2+1):ℝ) := by
    rw [clear_denominator,clear_denominator]
    have eq : (2:ℝ)^φ.length * (2:ℝ)^((n+2)*φ.length) = (2:ℝ)^((n+2+1)*φ.length) := by
      rw [← pow_add,Nat.add_mul (n+2) 1,one_mul,Nat.add_comm φ.length]
    rw [← mul_assoc, mul_assoc 7,eq]
    constructor
    · intro hl
      linarith [mul_lt_mul_of_pos_left hl scale]
    · intro hl
      apply (mul_lt_mul_iff_right₀ scale).mp
      linarith
  exact_mod_cast r

end Verbo418

#print axioms Verbo418.cost_le
#print axioms Verbo418.int_bound
#print axioms Verbo418.clear_denominator
#print axioms Verbo418.int_decision
