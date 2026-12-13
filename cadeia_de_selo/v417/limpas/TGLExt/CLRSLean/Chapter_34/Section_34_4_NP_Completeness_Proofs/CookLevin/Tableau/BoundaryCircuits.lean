/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Tableau/BoundaryCircuits.lean (sha256 fbb2d65673224522673c383541eb391b543c07f5f8818ab32e2885e953a455ea; git blob 3cdb99dc89b59ee92dd6cb3e45fdc230810ce487).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 4 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Tableau.BoundaryCircuits.Static
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Tableau.BoundaryCircuits.Initial
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Tableau.BoundaryCircuits.Accepting
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Tableau.BoundaryCircuits.Symbolic

/-!
# CLRS Section 34.4 - Exact tableau boundary constraints

This facade exports zero-gate pool-backed static rows, total concrete initial
and accepting constraints, and the symbolic-input initial form needed by the
whole-tableau verifier.  Both concrete constructors reject unencodable targets
with an actual constant-false circuit output.
-/
