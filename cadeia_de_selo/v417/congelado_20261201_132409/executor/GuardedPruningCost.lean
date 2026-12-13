import EncodedReturn
import TGLExt.FamilyRecurrenceArithmetic

set_option autoImplicit false

namespace GuardedPruningCost

open ClauseContinuation TGLExt.PonteCookLevin TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica GoalPNP.MonotoneSupport
open Codex.BranchPresence Codex.LiteralSearchCost IALD.LeitorDaFormula

private abbrev z : Nat × Bool := (0,true)
private abbrev forcingA : Clause := [z,(1,true)]
private abbrev forcingB : Clause := [z,(1,false)]
private def pairClause (k : Nat) : Clause := [(2*k+2,true),(2*k+3,true)]

/-- The fresh pairs have different literals and use disjoint variables. -/
def stream : Nat → FormulaCrua
  | 0 => [forcingA,forcingB]
  | k+1 => stream k ++ [pairClause k]

def input (k : Nat) : FormulaCrua := stream k ++ [[z]]

private def stored : Nat → FormulaCrua
  | 0 => [forcingB,forcingA]
  | k+1 => pairClause k :: stored k

private theorem prune_append (p x y : FormulaCrua) :
    pruneFrom p (x ++ y) = pruneFrom (pruneFrom p x) y := by
  induction x generalizing p with
  | nil => rfl
  | cons c cs ih => exact ih (insertClause p c)

private theorem previous_model (k : Nat) (a : Assignment)
    (ha : ∀ i < 2*k+2, a i = true) : models a (stored k) := by
  induction k with
  | zero =>
    have h := ha 0 (by decide)
    intro c hc
    rcases List.mem_cons.mp hc with rfl | hc
    · exact ⟨z, List.mem_cons_self, h⟩
    · obtain rfl := List.mem_singleton.mp hc
      exact ⟨z, List.mem_cons_self, h⟩
  | succ k ih =>
    intro c hc
    rcases List.mem_cons.mp hc with rfl | hc
    · exact ⟨(2*k+2,true), List.mem_cons_self, ha _ (by omega)⟩
    · exact ih (fun i hi => ha i (by omega)) c hc

private theorem keep_pair (k : Nat) : redundant (stored k) (pairClause k) = false := by
  have counter : SATcru (stored k ++ veto (pairClause k)) := by
    apply (sat_append_veto _ _).mpr
    let a : Assignment := fun i => decide (i < 2*k+2)
    refine ⟨a, previous_model k a (fun i hi => by simpa [a] using hi), ?_⟩
    simp [a, pairClause, holds]
  cases h : redundant (stored k) (pairClause k) with
  | false => rfl
  | true => exact False.elim ((redundant_correct _ _).mp h counter)

theorem prefix_kept (k : Nat) : pruneFrom [] (stream k) = stored k := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [stream, prune_append, ih]
    simp [pruneFrom, insertClause, keep_pair, stored]

/-- The expensive input itself has the constant all-true satisfying assignment. -/
theorem input_satisfiable (k : Nat) : SATcru (input k) := by
  let a : Assignment := fun _ => true
  have hp := (pruneFrom_models [] (stream k) a).mp
  rw [prefix_kept] at hp
  refine ⟨a, (models_append _ _ _).mpr
    ⟨(hp (previous_model k a (fun _ _ => rfl))).2, ?_⟩⟩
  intro c hc
  obtain rfl := List.mem_singleton.mp hc
  exact ⟨z, List.mem_cons_self, rfl⟩

private theorem no_subsuming_unit (k : Nat) :
    (stored k).any (fun d => d.all (fun l => [z].contains l)) = false := by
  induction k with
  | zero => decide
  | succ k ih =>
    simp only [stored, List.any_cons, ih, Bool.or_false]
    simp [pairClause]

private def typed {n : Nat} (label : Nat → Fin n) (p : FormulaCrua) : CNF n :=
  p.map fun c => c.map fun l => (⟨label l.1,l.2⟩ : Literal n)

private theorem checks_pos {n : Nat} (p : CNF n) (ms : List (Literal n)) :
    0 < (readMarked p ms).2 := by
  cases p with
  | nil => exact Nat.zero_lt_one
  | cons c cs =>
    cases h : consistent ms <;> simp [readMarked, h]

private theorem geometric_search {n : Nat} (label : Nat → Fin n) (k : Nat)
    (ms : List (Literal n)) (hm : ∀ l ∈ ms, l.pos = true) :
    (readMarked (typed label (stored k ++ veto [z])) ms).1 = false ∧
    2^k ≤ (readMarked (typed label (stored k ++ veto [z])) ms).2 := by
  induction k generalizing ms with
  | zero =>
    refine ⟨?_, checks_pos _ _⟩
    cases h : (readMarked (typed label (stored 0 ++ veto [z])) ms).1 with
    | false => rfl
    | true =>
      rw [readMarked_eq_search] at h
      obtain ⟨x, hx, _⟩ := (search_correct _ _).mp h
      cases h0 : x (label 0) <;> cases h1 : x (label 1) <;>
        simp [typed, stored, veto, passes, satisfeita, Literal.vale, h0, h1] at hx
  | succ k ih =>
    let u : Literal n := ⟨label (2*k+2),true⟩
    let v : Literal n := ⟨label (2*k+3),true⟩
    have hc : consistent ms = true :=
      (consistent_correct _).mpr ⟨fun _ => true, rfl, fun l hl => (hm l hl).symm⟩
    have hu := ih (u :: ms) (by simpa [u, List.forall_mem_cons] using hm)
    have hv := ih (v :: ms) (by simpa [v, List.forall_mem_cons] using hm)
    change (readMarked ([u,v] :: typed label (stored k ++ veto [z])) ms).1 = false ∧
      2^(k+1) ≤ (readMarked ([u,v] :: typed label (stored k ++ veto [z])) ms).2
    simp only [readMarked, hc, firstSuccess, hu.1, hv.1, Bool.false_eq_true,
      ↓reduceIte, Nat.add_zero, true_and, pow_succ]
    omega

/-- Counts only consistency checks in the fallback actually selected by redundant. -/
def clauseChecks (p : FormulaCrua) (c : Clause) : Nat :=
  if p.any (fun d => d.all (fun l => c.contains l)) then 0
  else (readMarked (paraCNF (p ++ veto c)) []).2

def pruningChecks (p : FormulaCrua) : FormulaCrua → Nat
  | [] => 0
  | c :: cs => clauseChecks p c + pruningChecks (insertClause p c) cs

private theorem checks_append (p x y : FormulaCrua) :
    pruningChecks p (x ++ y) = pruningChecks p x + pruningChecks (pruneFrom p x) y := by
  induction x generalizing p with
  | nil => simp [pruningChecks, pruneFrom]
  | cons c cs ih => simp [pruningChecks, pruneFrom, ih, Nat.add_assoc]

/-- Instrument the existing fallback at the moment it is actually visited. -/
private def countedInsert (p : FormulaCrua) (c : Clause) : FormulaCrua × Nat :=
  if p.any (fun d => d.all (fun l => c.contains l)) then (p, 0) else
    let answer := readMarked (paraCNF (p ++ veto c)) []
    (if answer.1 then c :: p else p, answer.2)

private theorem countedInsert_spec (p : FormulaCrua) (c : Clause) :
    countedInsert p c = (insertClause p c, clauseChecks p c) := by
  unfold countedInsert insertClause redundant clauseChecks readRaw
  split <;> (cases hb : (readMarked (paraCNF (p ++ veto c)) []).1 <;> simp_all)

private def countedPrune (p : FormulaCrua) : FormulaCrua → FormulaCrua × Nat
  | [] => (p, 0)
  | c :: cs =>
    let now := countedInsert p c
    let tail := countedPrune now.1 cs
    (tail.1, now.2 + tail.2)

private theorem countedPrune_spec (p input : FormulaCrua) :
    countedPrune p input = (pruneFrom p input, pruningChecks p input) := by
  induction input generalizing p with
  | nil => rfl
  | cons c cs ih => simp [countedPrune, countedInsert_spec, ih, pruneFrom, pruningChecks]

def countedBit (p : FormulaCrua) : Bool × Nat :=
  let q := countedPrune [] p
  let finalRead := readMarked (paraCNF q.1) []
  (finalRead.1, q.2 + finalRead.2)

theorem countedBit_value (p : FormulaCrua) : (countedBit p).1 = EncodedReturn.bit p := by
  unfold countedBit
  rw [countedPrune_spec]
  rfl

theorem costly_insertion (k : Nat) :
    2^k ≤ clauseChecks (pruneFrom [] (stream k)) [z] := by
  rw [prefix_kept, clauseChecks, no_subsuming_unit]
  exact (geometric_search (comoNome _ (nomesDaFita_pos (stored k ++ veto [z]))) k []
    (by simp)).2

theorem composition_checks (k : Nat) : 2^k ≤ (countedBit (input k)).2 := by
  simp only [countedBit, countedPrune_spec]
  change 2^k ≤ pruningChecks [] (stream k ++ [[z]]) + _
  rw [checks_append]
  simp only [pruningChecks, Nat.add_zero]
  have h := costly_insertion k
  omega

private theorem pair_letters (k : Nat) : (codificaClausula (pairClause k)).length = 4*k+8 := by
  simp [pairClause, codificaClausula, codificaLiteral]
  omega

theorem encoded_size (k : Nat) : (codificaSoFormula (input k)).length = 2*k^2+6*k+12 := by
  have hw (j : Nat) : (codificaSoFormula (input j)).length =
      ((stream j).flatMap codificaClausula).length + 4 := by
    simp [input, codificaSoFormula, codificaEntrada, codificaBits, codificaFormula,
      List.flatMap_append, codificaClausula, codificaLiteral, Nat.add_assoc]
  induction k with
  | zero => decide
  | succ k ih =>
    rw [hw] at ih ⊢
    rw [stream, List.flatMap_append]
    simp only [List.flatMap_cons, List.flatMap_nil, List.append_nil, List.length_append, pair_letters]
    nlinarith

/-- No polynomial in encoded input length bounds the faithful consistency-check charge. -/
theorem no_polynomial_check_bound :
    ¬ ∃ p : Polynomial ℕ, ∀ f : FormulaCrua,
      (countedBit f).2 ≤ p.eval (codificaSoFormula f).length := by
  rintro ⟨p, hp⟩
  let size : Polynomial ℕ := Polynomial.C 2 * Polynomial.X ^ 2 +
    Polynomial.C 6 * Polynomial.X + Polynomial.C 12
  obtain ⟨k, hk⟩ :=
    (TGLExt.BootstrapFamilyRecurrenceArithmetic.polynomial_eventually_le_two_pow
      (p.comp size + 1)).exists
  have hk' : p.eval (2*k^2+6*k+12) + 1 ≤ 2^k := by
    simpa [size, Polynomial.eval_comp] using hk
  have ha := hp (input k)
  rw [encoded_size] at ha
  have hb := composition_checks k
  omega

end GuardedPruningCost

#print axioms GuardedPruningCost.prefix_kept
#print axioms GuardedPruningCost.input_satisfiable
#print axioms GuardedPruningCost.countedBit_value
#print axioms GuardedPruningCost.costly_insertion
#print axioms GuardedPruningCost.composition_checks
#print axioms GuardedPruningCost.encoded_size
#print axioms GuardedPruningCost.no_polynomial_check_bound
