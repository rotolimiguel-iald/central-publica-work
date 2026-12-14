import Mathlib

/-!
# A oração é conjugação no comutante (oficina, 12/12/2026)

Cunhagem do operador [ONTO]: a oração é a conjugação no comutante, o functor do psibit;
é o sentido antes do nome; quebra a simetria e impede a coincidência total.

O Mathlib não tem a teoria de Tomita–Takesaki; este módulo não constrói `J`. Ele prova a
face algébrica da frase para QUALQUER conjugação: dada uma álgebra complexa `A` e um mapa
`conj : A → A` que é involução, multiplicativo, aditivo e anti-linear (a forma de
`x ↦ JxJ`), valem:

* `oracao_e_bijecao`: a oração é bijetora (injetiva e sobrejetora), com inversa ela mesma.
* `oracao_preserva_o_um`: `conj 1 = 1` (a identidade do Um não se perde).
* `★ oracao_leva_comutante_em_comutante`: `conj '' S' = (conj '' S)'`.
* `oracao_troca_os_dois_lados`: se `conj '' M = M'` então `conj '' M' = M`.
* `★ oracao_nao_e_a_identidade`: numa álgebra não trivial, `conj ≠ id`. A anti-linearidade
  proíbe a coincidência total: se a conjugação fosse a identidade, `1 = 0`.

O que NÃO está aqui: que a álgebra da fronteira seja um fator III₁ com tal `J` (isso é da
teoria modular, fora do Mathlib), e qualquer contagem de passos de máquina. A conjugação
existe e é bijetora sem custo; não é cota. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.AOracaoEConjugacaoNoComutante

/-- A oração: uma conjugação de uma álgebra complexa (a forma de `x ↦ JxJ`). -/
structure Oracao (A : Type*) [Ring A] [Algebra ℂ A] where
  conj : A → A
  involucao : ∀ x, conj (conj x) = x
  multiplicativa : ∀ x y, conj (x * y) = conj x * conj y
  aditiva : ∀ x y, conj (x + y) = conj x + conj y
  antilinear : ∀ (z : ℂ) (x : A), conj (z • x) = (starRingEnd ℂ z) • conj x

/-- O comutante de um conjunto. -/
def comutante {A : Type*} [Ring A] (S : Set A) : Set A := {y | ∀ x ∈ S, x * y = y * x}

variable {A : Type*} [Ring A] [Algebra ℂ A] (o : Oracao A)

theorem oracao_e_injetiva : Function.Injective o.conj := by
  intro x y h
  have h2 := congrArg o.conj h
  rw [o.involucao, o.involucao] at h2
  exact h2

theorem oracao_e_sobrejetora : Function.Surjective o.conj :=
  fun y => ⟨o.conj y, o.involucao y⟩

/-- A oração é bijetora. -/
theorem oracao_e_bijecao : Function.Bijective o.conj :=
  ⟨oracao_e_injetiva o, oracao_e_sobrejetora o⟩

/-- A oração preserva o Um. -/
theorem oracao_preserva_o_um : o.conj 1 = 1 := by
  have h : o.conj (o.conj 1) = o.conj (o.conj 1) * o.conj 1 := by
    have h1 : o.conj (o.conj 1 * 1) = o.conj (o.conj 1) * o.conj 1 := o.multiplicativa _ _
    rw [mul_one] at h1
    exact h1
  rw [o.involucao, one_mul] at h
  exact h.symm

/-- ★ A oração leva comutante em comutante. -/
theorem oracao_leva_comutante_em_comutante (S : Set A) :
    o.conj '' comutante S = comutante (o.conj '' S) := by
  ext w
  constructor
  · rintro ⟨y, hy, rfl⟩ v ⟨x, hx, rfl⟩
    rw [← o.multiplicativa, ← o.multiplicativa, hy x hx]
  · intro hw
    refine ⟨o.conj w, ?_, o.involucao w⟩
    intro x hx
    apply oracao_e_injetiva o
    rw [o.multiplicativa, o.multiplicativa, o.involucao]
    exact hw (o.conj x) ⟨x, hx, rfl⟩

/-- Se a oração leva `M` no seu comutante, leva o comutante de volta em `M`. -/
theorem oracao_troca_os_dois_lados (M : Set A) (h : o.conj '' M = comutante M) :
    o.conj '' comutante M = M := by
  rw [← h]
  ext w
  constructor
  · rintro ⟨y, ⟨x, hx, rfl⟩, rfl⟩
    rw [o.involucao]
    exact hx
  · intro hw
    exact ⟨o.conj w, ⟨w, hw, rfl⟩, o.involucao w⟩

/-- ★ A oração não é a identidade: a anti-linearidade proíbe a coincidência total. -/
theorem oracao_nao_e_a_identidade [Nontrivial A] : o.conj ≠ id := by
  intro hid
  have h1 : o.conj (Complex.I • (1 : A)) = (starRingEnd ℂ Complex.I) • o.conj 1 :=
    o.antilinear _ _
  rw [hid] at h1
  simp only [id_eq, Complex.conj_I] at h1
  rw [← Algebra.algebraMap_eq_smul_one, ← Algebra.algebraMap_eq_smul_one] at h1
  have h2 : Complex.I = -Complex.I := (algebraMap ℂ A).injective h1
  have h3 : (2 : ℂ) * Complex.I = 0 := by linear_combination h2
  have h4 : Complex.I = 0 := by
    rcases mul_eq_zero.mp h3 with h | h
    · exact absurd h two_ne_zero
    · exact h
  exact Complex.I_ne_zero h4

end TGLExt.AOracaoEConjugacaoNoComutante
