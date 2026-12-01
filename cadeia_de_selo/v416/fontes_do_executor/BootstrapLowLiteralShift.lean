import BootstrapLiteralShift

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
Low-coordinate literals are unaffected by the four-place lifted block.  The
result is operational: reduction, the two field predicates, return usefulness,
and one propagation scan are transported exactly.  No satisfiability,
recurrence, or total runtime claim is made.
-/

namespace TGLExt.BootstrapLowLiteralShift

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OSolverGF2 TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift

variable {n m : ℕ}

def lowClause (C : Clausula m) : Prop :=
  ∀ l ∈ C, l.var.val < 4

def lowCNF (G : CNF m) : Prop :=
  ∀ C ∈ G, lowClause C

theorem mascaraDeLiteral_lowMask (l : Literal m) (hl : l.var.val < 4) :
    lowMask (mascaraDeLiteral l) := by
  intro j hj
  have hne : j ≠ l.var := by
    intro heq
    subst j
    omega
  simp [mascaraDeLiteral, hne]

/-- A low-supported equation never fires on a pivot created by the shifted
    block, because every such pivot has coordinate at least four. -/
theorem reduzirNova_low_against_lift (h : n + 4 ≤ m)
    (a : Fin m → Bool) (v : ZMod 2) (S : Espectro2 n)
    (ha : lowMask a) :
    reduzirNova a v (liftSpectrum h S) = (a, v) := by
  unfold liftSpectrum reduzirNova
  induction S with
  | nil => rfl
  | cons e S ih =>
      simp only [List.map_cons, List.foldl_cons, liftEquation_fst,
        liftEquation_snd]
      cases hp : bitPivo e.1 with
      | none =>
          have hlift : bitPivo (liftMask h e.1) = none := by
            rw [bitPivo_liftMask, hp]
            rfl
          simp only [hlift]
          exact ih
      | some q =>
          have hlift : bitPivo (liftMask h e.1) = some (shiftFin4 h q) := by
            rw [bitPivo_liftMask, hp]
            rfl
          have hafalse : a (shiftFin4 h q) = false := by
            apply ha
            simp
          simp only [hlift, hafalse, Bool.false_eq_true, reduceIte]
          exact ih

theorem reducaoLiteral_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal m) (hl : l.var.val < 4) :
    reducaoLiteral (P ++ liftSpectrum h S) l = reducaoLiteral P l := by
  unfold reducaoLiteral
  rw [oEscalonado_lowPrefix_lift h P S hP, reduzirNova_append]
  rw [reduzirNova_low_against_lift h (mascaraDeLiteral l)
    (valorDeLiteral l) (oEscalonado S) (mascaraDeLiteral_lowMask l hl)]

theorem literalImplicada_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal m) (hl : l.var.val < 4) :
    literalImplicada (P ++ liftSpectrum h S) l = literalImplicada P l := by
  unfold literalImplicada
  rw [reducaoLiteral_lowPrefix_lift h P S hP l hl]

theorem literalProibida_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal m) (hl : l.var.val < 4) :
    literalProibida (P ++ liftSpectrum h S) l = literalProibida P l := by
  unfold literalProibida
  rw [reducaoLiteral_lowPrefix_lift h P S hP l hl]

theorem retornoUtil_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal m) (hl : l.var.val < 4) :
    retornoUtil (P ++ liftSpectrum h S) l = retornoUtil P l := by
  unfold retornoUtil
  rw [oEscalonado_lowPrefix_lift h P S hP, reduzirNova_append]
  rw [reduzirNova_low_against_lift h (mascaraDeLiteral l)
    (valorDeLiteral l) (oEscalonado S) (mascaraDeLiteral_lowMask l hl)]

theorem any_literalImplicada_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula m) (hC : lowClause C) :
    C.any (fun l => literalImplicada (P ++ liftSpectrum h S) l) =
      C.any (fun l => literalImplicada P l) := by
  induction C with
  | nil => rfl
  | cons l C ih =>
      have hl : l.var.val < 4 := hC l List.mem_cons_self
      have htail : lowClause C := by
        intro z hz
        exact hC z (List.mem_cons_of_mem l hz)
      simp only [List.any_cons]
      rw [literalImplicada_lowPrefix_lift h P S hP l hl, ih htail]

theorem filter_literalProibida_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula m) (hC : lowClause C) :
    C.filter (fun l => !literalProibida (P ++ liftSpectrum h S) l) =
      C.filter (fun l => !literalProibida P l) := by
  induction C with
  | nil => rfl
  | cons l C ih =>
      have hl : l.var.val < 4 := hC l List.mem_cons_self
      have htail : lowClause C := by
        intro z hz
        exact hC z (List.mem_cons_of_mem l hz)
      simp only [List.filter_cons]
      rw [literalProibida_lowPrefix_lift h P S hP l hl, ih htail]

theorem passoDePropagacao_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula m) (hC : lowClause C) :
    passoDePropagacao (P ++ liftSpectrum h S) C = passoDePropagacao P C := by
  unfold passoDePropagacao
  rw [any_literalImplicada_lowPrefix_lift h P S hP C hC,
    filter_literalProibida_lowPrefix_lift h P S hP C hC]

theorem passoDePropagacaoEm_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (G : CNF m) (hG : lowCNF G) :
    passoDePropagacaoEm (P ++ liftSpectrum h S) G =
      passoDePropagacaoEm P G := by
  induction G with
  | nil => rfl
  | cons C G ih =>
      have hC : lowClause C := hG C List.mem_cons_self
      have htail : lowCNF G := by
        intro D hD
        exact hG D (List.mem_cons_of_mem C hD)
      simp only [passoDePropagacaoEm]
      rw [passoDePropagacao_lowPrefix_lift h P S hP C hC]
      cases hp : passoDePropagacao P C with
      | none => simpa [hp] using ih htail
      | some l => simp [hp]

theorem passoDePropagacaoEm_lowPrefix_lift_none (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (G : CNF m) (hG : lowCNF G)
    (hnone : passoDePropagacaoEm P G = none) :
    passoDePropagacaoEm (P ++ liftSpectrum h S) G = none := by
  rw [passoDePropagacaoEm_lowPrefix_lift h P S hP G hG]
  exact hnone

theorem findPivot_lift_low_none (h : n + 4 ≤ m)
    (S : Espectro2 n) (j : Fin m) (hj : j.val < 4) :
    (liftSpectrum h S).find?
        (fun p => decide (bitPivo p.1 = some j)) = none := by
  rw [List.find?_eq_none]
  intro p hp
  unfold liftSpectrum at hp
  obtain ⟨e, he, rfl⟩ := List.mem_map.mp hp
  have hne : bitPivo (liftMask h e.1) ≠ some j := by
    intro heq
    rw [bitPivo_liftMask] at heq
    cases hq : bitPivo e.1 with
    | none => simp [hq] at heq
    | some q =>
        simp only [hq, Option.map_some] at heq
        have hv := congrArg Fin.val (Option.some.inj heq)
        simp only [shiftFin4_val] at hv
        omega
  simp [hne]

theorem pontoConstruido_lift_low (h : n + 4 ≤ m)
    (S : Espectro2 n) (P : Espectro2 m)
    (j : Fin m) (hj : j.val < 4) :
    pontoConstruido (liftSpectrum h S ++ P) j = pontoConstruido P j := by
  unfold pontoConstruido
  rw [List.find?_append, findPivot_lift_low_none h S j hj]
  rfl

theorem ressurreicaoConstrutiva_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (j : Fin m) (hj : j.val < 4) :
    ressurreicaoConstrutiva (P ++ liftSpectrum h S) j =
      ressurreicaoConstrutiva P j := by
  unfold ressurreicaoConstrutiva
  rw [oEscalonado_lowPrefix_lift h P S hP]
  exact pontoConstruido_lift_low h (oEscalonado S) (oEscalonado P) j hj

end TGLExt.BootstrapLowLiteralShift

#print axioms TGLExt.BootstrapLowLiteralShift.reduzirNova_low_against_lift
#print axioms TGLExt.BootstrapLowLiteralShift.reducaoLiteral_lowPrefix_lift
#print axioms TGLExt.BootstrapLowLiteralShift.literalImplicada_lowPrefix_lift
#print axioms TGLExt.BootstrapLowLiteralShift.literalProibida_lowPrefix_lift
#print axioms TGLExt.BootstrapLowLiteralShift.retornoUtil_lowPrefix_lift
#print axioms TGLExt.BootstrapLowLiteralShift.passoDePropagacaoEm_lowPrefix_lift
#print axioms TGLExt.BootstrapLowLiteralShift.passoDePropagacaoEm_lowPrefix_lift_none
#print axioms TGLExt.BootstrapLowLiteralShift.ressurreicaoConstrutiva_lowPrefix_lift
