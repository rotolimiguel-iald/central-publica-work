import RawSupportReader
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

namespace GoalPNP.RawSupportCost

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica
open Codex.BranchPresence Codex.LiteralSearchCost GoalPNP.MonotoneSupport

/-- Raw clauses in exactly the order read by the direct reader. -/
def rawFamily : Nat → FormulaCrua
  | 0 => [[(2,true)],[(2,false)]]
  | k+1 => [(0,true),(1,true)] :: rawFamily k

theorem tape_length (k : Nat) :
    (codificaSoFormula (rawFamily k)).length = 4 * k + 10 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have hh : (codificaClausula [(0,true),(1,true)]).length = 4 := by decide
    have hword : codificaSoFormula (rawFamily (k+1)) =
        codificaClausula [(0,true),(1,true)] ++ codificaSoFormula (rawFamily k) := by
      simp [rawFamily, codificaSoFormula, codificaEntrada, codificaFormula, List.append_assoc]
    rw [hword, List.length_append, hh, ih]
    omega

/-- A fixed map permits induction on k even though paraCNF computes a new
ambient arity from the length of each complete input tape. -/
private def atArity {n : Nat} (label : Nat → Fin n) (p : FormulaCrua) : CNF n :=
  p.map fun c => c.map fun q => (⟨label q.1, q.2⟩ : Literal n)

private theorem keep_positive {n : Nat} (j : Fin n) (ms : List (Literal n))
    (h : ∀ l ∈ ms, l.pos = true) :
    ∀ l ∈ (⟨j,true⟩ : Literal n) :: ms, l.pos = true := by
  intro l hl
  rcases List.mem_cons.mp hl with rfl | hl
  · rfl
  · exact h l hl

private theorem positive_consistent {n : Nat} (ms : List (Literal n))
    (h : ∀ l ∈ ms, l.pos = true) :
    consistent ms = true :=
  (consistent_correct ms).mpr ⟨fun _ => true, rfl, fun l hl => (h l hl).symm⟩

private theorem conflicting {n : Nat} (j : Fin n) (ms : List (Literal n)) :
    consistent (⟨j,false⟩ :: ⟨j,true⟩ :: ms) = false := by
  cases hc : consistent (⟨j,false⟩ :: ⟨j,true⟩ :: ms) with
  | false => rfl
  | true =>
    obtain ⟨x, _, hx⟩ := (consistent_correct _).mp hc
    have hn : x j = false := hx ⟨j,false⟩ (by simp)
    have hp : x j = true := hx ⟨j,true⟩ (by simp)
    simp [hn] at hp

private theorem checks_at_arity {n : Nat} (label : Nat → Fin n) (k : Nat)
    (ms : List (Literal n)) (h : ∀ l ∈ ms, l.pos = true) :
    readMarked (atArity label (rawFamily k)) ms = (false, 4 * 2^k - 1) := by
  induction k generalizing ms with
  | zero =>
    change readMarked [[⟨label 2,true⟩],[⟨label 2,false⟩]] ms = _
    simp [readMarked, firstSuccess, positive_consistent ms h,
      positive_consistent _ (keep_positive (label 2) ms h), conflicting]
  | succ k ih =>
    change readMarked ([⟨label 0,true⟩,⟨label 1,true⟩] :: atArity label (rawFamily k)) ms = _
    have h₀ := ih (⟨label 0,true⟩ :: ms) (keep_positive _ ms h)
    have h₁ := ih (⟨label 1,true⟩ :: ms) (keep_positive _ ms h)
    simp only [readMarked, positive_consistent ms h, firstSuccess, h₀, h₁,
      Bool.false_eq_true, ↓reduceIte, Nat.add_zero, Prod.mk.injEq, true_and, pow_succ]
    have hp : 0 < 2 ^ k := Nat.pow_pos (by decide)
    omega

/-- The actual input word and the monitored direct reader on that same input. -/
theorem direct_reader_and_actual_input (k : Nat) :
    readMarked (paraCNF (rawFamily k)) [] = (false, 4*2^k - 1) ∧
    (codificaSoFormula (rawFamily k)).length = 4*k + 10 :=
  ⟨checks_at_arity (comoNome _ (nomesDaFita_pos (rawFamily k))) k [] (by simp), tape_length k⟩

end GoalPNP.RawSupportCost

#print axioms GoalPNP.RawSupportCost.direct_reader_and_actual_input
