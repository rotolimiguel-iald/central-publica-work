import OSilencioVivo

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.ACompletude TGLExt.AMorteUtil

def phiFofa2 : CNF 3 := [[⟨2, true⟩, ⟨0, true⟩, ⟨1, true⟩], [⟨2, false⟩], [⟨0, false⟩, ⟨1, true⟩],
  [⟨0, true⟩, ⟨1, false⟩]]

-- o laço inteiro na armadilha 2, do canto
#eval (lacoFinal phiFofa2 4 [] (fun _ => false : Fin 3 → Bool)).1.isSome
#eval (lacoFinal phiFofa2 6 [] (fun _ => false : Fin 3 → Bool)).1.isSome
#eval (lacoFinal phiFofa2 6 [] (fun _ => false : Fin 3 → Bool)).2.length
-- e na fofa 1, com fuel maior, para confirmar o padrão
#eval (lacoFinal phiFofa 6 [] (fun _ => false : Fin 2 → Bool)).2.length
