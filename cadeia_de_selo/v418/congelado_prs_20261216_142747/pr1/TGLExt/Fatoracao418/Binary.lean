import TGLExt.Fatoracao418.Eliminate
/-! The full reader and its polynomial row budget for every binary CNF.
    A positive and a negative incidence leave at most one literal per side.
    Short and empty clauses and repeated literals are allowed. -/
set_option autoImplicit false
set_option maxHeartbeats 1200000
namespace Factored418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open PaidCut418

def Binary (f : Fm) := ∀ c ∈ f, c.length ≤ 2

theorem shift_length (c : Cl) : (fixaC c).length ≤ c.length := by
  induction c with
  | nil => exact le_rfl
  | cons p c ih =>
    rcases p with ⟨_|i,b⟩ <;> simp only [fixaC,List.length_cons] <;> omega

theorem drop_length (b : Bool) (c : Cl) (h : hit b c = true) :
    (fixaC c).length < c.length := by
  induction c with
  | nil => contradiction
  | cons p c ih =>
    rcases p with ⟨_|i,s⟩
    · exact Nat.lt_succ_of_le (shift_length c)
    · have ht : hit b c = true := by simpa [hit] using h
      have hh := ih ht
      simp only [fixaC,List.length_cons]
      omega

theorem short_side (f : Fm) (h : Binary f) (b : Bool) (c : Cl) (hc : c ∈ side b f) :
    c.length ≤ 1 := by
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hc
  have hh := List.mem_filter.mp ha
  have hw := h a hh.1
  have ht := hh.2
  rw [Bool.and_eq_true,touched,Bool.or_eq_true] at ht
  rcases ht.1 with ha|ha
  · have := drop_length true a ha
    omega
  · have := drop_length false a ha
    omega

theorem binary_closed (f : Fm) (h : Binary f) : Binary (project f) := by
  intro c hc
  rw [project,List.mem_dedup,rows,List.mem_append] at hc
  rcases hc with hk | hx
  · obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hk
    exact (shift_length a).trans (h _ (List.mem_filter.mp ha).1)
  obtain ⟨a,ha,hm⟩ := List.mem_flatMap.mp hx
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hm
  apply (List.dedup_sublist _).length_le.trans
  rw [List.length_append]
  exact Nat.add_le_add (short_side f h true a ha) (short_side f h false b hb)

def letters (n : ℕ) : Cl := (List.range n).flatMap fun i => [(i,true),(i,false)]
def book (n : ℕ) : Fm :=
  [] :: (letters n).flatMap fun a => [a] :: (letters n).map (fun b => [a,b])

theorem letters_length (n : ℕ) : (letters n).length = 2*n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    unfold letters at *
    rw [List.range_succ, List.flatMap_append,List.length_append,ih]
    simp [Nat.mul_succ]

theorem letters_cover (n : ℕ) (p : ℕ × Bool) (h : p.1 < n) : p ∈ letters n := by
  refine List.mem_flatMap.mpr ⟨p.1,List.mem_range.mpr h,?_⟩
  rcases p with ⟨i,_|_⟩ <;> simp

theorem book_length (n : ℕ) : (book n).length = 1 + 2*n*(2*n+1) := by
  have aux (u : Cl) :
      (u.flatMap fun a => [a] :: (letters n).map (fun b => [a,b])).length =
        u.length * ((letters n).length+1) := by
    induction u with
    | nil => simp
    | cons a u ih =>
      rw [List.flatMap_cons,List.length_append,ih,List.length_cons,
        List.length_map,List.length_cons,Nat.add_mul,one_mul,add_comm]
  unfold book
  rw [List.length_cons,aux,letters_length,add_comm]

theorem book_covers (n : ℕ) (f : Fm) (hf : Binary f) (hn : Bounded n f) : f ⊆ book n := by
  intro c hc
  have hc' := hf c hc
  have hm := hn c hc
  cases c with
  | nil => exact List.mem_cons_self
  | cons a c =>
    apply List.mem_cons_of_mem
    apply List.mem_flatMap.mpr
    refine ⟨a,letters_cover n a (hm a List.mem_cons_self),?_⟩
    cases c with
    | nil => exact List.mem_cons_self
    | cons b c =>
      have he : c = [] := by simpa using hc'
      subst c
      exact List.mem_cons_of_mem _ (List.mem_map.mpr
        ⟨b,letters_cover n b (hm b (by simp)),rfl⟩)

theorem short_projection (n : ℕ) (f : Fm) (hf : Binary f) (hn : Bounded (n+1) f) :
    (project f).length ≤ 1+2*n*(2*n+1) := by
  rw [← book_length]
  have sub := book_covers n _ (binary_closed f hf) (lowers n f hn)
  exact ((List.nodup_dedup _).subperm sub).length_le

def perRound (m : ℕ) := m + (m + m*m) + (m + m*m)^2

theorem step_bound (m : ℕ) (f : Fm) (hm : f.length ≤ m) :
    work f ≤ perRound m := by
  have hp := (partition_bound f).trans hm
  have hr : (rows f).length ≤ m + m*m := by
    rw [rows_count]
    exact Nat.add_le_add (by omega) (Nat.mul_le_mul (by omega) (by omega))
  exact Nat.add_le_add (Nat.add_le_add hm hr) (Nat.pow_le_pow_left hr _)

theorem binary_cost (n m : ℕ) (f : Fm) (hf : Binary f) (hn : Bounded n f)
    (hm : f.length ≤ m) (hb : 1 + 2*n*(2*n+1) ≤ m) :
    (run n f).2 ≤ 1 + n * perRound m := by
  induction n generalizing f with
  | zero => simp [run]
  | succ n ih =>
    have h : 1 + 2*n*(2*n+1) ≤ m := by
      apply le_trans _ hb
      gcongr <;> omega
    have hr := ih (project f) (binary_closed f hf) (lowers n f hn)
      ((short_projection n f hf hn).trans h) h
    have hw := step_bound m f hm
    simp only [run,Nat.succ_mul]
    omega

theorem input_rows (f : Fm) : f.length ≤ size f := by
  rw [size_mass]
  suffices f.length ≤ mass f by omega
  induction f with
  | nil => simp
  | cons c f ih =>
    unfold mass at *
    simp only [List.length_cons,List.flatMap_cons,List.length_append]
    have hp : 0 < (codificaClausula c).length := by simp [codificaClausula]
    omega

def poly (n : ℕ) := 1 + n * perRound (n + (1 + 2*n*(2*n+1)))

theorem all_binary (f : Fm) (h : Binary f) :
    (solve f).1 = decideSAT f ∧ (solve f).2 ≤ poly (size f) := by
  refine ⟨correct f, binary_cost (size f) _ f h (enough_bits f) ?_ ?_⟩
  · exact (input_rows f).trans (Nat.le_add_right _ _)
  · exact Nat.le_add_left _ _
end Factored418

#print axioms Factored418.shift_length
#print axioms Factored418.drop_length
#print axioms Factored418.short_side
#print axioms Factored418.binary_closed
#print axioms Factored418.letters_length
#print axioms Factored418.letters_cover
#print axioms Factored418.book_length
#print axioms Factored418.book_covers
#print axioms Factored418.short_projection
#print axioms Factored418.step_bound
#print axioms Factored418.binary_cost
#print axioms Factored418.input_rows
#print axioms Factored418.all_binary
