import AVerificadoraTM2

set_option autoImplicit false
set_option maxHeartbeats 1600000

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 Turing.TM2.Stmt Turing
open TGLExt.AVerificadoraTM2

def stkDe (e f t c r : List Simbolo) (out : List Bool) : ∀ k : PV, List (aVerificadora.Γ k)
  | PV.entrada => e
  | PV.saida => out
  | PV.formula => f
  | PV.testemunha => t
  | PV.contagem => c
  | PV.restaura => r

def aConfig (l : Option Fase) (v : EstadoV) (e f t c r : List Simbolo) (out : List Bool) :
    aVerificadora.Cfg :=
  ⟨l, v, stkDe e f t c r out⟩

example (v : EstadoV) (f' t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.colheTestemunha) v [] (Simbolo.sep :: f') t c r out)
      = some (aConfig (some Fase.inicioClausula) { v with lido := some Simbolo.sep } [] f' t c r out) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aVerificadora, Turing.TM2.stepAux, aConfig, stkDe,
    List.head?_cons]
  congr
  funext k
  cases k <;> rfl
