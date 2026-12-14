import UnaryColumns

set_option autoImplicit false
namespace GoalPNP.UnaryColumnPass

open TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open UnaryColumns

@[ext] structure State (m : ℕ) where
  cursor : Fin (m+1)
  marked : Fin m → Bool → Bool
  pending : Option Bool
  live : Bool
  deriving DecidableEq, Fintype

def State.hits {m : ℕ} (s : State m) (b : Bool) : Finset (Fin m) :=
  Finset.univ.filter fun i => s.marked i b

def start (m : ℕ) : State m := ⟨0,fun _ _ => false,none,false⟩

private def effective {m : ℕ} (s : State m) (i : Fin m) (b : Bool) : Bool :=
  s.marked i b || ((i.val == s.cursor.val) && (s.pending == some b))

private def bump {m : ℕ} (i : Fin (m+1)) : Fin (m+1) := ⟨min m (i.val+1),by omega⟩

private def signState {m : ℕ} (s : State m) (b : Bool) : State m :=
  ⟨s.cursor,effective s,some b,true⟩

private def signSymbol (b : Bool) : Simbolo := if b then .litT else .litF

/-- A sign is pending until its first tick. An index-zero occurrence disappears from
the next word and marks its clause; a positive index keeps its sign and loses one tick. -/
def step {m : ℕ} (s : State m) : Simbolo → State m × Option Simbolo
  | .litF => (signState s false,none)
  | .litT => (signState s true,none)
  | .tick => match s.pending with
      | none => (s,some .tick)
      | some sign => ({s with pending := none},some (signSymbol sign))
  | .fimC => (⟨bump s.cursor,effective s,none,s.live⟩,some .fimC)
  | a => (s,some a)

def run {m : ℕ} (s : State m) : List Simbolo → State m × List Simbolo
  | [] => (s, [])
  | a :: w =>
    let t := step s a
    let tail := run t.1 w
    (tail.1,t.2.toList ++ tail.2)

private theorem run_append {m : ℕ} (s : State m) (u v : List Simbolo) :
    run s (u++v) = ((run (run s u).1 v).1,(run s u).2 ++ (run (run s u).1 v).2) := by
  induction u generalizing s with
  | nil => simp [run]
  | cons a u ih => simp only [List.cons_append,run,ih,List.append_assoc]

private theorem ticks {m : ℕ} (s : State m) (h : s.pending = none) (n : ℕ) :
    run s (List.replicate n Simbolo.tick) = (s,List.replicate n .tick) := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ,run,step,h,ih]

private theorem literal {m : ℕ} (s : State m) (i : ℕ) (b : Bool) :
    let t := run s (codificaLiteral (i,b))
    t.1.cursor = s.cursor ∧ t.1.live = true ∧
    (∀ j sign, effective t.1 j sign =
      (effective s j sign || ((j.val == s.cursor.val) && ((i,b) == (0,sign))))) ∧
    t.2 = ((peelLit (i,b)).toList.flatMap codificaLiteral) := by
  cases i with
  | zero =>
    cases b <;> simp [codificaLiteral,run,step,signState,effective,peelLit]
  | succ i =>
    have fixed := ticks (⟨s.cursor,effective s,none,true⟩ : State m) rfl i
    have diff (a t : Bool) : (((i+1,a) : ℕ × Bool) == (0,t)) = false :=
      beq_eq_false_iff_ne.mpr (fun e => by simpa using congrArg Prod.fst e)
    cases b <;>
      simp [codificaLiteral,List.replicate_succ,run,step,signState,signSymbol,
        fixed,effective,peelLit,diff]

private theorem literals {m : ℕ} (s : State m) (c : Clause) :
    let t := run s (c.flatMap codificaLiteral)
    t.1.cursor = s.cursor ∧ t.1.live = (s.live || !c.isEmpty) ∧
    (∀ j sign, effective t.1 j sign =
      (effective s j sign || ((j.val == s.cursor.val) && c.contains (0,sign)))) ∧
    t.2 = (peelClause c).flatMap codificaLiteral := by
  induction c generalizing s with
  | nil => simp [peelClause,run]
  | cons l c ih =>
    rcases l with ⟨i,b⟩
    dsimp only
    rw [List.flatMap_cons,run_append]
    obtain ⟨cursor,live,seen,word⟩ := literal s i b
    obtain ⟨cursor',live',seen',word'⟩ := ih (run s (codificaLiteral (i,b))).1
    refine ⟨cursor'.trans cursor,by simp [live',live],?_,?_⟩
    · intro j sign
      rw [seen',seen,cursor]
      simp only [List.contains_cons,Bool.and_or_distrib_left,Bool.or_assoc]
      rw [BEq.comm (a := (0,sign)) (b := (i,b))]
    · rw [word,word']
      cases i <;> simp [peelClause,peelLit]

private def afterClause {m : ℕ} (s : State m) (c : Clause) : State m :=
  ⟨bump s.cursor, fun j b => effective s j b || ((j.val == s.cursor.val) && c.contains (0,b)),
   none, s.live || !c.isEmpty⟩

private theorem clause {m : ℕ} (s : State m) (c : Clause) :
    run s (codificaClausula c) = (afterClause s c,codificaClausula (peelClause c)) := by
  obtain ⟨cursor,live,seen,word⟩ := literals s c
  have fn : effective (run s (c.flatMap codificaLiteral)).1 =
      fun j b => effective s j b || ((j.val == s.cursor.val) && c.contains (0,b)) :=
    funext fun j => funext (seen j)
  simp [codificaClausula,run_append,run,step,afterClause,cursor,live,fn,word]

private def summary (m : ℕ) (p : FormulaCrua) : State m :=
  ⟨⟨min m p.length,by omega⟩,fun j b => (p[j.val]?.getD []).contains (0,b),none,!p.flatten.isEmpty⟩

private theorem summary_snoc (m : ℕ) (p : FormulaCrua) (c : Clause) (h : p.length < m) :
    afterClause (summary m p) c = summary m (p++[c]) := by
  apply State.ext
  · apply Fin.ext
    simp [afterClause,summary,bump,Nat.min_eq_right (Nat.le_of_lt h)]
  · funext j b
    simp only [afterClause,summary,effective,Nat.min_eq_right (Nat.le_of_lt h)]
    by_cases lt : j.val < p.length
    · simp [List.getElem?_append_left lt, Nat.ne_of_lt lt]
    · have ge : p.length ≤ j.val := Nat.le_of_not_lt lt
      rw [List.getElem?_append_right ge, List.getElem?_eq_none ge]
      by_cases eq : j.val = p.length
      · simp [eq]
      · have positive : 0 < j.val - p.length := by omega
        simp [eq,List.getElem?_eq_none (l := [c]) (i := j.val-p.length) (by simp; omega)]
  · rfl
  · cases hp : p.flatten <;> cases c <;> simp [afterClause,summary,hp]

private theorem rows (m : ℕ) (p : FormulaCrua) (room : p.length ≤ m) :
    run (start m) (p.flatMap codificaClausula) = (summary m p,(peel p).flatMap codificaClausula) := by
  induction p using List.reverseRecOn with
  | nil => simp [start,summary,peel,run]
  | append_singleton p c ih =>
    have h : p.length < m := by simp at room; omega
    simp [List.flatMap_append,run_append,ih (Nat.le_of_lt h),clause,summary_snoc m p c h,peel]

theorem run_spec (m : ℕ) (p : FormulaCrua) (room : p.length ≤ m) :
    let t := run (start m) (codificaSoFormula p)
    t.2 = codificaSoFormula (peel p) ∧
    (∀ b, t.1.hits b = UnaryColumns.hits m p b) ∧
    t.1.live = !p.flatten.isEmpty ∧ t.1.cursor.val = p.length := by
  have enc (q : FormulaCrua) : codificaSoFormula q = q.flatMap codificaClausula ++ [.fimF,.sep] := by
    simp [codificaSoFormula,codificaEntrada,codificaFormula,codificaBits,List.append_assoc]
  simp [enc,run_append,rows m p room,run,step,State.hits,UnaryColumns.hits,summary,Nat.min_eq_right room]

end GoalPNP.UnaryColumnPass

#print axioms GoalPNP.UnaryColumnPass.run_spec
