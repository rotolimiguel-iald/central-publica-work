import BellIdentityTransport
import BellBetaClock

/-!
# Correlated identity, beta evolution and the decision reading

The diagonal embedding preserves every input coordinate.  At finite beta time
the diagonal weights are nonzero, so the transported vector is recoverable.
The scalar decision reading agrees with the separately proved Bell reading.
These are semantic equalities; evaluating a global sum is not counted as one
TM2 instruction. Correctness of a supplied rational approximation is conditional;
generating it on TM2 remains unimplemented.
-/

set_option autoImplicit false
set_option maxHeartbeats 2000000

noncomputable section
namespace BellReadIdentity

open TGLExt TGLExt.TraducaoTuring BellIdentityTransport BellBetaClock
open Codex.LeituraBeta Codex.RelogioBeta Codex.PonteLeituraBeta

variable {n : ℕ}

def betaWeight (c : TGLCoupling) (k : ℕ) (φ : CNF n) (x : Fin n → Bool) : ℂ :=
  ((1 - c.beta) ^ (k * custoCNF φ x) : ℝ)

theorem betaWeight_ne_zero (c : TGLCoupling) (k : ℕ) (φ : CNF n) (x : Fin n → Bool) :
    betaWeight c k φ x ≠ 0 := by
  have hbase : 0 < 1 - c.beta := sub_pos.mpr c.beta_lt_one
  change (((1 - c.beta) ^ (k * custoCNF φ x) : ℝ) : ℂ) ≠ 0
  exact_mod_cast (ne_of_gt (pow_pos hbase (k * custoCNF φ x)))

def betaEvolve (c : TGLCoupling) (k : ℕ) (φ : CNF n) (v : (Fin n → Bool) → ℂ) :
    ((Fin n → Bool) × (Fin n → Bool)) → ℂ :=
  leftWeight (betaWeight c k φ) (duplicate v)

def recoverBeta (c : TGLCoupling) (k : ℕ) (φ : CNF n)
    (z : ((Fin n → Bool) × (Fin n → Bool)) → ℂ) : (Fin n → Bool) → ℂ :=
  fun x => recover z x / betaWeight c k φ x

theorem recover_betaEvolve (c : TGLCoupling) (k : ℕ) (φ : CNF n)
    (v : (Fin n → Bool) → ℂ) : recoverBeta c k φ (betaEvolve c k φ v) = v := by
  funext x
  simp [recoverBeta, betaEvolve, recover, leftWeight, duplicate,
    betaWeight_ne_zero c k φ x]

theorem betaEvolve_injective (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    Function.Injective (betaEvolve c k φ) := by
  intro v w h
  have hr := congrArg (recoverBeta c k φ) h
  simpa only [recover_betaEvolve] using hr

theorem betaWeight_succ (c : TGLCoupling) (k : ℕ) (φ : CNF n) (x : Fin n → Bool) :
    betaWeight c (k+1) φ x = betaWeight c 1 φ x * betaWeight c k φ x := by
  simp only [betaWeight, Nat.add_mul, Nat.one_mul, pow_add, Complex.ofReal_mul]
  ring

theorem betaEvolve_succ (c : TGLCoupling) (k : ℕ) (φ : CNF n)
    (v : (Fin n → Bool) → ℂ) :
    betaEvolve c (k+1) φ v = leftWeight (betaWeight c 1 φ) (betaEvolve c k φ v) := by
  funext p
  simp only [betaEvolve, leftWeight]
  rw [betaWeight_succ c k φ p.1]
  ring

theorem correlated_beta_read (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    weightedRead (betaWeight c k φ) (pairedUniform (Fin n → Bool)) =
      ((bellReading c k φ : ℝ) : ℂ) := by
  rw [duplicated_uniform_reads_mean, bellReading_eq_normalized]
  simp [betaWeight, normalizedSum, weightedSum]

theorem correlated_reader_correct (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (φ : CNF n) (r : ℚ)
    (hr : |(r : ℝ) -
      (weightedRead (betaWeight c (clock m n) φ) (pairedUniform (Fin n → Bool))).re| ≤
        1 / (4 * (2 : ℝ)^n)) :
    normalizedReadBit n r = true ↔ SAT φ := by
  rw [correlated_beta_read, Complex.ofReal_re] at hr
  exact bell_rational_reader_correct c m hm φ r hr

end BellReadIdentity

#print axioms BellReadIdentity.betaWeight_ne_zero
#print axioms BellReadIdentity.recover_betaEvolve
#print axioms BellReadIdentity.betaEvolve_injective
#print axioms BellReadIdentity.betaWeight_succ
#print axioms BellReadIdentity.betaEvolve_succ
#print axioms BellReadIdentity.correlated_beta_read
#print axioms BellReadIdentity.correlated_reader_correct
