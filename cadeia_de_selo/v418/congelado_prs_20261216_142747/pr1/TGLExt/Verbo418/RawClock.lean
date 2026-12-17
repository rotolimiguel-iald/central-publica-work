import TGLExt.Verbo418.BinaryCost
import TGLExt.Verbo418.TapeResponse
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica Basin418

def leftRegister (f : Formula) : ℕ :=
  7 * 2^(typed f).length * numerator (typed f) (lengthIn f + 2)

def rightRegister (f : Formula) : ℕ :=
  10 * numerator (typed f) (lengthIn f + 2 + 1)

def compareResponse (f : Formula) : Bool := decide (leftRegister f < rightRegister f)

theorem same_output : compareResponse = decideSAT := by
  funext f
  apply Bool.eq_iff_iff.mpr
  simp only [compareResponse,leftRegister,rightRegister,decideSAT,decide_eq_true_eq]
  exact ((tape_sat f).trans (int_decision (typed f))).symm

theorem count_bound (f : Formula) : (typed f).length ≤ lengthIn f := by
  simp only [typed,List.length_map,lengthIn,codificaSoFormula,comprimento_exato]
  omega

theorem common_budget (f : Formula) :
    16 * (2:ℕ)^(lengthIn f + (lengthIn f + 2 + 1) * (typed f).length) ≤
      2^((lengthIn f+2)^2) := by
  rw [show (16:ℕ)=2^4 by decide,← pow_add]
  apply Nat.pow_le_pow_right (by decide)
  have h := Nat.mul_le_mul_left (lengthIn f + 2 + 1) (count_bound f)
  nlinarith

theorem register_bits (f : Formula) :
    leftRegister f < 2^((lengthIn f + 2)^2) ∧
    rightRegister f < 2^((lengthIn f + 2)^2) := by
  constructor
  · unfold leftRegister
    apply lt_of_lt_of_le _ (common_budget f)
    calc
      _ ≤ 7 * 2^(typed f).length * 2^(lengthIn f + (lengthIn f + 2)*(typed f).length) :=
        Nat.mul_le_mul_left _ (int_bound (typed f) _)
      _ = 7 * 2^(lengthIn f + (lengthIn f + 2 + 1)*(typed f).length) := by
        rw [mul_assoc,← pow_add,Nat.add_mul (lengthIn f+2) 1,one_mul]
        congr 2
        omega
      _ < _ := Nat.mul_lt_mul_of_pos_right (by decide) (by positivity)
  · unfold rightRegister
    apply lt_of_lt_of_le _ (common_budget f)
    exact lt_of_le_of_lt (Nat.mul_le_mul_left 10 (int_bound (typed f) _))
      (Nat.mul_lt_mul_of_pos_right (by decide) (by positivity))

/-- This equality changes only the specification of the output bit. -/
theorem exact_target : AFronteira ↔
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida compareResponse) := by
  rw [same_output]
  rfl

end Verbo418

#print axioms Verbo418.same_output
#print axioms Verbo418.count_bound
#print axioms Verbo418.common_budget
#print axioms Verbo418.register_bits
#print axioms Verbo418.exact_target
