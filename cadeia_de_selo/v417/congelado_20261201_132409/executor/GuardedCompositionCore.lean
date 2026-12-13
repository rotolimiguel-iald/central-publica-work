import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

namespace GuardedComposition

open Turing Turing.TM2.Stmt TGLExt.APonteAoTM2

variable (M : FinTM2)
attribute [local instance] FinTM2.kFin FinTM2.ΛFin FinTM2.σFin

abbrev Cell : Sum Bool M.K → Type
  | .inl _ => Simbolo
  | .inr k => M.Γ k

abbrev Reg := Option Simbolo × M.σ
abbrev Label := Sum Bool M.Λ
abbrev Code := TM2.Stmt (Cell M) (Label M) (Reg M)
abbrev Config := TM2.Cfg (Cell M) (Label M) (Reg M)

def liftCode : M.Stmt → Code M
  | .push k f q => push (.inr k) (fun r => f r.2) (liftCode q)
  | .peek k f q => peek (.inr k) (fun r x => (r.1, f r.2 x)) (liftCode q)
  | .pop k f q => pop (.inr k) (fun r x => (r.1, f r.2 x)) (liftCode q)
  | .load f q => load (fun r => (r.1, f r.2)) (liftCode q)
  | .branch f a b => branch (fun r => f r.2) (liftCode a) (liftCode b)
  | .goto f => goto (fun r => .inr (f r.2))
  | .halt => halt

def banks (raw scratch : List Simbolo) (s : ∀ k, List (M.Γ k)) :
    ∀ k, List (Cell M k)
  | .inl false => raw
  | .inl true => scratch
  | .inr k => s k

theorem banks_right (a b : List Simbolo) (s : ∀ k, List (M.Γ k))
    (k : M.K) (v : List (M.Γ k)) :
    Function.update (banks M a b s) (.inr k) v =
      banks M a b (Function.update s k v) := by
  funext i
  cases i with
  | inl tag => cases tag <;> rfl
  | inr j =>
    by_cases e : j = k
    · subst j
      simp [banks]
    · have ne : (Sum.inr j : Sum Bool M.K) ≠ .inr k := fun h => e (Sum.inr.inj h)
      simp [Function.update_of_ne ne, banks, Function.update_of_ne e]

def embed (c : M.Cfg) : Config M :=
  ⟨c.l.map Sum.inr, (none, c.var), banks M [] [] c.stk⟩

theorem lift_aux (q : M.Stmt) (v : M.σ) (s : ∀ k, List (M.Γ k)) :
    TM2.stepAux (liftCode M q) (none, v) (banks M [] [] s) =
      embed M (TM2.stepAux q v s) := by
  induction q generalizing v s with
  | push k f q ih =>
    simp only [liftCode, TM2.stepAux, banks_right]
    apply ih
  | peek k f q ih =>
    simp only [liftCode, TM2.stepAux]
    apply ih
  | pop k f q ih =>
    simp only [liftCode, TM2.stepAux, banks_right]
    apply ih
  | load f q ih => exact ih _ _
  | branch f q₁ q₂ h₁ h₂ =>
    cases h : f v <;> simp [liftCode, TM2.stepAux, h, h₁, h₂]
  | goto f => rfl
  | halt => rfl

variable (readIn : Simbolo → M.Γ M.k₀)
variable (first : Simbolo → Simbolo) (extra : Simbolo → Option Simbolo)

def again (restore : Bool) : Code M :=
  load (fun r => (none, r.2)) (goto fun _ => .inl restore)

def emitFirst : Code M :=
  push (.inr M.k₀) (fun r => readIn (first (r.1.getD .sep))) (again M true)

/-- The preprocessing stacks are disjoint from all stacks of the supplied machine. -/
def wrapped : FinTM2 where
  K := Sum Bool M.K
  k₀ := .inl false
  k₁ := .inr M.k₁
  Γ := Cell M
  Λ := Label M
  main := .inl false
  σ := Reg M
  initialState := (none, M.initialState)
  m
    | .inr l => liftCode M (M.m l)
    | .inl false => pop (.inl false) (fun r s => (s, r.2))
        (branch (fun r => r.1.isSome)
          (push (.inl true) (fun r => r.1.getD .sep) (again M false))
          (goto fun _ => .inl true))
    | .inl true => pop (.inl true) (fun r s => (s, r.2))
        (branch (fun r => r.1.isSome)
          (branch (fun r => (extra (r.1.getD .sep)).isSome)
            (push (.inr M.k₀) (fun r => readIn ((extra (r.1.getD .sep)).getD .sep))
              (emitFirst M readIn first))
            (emitFirst M readIn first))
          (goto fun _ => .inr M.main))

abbrev advance (q : Option (Config M)) := q.bind (wrapped M readIn first extra).step

theorem embedded_step (c : Option M.Cfg) :
    advance M readIn first extra (c.map (embed M)) = (c.bind M.step).map (embed M) := by
  rcases c with _ | ⟨l, v, s⟩
  · rfl
  cases l with
  | none => rfl
  | some l =>
    change some (TM2.stepAux (liftCode M (M.m l)) (none, v) (banks M [] [] s)) = _
    exact congrArg some (lift_aux M (M.m l) v s)

theorem embedded_steps (n : ℕ) (c : Option M.Cfg) :
    (advance M readIn first extra)^[n] (c.map (embed M)) =
      (((fun o : Option M.Cfg => o.bind M.step)^[n]) c).map (embed M) := by
  induction n generalizing c with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply, embedded_step, ih, Function.iterate_succ_apply]

end GuardedComposition
