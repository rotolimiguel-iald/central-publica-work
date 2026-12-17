import TGLExt.Fecho418.Tetra
/-! Check four signed clauses before learning an XOR row. Sum the discovered
    equations by cancelling equal indices. Only an odd closed sum emits ⊥.
    This is one sufficient certificate, not an exhaustive Gaussian solver. -/
set_option autoImplicit false
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096
namespace ParityBridge418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoComoProjecao TGLExt.OFechoTruncado LocalPR418

structure Triple where
  i : ℕ
  j : ℕ
  k : ℕ
  rhs : Bool

def block (t : Triple) := vertex t.rhs t.i t.j t.k

def propose (c : Row) : Option Triple :=
  match c with
  | [(i,true),(j,true),(k,b)] => some ⟨i,j,k,b⟩
  | _ => none

def candidates : Formula → List Triple
  | [] => []
  | c :: f => match propose c with
    | none => candidates f
    | some t => t :: candidates f

def extract (f : Formula) : List Triple :=
  (candidates f).filter fun t => (block t).all fun c => f.contains c

def bitAt (w : List Bool) (i : ℕ) := w[i]?.getD false

def holds (w : List Bool) (t : Triple) : Prop :=
  ((bitAt w t.i ^^ bitAt w t.j) ^^ bitAt w t.k) = t.rhs

theorem extraction (w : List Bool) (f : Formula) (hw : verificaNaFita f w = true) :
    ∀ t ∈ extract f, holds w t := by
  intro t ht
  have hits := (List.mem_filter.mp ht).2
  have hv : verificaNaFita (block t) w = true := by
    apply (ver_sse _ _).mpr
    intro c hc
    exact (ver_sse _ _).mp hw c (List.contains_iff_mem.mp (List.all_eq_true.mp hits c hc))
  rw [block,vertex_read] at hv
  exact parity_bit _ _ _ _ hv

def toggle (x : ℕ) : List ℕ → List ℕ
  | [] => [x]
  | y::ys => if x = y then ys else y :: toggle x ys

def value (w : List Bool) : List ℕ → Bool
  | [] => false
  | y::ys => bitAt w y ^^ value w ys

theorem cancel_bit : ∀ a b : Bool, (a ^^ (a ^^ b)) = b := by decide
theorem commute_bit : ∀ a b c : Bool, (a ^^ (b ^^ c)) = (b ^^ (a ^^ c)) := by decide
theorem associate_bit : ∀ a b c d : Bool,
    (a ^^ (b ^^ (c ^^ d))) = (((a ^^ b) ^^ c) ^^ d) := by decide

theorem toggle_value (w : List Bool) (x : ℕ) (xs : List ℕ) :
    value w (toggle x xs) = (bitAt w x ^^ value w xs) := by
  induction xs with
  | nil => rfl
  | cons y ys ih =>
    rw [toggle,value]
    split
    · subst y
      exact (cancel_bit _ _).symm
    · rw [value,ih,commute_bit]

def support : List Triple → List ℕ
  | [] => []
  | t::ts => toggle t.i (toggle t.j (toggle t.k (support ts)))

def charge : List Triple → Bool
  | [] => false
  | t::ts => t.rhs ^^ charge ts

theorem sum_equations (w : List Bool) (ts : List Triple)
    (h : ∀ t ∈ ts, holds w t) : value w (support ts) = charge ts := by
  induction ts with
  | nil => rfl
  | cons t ts ih =>
    have ht := h t List.mem_cons_self
    unfold holds at ht
    have hs := ih (fun a ha => h a (List.mem_cons_of_mem _ ha))
    rw [support,charge,toggle_value,toggle_value,toggle_value,associate_bit,ht,hs]

def signal (f : Formula) : Bool :=
  let ts := extract f
  (support ts).isEmpty && charge ts

theorem signal_sound (f : Formula) (h : signal f = true) : ¬ satisfazivel f := by
  rintro ⟨w,hw⟩
  have hs := sum_equations _ _ (extraction w f hw)
  change ((support (extract f)).isEmpty && charge (extract f)) = true at h
  have h1 := Bool.and_eq_true_iff.mp h
  have h2 : support (extract f) = [] := by simpa using h1.1
  rw [h2,h1.2] at hs
  exact Bool.false_ne_true hs

/-- Stop the ordinary round as soon as the checked certificate closes. -/
def step (k n : ℕ) (f : Formula) : Formula :=
  if signal f then [] :: f else passoK k n f

def iterate (k n : ℕ) : ℕ → Formula → Formula
  | 0, f => f
  | t+1, f => step k n (iterate k n t f)

theorem step_models (k n : ℕ) (f : Formula) (w : List Bool) :
    verificaNaFita (step k n f) w = true ↔ verificaNaFita f w = true := by
  rw [step]
  split
  · rename_i h
    constructor
    · intro hc
      have hf := (ver_sse _ _).mp hc [] List.mem_cons_self
      exact False.elim (Bool.false_ne_true hf)
    · intro hw
      exact False.elim (signal_sound f h ⟨w,hw⟩)
  · exact o_passo_guarda_as_leituras k n f w

theorem iterate_models (k n t : ℕ) (f : Formula) (w : List Bool) :
    verificaNaFita (iterate k n t f) w = true ↔ verificaNaFita f w = true := by
  induction t with
  | zero => rfl
  | succ t ih => rw [iterate,step_models,ih]

theorem iterate_sound (k n t : ℕ) (f : Formula) (he : [] ∈ iterate k n t f) :
    ¬ satisfazivel f := by
  rintro ⟨w,hw⟩
  have hf := (ver_sse _ _).mp ((iterate_models k n t f w).mpr hw) [] he
  exact Bool.false_ne_true hf

theorem tetra_certificate : (extract (tetra true)).length = 4 ∧
    support (extract (tetra true)) = [] ∧ charge (extract (tetra true)) = true ∧
    signal (tetra true) = true ∧ signal (tetra false) = false := by decide

theorem strict_gain :
    ([] : Row) ∈ iterate 3 6 1 (tetra true) ∧
    (∀ t, ([] : Row) ∉ sucK 3 6 t (tetra true)) ∧
    (∀ t, ([] : Row) ∉ iterate 3 6 t (tetra false)) := by
  refine ⟨?_, exact_gap.2,fun t h => iterate_sound _ _ _ _ h tetra_sat⟩
  rw [iterate,iterate,step,if_pos tetra_certificate.2.2.2.1]
  exact List.mem_cons_self

/-- Counting unit: row comparison, index scan or list step. Every search
    reserves the entire corresponding list, even on a successful early stop. -/
def budget (f : Formula) : ℕ :=
  f.length + 4 * (candidates f).length * f.length +
  (extract f).length * (3 * (3 * (extract f).length + 1) + 1) + 1

theorem candidates_bound (f : Formula) : (candidates f).length ≤ f.length := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    cases h : propose c <;> simp only [candidates,h,List.length_cons] <;> omega

theorem budget_bound (f : Formula) : budget f ≤ 13*f.length^2 + 5*f.length + 1 := by
  have hc := candidates_bound f
  have ht : (extract f).length ≤ f.length :=
    (List.length_filter_le _ _).trans hc
  unfold budget
  calc
    _ ≤ f.length + 4 * f.length * f.length + f.length * (3 * (3 * f.length + 1) + 1) + 1 := by
      gcongr
    _ = _ := by ring

theorem toggle_length (i : ℕ) (xs : List ℕ) :
    (toggle i xs).length ≤ xs.length + 1 := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons j js ih =>
    rw [toggle]
    split <;> simp only [List.length_cons] <;> omega

theorem support_length (ts : List Triple) :
    (support ts).length ≤ 3 * ts.length := by
  induction ts with
  | nil => exact Nat.le_refl _
  | cons t ts ih =>
    rw [support,List.length_cons]
    have hi := toggle_length t.i (toggle t.j (toggle t.k (support ts)))
    have hj := toggle_length t.j (toggle t.k (support ts))
    have hk := toggle_length t.k (support ts)
    omega

theorem tetra_price : budget (tetra true) = 433 := by decide

end ParityBridge418

#print axioms ParityBridge418.extraction
#print axioms ParityBridge418.cancel_bit
#print axioms ParityBridge418.commute_bit
#print axioms ParityBridge418.associate_bit
#print axioms ParityBridge418.toggle_value
#print axioms ParityBridge418.sum_equations
#print axioms ParityBridge418.signal_sound
#print axioms ParityBridge418.step_models
#print axioms ParityBridge418.iterate_models
#print axioms ParityBridge418.iterate_sound
#print axioms ParityBridge418.tetra_certificate
#print axioms ParityBridge418.strict_gain
#print axioms ParityBridge418.candidates_bound
#print axioms ParityBridge418.budget_bound
#print axioms ParityBridge418.toggle_length
#print axioms ParityBridge418.support_length
#print axioms ParityBridge418.tetra_price
