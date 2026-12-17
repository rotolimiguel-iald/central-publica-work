import TGLExt.Fatoracao418.Binary

/-! A total reader on raw CNF. Eliminate a non-expanding bucket, use the
    polynomial binary subroutine, or pay for both restrictions. -/
set_option autoImplicit false
set_option maxHeartbeats 1400000
namespace Factored418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open PaidCut418

structure Reading where
  answer : Bool
  cost : ℕ
  leaves : ℕ
  depth : ℕ

def binaryTest (f : Fm) : Bool := f.all fun c => decide (c.length ≤ 2)
def cheapTest (f : Fm) : Bool :=
  decide ((side true f).length * (side false f).length ≤
    (side true f).length + (side false f).length)

def fee (m : ℕ) := 1+8*m

def hybrid : ℕ → Fm → Reading
  | 0, f => ⟨f.isEmpty,1,1,0⟩
  | n+1, f =>
      let charge := fee f.length
      if binaryTest f then
        let res := run (n+1) f
        ⟨res.1,charge+res.2,1,0⟩
      else if cheapTest f then
        let r := hybrid n (project f)
        ⟨r.answer,charge + work f + r.cost,r.leaves,r.depth⟩
      else
        let a := hybrid n (fixa true f)
        let b := hybrid n (fixa false f)
        ⟨a.answer || b.answer,charge + (a.cost + b.cost),
          a.leaves+b.leaves,max a.depth b.depth + 1⟩

theorem decision (n : ℕ) (f : Fm) (h : Bounded n f) :
    (hybrid n f).answer = true ↔ satisfazivel f := by
  induction n generalizing f with
  | zero => exact run_ok 0 f h
  | succ n ih =>
    rw [hybrid]
    dsimp only
    split
    · exact run_ok _ _ h
    · split
      · exact (ih _ (lowers n f h)).trans (preserves f)
      · simp only [Bool.or_eq_true]
        rw [ih _ (lim_fixa n true f h), ih _ (lim_fixa n false f h)]
        exact (sentido_se_reparte f).symm

theorem fixed_rows (b : Bool) (f : Fm) : (fixa b f).length ≤ f.length := by
  induction f with
  | nil => exact le_rfl
  | cons c f ih =>
    rw [fixa]
    split <;> simp only [List.length_cons] <;> omega

theorem cheap_pass (f : Fm) (h : cheapTest f = true) : Cheap f := by
  simpa [cheapTest,Cheap] using h

theorem binary_pass (f : Fm) (h : binaryTest f = true) : Binary f := by
  simpa [binaryTest,Binary] using h

theorem depth_count (n : ℕ) (f : Fm) :
    1 ≤ (hybrid n f).leaves ∧ (hybrid n f).leaves ≤ 2^(hybrid n f).depth ∧
    (hybrid n f).depth ≤ n := by
  induction n generalizing f with
  | zero => simp [hybrid]
  | succ n ih =>
    rw [hybrid]
    dsimp only
    split
    · simp
    · split
      · obtain ⟨h1,h2,h3⟩ := ih (project f)
        exact ⟨h1,h2,h3.trans (Nat.le_succ _)⟩
      · have ht := ih (fixa true f)
        have hf := ih (fixa false f)
        refine ⟨le_trans ht.1 (Nat.le_add_right _ _), ?_,
                Nat.succ_le_succ (max_le ht.2.2 hf.2.2)⟩
        rw [pow_succ,mul_two]
        exact Nat.add_le_add
          (ht.2.1.trans (Nat.pow_le_pow_right (by decide : 0 < 2) (le_max_left _ _)))
          (hf.2.1.trans (Nat.pow_le_pow_right (by decide : 0 < 2) (le_max_right _ _)))

def layer (m : ℕ) := fee m + perRound m
def path (n m : ℕ) := 1 + n * layer m

theorem next_path (n m : ℕ) : path (n+1) m = layer m + path n m := by
  unfold path
  rw [Nat.succ_mul]
  omega

theorem add_charge (n m s r : ℕ) (h : 1 ≤ s) (hr : r ≤ s * path n m) :
    layer m + r ≤ s * path (n+1) m := by
  rw [next_path,Nat.mul_add]
  exact Nat.add_le_add (by simpa using Nat.mul_le_mul_right (layer m) h) hr

theorem hybrid_paid (n m : ℕ) (f : Fm) (h : Bounded n f) (hm : f.length ≤ m)
    (hb : 1+2*n*(2*n+1) ≤ m) :
    (hybrid n f).cost ≤ (hybrid n f).leaves * path n m := by
  induction n generalizing f with
  | zero => simp [hybrid,path]
  | succ n ih =>
    have hfee : fee f.length ≤ fee m := by unfold fee; omega
    have hb' : 1+2*n*(2*n+1) ≤ m := by
      apply le_trans _ hb
      gcongr <;> omega
    rw [hybrid]
    dsimp only
    split
    · next hbin =>
        rw [one_mul]
        change fee f.length + (run (n+1) f).2 ≤ _
        have hw := binary_cost (n+1) m f (binary_pass f hbin) h hm hb
        unfold path layer
        rw [Nat.mul_add]
        have he : fee m ≤ (n+1) * fee m :=
          by simpa using Nat.mul_le_mul_right (fee m) (Nat.succ_pos n)
        omega
    · split
      · next hc =>
          have hnext : (project f).length ≤ m :=
            (List.dedup_sublist _).length_le.trans ((nonexpanding f (cheap_pass f hc)).trans hm)
          have hi := ih _ (lowers n f h) hnext hb'
          exact (Nat.add_le_add_right (Nat.add_le_add hfee (step_bound m f hm)) _).trans
            (add_charge n m _ _ (depth_count n (project f)).1 hi)
      · have ha := ih _ (lim_fixa n true f h) ((fixed_rows true f).trans hm) hb'
        have hc := ih _ (lim_fixa n false f h) ((fixed_rows false f).trans hm) hb'
        have hd := (depth_count n (fixa true f)).1
        have he : fee f.length ≤ layer m := hfee.trans (Nat.le_add_right _ _)
        apply le_trans (Nat.add_le_add_right he _)
        apply add_charge
        · exact hd.trans (Nat.le_add_right _ _)
        · rw [Nat.add_mul]
          exact Nat.add_le_add ha hc

def readRaw (f : Fm) := hybrid (size f) f
def allowance (l : ℕ) := path l (l+(1+2*l*(2*l+1)))

theorem charged_decision (f : Fm) :
    (readRaw f).answer = decideSAT f ∧
    (readRaw f).cost ≤ (readRaw f).leaves * allowance (size f) ∧
    (readRaw f).leaves ≤ 2^(readRaw f).depth := by
  classical
  refine ⟨?_,hybrid_paid _ _ f (enough_bits f)
      ((input_rows f).trans (Nat.le_add_right _ _)) (Nat.le_add_left _ _),
      (depth_count _ _).2.1⟩
  apply Bool.eq_iff_iff.mpr
  rw [decideSAT,decide_eq_true_eq]
  exact decision _ _ (enough_bits f)

theorem logarithmic_budget (f : Fm) (a : ℕ)
    (h : 2^(readRaw f).depth ≤ (size f + 1)^a) :
    (readRaw f).cost ≤ (size f + 1)^a * allowance (size f) :=
  (charged_decision f).2.1.trans
    (Nat.mul_le_mul_right _ ((charged_decision f).2.2.trans h))
def forced : ℕ → Fm → Prop
  | 0, _ => True
  | k+1,f => binaryTest f = false ∧ cheapTest f = false ∧
      forced k (fixa true f) ∧ forced k (fixa false f)

theorem forced_cost (k n : ℕ) (f : Fm) (h : forced k f) (hn : k ≤ n) :
    2^k ≤ (hybrid n f).leaves ∧ 2^k ≤ (hybrid n f).cost := by
  induction k generalizing f n with
  | zero =>
    refine ⟨(depth_count n f).1,?_⟩
    cases n with
    | zero => exact le_rfl
    | succ n =>
      rw [hybrid]
      dsimp only
      split
      · exact (show 1 ≤ fee f.length by unfold fee; omega).trans (Nat.le_add_right _ _)
      · split
        · exact (show 1 ≤ fee f.length by unfold fee; omega).trans
            ((Nat.le_add_right _ _).trans (Nat.le_add_right _ _))
        · exact (show 1 ≤ fee f.length by unfold fee; omega).trans (Nat.le_add_right _ _)
  | succ k ih =>
    cases n with
    | zero => omega
    | succ n =>
      rw [forced] at h
      have ht := ih n (fixa true f) h.2.2.1 (by omega)
      have hf := ih n (fixa false f) h.2.2.2 (by omega)
      simp only [hybrid,h.1,h.2.1,Bool.false_eq_true,if_false,pow_succ,mul_two]
      exact ⟨Nat.add_le_add ht.1 hf.1,
        (Nat.add_le_add ht.2 hf.2).trans (Nat.le_add_left _ _)⟩

end Factored418

#print axioms Factored418.decision
#print axioms Factored418.fixed_rows
#print axioms Factored418.cheap_pass
#print axioms Factored418.binary_pass
#print axioms Factored418.depth_count
#print axioms Factored418.next_path
#print axioms Factored418.add_charge
#print axioms Factored418.hybrid_paid
#print axioms Factored418.charged_decision
#print axioms Factored418.logarithmic_budget
#print axioms Factored418.forced_cost
