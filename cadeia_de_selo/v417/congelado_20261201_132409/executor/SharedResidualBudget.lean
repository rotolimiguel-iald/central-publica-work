import TGLExt.PonteCookLevin
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.RotulosCompartilhados
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Nat.Sqrt

set_option autoImplicit false

namespace GoalPNP.SharedResidualBudget

open TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.TraducaoTuring
open IALD.LeitorDaFormula IALD.RotulosCompartilhados

def names (p : FormulaCrua) : Finset ℕ := (p.flatten.map Prod.fst).toFinset

private theorem present {p : FormulaCrua} {c : List (ℕ × Bool)} {l : ℕ × Bool}
    (hc : c ∈ p) (hl : l ∈ c) : l.1 ∈ names p := by
  exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, List.mem_flatten.mpr ⟨c,hc,hl⟩, rfl⟩)

/-- Only used labels are assigned branch bits. The default slot is unreachable on literals
of the input and is fixed to false without branching, including on a variable-free input. -/
def slot (s : Finset ℕ) (i : ℕ) : Fin (s.card + 1) :=
  if h : i ∈ s then ((s.orderIsoOfFin rfl).symm ⟨i,h⟩).castSucc else Fin.last _

def dense (s : Finset ℕ) (p : FormulaCrua) : CNF (s.card + 1) :=
  p.map fun c => c.map fun l => ⟨slot s l.1, l.2⟩

private theorem compatible (p : FormulaCrua) (a : Fin ((names p).card+1) → Bool) :
    passes (dense (names p) p) a = true ↔
      ∀ c ∈ p, ∃ l ∈ c, a (slot (names p) l.1) = l.2 := by
  simp [passes, dense, satisfeita, Literal.vale, List.all_eq_true, List.any_eq_true]

private theorem sat_dense (p : FormulaCrua) :
    SATcru p ↔ ∃ a : Fin (names p).card → Bool,
      passes (dense (names p) p) (Fin.snoc a false) = true := by
  constructor
  · rintro ⟨x,hx⟩
    let a : Fin (names p).card → Bool := fun i => x ((names p).orderIsoOfFin rfl i : ℕ)
    refine ⟨a, (compatible p _).2 ?_⟩
    intro c hc
    obtain ⟨l,hl,good⟩ := hx c hc
    have member := present hc hl
    refine ⟨l,hl,?_⟩
    rw [slot, dif_pos member, Fin.snoc_castSucc]
    change x (((names p).orderIsoOfFin rfl) (((names p).orderIsoOfFin rfl).symm ⟨l.1,member⟩) : ℕ) = l.2
    rw [OrderIso.apply_symm_apply]
    exact good
  · rintro ⟨a,ha⟩
    let bits : Fin ((names p).card+1) → Bool := Fin.snoc a false
    refine ⟨fun i => bits (slot (names p) i), ?_⟩
    exact (compatible p bits).1 ha

private theorem triangular (s : Finset ℕ) : s.card * (s.card + 1) ≤ 2 * ∑ i ∈ s, (i+1) := by
  induction s using Finset.induction_on_max with
  | empty => simp
  | insert a s smaller ih =>
    have ha : a ∉ s := fun h => (lt_irrefl a) (smaller a h)
    have hsub : s ⊆ Finset.range a := fun i hi => Finset.mem_range.mpr (smaller i hi)
    have hc : s.card ≤ a := by simpa using Finset.card_le_card hsub
    simp only [Finset.card_insert_of_notMem ha, Finset.sum_insert ha]
    nlinarith

private theorem occurrence_budget (l : List ℕ) :
    ∑ i ∈ l.toFinset, (i+1) ≤ l.sum + l.length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    by_cases h : a ∈ l.toFinset
    · simp only [List.toFinset_cons, Finset.insert_eq_of_mem h, List.sum_cons, List.length_cons]; omega
    · simp only [List.toFinset_cons, Finset.sum_insert h, List.sum_cons, List.length_cons]; omega

theorem distinct_name_budget (p : FormulaCrua) :
    (names p).card * ((names p).card + 1) ≤ 2 * (codificaFormula p).length := by
  have h := triangular (names p)
  have occ := occurrence_budget (p.flatten.map Prod.fst)
  change (∑ i ∈ names p, (i+1)) ≤ _ at occ
  simp only [List.length_map] at occ
  rw [o_comprimento_da_fita_da_formula]
  omega

/-- Short-circuit traversal with a charge for each internal branch and for every branch-program
dispatch actually executed in a leaf. The underlying code is identical for every assignment. -/
def visit : (d : ℕ) → ((Fin d → Bool) → Bool × ℕ) → Bool × ℕ
  | 0, f => f Fin.elim0
  | d+1, f =>
    let left := visit d (fun a => f (Fin.cases false a))
    if left.1 then (true, left.2 + 1) else
      let right := visit d (fun a => f (Fin.cases true a))
      (right.1, left.2 + right.2 + 1)

private theorem visit_answer (d : ℕ) (f : (Fin d → Bool) → Bool × ℕ) :
    (visit d f).1 = search d (fun a => (f a).1) := by
  induction d with
  | zero => rfl
  | succ d ih =>
    simp only [visit, search]
    split <;> rename_i h
    · rw [← ih (fun a => f (Fin.cases false a)), h]; rfl
    · rw [← ih (fun a => f (Fin.cases false a)), Bool.eq_false_iff.mpr h, Bool.false_or]
      exact ih _

private theorem visit_cost (d B : ℕ) (f : (Fin d → Bool) → Bool × ℕ) (bound : ∀ a, (f a).2 ≤ B) :
    (visit d f).2 + 1 ≤ (B+1)*2^d := by
  induction d with
  | zero => simpa [visit] using Nat.add_le_add_right (bound Fin.elim0) 1
  | succ d ih =>
    have hl := ih (fun a => f (Fin.cases false a)) (fun _ => bound _)
    have hr := ih (fun a => f (Fin.cases true a)) (fun _ => bound _)
    simp only [visit, pow_succ, ← Nat.mul_assoc]
    split <;> omega

def solver (p : FormulaCrua) : Bool × ℕ :=
  let code := emit (dense (names p) p)
  visit (names p).card (fun a => run code (Fin.snoc a false))

private theorem code_length (s : Finset ℕ) (p : FormulaCrua) :
    (emit (dense s p)).length = p.flatten.length + p.length := by
  induction p with
  | nil => rfl
  | cons c p ih =>
    change (block _ ++ emit (dense s p)).length = _
    rw [List.length_append, block_length, ih]
    simp [List.flatten_cons, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

/-- A bound for every raw formula, in terms of its actual unary tape. The charged units
are branch visits and shared-program instruction dispatches, excluding physical tape travel. -/
theorem all_inputs (p : FormulaCrua) :
    ((solver p).1 = true ↔ SATcru p) ∧
      (solver p).2 + 1 ≤ ((codificaFormula p).length + 1) * 2 ^ (2*(codificaFormula p).length).sqrt := by
  constructor
  · simpa only [solver, visit_answer, search_spec, witness_reading] using (sat_dense p).symm
  · have size : (emit (dense (names p) p)).length + 1 ≤ (codificaFormula p).length := by
      rw [code_length, o_comprimento_da_fita_da_formula]; omega
    have rank : (names p).card ≤ (2*(codificaFormula p).length).sqrt := Nat.le_sqrt.mpr
      ((Nat.mul_le_mul_left _ (Nat.le_succ _)).trans (distinct_name_budget p))
    exact (visit_cost _ _ _ (fun a => (run_cost _ (Fin.snoc a false)).trans size)).trans
      (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) rank))

open TGLExt.AFronteiraNaLinguaClassica (codificaSoFormula)

/-- The frontier tape appends one separator after the formula terminator. -/
theorem frontier_length (p : FormulaCrua) :
    (codificaSoFormula p).length = (codificaFormula p).length + 1 := by
  simp [codificaSoFormula, codificaEntrada, codificaBits]

/-- Exact transport to the length of the tape in `AFronteira`. -/
theorem all_frontier_inputs (p : FormulaCrua) :
    ((solver p).1 = true ↔ SATcru p) ∧
      (solver p).2 + 1 ≤ (codificaSoFormula p).length *
        2 ^ (2 * ((codificaSoFormula p).length - 1)).sqrt := by
  simpa only [frontier_length, Nat.add_sub_cancel] using all_inputs p

end GoalPNP.SharedResidualBudget

#print axioms GoalPNP.SharedResidualBudget.distinct_name_budget
#print axioms GoalPNP.SharedResidualBudget.all_inputs
#print axioms GoalPNP.SharedResidualBudget.all_frontier_inputs
