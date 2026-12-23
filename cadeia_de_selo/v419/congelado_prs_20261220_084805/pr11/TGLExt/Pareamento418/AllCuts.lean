import TGLExt.Pareamento418.Pairing
import TGLExt.Pareamento418.Split
import TGLExt.Residuo418.ActualSteps
set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

open TGLExt.OAlvoDaCota TGLExt.OTracoDaAOrdem

theorem lock_mass (n i : ℕ) (hi : i < n) :
    mass (lockPair n i) ≤ 2*(n*n+4*n+4) := by
  have hb := Nat.mul_le_mul_right n hi.le
  simp [mass,lockPair,codificaClausula,codificaLiteral,tag]
  omega

def envelope (n : ℕ) := n*n*(2*(n*n+4*n+4))+2+n*(2*(n*n+4*n+4))

theorem protected_size (n : ℕ) : size (protectedNet n) ≤ envelope n := by
  have a := network_bound n
  rw [size_mass] at a
  have b := range_mass n (2*(n*n+4*n+4)) (lockPair n) (lock_mass n)
  have add (x y : Fm) : mass (x++y) = mass x + mass y := by
    simp [mass,List.flatMap_append]
  rw [size_mass,protectedNet,add,envelope]
  omega

theorem every_order (t : ℕ) (ht : 0 < t) (e : ℕ ≃ ℕ) :
    let f := renameAll e (protectedNet (2*t))
    satisfazivel f ∧ ∃ k, k < hit f ∧ k < size f ∧
      2^t ≤ (camada f k).length ∧
      2*2^t ≤ (PaidCut418.solve f).2 ∧ 2*2^t ≤ ledger f (hit f) := by
  intro f
  obtain ⟨k,a,b,ha,hb,hl,hr⟩ := split_order t ht e
  let l := leftPart (2*t) k e a b
  let r := rightPart (2*t) k e a b
  have len : ∀ x, (l x).length = k := fun _ => chunk_len _ _ _
  have h : ∀ x y, verificaNaFita f (l x ++ r y) = true ↔ x = y :=
    exact_pair _ _ _ _ _ ha hb hl hr
  have sat : satisfazivel f := ⟨l (fun _ => true) ++ r (fun _ => true),(h _ _).mpr rfl⟩
  have ac : decideSAT f = true := by
    simp only [decideSAT,decide_eq_true_eq]
    exact sat
  have hv := at_hit f
  rw [ac] at hv
  obtain ⟨w,hw,ok⟩ := (yes_iff _ _).mp hv
  obtain ⟨bi,be⟩ := hr ⟨0,ht⟩
  have hs := cannot_finish _ _ _ ok _ bi
  rw [hw] at hs
  have kt : k < hit f := lt_of_le_of_lt be hs
  have kl := lt_of_lt_of_le kt (hit_le f (size f) (enough_bits f))
  have big := crossing f k l r len h
  have cost := pays_crossing f k kl l r len h
  have card : Fintype.card (Fin t → Bool) = 2^t := by simp [Fintype.card_fun]
  rw [card] at big cost
  exact ⟨sat,k,kt,kl,big,cost,(Nat.mul_le_mul_left 2 big).trans (ledger_lower f k _ kt.le)⟩

theorem pr_wall (t : ℕ) (ht : 0 < t) (n : ℕ) :
    ParedeEmTodaOrdem n (protectedNet (2*t)) (2^t) := by
  intro e _
  obtain ⟨_,k,_,_,big,_,_⟩ := every_order t ht e
  exact ⟨k,big⟩

open Polynomial
noncomputable def polySize : Polynomial ℕ :=
  let n := C 2*X
  n*n*(C 2*(n*n+C 4*n+C 4))+C 2+n*(C 2*(n*n+C 4*n+C 4))

theorem poly_size_eval (t : ℕ) : polySize.eval t = envelope (2*t) := by
  simp [polySize,envelope]

theorem monotone_cost (p : Polynomial ℕ) (i j : ℕ) (le : i ≤ j) :
    p.eval i ≤ p.eval j := by
  induction p using Polynomial.induction_on' with
  | add p q ih ih' => rw [eval_add,eval_add];exact Nat.add_le_add ih ih'
  | monomial k a =>
    rw [eval_monomial,eval_monomial]
    exact Nat.mul_le_mul_left a (Nat.pow_le_pow_left le k)

theorem exceeds (p : Polynomial ℕ) :
    ∃ t : ℕ, 0 < t ∧ p.eval (size (protectedNet (2*t))) < 2^t := by
  obtain ⟨m,h⟩ := ActualSteps418.polynomial_loses (p.comp polySize)
  have g := h (m+1) (by omega)
  rw [eval_comp,poly_size_eval] at g
  exact ⟨m+1,by omega,lt_of_le_of_lt (monotone_cost p _ _ (protected_size _)) g⟩

theorem no_order : ¬ AlvoEmAlgumaOrdem := by
  rintro ⟨c,h⟩
  obtain ⟨t,ht,bound⟩ := exceeds ((X+1)^c)
  rw [eval_pow,eval_add,eval_X,eval_one] at bound
  obtain ⟨e,he⟩ := h (protectedNet (2*t))
  obtain ⟨_,k,_,le,big,_,_⟩ := every_order t ht e
  exact (Nat.not_le.mpr bound) (big.trans (he k le.le))

theorem clock_obstruction (p : Polynomial ℕ) :
    ∃ g : Fm, ∀ e : ℕ ≃ ℕ, let f := renameAll e g
      satisfazivel f ∧ p.eval (size g) < ledger f (hit f) ∧
      p.eval (size g) < (PaidCut418.solve f).2 := by
  obtain ⟨t,ht,bound⟩ := exceeds p
  refine ⟨protectedNet (2*t),?_⟩
  intro e f
  obtain ⟨sat,k,_,_,_,a,b⟩ := every_order t ht e
  have low : p.eval (size (protectedNet (2*t))) < 2*2^t := by omega
  exact ⟨sat,lt_of_lt_of_le low b,lt_of_lt_of_le low a⟩

end Pair418
#print axioms Pair418.lock_mass
#print axioms Pair418.protected_size
#print axioms Pair418.every_order
#print axioms Pair418.pr_wall
#print axioms Pair418.poly_size_eval
#print axioms Pair418.monotone_cost
#print axioms Pair418.exceeds
#print axioms Pair418.no_order
#print axioms Pair418.clock_obstruction
