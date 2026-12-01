import BootstrapCanonicalDescentShift
import BootstrapDetectorShift
import BootstrapReadStep

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
Conditional transport of the complete semantic `readStep` through a disjoint
four-coordinate prefix.  Every premise used by the transition remains
explicit: prefix satisfaction, service of the prefix spectrum, inert field,
non-condemning prefix, and zero prefix clause score at reconstructed points.

This is a one-step simulation theorem.  It does not prove that a concrete
family reaches the premises, that two branches are visited, a recurrence, or
any machine-time bound.
-/

namespace TGLExt.BootstrapReadStepShift

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OPassoFiel
open TGLExt.AparedeDoPassoIngenuo TGLExt.OSinalDeRetorno TGLExt.OSolverGF2
open TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapVariableRenaming TGLExt.BootstrapDescentShift
open TGLExt.BootstrapCanonicalDescentShift TGLExt.BootstrapChoiceShift
open TGLExt.BootstrapBookShift TGLExt.BootstrapDetectorShift

variable {n m : ℕ}

def liftStack (h : n + 4 ≤ m) (P : Espectro2 m)
    (stack : List (Espectro2 n)) : List (Espectro2 m) :=
  stack.map (fun S => P ++ liftSpectrum h S)

def liftConfigAt (h : n + 4 ≤ m) (P : Espectro2 m)
    (y : Fin m → Bool) (c : Config n) : Config m :=
  ⟨P ++ liftSpectrum h c.esp, y, liftStack h P c.pilha,
    liftBook h P c.livro⟩

def liftConfig (h : n + 4 ≤ m) (P : Espectro2 m)
    (c : Config n) : Config m :=
  let Q := P ++ liftSpectrum h c.esp
  liftConfigAt h P (ressurreicaoConstrutiva Q) c

def liftReadResult (h : n + 4 ≤ m) (P : Espectro2 m) :
    ReadStep n → ReadStep m
  | .inl c => .inl (liftConfig h P c)
  | .inr b => .inr b

/-- One whole `readStep` commutes with the prefix embedding under the exact
semantic premises used by the detector and return-score layers. -/
theorem readStep_prefix_shift (h : n + 4 ≤ m)
    (G : CNF m) (φ : CNF n) (P : Espectro2 m)
    (c : Config n) (y : Fin m → Bool)
    (hLowCNF : lowCNF G) (hSat : prefixSatisfied G y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = c.ponto i)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (hGcost : ∀ T : Espectro2 n,
      custoCNF G (ressurreicaoConstrutiva (P ++ liftSpectrum h T)) = 0) :
    readStep (G ++ renameCNF (shiftFin4 h) φ) (liftConfigAt h P y c) =
      liftReadResult h P (readStep φ c) := by
  rcases c with ⟨S, x, stack, book⟩
  have hcost := canonical_cost_prefix_shift h G φ P S x y
    hLowCNF hSat hLowP hyP hxy
  have hfirst := canonical_first_unsatisfied_prefix_shift h G φ P S x y
    hLowCNF hSat hLowP hyP hxy
  have hclean := limpasNoveisDe_liftBook h G φ P S book
    hLowP hGfield hGsafe
  have hbest := oMelhorDe_prefix_shift h G φ P S
    (hP := hLowP) (hΨ := hGcost)
  simp only [canonicalDescent] at hcost hfirst
  unfold readStep
  dsimp only [liftConfigAt]
  rw [hcost]
  by_cases hz :
      custoCNF φ (descerGenerico passoFiel φ S φ.length ([], x)).2 = 0
  · simp [hz, liftReadResult]
  · rw [if_neg hz, if_neg hz, hfirst]
    cases hc : primeiraSemPar φ
        (descerGenerico passoFiel φ S φ.length ([], x)).2 with
    | none => simp [hc, liftReadResult]
    | some C =>
        simp only [hc, Option.map_some]
        rw [hclean C]
        cases hn : limpasNoveisDe φ book S C with
        | nil =>
            simp only [hn, List.map_nil]
            cases stack with
            | nil => rfl
            | cons top rest =>
                simp [liftStack, liftReadResult, liftConfig, liftConfigAt]
        | cons l ls =>
            simp only [hn, List.map_cons]
            have hbestCons := hbest (l :: ls)
            simp only [List.map_cons] at hbestCons
            rw [hbestCons]
            cases hb : oMelhorDe φ S (l :: ls) with
            | none => simp [hb, liftReadResult]
            | some chosen =>
                simp only [hb, Option.map_some]
                rw [lifted_spectrum_snoc_literal h P S chosen]
                rfl

#print axioms liftConfig
#print axioms liftReadResult
#print axioms readStep_prefix_shift

end TGLExt.BootstrapReadStepShift
