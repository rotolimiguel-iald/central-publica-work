import AMaquinaVerificaCompleta

set_option autoImplicit false

open TGLExt.AVerificadoraTM2 TGLExt.APonteAoTM2

example (f : ℕ → ℕ) (hf : Function.Injective f) : Function.Injective (List.map f) := by
  intro l₁ l₂ h
  induction l₁ generalizing l₂ with
  | nil =>
    cases l₂ with
    | nil => rfl
    | cons b l₂' => simp at h
  | cons a l₁' ih =>
    cases l₂ with
    | nil => simp at h
    | cons b l₂' =>
      rw [List.map_cons, List.map_cons] at h
      obtain ⟨h1, h2⟩ := List.cons.inj h
      rw [hf h1, ih h2]
