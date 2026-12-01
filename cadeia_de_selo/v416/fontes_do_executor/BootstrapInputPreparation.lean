import BootstrapReturnBridge
import TGLExt.PonteCookLevin
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
Actual initial input scan. The encoding has a trailing separator which is not
one of nomesDaFita: it must not produce an extra point bit. Every symbol is
copied and restored; only non-separators produce zero cells. The endpoint is
the pre-closure workspace, not initialConfig after fechoDoCampo or a SAT answer.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.AVerificadoraTM2
open TGLExt.AMaquinaVerifica
open Turing Turing.TM2.Stmt

inductive InputStack where
  | input | output | scratch | point
  deriving DecidableEq, Fintype

inductive InputPhase where
  | scan | restore | ready
  deriving DecidableEq, Fintype

def inputPreparation : Turing.FinTM2 where
  K := InputStack
  k₀ := InputStack.input
  k₁ := InputStack.output
  Γ := fun k => match k with
    | InputStack.output => Bool
    | InputStack.point => CelulaB
    | _ => Simbolo
  Λ := InputPhase
  main := InputPhase.scan
  σ := Option Simbolo
  initialState := none
  m := fun phase => match phase with
    | InputPhase.scan =>
      pop InputStack.input (fun _ s => s)
        (branch Option.isSome
          (push InputStack.scratch (fun s => s.getD Simbolo.sep)
            (branch (fun s => decide (s = some Simbolo.sep))
              (goto fun _ => InputPhase.scan)
              (push InputStack.point (fun _ => CelulaB.dado Simbolo.zero)
                (goto fun _ => InputPhase.scan))))
          (goto fun _ => InputPhase.restore))
    | InputPhase.restore =>
      pop InputStack.scratch (fun _ s => s)
        (branch Option.isSome
          (push InputStack.input (fun s => s.getD Simbolo.sep)
            (goto fun _ => InputPhase.restore))
          (goto fun _ => InputPhase.ready))
    | InputPhase.ready => halt

def inputStacks (input scratch : List Simbolo) (output : List Bool)
    (point : List CelulaB) : ∀ k : InputStack, List (inputPreparation.Γ k)
  | .input => input
  | .output => output
  | .scratch => scratch
  | .point => point

def inputConfig (phase : Option InputPhase) (state : Option Simbolo)
    (input scratch : List Simbolo) (output : List Bool) (point : List CelulaB) :
    inputPreparation.Cfg := ⟨phase, state, inputStacks input scratch output point⟩

def dataSymbols (xs : List Simbolo) : ℕ :=
  xs.countP fun s => decide (s ≠ Simbolo.sep)

def zeroCells (n : ℕ) : List CelulaB :=
  List.replicate n (CelulaB.dado Simbolo.zero)

theorem dataSymbols_append (xs ys : List Simbolo) :
    dataSymbols (xs ++ ys) = dataSymbols xs + dataSymbols ys := by
  simp [dataSymbols]

theorem input_scan_cons (v : Option Simbolo) (s : Simbolo)
    (xs scratch : List Simbolo) (output : List Bool) (point : List CelulaB) :
    inputPreparation.step (inputConfig (some .scan) v (s :: xs) scratch output point) =
      some (inputConfig (some .scan) (some s) xs (s :: scratch) output
        (if s = Simbolo.sep then point else CelulaB.dado Simbolo.zero :: point)) := by
  by_cases hs : s = Simbolo.sep
  · subst s
    simp [Turing.FinTM2.step, Turing.TM2.step, inputPreparation, Turing.TM2.stepAux,
      inputConfig, inputStacks]
    congr
    funext k
    cases k <;> rfl
  · simp [Turing.FinTM2.step, Turing.TM2.step, inputPreparation, Turing.TM2.stepAux,
      inputConfig, inputStacks, hs]
    congr
    funext k
    cases k <;> rfl

theorem input_scan_nil (v : Option Simbolo) (scratch : List Simbolo)
    (output : List Bool) (point : List CelulaB) :
    inputPreparation.step (inputConfig (some .scan) v [] scratch output point) =
      some (inputConfig (some .restore) none [] scratch output point) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, inputPreparation, Turing.TM2.stepAux,
    inputConfig, inputStacks]
  congr
  funext k
  cases k <;> rfl

theorem input_restore_cons (v : Option Simbolo) (s : Simbolo)
    (xs input : List Simbolo) (output : List Bool) (point : List CelulaB) :
    inputPreparation.step (inputConfig (some .restore) v input (s :: xs) output point) =
      some (inputConfig (some .restore) (some s) (s :: input) xs output point) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, inputPreparation, Turing.TM2.stepAux,
    inputConfig, inputStacks]
  congr
  funext k
  cases k <;> rfl

theorem input_restore_nil (v : Option Simbolo) (input : List Simbolo)
    (output : List Bool) (point : List CelulaB) :
    inputPreparation.step (inputConfig (some .restore) v input [] output point) =
      some (inputConfig (some .ready) none input [] output point) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, inputPreparation, Turing.TM2.stepAux,
    inputConfig, inputStacks]
  congr
  funext k
  cases k <;> rfl

theorem input_scan_run (v : Option Simbolo) (scratch : List Simbolo)
    (output : List Bool) (point : List CelulaB) (xs : List Simbolo) :
    correr inputPreparation (inputConfig (some .scan) v xs scratch output point)
      (xs.length + 1) =
      some (inputConfig (some .restore) none [] (xs.reverse ++ scratch) output
        (zeroCells (dataSymbols xs) ++ point)) := by
  induction xs generalizing v scratch point with
  | nil =>
    rw [show ([] : List Simbolo).length + 1 = 1 from rfl]
    rw [correr, input_scan_nil]
    rfl
  | cons s xs ih =>
    change correr inputPreparation _ (xs.length + 1 + 1) = _
    rw [correr, input_scan_cons]
    dsimp only
    rw [ih]
    by_cases hs : s = Simbolo.sep
    · simp [List.reverse_cons, List.append_assoc, dataSymbols,
        zeroCells, hs]
    · simp [List.reverse_cons, List.append_assoc, dataSymbols,
        zeroCells, hs, List.replicate_succ']

theorem input_restore_run (v : Option Simbolo) (input : List Simbolo)
    (output : List Bool) (point : List CelulaB) (xs : List Simbolo) :
    correr inputPreparation (inputConfig (some .restore) v input xs output point)
      (xs.length + 1) =
      some (inputConfig (some .ready) none (xs.reverse ++ input) [] output point) := by
  induction xs generalizing v input with
  | nil =>
    rw [show ([] : List Simbolo).length + 1 = 1 from rfl]
    rw [correr, input_restore_nil]
    rfl
  | cons s xs ih =>
    change correr inputPreparation _ (xs.length + 1 + 1) = _
    rw [correr, input_restore_cons]
    dsimp only
    simpa [List.reverse_cons, List.append_assoc] using ih (some s) (s :: input)

theorem input_preparation_run (xs : List Simbolo) :
    correr inputPreparation (inputConfig (some .scan) none xs [] [] [])
      (2 * xs.length + 2) =
      some (inputConfig (some .ready) none xs [] [] (zeroCells (dataSymbols xs))) := by
  rw [show 2 * xs.length + 2 = (xs.length + 1) + (xs.length + 1) by omega]
  rw [correr_add, input_scan_run]
  simp only [List.append_nil, Option.bind_some]
  simpa using input_restore_run none [] [] (zeroCells (dataSymbols xs)) xs.reverse

theorem input_config_eq_init (xs : List Simbolo) :
    inputConfig (some .scan) none xs [] [] [] = Turing.initList inputPreparation xs := by
  simp [inputConfig, Turing.initList, inputPreparation]
  congr
  funext k
  cases k <;> rfl

theorem dataSymbols_literal (p : ℕ × Bool) :
    dataSymbols (codificaLiteral p) = (codificaLiteral p).length := by
  cases p with
  | mk i b => cases b <;> simp [dataSymbols, codificaLiteral, List.countP_replicate]

theorem dataSymbols_clause (C : List (ℕ × Bool)) :
    dataSymbols (codificaClausula C) = (codificaClausula C).length := by
  induction C with
  | nil => simp [dataSymbols, codificaClausula]
  | cons p C ih =>
    have he : codificaClausula (p :: C) = codificaLiteral p ++ codificaClausula C := by
      simp [codificaClausula, List.append_assoc]
    rw [he, List.length_append]
    rw [dataSymbols_append]
    rw [dataSymbols_literal, ih]

theorem dataSymbols_formula (φ : FormulaCrua) :
    dataSymbols (codificaFormula φ) = nomesDaFita φ := by
  induction φ with
  | nil => simp [dataSymbols, codificaFormula, nomesDaFita]
  | cons C φ ih =>
    have he : codificaFormula (C :: φ) = codificaClausula C ++ codificaFormula φ := by
      simp [codificaFormula, List.append_assoc]
    unfold nomesDaFita at *
    rw [he, List.length_append]
    rw [dataSymbols_append]
    rw [dataSymbols_clause, ih]

theorem dataSymbols_formula_input (φ : FormulaCrua) :
    dataSymbols (codificaSoFormula φ) = nomesDaFita φ := by
  simpa [codificaSoFormula, codificaEntrada, codificaBits, dataSymbols]
    using dataSymbols_formula φ

theorem formula_input_length (φ : FormulaCrua) :
    (codificaSoFormula φ).length = nomesDaFita φ + 1 := by
  simp [codificaSoFormula, codificaEntrada, codificaBits, nomesDaFita]

/-- Literal initList, unchanged formula, exactly N zero cells, counted scan and
    restoration. Closure and the bootstrap loop remain to be implemented. -/
theorem prepare_formula_from_init (φ : FormulaCrua) :
    correr inputPreparation (Turing.initList inputPreparation (codificaSoFormula φ))
      (2 * (codificaSoFormula φ).length + 2) =
      some (inputConfig (some .ready) none (codificaSoFormula φ) [] []
        (zeroCells (nomesDaFita φ))) := by
  rw [← input_config_eq_init, input_preparation_run, dataSymbols_formula_input]

theorem zeroCells_encodePoint (n : ℕ) :
    zeroCells n = celulas (encodePoint (fun _ : Fin n => false)) := by
  simp [zeroCells, celulas, encodePoint, codificaBits, List.ofFn_const]

theorem input_control_finite :
    Fintype.card InputStack = 4 ∧ Fintype.card InputPhase = 3 ∧
      Fintype.card (Option Simbolo) = 9 := by decide

#print axioms zeroCells_encodePoint
#print axioms input_control_finite
#print axioms inputPreparation
#print axioms input_preparation_run
#print axioms input_config_eq_init
#print axioms dataSymbols_formula_input
#print axioms formula_input_length
#print axioms prepare_formula_from_init

end TGLExt.BootstrapTM2Realization
