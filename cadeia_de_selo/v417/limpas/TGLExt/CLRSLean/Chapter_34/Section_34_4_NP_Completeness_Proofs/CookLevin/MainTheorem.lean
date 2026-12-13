/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/MainTheorem.lean (sha256 cf6449616c30faefb7fd123fb3076bf5d93216128dc0517336f9f4b101720eaa; git blob 0797d840aba09831da8c3bfa046e63570d27366d).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 3 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Textbook
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorCompleteCircuitCompiler
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.NP

/-!
# The Cook--Levin main theorem

This module closes the textbook semantic circuitization with the concrete
raw-input compiler.  The resulting explicit map is a genuine polynomial-time
many-one reduction, yielding NP-hardness and NP-completeness of the honest
serialized general-circuit satisfiability language.
-/

namespace CLRS.Chapter34.Turing.CookLevin

noncomputable section

/-- The concrete Cook--Levin map is a polynomial-time many-one reduction for
every normalized verifier witness. -/
theorem cookLevin_polyTimeReducible
    {Γ : Type} {L : Language Γ} (W : VerifierWitness L) :
    PolyTimeReducible L GeneralCircuitSAT :=
  cookLevin_polyTimeReducible_of_computable W
    (cookLevinMap_polyTimeComputable W)

/-- **Cook--Levin theorem.** Every polynomially verifiable language reduces
in polynomial time to general Boolean-circuit satisfiability. -/
theorem cookLevin_theorem {Γ : Type} {L : Language Γ}
    (hL : PolyTimeVerifiable L) :
    PolyTimeReducible L GeneralCircuitSAT :=
  cookLevin_polyTimeReducible (VerifierWitness.ofPolyTimeVerifiable hL)

/-- General circuit satisfiability is NP-hard. -/
theorem generalCircuitSAT_npHard : NPHard GeneralCircuitSAT := by
  intro Γ L hL
  exact cookLevin_theorem hL

/-- General circuit satisfiability is NP-complete. -/
theorem generalCircuitSAT_npComplete : NPComplete GeneralCircuitSAT :=
  ⟨generalCircuitSAT_polyTimeVerifiable, generalCircuitSAT_npHard⟩

end

end CLRS.Chapter34.Turing.CookLevin
