import TGLExt.OVetorDominadoMoraNaAlgebra
import TGLExt.OParTemConjugacao

/-!
# A projeção real cai no intervalo da álgebra (15/12/2026)

Décima primeira pedra da rota de Rieffel e van Daele. É a metade geométrica do lema de
Radon–Nikodym linear de Sakai, em forma de vetor, SEM compacidade fraca: o lugar da
compacidade é ocupado por `OVetorDominadoMoraNaAlgebra`.

Seja `M` uma álgebra de von Neumann e `Ω` cíclico para o comutante `M′`.

* `intervalo M Ω = { h Ω | h ∈ M, h* = h, 0 ≤ ⟨h y, y⟩, ‖h y‖ ≤ ‖y‖ }`;
* `★ intervalo_fechado`: esse conjunto é fechado na norma (o limite de `hₙ Ω` é dominado
  por `Ω` sobre `M′`, logo é `x Ω` com `x ∈ M`, e `x` herda simetria, positividade e norma);
* `intervalo_convexo`: é convexo;
* `aproxima`: todo vetor do subespaço real do par é limite de `x Ω`, `x ∈ M` auto-adjunto;
* `★ a_projecao_real_cai_no_intervalo`: se um vetor `ζ` é, sobre cada auto-adjunto `x ∈ M`,
  dominado pelo intervalo (`Re ⟨ζ, x Ω⟩ ≤ Re ⟨w, x Ω⟩ + ε` com `w` no intervalo), então a
  projeção real de `ζ` sobre `Kpar M Ω` é `h Ω` com `h` no intervalo.

O que isto NÃO é: a hipótese de domínio ainda precisa ser descarregada para `ζ = a′ Ω`,
`a′ ∈ M′`, `0 ≤ a′ ≤ 1` (cálculo funcional da parte positiva); e não é o teorema de Tomita.
Não conta passos de máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.AProjecaoRealCaiNoIntervalo

open TGLExt.OVetorDominadoMoraNaAlgebra TGLExt.OParTemConjugacao

noncomputable section

attribute [local instance] InnerProductSpace.complexToReal

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- O comutante, como subálgebra. -/
abbrev comut (M : VonNeumannAlgebra H) : Subalgebra ℂ (H →L[ℂ] H) :=
  M.commutant.toStarSubalgebra.toSubalgebra

/-- Os vetores `h Ω` com `h ∈ M` contração positiva. -/
def intervalo (M : VonNeumannAlgebra H) (Ω : H) : Set H :=
  {v | ∃ h ∈ M, star h = h ∧ (∀ y, 0 ≤ (inner ℂ (h y) y).re) ∧ (∀ y, ‖h y‖ ≤ ‖y‖) ∧ h Ω = v}

theorem sim_de_estrela (h : H →L[ℂ] H) (hsa : star h = h) (u w : H) :
    inner ℂ (h u) w = inner ℂ u (h w) := by
  have key := ContinuousLinearMap.adjoint_inner_left h w u
  rw [← ContinuousLinearMap.star_eq_adjoint, hsa] at key
  exact key

theorem estrela_de_sim (X : H →L[ℂ] H)
    (hs : ∀ y z, inner ℂ (X y) z = inner ℂ y (X z)) : star X = X := by
  rw [ContinuousLinearMap.star_eq_adjoint]
  exact ((ContinuousLinearMap.eq_adjoint_iff X X).mpr hs).symm

theorem smul_mem_vN (M : VonNeumannAlgebra H) (c : ℂ) (h : H →L[ℂ] H) (hh : h ∈ M) :
    c • h ∈ M := by
  have h1 : h ∈ M.toStarSubalgebra := hh
  have h2 : c • h ∈ M.toStarSubalgebra := SMulMemClass.smul_mem c h1
  exact h2

theorem estrela_real (r : ℝ) (a : H →L[ℂ] H) (hsa : star a = a) :
    star ((r : ℂ) • a) = (r : ℂ) • a := by
  rw [star_smul, hsa]
  congr 1
  exact Complex.conj_ofReal r

theorem troca (M : VonNeumannAlgebra H) (b : H →L[ℂ] H) (hb : b ∈ M.commutant)
    (h : H →L[ℂ] H) (hh : h ∈ M) (v : H) : b (h v) = h (b v) := by
  have hc : h * b = b * h := VonNeumannAlgebra.mem_commutant_iff.mp hb h hh
  exact (congrArg (fun T : H →L[ℂ] H => T v) hc).symm

theorem zero_no_intervalo (M : VonNeumannAlgebra H) (Ω : H) : (0 : H) ∈ intervalo M Ω :=
  ⟨0, zero_mem M, star_zero _, fun y => by simp, fun y => by simp, by simp⟩

theorem intervalo_convexo (M : VonNeumannAlgebra H) (Ω : H) : Convex ℝ (intervalo M Ω) := by
  intro x hx y hy a b ha hb hab
  obtain ⟨h, hh, hsa, hpos, hn, rfl⟩ := hx
  obtain ⟨k, hk, ksa, kpos, kn, rfl⟩ := hy
  refine ⟨(a : ℂ) • h + (b : ℂ) • k,
    add_mem (smul_mem_vN M _ h hh) (smul_mem_vN M _ k hk), ?_, ?_, ?_, ?_⟩
  · rw [star_add, estrela_real a h hsa, estrela_real b k ksa]
  · intro z
    rw [add_apply, smul_apply, smul_apply, inner_add_left, inner_smul_left, inner_smul_left,
      Complex.conj_ofReal, Complex.conj_ofReal, Complex.add_re, Complex.re_ofReal_mul,
      Complex.re_ofReal_mul]
    exact add_nonneg (mul_nonneg ha (hpos z)) (mul_nonneg hb (kpos z))
  · intro z
    rw [add_apply, smul_apply, smul_apply]
    calc ‖(a : ℂ) • h z + (b : ℂ) • k z‖
        ≤ ‖(a : ℂ) • h z‖ + ‖(b : ℂ) • k z‖ := norm_add_le _ _
      _ = a * ‖h z‖ + b * ‖k z‖ := by
          rw [norm_smul, norm_smul, Complex.norm_real, Complex.norm_real,
            Real.norm_of_nonneg ha, Real.norm_of_nonneg hb]
      _ ≤ a * ‖z‖ + b * ‖z‖ :=
          add_le_add (mul_le_mul_of_nonneg_left (hn z) ha) (mul_le_mul_of_nonneg_left (kn z) hb)
      _ = ‖z‖ := by rw [← add_mul, hab, one_mul]
  · rw [add_apply, smul_apply, smul_apply, Complex.coe_smul, Complex.coe_smul]

/-- ★ O intervalo é fechado na norma: a compacidade fraca de Sakai trocada pelo vetor
dominado. -/
theorem intervalo_fechado (M : VonNeumannAlgebra H) (Ω : H)
    (hd : DenseRange (noVetor (comut M) Ω)) : IsClosed (intervalo M Ω) := by
  refine isClosed_of_closure_subset fun η hη => ?_
  have hdom : ∀ b ∈ M.commutant, ‖b η‖ ≤ ‖b Ω‖ := by
    intro b hb
    have hsub : intervalo M Ω ⊆ {v | ‖b v‖ ≤ ‖b Ω‖} := by
      rintro _ ⟨h, hh, -, -, hn, rfl⟩
      show ‖b (h Ω)‖ ≤ ‖b Ω‖
      rw [troca M b hb h hh Ω]
      exact hn _
    exact closure_minimal hsub (isClosed_le b.continuous.norm continuous_const) hη
  have hsym : ∀ b ∈ M.commutant, ∀ c ∈ M.commutant,
      inner ℂ (b η) (c Ω) = inner ℂ (b Ω) (c η) := by
    intro b hb c hc
    have hsub : intervalo M Ω ⊆ {v | inner ℂ (b v) (c Ω) = inner ℂ (b Ω) (c v)} := by
      rintro _ ⟨h, hh, hsa, -, -, rfl⟩
      show inner ℂ (b (h Ω)) (c Ω) = inner ℂ (b Ω) (c (h Ω))
      rw [troca M b hb h hh Ω, troca M c hc h hh Ω]
      exact sim_de_estrela h hsa _ _
    exact closure_minimal hsub
      (isClosed_eq (b.continuous.inner continuous_const) (continuous_const.inner c.continuous)) hη
  have hpos : ∀ b ∈ M.commutant, 0 ≤ (inner ℂ (b η) (b Ω)).re := by
    intro b hb
    have hsub : intervalo M Ω ⊆ {v | 0 ≤ (inner ℂ (b v) (b Ω)).re} := by
      rintro _ ⟨h, hh, -, hp, -, rfl⟩
      show 0 ≤ (inner ℂ (b (h Ω)) (b Ω)).re
      rw [troca M b hb h hh Ω]
      exact hp _
    exact closure_minimal hsub
      (isClosed_le continuous_const
        (Complex.continuous_re.comp (b.continuous.inner continuous_const))) hη
  obtain ⟨X, hX, hXΩ, hXn, hXcom⟩ := extensao (comut M) Ω η hd 1
    (fun a => by rw [one_mul]; exact hdom a a.2)
  have hXM : X ∈ M := by
    rw [← VonNeumannAlgebra.commutant_commutant M, VonNeumannAlgebra.mem_commutant_iff]
    intro g hg
    exact (hXcom g hg).symm
  have hXs : ∀ y z, inner ℂ (X y) z = inner ℂ y (X z) := by
    intro y z
    refine isClosed_property (p := fun y => inner ℂ (X y) z = inner ℂ y (X z)) hd
      (isClosed_eq (X.continuous.inner continuous_const) (continuous_id.inner continuous_const))
      (fun a => ?_) y
    refine isClosed_property
      (p := fun z => inner ℂ (X (noVetor (comut M) Ω a)) z =
        inner ℂ (noVetor (comut M) Ω a) (X z)) hd
      (isClosed_eq (continuous_const.inner continuous_id) (continuous_const.inner X.continuous))
      (fun c => ?_) z
    show inner ℂ (X ((a : H →L[ℂ] H) Ω)) ((c : H →L[ℂ] H) Ω) =
      inner ℂ ((a : H →L[ℂ] H) Ω) (X ((c : H →L[ℂ] H) Ω))
    rw [hX a, hX c]
    exact hsym a a.2 c c.2
  have hXp : ∀ y, 0 ≤ (inner ℂ (X y) y).re := by
    intro y
    refine isClosed_property (p := fun y => 0 ≤ (inner ℂ (X y) y).re) hd
      (isClosed_le continuous_const
        (Complex.continuous_re.comp (X.continuous.inner continuous_id)))
      (fun a => ?_) y
    show 0 ≤ (inner ℂ (X ((a : H →L[ℂ] H) Ω)) ((a : H →L[ℂ] H) Ω)).re
    rw [hX a]
    exact hpos a a.2
  exact ⟨X, hXM, estrela_de_sim X hXs, hXp, fun y => (hXn y).trans_eq (one_mul _), hXΩ⟩

/-- Todo vetor do subespaço real do par é limite de `x Ω`, com `x ∈ M` auto-adjunto. -/
theorem aproxima (M : VonNeumannAlgebra H) (Ω ξ : H)
    (hξ : ξ ∈ Kpar M.toStarSubalgebra Ω) (δ : ℝ) (hδ : 0 < δ) :
    ∃ x ∈ M, star x = x ∧ ‖ξ - x Ω‖ < δ := by
  have hspan : ∀ w ∈ Submodule.span ℝ {v | ∃ a ∈ M.toStarSubalgebra, star a = a ∧ a Ω = v},
      ∃ x ∈ M, star x = x ∧ x Ω = w := by
    intro w hw
    induction hw using Submodule.span_induction with
    | mem v hv =>
        obtain ⟨a, ha, hsa, rfl⟩ := hv
        exact ⟨a, ha, hsa, rfl⟩
    | zero => exact ⟨0, zero_mem M, star_zero _, by simp⟩
    | add u v _ _ hu hv =>
        obtain ⟨a, ha, hsa, rfl⟩ := hu
        obtain ⟨c, hc, hsc, rfl⟩ := hv
        exact ⟨a + c, add_mem ha hc, by rw [star_add, hsa, hsc], rfl⟩
    | smul r v _ hv =>
        obtain ⟨a, ha, hsa, rfl⟩ := hv
        exact ⟨(r : ℂ) • a, smul_mem_vN M _ a ha, estrela_real r a hsa,
          by rw [smul_apply, Complex.coe_smul]⟩
  have hcl : ξ ∈ closure ((Submodule.span ℝ
      {v | ∃ a ∈ M.toStarSubalgebra, star a = a ∧ a Ω = v} : Submodule ℝ H) : Set H) := by
    have h : ξ ∈ (((Submodule.span ℝ
        {v | ∃ a ∈ M.toStarSubalgebra, star a = a ∧ a Ω = v}).topologicalClosure :
        Submodule ℝ H) : Set H) := hξ
    rwa [Submodule.topologicalClosure_coe] at h
  obtain ⟨w, hw, hdist⟩ := Metric.mem_closure_iff.mp hcl δ hδ
  obtain ⟨x, hx, hsx, rfl⟩ := hspan w hw
  exact ⟨x, hx, hsx, by rw [← dist_eq_norm]; exact hdist⟩

omit [CompleteSpace H] in
theorem re_le (u a b : H) :
    (inner ℂ u a).re ≤ (inner ℂ u b).re + ‖u‖ * ‖a - b‖ := by
  have h : (inner ℂ u (a - b)).re ≤ ‖u‖ * ‖a - b‖ := re_inner_le_norm (𝕜 := ℂ) u (a - b)
  rw [inner_sub_right, Complex.sub_re] at h
  linarith

omit [CompleteSpace H] in
theorem re_sim (u w : H) : (inner ℂ u w).re = (inner ℂ w u).re :=
  inner_re_symm (𝕜 := ℂ) u w

/-- ★ A projeção real de um vetor dominado pelo intervalo cai no intervalo. -/
theorem a_projecao_real_cai_no_intervalo (M : VonNeumannAlgebra H) (Ω : H)
    (hd : DenseRange (noVetor (comut M) Ω)) (ζ : H)
    (hζ : ∀ x ∈ M, star x = x → ∀ ε : ℝ, 0 < ε →
      ∃ w ∈ intervalo M Ω, (inner ℂ ζ (x Ω)).re ≤ (inner ℂ w (x Ω)).re + ε) :
    (Kpar M.toStarSubalgebra Ω).starProjection ζ ∈ intervalo M Ω := by
  obtain ⟨p, hpdef⟩ : ∃ p : H, p = (Kpar M.toStarSubalgebra Ω).starProjection ζ := ⟨_, rfl⟩
  rw [← hpdef]
  obtain ⟨v, hv, hmin⟩ := exists_norm_eq_iInf_of_complete_convex ⟨0, zero_no_intervalo M Ω⟩
    (intervalo_fechado M Ω hd).isComplete (intervalo_convexo M Ω) p
  have hvar : ∀ w ∈ intervalo M Ω, (inner ℂ (p - v) (w - v)).re ≤ 0 :=
    (norm_eq_iInf_iff_real_inner_le_zero (intervalo_convexo M Ω) hv).mp hmin
  have hvK : v ∈ Kpar M.toStarSubalgebra Ω := by
    obtain ⟨h, hh, hsa, -, -, rfl⟩ := hv
    exact mem_Kpar M.toStarSubalgebra Ω h hh hsa
  have hpK : p ∈ Kpar M.toStarSubalgebra Ω := by
    rw [hpdef]
    exact (Kpar M.toStarSubalgebra Ω).starProjection_apply_mem ζ
  obtain ⟨ξ, hξdef⟩ : ∃ ξ : H, ξ = p - v := ⟨_, rfl⟩
  have hξK : ξ ∈ Kpar M.toStarSubalgebra Ω := by
    rw [hξdef]
    exact sub_mem hpK hvK
  have hG : ‖ξ‖ ^ 2 = (inner ℂ p ξ).re - (inner ℂ v ξ).re := by
    have h2 : (inner ℂ ξ ξ).re = ‖ξ‖ ^ 2 := inner_self_eq_norm_sq (𝕜 := ℂ) ξ
    have h3 : inner ℂ ξ ξ = inner ℂ p ξ - inner ℂ v ξ := by
      rw [← inner_sub_left, ← hξdef]
    rw [← h2, h3, Complex.sub_re]
  have key : ∀ e : ℝ, 0 < e → ‖ξ‖ ^ 2 ≤ e := by
    intro e he
    obtain ⟨c, hcdef⟩ : ∃ c : ℝ, c = ‖p‖ + ‖Ω‖ + 1 := ⟨_, rfl⟩
    have hc : 0 < c := by rw [hcdef]; positivity
    obtain ⟨δ, hδdef⟩ : ∃ δ : ℝ, δ = e / (2 * c) := ⟨_, rfl⟩
    have hδ : 0 < δ := by rw [hδdef]; positivity
    have hcδ : c * δ = e / 2 := by
      rw [hδdef, mul_div_assoc', mul_comm c e, mul_div_mul_right _ _ hc.ne']
    have hcδ' : c * δ = ‖p‖ * δ + ‖Ω‖ * δ + δ := by rw [hcdef]; ring
    obtain ⟨x, hx, hsx, hxd⟩ := aproxima M Ω ξ hξK δ hδ
    obtain ⟨w, hw, hwle⟩ := hζ x hx hsx (e / 2) (by positivity)
    have hxK : x Ω ∈ Kpar M.toStarSubalgebra Ω := mem_Kpar M.toStarSubalgebra Ω x hx hsx
    have h1 : (inner ℂ p (x Ω)).re = (inner ℂ ζ (x Ω)).re := by
      have h := (Kpar M.toStarSubalgebra Ω).inner_starProjection_left_eq_right ζ (x Ω)
      rw [(Submodule.starProjection_eq_self_iff (K := Kpar M.toStarSubalgebra Ω)).mpr hxK] at h
      rw [hpdef]
      exact h
    have hE0 := hvar w hw
    have hE : (inner ℂ ξ w).re ≤ (inner ℂ ξ v).re := by
      rw [← hξdef, inner_sub_right, Complex.sub_re] at hE0
      linarith
    have hwn : ‖w‖ ≤ ‖Ω‖ := by
      obtain ⟨k, -, -, -, kn, rfl⟩ := hw
      exact kn Ω
    have hA := re_le p ξ (x Ω)
    have hD := re_le w (x Ω) ξ
    rw [norm_sub_rev (x Ω) ξ] at hD
    have hF := re_sim w ξ
    have hF' := re_sim v ξ
    have hm1 : ‖w‖ * ‖ξ - x Ω‖ ≤ ‖Ω‖ * δ :=
      mul_le_mul hwn hxd.le (norm_nonneg _) (norm_nonneg _)
    have hm2 : ‖p‖ * ‖ξ - x Ω‖ ≤ ‖p‖ * δ :=
      mul_le_mul_of_nonneg_left hxd.le (norm_nonneg _)
    linarith
  have h0 : ‖ξ‖ ^ 2 ≤ 0 :=
    le_of_forall_pos_le_add (fun e he => by rw [zero_add]; exact key e he)
  have hξ0 : ξ = 0 := by
    have h1 : ‖ξ‖ ^ 2 = 0 := le_antisymm h0 (sq_nonneg _)
    exact norm_eq_zero.mp ((pow_eq_zero_iff two_ne_zero).mp h1)
  have hpv : p - v = 0 := by rw [← hξdef]; exact hξ0
  rw [sub_eq_zero.mp hpv]
  exact hv

end

end TGLExt.AProjecaoRealCaiNoIntervalo
