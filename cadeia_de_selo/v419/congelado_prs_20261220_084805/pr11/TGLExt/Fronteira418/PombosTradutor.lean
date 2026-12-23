import TGLExt.Fronteira418.PombosCusto

/-!
# A tradução explícita da fórmula crua aos tokens do poço

`encontraPHP` procura um par `(p,b)` no produto finito dos intervalos até `L`.
`traduzPHP` transforma o par encontrado nos tokens `p+b` da máquina do poço.
A função é computável e a resposta `some` é correta. Não há extração clássica de
uma prova existencial no caminho da tradução.
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- O predicado testado em cada par `(p,b)`. -/
def candidatoValido (f : List (List (ℕ × Bool))) (q : ℕ × ℕ) : Bool :=
  decide (q.2 < q.1) && decide (aFormulaNaFita (phpCNF q.1 q.2) = f)

/-- A busca do primeiro par que representa a fórmula crua. -/
def encontraPHP (f : List (List (ℕ × Bool))) : Option (ℕ × ℕ) :=
  let L := (codificaSoFormula f).length
  ((List.range (L + 1)) ×ˢ (List.range (L + 1))).find? (candidatoValido f)

/-- A tradução efetiva: um par encontrado vira a palavra do poço. -/
def traduzPHP (f : List (List (ℕ × Bool))) : Option (List TokPoco) :=
  (encontraPHP f).map fun q => tokensPoco q.1 q.2

/-- Quem foi encontrado satisfez o predicado. -/
theorem predicado_de_find {α : Type} (p : α → Bool) : ∀ (l : List α) (a : α),
    l.find? p = some a → p a = true := by
  intro l
  induction l with
  | nil => intro a h; simp [List.find?] at h
  | cons b bs ih =>
    intro a h
    cases hb : p b with
    | true =>
      rw [List.find?_cons_of_pos hb] at h
      have hba : b = a := Option.some.inj h
      rw [← hba]
      exact hb
    | false =>
      rw [List.find?_cons_of_neg (by simp [hb])] at h
      exact ih a h

/-- Existência de uma prova de predicado dá uma resposta `some`. -/
theorem find_existe {α : Type} (p : α → Bool) (l : List α)
    (h : ∃ a ∈ l, p a = true) : ∃ a, l.find? p = some a := by
  apply Option.isSome_iff_exists.mp
  rw [List.find?_isSome]
  exact h

/-- Um par devolvido por `encontraPHP` representa exatamente a fórmula. -/
theorem dados_de_encontraPHP (f : List (List (ℕ × Bool))) (p b : ℕ)
    (h : encontraPHP f = some (p, b)) : b < p ∧ aFormulaNaFita (phpCNF p b) = f := by
  have hp := predicado_de_find (candidatoValido f) _ (p, b) h
  have hb := (Bool.and_eq_true _ _).mp hp
  exact ⟨of_decide_eq_true hb.1, of_decide_eq_true hb.2⟩

/-- A tradução conserva o par encontrado. -/
theorem traduzPHP_de_encontraPHP (f : List (List (ℕ × Bool))) (p b : ℕ)
    (h : encontraPHP f = some (p, b)) : traduzPHP f = some (tokensPoco p b) := by
  simp [traduzPHP, h]

/-- O bit da fórmula associado a um par encontrado é `false`. -/
theorem decideSAT_de_encontraPHP (f : List (List (ℕ × Bool))) (p b : ℕ)
    (h : encontraPHP f = some (p, b)) : decideSAT f = false := by
  obtain ⟨hbp, he⟩ := dados_de_encontraPHP f p b h
  rw [← he]
  exact decideSAT_php p b hbp

/-- Toda instância PHP produz uma resposta `some`, sem escolha clássica. -/
theorem encontraPHP_da_familia (p b : ℕ) (h : b < p) :
    ∃ q : ℕ × ℕ, encontraPHP (aFormulaNaFita (phpCNF p b)) = some q := by
  unfold encontraPHP
  apply find_existe
  have hp := pombos_le_codigo p b
  refine ⟨(p, b), ?_, ?_⟩
  · exact List.mem_product.mpr
      ⟨List.mem_range.mpr (by omega), List.mem_range.mpr (by omega)⟩
  · simp [candidatoValido, h]

/-- O reconhecedor booleano e a busca do par são compatíveis. -/
theorem encontra_de_reconhecePHP (f : List (List (ℕ × Bool)))
    (h : reconhecePHP f = true) : ∃ q : ℕ × ℕ, encontraPHP f = some q := by
  obtain ⟨p, b, hbp, he⟩ := dados_de_reconhecePHP f h
  unfold encontraPHP
  apply find_existe
  have hp : p ≤ (codificaSoFormula f).length := by
    rw [← he]
    exact pombos_le_codigo p b
  refine ⟨(p, b), ?_, ?_⟩
  · exact List.mem_product.mpr
      ⟨List.mem_range.mpr (by omega), List.mem_range.mpr (by omega)⟩
  · simp [candidatoValido, hbp, he]

/-- O par encontrado executa no poço com o bit da fórmula pública e prazo
linear explícito. -/
theorem execucao_de_encontraPHP (f : List (List (ℕ × Bool))) (p b : ℕ)
    (h : encontraPHP f = some (p, b)) :
    ∃ k : ℕ, ∃ c : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ,
      HaltsInSteps finTM2_Poco (initCfg finTM2_Poco (tokensPoco p b)) c k ∧
      c.stk PocoK.saida = codificaSaida (decideSAT f) ∧
      1 ≤ k ∧ k ≤ 2 * (p + b) + 3 := by
  obtain ⟨hbp, he⟩ := dados_de_encontraPHP f p b h
  obtain ⟨k, c, hh, ho, hpos, hle⟩ := php_no_poco_execucao p b hbp
  refine ⟨k, c, hh, ?_, hpos, ?_⟩
  · rw [← he]
    exact ho
  · rw [php_prazo_explicito] at hle
    exact hle

#eval (traduzPHP (aFormulaNaFita (phpCNF 2 1))).map List.length

end Fronteira418

#print axioms Fronteira418.candidatoValido
#print axioms Fronteira418.encontraPHP
#print axioms Fronteira418.traduzPHP
#print axioms Fronteira418.predicado_de_find
#print axioms Fronteira418.find_existe
#print axioms Fronteira418.dados_de_encontraPHP
#print axioms Fronteira418.traduzPHP_de_encontraPHP
#print axioms Fronteira418.decideSAT_de_encontraPHP
#print axioms Fronteira418.encontraPHP_da_familia
#print axioms Fronteira418.encontra_de_reconhecePHP
#print axioms Fronteira418.execucao_de_encontraPHP
