import ClockedVerifierSemantics

set_option autoImplicit false

namespace GoalPNP.ClockedVerifierTM2

open Turing Turing.TM2.Stmt
open CLRS.Chapter34.Turing.CookLevin (stutterStep tm2OutputsInTime_iff_stutter_haltList)

variable (M : FinTM2)
attribute [local instance] FinTM2.kFin FinTM2.ΛFin FinTM2.σFin

abbrev Cell : Unit ⊕ M.K → Type
  | .inl _ => Unit
  | .inr k => M.Γ k

abbrev Code := TM2.Stmt (Cell M) (Option M.Λ) (Bool × M.σ)
abbrev Config := TM2.Cfg (Cell M) (Option M.Λ) (Bool × M.σ)

private def lift : M.Stmt → Code M
  | .push k f q => push (.inr k) (fun r => f r.2) (lift q)
  | .pop k f q => pop (.inr k) (fun r x => (true, f r.2 x)) (lift q)
  | .peek k f q => peek (.inr k) (fun r x => (true, f r.2 x)) (lift q)
  | .load f q => load (fun r => (true, f r.2)) (lift q)
  | .branch b q r => branch (fun v => b v.2) (lift q) (lift r)
  | .goto f => goto (fun r => some (f r.2))
  | .halt => goto (fun _ => none)

/-- Fuel is a distinguished unary stack. One fuel symbol buys exactly one original
outer step, or a stutter if the original program has already halted. On exhaustion
the finite register records whether the original program actually halted. -/
def machine : FinTM2 where
  K := Unit ⊕ M.K
  k₀ := .inr M.k₀
  k₁ := .inr M.k₁
  Γ := Cell M
  Γk₀Fin := M.Γk₀Fin
  Λ := Option M.Λ
  main := some M.main
  σ := Bool × M.σ
  initialState := (true, M.initialState)
  m := fun l => pop (.inl ()) (fun r fuel => (fuel.isSome, r.2))
    (branch Prod.fst
      (match l with | none => goto (fun _ => none) | some s => lift M (M.m s))
      (load (fun r => (l.isNone, r.2)) halt))

private def banks (fuel : List Unit) (s : ∀ k, List (M.Γ k)) : ∀ i, List (Cell M i)
  | .inl _ => fuel
  | .inr k => s k

private theorem write_fuel (a b : List Unit) (s : ∀ k, List (M.Γ k)) :
    Function.update (banks M a s) (.inl ()) b = banks M b s := by
  funext k
  rcases k with ⟨⟩ | i <;> rfl

private theorem write_stack (fuel : List Unit) (s : ∀ k, List (M.Γ k))
    (k : M.K) (w : List (M.Γ k)) :
    Function.update (banks M fuel s) (.inr k) w = banks M fuel (Function.update s k w) := by
  funext i
  cases i with
  | inl => rfl
  | inr j =>
    by_cases e : j = k
    · subst j; simp [banks]
    · have ne : (Sum.inr j : Unit ⊕ M.K) ≠ .inr k := fun h => e (Sum.inr.inj h)
      simp [Function.update_of_ne ne, Function.update_of_ne e, banks]

def prepared (fuel : List Unit) (c : M.Cfg) : Config M :=
  ⟨some c.l, (true, c.var), banks M fuel c.stk⟩

private def finished (c : M.Cfg) : Config M := ⟨none, (c.l.isNone, c.var), banks M [] c.stk⟩

private theorem lift_aux (q : M.Stmt) (fuel : List Unit) (v : M.σ) (s : ∀ k, List (M.Γ k)) :
    TM2.stepAux (lift M q) (true, v) (banks M fuel s) = prepared M fuel (TM2.stepAux q v s) := by
  induction q generalizing v s with
  | push k f q ih => simp only [lift, TM2.stepAux, write_stack]; apply ih
  | pop k f q ih => simp only [lift, TM2.stepAux, write_stack]; apply ih
  | peek k f q ih => exact ih _ _
  | load f q ih => exact ih _ _
  | branch f q r hl hr => cases h : f v <;> simp [lift, TM2.stepAux, h, hl, hr]
  | goto f => rfl
  | halt => rfl

def tick (c : Option (Config M)) := c.bind (machine M).step

theorem fuel_step (fuel : List Unit) (c : M.Cfg) :
    tick M (some (prepared M (() :: fuel) c)) = some (prepared M fuel (stutterStep M c)) := by
  rcases c with ⟨_ | l, v, s⟩
  · exact congrArg (fun t => some (⟨some none, (true, v), t⟩ : Config M))
      (write_fuel M (() :: fuel) fuel s)
  · have move := congrArg (TM2.stepAux (lift M (M.m l)) (true, v))
      (write_fuel M (() :: fuel) fuel s)
    exact congrArg some (move.trans (lift_aux M (M.m l) fuel v s))

private theorem fuel_empty (c : M.Cfg) :
    tick M (some (prepared M [] c)) = some (finished M c) := by
  rcases c with ⟨l, v, s⟩
  exact congrArg (fun t => some (⟨none, (l.isNone, v), t⟩ : Config M)) (write_fuel M [] [] s)

private theorem physical_horizon (fuel : ℕ) (c : M.Cfg) :
    (tick M)^[fuel + 1] (some (prepared M (List.replicate fuel ()) c)) =
      some (finished M ((stutterStep M)^[fuel] c)) := by
  induction fuel generalizing c with
  | zero => exact fuel_empty M c
  | succ n ih =>
    rw [List.replicate_succ, Function.iterate_succ_apply, fuel_step, ih]
    rfl

private theorem finished_halt (out : List (M.Γ M.k₁)) :
    finished M (haltList M out) = haltList (machine M) out := by
  unfold finished haltList
  congr 1
  funext k
  cases k with
  | inl => rfl
  | inr i =>
    by_cases e : i = M.k₁
    · subst i; simp [machine, banks]
    · have ne : (Sum.inr i : Unit ⊕ M.K) ≠ .inr M.k₁ := fun h => e (Sum.inr.inj h)
      simp [machine, banks, ne, e]

private theorem finished_clean (c : M.Cfg) (out : List (M.Γ M.k₁)) :
    finished M c = haltList (machine M) out ↔ c = haltList M out := by
  rw [← finished_halt]
  constructor
  · intro h
    have hl := congrArg (fun (v : Config M) => v.var.1) h
    have hv := congrArg (fun (v : Config M) => v.var.2) h
    have hs (k : M.K) := congrArg (fun (v : Config M) => v.stk (.inr k)) h
    change c.l.isNone = true at hl
    have hlabel := Option.isNone_iff_eq_none.mp hl
    change c.var = M.initialState at hv
    have hstack : c.stk = (haltList M out).stk := funext hs
    cases c
    congr
  · rintro rfl; rfl

/-- Exact physical clean accepting run from a prepared configuration. A wrong output,
an unhalted label, dirty work tapes, or a dirty register prevent equality at the deadline. -/
theorem run_clean_iff (input : List (M.Γ M.k₀)) (out : List (M.Γ M.k₁)) (fuel : ℕ) :
    (tick M)^[fuel + 1] (some (prepared M (List.replicate fuel ()) (initList M input))) =
        some (haltList (machine M) out) ↔ Nonempty (TM2OutputsInTime M input (some out) fuel) := by
  rw [physical_horizon]
  exact Iff.trans ⟨Option.some.inj, congrArg some⟩ ((finished_clean M _ out).trans
    (tm2OutputsInTime_iff_stutter_haltList M input out fuel).symm)

end GoalPNP.ClockedVerifierTM2

#print axioms GoalPNP.ClockedVerifierTM2.fuel_step
#print axioms GoalPNP.ClockedVerifierTM2.run_clean_iff
