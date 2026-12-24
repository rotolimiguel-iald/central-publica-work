import TGLExt.TetelestaiStop
import TGLExt.PonteCookLevin
import TGLExt.ATetelestaiNaTM2

set_option autoImplicit false

/-!
# R como memória do tempo e fase de retorno

A memória é a partição da fórmula em cada tempo. O retorno lê essa memória no
`stopTime` e escreve um bit. A correção usa `stop_decides`; nenhuma cota de
produção da memória em TM2 é afirmada.
-/

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.TetelestaiStop
open TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

/-- A memória temporal da fórmula: `Z(t) = Σ_x exp (-t·custo(x))`. -/
noncomputable def memoriaDoTempo (f : FormulaCrua) (t : ℝ) : ℝ :=
  particao (custoCNF (paraCNF f)) t

/-- A fase de retorno: ler a memória no tempo de parada e escrever `1 ≤ Z`. -/
noncomputable def faseDeRetorno (β δ : ℝ) (f : FormulaCrua) : Bool :=
  decide (1 ≤ memoriaDoTempo f (stopTime (nomesDaFita f) β δ))

/-- O bit do retorno é exatamente o sentido da fórmula, sem usar a promessa. -/
theorem faseDeRetorno_eq_sat {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (f : FormulaCrua) :
    faseDeRetorno β δ f = true ↔ SATcru f := by
  unfold faseDeRetorno memoriaDoTempo
  rw [decide_eq_true_eq, ← stop_decides (nomesDaFita f) hβ0 hβhalf hδ (paraCNF f),
    sat_cru_sse_sat]

end Fronteira418

#print axioms Fronteira418.faseDeRetorno_eq_sat
