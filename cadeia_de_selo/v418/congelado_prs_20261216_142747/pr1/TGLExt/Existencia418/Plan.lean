import TGLExt.Existencia418.Window

/- Forecast using scopes only. The term 2^w is a binary integer here.
   No truth table is built to select which direction to execute. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Exist418

def blank (c : Factor) : Factor := ⟨c.scope,[],false⟩
def skeleton (d : DB) := d.map blank
def dry (i : Nat) (d : DB) : DB := ⟨boundary i d,[],false⟩ :: rest i d

theorem shape_support (d : DB) : support (skeleton d) = support d := by
  induction d with
  | nil => rfl
  | cons c d ih =>
    change c.scope ++ support (skeleton d) = c.scope ++ support d
    rw [ih]

theorem shape_parts (i : Nat) (d : DB) :
    bucket i (skeleton d) = skeleton (bucket i d) ∧
    rest i (skeleton d) = skeleton (rest i d) := by
  induction d with
  | nil => exact ⟨rfl,rfl⟩
  | cons c d ih =>
    unfold bucket rest skeleton at *
    cases h : c.scope.contains i <;>
      simp only [List.map_cons,List.filter_cons,show (blank c).scope = c.scope from rfl,h,
        Bool.not_false,Bool.not_true,Bool.false_eq_true,if_false,if_true,ih.1,ih.2,and_self]

theorem shape_boundary (i : Nat) (d : DB) :
    boundary i (skeleton d) = boundary i d := by
  rw [boundary,(shape_parts i d).1,shape_support]; rfl

theorem dry_step (i : Nat) (d : DB) : dry i (skeleton d) = skeleton (step i d) := by
  rw [dry,shape_boundary,(shape_parts _ _).2]
  rfl

def estimate : List Nat → DB → Nat
  | [], _ => 0
  | i::s, d => 2 ^ (boundary i d).length + estimate s (dry i d)

theorem forecast (s : List Nat) (d : DB) : estimate s (skeleton d) = volume s d := by
  induction s generalizing d with
  | nil => rfl
  | cons i s ih => rw [estimate,shape_boundary,dry_step,ih,volume,count,keys_count]

def sizeShape (d : DB) := 1 + d.length + (support d).length
def setup : List Nat → DB → Nat
  | [], _ => 0
  | i::s, d => (sizeShape d)^2 + setup s (dry i d)

theorem dry_storage (i : Nat) (d : DB) : sizeShape (dry i d) ≤ sizeShape d + 1 := by
  have hs : (boundary i d).length ≤ (support (bucket i d)).length :=
    Nat.le_trans (uniq_le _) (List.length_filter_le _ _)
  have ha := split_scope i d
  have hr := rest_sizes i d
  have eq : (support (dry i d)).length = (boundary i d).length + (support (rest i d)).length :=
    List.length_append
  unfold sizeShape
  rw [eq,dry,List.length_cons]
  omega

theorem setup_bound (s : List Nat) (d : DB) (b : Nat)
    (h : sizeShape d + s.length ≤ b) : setup s d ≤ s.length*b^2 := by
  induction s generalizing d with
  | nil => simp [setup]
  | cons i s ih =>
    have a := dry_storage i d
    rw [List.length_cons] at h
    have t := ih (dry i d) (by omega)
    rw [setup,List.length_cons,Nat.succ_mul,Nat.add_comm (s.length*_)]
    exact Nat.add_le_add (Nat.pow_le_pow_left (by omega) _) t

def choose (s t : List Nat) (d : DB) :=
  if estimate s (skeleton d) ≤ estimate t (skeleton d) then s else t

theorem min_volume (s t : List Nat) (d : DB) :
    volume (choose s t d) d = min (volume s d) (volume t d) := by
  rw [choose,forecast,forecast]
  split
  · rename_i h; exact (Nat.min_eq_left h).symm
  · rename_i h; exact (Nat.min_eq_right (by omega)).symm

theorem choice_member (s t : List Nat) (d : DB) : choose s t d = s ∨ choose s t d = t := by
  unfold choose
  split <;> simp

def both (f : Formula) := let s := down (unary f); choose s s.reverse (f.map encode)
def readBoth (f : Formula) := check (both f) (f.map encode)

theorem both_length (f : Formula) : (both f).length = unary f := by
  unfold both
  rcases choice_member (down (unary f)) (down (unary f)).reverse (f.map encode) with h|h <;>
    simp only [h,List.length_reverse,down_length]

theorem both_exact (f : Formula) : readBoth f = true ↔ finiteSAT f := by
  have a := ready (unary f) f (by
    intro c hc p hp q hq
    have := bound_index f c hc q hq
    omega)
  have covers : ∀ j ∈ support (f.map encode), j ∈ both f := by
    intro j hj
    have e := (down_mem j _).mpr (a.1 _ hj)
    unfold both
    rcases choice_member (down (unary f)) (down (unary f)).reverse (f.map encode) with h|h <;>
      simp only [h,List.mem_reverse,e]
  rw [readBoth,check_iff _ _ covers,← finite_iff,answer,schedule,
      check_iff _ _ (fun j hj => (mem_uniq _ _).mpr hj)]

def pairedCost (f : Formula) :=
  let d := f.map encode
  let s := down (unary f)
  setup s (skeleton d) + setup s.reverse (skeleton d) +
    ((loadDB d)^2 + bill (both f) d)

def pairedPoly (m k : Nat) := 2*(m*(1+2*m)^2) + poly m k

theorem paired_cost (f : Formula) (k : Nat)
    (h : min (volume (down (unary f)) (f.map encode))
      (volume (down (unary f)).reverse (f.map encode)) ≤ k) :
    pairedCost f ≤ pairedPoly (unary f) k := by
  let d := f.map encode
  let s := down (unary f)
  have a : sizeShape (skeleton d) + unary f ≤ 1+2*unary f := by
    have u := fit f
    unfold slots at u
    rw [sizeShape,shape_support]
    unfold skeleton d
    rw [List.length_map,List.length_map]; omega
  have p := setup_bound s (skeleton d) (1+2*unary f) (by unfold s; rw [down_length]; exact a)
  have q := setup_bound s.reverse (skeleton d) (1+2*unary f) (by
    unfold s; rw [List.length_reverse,down_length]; exact a)
  have e : s.length = unary f := down_length _
  rw [e] at p
  rw [List.length_reverse,e] at q
  have hv : volume (both f) d ≤ k := by
    change volume (choose s s.reverse d) d ≤ k
    rw [min_volume]
    exact h
  let b := 1+2*unary f+2*k
  have z : loadDB d ≤ 1+2*unary f := initial_load _
  have u := budget (both f) d b (by unfold b; omega)
  rw [both_length] at u
  have v : loadDB d ^ 2 ≤ b^2 := Nat.pow_le_pow_left (by unfold b; omega) _
  have g : (2*unary f+2)*b^2 = b^2 + (2*unary f+1)*b^2 := by
    rw [show 2*unary f+2 = (2*unary f+1)+1 by omega,
        Nat.succ_mul (2*unary f+1) (b^2),Nat.add_comm _ (b^2)]
  unfold pairedPoly poly
  rw [Nat.two_mul (unary f * _),g]
  exact Nat.add_le_add (Nat.add_le_add p q) (Nat.add_le_add v u)

theorem paired_window (w a : Nat) (f : Formula) (h : Window w f)
    (hw : 2^(w-1) ≤ (unary f+1)^a) :
    pairedCost f ≤ pairedPoly (unary f) (unary f * (unary f+1)^a) :=
  paired_cost _ _ (Nat.le_trans (Nat.min_le_left _ _)
    (Nat.le_trans (window_volume w f h) (Nat.mul_le_mul_left _ hw)))

end Exist418

#print axioms Exist418.shape_support
#print axioms Exist418.shape_parts
#print axioms Exist418.shape_boundary
#print axioms Exist418.dry_step
#print axioms Exist418.forecast
#print axioms Exist418.dry_storage
#print axioms Exist418.setup_bound
#print axioms Exist418.min_volume
#print axioms Exist418.choice_member
#print axioms Exist418.both_length
#print axioms Exist418.both_exact
#print axioms Exist418.paired_cost
#print axioms Exist418.paired_window
