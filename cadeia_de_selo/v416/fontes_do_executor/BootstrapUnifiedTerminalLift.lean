import BootstrapUnifiedMachine
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace TGLExt.BootstrapTM2Realization
open Turing
theorem liftTerminalStmt_stepAux
    (q : Turing.TM2.Stmt maquinaTerminal.Γ FaseTerminal ControleTerminal)
    (v : ControleTerminal) (S : ∀ k, List (maquinaTerminal.Γ k)) (extraAux : List CelulaB) :
    Turing.TM2.stepAux (liftTerminalStmt q)
        (⟨controleSaveRetorno, v⟩ : ControleUnified) (embedTerminalStacks S extraAux) =
      embedTerminalCfg (Turing.TM2.stepAux q v S) extraAux := by
  dsimp only [maquinaTerminal, maquinaUnified] at *
  induction q generalizing v S with
  | push k f q ih =>
      cases k with
      | entrada =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .entrada (f v :: S .entrada)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | saida =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .saida (f v :: S .saida)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | espectro =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .espectro (f v :: S .espectro)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | ponto =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .ponto (f v :: S .ponto)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | espectrosSalvos =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .espectrosSalvos (f v :: S .espectrosSalvos)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | pontosSalvos =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .pontosSalvos (f v :: S .pontosSalvos)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | livro =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .livro (f v :: S .livro)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | sinal =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih v (Function.update S .sinal (f v :: S .sinal)) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
  | peek k f q ih =>
      cases k with
      | entrada =>
          simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalStacks, embedTerminalCfg, maquinaTerminal, maquinaUnified] using ih (f v (S .entrada).head?) S
      | saida =>
          simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalStacks, embedTerminalCfg, maquinaTerminal, maquinaUnified] using ih (f v (S .saida).head?) S
      | espectro =>
          simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalStacks, embedTerminalCfg, maquinaTerminal, maquinaUnified] using ih (f v (S .espectro).head?) S
      | ponto =>
          simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalStacks, embedTerminalCfg, maquinaTerminal, maquinaUnified] using ih (f v (S .ponto).head?) S
      | espectrosSalvos =>
          simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalStacks, embedTerminalCfg, maquinaTerminal, maquinaUnified] using ih (f v (S .espectrosSalvos).head?) S
      | pontosSalvos =>
          simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalStacks, embedTerminalCfg, maquinaTerminal, maquinaUnified] using ih (f v (S .pontosSalvos).head?) S
      | livro =>
          simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalStacks, embedTerminalCfg, maquinaTerminal, maquinaUnified] using ih (f v (S .livro).head?) S
      | sinal =>
          simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalStacks, embedTerminalCfg, maquinaTerminal, maquinaUnified] using ih (f v (S .sinal).head?) S
  | pop k f q ih =>
      cases k with
      | entrada =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih (f v (S .entrada).head?) (Function.update S .entrada (S .entrada).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | saida =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih (f v (S .saida).head?) (Function.update S .saida (S .saida).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | espectro =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih (f v (S .espectro).head?) (Function.update S .espectro (S .espectro).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | ponto =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih (f v (S .ponto).head?) (Function.update S .ponto (S .ponto).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | espectrosSalvos =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih (f v (S .espectrosSalvos).head?) (Function.update S .espectrosSalvos (S .espectrosSalvos).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | pontosSalvos =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih (f v (S .pontosSalvos).head?) (Function.update S .pontosSalvos (S .pontosSalvos).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | livro =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih (f v (S .livro).head?) (Function.update S .livro (S .livro).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
      | sinal =>
          simp only [liftTerminalStmt, Turing.TM2.stepAux]
          convert ih (f v (S .sinal).head?) (Function.update S .sinal (S .sinal).tail) using 1 <;>
            first | rfl | (congr 1; funext j; cases j <;> simp [embedTerminalStacks, Function.update] <;> rfl)
  | load f q ih =>
      simpa [liftTerminalStmt, Turing.TM2.stepAux, embedTerminalCfg] using ih (f v) S
  | branch f q₁ q₂ ih₁ ih₂ =>
      simp only [liftTerminalStmt, Turing.TM2.stepAux]
      cases h : f v <;> simp [h, ih₁, ih₂]
  | goto f => rfl
  | halt => rfl
end TGLExt.BootstrapTM2Realization
#print axioms TGLExt.BootstrapTM2Realization.liftTerminalStmt_stepAux
