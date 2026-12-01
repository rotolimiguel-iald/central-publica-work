import AFasesDaMaquina

set_option autoImplicit false
set_option maxHeartbeats 800000
set_option maxRecDepth 8192

namespace TGLExt.SondaPassos

open TGLExt.APonteAoTM2 TGLExt.AMaquinaTM2DaVerificacao TGLExt.AFasesDaMaquina StateTransition

/-- A: o move dos ticks, fechamento por rfl puro depois da cadeia. -/
theorem sondaA_rfl (v : Estado) (e : List Simbolo) (rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .andarTicks v e (Simbolo.tick :: rest) t d sa)
      = some (cfg .andarTicks (some Simbolo.tick, v.2.1, true) e rest (Simbolo.tick :: t) d sa) := by
  simp only [aMaquinaTM2, Turing.FinTM2.step, Turing.TM2.step, oPrograma, Turing.TM2.stepAux, cfg, cfgStacks,
    List.head?_cons, List.tail_cons, Option.getD_some]
  rfl

/-- A2: o move dos ticks, fechamento pela ponte com cases. -/
theorem sondaA_cases (v : Estado) (e : List Simbolo) (rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .andarTicks v e (Simbolo.tick :: rest) t d sa)
      = some (cfg .andarTicks (some Simbolo.tick, v.2.1, true) e rest (Simbolo.tick :: t) d sa) := by
  simp only [aMaquinaTM2, Turing.FinTM2.step, Turing.TM2.step, oPrograma, Turing.TM2.stepAux, cfg, cfgStacks,
    List.head?_cons, List.tail_cons, Option.getD_some]
  apply algum_inj
  apply cfg_fecha rfl rfl
  intro k; cases k <;> simp [cfgStacks, Function.update]

/-- A3: o move dos ticks, fechamento pela ponte com fin_cases. -/
theorem sondaA_fin (v : Estado) (e : List Simbolo) (rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .andarTicks v e (Simbolo.tick :: rest) t d sa)
      = some (cfg .andarTicks (some Simbolo.tick, v.2.1, true) e rest (Simbolo.tick :: t) d sa) := by
  simp only [aMaquinaTM2, Turing.FinTM2.step, Turing.TM2.step, oPrograma, Turing.TM2.stepAux, cfg, cfgStacks,
    List.head?_cons, List.tail_cons, Option.getD_some]
  apply algum_inj
  apply cfg_fecha rfl rfl
  intro k; fin_cases k <;> simp [cfgStacks, Function.update]

/-- B: o fim dos ticks com a hipótese. -/
theorem sondaB (v : Estado) (e rest t d : List Simbolo) (sa : List Bool)
    (ht : rest.head? ≠ some Simbolo.tick) :
    aMaquinaTM2.step (cfg .andarTicks v e rest t d sa)
      = some (cfg .andarBits (v.1, v.2.1, false) e rest t d sa) := by
  simp only [aMaquinaTM2, Turing.FinTM2.step, Turing.TM2.step, oPrograma, Turing.TM2.stepAux, cfg, cfgStacks]
  simp only [show (rest.head? = some Simbolo.tick) ↔ False from by simp [ht]]
  rfl

/-- C: o fim dos bits com os ticks pagos, por rfl puro. -/
theorem sondaC (v : Estado) (e rest d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .andarBits v e rest [] d sa)
      = some (cfg .lerBitAtual (v.1, v.2.1, true) e rest [] d sa) := by
  simp only [aMaquinaTM2, Turing.FinTM2.step, Turing.TM2.step, oPrograma, Turing.TM2.stepAux, cfg, cfgStacks,
    List.head?_nil]
  rfl

end TGLExt.SondaPassos
