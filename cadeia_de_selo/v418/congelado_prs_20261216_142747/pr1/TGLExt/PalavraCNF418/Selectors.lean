import TGLExt.PalavraCNF418.Budget
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
/- An input with one selector for each pair.  All surviving continuations
   have to be right.  Only the variables of the cut are free in the result. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Word418
open Exist418 Basin418

def selectors (n : Nat) : Formula :=
  (List.ofFn fun i : Fin n => (2*n+i.val,true)) ::
  ((List.ofFn fun i : Fin n => [(2*n+i.val,false),(i.val,true)]) ++
   (List.ofFn fun i : Fin n => [(2*n+i.val,false),(n+i.val,true)]))

def combine (n : Nat) (x y : Word) : Word :=
  fun j => if j < 2*n then x j else y (j-2*n)

def probe (n : Nat) (x : Word) (j : Nat) := x j && x (n+j)
def accepts (n : Nat) (x : Word) := ∃ i : Fin n, probe n x i.val = true

theorem input_size (n : Nat) : (selectors n).length = 2*n+1 := by
  simp [selectors]; omega

theorem selector_semantics (n : Nat) (x y : Word) :
    model (selectors n) (combine n x y) ↔
    (∃ i : Fin n, y i.val = true) ∧
    (∀ i : Fin n, y i.val = true → x i.val = true) ∧
    (∀ i : Fin n, y i.val = true → x (n+i.val) = true) := by
  have a (i : Fin n) : combine n x y i.val = x i.val := if_pos (by omega)
  have b (i : Fin n) : combine n x y (n+i.val) = x (n+i.val) := if_pos (by omega)
  have c (i : Fin n) : combine n x y (2*n+i.val) = y i.val := by
    simp [combine]
  have d (p q : Bool) : (p = false ∨ q = true) ↔ (p = true → q = true) := by
    cases p <;> simp
  have allF (l : Fin n → Clause) :
      model (List.ofFn l) (combine n x y) ↔ ∀ i, litOK (combine n x y) (l i) = true := by
    constructor
    · intro h i
      exact h _ (List.mem_ofFn.mpr ⟨i,rfl⟩)
    · intro h t ht
      obtain ⟨i,rfl⟩ := List.mem_ofFn.mp ht
      exact h i
  have splitF (t : Clause) (u v : Formula) :
      model (t::(u++v)) (combine n x y) ↔ litOK (combine n x y) t = true ∧
      model u (combine n x y) ∧ model v (combine n x y) := by
    simp only [model,List.forall_mem_cons,List.forall_mem_append]
  rw [selectors,splitF,allF,allF]
  have first : litOK (combine n x y) (List.ofFn fun i : Fin n => (2*n+i.val,true)) = true ↔
      ∃ i : Fin n, y i.val = true := by
    constructor
    · intro h
      obtain ⟨_,m,t⟩ := List.any_eq_true.mp h
      obtain ⟨i,rfl⟩ := List.mem_ofFn.mp m
      exact ⟨i,by simpa [c] using t⟩
    · rintro ⟨i,t⟩
      exact List.any_eq_true.mpr ⟨(2*n+i.val,true),List.mem_ofFn.mpr ⟨i,rfl⟩,by simp [c,t]⟩
  rw [first]
  simp [litOK,a,b,c,d]

theorem restore_selectors (n : Nat) (x : Word) :
    model (selectors n) (combine n x (probe n x)) ↔ accepts n x := by
  rw [selector_semantics]
  exact ⟨fun t => t.1, fun h => ⟨h,fun _ e => (Bool.and_eq_true_iff.mp e).1,
    fun _ e => (Bool.and_eq_true_iff.mp e).2⟩⟩

theorem exact_projection (n : Nat) (x : Word) :
    (∃ y, model (selectors n) (combine n x y)) ↔ accepts n x := by
  constructor
  · rintro ⟨y,h⟩
    obtain ⟨⟨i,e⟩,a,b⟩ := (selector_semantics n x y).mp h
    exact ⟨i,Bool.and_eq_true_iff.mpr ⟨a i e,b i e⟩⟩
  · exact fun h => ⟨_,(restore_selectors n x).mpr h⟩

def blocker {n : Nat} (z : Fin n → Bool) : Word := fun j =>
  if h : j < n then z ⟨j,h⟩
  else if t : j-n < n then !(z ⟨j-n,t⟩) else false

def unionAt (x y : Word) : Word := fun j => x j || y j

theorem blocked {n : Nat} (z : Fin n → Bool) (i : Fin n) :
    blocker z i.val = z i ∧ blocker z (n+i.val) = !z i := by
  simp [blocker,i.isLt]

theorem rejects {n : Nat} (z : Fin n → Bool) : ¬ accepts n (blocker z) := by
  rintro ⟨i,h⟩
  rw [probe,(blocked z i).1,(blocked z i).2] at h
  cases e : z i <;> simp [e] at h

theorem union_separates {n : Nat} (z w : Fin n → Bool)
    (h : ¬ accepts n (unionAt (blocker z) (blocker w))) : z = w := by
  funext i
  by_contra ne
  apply h
  refine ⟨i,?_⟩
  simp only [probe,unionAt,(blocked z i).1,(blocked w i).1,(blocked z i).2,(blocked w i).2]
  cases u : z i <;> cases v : w i <;> simp_all

theorem same_rejection (x y : Word) (c : Clause)
    (a : litOK x c ≠ true) (b : litOK y c ≠ true) :
    litOK (unionAt x y) c ≠ true := by
  intro h
  obtain ⟨p,m,t⟩ := List.any_eq_true.mp h
  have ne (s : Word) (r : litOK s c ≠ true) : s p.1 ≠ p.2 := by
    intro e
    exact r (List.any_eq_true.mpr ⟨p,m,beq_iff_eq.mpr e⟩)
  have l := ne x a
  have r := ne y b
  simp only [unionAt,beq_iff_eq] at t
  cases q : p.2 <;> cases u : x p.1 <;> cases v : y p.1 <;> simp_all

theorem projection_lower (n : Nat) (f : Formula)
    (hf : ∀ x, model f x ↔ ∃ y, model (selectors n) (combine n x y)) :
    2^n ≤ f.length := by
  classical
  have eqv (x : Word) := (hf x).trans (exact_projection n x)
  have bad (z : Fin n → Bool) : ∃ i : Fin f.length, litOK (blocker z) (f.get i) ≠ true := by
    by_contra h
    apply rejects z
    apply (eqv _).mp
    intro c hc
    obtain ⟨i,hi⟩ := List.mem_iff_get.mp hc
    rw [← hi]
    exact Classical.byContradiction (fun ne => h ⟨i,ne⟩)
  choose g hg using bad
  have inj : Function.Injective g := by
    intro z w e
    apply union_separates
    intro h
    have a := hg z
    rw [e] at a
    exact same_rejection _ _ _ a (hg w) ((eqv _).mpr h _ (List.get_mem _ _))
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective _ inj

end Word418
#print axioms Word418.input_size
#print axioms Word418.selector_semantics
#print axioms Word418.restore_selectors
#print axioms Word418.exact_projection
#print axioms Word418.blocked
#print axioms Word418.rejects
#print axioms Word418.union_separates
#print axioms Word418.same_rejection
#print axioms Word418.projection_lower
