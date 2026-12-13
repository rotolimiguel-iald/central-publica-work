import IgnoreCertificateCore
import CleanClockedOutput

set_option autoImplicit false

namespace GoalPNP.ClockInputLoader

open Turing Turing.TM2.Stmt
open GoalPNP.IgnoreCertificate (Cell Reg Label Code Config banks embed liftCode lift_aux banks_right again)

variable {Γ : Type} [Fintype Γ] (M : FinTM2) (fuel : M.K) (mark : M.Γ fuel)
variable (fallback : Γ) (read : Γ → M.Γ M.k₀)
attribute [local instance] FinTM2.kFin FinTM2.ΛFin FinTM2.σFin

/-- All packed cells are first reversed; the second pass sends each cell to its
own machine stack. The relative order of all data is restored, even if the
unary fuel cells and input cells occur interleaved. -/
def machine : FinTM2 where
  K := Sum Bool M.K
  k₀ := .inl false
  k₁ := .inr M.k₁
  Γ := Cell M (Option Γ)
  Λ := Label M
  main := .inl none
  σ := Reg M (Option Γ)
  initialState := (none, M.initialState)
  m
    | .inr l => liftCode M (Option Γ) (M.m l)
    | .inl none => pop (.inl false) (fun r s => (s, r.2))
        (branch (fun r => r.1.isSome)
          (push (.inl true) (fun r => r.1.getD none) (again M none))
          (again M (some true)))
    | .inl (some _) => pop (.inl true) (fun r s => (s, r.2))
        (branch (fun r => r.1.isSome)
          (branch (fun r => (r.1.getD none).isSome)
            (push (.inr M.k₀) (fun r => read ((r.1.getD none).getD fallback)) (again M (some true)))
            (push (.inr fuel) (fun _ => mark) (again M (some true))))
          (goto fun _ => .inr M.main))

def ticks (w : List (Option Γ)) := (w.filter Option.isNone).length

def contents (f : ℕ) (w : List (M.Γ M.k₀)) : ∀ k, List (M.Γ k) :=
  Function.update (Function.update (fun _ => []) fuel (List.replicate f mark)) M.k₀ w

def entry (f : ℕ) (w : List (M.Γ M.k₀)) : M.Cfg :=
  ⟨some M.main, M.initialState, contents M fuel mark f w⟩

private def stage (p : Option Bool) (raw temp : List (Option Γ))
    (f : ℕ) (w : List (M.Γ M.k₀)) : Config M (Option Γ) :=
  ⟨some (.inl p), (none, M.initialState), banks M raw temp (contents M fuel mark f w)⟩

omit [Fintype Γ] in
private theorem raw_update (a b a' : List (Option Γ)) (s : ∀ k, List (M.Γ k)) :
    Function.update (banks M a b s) (.inl false) a' = banks M a' b s := by
  funext k
  rcases k with t | k
  · cases t <;> rfl
  · rfl

omit [Fintype Γ] in
private theorem temp_update (a b b' : List (Option Γ)) (s : ∀ k, List (M.Γ k)) :
    Function.update (banks M a b s) (.inl true) b' = banks M a b' s := by
  funext k
  rcases k with t | k
  · cases t <;> rfl
  · rfl

private theorem fresh_tick (h : fuel ≠ M.k₀) (f : ℕ) (w : List (M.Γ M.k₀)) :
    Function.update (contents M fuel mark f w) fuel (mark :: contents M fuel mark f w fuel) =
      contents M fuel mark (f+1) w := by
  funext j
  by_cases e : j = fuel
  · subst j
    simp [contents, Function.update_of_ne h, List.replicate_succ]
  · by_cases d : j = M.k₀
    · subst j; simp [contents, Function.update_of_ne e]
    · simp [contents, Function.update_of_ne e, Function.update_of_ne d]

private theorem fresh_data (v : M.Γ M.k₀) (f : ℕ) (w : List (M.Γ M.k₀)) :
    Function.update (contents M fuel mark f w) M.k₀ (v :: contents M fuel mark f w M.k₀) =
      contents M fuel mark f (v :: w) := by
  simp [contents, Function.update_idem]

abbrev step (c : Option (Config M (Option Γ))) : Option (Config M (Option Γ)) :=
  c.bind (machine M fuel mark fallback read).step

private theorem scan (s : Option Γ) (w a : List (Option Γ)) :
    step M fuel mark fallback read (some (stage M fuel mark none (s :: w) a 0 [])) =
      some (stage M fuel mark none w (s :: a) 0 []) := by
  simp [step, machine, stage, again, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [raw_update M, temp_update M]

private theorem scan_end (a : List (Option Γ)) :
    step M fuel mark fallback read (some (stage M fuel mark none [] a 0 [])) =
      some (stage M fuel mark (some true) [] a 0 []) := by
  simp [step, machine, stage, again, FinTM2.step, TM2.step, TM2.stepAux, banks]

private theorem read_mark (h : fuel ≠ M.k₀) (a : List (Option Γ)) (f : ℕ) (w : List (M.Γ M.k₀)) :
    step M fuel mark fallback read (some (stage M fuel mark (some true) [] (none :: a) f w)) =
      some (stage M fuel mark (some true) [] a (f+1) w) := by
  simp [step, machine, stage, again, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [temp_update M, banks_right M, fresh_tick M fuel mark h]

private theorem read_data (x : Γ) (a : List (Option Γ)) (f : ℕ) (w : List (M.Γ M.k₀)) :
    step M fuel mark fallback read (some (stage M fuel mark (some true) [] (some x :: a) f w)) =
      some (stage M fuel mark (some true) [] a f (read x :: w)) := by
  simp [step, machine, stage, again, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [temp_update M, banks_right M, fresh_data M]

private theorem read_end (f : ℕ) (w : List (M.Γ M.k₀)) :
    step M fuel mark fallback read (some (stage M (Γ := Γ) fuel mark (some true) [] [] f w)) =
      some (embed M (Option Γ) (entry M fuel mark f w)) := by
  simp [step, machine, stage, embed, entry, FinTM2.step, TM2.step, TM2.stepAux, banks]

private theorem scan_run (w a : List (Option Γ)) :
    (step M fuel mark fallback read)^[w.length+1] (some (stage M fuel mark none w a 0 [])) =
      some (stage M fuel mark (some true) [] (w.reverse ++ a) 0 []) := by
  induction w generalizing a with
  | nil => exact scan_end M fuel mark fallback read a
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, scan, ih]
    simp

private theorem read_run (h : fuel ≠ M.k₀) (a : List (Option Γ)) (f : ℕ) (w : List (M.Γ M.k₀)) :
    (step M fuel mark fallback read)^[a.length+1]
      (some (stage M fuel mark (some true) [] a f w)) =
      some (embed M (Option Γ)
        (entry M fuel mark (ticks a + f) ((a.filterMap id).reverse.map read ++ w))) := by
  induction a generalizing f w with
  | nil => simp only [List.length_nil, zero_add, Function.iterate_one, ticks, List.filter_nil,
      List.filterMap_nil, List.reverse_nil, List.map_nil, List.nil_append]; exact read_end M fuel mark fallback read f w
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply]
    cases x with
    | none => rw [read_mark M fuel mark fallback read h, ih]; simp [ticks, Nat.add_assoc, Nat.add_comm]
    | some y => rw [read_data, ih]; simp [ticks]

private theorem starts (packed : List (Option Γ)) :
    initList (machine M fuel mark fallback read) packed = stage M fuel mark none packed [] 0 [] := by
  unfold initList stage
  congr
  funext k
  rcases k with t | j
  · cases t <;> rfl
  · by_cases h : j = M.k₀ <;> by_cases e : j = fuel <;> simp [banks, contents, h, e, machine]

/-- An actual TM2 loads any packed word and starts the supplied machine in
exactly two passes plus the two end-of-pass moves. -/
theorem prepared (h : fuel ≠ M.k₀) (packed : List (Option Γ)) :
    (step M fuel mark fallback read)^[2*packed.length+2]
      (some (initList (machine M fuel mark fallback read) packed)) =
      some (embed M (Option Γ)
        (entry M fuel mark (ticks packed) ((packed.filterMap id).map read))) := by
  rw [show 2*packed.length+2 = (packed.length+1)+(packed.length+1) by omega,
    Function.iterate_add_apply, starts, scan_run, List.append_nil]
  have hr := read_run M fuel mark fallback read h packed.reverse 0 []
  simpa [ticks, List.filterMap_reverse, List.filter_reverse] using hr

private theorem embedded_step (c : Option M.Cfg) :
    step M fuel mark fallback read (c.map (embed M (Option Γ))) =
      (c.bind M.step).map (embed M (Option Γ)) := by
  rcases c with _ | ⟨_ | l, v, s⟩
  · rfl
  · rfl
  · exact congrArg some (lift_aux M (M.m l) v s)

private theorem embedded_steps (n : ℕ) (c : Option M.Cfg) :
    (step M fuel mark fallback read)^[n] (c.map (embed M (Option Γ))) =
      ((fun o : Option M.Cfg => o.bind M.step)^[n] c).map (embed M (Option Γ)) := by
  induction n generalizing c with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply, embedded_step, ih, Function.iterate_succ_apply]

private theorem ends (out : List (M.Γ M.k₁)) :
    haltList (machine M fuel mark fallback read) out = embed M (Option Γ) (haltList M out) := by
  unfold haltList embed
  congr
  funext k
  rcases k with t | j
  · cases t <;> rfl
  · by_cases h : j = M.k₁
    · subst j; simp [banks, machine]
    · have ne : (Sum.inr j : Sum Bool M.K) ≠ .inr M.k₁ := fun he => h (Sum.inr.inj he)
      simp [machine, banks, h, ne]

/-- Glue any exact run from the prepared configuration to the loading run,
with a standard input, clean output and the full cost of loading included. -/
def outputs (h : fuel ≠ M.k₀) (packed : List (Option Γ)) (out : List (M.Γ M.k₁)) (t : ℕ)
    (run : ((fun o : Option M.Cfg => o.bind M.step)^[t]
      (some (entry M fuel mark (ticks packed) ((packed.filterMap id).map read)))) =
        some (haltList M out)) :
    TM2OutputsInTime (machine M fuel mark fallback read) packed (some out)
      (2*packed.length+2+t) := by
  refine ⟨⟨t+(2*packed.length+2), ?_⟩, ?_⟩
  swap
  · change t+(2*packed.length+2) ≤ 2*packed.length+2+t
    omega
  change (step M fuel mark fallback read)^[_] (some (initList (machine M fuel mark fallback read) packed)) = some (haltList (machine M fuel mark fallback read) out)
  rw [Function.iterate_add_apply, prepared M fuel mark fallback read h, ends]
  exact (embedded_steps M fuel mark fallback read t
    (some (entry M fuel mark (ticks packed) ((packed.filterMap id).map read)))).trans
      (by rw [run]; rfl)

section Reader

open GoalPNP.CleanClockedOutput (totalMachine loaded clock total_from_loaded)
open CLRS.Chapter34.Turing.CookLevin (maxPushesPerStep)

variable (D : TM2ComputableAux Γ Bool) [DecidableEq D.tm.σ]

omit [Fintype Γ] in
private theorem clock_entry (input : List Γ) (q : ℕ) :
    entry (totalMachine D) (.inl ()) () q (input.map D.inputAlphabet.symm) = loaded D input q := by
  change (⟨_, _, _⟩ : (totalMachine D).Cfg) = ⟨_, _, _⟩
  congr 1
  funext j
  rcases j with ⟨⟩ | i
  · change contents (totalMachine D) (.inl ()) () q _ (.inl ()) = List.replicate q ()
    simp [contents, totalMachine, CleanClockedOutput.machine, clock, ClockedVerifierTM2.machine]
  · change contents (totalMachine D) (.inl ()) () q _ (.inr i) = (initList D.tm _).stk i
    by_cases e : i = D.tm.k₀
    · subst i
      simp [contents, totalMachine, CleanClockedOutput.machine, clock, ClockedVerifierTM2.machine, initList]
    · have ne : (Sum.inr i : Unit ⊕ D.tm.K) ≠ .inr D.tm.k₀ := fun h => e (Sum.inr.inj h)
      simp [contents, totalMachine, CleanClockedOutput.machine, clock, ClockedVerifierTM2.machine, initList, ne, e]

/-- Every packed word receives the verdict of its data with precisely its own number of unary ticks. -/
noncomputable def reader (fallback : Γ) :
    TM2ComputableInPolyTime id (fun b : Bool => [b])
      (fun packed : List (Option Γ) => ClockedVerifierSemantics.runBit D (packed.filterMap id) (ticks packed)) where
  tm := machine (totalMachine D) (.inl ()) () fallback D.inputAlphabet.symm
  inputAlphabet := Equiv.refl _
  outputAlphabet := D.outputAlphabet
  time := 2*Polynomial.X+2+Polynomial.X+3+
    Polynomial.C (Fintype.card (clock D).K) *
      (Polynomial.X + Polynomial.X * Polynomial.C (maxPushesPerStep D.tm))
  outputsFun packed := by
    let input := packed.filterMap id
    let q := ticks packed
    let S := totalMachine D
    let read : Γ → S.Γ S.k₀ := D.inputAlphabet.symm
    let h := total_from_loaded D input q
    let t := Classical.choose h
    have ht := Classical.choose_spec h
    have run := (congrArg (fun cfg : S.Cfg =>
      (fun z : Option S.Cfg => z.bind S.step)^[t] (some cfg)) (clock_entry D input q)).trans ht.2
    let out := outputs S (.inl ()) () fallback read (by intro e; cases e) packed
      [D.outputAlphabet.symm (ClockedVerifierSemantics.runBit D input q)] t run
    change TM2OutputsInTime (machine S (.inl ()) () fallback read) (packed.map id)
      (some [D.outputAlphabet.symm (ClockedVerifierSemantics.runBit D input q)]) _
    rw [List.map_id]
    refine ⟨out.toEvalsTo, out.steps_le_m.trans ?_⟩
    have hf : q ≤ packed.length := List.length_filter_le _ _
    have hi : input.length ≤ packed.length := List.length_filterMap_le id packed
    have hp := Nat.mul_le_mul_right (maxPushesPerStep D.tm) hf
    have hk := Nat.mul_le_mul_left (Fintype.card (clock D).K) (Nat.add_le_add hi hp)
    have ht' : t ≤ q + 3 + Fintype.card (clock D).K * (input.length + q * maxPushesPerStep D.tm) := ht.1
    simp only [id_eq, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X,
      Polynomial.eval_ofNat, Polynomial.eval_C]
    omega

omit [Fintype Γ] in
theorem read_prefix (q : ℕ) (input : List Γ) :
    ClockedVerifierSemantics.runBit D
      ((List.replicate q none ++ input.map some).filterMap id)
      (ticks (List.replicate q none ++ input.map some)) =
      ClockedVerifierSemantics.runBit D input q := by
  have zero : ((input.map some).filter Option.isNone).length = 0 := by induction input <;> simp_all
  simp [ticks, List.filterMap_append, List.filter_append, zero]

end Reader

end GoalPNP.ClockInputLoader

#print axioms GoalPNP.ClockInputLoader.prepared
#print axioms GoalPNP.ClockInputLoader.outputs
#print axioms GoalPNP.ClockInputLoader.reader
#print axioms GoalPNP.ClockInputLoader.read_prefix
