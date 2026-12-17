import TGLExt.Residuo418.Cases
import TGLExt.Residuo418.NoTable

/- Cost is a structural reserve: full scans, binary candidates and both
   children. No conversion of these units into TM2 steps is assumed. -/
set_option autoImplicit false
set_option maxHeartbeats 2200000
namespace Basin418
open Exist418 TGLExt.AFronteiraNaLinguaClassica

def core (f : Formula) := peeled (orient f)
def decideName (f : Formula) := readName (core f)
def preparation (m : Nat) := 2*(m+1)*scan m
def fullBill (f : Formula) := preparation (unary f) + reserveName (core f)
def cap (m leaves : Nat) := preparation m + bound m (binaryReserve m) leaves

theorem core_iff (f : Formula) : finiteSAT (core f) ↔ finiteSAT f :=
  (cut_exact _ _ _).trans (painted_name _ f)

theorem correct (f : Formula) : decideName f = true ↔ satisfazivel f :=
  (total _ binary_leaf _).trans (core_iff f)

theorem stable_cost (v : Word) (f : Formula) :
    core (recolor v f) = core f ∧ decideName (recolor v f) = decideName f ∧
    fullBill (recolor v f) = fullBill f := by
  simp only [decideName,fullBill,core,orient_invariant,colors_size,and_self]

theorem core_size (f : Formula) : unary (core f) ≤ unary f :=
  Nat.le_trans (cut_cost _ _ _) (Nat.le_of_eq (colors_size _ f))

theorem inherit_cover (f : Formula) (h : List Nat) (a : low h f) : low h (core f) :=
  fun c hc => colors_low (reference f) _ _ a c (cut_subset _ _ _ hc)

theorem bounded (f : Formula) (h : List Nat) (a : low h (core f)) (t : Nat)
    (small : 2^(3*h.length) ≤ t) : fullBill f ≤ cap (unary f) t := by
  have u := core_size f
  have b := any_cover _ h a
  have s : scan (unary (core f)) ≤ scan (unary f) := by unfold scan; omega
  have d := Nat.add_le_add u (Nat.mul_le_mul u s)
  have e := Nat.mul_le_mul small (Nat.add_le_add (charge_mono _ _ u) s)
  exact Nat.add_le_add_left (Nat.le_trans b (Nat.add_le_add d e)) _

theorem polynomial_window (f : Formula) (a : Nat) (h : List Nat) (ok : low h (core f))
    (small : 2^h.length ≤ (unary f+1)^a) :
    fullBill f ≤ cap (unary f) (((unary f+1)^a)^3) := by
  apply bounded _ h ok
  rw [Nat.mul_comm 3, Nat.pow_mul]
  exact Nat.pow_le_pow_left small _

theorem stripe_payment (f : Formula) (k : Nat) (h : k ≤ unary f)
    (a : (orient f).all (safe k stripe) = true) :
    fullBill f ≤ cap (unary f) 1 := by
  have w : k < unary (orient f) + 1 := by
    unfold orient; rw [colors_size]; omega
  exact bounded f [] (finds_cut stripe _ _ k w a) 1 (by decide)

theorem dense_payment (n : Nat) : fullBill (triples n) ≤ cap (unary (triples n)) 8 :=
  bounded _ [n] (inherit_cover _ _ (port_dense n)) 8 (Nat.le_refl 8)

theorem twins (n : Nat) :
    fullBill (mirrored n) = fullBill (difficult (n+1)) ∧
    fullBill (difficult (n+1)) ≤ cap (unary (difficult (n+1))) 1 := by
  constructor
  · simp only [fullBill,core,mirrored,orient_flip,same_size]
  · exact bounded _ [] (one_after _) 1 (Nat.le_refl 1)

theorem remaining (n : Nat) :
    unary (hard n) = 9*n*n+17*n+36 ∧ decideName (hard n) = false ∧
    2^n ≤ fullBill (hard n) + 1 := by
  obtain ⟨u,b,h⟩ := hard_bill n binaryReserve
  refine ⟨u,?_,?_⟩
  · cases e : decideName (hard n) with
    | false => rfl
    | true => exact False.elim (b ((correct _).mp e))
  · unfold fullBill reserveName core
    omega

end Basin418

#print axioms Basin418.core_iff
#print axioms Basin418.correct
#print axioms Basin418.stable_cost
#print axioms Basin418.core_size
#print axioms Basin418.inherit_cover
#print axioms Basin418.bounded
#print axioms Basin418.polynomial_window
#print axioms Basin418.stripe_payment
#print axioms Basin418.dense_payment
#print axioms Basin418.twins
#print axioms Basin418.remaining
