import TGLExt.OJEUmaInvolucao

/-!
# O subespaço real tem conjugação (15/12/2026)

Nona pedra da rota de Rieffel e van Daele: a ligação com a projeção ortogonal real do
Mathlib. O espaço de Hilbert complexo `H` é lido como real (`Re ⟨·,·⟩`), `K` é um subespaço
real com projeção ortogonal `P`, e a posição padrão é dita em duas linhas:

* `hinf`: `ζ ∈ K` e `i ζ ∈ K` implicam `ζ = 0` (`K ∩ iK = 0`);
* `hsup`: quem é real-ortogonal a `K` e a `iK` é zero (`K + iK` é denso).

Então:

* `proj_simetrica`: `Re ⟨P x, y⟩ = Re ⟨x, P y⟩`;
* `dif_injetivo`: `D = P - Q` (`dif P`) é injetivo;
* `★ a_conjugacao_do_subespaco_real`: existem `T ≥ 0` e `J` anti-unitário com `J² = 1`,
  `J T = T J` e `P x + i P (i x) = J (T x)`.

É a conjugação modular de um subespaço real fechado em posição padrão, em dimensão
qualquer. O que isto NÃO é: ainda não prova `J M J = M′`, nem constrói `Δ^{it}`. Não conta
passos de máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.OSubespacoRealTemConjugacao

open TGLExt.AConjugacaoDasDuasProjecoes TGLExt.OJEUmaInvolucao

noncomputable section

attribute [local instance] InnerProductSpace.complexToReal

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

omit [CompleteSpace H] in
/-- A projeção real é simétrica na leitura real. -/
theorem proj_simetrica (K : Submodule ℝ H) [K.HasOrthogonalProjection] (x y : H) :
    (inner ℂ (K.starProjection x) y).re = (inner ℂ x (K.starProjection y)).re :=
  K.inner_starProjection_left_eq_right x y

omit [CompleteSpace H] in
/-- Em posição padrão, `D = P - Q` é injetivo. -/
theorem dif_injetivo (K : Submodule ℝ H) [K.HasOrthogonalProjection]
    (hinf : ∀ ζ : H, ζ ∈ K → Complex.I • ζ ∈ K → ζ = 0)
    (hsup : ∀ y : H, (∀ ξ ∈ K, (inner ℂ ξ y).re = 0) →
      (∀ ξ ∈ K, (inner ℂ (Complex.I • ξ) y).re = 0) → y = 0)
    (x : H) (h : dif K.starProjection x = 0) : x = 0 := by
  have ha : K.starProjection x ∈ K := K.starProjection_apply_mem x
  have hb : K.starProjection (Complex.I • x) ∈ K := K.starProjection_apply_mem (Complex.I • x)
  have h' : K.starProjection x + Complex.I • K.starProjection (Complex.I • x) = 0 := h
  have hnb : -K.starProjection (Complex.I • x) ∈ K := K.neg_mem hb
  have hI : Complex.I • (-K.starProjection (Complex.I • x)) = K.starProjection x := by
    rw [smul_neg]
    exact (eq_neg_of_add_eq_zero_left h').symm
  have hb0 : -K.starProjection (Complex.I • x) = 0 := hinf _ hnb (by rw [hI]; exact ha)
  have hPIx : K.starProjection (Complex.I • x) = 0 := neg_eq_zero.mp hb0
  have hPx : K.starProjection x = 0 := by
    rw [hPIx, smul_zero, add_zero] at h'
    exact h'
  have hK1 : x ∈ Kᗮ := (K.starProjection_apply_eq_zero_iff).mp hPx
  have hK2 : Complex.I • x ∈ Kᗮ := (K.starProjection_apply_eq_zero_iff).mp hPIx
  refine hsup x ?_ ?_
  · intro ξ hξ
    exact (Submodule.mem_orthogonal K x).mp hK1 ξ hξ
  · intro ξ hξ
    have h2 : (inner ℂ ξ (Complex.I • x)).re = 0 :=
      (Submodule.mem_orthogonal K (Complex.I • x)).mp hK2 ξ hξ
    have h3 := re_inner_I_left ξ x
    have h4 := re_inner_I_right ξ x
    linarith

/-- ★ A conjugação modular de um subespaço real em posição padrão. -/
theorem a_conjugacao_do_subespaco_real (K : Submodule ℝ H) [K.HasOrthogonalProjection]
    (hinf : ∀ ζ : H, ζ ∈ K → Complex.I • ζ ∈ K → ζ = 0)
    (hsup : ∀ y : H, (∀ ξ ∈ K, (inner ℂ ξ y).re = 0) →
      (∀ ξ ∈ K, (inner ℂ (Complex.I • ξ) y).re = 0) → y = 0) :
    ∃ (T : H →L[ℂ] H) (J : H →SL[starRingEnd ℂ] H),
      0 ≤ T ∧
      (∀ x, J (T x) = K.starProjection x + Complex.I • K.starProjection (Complex.I • x)) ∧
      (∀ y, ‖J y‖ = ‖y‖) ∧ (∀ x, J (T x) = T (J x)) ∧ ∀ y, J (J y) = y := by
  obtain ⟨T, J, hT0, -, hJ, hiso, hJT, hJJ⟩ :=
    a_conjugacao_e_uma_involucao K.starProjection (proj_simetrica K)
      (dif_injetivo K hinf hsup)
  exact ⟨T, J, hT0, hJ, hiso, hJT, hJJ⟩

end

end TGLExt.OSubespacoRealTemConjugacao
