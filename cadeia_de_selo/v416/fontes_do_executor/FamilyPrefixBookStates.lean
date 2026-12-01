import FamilyPrefixBook
import FamilyPrefixDescent

set_option autoImplicit false

/-! The concrete low-door entries and book queries used when returning
from the two suffix visits. These identities alone do not assert reachability. -/
namespace TGLExt.BootstrapFamilyPrefixBookStates

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyShift
open TGLExt.BootstrapSolverShift TGLExt.BootstrapBookShift
open TGLExt.BootstrapCrossContextBook TGLExt.BootstrapFamilyPrefixStates
open TGLExt.BootstrapFamilyPrefixInvariants TGLExt.BootstrapFamilyPrefixDescent
open TGLExt.BootstrapFamilyPrefixBook

variable {n m : ℕ}

@[simp] theorem same_point_self (S : Espectro2 m) : mesmoPonto S S = true :=
  (mesmoPonto_sse S S).mpr (fun _ => rfl)

@[simp] theorem same_low_literal (hm : 4 ≤ m) (i j : Fin 4) (p q : Bool) :
    mesmaLiteral (lowLiteral hm i p) (lowLiteral hm j q) =
      (decide (i = j) && (p == q)) := by
  have hb : (lowIndex hm i == lowIndex hm j) = decide (i = j) := by
    rw [Bool.eq_iff_iff]
    simp [beq_iff_eq]
  simp [mesmaLiteral, lowLiteral, hb]

theorem lifted_book_query_low_false (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (P : Espectro2 m) (B : List (Espectro2 n × Literal n))
    (S : Espectro2 m) (i : Fin 4) (p : Bool) :
    tentadaNoPonto (liftBook h P B) S (lowLiteral hm i p) = false := by
  unfold tentadaNoPonto
  apply List.any_eq_false.mpr
  intro r hr
  obtain ⟨s, hs, rfl⟩ := List.mem_map.mp hr
  have hn : (shiftLiteral4 h s.2).var ≠ (lowLiteral hm i p).var := by
    intro heq
    have hv := congrArg (fun z : Fin m => z.val) heq
    have hi := i.isLt
    dsimp [shiftLiteral4, shiftFin4, lowLiteral, lowIndex] at hv
    omega
  simp only [liftRecord]
  rw [mesmaLiteral_false_of_var_ne _ _ hn]
  simp

def firstLowBook (hm : 4 ≤ m) : List (Espectro2 m × Literal m) :=
  [(singleSpectrum hm 0, lowLiteral hm 2 true), ([], lowLiteral hm 0 true)]

def secondLowBook (hm : 4 ≤ m) : List (Espectro2 m × Literal m) :=
  [(singleSpectrum hm 1, lowLiteral hm 3 true), ([], lowLiteral hm 1 true)]

theorem firstLowBook_low (hm : 4 ≤ m) : lowBook (firstLowBook hm) := by
  intro r hr
  simp only [firstLowBook, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl <;> simp [lowLiteral, lowIndex]

theorem secondLowBook_low (hm : 4 ≤ m) : lowBook (secondLowBook hm) := by
  intro r hr
  simp only [secondLowBook, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl <;> simp [lowLiteral, lowIndex]

theorem first_book_marks_a (hm : 4 ≤ m) :
    tentadaNoPonto (firstLowBook hm) [] (lowLiteral hm 0 true) = true := by
  simp [firstLowBook, tentadaNoPonto]

theorem first_book_marks_c (hm : 4 ≤ m) :
    tentadaNoPonto (firstLowBook hm) (singleSpectrum hm 0) (lowLiteral hm 2 true) = true := by
  simp [firstLowBook, tentadaNoPonto]

theorem first_book_does_not_mark_b (hm : 4 ≤ m) (S : Espectro2 m) :
    tentadaNoPonto (firstLowBook hm) S (lowLiteral hm 1 true) = false := by
  simp [firstLowBook, tentadaNoPonto]

theorem first_book_does_not_mark_d (hm : 4 ≤ m) (S : Espectro2 m) :
    tentadaNoPonto (firstLowBook hm) S (lowLiteral hm 3 true) = false := by
  simp [firstLowBook, tentadaNoPonto]

theorem second_book_marks_b (hm : 4 ≤ m) :
    tentadaNoPonto (secondLowBook hm) [] (lowLiteral hm 1 true) = true := by
  simp [secondLowBook, tentadaNoPonto]

theorem second_book_marks_d (hm : 4 ≤ m) :
    tentadaNoPonto (secondLowBook hm) (singleSpectrum hm 1) (lowLiteral hm 3 true) = true := by
  simp [secondLowBook, tentadaNoPonto]

theorem after_ac_query_low (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n)) (S : Espectro2 m) (i : Fin 4) (p : Bool) :
    tentadaNoPonto (liftBook h (prefixAC hm) B ++ firstLowBook hm) S (lowLiteral hm i p) =
      tentadaNoPonto (firstLowBook hm) S (lowLiteral hm i p) := by
  rw [tentadaNoPonto_append, lifted_book_query_low_false h hm]
  simp

theorem after_bd_query_low (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B C : List (Espectro2 n × Literal n)) (S : Espectro2 m) (i : Fin 4) (p : Bool) :
    tentadaNoPonto
      (liftBook h (prefixBD hm) C ++ secondLowBook hm ++
        liftBook h (prefixAC hm) B ++ firstLowBook hm) S (lowLiteral hm i p) =
      (tentadaNoPonto (secondLowBook hm) S (lowLiteral hm i p) ||
        tentadaNoPonto (firstLowBook hm) S (lowLiteral hm i p)) := by
  simp only [tentadaNoPonto_append, lifted_book_query_low_false h hm]
  simp

end TGLExt.BootstrapFamilyPrefixBookStates

#print axioms TGLExt.BootstrapFamilyPrefixBookStates.lifted_book_query_low_false
#print axioms TGLExt.BootstrapFamilyPrefixBookStates.after_ac_query_low
#print axioms TGLExt.BootstrapFamilyPrefixBookStates.after_bd_query_low
