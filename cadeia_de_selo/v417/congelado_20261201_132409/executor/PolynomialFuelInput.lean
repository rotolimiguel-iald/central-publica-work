import CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.ExactPolynomialClock

set_option autoImplicit false

namespace GoalPNP.PolynomialFuelInput

open CLRS.Chapter34.Turing.PolyBuilder
open Turing Turing.TM2Comp

/-- Tape consumed by the clocked verifier's loader. The marks count outer steps. -/
def pack {Γ : Type} (q : Polynomial ℕ) (input : List Γ) : List (Option Γ) :=
  List.replicate (q.eval input.length) none ++ input.map some

private theorem copies {A B : Type} (xs : List A) (accept : A → Bool) (row : List B) :
    (xs.flatMap fun x => if accept x then row else []) =
      (List.replicate (xs.filter accept).length row).flatten := by
  induction xs with
  | nil => simp
  | cons x xs ih => cases hx : accept x <;> simp [hx, ih, List.replicate_succ]

/-- Read the first leaf only when all the leaves to its right are sentinels. -/
private def payload {Γ : Type} : (d : ℕ) → TuplePower d (Option Γ) → List Γ
  | 0, a => a.toList
  | d + 1, (a, b) => if tuplePrefixMatches d 0 b then payload d a else []

private theorem recover {Γ : Type} (d : ℕ) (input : List Γ) :
    (tuplePower d (sentinelInput input)).flatMap (payload d) = input := by
  induction d with
  | zero =>
    induction input with
    | nil => rfl
    | cons a tail ih =>
      change a :: ((sentinelInput tail).flatMap (payload 0)) = a :: tail
      exact congrArg (List.cons a) ih
  | succ d ih =>
    let ts := tuplePower d (sentinelInput input)
    have single : (ts.filter (tuplePrefixMatches d 0)).length = 1 := by
      simpa [ts] using tuplePrefixMatches_count d 0 input (Nat.zero_le _)
    have row (a : TuplePower d (Option Γ)) :
        (ts.flatMap fun b => if tuplePrefixMatches d 0 b then payload d a else []) =
          payload d a := by
      rw [copies, single]
      simp
    change ((nestedLoopOutput (tuplePairBody _) ts).flatMap (payload (d+1))) = _
    simpa [nestedLoopOutput, tuplePairBody, List.flatMap_assoc, payload, row] using ih

private def emit {A B : Type} (left right : A → List B) :
    Option A × Option A → List B
  | (some a, none) => left a
  | (none, some a) => right a
  | _ => []

private def twoPass {A B : Type} (left right : A → List B) :
    LoopBody (Option A × Option A) B where
  emit := emit left right
  cost p := (emit left right p).length
  emit_length_le_cost _ := le_rfl

private theorem twoPass_eq {A B : Type} (left right : A → List B) (xs : List A) :
    nestedLoopOutput (twoPass left right) (sentinelInput xs) =
      xs.flatMap left ++ xs.flatMap right := by
  have skip : (xs.flatMap fun _ => ([] : List B)) = [] := by
    induction xs <;> simp_all
  simp [nestedLoopOutput, twoPass, sentinelInput, List.flatMap_map, emit, skip]

/-- The same finite tuple stream serves twice: once for the exact polynomial clock
and once for the original symbols. No input word is held in a finite register. -/
noncomputable def writer (Γ : Type) [Fintype Γ] (q : Polynomial ℕ) :
    TM2ComputableInPolyTime id id (@pack Γ q) := by
  classical
  let d := q.natDegree
  letI : Fintype (TuplePower d (Option Γ)) := tuplePowerFintype d
  let left (a : TuplePower d (Option Γ)) :=
    ((exactPolynomialBody (Γ := Γ) q).emit a).map (fun _ => (none : Option Γ))
  let right (a : TuplePower d (Option Γ)) := (payload d a).map some
  let tuples := Classical.choice (TM2ComputableInPolyTime.comp_scratch
    (sentinelInput_computableInPolyTime Γ) (tuplePower_computableInPolyTime (Γ := Option Γ) d))
  let tagged := Classical.choice (TM2ComputableInPolyTime.comp_scratch tuples
    (sentinelInput_computableInPolyTime (TuplePower d (Option Γ))))
  let machine := Classical.choice (TM2ComputableInPolyTime.comp_scratch tagged
    (nestedLoop_computableInPolyTime (twoPass left right)))
  refine { machine with outputsFun := ?_ }
  intro input
  have out := machine.outputsFun input
  let ts := tuplePower d (sentinelInput input)
  have clock : ts.flatMap left = List.replicate (q.eval input.length) none := by
    have e : ((exactPolynomialClock q input).map (fun _ => (none : Option Γ))) =
        List.replicate (q.eval input.length) none := by
      simp [List.map_const', exactPolynomialClock_length]
    simpa [exactPolynomialClock, List.map_flatMap, ts, d, left] using e
  have data : ts.flatMap right = input.map some := by
    simpa [ts, right, List.map_flatMap] using congrArg (List.map some) (recover d input)
  have eq := (twoPass_eq left right ts).trans (congrArg₂ List.append clock data)
  change nestedLoopOutput (twoPass left right)
    (sentinelInput (tuplePower d (sentinelInput input))) = pack q input at eq
  change TM2OutputsInTime machine.tm (input.map machine.inputAlphabet.invFun)
    (some ((pack q input).map machine.outputAlphabet.invFun)) (machine.time.eval input.length)
  rw [← eq]
  exact out

end GoalPNP.PolynomialFuelInput

#print axioms GoalPNP.PolynomialFuelInput.writer
