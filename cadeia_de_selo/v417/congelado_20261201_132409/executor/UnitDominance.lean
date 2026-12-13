import CompactCappedPivot
import TGLExt.RestricaoGlobal

set_option autoImplicit false
namespace GoalPNP.UnitDominance

open TGLExt.TraducaoTuring GoalPNP.CappedFactors
open Codex.PairElimination (hit cut)
open Codex.SharedBranch (restrictClause restrictVar clause_read)
variable {n : ℕ}

/-- A nonempty clause containing only copies of the indicated literal. -/
def forced (v : Fin n) (b : Bool) (c : Clausula n) : Bool :=
  hit v b c && !hit v (!b) c && (cut v c).isEmpty

/-- A clause that can become newly satisfied by choosing the other polarity. -/
def risk (v : Fin n) (b : Bool) (c : Clausula n) : Bool :=
  hit v (!b) c && !hit v b c

def dominates (v : Fin n) (b : Bool) (p : CNF n) : Bool :=
  decide (p.countP (risk v b) ≤ p.countP (forced v b))

private theorem read_cut (v : Fin n) (b : Bool) (c : Clausula n) (x : Assignment n) :
    satisfeita c (Function.update x v b) = (hit v b c || satisfeita (cut v c) x) := by
  rw [← clause_read]
  change (if hit v b c then none else some (cut v c)).elim true _ = _
  cases hit v b c <;> simp

private theorem one_vote (v : Fin n) (b : Bool) (c : Clausula n) (x : Assignment n) :
    (if satisfeita c (Function.update x v b) then 0 else 1) + (forced v b c).toNat ≤
      (if satisfeita c (Function.update x v (!b)) then 0 else 1) + (risk v b c).toNat := by
  simp only [read_cut, forced, risk]
  have empty : (cut v c).isEmpty = true → satisfeita (cut v c) x = false := by
    intro h
    rw [List.isEmpty_iff.mp h]
    rfl
  cases h₁ : hit v b c <;> cases h₂ : hit v (!b) c <;>
    cases h₃ : (cut v c).isEmpty <;> cases h₄ : satisfeita (cut v c) x <;> simp_all

/-- One unit voucher pays for at most one clause gained by flipping the pivot. -/
theorem vote_bound (v : Fin n) (b : Bool) (p : CNF n) (x : Assignment n) :
    custoCNF p (Function.update x v b) + p.countP (forced v b) ≤
      custoCNF p (Function.update x v (!b)) + p.countP (risk v b) := by
  induction p with
  | nil => simp [custoCNF]
  | cons c p ih =>
    have hc := one_vote v b c x
    simp only [custoCNF,List.countP_cons] at ih ⊢
    cases a : satisfeita c (Function.update x v b) <;> cases d : satisfeita c (Function.update x v (!b)) <;>
      cases u : forced v b c <;> cases r : risk v b c <;> simp_all <;> omega

theorem condition_cost (v : Fin n) (b : Bool) (p : CNF n) (x : Assignment n) :
    custoCNF (restrictVar v b p) x = custoCNF p (Function.update x v b) := by
  induction p with
  | nil => rfl
  | cons c p ih =>
    have read := clause_read v b c x
    cases h : restrictClause v b c with
    | none => simpa [custoCNF,restrictVar,List.filterMap_cons,h,← read] using ih
    | some r =>
      simp only [custoCNF,restrictVar,List.filterMap_cons,h,List.countP_cons,← read,
        Option.elim_some] at ih ⊢
      omega

/-- Exact minimum for each fixed assignment to the remaining variables. -/
theorem dominant_exact (v : Fin n) (b : Bool) (p : CNF n) (x : Assignment n)
    (enough : dominates v b p = true) :
    custoCNF (restrictVar v b p) x =
      min (custoCNF p (Function.update x v false)) (custoCNF p (Function.update x v true)) := by
  have votes : p.countP (risk v b) ≤ p.countP (forced v b) := of_decide_eq_true enough
  have bound := vote_bound v b p x
  have cheaper : custoCNF p (Function.update x v b) ≤ custoCNF p (Function.update x v (!b)) := by
    omega
  rw [condition_cost]
  cases b with
  | false => exact (Nat.min_eq_left cheaper).symm
  | true => exact (Nat.min_eq_right cheaper).symm

def choose (v : Fin n) (p : CNF n) : Option Bool :=
  if dominates v false p then some false else if dominates v true p then some true else none

private theorem choice_ok (v : Fin n) (p : CNF n) (b : Bool) (choice : choose v p = some b) :
    dominates v b p = true := by
  unfold choose at choice
  split at choice
  · cases choice; assumption
  · split at choice
    · cases choice; assumption
    · contradiction

/-- Convert only the incident factors. Arbitrary outside tables are retained. -/
def clauses? : List (Factor n) → Option (CNF n)
  | [] => some []
  | .clause c :: fs => (clauses? fs).map (c :: ·)
  | .table _ _ :: _ => none

theorem clauses_roundtrip (p : CNF n) : clauses? (p.map Factor.clause) = some p := by
  induction p <;> simp_all [clauses?]

private theorem clauses_ok (fs : List (Factor n)) (p : CNF n) (ok : clauses? fs = some p) :
    p.map Factor.clause = fs := by
  induction fs generalizing p with
  | nil => cases ok; rfl
  | cons f fs ih =>
    cases f with
    | table => contradiction
    | clause c =>
      simp only [clauses?] at ok
      cases h : clauses? fs with
      | none => simp [h] at ok
      | some rest =>
        simp [h] at ok
        subst p
        simp [ih rest h]

def step? (v : Fin n) (bag : List (Factor n)) : Option (List (Factor n)) := do
  let p ← clauses? bag
  let b ← choose v p
  return (restrictVar v b p).map Factor.clause

def pivot (v : Fin n) (fs : List (Factor n)) :=
  match step? v (active v fs) with
  | some kept => kept ++ outside v fs
  | none => CompactCappedPivot.pivot v fs

private theorem clause_sum (p : CNF n) (x : Assignment n) :
    sumCost (p.map Factor.clause) x = custoCNF p x := by
  induction p with
  | nil => rfl
  | cons c p ih =>
    cases h : satisfeita c x <;> simp [sumCost,Factor.eval,custoCNF,h] at ih ⊢ <;> omega

private theorem append_sum (a b : List (Factor n)) (x : Assignment n) :
    sumCost (a++b) x = sumCost a x + sumCost b x := by
  induction a with
  | nil => simp [sumCost]
  | cons f rest ih => simp [sumCost,ih,Nat.add_assoc]

private theorem step_exact (v : Fin n) (bag kept : List (Factor n)) (x : Assignment n)
    (h : step? v bag = some kept) :
    sumCost kept x = min (sumCost bag (Function.update x v false))
      (sumCost bag (Function.update x v true)) := by
  cases pEq : clauses? bag with
  | none => simp [step?,pEq] at h
  | some p =>
    cases choice : choose v p with
    | none => simp [step?,pEq,choice] at h
    | some b =>
      simp [step?,pEq,choice] at h
      rw [← h,← clauses_ok bag p pEq]
      simpa only [clause_sum] using dominant_exact v b p x (choice_ok v p b choice)

theorem law (v : Fin n) (fs : List (Factor n)) (x : Assignment n) :
    score (pivot v fs) x = min (score fs (Function.update x v false))
      (score fs (Function.update x v true)) := by
  cases h : step? v (active v fs) with
  | none => simpa only [pivot,h] using CompactCappedPivot.law v fs x
  | some kept =>
    have left := split_sum v fs (Function.update x v false)
    have right := split_sum v fs (Function.update x v true)
    rw [unchanged] at left right
    simp only [pivot,h,score,append_sum,step_exact v _ kept x h,left,right]
    omega

/-- On the selected branch, the clause tape contracts in the v415 representation. -/
theorem selected_step (v : Fin n) (fs : List (Factor n)) (p : CNF n) (b : Bool)
    (bag : clauses? (active v fs) = some p) (choice : choose v p = some b) :
    pivot v fs = (restrictVar v b p).map Factor.clause ++ outside v fs ∧
      (Codex.PolinomioPorEscolha.original (restrictVar v b p)).length ≤
      (Codex.PolinomioPorEscolha.original p).length := by
  exact ⟨by simp [pivot,step?,bag,choice], Codex.SharedBranch.restrict_size v b p⟩

theorem selected_no_tables (v : Fin n) (fs : List (Factor n)) (p : CNF n) (b : Bool)
    (bag : clauses? (active v fs) = some p) (choice : choose v p = some b) :
    CompactCappedPivot.tableCells (pivot v fs) = CompactCappedPivot.tableCells (outside v fs) := by
  rw [(selected_step v fs p b bag choice).1]
  generalize restrictVar v b p = q
  induction q with
  | nil => rfl
  | cons c cs ih => exact ih

end GoalPNP.UnitDominance

#print axioms GoalPNP.UnitDominance.vote_bound
#print axioms GoalPNP.UnitDominance.condition_cost
#print axioms GoalPNP.UnitDominance.dominant_exact
#print axioms GoalPNP.UnitDominance.clauses_roundtrip
#print axioms GoalPNP.UnitDominance.law
#print axioms GoalPNP.UnitDominance.selected_step
#print axioms GoalPNP.UnitDominance.selected_no_tables
