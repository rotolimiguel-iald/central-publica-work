import TGLExt.AReleituraDoMerge
import TGLExt.ATetelestaiNaTM2

set_option autoImplicit false

namespace GoalPNP.SubsumingMerge

open TGLExt.TraducaoTuring TGLExt.AReleituraDoMerge IALD.LeitorDaFormula

variable {n : Nat}
local instance : DecidableEq (Literal n) := fun a b => by
  rcases a with ⟨i,s⟩; rcases b with ⟨j,t⟩
  exact decidable_of_iff (i=j ∧ s=t) (by simp)

/-- A short-circuiting scan, charging each predicate invocation plus its nested work. -/
def scan {α : Type} (stop : Bool) (test : α → Bool × Nat) : List α → Bool × Nat
  | [] => (!stop,0)
  | a::as =>
    let hit := test a
    if hit.1 = stop then (stop,hit.2+1) else
      let rest := scan stop test as
      (rest.1,hit.2+1+rest.2)

private theorem scan_view {α : Type} (stop : Bool) (t : α → Bool × Nat) (l : List α) :
    (scan stop t l).1 =
      if stop then l.any (fun a => (t a).1) else l.all (fun a => (t a).1) := by
  induction l with
  | nil => cases stop <;> rfl
  | cons a l ih => cases stop <;> cases h : (t a).1 <;> simp [scan,h,ih]

private theorem scan_cons_cost {α : Type} (stop : Bool) (t : α → Bool × Nat) (a : α) (l : List α) :
    (scan stop t (a::l)).2 ≤ (t a).2+1+(scan stop t l).2 := by
  simp only [scan]; split <;> simp

def member (l : Literal n) := scan true (fun k : Literal n => (decide (l=k),0))
def subsumes (c d : Clausula n) := scan false (fun l => member l d) c
def covered (p : CNF n) (c : Clausula n) := scan true (fun a => subsumes a c) p
def impliesBySubsumption (p q : CNF n) := scan false (covered p) q

def mass : CNF n → Nat
  | [] => 0
  | c::p => c.length+1+mass p

private theorem member_cost (l : Literal n) (c : Clausula n) : (member l c).2 ≤ c.length := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons a c ih =>
    have h := scan_cons_cost true (fun k : Literal n => (decide (l=k),0)) a c
    change (member l (a::c)).2 ≤ 0+1+(member l c).2 at h
    simp only [List.length_cons]; omega

private theorem subsumes_cost (c d : Clausula n) :
    (subsumes c d).2 ≤ c.length*(d.length+1) := by
  induction c with
  | nil => simp [subsumes,scan]
  | cons l c ih =>
    have h := scan_cons_cost false (fun k => member k d) l c
    have m := member_cost l d
    change (subsumes (l::c) d).2 ≤ (member l d).2+1+(subsumes c d).2 at h
    simp only [List.length_cons, Nat.add_mul, Nat.one_mul]; omega

private theorem covered_cost (p : CNF n) (d : Clausula n) :
    (covered p d).2 ≤ mass p*(d.length+1) := by
  induction p with
  | nil => simp [covered,scan,mass]
  | cons a p ih =>
    have h := scan_cons_cost true (fun k => subsumes k d) a p
    change (covered (a::p) d).2 ≤ (subsumes a d).2+1+(covered p d).2 at h
    have m := subsumes_cost a d
    simp only [mass,Nat.add_mul,Nat.one_mul]; omega

/-- The bound charges all levels of the nested searches, including literal comparisons. -/
theorem comparison_cost (p q : CNF n) :
    (impliesBySubsumption p q).2 ≤ (mass p+1)*mass q := by
  induction q with
  | nil => simp [impliesBySubsumption,scan,mass]
  | cons d q ih =>
    have h := scan_cons_cost false (covered p) d q
    change (impliesBySubsumption p (d::q)).2 ≤ (covered p d).2+1+(impliesBySubsumption p q).2 at h
    have m := covered_cost p d
    simp only [mass,Nat.mul_add,Nat.add_mul,Nat.one_mul,Nat.mul_one] at *
    omega

private theorem implication_test (p q : CNF n) :
    (impliesBySubsumption p q).1 = true ↔ ∀ c ∈ q, ∃ a ∈ p, ∀ l ∈ a, l ∈ c := by
  simp [impliesBySubsumption,covered,subsumes,member,scan_view,List.all_eq_true,List.any_eq_true]

private theorem implication_sound (p q : CNF n) (x : Fin n → Bool)
    (h : (impliesBySubsumption p q).1 = true) (accepted : passes p x = true) :
    passes q x = true := by
  apply List.all_eq_true.mpr
  intro c hc
  obtain ⟨a,ha,sub⟩ := (implication_test p q).mp h c hc
  obtain ⟨l,hl,v⟩ := List.any_eq_true.mp (List.all_eq_true.mp accepted a ha)
  exact List.any_eq_true.mpr ⟨l,sub l hl,v⟩

def shared (p q : CNF n) := p.filter (fun c => decide (c ∈ q))
def difference (p q : CNF n) := p.filter (fun c => decide (c ∉ q))

/-- A shared clause is emitted once per left occurrence, outside the Cartesian product. -/
def factor (p q : CNF n) :=
  shared p q ++ merge (difference p q,difference q p)

private theorem factored_read (p q : CNF n) (x : Fin n → Bool) :
    passes (factor p q) x = (passes p x || passes q x) := by
  have h : passes (factor p q) x =
      (passes (shared p q) x && (passes (difference p q) x || passes (difference q p) x)) := by
    change List.all (_ ++ _) _ = _
    rw [List.all_append]
    change (passes (shared p q) x && passes (merge (difference p q,difference q p)) x) = _
    rw [merge_spec]
  rw [h]
  apply Bool.eq_iff_iff.mpr
  simp only [Bool.and_eq_true, Bool.or_eq_true,passes,List.all_eq_true,shared,difference,
    List.mem_filter,decide_eq_true_eq]
  grind

/-- The second component counts pairs actually expanded into resolvent clauses. -/
def assemble (p q : CNF n) : CNF n × Nat :=
  if (impliesBySubsumption p q).1 then (q,0)
  else if (impliesBySubsumption q p).1 then (p,0)
  else (factor p q,(difference p q).length*(difference q p).length)

theorem assemble_read (p q : CNF n) (x : Fin n → Bool) :
    passes (assemble p q).1 x = (passes p x || passes q x) := by
  simp only [assemble]; split
  · next h =>
      have yes := implication_sound p q x h
      cases a : passes p x <;> cases b : passes q x <;> simp_all
  · split
    · next h =>
        have yes := implication_sound q p x h
        cases a : passes p x <;> cases b : passes q x <;> simp_all
    · exact factored_read p q x

theorem generated_pairs (p q : CNF n) :
    (assemble p q).2 ≤ (difference p q).length*(difference q p).length := by
  unfold assemble
  split
  · exact Nat.zero_le _
  · split
    · exact Nat.zero_le _
    · exact le_rfl

theorem factor_size (p q : CNF n) :
    (factor p q).length = (shared p q).length +
      (difference p q).length*(difference q p).length := by
  rw [factor,List.length_append,merge_size]

theorem empty_branch_skips_pairs (p q : CNF n) (h : [] ∈ p ∨ [] ∈ q) : (assemble p q).2 = 0 := by
  have suff (a b : CNF n) (bad : [] ∈ a) : (impliesBySubsumption a b).1 = true :=
    (implication_test _ _).mpr (fun _ _ => ⟨[],bad,by simp⟩)
  rcases h with h|h
  · simp [assemble, suff p q h]
  · simp [assemble,suff q p h]; split <;> rfl

def project (f : CNF (n+1)) : CNF n :=
  let pair := summarize f
  (assemble pair.1 pair.2).1

theorem project_read (f : CNF (n+1)) (x : Fin n → Bool) :
    passes (project f) x = passes (eliminateIALD f) x :=
  (assemble_read _ _ _).trans (mergeIALD_spec _ _).symm

private theorem extend_mem (b : Bool) (d : Clausula n) (a : Clausula (n+1)) (s : Summary n) :
    d ∈ branch b (update s a) ↔ d ∈ branch b s ∨ restrictClause b a = some d := by
  cases b <;> simp only [branch,update,extendBranch,Bool.false_eq_true,if_false,if_true] <;>
    split <;> simp_all [eq_comm,or_comm]

private theorem collect_mem (b : Bool) (d : Clausula n) (f : CNF (n+1)) (s : Summary n) :
    d ∈ branch b (f.foldl update s) ↔
      d ∈ branch b s ∨ ∃ a ∈ f, restrictClause b a = some d := by
  induction f generalizing s with
  | nil => simp
  | cons a f ih =>
    simp only [List.foldl_cons,ih,extend_mem,List.mem_cons]
    grind

/-- A unit on the actual pivot forces one arm before any pair is built. -/
theorem forced_pivot (f : CNF (n+1)) (sign : Bool) (h : [⟨0,sign⟩] ∈ f) :
    (assemble (summarize f).1 (summarize f).2).2 = 0 := by
  have empty : [] ∈ branch (!sign) (summarize f) := by
    apply (collect_mem _ _ f ([],[])).mpr
    exact Or.inr ⟨_,h,by cases sign <;> rfl⟩
  apply empty_branch_skips_pairs
  cases sign
  · exact Or.inr empty
  · exact Or.inl empty

def solve : (n : Nat) → CNF n → Bool
  | 0,f => passes f Fin.elim0
  | n+1,f => solve n (project f)

theorem solver_eq (n : Nat) (f : CNF n) : solve n f = solveIALD n f := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change solve n (project f) = solveIALD n (eliminateIALD f)
    rw [ih]
    apply Bool.eq_iff_iff.mpr
    simp only [solveIALD_spec,sat_iff,project_read]

open TGLExt.PonteCookLevin TGLExt.ATetelestaiNaTM2 TGLExt.AFronteiraNaLinguaClassica

def decideRaw (f : FormulaCrua) : Bool := solve (nomesDaFita f) (paraCNF f)

theorem raw_output (f : FormulaCrua) : decideRaw f = decideSAT f := by
  exact (solver_eq _ _).trans (congrFun leitorTetelestai_eq_decideSAT f)

end GoalPNP.SubsumingMerge

#print axioms GoalPNP.SubsumingMerge.comparison_cost
#print axioms GoalPNP.SubsumingMerge.assemble_read
#print axioms GoalPNP.SubsumingMerge.generated_pairs
#print axioms GoalPNP.SubsumingMerge.factor_size
#print axioms GoalPNP.SubsumingMerge.empty_branch_skips_pairs
#print axioms GoalPNP.SubsumingMerge.forced_pivot
#print axioms GoalPNP.SubsumingMerge.project_read
#print axioms GoalPNP.SubsumingMerge.solver_eq
#print axioms GoalPNP.SubsumingMerge.raw_output
