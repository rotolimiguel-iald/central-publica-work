import TGLExt.ConsultaPonderada

set_option autoImplicit false

namespace GoalPNP.MaskSupportJones

open TGLExt.TraducaoTuring TGLExt.OResumoEPsiBit Codex.LabeledQueries Codex.WeightedQueries
open IALD.PsiBitNaFronteira (Letter bits encode)

variable {n : ℕ}

/-- All masks with the same letters on the active names share this query. -/
def project (S : Finset (Fin n)) (M : Mask n) : Mask n :=
  fun i => if i ∈ S then M i else .left

def width (a : Letter) : ℕ := (if (bits a).1 then 1 else 0) + (if (bits a).2 then 1 else 0)

/-- Each omitted coordinate contributes its own number of allowed values. -/
def outside (S : Finset (Fin n)) (M : Mask n) : ℕ := ∏ i, if i ∈ S then 1 else width (M i)

private theorem volume_width (M : Mask n) : volume M = ∏ i, width (M i) := by
  unfold volume
  apply Finset.prod_congr rfl
  intro i _
  rw [Fintype.sum_bool]
  exact Nat.add_comm _ _

theorem volume_factor (S : Finset (Fin n)) (M : Mask n) :
    volume M = outside S M * volume (project S M) := by
  rw [volume_width,volume_width]
  unfold outside
  rw [← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro i _
  by_cases h : i ∈ S
  · simp only [project,h,↓reduceIte,one_mul]
  · simp only [project,h,↓reduceIte,show width .left = 1 by rfl,mul_one]

private theorem ban_off (M : Mask n) (l : Literal n) (i : Fin n) (h : i ≠ l.var) :
    ban M l i = M i := by
  cases hi : M i <;> simp [ban,allowed,h,hi,encode,bits]

private theorem ban_project (S : Finset (Fin n)) (M : Mask n) (l : Literal n) (hl : l.var ∈ S) :
    ban (project S M) l = project S (ban M l) := by
  funext i
  by_cases hi : i ∈ S
  · simp [project,ban,allowed,hi]
  · have hn : i ≠ l.var := fun he => hi (he ▸ hl)
    rw [ban_off _ _ _ hn]
    simp [project,hi]

private theorem miss_off (M : Mask n) (c : Clausula n) (i : Fin n)
    (away : ∀ l ∈ c, i ≠ l.var) : miss M c i = M i := by
  induction c generalizing M with
  | nil => rfl
  | cons l c ih =>
    change miss (ban M l) c i = M i
    rw [ih (ban M l) (fun k hk => away k (List.mem_cons_of_mem _ hk))]
    exact ban_off M l i (away l List.mem_cons_self)

private theorem miss_project (S : Finset (Fin n)) (M : Mask n) (c : Clausula n)
    (hc : ∀ l ∈ c, l.var ∈ S) : miss (project S M) c = project S (miss M c) := by
  induction c generalizing M with
  | nil => rfl
  | cons l c ih =>
    change miss (ban (project S M) l) c = project S (miss (ban M l) c)
    rw [ban_project _ _ _ (hc l List.mem_cons_self)]
    exact ih (ban M l) (fun k hk => hc k (List.mem_cons_of_mem _ hk))

private theorem outside_miss (S : Finset (Fin n)) (M : Mask n) (c : Clausula n)
    (hc : ∀ l ∈ c, l.var ∈ S) : outside S (miss M c) = outside S M := by
  apply Finset.prod_congr rfl
  intro i _
  by_cases hi : i ∈ S
  · simp [hi]
  · have away : ∀ l ∈ c, i ≠ l.var := fun l h e => hi (e ▸ hc l h)
    simp [hi,miss_off M c i away]

/-- The Jones reading of the remaining formula factors through its active coordinates.
    An incompatible omitted coordinate correctly gives a zero factor. -/
theorem read_factor (S : Finset (Fin n)) (p : CNF n) (M : Mask n) (t : ℝ)
    (support : varsDas p ⊆ S) :
    readReal t p M = (outside S M : ℝ) * readReal t p (project S M) := by
  induction p generalizing M with
  | nil =>
    simp only [readReal]
    exact_mod_cast volume_factor S M
  | cons c p ih =>
    change varsClausula c ∪ varsDas p ⊆ S at support
    have hp : varsDas p ⊆ S := fun _ h => support (Finset.mem_union_right _ h)
    have hc : ∀ l ∈ c, l.var ∈ S := fun _ h => support (Finset.mem_union_left _ (var_mem_varsClausula h))
    rw [readReal,readReal,ih M hp,ih (miss M c) hp, outside_miss S M c hc,miss_project S M c hc]
    ring

theorem same_project (S : Finset (Fin n)) (M N : Mask n)
    (agree : ∀ i ∈ S, M i = N i) : project S M = project S N := by
  funext i
  by_cases h : i ∈ S <;> simp [project,h,agree]

/-- Collapse two branches before either suffix query is evaluated, paying their exact multiplicities. -/
theorem merged_step (S : Finset (Fin n)) (p : CNF n) (c : Clausula n) (M : Mask n) (t : ℝ)
    (support : varsDas p ⊆ S) (agree : ∀ i ∈ S, miss M c i = M i) :
    readReal t (c :: p) M =
      ((outside S M : ℝ) + (Real.exp (-t)-1) * outside S (miss M c)) * readReal t p (project S M) := by
  rw [readReal,read_factor S p M t support,read_factor S p (miss M c) t support,
    same_project S (miss M c) M agree]
  ring

theorem project_miss_disjoint (p : CNF n) (c : Clausula n) (M : Mask n)
    (h : Disjoint (varsDas p) (varsClausula c)) :
    project (varsDas p) (miss M c) = project (varsDas p) M := by
  apply same_project
  intro i hi
  apply miss_off
  intro l hl eq
  exact Finset.disjoint_left.mp h hi (eq ▸ var_mem_varsClausula hl)

theorem merge_disjoint (p : CNF n) (c : Clausula n) (M : Mask n) (t : ℝ)
    (disjoint : Disjoint (varsDas p) (varsClausula c)) :
    readReal t (c :: p) M =
      ((outside (varsDas p) M : ℝ) + (Real.exp (-t)-1) * outside (varsDas p) (miss M c)) *
        readReal t p (project (varsDas p) M) := by
  rw [readReal,read_factor (varsDas p) p M t Finset.Subset.rfl,
    read_factor (varsDas p) p (miss M c) t Finset.Subset.rfl,project_miss_disjoint p c M disjoint]
  ring

end GoalPNP.MaskSupportJones

#print axioms GoalPNP.MaskSupportJones.read_factor
#print axioms GoalPNP.MaskSupportJones.merged_step
#print axioms GoalPNP.MaskSupportJones.merge_disjoint
