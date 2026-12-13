import GuardedUnit
import EncodedReturn

set_option autoImplicit false

namespace GoalPNP.JonesGuardedRead

open TGLExt.TraducaoTuring TGLExt.JonesReturnMeasured TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica GuardedUnit ClauseContinuation

theorem whole_return (p : FormulaCrua) (r t : ℝ) :
    returnWeight (custoCNF (paraCNF (guarded p))) r t ≠ 0 :=
  (sat_iff_returnWeight_ne_zero _ r t).mp ((sat_cru_sse_sat _).mp (guarded_sat p))

/-- The same operator restricted to the false side of the distinguished bit. -/
theorem restricted_return (p : FormulaCrua) (r t : ℝ) :
    returnWeight (custoCNF (paraCNF (guarded p ++ veto [guardLit]))) r t ≠ 0 ↔ SATcru p :=
  ((sat_iff_returnWeight_ne_zero _ r t).symm.trans (sat_cru_sse_sat _).symm).trans
    (guarded_veto p)

theorem restricted_degenerate (p : FormulaCrua) (r t : ℝ) :
    returnWeight (custoCNF (paraCNF (guarded p ++ veto [guardLit]))) r t = 0 ↔ ¬ SATcru p := by
  simpa using not_congr (restricted_return p r t)

section Count
variable {X : Type} [Fintype X] [DecidableEq X]

/-- On a fixed finite assignment space, an extra true guard makes every assignment pass. -/
def guardCost (c : X → ℕ) (bx : Bool × X) : ℕ := if bx.1 then 0 else c bx.2

omit [DecidableEq X] in
theorem guard_count (c : X → ℕ) :
    (Finset.univ.filter (fun y => guardCost c y = 0)).card =
      Fintype.card X + (Finset.univ.filter (fun x => c x = 0)).card := by
  classical
  rw [Finset.card_filter, Fintype.sum_prod_type, Fintype.sum_bool]
  simp [guardCost]

theorem guard_weight [Nonempty X] (c : X → ℕ) (r t : ℝ) :
    returnWeight (guardCost c) r t = (1 + returnWeight c r t) / 2 := by
  rw [returnWeight_eq_oQueSou, returnWeight_eq_oQueSou, o_que_sou_das_solucoes,
    o_que_sou_das_solucoes, guard_count, Fintype.card_prod, Fintype.card_bool]
  have hn : (Fintype.card X : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  push_cast
  field_simp

/-- Exact separation for a unique satisfying assignment versus no satisfying assignment. -/
theorem singleton_gap (n : ℕ) (s : Fin n → Bool) (r t : ℝ) :
    returnWeight (guardCost (fun x : Fin n → Bool => if x = s then 0 else 1)) r t -
    returnWeight (guardCost (fun _ : Fin n → Bool => 1)) r t = 1 / (2 : ℂ) ^ (n + 1) := by
  classical
  have hone : (Finset.univ.filter (fun x : Fin n → Bool => x = s)).card = 1 := by
    have eq : Finset.univ.filter (fun x : Fin n → Bool => x = s) = {s} := by ext x; simp
    rw [eq, Finset.card_singleton]
  rw [guard_weight, guard_weight, returnWeight_eq_oQueSou, returnWeight_eq_oQueSou,
    o_que_sou_das_solucoes, o_que_sou_das_solucoes]
  simp [pow_succ, hone]
  ring

end Count
end GoalPNP.JonesGuardedRead

#print axioms GoalPNP.JonesGuardedRead.whole_return
#print axioms GoalPNP.JonesGuardedRead.restricted_return
#print axioms GoalPNP.JonesGuardedRead.restricted_degenerate
#print axioms GoalPNP.JonesGuardedRead.guard_weight
#print axioms GoalPNP.JonesGuardedRead.singleton_gap
