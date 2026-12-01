import BootstrapUpSpectrum

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
The point half of upward restoration, kept separate from spectrum restoration.
As in `FrameEspectro`, `FramePonto` is an explicit source-state contract: this
module proves consumption and preservation, not construction of the frame.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open TGLExt.AVerificadoraTM2
open TGLExt.AMaquinaVerifica

def quadroPonto (xs : List Simbolo) (tail : List CelulaB) : List CelulaB :=
  celulas xs.reverse ++ CelulaB.fimQuadro :: tail

def FramePonto (xs : List Simbolo) (tail saved : List CelulaB) : Prop :=
  saved = quadroPonto xs tail

/-- Clearing the current point costs one step per cell plus the empty check. -/
theorem limpaPonto_fecha (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro atual savedEspectros savedPontos livro : List CelulaB) :
    correr maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro atual
        savedEspectros savedPontos livro)
      (atual.length + 1) =
      some (configB (some FaseB.restauraPonto) { v with lido := none }
        entrada saida espectro [] savedEspectros savedPontos livro) := by
  induction atual generalizing v with
  | nil =>
    show correr maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro []
        savedEspectros savedPontos livro) 1 = _
    rw [correr, passo_limpaPonto_nil]
    rfl
  | cons x xs ih =>
    show correr maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro (x :: xs)
        savedEspectros savedPontos livro) (xs.length + 1 + 1) = _
    rw [correr, passo_limpaPonto_cons]
    simpa using ih { v with lido := some x }

/-- A raw delimited point payload is restored, preserving spectrum, book, and
    the older saved-frame tail exactly. -/
theorem restauraPonto_lista_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro savedEspectros livro tail acc : List CelulaB) :
    ∀ xs : List Simbolo,
      correr maquinaSubida
        (configB (some FaseB.restauraPonto) v entrada saida espectro acc
          savedEspectros (celulas xs ++ CelulaB.fimQuadro :: tail) livro)
        (xs.length + 1) =
        some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
          entrada saida espectro (celulas xs.reverse ++ acc) savedEspectros tail livro) := by
  intro xs
  induction xs generalizing v acc with
  | nil =>
    show correr maquinaSubida
      (configB (some FaseB.restauraPonto) v entrada saida espectro acc
        savedEspectros (CelulaB.fimQuadro :: tail) livro) 1 = _
    rw [correr, passo_restauraPonto_fim]
    rfl
  | cons s xs ih =>
    show correr maquinaSubida
      (configB (some FaseB.restauraPonto) v entrada saida espectro acc savedEspectros
        (CelulaB.dado s :: (celulas xs ++ CelulaB.fimQuadro :: tail)) livro)
      (xs.length + 1 + 1) = _
    rw [correr, passo_restauraPonto_dado]
    simpa [celulas, List.reverse_cons, List.map_append, List.append_assoc] using
      ih { v with lido := some (CelulaB.dado s) } (CelulaB.dado s :: acc)

theorem restauraPonto_frame_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (restaurado : List Simbolo) (espectro savedEspectros savedPontos livro tail : List CelulaB)
    (hframe : FramePonto restaurado tail savedPontos) :
    correr maquinaSubida
      (configB (some FaseB.restauraPonto) v entrada saida espectro []
        savedEspectros savedPontos livro)
      (restaurado.length + 1) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida espectro (celulas restaurado) savedEspectros tail livro) := by
  rw [hframe]
  simpa [quadroPonto] using
    restauraPonto_lista_fecha v entrada saida espectro savedEspectros livro tail []
      restaurado.reverse

def custoSubidaPonto (atual restaurado : List CelulaB) : ℕ :=
  (atual.length + 1) + (restaurado.length + 1)

theorem subidaPonto_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro atual savedEspectros savedPontos livro tail : List CelulaB)
    (restaurado : List Simbolo)
    (hframe : FramePonto restaurado tail savedPontos) :
    correr maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro atual
        savedEspectros savedPontos livro)
      (custoSubidaPonto atual (celulas restaurado)) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida espectro (celulas restaurado) savedEspectros tail livro) := by
  unfold custoSubidaPonto
  rw [correr_add, limpaPonto_fecha]
  simp only [Option.bind_some]
  simpa [celulas] using
    restauraPonto_frame_fecha { v with lido := none } entrada saida restaurado
      espectro savedEspectros savedPontos livro tail hframe

theorem custoSubidaPonto_exato (atual restaurado : List CelulaB) :
    custoSubidaPonto atual restaurado = atual.length + restaurado.length + 2 := by
  simp [custoSubidaPonto]
  omega

#print axioms limpaPonto_fecha
#print axioms restauraPonto_lista_fecha
#print axioms restauraPonto_frame_fecha
#print axioms subidaPonto_fecha
#print axioms custoSubidaPonto_exato

end TGLExt.BootstrapTM2Realization
