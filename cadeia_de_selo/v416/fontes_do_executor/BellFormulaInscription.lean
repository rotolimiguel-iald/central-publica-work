import TGLExt.TraducaoTuring
import BellDiagonalRead

/-!
# Finite Bell inscription of the formula operator

This is a semantic identity for a rectangular matrix.  The domain retains the
assignment space and the diagonal retains the formula.  No cost bound for
constructing, applying, or reading this matrix is asserted.  In particular,
the finite Bell space is not equipped with a FockCertificate.
-/

set_option autoImplicit false
set_option maxHeartbeats 4000000

noncomputable section
namespace BellFormulaInscription

open Matrix TGLExt TGLExt.PsionCanto TGLExt.TraducaoTuring

abbrev BellIndex := Fin 2 × Fin 2

variable (X : Type) [Fintype X] [DecidableEq X]

/-- The rectangular rank-one inscription |Bell><uniform|. -/
def bellInscription : Matrix BellIndex X ℂ :=
  fun p x => bellVec p * star (WithLp.ofLp (uniforme X) x)

/-- The full formula diagonal is transported before compression. -/
def bellInscribedDiagonal (w : X → ℂ) : Matrix BellIndex BellIndex ℂ :=
  bellInscription X * Matrix.diagonal w * (bellInscription X).conjTranspose

omit [DecidableEq X] in
lemma uniform_coordinate_square (x : X) :
    star (WithLp.ofLp (uniforme X) x) * WithLp.ofLp (uniforme X) x =
      (Fintype.card X : ℂ)⁻¹ := by
  simp only [uniforme, WithLp.ofLp_toLp, Complex.star_def, Complex.conj_ofReal]
  rw [← Complex.ofReal_mul, ← mul_inv, Real.mul_self_sqrt (Nat.cast_nonneg _)]
  simp

lemma bell_corner_eq_density : cornerOf bellVec = bellDensity := by
  rw [← psionCorner_is_the_corner_of_bellVec]
  change TGL.GravitonShadow.bellProjector = bellDensity
  exact TGLExt.BellDiagonalRead.bellDensity_eq_projector.symm

theorem bellInscribedDiagonal_eq_mean_bell (w : X → ℂ) :
    bellInscribedDiagonal X w =
      ((∑ x, w x) / (Fintype.card X : ℂ)) • bellDensity := by
  rw [← bell_corner_eq_density]
  ext p q
  change (∑ x, (bellInscription X * Matrix.diagonal w) p x *
    star (bellInscription X q x)) = _
  simp only [Matrix.mul_diagonal,
    Matrix.conjTranspose_apply, bellInscription, star_mul, star_star,
    Matrix.smul_apply, smul_eq_mul, cornerOf, Matrix.vecMulVec_apply, Pi.star_apply]
  calc
    (∑ x, bellVec p * star (WithLp.ofLp (uniforme X) x) * w x *
        (WithLp.ofLp (uniforme X) x * star (bellVec q))) =
        ∑ x, w x * (Fintype.card X : ℂ)⁻¹ * (bellVec p * star (bellVec q)) := by
      apply Finset.sum_congr rfl
      intro x _
      rw [← uniform_coordinate_square X x]
      ring
    _ = ((∑ x, w x) / (Fintype.card X : ℂ)) *
        (bellVec p * star (bellVec q)) := by
      rw [← Finset.sum_mul, ← Finset.sum_mul, div_eq_mul_inv]

/-- The original spectral lock, inscribed on an actual Bell pair. -/
def bellLockedOperator (c : X → ℕ) (s : ℝ) : Matrix BellIndex BellIndex ℂ :=
  bellInscribedDiagonal X (fun x => ((Real.exp (-(s * (c x : ℝ)))) : ℂ))

theorem bellLockedOperator_eq_partition (c : X → ℕ) (s : ℝ) :
    bellLockedOperator X c s =
      ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) • bellDensity := by
  rw [bellLockedOperator, bellInscribedDiagonal_eq_mean_bell]
  congr 1
  simp [particao]

/-- Reading the compressed operator on its Bell support returns the same
normalized partition, with no assumption about a finite Fock certificate. -/
theorem bell_reads_partition (c : X → ℕ) (s : ℝ) :
    Matrix.trace (bellDensity * bellLockedOperator X c s) =
      ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) := by
  rw [bellLockedOperator_eq_partition, Matrix.mul_smul,
    bellDensity_idempotent, Matrix.trace_smul, bellDensity_trace, smul_eq_mul, mul_one]

/-- Agreement of readings is a scalar equality across distinct spaces.
It does not identify the Bell vector with the Fock vacuum. -/
theorem bell_and_fock_read_the_same [Nonempty X]
    {L : TGLExt.ImportedSQ.LightOneParticle}
    (C : TGLExt.ImportedSQ.FockCertificate L) (c : X → ℕ) (s : ℝ) :
    Matrix.trace (bellDensity * bellLockedOperator X c s) =
      TGLExt.TheKeyIsTheReader.reader C (travaInscrita C c s) := by
  rw [bell_reads_partition, o_psion_le_z]

/-- The input formula occurs in the operator, not in a choice of Bell vector. -/
def bellFormulaOperator {n : ℕ} (φ : CNF n) (s : ℝ) : Matrix BellIndex BellIndex ℂ :=
  bellLockedOperator (Fin n → Bool) (custoCNF φ) s

theorem bellFormulaOperator_eq_partition {n : ℕ} (φ : CNF n) (s : ℝ) :
    bellFormulaOperator φ s =
      ((particao (custoCNF φ) s / (2 : ℝ)^n : ℝ) : ℂ) • bellDensity := by
  rw [bellFormulaOperator, bellLockedOperator_eq_partition]
  simp

theorem bellFormulaOperator_zero {n : ℕ} (φ : CNF n) :
    bellFormulaOperator φ 0 = bellDensity := by
  rw [bellFormulaOperator_eq_partition]
  simp [particao]

end BellFormulaInscription

#print axioms BellFormulaInscription.bellInscribedDiagonal_eq_mean_bell
#print axioms BellFormulaInscription.bellFormulaOperator_eq_partition
#print axioms BellFormulaInscription.bellFormulaOperator_zero
#print axioms BellFormulaInscription.bell_reads_partition
#print axioms BellFormulaInscription.bell_and_fock_read_the_same
