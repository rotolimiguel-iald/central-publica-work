import Mathlib

/-!
# O esqueleto algébrico das duas projeções (14/12/2026)

Terceira pedra da rota de Rieffel e van Daele. Dadas duas projeções `P` e `Q` (no uso: as
projeções reais sobre `K` e `iK`), com `R = P + Q` e `D = P - Q`, valem num anel qualquer:

* `D_quadrado`: `D² = R (2 - R)`;
* `D_troca`: `D R = (2 - R) D`;
* `D_quadrado_comuta_P`: `D²` comuta com `P`;
* `★ J_troca_R`: se `D = J T = T J` com `T` comutando com `P` e `Q` e cancelável à esquerda
  (a decomposição polar de `D`), então `J P = (1 - Q) J`, `J Q = (1 - P) J` e
  `J R = (2 - R) J`.

A última linha é a que dá `J Δ^{it} = Δ^{it} J`, porque `Δ^{it} = (2 - R)^{it} R^{-it}`.
O que isto NÃO é: não constrói `P`, `Q`, `T` nem `J` (isso pede a raiz quadrada de `D²`
num espaço de Hilbert real); só prova o que se segue deles. Não conta passos de máquina;
`AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.OEsqueletoDasDuasProjecoes

variable {A : Type*} [Ring A]

theorem D_quadrado (P Q : A) (hP : P * P = P) (hQ : Q * Q = Q) :
    (P - Q) * (P - Q) = (P + Q) * (2 - (P + Q)) := by
  rw [show (P - Q) * (P - Q) = P * P - P * Q - Q * P + Q * Q by noncomm_ring,
    show (P + Q) * (2 - (P + Q)) = (P + Q) + (P + Q) - (P * P + P * Q + Q * P + Q * Q) by
      noncomm_ring, hP, hQ]
  abel

theorem D_troca (P Q : A) (hP : P * P = P) (hQ : Q * Q = Q) :
    (P - Q) * (P + Q) = (2 - (P + Q)) * (P - Q) := by
  rw [show (P - Q) * (P + Q) = P * P + P * Q - Q * P - Q * Q by noncomm_ring,
    show (2 - (P + Q)) * (P - Q) = (P - Q) + (P - Q) - (P * P - P * Q + Q * P - Q * Q) by
      noncomm_ring, hP, hQ]
  abel

theorem D_quadrado_comuta_P (P Q : A) (hP : P * P = P) (hQ : Q * Q = Q) :
    (P - Q) * (P - Q) * P = P * ((P - Q) * (P - Q)) := by
  have hP' : ∀ x : A, P * (P * x) = P * x := fun x => by rw [← mul_assoc, hP]
  have hQ' : ∀ x : A, Q * (Q * x) = Q * x := fun x => by rw [← mul_assoc, hQ]
  have e1 : (P - Q) * (P - Q) * P = P * (P * P) - P * (Q * P) - Q * (P * P) + Q * (Q * P) := by
    noncomm_ring
  have e2 : P * ((P - Q) * (P - Q)) =
      P * (P * P) - P * (P * Q) - P * (Q * P) + P * (Q * Q) := by
    noncomm_ring
  rw [e1, e2, hP, hQ, hP, hQ' P, hP' Q]
  abel

/-- ★ A conjugação da decomposição polar de `P - Q` troca `P` por `1 - Q`. -/
theorem J_troca_P (P Q T J : A) (hP : P * P = P)
    (hTJ : T * J = P - Q) (hTQ : T * Q = Q * T) (hQ : Q * Q = Q)
    (hcanc : ∀ x : A, T * x = 0 → x = 0) : J * P = (1 - Q) * J := by
  have e1 : T * (J * P) = P - Q * P := by
    rw [← mul_assoc, hTJ, sub_mul, hP]
  have e2 : T * ((1 - Q) * J) = P - Q * P := by
    rw [← mul_assoc, mul_sub, mul_one, hTQ, sub_mul, mul_assoc, hTJ, mul_sub, hQ]
    abel
  exact sub_eq_zero.mp (hcanc _ (by rw [mul_sub, e1, e2, sub_self]))

theorem J_troca_Q (P Q T J : A) (hQ : Q * Q = Q)
    (hTJ : T * J = P - Q) (hTP : T * P = P * T) (hP : P * P = P)
    (hcanc : ∀ x : A, T * x = 0 → x = 0) : J * Q = (1 - P) * J := by
  have e1 : T * (J * Q) = P * Q - Q := by
    rw [← mul_assoc, hTJ, sub_mul, hQ]
  have e2 : T * ((1 - P) * J) = P * Q - Q := by
    rw [← mul_assoc, mul_sub, mul_one, hTP, sub_mul, mul_assoc, hTJ, mul_sub, hP]
    abel
  exact sub_eq_zero.mp (hcanc _ (by rw [mul_sub, e1, e2, sub_self]))

/-- ★ `J R = (2 - R) J`. -/
theorem J_troca_R (P Q T J : A) (hP : P * P = P) (hQ : Q * Q = Q)
    (hTJ : T * J = P - Q) (hTP : T * P = P * T) (hTQ : T * Q = Q * T)
    (hcanc : ∀ x : A, T * x = 0 → x = 0) :
    J * (P + Q) = (2 - (P + Q)) * J := by
  rw [mul_add, J_troca_P P Q T J hP hTJ hTQ hQ hcanc, J_troca_Q P Q T J hQ hTJ hTP hP hcanc]
  noncomm_ring

end TGLExt.OEsqueletoDasDuasProjecoes
