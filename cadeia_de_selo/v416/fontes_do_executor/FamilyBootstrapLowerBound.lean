import FamilyExactTrace
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

/-! An unconditional lower bound for the specified bootstrap, using the
first-signal theorem and the actual pinned input encoding. No theorem here
rules out a different SAT algorithm or asserts the negation of AFronteira. -/
namespace TGLExt.BootstrapFamilyLowerBound

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.ODentroOuMorto
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.BootstrapReadStep TGLExt.BootstrapFamilyProbe
open TGLExt.BootstrapFamilyExactTrace TGLExt.BootstrapFamilyRecurrenceArithmetic

theorem family_encoded_length (k : ℕ) :
    (codificaSoFormula (familyRaw k)).length = inputLength k := by
  change (codificaFormula (familyRaw k) ++ [Simbolo.sep] ++ codificaBits []).length = _
  simp only [List.length_append, List.length_singleton, codificaBits, List.map_nil,
    List.length_nil, Nat.add_zero]
  change nomesDaFita (familyRaw k) + 1 = _
  rw [family_input_length]
  rfl

theorem any_signal_time_ge (k t : ℕ) (b : Bool)
    (ht : readRun (paraCNF (familyRaw k)) (initialConfig (paraCNF (familyRaw k))) t =
      .inr b) : liveCount k + 1 ≤ t := by
  by_contra hn
  have hle : t ≤ liveCount k := by omega
  obtain ⟨c, hc⟩ := (family_first_signal k).2 t hle
  rw [hc] at ht
  cases ht

theorem no_polynomial_bootstrap_bound :
    ¬ ∃ p : Polynomial ℕ, ∀ φ : FormulaCrua,
      ∃ t : ℕ, t ≤ p.eval (codificaSoFormula φ).length ∧
        ∃ b : Bool, readRun (paraCNF φ) (initialConfig (paraCNF φ)) t = .inr b := by
  rintro ⟨p, hp⟩
  apply no_fixed_polynomial_bound
  refine ⟨p, ?_⟩
  intro k
  obtain ⟨t, ht, b, hb⟩ := hp (familyRaw k)
  rw [family_encoded_length] at ht
  exact (any_signal_time_ge k t b hb).trans ht

theorem no_polynomial_exact_step_realization
    (machineSteps : FormulaCrua → ℕ)
    (hreads : ∀ φ, ∃ t ≤ machineSteps φ, ∃ b,
      readRun (paraCNF φ) (initialConfig (paraCNF φ)) t = .inr b) :
    ¬ ∃ p : Polynomial ℕ, ∀ φ, machineSteps φ ≤ p.eval (codificaSoFormula φ).length := by
  rintro ⟨p, hp⟩
  apply no_polynomial_bootstrap_bound
  refine ⟨p, ?_⟩
  intro φ
  obtain ⟨t, ht, b, hb⟩ := hreads φ
  exact ⟨t, ht.trans (hp φ), b, hb⟩

end TGLExt.BootstrapFamilyLowerBound

#print axioms TGLExt.BootstrapFamilyLowerBound.family_encoded_length
#print axioms TGLExt.BootstrapFamilyLowerBound.any_signal_time_ge
#print axioms TGLExt.BootstrapFamilyLowerBound.no_polynomial_bootstrap_bound
#print axioms TGLExt.BootstrapFamilyLowerBound.no_polynomial_exact_step_realization
