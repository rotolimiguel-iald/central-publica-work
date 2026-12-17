import TGLExt.ALeituraComMargem

set_option autoImplicit false
namespace Lens418
open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda TGLExt.AContagemEACarga
open TGLExt.ALeituraComMargem

abbrev Bits (n : ℕ) := Fin n → Bool

noncomputable def rate (β : ℝ) : ℝ := -Real.log (1 - β)
noncomputable def target (n : ℕ) : ℝ := (n : ℝ) * Real.log 2 + Real.log 3
noncomputable def firstStep (n : ℕ) (β : ℝ) : ℕ := ⌈target n / rate β⌉₊

/-- Once the two coefficients are supplied, the affine schedule uses natural arithmetic. -/
def schedule (n slope offset : ℕ) : ℕ := n * slope + offset

noncomputable def affine (n : ℕ) (β : ℝ) : ℕ :=
  schedule n ⌈Real.log 2 / rate β⌉₊ ⌈Real.log 3 / rate β⌉₊

theorem rate_pos {β : ℝ} (hβ : 0 < β) (h1 : β < 1) : 0 < rate β :=
  neg_pos.mpr (Real.log_neg (by linarith) (by linarith))

theorem target_pos (n : ℕ) : 0 < target n := by
  exact add_pos_of_nonneg_of_pos
    (mul_nonneg (Nat.cast_nonneg _) (Real.log_nonneg (by norm_num)))
    (Real.log_pos (by norm_num))

theorem extremal (n : ℕ) (s : ℝ) :
    cauda (fun _ : Bits n => 1) s = (2 : ℝ)^n * Real.exp (-s) := by
  simp [cauda, particao, Bits]

theorem tail_bound {n : ℕ} (c : Bits n → ℕ) {s : ℝ} (hs : 0 ≤ s) :
    cauda c s ≤ (2 : ℝ)^n * Real.exp (-s) := by
  unfold cauda particao
  rw [← Finset.sum_boole, ← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ _x : Bits n, Real.exp (-s) := by
      apply Finset.sum_le_sum
      intro x _
      by_cases hx : c x = 0
      · simpa [hx] using (Real.exp_pos (-s)).le
      · simp only [hx, if_false, sub_zero]
        apply Real.exp_le_exp.mpr
        have hc : (1 : ℝ) ≤ (c x : ℝ) := by
          exact_mod_cast (show 1 ≤ c x by omega)
        linarith [mul_le_mul_of_nonneg_left hc hs]
    _ = _ := by simp [Bits]

theorem threshold (n : ℕ) (s : ℝ) :
    (2 : ℝ)^n * Real.exp (-s) ≤ 1/3 ↔ target n ≤ s := by
  have h2 : Real.exp ((n : ℝ) * Real.log 2) = (2 : ℝ)^n := by
    rw [Real.exp_nat_mul, Real.exp_log (by norm_num)]
  have h3 : Real.exp (Real.log 3) = 3 := Real.exp_log (by norm_num)
  have eq : (2 : ℝ)^n * Real.exp (-s) * 3 = Real.exp (target n - s) := by
    rw [target, sub_eq_add_neg, Real.exp_add, Real.exp_add, h2, h3]
    ring
  rw [le_div_iff₀ (by norm_num : (0 : ℝ) < 3), eq, Real.exp_le_one_iff, sub_nonpos]

theorem universal_threshold (n : ℕ) (s : ℝ) :
    (∀ c : Bits n → ℕ, cauda c s ≤ 1/3) ↔ target n ≤ s := by
  constructor
  · intro h
    apply (threshold n s).1
    rw [← extremal]
    exact h _
  · intro h c
    have hs := le_trans (target_pos n).le h
    exact le_trans (tail_bound c hs) ((threshold n s).2 h)

theorem minimum_step (n k : ℕ) {β : ℝ} (hβ : 0 < β) (h1 : β < 1) :
    (∀ c : Bits n → ℕ, cauda c ((k : ℝ) * rate β) ≤ 1/3) ↔ firstStep n β ≤ k := by
  rw [universal_threshold, firstStep, Nat.ceil_le, div_le_iff₀ (rate_pos hβ h1)]

theorem affine_sufficient (n : ℕ) {β : ℝ} (hβ : 0 < β) (h1 : β < 1) :
    firstStep n β ≤ affine n β := by
  have hp := rate_pos hβ h1
  have a := (div_le_iff₀ hp).1 (Nat.le_ceil (Real.log 2 / rate β))
  have b := (div_le_iff₀ hp).1 (Nat.le_ceil (Real.log 3 / rate β))
  rw [firstStep, Nat.ceil_le, div_le_iff₀ hp, target, affine, schedule,
    Nat.cast_add, Nat.cast_mul, add_mul, mul_assoc]
  exact add_le_add (mul_le_mul_of_nonneg_left a (Nat.cast_nonneg n)) b

theorem deadline_reader {n : ℕ} (φ : CNF n) {β ε z : ℝ} (hβ : 0 < β) (h1 : β < 1)
    {k : ℕ} (hk : firstStep n β ≤ k) (hε : 0 ≤ ε) (he : ε < 1/2)
    (hz : |z - ∑ x : Bits n, (1 - β) ^ (k * custoCNF φ x)| ≤
      ε * ∑ x : Bits n, (1 - β) ^ (k * custoCNF φ x)) :
    (∃ x, custoCNF φ x = 0) ↔ 1 - ε ≤ z := by
  have htail := (minimum_step n k hβ h1).2 hk (custoCNF φ)
  exact a_leitura_dos_passos_com_margem φ β h1 k ε (1/3) z hε htail
    (a_margem_cabe _ _ hε he (by norm_num) le_rfl) hz

theorem additive_reader {n : ℕ} (φ : CNF n) {β z : ℝ} (hβ : 0 < β) (h1 : β < 1)
    {k : ℕ} (hk : firstStep n β ≤ k)
    (hz : |z - ∑ x : Bits n, (1 - β) ^ (k * custoCNF φ x)| < 1/3) :
    (∃ x, custoCNF φ x = 0) ↔ 2/3 ≤ z := by
  have ht := (minimum_step n k hβ h1).2 hk (custoCNF φ)
  rw [OPassoEOFim.a_soma_depois_de_k_passos φ β h1 k] at hz
  unfold rate at ht
  unfold cauda at ht
  obtain ⟨a,b⟩ := abs_lt.mp hz
  constructor
  · rintro ⟨x, hx⟩
    have hc : 0 < (Finset.univ.filter (fun y => custoCNF φ y = 0)).card :=
      Finset.card_pos.mpr ⟨x, by simp [hx]⟩
    have h1' : (1 : ℝ) ≤ ((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) := by
      exact_mod_cast hc
    have hZ := le_trans h1' (a_particao_cobre_o_nome (custoCNF φ) ((k : ℝ) * (-Real.log (1-β))))
    linarith
  · intro h
    by_contra no
    have hc : (Finset.univ.filter (fun y => custoCNF φ y = 0)).card = 0 := by
      apply Finset.card_eq_zero.mpr
      apply Finset.filter_eq_empty_iff.mpr
      exact fun x _ hx => no ⟨x, hx⟩
    rw [hc, Nat.cast_zero, sub_zero] at ht
    linarith

end Lens418

#print axioms Lens418.rate_pos
#print axioms Lens418.target_pos
#print axioms Lens418.extremal
#print axioms Lens418.tail_bound
#print axioms Lens418.threshold
#print axioms Lens418.universal_threshold
#print axioms Lens418.minimum_step
#print axioms Lens418.affine_sufficient
#print axioms Lens418.deadline_reader
#print axioms Lens418.additive_reader
