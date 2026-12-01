import BootstrapDescentShift
import BootstrapChoiceShift

set_option autoImplicit false

/-!
Canonical-fuel form of the faithful descent transport.  The large formula
uses its own list length as fuel, exactly as `readStep` does.  The small run is
first extended to that same fuel and then collapsed back to `φ.length` using
the pinned fixed-point theorem.

This module transports only the read point, first unsatisfied clause, and
clause score.  It does not transport the rest of `readStep`, field closure,
the book/stack transition, a recurrence, or a time bound.
-/

namespace TGLExt.BootstrapCanonicalDescentShift

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OPassoFiel
open TGLExt.AparedeDoPassoIngenuo
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapVariableRenaming TGLExt.BootstrapDescentShift
open TGLExt.BootstrapChoiceShift

variable {n m : ℕ}

def canonicalDescent {r : ℕ} (φ : CNF r) (S : Espectro2 r)
    (x : Fin r → Bool) : EstadoDescida r :=
  descerGenerico passoFiel φ S φ.length ([], x)

/-- Once the pinned faithful descent has consumed `φ.length` steps, adding
fuel cannot change either its read log or its point. -/
theorem faithful_descent_stable_after_length {r : ℕ}
    (φ : CNF r) (S : Espectro2 r) (x : Fin r → Bool) (extra : ℕ) :
    descerGenerico passoFiel φ S (φ.length + extra) ([], x) =
      canonicalDescent φ S x := by
  unfold canonicalDescent
  rw [descer_add_generico]
  exact pinado_persiste_generico passoFiel φ S _
    (a_descida_fiel_estaciona φ S x) extra

/-- Exact transport when each side uses its own canonical formula-length
fuel.  The prefix contributes extra large-side steps, but those are harmless
on the already-fixed small state. -/
theorem canonicalDescent_prefix_shift (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (hLowCNF : lowCNF Ψ) (hSat : prefixSatisfied Ψ y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    let small := canonicalDescent φ S x
    let bigφ := Ψ ++ renameCNF (shiftFin4 h) φ
    let big := canonicalDescent bigφ (P ++ liftSpectrum h S) y
    big.1 = liftRead h small.1 ∧
      (∀ i, big.2 (shiftFin4 h i) = small.2 i) ∧
      prefixSatisfied Ψ big.2 ∧ serveEspectro2 big.2 P = true := by
  dsimp only [canonicalDescent]
  have ht := descerGenerico_prefix_shift h Ψ φ P S hLowCNF hLowP
    (Ψ ++ renameCNF (shiftFin4 h) φ).length [] x y hSat hyP hxy
  have hlen :
      (Ψ ++ renameCNF (shiftFin4 h) φ).length = φ.length + Ψ.length := by
    simp only [List.length_append, renameCNF_length]
    omega
  rw [hlen] at ht
  rw [faithful_descent_stable_after_length φ S x Ψ.length] at ht
  simpa [liftRead, canonicalDescent, Nat.add_comm] using ht

/-- The first unsatisfied clause seen at the canonical large read point is
exactly the renamed first unsatisfied suffix clause. -/
theorem canonical_first_unsatisfied_prefix_shift (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (hLowCNF : lowCNF Ψ) (hSat : prefixSatisfied Ψ y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    let small := canonicalDescent φ S x
    let bigφ := Ψ ++ renameCNF (shiftFin4 h) φ
    let big := canonicalDescent bigφ (P ++ liftSpectrum h S) y
    primeiraSemPar bigφ big.2 =
      (primeiraSemPar φ small.2).map (renameClause (shiftFin4 h)) := by
  dsimp only
  have ht := canonicalDescent_prefix_shift h Ψ φ P S x y
    hLowCNF hSat hLowP hyP hxy
  exact primeiraSemPar_prefix_rename h Ψ φ _ _ ht.2.1 ht.2.2.1

/-- Clause score at the canonical large read point is exactly the suffix
score.  This is a clause count, not a transition or TM2 running time. -/
theorem canonical_cost_prefix_shift (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (hLowCNF : lowCNF Ψ) (hSat : prefixSatisfied Ψ y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    let small := canonicalDescent φ S x
    let bigφ := Ψ ++ renameCNF (shiftFin4 h) φ
    let big := canonicalDescent bigφ (P ++ liftSpectrum h S) y
    custoCNF bigφ big.2 = custoCNF φ small.2 := by
  dsimp only
  have ht := canonicalDescent_prefix_shift h Ψ φ P S x y
    hLowCNF hSat hLowP hyP hxy
  apply custoCNF_prefix_shift h Ψ φ _ _ ht.2.1
  exact (custoCNF_zero_sse Ψ _).2 ht.2.2.1

#print axioms faithful_descent_stable_after_length
#print axioms canonicalDescent_prefix_shift
#print axioms canonical_first_unsatisfied_prefix_shift
#print axioms canonical_cost_prefix_shift

end TGLExt.BootstrapCanonicalDescentShift
