import TGLExt.Fronteira418.PombosPositivosTM2

/-!
# Cota polinomial e compilação dos positivos PHP
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.APonteAoTM2
open CLRS.Chapter34.Turing.PolyBuilder

/-- Cota linear do laço interno quando todo índice usado é no máximo `N`. -/
theorem interiorSteps_le (base k N : ℕ) (h : base + k ≤ N) :
    interiorSteps base k ≤ 1 + k * (5 * N + 6) := by
  induction k generalizing base with
  | zero => simp [interiorSteps]
  | succ k ih =>
      have hprev : base + k ≤ N := by omega
      have hcur : 5 * (base + k) + 6 ≤ 5 * N + 6 := by omega
      rw [interiorSteps]
      calc
        interiorSteps base k + (5 * (base + k) + 6) ≤
            (1 + k * (5 * N + 6)) + (5 * N + 6) :=
          Nat.add_le_add (ih base hprev) hcur
        _ = 1 + (k + 1) * (5 * N + 6) := by ring

/-- Cota da preparação antes da restauração dos pombos. -/
theorem preparaSteps_le (p b : ℕ) : preparaSteps p b ≤ 1 + p * (5 * b + 4) := by
  induction p with
  | zero => simp [preparaSteps]
  | succ p ih =>
      rw [preparaSteps]
      calc
        preparaSteps p b + ((b + 1) + ((3 * b + 1) + 2)) ≤
            (1 + p * (5 * b + 4)) + (5 * b + 4) :=
          Nat.add_le_add ih (by omega)
        _ = 1 + (p + 1) * (5 * b + 4) := by ring

/-- Cota de todo o laço externo com um teto comum `N` para os índices. -/
theorem exteriorSteps_le (p b N : ℕ) (h : p * b ≤ N) :
    exteriorSteps p b ≤ b + 3 + p * (b + 1 + (1 + b * (5 * N + 6) + 2)) := by
  induction p with
  | zero => simp [exteriorSteps]
  | succ p ih =>
      have hrec : p * b ≤ N := by
        apply le_trans (Nat.mul_le_mul_right b (Nat.le_succ p)) h
      have hcur : p * b + b ≤ N := by
        simpa [Nat.succ_mul] using h
      have hi := interiorSteps_le (p * b) b N hcur
      have hblock : (b + 1) + (interiorSteps (p * b) b + 2) ≤
          b + 1 + (1 + b * (5 * N + 6) + 2) := by omega
      rw [exteriorSteps]
      calc
        exteriorSteps p b + ((b + 1) + (interiorSteps (p * b) b + 2)) ≤
            (b + 3 + p * (b + 1 + (1 + b * (5 * N + 6) + 2))) +
              (b + 1 + (1 + b * (5 * N + 6) + 2)) :=
          Nat.add_le_add (ih hrec) hblock
        _ = b + 3 + (p + 1) * (b + 1 + (1 + b * (5 * N + 6) + 2)) := by ring

/-- Polinômio quartico, folgado para todas as fases e para a limpeza. -/
noncomputable def positivosPoly : Polynomial ℕ := 100 * (Polynomial.X + 1) ^ 4

/-- A cota quartica depende apenas do comprimento da entrada. -/
theorem positivosInputSteps_le (input : List Bool) :
    positivosInputSteps input ≤ positivosPoly.eval input.length := by
  let n := input.length
  let p := (cargaP input).length
  let b := (cargaB input).length
  let N := p * b
  let Q := b + 1 + (1 + b * (5 * N + 6) + 2)
  let Qn := n + 1 + (1 + n * (5 * (n * n) + 6) + 2)
  have hpn : p + b = n := cargaP_add_cargaB_length input
  have hp : p ≤ n := by omega
  have hb : b ≤ n := by omega
  have hN : N ≤ n * n := Nat.mul_le_mul hp hb
  have hQ : Q ≤ Qn := by
    have hmul : b * (5 * N + 6) ≤ n * (5 * (n * n) + 6) :=
      Nat.mul_le_mul hb (Nat.add_le_add_right (Nat.mul_le_mul_left 5 hN) 6)
    dsimp [Q, Qn]
    omega
  have hpQ : p * Q ≤ n * Qn := Nat.mul_le_mul hp hQ
  have hpre := preparaSteps_le p b
  have hpreMul : p * (5 * b + 4) ≤ n * (5 * n + 4) :=
    Nat.mul_le_mul hp (Nat.add_le_add_right (Nat.mul_le_mul_left 5 hb) 4)
  have hext := exteriorSteps_le p b N (le_refl N)
  change exteriorSteps p b ≤ b + 3 + p * Q at hext
  have htotal : positivosInputSteps input ≤
      (b + 3 + n * Qn) + ((2 * p + 1) + (1 + n * (5 * n + 4))) + (2 * n + 2) := by
    unfold positivosInputSteps
    change exteriorSteps p b + (preparaCompletoSteps p b + ((2 * n + 1) + 1)) ≤ _
    unfold preparaCompletoSteps
    omega
  apply htotal.trans
  simp only [positivosPoly, Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_add,
    Polynomial.eval_ofNat, Polynomial.eval_one, Polynomial.eval_X]
  dsimp [Qn]
  nlinarith [Nat.zero_le n, Nat.zero_le p, Nat.zero_le b]

/-- Execução independente do construtor, com a contagem total. -/
theorem positivos_builderOutputs :
    BuilderOutputs positivosProgram positivosInputOutput positivosInputSteps := by
  intro input
  refine ⟨⟨⟨positivosInputSteps input, ?_⟩, le_rfl⟩⟩
  change posTick^[positivosInputSteps input] (some (initialCfg positivosProgram input)) =
    some (positivosHalt (positivosInputOutput input))
  exact positivosProgram_eval input

/-- A mesma execução transportada para a TM2 compilada. -/
theorem positivos_outputs :
    Outputs positivosProgram positivosInputOutput positivosInputSteps :=
  Outputs.of_builder_run positivos_builderOutputs

/-- Envelope polinomial usado pelo contrato do Mathlib. -/
noncomputable def positivos_polyBound : PolyBound positivosInputSteps where
  polynomial := positivosPoly
  bound := positivosInputSteps_le

/-- O gerador dos positivos é uma TM2 polinomial concreta. -/
noncomputable def positivos_computableInPolyTime :
    Turing.TM2ComputableInPolyTime id id positivosInputOutput :=
  ComputableInPolyTime positivosProgram positivosInputOutput positivosInputSteps
    positivos_outputs positivos_polyBound

/-- Na entrada PHP marcada, a TM2 entrega a fórmula positiva no prazo quartico. -/
def positivos_TM2_marcadosPHP (p b : ℕ) :
    Turing.TM2OutputsInTime positivos_computableInPolyTime.tm
      ((marcadosPHP p b).map positivos_computableInPolyTime.inputAlphabet.invFun)
      (some ((blocosPositivosCodificados p b).map
        positivos_computableInPolyTime.outputAlphabet.invFun))
      (positivos_computableInPolyTime.time.eval (p + b)) := by
  simpa only [id_eq, positivosProgram_marcadosPHP, marcadosPHP_length] using
    positivos_computableInPolyTime.outputsFun (marcadosPHP p b)

end Fronteira418

#print axioms Fronteira418.interiorSteps_le
#print axioms Fronteira418.exteriorSteps_le
#print axioms Fronteira418.positivosInputSteps_le
#print axioms Fronteira418.positivos_computableInPolyTime
#print axioms Fronteira418.positivos_TM2_marcadosPHP
