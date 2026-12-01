import FamilyPrefixField
import BootstrapLowLiteralShift

set_option autoImplicit false

/-! Satisfaction and prefix service of the actual reconstructed AC/BD
states for every suffix spectrum, including inconsistent suffixes. -/
namespace TGLExt.BootstrapFamilyPrefixLifted

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapDescentShift
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixInvariants
open TGLExt.BootstrapFamilyPrefixField

variable {n m : ℕ}

theorem clause_low_agreement (C : Clausula m) (hC : lowClause C)
    (x y : Fin m → Bool) (hxy : ∀ j : Fin m, j.val < 4 → y j = x j) :
    satisfeita C y = satisfeita C x := by
  induction C with
  | nil => rfl
  | cons l C ih =>
      have hl := hC l List.mem_cons_self
      have ht : lowClause C := fun z hz => hC z (List.mem_cons_of_mem l hz)
      change (l.vale y || satisfeita C y) = (l.vale x || satisfeita C x)
      rw [ih ht]
      simp [Literal.vale, hxy l.var hl]

theorem satisfied_low_agreement (G : CNF m) (hG : lowCNF G)
    (x y : Fin m → Bool) (hxy : ∀ j : Fin m, j.val < 4 → y j = x j)
    (hs : prefixSatisfied G x) : prefixSatisfied G y := by
  intro C hC
  rw [clause_low_agreement C (hG C hC) x y hxy]
  exact hs C hC

theorem parity_low_agreement (a : Fin m → Bool) (ha : lowMask a)
    (x y : Fin m → Bool) (hxy : ∀ j : Fin m, j.val < 4 → y j = x j) :
    paridade2 y a = paridade2 x a := by
  unfold paridade2
  apply Finset.sum_congr rfl
  intro j hj
  by_cases hl : j.val < 4
  · rw [hxy j hl]
  · simp [ha j (by omega)]

theorem service_low_agreement (P : Espectro2 m) (hP : lowSpectrum P)
    (x y : Fin m → Bool) (hxy : ∀ j : Fin m, j.val < 4 → y j = x j) :
    serveEspectro2 y P = serveEspectro2 x P := by
  induction P with
  | nil => rfl
  | cons e P ih =>
      have he := hP e List.mem_cons_self
      have ht : lowSpectrum P := fun z hz => hP z (List.mem_cons_of_mem e hz)
      change ((paridade2 y e.1 == e.2) && serveEspectro2 y P) =
        ((paridade2 x e.1 == e.2) && serveEspectro2 x P)
      rw [parity_low_agreement e.1 he x y hxy, ih ht]

theorem prefixAC_lift_satisfied (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    prefixSatisfied (prefixCNF hm)
      (ressurreicaoConstrutiva (prefixAC hm ++ liftSpectrum h S)) :=
  satisfied_low_agreement _ (prefixCNF_low hm) _ _
    (TGLExt.BootstrapLowLiteralShift.ressurreicaoConstrutiva_lowPrefix_lift
      h _ S (prefixAC_low hm)) (prefixAC_satisfies hm)

theorem prefixBD_lift_satisfied (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    prefixSatisfied (prefixCNF hm)
      (ressurreicaoConstrutiva (prefixBD hm ++ liftSpectrum h S)) :=
  satisfied_low_agreement _ (prefixCNF_low hm) _ _
    (TGLExt.BootstrapLowLiteralShift.ressurreicaoConstrutiva_lowPrefix_lift
      h _ S (prefixBD_low hm)) (prefixBD_satisfies hm)

theorem prefixAC_lift_cost_zero (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    custoCNF (prefixCNF hm)
      (ressurreicaoConstrutiva (prefixAC hm ++ liftSpectrum h S)) = 0 :=
  (custoCNF_zero_sse _ _).mpr (prefixAC_lift_satisfied h hm S)

theorem prefixBD_lift_cost_zero (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    custoCNF (prefixCNF hm)
      (ressurreicaoConstrutiva (prefixBD hm ++ liftSpectrum h S)) = 0 :=
  (custoCNF_zero_sse _ _).mpr (prefixBD_lift_satisfied h hm S)

theorem prefixAC_lift_serves (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    serveEspectro2 (ressurreicaoConstrutiva (prefixAC hm ++ liftSpectrum h S))
      (prefixAC hm) = true := by
  rw [service_low_agreement _ (prefixAC_low hm) _ _
    (TGLExt.BootstrapLowLiteralShift.ressurreicaoConstrutiva_lowPrefix_lift
      h _ S (prefixAC_low hm))]
  exact prefixAC_serves hm

theorem prefixBD_lift_serves (h : n + 4 ≤ m) (hm : 4 ≤ m) (S : Espectro2 n) :
    serveEspectro2 (ressurreicaoConstrutiva (prefixBD hm ++ liftSpectrum h S))
      (prefixBD hm) = true := by
  rw [service_low_agreement _ (prefixBD_low hm) _ _
    (TGLExt.BootstrapLowLiteralShift.ressurreicaoConstrutiva_lowPrefix_lift
      h _ S (prefixBD_low hm))]
  exact prefixBD_serves hm

end TGLExt.BootstrapFamilyPrefixLifted

#print axioms TGLExt.BootstrapFamilyPrefixLifted.prefixAC_lift_cost_zero
#print axioms TGLExt.BootstrapFamilyPrefixLifted.prefixBD_lift_cost_zero
#print axioms TGLExt.BootstrapFamilyPrefixLifted.prefixAC_lift_serves
#print axioms TGLExt.BootstrapFamilyPrefixLifted.prefixBD_lift_serves
