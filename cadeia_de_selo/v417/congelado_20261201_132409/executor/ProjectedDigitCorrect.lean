import ProjectedDigitBounds
import FactorPeakReader

set_option autoImplicit false
namespace GoalPNP.ProjectedDigitCorrect

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open ProjectedDigitBounds

private def rawLit (x : ℕ → Bool) (l : ℕ × Bool) : Bool := x l.1 == l.2

private theorem tally_congr (p : FormulaCrua) (a b : ℕ × Bool → Bool)
    (h : ∀ c ∈ p, ∀ l ∈ c, a l = b l) : tally a p = tally b p := by
  unfold tally
  congr 1
  apply List.countP_congr
  intro c hc
  have same : c.any a = c.any b := by
    apply Bool.eq_iff_iff.mpr
    simp only [List.any_eq_true]
    exact ⟨fun ⟨l,hl,yes⟩ => ⟨l,hl,(h c hc l hl) ▸ yes⟩,
      fun ⟨l,hl,yes⟩ => ⟨l,hl,(h c hc l hl).symm ▸ yes⟩⟩
  simp only [same]

private theorem relaxation (p : FormulaCrua) (x : ℕ → Bool) :
    tally (lowerLit (x 0)) p ≤ tally (rawLit x) p := by
  apply min_le_min_left
  apply List.countP_mono_left
  intro c _ relaxed
  simp only [Bool.not_eq_true'] at relaxed ⊢
  apply Bool.eq_false_iff.mpr
  intro yes
  obtain ⟨l,hl,hx⟩ := List.any_eq_true.mp yes
  have h : lowerLit (x 0) l = true := by
    by_cases z : l.1 = 0
    · simpa [rawLit,lowerLit,z] using hx
    · simp [lowerLit,z]
  exact Bool.noConfusion (relaxed.symm.trans (List.any_eq_true.mpr ⟨l,hl,h⟩))

private def liftAssignment (p : FormulaCrua) (x : Fin (nomesDaFita p) → Bool) (i : ℕ) :=
  x (comoNome _ (nomesDaFita_pos p) i)

private theorem typed_cost (p : FormulaCrua) (x : Fin (nomesDaFita p) → Bool) :
    min 4 (custoCNF (paraCNF p) x) = tally (rawLit (liftAssignment p x)) p := by
  simp only [custoCNF,paraCNF,tally,satisfeita,List.countP_map,List.any_map,
    Function.comp_def,Literal.vale]
  rfl

private theorem witness (p : FormulaCrua) (b : Bool) :
    ∃ x, min 4 (custoCNF (paraCNF p) x) = tally (upperLit b) p := by
  refine ⟨fun i => if i.val = 0 then b else true, ?_⟩
  rw [typed_cost]
  apply tally_congr
  intro c hc l hl
  simp [rawLit,liftAssignment,upperLit,comoNome_val (nomesDaFita_pos p) (indice_na_fita p hc hl)]

/-- The two integers computed by the scan enclose the attained clipped optimum. -/
theorem enclosure (p : FormulaCrua) :
    let k := FactorPeakReader.costWith CompactCappedPivot.pivot (paraCNF p)
    min (tally (lowerLit false) p) (tally (lowerLit true) p) ≤ k ∧
    k ≤ min (tally (upperLit false) p) (tally (upperLit true) p) := by
  obtain ⟨least, x, attains⟩ := FactorPeakReader.optimum _ CompactCappedPivot.law (paraCNF p)
  refine ⟨?_, le_min ?_ ?_⟩
  · rw [← attains, typed_cost]
    have lo := relaxation p (liftAssignment p x)
    cases h : liftAssignment p x 0
    · exact (Nat.min_le_left _ _).trans (h ▸ lo)
    · exact (Nat.min_le_right _ _).trans (h ▸ lo)
  · obtain ⟨w, hw⟩ := witness p false
    exact (least w).trans_eq hw
  · obtain ⟨w, hw⟩ := witness p true
    exact (least w).trans_eq hw

private theorem digit_antitone : Antitone CappedPeakReturn.digit := by
  intro a b ab
  simp only [CappedPeakReturn.digit]
  split_ifs <;> first | decide | omega

theorem sample_correct (p : FormulaCrua) (d : Fin 5) (hd : sample p = some d) :
    FactorPeakReader.digit p = d := by
  obtain ⟨hl,hu⟩ := enclosure p
  unfold sample certify at hd
  split at hd
  · next ends =>
      obtain rfl := Option.some.inj hd
      exact le_antisymm (digit_antitone hl) (ends ▸ digit_antitone hu)
  · contradiction

theorem read_correct (c : TGLCoupling) (p : FormulaCrua) (d : Fin 5)
    (hd : sample p = some d) :
    |(d.val : ℝ)/4 - AttractorPeakTape.rawPeak c p| < 1/6 ∧
      AttractorPeakTape.digitBit d = decideSAT p := by
  rw [← sample_correct p d hd]
  exact FactorPeakReader.output c p

end GoalPNP.ProjectedDigitCorrect

#print axioms GoalPNP.ProjectedDigitCorrect.enclosure
#print axioms GoalPNP.ProjectedDigitCorrect.sample_correct
#print axioms GoalPNP.ProjectedDigitCorrect.read_correct
