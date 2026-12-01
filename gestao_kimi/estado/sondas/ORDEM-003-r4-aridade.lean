import ACorrecaoDaEscalonadora

namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

#check aConfigE

def probeRamoDecideSomeInput {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :=
  aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
    (R.flatMap encodePivoInv)
    [] [] [] [] [] [] [] [] [] [] [] []

def probeRamoDecideNoneInput {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :=
  aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
    (R.flatMap encodePivoInv)
    [] [] [] [] [] [] [] [] [] [] [] []

end TGLExt.ACorrecaoDaEscalonadora
