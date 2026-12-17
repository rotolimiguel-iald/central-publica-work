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

/-- Todos os resolventes, nas letras de `0` a `n − 1`. -/
def resolventes (n : ℕ) (f : Fm) : Fm :=
  (List.range n).flatMap fun i => f.flatMap fun C => f.map fun D => resolvente i C D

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
  exact ⟨i, C, D, hC, hD, hE.symm⟩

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
