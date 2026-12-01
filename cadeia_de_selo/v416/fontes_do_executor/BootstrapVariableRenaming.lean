import TGLExt.AParedeDoPassoIngenuo

set_option autoImplicit false

/-!
Renaming preserves the literal and clause order used by the pinned solver.
These are semantic transport lemmas, not a runtime bound or a bootstrap simulation.
The evaluation lemmas need compatible assignments; injectivity is needed only for
the separate injectivity result. No total-cost hypothesis is introduced.
-/

namespace TGLExt.BootstrapVariableRenaming

open TGLExt.TraducaoTuring TGLExt.AparedeDoPassoIngenuo

variable {n m : ℕ}

def renameLiteral (e : Fin n → Fin m) (l : Literal n) : Literal m :=
  ⟨e l.var, l.pos⟩

def renameClause (e : Fin n → Fin m) (C : Clausula n) : Clausula m :=
  C.map (renameLiteral e)

def renameCNF (e : Fin n → Fin m) (φ : CNF n) : CNF m :=
  φ.map (renameClause e)

theorem literal_vale_rename (e : Fin n → Fin m) (l : Literal n)
    (x : Fin n → Bool) (y : Fin m → Bool) (h : ∀ i, y (e i) = x i) :
    (renameLiteral e l).vale y = l.vale x := by
  simp [renameLiteral, Literal.vale, h]

theorem satisfeita_rename (e : Fin n → Fin m) (C : Clausula n)
    (x : Fin n → Bool) (y : Fin m → Bool) (h : ∀ i, y (e i) = x i) :
    satisfeita (renameClause e C) y = satisfeita C x := by
  simp [renameClause, satisfeita, literal_vale_rename e _ x y h,
    List.any_map, Function.comp_def]

theorem custoCNF_rename (e : Fin n → Fin m) (φ : CNF n)
    (x : Fin n → Bool) (y : Fin m → Bool) (h : ∀ i, y (e i) = x i) :
    custoCNF (renameCNF e φ) y = custoCNF φ x := by
  simp [renameCNF, custoCNF, satisfeita_rename e _ x y h,
    List.countP_map, Function.comp_def]

theorem renameLiteral_injective (e : Fin n → Fin m) (he : Function.Injective e) :
    Function.Injective (renameLiteral e) := by
  intro a b hab
  have hv : e a.var = e b.var := congrArg Literal.var hab
  have hp : a.pos = b.pos := congrArg (fun l : Literal m => l.pos) hab
  cases a
  cases b
  simp only [Literal.mk.injEq]
  exact ⟨he hv, hp⟩

@[simp] theorem renameClause_length (e : Fin n → Fin m) (C : Clausula n) :
    (renameClause e C).length = C.length := by
  simp [renameClause]

@[simp] theorem renameCNF_length (e : Fin n → Fin m) (φ : CNF n) :
    (renameCNF e φ).length = φ.length := by
  simp [renameCNF]

theorem renameClause_getElem (e : Fin n → Fin m) (C : Clausula n)
    (i : ℕ) (hi : i < C.length) :
    (renameClause e C)[i]'(by simpa using hi) = renameLiteral e C[i] := by
  simp [renameClause]

theorem renameCNF_getElem (e : Fin n → Fin m) (φ : CNF n)
    (i : ℕ) (hi : i < φ.length) :
    (renameCNF e φ)[i]'(by simpa using hi) = renameClause e φ[i] := by
  simp [renameCNF]

theorem renameCNF_append (e : Fin n → Fin m) (φ ψ : CNF n) :
    renameCNF e (φ ++ ψ) = renameCNF e φ ++ renameCNF e ψ := by
  simp [renameCNF]

theorem primeiraSemPar_rename (e : Fin n → Fin m) (φ : CNF n)
    (x : Fin n → Bool) (y : Fin m → Bool) (h : ∀ i, y (e i) = x i) :
    primeiraSemPar (renameCNF e φ) y =
      (primeiraSemPar φ x).map (renameClause e) := by
  induction φ with
  | nil => simp [primeiraSemPar, renameCNF]
  | cons C φ ih =>
    simp only [primeiraSemPar, renameCNF, List.map_cons, List.find?_cons]
    rw [satisfeita_rename e C x y h]
    cases hc : satisfeita C x <;>
      simpa [hc, primeiraSemPar, renameCNF] using ih

end TGLExt.BootstrapVariableRenaming

#print axioms TGLExt.BootstrapVariableRenaming.literal_vale_rename
#print axioms TGLExt.BootstrapVariableRenaming.satisfeita_rename
#print axioms TGLExt.BootstrapVariableRenaming.custoCNF_rename
#print axioms TGLExt.BootstrapVariableRenaming.renameLiteral_injective
#print axioms TGLExt.BootstrapVariableRenaming.renameClause_getElem
#print axioms TGLExt.BootstrapVariableRenaming.renameCNF_getElem
#print axioms TGLExt.BootstrapVariableRenaming.primeiraSemPar_rename
