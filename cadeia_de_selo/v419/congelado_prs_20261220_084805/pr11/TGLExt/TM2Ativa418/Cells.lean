import TGLExt.ODecisorExaustivo
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

abbrev Lit := ℕ × Bool
abbrev Raw := List (List Lit)
inductive Slot where
  | blank | pos | neg | lo | hi
  deriving DecidableEq, Fintype
open Slot

def value : Slot → Bool
  | pos | hi => true
  | _ => false

def reset : Slot → Slot
  | hi => lo
  | x => x

def mark : Slot → Bool → Slot
  | blank, true => pos
  | blank, false => neg
  | pos, true => pos
  | neg, false => neg
  | _, _ => lo

def adjust : List Slot → Lit → List Slot
  | [], _ => []
  | x::xs, (0,b) => mark x b :: xs
  | x::xs, (i+1,b) => x :: adjust xs (i,b)

def table (F : Raw) :=
  F.flatten.foldr (fun p d => adjust d p) (List.replicate (codificaSoFormula F).length blank)

def count : List Slot → ℕ
  | [] => 0
  | lo :: t | hi :: t => 1 + count t
  | _ :: t => count t

def rank : List Slot → ℕ
  | [] => 0
  | lo :: t => 2 * rank t
  | hi :: t => 1 + 2*rank t
  | _ :: t => rank t

theorem rank_lt (d : List Slot) : rank d < 2 ^ count d := by
  induction d with
  | nil => decide
  | cons b d ih =>
    cases b <;> simp only [rank,count,pow_add,pow_one] <;> omega

theorem count_reset (d : List Slot) : count (d.map reset) = count d := by
  induction d with
  | nil => rfl
  | cons b d ih => cases b <;> simp [count,reset,ih]

theorem rank_id (u v : List Slot) (hm : u.map reset = v.map reset)
    (hv : rank u = rank v) : u = v := by
  induction u generalizing v with
  | nil => simpa using hm.symm
  | cons a u ih =>
    cases v with
    | nil => simp at hm
    | cons b v =>
      obtain ⟨head,tail⟩ := List.cons.inj hm
      cases a <;> cases b <;> simp [reset] at head <;>
        simp only [rank] at hv <;> first | omega | exact congrArg _ (ih v tail (by omega))

theorem adjust_length (d : List Slot) (p : Lit) : (adjust d p).length = d.length := by
  induction d generalizing p with
  | nil => rfl
  | cons a d ih =>
    rcases p with ⟨_ | i,b⟩
    · rfl
    · simp [adjust,ih]

theorem table_length (F : Raw) : (table F).length = (codificaSoFormula F).length := by
  unfold table
  induction F.flatten with
  | nil => simp
  | cons p ps ih => rw [List.foldr_cons,adjust_length,ih]

end Active418

#print axioms Active418.rank_lt
#print axioms Active418.count_reset
#print axioms Active418.rank_id
#print axioms Active418.adjust_length
#print axioms Active418.table_length
