import TGLExt.PonteCookLevin

set_option autoImplicit false

namespace GoalPNP.IgnoreCertificate

open Turing Turing.TM2.Stmt TGLExt.PonteCookLevin

variable {γ : Type} (M : FinTM2)
attribute [local instance] FinTM2.kFin FinTM2.ΛFin FinTM2.σFin

abbrev Cell (γ : Type) : Sum Bool M.K → Type
  | .inl _ => γ
  | .inr k => M.Γ k

abbrev Reg (γ : Type) := Option γ × M.σ
abbrev Phase := Option Bool
abbrev Label := Sum Phase M.Λ
abbrev Code (γ : Type) := TM2.Stmt (Cell M γ) (Label M) (Reg M γ)
abbrev Config (γ : Type) := TM2.Cfg (Cell M γ) (Label M) (Reg M γ)

def liftCode (γ : Type) : M.Stmt → Code M γ
  | .push k f q => push (.inr k) (fun r => f r.2) (liftCode γ q)
  | .peek k f q => peek (.inr k) (fun r x => (r.1, f r.2 x)) (liftCode γ q)
  | .pop k f q => pop (.inr k) (fun r x => (r.1, f r.2 x)) (liftCode γ q)
  | .load f q => load (fun r => (r.1, f r.2)) (liftCode γ q)
  | .branch f a b => branch (fun r => f r.2) (liftCode γ a) (liftCode γ b)
  | .goto f => goto (fun r => .inr (f r.2))
  | .halt => halt

def banks (raw scratch : List γ) (s : ∀ k, List (M.Γ k)) :
    ∀ k, List (Cell M γ k)
  | .inl false => raw
  | .inl true => scratch
  | .inr k => s k

theorem banks_right (a b : List γ) (s : ∀ k, List (M.Γ k))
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

def embed (γ : Type) (c : M.Cfg) : Config M γ :=
  ⟨c.l.map Sum.inr, (none, c.var), banks M [] [] c.stk⟩

theorem lift_aux (q : M.Stmt) (v : M.σ) (s : ∀ k, List (M.Γ k)) :
    TM2.stepAux (liftCode M γ q) (none, v) (banks M [] [] s) =
      embed M γ (TM2.stepAux q v s) := by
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


variable [Fintype γ] [DecidableEq γ] (sep : γ) (readIn : γ → M.Γ M.k₀)

def again (phase : Phase) : Code M γ :=
  load (fun r => (none, r.2)) (goto fun _ => .inl phase)

/-- Prefix and scratch stacks are disjoint from all stacks used by the decider. -/
def wrapped : FinTM2 where
  K := Sum Bool M.K
  k₀ := .inl false
  k₁ := .inr M.k₁
  Γ := Cell M γ
  Λ := Label M
  main := .inl none
  σ := Reg M γ
  initialState := (none, M.initialState)
  m
    | .inr l => liftCode M γ (M.m l)
    | .inl none => pop (.inl false) (fun r s => (s, r.2))
        (branch (fun r => r.1.isSome)
          (branch (fun r => decide (r.1.getD sep = sep))
            (again M (some false))
            (push (.inl true) (fun r => r.1.getD sep) (again M none)))
          (again M (some true)))
    | .inl (some false) => pop (.inl false) (fun r s => (s, r.2))
        (branch (fun r => r.1.isSome) (again M (some false)) (again M (some true)))
    | .inl (some true) => pop (.inl true) (fun r s => (s, r.2))
        (branch (fun r => r.1.isSome)
          (push (.inr M.k₀) (fun r => readIn (r.1.getD sep)) (again M (some true)))
          (goto fun _ => .inr M.main))

abbrev advance (q : Option (Config M γ)) := q.bind (wrapped M sep readIn).step

theorem embedded_step (c : Option M.Cfg) :
    advance M sep readIn (c.map (embed M γ)) = (c.bind M.step).map (embed M γ) := by
  rcases c with _ | ⟨l, v, s⟩
  · rfl
  cases l with
  | none => rfl
  | some l =>
    change some (TM2.stepAux (liftCode M γ (M.m l)) (none, v) (banks M [] [] s)) = _
    exact congrArg some (lift_aux M (M.m l) v s)

theorem embedded_steps (n : ℕ) (c : Option M.Cfg) :
    (advance M sep readIn)^[n] (c.map (embed M γ)) =
      (((fun o : Option M.Cfg => o.bind M.step)^[n]) c).map (embed M γ) := by
  induction n generalizing c with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply, embedded_step, ih, Function.iterate_succ_apply]

end GoalPNP.IgnoreCertificate
