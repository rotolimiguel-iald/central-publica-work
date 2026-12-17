import TGLExt.PalavraCNF418.Reference
import TGLExt.Existencia418.Link
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi

set_option autoImplicit false
namespace Reference418
open Exist418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

variable {n b r : Nat}

theorem pr_witness (z w : Bits n) :
    verificaNaFita (units z) (List.ofFn w) = true ↔ w = z :=
  unique z w

theorem pr_decision (z : Bits n) : decideSAT (units z) = true := by
  rw [← bit_on_pr, exists_bit]

theorem same_input_length (z w : Bits n) :
    (codificaSoFormula (units z)).length = (codificaSoFormula (units w)).length := by
  rw [encoding_size, encoding_size]
  simp [unary, units, List.map_ofFn, Function.comp_def]

theorem alphabet_bound {S : Type} [Fintype S]
    {send : Formula → S} {decode : S → Bits n} (h : recovers send decode) :
    2^n ≤ Fintype.card S := by
  have inj : Function.Injective (fun z : Bits n => send (units z)) :=
    fun {z w} e => separate h z w e
  simpa [Bits] using Fintype.card_le_of_injective _ inj

theorem exponent_bound {m : Nat} (h : 2^n ≤ 2^m) : n ≤ m := by
  by_contra bad
  have lt : m < n := by omega
  have strict : (2 : Nat)^m < 2^n := Nat.pow_lt_pow_right (by decide) lt
  omega

theorem short_signal_impossible {send : Formula → Bits b}
    {decode : Bits b → Bits n} (h : recovers send decode) : n ≤ b := by
  apply exponent_bound
  simpa [Bits] using alphabet_bound h

theorem exact_minimum (n : Nat) :
    (∃ (send : Formula → Bits n) (decode : Bits n → Bits n), recovers send decode) ∧
    ∀ (b : Nat) (send : Formula → Bits b) (decode : Bits b → Bits n),
      recovers send decode → n ≤ b :=
  ⟨⟨signs n, id, signs_suffice n⟩, fun _ _ _ h => short_signal_impossible h⟩

theorem reference_budget {send : Formula → Bits b} {side : Formula → Bits r}
    {decode : Bits b → Bits r → Bits n}
    (h : ∀ z : Bits n, valid (units z) (decode (send (units z)) (side (units z)))) :
    n ≤ b + r := by
  have both : recovers (fun f => (send f, side f)) (fun pair => decode pair.1 pair.2) := h
  apply exponent_bound
  simpa [Bits, pow_add] using alphabet_bound both

theorem existence_is_free {send : Formula → Bits b}
    {decode : Bits b → Bool → Bits n}
    (h : ∀ z : Bits n, valid (units z) (decode (send (units z)) (answer (units z)))) :
    n ≤ b := by
  have h' : recovers send (fun msg => decode msg true) := by
    intro z
    simpa only [exists_bit] using h z
  exact short_signal_impossible h'

end Reference418

#print axioms Reference418.pr_witness
#print axioms Reference418.pr_decision
#print axioms Reference418.same_input_length
#print axioms Reference418.alphabet_bound
#print axioms Reference418.exponent_bound
#print axioms Reference418.short_signal_impossible
#print axioms Reference418.exact_minimum
#print axioms Reference418.reference_budget
#print axioms Reference418.existence_is_free
