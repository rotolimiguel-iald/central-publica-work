import TGLExt.ParNaFaceDeFock
import TGLExt.Identidade
import TGLExt.SpinorToSolder
import TGLExt.LocalFilterLorentzAction
import TGLExt.TheFiveHalves

/-!
A finite construction on Herm(2). The extra operation being tested is the
joint reading of an observable and its *spectral opposite*. This opposite
is built from the two signed polarizations, independently of a spacetime
metric. It is distinct from modular conjugation on Hilbert space.
-/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace PairLaw418
open Matrix TGLExt TGLExt.ParNaFaceDeFock TGLExt.BoostEDissipador
open SpinorToSolder ChatgptAudit ChatgptAudit.Cone039
noncomputable section

def turn : M2 := matD * matS

theorem turn_square : turn * turn = -(1 : M2) := by
  unfold turn
  rw [Matrix.mul_assoc, ← Matrix.mul_assoc matS, ← neg_eq_iff_eq_neg.mpr matD_matS,
    Matrix.neg_mul, Matrix.mul_neg, Matrix.mul_assoc matD matS matS,
    matS_mul_self, Matrix.mul_one, matD_mul_self]

def opposite (X : M2) : M2 := turn * Xᵀ * (matS * matD)

theorem opposite_eq (X : M2) : opposite X = X.trace • (1 : M2) - X := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [opposite, turn, matD, matS, Matrix.mul_apply, Fin.sum_univ_two,
      Matrix.trace, Matrix.transpose_apply, Matrix.vecMul, dotProduct]

theorem opposite_twice (X : M2) : opposite (opposite X) = X := by
  rw [opposite_eq, opposite_eq]
  have ht : (X.trace • (1 : M2) - X).trace = X.trace := by
    simp [Matrix.trace_sub, Matrix.trace_smul, Matrix.trace_one]
    ring
  rw [ht, sub_sub_cancel]

theorem opposite_of_atom (P : M2) (tr : P.trace = 1) : opposite P = 1-P := by
  rw [opposite_eq, tr, one_smul]

theorem mirror_is_not_tomita (N : Identidade.Nome (Fin 2)) (tr : N.P.trace = 1) :
    opposite N.P ≠ Jconj N.P := by
  rw [N.reflexo, opposite_of_atom _ tr]
  intro h
  have e := congrArg (fun X : M2 => N.P * X) h
  change N.P * (1-N.P) = N.P * N.P at e
  rw [mul_sub, mul_one, N.releitura, sub_self] at e
  have t := congrArg Matrix.trace e
  rw [tr, Matrix.trace_zero] at t
  exact zero_ne_one t

/-- A joint operation in the algebra, followed by the given state. -/
def reading (ρ X : M2) : ℝ := (gibbs ρ (X * opposite X)).re

theorem opposite_kills_atom (P : M2) (tr : P.trace = 1) (p : P * P = P) :
    P * opposite P = 0 := by
  rw [opposite_of_atom P tr]
  exact TGLExt.TheAxiomAndTheFalseWitness.post_mul_compl p

theorem atom_reading (ρ P : M2) (tr : P.trace = 1) (p : P * P = P) :
    reading ρ P = 0 := by
  simp [reading, opposite_kills_atom P tr p, gibbs]

theorem joint_is_scalar (X : M2) : X * opposite X = X.det • (1 : M2) := by
  rw [opposite_eq]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace, Matrix.det_fin_two,
      Matrix.one_apply] <;> ring

theorem reading_forced (ρ : M2) (unit : ρ.trace = 1) (X : M2) :
    reading ρ X = X.det.re := by
  simp [reading, joint_is_scalar, gibbs, Matrix.trace_smul, unit]

theorem weight_invariance (ρ : M2) (unit : ρ.trace = 1) (u v : ℝ) (X : M2) :
    reading ρ (normalizedLocalFilter u v * X * (normalizedLocalFilter u v)ᴴ) =
    reading ρ X := by
  rw [reading_forced ρ unit, reading_forced ρ unit,
    a_forma_e_preservada_por_determinante_um _ _ (normalized_local_filter_det u v)]

theorem phase_invariance (ρ : M2) (unit : ρ.trace = 1) (u v θ : ℝ) (X : M2) :
    reading ρ (localPhase u v θ * X * (localPhase u v θ)ᴴ) = reading ρ X := by
  have h := congrArg Matrix.det (local_phase_mul_adjoint u v θ)
  rw [Matrix.det_mul, Matrix.det_one] at h
  rw [reading_forced ρ unit, reading_forced ρ unit, Matrix.det_mul, Matrix.det_mul,
    mul_comm _ X.det, mul_assoc, h, mul_one]

/-- Reciprocal weights in the notation of TheFiveHalves. -/
theorem scalar_pair (l : ℝ) (hl : l ≠ 0) (p : ℝ × ℝ) :
    (modFlow l p).1 * (modFlow l p).2 = p.1 * p.2 := by
  simp only [modFlow]
  field_simp

/-- Polarization recovers all coefficients from the reading. -/
def fromReading (ρ : M2) : Tensor4 := fun i j =>
  (reading ρ (embed (Pi.single i 1 + Pi.single j 1)) -
   reading ρ (embed (Pi.single i 1)) - reading ρ (embed (Pi.single j 1))) / 2

theorem reading_in_coordinates (ρ : M2) (unit : ρ.trace = 1) (v : Four) :
    reading ρ (embed v) = tensorQuad eta4 v := by
  rw [reading_forced ρ unit, determinant_eq_solder_form, Complex.ofReal_re]

theorem polarization_result (ρ : M2) (unit : ρ.trace = 1) : fromReading ρ = eta4 := by
  ext i j
  have h : eta4 j i = eta4 i j := congrArg (fun M : Tensor4 => M i j) eta4_symm
  simp only [fromReading, reading_in_coordinates ρ unit, tensorQuad_single_add,
    tensorQuad_single, h]
  ring

theorem reconstruct (ρ : M2) (unit : ρ.trace = 1) (v : Four) :
    tensorQuad (fromReading ρ) v = reading ρ (embed v) := by
  rw [polarization_result ρ unit, reading_in_coordinates ρ unit]

end
end PairLaw418

#print axioms PairLaw418.turn_square
#print axioms PairLaw418.opposite_eq
#print axioms PairLaw418.opposite_twice
#print axioms PairLaw418.opposite_of_atom
#print axioms PairLaw418.mirror_is_not_tomita
#print axioms PairLaw418.opposite_kills_atom
#print axioms PairLaw418.atom_reading
#print axioms PairLaw418.joint_is_scalar
#print axioms PairLaw418.reading_forced
#print axioms PairLaw418.weight_invariance
#print axioms PairLaw418.phase_invariance
#print axioms PairLaw418.scalar_pair
#print axioms PairLaw418.reading_in_coordinates
#print axioms PairLaw418.polarization_result
#print axioms PairLaw418.reconstruct
