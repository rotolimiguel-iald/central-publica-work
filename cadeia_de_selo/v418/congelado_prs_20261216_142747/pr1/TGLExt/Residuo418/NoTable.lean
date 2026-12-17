import TGLExt.Residuo418.Fee
import TGLExt.Existencia418.Route
/- Guarded conjugation. Only binary instances go to the deduplicated PR.
   The binary reserve counts ordered candidate resolvents, not TM2 steps. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Basin418
open Exist418 TGLExt.AFronteiraNaLinguaClassica

def readName (f : Formula) := tree smallRead (guards f) f
def reserveName (f : Formula) := payment binaryReserve f

theorem binary_leaf : exactLeaf smallRead := by
  intro f h
  have a := route_correct f
  rw [route,if_pos ((is_binary _).mpr h)] at a
  exact a

theorem reads_all (f : Formula) : readName f = true ↔ satisfazivel f :=
  total _ binary_leaf f

theorem charge_mono (m n : Nat) (h : m ≤ n) : binaryReserve m ≤ binaryReserve n := by
  have e : catalog m ≤ catalog n := by
    unfold catalog
    exact Nat.add_le_add h (Nat.pow_le_pow_left (by omega) _)
  exact Nat.mul_le_mul (Nat.add_le_add_right e 1) (Nat.mul_le_mul h (Nat.mul_le_mul e e))

theorem any_cover (f : Formula) (h : List Nat) (ok : low h f) :
    reserveName f ≤ bound (unary f) (binaryReserve (unary f)) (2^(3*h.length)) :=
  paid _ _ f (fun _ u => charge_mono _ _ u) h ok

theorem logarithmic_cover (f : Formula) (a : Nat) (h : List Nat) (ok : low h f)
    (small : 2^h.length ≤ (unary f+1)^a) :
    reserveName f ≤ bound (unary f) (binaryReserve (unary f)) (((unary f+1)^a)^3) :=
  log_paid _ _ _ f (fun _ u => charge_mono _ _ u) h ok small

theorem one_port (f : Formula) (i : Nat) (h : low [i] f) :
    (guards f).length ≤ 3 ∧
    reserveName f ≤ bound (unary f) (binaryReserve (unary f)) 8 :=
  ⟨near_optimal f [i] h,any_cover _ [i] h⟩

theorem port_dense (n : Nat) : low [n] (triples n) := by
  intro c hc
  obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
  have q := triples_width n (mark n l) (List.mem_map.mpr ⟨l,hl,rfl⟩)
  have a : cut [n] (mark n l) = cut [n] l := by
    simp [cut,mark]
  rw [a]
  unfold mark at q
  rw [List.length_cons] at q
  exact (List.length_filter_le _ _).trans (by omega)

theorem old_wall_removed (n : Nat) (hn : 2 ≤ n) :
    (readName (triples n) = true ↔ satisfazivel (triples n)) ∧
    2^(n-1) ≤ routeCharge (triples n) ∧ (guards (triples n)).length ≤ 3 ∧
    reserveName (triples n) ≤ bound (unary (triples n)) (binaryReserve (unary (triples n))) 8 :=
  ⟨reads_all _,(explicit_counterfamily n hn).2.2.2,one_port _ n (port_dense n)⟩

end Basin418

#print axioms Basin418.binary_leaf
#print axioms Basin418.reads_all
#print axioms Basin418.charge_mono
#print axioms Basin418.any_cover
#print axioms Basin418.logarithmic_cover
#print axioms Basin418.one_port
#print axioms Basin418.port_dense
#print axioms Basin418.old_wall_removed
