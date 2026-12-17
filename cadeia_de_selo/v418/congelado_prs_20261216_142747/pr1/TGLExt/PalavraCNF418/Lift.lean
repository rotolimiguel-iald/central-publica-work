import TGLExt.PalavraCNF418.Forced
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Word418
open Exist418 Basin418

def readBits (u : Bits) : Word := fun j => u[j]?.getD false

theorem extend (u : Bits) (b : Bool) :
    readBits (u++[b]) = put (readBits u) u.length b := by
  funext j
  by_cases eq : j = u.length
  · subst j
    simp [readBits,put]
  by_cases lt : j < u.length
  · simp only [readBits,put,if_neg eq,List.getElem?_append_left lt]
  · have beyond : (u++[b]).length ≤ j := by simp; omega
    simp only [readBits,put,if_neg eq,List.getElem?_eq_none beyond,
      List.getElem?_eq_none (Nat.le_of_not_lt lt)]

theorem at_leaf (f : Formula) (u : Bits) (h : below u.length f) :
    checks f u = true ↔ model f (readBits u) := by
  simp only [checks,model,List.all_eq_true,litOK,List.any_eq_true,beq_iff_eq]
  constructor
  · intro t c hc
    obtain ⟨p,hp,e⟩ := t c hc
    exact ⟨p,hp,by simp [readBits,e]⟩
  · intro t c hc
    obtain ⟨p,hp,e⟩ := t c hc
    refine ⟨p,hp,?_⟩
    have s := h c hc p hp
    simp [readBits,s] at e
    simp [s,e]

/- Keep the false cofactor residual. It realizes the priority in the PR.
   Even a tied choice is deterministic. -/
def traceZero : Nat → Nat → Formula → Formula × List Formula
  | _, 0, f => (f,[])
  | k, r+1, f =>
    let t := traceZero (k+1) r f
    (advance k t.1,wing k false t.1 :: t.2)

def bitZero (c : Formula) (u : Bits) : Bool := !(valid c (readBits u))

def raiseZero : List Formula → Bits → Bits
  | [], u => u
  | c::s, u => raiseZero s (u++[bitZero c u])

theorem countZero (k r : Nat) (f : Formula) : (traceZero k r f).2.length = r := by
  induction r generalizing k with
  | zero => rfl
  | succ r ih => simp only [traceZero,List.length_cons,ih]

theorem rootZero (k r : Nat) (f : Formula) :
    (traceZero k (r+1) f).1 = (traceZero k r (advance (k+r) f)).1 := by
  induction r generalizing k with
  | zero => rfl
  | succ r ih =>
    change advance k (traceZero (k+1) (r+1) f).1 =
      advance k (traceZero (k+1) r (advance (k+(r+1)) f)).1
    rw [ih,show k+1+r = k+(r+1) by omega]

theorem same_projection (k r : Nat) (f : Formula) :
    (traceZero (2*k) r f).1 = stopAt k r f := by
  induction r generalizing f with
  | zero => rfl
  | succ r ih => rw [rootZero,ih,stopAt]

theorem zero_sender_lower (n : Nat) : 2^n ≤ (traceZero (2*n) n (selectors n)).1.length := by
  rw [same_projection]
  exact sender_lower n

def rawZero (k r : Nat) (f : Formula) (u : Bits) : Bits :=
  let t := traceZero k r f
  if valid t.1 (readBits u) then true :: encList spellF t.2 else [false]

def openZero (u : Bits) : Bits → Option (Option Bits)
  | [false] => some none
  | true::s =>
    match listD readF s with
    | some (rows,[]) => some (some (raiseZero rows u))
    | _ => none
  | _ => none

theorem intactZero (k r : Nat) (f : Formula) (u : Bits) :
    openZero u (rawZero k r f u) =
    some (if valid (traceZero k r f).1 (readBits u)
      then some (raiseZero (traceZero k r f).2 u) else none) := by
  have read (l : List Formula) : listD readF (encList spellF l) = some (l,[]) := by
    simpa using list_ok f_ok l []
  unfold rawZero
  dsimp only
  split <;> simp [openZero,read]

end Word418
#print axioms Word418.extend
#print axioms Word418.at_leaf
#print axioms Word418.countZero
#print axioms Word418.rootZero
#print axioms Word418.same_projection
#print axioms Word418.zero_sender_lower
#print axioms Word418.intactZero
