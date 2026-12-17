import TGLExt.Compressao418.Residual
/-! Counting how many explicit supports are required to meet every transversal.
    The degree condition for each transversal is an explicit hypothesis. -/
set_option autoImplicit false
namespace Residual418
open Finset
noncomputable section

abbrev Pick (k : ℕ) := Fin (4*k) → Bool
abbrev Support (k : ℕ) := Finset (Fin (4*k) × Bool)

def hits {k : ℕ} (s : Support k) (p : Pick k) : Prop :=
  ∀ u ∈ s, p u.1 = u.2

open scoped Classical in
def covered {k : ℕ} (s : Support k) : Finset (Pick k) :=
  univ.filter (hits s)

theorem mem_covered {k : ℕ} (s : Support k) (p : Pick k) :
    p ∈ covered s ↔ hits s p := by
  classical
  simp [covered]

theorem capacity {k : ℕ} (s : Support k) (hs : k ≤ s.card) :
    (covered s).card ≤ 2^(3*k) := by
  classical
  by_cases hem : covered s = ∅
  · simp [hem]
  obtain ⟨p,hp⟩ := Finset.nonempty_iff_ne_empty.mpr hem
  have h := (mem_covered s p).mp hp
  let fixed := s.image Prod.fst
  have hfix : fixed.card = s.card := by
    apply Finset.card_image_of_injOn
    intro a ha b hb he
    exact Prod.ext he ((h a ha).symm.trans ((congrArg p he).trans (h b hb)))
  let restrict : ↥(covered s) → (↥(fixedᶜ) → Bool) := fun a i => a.val i.val
  have inj : Function.Injective restrict := by
    intro a b he
    apply Subtype.ext
    funext i
    by_cases hi : i ∈ fixed
    · obtain ⟨u,hu,rfl⟩ := Finset.mem_image.mp hi
      exact ((mem_covered s a.val).mp a.property u hu).trans
        (((mem_covered s b.val).mp b.property u hu).symm)
    · exact congrFun he ⟨i,Finset.mem_compl.mpr hi⟩
  have hh := Fintype.card_le_of_injective restrict inj
  simp only [Fintype.card_coe, Fintype.card_fun, Fintype.card_bool, Finset.card_compl,
    Fintype.card_fin,hfix] at hh
  exact hh.trans (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega))

theorem sparse_floor {k : ℕ} {J : Type} [Fintype J] (s : J → Support k)
    (every : ∀ p : Pick k, ∃ i, k ≤ (s i).card ∧ hits (s i) p) :
    2^k ≤ Fintype.card J := by
  classical
  let bag : J → Finset (Pick k) := fun i =>
    if k ≤ (s i).card then covered (s i) else ∅
  have all : univ.biUnion bag = (univ : Finset (Pick k)) := by
    apply Finset.eq_univ_of_forall
    intro p
    obtain ⟨i, hi, ht⟩ := every p
    exact Finset.mem_biUnion.mpr ⟨i,mem_univ _,by simp [bag,hi,mem_covered,ht]⟩
  have bound (i : J) : (bag i).card ≤ 2^(3*k) := by
    unfold bag
    split
    · next h => exact capacity _ h
    · simp
  have hw : 2^k * 2^(3*k) ≤ Fintype.card J * 2^(3*k) := by
    calc
      _ = (univ.biUnion bag).card := by
        rw [all, ← pow_add, show k+3*k = 4*k by omega]
        simp [Pick]
      _ ≤ ∑ i, (bag i).card := Finset.card_biUnion_le
      _ ≤ ∑ _i : J, 2^(3*k) := Finset.sum_le_sum (fun i _ => bound i)
      _ = _ := by simp
  exact Nat.le_of_mul_le_mul_right hw (by positivity)
end
end Residual418

#print axioms Residual418.mem_covered
#print axioms Residual418.capacity
#print axioms Residual418.sparse_floor
