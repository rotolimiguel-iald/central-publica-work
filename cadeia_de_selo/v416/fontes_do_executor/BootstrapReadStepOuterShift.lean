import BootstrapReadStepShift
import BootstrapDetectorBookExtra

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
One-step transport with an outer stack and an extra, proved-irrelevant book.
Unlike the pure lifting theorem, an inner negative terminal is interpreted
correctly: with an outer frame present the large transition pops that frame;
it does not emit a global negative signal.

The theorem is still conditional and local.  It does not prove that the
family reaches the state, that the extra book is irrelevant, or that a whole
inner trace terminates.
-/

namespace TGLExt.BootstrapReadStepOuterShift

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OPassoFiel
open TGLExt.AparedeDoPassoIngenuo TGLExt.OSinalDeRetorno TGLExt.OSolverGF2
open TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.OAlgoritmoPenP TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapVariableRenaming TGLExt.BootstrapDescentShift
open TGLExt.BootstrapCanonicalDescentShift TGLExt.BootstrapChoiceShift
open TGLExt.BootstrapBookShift TGLExt.BootstrapDetectorShift
open TGLExt.BootstrapDetectorBookExtra TGLExt.BootstrapReadStepShift

variable {n m : ℕ}

def liftConfigOuterAt (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (y : Fin m → Bool) (c : Config n) : Config m :=
  ⟨P ++ liftSpectrum h c.esp, y,
    liftStack h P c.pilha ++ outerStack,
    liftBook h P c.livro ++ outerBook⟩

def liftConfigOuter (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (c : Config n) : Config m :=
  let Q := P ++ liftSpectrum h c.esp
  liftConfigOuterAt h P outerStack outerBook (ressurreicaoConstrutiva Q) c

/-- `false` is lifted as a pop when an outer frame remains.  The book at that
pop is the book of the input state, since the exhausted-door branch does not
write a record. -/
def liftOuterReadResult (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (input : Config n) : ReadStep n → ReadStep m
  | .inl next => .inl (liftConfigOuter h P outerStack outerBook next)
  | .inr true => .inr true
  | .inr false =>
      match outerStack with
      | [] => .inr false
      | Q :: rest => .inl ⟨Q, ressurreicaoConstrutiva Q, rest,
          liftBook h P input.livro ++ outerBook⟩

theorem readStep_prefix_shift_with_outer (h : n + 4 ≤ m)
    (G : CNF m) (φ : CNF n) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (c : Config n) (y : Fin m → Bool)
    (hLowCNF : lowCNF G) (hSat : prefixSatisfied G y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = c.ponto i)
    (hGfield : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (hGsafe : ∀ T : Espectro2 n,
      campoCondena G (P ++ liftSpectrum h T) = false)
    (hGcost : ∀ T : Espectro2 n,
      custoCNF G (ressurreicaoConstrutiva (P ++ liftSpectrum h T)) = 0)
    (hOuterIrrelevant : ∀ (T : Espectro2 n) (C : Clausula n)
      (r : Espectro2 m × Literal m), r ∈ outerBook →
      ∀ l ∈ limpasDe φ T C,
        (mesmoPonto r.1 (P ++ liftSpectrum h T) &&
          mesmaLiteral r.2 (shiftLiteral4 h l)) = false) :
    readStep (G ++ renameCNF (shiftFin4 h) φ)
        (liftConfigOuterAt h P outerStack outerBook y c) =
      liftOuterReadResult h P outerStack outerBook c (readStep φ c) := by
  rcases c with ⟨S, x, stack, book⟩
  have hcost := canonical_cost_prefix_shift h G φ P S x y
    hLowCNF hSat hLowP hyP hxy
  have hfirst := canonical_first_unsatisfied_prefix_shift h G φ P S x y
    hLowCNF hSat hLowP hyP hxy
  have hbest := oMelhorDe_prefix_shift h G φ P S
    (hP := hLowP) (hΨ := hGcost)
  simp only [canonicalDescent] at hcost hfirst
  unfold readStep
  dsimp only [liftConfigOuterAt]
  rw [hcost]
  by_cases hz :
      custoCNF φ (descerGenerico passoFiel φ S φ.length ([], x)).2 = 0
  · simp [hz, liftOuterReadResult]
  · rw [if_neg hz, if_neg hz, hfirst]
    cases hc : primeiraSemPar φ
        (descerGenerico passoFiel φ S φ.length ([], x)).2 with
    | none =>
        have hex := a_primeira_sem_par_existe φ
          (descerGenerico passoFiel φ S φ.length ([], x)).2 hz
        simp [hc] at hex
    | some C =>
        simp only [hc, Option.map_some]
        rw [limpasNoveisDe_liftBook_append_irrelevant h G φ P S book
          outerBook hLowP hGfield hGsafe C
          (fun r hr l hl => hOuterIrrelevant S C r hr l hl)]
        cases hn : limpasNoveisDe φ book S C with
        | nil =>
            simp only [hn, List.map_nil]
            cases stack with
            | nil =>
                cases outerStack <;>
                  simp [liftStack, liftOuterReadResult, liftConfigOuter,
                    liftConfigOuterAt]
            | cons top rest =>
                simp [liftStack, liftOuterReadResult, liftConfigOuter,
                  liftConfigOuterAt]
        | cons l ls =>
            simp only [hn, List.map_cons]
            have hbestCons := hbest (l :: ls)
            simp only [List.map_cons] at hbestCons
            rw [hbestCons]
            cases hb : oMelhorDe φ S (l :: ls) with
            | none =>
                have hempty := o_melhor_de_none φ S (l :: ls) hb
                simp at hempty
            | some chosen =>
                simp only [hb, Option.map_some]
                rw [lifted_spectrum_snoc_literal h P S chosen]
                rfl

#print axioms liftConfigOuter
#print axioms liftOuterReadResult
#print axioms readStep_prefix_shift_with_outer

end TGLExt.BootstrapReadStepOuterShift
