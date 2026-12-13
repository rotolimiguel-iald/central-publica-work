import ProjectedDigitScan
import FirstReadEcho

set_option autoImplicit false
namespace GoalPNP.ProjectedDigitHandoff

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open ProjectedDigitScan (Scan start advance verdict)

abbrev Out := Simbolo ⊕ Bool

inductive Stack where
  | input | archive | output
  deriving DecidableEq, Fintype

def Alpha : Stack → Type
  | .input | .archive => Simbolo
  | .output => Out

inductive Phase where
  | scan (s : Scan)
  | drain (decision : Option Bool)
  deriving DecidableEq, Fintype

abbrev Stmt := TM2.Stmt Alpha Phase (Option Simbolo)

private def drainCell (decision : Option Bool) : Stmt :=
  match decision with
  | none => .push .output (fun r => .inl (r.getD .sep)) (.goto fun _ => .drain none)
  | some b => .goto fun _ => .drain (some b)

private def finish : Option Bool → Stmt
  | none => .halt
  | some b => .push .output (fun _ => .inr b) .halt

def machine : FinTM2 where
  K := Stack
  k₀ := .input
  k₁ := .output
  Γ := Alpha
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)
  Λ := Phase
  main := .scan start
  σ := Option Simbolo
  initialState := none
  m
    | .scan s =>
      .pop .input (fun _ x => x) (.branch Option.isSome
        (.push .archive (fun r => r.getD .sep) (.goto fun r => .scan (advance s (r.getD .sep))))
        (.goto fun _ => .drain ((verdict s).map AttractorPeakTape.digitBit)))
    | .drain d =>
      .pop .archive (fun _ x => x) (.branch Option.isSome (drainCell d) (finish d))

/-- A bit and a restored input remain distinguishable at every output cell. -/
def payload (d : Option Bool) (w : List Simbolo) : List Out :=
  match d with
  | some b => [.inr b]
  | none => w.map Sum.inl

def handoff (p : FormulaCrua) : List Out :=
  payload ((ProjectedDigitBounds.sample p).map AttractorPeakTape.digitBit) (codificaSoFormula p)

private def tapes (w a : List Simbolo) (o : List Out) : (k : Stack) → List (Alpha k)
  | .input => w
  | .archive => a
  | .output => o

private def cfg (q : Option Phase) (v : Option Simbolo) (w a : List Simbolo) (o : List Out) :
    machine.Cfg := ⟨q,v,tapes w a o⟩

private theorem scanCell (s : Scan) (v : Option Simbolo) (x : Simbolo) (w a : List Simbolo) :
    machine.step (cfg (some (.scan s)) v (x :: w) a []) =
      some (cfg (some (.scan (advance s x))) (some x) w (x :: a) []) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl,rfl,funext ?_⟩
  intro k; cases k <;> rfl

private theorem scanEnd (s : Scan) (v : Option Simbolo) (a : List Simbolo) :
    machine.step (cfg (some (.scan s)) v [] a []) =
      some (cfg (some (.drain ((verdict s).map AttractorPeakTape.digitBit))) none [] a []) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl,rfl,funext ?_⟩
  intro k; cases k <;> rfl

private def emit (d : Option Bool) (x : Simbolo) (o : List Out) : List Out :=
  match d with
  | none => .inl x :: o
  | some _ => o

private theorem drainOne (d : Option Bool) (v : Option Simbolo) (x : Simbolo)
    (a : List Simbolo) (o : List Out) :
    machine.step (cfg (some (.drain d)) v [] (x :: a) o) =
      some (cfg (some (.drain d)) (some x) [] a (emit d x o)) := by
  cases d <;> apply congrArg some <;> apply (TM2.Cfg.mk.injEq ..).mpr <;>
    refine ⟨rfl,rfl,funext ?_⟩ <;> intro k <;> cases k <;> rfl

private theorem drainEnd (d : Option Bool) (v : Option Simbolo) (o : List Out) :
    machine.step (cfg (some (.drain d)) v [] [] o) =
      some (cfg none none [] [] (payload d [] ++ o)) := by
  cases d <;> apply congrArg some <;> apply (TM2.Cfg.mk.injEq ..).mpr <;>
    refine ⟨rfl,rfl,funext ?_⟩ <;> intro k <;> cases k <;> rfl

private def tick (q : Option machine.Cfg) := q.bind machine.step

private theorem scanRun (s : Scan) (v : Option Simbolo) (w a : List Simbolo) :
    tick^[w.length+1] (some (cfg (some (.scan s)) v w a [])) =
      some (cfg (some (.drain ((verdict (w.foldl advance s)).map AttractorPeakTape.digitBit)))
        none [] (w.reverse ++ a) []) := by
  induction w generalizing s v a with
  | nil => exact scanEnd s v a
  | cons x xs ih =>
    rw [List.length_cons,Function.iterate_succ_apply]
    have first : tick (some (cfg (some (.scan s)) v (x::xs) a [])) = _ := scanCell s v x xs a
    rw [first,ih]
    simp [List.reverse_cons, List.append_assoc]

private theorem drainRun (d : Option Bool) (v : Option Simbolo) (a : List Simbolo) (o : List Out) :
    tick^[a.length+1] (some (cfg (some (.drain d)) v [] a o)) =
      some (cfg none none [] [] (payload d a.reverse ++ o)) := by
  induction a generalizing v o with
  | nil => exact drainEnd d v o
  | cons x xs ih =>
    rw [List.length_cons,Function.iterate_succ_apply]
    have first : tick (some (cfg (some (.drain d)) v [] (x :: xs) o)) = _ :=
      drainOne d v x xs o
    rw [first,ih]
    cases d <;> simp [payload,emit,List.reverse_cons,List.append_assoc]

/-- The final configuration is clean in both branches. Each pass costs exactly L+1 steps. -/
def outputs (p : FormulaCrua) :
    TM2OutputsInTime machine (codificaSoFormula p) (some (handoff p))
      (2*(codificaSoFormula p).length+2) := by
  let w := codificaSoFormula p
  let d := (ProjectedDigitBounds.sample p).map AttractorPeakTape.digitBit
  have init : initList machine w = cfg (some (.scan start)) none w [] [] := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  have halt : haltList machine (handoff p) = cfg none none [] [] (handoff p) := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  refine ⟨⟨2*w.length+2,?_⟩,le_rfl⟩
  change tick^[2*w.length+2] (some (initList machine w)) = some (haltList machine (handoff p))
  rw [init,halt,show 2*w.length+2=(w.length+1)+(w.length+1) by omega,
    Function.iterate_add_apply,scanRun,List.append_nil]
  have h : verdict (w.foldl advance start) = ProjectedDigitBounds.sample p :=
    ProjectedDigitScan.scan_spec p
  rw [h]
  have back := drainRun d none w.reverse []
  simpa only [w,d,handoff,List.length_reverse,List.reverse_reverse,List.append_nil] using back

noncomputable def poly :
    TM2ComputableInPolyTime codificaSoFormula id handoff where
  tm := machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2*Polynomial.X+2
  outputsFun := by
    intro p
    change TM2OutputsInTime machine ((codificaSoFormula p).map id) (some ((handoff p).map id)) _
    simp
    exact outputs p

theorem restores (p : FormulaCrua) (h : ProjectedDigitBounds.sample p = none) :
    handoff p = (codificaSoFormula p).map Sum.inl := by simp [handoff,h,payload]

theorem reports (p : FormulaCrua) (d : Fin 5) (h : ProjectedDigitBounds.sample p = some d) :
    handoff p = [Sum.inr (AttractorPeakTape.digitBit d)] := by simp [handoff,h,payload]

theorem first_echo (p : FormulaCrua) (j : ℕ) :
    FirstReadEcho.echo machine (codificaSoFormula p) j =
      if j = 2*(codificaSoFormula p).length+2 then some (handoff p) else none :=
  FirstReadEcho.echo_at_only machine (outputs p).toEvalsTo j

end GoalPNP.ProjectedDigitHandoff

#print axioms GoalPNP.ProjectedDigitHandoff.outputs
#print axioms GoalPNP.ProjectedDigitHandoff.poly
#print axioms GoalPNP.ProjectedDigitHandoff.restores
#print axioms GoalPNP.ProjectedDigitHandoff.reports
#print axioms GoalPNP.ProjectedDigitHandoff.first_echo
