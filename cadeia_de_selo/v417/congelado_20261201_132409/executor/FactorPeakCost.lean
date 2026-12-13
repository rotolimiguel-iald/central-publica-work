import FactorPeakReader
import CompactCappedWidth
import TableLengthGrowth

set_option autoImplicit false
namespace GoalPNP.FactorPeakCost

open TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open CappedFactors (Factor)

private theorem order_starts_zero (n : ℕ) (positive : 0 < n) :
    List.finRange n = (⟨0,positive⟩ : Fin n) :: (List.finRange n).tail := by
  cases n with
  | zero => omega
  | succ n => rw [List.finRange_succ]; rfl

def firstFactors (p : FormulaCrua) :=
  CompactCappedPivot.pivot (CappedFactorWidth.firstName p) ((paraCNF p).map Factor.clause)

/-- The counted object is the first accumulator of the executable sweep. -/
theorem after_first (p : FormulaCrua) :
    FactorPeakReader.costWith CompactCappedPivot.pivot (paraCNF p) =
      CappedFactors.score (MinSweep.sweep CompactCappedPivot.pivot
        (List.finRange (nomesDaFita p)).tail (firstFactors p)) (fun _ => false) := by
  unfold FactorPeakReader.costWith
  conv_lhs => rw [order_starts_zero _ (nomesDaFita_pos p)]
  rfl

/-- Even on inputs deferred by the tape guard, this materialized first table
has no polynomial size bound in the number of input symbols. -/
theorem no_polynomial_table_size :
    ¬ ∃ q : Polynomial ℕ, ∀ p : FormulaCrua, RawEchoGuard.guardResult p = none →
      CappedFactorWidth.firstCells (firstFactors p) ≤ q.eval (codificaSoFormula p).length := by
  rintro ⟨q, hq⟩
  obtain ⟨k, _, smaller⟩ := TableLengthGrowth.exceeds q
  have upper := hq (CompactCappedWidth.family k) (CompactCappedWidth.residual k)
  rw [CompactCappedWidth.tape_length] at upper
  exact (Nat.not_lt_of_ge ((CompactCappedWidth.raw_cells k).trans upper)) smaller

end GoalPNP.FactorPeakCost

#print axioms GoalPNP.FactorPeakCost.after_first
#print axioms GoalPNP.FactorPeakCost.no_polynomial_table_size
