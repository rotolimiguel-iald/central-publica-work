import ProjectedDigitBounds

set_option autoImplicit false
namespace GoalPNP.ProjectedDigitScan

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open ProjectedDigitBounds (lowerLit upperLit tally sample certify)

/-- The first coordinate selects the concrete witness, or the optimistic reading. -/
abbrev Mode := Bool × Bool

private def reads (m : Mode) (lit : ℕ × Bool) : Bool :=
  if m.1 then upperLit m.2 lit else lowerLit m.2 lit

inductive Pending where
  | idle
  | zero (sign : Bool)
  | positive (sign : Bool)
  deriving DecidableEq, Fintype

private def Pending.read : Pending → Mode → Bool
  | .idle, _ => false
  | .zero sign, m => m.2 == sign
  | .positive sign, m => if m.1 then sign else true

private def Pending.tick : Pending → Pending
  | .idle => .idle
  | .zero sign | .positive sign => .positive sign

/-- Four saturated clause counters and four current-clause flags. The pending literal
keeps its sign and whether its unary index has had a tick. -/
structure Scan where
  count : Mode → Fin 5
  seen : Mode → Bool
  pending : Pending
  deriving DecidableEq, Fintype

private def current (s : Scan) (m : Mode) := s.seen m || s.pending.read m

private def reset (counter : Mode → Fin 5) : Scan := ⟨counter, fun _ => false, .idle⟩
def start : Scan := reset (fun _ => 0)

private def satAdd (a : Fin 5) (n : ℕ) : Fin 5 :=
  ⟨min 4 (a.val + n), by omega⟩

private def mark (s : Scan) (sign : Bool) : Scan := ⟨s.count, current s, .zero sign⟩

def advance (s : Scan) : Simbolo → Scan
  | .litT => mark s true
  | .litF => mark s false
  | .tick => {s with pending := s.pending.tick}
  | .fimC => reset (fun m => if current s m then s.count m else satAdd (s.count m) 1)
  | _ => s

def verdict (s : Scan) : Option (Fin 5) :=
  certify (min (s.count (false, false)).val (s.count (false, true)).val)
          (min (s.count (true, false)).val (s.count (true, true)).val)

private theorem fixed_ticks (counts : Mode → Fin 5) (seen : Mode → Bool) (sign : Bool) (n : ℕ) :
    (List.replicate n Simbolo.tick).foldl advance ⟨counts, seen, .positive sign⟩ =
      ⟨counts, seen, .positive sign⟩ := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih

private theorem literal (i : ℕ) (b : Bool) (s : Scan) :
    let t := (codificaLiteral (i,b)).foldl advance s
    t.count = s.count ∧ ∀ m, current t m = (current s m || reads m (i,b)) := by
  obtain _ | i := i <;> cases b
  all_goals
    constructor
    · simp [codificaLiteral, List.replicate_succ, advance, mark, Pending.tick, fixed_ticks]
    · rintro ⟨upper,v⟩
      cases upper <;> cases v <;>
        simp [codificaLiteral, List.replicate_succ, advance, mark, fixed_ticks,
          current, Pending.tick, Pending.read, reads, upperLit, lowerLit]

private theorem literals (c : List (ℕ × Bool)) (s : Scan) :
    let t := (c.flatMap codificaLiteral).foldl advance s
    t.count = s.count ∧ ∀ m, current t m = (current s m || c.any (reads m)) := by
  induction c generalizing s with
  | nil => simp
  | cons l ls ih =>
    rcases l with ⟨i,b⟩
    dsimp only
    rw [List.flatMap_cons, List.foldl_append]
    obtain ⟨hc,hseen⟩ := literal i b s
    obtain ⟨hc',hseen'⟩ := ih ((codificaLiteral (i,b)).foldl advance s)
    refine ⟨hc'.trans hc, fun m => ?_⟩
    rw [hseen', hseen, List.any_cons, Bool.or_assoc]

private theorem clause (c : List (ℕ × Bool)) (counter : Mode → Fin 5) :
    (codificaClausula c).foldl advance (reset counter) =
      reset (fun m => if c.any (reads m) then counter m else satAdd (counter m) 1) := by
  obtain ⟨cnt, seen⟩ := literals c (reset counter)
  simp only [codificaClausula, List.foldl_append, List.foldl_cons, List.foldl_nil, advance]
  apply congrArg reset
  funext m
  rw [seen m, cnt]
  rfl

private theorem clauses (p : FormulaCrua) (counter : Mode → Fin 5) :
    (p.flatMap codificaClausula).foldl advance (reset counter) =
      reset (fun m => satAdd (counter m) (p.countP (fun c => !(c.any (reads m))))) := by
  induction p generalizing counter with
  | nil =>
    apply congrArg reset
    funext m
    apply Fin.ext
    simp [satAdd, Nat.min_eq_right (show (counter m).val ≤ 4 by omega)]
  | cons c p ih =>
    rw [List.flatMap_cons, List.foldl_append, clause, ih]
    apply congrArg reset
    funext m
    apply Fin.ext
    cases h : c.any (reads m) <;> simp [h,satAdd]
    omega

theorem scan_spec (p : FormulaCrua) :
    verdict ((codificaSoFormula p).foldl advance start) = sample p := by
  have enc : codificaSoFormula p = p.flatMap codificaClausula ++ [.fimF,.sep] := by
    simp [codificaSoFormula,codificaEntrada,codificaFormula,codificaBits,List.append_assoc]
  simp only [enc,List.foldl_append,List.foldl_cons,List.foldl_nil,advance,start,clauses]
  simp [verdict,reset,satAdd,tally,sample]
  rfl

end GoalPNP.ProjectedDigitScan

#print axioms GoalPNP.ProjectedDigitScan.scan_spec
