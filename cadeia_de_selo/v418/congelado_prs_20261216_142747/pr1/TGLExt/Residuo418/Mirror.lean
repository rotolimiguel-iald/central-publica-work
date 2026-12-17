import TGLExt.Residuo418.Peel
/- A change of polarity preserves the answer and unary length.
   It can invalidate the particular partial assignment used in Peel. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Basin418
open Exist418

theorem same_letter (i : Nat) (p : Nat × Bool) : (conjLit i p).1 = p.1 := by
  unfold conjLit
  split <;> simp_all

theorem same_size (i : Nat) (f : Formula) : unary (conjugate i f) = unary f := by
  simp [unary,conjugate,List.map_map,Function.comp_def,same_letter]

theorem same_low (i : Nat) (f : Formula) (h : List Nat) (a : low h (conjugate i f)) :
    low h f := by
  intro c hc
  have t := a (c.map (conjLit i)) (List.mem_map.mpr ⟨c,hc,rfl⟩)
  have b : (cut h (c.map (conjLit i))).length = (cut h c).length := by
    clear hc t
    induction c with
    | nil => rfl
    | cons p c ih =>
      unfold cut at *
      simp only [List.map_cons,List.filter_cons,same_letter]
      split <;> simp only [List.length_cons,ih]
  rwa [b] at t

def mirrored (n : Nat) := conjugate 3 (difficult (n+1))

theorem fixed_block (n : Nat) : block 0 false ∈ difficult (n+1) := by
  induction n with
  | zero => exact List.mem_cons_of_mem _ List.mem_cons_self
  | succ n ih => exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ ih)

theorem misses_stripe (n k : Nat) : (mirrored n).all (safe k stripe) = false := by
  have p : [(2,false),(3,true),(4,false)] ∈ mirrored n :=
    List.mem_map.mpr ⟨block 0 false,fixed_block n,rfl⟩
  have miss : safe k stripe [(2,false),(3,true),(4,false)] = false := by
    simp [safe,covered,stripe]
  cases h : (mirrored n).all (safe k stripe) with
  | false => rfl
  | true =>
    have bad := List.all_eq_true.mp h _ p
    simp [miss] at bad

theorem same_residual (n : Nat) : peeled (mirrored n) = mirrored n := by
  unfold peeled
  generalize unary (mirrored n) + 1 = t
  induction t with
  | zero => rfl
  | succ t ih => simp [findCut,misses_stripe,ih]

theorem mirrored_gap (n : Nat) (fee : Nat → Nat) :
    (finiteSAT (mirrored n) ↔ finiteSAT (difficult (n+1))) ∧
    unary (mirrored n) = unary (difficult (n+1)) ∧
    guards (peeled (difficult (n+1))) = [] ∧
    2^(n+1) ≤ payment fee (peeled (mirrored n)) + 1 := by
  refine ⟨conjugate_iff _ _,same_size _ _,peel_blocks _,?_⟩
  rw [same_residual]
  have a := minimum_large (n+1) _ (same_low 3 _ _ (guards_work (mirrored n)))
  have b := Nat.pow_le_pow_right (by decide : 0 < 2) a
  have c := tree_min fee (guards (mirrored n)) (mirrored n)
  unfold payment
  omega

end Basin418

#print axioms Basin418.same_letter
#print axioms Basin418.same_size
#print axioms Basin418.same_low
#print axioms Basin418.fixed_block
#print axioms Basin418.misses_stripe
#print axioms Basin418.same_residual
#print axioms Basin418.mirrored_gap
