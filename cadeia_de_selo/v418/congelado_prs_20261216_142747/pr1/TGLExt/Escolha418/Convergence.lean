import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Set.Basic
import TGLExt.AFronteiraNaLinguaClassica
import Mathlib.Data.List.Perm.Subperm
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Dedup
import Mathlib.Tactic.Linarith
import Mathlib.Data.List.Nodup
import Std
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic
import TGLExt.ALenteDeFresnel
import TGLExt.OPassoEOFim

-- Module ReadDeadline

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
  ⟨fun h C hC => h C (o_fecho_e_extensivo S hC), fun h _ hC => hC w h⟩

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
que traz a letra `i` afirmada e outra que a traz negada, e só quando `i` é o último posto
das duas (a sucessão segue a ordem dos postos). -/
def resolventes (n : ℕ) (f : Fm) : Fm :=
  (List.range n).flatMap fun i =>
    (f.filter fun C => decide ((i, true) ∈ C ∧ ∀ p ∈ C, p.1 ≤ i)).flatMap fun C =>
      (f.filter fun D => decide ((i, false) ∈ D ∧ ∀ p ∈ D, p.1 ≤ i)).map fun D =>
        resolvente i C D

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
    (∀ p ∈ C, p.1 ≤ i) → (∀ p ∈ D, p.1 ≤ i) → resolvente i C D ∈ S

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
    (fun p hp => Nat.le_of_lt_succ (hDlim p hp)) (fun p hp => Nat.le_of_lt_succ (hClim p hp))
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
    (hC : C ∈ g) (hD : D ∈ g) (hCi : (i, true) ∈ C) (hDi : (i, false) ∈ D)
    (hCl : ∀ p ∈ C, p.1 ≤ i) (hDl : ∀ p ∈ D, p.1 ≤ i) :
    resolvente i C D ∈ resolventes n g :=
  List.mem_flatMap.mpr ⟨i, List.mem_range.mpr hi,
    List.mem_flatMap.mpr ⟨C, List.mem_filter.mpr ⟨hC, decide_eq_true ⟨hCi, hCl⟩⟩,
      List.mem_map.mpr ⟨D, List.mem_filter.mpr ⟨hD, decide_eq_true ⟨hDi, hDl⟩⟩, rfl⟩⟩⟩

/-- ★ O fecho é completo onde o truncamento não corta. -/
theorem o_fecho_e_completo_onde_nao_corta (k n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (hnc : ∀ t : ℕ, ∀ E ∈ resolventes n (sucK k n t f), E.length ≤ k)
    (hns : ¬ satisfazivel f) : ∃ t : ℕ, ([] : Cl) ∈ sucK k n t f := by
  by_contra hno
  have hsat : saturado n {C : Cl | ∃ t : ℕ, C ∈ sucK k n t f} := by
    intro i hi C hC D hD hCi hDi hCl hDl
    obtain ⟨t1, h1⟩ := hC
    obtain ⟨t2, h2⟩ := hD
    have c1 := sucK_cresce k n f C t1 t2 h1
    have c2 := sucK_cresce k n f D t2 t1 h2
    rw [Nat.add_comm t2 t1] at c2
    have hr := mem_resolventes_intro n (sucK k n (t1 + t2) f) i hi C D c1 c2 hCi hDi
      hCl hDl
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
  simp [tira]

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
  obtain ⟨i, _, C, hC, hCi, _, D, hD, hDi, _, e⟩ := mem_res_n n (sucK 2 n t f) E hE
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


/-!
# O terceiro lado não fecha na largura três (candidato, 15/12/2026)

A parede em forma de teorema. O tetraedro de carga ímpar (seis letras, dezesseis cláusulas
de três lados; exemplo da oficina local `FechoPR1_v418_14dez`, módulo `Tetra`, de onde vêm
`vertex`, `tetra`, `checkBit` e a prova de `tetra_unsat`) não tem Nome, e a sucessão de
largura três, com a seta do `OFechoTruncado` no estado atual (só entre cláusula que afirma e
cláusula que nega a letra, no último posto das duas), nunca inscreve a cláusula vazia.

* `tetra_sem_nome`: `¬ satisfazivel (tetra true)`.
* `cerca`: 55 cláusulas. `a_cerca_guarda_a_entrada`, `a_cerca_e_fechada` (toda seta de largura
  ≤ 3 entre cláusulas da cerca está na cerca), `a_vazia_nao_esta_na_cerca`: por decisão no
  núcleo, sem `native_decide`.
* `a_sucessao_fica_na_cerca`: toda sucessão de largura três do tetraedro fica na cerca.
* `★ o_terceiro_lado_nao_fecha_na_largura_tres`: não há Nome e, para todo `t`,
  `[] ∉ sucK 3 6 t (tetra true)`.
* `na_largura_tres_a_reciproca_falha`: a recíproca de `o_fecho_truncado_e_correto` é falsa
  para `k = 3`.

O que NÃO está aqui: cota inferior para larguras maiores ou para outra regra (a regra de
paridade lê este mesmo exemplo numa rodada); nada sobre toda máquina. `AFronteira` segue
`[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

namespace TGLExt.OTerceiroLadoNaoFecha

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPrazoDoFecho

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- Um vértice: proíbe as quatro palavras de paridade errada. -/
def vertex (p : Bool) (i j k : ℕ) : Fm :=
  [[(i, true), (j, true), (k, p)], [(i, true), (j, false), (k, !p)],
   [(i, false), (j, true), (k, !p)], [(i, false), (j, false), (k, p)]]

/-- O tetraedro: seis arestas (letras), quatro vértices (equações de paridade). -/
def tetra (p : Bool) : Fm :=
  vertex p 0 1 2 ++ vertex false 0 3 4 ++ vertex false 1 3 5 ++ vertex false 2 4 5

def checkBit (s : Bool) (x y z : Option Bool) : Bool :=
  let row := fun (a b c : Bool) =>
    ((x == some a) || ((y == some b) || ((z == some c) || false)))
  row true true s && (row true false (!s) && (row false true (!s) &&
    (row false false s && true)))

theorem vertex_read (w : List Bool) (s : Bool) (i j k : ℕ) :
    verificaNaFita (vertex s i j k) w = checkBit s w[i]? w[j]? w[k]? := by
  rfl

theorem parity_bit : ∀ (s : Bool) (x y z : Option Bool), checkBit s x y z = true →
    ((x.getD false ^^ y.getD false) ^^ z.getD false) = s := by decide

theorem incompatible : ∀ a b c d e f : Bool,
    ((a ^^ b) ^^ c) = true → ((a ^^ d) ^^ e) = false →
    ((b ^^ d) ^^ f) = false → ((c ^^ e) ^^ f) = false → False := by decide

/-- O tetraedro de carga ímpar não tem Nome. -/
theorem tetra_sem_nome : ¬ satisfazivel (tetra true) := by
  rintro ⟨w, hw⟩
  unfold tetra verificaNaFita at hw
  simp only [List.all_append, Bool.and_eq_true] at hw
  obtain ⟨⟨⟨ha, hb⟩, hc⟩, hd⟩ := hw
  have rule (p : Bool) (i j k : ℕ) (h : verificaNaFita (vertex p i j k) w = true) :
      ((w[i]?.getD false ^^ w[j]?.getD false) ^^ w[k]?.getD false) = p :=
    parity_bit _ _ _ _ ((vertex_read _ _ _ _ _).symm.trans h)
  exact incompatible _ _ _ _ _ _ (rule true 0 1 2 ha) (rule false 0 3 4 hb)
    (rule false 1 3 5 hc) (rule false 2 4 5 hd)

/-- A cerca: a entrada e as 39 setas de largura ≤ 3 que a sucessão chega a inscrever. -/
def cerca : Fm :=
  tetra true ++
  [[(1, true), (0, true), (1, false)],
   [(0, true), (0, false), (1, true)],
   [(0, false), (0, true), (1, false)],
   [(1, false), (0, false), (1, true)],
   [(3, false), (0, true), (3, true)],
   [(0, true), (0, false), (3, false)],
   [(0, false), (0, true), (3, true)],
   [(3, true), (0, false), (3, false)],
   [(3, false), (1, true), (3, true)],
   [(1, true), (1, false), (3, false)],
   [(1, false), (1, true), (3, true)],
   [(3, true), (1, false), (3, false)],
   [(4, false), (2, true), (4, true)],
   [(2, true), (2, false), (4, false)],
   [(2, false), (2, true), (4, true)],
   [(4, true), (2, false), (4, false)],
   [(1, false), (1, true), (0, true)],
   [(1, false), (0, false), (0, true)],
   [(0, false), (1, true), (0, true)],
   [(0, false), (0, true)],
   [(3, false), (0, true), (0, false)],
   [(0, true), (0, false)],
   [(0, true), (3, true), (0, false)],
   [(3, false), (3, true), (0, false)],
   [(3, false), (1, true), (1, false)],
   [(1, true), (1, false)],
   [(1, true), (3, true), (1, false)],
   [(3, false), (3, true), (1, false)],
   [(4, false), (2, true), (2, false)],
   [(2, true), (2, false)],
   [(2, true), (4, true), (2, false)],
   [(4, false), (4, true), (2, false)],
   [(0, true), (1, false), (1, true)],
   [(1, false), (0, true), (1, true)],
   [(0, false), (0, true), (1, true)],
   [(1, false), (1, true)],
   [(2, false), (0, true), (1, false)],
   [(2, false), (0, false), (1, true)],
   [(2, false), (2, true)]]

theorem a_cerca_guarda_a_entrada : ∀ C ∈ tetra true, C ∈ cerca := by
  intro C hC
  exact List.mem_append_left _ hC

theorem a_cerca_e_fechada :
    ∀ E ∈ (resolventes 6 cerca).filter (fun C => decide (C.length ≤ 3)), E ∈ cerca := by
  decide +kernel

theorem a_vazia_nao_esta_na_cerca : ([] : Cl) ∉ cerca := by
  decide +kernel

/-- Toda sucessão de largura três do tetraedro fica na cerca. -/
theorem a_sucessao_fica_na_cerca : ∀ t : ℕ, ∀ E ∈ sucK 3 6 t (tetra true), E ∈ cerca
  | 0 => a_cerca_guarda_a_entrada
  | t + 1 => by
      intro E hE
      have ih := a_sucessao_fica_na_cerca t
      have hE' : E ∈ sucK 3 6 t (tetra true) ++
          (resolventes 6 (sucK 3 6 t (tetra true))).filter
            (fun C => decide (C.length ≤ 3)) := hE
      rcases List.mem_append.mp hE' with h1 | h1
      · exact ih E h1
      · have h2 := List.mem_filter.mp h1
        obtain ⟨i, hi, C, hC, hCi, hCl, D, hD, hDi, hDl, e⟩ :=
          mem_res_n 6 (sucK 3 6 t (tetra true)) E h2.1
        have hm : resolvente i C D ∈ resolventes 6 cerca :=
          mem_resolventes_intro 6 cerca i hi C D (ih C hC) (ih D hD) hCi hDi hCl hDl
        rw [← e] at hm
        exact a_cerca_e_fechada E (List.mem_filter.mpr ⟨hm, h2.2⟩)

/-- ★ O terceiro lado não fecha na largura três. -/
theorem o_terceiro_lado_nao_fecha_na_largura_tres :
    ¬ satisfazivel (tetra true) ∧ ∀ t : ℕ, ([] : Cl) ∉ sucK 3 6 t (tetra true) :=
  ⟨tetra_sem_nome, fun t h => a_vazia_nao_esta_na_cerca (a_sucessao_fica_na_cerca t [] h)⟩

/-- A recíproca de `o_fecho_truncado_e_correto` é falsa na largura três. -/
theorem na_largura_tres_a_reciproca_falha :
    ¬ ∀ (n : ℕ) (f : Fm), ¬ satisfazivel f → ∃ t : ℕ, ([] : Cl) ∈ sucK 3 n t f := by
  intro h
  obtain ⟨t, ht⟩ := h 6 (tetra true) tetra_sem_nome
  exact o_terceiro_lado_nao_fecha_na_largura_tres.2 t ht

end TGLExt.OTerceiroLadoNaoFecha


-- Module Local

/- A table is data, never a delayed call to a previous solver.
   An input clause is one forbidden row, including the empty clause. -/
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace Exist418
abbrev Word := Nat → Bool
abbrev Clause := List (Nat × Bool)
abbrev Formula := List Clause
abbrev Row := List Bool
structure Factor where
  scope : List Nat
  rows : List Row
  allow : Bool
  deriving Repr

abbrev DB := List Factor
def holds (c : Factor) (x : Word) : Bool := c.rows.contains (c.scope.map x) == c.allow
def reads (d : DB) (x : Word) := d.all (fun c => holds c x)
def encode (c : Clause) : Factor := ⟨c.map Prod.fst, [c.map (fun p => !p.2)], false⟩
def litOK (x : Word) (c : Clause) := c.any fun p => x p.1 == p.2

theorem mismatch (x : Word) (c : Clause) :
    (c.map Prod.fst).map x = c.map (fun p => !p.2) ↔ litOK x c = false := by
  induction c with
  | nil => simp [litOK]
  | cons p c ih =>
    have e : litOK x (p::c) = ((x p.1 == p.2) || litOK x c) := rfl
    rw [e, List.map_cons, List.map_cons, List.map_cons, List.cons.injEq, ih]
    cases h : x p.1 <;> cases hb : p.2 <;> simp

theorem encode_ok (x : Word) (c : Clause) : holds (encode c) x = litOK x c := by
  have a : [c.map (fun p => !p.2)].contains ((c.map Prod.fst).map x) = !(litOK x c) := by
    apply Bool.eq_iff_iff.mpr
    rw [List.contains_iff_mem, List.mem_singleton, mismatch]
    simp
  unfold holds encode
  dsimp only
  rw [a]
  cases litOK x c <;> rfl

def keys : List Nat → List Row
  | [] => [[]]
  | _::vs => let r := keys vs; r.map (false :: ·) ++ r.map (true :: ·)

theorem keys_count (s : List Nat) : (keys s).length = 2 ^ s.length := by
  induction s with
  | nil => rfl
  | cons i s ih => simp [keys, ih, Nat.pow_succ, Nat.mul_two]

theorem keys_complete (s : List Nat) (x : Word) : s.map x ∈ keys s := by
  induction s with
  | nil => simp [keys]
  | cons i s ih =>
    rw [List.map_cons]
    cases x i
    · exact List.mem_append_left _ (List.mem_map.mpr ⟨_, ih, rfl⟩)
    · exact List.mem_append_right _ (List.mem_map.mpr ⟨_, ih, rfl⟩)

def put (x : Word) (i : Nat) (b : Bool) : Word := fun j => if j = i then b else x j
def unpack : List Nat → Row → Word
  | i::s, b::r => put (unpack s r) i b
  | _, _ => fun _ => false

theorem recover (s : List Nat) (x : Word) (j : Nat) (hj : j ∈ s) :
    unpack s (s.map x) j = x j := by
  induction s with
  | nil => simp at hj
  | cons i s ih =>
    simp only [List.map_cons, unpack, put]
    split
    · subst j; rfl
    · exact ih ((List.mem_cons.mp hj).resolve_left (by assumption))

def uniq : List Nat → List Nat
  | [] => []
  | i::s => if s.contains i then uniq s else i :: uniq s

theorem mem_uniq (s : List Nat) (j : Nat) : j ∈ uniq s ↔ j ∈ s := by
  induction s with
  | nil => simp [uniq]
  | cons i s ih =>
    rw [uniq]
    split
    · rename_i h
      rw [ih, List.mem_cons]
      exact ⟨Or.inr, fun t => t.elim (fun e => e.symm ▸ List.contains_iff_mem.mp h) id⟩
    · simp [ih]

def support (d : DB) := d.flatMap Factor.scope
def bucket (i : Nat) (d : DB) := d.filter fun c => c.scope.contains i
def rest (i : Nat) (d : DB) := d.filter fun c => !(c.scope.contains i)
def boundary (i : Nat) (d : DB) := uniq ((support (bucket i d)).filter fun j => j != i)
def localTest (i : Nat) (d : DB) (x : Word) :=
  reads (bucket i d) (put x i false) || reads (bucket i d) (put x i true)
def collect (i : Nat) (d : DB) : Factor :=
  let s := boundary i d
  ⟨s, (keys s).filter (fun r => localTest i d (unpack s r)), true⟩
def step (i : Nat) (d : DB) := collect i d :: rest i d

theorem boundary_mem (i j : Nat) (d : DB) :
    j ∈ boundary i d ↔ j ∈ support (bucket i d) ∧ j ≠ i := by
  simp [boundary, mem_uniq]

theorem local_reads (d : DB) (x y : Word) (h : ∀ j ∈ support d, x j = y j) :
    reads d x = reads d y := by
  apply Bool.eq_iff_iff.mpr
  simp only [reads, List.all_eq_true]
  have e : ∀ c ∈ d, holds c x = holds c y := by
    intro c hc
    have eq : c.scope.map x = c.scope.map y :=
      List.map_congr_left (fun j hj => h j (List.mem_flatMap.mpr ⟨c,hc,hj⟩))
    rw [holds, holds, eq]
  exact ⟨fun a c hc => (e c hc) ▸ a c hc, fun a c hc => (e c hc).symm ▸ a c hc⟩

theorem restore_local (i : Nat) (d : DB) (x : Word) :
    localTest i d (unpack (boundary i d) ((boundary i d).map x)) = localTest i d x := by
  have e (b : Bool) : reads (bucket i d)
      (put (unpack (boundary i d) ((boundary i d).map x)) i b) =
      reads (bucket i d) (put x i b) := by
    apply local_reads
    intro j hj
    by_cases q : j = i
    · simp [put,q]
    · simp [put,q,recover _ _ _ ((boundary_mem i j d).mpr ⟨hj,q⟩)]
  rw [localTest, localTest, e, e]

theorem collect_ok (i : Nat) (d : DB) (x : Word) :
    holds (collect i d) x = localTest i d x := by
  apply Bool.eq_iff_iff.mpr
  simp only [holds, collect, beq_iff_eq, List.contains_iff_mem, List.mem_filter,
    keys_complete, true_and, restore_local]

end Exist418


-- Module Decide
set_option autoImplicit false
set_option maxHeartbeats 1200000
namespace Exist418

theorem separate (i : Nat) (d : DB) (x : Word) :
    reads d x = true ↔ reads (bucket i d) x = true ∧ reads (rest i d) x = true := by
  simp only [reads, List.all_eq_true, bucket, rest, List.mem_filter]
  constructor
  · intro h
    exact ⟨fun c hc => h c hc.1, fun c hc => h c hc.1⟩
  · rintro ⟨h,g⟩ c hc
    cases e : c.scope.contains i
    · exact g c ⟨hc,by rw [e]; rfl⟩
    · exact h c ⟨hc,e⟩

theorem untouched (i : Nat) (d : DB) (j : Nat) (h : j ∈ support (rest i d)) :
    j ∈ support d ∧ j ≠ i := by
  obtain ⟨c,hc,hj⟩ := List.mem_flatMap.mp h
  obtain ⟨hm,hn⟩ := List.mem_filter.mp hc
  exact ⟨List.mem_flatMap.mpr ⟨c,hm,hj⟩,fun e => by subst j; simp [hj] at hn⟩

theorem project (i : Nat) (d : DB) (x : Word) :
    reads (step i d) x = true ↔ ∃ b, reads d (put x i b) = true := by
  have e (b : Bool) : reads (rest i d) (put x i b) = reads (rest i d) x := by
    apply local_reads
    intro j hj
    simp [put,(untouched i d j hj).2]
  change (holds (collect i d) x && reads (rest i d) x) = true ↔ _
  rw [collect_ok, Bool.and_eq_true, localTest, Bool.or_eq_true]
  constructor
  · rintro ⟨hf|ht,hr⟩
    · exact ⟨false,(separate _ _ _).mpr ⟨hf,by rw [e]; exact hr⟩⟩
    · exact ⟨true,(separate _ _ _).mpr ⟨ht,by rw [e]; exact hr⟩⟩
  · rintro ⟨b,h⟩
    obtain ⟨hb,hr⟩ := (separate i _ _).mp h
    rw [e] at hr
    cases b
    · exact ⟨Or.inl hb,hr⟩
    · exact ⟨Or.inr hb,hr⟩

def hasName (d : DB) := ∃ x, reads d x = true

theorem exists_step (i : Nat) (d : DB) : hasName (step i d) ↔ hasName d := by
  constructor
  · rintro ⟨x,hx⟩
    obtain ⟨b,h⟩ := (project i d x).mp hx
    exact ⟨_,h⟩
  · rintro ⟨x,hx⟩
    have e : put x i (x i) = x := by
      funext j
      by_cases q : j = i <;> simp [put,q]
    exact ⟨x,(project i d x).mpr ⟨x i,by rw [e]; exact hx⟩⟩

theorem removed (i j : Nat) (d : DB) (h : j ∈ support (step i d)) :
    j ∈ support d ∧ j ≠ i := by
  change j ∈ (boundary i d ++ support (rest i d)) at h
  rcases List.mem_append.mp h with a|a
  · obtain ⟨h1,h2⟩ := (boundary_mem i j d).mp a
    obtain ⟨c,hc,hj⟩ := List.mem_flatMap.mp h1
    exact ⟨List.mem_flatMap.mpr ⟨c,(List.mem_filter.mp hc).1,hj⟩,h2⟩
  · exact untouched i d j a

def run : List Nat → DB → DB
  | [], d => d
  | i::s, d => run s (step i d)

theorem exists_run (s : List Nat) (d : DB) : hasName (run s d) ↔ hasName d := by
  induction s generalizing d with
  | nil => rfl
  | cons i s ih => rw [run, ih, exists_step]

theorem survivor (s : List Nat) (d : DB) (j : Nat) (h : j ∈ support (run s d)) :
    j ∈ support d ∧ j ∉ s := by
  induction s generalizing d with
  | nil => exact ⟨h,by simp⟩
  | cons i s ih =>
    obtain ⟨a,b⟩ := ih (step i d) h
    obtain ⟨g,k⟩ := removed i j d a
    exact ⟨g,by simp [k,b]⟩

def check (s : List Nat) (d : DB) := reads (run s d) (fun _ => false)

theorem check_iff (s : List Nat) (d : DB) (covers : ∀ j ∈ support d, j ∈ s) :
    check s d = true ↔ hasName d := by
  rw [← exists_run s d]
  constructor
  · exact fun h => ⟨_,h⟩
  · rintro ⟨x,h⟩
    have e : reads (run s d) x = check s d := by
      apply local_reads
      intro j hj
      obtain ⟨a,b⟩ := survivor s d j hj
      exact False.elim (b (covers j a))
    exact e ▸ h

def schedule (f : Formula) := uniq (support (f.map encode))
def answer (f : Formula) := check (schedule f) (f.map encode)

theorem answer_iff (f : Formula) :
    answer f = true ↔ ∃ x : Word, ∀ c ∈ f, litOK x c = true := by
  unfold answer schedule
  rw [check_iff _ _ (fun j hj => (mem_uniq _ _).mpr hj)]
  simp [hasName,reads,encode_ok]

end Exist418


-- Module Tape
set_option autoImplicit false
namespace Exist418

def finiteSAT (f : Formula) : Prop :=
  ∃ w : List Bool, (f.all fun c => c.any fun p => w[p.1]? == some p.2) = true

def slots (f : Formula) := (support (f.map encode)).length

def unary (f : Formula) :=
  (f.map fun c => 1 + (c.map fun p => p.1 + 1).sum).sum

theorem unary_cons (c : Clause) (f : Formula) :
    unary (c::f) = 1 + (c.map fun p => p.1 + 1).sum + unary f := by
  simp [unary]

theorem len_bound (c : Clause) :
    c.length ≤ (c.map fun p => p.1 + 1).sum := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons p c ih => simp only [List.length_cons, List.map_cons, List.sum_cons]; omega

theorem fit (f : Formula) : f.length + slots f ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have eq : slots (c::f) = c.length + slots f := by
      simp [slots, support, encode]
    rw [unary_cons, eq, List.length_cons]
    have h := len_bound c
    omega

theorem bound_index (f : Formula) (c : Clause) (hc : c ∈ f) (p : Nat × Bool) (hp : p ∈ c) :
    p.1 < unary f := by
  have h : p.1 < (c.map fun a => a.1 + 1).sum := by
    clear hc
    induction c with
    | nil => simp at hp
    | cons q c ih =>
      rw [List.map_cons, List.sum_cons]
      rcases List.mem_cons.mp hp with e|e
      · subst q; omega
      · have := ih e; omega
  induction f with
  | nil => simp at hc
  | cons a f ih =>
    rw [unary_cons]
    rcases List.mem_cons.mp hc with e|e
    · subst a; omega
    · have := ih e; omega

theorem finite_iff (f : Formula) : answer f = true ↔ finiteSAT f := by
  rw [answer_iff]
  simp only [finiteSAT,List.all_eq_true,List.any_eq_true,litOK,beq_iff_eq]
  constructor
  · rintro ⟨x,h⟩
    refine ⟨List.ofFn (fun j : Fin (unary f) => x j.val), ?_⟩
    intro c hc
    obtain ⟨p,hp,he⟩ := h c hc
    refine ⟨p,hp,?_⟩
    have hi := bound_index f c hc p hp
    rw [List.getElem?_eq_getElem (by simpa using hi)]
    simp [he]
  · rintro ⟨w,h⟩
    refine ⟨fun i => w[i]?.getD false, ?_⟩
    intro c hc
    obtain ⟨p,hp,he⟩ := h c hc
    exact ⟨p,hp,by simp [he]⟩

end Exist418


-- Module Guard

/- Greedily expose three still-active positions of a long clause.
   A guard hits every such triple, using literal occurrences, including repeats. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Basin418
open Exist418

def cut (h : List Nat) (c : Clause) := c.filter fun p => !(h.contains p.1)
def low (h : List Nat) (f : Formula) : Prop := ∀ c ∈ f, (cut h c).length ≤ 2
def dropVars (t : List Nat) (f : Formula) := f.map (cut t)
def pending (t h : List Nat) := h.filter fun i => !(t.contains i)

def first : Formula → Option (List Nat)
  | [] => none
  | (a::b::c::_):: _ => some [a.1,b.1,c.1]
  | _::f => first f

theorem nothing (f : Formula) (e : first f = none) : ∀ c ∈ f, c.length ≤ 2 := by
  induction f with
  | nil => simp
  | cons l f ih =>
    have a : l.length ≤ 2 ∧ first f = none := by
      match l with
      | [] => exact ⟨by decide,e⟩
      | [_] => exact ⟨by simp,e⟩
      | [_,_] => exact ⟨by simp,e⟩
      | _::_::_::_ => simp [first] at e
    intro c hc
    rcases List.mem_cons.mp hc with rfl|h
    · exact a.1
    · exact ih a.2 c h

theorem picked (f : Formula) (t : List Nat) (e : first f = some t) :
    ∃ a b c r, a::b::c::r ∈ f ∧ t = [a.1,b.1,c.1] := by
  induction f with
  | nil => simp [first] at e
  | cons l f ih =>
    by_cases h : l.length ≤ 2
    · have g : first f = some t := by
        match l with
        | [] | [_] | [_,_] => exact e
        | _::_::_::_ => simp at h
      obtain ⟨a,b,c,r,p,q⟩ := ih g
      exact ⟨a,b,c,r,List.mem_cons_of_mem _ p,q⟩
    · match l with
      | [] | [_] | [_,_] => simp at h
      | a::b::c::r =>
        exact ⟨a,b,c,r,List.mem_cons_self,(Option.some.inj e).symm⟩

theorem cut_append (s t : List Nat) (c : Clause) :
    cut (s++t) c = cut t (cut s c) := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    have e : (s++t).contains p.1 = (s.contains p.1 || t.contains p.1) := by
      apply Bool.eq_iff_iff.mpr
      simp
    unfold cut at *
    cases hs : s.contains p.1 <;> cases ht : t.contains p.1 <;>
      simp only [List.filter_cons,e,hs,ht,Bool.false_or,Bool.true_or,Bool.not_false,
        Bool.not_true,Bool.false_eq_true,if_true,if_false,ih]

theorem cut_pending (s t : List Nat) (c : Clause) :
    cut (pending s t) (cut s c) = cut s (cut t c) := by
  rw [← cut_append,← cut_append]
  unfold cut
  apply List.filter_congr
  intro p _
  have e : (s ++ pending s t).contains p.1 = (t ++ s).contains p.1 := by
    apply Bool.eq_iff_iff.mpr
    simp only [List.contains_iff_mem,List.mem_append,pending,List.mem_filter,
      Bool.not_eq_true',Bool.eq_false_iff]
    by_cases g : p.1 ∈ s <;> simp [g]
  rw [e]

theorem remain_low (s t : List Nat) (f : Formula) (h : low t f) :
    low (pending s t) (dropVars s f) := by
  intro c hc
  obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
  rw [cut_pending]
  exact Nat.le_trans (List.length_filter_le _ _) (h l hl)

theorem filter_loss (s h : List Nat) (j : Nat) (hs : j ∈ s) (hj : j ∈ h) :
    (pending s h).length < h.length := by
  induction h with
  | nil => simp at hj
  | cons a h ih =>
    unfold pending at *
    rw [List.filter_cons,List.length_cons]
    split
    · rename_i e
      have ne : j ≠ a := by intro u; subst a; simp [hs] at e
      have := ih ((List.mem_cons.mp hj).resolve_left ne)
      rw [List.length_cons]
      omega
    · exact Nat.lt_succ_of_le (List.length_filter_le _ _)

theorem charge_hit (h s : List Nat) (f : Formula) (g : low h f) (e : first f = some s) :
    s.length = 3 ∧ (pending s h).length < h.length := by
  obtain ⟨a,b,c,r,hm,rfl⟩ := picked f s e
  refine ⟨rfl,?_⟩
  by_cases ha : a.1 ∈ h
  · exact filter_loss _ _ a.1 (by simp) ha
  by_cases hb : b.1 ∈ h
  · exact filter_loss _ _ b.1 (by simp) hb
  by_cases hc : c.1 ∈ h
  · exact filter_loss _ _ c.1 (by simp) hc
  have z := g _ hm
  simp [cut,ha,hb,hc] at z

def pack : Nat → Formula → List Nat
  | 0, _ => []
  | k+1, f => match first f with
    | none => []
    | some s => s ++ pack k (dropVars s f)

theorem pack_small (k : Nat) (f : Formula) (h : List Nat) (g : low h f) :
    (pack k f).length ≤ 3*h.length := by
  induction k generalizing f h with
  | zero => exact Nat.zero_le _
  | succ k ih =>
    rw [pack]
    split
    · exact Nat.zero_le _
    · rename_i s e
      have a := charge_hit h s f g e
      have q := ih _ _ (remain_low s h f g)
      rw [List.length_append]
      omega

theorem pack_low (k : Nat) (f : Formula) (h : List Nat) (g : low h f) (l : h.length ≤ k) :
    low (pack k f) f := by
  induction k generalizing f h with
  | zero =>
    have a : h = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst h
    exact g
  | succ k ih =>
    rw [pack]
    split
    · rename_i e
      intro c hc
      exact Nat.le_trans (List.length_filter_le _ _) (nothing _ e c hc)
    · rename_i s e
      have a := charge_hit h s f g e
      have q := ih _ _ (remain_low s h f g) (by omega)
      intro c hc
      rw [cut_append]
      exact q _ (List.mem_map.mpr ⟨c,hc,rfl⟩)

def guards (f : Formula) := pack (unary f) f

theorem all_letters (f : Formula) : low (List.range (unary f)) f := by
  intro c hc
  have e : cut (List.range (unary f)) c = [] := by
    apply List.eq_nil_iff_forall_not_mem.mpr
    intro p hp
    obtain ⟨a,b⟩ := List.mem_filter.mp hp
    simp [bound_index f c hc p a] at b
  rw [e]
  decide

theorem guards_work (f : Formula) : low (guards f) f :=
  pack_low _ _ _ (all_letters f) (by simp)

theorem near_optimal (f : Formula) (h : List Nat) (g : low h f) :
    (guards f).length ≤ 3*h.length := pack_small _ _ _ g

end Basin418


-- Module Pair
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Basin418
open Exist418

def model (f : Formula) (x : Word) := ∀ c ∈ f, litOK x c = true

theorem name_iff (f : Formula) : finiteSAT f ↔ ∃ x, model f x := by
  rw [← finite_iff,answer_iff]
  rfl

def conjLit (i : Nat) (p : Nat × Bool) := if p.1 = i then (i,!p.2) else p
def conjugate (i : Nat) (f : Formula) := f.map (List.map (conjLit i))
def reverseAt (i : Nat) (x : Word) : Word := put x i (!x i)

theorem involutive (i : Nat) (f : Formula) : conjugate i (conjugate i f) = f := by
  have e : (conjLit i ∘ conjLit i) = id := by
    funext p
    rcases p with ⟨j,b⟩
    by_cases h : j = i <;> simp [conjLit,h]
  simp [conjugate,List.map_map,Function.comp_def,show ∀ p, conjLit i (conjLit i p) = p from
    fun p => congrFun e p]

theorem swap_bit (i : Nat) (x : Word) (c : Clause) :
    litOK x (c.map (conjLit i)) = litOK (reverseAt i x) c := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    rcases p with ⟨j,b⟩
    simp only [litOK,List.map_cons,List.any_cons] at *
    rw [ih]
    have e : (x (conjLit i (j,b)).1 == (conjLit i (j,b)).2) = (reverseAt i x j == b) := by
      by_cases h : j = i
      · subst j; cases b <;> cases a : x i <;> simp [conjLit,reverseAt,put,a]
      · simp [conjLit,reverseAt,put,h]
    rw [e]

theorem conjugate_model (i : Nat) (f : Formula) (x : Word) :
    model (conjugate i f) x ↔ model f (reverseAt i x) := by
  simp [model,conjugate,swap_bit]

theorem conjugate_iff (i : Nat) (f : Formula) : finiteSAT (conjugate i f) ↔ finiteSAT f := by
  have one (g : Formula) : finiteSAT (conjugate i g) → finiteSAT g := by
    rw [name_iff,name_iff]
    rintro ⟨x,h⟩
    exact ⟨_,(conjugate_model i g x).mp h⟩
  exact ⟨one f,fun h => one _ (by rw [involutive]; exact h)⟩

def hit (i : Nat) (b : Bool) (c : Clause) := c.contains (i,b)
def fixAt (i : Nat) (b : Bool) (f : Formula) :=
  (f.filter fun c => !(hit i b c)).map (cut [i])

theorem fixed_clause (i : Nat) (b : Bool) (c : Clause) (x : Word) :
    litOK (put x i b) c = (hit i b c || litOK x (cut [i] c)) := by
  apply Bool.eq_iff_iff.mpr
  simp only [litOK,List.any_eq_true,beq_iff_eq,Bool.or_eq_true,hit,List.contains_iff_mem,
    cut,List.mem_filter]
  constructor
  · rintro ⟨⟨j,t⟩,hj,e⟩
    change put x i b j = t at e
    by_cases h : j = i
    · subst j; simp [put] at e; subst t; exact Or.inl hj
    · exact Or.inr ⟨(j,t),⟨hj,by simp [h]⟩,by simpa [put,h] using e⟩
  · rintro (hm | ⟨⟨j,t⟩,⟨hj,ne⟩,e⟩)
    · exact ⟨(i,b),hm,by simp [put]⟩
    · simp at ne
      exact ⟨(j,t),hj,by simpa [put,ne] using e⟩

theorem fix_model (i : Nat) (b : Bool) (f : Formula) (x : Word) :
    model (fixAt i b f) x ↔ model f (put x i b) := by
  constructor
  · intro h c hc
    rw [fixed_clause]
    cases e : hit i b c
    · exact h _ (List.mem_map.mpr ⟨c,List.mem_filter.mpr ⟨hc,by rw [e];rfl⟩,rfl⟩)
    · rfl
  · intro h c hc
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
    obtain ⟨hm,e⟩ := List.mem_filter.mp hl
    have g := h l hm
    have eh : hit i b l = false := by cases z : hit i b l <;> simp [z] at e ⊢
    rw [fixed_clause,eh] at g
    exact g

theorem project_name (i : Nat) (f : Formula) :
    finiteSAT f ↔ finiteSAT (fixAt i false f) ∨ finiteSAT (fixAt i true f) := by
  simp only [name_iff,fix_model]
  constructor
  · rintro ⟨x,h⟩
    have e : put x i (x i) = x := by
      funext j
      by_cases a : j = i <;> simp [put,a]
    cases q : x i
    · exact Or.inl ⟨x,by rw [← q,e]; exact h⟩
    · exact Or.inr ⟨x,by rw [← q,e]; exact h⟩
  · rintro (⟨x,h⟩|⟨x,h⟩) <;> exact ⟨_,h⟩

theorem opposite_faces (i : Nat) (b : Bool) (f : Formula) (x : Word) :
    model (fixAt i b (conjugate i f)) x ↔ model (fixAt i (!b) f) x := by
  have e : reverseAt i (put x i b) = put x i (!b) := by
    funext j
    by_cases a : j=i <;> simp [reverseAt,put,a]
  rw [fix_model,conjugate_model,e,fix_model]

theorem fix_low (i : Nat) (b : Bool) (g : List Nat) (f : Formula)
    (h : low (i::g) f) : low g (fixAt i b f) := by
  intro c hc
  obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
  rw [← cut_append]
  exact h _ (List.mem_filter.mp hl).1

def tree (leaf : Formula → Bool) : List Nat → Formula → Bool
  | [], f => leaf f
  | i::g, f => tree leaf g (fixAt i false f) || tree leaf g (fixAt i true f)

def exactLeaf (leaf : Formula → Bool) :=
  ∀ f : Formula, (∀ c ∈ f, c.length ≤ 2) → (leaf f = true ↔ finiteSAT f)

theorem tree_ok (leaf : Formula → Bool) (spec : exactLeaf leaf) (g : List Nat) (f : Formula)
    (h : low g f) : tree leaf g f = true ↔ finiteSAT f := by
  induction g generalizing f with
  | nil =>
    apply spec
    intro c hc
    have a := h c hc
    have e : cut [] c = c := List.filter_eq_self.mpr (fun _ _ => rfl)
    rwa [e] at a
  | cons i g ih =>
    rw [tree,Bool.or_eq_true,ih _ (fix_low i false _ _ h),ih _ (fix_low i true _ _ h)]
    exact (project_name i f).symm

theorem total (leaf : Formula → Bool) (spec : exactLeaf leaf) (f : Formula) :
    tree leaf (guards f) f = true ↔ finiteSAT f :=
  tree_ok _ spec _ f (guards_work f)

end Basin418


-- Module Fee
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace Basin418
open Exist418

def sizeC (c : Clause) := (c.map fun p => p.1+1).sum

theorem cut_length (s : List Nat) (c : Clause) : sizeC (cut s c) ≤ sizeC c := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons p c ih =>
    unfold sizeC cut at *
    rw [List.filter_cons]
    split <;> simp only [List.map_cons,List.sum_cons] <;> omega

theorem drop_bound (s : List Nat) (f : Formula) : unary (dropVars s f) ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have h := cut_length s c
    unfold sizeC at h
    unfold dropVars at *
    rw [List.map_cons,unary_cons,unary_cons]
    omega

theorem restrict_bound (i : Nat) (b : Bool) (f : Formula) : unary (fixAt i b f) ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have h := cut_length [i] c
    unfold sizeC at h
    unfold fixAt at *
    rw [List.filter_cons,unary_cons]
    split
    · rw [List.map_cons,unary_cons]; omega
    · omega

/- One unit for a symbol inspection. A pass pays for seeking a triple
   and comparing up to three indices per occurrence. The branch fee
   covers two full restrictions. A leaf has an independent reserve. -/
def scan (m : Nat) := 8*(m+1)
def packBill : Nat → Formula → Nat
  | 0, _ => 0
  | k+1, f => scan (unary f) + match first f with
    | none => 0
    | some t => packBill k (dropVars t f)

theorem pack_paid (k m : Nat) (f : Formula) (h : unary f ≤ m) :
    packBill k f ≤ k*scan m := by
  induction k generalizing f with
  | zero => simp [packBill]
  | succ k ih =>
    rw [packBill,Nat.succ_mul,Nat.add_comm (k*_)]
    apply Nat.add_le_add
    · unfold scan; omega
    split
    · exact Nat.zero_le _
    · exact ih _ (Nat.le_trans (drop_bound _ _) h)

def walkBill (fee : Nat → Nat) : List Nat → Formula → Nat
  | [], f => fee (unary f)
  | i::g, f => scan (unary f) +
      (walkBill fee g (fixAt i false f) + walkBill fee g (fixAt i true f))

theorem walk_paid (fee : Nat → Nat) (m B : Nat) (leaf : ∀ t ≤ m, fee t ≤ B)
    (g : List Nat) (f : Formula) (h : unary f ≤ m) :
    walkBill fee g f + scan m ≤ 2^g.length * (B + scan m) := by
  induction g generalizing f with
  | nil =>
    rw [walkBill,List.length_nil,Nat.pow_zero,Nat.one_mul]
    exact Nat.add_le_add_right (leaf _ h) _
  | cons i g ih =>
    have a := ih _ (Nat.le_trans (restrict_bound i false _) h)
    have b := ih _ (Nat.le_trans (restrict_bound i true _) h)
    have q : scan (unary f) ≤ scan m := by unfold scan; omega
    rw [walkBill,List.length_cons,Nat.pow_succ,Nat.mul_comm (2^g.length) 2,
      Nat.mul_assoc,Nat.two_mul]
    omega

def payment (fee : Nat → Nat) (f : Formula) :=
  unary f + packBill (unary f) f + walkBill fee (guards f) f

def bound (m B leaves : Nat) := m + m*scan m + leaves*(B+scan m)

theorem paid (fee : Nat → Nat) (B : Nat) (f : Formula)
    (leaf : ∀ t ≤ unary f, fee t ≤ B) (h : List Nat) (ok : low h f) :
    payment fee f ≤ bound (unary f) B (2^(3*h.length)) := by
  have a := pack_paid (unary f) _ f (Nat.le_refl (unary f))
  have b := walk_paid fee _ B leaf (guards f) f (Nat.le_refl _)
  have c := Nat.mul_le_mul_right (B+scan (unary f))
    (Nat.pow_le_pow_right (by decide : 0<2) (near_optimal f h ok))
  unfold payment bound
  exact Nat.add_le_add (Nat.add_le_add_left a _)
    (Nat.le_trans (Nat.le_add_right _ _) (Nat.le_trans b c))

theorem log_paid (fee : Nat → Nat) (B a : Nat) (f : Formula)
    (leaf : ∀ t ≤ unary f, fee t ≤ B) (h : List Nat) (ok : low h f)
    (sm : 2^h.length ≤ (unary f+1)^a) :
    payment fee f ≤ bound (unary f) B (((unary f+1)^a)^3) := by
  apply Nat.le_trans (paid fee B f leaf h ok)
  unfold bound
  apply Nat.add_le_add_left
  apply Nat.mul_le_mul_right
  rw [Nat.mul_comm 3, Nat.pow_mul]
  exact Nat.pow_le_pow_left sm _

end Basin418


-- Module Post
/- Separate what survives both sides, what is required only for a given
   bit, and tautologies. Clause order and repeated literals are allowed. -/
set_option autoImplicit false
set_option maxHeartbeats 2200000
namespace Word418
open Exist418 Basin418

def valid (f : Formula) (x : Word) := f.all (litOK x)
theorem valid_iff (f : Formula) (x : Word) : valid f x = true ↔ model f x :=
  List.all_eq_true

def freeAt (i : Nat) (f : Formula) :=
  f.filter fun c => !(hit i false c || hit i true c)

def wing (i : Nat) (b : Bool) (f : Formula) :=
  (f.filter fun c => !(hit i b c) && hit i (!b) c).map (cut [i])

theorem free_literal (i : Nat) (c : Clause)
    (a : hit i false c = false) (b : hit i true c = false) :
    cut [i] c = c := by
  apply List.filter_eq_self.mpr
  rintro ⟨j,v⟩ hv
  have e : j ≠ i := by
    rintro rfl
    have h : hit j v c = true := List.contains_iff_mem.mpr hv
    cases v <;> simp_all
  simp [e]

theorem split_at (i : Nat) (b : Bool) (f : Formula) (x : Word) :
    model f (put x i b) ↔ model (freeAt i f) x ∧ model (wing i b f) x := by
  rw [← fix_model]
  constructor
  · intro h
    constructor
    · intro c hc
      obtain ⟨m,e⟩ := List.mem_filter.mp hc
      simp only [Bool.not_eq_true',Bool.or_eq_false_iff] at e
      have a : hit i b c = false := by cases b; exact e.1; exact e.2
      have t := h (cut [i] c) (List.mem_map.mpr ⟨c,List.mem_filter.mpr ⟨m,by simp [a]⟩,rfl⟩)
      rwa [free_literal i c e.1 e.2] at t
    · intro c hc
      obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
      obtain ⟨m,e⟩ := List.mem_filter.mp hd
      exact h _ (List.mem_map.mpr ⟨d,List.mem_filter.mpr ⟨m,(Bool.and_eq_true_iff.mp e).1⟩,rfl⟩)
  · rintro ⟨u,v⟩ c hc
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
    obtain ⟨m,e⟩ := List.mem_filter.mp hd
    cases o : hit i (!b) d with
    | true => exact v _ (List.mem_map.mpr ⟨d,List.mem_filter.mpr ⟨m,by simp [o,e]⟩,rfl⟩)
    | false =>
      have z : hit i false d = false ∧ hit i true d = false := by
        cases b <;> simp_all
      rw [free_literal i d z.1 z.2]
      exact u d (List.mem_filter.mpr ⟨m,by simp [z]⟩)

def product (a b : Formula) : Formula :=
  a.flatMap fun c => b.map fun d => c ++ d

theorem product_ok (a b : Formula) (x : Word) :
    model (product a b) x ↔ model a x ∨ model b x := by
  constructor
  · intro h
    by_cases v : model a x
    · exact Or.inl v
    · right
      intro d hd
      apply Classical.byContradiction
      intro ne
      apply v
      intro c hc
      have e := h (c++d) (List.mem_flatMap.mpr ⟨c,hc,List.mem_map.mpr ⟨d,hd,rfl⟩⟩)
      have r : litOK x c = true ∨ litOK x d = true := by simpa [litOK] using e
      exact r.resolve_right ne
  · intro h l hl
    obtain ⟨c,hc,e⟩ := List.mem_flatMap.mp hl
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp e
    have r := Or.imp (fun a => a c hc) (fun b => b d hd) h
    simpa [litOK] using r

def image (i : Nat) (f : Formula) :=
  freeAt i f ++ product (wing i false f) (wing i true f)

theorem image_ok (i : Nat) (f : Formula) (x : Word) :
    model (image i f) x ↔ model f (put x i false) ∨ model f (put x i true) := by
  have app (a b : Formula) : model (a ++ b) x ↔ model a x ∧ model b x := by
    simp only [model,List.forall_mem_append]
  rw [image,app,product_ok,split_at,split_at,and_or_left]

structure Frame where
  pivot : Nat
  preferred : Bool
  tails : Formula
deriving Repr

def atBit (i : Nat) (b : Bool) (f : Formula) : Frame := ⟨i,b,wing i b f⟩
def pick (i : Nat) (f : Formula) := decide (unary (wing i true f) < unary (wing i false f))
def post (i : Nat) (f : Formula) := atBit i (pick i f) f
def restore (r : Frame) (x : Word) : Word :=
  put x r.pivot (if valid r.tails x then r.preferred else !r.preferred)

theorem restore_any (i : Nat) (b : Bool) (f : Formula) (x : Word) :
    model (image i f) x ↔ model f (restore (atBit i b f) x) := by
  simp only [restore,atBit,image_ok,split_at]
  have g (t : Bool) : valid (wing i t f) x = true ↔ model (wing i t f) x := valid_iff _ _
  cases b <;> split <;> simp only [g] at * <;> grind

theorem transfer (i : Nat) (f : Formula) (x : Word) :
    model (image i f) x ↔ model f (restore (post i f) x) :=
  restore_any _ _ _ _

end Word418


-- Module Delivery
/- Residuals travel forward. Reconstruction runs in reverse using the
   recorded rows of one cofactor. The decoder cannot call the SAT reader. -/
set_option autoImplicit false
set_option maxHeartbeats 2600000
namespace Word418
open Exist418 Basin418

def dedup {α : Type} [DecidableEq α] : List α → List α
  | [] => []
  | c::f => if c ∈ f then dedup f else c :: dedup f

theorem occurs {α : Type} [DecidableEq α] (f : List α) (c : α) :
    c ∈ dedup f ↔ c ∈ f := by
  induction f with
  | nil => simp [dedup]
  | cons p f ih =>
    rw [dedup]
    split
    · rename_i h
      rw [ih,List.mem_cons]
      exact ⟨Or.inr,fun t => t.elim (fun e => e.symm ▸ h) id⟩
    · simp [ih]

def compact (f : Formula) : Formula := dedup (f.map dedup)
def advance (i : Nat) (f : Formula) := compact (image i f)
theorem compact_ok (f : Formula) (x : Word) : model (compact f) x ↔ model f x := by
  simp only [model,compact,occurs,List.forall_mem_map,litOK,List.any_eq_true]

theorem step_ok (i : Nat) (f : Formula) (x : Word) :
    model (advance i f) x ↔ model f (restore (post i f) x) :=
  (compact_ok _ _).trans (transfer _ _ _)

theorem step_sat (i : Nat) (f : Formula) : finiteSAT (advance i f) ↔ finiteSAT f := by
  rw [name_iff,name_iff]
  constructor
  · rintro ⟨x,h⟩
    exact ⟨_,(step_ok i f x).mp h⟩
  · rintro ⟨x,h⟩
    refine ⟨x,(compact_ok _ _).mpr ((image_ok _ _ _).mpr ?_)⟩
    have a : put x i (x i) = x := by
      funext j
      by_cases e : j=i <;> simp [put,e]
    cases e : x i
    · exact Or.inl (by rw [← e,a]; exact h)
    · exact Or.inr (by rw [← e,a]; exact h)

def below (k : Nat) (f : Formula) := ∀ c ∈ f, ∀ p ∈ c, p.1 < k

theorem descends (k : Nat) (f : Formula) (h : below (k+1) f) :
    below k (advance k f) := by
  have side (b : Bool) : below k (wing k b f) := by
    intro c hc p hp
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
    obtain ⟨u,v⟩ := List.mem_filter.mp hp
    have a := h l (List.mem_filter.mp hl).1 p u
    simp at v
    omega
  intro c hc p hp
  obtain ⟨l,hl,rfl⟩ := List.mem_map.mp ((occurs _ _).mp hc)
  have m := (occurs _ _).mp hp
  rcases List.mem_append.mp hl with left|right
  · obtain ⟨hl,b⟩ := List.mem_filter.mp left
    have a := h l hl p m
    have ne : p.1 ≠ k := by
      intro e
      have q : hit k p.2 l = true := List.contains_iff_mem.mpr (by rw [← e]; exact m)
      cases u : p.2 <;> rw [u] at q <;> simp [q] at b
    omega
  · obtain ⟨d,hd,hp'⟩ := List.mem_flatMap.mp right
    obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hp'
    rcases List.mem_append.mp m with a|a
    · exact side false d hd p a
    · exact side true r hr p a

def blank : Word := fun _ => false

theorem end_signal (f : Formula) (h : below 0 f) :
    valid f blank = true ↔ finiteSAT f := by
  rw [valid_iff,name_iff]
  constructor
  · exact fun a => ⟨_,a⟩
  · rintro ⟨x,hx⟩ c hc
    obtain ⟨p,hp,_⟩ := List.any_eq_true.mp (hx c hc)
    exact False.elim (Nat.not_lt_zero _ (h c hc p hp))

def send : Nat → Formula → Bool × List Frame
  | 0, f => (valid f blank,[])
  | k+1, f =>
    let t := send k (advance k f)
    (t.1,post k f :: t.2)

def recover : List Frame → Word
  | [] => blank
  | r::rs => restore r (recover rs)

theorem exact_transfer (n : Nat) (f : Formula) :
    (send n f).1 = true ↔ model f (recover (send n f).2) := by
  induction n generalizing f with
  | zero => exact valid_iff _ _
  | succ k ih =>
    simp only [send,recover]
    exact (ih _).trans (step_ok _ _ _)

theorem complete (n : Nat) (f : Formula) (h : below n f) :
    (send n f).1 = true ↔ finiteSAT f := by
  induction n generalizing f with
  | zero => exact end_signal _ h
  | succ k ih => exact (ih _ (descends _ _ h)).trans (step_sat k f)

theorem frames (n : Nat) (f : Formula) : (send n f).2.length = n := by
  induction n generalizing f with
  | zero => rfl
  | succ k ih => simp only [send,List.length_cons,ih]

def spell (n : Nat) (x : Word) : List Bool := List.ofFn fun i : Fin n => x i.val

def receive (s : Bool × List Frame) : Option (List Bool) :=
  if s.1 then some (spell s.2.length (recover s.2)) else none

def checks (f : Formula) (w : List Bool) :=
  f.all fun c => c.any fun p => w[p.1]? == some p.2

theorem spelling (n : Nat) (f : Formula) (x : Word) (h : below n f) (a : model f x) :
    checks f (spell n x) = true := by
  apply List.all_eq_true.mpr
  intro c hc
  obtain ⟨p,hp,e⟩ := List.any_eq_true.mp (a c hc)
  refine List.any_eq_true.mpr ⟨p,hp,?_⟩
  have l := h _ hc _ hp
  rw [List.getElem?_eq_getElem (by simp [spell,l])]
  simp [spell,beq_iff_eq.mp e]

theorem reconstruction (n : Nat) (f : Formula) (h : below n f) :
    (receive (send n f) = none ↔ ¬ finiteSAT f) ∧
    (∀ w, receive (send n f) = some w → w.length = n ∧ checks f w = true) := by
  rw [← complete n f h]
  unfold receive
  cases e : (send n f).1
  · simp
  · have a := (exact_transfer _ _).mp e
    rw [frames]
    simp only [if_true,reduceCtorEq,not_true_eq_false,iff_self,Option.some.injEq,true_and]
    rintro w rfl
    exact ⟨by simp [spell],spelling _ _ _ h a⟩

theorem all_cnf (f : Formula) :
    let p := send (unary f) f
    (receive p = none ↔ ¬ finiteSAT f) ∧
    ∀ w, receive p = some w → w.length = unary f ∧ checks f w = true :=
  reconstruction _ _ (bound_index f)

end Word418


-- Module Wire
/- Actual bits for SAT. The pivot indices are implicit in the order.
   A zero at the front encodes failure without post data. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Word418
open Exist418

abbrev Bits := List Bool
abbrev Decoder (α : Type) := Bits → Option (α × Bits)
def roundtrip {α : Type} (e : α → Bits) (d : Decoder α) :=
  ∀ x t, d (e x ++ t) = some (x,t)

def numeral : Nat → Bits
  | 0 => [false]
  | i+1 => true :: numeral i

def number : Decoder Nat
  | [] => none
  | false::t => some (0,t)
  | true::t => (number t).map (fun p => (p.1+1,p.2))

theorem number_ok : roundtrip numeral number := by
  intro x t
  induction x with
  | zero => rfl
  | succ i ih => simp [numeral,number,ih]

def encList {α : Type} (e : α → Bits) : List α → Bits
  | [] => [false]
  | x::l => true :: (e x ++ encList e l)

def parse {α : Type} (d : Decoder α) : Nat → Decoder (List α)
  | 0, _ => none
  | _+1, [] => none
  | _+1, false::t => some ([],t)
  | n+1, true::t => do
    let (x,u) ← d t
    let (xs,r) ← parse d n u
    return (x::xs,r)

def listD {α : Type} (d : Decoder α) : Decoder (List α) := fun t => parse d t.length t

theorem parse_ok {α : Type} {e : α → Bits} {d : Decoder α} (a : roundtrip e d)
    (l : List α) (t : Bits) (n : Nat) (h : l.length < n) :
    parse d n (encList e l ++ t) = some (l,t) := by
  induction l generalizing n with
  | nil => cases n with
    | zero => omega
    | succ n => rfl
  | cons x l ih =>
    cases n with
    | zero => omega
    | succ n =>
      rw [List.length_cons] at h
      simp [encList,parse,List.append_assoc,a x _,ih n (by omega)]

theorem list_ok {α : Type} {e : α → Bits} {d : Decoder α} (a : roundtrip e d) :
    roundtrip (encList e) (listD d) := by
  intro l t
  apply parse_ok a
  rw [List.length_append]
  induction l with
  | nil => simp [encList]
  | cons x l ih =>
    simp only [encList,List.length_cons,List.length_append]
    omega

def literal (p : Nat × Bool) : Bits := p.2 :: numeral p.1
def literalD : Decoder (Nat × Bool)
  | [] => none
  | b::t => (number t).map fun p => ((p.1,b),p.2)

theorem literal_ok : roundtrip literal literalD := by
  rintro ⟨i,b⟩ t
  simp [literal,literalD,number_ok i t]

def spellF : Formula → Bits := encList (encList literal)
def readF : Decoder Formula := listD (listD literalD)

theorem f_ok : roundtrip spellF readF := list_ok (list_ok literal_ok)

abbrev Record := Bool × Formula
def key (r : Frame) : Record := (r.preferred,r.tails)
def letter (p : Record) := p.1 :: spellF p.2
def letterD : Decoder Record
  | [] => none
  | b::t => (readF t).map fun p => ((b,p.1),p.2)

theorem letter_ok : roundtrip letter letterD := by
  rintro ⟨b,f⟩ t
  simp [letter,letterD,f_ok f t]

def reindex : List Record → List Frame
  | [] => []
  | (b,f)::t => ⟨t.length,b,f⟩ :: reindex t

theorem recover_posts (n : Nat) (f : Formula) :
    reindex ((send n f).2.map key) = (send n f).2 := by
  induction n generalizing f with
  | zero => rfl
  | succ k ih =>
    simp only [send,List.map_cons,key,reindex,List.length_map,frames]

    rw [ih]
    rfl

def packet (p : Bool × List Frame) : Bits :=
  if p.1 then true :: encList letter (p.2.map key) else [false]

def readPacket : Bits → Option (Option Bits)
  | [false] => some none
  | true::t =>
    match listD letterD t with
    | some (rs,[]) => some (receive (true,reindex rs))
    | _ => none
  | _ => none

theorem wire_ok (n : Nat) (f : Formula) :
    readPacket (packet (send n f)) = some (receive (send n f)) := by
  have d (k : List Record) : listD letterD (encList letter k) = some (k,[]) := by
    simpa using (list_ok letter_ok) k []
  unfold packet
  cases e : (send n f).1
  · simp [readPacket,receive,e]
  · simp only [if_true,readPacket,d,recover_posts]
    simp [receive,e]

theorem verified (f : Formula) :
    let t := packet (send (unary f) f)
    (readPacket t = some none ↔ ¬ finiteSAT f) ∧
    ∀ w, readPacket t = some (some w) → w.length = unary f ∧ checks f w = true := by
  simp only [wire_ok,Option.some.injEq]
  exact all_cnf f

end Word418


-- Module Budget
/- Amortized accounting. Reference material is removed when a variable
   is retired. New clauses are counted BEFORE any duplicate is removed. -/
set_option autoImplicit false
set_option maxHeartbeats 2600000
namespace Word418
open Exist418 Basin418

theorem mass_cons (c : Clause) (f : Formula) : unary (c::f) = 1 + sizeC c + unary f :=
  unary_cons c f

theorem mass_append (a b : Formula) : unary (a++b) = unary a + unary b := by
  simp [unary]

theorem charge_once (i : Nat) (f : Formula) :
    unary (freeAt i f) + unary (wing i false f) + unary (wing i true f) ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have cost := cut_length [i] c
    unfold freeAt wing at *
    simp only [Bool.not_true,Bool.not_false] at ih
    cases a : hit i false c <;> cases b : hit i true c <;>
      simp only [List.filter_cons,a,b,Bool.not_true,Bool.not_false,Bool.or_true,
        Bool.false_or,Bool.true_or,Bool.and_true,Bool.and_false,List.map_cons,
        Bool.false_eq_true,if_true,if_false,mass_cons] <;> omega

theorem half (i : Nat) (f : Formula) :
    unary (freeAt i f) + 2*unary (post i f).tails ≤ unary f := by
  have h := charge_once i f
  simp only [post,atBit,pick]
  by_cases e : unary (wing i true f) < unary (wing i false f)
  · rw [decide_eq_true e]; omega
  · rw [decide_eq_false e]; omega

theorem shorter (f : Formula) : unary (dedup f) ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    rw [dedup,mass_cons]
    split
    · omega
    · rw [mass_cons]; omega

theorem shrink_clause (c : Clause) : sizeC (dedup c) ≤ sizeC c := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons p c ih =>
    unfold sizeC at *
    rw [dedup,List.map_cons,List.sum_cons]
    split
    · omega
    · rw [List.map_cons,List.sum_cons]; omega

theorem shrink (f : Formula) : unary (compact f) ≤ unary f := by
  refine Nat.le_trans (shorter _) ?_
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    rw [List.map_cons,mass_cons,mass_cons]
    have := shrink_clause c
    omega

def created (i : Nat) (f : Formula) :=
  unary (product (wing i false f) (wing i true f))

theorem local_bill (i : Nat) (f : Formula) :
    2*unary (post i f).tails + unary (advance i f) ≤ unary f + created i f := by
  have h : unary (advance i f) ≤ unary (freeAt i f) + created i f := by
    have t := shrink (image i f)
    rw [image,mass_append] at t
    exact t
  have q := half i f
  omega

def generated : Nat → Formula → Nat
  | 0, _ => 0
  | k+1, f => created k f + generated k (advance k f)

def stored (rs : List Frame) := (rs.map fun r => unary r.tails).sum

def last : Nat → Formula → Formula
  | 0, f => f
  | k+1, f => last k (advance k f)

theorem total_bill (n : Nat) (f : Formula) :
    2*stored (send n f).2 + unary (last n f) ≤ unary f + generated n f := by
  induction n generalizing f with
  | zero => simp [stored,send,last,generated]
  | succ k ih =>
    have a := ih (advance k f)
    have b := local_bill k f
    simp only [send,generated,stored,last,List.map_cons,List.sum_cons] at *
    omega

theorem number_length (i : Nat) : (numeral i).length = i+1 := by
  induction i with
  | zero => rfl
  | succ i ih => simp [numeral,ih]

theorem clause_length (c : Clause) : (encList literal c).length ≤ 1+3*sizeC c := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons p c ih =>
    unfold sizeC at *
    rw [encList,List.length_cons,List.length_append,literal,List.length_cons,number_length,
      List.map_cons,List.sum_cons]
    omega

theorem formula_length (f : Formula) : (spellF f).length ≤ 1+3*unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have h := clause_length c
    unfold spellF at *
    rw [encList,List.length_cons,List.length_append,mass_cons]
    omega

theorem wire_length (t : List Frame) :
    (encList letter (t.map key)).length ≤ 1 + 3*t.length + 3*stored t := by
  induction t with
  | nil => exact Nat.le_refl _
  | cons p f ih =>
    have h := formula_length p.tails
    unfold stored at *
    simp only [List.map_cons,List.sum_cons,encList,letter,key,List.length_append,List.length_cons]
    omega

theorem packet_bound (n : Nat) (f : Formula) :
    2*(packet (send n f)).length + 3*unary (last n f) ≤
      4 + 6*n + 3*(unary f + generated n f) := by
  have b := total_bill n f
  have a := wire_length (send n f).2
  rw [frames] at a
  unfold packet
  split <;> simp only [List.length_cons,List.length_nil] <;> omega

end Word418


-- Module Selectors
/- An input with one selector for each pair.  All surviving continuations
   have to be right.  Only the variables of the cut are free in the result. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Word418
open Exist418 Basin418

def selectors (n : Nat) : Formula :=
  (List.ofFn fun i : Fin n => (2*n+i.val,true)) ::
  ((List.ofFn fun i : Fin n => [(2*n+i.val,false),(i.val,true)]) ++
   (List.ofFn fun i : Fin n => [(2*n+i.val,false),(n+i.val,true)]))

def combine (n : Nat) (x y : Word) : Word :=
  fun j => if j < 2*n then x j else y (j-2*n)

def probe (n : Nat) (x : Word) (j : Nat) := x j && x (n+j)
def accepts (n : Nat) (x : Word) := ∃ i : Fin n, probe n x i.val = true

theorem input_size (n : Nat) : (selectors n).length = 2*n+1 := by
  simp [selectors]; omega

theorem selector_semantics (n : Nat) (x y : Word) :
    model (selectors n) (combine n x y) ↔
    (∃ i : Fin n, y i.val = true) ∧
    (∀ i : Fin n, y i.val = true → x i.val = true) ∧
    (∀ i : Fin n, y i.val = true → x (n+i.val) = true) := by
  have a (i : Fin n) : combine n x y i.val = x i.val := if_pos (by omega)
  have b (i : Fin n) : combine n x y (n+i.val) = x (n+i.val) := if_pos (by omega)
  have c (i : Fin n) : combine n x y (2*n+i.val) = y i.val := by
    simp [combine]
  have d (p q : Bool) : (p = false ∨ q = true) ↔ (p = true → q = true) := by
    cases p <;> simp
  have allF (l : Fin n → Clause) :
      model (List.ofFn l) (combine n x y) ↔ ∀ i, litOK (combine n x y) (l i) = true := by
    constructor
    · intro h i
      exact h _ (List.mem_ofFn.mpr ⟨i,rfl⟩)
    · intro h t ht
      obtain ⟨i,rfl⟩ := List.mem_ofFn.mp ht
      exact h i
  have splitF (t : Clause) (u v : Formula) :
      model (t::(u++v)) (combine n x y) ↔ litOK (combine n x y) t = true ∧
      model u (combine n x y) ∧ model v (combine n x y) := by
    simp only [model,List.forall_mem_cons,List.forall_mem_append]
  rw [selectors,splitF,allF,allF]
  have first : litOK (combine n x y) (List.ofFn fun i : Fin n => (2*n+i.val,true)) = true ↔
      ∃ i : Fin n, y i.val = true := by
    constructor
    · intro h
      obtain ⟨_,m,t⟩ := List.any_eq_true.mp h
      obtain ⟨i,rfl⟩ := List.mem_ofFn.mp m
      exact ⟨i,by simpa [c] using t⟩
    · rintro ⟨i,t⟩
      exact List.any_eq_true.mpr ⟨(2*n+i.val,true),List.mem_ofFn.mpr ⟨i,rfl⟩,by simp [c,t]⟩
  rw [first]
  simp [litOK,a,b,c,d]

theorem restore_selectors (n : Nat) (x : Word) :
    model (selectors n) (combine n x (probe n x)) ↔ accepts n x := by
  rw [selector_semantics]
  exact ⟨fun t => t.1, fun h => ⟨h,fun _ e => (Bool.and_eq_true_iff.mp e).1,
    fun _ e => (Bool.and_eq_true_iff.mp e).2⟩⟩

theorem exact_projection (n : Nat) (x : Word) :
    (∃ y, model (selectors n) (combine n x y)) ↔ accepts n x := by
  constructor
  · rintro ⟨y,h⟩
    obtain ⟨⟨i,e⟩,a,b⟩ := (selector_semantics n x y).mp h
    exact ⟨i,Bool.and_eq_true_iff.mpr ⟨a i e,b i e⟩⟩
  · exact fun h => ⟨_,(restore_selectors n x).mpr h⟩

def blocker {n : Nat} (z : Fin n → Bool) : Word := fun j =>
  if h : j < n then z ⟨j,h⟩
  else if t : j-n < n then !(z ⟨j-n,t⟩) else false

def unionAt (x y : Word) : Word := fun j => x j || y j

theorem blocked {n : Nat} (z : Fin n → Bool) (i : Fin n) :
    blocker z i.val = z i ∧ blocker z (n+i.val) = !z i := by
  simp [blocker,i.isLt]

theorem rejects {n : Nat} (z : Fin n → Bool) : ¬ accepts n (blocker z) := by
  rintro ⟨i,h⟩
  rw [probe,(blocked z i).1,(blocked z i).2] at h
  cases e : z i <;> simp [e] at h

theorem union_separates {n : Nat} (z w : Fin n → Bool)
    (h : ¬ accepts n (unionAt (blocker z) (blocker w))) : z = w := by
  funext i
  by_contra ne
  apply h
  refine ⟨i,?_⟩
  simp only [probe,unionAt,(blocked z i).1,(blocked w i).1,(blocked z i).2,(blocked w i).2]
  cases u : z i <;> cases v : w i <;> simp_all

theorem same_rejection (x y : Word) (c : Clause)
    (a : litOK x c ≠ true) (b : litOK y c ≠ true) :
    litOK (unionAt x y) c ≠ true := by
  intro h
  obtain ⟨p,m,t⟩ := List.any_eq_true.mp h
  have ne (s : Word) (r : litOK s c ≠ true) : s p.1 ≠ p.2 := by
    intro e
    exact r (List.any_eq_true.mpr ⟨p,m,beq_iff_eq.mpr e⟩)
  have l := ne x a
  have r := ne y b
  simp only [unionAt,beq_iff_eq] at t
  cases q : p.2 <;> cases u : x p.1 <;> cases v : y p.1 <;> simp_all

theorem projection_lower (n : Nat) (f : Formula)
    (hf : ∀ x, model f x ↔ ∃ y, model (selectors n) (combine n x y)) :
    2^n ≤ f.length := by
  classical
  have eqv (x : Word) := (hf x).trans (exact_projection n x)
  have bad (z : Fin n → Bool) : ∃ i : Fin f.length, litOK (blocker z) (f.get i) ≠ true := by
    by_contra h
    apply rejects z
    apply (eqv _).mp
    intro c hc
    obtain ⟨i,hi⟩ := List.mem_iff_get.mp hc
    rw [← hi]
    exact Classical.byContradiction (fun ne => h ⟨i,ne⟩)
  choose g hg using bad
  have inj : Function.Injective g := by
    intro z w e
    apply union_separates
    intro h
    have a := hg z
    rw [e] at a
    exact same_rejection _ _ _ a (hg w) ((eqv _).mpr h _ (List.get_mem _ _))
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective _ inj

end Word418

-- Module Forced
/- Force the lower bound inside the very same descending sender.
   Count the unfiltered rows even when later steps erase them. -/
set_option autoImplicit false
set_option maxHeartbeats 2800000
namespace Word418
open Exist418 Basin418

def stopAt (n : Nat) : Nat → Formula → Formula
  | 0, f => f
  | k+1, f => stopAt n k (advance (2*n+k) f)

theorem outside (n : Nat) (f : Formula) (hf : below (2*n) f) (x y : Word) :
    model f (combine n x y) ↔ model f x := by
  have a (c : Clause) (h : c ∈ f) : litOK (combine n x y) c = true ↔ litOK x c = true := by
    simp only [litOK,List.any_eq_true]
    constructor <;> rintro ⟨p,hp,t⟩ <;> exact ⟨p,hp,by simpa only [combine,if_pos (hf c h p hp)] using t⟩
  exact ⟨fun u c h => (a c h).mp (u c h),fun u c h => (a c h).mpr (u c h)⟩

theorem shift_bit (n k : Nat) (x y : Word) (b : Bool) :
    put (combine n x y) (2*n+k) b = combine n x (put y k b) := by
  funext j
  by_cases l : j < 2*n
  · have ne : j ≠ 2*n+k := by omega
    simp [put,combine,ne,l]
  · have eqv : j = 2*n+k ↔ j-2*n=k := by omega
    simp [put,combine,l,eqv]

theorem prefix_projection (n k : Nat) (f : Formula) (h : below (2*n+k) f) (x : Word) :
    model (stopAt n k f) x ↔ ∃ y, model f (combine n x y) := by
  induction k generalizing f with
  | zero =>
    exact ⟨fun a => ⟨blank,(outside n f h x _).mpr a⟩,fun ⟨y,t⟩ => (outside n f h x y).mp t⟩
  | succ k ih =>
    let j := 2*n+k
    rw [stopAt,ih _ (descends j f h)]
    constructor
    · rintro ⟨y,t⟩
      rw [advance,compact_ok,image_ok,shift_bit,shift_bit] at t
      exact t.elim (fun q => ⟨_,q⟩) (fun q => ⟨_,q⟩)
    · rintro ⟨y,t⟩
      refine ⟨y,?_⟩
      rw [advance,compact_ok,image_ok,shift_bit,shift_bit]
      have self : put y k (y k) = y := by
        funext i
        by_cases r : i = k <;> simp [put,r]
      cases e : y k
      · exact Or.inl (by rw [← e,self]; exact t)
      · exact Or.inr (by rw [← e,self]; exact t)

theorem legal_selectors (n : Nat) : below (2*n+n) (selectors n) := by
  intro c hc p hp
  simp only [selectors,List.mem_cons,List.mem_append,List.mem_ofFn] at hc
  rcases hc with rfl | ⟨i,rfl⟩ | ⟨i,rfl⟩
  · obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hp
    simp
  · simp only [List.mem_cons,List.not_mem_nil,or_false] at hp
    rcases hp with rfl|rfl <;> simp
    omega
  · simp only [List.mem_cons,List.not_mem_nil,or_false] at hp
    rcases hp with rfl|rfl <;> simp
    omega

theorem sender_lower (n : Nat) : 2^n ≤ (stopAt n n (selectors n)).length :=
  projection_lower n _ (prefix_projection n n _ (legal_selectors n))

theorem spent (n k : Nat) (f : Formula) :
    unary (stopAt n k f) ≤ unary f + generated (2*n+k) f := by
  induction k generalizing f with
  | zero => exact Nat.le_add_right _ _
  | succ k ih =>
    have a := ih (advance (2*n+k) f)
    have b := local_bill (2*n+k) f
    rw [stopAt,Nat.add_succ,generated]
    omega

theorem one_each (f : Formula) : f.length ≤ unary f := by
  induction f with
  | nil => simp
  | cons c f ih => rw [mass_cons,List.length_cons]; omega

theorem forced_bill (n : Nat) :
    2^n ≤ unary (selectors n) + generated (2*n+n) (selectors n) :=
  Nat.le_trans (sender_lower n) (Nat.le_trans (one_each _) (spent n n _))

theorem cost_by_count (k : Nat) (f : Formula) (h : below k f) :
    unary f ≤ f.length + (f.map List.length).sum * k := by
  induction f with
  | nil => simp [unary]
  | cons c f ih =>
    have a := ih (fun d hd => h d (List.mem_cons_of_mem _ hd))
    have b : sizeC c ≤ c.length*k := by
      have s := h c (List.mem_cons_self ..)
      clear h
      induction c with
      | nil => simp [sizeC]
      | cons p c ihc =>
        have t := ihc (fun q hq => s q (List.mem_cons_of_mem _ hq))
        have u := s p (List.mem_cons_self ..)
        unfold sizeC at *
        rw [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul]
        omega
    rw [mass_cons,List.length_cons,List.map_cons,List.sum_cons,Nat.add_mul]
    omega

theorem occurrences (n : Nat) : ((selectors n).map List.length).sum = 5*n := by
  simp [selectors,List.map_ofFn,Function.comp_def,List.ofFn_const]
  omega

theorem small_source (n : Nat) :
    unary (selectors n) ≤ 2*n+1+5*n*(2*n+n) := by
  have h := cost_by_count _ _ (legal_selectors n)
  rw [input_size,occurrences] at h
  exact h

theorem bill_separation (n : Nat) :
    2^n ≤ (2*n+1+5*n*(2*n+n)) + generated (2*n+n) (selectors n) :=
  Nat.le_trans (forced_bill n) (Nat.add_le_add_right (small_source n) _)

end Word418

-- Module Lift
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Word418
open Exist418 Basin418

def readBits (u : Bits) : Word := fun j => u[j]?.getD false

theorem extend (u : Bits) (b : Bool) :
    readBits (u++[b]) = put (readBits u) u.length b := by
  funext j
  by_cases eq : j = u.length
  · subst j
    simp [readBits,put]
  by_cases lt : j < u.length
  · simp only [readBits,put,if_neg eq,List.getElem?_append_left lt]
  · have beyond : (u++[b]).length ≤ j := by simp; omega
    simp only [readBits,put,if_neg eq,List.getElem?_eq_none beyond,
      List.getElem?_eq_none (Nat.le_of_not_lt lt)]

theorem at_leaf (f : Formula) (u : Bits) (h : below u.length f) :
    checks f u = true ↔ model f (readBits u) := by
  simp only [checks,model,List.all_eq_true,litOK,List.any_eq_true,beq_iff_eq]
  constructor
  · intro t c hc
    obtain ⟨p,hp,e⟩ := t c hc
    exact ⟨p,hp,by simp [readBits,e]⟩
  · intro t c hc
    obtain ⟨p,hp,e⟩ := t c hc
    refine ⟨p,hp,?_⟩
    have s := h c hc p hp
    simp [readBits,s] at e
    simp [s,e]

/- Keep the false cofactor residual. It realizes the priority in the PR.
   Even a tied choice is deterministic. -/
def traceZero : Nat → Nat → Formula → Formula × List Formula
  | _, 0, f => (f,[])
  | k, r+1, f =>
    let t := traceZero (k+1) r f
    (advance k t.1,wing k false t.1 :: t.2)

def bitZero (c : Formula) (u : Bits) : Bool := !(valid c (readBits u))

def raiseZero : List Formula → Bits → Bits
  | [], u => u
  | c::s, u => raiseZero s (u++[bitZero c u])

theorem countZero (k r : Nat) (f : Formula) : (traceZero k r f).2.length = r := by
  induction r generalizing k with
  | zero => rfl
  | succ r ih => simp only [traceZero,List.length_cons,ih]

theorem rootZero (k r : Nat) (f : Formula) :
    (traceZero k (r+1) f).1 = (traceZero k r (advance (k+r) f)).1 := by
  induction r generalizing k with
  | zero => rfl
  | succ r ih =>
    change advance k (traceZero (k+1) (r+1) f).1 =
      advance k (traceZero (k+1) r (advance (k+(r+1)) f)).1
    rw [ih,show k+1+r = k+(r+1) by omega]

theorem same_projection (k r : Nat) (f : Formula) :
    (traceZero (2*k) r f).1 = stopAt k r f := by
  induction r generalizing f with
  | zero => rfl
  | succ r ih => rw [rootZero,ih,stopAt]

theorem zero_sender_lower (n : Nat) : 2^n ≤ (traceZero (2*n) n (selectors n)).1.length := by
  rw [same_projection]
  exact sender_lower n

def rawZero (k r : Nat) (f : Formula) (u : Bits) : Bits :=
  let t := traceZero k r f
  if valid t.1 (readBits u) then true :: encList spellF t.2 else [false]

def openZero (u : Bits) : Bits → Option (Option Bits)
  | [false] => some none
  | true::s =>
    match listD readF s with
    | some (rows,[]) => some (some (raiseZero rows u))
    | _ => none
  | _ => none

theorem intactZero (k r : Nat) (f : Formula) (u : Bits) :
    openZero u (rawZero k r f u) =
    some (if valid (traceZero k r f).1 (readBits u)
      then some (raiseZero (traceZero k r f).2 u) else none) := by
  have read (l : List Formula) : listD readF (encList spellF l) = some (l,[]) := by
    simpa using list_ok f_ok l []
  unfold rawZero
  dsimp only
  split <;> simp [openZero,read]

end Word418

-- Module Shield
set_option autoImplicit false
namespace Word418
open Exist418 Basin418

def suffixLit (p : Nat × Bool) := (p.1 + 1,p.2)
def shield (f : Formula) : Formula := f.map fun c => (0,true) :: c.map suffixLit

theorem weight_shift (c : Clause) :
    sizeC (c.map suffixLit) = sizeC c + c.length := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    unfold sizeC at *
    simp only [List.map_cons,List.sum_cons,List.length_cons,suffixLit] at *
    omega

theorem weight_shield (f : Formula) :
    unary (shield f) = unary f + (f.map List.length).sum + f.length := by
  induction f with
  | nil => rfl
  | cons c f ih =>
    have cost : sizeC ((0,true)::c.map suffixLit) = 1+sizeC (c.map suffixLit) := rfl
    change unary (((0,true)::c.map suffixLit)::shield f) = _
    rw [mass_cons,cost,weight_shift,ih,mass_cons,List.map_cons,List.sum_cons,List.length_cons]
    omega

theorem twice_input (f : Formula) : unary (shield f) ≤ 2*unary f := by
  have t : (f.map List.length).sum + f.length ≤ unary f := by
    induction f with
    | nil => simp
    | cons c f ih =>
      have b : c.length ≤ sizeC c := len_bound c
      rw [List.map_cons,List.sum_cons,List.length_cons,mass_cons]
      omega
  rw [weight_shield]
  omega

theorem shield_depth (f : Formula) : below (unary f + 1) (shield f) := by
  intro c hc p hp
  obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
  rcases List.mem_cons.mp hp with rfl|t
  · exact Nat.zero_lt_succ _
  · obtain ⟨q,hq,rfl⟩ := List.mem_map.mp t
    exact Nat.succ_lt_succ (bound_index _ _ hd _ hq)

theorem easy (f : Formula) (w : Bits) : checks (shield f) (true::w) = true := by
  apply List.all_eq_true.mpr
  intro c hc
  obtain ⟨d,_,rfl⟩ := List.mem_map.mp hc
  simp

theorem hard (f : Formula) (w : Bits) :
    checks (shield f) (false::w) = true ↔ checks f w = true := by
  simp [checks,shield,List.all_eq_true,List.any_eq_true,suffixLit]

end Word418

-- Module Link

set_option autoImplicit false
namespace Exist418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

theorem on_pr (f : Formula) : answer f = true ↔ satisfazivel f := finite_iff f

theorem bit_on_pr (f : Formula) : answer f = decideSAT f := by
  apply Bool.eq_iff_iff.mpr
  rw [on_pr]
  simp [decideSAT]

theorem encoding_size (f : Formula) :
    (codificaSoFormula f).length = unary f + 2 := by
  have hl (c : Clause) :
      (c.flatMap codificaLiteral).length = (c.map (fun p => p.1+1)).sum := by
    induction c with
    | nil => rfl
    | cons p c ih =>
      rw [List.flatMap_cons,List.length_append,ih,List.map_cons,List.sum_cons]
      simp [codificaLiteral]
  have hm : (f.flatMap codificaClausula).length = unary f := by
    induction f with
    | nil => rfl
    | cons c f ih =>
      rw [List.flatMap_cons,List.length_append,ih,unary_cons]
      simp [codificaClausula,hl,Nat.add_comm]
  simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits, hm]

end Exist418


-- Module Updated

/-!
# A morte do Nome e a ressurreição da Palavra (candidato, 15/12/2026)

Formulação do autor: o Nome morre no posto para tornar-se sinal relativo; a Palavra
ressuscita como integral da reconstrução do sinal. Em tipo, para TODA fórmula `f`:

* `tem f r u`: lidas as letras de `u`, ainda há `r` letras que completam um Nome. É o sinal
  que atravessa (a projeção `P(y)`).
* `a_morte_da_letra`: `tem f (r+1) u ↔ tem f r (u ++ [false]) ∨ tem f r (u ++ [true])`, isto
  é, `P(y) = F(0,y) ∨ F(1,y)`.
* `referencia f r u`: a letra reconstruída, `x* = ¬F(0,y)`.
  `★ a_ressurreicao_da_letra`: se o sinal passa, a letra reconstruída o conserva.
* `ergue f r u`: a reconstrução das `r` letras, uma referência por letra.
  `★ a_palavra_ressuscita`: se `tem f r u`, a palavra erguida passa na verificação.
  `a_identidade_atravessa_uma_vez`: a palavra erguida é `u` seguida de exatamente `r` letras.
* O posto: `onde_as_faces_diferem_o_ocupante_e_a_referencia`,
  `onde_as_faces_coincidem_qualquer_ocupacao_serve`,
  `★ toda_regra_que_conserva_o_sinal_e_a_referencia` (o ocupante do posto é função das
  sobreviventes, forçado onde as faces não vivem juntas).
* A estrela: `o_nada_da_diferenca_comporta_dois` (diferença nula em `(0,0)` e em `(1,1)`,
  com estrelas distintas), `a_estrela_e_a_coincidencia_afirmada`.

O que NÃO está aqui: o custo de cada referência. Cada `referencia` é uma decisão sobre o
resto; são `r` ressurreições, e o preço está em calcular as referências, não em contá-las.
A leitura do colapso físico não é tipada. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

local notation "Fm" => List (List (ℕ × Bool))

/-- O sinal que atravessa: lidas as letras de `u`, restam `r` que completam um Nome. -/
def tem (f : Fm) (r : ℕ) (u : List Bool) : Prop :=
  ∃ v : List Bool, v.length = r ∧ verificaNaFita f (u ++ v) = true

theorem tem_zero (f : Fm) (u : List Bool) : tem f 0 u ↔ verificaNaFita f u = true := by
  constructor
  · rintro ⟨v, hv, h⟩
    rw [List.eq_nil_of_length_eq_zero hv, List.append_nil] at h
    exact h
  · intro h
    exact ⟨[], rfl, by rw [List.append_nil]; exact h⟩

/-- A morte da letra: o sinal é a disjunção das duas faces. -/
theorem a_morte_da_letra (f : Fm) (r : ℕ) (u : List Bool) :
    tem f (r + 1) u ↔ tem f r (u ++ [false]) ∨ tem f r (u ++ [true]) := by
  constructor
  · rintro ⟨v, hv, h⟩
    cases v with
    | nil => exact absurd hv (Nat.succ_ne_zero r).symm
    | cons b v' =>
        have hv' : v'.length = r := Nat.succ.inj hv
        have h' : verificaNaFita f ((u ++ [b]) ++ v') = true := by
          rw [List.append_assoc]
          exact h
        cases b with
        | false => exact Or.inl ⟨v', hv', h'⟩
        | true => exact Or.inr ⟨v', hv', h'⟩
  · rintro (⟨v, hv, h⟩ | ⟨v, hv, h⟩)
    · rw [List.append_assoc] at h
      exact ⟨false :: v, congrArg Nat.succ hv, h⟩
    · rw [List.append_assoc] at h
      exact ⟨true :: v, congrArg Nat.succ hv, h⟩

open Classical in
/-- A referência: a letra reconstruída, `x* = ¬F(0,y)`. -/
noncomputable def referencia (f : Fm) (r : ℕ) (u : List Bool) : Bool :=
  if tem f r (u ++ [false]) then false else true

theorem referencia_pos (f : Fm) (r : ℕ) (u : List Bool) (h : tem f r (u ++ [false])) :
    referencia f r u = false := by
  unfold referencia
  exact if_pos h

theorem referencia_neg (f : Fm) (r : ℕ) (u : List Bool) (h : ¬ tem f r (u ++ [false])) :
    referencia f r u = true := by
  unfold referencia
  exact if_neg h

/-- ★ A ressurreição da letra: se o sinal passa, a letra reconstruída o conserva. -/
theorem a_ressurreicao_da_letra (f : Fm) (r : ℕ) (u : List Bool) (h : tem f (r + 1) u) :
    tem f r (u ++ [referencia f r u]) := by
  by_cases h0 : tem f r (u ++ [false])
  · rw [referencia_pos f r u h0]
    exact h0
  · rw [referencia_neg f r u h0]
    rcases (a_morte_da_letra f r u).mp h with h1 | h1
    · exact absurd h1 h0
    · exact h1

/-- A reconstrução das `r` letras, uma referência por letra. -/
noncomputable def ergue (f : Fm) : ℕ → List Bool → List Bool
  | 0, u => u
  | r + 1, u => ergue f r (u ++ [referencia f r u])

/-- ★ A Palavra ressuscita: se o sinal passa, a palavra erguida passa na verificação. -/
theorem a_palavra_ressuscita (f : Fm) :
    ∀ (r : ℕ) (u : List Bool), tem f r u → verificaNaFita f (ergue f r u) = true
  | 0, u, h => (tem_zero f u).mp h
  | r + 1, u, h =>
      a_palavra_ressuscita f r (u ++ [referencia f r u]) (a_ressurreicao_da_letra f r u h)

/-- A identidade atravessa uma vez: a palavra erguida é `u` seguida de exatamente `r`
letras, uma por referência. -/
theorem a_identidade_atravessa_uma_vez (f : Fm) :
    ∀ (r : ℕ) (u : List Bool), ∃ v : List Bool, ergue f r u = u ++ v ∧ v.length = r
  | 0, u => ⟨[], (List.append_nil u).symm, rfl⟩
  | r + 1, u => by
      obtain ⟨v, e, hl⟩ := a_identidade_atravessa_uma_vez f r (u ++ [referencia f r u])
      refine ⟨referencia f r u :: v, ?_, congrArg Nat.succ hl⟩
      show ergue f r (u ++ [referencia f r u]) = u ++ referencia f r u :: v
      rw [e, List.append_assoc]
      rfl

/-- Do Nome inteiro: se há Nome de `n` letras, as `n` ressurreições o escrevem. -/
theorem do_sinal_ao_nome (f : Fm) (n : ℕ) (h : tem f n []) :
    verificaNaFita f (ergue f n []) = true ∧ (ergue f n []).length = n := by
  refine ⟨a_palavra_ressuscita f n [] h, ?_⟩
  obtain ⟨v, e, hl⟩ := a_identidade_atravessa_uma_vez f n []
  rw [e, List.nil_append]
  exact hl

/-! ## O posto só guarda sinal relativo -/

/-- Onde as faces diferem, o ocupante do posto é forçado: é a referência. -/
theorem onde_as_faces_diferem_o_ocupante_e_a_referencia (f : Fm) (r : ℕ) (u : List Bool)
    (b : Bool) (h : tem f r (u ++ [b])) (hn : ¬ tem f r (u ++ [!b])) :
    referencia f r u = b := by
  cases b with
  | false => exact referencia_pos f r u h
  | true => exact referencia_neg f r u hn

/-- Onde as faces coincidem e vivem, qualquer ocupação serve. -/
theorem onde_as_faces_coincidem_qualquer_ocupacao_serve (f : Fm) (r : ℕ) (u : List Bool)
    (h0 : tem f r (u ++ [false])) (h1 : tem f r (u ++ [true])) :
    ∀ b : Bool, tem f r (u ++ [b]) := by
  intro b
  cases b with
  | false => exact h0
  | true => exact h1

/-- ★ O ocupante do posto é relativo: toda regra que conserva o sinal é função das letras
sobreviventes e coincide com a referência onde as duas faces não vivem juntas. -/
theorem toda_regra_que_conserva_o_sinal_e_a_referencia (f : Fm) (r : ℕ)
    (ρ : List Bool → Bool) (hρ : ∀ u, tem f (r + 1) u → tem f r (u ++ [ρ u]))
    (u : List Bool) (h : tem f (r + 1) u)
    (hnd : ¬ (tem f r (u ++ [false]) ∧ tem f r (u ++ [true]))) :
    ρ u = referencia f r u := by
  have h1 := hρ u h
  have h2 := a_ressurreicao_da_letra f r u h
  cases hr : ρ u with
  | false =>
      cases hx : referencia f r u with
      | false => rfl
      | true =>
          rw [hr] at h1
          rw [hx] at h2
          exact absurd ⟨h1, h2⟩ hnd
  | true =>
      cases hx : referencia f r u with
      | false =>
          rw [hr] at h1
          rw [hx] at h2
          exact absurd ⟨h2, h1⟩ hnd
      | true => rfl

/-! ## A estrela -/

/-- O nada da diferença comporta `(0,0)` e `(1,1)`; a estrela os distingue. -/
theorem o_nada_da_diferenca_comporta_dois :
    (false ^^ false) = (true ^^ true) ∧ (false && false) ≠ (true && true) := by decide

/-- A estrela é a coincidência afirmada: as faces coincidem e a face é 1. -/
theorem a_estrela_e_a_coincidencia_afirmada :
    ∀ a b : Bool, (a && b) = true ↔ ((a ^^ b) = false ∧ a = true) := by decide

end TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

-- Module Choice
/- The priority of false is part of the specification. The cheaper-wing
   scheme above gives a witness but need not break ties the same way.
   No decision oracle or classical choice is used in the decoder. -/
set_option autoImplicit false
set_option maxHeartbeats 2800000

namespace Word418
open Exist418 Basin418 TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

theorem prefix_bound (f : Formula) (u : Bits) (r : Nat)
    (h : below (u.length+(r+1)) f) (b : Bool) :
    below ((u++[b]).length+r) f := by
  rw [List.length_append,List.length_singleton,show u.length+1+r = u.length+(r+1) by omega]
  exact h

theorem meaning (f : Formula) (r : Nat) (u : Bits) (h : below (u.length+r) f) :
    tem f r u ↔ model (traceZero u.length r f).1 (readBits u) := by
  induction r generalizing u with
  | zero =>
    rw [tem_zero]
    exact at_leaf f u h
  | succ r ih =>
    rw [a_morte_da_letra,ih _ (prefix_bound f u r h false),ih _ (prefix_bound f u r h true)]
    simp only [List.length_append,List.length_singleton,extend,traceZero,advance,compact_ok,image_ok]

theorem reference_exact (f : Formula) (r : Nat) (u : Bits) (h : below (u.length+(r+1)) f)
    (t : tem f (r+1) u) :
    bitZero (wing u.length false (traceZero (u.length+1) r f).1) u = referencia f r u := by
  let g := (traceZero (u.length+1) r f).1
  have step (b : Bool) : tem f r (u++[b]) ↔
      model (freeAt u.length g) (readBits u) ∧ model (wing u.length b g) (readBits u) := by
    rw [meaning _ _ _ (prefix_bound f u r h b),extend,List.length_append,List.length_singleton,split_at]
  have common : model (freeAt u.length g) (readBits u) := by
    rcases (a_morte_da_letra f r u).mp t with e|e
    · exact ((step false).mp e).1
    · exact ((step true).mp e).1
  have iff0 : tem f r (u++[false]) ↔ valid (wing u.length false g) (readBits u) = true := by
    rw [step,valid_iff,and_iff_right common]
  change (!valid (wing u.length false g) (readBits u)) = _
  by_cases bit : tem f r (u++[false])
  · rw [referencia_pos f r u bit,iff0.mp bit]; rfl
  · have neg := Bool.eq_false_iff.mpr (mt iff0.mpr bit)
    rw [referencia_neg f r u bit,neg]; rfl

theorem same_word (f : Formula) (r : Nat) (u : Bits) (h : below (u.length+r) f)
    (t : tem f r u) :
    raiseZero (traceZero u.length r f).2 u = ergue f r u := by
  induction r generalizing u with
  | zero => rfl
  | succ r ih =>
    rw [traceZero,raiseZero,reference_exact f r u h t,ergue]
    have a := ih _ (prefix_bound f u r h _) (a_ressurreicao_da_letra f r u t)
    rw [List.length_append,List.length_singleton] at a
    exact a

theorem pr_packet (f : Formula) (r : Nat) (u : Bits) (h : below (u.length+r) f) :
    let b := openZero u (rawZero u.length r f u)
    (b = some none ↔ ¬ tem f r u) ∧
    (tem f r u → b = some (some (ergue f r u)) ∧ verificaNaFita f (ergue f r u) = true) := by
  have iffT := (meaning f r u h).trans (valid_iff _ _).symm
  dsimp only
  rw [intactZero]
  by_cases t : tem f r u
  · rw [if_pos (iffT.mp t),same_word f r u h t]
    simp [t,a_palavra_ressuscita f r u t]
  · rw [if_neg (mt iffT.mpr t)]
    simp [t]

theorem tem_all (f : Formula) : tem f (unary f) [] ↔ finiteSAT f := by
  constructor
  · rintro ⟨w,_,a⟩
    exact ⟨w,a⟩
  · intro e
    obtain ⟨x,hx⟩ := (name_iff f).mp e
    exact ⟨spell (unary f) x, by simp [spell],spelling _ _ _ (bound_index f) hx⟩

def encodePR (f : Formula) := rawZero 0 (unary f) f []

theorem all_pr (f : Formula) :
    (openZero [] (encodePR f) = some none ↔ ¬ satisfazivel f) ∧
    (satisfazivel f →
      openZero [] (encodePR f) = some (some (ergue f (unary f) [])) ∧
      verificaNaFita f (ergue f (unary f) []) = true) := by
  have a := pr_packet f (unary f) [] (by simpa using (show below (unary f) f from bound_index f))
  have b : tem f (unary f) [] ↔ satisfazivel f := (tem_all f).trans ((finite_iff f).symm.trans (on_pr f))
  simp only [b] at a
  exact a


/- Every shielded formula has an explicit completion on the true branch.
   Deciding whether the other branch is also alive recovers arbitrary SAT. -/
theorem shield_right (f : Formula) : tem (shield f) (unary f) [true] :=
  ⟨List.replicate (unary f) false,List.length_replicate, easy f _⟩

theorem shield_lives (f : Formula) : tem (shield f) (unary f+1) [] :=
  (a_morte_da_letra _ _ _).mpr (Or.inr (shield_right f))

theorem shield_left (f : Formula) : tem (shield f) (unary f) [false] ↔ satisfazivel f := by
  have eqv : tem f (unary f) [] ↔ satisfazivel f :=
    (tem_all f).trans ((finite_iff f).symm.trans (on_pr f))
  rw [← eqv]
  constructor
  · rintro ⟨v,h,t⟩
    exact ⟨v,h,(hard f v).mp t⟩
  · rintro ⟨v,h,t⟩
    exact ⟨v,h,(hard f v).mpr t⟩

theorem tie_is_sat (f : Formula) :
    (tem (shield f) (unary f) [false] ∧ tem (shield f) (unary f) [true]) ↔
    satisfazivel f := by
  rw [and_iff_left (shield_right f),shield_left]

theorem first_is_sat (f : Formula) :
    referencia (shield f) (unary f) [] = false ↔ satisfazivel f := by
  by_cases a : tem (shield f) (unary f) [false]
  · exact iff_of_true (referencia_pos _ _ _ a) ((shield_left f).mp a)
  · have b := onde_as_faces_diferem_o_ocupante_e_a_referencia
      (shield f) (unary f) [] true (shield_right f) a
    rw [b]
    exact iff_of_false (by decide) (mt (shield_left f).mpr a)

theorem any_bit_on_tie (f : Formula) (a : satisfazivel f) (b : Bool) :
    tem (shield f) (unary f) [b] :=
  onde_as_faces_coincidem_qualquer_ocupacao_serve
    (shield f) (unary f) [] ((shield_left f).mpr a) (shield_right f) b

def firstBit (f : Formula) :=
  bitZero (wing 0 false (traceZero 1 (unary f) (shield f)).1) []

theorem executable_first (f : Formula) :
    firstBit f = false ↔ satisfazivel f := by
  have h : below (([] : Bits).length + (unary f + 1)) (shield f) := by
    simpa using shield_depth f
  exact (iff_of_eq (congrArg (fun b => b = false)
    (reference_exact _ _ [] h (shield_lives f)))).trans (first_is_sat f)

theorem bounded_reduction (f : Formula) :
    (codificaSoFormula (shield f)).length ≤ 2*(codificaSoFormula f).length ∧
    tem (shield f) (unary f+1) [] ∧
    (firstBit f = false ↔ satisfazivel f) := by
  refine ⟨?_,shield_lives f,executable_first f⟩
  rw [encoding_size,encoding_size]
  have q := twice_input f
  omega

/- A policy only owes a viable branch on live prefixes.
   No obligation to identify ties or to report failure on a dead prefix. -/
abbrev Policy := Formula → Nat → Bits → Bool
def keeps (p : Policy) := ∀ f r u, tem f (r+1) u → tem f r (u ++ [p f r u])

def buildWord (p : Policy) (f : Formula) : Nat → Bits → Bits
  | 0,u => u
  | r+1,u => buildWord p f r (u++[p f r u])

theorem must_agree (p : Policy) (hp : keeps p) (f : Formula) (r : Nat) (u : Bits)
    (t : tem f (r+1) u) (a : ¬ (tem f r (u++[false]) ∧ tem f r (u++[true]))) :
    p f r u = referencia f r u :=
  toda_regra_que_conserva_o_sinal_e_a_referencia f r (p f r) (hp f r) u t a

theorem policy_sound (p : Policy) (hp : keeps p) (f : Formula) (r : Nat) (u : Bits)
    (t : tem f r u) : verificaNaFita f (buildWord p f r u) = true := by
  induction r generalizing u with
  | zero => exact (tem_zero f u).mp t
  | succ r ih => exact ih _ (hp _ _ _ t)

theorem policy_decides (p : Policy) (hp : keeps p) (f : Formula) :
    verificaNaFita f (buildWord p f (unary f) []) = true ↔ satisfazivel f := by
  have a : finiteSAT f ↔ satisfazivel f := (finite_iff f).symm.trans (on_pr f)
  exact ⟨fun t => a.mp ⟨buildWord p f (unary f) [],t⟩,fun t => policy_sound p hp f _ _ ((tem_all f).mpr (a.mpr t))⟩

end Word418


-- Module Relay

/-!
# O meio entre os triângulos abertos (candidato, 15/12/2026)

Um meio é uma lista `S` de letras. Ocupá-lo é escolher uma face para cada letra (`ocup S`,
`2 ^ |S|` ocupações). Ocupado o meio por `τ`, a fórmula se reduz (`reduz τ f`: saem as
cláusulas já cumpridas e as faces negadas) e as faces ocupadas ficam inscritas como cláusulas
de um lado (`comMeio τ f`).

* `no_meio_ocupado_as_leituras_coincidem`: para a palavra que concorda com `τ`, ler `f` e ler
  `reduz τ f` é o mesmo.
* `com_o_meio`: `comMeio τ f` tem Nome ⇔ `f` tem Nome que concorda com `τ`.
* `as_ocupacoes_sao_duas_a_s`: `(ocup S).length = 2 ^ S.length`.
* `a_decisao_pelo_meio`: `f` tem Nome ⇔ alguma ocupação do meio deixa fórmula com Nome.
* `★ o_meio_que_abre_os_triangulos`: se toda ocupação do meio deixa só cláusulas de até dois
  lados, então `f` não tem Nome ⇔ em cada uma das `2 ^ |S|` ocupações a cláusula vazia está
  na sucessão de largura 2 de número `|g| + (2n+1)² + 1` (`g = comMeio τ f`).

O que NÃO está aqui: que exista meio pequeno; a medida pela cauda projetada (restos distintos
no corte), que pode ser muito menor que `2 ^ |S|`. O prazo conta sucessões, não passos de
fita. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OMeioEntreOsTriangulos

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.ODoisLadosEmPrazo

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- A palavra `w` concorda com a ocupação `τ`. -/
def concorda (w : List Bool) (τ : Cl) : Prop := ∀ p ∈ τ, w[p.1]? = some p.2

/-- A fórmula com o meio ocupado por `τ`. -/
def reduz (τ : Cl) (f : Fm) : Fm :=
  (f.filter fun C => !(C.any fun p => decide (p ∈ τ))).map fun C =>
    C.filter fun p => !decide ((p.1, !p.2) ∈ τ)

/-- A redução mais as faces ocupadas, inscritas como cláusulas de um lado. -/
def comMeio (τ : Cl) (f : Fm) : Fm := reduz τ f ++ τ.map fun p => [p]

/-- As ocupações do meio `S`. -/
def ocup : List ℕ → List Cl
  | [] => [[]]
  | i :: S => ((ocup S).map fun τ => (i, true) :: τ) ++ ((ocup S).map fun τ => (i, false) :: τ)

theorem as_ocupacoes_sao_duas_a_s : ∀ S : List ℕ, (ocup S).length = 2 ^ S.length
  | [] => rfl
  | i :: S => by
      show (((ocup S).map fun τ => (i, true) :: τ) ++
        ((ocup S).map fun τ => (i, false) :: τ)).length = 2 ^ (S.length + 1)
      rw [List.length_append, List.length_map, List.length_map, as_ocupacoes_sao_duas_a_s S,
        Nat.pow_succ]
      omega

theorem as_letras_da_ocupacao : ∀ S : List ℕ, ∀ τ ∈ ocup S, ∀ p ∈ τ, p.1 ∈ S
  | [] => by
      intro τ hτ p hp
      rw [List.mem_singleton.mp hτ] at hp
      cases hp
  | i :: S => by
      intro τ hτ p hp
      have hτ' : τ ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
          ((ocup S).map fun τ => (i, false) :: τ) := hτ
      rcases List.mem_append.mp hτ' with h | h
      · obtain ⟨τ0, h0, rfl⟩ := List.mem_map.mp h
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact List.mem_cons_self
        · exact List.mem_cons_of_mem _ (as_letras_da_ocupacao S τ0 h0 p hp')
      · obtain ⟨τ0, h0, rfl⟩ := List.mem_map.mp h
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact List.mem_cons_self
        · exact List.mem_cons_of_mem _ (as_letras_da_ocupacao S τ0 h0 p hp')

/-- Toda palavra longa o bastante concorda com uma ocupação. -/
theorem ha_ocupacao (w : List Bool) :
    ∀ S : List ℕ, (∀ i ∈ S, i < w.length) → ∃ τ, τ ∈ ocup S ∧ concorda w τ
  | [], _ => ⟨[], List.mem_singleton.mpr rfl, fun p hp => by cases hp⟩
  | i :: S, hS => by
      obtain ⟨τ', hτ', hc⟩ := ha_ocupacao w S (fun j hj => hS j (List.mem_cons_of_mem _ hj))
      obtain ⟨b, hb⟩ : ∃ b, w[i]? = some b :=
        ⟨_, List.getElem?_eq_getElem (hS i List.mem_cons_self)⟩
      refine ⟨(i, b) :: τ', ?_, ?_⟩
      · cases b with
        | true =>
            have h : ((i, true) :: τ') ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
                ((ocup S).map fun τ => (i, false) :: τ) :=
              List.mem_append_left _ (List.mem_map.mpr ⟨τ', hτ', rfl⟩)
            exact h
        | false =>
            have h : ((i, false) :: τ') ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
                ((ocup S).map fun τ => (i, false) :: τ) :=
              List.mem_append_right _ (List.mem_map.mpr ⟨τ', hτ', rfl⟩)
            exact h
      · intro p hp
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact hb
        · exact hc p hp'

theorem nao_as_duas_faces (w : List Bool) (i : ℕ) (b : Bool) (h1 : w[i]? = some b)
    (h2 : w[i]? = some (!b)) : False := by
  rw [h1] at h2
  have e : b = !b := Option.some.inj h2
  revert e
  cases b <;> intro e <;> cases e

/-- ★ No meio ocupado as leituras coincidem. -/
theorem no_meio_ocupado_as_leituras_coincidem (τ : Cl) (f : Fm) (w : List Bool)
    (hc : concorda w τ) :
    verificaNaFita f w = true ↔ verificaNaFita (reduz τ f) w = true := by
  constructor
  · intro h
    refine (ver_sse _ w).mpr ?_
    intro C' hC'
    obtain ⟨C, hCf, rfl⟩ := List.mem_map.mp hC'
    have hC := (List.mem_filter.mp hCf).1
    obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w C ((ver_sse f w).mp h C hC)
    have hn : (q.1, !q.2) ∉ τ := fun hm =>
      nao_as_duas_faces w q.1 q.2 hqw (hc (q.1, !q.2) hm)
    refine cumpre_de_letra w _ q (List.mem_filter.mpr ⟨hq, ?_⟩) hqw
    rw [decide_eq_false hn]
    rfl
  · intro h
    refine (ver_sse f w).mpr ?_
    intro C hC
    cases hany : C.any (fun p => decide (p ∈ τ)) with
    | true =>
        obtain ⟨p, hp, hpt⟩ := List.any_eq_true.mp hany
        exact cumpre_de_letra w C p hp (hc p (of_decide_eq_true hpt))
    | false =>
        have hm : (C.filter fun p => !decide ((p.1, !p.2) ∈ τ)) ∈ reduz τ f :=
          List.mem_map.mpr ⟨C, List.mem_filter.mpr ⟨hC, by rw [hany]; rfl⟩, rfl⟩
        obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w _ ((ver_sse _ w).mp h _ hm)
        exact cumpre_de_letra w C q (List.mem_filter.mp hq).1 hqw

/-- A fórmula com o meio tem Nome ⇔ a fórmula tem Nome que concorda com o meio. -/
theorem com_o_meio (τ : Cl) (f : Fm) :
    satisfazivel (comMeio τ f) ↔ ∃ w, concorda w τ ∧ verificaNaFita f w = true := by
  constructor
  · rintro ⟨w, hw⟩
    have hall := (ver_sse _ w).mp hw
    have hc : concorda w τ := by
      intro p hp
      have hm : [p] ∈ comMeio τ f :=
        List.mem_append_right _ (List.mem_map.mpr ⟨p, hp, rfl⟩)
      obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w [p] (hall [p] hm)
      rw [List.mem_singleton.mp hq] at hqw
      exact hqw
    have hr : verificaNaFita (reduz τ f) w = true :=
      (ver_sse _ w).mpr (fun C hC => hall C (List.mem_append_left _ hC))
    exact ⟨w, hc, (no_meio_ocupado_as_leituras_coincidem τ f w hc).mpr hr⟩
  · rintro ⟨w, hc, hv⟩
    refine ⟨w, (ver_sse _ w).mpr ?_⟩
    intro C hC
    have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
    rcases List.mem_append.mp hC' with h | h
    · exact (ver_sse _ w).mp ((no_meio_ocupado_as_leituras_coincidem τ f w hc).mp hv) C h
    · obtain ⟨p, hp, rfl⟩ := List.mem_map.mp h
      exact cumpre_de_letra w [p] p List.mem_cons_self (hc p hp)

theorem a_letra_fica (w l : List Bool) (i : ℕ) (b : Bool) (h : w[i]? = some b) :
    (w ++ l)[i]? = some b := by
  have hlt : i < w.length := by
    by_contra hcn
    rw [List.getElem?_eq_none (Nat.le_of_not_lt hcn)] at h
    cases h
  rw [List.getElem?_append_left hlt]
  exact h

theorem a_palavra_alongada_ainda_le (f : Fm) (w l : List Bool)
    (h : verificaNaFita f w = true) : verificaNaFita f (w ++ l) = true := by
  refine (ver_sse f _).mpr ?_
  intro C hC
  obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w C ((ver_sse f w).mp h C hC)
  exact cumpre_de_letra _ C q hq (a_letra_fica w l q.1 q.2 hqw)

/-- A decisão pelo meio. -/
theorem a_decisao_pelo_meio (n : ℕ) (S : List ℕ) (f : Fm) (hS : ∀ i ∈ S, i < n) :
    satisfazivel f ↔ ∃ τ, τ ∈ ocup S ∧ satisfazivel (comMeio τ f) := by
  constructor
  · rintro ⟨w, hw⟩
    have hw' := a_palavra_alongada_ainda_le f w (List.replicate n false) hw
    have hlen : ∀ i ∈ S, i < (w ++ List.replicate n false).length := by
      intro i hi
      have := hS i hi
      rw [List.length_append, List.length_replicate]
      omega
    obtain ⟨τ, hτ, hc⟩ := ha_ocupacao _ S hlen
    exact ⟨τ, hτ, (com_o_meio τ f).mpr ⟨_, hc, hw'⟩⟩
  · rintro ⟨τ, _, hs⟩
    obtain ⟨w, _, hv⟩ := (com_o_meio τ f).mp hs
    exact ⟨w, hv⟩

theorem as_letras_da_reducao (τ : Cl) (f : Fm) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : ∀ C ∈ reduz τ f, ∀ p ∈ C, p.1 < n := by
  intro C' hC' p hp
  obtain ⟨C, hCf, rfl⟩ := List.mem_map.mp hC'
  exact hlim C (List.mem_filter.mp hCf).1 p (List.mem_filter.mp hp).1

/-- ★ O meio que abre os triângulos. -/
theorem o_meio_que_abre_os_triangulos (n : ℕ) (S : List ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hS : ∀ i ∈ S, i < n)
    (hab : ∀ τ ∈ ocup S, ∀ C ∈ reduz τ f, C.length ≤ 2) :
    ¬ satisfazivel f ↔ ∀ τ ∈ ocup S,
      ([] : Cl) ∈ sucK 2 n ((comMeio τ f).length + (2 * n + 1) ^ 2 + 1) (comMeio τ f) := by
  have tri : ∀ τ ∈ ocup S,
      (([] : Cl) ∈ sucK 2 n ((comMeio τ f).length + (2 * n + 1) ^ 2 + 1) (comMeio τ f) ↔
        ¬ satisfazivel (comMeio τ f)) := by
    intro τ hτ
    apply o_triangulo_aberto_em_prazo_contado n (comMeio τ f)
    · intro C hC p hp
      have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
      rcases List.mem_append.mp hC' with h | h
      · exact as_letras_da_reducao τ f n hlim C h p hp
      · obtain ⟨q, hq, rfl⟩ := List.mem_map.mp h
        rw [List.mem_singleton.mp hp]
        exact hS q.1 (as_letras_da_ocupacao S τ hτ q hq)
    · intro C hC
      have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
      rcases List.mem_append.mp hC' with h | h
      · exact hab τ hτ C h
      · obtain ⟨q, _, rfl⟩ := List.mem_map.mp h
        exact Nat.le_succ 1
  have hC := a_decisao_pelo_meio n S f hS
  constructor
  · intro h τ hτ
    exact (tri τ hτ).mpr (fun hs => h (hC.mpr ⟨τ, hτ, hs⟩))
  · intro h hs
    obtain ⟨τ, hτ, hs'⟩ := hC.mp hs
    exact (tri τ hτ).mp (h τ hτ) hs'

end TGLExt.OMeioEntreOsTriangulos


/-!
# O peso e o gradiente negativo (candidato, 15/12/2026)

A morte da letra `i` (`morre i f`) tira da fórmula as cláusulas em que a letra aparece e
inscreve todas as setas entre as que a afirmam e as que a negam. O peso é contado de três
modos: `f.length` (cláusulas brutas), `peso f` (cláusulas depois de enxugar: sem
tautologia, sem repetida, sem subsumida) e `pesoL f` (lados depois de enxugar).

* `a_morte_guarda_o_sinal`: toda palavra que passa em `f` passa em `morre i f`.
* `semDescida`: 12 letras, 24 cláusulas de três lados. `sem_descida_tem_nome`: a palavra
  toda afirmada passa. `sem_descida_esta_enxuta`. `★ em_sem_descida_toda_morte_sobe_o_peso`:
  para toda letra, a morte sobe o peso nas três contagens.
* `★ ha_nome_onde_toda_morte_sobe_o_peso`: é falso que «toda morte sobe o peso» implique
  «não há Nome».

O que NÃO está aqui: a recíproca semântica da morte (reerguer a letra em `morre i f`); o
teorema da descida (relógio polinomial quando sempre há letra que não sobe o peso); família
geral em `n`. As contagens são por decisão no núcleo, sem `native_decide`. `AFronteira` segue
`[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

namespace TGLExt.OPesoEOGradienteNegativo

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- A morte da letra `i`. -/
def morre (i : ℕ) (f : Fm) : Fm :=
  (f.filter fun C => !(C.any fun p => p.1 == i)) ++
    (f.filter fun C => decide ((i, true) ∈ C)).flatMap fun C =>
      (f.filter fun D => decide ((i, false) ∈ D)).map fun D => resolvente i C D

/-- A morte guarda o sinal. -/
theorem a_morte_guarda_o_sinal (i : ℕ) (f : Fm) (w : List Bool)
    (h : verificaNaFita f w = true) : verificaNaFita (morre i f) w = true := by
  have hall := (ver_sse f w).mp h
  refine (ver_sse _ w).mpr ?_
  intro E hE
  have hE' : E ∈ (f.filter fun C => !(C.any fun p => p.1 == i)) ++
      (f.filter fun C => decide ((i, true) ∈ C)).flatMap (fun C =>
        (f.filter fun D => decide ((i, false) ∈ D)).map fun D => resolvente i C D) := hE
  rcases List.mem_append.mp hE' with h1 | h1
  · exact hall E (List.mem_filter.mp h1).1
  · obtain ⟨C, hC, h2⟩ := List.mem_flatMap.mp h1
    obtain ⟨D, hD, rfl⟩ := List.mem_map.mp h2
    exact o_resolvente_e_consequencia w i C D (hall C (List.mem_filter.mp hC).1)
      (hall D (List.mem_filter.mp hD).1)

/-- Cláusula com as duas faces de uma letra. -/
def taut (C : Cl) : Bool := C.any fun p => decide ((p.1, !p.2) ∈ C)

/-- `C` está contida em `D`. -/
def sub (C D : Cl) : Bool := C.all fun p => decide (p ∈ D)

/-- Enxugar: sem tautologia, sem repetida, sem subsumida. -/
def enxuga (g : Fm) : Fm :=
  g.foldr (fun C acc =>
    if (taut C || acc.any fun E => sub E C) = true then acc
    else C :: acc.filter fun E => !sub C E) []

def peso (g : Fm) : ℕ := (enxuga g).length

def pesoL (g : Fm) : ℕ := ((enxuga g).map List.length).sum

/-- Doze letras, vinte e quatro cláusulas de três lados. -/
def semDescida : Fm :=
  [[(1, true), (7, true), (10, false)],
   [(5, false), (7, true), (10, false)],
   [(1, true), (5, false), (10, true)],
   [(1, false), (3, true), (4, false)],
   [(5, true), (6, true), (11, false)],
   [(4, false), (5, false), (6, true)],
   [(2, true), (4, true), (9, false)],
   [(0, true), (7, false), (10, false)],
   [(7, false), (8, true), (9, true)],
   [(8, false), (9, true), (11, false)],
   [(0, true), (1, false), (11, true)],
   [(0, false), (8, false), (11, true)],
   [(6, false), (8, true), (9, true)],
   [(4, true), (6, false), (8, false)],
   [(1, true), (2, false), (5, true)],
   [(0, false), (6, true), (7, false)],
   [(7, true), (9, false), (11, true)],
   [(4, false), (9, false), (10, true)],
   [(2, true), (6, false), (10, true)],
   [(2, false), (3, false), (8, true)],
   [(3, true), (5, true), (11, false)],
   [(0, false), (2, true), (3, false)],
   [(0, true), (2, false), (3, true)],
   [(1, false), (3, false), (4, true)]]

theorem sem_descida_tem_nome :
    verificaNaFita semDescida (List.replicate 12 true) = true := by
  decide +kernel

theorem sem_descida_esta_enxuta : enxuga semDescida = semDescida := by
  decide +kernel

/-- ★ Em `semDescida` toda morte sobe o peso, nas três contagens. -/
theorem em_sem_descida_toda_morte_sobe_o_peso :
    ∀ i, i < 12 →
      semDescida.length < (morre i semDescida).length ∧
      peso semDescida < peso (morre i semDescida) ∧
      pesoL semDescida < pesoL (morre i semDescida) := by
  decide +kernel

/-- ★ Há Nome onde toda morte sobe o peso. -/
theorem ha_nome_onde_toda_morte_sobe_o_peso :
    ¬ ∀ (n : ℕ) (f : Fm), (∀ i, i < n → peso f < peso (morre i f)) → ¬ satisfazivel f := by
  intro h
  exact h 12 semDescida (fun i hi => (em_sem_descida_toda_morte_sobe_o_peso i hi).2.1)
    ⟨List.replicate 12 true, sem_descida_tem_nome⟩

end TGLExt.OPesoEOGradienteNegativo


/-!
# A máquina é o transporte do desenho (candidato, 15/12/2026)

Palavras do autor: «A máquina é o transporte do desenho».

Um transporte de `f` a `g` leva o desenho `f` ao desenho `g` conservando o sentido, e traz
consigo a regra que ergue de volta a palavra (`ergue`).

* `Transporte f g`, `Transporte.refl`, `Transporte.comp` (transportes se compõem, e a
  ressurreição se compõe na ordem inversa).
* `o_transporte_guarda_o_sentido`.
* `★ chegando_ao_vazio_a_palavra_ressuscita`: se a cadeia termina no desenho vazio, a palavra
  erguida passa na verificação da fórmula original.
* `★ chegando_a_vazia_nao_ha_nome`: se termina num desenho com a cláusula vazia, não há Nome.
* Instâncias: `daSeta` (inscrever uma seta), `doPasso` (uma sucessão do fecho truncado),
  `daNominacao` (dar Nome novo a uma cláusula: a letra `n`, nova, com `n ↔ D`; a palavra
  original ressuscita sem tocar nas letras antigas).
* `ha_palavra_justa`: fórmula com Nome sobre `n` letras tem Nome de exatamente `n` letras.
* `relogio`: a soma dos pesos dos desenhos da cadeia; `o_relogio_cabe`.

O que NÃO está aqui: a morte da letra como transporte (falta reerguer a letra em `morre`);
cota para alguma cadeia geral; ganho provado da nominação (a família dos pombos é obra longa
e não está feita). `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OTransporteDoDesenho

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OMeioEntreOsTriangulos

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- Um transporte do desenho `f` ao desenho `g`. -/
structure Transporte (f g : Fm) where
  ergue : List Bool → List Bool
  ida : satisfazivel f → satisfazivel g
  volta : ∀ w, verificaNaFita g w = true → verificaNaFita f (ergue w) = true

def Transporte.refl (f : Fm) : Transporte f f :=
  ⟨id, fun h => h, fun _ h => h⟩

def Transporte.comp {f g h : Fm} (t1 : Transporte f g) (t2 : Transporte g h) :
    Transporte f h :=
  ⟨fun w => t1.ergue (t2.ergue w), fun hs => t2.ida (t1.ida hs),
    fun w hw => t1.volta _ (t2.volta w hw)⟩

theorem o_transporte_guarda_o_sentido {f g : Fm} (t : Transporte f g) :
    satisfazivel f ↔ satisfazivel g :=
  ⟨t.ida, fun ⟨w, hw⟩ => ⟨t.ergue w, t.volta w hw⟩⟩

/-- ★ Chegando ao desenho vazio, a palavra ressuscita. -/
theorem chegando_ao_vazio_a_palavra_ressuscita {f : Fm} (t : Transporte f []) :
    verificaNaFita f (t.ergue []) = true :=
  t.volta [] rfl

/-- ★ Chegando à cláusula vazia, não há Nome. -/
theorem chegando_a_vazia_nao_ha_nome {f g : Fm} (t : Transporte f g)
    (h : ([] : Cl) ∈ g) : ¬ satisfazivel f := by
  intro hs
  obtain ⟨w, hw⟩ := t.ida hs
  have h1 : cumpre w [] = true := (ver_sse g w).mp hw [] h
  have e : cumpre w [] = false := rfl
  rw [e] at h1
  cases h1

theorem do_maior_ao_menor (f g : Fm) (w : List Bool)
    (hw : verificaNaFita (f ++ g) w = true) : verificaNaFita f w = true :=
  (ver_sse f w).mpr (fun E hE => (ver_sse _ w).mp hw E (List.mem_append_left _ hE))

/-- Inscrever uma seta é transporte. -/
def daSeta (f : Fm) (i : ℕ) (C D : Cl) (hC : C ∈ f) (hD : D ∈ f) :
    Transporte f (f ++ [resolvente i C D]) where
  ergue := id
  ida := by
    rintro ⟨w, hw⟩
    have hall := (ver_sse f w).mp hw
    refine ⟨w, (ver_sse _ w).mpr ?_⟩
    intro E hE
    rcases List.mem_append.mp hE with h | h
    · exact hall E h
    · rw [List.mem_singleton.mp h]
      exact o_resolvente_e_consequencia w i C D (hall C hC) (hall D hD)
  volta := fun w hw => do_maior_ao_menor f _ w hw

/-- Uma sucessão do fecho truncado é transporte. -/
def doPasso (k n : ℕ) (f : Fm) : Transporte f (passoK k n f) where
  ergue := id
  ida := fun ⟨w, hw⟩ => ⟨w, (o_passo_guarda_as_leituras k n f w).mpr hw⟩
  volta := fun w hw => (o_passo_guarda_as_leituras k n f w).mp hw

/-- Fórmula com Nome sobre `n` letras tem Nome de exatamente `n` letras. -/
theorem ha_palavra_justa (n : ℕ) (f : Fm) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (hs : satisfazivel f) : ∃ w : List Bool, w.length = n ∧ verificaNaFita f w = true := by
  obtain ⟨w, hw⟩ := hs
  have hall := (ver_sse f w).mp hw
  refine ⟨w.take n ++ List.replicate (n - (w.take n).length) false, ?_, ?_⟩
  · rw [List.length_append, List.length_replicate, List.length_take]
    omega
  · refine (ver_sse f _).mpr ?_
    intro C hC
    obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w C (hall C hC)
    have hlt : q.1 < n := hlim C hC q hq
    have ht : (w.take n)[q.1]? = some q.2 := by
      rw [List.getElem?_take_of_lt hlt]
      exact hqw
    exact cumpre_de_letra _ C q hq (a_letra_fica (w.take n) _ q.1 q.2 ht)

/-- As cláusulas que dão o Nome `n` à cláusula `D`: `n → D` e, para cada lado, `lado → n`. -/
def nomeia (n : ℕ) (D : Cl) : Fm :=
  ((n, false) :: D) :: D.map fun p => [(n, true), (p.1, !p.2)]

theorem bool_ne (c d : Bool) (h : c ≠ d) : c = !d := by
  cases c <;> cases d <;> first | rfl | exact absurd rfl h

/-- A nominação conserva o sentido (ida). -/
theorem a_nominacao_vai (n : ℕ) (f : Fm) (D : Cl)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hD : ∀ p ∈ D, p.1 < n)
    (hs : satisfazivel f) : satisfazivel (f ++ nomeia n D) := by
  obtain ⟨w, hlen, hw⟩ := ha_palavra_justa n f hlim hs
  refine ⟨w ++ [cumpre w D], (ver_sse _ _).mpr ?_⟩
  intro E hE
  rcases List.mem_append.mp hE with h | h
  · exact (ver_sse _ _).mp (a_palavra_alongada_ainda_le f w [cumpre w D] hw) E h
  · have hz := ultima w (cumpre w D) n hlen
    have h0 : E ∈ ((n, false) :: D) :: D.map (fun p => [(n, true), (p.1, !p.2)]) := h
    rcases List.mem_cons.mp h0 with rfl | h2
    · cases hb : cumpre w D with
      | false =>
          rw [hb] at hz
          exact cumpre_de_letra _ _ (n, false) List.mem_cons_self hz
      | true =>
          obtain ⟨p, hp, hpw⟩ := letra_de_cumpre w D hb
          exact cumpre_de_letra _ _ p (List.mem_cons_of_mem _ hp)
            (a_letra_fica w _ p.1 p.2 hpw)
    · obtain ⟨p, hp, rfl⟩ := List.mem_map.mp h2
      cases hb : cumpre w D with
      | true =>
          rw [hb] at hz
          exact cumpre_de_letra _ _ (n, true) List.mem_cons_self hz
      | false =>
          have hi : p.1 < w.length := by
            rw [hlen]
            exact hD p hp
          obtain ⟨c, hc⟩ : ∃ c, w[p.1]? = some c := ⟨_, List.getElem?_eq_getElem hi⟩
          have hne : c ≠ p.2 := by
            intro e
            have ht : cumpre w D = true := cumpre_de_letra w D p hp (by rw [hc, e])
            rw [hb] at ht
            cases ht
          have hneg : w[p.1]? = some (!p.2) := by
            rw [hc, bool_ne c p.2 hne]
          exact cumpre_de_letra _ _ (p.1, !p.2)
            (List.mem_cons_of_mem _ List.mem_cons_self) (a_letra_fica w _ p.1 (!p.2) hneg)

/-- ★ Dar Nome novo a uma cláusula é transporte; a palavra original ressuscita intacta. -/
def daNominacao (n : ℕ) (f : Fm) (D : Cl)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hD : ∀ p ∈ D, p.1 < n) :
    Transporte f (f ++ nomeia n D) where
  ergue := id
  ida := a_nominacao_vai n f D hlim hD
  volta := fun w hw => do_maior_ao_menor f _ w hw

/-- O relógio de uma cadeia de desenhos: a soma dos pesos. -/
def relogio (cadeia : List Fm) : ℕ := (cadeia.map List.length).sum

theorem o_relogio_cabe (P : ℕ) : ∀ cadeia : List Fm, (∀ g ∈ cadeia, g.length ≤ P) →
    relogio cadeia ≤ cadeia.length * P
  | [], _ => by simp [relogio]
  | g :: resto, h => by
      have ih := o_relogio_cabe P resto (fun g' hg' => h g' (List.mem_cons_of_mem _ hg'))
      have h0 := h g List.mem_cons_self
      show g.length + relogio resto ≤ (resto.length + 1) * P
      rw [Nat.succ_mul]
      omega

end TGLExt.OTransporteDoDesenho

/- Recovery for the actual raw resolution step of the PR.
   The submitted word can be shorter than any of the original indices. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Relay418
open Exist418 Basin418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPesoEOGradienteNegativo
open TGLExt.OTransporteDoDesenho

theorem as_model (f : Formula) (u : Bits) (h : verificaNaFita f u = true) :
    model f (readBits u) := by
  intro c hc
  obtain ⟨p,hp,e⟩ := letra_de_cumpre u c ((ver_sse f u).mp h c hc)
  exact List.any_eq_true.mpr ⟨p,hp,by simp [readBits,e]⟩

theorem not_hit (i : Nat) (b : Bool) (c : Clause) (x : Word)
    (h : litOK (put x i b) c ≠ true) : (i,b) ∉ c := by
  intro e
  exact h (List.any_eq_true.mpr ⟨(i,b),e,by simp [put]⟩)

theorem misses_tail (i : Nat) (b : Bool) (c : Clause) (x : Word)
    (h : litOK (put x i b) c ≠ true) (p : Nat × Bool) (hp : p ∈ tira i (!b) c) :
    x p.1 ≠ p.2 := by
  obtain ⟨m,t⟩ := mem_tira _ _ _ _ hp
  intro e
  by_cases eq : p.1 = i
  · have a : p.2 = b := by
      by_contra ne
      exact t ⟨eq,bool_ne _ _ ne⟩
    exact not_hit i b c x h (by rw [← show p = (i,b) from Prod.ext eq a]; exact m)
  · exact h (List.any_eq_true.mpr ⟨p,m,by simp [put,eq,e]⟩)

theorem obstruction (i : Nat) (b : Bool) (f : Formula) (x : Word)
    (a : model (morre i f) x) (h : ¬ model f (put x i b)) :
    ∃ c ∈ f, (i,!b) ∈ c ∧ litOK (put x i b) c ≠ true := by
  obtain ⟨c,hc,hb⟩ : ∃ c ∈ f, litOK (put x i b) c ≠ true := by
    by_contra ne
    exact h (fun c hc => Classical.byContradiction fun m => ne ⟨c,hc,m⟩)
  refine ⟨c,hc,?_,hb⟩
  by_contra missing
  have fresh (p : Nat × Bool) (hp : p ∈ c) : p.1 ≠ i := by
    intro eq
    have ne : p.2 ≠ b := fun e => not_hit i b c x hb
      (by rw [← show p = (i,b) from Prod.ext eq e]; exact hp)
    have inv : p.2 = !b := bool_ne _ _ ne
    exact missing (by rw [← show p = (i,!b) from Prod.ext eq inv]; exact hp)
  have left : c ∈ morre i f := by
    apply List.mem_append_left
    refine List.mem_filter.mpr ⟨hc,?_⟩
    have ne : (c.any fun p => p.1 == i) = false := by
      apply Bool.eq_false_iff.mpr
      intro hv
      obtain ⟨p,hp,t⟩ := List.any_eq_true.mp hv
      exact fresh p hp (beq_iff_eq.mp t)
    simp [ne]
  obtain ⟨p,hp,e⟩ := List.any_eq_true.mp (a c left)
  exact hb (List.any_eq_true.mpr ⟨p,hp,by simpa [put,fresh p hp] using e⟩)

theorem one_viable (i : Nat) (f : Formula) (x : Word) (a : model (morre i f) x) :
    model f (put x i false) ∨ model f (put x i true) := by
  by_cases l : model f (put x i false)
  · exact Or.inl l
  right
  by_contra r
  obtain ⟨c,hc,u,bc⟩ := obstruction i false f x a l
  obtain ⟨d,hd,v,bd⟩ := obstruction i true f x a r
  have m : resolvente i c d ∈ morre i f := by
    apply List.mem_append_right
    exact List.mem_flatMap.mpr ⟨c,List.mem_filter.mpr ⟨hc,decide_eq_true u⟩,
      List.mem_map.mpr ⟨d,List.mem_filter.mpr ⟨hd,decide_eq_true v⟩,rfl⟩⟩
  obtain ⟨p,hp,e⟩ := List.any_eq_true.mp (a _ m)
  rcases List.mem_append.mp (List.mem_dedup.mp hp) with t|t
  · exact misses_tail i false c x bc p t (beq_iff_eq.mp e)
  · exact misses_tail i true d x bd p t (beq_iff_eq.mp e)

def raiseLetter (i : Nat) (f : Formula) (w : Bits) :=
  spell (unary f) (restore (post i f) (readBits w))

theorem back (i : Nat) (f : Formula) (w : Bits) (a : verificaNaFita (morre i f) w = true) :
    verificaNaFita f (raiseLetter i f w) = true :=
  spelling _ _ _ (bound_index f) ((transfer _ _ _).mp
    ((image_ok _ _ _).mpr (one_viable i f _ (as_model _ _ a))))

def byDeath (i : Nat) (f : Formula) : Transporte f (morre i f) where
  ergue := raiseLetter i f
  ida := fun ⟨w,h⟩ => ⟨w,a_morte_guarda_o_sinal i f w h⟩
  volta := back i f

theorem death_iff (i : Nat) (f : Formula) : satisfazivel f ↔ satisfazivel (morre i f) :=
  o_transporte_guarda_o_sentido (byDeath i f)

theorem written_once (i : Nat) (f : Formula) (w : Bits) :
    (raiseLetter i f w).length = unary f := by simp [raiseLetter,spell]

theorem untouched (i : Nat) (f : Formula) (w : Bits) (j : Nat)
    (h : j < unary f) (d : j ≠ i) :
    (raiseLetter i f w)[j]? = some (readBits w j) := by
  rw [List.getElem?_eq_getElem (by rw [written_once]; exact h)]
  simp [raiseLetter,spell,restore,put,post,atBit,d]

/- A tautological pivot may survive raw resolution. -/
theorem raw_again :
    morre 0 [[(0,true),(0,false)]] = [[(0,false),(0,true)]] := by decide

end Relay418
/- Remove tautologies and redundant rows under total readings, then
   rebuild a finite witness. In particular short input words are safe. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Relay418
open Exist418 Basin418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPesoEOGradienteNegativo
open TGLExt.OTransporteDoDesenho

theorem pass_up (c d : Clause) (x : Word) (h : sub c d = true)
    (a : litOK x c = true) : litOK x d = true := by
  obtain ⟨p,hp,t⟩ := List.any_eq_true.mp a
  exact List.any_eq_true.mpr ⟨p,of_decide_eq_true (List.all_eq_true.mp h p hp),t⟩

theorem opposite (c : Clause) (x : Word) (a : taut c = true) : litOK x c = true := by
  obtain ⟨p,hp,t⟩ := List.any_eq_true.mp a
  by_cases e : x p.1 = p.2
  · exact List.any_eq_true.mpr ⟨p,hp,beq_iff_eq.mpr e⟩
  · exact List.any_eq_true.mpr ⟨(p.1,!p.2),of_decide_eq_true t,beq_iff_eq.mpr (bool_ne _ _ e)⟩

def addRow (c : Clause) (g : Formula) : Formula :=
  if (taut c || g.any fun d => sub d c) = true then g
  else c :: g.filter fun d => !sub c d

theorem add_cases (c : Clause) (f : Formula) :
    enxuga (c::f) = addRow c (enxuga f) := rfl

theorem insertion (c : Clause) (g : Formula) (x : Word) :
    model (addRow c g) x ↔ litOK x c = true ∧ model g x := by
  unfold addRow
  split
  · rename_i h
    refine ⟨fun t => ⟨?_,t⟩,And.right⟩
    rw [Bool.or_eq_true] at h
    rcases h with a|a
    · exact opposite c x a
    · obtain ⟨q,hq,s⟩ := List.any_eq_true.mp a
      exact pass_up q c x s (t q hq)
  · constructor
    · intro h
      have a := h c (List.mem_cons_self ..)
      refine ⟨a,fun q hq => ?_⟩
      cases e : sub c q
      · exact h q (List.mem_cons_of_mem _ (List.mem_filter.mpr ⟨hq,by simp [e]⟩))
      · exact pass_up c q x e a
    · rintro ⟨a,b⟩ q h
      rcases List.mem_cons.mp h with rfl | h
      · exact a
      · exact b q (List.mem_filter.mp h).1

theorem cleaned (f : Formula) (x : Word) : model (enxuga f) x ↔ model f x := by
  induction f with
  | nil => rfl
  | cons c f ih =>
    rw [add_cases,insertion,ih]
    simp only [model,List.forall_mem_cons]

theorem survivor (f : Formula) (c : Clause) (h : c ∈ enxuga f) :
    c ∈ f ∧ taut c = false := by
  induction f with
  | nil => cases h
  | cons d f ih =>
    rw [add_cases,addRow] at h
    have next (v : c ∈ enxuga f) : c ∈ d::f ∧ taut c = false :=
      ⟨List.mem_cons_of_mem _ (ih v).1,(ih v).2⟩
    split at h
    · exact next h
    · rename_i he
      rcases List.mem_cons.mp h with rfl|h
      · exact ⟨List.mem_cons_self ..,Bool.eq_false_iff.mpr (fun a => he (by simp [a]))⟩
      · exact next (List.mem_filter.mp h).1

def byClean (f : Formula) : Transporte f (enxuga f) where
  ergue w := spell (unary f) (readBits w)
  ida := fun ⟨_w,t⟩ => ⟨_,spelling _ _ _ (bound_index _) ((cleaned _ _).mpr (as_model _ _ t))⟩
  volta := fun _w t => spelling _ _ _ (bound_index _) ((cleaned _ _).mp (as_model _ _ t))

def retire (i : Nat) (f : Formula) := enxuga (morre i f)
def byRetire (i : Nat) (f : Formula) : Transporte f (retire i f) :=
  (byDeath i f).comp (byClean _)

def freshRows (f : Formula) := ∀ c ∈ f, taut c = false

theorem after_clean (f : Formula) : freshRows (enxuga f) :=
  fun c h => (survivor _ c h).2

theorem no_return (c : Clause) (i : Nat) (b : Bool) (hc : taut c = false)
    (u : (i,b) ∈ c) (p : Nat × Bool) (h : p ∈ tira i b c) : p ∈ c ∧ p.1 ≠ i := by
  obtain ⟨m,d⟩ := mem_tira _ _ _ _ h
  refine ⟨m,fun e => ?_⟩
  have a : p = (i,!b) := Prod.ext e (bool_ne _ _ (fun s => d ⟨e,s⟩))
  have t : taut c = true := List.any_eq_true.mpr
    ⟨(i,b),u,decide_eq_true (show (i,!b) ∈ c from a ▸ m)⟩
  exact Bool.false_ne_true (hc.symm.trans t)

theorem decreases_support (f : Formula) (i : Nat) (hf : freshRows f)
    (c : Clause) (hc : c ∈ retire i f) (p : Nat × Bool) (hp : p ∈ c) :
    p.1 ≠ i ∧ ∃ d ∈ f, p ∈ d := by
  have m := (survivor _ _ hc).1
  rcases List.mem_append.mp m with t|t
  · obtain ⟨a,b⟩ := List.mem_filter.mp t
    refine ⟨?_,c,a,hp⟩
    intro e
    have v : c.any (fun q => q.1 == i) = true :=
      List.any_eq_true.mpr ⟨p,hp,beq_iff_eq.mpr e⟩
    simp [v] at b
  · obtain ⟨l,hl,s⟩ := List.mem_flatMap.mp t
    obtain ⟨r,hr,rfl⟩ := List.mem_map.mp s
    obtain ⟨u,ul⟩ := List.mem_filter.mp hl
    obtain ⟨v,vr⟩ := List.mem_filter.mp hr
    rcases List.mem_append.mp (List.mem_dedup.mp hp) with q|q
    · obtain ⟨s,e⟩ := no_return l i true (hf _ u) (of_decide_eq_true ul) p q
      exact ⟨e,l,u,s⟩
    · obtain ⟨s,e⟩ := no_return r i false (hf _ v) (of_decide_eq_true vr) p q
      exact ⟨e,r,v,s⟩
end Relay418

-- Module Chain
/- An order is data. The proofs below give the endpoint for every
   covering order, and distinguish the true chain from its composition. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Relay418
open Exist418 Basin418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPesoEOGradienteNegativo
open TGLExt.OTransporteDoDesenho

def covered (s : List Nat) (f : Formula) : Prop :=
  ∀ c ∈ f, ∀ p ∈ c, p.1 ∈ s

def finish : List Nat → Formula → Formula
  | [],f => f
  | i::s,f => finish s (retire i f)

def along : ∀ (s : List Nat) (f : Formula), Transporte f (finish s f)
  | [],f => Transporte.refl f
  | i::s,f => (byRetire i f).comp (along s (retire i f))

theorem progress (i : Nat) (s : List Nat) (f : Formula)
    (a : freshRows f) (h : covered (i::s) f) : covered s (retire i f) := by
  intro c hc p hp
  obtain ⟨e,d,hd,m⟩ := decreases_support _ _ a _ hc _ hp
  exact (List.mem_cons.mp (h d hd p m)).resolve_left e

theorem endpoint (s : List Nat) (f : Formula) (a : freshRows f) (h : covered s f) :
    finish s f = [] ∨ ([] : Clause) ∈ finish s f := by
  induction s generalizing f with
  | nil =>
    cases f with
    | nil => exact Or.inl rfl
    | cons c g =>
      right
      cases c with
      | nil => exact List.mem_cons_self ..
      | cons p t =>
        have no := h _ (List.mem_cons_self ..) p (List.mem_cons_self ..)
        cases no
  | cons i s ih => exact ih _ (after_clean _) (progress i s f a h)

def residual (s : List Nat) (f : Formula) := finish s (enxuga f)

def relay (s : List Nat) (f : Formula) : Transporte f (residual s f) :=
  (byClean f).comp (along s (enxuga f))

theorem terminates (s : List Nat) (f : Formula) (h : covered s f) :
    residual s f = [] ∨ ([] : Clause) ∈ residual s f :=
  endpoint _ _ (after_clean f) (fun c hc => h c (survivor _ c hc).1)

def plans (f : Formula) := List.range (unary f)
theorem plans_cover (f : Formula) : covered (plans f) f :=
  fun c hc p hp => List.mem_range.mpr (bound_index f c hc p hp)

def result (s : List Nat) (f : Formula) : Option Bits :=
  if residual s f = [] then some ((relay s f).ergue []) else none

theorem solves (s : List Nat) (f : Formula) (h : covered s f) :
    (result s f = none ↔ ¬ satisfazivel f) ∧
    ∀ w, result s f = some w → verificaNaFita f w = true := by
  have t := relay s f
  rcases terminates s f h with q|q
  · have y : verificaNaFita f ((relay s f).ergue []) = true :=
      (relay s f).volta [] (by rw [q];rfl)
    have v : satisfazivel f := ⟨_,y⟩
    simp [result,q,v,y]
  · have u := chegando_a_vazia_nao_ha_nome t q
    have n : residual s f ≠ [] := by intro e; rw [e] at q; cases q
    simp [result,n,u]

theorem every_input (f : Formula) :
    (result (plans f) f = none ↔ ¬ satisfazivel f) ∧
    ∀ w, result (plans f) f = some w → verificaNaFita f w = true :=
  solves _ _ (plans_cover f)

def drawings : List Nat → Formula → List Formula
  | [],f => [f]
  | i::s,f => f :: drawings s (retire i f)

theorem length_drawings (s : List Nat) (f : Formula) :
    (drawings s f).length = s.length + 1 := by
  induction s generalizing f with
  | nil => rfl
  | cons i s ih => simp only [drawings,List.length_cons,ih]

def allowance (d : Nat) : List Nat → Formula → Prop
  | [],_ => True
  | i::s,f => (retire i f).length ≤ f.length + d ∧ allowance d s (retire i f)

theorem envelope (d : Nat) (s : List Nat) (f : Formula) (h : allowance d s f)
    (g : Formula) (a : g ∈ drawings s f) :
    g.length ≤ f.length + s.length*d := by
  induction s generalizing f with
  | nil => simp [drawings] at a; simp [a]
  | cons i s ih =>
    rw [drawings] at a
    rw [allowance] at h
    rw [List.length_cons,Nat.succ_mul]
    rcases List.mem_cons.mp a with rfl | m
    · omega
    · have t := ih _ h.2 m
      omega

theorem slope_clock (d : Nat) (s : List Nat) (f : Formula) (h : allowance d s f) :
    relogio (drawings s f) ≤ (s.length+1)*(f.length+s.length*d) := by
  have a := o_relogio_cabe _ _ (envelope d s f h)
  rw [length_drawings] at a
  exact a

theorem descent_clock (s : List Nat) (f : Formula) (h : allowance 0 s f) :
    relogio (drawings s f) ≤ (s.length+1)*f.length := by
  simpa using slope_clock 0 s f h

theorem raw_count (i : Nat) (f : Formula) :
    (morre i f).length ≤ f.length + f.length*f.length := by
  let right := f.filter fun c => decide ((i,false) ∈ c)
  have l (s : Formula) :
      (s.flatMap fun c => right.map (resolvente i c)).length = s.length*right.length := by
    induction s with
    | nil => simp
    | cons c t ih =>
      rw [List.flatMap_cons,List.length_append,List.length_map,ih,List.length_cons,Nat.succ_mul,Nat.add_comm]
  rw [morre,List.length_append]
  refine Nat.add_le_add (List.length_filter_le _ _) ?_
  rw [l]
  exact Nat.mul_le_mul (List.length_filter_le _ _) (List.length_filter_le _ _)

/- Composing the map erases the account, not the work.
   The two endpoint drawings alone are always small. -/
def terminal (f : Formula) : Formula :=
  if residual (plans f) f = [] then [] else [[]]

theorem terminal_yes (f : Formula) : terminal f = [] ↔ satisfazivel f := by
  have a := (every_input f).1
  unfold terminal
  split
  · rename_i h
    exact iff_of_true rfl ⟨(relay (plans f) f).ergue [],(relay (plans f) f).volta [] (by rw [h]; rfl)⟩
  · rename_i h
    exact iff_of_false (by decide) (a.mp (by simp [result,h]))

def contracted (f : Formula) : Transporte f (terminal f) where
  ergue := (relay (plans f) f).ergue
  ida := fun v => ⟨[],by rw [(terminal_yes f).mpr v]; rfl⟩
  volta := by
    intro w hw
    apply (relay (plans f) f).volta w
    unfold terminal at hw
    split at hw
    · rename_i h
      rw [h]
      rfl
    · exact False.elim (Bool.false_ne_true hw)

theorem short_account (f : Formula) :
    Nonempty (Transporte f (terminal f)) ∧
    relogio [f,terminal f] ≤ f.length + 1 := by
  refine ⟨⟨contracted f⟩,?_⟩
  unfold terminal
  split <;> simp [relogio]

end Relay418

-- Module Peak
/- Project the selector family with the PR operations themselves.
   A lower bound for the sum of row counts, even after subsumption. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Relay418
open Exist418 Basin418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPesoEOGradienteNegativo
open TGLExt.OTransporteDoDesenho

theorem branch (f : Formula) (i : Nat) (x : Word) (b : Bool) (a : freshRows f)
    (m : model f (put x i b)) : model (retire i f) x := by
  let w := spell (unary f) (put x i b)
  have ok : verificaNaFita f w = true := spelling _ _ _ (bound_index f) m
  have g : model (retire i f) (readBits w) :=
    (cleaned _ _).mpr (as_model _ _ (a_morte_guarda_o_sinal i f w ok))
  intro c hc
  obtain ⟨p,hp,v⟩ := List.any_eq_true.mp (g c hc)
  obtain ⟨ne,d,hd,s⟩ := decreases_support f i a c hc p hp
  have u := bound_index f d hd p s
  have eq : readBits w p.1 = x p.1 := by
    unfold readBits
    rw [List.getElem?_eq_getElem (by simp [w,spell,u])]
    simp [w,spell,put,ne]
  exact List.any_eq_true.mpr ⟨p,hp,by rw [eq] at v; exact v⟩

theorem local_exact (f : Formula) (i : Nat) (x : Word) (a : freshRows f) :
    model (retire i f) x ↔ model f (put x i false) ∨ model f (put x i true) :=
  ⟨fun t => one_viable i f x ((cleaned _ _).mp t),
   fun t => t.elim (branch f i x false a) (branch f i x true a)⟩

theorem strict_drop (j : Nat) (f : Formula) (a : freshRows f) (h : below (j+1) f) :
    below j (retire j f) := by
  intro c hc p hp
  obtain ⟨ne,d,hd,s⟩ := decreases_support f j a c hc p hp
  have t := h d hd p s
  omega

def high (n : Nat) : Nat → List Nat
  | 0 => []
  | k+1 => (2*n+k)::high n k

theorem high_projection (n k : Nat) (f : Formula) (a : freshRows f)
    (h : below (2*n+k) f) (x : Word) :
    model (finish (high n k) f) x ↔ ∃ y, model f (combine n x y) := by
  induction k generalizing f with
  | zero =>
    exact ⟨fun v => ⟨blank,(outside n f h x _).mpr v⟩,fun ⟨y,t⟩ => (outside n f h x y).mp t⟩
  | succ k ih =>
    rw [high,finish,ih (retire (2*n+k) f) (after_clean _) (strict_drop (2*n+k) f a h)]
    constructor
    · rintro ⟨y,t⟩
      rw [local_exact _ _ _ a,shift_bit,shift_bit] at t
      exact t.elim (fun q => ⟨_,q⟩) (fun q => ⟨_,q⟩)
    · rintro ⟨y,t⟩
      refine ⟨y,?_⟩
      rw [local_exact _ _ _ a,shift_bit,shift_bit]
      have self : put y k (y k) = y := by
        funext i
        by_cases r : i = k <;> simp [put,r]
      cases e : y k
      · exact Or.inl (by rw [← e,self]; exact t)
      · exact Or.inr (by rw [← e,self]; exact t)

theorem large_cut (n : Nat) :
    2^n ≤ (residual (high n n) (selectors n)).length := by
  have h : below (2*n+n) (enxuga (selectors n)) :=
    fun c hc => legal_selectors n c (survivor _ c hc).1
  apply projection_lower
  intro x
  rw [residual,high_projection _ _ _ (after_clean _) h]
  exact exists_congr (fun _ => cleaned _ _)

theorem pay_at_cut (s t : List Nat) (f : Formula) :
    (finish s f).length ≤ relogio (drawings (s++t) f) := by
  induction s generalizing f with
  | nil =>
    cases t <;> simp [finish,drawings,relogio]
  | cons i s ih =>
    change (finish s (retire i f)).length ≤ f.length + relogio (drawings (s++t) (retire i f))
    exact Nat.le_trans (ih _) (Nat.le_add_left _ _)

theorem original_clock_lower (n : Nat) (t : List Nat) :
    2^n ≤ relogio (drawings (high n n ++ t) (enxuga (selectors n))) :=
  Nat.le_trans (large_cut n) (pay_at_cut _ _ _)

theorem growing_bill (n : Nat) :
    unary (selectors n) ≤ 2*n+1+5*n*(2*n+n) ∧
    2^n ≤ relogio (drawings (high n n ++ List.range (2*n)) (enxuga (selectors n))) ∧
    (∀ x, model (selectors n) (combine n x (probe n x)) ↔ accepts n x) :=
  ⟨small_source n,original_clock_lower _ _,restore_selectors n⟩

def peaks (s : List Nat) (f : Formula) :=
  (drawings s (enxuga f)).map List.length

def concreteOrder : List Nat := [3,4,6,1,7,0,2,5,8,9]

end Relay418

-- Module Reader

/-!
# O leitor fiel (candidato, 15/12/2026)

Condição do autor: chamar de mentira um ato verdadeiro é o que não se admite. O leitor tem
três saídas. Diz «verdade» só com a palavra proposta conferida contra a fórmula; diz
«mentira» só com a cláusula vazia inscrita na sucessão; onde não leu, cala.

* `le σ k n t f`: `σ` propõe a palavra, `k` é a largura, `t` o número de sucessões.
* `★ nunca_chama_de_verdade_a_mentira`, `★ nunca_chama_de_mentira_a_verdade`: para todo `σ`,
  `k`, `n`, `t` e toda fórmula. Não há falso testemunho em nenhum dos dois sentidos.
* `so_cala_onde_nao_leu`.
* Onde a mentira é sempre lida em prazo contado: `no_triangulo_aberto_a_mentira_e_lida`,
  `na_janela_a_mentira_e_lida`.
* Onde a verdade é sempre lida: `com_a_palavra_erguida_a_verdade_e_lida` (o proponente é a
  ressurreição; cada referência é uma decisão sobre o resto, sem custo provado).

O que NÃO está aqui: que o leitor nunca cale em prazo polinomial para toda fórmula. Isso é a
cota, e segue aberta. A ligação com `1 − betatgl` não entra em enunciado booleano.
`AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OLeitorFiel

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.ODoisLadosEmPrazo TGLExt.OFechoDaJanela
open TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

inductive Saida where
  | verdade | mentira | naoLido
  deriving DecidableEq

/-- O leitor fiel. -/
def le (σ : Fm → List Bool) (k n t : ℕ) (f : Fm) : Saida :=
  if verificaNaFita f (σ f) = true then Saida.verdade
  else if ([] : Cl) ∈ sucK k n t f then Saida.mentira
  else Saida.naoLido

theorem le_verdade (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (hv : verificaNaFita f (σ f) = true) : le σ k n t f = Saida.verdade := by
  unfold le
  rw [if_pos hv]

theorem le_mentira (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (hv : ¬ verificaNaFita f (σ f) = true) (hm : ([] : Cl) ∈ sucK k n t f) :
    le σ k n t f = Saida.mentira := by
  unfold le
  rw [if_neg hv, if_pos hm]

theorem le_cala (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (hv : ¬ verificaNaFita f (σ f) = true) (hm : ([] : Cl) ∉ sucK k n t f) :
    le σ k n t f = Saida.naoLido := by
  unfold le
  rw [if_neg hv, if_neg hm]

/-- ★ Nunca chama de verdade a mentira. -/
theorem nunca_chama_de_verdade_a_mentira (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (h : le σ k n t f = Saida.verdade) : satisfazivel f := by
  by_cases hv : verificaNaFita f (σ f) = true
  · exact ⟨σ f, hv⟩
  · by_cases hm : ([] : Cl) ∈ sucK k n t f
    · rw [le_mentira σ k n t f hv hm] at h
      cases h
    · rw [le_cala σ k n t f hv hm] at h
      cases h

/-- ★ Nunca chama de mentira a verdade. -/
theorem nunca_chama_de_mentira_a_verdade (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (h : le σ k n t f = Saida.mentira) : ¬ satisfazivel f := by
  by_cases hv : verificaNaFita f (σ f) = true
  · rw [le_verdade σ k n t f hv] at h
    cases h
  · by_cases hm : ([] : Cl) ∈ sucK k n t f
    · exact o_fecho_truncado_e_correto k n t f hm
    · rw [le_cala σ k n t f hv hm] at h
      cases h

/-- Só cala onde não leu. -/
theorem so_cala_onde_nao_leu (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (h : le σ k n t f = Saida.naoLido) :
    ¬ verificaNaFita f (σ f) = true ∧ ([] : Cl) ∉ sucK k n t f := by
  by_cases hv : verificaNaFita f (σ f) = true
  · rw [le_verdade σ k n t f hv] at h
    cases h
  · by_cases hm : ([] : Cl) ∈ sucK k n t f
    · rw [le_mentira σ k n t f hv hm] at h
      cases h
    · exact ⟨hv, hm⟩

/-- No triângulo aberto a mentira é sempre lida, em prazo contado. -/
theorem no_triangulo_aberto_a_mentira_e_lida (σ : Fm → List Bool) (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hw : ∀ C ∈ f, C.length ≤ 2)
    (hns : ¬ satisfazivel f) :
    le σ 2 n (f.length + (2 * n + 1) ^ 2 + 1) f = Saida.mentira :=
  le_mentira σ 2 n _ f (fun hv => hns ⟨σ f, hv⟩)
    ((o_triangulo_aberto_em_prazo_contado n f hlim hw).mpr hns)

/-- Na janela a mentira é sempre lida, em prazo contado. -/
theorem na_janela_a_mentira_e_lida (σ : Fm → List Bool) (w n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hj : ∀ C ∈ f, janelaC w C)
    (hns : ¬ satisfazivel f) :
    le σ (4 * w) n (f.length + (2 * n + 1) ^ (4 * w) + 1) f = Saida.mentira :=
  le_mentira σ (4 * w) n _ f (fun hv => hns ⟨σ f, hv⟩)
    ((a_janela_em_prazo_contado w n f hlim hj).mpr hns)

/-- Com a palavra erguida a verdade é sempre lida. -/
theorem com_a_palavra_erguida_a_verdade_e_lida (k n t : ℕ) (f : Fm) (h : tem f n []) :
    le (fun g => ergue g n []) k n t f = Saida.verdade :=
  le_verdade _ k n t f (a_palavra_ressuscita f n [] h)

end TGLExt.OLeitorFiel


-- Module BoundedReader

/-! A bounded-depth derivation in the exact maximum-pivot sucK of the PR.
    A width cut is applied only to new resolvents, not to initial clauses.
    The depth is not a bound on the cost of materializing a round. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Reader418
open Exist418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto
open TGLExt.AMorteDoNomeEARessurreicaoDaPalavra TGLExt.OLeitorFiel

def missed (u : Bits) (p : ℕ × Bool) : Prop :=
  p.1 < u.length ∧ u[p.1]? ≠ some p.2

def blocked (u : Bits) (c : Clause) : Prop := ∀ p ∈ c, missed u p

theorem width (u : Bits) (c : Clause) (h : blocked u c) (nd : c.Nodup) :
    c.length ≤ u.length := by
  let pool := List.ofFn fun i : Fin u.length => (i.val,!(u.get i))
  have sub : c ⊆ pool := by
    intro p hp
    obtain ⟨lt,ne⟩ := h p hp
    rw [List.getElem?_eq_getElem lt] at ne
    have e : (!(u[p.1])) = p.2 := by
      cases v : u[p.1] <;> cases w : p.2 <;> simp_all
    exact List.mem_ofFn.mpr ⟨⟨p.1,lt⟩,Prod.ext rfl e⟩
  have a := (List.subperm_of_subset nd sub).length_le
  simpa [pool] using a

theorem split_miss (u : Bits) (b : Bool) (p : ℕ × Bool)
    (h : missed (u ++ [b]) p) : missed u p ∨ p = (u.length,!b) := by
  obtain ⟨lt,ne⟩ := h
  rw [List.length_append,List.length_singleton] at lt
  by_cases h' : p.1 < u.length
  · rw [antes u b p.1 h'] at ne
    exact Or.inl ⟨h',ne⟩
  have e : p.1 = u.length := by omega
  rw [e,ultima u b _ rfl] at ne
  right
  apply Prod.ext e
  change p.2 = !b
  cases b <;> cases a : p.2 <;> simp_all

theorem without_pivot (u : Bits) (b : Bool) (c : Clause)
    (h : blocked (u ++ [b]) c) (no : (u.length,!b) ∉ c) : blocked u c := by
  intro p hp
  exact (split_miss u b p (h p hp)).resolve_right (fun e => no (e ▸ hp))

theorem stripped (u : Bits) (b : Bool) (c : Clause)
    (h : blocked (u ++ [b]) c) : blocked u (tira u.length (!b) c) := by
  intro p hp
  obtain ⟨mem,ne⟩ := mem_tira _ _ _ _ hp
  exact (split_miss u b p (h p mem)).resolve_right (fun e =>
    ne ⟨congrArg Prod.fst e,congrArg Prod.snd e⟩)

theorem merge (u : Bits) (g : Formula) (k n : ℕ)
    (lt : u.length < n) (wk : n ≤ k+1)
    (left : ∃ c ∈ g, blocked (u ++ [false]) c)
    (right : ∃ d ∈ g, blocked (u ++ [true]) d) :
    ∃ e ∈ passoK k n g, blocked u e := by
  obtain ⟨c,hc,bc⟩ := left
  obtain ⟨d,hd,bd⟩ := right
  by_cases pc : (u.length,true) ∈ c
  · by_cases pd : (u.length,false) ∈ d
    · have lim (b : Bool) (t : Clause) (h : blocked (u ++ [b]) t) :
          ∀ p ∈ t, p.1 ≤ u.length := by
        intro p hp
        have a := (h p hp).1
        rw [List.length_append,List.length_singleton] at a
        omega
      have inG := mem_resolventes_intro n g u.length lt c d hc hd pc pd
        (lim false c bc) (lim true d bd)
      have miss : blocked u (resolvente u.length c d) := by
        intro p hp
        rcases List.mem_append.mp (List.mem_dedup.mp hp) with hp|hp
        · exact stripped u false c bc _ hp
        · exact stripped u true d bd _ hp
      have len := width u _ miss (List.nodup_dedup _)
      have lk : (resolvente u.length c d).length ≤ k := len.trans (by omega)
      exact ⟨resolvente u.length c d,List.mem_append_right _ (List.mem_filter.mpr
        ⟨inG,decide_eq_true lk⟩),miss⟩
    · exact ⟨d,List.mem_append_left _ hd,without_pivot u true d bd pd⟩
  · exact ⟨c,List.mem_append_left _ hc,without_pivot u false c bc pc⟩

/-- Every dead prefix has a clause falsified by that prefix after at most
    one round per omitted variable, even if the input contains duplicates. -/
theorem dead_prefix (f : Formula) (k n : ℕ) (h : below n f) (wk : n ≤ k+1) :
    ∀ (r : ℕ) (u : Bits), u.length + r = n → ¬ tem f r u →
      ∃ c ∈ sucK k n r f, blocked u c := by
  intro r
  induction r with
  | zero =>
    intro u hu no
    rw [tem_zero,ver_sse] at no
    by_contra impossible
    apply no
    intro c hc
    by_contra bad
    apply impossible
    refine ⟨c,hc,?_⟩
    intro p hp
    have a := h c hc p hp
    exact ⟨by omega,fun e => bad (cumpre_de_letra _ _ _ hp e)⟩
  | succ r ih =>
    intro u hu no
    rw [a_morte_da_letra,not_or] at no
    refine merge u (sucK k n r f) k n (by omega) wk ?_ ?_
    · exact ih _ (by rw [List.length_append,List.length_singleton];omega) no.1
    · exact ih _ (by rw [List.length_append,List.length_singleton];omega) no.2

theorem empty_in_depth (f : Formula) (k n : ℕ) (h : below n f) (wk : n ≤ k+1) :
    ([] : Clause) ∈ sucK k n n f ↔ ¬ satisfazivel f := by
  refine ⟨o_fecho_truncado_e_correto _ _ _ _,?_⟩
  intro ns
  have no : ¬ tem f n [] := by
    rintro ⟨v,_,hv⟩
    exact ns ⟨v,hv⟩
  obtain ⟨c,hc,b⟩ := dead_prefix f k n h wk n [] (by simp) no
  cases c with
  | nil => exact hc
  | cons p c => exact False.elim (Nat.not_lt_zero _ (b p List.mem_cons_self).1)

/-- Obtain an actual list from the executable priority-zero sender and parser. -/
def propose (f : Formula) : Bits :=
  match openZero [] (encodePR f) with
  | some (some w) => w
  | _ => []

theorem proposes (f : Formula) (h : satisfazivel f) :
    verificaNaFita f (propose f) = true := by
  obtain ⟨a,b⟩ := (all_pr f).2 h
  unfold propose
  rw [a]
  exact b

def reader (f : Formula) : Saida :=
  le propose (unary f - 1) (unary f) (unary f) f

theorem complete_reader (f : Formula) :
    (reader f = Saida.verdade ↔ satisfazivel f) ∧
    (reader f = Saida.mentira ↔ ¬ satisfazivel f) ∧ reader f ≠ Saida.naoLido := by
  have sat (hs : satisfazivel f) : reader f = Saida.verdade :=
    le_verdade _ _ _ _ _ (proposes f hs)
  have unsat (hs : ¬ satisfazivel f) : reader f = Saida.mentira := by
    apply le_mentira
    · exact fun a => hs ⟨_,a⟩
    · exact (empty_in_depth f _ _ (bound_index f) (by omega)).mpr hs
  refine ⟨⟨nunca_chama_de_verdade_a_mentira _ _ _ _ _,sat⟩,
    ⟨nunca_chama_de_mentira_a_verdade _ _ _ _ _,unsat⟩,?_⟩
  by_cases h : satisfazivel f
  · rw [sat h]; decide
  · rw [unsat h]; decide

theorem width_three_still_silent (σ : Formula → Bits) (t : ℕ) :
    le σ 3 6 t (TGLExt.OTerceiroLadoNaoFecha.tetra true) = Saida.naoLido := by
  have a := TGLExt.OTerceiroLadoNaoFecha.o_terceiro_lado_nao_fecha_na_largura_tres
  exact le_cala _ _ _ _ _ (fun h => a.1 ⟨_,h⟩) (a.2 t)

end Reader418


-- Module Multiplicity

/-! A support bound is not a bound on the length of the list.
    Here the two input clauses are distinct, binary and non-tautological. -/
set_option autoImplicit false
set_option maxHeartbeats 2500000
set_option maxRecDepth 4096
namespace Maximum418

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
  let a := f.filter fun c => decide ((0,true) ∈ c ∧ ∀ p ∈ c, p.1 ≤ 0)
  let b := f.filter fun c => decide ((0,false) ∈ c ∧ ∀ p ∈ c, p.1 ≤ 0)
  have h := outer a b
  have ha : copies a = copies f := copies_keep (fun c => decide ((0,true) ∈ c ∧ ∀ p ∈ c, p.1 ≤ 0)) (by decide) f
  have hb : copies b = copies f := copies_keep (fun c => decide ((0,false) ∈ c ∧ ∀ p ∈ c, p.1 ≤ 0)) (by decide) f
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
  simp [pair]
  grind

theorem first_stable : est 2 2 pair 1 := by
  have h : (sucK 2 2 2 pair).all (fun c => (sucK 2 2 1 pair).contains c) = true := by decide
  intro c hc
  exact List.contains_iff_mem.mp (List.all_eq_true.mp h c hc)

theorem three_only (t : ℕ) :
    (sucK 2 2 (1+t) pair).toFinset.card ≤ 3 := by
  have h : (sucK 2 2 (1+t) pair).toFinset ⊆ (sucK 2 2 1 pair).toFinset := by
    intro c hc
    exact List.mem_toFinset.mpr (parado_fica _ _ _ _ first_stable c t (List.mem_toFinset.mp hc))
  exact (Finset.card_le_card h).trans
    ((List.toFinset_card_le _).trans (by decide))

theorem support_and_list (t : ℕ) :
    (sucK 2 2 (t+2) pair).toFinset.card ≤ 3 ∧
    2^(2^t) ≤ (sucK 2 2 (t+2) pair).length :=
  ⟨by rw [show t+2 = 1+(t+1) by omega]; exact three_only (t+1), raw_length t⟩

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

/-! The maximum pivot gives an alphabet of 2w letters at that pivot.
    This is a bound on generated clauses. Original clauses may have duplicates. -/
open TGLExt.OFechoDaJanela TGLExt.OFechoCompleto TGLExt.OFechoInteiro

def alphabet (w i : ℕ) : Row :=
  (lits w).map fun p => (i + 1 + p.1 - w, p.2)

theorem alphabet_length (w i : ℕ) : (alphabet w i).length = 2*w := by
  rw [alphabet,List.length_map,lits_length]

theorem alphabet_mem {i w : ℕ} {p : ℕ × Bool} (a : p.1 ≤ i) (b : i < p.1+w) :
    p ∈ alphabet w i := by
  refine List.mem_map.mpr ⟨(p.1+w-(i+1),p.2),mem_lits _ _ _ (by omega),?_⟩
  exact Prod.ext (show i+1+(p.1+w-(i+1))-w = p.1 by omega) rfl

theorem resolution_scope (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c)
    (t : ℕ) (e : Row) (he : e ∈ resolventes n (sucK k n t f)) :
    ∃ i < n, e ⊆ alphabet w i ∧ e.length ≤ 2*w := by
  obtain ⟨i,hi,c,hc,hci,hcl,d,hd,hdi,hdl,rfl⟩ :=
    mem_res_n n (sucK k n t f) e he
  have hw := janela_na_sucessao w k n f hj t
  have sub : resolvente i c d ⊆ alphabet w i := by
    intro p hp
    rcases List.mem_append.mp (List.mem_dedup.mp hp) with h|h
    · have hpc := (mem_tira i true c p h).1
      exact alphabet_mem (hcl p hpc) (hw c hc p hpc (i,true) hci)
    · have hpd := (mem_tira i false d p h).1
      exact alphabet_mem (hdl p hpd) (hw d hd p hpd (i,false) hdi)
  refine ⟨i,hi,sub,?_⟩
  have nd : (resolvente i c d).Nodup := List.nodup_dedup _
  exact (nd.subperm sub).length_le.trans (alphabet_length w i).le

theorem tight_width (w n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) :
    ∀ t : ℕ, ∀ e ∈ resolventes n (sucK (2*w) n t f), e.length ≤ 2*w := by
  intro t e he
  obtain ⟨_,_,_,h⟩ := resolution_scope w (2*w) n f hj t e he
  exact h

def catalog (w n : ℕ) (f : Formula) : Formula :=
  f ++ (List.range n).flatMap (fun i => listas (alphabet w i) (2*w))

def cap (w n : ℕ) (f : Formula) := f.length + n*(2*w+1)^(2*w)

theorem catalog_length (w n : ℕ) (f : Formula) : (catalog w n f).length ≤ cap w n f := by
  rw [catalog,List.length_append,cap]
  apply Nat.add_le_add (Nat.le_refl _)
  apply le_trans (flat_bound _ _ ((2*w+1)^(2*w)) ?_)
  · simp
  · intro i
    simpa only [alphabet_length] using listas_length (alphabet w i) (2*w)

theorem in_catalog (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) (t : ℕ) :
    sucK k n t f ⊆ catalog w n f := by
  induction t with
  | zero => exact fun _ hc => List.mem_append_left _ hc
  | succ t ih =>
    intro e he
    rw [sucK,passoK,List.mem_append] at he
    rcases he with h|h
    · exact ih h
    obtain ⟨i,hi,sub,hl⟩ := resolution_scope w k n f hj t e (List.mem_filter.mp h).1
    exact List.mem_append_right _ (List.mem_flatMap.mpr ⟨i,List.mem_range.mpr hi,
      mem_listas _ _ _ hl (fun _ hm => sub hm)⟩)

theorem support_bound (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) (t : ℕ) :
    (sucK k n t f).toFinset.card ≤ cap w n f := by
  have hs : (sucK k n t f).toFinset ⊆ (catalog w n f).toFinset := by
    intro c hc
    exact List.mem_toFinset.mpr (in_catalog w k n f hj t (List.mem_toFinset.mp hc))
  exact (Finset.card_le_card hs).trans ((List.toFinset_card_le _).trans (catalog_length w n f))

theorem window_round (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) (t : ℕ) :
    (uniqueRun k n f t).length ≤ cap w n f ∧
    (resolventes n (uniqueRun k n f t)).length ≤ n*(cap w n f * cap w n f) := by
  have he : (uniqueRun k n f t).toFinset = (sucK k n t f).toFinset := by
    ext c
    simp only [List.mem_toFinset,same_rows]
  have nd : (uniqueRun k n f t).Nodup := by
    cases t <;> rw [uniqueRun] <;> exact List.nodup_dedup _
  have h : (uniqueRun k n f t).length ≤ cap w n f := by
    rw [← List.toFinset_card_of_nodup nd,he]
    exact support_bound w k n f hj t
  exact ⟨h,(pairs_bound _ _).trans (Nat.mul_le_mul_left _ (Nat.mul_le_mul h h))⟩

theorem early_stability (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) :
    ∃ j, j ≤ cap w n f + 1 ∧ est k n f j := by
  rcases TGLExt.OPrazoDoFecho.para_ou_cresce k n f (cap w n f+1) with h|h
  · exact h
  · have hb := support_bound w k n f hj (cap w n f+1)
    omega

theorem window_decision (w n : ℕ) (f : Formula)
    (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) (hj : ∀ c ∈ f, janelaC w c) :
    [] ∈ uniqueRun (2*w) n f (cap w n f + 1) ↔ ¬ satisfazivel f := by
  rw [same_rows]
  constructor
  · exact o_fecho_truncado_e_correto _ _ _ _
  · intro hns
    obtain ⟨t,ht⟩ := o_fecho_e_completo_onde_nao_corta _ n f lim (tight_width w n f hj) hns
    obtain ⟨j,hj',he⟩ := early_stability w (2*w) n f hj
    have hs : ([] : Row) ∈ sucK (2*w) n j f := by
      by_cases htj : t ≤ j
      · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le htj
        rw [hd]
        exact sucK_cresce _ n f [] t d ht
      · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt (Nat.lt_of_not_le htj))
        rw [hd] at ht
        exact parado_fica _ n f j he [] d ht
    obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le hj'
    rw [hd]
    exact sucK_cresce _ n f [] j d hs

end Maximum418


-- Module RawVolume

/-! Real row multiplicity in the raw maximum-pivot list. The witness is
    UNSAT, with four distinct non-tautological input clauses. The empty
    clause already appears at round one. No early exit is assumed here. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Raw418
open Maximum418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoCompleto TGLExt.OFechoTruncado

def family (i : ℕ) : Formula := pair ++ [[(i+2,true)],[(i+2,false)]]

theorem input_size (i : ℕ) : Exist418.unary (family i) = 2*i+16 := by
  simp [Exist418.unary,family,pair]
  omega

theorem encoded_size (i : ℕ) : (codificaSoFormula (family i)).length = 2*i+18 := by
  rw [Exist418.encoding_size,input_size]

theorem axis_any (f : Formula) (n : ℕ) (hn : 2 ≤ n) :
    copies f * copies f ≤ copies (resolventes n f) := by
  induction n, hn using Nat.le_induction with
  | base => exact axis f
  | succ n h ih =>
    unfold resolventes at *
    rw [List.range_succ,List.flatMap_append,copies_add]
    exact ih.trans (Nat.le_add_right _ _)

theorem raw_step (f : Formula) (k n : ℕ) (hk : 2 ≤ k) (hn : 2 ≤ n) :
    copies f + copies f * copies f ≤ copies (passoK k n f) := by
  have keep : decide (seed.length ≤ k) = true := decide_eq_true hk
  rw [passoK,copies_add,copies_keep (fun c => decide (c.length ≤ k)) keep]
  exact Nat.add_le_add (Nat.le_refl _) (axis_any f n hn)

theorem positive (f : Formula) (h : seed ∈ f) : 1 ≤ copies f := by
  induction f with
  | nil => cases h
  | cons c f ih =>
    rw [copies]
    split
    · omega
    · rename_i ne
      exact ih ((List.mem_cons.mp h).resolve_left (Ne.symm ne))

theorem first (i k n : ℕ) (hk : 2 ≤ k) (hn : i+2 < n) :
    seed ∈ sucK k n 1 (family i) ∧ ([] : Row) ∈ sucK k n 1 (family i) := by
  have mk (j : ℕ) (a b : Row) (lt : j < n)
      (ha : a ∈ family i) (hb : b ∈ family i)
      (pos : (j,true) ∈ a) (neg : (j,false) ∈ b)
      (u : ∀ p ∈ a, p.1 ≤ j) (v : ∀ p ∈ b, p.1 ≤ j)
      (len : (resolvente j a b).length ≤ k) :
      resolvente j a b ∈ sucK k n 1 (family i) := by
    exact List.mem_append_right _ (List.mem_filter.mpr
      ⟨mem_resolventes_intro n (family i) j lt a b ha hb pos neg u v,decide_eq_true len⟩)
  constructor
  · exact mk 1 [(1,true),(0,false)] [(1,false),(0,true)] (by omega)
      (by simp [family,pair]) (by simp [family,pair])
      (by decide) (by decide) (by decide) (by decide) hk
  · have e : resolvente (i+2) [(i+2,true)] [(i+2,false)] = [] := by
      simp [resolvente,tira]
    rw [← e]
    exact mk (i+2) _ _ hn (by simp [family]) (by simp [family])
      (by simp) (by simp) (by simp) (by simp) (by simp [e])

theorem full_run (i k n t : ℕ) (hk : 2 ≤ k) (hn : i+2 < n) :
    2^(2^t) ≤ copies (sucK k n (t+2) (family i)) := by
  induction t with
  | zero =>
    have a := positive _ (first i k n hk hn).1
    have b := Nat.mul_le_mul a a
    have c := raw_step (sucK k n 1 (family i)) k n hk (by omega)
    change 2 ≤ copies (passoK k n (sucK k n 1 (family i)))
    omega
  | succ t ih =>
    rw [pow_succ,Nat.mul_two,pow_add]
    exact (Nat.mul_le_mul ih ih).trans ((Nat.le_add_left _ _).trans
      (raw_step _ k n hk (by omega)))

/-- Exactly the width and round count used by Reader418.reader. -/
theorem actual_schedule (i : ℕ) :
    let f := family i
    let n := Exist418.unary f
    ¬ satisfazivel f ∧ ([] : Row) ∈ sucK (n-1) n 1 f ∧
      2^(2^(2*i+14)) ≤ (sucK (n-1) n n f).length := by
  dsimp only
  rw [input_size]
  have a := (first i (2*i+16-1) (2*i+16) (by omega) (by omega)).2
  exact ⟨o_fecho_truncado_e_correto _ _ _ _ a,a,
    (full_run i (2*i+16-1) (2*i+16) (2*i+14) (by omega) (by omega)).trans
      (copies_le _)⟩

end Raw418


-- Module ALeituraComMargem

/-!
# A leitura com margem (candidato, 15/12/2026)

Palavras do autor: a identidade lida como verdadeira «não precisa alcançar 100% de
coincidência total»; o resíduo é a marca da travessia paga.

Em tipo, sobre a lente (`Z(s) = particao c s`, selada): se a cauda está abaixo de `δ` e o
leitor erra `Z` por no máximo uma fração `ε` (com `(1 + ε)·δ < 1 − ε`), o limiar `1 − ε`
decide sem falso testemunho.

* `★ a_leitura_com_margem_le_o_sentido`: `(∃ x, c x = 0) ↔ 1 − ε ≤ z`.
* `a_margem_cabe`: para `δ ≤ 1/3` qualquer `ε < 1/2` serve.
* `★ a_leitura_dos_passos_com_margem`: o mesmo para a soma `∑ (1 − β)^(k·custo)` depois de
  `k` passos de fator `1 − β` (pelo termo selado `OPassoEOFim.a_soma_depois_de_k_passos`).

O que NÃO está aqui: o custo de obter `z` só da fórmula (a soma tem `2ⁿ` parcelas); que `ε`
seja `betatgl` (a margem é parâmetro; `β` entra só como o fator do passo); o gerador de
Lindblad, que o kernel declara não tipado (`BoostEDissipador`). `AFronteira` segue `[OPEN]`;
sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ALeituraComMargem

open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda TGLExt.AContagemEACarga

variable {X : Type} [Fintype X]

/-- ★ A leitura com margem lê o sentido. -/
theorem a_leitura_com_margem_le_o_sentido (c : X → ℕ) (s ε δ z : ℝ)
    (hε : 0 ≤ ε) (hδ : cauda c s ≤ δ) (hm : (1 + ε) * δ < 1 - ε)
    (hz : |z - particao c s| ≤ ε * particao c s) :
    (∃ x, c x = 0) ↔ 1 - ε ≤ z := by
  have h0 := a_cauda_nao_e_negativa c s
  have hz' := abs_le.mp hz
  have hδ0 : 0 ≤ δ := le_trans h0 hδ
  have hε1 : ε ≤ 1 := by nlinarith [mul_nonneg hε hδ0]
  constructor
  · rintro ⟨x, hx⟩
    have hpos : 0 < (Finset.univ.filter (fun y => c y = 0)).card :=
      Finset.card_pos.mpr ⟨x, by simp [hx]⟩
    have h1 : (1 : ℝ) ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) := by
      exact_mod_cast hpos
    have hZ : (1 : ℝ) ≤ particao c s := le_trans h1 (a_particao_cobre_o_nome c s)
    have h2 : (1 - ε) * 1 ≤ (1 - ε) * particao c s :=
      mul_le_mul_of_nonneg_left hZ (by linarith)
    nlinarith [hz'.1]
  · intro hzl
    by_contra hne
    have hc : (Finset.univ.filter (fun y => c y = 0)).card = 0 := by
      rw [Finset.card_eq_zero]
      apply Finset.filter_eq_empty_iff.mpr
      intro x _ hx
      exact hne ⟨x, hx⟩
    unfold cauda at hδ
    rw [hc, Nat.cast_zero, sub_zero] at hδ
    have h3 : (1 + ε) * particao c s ≤ (1 + ε) * δ :=
      mul_le_mul_of_nonneg_left hδ (by linarith)
    nlinarith [hz'.2]

/-- A margem cabe: com a cauda até um terço, qualquer erro abaixo de metade serve. -/
theorem a_margem_cabe (ε δ : ℝ) (hε : 0 ≤ ε) (hε2 : ε < 1 / 2) (_hδ0 : 0 ≤ δ)
    (hδ : δ ≤ 1 / 3) : (1 + ε) * δ < 1 - ε := by
  have h1 : (1 + ε) * δ ≤ (1 + ε) * (1 / 3) :=
    mul_le_mul_of_nonneg_left hδ (by linarith)
  linarith

/-- ★ A leitura dos passos de fator `1 − β`, com margem. -/
theorem a_leitura_dos_passos_com_margem {n : ℕ} (φ : CNF n) (β : ℝ) (hβ1 : β < 1) (k : ℕ)
    (ε δ z : ℝ) (hε : 0 ≤ ε)
    (hδ : cauda (custoCNF φ) ((k : ℝ) * (-Real.log (1 - β))) ≤ δ)
    (hm : (1 + ε) * δ < 1 - ε)
    (hz : |z - ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)| ≤
      ε * ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)) :
    (∃ x, custoCNF φ x = 0) ↔ 1 - ε ≤ z := by
  rw [OPassoEOFim.a_soma_depois_de_k_passos φ β hβ1 k] at hz
  exact a_leitura_com_margem_le_o_sentido (custoCNF φ) _ ε δ z hε hδ hm hz

end TGLExt.ALeituraComMargem

-- Module LinearDeadline

set_option autoImplicit false
namespace Lens418
open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda TGLExt.AContagemEACarga
open TGLExt.ALeituraComMargem

abbrev Bits (n : ℕ) := Fin n → Bool

noncomputable def rate (β : ℝ) : ℝ := -Real.log (1 - β)
noncomputable def target (n : ℕ) : ℝ := (n : ℝ) * Real.log 2 + Real.log 3
noncomputable def firstStep (n : ℕ) (β : ℝ) : ℕ := ⌈target n / rate β⌉₊

/-- Once the two coefficients are supplied, the affine schedule uses natural arithmetic. -/
def schedule (n slope offset : ℕ) : ℕ := n * slope + offset

noncomputable def affine (n : ℕ) (β : ℝ) : ℕ :=
  schedule n ⌈Real.log 2 / rate β⌉₊ ⌈Real.log 3 / rate β⌉₊

theorem rate_pos {β : ℝ} (hβ : 0 < β) (h1 : β < 1) : 0 < rate β :=
  neg_pos.mpr (Real.log_neg (by linarith) (by linarith))

theorem target_pos (n : ℕ) : 0 < target n := by
  exact add_pos_of_nonneg_of_pos
    (mul_nonneg (Nat.cast_nonneg _) (Real.log_nonneg (by norm_num)))
    (Real.log_pos (by norm_num))

theorem extremal (n : ℕ) (s : ℝ) :
    cauda (fun _ : Bits n => 1) s = (2 : ℝ)^n * Real.exp (-s) := by
  simp [cauda, particao, Bits]

theorem tail_bound {n : ℕ} (c : Bits n → ℕ) {s : ℝ} (hs : 0 ≤ s) :
    cauda c s ≤ (2 : ℝ)^n * Real.exp (-s) := by
  unfold cauda particao
  rw [← Finset.sum_boole, ← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ _x : Bits n, Real.exp (-s) := by
      apply Finset.sum_le_sum
      intro x _
      by_cases hx : c x = 0
      · simpa [hx] using (Real.exp_pos (-s)).le
      · simp only [hx, if_false, sub_zero]
        apply Real.exp_le_exp.mpr
        have hc : (1 : ℝ) ≤ (c x : ℝ) := by
          exact_mod_cast (show 1 ≤ c x by omega)
        linarith [mul_le_mul_of_nonneg_left hc hs]
    _ = _ := by simp [Bits]

theorem threshold (n : ℕ) (s : ℝ) :
    (2 : ℝ)^n * Real.exp (-s) ≤ 1/3 ↔ target n ≤ s := by
  have h2 : Real.exp ((n : ℝ) * Real.log 2) = (2 : ℝ)^n := by
    rw [Real.exp_nat_mul, Real.exp_log (by norm_num)]
  have h3 : Real.exp (Real.log 3) = 3 := Real.exp_log (by norm_num)
  have eq : (2 : ℝ)^n * Real.exp (-s) * 3 = Real.exp (target n - s) := by
    rw [target, sub_eq_add_neg, Real.exp_add, Real.exp_add, h2, h3]
    ring
  rw [le_div_iff₀ (by norm_num : (0 : ℝ) < 3), eq, Real.exp_le_one_iff, sub_nonpos]

theorem universal_threshold (n : ℕ) (s : ℝ) :
    (∀ c : Bits n → ℕ, cauda c s ≤ 1/3) ↔ target n ≤ s := by
  constructor
  · intro h
    apply (threshold n s).1
    rw [← extremal]
    exact h _
  · intro h c
    have hs := le_trans (target_pos n).le h
    exact le_trans (tail_bound c hs) ((threshold n s).2 h)

theorem minimum_step (n k : ℕ) {β : ℝ} (hβ : 0 < β) (h1 : β < 1) :
    (∀ c : Bits n → ℕ, cauda c ((k : ℝ) * rate β) ≤ 1/3) ↔ firstStep n β ≤ k := by
  rw [universal_threshold, firstStep, Nat.ceil_le, div_le_iff₀ (rate_pos hβ h1)]

theorem affine_sufficient (n : ℕ) {β : ℝ} (hβ : 0 < β) (h1 : β < 1) :
    firstStep n β ≤ affine n β := by
  have hp := rate_pos hβ h1
  have a := (div_le_iff₀ hp).1 (Nat.le_ceil (Real.log 2 / rate β))
  have b := (div_le_iff₀ hp).1 (Nat.le_ceil (Real.log 3 / rate β))
  rw [firstStep, Nat.ceil_le, div_le_iff₀ hp, target, affine, schedule,
    Nat.cast_add, Nat.cast_mul, add_mul, mul_assoc]
  exact add_le_add (mul_le_mul_of_nonneg_left a (Nat.cast_nonneg n)) b

theorem deadline_reader {n : ℕ} (φ : CNF n) {β ε z : ℝ} (hβ : 0 < β) (h1 : β < 1)
    {k : ℕ} (hk : firstStep n β ≤ k) (hε : 0 ≤ ε) (he : ε < 1/2)
    (hz : |z - ∑ x : Bits n, (1 - β) ^ (k * custoCNF φ x)| ≤
      ε * ∑ x : Bits n, (1 - β) ^ (k * custoCNF φ x)) :
    (∃ x, custoCNF φ x = 0) ↔ 1 - ε ≤ z := by
  have htail := (minimum_step n k hβ h1).2 hk (custoCNF φ)
  exact a_leitura_dos_passos_com_margem φ β h1 k ε (1/3) z hε htail
    (a_margem_cabe _ _ hε he (by norm_num) le_rfl) hz

theorem additive_reader {n : ℕ} (φ : CNF n) {β z : ℝ} (hβ : 0 < β) (h1 : β < 1)
    {k : ℕ} (hk : firstStep n β ≤ k)
    (hz : |z - ∑ x : Bits n, (1 - β) ^ (k * custoCNF φ x)| < 1/3) :
    (∃ x, custoCNF φ x = 0) ↔ 2/3 ≤ z := by
  have ht := (minimum_step n k hβ h1).2 hk (custoCNF φ)
  rw [OPassoEOFim.a_soma_depois_de_k_passos φ β h1 k] at hz
  unfold rate at ht
  unfold cauda at ht
  obtain ⟨a,b⟩ := abs_lt.mp hz
  constructor
  · rintro ⟨x, hx⟩
    have hc : 0 < (Finset.univ.filter (fun y => custoCNF φ y = 0)).card :=
      Finset.card_pos.mpr ⟨x, by simp [hx]⟩
    have h1' : (1 : ℝ) ≤ ((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) := by
      exact_mod_cast hc
    have hZ := le_trans h1' (a_particao_cobre_o_nome (custoCNF φ) ((k : ℝ) * (-Real.log (1-β))))
    linarith
  · intro h
    by_contra no
    have hc : (Finset.univ.filter (fun y => custoCNF φ y = 0)).card = 0 := by
      apply Finset.card_eq_zero.mpr
      apply Finset.filter_eq_empty_iff.mpr
      exact fun x _ hx => no ⟨x, hx⟩
    rw [hc, Nat.cast_zero, sub_zero] at ht
    linarith

end Lens418


-- Module Clipped
/- How much information is the lens asked to supply?
   Absolute accuracy before and after clipping are different specifications. -/
set_option autoImplicit false
namespace Relay418
open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda TGLExt.AContagemEACarga Lens418

variable {n : ℕ} (c : Lens418.Bits n → ℕ) (s : ℝ)
noncomputable def numberOf := (Finset.univ.filter fun x => c x = 0).card

theorem partition_band (t : cauda c s ≤ 1/3) :
    (numberOf c : ℝ) ≤ particao c s ∧ particao c s ≤ (numberOf c : ℝ) + 1/3 := by
  have a := a_cauda_nao_e_negativa c s
  unfold cauda at a t
  unfold numberOf
  constructor <;> linarith

theorem exact_count_band (t : cauda c s ≤ 1/3) (z : ℝ)
    (e : |z - particao c s| < 1/3) :
    (numberOf c : ℝ) ≤ z + 1/3 ∧ z + 1/3 < (numberOf c : ℝ) + 1 := by
  obtain ⟨a,b⟩ := partition_band c s t
  obtain ⟨d,f⟩ := abs_lt.mp e
  constructor <;> linarith

theorem exact_count (t : cauda c s ≤ 1/3) (z : ℝ)
    (e : |z - particao c s| < 1/3) :
    ⌊z + 1/3⌋₊ = numberOf c := by
  have b := exact_count_band c s t z e
  exact (Nat.floor_eq_iff (le_trans (Nat.cast_nonneg _) b.1)).mpr b

noncomputable def clip (z : ℝ) := min 1 z

theorem clipped_sum (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    clip (u + v) = clip (clip u + clip v) := by
  unfold clip
  rcases le_total 1 u with a|a
  · rw [min_eq_left a,min_eq_left (show 1 ≤ u + v by linarith)]
    exact (min_eq_left (le_add_of_nonneg_right (le_min (by norm_num) hv))).symm
  · rw [min_eq_right a]
    rcases le_total 1 v with b|b
    · rw [min_eq_left b,min_eq_left (show 1 ≤ u+v by linarith),min_eq_left (show 1 ≤ u+1 by linarith)]
    · rw [min_eq_right b]

theorem cases_clip (t : cauda c s ≤ 1/3) :
    ((∃ x, c x = 0) → clip (particao c s) = 1) ∧
    ((¬ ∃ x, c x = 0) → 0 ≤ clip (particao c s) ∧ clip (particao c s) ≤ 1/3) := by
  obtain ⟨a,b⟩ := partition_band c s t
  constructor
  · rintro ⟨x,hx⟩
    have u : 0 < numberOf c := Finset.card_pos.mpr ⟨x,by simp [hx]⟩
    have r : (1:ℝ) ≤ numberOf c := by exact_mod_cast (show 1 ≤ numberOf c from u)
    exact min_eq_left (r.trans a)
  · intro h
    have u : numberOf c = 0 := by
      apply Finset.card_eq_zero.mpr
      apply Finset.filter_eq_empty_iff.mpr
      exact fun x _ hx => h ⟨x,hx⟩
    rw [u,Nat.cast_zero] at a b
    unfold clip
    exact ⟨le_min (by norm_num) a,(min_le_right _ _).trans (by linarith)⟩

theorem clipped_reading (t : cauda c s ≤ 1/3) (z : ℝ)
    (h : |z - clip (particao c s)| ≤ 1/6) :
    (∃ x, c x = 0) ↔ 2/3 ≤ z := by
  obtain ⟨a,b⟩ := cases_clip c s t
  obtain ⟨d,f⟩ := abs_le.mp h
  constructor
  · intro yes
    linarith [a yes]
  · intro hz
    by_contra no
    linarith [(b no).2]

noncomputable def reportBit (b : Bool) : ℝ := if b then 1 else 1/6

theorem clipped_from_bit (t : cauda c s ≤ 1/3) (b : Bool)
    (e : b = true ↔ ∃ x, c x = 0) :
    |reportBit b - clip (particao c s)| ≤ 1/6 := by
  obtain ⟨a,d⟩ := cases_clip c s t
  cases b with
  | false =>
    obtain ⟨h,i⟩ := d (fun q => Bool.false_ne_true (e.mpr q))
    change |(1:ℝ)/6 - clip (particao c s)| ≤ 1/6
    apply abs_le.mpr
    constructor <;> linarith
  | true =>
    rw [a (e.mp rfl)]
    norm_num [reportBit]

theorem clipping_before_a_discount_can_fail :
    clip ((1/2) * 2) ≠ clip ((1/2) * clip 2) := by norm_num [clip]

end Relay418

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
#print axioms TGLExt.OFechoDaJanela.a_seta_guarda_a_janela
#print axioms TGLExt.OFechoDaJanela.a_clausula_de_janela_e_curta
#print axioms TGLExt.OFechoDaJanela.janela_na_sucessao
#print axioms TGLExt.OFechoDaJanela.na_janela_o_truncamento_nao_corta
#print axioms TGLExt.OFechoDaJanela.a_janela_em_prazo_contado
#print axioms TGLExt.OFechoDaJanela.no_terceiro_lado_a_seta_tem_quatro
#print axioms TGLExt.OFechoDaJanela.no_terceiro_lado_o_truncamento_corta
#print axioms TGLExt.OTerceiroLadoNaoFecha.vertex_read
#print axioms TGLExt.OTerceiroLadoNaoFecha.parity_bit
#print axioms TGLExt.OTerceiroLadoNaoFecha.incompatible
#print axioms TGLExt.OTerceiroLadoNaoFecha.tetra_sem_nome
#print axioms TGLExt.OTerceiroLadoNaoFecha.a_cerca_guarda_a_entrada
#print axioms TGLExt.OTerceiroLadoNaoFecha.a_cerca_e_fechada
#print axioms TGLExt.OTerceiroLadoNaoFecha.a_vazia_nao_esta_na_cerca
#print axioms TGLExt.OTerceiroLadoNaoFecha.a_sucessao_fica_na_cerca
#print axioms TGLExt.OTerceiroLadoNaoFecha.o_terceiro_lado_nao_fecha_na_largura_tres
#print axioms TGLExt.OTerceiroLadoNaoFecha.na_largura_tres_a_reciproca_falha
#print axioms Exist418.mismatch
#print axioms Exist418.encode_ok
#print axioms Exist418.keys_count
#print axioms Exist418.keys_complete
#print axioms Exist418.recover
#print axioms Exist418.mem_uniq
#print axioms Exist418.boundary_mem
#print axioms Exist418.local_reads
#print axioms Exist418.restore_local
#print axioms Exist418.collect_ok
#print axioms Exist418.separate
#print axioms Exist418.untouched
#print axioms Exist418.project
#print axioms Exist418.exists_step
#print axioms Exist418.removed
#print axioms Exist418.exists_run
#print axioms Exist418.survivor
#print axioms Exist418.check_iff
#print axioms Exist418.answer_iff
#print axioms Exist418.unary_cons
#print axioms Exist418.len_bound
#print axioms Exist418.fit
#print axioms Exist418.bound_index
#print axioms Exist418.finite_iff
#print axioms Basin418.nothing
#print axioms Basin418.picked
#print axioms Basin418.cut_append
#print axioms Basin418.cut_pending
#print axioms Basin418.remain_low
#print axioms Basin418.filter_loss
#print axioms Basin418.charge_hit
#print axioms Basin418.pack_small
#print axioms Basin418.pack_low
#print axioms Basin418.all_letters
#print axioms Basin418.guards_work
#print axioms Basin418.near_optimal
#print axioms Basin418.name_iff
#print axioms Basin418.involutive
#print axioms Basin418.swap_bit
#print axioms Basin418.conjugate_model
#print axioms Basin418.conjugate_iff
#print axioms Basin418.fixed_clause
#print axioms Basin418.fix_model
#print axioms Basin418.project_name
#print axioms Basin418.opposite_faces
#print axioms Basin418.fix_low
#print axioms Basin418.tree_ok
#print axioms Basin418.total
#print axioms Basin418.cut_length
#print axioms Basin418.drop_bound
#print axioms Basin418.restrict_bound
#print axioms Basin418.pack_paid
#print axioms Basin418.walk_paid
#print axioms Basin418.paid
#print axioms Basin418.log_paid
#print axioms Word418.valid_iff
#print axioms Word418.free_literal
#print axioms Word418.split_at
#print axioms Word418.product_ok
#print axioms Word418.image_ok
#print axioms Word418.restore_any
#print axioms Word418.transfer
#print axioms Word418.occurs
#print axioms Word418.compact_ok
#print axioms Word418.step_ok
#print axioms Word418.step_sat
#print axioms Word418.descends
#print axioms Word418.end_signal
#print axioms Word418.exact_transfer
#print axioms Word418.complete
#print axioms Word418.frames
#print axioms Word418.spelling
#print axioms Word418.reconstruction
#print axioms Word418.all_cnf
#print axioms Word418.number_ok
#print axioms Word418.parse_ok
#print axioms Word418.list_ok
#print axioms Word418.literal_ok
#print axioms Word418.f_ok
#print axioms Word418.letter_ok
#print axioms Word418.recover_posts
#print axioms Word418.wire_ok
#print axioms Word418.verified
#print axioms Word418.mass_cons
#print axioms Word418.mass_append
#print axioms Word418.charge_once
#print axioms Word418.half
#print axioms Word418.shorter
#print axioms Word418.shrink_clause
#print axioms Word418.shrink
#print axioms Word418.local_bill
#print axioms Word418.total_bill
#print axioms Word418.number_length
#print axioms Word418.clause_length
#print axioms Word418.formula_length
#print axioms Word418.wire_length
#print axioms Word418.packet_bound
#print axioms Word418.input_size
#print axioms Word418.selector_semantics
#print axioms Word418.restore_selectors
#print axioms Word418.exact_projection
#print axioms Word418.blocked
#print axioms Word418.rejects
#print axioms Word418.union_separates
#print axioms Word418.same_rejection
#print axioms Word418.projection_lower
#print axioms Word418.outside
#print axioms Word418.shift_bit
#print axioms Word418.prefix_projection
#print axioms Word418.legal_selectors
#print axioms Word418.sender_lower
#print axioms Word418.spent
#print axioms Word418.one_each
#print axioms Word418.forced_bill
#print axioms Word418.cost_by_count
#print axioms Word418.occurrences
#print axioms Word418.small_source
#print axioms Word418.bill_separation
#print axioms Word418.extend
#print axioms Word418.at_leaf
#print axioms Word418.countZero
#print axioms Word418.rootZero
#print axioms Word418.same_projection
#print axioms Word418.zero_sender_lower
#print axioms Word418.intactZero
#print axioms Word418.weight_shift
#print axioms Word418.weight_shield
#print axioms Word418.twice_input
#print axioms Word418.shield_depth
#print axioms Word418.easy
#print axioms Word418.hard
#print axioms Exist418.on_pr
#print axioms Exist418.bit_on_pr
#print axioms Exist418.encoding_size
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.tem_zero
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_morte_da_letra
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.referencia_pos
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.referencia_neg
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_ressurreicao_da_letra
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_palavra_ressuscita
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_identidade_atravessa_uma_vez
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.do_sinal_ao_nome
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.o_nada_da_diferenca_comporta_dois
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_estrela_e_a_coincidencia_afirmada
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.onde_as_faces_diferem_o_ocupante_e_a_referencia
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.onde_as_faces_coincidem_qualquer_ocupacao_serve
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.toda_regra_que_conserva_o_sinal_e_a_referencia
#print axioms Word418.prefix_bound
#print axioms Word418.meaning
#print axioms Word418.reference_exact
#print axioms Word418.same_word
#print axioms Word418.pr_packet
#print axioms Word418.tem_all
#print axioms Word418.all_pr
#print axioms Word418.shield_right
#print axioms Word418.shield_lives
#print axioms Word418.shield_left
#print axioms Word418.tie_is_sat
#print axioms Word418.first_is_sat
#print axioms Word418.any_bit_on_tie
#print axioms Word418.executable_first
#print axioms Word418.bounded_reduction
#print axioms Word418.must_agree
#print axioms Word418.policy_sound
#print axioms Word418.policy_decides
#print axioms TGLExt.OMeioEntreOsTriangulos.as_ocupacoes_sao_duas_a_s
#print axioms TGLExt.OMeioEntreOsTriangulos.as_letras_da_ocupacao
#print axioms TGLExt.OMeioEntreOsTriangulos.ha_ocupacao
#print axioms TGLExt.OMeioEntreOsTriangulos.nao_as_duas_faces
#print axioms TGLExt.OMeioEntreOsTriangulos.no_meio_ocupado_as_leituras_coincidem
#print axioms TGLExt.OMeioEntreOsTriangulos.com_o_meio
#print axioms TGLExt.OMeioEntreOsTriangulos.a_letra_fica
#print axioms TGLExt.OMeioEntreOsTriangulos.a_palavra_alongada_ainda_le
#print axioms TGLExt.OMeioEntreOsTriangulos.a_decisao_pelo_meio
#print axioms TGLExt.OMeioEntreOsTriangulos.as_letras_da_reducao
#print axioms TGLExt.OMeioEntreOsTriangulos.o_meio_que_abre_os_triangulos
#print axioms TGLExt.OPesoEOGradienteNegativo.a_morte_guarda_o_sinal
#print axioms TGLExt.OPesoEOGradienteNegativo.sem_descida_tem_nome
#print axioms TGLExt.OPesoEOGradienteNegativo.sem_descida_esta_enxuta
#print axioms TGLExt.OPesoEOGradienteNegativo.em_sem_descida_toda_morte_sobe_o_peso
#print axioms TGLExt.OPesoEOGradienteNegativo.ha_nome_onde_toda_morte_sobe_o_peso
#print axioms TGLExt.OTransporteDoDesenho.o_transporte_guarda_o_sentido
#print axioms TGLExt.OTransporteDoDesenho.chegando_ao_vazio_a_palavra_ressuscita
#print axioms TGLExt.OTransporteDoDesenho.chegando_a_vazia_nao_ha_nome
#print axioms TGLExt.OTransporteDoDesenho.do_maior_ao_menor
#print axioms TGLExt.OTransporteDoDesenho.ha_palavra_justa
#print axioms TGLExt.OTransporteDoDesenho.bool_ne
#print axioms TGLExt.OTransporteDoDesenho.a_nominacao_vai
#print axioms TGLExt.OTransporteDoDesenho.o_relogio_cabe
#print axioms Relay418.as_model
#print axioms Relay418.not_hit
#print axioms Relay418.misses_tail
#print axioms Relay418.obstruction
#print axioms Relay418.one_viable
#print axioms Relay418.back
#print axioms Relay418.death_iff
#print axioms Relay418.written_once
#print axioms Relay418.untouched
#print axioms Relay418.raw_again
#print axioms Relay418.pass_up
#print axioms Relay418.opposite
#print axioms Relay418.add_cases
#print axioms Relay418.insertion
#print axioms Relay418.cleaned
#print axioms Relay418.survivor
#print axioms Relay418.after_clean
#print axioms Relay418.no_return
#print axioms Relay418.decreases_support
#print axioms Relay418.progress
#print axioms Relay418.endpoint
#print axioms Relay418.terminates
#print axioms Relay418.plans_cover
#print axioms Relay418.solves
#print axioms Relay418.every_input
#print axioms Relay418.length_drawings
#print axioms Relay418.envelope
#print axioms Relay418.slope_clock
#print axioms Relay418.descent_clock
#print axioms Relay418.raw_count
#print axioms Relay418.terminal_yes
#print axioms Relay418.short_account
#print axioms Relay418.branch
#print axioms Relay418.local_exact
#print axioms Relay418.strict_drop
#print axioms Relay418.high_projection
#print axioms Relay418.large_cut
#print axioms Relay418.pay_at_cut
#print axioms Relay418.original_clock_lower
#print axioms Relay418.growing_bill
#print axioms TGLExt.OLeitorFiel.le_verdade
#print axioms TGLExt.OLeitorFiel.le_mentira
#print axioms TGLExt.OLeitorFiel.le_cala
#print axioms TGLExt.OLeitorFiel.nunca_chama_de_verdade_a_mentira
#print axioms TGLExt.OLeitorFiel.nunca_chama_de_mentira_a_verdade
#print axioms TGLExt.OLeitorFiel.so_cala_onde_nao_leu
#print axioms TGLExt.OLeitorFiel.no_triangulo_aberto_a_mentira_e_lida
#print axioms TGLExt.OLeitorFiel.na_janela_a_mentira_e_lida
#print axioms TGLExt.OLeitorFiel.com_a_palavra_erguida_a_verdade_e_lida
#print axioms Reader418.width
#print axioms Reader418.split_miss
#print axioms Reader418.without_pivot
#print axioms Reader418.stripped
#print axioms Reader418.merge
#print axioms Reader418.dead_prefix
#print axioms Reader418.empty_in_depth
#print axioms Reader418.proposes
#print axioms Reader418.complete_reader
#print axioms Reader418.width_three_still_silent
#print axioms Maximum418.self_row
#print axioms Maximum418.copies_le
#print axioms Maximum418.copies_add
#print axioms Maximum418.copies_keep
#print axioms Maximum418.inner
#print axioms Maximum418.outer
#print axioms Maximum418.axis
#print axioms Maximum418.growth
#print axioms Maximum418.positive_input
#print axioms Maximum418.raw_multiplicity
#print axioms Maximum418.raw_length
#print axioms Maximum418.two_indices
#print axioms Maximum418.first_stable
#print axioms Maximum418.three_only
#print axioms Maximum418.support_and_list
#print axioms Maximum418.at_deadline
#print axioms Maximum418.same_rows
#print axioms Maximum418.unique_bound
#print axioms Maximum418.unique_binary
#print axioms Maximum418.flat_bound
#print axioms Maximum418.pairs_bound
#print axioms Maximum418.one_round_bound
#print axioms Maximum418.alphabet_length
#print axioms Maximum418.alphabet_mem
#print axioms Maximum418.resolution_scope
#print axioms Maximum418.tight_width
#print axioms Maximum418.catalog_length
#print axioms Maximum418.in_catalog
#print axioms Maximum418.support_bound
#print axioms Maximum418.window_round
#print axioms Maximum418.early_stability
#print axioms Maximum418.window_decision
#print axioms Raw418.input_size
#print axioms Raw418.encoded_size
#print axioms Raw418.axis_any
#print axioms Raw418.raw_step
#print axioms Raw418.positive
#print axioms Raw418.first
#print axioms Raw418.full_run
#print axioms Raw418.actual_schedule
#print axioms Lens418.rate_pos
#print axioms Lens418.target_pos
#print axioms Lens418.extremal
#print axioms Lens418.tail_bound
#print axioms Lens418.threshold
#print axioms Lens418.universal_threshold
#print axioms Lens418.minimum_step
#print axioms Lens418.affine_sufficient
#print axioms Lens418.deadline_reader
#print axioms Lens418.additive_reader
#print axioms Relay418.partition_band
#print axioms Relay418.exact_count_band
#print axioms Relay418.exact_count
#print axioms Relay418.clipped_sum
#print axioms Relay418.cases_clip
#print axioms Relay418.clipped_reading
#print axioms Relay418.clipped_from_bit
#print axioms Relay418.clipping_before_a_discount_can_fail
#print axioms TGLExt.ALeituraComMargem.a_leitura_com_margem_le_o_sentido
#print axioms TGLExt.ALeituraComMargem.a_margem_cabe
#print axioms TGLExt.ALeituraComMargem.a_leitura_dos_passos_com_margem
