import TGLExt.AAssinaturaEOGrupoDasCunhas
import TGLExt.QuedaSemGeometria

/-!
# A cinemática do atlas curvo

O registro gravitacional dá, em cada ponto de cada carta, uma métrica de assinatura de Lorentz:
`recordMetric R x = eᵀ η e` com `e` inversível (`record_metric_lorentz`). Este módulo prova o que essa
moldura carrega, ponto a ponto:

1. A assinatura em cada ponto: a métrica do registro é preservada infinitesimalmente pelos três
   geradores de boost da moldura, `e⁻¹ Kᵢ e`, e toda forma bilinear preservada por eles é múltipla dela.
2. Duas molduras da mesma métrica diferem por uma transformação de Lorentz, e a família de cunhas
   tangentes de um ponto (as imagens da cunha direita pelo grupo das cunhas, lidas na moldura) não
   depende da moldura escolhida.
3. O grupo das cunhas é transitivo nas direções nulas de cada folha do cone: toda direção nula não nula
   é a imagem de `(1,1,0,0)` ou de `−(1,1,0,0)`.
4. A metade cinemática da isotropia do atlas curvo (`IsotropicPostOver.covers`): o grupo das cunhas,
   transportado pela moldura do registro em cada ponto, leva as duas direções nulas de base de cada
   ponto a toda direção nula do ponto. Logo a H3 nomeada no atlas inteiro reduz-se a duas hipóteses:
   a covariância local do predicado de Clausius sob essa ação, e a H3 nas duas direções de base de cada
   ponto.

Fora deste módulo, e aberto: a dinâmica do caso curvo (uma rede de cunhas num espaço-tempo curvo com
Bisognano–Wichmann e KMS) e a covariância local do predicado de Clausius, que é carga
(`AuditF23Flat.s8_h3_is_load_bearing`: a H3 falha com fonte anisotrópica).
-/
set_option autoImplicit false
set_option maxHeartbeats 2400000

namespace TGLExt.ACinematicaDoAtlasCurvo

open Matrix TGLExt TGLExt.AAssinaturaEOGrupoDasCunhas
open F1Fecho.OrbitalSpatial ChatgptAudit.WignerOrbit016 ChatgptAudit.WignerRapidityMeasure016
open ChatgptAudit ChatgptAudit.GeneralClausius ChatgptAudit.GravitationalRecord
open ChatgptAudit.F23CurvedFieldLigand TGLExt.QuedaSemGeometria

noncomputable section

/-! ## 0. Molduras -/

theorem mulVec_inv_cancel {e : Matrix (Fin 4) (Fin 4) ℝ} (he : IsUnit e.det) (v : Fin 4 → ℝ) :
    e *ᵥ (e⁻¹ *ᵥ v) = v := by
  rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv (A := e) he, Matrix.one_mulVec]

theorem inv_mulVec_cancel {e : Matrix (Fin 4) (Fin 4) ℝ} (he : IsUnit e.det) (v : Fin 4 → ℝ) :
    e⁻¹ *ᵥ (e *ᵥ v) = v := by
  rw [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul (A := e) he, Matrix.one_mulVec]

theorem transposta_inv_mul {e : Matrix (Fin 4) (Fin 4) ℝ} (he : IsUnit e.det) : (e⁻¹)ᵀ * eᵀ = 1 := by
  rw [← Matrix.transpose_mul, Matrix.mul_nonsing_inv (A := e) he, Matrix.transpose_one]

theorem transposta_mul_inv {e : Matrix (Fin 4) (Fin 4) ℝ} (he : IsUnit e.det) : eᵀ * (e⁻¹)ᵀ = 1 := by
  rw [← Matrix.transpose_mul, Matrix.nonsing_inv_mul (A := e) he, Matrix.transpose_one]

/-! ## 1. A assinatura em cada ponto -/

/-- A métrica de uma moldura é preservada pelos boosts da moldura. -/
theorem preservada_na_moldura (e : Matrix (Fin 4) (Fin 4) ℝ) (he : IsUnit e.det)
    (K : Matrix (Fin 4) (Fin 4) ℝ) (hK : InSOEta eta4 K) :
    InSOEta (eᵀ * eta4 * e) (e⁻¹ * K * e) := by
  have hK' : Kᵀ * eta4 + eta4 * K = 0 := hK
  show (e⁻¹ * K * e)ᵀ * (eᵀ * eta4 * e) + (eᵀ * eta4 * e) * (e⁻¹ * K * e) = 0
  have expand : (e⁻¹ * K * e)ᵀ * (eᵀ * eta4 * e) + (eᵀ * eta4 * e) * (e⁻¹ * K * e) =
      eᵀ * (Kᵀ * eta4 + eta4 * K) * e := by
    simp only [Matrix.transpose_mul, Matrix.mul_add, Matrix.add_mul, Matrix.mul_assoc]
    rw [← Matrix.mul_assoc (e⁻¹)ᵀ eᵀ, transposta_inv_mul he, Matrix.one_mul,
      ← Matrix.mul_assoc e e⁻¹, Matrix.mul_nonsing_inv (A := e) he, Matrix.one_mul]
  rw [expand, hK', Matrix.mul_zero, Matrix.zero_mul]

/-- [KERNEL] ★★ A ASSINATURA NUMA MOLDURA: se `e` é inversível, uma forma bilinear preservada
    infinitesimalmente pelos três geradores de boost da moldura, `e⁻¹ Kᵢ e`, é múltipla de `eᵀ η e`. -/
theorem rigidez_na_moldura (e : Matrix (Fin 4) (Fin 4) ℝ) (he : IsUnit e.det)
    (G : Matrix (Fin 4) (Fin 4) ℝ)
    (h1 : InSOEta G (e⁻¹ * K1 * e)) (h2 : InSOEta G (e⁻¹ * K2 * e)) (h3 : InSOEta G (e⁻¹ * K3 * e)) :
    G = ((e⁻¹)ᵀ * G * e⁻¹) 0 0 • (eᵀ * eta4 * e) := by
  have key : ∀ K : Matrix (Fin 4) (Fin 4) ℝ, InSOEta G (e⁻¹ * K * e) →
      InSOEta ((e⁻¹)ᵀ * G * e⁻¹) K := by
    intro K hK
    have hK' : (e⁻¹ * K * e)ᵀ * G + G * (e⁻¹ * K * e) = 0 := hK
    show Kᵀ * ((e⁻¹)ᵀ * G * e⁻¹) + ((e⁻¹)ᵀ * G * e⁻¹) * K = 0
    have expand : Kᵀ * ((e⁻¹)ᵀ * G * e⁻¹) + ((e⁻¹)ᵀ * G * e⁻¹) * K =
        (e⁻¹)ᵀ * ((e⁻¹ * K * e)ᵀ * G + G * (e⁻¹ * K * e)) * e⁻¹ := by
      simp only [Matrix.transpose_mul, Matrix.mul_add, Matrix.add_mul, Matrix.mul_assoc]
      rw [← Matrix.mul_assoc (e⁻¹)ᵀ eᵀ, transposta_inv_mul he, Matrix.one_mul,
        Matrix.mul_nonsing_inv (A := e) he, Matrix.mul_one]
    rw [expand, hK', Matrix.mul_zero, Matrix.zero_mul]
  have hrig := ThreeBoostRigidity.rigidity _
    ((ThreeBoostRigidity.common_iff _).2 ⟨key K1 h1, key K2 h2, key K3 h3⟩)
  have hback : G = eᵀ * ((e⁻¹)ᵀ * G * e⁻¹) * e := by
    simp only [Matrix.mul_assoc]
    rw [← Matrix.mul_assoc eᵀ (e⁻¹)ᵀ, transposta_mul_inv he, Matrix.one_mul,
      Matrix.nonsing_inv_mul (A := e) he, Matrix.mul_one]
  calc G = eᵀ * ((e⁻¹)ᵀ * G * e⁻¹) * e := hback
    _ = eᵀ * (((e⁻¹)ᵀ * G * e⁻¹) 0 0 • eta4) * e := congrArg (fun M => eᵀ * M * e) hrig
    _ = ((e⁻¹)ᵀ * G * e⁻¹) 0 0 • (eᵀ * eta4 * e) := by rw [Matrix.mul_smul, Matrix.smul_mul]

open Classical in
/-- A moldura que o registro garante em cada ponto da carta (uma escolha). -/
def moldura {U : Set Coordinate4} (R : GravitationalResponseRecord U) (x : Coordinate4) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  if h : x ∈ U then Classical.choose (record_metric_lorentz R x h) else 1

theorem moldura_spec {U : Set Coordinate4} (R : GravitationalResponseRecord U) {x : Coordinate4}
    (hx : x ∈ U) :
    IsUnit (moldura R x).det ∧ recordMetric R x = (moldura R x)ᵀ * eta4 * moldura R x := by
  simp only [moldura, dif_pos hx]
  exact Classical.choose_spec (record_metric_lorentz R x hx)

/-- [KERNEL] ★★★ A ASSINATURA EM CADA PONTO DO REGISTRO: em cada ponto `x` de uma carta, a métrica do
    registro é preservada infinitesimalmente pelos três geradores de boost da moldura, e toda forma
    bilinear preservada por eles é múltipla dela. -/
theorem a_assinatura_em_cada_ponto {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    {x : Coordinate4} (hx : x ∈ U) :
    (InSOEta (recordMetric R x) ((moldura R x)⁻¹ * K1 * moldura R x) ∧
      InSOEta (recordMetric R x) ((moldura R x)⁻¹ * K2 * moldura R x) ∧
      InSOEta (recordMetric R x) ((moldura R x)⁻¹ * K3 * moldura R x)) ∧
    ∀ G : Matrix (Fin 4) (Fin 4) ℝ,
      InSOEta G ((moldura R x)⁻¹ * K1 * moldura R x) →
      InSOEta G ((moldura R x)⁻¹ * K2 * moldura R x) →
      InSOEta G ((moldura R x)⁻¹ * K3 * moldura R x) →
      ∃ c : ℝ, G = c • recordMetric R x := by
  obtain ⟨he, hg⟩ := moldura_spec R hx
  obtain ⟨g1, g2, g3, -, -, -⟩ := generators_in_so13
  refine ⟨?_, ?_⟩
  · rw [hg]
    exact ⟨preservada_na_moldura _ he K1 g1, preservada_na_moldura _ he K2 g2,
      preservada_na_moldura _ he K3 g3⟩
  · intro G h1 h2 h3
    refine ⟨(((moldura R x)⁻¹)ᵀ * G * (moldura R x)⁻¹) 0 0, ?_⟩
    rw [hg]
    exact rigidez_na_moldura _ he G h1 h2 h3

/-! ## 2. As cunhas tangentes de um ponto não dependem da moldura -/

/-- [KERNEL] Duas molduras da mesma métrica diferem por uma transformação de Lorentz: `f e⁻¹`. -/
theorem molduras_da_mesma_metrica (e f : Matrix (Fin 4) (Fin 4) ℝ) (he : IsUnit e.det)
    (h : fᵀ * eta4 * f = eᵀ * eta4 * e) : IsLorentz (f * e⁻¹) := by
  show (f * e⁻¹)ᵀ * eta4 * (f * e⁻¹) = eta4
  calc (f * e⁻¹)ᵀ * eta4 * (f * e⁻¹) = (e⁻¹)ᵀ * (fᵀ * eta4 * f) * e⁻¹ := by
        rw [Matrix.transpose_mul]
        simp only [Matrix.mul_assoc]
    _ = (e⁻¹)ᵀ * (eᵀ * eta4 * e) * e⁻¹ := by rw [h]
    _ = ((e⁻¹)ᵀ * eᵀ) * eta4 * (e * e⁻¹) := by simp only [Matrix.mul_assoc]
    _ = eta4 := by
        rw [transposta_inv_mul he, Matrix.mul_nonsing_inv (A := e) he, Matrix.one_mul, Matrix.mul_one]

/-- A cunha direita no espaço tangente. -/
def cunhaTangente : Set (Fin 4 → ℝ) := {u | |u 0| < u 1}

/-- As cunhas tangentes lidas na moldura `e`: `{v | L⁻¹ e v ∈ cunha direita}`, `L` no grupo das cunhas. -/
def cunhasNaMoldura (e : Matrix (Fin 4) (Fin 4) ℝ) : Set (Set (Fin 4 → ℝ)) :=
  {W | ∃ L ∈ generatedLorentz, W = {v | (L⁻¹).val *ᵥ (e *ᵥ v) ∈ cunhaTangente}}

theorem reversao_inv_val : (reversao⁻¹).val = reversaoMat := by
  show lorentzInv reversaoMat = reversaoMat
  unfold lorentzInv reversaoMat eta4
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Matrix.diagonal_apply]

theorem reversao_tangente (u : Fin 4 → ℝ) :
    reversaoMat *ᵥ u ∈ cunhaTangente ↔ u ∈ cunhaTangente := by
  show |(reversaoMat *ᵥ u) 0| < (reversaoMat *ᵥ u) 1 ↔ |u 0| < u 1
  simp [reversaoMat, Matrix.mulVec_diagonal]

/-- [KERNEL] ★★ AS CUNHAS TANGENTES NÃO DEPENDEM DA MOLDURA: se `f` e `e` são molduras inversíveis da
    mesma métrica, a família de cunhas lida em `f` é a lida em `e`. -/
theorem cunhas_independem_da_moldura (e f : Matrix (Fin 4) (Fin 4) ℝ) (he : IsUnit e.det)
    (hf : IsUnit f.det) (h : fᵀ * eta4 * f = eᵀ * eta4 * e) :
    cunhasNaMoldura f = cunhasNaMoldura e := by
  have incl : ∀ (a b : Matrix (Fin 4) (Fin 4) ℝ), IsUnit a.det → bᵀ * eta4 * b = aᵀ * eta4 * a →
      cunhasNaMoldura b ⊆ cunhasNaMoldura a := by
    intro a b ha hab
    rintro W ⟨L, hL, rfl⟩
    obtain ⟨Λ, hΛ⟩ : ∃ Λ : LorentzGrp, Λ.val = b * a⁻¹ :=
      ⟨⟨b * a⁻¹, molduras_da_mesma_metrica a b ha hab⟩, rfl⟩
    have hba : ∀ v, b *ᵥ v = Λ.val *ᵥ (a *ᵥ v) := by
      intro v
      rw [hΛ, Matrix.mulVec_mulVec, Matrix.mul_assoc, Matrix.nonsing_inv_mul (A := a) ha,
        Matrix.mul_one]
    have key : ∀ v, (L⁻¹).val *ᵥ (b *ᵥ v) = ((Λ⁻¹ * L)⁻¹).val *ᵥ (a *ᵥ v) := by
      intro v
      rw [hba, _root_.mul_inv_rev (Λ⁻¹) L, _root_.inv_inv, lorentzGrp_mul_val L⁻¹ Λ]
      exact Matrix.mulVec_mulVec _ _ _
    rcases lt_or_gt_of_ne (entrada_temporal_nao_nula (Λ⁻¹ * L)) with hneg | hpos
    · refine ⟨Λ⁻¹ * L * reversao, (o_grupo_das_cunhas_e_o_ortocrono _).2 ?_, ?_⟩
      · rw [lorentzGrp_mul_val (Λ⁻¹ * L) reversao]
        simp [reversao, reversaoMat, Matrix.mul_diagonal]
        linarith
      · ext v
        simp only [Set.mem_setOf_eq]
        rw [key, _root_.mul_inv_rev (Λ⁻¹ * L) reversao, lorentzGrp_mul_val reversao⁻¹ (Λ⁻¹ * L)⁻¹,
          ← Matrix.mulVec_mulVec, reversao_inv_val, reversao_tangente]
    · refine ⟨Λ⁻¹ * L, (o_grupo_das_cunhas_e_o_ortocrono _).2 hpos, ?_⟩
      ext v
      simp only [Set.mem_setOf_eq]
      rw [key]
  have h' : eᵀ * eta4 * e = fᵀ * eta4 * f := h.symm
  exact Set.Subset.antisymm (incl e f he h) (incl f e hf h')

/-! ## 3. O grupo das cunhas é transitivo nas direções nulas -/

/-- A direção nula de base `(1, 1, 0, 0)`. -/
def nulaBase : Fin 4 → ℝ := ![1, 1, 0, 0]

theorem quad_eq_pairing (v : Fin 4 → ℝ) : tensorQuad eta4 v = orbitPairing v v :=
  (orbitPairing_eq_eta v v).symm

theorem quad_lorentz (L : LorentzGrp) (v : Fin 4 → ℝ) :
    tensorQuad eta4 (L.val *ᵥ v) = tensorQuad eta4 v := by
  rw [← tensorQuad_congruence, show L.valᵀ * eta4 * L.val = eta4 from L.2]

theorem norma_espacial (a : Fin 4 → ℝ) :
    ‖spacetimeSpatial a‖ ^ 2 = a 0 ^ 2 - orbitPairing a a := by
  rw [orbitPairing_spatial, real_inner_self_eq_norm_sq]
  ring

theorem boost_na_nula (χ : ℝ) : boostMat χ *ᵥ nulaBase = Real.exp χ • nulaBase := by
  rw [← Real.cosh_add_sinh]
  ext i
  fin_cases i <;> simp [boostMat, nulaBase, Matrix.mulVec, dotProduct, Fin.sum_univ_four]

theorem espacial_da_nula (c : ℝ) : spacetimeSpatial (c • nulaBase) = c • longitudinalUnit := by
  have h : (c • nulaBase : Fin 4 → ℝ) = ![c, c, 0, 0] := by
    ext i
    fin_cases i <;> simp [nulaBase]
  rw [h]
  change spatialChart (![0, 0], c) = c • spatialChart ((0 : Transverse), 1)
  have hz : (![0, 0] : Transverse) = 0 := by funext i; fin_cases i <;> rfl
  rw [hz, ← spatialChart_smul]
  congr 1
  simp

/-- [KERNEL] ★ Toda direção nula do futuro é a imagem de `(1,1,0,0)` por um elemento do grupo das
    cunhas: um boost no eixo da cunha seguido de uma reflexão espacial. -/
theorem transitivo_nas_nulas_futuras (n : Fin 4 → ℝ) (hn0 : 0 < n 0) (hn : tensorQuad eta4 n = 0) :
    ∃ L ∈ generatedLorentz, L.val *ᵥ nulaBase = n := by
  have hsq : ‖spacetimeSpatial n‖ ^ 2 = n 0 ^ 2 := by
    have h := norma_espacial n
    rw [← quad_eq_pairing, hn, sub_zero] at h
    exact h
  have hv : ‖spacetimeSpatial n‖ = n 0 := by
    have hpos : 0 < ‖spacetimeSpatial n‖ + n 0 := by
      have := norm_nonneg (spacetimeSpatial n)
      linarith
    have h2 : (‖spacetimeSpatial n‖ - n 0) * (‖spacetimeSpatial n‖ + n 0) = 0 := by
      linear_combination hsq
    rcases mul_eq_zero.mp h2 with h3 | h3
    · linarith
    · linarith
  have hw : ‖n 0 • longitudinalUnit‖ = ‖spacetimeSpatial n‖ := by
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos hn0, longitudinalUnit_norm, mul_one, hv]
  let Q : Spatial ≃ₗᵢ[ℝ] Spatial := (ℝ ∙ (n 0 • longitudinalUnit - spacetimeSpatial n))ᗮ.reflection
  have hQ : Q (n 0 • longitudinalUnit) = spacetimeSpatial n := Submodule.reflection_sub hw
  refine ⟨spatialLorentz Q * theBoost (Real.log (n 0)),
    generatedLorentz.mul_mem (spatialLorentz_mem_generated Q) (boost_mem_generated _), ?_⟩
  change (spatialMatrix Q * boostMat (Real.log (n 0))) *ᵥ nulaBase = n
  rw [← Matrix.mulVec_mulVec, boost_na_nula, Real.exp_log hn0, spatialMatrix_mulVec]
  apply spacetime_ext
  · show (n 0 • nulaBase) 0 = n 0
    simp [nulaBase]
  · rw [spacetimeSpatial_rotation, espacial_da_nula]
    exact hQ

/-- Uma direção nula não nula tem componente temporal não nula. -/
theorem nula_tem_tempo_nao_nulo (n : Fin 4 → ℝ) (hn : tensorQuad eta4 n = 0) (hne : n ≠ 0) :
    n 0 ≠ 0 := by
  intro h0
  have h := quad_eq_pairing n
  rw [hn] at h
  unfold orbitPairing at h
  rw [h0] at h
  have hs : n 1 ^ 2 + n 2 ^ 2 + n 3 ^ 2 = 0 := by linear_combination h
  have z1 : n 1 = 0 := (pow_eq_zero_iff two_ne_zero).mp
    (by nlinarith [sq_nonneg (n 1), sq_nonneg (n 2), sq_nonneg (n 3)])
  have z2 : n 2 = 0 := (pow_eq_zero_iff two_ne_zero).mp
    (by nlinarith [sq_nonneg (n 1), sq_nonneg (n 2), sq_nonneg (n 3)])
  have z3 : n 3 = 0 := (pow_eq_zero_iff two_ne_zero).mp
    (by nlinarith [sq_nonneg (n 1), sq_nonneg (n 2), sq_nonneg (n 3)])
  apply hne
  funext i
  fin_cases i <;> simp [h0, z1, z2, z3]

/-- [KERNEL] ★★ O GRUPO DAS CUNHAS É TRANSITIVO NAS DIREÇÕES NULAS DE CADA FOLHA DO CONE: toda direção
    nula não nula é a imagem de `(1,1,0,0)` (futuro) ou de `−(1,1,0,0)` (passado) por um elemento do
    grupo das cunhas. -/
theorem transitivo_nas_nulas (n : Fin 4 → ℝ) (hn : tensorQuad eta4 n = 0) (hne : n ≠ 0) :
    ∃ σ : ℝ, (σ = 1 ∨ σ = -1) ∧ ∃ L ∈ generatedLorentz, L.val *ᵥ (σ • nulaBase) = n := by
  rcases lt_or_gt_of_ne (nula_tem_tempo_nao_nulo n hn hne) with hneg | hpos
  · have hq : tensorQuad eta4 (-n) = 0 := by
      have : tensorQuad eta4 (-n) = tensorQuad eta4 n := by
        simp [tensorQuad, Matrix.mulVec_neg]
      rw [this]
      exact hn
    obtain ⟨L, hL, hLn⟩ := transitivo_nas_nulas_futuras (-n) (by simpa using hneg) hq
    refine ⟨-1, Or.inr rfl, L, hL, ?_⟩
    rw [Matrix.mulVec_smul, hLn]
    simp
  · obtain ⟨L, hL, hLn⟩ := transitivo_nas_nulas_futuras n hpos hn
    exact ⟨1, Or.inl rfl, L, hL, by rw [one_smul]; exact hLn⟩

/-! ## 4. A metade cinemática da isotropia no atlas curvo -/

theorem det_lorentz_ne_zero (L : LorentzGrp) : L.val.det ≠ 0 := by
  intro h
  have h2 := lorentz_det_sq L
  rw [h] at h2
  norm_num at h2

theorem nao_nula_transportada (e : Matrix (Fin 4) (Fin 4) ℝ) (he : IsUnit e.det) (L : LorentzGrp)
    (d : Fin 4 → ℝ) (hd : d ≠ 0) : e⁻¹ *ᵥ (L.val *ᵥ (e *ᵥ d)) ≠ 0 := by
  intro h
  have hinv : (e⁻¹).det ≠ 0 := (Matrix.isUnit_nonsing_inv_det (A := e) he).ne_zero
  exact hd (Matrix.eq_zero_of_mulVec_eq_zero he.ne_zero
    (Matrix.eq_zero_of_mulVec_eq_zero (det_lorentz_ne_zero L)
      (Matrix.eq_zero_of_mulVec_eq_zero hinv h)))

theorem nula_transportada (e : Matrix (Fin 4) (Fin 4) ℝ) (he : IsUnit e.det) (L : LorentzGrp)
    (d : Fin 4 → ℝ) (hd : tensorQuad (eᵀ * eta4 * e) d = 0) :
    tensorQuad (eᵀ * eta4 * e) (e⁻¹ *ᵥ (L.val *ᵥ (e *ᵥ d))) = 0 := by
  rw [tensorQuad_congruence, mulVec_inv_cancel he, quad_lorentz, ← tensorQuad_congruence]
  exact hd

variable {ι : Type}

/-- A ação do grupo das cunhas nas telas do atlas, transportada pela moldura do registro: na tela
    `(i, x, d)`, a direção `d` vai a `e⁻¹ L e d`, com `e` a moldura do registro em `x` e `L = f i x`. -/
def acaoLocal (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i))
    (f : ι → Coordinate4 → generatedLorentz) (p : H3Index U R) : H3Index U R :=
  ⟨(p.1.1, p.1.2.1, (moldura (R p.1.1) p.1.2.1)⁻¹ *ᵥ
      (((f p.1.1 p.1.2.1 : generatedLorentz) : LorentzGrp).val *ᵥ (moldura (R p.1.1) p.1.2.1 *ᵥ p.1.2.2))),
    p.2.1,
    nao_nula_transportada _ (moldura_spec (R p.1.1) p.2.1).1 _ _ p.2.2.1,
    by
      have hs := moldura_spec (R p.1.1) p.2.1
      have hn := p.2.2.2
      show tensorQuad (recordMetric (R p.1.1) p.1.2.1) _ = 0
      rw [hs.2] at hn ⊢
      exact nula_transportada _ hs.1 _ _ hn⟩

instance instSMulAcaoLocal (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i)) :
    SMul (ι → Coordinate4 → generatedLorentz) (H3Index U R) :=
  ⟨acaoLocal U R⟩

/-- As telas de base: em cada ponto de cada carta, as duas direções nulas `±e⁻¹(1,1,0,0)`. -/
def baseNula (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i)) :
    Set (H3Index U R) :=
  {p | ∃ σ : ℝ, (σ = 1 ∨ σ = -1) ∧ moldura (R p.1.1) p.1.2.1 *ᵥ p.1.2.2 = σ • nulaBase}

/-- [KERNEL] ★★★ AS DIREÇÕES NULAS DE CADA PONTO SÃO UMA ÓRBITA POR FOLHA: toda tela do atlas é a imagem
    de uma tela de base (do mesmo ponto) pela ação do grupo das cunhas transportado pela moldura. -/
theorem cobre (U : ι → Set Coordinate4) (R : ∀ i, GravitationalResponseRecord (U i))
    (w : H3Index U R) :
    ∃ b ∈ baseNula U R, ∃ f : ι → Coordinate4 → generatedLorentz, w = f • b := by
  obtain ⟨⟨i, x, d⟩, hx, hd, hn⟩ := w
  change x ∈ U i at hx
  change d ≠ 0 at hd
  change tensorQuad (recordMetric (R i) x) d = 0 at hn
  obtain ⟨he, hg⟩ := moldura_spec (R i) hx
  have hnull : tensorQuad eta4 (moldura (R i) x *ᵥ d) = 0 := by
    rw [← tensorQuad_congruence, ← hg]
    exact hn
  have hne : moldura (R i) x *ᵥ d ≠ 0 := by
    intro h
    exact hd (Matrix.eq_zero_of_mulVec_eq_zero he.ne_zero h)
  obtain ⟨σ, hσ, L, hL, hLd⟩ := transitivo_nas_nulas _ hnull hne
  have hbne : (moldura (R i) x)⁻¹ *ᵥ (σ • nulaBase) ≠ 0 := by
    intro h
    have h2 := congrArg (fun v => moldura (R i) x *ᵥ v) h
    simp only [mulVec_inv_cancel he, Matrix.mulVec_zero] at h2
    have h3 := congrArg (fun v => v 0) h2
    rcases hσ with rfl | rfl <;> simp [nulaBase] at h3
  have hbnull : tensorQuad (recordMetric (R i) x) ((moldura (R i) x)⁻¹ *ᵥ (σ • nulaBase)) = 0 := by
    rw [hg, tensorQuad_congruence, mulVec_inv_cancel he]
    rcases hσ with rfl | rfl <;>
      simp [tensorQuad, eta4, nulaBase, Matrix.mulVec, dotProduct, Fin.sum_univ_four,
        Matrix.diagonal_apply]
  refine ⟨⟨(i, x, (moldura (R i) x)⁻¹ *ᵥ (σ • nulaBase)), hx, hbne, hbnull⟩,
    ⟨σ, hσ, mulVec_inv_cancel he _⟩, fun _ _ => ⟨L, hL⟩, ?_⟩
  apply Subtype.ext
  show (i, x, d) = (i, x, (moldura (R i) x)⁻¹ *ᵥ (L.val *ᵥ (moldura (R i) x *ᵥ
    ((moldura (R i) x)⁻¹ *ᵥ (σ • nulaBase)))))
  rw [mulVec_inv_cancel he, hLd, inv_mulVec_cancel he]

/-- [KERNEL] ★★★ A METADE CINEMÁTICA DA ISOTROPIA DO ATLAS CURVO: para qualquer predicado nas telas que
    seja covariante sob a ação local do grupo das cunhas, a estrutura `IsotropicPostOver` vale com as
    telas de base de cada ponto. A parte `covers` é `cobre`; a covariância é a hipótese. -/
theorem a_cinematica_do_atlas_curvo (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i)) (P : H3Index U R → Prop)
    (hcov : ∀ (f : ι → Coordinate4 → generatedLorentz) (w : H3Index U R), P w → P (f • w)) :
    IsotropicPostOver (ι → Coordinate4 → generatedLorentz) (H3Index U R) P (baseNula U R) :=
  ⟨cobre U R, hcov⟩

/-- [KERNEL] ★★★ A H3 NO ATLAS CURVO REDUZ-SE A DUAS HIPÓTESES NOMEADAS: a covariância do predicado de
    Clausius sob a ação local do grupo das cunhas (transportada pela moldura do registro) e a H3 nas duas
    direções nulas de base de cada ponto dão a `NamedAtlasH3` inteira. As duas hipóteses seguem abertas
    (a covariância é carga: falha com fonte anisotrópica). -/
theorem namedAtlasH3_da_covariancia_local {eta : ℝ} (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i))
    (screens : ∀ i, MetricScreenFamily (U i) (recordMetric (R i)))
    (hcov : ∀ (f : ι → Coordinate4 → generatedLorentz) (w : H3Index U R),
      H3Pred eta U R screens w → H3Pred eta U R screens (f • w))
    (hbase : ∀ b ∈ baseNula U R, H3Pred eta U R screens b) :
    NamedAtlasH3 eta U R screens :=
  namedAtlasH3_of_one_screen_per_orbit (a_cinematica_do_atlas_curvo U R _ hcov) hbase

end

end TGLExt.ACinematicaDoAtlasCurvo
