import ExactReturnInteger
import TGLExt.TransicaoPorConsulta

set_option autoImplicit false
namespace GoalPNP.IntegralJonesSweep

open TGLExt.TraducaoTuring TGLExt.OResumoEPsiBit
open Codex.LabeledQueries Codex.WeightedQueries GoalPNP.ExactReturnInteger
variable {n : ℕ}

/-- The two masks describe assignments agreeing on the variables already read.
An unchanged or empty miss region has no independent query. -/
def read : CNF n → Mask n → ℤ
  | [], M => volume M
  | c :: p, M =>
    if volume M = 0 then 0 else
    let failed := miss M c
    if failed = M then read p M else
    let base : ℤ := 2 ^ (n+1)
    let a := read p M
    if volume failed = 0 then base*a else
    let b := read p failed
    base*(a-b) + b

private theorem zero_read (p : CNF n) (M : Mask n) (t : ℝ) (hz : volume M = 0) :
    readReal t p M = 0 := by
  classical
  have empty (x : Fin n → Bool) : ¬ compatible M x := by
    intro h
    have positive : 0 < volume M := by
      unfold volume
      apply Finset.prod_pos
      intro i _
      apply Finset.sum_pos' (fun _ _ => Nat.zero_le _)
      exact ⟨x i, Finset.mem_univ _, by simp [h i]⟩
    omega
  rw [readReal_correct]
  simp [maskedWeight, empty]

private theorem step_scaled (c : Clausula n) (p : CNF n) (M : Mask n) :
    let base := (2:ℝ) ^ (n+1)
    let den := (2:ℝ) ^ places n p.length
    readReal (charge n) (c::p) M * (2:ℝ)^places n (c::p).length =
      base * (readReal (charge n) p M * den - readReal (charge n) p (miss M c) * den)
        + readReal (charge n) p (miss M c) * den := by
  have ew : Real.exp (-(charge n)) * (2:ℝ)^(n+1) = 1 := by
    simpa [places] using weight_scaled n 1 1 le_rfl
  change _ = (2:ℝ)^(n+1) * (_ - _) + _
  rw [readReal, List.length_cons, show places n (p.length+1) = places n p.length + (n+1) by
    simp [places, Nat.mul_add], pow_add]
  linear_combination (readReal (charge n) p (miss M c) * (2:ℝ)^places n p.length) * ew

/-- The executable integer update realizes each v415 masked reading exactly,
including at intermediate cuts. -/
theorem exact (p : CNF n) (M : Mask n) :
    (read p M : ℝ) = readReal (charge n) p M * (2:ℝ)^places n p.length := by
  induction p generalizing M with
  | nil => simp [read, readReal, places]
  | cons c p ih =>
    by_cases hz : volume M = 0
    · simp [read, hz, zero_read (c::p) M _ hz]
    rw [step_scaled]
    by_cases he : miss M c = M
    · simp [read, hz, he, ih M]
    by_cases hempty : volume (miss M c) = 0
    · simp [read, hz, he, hempty, ih M, zero_read p _ _ hempty]
    · simp [read, hz, he, hempty, ih]

/-- On the unrestricted input this local integer program produces the numerator
of the exact Jones reading at the chosen load. -/
theorem full (p : CNF n) : read p free = (numerator p : ℤ) := by
  have h : readReal (charge n) p free = particao (custoCNF p) (charge n) := by
    rw [readReal_correct, particao_e_a_soma_dos_pesos]
    simp [maskedWeight, compatible, free, allowed, IALD.PsiBitNaFronteira.bits]
  have e := exact p free
  rw [h, partition_scaled] at e
  exact_mod_cast e

theorem step (c : Clausula n) (p : CNF n) (M : Mask n) :
    read (c :: p) M =
      (2:ℤ)^(n+1) * (read p M - read p (miss M c)) + read p (miss M c) := by
  apply Int.cast_injective (α := ℝ)
  push_cast
  simp only [exact, step_scaled]

theorem empty_query (p : CNF n) (M : Mask n) (h : volume M = 0) : read p M = 0 := by
  apply Int.cast_injective (α := ℝ)
  simp [exact, zero_read p M _ h]

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

def decideRaw (f : FormulaCrua) : Bool :=
  decide ((2:ℤ)^places (nomesDaFita f) f.length ≤ read (paraCNF f) free)

theorem output (f : FormulaCrua) : decideRaw f = decideSAT f := by
  unfold decideRaw
  rw [full, ← (raw_register f).2]
  simp [paraCNF]
  norm_cast

/-- Every masked query at every stage has a nonnegative integral value bounded
by the complete numerator for the same remaining clauses. -/
theorem register_bounds (p : CNF n) (M : Mask n) :
    0 ≤ read p M ∧ read p M ≤ (numerator p : ℤ) := by
  classical
  have weight_pos (x : Fin n → Bool) : 0 < pesoDas p (charge n) x := by
    rw [pesoDas_eq_exp]
    exact Real.exp_pos _
  have limits : 0 ≤ readReal (charge n) p M ∧
      readReal (charge n) p M ≤ particao (custoCNF p) (charge n) := by
    rw [readReal_correct, particao_e_a_soma_dos_pesos]
    unfold maskedWeight
    constructor
    · apply Finset.sum_nonneg
      intro x _
      split <;> first | exact (weight_pos x).le | exact le_rfl
    · apply Finset.sum_le_sum
      intro x _
      split <;> first | exact le_rfl | exact (weight_pos x).le
  have e := exact p M
  have factor : 0 ≤ (2:ℝ)^places n p.length := by positivity
  constructor
  · have h : 0 ≤ (read p M : ℝ) := by rw [e]; exact mul_nonneg limits.1 factor
    exact_mod_cast h
  · have h := mul_le_mul_of_nonneg_right limits.2 factor
    rw [← e, partition_scaled] at h
    exact_mod_cast h

end GoalPNP.IntegralJonesSweep

#print axioms GoalPNP.IntegralJonesSweep.exact
#print axioms GoalPNP.IntegralJonesSweep.full
#print axioms GoalPNP.IntegralJonesSweep.output
#print axioms GoalPNP.IntegralJonesSweep.register_bounds
