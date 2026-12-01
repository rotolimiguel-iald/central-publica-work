import TGLExt.TheDensityIsBell
import TGLExt.TheNonMinimalCoupling
import Mathlib.Tactic

set_option autoImplicit false

/-!
Semantic reading identities for the already sealed Bell density. The input
observable is supplied explicitly. These theorems do not construct a SAT
oracle, a TM2 implementation, or a bound on evaluating the observable.
In particular, two correlated faces are not replaced by independent marginals.
-/
namespace TGLExt.BellDiagonalRead

open Matrix

theorem bellDensity_eq_projector :
    bellDensity = TGL.GravitonShadow.bellProjector := by
  ext p q
  simp [bellDensity, TGL.GravitonShadow.bellProjector, Matrix.of_apply, one_div]

/-- A joint diagonal observable reads the two correlated entries, not all four
entries of a product distribution. -/
theorem correlated_diagonal_read (F : Fin 2 → Fin 2 → ℂ) :
    Matrix.trace (bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => F p.1 p.2)) =
      (F 0 0 + F 1 1) / 2 := by
  simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.diagonal,
    bellDensity, Fintype.sum_prod_type, Fin.sum_univ_two]
  ring

theorem left_diagonal_read (f : Fin 2 → ℂ) :
    Matrix.trace (bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => f p.1)) =
      (f 0 + f 1) / 2 :=
  correlated_diagonal_read (fun a _ => f a)

theorem right_diagonal_read (f : Fin 2 → ℂ) :
    Matrix.trace (bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => f p.2)) =
      (f 0 + f 1) / 2 :=
  correlated_diagonal_read (fun _ b => f b)

theorem correlated_product_read (f g : Fin 2 → ℂ) :
    Matrix.trace (bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => f p.1 * g p.2)) =
      (f 0 * g 0 + f 1 * g 1) / 2 :=
  correlated_diagonal_read (fun a b => f a * g b)

/-- Reuses the canonical scalar-corner theorem after identifying the two
already existing spellings of the same Bell projector. -/
theorem correlated_diagonal_compression (F : Fin 2 → Fin 2 → ℂ) :
    bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => F p.1 p.2) * bellDensity =
      ((F 0 0 + F 1 1) / 2) • bellDensity := by
  have h := bell_compression_is_scalar
    (Matrix.diagonal (fun p : Fin 2 × Fin 2 => F p.1 p.2))
  rw [← bellDensity_eq_projector] at h
  rw [correlated_diagonal_read] at h
  exact h

/-- The correlational reading remains the input Bell density when the
observable has value one on its two correlated entries. -/
theorem correlation_preserved_when_reading_one (F : Fin 2 → Fin 2 → ℂ)
    (h00 : F 0 0 = 1) (h11 : F 1 1 = 1) :
    bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => F p.1 p.2) * bellDensity =
      bellDensity := by
  rw [correlated_diagonal_compression, h00, h11]
  norm_num

/-- Concrete fidelity check: agreement of the two faces reads one. It is not
the one-half obtained by averaging the same predicate over four independent
bit pairs. This comparison concerns representations, not a SAT time bound. -/
theorem equality_correlation_read :
    Matrix.trace (bellDensity * Matrix.diagonal
      (fun p : Fin 2 × Fin 2 => if p.1 = p.2 then (1 : ℂ) else 0)) = 1 := by
  rw [correlated_diagonal_read (fun a b => if a = b then 1 else 0)]
  norm_num

theorem independent_equality_average :
    (∑ a : Fin 2, ∑ b : Fin 2, (if a = b then (1 : ℂ) else 0)) / 4 = 1 / 2 := by
  norm_num [Fin.sum_univ_two]

end TGLExt.BellDiagonalRead

#print axioms TGLExt.BellDiagonalRead.correlated_diagonal_read
#print axioms TGLExt.BellDiagonalRead.left_diagonal_read
#print axioms TGLExt.BellDiagonalRead.correlated_product_read
#print axioms TGLExt.BellDiagonalRead.correlated_diagonal_compression
#print axioms TGLExt.BellDiagonalRead.correlation_preserved_when_reading_one
#print axioms TGLExt.BellDiagonalRead.equality_correlation_read
#print axioms TGLExt.BellDiagonalRead.independent_equality_average
