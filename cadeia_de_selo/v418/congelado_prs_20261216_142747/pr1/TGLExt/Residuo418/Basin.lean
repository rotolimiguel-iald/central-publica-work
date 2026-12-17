import TGLExt.AFronteiraNaLinguaClassica
/- A spatial observation of a TM2 trace and its time multiplicity.
   The last halted configuration does not start a transition. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Basin418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open Finset
abbrev Formula := List (List (ℕ × Bool))
abbrev Solver := Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT
def lengthIn (f : Formula) := (codificaSoFormula f).length

def field (t : ℕ) (z : ℕ → ℕ) := (range t).image z
def visits (t : ℕ) (z : ℕ → ℕ) (a : ℕ) := ((range t).filter (fun k => z k = a)).card

theorem field_le (t : ℕ) (z : ℕ → ℕ) : (field t z).card ≤ t := by
  unfold field
  exact card_image_le.trans (by simp)

theorem visits_le (t : ℕ) (z : ℕ → ℕ) (a : ℕ) : visits t z a ≤ t := by
  exact (card_filter_le _ _).trans (by simp)

theorem time_mass (t : ℕ) (z : ℕ → ℕ) :
    (∑ a ∈ field t z, visits t z a) = t := by
  unfold visits
  simp only [Finset.card_filter]
  rw [sum_comm]
  calc
    _ = ∑ _k ∈ range t, (1 : ℕ) := by
      apply sum_congr rfl
      intro k hk
      have e : z k ∈ field t z := mem_image.mpr ⟨k,hk,rfl⟩
      simp [e]
    _ = t := by simp

theorem time_product (t : ℕ) (z : ℕ → ℕ) (b r : ℕ)
    (hb : (field t z).card ≤ b) (hr : ∀ a ∈ field t z, visits t z a ≤ r) :
    t ≤ b*r := by
  calc
    t = ∑ a ∈ field t z, visits t z a := (time_mass t z).symm
    _ ≤ ∑ _a ∈ field t z, r := sum_le_sum hr
    _ = (field t z).card * r := by simp
    _ ≤ b*r := Nat.mul_le_mul_right _ hb

theorem one_site (t : ℕ) :
    (field (t+1) (fun _ => 0)).card = 1 ∧ visits (t+1) (fun _ => 0) 0 = t+1 := by
  have e : field (t+1) (fun _ => 0) = {0} := by
    ext a
    have a0 : ∃ x : ℕ, x ≤ t := ⟨0,Nat.zero_le _⟩
    simp [field,a0]
    exact eq_comm
  simp [e,visits]

def ticks (h : Solver) (f : Formula) := (h.outputsFun f).toEvalsTo.steps

def trace (h : Solver) (f : Formula) (k : ℕ) : Option h.tm.Cfg :=
  (fun o : Option h.tm.Cfg => o.bind h.tm.step)^[k]
    (some (Turing.initList h.tm ((codificaSoFormula f).map h.inputAlphabet.invFun)))

theorem exact_end (h : Solver) (f : Formula) :
    trace h f (ticks h f) =
      some (Turing.haltList h.tm ((codificaSaida (decideSAT f)).map h.outputAlphabet.invFun)) :=
  (h.outputsFun f).toEvalsTo.evals_in_steps

theorem live (h : Solver) (f : Formula) (k : ℕ) (hk : k ≤ ticks h f) :
    ∃ c, trace h f k = some c := by
  cases e : trace h f k with
  | some c => exact ⟨_,rfl⟩
  | none =>
    have still (j : ℕ) : trace h f (k+j) = none := by
      induction j with
      | zero => exact e
      | succ j ih =>
        rw [Nat.add_succ,trace,Function.iterate_succ_apply']
        unfold trace at ih
        rw [ih]; rfl
    have a := still (ticks h f - k)
    rw [Nat.add_sub_of_le hk,exact_end] at a
    contradiction

abbrev Lens := ∀ h : Solver, Formula → h.tm.Cfg → ℕ

def position (lens : Lens) (h : Solver) (f : Formula) (k : ℕ) : ℕ :=
  ((trace h f k).map (lens h f)).getD 0

def inputHeight : Lens := fun h _ c => (c.stk h.tm.k₀).length

def boundedField (lens : Lens) : Prop :=
  ∃ (h : Solver) (p q : Polynomial ℕ), ∀ f : Formula,
    (field (ticks h f) (position lens h f)).card ≤ p.eval (lengthIn f) ∧
    ∀ a ∈ field (ticks h f) (position lens h f),
      visits (ticks h f) (position lens h f) a ≤ q.eval (lengthIn f)

theorem frontier_iff (lens : Lens) : AFronteira ↔ boundedField lens := by
  constructor
  · rintro ⟨h⟩
    let g := h.toTM2ComputableInTime
    refine ⟨g,h.time,h.time,?_⟩
    intro f
    have bound : ticks g f ≤ h.time.eval (lengthIn f) := (h.outputsFun f).steps_le_m
    exact ⟨(field_le _ _).trans bound, fun a _ => (visits_le _ _ a).trans bound⟩
  · rintro ⟨g,p,q,hg⟩
    refine ⟨⟨g.toTM2ComputableAux,p*q,fun f => ⟨(g.outputsFun f).toEvalsTo,?_⟩⟩⟩
    rw [Polynomial.eval_mul]
    exact time_product _ _ _ _ (hg f).1 (hg f).2

theorem height_iff : AFronteira ↔ boundedField inputHeight := frontier_iff _

def returns (t : ℕ) (z : ℕ → ℕ) := ∑ a ∈ field t z, (visits t z a - 1)

theorem first_and_returns (t : ℕ) (z : ℕ → ℕ) :
    t = (field t z).card + returns t z := by
  have each (a : ℕ) (ha : a ∈ field t z) : 0 < visits t z a := by
    obtain ⟨j,hj,rfl⟩ := mem_image.mp ha
    exact Finset.card_pos.mpr ⟨j,mem_filter.mpr ⟨hj,rfl⟩⟩
  calc
    t = ∑ a ∈ field t z, visits t z a := (time_mass _ _).symm
    _ = ∑ a ∈ field t z, (1 + (visits t z a - 1)) := by
      apply sum_congr rfl
      intro a ha
      have := each a ha
      omega
    _ = _ := by simp [sum_add_distrib,returns]

theorem injective_visits (t r : ℕ) (z ticket : ℕ → ℕ)
    (small : ∀ i < t, ticket i < r)
    (sep : ∀ i < t, ∀ j < t, z i = z j → ticket i = ticket j → i = j)
    (a : ℕ) : visits t z a ≤ r := by
  have h : visits t z a ≤ (range r).card := by
    unfold visits
    apply Finset.card_le_card_of_injOn ticket
    · intro i hi
      exact mem_range.mpr (small i (mem_range.mp (mem_filter.mp hi).1))
    · intro i hi j hj e
      exact sep i (mem_range.mp (mem_filter.mp hi).1) j (mem_range.mp (mem_filter.mp hj).1)
        ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm) e
  simpa using h

theorem local_ticket_suffices (lens : Lens) (g : Solver) (p q : Polynomial ℕ)
    (ticket : Formula → ℕ → ℕ)
    (space : ∀ f, (field (ticks g f) (position lens g f)).card ≤ p.eval (lengthIn f))
    (small : ∀ f, ∀ i < ticks g f, ticket f i < q.eval (lengthIn f))
    (sep : ∀ f, ∀ i < ticks g f, ∀ j < ticks g f, position lens g f i = position lens g f j →
      ticket f i = ticket f j → i = j) : AFronteira := by
  apply (frontier_iff lens).mpr
  exact ⟨g,p,q,fun f => ⟨space f,fun a _ => injective_visits _ _ _ _ (small f) (sep f) a⟩⟩

end Basin418

#print axioms Basin418.field_le
#print axioms Basin418.visits_le
#print axioms Basin418.time_mass
#print axioms Basin418.time_product
#print axioms Basin418.one_site
#print axioms Basin418.exact_end
#print axioms Basin418.live
#print axioms Basin418.frontier_iff
#print axioms Basin418.height_iff
#print axioms Basin418.first_and_returns
#print axioms Basin418.injective_visits
#print axioms Basin418.local_ticket_suffices
