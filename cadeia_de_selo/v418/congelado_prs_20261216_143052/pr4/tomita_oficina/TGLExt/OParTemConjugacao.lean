import TGLExt.OSubespacoRealDoPar
import TGLExt.OSubespacoRealTemConjugacao

/-!
# O par tem conjugação (15/12/2026)

Décima pedra da rota de Rieffel e van Daele: as pedras montadas sobre um par concreto.
Sejam `M` e `N` álgebras-* de operadores limitados que comutam (`N` no papel de `M′`) e `Ω`
um vetor com `M Ω` e `N Ω` densos (cíclico e separador). O subespaço real

  `Kpar M Ω = fecho do span real de { a Ω | a ∈ M, a* = a }`

está em posição padrão, e portanto:

* `★ o_par_tem_conjugacao`: existem `T ≥ 0` e `J` anti-unitário com `J² = 1`, `J T = T J`
  e `P x + i P (i x) = J (T x)`, onde `P` é a projeção real sobre `Kpar M Ω`.

É a conjugação modular do par `(M, Ω)` em dimensão qualquer, construída só com operadores
limitados. O que isto NÃO é: ainda não prova `J M J = M′` (o teorema de Tomita), nem
constrói `Δ^{it}`. Não conta passos de máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.OParTemConjugacao

open TGLExt.OSubespacoRealDoPar TGLExt.AConjugacaoDasDuasProjecoes
open TGLExt.OSubespacoRealTemConjugacao

noncomputable section

attribute [local instance] InnerProductSpace.complexToReal

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- Um vetor que anula `⟨b Ω, ·⟩` nos auto-adjuntos de uma álgebra com `A Ω` denso é zero. -/
theorem zero_nos_autoadjuntos (A : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω y : H)
    (hsa0 : ∀ b ∈ A, star b = b → inner ℂ (b Ω) y = 0)
    (hden : Dense {v | ∃ b ∈ A, b Ω = v}) : y = 0 := by
  have hall : ∀ b ∈ A, inner ℂ (b Ω) y = 0 := by
    intro b hb
    have hA : inner ℂ (b Ω) y + inner ℂ ((star b) Ω) y = 0 := by
      have h := hsa0 (b + star b) (add_mem hb (star_mem hb))
        (by rw [star_add, star_star, add_comm])
      rwa [add_apply, inner_add_left] at h
    have hB : inner ℂ (b Ω) y - inner ℂ ((star b) Ω) y = 0 := by
      have h := hsa0 (Complex.I • (b - star b))
        (SMulMemClass.smul_mem Complex.I (sub_mem hb (star_mem hb)))
        (parte_imaginaria_autoadjunta b)
      rw [smul_apply, sub_apply, inner_smul_left, inner_sub_left] at h
      rcases mul_eq_zero.mp h with h0 | h0
      · exact absurd h0 ((map_ne_zero (starRingEnd ℂ)).mpr Complex.I_ne_zero)
      · exact h0
    linear_combination (hA + hB) / 2
  have hsub : closure {v | ∃ b ∈ A, b Ω = v} ⊆ {v | inner ℂ v y = 0} := by
    refine closure_minimal ?_ ?_
    · rintro v ⟨b, hb, rfl⟩
      exact hall b hb
    · exact isClosed_eq (continuous_id.inner continuous_const) continuous_const
  have hyy : inner ℂ y y = 0 := hsub (hden y)
  exact inner_self_eq_zero.mp hyy

/-- O subespaço real do par. -/
def Kpar (M : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω : H) : Submodule ℝ H :=
  (Submodule.span ℝ {v | ∃ a ∈ M, star a = a ∧ a Ω = v}).topologicalClosure

instance (M : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω : H) :
    (Kpar M Ω).HasOrthogonalProjection := by
  haveI : CompleteSpace (Kpar M Ω) :=
    (Submodule.isClosed_topologicalClosure _).completeSpace_coe
  exact Submodule.HasOrthogonalProjection.ofCompleteSpace _

theorem mem_Kpar (M : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω : H) (a : H →L[ℂ] H) (ha : a ∈ M)
    (hsa : star a = a) : a Ω ∈ Kpar M Ω :=
  Submodule.le_topologicalClosure _ (Submodule.subset_span ⟨a, ha, hsa, rfl⟩)

/-- O funcional real `ξ ↦ Im ⟨u, ξ⟩`. -/
def funcionalIm (u : H) : H →L[ℝ] ℝ :=
  Complex.imCLM.comp ((innerSL ℂ u).restrictScalars ℝ)

omit [CompleteSpace H] in
theorem funcionalIm_apply (u ξ : H) : funcionalIm u ξ = (inner ℂ u ξ).im := rfl

/-- `⟨b Ω, ξ⟩` é real para `ξ` no subespaço real do par e `b ∈ N` auto-adjunto. -/
theorem im_zero_em_Kpar (M N : StarSubalgebra ℂ (H →L[ℂ] H))
    (hcom : ∀ a ∈ M, ∀ b ∈ N, a * b = b * a) (Ω : H)
    (b : H →L[ℂ] H) (hb : b ∈ N) (hsb : star b = b) (ξ : H) (hξ : ξ ∈ Kpar M Ω) :
    (inner ℂ (b Ω) ξ).im = 0 := by
  have hle : Kpar M Ω ≤ LinearMap.ker (funcionalIm (b Ω) : H →ₗ[ℝ] ℝ) := by
    refine Submodule.topologicalClosure_minimal _ (Submodule.span_le.mpr ?_)
      (funcionalIm (b Ω)).isClosed_ker
    rintro v ⟨a, ha, hsa, rfl⟩
    show funcionalIm (b Ω) (a Ω) = 0
    rw [funcionalIm_apply]
    exact pareamento_real a b hsa hsb (hcom a ha b hb) Ω
  have h := LinearMap.mem_ker.mp (hle hξ)
  rw [← funcionalIm_apply]
  exact h

/-- ★ A conjugação modular do par `(M, Ω)`. -/
theorem o_par_tem_conjugacao (M N : StarSubalgebra ℂ (H →L[ℂ] H))
    (hcom : ∀ a ∈ M, ∀ b ∈ N, a * b = b * a) (Ω : H)
    (hcic : Dense {v | ∃ a ∈ M, a Ω = v}) (hsep : Dense {v | ∃ b ∈ N, b Ω = v}) :
    ∃ (T : H →L[ℂ] H) (J : H →SL[starRingEnd ℂ] H),
      0 ≤ T ∧
      (∀ x, J (T x) = (Kpar M Ω).starProjection x +
        Complex.I • (Kpar M Ω).starProjection (Complex.I • x)) ∧
      (∀ y, ‖J y‖ = ‖y‖) ∧ (∀ x, J (T x) = T (J x)) ∧ ∀ y, J (J y) = y := by
  refine a_conjugacao_do_subespaco_real (Kpar M Ω) ?_ ?_
  · intro ζ hζ hiζ
    refine zero_nos_autoadjuntos N Ω ζ (fun b hb hsb => ?_) hsep
    have h1 := im_zero_em_Kpar M N hcom Ω b hb hsb ζ hζ
    have h2 := im_zero_em_Kpar M N hcom Ω b hb hsb (Complex.I • ζ) hiζ
    rw [inner_smul_right, Complex.I_mul_im] at h2
    exact Complex.ext h2 h1
  · intro y h1 h2
    refine zero_nos_autoadjuntos M Ω y (fun a ha hsa => ?_) hcic
    have h3 := h1 (a Ω) (mem_Kpar M Ω a ha hsa)
    have h4 := h2 (a Ω) (mem_Kpar M Ω a ha hsa)
    rw [re_inner_I_left] at h4
    exact Complex.ext h3 h4

end

end TGLExt.OParTemConjugacao
