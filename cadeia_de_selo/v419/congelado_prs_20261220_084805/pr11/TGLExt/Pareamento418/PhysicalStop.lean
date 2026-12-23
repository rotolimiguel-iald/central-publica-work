import TGLExt.TM2Ativa418.Checkpoints
import TGLExt.TetelestaiStop

/-!
The tape stops when its current configuration does not change under a step.
Its output and the partition test agree on the bit. This does not equate
the two clocks or bound the cost of evaluating the real partition.
-/

set_option autoImplicit false

namespace Pair418

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.ATetelestaiNaTM2 TGLExt.TetelestaiStop
open TGLExt.AFronteiraNaLinguaClassica TGLExt.ALigacaoComORelogio
open Active418 Gap418 Basin418

/-- Local test on the current tape state, with no time budget. -/
def noChange (F : FormulaCrua) (i : ℕ) : Prop :=
  passoDaFita solver.tm (path solver F i) = path solver F i

/-- On this run, the local test is equivalent to the machine's halt tag. -/
theorem no_change_iff_halt (F : FormulaCrua) (i : ℕ) :
    noChange F i ↔ solver.tm.step (path solver F i) = none :=
  (Send418.stopped_iff solver F i).trans (Send418.stop_tag solver F i).symm

/-- The first passing index is exactly the step count of the actual solver. -/
theorem first_no_change (F : FormulaCrua) (i : ℕ) :
    IsLeast {j : ℕ | noChange F j} i ↔ i = ticks solver F := by
  have first : IsLeast {j : ℕ | noChange F j} (ticks solver F) :=
    ⟨(Send418.stopped_iff solver F _).mpr le_rfl,
      fun {j} hj => (Send418.stopped_iff solver F j).mp hj⟩
  exact ⟨fun hi => hi.unique first, fun e => e.symm ▸ first⟩

/-- The raw tape formula and its translated CNF have the same decision. -/
theorem tape_partition (F : FormulaCrua) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) :
    decideSAT F = true ↔
      1 ≤ particao (custoCNF (paraCNF F)) (stopTime (nomesDaFita F) β δ) := by
  simp only [decideSAT, decide_eq_true_eq]
  exact (satisfazivel_iff_satcru F).trans ((sat_cru_sse_sat F).trans
    (stop_decides (nomesDaFita F) hβ0 hβhalf hδ (paraCNF F)))

/-- Read the output at any stationary index, including the first one.
Equality at the threshold belongs to the true branch. -/
theorem terminal_partition (F : FormulaCrua) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ)
    (i : ℕ) (hi : noChange F i) :
    (output F i = [true] ↔
      1 ≤ particao (custoCNF (paraCNF F)) (stopTime (nomesDaFita F) β δ)) ∧
    (output F i = [false] ↔
      particao (custoCNF (paraCNF F)) (stopTime (nomesDaFita F) β δ) < 1) := by
  rw [result_at F i ((Send418.stopped_iff solver F i).mp hi)]
  simp only [← not_le, ← tape_partition F hβ0 hβhalf hδ]
  cases decideSAT F <;> simp

end Pair418

#print axioms Pair418.no_change_iff_halt
#print axioms Pair418.first_no_change
#print axioms Pair418.tape_partition
#print axioms Pair418.terminal_partition
