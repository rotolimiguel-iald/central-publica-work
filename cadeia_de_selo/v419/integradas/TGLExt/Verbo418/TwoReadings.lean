import TGLExt.Verbo418.OpenFlow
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
import TGLExt.TheVerbalCoupling
import TGLExt.TheSupersaturation
import TGLExt.OEcoEOPisoDosVazios
import TGLExt.OIndiceEIALD
import TGLExt.Espelho418.EspelhamentoNoKernel
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.OGravitonEAImagemDaLeitura Finset
variable {n : ℕ}

/-- Here k counts calibrated half-lives. The factor 1/2 is not a value for beta. -/
def beam (φ : CNF n) (k : ℕ) : ℝ :=
  ∑ x : Fin n → Bool, (1/2:ℝ)^(k*custoCNF φ x)

theorem beam_pos (φ : CNF n) (k : ℕ) : 0 < beam φ k := by
  unfold beam
  exact Finset.sum_pos (fun x _ => by positivity) Finset.univ_nonempty

theorem zero_survives (φ : CNF n) (k : ℕ) (h : SAT φ) : 1 ≤ beam φ k := by
  obtain ⟨x,hx⟩ := (sat_e_existir_custo_zero φ).mp h
  have eq : (1:ℝ) = (1/2:ℝ)^(k*custoCNF φ x) := by rw [hx,Nat.mul_zero,pow_zero]
  calc
    1 = _ := eq
    _ ≤ beam φ k := Finset.single_le_sum
      (f := fun y => (1/2:ℝ)^(k*custoCNF φ y)) (fun y _ => by positivity) (mem_univ x)

theorem no_name_contracts (φ : CNF n) (k : ℕ) (h : ¬ SAT φ) :
    beam φ (k+1) ≤ 1/2 * beam φ k := by
  unfold beam
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro x _
  have a : 1 ≤ custoCNF φ x := Nat.one_le_iff_ne_zero.mpr
    (fun hx => h ((sat_e_existir_custo_zero φ).mpr ⟨x,hx⟩))
  rw [Nat.add_mul,one_mul,pow_add,mul_comm]
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  simpa using (pow_le_pow_of_le_one (show (0:ℝ) ≤ 1/2 by norm_num)
    (show (1/2:ℝ) ≤ 1 by norm_num) a)

theorem one_block_change (φ : CNF n) :
    beam φ (n+2) - beam φ (n+2+1) ≤ 1/4 := by
  unfold beam
  rw [← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ _x : Fin n → Bool, (1/2:ℝ)^(n+2) := by
      apply Finset.sum_le_sum
      intro x _
      by_cases e : custoCNF φ x = 0
      · rw [e,Nat.mul_zero,Nat.mul_zero,sub_self]; positivity
      · have a := Nat.le_mul_of_pos_right (n+2) (Nat.pos_of_ne_zero e)
        exact (sub_le_self _ (by positivity)).trans
          (pow_le_pow_of_le_one (by norm_num) (by norm_num) a)
    _ = 1/4 := by
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_bool,
        Fintype.card_fin,nsmul_eq_mul]
      push_cast
      rw [pow_add,← mul_assoc,← mul_pow]
      norm_num

def ratio (φ : CNF n) : ℝ := beam φ (n+2+1) / beam φ (n+2)

theorem two_readings (φ : CNF n) :
    (SAT φ → 4/5 ≤ ratio φ) ∧ (¬ SAT φ → ratio φ ≤ 1/2) := by
  have hp := beam_pos φ (n+2)
  constructor
  · intro h
    rw [ratio,le_div_iff₀ hp]
    linarith [zero_survives φ (n+2+1) h,one_block_change φ]
  · intro h
    exact (div_le_iff₀ hp).mpr (no_name_contracts φ (n+2) h)

theorem robust_reading (φ : CNF n) (z : ℝ) (h : |z-ratio φ| < 3/20) :
    SAT φ ↔ 13/20 < z := by
  obtain ⟨lo,hi⟩ := abs_lt.mp h
  constructor
  · intro hs
    linarith [(two_readings φ).1 hs]
  · intro hz
    by_contra hn
    linarith [(two_readings φ).2 hn]

/-- A common amplitude cancels. All words still occur in the definition. -/
def response (φ : CNF n) (d : ℕ → ℝ) (k : ℕ) : ℝ :=
  ∑ x : Fin n → Bool, d (k*custoCNF φ x)

theorem response_law (φ : CNF n) (d : ℕ → ℝ) (fold : ∀ k, 2*d (k+1) = d k) (k : ℕ) :
    response φ d k = d 0 * beam φ k := by
  have hall (m : ℕ) : d m = d 0 * (1/2:ℝ)^m := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [pow_succ]
      linarith [fold m]
  unfold response beam
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl (fun x _ => hall _)

theorem relative_reading (φ : CNF n) (d : ℕ → ℝ) (seed : d 0 ≠ 0)
    (fold : ∀ k, 2*d (k+1) = d k) :
    response φ d (n+2+1) / response φ d (n+2) = ratio φ := by
  rw [response_law φ d fold,response_law φ d fold,mul_div_mul_left _ _ seed]
  rfl

variable {ι : Type} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

theorem dynamic_decision (φ : CNF n) (P : Mat) (h : P * P = P) (i j : ι)
    (a b τ : ℝ) (cal : τ*((a-b)^2/2) = Real.log 2)
    (state : ℕ → Mat) (motion : ∀ k, state (k+1) = fluxoDe P a b τ (state k))
    (seed : gap P (state 0) i j ≠ 0) (z : ℝ)
    (precision : |z - response φ (fun k => gap P (state k) i j) (n+2+1) /
      response φ (fun k => gap P (state k) i j) (n+2)| < 3/20) :
    SAT φ ↔ 13/20 < z := by
  let d := fun k => gap P (state k) i j
  have fold (k : ℕ) : 2*d (k+1) = d k := by
    dsimp [d]
    rw [motion]
    exact half_life h (state k) a b τ i j cal
  rw [relative_reading φ d seed fold] at precision
  exact robust_reading φ z precision

end Verbo418

