import TGLExt.IALDJones
import TGLExt.OPassoEORetorno

set_option autoImplicit false

namespace GoalPNP.ClauseJonesProduct

open TGLExt TGLExt.IALDJones TGLExt.TraducaoTuring TGLExt.OPassoEORetorno

noncomputable section

variable {n : ℕ}

abbrev State (n : ℕ) := EuclideanSpace ℂ (Fin n → Bool)
abbrev Op (n : ℕ) := State n →L[ℂ] State n

def projection (c : (Fin n → Bool) → ℕ) : Op n :=
  Matrix.toEuclideanCLM (𝕜 := ℂ) (nomeDasSolucoes c).P

theorem projection_idem (c : (Fin n → Bool) → ℕ) : projection c * projection c = projection c := by
  unfold projection
  rw [← map_mul, (nomeDasSolucoes c).releitura]

theorem projection_selfAdjoint (c : (Fin n → Bool) → ℕ) : IsSelfAdjoint (projection c) := by
  change star (Matrix.toEuclideanCLM (𝕜 := ℂ) (nomeDasSolucoes c).P) = _
  rw [← map_star]
  exact congrArg (Matrix.toEuclideanCLM (𝕜 := ℂ)) (nomeDasSolucoes c).reflexo

private theorem projection_coordinate (c : (Fin n → Bool) → ℕ) (v : State n) (x : Fin n → Bool) :
    WithLp.ofLp (projection c v) x = if c x = 0 then WithLp.ofLp v x else 0 := by
  by_cases h : c x = 0 <;> simp [projection,nomeDasSolucoes,Matrix.mulVec_diagonal,h]

def factor (D : Clausula n) (s : ℝ) : Op n := jonesU (projection (oIf D)) 1 s

private theorem factor_coordinate (D : Clausula n) (s : ℝ) (v : State n) (x : Fin n → Bool) :
    WithLp.ofLp (factor D s v) x =
      ((if satisfeita D x then (1 : ℝ) else Real.exp (-s) : ℝ) : ℂ) * WithLp.ofLp v x := by
  change WithLp.ofLp (projection (oIf D) v) x +
    coeff 1 s * (WithLp.ofLp v x - WithLp.ofLp (projection (oIf D) v) x) = _
  rw [projection_coordinate]
  cases h : satisfeita D x <;> simp [h,oIf,coeff]

/-- The product acts on the complete assignment space before applying the inscription. -/
def product (φ : CNF n) (s : ℝ) : Op n := (φ.map (factor · s)).prod

theorem product_eq_travaOp (φ : CNF n) (s : ℝ) :
    product φ s = travaOp (custoCNF φ) s := by
  induction φ with
  | nil =>
    apply ContinuousLinearMap.ext
    intro v
    ext x : 1
    simp [product,travaOp_apply,trava_ofLp,custoCNF]
  | cons D φ ih =>
    change factor D s * product φ s = _
    rw [ih]
    apply ContinuousLinearMap.ext
    intro v
    ext x : 1
    change WithLp.ofLp (factor D s (travaOp (custoCNF φ) s v)) x =
      WithLp.ofLp (travaOp (custoCNF (D :: φ)) s v) x
    rw [factor_coordinate, travaOp_apply, travaOp_apply, a_trava_da_formula_fatora_na_clausula]
    change _ = ((Real.exp (-(s * (oIf D x : ℝ))) : ℝ) : ℂ) * _
    rw [o_retorno_e_o_if]

/-- The projected component stays exactly the solution projection for all finite times,
including on unsatisfiable formulas and on the empty conjunction. -/
theorem solution_component (φ : CNF n) (s : ℝ) :
    projection (custoCNF φ) * product φ s = projection (custoCNF φ) := by
  rw [product_eq_travaOp]
  apply ContinuousLinearMap.ext
  intro v
  ext x : 1
  change WithLp.ofLp (projection (custoCNF φ) (travaOp (custoCNF φ) s v)) x =
    WithLp.ofLp (projection (custoCNF φ) v) x
  simp only [projection_coordinate,travaOp_apply,trava_ofLp]
  by_cases h : custoCNF φ x = 0 <;> simp [h]

/-- This is the same component as the stationary single-projection Jones return,
after transporting the matrix to the assignment Hilbert space. -/
theorem component_eq_Jones_return (φ : CNF n) (s r t : ℝ) :
    let P := (nomeDasSolucoes (custoCNF φ)).P
    projection (custoCNF φ) * product φ s = Matrix.toEuclideanCLM (𝕜 := ℂ) (P * jonesU P r t) := by
  dsimp only
  rw [solution_component, proj_mul_jonesU (nomeDasSolucoes (custoCNF φ)).releitura]
  rfl

variable {L : ImportedSQ.LightOneParticle} (C : ImportedSQ.FockCertificate L)

theorem inscribed_product (φ : CNF n) (s : ℝ) :
    (inscricao C).comp ((product φ s).comp (ContinuousLinearMap.adjoint (inscricao C))) =
      travaInscrita C (custoCNF φ) s := by
  rw [product_eq_travaOp]
  rfl

theorem read_inscribed_product (φ : CNF n) (s : ℝ) :
    TheKeyIsTheReader.reader C
      ((inscricao C).comp ((product φ s).comp (ContinuousLinearMap.adjoint (inscricao C)))) =
      ((particao (custoCNF φ) s / (2 : ℝ)^n : ℝ) : ℂ) := by
  rw [inscribed_product,o_psion_le_z]
  simp

end
end GoalPNP.ClauseJonesProduct

#print axioms GoalPNP.ClauseJonesProduct.projection_idem
#print axioms GoalPNP.ClauseJonesProduct.product_eq_travaOp
#print axioms GoalPNP.ClauseJonesProduct.solution_component
#print axioms GoalPNP.ClauseJonesProduct.component_eq_Jones_return
#print axioms GoalPNP.ClauseJonesProduct.inscribed_product
#print axioms GoalPNP.ClauseJonesProduct.read_inscribed_product
