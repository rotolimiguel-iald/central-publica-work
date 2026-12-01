import ABateriaDaParede
open TGLExt.ABateriaDaParede TGLExt.ATensaoFundamental TGLExt.TraducaoTuring
#eval (temLuz (geraCNF3 7 5), (processoDaTensao (geraCNF3 7 5) 5 (fun _ => false : Fin 3 → Bool)).1.isSome)
#eval (temLuz (geraCNF3 42 5), (processoDaTensao (geraCNF3 42 5) 5 (fun _ => false : Fin 3 → Bool)).1.isSome)
#eval (temLuz (geraCNF3 1337 5), (processoDaTensao (geraCNF3 1337 5) 5 (fun _ => false : Fin 3 → Bool)).1.isSome)
#eval (temLuz (geraCNF3 2026 5), (processoDaTensao (geraCNF3 2026 5) 5 (fun _ => false : Fin 3 → Bool)).1.isSome)
