import TGLExt.CunhasCovariantes
import TGLExt.F1Fecho394.WeylAntiunitaryR4
import TGLExt.F1Fecho394.PhysicalOppositeWedgeR4
import TGLExt.V350AntiunitaryPositiveConjugation
import TGLExt.TheOathOnTheTower

set_option autoImplicit false
set_option linter.unusedVariables false
set_option maxHeartbeats 1600000

/-!
# A conjugação modular troca a cunha pela oposta (candidato v418, 15/12/2026)

A conjugação `J` do par (álgebra da cunha direita, vácuo), que o kernel identifica como a
conjugação de Tomita desse par (`pair_tomita`), age GEOMETRICAMENTE sobre a álgebra: leva a álgebra
de Weyl da cunha direita exatamente na álgebra de Weyl da cunha esquerda.

* `R_por_bijecao_multiplicativa` (geral): uma bijeção multiplicativa `Φ` dos operadores que leva
  os geradores de Weyl de `K` nos de `K'` leva a álgebra gerada `R K` na álgebra gerada `R K'`.
* `espelho`: `x ↦ J x J⁻¹` com `J = canonicalFockJ`; `espelho_W`: `J W(f) J⁻¹ = W(−j f)`.
* `★ a_conjugacao_troca_a_cunha_pela_oposta`: `x ∈ R(W_R) ↔ J x J⁻¹ ∈ R(W_L)`.
* `a_metade_local`: `R(W_L) ⊆ R(W_R)′` (localidade; peça já selada, aqui em forma de comutante).
* `★ a_dualidade_das_cunhas_sse_tomita` (a PAREDE, em teorema): a dualidade de Haag das cunhas,
  `R(W_R)′ = R(W_L)`, vale SE E SÓ SE a conjugação leva a álgebra no comutante,
  `x ∈ R(W_R) ↔ J x J⁻¹ ∈ R(W_R)′`. O lado direito é o teorema de Tomita para este par.

O que NÃO está aqui. NÃO se prova a dualidade de Haag nem `J M J = M′` para a cunha: o módulo
prova que as duas afirmações são a mesma. As regiões são as cunhas direita e esquerda padrão, com
o subespaço `localized` (testes de Schwartz com suporte na região). Minkowski plano, Maxwell livre.
`β_TGL` não aparece. Nada aqui toca `AFronteira`. O gate não se move; sem sorry, sem axiom.
-/

namespace TGLExt.AConjugacaoTrocaACunhaPelaOposta

open TGLExt.ImportedSQ F1Fecho.MaxwellGlobal F1Fecho.MaxwellLocalization
open F1Rede.CanonicalWedge F1Fecho.Antilinear
open TGLV350.Regular (antiunitaryConjugate antiunitaryConjugate_apply antiunitaryConjugate_mul)

noncomputable section

section Geral

variable {F : Type} [NormedAddCommGroup F] [InnerProductSpace ℂ F] [CompleteSpace F]
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- Uma bijeção multiplicativa dos operadores que leva os geradores de `K` nos de `K'` leva a
    álgebra gerada por uns na álgebra gerada pelos outros. Não se pede que `Φ` seja ℂ-linear:
    serve para a conjugação por um antiunitário. -/
theorem R_por_bijecao_multiplicativa (W : H → (F →L[ℂ] F)) (hstar : ∀ f, star (W f) = W (-f))
    (Φ Ψ : (F →L[ℂ] F) → (F →L[ℂ] F)) (hmul : ∀ x y, Φ (x * y) = Φ x * Φ y)
    (hΨΦ : ∀ x, Ψ (Φ x) = x) (hΦΨ : ∀ x, Φ (Ψ x) = x)
    (j : H → H) (hW : ∀ f, Φ (W f) = W (j f))
    (K K' : Submodule ℝ H) (hK : ∀ f, f ∈ K → j f ∈ K')
    (hK' : ∀ f', f' ∈ K' → ∃ f, f ∈ K ∧ j f = f')
    (x : F →L[ℂ] F) :
    x ∈ F1Fecho.WeylNet.R W K ↔ Φ x ∈ F1Fecho.WeylNet.R W K' := by
  have himg : Φ '' F1Fecho.WeylNet.generators W K = F1Fecho.WeylNet.generators W K' := by
    ext y
    constructor
    · rintro ⟨_, ⟨f, hf, rfl⟩, rfl⟩
      exact ⟨j f, hK f hf, (hW f).symm⟩
    · rintro ⟨f', hf', rfl⟩
      obtain ⟨f, hf, rfl⟩ := hK' f' hf'
      exact ⟨W f, ⟨f, hf, rfl⟩, hW f⟩
  have hT : Φ '' (F1Fecho.WeylNet.R W K : Set (F →L[ℂ] F)) =
      (F1Fecho.WeylNet.R W K' : Set (F →L[ℂ] F)) := by
    unfold F1Fecho.WeylNet.R
    rw [F1Fecho.WeylNet.generatedAlgebra_coe _ (F1Fecho.WeylNet.generators_star_closed W hstar K),
      F1Fecho.WeylNet.generatedAlgebra_coe _ (F1Fecho.WeylNet.generators_star_closed W hstar K'),
      TGLExt.conj_commutant_of_biinverse Φ Ψ hmul hΨΦ hΦΨ,
      TGLExt.conj_commutant_of_biinverse Φ Ψ hmul hΨΦ hΦΨ, himg]
  constructor
  · intro hx
    rw [← SetLike.mem_coe, ← hT]
    exact ⟨x, hx, rfl⟩
  · intro hx
    rw [← SetLike.mem_coe, ← hT] at hx
    obtain ⟨y, hy, hxy⟩ := hx
    have hinj : Function.Injective Φ := Function.LeftInverse.injective hΨΦ
    have e : y = x := hinj hxy
    rw [← e]
    exact hy

end Geral

/-- O ESPELHO: a conjugação de um operador pela conjugação modular do Fock, `x ↦ J x J⁻¹`. -/
def espelho (T : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F :=
  antiunitaryConjugate canonicalFockJ T

/-- a volta do espelho: `x ↦ J⁻¹ x J`. -/
def espelhoInv (T : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F :=
  antiunitaryConjugate canonicalFockJ.symm T

theorem espelho_mul (x y : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    espelho (x * y) = espelho x * espelho y :=
  antiunitaryConjugate_mul canonicalFockJ x y

theorem espelhoInv_espelho (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    espelhoInv (espelho x) = x := by
  refine ContinuousLinearMap.ext (fun v => ?_)
  show canonicalFockJ.symm (canonicalFockJ (x (canonicalFockJ.symm (canonicalFockJ.symm.symm v)))) =
    x v
  simp

theorem espelho_espelhoInv (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    espelho (espelhoInv x) = x := by
  refine ContinuousLinearMap.ext (fun v => ?_)
  show canonicalFockJ (canonicalFockJ.symm (x (canonicalFockJ.symm.symm (canonicalFockJ.symm v)))) =
    x v
  simp

/-- O espelho leva o operador de Weyl de `f` no de `−j f` (`j` a conjugação de uma partícula). -/
theorem espelho_W (f : H1) :
    espelho (F1Fecho.FieldWeyl.W f) = F1Fecho.FieldWeyl.W (-(Jcandidate f)) := by
  refine ContinuousLinearMap.ext (fun v => ?_)
  have h : canonicalFockJ (F1Fecho.FieldWeyl.W f (canonicalFockJ.symm v)) =
      F1Fecho.FieldWeyl.W (-(Jcandidate f)) (canonicalFockJ (canonicalFockJ.symm v)) :=
    F1Fecho.WeylAntiunitary.field_intertwining Jcandidate Jcandidate_involutive f
      (canonicalFockJ.symm v)
  rw [LinearIsometryEquiv.apply_symm_apply] at h
  exact h

/-- ★ A CONJUGAÇÃO TROCA A CUNHA PELA OPOSTA: um operador está na álgebra de Weyl da cunha direita
    se e só se o seu espelho `J x J⁻¹` está na álgebra de Weyl da cunha esquerda. -/
theorem a_conjugacao_troca_a_cunha_pela_oposta
    (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    x ∈ F1Fecho.FieldWeyl.R (localized physicalRightWedge) ↔
      espelho x ∈ F1Fecho.FieldWeyl.R (localized physicalLeftWedge) := by
  refine R_por_bijecao_multiplicativa F1Fecho.FieldWeyl.W F1Fecho.FieldWeyl.W_star
    espelho espelhoInv espelho_mul espelhoInv_espelho espelho_espelhoInv
    (fun f => -(Jcandidate f)) espelho_W
    (localized physicalRightWedge) (localized physicalLeftWedge) ?_ ?_ x
  · intro f hf
    exact Submodule.neg_mem _ (Jcandidate_physical_right_to_left f hf)
  · intro f' hf'
    refine ⟨-(Jcandidate f'), Submodule.neg_mem _ (Jcandidate_physical_left_to_right f' hf'), ?_⟩
    show -(Jcandidate (-(Jcandidate f'))) = f'
    rw [map_neg, neg_neg]
    exact Jcandidate_involutive f'

/-- O mesmo, com a cunha direita na rede de testes compactos. -/
theorem a_conjugacao_troca_a_cunha_pela_oposta_compacta
    (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    x ∈ F1Fecho.FieldWeyl.R (compactLocalized physicalRightWedge) ↔
      espelho x ∈ F1Fecho.FieldWeyl.R (localized physicalLeftWedge) := by
  rw [compactLocalized_rightWedge_eq]
  exact a_conjugacao_troca_a_cunha_pela_oposta x

/-- A METADE LOCAL da dualidade: a álgebra da cunha esquerda está no comutante da da direita. -/
theorem a_metade_local (y : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F)
    (hy : y ∈ F1Fecho.FieldWeyl.R (localized physicalLeftWedge)) :
    y ∈ (F1Fecho.FieldWeyl.R (localized physicalRightWedge)).commutant := by
  rw [VonNeumannAlgebra.mem_commutant_iff]
  intro g hg
  exact (F1Fecho.FieldWeyl.R_local _ _
    (fun f hf k hk => physical_opposite_wedge_symplectic f k hf hk) g hg y hy).eq

/-- ★ A PAREDE, EM TEOREMA: a dualidade de Haag das cunhas, `R(W_R)′ = R(W_L)`, vale se e só se a
    conjugação modular leva a álgebra da cunha no seu comutante, `x ∈ R(W_R) ↔ J x J⁻¹ ∈ R(W_R)′`
    (o teorema de Tomita para este par). Nenhum dos dois lados é provado aqui. -/
theorem a_dualidade_das_cunhas_sse_tomita :
    (F1Fecho.FieldWeyl.R (localized physicalRightWedge)).commutant =
        F1Fecho.FieldWeyl.R (localized physicalLeftWedge) ↔
      ∀ x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F,
        x ∈ F1Fecho.FieldWeyl.R (localized physicalRightWedge) ↔
          espelho x ∈ (F1Fecho.FieldWeyl.R (localized physicalRightWedge)).commutant := by
  constructor
  · intro h x
    rw [h]
    exact a_conjugacao_troca_a_cunha_pela_oposta x
  · intro h
    apply SetLike.ext
    intro y
    have h1 := h (espelhoInv y)
    have h2 := a_conjugacao_troca_a_cunha_pela_oposta (espelhoInv y)
    rw [espelho_espelhoInv] at h1 h2
    exact h1.symm.trans h2

end

end TGLExt.AConjugacaoTrocaACunhaPelaOposta
