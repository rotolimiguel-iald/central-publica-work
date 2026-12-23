import TGLExt.Fronteira418.NegativosCopia

/-!
# Comparação destrutiva dos restos `r` e `s`
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- Registradores produzidos pelos quatro casos da comparação. -/
def cmpSame (r s : ℕ) : Bool := decide (s < r)
def cmpTest (r s : ℕ) : Bool := decide (r < s)

/-- Excedentes depois do primeiro lado vazio. -/
def cmpLeft (r s : ℕ) : List Unit := if s < r then List.replicate (r - s - 1) () else []
def cmpRight (r s : ℕ) : List Unit := if r < s then List.replicate (s - r - 1) () else []

/-- O destino é emissão exatamente quando as quantidades coincidem. -/
def cmpDestino (r s : ℕ) : NegLabel := if r = s then .emiteU0 else .descartaU

/-- Duas transições por rodada, inclusive a última. -/
def cmpSteps : ℕ → ℕ → ℕ
  | 0, _ => 2
  | _ + 1, 0 => 2
  | r + 1, s + 1 => cmpSteps r s + 2

/-- A comparação preserva a fita, os índices e a saída, consumindo apenas os restos. -/
def comparaNeg_run (r s : ℕ) (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v cu cv base tmp tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .cmpU cur test same input output u v (List.replicate r ()) (List.replicate s ())
        cu cv base tmp tmp2)
      (some (negCfg (cmpDestino r s) cur (cmpTest r s) (cmpSame r s) input output u v
        (cmpLeft r s) (cmpRight r s) cu cv base tmp tmp2)) (cmpSteps r s) := by
  induction r generalizing s test same input output with
  | zero =>
      cases s with
      | zero =>
          exact negRun (by
            simp [negTick, negCfg, negM, negTest, negSame, cmpDestino, cmpTest,
              cmpSame, cmpLeft, cmpRight, cmpSteps, Turing.TM2.step,
              Turing.TM2.stepAux, flip])
      | succ s =>
          exact negRun (by
            simp [negTick, negCfg, negM, negTest, negSame, cmpDestino, cmpTest,
              cmpSame, cmpLeft, cmpRight, cmpSteps, Turing.TM2.step,
              Turing.TM2.stepAux, flip, List.replicate_succ]
            funext k
            cases k <;> rfl)
  | succ r ih =>
      cases s with
      | zero =>
          exact negRun (by
            simp [negTick, negCfg, negM, negTest, negSame, cmpDestino, cmpTest,
              cmpSame, cmpLeft, cmpRight, cmpSteps, Turing.TM2.step,
              Turing.TM2.stepAux, flip, List.replicate_succ]
            funext k
            cases k <;> rfl)
      | succ s =>
          let h1 := negRun (a := negCfg .cmpU cur test same input output u v
              (List.replicate (r + 1) ()) (List.replicate (s + 1) ()) cu cv base tmp tmp2)
            (b := negCfg .cmpV cur true same input output u v (List.replicate r ())
              (List.replicate (s + 1) ()) cu cv base tmp tmp2) (n := 1) (by
              rw [List.replicate_succ]
              simp [negTick, negCfg, negM, negTest, Turing.TM2.step,
                Turing.TM2.stepAux, flip]
              funext k
              cases k <;> rfl)
          let h2 := negRun (a := negCfg .cmpV cur true same input output u v
              (List.replicate r ()) (List.replicate (s + 1) ()) cu cv base tmp tmp2)
            (b := negCfg .cmpU cur true true input output u v (List.replicate r ())
              (List.replicate s ()) cu cv base tmp tmp2) (n := 1) (by
              rw [List.replicate_succ]
              simp [negTick, negCfg, negM, negSame, Turing.TM2.step,
                Turing.TM2.stepAux, flip]
              funext k
              cases k <;> rfl)
          let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _
            (EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2)
            (ih s true true input output)
          simpa [cmpSteps, cmpDestino, cmpTest, cmpSame, cmpLeft, cmpRight] using full

end Fronteira418

#print axioms Fronteira418.comparaNeg_run
