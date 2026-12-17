import Mathlib.Data.List.Nodup
import TGLExt.ODoisLadosEmPrazo

/-!
# O fecho da janela e o terceiro lado (candidato, 15/12/2026)

Duas respostas em teorema sobre a hipótese «o truncamento não corta» de `OPrazoDoFecho`.

## 1. Uma classe em que ela vale: a janela

`janelaC w C`: dois postos quaisquer da cláusula distam menos que `w`.

* `a_seta_guarda_a_janela`: a seta entre duas cláusulas de janela `w`, feita no último posto
  das duas, é de janela `w`.
* `a_clausula_de_janela_e_curta`: cláusula de janela `w` sem letra repetida tem largura no
  máximo `4w`.
* `na_janela_o_truncamento_nao_corta`.
* `★ a_janela_em_prazo_contado`: para toda fórmula de janela `w` sobre `n` postos, a
  cláusula vazia está na sucessão de número `|f| + (2n + 1)^(4w) + 1` do fecho de largura
  `4w` se e somente se a fórmula não tem Nome. Sem outra hipótese.

## 2. Onde ela falha: o terceiro lado

* `tres`: duas cláusulas de três lados. `★ no_terceiro_lado_a_seta_tem_quatro`: a seta entre
  elas tem quatro lados. `no_terceiro_lado_o_truncamento_corta`: para `tres`, a hipótese de
  não cortar na largura 3 é falsa.

O que NÃO está aqui: que o fecho de largura 3 seja incompleto (a hipótese falhar não prova
que a cláusula vazia deixa de aparecer); cota para fórmulas sem janela. O prazo conta
sucessões. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OFechoDaJanela

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OFechoInteiro TGLExt.OPrazoDoFecho

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-! ## 1. A janela -/

/-- Dois postos quaisquer da cláusula distam menos que `w`. -/
def janelaC (w : ℕ) (C : Cl) : Prop := ∀ p ∈ C, ∀ q ∈ C, q.1 < p.1 + w

theorem a_seta_guarda_a_janela (w i : ℕ) (C D : Cl) (hC : janelaC w C) (hD : janelaC w D)
    (hCi : (i, true) ∈ C) (hDi : (i, false) ∈ D) (hCl : ∀ p ∈ C, p.1 ≤ i)
    (hDl : ∀ p ∈ D, p.1 ≤ i) : janelaC w (resolvente i C D) := by
  have sub : ∀ p ∈ resolvente i C D, p.1 ≤ i ∧ i < p.1 + w := by
    intro p hp
    rcases List.mem_append.mp (List.mem_dedup.mp hp) with h | h
    · have hpC := (mem_tira i true C p h).1
      have h2 : i < p.1 + w := hC p hpC (i, true) hCi
      exact ⟨hCl p hpC, h2⟩
    · have hpD := (mem_tira i false D p h).1
      have h2 : i < p.1 + w := hD p hpD (i, false) hDi
      exact ⟨hDl p hpD, h2⟩
  intro p hp q hq
  have a := sub p hp
  have b := sub q hq
  omega

theorem a_clausula_de_janela_e_curta (w : ℕ) :
    ∀ E : Cl, E.Nodup → janelaC w E → E.length ≤ 4 * w
  | [], _, _ => Nat.zero_le _
  | p0 :: T, hnd, hj => by
      have hmem0 : p0 ∈ p0 :: T := List.mem_cons_self
      have hnd2 : ((p0 :: T).map fun q : ℕ × Bool => (q.1 + w - (p0.1 + 1), q.2)).Nodup := by
        apply List.Nodup.map_on _ hnd
        intro x hx y hy hxy
        have h1 : x.1 + w - (p0.1 + 1) = y.1 + w - (p0.1 + 1) := (Prod.mk.inj hxy).1
        have h2 : x.2 = y.2 := (Prod.mk.inj hxy).2
        have hx0 := hj x hx p0 hmem0
        have hy0 := hj y hy p0 hmem0
        have h3 : x.1 = y.1 := by omega
        exact Prod.ext h3 h2
      have hsub : ((p0 :: T).map fun q : ℕ × Bool => (q.1 + w - (p0.1 + 1), q.2)) ⊆
          lits (2 * w) := by
        intro r hr
        obtain ⟨q, hq, e⟩ := List.mem_map.mp hr
        have hq0 := hj p0 hmem0 q hq
        have hpp := hj p0 hmem0 p0 hmem0
        have hlt : q.1 + w - (p0.1 + 1) < 2 * w := by omega
        have hm := mem_lits (2 * w) (q.1 + w - (p0.1 + 1)) q.2 hlt
        rw [← e]
        exact hm
      have h := (List.subperm_of_subset hnd2 hsub).length_le
      rw [List.length_map, lits_length] at h
      omega

theorem janela_na_sucessao (w k n : ℕ) (f : Fm) (hj : ∀ C ∈ f, janelaC w C) :
    ∀ t : ℕ, ∀ C ∈ sucK k n t f, janelaC w C
  | 0 => hj
  | t + 1 => by
      intro E hE
      have ih := janela_na_sucessao w k n f hj t
      have hE' : E ∈ sucK k n t f ++
          (resolventes n (sucK k n t f)).filter (fun C => decide (C.length ≤ k)) := hE
      rcases List.mem_append.mp hE' with h1 | h1
      · exact ih E h1
      · obtain ⟨i, _, C, hC, hCi, hCl, D, hD, hDi, hDl, e⟩ :=
          mem_res_n n (sucK k n t f) E (List.mem_filter.mp h1).1
        rw [e]
        exact a_seta_guarda_a_janela w i C D (ih C hC) (ih D hD) hCi hDi hCl hDl

theorem na_janela_o_truncamento_nao_corta (w n : ℕ) (f : Fm)
    (hj : ∀ C ∈ f, janelaC w C) :
    ∀ t : ℕ, ∀ E ∈ resolventes n (sucK (4 * w) n t f), E.length ≤ 4 * w := by
  intro t E hE
  obtain ⟨i, _, C, hC, hCi, hCl, D, hD, hDi, hDl, e⟩ :=
    mem_res_n n (sucK (4 * w) n t f) E hE
  have ih := janela_na_sucessao w (4 * w) n f hj t
  rw [e]
  exact a_clausula_de_janela_e_curta w (resolvente i C D) (List.nodup_dedup _)
    (a_seta_guarda_a_janela w i C D (ih C hC) (ih D hD) hCi hDi hCl hDl)

/-- ★ A janela em prazo contado. -/
theorem a_janela_em_prazo_contado (w n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hj : ∀ C ∈ f, janelaC w C) :
    ([] : Cl) ∈ sucK (4 * w) n (f.length + (2 * n + 1) ^ (4 * w) + 1) f ↔
      ¬ satisfazivel f :=
  a_resposta_em_prazo_contado (4 * w) n f hlim (na_janela_o_truncamento_nao_corta w n f hj)

/-! ## 2. O terceiro lado -/

/-- Duas cláusulas de três lados. -/
def tres : Fm := [[(0, true), (1, true), (4, true)], [(2, true), (3, true), (4, false)]]

/-- ★ No terceiro lado a seta tem quatro. -/
theorem no_terceiro_lado_a_seta_tem_quatro :
    resolvente 4 [(0, true), (1, true), (4, true)] [(2, true), (3, true), (4, false)] ∈
        resolventes 5 tres ∧
      (resolvente 4 [(0, true), (1, true), (4, true)]
        [(2, true), (3, true), (4, false)]).length = 4 := by
  refine ⟨?_, by decide⟩
  apply mem_resolventes_intro 5 tres 4 (by omega)
  · exact List.mem_cons_self
  · exact List.mem_cons_of_mem _ List.mem_cons_self
  · decide
  · decide
  · decide
  · decide

theorem no_terceiro_lado_o_truncamento_corta :
    ¬ ∀ t : ℕ, ∀ E ∈ resolventes 5 (sucK 3 5 t tres), E.length ≤ 3 := by
  intro h
  have h0 := h 0 _ no_terceiro_lado_a_seta_tem_quatro.1
  rw [no_terceiro_lado_a_seta_tem_quatro.2] at h0
  omega

end TGLExt.OFechoDaJanela
