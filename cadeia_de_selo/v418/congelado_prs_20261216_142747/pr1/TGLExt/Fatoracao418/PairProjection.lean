import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.List.FinRange

/-!
# Size of the exact CNF projection of an OR of pairs

The cost is the number of written clauses, including repeated clauses.
Negative literals are allowed. The lower bound applies to exact pointwise
equivalence on the original variables. An existential encoding and a direct
pair scan give contrasting upper bounds for two different tasks.
-/

set_option autoImplicit false
namespace TGLExt.PairProjection418

abbrev Clause (A : Type) := List (A × Bool)
abbrev CNF (A : Type) := List (Clause A)
abbrev Var (k : ℕ) := Fin k × Bool
abbrev Input (k : ℕ) := Var k → Bool

variable {k : ℕ} {A : Type}

/-- A sign bit true denotes a positive literal. -/
def hit (x : A → Bool) (C : Clause A) : Prop := ∃ p ∈ C, x p.1 = p.2

def sat (x : A → Bool) (f : CNF A) : Prop := ∀ C ∈ f, hit x C

def target (x : Input k) : Prop := ∃ i, x (i,false) = true ∧ x (i,true) = true

def boundary (u : Fin k → Bool) : Input k :=
  fun p => if p.2 then !(u p.1) else u p.1

def merge (x y : A → Bool) : A → Bool := fun i => x i || y i

theorem boundary_rejected (u : Fin k → Bool) : ¬ target (boundary u) := by
  rintro ⟨i,h₁,h₂⟩
  change u i = true at h₁
  change (!(u i)) = true at h₂
  simp [h₁] at h₂

theorem merge_hit (x y : A → Bool) (C : Clause A) (h : hit (merge x y) C) :
    hit x C ∨ hit y C := by
  obtain ⟨p,hp,e⟩ := h
  have side : x p.1 = p.2 ∨ y p.1 = p.2 := by
    by_cases hx : x p.1 = true
    · left
      simpa [merge, hx] using e
    · right
      simpa [merge, Bool.eq_false_iff.mpr hx] using e
  exact side.imp (fun a => ⟨p,hp,a⟩) (fun a => ⟨p,hp,a⟩)

theorem merge_accepted (u v : Fin k → Bool) (h : u ≠ v) :
    target (merge (boundary u) (boundary v)) := by
  have diff : ∃ i, u i ≠ v i := by
    by_contra! same
    exact h (funext same)
  obtain ⟨i,hi⟩ := diff
  refine ⟨i, ?_⟩
  change (u i || v i) = true ∧ ((!u i) || (!v i)) = true
  cases hu : u i <;> cases hv : v i <;> simp [hu,hv] at hi ⊢

/-- Any equivalent signed CNF on the original 2k variables needs 2^k clauses. -/
theorem auxiliary_free_lower (f : CNF (Var k)) (spec : ∀ x, sat x f ↔ target x) :
    2 ^ k ≤ f.length := by
  classical
  have reject (u : Fin k → Bool) : ∃ j : Fin f.length, ¬ hit (boundary u) (f.get j) := by
    by_contra! all
    apply boundary_rejected u
    apply (spec _).mp
    intro C hc
    obtain ⟨j,rfl⟩ := List.mem_iff_get.mp hc
    exact all j
  let key := fun u : Fin k → Bool => Classical.choose (reject u)
  have miss (u : Fin k → Bool) : ¬ hit (boundary u) (f.get (key u)) :=
    Classical.choose_spec (reject u)
  have inj : Function.Injective key := by
    intro u v eq
    by_contra ne
    have ok := (spec _).mpr (merge_accepted u v ne)
    have h := ok (f.get (key u)) (List.get_mem _ _)
    have h' := (merge_hit _ _ _ h).resolve_left (miss u)
    rw [eq] at h'
    exact miss v h'
  simpa [Fintype.card_fun, Fintype.card_bool] using Fintype.card_le_of_injective key inj

/-! The bound is attained by distributing the disjunction. -/

def choiceClause (u : Fin k → Bool) : Clause (Var k) :=
  (List.finRange k).map fun i => ((i,u i),true)

noncomputable def flat (k : ℕ) : CNF (Var k) :=
  (Finset.univ : Finset (Fin k → Bool)).toList.map choiceClause

theorem flat_size (k : ℕ) : (flat k).length = 2 ^ k := by
  simp [flat, Fintype.card_bool]

theorem flat_spec (x : Input k) : sat x (flat k) ↔ target x := by
  simp only [sat, flat, List.forall_mem_map, Finset.mem_toList, Finset.mem_univ, true_implies]
  simp only [hit, choiceClause, List.mem_map, List.mem_finRange, true_and]
  constructor
  · intro h
    obtain ⟨p,⟨i,rfl⟩,e⟩ := h (fun i => x (i,false))
    change x (i,x (i,false)) = true at e
    cases hi : x (i,false) with
    | false => rw [hi, hi] at e; contradiction
    | true => rw [hi] at e; exact ⟨i, hi, e⟩
  · rintro ⟨i,h₀,h₁⟩ u
    exact ⟨((i,u i),true), ⟨i,rfl⟩, by change x (i,u i) = true; cases u i <;> assumption⟩

/-! One existential selector per pair, with explicit clauses. -/

abbrev Lifted (k : ℕ) := Sum (Var k) (Fin k)
def assign (x : Input k) (z : Fin k → Bool) : Lifted k → Bool := Sum.elim x z

def selector (k : ℕ) : Clause (Lifted k) :=
  (List.finRange k).map fun i => (Sum.inr i,true)

def guard (s : Bool) (i : Fin k) : Clause (Lifted k) :=
  [(Sum.inr i,false),(Sum.inl (i,s),true)]

def named (k : ℕ) : CNF (Lifted k) :=
  selector k :: ((List.finRange k).map (guard false) ++ (List.finRange k).map (guard true))

theorem named_size (k : ℕ) : (named k).length = 2*k + 1 := by
  simp [named, Nat.two_mul]

theorem guard_literals (s : Bool) (is : List (Fin k)) :
    (is.map (guard s)).flatten.length = 2 * is.length := by
  induction is with
  | nil => rfl
  | cons i is ih =>
    rw [List.map_cons, List.flatten_cons, List.length_append, ih, List.length_cons]
    change 2 + 2 * is.length = 2 * (is.length + 1)
    omega

theorem named_literals (k : ℕ) : (named k).flatten.length = 5*k := by
  simp only [named, List.flatten_cons, List.length_append, List.flatten_append, guard_literals,
    selector, List.length_map, List.length_finRange]
  omega

theorem selector_hit (x : Input k) (z : Fin k → Bool) :
    hit (assign x z) (selector k) ↔ ∃ i, z i = true := by
  simp [hit, selector, List.mem_finRange, assign]

theorem guard_hit (x : Input k) (z : Fin k → Bool) (s : Bool) (i : Fin k) :
    hit (assign x z) (guard s i) ↔ (z i = true → x (i,s) = true) := by
  cases h : z i <;> simp [hit, guard, assign, h]

theorem named_spec (x : Input k) (z : Fin k → Bool) :
    sat (assign x z) (named k) ↔
    (∃ i, z i = true) ∧ (∀ i, z i = true → x (i,false) = true) ∧
      (∀ i, z i = true → x (i,true) = true) := by
  simp only [sat, named, List.forall_mem_cons, List.forall_mem_append, List.forall_mem_map,
    List.mem_finRange, true_implies, selector_hit, guard_hit]

theorem existential_bridge (x : Input k) :
    (∃ z, sat (assign x z) (named k)) ↔ target x := by
  constructor
  · rintro ⟨z,h⟩
    obtain ⟨⟨i,hi⟩,ha,hb⟩ := (named_spec x z).mp h
    exact ⟨i,ha i hi,hb i hi⟩
  · rintro ⟨i,ha,hb⟩
    refine ⟨fun j => x (j,false) && x (j,true), (named_spec _ _).mpr ?_⟩
    exact ⟨⟨i,by simp [ha,hb]⟩,fun _ h => (Bool.and_eq_true _ _ |>.mp h).1,
      fun _ h => (Bool.and_eq_true _ _ |>.mp h).2⟩

/-! A functional scan counts pair probes, without materializing either CNF. -/

def scan (x : Input k) : List (Fin k) → Bool × ℕ
  | [] => (false,0)
  | i :: is =>
    if x (i,false) && x (i,true) then (true,1)
    else let rest := scan x is; (rest.1,rest.2+1)

theorem scan_spec (x : Input k) (is : List (Fin k)) :
    ((scan x is).1 = true ↔ ∃ i ∈ is, x (i,false) = true ∧ x (i,true) = true) ∧
    (scan x is).2 ≤ is.length := by
  induction is with
  | nil => simp [scan]
  | cons i is ih =>
    by_cases h : (x (i,false) && x (i,true)) = true
    · simp only [scan, if_pos h, List.length_cons]
      exact ⟨iff_of_true trivial ⟨i, List.mem_cons_self, (Bool.and_eq_true _ _).mp h⟩,
        Nat.succ_le_succ (Nat.zero_le _)⟩
    · simp only [scan, if_neg h, List.length_cons]
      refine ⟨?_, Nat.succ_le_succ ih.2⟩
      rw [ih.1]
      constructor
      · rintro ⟨j,hj,hx⟩
        exact ⟨j,List.mem_cons_of_mem _ hj,hx⟩
      · rintro ⟨j,hj,hx⟩
        rcases List.mem_cons.mp hj with rfl | mem
        · exact (h ((Bool.and_eq_true _ _).mpr hx)).elim
        · exact ⟨j,mem,hx⟩

theorem decide_pairs (x : Input k) :
    ((scan x (List.finRange k)).1 = true ↔ target x) ∧
    (scan x (List.finRange k)).2 ≤ k := by
  simpa only [List.mem_finRange, true_and, List.length_finRange, target] using
    scan_spec x (List.finRange k)

end TGLExt.PairProjection418

#print axioms TGLExt.PairProjection418.boundary_rejected
#print axioms TGLExt.PairProjection418.merge_hit
#print axioms TGLExt.PairProjection418.merge_accepted
#print axioms TGLExt.PairProjection418.auxiliary_free_lower
#print axioms TGLExt.PairProjection418.flat_size
#print axioms TGLExt.PairProjection418.flat_spec
#print axioms TGLExt.PairProjection418.named_size
#print axioms TGLExt.PairProjection418.guard_literals
#print axioms TGLExt.PairProjection418.named_literals
#print axioms TGLExt.PairProjection418.selector_hit
#print axioms TGLExt.PairProjection418.guard_hit
#print axioms TGLExt.PairProjection418.named_spec
#print axioms TGLExt.PairProjection418.existential_bridge
#print axioms TGLExt.PairProjection418.scan_spec
#print axioms TGLExt.PairProjection418.decide_pairs

