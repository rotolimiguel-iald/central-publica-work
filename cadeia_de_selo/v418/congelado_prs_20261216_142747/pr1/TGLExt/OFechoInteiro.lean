import Mathlib.Data.List.Perm.Subperm
import TGLExt.OFechoCompleto

/-!
# O fecho inteiro (candidato, 14/12/2026)

`OFechoCompleto` deixou uma hipótese: o truncamento não corta. Aqui ela é provada para a
largura `2n`: sobre `n` letras, uma cláusula sem letra repetida tem no máximo `2n` letras.

* `lits n`: as `2n` letras com sinal sobre `n` postos (`lits_length`, `mem_lits`).
* `a_clausula_sem_repeticao_e_curta`: cláusula sem repetição sobre `n` postos tem largura
  no máximo `2n`.
* `lim_sucK`: a sucessão não cria posto novo.
* `a_largura_dois_n_nao_corta`: na largura `2n` o truncamento não corta nenhuma seta.
* `★ a_resposta_esta_na_sucessao_inteira`: para toda fórmula sobre `n` postos, a cláusula
  vazia aparece na sucessão de largura `2n` se e somente se a fórmula não tem Nome. Sem
  hipótese além de a fórmula caber em `n` postos.

O que NÃO está aqui: cota polinomial. Na largura `2n` o universo das cláusulas é exponencial
em `n`; a cota de sucessões de `OFechoComoProjecao` com `k = 2n` é `(2n + 1)^(2n) + 1`.
`AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OFechoInteiro

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- As letras com sinal sobre `n` postos. -/
def lits : ℕ → Cl
  | 0 => []
  | n + 1 => (n, true) :: (n, false) :: lits n

theorem lits_length : ∀ n : ℕ, (lits n).length = 2 * n
  | 0 => rfl
  | n + 1 => by
      show ((n, true) :: (n, false) :: lits n).length = 2 * (n + 1)
      rw [List.length_cons, List.length_cons, lits_length n]
      omega

theorem mem_lits : ∀ (n i : ℕ) (b : Bool), i < n → (i, b) ∈ lits n
  | 0, _, _, h => absurd h (Nat.not_lt_zero _)
  | n + 1, i, b, h => by
      show (i, b) ∈ (n, true) :: (n, false) :: lits n
      by_cases hi : i = n
      · rw [hi]
        cases b
        · exact List.mem_cons_of_mem _ List.mem_cons_self
        · exact List.mem_cons_self
      · have h2 : (i, b) ∈ lits n := mem_lits n i b (by omega)
        exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ h2)

theorem a_clausula_sem_repeticao_e_curta (n : ℕ) (C : Cl) (hnd : C.Nodup)
    (hlim : ∀ p ∈ C, p.1 < n) : C.length ≤ 2 * n := by
  have hsub : C ⊆ lits n := by
    intro p hp
    have h := mem_lits n p.1 p.2 (hlim p hp)
    exact h
  have h := (List.subperm_of_subset hnd hsub).length_le
  rw [lits_length] at h
  exact h

/-- A sucessão não cria posto novo. -/
theorem lim_sucK (k n : ℕ) (f : Fm) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    ∀ t : ℕ, ∀ C ∈ sucK k n t f, ∀ p ∈ C, p.1 < n
  | 0 => hlim
  | t + 1 => by
      intro E hE p hp
      have ih := lim_sucK k n f hlim t
      have hE' : E ∈ sucK k n t f ++
          (resolventes n (sucK k n t f)).filter fun C => decide (C.length ≤ k) := hE
      rcases List.mem_append.mp hE' with h1 | h1
      · exact ih E h1 p hp
      · obtain ⟨i, C, D, hC, hD, e⟩ :=
          mem_resolventes n (sucK k n t f) E (List.mem_filter.mp h1).1
        rw [e] at hp
        rcases List.mem_append.mp (List.mem_dedup.mp hp) with h2 | h2
        · exact ih C hC p (mem_tira i true C p h2).1
        · exact ih D hD p (mem_tira i false D p h2).1

/-- Na largura `2n` o truncamento não corta. -/
theorem a_largura_dois_n_nao_corta (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    ∀ t : ℕ, ∀ E ∈ resolventes n (sucK (2 * n) n t f), E.length ≤ 2 * n := by
  intro t E hE
  obtain ⟨i, C, D, hC, hD, e⟩ := mem_resolventes n (sucK (2 * n) n t f) E hE
  have hl := lim_sucK (2 * n) n f hlim t
  rw [e]
  apply a_clausula_sem_repeticao_e_curta n
  · exact List.nodup_dedup _
  · intro p hp
    rcases List.mem_append.mp (List.mem_dedup.mp hp) with h2 | h2
    · exact hl C hC p (mem_tira i true C p h2).1
    · exact hl D hD p (mem_tira i false D p h2).1

/-- ★ A resposta está na sucessão inteira: para toda fórmula sobre `n` postos. -/
theorem a_resposta_esta_na_sucessao_inteira (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    (∃ t : ℕ, ([] : Cl) ∈ sucK (2 * n) n t f) ↔ ¬ satisfazivel f :=
  a_resposta_esta_na_sucessao (2 * n) n f hlim (a_largura_dois_n_nao_corta n f hlim)

end TGLExt.OFechoInteiro
