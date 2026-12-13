import CompactCappedPivot
import MinSweep
import CappedPeakReturn
import PrunedScalePipeline

set_option autoImplicit false
namespace GoalPNP.FactorPeakReader

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open CappedFactors (Factor Assignment score)

variable {n : ℕ}
abbrev Pivot (n : ℕ) := Fin n → List (Factor n) → List (Factor n)

def costWith (step : Pivot n) (p : CNF n) : ℕ :=
  score (MinSweep.sweep step (List.finRange n) (p.map Factor.clause)) (fun _ => false)

theorem optimum (step : Pivot n)
    (law : ∀ v fs x, score (step v fs) x =
      min (score fs (Function.update x v false)) (score fs (Function.update x v true)))
    (p : CNF n) :
    (∀ x, costWith step p ≤ min 4 (custoCNF p x)) ∧
      ∃ x, min 4 (custoCNF p x) = costWith step p := by
  simpa only [costWith, CappedFactors.input_cost] using
    MinSweep.optimum score step law (p.map Factor.clause)

/-- Compute a return digit directly from the clauses on the raw input. -/
def digit (p : FormulaCrua) : Fin 5 :=
  CappedPeakReturn.digit (costWith CompactCappedPivot.pivot (paraCNF p))

theorem output (c : TGLCoupling) (p : FormulaCrua) :
    |((digit p).val : ℝ)/4 - AttractorPeakTape.rawPeak c p| < 1/6 ∧
      AttractorPeakTape.digitBit (digit p) = decideSAT p := by
  obtain ⟨lower,attained⟩ := optimum _ CompactCappedPivot.law (paraCNF p)
  exact CappedPeakReturn.raw_return c p _ lower attained

theorem same_digit (p : FormulaCrua) : digit p = PrunedScalePipeline.digit p := by
  obtain ⟨lower,attained⟩ := optimum _ CompactCappedPivot.law (paraCNF p)
  exact CappedPeakReturn.eq_digitFrom (paraCNF p) _ lower attained _
    PrunedScalePipeline.readCNF_spec

end GoalPNP.FactorPeakReader

#print axioms GoalPNP.FactorPeakReader.optimum
#print axioms GoalPNP.FactorPeakReader.output
#print axioms GoalPNP.FactorPeakReader.same_digit
