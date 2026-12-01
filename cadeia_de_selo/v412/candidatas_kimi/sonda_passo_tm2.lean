import AVerificadoraTM2

set_option autoImplicit false
set_option maxHeartbeats 800000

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

theorem stkDe_update_entrada (e e' f t c r : List Simbolo) (out : List Bool) :
    Function.update (stkDe e f t c r out) PV.entrada e' = stkDe e' f t c r out := by
  funext k
  cases k <;> rfl

theorem stkDe_update_formula (e f f' t c r : List Simbolo) (out : List Bool) :
    Function.update (stkDe e f t c r out) PV.formula f' = stkDe e f' t c r out := by
  funext k
  cases k <;> rfl

theorem stkDe_update_testemunha (e f t t' c r : List Simbolo) (out : List Bool) :
    Function.update (stkDe e f t c r out) PV.testemunha t' = stkDe e f t' c r out := by
  funext k
  cases k <;> rfl

theorem stkDe_update_contagem (e f t c c' r : List Simbolo) (out : List Bool) :
    Function.update (stkDe e f t c r out) PV.contagem c' = stkDe e f t c' r out := by
  funext k
  cases k <;> rfl

theorem stkDe_update_restaura (e f t c r r' : List Simbolo) (out : List Bool) :
    Function.update (stkDe e f t c r out) PV.restaura r' = stkDe e f t c r' out := by
  funext k
  cases k <;> rfl

example (v : EstadoV) (p t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.copiaEntrada) v [] p t c r out)
      = some (aConfig (some Fase.colheTestemunha) { v with lido := none } [] p t c r out) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aVerificadora, Turing.TM2.stepAux, aConfig, stkDe, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

example (v : EstadoV) (p t c r : List Simbolo) (out : List Bool) (s₀ : Simbolo) (w' : List Simbolo) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.copiaEntrada) v (s₀ :: w') p t c r out)
      = some (aConfig (some Fase.copiaEntrada) { v with lido := some s₀ } w' (s₀ :: p) t c r out) := by
  simp only [Turing.FinTM2.step, Turing.TM2.step, aVerificadora, Turing.TM2.stepAux, aConfig, stkDe, stkDe_update_entrada, stkDe_update_formula, List.head?_nil, List.tail_nil, Option.isSome_none, Option.isSome_some, Option.getD_none, Option.getD_some]
  rfl
