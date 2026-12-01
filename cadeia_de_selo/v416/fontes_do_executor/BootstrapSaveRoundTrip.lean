import BootstrapSaveFrames
import BootstrapReturnBridge

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Restoration phases of the same `maquinaSave`, and the concrete save/restore
round trip.  Payload restoration is deliberately restricted to `celulas` of
`List Simbolo`; arbitrary `CelulaB` payloads could contain the structural
delimiter and are not accepted as frames.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open TGLExt.AMorteEARessurreicao
open TGLExt.AVerificadoraTM2
open TGLExt.AMaquinaVerifica

theorem limpaEspectroUp_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (atual ponto savedE savedP livro aux : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida atual ponto
        savedE savedP livro aux)
      (atual.length + 1) =
      some (configSave (some FaseSave.restauraEspectroUp) { v with lido := none }
        entrada saida [] ponto savedE savedP livro aux) := by
  induction atual generalizing v with
  | nil =>
    show correr maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida [] ponto
        savedE savedP livro aux) 1 = _
    rw [correr, passo_limpaEspectroUp_nil]
    rfl
  | cons x xs ih =>
    show correr maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida (x :: xs) ponto
        savedE savedP livro aux) (xs.length + 1 + 1) = _
    rw [correr, passo_limpaEspectroUp_cons]
    simpa using ih { v with lido := some x }

theorem restauraEspectroUp_lista_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto savedP livro tail aux acc : List CelulaB) :
    ∀ xs : List Simbolo,
      correr maquinaSave
        (configSave (some FaseSave.restauraEspectroUp) v entrada saida acc ponto
          (celulas xs ++ CelulaB.fimQuadro :: tail) savedP livro aux)
        (xs.length + 1) =
        some (configSave (some FaseSave.limpaPontoUp)
          { v with lido := some CelulaB.fimQuadro } entrada saida
          (celulas xs.reverse ++ acc) ponto tail savedP livro aux) := by
  intro xs
  induction xs generalizing v acc with
  | nil =>
    show correr maquinaSave
      (configSave (some FaseSave.restauraEspectroUp) v entrada saida acc ponto
        (CelulaB.fimQuadro :: tail) savedP livro aux) 1 = _
    rw [correr, passo_restauraEspectroUp_fim]
    rfl
  | cons s xs ih =>
    show correr maquinaSave
      (configSave (some FaseSave.restauraEspectroUp) v entrada saida acc ponto
        (CelulaB.dado s :: (celulas xs ++ CelulaB.fimQuadro :: tail))
        savedP livro aux) (xs.length + 1 + 1) = _
    rw [correr, passo_restauraEspectroUp_dado]
    simpa [celulas, List.reverse_cons, List.map_append, List.append_assoc] using
      ih { v with lido := some (CelulaB.dado s) } (CelulaB.dado s :: acc)

theorem restauraEspectroUp_frame_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (restaurado : List Simbolo)
    (ponto savedE savedP livro tail aux : List CelulaB)
    (hframe : FrameEspectro restaurado tail savedE) :
    correr maquinaSave
      (configSave (some FaseSave.restauraEspectroUp) v entrada saida [] ponto
        savedE savedP livro aux)
      (restaurado.length + 1) =
      some (configSave (some FaseSave.limpaPontoUp)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        (celulas restaurado) ponto tail savedP livro aux) := by
  rw [hframe]
  simpa [quadroEspectro] using
    restauraEspectroUp_lista_fecha v entrada saida ponto savedP livro tail aux []
      restaurado.reverse

def custoRestoreEspectro (atual restaurado : List CelulaB) : ℕ :=
  (atual.length + 1) + (restaurado.length + 1)

theorem restoreEspectro_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (atual ponto savedE savedP livro tail aux : List CelulaB)
    (restaurado : List Simbolo)
    (hframe : FrameEspectro restaurado tail savedE) :
    correr maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida atual ponto
        savedE savedP livro aux)
      (custoRestoreEspectro atual (celulas restaurado)) =
      some (configSave (some FaseSave.limpaPontoUp)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        (celulas restaurado) ponto tail savedP livro aux) := by
  unfold custoRestoreEspectro
  rw [correr_add, limpaEspectroUp_fecha]
  simp only [Option.bind_some]
  simpa [celulas] using
    restauraEspectroUp_frame_fecha { v with lido := none } entrada saida
      restaurado ponto savedE savedP livro tail aux hframe

theorem limpaPontoUp_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro atual savedE savedP livro aux : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro atual
        savedE savedP livro aux)
      (atual.length + 1) =
      some (configSave (some FaseSave.restauraPontoUp) { v with lido := none }
        entrada saida espectro [] savedE savedP livro aux) := by
  induction atual generalizing v with
  | nil =>
    show correr maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro []
        savedE savedP livro aux) 1 = _
    rw [correr, passo_limpaPontoUp_nil]
    rfl
  | cons x xs ih =>
    show correr maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro (x :: xs)
        savedE savedP livro aux) (xs.length + 1 + 1) = _
    rw [correr, passo_limpaPontoUp_cons]
    simpa using ih { v with lido := some x }

theorem restauraPontoUp_lista_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro savedE livro tail aux acc : List CelulaB) :
    ∀ xs : List Simbolo,
      correr maquinaSave
        (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro acc
          savedE (celulas xs ++ CelulaB.fimQuadro :: tail) livro aux)
        (xs.length + 1) =
        some (configSave (some FaseSave.retorno)
          { v with lido := some CelulaB.fimQuadro } entrada saida espectro
          (celulas xs.reverse ++ acc) savedE tail livro aux) := by
  intro xs
  induction xs generalizing v acc with
  | nil =>
    show correr maquinaSave
      (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro acc
        savedE (CelulaB.fimQuadro :: tail) livro aux) 1 = _
    rw [correr, passo_restauraPontoUp_fim]
    rfl
  | cons s xs ih =>
    show correr maquinaSave
      (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro acc savedE
        (CelulaB.dado s :: (celulas xs ++ CelulaB.fimQuadro :: tail)) livro aux)
        (xs.length + 1 + 1) = _
    rw [correr, passo_restauraPontoUp_dado]
    simpa [celulas, List.reverse_cons, List.map_append, List.append_assoc] using
      ih { v with lido := some (CelulaB.dado s) } (CelulaB.dado s :: acc)

theorem restauraPontoUp_frame_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (restaurado : List Simbolo)
    (espectro savedE savedP livro tail aux : List CelulaB)
    (hframe : FramePonto restaurado tail savedP) :
    correr maquinaSave
      (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro []
        savedE savedP livro aux)
      (restaurado.length + 1) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida espectro
        (celulas restaurado) savedE tail livro aux) := by
  rw [hframe]
  simpa [quadroPonto] using
    restauraPontoUp_lista_fecha v entrada saida espectro savedE livro tail aux []
      restaurado.reverse

def custoRestorePonto (atual restaurado : List CelulaB) : ℕ :=
  (atual.length + 1) + (restaurado.length + 1)

theorem restorePonto_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro atual savedE savedP livro tail aux : List CelulaB)
    (restaurado : List Simbolo)
    (hframe : FramePonto restaurado tail savedP) :
    correr maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro atual
        savedE savedP livro aux)
      (custoRestorePonto atual (celulas restaurado)) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida espectro
        (celulas restaurado) savedE tail livro aux) := by
  unfold custoRestorePonto
  rw [correr_add, limpaPontoUp_fecha]
  simp only [Option.bind_some]
  simpa [celulas] using
    restauraPontoUp_frame_fecha { v with lido := none } entrada saida
      restaurado espectro savedE savedP livro tail aux hframe

def custoRestoreFrames (atualE restauradoE atualP restauradoP : List CelulaB) : ℕ :=
  custoRestoreEspectro atualE restauradoE + custoRestorePonto atualP restauradoP

theorem restoreFrames_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (atualE atualP : List CelulaB) (restauradoE restauradoP : List Simbolo)
    (savedE savedP livro tailE tailP aux : List CelulaB)
    (hE : FrameEspectro restauradoE tailE savedE)
    (hP : FramePonto restauradoP tailP savedP) :
    correr maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida atualE atualP
        savedE savedP livro aux)
      (custoRestoreFrames atualE (celulas restauradoE) atualP (celulas restauradoP)) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        (celulas restauradoE) (celulas restauradoP) tailE tailP livro aux) := by
  unfold custoRestoreFrames
  rw [correr_add, restoreEspectro_fecha v entrada saida atualE atualP
    savedE savedP livro tailE aux restauradoE hE]
  simp only [Option.bind_some]
  exact restorePonto_fecha { v with lido := some CelulaB.fimQuadro }
    entrada saida (celulas restauradoE) atualP tailE savedP livro tailP aux
    restauradoP hP

theorem custoRestoreFrames_exato
    (atualE restauradoE atualP restauradoP : List CelulaB) :
    custoRestoreFrames atualE restauradoE atualP restauradoP =
      atualE.length + restauradoE.length + atualP.length + restauradoP.length + 4 := by
  simp [custoRestoreFrames, custoRestoreEspectro, custoRestorePonto]
  omega

def custoSaveRestoreFrames (espectro ponto : List Simbolo) : ℕ :=
  custoSaveFrames (celulas espectro) (celulas ponto) +
    custoRestoreFrames (celulas espectro) (celulas espectro)
      (celulas ponto) (celulas ponto)

/-- Same-machine composition: the first prefix creates the two frames and the
    remaining phases consume them.  No frame hypothesis or external machine
    switch occurs.  The cost reaches the explicit `retorno` phase and does not
    include a further halt probe. -/
theorem salvaRestauraFrames_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo)
    (tailE tailP livro : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida
        (celulas espectro) (celulas ponto) tailE tailP livro [])
      (custoSaveRestoreFrames espectro ponto) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        (celulas espectro) (celulas ponto) tailE tailP livro []) := by
  unfold custoSaveRestoreFrames
  rw [correr_add, salvaFrames_fecha]
  simp only [Option.bind_some]
  exact restoreFrames_fecha { v with lido := none } entrada saida
    (celulas espectro) (celulas ponto) espectro ponto
    (quadroEspectro espectro tailE) (quadroPonto ponto tailP)
    livro tailE tailP [] rfl rfl

theorem custoSaveRestoreFrames_exato (espectro ponto : List Simbolo) :
    custoSaveRestoreFrames espectro ponto =
      7 * espectro.length + 7 * ponto.length + 10 := by
  unfold custoSaveRestoreFrames
  rw [custoSaveFrames_exato, custoRestoreFrames_exato]
  simp only [celulas, List.length_map]
  omega

/-- Polynomial local specialization for the materialized encodings used by
    the reachable-state bridge. -/
theorem custoSaveRestore_encoded_le {n : ℕ} (S : Espectro2 n)
    (x : Fin n → Bool) (hS : S.length ≤ n) :
    custoSaveRestoreFrames (encodeSpectrum S) (encodePoint x) ≤
      7 * n * (n + 2) + 7 * n + 10 := by
  rw [custoSaveRestoreFrames_exato, encodeSpectrum_length, encodePoint_length]
  have hmul : S.length * (n + 2) ≤ n * (n + 2) :=
    Nat.mul_le_mul_right (n + 2) hS
  have hseven : 7 * (S.length * (n + 2)) ≤ 7 * (n * (n + 2)) :=
    Nat.mul_le_mul_left 7 hmul
  calc
    7 * (S.length * (n + 2)) + 7 * n + 10 ≤
        7 * (n * (n + 2)) + 7 * n + 10 := by omega
    _ = 7 * n * (n + 2) + 7 * n + 10 := by ring

#print axioms limpaEspectroUp_fecha
#print axioms restauraEspectroUp_frame_fecha
#print axioms restoreEspectro_fecha
#print axioms limpaPontoUp_fecha
#print axioms restauraPontoUp_frame_fecha
#print axioms restorePonto_fecha
#print axioms restoreFrames_fecha
#print axioms custoRestoreFrames_exato
#print axioms salvaRestauraFrames_fecha
#print axioms custoSaveRestoreFrames_exato
#print axioms custoSaveRestore_encoded_le

end TGLExt.BootstrapTM2Realization
