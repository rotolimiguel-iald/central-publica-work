import TGLExt.Oficina418.AssinaturaDoPar
import TGLExt.F1Fecho394.LorentzFutureGenerationR6
import TGLExt.OVacuoNaCunhaTransformada
import TGLExt.OFluxoModularEOImpulso


/-!
# A assinatura e o grupo das cunhas

Três ligações, no espaço plano, entre a assinatura forçada pelos três boosts
(`ThreeBoostRigidity`) e o grupo das cunhas do campo de Maxwell livre (`generatedLorentz`,
`CunhasCovariantes`).

1. O grupo das cunhas é exatamente o grupo de Lorentz ortócrono (`Λ₀₀ > 0`): uma inclusão é
   `future_lorentz_mem_generated`; a outra é `gerado_e_ortocrono`. Toda imagem da cunha direita por
   uma transformação de Lorentz (de qualquer das quatro componentes) e uma translação é cunha da
   família, com as três pernas e Bisognano–Wichmann.
2. O boost das cunhas é o fluxo de `K1`; o boost de spin `cosh(χ/2)·𝟙 + 2·senh(χ/2)·Kx`, com
   `Kx = σx/2`, é o fluxo de `Kx`; e a congruência do bloco hermitiano pelo boost de spin é o boost das
   cunhas.
3. A rigidez com boosts finitos: uma forma bilinear invariante pelos boosts finitos dos três eixos
   (em particular, pelo grupo das cunhas) é múltipla de `η`; as matrizes do grupo das cunhas são as
   isometrias ortócronas da forma forçada.

Fora deste módulo: o espaço-tempo curvo (ver `ACinematicaDoAtlasCurvo`).
-/
set_option autoImplicit false
set_option maxHeartbeats 2400000

namespace TGLExt.AAssinaturaEOGrupoDasCunhas

open Matrix TGLExt TGLExt.BoostEDissipador SpinorToSolder
open TGLExt.ImportedSQ F1Fecho.MaxwellGlobal F1Fecho.MaxwellLocalization F1Fecho.OrbitalSpatial
open F1Fecho.OrbitalScreen F1Fecho.SpacetimeLorentz TGLExt.CunhasCovariantes TGLExt.OImpulsoDaCunha
open ChatgptAudit.WignerOrbit016 ChatgptAudit.WignerRapidityMeasure016

noncomputable section

/-! ## 1. O grupo das cunhas é o grupo ortócrono -/

/-- O vetor do tempo. -/
def e0 : Fin 4 → ℝ := Pi.single 0 1

theorem e0_apply_zero : e0 0 = 1 := by simp [e0]

theorem mulVec_e0 (A : Matrix (Fin 4) (Fin 4) ℝ) (i : Fin 4) : (A *ᵥ e0) i = A i 0 := by
  simp [e0, Matrix.mulVec, dotProduct, Pi.single_apply]

/-- A coordenada temporal da imagem do vetor do tempo é a entrada `(0,0)`. -/
theorem tempo_do_tempo (L : LorentzGrp) : lorentzLinear L timeBasis 0 = L.val 0 0 := by
  change (L.val *ᵥ timeBasis) 0 = L.val 0 0
  simp [timeBasis, Matrix.mulVec, dotProduct, Fin.sum_univ_four]

/-- O produto de duas matrizes de Lorentz ortócronas é ortócrono (Cauchy–Schwarz na coluna e na
    linha do tempo). -/
theorem ortocrono_mul (A B : LorentzGrp) (hA : 0 < A.val 0 0) (hB : 0 < B.val 0 0) :
    0 < (A * B).val 0 0 := by
  have hBL : (B.val)ᵀ * eta4 * B.val = eta4 := B.2
  have hcolB : B.val 0 0 ^ 2 - B.val 1 0 ^ 2 - B.val 2 0 ^ 2 - B.val 3 0 ^ 2 = 1 := by
    have h := congrFun (congrFun hBL 0) 0
    simp [eta4, Matrix.mul_apply, Fin.sum_univ_four, Matrix.diagonal_apply, Matrix.transpose_apply] at h
    linear_combination h
  have hrowA : A.val 0 0 ^ 2 - A.val 0 1 ^ 2 - A.val 0 2 ^ 2 - A.val 0 3 ^ 2 = 1 := by
    have h := congrFun (congrFun (isLorentz_other_side A.2) 0) 0
    simp [eta4, Matrix.mul_apply, Fin.sum_univ_four, Matrix.diagonal_apply, Matrix.transpose_apply] at h
    linear_combination h
  have hprod : (A * B).val 0 0 = A.val 0 0 * B.val 0 0 +
      (A.val 0 1 * B.val 1 0 + A.val 0 2 * B.val 2 0 + A.val 0 3 * B.val 3 0) := by
    rw [lorentzGrp_mul_val, Matrix.mul_apply, Fin.sum_univ_four]
    ring
  have hCS : (A.val 0 1 * B.val 1 0 + A.val 0 2 * B.val 2 0 + A.val 0 3 * B.val 3 0) ^ 2 ≤
      (A.val 0 1 ^ 2 + A.val 0 2 ^ 2 + A.val 0 3 ^ 2) * (B.val 1 0 ^ 2 + B.val 2 0 ^ 2 + B.val 3 0 ^ 2) := by
    nlinarith [sq_nonneg (A.val 0 1 * B.val 2 0 - A.val 0 2 * B.val 1 0),
      sq_nonneg (A.val 0 1 * B.val 3 0 - A.val 0 3 * B.val 1 0),
      sq_nonneg (A.val 0 2 * B.val 3 0 - A.val 0 3 * B.val 2 0)]
  have hxy : 0 < A.val 0 0 * B.val 0 0 := mul_pos hA hB
  have hS2 : (A.val 0 1 * B.val 1 0 + A.val 0 2 * B.val 2 0 + A.val 0 3 * B.val 3 0) ^ 2 <
      (A.val 0 0 * B.val 0 0) ^ 2 := by
    nlinarith [sq_nonneg (A.val 0 1), sq_nonneg (A.val 0 2), sq_nonneg (A.val 0 3),
      sq_nonneg (B.val 1 0), sq_nonneg (B.val 2 0), sq_nonneg (B.val 3 0)]
  have hab := (abs_lt_of_sq_lt_sq' hS2 hxy.le).1
  rw [hprod]
  linarith

/-- O subgrupo ortócrono: as matrizes de Lorentz com `Λ₀₀ > 0`. -/
def ortocrono : Subgroup LorentzGrp where
  carrier := {L | 0 < L.val 0 0}
  one_mem' := by
    show (0 : ℝ) < (1 : LorentzGrp).val 0 0
    rw [lorentzGrp_one_val]
    simp
  mul_mem' := by
    intro A B hA hB
    exact ortocrono_mul A B hA hB
  inv_mem' := by
    intro A hA
    show 0 < (A⁻¹).val 0 0
    have h : (A⁻¹).val 0 0 = A.val 0 0 := by
      show lorentzInv A.val 0 0 = A.val 0 0
      simp [lorentzInv, eta4, Matrix.mul_apply, Matrix.diagonal_apply, Matrix.transpose_apply]
    rw [h]
    exact hA

theorem espacial_ortocrono (Q : Spatial ≃ₗᵢ[ℝ] Spatial) : 0 < (spatialLorentz Q).val 0 0 := by
  show 0 < spatialMatrix Q 0 0
  rw [← mulVec_e0 (spatialMatrix Q) 0, spatialMatrix_mulVec]
  show (0 : ℝ) < e0 0
  rw [e0_apply_zero]
  exact one_pos

theorem boost_ortocrono (χ : ℝ) : 0 < (theBoost χ).val 0 0 := by
  have h : (theBoost χ).val 0 0 = Real.cosh χ := by simp [theBoost, boostMat]
  rw [h]
  exact Real.cosh_pos χ

/-- [KERNEL] Todo elemento do grupo das cunhas é ortócrono. -/
theorem gerado_e_ortocrono : generatedLorentz ≤ ortocrono := by
  unfold generatedLorentz
  rw [Subgroup.closure_le]
  intro L hL
  rcases hL with ⟨q, rfl⟩ | ⟨χ, rfl⟩
  · exact espacial_ortocrono (Unitary.linearIsometryEquiv q)
  · exact boost_ortocrono χ

/-- [KERNEL] ★★★ O GRUPO DAS CUNHAS É O GRUPO DE LORENTZ ORTÓCRONO: uma matriz de Lorentz está no
    grupo gerado pelas transformações ortogonais do espaço e pelo boost do eixo da cunha se e só se
    `Λ₀₀ > 0`. Uma inclusão é `future_lorentz_mem_generated`; a outra, `gerado_e_ortocrono`. -/
theorem o_grupo_das_cunhas_e_o_ortocrono (L : LorentzGrp) :
    L ∈ generatedLorentz ↔ 0 < L.val 0 0 :=
  ⟨fun h => gerado_e_ortocrono h,
   fun h => future_lorentz_mem_generated L (by rw [tempo_do_tempo]; exact h)⟩

/-- A entrada `(0,0)` de uma matriz de Lorentz nunca é nula (`Λ₀₀² = 1 + Σ Λᵢ₀² ≥ 1`). -/
theorem entrada_temporal_nao_nula (L : LorentzGrp) : L.val 0 0 ≠ 0 := by
  have hBL : (L.val)ᵀ * eta4 * L.val = eta4 := L.2
  have hcol : L.val 0 0 ^ 2 - L.val 1 0 ^ 2 - L.val 2 0 ^ 2 - L.val 3 0 ^ 2 = 1 := by
    have h := congrFun (congrFun hBL 0) 0
    simp [eta4, Matrix.mul_apply, Fin.sum_univ_four, Matrix.diagonal_apply, Matrix.transpose_apply] at h
    linear_combination h
  intro h0
  rw [h0] at hcol
  nlinarith [sq_nonneg (L.val 1 0), sq_nonneg (L.val 2 0), sq_nonneg (L.val 3 0)]

/-- A reversão do tempo `diag(−1, 1, 1, 1)`. -/
def reversaoMat : Matrix (Fin 4) (Fin 4) ℝ := Matrix.diagonal ![-1, 1, 1, 1]

theorem reversao_isLorentz : IsLorentz reversaoMat := by
  unfold IsLorentz reversaoMat eta4
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Matrix.diagonal_apply]

/-- A reversão do tempo como elemento do grupo de Lorentz (fora do ortócrono). -/
def reversao : LorentzGrp := ⟨reversaoMat, reversao_isLorentz⟩

theorem action_mul_apply (A B : LorentzGrp) (x : Spacetime) :
    action (A * B) x = action A (action B x) := by
  have h : (fun i => action (A * B) x i) = (fun i => action A (action B x) i) := by
    rw [action_apply, action_apply, action_apply, lorentzGrp_mul_val, ← Matrix.mulVec_mulVec]
  exact PiLp.ext (fun i => congrFun h i)

theorem reversao_coord (x : Spacetime) (i : Fin 4) :
    action reversao x i = ![-1, 1, 1, 1] i * x i := by
  calc action reversao x i = (reversao.val *ᵥ fun j => x j) i := congrFun (action_apply reversao x) i
    _ = ![-1, 1, 1, 1] i * x i := by
      simp [reversao, reversaoMat, Matrix.mulVec_diagonal]

theorem reversao_involucao (x : Spacetime) : action reversao (action reversao x) = x := by
  refine PiLp.ext (fun i => ?_)
  rw [reversao_coord, reversao_coord, ← mul_assoc]
  have h : ![(-1 : ℝ), 1, 1, 1] i * ![(-1 : ℝ), 1, 1, 1] i = 1 := by
    fin_cases i <;> norm_num
  rw [h, one_mul]

theorem reversao_na_cunha (x : Spacetime) (hx : x ∈ physicalRightWedge) :
    action reversao x ∈ physicalRightWedge := by
  have hx' : |x 0| < x 1 := hx
  show |action reversao x 0| < action reversao x 1
  rw [reversao_coord, reversao_coord]
  simpa using hx'

/-- A reversão do tempo fixa a cunha direita. -/
theorem reversao_fixa_a_cunha : action reversao '' physicalRightWedge = physicalRightWedge := by
  apply Set.Subset.antisymm
  · rintro _ ⟨x, hx, rfl⟩
    exact reversao_na_cunha x hx
  · intro y hy
    exact ⟨action reversao y, reversao_na_cunha y hy, reversao_involucao y⟩

/-- [KERNEL] ★★★ TODA CUNHA DE LORENTZ É DA FAMÍLIA: a imagem da cunha direita por QUALQUER
    transformação de Lorentz (das quatro componentes) seguida de uma translação é uma cunha da família
    `PoincareEl` da rede. Se `Λ₀₀ < 0`, a cunha é a mesma que a de `Λ·T`, que é ortócrona. -/
theorem toda_cunha_de_lorentz_esta_na_familia (L : LorentzGrp) (b : Spacetime) :
    ∃ g : PoincareEl, g.region physicalRightWedge =
      translateRegion b (action L '' physicalRightWedge) := by
  rcases lt_or_gt_of_ne (entrada_temporal_nao_nula L) with hneg | hpos
  · have hval : (L * reversao).val 0 0 = - L.val 0 0 := by
      rw [lorentzGrp_mul_val]
      simp [reversao, reversaoMat, Matrix.mul_diagonal]
    have hm : L * reversao ∈ generatedLorentz :=
      (o_grupo_das_cunhas_e_o_ortocrono _).2 (by rw [hval]; linarith)
    refine ⟨⟨⟨L * reversao, hm⟩, b⟩, ?_⟩
    show translateRegion b (action (L * reversao) '' physicalRightWedge) =
      translateRegion b (action L '' physicalRightWedge)
    have him : action (L * reversao) '' physicalRightWedge = action L '' physicalRightWedge := by
      have hcomp : (action (L * reversao) : Spacetime → Spacetime) =
          (action L : Spacetime → Spacetime) ∘ (action reversao : Spacetime → Spacetime) := by
        funext x
        exact action_mul_apply L reversao x
      rw [hcomp, Set.image_comp, reversao_fixa_a_cunha]
    rw [him]
  · exact ⟨⟨⟨L, (o_grupo_das_cunhas_e_o_ortocrono L).2 hpos⟩, b⟩, rfl⟩

/-- [KERNEL] ★★★ A FAMÍLIA DE LORENTZ DAS CUNHAS, NO ESPAÇO PLANO, PARA O CAMPO DE MAXWELL LIVRE:
    toda cunha obtida da cunha direita por uma transformação de Lorentz e uma translação tem o vácuo
    cíclico e separante, a condição KMS a `β = 1` e a forma de Bisognano–Wichmann. -/
theorem toda_cunha_de_lorentz_tem_as_tres_pernas_e_bw (L : LorentzGrp) (b : Spacetime) :
    ∃ g : PoincareEl, g.region physicalRightWedge =
        translateRegion b (action L '' physicalRightWedge) ∧
      (Dense ((Submodule.span ℂ
        ((fun A : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F => A F1Rede.BosonicFock.vacuum) ''
          (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) :
            Set (F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F))) :
          Submodule ℂ F1Rede.BosonicFock.F) : Set F1Rede.BosonicFock.F) ∧
      (∀ B : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F,
        B ∈ F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) →
          B F1Rede.BosonicFock.vacuum = 0 → B = 0) ∧
      KMSBody (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)))
        F1Rede.BosonicFock.vacuum (fluxoDaCunha g) 1) ∧
      ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
        (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge))).toStarSubalgebra
        F1Rede.BosonicFock.vacuum
        (((F1Rede.BosonicFock.gamma g.unitary).symm.trans F1Fecho.Antilinear.canonicalFockJ).trans
          (F1Rede.BosonicFock.gamma g.unitary))
        (fun t => F1Rede.BosonicFock.gamma ((impulso g (2 * Real.pi * (-t))).unitary)) := by
  obtain ⟨g, hg⟩ := toda_cunha_de_lorentz_esta_na_familia L b
  exact ⟨g, hg, OVacuoNaCunhaTransformada.as_tres_pernas_em_toda_cunha g,
    OFluxoModularEOImpulso.bisognano_wichmann_em_toda_cunha g⟩

/-! ## 2. O boost das cunhas é o fluxo de `K1` e a congruência do boost de spin -/

/-- [KERNEL] ★ O boost das cunhas é o fluxo do gerador `K1` (entrada a entrada):
    `d/dχ boostMat χ = K1 · boostMat χ`, com `boostMat 0 = 1`. -/
theorem o_boost_das_cunhas_e_o_fluxo_de_K1 (χ : ℝ) (i j : Fin 4) :
    HasDerivAt (fun s => boostMat s i j) ((K1 * boostMat χ) i j) χ := by
  fin_cases i <;> fin_cases j <;>
    simp [boostMat, K1, Matrix.mul_apply, Fin.sum_univ_four] <;>
    first
      | exact Real.hasDerivAt_cosh χ
      | exact Real.hasDerivAt_sinh χ
      | exact hasDerivAt_const χ _

theorem boostMat_zero : boostMat 0 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [boostMat]

/-- A matriz real simétrica `[[c, s], [s, c]]` vista no bloco complexo. -/
def simetrica (c s : ℝ) : M2 := !![(c : ℂ), (s : ℂ); (s : ℂ), (c : ℂ)]

theorem simetrica_conjTranspose (c s : ℝ) : (simetrica c s)ᴴ = simetrica c s := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [simetrica, Matrix.conjTranspose_apply]

/-- A congruência do bloco hermitiano por `[[c, s], [s, c]]` com `c² − s² = 1` é um boost no plano
    `(t, x)`, com `cosh = c² + s²` e `senh = 2cs`. -/
theorem congruencia_simetrica (c s t x y z : ℝ) (h1 : c ^ 2 - s ^ 2 = 1) :
    simetrica c s * herm4 t x y z * simetrica c s =
      herm4 ((c ^ 2 + s ^ 2) * t + 2 * c * s * x) (2 * c * s * t + (c ^ 2 + s ^ 2) * x) y z := by
  have h1' : (c : ℂ) ^ 2 - (s : ℂ) ^ 2 = 1 := by exact_mod_cast h1
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [simetrica, herm4, Matrix.mul_apply, Fin.sum_univ_two]
  · linear_combination (z : ℂ) * h1'
  · linear_combination (-((y : ℂ) * Complex.I)) * h1'
  · linear_combination ((y : ℂ) * Complex.I) * h1'
  · linear_combination (-(z : ℂ)) * h1'

/-- O boost de spin do eixo da cunha: `cosh(χ/2)·𝟙 + 2·senh(χ/2)·Kx`. -/
def spinBoost (χ : ℝ) : M2 := (Real.cosh (χ / 2) : ℂ) • (1 : M2) + (2 * Real.sinh (χ / 2) : ℂ) • Kx

theorem spinBoost_eq (χ : ℝ) : spinBoost χ = simetrica (Real.cosh (χ / 2)) (Real.sinh (χ / 2)) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [spinBoost, simetrica, Kx, ChatgptAudit.Observable035.pauliXMatrix] <;>
    ring

theorem spinBoost_conjTranspose (χ : ℝ) : (spinBoost χ)ᴴ = spinBoost χ := by
  rw [spinBoost_eq]
  exact simetrica_conjTranspose _ _

theorem spinBoost_zero : spinBoost 0 = 1 := by
  rw [spinBoost_eq]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [simetrica]

theorem Kx_mul_Kx : Kx * Kx = (1 / 4 : ℂ) • (1 : M2) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Kx, ChatgptAudit.Observable035.pauliXMatrix, Matrix.mul_apply, Fin.sum_univ_two]

/-- [KERNEL] ★ O boost de spin é o fluxo do gerador `Kx` (entrada a entrada):
    `d/dχ A(χ) = Kx · A(χ)`, com `A(0) = 𝟙` (`spinBoost_zero`). -/
theorem o_boost_de_spin_e_o_fluxo_de_Kx (χ : ℝ) (i j : Fin 2) :
    HasDerivAt (fun s => spinBoost s i j) ((Kx * spinBoost χ) i j) χ := by
  have hc := ((hasDerivAt_id' (x := χ)).div_const (2 : ℝ)).cosh.ofReal_comp
  have hs := ((hasDerivAt_id' (x := χ)).div_const (2 : ℝ)).sinh.ofReal_comp
  have h := (hc.mul_const ((1 : M2) i j)).add ((hs.const_mul (2 : ℂ)).mul_const (Kx i j))
  have hm : Kx * spinBoost χ =
      ((Real.sinh (χ / 2) * (1 / 2) : ℝ) : ℂ) • (1 : M2) +
        (2 * ((Real.cosh (χ / 2) * (1 / 2) : ℝ) : ℂ)) • Kx := by
    rw [spinBoost, Matrix.mul_add, Matrix.mul_smul, Matrix.mul_smul, Matrix.mul_one, Kx_mul_Kx,
      smul_smul]
    ext a b
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    push_cast
    ring
  have hfun : (fun s => spinBoost s i j) =
      (fun y => ((Real.cosh (y / 2) : ℝ) : ℂ) * (1 : M2) i j) +
        fun y => 2 * ((Real.sinh (y / 2) : ℝ) : ℂ) * Kx i j := by
    funext s
    simp only [spinBoost, Pi.add_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
  have hder : (Kx * spinBoost χ) i j =
      ((Real.sinh (χ / 2) * (1 / 2) : ℝ) : ℂ) * (1 : M2) i j +
        2 * ((Real.cosh (χ / 2) * (1 / 2) : ℝ) : ℂ) * Kx i j := by
    rw [hm]
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
  rw [hfun, hder]
  exact h

/-- [KERNEL] ★★ A PONTE DO SPIN: o boost das cunhas é a congruência do bloco hermitiano pelo boost de
    spin, `A(χ)·embed v·A(χ)ᴴ = embed (boostMat χ · v)`, com `A(χ) = cosh(χ/2)·𝟙 + 2·senh(χ/2)·Kx`. -/
theorem a_ponte_do_spin (χ : ℝ) (v : Four) :
    spinBoost χ * embed v * (spinBoost χ)ᴴ = embed (boostMat χ *ᵥ v) := by
  have hc : Real.cosh (χ / 2) ^ 2 + Real.sinh (χ / 2) ^ 2 = Real.cosh χ := by
    have h := Real.cosh_two_mul (χ / 2)
    rw [show 2 * (χ / 2) = χ by ring] at h
    rw [h]
  have hs : 2 * Real.cosh (χ / 2) * Real.sinh (χ / 2) = Real.sinh χ := by
    have h := Real.sinh_two_mul (χ / 2)
    rw [show 2 * (χ / 2) = χ by ring] at h
    rw [h]
    ring
  have b0 : (boostMat χ *ᵥ v) 0 = Real.cosh χ * v 0 + Real.sinh χ * v 1 := by
    simp [boostMat, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
  have b1 : (boostMat χ *ᵥ v) 1 = Real.sinh χ * v 0 + Real.cosh χ * v 1 := by
    simp [boostMat, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
  have b2 : (boostMat χ *ᵥ v) 2 = v 2 := by
    simp [boostMat, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
  have b3 : (boostMat χ *ᵥ v) 3 = v 3 := by
    simp [boostMat, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
  rw [spinBoost_conjTranspose, spinBoost_eq]
  unfold embed
  rw [b0, b1, b2, b3, congruencia_simetrica _ _ _ _ _ _ (Real.cosh_sq_sub_sinh_sq (χ / 2)), hc, hs]

/-! ## 3. A rigidez com boosts finitos -/

/-- Os três eixos de boost. -/
def eixo : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ := ![K1, K2, K3]

/-- O boost finito ao longo do eixo `i`: `1 + senh χ·Kᵢ + (cosh χ − 1)·Kᵢ²`. -/
def boostAoLongo (i : Fin 3) (χ : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  1 + Real.sinh χ • eixo i + (Real.cosh χ - 1) • (eixo i * eixo i)

/-- O boost ao longo do primeiro eixo é o boost das cunhas. -/
theorem boostAoLongo_zero (χ : ℝ) : boostAoLongo 0 χ = boostMat χ := by
  ext a b
  fin_cases a <;> fin_cases b <;>
    simp [boostAoLongo, eixo, K1, boostMat]

theorem boostAoLongo_isLorentz (i : Fin 3) (χ : ℝ) : IsLorentz (boostAoLongo i χ) := by
  unfold IsLorentz
  fin_cases i <;> ext a b <;> fin_cases a <;> fin_cases b <;>
    simp [boostAoLongo, eixo, K1, K2, K3, eta4, Matrix.mul_apply, Fin.sum_univ_four,
      Matrix.one_apply, Matrix.transpose_apply, Matrix.diagonal_apply] <;>
    nlinarith [Real.cosh_sq_sub_sinh_sq χ]

theorem boostAoLongo_tempo (i : Fin 3) (χ : ℝ) : boostAoLongo i χ 0 0 = Real.cosh χ := by
  fin_cases i <;>
    simp [boostAoLongo, eixo, K1, K2, K3]

/-- O boost finito ao longo do eixo `i` como elemento do grupo de Lorentz. -/
def boostAoLongoGrp (i : Fin 3) (χ : ℝ) : LorentzGrp := ⟨boostAoLongo i χ, boostAoLongo_isLorentz i χ⟩

theorem eixo_simetrico (i : Fin 3) : (eixo i)ᵀ = eixo i := by
  fin_cases i <;> ext a b <;> fin_cases a <;> fin_cases b <;>
    simp [eixo, K1, K2, K3, Matrix.transpose_apply]

/-- [KERNEL] ★ DO FINITO AO INFINITESIMAL: se a forma `G` é invariante pelos boosts finitos
    `1 + senh χ·K + (cosh χ − 1)·K²` de um gerador simétrico `K`, para todo `χ`, então `K` preserva `G`
    infinitesimalmente. Sem derivada: a parte ímpar em `χ` em dois valores de `χ`. -/
theorem infinitesimal_de_finito (G K : Matrix (Fin 4) (Fin 4) ℝ) (hK : Kᵀ = K)
    (h : ∀ χ : ℝ, (1 + Real.sinh χ • K + (Real.cosh χ - 1) • (K * K))ᵀ * G *
      (1 + Real.sinh χ • K + (Real.cosh χ - 1) • (K * K)) = G) :
    InSOEta G K := by
  have expand : ∀ s d : ℝ, (1 + s • K + d • (K * K))ᵀ * G * (1 + s • K + d • (K * K)) =
      G + s • (K * G + G * K) + d • (K * K * G + G * (K * K)) + (s * s) • (K * G * K) +
        (s * d) • (K * G * (K * K) + K * K * G * K) + (d * d) • (K * K * G * (K * K)) := by
    intro s d
    simp only [Matrix.transpose_add, Matrix.transpose_smul, Matrix.transpose_one, Matrix.transpose_mul,
      hK, Matrix.add_mul, Matrix.mul_add, Matrix.smul_mul, Matrix.mul_smul, Matrix.one_mul,
      Matrix.mul_one, Matrix.mul_assoc]
    module
  have odd : ∀ s d : ℝ, (1 + s • K + d • (K * K))ᵀ * G * (1 + s • K + d • (K * K)) = G →
      (1 + (-s) • K + d • (K * K))ᵀ * G * (1 + (-s) • K + d • (K * K)) = G →
      (2 * s) • ((K * G + G * K) + d • (K * G * (K * K) + K * K * G * K)) = 0 := by
    intro s d h1 h2
    rw [expand] at h1 h2
    have key : (2 * s) • ((K * G + G * K) + d • (K * G * (K * K) + K * K * G * K)) =
        (G + s • (K * G + G * K) + d • (K * K * G + G * (K * K)) + (s * s) • (K * G * K) +
          (s * d) • (K * G * (K * K) + K * K * G * K) + (d * d) • (K * K * G * (K * K))) -
        (G + (-s) • (K * G + G * K) + d • (K * K * G + G * (K * K)) + ((-s) * (-s)) • (K * G * K) +
          ((-s) * d) • (K * G * (K * K) + K * K * G * K) + (d * d) • (K * K * G * (K * K))) := by
      module
    rw [key, h1, h2, sub_self]
  have hodd : ∀ χ : ℝ, (2 * Real.sinh χ) •
      ((K * G + G * K) + (Real.cosh χ - 1) • (K * G * (K * K) + K * K * G * K)) = 0 := by
    intro χ
    have h2 := h (-χ)
    rw [Real.sinh_neg, Real.cosh_neg] at h2
    exact odd _ _ (h χ) h2
  have hs1 : (2 * Real.sinh 1) ≠ 0 :=
    mul_ne_zero two_ne_zero (Real.sinh_pos_iff.mpr one_pos).ne'
  have hs2 : (2 * Real.sinh 2) ≠ 0 :=
    mul_ne_zero two_ne_zero (Real.sinh_pos_iff.mpr two_pos).ne'
  have p1 := (smul_eq_zero.mp (hodd 1)).resolve_left hs1
  have p2 := (smul_eq_zero.mp (hodd 2)).resolve_left hs2
  have hlt : Real.cosh 1 < Real.cosh 2 := by
    rw [Real.cosh_lt_cosh]
    norm_num
  have hd : (Real.cosh 1 - 1) - (Real.cosh 2 - 1) ≠ 0 := by
    have : (Real.cosh 1 - 1) - (Real.cosh 2 - 1) < 0 := by linarith
    exact this.ne
  have hQ : ((Real.cosh 1 - 1) - (Real.cosh 2 - 1)) • (K * G * (K * K) + K * K * G * K) = 0 := by
    have e : ((Real.cosh 1 - 1) - (Real.cosh 2 - 1)) • (K * G * (K * K) + K * K * G * K) =
        ((K * G + G * K) + (Real.cosh 1 - 1) • (K * G * (K * K) + K * K * G * K)) -
        ((K * G + G * K) + (Real.cosh 2 - 1) • (K * G * (K * K) + K * K * G * K)) := by
      module
    rw [e, p1, p2, sub_self]
  have hQ0 := (smul_eq_zero.mp hQ).resolve_left hd
  rw [hQ0, smul_zero, add_zero] at p1
  show Kᵀ * G + G * K = 0
  rw [hK]
  exact p1

/-- [KERNEL] ★★★ A RIGIDEZ COM BOOSTS FINITOS: uma forma bilinear real em quatro dimensões invariante
    pelos boosts finitos dos três eixos é múltipla de `η = diag(1, −1, −1, −1)`. Nenhuma métrica é
    suposta: a forma é qualquer. -/
theorem rigidez_com_boosts_finitos (G : ThreeBoostRigidity.Form)
    (h : ∀ (i : Fin 3) (χ : ℝ), (boostAoLongo i χ)ᵀ * G * boostAoLongo i χ = G) :
    G = G 0 0 • eta4 := by
  apply ThreeBoostRigidity.rigidity
  rw [ThreeBoostRigidity.common_iff]
  exact ⟨infinitesimal_de_finito G K1 (eixo_simetrico 0) (h 0),
    infinitesimal_de_finito G K2 (eixo_simetrico 1) (h 1),
    infinitesimal_de_finito G K3 (eixo_simetrico 2) (h 2)⟩

/-- [KERNEL] ★★★ O GRUPO DAS CUNHAS FORÇA A ASSINATURA: uma forma bilinear invariante por todo o grupo
    das cunhas é múltipla de `η`. -/
theorem o_grupo_das_cunhas_forca_a_assinatura (G : ThreeBoostRigidity.Form)
    (h : ∀ L ∈ generatedLorentz, (L.val)ᵀ * G * L.val = G) : G = G 0 0 • eta4 := by
  apply rigidez_com_boosts_finitos
  intro i χ
  have hmem : boostAoLongoGrp i χ ∈ generatedLorentz := by
    apply (o_grupo_das_cunhas_e_o_ortocrono (boostAoLongoGrp i χ)).2
    show 0 < boostAoLongo i χ 0 0
    rw [boostAoLongo_tempo]
    exact Real.cosh_pos χ
  exact h (boostAoLongoGrp i χ) hmem

/-- [KERNEL] ★★ O GRUPO DA FORMA FORÇADA: se `G` é preservada pelos três geradores de impulso do par
    (`ThreeBoostRigidity.Common G`) e `G₀₀ ≠ 0`, as isometrias de `G` são exatamente as matrizes de
    Lorentz. -/
theorem o_grupo_da_forma_forcada (G : ThreeBoostRigidity.Form) (hG : ThreeBoostRigidity.Common G)
    (h0 : G 0 0 ≠ 0) (A : Matrix (Fin 4) (Fin 4) ℝ) : IsLorentz A ↔ Aᵀ * G * A = G := by
  have hr := ThreeBoostRigidity.rigidity G hG
  constructor
  · intro hA
    have hA' : Aᵀ * eta4 * A = eta4 := hA
    rw [hr, Matrix.mul_smul, Matrix.smul_mul, hA']
  · intro hA
    rw [hr, Matrix.mul_smul, Matrix.smul_mul] at hA
    have h2 := congrArg (fun M : Matrix (Fin 4) (Fin 4) ℝ => (G 0 0)⁻¹ • M) hA
    simp only [smul_smul, inv_mul_cancel₀ h0, one_smul] at h2
    exact h2

/-- [KERNEL] ★★★ O GRUPO DAS CUNHAS É O GRUPO ORTÓCRONO DA FORMA FORÇADA: se `G` é preservada pelos
    três geradores de impulso do par (`ThreeBoostRigidity.Common G`) e `G₀₀ ≠ 0`, uma matriz está no
    grupo das cunhas se e só se preserva `G` e tem `A₀₀ > 0`. -/
theorem o_grupo_das_cunhas_e_o_da_forma_forcada (G : ThreeBoostRigidity.Form)
    (hG : ThreeBoostRigidity.Common G) (h0 : G 0 0 ≠ 0) (A : Matrix (Fin 4) (Fin 4) ℝ) :
    (∃ L ∈ generatedLorentz, L.val = A) ↔ (Aᵀ * G * A = G ∧ 0 < A 0 0) := by
  constructor
  · rintro ⟨L, hL, rfl⟩
    exact ⟨(o_grupo_da_forma_forcada G hG h0 L.val).1 L.2, (o_grupo_das_cunhas_e_o_ortocrono L).1 hL⟩
  · rintro ⟨hA, hpos⟩
    have hLor : IsLorentz A := (o_grupo_da_forma_forcada G hG h0 A).2 hA
    exact ⟨⟨A, hLor⟩, (o_grupo_das_cunhas_e_o_ortocrono _).2 hpos, rfl⟩

end

end TGLExt.AAssinaturaEOGrupoDasCunhas
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.e0_apply_zero
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.mulVec_e0
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.tempo_do_tempo
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.ortocrono_mul
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.espacial_ortocrono
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.boost_ortocrono
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.gerado_e_ortocrono
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.o_grupo_das_cunhas_e_o_ortocrono
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.entrada_temporal_nao_nula
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.reversao_isLorentz
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.action_mul_apply
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.reversao_coord
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.reversao_involucao
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.reversao_na_cunha
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.reversao_fixa_a_cunha
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.toda_cunha_de_lorentz_esta_na_familia
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.toda_cunha_de_lorentz_tem_as_tres_pernas_e_bw
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.o_boost_das_cunhas_e_o_fluxo_de_K1
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.boostMat_zero
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.simetrica_conjTranspose
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.congruencia_simetrica
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.spinBoost_eq
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.spinBoost_conjTranspose
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.spinBoost_zero
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.Kx_mul_Kx
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.o_boost_de_spin_e_o_fluxo_de_Kx
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.a_ponte_do_spin
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.boostAoLongo_zero
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.boostAoLongo_isLorentz
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.boostAoLongo_tempo
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.eixo_simetrico
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.infinitesimal_de_finito
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.rigidez_com_boosts_finitos
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.o_grupo_das_cunhas_forca_a_assinatura
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.o_grupo_da_forma_forcada
#print axioms TGLExt.AAssinaturaEOGrupoDasCunhas.o_grupo_das_cunhas_e_o_da_forma_forcada
