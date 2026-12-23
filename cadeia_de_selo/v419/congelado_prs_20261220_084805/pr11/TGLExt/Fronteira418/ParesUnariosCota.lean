import TGLExt.Fronteira418.ParesUnariosTM2

/-!
# Cota cúbica e empacotamento do enumerador de pares
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open CLRS.Chapter34.Turing.PolyBuilder

/-- Forma aritmética simples do custo de um par. -/
theorem parEmissaoSteps_eq (u v : ℕ) : parEmissaoSteps u v = 3 * u + 3 * v + 7 := by
  simp [parEmissaoSteps]
  omega

/-- Cota de uma linha quando `u` e todos os `v` são limitados por `N`. -/
theorem innerSteps_le (u start k N : ℕ) (hu : u ≤ N) (h : start + k ≤ N) :
    innerSteps u start k ≤ 1 + k * (6 * N + 8) := by
  induction k generalizing start with
  | zero => simp [innerSteps]
  | succ k ih =>
      have hrec : start + 1 + k ≤ N := by omega
      have hstart : start ≤ N := by omega
      have hcur : parEmissaoSteps u start + 1 ≤ 6 * N + 8 := by
        rw [parEmissaoSteps_eq]
        omega
      rw [innerSteps]
      calc
        innerSteps u (start + 1) k + (parEmissaoSteps u start + 1) ≤
            (1 + k * (6 * N + 8)) + (6 * N + 8) :=
          Nat.add_le_add (ih (start + 1) hrec) hcur
        _ = 1 + (k + 1) * (6 * N + 8) := by ring

/-- Cota do laço externo com um teto comum para base e índice corrente. -/
theorem outerSteps_le (n start p N : ℕ) (hn : n ≤ N) (h : start + p ≤ N) :
    outerSteps n start p ≤
      2 * N + 4 + p * ((N + 2) + (1 + N * (6 * N + 8) + (5 * N + 2) + 1)) := by
  induction p generalizing start with
  | zero =>
      simp only [outerSteps, Nat.zero_mul]
      omega
  | succ p ih =>
      have hrec : start + 1 + p ≤ N := by omega
      have hstart : start ≤ N := by omega
      have hinner := innerSteps_le start 0 n N hstart (by simpa using hn)
      have hmul : n * (6 * N + 8) ≤ N * (6 * N + 8) := Nat.mul_le_mul_right _ hn
      have hline : (n + 2) + (innerSteps start 0 n + ((5 * n + 2) + 1)) ≤
          (N + 2) + (1 + N * (6 * N + 8) + (5 * N + 2) + 1) := by omega
      rw [outerSteps]
      calc
        outerSteps n (start + 1) p +
            ((n + 2) + (innerSteps start 0 n + ((5 * n + 2) + 1))) ≤
          (2 * N + 4 + p * ((N + 2) + (1 + N * (6 * N + 8) + (5 * N + 2) + 1))) +
            ((N + 2) + (1 + N * (6 * N + 8) + (5 * N + 2) + 1)) :=
          Nat.add_le_add (ih (start + 1) hrec) hline
        _ = 2 * N + 4 + (p + 1) *
            ((N + 2) + (1 + N * (6 * N + 8) + (5 * N + 2) + 1)) := by ring

/-- Carga seguida do laço externo. -/
def paresTotalSteps (input : List Unit) : ℕ :=
  outerSteps input.length 0 input.length + (3 * input.length + 1)

/-- Saída reversa antes da reversão final. -/
def paresReversaOutput (input : List Unit) : List UnaryFrameSym :=
  (blocoPares input.length 0 input.length).reverse

/-- Execução total, diretamente da configuração inicial do construtor. -/
def paresTotal_run (input : List Unit) :
    StateTransition.EvalsToInTime (step paresProgram) (initialCfg paresProgram input)
      (some (haltCfg paresProgram (paresReversaOutput input))) (paresTotalSteps input) := by
  let n := input.length
  have hload := pares_carga_eval input none none false [] [] [] [] [] []
  simp only [List.append_nil] at hload
  let h₁ := paresRun hload
  let h₂ := linhaExterna_run n 0 n false []
  let full := StateTransition.EvalsToInTime.trans (step paresProgram) _ _ _ _ _ h₁ h₂
  change StateTransition.EvalsToInTime (step paresProgram)
    (paresCfg .carga none none false input [] [] [] [] [] [])
    (some (haltCfg paresProgram (paresReversaOutput input))) (paresTotalSteps input)
  simpa [paresTotalSteps, paresReversaOutput, n] using full

/-- Envelope cúbico do programa completo. -/
noncomputable def paresPoly : Polynomial ℕ := 50 * (Polynomial.X + 1) ^ 3

theorem paresTotalSteps_le (input : List Unit) :
    paresTotalSteps input ≤ paresPoly.eval input.length := by
  let n := input.length
  let B := (n + 2) + (1 + n * (6 * n + 8) + (5 * n + 2) + 1)
  have h := outerSteps_le n 0 n n (le_refl n) (by simp)
  change outerSteps n 0 n ≤ 2 * n + 4 + n * B at h
  unfold paresTotalSteps
  simp only [paresPoly, Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_add,
    Polynomial.eval_ofNat, Polynomial.eval_one, Polynomial.eval_X]
  dsimp [B] at h
  nlinarith [Nat.zero_le n]

/-- Execução independente do enumerador reverso. -/
theorem pares_builderOutputs :
    BuilderOutputs paresProgram paresReversaOutput paresTotalSteps := by
  intro input
  exact ⟨paresTotal_run input⟩

theorem pares_outputs : Outputs paresProgram paresReversaOutput paresTotalSteps :=
  Outputs.of_builder_run pares_builderOutputs

noncomputable def pares_polyBound : PolyBound paresTotalSteps where
  polynomial := paresPoly
  bound := paresTotalSteps_le

/-- A corrente reversa dos pares, como TM2 polinomial. -/
noncomputable def paresReversa_TM2 :
    Turing.TM2ComputableInPolyTime id id paresReversaOutput :=
  ComputableInPolyTime paresProgram paresReversaOutput paresTotalSteps
    pares_outputs pares_polyBound

/-- Saída pública: todos os pares em ordem, sem a reversa de trabalho. -/
def paresUnariosOutput (input : List Unit) : List UnaryFrameSym :=
  blocoPares input.length 0 input.length

/-- Reversão final e contrato polinomial do enumerador completo. -/
noncomputable def paresUnarios_TM2 :
    Turing.TM2ComputableInPolyTime id id paresUnariosOutput := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    paresReversa_TM2 (reverse_computableInPolyTime (Γ := UnaryFrameSym))
  change Turing.TM2ComputableInPolyTime id id
    (fun x => blocoPares x.length 0 x.length)
  simpa [Function.comp_def, paresReversaOutput] using Classical.choice composed

end Fronteira418

#print axioms Fronteira418.innerSteps_le
#print axioms Fronteira418.outerSteps_le
#print axioms Fronteira418.paresTotalSteps_le
#print axioms Fronteira418.paresUnarios_TM2
