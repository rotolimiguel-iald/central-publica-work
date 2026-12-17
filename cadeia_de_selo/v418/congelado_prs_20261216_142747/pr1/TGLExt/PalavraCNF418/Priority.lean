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

#eval (cases2.length,(cases2.filter (fun f => trial f == some (ordered f))).length,
  (cases2.filter (fun f => readPacket (packet (send 2 f)) != trial f)).length)
#eval (List.range 9).map fun n =>
  (n,(packet (send (2*n+n) (selectors n))).length,
     (rawZero 0 (2*n+n) (selectors n) []).length)
end Word418
#print axioms Word418.two_priorities
