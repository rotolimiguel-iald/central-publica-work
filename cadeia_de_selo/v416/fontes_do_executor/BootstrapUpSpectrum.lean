import BootstrapUpMachine

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Exact closure of the spectrum half of the upward bootstrap transition.

The theorem does not manufacture a restored spectrum.  Its source stack must
satisfy `FrameEspectro`: reversed payload, an unambiguous delimiter, and an
arbitrary older tail.  The point and book stacks are preserved literally.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open TGLExt.AVerificadoraTM2
open TGLExt.AMaquinaVerifica

/-- Inject the existing finite bootstrap alphabet into the framed alphabet. -/
def celulas (xs : List Simbolo) : List CelulaB := xs.map CelulaB.dado

/-- A saved frame is stored in pop order: reversed payload, delimiter, old tail. -/
def quadroEspectro (xs : List Simbolo) (tail : List CelulaB) : List CelulaB :=
  celulas xs.reverse ++ CelulaB.fimQuadro :: tail

/-- The explicit precondition required by the restoration theorem. -/
def FrameEspectro (xs : List Simbolo) (tail saved : List CelulaB) : Prop :=
  saved = quadroEspectro xs tail

/-- Clearing the current spectrum uses exactly one step per cell plus the empty check. -/
theorem limpaEspectro_fecha (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (atual ponto saved pontosSalvos livro : List CelulaB) :
    correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida atual ponto saved pontosSalvos livro)
      (atual.length + 1) =
      some (configB (some FaseB.restauraEspectro) { v with lido := none }
        entrada saida [] ponto saved pontosSalvos livro) := by
  induction atual generalizing v with
  | nil =>
    show correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida [] ponto saved pontosSalvos livro) 1 = _
    rw [correr, passo_limpaEspectro_nil]
    rfl
  | cons x xs ih =>
    show correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida (x :: xs) ponto saved pontosSalvos livro)
      (xs.length + 1 + 1) = _
    rw [correr, passo_limpaEspectro_cons]
    simpa using ih { v with lido := some x }

/-- A raw delimited payload is restored exactly; the older saved tail is untouched. -/
theorem restauraEspectro_lista_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto pontosSalvos livro tail acc : List CelulaB) :
    ∀ xs : List Simbolo,
      correr maquinaSubida
        (configB (some FaseB.restauraEspectro) v entrada saida acc ponto
          (celulas xs ++ CelulaB.fimQuadro :: tail) pontosSalvos livro)
        (xs.length + 1) =
        some (configB (some FaseB.limpaPonto) { v with lido := some CelulaB.fimQuadro }
          entrada saida (celulas xs.reverse ++ acc) ponto tail pontosSalvos livro) := by
  intro xs
  induction xs generalizing v acc with
  | nil =>
    show correr maquinaSubida
      (configB (some FaseB.restauraEspectro) v entrada saida acc ponto
        (CelulaB.fimQuadro :: tail) pontosSalvos livro) 1 = _
    rw [correr, passo_restauraEspectro_fim]
    rfl
  | cons s xs ih =>
    show correr maquinaSubida
      (configB (some FaseB.restauraEspectro) v entrada saida acc ponto
        (CelulaB.dado s :: (celulas xs ++ CelulaB.fimQuadro :: tail)) pontosSalvos livro)
      (xs.length + 1 + 1) = _
    rw [correr, passo_restauraEspectro_dado]
    simpa [celulas, List.reverse_cons, List.map_append, List.append_assoc] using
      ih { v with lido := some (CelulaB.dado s) } (CelulaB.dado s :: acc)

/-- Restoration from a verified frame.  The frame hypothesis is data, not a
    claim that any earlier phase has already constructed it. -/
theorem restauraEspectro_frame_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (restaurado : List Simbolo) (ponto saved pontosSalvos livro tail : List CelulaB)
    (hframe : FrameEspectro restaurado tail saved) :
    correr maquinaSubida
      (configB (some FaseB.restauraEspectro) v entrada saida [] ponto
        saved pontosSalvos livro)
      (restaurado.length + 1) =
      some (configB (some FaseB.limpaPonto) { v with lido := some CelulaB.fimQuadro }
        entrada saida (celulas restaurado) ponto tail pontosSalvos livro) := by
  rw [hframe]
  simpa [quadroEspectro] using
    restauraEspectro_lista_fecha v entrada saida ponto pontosSalvos livro tail []
      restaurado.reverse

/-- Exact fuel used by the concrete spectrum transition. -/
def custoSubidaEspectro (atual restaurado : List CelulaB) : ℕ :=
  (atual.length + 1) + (restaurado.length + 1)

/-- The concrete upward spectrum transition: old current cells are discarded,
    the verified saved frame is restored, and point/book/older tails are equal
    on both sides. -/
theorem subidaEspectro_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (atual ponto saved pontosSalvos livro tail : List CelulaB)
    (restaurado : List Simbolo)
    (hframe : FrameEspectro restaurado tail saved) :
    correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida atual ponto
        saved pontosSalvos livro)
      (custoSubidaEspectro atual (celulas restaurado)) =
      some (configB (some FaseB.limpaPonto) { v with lido := some CelulaB.fimQuadro }
        entrada saida (celulas restaurado) ponto tail pontosSalvos livro) := by
  unfold custoSubidaEspectro
  rw [correr_add, limpaEspectro_fecha]
  simp only [Option.bind_some]
  simpa [celulas] using
    restauraEspectro_frame_fecha { v with lido := none } entrada saida restaurado
      ponto saved pontosSalvos livro tail hframe

/-- The exact runtime of this fixed block is affine in the cells it touches. -/
theorem custoSubidaEspectro_exato (atual restaurado : List CelulaB) :
    custoSubidaEspectro atual restaurado = atual.length + restaurado.length + 2 := by
  simp [custoSubidaEspectro]
  omega

#print axioms limpaEspectro_fecha
#print axioms restauraEspectro_lista_fecha
#print axioms restauraEspectro_frame_fecha
#print axioms subidaEspectro_fecha
#print axioms custoSubidaEspectro_exato

end TGLExt.BootstrapTM2Realization
