/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/CookLevin/Circuitization/GeneratorTransitionStatementStackRouteHeightSource.lean (sha256 ac64fd31ed5522d8dfcf2af3ebe453676bb653e11c9a958a594f8d033909e59e; git blob 54fdb922ab7bb1566370d9df7e3bec5f2ad251fd).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 2 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionStatementStackRouteTakeFamily
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Circuitization.GeneratorTransitionWidenedFallbackAffineCorrectness

/-!
# Stack-route normalization for the real widened height source

The widened source height vector has two affine pieces: public coordinates and
a fixed false overflow suffix.  This module connects the generic family
normalizers to that concrete Cook--Levin source, including routes that cross
the segment boundary at small tableau heights.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.CookLevin

open PolyBuilder

/-- The two fixed descriptor segments of one widened stack-height vector. -/
noncomputable def transitionStackRouteHeightSegments
    (tm : _root_.Turing.FinTM2) (k : tm.K) :
    List TransitionWidenedFallbackSegment :=
  [transitionWidenedFallbackPublicHeightSegment tm k,
    transitionWidenedFallbackOverflowHeightSegment tm]

/-- Runtime progressions obtained from the fixed height-segment table. -/
noncomputable def transitionStackRouteHeightProgressions
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K) :
    List AffineUnaryTripleProgression :=
  (transitionStackRouteHeightSegments tm k).map
    (transitionWidenedFallbackSegmentProgression seed)

/-- First-track values denoted by a family of affine triple progressions. -/
def transitionStackRouteFirstValues
    (progressions : List AffineUnaryTripleProgression) : List Nat :=
  (progressions.flatMap affineUnaryTripleProgressionRows).map fun row => row.1

/-- The two-segment descriptor family denotes the canonical widened height
source exactly. -/
theorem transitionStackRouteHeightProgressions_values
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K) :
    transitionStackRouteFirstValues
        (transitionStackRouteHeightProgressions tm seed k) =
      transitionWidenedFallbackStackHeightValues tm seed k := by
  unfold transitionStackRouteFirstValues
  simp only [transitionStackRouteHeightProgressions,
    transitionStackRouteHeightSegments, List.map_cons, List.map_nil,
    List.flatMap_cons, List.flatMap_nil, List.append_nil, List.map_append]
  change
    transitionWidenedFallbackSegmentValues seed
          (transitionWidenedFallbackPublicHeightSegment tm k) ++
        transitionWidenedFallbackSegmentValues seed
          (transitionWidenedFallbackOverflowHeightSegment tm) = _
  rw [transitionWidenedFallbackPublicHeightSegment_values,
    transitionWidenedFallbackOverflowHeightSegment_values]
  exact (transitionWidenedFallbackStackHeightValues_eq_parts tm seed k).symm

/-- Carried prefix deletion on the concrete descriptor family is exactly
prefix deletion on the widened height source. -/
theorem transitionStackRouteHeightDrop_values
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K)
    (amount : Nat) :
    transitionStackRouteFirstValues
        (transitionStackRouteDropFamily amount
          (transitionStackRouteHeightProgressions tm seed k)) =
      (transitionWidenedFallbackStackHeightValues tm seed k).drop amount := by
  unfold transitionStackRouteFirstValues
  rw [transitionStackRouteDropFamily_rows, List.map_drop]
  exact congrArg (List.drop amount)
    (transitionStackRouteHeightProgressions_values tm seed k)

/-- Suffix trimming on the concrete descriptor family is exactly suffix
trimming on the widened height source. -/
theorem transitionStackRouteHeightTrimSuffix_values
    (tm : _root_.Turing.FinTM2) (seed : TransitionRowSeed) (k : tm.K)
    (amount : Nat) :
    transitionStackRouteFirstValues
        (transitionStackRouteTrimSuffix amount
          (transitionStackRouteHeightProgressions tm seed k)) =
      (transitionWidenedFallbackStackHeightValues tm seed k).rdrop amount := by
  unfold transitionStackRouteFirstValues
  rw [transitionStackRouteTrimSuffix_rows]
  unfold List.rdrop
  rw [List.map_take]
  have hvalues :
      ((transitionStackRouteHeightProgressions tm seed k).flatMap
          affineUnaryTripleProgressionRows).map (fun row => row.1) =
        transitionWidenedFallbackStackHeightValues tm seed k := by
    simpa only [transitionStackRouteFirstValues] using
      transitionStackRouteHeightProgressions_values tm seed k
  have hlength := congrArg List.length hvalues
  simp only [List.length_map] at hlength
  rw [hvalues, hlength]

end CLRS.Chapter34.Turing.CookLevin
