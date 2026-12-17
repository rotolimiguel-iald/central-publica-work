import TGLExt.APolarDoAntilinear

/-!
# A conjugação das duas projeções (15/12/2026)

Sétima pedra da rota de Rieffel e van Daele: a ponte entre a leitura real e a complexa, e
a montagem. Num espaço de Hilbert complexo `H`, seja `P` um operador ℝ-linear contínuo,
simétrico na leitura real (`Re ⟨P x, y⟩ = Re ⟨x, P y⟩`); no uso, a projeção real sobre `K`.
A projeção sobre `iK` é `Q x = -i P (i x)`, e `D = P - Q` é `dif P x = P x + i P (i x)`.

* `smul_pela_parte_real`, `antilinearDe`, `linearDe`: um mapa ℝ-linear que anticomuta
  (comuta) com `i` é anti-linear (linear) sobre `ℂ`;
* `simetrico_pelo_real`: um mapa ℂ-linear simétrico na parte real é simétrico;
* `dif_anti`: `D (i x) = -i D x`; `dif_sim`: `D` é simétrico na leitura real;
* `★ a_conjugacao_das_duas_projecoes`: se `D` é injetivo, existem `T ≥ 0` ℂ-linear com
  `T (T x) = D (D x)` e uma anti-isometria `J` com `D x = J (T x)`.

Com `AsDuasProjecoesReais` (que dá a injetividade de `D` em posição padrão), isto é o
`J` e o `T = |P - Q|` de um subespaço real fechado em posição padrão. O que isto NÃO é:
ainda não prova `J² = 1`, nem `J M J = M′`, nem constrói `Δ^{it}`. Não conta passos de
máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.AConjugacaoDasDuasProjecoes

open TGLExt.APolarDoAntilinear

noncomputable section

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

omit [CompleteSpace H] in
theorem smul_pela_parte_real (c : ℂ) (x : H) :
    c • x = c.re • x + c.im • (Complex.I • x) := by
  rw [← Complex.coe_smul c.re x, ← Complex.coe_smul c.im (Complex.I • x), smul_smul,
    ← add_smul, Complex.re_add_im]

omit [CompleteSpace H] in
/-- Um mapa ℝ-linear que anticomuta com `i` é anti-linear. -/
def antilinearDe (f : H →ₗ[ℝ] H) (hf : ∀ x, f (Complex.I • x) = -(Complex.I • f x)) :
    H →ₛₗ[starRingEnd ℂ] H where
  toFun := f
  map_add' := f.map_add
  map_smul' := by
    intro c x
    show f (c • x) = (starRingEnd ℂ c) • f x
    rw [smul_pela_parte_real c x, map_add, map_smul, map_smul, hf,
      smul_pela_parte_real (starRingEnd ℂ c) (f x), Complex.conj_re, Complex.conj_im,
      neg_smul, smul_neg]

omit [CompleteSpace H] in
/-- Um mapa ℝ-linear que comuta com `i` é ℂ-linear. -/
def linearDe (g : H →ₗ[ℝ] H) (hg : ∀ x, g (Complex.I • x) = Complex.I • g x) :
    H →ₗ[ℂ] H where
  toFun := g
  map_add' := g.map_add
  map_smul' := by
    intro c x
    show g (c • x) = c • g x
    rw [smul_pela_parte_real c x, map_add, map_smul, map_smul, hg,
      ← smul_pela_parte_real c (g x)]

omit [CompleteSpace H] in
theorem re_inner_I_left (a b : H) :
    (inner ℂ (Complex.I • a) b).re = (inner ℂ a b).im := by
  rw [inner_smul_left, Complex.conj_I, neg_mul, Complex.neg_re, Complex.I_mul_re, neg_neg]

omit [CompleteSpace H] in
theorem re_inner_I_right (a b : H) :
    (inner ℂ a (Complex.I • b)).re = -(inner ℂ a b).im := by
  rw [inner_smul_right, Complex.I_mul_re]

omit [CompleteSpace H] in
/-- Um mapa ℂ-linear simétrico na parte real é simétrico. -/
theorem simetrico_pelo_real (g : H →ₗ[ℂ] H)
    (hs : ∀ x y, (inner ℂ (g x) y).re = (inner ℂ x (g y)).re) (x y : H) :
    inner ℂ (g x) y = inner ℂ x (g y) := by
  apply Complex.ext
  · exact hs x y
  · have h1 := re_inner_I_right (g x) y
    have h2 := re_inner_I_right x (g y)
    have h3 := hs x (Complex.I • y)
    rw [map_smul] at h3
    linarith

/-- `D = P - Q`, com `Q x = -i P (i x)`: `D x = P x + i P (i x)`. -/
def dif (P : H →L[ℝ] H) (x : H) : H := P x + Complex.I • P (Complex.I • x)

omit [CompleteSpace H] in
/-- `D` como mapa ℝ-linear. -/
def difReal (P : H →L[ℝ] H) : H →ₗ[ℝ] H where
  toFun := dif P
  map_add' := by
    intro x y
    show P (x + y) + Complex.I • P (Complex.I • (x + y)) =
      (P x + Complex.I • P (Complex.I • x)) + (P y + Complex.I • P (Complex.I • y))
    rw [smul_add, map_add, map_add, smul_add]
    abel
  map_smul' := by
    intro r x
    show P (r • x) + Complex.I • P (Complex.I • (r • x)) =
      r • (P x + Complex.I • P (Complex.I • x))
    rw [← smul_comm r Complex.I x, map_smul, map_smul,
      ← smul_comm r Complex.I (P (Complex.I • x)), smul_add]

omit [CompleteSpace H] in
/-- `D` anticomuta com `i`. -/
theorem dif_anti (P : H →L[ℝ] H) (x : H) :
    dif P (Complex.I • x) = -(Complex.I • dif P x) := by
  show P (Complex.I • x) + Complex.I • P (Complex.I • (Complex.I • x)) =
    -(Complex.I • (P x + Complex.I • P (Complex.I • x)))
  rw [smul_smul, Complex.I_mul_I, neg_one_smul, map_neg, smul_neg, smul_add, smul_smul,
    Complex.I_mul_I, neg_one_smul]
  abel

omit [CompleteSpace H] in
/-- `D` é simétrico na leitura real. -/
theorem dif_sim (P : H →L[ℝ] H)
    (hsym : ∀ x y, (inner ℂ (P x) y).re = (inner ℂ x (P y)).re) (x y : H) :
    (inner ℂ (dif P x) y).re = (inner ℂ x (dif P y)).re := by
  show (inner ℂ (P x + Complex.I • P (Complex.I • x)) y).re =
    (inner ℂ x (P y + Complex.I • P (Complex.I • y))).re
  have h1 := re_inner_I_right (P (Complex.I • x)) y
  have h2 := hsym (Complex.I • x) (Complex.I • y)
  have h3 := re_inner_I_left x (P (Complex.I • y))
  have h4 := re_inner_I_left (P (Complex.I • x)) y
  have h5 := re_inner_I_right x (P (Complex.I • y))
  have h6 := hsym x y
  rw [inner_add_left, inner_add_right, Complex.add_re, Complex.add_re]
  linarith

/-- ★ A conjugação e o módulo de `D = P - Q`. -/
theorem a_conjugacao_das_duas_projecoes (P : H →L[ℝ] H)
    (hsym : ∀ x y, (inner ℂ (P x) y).re = (inner ℂ x (P y)).re)
    (hinj : ∀ x, dif P x = 0 → x = 0) :
    ∃ (T : H →L[ℂ] H) (J : H →SL[starRingEnd ℂ] H),
      0 ≤ T ∧ (∀ x, T (T x) = dif P (dif P x)) ∧ (∀ x, J (T x) = dif P x) ∧
        ∀ y, ‖J y‖ = ‖y‖ := by
  have hdc : Continuous (fun x : H => P x + Complex.I • P (Complex.I • x)) :=
    P.continuous.add
      (continuous_const.smul (P.continuous.comp (continuous_const.smul continuous_id)))
  have hcomm : ∀ x, (difReal P).comp (difReal P) (Complex.I • x) =
      Complex.I • (difReal P).comp (difReal P) x := by
    intro x
    show dif P (dif P (Complex.I • x)) = Complex.I • dif P (dif P x)
    have hneg : dif P (-(Complex.I • dif P x)) = -(dif P (Complex.I • dif P x)) :=
      (difReal P).map_neg (Complex.I • dif P x)
    rw [dif_anti P x, hneg, dif_anti P (dif P x), neg_neg]
  obtain ⟨G, hG⟩ : ∃ G : H →L[ℂ] H, ∀ x, G x = dif P (dif P x) :=
    ⟨⟨linearDe ((difReal P).comp (difReal P)) hcomm, hdc.comp hdc⟩, fun _ => rfl⟩
  have hGre : ∀ x y, (inner ℂ (G x) y).re = (inner ℂ x (G y)).re := by
    intro x y
    rw [hG x, hG y]
    exact (dif_sim P hsym (dif P x) y).trans (dif_sim P hsym x (dif P y))
  have hGsym : ∀ x y, inner ℂ (G x) y = inner ℂ x (G y) :=
    simetrico_pelo_real (G : H →ₗ[ℂ] H) hGre
  have hD : ∀ x, ‖antilinearDe (difReal P) (dif_anti P) x‖ ^ 2 =
      RCLike.re (inner ℂ (G x) x) := by
    intro x
    show ‖dif P x‖ ^ 2 = RCLike.re (inner ℂ (G x) x)
    rw [norm_sq_eq_re_inner (𝕜 := ℂ), hG x]
    exact (dif_sim P hsym (dif P x) x).symm
  have hG0 : 0 ≤ G := by
    rw [ContinuousLinearMap.nonneg_iff_isPositive]
    refine ⟨hGsym, fun x => ?_⟩
    show 0 ≤ RCLike.re (inner ℂ (G x) x)
    rw [← hD x]
    exact sq_nonneg _
  have hGinj : Function.Injective G := by
    rw [injective_iff_map_eq_zero]
    intro x hx
    rw [hG x] at hx
    exact hinj x (hinj (dif P x) hx)
  obtain ⟨T, J, hT0, hTT, hJ, hiso⟩ := a_polar_do_antilinear G hG0 hGinj
    (antilinearDe (difReal P) (dif_anti P)) hD
  refine ⟨T, J, hT0, fun x => ?_, hJ, hiso⟩
  rw [← hG x, ← hTT]
  rfl

end

end TGLExt.AConjugacaoDasDuasProjecoes
