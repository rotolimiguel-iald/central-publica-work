import TGLExt.Fronteira418.PombosSerial
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Machine

/-!
# Programa do gerador dos positivos PHP

A saída é construída por prefixação. Os blocos são percorridos em ordem
reversa, e cada bloco começa emitindo seu terminador. O índice corrente começa
em `p·b`; antes de cada literal é decrementado, copiado para ticks e restaurado.
A carga completa da entrada marcada é provada aqui; os laços vêm depois.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.APonteAoTM2
open CLRS.Chapter34.Turing.PolyBuilder

inductive PositivosLabel : Type
  | inicio | carga | pombo | buraco
  | prepara | guardaP | preparaBloco | preparaBuraco | incPreparacao | restauraPreparacaoB
  | restauraP | incP
  | exterior | bloco | interior | guardaB | decAtual
  | copiaAtual | guardaTick | emiteTick | marca | restauraAtual | incAtual
  | restauraB | limpaFinal | fim | invalido
  deriving DecidableEq, Fintype

/-- Programa com dois contadores de dados, um de cópia e duas pilhas de buracos. -/
def positivosProgram : Program Bool Simbolo where
  Label := PositivosLabel
  main := .inicio
  op
    | .inicio => .jump .carga
    | .carga => .popInput .prepara fun bit =>
        match bit with | false => .pombo | true => .buraco
    | .pombo => .inc₁ .carga
    | .buraco => .pushWork₁ true .carga
    | .prepara => .dec₁ .restauraP .guardaP
    | .guardaP => .inc₂ .preparaBloco
    | .preparaBloco => .popWork₁ .restauraPreparacaoB (fun _ => .preparaBuraco)
    | .preparaBuraco => .pushWork₂ true .incPreparacao
    | .incPreparacao => .inc₃ .preparaBloco
    | .restauraPreparacaoB => .moveWork₂Work₁ .prepara (fun _ => .restauraPreparacaoB)
    | .restauraP => .dec₂ .exterior .incP
    | .incP => .inc₁ .restauraP
    | .exterior => .dec₁ .limpaFinal .bloco
    | .bloco => .pushOutput .fimC .interior
    | .interior => .popWork₁ .restauraB (fun _ => .guardaB)
    | .guardaB => .pushWork₂ true .decAtual
    | .decAtual => .dec₃ .invalido .copiaAtual
    | .copiaAtual => .dec₃ .marca .guardaTick
    | .guardaTick => .inc₂ .emiteTick
    | .emiteTick => .pushOutput .tick .copiaAtual
    | .marca => .pushOutput .litT .restauraAtual
    | .restauraAtual => .dec₂ .interior .incAtual
    | .incAtual => .inc₃ .restauraAtual
    | .restauraB => .moveWork₂Work₁ .exterior (fun _ => .restauraB)
    | .limpaFinal => .popWork₁ .fim (fun _ => .limpaFinal)
    | .fim | .invalido => .halt

/-- Configuração completa, com todos os campos de trabalho explícitos. -/
def positivosCfg (label : PositivosLabel)
    (buffer₁ buffer₂ : Option Bool) (test : Bool)
    (input : List Bool) (output : List Simbolo)
    (work₁ work₂ : List Bool) (pombos copia atual : List Unit) :
    BuilderCfg positivosProgram where
  label := some label
  buffer₁ := buffer₁
  buffer₂ := buffer₂
  test := test
  input := input
  output := output
  work₁ := work₁
  work₂ := work₂
  counter₁ := pombos
  counter₂ := copia
  counter₃ := atual

/-- Transição opcional iterável do construtor. -/
abbrev posTick (c : Option (BuilderCfg positivosProgram)) : Option (BuilderCfg positivosProgram) :=
  c.bind (step positivosProgram)

/-- Acumuladores da carga; o símbolo mais recente fica no fim da descrição. -/
def cargaP : List Bool → List Unit
  | [] => []
  | false :: xs => cargaP xs ++ [()]
  | true :: xs => cargaP xs

def cargaB : List Bool → List Bool
  | [] => []
  | false :: xs => cargaB xs
  | true :: xs => cargaB xs ++ [true]

theorem cargaP_append (xs ys : List Bool) :
    cargaP (xs ++ ys) = cargaP ys ++ cargaP xs := by
  induction xs with
  | nil => simp [cargaP]
  | cons bit bits ih => cases bit <;> simp [cargaP, ih, List.append_assoc]

theorem cargaB_append (xs ys : List Bool) :
    cargaB (xs ++ ys) = cargaB ys ++ cargaB xs := by
  induction xs with
  | nil => simp [cargaB]
  | cons bit bits ih => cases bit <;> simp [cargaB, ih, List.append_assoc]

theorem cargaP_replicate_false (p : ℕ) :
    cargaP (List.replicate p false) = List.replicate p () := by
  induction p with
  | zero => rfl
  | succ p ih =>
      change cargaP (List.replicate p false) ++ [()] = List.replicate (p + 1) ()
      rw [ih, List.replicate_succ']

theorem cargaP_replicate_true (b : ℕ) : cargaP (List.replicate b true) = [] := by
  induction b with
  | zero => rfl
  | succ b ih => exact ih

theorem cargaB_replicate_false (p : ℕ) : cargaB (List.replicate p false) = [] := by
  induction p with
  | zero => rfl
  | succ p ih => exact ih

theorem cargaB_replicate_true (b : ℕ) :
    cargaB (List.replicate b true) = List.replicate b true := by
  induction b with
  | zero => rfl
  | succ b ih =>
      change cargaB (List.replicate b true) ++ [true] = List.replicate (b + 1) true
      rw [ih, List.replicate_succ']

/-- A carga inteira custa dois passos por marcador e um passo final. -/
theorem carga_eval :
    ∀ (xs : List Bool) (buffer₁ buffer₂ : Option Bool) (test : Bool)
      (output : List Simbolo) (work₁ work₂ : List Bool) (pombos copia atual : List Unit),
      posTick^[2 * xs.length + 1]
        (some (positivosCfg .carga buffer₁ buffer₂ test xs output work₁ work₂ pombos copia atual)) =
      some (positivosCfg .prepara none buffer₂ test [] output
        (cargaB xs ++ work₁) work₂ (cargaP xs ++ pombos) copia atual) := by
  intro xs
  induction xs with
  | nil =>
      intro buffer₁ buffer₂ test output work₁ work₂ pombos copia atual
      rfl
  | cons bit bits ih =>
      intro buffer₁ buffer₂ test output work₁ work₂ pombos copia atual
      cases bit with
      | false =>
          rw [List.length_cons, show 2 * (bits.length + 1) + 1 = (2 * bits.length + 1) + 1 + 1 by omega,
            Function.iterate_succ_apply, Function.iterate_succ_apply]
          change posTick^[2 * bits.length + 1]
            (some (positivosCfg .carga (some false) buffer₂ test bits output work₁ work₂
              (() :: pombos) copia atual)) = _
          simpa [cargaP, cargaB, List.append_assoc] using
            ih (some false) buffer₂ test output work₁ work₂ (() :: pombos) copia atual
      | true =>
          rw [List.length_cons, show 2 * (bits.length + 1) + 1 = (2 * bits.length + 1) + 1 + 1 by omega,
            Function.iterate_succ_apply, Function.iterate_succ_apply]
          change posTick^[2 * bits.length + 1]
            (some (positivosCfg .carga (some true) buffer₂ test bits output
              (true :: work₁) work₂ pombos copia atual)) = _
          simpa [cargaP, cargaB, List.append_assoc] using
            ih (some true) buffer₂ test output (true :: work₁) work₂ pombos copia atual

/-- Na entrada PHP, a carga produz exatamente `p` pombos e `b` buracos. -/
theorem carga_marcadosPHP_eval (p b : ℕ)
    (buffer₁ buffer₂ : Option Bool) (test : Bool)
    (output : List Simbolo) (work₁ work₂ : List Bool) (pombos copia atual : List Unit) :
    posTick^[2 * (p + b) + 1]
      (some (positivosCfg .carga buffer₁ buffer₂ test (marcadosPHP p b)
        output work₁ work₂ pombos copia atual)) =
    some (positivosCfg .prepara none buffer₂ test [] output
      (List.replicate b true ++ work₁) work₂ (List.replicate p () ++ pombos) copia atual) := by
  have h := carga_eval (marcadosPHP p b) buffer₁ buffer₂ test output work₁ work₂
    pombos copia atual
  rw [marcadosPHP, cargaP_append, cargaB_append, cargaP_replicate_false,
    cargaP_replicate_true, cargaB_replicate_false, cargaB_replicate_true] at h
  simpa [marcadosPHP, List.length_append] using h

/-- Copiar `q` unidades emite `q` ticks e preserva a quantidade em `counter₂`. -/
theorem copiaAtual_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Bool) (test : Bool)
      (output : List Simbolo) (work₁ work₂ : List Bool) (pombos copia : List Unit),
      posTick^[3 * q + 1]
        (some (positivosCfg .copiaAtual buffer₁ buffer₂ test [] output work₁ work₂
          pombos copia (List.replicate q ()))) =
      some (positivosCfg .marca buffer₁ buffer₂ false [] (List.replicate q .tick ++ output)
        work₁ work₂ pombos (List.replicate q () ++ copia) []) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test output work₁ work₂ pombos copia
      simp [posTick, positivosCfg, positivosProgram, step, stepOp]
  | succ q ih =>
      intro buffer₁ buffer₂ test output work₁ work₂ pombos copia
      rw [show 3 * (q + 1) + 1 = (3 * q + 1) + 1 + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, Function.iterate_succ_apply]
      change posTick^[3 * q + 1]
        (some (positivosCfg .copiaAtual buffer₁ buffer₂ true [] (.tick :: output)
          work₁ work₂ pombos (() :: copia) (List.replicate q ()))) = _
      simpa [List.replicate_succ', List.append_assoc] using
        ih buffer₁ buffer₂ true (.tick :: output) work₁ work₂ pombos (() :: copia)

/-- Restaurar `q` unidades devolve o índice sem tocar a saída. -/
theorem restauraAtual_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Bool) (test : Bool)
      (output : List Simbolo) (work₁ work₂ : List Bool) (pombos atual : List Unit),
      posTick^[2 * q + 1]
        (some (positivosCfg .restauraAtual buffer₁ buffer₂ test [] output work₁ work₂
          pombos (List.replicate q ()) atual)) =
      some (positivosCfg .interior buffer₁ buffer₂ false [] output work₁ work₂
        pombos [] (List.replicate q () ++ atual)) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test output work₁ work₂ pombos atual
      simp [posTick, positivosCfg, positivosProgram, step, stepOp]
  | succ q ih =>
      intro buffer₁ buffer₂ test output work₁ work₂ pombos atual
      rw [show 2 * (q + 1) + 1 = (2 * q + 1) + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply]
      change posTick^[2 * q + 1]
        (some (positivosCfg .restauraAtual buffer₁ buffer₂ true [] output work₁ work₂
          pombos (List.replicate q ()) (() :: atual))) = _
      simpa [List.replicate_succ', List.append_assoc] using
        ih buffer₁ buffer₂ true output work₁ work₂ pombos (() :: atual)

/-- Um literal completo guarda seu buraco e deixa o índice no valor emitido. -/
theorem literal_eval (base : ℕ) (buffer₁ buffer₂ : Option Bool) (test : Bool)
    (output : List Simbolo) (work₁ work₂ : List Bool) (pombos : List Unit) :
    posTick^[5 * base + 6]
      (some (positivosCfg .interior buffer₁ buffer₂ test [] output (true :: work₁) work₂
        pombos [] (List.replicate (base + 1) ()))) =
    some (positivosCfg .interior (some true) buffer₂ false []
      (codificaLiteral (base, true) ++ output) work₁ (true :: work₂) pombos []
      (List.replicate base ())) := by
  let C := 3 * base + 1
  let D := 2 * base + 1
  have hpre : posTick^[3]
      (some (positivosCfg .interior buffer₁ buffer₂ test [] output (true :: work₁) work₂
        pombos [] (List.replicate (base + 1) ()))) =
      some (positivosCfg .copiaAtual (some true) buffer₂ true [] output work₁ (true :: work₂)
        pombos [] (List.replicate base ())) := by
    rfl
  have hcopy := copiaAtual_eval base (some true) buffer₂ true output work₁ (true :: work₂)
    pombos []
  have hmarca : posTick^[1]
      (some (positivosCfg .marca (some true) buffer₂ false []
        (List.replicate base .tick ++ output) work₁ (true :: work₂) pombos
        (List.replicate base () ++ []) [])) =
      some (positivosCfg .restauraAtual (some true) buffer₂ false []
        (codificaLiteral (base, true) ++ output) work₁ (true :: work₂) pombos
        (List.replicate base ()) []) := by
    simp [posTick, positivosCfg, positivosProgram, step, stepOp, codificaLiteral]
  have hrestore := restauraAtual_eval base (some true) buffer₂ false
    (codificaLiteral (base, true) ++ output) work₁ (true :: work₂) pombos []
  let inicio := positivosCfg .interior buffer₁ buffer₂ test [] output (true :: work₁) work₂
    pombos [] (List.replicate (base + 1) ())
  change posTick^[5 * base + 6] (some inicio) = _
  calc
    posTick^[5 * base + 6] (some inicio) = posTick^[D + (1 + (C + 3))] (some inicio) :=
      congrArg (fun n => posTick^[n] (some inicio)) (by dsimp [C, D]; omega)
    _ = posTick^[D] (posTick^[1 + (C + 3)] (some inicio)) :=
      Function.iterate_add_apply posTick D (1 + (C + 3)) (some inicio)
    _ = posTick^[D] (posTick^[1] (posTick^[C + 3] (some inicio))) :=
      congrArg (fun z => posTick^[D] z)
        (Function.iterate_add_apply posTick 1 (C + 3) (some inicio))
    _ = posTick^[D] (posTick^[1] (posTick^[C] (posTick^[3] (some inicio)))) :=
      congrArg (fun z => posTick^[D] (posTick^[1] z))
        (Function.iterate_add_apply posTick C 3 (some inicio))
    _ = _ := by
      rw [hpre]
      change posTick^[D] (posTick^[1] (posTick^[3 * base + 1] _)) = _
      rw [hcopy, hmarca]
      simpa only [D, List.append_nil] using hrestore

/-- Literais consecutivos de `base` até `base+k-1`. -/
def literaisSerial (base k : ℕ) : List Simbolo :=
  (List.range k).flatMap fun j => codificaLiteral (base + j, true)

/-- Custo exato do laço interno, incluindo seu teste final vazio. -/
def interiorSteps : ℕ → ℕ → ℕ
  | _, 0 => 1
  | base, k + 1 => interiorSteps base k + (5 * (base + k) + 6)

/-- O teste só muda depois que ao menos um literal foi processado. -/
def interiorTest : ℕ → Bool → Bool
  | 0, test => test
  | _ + 1, _ => false

@[simp] theorem interiorTest_false (k : ℕ) : interiorTest k false = false := by
  cases k <;> rfl

/-- O laço interno emite os literais em ordem e guarda todos os buracos. -/
theorem interior_eval :
    ∀ (k base : ℕ) (buffer₁ buffer₂ : Option Bool) (test : Bool)
      (output : List Simbolo) (work₂ : List Bool) (pombos : List Unit),
      posTick^[interiorSteps base k]
        (some (positivosCfg .interior buffer₁ buffer₂ test [] output
          (List.replicate k true) work₂ pombos [] (List.replicate (base + k) ()))) =
      some (positivosCfg .restauraB none buffer₂ (interiorTest k test) []
        (literaisSerial base k ++ output) [] (List.replicate k true ++ work₂) pombos []
        (List.replicate base ())) := by
  intro k
  induction k with
  | zero =>
      intro base buffer₁ buffer₂ test output work₂ pombos
      simp [interiorSteps, literaisSerial, interiorTest, posTick, positivosCfg,
        positivosProgram, step, stepOp]
  | succ k ih =>
      intro base buffer₁ buffer₂ test output work₂ pombos
      rw [show base + (k + 1) = (base + k) + 1 by omega]
      change posTick^[interiorSteps base (k + 1)]
        (some (positivosCfg .interior buffer₁ buffer₂ test [] output
          (true :: List.replicate k true) work₂ pombos []
          (List.replicate (base + k + 1) ()))) = _
      rw [interiorSteps, Function.iterate_add_apply, literal_eval,
        show interiorTest (k + 1) test = false from rfl]
      simpa [literaisSerial, List.range_succ, List.flatMap_append, List.replicate_succ',
        List.append_assoc, interiorTest_false] using
        ih base (some true) buffer₂ false (codificaLiteral (base + k, true) ++ output)
          (true :: work₂) pombos

/-- Cada linha de preparação soma `k` unidades e guarda `k` buracos. -/
theorem preparaBloco_eval :
    ∀ (k : ℕ) (buffer₁ buffer₂ : Option Bool) (test : Bool)
      (output : List Simbolo) (work₂ : List Bool) (pombos copia atual : List Unit),
      posTick^[3 * k + 1]
        (some (positivosCfg .preparaBloco buffer₁ buffer₂ test [] output
          (List.replicate k true) work₂ pombos copia atual)) =
      some (positivosCfg .restauraPreparacaoB none buffer₂ test [] output []
        (List.replicate k true ++ work₂) pombos copia (List.replicate k () ++ atual)) := by
  intro k
  induction k with
  | zero =>
      intro buffer₁ buffer₂ test output work₂ pombos copia atual
      simp [posTick, positivosCfg, positivosProgram, step, stepOp]
  | succ k ih =>
      intro buffer₁ buffer₂ test output work₂ pombos copia atual
      rw [show 3 * (k + 1) + 1 = (3 * k + 1) + 1 + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, Function.iterate_succ_apply]
      change posTick^[3 * k + 1]
        (some (positivosCfg .preparaBloco (some true) buffer₂ test [] output
          (List.replicate k true) (true :: work₂) pombos copia (() :: atual))) = _
      simpa [List.replicate_succ', List.append_assoc] using
        ih (some true) buffer₂ test output (true :: work₂) pombos copia (() :: atual)

/-- Restaurar a pilha de preparação não altera o índice acumulado. -/
theorem restauraPreparacaoB_eval :
    ∀ (xs acc : List Bool) (buffer₁ buffer₂ : Option Bool) (test : Bool)
      (output : List Simbolo) (pombos copia atual : List Unit),
      posTick^[xs.length + 1]
        (some (positivosCfg .restauraPreparacaoB buffer₁ buffer₂ test [] output acc xs
          pombos copia atual)) =
      some (positivosCfg .prepara buffer₁ none test [] output (xs.reverse ++ acc) []
        pombos copia atual) := by
  intro xs
  induction xs with
  | nil =>
      intro acc buffer₁ buffer₂ test output pombos copia atual
      simp [posTick, positivosCfg, positivosProgram, step, stepOp]
  | cons x xs ih =>
      intro acc buffer₁ buffer₂ test output pombos copia atual
      rw [List.length_cons, Function.iterate_succ_apply]
      change posTick^[xs.length + 1]
        (some (positivosCfg .restauraPreparacaoB buffer₁ (some x) test [] output
          (x :: acc) xs pombos copia atual)) = _
      simpa [List.reverse_cons, List.append_assoc] using
        ih (x :: acc) buffer₁ (some x) test output pombos copia atual

/-- Devolver `q` pombos ao contador externo. -/
theorem restauraP_eval :
    ∀ (q : ℕ) (buffer₁ buffer₂ : Option Bool) (test : Bool)
      (output : List Simbolo) (work₁ work₂ : List Bool) (pombos atual : List Unit),
      posTick^[2 * q + 1]
        (some (positivosCfg .restauraP buffer₁ buffer₂ test [] output work₁ work₂
          pombos (List.replicate q ()) atual)) =
      some (positivosCfg .exterior buffer₁ buffer₂ false [] output work₁ work₂
        (List.replicate q () ++ pombos) [] atual) := by
  intro q
  induction q with
  | zero =>
      intro buffer₁ buffer₂ test output work₁ work₂ pombos atual
      simp [posTick, positivosCfg, positivosProgram, step, stepOp]
  | succ q ih =>
      intro buffer₁ buffer₂ test output work₁ work₂ pombos atual
      rw [show 2 * (q + 1) + 1 = (2 * q + 1) + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply]
      change posTick^[2 * q + 1]
        (some (positivosCfg .restauraP buffer₁ buffer₂ true [] output work₁ work₂
          (() :: pombos) (List.replicate q ()) atual)) = _
      simpa [List.replicate_succ', List.append_assoc] using
        ih buffer₁ buffer₂ true output work₁ work₂ (() :: pombos) atual

/-- Custo da preparação, antes de devolver os pombos. -/
def preparaSteps : ℕ → ℕ → ℕ
  | 0, _ => 1
  | p + 1, b => preparaSteps p b + ((b + 1) + ((3 * b + 1) + 2))

/-- A preparação acumula `p·b` e guarda os `p` pombos para restauração. -/
theorem prepara_eval :
    ∀ (p b : ℕ) (test : Bool) (output : List Simbolo) (copia atual : List Unit),
      posTick^[preparaSteps p b]
        (some (positivosCfg .prepara none none test [] output
          (List.replicate b true) [] (List.replicate p ()) copia atual)) =
      some (positivosCfg .restauraP none none false [] output
        (List.replicate b true) [] [] (List.replicate p () ++ copia)
        (List.replicate (p * b) () ++ atual)) := by
  intro p
  induction p with
  | zero =>
      intro b test output copia atual
      simp [preparaSteps, posTick, positivosCfg, positivosProgram, step, stepOp]
  | succ p ih =>
      intro b test output copia atual
      let inicio := positivosCfg .prepara none none test [] output
        (List.replicate b true) [] (List.replicate (p + 1) ()) copia atual
      have hpre : posTick^[2] (some inicio) =
          some (positivosCfg .preparaBloco none none true [] output
            (List.replicate b true) [] (List.replicate p ()) (() :: copia) atual) := by
        rfl
      have hbloco := preparaBloco_eval b none none true output [] (List.replicate p ())
        (() :: copia) atual
      have hrestaura := restauraPreparacaoB_eval (List.replicate b true) [] none none true output
        (List.replicate p ()) (() :: copia) (List.replicate b () ++ atual)
      rw [List.reverse_replicate] at hrestaura
      simp only [List.append_nil, List.length_replicate] at hbloco hrestaura
      change posTick^[preparaSteps (p + 1) b] (some inicio) = _
      calc
        posTick^[preparaSteps (p + 1) b] (some inicio) =
            posTick^[preparaSteps p b + ((b + 1) + ((3 * b + 1) + 2))] (some inicio) := rfl
        _ = posTick^[preparaSteps p b]
              (posTick^[(b + 1) + ((3 * b + 1) + 2)] (some inicio)) :=
          Function.iterate_add_apply _ _ _ _
        _ = posTick^[preparaSteps p b]
              (posTick^[b + 1] (posTick^[(3 * b + 1) + 2] (some inicio))) :=
          congrArg (fun z => posTick^[preparaSteps p b] z)
            (Function.iterate_add_apply posTick (b + 1) ((3 * b + 1) + 2) (some inicio))
        _ = posTick^[preparaSteps p b]
              (posTick^[b + 1] (posTick^[3 * b + 1] (posTick^[2] (some inicio)))) :=
          congrArg (fun z => posTick^[preparaSteps p b] (posTick^[b + 1] z))
            (Function.iterate_add_apply posTick (3 * b + 1) 2 (some inicio))
        _ = _ := by
          rw [hpre, hbloco, hrestaura]
          have hp : List.replicate p () ++ (() :: copia) =
              List.replicate (p + 1) () ++ copia := by
            rw [List.replicate_succ']
            simp only [List.append_assoc, List.singleton_append]
          have hpb : List.replicate (p * b) () ++ (List.replicate b () ++ atual) =
              List.replicate ((p + 1) * b) () ++ atual := by
            simp only [Nat.succ_mul, List.replicate_add, List.append_assoc]
          rw [ih b true output (() :: copia) (List.replicate b () ++ atual), hp, hpb]

/-- Custo completo da inicialização, com os pombos já restaurados. -/
def preparaCompletoSteps (p b : ℕ) := (2 * p + 1) + preparaSteps p b

/-- Depois da carga, a inicialização entrega `p`, `b` e o índice `p·b`. -/
theorem preparaCompleto_eval (p b : ℕ) (test : Bool)
    (output : List Simbolo) (atual : List Unit) :
    posTick^[preparaCompletoSteps p b]
      (some (positivosCfg .prepara none none test [] output
        (List.replicate b true) [] (List.replicate p ()) [] atual)) =
    some (positivosCfg .exterior none none false [] output
      (List.replicate b true) [] (List.replicate p ()) []
      (List.replicate (p * b) () ++ atual)) := by
  rw [preparaCompletoSteps, Function.iterate_add_apply, prepara_eval]
  simpa using restauraP_eval p none none false output (List.replicate b true) [] []
    (List.replicate (p * b) () ++ atual)

/-- Restauração dos buracos depois do laço interno. -/
theorem restauraB_eval :
    ∀ (xs acc : List Bool) (buffer₁ buffer₂ : Option Bool) (test : Bool)
      (output : List Simbolo) (pombos copia atual : List Unit),
      posTick^[xs.length + 1]
        (some (positivosCfg .restauraB buffer₁ buffer₂ test [] output acc xs
          pombos copia atual)) =
      some (positivosCfg .exterior buffer₁ none test [] output (xs.reverse ++ acc) []
        pombos copia atual) := by
  intro xs
  induction xs with
  | nil =>
      intro acc buffer₁ buffer₂ test output pombos copia atual
      simp [posTick, positivosCfg, positivosProgram, step, stepOp]
  | cons x xs ih =>
      intro acc buffer₁ buffer₂ test output pombos copia atual
      rw [List.length_cons, Function.iterate_succ_apply]
      change posTick^[xs.length + 1]
        (some (positivosCfg .restauraB buffer₁ (some x) test [] output
          (x :: acc) xs pombos copia atual)) = _
      simpa [List.reverse_cons, List.append_assoc] using
        ih (x :: acc) buffer₁ (some x) test output pombos copia atual

/-- A parte positiva já codificada para a fita. -/
def blocosPositivosCodificados (p b : ℕ) : List Simbolo :=
  (positivosPHPSerial p b).flatMap codificaClausula

/-- O laço interno seguido de `fimC` é uma cláusula codificada. -/
theorem literaisSerial_bloco (base b : ℕ) :
    literaisSerial base b ++ [Simbolo.fimC] = codificaClausula (blocoPHPSerial b base) := by
  simp [literaisSerial, blocoPHPSerial, codificaClausula, List.flatMap_map]

/-- Configuração parada, com apenas a saída ocupada. -/
def positivosHalt (output : List Simbolo) : BuilderCfg positivosProgram where
  label := none
  buffer₁ := none
  buffer₂ := none
  test := false
  input := []
  output := output
  work₁ := []
  work₂ := []
  counter₁ := []
  counter₂ := []
  counter₃ := []

/-- Drenagem dos marcadores que restam quando os blocos terminam. -/
theorem limpaFinal_eval :
    ∀ (xs : List Bool) (buffer₁ buffer₂ : Option Bool) (test : Bool) (output : List Simbolo),
      posTick^[xs.length + 2]
        (some (positivosCfg .limpaFinal buffer₁ buffer₂ test [] output xs [] [] [] [])) =
      some (positivosHalt output) := by
  intro xs
  induction xs with
  | nil =>
      intro buffer₁ buffer₂ test output
      simp [posTick, positivosCfg, positivosHalt, positivosProgram, step, stepOp]
  | cons x xs ih =>
      intro buffer₁ buffer₂ test output
      rw [List.length_cons, Function.iterate_succ_apply]
      change posTick^[xs.length + 2]
        (some (positivosCfg .limpaFinal (some x) buffer₂ test [] output xs [] [] [] [])) = _
      simpa using ih (some x) buffer₂ test output

/-- Custo do laço externo, incluindo a parada final. -/
def exteriorSteps : ℕ → ℕ → ℕ
  | 0, b => b + 3
  | p + 1, b => exteriorSteps p b + ((b + 1) + (interiorSteps (p * b) b + 2))

/-- O laço externo produz os blocos positivos em ordem crescente. -/
theorem exterior_eval :
    ∀ (p b : ℕ) (test : Bool) (output : List Simbolo),
      posTick^[exteriorSteps p b]
        (some (positivosCfg .exterior none none test [] output
          (List.replicate b true) [] (List.replicate p ()) [] (List.replicate (p * b) ()))) =
      some (positivosHalt (blocosPositivosCodificados p b ++ output)) := by
  intro p
  induction p with
  | zero =>
      intro b test output
      simp only [List.replicate_zero, Nat.zero_mul]
      have hlimpa := limpaFinal_eval (List.replicate b true) none none false output
      simp only [List.length_replicate] at hlimpa
      change posTick^[exteriorSteps 0 b]
        (some (positivosCfg .exterior none none test [] output
          (List.replicate b true) [] [] [] [])) = _
      rw [exteriorSteps, show b + 3 = (b + 2) + 1 by omega, Function.iterate_add_apply]
      change posTick^[b + 2]
        (some (positivosCfg .limpaFinal none none false [] output
          (List.replicate b true) [] [] [] [])) = _
      simpa [blocosPositivosCodificados, positivosPHPSerial] using hlimpa
  | succ p ih =>
      intro b test output
      rw [Nat.succ_mul]
      let inicio := positivosCfg .exterior none none test [] output
        (List.replicate b true) [] (List.replicate (p + 1) ()) []
        (List.replicate (p * b + b) ())
      have hpre : posTick^[2] (some inicio) =
          some (positivosCfg .interior none none true [] (Simbolo.fimC :: output)
            (List.replicate b true) [] (List.replicate p ()) []
            (List.replicate (p * b + b) ())) := by
        rfl
      have hinner := interior_eval b (p * b) none none true (Simbolo.fimC :: output) []
        (List.replicate p ())
      simp only [List.append_nil] at hinner
      have hrestaura := restauraB_eval (List.replicate b true) [] none none
        (interiorTest b true)
        (literaisSerial (p * b) b ++ Simbolo.fimC :: output) (List.replicate p ()) []
        (List.replicate (p * b) ())
      simp only [List.reverse_replicate, List.append_nil, List.length_replicate] at hrestaura
      have hrec := ih b (interiorTest b true)
        (literaisSerial (p * b) b ++ Simbolo.fimC :: output)
      have hsem : blocosPositivosCodificados p b ++
          (literaisSerial (p * b) b ++ Simbolo.fimC :: output) =
          blocosPositivosCodificados (p + 1) b ++ output := by
        simp [blocosPositivosCodificados, positivosPHPSerial, literaisSerial,
          blocoPHPSerial, codificaClausula, List.range_succ, List.map_append,
          List.flatMap_append, List.flatMap_map, Nat.mul_comm, List.append_assoc]
      change posTick^[exteriorSteps (p + 1) b] (some inicio) = _
      calc
        posTick^[exteriorSteps (p + 1) b] (some inicio) =
            posTick^[exteriorSteps p b + ((b + 1) + (interiorSteps (p * b) b + 2))]
              (some inicio) := rfl
        _ = posTick^[exteriorSteps p b]
              (posTick^[(b + 1) + (interiorSteps (p * b) b + 2)] (some inicio)) :=
          Function.iterate_add_apply _ _ _ _
        _ = posTick^[exteriorSteps p b]
              (posTick^[b + 1] (posTick^[interiorSteps (p * b) b + 2] (some inicio))) :=
          congrArg (fun z => posTick^[exteriorSteps p b] z)
            (Function.iterate_add_apply posTick (b + 1) (interiorSteps (p * b) b + 2)
              (some inicio))
        _ = posTick^[exteriorSteps p b]
              (posTick^[b + 1]
                (posTick^[interiorSteps (p * b) b] (posTick^[2] (some inicio)))) :=
          congrArg (fun z => posTick^[exteriorSteps p b] (posTick^[b + 1] z))
            (Function.iterate_add_apply posTick (interiorSteps (p * b) b) 2 (some inicio))
        _ = _ := by
          rw [hpre, hinner, hrestaura, hrec, hsem]

/-- As cargas medem as duas classes de marcadores. -/
theorem cargaP_length (xs : List Bool) :
    (cargaP xs).length = (xs.filter fun bit => !bit).length := by
  induction xs with
  | nil => rfl
  | cons bit bits ih => cases bit <;> simp [cargaP, ih]

theorem cargaB_length (xs : List Bool) :
    (cargaB xs).length = (xs.filter id).length := by
  induction xs with
  | nil => rfl
  | cons bit bits ih => cases bit <;> simp [cargaB, ih]

theorem cargaP_add_cargaB_length (xs : List Bool) :
    (cargaP xs).length + (cargaB xs).length = xs.length := by
  rw [cargaP_length, cargaB_length]
  induction xs with
  | nil => rfl
  | cons bit bits ih => cases bit <;> simp at ih ⊢ <;> omega

theorem cargaP_eq_replicate (xs : List Bool) :
    cargaP xs = List.replicate (cargaP xs).length () := by
  exact List.eq_replicate_length.mpr fun token _ => Subsingleton.elim token ()

theorem cargaB_all_true (xs : List Bool) : ∀ x ∈ cargaB xs, x = true := by
  induction xs with
  | nil => simp [cargaB]
  | cons bit bits ih =>
      cases bit with
      | false =>
          intro x hx
          exact ih x hx
      | true =>
          intro x hx
          change x ∈ cargaB bits ++ [true] at hx
          rcases List.mem_append.mp hx with h | h
          · exact ih x h
          · simpa using h

theorem cargaB_eq_replicate (xs : List Bool) :
    cargaB xs = List.replicate (cargaB xs).length true := by
  exact List.eq_replicate_length.mpr (cargaB_all_true xs)

/-- Tempo total para qualquer entrada, contado pelos dois tipos de marcador. -/
def positivosInputSteps (input : List Bool) : ℕ :=
  let p := (cargaP input).length
  let b := (cargaB input).length
  exteriorSteps p b + (preparaCompletoSteps p b + ((2 * input.length + 1) + 1))

/-- Saída total para qualquer entrada booleana. -/
def positivosInputOutput (input : List Bool) : List Simbolo :=
  blocosPositivosCodificados (cargaP input).length (cargaB input).length

/-- Execução completa do construtor: início, carga, preparação e blocos. -/
theorem positivosProgram_eval (input : List Bool) :
    posTick^[positivosInputSteps input]
      (some (initialCfg positivosProgram input)) =
    some (positivosHalt (positivosInputOutput input)) := by
  let p := (cargaP input).length
  let b := (cargaB input).length
  have hstart : posTick^[1]
      (some (initialCfg positivosProgram input)) =
      some (positivosCfg .carga none none false input [] [] [] [] [] []) := by
    rfl
  have hload := carga_eval input none none false [] [] [] [] [] []
  simp only [List.append_nil] at hload
  rw [cargaP_eq_replicate input, cargaB_eq_replicate input] at hload
  have hprep := preparaCompleto_eval p b false [] []
  simp only [List.append_nil] at hprep
  have houter := exterior_eval p b false []
  change posTick^[positivosInputSteps input] _ = _
  rw [positivosInputSteps]
  change posTick^[exteriorSteps p b +
    (preparaCompletoSteps p b + ((2 * input.length + 1) + 1))] _ = _
  rw [Function.iterate_add_apply, Function.iterate_add_apply, Function.iterate_add_apply,
    hstart]
  rw [hload]
  rw [hprep, houter]
  simp [positivosInputOutput, p, b]

/-- Na entrada marcada, a saída pública é exatamente a fórmula dos positivos. -/
theorem positivosProgram_marcadosPHP (p b : ℕ) :
    positivosInputOutput (marcadosPHP p b) = blocosPositivosCodificados p b := by
  have hp : (cargaP (marcadosPHP p b)).length = p := by
    rw [marcadosPHP, cargaP_append, cargaP_replicate_false, cargaP_replicate_true]
    simp
  have hb : (cargaB (marcadosPHP p b)).length = b := by
    rw [marcadosPHP, cargaB_append, cargaB_replicate_false, cargaB_replicate_true]
    simp
  simp [positivosInputOutput, hp, hb]

end Fronteira418

#print axioms Fronteira418.positivosProgram
#print axioms Fronteira418.carga_eval
#print axioms Fronteira418.carga_marcadosPHP_eval
#print axioms Fronteira418.copiaAtual_eval
#print axioms Fronteira418.restauraAtual_eval
#print axioms Fronteira418.literal_eval
#print axioms Fronteira418.interior_eval
