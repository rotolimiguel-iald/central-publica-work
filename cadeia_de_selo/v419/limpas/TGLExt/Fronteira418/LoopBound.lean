import TGLExt.Fronteira418.LoopRun

set_option autoImplicit false

/-!
# O relógio do laço é polinomial

A cada passo do laço a codificação do estado cresce no máximo uma célula: entra um bit, e a fórmula não cresce. A invariante usada, com `L` o comprimento de `codificaEntrada s`, é
`loopClock n s ≤ n · B₀(L+n) + M.time.eval(L+n) + 1`, com
`B₀(t) = M.time.eval(t) + 2t + 6`.
-/

namespace Fronteira418

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome

/-- A codificação da próxima rodada cresce por no máximo uma célula. -/
theorem passoParcial_length_le (σ : FormulaCrua → Bool) (s : EstadoParcial) :
    (codificaEntrada (passoParcial σ s)).length ≤ (codificaEntrada s).length + 1 := by
  classical
  unfold passoParcial consultaParcial codificaEntrada codificaBits
  simp only [List.length_append, List.length_map, List.length_cons]
  have h := codificaSoFormula_fixa_length (σ (fixa true s.1)) s.1
  simp only [codificaSoFormula, codificaEntrada, codificaBits,
    List.length_append, List.length_map] at h
  omega

/-- O polinômio usado na cota final do laço. -/
noncomputable def loopBound (M : DecisorCompleto) : Polynomial ℕ :=
  M.time + Polynomial.X * (M.time + 2 * Polynomial.X + 6) + 1

/-- O termo dominante em cada rodada. -/
def B0 (M : DecisorCompleto) (t : ℕ) : ℕ := M.time.eval t + 2 * t + 6

/-- A invariante explícita do relógio. -/
theorem loopClock_le_aux (M : DecisorCompleto) (n : ℕ) (s : EstadoParcial) :
    loopClock M n s ≤
      n * B0 M ((codificaEntrada s).length + n) +
        M.time.eval ((codificaEntrada s).length + n) + 1 := by
  induction n generalizing s with
  | zero => simp [loopClock, B0]
  | succ n ih =>
    have hstep := passoParcial_length_le decideSAT s
    have hrec := ih (passoParcial decideSAT s)
    have hlen : (codificaEntrada (passoParcial decideSAT s)).length + n ≤
        (codificaEntrada s).length + (n + 1) := by omega
    have heval : M.time.eval ((codificaEntrada (passoParcial decideSAT s)).length + n) ≤
        M.time.eval ((codificaEntrada s).length + (n + 1)) :=
      Turing.TM2Comp.Polynomial.eval_mono_nat hlen
    have hB : B0 M ((codificaEntrada (passoParcial decideSAT s)).length + n) ≤
        B0 M ((codificaEntrada s).length + (n + 1)) := by
      dsimp [B0]
      nlinarith [heval]
    have hcost : M.time.eval (codificaEntrada s).length +
        2 * (codificaEntrada (passoParcial decideSAT s)).length + 3 ≤
        B0 M ((codificaEntrada s).length + (n + 1)) := by
      dsimp [B0]
      have hm : M.time.eval (codificaEntrada s).length ≤
          M.time.eval ((codificaEntrada s).length + (n + 1)) :=
        Turing.TM2Comp.Polynomial.eval_mono_nat (by omega)
      nlinarith [hm, hstep]
    change (M.time.eval (codificaEntrada s).length +
        2 * (codificaEntrada (passoParcial decideSAT s)).length + 3) +
        loopClock M n (passoParcial decideSAT s) ≤
      (n + 1) * B0 M ((codificaEntrada s).length + (n + 1)) +
        M.time.eval ((codificaEntrada s).length + (n + 1)) + 1
    nlinarith [hrec, hB, heval, hcost, Nat.mul_le_mul_left n hB]

/-- Com combustível de no máximo o comprimento da entrada codificada (`hn`), o relógio do laço é limitado
por um polinômio fixo na entrada inicial. -/
theorem loopClock_le_bound (M : DecisorCompleto) (n : ℕ) (s : EstadoParcial)
    (hn : n ≤ (codificaEntrada s).length) :
    loopClock M n s ≤ (loopBound M).eval (2 * (codificaEntrada s).length) := by
  have haux := loopClock_le_aux M n s
  have hmul₁ : n * B0 M ((codificaEntrada s).length + n) ≤
      (codificaEntrada s).length * B0 M ((codificaEntrada s).length + n) := by
    nlinarith [Nat.zero_le (B0 M ((codificaEntrada s).length + n))]
  have hB : B0 M ((codificaEntrada s).length + n) ≤
      B0 M (2 * (codificaEntrada s).length) := by
    have he : M.time.eval ((codificaEntrada s).length + n) ≤
        M.time.eval (2 * (codificaEntrada s).length) :=
      Turing.TM2Comp.Polynomial.eval_mono_nat (by omega)
    dsimp [B0]
    nlinarith [he]
  have hmul₂ : (codificaEntrada s).length * B0 M ((codificaEntrada s).length + n) ≤
      (codificaEntrada s).length * B0 M (2 * (codificaEntrada s).length) :=
    Nat.mul_le_mul_left _ hB
  have hL : (codificaEntrada s).length * B0 M (2 * (codificaEntrada s).length) ≤
      (2 * (codificaEntrada s).length) * B0 M (2 * (codificaEntrada s).length) := by
    nlinarith [Nat.zero_le (B0 M (2 * (codificaEntrada s).length))]
  have heval : M.time.eval ((codificaEntrada s).length + n) ≤
      M.time.eval (2 * (codificaEntrada s).length) :=
    Turing.TM2Comp.Polynomial.eval_mono_nat (by omega)
  have hfinal := haux.trans (show
    n * B0 M ((codificaEntrada s).length + n) +
        M.time.eval ((codificaEntrada s).length + n) + 1 ≤
      (2 * (codificaEntrada s).length) * B0 M (2 * (codificaEntrada s).length) +
        M.time.eval (2 * (codificaEntrada s).length) + 1 by
    nlinarith [hmul₁, hmul₂, hL, heval])
  simpa [loopBound, B0, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X,
    Nat.add_assoc, Nat.add_comm] using hfinal

end Fronteira418

