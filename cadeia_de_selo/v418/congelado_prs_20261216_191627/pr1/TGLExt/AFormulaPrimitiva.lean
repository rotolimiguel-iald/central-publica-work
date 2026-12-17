import Mathlib
import TGLExt.OCustoGeometricoDoZeroAbsoluto

/-!
# A fórmula primitiva {[1=1=V][1=0=F]} e a leitura do piso

Candidato da v418, fora do selo. Operador (16/12/2026): «Ler o piso na fita em prazo polinomial é ler esta
fórmula como sendo primitiva {[1=1=Verdadeiro][1=0=falso]}; essa é a fórmula primitiva que possibilita a
existência». Regra dele: derivar antes de supor.

**Derivado.**

1. `primitiva a b := (a = b)` como bit; `a_formula_primitiva`: 1=1 dá Verdadeiro e 1=0 dá Falso.
2. As duas fórmulas primitivas como CNF: `verdade = []` (piso 0, há Nome) e `falso = [[]]` (piso 1, sem
   Nome): `o_piso_da_verdade`, `o_piso_do_falso`.
3. ★ `toda_formula_se_reduz_a_primitiva`: toda fórmula tem o mesmo Nome que uma das duas, e o piso dela é
   zero exatamente quando o da primitiva é. `a_reducao_e_unica`: só há uma redução que preserve o Nome e caia
   nas duas primitivas, `reduz φ = if SAT φ then verdade else falso`.
4. `o_piso_lido_pela_primitiva`: há Nome se e só se a primitiva lê 1 = 1 no bit «o piso é zero».

**Parede.** ★ `a_primitiva_nao_acrescenta`: `primitiva b 1 = b`. A primitiva devolve o bit que recebe; todo
o custo está em produzir esse bit, que é o reconhecimento do Nome. Por isso
`a_leitura_pela_primitiva_na_fita_e_a_fronteira`: existir leitor na fita com relógio polinomial cuja saída,
lida pela primitiva, seja o Nome é exatamente `AFronteira`. Computar `reduz` é reconhecer (item 3).

A redução à primitiva existe e é única; em prazo polinomial na fita ela é `AFronteira`, que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AFormulaPrimitiva

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.OCustoGeometricoDoZeroAbsoluto

/-- A fórmula primitiva: o bit de `a = b`. -/
def primitiva (a b : Bool) : Bool := decide (a = b)

/-- 1=1 é Verdadeiro e 1=0 é Falso. -/
theorem a_formula_primitiva : primitiva true true = true ∧ primitiva true false = false := by decide

/-- ★ **PAREDE: A PRIMITIVA NÃO ACRESCENTA.** Lida contra 1, ela devolve o bit que recebe. -/
theorem a_primitiva_nao_acrescenta (b : Bool) : primitiva b true = b := by cases b <;> decide

variable {n : ℕ}

/-- A primitiva verdadeira: a fórmula sem cláusula. -/
def verdade : CNF n := []

/-- A primitiva falsa: a cláusula vazia. -/
def falso : CNF n := [[]]

theorem a_verdade_tem_nome : SAT (verdade : CNF n) := ⟨fun _ => true, by simp [verdade]⟩

theorem o_falso_nao_tem_nome : ¬ SAT (falso : CNF n) := by
  rintro ⟨x, hx⟩
  have := hx [] (by simp [falso])
  simp [satisfeita] at this

theorem o_piso_da_verdade : piso (verdade : CNF n) = 0 :=
  (o_piso_e_zero_sse_ha_nome _).mpr a_verdade_tem_nome

theorem o_custo_do_falso (x : Assignment n) : custoCNF (falso : CNF n) x = 1 := by
  simp [custoCNF, falso, satisfeita]

theorem o_piso_do_falso : piso (falso : CNF n) = 1 := by
  obtain ⟨x, hx⟩ := o_piso_e_atingido (falso : CNF n)
  rw [← hx, o_custo_do_falso]

open Classical in
/-- A redução à primitiva. -/
noncomputable def reduz (φ : CNF n) : CNF n := if SAT φ then verdade else falso

/-- ★ **TODA FÓRMULA SE REDUZ À PRIMITIVA.** Mesmo Nome, e piso zero exatamente quando o da primitiva é. -/
theorem toda_formula_se_reduz_a_primitiva (φ : CNF n) :
    (reduz φ = verdade ∨ reduz φ = falso) ∧ (SAT (reduz φ) ↔ SAT φ) ∧
      (piso φ = 0 ↔ piso (reduz φ) = 0) := by
  classical
  have h2 : SAT (reduz φ) ↔ SAT φ := by
    unfold reduz
    by_cases h : SAT φ
    · rw [if_pos h]; exact ⟨fun _ => h, fun _ => a_verdade_tem_nome⟩
    · rw [if_neg h]; exact ⟨fun hf => absurd hf o_falso_nao_tem_nome, fun hs => absurd hs h⟩
  refine ⟨?_, h2, ?_⟩
  · unfold reduz
    by_cases h : SAT φ
    · left; rw [if_pos h]
    · right; rw [if_neg h]
  · rw [o_piso_e_zero_sse_ha_nome, o_piso_e_zero_sse_ha_nome, h2]

/-- A redução que preserva o Nome e cai nas duas primitivas é única. -/
theorem a_reducao_e_unica (R : CNF n → CNF n) (hR : ∀ φ, R φ = verdade ∨ R φ = falso)
    (hS : ∀ φ, SAT (R φ) ↔ SAT φ) : R = reduz := by
  classical
  funext φ
  unfold reduz
  by_cases h : SAT φ
  · rw [if_pos h]
    rcases hR φ with e | e
    · exact e
    · exact absurd (e ▸ (hS φ).mpr h) o_falso_nao_tem_nome
  · rw [if_neg h]
    rcases hR φ with e | e
    · exact absurd ((hS φ).mp (e ▸ a_verdade_tem_nome)) h
    · exact e

/-- Há Nome se e só se a primitiva lê 1 = 1 no bit «o piso é zero». -/
theorem o_piso_lido_pela_primitiva (φ : CNF n) :
    SAT φ ↔ primitiva (decide (piso φ = 0)) true = true := by
  rw [a_primitiva_nao_acrescenta, decide_eq_true_iff, o_piso_e_zero_sse_ha_nome]

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- ★ **A LEITURA PELA PRIMITIVA, NA FITA, É A FRONTEIRA.** -/
theorem a_leitura_pela_primitiva_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, primitiva (σ f) true = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira := by
  simp only [a_primitiva_nao_acrescenta]
  exact OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira

end Fita

end TGLExt.AFormulaPrimitiva

#print axioms TGLExt.AFormulaPrimitiva.a_formula_primitiva
#print axioms TGLExt.AFormulaPrimitiva.a_primitiva_nao_acrescenta
#print axioms TGLExt.AFormulaPrimitiva.o_piso_do_falso
#print axioms TGLExt.AFormulaPrimitiva.toda_formula_se_reduz_a_primitiva
#print axioms TGLExt.AFormulaPrimitiva.a_reducao_e_unica
#print axioms TGLExt.AFormulaPrimitiva.o_piso_lido_pela_primitiva
#print axioms TGLExt.AFormulaPrimitiva.a_leitura_pela_primitiva_na_fita_e_a_fronteira
