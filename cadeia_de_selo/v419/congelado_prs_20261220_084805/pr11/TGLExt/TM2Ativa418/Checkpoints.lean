import TGLExt.TM2Ativa418.Reader
import TGLExt.Envio418.ClockBridge
import TGLExt.Fronteira418.PsibitRazao
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open TGLExt TGLExt.ALigacaoComORelogio Fronteira418 Gap418 Basin418
open Codex.LeituraBeta Codex.RelogioBeta

open Polynomial in
noncomputable def budget (k : ℕ) : Polynomial ℕ :=
  (X + 1)^k * (C 6 * X + C 4) + C 8 * X + C 10

theorem evaluation (k L : ℕ) :
    (budget k).eval L = (L+1)^k*(6*L+4)+8*L+10 := by
  simp [budget]

theorem universal_stationarity (F : Raw) :
    passoDaFita solver.tm (path solver F (tempo (lengthIn F))) =
      path solver F (tempo (lengthIn F)) := by
  apply (Send418.stopped_iff solver F _).mpr
  exact (clock_upper F).trans (uniform F)

theorem bounded_ticks (k : ℕ) (F : Raw) (hw : 2^width F ≤ (lengthIn F+1)^k) :
    ticks solver F ≤ (budget k).eval (lengthIn F) := by
  rw [evaluation]
  apply (clock_upper F).trans
  exact Nat.add_le_add_right (Nat.add_le_add_right (Nat.mul_le_mul_right _ hw) _) _

theorem polynomial_checkpoint (k : ℕ) (F : Raw) (hw : 2^width F ≤ (lengthIn F+1)^k) :
    Send418.Jump solver (budget k) F 0 ∧ Send418.Jump solver (budget k) F 1 ∧
    passoDaFita solver.tm (path solver F ((budget k).eval (lengthIn F))) =
      path solver F ((budget k).eval (lengthIn F)) := by
  have hp : 0 < (budget k).eval (lengthIn F) := by rw [evaluation]; omega
  have h := bounded_ticks k F hw
  exact ⟨Send418.first_jump _ _ _ hp,(Send418.second_jump _ _ _ hp).mpr h,
    (Send418.stopped_iff _ _ _).mpr h⟩

noncomputable def output (F : Raw) (i : ℕ) : List Bool :=
  (path solver F i).stk DK.sai

theorem result_at (F : Raw) (i : ℕ) (h : ticks solver F ≤ i) :
    output F i = [decideSAT F] := by
  have h1 := path_trace solver F (ticks solver F) le_rfl
  rw [exact_end] at h1
  have h2 := (Option.some.inj h1).symm
  change path solver F (ticks solver F) =
    Turing.haltList decTM (List.map id (codificaSaida (decideSAT F))) at h2
  rw [List.map_id,halt_eq] at h2
  unfold output
  rw [halted solver F i h,h2]
  rfl

theorem absolute_output (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (F : Raw) (i : ℕ) (h : ticks solver F ≤ i) :
    output F i = [true] ↔ 2 ≤ respostaPsibitFormula c m F := by
  rw [result_at F i h,← resposta_psibit_formula_decide c m hm F]
  simp

theorem ratio_output (c : TGLCoupling) (m : ℕ) (hm : (1-c.beta)^m ≤ 1/2)
    (F : Raw) (z : ℝ) (err : |z-razaoPsibitFormula c m F| ≤ 2*c.beta/5)
    (i : ℕ) (h : ticks solver F ≤ i) :
    output F i = [true] ↔ 1-3*c.beta/5 < z := by
  rw [result_at F i h,← razao_psibit_formula_decide c m hm F z err]
  simp

end Active418
#print axioms Active418.evaluation
#print axioms Active418.universal_stationarity
#print axioms Active418.bounded_ticks
#print axioms Active418.polynomial_checkpoint
#print axioms Active418.result_at
#print axioms Active418.absolute_output
#print axioms Active418.ratio_output
