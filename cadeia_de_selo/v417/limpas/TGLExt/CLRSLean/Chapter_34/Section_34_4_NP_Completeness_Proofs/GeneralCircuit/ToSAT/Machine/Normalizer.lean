/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/Normalizer.lean (sha256 e0e53cd9c7095f7a7d0418e1083b1241bb9787c9cf74a3388da399b8afd3205e; git blob 302d4096a2f6323ce5480293a60745dad436cd22).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Normalizer.PolynomialRuntime

/-!
# Guarded circuit normalizer

Public facade for the fixed raw-circuit-to-guarded-record TM2, its total exact
correctness theorem, and its all-input polynomial runtime certificate.
-/
