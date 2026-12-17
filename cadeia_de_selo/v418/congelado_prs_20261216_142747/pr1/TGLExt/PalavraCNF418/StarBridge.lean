import TGLExt.PalavraCNF418.UnitaryPair
import TGLExt.Residuo418.ClockStar

/-! Relate the H4 gate to the two cofactor answers of ClockStar and to the
    distinct complementary-witness evaluation of the literal star. -/
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace Hilbert418
open TGLExt.OPsibitEmH4 TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AEstrela TGLExt.XorPsibit
open IALD.PsiBitNaFronteira ThreeZeros418 Basin418
open scoped InnerProductSpace
noncomputable section

theorem odd_is_xor (a b : Bool) : oddBit a b = xor a b :=
  xor_read_by_psibit a b

theorem joint_as_inner (a b : Bool) :
    ⟪gate (ket (a,b)),ket (true,false)⟫_ℂ =
      if joint (encode a b) then (1 : ℂ) else 0 := by
  rw [on_kets,o_produto_dos_estados]
  cases a <;> cases b <;> rfl

theorem both_channels (a b : Bool) :
    gate (ket (a,b)) = ket (a,oddBit a b) ∧
    gate (ket (a,oddBit a b)) = ket (a,b) ∧
    commonBit a b = joint (encode a b) ∧
    (commonBit a b || oddBit a b) = (a || b) := by
  have h : gate (ket (a,b)) = ket (a,oddBit a b) := by
    rw [odd_is_xor,on_kets]
  exact ⟨h,by rw [← h,restores],(star_and_difference a b).1,
    (star_and_difference a b).2.1.symm⟩

def pairState (i : Nat) (f : Exist418.Formula) : H4 :=
  ket (face i f false,face i f true)

def difference (i : Nat) (f : Exist418.Formula) : Bool :=
  oddBit (face i f false) (face i f true)

theorem cofactor_bridge (i : Nat) (f : Exist418.Formula) :
    gate (pairState i f) = ket (face i f false,difference i f) ∧
    gate (ket (face i f false,difference i f)) = pairState i f ∧
    readName f = (face i f false || difference i f) ∧
    (readName f = joint (encode (face i f false) (face i f true)) ↔
      difference i f = false) := by
  have hb := both_channels (face i f false) (face i f true)
  refine ⟨hb.1,hb.2.1,?_,?_⟩
  · rw [existence_bit i f,difference,odd_is_xor,answer_with_reference]
  · rw [← hb.2.2.1]
    exact star_decides_iff i f

theorem matched_state (i : Nat) (f : Exist418.Formula) (h : matchPair i f) :
    gate (pairState i f) = ket (readName f,false) := by
  have before := before_reading i f h
  rw [(cofactor_bridge i f).1,difference,before.1,before.2.2]

/-- The two concrete formulas without clauses and with one empty clause
    have equal difference but opposite answers. -/
theorem difference_no_reader (i : Nat) (d : Bool → Bool) :
    ¬ (∀ f : Exist418.Formula, d (difference i f) = readName f) := by
  intro h
  have sat : readName [] = true := (reads_all _).2 ⟨[],rfl⟩
  have unsat : readName [[]] = false := by
    apply Bool.eq_false_iff.mpr
    intro yes
    obtain ⟨x,hx⟩ := (reads_all _).1 yes
    simp [verificaNaFita] at hx
  have h0 : difference i [] = false := (before_reading i [] (by rfl)).1
  have h1 : difference i [[]] = false := (before_reading i [[]] (by rfl)).1
  have yes := h []
  have no := h [[]]
  rw [sat,h0] at yes
  rw [unsat,h1] at no
  exact Bool.false_ne_true (no.symm.trans yes)

/-- For the star evaluated at complementary tapes, the unique marked
    slot becomes the (true,false) coordinate after the same gate. -/
theorem star_as_inner (f : StarLift418.Formula) (w : List Bool) :
    ⟪gate (ket (verificaNaFita f w,verificaNaFita f (w.map not))),
      ket (true,false)⟫_ℂ =
      if verificaNaFita (estrela f) w then (1 : ℂ) else 0 := by
  rw [joint_as_inner,← psibit_reads_joint,psibit_reads_star]

end
end Hilbert418

#print axioms Hilbert418.odd_is_xor
#print axioms Hilbert418.joint_as_inner
#print axioms Hilbert418.both_channels
#print axioms Hilbert418.cofactor_bridge
#print axioms Hilbert418.matched_state
#print axioms Hilbert418.difference_no_reader
#print axioms Hilbert418.star_as_inner
