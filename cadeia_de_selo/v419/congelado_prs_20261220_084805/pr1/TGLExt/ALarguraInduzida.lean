import Mathlib
import TGLExt.ALarguraEAResolucao

/-!
# A largura induzida da fórmula dá os baldes

Passo (1) do 77: os baldes não são mais hipótese externa; saem da própria fórmula.

`G φ k`: o grafo de eliminação depois de `k` mortes (na ordem das letras). `G φ 0` liga duas letras que
aparecem juntas numa cláusula; ao matar a letra `k`, todos os seus vizinhos ficam ligados entre si
(preenchimento). `balde φ j`: a letra `j` e os seus vizinhos posteriores no grafo do momento da sua morte.
`LarguraInduzida φ w`: todo balde tem no máximo `w + 1` letras (é a largura induzida da ordem; a largura de
árvore é o mínimo dela sobre as ordens [KNOWN, fora do kernel]).

**Derivado.**

1. ★ `a_clausula_e_clique`: em toda etapa `k` das mortes, as letras de cada cláusula são vizinhas duas a duas
   em `G φ k`. (A morte só junta letras vizinhas da letra que morre.)
2. ★ `os_baldes_contem`: toda cláusula de toda etapa cabe no balde da sua primeira letra.
3. ★ `a_largura_induzida_fecha`: com largura induzida `w`, o tempo (mortes + sombras) é no máximo
   `n + n·(n·4^(w+1))`; ★ `com_largura_induzida_logaritmica_o_tempo_e_polinomial`: se `2^(w+1) ≤ n^c`, o
   tempo é no máximo `n + n·(n·n^(2c))`. POLINOMIAL, só da fórmula.

O que falta para a fita: a máquina FinTM2 que faz as mortes sobre a sombra (passo 2).
-/

set_option autoImplicit false

namespace TGLExt.ALarguraInduzida

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 TGLExt.AMorteNoPocoComoSinal
open TGLExt.ALarguraEAResolucao

variable {n : ℕ}

/-- O grafo de eliminação depois de `k` mortes. -/
def G (φ : CNF n) : ℕ → Fin n → Fin n → Prop
  | 0, u, v => ∃ C ∈ φ, (∃ l ∈ C, l.var = u) ∧ (∃ l ∈ C, l.var = v)
  | k + 1, u, v => G φ k u v ∨ ∃ w : Fin n, w.val = k ∧ G φ k w u ∧ G φ k w v

theorem G_mono (φ : CNF n) {k k' : ℕ} (h : k ≤ k') (u v : Fin n) : G φ k u v → G φ k' u v := by
  induction h with
  | refl => exact id
  | step _ ih =>
    intro hg
    rw [G]
    exact Or.inl (ih hg)

theorem mortes_append : ∀ (l : List (Fin n)) (i : Fin n) (ψ : CNF n),
    mortes (l ++ [i]) ψ = morte i (mortes l ψ)
  | [], _, _ => rfl
  | j :: l, i, ψ => mortes_append l i (morte j ψ)

theorem take_succ_eq (k : ℕ) (hk : k < n) :
    (List.finRange n).take (k + 1) = (List.finRange n).take k ++ [⟨k, hk⟩] := by
  rw [List.take_succ, List.getElem?_eq_getElem (by rw [List.length_finRange]; exact hk)]
  simp

theorem mem_take (k : ℕ) (x : Fin n) (hx : x.val < k) : x ∈ (List.finRange n).take k := by
  rw [List.mem_take_iff_getElem]
  exact ⟨x.val, by rw [List.length_finRange]; omega, by simp⟩

theorem letra_de_afirma (i : Fin n) (C : Clausula n) (h : afirma i C = true) : ∃ a ∈ C, a.var = i := by
  obtain ⟨a, ha, hv⟩ := List.any_eq_true.mp h
  exact ⟨a, ha, by simp at hv; exact hv.1⟩

theorem letra_de_nega (i : Fin n) (C : Clausula n) (h : nega i C = true) : ∃ a ∈ C, a.var = i := by
  obtain ⟨a, ha, hv⟩ := List.any_eq_true.mp h
  exact ⟨a, ha, by simp at hv; exact hv.1⟩

/-- ★ **A CLÁUSULA É CLIQUE.** -/
theorem a_clausula_e_clique (φ : CNF n) : ∀ k, k ≤ n →
    ∀ E ∈ mortes ((List.finRange n).take k) φ, ∀ l ∈ E, ∀ l' ∈ E, G φ k l.var l'.var
  | 0, _ => by
    intro E hE l hl l' hl'
    simp only [List.take_zero, mortes] at hE
    rw [G]
    exact ⟨E, hE, ⟨l, hl, rfl⟩, ⟨l', hl', rfl⟩⟩
  | k + 1, hk => by
    intro E hE l hl l' hl'
    have ih := a_clausula_e_clique φ k (by omega)
    rw [take_succ_eq k (by omega), mortes_append] at hE
    rw [G]
    unfold morte at hE
    rcases List.mem_append.mp hE with h1 | h1
    · exact Or.inl (ih E (List.mem_filter.mp h1).1 l hl l' hl')
    · obtain ⟨C, hC, h2⟩ := List.mem_flatMap.mp h1
      obtain ⟨D, hD, rfl⟩ := List.mem_map.mp h2
      have hCψ := (List.mem_filter.mp hC).1
      have hDψ := (List.mem_filter.mp hD).1
      obtain ⟨a, haC, hav⟩ := letra_de_afirma _ C
        ((Bool.and_eq_true _ _).mp (List.mem_filter.mp hC).2).1
      obtain ⟨b, hbD, hbv⟩ := letra_de_nega _ D
        ((Bool.and_eq_true _ _).mp (List.mem_filter.mp hD).2).1
      rcases List.mem_append.mp hl with hlC | hlD <;>
        rcases List.mem_append.mp hl' with hlC' | hlD'
      · exact Or.inl (ih C hCψ l (tira_contida _ C l hlC) l' (tira_contida _ C l' hlC'))
      · refine Or.inr ⟨⟨k, by omega⟩, rfl, ?_, ?_⟩
        · rw [← hav]; exact ih C hCψ a haC l (tira_contida _ C l hlC)
        · rw [← hbv]; exact ih D hDψ b hbD l' (tira_contida _ D l' hlD')
      · refine Or.inr ⟨⟨k, by omega⟩, rfl, ?_, ?_⟩
        · rw [← hbv]; exact ih D hDψ b hbD l (tira_contida _ D l hlD)
        · rw [← hav]; exact ih C hCψ a haC l' (tira_contida _ C l' hlC')
      · exact Or.inl (ih D hDψ l (tira_contida _ D l hlD) l' (tira_contida _ D l' hlD'))

open Classical in
/-- O balde da letra `j`: ela e os seus vizinhos posteriores no grafo do momento da sua morte. -/
noncomputable def balde (φ : CNF n) (j : Fin n) : Finset (Fin n) :=
  Finset.univ.filter fun v => v = j ∨ (j < v ∧ G φ j.val j v)

open Classical in
theorem mem_balde (φ : CNF n) (j v : Fin n) : v ∈ balde φ j ↔ v = j ∨ (j < v ∧ G φ j.val j v) := by
  unfold balde
  simp

/-- Os baldes, um por letra. -/
noncomputable def baldes (φ : CNF n) : List (Finset (Fin n)) := (List.finRange n).map (balde φ)

/-- A largura induzida da ordem das letras é no máximo `w`. -/
def LarguraInduzida (φ : CNF n) (w : ℕ) : Prop := ∀ j, (balde φ j).card ≤ w + 1

theorem a_largura_dos_baldes (φ : CNF n) (w : ℕ) (h : LarguraInduzida φ w) :
    Largura (baldes φ) w := by
  intro b hb
  rw [baldes, List.mem_map] at hb
  obtain ⟨j, _, rfl⟩ := hb
  exact h j

/-- ★ **OS BALDES CONTÊM.** -/
theorem os_baldes_contem (φ : CNF n) (k : ℕ) (hk : k < n) :
    ∀ E ∈ mortes ((List.finRange n).take k) φ, cabe (baldes φ) E := by
  intro E hE
  by_cases hE0 : E = []
  · subst hE0
    exact ⟨balde φ ⟨0, by omega⟩, List.mem_map.mpr ⟨_, List.mem_finRange _, rfl⟩, by simp⟩
  · have hS : (E.map Literal.var).toFinset.Nonempty := by
      obtain ⟨a, ha⟩ := List.exists_mem_of_ne_nil E hE0
      exact ⟨a.var, List.mem_toFinset.mpr (List.mem_map.mpr ⟨a, ha, rfl⟩)⟩
    set j := (E.map Literal.var).toFinset.min' hS with hj
    obtain ⟨a, haE, hav⟩ := List.mem_map.mp
      (List.mem_toFinset.mp ((E.map Literal.var).toFinset.min'_mem hS))
    refine ⟨balde φ j, List.mem_map.mpr ⟨j, List.mem_finRange _, rfl⟩, ?_⟩
    intro l hl
    have hle : j ≤ l.var := (E.map Literal.var).toFinset.min'_le _
      (List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, hl, rfl⟩))
    have hvivo : k ≤ j.val := by
      by_contra hlt
      have hm := as_mortes_apagam ((List.finRange n).take k) φ [] (by simp) E hE a haE
      apply hm
      rw [List.nil_append, hav]
      exact mem_take k j (by omega)
    rw [mem_balde]
    by_cases heq : l.var = j
    · exact Or.inl heq
    · refine Or.inr ⟨lt_of_le_of_ne hle (Ne.symm heq), ?_⟩
      have hc := a_clausula_e_clique φ k hk.le E hE a haE l hl
      rw [hav] at hc
      exact G_mono φ hvivo j l.var hc

/-- ★ **A LARGURA INDUZIDA FECHA.** -/
theorem a_largura_induzida_fecha (φ : CNF n) (w : ℕ) (h : LarguraInduzida φ w) :
    AFronteiraComoClausulaVazia.tempo φ ≤ n + n * (n * 4 ^ (w + 1)) := by
  have ht := o_tempo_pela_largura φ (baldes φ) w (a_largura_dos_baldes φ w h)
    (fun k hk => os_baldes_contem φ k hk)
  simpa [baldes] using ht

/-- ★ **COM LARGURA INDUZIDA LOGARÍTMICA O TEMPO É POLINOMIAL.** -/
theorem com_largura_induzida_logaritmica_o_tempo_e_polinomial (φ : CNF n) (w c : ℕ)
    (h : LarguraInduzida φ w) (hlog : 2 ^ (w + 1) ≤ n ^ c) :
    AFronteiraComoClausulaVazia.tempo φ ≤ n + n * (n * n ^ (2 * c)) :=
  com_largura_logaritmica_o_tempo_e_polinomial φ (baldes φ) w c (a_largura_dos_baldes φ w h)
    (fun k hk => os_baldes_contem φ k hk) (by simp [baldes]) hlog

end TGLExt.ALarguraInduzida

#print axioms TGLExt.ALarguraInduzida.a_clausula_e_clique
#print axioms TGLExt.ALarguraInduzida.os_baldes_contem
#print axioms TGLExt.ALarguraInduzida.a_largura_induzida_fecha
#print axioms TGLExt.ALarguraInduzida.com_largura_induzida_logaritmica_o_tempo_e_polinomial
