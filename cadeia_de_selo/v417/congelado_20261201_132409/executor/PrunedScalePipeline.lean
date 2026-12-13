import BoundedPivotPass
import ResidualScaleDecision
import TGLExt.ATetelestaiNaTM2
import FinitePeakDigit

set_option autoImplicit false

namespace GoalPNP.PrunedScalePipeline

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OResumoEPsiBit Codex.PairElimination GoalPNP.BoundedPivotPass
open GoalPNP.ResidualScaleDecision

variable {n : ℕ}

/-- Variables are counted as deferred only when the size forecast rejects that pivot. -/
def fits (B : ℕ) (v : Fin n) (p : CNF n) : Prop :=
  cells (fixed v p) + joinCells (arm v false p) (arm v true p) ≤ B

instance (B : ℕ) (v : Fin n) (p : CNF n) : Decidable (fits B v p) :=
  inferInstanceAs (Decidable (_ ≤ _))

def deferred (B : ℕ) : List (Fin n) → CNF n → List (Fin n)
  | [], _ => []
  | v::vs, p =>
    if fits B v p then deferred B vs (propose B v p) else v :: deferred B vs p

private theorem accepted (B : ℕ) (v : Fin n) (p : CNF n) (h : fits B v p) :
    propose B v p = eliminate v p := if_pos h

private theorem refused (B : ℕ) (v : Fin n) (p : CNF n) (h : ¬ fits B v p) :
    propose B v p = p := if_neg h

private theorem previous {v : Fin n} {p : CNF n} {i : Fin n} (h : i ∈ varsDas (eliminate v p)) :
    i ∈ varsDas p ∧ i ≠ v := by
  obtain ⟨c,hc,l,hl,rfl⟩ := occurs h
  refine ⟨?_, pivot_removed v p hc hl⟩
  have fromArm {b : Bool} {a : Clausula n} (ha : a ∈ arm v b p) (hm : l ∈ a) :
      l.var ∈ varsDas p := by
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp ha
    exact mem_varsDas_of_mem (List.mem_filter.mp hd).1
      (var_mem_varsClausula (List.mem_filter.mp hm).1)
  rcases List.mem_append.mp hc with fixedMember | joined
  · exact mem_varsDas_of_mem (List.mem_filter.mp fixedMember).1 (var_mem_varsClausula hl)
  · obtain ⟨a,ha,hm⟩ := List.mem_flatMap.mp joined
    obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hm
    exact (List.mem_append.mp hl).elim (fromArm ha) (fromArm hb)

theorem residual_support (B : ℕ) (vs : List (Fin n)) (p : CNF n) {i : Fin n}
    (h : i ∈ varsDas (sweep B vs p).1) :
    i ∈ varsDas p ∧ (i ∈ vs → i ∈ deferred B vs p) := by
  induction vs generalizing p with
  | nil => exact ⟨h, fun impossible => impossible⟩
  | cons v vs ih =>
    change i ∈ varsDas (sweep B vs (propose B v p)).1 at h
    obtain ⟨current,later⟩ := ih _ h
    by_cases fit : fits B v p
    · have step := accepted B v p fit
      rw [step] at current
      obtain ⟨old,other⟩ := previous current
      refine ⟨old, ?_⟩
      intro hi
      have hs := later ((List.mem_cons.mp hi).resolve_left other)
      simpa only [deferred, if_pos fit] using hs
    · have step := refused B v p fit
      rw [step] at current later
      refine ⟨current, ?_⟩
      intro hi
      simp only [deferred, if_neg fit, List.mem_cons]
      exact (List.mem_cons.mp hi).imp_right later

/-- Preprocess from the formula and then split only variables that still occur.
The pair returned by the fallback records its bit and actual terminal reads. -/
def readCNF (p : CNF n) : Bool × ℕ :=
  decideResidual (sweep (cells p) (List.finRange n) p).1

def read (f : FormulaCrua) : Bool × ℕ := readCNF (paraCNF f)

theorem readCNF_spec (p : CNF n) : (readCNF p).1 = true ↔ SAT p :=
  (decide_spec _).1.trans (sweep_spec _ (List.finRange n) p (Nat.le_refl _)).1

theorem read_all (f : FormulaCrua) :
    let p := paraCNF f
    let vs := List.finRange (nomesDaFita f)
    let residual := (sweep (cells p) vs p).1
    (read f).1 = decideSAT f ∧
      (read f).2 ≤ 2 ^ (deferred (cells p) vs p).length ∧
      (varsDas residual = ∅ → (read f).2 = 1) := by
  dsimp only
  let p := paraCNF f
  let vs := List.finRange (nomesDaFita f)
  let res := (sweep (cells p) vs p).1
  have subset : varsDas res ⊆ (deferred (cells p) vs p).toFinset := by
    intro i hi
    exact List.mem_toFinset.mpr ((residual_support _ vs p hi).2 (List.mem_finRange _))
  have size := (Finset.card_le_card subset).trans (List.toFinset_card_le _)
  have same := (raw_sweep f).1
  have core := decide_spec res
  refine ⟨Bool.eq_iff_iff.mpr (core.1.trans (same.trans ?_)), ?_, ?_⟩
  · simp [decideSAT, TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru]
  · exact core.2.trans (Nat.pow_le_pow_right (by decide) size)
  · intro empty
    have hz : (varsDas res).card = 0 := by rw [show varsDas res = ∅ from empty]; rfl
    exact congrArg Prod.snd (zero_names_one_read res hz)

/-- Only the clauses are supplied. The finite computation works even when all pivots
are deferred. Its proved leaf bound depends exponentially on the deferred count. -/
def digit (f : FormulaCrua) : Fin 5 :=
  FinitePeakDigit.digitFrom (fun p => (readCNF p).1) (paraCNF f)

theorem digit_from_clauses (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    |((digit f).val : ℝ)/4 - AttractorPeakTape.rawPeak c f| < 1/6 ∧
      AttractorPeakTape.digitBit (digit f) = decideSAT f := by
  have acc : |((digit f).val : ℝ)/4 - AttractorPeakTape.rawPeak c f| < 1/6 :=
    FinitePeakDigit.accuracy _ readCNF_spec (paraCNF f) _ _ _ (AttractorPeakTape.halfTime_charge c)
  exact ⟨acc, AttractorPeakTape.read_digit c f _ acc⟩

end GoalPNP.PrunedScalePipeline

#print axioms GoalPNP.PrunedScalePipeline.residual_support
#print axioms GoalPNP.PrunedScalePipeline.read_all
#print axioms GoalPNP.PrunedScalePipeline.digit_from_clauses
