import TGLExt.Pareamento418.Pay
import TGLExt.AMargemEOAcoplamento
import TGLExt.Fatoracao418.Dense
import TGLExt.Cota418.RelogioPago
import Mathlib
import TGLExt.OAlvoDaCota
import TGLExt.OTracoDaAOrdem
import TGLExt.OPontoDeContradicao
import TGLExt.ONomeEABordaDasMortas
import TGLExt.ALigacaoComORelogio
import TGLExt.OQueSeparaDaFronteira
import TGLExt.AContagemEACarga
import Mathlib.Tactic
import TGLExt.AParedeDaCota
import TGLExt.OPocoEAFronteira
import TGLExt.ONomeComoSuperoperador
import TGLExt.ORelogioDoPareamento
set_option autoImplicit false
set_option maxHeartbeats 1500000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418
open TGLExt.OPontoDeContradicao TGLExt.ORelogioDoPareamento
open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.TetelestaiStop

theorem pr_cut (f : Fm) (n : ℕ) (limit : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    corteNaFita f n = if decideSAT f then n else hit f := by
  classical
  by_cases sat : satisfazivel f
  · have no : ¬ ∃ d, d ≤ n ∧ PontoDeContradicao f d :=
      fun ⟨d,_,hp⟩ => com_ponto_nao_ha_nome f d hp sat
    have yes : decideSAT f = true := by simpa [decideSAT] using sat
    rw [corteNaFita,dif_neg no,yes,if_pos rfl]
  · have k := contradiction_time f sat
    have h : ∃ d, d ≤ n ∧ PontoDeContradicao f d := ⟨hit f,hit_le f n limit,k.1⟩
    have neg : decideSAT f = false := by simpa [decideSAT] using sat
    rw [corteNaFita,dif_pos h,neg,if_neg (by decide)]
    exact le_antisymm (Nat.find_min' h ⟨hit_le f n limit,k.1⟩) (k.2 (Nat.find_spec h).2)

theorem both_cuts (f : Fm) (n : ℕ) (limit : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    hit f ≤ corteNaFita f n ∧
    (readLive (runLive f (hit f)) = some false ↔ PontoDeContradicao f (corteNaFita f n)) := by
  have a := hit_le f n limit
  have b := tetelestai_na_fita f n limit
  constructor
  · rw [pr_cut f n limit];split <;> omega
  · rw [live_read,if_pos le_rfl]
    simp only [Option.some.injEq,decideSAT,decide_eq_false_iff_not,b,not_not]

theorem four_readings (f : Fm) (k K : ℕ) {β δ : ℝ}
    (h0 : 0 < β) (hh : β ≤ 1/2) (hd : 0 < δ)
    (paid : (2:ℝ)^(nomesDaFita f) * (1-β)^K ≤ β/2) :
    let φ := paraCNF f
    let y := readLive (runLive f (hit f))
    (y = some true ↔ signal f k ≠ 0) ∧
    (y = some true ↔ 1 ≤ particao (custoCNF φ) (stopTime (nomesDaFita f) β δ)) ∧
    (y = some true ↔ 1-β < AMargemEOAcoplamento.razao φ (1-β) (corte φ β K)) ∧
    (y = some false ↔ PontoDeContradicao f (corteNaFita f (nomesDaFita f))) := by
  have a := live_paired f k h0 hh hd
  have b := both_cuts f (nomesDaFita f) (fun _ hc _ hp => indice_na_fita f hc hp)
  refine ⟨a.1,a.2.2.1,?_,b.2⟩
  rw [← tetelestai_no_corte (paraCNF f) β h0 (by linarith) K paid,live_read,if_pos le_rfl]
  simp only [Option.some.injEq]
  exact (tape_partition f h0 hh hd).trans
    (stop_decides (nomesDaFita f) h0 hh hd (paraCNF f)).symm

end Pair418
