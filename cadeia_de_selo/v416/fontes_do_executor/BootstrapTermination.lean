import BootstrapReadStep

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Continuação semântica da ORDEM-011 r2: executar até o sinal, sem usar
esgotamento de combustível como resposta. Usa a cota finita já existente
do livro; não afirma tempo polinomial nem realização em TM2.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OPassoFiel
open TGLExt.AparedeDoPassoIngenuo TGLExt.OSolverGF2 TGLExt.OSinalDeRetorno
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.OAlgoritmoPenP TGLExt.ODentroOuMorto TGLExt.OFechoDoCampo

/-- A chamada de um passo ao laço conserva exatamente o livro do sucessor. -/
theorem step_book_matches_existing_loop {n : ℕ} (φ : CNF n) (c next : Config n)
    (h : passoMaquina φ c = some next) :
    (lacoComLivro φ 1 c.esp c.ponto c.pilha c.livro).2.2 = next.livro := by
  unfold passoMaquina at h
  dsimp only at h
  split at h
  · cases h
  · split at h
    · cases h
    · split at h
      · split at h
        · cases h
        · cases h
          simp_all [lacoComLivro]
      · split at h
        · cases h
          simp_all [lacoComLivro]
        · cases h

/-- Reutiliza a prova v415 de não repetição; não assume uma nova política de poda. -/
theorem step_preserves_distinct_book {n : ℕ} (φ : CNF n) (c next : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup)
    (h : readStep φ c = .inl next) : (next.livro.map imagemDoLivro).Nodup := by
  have hs := (readStep_next_iff φ c next).mp h
  have hb := step_book_matches_existing_loop φ c next hs
  have hn := o_livro_nunca_repete φ 1 c.esp c.ponto c.pilha c.livro
    (lacoComLivro φ 1 c.esp c.ponto c.pilha c.livro).1
    (lacoComLivro φ 1 c.esp c.ponto c.pilha c.livro).2.1
    (lacoComLivro φ 1 c.esp c.ponto c.pilha c.livro).2.2 hnd rfl
  rwa [hb] at hn

theorem distinct_book_bound {n : ℕ} (c : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup) : c.livro.length ≤ aCotaDoLivro n := by
  have hc : (c.livro.map imagemDoLivro).toFinset.card ≤
      Fintype.card ((Fin n → Option (ZMod 2)) × (Fin n × Bool)) := by
    rw [← Finset.card_univ]
    exact Finset.card_le_card (Finset.subset_univ _)
  rw [List.toFinset_card_of_nodup hnd, List.length_map] at hc
  exact hc

/-- A igualdade exata por transição: registro de uma porta ou consumo de um ponto da pilha. -/
theorem step_book_stack_balance {n : ℕ} (φ : CNF n) (c next : Config n)
    (h : readStep φ c = .inl next) :
    2 * next.livro.length + c.pilha.length =
      2 * c.livro.length + next.pilha.length + 1 := by
  have hs := (readStep_next_iff φ c next).mp h
  unfold passoMaquina at hs
  dsimp only at hs
  split at hs
  · cases hs
  · split at hs
    · cases hs
    · split at hs
      · split at hs
        · cases hs
        · cases hs
          simp_all
          omega
      · split at hs
        · cases hs
          simp_all
          omega
        · cases hs

/-- Esta medida é finita, mas sua cota conhecida é exponencial em n. -/
def remainingRank {n : ℕ} (c : Config n) : ℕ :=
  2 * (aCotaDoLivro n - c.livro.length) + c.pilha.length

theorem step_decreases_rank {n : ℕ} (φ : CNF n) (c next : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup)
    (h : readStep φ c = .inl next) : remainingRank next < remainingRank c := by
  have hb := distinct_book_bound c hnd
  have hnext := distinct_book_bound next (step_preserves_distinct_book φ c next hnd h)
  have he := step_book_stack_balance φ c next h
  unfold remainingRank
  omega

/-- Execução efetiva de alto nível. O parâmetro proposicional e a prova de terminação são apagados.
    O corpo lê o bootstrap e recorre apenas quando há sucessor; não recebe combustível. -/
def executeRead {n : ℕ} (φ : CNF n) (c : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup) : Bool :=
  match h : readStep φ c with
  | .inr b => b
  | .inl next => executeRead φ next (step_preserves_distinct_book φ c next hnd h)
termination_by remainingRank c
decreasing_by exact step_decreases_rank φ c next hnd h

/-- A execução chega a um sinal em uma quantidade finita de leituras, com a medida existente. -/
theorem executeRead_reaches_signal {n : ℕ} (φ : CNF n) (c : Config n)
    (hnd : (c.livro.map imagemDoLivro).Nodup) :
    ∃ k, k ≤ remainingRank c + 1 ∧ readRun φ c k = .inr (executeRead φ c hnd) := by
  rw [executeRead]
  split
  · rename_i b hs
    exact ⟨1, by omega, by simp [readRun, advanceRead, hs]⟩
  · rename_i next hs
    obtain ⟨k, hk, hr⟩ := executeRead_reaches_signal φ next
      (step_preserves_distinct_book φ c next hnd hs)
    have hd := step_decreases_rank φ c next hnd hs
    refine ⟨k + 1, by omega, ?_⟩
    simpa [readRun, Function.iterate_succ_apply, advanceRead, hs] using hr
termination_by remainingRank c
decreasing_by
  apply step_decreases_rank <;> assumption

/-- O estado inicial tem livro vazio; a execução só devolve o sinal lido. -/
def executeBootstrap {n : ℕ} (φ : CNF n) : Bool :=
  executeRead φ (initialConfig φ) (by simp [initialConfig])

theorem executeBootstrap_correct {n : ℕ} (φ : CNF n) :
    executeBootstrap φ = true ↔ SAT φ := by
  obtain ⟨k, _, h⟩ := executeRead_reaches_signal φ (initialConfig φ) (by simp [initialConfig])
  exact first_signal_is_exact φ k (executeBootstrap φ) h

theorem executeBootstrap_reaches_signal {n : ℕ} (φ : CNF n) :
    ∃ k, k ≤ 2 * aCotaDoLivro n + 1 ∧
      readRun φ (initialConfig φ) k = .inr (executeBootstrap φ) := by
  simpa [remainingRank, initialConfig, executeBootstrap] using
    executeRead_reaches_signal φ (initialConfig φ) (by simp [initialConfig])

#print axioms step_book_matches_existing_loop
#print axioms step_preserves_distinct_book
#print axioms step_book_stack_balance
#print axioms step_decreases_rank
#print axioms executeRead
#print axioms executeRead_reaches_signal
#print axioms executeBootstrap
#print axioms executeBootstrap_correct
#print axioms executeBootstrap_reaches_signal

end TGLExt.BootstrapReadStep
