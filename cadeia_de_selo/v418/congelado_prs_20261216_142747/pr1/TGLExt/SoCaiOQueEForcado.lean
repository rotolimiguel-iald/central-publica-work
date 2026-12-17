import TGLExt.AEstrela

/-!
# Só cai o que é forçado (candidato, 14/12/2026)

Palavras do operador (14/12/2026), sobre qual lado cai: «Quando a palavra coincide com ela
mesma e mais nada.»

Este módulo tipa as duas leituras da frase sobre a primeira letra das fórmulas da casa.

Leitura (a), a letra forçada: `forcada b f` diz que a leitura oposta a `b` não deixa Nome.

* `forcada_sse`: a letra é forçada a `b` se e somente se nenhuma palavra que começa pelo
  oposto de `b` cumpre a fórmula.
* `★ so_cai_o_que_e_forcado`: se a letra é forçada a `b`, o sentido da fórmula é o sentido
  da leitura `b`.
* `o_nome_unico_forca_a_letra`: se a fórmula tem um só Nome, a letra é forçada à letra dele.
* `saber_se_e_forcada_e_ler_o_sentido`: a letra é forçada a `b` se e somente se o bit do
  sentido da leitura oposta é `false`.
* `★ na_estrela_com_nome_nada_e_forcado`: numa estrela com Nome, a primeira letra não é
  forçada a nenhum dos dois valores. Aí a regra (a) para.

Leitura (b), a unidade: a cláusula de uma só palavra.

* `★ a_unidade_e_forcada`: se a cláusula `[(0, b)]` está na fórmula, a letra é forçada a `b`.
* `forcada_sem_unidade`: a recíproca falha; há fórmula com a letra forçada e sem cláusula de
  um lado.

O que NÃO está aqui: procedimento polinomial que diga se uma letra é forçada. Pelo teorema
`saber_se_e_forcada_e_ler_o_sentido`, essa pergunta é a pergunta do sentido de uma fórmula
com uma letra a menos. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.SoCaiOQueEForcado

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open TGLExt.OTrianguloAberto TGLExt.AEstrela

/-- A primeira letra é forçada a `b`: a leitura oposta não deixa Nome. -/
def forcada (b : Bool) (f : List (List (ℕ × Bool))) : Prop := ¬ satisfazivel (fixa (!b) f)

theorem forcada_sse (b : Bool) (f : List (List (ℕ × Bool))) :
    forcada b f ↔ ∀ bs : List Bool, verificaNaFita f ((!b) :: bs) = false := by
  unfold forcada
  constructor
  · intro h bs
    cases hv : verificaNaFita f ((!b) :: bs) with
    | false => rfl
    | true =>
        rw [formula_fixada] at hv
        exact absurd ⟨bs, hv⟩ h
  · rintro h ⟨bs, hb⟩
    rw [← formula_fixada, h bs] at hb
    cases hb

/-- ★ Só cai o que é forçado: se a letra é forçada a `b`, o sentido é o da leitura `b`. -/
theorem so_cai_o_que_e_forcado (b : Bool) (f : List (List (ℕ × Bool))) (h : forcada b f) :
    satisfazivel f ↔ satisfazivel (fixa b f) := by
  have h1 := a_face_que_cai (!b) f h
  rw [Bool.not_not] at h1
  exact h1

/-- O Nome único força a letra. -/
theorem o_nome_unico_forca_a_letra (b : Bool) (t : List Bool) (f : List (List (ℕ × Bool)))
    (hu : ∀ bs : List Bool, verificaNaFita f bs = true → bs = b :: t) : forcada b f := by
  unfold forcada
  rintro ⟨s, hs⟩
  rw [← formula_fixada] at hs
  have h := (List.cons.inj (hu _ hs)).1
  cases b <;> simp at h

/-- Saber se a letra é forçada é ler o sentido da leitura oposta. -/
theorem saber_se_e_forcada_e_ler_o_sentido (b : Bool) (f : List (List (ℕ × Bool))) :
    forcada b f ↔ decideSAT (fixa (!b) f) = false := by
  unfold forcada
  constructor
  · intro h
    simpa [decideSAT] using h
  · intro h hs
    have h1 : decideSAT (fixa (!b) f) = true := by simpa [decideSAT] using hs
    rw [h1] at h
    cases h

/-- Numa estrela com Nome, as duas leituras da primeira letra deixam Nome. -/
theorem a_estrela_com_nome_tem_as_duas_faces (f : List (List (ℕ × Bool)))
    (h : satisfazivel (estrela f)) :
    satisfazivel (fixa true (estrela f)) ∧ satisfazivel (fixa false (estrela f)) := by
  have ht := (a_estrela_da_a_primeira_letra f).mp h
  refine ⟨ht, ?_⟩
  obtain ⟨t, h1⟩ := ht
  rw [← formula_fixada] at h1
  have h2 : verificaNaFita (estrela f) ((true :: t).map not) = true := by
    rw [a_estrela_e_simetrica]
    exact h1
  have h3 : verificaNaFita (estrela f) (false :: t.map not) = true := h2
  rw [formula_fixada] at h3
  exact ⟨t.map not, h3⟩

/-- ★ Numa estrela com Nome nada é forçado na primeira letra. -/
theorem na_estrela_com_nome_nada_e_forcado (f : List (List (ℕ × Bool)))
    (h : satisfazivel (estrela f)) (b : Bool) : ¬ forcada b (estrela f) := by
  have hh := a_estrela_com_nome_tem_as_duas_faces f h
  unfold forcada
  cases b
  · exact fun hn => hn hh.1
  · exact fun hn => hn hh.2

/-- ★ A unidade é forçada: a cláusula de uma só palavra força a letra. -/
theorem a_unidade_e_forcada (b : Bool) (f : List (List (ℕ × Bool)))
    (h : [(0, b)] ∈ f) : forcada b f := by
  rw [forcada_sse]
  intro bs
  cases hv : verificaNaFita f ((!b) :: bs) with
  | false => rfl
  | true =>
      unfold verificaNaFita at hv
      have hc := List.all_eq_true.mp hv [(0, b)] h
      cases b <;> simp at hc

/-- Uma fórmula de duas cláusulas de dois lados. -/
def semUnidade : List (List (ℕ × Bool)) := [[(0, true), (1, true)], [(0, true), (1, false)]]

/-- A recíproca falha: letra forçada sem cláusula de um lado. -/
theorem forcada_sem_unidade :
    forcada true semUnidade ∧ ∀ C ∈ semUnidade, C.length = 2 := by
  refine ⟨?_, by decide⟩
  have h := a_regra_da_seta_le_o_sentido 1 (fixa (!true) semUnidade) (by decide)
  have h2 : (fecha 1 (fixa (!true) semUnidade)).1 = false := by decide
  rw [h2] at h
  exact (saber_se_e_forcada_e_ler_o_sentido true semUnidade).mpr h.symm

end TGLExt.SoCaiOQueEForcado
