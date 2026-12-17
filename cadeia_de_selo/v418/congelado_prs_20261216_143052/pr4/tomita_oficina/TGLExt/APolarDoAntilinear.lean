import Mathlib

/-!
# A polar do anti-linear (14/12/2026)

Sexta pedra da rota de Rieffel e van Daele: a raiz e a conjugação. Num espaço de Hilbert
complexo `H`:

* `imagem_densa`: um operador limitado auto-adjunto e injetivo tem imagem densa;
* `polar_com_modulo`: se `T` é auto-adjunto e injetivo e `D` é anti-linear com
  `‖D x‖ = ‖T x‖`, existe `J` anti-linear contínuo com `J (T x) = D x` e `‖J y‖ = ‖y‖`
  para todo `y` (uma anti-isometria);
* `★ a_polar_do_antilinear`: se `G ≥ 0` é injetivo e `D` é anti-linear com
  `‖D x‖² = Re ⟨G x, x⟩` (isto é, `D² = G` com `D` simétrico na leitura real), então
  existem `T ≥ 0` com `T² = G` (a raiz, pelo cálculo funcional) e uma anti-isometria `J`
  com `D = J T`.

No uso, `D = P - Q` e `G = D² = R (2 - R)`: daqui saem o `T = |P - Q|` e o `J` do par.
O que isto NÃO é: ainda não prova `J² = 1`, nem `J M J = M′`, nem constrói `Δ^{it}`.
Não conta passos de máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.APolarDoAntilinear

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- Um operador auto-adjunto injetivo tem imagem densa. -/
theorem imagem_densa (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T)
    (hinj : Function.Injective T) : DenseRange (T : H →ₗ[ℂ] H) := by
  have horth : (LinearMap.range (T : H →ₗ[ℂ] H))ᗮ = ⊥ := by
    rw [Submodule.eq_bot_iff]
    intro y hy
    have h := (Submodule.mem_orthogonal _ y).mp hy (T (T y))
      (LinearMap.mem_range_self (T : H →ₗ[ℂ] H) (T y))
    rw [← ContinuousLinearMap.adjoint_inner_right T (T y) y, hsa] at h
    have h0 : T y = 0 := inner_self_eq_zero.mp h
    exact hinj (h0.trans (map_zero T).symm)
  have hcl : (LinearMap.range (T : H →ₗ[ℂ] H)).topologicalClosure = ⊤ :=
    Submodule.topologicalClosure_eq_top_iff.mpr horth
  have hdK : Dense ((LinearMap.range (T : H →ₗ[ℂ] H)) : Set H) :=
    Submodule.dense_iff_topologicalClosure_eq_top.mpr hcl
  refine Dense.mono ?_ hdK
  intro v hv
  obtain ⟨x, rfl⟩ := LinearMap.mem_range.mp hv
  exact ⟨x, rfl⟩

/-- A parte polar: `D = J T` com `J` anti-isometria. -/
theorem polar_com_modulo (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T)
    (hinj : Function.Injective T) (D : H →ₛₗ[starRingEnd ℂ] H)
    (hD : ∀ x, ‖D x‖ = ‖T x‖) :
    ∃ J : H →SL[starRingEnd ℂ] H, (∀ x, J (T x) = D x) ∧ ∀ y, ‖J y‖ = ‖y‖ := by
  have hden := imagem_densa T hsa hinj
  have hbound : ∀ x, ‖D x‖ ≤ 1 * ‖(T : H →ₗ[ℂ] H) x‖ := fun x => by
    rw [one_mul]
    exact (hD x).le
  have hJ : ∀ x, D.extendOfNorm (T : H →ₗ[ℂ] H) (T x) = D x := fun x =>
    LinearMap.extendOfNorm_eq hden ⟨1, hbound⟩ x
  refine ⟨D.extendOfNorm (T : H →ₗ[ℂ] H), hJ, ?_⟩
  have h := hden.equalizer
    (continuous_norm.comp (D.extendOfNorm (T : H →ₗ[ℂ] H)).continuous) continuous_norm
    (funext fun x => by
      show ‖D.extendOfNorm (T : H →ₗ[ℂ] H) (T x)‖ = ‖T x‖
      rw [hJ x]
      exact hD x)
  exact fun y => congrFun h y

/-- `‖T x‖² = Re ⟨T² x, x⟩` para `T` auto-adjunto. -/
theorem norma_da_raiz (T G : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T)
    (hTT : T * T = G) (x : H) : ‖T x‖ ^ 2 = RCLike.re (inner ℂ (G x) x) := by
  have hGx : G x = T (T x) := congrFun (congrArg DFunLike.coe hTT.symm) x
  have h1 : inner ℂ (G x) x = inner ℂ (T x) (T x) := by
    rw [hGx, ← ContinuousLinearMap.adjoint_inner_left T x (T x), hsa]
  rw [h1]
  exact norm_sq_eq_re_inner (𝕜 := ℂ) (T x)

/-- ★ A decomposição polar de um anti-linear `D` com `D² = G ≥ 0` injetivo. -/
theorem a_polar_do_antilinear (G : H →L[ℂ] H) (hG : 0 ≤ G) (hinj : Function.Injective G)
    (D : H →ₛₗ[starRingEnd ℂ] H)
    (hD : ∀ x, ‖D x‖ ^ 2 = RCLike.re (inner ℂ (G x) x)) :
    ∃ (T : H →L[ℂ] H) (J : H →SL[starRingEnd ℂ] H),
      0 ≤ T ∧ T * T = G ∧ (∀ x, J (T x) = D x) ∧ ∀ y, ‖J y‖ = ‖y‖ := by
  have hT0 : 0 ≤ CFC.sqrt G := CFC.sqrt_nonneg G
  have hTT : CFC.sqrt G * CFC.sqrt G = G := CFC.sqrt_mul_sqrt_self G hG
  have hsa : ContinuousLinearMap.adjoint (CFC.sqrt G) = CFC.sqrt G :=
    ContinuousLinearMap.isSelfAdjoint_iff'.mp (IsSelfAdjoint.of_nonneg hT0)
  have hGx : ∀ x, G x = CFC.sqrt G (CFC.sqrt G x) := fun x =>
    congrFun (congrArg DFunLike.coe hTT.symm) x
  have hinjT : Function.Injective (CFC.sqrt G : H →L[ℂ] H) := by
    intro x y hxy
    apply hinj
    rw [hGx x, hGx y, hxy]
  have hDT : ∀ x, ‖D x‖ = ‖CFC.sqrt G x‖ := by
    intro x
    have h2 : ‖D x‖ ^ 2 = ‖CFC.sqrt G x‖ ^ 2 := by
      rw [hD x, norma_da_raiz (CFC.sqrt G) G hsa hTT x]
    calc ‖D x‖ = Real.sqrt (‖D x‖ ^ 2) := (Real.sqrt_sq (norm_nonneg _)).symm
      _ = Real.sqrt (‖CFC.sqrt G x‖ ^ 2) := by rw [h2]
      _ = ‖CFC.sqrt G x‖ := Real.sqrt_sq (norm_nonneg _)
  obtain ⟨J, hJ, hiso⟩ := polar_com_modulo (CFC.sqrt G) hsa hinjT D hDT
  exact ⟨CFC.sqrt G, J, hT0, hTT, hJ, hiso⟩

end TGLExt.APolarDoAntilinear
