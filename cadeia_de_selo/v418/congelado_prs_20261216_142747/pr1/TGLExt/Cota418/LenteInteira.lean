import TGLExt.Cota418.RelogioPago
import TGLExt.Cota418.CorteUnario
import TGLExt.ALenteDeFresnel

/-! Exact integer representation of the partition. Encoding length,
    counted search work and the number of TM2 steps are different measures. -/
set_option autoImplicit false
namespace Lens418
open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda TGLExt.ALenteDeFresnel
open TGLExt.OTetoDoCorte TGLExt.CorteUnario PaidCut418
noncomputable section

theorem unary_budget (f : List (List (ℕ × Bool))) :
    (solve f).2 ≤ budget (size f) (1 + 2^Nat.sqrt (2 * size f)) :=
  paid f _ fun k _ => (a_camada_cabe_no_corte f k).trans
    (Nat.add_le_add_left (Nat.pow_le_pow_right (by decide : 0 < 2) (width_sqrt f k)) 1)

def aperture (n : ℕ) : ℝ := (↑(n+1 : ℕ) : ℝ) * Real.log 2
def radix (n : ℕ) : ℕ := 2^(n+1)
def image {n : ℕ} (m : ℕ) (c : (Fin n → Bool) → ℕ) : ℕ :=
  ∑ x, radix n ^ (m-c x)

theorem clear (n : ℕ) (c : (Fin n → Bool) → ℕ) : cauda c (aperture n) < 1 := by
  apply (o_tetelestai_e_a_cauda_abaixo_de_um n (aperture n)).mpr
  unfold aperture
  exact mul_lt_mul_of_pos_right (by simp) (Real.log_pos (by norm_num))

theorem bits {n : ℕ} (m : ℕ) (c : (Fin n → Bool) → ℕ) :
    image m c < 2^((n+1)*(m+1)) := by
  have bound : image m c ≤ 2^n * radix n ^ m := by
    calc
      _ ≤ ∑ _x : (Fin n → Bool), radix n ^ m :=
        Finset.sum_le_sum (fun x _ => Nat.pow_le_pow_right
          (by unfold radix; positivity) (Nat.sub_le m (c x)))
      _ = _ := by simp
  have h : 2^n < radix n := by
    unfold radix
    rw [pow_succ]
    have pos : 0 < 2^n := by positivity
    omega
  rw [pow_mul, pow_succ]
  exact bound.trans_lt (by
    change 2^n * radix n ^ m < radix n ^ m * radix n
    rw [mul_comm (radix n ^ m)]
    exact Nat.mul_lt_mul_of_pos_right h (by unfold radix; positivity))

theorem one_term (n m k : ℕ) (h : k ≤ m) :
    ((radix n : ℝ) ^ (m-k)) / (radix n : ℝ)^m =
      Real.exp (-(aperture n * k)) := by
  have he : Real.exp (aperture n) = (radix n : ℝ) := by
    unfold aperture radix
    rw [Real.exp_nat_mul, Real.exp_log (by norm_num)]
    norm_cast
  have hp : 0 < (radix n : ℝ) := he ▸ Real.exp_pos _
  rw [Real.exp_neg, mul_comm (aperture n),Real.exp_nat_mul,he]
  have H : (radix n : ℝ)^(m-k) * (radix n : ℝ)^k = (radix n : ℝ)^m := by
    rw [← pow_add, Nat.sub_add_cancel h]
  field_simp
  exact H

theorem exact_image {n : ℕ} (m : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∀ x, c x ≤ m) :
    (image m c : ℝ) / (radix n : ℝ)^m = particao c (aperture n) := by
  unfold image particao
  rw [Nat.cast_sum,Finset.sum_div]
  apply Finset.sum_congr rfl
  intro x _
  rw [Nat.cast_pow]
  exact one_term n m _ (h x)

theorem integer_threshold {n : ℕ} (m : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∀ x, c x ≤ m) :
    (∃ x, c x = 0) ↔ radix n ^ m ≤ image m c := by
  have hp : 0 < (radix n : ℝ)^m := by unfold radix; positivity
  rw [a_abertura_nitida_le_o_sentido c _ (clear n c),← exact_image m c h,
    le_div_iff₀ hp,one_mul]
  norm_cast

theorem exact_count {n : ℕ} (m : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∀ x, c x ≤ m) :
    ⌊(image m c : ℝ) / (radix n : ℝ)^m⌋₊ =
      (Finset.univ.filter (fun x => c x = 0)).card := by
  rw [exact_image m c h]
  exact na_abertura_nitida_a_imagem_conta_os_nomes c _ (clear n c)

theorem integer_division (a b : ℕ) (hb : 0 < b) :
    ⌊(a : ℝ) / (b : ℝ)⌋₊ = a / b := by
  have h : (0:ℝ) < b := by exact_mod_cast hb
  have e (k : ℕ) : k ≤ ⌊(a : ℝ) / (b : ℝ)⌋₊ ↔ k ≤ a/b := by
    rw [Nat.le_floor_iff (by positivity),le_div_iff₀ h,Nat.le_div_iff_mul_le hb]
    norm_cast
  exact le_antisymm ((e _).mp le_rfl) ((e _).mpr le_rfl)

/-- No real exponential, floating point or rounding oracle is required. -/
theorem top_digit {n : ℕ} (m : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∀ x, c x ≤ m) :
    image m c / radix n ^ m =
      (Finset.univ.filter (fun x => c x = 0)).card := by
  rw [← integer_division _ _ (by unfold radix; positivity),Nat.cast_pow]
  exact exact_count m c h

/-- Weighted merge for two branches with common continuation. -/
theorem common_suffix (b p q : ℕ) {α : Type} [Fintype α] (future : α → ℕ) :
    (∑ x, b ^ (p + future x)) + (∑ x, b ^ (q + future x)) =
      (b^p + b^q) * (∑ x, b ^ future x) := by
  simp only [pow_add, add_mul,Finset.mul_sum,Finset.sum_add_distrib]

end
end Lens418

#print axioms Lens418.unary_budget
#print axioms Lens418.clear
#print axioms Lens418.bits
#print axioms Lens418.one_term
#print axioms Lens418.exact_image
#print axioms Lens418.integer_threshold
#print axioms Lens418.exact_count
#print axioms Lens418.integer_division
#print axioms Lens418.top_digit
#print axioms Lens418.common_suffix
