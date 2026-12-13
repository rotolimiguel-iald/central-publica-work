import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

namespace Ordem011.AppendSeparator

open Turing Turing.TM2.Stmt
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- The input and output share the main stack. Each phase transfers one cell per step. -/
def machine : FinTM2 where
  K := Bool
  k₀ := false
  k₁ := false
  Γ := fun _ => Simbolo
  Λ := Bool
  main := false
  σ := Option Simbolo
  initialState := none
  m := fun restore =>
    pop restore (fun _ x => x)
      (branch Option.isSome
        (push (!restore) (fun x => x.getD Simbolo.sep)
          (load (fun _ => none) (goto fun _ => restore)))
        (if restore then halt else
          push false (fun _ => Simbolo.sep) (goto fun _ => true)))

private def cfg (label : Option Bool) (word scratch : List Simbolo) : machine.Cfg :=
  ⟨label, none, fun (k : Bool) => cond k scratch word⟩

private theorem drain_cell (x : Simbolo) (w a : List Simbolo) :
    machine.step (cfg (some false) (x :: w) a) = some (cfg (some false) w (x :: a)) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem drain_empty (a : List Simbolo) :
    machine.step (cfg (some false) [] a) = some (cfg (some true) [.sep] a) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem restore_cell (x : Simbolo) (w a : List Simbolo) :
    machine.step (cfg (some true) w (x :: a)) = some (cfg (some true) (x :: w) a) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem restore_empty (w : List Simbolo) :
    machine.step (cfg (some true) w []) = some (cfg none w []) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, cfg]
  congr
  funext k
  cases k <;> rfl

private def tick (q : Option machine.Cfg) := q.bind machine.step

private theorem tick_some (c : machine.Cfg) : tick (some c) = machine.step c := rfl

private theorem drain_run (w a : List Simbolo) :
    tick^[w.length + 1] (some (cfg (some false) w a)) =
      some (cfg (some true) [.sep] (w.reverse ++ a)) := by
  induction w generalizing a with
  | nil => simpa [tick] using drain_empty a
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply]
    rw [tick_some, drain_cell, ih]
    simp [List.reverse_cons, List.append_assoc]

private theorem restore_run (a w : List Simbolo) :
    tick^[a.length + 1] (some (cfg (some true) w a)) =
      some (cfg none (a.reverse ++ w) []) := by
  induction a generalizing w with
  | nil => simpa [tick] using restore_empty w
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply]
    rw [tick_some, restore_cell, ih]
    simp [List.reverse_cons, List.append_assoc]

private theorem init_cfg (w : List Simbolo) : initList machine w = cfg (some false) w [] := by
  unfold initList cfg
  congr
  funext k
  cases k <;> rfl

private theorem halt_cfg (w : List Simbolo) : haltList machine w = cfg none w [] := by
  unfold haltList cfg
  congr
  funext k
  cases k <;> rfl

/-- Clean halt with the separator on the bottom of the word and empty scratch. -/
def outputs (w : List Simbolo) :
    TM2OutputsInTime machine w (some (w ++ [.sep])) (2 * w.length + 2) := by
  refine ⟨⟨2 * w.length + 2, ?_⟩, le_rfl⟩
  change tick^[2 * w.length + 2] (some (initList machine w)) =
    some (haltList machine (w ++ [.sep]))
  rw [init_cfg, halt_cfg, show 2 * w.length + 2 = (w.length + 1) + (w.length + 1) by omega,
    Function.iterate_add_apply, drain_run, List.append_nil]
  have restored := restore_run w.reverse [.sep]
  rw [List.length_reverse, List.reverse_reverse] at restored
  exact restored

/-- Uniform encoding conversion for every raw formula, including the empty formula. -/
noncomputable def formulaConversion :
    TM2ComputableInPolyTime codificaFormula codificaSoFormula id where
  tm := machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2 * Polynomial.X + 2
  outputsFun := by
    intro f
    change TM2OutputsInTime machine ((codificaFormula f).map id)
      (some ((codificaSoFormula f).map id)) _
    simp [codificaSoFormula, codificaEntrada, codificaBits]
    exact outputs (codificaFormula f)

#print axioms Ordem011.AppendSeparator.formulaConversion

end Ordem011.AppendSeparator
