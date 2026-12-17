import TGLExt.Bloqueio418.Gradient
set_option autoImplicit false
namespace Omega418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.OLindbladDaFronteiraEmH4 TGLExt.OPassoEOLindblad
open Cube418 Finset
noncomputable section
variable {n : ℕ}

def tracePoly (φ : CNF n) (t : ℝ) : ℝ :=
  ∑ x : Assignment n, (1-t) ^ custoCNF φ x

def normalized (φ : CNF n) (t : ℝ) : ℝ := tracePoly φ t / (2:ℝ)^n

theorem starts_at_one (φ : CNF n) : normalized φ 0 = 1 := by
  simp [normalized,tracePoly,Assignment]

theorem first_loss (φ : CNF n) :
    -deriv (normalized φ) 0 = (total φ : ℝ) / (2:ℝ)^n := by
  have h := ((negative_gradient φ).div_const ((2:ℝ)^n)).deriv
  change deriv (normalized φ) 0 = -(total φ:ℝ) / (2:ℝ)^n at h
  rw [h,neg_div,neg_neg]

theorem single_loss (t : ℝ) (k : ℕ) :
    HasDerivAt (fun u : ℝ => (1-u)^k) ((k:ℝ)*(1-t)^(k-1)*(-1)) t := by
  exact (((hasDerivAt_id' t).const_sub 1).fun_pow k)

theorem double_loss (k : ℕ) :
    HasDerivAt (fun t : ℝ => (k:ℝ)*(1-t)^(k-1)*(-1)) ((k:ℝ)*((k:ℝ)-1)) 0 := by
  have h := ((single_loss 0 (k-1)).const_mul (k:ℝ)).mul_const (-1)
  cases k <;> simpa using h

theorem second_loss (φ : CNF n) :
    deriv (deriv (normalized φ)) 0 =
      (∑ x : Assignment n, (custoCNF φ x:ℝ)*((custoCNF φ x:ℝ)-1)) / (2:ℝ)^n := by
  have h : deriv (normalized φ) = fun t : ℝ =>
      (∑ x : Assignment n, (custoCNF φ x:ℝ)*(1-t)^(custoCNF φ x-1)*(-1)) / (2:ℝ)^n := by
    funext t
    exact ((HasDerivAt.fun_sum (u := (univ : Finset (Assignment n)))
      (fun x _ => single_loss t (custoCNF φ x))).div_const ((2:ℝ)^n)).deriv
  rw [h]
  exact ((HasDerivAt.fun_sum (u := (univ : Finset (Assignment n)))
    (fun x _ => double_loss (custoCNF φ x))).div_const ((2:ℝ)^n)).deriv

theorem unit_iff (φ : CNF n) :
    -deriv (normalized φ) 0 = 1 ↔ total φ = 2^n := by
  rw [first_loss, div_eq_iff (by positivity : (2:ℝ)^n ≠ 0),one_mul]
  exact_mod_cast Iff.rfl

theorem centered (φ : CNF n) (h : -deriv (normalized φ) 0 = 1) :
    deriv (deriv (normalized φ)) 0 =
      (∑ x : Assignment n, ((custoCNF φ x:ℝ)-1)^2) / (2:ℝ)^n := by
  have occ : (∑ x : Assignment n, (custoCNF φ x:ℝ)) = (2:ℝ)^n := by
    exact_mod_cast (occupancy φ).trans ((unit_iff φ).mp h)
  have bal : (∑ x : Assignment n, ((custoCNF φ x:ℝ)-1)) = 0 := by
    rw [sum_sub_distrib,occ]
    simp [Assignment]
  rw [second_loss]
  simp_rw [show ∀ a : ℝ, a * (a - 1) = (a-1)^2 + (a-1) by intro a; ring]
  rw [sum_add_distrib,bal,add_zero]

theorem flat_iff (φ : CNF n) (h : -deriv (normalized φ) 0 = 1) :
    deriv (deriv (normalized φ)) 0 = 0 ↔ ∀ x, custoCNF φ x = 1 := by
  rw [centered φ h,div_eq_zero_iff]
  have hn : (2:ℝ)^n ≠ 0 := by positivity
  simp only [hn,or_false]
  rw [sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)]
  simp [sub_eq_zero]

theorem operator_iff (φ : CNF n) :
    opDaInstancia (custoCNF φ) = 1 ↔ ∀ x, custoCNF φ x = 1 := by
  constructor
  · intro h x
    let u : EuclideanSpace ℂ (Assignment n) := WithLp.toLp 2 (fun _ => (1:ℂ))
    have e := opDaInstancia_ofLp (custoCNF φ) u x
    rw [h] at e
    change (1:ℂ) = (custoCNF φ x:ℂ) * 1 at e
    rw [mul_one] at e
    exact_mod_cast e.symm
  · intro h
    apply ContinuousLinearMap.ext
    intro v
    ext x
    rw [opDaInstancia_ofLp,h]
    simp

theorem unit_identity (φ : CNF n) (h : -deriv (normalized φ) 0 = 1) :
    opDaInstancia (custoCNF φ) = 1 ↔ deriv (deriv (normalized φ)) 0 = 0 :=
  (operator_iff φ).trans (flat_iff φ h).symm

theorem unit_no_name (φ : CNF n) (h : -deriv (normalized φ) 0 = 1) :
    ¬ SAT φ ↔ ∀ x, custoCNF φ x = 1 := by
  rw [sat_e_existir_custo_zero]
  constructor
  · intro hs x
    have lo (y : Assignment n) : 1 ≤ custoCNF φ y :=
      Nat.one_le_iff_ne_zero.mpr (fun hy => hs ⟨y,hy⟩)
    by_contra hx
    have he := lo x
    have strict := Finset.sum_lt_sum (s:=Finset.univ)
      (f:=fun _ : Assignment n => 1) (g:=custoCNF φ)
      (fun y _ => lo y) ⟨x,mem_univ _,by omega⟩
    rw [occupancy,(unit_iff φ).mp h] at strict
    simp [Assignment] at strict
  · rintro hall ⟨x,hx⟩
    rw [hall] at hx
    contradiction

theorem unit_name (φ : CNF n) (h : -deriv (normalized φ) 0 = 1) :
    SAT φ ↔ 0 < deriv (deriv (normalized φ)) 0 := by
  have hn : 0 ≤ deriv (deriv (normalized φ)) 0 := by
    rw [centered φ h]
    positivity
  rw [lt_iff_le_and_ne, and_iff_right hn, ne_comm,Ne,flat_iff φ h,← unit_no_name φ h,not_not]

end
end Omega418

#print axioms Omega418.starts_at_one
#print axioms Omega418.first_loss
#print axioms Omega418.single_loss
#print axioms Omega418.double_loss
#print axioms Omega418.second_loss
#print axioms Omega418.unit_iff
#print axioms Omega418.centered
#print axioms Omega418.flat_iff
#print axioms Omega418.operator_iff
#print axioms Omega418.unit_identity
#print axioms Omega418.unit_no_name
#print axioms Omega418.unit_name
