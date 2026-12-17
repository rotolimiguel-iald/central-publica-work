import TGLExt.OFechoTruncado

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
