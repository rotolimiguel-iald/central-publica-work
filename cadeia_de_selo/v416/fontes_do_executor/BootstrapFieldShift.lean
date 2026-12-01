import BootstrapLiteralShift
import BootstrapVariableRenaming
import BootstrapFieldStationarity

set_option autoImplicit false

/-!
Transport of concrete field propagation through the four-coordinate embedding,
in the presence of a disjoint low-coordinate prefix spectrum.  The additional
prefix CNF is required explicitly to be propagation-inert at every reachable
embedded spectrum.  This is a conditional operational statement: it does not
derive that premise from satisfiability, consistency, or a complexity bound.
-/

namespace TGLExt.BootstrapFieldShift

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapVariableRenaming
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapLiteralShift TGLExt.BootstrapFieldStationarity

variable {n m : ℕ}

@[simp] theorem renameLiteral_shiftFin4 (h : n + 4 ≤ m) (l : Literal n) :
    renameLiteral (shiftFin4 h) l = shiftLiteral4 h l := rfl

theorem any_literalImplicada_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula n) :
    (renameClause (shiftFin4 h) C).any
        (fun l => literalImplicada (P ++ liftSpectrum h S) l) =
      C.any (fun l => literalImplicada S l) := by
  simp [renameClause, List.any_map, Function.comp_def,
    literalImplicada_lowPrefix_lift h P S hP]

theorem filter_literalProibida_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula n) :
    (renameClause (shiftFin4 h) C).filter
        (fun l => !literalProibida (P ++ liftSpectrum h S) l) =
      (C.filter (fun l => !literalProibida S l)).map (shiftLiteral4 h) := by
  induction C with
  | nil => rfl
  | cons l C ih =>
      simp only [renameClause, List.map_cons, List.filter_cons]
      rw [renameLiteral_shiftFin4 h l,
        literalProibida_lowPrefix_lift h P S hP l]
      split <;> simp_all [renameClause]

theorem passoDePropagacao_shift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (C : Clausula n) :
    passoDePropagacao (P ++ liftSpectrum h S)
        (renameClause (shiftFin4 h) C) =
      Option.map (shiftLiteral4 h) (passoDePropagacao S C) := by
  unfold passoDePropagacao
  rw [any_literalImplicada_rename h P S hP C,
    filter_literalProibida_rename h P S hP C]
  by_cases ha : C.any (fun l => literalImplicada S l)
  · simp [ha]
  · simp only [if_neg ha]
    cases hf : C.filter (fun l => !literalProibida S l) with
    | nil => rfl
    | cons l ls =>
        cases ls with
        | nil => rfl
        | cons l₂ ls => rfl

theorem passoDePropagacaoEm_rename (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (φ : CNF n) :
    passoDePropagacaoEm (P ++ liftSpectrum h S)
        (renameCNF (shiftFin4 h) φ) =
      Option.map (shiftLiteral4 h) (passoDePropagacaoEm S φ) := by
  induction φ with
  | nil => rfl
  | cons C φ ih =>
      simp only [renameCNF, List.map_cons, passoDePropagacaoEm]
      rw [passoDePropagacao_shift h P S hP C]
      cases hs : passoDePropagacao S C with
      | none => simpa only [renameCNF, Option.map_none] using ih
      | some l => rfl

theorem passoDePropagacaoEm_append_of_none {k : ℕ}
    (Q : Espectro2 k) (G Cs : CNF k)
    (hG : passoDePropagacaoEm Q G = none) :
    passoDePropagacaoEm Q (G ++ Cs) = passoDePropagacaoEm Q Cs := by
  induction G with
  | nil => rfl
  | cons C G ih =>
      simp only [List.cons_append, passoDePropagacaoEm] at hG ⊢
      cases hC : passoDePropagacao Q C with
      | none =>
          have hG' : passoDePropagacaoEm Q G = none := by
            simpa [hC] using hG
          simpa [hC] using ih hG'
      | some l => simp [hC] at hG

theorem passoDePropagacaoEm_prefix_rename (h : n + 4 ≤ m)
    (G : CNF m) (P : Espectro2 m) (S : Espectro2 n)
    (hP : lowSpectrum P)
    (hG : passoDePropagacaoEm (P ++ liftSpectrum h S) G = none)
    (φ : CNF n) :
    passoDePropagacaoEm (P ++ liftSpectrum h S)
        (G ++ renameCNF (shiftFin4 h) φ) =
      Option.map (shiftLiteral4 h) (passoDePropagacaoEm S φ) := by
  rw [passoDePropagacaoEm_append_of_none _ _ _ hG]
  exact passoDePropagacaoEm_rename h P S hP φ

@[simp] theorem liftSpectrum_append (h : n + 4 ≤ m)
    (S T : Espectro2 n) :
    liftSpectrum h (S ++ T) = liftSpectrum h S ++ liftSpectrum h T := by
  simp [liftSpectrum]

theorem append_literalEquation_shift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (l : Literal n) :
    (P ++ liftSpectrum h S) ++
        [(mascaraDeLiteral (shiftLiteral4 h l),
          valorDeLiteral (shiftLiteral4 h l))] =
      P ++ liftSpectrum h
        (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) := by
  rw [liftSpectrum_append]
  simp [liftSpectrum, liftEquation, mascaraDeLiteral_shiftLiteral4,
    valorDeLiteral_shiftLiteral4, List.append_assoc]

theorem fechoDoCampo_lowPrefix_lift (h : n + 4 ≤ m)
    (G : CNF m) (φ : CNF n) (P : Espectro2 m)
    (hP : lowSpectrum P)
    (hG : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (fuel : ℕ) (S : Espectro2 n) :
    fechoDoCampo (G ++ renameCNF (shiftFin4 h) φ) fuel
        (P ++ liftSpectrum h S) =
      P ++ liftSpectrum h (fechoDoCampo φ fuel S) := by
  induction fuel generalizing S with
  | zero => rfl
  | succ fuel ih =>
      rw [fechoDoCampo.eq_2, fechoDoCampo.eq_2,
        passoDePropagacaoEm_prefix_rename h G P S hP (hG S) φ]
      cases hs : passoDePropagacaoEm S φ with
      | none => rfl
      | some l =>
          simp only [Option.map_some]
          rw [append_literalEquation_shift h P S l]
          exact ih (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])

/-- A larger ambient dimension may use its own `m + 2` fuel while the embedded
field is normalized to the smaller stationary budget `n + 2`. -/
theorem fechoDoCampo_ambient_budget (h : n + 4 ≤ m)
    (G : CNF m) (φ : CNF n) (P : Espectro2 m)
    (hP : lowSpectrum P)
    (hG : ∀ T : Espectro2 n,
      passoDePropagacaoEm (P ++ liftSpectrum h T) G = none)
    (S : Espectro2 n) :
    fechoDoCampo (G ++ renameCNF (shiftFin4 h) φ) (m + 2)
        (P ++ liftSpectrum h S) =
      P ++ liftSpectrum h (fechoDoCampo φ (n + 2) S) := by
  have hm : fechoDoCampo φ (m + 2) S = fechoDoCampo φ n S := by
    have hs := fecho_after_n_stable φ S (m + 2 - n)
    rw [show n + (m + 2 - n) = m + 2 by omega] at hs
    exact hs
  have hn : fechoDoCampo φ (n + 2) S = fechoDoCampo φ n S :=
    fecho_after_n_stable φ S 2
  calc
    fechoDoCampo (G ++ renameCNF (shiftFin4 h) φ) (m + 2)
        (P ++ liftSpectrum h S) =
      P ++ liftSpectrum h (fechoDoCampo φ (m + 2) S) :=
        fechoDoCampo_lowPrefix_lift h G φ P hP hG (m + 2) S
    _ = P ++ liftSpectrum h (fechoDoCampo φ n S) := by rw [hm]
    _ = P ++ liftSpectrum h (fechoDoCampo φ (n + 2) S) := by rw [hn]

end TGLExt.BootstrapFieldShift

#print axioms TGLExt.BootstrapFieldShift.passoDePropagacao_shift
#print axioms TGLExt.BootstrapFieldShift.passoDePropagacaoEm_rename
#print axioms TGLExt.BootstrapFieldShift.fechoDoCampo_lowPrefix_lift
#print axioms TGLExt.BootstrapFieldShift.fechoDoCampo_ambient_budget
