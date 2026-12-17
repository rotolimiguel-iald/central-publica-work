-- Rodada «GravitonParidade» da oficina local do operador (16/12/2026), corpo como veio;
-- só os imports foram trocados pelos módulos verdadeiros do kernel e do PR 6.
import TGLExt.Par
import TGLExt.TowerExpectation
import TGLExt.ModularFlowAlgebra

set_option autoImplicit false
set_option maxHeartbeats 2400000
noncomputable section
namespace Gravity418
open TGLExt ChatgptAudit TGL.GravitonShadow Matrix Filter

abbrev SitePair := chainIdx 1
abbrev Record := Matrix SitePair SitePair ℂ
def pairRecord : Record := canonicalGravitonShadow.PG
def pairOperator (P : SiteProfile) := towerPi P (N := 1) pairRecord

theorem record_entries (i j : SitePair) :
    pairRecord i j = if i.1 = i.2 ∧ j.1 = j.2 then (2⁻¹ : ℂ) else 0 := by
  change bellProjector i j = _
  rfl

theorem level_faithful (P : SiteProfile) {x y : Record}
    (eq : towerPi P (N := 1) x = towerPi P (N := 1) y) : x = y := by
  apply levelEmbedding_injective P 1
  have h := congrArg (fun a : TowerHilbert P →L[ℂ] TowerHilbert P => a (hOmega P)) eq
  change towerPi P (N := 1) x (hOmega P) = towerPi P (N := 1) y (hOmega P) at h
  rw [towerPi_omega,towerPi_omega] at h
  exact h

-- Belonging to the expectation range holds for every profile and every time.
theorem expectation_at_every_time (P : SiteProfile) (t : ℝ) :
    towerExpectation P 1 (modularConjugation P t (pairOperator P)) =
      modularConjugation P t (pairOperator P) := by
  rw [pairOperator,modularConjugation_local]
  exact expectation_fixes 1 _

theorem expectation_inhabited (P : SiteProfile) :
    towerExpectation P 1 (pairOperator P) = pairOperator P ∧ pairOperator P ≠ 0 := by
  refine ⟨expectation_fixes 1 pairRecord,?_⟩
  intro eq
  have q : levelEmbedding P 1 pairRecord = 0 := by
    change ((tof P 1 pairRecord : TowerPre P) : TowerHilbert P) = _
    rw [← towerPi_omega]
    change pairOperator P (hOmega P) = _
    rw [eq];rfl
  have bad := levelEmbedding_injective P 1 (q.trans (map_zero (levelEmbedding P 1)).symm)
  have e := congrArg (fun A : Record => A (0,0) (0,0)) bad
  change pairRecord (0,0) (0,0) = 0 at e
  rw [record_entries] at e
  norm_num at e

def gap (P : SiteProfile) :=
  Real.log (towerW P 1 (0,0)) - Real.log (towerW P 1 (1,1))

theorem gap_iff (P : SiteProfile) :
    gap P = 0 ↔ P.w 0 + P.w 1 = 1 := by
  have x := towerW_pos P 1 (0,0)
  have y := towerW_pos P 1 (1,1)
  rw [gap,sub_eq_zero,Real.log_injOn_pos.eq_iff x y]
  simp [towerW,siteW]
  constructor <;> intro h <;> nlinarith

theorem coherence (P : SiteProfile) (t : ℝ) :
    flowLevel P t 1 pairRecord (0,0) (1,1) =
      modularPhase t (gap P) * (2⁻¹ : ℂ) := by
  unfold flowLevel
  rw [record_entries, if_pos ⟨rfl,rfl⟩]
  rfl

theorem nonzero_gap_moves_pair (P : SiteProfile) (h : gap P ≠ 0) :
    modularConjugation P (Real.pi / gap P) (pairOperator P) ≠ pairOperator P := by
  intro e
  rw [pairOperator,modularConjugation_local] at e
  have h0 := level_faithful P e
  have a : flowLevel P (Real.pi / gap P) 1 pairRecord (0,0) (1,1) =
      pairRecord (0,0) (1,1) := by rw [h0]
  rw [coherence,record_entries,if_pos ⟨rfl,rfl⟩,modularPhase,div_mul_cancel₀ _ h,
      Complex.exp_pi_mul_I] at a
  norm_num at a

theorem fixed_if_balanced (P : SiteProfile) (h : gap P = 0) (t : ℝ) :
    flowLevel P t 1 pairRecord = pairRecord := by
  have same : ∀ (i : SitePair), i.1 = i.2 →
      Real.log (towerW P 1 i) = Real.log (towerW P 1 (1,1)) := by
    rintro ⟨i,j⟩ e
    change i = j at e
    subst j
    fin_cases i
    · exact sub_eq_zero.mp h
    · rfl
  ext i j
  change modularPhase t _ * pairRecord i j = pairRecord i j
  rw [record_entries]
  split
  · next eq =>
      rw [same i eq.1,same j eq.2]
      simp [modularPhase]
  · exact mul_zero _

theorem stationary_iff (P : SiteProfile) :
    (∀ t, modularConjugation P t (pairOperator P) = pairOperator P) ↔
      P.w 0 + P.w 1 = 1 := by
  rw [← gap_iff]
  constructor
  · intro h
    by_contra bad
    exact nonzero_gap_moves_pair P bad (h _)
  · intro h t
    rw [pairOperator,modularConjugation_local,fixed_if_balanced P h t]

end Gravity418
end
#print axioms Gravity418.record_entries
#print axioms Gravity418.level_faithful
#print axioms Gravity418.expectation_at_every_time
#print axioms Gravity418.expectation_inhabited
#print axioms Gravity418.gap_iff
#print axioms Gravity418.coherence
#print axioms Gravity418.nonzero_gap_moves_pair
#print axioms Gravity418.fixed_if_balanced
#print axioms Gravity418.stationary_iff
