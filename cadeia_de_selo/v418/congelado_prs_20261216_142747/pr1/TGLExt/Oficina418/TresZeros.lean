import TGLExt.Oficina418.ControlePar
import TGLExt.PsiBitNaFronteira
import TGLExt.AndToffoliPsibit
import TGLExt.OPsiBitDaFormula

/-!
The joint bit and the four slots. The two Boolean coordinates are retained.
A separate realization labels Pauli operators by their signs under
conjugation by D and S. This is a choice of representation, not a claim
that the four events in one fixed binary basis are independent vectors.
-/
set_option autoImplicit false
set_option maxHeartbeats 3200000
namespace ThreeZeros418
open Matrix TGLExt TGLExt.ParNaFaceDeFock TGLExt.BoostEDissipador
open TGLExt.Psibit TGLExt.AndToffoliPsibit TGLExt.XorPsibit
open TGLExt.APonteAoTM2 TGLExt.AEstrela IALD.PsiBitNaFronteira
open PairLaw418 ChatgptAudit.Observable035
noncomputable section

def joint (l : Letter) : Bool := (bits l).1 && (bits l).2

theorem full_table :
    [joint .neither, joint .left, joint .right, joint .both] =
      [false,false,false,true] := rfl

theorem unique_mark (l : Letter) : joint l = true ↔ l = .both := by
  cases l <;> decide

theorem compare_to_one (a b : Bool) :
    joint (encode a b) = ((a == true) && (b == true)) := by
  cases a <;> cases b <;> rfl

theorem psibit_reads_joint (a b : Bool) :
    readVerb (codeAmp (andAngle a b)) = joint (encode a b) := by
  rw [and_read_by_psibit, joint, bits_encode]

def record (f : StarLift418.Formula) (w : List Bool) : Letter :=
  encode (verificaNaFita f w) (verificaNaFita f (w.map not))

theorem psibit_reads_star (f : StarLift418.Formula) (w : List Bool) :
    readVerb (codeAmp (andAngle (verificaNaFita f w) (verificaNaFita f (w.map not)))) =
      verificaNaFita (estrela f) w := by
  rw [and_read_by_psibit,ler_a_estrela]

theorem star_marks_both (f : StarLift418.Formula) (w : List Bool) :
    verificaNaFita (estrela f) w = true ↔ record f w = .both := by
  rw [← unique_mark,record,joint,bits_encode,ler_a_estrela]

theorem all_slots_realized (l : Letter) : ∃ f : StarLift418.Formula, record f [true] = l := by
  cases l
  · exact ⟨[[]],rfl⟩
  · exact ⟨[[(0,true)]],rfl⟩
  · exact ⟨[[(0,false)]],rfl⟩
  · exact ⟨[],rfl⟩

/-- A relative reading. Changing the reference changes which letter is marked. -/
def atPost (r l : Letter) : Bool :=
  joint (encode ((bits l).1 == (bits r).1) ((bits l).2 == (bits r).2))

theorem reference_is_unique (r l : Letter) : atPost r l = true ↔ l = r := by
  cases r <;> cases l <;> decide

theorem fixed_reference (l : Letter) : atPost .both l = joint l := by
  cases l <;> rfl

theorem every_slot_can_be_marked (l : Letter) : ∃! r, atPost r l = true := by
  exact ⟨l,(reference_is_unique l l).mpr rfl,
    fun r h => ((reference_is_unique r l).mp h).symm⟩

theorem the_output_loses_the_slot :
    ¬ ∃ restore : Bool → Letter, ∀ l, restore (joint l) = l := by
  rintro ⟨restore,h⟩
  have e : Letter.neither = Letter.left := (h .neither).symm.trans (h .left)
  cases e

/-- Joint sign sectors of the two conjugations. -/
def mode : Letter → M2
  | .neither => pauliYMatrix
  | .left => matD
  | .right => matS
  | .both => 1

theorem sign_D (l : Letter) :
    matD * mode l * matD = if (bits l).1 then mode l else -(mode l) := by
  cases l <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    simp [mode,bits,matD,matS,pauliYMatrix,Matrix.mul_apply,Fin.sum_univ_two]

theorem sign_S (l : Letter) :
    matS * mode l * matS = if (bits l).2 then mode l else -(mode l) := by
  cases l <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    simp [mode,bits,matD,matS,pauliYMatrix,Matrix.mul_apply,Fin.sum_univ_two]

theorem mode_squared (l : Letter) : mode l * mode l = 1 := by
  cases l
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [mode,pauliYMatrix,Matrix.mul_apply,
      Fin.sum_univ_two, Complex.I_mul_I]
  · exact matD_mul_self
  · exact matS_mul_self
  · exact one_mul _

theorem mode_nonzero (l : Letter) : mode l ≠ 0 := by
  intro eq
  have h := mode_squared l
  rw [eq,zero_mul] at h
  exact zero_ne_one h

theorem mode_trace (l : Letter) :
    (mode l).trace = if joint l then 2 else 0 := by
  cases l <;> norm_num [mode,joint,bits,matD,matS,pauliYMatrix,Matrix.trace,Fin.sum_univ_two]

theorem absolute_reading (l : Letter) :
    gibbs (absoluteRho (Fin 2)) (mode l) = if joint l then 1 else 0 := by
  rw [Identidade.gibbs_absolute,mode_trace]
  cases joint l <;> norm_num

theorem zero_contrast (l : Letter) (z : joint l = false) :
    gibbs (absoluteRho (Fin 2)) ((2 : ℂ)⁻¹ • (1 - mode l)) -
    gibbs (absoluteRho (Fin 2)) ((2 : ℂ)⁻¹ • (1 + mode l)) = 0 := by
  apply absolute_contrast_zero
  rw [mode_trace,z]
  rfl

/-- This condition alone does not select the three, since it also holds for I. -/
theorem whole_alphabet_modular_fixed (l : Letter) :
    modularGen (absoluteRho (Fin 2)) (mode l) = 0 :=
  absolute_modularGen_zero _

theorem opposite_sign (l : Letter) :
    opposite (mode l) = if joint l then mode l else -(mode l) := by
  rw [opposite_eq,mode_trace]
  cases l <;> norm_num [joint,bits,mode,two_smul]

theorem signed_pair (l : Letter) :
    mode l * opposite (mode l) = if joint l then 1 else -(1 : M2) := by
  rw [opposite_sign]
  cases joint l <;> simp [mode_squared]

theorem quadratic_sign (ρ : M2) (tr : ρ.trace = 1) (l : Letter) :
    reading ρ (mode l) = if joint l then 1 else -1 := by
  rw [reading,signed_pair]
  cases joint l <;> simp [gibbs,tr]

theorem reference_overlap (r l : Letter) :
    gibbs (absoluteRho (Fin 2)) (mode r * mode l) =
      if atPost r l then 1 else 0 := by
  rw [Identidade.gibbs_absolute]
  cases r <;> cases l <;>
    norm_num [atPost, joint, bits, encode, mode, matD, matS, pauliYMatrix, Matrix.trace,
      Matrix.mul_apply, Fin.sum_univ_two, Complex.I_mul_I]


theorem event_equals_sector (ρ P : M2) (hρ : ρ.trace = 1) (ht : P.trace = 1)
    (hp : P * P = P) (a b : Bool) :
    reading ρ (StarLift418.event P a b) =
      (gibbs (absoluteRho (Fin 2)) (mode (encode a b))).re := by
  rw [StarLift418.event_reading ρ P hρ ht hp, absolute_reading, joint, bits_encode]
  cases a <;> cases b <;> simp [StarLift418.bit]

theorem signed_from_star (ρ P : M2) (hρ : ρ.trace = 1) (ht : P.trace = 1)
    (hp : P * P = P) (a b : Bool) :
    reading ρ (mode (encode a b)) = 2 * reading ρ (StarLift418.event P a b) - 1 := by
  rw [quadratic_sign ρ hρ, StarLift418.event_reading ρ P hρ ht hp, joint, bits_encode]
  cases a <;> cases b <;> norm_num [StarLift418.bit]

end
end ThreeZeros418

#print axioms ThreeZeros418.full_table
#print axioms ThreeZeros418.unique_mark
#print axioms ThreeZeros418.compare_to_one
#print axioms ThreeZeros418.psibit_reads_joint
#print axioms ThreeZeros418.psibit_reads_star
#print axioms ThreeZeros418.star_marks_both
#print axioms ThreeZeros418.all_slots_realized
#print axioms ThreeZeros418.reference_is_unique
#print axioms ThreeZeros418.fixed_reference
#print axioms ThreeZeros418.every_slot_can_be_marked
#print axioms ThreeZeros418.the_output_loses_the_slot
#print axioms ThreeZeros418.sign_D
#print axioms ThreeZeros418.sign_S
#print axioms ThreeZeros418.mode_squared
#print axioms ThreeZeros418.mode_nonzero
#print axioms ThreeZeros418.mode_trace
#print axioms ThreeZeros418.absolute_reading
#print axioms ThreeZeros418.zero_contrast
#print axioms ThreeZeros418.whole_alphabet_modular_fixed
#print axioms ThreeZeros418.opposite_sign
#print axioms ThreeZeros418.signed_pair
#print axioms ThreeZeros418.quadratic_sign
#print axioms ThreeZeros418.reference_overlap
#print axioms ThreeZeros418.event_equals_sector
#print axioms ThreeZeros418.signed_from_star
