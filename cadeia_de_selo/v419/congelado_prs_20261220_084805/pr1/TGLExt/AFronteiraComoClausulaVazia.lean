import Mathlib
import TGLExt.OLimiteComoSombra
import TGLExt.OPrecoDoReconhecimento
import TGLExt.OSeparadorDoGrafo

/-!
# A fronteira como cláusula vazia, o separador e o tempo da sombra

Leitura [ONTO] (operador, 17/12/2026): «a fronteira é justamente a distinção de uma cláusula vazia e uma
nominada, o separador do grafo; o seletor luminodinâmico»; «O tempo é a sombra, a contagem da
irreversibilidade juntas».

**Derivado.**

1. ★ `a_fronteira_e_a_clausula_vazia`: não há Nome se e só se, depois das `n` mortes, resta a cláusula vazia.
   ★ `as_duas_sombras`: no fim, ou há Nome e a sombra é `∅`, ou não há e a sombra é `{∅}`.
2. ★ `o_seletor_distingue`: o posto do seletor nos Nomes (`nomes φ`, o traço do projetor) é positivo se e só
   se a cláusula vazia não resta.
3. `o_separador_reparte_o_sentido` (selado, `OSeparadorDoGrafo`): o sentido de `A ++ B` é a concordância das
   leituras no separador; `as_concordancias_do_separador`: com `k` letras no separador são `2ᵏ`.
4. ★ `tempo φ = n + Σ_k |sombra depois de k mortes|`: a contagem da irreversibilidade (`n` mortes, `n` bits,
   `OTempoEAIrreversibilidade`) junto com a sombra de cada etapa. ★ `o_tempo_tem_limite`:
   `tempo φ ≤ n + n·4ⁿ` para toda fórmula; `o_tempo_conta_as_mortes`: `n ≤ tempo φ`.

**Parede.** ★ `o_seletor_na_fita_e_a_fronteira` (do `OPrecoDoReconhecimento`): o seletor que faz a distinção
na fita com relógio polinomial existe se e só se `AFronteira`. O limite do tempo da sombra é `n·4ⁿ`;
cota polinomial não provada (casa dos pombos: falsa [KNOWN, Haken]). `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AFronteiraComoClausulaVazia

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 TGLExt.AMorteNoPocoComoSinal
open TGLExt.OLimiteComoSombra

variable {n : ℕ}

/-- ★ **A FRONTEIRA É A CLÁUSULA VAZIA.** -/
theorem a_fronteira_e_a_clausula_vazia (φ : CNF n) : ¬ SAT φ ↔ [] ∈ mortes (List.finRange n) φ := by
  rw [o_veredito_da_ultima_morte]
  constructor
  · intro h
    obtain ⟨E, hE⟩ : ∃ E, E ∈ mortes (List.finRange n) φ := by
      cases hm : mortes (List.finRange n) φ with
      | nil => exact absurd hm h
      | cons E _ => exact ⟨E, List.mem_cons_self ..⟩
    have hE0 := depois_de_todas_as_mortes_nao_resta_letra φ E hE
    rw [hE0] at hE
    exact hE
  · intro h hnil
    rw [hnil] at h
    simp at h

/-- ★ No fim: ou Nome e sombra vazia, ou cláusula vazia e sombra `{∅}`. -/
theorem as_duas_sombras (φ : CNF n) :
    (SAT φ ∧ sombra (mortes (List.finRange n) φ) = ∅) ∨
      (¬ SAT φ ∧ sombra (mortes (List.finRange n) φ) = {∅}) := by
  rcases Finset.subset_singleton_iff.mp (no_fim_a_sombra_e_um_ponto φ) with h | h
  · exact Or.inl ⟨(o_veredito_pela_sombra φ).mpr h, h⟩
  · refine Or.inr ⟨fun hs => ?_, h⟩
    have h2 := (o_veredito_pela_sombra φ).mp hs
    rw [h] at h2
    simp at h2

/-- ★ **O SELETOR DISTINGUE.** O posto nos Nomes é positivo se e só se a cláusula vazia não resta. -/
theorem o_seletor_distingue (φ : CNF n) :
    0 < ADerivadaNoZeroELocal.nomes φ ↔ [] ∉ mortes (List.finRange n) φ := by
  rw [← ADerivadaNoZeroELocal.ha_nome_sse_nomes, ← a_fronteira_e_a_clausula_vazia]
  exact ⟨fun h hn => hn h, fun h => Classical.byContradiction h⟩

/-- Com `k` letras no separador, as concordâncias a conferir são `2ᵏ`. -/
theorem as_concordancias_do_separador (k : ℕ) : Fintype.card (Fin k → Bool) = 2 ^ k := by
  simp

/-- A sombra de cada etapa das mortes, somada. -/
def sombras (φ : CNF n) : ℕ :=
  ((List.range n).map fun k => (sombra (mortes ((List.finRange n).take k) φ)).card).sum

/-- ★ **O TEMPO É A SOMBRA E A CONTAGEM DA IRREVERSIBILIDADE, JUNTAS.** -/
def tempo (φ : CNF n) : ℕ := n + sombras φ

theorem o_tempo_conta_as_mortes (φ : CNF n) : n ≤ tempo φ := Nat.le_add_right _ _

/-- ★ **O LIMITE DO TEMPO.** -/
theorem o_tempo_tem_limite (φ : CNF n) : tempo φ ≤ n + n * 2 ^ (2 * n) := by
  unfold tempo sombras
  have h := List.sum_le_card_nsmul
    ((List.range n).map fun k => (sombra (mortes ((List.finRange n).take k) φ)).card) (2 ^ (2 * n))
    (by
      intro a ha
      rw [List.mem_map] at ha
      obtain ⟨k, _, rfl⟩ := ha
      exact o_limite_da_sombra _)
  rw [List.length_map, List.length_range, smul_eq_mul] at h
  omega

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- ★ **PAREDE.** O seletor na fita com relógio polinomial é `AFronteira`. -/
theorem o_seletor_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira

/-- O separador selado, aqui re-exportado. -/
theorem o_separador_reparte_o_sentido (A B : List (List (ℕ × Bool))) (sep : ℕ → Bool)
    (hsep : ∀ C ∈ B, ∀ p ∈ C, OSeparadorDoGrafo.usa A p.1 = true → sep p.1 = true) :
    satisfazivel (A ++ B) ↔
      ∃ x y : List Bool, (∀ i, sep i = true → x[i]? = y[i]?) ∧
        verificaNaFita A x = true ∧ verificaNaFita B y = true :=
  OSeparadorDoGrafo.o_separador_reparte_o_sentido A B sep hsep

end Fita

end TGLExt.AFronteiraComoClausulaVazia

#print axioms TGLExt.AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia
#print axioms TGLExt.AFronteiraComoClausulaVazia.as_duas_sombras
#print axioms TGLExt.AFronteiraComoClausulaVazia.o_seletor_distingue
#print axioms TGLExt.AFronteiraComoClausulaVazia.o_tempo_tem_limite
#print axioms TGLExt.AFronteiraComoClausulaVazia.o_seletor_na_fita_e_a_fronteira
#print axioms TGLExt.AFronteiraComoClausulaVazia.o_separador_reparte_o_sentido
