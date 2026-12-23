import TGLExt.Fronteira418.ColetaDoSentido
import TGLExt.Fronteira418.SelecaoEntreMaquinas

set_option autoImplicit false

/-!
# As duas projeções da resposta

A fórmula não contém `um` nem `zero`. Dois laços locais bastam: remover esses
símbolos devolve a fórmula; conservar somente eles devolve a resposta seguida
da testemunha acumulada.
-/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open CLRS.Chapter34.Turing.PolyBuilder

/-- Conserva os símbolos da fórmula e remove os bits. -/
def emitSoFormula (s : Simbolo) : List Simbolo :=
  if s == .um || s == .zero then [] else [s]

/-- Conserva somente os bits. -/
def emitSoBits (s : Simbolo) : List Simbolo :=
  if s == .um || s == .zero then [s] else []

/-- Corpo polinomial do filtro da fórmula. -/
def corpoSoFormula : LoopBody Simbolo Simbolo where
  emit := emitSoFormula
  cost _ := 1
  emit_length_le_cost := by intro s; cases s <;> simp [emitSoFormula]

/-- Corpo polinomial do filtro dos bits. -/
def corpoSoBits : LoopBody Simbolo Simbolo where
  emit := emitSoBits
  cost _ := 1
  emit_length_le_cost := by intro s; cases s <;> simp [emitSoBits]

private theorem flatMap_soFormula_de_lista {l : List Simbolo}
    (h : ∀ s ∈ l, emitSoFormula s = [s]) : l.flatMap emitSoFormula = l := by
  induction l with
  | nil => rfl
  | cons s l ih =>
    have hs : emitSoFormula s = [s] := h s (by simp)
    have hl : ∀ t ∈ l, emitSoFormula t = [t] := fun t ht => h t (by simp [ht])
    rw [List.flatMap_cons, hs, ih hl]
    rfl

private theorem flatMap_soBits_de_lista {l : List Simbolo}
    (h : ∀ s ∈ l, emitSoBits s = []) : l.flatMap emitSoBits = [] := by
  induction l with
  | nil => rfl
  | cons s l ih =>
    have hs : emitSoBits s = [] := h s (by simp)
    have hl : ∀ t ∈ l, emitSoBits t = [] := fun t ht => h t (by simp [ht])
    rw [List.flatMap_cons, hs, ih hl]
    rfl

private theorem emitSoFormula_de_nao_bit {s : Simbolo}
    (hum : s ≠ Simbolo.um) (hz : s ≠ Simbolo.zero) : emitSoFormula s = [s] := by
  simp [emitSoFormula, hum, hz]

private theorem emitSoBits_de_nao_bit {s : Simbolo}
    (hum : s ≠ Simbolo.um) (hz : s ≠ Simbolo.zero) : emitSoBits s = [] := by
  simp [emitSoBits, hum, hz]

private theorem um_nao_literal (p : ℕ × Bool) : Simbolo.um ∉ codificaLiteral p := by
  rcases p with ⟨i, b⟩
  cases b <;> simp [codificaLiteral]

private theorem zero_nao_literal (p : ℕ × Bool) : Simbolo.zero ∉ codificaLiteral p := by
  rcases p with ⟨i, b⟩
  cases b <;> simp [codificaLiteral]

private theorem um_nao_clause (C : List (ℕ × Bool)) : Simbolo.um ∉ codificaClausula C := by
  simp [codificaClausula, um_nao_literal]

private theorem zero_nao_clause (C : List (ℕ × Bool)) : Simbolo.zero ∉ codificaClausula C := by
  simp [codificaClausula, zero_nao_literal]

private theorem um_nao_formula (f : FormulaCrua) : Simbolo.um ∉ codificaFormula f := by
  simp [codificaFormula, um_nao_clause]

private theorem zero_nao_formula (f : FormulaCrua) : Simbolo.zero ∉ codificaFormula f := by
  simp [codificaFormula, zero_nao_clause]

private theorem soFormula_formula (f : FormulaCrua) :
    (codificaFormula f).flatMap emitSoFormula = codificaFormula f := by
  apply flatMap_soFormula_de_lista
  intro s hs
  apply emitSoFormula_de_nao_bit
  · intro h; subst s; exact um_nao_formula f hs
  · intro h; subst s; exact zero_nao_formula f hs

private theorem soBits_formula (f : FormulaCrua) :
    (codificaFormula f).flatMap emitSoBits = [] := by
  apply flatMap_soBits_de_lista
  intro s hs
  apply emitSoBits_de_nao_bit
  · intro h; subst s; exact um_nao_formula f hs
  · intro h; subst s; exact zero_nao_formula f hs

private theorem soFormula_bits (bs : List Bool) :
    (codificaBits bs).flatMap emitSoFormula = [] := by
  induction bs with
  | nil => rfl
  | cons b bs ih =>
    change emitSoFormula (if b then Simbolo.um else Simbolo.zero) ++
      (codificaBits bs).flatMap emitSoFormula = []
    rw [ih]
    cases b <;> rfl

private theorem soBits_bits (bs : List Bool) :
    (codificaBits bs).flatMap emitSoBits = codificaBits bs := by
  induction bs with
  | nil => rfl
  | cons b bs ih =>
    change emitSoBits (if b then Simbolo.um else Simbolo.zero) ++
      (codificaBits bs).flatMap emitSoBits =
        (if b then Simbolo.um else Simbolo.zero) :: codificaBits bs
    rw [ih]
    cases b <;> rfl

theorem soFormula_entrada (p : EstadoParcial) :
    (codificaEntrada p).flatMap emitSoFormula = codificaSoFormula p.1 := by
  unfold codificaEntrada codificaSoFormula
  simp only [List.flatMap_append, soFormula_formula, soFormula_bits] ; rfl

theorem soBits_entrada (p : EstadoParcial) :
    (codificaEntrada p).flatMap emitSoBits = codificaBits p.2 := by
  unfold codificaEntrada
  simp only [List.flatMap_append, soBits_formula, soBits_bits] ; rfl

/-- O filtro da fórmula recupera exatamente a fórmula do estado. -/
theorem soFormula_resposta (p : RespostaParcial) :
    (codificaRespostaParcial p).flatMap emitSoFormula = codificaSoFormula p.2.1 := by
  unfold codificaRespostaParcial
  rw [List.flatMap_append, soFormula_entrada]
  cases p.1 <;> rfl

/-- O filtro dos bits recupera exatamente a resposta seguida da testemunha. -/
theorem soBits_resposta (p : RespostaParcial) :
    (codificaRespostaParcial p).flatMap emitSoBits = codificaBits (p.1 :: p.2.2) := by
  unfold codificaRespostaParcial
  rw [List.flatMap_append, soBits_entrada]
  cases p.1 <;> rfl

/-- A projeção polinomial da fórmula da resposta. -/
noncomputable def formulaDaResposta :
    Turing.TM2ComputableInPolyTime codificaRespostaParcial id
      (fun p => codificaSoFormula p.2.1) := by
  let B := boundedLoop_computableInPolyTime corpoSoFormula
  exact
    { tm := B.tm
      inputAlphabet := B.inputAlphabet
      outputAlphabet := B.outputAlphabet
      time := B.time
      outputsFun := fun p => by
        simpa only [corpoSoFormula, soFormula_resposta, id_eq] using
          B.outputsFun (codificaRespostaParcial p) }

/-- A projeção polinomial da resposta seguida da testemunha. -/
noncomputable def bitsDaResposta :
    Turing.TM2ComputableInPolyTime codificaRespostaParcial id
      (fun p => codificaBits (p.1 :: p.2.2)) := by
  let B := boundedLoop_computableInPolyTime corpoSoBits
  exact
    { tm := B.tm
      inputAlphabet := B.inputAlphabet
      outputAlphabet := B.outputAlphabet
      time := B.time
      outputsFun := fun p => by
        simpa only [corpoSoBits, soBits_resposta, id_eq] using
          B.outputsFun (codificaRespostaParcial p) }

end Fronteira418

#print axioms Fronteira418.formulaDaResposta
#print axioms Fronteira418.bitsDaResposta
