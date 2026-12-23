import TGLExt.Fronteira418.NegativosReset

/-!
# Cópia e restauração da base para o contador `cntU`
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- Custo da cópia de base, na forma da recursão. -/
def copiaCntUSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => copiaCntUSteps q + 3

/-- Copiar a base para `cntU`, acumulando o backup em `tmp`. -/
def copiaCntU_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cu cv tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .copiaCntU cur test same input output u v ru rv cu cv
          (List.replicate q ()) tmp tmp2)
        (some (negCfg .restauraBaseU cur false same input output u v ru rv
          (List.replicate q () ++ cu) cv [] (List.replicate q () ++ tmp) tmp2))
        (copiaCntUSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cu cv tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, copiaCntUSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cu cv tmp tmp2
      let h1 := negRun (a := negCfg .copiaCntU cur test same input output u v ru rv cu cv
          (List.replicate (q + 1) ()) tmp tmp2)
        (b := negCfg .guardaTmpU cur true same input output u v ru rv cu cv
          (List.replicate q ()) tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg .guardaTmpU cur true same input output u v ru rv cu cv
          (List.replicate q ()) tmp tmp2)
        (b := negCfg .incCntU cur true same input output u v ru rv cu cv
          (List.replicate q ()) (() :: tmp) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h3 := negRun (a := negCfg .incCntU cur true same input output u v ru rv cu cv
          (List.replicate q ()) (() :: tmp) tmp2)
        (b := negCfg .copiaCntU cur true same input output u v ru rv (() :: cu) cv
          (List.replicate q ()) (() :: tmp) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let hrec := ih cur true same input output u v ru rv (() :: cu) cv (() :: tmp) tmp2
      let h12 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
      let h123 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h12 h3
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h123 hrec
      simpa [copiaCntUSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo de restaurar a base depois da cópia para `cntU`. -/
def restauraBaseUSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => restauraBaseUSteps q + 2

/-- Restaurar a base e entrar na cópia para `cntV`. -/
def restauraBaseU_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cu cv base tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .restauraBaseU cur test same input output u v ru rv cu cv base
          (List.replicate q ()) tmp2)
        (some (negCfg .copiaCntV cur false same input output u v ru rv cu cv
          (List.replicate q () ++ base) [] tmp2))
        (restauraBaseUSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cu cv base tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, restauraBaseUSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cu cv base tmp2
      let h1 := negRun (a := negCfg .restauraBaseU cur test same input output u v ru rv cu cv
          base (List.replicate (q + 1) ()) tmp2)
        (b := negCfg .incBaseU cur true same input output u v ru rv cu cv base
          (List.replicate q ()) tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg .incBaseU cur true same input output u v ru rv cu cv
          base (List.replicate q ()) tmp2)
        (b := negCfg .restauraBaseU cur true same input output u v ru rv cu cv
          (() :: base) (List.replicate q ()) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let hrec := ih cur true same input output u v ru rv cu cv (() :: base) tmp2
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
        (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2) hrec
      simpa [restauraBaseUSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo da cópia de base para `cntV`. -/
def copiaCntVSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => copiaCntVSteps q + 3

/-- Copiar a base para `cntV`, usando o mesmo backup já drenado. -/
def copiaCntV_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cu cv tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .copiaCntV cur test same input output u v ru rv cu cv
          (List.replicate q ()) tmp tmp2)
        (some (negCfg .restauraBaseV cur false same input output u v ru rv cu
          (List.replicate q () ++ cv) [] (List.replicate q () ++ tmp) tmp2))
        (copiaCntVSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cu cv tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, copiaCntVSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cu cv tmp tmp2
      let h1 := negRun (a := negCfg .copiaCntV cur test same input output u v ru rv cu cv
          (List.replicate (q + 1) ()) tmp tmp2)
        (b := negCfg .guardaTmpV cur true same input output u v ru rv cu cv
          (List.replicate q ()) tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg .guardaTmpV cur true same input output u v ru rv cu cv
          (List.replicate q ()) tmp tmp2)
        (b := negCfg .incCntV cur true same input output u v ru rv cu cv
          (List.replicate q ()) (() :: tmp) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h3 := negRun (a := negCfg .incCntV cur true same input output u v ru rv cu cv
          (List.replicate q ()) (() :: tmp) tmp2)
        (b := negCfg .copiaCntV cur true same input output u v ru rv cu (() :: cv)
          (List.replicate q ()) (() :: tmp) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let hrec := ih cur true same input output u v ru rv cu (() :: cv) (() :: tmp) tmp2
      let h12 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
      let h123 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h12 h3
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h123 hrec
      simpa [copiaCntVSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo de restaurar a base depois da cópia para `cntV`. -/
def restauraBaseVSteps : ℕ → ℕ
  | 0 => 1
  | q + 1 => restauraBaseVSteps q + 2

/-- Restaurar a base e entrar em `esperaU`. -/
def restauraBaseV_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cu cv base tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .restauraBaseV cur test same input output u v ru rv cu cv base
          (List.replicate q ()) tmp2)
        (some (negCfg .esperaU cur false same input output u v ru rv cu cv
          (List.replicate q () ++ base) [] tmp2))
        (restauraBaseVSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cu cv base tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, restauraBaseVSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cu cv base tmp2
      let h1 := negRun (a := negCfg .restauraBaseV cur test same input output u v ru rv cu cv
          base (List.replicate (q + 1) ()) tmp2)
        (b := negCfg .incBaseV cur true same input output u v ru rv cu cv base
          (List.replicate q ()) tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let h2 := negRun (a := negCfg .incBaseV cur true same input output u v ru rv cu cv
          base (List.replicate q ()) tmp2)
        (b := negCfg .restauraBaseV cur true same input output u v ru rv cu cv
          (() :: base) (List.replicate q ()) tmp2) (n := 1) (by
          simp [negTick, negCfg, negM, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let hrec := ih cur true same input output u v ru rv cu cv (() :: base) tmp2
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
        (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2) hrec
      simpa [restauraBaseVSteps, List.replicate_succ', List.append_assoc,
        replicate_cons_normalize] using full

/-- Custo da reposição completa, na ordem produzida por `trans`. -/
def resetSteps (q r b : ℕ) :=
  restauraBaseVSteps b + (copiaCntVSteps b + (restauraBaseUSteps b +
    (copiaCntUSteps b + (limpaCntVSteps r + limpaCntUSteps q))))

/-- Reposição completa dos dois contadores, com a base preservada. -/
def reset_run (q r b : ℕ) (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v ru rv tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .limpaCntU cur test same input output u v ru rv
        (List.replicate q ()) (List.replicate r ()) (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaU cur false same input output u v ru rv
        (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] tmp2))
      (resetSteps q r b) := by
  let h1 := limpaCntU_run q cur test same input output u v ru rv (List.replicate r ())
    (List.replicate b ()) [] tmp2
  let h2 := limpaCntV_run r cur false same input output u v ru rv [] (List.replicate b ()) [] tmp2
  let h3 := by
    simpa only [List.append_nil] using
      (copiaCntU_run b cur false same input output u v ru rv [] [] [] tmp2)
  let h4 := by
    simpa only [List.append_nil] using
      (restauraBaseU_run b cur false same input output u v ru rv (List.replicate b ()) [] [] tmp2)
  let h5 := by
    simpa only [List.append_nil] using
      (copiaCntV_run b cur false same input output u v ru rv (List.replicate b ()) [] [] tmp2)
  let h6 := by
    simpa only [List.append_nil] using
      (restauraBaseV_run b cur false same input output u v ru rv
        (List.replicate b ()) (List.replicate b ()) [] tmp2)
  let h12 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
  let h123 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h12 h3
  let h1234 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h123 h4
  let h12345 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1234 h5
  let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h12345 h6
  simpa [resetSteps] using full

end Fronteira418

#print axioms Fronteira418.copiaCntU_run
#print axioms Fronteira418.restauraBaseU_run
