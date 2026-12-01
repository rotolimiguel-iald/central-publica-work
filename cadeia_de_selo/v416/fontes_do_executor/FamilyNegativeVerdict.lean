import FamilyShiftEmbedding

set_option autoImplicit false

/-! The whole test family has a demonstrated negative verdict for every index.
This does not determine how many transitions the pinned bootstrap visits. -/

namespace TGLExt.BootstrapFamilyNegativeVerdict

open TGLExt.PonteCookLevin TGLExt.TraducaoTuring
open TGLExt.BootstrapFamilyProbe TGLExt.BootstrapReadStep

theorem condemnedCore_not_sat (k : ℕ) : ¬ SATcru (condemnedCore k) := by
  rintro ⟨x, hx⟩
  have hpp := hx [(4*k, true), (4*k+1, true)] (by simp [condemnedCore])
  have hpn := hx [(4*k, true), (4*k+1, false)] (by simp [condemnedCore])
  have hnp := hx [(4*k, false), (4*k+1, true)] (by simp [condemnedCore])
  have hnn := hx [(4*k, false), (4*k+1, false)] (by simp [condemnedCore])
  cases h₁ : x (4*k) <;> cases h₂ : x (4*k+1) <;>
    simp_all

theorem familyRaw_not_sat (k : ℕ) : ¬ SATcru (familyRaw k) := by
  rintro ⟨x, hx⟩
  apply condemnedCore_not_sat k
  refine ⟨x, ?_⟩
  intro C hC
  exact hx C (List.mem_append_right _ hC)

theorem familyCNF_not_sat (k : ℕ) : ¬ SAT (paraCNF (familyRaw k)) := by
  intro h
  exact familyRaw_not_sat k ((sat_cru_sse_sat (familyRaw k)).mpr h)

theorem family_bootstrap_negative (k : ℕ) :
    executeBootstrap (paraCNF (familyRaw k)) = false := by
  cases h : executeBootstrap (paraCNF (familyRaw k)) with
  | false => rfl
  | true => exact False.elim (familyCNF_not_sat k
      ((executeBootstrap_correct (paraCNF (familyRaw k))).mp h))

end TGLExt.BootstrapFamilyNegativeVerdict

#print axioms TGLExt.BootstrapFamilyNegativeVerdict.condemnedCore_not_sat
#print axioms TGLExt.BootstrapFamilyNegativeVerdict.familyRaw_not_sat
#print axioms TGLExt.BootstrapFamilyNegativeVerdict.familyCNF_not_sat
#print axioms TGLExt.BootstrapFamilyNegativeVerdict.family_bootstrap_negative
