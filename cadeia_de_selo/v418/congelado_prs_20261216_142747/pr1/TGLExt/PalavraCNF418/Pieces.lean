import TGLExt.PalavraCNF418.Reference

set_option autoImplicit false
namespace Reference418
open Exist418

def headPart (b r : Nat) (x : Bits (b+r)) : Bits b :=
  fun i => x ⟨i.val, by omega⟩

def tailPart (b r : Nat) (x : Bits (b+r)) : Bits r :=
  fun i => x ⟨b+i.val, by omega⟩

def joinParts {b r : Nat} (u : Bits b) (v : Bits r) : Bits (b+r) :=
  fun i => if h : i.val < b then u ⟨i.val,h⟩ else v ⟨i.val-b, by omega⟩

theorem reassemble (b r : Nat) (x : Bits (b+r)) :
    joinParts (headPart b r x) (tailPart b r x) = x := by
  funext i
  unfold joinParts headPart tailPart
  split
  · rfl
  · apply congrArg x
    apply Fin.ext
    simp only
    omega

theorem split_suffices (b r : Nat) :
    ∃ (send : Formula → Bits b) (side : Formula → Bits r)
      (decode : Bits b → Bits r → Bits (b+r)),
      ∀ z : Bits (b+r), valid (units z) (decode (send (units z)) (side (units z))) := by
  refine ⟨fun f => headPart b r (signs (b+r) f),
          fun f => tailPart b r (signs (b+r) f), joinParts, ?_⟩
  intro z
  rw [reassemble]
  exact formula_as_reference z

end Reference418

#print axioms Reference418.reassemble
#print axioms Reference418.split_suffices
