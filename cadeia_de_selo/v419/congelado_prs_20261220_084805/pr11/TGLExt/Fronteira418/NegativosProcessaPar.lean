import TGLExt.Fronteira418.NegativosResiduos

/-!
# Comparação e destino de um par de índices
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- A cláusula entra na saída exatamente quando os dois restos coincidem. -/
def saidaPar (r s u v : ℕ) (output : List Simbolo) : List Simbolo :=
  if r = s then (codificaClausula [(u, false), (v, false)]).reverse ++ output else output

/-- Custo da comparação seguida do destino correspondente. -/
def processaParSteps (r s u v qu qv b : ℕ) : ℕ :=
  if r = s then emissaoResetSteps u v qu qv b + cmpSteps r s
  else descarteSteps u v qu qv (cmpLeft r s) (cmpRight r s) b + cmpSteps r s

/-- Um par termina com os índices e resíduos consumidos e os contadores repostos. -/
def processaPar_run (r s u v qu qv b : ℕ) (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo) (tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .cmpU cur test same input output (List.replicate u ()) (List.replicate v ())
        (List.replicate r ()) (List.replicate s ()) (List.replicate qu ()) (List.replicate qv ())
        (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaU cur false (cmpSame r s) input (saidaPar r s u v output)
        [] [] [] [] (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] tmp2))
      (processaParSteps r s u v qu qv b) := by
  by_cases hrs : r = s
  · subst s
    let h1 : EvalsToInTime (Turing.TM2.step negM)
        (negCfg .cmpU cur test same input output (List.replicate u ()) (List.replicate v ())
          (List.replicate r ()) (List.replicate r ()) (List.replicate qu ()) (List.replicate qv ())
          (List.replicate b ()) [] tmp2)
        (some (negCfg .emiteU0 cur false false input output (List.replicate u ())
          (List.replicate v ()) [] [] (List.replicate qu ()) (List.replicate qv ())
          (List.replicate b ()) [] tmp2)) (cmpSteps r r) := by
      simpa [cmpDestino, cmpTest, cmpSame, cmpLeft, cmpRight] using
        (comparaNeg_run r r cur test same input output (List.replicate u ()) (List.replicate v ())
          (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2)
    let h2 := emissaoReset_run u v qu qv b cur false input output tmp2
    let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
    simpa [processaParSteps, saidaPar, cmpSame] using full
  · let h1 : EvalsToInTime (Turing.TM2.step negM)
        (negCfg .cmpU cur test same input output (List.replicate u ()) (List.replicate v ())
          (List.replicate r ()) (List.replicate s ()) (List.replicate qu ()) (List.replicate qv ())
          (List.replicate b ()) [] tmp2)
        (some (negCfg .descartaU cur (cmpTest r s) (cmpSame r s) input output
          (List.replicate u ()) (List.replicate v ()) (cmpLeft r s) (cmpRight r s)
          (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2))
        (cmpSteps r s) := by
      simpa [cmpDestino, hrs] using
        (comparaNeg_run r s cur test same input output (List.replicate u ()) (List.replicate v ())
          (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2)
    let h2 := descarte_run u v qu qv b (cmpLeft r s) (cmpRight r s) cur (cmpTest r s) (cmpSame r s)
      input output tmp2
    let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
    simpa [processaParSteps, saidaPar, hrs] using full

end Fronteira418

#print axioms Fronteira418.processaPar_run
