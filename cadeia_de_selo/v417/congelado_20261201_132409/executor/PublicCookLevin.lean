import TotalWordVerifier
import ClassicalFrontierBridge
import CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Reduction

set_option autoImplicit false

namespace GoalPNP.PublicCookLevin

open TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica TGLExt.AFechoCompletoIALD

theorem cookLevin : CookLevin :=
  TotalWordVerifier.cookLevin_of_public_hardness CLRS.Chapter34.SAT_npHard

/-- In the pinned definitions, the polynomial raw SAT machine is exactly
the remaining obligation for equality of the two classes. -/
theorem equality_iff_frontier : PIgualNPClassico ↔ AFronteira :=
  ClassicalFrontierBridge.equality_iff_frontier cookLevin

end GoalPNP.PublicCookLevin

#print axioms GoalPNP.PublicCookLevin.cookLevin
#print axioms GoalPNP.PublicCookLevin.equality_iff_frontier
