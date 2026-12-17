import TGLExt.Omega418.Unit
import TGLExt.Omega418.Tower
import TGLExt.Omega418.Absolute
set_option autoImplicit false
namespace Omega418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.OLindbladDaFronteiraEmH4 TGLExt.OPassoEOLindblad
open Cube418 Finset
noncomputable section
variable {n m : ℕ}

def defect (φ : CNF n) : ℝ :=
  deriv (deriv (normalized φ)) 0 + deriv (normalized φ) 0 + 1

theorem mean_square (φ : CNF n) :
    defect φ = (∑ x : Assignment n, ((custoCNF φ x:ℝ)-1)^2) / (2:ℝ)^n := by
  have occ : (∑ x : Assignment n, (custoCNF φ x:ℝ)) = (total φ:ℝ) := by
    exact_mod_cast occupancy φ
  have card : (∑ _x : Assignment n, (1:ℝ)) = (2:ℝ)^n := by simp [Assignment]
  have der := first_loss φ
  have h : deriv (normalized φ) 0 = -((total φ : ℝ) / (2:ℝ)^n) := by linarith
  unfold defect
  rw [second_loss,h]
  simp_rw [show ∀ a : ℝ, (a-1)^2 = a*(a-1)-a+1 by intro a; ring]
  rw [sum_add_distrib,sum_sub_distrib,occ,card]
  rw [add_div,sub_div,div_self (by positivity : (2:ℝ)^n ≠ 0),sub_eq_add_neg]

theorem defect_zero (φ : CNF n) :
    defect φ = 0 ↔ opDaInstancia (custoCNF φ) = 1 := by
  rw [mean_square,operator_iff,div_eq_zero_iff]
  have hn : (2:ℝ)^n ≠ 0 := by positivity
  simp only [hn,or_false]
  rw [sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)]
  simp [sub_eq_zero]

theorem gradient_is_omega (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) :
    ((-deriv (normalized φ) 0 : ℝ):ℂ) = readCost balanced e φ := by
  rw [first_loss,read_uniform]
  simp only [Complex.ofReal_div,Complex.ofReal_natCast,Complex.ofReal_pow,Complex.ofReal_ofNat]

theorem every_reading (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) :
    (∀ P : SiteProfile, readCost P e φ = omegaState P 1) ↔
      opDaInstancia (custoCNF φ) = 1 := by
  let f : chainIdx m → ℝ := fun i => (custoCNF φ (e i):ℝ)
  have castCost : localCost e φ = Matrix.diagonal (fun i => (f i : ℂ)) := by
    simp only [localCost,f,Complex.ofReal_natCast]
  unfold readCost
  rw [castCost,absolute_reading,operator_iff]
  constructor
  · intro h x
    obtain ⟨i,rfl⟩ := e.surjective x
    have hi : (custoCNF φ (e i) : ℝ) = 1 := h i
    exact_mod_cast hi
  · intro h i
    simp [f,h]

theorem absolute_test (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) :
    (∀ P : SiteProfile, readCost P e φ = omegaState P 1) ↔ defect φ = 0 :=
  (every_reading e φ).trans (defect_zero φ).symm

theorem absolute_at_one (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1))
    (h : readCost balanced e φ = omegaState balanced 1) :
    (∀ P : SiteProfile, readCost P e φ = omegaState P 1) ↔ ¬ SAT φ := by
  have hw := (unit_iff φ).mpr ((same_reading e φ).mp h)
  rw [every_reading,operator_iff,unit_no_name φ hw]

open Exclusion418

theorem curvature_pair (φ : CNF n) (h : -deriv (normalized φ) 0 = 1) :
    0 < deriv (deriv (normalized φ)) 0 ↔ ¬ (blocks φ).Pairwise Disjoint :=
  (unit_name φ h).symm.trans (complete_at_one φ ((unit_iff φ).mp h))

theorem curvature_witness (φ : CNF n) (h : -deriv (normalized φ) 0 = 1)
    (hd : 0 < deriv (deriv (normalized φ)) 0) :
    ∃ U x, Forest (blocks φ) U ∧ weight U < 2^n ∧ walk U (coordinates n) univ = {x} ∧
      ∀ C ∈ φ, satisfeita C x = true :=
  construct_at_one φ (blocks φ) rfl ((trace_is_charge φ).trans ((unit_iff φ).mp h))
    ((curvature_pair φ h).mp hd)

end
end Omega418

#print axioms Omega418.mean_square
#print axioms Omega418.defect_zero
#print axioms Omega418.gradient_is_omega
#print axioms Omega418.every_reading
#print axioms Omega418.absolute_test
#print axioms Omega418.absolute_at_one
#print axioms Omega418.curvature_pair
#print axioms Omega418.curvature_witness
