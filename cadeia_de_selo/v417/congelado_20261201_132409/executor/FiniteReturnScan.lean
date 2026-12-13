import RawEchoGuard

set_option autoImplicit false
namespace GoalPNP.FiniteReturnScan

open Turing TGLExt.APonteAoTM2

/-- A finite control that emits at most one symbol when it reaches the end of input. -/
structure Reader (S A : Type) where
  start : S
  advance : S → Simbolo → S
  verdict : S → Option A

namespace Reader
variable {S A : Type} [Fintype S] (r : Reader S A)

def read (w : List Simbolo) := r.verdict (w.foldl r.advance r.start)

abbrev Alphabet (A : Type) : Bool → Type
  | false => Simbolo
  | true => A

private def finish (v : Option A) : TM2.Stmt (Alphabet A) S (Option Simbolo) :=
  match v with
  | none => .halt
  | some a => .push true (fun _ => a) .halt

def machine : FinTM2 where
  K := Bool
  k₀ := false
  k₁ := true
  Γ := Alphabet A
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)
  Λ := S
  main := r.start
  σ := Option Simbolo
  initialState := none
  m s := .pop false (fun _ x => x) (.branch Option.isSome
    (.goto (fun x => r.advance s (x.getD .sep))) (finish (r.verdict s)))

private def tapes (w : List Simbolo) (o : List A) : (k : Bool) → List (Alphabet A k)
  | false => w
  | true => o

private def cfg (l : Option S) (v : Option Simbolo) (w : List Simbolo) (o : List A) :
    r.machine.Cfg := ⟨l,v,tapes w o⟩

private theorem consume (s : S) (v : Option Simbolo) (a : Simbolo) (w : List Simbolo) :
    r.machine.step (r.cfg (some s) v (a::w) []) =
      some (r.cfg (some (r.advance s a)) (some a) w []) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl,rfl,funext ?_⟩
  intro k; cases k <;> rfl

private theorem stop (s : S) (v : Option Simbolo) :
    r.machine.step (r.cfg (some s) v [] []) =
      some (r.cfg none none [] (r.verdict s).toList) := by
  cases h : r.verdict s <;>
    simp [FinTM2.step,TM2.step,TM2.stepAux,machine,cfg,tapes,finish,h] <;>
    apply congrArg some <;> apply (TM2.Cfg.mk.injEq ..).mpr <;>
    refine ⟨rfl,rfl,funext ?_⟩ <;> intro k <;> cases k <;> rfl

private def tick (c : Option r.machine.Cfg) := c.bind r.machine.step

private theorem runWord (s : S) (v : Option Simbolo) (w : List Simbolo) :
    r.tick^[w.length+1] (some (r.cfg (some s) v w [])) =
      some (r.cfg none none [] (r.verdict (w.foldl r.advance s)).toList) := by
  induction w generalizing s v with
  | nil => exact r.stop s v
  | cons a w ih =>
    rw [List.length_cons,Function.iterate_succ_apply]
    have first : r.tick (some (r.cfg (some s) v (a::w) [])) = _ := r.consume s v a w
    rw [first]
    exact ih _ _

def outputs (w : List Simbolo) :
    TM2OutputsInTime r.machine w (some (r.read w).toList) (w.length+1) := by
  have init : initList r.machine w = r.cfg (some r.start) none w [] := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  have halt : haltList r.machine (r.read w).toList = r.cfg none none [] (r.read w).toList := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  refine ⟨⟨w.length+1,?_⟩,le_rfl⟩
  change r.tick^[w.length+1] (some (initList r.machine w)) =
    some (haltList r.machine (r.read w).toList)
  rw [init,r.runWord,halt,read]

theorem first_return (w : List Simbolo) (j : ℕ) :
    FirstReadEcho.echo r.machine w j =
      if j = w.length+1 then some (r.read w).toList else none :=
  FirstReadEcho.echo_at_only r.machine (r.outputs w).toEvalsTo j

noncomputable def onEncoding {D : Type} (encode : D → List Simbolo) (f : D → Option A)
    (sound : ∀ x, r.read (encode x) = f x) :
    TM2ComputableInPolyTime encode Option.toList f where
  tm := r.machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := Polynomial.X + 1
  outputsFun := by
    intro x
    change TM2OutputsInTime r.machine ((encode x).map id) (some ((f x).toList.map id)) _
    simpa only [List.map_id, Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_one,
      sound x] using r.outputs (encode x)

end Reader
end GoalPNP.FiniteReturnScan

#print axioms GoalPNP.FiniteReturnScan.Reader.outputs
#print axioms GoalPNP.FiniteReturnScan.Reader.first_return
#print axioms GoalPNP.FiniteReturnScan.Reader.onEncoding
