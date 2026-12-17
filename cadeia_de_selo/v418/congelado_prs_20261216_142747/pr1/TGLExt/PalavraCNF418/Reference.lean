import TGLExt.Existencia418.Tape

set_option autoImplicit false
namespace Reference418
open Exist418

abbrev Bits (n : Nat) := Fin n → Bool

def units {n : Nat} (z : Bits n) : Formula :=
  List.ofFn (fun i : Fin n => [(i.val, z i)])

def valid {n : Nat} (f : Formula) (w : Bits n) : Prop :=
  (f.all fun c => c.any fun p => (List.ofFn w)[p.1]? == some p.2) = true

def signs (n : Nat) (f : Formula) : Bits n := fun i =>
  match f[i.val]? with
  | some ((_, b) :: _) => b
  | _ => false

variable {n : Nat}

theorem shape (z : Bits n) :
    (units z).length = n ∧ ∀ c ∈ units z, c.length = 1 := by
  simp [units, List.mem_ofFn]

theorem unique (z w : Bits n) : valid (units z) w ↔ w = z := by
  have single (i : Fin n) :
      ([(i.val, z i)].any fun p => (List.ofFn w)[p.1]? == some p.2) = true ↔
      w i = z i := by
    rw [List.any_cons]
    simp [i.isLt]
  simp only [valid, units, List.all_eq_true, List.mem_ofFn]
  constructor
  · intro h
    funext i
    exact (single i).1 (h _ ⟨i, rfl⟩)
  · rintro rfl _ ⟨i, rfl⟩
    exact (single i).2 rfl

theorem exists_bit (z : Bits n) : answer (units z) = true := by
  apply (finite_iff _).2
  exact ⟨List.ofFn z, (unique z z).2 rfl⟩

theorem exact_read (z : Bits n) : signs n (units z) = z := by
  funext i
  simp [signs, units, i.isLt]

theorem formula_as_reference (z : Bits n) :
    valid (units z) (signs n (units z)) := by
  exact (unique _ _).2 (exact_read z)

def recovers {S : Type} (send : Formula → S) (decode : S → Bits n) : Prop :=
  ∀ z : Bits n, valid (units z) (decode (send (units z)))

theorem separate {S : Type} {send : Formula → S} {decode : S → Bits n}
    (h : recovers send decode) (z w : Bits n)
    (he : send (units z) = send (units w)) : z = w := by
  have hz := (unique _ _).1 (h z)
  have hw := (unique _ _).1 (h w)
  rw [he] at hz
  exact hz.symm.trans hw

theorem no_existence_decoder (hn : 0 < n) (decode : Bool → Bits n) :
    ¬ recovers answer decode := by
  intro h
  have e := separate h (fun _ => false) (fun _ => true)
    (by rw [exists_bit, exists_bit])
  have e' : false = true := congrFun e ⟨0, hn⟩
  contradiction

theorem signs_suffice (n : Nat) : recovers (signs n) (id : Bits n → Bits n) :=
  fun z => formula_as_reference z

theorem no_message_with_reference (n : Nat) :
    ∃ decode : Formula → Bits 0 → Bits n,
      ∀ (z : Bits n) (empty : Bits 0), valid (units z) (decode (units z) empty) :=
  ⟨fun f _ => signs n f, fun z _ => formula_as_reference z⟩

end Reference418

#print axioms Reference418.shape
#print axioms Reference418.unique
#print axioms Reference418.exists_bit
#print axioms Reference418.exact_read
#print axioms Reference418.formula_as_reference
#print axioms Reference418.separate
#print axioms Reference418.no_existence_decoder
#print axioms Reference418.signs_suffice
#print axioms Reference418.no_message_with_reference
