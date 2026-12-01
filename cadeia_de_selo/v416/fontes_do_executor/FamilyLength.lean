import FamilyBootstrapProbe

set_option autoImplicit false

namespace TGLExt.BootstrapFamilyProbe

open TGLExt.PonteCookLevin

def encodedPayload (φf : FormulaCrua) : ℕ :=
  (φf.flatten.map Prod.fst).sum + φf.flatten.length + φf.length

theorem encodedPayload_append (a b : FormulaCrua) :
    encodedPayload (a ++ b) = encodedPayload a + encodedPayload b := by
  simp [encodedPayload, List.flatten_append]
  omega

theorem encodedPayload_gadget (i : ℕ) :
    encodedPayload (gadget i) = 24 * i + 16 := by
  simp [encodedPayload, gadget]
  omega

theorem encodedPayload_core (k : ℕ) :
    encodedPayload (condemnedCore k) = 32 * k + 16 := by
  simp [encodedPayload, condemnedCore]
  omega

theorem encodedPayload_gadgets (k : ℕ) :
    encodedPayload ((List.range k).flatMap gadget) = 12 * k * k + 4 * k := by
  induction k with
  | zero => simp [encodedPayload]
  | succ k ih =>
      rw [List.range_succ, List.flatMap_append]
      simp only [List.flatMap_singleton]
      rw [encodedPayload_append, ih, encodedPayload_gadget]
      ring

/-- Exact encoded input length of the finite family; this is not a runtime lower bound. -/
theorem family_input_length (k : ℕ) :
    nomesDaFita (familyRaw k) = 12 * k * k + 36 * k + 17 := by
  unfold nomesDaFita
  rw [o_comprimento_da_fita_da_formula]
  change encodedPayload (familyRaw k) + 1 = 12 * k * k + 36 * k + 17
  unfold familyRaw
  rw [encodedPayload_append, encodedPayload_gadgets, encodedPayload_core]
  ring

end TGLExt.BootstrapFamilyProbe

#print axioms TGLExt.BootstrapFamilyProbe.family_input_length
