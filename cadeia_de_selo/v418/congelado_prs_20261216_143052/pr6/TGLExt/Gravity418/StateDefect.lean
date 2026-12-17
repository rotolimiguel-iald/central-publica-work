-- Rodada «GravitonParidade» da oficina local do operador (16/12/2026), corpo como veio;
-- só os imports foram trocados pelos módulos verdadeiros do kernel e do PR 6.
import TGLExt.Gravity418.Traversal
import TGLExt.Gravity418.TwoClocks
set_option autoImplicit false
set_option maxHeartbeats 4800000
noncomputable section
namespace Gravity418
open TGLExt ChatgptAudit Matrix Filter
open TGLExt.OGravitonEAImagemDaLeitura TGLExt.OSeparadorEAsDuasPresencas

theorem sum_four (f : SitePair → ℂ) :
    ∑ i, f i = f (0,0) + f (0,1) + (f (1,0) + f (1,1)) := by
  change (∑ i : Fin 2 × Fin 2, f i) = _
  rw [Fintype.sum_prod_type,Fin.sum_univ_two,Fin.sum_univ_two,Fin.sum_univ_two]

theorem product_four (A B : Record) (i j : SitePair) :
    (A*B) i j = A i (0,0)*B (0,0) j + A i (0,1)*B (0,1) j +
      (A i (1,0)*B (1,0) j + A i (1,1)*B (1,1) j) := by
  rw [Matrix.mul_apply,sum_four]

theorem state_four (P : SiteProfile) (A : Record) :
    tState P 1 A =
      ((towerW P 1 (0,0) : ℝ) : ℂ) * A (0,0) (0,0) +
      ((towerW P 1 (0,1) : ℝ) : ℂ) * A (0,1) (0,1) +
      (((towerW P 1 (1,0) : ℝ) : ℂ) * A (1,0) (1,0) +
       ((towerW P 1 (1,1) : ℝ) : ℂ) * A (1,1) (1,1)) := by
  rw [tState,sum_four]

theorem read_diagonal (X : Record) :
    let Y := leituraDe pairRecord X
    let a := (X (0,0) (0,0) + X (1,1) (1,1))/2
    Y (0,0) (0,0) = a ∧ Y (0,1) (0,1) = X (0,1) (0,1) ∧
    Y (1,0) (1,0) = X (1,0) (1,0) ∧ Y (1,1) (1,1) = a := by
  dsimp only
  unfold leituraDe
  refine ⟨?_,?_,?_,?_⟩
  all_goals
    rw [Matrix.add_apply,product_four,product_four]
    repeat rw [product_four]
    norm_num [Matrix.sub_apply,Matrix.one_apply,record_entries] <;> ring

-- The state defect is a signed, directly measurable linear functional.
theorem state_defect (P : SiteProfile) (X : Record) :
    tState P 1 (leituraDe pairRecord X) - tState P 1 X =
    ((P.w 0 + P.w 1 - 1 : ℝ) : ℂ) / 2 * (X (1,1) (1,1) - X (0,0) (0,0)) := by
  obtain ⟨a,b,c,d⟩ := read_diagonal X
  unfold tState
  rw [sum_four,sum_four,a,b,c,d]
  simp [towerW,siteW]
  ring

def read11 : Record := Matrix.of fun i j => if i = (1,1) ∧ j = (1,1) then 1 else 0

theorem one_test (P : SiteProfile) :
    tState P 1 (leituraDe pairRecord read11) - tState P 1 read11 =
    ((P.w 0 + P.w 1 - 1 : ℝ) : ℂ) / 2 := by
  rw [state_defect]
  simp [read11]

theorem preserves_iff_balance (P : SiteProfile) :
    (∀ X : Record, tState P 1 (leituraDe pairRecord X) = tState P 1 X) ↔
      P.w 0 + P.w 1 = 1 := by
  constructor
  · intro h
    have e := one_test P
    rw [h,sub_self] at e
    have z : ((P.w 0 + P.w 1 - 1 : ℝ) : ℂ) = 0 := by
      linear_combination (norm := ring) -2 * e
    exact sub_eq_zero.mp (Complex.ofReal_eq_zero.mp z)
  · intro h X
    apply sub_eq_zero.mp
    rw [state_defect,h]
    simp

theorem during_state (P : SiteProfile) (β : ℝ) (hb : 0 ≤ β) (n : ℕ) (X : Record) :
    tState P 1 ((passo pairRecord β)^[n] X) - tState P 1 X =
    (1-(((1-β)^n : ℝ) : ℂ)) * (((P.w 0 + P.w 1 - 1 : ℝ) : ℂ) / 2 *
      (X (1,1) (1,1) - X (0,0) (0,0))) := by
  have hH : pairRecordᴴ = pairRecord := psionCorner.selfadj
  rw [o_passo_iterado pairRecord record_idem hH β hb,← state_defect P X]
  simp only [state_four,Matrix.add_apply,Matrix.smul_apply,smul_eq_mul,Matrix.sub_apply]
  ring

theorem one_test_and_flow (P : SiteProfile) :
    (tState P 1 (leituraDe pairRecord read11) = tState P 1 read11 ↔
      ∀ t, modularConjugation P t (pairOperator P) = pairOperator P) ∧
    ((∀ X : Record, tState P 1 (leituraDe pairRecord X) = tState P 1 X) ↔
      ∀ (t : ℝ) (X : Record), flowLevel P t 1 (leituraDe pairRecord X) =
        leituraDe pairRecord (flowLevel P t 1 X)) ∧
    ((∃ y, Tendsto (fun t : ℝ => modularFlow P t (pairState P)) atTop (nhds y)) ↔
      P.w 0 + P.w 1 = 1) := by
  refine ⟨?_,(preserves_iff_balance P).trans (reading_iff_balance P).symm,infinite_time_iff P⟩
  rw [stationary_iff,← sub_eq_zero,one_test]
  simp [sub_eq_zero]
  norm_cast

end Gravity418
end
#print axioms Gravity418.sum_four
#print axioms Gravity418.product_four
#print axioms Gravity418.state_four
#print axioms Gravity418.read_diagonal
#print axioms Gravity418.state_defect
#print axioms Gravity418.one_test
#print axioms Gravity418.preserves_iff_balance
#print axioms Gravity418.during_state
#print axioms Gravity418.one_test_and_flow
