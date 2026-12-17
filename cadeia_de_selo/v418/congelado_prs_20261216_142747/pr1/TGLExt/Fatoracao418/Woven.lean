import Std

namespace Factored418

/-- A positive triple and the same triple with all literals negated. -/
def nae (a b c : Bool) : Bool :=
  (a || b || c) && (!a || !b || !c)

def packet (a b c d e f g : Bool) : Bool :=
  nae b d f && nae b e g && nae a d e &&
  nae a f g && nae c d g && nae c e f

theorem packet_locally : ∀ a b c d e f g : Bool,
    packet a b c d e f g = true → a = b ∧ b = c := by decide

theorem packet_extension : ∀ a : Bool,
    packet a a a (!a) (!a) (!a) (!a) = true := by decide

theorem block_projection (a b c : Bool) :
    (∃ d e f g, packet a b c d e f g = true) ↔ a = b ∧ b = c := by
  constructor
  · rintro ⟨d,e,f,g,h⟩
    exact packet_locally a b c d e f g h
  · rintro ⟨rfl,rfl⟩
    exact ⟨_,_,_,_,packet_extension _⟩

def wovenLink (a x : Bool) : Prop :=
  ∃ b c d e f g, packet a b c d e f g = true ∧ nae b c x = true

theorem woven_link (a x : Bool) : wovenLink a x ↔ x = !a := by
  have step : ∀ i j : Bool, nae i i j = true ↔ j = !i := by decide
  constructor
  · rintro ⟨b,c,d,e,f,g,h,l⟩
    obtain ⟨rfl,rfl⟩ := packet_locally a b c d e f g h
    exact (step _ _).mp l
  · intro h
    exact ⟨a,a,_,_,_,_,packet_extension a,(step a x).mpr h⟩

def wovenChain : Nat → Bool → Bool → Prop
  | 0, a, x => x = a
  | n+1, a, x => ∃ b, wovenLink a b ∧ wovenChain n b x

theorem paired_steps (n : Nat) (a x : Bool) :
    wovenChain (n+2) a x ↔ wovenChain n a x := by
  simp [wovenChain, woven_link]

theorem woven_even (k : Nat) (a : Bool) : wovenChain (2*k) a a := by
  induction k with
  | zero => simp [wovenChain]
  | succ k ih =>
    rw [Nat.mul_succ, paired_steps]
    exact ih

theorem woven_odd (k : Nat) (a : Bool) : ¬wovenChain (2*k+1) a a := by
  induction k with
  | zero => cases a <;> simp [wovenChain, woven_link]
  | succ k ih =>
    rw [show 2*(k+1)+1 = (2*k+1)+2 by omega, paired_steps]
    exact ih

end Factored418

#print axioms Factored418.packet_locally
#print axioms Factored418.packet_extension
#print axioms Factored418.block_projection
#print axioms Factored418.woven_link
#print axioms Factored418.paired_steps
#print axioms Factored418.woven_even
#print axioms Factored418.woven_odd
