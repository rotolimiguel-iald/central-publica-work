import Mathlib
import TGLExt.OProjetorNosNomes

/-!
# O leitor do posto um (candidato v418)

Continuação de `OProjetorNosNomes`. Quando o projetor nos Nomes tem posto exatamente um, o Nome se lê letra a
letra, sem escolha e sem ordem entre as letras.

1. `leitor φ`: em cada letra `i`, a face é «verdadeira» se e só se o posto da fórmula com a letra afirmada não
   é zero.
2. ★ `no_posto_um_o_leitor_le_o_nome`: se o posto é um, o `leitor` é Nome. `no_posto_um_o_nome_e_o_lido`: e é
   o único.
3. `a_letra_e_o_sinal`: no posto um, a letra é o sinal da diferença entre os postos das duas faces.
4. ★ `o_posto_lido_pelo_passo`: paga a cauda (`2ⁿ·rᵏ < 1`), o posto não é zero se e só se o feixe de `k` passos
   chega a um. ★ `o_nome_em_n_leituras_com_o_relogio`: no posto um, com o `k` linear do relógio do pareamento,
   o Nome inteiro é lido em `n` leituras do passo `1 − β`, uma por letra, todas independentes.
5. `o_leitor_com_a_verificacao_nao_mente`: em qualquer posto, o que o leitor entrega e a verificação aceita é
   Nome.
6. ★ PAREDE `cada_letra_e_uma_decisao`: a leitura de uma letra é a decisão de uma fórmula com uma cláusula a
   mais. ★ PAREDE `no_posto_dois_o_leitor_erra`: com dois Nomes o leitor pode entregar palavra que não é Nome.

O que NÃO está aqui: custo de fita de cada uma das `n` leituras (é o da decisão, `AFronteira`, [OPEN]).
-/

set_option autoImplicit false

namespace TGLExt.OLeitorDoPostoUm

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal TGLExt.AsOrdensDoCorte TGLExt.OProjetorNosNomes

variable {n : ℕ}

/-- O leitor: letra a letra, a face cujo posto não é zero. -/
def leitor (φ : CNF n) : Assignment n := fun i => decide (0 < nomes ([⟨i, true⟩] :: φ))

theorem o_nome_vive_na_sua_face (φ : CNF n) (i : Fin n) (b : Bool) (w : Assignment n)
    (hw : custoCNF φ w = 0) (hb : w i = b) : 0 < nomes ([⟨i, b⟩] :: φ) := by
  rw [← ha_nome_sse_nomes, sat_e_existir_custo_zero]
  refine ⟨w, ?_⟩
  rw [custoCNF_cons, hw]
  simp [satisfeita, Literal.vale, hb]

/-- No posto um, todo Nome é o que o leitor lê. -/
theorem no_posto_um_o_nome_e_o_lido (φ : CNF n) (h : nomes φ = 1) (w : Assignment n)
    (hw : custoCNF φ w = 0) : leitor φ = w := by
  funext i
  unfold leitor
  have s := o_posto_se_reparte_pela_letra φ i
  cases hb : w i with
  | true =>
    have a := o_nome_vive_na_sua_face φ i true w hw hb
    simp [a]
  | false =>
    have a := o_nome_vive_na_sua_face φ i false w hw hb
    have z : nomes ([⟨i, true⟩] :: φ) = 0 := by omega
    simp [z]

/-- ★ **NO POSTO UM O LEITOR LÊ O NOME.** -/
theorem no_posto_um_o_leitor_le_o_nome (φ : CNF n) (h : nomes φ = 1) :
    custoCNF φ (leitor φ) = 0 := by
  obtain ⟨w, hw⟩ := (sat_e_existir_custo_zero φ).mp ((ha_nome_sse_nomes φ).mpr (by omega))
  rw [no_posto_um_o_nome_e_o_lido φ h w hw]
  exact hw

/-- No posto um, a letra é o sinal da diferença entre os postos das duas faces. -/
theorem a_letra_e_o_sinal (φ : CNF n) (h : nomes φ = 1) (i : Fin n) :
    leitor φ i = true ↔ nomes ([⟨i, false⟩] :: φ) < nomes ([⟨i, true⟩] :: φ) := by
  have s := o_posto_se_reparte_pela_letra φ i
  unfold leitor
  simp only [decide_eq_true_eq]
  omega

/-- ★ **PAREDE.** Ler uma letra é decidir uma fórmula com uma cláusula a mais. -/
theorem cada_letra_e_uma_decisao (φ : CNF n) (i : Fin n) :
    leitor φ i = true ↔ SAT ([⟨i, true⟩] :: φ) := by
  unfold leitor
  simp only [decide_eq_true_eq]
  exact (ha_nome_sse_nomes _).symm

/-- Em qualquer posto, o que o leitor entrega e a verificação aceita é Nome. -/
theorem o_leitor_com_a_verificacao_nao_mente (φ : CNF n) (h : custoCNF φ (leitor φ) = 0) :
    SAT φ :=
  (sat_e_existir_custo_zero φ).mpr ⟨leitor φ, h⟩

/-- ★ **O POSTO LIDO PELO PASSO.** Paga a cauda, o posto não é zero se e só se o feixe chega a um. -/
theorem o_posto_lido_pelo_passo (φ : CNF n) (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ)
    (hk : (2 : ℝ) ^ n * r ^ k < 1) :
    0 < nomes φ ↔ 1 ≤ AMargemEOAcoplamento.feixe φ r k := by
  obtain ⟨lo, hi⟩ := o_passo_converge_ao_projetor φ r h0 h1 k
  constructor
  · intro h
    have : (1 : ℝ) ≤ (nomes φ : ℝ) := by exact_mod_cast h
    linarith
  · intro h
    by_contra hn
    have z : nomes φ = 0 := by omega
    have z' : (nomes φ : ℝ) = 0 := by exact_mod_cast z
    linarith

theorem a_letra_lida_pelo_passo (φ : CNF n) (i : Fin n) (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1)
    (k : ℕ) (hk : (2 : ℝ) ^ n * r ^ k < 1) :
    leitor φ i = true ↔ 1 ≤ AMargemEOAcoplamento.feixe ([⟨i, true⟩] :: φ) r k := by
  unfold leitor
  simp only [decide_eq_true_eq]
  exact o_posto_lido_pelo_passo _ r h0 h1 k hk

/-- ★ **O NOME EM `n` LEITURAS COM O RELÓGIO.** No posto um, com o `k` linear do relógio do pareamento, a
palavra cujas letras são as `n` leituras do passo `1 − β` é o Nome. -/
theorem o_nome_em_n_leituras_com_o_relogio (φ : CNF n) (h : nomes φ = 1) (β : ℝ) (hb : 0 < β)
    (h1 : β < 1) (k : ℕ) (hk : ((n : ℝ) * Real.log 2 + Real.log (2 / β)) / β ≤ k) :
    custoCNF φ (leitor φ) = 0 ∧
    ∀ i : Fin n, (leitor φ i = true ↔
      1 ≤ AMargemEOAcoplamento.feixe ([⟨i, true⟩] :: φ) (1 - β) k) := by
  have c := ORelogioDoPareamento.o_prazo_linear n β hb h1 k hk
  refine ⟨no_posto_um_o_leitor_le_o_nome φ h, fun i => ?_⟩
  exact a_letra_lida_pelo_passo φ i (1 - β) (by linarith) (by linarith) k (by linarith)

/-- Dois Nomes: `x₀ ≠ x₁`. -/
def dois : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]]

theorem dois_com_a_primeira :
    SAT ([[⟨0, true⟩], [⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]] : CNF 2) := by
  refine ⟨fun j => decide (j = 0), ?_⟩
  intro C hC
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
  rcases hC with rfl | rfl | rfl <;> decide

theorem dois_com_a_segunda :
    SAT ([[⟨1, true⟩], [⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]] : CNF 2) := by
  refine ⟨fun j => decide (j = 1), ?_⟩
  intro C hC
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
  rcases hC with rfl | rfl | rfl <;> decide

theorem dois_tem_nome : SAT dois := by
  refine ⟨fun j => decide (j = 0), ?_⟩
  intro C hC
  simp only [dois, List.mem_cons, List.not_mem_nil, or_false] at hC
  rcases hC with rfl | rfl <;> decide

/-- ★ **PAREDE: NO POSTO DOIS O LEITOR ERRA.** Há Nome, e a palavra lida letra a letra não é Nome. -/
theorem no_posto_dois_o_leitor_erra : SAT dois ∧ custoCNF dois (leitor dois) ≠ 0 := by
  refine ⟨dois_tem_nome, ?_⟩
  have h0 : leitor dois 0 = true := (cada_letra_e_uma_decisao dois 0).mpr dois_com_a_primeira
  have h1 : leitor dois 1 = true := (cada_letra_e_uma_decisao dois 1).mpr dois_com_a_segunda
  intro hc
  have a := (custoCNF_zero_sse dois (leitor dois)).mp hc [⟨0, false⟩, ⟨1, false⟩]
    (by simp [dois])
  simp [satisfeita, Literal.vale, h0, h1] at a

end TGLExt.OLeitorDoPostoUm

#print axioms TGLExt.OLeitorDoPostoUm.no_posto_um_o_leitor_le_o_nome
#print axioms TGLExt.OLeitorDoPostoUm.no_posto_um_o_nome_e_o_lido
#print axioms TGLExt.OLeitorDoPostoUm.a_letra_e_o_sinal
#print axioms TGLExt.OLeitorDoPostoUm.cada_letra_e_uma_decisao
#print axioms TGLExt.OLeitorDoPostoUm.o_posto_lido_pelo_passo
#print axioms TGLExt.OLeitorDoPostoUm.o_nome_em_n_leituras_com_o_relogio
#print axioms TGLExt.OLeitorDoPostoUm.o_leitor_com_a_verificacao_nao_mente
#print axioms TGLExt.OLeitorDoPostoUm.no_posto_dois_o_leitor_erra
