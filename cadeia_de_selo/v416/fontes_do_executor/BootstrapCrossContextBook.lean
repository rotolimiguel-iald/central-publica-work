import BootstrapBookShift

set_option autoImplicit false

/-!
The concrete memoization key retains the low-coordinate context. A difference
in that context prevents reuse across the two lifted subproblems, irrespective
of their remaining spectra. Reachability and recurrence are not assumed here.
-/

namespace TGLExt.BootstrapCrossContextBook

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OLivroConsultado TGLExt.BootstrapFamilyContext
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapSolverShift
open TGLExt.BootstrapLowPrefixShift TGLExt.BootstrapBookShift

variable {n m : ℕ}

theorem mesmoPonto_cross_context_false (h : n + 4 ≤ m)
    (P Q : Espectro2 m) (S T : Espectro2 n) (j : Fin m)
    (hj : j.val < 4) (hne : conteudoDe P j ≠ conteudoDe Q j) :
    mesmoPonto (P ++ liftSpectrum h S) (Q ++ liftSpectrum h T) = false := by
  apply mesmoPonto_false_of_conteudo_ne _ _ j
  rw [conteudoDe_lowPrefix_outside h P S j (Or.inl hj),
    conteudoDe_lowPrefix_outside h Q T j (Or.inl hj)]
  exact hne

theorem tentadaNoPonto_cross_context_false (h : n + 4 ≤ m)
    (P Q : Espectro2 m) (B : List (Espectro2 n × Literal n))
    (S : Espectro2 n) (l : Literal n) (j : Fin m)
    (hj : j.val < 4) (hne : conteudoDe P j ≠ conteudoDe Q j) :
    tentadaNoPonto (liftBook h P B) (Q ++ liftSpectrum h S)
      (shiftLiteral4 h l) = false := by
  simp [tentadaNoPonto, liftBook, liftRecord, List.any_map, Function.comp_def,
    mesmoPonto_cross_context_false h P Q _ S j hj hne]

theorem tentadaNoPonto_append (A B : List (Espectro2 m × Literal m))
    (S : Espectro2 m) (l : Literal m) :
    tentadaNoPonto (A ++ B) S l =
      (tentadaNoPonto A S l || tentadaNoPonto B S l) := by
  simp [tentadaNoPonto, List.any_append]

/-- The second context sees only its own lifted book; records from the first
context do not suppress any of its candidate ports. This is an exact identity
of the book query, not a proof that the execution visits either context. -/
theorem second_context_ignores_first_book (h : n + 4 ≤ m)
    (P Q : Espectro2 m) (oldBook newBook : List (Espectro2 n × Literal n))
    (S : Espectro2 n) (l : Literal n) (j : Fin m)
    (hQ : lowSpectrum Q) (hj : j.val < 4)
    (hne : conteudoDe P j ≠ conteudoDe Q j) :
    tentadaNoPonto (liftBook h Q newBook ++ liftBook h P oldBook)
        (Q ++ liftSpectrum h S) (shiftLiteral4 h l) =
      tentadaNoPonto newBook S l := by
  rw [tentadaNoPonto_append, tentadaNoPonto_liftBook h Q newBook S l hQ,
    tentadaNoPonto_cross_context_false h P Q oldBook S l j hj hne]
  simp

end TGLExt.BootstrapCrossContextBook

#print axioms TGLExt.BootstrapCrossContextBook.mesmoPonto_cross_context_false
#print axioms TGLExt.BootstrapCrossContextBook.tentadaNoPonto_cross_context_false
#print axioms TGLExt.BootstrapCrossContextBook.second_context_ignores_first_book
