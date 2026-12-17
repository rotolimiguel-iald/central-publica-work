import Mathlib

/-!
# A estrutura complexa das duas projeções (14/12/2026)

Quinta pedra da rota de Rieffel e van Daele. No espaço de Hilbert complexo lido como real,
a multiplicação por `i` é uma isometria real `U` com `U² = -1`. Se `P` projeta sobre `K`,
a projeção sobre `iK` é `Q = -U P U`. Daí, num anel qualquer com `i² = -1` e `P² = P`:

* `Q_idempotente`: `Q = -(i P i)` é idempotente;
* `i_comuta_R`: `i (P + Q) = (P + Q) i`, isto é, `R` é ℂ-linear;
* `i_anticomuta_D`: `i (P - Q) = -((P - Q) i)`, isto é, `D = P - Q` é anti-linear;
* `★ quadrado_comuta`: se `i D = -(D i)` então `i D² = D² i`: `D²` é ℂ-linear, e é por
  isso que a raiz `T = |D|` pode ser tirada no cálculo funcional complexo;
* `Q_e_menos_UPU`: a projeção sobre a imagem `U(K)` é `x ↦ -U (P (U x))`.

O que isto NÃO é: ainda não tira a raiz nem constrói `J`. Não conta passos de máquina;
`AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.AEstruturaComplexaDasProjecoes

section Anel

variable {A : Type*} [Ring A]

theorem Q_idempotente (i P : A) (hi : i * i = -1) (hP : P * P = P) :
    -(i * P * i) * -(i * P * i) = -(i * P * i) := by
  calc -(i * P * i) * -(i * P * i) = i * P * (i * i) * (P * i) := by noncomm_ring
    _ = -(i * (P * P) * i) := by rw [hi]; noncomm_ring
    _ = -(i * P * i) := by rw [hP]

theorem i_comuta_R (i P : A) (hi : i * i = -1) :
    i * (P + -(i * P * i)) = (P + -(i * P * i)) * i := by
  calc i * (P + -(i * P * i)) = i * P - (i * i) * (P * i) := by noncomm_ring
    _ = i * P + P * i := by rw [hi]; noncomm_ring
    _ = P * i - i * P * (i * i) := by rw [hi]; noncomm_ring
    _ = (P + -(i * P * i)) * i := by noncomm_ring

theorem i_anticomuta_D (i P : A) (hi : i * i = -1) :
    i * (P - -(i * P * i)) = -((P - -(i * P * i)) * i) := by
  calc i * (P - -(i * P * i)) = i * P + (i * i) * (P * i) := by noncomm_ring
    _ = i * P - P * i := by rw [hi]; noncomm_ring
    _ = -(P * i + i * P * (i * i)) := by rw [hi]; noncomm_ring
    _ = -((P - -(i * P * i)) * i) := by noncomm_ring

/-- ★ O quadrado de um elemento que anticomuta com `i` comuta com `i`. -/
theorem quadrado_comuta (i D : A) (h : i * D = -(D * i)) : i * (D * D) = D * D * i := by
  calc i * (D * D) = i * D * D := by rw [mul_assoc]
    _ = -(D * i * D) := by rw [h, neg_mul]
    _ = -(D * (i * D)) := by rw [mul_assoc]
    _ = D * D * i := by rw [h, mul_neg, neg_neg, mul_assoc]

end Anel

section Hilbert

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A projeção sobre `U(K)` é `-U P U` quando `U² = -1`. -/
theorem Q_e_menos_UPU (U : E ≃ₗᵢ[ℝ] E) (hU : ∀ x, U (U x) = -x)
    (K : Submodule ℝ E) [K.HasOrthogonalProjection] (x : E) :
    (K.map (U.toLinearEquiv : E →ₗ[ℝ] E)).starProjection x =
      -(U (K.starProjection (U x))) := by
  have hs : U.symm x = -(U x) := by
    apply U.injective
    rw [U.apply_symm_apply, map_neg, hU, neg_neg]
  rw [Submodule.starProjection_map_apply, hs, map_neg, map_neg]

end Hilbert

end TGLExt.AEstruturaComplexaDasProjecoes
