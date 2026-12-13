import TGLExt.PonteCookLevin

set_option autoImplicit false

namespace GoalPNP.CookLevinMachineBridge

open Turing TGLExt.PonteCookLevin TGLExt.APonteAoTM2

private def tick (M : FinTM2) (q : Option M.Cfg) := q.bind M.step

private theorem afterStop (M : FinTM2) (n : ℕ) : (tick M)^[n] none = none := by
  induction n with
  | zero => rfl
  | succ n ih => simpa [Function.iterate_succ_apply, tick] using ih

private theorem compareStops (M : FinTM2) {i x y : M.Cfg} {s t : ℕ} (hle : s ≤ t)
    (hx : (tick M)^[s] (some i) = some x) (hstop : M.step x = none)
    (hy : (tick M)^[t] (some i) = some y) : x = y := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hle
  rw [Nat.add_comm s d, Function.iterate_add_apply, hx] at hy
  cases d with
  | zero => exact Option.some.inj hy
  | succ d =>
    have hd : tick M (some x) = none := hstop
    rw [Function.iterate_succ_apply, hd, afterStop] at hy
    contradiction

theorem output_unique (M : FinTM2) {i : List (M.Γ M.k₀)} {x y : List (M.Γ M.k₁)}
    {s t : ℕ} (hx : TM2OutputsInTime M i (some x) s) (hy : TM2OutputsInTime M i (some y) t) :
    x = y := by
  have stop (l : List (M.Γ M.k₁)) : M.step (haltList M l) = none := rfl
  have eq : haltList M x = haltList M y := by
    cases le_total hx.steps hy.steps with
    | inl h => exact compareStops M h hx.evals_in_steps (stop x) hy.evals_in_steps
    | inr h => exact (compareStops M h hy.evals_in_steps (stop y) hx.evals_in_steps).symm
  simpa [haltList] using congrArg (fun c : M.Cfg => c.stk M.k₁) eq

/-- Recognition on raw words, with the exact input and clean one-symbol output convention
of the Mathlib verifier. The certificate has length budget p and the machine has time q. -/
def boundedLanguage {Γ : Type} (D : TM2ComputableAux Γ Bool) (p q : Polynomial ℕ)
    (sep : Γ) (bit : Bool → Γ) (input : List Γ) : Prop :=
  ∃ w : List Bool, w.length ≤ p.eval input.length ∧
    let raw := input ++ [sep] ++ w.map bit
    Nonempty (TM2OutputsInTime D.tm (raw.map D.inputAlphabet.invFun)
      (some [D.outputAlphabet.invFun true]) (q.eval raw.length))

/-- The abstract problem depends only on the input word presented to the verifier. -/
theorem encoded_language {α Γ : Type} {ea : α → List Γ} {sep : Γ} {bit : Bool → Γ}
    {A : α → Prop} {V : α × List Bool → Bool} (p : Polynomial ℕ)
    (D : TM2ComputableInPolyTime (juntaNaFita ea sep bit) (fun b : Bool => [b]) V)
    (spec : ∀ a, A a ↔ ∃ w : List Bool, w.length ≤ p.eval (ea a).length ∧ V (a, w) = true)
    (a : α) : A a ↔ boundedLanguage D.toTM2ComputableAux p D.time sep bit (ea a) := by
  rw [spec a]
  constructor
  · rintro ⟨w, hw, v⟩
    refine ⟨w, hw, ⟨?_⟩⟩
    simpa [juntaNaFita, v] using D.outputsFun (a, w)
  · rintro ⟨w, hw, ⟨accept⟩⟩
    refine ⟨w, hw, ?_⟩
    have run := D.outputsFun (a, w)
    have eq := output_unique D.tm run accept
    have hv : D.outputAlphabet.symm (V (a, w)) = D.outputAlphabet.symm true := by
      simpa using eq
    exact D.outputAlphabet.symm.injective hv

/-- The substantive bounded-tableau premise, formulated entirely for raw words.
For each fixed machine and polynomials it requires an actual polynomial-time CNF writer,
and equivalence with an accepting bounded computation on every raw input. -/
def BoundedTableauConstruction : Prop :=
  ∀ (Γ : Type) (D : TM2ComputableAux Γ Bool) (p q : Polynomial ℕ) (sep : Γ) (bit : Bool → Γ),
    ∃ g : List Γ → FormulaCrua,
      Nonempty (TM2ComputableInPolyTime id codificaFormula g) ∧
      ∀ input, boundedLanguage D p q sep bit input ↔ SATcru (g input)

/-- A raw-word machine already has the required input when the encoding is ea. -/
def restrictInput {α β Γ Δ : Type} (ea : α → List Γ) {eb : β → List Δ} {g : List Γ → β}
    (M : TM2ComputableInPolyTime id eb g) : TM2ComputableInPolyTime ea eb (fun a => g (ea a)) :=
  { M with outputsFun := fun a => M.outputsFun (ea a) }

theorem cookLevin_of_boundedTableau (tableau : BoundedTableauConstruction) : CookLevin := by
  intro α Γ ea sep bit A hNP
  obtain ⟨V, p, ⟨D⟩, spec⟩ := hNP
  obtain ⟨g, ⟨writer⟩, good⟩ := tableau Γ D.toTM2ComputableAux p D.time sep bit
  exact ⟨fun a => g (ea a), ⟨restrictInput ea writer⟩,
    fun a => (encoded_language p D spec a).trans (good (ea a))⟩

end GoalPNP.CookLevinMachineBridge

#print axioms GoalPNP.CookLevinMachineBridge.output_unique
#print axioms GoalPNP.CookLevinMachineBridge.encoded_language
#print axioms GoalPNP.CookLevinMachineBridge.cookLevin_of_boundedTableau
