import FamilyNegativeVerdict
import AReleituraDoMerge

/-!
# Certified contradictory-core shortcut

The detector reads binary clause descriptions and searches for four exact
lists. It does not exclude any formula from the decision problem. A missed
core falls back to the existing solver. The scan budget below charges four
full clause-list scans per visited candidate; it is not a TM2 step bound and
does not include the bit cost of natural-number/list equality.
-/

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace TGLExt.FamilyCoreShortcut

open TGLExt.PonteCookLevin TGLExt.TraducaoTuring TGLExt.AReleituraDoMerge
open TGLExt.BootstrapFamilyProbe

def coreCheck (φ : FormulaCrua) (u v : ℕ) : Bool :=
  φ.contains [(u, true), (v, true)] &&
  φ.contains [(u, true), (v, false)] &&
  φ.contains [(u, false), (v, true)] &&
  φ.contains [(u, false), (v, false)]

def candidateCheck (φ : FormulaCrua) : List (ℕ × Bool) → Bool
  | [a, b] => coreCheck φ a.1 b.1
  | _ => false

def detectCore (φ : FormulaCrua) : Bool := φ.any (candidateCheck φ)

theorem coreCheck_sound (φ : FormulaCrua) (u v : ℕ)
    (h : coreCheck φ u v = true) : ¬ SATcru φ := by
  rintro ⟨x, hx⟩
  simp only [coreCheck, Bool.and_eq_true, List.contains_iff_mem] at h
  have hpp := hx [(u, true), (v, true)] (by tauto)
  have hpn := hx [(u, true), (v, false)] (by tauto)
  have hnp := hx [(u, false), (v, true)] (by tauto)
  have hnn := hx [(u, false), (v, false)] (by tauto)
  cases h₁ : x u <;> cases h₂ : x v <;> simp_all

theorem candidateCheck_sound (φ : FormulaCrua) (C : List (ℕ × Bool))
    (h : candidateCheck φ C = true) : ¬ SATcru φ := by
  cases C with
  | nil => simp [candidateCheck] at h
  | cons a C =>
      cases C with
      | nil => simp [candidateCheck] at h
      | cons b C =>
          cases C with
          | nil => exact coreCheck_sound φ a.1 b.1 h
          | cons c C => simp [candidateCheck] at h

theorem detectCore_sound (φ : FormulaCrua) (h : detectCore φ = true) :
    ¬ SATcru φ := by
  obtain ⟨C, _, hC⟩ := List.any_eq_true.mp h
  exact candidateCheck_sound φ C hC

theorem detectCore_family (k : ℕ) : detectCore (familyRaw k) = true := by
  apply List.any_eq_true.mpr
  refine ⟨[(4*k, true), (4*k+1, true)], ?_, ?_⟩
  · simp [familyRaw, condemnedCore]
  · simp [candidateCheck, coreCheck, familyRaw, condemnedCore]

/-- An actual branch before the fallback, leaving all inputs admitted. -/
def shortcut (φ : FormulaCrua) : Bool :=
  if detectCore φ then false else solveIALD (nomesDaFita φ) (paraCNF φ)

theorem shortcut_eq_solveIALD (φ : FormulaCrua) :
    shortcut φ = solveIALD (nomesDaFita φ) (paraCNF φ) := by
  by_cases h : detectCore φ = true
  · have hn := detectCore_sound φ h
    have hs : solveIALD (nomesDaFita φ) (paraCNF φ) = false := by
      cases hsolve : solveIALD (nomesDaFita φ) (paraCNF φ) with
      | false => rfl
      | true =>
          exact False.elim (hn ((sat_cru_sse_sat φ).mpr
            ((solveIALD_spec _ _).mp hsolve)))
    simp [shortcut, h, hs]
  · simp [shortcut, h]

theorem shortcut_correct (φ : FormulaCrua) : shortcut φ = true ↔ SATcru φ := by
  rw [shortcut_eq_solveIALD, solveIALD_spec]
  exact (sat_cru_sse_sat φ).symm

theorem shortcut_family (k : ℕ) : shortcut (familyRaw k) = false := by
  simp [shortcut, detectCore_family]

/-- Conservative scan accounting with the detector's stopping condition.
Each visited candidate is charged four complete membership scans, even when
its shape or an earlier missing clause would stop sooner. -/
def scanBudget (φ : FormulaCrua) : FormulaCrua → ℕ
  | [] => 0
  | C :: Cs => if candidateCheck φ C then 4 else 4 + scanBudget φ Cs

theorem scanBudget_le (φ Cs : FormulaCrua) : scanBudget φ Cs ≤ 4 * Cs.length := by
  induction Cs with
  | nil => simp [scanBudget]
  | cons C Cs ih =>
      by_cases h : candidateCheck φ C = true
      · simp [scanBudget, h]
      · simp [scanBudget, h, List.length_cons]
        omega

theorem full_scan_budget (φ : FormulaCrua) : scanBudget φ φ ≤ 4 * φ.length :=
  scanBudget_le φ φ

/-- At most |φ| clause-equality attempts per charged full scan. This numerical
budget still excludes the implementation cost of each equality attempt. -/
theorem clause_comparison_budget (φ : FormulaCrua) :
    scanBudget φ φ * φ.length ≤ 4 * φ.length ^ 2 := by
  calc
    scanBudget φ φ * φ.length ≤ (4 * φ.length) * φ.length :=
      Nat.mul_le_mul_right φ.length (full_scan_budget φ)
    _ = 4 * φ.length ^ 2 := by ring

end TGLExt.FamilyCoreShortcut

#print axioms TGLExt.FamilyCoreShortcut.detectCore
#print axioms TGLExt.FamilyCoreShortcut.detectCore_sound
#print axioms TGLExt.FamilyCoreShortcut.detectCore_family
#print axioms TGLExt.FamilyCoreShortcut.shortcut
#print axioms TGLExt.FamilyCoreShortcut.shortcut_eq_solveIALD
#print axioms TGLExt.FamilyCoreShortcut.shortcut_correct
#print axioms TGLExt.FamilyCoreShortcut.shortcut_family
#print axioms TGLExt.FamilyCoreShortcut.clause_comparison_budget
