import ProjectedDigitCases
import ProjectedDigitTM2

set_option autoImplicit false
namespace GoalPNP.ProjectedWidthRun

open Turing TGLExt.AFronteiraNaLinguaClassica
open ProjectedDigitCases

private theorem bit_of_count (j : ℕ) :
    AttractorPeakTape.digitBit (CappedPeakReturn.digit (min 4 j)) = decide (j = 0) := by
  by_cases yes : j = 0
  · subst j; decide
  · have nz : ¬ min 4 j ≤ 0 := by omega
    simp only [CappedPeakReturn.digit, if_neg nz,AttractorPeakTape.digitBit]
    split_ifs <;> simp [yes]

/-- On the previously expensive family, one machine emits both signs. Requiring
one additional opposed pair turns a positive result into a read negative. -/
def outputs (k j : ℕ) (positive : 0 < k) :
    TM2OutputsInTime ProjectedDigitTM2.bitMachine
      (codificaSoFormula (withOpposed j (CompactCappedWidth.family k)))
      (some [decide (j = 0)]) ((k+1)*(k+2)+7+4*j) := by
  have run := ProjectedDigitTM2.bitOutputs (withOpposed j (CompactCappedWidth.family k))
  rw [reads_width_family k j positive, tape_length] at run
  rw [Option.map_some,Option.toList_some,bit_of_count,
    show (k+1)*(k+2)+6+4*j+1 = (k+1)*(k+2)+7+4*j by omega] at run
  exact run

theorem first_verdict (k j t : ℕ) (positive : 0 < k) :
    FirstReadEcho.echo ProjectedDigitTM2.bitMachine
      (codificaSoFormula (withOpposed j (CompactCappedWidth.family k))) t =
      if t = (k+1)*(k+2)+7+4*j then some [decide (j=0)] else none := by
  have e := ProjectedDigitTM2.bit_echo (withOpposed j (CompactCappedWidth.family k)) t
  simpa only [reads_width_family k j positive,tape_length,Option.map_some,Option.toList_some,
    bit_of_count,show (k+1)*(k+2)+6+4*j+1 = (k+1)*(k+2)+7+4*j by omega] using e

end GoalPNP.ProjectedWidthRun

#print axioms GoalPNP.ProjectedWidthRun.outputs
#print axioms GoalPNP.ProjectedWidthRun.first_verdict
