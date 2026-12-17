import TGLExt.Compressao418.Basis
import TGLExt.Compressao418.Bernoulli
set_option autoImplicit false
set_option maxHeartbeats 900000
namespace Residual418
open TGLExt.WeightedLayers
noncomputable section
variable {t d : ℕ}

def testScore (r : (Fin t → Bool) → ℚ) : ℚ :=
  ∑ b, prob b * (1 - ∑ i, (if b i then (1:ℚ) else 0)) * (r b)^2

def readPolynomial (a : Node t d → ℚ) (b : Fin t → Bool) : ℚ :=
  ∑ s, a s * binaryMonomial s b

theorem four_times (b : Fin t → Bool) :
    (∑ i, if b i then (4:ℚ) else 0) = 4 * ∑ i, if b i then (1:ℚ) else 0 := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  cases b i <;> simp

theorem nonpositive_score (ht : 4 * (d+1) ≤ t) (a : Node t d → ℚ) :
    testScore (readPolynomial a) ≤ 0 := by
  let w := fun b : Fin t → Bool => prob b * ((∑ i, (if b i then (4:ℚ) else 0))-4)
  have mat : ∀ s y : Node t d,
      (∑ b, w b * (charPoly s b * charPoly y b)) = gramEntry s y :=
    fun s y => kernel_entry s y
  have hp := weighted_layer_test ht w charPoly (bernoulliCoeff a) mat
  have he : (∑ b, w b * (∑ s, bernoulliCoeff a s * charPoly s b)^2) =
      -4 * testScore (readPolynomial a) := by
    unfold testScore readPolynomial
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro b _
    unfold w
    rw [four_times,basis_change]
    ring
  rw [he] at hp
  linarith

theorem necessary_degree (a : Node t d → ℚ)
    (accepted : 0 < testScore (readPolynomial a)) : t < 4 * (d+1) := by
  by_contra! ht
  exact (not_lt.mpr (nonpositive_score ht a)) accepted

theorem paired_nonpositive (ht : 4 * (d+1) ≤ t) (a b : Node t d → ℚ) :
    (testScore (readPolynomial a) + testScore (readPolynomial b)) / 2 ≤ 0 :=
  div_nonpos_of_nonpos_of_nonneg (add_nonpos (nonpositive_score ht a)
    (nonpositive_score ht b)) (by norm_num)
end
end Residual418

#print axioms Residual418.four_times
#print axioms Residual418.nonpositive_score
#print axioms Residual418.necessary_degree
#print axioms Residual418.paired_nonpositive
