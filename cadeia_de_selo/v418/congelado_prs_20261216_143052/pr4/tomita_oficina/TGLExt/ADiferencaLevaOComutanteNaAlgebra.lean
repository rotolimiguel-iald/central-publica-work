import TGLExt.ORadonNikodymLinearNoVetor

/-!
# A diferença leva o comutante na álgebra (15/12/2026)

Décima terceira pedra da rota de Rieffel e van Daele. Com `P` a projeção real sobre
`Kpar M Ω` e `Q x = -i P (i x)` a projeção sobre `i Kpar M Ω`:

* `Q_mata`: para `a′ ∈ M′` auto-adjunto, `P (i a′ Ω) = 0` (o vetor `a′ Ω` é real-ortogonal
  a `i K`), isto é, `Q a′ Ω = 0`;
* `★ a_diferenca_leva_o_comutante_na_algebra`: para `a′ ∈ M′` com `0 ≤ a′ ≤ 1`,
  `D a′ Ω = (P - Q) a′ Ω = h Ω` com `h ∈ M` contração positiva. Como `D = J T`, isto diz
  `J T a′ Ω ∈ M Ω`.

O que isto NÃO é: não é ainda `J M J ⊆ M′`, nem constrói `Δ^{it}`. Não conta passos de
máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.ADiferencaLevaOComutanteNaAlgebra

open TGLExt.OVetorDominadoMoraNaAlgebra TGLExt.OParTemConjugacao
open TGLExt.AProjecaoRealCaiNoIntervalo TGLExt.ORadonNikodymLinearNoVetor
open TGLExt.AConjugacaoDasDuasProjecoes

noncomputable section

attribute [local instance] InnerProductSpace.complexToReal

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- `Q a′ Ω = 0` para `a′ ∈ M′` auto-adjunto. -/
theorem Q_mata (M : VonNeumannAlgebra H) (Ω : H) (a : H →L[ℂ] H) (ha : a ∈ M.commutant)
    (hsa : star a = a) :
    (Kpar M.toStarSubalgebra Ω).starProjection (Complex.I • a Ω) = 0 := by
  refine ((Kpar M.toStarSubalgebra Ω).starProjection_apply_eq_zero_iff).mpr ?_
  rw [Submodule.mem_orthogonal]
  intro u hu
  show (inner ℂ u (Complex.I • a Ω)).re = 0
  rw [re_inner_I_right]
  have h1 := im_zero_em_Kpar M.toStarSubalgebra M.commutant.toStarSubalgebra
    (fun g hg b hb => VonNeumannAlgebra.mem_commutant_iff.mp hb g hg) Ω a ha hsa u hu
  have h2 : (inner ℂ u (a Ω)).im = -(inner ℂ (a Ω) u).im := inner_im_symm (𝕜 := ℂ) u (a Ω)
  rw [h2, h1, neg_zero, neg_zero]

/-- ★ `D a′ Ω = h Ω` com `h ∈ M` contração positiva. -/
theorem a_diferenca_leva_o_comutante_na_algebra (M : VonNeumannAlgebra H) (Ω : H)
    (hd : DenseRange (noVetor (comut M) Ω)) (a : H →L[ℂ] H) (ha : a ∈ M.commutant)
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1) :
    ∃ h ∈ M, star h = h ∧ (∀ y, 0 ≤ (inner ℂ (h y) y).re) ∧ (∀ y, ‖h y‖ ≤ ‖y‖) ∧
      dif (Kpar M.toStarSubalgebra Ω).starProjection (a Ω) = h Ω := by
  obtain ⟨h, hM, hs, hp, hn, hΩ⟩ := o_radon_nikodym_linear_no_vetor M Ω hd a ha ha0 ha1
  refine ⟨h, hM, hs, hp, hn, ?_⟩
  show (Kpar M.toStarSubalgebra Ω).starProjection (a Ω) +
    Complex.I • (Kpar M.toStarSubalgebra Ω).starProjection (Complex.I • a Ω) = h Ω
  rw [Q_mata M Ω a ha ha0.isSelfAdjoint, smul_zero, add_zero, hΩ]

end

end TGLExt.ADiferencaLevaOComutanteNaAlgebra
