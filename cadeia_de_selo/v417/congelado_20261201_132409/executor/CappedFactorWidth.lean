import CappedFactors
import RawEchoGuard
import Mathlib.Data.List.Dedup

set_option autoImplicit false
namespace GoalPNP.CappedFactorWidth

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open GoalPNP.CappedFactors

variable {n : ℕ}

def column (is : List (Fin n)) (b : Bool) : Clausula n := is.map (⟨·,b⟩)
def pair (is : List (Fin n)) : CNF n := [column is true, column is false]

private theorem keys_column (is : List (Fin n)) (b : Bool) :
    (Factor.clause (column is b)).keys = is := by
  simp [Factor.keys, column, List.map_map, Function.comp_def]

/-- Number of leaves in the first actual factor emitted by a pivot. -/
def firstCells : List (Factor n) → ℕ
  | Factor.table _ t :: _ => t.cells
  | _ => 0

/-- Any one incident factor bounds the width from below, even with additional factors. -/
theorem incident_width (v : Fin n) (fs : List (Factor n)) {f : Factor n}
    (hf : f ∈ fs) (hv : v ∈ f.keys) (nd : f.keys.Nodup) :
    f.keys.length - 1 ≤ (neighbors v (active v fs)).length := by
  have inside : f ∈ active v fs := List.mem_filter.mpr ⟨hf,decide_eq_true hv⟩
  have sub : f.keys.toFinset.erase v ⊆ (neighbors v (active v fs)).toFinset := by
    intro i hi
    obtain ⟨ne,member⟩ := Finset.mem_erase.mp hi
    apply List.mem_toFinset.mpr
    simp only [neighbors,List.mem_dedup,List.mem_filter,List.mem_flatMap,decide_eq_true_eq]
    exact ⟨⟨f,inside,List.mem_toFinset.mp member⟩,ne⟩
  have size := Finset.card_le_card sub
  have ndKeys : (neighbors v (active v fs)).Nodup := List.nodup_dedup _
  rw [Finset.card_erase_of_mem (List.mem_toFinset.mpr hv), List.toFinset_card_of_nodup nd,
    List.toFinset_card_of_nodup ndKeys] at size
  exact size

theorem incident_cells (v : Fin n) (fs : List (Factor n)) {f : Factor n}
    (hf : f ∈ fs) (hv : v ∈ f.keys) (nd : f.keys.Nodup) :
    2^(f.keys.length-1) ≤ firstCells (pivot v fs) := by
  have inside : f ∈ active v fs := List.mem_filter.mpr ⟨hf,decide_eq_true hv⟩
  have populated : ¬ (active v fs).isEmpty = true := by
    intro h
    simp [List.isEmpty_iff.mp h] at inside
  simpa only [pivot, if_neg populated, firstCells, table_cells] using
    (Nat.pow_le_pow_right (by decide : 0 < 2) (incident_width v fs hf hv nd))

/-- Every occurring pivot sees all other names in this pair of opposite clauses. -/
theorem pair_cells (is : List (Fin n)) (nd : is.Nodup) (v : Fin n) (hv : v ∈ is) :
    firstCells (pivot v ((pair is).map Factor.clause)) = 2^(is.length-1) := by
  let fs := (pair is).map Factor.clause
  have on : active v fs = fs := by simp [fs, pair, active, keys_column, hv]
  have nonempty : fs.isEmpty = false := rfl
  have keyset : (neighbors v fs).toFinset = is.toFinset.erase v := by
    ext j
    simp [neighbors, fs, pair, keys_column, and_comm]
  have unique : (neighbors v fs).Nodup := List.nodup_dedup _
  have width : (neighbors v fs).length = is.length-1 := by
    rw [← List.toFinset_card_of_nodup unique, keyset,
      Finset.card_erase_of_mem (List.mem_toFinset.mpr hv), List.toFinset_card_of_nodup nd]
  change firstCells (pivot v fs) = _
  simp [pivot, on, nonempty, firstCells, table_cells, width]

private theorem column_hit (is : List (Fin n)) (b : Bool) (x : Assignment n)
    {i : Fin n} (hi : i ∈ is) (hb : x i = b) : satisfeita (column is b) x = true := by
  apply List.any_eq_true.mpr
  exact ⟨⟨i,b⟩, List.mem_map.mpr ⟨i,hi,rfl⟩, by simp [Literal.vale,hb]⟩

/-- Once one different name is available, every exterior assignment extends
to a zero-penalty assignment. The exponentially many cells carry one value. -/
theorem pair_constant (is : List (Fin n)) {v j : Fin n} (hv : v ∈ is) (hj : j ∈ is) (ne : j ≠ v)
    (x : Assignment n) : score (pivot v ((pair is).map Factor.clause)) x = 0 := by
  let y := Function.update x v (!x j)
  have both (b : Bool) : satisfeita (column is b) y = true := by
    have dichotomy : x j = b ∨ (!x j) = b := by cases x j <;> cases b <;> decide
    rcases dichotomy with h | h
    · exact column_hit is b y hj ((Function.update_of_ne ne _ x).trans h)
    · exact column_hit is b y hv ((Function.update_self ..).trans h)
  have cost : score ((pair is).map Factor.clause) y = 0 := by
    simp [score,pair,sumCost,Factor.eval,both]
  rw [pivot_law]
  cases hx : x j with
  | false =>
    have z : score ((pair is).map Factor.clause) (Function.update x v true) = 0 := by
      simpa [y,hx] using cost
    simp [z]
  | true =>
    have z : score ((pair is).map Factor.clause) (Function.update x v false) = 0 := by
      simpa [y,hx] using cost
    simp [z]

private def rawColumn (m : ℕ) (b : Bool) : List (ℕ × Bool) :=
  (List.range m).map (·,b)

def family (k : ℕ) : FormulaCrua := [rawColumn (k+1) true, rawColumn (k+1) false]

theorem residual (k : ℕ) : RawEchoGuard.guardResult (family k) = none := by
  simp [RawEchoGuard.guardResult,family,rawColumn,List.range_succ_eq_map]

/-- Unary indices and both tape terminators are included in this exact length. -/
theorem tape_length (k : ℕ) :
    (codificaSoFormula (family k)).length = (k+1)*(k+2)+4 := by
  have sumRange (m : ℕ) : 2*(List.range m).sum + m = m^2 := by
    induction m with
    | zero => rfl
    | succ m ih =>
      simp only [List.range_succ,List.sum_append,List.sum_singleton]
      nlinarith
  have symbols := o_comprimento_da_fita_da_formula (family k)
  simp [family, rawColumn, List.map_map, Function.comp_def] at symbols
  change ((codificaFormula (family k) ++ [Simbolo.sep]) ++ []).length = _
  simp only [List.append_nil,List.length_append,List.length_singleton]
  rw [show (codificaFormula (family k)).length = _ from symbols]
  nlinarith [sumRange (k+1)]

def firstName (p : FormulaCrua) : Fin (nomesDaFita p) := ⟨0,nomesDaFita_pos p⟩

private theorem representation (k : ℕ) : ∃ is : List (Fin (nomesDaFita (family k))),
    is.Nodup ∧ is.length = k+1 ∧ firstName (family k) ∈ is ∧ paraCNF (family k) = pair is := by
  let p := family k
  let label := comoNome _ (nomesDaFita_pos p)
  let is := (List.range (k+1)).map label
  have small (i : ℕ) (hi : i ∈ List.range (k+1)) : i < nomesDaFita p :=
    indice_na_fita p (C := rawColumn (k+1) true) (p := (i,true))
      List.mem_cons_self (List.mem_map.mpr ⟨i,hi,rfl⟩)
  have nd : is.Nodup := List.Nodup.map_on (fun i hi j hj eq => by
    simpa [label, comoNome_val (nomesDaFita_pos p) (small i hi),
      comoNome_val (nomesDaFita_pos p) (small j hj)] using congrArg Fin.val eq) List.nodup_range
  have zero : firstName p ∈ is := by
    refine List.mem_map.mpr ⟨0,List.mem_range.mpr (Nat.zero_lt_succ k), ?_⟩
    apply Fin.ext
    simp [label,comoNome,firstName]
  have typed : paraCNF p = pair is := by
    dsimp only [p,is,label,paraCNF,pair,column,family,rawColumn]
    simp only [List.map_cons, List.map_nil, List.map_map]
    rfl
  exact ⟨is,nd,by simp [is],zero,typed⟩

/-- Statement at the pinned raw entry point, including its arity translation. -/
theorem raw_cells (k : ℕ) :
    firstCells (pivot (firstName (family k)) ((paraCNF (family k)).map Factor.clause)) = 2^k := by
  obtain ⟨is,nd,len,zero,typed⟩ := representation k
  rw [typed, pair_cells is nd _ zero, len]
  rfl

theorem raw_constant (k : ℕ) (positive : 0 < k) (x : Assignment (nomesDaFita (family k))) :
    score (pivot (firstName (family k)) ((paraCNF (family k)).map Factor.clause)) x = 0 := by
  obtain ⟨is,nd,len,zero,typed⟩ := representation k
  let v := firstName (family k)
  have second : ∃ j ∈ is, j ≠ v := by
    by_contra! h
    have subset : is.toFinset ⊆ {v} := fun j hj =>
      Finset.mem_singleton.mpr (h j (List.mem_toFinset.mp hj))
    have bound := Finset.card_le_card subset
    rw [List.toFinset_card_of_nodup nd, len, Finset.card_singleton] at bound
    omega
  obtain ⟨j,member,different⟩ := second
  rw [typed]
  exact pair_constant is zero member different x

def guard_pass (k : ℕ) :
    Turing.TM2OutputsInTime RawEchoGuard.machine (codificaSoFormula (family k)) (some [])
      ((k+1)*(k+2)+5) := by
  simpa only [tape_length, Nat.add_assoc] using RawEchoGuard.outputs_continue (family k) (residual k)

end GoalPNP.CappedFactorWidth

#print axioms GoalPNP.CappedFactorWidth.incident_cells
#print axioms GoalPNP.CappedFactorWidth.pair_cells
#print axioms GoalPNP.CappedFactorWidth.pair_constant
#print axioms GoalPNP.CappedFactorWidth.residual
#print axioms GoalPNP.CappedFactorWidth.tape_length
#print axioms GoalPNP.CappedFactorWidth.raw_cells
#print axioms GoalPNP.CappedFactorWidth.raw_constant
#print axioms GoalPNP.CappedFactorWidth.guard_pass
