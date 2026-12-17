import TGLExt.Compressao418.Residual

/-! A factorized evaluator for the full raw tape, without a sum over words.
    Each local test scans at most one clause. -/
set_option autoImplicit false
set_option maxHeartbeats 1200000
namespace Residual418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica PaidCut418
noncomputable section

def localMask (f : Formula) (c : ClauseId f) (i : Fin (size f)) (b : Bool) : ℚ :=
  if (f.get c).any (fun p => (p.1 == i.val) && (p.2 == b)) then 0 else 1

theorem mask_product (f : Formula) (c : ClauseId f) (x : Word f) :
    ∏ i, localMask f c i (x i) = (loss f c x : ℚ) := by
  have hp : pass f c x = true ↔ ∃ i : Fin (size f),
      (f.get c).any (fun p => (p.1 == i.val) && (p.2 == x i)) = true := by
    simp only [pass, List.any_eq_true, beq_iff_eq, Bool.and_eq_true]
    constructor
    · rintro ⟨p,hm,he⟩
      have h := enough_bits f (f.get c) (List.get_mem f c) p hm
      rw [List.getElem?_ofFn, dif_pos h, Option.some.injEq] at he
      exact ⟨⟨p.1,h⟩,p,hm,rfl,he.symm⟩
    · rintro ⟨i,p,hm,hv,hb⟩
      refine ⟨p,hm,?_⟩
      rw [hv, List.getElem?_ofFn, dif_pos i.isLt,hb]
  by_cases h : pass f c x = true
  · obtain ⟨i,hi⟩ := hp.mp h
    simp only [loss,h, if_true,Nat.cast_zero]
    exact Finset.prod_eq_zero (Finset.mem_univ i) (by unfold localMask; exact if_pos hi)
  · have hh := mt hp.mpr h
    push Not at hh
    rw [loss,if_neg h,Nat.cast_one]
    apply Finset.prod_eq_one
    intro i _
    unfold localMask
    exact if_neg (hh i)

def row (f : Formula) (c : Option (ClauseId f)) (i : Fin (size f)) (b : Bool) : ℚ :=
  c.elim 1 (fun k => localMask f k i b)

theorem row_product (f : Formula) (c : Option (ClauseId f)) (x : Word f) :
    ∏ i, row f c i (x i) = c.elim 1 (fun k => (loss f k x : ℚ)) := by
  cases c with
  | none => simp [row]
  | some c => exact mask_product f c x

def slice (f : Formula) (d : ℕ) (s : Slot f d) (i : Fin (size f)) (b : Bool) : ℚ :=
  ∏ k, row f (s k) i b

theorem slice_product (f : Formula) (d : ℕ) (s : Slot f d) (x : Word f) :
    ∏ i, slice f d s i (x i) = feature f d s x := by
  unfold slice
  rw [Finset.prod_comm]
  simp only [row_product, feature]

def term (f : Formula) (d : ℕ) (j : Job f d) (i : Fin (size f)) (b : Bool) : ℚ :=
  row f j.2.2 i b * (slice f d j.1 i b * slice f d j.2.1 i b)

def compressed (f : Formula) (d : ℕ) (j : Job f d) : ℚ :=
  ∏ i, ∑ b, term f d j i b

theorem factorization (f : Formula) (d : ℕ) (j : Job f d) :
    compressed f d j = entry f d j := by
  unfold compressed entry block
  rw [Fintype.prod_sum (κ := fun _ : Fin (size f) => Bool)]
  apply Finset.sum_congr rfl
  intro x _
  simp only [term, Finset.prod_mul_distrib, row_product, slice_product]

abbrev Calls (f : Formula) (d : ℕ) :=
  Job f d × Fin (size f) × Bool × Fin (2*d+1)

theorem mask_calls (f : Formula) (d : ℕ) :
    Fintype.card (Calls f d) ≤ (size f + 1)^(2*d+1) * (size f * (2 * (2*d+1))) := by
  simp only [Calls,Fintype.card_prod,Fintype.card_fin,Fintype.card_bool]
  have h := polynomial_jobs f d
  simp only [Job,Fintype.card_prod] at h
  exact Nat.mul_le_mul_right _ h

theorem compressed_verdict (f : Formula) (d : ℕ) (a b : Slot f d → ℚ)
    (ha : a (fun _ => none) = 1) (hb : b (fun _ => none) = 1) :
    (quadratic a (fun i j => compressed f d (i,j,none)) < 1 → decideSAT f = false) ∧
    (0 < quadratic b (fun i j => compressed f d (i,j,none) -
      ∑ k : ClauseId f, compressed f d (i,j,some k)) → decideSAT f = true) := by
  simp only [factorization]
  exact certified f d a b ha hb

end
end Residual418

#print axioms Residual418.mask_product
#print axioms Residual418.row_product
#print axioms Residual418.slice_product
#print axioms Residual418.factorization
#print axioms Residual418.mask_calls
#print axioms Residual418.compressed_verdict
