import Diagonal
import TGLExt.OPassoEOFim

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

open TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.OPassoEOFim

/-- Twice the real off-diagonal coherence. The factor 2 compensates the Bell input. -/
def coherence (β : ℝ) (n : ℕ) : ℝ :=
  2 * (((passo β (doisQ (fun p : Site => p.1)))^[n] (pureState Ω))
    (false,false) (true,true)).re

theorem coherence_value (β : ℝ) (hb : 0 ≤ β) (n : ℕ) :
    coherence β n = (1 - β) ^ n := by
  rw [coherence, decay_of_the_cross_term β hb]
  simp [Complex.mul_re]
  <;> ring

def signalSum {n : ℕ} (φ : CNF n) (β : ℝ) (k : ℕ) : ℝ :=
  ∑ x : Fin n → Bool, coherence β (k * custoCNF φ x)

theorem signal_sum_value {n : ℕ} (φ : CNF n) (β : ℝ) (hb : 0 ≤ β) (k : ℕ) :
    signalSum φ β k = ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x) := by
  simp only [signalSum, coherence_value β hb]

theorem step_and_end {n : ℕ} (φ : CNF n) (β : ℝ) (hb : 0 ≤ β) (h1 : β < 1) (k : ℕ) :
    signalSum φ β k = particao (custoCNF φ) ((k : ℝ) * (-Real.log (1 - β))) := by
  rw [signal_sum_value φ β hb, a_soma_depois_de_k_passos φ β h1]

theorem discriminant (n : ℕ) (β : ℝ) (hb : 0 ≤ β) (h1 : β < 1) (k : ℕ) :
    (∀ φ : CNF n, SAT φ ↔ 1 ≤ signalSum φ β k) ↔
      (n : ℝ) * Real.log 2 < (k : ℝ) * (-Real.log (1 - β)) := by
  simp only [signal_sum_value _ β hb]
  exact o_passo_um_menos_beta_fecha_o_ciclo n β h1 k

end
end Mirror418

#print axioms Mirror418.coherence_value
#print axioms Mirror418.signal_sum_value
#print axioms Mirror418.step_and_end
#print axioms Mirror418.discriminant
