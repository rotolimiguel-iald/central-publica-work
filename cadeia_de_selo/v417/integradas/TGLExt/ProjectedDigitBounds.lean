import TGLExt.CappedPeakReturn

set_option autoImplicit false
namespace GoalPNP.ProjectedDigitBounds

open TGLExt.PonteCookLevin

/-- Allow every nonzero name to satisfy its literal, independently at each occurrence. -/
def lowerLit (b : Bool) (l : ℕ × Bool) : Bool :=
  if l.1 = 0 then b == l.2 else true

/-- Evaluate an actual assignment: variable zero has value b; all other names are true. -/
def upperLit (b : Bool) (l : ℕ × Bool) : Bool :=
  (if l.1 = 0 then b else true) == l.2

def tally (lit : ℕ × Bool → Bool) (p : FormulaCrua) : ℕ :=
  min 4 (p.countP (fun c => !(c.any lit)))

def certify (lo hi : ℕ) : Option (Fin 5) :=
  if CappedPeakReturn.digit lo = CappedPeakReturn.digit hi then some (CappedPeakReturn.digit lo)
  else none

def sample (p : FormulaCrua) : Option (Fin 5) :=
  certify (min (tally (lowerLit false) p) (tally (lowerLit true) p))
    (min (tally (upperLit false) p) (tally (upperLit true) p))

end GoalPNP.ProjectedDigitBounds
