import IgnoreCertificateCore

set_option autoImplicit false

namespace GoalPNP.IgnoreCertificate

open Turing TGLExt.PonteCookLevin

variable (M : FinTM2) {γ : Type} [Fintype γ] [DecidableEq γ] (sep : γ) (e : M.Γ M.k₀ ≃ γ)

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

private def before (phase : Phase) (raw scratch : List γ) (out : List (M.Γ M.k₀)) : Config M γ :=
  ⟨some (.inl phase), (none, M.initialState), banks M raw scratch (onlyStack M M.k₀ out)⟩

abbrev liftMachine := wrapped M sep e.symm

private theorem scanCell {s : γ} (hs : s ≠ sep) (w a : List γ) :
    (liftMachine M sep e).step (before M none (s :: w) a []) =
      some (before M none w (s :: a) []) := by
  simp [liftMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, again, banks, hs]
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · rfl

private theorem separator (w a : List γ) :
    (liftMachine M sep e).step (before M none (sep :: w) a []) =
      some (before M (some false) w a []) := by
  simp [liftMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, again, banks]
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · rfl

private theorem discardCell (s : γ) (w a : List γ) :
    (liftMachine M sep e).step (before M (some false) (s :: w) a []) =
      some (before M (some false) w a []) := by
  simp [liftMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, again, banks]
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · rfl

private theorem discardEnd (a : List γ) :
    (liftMachine M sep e).step (before M (some false) [] a []) =
      some (before M (some true) [] a []) := by
  simp [liftMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, again, banks]
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · rfl

private theorem writeImage (s : γ) (a : List γ) (out : List (M.Γ M.k₀)) :
    (liftMachine M sep e).step (before M (some true) [] (s :: a) out) =
      some (before M (some true) [] a (e.symm s :: out)) := by
  simp [liftMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, again, onlyStack, banks]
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
    (liftMachine M sep e).step (before M (some true) [] [] out) =
      some (embed M γ (initList M out)) := by
  simp [liftMachine, FinTM2.step, TM2.step, TM2.stepAux, wrapped, before, embed, atEntry, banks]
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · rfl

private abbrev stepOpt := advance M sep e.symm

private theorem stepSome (c : Config M γ) : stepOpt M sep e (some c) = (liftMachine M sep e).step c := rfl

private theorem scanRun (p w a : List γ) (h : sep ∉ p) :
    (stepOpt M sep e)^[p.length + 1] (some (before M none (p ++ sep :: w) a [])) =
      some (before M (some false) w (p.reverse ++ a) []) := by
  induction p generalizing a with
  | nil => simp; exact separator M sep e w a
  | cons x xs ih =>
    have hx : x ≠ sep := fun eq => h (eq ▸ List.mem_cons_self)
    have ht : sep ∉ xs := fun eq => h (List.mem_cons_of_mem _ eq)
    rw [List.cons_append, List.length_cons, Function.iterate_succ_apply, stepSome,
      scanCell M sep e hx, ih _ ht]
    simp

private theorem discardRun (w a : List γ) :
    (stepOpt M sep e)^[w.length + 1] (some (before M (some false) w a [])) =
      some (before M (some true) [] a []) := by
  induction w with
  | nil => simp; exact discardEnd M sep e a
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, stepSome, discardCell, ih]

private theorem restoreRun (a : List γ) (out : List (M.Γ M.k₀)) :
    (stepOpt M sep e)^[a.length + 1] (some (before M (some true) [] a out)) =
      some (embed M γ (initList M (a.reverse.map e.symm ++ out))) := by
  induction a generalizing out with
  | nil => simp; exact enterSimulation M sep e out
  | cons s a ih =>
    rw [List.length_cons, Function.iterate_succ_apply, stepSome, writeImage, ih]
    simp

private theorem starts (w : List γ) :
    initList (liftMachine M sep e) w = before M none w [] [] := by
  unfold initList before
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · by_cases hj : j = M.k₀ <;> simp [banks, onlyStack, hj, liftMachine, wrapped]

private theorem ends (out : List (M.Γ M.k₁)) :
    haltList (liftMachine M sep e) out = embed M γ (haltList M out) := by
  unfold embed
  rw [atExit]
  unfold haltList
  congr
  funext k
  rcases k with tag | j
  · cases tag <;> rfl
  · by_cases hj : j = M.k₁
    · subst j
      simp [banks, onlyStack, liftMachine, wrapped]
    · have ne : (Sum.inr j : Sum Bool M.K) ≠ .inr M.k₁ := fun h => hj (Sum.inr.inj h)
      simp [banks, onlyStack, liftMachine, wrapped, hj, ne]

/-- Strip the complete suffix before running the supplied decider. Both phases end
with clean auxiliary stacks, and every transition contributes to the bound. -/
def outputs (p w : List γ) (hs : sep ∉ p) (out : List (M.Γ M.k₁)) (t : ℕ)
    (h : TM2OutputsInTime M (p.map e.symm) (some out) t) :
    TM2OutputsInTime (liftMachine M sep e) (p ++ sep :: w) (some out)
      (2 * (p ++ sep :: w).length + 1 + t) := by
  refine ⟨⟨h.steps + ((p.length + 1) + ((w.length + 1) + (p.length + 1))), ?_⟩, ?_⟩
  swap
  · have := h.steps_le_m
    change h.steps + ((p.length + 1) + ((w.length + 1) + (p.length + 1))) ≤ _
    simp only [List.length_append, List.length_cons]
    omega
  change (stepOpt M sep e)^[_] (some (initList (liftMachine M sep e) _)) =
    some (haltList (liftMachine M sep e) out)
  rw [Function.iterate_add_apply _ h.steps _, Function.iterate_add_apply _ (p.length + 1) _,
    Function.iterate_add_apply _ (w.length + 1) (p.length + 1), starts, ends,
    scanRun M sep e p w [] hs, List.append_nil, discardRun]
  have hr := restoreRun M sep e p.reverse []
  rw [List.length_reverse, List.reverse_reverse, List.append_nil] at hr
  rw [hr]
  have hl := embedded_steps M sep e.symm h.steps (some (initList M (p.map e.symm)))
  have ht := h.evals_in_steps
  change ((fun o : Option M.Cfg => o.bind M.step)^[h.steps])
    (some (initList M (p.map e.symm))) = some (haltList M out) at ht
  rw [ht] at hl
  exact hl

end GoalPNP.IgnoreCertificate

#print axioms GoalPNP.IgnoreCertificate.outputs
