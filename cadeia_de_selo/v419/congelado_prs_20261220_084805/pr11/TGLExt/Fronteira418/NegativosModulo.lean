import TGLExt.Fronteira418.NegativosCopia

/-!
# Incremento modular `modU` sem envolvente
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- O caminho sem envolvente usa cinco transições. -/
def modU_sem_envolvente (r b : ℕ) (h : r + 1 < b)
    (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v rv cv tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg (.modU .inicio) cur test same input output u v
        (List.replicate r ()) rv (List.replicate (b - r) ()) cv (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaU cur true same input output u v
        (List.replicate (r + 1) ()) rv (List.replicate (b - (r + 1)) ()) cv
        (List.replicate b ()) [] tmp2)) 5 := by
  have hc : b - r = (b - (r + 1)) + 1 := by omega
  have hc2 : b - (r + 1) = (b - (r + 1) - 1) + 1 := by omega
  rw [hc, hc2]
  let c0 := negCfg (.modU .inicio) cur test same input output u v
    (List.replicate r ()) rv (() :: () :: List.replicate (b - (r + 1) - 1) ()) cv
    (List.replicate b ()) [] tmp2
  let c1 := negCfg (.modU .decide) cur test same input output u v
    (List.replicate (r + 1) ()) rv (() :: () :: List.replicate (b - (r + 1) - 1) ()) cv
    (List.replicate b ()) [] tmp2
  let c2 := negCfg (.modU .decideWrap) cur true same input output u v
    (List.replicate (r + 1) ()) rv (() :: List.replicate (b - (r + 1) - 1) ()) cv
    (List.replicate b ()) [] tmp2
  let c3 := negCfg (.modU .incDepois) cur true same input output u v
    (List.replicate (r + 1) ()) rv (List.replicate (b - (r + 1) - 1) ()) cv
    (List.replicate b ()) [] tmp2
  let c4 := negCfg (.modU .pronto) cur true same input output u v
    (List.replicate (r + 1) ()) rv (() :: List.replicate (b - (r + 1) - 1) ()) cv
    (List.replicate b ()) [] tmp2
  let h1 := negRun (a := c0) (b := c1) (n := 1) (by
    simp [c0, c1, negTick, negCfg, negM, negM.modUStmt, Turing.TM2.step, Turing.TM2.stepAux, flip,
      List.replicate_succ]
    funext k
    cases k <;> rfl)
  let h2 := negRun (a := c1) (b := c2) (n := 1) (by
    simp [c1, c2, negTick, negCfg, negM, negM.modUStmt, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
    funext k
    cases k <;> rfl)
  let h3 := negRun (a := c2) (b := c3) (n := 1) (by
    simp [c2, c3, negTick, negCfg, negM, negM.modUStmt, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
    funext k
    cases k <;> rfl)
  let h4 := negRun (a := c3) (b := c4) (n := 1) (by
    simp [c3, c4, negTick, negCfg, negM, negM.modUStmt, Turing.TM2.step, Turing.TM2.stepAux, flip]
    funext k
    cases k <;> rfl)
  let h5 := negRun (a := c4) (b := negCfg .esperaU cur true same input output u v
      (List.replicate (r + 1) ()) rv (() :: List.replicate (b - (r + 1) - 1) ()) cv
      (List.replicate b ()) [] tmp2) (n := 1) (by rfl)
  let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
    (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
      (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
        (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2) h3) h4) h5
  simpa [c0, List.replicate_succ] using full

/-- Custo de limpar o resíduo no envolvente. -/
def limpaResUSteps (q : ℕ) := q + 1

/-- Limpeza de `resU`, antes de copiar a base. -/
def limpaResModU_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v rv cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg (.modU .limpaRes) cur test same input output u v (List.replicate q ()) rv [] cv base tmp tmp2)
        (some (negCfg (.modU .copiaBase) cur false same input output u v [] rv [] cv base tmp tmp2))
        (limpaResUSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v rv cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negM.modUStmt, negTest, limpaResUSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v rv cv base tmp tmp2
      let hone := negRun (a := negCfg (.modU .limpaRes) cur test same input output u v
          (List.replicate (q + 1) ()) rv [] cv base tmp tmp2)
        (b := negCfg (.modU .limpaRes) cur true same input output u v (List.replicate q ()) rv [] cv base tmp tmp2)
        (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negM.modUStmt, negTest,
            Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v rv cv base tmp tmp2)
      simpa [limpaResUSteps] using full

/-- Custo da cópia da base no envolvente de `modU`. -/
def copiaModUSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => copiaModUSteps q + 3

/-- Copiar a base para `cntU` dentro de `modU`. -/
def copiaModU_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v rv cu cv tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg (.modU .copiaBase) cur test same input output u v [] rv cu cv
          (List.replicate q ()) tmp tmp2)
        (some (negCfg (.modU .restauraBase) cur false same input output u v [] rv
          (List.replicate q () ++ cu) cv [] (List.replicate q () ++ tmp) tmp2))
        (copiaModUSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v rv cu cv tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negM.modUStmt, negTest, copiaModUSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v rv cu cv tmp tmp2
      let h1 := negRun (a := negCfg (.modU .copiaBase) cur test same input output u v [] rv cu cv
          (List.replicate (q + 1) ()) tmp tmp2)
        (b := negCfg (.modU .guardaBase) cur true same input output u v [] rv cu cv
          (List.replicate q ()) tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negM.modUStmt, negTest,
            Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg (.modU .guardaBase) cur true same input output u v [] rv cu cv
          (List.replicate q ()) tmp tmp2)
        (b := negCfg (.modU .incConta) cur true same input output u v [] rv cu cv
          (List.replicate q ()) (() :: tmp) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, negM.modUStmt, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h3 := negRun (a := negCfg (.modU .incConta) cur true same input output u v [] rv cu cv
          (List.replicate q ()) (() :: tmp) tmp2)
        (b := negCfg (.modU .copiaBase) cur true same input output u v [] rv (() :: cu) cv
          (List.replicate q ()) (() :: tmp) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, negM.modUStmt, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let hrec := ih cur true same input output u v rv (() :: cu) cv (() :: tmp) tmp2
      let h12 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
      let h123 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h12 h3
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h123 hrec
      simpa [copiaModUSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo de restaurar a base no envolvente de `modU`. -/
def restauraModUSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => restauraModUSteps q + 2

/-- Restaurar a base e chegar ao rótulo `modU.pronto`. -/
def restauraModU_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v rv cu cv base tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg (.modU .restauraBase) cur test same input output u v [] rv cu cv base
          (List.replicate q ()) tmp2)
        (some (negCfg (.modU .pronto) cur false same input output u v [] rv cu cv
          (List.replicate q () ++ base) [] tmp2))
        (restauraModUSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v rv cu cv base tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negM.modUStmt, negTest, restauraModUSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v rv cu cv base tmp2
      let h1 := negRun (a := negCfg (.modU .restauraBase) cur test same input output u v [] rv cu cv
          base (List.replicate (q + 1) ()) tmp2)
        (b := negCfg (.modU .incBase) cur true same input output u v [] rv cu cv base
          (List.replicate q ()) tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negM.modUStmt, negTest,
            Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg (.modU .incBase) cur true same input output u v [] rv cu cv
          base (List.replicate q ()) tmp2)
        (b := negCfg (.modU .restauraBase) cur true same input output u v [] rv cu cv
          (() :: base) (List.replicate q ()) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, negM.modUStmt, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let hrec := ih cur true same input output u v rv cu cv (() :: base) tmp2
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
        (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2) hrec
      simpa [restauraModUSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo exato do envolvente, na ordem de composição. -/
def modUEnvSteps (b : ℕ) :=
  1 + (restauraModUSteps b + (copiaModUSteps b + (limpaResUSteps b + 3)))

/-- No envolvente, o resíduo vai a zero e a contagem regressiva volta a `b`. -/
def modU_envolvente (r b : ℕ) (h : r + 1 = b)
    (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v rv cv tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg (.modU .inicio) cur test same input output u v
        (List.replicate r ()) rv (List.replicate (b - r) ()) cv (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaU cur false same input output u v [] rv
        (List.replicate b ()) cv (List.replicate b ()) [] tmp2)) (modUEnvSteps b) := by
  subst b
  have hr : r + 1 - r = 1 := by omega
  rw [hr]
  let c0 := negCfg (.modU .inicio) cur test same input output u v
    (List.replicate r ()) rv [()] cv (List.replicate (r + 1) ()) [] tmp2
  let c1 := negCfg (.modU .limpaRes) cur false same input output u v
    (List.replicate (r + 1) ()) rv [] cv (List.replicate (r + 1) ()) [] tmp2
  let c2 := negCfg (.modU .copiaBase) cur false same input output u v [] rv [] cv
    (List.replicate (r + 1) ()) [] tmp2
  let c3 := negCfg (.modU .restauraBase) cur false same input output u v [] rv
    (List.replicate (r + 1) ()) cv [] (List.replicate (r + 1) ()) tmp2
  let c4 := negCfg .esperaU cur false same input output u v [] rv
    (List.replicate (r + 1) ()) cv (List.replicate (r + 1) ()) [] tmp2
  let hpre := negRun (a := c0) (b := c1) (n := 3) (by
    simp [c0, c1, negTick, negCfg, negM, negM.modUStmt, negTest,
      Turing.TM2.step, Turing.TM2.stepAux, flip, List.replicate_succ]
    funext k
    cases k <;> rfl)
  let hclear := limpaResModU_run (r + 1) cur false same input output u v rv cv
    (List.replicate (r + 1) ()) [] tmp2
  let hcopy := copiaModU_run (r + 1) cur false same input output u v rv [] cv [] tmp2
  let hrestore := restauraModU_run (r + 1) cur false same input output u v rv
    (List.replicate (r + 1) ()) cv [] tmp2
  let hpronto := negRun (a := negCfg (.modU .pronto) cur false same input output u v [] rv
      (List.replicate (r + 1) ()) cv (List.replicate (r + 1) ()) [] tmp2)
    (b := c4) (n := 1) (by rfl)
  simp only [List.append_nil] at hcopy hrestore
  let h1 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hpre hclear
  let h2 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 hcopy
  let h3 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h2 hrestore
  let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h3 hpronto
  simpa [modUEnvSteps, c0, c4, List.append_nil] using full

end Fronteira418

#print axioms Fronteira418.modU_sem_envolvente
