import ClauseContinuation
import RawSupportReader

set_option autoImplicit false

namespace ClauseContinuation

open TGLExt.PonteCookLevin
open GoalPNP.MonotoneSupport (readRaw readRaw_correct)

/-- First look for an already stored clause contained in the incoming clause.
Only the remaining cases run a consistency query on the old prefix. -/
def redundant (p : FormulaCrua) (c : Clause) : Bool :=
  if p.any (fun d => d.all (fun l => c.contains l)) then true
  else !(readRaw (p ++ veto c))

theorem redundant_correct (p : FormulaCrua) (c : Clause) :
    redundant p c = true ↔ ¬ SATcru (p ++ veto c) := by
  unfold redundant
  split
  next h =>
    obtain ⟨d, hd, hsub⟩ := List.any_eq_true.mp h
    refine ⟨fun _ hs => ?_, fun _ => rfl⟩
    obtain ⟨a, hp, hf⟩ := (sat_append_veto p c).mp hs
    obtain ⟨l, hl, hv⟩ := hp d hd
    exact hf ⟨l, by simpa using (List.all_eq_true.mp hsub l hl), hv⟩
  next _ =>
    cases hb : readRaw (p ++ veto c) <;> simp_all [← readRaw_correct]

/-- This online rule drops exactly the incoming clauses which can be dropped
without changing the verdict under any continuation. -/
def insertClause (p : FormulaCrua) (c : Clause) : FormulaCrua :=
  if redundant p c then p else c :: p

theorem insertClause_models (p : FormulaCrua) (c : Clause) (a : Assignment) :
    models a (insertClause p c) ↔ models a (c :: p) := by
  unfold insertClause
  split
  next h =>
    have hf := (redundant_correct p c).mp h
    constructor
    · intro hp
      have hc : holds a c := by
        by_contra hbad
        exact hf ((sat_append_veto p c).mpr ⟨a, hp, hbad⟩)
      intro d hd
      rcases List.mem_cons.mp hd with rfl | hd
      · exact hc
      · exact hp d hd
    · exact fun hp d hd => hp d (List.mem_cons_of_mem _ hd)
  next _ => rfl

theorem insertClause_skip_exactly (p : FormulaCrua) (c : Clause) :
    redundant p c = true ↔
      ∀ s, SATcru (p ++ s) ↔ SATcru ((c :: p) ++ s) := by
  constructor
  · intro h s
    have hm (a : Assignment) : models a p ↔ models a (c :: p) := by
      simpa [insertClause, h] using insertClause_models p c a
    change (∃ a, models a (p ++ s)) ↔ (∃ a, models a ((c :: p) ++ s))
    simp_rw [models_append, ← hm]
  · intro h
    exact (redundant_correct p c).mpr
      (fun hs => member_veto_unsat (p := c :: p) List.mem_cons_self ((h (veto c)).mp hs))

/-- Absorption while streaming. Every remaining clause is stored once. -/
def pruneFrom : FormulaCrua → FormulaCrua → FormulaCrua
  | p, [] => p
  | p, c :: tail => pruneFrom (insertClause p c) tail

theorem pruneFrom_models (p input : FormulaCrua) (a : Assignment) :
    models a (pruneFrom p input) ↔ models a p ∧ models a input := by
  induction input generalizing p with
  | nil => simp [pruneFrom, models]
  | cons c tail ih =>
    rw [pruneFrom, ih, insertClause_models]
    simp [models, List.mem_cons, or_imp, forall_and, and_left_comm, and_assoc, and_comm]

/-- The fallback on the empty incoming clause already computes UNSAT. -/
theorem redundant_empty_clause (p : FormulaCrua) :
    redundant p [] = true ↔ ¬ SATcru p := by
  simpa [veto] using redundant_correct p []

end ClauseContinuation

#print axioms ClauseContinuation.redundant_correct
#print axioms ClauseContinuation.insertClause_skip_exactly
#print axioms ClauseContinuation.pruneFrom_models
#print axioms ClauseContinuation.redundant_empty_clause
