import TGLExt.Fronteira418.FiltrosDaResposta
import TGLExt.RepeatedSweepTM2

set_option autoImplicit false

/-! A guarda armazenada na resposta, lida por uma varredura com saída limpa. -/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open GoalPNP.RepeatedSweepTM2

/-- A primeira célula fixa a guarda; as demais são apenas consumidas. -/
def guardaDriver : Driver (Option Bool) Bool where
  start := none
  transition g x :=
    (match g with
      | some b => some b
      | none => some (x == Simbolo.um), none)
  finish g := .inl (g.getD false)

private theorem estado_preservado (b : Bool) (w : List Simbolo) :
    (guardaDriver.pass (some b) w).1 = some b := by
  induction w with
  | nil => rfl
  | cons x xs ih => exact ih

private theorem resto_vazio (s : Option Bool) (w : List Simbolo) :
    (guardaDriver.pass s w).2 = [] := by
  induction w generalizing s with
  | nil => rfl
  | cons x xs ih => exact ih _

/-- A varredura da resposta termina exatamente na guarda armazenada. -/
theorem guardaDriver_pass (p : RespostaParcial) :
    (guardaDriver.pass guardaDriver.start (codificaRespostaParcial p)).1 = some p.1 := by
  obtain ⟨b, f, rev⟩ := p
  cases b
  · exact estado_preservado false (codificaEntrada (f, rev))
  · exact estado_preservado true (codificaEntrada (f, rev))

/-- A execução de uma passagem da guarda. -/
def guarda_run (p : RespostaParcial) :
    guardaDriver.Runs guardaDriver.start (codificaRespostaParcial p) p.1 1 := by
  apply Driver.Runs.stop
  rw [guardaDriver_pass]
  rfl

/-- A guarda da resposta é computada em tempo linear, com todas as pilhas limpas. -/
noncomputable def guardaDaResposta :
    Turing.TM2ComputableInPolyTime codificaRespostaParcial
      Turing.TM2Comp.boolEncoding Prod.fst where
  tm := guardaDriver.machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2 * Polynomial.X + 2
  outputsFun := fun p => by
    have run := Driver.outputs (d := guardaDriver) (guarda_run p)
    change Turing.TM2OutputsInTime guardaDriver.machine
      (List.map id (codificaRespostaParcial p))
      (some (List.map id (Turing.TM2Comp.boolEncoding p.1))) _
    simp only [List.map_id]
    refine { run with steps_le_m := ?_ }
    simpa [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X,
      Polynomial.eval_ofNat] using run.steps_le_m

end Fronteira418

#print axioms Fronteira418.guardaDaResposta
