import TGLExt.Existencia418.Three
import TGLExt.Existencia418.Link
import TGLExt.Existencia418.Multiplicity
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace Exist418
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoDaJanela
open TGLExt.OPrazoDoFecho TGLExt.OFechoTruncado

def binary (f : Formula) := f.all (fun c => decide (c.length ≤ 2))

theorem is_binary (f : Formula) : binary f = true ↔ ∀ c ∈ f, c.length ≤ 2 := by
  simp [binary]

def smallRead (f : Formula) : Bool :=
  let m := unary f
  decide ([] ∉ Maximum418.uniqueRun 2 m f (prazo 2 m f))

def route (f : Formula) := if binary f then smallRead f else readBoth f

theorem route_correct (f : Formula) : route f = true ↔ satisfazivel f := by
  unfold route
  split
  · rename_i h
    classical
    have a := Maximum418.unique_binary (unary f) f (bound_index f) ((is_binary f).mp h)
    simp only [smallRead,decide_eq_true_eq]
    exact (not_congr a).trans (not_not)
  · exact both_exact f

def catalog (m : Nat) := m + (2*m+1)^2
def binaryReserve (m : Nat) := (catalog m+1) * (m*(catalog m*catalog m))

theorem binary_work (f : Formula) (t : Nat) :
    prazo 2 (unary f) f ≤ catalog (unary f)+1 ∧
    (resolventes (unary f) (Maximum418.uniqueRun 2 (unary f) f t)).length ≤
      unary f * (catalog (unary f)*catalog (unary f)) := by
  have a := fit f
  have h : f.length + (2*unary f+1)^2 ≤ catalog (unary f) := by unfold catalog; omega
  refine ⟨Nat.add_le_add_right h 1,?_⟩
  exact Nat.le_trans (Maximum418.one_round_bound 2 (unary f) f (bound_index f) t)
    (Nat.mul_le_mul_left _ (Nat.mul_le_mul h h))

/- Units depend on the branch. Only candidates in the binary branch.
   No equivalence to transitions of the tape machine is used. -/
def routeCharge (f : Formula) := (unary f+1)^2 +
  if binary f then binaryReserve (unary f) else pairedCost f

theorem binary_polynomial (f : Formula) (h : ∀ c ∈ f, c.length ≤ 2) :
    routeCharge f = (unary f+1)^2 + binaryReserve (unary f) := by
  rw [routeCharge,if_pos ((is_binary f).mpr h)]

theorem route_window (w a : Nat) (f : Formula) (h : ∀ c ∈ f, janelaC w c)
    (hw : 2^(w-1) ≤ (unary f+1)^a) :
    routeCharge f ≤ (unary f+1)^2 + binaryReserve (unary f) +
      pairedPoly (unary f) (unary f * (unary f+1)^a) := by
  have u := paired_window w a f h hw
  unfold routeCharge
  split <;> omega

theorem explicit_counterfamily (n : Nat) (h : 2 ≤ n) :
    (∀ c ∈ triples n, c.length = 3) ∧
    unary (triples n) ≤ n*n*(3*n+2) ∧
    route (triples n) = true ∧
    2^(n-1) ≤ routeCharge (triples n) := by
  have g := triples_obstruction n h
  have neg : ¬binary (triples n) = true := by
    intro e
    obtain ⟨c,hc,gt⟩ := g.1
    exact Nat.not_le_of_lt gt ((is_binary _).mp e c hc)
  refine ⟨triples_width n,triples_size n,(route_correct _).mpr (triples_sat n),?_⟩
  rw [routeCharge,if_neg neg]
  exact Nat.le_trans g.2 (Nat.le_add_left _ _)

end Exist418

#print axioms Exist418.is_binary
#print axioms Exist418.route_correct
#print axioms Exist418.binary_work
#print axioms Exist418.binary_polynomial
#print axioms Exist418.route_window
#print axioms Exist418.explicit_counterfamily
