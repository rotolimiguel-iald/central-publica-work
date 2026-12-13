/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/GeneralCircuit/ToSAT/Machine/Emitter.lean (sha256 99ad4a465cb771713746762b7d57690172683deda6605d64b86352f8158f90a3; git blob f4ef85401827b1c3aa24384f869544d989b58414).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Machine.Emitter.Computable

/-!
# General-circuit formula emitter

Public facade for the fixed TM2 that emits the canonical SAT formula from a
guarded normalized circuit record, together with its polynomial runtime proof.
-/
