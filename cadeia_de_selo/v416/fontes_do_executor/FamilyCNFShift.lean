import FamilyShiftEmbedding
import BootstrapVariableRenaming

set_option autoImplicit false

/-!
The exact CNF-level decomposition induced by `familyRaw_succ_shift`.
No solver-transition simulation or recurrence is asserted here.
-/

namespace TGLExt.BootstrapFamilyCNFShift

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.BootstrapFamilyProbe TGLExt.BootstrapFamilyShift
open TGLExt.BootstrapVariableRenaming

def rawLiteralAt (N : ℕ) (hN : 0 < N) (p : ℕ × Bool) : Literal N :=
  ⟨comoNome N hN p.1, p.2⟩

def rawClauseAt (N : ℕ) (hN : 0 < N) (C : List (ℕ × Bool)) : Clausula N :=
  C.map (rawLiteralAt N hN)

def rawCNFAt (N : ℕ) (hN : 0 < N) (φ : FormulaCrua) : CNF N :=
  φ.map (rawClauseAt N hN)

theorem paraCNF_eq_rawCNFAt (φ : FormulaCrua) :
    paraCNF φ = rawCNFAt (nomesDaFita φ) (nomesDaFita_pos φ) φ := rfl

theorem rawLiteralAt_shiftPair4 (φ : FormulaCrua) (C : List (ℕ × Bool))
    (hC : C ∈ φ) (p : ℕ × Bool) (hp : p ∈ C)
    (M : ℕ) (hM : 0 < M) (hshift : nomesDaFita φ + 4 ≤ M) :
    rawLiteralAt M hM (shiftPair4 p) =
      renameLiteral (shiftFin4 hshift)
        (rawLiteralAt (nomesDaFita φ) (nomesDaFita_pos φ) p) := by
  cases p with
  | mk i sign =>
      unfold rawLiteralAt shiftPair4 renameLiteral
      congr 1
      exact comoNome_shift4 (nomesDaFita_pos φ) hM hshift i (indice_na_fita φ hC hp)

theorem rawClauseAt_shiftClause4 (φ : FormulaCrua) (C : List (ℕ × Bool))
    (hC : C ∈ φ) (M : ℕ) (hM : 0 < M)
    (hshift : nomesDaFita φ + 4 ≤ M) :
    rawClauseAt M hM (shiftClause4 C) =
      renameClause (shiftFin4 hshift)
        (rawClauseAt (nomesDaFita φ) (nomesDaFita_pos φ) C) := by
  unfold rawClauseAt shiftClause4 renameClause
  simp only [List.map_map]
  apply List.map_congr_left
  intro p hp
  exact rawLiteralAt_shiftPair4 φ C hC p hp M hM hshift

theorem rawCNFAt_shiftRaw4 (φ : FormulaCrua) (M : ℕ) (hM : 0 < M)
    (hshift : nomesDaFita φ + 4 ≤ M) :
    rawCNFAt M hM (shiftRaw4 φ) =
      renameCNF (shiftFin4 hshift) (paraCNF φ) := by
  rw [paraCNF_eq_rawCNFAt]
  unfold rawCNFAt shiftRaw4 renameCNF
  simp only [List.map_map]
  apply List.map_congr_left
  intro C hC
  exact rawClauseAt_shiftClause4 φ C hC M hM hshift

def familyShift (k : ℕ) :
    Fin (nomesDaFita (familyRaw k)) → Fin (nomesDaFita (familyRaw (k + 1))) :=
  shiftFin4 (family_dimension_shift_bound k)

def familyPrefixCNF (k : ℕ) : CNF (nomesDaFita (familyRaw (k + 1))) :=
  rawCNFAt (nomesDaFita (familyRaw (k + 1)))
    (nomesDaFita_pos (familyRaw (k + 1))) (gadget 0)

theorem rawCNFAt_family_succ_decomp (k N : ℕ) (hN : 0 < N)
    (hshift : nomesDaFita (familyRaw k) + 4 ≤ N) :
    rawCNFAt N hN (familyRaw (k + 1)) =
      rawCNFAt N hN (gadget 0) ++
        renameCNF (shiftFin4 hshift) (paraCNF (familyRaw k)) := by
  rw [familyRaw_succ_shift]
  unfold rawCNFAt
  rw [List.map_append]
  congr 1
  exact rawCNFAt_shiftRaw4 (familyRaw k) N hN hshift

/-- Exact CNF decomposition, including the type-changing four-coordinate embedding. -/
theorem paraCNF_family_succ_decomp (k : ℕ) :
    paraCNF (familyRaw (k + 1)) =
      familyPrefixCNF k ++ renameCNF (familyShift k) (paraCNF (familyRaw k)) := by
  rw [paraCNF_eq_rawCNFAt]
  simpa [familyPrefixCNF, familyShift] using
    rawCNFAt_family_succ_decomp k
      (nomesDaFita (familyRaw (k + 1)))
      (nomesDaFita_pos (familyRaw (k + 1)))
      (family_dimension_shift_bound k)

#print axioms rawLiteralAt_shiftPair4
#print axioms rawCNFAt_shiftRaw4
#print axioms paraCNF_family_succ_decomp

end TGLExt.BootstrapFamilyCNFShift
