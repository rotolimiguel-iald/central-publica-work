import ABateriaDaParede
open TGLExt.ABateriaDaParede TGLExt.ATensaoFundamental TGLExt.TraducaoTuring
-- 14 cláusulas sobre 3 variáveis: densidade alta, devem aparecer insatisfazíveis
#eval (List.range 12).map (fun i => (i, temLuz (geraCNF3 (i * 331 + 17) 14)))
