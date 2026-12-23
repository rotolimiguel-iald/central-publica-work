import TGLExt.Fronteira418.NegativosCicloPar

/-!
# Corrente de pares e reversa das cláusulas negativas selecionadas
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

/-- Os incrementos modulares implementam a adição seguida de resto. -/
theorem restoNeg_eq_mod (b r q : ℕ) (hr : r < b) :
    restoNeg b r q = (r + q) % b := by
  induction q generalizing r with
  | zero => simp [restoNeg, Nat.mod_eq_of_lt hr]
  | succ q ih =>
      have hb : 0 < b := by omega
      rw [restoNeg, ih ((r + 1) % b) (Nat.mod_lt _ hb), Nat.mod_add_mod]
      congr 1
      omega

/-- Partindo de zero, a leitura produz o resto usual do índice. -/
theorem restoNeg_zero (b q : ℕ) (hb : 0 < b) : restoNeg b 0 q = q % b := by
  simpa using restoNeg_eq_mod b 0 q hb

/-- Corrente serial de pares na fita da máquina modular. -/
def paresNegFita (xs : List (ℕ × ℕ)) : List NegSym :=
  xs.flatMap fun uv => parNegFita uv.1 uv.2

/-- Valor corrente depois de processar uma lista de pares. -/
def curLista : List (ℕ × ℕ) → Option NegSym → Option NegSym
  | [], cur => cur
  | _ :: xs, _ => curLista xs (some .sep)

/-- Teste corrente depois de processar uma lista de pares. -/
def testLista : List (ℕ × ℕ) → Bool → Bool
  | [], test => test
  | _ :: xs, _ => testLista xs false

/-- Bit `same` corrente depois de processar uma lista de pares. -/
def sameLista (b : ℕ) : List (ℕ × ℕ) → Bool → Bool
  | [], same => same
  | uv :: xs, _ => sameLista b xs (cmpSame (uv.1 % b) (uv.2 % b))

/-- Acumulador de saída, na ordem exata em que os ciclos o produzem. -/
def saidaListaAux (b : ℕ) : List (ℕ × ℕ) → List Simbolo → List Simbolo
  | [], output => output
  | uv :: xs, output => saidaListaAux b xs (saidaPar (uv.1 % b) (uv.2 % b) uv.1 uv.2 output)

/-- Tempo total de todos os ciclos, antes da finalização. -/
def correnteSteps (b : ℕ) : List (ℕ × ℕ) → ℕ
  | [] => 0
  | uv :: xs => correnteSteps b xs + cicloParSteps uv.1 uv.2 b

/-- Toda a corrente é consumida, com os contadores prontos para a finalização. -/
def corrente_run (b : ℕ) (hb : 0 < b) :
    ∀ (xs : List (ℕ × ℕ)) (cur : Option NegSym) (test same : Bool)
      (rest : List NegSym) (output : List Simbolo) (tmp2 : List Unit),
      EvalsToInTime (Turing.TM2.step negM)
        (negCfg .esperaU cur test same (paresNegFita xs ++ rest) output [] [] [] []
          (List.replicate b ()) (List.replicate b ()) (List.replicate b ()) [] tmp2)
        (some (negCfg .esperaU (curLista xs cur) (testLista xs test) (sameLista b xs same)
          rest (saidaListaAux b xs output) [] [] [] [] (List.replicate b ())
          (List.replicate b ()) (List.replicate b ()) [] tmp2)) (correnteSteps b xs) := by
  intro xs
  induction xs with
  | nil =>
      intro cur test same rest output tmp2
      exact negRun (by
        simp [paresNegFita, curLista, testLista, sameLista, saidaListaAux, correnteSteps])
  | cons uv xs ih =>
      intro cur test same rest output tmp2
      let h1 := cicloPar_run uv.1 uv.2 b hb cur test same (paresNegFita xs ++ rest) output tmp2
      rw [restoNeg_zero b uv.1 hb, restoNeg_zero b uv.2 hb] at h1
      let h2 := ih (some .sep) false (cmpSame (uv.1 % b) (uv.2 % b)) rest
        (saidaPar (uv.1 % b) (uv.2 % b) uv.1 uv.2 output) tmp2
      let full := EvalsToInTime.trans (Turing.TM2.step negM) _ _ _ _ _ h1 h2
      simpa [paresNegFita, curLista, testLista, sameLista, saidaListaAux, correnteSteps,
        List.append_assoc] using full

/-- Cláusulas selecionadas pelo mesmo critério da forma serial PHP. -/
def clausulasNegativas (b : ℕ) (xs : List (ℕ × ℕ)) : List (List (ℕ × Bool)) :=
  xs.filterMap fun uv =>
    if uv.1 % b = uv.2 % b then some [(uv.1, false), (uv.2, false)] else none

/-- Reversa de trabalho de todas as cláusulas selecionadas. -/
def saidaNegativosReversa (b : ℕ) (xs : List (ℕ × ℕ)) : List Simbolo :=
  ((clausulasNegativas b xs).flatMap codificaClausula).reverse

/-- O acumulador operacional é a reversa seletiva concatenada à saída anterior. -/
theorem saidaListaAux_eq (b : ℕ) (xs : List (ℕ × ℕ)) (output : List Simbolo) :
    saidaListaAux b xs output = saidaNegativosReversa b xs ++ output := by
  induction xs generalizing output with
  | nil => simp [saidaListaAux, saidaNegativosReversa, clausulasNegativas]
  | cons uv xs ih =>
      by_cases h : uv.1 % b = uv.2 % b
      · simp [saidaListaAux, saidaPar, h, saidaNegativosReversa, clausulasNegativas,
          ih, List.reverse_append, List.append_assoc]
      · simp [saidaListaAux, saidaPar, h, saidaNegativosReversa, clausulasNegativas, ih]

end Fronteira418

#print axioms Fronteira418.restoNeg_eq_mod
#print axioms Fronteira418.corrente_run
#print axioms Fronteira418.saidaListaAux_eq
