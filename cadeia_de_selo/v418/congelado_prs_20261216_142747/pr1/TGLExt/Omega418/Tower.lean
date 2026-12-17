import TGLExt.Bloqueio418.Gradient
import TGLExt.TheAlphaAndTheOmega
set_option autoImplicit false
namespace Omega418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.OLindbladDaFronteiraEmH4 TGLExt.OPassoEOLindblad
open Cube418 Finset
noncomputable section

def balanced : SiteProfile where
  w := fun _ => 1/2
  pos := by intro i; norm_num
  lt_one := by intro i; norm_num

theorem fair_bit (m : ℕ) (b : Fin 2) : siteW (balanced.w m) b = (1/2:ℝ) := by
  unfold siteW
  split <;> norm_num [balanced]

theorem fair_word (m : ℕ) (i : chainIdx m) :
    towerW balanced m i = 1 / (2:ℝ)^(m+1) := by
  induction m with
  | zero => change siteW (balanced.w 0) i = 1 / (2:ℝ)^1; rw [fair_bit,pow_one]
  | succ m ih =>
    change towerW balanced m i.1 * siteW (balanced.w (m+1)) i.2 = _
    rw [ih,fair_bit,pow_succ _ (m+1)]
    ring

theorem level_size (m : ℕ) : Fintype.card (chainIdx m) = 2^(m+1) := by
  induction m with
  | zero => change Fintype.card (Fin 2) = 2^1; rfl
  | succ m ih =>
    change Fintype.card (chainIdx m × Fin 2) = _
    rw [Fintype.card_prod,ih,Fintype.card_fin,pow_succ _ (m+1)]

def coding (m : ℕ) : chainIdx m ≃ Assignment (m+1) :=
  Fintype.equivOfCardEq (by rw [level_size]; simp [Assignment])

variable {m : ℕ}

def localCost (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) :
    Matrix (chainIdx m) (chainIdx m) ℂ :=
  Matrix.diagonal fun i => (custoCNF φ (e i):ℂ)

def readCost (P : SiteProfile) (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) : ℂ :=
  omegaState P (towerPi P (localCost e φ))

theorem read_sum (P : SiteProfile) (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) :
    readCost P e φ = ∑ i, (towerW P m i:ℂ) * (custoCNF φ (e i):ℂ) := by
  unfold readCost
  rw [omegaState_pi]
  simp only [tState,localCost,Matrix.diagonal_apply_eq]

theorem read_uniform (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) :
    readCost balanced e φ = (total φ : ℂ) / (2:ℂ)^(m+1) := by
  have h : (∑ i : chainIdx m, (custoCNF φ (e i):ℂ)) = (total φ:ℂ) := by
    exact_mod_cast (Equiv.sum_comp e (custoCNF φ)).trans (occupancy φ)
  rw [read_sum]
  simp only [fair_word,← Finset.mul_sum,h]
  push_cast
  ring

theorem same_reading (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) :
    readCost balanced e φ = omegaState balanced 1 ↔ total φ = 2^(m+1) := by
  rw [read_uniform,omega_of_one,div_eq_iff (by norm_num : (2:ℂ)^(m+1) ≠ 0),one_mul]
  exact_mod_cast Iff.rfl

end
end Omega418

#print axioms Omega418.fair_bit
#print axioms Omega418.fair_word
#print axioms Omega418.level_size
#print axioms Omega418.read_sum
#print axioms Omega418.read_uniform
#print axioms Omega418.same_reading
