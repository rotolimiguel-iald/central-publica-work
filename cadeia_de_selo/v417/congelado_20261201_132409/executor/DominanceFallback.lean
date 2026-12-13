import DominanceReader
import CappedFactorWidth
import TableLengthGrowth
import TM2WordBudget

set_option autoImplicit false
namespace GoalPNP.DominanceFallback

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open CappedFactors
open CappedFactorWidth (column firstCells firstName)
open Codex.PairElimination (hit cut)
open ProjectedDigitBounds
variable {n : ℕ}

/-- The tails all use the names 1 through k. Polarity at zero is independent. -/
def rawRow (k : ℕ) (head tail : Bool) : List (ℕ × Bool) :=
  (0,head) :: (List.range k).map (fun i => (i+1,tail))

def family (k : ℕ) : FormulaCrua :=
  [rawRow k true true, rawRow k false false, rawRow k true false]

private theorem optimistic (k : ℕ) (pos : 0 < k) (b h t : Bool) :
    (rawRow k h t).any (lowerLit b) = true := by
  cases k with
  | zero => omega
  | succ k => simp [rawRow,List.range_succ_eq_map,List.any_map,lowerLit,Function.comp_def]

private theorem actual (k : ℕ) (pos : 0 < k) (b h t : Bool) :
    (rawRow k h t).any (upperLit b) = ((b == h) || t) := by
  cases k with
  | zero => omega
  | succ k =>
    cases t <;> simp [rawRow,List.range_succ_eq_map,List.any_map,upperLit,Function.comp_def]

theorem sample_miss (k : ℕ) (pos : 0 < k) : sample (family k) = none := by
  simp [sample,tally,family,optimistic k pos,actual k pos,certify,
    CappedPeakReturn.digit]

private def row (v : Fin n) (js : List (Fin n)) (h t : Bool) : Clausula n :=
  ⟨v,h⟩ :: column js t

private theorem row_hit (v : Fin n) (js : List (Fin n)) (fresh : v ∉ js) (b h t : Bool) :
    hit v b (row v js h t) = (h == b) := by
  have no : hit v b (column js t) = false := by
    apply List.any_eq_false.mpr
    intro l hl
    obtain ⟨j,member,rfl⟩ := List.mem_map.mp hl
    have different : j ≠ v := fun eq => fresh (eq ▸ member)
    simp [different]
  change ((_ && _) || hit v b (column js t)) = _
  simp [no]

private theorem row_keeps_tail (v : Fin n) (js : List (Fin n)) (fresh : v ∉ js)
    (nonempty : js ≠ []) (h t : Bool) : (cut v (row v js h t)).isEmpty = false := by
  cases js with
  | nil => contradiction
  | cons j js =>
    have ne : j ≠ v := fun eq => fresh (eq ▸ List.mem_cons_self)
    simp [cut,row,column,beq_eq_false_iff_ne.mpr ne]

private def rows (v : Fin n) (js : List (Fin n)) : CNF n :=
  [row v js true true, row v js false false, row v js true false]

private theorem typed_cells (v : Fin n) (js : List (Fin n)) (fresh : v ∉ js)
    (nonempty : js ≠ []) (nd : js.Nodup) :
    2 ^ js.length ≤ firstCells (UnitDominance.pivot v ((rows v js).map Factor.clause)) := by
  let fs := (rows v js).map Factor.clause
  have keys (h t : Bool) : (Factor.clause (row v js h t)).keys = v :: js := by
    simp [row,column,Factor.keys,List.map_map,Function.comp_def]
  have all : active v fs = fs := by simp [fs,rows,active,keys]
  have noVote : UnitDominance.choose v (rows v js) = none := by
    simp [UnitDominance.choose,UnitDominance.dominates,UnitDominance.risk,UnitDominance.forced,
      rows,row_hit v js fresh,row_keeps_tail v js fresh nonempty]
  have fallback : UnitDominance.pivot v fs = CappedFactors.pivot v fs := by
    unfold UnitDominance.pivot
    rw [all]
    have miss : UnitDominance.step? v fs = none := by
      simp [UnitDominance.step?,fs,UnitDominance.clauses_roundtrip,noVote]
    rw [miss]
    change CompactCappedPivot.pivot v fs = _
    unfold CompactCappedPivot.pivot
    rw [all]
    simp [fs,rows,CompactCappedPivot.compact,CompactCappedPivot.uniformArm,row_hit v js fresh]
  have member : Factor.clause (row v js true true) ∈ fs := List.mem_cons_self
  have bounds := CappedFactorWidth.incident_cells v fs member
    ((keys true true).symm ▸ List.mem_cons_self)
    ((keys true true).symm ▸ (List.nodup_cons.mpr ⟨fresh,nd⟩))
  change _ ≤ firstCells (UnitDominance.pivot v fs)
  rw [fallback]
  simpa only [keys,List.length_cons,Nat.add_sub_cancel] using bounds

theorem first_table (k : ℕ) (pos : 0 < k) :
    2 ^ k ≤ firstCells (UnitDominance.pivot (firstName (family k))
      ((paraCNF (family k)).map Factor.clause)) := by
  let p := family k
  let label := comoNome _ (nomesDaFita_pos p)
  let js := (List.range k).map (fun i => label (i+1))
  have small (i : ℕ) (hi : i ∈ List.range k) : i+1 < nomesDaFita p := by
    apply indice_na_fita p (C := rawRow k true true) (p := (i+1,true)) List.mem_cons_self
    exact List.mem_cons_of_mem _ (List.mem_map.mpr ⟨i,hi,rfl⟩)
  have nd : js.Nodup := List.Nodup.map_on (fun i hi j hj eq => by
    have eq' := congrArg Fin.val eq
    simpa [label,comoNome_val (nomesDaFita_pos p) (small i hi),
      comoNome_val (nomesDaFita_pos p) (small j hj)] using eq') List.nodup_range
  have fresh : firstName p ∉ js := by
    intro member
    obtain ⟨i,hi,eq⟩ := List.mem_map.mp member
    have eq' := congrArg Fin.val eq
    simp [label,firstName,comoNome_val (nomesDaFita_pos p) (small i hi)] at eq'
  have length : js.length = k := by simp [js]
  have nonempty : js ≠ [] := by intro empty; simp [empty] at length; omega
  have atZero : label 0 = firstName p := by apply Fin.ext; simp [label,comoNome,firstName]
  have typed : paraCNF p = rows (firstName p) js := by
    change ([(rawRow k true true).map (fun t => ⟨label t.1,t.2⟩),
      (rawRow k false false).map (fun t => ⟨label t.1,t.2⟩),
      (rawRow k true false).map (fun t => ⟨label t.1,t.2⟩)] : CNF (nomesDaFita p)) = _
    simp [rawRow,rows,row,column,js,List.map_map,Function.comp_def,atZero]
  change _ ≤ firstCells (UnitDominance.pivot (firstName p) ((paraCNF p).map Factor.clause))
  rw [typed,← length]
  exact typed_cells _ _ fresh nonempty nd

theorem tape_size (k : ℕ) :
    2 * (codificaSoFormula (family k)).length = 3*(k+1)*(k+2)+10 := by
  have indexList (h t : Bool) : (rawRow k h t).map Prod.fst = List.range (k+1) := by
    simp [rawRow,List.range_succ_eq_map,List.map_map,Function.comp_def]
  have rowSize (h t : Bool) : (rawRow k h t).length = k+1 := by simp [rawRow]
  have sumRange (m : ℕ) : 2*(List.range m).sum + m = m^2 := by
    induction m with
    | zero => rfl
    | succ m ih =>
      simp only [List.range_succ,List.sum_append,List.sum_singleton]
      nlinarith
  have size := o_comprimento_da_fita_da_formula (family k)
  simp [family,indexList,rowSize] at size
  change 2*((codificaFormula (family k) ++ [Simbolo.sep]) ++ []).length = _
  simp only [List.append_nil,List.length_append,List.length_singleton]
  rw [show (codificaFormula (family k)).length = _ from size]
  nlinarith [sumRange (k+1)]

/-- No polynomial bounds even the first table of the fallback on all scan misses. -/
theorem no_polynomial_on_misses :
    ¬ ∃ q : Polynomial ℕ, ∀ p : FormulaCrua, sample p = none →
      firstCells (UnitDominance.pivot (firstName p) ((paraCNF p).map Factor.clause)) ≤
        q.eval (codificaSoFormula p).length := by
  rintro ⟨q, bounded⟩
  let twice : Polynomial ℕ := 2 * Polynomial.X
  obtain ⟨k,pos,hk⟩ := TableLengthGrowth.exceeds (q.comp twice)
  have smaller : q.eval (2*((k+1)*(k+2)+6)) < 2^k := by
    simpa [twice,Polynomial.eval_comp] using hk
  have tape : (codificaSoFormula (family k)).length ≤ 2*((k+1)*(k+2)+6) := by
    nlinarith [tape_size k]
  have bigger := (first_table k pos).trans
    ((bounded _ (sample_miss k pos)).trans (WordBudget.eval_mono q tape))
  exact (Nat.not_lt_of_ge bigger) smaller

end GoalPNP.DominanceFallback

#print axioms GoalPNP.DominanceFallback.sample_miss
#print axioms GoalPNP.DominanceFallback.first_table
#print axioms GoalPNP.DominanceFallback.tape_size
#print axioms GoalPNP.DominanceFallback.no_polynomial_on_misses
