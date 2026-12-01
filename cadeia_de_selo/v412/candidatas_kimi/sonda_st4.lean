import ACartografiaDaParede

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede

-- o laço ORIGINAL na fofa: a luz serve o espectro final? (a morte foi útil?)
#eval serveEspectro2 (fun _ => true : Fin 2 → Bool)
  (lacoFinal phiFofa 3 [] (fun _ => false : Fin 2 → Bool)).2
-- e na fofa2 com a regra original:
#eval serveEspectro2 (fun i => decide (i = 0) || decide (i = 1) : Fin 3 → Bool)
  (lacoFinal phiFofa2 4 [] (fun _ => false : Fin 3 → Bool)).2
-- o espectro final do laço original na fofa: quantas equações
#eval (lacoFinal phiFofa 3 [] (fun _ => false : Fin 2 → Bool)).2.length
