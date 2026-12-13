import UnitDominance
import ProjectedDigitCorrect

set_option autoImplicit false
namespace GoalPNP.DominanceReader

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

def fullDigit (p : FormulaCrua) : Fin 5 :=
  CappedPeakReturn.digit (FactorPeakReader.costWith UnitDominance.pivot (paraCNF p))

theorem full_correct (p : FormulaCrua) : fullDigit p = FactorPeakReader.digit p := by
  obtain ⟨lowerNew, x, attainedNew⟩ := FactorPeakReader.optimum _ UnitDominance.law (paraCNF p)
  obtain ⟨lowerOld, y, attainedOld⟩ := FactorPeakReader.optimum _ CompactCappedPivot.law (paraCNF p)
  exact congrArg CappedPeakReturn.digit
    (Nat.le_antisymm ((lowerNew y).trans_eq attainedOld) ((lowerOld x).trans_eq attainedNew))

/-- Compute the fallback only when the first scan cannot certify a digit. -/
def reader (p : FormulaCrua) : Fin 5 :=
  match ProjectedDigitBounds.sample p with
  | some d => d
  | none => fullDigit p

theorem read_hit (p : FormulaCrua) (d : Fin 5) (h : ProjectedDigitBounds.sample p = some d) :
    reader p = d := by simp only [reader,h]

theorem read_miss (p : FormulaCrua) (h : ProjectedDigitBounds.sample p = none) :
    reader p = fullDigit p := by simp only [reader,h]

theorem reader_correct (p : FormulaCrua) : reader p = FactorPeakReader.digit p := by
  cases h : ProjectedDigitBounds.sample p with
  | some d => exact (read_hit p d h).trans (ProjectedDigitCorrect.sample_correct p d h).symm
  | none => exact (read_miss p h).trans (full_correct p)

theorem output (c : TGLCoupling) (p : FormulaCrua) :
    |((reader p).val : ℝ)/4 - AttractorPeakTape.rawPeak c p| < 1/6 ∧
      AttractorPeakTape.digitBit (reader p) = decideSAT p := by
  rw [reader_correct]
  exact FactorPeakReader.output c p

end GoalPNP.DominanceReader

#print axioms GoalPNP.DominanceReader.full_correct
#print axioms GoalPNP.DominanceReader.read_hit
#print axioms GoalPNP.DominanceReader.read_miss
#print axioms GoalPNP.DominanceReader.reader_correct
#print axioms GoalPNP.DominanceReader.output
