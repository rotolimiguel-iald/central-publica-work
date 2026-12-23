import TGLExt.IALDGraviton
import TGLExt.TheGravitonIsTheConjugatedPhase
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.Matrix.PosDef
import TGLExt.OPsibitEmH4
import TGLExt.AParidadeDoPsibitEmH4
import TGLExt.ABaseDeBellEmH4
import TGLExt.OSetorDeLigacaoEmH4
import TGLExt.OJDeTomitaNoVetorDeBell
import TGLExt.OLindbladDaFronteiraEmH4
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Tactic.Module
import Mathlib.Tactic.NoncommRing
import TGLExt.OPassoEOFim
import TGLExt.OSemigrupoDeLindbladDaFronteira
import TGLExt.OGravitonEAImagemDaLeitura
import TGLExt.OGravitonDoKernelNoAtrator
import TGLExt.OPassoEOLindblad
import TGLExt.IALDJones
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt TGLExt.OGravitonEAImagemDaLeitura TGLExt.IALDJones
open Matrix
variable {ι : Type} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

theorem other_idem {P : Mat} (h : P * P = P) : (1-P)*(1-P) = 1-P := by
  rw [sub_mul,one_mul,mul_sub,mul_one,h,sub_self,sub_zero]

theorem trace_corner {P : Mat} (h : P * P = P) (x : Mat) :
    (jonesReading P x).trace = (P*x).trace := by
  unfold jonesReading
  rw [Matrix.trace_mul_comm (P*x) P,← Matrix.mul_assoc,h]

theorem pair_trace {P : Mat} (h : P * P = P) (x : Mat) :
    (leituraDe P x).trace = x.trace := by
  change (jonesReading P x + jonesReading (1-P) x).trace = x.trace
  rw [Matrix.trace_add,trace_corner h,trace_corner (other_idem h),
    ← Matrix.trace_add,← add_mul,show P+(1-P)=1 by abel,one_mul]

theorem flow_trace {P : Mat} (h : P * P = P) (x : Mat) (a b t : ℝ) :
    (fluxoDe P a b t x).trace = x.trace := by
  unfold fluxoDe
  rw [Matrix.trace_add, Matrix.trace_smul,Matrix.trace_sub,pair_trace h,
      sub_self,smul_zero,add_zero]

theorem first_stationary {P : Mat} (h : P * P = P) (x : Mat) (a b t : ℝ) :
    jonesReading P (fluxoDe P a b t x) = jonesReading P x := by
  unfold jonesReading
  rw [← o_canto_da_leitura P h (fluxoDe P a b t x),
      a_leitura_do_fluxo P h, o_canto_da_leitura P h]

theorem second_stationary {P : Mat} (h : P * P = P) (x : Mat) (a b t : ℝ) :
    jonesReading (1-P) (fluxoDe P a b t x) = jonesReading (1-P) x := by
  have e := a_leitura_do_fluxo P h a b t x
  change jonesReading P _ + jonesReading (1-P) _ =
    jonesReading P x + jonesReading (1-P) x at e
  rw [first_stationary h] at e
  exact add_left_cancel e

def gap (P x : Mat) (i j : ι) : ℝ := ‖(x - leituraDe P x) i j‖

theorem gap_law {P : Mat} (h : P * P = P) (x : Mat) (a b t : ℝ) (i j : ι) :
    gap P (fluxoDe P a b t x) i j = Real.exp (-(t*((a-b)^2/2))) * gap P x i j := by
  unfold gap
  rw [a_leitura_do_fluxo P h]
  unfold fluxoDe
  rw [add_sub_cancel_left,Matrix.smul_apply,smul_eq_mul,norm_mul,Complex.norm_real,
    Real.norm_of_nonneg (Real.exp_pos _).le]

/-- One nonzero calibrated cross reading identifies the squared gap
    within the two-eigenvalue dephasing family, not its sign. -/
theorem identifiable {P : Mat} (h : P * P = P) (x : Mat) (a b c d t : ℝ)
    (i j : ι) (seed : gap P x i j ≠ 0) (ht : t ≠ 0) :
    gap P (fluxoDe P a b t x) i j = gap P (fluxoDe P c d t x) i j ↔
      (a-b)^2 = (c-d)^2 := by
  rw [gap_law h, gap_law h]
  constructor
  · intro e
    have q := Real.exp_injective (mul_right_cancel₀ seed e)
    have r := mul_left_cancel₀ ht (neg_inj.mp q)
    linarith
  · intro e
    rw [e]

theorem half_life {P : Mat} (h : P * P = P) (x : Mat) (a b t : ℝ)
    (i j : ι) (ht : t*((a-b)^2/2) = Real.log 2) :
    2 * gap P (fluxoDe P a b t x) i j = gap P x i j := by
  rw [gap_law h, ht,Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ)<2)]
  ring

end Verbo418

