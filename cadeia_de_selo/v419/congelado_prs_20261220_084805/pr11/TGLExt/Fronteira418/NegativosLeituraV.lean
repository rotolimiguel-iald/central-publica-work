import TGLExt.Fronteira418.NegativosLeituraU
import TGLExt.Fronteira418.NegativosModuloV

/-!
# Leitura modular da segunda componente de um par
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- Estado de teste deixado pela leitura de `v`. -/
def leituraVTest (b r : ℕ) : ℕ → Bool → Bool
  | 0, test => test
  | q + 1, _test => leituraVTest b ((r + 1) % b) q (decide (r + 1 < b))

/-- Custo de um tick de `v`, incluindo sua leitura e carga no índice. -/
def modVTickSteps (r b : ℕ) :=
  if r + 1 < b then 5 + 2 else modVEnvSteps b + 2

/-- Um tick acrescenta uma unidade a `curV` e avança `resV`, sem tocar em `cntU`. -/
def modVTick_run (r b : ℕ) (hr : r < b) (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v ru cu tmp2 : List Unit) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .esperaV cur test same (.tick :: input) output u v ru (List.replicate r ()) cu
        (List.replicate (b - r) ()) (List.replicate b ()) [] tmp2)
      (some (negCfg .esperaV (some .tick) (decide (r + 1 < b)) same input output u (() :: v) ru
        (List.replicate ((r + 1) % b) ()) cu (List.replicate (b - (r + 1) % b) ())
        (List.replicate b ()) [] tmp2)) (modVTickSteps r b) := by
  let hpre := negRun (a := negCfg .esperaV cur test same (.tick :: input) output u v ru
      (List.replicate r ()) cu (List.replicate (b - r) ()) (List.replicate b ()) [] tmp2)
    (b := negCfg (.modV .inicio) (some .tick) test same input output u (() :: v) ru
      (List.replicate r ()) cu (List.replicate (b - r) ()) (List.replicate b ()) [] tmp2)
    (n := 2) (by
      simp [negTick, negCfg, negM, negInput, Turing.TM2.step, Turing.TM2.stepAux, flip]
      funext k
      cases k <;> rfl)
  by_cases h : r + 1 < b
  · let hm := modV_sem_envolvente r b h (some .tick) test same input output u (() :: v) ru cu tmp2
    let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hpre hm
    simpa [modVTickSteps, h, Nat.mod_eq_of_lt h] using full
  · have heq : r + 1 = b := by omega
    let hm := modV_envolvente r b heq (some .tick) test same input output u (() :: v) ru cu tmp2
    let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hpre hm
    simpa [modVTickSteps, h, heq] using full

/-- Custo de ler `q` ticks de `v` e o separador que os termina. -/
def leituraVSteps (b r : ℕ) : ℕ → ℕ
  | 0 => 1
  | q + 1 => leituraVSteps b ((r + 1) % b) q + modVTickSteps r b

/-- A leitura de `v` conserva `resU` e `cntU`, e entrega o controle à comparação. -/
def leituraV_run (b : ℕ) (hb : 0 < b) :
    ∀ (q r : ℕ), r < b → ∀ (cur : Option NegSym) (test same : Bool)
      (rest : List NegSym) (output : List Simbolo) (u v ru cu tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .esperaV cur test same (List.replicate q .tick ++ .sep :: rest) output u v ru
          (List.replicate r ()) cu (List.replicate (b - r) ()) (List.replicate b ()) [] tmp2)
        (some (negCfg .cmpU (some .sep) (leituraVTest b r q test) same rest output u
          (List.replicate q () ++ v) ru (List.replicate (restoNeg b r q) ()) cu
          (List.replicate (b - restoNeg b r q) ()) (List.replicate b ()) [] tmp2))
        (leituraVSteps b r q) := by
  intro q
  induction q with
  | zero =>
      intro r hr cur test same rest output u v ru cu tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negInput, restoNeg, leituraVTest, leituraVSteps,
          Turing.TM2.step, Turing.TM2.stepAux, flip]
        funext k
        cases k <;> rfl)
  | succ q ih =>
      intro r hr cur test same rest output u v ru cu tmp2
      let h1 := modVTick_run r b hr cur test same (List.replicate q .tick ++ .sep :: rest)
        output u v ru cu tmp2
      let h2 := ih ((r + 1) % b) (Nat.mod_lt _ hb) (some .tick) (decide (r + 1 < b)) same
        rest output u (() :: v) ru cu tmp2
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
      simpa [restoNeg, leituraVTest, leituraVSteps, List.replicate_succ,
        List.append_assoc, replicate_cons_normalize] using full

end Fronteira418

#print axioms Fronteira418.modVTick_run
#print axioms Fronteira418.leituraV_run
