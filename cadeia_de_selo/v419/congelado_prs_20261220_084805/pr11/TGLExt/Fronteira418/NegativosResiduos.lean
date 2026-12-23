import TGLExt.Fronteira418.NegativosEmissao

/-!
# Limpeza dos resíduos e reposição depois de emitir ou descartar
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- Custo de drenar uma lista qualquer de resíduos de `u`. -/
def limpaResiduoUSteps (ru : List Unit) := ru.length + 1

/-- Drenagem de `resU`, terminando na drenagem de `resV`. -/
def limpaResiduoU_run :
    ∀ (ru : List Unit) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v rv cu cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .limpaResiduoU cur test same input output u v ru rv cu cv base tmp tmp2)
        (some (negCfg .limpaResiduoV cur false same input output u v [] rv cu cv base tmp tmp2))
        (limpaResiduoUSteps ru) := by
  intro ru
  induction ru with
  | nil =>
      intro cur test same input output u v rv cu cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, limpaResiduoUSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | cons x ru ih =>
      intro cur test same input output u v rv cu cv base tmp tmp2
      let hone := negRun (a := negCfg .limpaResiduoU cur test same input output u v
          (x :: ru) rv cu cv base tmp tmp2)
        (b := negCfg .limpaResiduoU cur true same input output u v ru rv cu cv base tmp tmp2)
        (n := 1) (by
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v rv cu cv base tmp tmp2)
      simpa [limpaResiduoUSteps] using full

/-- Custo de drenar uma lista qualquer de resíduos de `v`. -/
def limpaResiduoVSteps (rv : List Unit) := rv.length + 1

/-- Drenagem de `resV`, terminando na reposição dos contadores. -/
def limpaResiduoV_run :
    ∀ (rv : List Unit) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru cu cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .limpaResiduoV cur test same input output u v ru rv cu cv base tmp tmp2)
        (some (negCfg .limpaCntU cur false same input output u v ru [] cu cv base tmp tmp2))
        (limpaResiduoVSteps rv) := by
  intro rv
  induction rv with
  | nil =>
      intro cur test same input output u v ru cu cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, limpaResiduoVSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | cons x rv ih =>
      intro cur test same input output u v ru cu cv base tmp tmp2
      let hone := negRun (a := negCfg .limpaResiduoV cur test same input output u v ru
          (x :: rv) cu cv base tmp tmp2)
        (b := negCfg .limpaResiduoV cur true same input output u v ru rv cu cv base tmp tmp2)
        (n := 1) (by
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v ru cu cv base tmp tmp2)
      simpa [limpaResiduoVSteps] using full

/-- Tempo da emissão seguida da reposição, na ordem produzida por `trans`. -/
def emissaoResetSteps (u v qu qv b : ℕ) := resetSteps qu qv b + emiteNegSteps u v

/-- O ramo afirmativo emite a cláusula e volta a esperar o próximo par. -/
def emissaoReset_run (u v qu qv b : ℕ) (cur : Option NegSym) (same : Bool)
    (input : List NegSym) (output : List Simbolo) (tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .emiteU0 cur false same input output (List.replicate u ()) (List.replicate v ())
        [] [] (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaU cur false same input
        ((codificaClausula [(u, false), (v, false)]).reverse ++ output) [] [] [] []
        (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] tmp2))
      (emissaoResetSteps u v qu qv b) := by
  let h1 := emiteNeg_run u v cur same input output (List.replicate qu ()) (List.replicate qv ())
    (List.replicate b ()) [] tmp2
  let h2 := reset_run qu qv b cur false same input
    ((codificaClausula [(u, false), (v, false)]).reverse ++ output) [] [] [] [] tmp2
  exact EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2

/-- Tempo do descarte, das limpezas e da reposição, na ordem de `trans`. -/
def descarteSteps (u v qu qv : ℕ) (ru rv : List Unit) (b : ℕ) :=
  resetSteps qu qv b + (limpaResiduoVSteps rv +
    (limpaResiduoUSteps ru + ((v + 1) + (u + 1))))

/-- O ramo negativo não emite, limpa os excedentes e repõe os contadores. -/
def descarte_run (u v qu qv b : ℕ) (ru rv : List Unit) (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo) (tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .descartaU cur test same input output (List.replicate u ()) (List.replicate v ())
        ru rv (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaU cur false same input output [] [] [] []
        (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] tmp2))
      (descarteSteps u v qu qv ru rv b) := by
  let h1 := descartaU_run u cur test same input output (List.replicate v ()) ru rv
    (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2
  let h2 := descartaV_run v cur false same input output [] ru rv
    (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2
  let h3 := limpaResiduoU_run ru cur false same input output [] [] rv
    (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2
  let h4 := limpaResiduoV_run rv cur false same input output [] [] []
    (List.replicate qu ()) (List.replicate qv ()) (List.replicate b ()) [] tmp2
  let h5 := reset_run qu qv b cur false same input output [] [] [] [] tmp2
  let h12 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
  let h123 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h12 h3
  let h1234 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h123 h4
  exact EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1234 h5

end Fronteira418

#print axioms Fronteira418.limpaResiduoU_run
#print axioms Fronteira418.limpaResiduoV_run
#print axioms Fronteira418.emissaoReset_run
#print axioms Fronteira418.descarte_run
