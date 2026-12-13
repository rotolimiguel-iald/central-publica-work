import HalfNatJonesContraction
import TGLExt.AContagemEACarga
import TGLExt.ATetelestaiNaTM2

set_option autoImplicit false
namespace GoalPNP.ExactReturnInteger

open TGLExt.TraducaoTuring TGLExt.AContagemEACarga

noncomputable def charge (n : ℕ) : ℝ := ((n + 1 : ℕ) : ℝ) * Real.log 2
def places (n m : ℕ) := (n + 1) * m

/-- Reference numerator for the complete field. Summing its terms is only a
semantic specification of the classical register. -/
def numerator {n : ℕ} (φ : CNF n) : ℕ :=
  ∑ x : Fin n → Bool, 2 ^ places n (φ.length - custoCNF φ x)

theorem weight_scaled (n m k : ℕ) (hk : k ≤ m) :
    Real.exp (-(charge n * k)) * (2 : ℝ) ^ places n m = (2 : ℝ) ^ places n (m - k) := by
  have split : places n m = places n (m-k) + places n k := by
    unfold places
    rw [← Nat.mul_add, Nat.sub_add_cancel hk]
  have load : charge n * k = (places n k : ℝ) * Real.log 2 := by
    unfold charge places
    push_cast
    ring
  rw [load, Real.exp_neg, Real.exp_nat_mul, Real.exp_log (by norm_num : 0 < (2:ℝ)), split, pow_add]
  field_simp

theorem partition_scaled {n : ℕ} (φ : CNF n) :
    particao (custoCNF φ) (charge n) * (2 : ℝ) ^ places n φ.length = numerator φ := by
  unfold particao numerator
  rw [Finset.sum_mul]
  push_cast
  apply Finset.sum_congr rfl
  exact fun x _ => weight_scaled n φ.length _ (List.countP_le_length ..)

/-- One comparison of natural numbers suffices at the selected load. -/
theorem verdict {n : ℕ} (φ : CNF n) :
    SAT φ ↔ 2 ^ places n φ.length ≤ numerator φ := by
  have gap : (n : ℝ) * Real.log 2 < charge n := by
    simp only [charge, Nat.cast_add, Nat.cast_one, add_mul, one_mul]
    linarith [Real.log_pos (by norm_num : (1 : ℝ) < 2)]
  rw [(a_contagem_e_a_carga_para_formulas n (charge n)).2 gap φ]
  have pos : 0 < (2 : ℝ) ^ places n φ.length := by positivity
  rw [← mul_le_mul_iff_left₀ pos, partition_scaled, one_mul]
  norm_cast

/-- The register fits in n + (n+1)m + 1 bits including both endpoints. -/
theorem numerator_fits {n : ℕ} (φ : CNF n) :
    numerator φ < 2 ^ (n + places n φ.length + 1) := by
  have bound : numerator φ ≤ ∑ _x : Fin n → Bool, 2 ^ places n φ.length := by
    apply Finset.sum_le_sum
    intro x _
    exact Nat.pow_le_pow_right (by decide) (Nat.mul_le_mul_left _ (Nat.sub_le ..))
  calc
    numerator φ ≤ _ := bound
    _ = 2 ^ (n + places n φ.length) := by simp [pow_add]
    _ < _ := Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self _)

theorem exact_contraction {n : ℕ} (t : ℝ) (φ : CNF n) :
    HalfNatJonesContraction.contract t n (fun x =>
      (Real.exp (-(charge n * (custoCNF φ x : ℝ))) : ℂ)) =
      (numerator φ : ℂ) / (2 : ℂ) ^ (n + places n φ.length) := by
  rw [HalfNatJonesContraction.contraction_partition]
  have exactZ := partition_scaled φ
  have h : particao (custoCNF φ) (charge n) / (2 : ℝ)^n =
      (numerator φ : ℝ) / (2 : ℝ)^(n + places n φ.length) := by
    rw [pow_add, ← exactZ]
    field_simp
  rw [h]
  push_cast
  rfl

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

/-- Size and final comparison on the pinned raw input. The space to write the
answer register and the time to obtain its value are separate quantities. -/
theorem raw_register (f : FormulaCrua) :
    let φ := paraCNF f
    let N := (codificaSoFormula f).length
    let D := 2 ^ places (nomesDaFita f) φ.length
    numerator φ < 2 ^ ((N+1)^2) ∧
      decide (D ≤ numerator φ) = decideSAT f := by
  dsimp only
  have n_bound : nomesDaFita f ≤ (codificaSoFormula f).length := by
    simp [nomesDaFita, codificaSoFormula, codificaEntrada, codificaBits]
  have m_bound : (paraCNF f).length ≤ (codificaSoFormula f).length := by
    simp only [paraCNF, List.length_map]
    have l := o_comprimento_da_fita_da_formula f
    unfold nomesDaFita at n_bound
    omega
  constructor
  · apply (numerator_fits (paraCNF f)).trans_le
    apply Nat.pow_le_pow_right (by decide)
    unfold places
    have prod := Nat.mul_le_mul (Nat.add_le_add_right n_bound 1) m_bound
    nlinarith
  · apply Bool.eq_iff_iff.mpr
    simp only [decideSAT, decide_eq_true_eq, TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru,
      ← verdict, sat_cru_sse_sat]

end GoalPNP.ExactReturnInteger

#print axioms GoalPNP.ExactReturnInteger.weight_scaled
#print axioms GoalPNP.ExactReturnInteger.partition_scaled
#print axioms GoalPNP.ExactReturnInteger.verdict
#print axioms GoalPNP.ExactReturnInteger.numerator_fits
#print axioms GoalPNP.ExactReturnInteger.exact_contraction
#print axioms GoalPNP.ExactReturnInteger.raw_register
