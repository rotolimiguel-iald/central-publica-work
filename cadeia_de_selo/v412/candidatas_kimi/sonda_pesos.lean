import ACotaDaPoda

set_option autoImplicit false
set_option maxHeartbeats 1600000

namespace TGLExt.SondaPesos

open TGLExt.ACompletudeDaPoda TGLExt.ACotaDaPoda TGLExt.OMapaDosMuros TGLExt.OFechoDoCampo
open TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaPinada TGLExt.TraducaoTuring TGLExt.ATensaoMinima
open TGLExt.ACartografiaDaParede TGLExt.AParedeDoLadoOposto

#eval pesoDaPoda phiCicloDaPoda (fechoDoCampo phiCicloDaPoda 6 [])
#eval pesoDaPoda phiTrap (fechoDoCampo phiTrap 5 [])
#eval pesoDaPoda phiCE (fechoDoCampo phiCE 5 [])
#eval pesoDaPoda phiFofa2 (fechoDoCampo phiFofa2 5 [])
#eval pesoDaPoda phiFofa (fechoDoCampo phiFofa 5 [])
#eval pesoDaPoda phiCadeia (fechoDoCampo phiCadeia 5 [])

end TGLExt.SondaPesos

namespace TGLExt.SondaPesos2
open TGLExt.ACompletudeDaPoda TGLExt.ACotaDaPoda TGLExt.OMapaDosMuros TGLExt.OFechoDoCampo
open TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaPinada TGLExt.TraducaoTuring TGLExt.ATensaoMinima
open TGLExt.ACartografiaDaParede TGLExt.AParedeDoLadoOposto
#eval (processoComPodaDefinitivo phiCicloDaPoda 2 (fun _ => false)).1.isSome
#eval (processoComPodaDefinitivo phiTrap 6 (fun _ => false)).1.isSome
#eval (processoComPodaDefinitivo phiCE 3 (fun _ => false)).1.isSome
#eval (processoComPodaDefinitivo phiFofa2 4 (fun _ => false)).1.isSome
#eval (processoComPodaDefinitivo phiFofa 2 (fun _ => false)).1.isSome
#eval (processoComPodaDefinitivo phiCadeia 1 (fun _ => false)).1.isSome
end TGLExt.SondaPesos2
