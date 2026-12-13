import CookLevinMachineBridge
import TM2WordBudget
import Mathlib.Data.List.OfFn

set_option autoImplicit false

namespace GoalPNP.FixedBudgetWitness

open Turing GoalPNP.CookLevinMachineBridge

/-- False padding precedes a true marker. The suffix after that marker is the original word. -/
def unpad : List Bool → List Bool
  | [] => []
  | true :: tail => tail
  | false :: tail => unpad tail

theorem unpad_length (bits : List Bool) : (unpad bits).length ≤ bits.length - 1 := by
  induction bits with
  | nil => simp [unpad]
  | cons head tail ih => cases head <;> simp [unpad]; omega

theorem unpad_marked (k : ℕ) (w : List Bool) :
    unpad (List.replicate k false ++ true :: w) = w := by
  induction k with
  | zero => rfl
  | succ k ih => simpa [List.replicate_succ, unpad] using ih

def pad (n : ℕ) (w : List Bool) := List.replicate (n - w.length) false ++ true :: w

theorem pad_length {n : ℕ} {w : List Bool} (h : w.length ≤ n) : (pad n w).length = n + 1 := by
  simp [pad]
  omega

def choices {n : ℕ} (w : List Bool) (h : w.length ≤ n) : Fin (n + 1) → Bool :=
  fun i => (pad n w).get (i.cast (pad_length h).symm)

def witness {n : ℕ} (v : Fin (n + 1) → Bool) : List Bool := unpad (List.ofFn v)

theorem witness_length {n : ℕ} (v : Fin (n + 1) → Bool) : (witness v).length ≤ n := by
  simpa [witness] using unpad_length (List.ofFn v)

theorem pack_choices {n : ℕ} (w : List Bool) (h : w.length ≤ n) : List.ofFn (choices w h) = pad n w := by
  apply List.ext_getElem
  · simp [pad_length h]
  · intros; rw [List.getElem_ofFn]; rfl

theorem witness_choices {n : ℕ} (w : List Bool) (h : w.length ≤ n) : witness (choices w h) = w :=
  (congrArg unpad (pack_choices w h)).trans (unpad_marked _ _)

/-- The checker sees precisely its original input. The padding and delimiter live solely
in the external Boolean choices and are never passed to the verifier. -/
def raw {Γ : Type} {n : ℕ} (input : List Γ) (sep : Γ) (bit : Bool → Γ)
    (v : Fin (n + 1) → Bool) := input ++ [sep] ++ (witness v).map bit

theorem raw_choices {Γ : Type} {n : ℕ} (input : List Γ) (sep : Γ) (bit : Bool → Γ)
    (w : List Bool) (h : w.length ≤ n) :
    raw input sep bit (choices w h) = input ++ [sep] ++ w.map bit := by
  simp [raw, witness_choices]

theorem fixed_width {Γ : Type} (D : TM2ComputableAux Γ Bool) (p q : Polynomial ℕ)
    (sep : Γ) (bit : Bool → Γ) (input : List Γ) :
    boundedLanguage D p q sep bit input ↔
      ∃ v : Fin (p.eval input.length + 1) → Bool,
        let word := raw input sep bit v
        Nonempty (TM2OutputsInTime D.tm (word.map D.inputAlphabet.invFun)
          (some [D.outputAlphabet.invFun true]) (q.eval word.length)) := by
  constructor
  · rintro ⟨w, hw, run⟩
    exact ⟨choices w hw, by simpa only [raw_choices] using run⟩
  · rintro ⟨v, run⟩
    exact ⟨witness v, witness_length v, run⟩

/-- All witnesses fit this common time horizon. The acceptance test in `fixed_width`
still uses the precise, potentially smaller, budget for its particular raw input. -/
theorem common_time {Γ : Type} (p q : Polynomial ℕ) (sep : Γ) (bit : Bool → Γ)
    (input : List Γ) (v : Fin (p.eval input.length + 1) → Bool) :
    q.eval (raw input sep bit v).length ≤
      (q.comp (Polynomial.X + 1 + p)).eval input.length := by
  rw [Polynomial.eval_comp]
  apply GoalPNP.WordBudget.eval_mono
  have hw := witness_length v
  simp [raw]
  omega

/-- A single-stack TM2 pops each padding cell and the marker. Once the marker has
been read, the witness is already on the output stack with its original order. -/
def machine : FinTM2 where
  K := Unit
  k₀ := ()
  k₁ := ()
  Γ := fun _ => Bool
  Λ := Unit
  main := ()
  σ := Bool
  initialState := false
  m := fun _ => TM2.Stmt.pop () (fun _ x => x == some false)
    (.branch id (.load (fun _ => false) (.goto (fun _ => ()))) .halt)

private def cfg (label : Option Unit) (w : List Bool) : machine.Cfg :=
  ⟨label, false, fun _ => w⟩

private def tick (c : Option machine.Cfg) := c.bind machine.step

private theorem step (x : Bool) (w : List Bool) :
    tick (some (cfg (some ()) (x :: w))) = some (cfg (if x then none else some ()) w) := by
  cases x <;> simp [tick, cfg, machine, FinTM2.step, TM2.step, TM2.stepAux]
  all_goals rfl

private theorem empty_step : tick (some (cfg (some ()) [])) = some (cfg none []) := by
  simp [tick, cfg, machine, FinTM2.step, TM2.step, TM2.stepAux]
  rfl

/-- Number of outer TM2 instructions, including the empty-stack check on malformed all-zero input. -/
def steps : List Bool → ℕ
  | [] | true :: _ => 1
  | false :: tail => steps tail + 1

theorem steps_le (bits : List Bool) : steps bits ≤ bits.length + 1 := by
  induction bits with
  | nil => rfl
  | cons x xs ih => cases x <;> simp [steps]; omega

theorem steps_marked (k : ℕ) (w : List Bool) : steps (List.replicate k false ++ true :: w) = k + 1 := by
  induction k with
  | zero => rfl
  | succ k ih => simp [List.replicate_succ, steps, ih]

private theorem exact_run (bits : List Bool) :
    tick^[steps bits] (some (cfg (some ()) bits)) = some (cfg none (unpad bits)) := by
  induction bits with
  | nil => exact empty_step
  | cons x xs ih =>
    cases x with
    | true => exact step true xs
    | false =>
      rw [steps, Function.iterate_succ_apply, step]
      exact ih

def outputs (bits : List Bool) :
    TM2OutputsInTime machine bits (some (unpad bits)) (bits.length + 1) := by
  refine ⟨⟨steps bits, ?_⟩, steps_le bits⟩
  change tick^[steps bits] (some (initList machine bits)) = some (haltList machine (unpad bits))
  exact exact_run bits

noncomputable def decoder : TM2ComputableInPolyTime id id unpad where
  tm := machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := Polynomial.X + 1
  outputsFun := by
    intro bits
    change TM2OutputsInTime machine (bits.map id) (some ((unpad bits).map id)) _
    simpa using outputs bits

theorem decoder_recovers {n : ℕ} (w : List Bool) (h : w.length ≤ n) :
    Nonempty (TM2OutputsInTime machine (List.ofFn (choices w h)) (some w) (n - w.length + 1)) := by
  refine ⟨⟨⟨n - w.length + 1, ?_⟩, le_rfl⟩⟩
  change tick^[n - w.length + 1] (some (cfg (some ()) (List.ofFn (choices w h)))) = some (cfg none w)
  rw [pack_choices]
  simpa only [pad, steps_marked, unpad_marked] using exact_run (pad n w)

end GoalPNP.FixedBudgetWitness

#print axioms GoalPNP.FixedBudgetWitness.witness_choices
#print axioms GoalPNP.FixedBudgetWitness.raw_choices
#print axioms GoalPNP.FixedBudgetWitness.fixed_width
#print axioms GoalPNP.FixedBudgetWitness.common_time
#print axioms GoalPNP.FixedBudgetWitness.decoder
#print axioms GoalPNP.FixedBudgetWitness.decoder_recovers
