import AttractorPeakTape
import GuardedScale415

set_option autoImplicit false

namespace GoalPNP.MirrorFieldScale

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.LeiDoDiminuto
open IALD.ParPonderado
open AttractorPeakSAT AttractorPeakTape GuardedScale415

noncomputable section

private def maximum {ι : Type} [Fintype ι] [Nonempty ι] (f : ι → ℝ) : ℝ :=
  Finset.univ.sup' Finset.univ_nonempty f

private theorem maximum_map {ι : Type} [Fintype ι] [Nonempty ι]
    (f : ι → ℝ) (u : ℝ → ℝ)
    (preserves : ∀ i j, f i ≤ f j → u (f i) ≤ u (f j)) :
    maximum (fun i => u (f i)) = u (maximum f) := by
  obtain ⟨j,_,hj⟩ := Finset.exists_mem_eq_sup' Finset.univ_nonempty f
  change maximum f = f j at hj
  rw [hj]
  apply le_antisymm
  · apply Finset.sup'_le
    intro i _
    exact preserves i j ((Finset.le_sup' (f := f) (Finset.mem_univ i)).trans_eq hj)
  · exact Finset.le_sup' (f := fun i => u (f i)) (Finset.mem_univ j)

abbrev Assignment (p : FormulaCrua) := Fin (nomesDaFita p) → Bool

/-- The real, unit-initial-amplitude field at half a nat, before normalization. -/
def field (p : FormulaCrua) (x : Assignment p) : ℝ :=
  Real.exp (-(custoCNF (paraCNF p) x : ℝ) / 2)

/-- The real scale calculation of REFLECT on the supplied field. It ranges over
every assignment; its definition makes no complexity claim for producing the field. -/
def gMax (p : FormulaCrua) : ℝ := maximum (fun x => Real.sqrt |field p x|)

theorem field_maximum (c : TGLCoupling) (p : FormulaCrua) :
    maximum (field p) = rawPeak c p := by
  let e := (Fintype.equivFin (Assignment p)).symm
  let w := diagFlow c.beta (energy (paraCNF p) e) (halfTime c) (fun _ => 1)
  have hw (i) : w i = field p (e i) := by
    simp only [w,diagFlow,energy,halfTime_charge,mul_one,field]
    congr 1
    ring
  apply le_antisymm
  · apply Finset.sup'_le
    intro x _
    have h := Finset.le_sup' (f := w) (Finset.mem_univ (e.symm x))
    rw [hw,e.apply_symm_apply] at h
    exact h
  · refine Finset.sup'_le ⟨e.symm (fun _ => false), Finset.mem_univ _⟩ w ?_
    intro i _
    rw [hw]
    exact Finset.le_sup' (f := field p) (Finset.mem_univ (e i))

theorem gMax_squared (c : TGLCoupling) (p : FormulaCrua) :
    gMax p ^ 2 = rawPeak c p := by
  rw [← field_maximum c p]
  have pos (x : Assignment p) : 0 < field p x := Real.exp_pos _
  have nonneg : 0 ≤ maximum (field p) :=
    (pos (fun _ => false)).le.trans (Finset.le_sup' (f := field p) (Finset.mem_univ _))
  simp only [gMax,abs_of_pos (pos _)]
  rw [maximum_map (field p) Real.sqrt (fun _ _ h => Real.sqrt_le_sqrt h),
    Real.sq_sqrt nonneg]

def guardedMaximum (p : FormulaCrua) : ℝ :=
  maximum (fun x : Assignment p => (pack (pairAt (guarded (paraCNF p)) meioTom x)).1 ^ 2)

theorem guarded_maximum_eq (c : TGLCoupling) (p : FormulaCrua) :
    guardedMaximum p = 1 + rawPeak c p ^ 2 := by
  have scaled (x : Assignment p) : meioTom ^ custoCNF (paraCNF p) x = field p x := by
    rw [meioTom,← Real.exp_nat_mul,field]
    congr 1
    ring
  simp only [guardedMaximum,squared_scale,scaled]
  rw [← field_maximum c p]
  apply maximum_map (field p) (fun v => 1+v^2)
  intro i j hij
  exact add_le_add (le_refl 1) (pow_le_pow_left₀ (Real.exp_pos _).le hij 2)

end
end GoalPNP.MirrorFieldScale

#print axioms GoalPNP.MirrorFieldScale.gMax_squared
#print axioms GoalPNP.MirrorFieldScale.guarded_maximum_eq
