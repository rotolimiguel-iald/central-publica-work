import TGLExt.PalavraCNF418.Selectors
set_option autoImplicit false
namespace Word418
open Exist418 Basin418

def options2 : List Bits := [[false,false],[false,true],[true,false],[true,true]]
def oracle2 (f : Formula) : Bool := options2.any (checks f)
def exercise (f : Formula) : Bool :=
  match readPacket (packet (send 2 f)) with
  | some (some w) => (w.length == 2) && checks f w && oracle2 f
  | some none => !oracle2 f
  | none => false

def clauses2 : Formula :=
  [[],[(0,true)],[(0,false)],[(1,true)],[(1,false)],[(0,true),(1,true)],
   [(0,true),(1,false)],[(0,false),(1,true)],[(0,false),(1,false)]]
def subsets : Formula → List Formula
  | [] => [[]]
  | c::f => let a := subsets f; a ++ a.map (c :: ·)
def cases2 := subsets clauses2

#eval (cases2.length,(cases2.filter oracle2).length,(cases2.filter exercise).length)
#eval ([[],[[]],[[(1,true),(1,false)]],[[(1,true),(1,true)],[(1,false)]],
  [[(0,true)],[(0,false)]],[[(0,true),(1,false)],[(1,true),(0,false)]]] : List Formula).map
    (fun f => (exercise f,readPacket (packet (send 2 f))))
#eval readPacket (packet (send 8 [[(7,true)],[(0,false),(7,true)]]))
#eval (readPacket [],readPacket [false,false],readPacket [true],readPacket [true,true])
end Word418

