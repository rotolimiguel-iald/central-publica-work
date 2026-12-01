import BootstrapLiteralShift
import BootstrapVariableRenaming

set_option autoImplicit false

/-!
The minimum-return choice preserves order, including first-candidate tie
breaking, under the exact shifted clause cost. `custoDoRetorno` is the number
of violated clauses at a reconstructed point, not machine running time.
The low-prefix satisfaction premise is explicit and is not a SAT assumption
for the suffix or a bound on the bootstrap's number of visits.
-/

namespace TGLExt.BootstrapChoiceShift

open TGLExt.TraducaoTuring TGLExt.AparedeDoPassoIngenuo
open TGLExt.AMorteEARessurreicao TGLExt.OSinalDeRetorno
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte4 TGLExt.ATensaoMinima TGLExt.APodaFechaOContorno
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapSolverShift
open TGLExt.BootstrapLowPrefixShift TGLExt.BootstrapLiteralShift
open TGLExt.BootstrapVariableRenaming

variable {n m : ℕ}

theorem custoCNF_append (Ψ Φ : CNF m) (y : Fin m → Bool) :
    custoCNF (Ψ ++ Φ) y = custoCNF Ψ y + custoCNF Φ y := by
  simp [custoCNF, List.countP_append]

theorem custoCNF_prefix_shift (h : n + 4 ≤ m) (Ψ : CNF m) (φ : CNF n)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) (hΨ : custoCNF Ψ y = 0) :
    custoCNF (Ψ ++ renameCNF (shiftFin4 h) φ) y = custoCNF φ x := by
  rw [custoCNF_append, hΨ, custoCNF_rename _ φ x y hxy]
  simp

theorem lifted_spectrum_snoc_literal (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (l : Literal n) :
    (P ++ liftSpectrum h S) ++
        [(mascaraDeLiteral (shiftLiteral4 h l), valorDeLiteral (shiftLiteral4 h l))] =
      P ++ liftSpectrum h (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) := by
  simp [liftSpectrum, liftEquation, mascaraDeLiteral_shiftLiteral4,
    valorDeLiteral_shiftLiteral4, List.map_append, List.append_assoc]

theorem custoDoRetorno_prefix_shift (h : n + 4 ≤ m) (Ψ : CNF m) (φ : CNF n)
    (P : Espectro2 m) (S : Espectro2 n) (l : Literal n) (hP : lowSpectrum P)
    (hΨ : ∀ T : Espectro2 n,
      custoCNF Ψ (ressurreicaoConstrutiva (P ++ liftSpectrum h T)) = 0) :
    custoDoRetorno (Ψ ++ renameCNF (shiftFin4 h) φ)
        (P ++ liftSpectrum h S) (shiftLiteral4 h l) = custoDoRetorno φ S l := by
  unfold custoDoRetorno
  rw [lifted_spectrum_snoc_literal]
  apply custoCNF_prefix_shift
  · exact ressurreicaoConstrutiva_lowPrefix_lift h P _ hP
  · exact hΨ _

/-- Exact transport of the implemented fold; list order and tie breaking are
preserved. The hypothesis compares clause scores, not machine runtime. -/
theorem oMelhorDe_shift_of_scores (h : n + 4 ≤ m) (Φ : CNF m) (φ : CNF n)
    (Q : Espectro2 m) (S : Espectro2 n) (ls : List (Literal n))
    (hscores : ∀ l : Literal n,
      custoDoRetorno Φ Q (shiftLiteral4 h l) = custoDoRetorno φ S l) :
    oMelhorDe Φ Q (ls.map (shiftLiteral4 h)) =
      (oMelhorDe φ S ls).map (shiftLiteral4 h) := by
  unfold oMelhorDe
  suffices hf : ∀ (xs : List (Literal n)) (acc : Option (Literal n)),
      (xs.map (shiftLiteral4 h)).foldl
        (fun a l => match a with
          | none => some l
          | some r => if custoDoRetorno Φ Q l < custoDoRetorno Φ Q r
              then some l else some r)
        (acc.map (shiftLiteral4 h)) =
      (xs.foldl
        (fun a l => match a with
          | none => some l
          | some r => if custoDoRetorno φ S l < custoDoRetorno φ S r
              then some l else some r) acc).map (shiftLiteral4 h) by
    exact hf ls none
  intro xs
  induction xs with
  | nil => intro acc; rfl
  | cons l xs ih =>
      intro acc
      cases acc with
      | none =>
          simpa only [List.map_cons, List.foldl_cons, Option.map_none,
            Option.map_some] using ih (some l)
      | some r =>
          simp only [List.map_cons, List.foldl_cons, Option.map_some,
            hscores l, hscores r]
          by_cases hlt : custoDoRetorno φ S l < custoDoRetorno φ S r
          · simpa only [hlt, reduceIte, Option.map_some] using ih (some l)
          · simpa only [hlt, reduceIte, Option.map_some] using ih (some r)

theorem oMelhorDe_prefix_shift (h : n + 4 ≤ m) (Ψ : CNF m) (φ : CNF n)
    (P : Espectro2 m) (S : Espectro2 n) (ls : List (Literal n))
    (hP : lowSpectrum P)
    (hΨ : ∀ T : Espectro2 n,
      custoCNF Ψ (ressurreicaoConstrutiva (P ++ liftSpectrum h T)) = 0) :
    oMelhorDe (Ψ ++ renameCNF (shiftFin4 h) φ) (P ++ liftSpectrum h S)
        (ls.map (shiftLiteral4 h)) =
      (oMelhorDe φ S ls).map (shiftLiteral4 h) :=
  oMelhorDe_shift_of_scores h _ φ _ S ls
    (fun l => custoDoRetorno_prefix_shift h Ψ φ P S l hP hΨ)

end TGLExt.BootstrapChoiceShift

#print axioms TGLExt.BootstrapChoiceShift.custoDoRetorno_prefix_shift
#print axioms TGLExt.BootstrapChoiceShift.oMelhorDe_shift_of_scores
#print axioms TGLExt.BootstrapChoiceShift.oMelhorDe_prefix_shift
