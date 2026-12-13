/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine.lean (sha256 29943208391bab14314a8f61ddf0d9c66afd01fb8c8a6c179c28b7c91aafa8c8; git blob 97105c1e2a4686f5cee30665df84599edf44ed10).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.GuardedBridge

/-!
# General CIRCUIT-SAT to SAT machine

Facade exporting the concrete fixed TM2, its guarded intermediate semantics,
and polynomial-time computation of `generalCircuitToSATMap`.
-/
