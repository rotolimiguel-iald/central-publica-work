import FamilyBootstrapProbe
import FamilyCNFShift
import AReleituraDoMerge

set_option autoImplicit false
set_option maxRecDepth 8192

/-!
Exact first elimination of the existing adversarial family, under the actual
identity-aware merge. These finite equalities compare two implementations;
they are not a TM2 running-time bound or an asymptotic claim about solveIALD.
No complete solve is evaluated here.
-/
namespace TGLExt.FamilyMergeIdentity

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.BootstrapFamilyProbe IALD.LeitorDaFormula TGLExt.AReleituraDoMerge

local instance {n : ℕ} : DecidableEq (Literal n) := fun a b => by
  cases a with | mk i s =>
    cases b with | mk j t =>
      exact decidable_of_iff (i = j ∧ s = t) (by simp)

def inputZero : CNF 17 := paraCNF (familyRaw 0)
def inputOne : CNF 65 := paraCNF (familyRaw 1)

def zeroBranch : CNF 16 := [[⟨0, false⟩], [⟨0, true⟩]]

theorem zero_summary : summarize inputZero = (zeroBranch, zeroBranch) := by decide

theorem zero_identity_selected : eliminateIALD inputZero = zeroBranch := by
  rw [eliminateIALD, zero_summary]
  exact mergeIALD_identico _ rfl

theorem zero_first_size : (eliminateIALD inputZero).length = 2 ∧
    (eliminate inputZero).length = 4 := by
  rw [zero_identity_selected]
  constructor
  · rfl
  · rw [eliminate, zero_summary, merge_size]
    rfl

/-- All clauses shared by the two branches, in the exact order of summarize. -/
def oneCommon : CNF 64 :=
  [[⟨3,false⟩,⟨4,false⟩], [⟨3,false⟩,⟨4,true⟩],
   [⟨3,true⟩,⟨4,false⟩], [⟨3,true⟩,⟨4,true⟩],
   [⟨0,false⟩,⟨2,true⟩]]

def oneFalseBranch : CNF 64 := oneCommon ++ [[⟨0,true⟩]]
def oneTrueBranch : CNF 64 := oneCommon ++ [[⟨1,true⟩]]

theorem one_summary :
    summarize inputOne = (oneFalseBranch, oneTrueBranch) := by decide

theorem one_branches_distinct : oneFalseBranch ≠ oneTrueBranch := by decide

theorem one_cartesian_selected :
    eliminateIALD inputOne = merge (oneFalseBranch, oneTrueBranch) := by
  rw [eliminateIALD, one_summary]
  simp only [mergeIALD, one_branches_distinct, if_false]

theorem one_first_size : (summarize inputOne).1.length = 6 ∧
    (summarize inputOne).2.length = 6 ∧ (eliminateIALD inputOne).length = 36 := by
  rw [one_summary, one_cartesian_selected, merge_size]
  decide

/-- Summarize can prepend a clause or skip it, never remove the old last clause. -/
theorem extend_preserves_last {n : ℕ} (b : Bool) (s : CNF n)
    (c : Clausula (n+1)) (last : Clausula n) (h : s.getLast? = some last) :
    (extendBranch b s c).getLast? = some last := by
  unfold extendBranch
  split
  · exact h
  · cases s with
    | nil => simp at h
    | cons a t => simpa only [List.getLast?_cons_cons] using h

theorem summary_preserves_last {n : ℕ} (f : CNF (n+1)) (s : Summary n)
    (left right : Clausula n) (hl : s.1.getLast? = some left)
    (hr : s.2.getLast? = some right) :
    (f.foldl update s).1.getLast? = some left ∧
      (f.foldl update s).2.getLast? = some right := by
  induction f generalizing s with
  | nil => exact ⟨hl, hr⟩
  | cons c f ih =>
    rw [List.foldl_cons]
    exact ih (update s c) (extend_preserves_last false s.1 c left hl)
      (extend_preserves_last true s.2 c right hr)

theorem distinct_last_prevents_identity {n : ℕ} (f : CNF (n+1)) (s : Summary n)
    (left right : Clausula n) (hl : s.1.getLast? = some left)
    (hr : s.2.getLast? = some right) (hne : left ≠ right) :
    (f.foldl update s).1 ≠ (f.foldl update s).2 := by
  obtain ⟨h0, h1⟩ := summary_preserves_last f s left right hl hr
  intro he
  exact hne (Option.some.inj (h0.symm.trans ((congrArg List.getLast? he).trans h1)))

/-- Every suffix after the first two gadget clauses keeps the distinct units.
This is structural and applies without evaluating the suffix or the solver. -/
theorem gadget_prefix_prevents_identity {n : ℕ} (f : CNF (n+3)) :
    let p : CNF (n+3) :=
      [ [⟨0,true⟩,⟨1,true⟩], [⟨0,false⟩,⟨2,true⟩] ] ++ f
    (summarize p).1 ≠ (summarize p).2 := by
  change (f.foldl update ([[⟨0,true⟩]], [[⟨1,true⟩]])).1 ≠
    (f.foldl update ([[⟨0,true⟩]], [[⟨1,true⟩]])).2
  apply distinct_last_prevents_identity f _ [⟨0,true⟩] [⟨1,true⟩] rfl rfl
  intro h
  have hv := congrArg (fun c : Clausula (n+2) => c.map (fun l => l.var.val)) h
  simp at hv

open TGLExt.BootstrapFamilyShift TGLExt.BootstrapFamilyCNFShift

private theorem rawLiteralAt_low (n i : ℕ) (hi : i < n+3) (b : Bool) :
    rawLiteralAt (n+3) (by omega) (i,b) = ⟨⟨i,hi⟩,b⟩ := by
  unfold rawLiteralAt
  congr 1
  exact Fin.ext (comoNome_val (by omega) hi)

/-- The exact existing raw family has the two distinguishing clauses first. -/
theorem raw_family_summary_distinct (k n : ℕ) :
    (summarize (rawCNFAt (n+3) (by omega) (familyRaw (k+1)))).1 ≠
      (summarize (rawCNFAt (n+3) (by omega) (familyRaw (k+1)))).2 := by
  rw [familyRaw_succ_shift]
  change (summarize
    ([rawClauseAt (n+3) (by omega) [(0,true),(1,true)],
      rawClauseAt (n+3) (by omega) [(0,false),(2,true)]] ++
      rawCNFAt (n+3) (by omega)
        ([[(1,false),(3,true)]] ++ shiftRaw4 (familyRaw k)))).1 ≠
    (summarize
    ([rawClauseAt (n+3) (by omega) [(0,true),(1,true)],
      rawClauseAt (n+3) (by omega) [(0,false),(2,true)]] ++
      rawCNFAt (n+3) (by omega)
        ([[(1,false),(3,true)]] ++ shiftRaw4 (familyRaw k)))).2
  simp only [rawClauseAt, List.map_cons, List.map_nil,
    rawLiteralAt_low n 0 (by omega), rawLiteralAt_low n 1 (by omega),
    rawLiteralAt_low n 2 (by omega)]
  exact gadget_prefix_prevents_identity _

private theorem transport_paraCNF (f : FormulaCrua) (N : ℕ) (hN : 0 < N)
    (h : nomesDaFita f = N) :
    (h ▸ paraCNF f) = rawCNFAt N hN f := by
  cases h
  rfl

/-- Same statement for paraCNF itself, with its dimension transported explicitly. -/
theorem family_summary_distinct_at (k n : ℕ)
    (h : nomesDaFita (familyRaw (k+1)) = n+3) :
    (summarize (h ▸ paraCNF (familyRaw (k+1)))).1 ≠
      (summarize (h ▸ paraCNF (familyRaw (k+1)))).2 := by
  have transported : (h ▸ paraCNF (familyRaw (k+1))) =
      rawCNFAt (n+3) (by omega) (familyRaw (k+1)) := by
    exact transport_paraCNF _ _ _ h
  rw [transported]
  exact raw_family_summary_distinct k n

theorem family_dimension_three (k : ℕ) :
    nomesDaFita (familyRaw (k+1)) = (nomesDaFita (familyRaw (k+1)) - 3) + 3 := by
  have h := family_dimension_shift_bound k
  omega

/-- Universal corollary on the original paraCNF family, with no hypothesis on k.
The transport only exposes a successor dimension required by summarize. -/
theorem family_first_guard_distinct (k : ℕ) :
    (summarize ((family_dimension_three k) ▸ paraCNF (familyRaw (k+1)))).1 ≠
      (summarize ((family_dimension_three k) ▸ paraCNF (familyRaw (k+1)))).2 :=
  family_summary_distinct_at k _ (family_dimension_three k)

end TGLExt.FamilyMergeIdentity

#print axioms TGLExt.FamilyMergeIdentity.zero_summary
#print axioms TGLExt.FamilyMergeIdentity.zero_identity_selected
#print axioms TGLExt.FamilyMergeIdentity.zero_first_size
#print axioms TGLExt.FamilyMergeIdentity.one_summary
#print axioms TGLExt.FamilyMergeIdentity.one_branches_distinct
#print axioms TGLExt.FamilyMergeIdentity.one_cartesian_selected
#print axioms TGLExt.FamilyMergeIdentity.one_first_size
#print axioms TGLExt.FamilyMergeIdentity.gadget_prefix_prevents_identity
#print axioms TGLExt.FamilyMergeIdentity.family_first_guard_distinct
