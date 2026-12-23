import TGLExt.PalavraCNF418.Check
import TGLExt.PalavraCNF418.Lift
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Word418
open Exist418 Basin418

def trial (f : Formula) := openZero [] (rawZero 0 2 f [])
def ordered (f : Formula) := options2.find? (checks f)

def twoAnswers : Formula := [[(1,true),(0,false)]]
theorem two_priorities :
    readPacket (packet (send 2 twoAnswers)) = some (some [false,true]) ∧
    trial twoAnswers = some (some [false,false]) ∧
    checks twoAnswers [false,true] = true ∧ checks twoAnswers [false,false] = true := by
  decide

end Word418
