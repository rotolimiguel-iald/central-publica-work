import TGLExt.PombosNaFita418.Busca
import TGLExt.Fronteira418.PombosComparacao
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.ListMap

/-!
# O reconhecedor PHP na fita, dependendo só da máquina dos negativos (candidato, 19/12/2026)

Peça da cadeia dos pombos (`TGLExt.Fronteira418`, do operador com o Kimi). A
montagem `montaCandidatoPHP M₂` escreve o candidato PHP a partir de `(p, b)`; a
leitura `buscaPar_TM2` (módulo `Busca`) dá `(p, b)` a partir da fita; o comparador
`listEq_computableInPolyTime` compara duas listas. Aqui as três peças ficam numa
única TM2 polinomial:

* `esquerda_TM2`: a fita `x` vira `x.map some ++ [none]` (máquina do construtor,
  `3L + 4` passos);
* `direitaFita_TM2 M₂`: a fita vira o candidato `cand (buscaPar f)`, em `Option`;
* `parDaFita M₂`: o par `(codificaSoFormula f, cand (buscaPar f))` na codificação
  de `parListas`, pelo combinador de mesma entrada com código de dois símbolos;
* `reconhecedor_correto`: o bit do comparador é exatamente `reconhecePHP f`, para
  toda fórmula;
* ★ `reconhecePHP_TM2 M₂ : TM2ComputableInPolyTime codificaSoFormula codificaSaida
  reconhecePHP`.

A única hipótese é `M₂ : TM2ComputableInPolyTime entradaPHP id negativosComFinal`
(a máquina dos negativos, que o Kimi constrói em `NegativosTM2`/`Reset`/`Copia`).

Leitura franca: o reconhecedor separa a família PHP pela escrita exata; com
`decideSAT_de_reconhecePHP` a resposta positiva dá `decideSAT = false`. Não decide
fórmula fora da família; `AFronteira` segue [OPEN].
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-! ## A metade esquerda: a própria fita, marcada -/

/-- A fita em `Option`, seguida do separador `none`. -/
def esquerda (x : List Simbolo) : List (Option Simbolo) := x.map some ++ [none]

/-- Rótulos da máquina da metade esquerda. -/
inductive EsqLabel
  | move | pushNone | emit | push (s : Simbolo) | halt
  deriving DecidableEq, Fintype

/-- Estaciona a entrada, escreve `none` e devolve a entrada por cima, em `some`. -/
def esqProgram : CLRS.Chapter34.Turing.PolyBuilder.Program Simbolo (Option Simbolo) where
  Label := EsqLabel
  main := .move
  op
    | .move => .moveInputWork₁ .pushNone (fun _ => .move)
    | .pushNone => .pushOutput none .emit
    | .emit => .popWork₁ .halt .push
    | .push s => .pushOutput (some s) .emit
    | .halt => .halt

/-- Configuração da máquina da metade esquerda. -/
def esqCfg (l : EsqLabel) (b1 : Option Simbolo) (inp : List Simbolo)
    (out : List (Option Simbolo)) (w1 : List Simbolo) :
    CLRS.Chapter34.Turing.PolyBuilder.BuilderCfg esqProgram where
  label := some l
  buffer₁ := b1
  buffer₂ := none
  test := false
  input := inp
  output := out
  work₁ := w1
  work₂ := []
  counter₁ := []
  counter₂ := []
  counter₃ := []

/-- Um passo da máquina da metade esquerda. -/
abbrev esqAvanca : Option (CLRS.Chapter34.Turing.PolyBuilder.BuilderCfg esqProgram) →
    Option (CLRS.Chapter34.Turing.PolyBuilder.BuilderCfg esqProgram) :=
  flip Option.bind (CLRS.Chapter34.Turing.PolyBuilder.step esqProgram)

theorem esq_itera {m n : ℕ}
    {a b c : Option (CLRS.Chapter34.Turing.PolyBuilder.BuilderCfg esqProgram)}
    (h1 : esqAvanca^[m] a = b) (h2 : esqAvanca^[n] b = c) : esqAvanca^[n + m] a = c := by
  rw [Function.iterate_add_apply, h1, h2]

theorem esq_move (inp : List Simbolo) : ∀ (b1 : Option Simbolo) (moved : List Simbolo),
    esqAvanca^[inp.length + 1] (some (esqCfg .move b1 inp [] moved)) =
      some (esqCfg .pushNone none [] [] (inp.reverse ++ moved)) := by
  induction inp with
  | nil => intro b1 moved; rfl
  | cons s r ih =>
    intro b1 moved
    have h1 : esqAvanca^[1] (some (esqCfg .move b1 (s :: r) [] moved)) =
        some (esqCfg .move (some s) r [] (s :: moved)) := rfl
    rw [show (s :: r).length + 1 = (r.length + 1) + 1 from rfl, Function.iterate_add_apply, h1,
      ih (some s) (s :: moved)]
    all_goals simp [List.reverse_cons, List.append_assoc]

theorem esq_emit (w : List Simbolo) : ∀ (b1 : Option Simbolo) (out : List (Option Simbolo)),
    esqAvanca^[2 * w.length + 1] (some (esqCfg .emit b1 [] out w)) =
      some (esqCfg .halt none [] (w.reverse.map some ++ out) []) := by
  induction w with
  | nil => intro b1 out; rfl
  | cons s r ih =>
    intro b1 out
    have h2 : esqAvanca^[2] (some (esqCfg .emit b1 [] out (s :: r))) =
        some (esqCfg .emit (some s) [] (some s :: out) r) := rfl
    rw [show 2 * (s :: r).length + 1 = (2 * r.length + 1) + 2 by
        simp only [List.length_cons]; omega,
      Function.iterate_add_apply, h2, ih (some s) (some s :: out)]
    all_goals simp [List.reverse_cons, List.append_assoc]

/-- Passos da metade esquerda. -/
def esqSteps (x : List Simbolo) : ℕ := 3 * x.length + 4

theorem esq_execucao (x : List Simbolo) :
    esqAvanca^[esqSteps x] (some (CLRS.Chapter34.Turing.PolyBuilder.initialCfg esqProgram x)) =
      some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg esqProgram (esquerda x)) := by
  have hm := esq_move x none []
  have hp : esqAvanca^[1] (some (esqCfg .pushNone none [] [] (x.reverse ++ []))) =
      some (esqCfg .emit none [] [none] (x.reverse ++ [])) := rfl
  have he := esq_emit (x.reverse ++ []) none [none]
  have hh : esqAvanca^[1] (some (esqCfg .halt none []
      ((x.reverse ++ []).reverse.map some ++ [none]) [])) =
      some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg esqProgram
        ((x.reverse ++ []).reverse.map some ++ [none])) := rfl
  have h := esq_itera (esq_itera (esq_itera hm hp) he) hh
  have hinit : CLRS.Chapter34.Turing.PolyBuilder.initialCfg esqProgram x =
      esqCfg .move none x [] [] := rfl
  have hs : esqSteps x = 1 + (2 * (x.reverse ++ []).length + 1 + (1 + (x.length + 1))) := by
    simp only [esqSteps, List.append_nil, List.length_reverse]; omega
  rw [hinit, hs, h]
  simp [esquerda]

theorem esq_builderOutputs :
    CLRS.Chapter34.Turing.PolyBuilder.BuilderOutputs esqProgram esquerda esqSteps := by
  intro x
  exact ⟨⟨⟨esqSteps x, esq_execucao x⟩, le_rfl⟩⟩

noncomputable def esq_polyBound : CLRS.Chapter34.Turing.PolyBuilder.PolyBound esqSteps where
  polynomial := 3 * Polynomial.X + 4
  bound x := by
    simp [esqSteps, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X]

/-- A metade esquerda no contrato polinomial do Mathlib. -/
noncomputable def esquerda_TM2 : Turing.TM2ComputableInPolyTime id id esquerda :=
  CLRS.Chapter34.Turing.PolyBuilder.ComputableInPolyTime esqProgram esquerda esqSteps
    (CLRS.Chapter34.Turing.PolyBuilder.Outputs.of_builder_run esq_builderOutputs)
    esq_polyBound

/-- A metade esquerda com a entrada pública da fórmula. -/
noncomputable def esquerdaFita_TM2 :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => esquerda (codificaSoFormula f)) where
  tm := esquerda_TM2.tm
  inputAlphabet := esquerda_TM2.inputAlphabet
  outputAlphabet := esquerda_TM2.outputAlphabet
  time := esquerda_TM2.time
  outputsFun f := esquerda_TM2.outputsFun (codificaSoFormula f)

/-! ## A metade direita: o candidato lido da fita -/

/-- O candidato PHP de um par. -/
def candidatoPHP (q : ℕ × ℕ) : List Simbolo := positivosPar q ++ negativosComFinal q

/-- Leitura de `(p, b)`, montagem do candidato e passagem a `Option`, numa TM2. -/
noncomputable def direitaFita_TM2
    (M₂ : Turing.TM2ComputableInPolyTime entradaPHP id negativosComFinal) :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => (candidatoPHP (buscaPar f)).map some) :=
  let A := Classical.choice (Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    buscaPar_TM2 (montaCandidatoPHP M₂))
  let B := Classical.choice (Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch A
    (CLRS.Chapter34.Turing.PolyBuilder.listMap_computableInPolyTime
      (some : Simbolo → Option Simbolo)))
  { tm := B.tm
    inputAlphabet := B.inputAlphabet
    outputAlphabet := B.outputAlphabet
    time := B.time
    outputsFun := fun f => B.outputsFun f }

/-! ## O par na codificação do comparador -/

/-- Código de dois símbolos para `Option Simbolo` (nove valores, nove pares). -/
def opcaoPar : Option Simbolo →
    CLRS.Chapter34.Turing.PolyBuilder.UnaryFrameSym ×
      CLRS.Chapter34.Turing.PolyBuilder.UnaryFrameSym
  | none => (.frameEnd, .frameEnd)
  | some s => simboloPar s

/-- O decodificador. -/
def opcaoDePar : CLRS.Chapter34.Turing.PolyBuilder.UnaryFrameSym →
    CLRS.Chapter34.Turing.PolyBuilder.UnaryFrameSym → Option Simbolo
  | .frameEnd, .frameEnd => none
  | a, b => some (simboloDePar a b)

theorem opcaoDePar_opcaoPar (o : Option Simbolo) :
    opcaoDePar (opcaoPar o).1 (opcaoPar o).2 = o := by
  rcases o with _ | s
  · rfl
  · cases s <;> rfl

/-- O par `(fita, candidato)` na codificação de `parListas`, numa TM2. -/
noncomputable def parDaFita
    (M₂ : Turing.TM2ComputableInPolyTime entradaPHP id negativosComFinal) :
    Turing.TM2ComputableInPolyTime codificaSoFormula
      (fun p : List Simbolo × List Simbolo => parListas Simbolo p.1 p.2)
      (fun f => (codificaSoFormula f, candidatoPHP (buscaPar f))) :=
  let C := CLRS.Chapter34.Turing.PolyBuilder.fixedPairSameInputConcat_computableInPolyTime
    opcaoPar opcaoDePar opcaoDePar_opcaoPar esquerdaFita_TM2 (direitaFita_TM2 M₂)
  { tm := C.tm
    inputAlphabet := C.inputAlphabet
    outputAlphabet := C.outputAlphabet
    time := C.time
    outputsFun := fun f => C.outputsFun f }

/-! ## O bit do comparador é o reconhecimento -/

/-- Se a fórmula é o candidato do par lido, o par lido tem `b < p`. -/
theorem buscaPar_menor (f : List (List (ℕ × Bool)))
    (h : aFormulaNaFita (phpCNF (buscaPar f).1 (buscaPar f).2) = f) :
    (buscaPar f).2 < (buscaPar f).1 := by
  unfold buscaPar at h ⊢
  generalize hc : buscaConta .ini0 (codificaSoFormula f) 0 0 = c at h ⊢
  obtain ⟨p0, b0⟩ := c
  by_cases h1 : b0 < p0
  · rw [buscaAjusta_menor _ _ h1]
    exact h1
  · by_cases h2 : 1 ≤ p0
    · rw [buscaAjusta_maior _ _ h1 h2] at h
      have hl : buscaConta .ini0 (codificaSoFormula f) 0 0 = (p0, b0 + 1) := by
        rw [← h]
        exact busca_na_fita_PHP p0 (b0 + 1) h2
      rw [hc] at hl
      simp at hl
    · obtain rfl : p0 = 0 := by omega
      rw [buscaAjusta_zero] at h
      have hl : buscaConta .ini0 (codificaSoFormula f) 0 0 = (1, 1) := by
        rw [← h]
        exact busca_na_fita_PHP 1 1 le_rfl
      rw [hc] at hl
      simp at hl

/-- ★ Para toda fórmula, comparar a fita com o candidato do par lido é reconhecer a
família PHP. -/
theorem reconhecedor_correto (f : List (List (ℕ × Bool))) :
    decide (codificaSoFormula f = candidatoPHP (buscaPar f)) = reconhecePHP f := by
  rw [candidatoPHP, montagem_serial, decide_codificaSoFormula]
  cases hr : reconhecePHP f with
  | false =>
    apply decide_eq_false
    intro heq
    have hm := buscaPar_menor f heq.symm
    have h3 := reconhecePHP_da_familia _ _ hm
    rw [← heq] at h3
    exact absurd (hr.symm.trans h3) (by decide)
  | true =>
    obtain ⟨p, b, hbp, he⟩ := dados_de_reconhecePHP f hr
    have hq : buscaPar f = (p, b) := (congrArg buscaPar he).symm.trans (buscaPar_PHP p b hbp)
    exact decide_eq_true (he.symm.trans
      (congrArg (fun q : ℕ × ℕ => aFormulaNaFita (phpCNF q.1 q.2)) hq.symm))

/-- ★★ O reconhecedor PHP na fita, no contrato polinomial do Mathlib, dada a máquina
dos negativos. -/
noncomputable def reconhecePHP_TM2
    (M₂ : Turing.TM2ComputableInPolyTime entradaPHP id negativosComFinal) :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida reconhecePHP :=
  let R := Classical.choice (Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    (parDaFita M₂) (listEq_computableInPolyTime Simbolo))
  { tm := R.tm
    inputAlphabet := R.inputAlphabet
    outputAlphabet := R.outputAlphabet
    time := R.time
    outputsFun := fun f => by
      have h := R.outputsFun f
      rw [← reconhecedor_correto f]
      exact h }

/-- A resposta positiva da máquina é o bit público `decideSAT = false`. -/
theorem reconhecePHP_TM2_sem_falso_positivo (f : List (List (ℕ × Bool)))
    (h : reconhecePHP f = true) : decideSAT f = false :=
  decideSAT_de_reconhecePHP f h

end Fronteira418

#print axioms Fronteira418.esq_execucao
#print axioms Fronteira418.esquerda_TM2
#print axioms Fronteira418.direitaFita_TM2
#print axioms Fronteira418.opcaoDePar_opcaoPar
#print axioms Fronteira418.parDaFita
#print axioms Fronteira418.buscaPar_menor
#print axioms Fronteira418.reconhecedor_correto
#print axioms Fronteira418.reconhecePHP_TM2
#print axioms Fronteira418.reconhecePHP_TM2_sem_falso_positivo
