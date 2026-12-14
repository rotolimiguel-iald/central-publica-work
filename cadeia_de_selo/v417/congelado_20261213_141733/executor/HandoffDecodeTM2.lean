import ProjectedDigitHandoff

set_option autoImplicit false
namespace GoalPNP.HandoffDecodeTM2

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

abbrev Tagged := ProjectedDigitHandoff.Out

def emitted : Tagged → List Simbolo
  | .inl s => [s]
  | .inr true => codificaSoFormula []
  | .inr false => codificaSoFormula [[]]

def decodeWord (w : List Tagged) : List Simbolo := w.flatMap emitted

theorem decode_raw (w : List Simbolo) : decodeWord (w.map Sum.inl) = w := by
  induction w with
  | nil => rfl
  | cons x xs ih => simpa [decodeWord,emitted] using ih

theorem decode_handoff (p : FormulaCrua) :
    decodeWord (ProjectedDigitHandoff.handoff p) = codificaSoFormula
      (match ProjectedDigitBounds.sample p with
       | none => p
       | some d => if AttractorPeakTape.digitBit d then [] else [[]]) := by
  cases h : ProjectedDigitBounds.sample p with
  | none => exact (congrArg decodeWord (ProjectedDigitHandoff.restores p h)).trans (decode_raw _)
  | some d =>
    rw [ProjectedDigitHandoff.reports p d h]
    change decodeWord [Sum.inr (AttractorPeakTape.digitBit d)] =
      codificaSoFormula (if AttractorPeakTape.digitBit d then [] else [[]])
    cases AttractorPeakTape.digitBit d <;> rfl

inductive Stack where
  | input | archive | output
  deriving DecidableEq, Fintype

def Alpha : Stack → Type
  | .input | .archive => Tagged
  | .output => Simbolo

private def rawSymbol : Option Tagged → Simbolo
  | some (.inl s) => s
  | _ => .sep

abbrev Stmt := TM2.Stmt Alpha Bool (Option Tagged)

/-- Fixed-length outputs fit in one finite TM2 statement. Push the suffix first. -/
private def emitCell : Stmt :=
  let again : Stmt := .goto fun _ => true
  .branch (fun r => (r.getD (.inr false)).isLeft)
    (.push .output rawSymbol again)
    (.push .output (fun _ => .sep) (.push .output (fun _ => .fimF)
      (.branch (fun r => (r.getD (.inr false)).getRight?.getD false)
        again (.push .output (fun _ => .fimC) again))))

def machine : FinTM2 where
  K := Stack
  k₀ := .input
  k₁ := .output
  Γ := Alpha
  Γk₀Fin := inferInstanceAs (Fintype Tagged)
  Λ := Bool
  main := false
  σ := Option Tagged
  initialState := none
  m
    | false =>
      .pop .input (fun _ x => x) (.branch Option.isSome
        (.push .archive (fun r => r.getD (.inr false)) (.goto fun _ => false))
        (.goto fun _ => true))
    | true => .pop .archive (fun _ x => x) (.branch Option.isSome emitCell .halt)

private def tapes (w a : List Tagged) (o : List Simbolo) : (k : Stack) → List (Alpha k)
  | .input => w
  | .archive => a
  | .output => o

private def cfg (q : Option Bool) (v : Option Tagged) (w a : List Tagged) (o : List Simbolo) :
    machine.Cfg := ⟨q,v,tapes w a o⟩

private def tick (q : Option machine.Cfg) := q.bind machine.step

private theorem drainRun (v : Option Tagged) (w a : List Tagged) :
    tick^[w.length+1] (some (cfg (some false) v w a [])) =
      some (cfg (some true) none [] (w.reverse ++ a) []) := by
  induction w generalizing v a with
  | nil =>
    apply congrArg some
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  | cons x xs ih =>
    have first : tick (some (cfg (some false) v (x::xs) a [])) =
        some (cfg (some false) (some x) xs (x::a) []) := by
      apply congrArg some
      apply (TM2.Cfg.mk.injEq ..).mpr
      refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
    rw [List.length_cons,Function.iterate_succ_apply,first,ih]
    simp [List.reverse_cons,List.append_assoc]

private theorem emitOne (v : Option Tagged) (x : Tagged) (a : List Tagged) (o : List Simbolo) :
    tick (some (cfg (some true) v [] (x::a) o)) =
      some (cfg (some true) (some x) [] a (emitted x ++ o)) := by
  cases x with
  | inl s =>
    apply congrArg some
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  | inr b =>
    cases b <;> apply congrArg some <;> apply (TM2.Cfg.mk.injEq ..).mpr <;>
      refine ⟨rfl,rfl,funext ?_⟩ <;> intro k <;> cases k <;> rfl

private theorem emitRun (v : Option Tagged) (a : List Tagged) (o : List Simbolo) :
    tick^[a.length+1] (some (cfg (some true) v [] a o)) =
      some (cfg none none [] [] (decodeWord a.reverse ++ o)) := by
  induction a generalizing v o with
  | nil =>
    apply congrArg some
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  | cons x xs ih =>
    rw [List.length_cons,Function.iterate_succ_apply,emitOne,ih]
    simp [decodeWord,List.reverse_cons,List.append_assoc]

def outputs (w : List Tagged) :
    TM2OutputsInTime machine w (some (decodeWord w)) (2*w.length+2) := by
  have init : initList machine w = cfg (some false) none w [] [] := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  have halt : haltList machine (decodeWord w) = cfg none none [] [] (decodeWord w) := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  refine ⟨⟨2*w.length+2,?_⟩,le_rfl⟩
  change tick^[2*w.length+2] (some (initList machine w)) = some (haltList machine (decodeWord w))
  rw [init,halt,show 2*w.length+2=(w.length+1)+(w.length+1) by omega,
    Function.iterate_add_apply,drainRun,List.append_nil]
  simpa only [List.length_reverse,List.reverse_reverse,List.append_nil] using emitRun none w.reverse []

noncomputable def decoder : TM2ComputableInPolyTime id id decodeWord where
  tm := machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2*Polynomial.X+2
  outputsFun := by
    intro w
    change TM2OutputsInTime machine (w.map id) (some ((decodeWord w).map id)) _
    simp
    exact outputs w

end GoalPNP.HandoffDecodeTM2

#print axioms GoalPNP.HandoffDecodeTM2.decoder
#print axioms GoalPNP.HandoffDecodeTM2.decode_handoff
