import TGLExt.AMargemEOAcoplamento
set_option autoImplicit false
set_option maxHeartbeats 3000000
namespace Pair418
open TGLExt TGLExt.TraducaoTuring TGLExt.AMargemEOAcoplamento
noncomputable section
variable {n : ℕ}

theorem ratio_mul (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ) :
    razao φ r k * feixe φ r k = feixe φ r (k+1) :=
  div_mul_cancel₀ _ (o_feixe_e_positivo φ r hr k).ne'

theorem ratio_up (φ : CNF n) (r : ℝ) (hr : 0 < r) : Monotone (razao φ r) := by
  apply monotone_nat_of_le_succ
  intro k
  let q := razao φ r k
  have var : 0 ≤ feixe φ r (k+1+1) - 2*q * feixe φ r (k+1) + (q*q)*feixe φ r k := by
    unfold feixe
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_nonneg
    intro x _
    let c := custoCNF φ x
    rw [Nat.add_mul (k+1) 1,one_mul,pow_add,Nat.add_mul k 1,one_mul,pow_add]
    have e := mul_nonneg (pow_nonneg hr.le (k*c)) (sq_nonneg (r^c - q))
    dsimp only [c] at e
    linarith only [e]
  change q ≤ feixe φ r (k+1+1) / feixe φ r (k+1)
  rw [le_div_iff₀ (o_feixe_e_positivo φ r hr (k+1))]
  have h : q * feixe φ r k = feixe φ r (k+1) := ratio_mul φ r hr k
  rw [mul_assoc q q,h] at var
  linarith

theorem mass_bound (φ : CNF n) (r : ℝ) (hr : 0 < r) (k : ℕ) :
    feixe φ r (k+1) ≤ (2 : ℝ)^n * (razao φ r k)^(k+1) := by
  have pos : 0 < razao φ r k :=
    div_pos (o_feixe_e_positivo φ r hr _) (o_feixe_e_positivo φ r hr _)
  suffices ∀ j, j ≤ k+1 → feixe φ r j ≤ (2 : ℝ)^n * (razao φ r k)^j from this _ le_rfl
  intro j
  induction j with
  | zero =>
    intro _
    simp [feixe]
  | succ j ih =>
    intro hj
    have e : j ≤ k := by omega
    rw [pow_succ,← ratio_mul φ r hr j]
    calc
      _ ≤ razao φ r k * feixe φ r j :=
        mul_le_mul_of_nonneg_right (ratio_up φ r hr e) (o_feixe_e_positivo φ r hr j).le
      _ ≤ razao φ r k * ((2 : ℝ)^n * razao φ r k ^ j) :=
        mul_le_mul_of_nonneg_left (ih (by omega)) pos.le
      _ = _ := by ring

-- Only n, k, the coupling, and one calibrated reading enter the guard.
def inspectRatio (n k : ℕ) (β z : ℝ) : Option Bool :=
  if 1 - 3*β/4 < z then some true
  else if (2 : ℝ)^n * (z + β/4)^(k+1) < 1 then some false else none

theorem positive_safe (φ : CNF n) (β : ℝ) (h0 : 0 < β) (h1 : β < 1)
    (k : ℕ) (z : ℝ) (cal : |z - razao φ (1-β) k| < β/4)
    (yes : 1 - 3*β/4 < z) : SAT φ := by
  by_contra h
  have a := sem_nome_a_razao_cai φ (1-β) (by linarith) (by linarith) k h
  linarith [(abs_lt.mp cal).2]

theorem negative_safe (φ : CNF n) (β : ℝ) (h1 : β < 1)
    (k : ℕ) (z : ℝ) (cal : |z - razao φ (1-β) k| < β/4)
    (no : (2 : ℝ)^n * (z + β/4)^(k+1) < 1) : ¬ SAT φ := by
  intro sat
  have hr : 0 < 1-β := by linarith
  have lo := com_nome_o_feixe_guarda_o_um φ (1-β) hr.le (k+1) sat
  have pos : 0 < razao φ (1-β) k :=
    div_pos (o_feixe_e_positivo φ _ hr _) (o_feixe_e_positivo φ _ hr _)
  have cmp : razao φ (1-β) k ≤ z+β/4 := by linarith [(abs_lt.mp cal).1]
  apply (not_lt_of_ge ((lo.trans (mass_bound φ _ hr k)).trans _)) no
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ pos.le cmp _) (by positivity)

theorem ratio_correct (φ : CNF n) (β : ℝ) (h0 : 0 < β) (h1 : β < 1)
    (k : ℕ) (z : ℝ) (cal : |z - razao φ (1-β) k| < β/4)
    (b : Bool) (ans : inspectRatio n k β z = some b) : b = true ↔ SAT φ := by
  unfold inspectRatio at ans
  split at ans
  · next yes => cases ans; exact iff_of_true rfl (positive_safe φ β h0 h1 k z cal yes)
  · split at ans
    · next no => cases ans; exact iff_of_false (by decide) (negative_safe φ β h1 k z cal no)
    · contradiction

theorem ratio_deadline (n k : ℕ) (β : ℝ) (h0 : 0 < β) (h1 : β < 1)
    (hk : (n : ℝ) * Real.log 2 < ((k : ℝ)+1)*(β/2)) :
    (2 : ℝ)^n * (1-β/2)^(k+1) < 1 := by
  have hr : 0 < 1-β/2 := by linarith
  have hl : Real.log (1-β/2) ≤ -(β/2) := by
    linarith [Real.log_le_sub_one_of_pos hr]
  have hc := mul_le_mul_of_nonneg_left hl (show (0:ℝ) ≤ (k:ℝ)+1 by positivity)
  rw [← Real.log_lt_log_iff (by positivity) (by norm_num),Real.log_one,
    Real.log_mul (by positivity) (by positivity),Real.log_pow,Real.log_pow]
  push_cast
  linarith

theorem ratio_ready (φ : CNF n) (β : ℝ) (h0 : 0 < β) (h1 : β < 1)
    (k : ℕ) (z : ℝ) (cal : |z - razao φ (1-β) k| < β/4)
    (hk : (n : ℝ) * Real.log 2 < ((k : ℝ)+1)*(β/2)) :
    inspectRatio n k β z ≠ none := by
  unfold inspectRatio
  by_cases yes : 1 - 3*β/4 < z
  · rw [if_pos yes]; simp
  have pos : 0 < razao φ (1-β) k :=
    div_pos (o_feixe_e_positivo φ _ (by linarith) _) (o_feixe_e_positivo φ _ (by linarith) _)
  have hp : 0 ≤ z + β/4 := by linarith [(abs_lt.mp cal).1]
  have no : (2:ℝ)^n * (z+β/4)^(k+1) < 1 :=
    lt_of_le_of_lt (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ hp (show z+β/4 ≤ 1-β/2 by linarith) _) (by positivity))
      (ratio_deadline n k β h0 h1 hk)
  rw [if_neg yes,if_pos no]
  simp

def lastIndex (n : ℕ) (β : ℝ) := ⌊(n:ℝ)*Real.log 2/(β/2)⌋₊

theorem last_index_ok (n : ℕ) (β : ℝ) (h0 : 0 < β) :
    (n : ℝ)*Real.log 2 < ((lastIndex n β : ℝ)+1)*(β/2) := by
  rw [← div_lt_iff₀ (by linarith : 0 < β/2)]
  exact Nat.lt_floor_add_one _

theorem adaptive_ratio (φ : CNF n) (β : ℝ) (h0 : 0 < β) (h1 : β < 1)
    (z : ℕ → ℝ) (cal : ∀ k, |z k - razao φ (1-β) k| < β/4) :
    ∃ d, IsLeast {k | inspectRatio n k β (z k) ≠ none} d ∧ d ≤ lastIndex n β ∧
      ∃ b, inspectRatio n d β (z d) = some b ∧ (b = true ↔ SAT φ) := by
  classical
  have stop := ratio_ready φ β h0 h1 _ _ (cal _) (last_index_ok n β h0)
  have ok : ∃ k, inspectRatio n k β (z k) ≠ none := ⟨_,stop⟩
  let d := Nat.find ok
  have hd : inspectRatio n d β (z d) ≠ none := Nat.find_spec ok
  refine ⟨d,⟨hd,fun k hk => Nat.find_min' ok hk⟩, Nat.find_min' ok stop, ?_⟩
  cases ans : inspectRatio n d β (z d) with
  | none => contradiction
  | some b => exact ⟨b,rfl,ratio_correct φ β h0 h1 d _ (cal d) b ans⟩

end
end Pair418
#print axioms Pair418.ratio_mul
#print axioms Pair418.ratio_up
#print axioms Pair418.mass_bound
#print axioms Pair418.positive_safe
#print axioms Pair418.negative_safe
#print axioms Pair418.ratio_correct
#print axioms Pair418.ratio_deadline
#print axioms Pair418.ratio_ready
#print axioms Pair418.last_index_ok
#print axioms Pair418.adaptive_ratio
