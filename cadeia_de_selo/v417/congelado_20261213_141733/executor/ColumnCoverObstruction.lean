import ColumnCoverMachine
import ClauseCoverWidth
import DominanceFallback

set_option autoImplicit false
namespace GoalPNP.ColumnCoverObstruction

open Turing TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open ClauseCoverWidth (units)
open ProjectedDigitBounds (sample tally lowerLit upperLit)
open ColumnCoverMachine (finalFor satDisplay driver)

/-- Opposite units on nonzero names defeat the first scan for every positive width. -/
theorem sample_units (r : ℕ) (pos : 0 < r) : sample (units r) = none := by
  have low (b : Bool) : tally (lowerLit b) (units r) = 0 := by
    have count : (units r).countP (fun c => !(c.any (lowerLit b))) = 0 := by
      apply List.countP_eq_zero.mpr
      intro c hc
      obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hc
      split <;> simp [lowerLit]
    simp [tally,count]
  have negUnit : [(1,false)] ∈ units r := by
    apply List.mem_ofFn.mpr
    exact ⟨⟨r,by omega⟩,by simp⟩
  have high (b : Bool) : 0 < tally (upperLit b) (units r) := by
    apply lt_min (by decide)
    apply List.countP_pos_iff.mpr
    exact ⟨_,negUnit,by simp [upperLit]⟩
  let k := min (tally (upperLit false) (units r)) (tally (upperLit true) (units r))
  have k_pos : 0 < k := lt_min (high false) (high true)
  have distinct : CappedPeakReturn.digit 0 ≠ CappedPeakReturn.digit k := by
    simp only [CappedPeakReturn.digit,le_refl,if_true,show ¬k ≤ 0 by omega,if_false]
    split <;> try decide
    split <;> decide
  simp only [sample,low,min_self,ProjectedDigitBounds.certify]
  exact if_neg distinct

theorem final_width (r : ℕ) : 2^r ≤ (finalFor (r+r) (units r)).card :=
  ClauseCoverWidth.attainable_width r _ (fun z =>
    ColumnCoverMachine.final_spec _ _ _ le_rfl z)

/-- Explicitly materializing all attained masks is superpolynomial on actual scan misses. -/
theorem exceeds_on_misses (q : Polynomial ℕ) :
    ∃ r, 0 < r ∧ sample (units r) = none ∧
      q.eval (codificaSoFormula (units r)).length < (finalFor (r+r) (units r)).card := by
  let twice : Polynomial ℕ := 2 * Polynomial.X
  obtain ⟨r,pos,exceeds⟩ := TableLengthGrowth.exceeds (q.comp twice)
  have exp : q.eval (2*((r+1)*(r+2)+6)) < 2^r := by
    simpa [twice, Polynomial.eval_comp] using exceeds
  have tape : (codificaSoFormula (units r)).length ≤ 2*((r+1)*(r+2)+6) :=
    (ClauseCoverWidth.tape_bound r).trans (by nlinarith)
  exact ⟨r,pos,sample_units r pos,(WordBudget.eval_mono q tape).trans_lt (exp.trans_le (final_width r))⟩

theorem family_bit (k : ℕ) (pos : 0 < k) :
    decideSAT (DominanceFallback.family k) = true := by
  classical
  apply decide_eq_true
  apply (TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru _).mpr
  refine ⟨fun j => decide (j = 0),?_⟩
  intro c hc
  simp only [DominanceFallback.family,List.mem_cons,List.not_mem_nil,or_false] at hc
  rcases hc with rfl | rfl | rfl
  · exact ⟨(0,true),List.mem_cons_self,rfl⟩
  · refine ⟨(1,false),List.mem_cons_of_mem _ (List.mem_map.mpr ?_),rfl⟩
    exact ⟨0,List.mem_range.mpr pos,rfl⟩
  · exact ⟨(0,true),List.mem_cons_self,rfl⟩

/-- One machine of capacity three writes true for every positive member of this family. -/
def family_outputs (k : ℕ) (pos : 0 < k) :
    TM2OutputsInTime (driver (@satDisplay 3)).machine (codificaSoFormula (DominanceFallback.family k))
      (some [true]) (ColumnCoverMachine.time.eval (codificaSoFormula (DominanceFallback.family k)).length) := by
  have cap : (DominanceFallback.family k).length ≤ 3 := by rfl
  have run := ColumnCoverMachine.outputs (@satDisplay 3) _ cap
  rwa [ColumnCoverMachine.verdict 3 _ cap,family_bit k pos] at run

end GoalPNP.ColumnCoverObstruction

#print axioms GoalPNP.ColumnCoverObstruction.exceeds_on_misses
#print axioms GoalPNP.ColumnCoverObstruction.family_outputs
