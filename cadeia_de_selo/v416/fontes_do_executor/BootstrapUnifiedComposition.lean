import BootstrapUnifiedLiftRootProbe
import BootstrapUnifiedTerminalLift

/-!
Concrete composition theorem for the fixed nine-stack machine. It starts with
a Boolean signal already present, executes the proved save/restore block,
crosses the unique phase bridge, and reaches the exact `haltList` through the
proved terminal writer. It does not construct the signal or claim a complete
SAT machine or a total polynomial bound.
-/

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

namespace TGLExt.BootstrapTM2Realization

open Turing
open TGLExt.AVerificadoraTM2
open TGLExt.APonteAoTM2
open TGLExt.AMaquinaVerifica

theorem finTM2_step_eq_none_iff_label_none_unified
    (tm : Turing.FinTM2) (c : tm.Cfg) :
    tm.step c = none ↔ c.l = none := by
  rcases c with ⟨l, v, S⟩
  cases l <;> simp [Turing.FinTM2.step, Turing.TM2.step] <;> rfl

theorem correr_label_none_unified (tm : Turing.FinTM2) (c : tm.Cfg)
    (h : c.l = none) (n : ℕ) :
    correr tm c n = some c := by
  induction n with
  | zero => rfl
  | succ n ih =>
      rw [correr]
      rw [(finTM2_step_eq_none_iff_label_none_unified tm c).2 h]

theorem step_embedSave_nonreturn
    (c : maquinaSave.Cfg) (sinal : List Bool)
    (h : c.l ≠ some FaseSave.retorno) :
    maquinaUnified.step (embedSaveCfg c sinal) =
      (maquinaSave.step c).map (fun d => embedSaveCfg d sinal) := by
  rcases c with ⟨l, v, S⟩
  cases l with
  | none => rfl
  | some l =>
      cases l <;>
        dsimp only [Turing.FinTM2.step, Turing.TM2.step, maquinaUnified,
          embedSaveCfg, Option.map] at *
      all_goals first | exact (h rfl).elim |
        (rw [liftSaveStmt_stepAux_root]; rfl)

theorem save_step_from_retorno_label_none
    (c c' : maquinaSave.Cfg)
    (hc : c.l = some FaseSave.retorno)
    (hs : maquinaSave.step c = some c') :
    c'.l = none := by
  rcases c with ⟨l, v, S⟩
  cases l with
  | none => simp at hc
  | some l =>
      have hl : l = FaseSave.retorno := Option.some.inj hc
      subst l
      simp only [Turing.FinTM2.step, Turing.TM2.step, maquinaSave,
        Turing.TM2.stepAux] at hs
      have he := Option.some.inj hs
      cases he
      rfl

theorem correr_embedSave_to_retorno
    (c d : maquinaSave.Cfg) (sinal : List Bool) (n : ℕ)
    (hd : d.l = some FaseSave.retorno)
    (hrun : correr maquinaSave c n = some d) :
    correr maquinaUnified (embedSaveCfg c sinal) n =
      some (embedSaveCfg d sinal) := by
  induction n generalizing c with
  | zero =>
      simp only [correr] at hrun ⊢
      have hcd : c = d := Option.some.inj hrun
      subst d
      rfl
  | succ n ih =>
      rw [correr] at hrun ⊢
      cases hs : maquinaSave.step c with
      | none =>
          simp only [hs] at hrun
          have hcd : c = d := Option.some.inj hrun
          subst d
          have hc0 := (finTM2_step_eq_none_iff_label_none_unified maquinaSave c).1 hs
          rw [hc0] at hd
          contradiction
      | some c' =>
          simp only [hs] at hrun
          have hcnot : c.l ≠ some FaseSave.retorno := by
            intro hc
            have hc'0 : c'.l = none :=
              save_step_from_retorno_label_none c c' hc hs
            have hstay : correr maquinaSave c' n = some c' :=
              correr_label_none_unified maquinaSave c' hc'0 n
            rw [hstay] at hrun
            have hc'd : c' = d := Option.some.inj hrun
            subst d
            rw [hc'0] at hd
            contradiction
          rw [step_embedSave_nonreturn c sinal hcnot, hs]
          exact ih c' hrun

theorem step_embedTerminal
    (c : maquinaTerminal.Cfg) (auxiliar : List CelulaB) :
    maquinaUnified.step (embedTerminalCfg c auxiliar) =
      (maquinaTerminal.step c).map (fun d => embedTerminalCfg d auxiliar) := by
  rcases c with ⟨l, v, S⟩
  cases l with
  | none => rfl
  | some l =>
      cases l <;>
        dsimp only [Turing.FinTM2.step, Turing.TM2.step, maquinaUnified,
          embedTerminalCfg, Option.map] at *
      all_goals (rw [liftTerminalStmt_stepAux]; rfl)

theorem correr_embedTerminal
    (c : maquinaTerminal.Cfg) (auxiliar : List CelulaB) (n : ℕ) :
    correr maquinaUnified (embedTerminalCfg c auxiliar) n =
      (correr maquinaTerminal c n).map (fun d => embedTerminalCfg d auxiliar) := by
  induction n generalizing c with
  | zero => rfl
  | succ n ih =>
      rw [correr, correr]
      cases hs : maquinaTerminal.step c with
      | none =>
          rw [step_embedTerminal, hs]
          rfl
      | some c' =>
          rw [step_embedTerminal, hs]
          exact ih c'

theorem ponte_retorno_terminal
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (b : Bool) :
    maquinaUnified.step
      (embedSaveCfg
        (configSave (some FaseSave.retorno) controleSaveRetorno entrada saida
          espectro ponto espectrosSalvos pontosSalvos livro []) [b]) =
      some (embedTerminalCfg
        (configTerminal (some FaseTerminal.limpaSaida) controleTerminalInicial
          entrada saida espectro ponto espectrosSalvos pontosSalvos livro [b]) []) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaUnified,
    embedSaveCfg, embedTerminalCfg, configSave, configTerminal,
    controleSaveRetorno, Turing.TM2.stepAux]
  congr 2

theorem embedTerminal_haltList (b : Bool) :
    embedTerminalCfg (Turing.haltList maquinaTerminal (codificaSaida b)) [] =
      Turing.haltList maquinaUnified (codificaSaida b) := by
  simp [Turing.haltList, embedTerminalCfg, maquinaTerminal, maquinaUnified,
    controleSaveRetorno, controleUnifiedInicial, controleTerminalInicial]
  congr 2
  funext k
  cases k <;> simp [embedTerminalStacks]

def custoUnifiedComposition (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB) : ℕ :=
  custoSaveRestoreFrames espectro ponto + 1 +
    custoTerminal entrada saida (celulas espectro) (celulas ponto) tailE tailP livro

theorem custoUnifiedComposition_exato
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB) :
    custoUnifiedComposition entrada saida espectro ponto tailE tailP livro =
      (7 * espectro.length + 7 * ponto.length + 10) + 1 +
        (saida.length + entrada.length + espectro.length + ponto.length +
          tailE.length + tailP.length + livro.length + 9) := by
  unfold custoUnifiedComposition
  rw [custoSaveRestoreFrames_exato, custoTerminal_exato]
  simp only [celulas, List.length_map]

theorem unified_save_restore_terminal_halt
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo) (tailE tailP livro : List CelulaB)
    (b : Bool) :
    correr maquinaUnified
      (embedSaveCfg
        (configSave (some FaseSave.marcaEspectro) controleSaveRetorno entrada saida
          (celulas espectro) (celulas ponto) tailE tailP livro []) [b])
      (custoUnifiedComposition entrada saida espectro ponto tailE tailP livro) =
      some (Turing.haltList maquinaUnified (codificaSaida b)) := by
  have hsave :
      correr maquinaUnified
        (embedSaveCfg
          (configSave (some FaseSave.marcaEspectro) controleSaveRetorno entrada saida
            (celulas espectro) (celulas ponto) tailE tailP livro []) [b])
        (custoSaveRestoreFrames espectro ponto) =
        some (embedSaveCfg
          (configSave (some FaseSave.retorno) controleSaveRetorno entrada saida
            (celulas espectro) (celulas ponto) tailE tailP livro []) [b]) := by
    apply correr_embedSave_to_retorno
    · rfl
    · simpa [controleSaveRetorno] using
        (salvaRestauraFrames_fecha controleSaveRetorno entrada saida
          espectro ponto tailE tailP livro)
  have hbridge :
      correr maquinaUnified
        (embedSaveCfg
          (configSave (some FaseSave.retorno) controleSaveRetorno entrada saida
            (celulas espectro) (celulas ponto) tailE tailP livro []) [b]) 1 =
        some (embedTerminalCfg
          (configTerminal (some FaseTerminal.limpaSaida) controleTerminalInicial
            entrada saida (celulas espectro) (celulas ponto) tailE tailP livro [b]) []) := by
    rw [correr]
    rw [ponte_retorno_terminal]
    rfl
  have hterminal :
      correr maquinaUnified
        (embedTerminalCfg
          (configTerminal (some FaseTerminal.limpaSaida) controleTerminalInicial
            entrada saida (celulas espectro) (celulas ponto) tailE tailP livro [b]) [])
        (custoTerminal entrada saida (celulas espectro) (celulas ponto) tailE tailP livro) =
        some (Turing.haltList maquinaUnified (codificaSaida b)) := by
    rw [correr_embedTerminal]
    rw [terminal_fecha]
    simp only [Option.map]
    rw [embedTerminal_haltList]
  unfold custoUnifiedComposition
  rw [correr_add, correr_add, hsave]
  simp only [Option.bind_some]
  rw [hbridge]
  simpa only [Option.bind_some] using hterminal

end TGLExt.BootstrapTM2Realization

#print axioms TGLExt.BootstrapTM2Realization.correr_embedSave_to_retorno
#print axioms TGLExt.BootstrapTM2Realization.correr_embedTerminal
#print axioms TGLExt.BootstrapTM2Realization.ponte_retorno_terminal
#print axioms TGLExt.BootstrapTM2Realization.embedTerminal_haltList
#print axioms TGLExt.BootstrapTM2Realization.custoUnifiedComposition_exato
#print axioms TGLExt.BootstrapTM2Realization.unified_save_restore_terminal_halt


