import AMaquinaVerificaCompleta

set_option autoImplicit false

open TGLExt.AVerificadoraTM2 TGLExt.APonteAoTM2

set_option pp.notation false in
#check fun (tm : Turing.FinTM2) (c₀ : tm.Cfg) => (flip bind tm.step)^[2] c₀

set_option pp.notation false in
#check fun (tm : Turing.FinTM2) (c₀ : tm.Cfg) (n : ℕ) => (flip bind tm.step)^[n] c₀
