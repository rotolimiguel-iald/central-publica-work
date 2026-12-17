import TGLExt.Paridade418.Distinct
/-! A mixed conjunction of affine equations and disjunctions of affine
    literals. The logical answer uses only the attainable list of literal
    values. Charges include all generated lists, even if any stops early. -/
set_option autoImplicit false
set_option maxHeartbeats 800000
namespace Affine418
variable {n : Nat}

abbrev Conditions (n : Nat) := List (System n)
def passes (g : Conditions n) (x : Bits n) : Bool :=
  g.all fun c => (observe c x).any id

def readGroups : List Nat → Output → Bool
  | [], _ => true
  | m::ms, y => (y.take m).any id && readGroups ms (y.drop m)

theorem grouped (g : Conditions n) (x : Bits n) :
    readGroups (g.map List.length) (observe g.flatten x) = passes g x := by
  induction g with
  | nil => rfl
  | cons c g ih =>
    have obs : observe (c::g).flatten x = observe c x ++ observe g.flatten x := by
      simp [observe]
    have len : (observe c x).length = c.length := by simp [observe]
    rw [obs,List.map_cons,readGroups,List.take_left' len,List.drop_left' len,ih]
    rfl

def mixed (f : System n) (g : Conditions n) :=
  (imageRows f g.flatten).any (readGroups (g.map List.length))

theorem mixed_iff (f : System n) (g : Conditions n) :
    mixed f g = true ↔ ∃ x, models f x ∧ passes g x = true := by
  rw [mixed,List.any_eq_true]
  constructor
  · rintro ⟨z,hz,ht⟩
    obtain ⟨x,hx,rfl⟩ := (image_exact _ _ _).mp hz
    rw [grouped] at ht
    exact ⟨x,hx,ht⟩
  · rintro ⟨x,hx,ht⟩
    exact ⟨_,(image_exact _ _ _).mpr ⟨x,hx,rfl⟩,(grouped _ _).trans ht⟩

/-- One dense sweep with both tables, and a sweep for the flips and copies
    of each resulting word. Includes empty inputs. -/
def sweep (n m : Nat) := charge n m + 4*(m+1)
def debit : {n : Nat} → System n → System n → Nat
  | 0, f, g => sweep 0 (f.length+g.length)
  | n+1, f, g =>
    let p := chooseRow f g
    debit (lower p f) (lower p g) +
      sweep (n+1) (f.length+g.length) * (1 + (imageRows f g).length)

theorem sweep_le {a b : Nat} (h : a ≤ b) (m : Nat) :
    sweep a m ≤ sweep b m := Nat.add_le_add_right (charge_mono h m) _

theorem list_limit (f g : System n) : (imageRows f g).length ≤ 2^rank f g := by
  rw [image_count]
  split
  · exact Nat.le_refl _
  · exact Nat.zero_le _

theorem debit_bound (f g : System n) (N R : Nat) (hn : n ≤ N) (hr : rank f g ≤ R) :
    debit f g ≤ (n+1) * (sweep N (f.length+g.length) * (1+2^R)) := by
  induction n with
  | zero =>
    rw [debit,Nat.one_mul]
    exact Nat.le_trans (sweep_le hn _) (Nat.le_mul_of_pos_right _ (Nat.add_pos_left (Nat.succ_pos 0) _))
  | succ n ih =>
    let p := chooseRow f g
    have lowerRank : rank (lower p f) (lower p g) ≤ R := by
      rw [rank] at hr
      exact Nat.le_trans (Nat.le_add_right _ _) hr
    have ht := ih (lower p f) (lower p g) (by omega) lowerRank
    have lim := Nat.le_trans (list_limit f g) (Nat.pow_le_pow_right (by decide) hr)
    have len (s : System (n+1)) : (lower p s).length = s.length := by simp [lower]
    rw [len,len] at ht
    rw [debit,Nat.succ_mul (n+1)]
    exact Nat.add_le_add ht (Nat.mul_le_mul (sweep_le hn _) (Nat.add_le_add_left lim _))

def readFee (g : Conditions n) := 4*(1+g.length+g.flatten.length)
def total (f : System n) (g : Conditions n) :=
  debit f g.flatten + readFee g * (1+(imageRows f g.flatten).length)
def polynomial (f : System n) (g : Conditions n) :=
  (n+1) * sweep n (f.length+g.flatten.length) + readFee g

theorem paid_mixed (f : System n) (g : Conditions n) :
    (mixed f g = true ↔ ∃ x, models f x ∧ passes g x = true) ∧
    total f g ≤ polynomial f g * (1+2^rank f g.flatten) := by
  refine ⟨mixed_iff _ _,?_⟩
  rw [total,polynomial,Nat.add_mul,Nat.mul_assoc]
  exact Nat.add_le_add (debit_bound f g.flatten _ _ (Nat.le_refl _) (Nat.le_refl _))
    (Nat.mul_le_mul_left _ (Nat.add_le_add_left (list_limit _ _) _))

theorem paid_small_rank (f : System n) (g : Conditions n) (bound : Nat)
    (h : 2^rank f g.flatten ≤ bound) :
    total f g ≤ polynomial f g * (1+bound) :=
  Nat.le_trans (paid_mixed f g).2 (Nat.mul_le_mul_left _ (Nat.add_le_add_left h _))

end Affine418

#print axioms Affine418.grouped
#print axioms Affine418.mixed_iff
#print axioms Affine418.sweep_le
#print axioms Affine418.list_limit
#print axioms Affine418.debit_bound
#print axioms Affine418.paid_mixed
#print axioms Affine418.paid_small_rank
