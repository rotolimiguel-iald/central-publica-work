import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Dedup
import Mathlib.Tactic.Linarith
import TGLExt.OFechoInteiro

/-!
# O prazo do fecho (candidato, 15/12/2026)

`OFechoCompleto` e `OFechoInteiro` dizem que a resposta aparece em ALGUMA sucessão. Aqui a
sucessão ganha prazo contado.

* `listas A k`: todas as cláusulas de largura até `k` com letras de `A`
  (`mem_listas`, `listas_length`: no máximo `(|A| + 1)^k`).
* `est k n f t`: na sucessão `t` nada de novo aparece. `est_passa`, `est_fica`: quem parou
  fica parado.
* `no_universo`, `o_tamanho_do_fecho`: o fecho truncado em largura `k` tem no máximo
  `|f| + (2n + 1)^k` cláusulas distintas, em qualquer sucessão.
* `prazo k n f = |f| + (2n + 1)^k + 1`.
* `★ a_sucessao_do_fecho_para`: a sucessão para dentro do prazo.
* `★ a_resposta_em_prazo_contado`: onde o truncamento em largura `k` não corta, a cláusula
  vazia está na sucessão de número `prazo k n f` se e somente se a fórmula não tem Nome.

Para `k` fixo o prazo é polinomial em `n` e em `|f|`. O que NÃO está aqui: que largura
fixa baste para toda fórmula (é a hipótese `hnc`, a parede); o custo de cada sucessão; a
fita. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OPrazoDoFecho

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OFechoInteiro

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-! ## O universo das cláusulas de largura até `k` -/

/-- Todas as cláusulas de largura até `k` com letras de `A`. -/
def listas (A : Cl) : ℕ → List Cl
  | 0 => [[]]
  | k + 1 => [] :: A.flatMap fun a => (listas A k).map fun l => a :: l

theorem mem_listas (A : Cl) : ∀ (k : ℕ) (l : Cl), l.length ≤ k → (∀ x ∈ l, x ∈ A) →
    l ∈ listas A k
  | 0, [], _, _ => List.mem_singleton.mpr rfl
  | 0, _ :: _, h, _ => absurd h (by simp)
  | k + 1, [], _, _ => by
      show ([] : Cl) ∈ [] :: A.flatMap fun a => (listas A k).map fun l => a :: l
      exact List.mem_cons_self
  | k + 1, a :: l, h, hA => by
      have hl : l.length ≤ k := Nat.le_of_succ_le_succ h
      have ih := mem_listas A k l hl (fun x hx => hA x (List.mem_cons_of_mem _ hx))
      show a :: l ∈ [] :: A.flatMap fun a => (listas A k).map fun l => a :: l
      exact List.mem_cons_of_mem _
        (List.mem_flatMap.mpr ⟨a, hA a List.mem_cons_self, List.mem_map.mpr ⟨l, ih, rfl⟩⟩)

theorem flat_len (L : List Cl) : ∀ A : Cl,
    (A.flatMap fun a => L.map fun l => a :: l).length = A.length * L.length
  | [] => by simp
  | a :: A => by
      rw [List.flatMap_cons, List.length_append, List.length_map, flat_len L A,
        List.length_cons]
      ring

theorem listas_length (A : Cl) : ∀ k : ℕ, (listas A k).length ≤ (A.length + 1) ^ k
  | 0 => by
      show ([[]] : List Cl).length ≤ (A.length + 1) ^ 0
      simp
  | k + 1 => by
      have ih := listas_length A k
      have hp : 1 ≤ (A.length + 1) ^ k := Nat.one_le_pow _ _ (by omega)
      have hm := Nat.mul_le_mul_left A.length ih
      have e : (listas A (k + 1)).length = A.length * (listas A k).length + 1 := by
        show (([] : Cl) :: A.flatMap fun a => (listas A k).map fun l => a :: l).length = _
        rw [List.length_cons, flat_len]
      rw [e, pow_succ]
      nlinarith

/-! ## A sucessão só depende de quem está nela -/

theorem mem_res_n (n : ℕ) (g : Fm) (E : Cl) (h : E ∈ resolventes n g) :
    ∃ i, i < n ∧ ∃ C, C ∈ g ∧ (i, true) ∈ C ∧ (∀ p ∈ C, p.1 ≤ i) ∧
      ∃ D, D ∈ g ∧ (i, false) ∈ D ∧ (∀ p ∈ D, p.1 ≤ i) ∧ E = resolvente i C D := by
  obtain ⟨i, hi, h1⟩ := List.mem_flatMap.mp h
  obtain ⟨C, hC, h2⟩ := List.mem_flatMap.mp h1
  obtain ⟨D, hD, hE⟩ := List.mem_map.mp h2
  have hC' := List.mem_filter.mp hC
  have hD' := List.mem_filter.mp hD
  have hC2 := of_decide_eq_true hC'.2
  have hD2 := of_decide_eq_true hD'.2
  exact ⟨i, List.mem_range.mp hi, C, hC'.1, hC2.1, hC2.2, D, hD'.1, hD2.1, hD2.2, hE.symm⟩

theorem passoK_sub (k n : ℕ) (g g' : Fm) (h : ∀ C, C ∈ g → C ∈ g') (E : Cl)
    (hE : E ∈ passoK k n g) : E ∈ passoK k n g' := by
  have hE' : E ∈ g ++ (resolventes n g).filter (fun C => decide (C.length ≤ k)) := hE
  show E ∈ g' ++ (resolventes n g').filter (fun C => decide (C.length ≤ k))
  rcases List.mem_append.mp hE' with h1 | h1
  · exact List.mem_append_left _ (h E h1)
  · have hf := List.mem_filter.mp h1
    obtain ⟨i, hi, C, hC, hCi, hCl, D, hD, hDi, hDl, e⟩ := mem_res_n n g E hf.1
    subst e
    have hr := mem_resolventes_intro n g' i hi C D (h C hC) (h D hD) hCi hDi hCl hDl
    exact List.mem_append_right _ (List.mem_filter.mpr ⟨hr, hf.2⟩)

/-- Na sucessão `t` nada de novo aparece. -/
def est (k n : ℕ) (f : Fm) (t : ℕ) : Prop :=
  ∀ C, C ∈ sucK k n (t + 1) f → C ∈ sucK k n t f

theorem est_passa (k n : ℕ) (f : Fm) (t : ℕ) (h : est k n f t) : est k n f (t + 1) := by
  intro C hC
  have hC' : C ∈ passoK k n (sucK k n (t + 1) f) := hC
  have h2 := passoK_sub k n (sucK k n (t + 1) f) (sucK k n t f) h C hC'
  exact h2

theorem est_fica (k n : ℕ) (f : Fm) (j : ℕ) (h : est k n f j) :
    ∀ d : ℕ, est k n f (j + d)
  | 0 => h
  | d + 1 => est_passa k n f (j + d) (est_fica k n f j h d)

theorem parado_fica (k n : ℕ) (f : Fm) (j : ℕ) (h : est k n f j) (C : Cl) :
    ∀ d : ℕ, C ∈ sucK k n (j + d) f → C ∈ sucK k n j f
  | 0, hC => hC
  | d + 1, hC => parado_fica k n f j h C d (est_fica k n f j h d C hC)

/-! ## O tamanho do fecho -/

theorem no_universo (k n : ℕ) (f : Fm) :
    ∀ (t : ℕ) (C : Cl), C ∈ sucK k n t f → C ∈ f ∨ C.length ≤ k
  | 0, _, h => Or.inl h
  | t + 1, C, h => by
      have h' : C ∈ sucK k n t f ++
          (resolventes n (sucK k n t f)).filter (fun C => decide (C.length ≤ k)) := h
      rcases List.mem_append.mp h' with h1 | h1
      · exact no_universo k n f t C h1
      · exact Or.inr (of_decide_eq_true (List.mem_filter.mp h1).2)

theorem o_tamanho_do_fecho (k n : ℕ) (f : Fm) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (t : ℕ) :
    (sucK k n t f).toFinset.card ≤ f.length + (2 * n + 1) ^ k := by
  have hsub : (sucK k n t f).toFinset ⊆ (f ++ listas (lits n) k).toFinset := by
    intro C hC
    have hC' := List.mem_toFinset.mp hC
    apply List.mem_toFinset.mpr
    rcases no_universo k n f t C hC' with h1 | h1
    · exact List.mem_append_left _ h1
    · apply List.mem_append_right
      apply mem_listas (lits n) k C h1
      intro p hp
      have hm := mem_lits n p.1 p.2 (lim_sucK k n f hlim t C hC' p hp)
      exact hm
  have h1 := Finset.card_le_card hsub
  have h2 := List.toFinset_card_le (f ++ listas (lits n) k)
  have h3 := listas_length (lits n) k
  rw [lits_length] at h3
  rw [List.length_append] at h2
  omega

/-! ## O prazo -/

theorem para_ou_cresce (k n : ℕ) (f : Fm) :
    ∀ t : ℕ, (∃ j, j ≤ t ∧ est k n f j) ∨ t ≤ (sucK k n t f).toFinset.card
  | 0 => Or.inr (Nat.zero_le _)
  | t + 1 => by
      rcases para_ou_cresce k n f t with ⟨j, hj, hf⟩ | hc
      · exact Or.inl ⟨j, Nat.le_succ_of_le hj, hf⟩
      · by_cases hest : est k n f t
        · exact Or.inl ⟨t, Nat.le_succ t, hest⟩
        · right
          have hsub : (sucK k n t f).toFinset ⊆ (sucK k n (t + 1) f).toFinset := by
            intro C hC
            exact List.mem_toFinset.mpr
              (sucK_cresce k n f C t 1 (List.mem_toFinset.mp hC))
          have hne : (sucK k n t f).toFinset ≠ (sucK k n (t + 1) f).toFinset := by
            intro e
            apply hest
            intro C hC
            have hm := List.mem_toFinset.mpr hC
            rw [← e] at hm
            exact List.mem_toFinset.mp hm
          have hlt := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hsub, hne⟩)
          omega

/-- O prazo do fecho truncado em largura `k`. -/
def prazo (k n : ℕ) (f : Fm) : ℕ := f.length + (2 * n + 1) ^ k + 1

/-- ★ A sucessão do fecho para dentro do prazo. -/
theorem a_sucessao_do_fecho_para (k n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : ∃ j, j ≤ prazo k n f ∧ est k n f j := by
  rcases para_ou_cresce k n f (prazo k n f) with h | hc
  · exact h
  · have hb := o_tamanho_do_fecho k n f hlim (prazo k n f)
    unfold prazo at hc hb
    omega

/-- ★ A resposta em prazo contado. -/
theorem a_resposta_em_prazo_contado (k n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (hnc : ∀ t : ℕ, ∀ E ∈ resolventes n (sucK k n t f), E.length ≤ k) :
    ([] : Cl) ∈ sucK k n (prazo k n f) f ↔ ¬ satisfazivel f := by
  constructor
  · exact o_fecho_truncado_e_correto k n (prazo k n f) f
  · intro hns
    obtain ⟨t, ht⟩ := o_fecho_e_completo_onde_nao_corta k n f hlim hnc hns
    obtain ⟨j, hj, hest⟩ := a_sucessao_do_fecho_para k n f hlim
    have hj0 : ([] : Cl) ∈ sucK k n j f := by
      by_cases htj : t ≤ j
      · obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le htj
        rw [hd]
        exact sucK_cresce k n f [] t d ht
      · obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt (Nat.lt_of_not_le htj))
        rw [hd] at ht
        exact parado_fica k n f j hest [] d ht
    obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le hj
    rw [hd]
    exact sucK_cresce k n f [] j d hj0

end TGLExt.OPrazoDoFecho
