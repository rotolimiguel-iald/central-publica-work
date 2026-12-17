import TGLExt.Verbo418.TwoReadings
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.OGravitonEAImagemDaLeitura Finset
variable {n : ℕ}

theorem one_word (n c : ℕ) :
    9*(1/2:ℝ)^((n+2)*c) - 10*(1/2:ℝ)^((n+2+1)*c) ≤ 4*(1/2:ℝ)^(n+2) := by
  match c with
  | 0 =>
    simp only [Nat.mul_zero,pow_zero]
    linarith [show (0:ℝ) < (1/2:ℝ)^(n+2) by positivity]
  | 1 => rw [Nat.mul_one,Nat.mul_one,pow_succ _ (n+2)]; linarith
  | r+2 =>
    have he : (n+2)+2 ≤ (n+2)*(r+2) := by nlinarith
    have le := pow_le_pow_of_le_one (show (0:ℝ) ≤ 1/2 by norm_num)
      (show (1/2:ℝ) ≤ 1 by norm_num) he
    rw [pow_add _ (n+2) 2] at le
    linarith [show (0:ℝ) < (1/2:ℝ)^(n+2) by positivity,
      show (0:ℝ) < (1/2:ℝ)^((n+2+1)*(r+2)) by positivity]

theorem survives_strong (φ : CNF n) (hs : SAT φ) : 9/10 < ratio φ := by
  classical
  obtain ⟨w,hw⟩ := (sat_e_existir_custo_zero φ).mp hs
  let u : ℝ := 4*(1/2:ℝ)^(n+2)
  have pos : 0 < u := by unfold u; positivity
  have each (x : Fin n → Bool) :
      9*(1/2:ℝ)^((n+2)*custoCNF φ x) - 10*(1/2:ℝ)^((n+2+1)*custoCNF φ x) +
      (if x = w then 1+u else 0) ≤ u := by
    by_cases hh : x = w
    · subst x
      rw [if_pos rfl,hw,Nat.mul_zero,Nat.mul_zero,pow_zero]
      linarith
    · rw [if_neg hh,add_zero]
      exact one_word n _
  have mass : (∑ _x : Fin n → Bool, u) = 1 := by
    rw [Finset.sum_const,Finset.card_univ,Fintype.card_fun,Fintype.card_bool,
      Fintype.card_fin,nsmul_eq_mul]
    push_cast
    unfold u
    rw [pow_add]
    have cancel : (2:ℝ)^n * (1/2:ℝ)^n = 1 := by rw [← mul_pow]; norm_num
    linear_combination cancel
  have e := (Finset.sum_le_sum (s := Finset.univ) (fun x _ => each x)).trans_eq mass
  rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum] at e
  have single : (∑ x : Fin n → Bool, if x = w then 1+u else 0) = 1+u := by simp
  rw [single] at e
  change 9*beam φ (n+2) - 10*beam φ (n+2+1) + (1+u) ≤ 1 at e
  rw [ratio,lt_div_iff₀ (beam_pos φ (n+2))]
  linarith

theorem constant_margin (φ : CNF n) (z : ℝ) (h : |z-ratio φ| ≤ 1/5) :
    SAT φ ↔ 7/10 < z := by
  obtain ⟨lo,hi⟩ := abs_le.mp h
  constructor
  · intro hs
    linarith [survives_strong φ hs]
  · intro hz
    by_contra hn
    linarith [(two_readings φ).2 hn]

theorem open_discriminant {ι : Type} [Fintype ι] [DecidableEq ι] (φ : CNF n)
    (P : Matrix ι ι ℂ) (h : P * P = P) (i j : ι)
    (a b τ : ℝ) (cal : τ*((a-b)^2/2) = Real.log 2)
    (state : ℕ → Matrix ι ι ℂ) (motion : ∀ k, state (k+1) = fluxoDe P a b τ (state k))
    (seed : gap P (state 0) i j ≠ 0) (z : ℝ)
    (precision : |z - response φ (fun k => gap P (state k) i j) (n+2+1) /
      response φ (fun k => gap P (state k) i j) (n+2)| ≤ 1/5) :
    SAT φ ↔ 7/10 < z := by
  let d := fun k => gap P (state k) i j
  have fold (k : ℕ) : 2*d (k+1) = d k := by
    dsimp [d]
    rw [motion]
    exact half_life h (state k) a b τ i j cal
  rw [relative_reading φ d seed fold] at precision
  exact constant_margin φ z precision

end Verbo418

#print axioms Verbo418.one_word
#print axioms Verbo418.survives_strong
#print axioms Verbo418.constant_margin
#print axioms Verbo418.open_discriminant
