import TGLExt.Paridade418.Groups
/-! A single input-size bound for grouped formulas.
    Abstract units refer to Boolean cells and row comparisons. -/
set_option autoImplicit false
set_option maxHeartbeats 900000
namespace Affine418
variable {n : Nat}

def weight (g : Group n) :=
  1 + g.support.length + g.blocked.length + g.blocked.flatten.length
def mass : List (Group n) → Nat
  | [] => 0
  | g::gs => weight g + mass gs

def size (gs : List (Group n)) := n + 1 + mass gs

theorem length_forbid (g : System n) (w : Output) :
    (forbid g w).length ≤ g.length + 1 := by
  induction g generalizing w with
  | nil => cases w <;> simp [forbid]
  | cons r g ih =>
    cases w with
    | nil => simp [forbid]
    | cons b w =>
      rw [forbid,List.length_cons,List.length_cons]
      exact Nat.succ_le_succ (ih _)

theorem length_many (g : System n) (ws : List Output) :
    (ws.map (forbid g)).flatten.length ≤ ws.length * (g.length+1) := by
  induction ws with
  | nil => simp
  | cons w ws ih =>
    rw [List.map_cons,List.flatten_cons,List.length_append,List.length_cons,Nat.succ_mul]
    have hl := length_forbid g w
    omega

theorem equation_count (gs : List (Group n)) : (equations gs).length ≤ mass gs := by
  unfold equations
  rw [List.length_map]
  apply Nat.le_trans (List.length_filter_le _ _)
  induction gs with
  | nil => exact Nat.le_refl _
  | cons g gs ih => rw [mass,weight,List.length_cons]; omega

theorem residual_size (gs : List (Group n)) (s : Nat) (hs : mass gs ≤ s) :
    (remaining gs).length ≤ mass gs ∧
    (remaining gs).flatten.length ≤ mass gs * s := by
  induction gs with
  | nil => simp [remaining,mass]
  | cons g gs ih =>
    rw [mass] at hs
    obtain ⟨h1,h2⟩ := ih (by omega)
    have hw : g.blocked.length ≤ weight g := by unfold weight; omega
    have ha : g.support.length + 1 ≤ s := by unfold weight at hs; omega
    have hp := Nat.le_trans (length_many g.support g.blocked) (Nat.mul_le_mul hw ha)
    unfold remaining at *
    rw [List.filter_cons,mass,Nat.add_mul]
    split
    · rw [List.flatMap_cons,List.length_append,List.length_map,List.flatten_append,
        List.length_append]
      exact ⟨Nat.add_le_add hw h1,Nat.add_le_add hp h2⟩
    · exact ⟨Nat.le_trans h1 (Nat.le_add_left _ _),Nat.le_trans h2 (Nat.le_add_left _ _)⟩

/-- Dense reservation for one input group. Includes all pairwise duplicate
    comparisons, word scans, count checks, row additions and clause writes. -/
def prep (g : Group n) :=
  (weight g + 1) * (weight g + 1) * (8*(weight g+n+1))

def preparation : List (Group n) → Nat
  | [] => 0
  | g::gs => prep g + preparation gs

def blockFee (s : Nat) := (s+1)*(s+1)*(8*s)

theorem prep_le (gs : List (Group n)) (s : Nat) (hs : size gs ≤ s) :
    preparation gs ≤ mass gs * blockFee s := by
  induction gs with
  | nil => simp [preparation,mass]
  | cons g gs ih =>
    unfold size at hs
    rw [mass] at hs
    have hw : weight g ≤ s := by omega
    have ht := ih (by unfold size; omega)
    have hp : prep g ≤ blockFee s :=
      Nat.mul_le_mul (Nat.mul_le_mul (Nat.add_le_add_right hw _) (Nat.add_le_add_right hw _))
        (Nat.mul_le_mul_left _ (by omega))
    have hpos : 0 < weight g := by unfold weight; omega
    rw [preparation,mass,Nat.add_mul]
    exact Nat.add_le_add (Nat.le_trans hp (Nat.le_mul_of_pos_left _ hpos)) ht

def outer (s : Nat) :=
  (s+1)*sweep s (s+s*s) + 4*(1+s+s*s)

theorem outer_le (gs : List (Group n)) :
    polynomial (equations gs) (remaining gs) ≤ outer (size gs) := by
  let s := size gs
  have hn : n ≤ s := by unfold s size; omega
  have hm : mass gs ≤ s := by unfold s size; omega
  have he := Nat.le_trans (equation_count gs) hm
  obtain ⟨hr,hf⟩ := residual_size gs s hm
  have hr' := Nat.le_trans hr hm
  have hf' := Nat.le_trans hf (Nat.mul_le_mul_right s hm)
  have hsum := Nat.add_le_add he hf'
  have hw : sweep n ((equations gs).length+(remaining gs).flatten.length) ≤
      sweep s (s+s*s) := by
    unfold sweep charge
    exact Nat.add_le_add (Nat.mul_le_mul (Nat.add_le_add_right hsum 1) (by omega))
      (Nat.mul_le_mul_left _ (Nat.add_le_add_right hsum 1))
  exact Nat.add_le_add (Nat.mul_le_mul (Nat.add_le_add_right hn 1) hw)
    (Nat.mul_le_mul_left 4 (Nat.add_le_add (Nat.add_le_add_left hr' 1) hf'))

def recorded (gs : List (Group n)) :=
  preparation gs + total (equations gs) (remaining gs)
def cap (s : Nat) := s * blockFee s + outer s
def residualRank (gs : List (Group n)) := rank (equations gs) (remaining gs).flatten

theorem complete_bill (gs : List (Group n)) :
    (decideGroups gs = true ↔ ∃ x, accepts gs x) ∧
    recorded gs ≤ cap (size gs) * (1+2^residualRank gs) := by
  have hm : mass gs ≤ size gs := by unfold size; omega
  have hp := Nat.le_trans (prep_le gs (size gs) (Nat.le_refl _))
    (Nat.mul_le_mul_right _ hm)
  refine ⟨groups_decide gs,?_⟩
  rw [cap,Nat.add_mul,recorded]
  exact Nat.add_le_add (Nat.le_trans hp
    (Nat.le_mul_of_pos_right _ (Nat.add_pos_left (Nat.succ_pos 0) _)))
    (Nat.le_trans (paid_mixed _ _).2 (Nat.mul_le_mul_right _ (outer_le gs)))

end Affine418

#print axioms Affine418.length_forbid
#print axioms Affine418.length_many
#print axioms Affine418.equation_count
#print axioms Affine418.residual_size
#print axioms Affine418.prep_le
#print axioms Affine418.outer_le
#print axioms Affine418.complete_bill
