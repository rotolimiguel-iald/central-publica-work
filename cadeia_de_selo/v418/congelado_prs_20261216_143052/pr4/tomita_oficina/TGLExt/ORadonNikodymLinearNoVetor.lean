import TGLExt.AProjecaoRealCaiNoIntervalo

/-!
# O Radon–Nikodym linear no vetor (15/12/2026)

Décima segunda pedra da rota de Rieffel e van Daele. É o lema de Radon–Nikodym linear de
Sakai, em forma de vetor, provado sem compacidade fraca:

seja `M` uma álgebra de von Neumann, `Ω` cíclico para o comutante `M′`, e `a′ ∈ M′` com
`0 ≤ a′ ≤ 1`. Então a projeção real de `a′ Ω` sobre o subespaço real do par,
`Kpar M Ω = fecho de { x Ω | x ∈ M, x* = x }`, é `h Ω` para uma contração positiva `h ∈ M`.

* `psi_nonneg`, `psi_le`: para `y ≥ 0` que comuta com `a′`, `0 ≤ Re ⟨a′ Ω, y Ω⟩ ≤ Re ⟨Ω, y Ω⟩`;
* `corte η t = t₊ / (t₊ + η)`: a função contínua que faz o papel da projeção espectral da
  parte positiva;
* `dominio`: para todo `x ∈ M` auto-adjunto e `ε > 0`, `k = corte(x)` está em `M`, é
  contração positiva e `Re ⟨a′ Ω, x Ω⟩ ≤ Re ⟨k Ω, x Ω⟩ + ε`;
* `★ o_radon_nikodym_linear_no_vetor`.

O que isto NÃO é: não é ainda `J M J ⊆ M′`, nem constrói `Δ^{it}`. Não conta passos de
máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.ORadonNikodymLinearNoVetor

open TGLExt.OVetorDominadoMoraNaAlgebra TGLExt.OParTemConjugacao
open TGLExt.AProjecaoRealCaiNoIntervalo

noncomputable section

attribute [local instance] InnerProductSpace.complexToReal

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- Positivo que comuta com positivo: `0 ≤ Re ⟨a Ω, y Ω⟩`. -/
theorem psi_nonneg (a y : H →L[ℂ] H) (ha : 0 ≤ a) (hy : 0 ≤ y) (hc : Commute a y) (Ω : H) :
    0 ≤ (inner ℂ (a Ω) (y Ω)).re := by
  have hpos : 0 ≤ y * a := Commute.mul_nonneg hy ha hc.symm
  have hP := (ContinuousLinearMap.nonneg_iff_isPositive (y * a)).mp hpos
  have h1 : 0 ≤ (inner ℂ ((y * a) Ω) Ω).re := hP.re_inner_nonneg_left Ω
  have hys : star y = y := hy.isSelfAdjoint
  have h2 : inner ℂ ((y * a) Ω) Ω = inner ℂ (a Ω) (y Ω) := sim_de_estrela y hys (a Ω) Ω
  rw [h2] at h1
  exact h1

/-- Com `a ≤ 1`: `Re ⟨a Ω, y Ω⟩ ≤ Re ⟨Ω, y Ω⟩`. -/
theorem psi_le (a y : H →L[ℂ] H) (ha1 : a ≤ 1) (hy : 0 ≤ y) (hc : Commute a y) (Ω : H) :
    (inner ℂ (a Ω) (y Ω)).re ≤ (inner ℂ Ω (y Ω)).re := by
  have h := psi_nonneg (1 - a) y (sub_nonneg.mpr ha1) hy ((Commute.one_left y).sub_left hc) Ω
  have h' : 0 ≤ (inner ℂ (Ω - a Ω) (y Ω)).re := h
  rw [inner_sub_left, Complex.sub_re] at h'
  linarith

/-- A função de corte: `t₊ / (t₊ + η)`. -/
def corte (η t : ℝ) : ℝ := max t 0 / (max t 0 + η)

theorem corte_den (η : ℝ) (hη : 0 < η) (t : ℝ) : 0 < max t 0 + η :=
  add_pos_of_nonneg_of_pos (le_max_right t 0) hη

theorem corte_nonneg (η : ℝ) (hη : 0 < η) (t : ℝ) : 0 ≤ corte η t :=
  show 0 ≤ max t 0 / (max t 0 + η) from div_nonneg (le_max_right t 0) (corte_den η hη t).le

theorem corte_le_one (η : ℝ) (hη : 0 < η) (t : ℝ) : corte η t ≤ 1 :=
  show max t 0 / (max t 0 + η) ≤ 1 from (div_le_one (corte_den η hη t)).mpr (by linarith)

theorem corte_mul (η : ℝ) (hη : 0 < η) (t : ℝ) : corte η t * (max t 0 + η) = max t 0 := by
  show max t 0 / (max t 0 + η) * (max t 0 + η) = max t 0
  rw [div_mul_eq_mul_div, mul_div_assoc, div_self (corte_den η hη t).ne', mul_one]

theorem corte_mul_nonneg (η : ℝ) (hη : 0 < η) (t : ℝ) : 0 ≤ corte η t * t := by
  rcases le_total t 0 with h | h
  · have h0 : corte η t = 0 := by
      have hm : max t 0 = 0 := max_eq_right h
      rw [corte, hm, zero_div]
    rw [h0, zero_mul]
  · exact mul_nonneg (corte_nonneg η hη t) h

theorem resto_le (η : ℝ) (hη : 0 < η) (t : ℝ) : t - corte η t * t ≤ η := by
  have hq0 := corte_nonneg η hη t
  have hq1 := corte_le_one η hη t
  have hq := corte_mul η hη t
  have h1 : (1 - corte η t) * t ≤ (1 - corte η t) * max t 0 :=
    mul_le_mul_of_nonneg_left (le_max_left t 0) (sub_nonneg.mpr hq1)
  have h2 : 0 ≤ (1 - corte η t) * η := mul_nonneg (sub_nonneg.mpr hq1) hη.le
  nlinarith

theorem corte_cont (η : ℝ) (hη : 0 < η) : Continuous (corte η) := by
  show Continuous (fun t : ℝ => max t 0 / (max t 0 + η))
  exact (continuous_id.max continuous_const).div
    ((continuous_id.max continuous_const).add continuous_const)
    (fun t => (corte_den η hη t).ne')

/-- O domínio: sobre cada auto-adjunto `x ∈ M`, `a′ Ω` é dominado pelo intervalo. -/
theorem dominio (M : VonNeumannAlgebra H) (Ω : H) (a : H →L[ℂ] H) (ha : a ∈ M.commutant)
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (x : H →L[ℂ] H) (hx : x ∈ M) (hsx : star x = x)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ w ∈ intervalo M Ω, (inner ℂ (a Ω) (x Ω)).re ≤ (inner ℂ w (x Ω)).re + ε := by
  have hxsa : IsSelfAdjoint x := hsx
  obtain ⟨η, hηdef⟩ : ∃ η : ℝ, η = ε / (‖Ω‖ ^ 2 + 1) := ⟨_, rfl⟩
  have hden : 0 < ‖Ω‖ ^ 2 + 1 := by positivity
  have hη : 0 < η := by rw [hηdef]; exact div_pos hε hden
  have hηε : η * (‖Ω‖ ^ 2 + 1) = ε := by
    rw [hηdef, div_mul_eq_mul_div, mul_div_assoc, div_self hden.ne', mul_one]
  have hfc : Continuous (corte η) := corte_cont η hη
  have hgc : Continuous (fun t : ℝ => corte η t * t) := hfc.mul continuous_id
  have hrc : Continuous (fun t : ℝ => t - corte η t * t) := continuous_id.sub hgc
  have hax : Commute a x := (VonNeumannAlgebra.mem_commutant_iff.mp ha x hx).symm
  obtain ⟨k, hkdef⟩ : ∃ k : H →L[ℂ] H, k = cfc (corte η) x := ⟨_, rfl⟩
  have hk0 : 0 ≤ k := by
    rw [hkdef]; exact cfc_nonneg (fun t _ => corte_nonneg η hη t)
  have hkn : ‖k‖ ≤ 1 := by
    rw [hkdef]
    exact norm_cfc_le zero_le_one (fun t _ => by
      rw [Real.norm_of_nonneg (corte_nonneg η hη t)]; exact corte_le_one η hη t)
  have hks : star k = k := hk0.isSelfAdjoint
  have hak : Commute a k := by
    rw [hkdef]; exact (hax.symm.cfc_real (corte η)).symm
  have hkM : k ∈ M := by
    rw [← VonNeumannAlgebra.commutant_commutant M, VonNeumannAlgebra.mem_commutant_iff]
    intro g hg
    have hxg : Commute x g := VonNeumannAlgebra.mem_commutant_iff.mp hg x hx
    rw [hkdef]
    exact ((hxg.cfc_real (corte η)).eq).symm
  have hu : k * x = cfc (fun t : ℝ => corte η t * t) x := by
    have h := cfc_mul (corte η) (fun t : ℝ => t) x hfc.continuousOn continuous_id.continuousOn
    rw [cfc_id' ℝ x hxsa, ← hkdef] at h
    exact h.symm
  have hu0 : 0 ≤ k * x := by
    rw [hu]; exact cfc_nonneg (fun t _ => corte_mul_nonneg η hη t)
  obtain ⟨r, hrdef⟩ : ∃ r : H →L[ℂ] H, r = cfc (fun t : ℝ => t - corte η t * t) x := ⟨_, rfl⟩
  have hr : r = x - k * x := by
    have h := cfc_sub (fun t : ℝ => t) (fun t : ℝ => corte η t * t) x
      continuous_id.continuousOn hgc.continuousOn
    rw [cfc_id' ℝ x hxsa, ← hu] at h
    rw [hrdef]
    exact h
  have hrle : r ≤ algebraMap ℝ (H →L[ℂ] H) η := by
    rw [hrdef]
    exact cfc_le_algebraMap (fun t : ℝ => t - corte η t * t) η x
      (fun t _ => resto_le η hη t) hrc.continuousOn hxsa
  have har : Commute a r := by
    rw [hrdef]; exact (hax.symm.cfc_real _).symm
  have haη : Commute a (algebraMap ℝ (H →L[ℂ] H) η) :=
    (show Commute (algebraMap ℝ (H →L[ℂ] H) η) a from Algebra.commutes η a).symm
  have hz := psi_nonneg a (algebraMap ℝ (H →L[ℂ] H) η - r) ha0 (sub_nonneg.mpr hrle)
    (haη.sub_right har) Ω
  have hal : (algebraMap ℝ (H →L[ℂ] H) η) Ω = (η : ℂ) • Ω := by
    rw [Complex.coe_smul]
    simp [Algebra.algebraMap_eq_smul_one]
  have hzΩ : (algebraMap ℝ (H →L[ℂ] H) η - r) Ω = (η : ℂ) • Ω - (x Ω - k (x Ω)) := by
    rw [sub_apply, hal, hr]
    rfl
  rw [hzΩ, inner_sub_right, inner_sub_right, inner_smul_right, Complex.sub_re, Complex.sub_re,
    Complex.re_ofReal_mul] at hz
  have hb1 : (inner ℂ (a Ω) Ω).re ≤ (inner ℂ Ω Ω).re :=
    psi_le a 1 ha1 (ha0.trans ha1) (Commute.one_right a) Ω
  have hΩΩ : (inner ℂ Ω Ω).re = ‖Ω‖ ^ 2 := inner_self_eq_norm_sq (𝕜 := ℂ) Ω
  have hb2 : (inner ℂ (a Ω) (k (x Ω))).re ≤ (inner ℂ Ω (k (x Ω))).re :=
    psi_le a (k * x) ha1 hu0 (hak.mul_right hax) Ω
  have hb3 : inner ℂ (k Ω) (x Ω) = inner ℂ Ω (k (x Ω)) := sim_de_estrela k hks Ω (x Ω)
  have hP := (ContinuousLinearMap.nonneg_iff_isPositive k).mp hk0
  refine ⟨k Ω, ⟨k, hkM, hks, fun y => hP.re_inner_nonneg_left y,
    fun y => (k.le_opNorm y).trans (mul_le_of_le_one_left (norm_nonneg y) hkn), rfl⟩, ?_⟩
  rw [hb3]
  have hm : η * (inner ℂ (a Ω) Ω).re ≤ η * ‖Ω‖ ^ 2 := by
    rw [← hΩΩ]; exact mul_le_mul_of_nonneg_left hb1 hη.le
  have hm2 : η * ‖Ω‖ ^ 2 ≤ ε := by
    rw [← hηε]; nlinarith [hη]
  linarith

/-- ★ Radon–Nikodym linear de Sakai, em forma de vetor: a projeção real de `a′ Ω` é `h Ω`
com `h ∈ M` contração positiva. -/
theorem o_radon_nikodym_linear_no_vetor (M : VonNeumannAlgebra H) (Ω : H)
    (hd : DenseRange (noVetor (comut M) Ω)) (a : H →L[ℂ] H) (ha : a ∈ M.commutant)
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1) :
    ∃ h ∈ M, star h = h ∧ (∀ y, 0 ≤ (inner ℂ (h y) y).re) ∧ (∀ y, ‖h y‖ ≤ ‖y‖) ∧
      h Ω = (Kpar M.toStarSubalgebra Ω).starProjection (a Ω) :=
  a_projecao_real_cai_no_intervalo M Ω hd (a Ω)
    (fun x hx hsx ε hε => dominio M Ω a ha ha0 ha1 x hx hsx ε hε)

end

end TGLExt.ORadonNikodymLinearNoVetor
