import FamilyPrefixSimulation

set_option autoImplicit false

/-!
The completed AC branch does not hide any shifted door in the BD branch.
This discharges the concrete outer-book premise in the BD trace simulation,
including both low-coordinate books. The inner live trace remains an explicit
premise; no recurrence or total runtime bound is asserted by this module.
-/
namespace TGLExt.BootstrapFamilyBDReturn

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapSolverShift TGLExt.BootstrapBookShift
open TGLExt.BootstrapReadStepOuterShift
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixCNFBridge
open TGLExt.BootstrapFamilyPrefixBook TGLExt.BootstrapFamilyPrefixBookStates
open TGLExt.BootstrapFamilyPrefixSimulation
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado

variable {n m : ℕ}

theorem outerIrrelevant_append (h : n + 4 ≤ m) (P : Espectro2 m)
    (A B : List (Espectro2 m × Literal m))
    (hA : outerIrrelevant h P A) (hB : outerIrrelevant h P B) :
    outerIrrelevant h P (A ++ B) := by
  intro T r hr l
  rcases List.mem_append.mp hr with hr | hr
  · exact hA T r hr l
  · exact hB T r hr l

theorem ac_book_outer_irrelevant_in_bd (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n)) :
    outerIrrelevant h (prefixBD hm) (liftBook h (prefixAC hm) B) := by
  intro T r hr l
  obtain ⟨s, hs, rfl⟩ := List.mem_map.mp hr
  simp only [liftRecord]
  rw [prefixAC_prefixBD_lift_distinct h hm s.1 T]
  rfl

theorem bd_outer_book_irrelevant (h : n + 4 ≤ m) (hm : 4 ≤ m)
    (B : List (Espectro2 n × Literal n)) :
    outerIrrelevant h (prefixBD hm)
      (secondLowBook hm ++ liftBook h (prefixAC hm) B ++ firstLowBook hm) := by
  apply outerIrrelevant_append
  · apply outerIrrelevant_append
    · exact low_book_outer_irrelevant h _ _ (secondLowBook_low hm)
    · exact ac_book_outer_irrelevant_in_bd h hm B
  · exact low_book_outer_irrelevant h _ _ (firstLowBook_low hm)

theorem bd_inner_negative_returns (h : n + 4 ≤ m) (hm : 4 ≤ m) (φ : CNF n)
    (top : Espectro2 m) (rest : List (Espectro2 m))
    (oldBook : List (Espectro2 n × Literal n))
    (k : ℕ) (c terminal : Config n) (hc : reconstructed c)
    (hlive : readRun φ c k = .inl terminal)
    (hfalse : readStep φ terminal = .inr false) :
    readRun (prefixCNF hm ++ renameCNF (shiftFin4 h) φ)
      (liftConfigOuter h (prefixBD hm) (top :: rest)
        (secondLowBook hm ++ liftBook h (prefixAC hm) oldBook ++ firstLowBook hm) c)
      (k + 1) =
        .inl ⟨top, ressurreicaoConstrutiva top, rest,
          liftBook h (prefixBD hm) terminal.livro ++
            (secondLowBook hm ++ liftBook h (prefixAC hm) oldBook ++ firstLowBook hm)⟩ := by
  apply TGLExt.BootstrapTraceToReturn.traceToReturn h (prefixBD hm) top rest
    (secondLowBook hm ++ liftBook h (prefixAC hm) oldBook ++ firstLowBook hm)
    φ _ reconstructed
    (fun x y _ hs => readStep_next_reconstructed φ x y hs)
    (fun x hx => readStep_BD_outer h hm φ (top :: rest) _
      (bd_outer_book_irrelevant h hm oldBook) x hx)
    k c terminal hc hlive hfalse

end TGLExt.BootstrapFamilyBDReturn

#print axioms TGLExt.BootstrapFamilyBDReturn.outerIrrelevant_append
#print axioms TGLExt.BootstrapFamilyBDReturn.ac_book_outer_irrelevant_in_bd
#print axioms TGLExt.BootstrapFamilyBDReturn.bd_outer_book_irrelevant
#print axioms TGLExt.BootstrapFamilyBDReturn.bd_inner_negative_returns
