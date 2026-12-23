import TGLExt.Fronteira418.NegativosModulo

/-!
# Leitura modular da primeira componente de um par
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- Resto obtido depois de `q` incrementos modulares a partir de `r`. -/
def restoNeg (b r : ℕ) : ℕ → ℕ
  | 0 => r
  | q + 1 => restoNeg b ((r + 1) % b) q

/-- Estado de teste deixado pela leitura de `u`. -/
def leituraUTest (b r : ℕ) : ℕ → Bool → Bool
  | 0, test => test
  | q + 1, _test => leituraUTest b ((r + 1) % b) q (decide (r + 1 < b))

/-- Custo de um tick de `u`, incluindo sua leitura e carga no índice. -/
def modUTickSteps (r b : ℕ) :=
  if r + 1 < b then 5 + 2 else modUEnvSteps b + 2

/-- Um tick acrescenta uma unidade ao índice e avança o resíduo módulo `b`. -/
def modUTick_run (r b : ℕ) (hr : r < b) (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v rv cv tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .esperaU cur test same (.tick :: input) output u v (List.replicate r ()) rv
        (List.replicate (b - r) ()) cv (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaU (some .tick) (decide (r + 1 < b)) same input output (() :: u) v
        (List.replicate ((r + 1) % b) ()) rv (List.replicate (b - (r + 1) % b) ()) cv
        (List.replicate b ()) [] tmp2)) (modUTickSteps r b) := by
  let hpre := negRun (a := negCfg .esperaU cur test same (.tick :: input) output u v
      (List.replicate r ()) rv (List.replicate (b - r) ()) cv (List.replicate b ()) [] tmp2)
    (b := negCfg (.modU .inicio) (some .tick) test same input output (() :: u) v
      (List.replicate r ()) rv (List.replicate (b - r) ()) cv (List.replicate b ()) [] tmp2)
    (n := 2) (by
      simp [negTick, negCfg, negM, negInput, Turing.TM2.step, Turing.TM2.stepAux, flip]
      funext k
      cases k <;> rfl)
  by_cases h : r + 1 < b
  · let hm := modU_sem_envolvente r b h (some .tick) test same input output (() :: u) v rv cv tmp2
    let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hpre hm
    simpa [modUTickSteps, h, Nat.mod_eq_of_lt h] using full
  · have heq : r + 1 = b := by omega
    let hm := modU_envolvente r b heq (some .tick) test same input output (() :: u) v rv cv tmp2
    let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hpre hm
    simpa [modUTickSteps, h, heq] using full

/-- Custo de ler `q` ticks de `u` e o separador que os termina. -/
def leituraUSteps (b r : ℕ) : ℕ → ℕ
  | 0 => 1
  | q + 1 => leituraUSteps b ((r + 1) % b) q + modUTickSteps r b

/-- A leitura de `u` conserva os demais bancos e entrega o controle a `esperaV`. -/
def leituraU_run (b : ℕ) (hb : 0 < b) :
    ∀ (q r : ℕ), r < b → ∀ (cur : Option NegSym) (test same : Bool)
      (rest : List NegSym) (output : List Simbolo) (u v rv cv tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .esperaU cur test same (List.replicate q .tick ++ .sep :: rest) output u v
          (List.replicate r ()) rv (List.replicate (b - r) ()) cv (List.replicate b ()) [] tmp2)
        (some (negCfg .esperaV (some .sep) (leituraUTest b r q test) same rest output
          (List.replicate q () ++ u) v (List.replicate (restoNeg b r q) ()) rv
          (List.replicate (b - restoNeg b r q) ()) cv (List.replicate b ()) [] tmp2))
        (leituraUSteps b r q) := by
  intro q
  induction q with
  | zero =>
      intro r hr cur test same rest output u v rv cv tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negInput, restoNeg, leituraUTest, leituraUSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip]
        funext k
        cases k <;> rfl)
  | succ q ih =>
      intro r hr cur test same rest output u v rv cv tmp2
      let h1 := modUTick_run r b hr cur test same (List.replicate q .tick ++ .sep :: rest)
        output u v rv cv tmp2
      let h2 := ih ((r + 1) % b) (Nat.mod_lt _ hb) (some .tick) (decide (r + 1 < b)) same
        rest output (() :: u) v rv cv tmp2
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
      simpa [restoNeg, leituraUTest, leituraUSteps, List.replicate_succ,
        List.append_assoc, replicate_cons_normalize] using full

end Fronteira418

#print axioms Fronteira418.modUTick_run
#print axioms Fronteira418.leituraU_run
