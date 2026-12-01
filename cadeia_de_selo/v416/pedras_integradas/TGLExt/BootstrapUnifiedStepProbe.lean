import TGLExt.BootstrapUnifiedMachine

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

namespace TGLExt.BootstrapTM2Realization

open Turing

@[simp] theorem embedSaveStacks_espectro_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    embedSaveStacks S sinal PilhaUnified.espectro = S PilhaSave.espectro := rfl

@[simp] theorem embedSaveStacks_ponto_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    embedSaveStacks S sinal PilhaUnified.ponto = S PilhaSave.ponto := rfl

@[simp] theorem embedSaveStacks_espectrosSalvos_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    embedSaveStacks S sinal PilhaUnified.espectrosSalvos =
      S PilhaSave.espectrosSalvos := rfl

@[simp] theorem embedSaveStacks_pontosSalvos_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    embedSaveStacks S sinal PilhaUnified.pontosSalvos =
      S PilhaSave.pontosSalvos := rfl

@[simp] theorem embedSaveStacks_auxiliar_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    embedSaveStacks S sinal PilhaUnified.auxiliar = S PilhaSave.auxiliar := rfl

@[simp] theorem embedSaveStacks_update_espectro_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) (xs : List CelulaB) :
    embedSaveStacks (Function.update S PilhaSave.espectro xs) sinal =
      Function.update (embedSaveStacks S sinal) PilhaUnified.espectro xs := by
  funext j
  cases j <;> simp [embedSaveStacks, Function.update]

@[simp] theorem embedSaveStacks_update_ponto_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) (xs : List CelulaB) :
    embedSaveStacks (Function.update S PilhaSave.ponto xs) sinal =
      Function.update (embedSaveStacks S sinal) PilhaUnified.ponto xs := by
  funext j
  cases j <;> simp [embedSaveStacks, Function.update]

@[simp] theorem embedSaveStacks_update_espectrosSalvos_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) (xs : List CelulaB) :
    embedSaveStacks (Function.update S PilhaSave.espectrosSalvos xs) sinal =
      Function.update (embedSaveStacks S sinal) PilhaUnified.espectrosSalvos xs := by
  funext j
  cases j <;> simp [embedSaveStacks, Function.update]

@[simp] theorem embedSaveStacks_update_pontosSalvos_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) (xs : List CelulaB) :
    embedSaveStacks (Function.update S PilhaSave.pontosSalvos xs) sinal =
      Function.update (embedSaveStacks S sinal) PilhaUnified.pontosSalvos xs := by
  funext j
  cases j <;> simp [embedSaveStacks, Function.update]

@[simp] theorem embedSaveStacks_update_auxiliar_probe
    (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) (xs : List CelulaB) :
    embedSaveStacks (Function.update S PilhaSave.auxiliar xs) sinal =
      Function.update (embedSaveStacks S sinal) PilhaUnified.auxiliar xs := by
  funext j
  cases j <;> simp [embedSaveStacks, Function.update]

theorem step_embedSave_nonreturn_probe
    (c : maquinaSave.Cfg) (sinal : List Bool)
    (h : c.l ≠ some FaseSave.retorno) :
    maquinaUnified.step (embedSaveCfg c sinal) =
      (maquinaSave.step c).map (fun d => embedSaveCfg d sinal) := by
  rcases c with ⟨l, v, S⟩
  cases l with
  | none =>
      rfl
  | some l =>
      cases l <;>
        simp_all [maquinaUnified, maquinaSave, Turing.FinTM2.step,
          Turing.TM2.step, embedSaveCfg, liftSaveStmt,
          Function.update]

end TGLExt.BootstrapTM2Realization
