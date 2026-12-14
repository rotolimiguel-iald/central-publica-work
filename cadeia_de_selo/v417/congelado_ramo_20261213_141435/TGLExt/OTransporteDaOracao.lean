import Mathlib
import TGLExt.AOracaoEConjugacaoNoComutante

/-!
# O transporte da oração (13/12/2026)

Um isomorfismo de álgebras complexas leva comutante em comutante e leva uma oração numa
oração. Logo, se a oração leva um conjunto no seu comutante de um lado, a oração
transportada leva a imagem do conjunto no comutante da imagem do outro lado.

* `iso_leva_comutante`: `e '' S′ = (e '' S)′`.
* `transporte`: a oração `b ↦ e (conj (e⁻¹ b))`.
* `★ transporte_leva_no_comutante`: `conj '' S = S′` implica
  `(transporte e).conj '' (e '' S) = (e '' S)′`.

É o que permite levar o teorema de Tomita da forma GNS para qualquer representação
unitariamente equivalente. Puramente algébrico; não conta passos de máquina.
-/

set_option autoImplicit false

namespace TGLExt.OTransporteDaOracao

open TGLExt.AOracaoEConjugacaoNoComutante

variable {A B : Type*} [Ring A] [Algebra ℂ A] [Ring B] [Algebra ℂ B]

/-- Um isomorfismo de álgebras leva comutante em comutante. -/
theorem iso_leva_comutante (e : A ≃ₐ[ℂ] B) (S : Set A) :
    e '' comutante S = comutante (e '' S) := by
  ext w
  constructor
  · rintro ⟨y, hy, rfl⟩ v ⟨x, hx, rfl⟩
    rw [← map_mul, ← map_mul, hy x hx]
  · intro hw
    refine ⟨e.symm w, ?_, e.apply_symm_apply w⟩
    intro x hx
    apply e.injective
    rw [map_mul, map_mul, e.apply_symm_apply]
    exact hw (e x) ⟨x, hx, rfl⟩

/-- A oração transportada por um isomorfismo de álgebras. -/
def transporte (e : A ≃ₐ[ℂ] B) (o : Oracao A) : Oracao B where
  conj b := e (o.conj (e.symm b))
  involucao := by
    intro b
    simp only [e.symm_apply_apply, o.involucao, e.apply_symm_apply]
  multiplicativa := by
    intro x y
    simp only [map_mul, o.multiplicativa]
  aditiva := by
    intro x y
    simp only [map_add, o.aditiva]
  antilinear := by
    intro z x
    simp only [map_smul, o.antilinear]

theorem transporte_conj (e : A ≃ₐ[ℂ] B) (o : Oracao A) (b : B) :
    (transporte e o).conj b = e (o.conj (e.symm b)) := rfl

/-- ★ A oração transportada leva a imagem no comutante da imagem. -/
theorem transporte_leva_no_comutante (e : A ≃ₐ[ℂ] B) (o : Oracao A) (S : Set A)
    (h : o.conj '' S = comutante S) :
    (transporte e o).conj '' (e '' S) = comutante (e '' S) := by
  rw [← iso_leva_comutante, ← h]
  ext w
  constructor
  · rintro ⟨_, ⟨x, hx, rfl⟩, rfl⟩
    exact ⟨o.conj x, ⟨x, hx, rfl⟩, by rw [transporte_conj, e.symm_apply_apply]⟩
  · rintro ⟨_, ⟨x, hx, rfl⟩, rfl⟩
    exact ⟨e x, ⟨x, hx, rfl⟩, by rw [transporte_conj, e.symm_apply_apply]⟩

end TGLExt.OTransporteDaOracao
