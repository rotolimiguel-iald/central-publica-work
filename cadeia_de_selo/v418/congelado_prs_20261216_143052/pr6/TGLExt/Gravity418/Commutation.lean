-- Rodada «GravitonParidade» da oficina local do operador (16/12/2026), corpo como veio;
-- só os imports foram trocados pelos módulos verdadeiros do kernel e do PR 6.
import TGLExt.Gravity418.GravitonTower
import TGLExt.Gravity418.GravitonParity
import TGLExt.OGravitonEAParidade
import TGLExt.OSeparadorEAsDuasPresencas
import TGLExt.OTracoDosBlocosDisjuntos
import TGLExt.OGravitonDoKernelNoAtrator
import TGLExt.OSetorDeLigacaoEmH4
import TGLExt.TheGravitonIsTheConjugatedPhase
import Mathlib.Analysis.SpecialFunctions.Exponential
import TGLExt.ExpectationProjection
import TGLExt.ModularFlow

set_option autoImplicit false
set_option maxHeartbeats 3000000
noncomputable section
namespace Gravity418
open TGLExt ChatgptAudit TGL.GravitonShadow Matrix
open TGLExt.OGravitonEAImagemDaLeitura TGLExt.OParLigadoEOSuperoperadorDeLeitura
open TGLExt.AResolucaoDoPsibitEmH4 TGLExt.OSeparadorEAsDuasPresencas

theorem pr_identification (i j k l : Bool) :
    Ppar (i,j) (k,l) =
    pairRecord (if i then 1 else 0,if j then 1 else 0) (if k then 1 else 0,if l then 1 else 0) := by
  rw [record_entries]
  cases i <;> cases j <;> cases k <;> cases l <;> norm_num [Ppar]

theorem paired_modular_transport (ρ : M2) (t : ℝ) :
    transport (modPow ρ t) PsionCanto.bellVec = PsionCanto.bellVec := by
  apply conjugate_transport
  rw [modPow_conjTranspose,modPow_mul_neg]

theorem record_idem : pairRecord * pairRecord = pairRecord := by
  exact psionCorner.idem

theorem block_flow (P : SiteProfile) (t : ℝ) (X Y : Record) :
    flowLevel P t 1 (leituraDe X Y) =
      leituraDe (flowLevel P t 1 X) (flowLevel P t 1 Y) := by
  have sub : flowLevel P t 1 (1-X) = 1 - flowLevel P t 1 X := by
    conv_rhs => lhs; rw [← flowLevel_one (P := P) t 1]
    ext i j
    simp [flowLevel,mul_sub]
  unfold leituraDe
  rw [flowLevel_add,flowLevel_mul,flowLevel_mul,flowLevel_mul,flowLevel_mul,sub]

theorem quarter_turn (P : SiteProfile) (h : gap P ≠ 0) :
    let t := (Real.pi / 2) / gap P
    let R := flowLevel P t 1 pairRecord
    pairRecord * R ≠ R * pairRecord := by
  intro t R eq
  have pos : modularPhase t (gap P) = Complex.I := by
    unfold modularPhase t
    rw [div_mul_cancel₀ _ h]
    push_cast
    exact Complex.exp_pi_div_two_mul_I
  have neg : modularPhase t (-gap P) = -Complex.I := by
    unfold modularPhase
    rw [mul_neg,Complex.ofReal_neg,neg_mul,Complex.exp_neg]
    change (modularPhase t (gap P))⁻¹ = _
    rw [pos,Complex.inv_I]
  have e : (pairRecord * R) (0,0) (0,0) = (R * pairRecord) (0,0) (0,0) := by rw [eq]
  have mul00 (X Y : Record) : (X * Y) (0,0) (0,0) =
      X (0,0) (0,0)*Y (0,0) (0,0) + X (0,0) (0,1)*Y (0,1) (0,0) +
      (X (0,0) (1,0)*Y (1,0) (0,0) + X (0,0) (1,1)*Y (1,1) (0,0)) := by
    change (∑ ij : Fin 2 × Fin 2, X (0,0) ij * Y ij (0,0)) = _
    rw [Fintype.sum_prod_type,Fin.sum_univ_two,Fin.sum_univ_two,Fin.sum_univ_two]
  have up : R (0,0) (1,1) = Complex.I * 2⁻¹ := by
    unfold R
    rw [coherence,pos]
  have down : R (1,1) (0,0) = -Complex.I * 2⁻¹ := by
    unfold R flowLevel
    rw [record_entries,if_pos ⟨rfl,rfl⟩,← neg_sub,← show gap P =
      Real.log (towerW P 1 (0,0)) - Real.log (towerW P 1 (1,1)) from rfl,neg]
  rw [mul00,mul00,up,down] at e
  norm_num [record_entries] at e
  have bad : Complex.I = 0 := by linear_combination (norm := ring) -2 * e
  exact Complex.I_ne_zero bad

theorem reading_iff_balance (P : SiteProfile) :
    (∀ (t : ℝ) (X : Record), flowLevel P t 1 (leituraDe pairRecord X) =
      leituraDe pairRecord (flowLevel P t 1 X)) ↔ P.w 0 + P.w 1 = 1 := by
  rw [← gap_iff]
  constructor
  · intro comm
    by_contra h
    let t := (Real.pi / 2) / gap P
    have z := comm t pairRecord
    rw [a_leitura_fixa_o_par pairRecord record_idem] at z
    have e := a_leitura_comuta_com_o_par pairRecord record_idem (flowLevel P t 1 pairRecord)
    rw [← z] at e
    exact quarter_turn P h e
  · intro h t X
    rw [block_flow,fixed_if_balanced P h t]

theorem two_expectations (P : SiteProfile) :
    (∀ (t : ℝ) (X : TowerHilbert P →L[ℂ] TowerHilbert P),
      modularConjugation P t (towerExpectation P 1 X) =
        towerExpectation P 1 (modularConjugation P t X)) ∧
    ((∀ (t : ℝ) (X : Record), modularConjugation P t
        (towerPi P (N := 1) (leituraDe pairRecord X)) =
        towerPi P (N := 1) (leituraDe pairRecord (flowLevel P t 1 X))) ↔
      P.w 0 + P.w 1 = 1) := by
  refine ⟨fun t X => expectation_flow_commutes t 1 X,?_⟩
  rw [← reading_iff_balance]
  constructor
  · intro h t X
    apply level_faithful P
    rw [← modularConjugation_local]
    exact h t X
  · intro h t X
    rw [modularConjugation_local,h]

end Gravity418
end
#print axioms Gravity418.pr_identification
#print axioms Gravity418.paired_modular_transport
#print axioms Gravity418.record_idem
#print axioms Gravity418.block_flow
#print axioms Gravity418.quarter_turn
#print axioms Gravity418.reading_iff_balance
#print axioms Gravity418.two_expectations
