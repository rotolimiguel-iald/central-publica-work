import PruningReader
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

namespace GuardedUnit

open ClauseContinuation TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

abbrev guardLit : Nat × Bool := (0, true)

def shift (l : Nat × Bool) : Nat × Bool := (l.1 + 1, l.2)
def guardClause (c : Clause) : Clause := c.map shift ++ [guardLit]
def guarded (p : FormulaCrua) : FormulaCrua := p.map guardClause

theorem holds_guard (a : Assignment) (c : Clause) :
    holds a (guardClause c) ↔ holds (fun i => a (i+1)) c ∨ a 0 = true := by
  constructor
  · rintro ⟨l, hl, h⟩
    rcases List.mem_append.mp hl with hmem | hmem
    · obtain ⟨k, hk, rfl⟩ := List.mem_map.mp hmem
      exact Or.inl ⟨k, hk, h⟩
    · obtain rfl := List.mem_singleton.mp hmem
      exact Or.inr h
  · rintro (⟨k, hk, h⟩ | h)
    · exact ⟨shift k, List.mem_append.mpr (.inl (List.mem_map.mpr ⟨k, hk, rfl⟩)), h⟩
    · exact ⟨guardLit, List.mem_append.mpr (.inr List.mem_cons_self), h⟩

theorem models_guarded (a : Assignment) (p : FormulaCrua) :
    models a (guarded p) ↔ a 0 = true ∨ models (fun i => a (i+1)) p := by
  constructor
  · intro h
    by_cases hz : a 0 = true
    · exact Or.inl hz
    · exact Or.inr (fun c hc => ((holds_guard a c).mp
        (h (guardClause c) (List.mem_map.mpr ⟨c,hc,rfl⟩))).resolve_right hz)
  · intro h d hd
    obtain ⟨c,hc,rfl⟩ := List.mem_map.mp hd
    exact (holds_guard a c).mpr (h.elim Or.inr (fun hp => Or.inl (hp c hc)))

/-- Every transformed prefix even has the same explicit all-true witness. -/
theorem guarded_sat (p : FormulaCrua) : SATcru (guarded p) := by
  change ∃ a, models a (guarded p)
  exact ⟨fun _ => true, (models_guarded (fun _ => true) p).mpr (Or.inl rfl)⟩

theorem guarded_veto (p : FormulaCrua) :
    SATcru (guarded p ++ veto [guardLit]) ↔ SATcru p := by
  rw [sat_append_veto]
  constructor
  · rintro ⟨a, hp, hv⟩
    have hz : a 0 ≠ true := fun h => hv ⟨guardLit, List.mem_cons_self, h⟩
    change ∃ x, models x p
    exact ⟨fun i => a (i+1), ((models_guarded a p).mp hp).resolve_left hz⟩
  · rintro ⟨a, ha⟩
    let b : Assignment := fun i => match i with | 0 => false | j+1 => a j
    refine ⟨b, (models_guarded b p).mpr (Or.inr ha), ?_⟩
    rintro ⟨l, hl, he⟩
    obtain rfl := List.mem_singleton.mp hl
    exact Bool.false_ne_true he

/-- Exact redundancy of a fixed, nonempty unit on a satisfiable prefix. -/
theorem fixed_unit_decides (p : FormulaCrua) :
    redundant (guarded p) [guardLit] = false ↔ SATcru p := by
  have h := (redundant_correct (guarded p) [guardLit]).trans (not_congr (guarded_veto p))
  cases hb : redundant (guarded p) [guardLit] <;> simp_all

/-- First and optional second output letter of the literal-length-two morphism. -/
def firstLetter : Simbolo → Simbolo
  | .fimC => .litT
  | s => s

def extraLetter : Simbolo → Option Simbolo
  | .litT | .litF => some .tick
  | .fimC => some .fimC
  | _ => none

def replacement (s : Simbolo) : List Simbolo := firstLetter s :: (extraLetter s).toList
def guardWord (s : List Simbolo) : List Simbolo := s.flatMap replacement

private theorem ticks (k : Nat) :
    guardWord (List.replicate k .tick) = List.replicate k .tick := by
  induction k with
  | zero => rfl
  | succ k ih => simpa [guardWord, replacement, firstLetter, extraLetter, List.replicate_succ]
      using congrArg (Simbolo.tick :: ·) ih

private theorem literal (l : Nat × Bool) :
    guardWord (codificaLiteral l) = codificaLiteral (shift l) := by
  rcases l with ⟨i,b⟩
  cases b <;> simp [codificaLiteral, shift, guardWord, replacement, firstLetter, extraLetter,
    List.replicate_succ, show (List.replicate i Simbolo.tick).flatMap replacement =
      List.replicate i .tick from ticks i]

private theorem clause (c : Clause) :
    guardWord (codificaClausula c) = codificaClausula (guardClause c) := by
  have litMap : (c.flatMap codificaLiteral).flatMap replacement =
      (c.map shift).flatMap codificaLiteral := by
    induction c with
    | nil => rfl
    | cons l cs ih => simp [List.flatMap_append, show (codificaLiteral l).flatMap replacement =
        codificaLiteral (shift l) from literal l, ih]
  simp [guardWord, codificaClausula, guardClause, List.flatMap_append, litMap,
    replacement, firstLetter, extraLetter, codificaLiteral]

theorem guard_encoded (p : FormulaCrua) :
    guardWord (codificaSoFormula p) = codificaSoFormula (guarded p) := by
  have cm : (p.flatMap codificaClausula).flatMap replacement =
      (p.map guardClause).flatMap codificaClausula := by
    induction p with
    | nil => rfl
    | cons c cs ih => simp [List.flatMap_append, show (codificaClausula c).flatMap replacement =
        codificaClausula (guardClause c) from clause c, ih]
  simp [guardWord, guarded, codificaSoFormula, codificaEntrada, codificaBits,
    codificaFormula, List.flatMap_append, cm, replacement, firstLetter, extraLetter]

theorem word_length (s : List Simbolo) : (guardWord s).length ≤ 2 * s.length := by
  induction s with
  | nil => simp [guardWord]
  | cons l ls ih =>
    change ((replacement l ++ guardWord ls).length) ≤ _
    have hl : (replacement l).length ≤ 2 := by cases l <;> decide
    simp only [List.length_append, List.length_cons]
    omega

end GuardedUnit

#print axioms GuardedUnit.guarded_sat
#print axioms GuardedUnit.fixed_unit_decides
#print axioms GuardedUnit.guard_encoded
#print axioms GuardedUnit.word_length
