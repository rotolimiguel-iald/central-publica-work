import Mathlib

/-!
# O subespaço real do par está em posição padrão (14/12/2026)

Segunda pedra do teorema de Tomita em dimensão QUALQUER, pela rota de Rieffel e van Daele,
que só usa operadores limitados. Para duas álgebras-* de operadores `M` e `N` que comutam
(`N` no papel de `M′`) e um vetor `Ω`, o subespaço real

  `K = fecho { a Ω | a ∈ M, a* = a }`

satisfaz:

* `pareamento_real`: `⟨b Ω, a Ω⟩` é real para `a ∈ M`, `b ∈ N` auto-adjuntos;
* `★ K_inter_iK`: se `N Ω` é denso (isto é, `Ω` é separador para `M`), então
  `K ∩ iK = {0}`;
* `★ K_mais_iK_denso`: se `M Ω` é denso (`Ω` cíclico), então `K + iK` é denso.

Estas são as duas condições da "posição padrão" de um subespaço real fechado; delas saem,
só com projeções limitadas, o `J` e o `Δ^{it}` do par. O que isto NÃO é: ainda não é a
construção de `J` e `Δ^{it}`, nem o teorema `J M J = M′`. Não conta passos de máquina;
`AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.OSubespacoRealDoPar

universe u

variable {H : Type u} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- O subespaço real do par: o fecho dos vetores `a Ω` com `a ∈ M` auto-adjunto. -/
def K (M : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω : H) : Set H :=
  closure {v | ∃ a ∈ M, star a = a ∧ a Ω = v}

theorem estrela_de_I : star Complex.I = -Complex.I := Complex.conj_I

/-- `I • (b - b*)` é auto-adjunto. -/
theorem parte_imaginaria_autoadjunta (b : H →L[ℂ] H) :
    star (Complex.I • (b - star b)) = Complex.I • (b - star b) := by
  rw [star_smul, star_sub, star_star, estrela_de_I, neg_smul, ← smul_neg, neg_sub]

/-- `⟨b Ω, a Ω⟩` é real quando `a` e `b` são auto-adjuntos e comutam. -/
theorem pareamento_real (a b : H →L[ℂ] H) (hsa : star a = a) (hsb : star b = b)
    (hab : a * b = b * a) (Ω : H) : (inner ℂ (b Ω) (a Ω)).im = 0 := by
  have h1 : inner ℂ (b Ω) (a Ω) = inner ℂ Ω (b (a Ω)) := by
    rw [← ContinuousLinearMap.adjoint_inner_right b Ω (a Ω),
      ← ContinuousLinearMap.star_eq_adjoint, hsb]
  have h2 : inner ℂ (a Ω) (b Ω) = inner ℂ Ω (a (b Ω)) := by
    rw [← ContinuousLinearMap.adjoint_inner_right a Ω (b Ω),
      ← ContinuousLinearMap.star_eq_adjoint, hsa]
  have h3 : a (b Ω) = b (a Ω) := congrFun (congrArg DFunLike.coe hab) Ω
  have hz : (starRingEnd ℂ) (inner ℂ (b Ω) (a Ω)) = inner ℂ (b Ω) (a Ω) := by
    rw [inner_conj_symm, h2, h3, h1]
  exact Complex.conj_eq_iff_im.mp hz

/-- O mesmo, com o segundo vetor em `K`. -/
theorem pareamento_real_no_fecho (M N : StarSubalgebra ℂ (H →L[ℂ] H))
    (hcom : ∀ a ∈ M, ∀ b ∈ N, a * b = b * a) (Ω : H)
    (b : H →L[ℂ] H) (hb : b ∈ N) (hsb : star b = b) (ξ : H) (hξ : ξ ∈ K M Ω) :
    (inner ℂ (b Ω) ξ).im = 0 := by
  have hsub : closure {v | ∃ a ∈ M, star a = a ∧ a Ω = v} ⊆
      {ξ | (inner ℂ (b Ω) ξ).im = 0} := by
    refine closure_minimal ?_ ?_
    · rintro v ⟨a, ha, hsa, rfl⟩
      exact pareamento_real a b hsa hsb (hcom a ha b hb) Ω
    · exact isClosed_eq (Complex.continuous_im.comp (continuous_const.inner continuous_id))
        continuous_const
  exact hsub hξ

/-- ★ `K ∩ iK = {0}` quando `N Ω` é denso. -/
theorem K_inter_iK (M N : StarSubalgebra ℂ (H →L[ℂ] H))
    (hcom : ∀ a ∈ M, ∀ b ∈ N, a * b = b * a) (Ω : H)
    (hden : Dense {v | ∃ b ∈ N, b Ω = v})
    (ζ : H) (hζ : ζ ∈ K M Ω) (hiζ : Complex.I • ζ ∈ K M Ω) : ζ = 0 := by
  have hsa0 : ∀ b ∈ N, star b = b → inner ℂ (b Ω) ζ = 0 := by
    intro b hb hsb
    have h1 := pareamento_real_no_fecho M N hcom Ω b hb hsb ζ hζ
    have h2 := pareamento_real_no_fecho M N hcom Ω b hb hsb (Complex.I • ζ) hiζ
    rw [inner_smul_right, Complex.I_mul_im] at h2
    exact Complex.ext h2 h1
  have hall : ∀ b ∈ N, inner ℂ (b Ω) ζ = 0 := by
    intro b hb
    have hA : inner ℂ (b Ω) ζ + inner ℂ ((star b) Ω) ζ = 0 := by
      have h := hsa0 (b + star b) (add_mem hb (star_mem hb))
        (by rw [star_add, star_star, add_comm])
      rwa [add_apply, inner_add_left] at h
    have hB : inner ℂ (b Ω) ζ - inner ℂ ((star b) Ω) ζ = 0 := by
      have h := hsa0 (Complex.I • (b - star b))
        (SMulMemClass.smul_mem Complex.I (sub_mem hb (star_mem hb)))
        (parte_imaginaria_autoadjunta b)
      rw [smul_apply, sub_apply, inner_smul_left,
        inner_sub_left] at h
      rcases mul_eq_zero.mp h with h0 | h0
      · exact absurd h0 ((map_ne_zero (starRingEnd ℂ)).mpr Complex.I_ne_zero)
      · exact h0
    linear_combination (hA + hB) / 2
  have hsub : closure {v | ∃ b ∈ N, b Ω = v} ⊆ {v | inner ℂ v ζ = 0} := by
    refine closure_minimal ?_ ?_
    · rintro v ⟨b, hb, rfl⟩
      exact hall b hb
    · exact isClosed_eq (continuous_id.inner continuous_const) continuous_const
  have hζζ : inner ℂ ζ ζ = 0 := hsub (hden ζ)
  exact inner_self_eq_zero.mp hζζ

/-- ★ `K + iK` é denso quando `M Ω` é denso. -/
theorem K_mais_iK_denso (M : StarSubalgebra ℂ (H →L[ℂ] H)) (Ω : H)
    (hcic : Dense {v | ∃ a ∈ M, a Ω = v}) :
    Dense {v | ∃ ξ ∈ K M Ω, ∃ ζ ∈ K M Ω, ξ + Complex.I • ζ = v} := by
  refine hcic.mono ?_
  rintro v ⟨a, ha, rfl⟩
  obtain ⟨c, hc⟩ : ∃ c : H →L[ℂ] H, c = (1 / 2 : ℂ) • a := ⟨_, rfl⟩
  have hcM : c ∈ M := hc ▸ SMulMemClass.smul_mem (1 / 2 : ℂ) ha
  refine ⟨(c + star c) Ω,
    subset_closure ⟨c + star c, add_mem hcM (star_mem hcM),
      by rw [star_add, star_star, add_comm], rfl⟩,
    (Complex.I • (star c - c)) Ω,
    subset_closure ⟨Complex.I • (star c - c),
      SMulMemClass.smul_mem Complex.I (sub_mem (star_mem hcM) hcM), ?_, rfl⟩, ?_⟩
  · have h := parte_imaginaria_autoadjunta (star c)
    rwa [star_star] at h
  · show (c Ω + (star c) Ω) + Complex.I • (Complex.I • ((star c) Ω - c Ω)) = a Ω
    rw [smul_smul, Complex.I_mul_I, neg_one_smul, neg_sub, add_add_sub_cancel, hc]
    show (1 / 2 : ℂ) • a Ω + (1 / 2 : ℂ) • a Ω = a Ω
    rw [← add_smul]
    norm_num

end TGLExt.OSubespacoRealDoPar
