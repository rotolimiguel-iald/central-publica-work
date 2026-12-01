import TGLExt.LeitorDaFormula

set_option autoImplicit false

/-!
# AReleituraDoMerge — o reconhecimento de identidade dentro da eliminação

Módulo de trabalho da versão seguinte. Não altera a v415. A poda de identidade evita o produto quando as duas ramificações
são literalmente iguais; nenhuma cota polinomial universal é presumida por esta baseline.
-/

namespace TGLExt.AReleituraDoMerge

open TGLExt TGLExt.TraducaoTuring IALD.LeitorDaFormula

end TGLExt.AReleituraDoMerge

namespace TGLExt.AReleituraDoMerge

open TGLExt TGLExt.TraducaoTuring IALD.LeitorDaFormula

local instance {n : ℕ} : DecidableEq (Literal n) := fun a b => by
  cases a with | mk i s =>
    cases b with | mk j t =>
      exact decidable_of_iff (i = j ∧ s = t) (by simp)

def mergeIALD {n : ℕ} (s : Summary n) : CNF n :=
  if s.1 = s.2 then s.1 else merge s

def eliminateIALD {n : ℕ} (f : CNF (n+1)) : CNF n :=
  mergeIALD (summarize f)

def solveIALD : (n : ℕ) → CNF n → Bool
  | 0, f => passes f Fin.elim0
  | n+1, f => solveIALD n (eliminateIALD f)

theorem mergeIALD_spec {n : ℕ} (s : Summary n) (x : Fin n → Bool) :
    passes (mergeIALD s) x = Bool.or (passes s.1 x) (passes s.2 x) := by
  -- Recovery cycle 4: constructive equality instance pinned; mathematical body unchanged.
  by_cases h : s.1 = s.2
  · simp [mergeIALD, h]
  · simpa [mergeIALD, h] using merge_spec s x

theorem eliminateIALD_spec {n : ℕ} (f : CNF (n+1)) :
    SAT (eliminateIALD f) ↔ SAT f := by
  rw [sat_iff, sat_iff]
  constructor
  · rintro ⟨x,hx⟩
    rw [eliminateIALD, mergeIALD_spec, Bool.or_eq_true] at hx
    rcases hx with h | h
    · exact ⟨Fin.cases false x, (summarize_spec false f x).symm.trans h⟩
    · exact ⟨Fin.cases true x, (summarize_spec true f x).symm.trans h⟩
  · rintro ⟨y,hy⟩
    let x : Fin n → Bool := fun i => y i.succ
    have he : Fin.cases (y 0) x = y := by funext i; cases i using Fin.cases <;> rfl
    have hval : passes f (Fin.cases (y 0) x) = true := by simpa only [he] using hy
    have hb := (summarize_spec (y 0) f x).trans hval
    refine ⟨x, ?_⟩
    rw [eliminateIALD, mergeIALD_spec, Bool.or_eq_true]
    cases h : y 0 <;> simp [h, branch] at hb
    · exact Or.inl hb
    · exact Or.inr hb

theorem solveIALD_spec (n : ℕ) (f : CNF n) :
    solveIALD n f = true ↔ SAT f := by
  induction n with
  | zero =>
    rw [sat_iff]
    constructor
    · intro h; exact ⟨Fin.elim0,h⟩
    · rintro ⟨x,h⟩
      have he : x = Fin.elim0 := by funext i; exact Fin.elim0 i
      simpa [solveIALD, he] using h
  | succ n ih =>
    exact (ih (eliminateIALD f)).trans (eliminateIALD_spec f)

theorem solveIALD_eq_solve (n : ℕ) (f : CNF n) :
    solveIALD n f = solve n f := by
  apply Bool.eq_iff_iff.mpr
  rw [solveIALD_spec, solve_spec]

theorem mergeIALD_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → mergeIALD s = s.1 := by
  intro h
  simp [mergeIALD, h]

#print axioms TGLExt.AReleituraDoMerge.mergeIALD
#print axioms TGLExt.AReleituraDoMerge.eliminateIALD
#print axioms TGLExt.AReleituraDoMerge.solveIALD
#print axioms TGLExt.AReleituraDoMerge.mergeIALD_spec
#print axioms TGLExt.AReleituraDoMerge.eliminateIALD_spec
#print axioms TGLExt.AReleituraDoMerge.solveIALD_spec
#print axioms TGLExt.AReleituraDoMerge.solveIALD_eq_solve
#print axioms TGLExt.AReleituraDoMerge.mergeIALD_identico

end TGLExt.AReleituraDoMerge
