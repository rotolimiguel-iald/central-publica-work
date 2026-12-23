import TGLExt.Fronteira418.NegativosModulo

/-!
# Incremento modular `modV`, com `cntU` preservado
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- O caminho sem envolvente usa cinco transições. -/
def modV_sem_envolvente (r b : ℕ) (h : r + 1 < b)
    (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v ru cu tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg (.modV .inicio) cur test same input output u v
        ru (List.replicate r ()) cu (List.replicate (b - r) ()) (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaV cur true same input output u v
        ru (List.replicate (r + 1) ()) cu (List.replicate (b - (r + 1)) ())
        (List.replicate b ()) [] tmp2)) 5 := by
  have hc : b - r = (b - (r + 1)) + 1 := by omega
  have hc2 : b - (r + 1) = (b - (r + 1) - 1) + 1 := by omega
  rw [hc, hc2]
  let c0 := negCfg (.modV .inicio) cur test same input output u v
    ru (List.replicate r ()) cu (() :: () :: List.replicate (b - (r + 1) - 1) ())
    (List.replicate b ()) [] tmp2
  let c1 := negCfg (.modV .decide) cur test same input output u v
    ru (List.replicate (r + 1) ()) cu (() :: () :: List.replicate (b - (r + 1) - 1) ())
    (List.replicate b ()) [] tmp2
  let c2 := negCfg (.modV .decideWrap) cur true same input output u v
    ru (List.replicate (r + 1) ()) cu (() :: List.replicate (b - (r + 1) - 1) ())
    (List.replicate b ()) [] tmp2
  let c3 := negCfg (.modV .incDepois) cur true same input output u v
    ru (List.replicate (r + 1) ()) cu (List.replicate (b - (r + 1) - 1) ())
    (List.replicate b ()) [] tmp2
  let c4 := negCfg (.modV .pronto) cur true same input output u v
    ru (List.replicate (r + 1) ()) cu (() :: List.replicate (b - (r + 1) - 1) ())
    (List.replicate b ()) [] tmp2
  let h1 := negRun (a := c0) (b := c1) (n := 1) (by
    simp [c0, c1, negTick, negCfg, negM, negM.modVStmt, Turing.TM2.step, Turing.TM2.stepAux, flip,
      List.replicate_succ]
    funext k
    cases k <;> rfl)
  let h2 := negRun (a := c1) (b := c2) (n := 1) (by
    simp [c1, c2, negTick, negCfg, negM, negM.modVStmt, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
    funext k
    cases k <;> rfl)
  let h3 := negRun (a := c2) (b := c3) (n := 1) (by
    simp [c2, c3, negTick, negCfg, negM, negM.modVStmt, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
    funext k
    cases k <;> rfl)
  let h4 := negRun (a := c3) (b := c4) (n := 1) (by
    simp [c3, c4, negTick, negCfg, negM, negM.modVStmt, Turing.TM2.step, Turing.TM2.stepAux, flip]
    funext k
    cases k <;> rfl)
  let h5 := negRun (a := c4) (b := negCfg .esperaV cur true same input output u v
      ru (List.replicate (r + 1) ()) cu (() :: List.replicate (b - (r + 1) - 1) ())
      (List.replicate b ()) [] tmp2) (n := 1) (by rfl)
  let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
    (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
      (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
        (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2) h3) h4) h5
  simpa [c0, List.replicate_succ] using full

/-- Custo de limpar o resíduo no envolvente. -/
def limpaResVSteps (q : ℕ) := q + 1

/-- Limpeza de `resV`, preservando `cntU`, antes de copiar a base. -/
def limpaResModV_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru cu cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg (.modV .limpaRes) cur test same input output u v ru (List.replicate q ())
          cu cv base tmp tmp2)
        (some (negCfg (.modV .copiaBase) cur false same input output u v ru [] cu cv base tmp tmp2))
        (limpaResVSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru cu cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negM.modVStmt, negTest, limpaResVSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru cu cv base tmp tmp2
      let hone := negRun (a := negCfg (.modV .limpaRes) cur test same input output u v
          ru (List.replicate (q + 1) ()) cu cv base tmp tmp2)
        (b := negCfg (.modV .limpaRes) cur true same input output u v ru (List.replicate q ())
          cu cv base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negM.modVStmt, negTest,
            Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v ru cu cv base tmp tmp2)
      simpa [limpaResVSteps] using full

/-- Custo da cópia da base no envolvente de `modV`. -/
def copiaModVSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => copiaModVSteps q + 3

/-- Copiar a base para `cntV` dentro de `modV`, sem alterar `cntU`. -/
def copiaModV_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru cu cv tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg (.modV .copiaBase) cur test same input output u v ru [] cu cv
          (List.replicate q ()) tmp tmp2)
        (some (negCfg (.modV .restauraBase) cur false same input output u v ru [] cu
          (List.replicate q () ++ cv) [] (List.replicate q () ++ tmp) tmp2))
        (copiaModVSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru cu cv tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negM.modVStmt, negTest, copiaModVSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru cu cv tmp tmp2
      let h1 := negRun (a := negCfg (.modV .copiaBase) cur test same input output u v ru [] cu cv
          (List.replicate (q + 1) ()) tmp tmp2)
        (b := negCfg (.modV .guardaBase) cur true same input output u v ru [] cu cv
          (List.replicate q ()) tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negM.modVStmt, negTest,
            Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg (.modV .guardaBase) cur true same input output u v ru [] cu cv
          (List.replicate q ()) tmp tmp2)
        (b := negCfg (.modV .incConta) cur true same input output u v ru [] cu cv
          (List.replicate q ()) (() :: tmp) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, negM.modVStmt, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h3 := negRun (a := negCfg (.modV .incConta) cur true same input output u v ru [] cu cv
          (List.replicate q ()) (() :: tmp) tmp2)
        (b := negCfg (.modV .copiaBase) cur true same input output u v ru [] cu (() :: cv)
          (List.replicate q ()) (() :: tmp) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, negM.modVStmt, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let hrec := ih cur true same input output u v ru cu (() :: cv) (() :: tmp) tmp2
      let h12 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
      let h123 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h12 h3
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h123 hrec
      simpa [copiaModVSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo de restaurar a base no envolvente de `modV`. -/
def restauraModVSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => restauraModVSteps q + 2

/-- Restaurar a base e chegar ao rótulo `modV.pronto`. -/
def restauraModV_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru cu cv base tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg (.modV .restauraBase) cur test same input output u v ru [] cu cv base
          (List.replicate q ()) tmp2)
        (some (negCfg (.modV .pronto) cur false same input output u v ru [] cu cv
          (List.replicate q () ++ base) [] tmp2))
        (restauraModVSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru cu cv base tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negM.modVStmt, negTest, restauraModVSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru cu cv base tmp2
      let h1 := negRun (a := negCfg (.modV .restauraBase) cur test same input output u v ru [] cu cv
          base (List.replicate (q + 1) ()) tmp2)
        (b := negCfg (.modV .incBase) cur true same input output u v ru [] cu cv base
          (List.replicate q ()) tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negM.modVStmt, negTest,
            Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg (.modV .incBase) cur true same input output u v ru [] cu cv
          base (List.replicate q ()) tmp2)
        (b := negCfg (.modV .restauraBase) cur true same input output u v ru [] cu cv
          (() :: base) (List.replicate q ()) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, negM.modVStmt, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let hrec := ih cur true same input output u v ru cu cv (() :: base) tmp2
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
        (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2) hrec
      simpa [restauraModVSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo exato do envolvente, na ordem de composição. -/
def modVEnvSteps (b : ℕ) :=
  1 + (restauraModVSteps b + (copiaModVSteps b + (limpaResVSteps b + 3)))

/-- No envolvente, `resV` vai a zero e `cntV` volta a `b`, com `cntU` intacto. -/
def modV_envolvente (r b : ℕ) (h : r + 1 = b)
    (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v ru cu tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg (.modV .inicio) cur test same input output u v
        ru (List.replicate r ()) cu (List.replicate (b - r) ()) (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaV cur false same input output u v ru [] cu
        (List.replicate b ()) (List.replicate b ()) [] tmp2)) (modVEnvSteps b) := by
  subst b
  have hr : r + 1 - r = 1 := by omega
  rw [hr]
  let c0 := negCfg (.modV .inicio) cur test same input output u v
    ru (List.replicate r ()) cu [()] (List.replicate (r + 1) ()) [] tmp2
  let c1 := negCfg (.modV .limpaRes) cur false same input output u v
    ru (List.replicate (r + 1) ()) cu [] (List.replicate (r + 1) ()) [] tmp2
  let c2 := negCfg (.modV .copiaBase) cur false same input output u v ru [] cu []
    (List.replicate (r + 1) ()) [] tmp2
  let c3 := negCfg (.modV .restauraBase) cur false same input output u v ru [] cu
    (List.replicate (r + 1) ()) [] (List.replicate (r + 1) ()) tmp2
  let c4 := negCfg .esperaV cur false same input output u v ru [] cu
    (List.replicate (r + 1) ()) (List.replicate (r + 1) ()) [] tmp2
  let hpre := negRun (a := c0) (b := c1) (n := 3) (by
    simp [c0, c1, negTick, negCfg, negM, negM.modVStmt, negTest,
      Turing.TM2.step, Turing.TM2.stepAux, flip, List.replicate_succ]
    funext k
    cases k <;> rfl)
  let hclear := limpaResModV_run (r + 1) cur false same input output u v ru cu []
    (List.replicate (r + 1) ()) [] tmp2
  let hcopy := copiaModV_run (r + 1) cur false same input output u v ru cu [] [] tmp2
  let hrestore := restauraModV_run (r + 1) cur false same input output u v ru cu
    (List.replicate (r + 1) ()) [] tmp2
  let hpronto := negRun (a := negCfg (.modV .pronto) cur false same input output u v ru [] cu
      (List.replicate (r + 1) ()) (List.replicate (r + 1) ()) [] tmp2)
    (b := c4) (n := 1) (by rfl)
  simp only [List.append_nil] at hcopy hrestore
  let h1 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hpre hclear
  let h2 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 hcopy
  let h3 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h2 hrestore
  let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h3 hpronto
  simpa [modVEnvSteps, c0, c4, List.append_nil] using full

end Fronteira418

#print axioms Fronteira418.modV_sem_envolvente
#print axioms Fronteira418.modV_envolvente
