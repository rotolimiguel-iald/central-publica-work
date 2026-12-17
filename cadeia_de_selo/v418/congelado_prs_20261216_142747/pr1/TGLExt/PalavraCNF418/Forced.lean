import TGLExt.PalavraCNF418.Selectors
/- Force the lower bound inside the very same descending sender.
   Count the unfiltered rows even when later steps erase them. -/
set_option autoImplicit false
set_option maxHeartbeats 2800000
namespace Word418
open Exist418 Basin418

def stopAt (n : Nat) : Nat → Formula → Formula
  | 0, f => f
  | k+1, f => stopAt n k (advance (2*n+k) f)

theorem outside (n : Nat) (f : Formula) (hf : below (2*n) f) (x y : Word) :
    model f (combine n x y) ↔ model f x := by
  have a (c : Clause) (h : c ∈ f) : litOK (combine n x y) c = true ↔ litOK x c = true := by
    simp only [litOK,List.any_eq_true]
    constructor <;> rintro ⟨p,hp,t⟩ <;> exact ⟨p,hp,by simpa only [combine,if_pos (hf c h p hp)] using t⟩
  exact ⟨fun u c h => (a c h).mp (u c h),fun u c h => (a c h).mpr (u c h)⟩

theorem shift_bit (n k : Nat) (x y : Word) (b : Bool) :
    put (combine n x y) (2*n+k) b = combine n x (put y k b) := by
  funext j
  by_cases l : j < 2*n
  · have ne : j ≠ 2*n+k := by omega
    simp [put,combine,ne,l]
  · have eqv : j = 2*n+k ↔ j-2*n=k := by omega
    simp [put,combine,l,eqv]

theorem prefix_projection (n k : Nat) (f : Formula) (h : below (2*n+k) f) (x : Word) :
    model (stopAt n k f) x ↔ ∃ y, model f (combine n x y) := by
  induction k generalizing f with
  | zero =>
    exact ⟨fun a => ⟨blank,(outside n f h x _).mpr a⟩,fun ⟨y,t⟩ => (outside n f h x y).mp t⟩
  | succ k ih =>
    let j := 2*n+k
    rw [stopAt,ih _ (descends j f h)]
    constructor
    · rintro ⟨y,t⟩
      rw [advance,compact_ok,image_ok,shift_bit,shift_bit] at t
      exact t.elim (fun q => ⟨_,q⟩) (fun q => ⟨_,q⟩)
    · rintro ⟨y,t⟩
      refine ⟨y,?_⟩
      rw [advance,compact_ok,image_ok,shift_bit,shift_bit]
      have self : put y k (y k) = y := by
        funext i
        by_cases r : i = k <;> simp [put,r]
      cases e : y k
      · exact Or.inl (by rw [← e,self]; exact t)
      · exact Or.inr (by rw [← e,self]; exact t)

theorem legal_selectors (n : Nat) : below (2*n+n) (selectors n) := by
  intro c hc p hp
  simp only [selectors,List.mem_cons,List.mem_append,List.mem_ofFn] at hc
  rcases hc with rfl | ⟨i,rfl⟩ | ⟨i,rfl⟩
  · obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hp
    simp
  · simp only [List.mem_cons,List.not_mem_nil,or_false] at hp
    rcases hp with rfl|rfl <;> simp
    omega
  · simp only [List.mem_cons,List.not_mem_nil,or_false] at hp
    rcases hp with rfl|rfl <;> simp
    omega

theorem sender_lower (n : Nat) : 2^n ≤ (stopAt n n (selectors n)).length :=
  projection_lower n _ (prefix_projection n n _ (legal_selectors n))

theorem spent (n k : Nat) (f : Formula) :
    unary (stopAt n k f) ≤ unary f + generated (2*n+k) f := by
  induction k generalizing f with
  | zero => exact Nat.le_add_right _ _
  | succ k ih =>
    have a := ih (advance (2*n+k) f)
    have b := local_bill (2*n+k) f
    rw [stopAt,Nat.add_succ,generated]
    omega

theorem one_each (f : Formula) : f.length ≤ unary f := by
  induction f with
  | nil => simp
  | cons c f ih => rw [mass_cons,List.length_cons]; omega

theorem forced_bill (n : Nat) :
    2^n ≤ unary (selectors n) + generated (2*n+n) (selectors n) :=
  Nat.le_trans (sender_lower n) (Nat.le_trans (one_each _) (spent n n _))

theorem cost_by_count (k : Nat) (f : Formula) (h : below k f) :
    unary f ≤ f.length + (f.map List.length).sum * k := by
  induction f with
  | nil => simp [unary]
  | cons c f ih =>
    have a := ih (fun d hd => h d (List.mem_cons_of_mem _ hd))
    have b : sizeC c ≤ c.length*k := by
      have s := h c (List.mem_cons_self ..)
      clear h
      induction c with
      | nil => simp [sizeC]
      | cons p c ihc =>
        have t := ihc (fun q hq => s q (List.mem_cons_of_mem _ hq))
        have u := s p (List.mem_cons_self ..)
        unfold sizeC at *
        rw [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul]
        omega
    rw [mass_cons,List.length_cons,List.map_cons,List.sum_cons,Nat.add_mul]
    omega

theorem occurrences (n : Nat) : ((selectors n).map List.length).sum = 5*n := by
  simp [selectors,List.map_ofFn,Function.comp_def,List.ofFn_const]
  omega

theorem small_source (n : Nat) :
    unary (selectors n) ≤ 2*n+1+5*n*(2*n+n) := by
  have h := cost_by_count _ _ (legal_selectors n)
  rw [input_size,occurrences] at h
  exact h

theorem bill_separation (n : Nat) :
    2^n ≤ (2*n+1+5*n*(2*n+n)) + generated (2*n+n) (selectors n) :=
  Nat.le_trans (forced_bill n) (Nat.add_le_add_right (small_source n) _)

#eval (List.range 9).map fun n =>
  (n,unary (selectors n),(stopAt n n (selectors n)).length,
    generated (2*n+n) (selectors n),(packet (send (2*n+n) (selectors n))).length)
end Word418
#print axioms Word418.outside
#print axioms Word418.shift_bit
#print axioms Word418.prefix_projection
#print axioms Word418.legal_selectors
#print axioms Word418.sender_lower
#print axioms Word418.spent
#print axioms Word418.one_each
#print axioms Word418.forced_bill
#print axioms Word418.cost_by_count
#print axioms Word418.occurrences
#print axioms Word418.small_source
#print axioms Word418.bill_separation
