import TGLExt.Compressao418.Expand
set_option autoImplicit false
set_option maxHeartbeats 900000
namespace Residual418
open TGLExt.WeightedLayers
noncomputable section
variable {t d : ℕ}

def binaryMonomial (s : Node t d) (b : Fin t → Bool) : ℚ :=
  ∏ i ∈ s.val, (if b i then (1:ℚ) else 0)

def charPoly (s : Node t d) (b : Fin t → Bool) : ℚ :=
  ∏ i ∈ s.val, (if b i then (3:ℚ) else -1)

def transform (s y : Node t d) : ℚ :=
  if y.val ⊆ s.val then (1/4:ℚ)^s.val.card else 0

theorem downset (s : Node t d) (b : Fin t → Bool) :
    (∑ y : Node t d, transform s y * charPoly y b) =
      (1/4:ℚ)^s.val.card *
        (∑ y ∈ s.val.powerset, ∏ i ∈ y, (if b i then (3:ℚ) else -1)) := by
  simp only [transform,ite_mul,zero_mul, ← Finset.sum_filter, Finset.mul_sum]
  refine Finset.sum_bij (fun y _ => y.val) ?_ ?_ ?_ ?_
  · intro y hy
    exact Finset.mem_powerset.mpr (Finset.mem_filter.mp hy).2
  · intro y _ z _ e
    exact Subtype.ext e
  · intro y hy
    have h := Finset.mem_powerset.mp hy
    exact ⟨⟨y,(Finset.card_le_card h).trans s.property⟩,
      Finset.mem_filter.mpr ⟨Finset.mem_univ _,h⟩,rfl⟩
  · intro y _
    rfl

theorem monomial_expansion (s : Node t d) (b : Fin t → Bool) :
    binaryMonomial s b = ∑ y : Node t d, transform s y * charPoly y b := by
  rw [downset, ← Finset.prod_one_add]
  have h : (1/4:ℚ)^s.val.card = ∏ _i ∈ s.val, (1/4:ℚ) := by simp
  rw [h, ← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro i _
  cases b i <;> norm_num

def bernoulliCoeff (a : Node t d → ℚ) (y : Node t d) : ℚ :=
  ∑ s, a s * transform s y

theorem basis_change (a : Node t d → ℚ) (b : Fin t → Bool) :
    (∑ s, a s * binaryMonomial s b) =
    ∑ y, bernoulliCoeff a y * charPoly y b := by
  simp only [monomial_expansion,bernoulliCoeff,Finset.mul_sum,Finset.sum_mul,mul_assoc]
  rw [Finset.sum_comm]
end
end Residual418

#print axioms Residual418.downset
#print axioms Residual418.monomial_expansion
#print axioms Residual418.basis_change
