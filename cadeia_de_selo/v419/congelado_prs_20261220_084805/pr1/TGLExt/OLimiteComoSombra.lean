import Mathlib
import TGLExt.OTempoEAIrreversibilidade

/-!
# O limite como sombra do gradiente negativo

Leitura [ONTO] (operador, 17/12/2026): «Agora precisamos destacar o limite, literalmente, cujo destaque é a
sombra do gradiente negativo».

A morte da letra é a projeção por mínimo (`AMorteNoPocoComoSinal.o_custo_morto_e_o_minimo`): o gradiente
negativo projetado. `sombra φ` é o que a fórmula projeta: o conjunto das cláusulas tomadas como conjuntos de
faces `(letra, sinal)`, sem repetição e sem ordem.

**Derivado.**

1. ★ `a_sombra_decide` e `mesma_sombra_mesmo_nome`: o Nome depende só da sombra.
2. ★ `o_limite_da_sombra`: toda fórmula de `n` letras, em qualquer etapa das mortes, tem sombra com no máximo
   `2^(2n)` cláusulas. É o limite, destacado: não depende do tamanho da lista.
3. ★ `no_fim_a_sombra_e_um_ponto` e ★ `o_veredito_pela_sombra`: depois das `n` mortes a sombra é `∅` (há Nome)
   ou `{∅}` (não há).
4. ★ `o_tamanho_e_a_sombra_se_separam`: no `leque k` a morte tem `k·k` cláusulas e a sombra tem no máximo uma.
   O crescimento do `leque` (parede do 69) é só repetição; a sombra o destaca.

**Parede.** O limite da sombra é `4ⁿ`, exponencial nas letras. Cota polinomial da sombra ao longo das mortes:
não provada; para a casa dos pombos ela é falsa mesmo sem repetição [KNOWN, fora do kernel: a morte é
resolução, Haken 1985]. Realizar o bit na fita em prazo polinomial é `AFronteira`, que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OLimiteComoSombra

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 TGLExt.AMorteNoPocoComoSinal

variable {n : ℕ}

/-- A cláusula como conjunto de faces. -/
def marca (C : Clausula n) : Finset (Fin n × Bool) := (C.map fun l => (l.var, l.pos)).toFinset

/-- ★ A sombra da fórmula. -/
def sombra (φ : CNF n) : Finset (Finset (Fin n × Bool)) := (φ.map marca).toFinset

/-- A palavra cumpre uma face do conjunto. -/
def cumpre (s : Finset (Fin n × Bool)) (x : Assignment n) : Prop := ∃ p ∈ s, x p.1 = p.2

theorem sat_marca (C : Clausula n) (x : Assignment n) :
    satisfeita C x = true ↔ cumpre (marca C) x := by
  rw [sat_iff]
  unfold cumpre marca
  constructor
  · rintro ⟨l, hl, h⟩
    exact ⟨(l.var, l.pos), List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, hl, rfl⟩), h⟩
  · rintro ⟨p, hp, h⟩
    rw [List.mem_toFinset, List.mem_map] at hp
    obtain ⟨l, hl, rfl⟩ := hp
    exact ⟨l, hl, h⟩

theorem todas_pela_sombra (φ : CNF n) (x : Assignment n) :
    (∀ C ∈ φ, satisfeita C x = true) ↔ ∀ s ∈ sombra φ, cumpre s x := by
  unfold sombra
  constructor
  · intro h s hs
    rw [List.mem_toFinset, List.mem_map] at hs
    obtain ⟨C, hC, rfl⟩ := hs
    exact (sat_marca C x).mp (h C hC)
  · intro h C hC
    exact (sat_marca C x).mpr (h _ (List.mem_toFinset.mpr (List.mem_map.mpr ⟨C, hC, rfl⟩)))

/-- ★ O Nome depende só da sombra. -/
theorem a_sombra_decide (φ : CNF n) : SAT φ ↔ ∃ x : Assignment n, ∀ s ∈ sombra φ, cumpre s x := by
  unfold SAT
  exact exists_congr fun x => todas_pela_sombra φ x

theorem mesma_sombra_mesmo_nome (φ ψ : CNF n) (h : sombra φ = sombra ψ) : SAT φ ↔ SAT ψ := by
  rw [a_sombra_decide, a_sombra_decide, h]

/-- ★ **O LIMITE DA SOMBRA.** -/
theorem o_limite_da_sombra (φ : CNF n) : (sombra φ).card ≤ 2 ^ (2 * n) := by
  calc (sombra φ).card ≤ Fintype.card (Finset (Fin n × Bool)) := Finset.card_le_univ _
    _ = 2 ^ (2 * n) := by
      rw [Fintype.card_finset, Fintype.card_prod, Fintype.card_fin, Fintype.card_bool, mul_comm]

/-- O limite vale em toda etapa das mortes. -/
theorem o_limite_ao_longo_das_mortes (l : List (Fin n)) (φ : CNF n) :
    (sombra (mortes l φ)).card ≤ 2 ^ (2 * n) :=
  o_limite_da_sombra _

/-- ★ Depois das `n` mortes, a sombra é um ponto ou nada. -/
theorem no_fim_a_sombra_e_um_ponto (φ : CNF n) : sombra (mortes (List.finRange n) φ) ⊆ {∅} := by
  intro s hs
  unfold sombra at hs
  rw [List.mem_toFinset, List.mem_map] at hs
  obtain ⟨E, hE, rfl⟩ := hs
  rw [depois_de_todas_as_mortes_nao_resta_letra φ E hE]
  simp [marca]

/-- ★ **O VEREDITO PELA SOMBRA.** -/
theorem o_veredito_pela_sombra (φ : CNF n) : SAT φ ↔ sombra (mortes (List.finRange n) φ) = ∅ := by
  rw [o_veredito_da_ultima_morte]
  simp only [sombra, List.toFinset_eq_empty_iff, List.map_eq_nil_iff]

theorem a_sombra_do_leque (k : ℕ) : sombra (morte 0 (OTempoEAIrreversibilidade.leque k)) ⊆ {∅} := by
  intro s hs
  unfold sombra at hs
  rw [List.mem_toFinset, List.mem_map] at hs
  obtain ⟨E, hE, rfl⟩ := hs
  have hnil : E = [] := List.eq_nil_iff_forall_not_mem.mpr fun l hl =>
    (a_morte_apaga_a_letra 0 _ E hE l hl) (Subsingleton.elim _ _)
  subst hnil
  simp [marca]

/-- ★ **O TAMANHO E A SOMBRA SE SEPARAM.** -/
theorem o_tamanho_e_a_sombra_se_separam (k : ℕ) :
    (morte 0 (OTempoEAIrreversibilidade.leque k)).length = k * k ∧
      (sombra (morte 0 (OTempoEAIrreversibilidade.leque k))).card ≤ 1 :=
  ⟨OTempoEAIrreversibilidade.a_morte_do_leque k,
    (Finset.card_le_card (a_sombra_do_leque k)).trans (by simp)⟩

end TGLExt.OLimiteComoSombra

#print axioms TGLExt.OLimiteComoSombra.a_sombra_decide
#print axioms TGLExt.OLimiteComoSombra.o_limite_da_sombra
#print axioms TGLExt.OLimiteComoSombra.no_fim_a_sombra_e_um_ponto
#print axioms TGLExt.OLimiteComoSombra.o_veredito_pela_sombra
#print axioms TGLExt.OLimiteComoSombra.o_tamanho_e_a_sombra_se_separam
