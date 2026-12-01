import BellFormulaInscription

/-!
# Identity-preserving diagonal transport

The coordinate (x,x) retains the entire original amplitude at x. Recovery
and diagonal dynamics are explicit finite operations. Reading a scalar is
defined separately; no implementation on TM2 or operation count is claimed.
Only the Fin 2 specialization is identified with the canonical Bell vector.
-/

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace BellIdentityTransport

open Matrix TGLExt TGLExt.PsionCanto TGLExt.TraducaoTuring

variable {X : Type} [DecidableEq X]

/-- Uncurrying the existing diagonal matrix preserves each named coordinate. -/
def duplicate (v : X → ℂ) : X × X → ℂ :=
  Function.uncurry (Matrix.diagonal v)

theorem duplicate_apply (v : X → ℂ) (x y : X) :
    duplicate v (x, y) = if x = y then v x else 0 := rfl

def recover (z : X × X → ℂ) : X → ℂ := fun x => z (x, x)

@[simp] theorem recover_duplicate (v : X → ℂ) : recover (duplicate v) = v := by
  funext x
  simp [recover, duplicate]

/-- Reuses the injectivity of the canonical matrix diagonal. -/
theorem duplicate_injective : Function.Injective (duplicate : (X → ℂ) → _) :=
  Function.uncurry_injective.comp Matrix.diagonal_injective

def leftWeight (w : X → ℂ) (z : X × X → ℂ) : X × X → ℂ :=
  fun p => w p.1 * z p

theorem duplicate_weight (w v : X → ℂ) :
    duplicate (fun x => w x * v x) = leftWeight w (duplicate v) := by
  funext p
  rcases p with ⟨x, y⟩
  by_cases h : x = y <;> simp [duplicate, leftWeight, Matrix.diagonal, h]

section Finite
variable [Fintype X]

/-- Transport of the actual matrix-vector diagonal action. -/
theorem duplicate_diagonal_action (w v : X → ℂ) :
    duplicate (Matrix.diagonal w *ᵥ v) = leftWeight w (duplicate v) := by
  have h : Matrix.diagonal w *ᵥ v = fun x => w x * v x := by
    funext x
    exact Matrix.mulVec_diagonal w v x
  rw [h]
  exact duplicate_weight w v

/-- The joint reading uses the full correlated vector. -/
def weightedRead (w : X → ℂ) (z : X × X → ℂ) : ℂ :=
  ∑ p, star (z p) * (w p.1 * z p)

theorem weightedRead_duplicate (w v : X → ℂ) :
    weightedRead w (duplicate v) = ∑ x, star (v x) * (w x * v x) := by
  simp [weightedRead, Fintype.sum_prod_type, duplicate, Matrix.diagonal,
    Function.uncurry_def, mul_ite]

theorem duplicate_preserves_inner (u v : X → ℂ) :
    (∑ p, star (duplicate u p) * duplicate v p) = ∑ x, star (u x) * v x := by
  simp [Fintype.sum_prod_type, duplicate, Matrix.diagonal,
    Function.uncurry_def, mul_ite]

/-- The semantic uniform vector uses the normalization already in v415. -/
noncomputable def pairedUniform (X : Type) [Fintype X] [DecidableEq X] : X × X → ℂ :=
  duplicate (WithLp.ofLp (uniforme X))

theorem duplicated_uniform_reads_mean (w : X → ℂ) :
    weightedRead w (pairedUniform X) = (∑ x, w x) / (Fintype.card X : ℂ) := by
  rw [pairedUniform, weightedRead_duplicate]
  calc
    (∑ x, star (WithLp.ofLp (uniforme X) x) *
      (w x * WithLp.ofLp (uniforme X) x)) =
      ∑ x, w x * (Fintype.card X : ℂ)⁻¹ := by
        apply Finset.sum_congr rfl
        intro x _
        rw [← BellFormulaInscription.uniform_coordinate_square X x]
        ring
    _ = (∑ x, w x) / (Fintype.card X : ℂ) := by
      rw [← Finset.sum_mul, div_eq_mul_inv]

theorem duplicated_uniform_reads_partition (c : X → ℕ) (s : ℝ) :
    weightedRead (fun x => ((Real.exp (-(s * (c x : ℝ)))) : ℂ)) (pairedUniform X) =
      ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) := by
  rw [duplicated_uniform_reads_mean]
  simp [particao]

end Finite

theorem duplicated_uniform_fin2_eq_bellVec : pairedUniform (Fin 2) = bellVec := by
  funext p
  simp [pairedUniform, duplicate, uniforme, bellVec, Matrix.diagonal,
    Function.uncurry_def]

end BellIdentityTransport

#print axioms BellIdentityTransport.duplicate_injective
#print axioms BellIdentityTransport.duplicate_diagonal_action
#print axioms BellIdentityTransport.duplicate_preserves_inner
#print axioms BellIdentityTransport.duplicated_uniform_reads_mean
#print axioms BellIdentityTransport.duplicated_uniform_reads_partition
#print axioms BellIdentityTransport.duplicated_uniform_fin2_eq_bellVec
