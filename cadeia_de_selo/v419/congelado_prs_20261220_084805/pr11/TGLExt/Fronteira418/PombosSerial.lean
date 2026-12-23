import TGLExt.Fronteira418.PombosRelogioProduto

/-!
# Forma serial dos candidatos PHP

Os blocos positivos são escritos como `List.range`, com índices naturais. A
igualdade é com a fórmula crua original, não apenas uma equivalência de SAT.
Os negativos permanecem na ordem original nesta etapa.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2

/-- Um bloco positivo serial: `base, base+1, ..., base+b-1`. -/
def blocoPHPSerial (b base : ℕ) : List (ℕ × Bool) :=
  (List.range b).map fun j => (base + j, true)

/-- O valor do índice `varPHP i j` é `j + b·i`. -/
theorem varPHP_val {p b : ℕ} (i : Fin p) (j : Fin b) :
    (varPHP i j).val = j.val + b * i.val := by
  rfl

/-- A forma serial do bloco é literalmente a forma crua original. -/
theorem blocoPHPSerial_eq {p b : ℕ} (i : Fin p) :
    blocoPHPSerial b (b * i.val) =
      (blocoPHP (p := p) (b := b) i).map fun l : Literal (p * b) => (l.var.val, l.pos) := by
  apply List.ext_getElem
  · simp [blocoPHPSerial, blocoPHP]
  · intro j hserial horiginal
    simp [blocoPHPSerial, blocoPHP, varPHP_val, Nat.add_comm]

/-- Todos os blocos positivos em ordem crescente de pombo. -/
def positivosPHPSerial (p b : ℕ) : List (List (ℕ × Bool)) :=
  (List.range p).map fun i => blocoPHPSerial b (b * i)

/-- A parte negativa, mantida separada sem mudar sua ordem. -/
def negativosPHP (p b : ℕ) : CNF (p * b) :=
  ((List.finRange (p * b)) ×ˢ (List.finRange (p * b))).filterMap fun uv =>
    if compPHP uv.1 = compPHP uv.2 then some (parNegativoPHP uv.1 uv.2) else none

/-- A parte negativa já convertida à fita crua. -/
def negativosPHPSerial (p b : ℕ) : List (List (ℕ × Bool)) :=
  aFormulaNaFita (negativosPHP p b)

/-- Os positivos seriais são a imagem crua dos blocos originais. -/
theorem positivosPHPSerial_eq (p b : ℕ) :
    positivosPHPSerial p b =
      aFormulaNaFita (List.ofFn fun i : Fin p => blocoPHP (p := p) (b := b) i) := by
  unfold positivosPHPSerial aFormulaNaFita
  rw [List.ofFn_eq_pmap]
  apply List.ext_getElem
  · simp [List.length_pmap]
  · intro j hserial hof
    simp only [List.getElem_map, List.getElem_range]
    rw [List.getElem_pmap]
    simpa using (blocoPHPSerial_eq (p := p) (b := b) ⟨j, by simpa using hof⟩)

/-- A fórmula crua inteira é a concatenação serial dos dois grupos. -/
theorem phpCNF_serial (p b : ℕ) :
    aFormulaNaFita (phpCNF p b) = positivosPHPSerial p b ++ negativosPHPSerial p b := by
  calc
    aFormulaNaFita (phpCNF p b) =
        aFormulaNaFita (List.ofFn fun i : Fin p => blocoPHP (p := p) (b := b) i) ++
          aFormulaNaFita (negativosPHP p b) := by
      unfold phpCNF negativosPHP
      simp only [aFormulaNaFita, List.map_append]
    _ = positivosPHPSerial p b ++ negativosPHPSerial p b := by
      rw [← positivosPHPSerial_eq p b]
      rfl

/-- A serialização da fórmula também se divide exatamente nos dois grupos. -/
theorem codificaFormula_php_serial (p b : ℕ) :
    codificaFormula (aFormulaNaFita (phpCNF p b)) =
      (positivosPHPSerial p b).flatMap codificaClausula ++
        (negativosPHPSerial p b).flatMap codificaClausula ++ [Simbolo.fimF] := by
  rw [phpCNF_serial, codificaFormula, List.flatMap_append, List.append_assoc]

end Fronteira418

#print axioms Fronteira418.varPHP_val
#print axioms Fronteira418.blocoPHPSerial_eq
#print axioms Fronteira418.positivosPHPSerial_eq
#print axioms Fronteira418.phpCNF_serial
#print axioms Fronteira418.codificaFormula_php_serial
