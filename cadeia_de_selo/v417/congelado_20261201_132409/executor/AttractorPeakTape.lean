import AttractorPeakSAT
import TGLExt.ATetelestaiNaTM2
import CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

namespace GoalPNP.AttractorPeakTape

open Turing TGLExt TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open AttractorPeakSAT

noncomputable def halfTime (c : TGLCoupling) : ℝ := (1/2) / c.beta

theorem halfTime_charge (c : TGLCoupling) : halfTime c * c.beta = 1/2 :=
  div_mul_cancel₀ _ (ne_of_gt c.beta_pos)

noncomputable def rawPeak (c : TGLCoupling) (f : FormulaCrua) : ℝ :=
  peak (paraCNF f) (Fintype.equivFin (Fin (nomesDaFita f) → Bool)).symm c.beta (halfTime c)

def digitBit (d : Fin 5) : Bool := decide (d.val = 4)

theorem read_digit (c : TGLCoupling) (f : FormulaCrua) (d : Fin 5)
    (accuracy : |(d.val : ℝ)/4 - rawPeak c f| < 1/6) : digitBit d = decideSAT f := by
  classical
  have ht := half_nat_read (paraCNF f) (Fintype.equivFin (Fin (nomesDaFita f) → Bool)).symm
    c.beta (halfTime c) ((d.val : ℝ)/4) (halfTime_charge c) accuracy
  have hd : d.val = 4 ↔ (5:ℝ)/6 < (d.val : ℝ)/4 := by
    constructor
    · intro h; rw [h]; norm_num
    · intro h
      have lb : (3:ℝ) < d.val := by linarith
      have lt : 3 < d.val := by exact_mod_cast lb
      omega
  apply Bool.eq_iff_iff.mpr
  simp only [digitBit,decideSAT,decide_eq_true_eq]
  exact hd.trans (ht.trans ((sat_cru_sse_sat f).symm.trans
    (TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru f).symm))

private def Alphabet : Bool → Type
  | false => Fin 5
  | true => Bool

/-- One outer TM2 instruction converts the single digit to its one-symbol Boolean output. -/
def thresholdMachine : FinTM2 where
  K := Bool
  k₀ := false
  k₁ := true
  Γ := Alphabet
  Γk₀Fin := inferInstanceAs (Fintype (Fin 5))
  Λ := Unit
  main := ()
  σ := Bool
  initialState := false
  m _ := .pop false (fun _ d => d.any digitBit)
    (.push true id (.load (fun _ => false) .halt))

def digitRun (d : Fin 5) :
    TM2OutputsInTime thresholdMachine [d] (some [digitBit d]) 1 := by
  refine ⟨⟨1,?_⟩,Nat.le_refl _⟩
  change thresholdMachine.step (initList thresholdMachine [d]) = some (haltList thresholdMachine _)
  simp [FinTM2.step, TM2.step, TM2.stepAux, thresholdMachine, initList, haltList,
    List.head?, List.tail, Option.any]
  congr
  funext k
  cases k <;> rfl

noncomputable def threshold :
    TM2ComputableInPolyTime (fun d : Fin 5 => [d]) codificaSaida digitBit where
  tm := thresholdMachine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 1
  outputsFun d := by
    change TM2OutputsInTime thresholdMachine [d] (some [digitBit d]) _
    simpa using digitRun d

/-- The open premise is the physical production of the digit from just the encoded formula. -/
theorem frontier_of_digit_writer (c : TGLCoupling) (sample : FormulaCrua → Fin 5)
    (writer : TM2ComputableInPolyTime codificaSoFormula (fun d : Fin 5 => [d]) sample)
    (accuracy : ∀ f, |((sample f).val : ℝ)/4 - rawPeak c f| < 1/6) : AFronteira := by
  have h : digitBit ∘ sample = decideSAT := funext (fun f => read_digit c f (sample f) (accuracy f))
  unfold AFronteira
  rw [← h]
  exact Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch writer threshold

end GoalPNP.AttractorPeakTape

#print axioms GoalPNP.AttractorPeakTape.halfTime_charge
#print axioms GoalPNP.AttractorPeakTape.read_digit
#print axioms GoalPNP.AttractorPeakTape.digitRun
#print axioms GoalPNP.AttractorPeakTape.frontier_of_digit_writer
