import BootstrapUpPoint

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Composition of the two independently verified frame restorations.

This is deliberately conditional on both frame contracts.  It establishes
what the fixed TM2 does when those frames are present; it does not claim that
the preceding bootstrap phase has materialized either frame.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open TGLExt.AVerificadoraTM2
open TGLExt.AMaquinaVerifica

def custoSubidaFrames
    (espectroAtual espectroRestaurado pontoAtual pontoRestaurado : List CelulaB) : ℕ :=
  custoSubidaEspectro espectroAtual espectroRestaurado +
    custoSubidaPonto pontoAtual pontoRestaurado

/-- Complete execution of the fixed upward block under two verified frames.
    Input, output, the older spectrum/point frame tails, and the book are all
    stated explicitly on both sides. -/
theorem subidaFrames_fecha (v : ControleB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectroAtual pontoAtual espectrosSalvos pontosSalvos livro : List CelulaB)
    (espectroRestaurado pontoRestaurado : List Simbolo)
    (tailEspectros tailPontos : List CelulaB)
    (hEspectro : FrameEspectro espectroRestaurado tailEspectros espectrosSalvos)
    (hPonto : FramePonto pontoRestaurado tailPontos pontosSalvos) :
    correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida espectroAtual pontoAtual
        espectrosSalvos pontosSalvos livro)
      (custoSubidaFrames espectroAtual (celulas espectroRestaurado)
        pontoAtual (celulas pontoRestaurado)) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida (celulas espectroRestaurado) (celulas pontoRestaurado)
        tailEspectros tailPontos livro) := by
  unfold custoSubidaFrames
  rw [correr_add,
    subidaEspectro_fecha v entrada saida espectroAtual pontoAtual espectrosSalvos
      pontosSalvos livro tailEspectros espectroRestaurado hEspectro]
  simp only [Option.bind_some]
  simpa using
    subidaPonto_fecha { v with lido := some CelulaB.fimQuadro } entrada saida
      (celulas espectroRestaurado) pontoAtual tailEspectros pontosSalvos livro tailPontos
      pontoRestaurado hPonto

/-- Exact affine cost of the composed fixed block, measured in touched cells. -/
theorem custoSubidaFrames_exato
    (espectroAtual espectroRestaurado pontoAtual pontoRestaurado : List CelulaB) :
    custoSubidaFrames espectroAtual espectroRestaurado pontoAtual pontoRestaurado =
      espectroAtual.length + espectroRestaurado.length +
        pontoAtual.length + pontoRestaurado.length + 4 := by
  rw [custoSubidaFrames, custoSubidaEspectro_exato, custoSubidaPonto_exato]
  omega

#print axioms subidaFrames_fecha
#print axioms custoSubidaFrames_exato

end TGLExt.BootstrapTM2Realization
