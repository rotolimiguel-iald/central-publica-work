import AMaquinaVerifica2

set_option autoImplicit false
set_option maxHeartbeats 800000

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 Turing.TM2.Stmt Turing
open TGLExt.AVerificadoraTM2 TGLExt.AMaquinaVerifica

example (v : EstadoV) (f r : List Simbolo) (out : List Bool) (t : List Simbolo) :
    correr aVerificadora (aConfig (some Fase.procuraBit) v [] f t (List.replicate 0 Simbolo.tick) r out)
        (0 + 1)
      = some (aConfig (some Fase.restauraTestemunha)
          { v with lido := none, bitLido := (t.drop 0).head? } [] f (t.drop 0) []
          ((t.take 0).reverse ++ r) out) := by
  have h0 : List.replicate 0 Simbolo.tick = ([] : List Simbolo) := rfl
  rw [h0, correr, passo_procuraBit_nil]
  simp only [List.drop_zero, List.take_zero, List.reverse_nil, List.nil_append]
  rfl
