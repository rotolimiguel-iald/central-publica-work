import TGLExt.APonteAoTM2

set_option autoImplicit false

namespace GoalPNP.UnaryCNFWriter

open Turing Turing.TM2.Stmt TGLExt.APonteAoTM2

variable {γ : Type} [Fintype γ] (convert : γ → Option Simbolo)

private def Alphabet (γ : Type) : Option Bool → Type
  | none => γ
  | some _ => Simbolo

private abbrev State (γ : Type) := Option γ × Option Simbolo
private abbrev Stmt (γ : Type) := TM2.Stmt (Alphabet γ) Bool (State γ)
private def next (phase : Bool) : Stmt γ := load (fun _ => (none, none)) (goto fun _ => phase)

/-- Three stacks: consume the source word, collect retained symbols, restore in output order. -/
def machine : FinTM2 where
  K := Option Bool
  k₀ := none
  k₁ := some true
  Γ := Alphabet γ
  Γk₀Fin := inferInstanceAs (Fintype γ)
  Λ := Bool
  main := false
  σ := State γ
  initialState := (none, none)
  m
    | false => pop none (fun _ x => (x, x.bind convert))
        (branch (fun s => s.1.isSome)
          (branch (fun s => s.2.isSome)
            (push (some false) (fun s => s.2.getD .fimF) (next false)) (next false))
          (push (some true) (fun _ => Simbolo.fimF)
            (push (some true) (fun _ => Simbolo.fimC) (next true))))
    | true => pop (some false) (fun _ x => (none, x))
        (branch (fun s => s.2.isSome)
          (push (some true) (fun s => s.2.getD .fimF) (next true))
          (push (some true) (fun _ => Simbolo.litT) (load (fun _ => (none, none)) halt)))

private abbrev Config (γ : Type) := TM2.Cfg (Alphabet γ) Bool (State γ)

private def cfg (l : Option Bool) (input : List γ) (scratch out : List Simbolo) : Config γ :=
  ⟨l, (none, none), fun | none => input | some false => scratch | some true => out⟩

private theorem consume (x : γ) (w : List γ) (a : List Simbolo) :
    (machine convert).step (cfg (some false) (x :: w) a []) =
      some (cfg (some false) w ((convert x).toList ++ a) []) := by
  cases e : convert x <;>
    simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg, List.head?,
      List.tail, Option.bind, Option.isSome, Option.getD, e] <;>
    congr <;> funext k <;> rcases k with _ | (_ | _) <;> rfl

private theorem switch (a : List Simbolo) :
    (machine convert).step (cfg (some false) [] a []) =
      some (cfg (some true) [] a [.fimC, .fimF]) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg, List.head?, List.tail,
    Option.bind, Option.isSome]
  congr
  funext k
  rcases k with _ | (_ | _) <;> rfl

private theorem restore (x : Simbolo) (a out : List Simbolo) :
    (machine convert).step (cfg (some true) [] (x :: a) out) =
      some (cfg (some true) [] a (x :: out)) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg, List.head?, List.tail,
    Option.isSome, Option.getD]
  congr
  funext k
  rcases k with _ | (_ | _) <;> rfl

private theorem finish (out : List Simbolo) :
    (machine convert).step (cfg (some true) [] [] out) =
      some (cfg none [] [] (.litT :: out)) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, cfg, List.head?, List.tail, Option.isSome]
  congr
  funext k
  rcases k with _ | (_ | _) <;> rfl

private def tick (c : Option (Config γ)) : Option (Config γ) := c.bind (machine convert).step
private theorem tick_some (c : Config γ) : tick convert (some c) = (machine convert).step c := rfl

private theorem consume_run (w : List γ) (a : List Simbolo) :
    (tick convert)^[w.length+1] (some (cfg (some false) w a [])) =
      some (cfg (some true) [] ((w.filterMap convert).reverse ++ a) [.fimC, .fimF]) := by
  induction w generalizing a with
  | nil => exact switch convert a
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, consume, ih]
    cases e : convert x <;> simp [e, List.append_assoc]

private theorem restore_run (a out : List Simbolo) :
    (tick convert)^[a.length+1] (some (cfg (some true) [] a out)) =
      some (cfg none [] [] (.litT :: (a.reverse ++ out))) := by
  induction a generalizing out with
  | nil => exact finish convert out
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, restore, ih]
    simp

def translate (w : List γ) : List Simbolo :=
  .litT :: (w.filterMap convert ++ [.fimC, .fimF])

/-- Counts one step for each input cell, one for each retained cell, and two boundary steps. -/
def outputs (w : List γ) :
    TM2OutputsInTime (machine convert) w (some (translate convert w)) (2*w.length+2) := by
  refine ⟨⟨((w.filterMap convert).length+1) + (w.length+1), ?_⟩, ?_⟩
  · have h₀ : initList (machine convert) w = cfg (some false) w [] [] := by
      unfold initList cfg
      congr
      funext k
      rcases k with _ | (_ | _) <;> rfl
    have h₁ : haltList (machine convert) (translate convert w) =
        cfg none [] [] (translate convert w) := by
      unfold haltList cfg
      congr
      funext k
      rcases k with _ | (_ | _) <;> rfl
    change (tick convert)^[_] (some (initList (machine convert) w)) =
      some (haltList (machine convert) (translate convert w))
    rw [h₀,h₁,Function.iterate_add_apply _ ((w.filterMap convert).length+1) _,
      consume_run,List.append_nil]
    have hr := restore_run convert (w.filterMap convert).reverse [.fimC, .fimF]
    rw [List.length_reverse, List.reverse_reverse] at hr
    exact hr
  · have h := List.length_filterMap_le convert w
    change (w.filterMap convert).length + 1 + (w.length + 1) ≤ 2 * w.length + 2
    omega

noncomputable def writer : TM2ComputableInPolyTime id id (translate convert) where
  tm := machine convert
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2*Polynomial.X+2
  outputsFun w := by
    change TM2OutputsInTime (machine convert) (w.map id) (some ((translate convert w).map id)) _
    simpa using outputs convert w

end GoalPNP.UnaryCNFWriter

#print axioms GoalPNP.UnaryCNFWriter.outputs
#print axioms GoalPNP.UnaryCNFWriter.writer
