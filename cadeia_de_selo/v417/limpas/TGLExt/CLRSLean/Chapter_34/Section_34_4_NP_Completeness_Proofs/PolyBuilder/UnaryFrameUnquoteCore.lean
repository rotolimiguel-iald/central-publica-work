/-
Third-party source, included with attribution. Library: CLRS-Lean (https://github.com/TankTechnology/CLRS-Lean.git), commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8.
Original file: src/CLRSLean/Chapter_34/Section_34_4_NP_Completeness_Proofs/PolyBuilder/UnaryFrameUnquoteCore.lean (sha256 2e567bc576ad20cfca6c8337100e64d95741c83f0fe94395f041a08563aa64e1; git blob ee4edd903b5c57a059c6a04dd484c3540c92a870).
Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), 1 line(s). Nothing else.
-/
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.UnaryFrameQuoteCore

/-!
# Decoding one quoted unary-frame row

The decoder is total.  A malformed codeword stops semantic decoding and the
physical controller drains the remaining input before its clean halt.
-/

noncomputable section

namespace CLRS.Chapter34.Turing.PolyBuilder

/-- Total prefix decoder for the two-symbol quotation code. -/
def unquoteUnaryFrameStream : List UnaryFrameSym → List UnaryFrameSym
  | [] => []
  | .frameEnd :: _ => []
  | [.tick] => []
  | .tick :: .tick :: rest => .tick :: unquoteUnaryFrameStream rest
  | .tick :: .separator :: rest =>
      .separator :: unquoteUnaryFrameStream rest
  | .tick :: .frameEnd :: _ => []
  | [.separator] => []
  | .separator :: .tick :: rest =>
      .frameEnd :: unquoteUnaryFrameStream rest
  | .separator :: .separator :: _ => []
  | .separator :: .frameEnd :: _ => []

/-- Quoting followed by a single outer boundary decodes exactly. -/
@[simp] theorem unquoteUnaryFrameStream_quote_boundary
    (input : List UnaryFrameSym) :
    unquoteUnaryFrameStream
      (quoteUnaryFrameStream input ++ [.frameEnd]) = input := by
  induction input with
  | nil => rfl
  | cons symbol rest ih =>
      cases symbol <;>
        simp [quoteUnaryFrameStream_cons, quoteUnaryFrameSym, ih,
          unquoteUnaryFrameStream]

/-- Quotation respects append, used after same-input row concatenation. -/
@[simp] theorem quoteUnaryFrameStream_append
    (left right : List UnaryFrameSym) :
    quoteUnaryFrameStream (left ++ right) =
      quoteUnaryFrameStream left ++ quoteUnaryFrameStream right := by
  simp [quoteUnaryFrameStream, List.flatMap_append]

/-- The concatenation of two quoted payloads and one outer boundary decodes
to the literal source concatenation. -/
theorem unquoteUnaryFrameStream_quote_append_boundary
    (left right : List UnaryFrameSym) :
    unquoteUnaryFrameStream
        (quoteUnaryFrameStream left ++ quoteUnaryFrameStream right ++
          [.frameEnd]) =
      left ++ right := by
  rw [← quoteUnaryFrameStream_append]
  exact unquoteUnaryFrameStream_quote_boundary (left ++ right)

/-- Finite phases of the total quoted-row decoder. -/
inductive UnaryFrameUnquoteLabel
  | scan
  | afterTick
  | afterSeparator
  | emit (symbol : UnaryFrameSym)
  | drain
  | finish
deriving DecidableEq, Fintype

/-- Reverse-output decoder.  `frameEnd` at a codeword boundary is the outer
terminator; malformed inputs are drained without further output. -/
def unaryFrameUnquoteRevProgram :
    Program UnaryFrameSym UnaryFrameSym where
  Label := UnaryFrameUnquoteLabel
  main := .scan
  op
    | .scan => .popInput .finish fun
        | .tick => .afterTick
        | .separator => .afterSeparator
        | .frameEnd => .drain
    | .afterTick => .popInput .finish fun
        | .tick => .emit .tick
        | .separator => .emit .separator
        | .frameEnd => .drain
    | .afterSeparator => .popInput .finish fun
        | .tick => .emit .frameEnd
        | .separator => .drain
        | .frameEnd => .drain
    | .emit symbol => .pushOutput symbol .scan
    | .drain => .popInput .finish fun _ => .drain
    | .finish => .halt

/-- Uniform configuration surface for decoder simulations. -/
def unaryFrameUnquoteCfg (label : UnaryFrameUnquoteLabel)
    (buffer : Option UnaryFrameSym) (input output : List UnaryFrameSym) :
    BuilderCfg unaryFrameUnquoteRevProgram :=
  { label := some label
    buffer₁ := buffer
    buffer₂ := none
    test := false
    input := input
    output := output
    work₁ := []
    work₂ := []
    counter₁ := []
    counter₂ := []
    counter₃ := [] }

end CLRS.Chapter34.Turing.PolyBuilder
