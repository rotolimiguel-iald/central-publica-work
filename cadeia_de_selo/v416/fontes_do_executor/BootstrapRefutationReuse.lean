import BootstrapNegativeIdentity
import BootstrapBetaBridge
import BootstrapBookEncoding

set_option autoImplicit false

/-!
Reuse of a completed negative reading at the same content-defined point.
This is a semantic bridge for the existing book, not a change to readStep.
The beta bound below is per assignment and spectral iteration: it does not
identify those iterations with local TM2 steps or bound the history length.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.ODentroOuMorto
open TGLExt.OLivroConsultado TGLExt.OSinalDeRetorno
open TGLExt.BootstrapTM2Realization

theorem reachable_book_readable {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (h : readRun φ (initialConfig φ) k = .inl c) :
    ∀ p ∈ c.livro, readableSpectrum p.1 := by
  induction k generalizing c with
  | zero =>
    simp only [readRun_zero, Sum.inl.injEq] at h
    subst c
    simp [initialConfig]
  | succ k ih =>
    rw [readRun_succ] at h
    cases hm : readRun φ (initialConfig φ) k with
    | inr b => simp [hm, advanceRead] at h
    | inl middle =>
      have hs : readStep φ middle = .inl c := by
        simpa [hm, advanceRead] using h
      intro p hp
      rcases book_entry_predecessor φ middle c hs p hp with hp | he
      · exact ih middle hm p hp
      · rw [he]
        exact (reachable_readable φ k middle hm).1

/-- Appending the same door preserves the equality of the two readings,
    including when that door contradicts the point. -/
theorem samePoint_branch_servers {n : ℕ} (S T : Espectro2 n)
    (hS : readableSpectrum S) (hT : readableSpectrum T)
    (hst : mesmoPonto S T = true) (l : Literal n) (x : Fin n → Bool) :
    serveEspectro2 x (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) =
      serveEspectro2 x (T ++ [(mascaraDeLiteral l, valorDeLiteral l)]) := by
  have he := readable_samePoint_servers S T hS hT hst x
  change (S ++ _).all _ = (T ++ _).all _
  simp only [List.all_append]
  exact congrArg (fun a => a &&
    ([(mascaraDeLiteral l, valorDeLiteral l)]).all
      (fun e => TGLExt.AMorteEARessurreicao.paridade2 x e.1 == e.2)) he

/-- A justified negative reading transfers to the same point, regardless of
    the order in which its literal constraints were inscribed. -/
theorem closed_record_refutes_samePoint {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c)
    (p : Espectro2 n × Literal n) (hp : p ∈ c.livro)
    (hc : recordIsClosed c p = true) (T : Espectro2 n)
    (hT : readableSpectrum T) (hpt : mesmoPonto p.1 T = true) :
    mortoNoPonto φ (T, p.2) := by
  have hd := closed_record_refutes_branch φ k c hr p hp hc
  have hP := reachable_book_readable φ k c hr p hp
  intro h
  obtain ⟨x, hx, hs⟩ := h
  apply hd
  refine ⟨x, hx, ?_⟩
  rw [samePoint_branch_servers p.1 T hP hT hpt p.2 x]
  exact hs

/-- The whole beta-weighted reading of the rejected region is unchanged by
    recognition of the same point. This does not evaluate that sum on a tape. -/
theorem samePoint_branch_beta_read {n : ℕ} (φ : CNF n)
    (S T : Espectro2 n) (hS : readableSpectrum S) (hT : readableSpectrum T)
    (hst : mesmoPonto S T = true) (l : Literal n) (β : ℝ) (j : ℕ) :
    (∑ x : Fin n → Bool,
      if serveEspectro2 x (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
      then (1 - β) ^ (j * custoCNF φ x) else 0) =
    ∑ x : Fin n → Bool,
      if serveEspectro2 x (T ++ [(mascaraDeLiteral l, valorDeLiteral l)])
      then (1 - β) ^ (j * custoCNF φ x) else 0 := by
  apply Finset.sum_congr rfl
  intro x _
  rw [samePoint_branch_servers S T hS hT hst l x]

theorem closed_record_positive_cost {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c)
    (p : Espectro2 n × Literal n) (hp : p ∈ c.livro)
    (hc : recordIsClosed c p = true) (x : Fin n → Bool)
    (hx : serveEspectro2 x
      (p.1 ++ [(mascaraDeLiteral p.2, valorDeLiteral p.2)]) = true) :
    1 ≤ custoCNF φ x := by
  have hn : custoCNF φ x ≠ 0 := fun h0 =>
    closed_record_refutes_branch φ k c hr p hp hc ⟨x, h0, hx⟩
  omega

/-- Every assignment in a closed region pays the existing beta decay. There
    is no assumption or conclusion about the number of closed regions. -/
theorem closed_record_beta_weight_le {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c)
    (p : Espectro2 n × Literal n) (hp : p ∈ c.livro)
    (hc : recordIsClosed c p = true) (x : Fin n → Bool)
    (hx : serveEspectro2 x
      (p.1 ++ [(mascaraDeLiteral p.2, valorDeLiteral p.2)]) = true)
    (β : ℝ) (hβ0 : 0 ≤ β) (hβ1 : β ≤ 1) (j : ℕ) :
    (1 - β) ^ (j * custoCNF φ x) ≤ (1 - β) ^ j := by
  have hc1 := closed_record_positive_cost φ k c hr p hp hc x hx
  apply pow_le_pow_of_le_one (by linarith) (by linarith)
  simpa using Nat.mul_le_mul_left j hc1

#print axioms reachable_book_readable
#print axioms samePoint_branch_servers
#print axioms closed_record_refutes_samePoint
#print axioms samePoint_branch_beta_read
#print axioms closed_record_positive_cost
#print axioms closed_record_beta_weight_le

end TGLExt.BootstrapReadStep
