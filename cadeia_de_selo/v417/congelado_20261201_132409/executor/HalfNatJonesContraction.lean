import TGLExt.IALDJones
import TGLExt.TraducaoTuring

set_option autoImplicit false

namespace GoalPNP.HalfNatJonesContraction

open TGL.HalfNatJonesTower TGLExt TGLExt.IALDJones TGLExt.TraducaoTuring
open scoped BigOperators

noncomputable section

abbrev Bits (n : ℕ) := Fin n → Bool

/-- Read the amplitude of the fixed Jones corner against its own diagonal weight. -/
def readPair (t : ℝ) (a b : ℂ) : ℂ :=
  2 * (jonesReading halfNatJonesTower.eJones
    (ialdFlow halfNatJonesTower t (halfNatJonesTower.upper.incl ![a,b]))) 0 0

theorem readPair_mean (t : ℝ) (a b : ℂ) : readPair t a b = (a+b)/2 := by
  unfold readPair
  rw [iald_stationary, iald_reads_the_expectation]
  change 2 * (Matrix.diagonal (Function.const (Fin 2) ((2:ℂ)⁻¹ * (a+b))) * eHalf) 0 0 = _
  rw [Matrix.diagonal_mul]
  change 2 * ((2:ℂ)⁻¹ * (a+b) * 2⁻¹) = _
  ring

/-- Each application pairs the two values at the very same remaining assignment. -/
def contract (t : ℝ) : (n : ℕ) → (Bits n → ℂ) → ℂ
  | 0, w => w Fin.elim0
  | n+1, w => contract t n (fun x => readPair t (w (Fin.cons false x)) (w (Fin.cons true x)))

private theorem sum_faces {n : ℕ} (w : Bits (n+1) → ℂ) :
    (∑ z, w z) = ∑ x : Bits n, (w (Fin.cons false x) + w (Fin.cons true x)) := by
  let e := Fin.consEquiv (fun _ : Fin (n+1) => Bool)
  calc
    (∑ z, w z) = ∑ p : Bool × Bits n, w (e p) := (e.sum_comp w).symm
    _ = _ := by rw [Fintype.sum_prod_type, Fintype.sum_bool, Finset.sum_add_distrib, add_comm]; rfl

theorem contract_uniform (t : ℝ) (n : ℕ) (w : Bits n → ℂ) :
    contract t n w = (∑ z, w z) / (2:ℂ)^n := by
  induction n with
  | zero =>
    rw [contract, Fintype.sum_unique, pow_zero, div_one]
    exact congrArg w (Subsingleton.elim _ _)
  | succ n ih =>
    rw [contract, ih, sum_faces]
    simp_rw [readPair_mean, div_eq_mul_inv]
    rw [← Finset.sum_mul, pow_succ]
    ring

theorem contraction_partition {n : ℕ} (t s : ℝ) (cost : Bits n → ℕ) :
    contract t n (fun x => (Real.exp (-(s * (cost x : ℝ))) : ℂ)) =
      ((particao cost s / (2:ℝ)^n : ℝ) : ℂ) := by
  rw [contract_uniform]
  simp [particao]

/-- The stationary two-face Jones reads compose to the same scalar as the
inscribed psion reading at finite time, for every cost landscape. -/
theorem contraction_psion {n : ℕ} {L : ImportedSQ.LightOneParticle}
    (C : ImportedSQ.FockCertificate L) (t s : ℝ) (cost : Bits n → ℕ) :
    contract t n (fun x => (Real.exp (-(s * (cost x : ℝ))) : ℂ)) =
      TheKeyIsTheReader.reader C (travaInscrita C cost s) := by
  rw [contraction_partition, o_psion_le_z]
  simp [Bits]

end
end GoalPNP.HalfNatJonesContraction

#print axioms GoalPNP.HalfNatJonesContraction.readPair_mean
#print axioms GoalPNP.HalfNatJonesContraction.contract_uniform
#print axioms GoalPNP.HalfNatJonesContraction.contraction_psion
