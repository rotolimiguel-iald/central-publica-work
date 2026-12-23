import Mathlib

namespace Pair418

/-- Split the first twice t indices at the median rank of their images. -/
theorem split_order (t : ℕ) (ht : 0 < t) (e : ℕ ≃ ℕ) :
    ∃ k : ℕ, ∃ a b : Fin t → ℕ,
      Function.Injective a ∧ Function.Injective b ∧
      (∀ i, a i < 2 * t ∧ e (a i) < k) ∧
      (∀ i, b i < 2 * t ∧ k ≤ e (b i)) := by
  let s := (Finset.range (2 * t)).image e
  have hs : s.card = 2 * t :=
    (Finset.card_image_of_injective _ e.injective).trans (Finset.card_range _)
  let y := s.orderEmbOfFin hs
  have bound (i : Fin (2 * t)) : e.symm (y i) < 2 * t := by
    have hy : y i ∈ (Finset.range (2 * t)).image e := s.orderEmbOfFin_mem hs i
    obtain ⟨x, hx, hxy⟩ := Finset.mem_image.mp hy
    rw [← hxy, e.symm_apply_apply]
    exact Finset.mem_range.mp hx
  let cut : Fin (2 * t) := ⟨t, by omega⟩
  let lo : Fin t → Fin (2 * t) := fun i => ⟨i.val, by omega⟩
  let hi : Fin t → Fin (2 * t) := fun i => ⟨t + i.val, by omega⟩
  have hlo : Function.Injective lo := by
    intro i j hij
    have h : (lo i).val = (lo j).val := congrArg Fin.val hij
    exact Fin.ext h
  have hhi : Function.Injective hi := by
    intro i j hij
    have h : t + i.val = t + j.val := congrArg Fin.val hij
    exact Fin.ext (Nat.add_left_cancel h)
  refine ⟨y cut, fun i => e.symm (y (lo i)), fun i => e.symm (y (hi i)),
    e.symm.injective.comp (y.injective.comp hlo),
    e.symm.injective.comp (y.injective.comp hhi), ?_, ?_⟩
  · intro i
    refine ⟨bound (lo i), ?_⟩
    rw [e.apply_symm_apply]
    exact y.strictMono (show lo i < cut from i.isLt)
  · intro i
    refine ⟨bound (hi i), ?_⟩
    rw [e.apply_symm_apply]
    exact y.monotone (show cut ≤ hi i from Nat.le_add_right t i.val)

end Pair418

#print axioms Pair418.split_order
