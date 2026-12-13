import Mathlib.Computability.TuringMachine.Computable
import Mathlib.Tactic

set_option autoImplicit false

namespace GoalPNP.CertificatePair

open Turing Turing.TM2.Stmt

abbrev publicPair {Γ : Type} (c x : List Γ) : List (Option Γ) :=
  c.map some ++ none :: x.map some

def decodeBit {Γ : Type} [DecidableEq Γ] (bit : Bool → Γ) (a : Γ) : Bool :=
  decide (a = bit true)

theorem reencode_bit {Γ : Type} [DecidableEq Γ] (bit : Bool → Γ) (b : Bool) :
    bit (decodeBit bit (bit b)) = bit b := by
  cases b
  · by_cases h : bit false = bit true <;> simp [decodeBit, h]
  · simp [decodeBit]

private abbrev K := Option Bool
private abbrev Phase := Bool × Bool
private abbrev saveCert : Phase := (false, false)
private abbrev writeCert : Phase := (false, true)
private abbrev saveData : Phase := (true, false)
private abbrev writeData : Phase := (true, true)
private abbrev input : K := none
private abbrev scratch : K := some false
private abbrev output : K := some true
private def Alphabet (Γ : Type) : K → Type
  | none => Option Γ
  | some _ => Γ
private abbrev Reg (Γ : Type) := Option (Option Γ)
private abbrev Stmt (Γ : Type) := TM2.Stmt (Alphabet Γ) Phase (Reg Γ)
private abbrev Config (Γ : Type) := TM2.Cfg (Alphabet Γ) Phase (Reg Γ)

variable {Γ : Type}

private def next (l : Phase) : Stmt Γ := load (fun _ => none) (goto fun _ => l)

/-- Reorders the tagged certificate-first pair to the verifier's input-first format.
The map is applied during the first traversal of the certificate. -/
def machine [Fintype Γ] (sep : Γ) (letter : Γ → Γ) : FinTM2 where
  K := K
  k₀ := input
  k₁ := output
  Γ := Alphabet Γ
  Λ := Phase
  main := saveCert
  σ := Reg Γ
  initialState := none
  Γk₀Fin := inferInstanceAs (Fintype (Option Γ))
  m
    | (false, false) => pop input (fun _ a => a)
        (branch (fun r => r.join.isSome)
          (push scratch (fun r => letter (r.join.getD sep)) (next saveCert)) (next writeCert))
    | (false, true) => pop scratch (fun _ a => a.map some)
        (branch (fun r => r.join.isSome)
          (push output (fun r => r.join.getD sep) (next writeCert))
          (push output (fun _ => sep) (next saveData)))
    | (true, false) => pop input (fun _ a => a)
        (branch (fun r => r.join.isSome)
          (push scratch (fun r => r.join.getD sep) (next saveData)) (next writeData))
    | (true, true) => pop scratch (fun _ a => a.map some)
        (branch (fun r => r.join.isSome)
          (push output (fun r => r.join.getD sep) (next writeData)) halt)

private def cfg (l : Option Phase) (r : List (Option Γ)) (s o : List Γ) : Config Γ :=
  ⟨l, none, fun k => match k with
    | none => r
    | some false => s
    | some true => o⟩

private theorem cfg_ext {q r : Config Γ} (hl : q.l = r.l) (hv : q.var = r.var)
    (hs : ∀ k, q.stk k = r.stk k) : q = r := by
  cases q
  cases r
  congr
  exact funext hs

variable [Fintype Γ] (sep : Γ) (f : Γ → Γ)

private theorem certCell (a : Γ) (r : List (Option Γ)) (s o : List Γ) :
    (machine sep f).step (cfg (some saveCert) (some a :: r) s o) =
      some (cfg (some saveCert) r (f a :: s) o) := by
  apply congrArg some
  apply cfg_ext
  · rfl
  · rfl
  intro k
  rcases k with _ | (_ | _) <;> rfl

private theorem certDelimiter (r : List (Option Γ)) (s o : List Γ) :
    (machine sep f).step (cfg (some saveCert) (none :: r) s o) =
      some (cfg (some writeCert) r s o) := by
  apply congrArg some
  apply cfg_ext
  · rfl
  · rfl
  intro k
  rcases k with _ | (_ | _) <;> rfl

private theorem certWriteCell (a : Γ) (r : List (Option Γ)) (s o : List Γ) :
    (machine sep f).step (cfg (some writeCert) r (a :: s) o) =
      some (cfg (some writeCert) r s (a :: o)) := by
  apply congrArg some
  apply cfg_ext
  · rfl
  · rfl
  intro k
  rcases k with _ | (_ | _) <;> rfl

private theorem certWriteEnd (r : List (Option Γ)) (o : List Γ) :
    (machine sep f).step (cfg (some writeCert) r [] o) =
      some (cfg (some saveData) r [] (sep :: o)) := by
  apply congrArg some
  apply cfg_ext
  · rfl
  · rfl
  intro k
  rcases k with _ | (_ | _) <;> rfl

private theorem dataCell (a : Γ) (r : List (Option Γ)) (s o : List Γ) :
    (machine sep f).step (cfg (some saveData) (some a :: r) s o) =
      some (cfg (some saveData) r (a :: s) o) := by
  apply congrArg some
  apply cfg_ext
  · rfl
  · rfl
  intro k
  rcases k with _ | (_ | _) <;> rfl

private theorem dataEnd (s o : List Γ) :
    (machine sep f).step (cfg (some saveData) [] s o) =
      some (cfg (some writeData) [] s o) := by
  apply congrArg some
  apply cfg_ext
  · rfl
  · rfl
  intro k
  rcases k with _ | (_ | _) <;> rfl

private theorem dataWriteCell (a : Γ) (s o : List Γ) :
    (machine sep f).step (cfg (some writeData) [] (a :: s) o) =
      some (cfg (some writeData) [] s (a :: o)) := by
  apply congrArg some
  apply cfg_ext
  · rfl
  · rfl
  intro k
  rcases k with _ | (_ | _) <;> rfl

private theorem dataWriteEnd (o : List Γ) :
    (machine sep f).step (cfg (some writeData) [] [] o) = some (cfg none [] [] o) := by
  apply congrArg some
  apply cfg_ext
  · rfl
  · rfl
  intro k
  rcases k with _ | (_ | _) <;> rfl

private def tick (q : Option (Config Γ)) : Option (Config Γ) := q.bind (machine sep f).step
private theorem tick_some (c : Config Γ) : tick sep f (some c) = (machine sep f).step c := rfl

private theorem saveCertRun (c : List Γ) (r : List (Option Γ)) (s o : List Γ) :
    (tick sep f)^[c.length + 1] (some (cfg (some saveCert) (c.map some ++ none :: r) s o)) =
      some (cfg (some writeCert) r ((c.map f).reverse ++ s) o) := by
  induction c generalizing s with
  | nil => simp [tick]; exact certDelimiter sep f r s o
  | cons a c ih =>
    rw [List.map_cons, List.cons_append, List.length_cons, Function.iterate_succ_apply,
      tick_some, certCell, ih]
    simp

private theorem writeCertRun (s : List Γ) (r : List (Option Γ)) (o : List Γ) :
    (tick sep f)^[s.length + 1] (some (cfg (some writeCert) r s o)) =
      some (cfg (some saveData) r [] (sep :: (s.reverse ++ o))) := by
  induction s generalizing o with
  | nil => simp [tick]; exact certWriteEnd sep f r o
  | cons a s ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, certWriteCell, ih]
    simp

private theorem saveDataRun (x s o : List Γ) :
    (tick sep f)^[x.length + 1] (some (cfg (some saveData) (x.map some) s o)) =
      some (cfg (some writeData) [] (x.reverse ++ s) o) := by
  induction x generalizing s with
  | nil => simp [tick]; exact dataEnd sep f s o
  | cons a x ih =>
    rw [List.map_cons, List.length_cons, Function.iterate_succ_apply, tick_some, dataCell, ih]
    simp

private theorem writeDataRun (s o : List Γ) :
    (tick sep f)^[s.length + 1] (some (cfg (some writeData) [] s o)) =
      some (cfg none [] [] (s.reverse ++ o)) := by
  induction s generalizing o with
  | nil => simp [tick]; exact dataWriteEnd sep f o
  | cons a s ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, dataWriteCell, ih]
    simp

private theorem enter (w : List (Option Γ)) :
    initList (machine sep f) w = cfg (some saveCert) w [] [] := by
  unfold initList cfg
  congr
  funext k
  rcases k with _ | (_ | _) <;> rfl

private theorem leave (w : List Γ) : haltList (machine sep f) w = cfg none [] [] w := by
  unfold haltList cfg
  congr
  funext k
  rcases k with _ | (_ | _) <;> rfl

def outputs (c x : List Γ) : TM2OutputsInTime (machine sep f)
    (publicPair c x) (some (x ++ sep :: c.map f)) (2 * (publicPair c x).length + 2) := by
  refine ⟨⟨(x.length + 1) + ((x.length + 1) + ((c.length + 1) + (c.length + 1))), ?_⟩, ?_⟩
  · change (tick sep f)^[_] (some (initList (machine sep f) _)) = some (haltList (machine sep f) _)
    rw [enter, leave, Function.iterate_add_apply _ (x.length + 1) _,
      Function.iterate_add_apply _ (x.length + 1) _, Function.iterate_add_apply _ (c.length + 1) _]
    unfold publicPair
    rw [saveCertRun, List.append_nil]
    have wc := writeCertRun sep f (c.map f).reverse (x.map some) []
    simp only [List.length_reverse, List.length_map, List.reverse_reverse, List.append_nil] at wc
    rw [wc, saveDataRun, List.append_nil]
    have wd := writeDataRun sep f x.reverse (sep :: c.map f)
    rw [List.length_reverse, List.reverse_reverse] at wd
    exact wd
  · simp [publicPair]
    omega

noncomputable def conversion :
    TM2ComputableInPolyTime (fun p : List Γ × List Γ => publicPair p.1 p.2) id
      (fun p => p.2 ++ sep :: p.1.map f) where
  tm := machine sep f
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2 * Polynomial.X + 2
  outputsFun := by
    intro q
    change TM2OutputsInTime (machine sep f) ((publicPair q.1 q.2).map id)
      (some ((q.2 ++ sep :: q.1.map f).map id)) _
    simpa using outputs sep f q.1 q.2

end GoalPNP.CertificatePair

#print axioms GoalPNP.CertificatePair.reencode_bit
#print axioms GoalPNP.CertificatePair.outputs
#print axioms GoalPNP.CertificatePair.conversion
