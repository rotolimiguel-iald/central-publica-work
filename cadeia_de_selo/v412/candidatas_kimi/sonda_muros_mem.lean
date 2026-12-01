import ADescidaPinadaEmMemoria
set_option autoImplicit false
open TGLExt.ADescidaPinadaEmMemoria TGLExt.OMapaDosMuros
open TGLExt.ACartografiaDaParede TGLExt.AParedeDoLadoOposto TGLExt.OFechoDoCampo TGLExt.TraducaoTuring
open TGLExt.ATensaoMinima TGLExt.ABateriaDaParede
#eval ((processoComPodaM phiCE 12 (fun _ => false : Fin 3 → Bool)).1.isSome, (cubo 3).any (fun x => decide (custoCNF phiCE x = 0)))
#eval ((processoComPodaM phiFofa2 12 (fun _ => false : Fin 3 → Bool)).1.isSome, (cubo 3).any (fun x => decide (custoCNF phiFofa2 x = 0)))
#eval ((processoComPodaM phiFofa 12 (fun _ => false : Fin 2 → Bool)).1.isSome, (cubo 2).any (fun x => decide (custoCNF phiFofa x = 0)))
#eval ((processoComPodaM phiCadeia 12 (fun _ => false : Fin 3 → Bool)).1.isSome, (cubo 3).any (fun x => decide (custoCNF phiCadeia x = 0)))
