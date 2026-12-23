import TGLExt.Fronteira418.NegativosPHP

/-!
# Parser linear dos parâmetros de uma fórmula na fita

A máquina emite um marcador `true` por literal da primeira cláusula e um
marcador `false` por cada cláusula positiva do prefixo inicial. Depois da
primeira cláusula negativa, nenhum novo `false` é emitido.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open CLRS.Chapter34.Turing.PolyBuilder

structure ParseFlags : Type where
  primeira : Bool
  iniciais : Bool
  positiva : Bool
  deriving DecidableEq, Fintype

inductive ParseLabel : Type
  | scan (flags : ParseFlags)
  | emiteB (flags : ParseFlags)
  | emiteP (flags : ParseFlags)
  | limpa | fim
  deriving DecidableEq, Fintype

/-- Literal lido como negativo invalida a cláusula positiva corrente. -/
def parseLitNeg (flags : ParseFlags) : ParseFlags := { flags with positiva := false }

/-- Fechamento de uma cláusula: a próxima já não é a primeira. -/
def parseFechaFlags (flags : ParseFlags) : ParseFlags :=
  ⟨false, flags.iniciais && flags.positiva, true⟩

/-- Estado inicial do parser. -/
def parseInit : ParseFlags := ⟨true, true, true⟩

/-- Programa total do parser. -/
def parseProgram : Program Simbolo Bool where
  Label := ParseLabel
  main := .scan parseInit
  op
    | .scan flags => .popInput .fim (fun s =>
        match s with
        | .litT => if flags.primeira then .emiteB flags else .scan flags
        | .litF =>
            let nf := parseLitNeg flags
            if flags.primeira then .emiteB nf else .scan nf
        | .fimC =>
            if flags.iniciais && flags.positiva then .emiteP flags
            else .scan (parseFechaFlags flags)
        | .fimF => .limpa
        | _ => .scan flags)
    | .emiteB flags => .pushOutput true (.scan flags)
    | .emiteP flags => .pushOutput false (.scan (parseFechaFlags flags))
    | .limpa => .popInput .fim (fun _ => .limpa)
    | .fim => .halt

/-- Configuração independente do parser. -/
def parseCfg (label : ParseLabel) (buffer : Option Simbolo)
    (input : List Simbolo) (output : List Bool) : BuilderCfg parseProgram where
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

abbrev parseTick : Option (BuilderCfg parseProgram) → Option (BuilderCfg parseProgram) :=
  flip Option.bind (step parseProgram)

/-- Converte iteradas em execução limitada. -/
def parseRun {a b : BuilderCfg parseProgram} {n : ℕ}
    (h : parseTick^[n] (some a) = some b) : EvalsToInTime (step parseProgram) a (some b) n :=
  ⟨⟨n, h⟩, le_rfl⟩

/-- Semântica do parser, com acumulador de saída na ordem da máquina. -/
def parseRawAux : List Simbolo → ParseFlags → List Bool → List Bool
  | [], _, output => output
  | .litT :: rest, flags, output =>
      parseRawAux rest flags (if flags.primeira then true :: output else output)
  | .litF :: rest, flags, output =>
      parseRawAux rest (parseLitNeg flags) (if flags.primeira then true :: output else output)
  | .fimC :: rest, flags, output =>
      if flags.iniciais && flags.positiva then
        parseRawAux rest (parseFechaFlags flags) (false :: output)
      else parseRawAux rest (parseFechaFlags flags) output
  | .fimF :: _, _, output => output
  | _ :: rest, flags, output => parseRawAux rest flags output

/-- Saída pública do parser para qualquer fita. -/
def parseRawSpec (input : List Simbolo) : List Bool := parseRawAux input parseInit []

/-- Custo exato da execução, incluindo a parada final. -/
def parseAuxSteps : List Simbolo → ParseFlags → ℕ
  | [], _ => 2
  | .litT :: rest, flags => parseAuxSteps rest flags + if flags.primeira then 2 else 1
  | .litF :: rest, flags => parseAuxSteps rest (parseLitNeg flags) + if flags.primeira then 2 else 1
  | .fimC :: rest, flags =>
      parseAuxSteps rest (parseFechaFlags flags) + if flags.iniciais && flags.positiva then 2 else 1
  | .fimF :: rest, _ => rest.length + 3
  | _ :: rest, flags => parseAuxSteps rest flags + 1

/-- Drenagem depois de `fimF`, seguida do `halt`. -/
def parseLimpa_run :
    ∀ (rest : List Simbolo) (output : List Bool) (buffer : Option Simbolo),
      EvalsToInTime (step parseProgram) (parseCfg .limpa buffer rest output)
        (some (haltCfg parseProgram output)) (rest.length + 2) := by
  intro rest
  induction rest with
  | nil =>
      intro output buffer
      exact parseRun (by
        simp [parseTick, parseCfg, parseProgram, haltCfg, step, stepOp, flip])
  | cons s rest ih =>
      intro output buffer
      let h1 := parseRun (a := parseCfg .limpa buffer (s :: rest) output)
        (b := parseCfg .limpa (some s) rest output) (n := 1) (by
          simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
      simpa using EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (ih output (some s))

/-- Execução total do parser, com qualquer estado inicial e acumulador. -/
def parseAux_run :
    ∀ (input : List Simbolo) (flags : ParseFlags) (output : List Bool) (buffer : Option Simbolo),
      EvalsToInTime (step parseProgram) (parseCfg (.scan flags) buffer input output)
        (some (haltCfg parseProgram (parseRawAux input flags output))) (parseAuxSteps input flags) := by
  intro input
  induction input with
  | nil =>
      intro flags output buffer
      exact parseRun (by
        simp [parseTick, parseCfg, parseProgram, parseAuxSteps, parseRawAux,
          haltCfg, step, stepOp, flip])
  | cons s rest ih =>
      intro flags output buffer
      cases s with
      | tick =>
          let h1 := parseRun (a := parseCfg (.scan flags) buffer (.tick :: rest) output)
            (b := parseCfg (.scan flags) (some .tick) rest output) (n := 1) (by
              simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
          exact EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (ih flags output (some .tick))
      | sep =>
          let h1 := parseRun (a := parseCfg (.scan flags) buffer (.sep :: rest) output)
            (b := parseCfg (.scan flags) (some .sep) rest output) (n := 1) (by
              simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
          exact EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (ih flags output (some .sep))
      | um =>
          let h1 := parseRun (a := parseCfg (.scan flags) buffer (.um :: rest) output)
            (b := parseCfg (.scan flags) (some .um) rest output) (n := 1) (by
              simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
          exact EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (ih flags output (some .um))
      | zero =>
          let h1 := parseRun (a := parseCfg (.scan flags) buffer (.zero :: rest) output)
            (b := parseCfg (.scan flags) (some .zero) rest output) (n := 1) (by
              simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
          exact EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (ih flags output (some .zero))
      | litT =>
          by_cases hp : flags.primeira
          · let h1 := parseRun (a := parseCfg (.scan flags) buffer (.litT :: rest) output)
              (b := parseCfg (.emiteB flags) (some .litT) rest output) (n := 1) (by
                simp [parseTick, parseCfg, parseProgram, hp, step, stepOp, flip])
            let h2 := parseRun (a := parseCfg (.emiteB flags) (some .litT) rest output)
              (b := parseCfg (.scan flags) (some .litT) rest (true :: output)) (n := 1) (by
                simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
            simpa [parseRawAux, parseAuxSteps, hp] using
              EvalsToInTime.trans (step parseProgram) _ _ _ _ _
                (EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 h2) (ih flags (true :: output) (some .litT))
          · let h1 := parseRun (a := parseCfg (.scan flags) buffer (.litT :: rest) output)
              (b := parseCfg (.scan flags) (some .litT) rest output) (n := 1) (by
                simp [parseTick, parseCfg, parseProgram, hp, step, stepOp, flip])
            simpa [parseRawAux, parseAuxSteps, hp] using
              EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (ih flags output (some .litT))
      | litF =>
          by_cases hp : flags.primeira
          · let h1 := parseRun (a := parseCfg (.scan flags) buffer (.litF :: rest) output)
              (b := parseCfg (.emiteB (parseLitNeg flags)) (some .litF) rest output) (n := 1) (by
                simp [parseTick, parseCfg, parseProgram, hp, step, stepOp, flip])
            let h2 := parseRun (a := parseCfg (.emiteB (parseLitNeg flags)) (some .litF) rest output)
              (b := parseCfg (.scan (parseLitNeg flags)) (some .litF) rest (true :: output))
              (n := 1) (by simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
            simpa [parseRawAux, parseAuxSteps, hp] using
              EvalsToInTime.trans (step parseProgram) _ _ _ _ _
                (EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 h2)
                (ih (parseLitNeg flags) (true :: output) (some .litF))
          · let h1 := parseRun (a := parseCfg (.scan flags) buffer (.litF :: rest) output)
              (b := parseCfg (.scan (parseLitNeg flags)) (some .litF) rest output) (n := 1) (by
                simp [parseTick, parseCfg, parseProgram, hp, step, stepOp, flip])
            simpa [parseRawAux, parseAuxSteps, hp] using
              EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (ih (parseLitNeg flags) output (some .litF))
      | fimC =>
          by_cases hp : flags.iniciais = true ∧ flags.positiva = true
          · let h1 := parseRun (a := parseCfg (.scan flags) buffer (.fimC :: rest) output)
              (b := parseCfg (.emiteP flags) (some .fimC) rest output) (n := 1) (by
                simp [parseTick, parseCfg, parseProgram, hp.1, hp.2, step, stepOp, flip])
            let h2 := parseRun (a := parseCfg (.emiteP flags) (some .fimC) rest output)
              (b := parseCfg (.scan (parseFechaFlags flags)) (some .fimC) rest (false :: output))
              (n := 1) (by simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
            simpa [parseRawAux, parseAuxSteps, hp.1, hp.2] using
              EvalsToInTime.trans (step parseProgram) _ _ _ _ _
                (EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 h2)
                (ih (parseFechaFlags flags) (false :: output) (some .fimC))
          · let h1 := parseRun (a := parseCfg (.scan flags) buffer (.fimC :: rest) output)
              (b := parseCfg (.scan (parseFechaFlags flags)) (some .fimC) rest output) (n := 1) (by
                simp [parseTick, parseCfg, parseProgram, hp, step, stepOp, flip])
            simpa [parseRawAux, parseAuxSteps, hp] using
              EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (ih (parseFechaFlags flags) output (some .fimC))
      | fimF =>
          let h1 := parseRun (a := parseCfg (.scan flags) buffer (.fimF :: rest) output)
            (b := parseCfg .limpa (some .fimF) rest output) (n := 1) (by
              simp [parseTick, parseCfg, parseProgram, step, stepOp, flip])
          simpa [parseRawAux, parseAuxSteps] using
            EvalsToInTime.trans (step parseProgram) _ _ _ _ _ h1 (parseLimpa_run rest output (some .fimF))

/-- Execução desde a configuração inicial. -/
def parseRaw_run (input : List Simbolo) :
    EvalsToInTime (step parseProgram) (initialCfg parseProgram input)
      (some (haltCfg parseProgram (parseRawSpec input))) (parseAuxSteps input parseInit) := by
  exact parseAux_run input parseInit [] none

/-- Cota linear uniforme do parser. -/
theorem parseAuxSteps_le (input : List Simbolo) (flags : ParseFlags) :
    parseAuxSteps input flags ≤ 2 * input.length + 2 := by
  induction input generalizing flags with
  | nil => simp [parseAuxSteps]
  | cons s rest ih =>
      cases s with
      | litT =>
          by_cases hp : flags.primeira <;> simp [parseAuxSteps, hp] <;> have h := ih flags <;> omega
      | litF =>
          by_cases hp : flags.primeira <;> simp [parseAuxSteps, hp] <;>
            have h := ih (parseLitNeg flags) <;> omega
      | fimC =>
          by_cases hp : flags.iniciais && flags.positiva <;> simp [parseAuxSteps, hp] <;>
            have h := ih (parseFechaFlags flags) <;> omega
      | fimF => simp [parseAuxSteps]
      | tick | sep | um | zero =>
          simp [parseAuxSteps]; have h := ih flags; omega

/-- Contrato do construtor. -/
theorem parseRaw_builderOutputs :
    BuilderOutputs parseProgram parseRawSpec (fun input => parseAuxSteps input parseInit) := by
  intro input
  exact ⟨parseRaw_run input⟩

/-- Execução transportada à TM2 compilada. -/
theorem parseRaw_outputs :
    Outputs parseProgram parseRawSpec (fun input => parseAuxSteps input parseInit) :=
  Outputs.of_builder_run parseRaw_builderOutputs

/-- Envelope linear do parser. -/
noncomputable def parseRaw_polyBound : PolyBound (fun input => parseAuxSteps input parseInit) where
  polynomial := 2 * Polynomial.X + 2
  bound input := by
    have h := parseAuxSteps_le input parseInit
    simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_ofNat, Polynomial.eval_X]
    exact h

/-- O parser de símbolos é uma TM2 polinomial total. -/
noncomputable def parseRaw_computableInPolyTime :
    Turing.TM2ComputableInPolyTime id id parseRawSpec :=
  ComputableInPolyTime parseProgram parseRawSpec (fun input => parseAuxSteps input parseInit)
    parseRaw_outputs parseRaw_polyBound

end Fronteira418

#print axioms Fronteira418.parseAux_run
#print axioms Fronteira418.parseAuxSteps_le
#print axioms Fronteira418.parseRaw_computableInPolyTime
