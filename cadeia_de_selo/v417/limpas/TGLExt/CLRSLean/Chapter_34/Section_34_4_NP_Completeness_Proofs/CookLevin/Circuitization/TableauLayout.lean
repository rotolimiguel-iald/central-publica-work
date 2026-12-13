/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/TableauLayout.lean (sha256 9e2e152922f9acf1391614a37051a4bd50d1514f7b967e4f7861bbfbd3bac23d; git blob 52ae3e9d77982c7a6e3eb29da92402586446241b).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 3 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.TableauLayout.Core
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.TableauLayout.Allocation
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.TableauLayout.Assignment

/-!
# Whole-tableau row layout

This facade exports consecutive row intervals, proof-carrying serial input-gate
allocation, and exact per-row assignment semantics.  It does not assemble
boundary or transition constraints.
-/
