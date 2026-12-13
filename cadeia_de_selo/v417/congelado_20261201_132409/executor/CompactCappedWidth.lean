import CompactCappedPivot
import CappedFactorWidth

set_option autoImplicit false

namespace GoalPNP.CompactCappedWidth

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open GoalPNP.CappedFactors
open GoalPNP.CappedFactorWidth (column firstCells firstName)
open Codex.PairElimination (hit)

variable {n : ℕ}

private def triple (is : List (Fin n)) (v : Fin n) : CNF n :=
  [column is true, column is false, [⟨v, false⟩]]

private theorem keys (is : List (Fin n)) (b : Bool) :
    (Factor.clause (column is b)).keys = is := by
  simp [Factor.keys, column, List.map_map, Function.comp_def]

private theorem miss_sign (is : List (Fin n)) (v : Fin n) (b : Bool) :
    hit v (!b) (column is b) = false := by
  cases b <;> simp [hit, column, List.any_map, Function.comp_def]

/-- All three factors are active at the specified pivot. Both choices leave a mixed bag,
so the compact implementation builds the table over the remaining names. -/
theorem triple_cells (is : List (Fin n)) (v : Fin n) (nd : is.Nodup) (hv : v ∈ is) :
    2 ^ (is.length - 1) ≤ firstCells (CompactCappedPivot.pivot v ((triple is v).map Factor.clause)) := by
  let fs := (triple is v).map Factor.clause
  have on : active v fs = fs := by
    simp [fs, triple, active, Factor.keys, column, List.map_map, Function.comp_def, hv]
  have fmiss : hit v false (column is true) = false := miss_sign is v true
  have tmiss : hit v true (column is false) = false := miss_sign is v false
  have fallback : CompactCappedPivot.pivot v fs = CappedFactors.pivot v fs := by
    unfold CompactCappedPivot.pivot
    rw [on]
    simp only [fs, triple, List.map_cons, List.map_nil, CompactCappedPivot.compact,
      CompactCappedPivot.uniformArm, List.all_cons, fmiss, tmiss, Bool.false_and,
      Bool.and_false, Bool.false_or, Bool.false_eq_true, if_false]
  have member : Factor.clause (column is true) ∈ fs := List.mem_cons_self
  have bound := CappedFactorWidth.incident_cells v fs member
    ((keys is true).symm ▸ hv) ((keys is true).symm ▸ nd)
  change _ ≤ firstCells (CompactCappedPivot.pivot v fs)
  rw [fallback]
  simpa only [keys] using bound

def family (k : ℕ) : FormulaCrua := CappedFactorWidth.family k ++ [[(0,false)]]

private def rawCol (k : ℕ) (b : Bool) := (List.range (k+1)).map (·,b)

private theorem family_eq (k : ℕ) : family k = [rawCol k true, rawCol k false, [(0,false)]] := rfl

theorem distinct (k : ℕ) (hk : 0 < k) : (family k).Nodup := by
  have signs : rawCol k true ≠ rawCol k false := by
    intro h
    have first := congrArg List.head? h
    simp [rawCol, List.range_succ_eq_map] at first
  have wide (b : Bool) : rawCol k b ≠ [(0,false)] := by
    intro h
    have len := congrArg List.length h
    simp [rawCol] at len
    omega
  simp [family_eq, signs, wide]

theorem residual (k : ℕ) : RawEchoGuard.guardResult (family k) = none := by
  simp [RawEchoGuard.guardResult, family_eq, rawCol, List.range_succ_eq_map]

theorem tape_length (k : ℕ) : (codificaSoFormula (family k)).length = (k+1)*(k+2)+6 := by
  have increase : (codificaSoFormula (family k)).length =
      (codificaSoFormula (CappedFactorWidth.family k)).length + 2 := by
    simp [family,codificaSoFormula,codificaEntrada,codificaFormula,codificaBits,
      codificaClausula,codificaLiteral,List.flatMap_append]
  rw [increase, CappedFactorWidth.tape_length]

/-- Leaf cells of the actual first factor on the ordinary unannotated formula tape. -/
theorem raw_cells (k : ℕ) :
    2 ^ k ≤ firstCells (CompactCappedPivot.pivot (firstName (family k))
      ((paraCNF (family k)).map Factor.clause)) := by
  let p := family k
  let label := comoNome _ (nomesDaFita_pos p)
  let is := (List.range (k+1)).map label
  have small (i : ℕ) (hi : i ∈ List.range (k+1)) : i < nomesDaFita p := by
    apply indice_na_fita p (C := rawCol k true) (p := (i,true))
    · change rawCol k true ∈ family k
      rw [family_eq]
      exact List.mem_cons_self
    · exact List.mem_map.mpr ⟨i,hi,rfl⟩
  have nd : is.Nodup := List.Nodup.map_on (fun i hi j hj eq => by
    simpa [label, comoNome_val (nomesDaFita_pos p) (small i hi),
      comoNome_val (nomesDaFita_pos p) (small j hj)] using congrArg Fin.val eq) List.nodup_range
  have atZero : label 0 = firstName p := by
    apply Fin.ext
    simp [label,comoNome,firstName]
  have hv : firstName p ∈ is :=
    List.mem_map.mpr ⟨0,List.mem_range.mpr (Nat.zero_lt_succ k),atZero⟩
  have typed : paraCNF p = triple is (firstName p) := by
    change ([(rawCol k true).map (fun t => ⟨label t.1,t.2⟩),
      (rawCol k false).map (fun t => ⟨label t.1,t.2⟩), [⟨label 0,false⟩]] : CNF (nomesDaFita p)) = _
    rw [atZero]
    simp [triple, column, rawCol, is, List.map_map, Function.comp_def]
  change _ ≤ firstCells (CompactCappedPivot.pivot (firstName p) ((paraCNF p).map Factor.clause))
  rw [typed]
  simpa only [is, List.length_map, List.length_range, Nat.add_sub_cancel] using triple_cells is _ nd hv

end GoalPNP.CompactCappedWidth

#print axioms GoalPNP.CompactCappedWidth.triple_cells
#print axioms GoalPNP.CompactCappedWidth.distinct
#print axioms GoalPNP.CompactCappedWidth.residual
#print axioms GoalPNP.CompactCappedWidth.tape_length
#print axioms GoalPNP.CompactCappedWidth.raw_cells
