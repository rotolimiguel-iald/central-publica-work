import AVerificadoraTM2

set_option autoImplicit false

open TGLExt.APonteAoTM2

example : (Simbolo.tick == Simbolo.sep) = false := by decide
example : (Simbolo.sep == Simbolo.sep) = true := by decide
example : (Simbolo.tick == Simbolo.sep) = false := by rfl
