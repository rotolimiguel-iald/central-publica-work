import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

namespace Ordem011.PairRewrite

open Turing Turing.TM2.Stmt
open TGLExt.APonteAoTM2

variable (first : Simbolo → Simbolo) (extra : Simbolo → Option Simbolo)

def image (s : Simbolo) : List Simbolo := first s :: (extra s).toList

def rewriteWord (word : List Simbolo) : List Simbolo := word.flatMap (image first extra)

private abbrev Statement := TM2.Stmt (fun (_ : Bool) => Simbolo) Bool (Option Simbolo)

private def next (restore : Bool) : Statement :=
  load (fun _ => none) (goto fun _ => restore)

private def emitFirst : Statement :=
  push false (fun s => first (s.getD .sep)) (next true)

/-- Drain the input into the auxiliary stack, then emit images in reverse input order. -/
def machine : FinTM2 where
  K := Bool
  k₀ := false
  k₁ := false
  Γ := fun _ => Simbolo
  Λ := Bool
  main := false
  σ := Option Simbolo
  initialState := none
  m
    | false => pop false (fun _ s => s)
        (branch Option.isSome
          (push true (fun s => s.getD .sep) (next false))
          (goto fun _ => true))
    | true => pop true (fun _ s => s)
        (branch Option.isSome
          (branch (fun s => (extra (s.getD .sep)).isSome)
            (push false (fun s => (extra (s.getD .sep)).getD .sep) (emitFirst first))
            (emitFirst first))
          halt)

private abbrev Config := TM2.Cfg (fun (_ : Bool) => Simbolo) Bool (Option Simbolo)

private def cfg (label : Option Bool) (word scratch : List Simbolo) : Config :=
  ⟨label, none, fun k => cond k scratch word⟩

private theorem drain_cell (x : Simbolo) (w a : List Simbolo) :
    (machine first extra).step (cfg (some false) (x :: w) a) =
      some (cfg (some false) w (x :: a)) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem drain_empty (a : List Simbolo) :
    (machine first extra).step (cfg (some false) [] a) = some (cfg (some true) [] a) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem restore_cell (x : Simbolo) (w a : List Simbolo) :
    (machine first extra).step (cfg (some true) w (x :: a)) =
      some (cfg (some true) (image first extra x ++ w) a) := by
  cases h : extra x <;>
    simp [FinTM2.step, TM2.step, TM2.stepAux, machine, image, emitFirst, next, cfg, h] <;>
    congr <;> funext k <;> cases k <;> rfl

private theorem restore_empty (w : List Simbolo) :
    (machine first extra).step (cfg (some true) w []) = some (cfg none w []) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, cfg]
  congr
  funext k
  cases k <;> rfl

private def tick (q : Option Config) := q.bind (machine first extra).step

private theorem tick_some (c : Config) : tick first extra (some c) = (machine first extra).step c :=
  rfl

private theorem drain_run (w a : List Simbolo) :
    (tick first extra)^[w.length + 1] (some (cfg (some false) w a)) =
      some (cfg (some true) [] (w.reverse ++ a)) := by
  induction w generalizing a with
  | nil =>
    simp [tick]
    exact drain_empty first extra a
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, drain_cell, ih]
    simp [List.reverse_cons, List.append_assoc]

private theorem restore_run (a w : List Simbolo) :
    (tick first extra)^[a.length + 1] (some (cfg (some true) w a)) =
      some (cfg none (rewriteWord first extra a.reverse ++ w) []) := by
  induction a generalizing w with
  | nil =>
    simp [tick, rewriteWord]
    exact restore_empty first extra w
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, restore_cell, ih]
    simp [List.reverse_cons, rewriteWord, List.flatMap_append, List.append_assoc]

private theorem init_cfg (w : List Simbolo) :
    initList (machine first extra) w = cfg (some false) w [] := by
  unfold initList cfg
  congr
  funext k
  cases k <;> rfl

private theorem halt_cfg (w : List Simbolo) :
    haltList (machine first extra) w = cfg none w [] := by
  unfold haltList cfg
  congr
  funext k
  cases k <;> rfl

/-- Each original letter costs one outer step in each phase, even when its image has two letters. -/
def outputs (w : List Simbolo) : TM2OutputsInTime (machine first extra) w
    (some (rewriteWord first extra w)) (2 * w.length + 2) := by
  refine ⟨⟨2 * w.length + 2, ?_⟩, le_rfl⟩
  change (tick first extra)^[2 * w.length + 2] (some (initList (machine first extra) w)) =
    some (haltList (machine first extra) (rewriteWord first extra w))
  rw [init_cfg, halt_cfg, show 2 * w.length + 2 = (w.length + 1) + (w.length + 1) by omega,
    Function.iterate_add_apply, drain_run, List.append_nil]
  have restored := restore_run first extra w.reverse []
  rw [List.length_reverse, List.reverse_reverse, List.append_nil] at restored
  exact restored

noncomputable def conversion : TM2ComputableInPolyTime id id (rewriteWord first extra) where
  tm := machine first extra
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2 * Polynomial.X + 2
  outputsFun := by
    intro w
    change TM2OutputsInTime (machine first extra) (w.map id)
      (some ((rewriteWord first extra w).map id)) _
    simp
    exact outputs first extra w

#print axioms Ordem011.PairRewrite.conversion

end Ordem011.PairRewrite
