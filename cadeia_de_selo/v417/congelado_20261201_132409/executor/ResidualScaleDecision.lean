import TGLExt.RestricaoGlobal
import TGLExt.OResumoEPsiBit
import GuardedScale415

set_option autoImplicit false

namespace GoalPNP.ResidualScaleDecision

open TGLExt.TraducaoTuring TGLExt.OPsiBitDaFormula TGLExt.OResumoEPsiBit
open Codex.SharedBranch
variable {n : ℕ}

inductive Inspection (n : ℕ) where
  | answer (b : Bool)
  | pivot (i : Fin n)

/-- An empty clause anywhere refutes the entire residual before another split.
Otherwise the first literal supplies an address already present on the tape. -/
def inspect : CNF n → Inspection n
  | [] => .answer true
  | [] :: _ => .answer false
  | (l :: _) :: rest =>
    if rest.any List.isEmpty then .answer false else .pivot l.var

private theorem empty_clause_refutes (p : CNF n) (h : ([] : Clausula n) ∈ p) : ¬ SAT p := by
  rintro ⟨x, models⟩
  exact Bool.noConfusion (models [] h)

theorem inspect_spec (p : CNF n) :
    match inspect p with
    | .answer b => b = true ↔ SAT p
    | .pivot i => i ∈ varsDas p := by
  cases p with
  | nil => simp [inspect, SAT]
  | cons c rest =>
    cases c with
    | nil => simpa [inspect] using empty_clause_refutes ([] :: rest) List.mem_cons_self
    | cons l c =>
      by_cases empty : rest.any List.isEmpty = true
      · simp only [inspect, if_pos empty]
        obtain ⟨d, hd, hs⟩ := List.any_eq_true.mp empty
        have hz : d = [] := List.isEmpty_iff.mp hs
        subst d
        simpa using empty_clause_refutes ((l :: c) :: rest) (List.mem_cons_of_mem _ hd)
      · simp only [inspect, if_neg empty]
        exact mem_varsDas_of_mem List.mem_cons_self (var_mem_varsClausula List.mem_cons_self)

theorem occurs {p : CNF n} {i : Fin n} :
    i ∈ varsDas p → ∃ c ∈ p, ∃ l ∈ c, l.var = i := by
  induction p with
  | nil => simp [varsDas]
  | cons c p ih =>
    intro h
    change i ∈ varsClausula c ∪ varsDas p at h
    rcases Finset.mem_union.mp h with hc | hp
    · obtain ⟨l,hl,hi⟩ := List.mem_map.mp (List.mem_toFinset.mp hc)
      exact ⟨c,List.mem_cons_self,l,hl,hi⟩
    · obtain ⟨d,hd,l,hl,hi⟩ := ih hp
      exact ⟨d,List.mem_cons_of_mem _ hd,l,hl,hi⟩

theorem restricted_support (p : CNF n) (i : Fin n) (b : Bool) :
    varsDas (restrictVar i b p) ⊆ (varsDas p).erase i := by
  intro j hj
  obtain ⟨r,hr,l,hl,rfl⟩ := occurs hj
  obtain ⟨c,hc,eq⟩ := List.mem_filterMap.mp hr
  unfold restrictClause at eq
  split at eq
  · contradiction
  · cases eq
    have member := List.mem_filter.mp hl
    exact Finset.mem_erase.mpr ⟨bne_iff_ne.mp member.2,
      mem_varsDas_of_mem hc (var_mem_varsClausula member.1)⟩

/-- The second component counts only terminal reads actually executed. A positive
left branch returns immediately. Each local formula scan and restriction has its
own cost and is outside this leaf count. -/
def run : ℕ → CNF n → Bool × ℕ
  | 0, p => (p.isEmpty, 1)
  | fuel+1, p =>
    match inspect p with
    | .answer b => (b, 1)
    | .pivot i =>
      let left := run fuel (restrictVar i false p)
      if left.1 then left else
        let right := run fuel (restrictVar i true p)
        (right.1, left.2 + right.2)

private theorem no_names (p : CNF n) (h : (varsDas p).card = 0) :
    p.isEmpty = true ↔ SAT p := by
  cases p with
  | nil => simp [SAT]
  | cons c rest =>
    cases c with
    | nil => simpa using empty_clause_refutes ([] :: rest) List.mem_cons_self
    | cons l c =>
      have mem : l.var ∈ varsDas ((l :: c) :: rest) :=
        mem_varsDas_of_mem List.mem_cons_self (var_mem_varsClausula List.mem_cons_self)
      simp [Finset.card_eq_zero.mp h] at mem

private theorem run_correct (fuel : ℕ) (p : CNF n) (enough : (varsDas p).card ≤ fuel) :
    (run fuel p).1 = true ↔ SAT p := by
  induction fuel generalizing p with
  | zero => exact no_names p (by omega)
  | succ fuel ih =>
    have classification := inspect_spec p
    cases e : inspect p with
    | answer b => simpa [run, e] using (show b = true ↔ SAT p from by simpa [e] using classification)
    | pivot i =>
      have hi : i ∈ varsDas p := by simpa [e] using classification
      have budget (b : Bool) : (varsDas (restrictVar i b p)).card ≤ fuel := by
        have sub := Finset.card_le_card (restricted_support p i b)
        have rank := Finset.card_erase_add_one hi
        omega
      have branch (b : Bool) : (run fuel (restrictVar i b p)).1 =
          palavraDaFormula (restrictVar i b p) :=
        Bool.eq_iff_iff.mpr ((ih _ (budget b)).trans (a_palavra_e_o_sat _).symm)
      apply Iff.trans _ (a_palavra_e_o_sat p)
      apply iff_of_eq
      rw [word_split i p]
      cases left : (run fuel (restrictVar i false p)).1 <;>
        simp [run, e, ← branch, left]

theorem leaf_bound (fuel : ℕ) (p : CNF n) : (run fuel p).2 ≤ 2 ^ fuel := by
  induction fuel generalizing p with
  | zero => simp [run]
  | succ fuel ih =>
    cases e : inspect p with
    | answer b => simpa [run, e] using (@Nat.one_le_two_pow (fuel+1))
    | pivot i =>
      have left := ih (restrictVar i false p)
      have right := ih (restrictVar i true p)
      simp only [run, e, pow_succ]
      split <;> omega

def decideResidual (p : CNF n) : Bool × ℕ := run (varsDas p).card p

theorem decide_spec (p : CNF n) :
    ((decideResidual p).1 = true ↔ SAT p) ∧ (decideResidual p).2 ≤ 2^(varsDas p).card :=
  ⟨run_correct _ p le_rfl, leaf_bound _ p⟩

theorem zero_names_one_read (p : CNF n) (h : (varsDas p).card = 0) :
    decideResidual p = (p.isEmpty,1) := by simp [decideResidual, h, run]

theorem empty_clause_one_read (p : CNF n) (h : ([] : Clausula n) ∈ p) :
    decideResidual p = (false,1) := by
  have stop : inspect p = .answer false := by
    cases p with
    | nil => simp at h
    | cons c rest =>
      cases c with
      | nil => rfl
      | cons l c =>
        have inRest : ([] : Clausula n) ∈ rest := by simpa using h
        have seen : rest.any List.isEmpty = true := List.any_eq_true.mpr ⟨[],inRest,rfl⟩
        simp [inspect, seen]
  unfold decideResidual
  cases (varsDas p).card with
  | zero =>
    cases p with
    | nil => simp at h
    | cons c rest => rfl
  | succ => simp [run, stop]

open TGLExt.LeiDoDiminuto IALD.ParPonderado IALD.SeletorCompartilhado GoalPNP.GuardedScale415

/-- The threshold refers to the original formula even if preprocessing changes
arity and labels. Only equisatisfiability is required of that preprocessing. -/
theorem original_scale {m : ℕ} (original : CNF m) (residual : CNF n)
    (preserve : SAT residual ↔ SAT original) :
    (decideResidual residual).1 = true ↔
      ∃ x : Fin m → Bool, (3:ℝ)/2 < (pack (pairAt (guarded original) meioTom x)).1 ^ 2 :=
  (decide_spec residual).1.trans (preserve.trans (sat_iff_scale original))

end GoalPNP.ResidualScaleDecision

#print axioms GoalPNP.ResidualScaleDecision.decide_spec
#print axioms GoalPNP.ResidualScaleDecision.zero_names_one_read
#print axioms GoalPNP.ResidualScaleDecision.original_scale
