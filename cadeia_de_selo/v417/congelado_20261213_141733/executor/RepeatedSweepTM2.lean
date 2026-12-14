import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false
namespace GoalPNP.RepeatedSweepTM2

open Turing TGLExt.APonteAoTM2

/-- At each input symbol the controller retains at most one symbol for the next pass. -/
structure Driver (S A : Type) where
  start : S
  transition : S → Simbolo → S × Option Simbolo
  finish : S → A ⊕ S

namespace Driver
variable {S A : Type} (d : Driver S A)

/-- The final control state and the next word in its original orientation. -/
def pass (d : Driver S A) (s : S) : List Simbolo → S × List Simbolo
  | [] => (s, [])
  | x :: xs =>
    let (s', keep) := d.transition s x
    let (s'', rest) := pass d s' xs
    (s'', keep.toList ++ rest)

theorem pass_length (s : S) (w : List Simbolo) : (d.pass s w).2.length ≤ w.length := by
  induction w generalizing s with
  | nil => rfl
  | cons x xs ih =>
    cases t : d.transition s x with
    | mk next keep =>
      have le := ih next
      cases keep <;> simp [pass,t] <;> omega

/-- An execution specifies exactly which words each successive pass consumes. -/
inductive Runs : S → List Simbolo → A → ℕ → Type where
  | stop {s w ans} (h : d.finish (d.pass s w).1 = .inl ans) : Runs s w ans 1
  | more {s w ans n nextState} (h : d.finish (d.pass s w).1 = .inr nextState)
      (tail : Runs nextState (d.pass s w).2 ans n) : Runs s w ans (n+1)

def Runs.cost {s w ans n} : d.Runs s w ans n → ℕ
  | .stop _ => w.length + (d.pass s w).2.length + 2
  | .more _ tail => w.length + (d.pass s w).2.length + 2 + tail.cost

theorem Runs.bound {s w ans n} (h : d.Runs s w ans n) :
    h.cost ≤ n*(2*w.length+2) := by
  induction h with
  | @stop s w ans _ =>
    simp only [cost,one_mul]
    have := d.pass_length s w
    omega
  | @more s w ans n next _ tail ih =>
    have shrink := d.pass_length s w
    have total := ih.trans (Nat.mul_le_mul_left n (show
      2*(d.pass s w).2.length+2 ≤ 2*w.length+2 by omega))
    change w.length+(d.pass s w).2.length+2+tail.cost ≤ (n+1)*(2*w.length+2)
    rw [Nat.add_mul,one_mul]
    omega

inductive Stack where
  | input | archive | output
  deriving DecidableEq, Fintype

def Alpha (A : Type) : Stack → Type
  | .input | .archive => Simbolo
  | .output => A

inductive Phase (S A : Type) where
  | scan (s : S)
  | restore (s : S)
  | wipe (out : A)
  deriving DecidableEq, Fintype

abbrev Stmt (S A : Type) := TM2.Stmt (Alpha A) (Phase S A) (Option Simbolo)

variable [Fintype S] [Fintype A]

private def leave (s : S) : Phase S A :=
  match d.finish s with
  | .inl answer => .wipe answer
  | .inr next => .restore next

def machine : FinTM2 where
  K := Stack
  k₀ := .input
  k₁ := .output
  Γ := Alpha A
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)
  Λ := Phase S A
  main := .scan d.start
  σ := Option Simbolo
  initialState := none
  m
    | .scan s =>
      let result := fun r : Option Simbolo => d.transition s (r.getD .sep)
      let next : Stmt S A := .goto (fun r => .scan (result r).1)
      .pop .input (fun _ x => x) (.branch Option.isSome
        (.branch (fun r => (result r).2.isSome)
          (.push .archive (fun r => (result r).2.getD .sep) next) next)
        (.goto (fun _ => d.leave s)))
    | .restore s =>
      .pop .archive (fun _ x => x) (.branch Option.isSome
        (.push .input (fun r => r.getD .sep) (.goto fun _ => .restore s))
        (.goto fun _ => .scan s))
    | .wipe a =>
      .pop .archive (fun _ x => x) (.branch Option.isSome (.goto fun _ => .wipe a)
        (.push .output (fun _ => a) .halt))

private def tapes (w a : List Simbolo) (o : List A) : (k : Stack) → List (Alpha A k)
  | .input => w
  | .archive => a
  | .output => o

private def cfg (q : Option (Phase S A)) (v : Option Simbolo) (w a : List Simbolo) (o : List A) :
    d.machine.Cfg := ⟨q,v,tapes w a o⟩

private def tick (q : Option d.machine.Cfg) := q.bind d.machine.step

private theorem scanCell (s : S) (v : Option Simbolo) (x : Simbolo) (w a : List Simbolo) :
    d.machine.step (d.cfg (some (.scan s)) v (x :: w) a []) =
      some (d.cfg (some (.scan (d.transition s x).1)) (some x) w ((d.transition s x).2.toList ++ a) []) := by
  apply congrArg some
  let base := Function.update (tapes (x::w) a ([] : List A)) Stack.input w
  let st := some (Phase.scan (A := A) (d.transition s x).1)
  change (match (d.transition s x).2.isSome with
    | true => (⟨st,some x,Function.update base Stack.archive ((d.transition s x).2.getD .sep :: a)⟩ : d.machine.Cfg)
    | false => ⟨st,some x,base⟩) = _
  cases h : (d.transition s x).2 <;>
    apply (TM2.Cfg.mk.injEq ..).mpr <;>
    refine ⟨rfl,rfl,funext ?_⟩ <;> intro k <;> cases k <;> rfl

private theorem scanEnd (s : S) (v : Option Simbolo) (a : List Simbolo) :
    d.machine.step (d.cfg (some (.scan s)) v [] a []) =
      some (d.cfg (some (d.leave s)) none [] a []) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl,rfl,funext ?_⟩
  intro k; cases k <;> rfl

private theorem scanRun (s : S) (v : Option Simbolo) (w a : List Simbolo) :
    d.tick^[w.length+1] (some (d.cfg (some (.scan s)) v w a [])) =
      some (d.cfg (some (d.leave (d.pass s w).1)) none [] ((d.pass s w).2.reverse ++ a) []) := by
  induction w generalizing s v a with
  | nil => exact d.scanEnd s v a
  | cons x xs ih =>
    rw [List.length_cons,Function.iterate_succ_apply]
    have first : d.tick (some (d.cfg (some (.scan s)) v (x :: xs) a [])) = _ := d.scanCell s v x xs a
    rw [first,ih]
    cases tr : d.transition s x with
    | mk s' keep =>
      cases keep <;> simp [pass,tr,List.reverse_cons,List.append_assoc]

private theorem restoreRun (s : S) (v : Option Simbolo) (w a : List Simbolo) :
    d.tick^[a.length+1] (some (d.cfg (some (.restore s)) v w a [])) =
      some (d.cfg (some (.scan s)) none (a.reverse ++ w) [] []) := by
  induction a generalizing w v with
  | nil =>
    apply congrArg some
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩
    intro k; cases k <;> rfl
  | cons x xs ih =>
    have first : d.tick (some (d.cfg (some (.restore s)) v w (x::xs) [])) =
        some (d.cfg (some (.restore s)) (some x) (x::w) xs []) := by
      apply congrArg some
      apply (TM2.Cfg.mk.injEq ..).mpr
      refine ⟨rfl,rfl,funext ?_⟩
      intro k; cases k <;> rfl
    rw [List.length_cons,Function.iterate_succ_apply,first,ih]
    simp [List.reverse_cons,List.append_assoc]

private theorem wipeRun (ans : A) (v : Option Simbolo) (a : List Simbolo) :
    d.tick^[a.length+1] (some (d.cfg (some (.wipe ans)) v [] a [])) =
      some (d.cfg none none [] [] [ans]) := by
  induction a generalizing v with
  | nil =>
    apply congrArg some
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩
    intro k; cases k <;> rfl
  | cons x xs ih =>
    have first : d.tick (some (d.cfg (some (.wipe ans)) v [] (x::xs) [])) =
        some (d.cfg (some (.wipe ans)) (some x) [] xs []) := by
      apply congrArg some
      apply (TM2.Cfg.mk.injEq ..).mpr
      refine ⟨rfl,rfl,funext ?_⟩
      intro k; cases k <;> rfl
    rw [List.length_cons,Function.iterate_succ_apply,first,ih]

private theorem run_correct {s w ans n} (h : d.Runs s w ans n) :
    d.tick^[h.cost] (some (d.cfg (some (.scan s)) none w [] [])) =
      some (d.cfg none none [] [] [ans]) := by
  induction h with
  | @stop s w ans finish =>
    have cut : d.leave (d.pass s w).1 = .wipe ans := by simp [leave,finish]
    rw [Runs.cost,show w.length + (d.pass s w).2.length + 2 =
      ((d.pass s w).2.length+1)+(w.length+1) by omega,
      Function.iterate_add_apply,d.scanRun,List.append_nil,cut]
    simpa only [List.length_reverse] using d.wipeRun ans none (d.pass s w).2.reverse
  | @more s w ans n next finish tail ih =>
    have cut : d.leave (d.pass s w).1 = .restore next := by simp [leave,finish]
    rw [Runs.cost,show w.length + (d.pass s w).2.length + 2 + tail.cost =
      tail.cost+(((d.pass s w).2.length+1)+(w.length+1)) by omega,
      Function.iterate_add_apply,Function.iterate_add_apply,d.scanRun,List.append_nil,cut]
    have rewound := d.restoreRun next none [] (d.pass s w).2.reverse
    rw [List.length_reverse,List.reverse_reverse,List.append_nil] at rewound
    rw [rewound,ih]

/-- The bound includes every input pop, every restore/wipe pop and both end markers. -/
def outputs {w ans n} (h : d.Runs d.start w ans n) :
    TM2OutputsInTime d.machine w (some [ans]) (n*(2*w.length+2)) := by
  have init : initList d.machine w = d.cfg (some (.scan d.start)) none w [] [] := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  have halt : haltList d.machine [ans] = d.cfg none none [] [] [ans] := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  refine ⟨⟨h.cost,?_⟩,h.bound⟩
  change d.tick^[h.cost] (some (initList d.machine w)) = some (haltList d.machine [ans])
  rw [init,halt,d.run_correct h]

end Driver
end GoalPNP.RepeatedSweepTM2

#print axioms GoalPNP.RepeatedSweepTM2.Driver.pass_length
#print axioms GoalPNP.RepeatedSweepTM2.Driver.Runs.bound
#print axioms GoalPNP.RepeatedSweepTM2.Driver.outputs

