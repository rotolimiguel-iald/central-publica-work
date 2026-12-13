import MonotoneSupport
import TGLExt.PonteCookLevin

set_option autoImplicit false

namespace GoalPNP.MonotoneSupport

open TGLExt.PonteCookLevin

/-- Each raw index is represented in the finite space of the existing tape
encoding. The executable search starts with no required literals. -/
def readRaw (p : FormulaCrua) : Bool := (readMarked (paraCNF p) []).1

theorem readRaw_correct (p : FormulaCrua) : readRaw p = true ↔ SATcru p :=
  (readMarked_correct (paraCNF p)).trans (sat_cru_sse_sat p).symm

example : readRaw [] = true := by decide
example : readRaw [[]] = false := by decide
example : readRaw [[(3,true)],[(3,false)]] = false := by decide
example : readRaw [[(3,true),(1,false)],[(3,false)]] = true := by decide

end GoalPNP.MonotoneSupport

#print axioms GoalPNP.MonotoneSupport.readRaw_correct
