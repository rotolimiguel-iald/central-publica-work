import Mathlib
import TGLExt.ACotaDoCiclo

/-!
# A largura fecha a cota; a resolução é a parede das mortes

Pedido do operador (18/12/2026): contribuição que mova a cota, não mais um nome do preço.

## Frente 1: cota positiva pela largura

`cabe B E`: as letras da cláusula `E` estão num dos baldes `B` (conjuntos de letras). `Largura B w`: todo
balde tem no máximo `w + 1` letras. É a largura de eliminação da ordem das mortes (os baldes da eliminação de
Davis–Putnam / bucket elimination).

* ★ `a_sombra_nos_baldes` e ★ `o_limite_pela_largura`: se toda cláusula de `ψ` cabe nos baldes, a sombra de
  `ψ` tem no máximo `|B| · 4^(w+1)` cláusulas (contra `4ⁿ` do 70).
* ★ `o_tempo_pela_largura`: se em toda etapa das mortes as cláusulas cabem nos baldes, o tempo do 71
  (mortes + sombras) é no máximo `n + n·|B|·4^(w+1)`.
* ★ `com_largura_logaritmica_o_tempo_e_polinomial`: com `|B| ≤ n` e `2^(w+1) ≤ n^c` (largura
  `w + 1 ≤ c·log₂ n`), o tempo é no máximo `n + n·n·n^(2c)`: POLINOMIAL.

O que não está aqui: que largura de árvore `w` do grafo de incidência dê baldes de largura `w` na ordem de
eliminação (é a teoria da largura induzida [KNOWN, fora do kernel]); e a máquina FinTM2 que faz as mortes com
deduplicação (como o PR 5 fez para as setas do 2-SAT). Esses são os dois passos que levam esta cota à fita.

## Frente 2: a parede das mortes é a da resolução

`Deriva φ E`: `E` sai de `φ` por resolução (regra sem tautologia: `C` só afirma `i`, `D` só nega `i`, o
resolvente é `tira i C ++ tira i D`).

* ★ `a_morte_e_resolucao`, ★ `as_mortes_sao_resolucao`: toda cláusula de toda etapa das mortes (e portanto
  da sombra) é derivada por resolução. ★ `sem_nome_as_mortes_refutam`: sem Nome, as mortes entregam uma
  refutação por resolução (a cláusula vazia).
* Consequência [KNOWN, fora do kernel: Haken 1985]: toda refutação por resolução da casa dos pombos tem
  tamanho `2^Ω(n)`; logo nenhuma ordem de mortes, nenhuma sombra, nenhuma largura fecha a cota nos pombos.
  Lá a largura é necessariamente grande (Ben-Sasson–Wigderson 2001). Os leitores por contagem (ordens,
  projetor, densidade) NÃO são resolução: somam sobre as `2ⁿ` palavras e caem na parede da unidade do 76.

`AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ALarguraEAResolucao

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 TGLExt.AMorteNoPocoComoSinal
open TGLExt.OLimiteComoSombra

variable {n : ℕ}

/-! ### Frente 1 -/

/-- A cláusula cabe num dos baldes. -/
def cabe (B : List (Finset (Fin n))) (E : Clausula n) : Prop := ∃ b ∈ B, ∀ l ∈ E, l.var ∈ b

/-- Todo balde tem no máximo `w + 1` letras. -/
def Largura (B : List (Finset (Fin n))) (w : ℕ) : Prop := ∀ b ∈ B, b.card ≤ w + 1

theorem a_sombra_nos_baldes (B : List (Finset (Fin n))) (ψ : CNF n) (h : ∀ E ∈ ψ, cabe B E) :
    sombra ψ ⊆ B.toFinset.biUnion fun b => (b ×ˢ (Finset.univ : Finset Bool)).powerset := by
  intro s hs
  unfold sombra at hs
  rw [List.mem_toFinset, List.mem_map] at hs
  obtain ⟨E, hE, rfl⟩ := hs
  obtain ⟨b, hb, hsub⟩ := h E hE
  rw [Finset.mem_biUnion]
  refine ⟨b, List.mem_toFinset.mpr hb, ?_⟩
  rw [Finset.mem_powerset]
  intro p hp
  unfold marca at hp
  rw [List.mem_toFinset, List.mem_map] at hp
  obtain ⟨l, hl, rfl⟩ := hp
  exact Finset.mem_product.mpr ⟨hsub l hl, Finset.mem_univ _⟩

/-- ★ **O LIMITE PELA LARGURA.** -/
theorem o_limite_pela_largura (B : List (Finset (Fin n))) (w : ℕ) (hw : Largura B w) (ψ : CNF n)
    (h : ∀ E ∈ ψ, cabe B E) : (sombra ψ).card ≤ B.length * 4 ^ (w + 1) := by
  calc (sombra ψ).card
      ≤ (B.toFinset.biUnion fun b => (b ×ˢ (Finset.univ : Finset Bool)).powerset).card :=
        Finset.card_le_card (a_sombra_nos_baldes B ψ h)
    _ ≤ ∑ b ∈ B.toFinset, ((b ×ˢ (Finset.univ : Finset Bool)).powerset).card :=
        Finset.card_biUnion_le
    _ ≤ ∑ _b ∈ B.toFinset, 4 ^ (w + 1) := by
        refine Finset.sum_le_sum fun b hb => ?_
        have hc := hw b (List.mem_toFinset.mp hb)
        rw [Finset.card_powerset, Finset.card_product, Finset.card_univ, Fintype.card_bool,
          show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]
        exact Nat.pow_le_pow_right (by norm_num) (by omega)
    _ = B.toFinset.card * 4 ^ (w + 1) := by rw [Finset.sum_const, smul_eq_mul]
    _ ≤ B.length * 4 ^ (w + 1) := Nat.mul_le_mul_right _ (List.toFinset_card_le B)

/-- ★ **O TEMPO PELA LARGURA.** -/
theorem o_tempo_pela_largura (φ : CNF n) (B : List (Finset (Fin n))) (w : ℕ) (hw : Largura B w)
    (h : ∀ k < n, ∀ E ∈ mortes ((List.finRange n).take k) φ, cabe B E) :
    AFronteiraComoClausulaVazia.tempo φ ≤ n + n * (B.length * 4 ^ (w + 1)) := by
  unfold AFronteiraComoClausulaVazia.tempo AFronteiraComoClausulaVazia.sombras
  have hs := List.sum_le_card_nsmul
    ((List.range n).map fun k => (sombra (mortes ((List.finRange n).take k) φ)).card)
    (B.length * 4 ^ (w + 1))
    (by
      intro a ha
      rw [List.mem_map] at ha
      obtain ⟨k, hk, rfl⟩ := ha
      exact o_limite_pela_largura B w hw _ (h k (List.mem_range.mp hk)))
  rw [List.length_map, List.length_range, smul_eq_mul] at hs
  omega

/-- ★ **COM LARGURA LOGARÍTMICA O TEMPO É POLINOMIAL.** -/
theorem com_largura_logaritmica_o_tempo_e_polinomial (φ : CNF n) (B : List (Finset (Fin n)))
    (w c : ℕ) (hw : Largura B w)
    (h : ∀ k < n, ∀ E ∈ mortes ((List.finRange n).take k) φ, cabe B E)
    (hB : B.length ≤ n) (hlog : 2 ^ (w + 1) ≤ n ^ c) :
    AFronteiraComoClausulaVazia.tempo φ ≤ n + n * (n * n ^ (2 * c)) := by
  have h1 := o_tempo_pela_largura φ B w hw h
  have h4 : 4 ^ (w + 1) ≤ n ^ (2 * c) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, mul_comm 2 (w + 1), pow_mul, mul_comm 2 c,
      pow_mul]
    exact Nat.pow_le_pow_left hlog 2
  have h5 : B.length * 4 ^ (w + 1) ≤ n * n ^ (2 * c) := Nat.mul_le_mul hB h4
  have h6 := Nat.mul_le_mul_left n h5
  omega

/-! ### Frente 2 -/

/-- Derivação por resolução (sem tautologia). -/
inductive Deriva (φ : CNF n) : Clausula n → Prop
  | dada {C : Clausula n} : C ∈ φ → Deriva φ C
  | resolve {C D : Clausula n} (i : Fin n) : Deriva φ C → Deriva φ D →
      afirma i C = true → nega i C = false → nega i D = true → afirma i D = false →
      Deriva φ (tira i C ++ tira i D)

/-- ★ **A MORTE É RESOLUÇÃO.** -/
theorem a_morte_e_resolucao (i : Fin n) (ψ φ : CNF n) (h : ∀ C ∈ ψ, Deriva φ C) :
    ∀ E ∈ morte i ψ, Deriva φ E := by
  intro E hE
  unfold morte at hE
  rw [List.mem_append] at hE
  rcases hE with hE | hE
  · exact h E (List.mem_filter.mp hE).1
  · rw [List.mem_flatMap] at hE
    obtain ⟨C, hC, hE⟩ := hE
    rw [List.mem_map] at hE
    obtain ⟨D, hD, rfl⟩ := hE
    have hC' := List.mem_filter.mp hC
    have hD' := List.mem_filter.mp hD
    have hc := (Bool.and_eq_true _ _).mp hC'.2
    have hd := (Bool.and_eq_true _ _).mp hD'.2
    exact Deriva.resolve i (h C hC'.1) (h D hD'.1) hc.1 (by simpa using hc.2) hd.1
      (by simpa using hd.2)

theorem as_mortes_sao_resolucao : ∀ (l : List (Fin n)) (ψ φ : CNF n),
    (∀ C ∈ ψ, Deriva φ C) → ∀ E ∈ mortes l ψ, Deriva φ E
  | [], _, _, h => fun E hE => h E hE
  | i :: l, ψ, φ, h => as_mortes_sao_resolucao l (morte i ψ) φ (a_morte_e_resolucao i ψ φ h)

/-- ★ **SEM NOME, AS MORTES REFUTAM POR RESOLUÇÃO.** -/
theorem sem_nome_as_mortes_refutam (φ : CNF n) (hs : ¬ SAT φ) : Deriva φ [] :=
  as_mortes_sao_resolucao (List.finRange n) φ φ (fun C hC => Deriva.dada hC) []
    ((AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia φ).mp hs)

end TGLExt.ALarguraEAResolucao

#print axioms TGLExt.ALarguraEAResolucao.o_limite_pela_largura
#print axioms TGLExt.ALarguraEAResolucao.o_tempo_pela_largura
#print axioms TGLExt.ALarguraEAResolucao.com_largura_logaritmica_o_tempo_e_polinomial
#print axioms TGLExt.ALarguraEAResolucao.as_mortes_sao_resolucao
#print axioms TGLExt.ALarguraEAResolucao.sem_nome_as_mortes_refutam
