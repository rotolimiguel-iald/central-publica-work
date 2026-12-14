import ClauseCoverDP
import FactorPeakReader
import Mathlib.Data.Fintype.Fin

set_option autoImplicit false
namespace GoalPNP.ClauseCoverDigit

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin ClauseContinuation
open ClauseCoverDP
variable {m : ℕ}

private def ok (x : Assignment) (c : Clause) : Bool := c.any fun l => x l.1 == l.2
private def rawCost (p : FormulaCrua) (x : Assignment) := p.countP fun c => !(ok x c)
private def failed (m : ℕ) (p : FormulaCrua) (x : Assignment) : Mask m :=
  Finset.univ.filter (fun i => i.val < p.length ∧ ok x (row p i) = false)

private theorem failed_card (m : ℕ) (p : FormulaCrua) (x : Assignment) (cap : p.length ≤ m) :
    (failed m p x).card = rawCost p x := by
  induction m generalizing p with
  | zero =>
    have empty : p = [] := List.length_eq_zero_iff.mp (Nat.le_zero.mp cap)
    subst p; simp [failed,rawCost]
  | succ m ih =>
    cases p with
    | nil => simp [failed,rawCost]
    | cons c p =>
      have bound : p.length ≤ m := by simpa using cap
      have tail := ih p bound
      unfold failed at tail ⊢
      rw [Fin.card_filter_univ_succ]
      cases h : ok x c <;> simp [row,rawCost,h,Nat.add_comm] at tail ⊢ <;> omega

private theorem failed_mem (p : FormulaCrua) (x : Assignment) (i : Fin m) :
    i ∈ failed m p x ↔ i ∈ present m p ∧ ¬ holds x (row p i) := by
  simp only [failed,present,Finset.mem_filter,Finset.mem_univ,true_and]
  have holds_iff : ok x (row p i) = true ↔ holds x (row p i) := by
    simp [ok,holds,List.any_eq_true]
  rw [←holds_iff]
  cases ok x (row p i) <;> simp

private theorem outcome_initial (p : FormulaCrua) (z : Mask m) :
    Outcome p (initial m p) z ↔ ∃ x : Assignment, z = failed m p x := by
  constructor
  · rintro ⟨s,hs,x,tests⟩
    obtain rfl : s = present m p := Finset.mem_singleton.mp hs
    refine ⟨x,?_⟩
    ext i
    exact (tests i).trans (failed_mem p x i).symm
  · rintro ⟨x,rfl⟩
    exact ⟨present m p, Finset.mem_singleton_self _, x, failed_mem p x⟩

private def lifted (p : FormulaCrua) (y : Fin (nomesDaFita p) → Bool) (i : ℕ) :=
  y (comoNome _ (nomesDaFita_pos p) i)

private theorem typed_raw (p : FormulaCrua) (y : Fin (nomesDaFita p) → Bool) :
    custoCNF (paraCNF p) y = rawCost p (lifted p y) := by
  simp only [custoCNF,paraCNF,rawCost,ok,satisfeita,List.countP_map,List.any_map,
    Function.comp_def,Literal.vale]
  rfl

private theorem witness_raw (p : FormulaCrua) (x : Assignment) :
    custoCNF (paraCNF p) (fun i => x i.val) = rawCost p x := by
  rw [typed_raw]
  apply List.countP_congr
  intro c hc
  have same : ok (lifted p (fun i => x i.val)) c = ok x c := by
    apply Bool.eq_iff_iff.mpr
    simp only [ok,List.any_eq_true,beq_iff_eq]
    constructor <;> rintro ⟨l,hl,h⟩ <;> refine ⟨l,hl,?_⟩
    · simpa [lifted,comoNome_val (nomesDaFita_pos p) (indice_na_fita p hc hl)] using h
    · simpa [lifted,comoNome_val (nomesDaFita_pos p) (indice_na_fita p hc hl)] using h
  rw [same]

theorem initial_cost_iff (p : FormulaCrua) (cap : p.length ≤ m) (j : ℕ) :
    (∃ z : Mask m, Outcome p (initial m p) z ∧ z.card ≤ j) ↔
      ∃ x, custoCNF (paraCNF p) x ≤ j := by
  constructor
  · rintro ⟨z,hz,hj⟩
    obtain ⟨x,rfl⟩ := (outcome_initial p z).mp hz
    refine ⟨fun i => x i.val, ?_⟩
    simpa only [witness_raw,failed_card _ _ _ cap] using hj
  · rintro ⟨y,hy⟩
    refine ⟨failed m p (lifted p y),(outcome_initial ..).mpr ⟨lifted p y,rfl⟩,?_⟩
    simpa only [typed_raw,failed_card _ _ _ cap] using hy

def within (f : Frontier m) (j : ℕ) : Bool := decide ((f.filter (fun s => s.card ≤ j)).Nonempty)

private theorem within_iff (f : Frontier m) (j : ℕ) :
    within f j = true ↔ ∃ s ∈ f, s.card ≤ j := by
  simp only [within,decide_eq_true_eq,Finset.Nonempty,Finset.mem_filter]

def terminalDigit (f : Frontier m) : Fin 5 :=
  if within f 0 then 4 else if within f 1 then 2 else if within f 3 then 1 else 0

theorem digit_of_outcomes (p : FormulaCrua) (cap : p.length ≤ m) (f : Frontier m)
    (complete : ∀ z, z ∈ f ↔ Outcome p (initial m p) z) :
    terminalDigit f = FactorPeakReader.digit p := by
  let k := FactorPeakReader.costWith CompactCappedPivot.pivot (paraCNF p)
  obtain ⟨least, y, attained⟩ := FactorPeakReader.optimum _ CompactCappedPivot.law (paraCNF p)
  have threshold (j : ℕ) (small : j < 4) : within f j = true ↔ k ≤ j := by
    rw [within_iff]
    simp_rw [complete]
    rw [initial_cost_iff p cap j]
    constructor
    · rintro ⟨x,h⟩
      refine (least x).trans ((Nat.min_le_right _ _).trans h)
    · intro h
      refine ⟨y,?_⟩
      change min 4 (custoCNF (paraCNF p) y) = k at attained
      omega
  change _ = CappedPeakReturn.digit k
  simp only [terminalDigit,CappedPeakReturn.digit,threshold 0 (by decide),
    threshold 1 (by decide),threshold 3 (by decide)]

end GoalPNP.ClauseCoverDigit

#print axioms GoalPNP.ClauseCoverDigit.initial_cost_iff
#print axioms GoalPNP.ClauseCoverDigit.digit_of_outcomes
