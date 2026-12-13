import GuardedUnit
import RawEchoGuard
import TGLExt.ATetelestaiNaTM2

set_option autoImplicit false

namespace GoalPNP.EchoResidual

open ClauseContinuation GuardedUnit TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica TGLExt.ATetelestaiNaTM2

/-- Every input reduces to a formula with nonempty clauses and a negative unit.
The output bit is preserved and the bound counts letters in the pinned encoding. -/
theorem reduction (p : FormulaCrua) :
    let q := guarded p ++ veto [guardLit]
    ([] : Clause) ∉ q ∧ [(0, false)] ∈ q ∧ decideSAT q = decideSAT p ∧
      (codificaSoFormula q).length ≤ 2 * (codificaSoFormula p).length + 2 := by
  dsimp only
  refine ⟨?_, List.mem_append_right _ (by decide), ?_, ?_⟩
  · intro h
    rcases List.mem_append.mp h with h | h
    · obtain ⟨c, _, impossible⟩ := List.mem_map.mp h
      simp [guardClause] at impossible
    · exact (by decide : ([] : Clause) ∉ veto [guardLit]) h
  · apply Bool.eq_iff_iff.mpr
    simpa only [decideSAT, decide_eq_true_eq, satisfazivel_iff_satcru] using guarded_veto p
  · have bound := word_length (codificaSoFormula p)
    rw [guard_encoded] at bound
    have extra : (codificaSoFormula (guarded p ++ veto [guardLit])).length =
        (codificaSoFormula (guarded p)).length + 2 := by
      simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits, veto,
        guardLit, codificaClausula, codificaLiteral, List.flatMap_append]
    omega

/-- Both tests in the physical guard request continuation on every reduced input. -/
theorem continuation (p : FormulaCrua) :
    RawEchoGuard.guardResult (guarded p ++ veto [guardLit]) = none := by
  obtain ⟨nonempty, negative, _, _⟩ := reduction p
  apply (RawEchoGuard.continuation_iff _).mpr
  constructor
  · apply Bool.eq_false_iff.mpr
    intro h
    obtain ⟨c, hc, empty⟩ := List.any_eq_true.mp h
    exact nonempty (List.isEmpty_iff.mp empty ▸ hc)
  · apply Bool.eq_false_iff.mpr
    intro h
    have impossible := List.all_eq_true.mp h [(0, false)] negative
    cases impossible

end GoalPNP.EchoResidual

#print axioms GoalPNP.EchoResidual.reduction
#print axioms GoalPNP.EchoResidual.continuation
