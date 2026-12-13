import GuardedSATFromUnit

set_option autoImplicit false

namespace FixedUnitEquivalence

open Turing Turing.TM2.Stmt TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ATetelestaiNaTM2 (satisfazivel_iff_satcru)
open GuardedComposition (FixedUnitReader frontierOfFixedUnitReader)
open GuardedUnit (guardLit)
open ClauseContinuation

variable (M : FinTM2)
attribute [local instance] FinTM2.kFin FinTM2.ΛFin FinTM2.σFin FinTM2.Γk₀Fin

private abbrev Config := TM2.Cfg M.Γ (Option M.Λ) M.σ
private abbrev Code := TM2.Stmt M.Γ (Option M.Λ) M.σ

/-- The new entry has label `none`; all original labels are lifted by `some`. -/
private def liftLabels : M.Stmt → Code M
  | .push k f q => push k f (liftLabels q)
  | .peek k f q => peek k f (liftLabels q)
  | .pop k f q => pop k f (liftLabels q)
  | .load f q => load f (liftLabels q)
  | .branch f q r => branch f (liftLabels q) (liftLabels r)
  | .goto f => goto (fun v => some (f v))
  | .halt => halt

private def embed (q : M.Cfg) : Config M := ⟨q.l.map some, q.var, q.stk⟩

private theorem lift_aux (q : M.Stmt) (v : M.σ) (s : ∀ k, List (M.Γ k)) :
    TM2.stepAux (liftLabels M q) v s = embed M (TM2.stepAux q v s) := by
  induction q generalizing v s with
  | push k f q ih => apply ih
  | peek k f q ih => apply ih
  | pop k f q ih => apply ih
  | load f q ih => apply ih
  | branch f q r hq hr => cases h : f v <;> simp [liftLabels, TM2.stepAux, h, hq, hr]
  | goto f => rfl
  | halt => rfl

variable (u v : M.Γ M.k₀)

/-- In one transition push v and then u on top of the input, then enter M. -/
def prefixMachine : FinTM2 where
  K := M.K
  kDecidableEq := M.kDecidableEq
  k₀ := M.k₀
  k₁ := M.k₁
  Γ := M.Γ
  σ := M.σ
  initialState := M.initialState
  Λ := Option M.Λ
  main := none
  m
    | none => push M.k₀ (fun _ => v) (push M.k₀ (fun _ => u) (goto fun _ => some M.main))
    | some l => liftLabels M (M.m l)

private abbrev advance (q : Option (Config M)) := q.bind (prefixMachine M u v).step

private theorem embedded_step (c : Option M.Cfg) :
    advance M u v (c.map (embed M)) = (c.bind M.step).map (embed M) := by
  rcases c with _ | ⟨l, st, s⟩
  · rfl
  cases l with
  | none => rfl
  | some l => exact congrArg some (lift_aux M (M.m l) st s)

private theorem embedded_steps (n : ℕ) (c : Option M.Cfg) :
    (advance M u v)^[n] (c.map (embed M)) =
      (((fun o : Option M.Cfg => o.bind M.step)^[n]) c).map (embed M) := by
  induction n generalizing c with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply, embedded_step, ih, Function.iterate_succ_apply]

private theorem enters (w : List (M.Γ M.k₀)) :
    advance M u v (some (initList (prefixMachine M u v) w)) =
      some (embed M (initList M (u :: v :: w))) := by
  simp [advance, prefixMachine, initList, embed, FinTM2.step, TM2.step, TM2.stepAux]
  congr
  funext k
  by_cases h : k = M.k₀
  · subst k
    simp
  · simp [h]

def prefixedOutputs (w : List (M.Γ M.k₀)) (out : List (M.Γ M.k₁)) (t : ℕ)
    (h : TM2OutputsInTime M (u :: v :: w) (some out) t) :
    TM2OutputsInTime (prefixMachine M u v) w (some out) (t + 1) := by
  refine ⟨⟨h.steps + 1, ?_⟩, Nat.succ_le_succ h.steps_le_m⟩
  change (advance M u v)^[h.steps + 1] (some (initList (prefixMachine M u v) w)) =
      some (embed M (haltList M out))
  rw [Function.iterate_succ_apply, enters]
  have lift := embedded_steps M u v h.steps (some (initList M (u :: v :: w)))
  have run := h.evals_in_steps
  change ((fun o : Option M.Cfg => o.bind M.step)^[h.steps]) (some (initList M (u :: v :: w))) =
      some (haltList M out) at run
  rw [run] at lift
  exact lift

private def negativeFirst (p : FormulaCrua) : FormulaCrua := [(0, false)] :: p

private theorem encoded (p : FormulaCrua) :
    codificaSoFormula (negativeFirst p) = Simbolo.litF :: .fimC :: codificaSoFormula p := by
  rfl

private theorem sat_neg_front (p : FormulaCrua) :
    SATcru (negativeFirst p) ↔ SATcru (p ++ veto [guardLit]) := by
  change (∃ a, models a (veto [guardLit] ++ p)) ↔ ∃ a, models a (p ++ veto [guardLit])
  simp_rw [models_append]
  exact exists_congr (fun _ => and_comm)

private theorem bit (p : FormulaCrua) :
    decideSAT (negativeFirst p) = !(redundant p [guardLit]) := by
  classical
  have ha : decideSAT (negativeFirst p) = true ↔ SATcru (p ++ veto [guardLit]) := by
    rw [decideSAT, decide_eq_true_eq, satisfazivel_iff_satcru, sat_neg_front]
  have hb := redundant_correct p [guardLit]
  cases hd : decideSAT (negativeFirst p) <;> cases hr : redundant p [guardLit] <;> simp_all

/-- The promise of a satisfiable prefix is unnecessary for this direction. -/
noncomputable def readerOfSAT
    (D : TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) : FixedUnitReader where
  tm := prefixMachine D.tm (D.inputAlphabet.symm .litF) (D.inputAlphabet.symm .fimC)
  inputAlphabet := D.inputAlphabet
  outputAlphabet := D.outputAlphabet.trans Equiv.boolNot
  time := D.time.comp (Polynomial.X + 2) + 1
  outputs := by
    intro p _
    have h := D.outputsFun (negativeFirst p)
    rw [encoded, bit] at h
    let w := codificaSoFormula p
    have run := prefixedOutputs D.tm (D.inputAlphabet.symm .litF) (D.inputAlphabet.symm .fimC)
      (w.map D.inputAlphabet.symm) [D.outputAlphabet.symm (!(redundant p [guardLit]))] _ h
    refine ⟨run.toEvalsTo, run.steps_le_m.trans ?_⟩
    change D.time.eval ((codificaSoFormula p).length + 2) + 1 ≤ _
    simp [Polynomial.eval_comp]

theorem frontier_iff_fixedUnitReader : AFronteira ↔ Nonempty FixedUnitReader :=
  ⟨fun ⟨d⟩ => ⟨readerOfSAT d⟩, fun ⟨d⟩ => frontierOfFixedUnitReader d⟩

end FixedUnitEquivalence

#print axioms FixedUnitEquivalence.frontier_iff_fixedUnitReader
