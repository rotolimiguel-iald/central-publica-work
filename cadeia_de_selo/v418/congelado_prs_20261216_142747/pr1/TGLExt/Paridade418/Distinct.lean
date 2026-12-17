import TGLExt.Paridade418.Image
/-! Exact enumeration without repetitions. -/
set_option autoImplicit false
namespace Affine418
variable {n : Nat}

theorem pivot_member (g : System (n+1)) (hg : active g = true) :
    Row.col true (pivot g) ∈ g := by
  induction g with
  | nil => contradiction
  | cons r g ih =>
    cases r with
    | col a r =>
      cases a with
      | true => exact List.mem_cons_self
      | false =>
        exact List.mem_cons_of_mem _ (ih (by simpa [active,head] using hg))

theorem chosen_observation (f g : System (n+1)) (z : Output)
    (hz : z ∈ imageRows (lower (chooseRow f g) f) (lower (chooseRow f g) g)) :
    ∃ x : Bits n, observe g (.push (value (chooseRow f g) x) x) = z := by
  obtain ⟨x,_,he⟩ := (image_exact _ _ _).mp hz
  exact ⟨x,(observe_lower _ _ _).symm.trans he⟩

theorem unflip (g : System (n+1)) (b : Bool) (x : Bits n) :
    flipBy (directions g) (flipBy (directions g) (observe g (.push b x))) =
      observe g (.push b x) := by
  rw [flip_observe,flip_observe,Bool.not_not]

theorem separates (f g : System (n+1)) (hv : visible f g = true) (x y : Bits n) :
    observe g (.push (value (chooseRow f g) x) x) ≠
      observe g (.push (!value (chooseRow f g) y) y) := by
  intro he
  have ha : active f = false := by simpa using (Bool.and_eq_true_iff.mp hv).1
  have hb := pivot_member g (Bool.and_eq_true_iff.mp hv).2
  have hh := List.map_inj_left.mp he _ hb
  change value (.col true (pivot g)) (.push (value (chooseRow f g) x) x) =
    value (.col true (pivot g)) (.push (!value (chooseRow f g) y) y) at hh
  cases hx : value (pivot g) x <;> cases hy : value (pivot g) y <;>
    simp [value,chooseRow,ha,hx,hy] at hh

theorem no_repeats (f g : System n) : (imageRows f g).Nodup := by
  induction n with
  | zero => rw [imageRows]; split <;> simp
  | succ n ih =>
    let p := chooseRow f g
    have nd := ih (lower p f) (lower p g)
    rw [imageRows,liftImage]
    split
    next hv =>
      apply List.nodup_append.mpr
      refine ⟨nd,?_,?_⟩
      · apply List.pairwise_map.mpr
        apply List.Pairwise.imp_of_mem _ nd
        intro a b ha hb hne he
        have eq := congrArg (flipBy (directions g)) he
        change flipBy (directions g) (flipBy (directions g) a) =
          flipBy (directions g) (flipBy (directions g) b) at eq
        obtain ⟨x,ex⟩ := chosen_observation f g a ha
        obtain ⟨y,ey⟩ := chosen_observation f g b hb
        rw [← ex,← ey,unflip,unflip,ex,ey] at eq
        exact hne eq
      · intro a ha b hb
        obtain ⟨u,hu,rfl⟩ := List.mem_map.mp hb
        obtain ⟨x,ex⟩ := chosen_observation f g a ha
        obtain ⟨y,ey⟩ := chosen_observation f g u hu
        rw [← ex,← ey,flip_observe]
        exact separates _ _ hv x y
    next => exact nd

theorem distinct_power (f g : System n) (ok : solve f = true) :
    (imageRows f g).Nodup ∧ (imageRows f g).length = 2^rank f g ∧
    (∀ z, z ∈ imageRows f g ↔ ∃ x, models f x ∧ observe g x = z) :=
  ⟨no_repeats f g, (image_count f g).trans (if_pos ok), image_exact f g⟩

end Affine418

#print axioms Affine418.pivot_member
#print axioms Affine418.chosen_observation
#print axioms Affine418.unflip
#print axioms Affine418.separates
#print axioms Affine418.no_repeats
#print axioms Affine418.distinct_power
