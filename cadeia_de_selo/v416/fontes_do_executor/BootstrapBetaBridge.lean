import BootstrapReadableState
import BootstrapTermination
import TGLExt.OPassoEOFim

set_option autoImplicit false

/-!
Proof-side bridge from the existing beta reading to reachable bootstrap states.
No new implementation of the real-valued sum is introduced here. The equality
of readings does not identify a global spectral step with a TM2 transition.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OLivroConsultado
open TGLExt.ODentroOuMorto TGLExt.OPassoEOFim

/-- The existing transfer theorem gives equality of all readers of the point. -/
theorem readable_samePoint_servers {n : ℕ} (S T : Espectro2 n)
    (hS : readableSpectrum S) (hT : readableSpectrum T)
    (hst : mesmoPonto S T = true) (x : Fin n → Bool) :
    serveEspectro2 x S = serveEspectro2 x T := by
  apply Bool.eq_iff_iff.mpr
  have hts : mesmoPonto T S = true := by
    rw [mesmoPonto_sse] at hst ⊢
    exact fun j => (hst j).symm
  exact ⟨serve_transfer S T x hS.1 hT.1 hT.2 hst,
    serve_transfer T S x hT.1 hS.1 hS.2 hts⟩

/-- Re-encountering the same point preserves the whole beta-weighted reading,
not only the bit reconstructed at that point. Beta is fixed across both sides. -/
theorem samePoint_preserves_beta_read {n : ℕ} (φ : CNF n)
    (S T : Espectro2 n) (hS : readableSpectrum S) (hT : readableSpectrum T)
    (hst : mesmoPonto S T = true) (β : ℝ) (k : ℕ) :
    (∑ x : Fin n → Bool,
      if serveEspectro2 x S then (1 - β) ^ (k * custoCNF φ x) else 0) =
    ∑ x : Fin n → Bool,
      if serveEspectro2 x T then (1 - β) ^ (k * custoCNF φ x) else 0 := by
  apply Finset.sum_congr rfl
  intro x _
  rw [readable_samePoint_servers S T hS hT hst x]

/-- The invariant applies to actual reached states, without assuming SAT. -/
theorem reachable_samePoint_preserves_beta_read {n : ℕ} (φ : CNF n)
    (i j : ℕ) (c d : Config n)
    (hc : readRun φ (initialConfig φ) i = .inl c)
    (hd : readRun φ (initialConfig φ) j = .inl d)
    (hst : mesmoPonto c.esp d.esp = true) (β : ℝ) (k : ℕ) :
    (∑ x : Fin n → Bool,
      if serveEspectro2 x c.esp then (1 - β) ^ (k * custoCNF φ x) else 0) =
    ∑ x : Fin n → Bool,
      if serveEspectro2 x d.esp then (1 - β) ^ (k * custoCNF φ x) else 0 :=
  samePoint_preserves_beta_read φ c.esp d.esp
    (reachable_readable φ i c hc).1 (reachable_readable φ j d hd).1 hst β k

/-- The operational bootstrap and the existing global beta reading have the
same verdict. This theorem makes no claim about the bootstrap stopping at k. -/
theorem bootstrap_agrees_beta_read {n : ℕ} (φ : CNF n)
    (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ)
    (hk : (n : ℝ) * Real.log 2 / β < k) :
    executeBootstrap φ = true ↔
      1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x) :=
  (executeBootstrap_correct φ).trans
    (bastam_passos_lineares n β hβ0 hβ1 k hk φ)

#print axioms readable_samePoint_servers
#print axioms samePoint_preserves_beta_read
#print axioms reachable_samePoint_preserves_beta_read
#print axioms bootstrap_agrees_beta_read

end TGLExt.BootstrapReadStep
