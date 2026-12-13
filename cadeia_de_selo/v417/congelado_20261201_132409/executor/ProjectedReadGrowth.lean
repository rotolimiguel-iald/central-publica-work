import ProjectedJonesRead
import TGLExt.MascarasDistintas

set_option autoImplicit false

namespace GoalPNP.ProjectedReadGrowth

open TGLExt.TraducaoTuring TGLExt.OResumoEPsiBit Codex.LabeledQueries
open Codex.QueryWidth (unit)
open GoalPNP.MaskSupportJones (project)
open GoalPNP.ProjectedJonesRead (overlaps)

variable {n : ℕ}

private abbrev leaves (p : CNF n) (M : Mask n) := (ProjectedJonesRead.run p M).2

private theorem visits_positive (p : CNF n) (M : Mask n) : 0 < leaves p M := by
  induction p generalizing M with
  | nil => exact Nat.zero_lt_one
  | cons c p ih =>
    simp only [leaves, ProjectedJonesRead.run]
    split
    · decide
    · split
      · exact ih _
      · split
        · exact ih _
        · exact Nat.add_pos_left (ih _) _

private theorem unit_names (is : List (Fin n)) : varsDas (is.map unit) = is.toFinset := by
  induction is with
  | nil => rfl
  | cons i is ih =>
    change varsClausula (unit i) ∪ varsDas (is.map unit) = _
    simp [ih, varsClausula, unit]

private theorem terminal (is : List (Fin n)) (nd : is.Nodup) (M : Mask n) :
    leaves (is.map unit) M = 1 := by
  have quiet : overlaps (is.map unit) = 0 := by
    induction is with
    | nil => rfl
    | cons i is ih =>
      obtain ⟨fresh, rest⟩ := List.nodup_cons.mp nd
      have sep : Disjoint (varsDas (is.map unit)) (varsClausula (unit i)) := by
        simp [unit_names, varsClausula, unit, fresh]
      simp [overlaps, sep, ih rest]
  have lower := visits_positive (is.map unit) M
  have upper := ProjectedJonesRead.leaves_le (is.map unit) M
  rw [quiet, pow_zero] at upper
  exact Nat.le_antisymm upper lower

private def zeroAllowed (M : Mask n) := ∀ j, allowed M j false = true

private theorem volume_ne_zero (M : Mask n) (h : zeroAllowed M) : volume M ≠ 0 := by
  apply Nat.ne_of_gt
  unfold volume
  apply Finset.prod_pos
  intro i _
  rw [Fintype.sum_bool, h i]
  simp

private theorem it_projects (S : Finset (Fin n)) (M : Mask n) (i : Fin n) (hi : i ∈ S)
    (b : Bool) : allowed (project S M) i b = allowed M i b := by
  simp [project, allowed, hi]

private theorem zero_project (S : Finset (Fin n)) (M : Mask n) (hz : zeroAllowed M) :
    zeroAllowed (project S M) := by
  intro i
  by_cases hi : i ∈ S
  · exact (it_projects _ _ _ hi _).trans (hz i)
  · simp [project, allowed, hi, IALD.PsiBitNaFronteira.bits]

private theorem zero_ban (M : Mask n) (i : Fin n) (hz : zeroAllowed M) :
    zeroAllowed (miss M (unit i)) := by
  intro j
  change allowed (ban M ⟨i,true⟩) j false = true
  simp [allowed_ban, hz j]

private theorem first_pass (is : List (Fin n)) (tail : CNF n)
    (nd : is.Nodup) (retained : ∀ i ∈ is, unit i ∈ tail)
    (last : ∀ M, leaves tail M = 1) (M : Mask n) (hz : zeroAllowed M)
    (fresh : ∀ i ∈ is, allowed M i true = true) :
    leaves (is.map unit ++ tail) M = 2^is.length := by
  induction is generalizing M with
  | nil => simpa using last M
  | cons i is ih =>
    let p := is.map unit ++ tail
    let S := varsDas p
    let F := miss M (unit i)
    have hnd := List.nodup_cons.mp nd
    have keep (j : Fin n) (hj : j ∈ i :: is) : j ∈ S :=
      mem_varsDas_of_mem (List.mem_append_right _ (retained j hj))
        (var_mem_varsClausula (show (⟨j,true⟩ : Literal n) ∈ unit j from List.mem_cons_self))
    have htz : zeroAllowed F := zero_ban M i hz
    have changed : project S M ≠ project S F := by
      intro eq
      have he := congrArg (fun q : Mask n => allowed q i true) eq
      rw [it_projects _ _ _ (keep i List.mem_cons_self),
        it_projects _ _ _ (keep i List.mem_cons_self)] at he
      simp [F, Codex.QueryWidth.allow_true_after_miss, fresh i List.mem_cons_self] at he
    have remaining (j : Fin n) (hj : j ∈ is) := List.mem_cons_of_mem i hj
    have later := fun j hj => retained j (remaining j hj)
    have ha := ih hnd.2 later (project S M) (zero_project _ _ hz) (by
      intro j hj
      exact (it_projects _ _ _ (keep j (remaining j hj)) _).trans (fresh j (remaining j hj)))
    have hb := ih hnd.2 later (project S F) (zero_project _ _ htz) (by
      intro j hj
      rw [it_projects _ _ _ (keep j (remaining j hj))]
      change allowed (miss M (unit i)) j true = true
      rw [Codex.QueryWidth.allow_true_after_miss]
      have ne : j ≠ i := fun e => hnd.1 (e ▸ hj)
      simp [ne, fresh j (remaining j hj)])
    change (ProjectedJonesRead.run (unit i :: p) M).2 = _
    have positiveFail : volume (miss M (unit i)) ≠ 0 := volume_ne_zero F htz
    change project (varsDas p) M ≠ project (varsDas p) (miss M (unit i)) at changed
    simp only [ProjectedJonesRead.run, if_neg (volume_ne_zero M hz),
      if_neg positiveFail, if_neg changed, List.length_cons, pow_succ]
    change leaves p (project S M) + leaves p (project S F) = _
    rw [show leaves p (project S M) = _ from ha, show leaves p (project S F) = _ from hb]
    omega

/-- Two passes over the same list of distinct positive units. All branches in
the first pass remain distinct on the suffix. Each second pass terminates in one leaf. -/
theorem repeated_units (is : List (Fin n)) (nd : is.Nodup) :
    (ProjectedJonesRead.run (is.map unit ++ is.map unit) free).2 = 2^is.length :=
  first_pass is (is.map unit) nd (fun _ h => List.mem_map_of_mem h)
    (terminal is nd) free (fun _ => rfl) (fun _ _ => rfl)

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

private def block (k : ℕ) : FormulaCrua :=
  (List.range k).map (fun i => [(i,true)])

def doubleUnits (k : ℕ) : FormulaCrua := block k ++ block k

/-- The encoding in the frontier contract uses unary labels and two terminators. -/
theorem tape_length (k : ℕ) :
    (codificaSoFormula (doubleUnits k)).length = k^2 + 3*k + 2 := by
  have size (j : ℕ) : 2 * ((block j).flatMap codificaClausula).length = j^2 + 3*j := by
    induction j with
    | zero => rfl
    | succ j ih =>
      have step : block (j+1) = block j ++ [[(j,true)]] := by simp [block, List.range_succ]
      simp only [step, List.flatMap_append, List.length_append]
      have last : ([[(j,true)]].flatMap codificaClausula).length = j+2 := by
        simp [codificaClausula,codificaLiteral]
      rw [last]
      nlinarith
  simp only [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits,
    doubleUnits, List.flatMap_append, List.length_append, List.length_singleton,
    List.map_nil, List.length_nil]
  have h := size k
  omega

private theorem distinct_labels (f : FormulaCrua) (k : ℕ) (has : block k ⊆ f) :
    ((List.range k).map (comoNome _ (nomesDaFita_pos f))).Nodup := by
  have small (i : ℕ) (hi : i ∈ List.range k) : i < nomesDaFita f :=
    indice_na_fita f (has (List.mem_map.mpr ⟨i,hi,rfl⟩)) List.mem_cons_self
  apply List.Nodup.map_on _ List.nodup_range
  intro i hi j hj eq
  simpa [comoNome_val (nomesDaFita_pos f) (small i hi),
    comoNome_val (nomesDaFita_pos f) (small j hj)] using congrArg Fin.val eq

/-- This is the actual leaf counter after the ordinary raw-to-typed translation. -/
theorem raw_leaf_count (k : ℕ) :
    (ProjectedJonesRead.run (paraCNF (doubleUnits k)) free).2 = 2^k := by
  let f := doubleUnits k
  let label := comoNome _ (nomesDaFita_pos f)
  let is := (List.range k).map label
  have distinct : is.Nodup := distinct_labels f k (fun _ h => List.mem_append_left _ h)
  have typed : paraCNF f = is.map unit ++ is.map unit := by
    dsimp only [f, is, label, paraCNF, doubleUnits, block]
    simp only [List.map_append, List.map_map]
    rfl
  change (ProjectedJonesRead.run (paraCNF f) free).2 = _
  rw [typed, repeated_units _ distinct]
  simp [is]

/-- Removing repeated clauses on the raw input leaves one pass of disjoint units.
The counter records the terminal read of the projected evaluator after preprocessing. -/
theorem raw_dedup_leaf_count (k : ℕ) :
    (ProjectedJonesRead.run (paraCNF (doubleUnits k).dedup) free).2 = 1 := by
  have nd : (block k).Nodup := List.Nodup.map_on
    (fun i _ j _ eq => by simpa using eq) List.nodup_range
  have reduced : (doubleUnits k).dedup = block k :=
    (List.Subset.dedup_append_right (List.Subset.refl (block k))).trans
      (List.dedup_eq_self.mpr nd)
  rw [reduced]
  let is := (List.range k).map (comoNome _ (nomesDaFita_pos (block k)))
  have typed : paraCNF (block k) = is.map unit := by
    simp only [paraCNF, is, block, List.map_map]
    rfl
  rw [typed]
  exact terminal is (distinct_labels _ k (List.Subset.refl _)) free

end GoalPNP.ProjectedReadGrowth

#print axioms GoalPNP.ProjectedReadGrowth.repeated_units
#print axioms GoalPNP.ProjectedReadGrowth.tape_length
#print axioms GoalPNP.ProjectedReadGrowth.raw_leaf_count
#print axioms GoalPNP.ProjectedReadGrowth.raw_dedup_leaf_count
