import TGLExt.Residuo418.Orient
set_option autoImplicit false
set_option maxHeartbeats 2200000
namespace Basin418
open Exist418

theorem block_reference (n j : Nat) (a : 2 ≤ j) : reference (difficult n) j = true := by
  unfold reference
  induction n with
  | zero =>
    have x : 0 ≠ j := by omega
    have y : 1 ≠ j := by omega
    simp [difficult,conflict,refSign,x,y]
  | succ n ih =>
    simp only [difficult,block,List.flatten_cons,List.cons_append,List.nil_append,refSign,ih]
    by_cases p : 3*n+2 = j <;> by_cases q : 3*n+3 = j <;> by_cases r : 3*n+4 = j <;>
      simp only [p,q,r,↓reduceIte]

theorem stripes (n : Nat) (v : Word) (a : ∀ j, 2 ≤ j → v j = true) :
    (recolor v (difficult n)).all (safe 2 stripe) = true := by
  have b (i : Nat) (s : Bool) : (block i s).map (paint v) = block i s := by
    simp [block,paint,a (3*i+2) (by omega),a (3*i+3) (by omega),a (3*i+4) (by omega)]
  unfold recolor
  induction n with
  | zero => rfl
  | succ n ih => simp [difficult,b,two_colors,ih]

theorem stripe_after (n : Nat) :
    (orient (difficult n)).all (safe 2 stripe) = true :=
  stripes _ _ (block_reference n)

theorem one_after (n : Nat) : low [] (peeled (orient (difficult n))) := by
  apply finds_cut _ _ _ 2 _ (stripe_after _)
  unfold orient
  rw [colors_size,formula_cost]
  omega

def evenTriple (s : Bool) : Clause := [(0,s),(2,s),(4,s)]
def hard (n : Nat) : Formula := evenTriple true :: evenTriple false :: difficult n

theorem unchanged (n : Nat) : peeled (orient (hard n)) = orient (hard n) := by
  have h (k : Nat) : (orient (hard n)).all (safe k stripe) = false := by
    have m : evenTriple false ∈ orient (hard n) := by
      apply List.mem_map.mpr
      exact ⟨evenTriple false,List.mem_cons_of_mem _ List.mem_cons_self,rfl⟩
    have bad : safe k stripe (evenTriple false) = false := by
      simp [safe,covered,stripe,evenTriple]
    cases e : (orient (hard n)).all (safe k stripe) with
    | false => rfl
    | true =>
      have q := List.all_eq_true.mp e _ m
      simp [bad] at q
  unfold peeled
  generalize unary (orient (hard n)) + 1 = t
  induction t with
  | zero => rfl
  | succ t ih => simp [findCut,h,ih]

theorem twice (v : Word) (f : Formula) : recolor v (recolor v f) = f := by
  have a : paint v ∘ paint v = id := by
    funext p
    rcases p with ⟨i,s⟩
    simp only [Function.comp_apply,paint,id_eq]
    cases v i <;> cases s <;> rfl
  have b : List.map (paint v) ∘ List.map (paint v) = (id : Clause → Clause) := by
    funext c
    simp [List.map_map,a]
  simp [recolor,List.map_map,b]

theorem hard_bill (n : Nat) (fee : Nat → Nat) :
    unary (hard n) = 9*n*n+17*n+36 ∧ ¬ finiteSAT (hard n) ∧
    2^n ≤ payment fee (peeled (orient (hard n))) + 1 := by
  constructor
  · rw [hard,unary_cons,unary_cons,formula_cost]
    simp only [evenTriple,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil]
    omega
  constructor
  · intro s
    obtain ⟨x,h⟩ := (name_iff _).mp s
    exact impossible n ((name_iff _).mpr ⟨x,fun c hc => h c
      (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hc))⟩)
  rw [unchanged]
  have g := colors_low (reference (hard n)) _ _ (guards_work (orient (hard n)))
  unfold orient at g
  rw [twice] at g
  have l := minimum_large n (guards (orient (hard n))) (fun c hc => g c
    (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hc)))
  have b := Nat.pow_le_pow_right (by decide : 0 < 2) l
  have t := tree_min fee (guards (orient (hard n))) (orient (hard n))
  unfold payment
  omega

end Basin418

#print axioms Basin418.block_reference
#print axioms Basin418.stripes
#print axioms Basin418.stripe_after
#print axioms Basin418.one_after
#print axioms Basin418.unchanged
#print axioms Basin418.twice
#print axioms Basin418.hard_bill
