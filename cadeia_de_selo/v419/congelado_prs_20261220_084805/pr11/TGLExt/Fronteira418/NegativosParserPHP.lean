import TGLExt.Fronteira418.NegativosParser

/-!
# O parser recupera exatamente os parâmetros PHP
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- Ticks de índices não alteram o estado nem a saída do parser. -/
theorem parseRawAux_ticks (n : ℕ) (rest : List Simbolo) (flags : ParseFlags) (output : List Bool) :
    parseRawAux (List.replicate n .tick ++ rest) flags output = parseRawAux rest flags output := by
  induction n generalizing flags output with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, parseRawAux, ih]

/-- Um literal positivo só emite quando pertence à primeira cláusula. -/
theorem parseRawAux_litT (i : ℕ) (rest : List Simbolo) (flags : ParseFlags) (output : List Bool) :
    parseRawAux (codificaLiteral (i, true) ++ rest) flags output =
      parseRawAux rest flags (if flags.primeira then true :: output else output) := by
  simp [codificaLiteral, parseRawAux, parseRawAux_ticks]

/-- Um literal negativo só emite na primeira cláusula e invalida a positividade corrente. -/
theorem parseRawAux_litF (i : ℕ) (rest : List Simbolo) (flags : ParseFlags) (output : List Bool) :
    parseRawAux (codificaLiteral (i, false) ++ rest) flags output =
      parseRawAux rest (parseLitNeg flags) (if flags.primeira then true :: output else output) := by
  simp [codificaLiteral, parseRawAux, parseRawAux_ticks]

/-- Uma cláusula positiva no prefixo emite um `false`; na primeira, também `b` marcas `true`. -/
theorem parseRawAux_posClause (C : List (ℕ × Bool)) (rest : List Simbolo) :
    ∀ (flags : ParseFlags), flags.iniciais = true → flags.positiva = true →
      ∀ output : List Bool, (∀ l ∈ C, l.2 = true) →
      parseRawAux (codificaClausula C ++ rest) flags output =
        parseRawAux rest ⟨false, true, true⟩
          (false :: ((if flags.primeira then List.replicate C.length true else []) ++ output)) := by
  induction C with
  | nil =>
      intro flags hi hpo output hC
      simp [codificaClausula, parseRawAux, hi, hpo, parseFechaFlags]
  | cons l C ih =>
      intro flags hi hpo output hC
      rcases l with ⟨i, sign⟩
      have hs : sign = true := hC (i, sign) (by simp)
      subst sign
      have htail : ∀ l ∈ C, l.2 = true := by
        intro l hl
        exact hC l (by simp [hl])
      rw [show codificaClausula ((i, true) :: C) ++ rest =
        codificaLiteral (i, true) ++ (codificaClausula C ++ rest) by
          simp [codificaClausula, List.append_assoc]]
      rw [parseRawAux_litT]
      by_cases hp : flags.primeira
      · simpa [hp, List.replicate_succ, replicate_cons_normalize] using
          ih flags hi hpo (true :: output) htail
      · simpa [hp] using ih flags hi hpo output htail

/-- Todas as cláusulas positivas iniciais, todas com o mesmo comprimento `b`. -/
theorem parseRawAux_posList (b : ℕ) (Cs : List (List (ℕ × Bool))) (rest : List Simbolo) :
    ∀ (flags : ParseFlags), flags.iniciais = true → flags.positiva = true →
      ∀ output : List Bool, (∀ C ∈ Cs, C.length = b ∧ ∀ l ∈ C, l.2 = true) →
      parseRawAux (Cs.flatMap codificaClausula ++ rest) flags output =
        parseRawAux rest (if Cs = [] then flags else ⟨false, true, true⟩)
          (List.replicate Cs.length false ++
            (if Cs = [] then [] else if flags.primeira then List.replicate b true else []) ++ output) := by
  induction Cs with
  | nil => intro flags hi hpo output hCs; simp
  | cons C Cs ih =>
      intro flags hi hpo output hCs
      have hC : C.length = b ∧ ∀ l ∈ C, l.2 = true := hCs C (by simp)
      have htail : ∀ D ∈ Cs, D.length = b ∧ ∀ l ∈ D, l.2 = true := by
        intro D hD
        exact hCs D (by simp [hD])
      rw [List.flatMap_cons, List.append_assoc,
        parseRawAux_posClause C (Cs.flatMap codificaClausula ++ rest) flags hi hpo output hC.2]
      by_cases hp : flags.primeira
      · simp [hp]
        rw [ih ⟨false, true, true⟩ rfl rfl (false :: (List.replicate C.length true ++ output)) htail]
        cases Cs with
        | nil => simp [hC.1, List.replicate_succ]
        | cons D Cs =>
            simp [hC.1, List.replicate_succ, replicate_cons_normalize]
      · simp [hp]
        rw [ih ⟨false, true, true⟩ rfl rfl (false :: output) htail]
        cases Cs <;> simp [List.replicate_succ, replicate_cons_normalize]

/-- Cada bloco positivo serial tem comprimento `b` e somente literais positivos. -/
theorem blocoPHPSerial_valido (b base : ℕ) :
    (blocoPHPSerial b base).length = b ∧ ∀ l ∈ blocoPHPSerial b base, l.2 = true := by
  constructor
  · simp [blocoPHPSerial]
  · intro l hl
    simp only [blocoPHPSerial, List.mem_map] at hl
    obtain ⟨j, _, rfl⟩ := hl
    rfl

/-- Todos os blocos do prefixo PHP satisfazem a hipótese do parser. -/
theorem positivosPHPSerial_validos (p b : ℕ) :
    ∀ C ∈ positivosPHPSerial p b, C.length = b ∧ ∀ l ∈ C, l.2 = true := by
  intro C hC
  simp only [positivosPHPSerial, List.mem_map] at hC
  obtain ⟨i, _, rfl⟩ := hC
  exact blocoPHPSerial_valido b (b * i)

/-- Depois do prefixo positivo, nenhuma saída nova é produzida antes de `fimF`. -/
theorem parseRawAux_nonInitial (input suffix : List Simbolo) (flags : ParseFlags) (output : List Bool)
    (hi : flags.iniciais = false) (hp : flags.primeira = false) :
    parseRawAux (input ++ .fimF :: suffix) flags output = output := by
  induction input generalizing flags with
  | nil => simp [parseRawAux]
  | cons s rest ih =>
      cases s with
      | litT => simpa [parseRawAux, hp] using ih flags hi hp
      | litF =>
          have h := ih (parseLitNeg flags) (by simp [parseLitNeg, hi]) (by simp [parseLitNeg, hp])
          simpa [parseRawAux, hp] using h
      | fimC =>
          have h := ih (parseFechaFlags flags) (by simp [parseFechaFlags, hi]) (by simp [parseFechaFlags])
          simpa [parseRawAux, hi] using h
      | fimF => simp [parseRawAux]
      | tick | sep | um | zero => exact ih flags hi hp

/-- Uma cláusula já invalidada não emite nada e fecha fora do prefixo positivo. -/
theorem parseRawAux_badClause (C : List (ℕ × Bool)) (rest : List Simbolo) :
    ∀ (flags : ParseFlags), flags.positiva = false → flags.primeira = false →
      ∀ output : List Bool,
      parseRawAux (codificaClausula C ++ rest) flags output =
        parseRawAux rest ⟨false, false, true⟩ output := by
  induction C with
  | nil =>
      intro flags hpo hp output
      simp [codificaClausula, parseRawAux, hpo, parseFechaFlags]
  | cons l C ih =>
      intro flags hpo hp output
      rcases l with ⟨i, sign⟩
      cases sign with
      | true =>
          rw [show codificaClausula ((i, true) :: C) ++ rest =
            codificaLiteral (i, true) ++ (codificaClausula C ++ rest) by
              simp [codificaClausula, List.append_assoc]]
          rw [parseRawAux_litT]
          simpa [hp] using ih flags hpo hp output
      | false =>
          rw [show codificaClausula ((i, false) :: C) ++ rest =
            codificaLiteral (i, false) ++ (codificaClausula C ++ rest) by
              simp [codificaClausula, List.append_assoc]]
          rw [parseRawAux_litF]
          simpa [hp, parseLitNeg] using ih (parseLitNeg flags) rfl hp output

/-- Uma cláusula negativa não vazia fecha fora do prefixo, sem emitir marcadores. -/
theorem parseRawAux_negClause (C : List (ℕ × Bool)) (hne : C ≠ [])
    (rest : List Simbolo) (flags : ParseFlags) (hp : flags.primeira = false)
    (hC : ∀ l ∈ C, l.2 = false) (output : List Bool) :
    parseRawAux (codificaClausula C ++ rest) flags output =
      parseRawAux rest ⟨false, false, true⟩ output := by
  cases C with
  | nil => exact False.elim (hne rfl)
  | cons l C =>
      rcases l with ⟨i, sign⟩
      have hs : sign = false := hC (i, sign) (by simp)
      subst sign
      rw [show codificaClausula ((i, false) :: C) ++ rest =
        codificaLiteral (i, false) ++ (codificaClausula C ++ rest) by
          simp [codificaClausula, List.append_assoc]]
      rw [parseRawAux_litF]
      simpa [hp, parseLitNeg] using
        parseRawAux_badClause C rest (parseLitNeg flags) rfl hp output

/-- Todas as cláusulas negativas preservam a saída até `fimF`. -/
theorem parseRawAux_negList (Cs : List (List (ℕ × Bool))) (suffix : List Simbolo)
    (flags : ParseFlags) (hp : flags.primeira = false)
    (hCs : ∀ C ∈ Cs, C ≠ [] ∧ ∀ l ∈ C, l.2 = false) (output : List Bool) :
    parseRawAux (Cs.flatMap codificaClausula ++ .fimF :: suffix) flags output = output := by
  cases Cs with
  | nil => simp [parseRawAux]
  | cons C Cs =>
      rw [List.flatMap_cons, List.append_assoc]
      rw [parseRawAux_negClause C (hCs C (by simp)).1 _ flags hp (hCs C (by simp)).2 output]
      exact parseRawAux_nonInitial (Cs.flatMap codificaClausula) suffix
        ⟨false, false, true⟩ output rfl rfl

/-- Toda cláusula negativa serial PHP tem dois literais negativos. -/
theorem negativosPHPSerial_validos (p b : ℕ) :
    ∀ C ∈ paresNegativosSerial (p * b) b, C ≠ [] ∧ ∀ l ∈ C, l.2 = false := by
  intro C hC
  unfold paresNegativosSerial at hC
  obtain ⟨uv, _, hsome⟩ := List.mem_filterMap.mp hC
  by_cases h : uv.1 % b = uv.2 % b
  · simp [h] at hsome
    subst C
    simp
  · simp [h] at hsome

/-- Na forma PHP, a saída do parser é exatamente a entrada marcada `(p,b)`. -/
theorem parseRawSpec_php (p b : ℕ) (hb : b < p) :
    parseRawSpec (codificaSoFormula (aFormulaNaFita (phpCNF p b))) = marcadosPHP p b := by
  have hp : 0 < p := by omega
  have hlenPos : (positivosPHPSerial p b).length = p := by simp [positivosPHPSerial]
  have hne : positivosPHPSerial p b ≠ [] := by
    intro h
    have hlen := congrArg List.length h
    simp [positivosPHPSerial] at hlen
    omega
  unfold parseRawSpec
  rw [show codificaSoFormula (aFormulaNaFita (phpCNF p b)) =
      (positivosPHPSerial p b).flatMap codificaClausula ++
        ((negativosPHPSerial p b).flatMap codificaClausula ++ [.fimF, .sep]) by
    rw [codificaSoFormula, codificaEntrada, codificaFormula_php_serial]
    simp [List.append_assoc, codificaBits]]
  rw [parseRawAux_posList b (positivosPHPSerial p b)
    ((negativosPHPSerial p b).flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep])
    parseInit rfl rfl [] (positivosPHPSerial_validos p b)]
  simp only [parseInit, if_neg hne, List.append_nil]
  rw [negativosPHPSerial_eq p b]
  rw [parseRawAux_negList (paresNegativosSerial (p * b) b) [.sep]
    ⟨false, true, true⟩ rfl (negativosPHPSerial_validos p b)]
  simp [marcadosPHP, hlenPos]

end Fronteira418

#print axioms Fronteira418.parseRawAux_posClause
#print axioms Fronteira418.parseRawAux_posList
#print axioms Fronteira418.parseRawAux_nonInitial
#print axioms Fronteira418.parseRawSpec_php
