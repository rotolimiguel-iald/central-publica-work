import TGLExt.Fronteira418.NegativosFinal

/-!
# Cota quadrática da máquina modular em entradas válidas
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt.APonteAoTM2

private theorem emiteULoopSteps_exact (q : ℕ) : emiteULoopSteps q = 2 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [emiteULoopSteps, ih]; omega

private theorem emiteVLoopSteps_exact (q : ℕ) : emiteVLoopSteps q = 2 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [emiteVLoopSteps, ih]; omega

private theorem copiaCntUSteps_exact (q : ℕ) : copiaCntUSteps q = 3 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [copiaCntUSteps, ih]; omega

private theorem copiaCntVSteps_exact (q : ℕ) : copiaCntVSteps q = 3 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [copiaCntVSteps, ih]; omega

private theorem restauraBaseUSteps_exact (q : ℕ) : restauraBaseUSteps q = 2 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [restauraBaseUSteps, ih]; omega

private theorem restauraBaseVSteps_exact (q : ℕ) : restauraBaseVSteps q = 2 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [restauraBaseVSteps, ih]; omega

private theorem copiaModUSteps_exact (q : ℕ) : copiaModUSteps q = 3 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [copiaModUSteps, ih]; omega

private theorem copiaModVSteps_exact (q : ℕ) : copiaModVSteps q = 3 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [copiaModVSteps, ih]; omega

private theorem restauraModUSteps_exact (q : ℕ) : restauraModUSteps q = 2 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [restauraModUSteps, ih]; omega

private theorem restauraModVSteps_exact (q : ℕ) : restauraModVSteps q = 2 * q + 1 := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [restauraModVSteps, ih]; omega

private theorem resetSteps_exact (q r b : ℕ) : resetSteps q r b = 10 * b + q + r + 6 := by
  simp only [resetSteps, restauraBaseVSteps_exact, copiaCntVSteps_exact,
    restauraBaseUSteps_exact, copiaCntUSteps_exact, limpaCntVSteps, limpaCntUSteps]
  ring

private theorem emiteNegSteps_exact (u v : ℕ) : emiteNegSteps u v = 2 * u + 2 * v + 5 := by
  simp only [emiteNegSteps, emiteULoopSteps_exact, emiteVLoopSteps_exact]
  ring

private theorem modUEnvSteps_exact (b : ℕ) : modUEnvSteps b = 6 * b + 7 := by
  simp only [modUEnvSteps, restauraModUSteps_exact, copiaModUSteps_exact, limpaResUSteps]
  ring

private theorem modVEnvSteps_exact (b : ℕ) : modVEnvSteps b = 6 * b + 7 := by
  simp only [modVEnvSteps, restauraModVSteps_exact, copiaModVSteps_exact, limpaResVSteps]
  ring

private theorem modUTickSteps_le (r b : ℕ) : modUTickSteps r b ≤ 7 * b + 9 := by
  by_cases h : r + 1 < b <;> simp [modUTickSteps, modUEnvSteps_exact, h]
  all_goals omega

private theorem modVTickSteps_le (r b : ℕ) : modVTickSteps r b ≤ 7 * b + 9 := by
  by_cases h : r + 1 < b <;> simp [modVTickSteps, modVEnvSteps_exact, h]
  all_goals omega

private theorem leituraUSteps_le (b r q : ℕ) :
    leituraUSteps b r q ≤ q * (7 * b + 9) + 1 := by
  induction q generalizing r with
  | zero => simp [leituraUSteps]
  | succ q ih =>
      rw [leituraUSteps]
      calc
        leituraUSteps b ((r + 1) % b) q + modUTickSteps r b ≤
            (q * (7 * b + 9) + 1) + (7 * b + 9) :=
          Nat.add_le_add (ih _) (modUTickSteps_le r b)
        _ = (q + 1) * (7 * b + 9) + 1 := by ring

private theorem leituraVSteps_le (b r q : ℕ) :
    leituraVSteps b r q ≤ q * (7 * b + 9) + 1 := by
  induction q generalizing r with
  | zero => simp [leituraVSteps]
  | succ q ih =>
      rw [leituraVSteps]
      calc
        leituraVSteps b ((r + 1) % b) q + modVTickSteps r b ≤
            (q * (7 * b + 9) + 1) + (7 * b + 9) :=
          Nat.add_le_add (ih _) (modVTickSteps_le r b)
        _ = (q + 1) * (7 * b + 9) + 1 := by ring

private theorem cmpSteps_le (r s : ℕ) : cmpSteps r s ≤ 2 * r + 2 := by
  induction r generalizing s with
  | zero => simp [cmpSteps]
  | succ r ih =>
      cases s with
      | zero => simp [cmpSteps]
      | succ s => simp only [cmpSteps]; have h := ih s; omega

private theorem cmpLeft_length_le (r s : ℕ) : (cmpLeft r s).length ≤ r := by
  by_cases h : s < r
  · simp only [cmpLeft, if_pos h, List.length_replicate]
    omega
  · simp [cmpLeft, h]

private theorem cmpRight_length_le (r s : ℕ) : (cmpRight r s).length ≤ s := by
  by_cases h : r < s
  · simp only [cmpRight, if_pos h, List.length_replicate]
    omega
  · simp [cmpRight, h]

/-- Cota comum dos ramos de emissão e descarte. -/
theorem processaParSteps_le (r s u v qu qv b : ℕ)
    (hr : r ≤ b) (hs : s ≤ b) (hqu : qu ≤ b) (hqv : qv ≤ b) :
    processaParSteps r s u v qu qv b ≤ 16 * b + 2 * u + 2 * v + 16 := by
  unfold processaParSteps
  split_ifs with h
  · simp only [emissaoResetSteps, resetSteps_exact, emiteNegSteps_exact]
    have hc := cmpSteps_le r s
    omega
  · simp only [descarteSteps, resetSteps_exact, limpaResiduoVSteps, limpaResiduoUSteps]
    have hc := cmpSteps_le r s
    have hl := cmpLeft_length_le r s
    have hr' := cmpRight_length_le r s
    omega

/-- Cota bilinear de um ciclo, com todos os resíduos menores que `b`. -/
theorem cicloParSteps_le (u v b : ℕ) (hb : 0 < b) :
    cicloParSteps u v b ≤ (u + v) * (7 * b + 11) + 16 * b + 18 := by
  have hru : restoNeg b 0 u ≤ b := by
    rw [restoNeg_zero b u hb]
    exact Nat.le_of_lt (Nat.mod_lt _ hb)
  have hrv : restoNeg b 0 v ≤ b := by
    rw [restoNeg_zero b v hb]
    exact Nat.le_of_lt (Nat.mod_lt _ hb)
  have hp := processaParSteps_le (restoNeg b 0 u) (restoNeg b 0 v) u v
    (b - restoNeg b 0 u) (b - restoNeg b 0 v) b hru hrv (Nat.sub_le _ _) (Nat.sub_le _ _)
  have hu := leituraUSteps_le b 0 u
  have hv := leituraVSteps_le b 0 v
  unfold cicloParSteps
  nlinarith

/-- Soma das larguras unárias dos pares. -/
def somaPares : List (ℕ × ℕ) → ℕ
  | [] => 0
  | uv :: xs => uv.1 + uv.2 + somaPares xs

/-- Soma da cota dos ciclos sobre toda a corrente. -/
theorem correnteSteps_le (b : ℕ) (hb : 0 < b) (xs : List (ℕ × ℕ)) :
    correnteSteps b xs ≤ somaPares xs * (7 * b + 11) + xs.length * (16 * b + 18) := by
  induction xs with
  | nil => simp [correnteSteps, somaPares]
  | cons uv xs ih =>
      rw [correnteSteps]
      calc
        correnteSteps b xs + cicloParSteps uv.1 uv.2 b ≤
            (somaPares xs * (7 * b + 11) + xs.length * (16 * b + 18)) +
              ((uv.1 + uv.2) * (7 * b + 11) + 16 * b + 18) :=
          Nat.add_le_add ih (cicloParSteps_le uv.1 uv.2 b hb)
        _ = somaPares (uv :: xs) * (7 * b + 11) + (uv :: xs).length * (16 * b + 18) := by
          simp [somaPares]
          ring

/-- Comprimento da corrente: ticks e dois separadores por par. -/
theorem paresNegFita_length (xs : List (ℕ × ℕ)) :
    (paresNegFita xs).length = somaPares xs + 2 * xs.length := by
  induction xs with
  | nil => simp [paresNegFita, somaPares]
  | cons uv xs ih =>
      simp [paresNegFita, parNegFita, somaPares, List.length_append] at ih ⊢
      omega

/-- Comprimento total da entrada válida da máquina modular. -/
theorem entradaNeg_length (b : ℕ) (xs : List (ℕ × ℕ)) :
    (entradaNeg b xs).length = b + 1 + (somaPares xs + 2 * xs.length) := by
  simp [entradaNeg, paresNegFita_length, List.length_append]
  omega

private theorem finalNegSteps_exact (b : ℕ) : finalNegSteps b = 3 * b + 7 := by
  simp only [finalNegSteps]
  ring

/-- Polinômio público, folgado, para a máquina modular inteira. -/
noncomputable def negativosPoly : Polynomial ℕ := 100 * (Polynomial.X + 1) ^ 2

/-- A cota vale para toda corrente válida com base positiva. -/
theorem negativosSteps_le (b : ℕ) (hb : 0 < b) (xs : List (ℕ × ℕ)) :
    negativosSteps b xs ≤ negativosPoly.eval (entradaNeg b xs).length := by
  let n := (entradaNeg b xs).length
  have hlen : n = b + 1 + (somaPares xs + 2 * xs.length) := entradaNeg_length b xs
  have hbn : b ≤ n := by omega
  have hs : somaPares xs ≤ n := by omega
  have hk : xs.length ≤ n := by omega
  have hsb : somaPares xs * b ≤ n * n := Nat.mul_le_mul hs hbn
  have hkb : xs.length * b ≤ n * n := Nat.mul_le_mul hk hbn
  have hs11 : somaPares xs * 11 ≤ n * 11 := Nat.mul_le_mul_right 11 hs
  have hk18 : xs.length * 18 ≤ n * 18 := Nat.mul_le_mul_right 18 hk
  have hb15 : b * 15 ≤ n * 15 := Nat.mul_le_mul_right 15 hbn
  have hc := correnteSteps_le b hb xs
  have htotal : negativosSteps b xs ≤ 23 * n * n + 44 * n + 14 := by
    unfold negativosSteps
    rw [finalNegSteps_exact, resetSteps_exact]
    nlinarith
  apply htotal.trans
  simp only [negativosPoly, Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_add,
    Polynomial.eval_ofNat, Polynomial.eval_one, Polynomial.eval_X]
  change 23 * n * n + 44 * n + 14 ≤ 100 * (n + 1) ^ 2
  nlinarith [Nat.zero_le n]

/-- Sem pares, a cota também vale para `b = 0`. -/
theorem negativosSteps_le_vazio (b : ℕ) :
    negativosSteps b [] ≤ negativosPoly.eval (entradaNeg b []).length := by
  have hlen : (entradaNeg b []).length = b + 1 := by simp [entradaNeg, paresNegFita]
  rw [hlen]
  simp only [negativosSteps, correnteSteps, finalNegSteps_exact, resetSteps_exact,
    negativosPoly, Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_add,
    Polynomial.eval_ofNat, Polynomial.eval_one, Polynomial.eval_X]
  nlinarith [Nat.zero_le b]

/-- Envelope para toda entrada representada pelo subtipo válido. -/
theorem negativosSteps_le_valid (b : ℕ) (xs : List (ℕ × ℕ)) (hv : 0 < b ∨ xs = []) :
    negativosSteps b xs ≤ negativosPoly.eval (entradaNeg b xs).length := by
  cases hv with
  | inl hb => exact negativosSteps_le b hb xs
  | inr hx => subst xs; exact negativosSteps_le_vazio b

end Fronteira418

#print axioms Fronteira418.processaParSteps_le
#print axioms Fronteira418.cicloParSteps_le
#print axioms Fronteira418.correnteSteps_le
#print axioms Fronteira418.negativosSteps_le
#print axioms Fronteira418.negativosSteps_le_valid
