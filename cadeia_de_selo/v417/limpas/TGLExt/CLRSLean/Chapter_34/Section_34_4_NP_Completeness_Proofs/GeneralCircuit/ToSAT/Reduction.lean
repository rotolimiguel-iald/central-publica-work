/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Reduction.lean (sha256 9e03d6d5463e9c0fa7a0bb48290233ffdaff92bf7fed806d29c9badae040af55; git blob af1fb4ab7875341499f40f889e732661d2c0b0c6).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 3 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.MainTheorem
import TGLExt.CLRSLean.Chapter_34.Section_34_3_NP_Completeness_And_Reducibility.Hardness

/-! # General CIRCUIT-SAT to SAT: many-one reduction -/

namespace CLRS.Chapter34

/-- The direct consistency-formula construction is a genuine polynomial-time
many-one reduction on the honest raw languages. -/
theorem generalCircuitSAT_reducible_to_SAT :
    PolyTimeReducible GeneralCircuitSAT SAT := by
  refine ⟨generalCircuitToSATMap,
    ⟨Turing.GeneralCircuitToSAT.computableInPolyTime⟩, ?_⟩
  intro input
  exact (generalCircuitToSATMap_mem_SAT_iff input).symm

/-- SAT is NP-hard, obtained directly from the completed Cook--Levin target
and the verified general-circuit-to-formula machine. -/
theorem SAT_npHard : NPHard SAT :=
  NPHard.of_reducible Turing.CookLevin.generalCircuitSAT_npHard
    generalCircuitSAT_reducible_to_SAT

end CLRS.Chapter34
