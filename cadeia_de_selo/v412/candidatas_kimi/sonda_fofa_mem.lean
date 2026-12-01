import ADescidaPinadaEmMemoria
import ABateriaDaParede
set_option autoImplicit false
open TGLExt.ADescidaPinadaEmMemoria TGLExt.ABateriaDaParede TGLExt.AFamiliaProfunda
open TGLExt.AParedeDoLadoOposto TGLExt.TraducaoTuring
#eval ((processoComPodaM phiFofa 12 (fun _ => false : Fin 2 → Bool)).1.isSome,
  (cubo 2).any (fun x => decide (custoCNF phiFofa x = 0)))
