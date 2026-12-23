import TGLExt.Fronteira418.NegativosCota

/-!
# Prefixo `setup^b ++ [inicio]` como TM2 polinomial
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open CLRS.Chapter34.Turing.PolyBuilder
open StateTransition

inductive PrefixoNegLabel : Type
  | comeco | scan | inc | fim
  deriving DecidableEq, Fintype

/-- Um `setup` por marcador `true`; os marcadores `false` são apenas consumidos. -/
def prefixoNegProgram : Program Bool NegSym where
  Label := PrefixoNegLabel
  main := .comeco
  op
    | .comeco => .pushOutput .inicio .scan
    | .scan => .popInput .fim (fun bit => if bit then .inc else .scan)
    | .inc => .pushOutput .setup .scan
    | .fim => .halt

/-- Configuração do pequeno transdutor de prefixo. -/
def prefixoNegCfg (label : PrefixoNegLabel) (buffer : Option Bool)
    (input : List Bool) (output : List NegSym) : BuilderCfg prefixoNegProgram where
  label := some label
  buffer₁ := buffer
  buffer₂ := none
  test := false
  input := input
  output := output
  work₁ := []
  work₂ := []
  counter₁ := []
  counter₂ := []
  counter₃ := []

abbrev prefixoNegTick : Option (BuilderCfg prefixoNegProgram) → Option (BuilderCfg prefixoNegProgram) :=
  flip Option.bind (step prefixoNegProgram)

/-- Converte uma igualdade de iteradas em execução limitada. -/
def prefixoNegRun {a b : BuilderCfg prefixoNegProgram} {n : ℕ}
    (h : prefixoNegTick^[n] (some a) = some b) : EvalsToInTime (step prefixoNegProgram) a (some b) n :=
  ⟨⟨n, h⟩, le_rfl⟩

/-- Saída do prefixo para qualquer fita booleana. -/
def prefixoNegSpec (input : List Bool) : List NegSym :=
  List.replicate (input.filter id).length .setup ++ [.inicio]

/-- Custo da varredura, incluindo o teste de fita vazia. -/
def prefixoNegScanSteps (input : List Bool) : ℕ :=
  input.length + (input.filter id).length + 1

/-- A varredura termina no rótulo anterior ao `halt`, com a saída acumulada. -/
theorem prefixoNeg_scan_eval :
    ∀ (input : List Bool) (buffer : Option Bool) (output : List NegSym),
      prefixoNegTick^[prefixoNegScanSteps input]
        (some (prefixoNegCfg .scan buffer input output)) =
      some { haltCfg prefixoNegProgram
        (List.replicate (input.filter id).length .setup ++ output) with label := some .fim } := by
  intro input
  induction input with
  | nil =>
      intro buffer output
      simp [prefixoNegTick, prefixoNegCfg, prefixoNegProgram, prefixoNegScanSteps,
        haltCfg, step, stepOp, flip]
  | cons bit xs ih =>
      intro buffer output
      cases bit with
      | false =>
          rw [show prefixoNegScanSteps (false :: xs) = prefixoNegScanSteps xs + 1 by
            simp [prefixoNegScanSteps]; omega, Function.iterate_succ_apply]
          change prefixoNegTick^[prefixoNegScanSteps xs]
            (some (prefixoNegCfg .scan (some false) xs output)) = _
          simpa using ih (some false) output
      | true =>
          rw [show prefixoNegScanSteps (true :: xs) = prefixoNegScanSteps xs + 1 + 1 by
            simp [prefixoNegScanSteps]; omega, Function.iterate_succ_apply, Function.iterate_succ_apply]
          change prefixoNegTick^[prefixoNegScanSteps xs]
            (some (prefixoNegCfg .scan (some true) xs (.setup :: output))) = _
          simpa [List.replicate_succ, List.append_assoc,
            replicate_cons_normalize] using ih (some true) (.setup :: output)

/-- Custo integral, incluindo o símbolo inicial e o `halt`. -/
def prefixoNegSteps (input : List Bool) : ℕ := 1 + (prefixoNegScanSteps input + 1)

/-- Execução independente completa do gerador de prefixo. -/
def prefixoNeg_run (input : List Bool) :
    EvalsToInTime (step prefixoNegProgram) (initialCfg prefixoNegProgram input)
      (some (haltCfg prefixoNegProgram (prefixoNegSpec input))) (prefixoNegSteps input) := by
  let h0 := prefixoNegRun (a := initialCfg prefixoNegProgram input)
    (b := prefixoNegCfg .scan none input [.inicio]) (n := 1) (by
      simp [prefixoNegTick, prefixoNegCfg, prefixoNegProgram, initialCfg, step, stepOp, flip])
  let hs := prefixoNegRun (prefixoNeg_scan_eval input none [.inicio])
  let hh := prefixoNegRun (a := { haltCfg prefixoNegProgram (prefixoNegSpec input) with
      label := some .fim }) (b := haltCfg prefixoNegProgram (prefixoNegSpec input)) (n := 1) (by rfl)
  let full := EvalsToInTime.trans (step prefixoNegProgram) _ _ _ _ _
    (EvalsToInTime.trans (step prefixoNegProgram) _ _ _ _ _ h0 hs) hh
  simpa [prefixoNegSteps, prefixoNegSpec] using full

/-- Contrato de saída do construtor. -/
theorem prefixoNeg_builderOutputs :
    BuilderOutputs prefixoNegProgram prefixoNegSpec prefixoNegSteps := by
  intro input
  exact ⟨prefixoNeg_run input⟩

/-- A mesma execução transportada para a TM2 compilada. -/
theorem prefixoNeg_outputs : Outputs prefixoNegProgram prefixoNegSpec prefixoNegSteps :=
  Outputs.of_builder_run prefixoNeg_builderOutputs

/-- Envelope linear do prefixo. -/
noncomputable def prefixoNeg_polyBound : PolyBound prefixoNegSteps where
  polynomial := 2 * Polynomial.X + 4
  bound input := by
    have hf : (input.filter id).length ≤ input.length := List.length_filter_le _ _
    simp only [prefixoNegSteps, prefixoNegScanSteps, Polynomial.eval_add, Polynomial.eval_mul,
      Polynomial.eval_ofNat, Polynomial.eval_X]
    omega

/-- O prefixo é uma TM2 polinomial para toda fita booleana. -/
noncomputable def prefixoNeg_computableInPolyTime :
    Turing.TM2ComputableInPolyTime id id prefixoNegSpec :=
  ComputableInPolyTime prefixoNegProgram prefixoNegSpec prefixoNegSteps
    prefixoNeg_outputs prefixoNeg_polyBound

/-- Na entrada PHP marcada, o prefixo contém exatamente `b` cargas. -/
theorem prefixoNegSpec_marcadosPHP (p b : ℕ) :
    prefixoNegSpec (marcadosPHP p b) = List.replicate b .setup ++ [.inicio] := by
  simp [prefixoNegSpec, marcadosPHP]

end Fronteira418

#print axioms Fronteira418.prefixoNeg_run
#print axioms Fronteira418.prefixoNeg_computableInPolyTime
#print axioms Fronteira418.prefixoNegSpec_marcadosPHP
