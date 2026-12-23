import TGLExt.Fronteira418.PombosPHP

/-!
# Reconhecimento da forma PHP na fórmula crua

`reconhecePHP f` procura `p,b ≤ L`, com `b < p`, tais que a fórmula crua seja
exatamente `aFormulaNaFita (phpCNF p b)`, onde `L` é o comprimento da entrada.

A resposta positiva é correta e já vem acompanhada da execução linear do poço.
Neste módulo ainda não há uma cota polinomial para o custo da procura.
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- A fórmula crua tem no máximo tantas cláusulas quanto células da sua escrita. -/
theorem length_le_codificaSoFormula (f : List (List (ℕ × Bool))) :
    f.length ≤ (codificaSoFormula f).length := by
  have he : codificaSoFormula f = f.flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep] := by
    simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits]
  rw [he]
  have h : f.length ≤ (f.flatMap codificaClausula).length := by
    induction f with
    | nil => simp
    | cons C f ih =>
      simp only [List.flatMap_cons, List.length_cons, List.length_append]
      have hC : 1 ≤ (codificaClausula C).length := by simp [codificaClausula]
      have hfi : f.length ≤ (f.flatMap codificaClausula).length :=
        ih (by simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits])
      have hsum := Nat.add_le_add hfi hC
      simpa [Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using hsum
  simp only [List.length_append, List.length_cons, List.length_nil]
  omega

/-- O número de pombos cabe no comprimento da entrada pública. -/
theorem pombos_le_codigo (p b : ℕ) :
    p ≤ (codificaSoFormula (aFormulaNaFita (phpCNF p b))).length := by
  have hp : p ≤ (phpCNF p b).length := by simp [phpCNF]
  have hm : (aFormulaNaFita (phpCNF p b)).length = (phpCNF p b).length := by
    simp [aFormulaNaFita]
  have hf := length_le_codificaSoFormula (aFormulaNaFita (phpCNF p b))
  omega

/-- O reconhecedor finito da forma PHP, na entrada pública. -/
def reconhecePHP (f : List (List (ℕ × Bool))) : Bool :=
  let L := (codificaSoFormula f).length
  (List.range (L + 1)).any fun p =>
    (List.range (L + 1)).any fun b =>
      decide (b < p) && decide (aFormulaNaFita (phpCNF p b) = f)

/-- Toda resposta positiva contém os parâmetros e a igualdade com a fórmula. -/
theorem dados_de_reconhecePHP (f : List (List (ℕ × Bool))) (h : reconhecePHP f = true) :
    ∃ p b : ℕ, b < p ∧ aFormulaNaFita (phpCNF p b) = f := by
  unfold reconhecePHP at h
  rw [List.any_eq_true] at h
  obtain ⟨p, _, h⟩ := h
  rw [List.any_eq_true] at h
  obtain ⟨b, _, h⟩ := h
  have hb := (Bool.and_eq_true _ _).mp h
  exact ⟨p, b, of_decide_eq_true hb.1, of_decide_eq_true hb.2⟩

/-- O reconhecedor não dá falso positivo: a resposta é `decideSAT = false`. -/
theorem decideSAT_de_reconhecePHP (f : List (List (ℕ × Bool))) (h : reconhecePHP f = true) :
    decideSAT f = false := by
  obtain ⟨p, b, hbp, he⟩ := dados_de_reconhecePHP f h
  rw [← he]
  exact decideSAT_php p b hbp

/-- A forma PHP é sempre reconhecida na sua própria entrada pública. -/
theorem reconhecePHP_da_familia (p b : ℕ) (h : b < p) :
    reconhecePHP (aFormulaNaFita (phpCNF p b)) = true := by
  unfold reconhecePHP
  rw [List.any_eq_true]
  have hp := pombos_le_codigo p b
  refine ⟨p, List.mem_range.mpr (by omega), ?_⟩
  rw [List.any_eq_true]
  refine ⟨b, List.mem_range.mpr (by omega), ?_⟩
  simp [h]

/-- O reconhecimento positivo já produz a execução linear do poço, com o bit da
fórmula pública. -/
theorem execucao_de_reconhecePHP (f : List (List (ℕ × Bool))) (h : reconhecePHP f = true) :
    ∃ p b : ℕ, ∃ k : ℕ, ∃ c : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ,
      HaltsInSteps finTM2_Poco (initCfg finTM2_Poco (tokensPoco p b)) c k ∧
      c.stk PocoK.saida = codificaSaida (decideSAT f) ∧
      1 ≤ k ∧ k ≤ 2 * (p + b) + 3 := by
  obtain ⟨p, b, hbp, he⟩ := dados_de_reconhecePHP f h
  obtain ⟨k, c, hh, ho, hpos, hle⟩ := php_no_poco_execucao p b hbp
  refine ⟨p, b, k, c, hh, ?_, hpos, ?_⟩
  · rw [← he]
    exact ho
  · rw [php_prazo_explicito] at hle
    exact hle

#eval reconhecePHP (aFormulaNaFita (phpCNF 2 1))

end Fronteira418

#print axioms Fronteira418.length_le_codificaSoFormula
#print axioms Fronteira418.pombos_le_codigo
#print axioms Fronteira418.reconhecePHP
#print axioms Fronteira418.dados_de_reconhecePHP
#print axioms Fronteira418.decideSAT_de_reconhecePHP
#print axioms Fronteira418.reconhecePHP_da_familia
#print axioms Fronteira418.execucao_de_reconhecePHP
