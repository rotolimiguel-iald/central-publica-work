import TGLExt.Envio418.Bank
set_option autoImplicit false
set_option maxHeartbeats 3000000
noncomputable section
namespace Send418
open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ImportedSQ TGLExt.LightRhoStar TGLExt.ODecisorExaustivo
open Fronteira418 Gap418 Basin418

/-- For a given light certificate, the exact requirement left in the triad. -/
theorem triad_exact {L : LightOneParticle} (C : FockCertificate L)
    (g : Solver) (c : TGLCoupling) :
    Nonempty (Triade g c) ↔ Timed g := by
  constructor
  · rintro ⟨t⟩
    exact (timed_iff_watch g c).mpr ⟨t.simulacao⟩
  · intro h
    obtain ⟨s⟩ := (timed_iff_watch g c).mp h
    exact ⟨⟨L,C,luz_e_o_referente_invariante C, transicao_completa,s⟩⟩

/-- A first jump always exists. It does not force a second one on the same tape. -/
theorem first_only (q : Polynomial ℕ) (hp : ∀ f, 0 < q.eval (lengthIn f)) :
    (∀ f, Jump oDecisorExaustivo q f 0) ∧
    ∃ f, ¬ Jump oDecisorExaustivo q f 1 := by
  refine ⟨fun f => first_jump _ q f (hp f),?_⟩
  by_contra! all
  exact nao_uma_transicao_exaustiva ⟨realize _ q hp all⟩

/-- Matching the envelope of two scalar, separately decoded signals.
    Symmetric diagonal 1/2 ± x and common real off-diagonal y, erased to 0.
    This is a model of bounded errors on the entries, not a measurement law. -/
def Feasible (e : ℝ) : Prop :=
  ∃ x y : ℝ, x^2 + y^2 ≤ 1/4 ∧ e < x ∧ 2*e < y

theorem exact_envelope (e : ℝ) (he : 0 ≤ e) :
    Feasible e ↔ 20*e^2 < 1 := by
  constructor
  · rintro ⟨x,y,h,hx,hy⟩
    nlinarith [mul_pos (sub_pos.mpr hx) (show 0 < x+e by linarith),
      mul_pos (sub_pos.mpr hy) (show 0 < y+2*e by linarith)]
  · intro h
    let z := Real.sqrt (1/20)
    have hsq : z^2 = 1/20 := Real.sq_sqrt (by norm_num)
    have hz : 0 ≤ z := Real.sqrt_nonneg _
    have lt : e < z := by nlinarith
    exact ⟨z,2*z,by nlinarith,lt,by linarith⟩

theorem fifth_interior :
    (1/4:ℝ)^2+(5/12:ℝ)^2 ≤ 1/4 ∧ 1/5 < (1/4:ℝ) ∧
      2*(1/5:ℝ) < 5/12 ∧ Feasible (21/100) := by
  rw [exact_envelope _ (by norm_num)]
  norm_num

end Send418

#print axioms Send418.realize
#print axioms Send418.parallel
#print axioms Send418.realize_bank

#print axioms Send418.triad_exact
#print axioms Send418.first_only
#print axioms Send418.exact_envelope
#print axioms Send418.fifth_interior
