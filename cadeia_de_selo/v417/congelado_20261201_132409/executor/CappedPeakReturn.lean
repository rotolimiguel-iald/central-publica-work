import FinitePeakDigit

set_option autoImplicit false

namespace GoalPNP.CappedPeakReturn

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica

/-- The finite display accepts a clipped cost. Values at or above four share the last digit. -/
def digit (k : ℕ) : Fin 5 :=
  if k ≤ 0 then 4 else if k ≤ 1 then 2 else if k ≤ 3 then 1 else 0

/-- This compares the display directly with the independently verified subquery specification.
The display itself takes only the minimum and makes no subqueries. -/
theorem eq_digitFrom {n : ℕ} (p : CNF n) (k : ℕ)
    (lower : ∀ x, k ≤ min 4 (custoCNF p x))
    (attained : ∃ x, min 4 (custoCNF p x) = k)
    (ask : CNF n → Bool) (correct : ∀ q, ask q = true ↔ SAT q) :
    digit k = FinitePeakDigit.digitFrom ask p := by
  have at_threshold (j : ℕ) (small : j < 4) :
      (FinitePeakDigit.variants j p).any ask = true ↔ k ≤ j := by
    rw [List.any_eq_true]
    simp only [correct]
    rw [FinitePeakDigit.variants_sat]
    constructor
    · rintro ⟨x, hx⟩
      exact (lower x).trans ((Nat.min_le_right _ _).trans hx)
    · intro hk
      obtain ⟨x, hx⟩ := attained
      refine ⟨x, ?_⟩
      omega
  simp only [digit, FinitePeakDigit.digitFrom, at_threshold 0 (by decide),
    at_threshold 1 (by decide), at_threshold 3 (by decide)]

/-- Precision and Boolean output on the pinned raw encoding, using the half-nat charge. -/
theorem raw_return (c : TGLCoupling) (f : FormulaCrua) (k : ℕ)
    (lower : ∀ x, k ≤ min 4 (custoCNF (paraCNF f) x))
    (attained : ∃ x, min 4 (custoCNF (paraCNF f) x) = k) :
    |((digit k).val : ℝ) / 4 - AttractorPeakTape.rawPeak c f| < 1/6 ∧
      AttractorPeakTape.digitBit (digit k) = decideSAT f := by
  have same : digit k = FinitePeakDigit.rawDigit f := by
    apply eq_digitFrom (paraCNF f) k lower attained
    intro q
    simpa only [decide_eq_true_eq] using (sat_e_existir_custo_zero q).symm
  have accuracy := same.symm ▸ FinitePeakDigit.raw_accuracy c f
  exact ⟨accuracy, AttractorPeakTape.read_digit c f (digit k) accuracy⟩

end GoalPNP.CappedPeakReturn

#print axioms GoalPNP.CappedPeakReturn.eq_digitFrom
#print axioms GoalPNP.CappedPeakReturn.raw_return
