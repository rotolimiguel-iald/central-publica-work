/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionStatementStackRouteDropSemantics.lean (sha256 f8c5d043d57a3dfc775a328721ee57dcbad8db8d1c899a510f72433e98dd782a; git blob 091c0053e3a8479f3134a798e10be2217d41da38).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionStatementStackRouteCountSemantics

/-!
# Affine source shift for terminal stack pop routes

Dropping a verifier-fixed number of rows from an affine progression advances
each base by that many strides and saturating-subtracts the shared count.
This is the descriptor-level form needed by pop routes.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- Descriptor obtained after dropping a fixed prefix of progression rows. -/
def transitionStackRouteDropPrefix (amount : Nat)
    (progression : AffineUnaryTripleProgression) :
    AffineUnaryTripleProgression :=
  { base₁ := progression.base₁ + amount * progression.step₁
    base₂ := progression.base₂ + amount * progression.step₂
    base₃ := progression.base₃ + amount * progression.step₃
    step₁ := progression.step₁
    step₂ := progression.step₂
    step₃ := progression.step₃
    count := progression.count - amount }

/-- Advancing the bases and shortening the count denotes exactly `List.drop`
on the original affine row stream. -/
theorem transitionStackRouteDropPrefix_rows
    (amount : Nat) (progression : AffineUnaryTripleProgression) :
    affineUnaryTripleProgressionRows
        (transitionStackRouteDropPrefix amount progression) =
      (affineUnaryTripleProgressionRows progression).drop amount := by
  rw [affineUnaryTripleProgressionRows_eq_ofFn,
    affineUnaryTripleProgressionRows_eq_ofFn]
  apply List.ext_get
  · simp [transitionStackRouteDropPrefix]
  · intro index hleft hright
    simp [transitionStackRouteDropPrefix]
    constructor
    · ring
    · constructor <;> ring

end CLRS.Chapter34.Turing.CookLevin
