import BootstrapDetectorShift

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
Additional book records may be ignored only when their concrete query is
proved equal to the query against the lifted book. The stronger corollary
derives that equality from record-by-record irrelevance. No global book or
detector invariant is inferred.
-/

namespace TGLExt.BootstrapDetectorBookExtra

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.ATensaoFundamental TGLExt.APodaFechaOContorno
open TGLExt.OLivroConsultado
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapBookShift TGLExt.BootstrapDetectorShift

variable {n m : ℕ}

theorem limpasNoveisDe_liftBook_append_of_query_eq (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (B : List (Espectro2 n × Literal n))
    (extra : List (Espectro2 m × Literal m))
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (C : Clausula n)
    (hquery : ∀ l ∈ limpasDe phi S C,
      tentadaNoPonto (liftBook h P B ++ extra) (P ++ liftSpectrum h S)
          (shiftLiteral4 h l) =
        tentadaNoPonto (liftBook h P B) (P ++ liftSpectrum h S)
          (shiftLiteral4 h l)) :
    limpasNoveisDe (G ++ renameCNF (shiftFin4 h) phi)
        (liftBook h P B ++ extra) (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      (limpasNoveisDe phi B S C).map (shiftLiteral4 h) := by
  unfold limpasNoveisDe
  rw [limpasDe_prefix_rename h G phi P S hP hGfield hGsafe C]
  have hfilter : ∀ L : List (Literal n),
      (∀ l ∈ L,
        tentadaNoPonto (liftBook h P B ++ extra) (P ++ liftSpectrum h S)
            (shiftLiteral4 h l) =
          tentadaNoPonto (liftBook h P B) (P ++ liftSpectrum h S)
            (shiftLiteral4 h l)) →
      (L.map (shiftLiteral4 h)).filter
          (fun l => !tentadaNoPonto (liftBook h P B ++ extra)
            (P ++ liftSpectrum h S) l) =
        (L.filter (fun l => !tentadaNoPonto B S l)).map
          (shiftLiteral4 h) := by
    intro L hL
    induction L with
    | nil => rfl
    | cons l L ih =>
        have hhead := hL l List.mem_cons_self
        have htail : ∀ z ∈ L,
            tentadaNoPonto (liftBook h P B ++ extra) (P ++ liftSpectrum h S)
                (shiftLiteral4 h z) =
              tentadaNoPonto (liftBook h P B) (P ++ liftSpectrum h S)
                (shiftLiteral4 h z) := by
          intro z hz
          exact hL z (List.mem_cons_of_mem l hz)
        simp only [List.map_cons, List.filter_cons]
        rw [hhead, tentadaNoPonto_liftBook h P B S l hP]
        split <;> simp_all
  exact hfilter (limpasDe phi S C) hquery

theorem limpasNoveisDe_liftBook_append_irrelevant (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (B : List (Espectro2 n × Literal n))
    (extra : List (Espectro2 m × Literal m))
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (C : Clausula n)
    (hirrelevant : ∀ r ∈ extra, ∀ l ∈ limpasDe phi S C,
      (mesmoPonto r.1 (P ++ liftSpectrum h S) &&
        mesmaLiteral r.2 (shiftLiteral4 h l)) = false) :
    limpasNoveisDe (G ++ renameCNF (shiftFin4 h) phi)
        (liftBook h P B ++ extra) (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      (limpasNoveisDe phi B S C).map (shiftLiteral4 h) := by
  apply limpasNoveisDe_liftBook_append_of_query_eq h G phi P S B extra
    hP hGfield hGsafe C
  intro l hl
  exact tentadaNoPonto_append_irrelevant (liftBook h P B) extra
    (P ++ liftSpectrum h S) (shiftLiteral4 h l)
    (fun r hr => hirrelevant r hr l hl)

end TGLExt.BootstrapDetectorBookExtra

#print axioms TGLExt.BootstrapDetectorBookExtra.limpasNoveisDe_liftBook_append_of_query_eq
#print axioms TGLExt.BootstrapDetectorBookExtra.limpasNoveisDe_liftBook_append_irrelevant
