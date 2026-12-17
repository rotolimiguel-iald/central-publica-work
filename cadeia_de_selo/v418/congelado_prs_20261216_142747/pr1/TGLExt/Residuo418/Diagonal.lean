import Mathlib

/- A diagonal criterion for the commutant question. The condition on
   J(a J(a Ω)) is not assumed to follow from involutivity alone. -/
set_option autoImplicit false
set_option maxHeartbeats 3000000
noncomputable section
namespace Basin418
universe u
variable {H : Type u} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable (M : Subalgebra ℂ (H →L[ℂ] H)) (J : H →SL[starRingEnd ℂ] H) (Ω : H)

def deviation (a b : H →L[ℂ] H) : H := J (a (J (b Ω))) - b (J (a Ω))

theorem expand (a b : H →L[ℂ] H) :
    deviation J Ω (a+b) (a+b) =
      deviation J Ω a a + deviation J Ω a b + deviation J Ω b a + deviation J Ω b b := by
  simp only [deviation,ContinuousLinearMap.add_apply,map_add]
  abel

theorem left_scale (a b : H →L[ℂ] H) :
    deviation J Ω (Complex.I • a) b = (-Complex.I) • deviation J Ω a b := by
  simp [deviation,smul_sub,map_smulₛₗ]

theorem right_scale (a b : H →L[ℂ] H) :
    deviation J Ω a (Complex.I • b) = Complex.I • deviation J Ω a b := by
  simp [deviation,smul_sub,map_smulₛₗ]

def fixedDiagonal : Prop := ∀ a ∈ M, J (a (J (a Ω))) = a (J (a Ω))

theorem polarize (d : fixedDiagonal M J Ω) :
    ∀ a ∈ M, ∀ b ∈ M, J (a (J (b Ω))) = b (J (a Ω)) := by
  intro a ha b hb
  have z (x : H →L[ℂ] H) (hx : x ∈ M) : deviation J Ω x x = 0 := sub_eq_zero.mpr (d x hx)
  have cross (x : H →L[ℂ] H) (hx : x ∈ M) : deviation J Ω a x + deviation J Ω x a = 0 := by
    have e := z _ (M.add_mem ha hx)
    rwa [expand,z _ ha,z _ hx,zero_add,add_zero] at e
  have u := cross b hb
  have v := cross (Complex.I • b) (M.smul_mem hb Complex.I)
  rw [right_scale,left_scale,neg_smul,← sub_eq_add_neg,← smul_sub] at v
  have e := sub_eq_zero.mp ((smul_eq_zero.mp v).resolve_left Complex.I_ne_zero)
  rw [← e,← two_smul ℂ] at u
  exact sub_eq_zero.mp ((smul_eq_zero.mp u).resolve_left (by norm_num))

def commutesOnSpace : Prop :=
  ∀ a ∈ M, ∀ b ∈ M, ∀ x : H, J (a (J (b x))) = b (J (a (J x)))

theorem diagonal_criterion
    (hd : DenseRange (fun b : M => (b : H →L[ℂ] H) Ω)) (hΩ : J Ω = Ω) :
    commutesOnSpace M J ↔ fixedDiagonal M J Ω := by
  constructor
  · intro c a ha
    have h := c a ha a ha Ω
    rwa [hΩ] at h
  · intro d a ha b hb
    have p := polarize M J Ω d a ha
    let L : H → H := fun x => J (a (J (b x)))
    let R : H → H := fun x => b (J (a (J x)))
    have hl : Continuous L := J.continuous.comp
      (a.continuous.comp (J.continuous.comp b.continuous))
    have hr : Continuous R := b.continuous.comp
      (J.continuous.comp (a.continuous.comp J.continuous))
    have e : L = R := hd.equalizer hl hr (funext fun c => by
      change J (a (J (b ((c : H →L[ℂ] H) Ω)))) = b (J (a (J ((c : H →L[ℂ] H) Ω))))
      rw [p _ c.2]
      exact p _ (M.mul_mem hb c.2))
    exact fun x => congrFun e x

end Basin418
end

#print axioms Basin418.expand
#print axioms Basin418.left_scale
#print axioms Basin418.right_scale
#print axioms Basin418.polarize
#print axioms Basin418.diagonal_criterion
