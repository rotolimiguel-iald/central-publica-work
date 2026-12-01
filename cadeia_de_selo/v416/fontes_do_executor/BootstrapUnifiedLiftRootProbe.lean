import BootstrapUnifiedMachine
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace TGLExt.BootstrapTM2Realization
open Turing
theorem liftSaveStmt_stepAux_root
    (q : Turing.TM2.Stmt maquinaSave.Γ FaseSave ControleSave)
    (v : ControleSave) (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    Turing.TM2.stepAux (liftSaveStmt q)
        (⟨v, controleTerminalInicial⟩ : ControleUnified) (embedSaveStacks S sinal) =
      embedSaveCfg (Turing.TM2.stepAux q v S) sinal := by
  dsimp only [maquinaSave, maquinaUnified] at *
  induction q generalizing v S with
  | push k f q ih =>
      cases k with
      | entrada =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .entrada (f v :: S .entrada)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | saida =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .saida (f v :: S .saida)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | espectro =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .espectro (f v :: S .espectro)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | ponto =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .ponto (f v :: S .ponto)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | espectrosSalvos =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .espectrosSalvos (f v :: S .espectrosSalvos)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | pontosSalvos =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .pontosSalvos (f v :: S .pontosSalvos)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | livro =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .livro (f v :: S .livro)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | auxiliar =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .auxiliar (f v :: S .auxiliar)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
  | peek k f q ih =>
      cases k with
      | entrada =>
          simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg, maquinaSave, maquinaUnified] using ih (f v (S .entrada).head?) S
      | saida =>
          simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg, maquinaSave, maquinaUnified] using ih (f v (S .saida).head?) S
      | espectro =>
          simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg, maquinaSave, maquinaUnified] using ih (f v (S .espectro).head?) S
      | ponto =>
          simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg, maquinaSave, maquinaUnified] using ih (f v (S .ponto).head?) S
      | espectrosSalvos =>
          simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg, maquinaSave, maquinaUnified] using ih (f v (S .espectrosSalvos).head?) S
      | pontosSalvos =>
          simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg, maquinaSave, maquinaUnified] using ih (f v (S .pontosSalvos).head?) S
      | livro =>
          simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg, maquinaSave, maquinaUnified] using ih (f v (S .livro).head?) S
      | auxiliar =>
          simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveStacks, embedSaveCfg, maquinaSave, maquinaUnified] using ih (f v (S .auxiliar).head?) S
  | pop k f q ih =>
      cases k with
      | entrada =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih (f v (S .entrada).head?) (Function.update S .entrada (S .entrada).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | saida =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih (f v (S .saida).head?) (Function.update S .saida (S .saida).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | espectro =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih (f v (S .espectro).head?) (Function.update S .espectro (S .espectro).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | ponto =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih (f v (S .ponto).head?) (Function.update S .ponto (S .ponto).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | espectrosSalvos =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih (f v (S .espectrosSalvos).head?) (Function.update S .espectrosSalvos (S .espectrosSalvos).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | pontosSalvos =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih (f v (S .pontosSalvos).head?) (Function.update S .pontosSalvos (S .pontosSalvos).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | livro =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih (f v (S .livro).head?) (Function.update S .livro (S .livro).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
      | auxiliar =>
          simp only [liftSaveStmt, Turing.TM2.stepAux]
          convert ih (f v (S .auxiliar).head?) (Function.update S .auxiliar (S .auxiliar).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedSaveStacks, Function.update] <;> rfl)
  | load f q ih =>
      simpa [liftSaveStmt, Turing.TM2.stepAux, embedSaveCfg] using ih (f v) S
  | branch f q₁ q₂ ih₁ ih₂ =>
      simp only [liftSaveStmt, Turing.TM2.stepAux]
      cases h : f v <;> simp [h, ih₁, ih₂]
  | goto f => rfl
  | halt => rfl
end TGLExt.BootstrapTM2Realization
#print axioms TGLExt.BootstrapTM2Realization.liftSaveStmt_stepAux_root
