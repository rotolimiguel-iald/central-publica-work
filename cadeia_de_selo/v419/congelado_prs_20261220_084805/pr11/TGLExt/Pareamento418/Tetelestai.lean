import TGLExt.Pareamento418.Pairing
import TGLExt.Pareamento418.Projector
import TGLExt.Pareamento418.PhysicalStop
import TGLExt.TM2Ativa418.Barrier
set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.TetelestaiStop TGLExt.OPocoEAFronteira TGLExt.ONomeComoSuperoperador
open TGLExt.OPontoDeContradicao

theorem time_after (F : Fm) (jump : ℕ) :
    IsLeast {r : ℕ | tick (tick^[jump+r] [norm F]) = tick^[jump+r] [norm F]}
      (hit F - jump) := by
  constructor
  · exact (first_fixed _ _).mpr (by omega)
  · intro r e
    have a := (first_fixed F (jump+r)).mp e
    omega

theorem first_close (F : Fm) :
    hit F ≤ nomesDaFita F ∧
    (∀ k, k < hit F → tick (tick^[k] [norm F]) ≠ tick^[k] [norm F]) := by
  exact ⟨hit_le F _ (fun _ hc _ hp => indice_na_fita F hc hp),
    fun _ h eq => Nat.not_le.mpr h ((first_fixed _ _).mp eq)⟩

theorem terminal_value (F : Fm) :
    verdict (tick^[hit F] [norm F]) = some (decideSAT F) := by
  rw [rerun,if_pos le_rfl]

theorem contradiction_time (F : Fm) (h : ¬ satisfazivel F) :
    IsLeast {d | PontoDeContradicao F d} (hit F) := by
  have hn : decideSAT F = false := by simpa only [decideSAT,decide_eq_false_iff_not] using h
  constructor
  · exact (no_iff _ _).mp ((at_hit F).trans (by rw [hn]))
  · intro d hd
    by_contra! e
    have v := (no_iff F d).mpr hd
    rw [before F d e] at v
    contradiction

theorem success_time (F : Fm) (h : satisfazivel F) :
    IsLeast {d | ∃ w : List Bool, w.length = d ∧ verificaNaFita F w = true} (hit F) := by
  have hy : decideSAT F = true := by simpa only [decideSAT,decide_eq_true_eq] using h
  constructor
  · exact (yes_iff _ _).mp ((at_hit F).trans (by rw [hy]))
  · intro d hd
    by_contra! e
    have v := (yes_iff F d).mpr hd
    rw [before F d e] at v
    contradiction

noncomputable def signal (F : Fm) (k : ℕ) :=
  (poco (referenteDe F) 0)^[k+1] (fun _ => (1 : ℝ))

theorem signal_done (F : Fm) (k : ℕ) :
    signal F k = signal F 0 := by
  unfold signal
  rw [uma_aplicacao_basta _ (o_referente_relido F),uma_aplicacao_basta _ (o_referente_relido F)]

theorem paired_reading (F : Fm) (k : ℕ) {β δ : ℝ}
    (h0 : 0 < β) (hh : β ≤ 1/2) (hd : 0 < δ) :
    let z := particao (custoCNF (paraCNF F)) (stopTime (nomesDaFita F) β δ)
    let b := verdict (tick^[hit F] [norm F])
    (b = some true ↔ signal F k ≠ 0) ∧
    (b = some false ↔ signal F k = 0) ∧
    (b = some true ↔ 1 ≤ z) ∧ (b = some false ↔ z < 1) := by
  dsimp only
  have sr : signal F k ≠ 0 ↔ decideSAT F = true := by
    rw [signal_done]
    exact a_correcao F
  rw [terminal_value]
  have neg : signal F k = 0 ↔ ¬ decideSAT F = true := by rw [← sr,not_not]
  rw [neg,sr,← not_le,← tape_partition F h0 hh hd]
  cases decideSAT F <;> simp

theorem tape_time_after (F : Fm) (jump : ℕ) :
    IsLeast {r : ℕ | noChange F (jump+r)} (Basin418.ticks Active418.solver F - jump) := by
  constructor
  · exact (Send418.stopped_iff Active418.solver F _).mpr (by omega)
  · intro r e
    have h := (Send418.stopped_iff Active418.solver F (jump+r)).mp e
    omega

theorem tape_cost_per_observation (F : Fm) (h : ¬ satisfazivel F) (jump : ℕ) :
    2^Active418.width F - jump ≤ Basin418.ticks Active418.solver F - jump ∧
    Basin418.ticks Active418.solver F - jump ≤
      Active418.cost (Active418.lengthOf F) (Active418.width F) - jump :=
  ⟨Nat.sub_le_sub_right (Active418.clock_lower F h) _,
    Nat.sub_le_sub_right (Active418.clock_upper F) _⟩

end Pair418
#print axioms Pair418.time_after
#print axioms Pair418.first_close
#print axioms Pair418.terminal_value
#print axioms Pair418.contradiction_time
#print axioms Pair418.success_time
#print axioms Pair418.signal_done
#print axioms Pair418.paired_reading
#print axioms Pair418.tape_time_after
#print axioms Pair418.tape_cost_per_observation
