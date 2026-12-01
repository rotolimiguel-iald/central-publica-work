import BellFormulaInscription
import TGLExt.PonteCookLevin

/-!
# The existing beta clock read in the canonical Bell corner

These identities connect the full formula operator to the normalized Bell
reading.  The integer budget counts spectral updates.  No operation for
computing the reading on a TM2, nor a cost bound for that operation, is assumed.
-/

set_option autoImplicit false
set_option maxHeartbeats 2000000

noncomputable section
namespace BellBetaClock

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open Codex.LeituraBeta Codex.RelogioBeta Codex.PonteLeituraBeta Codex.QuantizacaoBeta
open BellFormulaInscription

variable {n : ℕ}

def betaBellOperator (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    Matrix BellIndex BellIndex ℂ :=
  bellFormulaOperator φ (tempoPago c k)

def bellReading (c : TGLCoupling) (k : ℕ) (φ : CNF n) : ℝ :=
  (Matrix.trace (bellDensity * betaBellOperator c k φ)).re

theorem betaBellOperator_eq_normalized (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    betaBellOperator c k φ = ((normalizedSum c k φ : ℝ) : ℂ) • bellDensity := by
  rw [betaBellOperator, bellFormulaOperator_eq_partition,
    a_particao_e_a_soma_beta]
  rfl

theorem bellReading_eq_normalized (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    bellReading c k φ = normalizedSum c k φ := by
  rw [bellReading, betaBellOperator_eq_normalized, Matrix.mul_smul, bellDensity_idempotent,
    Matrix.trace_smul, bellDensity_trace]
  simp

theorem betaBellOperator_zero (c : TGLCoupling) (φ : CNF n) :
    betaBellOperator c 0 φ = bellDensity := by
  simp [betaBellOperator, tempoPago, bellFormulaOperator_zero]

theorem bellReading_zero (c : TGLCoupling) (φ : CNF n) : bellReading c 0 φ = 1 := by
  rw [bellReading, betaBellOperator_zero, bellDensity_idempotent, bellDensity_trace]
  rfl

/-- The existing finite-precision comparator applies to this Bell reading. -/
theorem bell_rational_reader_correct (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (φ : CNF n) (r : ℚ)
    (hr : |(r : ℝ) - bellReading c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ)^n)) :
    normalizedReadBit n r = true ↔ SAT φ := by
  rw [bellReading_eq_normalized] at hr
  exact normalizedReadBit_correct c (clock m n) φ (clock_sufficient c m hm n) r hr

/-- This is a representability statement, not an algorithm for producing j. -/
theorem bell_has_short_correct_word (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (φ : CNF n) :
    ∃ j : ℕ, j < 2^(n+3) ∧
      |(dyadic n j : ℝ) - bellReading c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ)^n) ∧
      (decide (2 ≤ j) = true ↔ SAT φ) := by
  obtain ⟨j, hj, hprec⟩ := normalizedSum_has_bounded_dyadic c (clock m n) φ
  have hp : |(dyadic n j : ℝ) - normalizedSum c (clock m n) φ| ≤
      1 / (4 * (2 : ℝ)^n) := by simpa [dyadic] using hprec
  refine ⟨j, dyadic_word_bound n j hj, ?_, dyadic_correct c m hm φ j hp⟩
  rwa [bellReading_eq_normalized]

/-- One fixed beta slope suffices for all inputs for the spectral clock and
word size.  This statement deliberately has no TM2 step bound. -/
theorem uniform_bell_clock_and_word (c : TGLCoupling) :
    ∃ m : ℕ, ∀ (n : ℕ) (φ : CNF n),
      clock m n ≤ (2*m)*(n+1) ∧
      ∃ j : ℕ, j < 2^(n+3) ∧
        |(dyadic n j : ℝ) - bellReading c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ)^n) ∧
        (decide (2 ≤ j) = true ↔ SAT φ) := by
  obtain ⟨m, hm⟩ := fixed_slope_exists c
  exact ⟨m, fun n φ => ⟨clock_polynomial_bound m n, bell_has_short_correct_word c m hm φ⟩⟩

end BellBetaClock

#print axioms BellBetaClock.betaBellOperator_eq_normalized
#print axioms BellBetaClock.bellReading_eq_normalized
#print axioms BellBetaClock.betaBellOperator_zero
#print axioms BellBetaClock.bellReading_zero
#print axioms BellBetaClock.bell_rational_reader_correct
#print axioms BellBetaClock.bell_has_short_correct_word
#print axioms BellBetaClock.uniform_bell_clock_and_word
