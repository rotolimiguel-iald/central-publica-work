import TGLExt.Fronteira418.NegativosLeituraV
import TGLExt.Fronteira418.NegativosProcessaPar

/-!
# Ciclo completo de um par na máquina modular
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- Um par na fita da máquina modular: `u` ticks, `sep`, `v` ticks, `sep`. -/
def parNegFita (u v : ℕ) : List NegSym :=
  List.replicate u .tick ++ .sep :: (List.replicate v .tick ++ [.sep])

/-- Tempo de ler as duas componentes, comparar os restos e repor os contadores. -/
def cicloParSteps (u v b : ℕ) :=
  processaParSteps (restoNeg b 0 u) (restoNeg b 0 v) u v
    (b - restoNeg b 0 u) (b - restoNeg b 0 v) b +
    (leituraVSteps b 0 v + leituraUSteps b 0 u)

/-- A máquina processa um par inteiro e fica pronta para o par seguinte. -/
def cicloPar_run (u v b : ℕ) (hb : 0 < b) (cur : Option NegSym) (test same : Bool)
    (rest : List NegSym) (output : List Simbolo) (tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .esperaU cur test same (parNegFita u v ++ rest) output [] [] [] []
        (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaU (some .sep) false (cmpSame (restoNeg b 0 u) (restoNeg b 0 v))
        rest (saidaPar (restoNeg b 0 u) (restoNeg b 0 v) u v output) [] [] [] []
        (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] tmp2))
      (cicloParSteps u v b) := by
  let h1 := leituraU_run b hb u 0 hb cur test same
    (List.replicate v .tick ++ .sep :: rest) output [] [] [] (List.replicate b ()) tmp2
  simp only [List.replicate_zero, Nat.sub_zero, List.append_nil] at h1
  let h2 := leituraV_run b hb v 0 hb (some .sep) (leituraUTest b 0 u test) same rest output
    (List.replicate u ()) [] (List.replicate (restoNeg b 0 u) ())
    (List.replicate (b - restoNeg b 0 u) ()) tmp2
  simp only [List.replicate_zero, Nat.sub_zero, List.append_nil] at h2
  let h3 := processaPar_run (restoNeg b 0 u) (restoNeg b 0 v) u v
    (b - restoNeg b 0 u) (b - restoNeg b 0 v) b (some .sep)
    (leituraVTest b 0 v (leituraUTest b 0 u test)) same rest output tmp2
  let h12 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
  let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h12 h3
  simpa [parNegFita, cicloParSteps, List.append_assoc] using full

end Fronteira418

#print axioms Fronteira418.cicloPar_run
