import TGLExt.OFechoComoProjecao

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
