import TGLExt.Fronteira418.NegativosTM2

/-!
# Drenagens iniciais da reposição dos negativos
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing
open StateTransition
open TGLExt.APonteAoTM2

/-- Converte uma equação de `negTick` em execução limitada. -/
def negRun {a b : Turing.TM2.Cfg NegΓ NegLabel Negσ} {n : ℕ}
    (h : negTick^[n] (some a) = some b) : EvalsToInTime (Turing.TM2.step negM) a (some b) n :=
  ⟨⟨n, h⟩, le_rfl⟩

/-- Custo de drenar o contador de `u`. -/
def limpaCntUSteps (q : ℕ) := q + 1

/-- Drenagem de `cntU`, sem tocar os demais dados. -/
def limpaCntU_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .limpaCntU cur test same input output u v ru rv (List.replicate q ())
          cv base tmp tmp2)
        (some (negCfg .limpaCntV cur false same input output u v ru rv [] cv base tmp tmp2))
        (limpaCntUSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, limpaCntUSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cv base tmp tmp2
      let hone := negRun (a := negCfg .limpaCntU cur test same input output u v ru rv
          (List.replicate (q + 1) ()) cv base tmp tmp2)
        (b := negCfg .limpaCntU cur true same input output u v ru rv (List.replicate q ())
          cv base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v ru rv cv base tmp tmp2)
      simpa [limpaCntUSteps] using full

/-- Custo de drenar o contador de `v`. -/
def limpaCntVSteps (q : ℕ) := q + 1

/-- Drenagem de `cntV`, terminando na primeira cópia da base. -/
def limpaCntV_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cu base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .limpaCntV cur test same input output u v ru rv cu (List.replicate q ())
          base tmp tmp2)
        (some (negCfg .copiaCntU cur false same input output u v ru rv cu [] base tmp tmp2))
        (limpaCntVSteps q) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cu base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, limpaCntVSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cu base tmp tmp2
      let hone := negRun (a := negCfg .limpaCntV cur test same input output u v ru rv cu
          (List.replicate (q + 1) ()) base tmp tmp2)
        (b := negCfg .limpaCntV cur true same input output u v ru rv cu (List.replicate q ())
          base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v ru rv cu base tmp tmp2)
      simpa [limpaCntVSteps] using full

end Fronteira418

#print axioms Fronteira418.limpaCntU_run
#print axioms Fronteira418.limpaCntV_run
