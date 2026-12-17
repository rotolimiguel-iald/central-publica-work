import TGLExt.Cota418.RelogioPago


/-! Rational tests on the raw CNF tape. Finite sums specify the values.
    The contraction below allows evaluating them through intersections. -/
set_option autoImplicit false
set_option maxHeartbeats 1200000
namespace Residual418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica PaidCut418
noncomputable section

abbrev Formula := List (List (ℕ × Bool))
abbrev Word (f : Formula) := Fin (size f) → Bool
def ok (f : Formula) (x : Word f) : Bool := verificaNaFita f (List.ofFn x)

theorem tape_bridge (f : Formula) :
    decideSAT f = true ↔ ∃ x : Word f, ok f x = true := by
  classical
  rw [decideSAT, decide_eq_true_eq]
  constructor
  · rintro ⟨bs, hb⟩
    refine ⟨fun i => bs[i.val]?.getD false, ?_⟩
    unfold ok
    simp only [verificaNaFita, List.all_eq_true, List.any_eq_true, beq_iff_eq] at hb ⊢
    intro c hc
    obtain ⟨p, hp, he⟩ := hb c hc
    refine ⟨p, hp, ?_⟩
    rw [List.getElem?_ofFn, dif_pos (enough_bits f c hc p hp)]
    simp [he]
  · rintro ⟨x,hx⟩
    exact ⟨List.ofFn x,hx⟩

variable {X J : Type} [Fintype X] [Fintype J]

def count (good : X → Bool) : ℚ :=
  ↑(Finset.univ.filter (fun x => good x = true)).card

def upper (r : X → ℚ) : ℚ := ∑ x, (r x)^2
def lower (energy : X → ℕ) (r : X → ℚ) : ℚ :=
  ∑ x, (1 - (energy x : ℚ)) * (r x)^2

theorem sandwich (good : X → Bool) (energy : X → ℕ) (r : X → ℚ)
    (zero : ∀ x, energy x = 0 ↔ good x = true)
    (unit : ∀ x, good x = true → r x = 1) :
    lower energy r ≤ count good ∧ count good ≤ upper r := by
  have h : count good = ∑ x, if good x = true then (1:ℚ) else 0 := by
    simp [count]
  rw [h]
  constructor
  · apply Finset.sum_le_sum
    intro x _
    by_cases hx : good x = true
    · simp [hx, unit x hx, (zero x).mpr hx]
    · rw [if_neg hx]
      have h1 : 1 ≤ energy x := Nat.one_le_iff_ne_zero.mpr (mt (zero x).mp hx)
      have h2 : (1:ℚ) ≤ energy x := by exact_mod_cast h1
      exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h2) (sq_nonneg _)
  · apply Finset.sum_le_sum
    intro x _
    by_cases hx : good x = true
    · simp [hx, unit x hx]
    · rw [if_neg hx]
      exact sq_nonneg _

theorem exists_iff (good : X → Bool) :
    (∃ x, good x = true) ↔ 1 ≤ count good := by
  unfold count
  norm_cast
  rw [Nat.one_le_iff_ne_zero, Ne, Finset.card_eq_zero, ← Ne, ← Finset.nonempty_iff_ne_empty]
  simp [Finset.Nonempty]

theorem raw_verdict (f : Formula) (e : Word f → ℕ) (r : Word f → ℚ)
    (zero : ∀ x, e x = 0 ↔ ok f x = true)
    (unit : ∀ x, ok f x = true → r x = 1) :
    (upper r < 1 → decideSAT f = false) ∧
    (0 < lower e r → decideSAT f = true) := by
  have h := sandwich (ok f) e r zero unit
  constructor
  · intro hu
    apply Bool.eq_false_iff.mpr
    intro hs
    exact (not_le.mpr hu) (((exists_iff _).mp ((tape_bridge _).mp hs)).trans h.2)
  · intro hl
    apply (tape_bridge _).mpr
    apply (exists_iff _).mpr
    have hc : 0 < count (ok f) := hl.trans_le h.1
    unfold count at hc ⊢
    norm_cast at hc ⊢

def mix (a : J → ℚ) (v : J → X → ℚ) (x : X) : ℚ :=
  ∑ i, a i * v i x

def block (w : X → ℚ) (v : J → X → ℚ) (i j : J) : ℚ :=
  ∑ x, w x * (v i x * v j x)

def quadratic (a : J → ℚ) (g : J → J → ℚ) : ℚ :=
  ∑ i, ∑ j, a i * a j * g i j

theorem contract (w : X → ℚ) (a : J → ℚ) (v : J → X → ℚ) :
    (∑ x, w x * (mix a v x)^2) = quadratic a (block w v) := by
  simp only [mix, quadratic, block, pow_two, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro x _
  ring

theorem matrix_verdict (f : Formula) (e : Word f → ℕ) (a : J → ℚ) (v : J → Word f → ℚ)
    (zero : ∀ x, e x = 0 ↔ ok f x = true)
    (unit : ∀ x, ok f x = true → mix a v x = 1) :
    (quadratic a (block (fun _ => 1) v) < 1 → decideSAT f = false) ∧
    (0 < quadratic a (block (fun x => 1 - (e x : ℚ)) v) → decideSAT f = true) := by
  rw [← contract, ← contract]
  simpa only [one_mul, upper, lower] using raw_verdict f e (mix a v) zero unit

omit [Fintype J] in
theorem block_expand {I : Type} [Fintype I] (bad : I → X → ℚ)
    (v : J → X → ℚ) (i j : J) :
    block (fun x => 1 - ∑ k, bad k x) v i j =
    block (fun _ => 1) v i j - ∑ k, block (bad k) v i j := by
  simp only [block, sub_mul, Finset.sum_sub_distrib, Finset.sum_mul]
  rw [Finset.sum_comm (f := fun x k => bad k x * (v i x * v j x))]

theorem projection_min (a b : J → ℚ) (v : J → X → ℚ)
    (h : ∀ i, ∑ x, (1 - mix a v x) * v i x = 0) :
    upper (fun x => 1 - mix a v x) ≤ upper (fun x => 1 - mix b v x) := by
  have z (c : J → ℚ) : ∑ x, (1 - mix a v x) * mix c v x = 0 := by
    simp only [mix, Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_eq_zero
    intro i _
    calc
      _ = c i * (∑ x, (1 - mix a v x) * v i x) := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro x _
        unfold mix
        ring
      _ = 0 := by rw [h i, mul_zero]
  have hh : upper (fun x => 1 - mix b v x) = upper (fun x => 1 - mix a v x) +
      upper (fun x => mix a v x - mix b v x) +
      2 * (∑ x, (1 - mix a v x) * mix a v x) -
      2 * (∑ x, (1 - mix a v x) * mix b v x) := by
    unfold upper
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro x _
    ring
  rw [hh,z a,z b]
  have hn : 0 ≤ upper (fun x => mix a v x - mix b v x) :=
    Finset.sum_nonneg (fun _ _ => sq_nonneg _)
  linarith

abbrev ClauseId (f : Formula) := Fin f.length
def pass (f : Formula) (i : ClauseId f) (x : Word f) : Bool :=
  (f.get i).any fun p => ((List.ofFn x)[p.1]? == some p.2)
def loss (f : Formula) (i : ClauseId f) (x : Word f) : ℕ :=
  if pass f i x then 0 else 1
def energy (f : Formula) (x : Word f) : ℕ := ∑ i, loss f i x

theorem all_pass (f : Formula) (x : Word f) :
    ok f x = true ↔ ∀ i, pass f i x = true := by
  simp only [ok, verificaNaFita, List.all_eq_true, List.forall_mem_iff_get, pass]

theorem energy_spec (f : Formula) (x : Word f) :
    energy f x = 0 ↔ ok f x = true := by
  rw [all_pass, energy, Finset.sum_eq_zero_iff_of_nonneg (fun _ _ => Nat.zero_le _)]
  simp [loss]

abbrev Slot (f : Formula) (d : ℕ) := Fin d → Option (ClauseId f)
def feature (f : Formula) (d : ℕ) (s : Slot f d) (x : Word f) : ℚ :=
  ∏ k, (s k).elim 1 (fun i => (loss f i x : ℚ))

theorem feature_at_good (f : Formula) (d : ℕ) (s : Slot f d)
    (x : Word f) (hx : ok f x = true) :
    feature f d s x = if (∀ k, s k = none) then 1 else 0 := by
  split
  · next h => simp [feature,h]
  · next h =>
      push Not at h
      obtain ⟨k,hk⟩ := h
      apply Finset.prod_eq_zero (Finset.mem_univ k)
      cases he : s k with
      | none => contradiction
      | some i => simp [loss,(all_pass f x).mp hx i]

abbrev Job (f : Formula) (d : ℕ) := Slot f d × Slot f d × Option (ClauseId f)

theorem slot_count (f : Formula) (d : ℕ) :
    Fintype.card (Slot f d) = (f.length+1)^d := by
  simp [Slot,ClauseId]

theorem job_count (f : Formula) (d : ℕ) :
    Fintype.card (Job f d) = (f.length+1)^(2*d+1) := by
  rw [show 2*d+1=d+(d+1) by omega, pow_add, pow_succ]
  simp only [Job, Fintype.card_prod, slot_count, Fintype.card_option, ClauseId, Fintype.card_fin]

theorem polynomial_jobs (f : Formula) (d : ℕ) :
    Fintype.card (Job f d) ≤ (size f + 1)^(2*d+1) := by
  rw [job_count]
  apply Nat.pow_le_pow_left
  apply Nat.add_le_add_right
  rw [size_mass]
  suffices h : f.length ≤ mass f by omega
  clear d
  induction f with
  | nil => simp
  | cons c f ih =>
    unfold mass at *
    simp only [List.length_cons,List.flatMap_cons,List.length_append]
    have hp : 0 < (codificaClausula c).length := by simp [codificaClausula]
    omega

def entry (f : Formula) (d : ℕ) (job : Job f d) : ℚ :=
  block (fun x => job.2.2.elim 1 (fun k => (loss f k x : ℚ)))
    (feature f d) job.1 job.2.1

theorem certified (f : Formula) (d : ℕ) (a b : Slot f d → ℚ)
    (ha : a (fun _ => none) = 1) (hb : b (fun _ => none) = 1) :
    (quadratic a (fun i j => entry f d (i,j,none)) < 1 → decideSAT f = false) ∧
    (0 < quadratic b (fun i j => entry f d (i,j,none) -
      ∑ k : ClauseId f, entry f d (i,j,some k)) → decideSAT f = true) := by
  have unit (c : Slot f d → ℚ) (hc : c (fun _ => none) = 1) :
      ∀ x, ok f x = true → mix c (feature f d) x = 1 := by
    intro x hx
    unfold mix
    rw [Finset.sum_eq_single (fun _ => none)]
    · simp [feature_at_good f d _ x hx, hc]
    · intro s _ hs
      have nh : ¬∀ k, s k = none := fun e => hs (funext e)
      simp [feature_at_good f d _ x hx,nh]
    · simp
  refine ⟨(matrix_verdict f _ a _ (energy_spec f) (unit a ha)).1, ?_⟩
  have eq : block (fun x => 1 - (energy f x : ℚ)) (feature f d) =
      (fun i j => entry f d (i,j,none) - ∑ k : ClauseId f, entry f d (i,j,some k)) := by
    funext i j
    simp only [energy, Nat.cast_sum]
    exact block_expand (fun i x => (loss f i x : ℚ)) (feature f d) i j
  have h := (matrix_verdict f _ b _ (energy_spec f) (unit b hb)).2
  rw [eq] at h
  exact h

end
end Residual418

#print axioms Residual418.tape_bridge
#print axioms Residual418.sandwich
#print axioms Residual418.exists_iff
#print axioms Residual418.raw_verdict
#print axioms Residual418.contract
#print axioms Residual418.matrix_verdict
#print axioms Residual418.block_expand
#print axioms Residual418.projection_min
#print axioms Residual418.all_pass
#print axioms Residual418.energy_spec
#print axioms Residual418.feature_at_good
#print axioms Residual418.slot_count
#print axioms Residual418.job_count
#print axioms Residual418.polynomial_jobs
#print axioms Residual418.certified
