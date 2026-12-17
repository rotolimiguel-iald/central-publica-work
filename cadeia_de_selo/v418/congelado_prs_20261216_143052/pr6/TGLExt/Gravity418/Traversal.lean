-- Rodada «GravitonParidade» da oficina local do operador (16/12/2026), corpo como veio;
-- só os imports foram trocados pelos módulos verdadeiros do kernel e do PR 6.
import TGLExt.Gravity418.Commutation
set_option autoImplicit false
set_option maxHeartbeats 2400000
noncomputable section
namespace Gravity418
open TGLExt ChatgptAudit Filter Matrix
open TGLExt.OGravitonEAImagemDaLeitura TGLExt.AResolucaoDoPsibitEmH4
open TGLExt.OSeparadorEAsDuasPresencas

-- Balance of the two sites does not require a tracial profile.
def complementary (r : ℝ) (lo : 0 < r) (hi : r < 1) : SiteProfile where
  w n := if n = 0 then r else 1-r
  pos := by intro n;split <;> linarith
  lt_one := by intro n;split <;> linarith

theorem complementary_balance (r : ℝ) (lo : 0 < r) (hi : r < 1) :
    (complementary r lo hi).w 0 + (complementary r lo hi).w 1 = 1 := by
  simp [complementary]

def otherPair : Record := Matrix.of fun i j =>
  if i.1 ≠ i.2 ∧ j.1 ≠ j.2 then (2⁻¹:ℂ) else 0

theorem genuine_flow (r : ℝ) (lo : 0 < r) (hi : r < 1) (mid : r ≠ 1/2) :
    let P := complementary r lo hi
    (∀ t, modularConjugation P t (pairOperator P) = pairOperator P) ∧
    (∀ (t : ℝ) (X : Record), flowLevel P t 1 (leituraDe pairRecord X) =
      leituraDe pairRecord (flowLevel P t 1 X)) ∧
    (∃ t, modularConjugation P t (towerPi P (N := 1) otherPair) ≠
      towerPi P (N := 1) otherPair) := by
  intro P
  have bal := complementary_balance r lo hi
  refine ⟨(stationary_iff P).mpr bal,(reading_iff_balance P).mpr bal,?_⟩
  let u : SitePair := (0,1)
  let v : SitePair := (1,0)
  let a := Real.log (towerW P 1 u) - Real.log (towerW P 1 v)
  have ha : a ≠ 0 := by
    intro e
    have same := Real.log_injOn_pos (show towerW P 1 u ∈ Set.Ioi 0 from towerW_pos P 1 u)
      (show towerW P 1 v ∈ Set.Ioi 0 from towerW_pos P 1 v) (sub_eq_zero.mp e)
    simp [u,v,P,complementary,towerW,siteW] at same
    exact mid (by nlinarith)
  refine ⟨Real.pi / a,?_⟩
  intro e
  rw [modularConjugation_local] at e
  have z := level_faithful P e
  have h : modularPhase (Real.pi/a) a * otherPair u v = otherPair u v :=
    congrArg (fun X : Record => X u v) z
  rw [modularPhase,div_mul_cancel₀ _ ha,Complex.exp_pi_mul_I] at h
  norm_num [u,v,otherPair] at h

-- The finite traversal commutes with modular transport at every iteration.
theorem during_traversal (P : SiteProfile) (bal : P.w 0 + P.w 1 = 1)
    (β : ℝ) (hb : 0 ≤ β) (t : ℝ) (n : ℕ) (X : Record) :
    flowLevel P t 1 ((passo pairRecord β)^[n] X) =
      (passo pairRecord β)^[n] (flowLevel P t 1 X) := by
  have hH : pairRecordᴴ = pairRecord := psionCorner.selfadj
  have sub (A B : Record) : flowLevel P t 1 (A-B) = flowLevel P t 1 A - flowLevel P t 1 B := by
    ext i j
    simp [flowLevel,mul_sub]
  rw [o_passo_iterado pairRecord record_idem hH β hb,
      o_passo_iterado pairRecord record_idem hH β hb,flowLevel_add,flowLevel_smul,
      sub,(reading_iff_balance P).mpr bal t X]

-- Increasing the accessible level and increasing modular time are distinct limits.
theorem expectation_limit_after_transport (P : SiteProfile) (t : ℝ)
    (X : TowerHilbert P →L[ℂ] TowerHilbert P) :
    Tendsto (fun N => modularConjugation P t (towerExpectation P N X) (hOmega P))
      atTop (nhds (modularConjugation P t X (hOmega P))) := by
  simp_rw [expectation_flow_commutes]
  exact expectation_omega_limit _

end Gravity418
end
#print axioms Gravity418.complementary_balance
#print axioms Gravity418.genuine_flow
#print axioms Gravity418.during_traversal
#print axioms Gravity418.expectation_limit_after_transport
