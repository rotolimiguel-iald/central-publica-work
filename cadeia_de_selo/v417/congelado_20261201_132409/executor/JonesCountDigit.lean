import ExactReturnInteger
import TGLExt.SondaContagem

set_option autoImplicit false

namespace GoalPNP.JonesCountDigit

open TGLExt.TraducaoTuring TGLExt.SondaContagem GoalPNP.ExactReturnInteger
variable {n : ℕ}

def frequency (φ : CNF n) (j : ℕ) : ℕ :=
  (Finset.univ.filter (fun x => custoCNF φ x = j)).card

private def radix (n : ℕ) := 2^(n+1)

private theorem frequency_lt (φ : CNF n) (j : ℕ) : frequency φ j < radix n := by
  have h : frequency φ j ≤ Fintype.card (Fin n → Bool) := Finset.card_le_univ _
  have card : Fintype.card (Fin n → Bool) = 2^n := by simp
  rw [card] at h
  exact h.trans_lt (Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self _))

/-- The integer consisting only of cost bins zero through j, in decreasing place value. -/
private def packedThrough (φ : CNF n) (j : ℕ) : ℕ :=
  ∑ x : Fin n → Bool, if custoCNF φ x ≤ j then (radix n)^(j - custoCNF φ x) else 0

private theorem prefix_zero (φ : CNF n) : packedThrough φ 0 = frequency φ 0 := by simp [packedThrough,frequency]

private theorem prefix_succ (φ : CNF n) (j : ℕ) :
    packedThrough φ (j+1) = packedThrough φ j * radix n + frequency φ (j+1) := by
  have unit : frequency φ (j+1) =
      ∑ x : Fin n → Bool, if custoCNF φ x = j+1 then (1:ℕ) else 0 := by simp [frequency]
  rw [unit]
  unfold packedThrough
  rw [Finset.sum_mul, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro x _
  by_cases h : custoCNF φ x ≤ j
  · have le : custoCNF φ x ≤ j+1 := by omega
    have ne : custoCNF φ x ≠ j+1 := by omega
    have e : j+1-custoCNF φ x = (j-custoCNF φ x)+1 := by omega
    simp [h,le,ne,e,pow_succ]
  · by_cases e : custoCNF φ x = j+1
    · simp [e]
    · have high : ¬ custoCNF φ x ≤ j+1 := by omega
      simp [h,e,high]

private theorem numerator_eq_prefix (φ : CNF n) : numerator φ = packedThrough φ φ.length := by
  unfold numerator packedThrough places radix
  apply Finset.sum_congr rfl
  intro x _
  rw [if_pos (show custoCNF φ x ≤ φ.length from List.countP_le_length ..), ← pow_mul]

private theorem prefix_div (φ : CNF n) (j : ℕ) : packedThrough φ (j+1) / radix n = packedThrough φ j := by
  rw [prefix_succ,Nat.mul_comm (packedThrough φ j) (radix n),
    Nat.mul_add_div (show 0 < radix n by unfold radix; positivity),Nat.div_eq_of_lt (frequency_lt φ (j+1)),
    Nat.add_zero]

private theorem shift (φ : CNF n) (k i : ℕ) (hi : i ≤ k) :
    packedThrough φ k / (radix n)^i = packedThrough φ (k-i) := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [pow_succ, ← Nat.div_div_eq_div_mul, ih (by omega)]
    conv_lhs => rw [show k-i = k-(i+1)+1 by omega]
    exact prefix_div φ _

/-- The quotient is the exact model count for every CNF, including empty arities and lists. -/
theorem model_count (φ : CNF n) :
    numerator φ / 2 ^ places n φ.length = contaSolucoes φ := by
  rw [numerator_eq_prefix, places, pow_mul]
  change packedThrough φ φ.length / radix n ^ φ.length = _
  rw [shift φ _ _ le_rfl, Nat.sub_self, prefix_zero]
  rfl

-- Histogram digits

/-- One natural division and one remainder recover the number of assignments of cost j. -/
theorem histogram_digit (φ : CNF n) (j : ℕ) (hj : j ≤ φ.length) :
    numerator φ / 2 ^ places n (φ.length-j) % (2^(n+1)) = frequency φ j := by
  rw [numerator_eq_prefix,places,pow_mul]
  change packedThrough φ φ.length / (radix n)^(φ.length-j) % radix n = _
  rw [shift _ _ _ (Nat.sub_le ..),show φ.length-(φ.length-j) = j by omega]
  cases j with
  | zero => rw [prefix_zero,Nat.mod_eq_of_lt (frequency_lt φ 0)]
  | succ j =>
    rw [prefix_succ,Nat.mul_comm (packedThrough φ j) (radix n),Nat.mul_add_mod,
      Nat.mod_eq_of_lt (frequency_lt φ (j+1))]

end GoalPNP.JonesCountDigit

#print axioms GoalPNP.JonesCountDigit.model_count
#print axioms GoalPNP.JonesCountDigit.histogram_digit
