import TGLExt.Fronteira418.NegativosComparacao

/-!
# Emissão e descarte das cláusulas negativas
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- Custo de emitir os ticks de `u`. -/
def emiteULoopSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => emiteULoopSteps q + 2

/-- Emissão de `u`, terminando antes do segundo `litF`. -/
def emiteULoop_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (v ru rv cu cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .emiteU cur test same input output (List.replicate q ()) v ru rv cu cv base tmp tmp2)
        (some (negCfg .emiteV0 cur false same input (List.replicate q .tick ++ output)
          [] v ru rv cu cv base tmp tmp2)) (emiteULoopSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output v ru rv cu cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, emiteULoopSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output v ru rv cu cv base tmp tmp2
      let h1 := negRun (a := negCfg .emiteU cur test same input output (List.replicate (q + 1) ())
          v ru rv cu cv base tmp tmp2)
        (b := negCfg .emiteUTick cur true same input output (List.replicate q ())
          v ru rv cu cv base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg .emiteUTick cur true same input output (List.replicate q ())
          v ru rv cu cv base tmp tmp2)
        (b := negCfg .emiteU cur true same input (.tick :: output) (List.replicate q ())
          v ru rv cu cv base tmp tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
        (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2)
        (ih cur true same input (.tick :: output) v ru rv cu cv base tmp tmp2)
      simpa [emiteULoopSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo de emitir os ticks de `v`. -/
def emiteVLoopSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => emiteVLoopSteps q + 2

/-- Emissão de `v`, terminando antes de `fimC`. -/
def emiteVLoop_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u ru rv cu cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .emiteV cur test same input output u (List.replicate q ()) ru rv cu cv base tmp tmp2)
        (some (negCfg .emiteFim cur false same input (List.replicate q .tick ++ output)
          u [] ru rv cu cv base tmp tmp2)) (emiteVLoopSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u ru rv cu cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, emiteVLoopSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u ru rv cu cv base tmp tmp2
      let h1 := negRun (a := negCfg .emiteV cur test same input output u (List.replicate (q + 1) ())
          ru rv cu cv base tmp tmp2)
        (b := negCfg .emiteVTick cur true same input output u (List.replicate q ())
          ru rv cu cv base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg .emiteVTick cur true same input output u (List.replicate q ())
          ru rv cu cv base tmp tmp2)
        (b := negCfg .emiteV cur true same input (.tick :: output) u (List.replicate q ())
          ru rv cu cv base tmp tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
        (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2)
        (ih cur true same input (.tick :: output) u ru rv cu cv base tmp tmp2)
      simpa [emiteVLoopSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Tempo exato da cláusula completa. -/
def emiteNegSteps (u v : ℕ) :=
  1 + (emiteVLoopSteps v + (1 + (emiteULoopSteps u + 1)))

/-- Emissão da cláusula negativa, com os dois índices consumidos. -/
def emiteNeg_run (u v : ℕ) (cur : Option NegSym) (same : Bool)
    (input : List NegSym) (output : List Simbolo) (cu cv base tmp tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .emiteU0 cur false same input output (List.replicate u ()) (List.replicate v ())
        [] [] cu cv base tmp tmp2)
      (some (negCfg .limpaCntU cur false same input
        ((codificaClausula [(u, false), (v, false)]).reverse ++ output)
        [] [] [] [] cu cv base tmp tmp2)) (emiteNegSteps u v) := by
  let h0 := negRun (a := negCfg .emiteU0 cur false same input output (List.replicate u ())
      (List.replicate v ()) [] [] cu cv base tmp tmp2)
    (b := negCfg .emiteU cur false same input (.litF :: output) (List.replicate u ())
      (List.replicate v ()) [] [] cu cv base tmp tmp2) (n := 1) (by
      simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
      funext k
      cases k <;> rfl)
  let hU := emiteULoop_run u cur false same input (.litF :: output) (List.replicate v ())
    [] [] cu cv base tmp tmp2
  let hV0 := negRun (a := negCfg .emiteV0 cur false same input
      (List.replicate u .tick ++ .litF :: output) [] (List.replicate v ()) [] []
      cu cv base tmp tmp2)
    (b := negCfg .emiteV cur false same input
      (.litF :: (List.replicate u .tick ++ .litF :: output)) [] (List.replicate v ()) [] []
      cu cv base tmp tmp2) (n := 1) (by
      simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
      funext k
      cases k <;> rfl)
  let hV := emiteVLoop_run v cur false same input
    (.litF :: (List.replicate u .tick ++ .litF :: output)) [] [] [] cu cv base tmp tmp2
  let hFim := negRun (a := negCfg .emiteFim cur false same input
      (List.replicate v .tick ++ .litF :: (List.replicate u .tick ++ .litF :: output))
      [] [] [] [] cu cv base tmp tmp2)
    (b := negCfg .limpaCntU cur false same input
      (.fimC :: (List.replicate v .tick ++ .litF ::
        (List.replicate u .tick ++ .litF :: output))) [] [] [] [] cu cv base tmp tmp2)
    (n := 1) (by
      simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
      funext k
      cases k <;> rfl)
  let h1 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h0 hU
  let h2 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 hV0
  let h3 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h2 hV
  let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h3 hFim
  simpa [emiteNegSteps, codificaClausula, codificaLiteral, List.reverse_append,
    List.reverse_replicate, List.append_assoc] using full

/-- Descarte de `u`, sem emissão. -/
def descartaU_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (v ru rv cu cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .descartaU cur test same input output (List.replicate q ()) v ru rv cu cv base tmp tmp2)
        (some (negCfg .descartaV cur false same input output [] v ru rv cu cv base tmp tmp2))
        (q + 1) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output v ru rv cu cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output v ru rv cu cv base tmp tmp2
      let hone := negRun (a := negCfg .descartaU cur test same input output
          (List.replicate (q + 1) ()) v ru rv cu cv base tmp tmp2)
        (b := negCfg .descartaU cur true same input output (List.replicate q ())
          v ru rv cu cv base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output v ru rv cu cv base tmp tmp2)
      simpa using full

/-- Descarte de `v`, chegando à limpeza dos resíduos. -/
def descartaV_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u ru rv cu cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .descartaV cur test same input output u (List.replicate q ()) ru rv cu cv base tmp tmp2)
        (some (negCfg .limpaResiduoU cur false same input output u [] ru rv cu cv base tmp tmp2))
        (q + 1) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u ru rv cu cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u ru rv cu cv base tmp tmp2
      let hone := negRun (a := negCfg .descartaV cur test same input output u
          (List.replicate (q + 1) ()) ru rv cu cv base tmp tmp2)
        (b := negCfg .descartaV cur true same input output u (List.replicate q ())
          ru rv cu cv base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u ru rv cu cv base tmp tmp2)
      simpa using full

end Fronteira418

#print axioms Fronteira418.emiteNeg_run
#print axioms Fronteira418.descartaU_run
#print axioms Fronteira418.descartaV_run
