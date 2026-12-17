import TGLExt.Paridade418.Bill
/-! A family forcing full image size on a single, easily satisfiable clause.
    The lower bound concerns full image materialization, not SAT itself. -/
set_option autoImplicit false
namespace Affine418

def coordinates : (n : Nat) → System n
  | 0 => []
  | n+1 => .col true (constRow n false) :: (coordinates n).map (.col false)

def padding (n m : Nat) : System n := List.replicate m (constRow n false)

theorem add_zero {n : Nat} (r : Row n) : add r (constRow n false) = r := by
  induction r with
  | base b => cases b <;> rfl
  | col a r ih => simp [constRow,add,ih]

theorem coordinates_length (n : Nat) : (coordinates n).length = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [coordinates,ih]

theorem scan_pad (n m : Nat) :
    active (padding (n+1) m ++ coordinates (n+1)) = true ∧
    pivot (padding (n+1) m ++ coordinates (n+1)) = constRow n false := by
  induction m with
  | zero => exact ⟨rfl,rfl⟩
  | succ m ih =>
    change (false || active (padding (n+1) m ++ coordinates (n+1))) = true ∧ _
    exact ⟨by rw [ih.1]; rfl,ih.2⟩

theorem advance_pad (n m : Nat) :
    lower (constRow n false) (padding (n+1) m ++ coordinates (n+1)) =
      padding n (m+1) ++ coordinates n := by
  induction m with
  | zero =>
    simp [padding,lower,coordinates,List.map_map,Function.comp_def,substRow,head,tail,add_zero]
  | succ m ih =>
    change constRow n false :: lower (constRow n false)
      (padding (n+1) m ++ coordinates (n+1)) = _
    rw [ih]
    rfl

theorem full_rank (n m : Nat) :
    rank [] (padding n m ++ coordinates n) = n := by
  induction n generalizing m with
  | zero => rfl
  | succ n ih =>
    have h := scan_pad n m
    rw [rank]
    have hp : chooseRow [] (padding (n+1) m ++ coordinates (n+1)) =
        constRow n false := h.2
    have hv : visible [] (padding (n+1) m ++ coordinates (n+1)) = true := by
      simp [visible,show active ([] : System (n+1)) = false from rfl,h.1]
    simp only [hp,hv,advance_pad,show lower (constRow n false) [] = [] from rfl,ih]
    rfl

theorem forbid_zero {n : Nat} (g : System n) :
    forbid g (List.replicate g.length false) = g := by
  induction g with
  | nil => rfl
  | cons r g ih => rw [List.length_cons,List.replicate_succ,forbid,add_zero,ih]

def oneClause (n : Nat) : Group n :=
  ⟨coordinates n,[List.replicate n false],false⟩

theorem incomplete_class (k : Nat) : recognized (oneClause (k+2)) = false := by
  have hpow : 1 < 2^(k+1) := by
    have hp : 0 < (2:Nat)^k := Nat.pow_pos (by decide)
    rw [Nat.pow_succ]
    omega
  simp [recognized,oneClause,coordinates_length,hitClass,Nat.ne_of_lt hpow]

theorem inputs_size (n : Nat) : size [oneClause n] = 3*n+3 := by
  simp [size,mass,weight,oneClause,coordinates_length]
  omega

theorem easy_exponential (k : Nat) :
    let gs := [oneClause (k+2)]
    residualRank gs = k+2 ∧
    (imageRows (equations gs) (remaining gs).flatten).length = 2^(k+2) ∧
    2^(k+2) ≤ recorded gs := by
  let gs := [oneClause (k+2)]
  have he : equations gs = [] := by simp [gs,equations,incomplete_class]
  have hf : (remaining gs).flatten = coordinates (k+2) := by
    have hz := forbid_zero (coordinates (k+2))
    rw [coordinates_length] at hz
    simp [gs,remaining,incomplete_class]
    simp [oneClause,hz]
  have hr : residualRank gs = k+2 := by
    rw [residualRank,he,hf]
    exact full_rank _ 0
  have hs : solve (equations gs) = true := by
    rw [solve_iff,he]
    have existsBits (n : Nat) : Nonempty (Bits n) := by
      induction n with
      | zero => exact ⟨.nil⟩
      | succ n ih => obtain ⟨x⟩ := ih; exact ⟨.push false x⟩
    obtain ⟨x⟩ := existsBits (k+2)
    exact ⟨x,by simp [models]⟩
  have hl : (imageRows (equations gs) (remaining gs).flatten).length = 2^(k+2) := by
    rw [image_count,if_pos hs]
    exact congrArg (fun r : Nat => 2^r) hr
  refine ⟨hr,hl,?_⟩
  change 2^(k+2) ≤ recorded gs
  rw [recorded,total,hl]
  have hp : 0 < readFee (remaining gs) := by unfold readFee; omega
  have h := Nat.le_mul_of_pos_left (1+2^(k+2)) hp
  exact Nat.le_trans (Nat.le_add_left _ 1) (Nat.le_trans h
    (Nat.le_trans (Nat.le_add_left _ _) (Nat.le_add_left _ _)))

end Affine418

#print axioms Affine418.add_zero
#print axioms Affine418.coordinates_length
#print axioms Affine418.scan_pad
#print axioms Affine418.advance_pad
#print axioms Affine418.full_rank
#print axioms Affine418.forbid_zero
#print axioms Affine418.incomplete_class
#print axioms Affine418.inputs_size
#print axioms Affine418.easy_exponential
