import BootstrapFieldShift
import BootstrapBookShift

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
Conditional transport of the concrete field detector and its clean-door lists.
The low prefix is required to remain propagation-inert and non-condemning at
every embedded state. Filtering and mapping orders are preserved exactly.
This file does not claim detector completeness, SAT correctness, or a runtime
bound.
-/

namespace TGLExt.BootstrapDetectorShift

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.ATensaoFundamental TGLExt.APodaFechaOContorno
open TGLExt.OLivroConsultado
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapLiteralShift
open TGLExt.BootstrapFieldShift TGLExt.BootstrapBookShift

variable {n m : ℕ}

theorem clausulaCondenada_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula n) :
    clausulaCondenada (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      clausulaCondenada S C := by
  induction C with
  | nil => rfl
  | cons l C ih =>
      simp only [renameClause, List.map_cons, clausulaCondenada, List.all_cons]
      rw [renameLiteral_shiftFin4 h l,
        literalProibida_lowPrefix_lift h P S hP l]
      have htail :
          (C.map (renameLiteral (shiftFin4 h))).all
              (fun z => literalProibida (P ++ liftSpectrum h S) z) =
            C.all (fun z => literalProibida S z) := by
        simpa [clausulaCondenada, renameClause] using ih
      rw [htail]

theorem campoCondena_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (phi : CNF n) :
    campoCondena (renameCNF (shiftFin4 h) phi)
        (P ++ liftSpectrum h S) =
      campoCondena phi S := by
  induction phi with
  | nil => rfl
  | cons C phi ih =>
      simp only [renameCNF, List.map_cons, campoCondena, List.any_cons]
      rw [clausulaCondenada_rename h P S hP C]
      have htail :
          (phi.map (renameClause (shiftFin4 h))).any
              (fun D => clausulaCondenada (P ++ liftSpectrum h S) D) =
            phi.any (fun D => clausulaCondenada S D) := by
        simpa [campoCondena, renameCNF] using ih
      rw [htail]

theorem campoCondena_append {k : ℕ}
    (G phi : CNF k) (S : Espectro2 k) :
    campoCondena (G ++ phi) S =
      (campoCondena G S || campoCondena phi S) := by
  unfold campoCondena
  induction G with
  | nil => rfl
  | cons C G ih =>
      simp only [List.cons_append, List.any_cons]
      rw [ih]
      cases clausulaCondenada S C <;> rfl

theorem campoCondena_prefix_rename (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (hP : lowSpectrum P)
    (hGsafe : campoCondena G (P ++ liftSpectrum h S) = false) :
    campoCondena (G ++ renameCNF (shiftFin4 h) phi)
        (P ++ liftSpectrum h S) =
      campoCondena phi S := by
  rw [campoCondena_append, hGsafe, campoCondena_rename h P S hP phi]
  rfl

theorem condenadaNoCampo_prefix_rename (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (l : Literal n) :
    condenadaNoCampo (G ++ renameCNF (shiftFin4 h) phi)
        (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      condenadaNoCampo phi S l := by
  unfold condenadaNoCampo
  rw [append_literalEquation_shift h P S l]
  rw [fechoDoCampo_ambient_budget h G phi P hP hGfield
    (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])]
  exact campoCondena_prefix_rename h G phi P
    (fechoDoCampo phi (n + 2)
      (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
    hP (hGsafe _)

theorem limpasDe_prefix_rename (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (C : Clausula n) :
    limpasDe (G ++ renameCNF (shiftFin4 h) phi)
        (P ++ liftSpectrum h S) (renameClause (shiftFin4 h) C) =
      (limpasDe phi S C).map (shiftLiteral4 h) := by
  induction C with
  | nil => rfl
  | cons l C ih =>
      simp only [limpasDe, renameClause, List.map_cons, List.filter_cons]
      rw [renameLiteral_shiftFin4 h l,
        retornoUtil_lowPrefix_lift h P S hP l,
        condenadaNoCampo_prefix_rename h G phi P S hP hGfield hGsafe l]
      split <;> simp_all [limpasDe, renameClause]

theorem limpasNoveisDe_liftBook (h : n + 4 ≤ m)
    (G : CNF m) (phi : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (B : List (Espectro2 n × Literal n))
    (hP : lowSpectrum P)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (C : Clausula n) :
    limpasNoveisDe (G ++ renameCNF (shiftFin4 h) phi)
        (liftBook h P B) (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      (limpasNoveisDe phi B S C).map (shiftLiteral4 h) := by
  unfold limpasNoveisDe
  rw [limpasDe_prefix_rename h G phi P S hP hGfield hGsafe C]
  have hfilter : ∀ L : List (Literal n),
      (L.map (shiftLiteral4 h)).filter
          (fun l => !tentadaNoPonto (liftBook h P B)
            (P ++ liftSpectrum h S) l) =
        (L.filter (fun l => !tentadaNoPonto B S l)).map
          (shiftLiteral4 h) := by
    intro L
    induction L with
    | nil => rfl
    | cons l L ih =>
        simp only [List.map_cons, List.filter_cons]
        rw [tentadaNoPonto_liftBook h P B S l hP]
        split <;> simp_all
  exact hfilter (limpasDe phi S C)

end TGLExt.BootstrapDetectorShift

#print axioms TGLExt.BootstrapDetectorShift.campoCondena_prefix_rename
#print axioms TGLExt.BootstrapDetectorShift.condenadaNoCampo_prefix_rename
#print axioms TGLExt.BootstrapDetectorShift.limpasDe_prefix_rename
#print axioms TGLExt.BootstrapDetectorShift.limpasNoveisDe_liftBook
