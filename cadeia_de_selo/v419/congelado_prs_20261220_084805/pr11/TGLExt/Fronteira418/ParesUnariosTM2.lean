import TGLExt.Fronteira418.PombosComparacao

/-!
# Enumerador de pares de índices unários

A máquina recebe `n` unidades. `counter₁` conta as linhas externas,
`counter₃` preserva `n`, e `counter₂` conta cada linha interna. As pilhas de
trabalho guardam os índices correntes. A saída é a corrente reversa dos pares;
a reversão polinomial já existente completa o enumerador.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open CLRS.Chapter34.Turing.PolyBuilder

inductive ParesLabel : Type
  | carga | incA | incB | externo
  | prepara | guardaBase | incConta | restauraBase | incBase
  | interno | copiaU | tickU | restauraU | marcaU
  | copiaV | tickV | restauraV | marcaV | incV
  | limpaV | incU | limpaU | limpaBase | fim
  deriving DecidableEq, Fintype

/-- Programa concreto do enumerador de pares. -/
def paresProgram : Program Unit UnaryFrameSym where
  Label := ParesLabel
  main := .carga
  op
    | .carga => .popInput .externo (fun _ => .incA)
    | .incA => .inc₁ .incB
    | .incB => .inc₃ .carga
    | .externo => .dec₁ .limpaU .prepara
    | .prepara => .dec₃ .restauraBase .guardaBase
    | .guardaBase => .pushWork₂ () .incConta
    | .incConta => .inc₂ .prepara
    | .restauraBase => .popWork₂ .interno (fun _ => .incBase)
    | .incBase => .inc₃ .restauraBase
    | .interno => .dec₂ .limpaV .copiaU
    | .copiaU => .moveWork₁Input .restauraU (fun _ => .tickU)
    | .tickU => .pushOutput .tick .copiaU
    | .restauraU => .moveInputWork₁ .marcaU (fun _ => .restauraU)
    | .marcaU => .pushOutput .separator .copiaV
    | .copiaV => .moveWork₂Input .restauraV (fun _ => .tickV)
    | .tickV => .pushOutput .tick .copiaV
    | .restauraV => .moveInputWork₂ .marcaV (fun _ => .restauraV)
    | .marcaV => .pushOutput .separator .incV
    | .incV => .pushWork₂ () .interno
    | .limpaV => .popWork₂ .incU (fun _ => .limpaV)
    | .incU => .pushWork₁ () .externo
    | .limpaU => .popWork₁ .limpaBase (fun _ => .limpaU)
    | .limpaBase => .dec₃ .fim .limpaBase
    | .fim => .halt

/-- Configuração completa do enumerador. -/
def paresCfg (label : ParesLabel) (buffer₁ buffer₂ : Option Unit) (test : Bool)
    (input : List Unit) (output : List UnaryFrameSym) (u v : List Unit)
    (outer inner base : List Unit) : BuilderCfg paresProgram where
  label := some label
  buffer₁ := buffer₁
  buffer₂ := buffer₂
  test := test
  input := input
  output := output
  work₁ := u
  work₂ := v
  counter₁ := outer
  counter₂ := inner
  counter₃ := base

abbrev parTick : Option (BuilderCfg paresProgram) → Option (BuilderCfg paresProgram) :=
  flip Option.bind (step paresProgram)

/-- A carga inicializa a linha externa e a base com o mesmo relógio. -/
theorem pares_carga_eval :
    ∀ (xs : List Unit) (buffer₁ buffer₂ : Option Unit) (test : Bool)
      (output : List UnaryFrameSym) (u v outer inner base : List Unit),
      parTick^[3 * xs.length + 1]
        (some (paresCfg .carga buffer₁ buffer₂ test xs output u v outer inner base)) =
      some (paresCfg .externo none buffer₂ test [] output u v
        (List.replicate xs.length () ++ outer) inner (List.replicate xs.length () ++ base)) := by
  intro xs
  induction xs with
  | nil =>
      intro buffer₁ buffer₂ test output u v outer inner base
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip]
  | cons x xs ih =>
      intro buffer₁ buffer₂ test output u v outer inner base
      rw [List.length_cons, show 3 * (xs.length + 1) + 1 = (3 * xs.length + 1) + 1 + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, Function.iterate_succ_apply]
      change parTick^[3 * xs.length + 1]
        (some (paresCfg .carga (some ()) buffer₂ test xs output u v
          (() :: outer) inner (() :: base))) = _
      simpa [List.replicate_succ', List.append_assoc] using
        ih (some ()) buffer₂ test output u v (() :: outer) inner (() :: base)

/-- Primeira fase da preparação: copiar a base para a linha interna. -/
theorem preparaCopia_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool)
      (output : List UnaryFrameSym) (u outer inner v : List Unit),
      parTick^[3 * q + 1]
        (some (paresCfg .prepara buffer₁ buffer₂ test [] output u v outer inner
          (List.replicate q ()))) =
      some (paresCfg .restauraBase buffer₁ buffer₂ false [] output u
        (List.replicate q () ++ v) outer (List.replicate q () ++ inner) []) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test output u outer inner v
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip]
  | succ q ih =>
      intro buffer₁ buffer₂ test output u outer inner v
      rw [show 3 * (q + 1) + 1 = (3 * q + 1) + 1 + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, Function.iterate_succ_apply]
      change parTick^[3 * q + 1]
        (some (paresCfg .prepara buffer₁ buffer₂ true [] output u (() :: v)
          outer (() :: inner) (List.replicate q ()))) = _
      simpa [List.replicate_succ', List.append_assoc, replicate_unit_append_cons] using
        ih buffer₁ buffer₂ true output u outer (() :: inner) (() :: v)

/-- Segunda fase: devolver a base sem perder a linha interna. -/
theorem restauraBasePar_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool)
      (output : List UnaryFrameSym) (u outer inner base : List Unit),
      parTick^[2 * q + 1]
        (some (paresCfg .restauraBase buffer₁ buffer₂ test [] output u
          (List.replicate q ()) outer inner base)) =
      some (paresCfg .interno buffer₁ none test [] output u [] outer inner
        (List.replicate q () ++ base)) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test output u outer inner base
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip]
  | succ q ih =>
      intro buffer₁ buffer₂ test output u outer inner base
      rw [show 2 * (q + 1) + 1 = (2 * q + 1) + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, List.replicate_succ]
      change parTick^[2 * q + 1]
        (some (paresCfg .restauraBase buffer₁ (some ()) test [] output u
          (List.replicate q ()) outer inner (() :: base))) = _
      simpa [List.replicate_succ', List.append_assoc, replicate_unit_append_cons] using
        ih buffer₁ (some ()) test output u outer inner (() :: base)

/-- Preparação completa de uma linha interna de comprimento `n`. -/
theorem preparaCompletoPar_eval (n : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool)
    (output : List UnaryFrameSym) (u outer : List Unit) :
    parTick^[5 * n + 2]
      (some (paresCfg .prepara buffer₁ buffer₂ test [] output u [] outer []
        (List.replicate n ()))) =
    some (paresCfg .interno buffer₁ none false [] output u [] outer
      (List.replicate n ()) (List.replicate n ())) := by
  rw [show 5 * n + 2 = (2 * n + 1) + (3 * n + 1) by omega,
    Function.iterate_add_apply, preparaCopia_eval]
  simpa using restauraBasePar_eval n buffer₁ buffer₂ false output u outer
    (List.replicate n ()) []

/-- Normalização genérica de um acumulador homogêneo. -/
theorem replicate_cons_normalize {α : Type} (a : α) (q : ℕ) (xs : List α) :
    List.replicate q a ++ a :: xs = a :: (List.replicate q a ++ xs) := by
  induction q with
  | zero => rfl
  | succ q ih =>
      simp only [List.replicate_succ, List.cons_append]
      exact congrArg (List.cons a) ih

/-- Converte uma equação do enumerador em sua testemunha de execução. -/
def paresRun {a b : BuilderCfg paresProgram} {n : ℕ}
    (h : parTick^[n] (some a) = some b) :
    StateTransition.EvalsToInTime (step paresProgram) a (some b) n :=
  ⟨⟨n, h⟩, le_rfl⟩

/-- Copia `u` para a entrada e emite seus ticks. -/
theorem copiaU_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool)
      (input : List Unit) (output : List UnaryFrameSym) (v outer inner base : List Unit),
      parTick^[2 * q + 1]
        (some (paresCfg .copiaU buffer₁ buffer₂ test input output
          (List.replicate q ()) v outer inner base)) =
      some (paresCfg .restauraU none buffer₂ test (List.replicate q () ++ input)
        (List.replicate q .tick ++ output) [] v outer inner base) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test input output v outer inner base
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip]
  | succ q ih =>
      intro buffer₁ buffer₂ test input output v outer inner base
      rw [show 2 * (q + 1) + 1 = (2 * q + 1) + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, List.replicate_succ]
      change parTick^[2 * q + 1]
        (some (paresCfg .copiaU (some ()) buffer₂ test (() :: input) (.tick :: output)
          (List.replicate q ()) v outer inner base)) = _
      simpa [List.replicate_succ', List.append_assoc, replicate_cons_normalize] using
        ih (some ()) buffer₂ test (() :: input) (.tick :: output) v outer inner base

/-- Restaura `u` pela segunda reversão. -/
theorem restauraU_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool)
      (output : List UnaryFrameSym) (v outer inner base acc : List Unit),
      parTick^[q + 1]
        (some (paresCfg .restauraU buffer₁ buffer₂ test (List.replicate q ()) output acc
          v outer inner base)) =
      some (paresCfg .marcaU none buffer₂ test [] output (List.replicate q () ++ acc)
        v outer inner base) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test output v outer inner base acc
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip]
  | succ q ih =>
      intro buffer₁ buffer₂ test output v outer inner base acc
      rw [Function.iterate_succ_apply, List.replicate_succ]
      change parTick^[q + 1]
        (some (paresCfg .restauraU none buffer₂ test (List.replicate q ()) output
          (() :: acc) v outer inner base)) = _
      simpa [List.replicate_succ', List.append_assoc, replicate_cons_normalize] using
        ih none buffer₂ test output v outer inner base (() :: acc)

/-- Copia `v` para a entrada e emite seus ticks. -/
theorem copiaV_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool)
      (input : List Unit) (output : List UnaryFrameSym) (u outer inner base : List Unit),
      parTick^[2 * q + 1]
        (some (paresCfg .copiaV buffer₁ buffer₂ test input output u
          (List.replicate q ()) outer inner base)) =
      some (paresCfg .restauraV buffer₁ none test (List.replicate q () ++ input)
        (List.replicate q .tick ++ output) u [] outer inner base) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test input output u outer inner base
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip]
  | succ q ih =>
      intro buffer₁ buffer₂ test input output u outer inner base
      rw [show 2 * (q + 1) + 1 = (2 * q + 1) + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, List.replicate_succ]
      change parTick^[2 * q + 1]
        (some (paresCfg .copiaV buffer₁ (some ()) test (() :: input) (.tick :: output)
          u (List.replicate q ()) outer inner base)) = _
      simpa [List.replicate_succ', List.append_assoc, replicate_cons_normalize] using
        ih buffer₁ (some ()) test (() :: input) (.tick :: output) u outer inner base

/-- Restaura `v` pela segunda reversão. -/
theorem restauraV_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool)
      (output : List UnaryFrameSym) (u outer inner base acc : List Unit),
      parTick^[q + 1]
        (some (paresCfg .restauraV buffer₁ buffer₂ test (List.replicate q ()) output u acc
          outer inner base)) =
      some (paresCfg .marcaV buffer₁ none test [] output u (List.replicate q () ++ acc)
        outer inner base) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test output u outer inner base acc
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip]
  | succ q ih =>
      intro buffer₁ buffer₂ test output u outer inner base acc
      rw [Function.iterate_succ_apply, List.replicate_succ]
      change parTick^[q + 1]
        (some (paresCfg .restauraV buffer₁ none test (List.replicate q ()) output u
          (() :: acc) outer inner base)) = _
      simpa [List.replicate_succ', List.append_assoc, replicate_cons_normalize] using
        ih buffer₁ none test output u outer inner base (() :: acc)

/-- Um par na codificação unária delimitada. -/
def parUnario (u v : ℕ) : List UnaryFrameSym := encodeUnaryFrame [u, v]

/-- Custo de copiar os dois índices, emitir os separadores e incrementar `v`. -/
def parEmissaoSteps (u v : ℕ) :=
  1 + (1 + (v + 1 + (2 * v + 1 + (1 + (u + 1 + (2 * u + 1))))))

/-- Execução completa da emissão de um par. -/
def parEmissao_run (u v : ℕ) (test : Bool) (output : List UnaryFrameSym)
    (outer inner base : List Unit) :
    StateTransition.EvalsToInTime (step paresProgram)
      (paresCfg .copiaU none none test [] output (List.replicate u ()) (List.replicate v ())
        outer inner base)
      (some (paresCfg .interno none none test [] ((parUnario u v).reverse ++ output)
        (List.replicate u ()) (List.replicate (v + 1) ()) outer inner base))
      (parEmissaoSteps u v) := by
  let hU := by
    simpa only [List.append_nil, List.append_assoc] using
      (paresRun (copiaU_eval u none none test [] output (List.replicate v ())
        outer inner base))
  let hUR := by
    simpa only [List.append_nil, List.append_assoc] using
      (paresRun (restauraU_eval u none none test (List.replicate u .tick ++ output)
        (List.replicate v ()) outer inner base []))
  let hM1 := by
    simpa only [List.append_nil, List.append_assoc] using
      (paresRun (a := paresCfg .marcaU none none test []
        (List.replicate u .tick ++ output) (List.replicate u ()) (List.replicate v ())
        outer inner base)
        (b := paresCfg .copiaV none none test []
          (.separator :: (List.replicate u .tick ++ output)) (List.replicate u ())
          (List.replicate v ()) outer inner base) (n := 1) (by rfl))
  let hV := by
    simpa only [List.append_nil, List.append_assoc] using
      (paresRun (copiaV_eval v none none test []
        (.separator :: (List.replicate u .tick ++ output)) (List.replicate u ()) outer inner base))
  let hVR := by
    simpa only [List.append_nil, List.append_assoc] using
      (paresRun (restauraV_eval v none none test
        (List.replicate v .tick ++ .separator :: (List.replicate u .tick ++ output))
        (List.replicate u ()) outer inner base []))
  let hM2 := by
    simpa only [List.append_nil, List.append_assoc] using
      (paresRun (a := paresCfg .marcaV none none test []
        (List.replicate v .tick ++ .separator :: (List.replicate u .tick ++ output))
        (List.replicate u ()) (List.replicate v ()) outer inner base)
        (b := paresCfg .incV none none test []
          (.separator :: (List.replicate v .tick ++ (.separator :: (List.replicate u .tick ++ output))))
          (List.replicate u ()) (List.replicate v ()) outer inner base) (n := 1) (by rfl))
  let hInc := by
    simpa only [List.append_nil, List.append_assoc] using
      (paresRun (a := paresCfg .incV none none test []
        (.separator :: (List.replicate v .tick ++ (.separator :: (List.replicate u .tick ++ output))))
        (List.replicate u ()) (List.replicate v ()) outer inner base)
        (b := paresCfg .interno none none test []
          (.separator :: (List.replicate v .tick ++ (.separator :: (List.replicate u .tick ++ output))))
          (List.replicate u ()) (() :: List.replicate v ()) outer inner base) (n := 1) (by rfl))
  let h₁ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ hU hUR
  let h₂ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₁ hM1
  let h₃ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₂ hV
  let h₄ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₃
    (by simpa [List.append_assoc] using hVR)
  let h₅ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₄ hM2
  let full := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₅ hInc
  simpa [parEmissaoSteps, parUnario, encodeUnaryFrame, encodeUnaryFrameBlock,
    List.reverse_append, List.reverse_replicate, List.replicate_succ, List.append_assoc] using full

/-- Uma linha de `k` pares a partir de `start`. -/
def linhaPares (u start k : ℕ) : List UnaryFrameSym :=
  (List.range k).flatMap fun offset => parUnario u (start + offset)

theorem linhaPares_succ (u start k : ℕ) :
    linhaPares u start (k + 1) = parUnario u start ++ linhaPares u (start + 1) k := by
  simp [linhaPares, List.range_succ_eq_map, List.flatMap_map, Nat.add_comm]
  apply List.flatMap_congr
  intro a _
  exact congrArg (parUnario u) (by omega)

/-- Tempo da linha interna, incluindo cada teste de término. -/
def innerSteps : ℕ → ℕ → ℕ → ℕ
  | _, _, 0 => 1
  | u, start, k + 1 => innerSteps u (start + 1) k + (parEmissaoSteps u start + 1)

/-- A linha interna emite todos os pares e termina em `limpaV`. -/
def linhaInterna_run (u start k : ℕ) (test : Bool) (output : List UnaryFrameSym)
    (outer base : List Unit) :
    StateTransition.EvalsToInTime (step paresProgram)
      (paresCfg .interno none none test [] output (List.replicate u ())
        (List.replicate start ()) outer (List.replicate k ()) base)
      (some (paresCfg .limpaV none none false []
        ((linhaPares u start k).reverse ++ output) (List.replicate u ())
        (List.replicate (start + k) ()) outer [] base))
      (innerSteps u start k) := by
  induction k generalizing start test output with
  | zero =>
      exact paresRun (by
        simp [innerSteps, linhaPares, parTick, paresCfg, paresProgram, step, stepOp, flip])
  | succ k ih =>
      let hdec := paresRun (a := paresCfg .interno none none test [] output
          (List.replicate u ()) (List.replicate start ()) outer (List.replicate (k + 1) ()) base)
        (b := paresCfg .copiaU none none true [] output (List.replicate u ())
          (List.replicate start ()) outer (List.replicate k ()) base) (n := 1) (by
            rw [List.replicate_succ]
            rfl)
      let hep := parEmissao_run u start true output outer (List.replicate k ()) base
      let hrec := ih (start + 1) true ((parUnario u start).reverse ++ output)
      let h₁ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ hdec hep
      let full := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₁ hrec
      rw [show start + 1 + k = start + (k + 1) by omega] at full
      simpa [innerSteps, linhaPares_succ, List.reverse_append, List.append_assoc,
        Nat.add_assoc, Nat.add_comm] using full

/-- Drenar `v`, incrementar `u` e voltar ao laço externo. -/
def limpaV_run (q u : ℕ) (buffer₂ : Option Unit) (test : Bool)
    (output : List UnaryFrameSym) (outer base : List Unit) :
    StateTransition.EvalsToInTime (step paresProgram)
      (paresCfg .limpaV none buffer₂ test [] output (List.replicate u ())
        (List.replicate q ()) outer [] base)
      (some (paresCfg .externo none none test [] output (List.replicate (u + 1) ())
        [] outer [] base)) (q + 2) := by
  induction q generalizing buffer₂ with
  | zero =>
      exact paresRun (by
        simp [parTick, paresCfg, paresProgram, step, stepOp, flip, List.replicate_succ])
  | succ q ih =>
      let hone := paresRun (a := paresCfg .limpaV none buffer₂ test [] output
          (List.replicate u ()) (List.replicate (q + 1) ()) outer [] base)
        (b := paresCfg .limpaV none (some ()) test [] output (List.replicate u ())
          (List.replicate q ()) outer [] base) (n := 1) (by
            rw [List.replicate_succ]
            rfl)
      let full := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ hone (ih (some ()))
      convert full using 1

/-- Drenagem de `u`, antes de limpar a base. -/
theorem limpaU_only_eval :
    ∀ (q n : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool) (output : List UnaryFrameSym),
      parTick^[q + 1]
        (some (paresCfg .limpaU buffer₁ buffer₂ test [] output (List.replicate q ()) []
          [] [] (List.replicate n ()))) =
      some (paresCfg .limpaBase none buffer₂ test [] output [] [] [] []
        (List.replicate n ())) := by
  intro q
  induction q with
  | zero =>
      intro n buffer₁ buffer₂ test output
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip]
  | succ q ih =>
      intro n buffer₁ buffer₂ test output
      rw [Function.iterate_succ_apply, List.replicate_succ]
      change parTick^[q + 1]
        (some (paresCfg .limpaU (some ()) buffer₂ test [] output (List.replicate q ()) []
          [] [] (List.replicate n ()))) = _
      exact ih n (some ()) buffer₂ test output

/-- Drenagem da base e parada canônica. -/
theorem limpaBase_eval :
    ∀ (n : ℕ) (buffer₁ buffer₂ : Option Unit) (test : Bool) (output : List UnaryFrameSym),
      parTick^[n + 2]
        (some (paresCfg .limpaBase buffer₁ buffer₂ test [] output [] [] [] []
          (List.replicate n ()))) =
      some (haltCfg paresProgram output) := by
  intro n
  induction n with
  | zero =>
      intro buffer₁ buffer₂ test output
      simp [parTick, paresCfg, paresProgram, step, stepOp, flip, haltCfg]
  | succ n ih =>
      intro buffer₁ buffer₂ test output
      rw [show n + 1 + 2 = (n + 2) + 1 by omega, Function.iterate_succ_apply,
        List.replicate_succ]
      change parTick^[n + 2]
        (some (paresCfg .limpaBase buffer₁ buffer₂ true [] output [] [] [] []
          (List.replicate n ()))) = _
      exact ih buffer₁ buffer₂ true output

/-- Blocos externos de `p` linhas a partir de `start`. -/
def blocoPares (n start p : ℕ) : List UnaryFrameSym :=
  (List.range p).flatMap fun offset => linhaPares (start + offset) 0 n

theorem blocoPares_succ (n start p : ℕ) :
    blocoPares n start (p + 1) = linhaPares start 0 n ++ blocoPares n (start + 1) p := by
  simp [blocoPares, List.range_succ_eq_map, List.flatMap_map, Nat.add_comm]
  apply List.flatMap_congr
  intro a _
  congr 1
  omega

/-- Tempo do laço externo, na forma exata das composições. -/
def outerSteps : ℕ → ℕ → ℕ → ℕ
  | n, start, 0 => (n + 2) + ((start + 1) + 1)
  | n, start, p + 1 =>
      outerSteps n (start + 1) p +
        ((n + 2) + (innerSteps start 0 n + ((5 * n + 2) + 1)))

/-- O laço externo emite a corrente reversa de todos os pares e para limpo. -/
def linhaExterna_run (n start p : ℕ) (test : Bool) (output : List UnaryFrameSym) :
    StateTransition.EvalsToInTime (step paresProgram)
      (paresCfg .externo none none test [] output (List.replicate start ()) []
        (List.replicate p ()) [] (List.replicate n ()))
      (some (haltCfg paresProgram ((blocoPares n start p).reverse ++ output)))
      (outerSteps n start p) := by
  induction p generalizing start test output with
  | zero =>
      let hdec := paresRun (a := paresCfg .externo none none test [] output
          (List.replicate start ()) [] [] [] (List.replicate n ()))
        (b := paresCfg .limpaU none none false [] output (List.replicate start ()) []
          [] [] (List.replicate n ())) (n := 1) (by rfl)
      let hU := paresRun (limpaU_only_eval start n none none false output)
      let hB := paresRun (limpaBase_eval n none none false output)
      let h₁ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ hdec hU
      let full := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₁ hB
      simpa [outerSteps, blocoPares] using full
  | succ p ih =>
      let hdec := paresRun (a := paresCfg .externo none none test [] output
          (List.replicate start ()) [] (List.replicate (p + 1) ()) [] (List.replicate n ()))
        (b := paresCfg .prepara none none true [] output (List.replicate start ()) []
          (List.replicate p ()) [] (List.replicate n ())) (n := 1) (by
            rw [List.replicate_succ]
            rfl)
      let hprep := paresRun (preparaCompletoPar_eval n none none true output
        (List.replicate start ()) (List.replicate p ()))
      let hinner := linhaInterna_run start 0 n false output (List.replicate p ())
        (List.replicate n ())
      let hclean := limpaV_run (0 + n) start none false
        ((linhaPares start 0 n).reverse ++ output) (List.replicate p ()) (List.replicate n ())
      let hrec := ih (start + 1) false ((linhaPares start 0 n).reverse ++ output)
      let h₁ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ hdec hprep
      let h₂ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₁ hinner
      let h₃ := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₂ hclean
      let full := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₃ hrec
      simpa [outerSteps, blocoPares_succ, List.reverse_append, List.append_assoc] using full

end Fronteira418

#print axioms Fronteira418.paresProgram
#print axioms Fronteira418.pares_carga_eval
