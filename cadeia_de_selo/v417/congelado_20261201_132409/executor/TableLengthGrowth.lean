import TGLExt.FamilyRecurrenceArithmetic

set_option autoImplicit false

namespace GoalPNP.TableLengthGrowth

/-- A table with `2^k` entries outgrows any polynomial in the encoded input length. -/
theorem exceeds (p : Polynomial ℕ) :
    ∃ k : ℕ, 0 < k ∧ p.eval ((k + 1) * (k + 2) + 6) < 2 ^ k := by
  let size : Polynomial ℕ := (Polynomial.X + 1) * (Polynomial.X + 2) + 6
  obtain ⟨k, hk⟩ :=
    (TGLExt.BootstrapFamilyRecurrenceArithmetic.polynomial_eventually_le_two_pow
      (p.comp size + 2)).exists
  have h : p.eval ((k + 1) * (k + 2) + 6) + 2 ≤ 2 ^ k := by
    simpa [size, Polynomial.eval_comp] using hk
  refine ⟨k, ?_, by omega⟩
  cases k with
  | zero => simp at h
  | succ n => exact Nat.succ_pos n

end GoalPNP.TableLengthGrowth

#print axioms GoalPNP.TableLengthGrowth.exceeds
