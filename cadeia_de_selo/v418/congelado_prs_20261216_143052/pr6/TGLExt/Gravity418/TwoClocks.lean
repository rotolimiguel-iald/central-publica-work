-- Rodada «GravitonParidade» da oficina local do operador (16/12/2026), corpo como veio;
-- só os imports foram trocados pelos módulos verdadeiros do kernel e do PR 6.
import TGLExt.Gravity418.GravitonTower
import TGLExt.OGravitonEAParidade
import TGLExt.OSeparadorEAsDuasPresencas
import TGLExt.OTracoDosBlocosDisjuntos
import TGLExt.OGravitonDoKernelNoAtrator
import TGLExt.OSetorDeLigacaoEmH4
import TGLExt.TheGravitonIsTheConjugatedPhase
import Mathlib.Analysis.SpecialFunctions.Exponential
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Gravity418
open TGLExt ChatgptAudit Filter Topology Matrix
open TGLExt.OGravitonEAImagemDaLeitura TGLExt.AResolucaoDoPsibitEmH4
open TGLExt.OSeparadorEAsDuasPresencas

-- Norm convergence in the completed tower cannot damp a nonfixed orbit.
theorem orbit_limit_fixed {P : SiteProfile} {x y : TowerHilbert P}
    (h : Tendsto (fun t : ℝ => modularFlow P t x) atTop (𝓝 y)) (s : ℝ) :
    modularFlow P s x = x := by
  have add : Tendsto (fun t : ℝ => t+s) atTop atTop := by
    refine tendsto_atTop.2 (fun a => ?_)
    filter_upwards [eventually_ge_atTop (a-s)] with t ht
    linarith
  have d : Tendsto (fun t : ℝ => dist (modularFlow P (t+s) x) (modularFlow P t x))
      atTop (𝓝 (dist y y)) := (h.comp add).dist h
  have e : (fun t : ℝ => dist (modularFlow P (t+s) x) (modularFlow P t x)) =
      fun _ : ℝ => dist (modularFlow P s x) x := by
    funext t
    rw [← modularFlow_group]
    exact (modularFlowIsometry P t).isometry.dist_eq _ _
  rw [e,dist_self] at d
  exact dist_eq_zero.mp (tendsto_nhds_unique tendsto_const_nhds d)

def pairState (P : SiteProfile) := pairOperator P (hOmega P)

theorem pair_covariance (P : SiteProfile) (t : ℝ) :
    modularFlow P t (pairState P) = levelEmbedding P 1 (flowLevel P t 1 pairRecord) := by
  rw [pairState,pairOperator,modularFlow_intertwines,modularFlow_fixes_omega,towerPi_omega]
  rfl

theorem infinite_time_iff (P : SiteProfile) :
    (∃ y, Tendsto (fun t : ℝ => modularFlow P t (pairState P)) atTop (𝓝 y)) ↔
      P.w 0 + P.w 1 = 1 := by
  have init : pairState P = levelEmbedding P 1 pairRecord := by
    rw [pairState,pairOperator,towerPi_omega]
    rfl
  constructor
  · rintro ⟨y,h⟩
    apply (stationary_iff P).mp
    intro t
    have e := orbit_limit_fixed h t
    rw [pair_covariance,init] at e
    rw [pairOperator,modularConjugation_local,levelEmbedding_injective P 1 e]
  · intro bal
    refine ⟨pairState P,?_⟩
    have e : (fun t : ℝ => modularFlow P t (pairState P)) = fun _ : ℝ => pairState P := by
      funext t
      rw [pair_covariance,fixed_if_balanced P ((gap_iff P).mpr bal),init]
    rw [e]
    exact tendsto_const_nhds

abbrev BoolRecord := Matrix (Bool × Bool) (Bool × Bool) ℂ
def within (β ε : ℝ) (ρ : BoolRecord) (k : ℕ) :=
  ∀ p q, dist (((passo Ppar β)^[k] ρ) p q) (leituraDe Ppar ρ p q) < ε

theorem finite_observation {β ε : ℝ} (hb : 0 < β) (h1 : β < 1)
    (he : 0 < ε) (ρ : BoolRecord) (hρ : leituraDe Ppar ρ ≠ ρ) :
    ∃ d, IsLeast {k : ℕ | within β ε ρ k} d ∧
      (passo Ppar β)^[d] ρ ≠ leituraDe Ppar ρ ∧
      leituraDe Ppar ((passo Ppar β)^[d] ρ) = leituraDe Ppar ρ := by
  classical
  have th := as_duas_presencas_no_par β hb h1 ρ hρ
  have eventual : ∀ᶠ k in atTop, within β ε ρ k := by
    unfold within
    apply eventually_all.mpr
    intro p
    apply eventually_all.mpr
    intro q
    exact (Metric.tendsto_nhds.mp (th.2.1 p q)) ε he
  have ex : ∃ k, within β ε ρ k := eventual.exists
  have stays : ∀ k : ℕ, leituraDe Ppar ((passo Ppar β)^[k] ρ) = leituraDe Ppar ρ := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih =>
      rw [Function.iterate_succ_apply',a_leitura_governa_o_passo Ppar Ppar_idempotente
        Ppar_autoadjunto β hb.le,ih]
  exact ⟨Nat.find ex,⟨Nat.find_spec ex,fun k hk => Nat.find_min' ex hk⟩,
    th.1 _,stays _⟩

end Gravity418
end
#print axioms Gravity418.orbit_limit_fixed
#print axioms Gravity418.pair_covariance
#print axioms Gravity418.infinite_time_iff
#print axioms Gravity418.finite_observation
