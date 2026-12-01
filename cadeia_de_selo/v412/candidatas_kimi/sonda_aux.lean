import AMaquinaVerificaCompleta

set_option autoImplicit false

open TGLExt.AVerificadoraTM2 TGLExt.APonteAoTM2

example (X : List Simbolo) : List.map aAuxDaVerificadora.inputAlphabet.invFun X = X := by
  exact List.map_id X

example (X : List Bool) : List.map aAuxDaVerificadora.outputAlphabet.invFun X = X := by
  exact List.map_id X
