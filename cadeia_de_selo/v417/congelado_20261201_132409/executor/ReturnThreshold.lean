import TGLExt.AContagemEACarga

set_option autoImplicit false

namespace ReturnThreshold

open TGLExt.TraducaoTuring TGLExt.AEscala TGLExt.AContagemEACarga

/-- A carga da fórmula, acrescida de uma oitava. -/
noncomputable def octaveTime (n : ℕ) : ℝ := ((n : ℝ) + 1) * Real.log 2

private theorem background_at_octave (n : ℕ) :
    (Fintype.card (Fin n → Bool) : ℝ) * Real.exp (-octaveTime n) = 1 / 2 := by
  have hcard : (0 : ℝ) < Fintype.card (Fin n → Bool) := by
    exact_mod_cast Fintype.card_pos
  have ht : -octaveTime n = -carga (Fin n → Bool) - Real.log 2 := by
    rw [a_carga_de_n_variaveis, octaveTime]
    ring
  rw [ht, Real.exp_sub, Real.exp_log (by norm_num : (0 : ℝ) < 2),
    ← o_limiar_da_leitura_normalizada_e_e_a_menos_carga]
  field_simp

/-- Multiplicidade de atribuições de custo zero. -/
def solutionCount {n : ℕ} (φ : CNF n) : ℕ :=
  (Finset.univ.filter (fun x => custoCNF φ x = 0)).card

/-- A soma exata fica no intervalo fechado entre K e K+1/2. -/
theorem octave_partition_band {n : ℕ} (φ : CNF n) :
    (solutionCount φ : ℝ) ≤ particao (custoCNF φ) (octaveTime n) ∧
    particao (custoCNF φ) (octaveTime n) ≤ (solutionCount φ : ℝ) + 1 / 2 := by
  refine ⟨a_particao_cobre_o_nome _ _, ?_⟩
  have ht : 0 ≤ octaveTime n := by
    unfold octaveTime
    exact mul_nonneg (by positivity) (Real.log_nonneg one_le_two)
  have hb := a_flutuacao_do_fundo_e_cotada (custoCNF φ) ht
  rw [background_at_octave] at hb
  exact hb

/-- A oitava extra separa as duas partições por meia unidade, inclusive para n=0. -/
theorem octave_partition_gap {n : ℕ} (φ : CNF n) :
    (¬ SAT φ → particao (custoCNF φ) (octaveTime n) ≤ 1 / 2) ∧
    (SAT φ → 1 ≤ particao (custoCNF φ) (octaveTime n)) := by
  have hlog : 0 < Real.log 2 := Real.log_pos (by norm_num)
  constructor
  · intro hno
    have hz : ∀ x, custoCNF φ x ≠ 0 :=
      fun x hx => hno ((sat_e_existir_custo_zero φ).2 ⟨x, hx⟩)
    simpa [solutionCount, hz] using (octave_partition_band φ).2
  · intro hyes
    have ht : (n : ℝ) * Real.log 2 < octaveTime n := by
      unfold octaveTime
      linarith [add_mul (n : ℝ) 1 (Real.log 2)]
    exact ((a_contagem_e_a_carga_para_formulas n _).2 ht φ).1 hyes

/-- O corte estrito é válido para qualquer aproximação dentro da margem aberta. -/
theorem octave_read_correct {n : ℕ} (φ : CNF n) (r : ℝ)
    (hr : |r - particao (custoCNF φ) (octaveTime n)| < 1 / 4) :
    SAT φ ↔ 3 / 4 < r := by
  have he := abs_lt.mp hr
  obtain ⟨hno, hyes⟩ := octave_partition_gap φ
  constructor
  · intro h
    linarith [hyes h]
  · intro h
    by_contra hn
    linarith [hno hn]

/-- A leitura média divide o limiar e a precisão pelo mesmo número de atribuições. -/
theorem normalized_octave_read_correct {n : ℕ} (φ : CNF n) (r : ℝ)
    (hr : |r - particao (custoCNF φ) (octaveTime n) / (2 : ℝ)^n| <
      (1 / 4) / (2 : ℝ)^n) :
    SAT φ ↔ (3 / 4) / (2 : ℝ)^n < r := by
  have hd : 0 < (2 : ℝ)^n := by positivity
  have he := (lt_div_iff₀ hd).mp hr
  have he' : |r * (2 : ℝ)^n - particao (custoCNF φ) (octaveTime n)| < 1 / 4 := by
    rw [← abs_of_pos hd, ← abs_mul] at he
    simpa only [abs_of_pos hd, sub_mul, div_mul_cancel₀ _ hd.ne'] using he
  exact (octave_read_correct φ (r * (2 : ℝ)^n) he').trans (div_lt_iff₀ hd).symm

/-- Uma aproximação dessa soma recupera por arredondamento a contagem inteira. -/
theorem approximate_partition_recovers_count {n : ℕ} (φ : CNF n) (r : ℝ)
    (hr : |r - particao (custoCNF φ) (octaveTime n)| < 1 / 4) :
    ⌊r + 1 / 4⌋ = (solutionCount φ : ℤ) := by
  obtain ⟨hl, hu⟩ := octave_partition_band φ
  obtain ⟨he₁, he₂⟩ := abs_lt.mp hr
  apply Int.floor_eq_iff.mpr
  push_cast
  constructor <;> linarith

/-- Saturar a soma em um conserva o bit e identifica todas as multiplicidades positivas. -/
theorem saturated_octave_read_correct {n : ℕ} (φ : CNF n) (r : ℝ)
    (hr : |r - min 1 (particao (custoCNF φ) (octaveTime n))| < 1 / 4) :
    SAT φ ↔ 3 / 4 < r := by
  obtain ⟨hl, hu⟩ := abs_lt.mp hr
  obtain ⟨hno, hyes⟩ := octave_partition_gap φ
  constructor
  · intro h
    rw [min_eq_left (hyes h)] at hl
    linarith
  · intro h
    by_contra hn
    have hb : min 1 (particao (custoCNF φ) (octaveTime n)) ≤ 1 / 2 :=
      (min_le_right _ _).trans (hno hn)
    linarith

end ReturnThreshold

#print axioms ReturnThreshold.octave_partition_band
#print axioms ReturnThreshold.octave_partition_gap
#print axioms ReturnThreshold.octave_read_correct
#print axioms ReturnThreshold.normalized_octave_read_correct
#print axioms ReturnThreshold.approximate_partition_recovers_count
#print axioms ReturnThreshold.saturated_octave_read_correct
