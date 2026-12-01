import TGLExt.BootstrapUnifiedMachine

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

namespace TGLExt.BootstrapTM2Realization

open Turing

theorem liftSaveStmt_stepAux
    (q : Turing.TM2.Stmt maquinaSave.Γ FaseSave ControleSave)
    (v : ControleSave) (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    Turing.TM2.stepAux (liftSaveStmt q)
        (⟨v, controleTerminalInicial⟩ : ControleUnified) (embedSaveStacks S sinal) =
      embedSaveCfg (Turing.TM2.stepAux q v S) sinal := by
  simp only [maquinaSave] at q S
  induction q generalizing v S with
  | push k f q ih =>
      cases k <;>
        simp only [liftSaveStmt, Turing.TM2.stepAux] <;>
        rw [show Function.update (embedSaveStacks S sinal) _
              (f v :: embedSaveStacks S sinal _) =
            embedSaveStacks (Function.update S _ (f v :: S _)) sinal by
          funext j
          cases j <;> simp [embedSaveStacks, Function.update]] <;>
        exact ih v (Function.update S _ (f v :: S _))
  | peek k f q ih =>
      cases k <;>
        simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg] using
          ih (f v (S _).head?) S
  | pop k f q ih =>
      cases k <;>
        simp only [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks] <;>
        rw [show Function.update (embedSaveStacks S sinal) _ (S _).tail =
            embedSaveStacks (Function.update S _ (S _).tail) sinal by
          funext j
          cases j <;> simp [embedSaveStacks, Function.update]] <;>
        exact ih (f v (S _).head?) (Function.update S _ (S _).tail)
  | load f q ih =>
      simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveCfg] using ih (f v) S
  | branch f q₁ q₂ ih₁ ih₂ =>
      simp only [liftSaveStmt, Turing.TM2.stepAux]
      cases h : f v <;> simp [h, ih₁, ih₂]
  | goto f =>
      rfl
  | halt =>
      rfl

end TGLExt.BootstrapTM2Realization
