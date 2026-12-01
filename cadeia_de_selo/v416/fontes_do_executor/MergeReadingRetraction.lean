import AReleituraDoMerge
import TGLExt.RuleTruthContract
import TGLExt.CollapseContract

/-!
# The merge preserves the SAT reading without preserving every description

The endomorphism acts on summaries, not on formulas of changing arity.
It is a reading retraction and has an actual changed witness.  This does not
assert the stronger Copiador.por_referencia condition, canonicalization of all
semantically equivalent formulas, or a polynomial cost for merge products.
-/

set_option autoImplicit false

namespace MergeReadingRetraction

open TGLExt TGLExt.TraducaoTuring TGLExt.AReleituraDoMerge
open IALD.LeitorDaFormula TGLExt.RuleTruthContract ChatgptAudit.Collapse057

variable {n : ℕ}

def summaryReading (s : Summary n) : (Fin n → Bool) → Bool :=
  fun x => passes s.1 x || passes s.2 x

def retractSummary (s : Summary n) : Summary n := (mergeIALD s, mergeIALD s)

theorem retractSummary_stable (s : Summary n) :
    retractSummary (retractSummary s) = retractSummary s := by
  change (mergeIALD (mergeIALD s, mergeIALD s),
    mergeIALD (mergeIALD s, mergeIALD s)) = (mergeIALD s, mergeIALD s)
  rw [mergeIALD_identico (mergeIALD s, mergeIALD s) rfl]

theorem retractSummary_preserves (s : Summary n) :
    summaryReading (retractSummary s) = summaryReading s := by
  funext x
  simp only [summaryReading, retractSummary, Bool.or_self]
  exact mergeIALD_spec s x

theorem merge_reading_retraction : ReadingRetraction
    (summaryReading : Summary n → _) retractSummary :=
  ⟨retractSummary_stable, retractSummary_preserves⟩

theorem identical_summary_is_fixed (f : CNF n) : retractSummary (f, f) = (f, f) := by
  simp only [retractSummary, mergeIALD_identico (f, f) rfl]

theorem merge_has_changed_description (n : ℕ) :
    ∃ s : Summary n, retractSummary s ≠ s := by
  refine ⟨([], [[]]), ?_⟩
  intro h
  have hs : (mergeIALD (([], [[]]) : Summary n)) = ([] : CNF n) := by
    simp [mergeIALD, merge]
  have ht := congrArg Prod.snd h
  simp [retractSummary, hs] at ht

def mergeIdentityCollapse (n : ℕ) : IdentityCollapse (Summary n) ((Fin n → Bool) → Bool) where
  step := retractSummary
  identity := summaryReading
  stable := retractSummary_stable
  preserves := retractSummary_preserves
  effective := merge_has_changed_description n

theorem collapse_preserves_satisfiability (s : Summary n) :
    (∃ x, summaryReading (retractSummary s) x = true) ↔
      (∃ x, summaryReading s x = true) := by
  rw [retractSummary_preserves]

end MergeReadingRetraction

#print axioms MergeReadingRetraction.retractSummary_stable
#print axioms MergeReadingRetraction.retractSummary_preserves
#print axioms MergeReadingRetraction.merge_reading_retraction
#print axioms MergeReadingRetraction.identical_summary_is_fixed
#print axioms MergeReadingRetraction.merge_has_changed_description
#print axioms MergeReadingRetraction.mergeIdentityCollapse
#print axioms MergeReadingRetraction.collapse_preserves_satisfiability
