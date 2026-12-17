import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Set.Basic
import TGLExt.AFronteiraNaLinguaClassica

/-!
# O fecho como projeção (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «Inscrita uma fórmula há uma projeção sobre si mesma de
ordem sucessória (leitura) e isso é a resposta; a leitura da projeção (matriz) inscrita como
sucessora de si mesma».

## 1. A projeção

`fecho S`: as cláusulas que toda leitura que cumpre `S` também cumpre.

* `o_fecho_e_extensivo`, `o_fecho_e_monotono`, `★ o_fecho_e_projecao` (aplicar de novo não
  muda), `o_fecho_guarda_os_modelos`.
* `★ a_resposta_esta_no_ponto_fixo`: a cláusula vazia está no fecho da fórmula inscrita se e
  somente se a fórmula não tem Nome.
* `o_fecho_do_zero_absoluto_e_tudo`: sem Nome, o fecho é o todo.

## 2. A ordem sucessória

`suc T k s`: o operador `T` aplicado `k` vezes em sucessão a partir de `s`.

* `★ a_sucessao_para`: todo operador extensivo sobre um universo finito de `N` cláusulas é
  sucessor de si mesmo depois de `N + 1` sucessões.
* `a_sucessao_sa_guarda_os_modelos`, `★ a_resposta_lida_na_sucessao`: se cada sucessão só
  acrescenta consequências, a cláusula sem leitura em qualquer sucessão prova que não há
  Nome.
* `as_clausulas_de_largura_k_sao_poucas`: as cláusulas de largura até `k` sobre `n` letras
  são `(2n + 1)^k`. `★ a_sucessao_de_largura_k_para`: todo fecho truncado em largura `k` para
  em `(2n + 1)^k + 1` sucessões.

## O que NÃO está aqui

* Que o fecho truncado em largura `k` seja completo: é correto sempre (segunda estrela da
  parte 2); que a cláusula vazia apareça nele sempre que não há Nome não está provado nem é
  afirmado. Para largura 2 a completude está em `OTrianguloAberto.a_regra_da_seta_le_o_sentido`.
* O custo de cada sucessão. A cota conta sucessões.
* Sem truncar, o universo das cláusulas sobre `n` letras não é polinomial em `n`.

`AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OFechoComoProjecao

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-! ## 1. A projeção -/

/-- A leitura `w` cumpre a cláusula `C`. -/
def cumpre (w : List Bool) (C : Cl) : Bool := C.any fun p => (w[p.1]? == some p.2)

/-- A leitura `w` cumpre todas as cláusulas de `S`. -/
def modelo (S : Set Cl) (w : List Bool) : Prop := ∀ C, C ∈ S → cumpre w C = true

/-- O fecho: o que toda leitura que cumpre `S` também cumpre. -/
def fecho (S : Set Cl) : Set Cl := {C | ∀ w, modelo S w → cumpre w C = true}

theorem o_fecho_e_extensivo (S : Set Cl) : S ⊆ fecho S := by
  intro C hC w hw
  exact hw C hC

theorem o_fecho_e_monotono {S T : Set Cl} (h : S ⊆ T) : fecho S ⊆ fecho T := by
  intro C hC w hw
  exact hC w (fun D hD => hw D (h hD))

theorem o_fecho_guarda_os_modelos (S : Set Cl) (w : List Bool) :
    modelo (fecho S) w ↔ modelo S w :=
  ⟨fun h C hC => h C (o_fecho_e_extensivo S hC), fun h C hC => hC w h⟩

/-- ★ O fecho é projeção: aplicado de novo, não muda. -/
theorem o_fecho_e_projecao (S : Set Cl) : fecho (fecho S) = fecho S := by
  apply Set.Subset.antisymm
  · intro C hC w hw
    exact hC w ((o_fecho_guarda_os_modelos S w).mpr hw)
  · exact o_fecho_e_extensivo (fecho S)

/-- A fórmula inscrita, como conjunto de cláusulas. -/
def inscrita (f : Fm) : Set Cl := {C | C ∈ f}

theorem modelo_inscrita (f : Fm) (w : List Bool) :
    modelo (inscrita f) w ↔ verificaNaFita f w = true := by
  constructor
  · intro h
    exact List.all_eq_true.mpr (fun C hC => h C hC)
  · intro h C hC
    exact List.all_eq_true.mp h C hC

/-- ★ A resposta está no ponto fixo: a cláusula vazia está no fecho se e somente se a
fórmula não tem Nome. -/
theorem a_resposta_esta_no_ponto_fixo (f : Fm) :
    ([] : Cl) ∈ fecho (inscrita f) ↔ ¬ satisfazivel f := by
  constructor
  · rintro h ⟨w, hw⟩
    have h1 : cumpre w [] = true := h w ((modelo_inscrita f w).mpr hw)
    simp [cumpre] at h1
  · intro hns w hw
    exact absurd ⟨w, (modelo_inscrita f w).mp hw⟩ hns

/-- Sem Nome, o fecho é o todo. -/
theorem o_fecho_do_zero_absoluto_e_tudo (f : Fm) (h : ¬ satisfazivel f) :
    fecho (inscrita f) = Set.univ := by
  apply Set.eq_univ_of_forall
  intro C w hw
  exact absurd ⟨w, (modelo_inscrita f w).mp hw⟩ h

/-! ## 2. A ordem sucessória -/

section Sucessao

variable {α : Type}

/-- O operador aplicado `k` vezes em sucessão. -/
def suc (T : Finset α → Finset α) : ℕ → Finset α → Finset α
  | 0, s => s
  | k + 1, s => T (suc T k s)

theorem ponto_fixo_fica (T : Finset α → Finset α) (s : Finset α) (j : ℕ)
    (hj : T (suc T j s) = suc T j s) : ∀ d : ℕ, suc T (j + d) s = suc T j s
  | 0 => rfl
  | d + 1 => by
      show T (suc T (j + d) s) = suc T j s
      rw [ponto_fixo_fica T s j hj d, hj]

theorem para_ou_cresce (T : Finset α → Finset α) (hT : ∀ s, s ⊆ T s) (s : Finset α) :
    ∀ k : ℕ, (∃ j, j ≤ k ∧ T (suc T j s) = suc T j s) ∨ k ≤ (suc T k s).card
  | 0 => Or.inr (Nat.zero_le _)
  | k + 1 => by
      rcases para_ou_cresce T hT s k with ⟨j, hj, hf⟩ | hc
      · exact Or.inl ⟨j, Nat.le_succ_of_le hj, hf⟩
      · by_cases hf : T (suc T k s) = suc T k s
        · exact Or.inl ⟨k, Nat.le_succ k, hf⟩
        · right
          have hss : suc T k s ⊂ T (suc T k s) :=
            Finset.ssubset_iff_subset_ne.mpr ⟨hT _, fun e => hf e.symm⟩
          have hlt := Finset.card_lt_card hss
          show k + 1 ≤ (T (suc T k s)).card
          omega

/-- ★ A sucessão para: depois de `N + 1` sucessões o operador é sucessor de si mesmo. -/
theorem a_sucessao_para [Fintype α] (T : Finset α → Finset α) (hT : ∀ s, s ⊆ T s)
    (s : Finset α) :
    T (suc T (Fintype.card α + 1) s) = suc T (Fintype.card α + 1) s := by
  rcases para_ou_cresce T hT s (Fintype.card α + 1) with ⟨j, hj, hf⟩ | hc
  · obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le hj
    have e := ponto_fixo_fica T s j hf d
    rw [← hd] at e
    rw [e, hf]
  · have hle := Finset.card_le_univ (suc T (Fintype.card α + 1) s)
    omega

/-- A sucessão que só acrescenta consequências guarda os modelos. -/
theorem a_sucessao_sa_guarda_os_modelos {W : Type} (sat : W → α → Prop)
    (T : Finset α → Finset α)
    (hs : ∀ (s : Finset α) (w : W), (∀ c ∈ s, sat w c) → ∀ c ∈ T s, sat w c)
    (s : Finset α) (w : W) (hw : ∀ c ∈ s, sat w c) : ∀ k : ℕ, ∀ c ∈ suc T k s, sat w c
  | 0 => hw
  | k + 1 => hs _ w (a_sucessao_sa_guarda_os_modelos sat T hs s w hw k)

/-- ★ A resposta lida na sucessão: a cláusula sem leitura em qualquer sucessão prova que
não há leitura que cumpra o ponto de partida. -/
theorem a_resposta_lida_na_sucessao {W : Type} (sat : W → α → Prop)
    (T : Finset α → Finset α)
    (hs : ∀ (s : Finset α) (w : W), (∀ c ∈ s, sat w c) → ∀ c ∈ T s, sat w c)
    (s : Finset α) (z : α) (hz : ∀ w, ¬ sat w z) (k : ℕ) (h : z ∈ suc T k s) :
    ¬ ∃ w, ∀ c ∈ s, sat w c :=
  fun ⟨w, hw⟩ => hz w (a_sucessao_sa_guarda_os_modelos sat T hs s w hw k z h)

end Sucessao

/-- As cláusulas de largura até `k` sobre `n` letras são `(2n + 1)^k`. -/
theorem as_clausulas_de_largura_k_sao_poucas (n k : ℕ) :
    Fintype.card (Fin k → Option (Fin n × Bool)) = (n * 2 + 1) ^ k := by
  rw [Fintype.card_fun, Fintype.card_option, Fintype.card_prod, Fintype.card_bool]
  simp

/-- ★ Todo fecho truncado em largura `k` para em `(2n + 1)^k + 1` sucessões. -/
theorem a_sucessao_de_largura_k_para (n k : ℕ)
    (T : Finset (Fin k → Option (Fin n × Bool)) → Finset (Fin k → Option (Fin n × Bool)))
    (hT : ∀ s, s ⊆ T s) (s : Finset (Fin k → Option (Fin n × Bool))) :
    T (suc T ((n * 2 + 1) ^ k + 1) s) = suc T ((n * 2 + 1) ^ k + 1) s := by
  have h := a_sucessao_para T hT s
  rw [as_clausulas_de_largura_k_sao_poucas] at h
  exact h

end TGLExt.OFechoComoProjecao
