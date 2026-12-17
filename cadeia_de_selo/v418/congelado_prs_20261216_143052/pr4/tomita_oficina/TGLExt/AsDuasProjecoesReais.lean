import Mathlib

/-!
# As duas projeções reais (14/12/2026)

Quarta pedra da rota de Rieffel e van Daele. Num espaço de Hilbert real `E`, dois subespaços
`K` e `L` (no uso: `K` e `iK`) em posição padrão, isto é, `K ⊓ L = ⊥` e `(K ⊔ L)ᗮ = ⊥`, com
projeções ortogonais `P` e `Q`. Então:

* `R_injetivo`: `P x + Q x = 0 → x = 0` (`R = P + Q` é injetivo);
* `dois_menos_R_injetivo`: `(x - P x) + (x - Q x) = 0 → x = 0` (`2 - R` é injetivo);
* `★ D_injetivo`: `P x = Q x → x = 0` (`D = P - Q` é injetivo);
* `★ D_cancelavel`: `(P - Q) * X = 0 → X = 0`, a hipótese de cancelamento que o módulo
  `OEsqueletoDasDuasProjecoes` pede.

Com `OSubespacoRealDoPar` (que dá a posição padrão do par `(M, Ω)`), fica provado que os
operadores `R`, `2 - R` e `P - Q` do par não têm núcleo. O que isto NÃO é: ainda não
constrói `T = |P - Q|` nem `J` (raiz quadrada), nem `Δ^{it}`. Não conta passos de máquina;
`AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.AsDuasProjecoesReais

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (K L : Submodule ℝ E) [K.HasOrthogonalProjection] [L.HasOrthogonalProjection]

theorem quadrados_nulos {a b : ℝ} (h : a ^ 2 + b ^ 2 = 0) : a = 0 ∧ b = 0 := by
  have ha : a ^ 2 = 0 := by linarith [sq_nonneg a, sq_nonneg b]
  have hb : b ^ 2 = 0 := by linarith [sq_nonneg a, sq_nonneg b]
  exact ⟨(pow_eq_zero_iff two_ne_zero).mp ha, (pow_eq_zero_iff two_ne_zero).mp hb⟩

/-- `⟨P x, x⟩ = ‖P x‖²`. -/
theorem inner_proj (x : E) :
    inner ℝ (K.starProjection x) x = ‖K.starProjection x‖ ^ 2 := by
  have h : K.starProjection (K.starProjection x) = K.starProjection x :=
    Submodule.starProjection_eq_self_iff.mpr (K.starProjection_apply_mem x)
  calc inner ℝ (K.starProjection x) x
      = inner ℝ (K.starProjection (K.starProjection x)) x := by rw [h]
    _ = inner ℝ (K.starProjection x) (K.starProjection x) :=
        K.inner_starProjection_left_eq_right _ _
    _ = ‖K.starProjection x‖ ^ 2 := real_inner_self_eq_norm_sq _

/-- `⟨x - P x, x⟩ = ‖x - P x‖²`. -/
theorem inner_compl (x : E) :
    inner ℝ (x - K.starProjection x) x = ‖x - K.starProjection x‖ ^ 2 := by
  have h0 : inner ℝ (x - K.starProjection x) (K.starProjection x) = 0 :=
    Submodule.inner_left_of_mem_orthogonal (K.starProjection_apply_mem x)
      (K.sub_starProjection_mem_orthogonal x)
  have hx : (x - K.starProjection x) + K.starProjection x = x := sub_add_cancel x _
  calc inner ℝ (x - K.starProjection x) x
      = inner ℝ (x - K.starProjection x) ((x - K.starProjection x) + K.starProjection x) := by
        rw [hx]
    _ = ‖x - K.starProjection x‖ ^ 2 := by
        rw [inner_add_right, h0, add_zero, real_inner_self_eq_norm_sq]

/-- Quem é morto pelas duas projeções é zero. -/
theorem zero_se_as_duas_matam (hsup : (K ⊔ L)ᗮ = ⊥) (x : E)
    (hP : K.starProjection x = 0) (hQ : L.starProjection x = 0) : x = 0 := by
  have hK : x ∈ Kᗮ := (K.starProjection_apply_eq_zero_iff).mp hP
  have hL : x ∈ Lᗮ := (L.starProjection_apply_eq_zero_iff).mp hQ
  have hx : x ∈ (K ⊔ L)ᗮ := by
    rw [← Submodule.inf_orthogonal]
    exact Submodule.mem_inf.mpr ⟨hK, hL⟩
  rw [hsup] at hx
  exact (Submodule.mem_bot ℝ).mp hx

/-- `R = P + Q` é injetivo. -/
theorem R_injetivo (hsup : (K ⊔ L)ᗮ = ⊥) (x : E)
    (h : K.starProjection x + L.starProjection x = 0) : x = 0 := by
  have h0 : inner ℝ (K.starProjection x + L.starProjection x) x = 0 := by
    rw [h, inner_zero_left]
  rw [inner_add_left, inner_proj, inner_proj] at h0
  obtain ⟨hP, hQ⟩ := quadrados_nulos h0
  exact zero_se_as_duas_matam K L hsup x (norm_eq_zero.mp hP) (norm_eq_zero.mp hQ)

/-- `2 - R` é injetivo. -/
theorem dois_menos_R_injetivo (hinf : K ⊓ L = ⊥) (x : E)
    (h : (x - K.starProjection x) + (x - L.starProjection x) = 0) : x = 0 := by
  have h0 : inner ℝ ((x - K.starProjection x) + (x - L.starProjection x)) x = 0 := by
    rw [h, inner_zero_left]
  rw [inner_add_left, inner_compl, inner_compl] at h0
  obtain ⟨hP, hQ⟩ := quadrados_nulos h0
  have hK : x ∈ K :=
    Submodule.starProjection_eq_self_iff.mp (sub_eq_zero.mp (norm_eq_zero.mp hP)).symm
  have hL : x ∈ L :=
    Submodule.starProjection_eq_self_iff.mp (sub_eq_zero.mp (norm_eq_zero.mp hQ)).symm
  have hx : x ∈ K ⊓ L := Submodule.mem_inf.mpr ⟨hK, hL⟩
  rw [hinf] at hx
  exact (Submodule.mem_bot ℝ).mp hx

/-- ★ `D = P - Q` é injetivo. -/
theorem D_injetivo (hinf : K ⊓ L = ⊥) (hsup : (K ⊔ L)ᗮ = ⊥) (x : E)
    (h : K.starProjection x = L.starProjection x) : x = 0 := by
  have hL : K.starProjection x ∈ L := by
    rw [h]
    exact L.starProjection_apply_mem x
  have hy : K.starProjection x ∈ K ⊓ L :=
    Submodule.mem_inf.mpr ⟨K.starProjection_apply_mem x, hL⟩
  rw [hinf] at hy
  have hP : K.starProjection x = 0 := (Submodule.mem_bot ℝ).mp hy
  have hQ : L.starProjection x = 0 := by rw [← h]; exact hP
  exact zero_se_as_duas_matam K L hsup x hP hQ

/-- ★ `P - Q` é cancelável à esquerda na álgebra de operadores. -/
theorem D_cancelavel (hinf : K ⊓ L = ⊥) (hsup : (K ⊔ L)ᗮ = ⊥) (X : E →L[ℝ] E)
    (h : (K.starProjection - L.starProjection) * X = 0) : X = 0 := by
  refine ContinuousLinearMap.ext fun y => ?_
  have hy : K.starProjection (X y) - L.starProjection (X y) = 0 :=
    congrFun (congrArg DFunLike.coe h) y
  exact D_injetivo K L hinf hsup (X y) (sub_eq_zero.mp hy)

end TGLExt.AsDuasProjecoesReais
