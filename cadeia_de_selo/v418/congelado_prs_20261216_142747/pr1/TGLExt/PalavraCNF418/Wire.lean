import TGLExt.PalavraCNF418.Delivery
/- Actual bits for SAT. The pivot indices are implicit in the order.
   A zero at the front encodes failure without post data. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Word418
open Exist418

abbrev Bits := List Bool
abbrev Decoder (α : Type) := Bits → Option (α × Bits)
def roundtrip {α : Type} (e : α → Bits) (d : Decoder α) :=
  ∀ x t, d (e x ++ t) = some (x,t)

def numeral : Nat → Bits
  | 0 => [false]
  | i+1 => true :: numeral i

def number : Decoder Nat
  | [] => none
  | false::t => some (0,t)
  | true::t => (number t).map (fun p => (p.1+1,p.2))

theorem number_ok : roundtrip numeral number := by
  intro x t
  induction x with
  | zero => rfl
  | succ i ih => simp [numeral,number,ih]

def encList {α : Type} (e : α → Bits) : List α → Bits
  | [] => [false]
  | x::l => true :: (e x ++ encList e l)

def parse {α : Type} (d : Decoder α) : Nat → Decoder (List α)
  | 0, _ => none
  | _+1, [] => none
  | _+1, false::t => some ([],t)
  | n+1, true::t => do
    let (x,u) ← d t
    let (xs,r) ← parse d n u
    return (x::xs,r)

def listD {α : Type} (d : Decoder α) : Decoder (List α) := fun t => parse d t.length t

theorem parse_ok {α : Type} {e : α → Bits} {d : Decoder α} (a : roundtrip e d)
    (l : List α) (t : Bits) (n : Nat) (h : l.length < n) :
    parse d n (encList e l ++ t) = some (l,t) := by
  induction l generalizing n with
  | nil => cases n with
    | zero => omega
    | succ n => rfl
  | cons x l ih =>
    cases n with
    | zero => omega
    | succ n =>
      rw [List.length_cons] at h
      simp [encList,parse,List.append_assoc,a x _,ih n (by omega)]

theorem list_ok {α : Type} {e : α → Bits} {d : Decoder α} (a : roundtrip e d) :
    roundtrip (encList e) (listD d) := by
  intro l t
  apply parse_ok a
  rw [List.length_append]
  induction l with
  | nil => simp [encList]; omega
  | cons x l ih =>
    simp only [encList,List.length_cons,List.length_append]
    omega

def literal (p : Nat × Bool) : Bits := p.2 :: numeral p.1
def literalD : Decoder (Nat × Bool)
  | [] => none
  | b::t => (number t).map fun p => ((p.1,b),p.2)

theorem literal_ok : roundtrip literal literalD := by
  rintro ⟨i,b⟩ t
  simp [literal,literalD,number_ok i t]

def spellF : Formula → Bits := encList (encList literal)
def readF : Decoder Formula := listD (listD literalD)

theorem f_ok : roundtrip spellF readF := list_ok (list_ok literal_ok)

abbrev Record := Bool × Formula
def key (r : Frame) : Record := (r.preferred,r.tails)
def letter (p : Record) := p.1 :: spellF p.2
def letterD : Decoder Record
  | [] => none
  | b::t => (readF t).map fun p => ((b,p.1),p.2)

theorem letter_ok : roundtrip letter letterD := by
  rintro ⟨b,f⟩ t
  simp [letter,letterD,f_ok f t]

def reindex : List Record → List Frame
  | [] => []
  | (b,f)::t => ⟨t.length,b,f⟩ :: reindex t

theorem recover_posts (n : Nat) (f : Formula) :
    reindex ((send n f).2.map key) = (send n f).2 := by
  induction n generalizing f with
  | zero => rfl
  | succ k ih =>
    simp only [send,List.map_cons,key,reindex,List.length_map,frames]
    change Frame.mk k _ _ :: reindex (List.map key _) = _
    rw [ih]
    rfl

def packet (p : Bool × List Frame) : Bits :=
  if p.1 then true :: encList letter (p.2.map key) else [false]

def readPacket : Bits → Option (Option Bits)
  | [false] => some none
  | true::t =>
    match listD letterD t with
    | some (rs,[]) => some (receive (true,reindex rs))
    | _ => none
  | _ => none

theorem wire_ok (n : Nat) (f : Formula) :
    readPacket (packet (send n f)) = some (receive (send n f)) := by
  have d (k : List Record) : listD letterD (encList letter k) = some (k,[]) := by
    simpa using (list_ok letter_ok) k []
  unfold packet
  cases e : (send n f).1
  · simp [readPacket,receive,e]
  · simp only [if_true,readPacket,d,recover_posts]
    simp [receive,e]

theorem verified (f : Formula) :
    let t := packet (send (unary f) f)
    (readPacket t = some none ↔ ¬ finiteSAT f) ∧
    ∀ w, readPacket t = some (some w) → w.length = unary f ∧ checks f w = true := by
  simp only [wire_ok,Option.some.injEq]
  exact all_cnf f

end Word418

#print axioms Word418.number_ok
#print axioms Word418.parse_ok
#print axioms Word418.list_ok
#print axioms Word418.literal_ok
#print axioms Word418.f_ok
#print axioms Word418.letter_ok
#print axioms Word418.recover_posts
#print axioms Word418.wire_ok
#print axioms Word418.verified
