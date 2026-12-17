import TGLExt.Residuo418.Pair
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace Basin418
open Exist418

def sizeC (c : Clause) := (c.map fun p => p.1+1).sum

theorem cut_length (s : List Nat) (c : Clause) : sizeC (cut s c) ≤ sizeC c := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons p c ih =>
    unfold sizeC cut at *
    rw [List.filter_cons]
    split <;> simp only [List.map_cons,List.sum_cons] <;> omega

theorem drop_bound (s : List Nat) (f : Formula) : unary (dropVars s f) ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have h := cut_length s c
    unfold sizeC at h
    unfold dropVars at *
    rw [List.map_cons,unary_cons,unary_cons]
    omega

theorem restrict_bound (i : Nat) (b : Bool) (f : Formula) : unary (fixAt i b f) ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have h := cut_length [i] c
    unfold sizeC at h
    unfold fixAt at *
    rw [List.filter_cons,unary_cons]
    split
    · rw [List.map_cons,unary_cons]; omega
    · omega

/- One unit for a symbol inspection. A pass pays for seeking a triple
   and comparing up to three indices per occurrence. The branch fee
   covers two full restrictions. A leaf has an independent reserve. -/
def scan (m : Nat) := 8*(m+1)
def packBill : Nat → Formula → Nat
  | 0, _ => 0
  | k+1, f => scan (unary f) + match first f with
    | none => 0
    | some t => packBill k (dropVars t f)

theorem pack_paid (k m : Nat) (f : Formula) (h : unary f ≤ m) :
    packBill k f ≤ k*scan m := by
  induction k generalizing f with
  | zero => simp [packBill]
  | succ k ih =>
    rw [packBill,Nat.succ_mul,Nat.add_comm (k*_)]
    apply Nat.add_le_add
    · unfold scan; omega
    split
    · exact Nat.zero_le _
    · exact ih _ (Nat.le_trans (drop_bound _ _) h)

def walkBill (fee : Nat → Nat) : List Nat → Formula → Nat
  | [], f => fee (unary f)
  | i::g, f => scan (unary f) +
      (walkBill fee g (fixAt i false f) + walkBill fee g (fixAt i true f))

theorem walk_paid (fee : Nat → Nat) (m B : Nat) (leaf : ∀ t ≤ m, fee t ≤ B)
    (g : List Nat) (f : Formula) (h : unary f ≤ m) :
    walkBill fee g f + scan m ≤ 2^g.length * (B + scan m) := by
  induction g generalizing f with
  | nil =>
    rw [walkBill,List.length_nil,Nat.pow_zero,Nat.one_mul]
    exact Nat.add_le_add_right (leaf _ h) _
  | cons i g ih =>
    have a := ih _ (Nat.le_trans (restrict_bound i false _) h)
    have b := ih _ (Nat.le_trans (restrict_bound i true _) h)
    have q : scan (unary f) ≤ scan m := by unfold scan; omega
    rw [walkBill,List.length_cons,Nat.pow_succ,Nat.mul_comm (2^g.length) 2,
      Nat.mul_assoc,Nat.two_mul]
    omega

def payment (fee : Nat → Nat) (f : Formula) :=
  unary f + packBill (unary f) f + walkBill fee (guards f) f

def bound (m B leaves : Nat) := m + m*scan m + leaves*(B+scan m)

theorem paid (fee : Nat → Nat) (B : Nat) (f : Formula)
    (leaf : ∀ t ≤ unary f, fee t ≤ B) (h : List Nat) (ok : low h f) :
    payment fee f ≤ bound (unary f) B (2^(3*h.length)) := by
  have a := pack_paid (unary f) _ f (Nat.le_refl (unary f))
  have b := walk_paid fee _ B leaf (guards f) f (Nat.le_refl _)
  have c := Nat.mul_le_mul_right (B+scan (unary f))
    (Nat.pow_le_pow_right (by decide : 0<2) (near_optimal f h ok))
  unfold payment bound
  exact Nat.add_le_add (Nat.add_le_add_left a _)
    (Nat.le_trans (Nat.le_add_right _ _) (Nat.le_trans b c))

theorem log_paid (fee : Nat → Nat) (B a : Nat) (f : Formula)
    (leaf : ∀ t ≤ unary f, fee t ≤ B) (h : List Nat) (ok : low h f)
    (sm : 2^h.length ≤ (unary f+1)^a) :
    payment fee f ≤ bound (unary f) B (((unary f+1)^a)^3) := by
  apply Nat.le_trans (paid fee B f leaf h ok)
  unfold bound
  apply Nat.add_le_add_left
  apply Nat.mul_le_mul_right
  rw [Nat.mul_comm 3, Nat.pow_mul]
  exact Nat.pow_le_pow_left sm _

end Basin418

#print axioms Basin418.cut_length
#print axioms Basin418.drop_bound
#print axioms Basin418.restrict_bound
#print axioms Basin418.pack_paid
#print axioms Basin418.walk_paid
#print axioms Basin418.paid
#print axioms Basin418.log_paid
