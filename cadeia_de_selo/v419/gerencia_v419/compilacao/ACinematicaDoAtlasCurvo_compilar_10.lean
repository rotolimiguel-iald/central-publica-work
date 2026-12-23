import TGLExt.Oficina418.AssinaturaDoPar
import TGLExt.F1Fecho394.LorentzFutureGenerationR6
import TGLExt.OVacuoNaCunhaTransformada
import TGLExt.OFluxoModularEOImpulso
import TGLExt.QuedaSemGeometria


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
#print axioms TGLExt.ACinematicaDoAtlasCurvo.mulVec_inv_cancel
#print axioms TGLExt.ACinematicaDoAtlasCurvo.inv_mulVec_cancel
#print axioms TGLExt.ACinematicaDoAtlasCurvo.transposta_inv_mul
#print axioms TGLExt.ACinematicaDoAtlasCurvo.transposta_mul_inv
#print axioms TGLExt.ACinematicaDoAtlasCurvo.preservada_na_moldura
#print axioms TGLExt.ACinematicaDoAtlasCurvo.rigidez_na_moldura
#print axioms TGLExt.ACinematicaDoAtlasCurvo.moldura_spec
#print axioms TGLExt.ACinematicaDoAtlasCurvo.a_assinatura_em_cada_ponto
#print axioms TGLExt.ACinematicaDoAtlasCurvo.molduras_da_mesma_metrica
#print axioms TGLExt.ACinematicaDoAtlasCurvo.reversao_inv_val
#print axioms TGLExt.ACinematicaDoAtlasCurvo.reversao_tangente
#print axioms TGLExt.ACinematicaDoAtlasCurvo.cunhas_independem_da_moldura
#print axioms TGLExt.ACinematicaDoAtlasCurvo.quad_eq_pairing
#print axioms TGLExt.ACinematicaDoAtlasCurvo.quad_lorentz
#print axioms TGLExt.ACinematicaDoAtlasCurvo.norma_espacial
#print axioms TGLExt.ACinematicaDoAtlasCurvo.boost_na_nula
#print axioms TGLExt.ACinematicaDoAtlasCurvo.espacial_da_nula
#print axioms TGLExt.ACinematicaDoAtlasCurvo.transitivo_nas_nulas_futuras
#print axioms TGLExt.ACinematicaDoAtlasCurvo.nula_tem_tempo_nao_nulo
#print axioms TGLExt.ACinematicaDoAtlasCurvo.transitivo_nas_nulas
#print axioms TGLExt.ACinematicaDoAtlasCurvo.det_lorentz_ne_zero
#print axioms TGLExt.ACinematicaDoAtlasCurvo.nao_nula_transportada
#print axioms TGLExt.ACinematicaDoAtlasCurvo.nula_transportada
#print axioms TGLExt.ACinematicaDoAtlasCurvo.cobre
#print axioms TGLExt.ACinematicaDoAtlasCurvo.a_cinematica_do_atlas_curvo
#print axioms TGLExt.ACinematicaDoAtlasCurvo.namedAtlasH3_da_covariancia_local
