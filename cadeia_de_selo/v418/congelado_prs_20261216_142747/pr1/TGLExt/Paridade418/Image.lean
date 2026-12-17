import TGLExt.Paridade418.Affine
/-! Elimination computes the complete image of the remaining affine forms
    on the solution set. Only visible directions double the image. -/
set_option autoImplicit false
set_option maxHeartbeats 900000
namespace Affine418
variable {n : Nat}

abbrev Output := List Bool
def observe (g : System n) (x : Bits n) : Output := g.map fun r => value r x
def flipBy (mask y : Output) : Output := List.zipWith (fun a b => a ^^ b) mask y
def directions (g : System (n+1)) := g.map head

theorem observe_lower (p : Row n) (g : System (n+1)) (x : Bits n) :
    observe (lower p g) x = observe g (.push (value p x) x) := by
  simp [observe,lower,List.map_map,Function.comp_def,eval_subst]

theorem flip_bit : ∀ a b c : Bool, (a ^^ ((a && b) ^^ c)) = ((a && !b) ^^ c) := by decide

theorem flip_observe (g : System (n+1)) (b : Bool) (x : Bits n) :
    flipBy (directions g) (observe g (.push b x)) = observe g (.push (!b) x) := by
  induction g with
  | nil => rfl
  | cons r g ih =>
    cases r with
    | col a r =>
      change (a ^^ ((a && b) ^^ value r x)) :: flipBy (directions g) (observe g (.push b x)) =
        (((a && !b) ^^ value r x) :: observe g (.push (!b) x))
      rw [ih,flip_bit]

theorem observe_free (g : System (n+1)) (a b : Bool) (x : Bits n)
    (h : active g = false) :
    observe g (.push a x) = observe g (.push b x) := by
  induction g with
  | nil => rfl
  | cons r g ih =>
    cases r with
    | col c r =>
      cases c with
      | true => simp [active,head] at h
      | false =>
        have ht : active g = false := by simpa [active,head] using h
        simpa [observe,value] using congrArg (List.cons (value r x)) (ih ht)

def chooseRow (f g : System (n+1)) : Row n :=
  if active f then pivot f else pivot g
def visible (f g : System (n+1)) := (!active f) && active g
def liftImage (f g : System (n+1)) (ys : List Output) : List Output :=
  if visible f g then ys ++ ys.map (flipBy (directions g)) else ys

def imageRows : {n : Nat} → System n → System n → List Output
  | 0, f, g => if solve f then [observe g .nil] else []
  | _+1, f, g =>
    let p := chooseRow f g
    liftImage f g (imageRows (lower p f) (lower p g))

def rank : {n : Nat} → System n → System n → Nat
  | 0, _, _ => 0
  | _+1, f, g =>
    let p := chooseRow f g
    rank (lower p f) (lower p g) + (visible f g).toNat

theorem chosen_valid (f g : System (n+1)) (x : Bits n) (b : Bool)
    (h : models f (.push b x)) :
    models f (.push (value (chooseRow f g) x) x) := by
  cases ha : active f with
  | false => exact inactive_free _ _ _ _ ha h
  | true =>
    rw [chooseRow,if_pos ha,pivot_forced f b x h ha]
    exact h

theorem lift_iff (f g : System (n+1)) (z : Output) (ys : List Output) :
    z ∈ liftImage f g ys ↔ z ∈ ys ∨
      (visible f g = true ∧ ∃ y ∈ ys, flipBy (directions g) y = z) := by
  cases h : visible f g <;> simp [liftImage,h]

theorem image_exact (f g : System n) (z : Output) :
    z ∈ imageRows f g ↔ ∃ x, models f x ∧ observe g x = z := by
  induction n generalizing z with
  | zero =>
    rw [imageRows]
    split
    next hs =>
      obtain ⟨x,h⟩ := (solve_iff f).mp hs
      cases x
      constructor
      · intro hz
        exact ⟨.nil,h,(List.mem_singleton.mp hz).symm⟩
      · rintro ⟨x,_,hx⟩
        cases x
        exact List.mem_singleton.mpr hx.symm
    next hs =>
      constructor
      · intro hz; contradiction
      · rintro ⟨x,hx,_⟩
        exact False.elim (hs ((solve_iff f).mpr ⟨x,hx⟩))
  | succ n ih =>
    let p := chooseRow f g
    rw [imageRows,lift_iff]
    constructor
    · rintro (hz|⟨hv,y,hy,he⟩)
      · obtain ⟨x,hx,hz'⟩ := (ih (lower p f) (lower p g) z).mp hz
        rw [observe_lower] at hz'
        exact ⟨_,(lower_iff _ _ _).mp hx,hz'⟩
      · obtain ⟨x,hx,hy'⟩ := (ih (lower p f) (lower p g) y).mp hy
        have ha : active f = false := by
          simpa using (Bool.and_eq_true_iff.mp hv).1
        rw [← hy',observe_lower,flip_observe] at he
        exact ⟨_,inactive_free _ _ _ _ ha ((lower_iff _ _ _).mp hx),he⟩
    · rintro ⟨x,hx,rfl⟩
      cases x with
      | push b x =>
        have hc := chosen_valid f g x b hx
        have hm : observe g (.push (value p x) x) ∈ imageRows (lower p f) (lower p g) :=
          (ih _ _ _).mpr ⟨x,(lower_iff _ _ _).mpr hc,observe_lower _ _ _⟩
        by_cases hb : b = value p x
        · left; rw [hb]; exact hm
        have ha : active f = false := by
          cases hf : active f with
          | false => rfl
          | true =>
            exact False.elim (hb (by
              unfold p chooseRow
              rw [if_pos hf,pivot_forced _ _ _ hx hf]))
        cases hg : active g with
        | false =>
          left
          rw [observe_free g b (value p x) x hg]
          exact hm
        | true =>
          refine Or.inr ⟨by simp [visible,ha,hg],_,hm,?_⟩
          rw [flip_observe]
          have he : (!value p x) = b := by
            cases b <;> cases hy : value p x <;> simp_all
          rw [he]

theorem rank_bound (f g : System n) : rank f g ≤ n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ n ih =>
    have hp := ih (lower (chooseRow f g) f) (lower (chooseRow f g) g)
    rw [rank]
    apply Nat.add_le_add hp
    cases visible f g <;> decide

theorem image_count (f g : System n) :
    (imageRows f g).length = if solve f then 2^rank f g else 0 := by
  induction n with
  | zero => cases h : solve f <;> simp [imageRows,rank,h]
  | succ n ih =>
    let p := chooseRow f g
    have hs : solve (lower p f) = solve f := by
      apply Bool.eq_iff_iff.mpr
      rw [solve_iff,solve_iff]
      constructor
      · rintro ⟨x,hx⟩
        exact ⟨_,(lower_iff _ _ _).mp hx⟩
      · rintro ⟨x,hx⟩
        cases x with
        | push b x => exact ⟨x,(lower_iff _ _ _).mpr (chosen_valid f g x b hx)⟩
    have step := ih (lower p f) (lower p g)
    rw [hs] at step
    rw [imageRows,rank]
    cases hv : visible f g <;> cases h : solve f <;>
      simp [liftImage,hv,h,← show p = chooseRow f g from rfl,step,Nat.pow_succ,Nat.mul_two]

end Affine418

#print axioms Affine418.observe_lower
#print axioms Affine418.flip_bit
#print axioms Affine418.flip_observe
#print axioms Affine418.observe_free
#print axioms Affine418.chosen_valid
#print axioms Affine418.lift_iff
#print axioms Affine418.image_exact
#print axioms Affine418.rank_bound
#print axioms Affine418.image_count
