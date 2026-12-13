/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionEqAlignment.lean (sha256 2ee26ceb4720169f4016c328c2edc16f5432f4fd5baeaf9cb14baf4f86f1bed1; git blob 38db971f3532b79d1291eab8caf523e035dadc35).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionEqCanonicalAlignment

/-!
# Transition equality alignment facade

The implementation is split into independently compilable interval, slot,
projection, segment, and canonical-alignment modules.
-/
