import FamilyPrefixCNFBridge
import FamilyPrefixInvariants

set_option autoImplicit false

/-! Exact book queries for the two disjoint prefix contexts, including
arbitrary records for low-coordinate doors. Reachability is not assumed. -/
namespace TGLExt.BootstrapFamilyPrefixBook

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyShift
open TGLExt.BootstrapSolverShift TGLExt.BootstrapBookShift
open TGLExt.BootstrapCrossContextBook TGLExt.BootstrapFamilyPrefixStates
open TGLExt.BootstrapFamilyPrefixInvariants TGLExt.BootstrapFamilyPrefixCNFBridge

variable {n m : ℕ}

def lowBook (B : List (Espectro2 m × Literal m)) : Prop :=
  ∀ r ∈ B, r.2.var.val < 4

theorem lowBook_query_shift_false (h : n + 4 ≤ m)
    (B : List (Espectro2 m × Literal m)) (hB : lowBook B)
    (S : Espectro2 m) (l : Literal n) :
    tentadaNoPonto B S (shiftLiteral4 h l) = false := by
  apply List.any_eq_false.mpr
  intro r hr
  rw [prefix_literal_does_not_match_shifted r.2 (shiftLiteral4 h l)
    (hB r hr) (shiftLiteral4_var_ge_four h l)]
  simp

theorem ac_book_invisible_in_bd (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (oldBook : List (Espectro2 n × Literal n)) (S : Espectro2 n) (l : Literal n) :
    tentadaNoPonto (liftBook h (prefixAC hm) oldBook)
      (prefixBD hm ++ liftSpectrum h S) (shiftLiteral4 h l) = false := by
  simp [tentadaNoPonto, liftBook, liftRecord, List.any_map, Function.comp_def,
    prefixAC_prefixBD_lift_distinct h hm]

theorem ac_query_ignores_low_book (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n))
    (low : List (Espectro2 m × Literal m)) (hLow : lowBook low)
    (S : Espectro2 n) (l : Literal n) :
    tentadaNoPonto (liftBook h (prefixAC hm) B ++ low)
      (prefixAC hm ++ liftSpectrum h S) (shiftLiteral4 h l) =
        tentadaNoPonto B S l := by
  rw [tentadaNoPonto_append, tentadaNoPonto_liftBook h _ B S l (prefixAC_low hm),
    lowBook_query_shift_false h low hLow]
  simp

theorem bd_query_ignores_ac_and_low_books (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (oldBook newBook : List (Espectro2 n × Literal n))
    (lowBefore lowAfter : List (Espectro2 m × Literal m))
    (hBefore : lowBook lowBefore) (hAfter : lowBook lowAfter)
    (S : Espectro2 n) (l : Literal n) :
    tentadaNoPonto
      (liftBook h (prefixBD hm) newBook ++ lowAfter ++
        liftBook h (prefixAC hm) oldBook ++ lowBefore)
      (prefixBD hm ++ liftSpectrum h S) (shiftLiteral4 h l) =
        tentadaNoPonto newBook S l := by
  simp only [tentadaNoPonto_append,
    tentadaNoPonto_liftBook h (prefixBD hm) newBook S l (prefixBD_low hm),
    lowBook_query_shift_false h lowBefore hBefore,
    lowBook_query_shift_false h lowAfter hAfter,
    ac_book_invisible_in_bd h hm oldBook S l]
  simp

end TGLExt.BootstrapFamilyPrefixBook

#print axioms TGLExt.BootstrapFamilyPrefixBook.lowBook_query_shift_false
#print axioms TGLExt.BootstrapFamilyPrefixBook.ac_query_ignores_low_book
#print axioms TGLExt.BootstrapFamilyPrefixBook.bd_query_ignores_ac_and_low_books
