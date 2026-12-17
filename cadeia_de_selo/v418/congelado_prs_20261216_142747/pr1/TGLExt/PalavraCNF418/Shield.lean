import TGLExt.PalavraCNF418.Lift
set_option autoImplicit false
namespace Word418
open Exist418 Basin418

def suffixLit (p : Nat × Bool) := (p.1 + 1,p.2)
def shield (f : Formula) : Formula := f.map fun c => (0,true) :: c.map suffixLit

theorem weight_shift (c : Clause) :
    sizeC (c.map suffixLit) = sizeC c + c.length := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    unfold sizeC at *
    simp only [List.map_cons,List.sum_cons,List.length_cons,suffixLit] at *
    omega

theorem weight_shield (f : Formula) :
    unary (shield f) = unary f + (f.map List.length).sum + f.length := by
  induction f with
  | nil => rfl
  | cons c f ih =>
    have cost : sizeC ((0,true)::c.map suffixLit) = 1+sizeC (c.map suffixLit) := rfl
    change unary (((0,true)::c.map suffixLit)::shield f) = _
    rw [mass_cons,cost,weight_shift,ih,mass_cons,List.map_cons,List.sum_cons,List.length_cons]
    omega

theorem twice_input (f : Formula) : unary (shield f) ≤ 2*unary f := by
  have t : (f.map List.length).sum + f.length ≤ unary f := by
    induction f with
    | nil => simp
    | cons c f ih =>
      have b : c.length ≤ sizeC c := len_bound c
      rw [List.map_cons,List.sum_cons,List.length_cons,mass_cons]
      omega
  rw [weight_shield]
  omega

theorem shield_depth (f : Formula) : below (unary f + 1) (shield f) := by
  intro c hc p hp
  obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
  rcases List.mem_cons.mp hp with rfl|t
  · exact Nat.zero_lt_succ _
  · obtain ⟨q,hq,rfl⟩ := List.mem_map.mp t
    exact Nat.succ_lt_succ (bound_index _ _ hd _ hq)

theorem easy (f : Formula) (w : Bits) : checks (shield f) (true::w) = true := by
  apply List.all_eq_true.mpr
  intro c hc
  obtain ⟨d,_,rfl⟩ := List.mem_map.mp hc
  simp

theorem hard (f : Formula) (w : Bits) :
    checks (shield f) (false::w) = true ↔ checks f w = true := by
  simp [checks,shield,List.all_eq_true,List.any_eq_true,suffixLit]

#eval ([[],[[]],[[(0,true)]],[[(0,true)],[(0,false)]]] : List Formula).map fun f =>
  let w := List.replicate (unary f) false
  (unary f,unary (shield f),checks (shield f) (true::w),
   (openZero [] (rawZero 0 (unary f+1) (shield f) [])).bind fun t => t.bind List.head?)
end Word418
#print axioms Word418.weight_shift
#print axioms Word418.weight_shield
#print axioms Word418.twice_input
#print axioms Word418.shield_depth
#print axioms Word418.easy
#print axioms Word418.hard
