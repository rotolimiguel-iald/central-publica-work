import GuardedScale415
import TGLExt.PsiBitNaFronteira

set_option autoImplicit false

namespace GoalPNP.Scale415Reader

open TGLExt.PonteCookLevin TGLExt.LeiDoDiminuto
open IALD.ParPonderado IALD.PsiBitNaFronteira IALD.RelacaoFronteira
open GoalPNP.GuardedScale415

/-- The finite v415 reader and the pre-normalization scale give the same verdict
on the raw formula. Only the right-hand side takes a Boolean context. -/
theorem word_iff_scale (p : FormulaCrua) :
    word (paraCNF p) = true ↔ ∃ x : Fin (nomesDaFita p) → Bool,
      (3 : ℝ) / 2 < (pack (pairAt (guarded (paraCNF p)) meioTom x)).1 ^ 2 := by
  unfold word
  rw [pairedScan_eq]
  exact (read_spec (paraCNF p)).trans (sat_iff_scale (paraCNF p))

end GoalPNP.Scale415Reader

#print axioms GoalPNP.Scale415Reader.word_iff_scale
