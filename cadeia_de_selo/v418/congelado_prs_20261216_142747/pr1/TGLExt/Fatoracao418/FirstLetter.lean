import TGLExt.Fatoracao418.Hybrid

/-! A sufficient syntactic condition for one split to reach binary formulas.
    The existing reader takes this split only if both earlier tests fail.
    The second reader always pays for the split whenever fuel is available.
    Both bounds refer to the row counter of Hybrid, not to machine steps. -/

set_option autoImplicit false
set_option maxHeartbeats 1400000
namespace Factored418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open PaidCut418

/-- Every clause has at most three literals. Each triple contains variable 0
    in at least one polarity. Duplicates and empty clauses are allowed. -/
def FirstHits (f : Fm) : Prop :=
  ∀ c ∈ f, c.length ≤ 3 ∧ (c.length = 3 → touched c = true)

theorem first_shrinks (c : Cl) (h : c.length ≤ 3 ∧ (c.length = 3 → touched c = true)) :
    (fixaC c).length ≤ 2 := by
  by_cases h3 : c.length = 3
  · have ht := h.2 h3
    rw [touched, Bool.or_eq_true] at ht
    rcases ht with hh | hh
    · have := drop_length true c hh
      omega
    · have := drop_length false c hh
      omega
  · exact (shift_length c).trans (by omega)

theorem first_binary (f : Fm) (h : FirstHits f) (b : Bool) : Binary (fixa b f) := by
  induction f with
  | nil => simp [fixa, Binary]
  | cons c f ih =>
    have hs := first_shrinks c (h c List.mem_cons_self)
    have hf := ih (fun d hd => h d (List.mem_cons_of_mem _ hd))
    rw [fixa]
    split
    · exact hf
    · intro d hd
      rcases List.mem_cons.mp hd with rfl | hmem
      · exact hs
      · exact hf _ hmem

theorem binary_leaf (n : ℕ) (f : Fm) (hb : Binary f) :
    (hybrid n f).leaves = 1 ∧ (hybrid n f).depth = 0 := by
  have ht : binaryTest f = true := by simpa [binaryTest, Binary] using hb
  cases n <;> simp [hybrid, ht]

/-- Force exactly the root restriction and then return to the standard reader. -/
def firstSplit : ℕ → Fm → Reading
  | 0, f => hybrid 0 f
  | n+1, f =>
      let a := hybrid n (fixa true f)
      let b := hybrid n (fixa false f)
      ⟨a.answer || b.answer, fee f.length + (a.cost + b.cost),
        a.leaves + b.leaves, max a.depth b.depth + 1⟩

theorem first_split_shape (n : ℕ) (f : Fm) (h : FirstHits f) :
    (firstSplit (n+1) f).leaves = 2 ∧ (firstSplit (n+1) f).depth = 1 := by
  obtain ⟨ht,dt⟩ := binary_leaf n _ (first_binary f h true)
  obtain ⟨hf,df⟩ := binary_leaf n _ (first_binary f h false)
  simp [firstSplit,ht,hf,dt,df]

theorem first_hybrid_shape (n : ℕ) (f : Fm) (h : FirstHits f)
    (hc : cheapTest f = false) :
    (hybrid n f).leaves ≤ 2 ∧ (hybrid n f).depth ≤ 1 := by
  cases n with
  | zero => simp [hybrid]
  | succ n =>
    cases ht : binaryTest f with
    | true => simp [hybrid, ht]
    | false =>
      have he : hybrid (n+1) f = firstSplit (n+1) f := by
        simp only [hybrid, ht, hc, Bool.false_eq_true, if_false, firstSplit]
      rw [he]
      exact ⟨(first_split_shape n f h).1.le, (first_split_shape n f h).2.le⟩

theorem first_charged_decision (f : Fm) (h : FirstHits f) (hc : cheapTest f = false) :
    (readRaw f).answer = decideSAT f ∧
    (readRaw f).leaves ≤ 2 ∧ (readRaw f).depth ≤ 1 ∧
    (readRaw f).cost ≤ 2 * allowance (size f) := by
  obtain ⟨hl,hd⟩ := first_hybrid_shape (size f) f h hc
  exact ⟨(charged_decision f).1,hl,hd,
    (charged_decision f).2.1.trans (Nat.mul_le_mul_right _ hl)⟩

theorem split_decision (n : ℕ) (f : Fm) (h : Bounded n f) :
    (firstSplit n f).answer = true ↔ satisfazivel f := by
  cases n with
  | zero => exact decision _ _ h
  | succ n =>
    simp only [firstSplit, Bool.or_eq_true]
    rw [decision _ _ (lim_fixa n true f h), decision _ _ (lim_fixa n false f h)]
    exact (sentido_se_reparte f).symm

theorem split_paid (n m : ℕ) (f : Fm) (hb : Bounded n f) (hm : f.length ≤ m)
    (hr : 1+2*n*(2*n+1) ≤ m) (h : FirstHits f) :
    (firstSplit n f).cost ≤ 2 * path n m := by
  cases n with
  | zero => simp [firstSplit,hybrid,path]
  | succ n =>
    have hr' : 1+2*n*(2*n+1) ≤ m := by
      apply le_trans _ hr
      gcongr <;> omega
    have child (b : Bool) : (hybrid n (fixa b f)).cost ≤ path n m := by
      have hp := hybrid_paid n m _ (lim_fixa n b f hb) ((fixed_rows b f).trans hm) hr'
      rwa [(binary_leaf n _ (first_binary f h b)).1, one_mul] at hp
    have hf : fee f.length ≤ layer m :=
      (show fee f.length ≤ fee m by unfold fee; omega).trans (Nat.le_add_right _ _)
    rw [firstSplit, next_path]
    dsimp only
    have ht := child true
    have hh := child false
    omega

def readFirst (f : Fm) := firstSplit (size f) f

/-- The answer of the variant is correct on every formula. -/
theorem readFirst_correct (f : Fm) : (readFirst f).answer = decideSAT f := by
  classical
  apply Bool.eq_iff_iff.mpr
  rw [decideSAT,decide_eq_true_eq]
  exact split_decision _ _ (enough_bits f)

/-- No cheapTest hypothesis on the variant. -/
theorem forced_first_charged_decision (f : Fm) (h : FirstHits f) :
    (readFirst f).answer = decideSAT f ∧
    (readFirst f).leaves ≤ 2 ∧ (readFirst f).depth ≤ 1 ∧
    (readFirst f).cost ≤ 2 * allowance (size f) := by
  have hs (n : ℕ) : (firstSplit n f).leaves ≤ 2 ∧ (firstSplit n f).depth ≤ 1 := by
    cases n with
    | zero => simp [firstSplit,hybrid]
    | succ n => exact ⟨(first_split_shape n f h).1.le, (first_split_shape n f h).2.le⟩
  exact ⟨readFirst_correct f, (hs _).1, (hs _).2,
    split_paid _ _ f (enough_bits f)
      ((input_rows f).trans (Nat.le_add_right _ _)) (Nat.le_add_left _ _) h⟩

end Factored418

#print axioms Factored418.first_shrinks
#print axioms Factored418.first_binary
#print axioms Factored418.binary_leaf
#print axioms Factored418.first_split_shape
#print axioms Factored418.first_hybrid_shape
#print axioms Factored418.first_charged_decision
#print axioms Factored418.split_decision
#print axioms Factored418.split_paid
#print axioms Factored418.readFirst_correct
#print axioms Factored418.forced_first_charged_decision

