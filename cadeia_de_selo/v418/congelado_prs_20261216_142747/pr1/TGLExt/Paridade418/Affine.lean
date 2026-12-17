import Std

/-! Affine elimination over GF(2). An equation r is satisfied when its
    evaluation is false. A leading coefficient and a tail form make a row.
    No supplied pivot, solution, oracle, or proof is an input to solve. -/
set_option autoImplicit false
namespace Affine418

inductive Bits : Nat → Type
  | nil : Bits 0
  | push {n : Nat} (b : Bool) (x : Bits n) : Bits (n+1)

inductive Row : Nat → Type
  | base (c : Bool) : Row 0
  | col {n : Nat} (a : Bool) (r : Row n) : Row (n+1)

variable {n : Nat}
def value : {n : Nat} → Row n → Bits n → Bool
  | 0, .base c, .nil => c
  | _+1, .col a r, .push b x => (a && b) ^^ value r x

def add : {n : Nat} → Row n → Row n → Row n
  | 0, .base c, .base d => .base (c ^^ d)
  | _+1, .col a r, .col b s => .col (a ^^ b) (add r s)

def constRow : (n : Nat) → Bool → Row n
  | 0, b => .base b
  | n+1, b => .col false (constRow n b)

def head : Row (n+1) → Bool | .col a _ => a
def tail : Row (n+1) → Row n | .col _ r => r

theorem eval_const (b : Bool) (x : Bits n) : value (constRow n b) x = b := by
  induction x with
  | nil => rfl
  | push t x ih => simp [value,constRow,ih]

theorem bit_rule : ∀ a b c d t : Bool,
    (((a ^^ b) && t) ^^ (c ^^ d)) = (((a && t) ^^ c) ^^ ((b && t) ^^ d)) := by decide

theorem eval_add (r s : Row n) (x : Bits n) :
    value (add r s) x = (value r x ^^ value s x) := by
  induction x with
  | nil => cases r; cases s; rfl
  | push b x ih =>
    cases r with
    | col a r =>
      cases s with
      | col c s =>
        simp only [add,value,ih]
        exact bit_rule _ _ _ _ _

def substRow (p : Row n) (r : Row (n+1)) : Row n :=
  if head r then add p (tail r) else tail r

theorem eval_subst (p : Row n) (r : Row (n+1)) (x : Bits n) :
    value (substRow p r) x = value r (.push (value p x) x) := by
  cases r with
  | col a r => cases a <;> simp [substRow,head,tail,value,eval_add]

abbrev System (n : Nat) := List (Row n)
def models (f : System n) (x : Bits n) : Prop := ∀ r ∈ f, value r x = false
def pivot : System (n+1) → Row n
  | [] => constRow n false
  | r::rs => if head r then tail r else pivot rs

def active (f : System (n+1)) := f.any head
def lower (p : Row n) (f : System (n+1)) := f.map (substRow p)
def project (f : System (n+1)) := lower (pivot f) f

theorem pivot_forced (f : System (n+1)) (b : Bool) (x : Bits n)
    (h : models f (.push b x)) (ha : active f = true) :
    value (pivot f) x = b := by
  induction f with
  | nil => contradiction
  | cons r rs ih =>
    cases r with
    | col a r =>
      cases a with
      | false =>
        exact ih (fun t ht => h t (List.mem_cons_of_mem _ ht)) (by simpa [active,head] using ha)
      | true =>
        have hi := h _ List.mem_cons_self
        simp only [value,Bool.true_and] at hi
        simp only [pivot,head,if_true,tail]
        cases b <;> cases hh : value r x <;> simp_all

theorem inactive_free (f : System (n+1)) (a b : Bool) (x : Bits n)
    (ha : active f = false) (h : models f (.push a x)) :
    models f (.push b x) := by
  intro r hr
  have hi := h r hr
  have hz : head r = false := by
    cases he : head r with
    | false => rfl
    | true =>
      have pos : active f = true := List.any_eq_true.mpr ⟨r,hr,he⟩
      simp [ha] at pos
  cases r with
  | col c r => cases c <;> simp_all [head,value]

theorem lower_iff (p : Row n) (f : System (n+1)) (x : Bits n) :
    models (lower p f) x ↔ models f (.push (value p x) x) := by
  constructor
  · intro h r hr
    rw [← eval_subst]
    exact h _ (List.mem_map.mpr ⟨r,hr,rfl⟩)
  · intro h r hr
    obtain ⟨s,hs,rfl⟩ := List.mem_map.mp hr
    rw [eval_subst]
    exact h s hs

theorem project_iff (f : System (n+1)) (x : Bits n) :
    models (project f) x ↔ ∃ b, models f (.push b x) := by
  rw [project,lower_iff]
  constructor
  · exact fun h => ⟨_,h⟩
  · rintro ⟨b,h⟩
    cases ha : active f with
    | false => exact inactive_free _ _ _ _ ha h
    | true => rwa [pivot_forced f b x h ha]

def solve : {n : Nat} → System n → Bool
  | 0, f => f.all fun r => !(value r .nil)
  | _+1, f => solve (project f)

theorem solve_iff (f : System n) : solve f = true ↔ ∃ x, models f x := by
  induction n with
  | zero =>
    rw [solve,List.all_eq_true]
    constructor
    · intro h; exact ⟨.nil,fun r hr => by simpa using h r hr⟩
    · rintro ⟨x,h⟩
      cases x
      exact fun r hr => by simp [h r hr]
  | succ n ih =>
    rw [solve,ih]
    constructor
    · rintro ⟨x,h⟩
      obtain ⟨b,hb⟩ := (project_iff _ _).mp h
      exact ⟨.push b x,hb⟩
    · rintro ⟨x,h⟩
      cases x with
      | push b x => exact ⟨x,(project_iff _ _).mpr ⟨b,h⟩⟩

/-- Ledger for a dense sweep. Probe each leading bit, write each tail cell
    and reserve an XOR per cell. Include the default pivot and row controls. -/
def charge (n m : Nat) := (m+1)*(4*(n+1)+4)
def bill : {n : Nat} → System n → Nat
  | 0, f => f.length+1
  | n+1, f => charge (n+1) f.length + bill (project f)

theorem row_count (f : System (n+1)) : (project f).length = f.length := by
  simp [project,lower]

theorem charge_mono {a b : Nat} (h : a ≤ b) (m : Nat) :
    charge a m ≤ charge b m :=
  Nat.mul_le_mul_left _ (by omega)

theorem bounded_bill (f : System n) (N : Nat) (h : n ≤ N) :
    bill f ≤ f.length + 1 + n * charge N f.length := by
  induction n with
  | zero => simp [bill]
  | succ n ih =>
    have hp := ih (project f) (by omega)
    rw [row_count] at hp
    have q := charge_mono h f.length
    rw [bill,Nat.succ_mul]
    omega

theorem paid_affine (f : System n) :
    (solve f = true ↔ ∃ x, models f x) ∧
    bill f ≤ f.length + 1 + n * ((f.length+1)*(4*(n+1)+4)) :=
  ⟨solve_iff f,bounded_bill f n (Nat.le_refl _)⟩

end Affine418

#print axioms Affine418.eval_const
#print axioms Affine418.bit_rule
#print axioms Affine418.eval_add
#print axioms Affine418.eval_subst
#print axioms Affine418.pivot_forced
#print axioms Affine418.inactive_free
#print axioms Affine418.lower_iff
#print axioms Affine418.project_iff
#print axioms Affine418.solve_iff
#print axioms Affine418.row_count
#print axioms Affine418.charge_mono
#print axioms Affine418.bounded_bill
#print axioms Affine418.paid_affine
