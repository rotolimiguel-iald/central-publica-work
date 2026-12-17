import TGLExt.Oficina418.TresZeros
import TGLExt.Residuo418.NoTable
import TGLExt.Residuo418.Fold

/- Use the previously typed star bit, the XOR readout and the actual
   two cofactor answers. The syntactic test never asks for these answers. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Basin418
open TGLExt.Psibit TGLExt.AndToffoliPsibit TGLExt.XorPsibit
open TGLExt.AFronteiraNaLinguaClassica ThreeZeros418 IALD.PsiBitNaFronteira

def commonBit (a b : Bool) := readVerb (codeAmp (andAngle a b))
def oddBit (a b : Bool) := readVerb (codeAmp (transportedAngle a b))

theorem star_and_difference (a b : Bool) :
    commonBit a b = joint (encode a b) ∧
    (a || b) = (commonBit a b || oddBit a b) ∧
    ((a || b) = commonBit a b ↔ oddBit a b = false) ∧
    (oddBit a b = false ↔ a = b) := by
  refine ⟨psibit_reads_joint a b,?_⟩
  unfold commonBit oddBit
  rw [and_read_by_psibit,xor_read_by_psibit]
  exact one_bit _ _

def face (i : Nat) (f : Exist418.Formula) (b : Bool) := readName (fixAt i b f)

theorem existence_bit (i : Nat) (f : Exist418.Formula) :
    readName f = (face i f false || face i f true) := by
  apply Bool.eq_iff_iff.mpr
  simp only [face,Bool.or_eq_true,reads_all]
  exact project_name i f

theorem star_decides_iff (i : Nat) (f : Exist418.Formula) :
    readName f = commonBit (face i f false) (face i f true) ↔
    oddBit (face i f false) (face i f true) = false := by
  rw [existence_bit i f]
  exact (star_and_difference _ _).2.2.1

theorem before_reading (i : Nat) (f : Exist418.Formula) (e : matchPair i f) :
    oddBit (face i f false) (face i f true) = false ∧
    readName f = joint (encode (face i f false) (face i f true)) ∧
    readName f = face i f false := by
  have z : oddBit (face i f false) (face i f true) = false := by
    apply (star_and_difference _ _).2.2.2.mpr
    apply Bool.eq_iff_iff.mpr
    simp only [face,reads_all]
    exact matched i f e
  refine ⟨z,((star_decides_iff i f).mpr z).trans (star_and_difference _ _).1,?_⟩
  apply Bool.eq_iff_iff.mpr
  simp only [face,reads_all]
  exact (single_read _ _ e).1

theorem single_literal :
    ¬ matchPair 0 [[(0,true)]] ∧
    (fixAt 0 false [[(0,true)]] = [[]]) ∧ (fixAt 0 true [[(0,true)]] = []) := by
  unfold matchPair
  decide

end Basin418
end

#print axioms Basin418.star_and_difference
#print axioms Basin418.existence_bit
#print axioms Basin418.star_decides_iff
#print axioms Basin418.before_reading
#print axioms Basin418.single_literal
