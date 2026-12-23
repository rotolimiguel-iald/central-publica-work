import TGLExt.TM2Ativa418.Reader
import TGLExt.TM2Ativa418.Lower
import TGLExt.TM2Ativa418.Family
import TGLExt.Envio418.ClockBridge
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open TGLExt TGLExt.ALigacaoComORelogio Fronteira418 Gap418 Basin418

theorem costly (F : Raw) (hu : ¬ satisfazivel F) :
    Prefix (Turing.initList decTM (codificaSoFormula F)) (2^width F) := by
  obtain ⟨sg,h⟩ := first_scan F
  exact join h (long_search F hu (2^width F) (table F) sg
    (by rw [(ready _ (no_high F)).2,Nat.zero_add,count_eq];rfl))

theorem clock_lower (F : Raw) (hu : ¬ satisfazivel F) :
    2^width F ≤ ticks solver F := by
  have h : Prefix (Turing.initList decTM (List.map id (codificaSoFormula F))) (2^width F) := by
    rw [List.map_id]
    exact costly F hu
  exact prefix_le_halt (b := Turing.haltList decTM (List.map id (codificaSaida (decideSAT F))))
    h rfl (instanceRun F).toEvalsTo

theorem tight_on_unsat (F : Raw) (hu : ¬ satisfazivel F) :
    2^width F ≤ ticks solver F ∧ ticks solver F ≤ cost (lengthOf F) (width F) :=
  ⟨clock_lower F hu,clock_upper F⟩

theorem no_polynomial (p : Polynomial ℕ) :
    ∃ n, p.eval (lengthIn (pairs n)) < ticks solver (pairs n) := by
  obtain ⟨n,h⟩ := beats p
  exact ⟨n,lt_of_lt_of_le h (clock_lower _ (contradictory n))⟩

theorem no_uniform_stationarity (p : Polynomial ℕ) :
    ∃ n, passoDaFita solver.tm (path solver (pairs n) (p.eval (lengthIn (pairs n)))) ≠
      path solver (pairs n) (p.eval (lengthIn (pairs n))) := by
  obtain ⟨n,h⟩ := no_polynomial p
  exact ⟨n,fun e => Nat.not_le.mpr h ((Send418.stopped_iff _ _ _).mp e)⟩

theorem no_second_jump (p : Polynomial ℕ) (hp : ∀ f, 0 < p.eval (lengthIn f)) :
    ∃ n, Send418.Jump solver p (pairs n) 0 ∧ ¬ Send418.Jump solver p (pairs n) 1 := by
  obtain ⟨n,h⟩ := no_polynomial p
  exact ⟨n,Send418.first_jump _ _ _ (hp _),
    fun e => Nat.not_le.mpr h ((Send418.second_jump _ _ _ (hp _)).mp e)⟩

theorem no_realization : ¬ Nonempty (IALDUmaTransicao solver) := by
  intro h
  obtain ⟨p,hp⟩ := (Send418.same_machine solver).mp h
  obtain ⟨n,hn⟩ := no_polynomial p
  exact Nat.not_le.mpr hn (hp _)

end Active418
#print axioms Active418.costly
#print axioms Active418.clock_lower
#print axioms Active418.tight_on_unsat
#print axioms Active418.no_polynomial
#print axioms Active418.no_uniform_stationarity
#print axioms Active418.no_second_jump
#print axioms Active418.no_realization
