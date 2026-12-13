import Scale415Reader
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.EliminacaoDePares

set_option autoImplicit false

namespace GoalPNP.BoundedPivotPass

open TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica IALD.LeitorDaFormula Codex.PairElimination

variable {n : ℕ}

def letters (c : Clausula n) : ℕ :=
  (c.map fun l => l.var.val + 1).sum

def payload (p : CNF n) : ℕ := (p.map letters).sum

def cells (p : CNF n) : ℕ := payload p + p.length

@[simp] private theorem letters_append (a b : Clausula n) :
    letters (a ++ b) = letters a + letters b := by simp [letters]

@[simp] private theorem payload_cons (a : Clausula n) (p : CNF n) :
    payload (a::p) = letters a + payload p := by simp [payload]

@[simp] private theorem payload_append (a b : CNF n) :
    payload (a ++ b) = payload a + payload b := by simp [payload]

private theorem row_cost (a : Clausula n) (r : CNF n) :
    payload (r.map (a ++ ·)) = letters a * r.length + payload r := by
  induction r with
  | nil => simp [payload]
  | cons b t ih => simp [ih, Nat.mul_succ]; omega

private theorem joined_cost (l r : CNF n) :
    payload (join l r) = payload l * r.length + l.length * payload r ∧
    (join l r).length = l.length * r.length := by
  induction l with
  | nil => simp [join,payload]
  | cons a t ih =>
    rw [show join (a::t) r = r.map (a ++ ·) ++ join t r from rfl]
    simp [ih.1, ih.2, row_cost, Nat.add_mul, Nat.succ_mul]
    omega

/-- Two counts and the two literal lengths predict the output before building any pair. -/
def joinCells (l r : CNF n) : ℕ :=
  payload l * r.length + l.length * payload r + l.length * r.length

def propose (budget : ℕ) (v : Fin n) (p : CNF n) : CNF n :=
  let unchanged := fixed v p
  let left := arm v false p
  let right := arm v true p
  if cells unchanged + joinCells left right ≤ budget then
    unchanged ++ join left right
  else p

theorem exact_forecast (v : Fin n) (p : CNF n) :
    cells (eliminate v p) =
      cells (fixed v p) + joinCells (arm v false p) (arm v true p) := by
  obtain ⟨hp,hl⟩ := joined_cost (arm v false p) (arm v true p)
  simp [cells, Codex.PairElimination.eliminate, hp, hl, joinCells]
  omega

private theorem propose_eq (budget : ℕ) (v : Fin n) (p : CNF n) :
    propose budget v p = if cells (eliminate v p) ≤ budget then eliminate v p else p := by
  rw [exact_forecast]
  rfl

private theorem eliminate_sat (v : Fin n) (p : CNF n) :
    SAT (eliminate v p) ↔ SAT p := by
  rw [sat_iff, sat_iff]
  constructor
  · rintro ⟨x,h⟩
    rw [eliminate_exact, Bool.or_eq_true] at h
    rcases h with lo | hi
    · exact ⟨_,lo⟩
    · exact ⟨_,hi⟩
  · rintro ⟨x,h⟩
    refine ⟨x, ?_⟩
    have same : assign x v (x v) = x := funext fun i => by
      by_cases e : i = v <;> simp [assign,e]
    have good : passes p (assign x v (x v)) = true := by rw [same]; exact h
    rw [eliminate_exact, Bool.or_eq_true]
    cases b : x v
    · exact Or.inl (by simpa only [b] using good)
    · exact Or.inr (by simpa only [b] using good)

theorem propose_spec (budget : ℕ) (v : Fin n) (p : CNF n) (h : cells p ≤ budget) :
    (SAT (propose budget v p) ↔ SAT p) ∧ cells (propose budget v p) ≤ budget := by
  rw [propose_eq]
  split
  · exact ⟨eliminate_sat v p, by assumption⟩
  · exact ⟨Iff.rfl,h⟩

/-- The second component counts all resulting clause records in their original unary coding.
Rejected proposals are charged the full retained formula as well. -/
def sweep (budget : ℕ) : List (Fin n) → CNF n → CNF n × ℕ
  | [], p => (p,0)
  | v::vs, p =>
    let next := propose budget v p
    let tail := sweep budget vs next
    (tail.1, cells next + tail.2)

theorem sweep_spec (budget : ℕ) (vs : List (Fin n)) (p : CNF n) (h : cells p ≤ budget) :
    let result := sweep budget vs p
    (SAT result.1 ↔ SAT p) ∧ cells result.1 ≤ budget ∧ result.2 ≤ vs.length * budget := by
  induction vs generalizing p with
  | nil => exact ⟨Iff.rfl,h,by simp [sweep]⟩
  | cons v vs ih =>
    obtain ⟨same,bound⟩ := propose_spec budget v p h
    obtain ⟨sat, last, spent⟩ := ih _ bound
    exact ⟨sat.trans same,last,by
      simp only [sweep, List.length_cons, Nat.succ_mul]
      exact (Nat.add_le_add bound spent).trans_eq (Nat.add_comm _ _)⟩

def raw (p : CNF n) : FormulaCrua := p.map fun c => c.map (fun l => (l.var.val,l.pos))

private theorem raw_round (f : FormulaCrua) : raw (paraCNF f) = f := by
  apply List.ext_getElem
  · simp [raw,paraCNF]
  · intro i hi he
    simp only [raw, paraCNF,List.getElem_map]
    apply List.ext_getElem
    · simp
    · intro j hj hk
      simp only [List.getElem_map]
      have ic := List.getElem_mem he
      have jl := List.getElem_mem hk
      exact Prod.ext (comoNome_val (nomesDaFita_pos f) (indice_na_fita f ic jl)) rfl

private theorem raw_length (p : CNF n) :
    (codificaSoFormula (raw p)).length = cells p + 2 := by
  have literalLength (l : Literal n) : (codificaLiteral (l.var.val,l.pos)).length = l.var.val+1 := by
    simp [codificaLiteral]
  have clauseLength (c : Clausula n) :
      ((c.map (fun l => (l.var.val, l.pos))).flatMap codificaLiteral).length = letters c := by
    induction c with
    | nil => rfl
    | cons a t ih =>
      simp only [List.map_cons, List.flatMap_cons, List.length_append, literalLength, ih]
      rfl
  have formulaLength (a : CNF n) :
      ((raw a).flatMap codificaClausula).length = cells a := by
    induction a with
    | nil => rfl
    | cons c t ih =>
      change ((codificaClausula _ ++ (raw t).flatMap codificaClausula).length) = _
      simp only [List.length_append, ih, codificaClausula, clauseLength,
        List.length_cons, List.length_nil]
      change letters c + 1 + (payload t + t.length) =
        (letters c + payload t) + (t.length + 1)
      omega
  simp [codificaSoFormula, codificaEntrada, codificaBits, codificaFormula, formulaLength]

/-- For all inputs, on the pinned encoding: the pass preserves the SAT signal and every
output fits in the input tape length. The summed intermediate clause cells are quadratic. -/
theorem raw_sweep (f : FormulaCrua) :
    let p := paraCNF f
    let N := (codificaSoFormula f).length
    let result := sweep (cells p) (List.finRange (nomesDaFita f)) p
    (SAT result.1 ↔ SATcru f) ∧ (codificaSoFormula (raw result.1)).length ≤ N ∧
      result.2 ≤ N ^ 2 := by
  dsimp only
  obtain ⟨same,last,spent⟩ := sweep_spec (cells (paraCNF f)) (List.finRange (nomesDaFita f))
    (paraCNF f) (Nat.le_refl _)
  have total := raw_length (paraCNF f)
  rw [raw_round] at total
  have count : nomesDaFita f ≤ (codificaSoFormula f).length := by
    simp [nomesDaFita,codificaSoFormula,codificaEntrada,codificaBits]
  refine ⟨same.trans (sat_cru_sse_sat f).symm, ?_, ?_⟩
  · rw [raw_length, total]; omega
  · rw [List.length_finRange] at spent
    rw [pow_two]
    exact spent.trans (Nat.mul_le_mul count (by omega))

/-- A successful proposal removes every occurrence of its pivot, even with duplicate
or complementary literals in a clause. No assignment is inspected. -/
theorem pivot_removed (v : Fin n) (p : CNF n)
    {c : Clausula n} (hc : c ∈ eliminate v p) {l : Literal n} (hl : l ∈ c) : l.var ≠ v := by
  have noArm {b : Bool} {a : Clausula n} (ha : a ∈ arm v b p) (h : l ∈ a) : l.var ≠ v := by
    obtain ⟨d,_,rfl⟩ := List.mem_map.mp ha
    simpa [cut] using (List.mem_filter.mp h).2
  rcases List.mem_append.mp hc with untouched | paired
  · have miss := (List.mem_filter.mp untouched).2
    intro eqv
    have occurs : used v c = true := List.any_eq_true.mpr ⟨l,hl, by simp [eqv]⟩
    simp [occurs] at miss
  · obtain ⟨a,ha,joined⟩ := List.mem_flatMap.mp paired
    obtain ⟨b,hb,rfl⟩ := List.mem_map.mp joined
    exact (List.mem_append.mp hl).elim (noArm ha) (noArm hb)

open IALD.ParPonderado TGLExt.LeiDoDiminuto GoalPNP.GuardedScale415

/-- The pass preserves existence of a context crossing the actual v415 scale threshold. -/
theorem sweep_scale (vs : List (Fin n)) (p : CNF n) :
    let residual := (sweep (cells p) vs p).1
    (∃ x, (3:ℝ)/2 < (pack (pairAt (guarded residual) meioTom x)).1 ^ 2) ↔
      ∃ x, (3:ℝ)/2 < (pack (pairAt (guarded p) meioTom x)).1 ^ 2 := by
  exact (sat_iff_scale _).symm.trans ((sweep_spec _ vs p (Nat.le_refl _)).1.trans (sat_iff_scale p))

end GoalPNP.BoundedPivotPass

#print axioms GoalPNP.BoundedPivotPass.exact_forecast
#print axioms GoalPNP.BoundedPivotPass.propose_spec
#print axioms GoalPNP.BoundedPivotPass.sweep_spec
#print axioms GoalPNP.BoundedPivotPass.raw_sweep
#print axioms GoalPNP.BoundedPivotPass.pivot_removed
#print axioms GoalPNP.BoundedPivotPass.sweep_scale
