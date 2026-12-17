import TGLExt.AConjugacaoDasDuasProjecoes
import TGLExt.V350AntiunitaryPositiveConjugation

/-!
# O J é uma involução (15/12/2026)

Oitava pedra da rota de Rieffel e van Daele. Sejam `T ≥ 0` com `T² = G`, `J` uma
anti-isometria com `J T = D`, e `D` com `D² = G`, simétrico na leitura real e injetivo
(é o que `AConjugacaoDasDuasProjecoes` entrega para `D = P - Q`). Então:

* `J` é sobrejetor (logo anti-unitário);
* `J G = G J`;
* `★ J T = T J` (pela unicidade da raiz positiva, conjugada por `J`);
* `★ J² = 1`.

`★ a_conjugacao_e_uma_involucao` junta tudo para `D = dif P`: de um operador ℝ-linear
contínuo `P`, simétrico na leitura real e com `dif P` injetivo, saem `T ≥ 0` e `J`
anti-unitário com `J² = 1`, `J T = T J` e `D = J T`.

O que isto NÃO é: ainda não prova `J M J = M′`, nem constrói `Δ^{it}`. Não conta passos de
máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.OJEUmaInvolucao

open TGLExt.APolarDoAntilinear TGLExt.AConjugacaoDasDuasProjecoes
open TGLV350.Regular ChatgptAudit.Continuous050

noncomputable section

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- ★ A conjugação da polar é uma involução anti-unitária que comuta com o módulo. -/
theorem J_e_involucao (G T : H →L[ℂ] H) (hT0 : 0 ≤ T) (hTT : T * T = G)
    (J : H →SL[starRingEnd ℂ] H) (hiso : ∀ y, ‖J y‖ = ‖y‖)
    (D : H → H) (hJ : ∀ x, J (T x) = D x) (hDD : ∀ x, D (D x) = G x)
    (hinjD : ∀ x, D x = 0 → x = 0) :
    Function.Surjective J ∧ (∀ y, J (G y) = G (J y)) ∧ (∀ x, J (T x) = T (J x)) ∧
      ∀ y, J (J y) = y := by
  have hsT : IsSelfAdjoint T := IsSelfAdjoint.of_nonneg hT0
  have hsaT : ContinuousLinearMap.adjoint T = T :=
    ContinuousLinearMap.isSelfAdjoint_iff'.mp hsT
  have hsG : IsSelfAdjoint G := by
    rw [isSelfAdjoint_iff, ← hTT, star_mul, hsT.star_eq]
  have hsaG : ContinuousLinearMap.adjoint G = G :=
    ContinuousLinearMap.isSelfAdjoint_iff'.mp hsG
  have hGx : ∀ x, G x = T (T x) := fun x => congrFun (congrArg DFunLike.coe hTT.symm) x
  have hGinj : Function.Injective G := by
    rw [injective_iff_map_eq_zero]
    intro x hx
    rw [← hDD x] at hx
    exact hinjD x (hinjD (D x) hx)
  have hTinj : Function.Injective T := by
    intro x y hxy
    apply hGinj
    rw [hGx x, hGx y, hxy]
  have hdenG := imagem_densa G hsaG hGinj
  have hdenT := imagem_densa T hsaT hTinj
  -- J é sobrejetor
  have hdenJ : Dense (Set.range J) := by
    refine Dense.mono ?_ hdenG
    rintro v ⟨x, rfl⟩
    exact ⟨T (D x), (hJ (D x)).trans (hDD x)⟩
  have hisom : Isometry J := AddMonoidHomClass.isometry_of_norm J hiso
  have hclosed : IsClosed (Set.range J) := hisom.isClosedEmbedding.isClosed_range
  have hsurj : Function.Surjective J := by
    rw [← Set.range_eq_univ, ← hclosed.closure_eq, hdenJ.closure_eq]
  -- J G = G J
  have hTG : ∀ x, G (T x) = T (G x) := fun x => by rw [hGx (T x), hGx x]
  have hJG : ∀ y, J (G y) = G (J y) := by
    have h := hdenT.equalizer (J.continuous.comp G.continuous) (G.continuous.comp J.continuous)
      (funext fun x => by
        show J (G (T x)) = G (J (T x))
        calc J (G (T x)) = J (T (G x)) := by rw [hTG]
          _ = D (G x) := hJ (G x)
          _ = D (D (D x)) := by rw [hDD x]
          _ = G (D x) := hDD (D x)
          _ = G (J (T x)) := by rw [hJ x])
    exact fun y => congrFun h y
  -- J T = T J, pela unicidade da raiz
  obtain ⟨U, hU⟩ : ∃ U : H ≃ₛₗᵢ[starRingEnd ℂ] H, ∀ x, U x = J x :=
    ⟨LinearIsometryEquiv.ofSurjective
      (⟨(J : H →ₛₗ[starRingEnd ℂ] H), hiso⟩ : H →ₛₗᵢ[starRingEnd ℂ] H) hsurj, fun _ => rfl⟩
  have hconj : antiunitaryConjugate U G = G := by
    refine ContinuousLinearMap.ext fun y => ?_
    rw [antiunitaryConjugate_apply, hU, hJG, ← hU, U.apply_symm_apply]
  have h1 : CFC.sqrt G = T := by
    apply CFC.sqrt_unique
    · exact hTT
    · exact hT0
  have h2 : CFC.sqrt G = antiunitaryConjugate U T := by
    apply CFC.sqrt_unique
    · rw [← antiunitaryConjugate_mul, hTT, hconj]
    · exact antiunitaryConjugate_nonneg U T hT0
  have hTU : T = antiunitaryConjugate U T := h1.symm.trans h2
  have hJT : ∀ x, J (T x) = T (J x) := by
    intro x
    have h := congrFun (congrArg DFunLike.coe hTU) (U x)
    rw [antiunitaryConjugate_apply, U.symm_apply_apply, hU, hU] at h
    exact h.symm
  -- J² = 1
  have hJJG : ∀ x, J (J (G x)) = G x := by
    intro x
    calc J (J (G x)) = J (J (T (T x))) := by rw [hGx x]
      _ = J (T (J (T x))) := by rw [hJT (T x)]
      _ = D (J (T x)) := hJ (J (T x))
      _ = D (D x) := by rw [hJ x]
      _ = G x := hDD x
  have hJJ : ∀ y, J (J y) = y := by
    have h := hdenG.equalizer (J.continuous.comp J.continuous) continuous_id
      (funext fun x => hJJG x)
    exact fun y => congrFun h y
  exact ⟨hsurj, hJG, hJT, hJJ⟩

/-- ★ De `P` simétrico na leitura real com `D = dif P` injetivo: `T ≥ 0` e `J`
anti-unitário com `J² = 1`, `J T = T J` e `D = J T`. -/
theorem a_conjugacao_e_uma_involucao (P : H →L[ℝ] H)
    (hsym : ∀ x y, (inner ℂ (P x) y).re = (inner ℂ x (P y)).re)
    (hinj : ∀ x, dif P x = 0 → x = 0) :
    ∃ (T : H →L[ℂ] H) (J : H →SL[starRingEnd ℂ] H),
      0 ≤ T ∧ (∀ x, T (T x) = dif P (dif P x)) ∧ (∀ x, J (T x) = dif P x) ∧
        (∀ y, ‖J y‖ = ‖y‖) ∧ (∀ x, J (T x) = T (J x)) ∧ ∀ y, J (J y) = y := by
  obtain ⟨T, J, hT0, hTT, hJ, hiso⟩ := a_conjugacao_das_duas_projecoes P hsym hinj
  obtain ⟨-, -, hJT, hJJ⟩ := J_e_involucao (T * T) T hT0 rfl J hiso (dif P) hJ
    (fun x => (hTT x).symm) hinj
  exact ⟨T, J, hT0, hTT, hJ, hiso, hJT, hJJ⟩

end

end TGLExt.OJEUmaInvolucao
