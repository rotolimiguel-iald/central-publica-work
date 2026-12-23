import TGLExt.Fronteira418.NegativosParserPHP

/-!
# Composição do parser com a candidata e com o poço
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- Toda saída é uma palavra marcada seguida do acumulador anterior. Se a primeira
cláusula já terminou, nenhuma marca `true` futura pode aparecer. -/
theorem parseRawAux_marked :
    ∀ (input : List Simbolo) (flags : ParseFlags) (output : List Bool),
      ∃ p b : ℕ, (flags.primeira = false → b = 0) ∧
        parseRawAux input flags output = marcadosPHP p b ++ output := by
  intro input
  induction input with
  | nil =>
      intro flags output
      exact ⟨0, 0, by simp, by simp [parseRawAux, marcadosPHP]⟩
  | cons s rest ih =>
      intro flags output
      cases s with
      | fimF => exact ⟨0, 0, by simp, by simp [parseRawAux, marcadosPHP]⟩
      | litT =>
          by_cases hp : flags.primeira
          · obtain ⟨p, b, _, h⟩ := ih flags (true :: output)
            refine ⟨p, b + 1, ?_, ?_⟩
            · intro hf
              simp [hp] at hf
            · rw [parseRawAux, if_pos hp, h]
              simp [marcadosPHP, List.replicate_succ', List.append_assoc, replicate_cons_normalize]
          · obtain ⟨p, b, hb, h⟩ := ih flags output
            have hb0 : b = 0 := hb (Bool.eq_false_of_not_eq_true hp)
            subst b
            exact ⟨p, 0, by simp, by rw [parseRawAux, if_neg hp, h]⟩
      | litF =>
          by_cases hp : flags.primeira
          · obtain ⟨p, b, _, h⟩ := ih (parseLitNeg flags) (true :: output)
            refine ⟨p, b + 1, ?_, ?_⟩
            · intro hf
              simp [hp] at hf
            · rw [parseRawAux, if_pos hp, h]
              simp [marcadosPHP, List.replicate_succ', List.append_assoc, replicate_cons_normalize]
          · obtain ⟨p, b, hb, h⟩ := ih (parseLitNeg flags) output
            have hb0 : b = 0 := hb (Bool.eq_false_of_not_eq_true hp)
            subst b
            exact ⟨p, 0, by simp, by rw [parseRawAux, if_neg hp, h]⟩
      | fimC =>
          by_cases hp : flags.iniciais = true ∧ flags.positiva = true
          · obtain ⟨p, b, hb, h⟩ := ih (parseFechaFlags flags) (false :: output)
            have hb0 : b = 0 := hb rfl
            subst b
            refine ⟨p + 1, 0, by simp, ?_⟩
            simpa [parseRawAux, hp.1, hp.2, marcadosPHP, List.replicate_succ,
              replicate_cons_normalize] using h
          · obtain ⟨p, b, hb, h⟩ := ih (parseFechaFlags flags) output
            have hb0 : b = 0 := hb rfl
            subst b
            exact ⟨p, 0, by simp, by simpa [parseRawAux, hp] using h⟩
      | tick | sep | um | zero =>
          obtain ⟨p, b, hb, h⟩ := ih flags output
          exact ⟨p, b, hb, h⟩

/-- Existência da forma marcada da saída pública do parser. -/
theorem parseRawSpec_marked (input : List Simbolo) :
    ∃ p b : ℕ, parseRawSpec input = marcadosPHP p b := by
  obtain ⟨p, b, _, h⟩ := parseRawAux_marked input parseInit []
  exact ⟨p, b, by simpa [parseRawSpec] using h⟩

/-- Uma fita booleana com a forma `marcadosPHP`. -/
def MarkedBool := { input : List Bool // ∃ p b : ℕ, input = marcadosPHP p b }

/-- Saída do parser, acompanhada da prova de sua forma. -/
def parseMarked (input : List Simbolo) : MarkedBool := ⟨parseRawSpec input, parseRawSpec_marked input⟩

/-- A TM2 do parser com a especificação enriquecida pela prova. -/
noncomputable def parseMarked_TM2 :
    Turing.TM2ComputableInPolyTime id (fun v : MarkedBool => v.1) parseMarked where
  tm := parseRaw_computableInPolyTime.tm
  inputAlphabet := parseRaw_computableInPolyTime.inputAlphabet
  outputAlphabet := parseRaw_computableInPolyTime.outputAlphabet
  time := parseRaw_computableInPolyTime.time
  outputsFun input := parseRaw_computableInPolyTime.outputsFun input

/-- Contagens representadas por uma fita marcada. -/
def markedCounts (v : MarkedBool) : ℕ × ℕ :=
  ((v.1.filter fun bit => !bit).length, (v.1.filter id).length)

/-- As contagens recuperam os parâmetros testemunhados pela prova do subtipo. -/
theorem markedCounts_eq (v : MarkedBool) : v.1 = marcadosPHP (markedCounts v).1 (markedCounts v).2 := by
  obtain ⟨p, b, h⟩ := v.2
  simp [markedCounts, marcadosPHP, h]

/-- A fita marcada é a entrada PHP dos parâmetros contados. -/
theorem marked_encoding_eq (v : MarkedBool) : v.1 = entradaPHP (markedCounts v) := by
  exact markedCounts_eq v

/-- Candidata associada a uma fita marcada. -/
def candidateMarked (v : MarkedBool) : List Simbolo :=
  codificaSoFormula (aFormulaNaFita (phpCNF (markedCounts v).1 (markedCounts v).2))

/-- A máquina da candidata aceita qualquer membro do subtipo marcado. -/
noncomputable def candidateMarked_TM2 :
    Turing.TM2ComputableInPolyTime (fun v : MarkedBool => v.1) id candidateMarked where
  tm := candidatoPHP_TM2.tm
  inputAlphabet := candidatoPHP_TM2.inputAlphabet
  outputAlphabet := candidatoPHP_TM2.outputAlphabet
  time := candidatoPHP_TM2.time
  outputsFun v := by
    have h := candidatoPHP_TM2.outputsFun (markedCounts v)
    rw [marked_encoding_eq v]
    exact h

/-- Parser seguido do gerador de candidata. -/
noncomputable def candidateViaParser_TM2 :
    Turing.TM2ComputableInPolyTime id id (fun input => candidateMarked (parseMarked input)) := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    parseMarked_TM2 candidateMarked_TM2
  exact Classical.choice composed

/-- O poço aceita diretamente qualquer fita do subtipo marcado. -/
noncomputable def pocoMarked_TM2 :
    Turing.TM2ComputableInPolyTime (fun v : MarkedBool => v.1) id
      (fun v => algoritmoPHPmarcado v.1) where
  tm := pombosMarcados_TM2.tm
  inputAlphabet := pombosMarcados_TM2.inputAlphabet
  outputAlphabet := pombosMarcados_TM2.outputAlphabet
  time := pombosMarcados_TM2.time
  outputsFun v := pombosMarcados_TM2.outputsFun v.1

/-- Parser seguido do poço. -/
noncomputable def pocoViaParser_TM2 :
    Turing.TM2ComputableInPolyTime id id
      (fun input => algoritmoPHPmarcado (parseRawSpec input)) := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    parseMarked_TM2 pocoMarked_TM2
  exact Classical.choice composed

/-- Em PHP, as contagens recuperadas são exatamente `(p,b)`. -/
theorem markedCounts_parseMarked_php (p b : ℕ) (hb : b < p) :
    markedCounts (parseMarked (codificaSoFormula (aFormulaNaFita (phpCNF p b)))) = (p, b) := by
  simp [markedCounts, parseMarked, parseRawSpec_php p b hb, marcadosPHP]

/-- A candidata gerada a partir da fita PHP é a própria fórmula. -/
theorem candidateViaParser_php (p b : ℕ) (hb : b < p) :
    candidateMarked (parseMarked (codificaSoFormula (aFormulaNaFita (phpCNF p b)))) =
      codificaSoFormula (aFormulaNaFita (phpCNF p b)) := by
  rw [candidateMarked, markedCounts_parseMarked_php p b hb]

/-- O parser seguido do poço realiza o bit público da fórmula PHP. -/
theorem pocoViaParser_php (p b : ℕ) (hb : b < p) :
    algoritmoPHPmarcado (parseRawSpec (codificaSoFormula (aFormulaNaFita (phpCNF p b)))) =
      codificaSaida (decideSAT (aFormulaNaFita (phpCNF p b))) := by
  rw [parseRawSpec_php p b hb]
  exact pombosMarcados_realizam_decideSAT p b hb

end Fronteira418

#print axioms Fronteira418.parseRawAux_marked
#print axioms Fronteira418.parseMarked_TM2
#print axioms Fronteira418.candidateMarked_TM2
#print axioms Fronteira418.candidateViaParser_TM2
#print axioms Fronteira418.pocoViaParser_TM2
#print axioms Fronteira418.candidateViaParser_php
#print axioms Fronteira418.pocoViaParser_php
