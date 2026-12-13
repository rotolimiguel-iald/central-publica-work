/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_3_NP_Completeness_And_Reducibility.lean (sha256 4a26c4a71d5f373329b31b0a3d980d581d3d11633b5a1abb953ce12531bebd89; git blob 857e96fec8e67fe078eba4af8bbeae2c72d3a284).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_3_NP_Completeness_And_Reducibility.Core
import TGLExt.CLRSLean.Chapter_34.Section_34_3_NP_Completeness_And_Reducibility.Hardness

/-!
# 34.3 NP-Completeness and Reducibility

CLRS §34.3: polynomial-time reducibility and the definitions of NP-hard and
NP-complete languages.

Main results:

- Definition `PolyTimeReducible`: `L₁ ≤_P L₂` — a polynomial-time computable
  reduction maps `L₁` into `L₂`.
- Definition `NPHard`: every polynomially verifiable language reduces to `L`.
- Definition `NPComplete`: `L ∈ NP` and `L` is NP-hard.
- Theorem `PolyTimeReducible.trans`: `≤_P` is transitive (via the composition
  of polynomial-time machines).
- Theorems `PolyTimeDecidable.of_reducible`, `NPHard.of_reducible`, and
  `NPComplete.of_reducible`: reductions transport decidability and hardness.
- Theorems `NPComplete.verifiable` and `NPComplete.hard`: direct projections
  from NP-completeness.
-/
