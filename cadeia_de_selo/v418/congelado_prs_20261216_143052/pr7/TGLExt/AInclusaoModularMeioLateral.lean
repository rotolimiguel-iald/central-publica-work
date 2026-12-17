import TGLExt.OFluxoModularEOImpulso
import TGLExt.F1Fecho394.PhysicalWedgeNullGeometryR3
import TGLExt.FlagNetV31

set_option autoImplicit false
set_option linter.unusedVariables false
set_option maxHeartbeats 1600000

/-!
# A inclusão modular meio-lateral da cunha (candidato v418, 15/12/2026)

`QuedaSemGeometria` registra que Bisognano–Wichmann «não é de graça (ou se assume, ou se deriva
da inclusão modular meio-lateral, que o kernel declara ABERTA)». Na rede de Maxwell livre o
kernel DERIVA Bisognano–Wichmann (`pair_tomita`); este módulo deriva, dele e da covariância, a
inclusão meio-lateral, que é o conteúdo geométrico do horizonte.

`cunhaNula l` é a cunha direita deslocada de `l` ao longo da direção nula `n₊ = (1,1,0,0)` do
seu horizonte futuro.

* `cunhaNula_iff`: `x ∈ cunhaNula l ↔ |x⁰ − l| < x¹ − l`.
* `cunhaNula_na_cunha`: para `l ≥ 0`, `cunhaNula l ⊆ W_R`; `a_subalgebra_esta_na_cunha`.
* `boost_da_cunhaNula`: para `s ≥ 0` e `l ≥ 0`, o boost `Λ(s)` leva `cunhaNula l` DENTRO dela.
* `o_fluxo_padrao_move_a_rede`: `x ∈ R(O) ↔ Γ(B0 s) x Γ(B0 s)⁻¹ ∈ R(Λ(s) O)`, toda região `O`.
* `★ a_inclusao_modular_meio_lateral`: para `l ≥ 0` e `s ≥ 0`, a conjugação por `Γ(B0 s)` leva a
  álgebra de `cunhaNula l` dentro dela mesma.
* `a_inclusao_no_parametro_de_tomita`: no parâmetro do fluxo de Tomita do kernel
  (`pair_tomita`: `t ↦ Γ(B0(−2πt))`), isso vale para todo `t ≤ 0`.
* `o_vacuo_e_ciclico_e_separante_na_subalgebra`: o vácuo é cíclico e separante para a álgebra de
  `cunhaNula l` (por `OVacuoNaCunhaTransformada`, PR 1).
* `a_temperatura_e_a_mesma_em_toda_cunha`: em toda cunha da família o vácuo é KMS a β = 1 para
  o fluxo `t ↦ Γ(U(impulso g (2πt)))`, o impulso geométrico dessa cunha.

O que NÃO está aqui. O sentido «inclusão meio-lateral ⇒ Bisognano–Wichmann» (Borchers, Wiesbrock)
não é provado: aqui a inclusão é CONSEQUÊNCIA do Bisognano–Wichmann que o kernel já deriva para
este campo. Não há translações construídas a partir da inclusão, nem espaço-tempo curvo, nem
forma de área (H3). O `β = 1` do KMS é temperatura inversa no parâmetro `2πt`; `β_TGL` não
aparece. Nada aqui toca `AFronteira`. O gate não se move; sem sorry, sem axiom.
-/

namespace TGLExt.AInclusaoModularMeioLateral

open TGLExt.ImportedSQ F1Fecho.MaxwellGlobal F1Fecho.MaxwellLocalization F1Fecho.OrbitalSpatial
open F1Fecho.OrbitalScreen F1Fecho.SpacetimeLorentz TGLExt.CunhasCovariantes
open TGLExt.OImpulsoDaCunha TGLExt.OFluxoModularEOImpulso TGLExt.OVacuoNaCunhaTransformada

noncomputable section

/-- A cunha direita deslocada de `l` ao longo da direção nula `n₊ = (1,1,0,0)`. -/
def cunhaNula (l : ℝ) : Set Spacetime :=
  translateRegion (nullShift nullPlus l) physicalRightWedge

theorem cunhaNula_iff (l : ℝ) (x : Spacetime) : x ∈ cunhaNula l ↔ |x 0 - l| < x 1 - l := by
  constructor
  · intro hx
    simpa [cunhaNula, translateRegion, physicalRightWedge, nullShift, nullPlus] using hx
  · intro hx
    simpa [cunhaNula, translateRegion, physicalRightWedge, nullShift, nullPlus] using hx

/-- Para `l ≥ 0` a cunha deslocada está dentro da cunha. -/
theorem cunhaNula_na_cunha (l : ℝ) (hl : 0 ≤ l) : cunhaNula l ⊆ physicalRightWedge :=
  nullPlus_wedge l hl

/-- Para `s ≥ 0` e `l ≥ 0` o boost leva a cunha deslocada dentro dela mesma. -/
theorem boost_da_cunhaNula (s l : ℝ) (hs : 0 ≤ s) (hl : 0 ≤ l) :
    boostRegion s (cunhaNula l) ⊆ cunhaNula l := by
  rintro _ ⟨y, hy, rfl⟩
  rw [cunhaNula_iff] at hy ⊢
  have h0 : action (theBoost s) y 0 = Real.cosh s * y 0 + Real.sinh s * y 1 :=
    TGLExt.ContratoQGv31.wedgeBoostMap_apply0 s (fun j => y j)
  have h1 : action (theBoost s) y 1 = Real.sinh s * y 0 + Real.cosh s * y 1 :=
    TGLExt.ContratoQGv31.wedgeBoostMap_apply1 s (fun j => y j)
  rw [h0, h1]
  obtain ⟨a1, a2⟩ := abs_lt.mp hy
  have e1 := Real.cosh_sub_sinh s
  have e2 := Real.cosh_add_sinh s
  have hexp : 1 ≤ Real.exp s := Real.one_le_exp hs
  have p1 : 0 < (Real.cosh s - Real.sinh s) * (y 1 - y 0) := by
    rw [e1]
    exact mul_pos (Real.exp_pos _) (by linarith)
  have p2 : 2 * l < (Real.cosh s + Real.sinh s) * (y 1 + y 0) := by
    rw [e2]
    have h : y 1 + y 0 ≤ Real.exp s * (y 1 + y 0) := le_mul_of_one_le_left (by linarith) hexp
    linarith
  rw [abs_lt]
  constructor <;> nlinarith

/-- a covariância do subespaço localizado sob o boost do plano (0,1), com `B0`. -/
theorem boost_covariante (s : ℝ) (O : Set Spacetime) (f : H1) :
    f ∈ compactLocalized O ↔ B0 s f ∈ compactLocalized (boostRegion s O) := by
  have h := compactLocalized_lorentz_iff (generatedBoost s) O f
  rw [helicityUnitary_boost] at h
  exact h

/-- O fluxo da cunha padrão move a rede inteira pelo boost. -/
theorem o_fluxo_padrao_move_a_rede (s : ℝ) (O : Set Spacetime)
    (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    x ∈ F1Fecho.FieldWeyl.R (compactLocalized O) ↔
      (F1Rede.BosonicFock.gamma (B0 s)).conjStarAlgEquiv x ∈
        F1Fecho.FieldWeyl.R (compactLocalized (boostRegion s O)) :=
  F1Fecho.FieldWeyl.R_covariance (B0 s) _ _ (boost_covariante s O) x

/-- A subálgebra da cunha deslocada está na álgebra da cunha. -/
theorem a_subalgebra_esta_na_cunha (l : ℝ) (hl : 0 ≤ l)
    (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F)
    (hx : x ∈ F1Fecho.FieldWeyl.R (compactLocalized (cunhaNula l))) :
    x ∈ F1Fecho.FieldWeyl.R (compactLocalized physicalRightWedge) :=
  F1Fecho.FieldWeyl.R_mono _ _ (compactLocalized_mono (cunhaNula_na_cunha l hl)) hx

/-- ★ A INCLUSÃO MODULAR MEIO-LATERAL: para `l ≥ 0` e `s ≥ 0`, a conjugação por `Γ(B0 s)` (o fluxo
    da cunha direita) leva a álgebra da cunha deslocada `cunhaNula l` dentro dela mesma. -/
theorem a_inclusao_modular_meio_lateral (l : ℝ) (hl : 0 ≤ l) (s : ℝ) (hs : 0 ≤ s)
    (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F)
    (hx : x ∈ F1Fecho.FieldWeyl.R (compactLocalized (cunhaNula l))) :
    (F1Rede.BosonicFock.gamma (B0 s)).conjStarAlgEquiv x ∈
      F1Fecho.FieldWeyl.R (compactLocalized (cunhaNula l)) :=
  F1Fecho.FieldWeyl.R_mono _ _ (compactLocalized_mono (boost_da_cunhaNula s l hs hl))
    ((o_fluxo_padrao_move_a_rede s (cunhaNula l) x).mp hx)

/-- No parâmetro do fluxo de Tomita do kernel (`pair_tomita`: `t ↦ Γ(B0(−(2πt)))`), a inclusão
    vale para todo `t ≤ 0`. -/
theorem a_inclusao_no_parametro_de_tomita (l : ℝ) (hl : 0 ≤ l) (t : ℝ) (ht : t ≤ 0)
    (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F)
    (hx : x ∈ F1Fecho.FieldWeyl.R (compactLocalized (cunhaNula l))) :
    (F1Rede.BosonicFock.gamma (B0 (-(2 * Real.pi * t)))).conjStarAlgEquiv x ∈
      F1Fecho.FieldWeyl.R (compactLocalized (cunhaNula l)) := by
  have hs : 0 ≤ -(2 * Real.pi * t) := by
    have hpi := Real.pi_pos
    nlinarith
  exact a_inclusao_modular_meio_lateral l hl _ hs x hx

/-- a região de uma translação pura é a região transladada. -/
theorem regiao_da_translacao (a : Spacetime) (O : Set Spacetime) :
    (PoincareEl.mk 1 a).region O = translateRegion a O := by
  ext x
  show x - a ∈ action (1 : TGLExt.LorentzGrp) '' O ↔ x - a ∈ O
  constructor
  · rintro ⟨y, hy, h⟩
    rw [action_one'] at h
    rwa [← h]
  · intro h
    exact ⟨x - a, h, action_one' _⟩

/-- O vácuo é cíclico e separante para a álgebra da cunha deslocada. -/
theorem o_vacuo_e_ciclico_e_separante_na_subalgebra (l : ℝ) :
    Dense ((Submodule.span ℂ
      ((fun A : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F => A F1Rede.BosonicFock.vacuum) ''
        (F1Fecho.FieldWeyl.R (compactLocalized (cunhaNula l)) :
          Set (F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F))) :
        Submodule ℂ F1Rede.BosonicFock.F) : Set F1Rede.BosonicFock.F) ∧
    (∀ B : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F,
      B ∈ F1Fecho.FieldWeyl.R (compactLocalized (cunhaNula l)) →
        B F1Rede.BosonicFock.vacuum = 0 → B = 0) := by
  have h1 := vacuo_ciclico_na_cunha_transformada ⟨1, nullShift nullPlus l⟩
  have h2 := vacuo_separante_na_cunha_transformada ⟨1, nullShift nullPlus l⟩
  rw [regiao_da_translacao] at h1 h2
  exact ⟨h1, h2⟩

/-- Em toda cunha da família, o vácuo é KMS a β = 1 para o impulso geométrico dessa cunha. -/
theorem a_temperatura_e_a_mesma_em_toda_cunha (g : PoincareEl) :
    KMSBody (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)))
      F1Rede.BosonicFock.vacuum
      (fun t => F1Rede.BosonicFock.gamma ((impulso g (2 * Real.pi * t)).unitary)) 1 := by
  have hf : fluxoDaCunha g =
      (fun t => F1Rede.BosonicFock.gamma ((impulso g (2 * Real.pi * t)).unitary)) :=
    funext (fun t => fluxo_e_impulso g t)
  exact hf ▸ kms_da_cunha_transformada g

end

end TGLExt.AInclusaoModularMeioLateral
