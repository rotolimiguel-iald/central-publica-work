import ACartografiaDaParede

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede

/-- O laço variante: registra o lado do POÇO (a paridade sem flip). Idêntico ao lacoFinal salvo o valor
registrado. -/
def lacoFinalLadoPoco {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      let a := eixoDaMorteDe φ w
      let v := paridade2 w a
      if eixoNoSpanB (S.map Prod.fst) a then (none, S)
      else lacoFinalLadoPoco φ fuel (S ++ [(a, v)]) (ressurreicaoConstrutiva (S ++ [(a, v)]))

-- a variante na fofa, do canto: eco ou silêncio?
#eval (lacoFinalLadoPoco phiFofa 3 [] (fun _ => false : Fin 2 → Bool)).1.isSome
-- o espectro final
#eval (lacoFinalLadoPoco phiFofa 3 [] (fun _ => false : Fin 2 → Bool)).2.length
-- a luz segue servida no resíduo final?
#eval serveEspectro2 (fun _ => true) (lacoFinalLadoPoco phiFofa 3 [] (fun _ => false : Fin 2 → Bool)).2
-- e na armadilha 2
#eval (lacoFinalLadoPoco phiFofa2 4 [] (fun _ => false : Fin 3 → Bool)).1.isSome
#eval serveEspectro2 (fun i => decide (i = 0) || decide (i = 1))
  (lacoFinalLadoPoco phiFofa2 4 [] (fun _ => false : Fin 3 → Bool)).2
