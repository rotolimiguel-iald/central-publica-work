import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Set.Basic
import TGLExt.AFronteiraNaLinguaClassica
import Mathlib.Data.List.Perm.Subperm
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Dedup
import Mathlib.Tactic.Linarith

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


/-!
# O fecho truncado (candidato, 14/12/2026)

O operador concreto da sucessão de `OFechoComoProjecao`: a seta entre duas cláusulas (o
resolvente), aplicada a todos os pares, guardando só o que tem largura até `k`.

* `★ o_resolvente_e_consequencia`: a leitura que cumpre duas cláusulas cumpre o resolvente
  delas em qualquer letra.
* `a_largura_do_resolvente`: o resolvente não é mais largo que as duas juntas.
* `o_passo_guarda_as_leituras`: uma sucessão do fecho truncado não ganha nem perde leitura.
* `a_sucessao_guarda_o_sentido`: depois de `t` sucessões o sentido é o mesmo.
* `★ o_fecho_truncado_e_correto`: se a cláusula vazia aparece em alguma sucessão, a fórmula
  não tem Nome. Vale para toda fórmula, toda largura `k` e todo número de sucessões.

O que NÃO está aqui: a completude. Que a cláusula vazia apareça no fecho truncado em largura
`k` sempre que a fórmula não tem Nome não está provado nem é afirmado. `AFronteira` segue
`[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OFechoTruncado

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- A cláusula sem a letra `i` no sinal `b`. -/
def tira (i : ℕ) (b : Bool) (C : Cl) : Cl := C.filter fun p => !(p.1 == i && p.2 == b)

/-- O resolvente de `C` e `D` na letra `i`, sem letra repetida. -/
def resolvente (i : ℕ) (C D : Cl) : Cl := (tira i true C ++ tira i false D).dedup

/-- ★ O resolvente é consequência. -/
theorem o_resolvente_e_consequencia (w : List Bool) (i : ℕ) (C D : Cl)
    (hC : cumpre w C = true) (hD : cumpre w D = true) :
    cumpre w (resolvente i C D) = true := by
  obtain ⟨p, hp, hpw⟩ := List.any_eq_true.mp hC
  obtain ⟨q, hq, hqw⟩ := List.any_eq_true.mp hD
  have hpw' : w[p.1]? = some p.2 := beq_iff_eq.mp hpw
  have hqw' : w[q.1]? = some q.2 := beq_iff_eq.mp hqw
  by_cases h1 : (p.1 == i && p.2 == true) = true
  · by_cases h2 : (q.1 == i && q.2 == false) = true
    · exfalso
      have a1 := Bool.and_eq_true_iff.mp h1
      have a2 := Bool.and_eq_true_iff.mp h2
      have e1 : p.1 = i := beq_iff_eq.mp a1.1
      have e2 : p.2 = true := beq_iff_eq.mp a1.2
      have e3 : q.1 = i := beq_iff_eq.mp a2.1
      have e4 : q.2 = false := beq_iff_eq.mp a2.2
      rw [e1, e2] at hpw'
      rw [e3, e4, hpw'] at hqw'
      simp at hqw'
    · have hm : q ∈ tira i false D := by
        apply List.mem_filter.mpr
        refine ⟨hq, ?_⟩
        show (!(q.1 == i && q.2 == false)) = true
        rw [eq_false_of_ne_true h2]
        rfl
      have hr : q ∈ resolvente i C D :=
        List.mem_dedup.mpr (List.mem_append_right _ hm)
      exact List.any_eq_true.mpr ⟨q, hr, hqw⟩
  · have hm : p ∈ tira i true C := by
      apply List.mem_filter.mpr
      refine ⟨hp, ?_⟩
      show (!(p.1 == i && p.2 == true)) = true
      rw [eq_false_of_ne_true h1]
      rfl
    have hr : p ∈ resolvente i C D :=
      List.mem_dedup.mpr (List.mem_append_left _ hm)
    exact List.any_eq_true.mpr ⟨p, hr, hpw⟩

theorem a_largura_do_resolvente (i : ℕ) (C D : Cl) :
    (resolvente i C D).length ≤ C.length + D.length := by
  have h1 : (tira i true C).length ≤ C.length := List.length_filter_le _ C
  have h2 : (tira i false D).length ≤ D.length := List.length_filter_le _ D
  have h3 : (resolvente i C D).length ≤ (tira i true C ++ tira i false D).length :=
    (List.dedup_sublist _).length_le
  rw [List.length_append] at h3
  omega

/-- Todos os resolventes, nas letras de `0` a `n − 1`: a seta só se faz entre uma cláusula
que traz a letra `i` afirmada e outra que a traz negada. -/
def resolventes (n : ℕ) (f : Fm) : Fm :=
  (List.range n).flatMap fun i =>
    (f.filter fun C => decide ((i, true) ∈ C)).flatMap fun C =>
      (f.filter fun D => decide ((i, false) ∈ D)).map fun D => resolvente i C D

/-- Uma sucessão do fecho truncado em largura `k`. -/
def passoK (k n : ℕ) (f : Fm) : Fm :=
  f ++ (resolventes n f).filter fun C => decide (C.length ≤ k)

theorem ver_sse (f : Fm) (w : List Bool) :
    verificaNaFita f w = true ↔ ∀ C ∈ f, cumpre w C = true :=
  ⟨fun h C hC => List.all_eq_true.mp h C hC, fun h => List.all_eq_true.mpr h⟩

theorem mem_resolventes (n : ℕ) (f : Fm) (E : Cl) (h : E ∈ resolventes n f) :
    ∃ i C D, C ∈ f ∧ D ∈ f ∧ E = resolvente i C D := by
  obtain ⟨i, _, hi⟩ := List.mem_flatMap.mp h
  obtain ⟨C, hC, hC2⟩ := List.mem_flatMap.mp hi
  obtain ⟨D, hD, hE⟩ := List.mem_map.mp hC2
  exact ⟨i, C, D, (List.mem_filter.mp hC).1, (List.mem_filter.mp hD).1, hE.symm⟩

/-- Uma sucessão não ganha nem perde leitura. -/
theorem o_passo_guarda_as_leituras (k n : ℕ) (f : Fm) (w : List Bool) :
    verificaNaFita (passoK k n f) w = true ↔ verificaNaFita f w = true := by
  rw [ver_sse, ver_sse]
  constructor
  · intro h C hC
    have hm : C ∈ passoK k n f := List.mem_append_left _ hC
    exact h C hm
  · intro h E hE
    have hE' : E ∈ f ++ (resolventes n f).filter fun C => decide (C.length ≤ k) := hE
    rcases List.mem_append.mp hE' with h1 | h1
    · exact h E h1
    · obtain ⟨i, C, D, hC, hD, e⟩ := mem_resolventes n f E (List.mem_filter.mp h1).1
      rw [e]
      exact o_resolvente_e_consequencia w i C D (h C hC) (h D hD)

/-- O fecho truncado em `t` sucessões. -/
def sucK (k n : ℕ) : ℕ → Fm → Fm
  | 0, f => f
  | t + 1, f => passoK k n (sucK k n t f)

/-- Depois de `t` sucessões o sentido é o mesmo. -/
theorem a_sucessao_guarda_o_sentido (k n : ℕ) :
    ∀ (t : ℕ) (f : Fm), satisfazivel (sucK k n t f) ↔ satisfazivel f
  | 0, _ => Iff.rfl
  | t + 1, f => by
      have h1 : satisfazivel (passoK k n (sucK k n t f)) ↔ satisfazivel (sucK k n t f) :=
        exists_congr (fun w => o_passo_guarda_as_leituras k n (sucK k n t f) w)
      exact h1.trans (a_sucessao_guarda_o_sentido k n t f)

/-- ★ O fecho truncado é correto: a cláusula vazia em alguma sucessão prova que a fórmula
não tem Nome. -/
theorem o_fecho_truncado_e_correto (k n t : ℕ) (f : Fm)
    (h : ([] : Cl) ∈ sucK k n t f) : ¬ satisfazivel f := by
  intro hs
  obtain ⟨w, hw⟩ := (a_sucessao_guarda_o_sentido k n t f).mpr hs
  have h1 : cumpre w [] = true := (ver_sse _ w).mp hw [] h
  simp [cumpre] at h1

end TGLExt.OFechoTruncado


/-!
# O fecho é completo onde o truncamento não corta (candidato, 14/12/2026)

Resposta em teorema à pergunta «o fecho truncado é completo onde?».

* `saturado n S`: `S` é sucessor de si mesmo, isto é, já contém a seta entre duas cláusulas
  suas em toda letra abaixo de `n`.
* `★ o_saturado_sem_vazia_tem_leitura`: um conjunto saturado que não contém a cláusula
  vazia tem uma leitura de `n` letras que cumpre todas as suas cláusulas sobre as `n`
  primeiras letras. A leitura é construída letra por letra (`um_passo`).
* `★ o_fecho_e_completo_onde_nao_corta`: se o truncamento em largura `k` não corta nenhuma
  seta ao longo da sucessão, e a fórmula não tem Nome, a cláusula vazia aparece em alguma
  sucessão.
* `★ a_resposta_esta_na_sucessao`: nessa condição, a cláusula vazia aparece na sucessão se e
  somente se a fórmula não tem Nome.

O que NÃO está aqui: que o truncamento em largura pequena não corte. A hipótese `hnc` é
exatamente a parede: ela vale quando `k` é grande o bastante para toda seta que aparece, e o
número de cláusulas de largura até `k` é `(2n + 1)^k` (`OFechoComoProjecao`). Não há aqui
cota do número de sucessões nem do custo de cada uma. `AFronteira` segue `[OPEN]`; sem
sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OFechoCompleto

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

theorem cumpre_de_letra (w : List Bool) (C : Cl) (p : ℕ × Bool) (hp : p ∈ C)
    (h : w[p.1]? = some p.2) : cumpre w C = true :=
  List.any_eq_true.mpr ⟨p, hp, beq_iff_eq.mpr h⟩

theorem letra_de_cumpre (w : List Bool) (C : Cl) (h : cumpre w C = true) :
    ∃ p, p ∈ C ∧ w[p.1]? = some p.2 := by
  obtain ⟨p, hp, hpw⟩ := List.any_eq_true.mp h
  exact ⟨p, hp, beq_iff_eq.mp hpw⟩

theorem ultima (w : List Bool) (b : Bool) (m : ℕ) (hm : w.length = m) :
    (w ++ [b])[m]? = some b := by
  rw [← hm]
  exact List.getElem?_concat_length

theorem antes (w : List Bool) (b : Bool) (i : ℕ) (hi : i < w.length) :
    (w ++ [b])[i]? = w[i]? :=
  List.getElem?_append_left hi

theorem mem_tira (i : ℕ) (b : Bool) (C : Cl) (p : ℕ × Bool) (h : p ∈ tira i b C) :
    p ∈ C ∧ ¬ (p.1 = i ∧ p.2 = b) := by
  have hm := List.mem_filter.mp h
  refine ⟨hm.1, ?_⟩
  intro hh
  have h2 : (!(p.1 == i && p.2 == b)) = true := hm.2
  rw [hh.1, hh.2] at h2
  simp at h2

/-- `S` é sucessor de si mesmo nas letras abaixo de `n`. -/
def saturado (n : ℕ) (S : Set Cl) : Prop :=
  ∀ i, i < n → ∀ C, C ∈ S → ∀ D, D ∈ S → (i, true) ∈ C → (i, false) ∈ D →
    resolvente i C D ∈ S

/-- A leitura ganha uma letra. -/
theorem um_passo (n : ℕ) (S : Set Cl) (hsat : saturado n S) (m : ℕ) (hm : m < n)
    (w : List Bool) (hw : w.length = m)
    (ih : ∀ C, C ∈ S → (∀ p ∈ C, p.1 < m) → cumpre w C = true) :
    ∃ b : Bool, ∀ C, C ∈ S → (∀ p ∈ C, p.1 < m + 1) → cumpre (w ++ [b]) C = true := by
  by_contra hno
  have hT : ¬ ∀ C, C ∈ S → (∀ p ∈ C, p.1 < m + 1) → cumpre (w ++ [true]) C = true :=
    fun h => hno ⟨true, h⟩
  have hF : ¬ ∀ C, C ∈ S → (∀ p ∈ C, p.1 < m + 1) → cumpre (w ++ [false]) C = true :=
    fun h => hno ⟨false, h⟩
  have exT : ∃ C, C ∈ S ∧ (∀ p ∈ C, p.1 < m + 1) ∧ ¬ cumpre (w ++ [true]) C = true := by
    by_contra hx
    apply hT
    intro C hC hl
    by_contra hc
    exact hx ⟨C, hC, hl, hc⟩
  have exF : ∃ D, D ∈ S ∧ (∀ p ∈ D, p.1 < m + 1) ∧ ¬ cumpre (w ++ [false]) D = true := by
    by_contra hx
    apply hF
    intro D hD hl
    by_contra hc
    exact hx ⟨D, hD, hl, hc⟩
  obtain ⟨C, hCS, hClim, hCf⟩ := exT
  obtain ⟨D, hDS, hDlim, hDf⟩ := exF
  have hCm : (m, false) ∈ C := by
    by_contra hnot
    have hl : ∀ p ∈ C, p.1 < m := by
      intro p hp
      have h1 := hClim p hp
      by_contra hge
      have hpm : p.1 = m := by omega
      cases h2 : p.2 with
      | false =>
          apply hnot
          have e : p = (m, false) := Prod.ext hpm h2
          rw [← e]
          exact hp
      | true =>
          apply hCf
          apply cumpre_de_letra (w ++ [true]) C p hp
          rw [hpm, h2]
          exact ultima w true m hw
    obtain ⟨p, hp, hpw⟩ := letra_de_cumpre w C (ih C hCS hl)
    have hpl := hl p hp
    have hpi : p.1 < w.length := by omega
    apply hCf
    apply cumpre_de_letra (w ++ [true]) C p hp
    rw [antes w true p.1 hpi]
    exact hpw
  have hDm : (m, true) ∈ D := by
    by_contra hnot
    have hl : ∀ p ∈ D, p.1 < m := by
      intro p hp
      have h1 := hDlim p hp
      by_contra hge
      have hpm : p.1 = m := by omega
      cases h2 : p.2 with
      | true =>
          apply hnot
          have e : p = (m, true) := Prod.ext hpm h2
          rw [← e]
          exact hp
      | false =>
          apply hDf
          apply cumpre_de_letra (w ++ [false]) D p hp
          rw [hpm, h2]
          exact ultima w false m hw
    obtain ⟨p, hp, hpw⟩ := letra_de_cumpre w D (ih D hDS hl)
    have hpl := hl p hp
    have hpi : p.1 < w.length := by omega
    apply hDf
    apply cumpre_de_letra (w ++ [false]) D p hp
    rw [antes w false p.1 hpi]
    exact hpw
  have hE : resolvente m D C ∈ S := hsat m hm D hDS C hCS hDm hCm
  have hElim : ∀ p ∈ resolvente m D C, p.1 < m := by
    intro p hp
    rcases List.mem_append.mp (List.mem_dedup.mp hp) with h1 | h1
    · obtain ⟨hpD, hne⟩ := mem_tira m true D p h1
      have hlt := hDlim p hpD
      by_contra hge
      have hpm : p.1 = m := by omega
      have hp2 : p.2 = false := by
        cases h2 : p.2 with
        | false => rfl
        | true => exact absurd ⟨hpm, h2⟩ hne
      apply hDf
      apply cumpre_de_letra (w ++ [false]) D p hpD
      rw [hpm, hp2]
      exact ultima w false m hw
    · obtain ⟨hpC, hne⟩ := mem_tira m false C p h1
      have hlt := hClim p hpC
      by_contra hge
      have hpm : p.1 = m := by omega
      have hp2 : p.2 = true := by
        cases h2 : p.2 with
        | true => rfl
        | false => exact absurd ⟨hpm, h2⟩ hne
      apply hCf
      apply cumpre_de_letra (w ++ [true]) C p hpC
      rw [hpm, hp2]
      exact ultima w true m hw
  obtain ⟨p, hp, hpw⟩ := letra_de_cumpre w _ (ih _ hE hElim)
  have hpl := hElim p hp
  have hpi : p.1 < w.length := by omega
  rcases List.mem_append.mp (List.mem_dedup.mp hp) with h1 | h1
  · apply hDf
    apply cumpre_de_letra (w ++ [false]) D p (mem_tira m true D p h1).1
    rw [antes w false p.1 hpi]
    exact hpw
  · apply hCf
    apply cumpre_de_letra (w ++ [true]) C p (mem_tira m false C p h1).1
    rw [antes w true p.1 hpi]
    exact hpw

theorem ate_m (n : ℕ) (S : Set Cl) (hsat : saturado n S) (hv : ([] : Cl) ∉ S) :
    ∀ m : ℕ, m ≤ n → ∃ w : List Bool, w.length = m ∧
      ∀ C, C ∈ S → (∀ p ∈ C, p.1 < m) → cumpre w C = true
  | 0, _ => by
      refine ⟨[], rfl, ?_⟩
      intro C hC hl
      cases C with
      | nil => exact absurd hC hv
      | cons p t => exact absurd (hl p List.mem_cons_self) (Nat.not_lt_zero _)
  | m + 1, hm => by
      obtain ⟨w, hw, ih⟩ := ate_m n S hsat hv m (by omega)
      obtain ⟨b, hb⟩ := um_passo n S hsat m (by omega) w hw ih
      refine ⟨w ++ [b], ?_, hb⟩
      rw [List.length_append, hw]
      rfl

/-- ★ O saturado sem a cláusula vazia tem leitura. -/
theorem o_saturado_sem_vazia_tem_leitura (n : ℕ) (S : Set Cl) (hsat : saturado n S)
    (hv : ([] : Cl) ∉ S) :
    ∃ w : List Bool, w.length = n ∧ ∀ C, C ∈ S → (∀ p ∈ C, p.1 < n) → cumpre w C = true :=
  ate_m n S hsat hv n (Nat.le_refl n)

theorem sucK_cresce (k n : ℕ) (f : Fm) (C : Cl) :
    ∀ (t d : ℕ), C ∈ sucK k n t f → C ∈ sucK k n (t + d) f
  | _, 0, h => h
  | t, d + 1, h => by
      have ih := sucK_cresce k n f C t d h
      show C ∈ passoK k n (sucK k n (t + d) f)
      exact List.mem_append_left _ ih

theorem mem_resolventes_intro (n : ℕ) (g : Fm) (i : ℕ) (hi : i < n) (C D : Cl)
    (hC : C ∈ g) (hD : D ∈ g) (hCi : (i, true) ∈ C) (hDi : (i, false) ∈ D) :
    resolvente i C D ∈ resolventes n g :=
  List.mem_flatMap.mpr ⟨i, List.mem_range.mpr hi,
    List.mem_flatMap.mpr ⟨C, List.mem_filter.mpr ⟨hC, decide_eq_true hCi⟩,
      List.mem_map.mpr ⟨D, List.mem_filter.mpr ⟨hD, decide_eq_true hDi⟩, rfl⟩⟩⟩

/-- ★ O fecho é completo onde o truncamento não corta. -/
theorem o_fecho_e_completo_onde_nao_corta (k n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (hnc : ∀ t : ℕ, ∀ E ∈ resolventes n (sucK k n t f), E.length ≤ k)
    (hns : ¬ satisfazivel f) : ∃ t : ℕ, ([] : Cl) ∈ sucK k n t f := by
  by_contra hno
  have hsat : saturado n {C : Cl | ∃ t : ℕ, C ∈ sucK k n t f} := by
    intro i hi C hC D hD hCi hDi
    obtain ⟨t1, h1⟩ := hC
    obtain ⟨t2, h2⟩ := hD
    have c1 := sucK_cresce k n f C t1 t2 h1
    have c2 := sucK_cresce k n f D t2 t1 h2
    rw [Nat.add_comm t2 t1] at c2
    have hr := mem_resolventes_intro n (sucK k n (t1 + t2) f) i hi C D c1 c2 hCi hDi
    refine ⟨t1 + t2 + 1, ?_⟩
    show resolvente i C D ∈ passoK k n (sucK k n (t1 + t2) f)
    exact List.mem_append_right _
      (List.mem_filter.mpr ⟨hr, decide_eq_true (hnc (t1 + t2) _ hr)⟩)
  have hv : ([] : Cl) ∉ {C : Cl | ∃ t : ℕ, C ∈ sucK k n t f} := fun h => hno h
  obtain ⟨w, _, hw⟩ := o_saturado_sem_vazia_tem_leitura n _ hsat hv
  exact hns ⟨w, (ver_sse f w).mpr (fun C hC => hw C ⟨0, hC⟩ (hlim C hC))⟩

/-- ★ Onde o truncamento não corta, a resposta está na sucessão. -/
theorem a_resposta_esta_na_sucessao (k n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (hnc : ∀ t : ℕ, ∀ E ∈ resolventes n (sucK k n t f), E.length ≤ k) :
    (∃ t : ℕ, ([] : Cl) ∈ sucK k n t f) ↔ ¬ satisfazivel f :=
  ⟨fun ⟨t, h⟩ => o_fecho_truncado_e_correto k n t f h,
    o_fecho_e_completo_onde_nao_corta k n f hlim hnc⟩

end TGLExt.OFechoCompleto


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
    ∃ i, i < n ∧ ∃ C, C ∈ g ∧ (i, true) ∈ C ∧ ∃ D, D ∈ g ∧ (i, false) ∈ D ∧
      E = resolvente i C D := by
  obtain ⟨i, hi, h1⟩ := List.mem_flatMap.mp h
  obtain ⟨C, hC, h2⟩ := List.mem_flatMap.mp h1
  obtain ⟨D, hD, hE⟩ := List.mem_map.mp h2
  have hC' := List.mem_filter.mp hC
  have hD' := List.mem_filter.mp hD
  exact ⟨i, List.mem_range.mp hi, C, hC'.1, of_decide_eq_true hC'.2, D, hD'.1,
    of_decide_eq_true hD'.2, hE.symm⟩

theorem passoK_sub (k n : ℕ) (g g' : Fm) (h : ∀ C, C ∈ g → C ∈ g') (E : Cl)
    (hE : E ∈ passoK k n g) : E ∈ passoK k n g' := by
  have hE' : E ∈ g ++ (resolventes n g).filter (fun C => decide (C.length ≤ k)) := hE
  show E ∈ g' ++ (resolventes n g').filter (fun C => decide (C.length ≤ k))
  rcases List.mem_append.mp hE' with h1 | h1
  · exact List.mem_append_left _ (h E h1)
  · have hf := List.mem_filter.mp h1
    obtain ⟨i, hi, C, hC, hCi, D, hD, hDi, e⟩ := mem_res_n n g E hf.1
    subst e
    have hr := mem_resolventes_intro n g' i hi C D (h C hC) (h D hD) hCi hDi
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


/-!
# O triângulo aberto em prazo contado (candidato, 15/12/2026)

A hipótese «o truncamento não corta» de `OPrazoDoFecho` é provada aqui para as cláusulas de
dois lados: a seta entre duas cláusulas de largura até 2 tem largura até 2.

* `tira_curta`: tirar da cláusula uma letra que ela traz encurta a cláusula.
* `a_seta_de_dois_lados_tem_dois_lados`: o resolvente de duas cláusulas de largura até 2,
  numa letra que uma afirma e a outra nega, tem largura até 2.
* `no_triangulo_aberto_o_truncamento_nao_corta`.
* `★ o_triangulo_aberto_em_prazo_contado`: para toda fórmula de cláusulas de largura até 2
  sobre `n` postos, a cláusula vazia está na sucessão de número `|f| + (2n + 1)² + 1` do
  fecho de largura 2 se e somente se a fórmula não tem Nome. Sem outra hipótese.

O que NÃO está aqui: o triângulo fechado. Com três lados a seta pode ter quatro
(`OTrianguloAberto.o_quadrilatero_acontece`), e a hipótese deixa de valer. O prazo conta
sucessões, não passos de fita. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ODoisLadosEmPrazo

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OFechoInteiro TGLExt.OPrazoDoFecho

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

theorem tira_cons_le (i : ℕ) (b : Bool) (p : ℕ × Bool) (C : Cl) :
    (tira i b (p :: C)).length ≤ (tira i b C).length + 1 := by
  unfold tira
  rw [List.filter_cons]
  split
  · simp
  · omega

theorem tira_cons_self (i : ℕ) (b : Bool) (C : Cl) :
    tira i b ((i, b) :: C) = tira i b C := by
  simp [tira, List.filter_cons]

theorem tira_le (i : ℕ) (b : Bool) (C : Cl) : (tira i b C).length ≤ C.length :=
  List.length_filter_le _ C

theorem tira_curta (i : ℕ) (b : Bool) :
    ∀ C : Cl, (i, b) ∈ C → (tira i b C).length + 1 ≤ C.length
  | [], h => by simp at h
  | p :: C, h => by
      by_cases hp : p = (i, b)
      · have e := tira_le i b C
        rw [hp, tira_cons_self, List.length_cons]
        omega
      · have hin : (i, b) ∈ C := by
          rcases List.mem_cons.mp h with h1 | h1
          · exact absurd h1.symm hp
          · exact h1
        have ih := tira_curta i b C hin
        have h2 := tira_cons_le i b p C
        rw [List.length_cons]
        omega

theorem a_seta_de_dois_lados_tem_dois_lados (i : ℕ) (C D : Cl) (hC : C.length ≤ 2)
    (hD : D.length ≤ 2) (hCi : (i, true) ∈ C) (hDi : (i, false) ∈ D) :
    (resolvente i C D).length ≤ 2 := by
  have h1 := tira_curta i true C hCi
  have h2 := tira_curta i false D hDi
  have h3 : (resolvente i C D).length ≤ (tira i true C ++ tira i false D).length :=
    (List.dedup_sublist _).length_le
  rw [List.length_append] at h3
  omega

theorem dois_lados_na_sucessao (n : ℕ) (f : Fm) (hw : ∀ C ∈ f, C.length ≤ 2) :
    ∀ t : ℕ, ∀ C ∈ sucK 2 n t f, C.length ≤ 2
  | 0 => hw
  | t + 1 => by
      intro C hC
      have hC' : C ∈ sucK 2 n t f ++
          (resolventes n (sucK 2 n t f)).filter (fun C => decide (C.length ≤ 2)) := hC
      rcases List.mem_append.mp hC' with h1 | h1
      · exact dois_lados_na_sucessao n f hw t C h1
      · exact of_decide_eq_true (List.mem_filter.mp h1).2

theorem no_triangulo_aberto_o_truncamento_nao_corta (n : ℕ) (f : Fm)
    (hw : ∀ C ∈ f, C.length ≤ 2) :
    ∀ t : ℕ, ∀ E ∈ resolventes n (sucK 2 n t f), E.length ≤ 2 := by
  intro t E hE
  obtain ⟨i, _, C, hC, hCi, D, hD, hDi, e⟩ := mem_res_n n (sucK 2 n t f) E hE
  have hl := dois_lados_na_sucessao n f hw t
  rw [e]
  exact a_seta_de_dois_lados_tem_dois_lados i C D (hl C hC) (hl D hD) hCi hDi

/-- ★ O triângulo aberto em prazo contado. -/
theorem o_triangulo_aberto_em_prazo_contado (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hw : ∀ C ∈ f, C.length ≤ 2) :
    ([] : Cl) ∈ sucK 2 n (f.length + (2 * n + 1) ^ 2 + 1) f ↔ ¬ satisfazivel f :=
  a_resposta_em_prazo_contado 2 n f hlim
    (no_triangulo_aberto_o_truncamento_nao_corta n f hw)

end TGLExt.ODoisLadosEmPrazo

#print axioms TGLExt.OFechoComoProjecao.o_fecho_e_extensivo
#print axioms TGLExt.OFechoComoProjecao.o_fecho_e_monotono
#print axioms TGLExt.OFechoComoProjecao.o_fecho_guarda_os_modelos
#print axioms TGLExt.OFechoComoProjecao.o_fecho_e_projecao
#print axioms TGLExt.OFechoComoProjecao.modelo_inscrita
#print axioms TGLExt.OFechoComoProjecao.a_resposta_esta_no_ponto_fixo
#print axioms TGLExt.OFechoComoProjecao.o_fecho_do_zero_absoluto_e_tudo
#print axioms TGLExt.OFechoComoProjecao.ponto_fixo_fica
#print axioms TGLExt.OFechoComoProjecao.para_ou_cresce
#print axioms TGLExt.OFechoComoProjecao.a_sucessao_para
#print axioms TGLExt.OFechoComoProjecao.a_sucessao_sa_guarda_os_modelos
#print axioms TGLExt.OFechoComoProjecao.a_resposta_lida_na_sucessao
#print axioms TGLExt.OFechoComoProjecao.as_clausulas_de_largura_k_sao_poucas
#print axioms TGLExt.OFechoComoProjecao.a_sucessao_de_largura_k_para
#print axioms TGLExt.OFechoTruncado.o_resolvente_e_consequencia
#print axioms TGLExt.OFechoTruncado.a_largura_do_resolvente
#print axioms TGLExt.OFechoTruncado.ver_sse
#print axioms TGLExt.OFechoTruncado.mem_resolventes
#print axioms TGLExt.OFechoTruncado.o_passo_guarda_as_leituras
#print axioms TGLExt.OFechoTruncado.a_sucessao_guarda_o_sentido
#print axioms TGLExt.OFechoTruncado.o_fecho_truncado_e_correto
#print axioms TGLExt.OFechoCompleto.cumpre_de_letra
#print axioms TGLExt.OFechoCompleto.letra_de_cumpre
#print axioms TGLExt.OFechoCompleto.ultima
#print axioms TGLExt.OFechoCompleto.antes
#print axioms TGLExt.OFechoCompleto.mem_tira
#print axioms TGLExt.OFechoCompleto.um_passo
#print axioms TGLExt.OFechoCompleto.ate_m
#print axioms TGLExt.OFechoCompleto.o_saturado_sem_vazia_tem_leitura
#print axioms TGLExt.OFechoCompleto.sucK_cresce
#print axioms TGLExt.OFechoCompleto.mem_resolventes_intro
#print axioms TGLExt.OFechoCompleto.o_fecho_e_completo_onde_nao_corta
#print axioms TGLExt.OFechoCompleto.a_resposta_esta_na_sucessao
#print axioms TGLExt.OFechoInteiro.lits_length
#print axioms TGLExt.OFechoInteiro.mem_lits
#print axioms TGLExt.OFechoInteiro.a_clausula_sem_repeticao_e_curta
#print axioms TGLExt.OFechoInteiro.lim_sucK
#print axioms TGLExt.OFechoInteiro.a_largura_dois_n_nao_corta
#print axioms TGLExt.OFechoInteiro.a_resposta_esta_na_sucessao_inteira
#print axioms TGLExt.OPrazoDoFecho.mem_listas
#print axioms TGLExt.OPrazoDoFecho.flat_len
#print axioms TGLExt.OPrazoDoFecho.listas_length
#print axioms TGLExt.OPrazoDoFecho.mem_res_n
#print axioms TGLExt.OPrazoDoFecho.passoK_sub
#print axioms TGLExt.OPrazoDoFecho.est_passa
#print axioms TGLExt.OPrazoDoFecho.est_fica
#print axioms TGLExt.OPrazoDoFecho.parado_fica
#print axioms TGLExt.OPrazoDoFecho.no_universo
#print axioms TGLExt.OPrazoDoFecho.o_tamanho_do_fecho
#print axioms TGLExt.OPrazoDoFecho.para_ou_cresce
#print axioms TGLExt.OPrazoDoFecho.a_sucessao_do_fecho_para
#print axioms TGLExt.OPrazoDoFecho.a_resposta_em_prazo_contado
#print axioms TGLExt.ODoisLadosEmPrazo.tira_cons_le
#print axioms TGLExt.ODoisLadosEmPrazo.tira_cons_self
#print axioms TGLExt.ODoisLadosEmPrazo.tira_le
#print axioms TGLExt.ODoisLadosEmPrazo.tira_curta
#print axioms TGLExt.ODoisLadosEmPrazo.a_seta_de_dois_lados_tem_dois_lados
#print axioms TGLExt.ODoisLadosEmPrazo.dois_lados_na_sucessao
#print axioms TGLExt.ODoisLadosEmPrazo.no_triangulo_aberto_o_truncamento_nao_corta
#print axioms TGLExt.ODoisLadosEmPrazo.o_triangulo_aberto_em_prazo_contado


/-! A support bound is not a bound on the length of the list.
    Here the two input clauses are distinct, binary and non-tautological. -/
set_option autoImplicit false
set_option maxHeartbeats 2500000
set_option maxRecDepth 4096
namespace Deadline418

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoTruncado TGLExt.OPrazoDoFecho TGLExt.ODoisLadosEmPrazo
abbrev Row := List (ℕ × Bool)
abbrev Formula := List Row

def pair : Formula := [[(1,true),(0,false)],[(1,false),(0,true)]]
def seed : Row := [(0,false),(0,true)]

theorem self_row : resolvente 0 seed seed = seed := by decide

def copies : Formula → ℕ
  | [] => 0
  | c::f => if c = seed then copies f + 1 else copies f

theorem copies_le (f : Formula) : copies f ≤ f.length := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    rw [copies,List.length_cons]
    split <;> omega

theorem copies_add (a b : Formula) : copies (a++b) = copies a + copies b := by
  induction a with
  | nil => simp [copies]
  | cons c a ih =>
    rw [List.cons_append,copies,copies,ih]
    split <;> omega

theorem copies_keep (p : Row → Bool) (hp : p seed = true) (a : Formula) :
    copies (a.filter p) = copies a := by
  induction a with
  | nil => rfl
  | cons c a ih =>
    by_cases e : c = seed
    · subst c; simp [copies,hp,ih]
    · cases he : p c <;> simp [copies,he,e,ih]

theorem inner (b : Formula) : copies b ≤ copies (b.map (resolvente 0 seed)) := by
  induction b with
  | nil => exact Nat.le_refl _
  | cons c b ih =>
    by_cases e : c = seed
    · subst c
      simp only [List.map_cons,self_row,copies,if_true]
      omega
    · rw [List.map_cons,copies,copies,if_neg e]
      split <;> omega

theorem outer (a b : Formula) :
    copies a * copies b ≤ copies (a.flatMap (fun c => b.map (resolvente 0 c))) := by
  induction a with
  | nil => simp [copies]
  | cons c a ih =>
    rw [List.flatMap_cons,copies_add,copies]
    by_cases e : c = seed
    · subst c
      rw [if_pos rfl,Nat.add_mul,one_mul,add_comm]
      exact Nat.add_le_add (inner b) ih
    · rw [if_neg e]
      exact ih.trans (Nat.le_add_left _ _)

theorem axis (f : Formula) :
    copies f * copies f ≤ copies (resolventes 2 f) := by
  let a := f.filter fun c => decide ((0,true) ∈ c)
  let b := f.filter fun c => decide ((0,false) ∈ c)
  have h := outer a b
  have ha : copies a = copies f := copies_keep (fun c => decide ((0,true) ∈ c)) (by decide) f
  have hb : copies b = copies f := copies_keep (fun c => decide ((0,false) ∈ c)) (by decide) f
  rw [ha,hb] at h
  unfold resolventes
  rw [show List.range 2 = [0,1] by rfl,List.flatMap_cons,copies_add]
  exact h.trans (Nat.le_add_right _ _)

theorem growth (f : Formula) :
    copies f + copies f * copies f ≤ copies (passoK 2 2 f) := by
  rw [passoK,copies_add,copies_keep (fun c => decide (c.length ≤ 2)) (by decide)]
  exact Nat.add_le_add (Nat.le_refl _) (axis f)

theorem positive_input : satisfazivel pair :=
  ⟨[false,false],by decide⟩

theorem raw_multiplicity (t : ℕ) :
    2^(2^t) ≤ copies (sucK 2 2 (t+2) pair) := by
  induction t with
  | zero => decide
  | succ t ih =>
    change 2^(2^(t+1)) ≤ copies (passoK 2 2 (sucK 2 2 (t+2) pair))
    rw [pow_succ,Nat.mul_two,pow_add]
    exact (Nat.mul_le_mul ih ih).trans ((Nat.le_add_left _ _).trans (growth _))

theorem raw_length (t : ℕ) :
    2^(2^t) ≤ (sucK 2 2 (t+2) pair).length :=
  (raw_multiplicity t).trans (copies_le _)

theorem two_indices : ∀ c ∈ pair, ∀ p ∈ c, p.1 < 2 := by
  simp [pair] <;> grind

theorem support_and_list (t : ℕ) :
    (sucK 2 2 (t+2) pair).toFinset.card ≤ 27 ∧
    2^(2^t) ≤ (sucK 2 2 (t+2) pair).length :=
  ⟨o_tamanho_do_fecho 2 2 pair two_indices _, raw_length t⟩

theorem at_deadline :
    (∃ j, j ≤ prazo 2 2 pair ∧ est 2 2 pair j) ∧
    2^(2^26) ≤ (sucK 2 2 (prazo 2 2 pair) pair).length :=
  ⟨a_sucessao_do_fecho_para 2 2 pair two_indices, raw_length 26⟩

/-- Deduplicate entire rows before issuing the next round. -/
def uniqueRun (k n : ℕ) (f : Formula) : ℕ → Formula
  | 0 => f.dedup
  | t+1 => (passoK k n (uniqueRun k n f t)).dedup

theorem same_rows (k n : ℕ) (f : Formula) (t : ℕ) (c : Row) :
    c ∈ uniqueRun k n f t ↔ c ∈ sucK k n t f := by
  induction t generalizing c with
  | zero => exact List.mem_dedup
  | succ t ih =>
    rw [uniqueRun,List.mem_dedup,sucK]
    exact ⟨passoK_sub _ _ _ _ (fun x => (ih x).mp) c,
      passoK_sub _ _ _ _ (fun x => (ih x).mpr) c⟩

theorem unique_bound (k n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) (t : ℕ) :
    (uniqueRun k n f t).length ≤ f.length + (2*n+1)^k := by
  have nd : (uniqueRun k n f t).Nodup := by
    cases t <;> rw [uniqueRun] <;> exact List.nodup_dedup _
  have e : (uniqueRun k n f t).toFinset = (sucK k n t f).toFinset := by
    ext c
    simp only [List.mem_toFinset,same_rows]
  rw [← List.toFinset_card_of_nodup nd,e]
  exact o_tamanho_do_fecho k n f lim t

theorem unique_binary (n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n)
    (hw : ∀ c ∈ f, c.length ≤ 2) :
    [] ∈ uniqueRun 2 n f (prazo 2 n f) ↔ ¬ satisfazivel f :=
  (same_rows _ _ _ _ _).trans (o_triangulo_aberto_em_prazo_contado n f lim hw)

theorem flat_bound {α β : Type} (a : List α) (g : α → List β) (m : ℕ)
    (h : ∀ x, (g x).length ≤ m) : (a.flatMap g).length ≤ a.length * m := by
  induction a with
  | nil => simp
  | cons x a ih =>
    rw [List.flatMap_cons,List.length_append,List.length_cons,Nat.add_mul,one_mul,add_comm]
    exact Nat.add_le_add ih (h x)

theorem pairs_bound (n : ℕ) (f : Formula) :
    (resolventes n f).length ≤ n * (f.length * f.length) := by
  unfold resolventes
  apply le_trans (flat_bound _ _ (f.length*f.length) ?_)
  · rw [List.length_range]
  · intro i
    apply le_trans (flat_bound _ _ f.length ?_)
    · exact Nat.mul_le_mul_right _ (List.length_filter_le _ _)
    · intro c
      rw [List.length_map]
      exact List.length_filter_le _ _

theorem one_round_bound (k n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) (t : ℕ) :
    let q := f.length + (2*n+1)^k
    (resolventes n (uniqueRun k n f t)).length ≤ n * (q*q) := by
  have h := unique_bound k n f lim t
  exact (pairs_bound n _).trans (Nat.mul_le_mul_left _ (Nat.mul_le_mul h h))

end Deadline418

#print axioms Deadline418.self_row
#print axioms Deadline418.copies_le
#print axioms Deadline418.copies_add
#print axioms Deadline418.copies_keep
#print axioms Deadline418.inner
#print axioms Deadline418.outer
#print axioms Deadline418.axis
#print axioms Deadline418.growth
#print axioms Deadline418.positive_input
#print axioms Deadline418.raw_multiplicity
#print axioms Deadline418.raw_length
#print axioms Deadline418.two_indices
#print axioms Deadline418.support_and_list
#print axioms Deadline418.at_deadline
#print axioms Deadline418.same_rows
#print axioms Deadline418.unique_bound
#print axioms Deadline418.unique_binary
#print axioms Deadline418.flat_bound
#print axioms Deadline418.pairs_bound
#print axioms Deadline418.one_round_bound
