import TGLExt.ATomitaOndeHaTraco

/-!
# A conjugação inverte o gradiente onde há traço

Em toda álgebra-* complexa com traço e densidade invertível (`PesoComTraco`), a conjugação
modular `J x = k x* k⁻¹` troca o operador modular pelo seu inverso e troca o sinal de todo
gradiente que comuta com a densidade:

* `J_D_J`: `J Δ^{1/2} J = Δ^{-1/2}`.
* `J_Delta_J`: `J Δ J = Δ⁻¹`.
* `Delta_J_Delta_J`: `Δ J Δ J = 1`.
* `★ J_inverte_o_gradiente`: para todo `g` auto-adjunto que comuta com a raiz da densidade, a
  derivação `K x = g x − x g` satisfaz `J K J = −K`.

O que NÃO está aqui: a dimensão infinita, o tipo III₁ e qualquer contagem de passos de máquina.
-/

set_option autoImplicit false

namespace TGLExt.CandidataJInverteOGradiente

open TGLExt.ATomitaOndeHaTraco

variable {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A]
variable (W : PesoComTraco A)

/-- `J Δ^{1/2} J = Δ^{-1/2}`. -/
theorem J_D_J (x : A) : W.J (W.D (W.J x)) = W.Di x := by
  simp only [PesoComTraco.J, PesoComTraco.D, PesoComTraco.Di, mul_assoc, star_mul, star_star,
    PesoComTraco.star_k, PesoComTraco.star_ki, PesoComTraco.k_ki, PesoComTraco.k_ki_mul, mul_one]

/-- `J Δ J = Δ⁻¹`. -/
theorem J_Delta_J (x : A) : W.J (W.Delta (W.J x)) = W.Di (W.Di x) := by
  simp only [PesoComTraco.J, PesoComTraco.Delta, PesoComTraco.Di, mul_assoc, star_mul, star_star,
    PesoComTraco.star_k, PesoComTraco.star_ki, PesoComTraco.k_ki, PesoComTraco.k_ki_mul, mul_one]

/-- `Δ J Δ J = 1`: aplicar o operador modular, conjugar, aplicar e conjugar devolve o ponto. -/
theorem Delta_J_Delta_J (x : A) : W.Delta (W.J (W.Delta (W.J x))) = x := by
  rw [J_Delta_J, ← PesoComTraco.D_D, PesoComTraco.D_Di, PesoComTraco.D_Di]

/-- ★ A conjugação inverte o gradiente: se `g` é auto-adjunto e comuta com a raiz da densidade,
    a derivação `K x = g x − x g` satisfaz `J (K (J x)) = −K x`. -/
theorem J_inverte_o_gradiente (g : A) (hg : star g = g) (hk : g * W.k = W.k * g) (x : A) :
    W.J (g * W.J x - W.J x * g) = -(g * x - x * g) := by
  have h3 : W.k * (g * W.ki) = g := by
    rw [← mul_assoc, ← hk, mul_assoc, W.k_ki, mul_one]
  have h2 : ∀ y : A, W.k * (g * (W.ki * y)) = g * y := by
    intro y
    rw [← mul_assoc, ← hk, mul_assoc, W.k_ki_mul]
  simp only [PesoComTraco.J, star_sub, star_mul, star_star, hg, PesoComTraco.star_k,
    PesoComTraco.star_ki, mul_sub, sub_mul, mul_assoc, PesoComTraco.k_ki, PesoComTraco.k_ki_mul,
    mul_one, h3, h2]
  rw [neg_sub]

end TGLExt.CandidataJInverteOGradiente

#print axioms TGLExt.CandidataJInverteOGradiente.J_D_J
#print axioms TGLExt.CandidataJInverteOGradiente.J_Delta_J
#print axioms TGLExt.CandidataJInverteOGradiente.Delta_J_Delta_J
#print axioms TGLExt.CandidataJInverteOGradiente.J_inverte_o_gradiente
