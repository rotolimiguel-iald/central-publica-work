import ProjectedReadGrowth
import FirstReadEcho

set_option autoImplicit false
namespace GoalPNP.VerdictClausePruning

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

private abbrev Clause := List (ℕ × Bool)

/-- The second component counts the actual clause-equality tests. -/
def scan (c : Clause) : FormulaCrua → Bool × ℕ
  | [] => (false, 0)
  | d :: ds =>
    if c = d then (true, 1)
    else
      let next := scan c ds
      (next.1, next.2 + 1)

private theorem scan_spec (c : Clause) (f : FormulaCrua) :
    ((scan c f).1 = true ↔ c ∈ f) ∧ (scan c f).2 ≤ f.length := by
  induction f with
  | nil => simp [scan]
  | cons d ds ih =>
    by_cases eq : c = d
    · simp [scan, eq]
    · simp [scan, eq, ih.1, ih.2]

/-- Keep the last occurrence of each raw clause before the Jones decision. -/
def prune : FormulaCrua → FormulaCrua × ℕ
  | [] => ([], 0)
  | c :: cs =>
    let tail := prune cs
    let seen := scan c tail.1
    (if seen.1 then tail.1 else c :: tail.1, tail.2 + seen.2)

theorem prune_spec (f : FormulaCrua) :
    (prune f).1 = f.dedup ∧ 2 * (prune f).2 + f.length ≤ f.length ^ 2 := by
  induction f with
  | nil => decide
  | cons c cs ih =>
    have lookup := scan_spec c (prune cs).1
    have tailBound : (prune cs).1.length ≤ cs.length := ih.1 ▸ (List.dedup_sublist cs).length_le
    have comparisons := lookup.2.trans tailBound
    constructor
    · by_cases present : c ∈ cs.dedup <;>
        simp only [prune, List.dedup_cons', ih.1, (scan_spec c cs.dedup).1,
          present, if_true, if_false]
    · change 2 * ((prune cs).2 + (scan c (prune cs).1).2) + (cs.length + 1) ≤ (cs.length + 1) ^ 2
      nlinarith [ih.2]

theorem preserves_verification (f : FormulaCrua) (bits : List Bool) :
    verificaNaFita (prune f).1 bits = verificaNaFita f bits := by
  apply Bool.eq_iff_iff.mpr
  simp [verificaNaFita, (prune_spec f).1, List.all_eq_true]

theorem preserves_verdict (f : FormulaCrua) : decideSAT (prune f).1 = decideSAT f := by
  have same : satisfazivel (prune f).1 ↔ satisfazivel f := by
    simp only [satisfazivel, preserves_verification]
  apply Bool.eq_iff_iff.mpr
  simpa only [decideSAT, decide_eq_true_eq] using same

/-- Recompute both the integral and its threshold on the reduced input. -/
def read (f : FormulaCrua) : Bool := ProjectedJonesRead.decideRaw (prune f).1

theorem output (f : FormulaCrua) : read f = decideSAT f :=
  (ProjectedJonesRead.output _).trans (preserves_verdict f)

/-- The original tape accounts for at least one symbol per clause. -/
theorem comparisons_on_tape (f : FormulaCrua) :
    2 * (prune f).2 + f.length ≤ (codificaSoFormula f).length ^ 2 := by
  have lengthBound : f.length ≤ (codificaSoFormula f).length := by
    have formulaSize := o_comprimento_da_fita_da_formula f
    simp [codificaSoFormula, codificaEntrada, codificaBits]
    omega
  exact (prune_spec f).2.trans (Nat.pow_le_pow_left lengthBound 2)

theorem remaining_leaves (k : ℕ) :
    (ProjectedJonesRead.run (paraCNF (prune (ProjectedReadGrowth.doubleUnits k)).1)
      Codex.LabeledQueries.free).2 = 1 := by
  rw [(prune_spec _).1]
  exact ProjectedReadGrowth.raw_dedup_leaf_count k

/-- A decision on the pruned formula predicts exactly the terminal reading
of the original tape on the existing total machine. -/
theorem agrees_with_echo (f : FormulaCrua) (b : Bool) :
    read f = b ↔ ∃ k, FirstReadEcho.echo RawTotalSAT.machine (codificaSoFormula f) k =
      some (codificaSaida b) := by
  rw [output]
  exact (FirstReadEcho.observed_iff f b).symm

end GoalPNP.VerdictClausePruning

#print axioms GoalPNP.VerdictClausePruning.prune_spec
#print axioms GoalPNP.VerdictClausePruning.preserves_verification
#print axioms GoalPNP.VerdictClausePruning.output
#print axioms GoalPNP.VerdictClausePruning.comparisons_on_tape
#print axioms GoalPNP.VerdictClausePruning.remaining_leaves
#print axioms GoalPNP.VerdictClausePruning.agrees_with_echo
