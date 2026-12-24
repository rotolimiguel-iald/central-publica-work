import TGLExt.IntegralJonesSweep
import TGLExt.TetelestaiStop
import TGLExt.ATetelestaiNaTM2

set_option autoImplicit false

/-!
# A fase de retorno coincide com o avaliador inteiro exato

A carga escolhida é um `stopTime` legítimo. A igualdade fecha a semântica;
nenhuma cota polinomial do avaliador é afirmada.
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

/-- O bit do retorno é exatamente o sentido da fórmula. -/
theorem faseDeRetorno_eq_sat {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (f : FormulaCrua) :
    faseDeRetorno β δ f = true ↔ SATcru f := by
  unfold faseDeRetorno memoriaDoTempo
  rw [decide_eq_true_eq, ← stop_decides (nomesDaFita f) hβ0 hβhalf hδ (paraCNF f),
    sat_cru_sse_sat]

/-- A carga inteira é o `stopTime` com `β = 1/2` e `δ = log 2`. -/
theorem stopTime_eq_carga_inteira (n : ℕ) :
    stopTime n (1 / 2 : ℝ) (Real.log 2) = GoalPNP.ExactReturnInteger.charge n := by
  simp [stopTime, GoalPNP.ExactReturnInteger.charge]
  ring_nf
  simp

/-- O avaliador inteiro exato escreve o mesmo bit da fase de retorno. -/
theorem decideRaw_eq_faseDeRetorno (f : FormulaCrua) :
    GoalPNP.IntegralJonesSweep.decideRaw f =
      faseDeRetorno (1 / 2 : ℝ) (Real.log 2) f := by
  apply Bool.eq_iff_iff.mpr
  rw [GoalPNP.IntegralJonesSweep.output,
    faseDeRetorno_eq_sat (by norm_num) (by norm_num) (Real.log_pos (by norm_num))]
  simp [decideSAT, TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru]

end Fronteira418

#print axioms Fronteira418.stopTime_eq_carga_inteira
#print axioms Fronteira418.decideRaw_eq_faseDeRetorno
