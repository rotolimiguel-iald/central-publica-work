import TGLExt.Existencia418.Narrow
import TGLExt.Existencia418.Link
import TGLExt.Existencia418.Limits.Chain

/- These are the same Lean lists, including literal order and encoding. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Exist418
open TGLExt.AFronteiraNaLinguaClassica

theorem identical_input (n : Nat) : localChain n = Chain418.chain n := rfl

theorem load_cons (c : Clause) (d : DB) :
    loadDB (encode c::d) = loadDB d + c.length + 2 := by
  unfold loadDB support
  simp only [List.length_cons, List.flatMap_cons, List.length_append]
  have e : (encode c).scope.length = c.length := List.length_map _
  have a : (encode c).rows.length = 1 := rfl
  omega

theorem load_edges (n : Nat) (l : List Nat) :
    loadDB (((l.flatMap fun i =>
      [Chain418.edge n i false, Chain418.edge n i true])).map encode) = 10*l.length + 1 := by
  induction l with
  | nil => rfl
  | cons i l ih =>
    rw [List.flatMap_cons, List.cons_append, List.cons_append, List.nil_append,
        List.map_cons, List.map_cons, load_cons, load_cons, ih, List.length_cons]
    have a (s : Bool) : (Chain418.edge n i s).length = 3 := rfl
    rw [a,a]; omega

theorem chain_load (n : Nat) :
    loadDB ((Chain418.chain n).map encode) = 10*n+7 := by
  rw [Chain418.chain,List.map_cons,List.map_cons,load_cons,load_cons,load_edges,
      List.length_range,List.length_singleton,List.length_singleton]

def paidDown (k : Nat) (f : Formula) :=
  let d := f.map encode
  (loadDB d)^2 + bill (down k) d

theorem separation (n : Nat) :
    2^n ≤ (Chain418.stage n (n+1)).toFinset.card ∧
    volume (down (3*n+1)) ((Chain418.chain n).map encode) ≤ 10*n+1 ∧
    paidDown (3*n+1) (Chain418.chain n) ≤ (6*n+4)*(30*n+9)^2 ∧
    (check (down (3*n+1)) ((Chain418.chain n).map encode) = true ↔
      satisfazivel (Chain418.chain n)) := by
  have h := same_chain n
  rw [identical_input] at h
  refine ⟨Chain418.actual_round n, h.2.1, ?_, h.2.2⟩
  have a := chain_load n
  have k := h.2.1
  have u := budget (down (3*n+1)) ((Chain418.chain n).map encode) (30*n+9) (by omega)
  rw [down_length] at u
  have v : loadDB ((Chain418.chain n).map encode) ^ 2 ≤ (30*n+9)^2 :=
    Nat.pow_le_pow_left (by omega) 2
  rw [show 6*n+4 = (2*(3*n+1)+1)+1 by omega, Nat.succ_mul (2*(3*n+1)+1) ((30*n+9)^2), Nat.add_comm _ ((30*n+9)^2)]
  exact Nat.add_le_add v u

end Exist418

#print axioms Exist418.identical_input
#print axioms Exist418.load_cons
#print axioms Exist418.load_edges
#print axioms Exist418.chain_load
#print axioms Exist418.separation
