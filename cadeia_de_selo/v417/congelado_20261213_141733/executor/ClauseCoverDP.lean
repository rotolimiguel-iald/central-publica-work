import UnaryColumns
import ClauseContinuation
import Mathlib.Data.Fintype.Powerset

set_option autoImplicit false
namespace GoalPNP.ClauseCoverDP

open TGLExt.PonteCookLevin ClauseContinuation

abbrev Mask (m : ℕ) := Finset (Fin m)
abbrev Frontier (m : ℕ) := Finset (Mask m)
abbrev peel := UnaryColumns.peel
abbrev peelClause := UnaryColumns.peelClause
abbrev hits := UnaryColumns.hits
variable {m : ℕ}

def row (p : FormulaCrua) (i : Fin m) : Clause := p[i.val]?.getD []
def present (m : ℕ) (p : FormulaCrua) : Mask m := Finset.univ.filter (fun i => i.val < p.length)
def initial (m : ℕ) (p : FormulaCrua) : Frontier m := {present m p}

/-- Histories with the same remaining clauses have a common successor. -/
def advance (f : Frontier m) (hf ht : Mask m) : Frontier m :=
  f.image (· \ hf) ∪ f.image (· \ ht)

theorem mem_advance (f : Frontier m) (hf ht z : Mask m) :
    z ∈ advance f hf ht ↔ ∃ s ∈ f, ∃ b : Bool, z = s \ (if b then ht else hf) := by
  simp only [advance,Finset.mem_union,Finset.mem_image]
  constructor
  · rintro (⟨s,hs,rfl⟩ | ⟨s,hs,rfl⟩)
    · exact ⟨s,hs,false,rfl⟩
    · exact ⟨s,hs,true,rfl⟩
  · rintro ⟨s,hs,b,rfl⟩
    cases b
    · exact .inl ⟨s,hs,rfl⟩
    · exact .inr ⟨s,hs,rfl⟩

private theorem mem_peelClause (c : Clause) (i : ℕ) (b : Bool) :
    (i,b) ∈ peelClause c ↔ (i+1,b) ∈ c := by
  rw [peelClause,UnaryColumns.peelClause,List.mem_filterMap]
  constructor
  · rintro ⟨⟨j,s⟩, h, he⟩
    cases j with
    | zero => cases he
    | succ j => cases he; exact h
  · intro h; exact ⟨(i+1,b),h,rfl⟩

private theorem peel_row (p : FormulaCrua) (i : Fin m) :
    row (peel p) i = peelClause (row p i) := by
  simp only [row,peel,UnaryColumns.peel,List.getElem?_map]
  cases p[i.val]? <;> rfl

private def prepend (b : Bool) (x : Assignment) : Assignment
  | 0 => b
  | i+1 => x i

private theorem read_row (p : FormulaCrua) (i : Fin m) (b : Bool) (x : Assignment) :
    holds (prepend b x) (row p i) ↔ i ∈ hits m p b ∨ holds x (row (peel p) i) := by
  rw [peel_row,UnaryColumns.mem_hits]
  constructor
  · rintro ⟨⟨j,s⟩,member,value⟩
    cases j with
    | zero =>
      change b = s at value
      exact .inl (value.symm ▸ member)
    | succ j =>
      exact .inr ⟨(j,s),(mem_peelClause _ _ _).mpr member,value⟩
  · rintro (hit | ⟨⟨j,s⟩,member,value⟩)
    · exact ⟨(0,b),hit,rfl⟩
    · exact ⟨(j+1,s),(mem_peelClause _ _ _).mp member,value⟩

/-- A mask is the exact collection of failed clauses for one history and assignment. -/
def Outcome (p : FormulaCrua) (f : Frontier m) (z : Mask m) : Prop :=
  ∃ s ∈ f, ∃ x : Assignment, ∀ i, i ∈ z ↔ i ∈ s ∧ ¬ holds x (row p i)

theorem step_outcome (p : FormulaCrua) (f : Frontier m) (z : Mask m) :
    Outcome (peel p) (advance f (hits m p false) (hits m p true)) z ↔ Outcome p f z := by
  constructor
  · rintro ⟨t,ht,x,hz⟩
    obtain ⟨s,hs,b,rfl⟩ := (mem_advance ..).mp ht
    refine ⟨s,hs,prepend b x,fun i => ?_⟩
    rw [hz,Finset.mem_sdiff,read_row]
    cases b <;> simp only [Bool.false_eq_true,↓reduceIte,not_or] <;> tauto
  · rintro ⟨s,hs,x,hz⟩
    let b := x 0
    let y : Assignment := fun j => x (j+1)
    have restore : prepend b y = x := by funext j; cases j <;> rfl
    let t := s \ (if b then hits m p true else hits m p false)
    refine ⟨t,(mem_advance ..).mpr ⟨s,hs,b,rfl⟩,y,fun i => ?_⟩
    rw [hz,←restore,read_row]
    change (_ ∧ ¬ (_ ∨ _)) ↔ (_ ∈ s \ _ ∧ _)
    rw [Finset.mem_sdiff]
    cases b <;> simp only [Bool.false_eq_true,↓reduceIte,not_or] <;> tauto

def Viable (p : FormulaCrua) (f : Frontier m) : Prop := Outcome p f ∅

theorem step_iff (p : FormulaCrua) (f : Frontier m) :
    Viable (peel p) (advance f (hits m p false) (hits m p true)) ↔ Viable p f :=
  step_outcome p f ∅

theorem viable_models (p : FormulaCrua) (f : Frontier m) :
    Viable p f ↔ ∃ s ∈ f, ∃ x : Assignment, ∀ i ∈ s, holds x (row p i) := by
  constructor
  · rintro ⟨s,hs,x,h⟩
    refine ⟨s,hs,x,fun i hi => ?_⟩
    by_contra bad
    exact Finset.notMem_empty i ((h i).mpr ⟨hi,bad⟩)
  · rintro ⟨s,hs,x,h⟩
    exact ⟨s,hs,x,fun i => by simp only [Finset.notMem_empty,false_iff,not_and]; exact fun hi hn => hn (h i hi)⟩

theorem initial_iff (p : FormulaCrua) (cap : p.length ≤ m) :
    Viable p (initial m p) ↔ SATcru p := by
  rw [viable_models]
  simp only [initial,Finset.mem_singleton,exists_eq_left]
  constructor
  · rintro ⟨x,h⟩
    refine ⟨x,fun c hc => ?_⟩
    obtain ⟨j,hj,rfl⟩ := List.mem_iff_getElem.mp hc
    let i : Fin m := ⟨j,lt_of_lt_of_le hj cap⟩
    have hh := h i (by simpa [present,i] using hj)
    simpa [holds,row,i,List.getElem?_eq_getElem hj] using hh
  · rintro ⟨x,h⟩
    refine ⟨x, fun i hi => ?_⟩
    have hj : i.val < p.length := by simpa [present] using hi
    simpa [holds,row,List.getElem?_eq_getElem hj] using h p[i.val] (List.getElem_mem hj)

theorem terminal_outcome (p : FormulaCrua) (f : Frontier m) (z : Mask m)
    (empty : ∀ c ∈ p, c = []) : Outcome p f z ↔ z ∈ f := by
  have hrow (i : Fin m) : row p i = [] := by
    unfold row
    cases he : p[i.val]? with
    | none => rfl
    | some c => exact empty c (List.mem_of_getElem? he)
  constructor
  · rintro ⟨s,hs,x,h⟩
    have eq : z = s := by ext i; simpa [hrow,holds] using h i
    exact eq ▸ hs
  · intro hz
    exact ⟨z,hz,fun _ => false,fun i => by simp [hrow,holds]⟩

theorem terminal_iff (p : FormulaCrua) (f : Frontier m) (empty : ∀ c ∈ p, c = []) :
    Viable p f ↔ ∅ ∈ f := terminal_outcome p f ∅ empty

theorem frontier_size (f : Frontier m) : f.card ≤ 2^m := by
  simpa using Finset.card_le_univ f

end GoalPNP.ClauseCoverDP

#print axioms GoalPNP.ClauseCoverDP.mem_advance
#print axioms GoalPNP.ClauseCoverDP.step_outcome
#print axioms GoalPNP.ClauseCoverDP.step_iff
#print axioms GoalPNP.ClauseCoverDP.initial_iff
#print axioms GoalPNP.ClauseCoverDP.terminal_outcome
#print axioms GoalPNP.ClauseCoverDP.terminal_iff
#print axioms GoalPNP.ClauseCoverDP.frontier_size
