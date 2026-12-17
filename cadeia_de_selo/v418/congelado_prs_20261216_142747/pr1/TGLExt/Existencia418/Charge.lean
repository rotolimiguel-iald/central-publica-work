import TGLExt.Existencia418.Tape

/- A clock in units of scope comparisons, factor probes and row comparisons.
   Reserve full scans also for the second branch and for rejected keys. -/
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace Exist418

def loadDB (d : DB) : Nat := 1 + d.length + (support d).length + (d.flatMap Factor.rows).length
def count (i : Nat) (d : DB) := (keys (boundary i d)).length

theorem uniq_le (s : List Nat) : (uniq s).length ≤ s.length := by
  induction s with
  | nil => exact Nat.le_refl _
  | cons i s ih =>
    rw [uniq, List.length_cons]
    split
    · omega
    · rw [List.length_cons]; omega

theorem split_scope (i : Nat) (d : DB) :
    (support (bucket i d)).length + (support (rest i d)).length = (support d).length := by
  induction d with
  | nil => rfl
  | cons c d ih =>
    unfold support bucket rest at *
    cases h : c.scope.contains i <;>
      simp only [List.filter_cons,h,Bool.not_false,Bool.not_true,Bool.false_eq_true,if_true,
        if_false,List.flatMap_cons,List.length_append] <;> omega

theorem rest_sizes (i : Nat) (d : DB) :
    (rest i d).length ≤ d.length ∧
    ((rest i d).flatMap Factor.rows).length ≤ (d.flatMap Factor.rows).length := by
  induction d with
  | nil => exact ⟨Nat.le_refl _,Nat.le_refl _⟩
  | cons c d ih =>
    unfold rest at *
    cases h : c.scope.contains i <;>
      simp only [List.filter_cons,h,Bool.not_false,Bool.not_true,Bool.false_eq_true,if_true,
        if_false,List.flatMap_cons,List.length_append,List.length_cons] <;> omega

theorem step_storage (i : Nat) (d : DB) :
    loadDB (step i d) ≤ loadDB d + 2 * count i d := by
  have hs : (boundary i d).length ≤ (support (bucket i d)).length :=
    Nat.le_trans (uniq_le _) (List.length_filter_le _ _)
  have hc : (collect i d).rows.length ≤ count i d := List.length_filter_le _ _
  have hp : 0 < count i d := by
    rw [count, keys_count]
    exact Nat.pow_pos (by decide)
  have ha := split_scope i d
  have hr := rest_sizes i d
  have eq : (support (step i d)).length = (boundary i d).length + (support (rest i d)).length :=
    List.length_append
  unfold loadDB
  rw [eq,step,List.length_cons,List.flatMap_cons,List.length_append]
  omega

def volume : List Nat → DB → Nat
  | [], _ => 0
  | i::s, d => count i d + volume s (step i d)
def width : List Nat → DB → Nat
  | [], _ => 0
  | i::s, d => max (boundary i d).length (width s (step i d))

def bill : List Nat → DB → Nat
  | [], d => loadDB d
  | i::s, d => (loadDB d)^2 + 2 * count i d * loadDB d + bill s (step i d)

theorem volume_width (s : List Nat) (d : DB) :
    volume s d ≤ s.length * 2 ^ width s d := by
  induction s generalizing d with
  | nil => simp [volume]
  | cons i s ih =>
    rw [volume,count,keys_count,List.length_cons,Nat.succ_mul,Nat.add_comm (s.length * _)]
    apply Nat.add_le_add
    · apply Nat.pow_le_pow_right (by decide : 0 < 2)
      exact Nat.le_max_left _ _
    · apply Nat.le_trans (ih (step i d))
      apply Nat.mul_le_mul_left
      apply Nat.pow_le_pow_right (by decide : 0 < 2)
      exact Nat.le_max_right _ _

theorem load_pos (d : DB) : 0 < loadDB d := by unfold loadDB; omega

theorem pays_volume (s : List Nat) (d : DB) : volume s d ≤ bill s d := by
  induction s generalizing d with
  | nil => exact Nat.zero_le _
  | cons i s ih =>
    have q := Nat.le_mul_of_pos_right (2 * count i d) (load_pos d)
    have t := ih (step i d)
    rw [volume,bill]
    omega

theorem budget (s : List Nat) (d : DB) (b : Nat) (h : loadDB d + 2 * volume s d ≤ b) :
    bill s d ≤ (2 * s.length + 1) * b^2 := by
  induction s generalizing d with
  | nil =>
    rw [bill]
    simp only [List.length_nil,Nat.mul_zero,Nat.zero_add,Nat.one_mul]
    have q := load_pos d
    rw [Nat.pow_two]
    exact Nat.le_trans (by omega : loadDB d ≤ b) (Nat.le_mul_of_pos_right _ (by omega))
  | cons i s ih =>
    rw [volume] at h
    have u := step_storage i d
    have k := ih (step i d) (by omega)
    have a : loadDB d ≤ b := by omega
    have e : loadDB d ^ 2 ≤ b ^ 2 := Nat.pow_le_pow_left a _
    have g : 2 * count i d * loadDB d ≤ b ^ 2 := by
      rw [Nat.pow_two]
      exact Nat.mul_le_mul (by omega) a
    rw [bill,List.length_cons, show 2 * (s.length + 1) + 1 = 2 * s.length + 1 + 2 by omega,
      Nat.add_mul]
    omega

theorem initial_load (f : Formula) :
    loadDB (f.map encode) ≤ 1 + 2 * unary f := by
  have h : ((f.map encode).flatMap Factor.rows).length = f.length := by
    induction f with
    | nil => rfl
    | cons c f ih =>
      rw [List.map_cons,List.flatMap_cons,List.length_append,ih,List.length_cons]
      change 1 + _ = _
      omega
  have g := fit f
  unfold slots at g
  unfold loadDB
  rw [h,List.length_map]
  omega

def cost (f : Formula) :=
  let d := f.map encode
  (loadDB d)^2 + bill (schedule f) d

def poly (n k : Nat) := (2*n + 2) * (1 + 2*n + 2*k)^2

theorem polynomial_in_volume (f : Formula) (k : Nat)
    (hk : volume (schedule f) (f.map encode) ≤ k) : cost f ≤ poly (unary f) k := by
  let b := 1 + 2 * unary f + 2 * k
  have g := initial_load f
  have l : (schedule f).length ≤ unary f := by
    have h := fit f
    exact Nat.le_trans (uniq_le _) (by unfold slots at h; omega)
  have u := budget (schedule f) (f.map encode) b (by unfold b; omega)
  have v : (2 * (schedule f).length + 1) * b^2 ≤ (2 * unary f + 1) * b^2 :=
    Nat.mul_le_mul_right _ (by omega)
  have w : loadDB (f.map encode) ^ 2 ≤ b^2 := Nat.pow_le_pow_left (by unfold b; omega) _
  change _ + bill _ _ ≤ (2 * unary f + 1 + 1) * b^2
  rw [Nat.succ_mul,Nat.add_comm _ (b^2)]
  exact Nat.add_le_add w (Nat.le_trans u v)

theorem poly_if_narrow (f : Formula) (a : Nat)
    (h : 2 ^ width (schedule f) (f.map encode) ≤ (unary f + 1)^a) :
    cost f ≤ poly (unary f) (unary f * (unary f + 1)^a) := by
  apply polynomial_in_volume
  have t := fit f
  unfold slots at t
  exact Nat.le_trans (volume_width _ _) (Nat.mul_le_mul (Nat.le_trans (uniq_le _) (by omega)) h)

end Exist418

#print axioms Exist418.uniq_le
#print axioms Exist418.split_scope
#print axioms Exist418.rest_sizes
#print axioms Exist418.step_storage
#print axioms Exist418.volume_width
#print axioms Exist418.load_pos
#print axioms Exist418.pays_volume
#print axioms Exist418.budget
#print axioms Exist418.initial_load
#print axioms Exist418.polynomial_in_volume
#print axioms Exist418.poly_if_narrow
