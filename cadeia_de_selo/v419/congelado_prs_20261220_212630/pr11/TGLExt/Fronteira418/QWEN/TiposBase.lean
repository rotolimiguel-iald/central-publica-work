import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.AAlvoDoFechamentoComputacional

/-!
# Tipos base da Lagrangiana (QWEN, 20/12/2026), ligados ao kernel

O `TiposBase.lean` do Qwen chegou vazio; este módulo o reconstrói pelo README dele, com a integração no
kernel: o literal, a cláusula e a fórmula são os do kernel (`TraducaoTuring.Literal`, `Clausula`, `CNF`), e
`decideSAT` é o `decideSAT` da fronteira (`AFronteiraNaLinguaClassica`) lido na fórmula escrita na fita
(`aFormulaNaFita`). Assim tudo o que a Lagrangiana disser fala do mesmo bit que `AFronteira` pede.

* `Clause n`, `Formula n`: a cláusula e a fórmula do kernel.
* `Clause.maxLiteral C x`: 1 se a cláusula está satisfeita em `x`, 0 se violada (o máximo dos literais).
* `decideSAT φ`: o bit da fronteira na fórmula da fita.
* `decideSAT_iff`, `decideSAT_true_iff`, `decideSAT_false_iff`, `maxLiteral_le_one`, `maxLiteral_mem`.

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.QWEN

open TGLExt.TraducaoTuring TGLExt.APonteAoTM2

/-- A cláusula do kernel: lista de literais (variável, polaridade). -/
abbrev Clause (n : ℕ) := Clausula n

/-- A fórmula do kernel: lista de cláusulas (CNF). -/
abbrev Formula (n : ℕ) := CNF n

/-- O máximo dos literais da cláusula em `x`, como real: 1 se algum literal vale, 0 se a cláusula é violada. -/
noncomputable def Clause.maxLiteral {n : ℕ} (C : Clause n) (x : Fin n → Bool) : ℝ :=
  if satisfeita C x = true then 1 else 0

theorem Clause.maxLiteral_le_one {n : ℕ} (C : Clause n) (x : Fin n → Bool) :
    Clause.maxLiteral C x ≤ 1 := by
  by_cases h : satisfeita C x = true <;> simp [Clause.maxLiteral, h]

theorem Clause.maxLiteral_mem {n : ℕ} (C : Clause n) (x : Fin n → Bool) :
    Clause.maxLiteral C x = 0 ∨ Clause.maxLiteral C x = 1 := by
  by_cases h : satisfeita C x = true <;> simp [Clause.maxLiteral, h]

theorem Clause.maxLiteral_eq_one_iff {n : ℕ} (C : Clause n) (x : Fin n → Bool) :
    Clause.maxLiteral C x = 1 ↔ satisfeita C x = true := by
  by_cases h : satisfeita C x = true <;> simp [Clause.maxLiteral, h]

/-- O bit da fronteira na fórmula escrita na fita. -/
noncomputable def decideSAT {n : ℕ} (φ : Formula n) : Bool :=
  TGLExt.AFronteiraNaLinguaClassica.decideSAT (aFormulaNaFita φ)

/-- O bit é o da casa: `decideSAT φ = true` se e só se `SAT φ` (via `satNaFita_da_casa`). -/
theorem decideSAT_iff {n : ℕ} (φ : Formula n) : decideSAT φ = true ↔ SAT φ := by
  unfold decideSAT TGLExt.AFronteiraNaLinguaClassica.decideSAT
  simp only [decide_eq_true_eq]
  exact TGLExt.AAlvoDoFechamentoComputacional.satNaFita_da_casa φ

theorem decideSAT_true_iff {n : ℕ} (φ : Formula n) :
    decideSAT φ = true ↔ ∃ x : Fin n → Bool, ∀ C ∈ φ, satisfeita C x = true :=
  decideSAT_iff φ

theorem decideSAT_false_iff {n : ℕ} (φ : Formula n) :
    decideSAT φ = false ↔ ∀ x : Fin n → Bool, ∃ C ∈ φ, satisfeita C x = false := by
  constructor
  · intro h x
    by_contra hx
    push Not at hx
    have hs : decideSAT φ = true :=
      (decideSAT_true_iff φ).mpr ⟨x, fun C hC => by simpa using hx C hC⟩
    rw [h] at hs
    exact absurd hs (by decide)
  · intro h
    cases hd : decideSAT φ with
    | false => rfl
    | true =>
      obtain ⟨x, hx⟩ := (decideSAT_true_iff φ).mp hd
      obtain ⟨C, hC, hf⟩ := h x
      rw [hx C hC] at hf
      exact absurd hf (by decide)

end Fronteira418.QWEN

#print axioms Fronteira418.QWEN.Clause.maxLiteral_le_one
#print axioms Fronteira418.QWEN.Clause.maxLiteral_mem
#print axioms Fronteira418.QWEN.Clause.maxLiteral_eq_one_iff
#print axioms Fronteira418.QWEN.decideSAT_iff
#print axioms Fronteira418.QWEN.decideSAT_true_iff
#print axioms Fronteira418.QWEN.decideSAT_false_iff
