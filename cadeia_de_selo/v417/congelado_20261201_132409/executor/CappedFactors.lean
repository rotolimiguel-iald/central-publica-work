import TGLExt.OResumoEPsiBit

set_option autoImplicit false
namespace GoalPNP.CappedFactors

open TGLExt.TraducaoTuring TGLExt.OResumoEPsiBit
variable {n : ℕ}
abbrev Assignment (n : ℕ) := Fin n → Bool

/-- Internal tables hold saturated penalties. The key order is stored once per factor. -/
inductive Table where
  | leaf (value : ℕ)
  | node (zero one : Table)
deriving Repr

def Table.lookup : Table → List (Fin n) → Assignment n → ℕ
  | .leaf k, _, _ => k
  | .node _ _, [], _ => 4
  | .node a b, i :: is, x => if x i then b.lookup is x else a.lookup is x

def build (value : Assignment n → ℕ) : List (Fin n) → Assignment n → Table
  | [], base => .leaf (value base)
  | i :: is, base => .node (build value is (Function.update base i false))
      (build value is (Function.update base i true))

private def fill (s : List (Fin n)) (x base : Assignment n) : Assignment n :=
  fun i => if i ∈ s then x i else base i

private theorem fill_cons (i : Fin n) (s : List (Fin n)) (x base : Assignment n) :
    fill s x (Function.update base i (x i)) = fill (i::s) x base := by
  funext j
  by_cases hi : j = i <;> by_cases hs : j ∈ s <;> simp_all [fill, Function.update]

private theorem lookup_build (g : Assignment n → ℕ) (s : List (Fin n)) (base x : Assignment n) :
    (build g s base).lookup s x = g (fill s x base) := by
  induction s generalizing base with
  | nil =>
    change g base = g (fill [] x base)
    congr 1
  | cons i is ih =>
    cases h : x i <;> simp only [build,Table.lookup,h, Bool.false_eq_true,if_false,if_true,ih]
    all_goals rw [← fill_cons i is x base, h]

private theorem table_local (t : Table) (s : List (Fin n)) {x y : Assignment n}
    (h : ∀ i ∈ s, x i = y i) : t.lookup s x = t.lookup s y := by
  induction t generalizing s with
  | leaf k => rfl
  | node a b ia ib =>
    cases s with
    | nil => rfl
    | cons i is =>
      have tail : ∀ j ∈ is, x j = y j := fun j hj => h j (List.mem_cons_of_mem _ hj)
      simp [Table.lookup,h i List.mem_cons_self,ia is tail,ib is tail]

inductive Factor (n : ℕ) where
  | clause (c : Clausula n)
  | table (keys : List (Fin n)) (t : Table)

def Factor.keys : Factor n → List (Fin n)
  | .clause c => c.map (·.var)
  | .table s _ => s

def Factor.eval : Factor n → Assignment n → ℕ
  | .clause c, x => if satisfeita c x then 0 else 1
  | .table s t, x => t.lookup s x

theorem factor_local (f : Factor n) {x y : Assignment n}
    (agree : ∀ i ∈ f.keys, x i = y i) : f.eval x = f.eval y := by
  cases f with
  | clause c =>
    have h := satisfeita_so_ve_as_suas_variaveis c (x := x) (y := y)
      (fun i hi => agree i (by simpa [Factor.keys,varsClausula] using hi))
    simp [Factor.eval,h]
  | table s t => exact table_local t s agree

def sumCost : List (Factor n) → Assignment n → ℕ
  | [], _ => 0
  | f :: fs, x => f.eval x + sumCost fs x

def score (fs : List (Factor n)) (x : Assignment n) := min 4 (sumCost fs x)

def active (v : Fin n) (fs : List (Factor n)) := fs.filter (fun f => decide (v ∈ f.keys))
def outside (v : Fin n) (fs : List (Factor n)) := fs.filter (fun f => decide (v ∉ f.keys))

theorem split_sum (v : Fin n) (fs : List (Factor n)) (x : Assignment n) :
    sumCost fs x = sumCost (active v fs) x + sumCost (outside v fs) x := by
  induction fs with
  | nil => rfl
  | cons f fs ih =>
    by_cases h : v ∈ f.keys <;> simp [active,outside,sumCost,h] at ih ⊢ <;> omega

private theorem sum_local (fs : List (Factor n)) {x y : Assignment n}
    (h : ∀ f ∈ fs, ∀ i ∈ f.keys, x i = y i) : sumCost fs x = sumCost fs y := by
  induction fs with
  | nil => rfl
  | cons f fs ih =>
    rw [sumCost,sumCost,factor_local f (h _ List.mem_cons_self)]
    rw [ih (fun g hg => h g (List.mem_cons_of_mem _ hg))]

/-- Only neighboring variables of the pivot are materialized in this table. -/
def neighbors (v : Fin n) (bag : List (Factor n)) :=
  ((bag.flatMap Factor.keys).filter (fun i => i ≠ v)).dedup

def marginal (v : Fin n) (bag : List (Factor n)) (x : Assignment n) :=
  min (score bag (Function.update x v false)) (score bag (Function.update x v true))

private theorem marginal_local (v : Fin n) (bag : List (Factor n)) {x y : Assignment n}
    (h : ∀ i ∈ neighbors v bag, x i = y i) : marginal v bag x = marginal v bag y := by
  have same (b : Bool) : score bag (Function.update x v b) = score bag (Function.update y v b) := by
    unfold score
    congr 1
    apply sum_local
    intro f hf i hi
    by_cases eq : i = v
    · simp [eq]
    · have member : i ∈ neighbors v bag := by
        simp only [neighbors,List.mem_dedup,List.mem_filter,List.mem_flatMap,decide_eq_true_eq]
        exact ⟨⟨f,hf,hi⟩,eq⟩
      simp [Function.update_of_ne eq, h i member]
  rw [marginal,marginal,same false,same true]

def pivot (v : Fin n) (fs : List (Factor n)) : List (Factor n) :=
  let bag := active v fs
  if bag.isEmpty then fs else
    let s := neighbors v bag
    .table s (build (marginal v bag) s (fun _ => false)) :: outside v fs

theorem unchanged (v : Fin n) (fs : List (Factor n)) (x : Assignment n) (b : Bool) :
    sumCost (outside v fs) (Function.update x v b) = sumCost (outside v fs) x := by
  apply sum_local
  intro f hf i hi
  have hn : v ∉ f.keys := by simpa [outside] using (List.mem_filter.mp hf).2
  have different : i ≠ v := fun same => hn (same ▸ hi)
  exact Function.update_of_ne different _ _

/-- Exact one-variable minimization, under every fixed outside assignment. -/
theorem pivot_law (v : Fin n) (fs : List (Factor n)) (x : Assignment n) :
    score (pivot v fs) x =
      min (score fs (Function.update x v false)) (score fs (Function.update x v true)) := by
  have a := split_sum v fs (Function.update x v false)
  have b := split_sum v fs (Function.update x v true)
  rw [unchanged] at a b
  by_cases empty : (active v fs).isEmpty = true
  · have none := List.isEmpty_iff.mp empty
    have c := split_sum v fs x
    simp [none,sumCost] at a b c
    simp only [pivot,empty,if_true,score,a,b,c,min_self]
  · have entry : (build (marginal v (active v fs)) (neighbors v (active v fs))
          (fun _ => false)).lookup (neighbors v (active v fs)) x = marginal v (active v fs) x := by
      rw [lookup_build]
      exact marginal_local _ _ (fun i hi => by simp [fill,hi])
    simp only [pivot,if_neg empty,score,sumCost,Factor.eval,entry,marginal]
    omega

theorem input_cost (p : CNF n) (x : Assignment n) :
    score (p.map Factor.clause) x = min 4 (custoCNF p x) := by
  unfold score
  congr 1
  induction p with
  | nil => rfl
  | cons c p ih =>
    cases h : satisfeita c x <;> simp [sumCost,Factor.eval,custoCNF,h] at ih ⊢ <;> omega

def Table.cells : Table → ℕ
  | .leaf _ => 1
  | .node a b => a.cells + b.cells

theorem table_cells (g : Assignment n → ℕ) (s : List (Fin n)) (x : Assignment n) :
    (build g s x).cells = 2^s.length := by
  induction s generalizing x with
  | nil => rfl
  | cons i is ih =>
    simp only [build,Table.cells,ih,List.length_cons,pow_succ]
    omega

end GoalPNP.CappedFactors

#print axioms GoalPNP.CappedFactors.pivot_law
#print axioms GoalPNP.CappedFactors.input_cost
#print axioms GoalPNP.CappedFactors.table_cells
