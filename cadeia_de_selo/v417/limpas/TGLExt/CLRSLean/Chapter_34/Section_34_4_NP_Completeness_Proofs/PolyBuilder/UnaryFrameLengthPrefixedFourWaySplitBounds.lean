/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/PolyBuilder/UnaryFrameLengthPrefixedFourWaySplitBounds.lean (sha256 028a1d13453fa77c462ef2399526980a2b438d180d060300428f9b3e0988e29b; git blob f523915c79a044ba7459f25353b960018210ae83).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.UnaryFrameLengthPrefixedFourWaySplitFamilySimulation
import Mathlib.Tactic

/-!
# Linear bounds for the dynamic four-way splitter

The input itself contains every unary payload symbol and enough separators to
pay for the counter operations.  Consequently the complete fixed controller
has a uniform linear bound in the concrete source-stream length.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.PolyBuilder

/-- Every unary field contributes at least its terminating separator. -/
theorem length_le_encodeUnaryFrame_length (values : List Nat) :
    values.length ≤ (encodeUnaryFrame values).length := by
  rw [encodeUnaryFrame_length]
  induction values with
  | nil => simp
  | cons value values ih =>
      simp only [List.length_cons, List.map_cons, List.sum_cons]
      omega

/-- Exact concrete source length of one self-described packet. -/
theorem UnaryFrameLengthPrefixedFourWayPacket.sourceFrames_length
    (packet : UnaryFrameLengthPrefixedFourWayPacket) :
    packet.sourceFrames.length =
      packet.width + 1 + (packet.selector + 1) +
        (encodeUnaryFrame packet.coordinates).length +
        (encodeUnaryFrame packet.whenTrue).length +
        (encodeUnaryFrame packet.whenFalse).length + 1 := by
  simp [UnaryFrameLengthPrefixedFourWayPacket.sourceFrames,
    encodeUnaryFrameLengthPrefixedFourWaySplitInput,
    encodeUnaryFrame, encodeUnaryFrameBlock, List.append_assoc]
  omega

/-- One packet costs at most six builder steps per concrete input symbol. -/
theorem UnaryFrameLengthPrefixedFourWayPacket.steps_le_sourceFrames
    (packet : UnaryFrameLengthPrefixedFourWayPacket) :
    packet.steps ≤ 6 * packet.sourceFrames.length := by
  have hcoordinates := length_le_encodeUnaryFrame_length packet.coordinates
  have htrue := length_le_encodeUnaryFrame_length packet.whenTrue
  have hfalse := length_le_encodeUnaryFrame_length packet.whenFalse
  rw [packet.coordinates_length] at hcoordinates
  rw [packet.whenTrue_length] at htrue
  rw [packet.whenFalse_length] at hfalse
  rw [packet.sourceFrames_length]
  simp only [UnaryFrameLengthPrefixedFourWayPacket.steps,
    unaryFrameLengthPrefixedFourWaySplitPacketSteps,
    unaryFrameLengthPrefixedFourWaySplitSectionSteps]
  rw [packet.coordinates_length, packet.whenTrue_length,
    packet.whenFalse_length]
  omega

/-- Family body steps are linear in the actual concatenated source. -/
theorem unaryFrameLengthPrefixedFourWayPacketFamilySteps_le
    (packets : List UnaryFrameLengthPrefixedFourWayPacket) :
    unaryFrameLengthPrefixedFourWayPacketFamilySteps packets ≤
      6 * (encodeUnaryFrameLengthPrefixedFourWayPacketFamily packets).length := by
  induction packets with
  | nil => simp [unaryFrameLengthPrefixedFourWayPacketFamilySteps,
      encodeUnaryFrameLengthPrefixedFourWayPacketFamily]
  | cons packet rest ih =>
      have hpacket := packet.steps_le_sourceFrames
      rw [unaryFrameLengthPrefixedFourWayPacketFamilySteps]
      have hsource :
          encodeUnaryFrameLengthPrefixedFourWayPacketFamily (packet :: rest) =
            packet.sourceFrames ++
              encodeUnaryFrameLengthPrefixedFourWayPacketFamily rest := rfl
      rw [hsource, List.length_append]
      omega

end CLRS.Chapter34.Turing.PolyBuilder
