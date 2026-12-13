/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/TableauConstraints/Families.lean (sha256 f561c7efe6dc9c1417e4601c86ad2a1b16b1017397e4bca605d483adef19c101; git blob 57942adcc4e0077f7e7a2d848736b582e69e53f1).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.TableauConstraints.ValidityFamily
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.TableauConstraints.TransitionFamily

/-!
# Cook--Levin whole-tableau constraint families

Stable facade for the proof-carrying serial validity and adjacent-transition
families.  Input shape, boundary constraints, and the final conjunction remain
separate circuitization layers.
-/
