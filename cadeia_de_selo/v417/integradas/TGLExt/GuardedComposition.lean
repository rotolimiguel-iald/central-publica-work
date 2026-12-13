import TGLExt.GuardedCompositionCore
import TGLExt.GuardedUnit

set_option autoImplicit false

namespace GuardedComposition

open Turing TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.PonteCookLevin ClauseContinuation

variable (M : FinTM2) (e : M.Γ M.k₀ ≃ Simbolo)

private def onlyStack (k : M.K) (w : List (M.Γ k)) : ∀ j, List (M.Γ j) :=
  Function.update (fun _ => []) k w

private theorem atEntry (w : List (M.Γ M.k₀)) :
    (initList M w).stk = onlyStack M M.k₀ w := by
  funext k
  by_cases h : k = M.k₀
  · subst k
    simp [initList, onlyStack]
  · simp [initList, onlyStack, h]

private theorem atExit (w : List (M.Γ M.k₁)) :
    (haltList M w).stk = onlyStack M M.k₁ w := by
  funext k
  by_cases h : k = M.k₁
  · subst k
    simp [haltList, onlyStack]
  · simp [haltList, onlyStack, h]

private def before (restore : Bool) (raw scratch : List Simbolo) (out : List (M.Γ M.k₀)) :
    Config M :=
  ⟨some (.inl restore), (none, M.initialState), banks M raw scratch (onlyStack M M.k₀ out)⟩

abbrev guardedMachine := wrapped M e.symm GuardedUnit.firstLetter GuardedUnit.extraLetter

private theorem takeRaw (s : Simbolo) (w a : List Simbolo) :
    (guardedMachine M e).step (before M false (s::w) a []) =
      some (before M false w (s::a) []) := by
  simp [guardedMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, again, banks]
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · rfl

private theorem switchPhase (a : List Simbolo) :
    (guardedMachine M e).step (before M false [] a []) = some (before M true [] a []) := by
  simp [guardedMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, banks]
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · rfl

private theorem writeImage (s : Simbolo) (a : List Simbolo) (out : List (M.Γ M.k₀)) :
    (guardedMachine M e).step (before M true [] (s :: a) out) =
      some (before M true [] a ((GuardedUnit.replacement s).map e.symm ++ out)) := by
  cases h : GuardedUnit.extraLetter s <;>
    simp [guardedMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, emitFirst, again,
      GuardedUnit.replacement, h, onlyStack, banks]
  all_goals
    congr
    funext k
    rcases k with tag | j
    · cases tag <;> rfl
    · by_cases hj : j = M.k₀
      · subst j
        simp [banks]
      · have ne : (Sum.inr j : Sum Bool M.K) ≠ .inr M.k₀ := fun h' => hj (Sum.inr.inj h')
        simp [banks, Function.update_of_ne hj, ne]

private theorem enterSimulation (out : List (M.Γ M.k₀)) :
    (guardedMachine M e).step (before M true [] [] out) =
      some (embed M (initList M out)) := by
  simp [guardedMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, embed, atEntry, banks]
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · rfl

private abbrev advanceGuard := advance M e.symm GuardedUnit.firstLetter GuardedUnit.extraLetter

private theorem advanceSome (c : Config M) :
    advanceGuard M e (some c) = (guardedMachine M e).step c := rfl

private theorem drain (w a : List Simbolo) :
    (advanceGuard M e)^[w.length + 1] (some (before M false w a [])) =
      some (before M true [] (w.reverse ++ a) []) := by
  induction w generalizing a with
  | nil => simp; exact switchPhase M e a
  | cons s w ih =>
    rw [List.length_cons, Function.iterate_succ_apply, advanceSome, takeRaw, ih]
    simp [List.reverse_cons, List.append_assoc]

private theorem restore (a : List Simbolo) (out : List (M.Γ M.k₀)) :
    (advanceGuard M e)^[a.length + 1] (some (before M true [] a out)) =
      some (embed M (initList M ((GuardedUnit.guardWord a.reverse).map e.symm ++ out))) := by
  induction a generalizing out with
  | nil => simp [GuardedUnit.guardWord]; exact enterSimulation M e out
  | cons s a ih =>
    rw [List.length_cons, Function.iterate_succ_apply, advanceSome, writeImage, ih]
    simp [List.reverse_cons, GuardedUnit.guardWord, List.flatMap_append, List.append_assoc]

private theorem starts (w : List Simbolo) :
    initList (guardedMachine M e) w = before M false w [] [] := by
  unfold initList before
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · by_cases hj : j = M.k₀ <;> simp [banks, onlyStack, hj, guardedMachine, wrapped]

private theorem ends (out : List (M.Γ M.k₁)) :
    haltList (guardedMachine M e) out = embed M (haltList M out) := by
  unfold embed
  rw [atExit]
  unfold haltList
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · by_cases hj : j = M.k₁
    · subst j
      simp [banks, onlyStack, guardedMachine, wrapped]
    · have ne : (Sum.inr j : Sum Bool M.K) ≠ .inr M.k₁ := fun h => hj (Sum.inr.inj h)
      simp [banks, onlyStack, guardedMachine, wrapped, hj, ne]

/-- Physical preprocessing followed by the supplied machine, including clean final stacks. -/
def composedOutputs (w : List Simbolo) (out : List (M.Γ M.k₁)) (t : ℕ)
    (h : TM2OutputsInTime M ((GuardedUnit.guardWord w).map e.symm) (some out) t) :
    TM2OutputsInTime (guardedMachine M e) w (some out) (2 * w.length + 2 + t) := by
  refine ⟨⟨h.steps + ((w.length + 1) + (w.length + 1)), ?_⟩, ?_⟩
  swap
  · change h.steps + ((w.length + 1) + (w.length + 1)) ≤ 2 * w.length + 2 + t
    have := h.steps_le_m
    omega
  change (advanceGuard M e)^[h.steps + ((w.length+1) + (w.length+1))]
    (some (initList (guardedMachine M e) w)) = some (haltList (guardedMachine M e) out)
  rw [Function.iterate_add_apply, Function.iterate_add_apply, starts, ends, drain, List.append_nil]
  have hr := restore M e w.reverse []
  rw [List.length_reverse, List.reverse_reverse, List.append_nil] at hr
  rw [hr]
  have hl := embedded_steps M e.symm GuardedUnit.firstLetter GuardedUnit.extraLetter h.steps
    (some (initList M ((GuardedUnit.guardWord w).map e.symm)))
  have ht := h.evals_in_steps
  change ((fun o : Option M.Cfg => o.bind M.step)^[h.steps])
    (some (initList M ((GuardedUnit.guardWord w).map e.symm))) = some (haltList M out) at ht
  rw [ht] at hl
  exact hl

end GuardedComposition
