import TGLExt.Fronteira418.NegativosCorrente
import TGLExt.FinTM2ContratoDoMathlib

/-!
# Finalização canônica da máquina modular dos negativos
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt TGLExt.APonteAoTM2

/-- Configuração final com apenas a pilha pública ocupada. -/
def negHaltCfg (output : List Simbolo) : Turing.TM2.Cfg NegΓ NegLabel Negσ where
  l := none
  var := negInit
  stk := fun
    | .saida => output
    | _ => []

/-- A configuração explícita é a `haltList` exigida pelo Mathlib. -/
theorem neg_haltList (output : List Simbolo) :
    Turing.haltList finTM2_Negativos output = negHaltCfg output := by
  unfold Turing.haltList negHaltCfg
  congr 1
  funext k
  cases k <;> rfl

/-- Drenagem final de `cntU`. -/
def limpaFinalCntU_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cv base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .limpaFinalCntU cur test same input output u v ru rv (List.replicate q ())
          cv base tmp tmp2)
        (some (negCfg .limpaFinalCntV cur false same input output u v ru rv [] cv base tmp tmp2))
        (q + 1) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cv base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cv base tmp tmp2
      let hone := negRun (a := negCfg .limpaFinalCntU cur test same input output u v ru rv
          (List.replicate (q + 1) ()) cv base tmp tmp2)
        (b := negCfg .limpaFinalCntU cur true same input output u v ru rv (List.replicate q ())
          cv base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      simpa using EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v ru rv cv base tmp tmp2)

/-- Drenagem final de `cntV`. -/
def limpaFinalCntV_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cu base tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .limpaFinalCntV cur test same input output u v ru rv cu (List.replicate q ())
          base tmp tmp2)
        (some (negCfg .limpaFinalBase cur false same input output u v ru rv cu [] base tmp tmp2))
        (q + 1) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cu base tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cu base tmp tmp2
      let hone := negRun (a := negCfg .limpaFinalCntV cur test same input output u v ru rv cu
          (List.replicate (q + 1) ()) base tmp tmp2)
        (b := negCfg .limpaFinalCntV cur true same input output u v ru rv cu (List.replicate q ())
          base tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      simpa using EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v ru rv cu base tmp tmp2)

/-- Drenagem final da base. -/
def limpaFinalBase_run :
    ∀ (q : ℕ) (cur : Option NegSym) (test same : Bool)
      (input : List NegSym) (output : List Simbolo)
      (u v ru rv cu cv tmp tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .limpaFinalBase cur test same input output u v ru rv cu cv
          (List.replicate q ()) tmp tmp2)
        (some (negCfg .fim cur false same input output u v ru rv cu cv [] tmp tmp2)) (q + 1) := by
  intro q
  induction q with
  | zero =>
      intro cur test same input output u v ru rv cu cv tmp tmp2
      exact negRun (by
        simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip])
  | succ q ih =>
      intro cur test same input output u v ru rv cu cv tmp tmp2
      let hone := negRun (a := negCfg .limpaFinalBase cur test same input output u v ru rv cu cv
          (List.replicate (q + 1) ()) tmp tmp2)
        (b := negCfg .limpaFinalBase cur true same input output u v ru rv cu cv
          (List.replicate q ()) tmp tmp2) (n := 1) (by
          rw [List.replicate_succ]
          simp [negTick, negCfg, negM, negTest, Turing.TM2.step, Turing.TM2.stepAux, flip]
          funext k
          cases k <;> rfl)
      simpa using EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hone
        (ih cur true same input output u v ru rv cu cv tmp tmp2)

/-- Tempo da finalização, incluindo a restauração do registrador. -/
def finalNegSteps (b : ℕ) := 1 + ((b + 1) + ((b + 1) + ((b + 1) + 3)))

/-- A entrada vazia produz `sep :: fimF :: saída` e termina em `haltList`. -/
def finalNeg_run (b : ℕ) (cur : Option NegSym) (test same : Bool) (output : List Simbolo) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .esperaU cur test same [] output [] [] [] []
        (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] [])
      (some (Turing.haltList finTM2_Negativos (.sep :: .fimF :: output))) (finalNegSteps b) := by
  rw [neg_haltList]
  let hpre := negRun (a := negCfg .esperaU cur test same [] output [] [] [] []
      (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] [])
    (b := negCfg .limpaFinalCntU none test same [] (.sep :: .fimF :: output) [] [] [] []
      (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] []) (n := 3) (by
      simp [negTick, negCfg, negM, negInput, Turing.TM2.step, Turing.TM2.stepAux, flip]
      funext k
      cases k <;> rfl)
  let hU := limpaFinalCntU_run b none test same [] (.sep :: .fimF :: output) [] [] [] []
    (List.replicate b ()) (List.replicate b ()) [] []
  let hV := limpaFinalCntV_run b none false same [] (.sep :: .fimF :: output) [] [] [] [] []
    (List.replicate b ()) [] []
  let hB := limpaFinalBase_run b none false same [] (.sep :: .fimF :: output) [] [] [] [] [] []
    [] []
  let hh := negRun (a := negCfg .fim none false same [] (.sep :: .fimF :: output)
      [] [] [] [] [] [] [] [] [])
    (b := negHaltCfg (.sep :: .fimF :: output)) (n := 1) (by
      simp [negTick, negCfg, negM, negHaltCfg, negInit, Turing.TM2.step,
        Turing.TM2.stepAux, flip]
      funext k
      cases k <;> rfl)
  let h1 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ hpre hU
  let h2 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 hV
  let h3 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h2 hB
  exact EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h3 hh

/-- Entrada da máquina: carga da base e uma corrente delimitada de pares. -/
def entradaNeg (b : ℕ) (xs : List (ℕ × ℕ)) : List NegSym :=
  List.replicate b .setup ++ .inicio :: paresNegFita xs

/-- Saída de trabalho, pronta para a reversão pública. -/
def negativosReversaSpec (b : ℕ) (xs : List (ℕ × ℕ)) : List Simbolo :=
  .sep :: .fimF :: saidaNegativosReversa b xs

/-- Tempo integral: carga, reposição, corrente e finalização. -/
def negativosSteps (b : ℕ) (xs : List (ℕ × ℕ)) :=
  finalNegSteps b + (correnteSteps b xs + (resetSteps 0 0 b + (2 * b + 1)))

/-- A corrente válida tem base positiva, ou é vazia e não usa o laço modular. -/
def corrente_run_valid (b : ℕ) (xs : List (ℕ × ℕ)) (hv : 0 < b ∨ xs = []) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .esperaU (some .inicio) false false (paresNegFita xs ++ []) [] [] [] [] []
        (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] [])
      (some (negCfg .esperaU (curLista xs (some .inicio)) (testLista xs false)
        (sameLista b xs false) [] (saidaListaAux b xs []) [] [] [] []
        (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] []))
      (correnteSteps b xs) := by
  apply Classical.choice
  cases hv with
  | inl hb => exact ⟨corrente_run b hb xs (some .inicio) false false [] [] []⟩
  | inr hx =>
      subst xs
      exact ⟨negRun (by
        simp [paresNegFita, curLista, testLista, sameLista, saidaListaAux, correnteSteps])⟩

/-- Execução integral desde a configuração inicial explícita. -/
def negativos_run (b : ℕ) (xs : List (ℕ × ℕ)) (hv : 0 < b ∨ xs = []) :
    EvalsToInTime (Turing.TM2.step negM)
      (negCfg .carga none false false (entradaNeg b xs) [] [] [] [] [] [] [] [] [] [])
      (some (Turing.haltList finTM2_Negativos (negativosReversaSpec b xs)))
      (negativosSteps b xs) := by
  let h0 := negRun (neg_carga_eval b (paresNegFita xs) none false false [] [] [] [] [] [] [] [] [] [])
  simp only [List.append_nil] at h0
  let h1 := reset_run 0 0 b (some .inicio) false false (paresNegFita xs) [] [] [] [] [] []
  let h2 := corrente_run_valid b xs hv
  simp only [List.append_nil] at h2
  let h3 := finalNeg_run b (curLista xs (some .inicio)) (testLista xs false)
    (sameLista b xs false) (saidaListaAux b xs [])
  let h01 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h0 h1
  let h012 := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h01 h2
  let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h012 h3
  simpa [entradaNeg, negativosReversaSpec, negativosSteps, saidaListaAux_eq] using full

end Fronteira418

#print axioms Fronteira418.finalNeg_run
#print axioms Fronteira418.negativos_run
