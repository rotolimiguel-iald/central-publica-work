import AMaquinaDoEscalonado_rascunho_dbg

set_option autoImplicit false
set_option maxHeartbeats 1600000

namespace TGLExt.SondaEscDebug
open TGLExt.AMaquinaDoEscalonado TGLExt.AMorteEARessurreicao TGLExt.AVerificadoraTM2

def showS : List SimboloE → String
  | [] => "[]"
  | l => String.intercalate " " (l.map fun s =>
      match s with
      | SimboloE.b0 => "b0"
      | SimboloE.b1 => "b1"
      | SimboloE.v0 => "v0"
      | SimboloE.v1 => "v1"
      | SimboloE.sep => "sep"
      | SimboloE.fim => "fim"
      | SimboloE.tick => "t")

#eval showS (match oEscalonadaMaquina (codificaEspectro ([] : Espectro2 1)) 400 with | some l => l | none => [])
#eval (oEscalonadaMaquina (codificaEspectro ([] : Espectro2 1)) 400).map (decodificaPivots (n := 1))
#eval showS (match oEscalonadaMaquina (codificaEspectro ([(fun j => decide (j = (0 : Fin 1)), 1)] : Espectro2 1)) 1500 with | some l => l | none => [])
#eval (oEscalonadaMaquina (codificaEspectro ([(fun j => decide (j = (0 : Fin 1)), 1)] : Espectro2 1)) 1500).map (decodificaPivots (n := 1))

end TGLExt.SondaEscDebug
