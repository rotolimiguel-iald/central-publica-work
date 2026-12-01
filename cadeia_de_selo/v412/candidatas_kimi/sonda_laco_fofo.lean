import OSilencioVivo

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.ACompletude TGLExt.AMorteUtil

/-- A fórmula-fofa: luz única em (t,t). -/
def phiFofa : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩], [⟨0, true⟩, ⟨1, false⟩], [⟨0, false⟩, ⟨1, true⟩]]

-- a luz existe?
#eval custoCNF phiFofa (fun _ => true)
-- o canto é luz?
#eval custoCNF phiFofa (fun _ => false)
-- o eixo da morte no canto
#eval (eixoDaMorteDe phiFofa (fun _ => false)) 0
#eval (eixoDaMorteDe phiFofa (fun _ => false)) 1
-- o laço, do canto, com fuel 3 e 6
#eval (lacoFinal phiFofa 3 [] (fun _ => false)).1.isSome
#eval (lacoFinal phiFofa 6 [] (fun _ => false)).1.isSome
#eval (lacoFinal phiFofa 6 [] (fun _ => false)).2.length
