import ACartografiaDaParede

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede

-- o poço real da descida do canto na fofa
#eval ((descerGenerico passoFiel phiFofa [] 2 ([], (fun _ => false : Fin 2 → Bool))).2) 0
#eval ((descerGenerico passoFiel phiFofa [] 2 ([], (fun _ => false : Fin 2 → Bool))).2) 1
-- o custo do poço
#eval custoCNF phiFofa (descerGenerico passoFiel phiFofa [] 2 ([], (fun _ => false : Fin 2 → Bool))).2
-- a paridade do poço real na máscara cheia
#eval paridade2 (descerGenerico passoFiel phiFofa [] 2 ([], (fun _ => false : Fin 2 → Bool))).2
  (eixoDaMorteDe phiFofa (descerGenerico passoFiel phiFofa [] 2 ([], (fun _ => false : Fin 2 → Bool))).2)
-- na fofa2 com lado do poço: quantas mortes (espectro final)?
-- (a medida anterior: o laço cala; quanto cresceu o espectro)
