import BootstrapReadStepOuterShift

set_option autoImplicit false

/-!
Structural composition of the outer-frame one-step simulation.  The semantic
content needed at each inner state is represented by an explicit invariant;
no reachability, family recurrence, or cost claim is hidden in the theorem.
-/

namespace TGLExt.BootstrapTraceToReturn

open TGLExt.TraducaoTuring TGLExt.OSolverGF2 TGLExt.ODentroOuMorto
open TGLExt.AMorteEARessurreicao TGLExt.BootstrapBookShift
open TGLExt.BootstrapReadStep TGLExt.BootstrapFamilyShift
open TGLExt.BootstrapReadStepShift TGLExt.BootstrapReadStepOuterShift

variable {n m : ℕ}

/-- `readRun` can be unfolded from its first transition as well as from its
last transition. -/
theorem readRun_first_step (φ : CNF n) (c : Config n) (k : ℕ) :
    readRun φ c (k + 1) =
      match readStep φ c with
      | .inl next => readRun φ next k
      | .inr b => .inr b := by
  unfold readRun
  rw [Function.iterate_succ_apply]
  change (advanceRead φ)^[k] (readStep φ c) = _
  cases hs : readStep φ c with
  | inl next => rfl
  | inr b =>
      simp only
      induction k with
      | zero => rfl
      | succ k ih =>
          rw [Function.iterate_succ_apply]
          exact ih

/-- A live inner trace transports step-for-step while an explicit invariant
supplies the semantic premises of the one-step simulation. -/
theorem readRun_live_transport
    (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerStack : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (φ : CNF n) (Φ : CNF m) (I : Config n → Prop)
    (hPreserve : ∀ c next, I c → readStep φ c = .inl next → I next)
    (hSim : ∀ c, I c →
      readStep Φ (liftConfigOuter h P outerStack outerBook c) =
        liftOuterReadResult h P outerStack outerBook c (readStep φ c)) :
    ∀ (k : ℕ) (c terminal : Config n), I c →
      readRun φ c k = .inl terminal →
      I terminal ∧
        readRun Φ (liftConfigOuter h P outerStack outerBook c) k =
          .inl (liftConfigOuter h P outerStack outerBook terminal) := by
  intro k
  induction k with
  | zero =>
      intro c terminal hI hr
      simp only [readRun_zero] at hr ⊢
      have hct : c = terminal := Sum.inl.inj hr
      subst terminal
      exact ⟨hI, rfl⟩
  | succ k ih =>
      intro c terminal hI hr
      rw [readRun_first_step] at hr ⊢
      cases hs : readStep φ c with
      | inr b =>
          rw [hs] at hr
          cases hr
      | inl next =>
          rw [hs] at hr
          dsimp only at hr
          have hNext : I next := hPreserve c next hI hs
          have hTail := ih next terminal hNext hr
          rw [hSim c hI, hs]
          exact hTail

/-- If the inner trace is live for `k` transitions and its next step is the
negative terminal, the large trace with an outer frame returns to that frame
on transition `k+1`.  It does not emit `false`. -/
theorem traceToReturn
    (h : n + 4 ≤ m) (P : Espectro2 m)
    (outerTop : Espectro2 m) (outerRest : List (Espectro2 m))
    (outerBook : List (Espectro2 m × Literal m))
    (φ : CNF n) (Φ : CNF m) (I : Config n → Prop)
    (hPreserve : ∀ c next, I c → readStep φ c = .inl next → I next)
    (hSim : ∀ c, I c →
      readStep Φ
          (liftConfigOuter h P (outerTop :: outerRest) outerBook c) =
        liftOuterReadResult h P (outerTop :: outerRest) outerBook c
          (readStep φ c))
    (k : ℕ) (c terminal : Config n) (hI : I c)
    (hLive : readRun φ c k = .inl terminal)
    (hFalse : readStep φ terminal = .inr false) :
    readRun Φ (liftConfigOuter h P (outerTop :: outerRest) outerBook c)
        (k + 1) =
      .inl ⟨outerTop, ressurreicaoConstrutiva outerTop, outerRest,
        liftBook h P terminal.livro ++ outerBook⟩ := by
  have hTransport := readRun_live_transport h P (outerTop :: outerRest)
    outerBook φ Φ I hPreserve hSim k c terminal hI hLive
  rw [readRun_succ, hTransport.2]
  dsimp only [advanceRead]
  rw [hSim terminal hTransport.1, hFalse]
  rfl

#print axioms readRun_first_step
#print axioms readRun_live_transport
#print axioms traceToReturn

end TGLExt.BootstrapTraceToReturn
